// Episode 3 "Why Python?": narrator-led, same look as Episodes 1 and 2 (the art kit below is copied from c2.js).
// C needs six lines, Python one; the reasons tick off on a checklist (readable, high-level, free and open source,
// libraries, portable, + exam extras); one medicine's journey through pharmacy; then who reads the line? (Episode 4).
(function () {
  const A = E.at, W = E.word, r = E.r, seg = E.seg, env = E.env, f = E.f;
  const C = { cyan: '#5CC8FF', pink: '#FF6FB5', orange: '#FF9F43', mint: '#5EE0B0', amber: '#FFC94A', lilac: '#C9C7FF', white: '#FFFFFF', ice: '#BFE9FF' };
  const STEP_COL = [C.cyan, C.pink, C.orange, C.mint];
  const STEPS = ['Write the drug name', 'Write the dose', 'Work out how often', 'Print the label'];
  // springy pop-in: 0 before t0, overshoots, settles at 1
  const pop = (t, t0, k = 1) => { const x = t - t0; if (x <= 0) return 0; return 1 - Math.exp(-7 * x / k) * Math.cos(13 * x / k); };
  const put = (x, y, s, svg, rot = 0) => `<g transform="translate(${f(x)} ${f(y)}) rotate(${f(rot)}) scale(${(Math.max(0, s) * 1000 | 0) / 1000})">${svg}</g>`;
  const txt = (x, y, s, size, col, w = 800, fam = 'Gabarito', anchor = 'middle', op = 1) =>
    `<text x="${f(x)}" y="${f(y)}" font-family="${fam}" font-weight="${w}" font-size="${size}" fill="${col}" text-anchor="${anchor}" opacity="${op.toFixed(3)}">${s}</text>`;

  // ---------- background: deep space indigo with stars and two soft nebula glows ----------
  function sky(T, id, hue = 0, dim = 0) {
    const top = E.mix('#1A1458', '#3A1E5E', hue), bot = E.mix('#0B0A2A', '#170B2C', hue);
    return `<defs><radialGradient id="${id}" cx="0.5" cy="0.42" r="0.9"><stop offset="0" stop-color="${E.mix('#3B3192', '#5A2E7E', hue)}"/><stop offset="0.55" stop-color="${top}"/><stop offset="1" stop-color="${bot}"/></radialGradient></defs>
      <rect x="-400" y="-400" width="2720" height="1880" fill="url(#${id})"/>
      ${E.glow(380, 260, 360, E.mix('#7B5CFF', '#FF6FB5', hue), 0.22)}${E.glow(1600, 860, 420, E.mix('#2EC4D6', '#FF9F43', hue), 0.16)}
      ${E.motes(41, 70, [-200, -200, 2320, 1480], '#E0E4FF', T, 3.2, 0.55)}
      ${dim ? `<rect x="-400" y="-400" width="2720" height="1880" fill="#07061C" opacity="${dim.toFixed(3)}"/>` : ''}`;
  }

  // a little planet the characters stand on (Kurzgesagt-style horizon)
  function ground(T, id, col = '#5B4FC4') {
    return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${E.lighten(col, 0.12)}"/><stop offset="0.08" stop-color="${col}"/><stop offset="1" stop-color="#1A1458"/></linearGradient></defs>
      <circle cx="960" cy="2400" r="1700" fill="url(#${id})"/>
      <circle cx="960" cy="2400" r="1696" fill="none" stroke="#B9B2FF" stroke-width="5" opacity="0.5"/>
      ${[1620, 1540, 1450].map((rr, i) => `<circle cx="960" cy="2400" r="${rr}" fill="none" stroke="#FFFFFF" stroke-width="${10 - i * 3}" opacity="0.05"/>`).join('')}
      ${[[300, 5], [1640, 7], [760, 3]].map(([x, sd]) => { const y = 2400 - Math.sqrt(1700 * 1700 - (x - 960) ** 2); return `<ellipse cx="${x}" cy="${f(y + 4)}" rx="${18 + sd * 3}" ry="${8 + sd}" fill="#2A2275"/><ellipse cx="${x - 4}" cy="${f(y)}" rx="${12 + sd * 2}" ry="${6 + sd}" fill="#7468E0"/>`; }).join('')}`;
  }

  // ---------- the computer: a friendly monitor with a face ----------
  // o: { face: 'open'|'happy'|'frozen'|'worried', look: -1..1, blink: 0..1, shake, glow, frost: 0..1, slot }
  function computer(T, o = {}) {
    const look = (o.look || 0) * 14, bl = o.blink || 0, face = o.face || 'open';
    const body = '#6E62F5', bodyHi = '#9C93FF', bodyLo = '#463BC4';
    let eyes = '';
    if (face === 'happy') eyes = [-62, 62].map((x) => `<path d="M${x - 26},12 Q${x},-22 ${x + 26},12" fill="none" stroke="#FFFFFF" stroke-width="13" stroke-linecap="round"/>`).join('');
    else if (face === 'frozen') eyes = [-62, 62].map((x) => `<rect x="${x - 26}" y="-6" width="52" height="12" rx="6" fill="#DFF4FF"/>`).join('');
    else {
      const h = 64 * (1 - 0.92 * bl) * (face === 'worried' ? 0.85 : 1);
      eyes = [-62, 62].map((x) => `<rect x="${x - 23}" y="${f(-h / 2)}" width="46" height="${f(h)}" rx="23" fill="#FFFFFF"/>` +
        (h > 20 ? `<circle cx="${f(x + look)}" cy="${f(4 + (face === 'worried' ? -6 : 0))}" r="13" fill="#1B1748"/>` : '')).join('') +
        (face === 'worried' ? [-62, 62].map((x, i) => `<path d="M${x - 26},${-48 + (i ? -8 : 8)} L${x + 26},${-48 + (i ? 8 : -8)}" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round"/>`).join('') : '');
    }
    const mouth = face === 'happy' ? `<path d="M-34,58 Q0,92 34,58" fill="#FF6FB5" stroke="#FFFFFF" stroke-width="6"/>`
      : face === 'frozen' ? `<path d="M-30,66 L-15,58 L0,66 L15,58 L30,66" fill="none" stroke="#DFF4FF" stroke-width="7" stroke-linejoin="round"/>`
      : face === 'worried' ? `<path d="M-24,72 Q0,56 24,72" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/>`
      : `<path d="M-26,60 Q0,80 26,60" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/>`;
    const scr = face === 'frozen' ? '#2B4C8F' : '#1E1A5C';
    const scan = face === 'frozen' ? Array.from({ length: 9 }, (_, i) => `<rect x="-150" y="${-100 + i * 23}" width="300" height="3" fill="#BFE9FF" opacity="0.12"/>`).join('') : '';
    const frost = o.frost ? `<g opacity="${o.frost.toFixed(3)}">${[[-200, -150, 0], [200, -150, 90], [200, 150, 180], [-200, 150, 270]].map(([x, y, a]) =>
      `<g transform="translate(${x} ${y}) rotate(${a})"><path d="M0,0 L70,0 M0,0 L0,70 M0,0 L48,48 M22,0 L30,-10 M0,22 L-10,30 M30,30 L44,24" stroke="#E6F7FF" stroke-width="6" stroke-linecap="round"/></g>`).join('')}</g>` : '';
    return `<g>
      <ellipse cx="0" cy="250" rx="230" ry="26" fill="#05041A" opacity="0.35"/>
      <rect x="-34" y="150" width="68" height="70" fill="${bodyLo}"/>
      <path d="M-120,248 Q-120,214 -80,214 L80,214 Q120,214 120,248 Z" fill="${body}"/><path d="M-120,248 L120,248" stroke="${bodyLo}" stroke-width="8"/>
      <rect x="-210" y="-160" width="420" height="320" rx="46" fill="${bodyLo}"/>
      <rect x="-210" y="-170" width="420" height="320" rx="46" fill="${body}"/>
      <path d="M-164,-170 L164,-170 Q210,-170 210,-124" fill="none" stroke="${bodyHi}" stroke-width="10" stroke-linecap="round" opacity="0.8"/>
      <rect x="-170" y="-130" width="340" height="240" rx="28" fill="${scr}"/>
      ${o.glow ? `<rect x="-170" y="-130" width="340" height="240" rx="28" fill="${C.mint}" opacity="${(0.25 * o.glow).toFixed(3)}"/>` : ''}
      ${scan}<g transform="translate(0 -18)">${eyes}${mouth}</g>
      <circle cx="0" cy="132" r="7" fill="${o.glow ? C.mint : '#B7B0FF'}"/>
      ${o.slot ? `<rect x="-120" y="${150}" width="240" height="16" rx="8" fill="#14113F"/>` : ''}
      ${frost}</g>`;
  }

  // a simple person (Kurzgesagt-like): big round head, small body. tired: 0..1 droops the eyes and head
  function person(T, tired = 0, skin = '#8D5634', top = '#C7848F') {
    const lid = E.clamp(tired) * 0.9, tilt = Math.sin(T * 1.6) * 3 * tired + tired * 10;
    return `<g><ellipse cx="0" cy="210" rx="110" ry="18" fill="#05041A" opacity="0.3"/>
      <path d="M-80,210 Q-86,70 0,64 Q86,70 80,210 Z" fill="${top}"/>
      <g transform="rotate(${f(tilt)} 0 40)">
        <circle cx="0" cy="-20" r="80" fill="${skin}"/>
        <path d="M-84,-26 Q-80,-112 0,-108 Q82,-110 84,-28 Q60,-70 0,-74 Q-50,-72 -84,-26Z" fill="#1B1433"/>
        ${[-30, 30].map((x) => `<ellipse cx="${x}" cy="-14" rx="11" ry="${f(14 * (1 - lid))}" fill="#1B1433"/><rect x="${x - 14}" y="${f(-30)}" width="28" height="${f(16 * lid + 1)}" fill="${skin}"/>`).join('')}
        <path d="M-16,26 Q0,${f(34 - tired * 12)} 16,26" fill="none" stroke="#3A1F14" stroke-width="5" stroke-linecap="round"/>
      </g></g>`;
  }

  // a coloured step block: number disc + text
  function stepBlock(i, w = 560, text = null, size = 38) {
    const col = STEP_COL[i];
    return `<g><rect x="4" y="8" width="${w}" height="96" rx="26" fill="#05041A" opacity="0.35"/>
      <rect x="0" y="0" width="${w}" height="96" rx="26" fill="${col}"/>
      <rect x="0" y="0" width="${w}" height="48" rx="26" fill="#FFFFFF" opacity="0.14"/>
      <circle cx="52" cy="48" r="30" fill="#14113F"/>${txt(52, 61, String(i + 1), 36, '#FFFFFF', 800)}
      ${txt(104, 48 + size * 0.36, text || E.esc(STEPS[i]), size, '#14113F', 700, 'Lexend', 'start')}</g>`;
  }

  // the printed label
  function label(T, k = 1, dose = 'Take 1 tablet') {
    return `<g><rect x="-170" y="0" width="340" height="${f(200 * k)}" rx="14" fill="#FFFFFF"/>
      <g opacity="${seg(k, 0.5, 1).toFixed(3)}">
      <rect x="-170" y="0" width="340" height="40" rx="14" fill="${C.mint}"/><rect x="-170" y="24" width="340" height="16" fill="${C.mint}"/>
      ${txt(0, 29, 'CAMPUS PHARMACY', 22, '#0B4A3A', 800)}
      ${txt(-146, 84, 'Paracetamol 500 mg', 26, '#14113F', 700, 'Lexend', 'start')}${txt(-146, 124, dose, 24, '#14113F', 500, 'Lexend', 'start')}${txt(-146, 162, '3 times a day, after food', 24, '#14113F', 500, 'Lexend', 'start')}</g></g>`;
  }

  // a speech bubble with text
  function bubble(x, y, s, text, col = '#FFFFFF', ink = '#14113F', size = 40, tail = [-40, 60]) {
    const w = text.length * size * 0.56 + 60, h = size * 1.9;
    return put(x, y, s, `<path d="M${f(-w / 2 + 30)},${f(h / 2 - 2)} L${tail[0]},${tail[1]} L${f(-w / 2 + 80)},${f(h / 2 - 2)}Z" fill="${col}"/>
      <rect x="${f(-w / 2)}" y="${f(-h / 2)}" width="${f(w)}" height="${f(h)}" rx="${f(h / 2)}" fill="${col}"/>${txt(0, size * 0.36, E.esc(text), size, ink, 700, 'Lexend')}`);
  }

  // the prescription card
  function rx(T, lit = [1, 1, 1]) {
    const L = ['Paracetamol 500 mg', 'Take 1 tablet', '3 times a day, after food'];
    return `<g><rect x="-290" y="-300" width="580" height="600" rx="22" fill="#05041A" opacity="0.3" transform="translate(10 14)"/>
      <rect x="-290" y="-300" width="580" height="600" rx="22" fill="#FFF8EC"/>
      <rect x="-290" y="-300" width="580" height="70" rx="22" fill="${C.mint}"/><rect x="-290" y="-256" width="580" height="26" fill="${C.mint}"/>
      <text x="0" y="-252" font-family="Gabarito" font-weight="800" font-size="30" fill="#0B4A3A" text-anchor="middle">CAMPUS PHARMACY</text>
      <text x="-240" y="-150" font-family="Gabarito" font-weight="800" font-size="72" fill="#4F46E5">R<tspan font-size="44" dy="16">x</tspan></text>
      ${L.map((s, i) => `<g opacity="${(0.25 + 0.75 * lit[i]).toFixed(3)}"><circle cx="-230" cy="${-58 + i * 92}" r="22" fill="${STEP_COL[i]}"/><text x="-230" y="${-49 + i * 92}" font-family="Gabarito" font-weight="800" font-size="26" fill="#14113F" text-anchor="middle">${i + 1}</text>
        <text x="-190" y="${-47 + i * 92}" font-family="Lexend" font-weight="600" font-size="32" fill="#14113F">${E.esc(s)}</text></g>`).join('')}
      <path d="M60,220 q30,-30 60,0 t60,0" fill="none" stroke="#4F46E5" stroke-width="5" stroke-linecap="round"/></g>`;
  }

  const MONO = 'JetBrains Mono';
  const shots = [];
  const darken = (h, k) => E.mix(h, '#000000', k);
  const pill = (x, y, s, text, bg, ink, size = 40, op = 1) => {
    const wd = text.length * size * 0.56 + size * 1.6, h = size * 1.7;
    return `<g opacity="${op.toFixed(3)}">${put(x, y, s, `<rect x="${f(-wd / 2)}" y="${f(-h / 2)}" width="${f(wd)}" height="${f(h)}" rx="${f(h / 2)}" fill="${bg}"/>${txt(0, size * 0.36, E.esc(text), size, ink, 800)}`)}</g>`;
  };
  const newWord = (x, y, k) => (k > 0 ? put(x, y, k, `<rect x="-120" y="-34" width="240" height="64" rx="32" fill="${C.mint}"/>${txt(0, 10, 'New word', 32, '#0B4A3A', 800)}`) : '');
  const ADV = { M: 0.92, W: 0.95, I: 0.34, ' ': 0.34, G: 0.78, O: 0.8, C: 0.72, D: 0.76, E: 0.62, L: 0.58, A: 0.74, N: 0.76, U: 0.74, R: 0.7, P: 0.68 };
  // big headline word, letter by letter (each letter pops on its own)
  function bigWord(T, word, cx, y, size, t0, step = 0.03) {
    const adv = word.split('').map((ch) => (ADV[ch] || 0.7) * size), tot = adv.reduce((a, b) => a + b, 0);
    let x = cx - tot / 2, o = '';
    word.split('').forEach((ch, i) => { const k = pop(T, t0 + i * step, 0.8); if (k > 0 && ch !== ' ') o += put(x + adv[i] / 2, y, k, txt(0, 0, ch, size, STEP_COL[i % 4], 800)); x += adv[i]; });
    return o;
  }
  const fadeTo = (T, end) => { const o = seg(T, end - 1.0, end); return o > 0 ? `<rect x="-400" y="-400" width="2720" height="1880" fill="#07061C" opacity="${o.toFixed(3)}"/>` : ''; };

  // ---------- switch (toggle) ----------
  function toggle(on, w = 52, glowK = 1) {
    const h = w / 2, kx = on ? w / 2 - h / 2 : -w / 2 + h / 2;
    return `<rect x="${f(-w / 2)}" y="${f(-h / 2)}" width="${f(w)}" height="${f(h)}" rx="${f(h / 2)}" fill="${on ? C.cyan : '#2A2275'}"/>` +
      (on && glowK ? `<rect x="${f(-w / 2)}" y="${f(-h / 2)}" width="${f(w)}" height="${f(h)}" rx="${f(h / 2)}" fill="none" stroke="#BFE9FF" stroke-width="${f(w / 26)}" opacity="${(0.6 * glowK).toFixed(3)}"/>` : '') +
      `<circle cx="${f(kx)}" cy="0" r="${f(h * 0.38)}" fill="${on ? '#FFFFFF' : '#6E62F5'}"/>`;
  }

  // ---------- shared pieces for Episode 3 ----------
  const CW = 0.602; // JetBrains Mono advance per em
  const TEAL = '#3DD6C6';
  // the medicine glyph: three linked hexagon rings
  function hexRing(cx, cy, rr, col, sw) {
    let d = '';
    for (let i = 0; i < 6; i++) { const a = Math.PI / 6 + i * Math.PI / 3; d += `${i ? 'L' : 'M'}${f(cx + Math.cos(a) * rr)},${f(cy + Math.sin(a) * rr)}`; }
    return `<path d="${d}Z" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linejoin="round"/>`;
  }
  function glyph(col = TEAL, glowK = 0) {
    const R = 40, dx = R * Math.sqrt(3);
    return (glowK > 0 ? E.glow(0, 0, 150, col, 0.5 * glowK) : '') +
      `<g>${hexRing(-dx / 2, 18, R, '#0B4A44', 16)}${hexRing(dx / 2, 18, R, '#0B4A44', 16)}${hexRing(0, 18 - R * 1.5, R, '#0B4A44', 16)}` +
      `${hexRing(-dx / 2, 12, R, col, 12)}${hexRing(dx / 2, 12, R, col, 12)}${hexRing(0, 12 - R * 1.5, R, col, 12)}` +
      `<circle cx="${f(dx / 2 + R)}" cy="12" r="10" fill="${C.pink}"/><circle cx="${f(-dx / 2 - R)}" cy="12" r="10" fill="${C.amber}"/></g>`;
  }
  // a dark code tile; lines: [[text, colour], ...]; typed: characters shown in total
  function tile(w, h, title, titleCol, lines, size, typed = 1e9, caret = false, T = 0) {
    let o = `<rect x="${f(-w / 2 + 8)}" y="${f(-h / 2 + 12)}" width="${f(w)}" height="${f(h)}" rx="28" fill="#05041A" opacity="0.4"/>
      <rect x="${f(-w / 2)}" y="${f(-h / 2)}" width="${f(w)}" height="${f(h)}" rx="28" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="4"/>
      ${[0, 1, 2].map((i) => `<circle cx="${f(-w / 2 + 40 + i * 30)}" cy="${f(-h / 2 + 34)}" r="9" fill="${['#8B87F5', '#6E62F5', '#463BC4'][i]}"/>`).join('')}
      ${txt(w / 2 - 36, -h / 2 + 48, E.esc(title), 38, titleCol, 800, 'Gabarito', 'end')}`;
    let left = typed, lastX = 0, lastY = 0;
    lines.forEach(([s, col], i) => {
      const n = Math.max(0, Math.min(s.length, left)); left -= s.length + 1;
      const y = -h / 2 + 110 + i * size * 1.45;
      if (n > 0) o += `<text x="${f(-w / 2 + 44)}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="${size}" fill="${col}" xml:space="preserve">${E.esc(s.slice(0, n))}</text>`;
      if (left + s.length + 1 > 0) { lastX = -w / 2 + 44 + n * size * CW; lastY = y; }
    });
    if (caret && Math.sin(T * 9) > 0) o += `<rect x="${f(lastX + 2)}" y="${f(lastY - size * 0.8)}" width="5" height="${f(size)}" fill="#FFFFFF" opacity="0.9"/>`;
    return o;
  }
  // the output strip under a code tile
  const outStrip = (w, text, k) => `<g opacity="${E.clamp(k).toFixed(3)}"><rect x="${f(-w / 2)}" y="-34" width="${f(w)}" height="68" rx="20" fill="#14113F" stroke="${C.mint}" stroke-width="3"/>${txt(-w / 2 + 24, -8 + 4, 'OUTPUT', 18, C.mint, 800, 'Gabarito', 'start')}${txt(-w / 2 + 130, 12, E.esc(text), 34, '#FFFFFF', 600, MONO, 'start')}</g>`;
  const PY_LINE = 'print("Drug: Paracetamol")';
  const C_LINES = [['#include <stdio.h>', '#FF9F43'], ['', '#E0E4FF'], ['int main(void) {', '#C9C7FF'], ['    printf("Drug: Paracetamol\\n");', '#E0E4FF'], ['    return 0;', '#C9C7FF'], ['}', '#C9C7FF']];
  const pyTile = (typed = 1e9, caret = false, T = 0, w = 800) => tile(w, 190, 'Python', C.cyan, [[PY_LINE, C.cyan]], 44, typed, caret, T);
  const LANG_NAMES = ['Ruby', 'Go', 'Rust', 'Swift', 'Kotlin', 'R', 'PHP', 'Perl', 'Fortran', 'COBOL', 'Pascal', 'Lisp', 'Haskell', 'Scala', 'Dart', 'Julia', 'MATLAB', 'Lua', 'C++', 'C#', 'TypeScript', 'SQL', 'BASIC', 'Ada', 'Prolog', 'Erlang', 'Clojure', 'Java', 'C', 'JavaScript', 'Assembly', 'Delphi'];

  // ---------- c3-01: hundreds of languages; the syllabus picked one ----------
  shots.push({ id: 'open', from: 'c3-01', draw(lt, c) {
    const T = c.t, s0 = A('c3-01', 0), pick = A('c3-01', 1), why = A('c3-01', 2), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 520, z: 1.0 }], [pick, { x: 960, y: 520, z: 1.04 }], [end + 0.5, { x: 960, y: 500, z: 1.12 }]]), T, 0.6);
    let w = sky(T, 'skyO', 0.12, 0) + ground(T, 'gO');
    const fadeOthers = seg(T, pick + 0.1, pick + 1.0), rg = E.rng32(51);
    LANG_NAMES.forEach((name, i) => {
      const x0 = 90 + rg() * 1740, y0 = 120 + rg() * 560, sz = 28 + rg() * 18, ph = rg() * 6;
      const k = pop(T, 0.05 + i * 0.025, 0.9); if (k <= 0) return;
      const x = x0 + Math.sin(T * 0.6 + ph) * 18, y = y0 + Math.cos(T * 0.5 + ph) * 12 - fadeOthers * 60;
      if (Math.abs(x - 960) < 260 && Math.abs(y - 470) < 120) return;
      w += `<g opacity="${((1 - 0.85 * fadeOthers) * 0.9).toFixed(3)}">${pill(x, y, Math.min(1, k), name, darken(STEP_COL[i % 4], 0.15), '#14113F', sz)}</g>`;
    });
    const pk = pop(T, 0.1, 1.0), beat = 1 + 0.08 * Math.max(0, Math.sin((T - pick) * 6)) * env(T, pick, pick + 1.0, 0.1, 0.4);
    if (pk > 0) w += E.glow(960, 470, 260 + 60 * fadeOthers, C.cyan, 0.3 + 0.25 * fadeOthers) + pill(960, 470, pk * 1.6 * beat, 'Python', C.cyan, '#14113F', 56);
    const hq = pop(T, 0.2, 1.0), wob = env(T, why - 0.1, why + 0.9, 0.1, 0.4) * Math.sin((T - why) * 14) * 4;
    if (hq > 0) w += put(960, 160, hq, `<rect x="-330" y="-64" width="660" height="112" rx="56" fill="${C.amber}"/>${txt(0, 18, 'Why Python?', 64, '#2A1A00', 800)}`, wob);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-02 .. c3-04: the race, C against Python ----------
  shots.push({ id: 'race', from: 'c3-02', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('c3-02', 0), show = A('c3-02', 1), cs = A('c3-03', 0), all = A('c3-03', 1), ps = A('c3-04', 0), one = A('c3-04', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 500, z: 1.06 }], [cs - 0.2, { x: 960, y: 520, z: 1.0 }], [one, { x: 960, y: 520, z: 1.0 }], [end + 0.5, { x: 960, y: 530, z: 1.03 }]]), T, 0.5);
    let w = sky(T, 'skyR', 0.0, 0.3);
    // the task card
    const tk = pop(T, show - 0.2, 1.0), up = r(T, cs - 0.4, cs + 0.3, 'io');
    if (tk > 0) {
      const y = E.lerp(400, 120, up), s = E.lerp(1.15, 0.78, up);
      w += put(960, y, tk * s, `<rect x="-380" y="-88" width="760" height="176" rx="30" fill="#FFF8EC"/>
        ${txt(0, -26, 'Show this on the screen:', 36, '#4F46E5', 700, 'Lexend')}
        <rect x="-300" y="4" width="600" height="62" rx="16" fill="#14113F"/>${txt(0, 48, 'Drug: Paracetamol', 36, '#FFFFFF', 600, MONO)}`);
    }
    // C: six lines, typed fast
    const ck = pop(T, cs - 0.1, 1.0);
    const cTot = C_LINES.reduce((a, [s]) => a + s.length + 1, 0), cTyped = Math.floor(E.clamp((T - cs) / 2.4) * cTot);
    const pyIn = r(T, ps - 0.3, ps + 0.3, 'out');
    if (ck > 0) {
      const x = E.lerp(960, 500, pyIn);
      w += put(x, 560, Math.min(1, ck) * 0.92, tile(860, 560, 'C', '#C9C7FF', C_LINES, 32, cTyped, cTyped < cTot, T));
      // bracket + "6 lines"
      const bk = r(T, all - 0.1, all + 0.6);
      if (bk > 0) {
        const bx = x + 0.92 * 430 + 24, y0 = 560 - 0.92 * 280 + 70, y1 = 560 + 0.92 * 280 - 30;
        w += `<path d="M${f(bx)},${f(y0)} q24,0 24,24 L${f(bx + 24)},${f(E.lerp(y0 + 24, y1 - 24, bk))}" fill="none" stroke="#C9C7FF" stroke-width="8" stroke-linecap="round"/>`;
        if (bk > 0.9) w += `<path d="M${f(bx)},${f(y1)} q24,0 24,-24" fill="none" stroke="#C9C7FF" stroke-width="8" stroke-linecap="round"/>`;
      }
      const lk = pop(T, all + 0.4, 0.9);
      if (lk > 0) w += pill(x, 920, lk, '6 lines', '#C9C7FF', '#14113F', 40);
      if (T > all + 0.8 && T < ps) { const k = seg(T, all + 0.8, all + 1.6); w += txt(x, 245, '...just to show one line', 32, '#C9C7FF', 600, 'Lexend', 'middle', k * (1 - seg(T, ps - 0.4, ps))); }
    }
    // Python: one line, and its output
    if (pyIn > 0) {
      const typed = Math.floor(E.clamp((T - ps - 0.4) / 1.0) * PY_LINE.length);
      w += put(1410, 470, 0.92 * pop(T, ps - 0.3, 1.0), pyTile(typed, typed < PY_LINE.length, T, 820));
      const ok = r(T, one - 0.3, one + 0.2);
      if (ok > 0) w += put(1410, 640, 1, outStrip(700, 'Drug: Paracetamol', ok));
      const lk = pop(T, one + 0.5, 0.9);
      if (lk > 0) w += pill(1410, 920, lk, '1 line', C.cyan, '#14113F', 40);
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-05 .. c3-13: the reasons, ticked off on a checklist ----------
  const ROWS = ['Simple and readable', 'High-level', 'Free and open source', 'Libraries', 'Portable'];
  const EXAM_ROWS = ['Object-oriented', 'Large community'];
  function checklist(T, ticks, examK) {
    let o = `<rect x="-290" y="-388" width="580" height="${f(640 + 170 * Math.min(1, examK))}" rx="30" fill="#05041A" opacity="0.4" transform="translate(8 12)"/>
      <rect x="-290" y="-388" width="580" height="${f(640 + 170 * Math.min(1, examK))}" rx="30" fill="#FFF8EC"/>
      <rect x="-290" y="-388" width="580" height="86" rx="30" fill="${C.cyan}"/><rect x="-290" y="-330" width="580" height="28" fill="${C.cyan}"/>
      ${txt(0, -330, 'WHY PYTHON', 40, '#0B2A4A', 800)}`;
    ROWS.forEach((s, i) => {
      const k = E.clamp(ticks[i]), y = -240 + i * 100;
      o += `<rect x="-240" y="${y - 28}" width="56" height="56" rx="14" fill="${k > 0 ? STEP_COL[i % 4] : '#E7E1F7'}"/>`;
      if (k > 0) { const p = E.clamp(k * 1.4); o += `<path d="M-226,${y} L-214,${y + 14} M-214,${y + 14} L-196,${y - 14}" fill="none" stroke="#14113F" stroke-width="9" stroke-linecap="round" stroke-dasharray="60" stroke-dashoffset="${f(60 * (1 - p))}"/>`; }
      o += txt(-160, y + 13, E.esc(s), 36, '#14113F', k > 0 ? 700 : 500, 'Lexend', 'start', k > 0 ? 1 : 0.35);
    });
    if (examK > 0) {
      o += `<g opacity="${Math.min(1, examK).toFixed(3)}" transform="translate(0 ${f(262)}) rotate(-2) scale(${f(Math.min(1.08, examK))})"><rect x="-250" y="-70" width="500" height="160" rx="10" fill="${C.amber}"/>
        ${txt(-224, -30, 'EXAM NOTE', 24, '#5A3B00', 800, 'Gabarito', 'start')}
        ${EXAM_ROWS.map((s, i) => txt(-224, 18 + i * 50, '+ ' + s, 34, '#2A1A00', 700, 'Lexend', 'start')).join('')}</g>`;
    }
    return o;
  }
  const CLX = 1520, CLY = 470, SX = 640; // checklist centre; the left stage's centre x
  shots.push({ id: 'reasons', from: 'c3-05', xfade: 0.5, draw(lt, c) {
    const T = c.t, end = c.shot.end;
    const r1 = A('c3-05', 0), r1b = A('c3-05', 1), easy = A('c3-05', 2);
    const nm = A('c3-06', 0), pop1 = A('c3-06', 1), fun = A('c3-07', 0), snake = A('c3-07', 1);
    const r2 = A('c3-08', 0), hl = A('c3-08', 1), think = A('c3-08', 2), mem = W('c3-08', 2, 'memory');
    const r3 = A('c3-09', 0), free = A('c3-09', 1), anyone = A('c3-09', 2), use = W('c3-09', 2, 'use'), share = W('c3-09', 2, 'share'), impr = W('c3-09', 2, 'improve');
    const r4 = A('c3-10', 0), lib = A('c3-10', 1), ready = A('c3-10', 2), np = A('c3-11', 0), pd = A('c3-11', 1), mp = A('c3-11', 2);
    const r5 = A('c3-12', 0), port = A('c3-12', 1), same = A('c3-12', 2), wn = W('c3-12', 2, 'Windows'), mac = W('c3-12', 2, 'Mac'), lin = W('c3-12', 2, 'Linux');
    const ex = A('c3-13', 0), oop = A('c3-13', 1), com = A('c3-13', 2);
    const cam = E.drift(E.camPath(T, [[r1 - 0.5, { x: 960, y: 520, z: 1.03 }], [r1 + 0.6, { x: 960, y: 520, z: 1.0 }], [end + 0.5, { x: 960, y: 520, z: 1.0 }]]), T, 0.45);
    let w = sky(T, 'skyRs', 0.04, 0.15);
    // checklist
    const ck = pop(T, r1 - 0.2, 1.0), clOut = seg(T, end - 0.6, end);
    const ticks = [r1b + 0.2, hl + 0.2, free + 0.3, lib + 0.2, port + 0.2].map((t0) => r(T, t0, t0 + 0.5));
    const examK = pop(T, ex - 0.1, 1.0);
    if (ck > 0) w += `<g opacity="${(1 - clOut).toFixed(3)}">${put(CLX + clOut * 300, CLY, Math.min(1, ck) * 0.92, checklist(T, ticks, examK))}</g>`;
    // which illustration is on the left stage: each lives from its own start to the next one's
    const scene = (a, b) => env(T, a - 0.25, b - 0.05, 0.35, 0.3);
    // 1. the Python line, easy to learn, easy to fix
    const s1 = scene(r1 - 0.4, nm);
    if (s1 > 0) {
      w += `<g opacity="${s1.toFixed(3)}">${put(SX, 400, 0.78, pyTile())}${put(SX, 530, 0.78, outStrip(700, 'Drug: Paracetamol', 1))}</g>`;
      const e1 = pop(T, easy - 0.1, 0.9), e2 = pop(T, W('c3-05', 2, 'easy to fix') - 0.1, 0.9);
      if (e1 > 0) w += pill(SX - 160, 700, e1 * s1, 'Easy to learn', C.mint, '#0B4A3A', 38);
      if (e2 > 0) w += pill(SX + 180, 700, e2 * s1, 'Easy to fix', C.mint, '#0B4A3A', 38);
    }
    // 2. the name card; popular; not the snake
    const s2 = scene(nm, r2);
    if (s2 > 0) {
      const k = pop(T, nm - 0.15, 1.0), fill = (t0) => r(T, t0, t0 + 0.4);
      const guido = W('c3-06', 0, 'Guido'), yr = W('c3-06', 0, 'first released');
      w += `<g opacity="${s2.toFixed(3)}">${put(SX, 330, Math.min(1, k) * 1.0, `<rect x="-330" y="-150" width="660" height="300" rx="20" fill="#05041A" opacity="0.35" transform="translate(10 12)"/>
        <rect x="-330" y="-150" width="660" height="300" rx="20" fill="#FFFFFF"/>
        <rect x="-330" y="-150" width="660" height="78" rx="20" fill="${C.cyan}"/><rect x="-330" y="-100" width="660" height="28" fill="${C.cyan}"/>
        ${txt(0, -94, 'PYTHON', 46, '#0B2A4A', 800)}
        ${txt(-290, -6, 'Created by', 28, '#6B6790', 600, 'Lexend', 'start', fill(guido - 0.2))}${txt(-290, 40, 'Guido van Rossum', 42, '#14113F', 700, 'Lexend', 'start', fill(guido))}
        ${txt(-290, 92, 'First released', 28, '#6B6790', 600, 'Lexend', 'start', fill(yr - 0.1))}${txt(120, 92, '1991', 42, '#4F46E5', 800, 'Gabarito', 'start', fill(yr + 0.3))}`)}`;
      // popularity: bars rise, Python tallest
      const pb = r(T, pop1 - 0.1, pop1 + 1.2, 'out'), barsOut = seg(T, fun - 0.3, fun + 0.2);
      if (pb > 0 && barsOut < 1) {
        const H = [150, 220, 110, 260, 180];
        H.forEach((h, i) => { const x = SX - 240 + i * 120, hh = h * pb * (i === 3 ? 1.25 : 1); w += `<rect x="${x - 40}" y="${f(860 - hh)}" width="80" height="${f(hh)}" rx="14" fill="${i === 3 ? C.cyan : '#5B4FC4'}" opacity="${(1 - barsOut).toFixed(3)}"/>`; });
        w += txt(SX - 240 + 3 * 120, 860 - 260 * 1.25 * pb - 24, 'Python', 34, C.cyan, 800, 'Gabarito', 'middle', pb * (1 - barsOut));
      }
      // the snake slides on; a comedy mask nudges it off
      const sn = r(T, fun + 0.1, fun + 0.8, 'out'), off = r(T, snake + 1.0, snake + 1.9, 'in');
      if (sn > 0 && off < 1) {
        const x = E.lerp(1100, SX + 60, sn) - off * 900, y = 700 + off * 60;
        const body = `<path d="M-160,20 C-120,-40 -60,60 0,10 S100,-40 150,0" fill="none" stroke="#3FBF6A" stroke-width="40" stroke-linecap="round"/><path d="M-160,20 C-120,-40 -60,60 0,10 S100,-40 150,0" fill="none" stroke="#7BE39A" stroke-width="12" stroke-linecap="round" opacity="0.6"/>
          <circle cx="166" cy="-4" r="34" fill="#3FBF6A"/><circle cx="174" cy="-14" r="9" fill="#FFFFFF"/><circle cx="177" cy="-14" r="4.5" fill="#14113F"/><path d="M198,6 l22,4 l-8,6 m8,-6 l-4,10" stroke="${C.pink}" stroke-width="4" fill="none" stroke-linecap="round"/>`;
        w += put(x, y, 1, body, off * -40);
      }
      const mk = pop(T, snake + 0.4, 0.9);
      if (mk > 0 && T < r2) {
        const push = r(T, snake + 0.9, snake + 1.9), mx = E.lerp(SX + 420, SX - 300, push), my = 690;
        w += put(mx, my, mk * (1 - seg(T, r2 - 0.5, r2)), `<path d="M-70,-60 Q0,-90 70,-60 Q86,20 0,74 Q-86,20 -70,-60Z" fill="${C.amber}"/><path d="M-40,-14 q14,-14 28,0 M12,-14 q14,-14 28,0" stroke="#2A1A00" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-36,18 Q0,52 36,18" fill="#2A1A00"/>`, Math.sin(T * 5) * 6);
      }
      w += '</g>';
    }
    // 3. high-level: a tower from the machine up to you
    const s3 = scene(r2, r3);
    if (s3 > 0) {
      const tw = r(T, r2 - 0.1, r2 + 0.8, 'out');
      let g = '';
      // the machine level: switches, 0 and 1
      g += `<rect x="${SX - 300}" y="740" width="600" height="120" rx="22" fill="#1E1A5C" stroke="#5B4FC4" stroke-width="4"/>`;
      for (let i = 0; i < 8; i++) g += `<g transform="translate(${SX - 250 + i * 72} 780)">${toggle(Math.sin(i * 2.1 + T * 3) > 0, 44, 0.4)}</g>` + txt(SX - 250 + i * 72, 840, Math.sin(i * 2.1 + T * 3) > 0 ? '1' : '0', 30, '#8B87F5', 800, MONO);
      g += txt(SX + 330, 812, 'the machine', 30, '#C9C7FF', 600, 'Lexend', 'start');
      // the ladder between
      g += `<path d="M${SX - 120},740 L${SX - 120},${f(E.lerp(740, 260, tw))} M${SX + 120},740 L${SX + 120},${f(E.lerp(740, 260, tw))}" stroke="#8B87F5" stroke-width="12" stroke-linecap="round"/>`;
      for (let i = 0; i < 6; i++) { const y = 700 - i * 80; if (y > E.lerp(740, 260, tw)) g += `<path d="M${SX - 120},${y} L${SX + 120},${y}" stroke="#8B87F5" stroke-width="10" stroke-linecap="round"/>`; }
      // you, at the top, with a medicine box and a dose card
      const yk = pop(T, r2 + 0.5, 1.0);
      if (yk > 0) {
        g += put(SX - 170, 150, yk * 0.62, person(T, 0, '#8D5634', '#C7848F'));
        g += put(SX + 30, 170, yk, `<rect x="-60" y="-40" width="120" height="80" rx="10" fill="#FFFFFF"/><rect x="-60" y="-40" width="120" height="22" rx="10" fill="${C.pink}"/>${txt(0, 22, '500 mg', 26, '#14113F', 800, 'Gabarito')}`, -6);
        g += txt(SX + 330, 190, 'you', 34, '#FFFFFF', 700, 'Lexend', 'start', Math.min(1, yk));
        g += txt(SX + 330, 232, 'medicines, doses', 28, '#C9C7FF', 600, 'Lexend', 'start', r(T, think, think + 0.5));
      }
      // Python climbs up next to you
      const cl = r(T, hl - 0.2, hl + 0.9, 'out');
      const py = E.lerp(700, 330, cl);
      g += pill(SX + 250, py, Math.min(1, pop(T, hl - 0.3, 0.9)), 'Python', C.cyan, '#14113F', 40);
      const tag = pop(T, hl + 0.6, 0.9);
      if (tag > 0) g += pill(SX, 470, tag, 'HIGH-LEVEL', C.amber, '#2A1A00', 46);
      // "not the machine's memory": the machine level dims
      const dm = r(T, mem - 0.1, mem + 0.4);
      if (dm > 0) g += `<rect x="${SX - 310}" y="730" width="620" height="140" rx="24" fill="#07061C" opacity="${(0.5 * dm).toFixed(3)}"/>`;
      w += `<g opacity="${s3.toFixed(3)}">${g}</g>`;
    }
    // 4. free and open source
    const s4 = scene(r3, r4);
    if (s4 > 0) {
      let g = put(SX, 420, 0.7, pyTile());
      const tg = pop(T, free - 0.2, 1.0), sw = Math.sin((T - free) * 4) * 14 * Math.exp(-Math.max(0, T - free) * 1.2);
      if (tg > 0) g += `<g transform="translate(${SX - 210} 150) rotate(${f(sw - 8)}) scale(${f(Math.min(1.2, tg))})"><path d="M0,-6 L0,40" stroke="#E0E4FF" stroke-width="4"/><path d="M-90,40 L90,40 L120,90 L90,140 L-90,140 Z" fill="${C.amber}"/><circle cx="-62" cy="90" r="12" fill="#1A1458"/>${txt(20, 112, '₹0', 66, '#2A1A00', 800)}</g>`;
      [[use, 'use', SX - 280, 640], [share, 'share', SX, 700], [impr, 'improve', SX + 280, 640]].forEach(([t0, s, x, y], i) => {
        const k = pop(T, t0 - 0.1, 0.85); if (k <= 0) return;
        g += put(x, y - 90, k, `<path d="M0,40 L0,-20 M-20,0 L0,-24 L20,0" stroke="${STEP_COL[i + 1]}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`) + pill(x, y, k, s, STEP_COL[i + 1], '#14113F', 40);
      });
      const os = pop(T, free + 0.4, 0.9);
      if (os > 0) g += pill(SX + 230, 170, os, 'OPEN SOURCE', C.mint, '#0B4A3A', 40);
      w += `<g opacity="${s4.toFixed(3)}">${g}</g>`;
    }
    // 5. libraries: a shelf of ready-made toolkits
    const s5 = scene(r4, r5);
    if (s5 > 0) {
      let g = '';
      const nw = pop(T, lib - 0.3, 0.9);
      if (nw > 0) {
        g += newWord(SX, 110, nw) + bigWord(T, 'LIBRARY', SX, 230, 104, lib - 0.05, 0.05);
        g += txt(SX, 300, 'Ready-made code you can use', 38, '#E0E4FF', 600, 'Lexend', 'middle', r(T, ready - 0.2, ready + 0.4));
        g += txt(SX, 348, 'in your own programs.', 38, '#E0E4FF', 600, 'Lexend', 'middle', r(T, ready - 0.2, ready + 0.4));
      }
      const sh = r(T, r4 - 0.2, r4 + 0.6, 'out');
      g += `<rect x="${f(SX - 420 * sh)}" y="720" width="${f(840 * sh)}" height="26" rx="10" fill="#B9905A"/><rect x="${f(SX - 420 * sh)}" y="740" width="${f(840 * sh)}" height="12" rx="6" fill="#7A5A30"/>`;
      const box = (icon, name, col) => `<rect x="-120" y="-150" width="240" height="150" rx="18" fill="${col}"/><rect x="-120" y="-150" width="240" height="40" rx="18" fill="#FFFFFF" opacity="0.25"/>${icon}${txt(0, -14, name, 34, '#14113F', 800)}`;
      const iconGrid = [0, 1, 2].map((rr) => [0, 1, 2].map((cc) => txt(-40 + cc * 40, -100 + rr * 26, String((rr * 3 + cc) % 10), 22, '#14113F', 800, MONO)).join('')).join('');
      const iconTable = `<rect x="-60" y="-124" width="120" height="76" rx="6" fill="#FFFFFF"/>${[0, 1, 2].map((rr) => `<path d="M-60,${-124 + 25 + rr * 25} L60,${-124 + 25 + rr * 25}" stroke="#14113F" stroke-width="3"/>`).join('')}<path d="M-20,-124 L-20,-48 M20,-124 L20,-48" stroke="#14113F" stroke-width="3"/>`;
      const iconGraph = `<path d="M-60,-50 L-60,-126 M-60,-50 L64,-50" stroke="#14113F" stroke-width="4"/><path d="M-56,-60 L-26,-96 L6,-76 L40,-118 L60,-104" fill="none" stroke="#14113F" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>`;
      [[np, 'NumPy', iconGrid, C.cyan, SX - 280], [pd, 'Pandas', iconTable, C.pink, SX], [mp, 'Matplotlib', iconGraph, C.orange, SX + 280]].forEach(([t0, name, icon, col, x]) => {
        const dk = r(T, t0 - 0.25, t0 + 0.25, 'in'); if (dk <= 0) return;
        const land = T > t0 + 0.25 ? Math.exp(-(T - t0 - 0.25) * 8) * Math.sin((T - t0 - 0.25) * 20) * 10 : 0;
        g += put(x, E.lerp(-200, 720, dk) - land, 0.92, box(icon, name, col));
      });
      w += `<g opacity="${s5.toFixed(3)}">${g}</g>`;
    }
    // 6. portable: one program, three computers
    const s6 = scene(r5, ex);
    if (s6 > 0) {
      let g = '';
      const OS = [['Windows', wn, SX - 330], ['macOS', mac, SX], ['Linux', lin, SX + 330]];
      OS.forEach(([name, t0, x], i) => {
        const k = pop(T, r5 + 0.1 + i * 0.12, 0.9); if (k <= 0) return;
        g += put(x, 560, Math.min(1, k) * 0.62, computer(T, { face: T > t0 + 0.5 ? 'happy' : 'open', blink: E.blink(T, 3 + i), glow: T > t0 + 0.5 ? 0.5 : 0 }));
        g += pill(x, 760, Math.min(1, k), name, ['#C9C7FF', C.mint, C.orange][i], '#14113F', 34);
        const ok = r(T, t0 + 0.4, t0 + 0.8);
        if (ok > 0) g += put(x, 850, 0.62, outStrip(440, 'Drug: Paracetamol', ok).replace('font-size="34"', 'font-size="30"'));
      });
      // the Python tile hops from machine to machine
      const hops = [wn, mac, lin];
      let hx = SX - 330, hy = 260;
      const tIn = pop(T, same - 0.2, 0.9);
      for (let i = 0; i < 3; i++) {
        if (T < hops[i]) { if (i > 0) { const p = seg(T, hops[i] - 0.5, hops[i]); hx = E.lerp(OS[i - 1][2], OS[i][2], E.ease.io(p)); hy = 260 - Math.sin(p * Math.PI) * 90; } break; }
        hx = OS[i][2]; hy = 260;
      }
      if (tIn > 0) g += put(hx, hy, tIn * 0.55, pyTile());
      w += `<g opacity="${s6.toFixed(3)}">${g}</g>`;
    }
    // 7. a huge community: little figures pass help bubbles
    const s7 = scene(ex, end + 0.4);
    if (s7 > 0) {
      let g = '';
      const pk = pop(T, com - 0.2, 1.0);
      if (pk > 0) {
        [[SX - 360, 620, '#A8704E', C.orange], [SX - 120, 560, '#8D5634', C.pink], [SX + 120, 600, '#C18A5E', C.cyan], [SX + 360, 640, '#7A4A2A', C.mint]].forEach(([x, y, sk, top], i) => {
          g += put(x, y, Math.min(1, pop(T, com - 0.2 + i * 0.1, 0.9)) * 0.55, person(T, 0, sk, top));
        });
        for (let j = 0; j < 3; j++) {
          const p = ((T - com) * 0.8 + j / 3) % 1; if (T < com) break;
          const x = E.lerp(SX - 360 + j * 240, SX - 120 + j * 240, p), y = 480 - Math.sin(p * Math.PI) * 120;
          g += bubble(x, y, 0.7, j % 2 ? '!' : '?', '#FFFFFF', '#14113F', 44, [-10, 40]);
        }
      }
      const ob = pop(T, oop - 0.2, 0.9);
      if (ob > 0) g += pill(SX, 200, ob, 'Object-oriented', C.amber, '#2A1A00', 46);
      if (pk > 0) g += pill(SX, 300, pk, 'Large community', C.amber, '#2A1A00', 46);
      w += `<g opacity="${s7.toFixed(3)}">${g}</g>`;
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-14 .. c3-19: one medicine's journey; Python at every step ----------
  const ST = 1920; // one station per screen width
  function stationTag(x, y, k, text) { return k > 0 ? pill(x, y, k, text, '#FFFFFF', '#14113F', 42) : ''; }
  shots.push({ id: 'journey', from: 'c3-14', xfade: 0.5, draw(lt, c) {
    const T = c.t, end = c.shot.end;
    const big = A('c3-14', 0), uses = A('c3-14', 1), day = A('c3-14', 2);
    const fol = A('c3-15', 0), des = A('c3-15', 1), ct = A('c3-16', 0), pk = A('c3-17', 0), pv = A('c3-18', 0), lab = A('c3-19', 0);
    const cmaxW = W('c3-17', 0, 'C max'), tmaxW = W('c3-17', 0, 'T max');
    const stops = [big, des - 0.2, ct - 0.2, pk - 0.2, pv - 0.2, lab - 0.2];
    const pts = [[0, { x: 960, y: 520, z: 1.0 }]];
    stops.forEach((t0, i) => { if (i) pts.push([t0 - 0.7, { x: 960 + (i - 1) * ST, y: 520, z: 1.0 }]); pts.push([t0, { x: 960 + i * ST, y: 520, z: i ? 1.0 : 1.04 }]); });
    pts.push([end + 0.5, { x: 960 + 5 * ST, y: 520, z: 1.06 }]);
    const camRaw = E.camPath(T, pts), cam = E.drift(camRaw, T, 0.4);
    // the sky follows the camera
    let w = `<g transform="translate(${f(camRaw.x - 960)} 0)">${sky(T, 'skyJ', 0.08, 0.1)}</g>`;
    // a road of dots joins the stations
    for (let x = 300; x < 5 * ST + 1700; x += 60) w += `<circle cx="${x}" cy="930" r="6" fill="#5B4FC4" opacity="0.6"/>`;
    // station 0: Pharmacy uses Python. Every single day.
    {
      const k = r(T, uses - 0.2, uses + 0.3), dk = pop(T, day - 0.1, 0.9);
      w += txt(960, 250, 'Pharmacy uses Python.', 76, '#FFFFFF', 800, 'Gabarito', 'middle', k);
      if (dk > 0) w += pill(960, 360, dk, 'Every single day', C.amber, '#2A1A00', 46);
      const q = pop(T, big - 0.1, 0.9);
      if (q > 0 && T < uses) w += txt(960, 270, '?', 160, C.amber, 800, 'Gabarito', 'middle', Math.min(1, q) * (1 - seg(T, uses - 0.4, uses)));
    }
    // station 1: drug design; molecules fade, ours glows
    {
      const X = ST;
      w += `<rect x="${X + 560}" y="180" width="800" height="520" rx="34" fill="#1E1A5C" stroke="#9C93FF" stroke-width="8"/><rect x="${X + 900}" y="700" width="120" height="60" fill="#463BC4"/><rect x="${X + 800}" y="756" width="320" height="22" rx="10" fill="#6E62F5"/>`;
      const rg = E.rng32(77);
      for (let i = 0; i < 9; i++) {
        const x = X + 650 + (i % 3) * 300, y = 280 + Math.floor(i / 3) * 150;
        if (i === 4) continue;
        const fade = seg(T, des + 0.3 + rg() * 1.2, des + 1.6 + rg());
        w += `<g opacity="${(0.8 * (1 - fade)).toFixed(3)}" transform="translate(${x} ${y}) scale(0.5) rotate(${f(T * 20 + i * 40)})">${glyph(['#9C93FF', C.pink, C.orange][i % 3])}</g>`;
      }
      w += stationTag(X + 960, 860, pop(T, des + 0.4, 0.9), 'Drug design and AI');
      const ai = pop(T, W('c3-15', 1, 'machine') - 0.1, 0.9);
      if (ai > 0) w += pill(X + 1500, 220, ai, 'AI', C.pink, '#14113F', 46);
    }
    // station 2: clinical trial; messy cards become a table
    {
      const X = 2 * ST, tidy = r(T, ct + 0.6, ct + 1.8, 'io'), rg = E.rng32(9);
      for (let i = 0; i < 12; i++) {
        const mx = X + 620 + rg() * 680, my = 260 + rg() * 380, ma = (rg() - 0.5) * 50;
        const tx = X + 740 + (i % 4) * 160, ty = 330 + Math.floor(i / 4) * 110;
        const x = E.lerp(mx, tx, tidy), y = E.lerp(my, ty, tidy), a = E.lerp(ma, 0, tidy);
        w += `<g transform="translate(${f(x)} ${f(y)}) rotate(${f(a)})"><rect x="-70" y="-42" width="140" height="84" rx="10" fill="#FFFFFF"/><rect x="-54" y="-24" width="70" height="10" rx="5" fill="#9C93FF"/><rect x="-54" y="-2" width="108" height="8" rx="4" fill="#D9D5F2"/><rect x="-54" y="16" width="86" height="8" rx="4" fill="#D9D5F2"/></g>`;
      }
      if (tidy > 0.6) w += `<g opacity="${E.clamp((tidy - 0.6) * 2.5).toFixed(3)}"><rect x="${X + 580}" y="268" width="800" height="390" rx="16" fill="none" stroke="${C.mint}" stroke-width="6"/></g>`;
      w += stationTag(X + 960, 860, pop(T, ct + 0.3, 0.9), 'Clinical trials');
    }
    // station 3: pharmacokinetics; the curve, Cmax and Tmax
    {
      const X = 3 * ST, ox = X + 560, oy = 720, gw = 820, gh = 470;
      const cv = (u) => { const ka = 3.2, ke = 0.55, tt = u * 8; return (Math.exp(-ke * tt) - Math.exp(-ka * tt)) / 0.6996; };
      w += `<path d="M${ox},${oy - gh - 20} L${ox},${oy} L${ox + gw + 20},${oy}" stroke="#E0E4FF" stroke-width="6" fill="none" stroke-linecap="round"/>`;
      w += txt(ox + gw, oy + 50, 'time', 30, '#C9C7FF', 600, 'Lexend', 'end') + `<text x="${ox - 30}" y="${oy - gh / 2}" transform="rotate(-90 ${ox - 30} ${oy - gh / 2})" font-family="Lexend" font-weight="600" font-size="30" fill="#C9C7FF" text-anchor="middle">drug level</text>`;
      const dr = r(T, pk + 0.1, cmaxW - 0.1, 'io');
      let d = '';
      for (let j = 0; j <= 120 * dr; j++) { const u = j / 120; d += `${j ? 'L' : 'M'}${f(ox + u * gw)},${f(oy - cv(u) * gh * 0.9)}`; }
      if (dr > 0) w += `<path d="${d}" fill="none" stroke="${TEAL}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>`;
      // the peak: t = ln(ka/ke)/(ka-ke) = 0.6621 * ... in u units
      const up = Math.log(3.2 / 0.55) / (3.2 - 0.55) / 8, px = ox + up * gw, py = oy - cv(up) * gh * 0.9;
      const cmk = pop(T, cmaxW - 0.1, 0.9), tmk = r(T, tmaxW - 0.2, tmaxW + 0.4);
      if (cmk > 0) w += E.glow(px, py, 60, C.amber, 0.6 * Math.min(1, cmk)) + `<circle cx="${f(px)}" cy="${f(py)}" r="${f(16 * Math.min(1.3, cmk) + 3 * Math.sin(T * 8))}" fill="${C.amber}"/>` + pill(px + 120, py - 60, cmk, 'Cmax', C.amber, '#2A1A00', 42);
      if (tmk > 0) w += `<path d="M${f(px)},${f(py + 20)} L${f(px)},${f(E.lerp(py + 20, oy, tmk))}" stroke="${C.amber}" stroke-width="6" stroke-dasharray="16 12"/>` + (tmk > 0.8 ? pill(px, oy + 60, pop(T, tmaxW + 0.2, 0.9), 'Tmax', C.amber, '#2A1A00', 42) : '');
      w += stationTag(X + 1500, 220, pop(T, pk + 0.3, 0.9), 'Pharmacokinetics');
    }
    // station 4: pharmacovigilance; reports stack, a cluster lights up
    {
      const X = 4 * ST, sig = r(T, pv + 1.6, pv + 2.4), CL = [6, 7, 11, 12];
      for (let i = 0; i < 15; i++) {
        const k = pop(T, pv + 0.1 + i * 0.07, 0.8); if (k <= 0) continue;
        const x = X + 640 + (i % 5) * 160, y = 300 + Math.floor(i / 5) * 140, hot = CL.includes(i);
        w += put(x, y, Math.min(1, k), `<rect x="-62" y="-50" width="124" height="100" rx="10" fill="#FFFFFF" opacity="${(hot ? 1 : 1 - 0.5 * sig).toFixed(3)}"/>${hot && sig > 0 ? `<rect x="-70" y="-58" width="140" height="116" rx="14" fill="none" stroke="#FFFFFF" stroke-width="${f(6 * sig)}"/>` : ''}<rect x="-46" y="-32" width="56" height="10" rx="5" fill="${C.pink}"/><rect x="-46" y="-10" width="92" height="8" rx="4" fill="#D9D5F2"/><rect x="-46" y="8" width="72" height="8" rx="4" fill="#D9D5F2"/><g transform="translate(34 28) scale(0.18)">${glyph()}</g>`);
      }
      if (sig > 0) { const cx = X + 640 + 1.5 * 160, cy = 300 + 1.5 * 140; w += E.glow(cx, cy, 240, '#FFFFFF', 0.25 * sig); [[6, 7], [7, 12], [12, 11], [11, 6]].forEach(([a, b]) => { const p = (i) => [X + 640 + (i % 5) * 160, 300 + Math.floor(i / 5) * 140]; const [x1, y1] = p(a), [x2, y2] = p(b); w += `<path d="M${x1},${y1} L${f(E.lerp(x1, x2, sig))},${f(E.lerp(y1, y2, sig))}" stroke="#FFFFFF" stroke-width="5" opacity="0.8"/>`; }); }
      w += stationTag(X + 960, 860, pop(T, pv + 0.3, 0.9), 'Pharmacovigilance');
      w += pill(X + 960, 160, pop(T, W('c3-18', 0, 'safety') - 0.1, 0.9), 'safety signal', '#FFFFFF', '#14113F', 40);
    }
    // station 5: the counter; the printer prints the label
    {
      const X = 5 * ST, out = r(T, lab + 0.5, lab + 1.6, 'out');
      w += `<rect x="${X + 560}" y="760" width="800" height="200" rx="20" fill="#8D6E4A"/><rect x="${X + 560}" y="760" width="800" height="30" rx="12" fill="#B9905A"/>`;
      w += put(X + 960, E.lerp(640, 340, out), Math.min(1, out * 2) * 1.1, label(T, out));
      w += `<rect x="${X + 740}" y="560" width="440" height="200" rx="26" fill="#463BC4"/><rect x="${X + 740}" y="560" width="440" height="60" rx="26" fill="#6E62F5"/><rect x="${X + 790}" y="594" width="340" height="14" rx="7" fill="#14113F"/><circle cx="${X + 1130}" cy="690" r="14" fill="${T > lab ? C.mint : '#2A2275'}"/>`;
      w += stationTag(X + 960, 900, pop(T, lab + 0.4, 0.9), 'Automation');
    }
    // the glyph travels with the camera, landing in each scene
    const gk = pop(T, fol - 0.6, 1.0);
    if (gk > 0) {
      const ka = 3.2, ke = 0.55;
      const spotAt = (st) => {
        const X = st * ST;
        if (st === 0) return [960, 520, 1.2];
        if (st === 1) return [X + 960, 440, 1.0];
        if (st === 2) return [X + 1460, 220, 0.5];
        if (st === 3) { const u = E.clamp((T - pk - 0.1) / Math.max(0.3, cmaxW - pk - 0.2)) * 0.98, tt = u * 8; return [X + 560 + u * 820, 720 - (Math.exp(-ke * tt) - Math.exp(-ka * tt)) / 0.6996 * 470 * 0.9 - 50, 0.45]; }
        if (st === 4) return [X + 1600, 560, 0.8];
        const land = r(T, lab + 1.4, lab + 2.0, 'in');
        return [E.lerp(X + 960, X + 960 + 1.1 * 140, land), E.lerp(170, 340 + 1.1 * 124, land), E.lerp(0.9, 0.3, land)];
      };
      let st = 0;
      stops.forEach((t0, j) => { if (j > 0 && T >= t0 - 0.7) st = j; });
      let [gx, gy, gs] = spotAt(st);
      const move = st > 0 ? seg(T, stops[st] - 0.7, stops[st]) : 1;
      if (move < 1) { const [px, py, ps] = spotAt(st - 1), m = E.ease.io(move); gx = E.lerp(px, gx, m); gy = E.lerp(py, gy, m) - Math.sin(move * Math.PI) * 140; gs = E.lerp(ps, gs, m); }
      w += put(gx, gy + Math.sin(T * 2) * 8, gk * gs, glyph(TEAL, 0.6));
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-20 .. c3-21: a pharmacy skill; who reads the line? ----------
  const TAGS = [['Drug design and AI', C.pink], ['Clinical trials', C.mint], ['Pharmacokinetics', C.amber], ['Pharmacovigilance', '#FFFFFF'], ['Automation', C.cyan]];
  shots.push({ id: 'close', from: 'c3-20', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('c3-20', 0), skill = A('c3-20', 1), so = A('c3-21', 0), who = A('c3-21', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 520, z: 1.04 }], [skill, { x: 960, y: 520, z: 1.0 }], [so, { x: 960, y: 520, z: 1.0 }], [end + 0.5, { x: 1040, y: 520, z: 1.1 }]]), T, 0.5);
    let w = sky(T, 'skyX', 0.1, 0) + ground(T, 'gX');
    const part1 = 1 - seg(T, so - 0.3, so + 0.4);
    if (part1 > 0) {
      let g = put(960, 420, 1.15, label(T, 1)) + put(960 + 1.15 * 140, 420 + 1.15 * 124, 0.3, glyph(TEAL, 0.4));
      TAGS.forEach(([s, col], i) => {
        const a = -Math.PI / 2 + Math.PI / 5 + i * (2 * Math.PI / 5) + T * 0.05, k = pop(T, s0 + i * 0.1, 0.9);
        if (k > 0) g += pill(960 + Math.cos(a) * 560, 470 + Math.sin(a) * 300, Math.min(1, k) * 0.85, s, col, '#14113F', 34);
      });
      const sk = pop(T, skill - 0.15, 1.0);
      if (sk > 0) g += put(960, 900, sk, `<rect x="-360" y="-66" width="720" height="120" rx="60" fill="${C.mint}"/>${txt(0, 18, 'A pharmacy skill', 62, '#0B4A3A', 800)}`);
      const nj = r(T, s0, s0 + 0.6);
      g += txt(960, 110, 'Not just a computer subject.', 50, '#E0E4FF', 700, 'Lexend', 'middle', nj);
      w += `<g opacity="${part1.toFixed(3)}">${g}</g>`;
    }
    // the line of Python and the computer; a reader dot waits at the start of the line
    const p2 = r(T, so - 0.1, so + 0.6);
    if (p2 > 0) {
      w += put(1520, 560, 0.9, computer(T, { face: 'open', look: -0.7, blink: E.blink(T, 4) }));
      const tx = E.lerp(560, 640, E.ease.out(p2));
      w += `<g opacity="${p2.toFixed(3)}">${put(tx, 470, 0.9, pyTile())}</g>`;
      const rk = pop(T, who - 0.2, 1.0);
      if (rk > 0) {
        const x = tx - 0.9 * 400 + 0.9 * 44 + 6, y = 470 + 0.9 * (-95 + 110) - 70 + Math.sin(T * 4) * 6;
        w += E.glow(x, y, 50, C.amber, 0.8) + `<circle cx="${f(x)}" cy="${f(y)}" r="${f(16 * Math.min(1.2, rk))}" fill="${C.amber}"/>`;
        w += txt(x + 40, y - 30, '?', 70, C.amber, 800, 'Gabarito', 'middle', Math.min(1, rk) * (0.6 + 0.4 * Math.sin(T * 5)));
      }
      const hq = pop(T, who + 1.6, 1.0);
      if (hq > 0) w += put(960, 160, hq, `<rect x="-560" y="-64" width="1120" height="112" rx="56" fill="${C.amber}"/>${txt(0, 18, 'How does Python run a program?', 58, '#2A1A00', 800)}`);
    }
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-1/c3'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      o.push({ t: A('c3-01', 1) + 0.1, name: 'chime', gain: 0.5 });
      o.push({ t: A('c3-02', 1) - 0.2, name: 'paper', gain: 0.5, dur: 0.6 });
      for (let i = 0; i < 16; i++) o.push({ t: A('c3-03', 0) + i * 0.15, name: 'key', gain: 0.3 });
      o.push({ t: A('c3-03', 1) + 0.4, name: 'pop', gain: 0.5 });
      for (let i = 0; i < 7; i++) o.push({ t: A('c3-04', 0) + 0.4 + i * 0.14, name: 'key', gain: 0.35 });
      o.push({ t: A('c3-04', 1) - 0.3, name: 'enter', gain: 0.6 });
      o.push({ t: A('c3-04', 1) + 0.5, name: 'pop', gain: 0.55 });
      o.push({ t: A('c3-05', 0) - 0.2, name: 'whoosh', gain: 0.45, dur: 0.7 });
      [A('c3-05', 1), A('c3-08', 1), A('c3-09', 1) + 0.1, A('c3-10', 1), A('c3-12', 1)].forEach((t) => o.push({ t: t + 0.25, name: 'tick', gain: 0.8 }));
      o.push({ t: W('c3-06', 0, 'Guido') - 0.1, name: 'chalk', gain: 0.4, dur: 0.5 });
      o.push({ t: A('c3-07', 0) + 0.1, name: 'whoosh', gain: 0.4, dur: 0.6 });
      o.push({ t: A('c3-07', 1) + 1.0, name: 'tap', gain: 0.5 });
      o.push({ t: A('c3-08', 1) + 0.6, name: 'pop', gain: 0.5 });
      o.push({ t: A('c3-09', 1) - 0.2, name: 'bell', gain: 0.45 });
      [W('c3-09', 2, 'use'), W('c3-09', 2, 'share'), W('c3-09', 2, 'improve')].forEach((t) => o.push({ t: t - 0.1, name: 'pop', gain: 0.45 }));
      o.push({ t: A('c3-10', 1) - 0.05, name: 'title', gain: 0.7 });
      [A('c3-11', 0), A('c3-11', 1), A('c3-11', 2)].forEach((t) => o.push({ t: t + 0.25, name: 'tap', gain: 0.7 }));
      [W('c3-12', 2, 'Windows'), W('c3-12', 2, 'Mac'), W('c3-12', 2, 'Linux')].forEach((t) => { o.push({ t: t - 0.3, name: 'whoosh', gain: 0.3, dur: 0.4 }); o.push({ t: t + 0.4, name: 'blink', gain: 0.5 }); });
      o.push({ t: A('c3-13', 0) - 0.1, name: 'paper', gain: 0.55, dur: 0.6 });
      o.push({ t: A('c3-14', 1) - 0.1, name: 'chime', gain: 0.55 });
      [A('c3-15', 1), A('c3-16', 0), A('c3-17', 0), A('c3-18', 0), A('c3-19', 0)].forEach((t) => o.push({ t: t - 0.7, name: 'whoosh', gain: 0.4, dur: 0.7 }));
      o.push({ t: W('c3-17', 0, 'C max'), name: 'pop', gain: 0.55 });
      o.push({ t: W('c3-17', 0, 'T max'), name: 'tick', gain: 0.6 });
      o.push({ t: A('c3-18', 0) + 1.6, name: 'chime', gain: 0.45 });
      o.push({ t: A('c3-19', 0) + 0.5, name: 'paper', gain: 0.6, dur: 1.0 });
      o.push({ t: A('c3-20', 1) - 0.15, name: 'title', gain: 0.7 });
      o.push({ t: A('c3-21', 1) - 0.2, name: 'pop', gain: 0.5 });
      o.push({ t: A('c3-21', 1) + 1.6, name: 'pop', gain: 0.6 });
      return o;
    },
  };
})();
