// Line by Line: renders an episode. Every frame is drawn by stage.html in Chromium (deterministic render(t)),
// piped to ffmpeg (H.264, yuv420p, 1920x1080, 30 fps), then muxed with the voice + music + sound mix.
//   node engine/render.mjs 1-1 c1                        full video -> series/out/1-1-c1.mp4 (+ poster .jpg)
//   node engine/render.mjs 1-1 c1 --stills 3,40.5,95 DIR PNG stills at those seconds
//   node engine/render.mjs 1-1 c1 --beatstills DIR [maxT] a still just after every beat start (and mid-beat)
//   node engine/render.mjs 1-1 c1 --range 30,45 OUT.mp4  a short silent clip (for checking motion)
// Run engine/build.mjs first (it writes the timeline). WORKERS=n sets parallel browsers (default 4).
import { spawn, execFileSync } from 'node:child_process';
import { readFileSync, writeFileSync, mkdirSync, rmSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';

const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); } catch { ({ chromium } = require('/opt/node22/lib/node_modules/playwright')); }
const HERE = dirname(fileURLToPath(import.meta.url));
const SERIES = join(HERE, '..');
const [lesson, bite, flag, a1, a2] = process.argv.slice(2);
const TL = JSON.parse(readFileSync(join(SERIES, 'out', `${lesson}-${bite}.timeline.json`), 'utf8'));
const OUTMP4 = join(SERIES, 'out', `${lesson}-${bite}.mp4`);
const SCRATCH = process.env.SCRATCH || join(tmpdir(), `lbl-${lesson}-${bite}`);

async function openPage(browser) {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  page.on('pageerror', (e) => console.error('page error:', e.message));
  page.on('console', (m) => { if (m.type() === 'error') console.error('console:', m.text()); });
  await page.goto(pathToFileURL(join(HERE, 'stage.html')).href);
  await page.evaluate(async (src) => { await window.loadEpisode(src); }, `episodes/${lesson}/${bite}.js`);
  await page.evaluate((tl) => window.setupVideo(tl), TL);
  await page.evaluate(async () => {
    window.renderAt(0);
    for (const f of ['800 40px Gabarito', '700 40px Gabarito', '500 40px Lexend', '600 40px Lexend', '500 40px "JetBrains Mono"', '700 40px Kalam', '400 40px Kalam', '700 40px Caveat', '600 40px Caveat', '400 40px "Patrick Hand"', '800 40px "Plus Jakarta Sans"']) await document.fonts.load(f, 'Aa1');
    await document.fonts.ready;
  });
  return page;
}
const draw = (page, t) => page.evaluate((x) => window.renderAt(x), t);

async function stills(times, dir) {
  mkdirSync(dir, { recursive: true });
  const browser = await chromium.launch();
  const page = await openPage(browser);
  for (const s of times) {
    await draw(page, s);
    await page.screenshot({ path: join(dir, `t${s.toFixed(2).padStart(7, '0')}.png`) });
  }
  await browser.close();
  console.log(`${times.length} stills in ${dir}`);
}

async function frames(t0, t1, out, withAudio) {
  const fps = TL.fps, f0 = Math.round(t0 * fps), f1 = Math.round(t1 * fps), n = f1 - f0;
  const W = Math.max(1, Number(process.env.WORKERS || 4)), per = Math.ceil(n / W);
  mkdirSync(SCRATCH, { recursive: true });
  const started = Date.now(); let done = 0; const parts = [];
  const browser = await chromium.launch();
  await Promise.all(Array.from({ length: W }, async (_, w) => {
    const a = f0 + w * per, b = Math.min(f1, a + per); if (a >= b) return;
    const part = join(SCRATCH, `part${w}.mp4`); parts[w] = part;
    const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), part], { stdio: ['pipe', 'inherit', 'inherit'] });
    const page = await openPage(browser);
    for (let f = a; f < b; f++) {
      await draw(page, f / fps);
      const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
      if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
      if (++done % 300 === 0) console.log(`frame ${done}/${n} · ${Math.round((Date.now() - started) / 1000)}s`);
    }
    ff.stdin.end(); await new Promise((r) => ff.on('close', r)); await page.close();
  }));
  await browser.close();
  const list = join(SCRATCH, 'parts.txt');
  writeFileSync(list, parts.filter(Boolean).map((p) => `file '${p}'`).join('\n') + '\n');
  const video = withAudio ? join(SCRATCH, 'video.mp4') : out;
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', video]);
  parts.filter(Boolean).forEach((p) => rmSync(p, { force: true }));
  console.log(`${n} frames in ${Math.round((Date.now() - started) / 1000)}s with ${W} workers`);
  return video;
}

async function sfxList() {
  const browser = await chromium.launch(); const page = await openPage(browser);
  const ev = await page.evaluate(() => window.sfxEvents()); await browser.close(); return ev;
}

if (flag === '--stills') {
  await stills(a1.split(',').map(Number), a2);
} else if (flag === '--beatstills') {
  const max = Number(a2 || 1e9), times = [];
  for (const b of TL.beats) if (b.start <= max) { times.push(+(b.start + 0.05).toFixed(2)); if (b.speechStart) times.push(+(b.speechStart + 0.1).toFixed(2)); times.push(+((b.start + b.end) / 2).toFixed(2)); }
  await stills(times, a1);
} else if (flag === '--range') {
  const [t0, t1] = a1.split(',').map(Number);
  await frames(t0, t1, a2, false);
} else {
  // 1) sound: voices + self-made music bed + self-made effects (engine/sound.py)
  const ev = await sfxList();
  const mixIn = join(SCRATCH, 'mix.json'); mkdirSync(SCRATCH, { recursive: true });
  writeFileSync(mixIn, JSON.stringify({ duration: TL.duration, voices: TL.audio.map((a) => ({ ...a, file: join(SERIES, a.file) })), sfx: ev }));
  const wav = join(SCRATCH, 'mix.wav');
  execFileSync('python3', [join(HERE, 'sound.py'), mixIn, wav], { stdio: 'inherit' });
  // 2) pictures
  const video = await frames(0, TL.duration, OUTMP4, true);
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-i', video, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
    '-shortest', '-movflags', '+faststart', OUTMP4]);
  rmSync(video, { force: true });
  // 3) poster: the title moment
  const poster = OUTMP4.replace(/\.mp4$/, '.jpg');
  const pt = process.env.POSTER_T || (TL.beats.find((b) => b.part === 'Title') || TL.beats[0]).start + 2.6;
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-ss', String(pt), '-i', OUTMP4, '-frames:v', '1', '-q:v', '2', poster]);
  console.log('done', OUTMP4, poster);
}
