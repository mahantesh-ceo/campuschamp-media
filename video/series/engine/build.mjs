// Line by Line: builds an episode's timeline from the script beats and the real voice clips.
//   node engine/build.mjs 1-1 c1            plan voices, render missing clips (Sarvam), write the timeline
//   node engine/build.mjs 1-1 c1 --no-tts   reuse cached clips only (fails if one is missing)
// Reads  series/<lesson>/episodes.json (beats: speaker, say, screen, part) and engine/episodes/<lesson>/<bite>.dir.js
// Writes series/audio/<lesson>/<bite>/*.wav, series/out/<lesson>-<bite>.timeline.json, .vtt and .chapters.vtt
// Beats are re-timed to the audio: start = previous end; pre + clips (with gaps) + post.
import { execFileSync, spawnSync } from 'node:child_process';
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'node:fs';
import { join, dirname, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { createHash } from 'node:crypto';

const require = createRequire(import.meta.url);
const HERE = dirname(fileURLToPath(import.meta.url));
const SERIES = join(HERE, '..');
const FPS = 30;
const [lesson, bite] = process.argv.slice(2);
const noTts = process.argv.includes('--no-tts');
if (!lesson || !bite) { console.error('usage: node engine/build.mjs <lesson> <bite>'); process.exit(2); }

const CAST = require('./cast.js');
const DIR = require(`./episodes/${lesson}/${bite}.dir.js`);
const EP = JSON.parse(readFileSync(join(SERIES, lesson, 'episodes.json'), 'utf8')).find((e) => e.bite === bite);
if (!EP) throw new Error(`no bite ${bite} in ${lesson}/episodes.json`);
const AUD = join(SERIES, 'audio', lesson, bite);
const OUT = join(SERIES, 'out');
mkdirSync(AUD, { recursive: true }); mkdirSync(OUT, { recursive: true });

// sentence split: after . ? ! when the next word starts a new sentence ("It's... ignoring me" stays whole)
const sentences = (s) => s.split(/(?<=[.?!])\s+(?=["“A-Z0-9])/).map((x) => x.trim()).filter(Boolean);
const spoken = (s) => CAST.say.reduce((a, [re, to]) => a.replace(re, to), s);

// 1) plan
const plan = { clips: [] };
const beats = EP.beats.map((b) => {
  const d = DIR.beats[b.id] || {};
  const chunks = b.say ? (d.chunks || sentences(b.say)) : [];
  if (chunks.length && chunks.join(' ').replace(/\s+/g, ' ') !== b.say.replace(/\s+/g, ' ')) throw new Error(`${b.id}: chunks do not match the script line`);
  const v = CAST.voices[b.speaker];
  const clips = chunks.map((text, i) => {
    const job = { voice: v.voice, pace: v.pace, temperature: v.temperature, tts: spoken(text) };
    const h = createHash('sha1').update(JSON.stringify(job)).digest('hex').slice(0, 8);
    const file = join(AUD, `${b.id}.${i}.${b.speaker}.${h}.wav`);
    plan.clips.push({ ...job, file });
    return { text, file };
  });
  return { ...b, d, clips };
});
const planPath = join(OUT, `${lesson}-${bite}.plan.json`);
writeFileSync(planPath, JSON.stringify(plan, null, 1));
if (!noTts) {
  const r = spawnSync('python3', [join(HERE, 'tts.py'), planPath], { stdio: 'inherit', env: { ...process.env } });
  if (r.status !== 0) process.exit(r.status || 1);
}

// 2) measure clips
const duration = (f) => Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString().trim());
function envelope(f) { // loudness per video frame, 0..1, for lip-sync
  const raw = execFileSync('ffmpeg', ['-loglevel', 'error', '-i', f, '-ac', '1', '-ar', '12000', '-f', 's16le', '-'], { maxBuffer: 1 << 27 });
  const s = new Int16Array(raw.buffer, raw.byteOffset, raw.length / 2);
  const per = 12000 / FPS, out = [];
  for (let i = 0; i < s.length; i += per) {
    let a = 0; const e = Math.min(s.length, i + per);
    for (let j = i; j < e; j++) a += s[j] * s[j];
    out.push(Math.sqrt(a / Math.max(1, e - i)) / 32768);
  }
  const sorted = [...out].sort((a, b) => a - b); const peak = Math.max(1e-4, sorted[Math.floor(sorted.length * 0.95)]);
  return out.map((v) => Math.round(Math.min(1, v / peak) * 100) / 100);
}

// 3) timeline
let t = 0;
const audio = [];
const tl = beats.map((b) => {
  const d = b.d, start = t;
  const pre = d.pre ?? CAST.pre, post = d.post ?? CAST.post;
  const cues = [];
  if (b.clips.length) {
    t += pre;
    b.clips.forEach((c, i) => {
      if (!existsSync(c.file)) throw new Error(`missing clip ${relative(SERIES, c.file)} (run without --no-tts)`);
      const dur = duration(c.file);
      cues.push({ start: +t.toFixed(3), dur: +dur.toFixed(3), text: c.text, env: envelope(c.file) });
      audio.push({ file: relative(SERIES, c.file), at: +t.toFixed(3), speaker: b.speaker });
      const g = Array.isArray(d.gap) ? (d.gap[i] ?? CAST.gap) : (d.gap ?? CAST.gap);
      t += dur + (i < b.clips.length - 1 ? g : 0);
    });
    t += post;
  } else t += d.dur ?? b.seconds;
  if (d.min && t - start < d.min) t = start + d.min;
  return { id: b.id, part: b.part, speaker: b.speaker, say: b.say, screen: b.screen, start: +start.toFixed(3), end: +t.toFixed(3),
    speechStart: cues.length ? cues[0].start : null, speechEnd: cues.length ? +(cues.at(-1).start + cues.at(-1).dur).toFixed(3) : null, cues };
});
const timeline = { lesson, bite, episode: EP.episode, title: EP.title, fps: FPS, duration: +t.toFixed(3), beats: tl, audio };
writeFileSync(join(OUT, `${lesson}-${bite}.timeline.json`), JSON.stringify(timeline));

// 4) captions (one cue per sentence, with the speaker as a voice tag) and chapters (one per script part change)
const ts = (s) => { const ms = Math.round(s * 1000); const h = Math.floor(ms / 3600000), m = Math.floor(ms / 60000) % 60, sec = Math.floor(ms / 1000) % 60; return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(sec).padStart(2, '0')}.${String(ms % 1000).padStart(3, '0')}`; };
let vtt = 'WEBVTT\n\n';
let n = 0;
// long sentences break into two balanced lines (at most ~42 characters each); a cue never runs into the next
const wrap = (s) => { if (s.length <= 42) return s; const w = s.split(' '); let best = 1, bd = 1e9; for (let i = 1; i < w.length; i++) { const d = Math.abs(w.slice(0, i).join(' ').length - w.slice(i).join(' ').length); if (d < bd) { bd = d; best = i; } } return w.slice(0, best).join(' ') + '\n' + w.slice(best).join(' '); };
const allCues = tl.flatMap((b) => b.cues.map((c) => ({ b, c })));
allCues.forEach(({ b, c }, i) => {
  const next = allCues[i + 1]?.c.start ?? Infinity;
  const end = Math.min(c.start + c.dur + 0.25, next - 0.05);
  vtt += `${++n}\n${ts(c.start)} --> ${ts(end)}\n<v ${CAST.voices[b.speaker].label}>${wrap(c.text)}\n\n`;
});
writeFileSync(join(OUT, `${lesson}-${bite}.vtt`), vtt);
const chapters = [];
for (const b of tl) if (!chapters.length || chapters.at(-1).part !== b.part) chapters.push({ part: b.part, start: b.start, end: b.end }); else chapters.at(-1).end = b.end;
writeFileSync(join(OUT, `${lesson}-${bite}.chapters.vtt`), 'WEBVTT\n\n' + chapters.map((c, i) => `${i + 1}\n${ts(c.start)} --> ${ts(c.end)}\n${c.part}\n`).join('\n'));

const fmt = (s) => `${Math.floor(s / 60)}:${(s % 60).toFixed(1).padStart(4, '0')}`;
console.log(`${lesson} ${bite} · ${fmt(t)} · ${tl.length} beats · ${audio.length} clips (script estimate ${fmt(EP.seconds)})`);
for (const b of tl) console.log(`  ${fmt(b.start)}–${fmt(b.end)}  ${b.id}  ${b.speaker.padEnd(8)} ${b.cues.map((c) => c.dur.toFixed(1)).join('+')}`);
