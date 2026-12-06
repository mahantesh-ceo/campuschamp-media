#!/usr/bin/env node
/*
 * Run every program in a lesson on the site's own task checker (the Pyodide worker in
 * src/lib/pythonRunner.ts), in Chromium, and check its output. This is what students run,
 * so it is the authority; validate_lesson.py runs desktop Python, whose libraries differ.
 *
 * Checks: the walkthrough (and that its step outputs add up to it), each task solution against
 * expectedOutput, that starter code does NOT already pass, each error example (last line of the
 * error), and every ```python block followed by a sample output block.
 *
 * Usage: node tools/validate_browser.cjs 4-3 [4-4 ...]
 * Env:   CHAMP_SITE      path to the site repo (default ../test next to this repo)
 *        PLAYWRIGHT      path to the playwright package (default /opt/node-tools/node_modules/playwright)
 */
const fs = require('fs');
const http = require('http');
const path = require('path');

const ROOT = path.join(__dirname, '..');
const SITE = process.env.CHAMP_SITE || path.join(ROOT, '..', 'test');
const { chromium } = require(process.env.PLAYWRIGHT || '/opt/node-tools/node_modules/playwright');

function workerScript() {
  const src = fs.readFileSync(path.join(SITE, 'src', 'lib', 'pythonRunner.ts'), 'utf8');
  const start = src.indexOf('const WORKER_SCRIPT = `') + 'const WORKER_SCRIPT = `'.length;
  const end = src.indexOf('`;\n\nclass PythonWorkerManager');
  if (start < 30 || end < 0) throw new Error('WORKER_SCRIPT not found in pythonRunner.ts');
  // The source is a template literal: evaluate it to get the exact text the browser runs
  return eval('`' + src.slice(start, end) + '`');
}

function lessonItems(lesson) {
  const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'content', 'bp101t', lesson, 'en.json'), 'utf8'));
  const items = [];
  const w = d.walkthrough;
  items.push({ kind: 'walkthrough', code: w.code, stdin: w.stdin || '', want: w.output });
  for (const t of d.tasks) {
    items.push({ kind: `task ${t.id} solution`, code: t.solution, stdin: t.stdin || '', want: t.expectedOutput, mustContain: t.check?.mustContain || [] });
    items.push({ kind: `task ${t.id} starter`, code: t.starterCode, stdin: t.stdin || '', want: t.expectedOutput, mustContain: t.check?.mustContain || [] });
  }
  // An error example may say what was typed for input() ("stdin"), and may show lines printed before the error
  for (const e of d.errors.examples) items.push({ kind: `error example '${e.title}'`, code: e.code, stdin: e.stdin || '', want: e.output });
  const fence = /```python\n([\s\S]*?)```\n*```\n([\s\S]*?)```/g;
  const visit = (o) => {
    if (typeof o === 'string') for (const m of o.matchAll(fence)) items.push({ kind: 'sample output', code: m[1], stdin: '', want: m[2] });
    else if (Array.isArray(o)) o.forEach(visit);
    else if (o && typeof o === 'object') Object.values(o).forEach(visit);
  };
  for (const [k, v] of Object.entries(d)) if (!['walkthrough', 'tasks', 'errors'].includes(k)) visit(v);
  const steps = (w.steps || []).filter((s) => s.output).map((s) => s.output).join('\n');
  return { items, steps, walkOutput: w.output, hasStdin: Boolean(w.stdin) };
}

// Same normalisation as ChampCheck: CRLF, trailing spaces per line, trailing blank lines
const norm = (t) => (t || '').replace(/\r\n/g, '\n').split('\n').map((l) => l.trimEnd()).join('\n').replace(/\n+$/, '');
const lastLine = (t) => ((t || '').trim().split('\n').filter((l) => l.trim()).pop() || '').trim();
const errno = (m) => m.replace(/\[Errno \d+\]/g, '[Errno N]');

