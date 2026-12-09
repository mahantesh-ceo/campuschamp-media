// Line by Line engine · core: maths, easing, seeded randomness, colour, and the timeline cursor.
// Everything is a pure function of time t (seconds), so any frame can be drawn in any order.
const E = (self.E = self.E || {});

E.clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
E.lerp = (a, b, k) => a + (b - a) * k;
E.seg = (t, a, b) => E.clamp((t - a) / (b - a)); // 0 before a, 1 after b
E.ease = {
  lin: (x) => x,
  io: (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2), // in-out cubic
  out: (x) => 1 - Math.pow(1 - x, 3),
  in: (x) => x * x * x,
  sine: (x) => -(Math.cos(Math.PI * x) - 1) / 2,
  back: (x) => { const c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); }, // overshoot
  spring: (x) => (x >= 1 ? 1 : 1 - Math.exp(-6 * x) * Math.cos(x * 9)),
};
// eased progress between a and b
E.r = (t, a, b, ease = 'io') => E.ease[ease](E.seg(t, a, b));
// in-hold-out envelope: rises over [a, a+fi], falls over [b-fo, b]
E.env = (t, a, b, fi = 0.35, fo = 0.35) => Math.min(E.r(t, a, a + fi, 'out'), 1 - E.r(t, b - fo, b, 'in'));
E.rng = (seed) => { let s = seed % 2147483647; if (s <= 0) s += 2147483646; return () => (s = (s * 16807) % 2147483647) / 2147483647; };
// smooth deterministic noise in [-1, 1]
E.noise = (x, seed = 1) => { const i = Math.floor(x), f = x - i, h = (n) => { const v = Math.sin((n + seed * 101.3) * 127.1) * 43758.5453; return (v - Math.floor(v)) * 2 - 1; }; const u = f * f * (3 - 2 * f); return h(i) * (1 - u) + h(i + 1) * u; };
E.hex = (h) => { const n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; };
E.mix = (a, b, k) => { const A = E.hex(a), B = E.hex(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * k).toString(16).padStart(2, '0')).join(''); };
E.lighten = (h, k) => E.mix(h, '#ffffff', k);
E.darken = (h, k) => E.mix(h, '#000000', k);
E.f = (n) => (Math.round(n * 10) / 10).toString(); // short number for SVG strings
E.esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// ---------- timeline cursor ----------
// TL = the built timeline (build.mjs). Beats are re-timed to the real voice clips, so every scene asks the
// timeline where things are instead of hard-coding seconds.
E.TL = null;
E.setTimeline = (tl) => {
  E.TL = tl;
  E.B = {};
  tl.beats.forEach((b, i) => { b.index = i; E.B[b.id] = b; });
};
E.beat = (id) => { const b = E.B[id]; if (!b) throw new Error('no beat ' + id); return b; };
// time of a cue: 'start' | 'end' | 'speech' | 'speechEnd' | number (sentence index start) | [i, 'end'] (sentence end)
E.at = (id, which = 'start', off = 0) => {
  const b = E.beat(id);
  let v;
  if (which === 'start') v = b.start; else if (which === 'end') v = b.end;
  else if (which === 'speech') v = b.speechStart ?? b.start; else if (which === 'speechEnd') v = b.speechEnd ?? b.end;
  else if (typeof which === 'number') v = (b.cues[which] || b.cues.at(-1)).start;
  else if (Array.isArray(which)) { const c = b.cues[which[0]]; v = which[1] === 'end' ? c.start + c.dur : c.start + c.dur * which[1]; }
  return v + off;
};
// word timing inside a sentence: proportional to characters (good to ~0.1 s for short sentences)
E.word = (id, cue, word, off = 0) => {
  const c = E.beat(id).cues[cue]; const i = c.text.toLowerCase().indexOf(word.toLowerCase());
  return c.start + c.dur * Math.max(0, i) / c.text.length + off;
};
// who is speaking at t, and how open their mouth is (0..1), from the clip loudness
E.voiceAt = (t) => {
  for (const b of E.TL.beats) {
    if (t < b.start - 0.1 || t > b.end) continue;
    for (const c of b.cues) {
      if (t >= c.start && t < c.start + c.dur) {
        const k = (t - c.start) * E.TL.fps; const i = Math.floor(k), fr = k - i;
        const v = (c.env[i] ?? 0) * (1 - fr) + (c.env[i + 1] ?? 0) * fr;
        return { speaker: b.speaker, level: v };
      }
    }
  }
  return null;
};
E.mouth = (who, t) => {
  // a little lookahead so the lips lead the sound slightly (reads as in sync on screen)
  const v = E.voiceAt(t + 0.03);
  if (!v || v.speaker !== who) return 0;
  const m = E.clamp((v.level - 0.12) / 0.6);
  return E.clamp(m * (0.75 + 0.25 * E.noise(t * 9, who.length)));
};
// blinking: a seeded blink every 2.5–5 s, 0.16 s long
E.blink = (t, seed = 1) => {
  const r = E.rng(seed * 977 + 13); let s = r() * 2;
  while (s < t + 1) { const d = t - s; if (d >= 0 && d < 0.16) return Math.sin((d / 0.16) * Math.PI); s += 2.5 + r() * 2.5; }
  return 0;
};