const PAGE = `<!doctype html><meta charset="utf-8"><script>
(async () => {
  const items = await (await fetch('items.json')).json();
  const w = new Worker('worker.js', { type: 'module' });
  const pending = new Map();
  w.onmessage = (e) => { if (e.data.type === 'ready') { window.READY = e.data.failed || true; return; } pending.get(e.data.id)?.(e.data); };
  w.postMessage({ type: 'init' });
  while (!window.READY) await new Promise((r) => setTimeout(r, 200));
  if (window.READY !== true) { window.RESULTS = { failed: window.READY }; return; }
  const out = [];
  for (const it of items) {
    out.push(await new Promise((resolve) => { pending.set(it.id, resolve); w.postMessage({ id: it.id, code: it.code, stdin: it.stdin }); }));
  }
  window.RESULTS = out;
})();
</script>`;

(async () => {
  const lessons = process.argv.slice(2);
  if (!lessons.length) { console.error('Usage: node tools/validate_browser.cjs 4-3 [4-4 ...]'); process.exit(2); }
  const all = [];
  const meta = {};
  for (const l of lessons) {
    const { items, ...m } = lessonItems(l);
    meta[l] = m;
    for (const it of items) all.push({ ...it, lesson: l, id: all.length + 1 });
  }
  const files = { '/': PAGE, '/worker.js': workerScript(), '/items.json': JSON.stringify(all) };
  const server = http.createServer((req, res) => {
    const body = files[req.url.split('?')[0]];
    if (body === undefined) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'Content-Type': req.url.endsWith('.js') ? 'text/javascript' : req.url.endsWith('.json') ? 'application/json' : 'text/html' });
    res.end(body);
  });
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  const port = server.address().port;
  const proxy = process.env.HTTPS_PROXY ? { server: process.env.HTTPS_PROXY, bypass: '127.0.0.1,localhost' } : undefined;
  const browser = await chromium.launch(proxy ? { proxy } : {});
  const page = await (await browser.newContext()).newPage();
  await page.goto(`http://127.0.0.1:${port}/`);
  await page.waitForFunction(() => window.RESULTS, null, { timeout: 60 * 60 * 1000, polling: 1000 });
  const results = await page.evaluate(() => window.RESULTS);
  await browser.close();
  server.close();
  if (results.failed) { console.error('Python did not load:', results.failed); process.exit(1); }

  const byId = new Map(results.map((r) => [r.id, r]));
  let ok = true;
  for (const l of lessons) {
    const bad = [];
    for (const it of all.filter((x) => x.lesson === l)) {
      const r = byId.get(it.id);
      const out = norm(r.stdout);
      const err = r.error ? lastLine(r.error.message) : '';
      if (it.kind.startsWith('error example')) {
        const wantLines = it.want.trim().split('\n');
        const wantErr = wantLines.pop();
        const printed = norm(out).split('\n').filter((x) => x !== '');
        const printedOk = wantLines.every((x) => printed.some((p) => p.endsWith(x.trim())));
        if (errno(err) !== errno(wantErr.trim()) || !printedOk) bad.push(`${it.kind}: got ${JSON.stringify((out ? out + '\n' : '') + err)} want ${JSON.stringify(it.want)}`);
      } else if (it.kind.endsWith('starter')) {
        const passes = !r.error && out === norm(it.want) && it.mustContain.every((m) => it.code.includes(m));
        if (passes) bad.push(`${it.kind}: starter code already passes`);
      } else {
        if (r.error || out !== norm(it.want)) bad.push(`${it.kind}:\n    got  ${JSON.stringify(out)}${err ? ' ' + err : ''}\n    want ${JSON.stringify(norm(it.want))}`);
        if (it.kind.endsWith('solution')) for (const m of it.mustContain) if (!it.code.includes(m)) bad.push(`${it.kind}: lacks ${JSON.stringify(m)}`);
      }
    }
    const m = meta[l];
    if (!m.hasStdin && norm(m.steps) !== norm(m.walkOutput)) bad.push(`walkthrough step outputs do not add up to its output`);
    console.log(`${l}: ${bad.length ? bad.length + ' problem(s)' : 'OK'}`);
    for (const b of bad) console.log('  -', b);
    if (bad.length) ok = false;
  }
  process.exit(ok ? 0 : 1);
})();
