// Episode 4 "How does Python run a program?": narrator-led, same look as Episodes 1-3 (the art kit below is copied
// from c3.js, the cliffs and bridge from c2.js). The amber reader dot from Episode 3 becomes the reading bar: a
// prescription read line by line; the same program run line by line; the interpreter; the bridge; run/execute and
// output; the swap experiment; exam words (source code, statement, bytecode, Python Virtual Machine); next: Watch it run.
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

  const LX = 540, RX = 1380, TOP = 650;
  function cliffs(T) {
    const rock = '#3B2F9A', rockHi = '#5B4FC4';
    return `<path d="M-400,${TOP} L${LX},${TOP} L${LX - 30},${TOP + 120} L${LX + 10},${TOP + 260} L${LX - 50},1480 L-400,1480Z" fill="${rock}"/>
      <path d="M-400,${TOP} L${LX},${TOP} L${LX - 6},${TOP + 18} L-400,${TOP + 18}Z" fill="${rockHi}"/>
      <path d="M2320,${TOP} L${RX},${TOP} L${RX + 30},${TOP + 140} L${RX - 10},${TOP + 280} L${RX + 50},1480 L2320,1480Z" fill="${rock}"/>
      <path d="M2320,${TOP} L${RX},${TOP} L${RX + 6},${TOP + 18} L2320,${TOP + 18}Z" fill="${rockHi}"/>`;
  }
  const PLANK = ['print', '( )', '=', 'if', '" "', ':', 'for', '#', '+'];
  // the bridge as a row of planks; k = how many are built (0..1); click: 0..1 per-plank snap bounce
  function bridge(T, k, click = null) {
    const n = PLANK.length, span = RX - LX + 40, pw = span / n;
    let o = '';
    for (let i = 0; i < n; i++) {
      const pk = E.clamp(k * n - i); if (pk <= 0) continue;
      const x = LX - 20 + i * pw + pw / 2, sag = Math.sin(((i + 0.5) / n) * Math.PI) * 26;
      const b = click ? click(i) : 0;
      const y = TOP - 6 + sag - (1 - pk) * 160 - b * 18;
      o += `<g transform="translate(${f(x)} ${f(y)})" opacity="${Math.min(1, pk * 2).toFixed(3)}"><rect x="${f(-pw / 2 + 3)}" y="-26" width="${f(pw - 6)}" height="56" rx="12" fill="${STEP_COL[i % 4]}"/>${txt(0, 12, E.esc(PLANK[i]), PLANK[i].length > 3 ? 26 : 32, '#14113F', 700, MONO)}</g>`;
    }
    const rail = E.clamp(k * 1.2 - 0.2);
    if (rail > 0) o += `<path d="M${LX - 20},${TOP - 70} Q960,${TOP - 34} ${f(LX - 20 + (RX - LX + 40) * rail)},${TOP - 70}" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="0.55"/>`;
    return o;
  }
  function gapScene(T, id, o = {}) {
    let w = sky(T, id, 0.05, 0) + cliffs(T);
    w += put(o.px || 300, TOP - 252, 1.2, person(T, o.tired || 0, '#8D5634', '#C7848F'));
    w += put(o.cx || 1660, TOP - 262, 1.05, computer(T, { face: o.face || 'open', look: o.look || 0, blink: E.blink(T, 6), glow: o.glow || 0 }));
    return w;
  }
  // 0 and 1 swarm around the computer
  function bitSwarm(T, cx, cy, op) {
    if (op <= 0) return '';
    let o = '';
    for (let i = 0; i < 14; i++) {
      const a = T * (0.6 + (i % 3) * 0.2) + i * 0.9, rr = 210 + (i % 4) * 30;
      o += txt(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr * 0.6, i % 2 ? '1' : '0', 40 + (i % 3) * 10, i % 2 ? C.cyan : '#B9B2FF', 800, MONO, 'middle', op * 0.85);
    }
    return o;
  }

  // ---------- shared pieces for Episode 4 ----------
  const CW = 0.602; // JetBrains Mono advance per em
  // the one-line tile from Episode 3 (the opening picks up its last frame)
  function tile(w, h, title, titleCol, lines, size) {
    let o = `<rect x="${f(-w / 2 + 8)}" y="${f(-h / 2 + 12)}" width="${f(w)}" height="${f(h)}" rx="28" fill="#05041A" opacity="0.4"/>
      <rect x="${f(-w / 2)}" y="${f(-h / 2)}" width="${f(w)}" height="${f(h)}" rx="28" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="4"/>
      ${[0, 1, 2].map((i) => `<circle cx="${f(-w / 2 + 40 + i * 30)}" cy="${f(-h / 2 + 34)}" r="9" fill="${['#8B87F5', '#6E62F5', '#463BC4'][i]}"/>`).join('')}
      ${txt(w / 2 - 36, -h / 2 + 48, E.esc(title), 38, titleCol, 800, 'Gabarito', 'end')}`;
    lines.forEach(([s, col], i) => { o += `<text x="${f(-w / 2 + 44)}" y="${f(-h / 2 + 110 + i * size * 1.45)}" font-family="${MONO}" font-weight="600" font-size="${size}" fill="${col}" xml:space="preserve">${E.esc(s)}</text>`; });
    return o;
  }
  const pyTile = () => tile(800, 190, 'Python', C.cyan, [['print("Drug: Paracetamol")', C.cyan]], 44);

  const PROG = ['print("Drug: Paracetamol")', 'print("Strength:", 500, "mg")', 'print("Daily dose:", 500 * 3, "mg")'];
  const OUTS = ['Drug: Paracetamol', 'Strength: 500 mg', 'Daily dose: 1500 mg'];
  const FIRST = ['# My first Python program', 'print("Welcome to Campus Champ!")', 'print("Drug: Paracetamol")', 'print("Strength:", 500, "mg")', 'print("Daily dose:", 500 * 3, "mg")'];
  // syntax colours: print cyan, strings orange, numbers pink, comments lilac, the rest pale
  function spans(s) {
    if (s.startsWith('#')) return `<tspan fill="#8B87F5" font-style="italic">${E.esc(s)}</tspan>`;
    return s.split(/("[^"]*"|\b\d+\b|\bprint\b)/).filter(Boolean).map((p) => {
      const col = p[0] === '"' ? C.orange : /^\d+$/.test(p) ? C.pink : p === 'print' ? C.cyan : '#E0E4FF';
      return `<tspan fill="${col}">${E.esc(p)}</tspan>`;
    }).join('');
  }

  // the code panel: a dark tile with line numbers, a Run button and the amber reading bar
  const TW = 1000, FS = 38, LH = 62;
  const panelH = (n) => 170 + (n - 1) * LH;
  const lineY = (n, i) => -panelH(n) / 2 + 112 + i * LH; // text baseline of display slot i
  // o: lines, typed (characters shown), slot[] (display slot per line), lift[] (0..1), dim[] (0..1), bar (slot or null),
  //    barK, press (0..1), runGlow (0..1), sweep (0..1), boxes[] (0..1 lilac outline per slot)
  function codePanel(T, o) {
    const lines = o.lines, n = lines.length, H = panelH(n), w = TW;
    let s = `<rect x="${-w / 2 + 8}" y="${f(-H / 2 + 12)}" width="${w}" height="${f(H)}" rx="28" fill="#05041A" opacity="0.4"/>
      <rect x="${-w / 2}" y="${f(-H / 2)}" width="${w}" height="${f(H)}" rx="28" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="4"/>
      ${[0, 1, 2].map((i) => `<circle cx="${-w / 2 + 40 + i * 30}" cy="${f(-H / 2 + 34)}" r="9" fill="${['#8B87F5', '#6E62F5', '#463BC4'][i]}"/>`).join('')}`;
    const pr = o.press || 0, rg = o.runGlow || 0;
    s += put(w / 2 - 92, -H / 2 + 38, 1 - 0.14 * pr + 0.08 * rg, `${rg > 0 ? E.glow(0, 0, 90, C.mint, (0.7 * rg).toFixed(3)) : ''}<rect x="-64" y="-25" width="128" height="50" rx="25" fill="${C.mint}"/><path d="M-38,-12 L-38,12 L-18,0Z" fill="#0B4A3A"/>${txt(14, 10, 'Run', 28, '#0B4A3A', 800)}`);
    if (o.bar != null && (o.barK ?? 1) > 0) {
      const y = lineY(n, o.bar);
      s += `<g opacity="${E.clamp(o.barK ?? 1).toFixed(3)}">${E.glow(-w / 2 + 40, y - 13, 60, C.amber, 0.35)}<rect x="${-w / 2 + 14}" y="${f(y - 42)}" width="${w - 28}" height="58" rx="14" fill="${C.amber}" opacity="0.2"/><rect x="${-w / 2 + 14}" y="${f(y - 42)}" width="10" height="58" rx="5" fill="${C.amber}"/></g>`;
    }
    if (o.sweep > 0 && o.sweep < 1) { const y = E.lerp(-H / 2 + 50, H / 2 - 4, o.sweep); s += `<rect x="${-w / 2 + 14}" y="${f(y - 34)}" width="${w - 28}" height="34" rx="12" fill="#FFFFFF" opacity="${(0.3 * Math.sin(o.sweep * Math.PI)).toFixed(3)}"/>`; }
    if (o.boxes) o.boxes.forEach((k, i) => { if (k > 0) s += `<rect x="${-w / 2 + 76}" y="${f(lineY(n, i) - 42)}" width="${f(lines[i].length * FS * CW + 28)}" height="58" rx="12" fill="none" stroke="${C.lilac}" stroke-width="3" opacity="${E.clamp(k).toFixed(3)}"/>`; });
    let left = o.typed ?? 1e9;
    lines.forEach((ln, i) => {
      const nn = Math.max(0, Math.min(ln.length, left)); left -= ln.length + 1;
      const slot = o.slot ? o.slot[i] : i, lift = o.lift ? o.lift[i] : 0, dim = o.dim ? o.dim[i] : 0;
      const y = lineY(n, slot), dx = lift * 36;
      if (lift > 0) s += `<rect x="${f(-w / 2 + 76 + dx)}" y="${f(y - 42)}" width="${f(ln.length * FS * CW + 28)}" height="58" rx="12" fill="#1E1A5C" stroke="${C.amber}" stroke-width="3" opacity="${lift.toFixed(3)}"/>`;
      if (nn > 0) s += `<text x="${f(-w / 2 + 90 + dx)}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="${FS}" xml:space="preserve" opacity="${(1 - 0.7 * dim).toFixed(3)}">${spans(ln.slice(0, nn))}</text>`;
    });
    for (let i = 0; i < n; i++) s += txt(-w / 2 + 48, lineY(n, i), String(i + 1), 28, '#5B4FC4', 700, MONO, 'middle');
    return s;
  }
  // the output panel; outs: [{ s, k (typed 0..1), hi (0..1), op }]
  const OH = (n) => 78 + n * 52;
  const OUT_DY = panelH(3) / 2 + 30 + OH(3) / 2; // output panel centre below the code panel centre
  const outRowY = (i) => -OH(3) / 2 + 92 + i * 52;
  function outPanel(T, outs, o = {}) {
    const H = OH(3), w = TW, tk = o.titleK || 0, g = o.glow || 0;
    let s = (g > 0 ? E.glow(0, 0, 300, C.mint, (0.2 * g).toFixed(3)) : '') + `<rect x="${-w / 2}" y="${f(-H / 2)}" width="${w}" height="${f(H)}" rx="24" fill="#14113F" stroke="${C.mint}" stroke-width="${f(3 + 3 * g)}"/>`;
    s += txt(-w / 2 + 28, -H / 2 + 36 + 8 * tk, 'OUTPUT', 22 + 12 * tk, C.mint, 800, 'Gabarito', 'start');
    outs.forEach((oo, i) => {
      if (!oo || oo.k <= 0) return;
      const y = outRowY(i), nn = Math.ceil(oo.s.length * E.clamp(oo.k)), op = oo.op ?? 1;
      if (oo.hi > 0) s += `<rect x="${-w / 2 + 18}" y="${f(y - 36)}" width="${f(oo.s.length * 34 * CW + 36)}" height="50" rx="12" fill="${C.amber}" opacity="${(0.3 * oo.hi * op).toFixed(3)}"/>`;
      s += `<text x="${-w / 2 + 36}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="34" fill="#FFFFFF" xml:space="preserve" opacity="${op.toFixed(3)}">${E.esc(oo.s.slice(0, nn))}</text>`;
    });
    return s;
  }

  // the prescription, with an amber reading glow per line and per-line offsets [dx, dy]
  const RXL = ['Paracetamol 500 mg', 'Take 1 tablet', '3 times a day, after food'];
  function rxCard(T, glow = [0, 0, 0], off = [[0, 0], [0, 0], [0, 0]]) {
    let s = `<rect x="-290" y="-300" width="580" height="600" rx="22" fill="#05041A" opacity="0.3" transform="translate(10 14)"/>
      <rect x="-290" y="-300" width="580" height="600" rx="22" fill="#FFF8EC"/>
      <rect x="-290" y="-300" width="580" height="70" rx="22" fill="${C.mint}"/><rect x="-290" y="-256" width="580" height="26" fill="${C.mint}"/>
      ${txt(0, -252, 'CAMPUS PHARMACY', 30, '#0B4A3A', 800)}
      <text x="-240" y="-150" font-family="Gabarito" font-weight="800" font-size="72" fill="#4F46E5">R<tspan font-size="44" dy="16">x</tspan></text>`;
    RXL.forEach((t, i) => {
      const [dx, dy] = off[i], y = -58 + i * 92;
      if (glow[i] > 0) s += `<rect x="${f(-266 + dx)}" y="${f(y - 38 + dy)}" width="536" height="76" rx="18" fill="${C.amber}" opacity="${(0.5 * E.clamp(glow[i])).toFixed(3)}"/>`;
      s += `<g transform="translate(${f(dx)} ${f(dy)})"><circle cx="-230" cy="${y}" r="22" fill="${STEP_COL[i]}"/>${txt(-230, y + 9, String(i + 1), 26, '#14113F', 800)}
        ${txt(-190, y + 11, E.esc(t), 32, '#14113F', 600, 'Lexend', 'start')}</g>`;
    });
    return s + `<path d="M60,220 q30,-30 60,0 t60,0" fill="none" stroke="#4F46E5" stroke-width="5" stroke-linecap="round"/>`;
  }
  function medBox() {
    return `<rect x="-150" y="-80" width="300" height="160" rx="16" fill="#05041A" opacity="0.3" transform="translate(6 10)"/><rect x="-150" y="-80" width="300" height="160" rx="16" fill="#FFFFFF"/>
      <rect x="-150" y="-80" width="300" height="52" rx="16" fill="${C.cyan}"/><rect x="-150" y="-48" width="300" height="20" fill="${C.cyan}"/>
      ${txt(0, -44, 'PARACETAMOL', 28, '#0B2A4A', 800)}${txt(0, 44, '500 mg', 44, '#14113F', 800, 'Lexend')}`;
  }
  // a blister strip; cut 0..1 slides the last tablet off
  function blister(cut) {
    const pill1 = (x) => `<ellipse cx="${x}" cy="0" rx="22" ry="30" fill="#FFFFFF" stroke="#9AA6C0" stroke-width="3"/>`;
    let s = `<rect x="-170" y="-50" width="250" height="100" rx="14" fill="#C9D3E6"/>${[-135, -75, -15, 45].map(pill1).join('')}`;
    s += `<g transform="translate(${f(110 + cut * 80)} ${f(cut * 16)}) rotate(${f(cut * 14)})"><rect x="-30" y="-50" width="60" height="100" rx="10" fill="#C9D3E6"/>${pill1(0)}</g>`;
    if (cut < 0.2) s += `<path d="M80,-50 L80,50" stroke="#7D89A6" stroke-width="3" stroke-dasharray="6 6"/>`;
    return s;
  }
  // a Campus Pharmacy label whose three lines sit in display slots (floats)
  function label3(slots) {
    const L = ['Paracetamol 500 mg', 'Take 1 tablet', '3 times a day, after food'], sz = [26, 24, 24], wt = [700, 500, 500];
    let s = `<rect x="-170" y="0" width="340" height="200" rx="14" fill="#05041A" opacity="0.3" transform="translate(6 10)"/><rect x="-170" y="0" width="340" height="200" rx="14" fill="#FFFFFF"/>
      <rect x="-170" y="0" width="340" height="40" rx="14" fill="${C.mint}"/><rect x="-170" y="24" width="340" height="16" fill="${C.mint}"/>${txt(0, 29, 'CAMPUS PHARMACY', 22, '#0B4A3A', 800)}`;
    L.forEach((t, i) => { s += txt(-146, 84 + slots[i] * 39, E.esc(t), sz[i], '#14113F', wt[i], 'Lexend', 'start'); });
    return s;
  }
  const dot = (x, y, k) => (k > 0 ? E.glow(x, y, 50, C.amber, (0.8 * Math.min(1, k)).toFixed(3)) + `<circle cx="${f(x)}" cy="${f(y)}" r="${f(16 * Math.min(1.2, k))}" fill="${C.amber}"/>` : '');
  // where the amber bar sits while it steps through slots at the given times
  const stepSlot = (T, times, dur = 0.35) => times.reduce((v, t0, i) => (i === 0 ? 0 : v + r(T, t0, t0 + dur)), 0);

  // ---------- c4-01: who reads the line, and in what order? ----------
  shots.push({ id: 'open', from: 'c4-01', draw(lt, c) {
    const T = c.t, s1 = A('c4-01', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[0, { x: 1040, y: 520, z: 1.1 }], [end + 0.5, { x: 960, y: 520, z: 1.04 }]]), T, 0.5);
    let w = sky(T, 'skyO', 0.1, 0) + ground(T, 'gO');
    w += put(1520, 560, 0.9, computer(T, { face: 'open', look: -0.7, blink: E.blink(T, 4) }));
    w += put(640, 470, 0.9, pyTile());
    const x = 640 - 0.9 * 400 + 0.9 * 44 + 6, y = 470 + 0.9 * 15 - 70 + Math.sin(T * 4) * 6;
    w += dot(x, y, 1);
    const q = 0.6 + 0.4 * Math.sin(T * 5), qq = 1 + 0.25 * env(T, s1 + 0.2, s1 + 1.6, 0.2, 0.5);
    w += put(x + 40, y - 30, qq, txt(0, 0, '?', 70, C.amber, 800, 'Gabarito', 'middle', q));
    // order: three faint question slots under the line
    const ok = r(T, s1 + 0.5, s1 + 1.2);
    if (ok > 0) ['1', '2', '3'].forEach((d, i) => { w += put(400 + i * 120, 640, pop(T, s1 + 0.5 + i * 0.15, 0.9), `<circle r="34" fill="none" stroke="${C.amber}" stroke-width="4" stroke-dasharray="8 8"/>${txt(0, 12, '?', 34, C.amber, 800)}`); });
    w += put(960, 160, 1, `<rect x="-560" y="-64" width="1120" height="112" rx="56" fill="${C.amber}"/>${txt(0, 18, 'How does Python run a program?', 58, '#2A1A00', 800)}`);
    w += `<rect x="-400" y="-400" width="2720" height="1880" fill="#07061C" opacity="${(1 - seg(T, 0, 0.6)).toFixed(3)}"/>`;
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-02 .. c4-04: a pharmacist reads a prescription, line by line ----------
  shots.push({ id: 'rx', from: 'c4-02', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('c4-02', 0), rxw = A('c4-02', 1);
    const g0 = W('c4-03', 0, 'first line'), act = W('c4-03', 0, 'acts'), g1 = A('c4-03', 1), g2 = A('c4-03', 2);
    const two = A('c4-04', 0), once = W('c4-04', 0, 'at once'), ord = A('c4-04', 1), ordE = A('c4-04', [1, 'end']), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 540, z: 1.04 }], [g0, { x: 960, y: 540, z: 1.0 }], [two - 0.3, { x: 960, y: 540, z: 1.0 }], [two + 0.4, { x: 760, y: 540, z: 1.12 }], [end + 0.5, { x: 760, y: 540, z: 1.14 }]]), T, 0.5);
    let w = sky(T, 'skyR', 0.05, 0.25);
    const ck = r(T, s0 + 0.2, s0 + 0.9, 'out'), settle = 1 + 0.04 * env(T, rxw - 0.05, rxw + 0.5, 0.1, 0.4) * Math.sin((T - rxw) * 16);
    // reading glows: each line in turn; then two at once (only line 1 keeps it); then line 3 tries to jump the queue
    const gl = [env(T, g0, g1, 0.2, 0.2), env(T, g1, g2, 0.2, 0.2), env(T, g2, two, 0.2, 0.3)];
    gl[0] = Math.max(gl[0], env(T, two + 0.1, ord + 0.1, 0.15, 0.3));
    gl[2] = Math.max(gl[2], env(T, two + 0.1, once + 0.2, 0.15, 0.25));
    const shake = env(T, two + 0.2, once + 0.3, 0.1, 0.2) * Math.sin(T * 40) * 10;
    const jump = env(T, ord + 0.1, ordE + 0.3, 0.45, 0.4);
    const off = [[0, 0], [0, 0], [shake + jump * 44, -jump * 160]];
    if (jump > 0) gl[2] = Math.max(gl[2], 0.6 * jump);
    if (ck > 0) w += put(640, E.lerp(900, 540, ck), 0.95 * settle, rxCard(T, gl, off));
    // the pharmacist's actions on the right
    const fadeAct = 1 - 0.65 * r(T, two - 0.3, two + 0.3);
    let a = '';
    const bk = pop(T, act - 0.1, 0.9);
    if (bk > 0) a += put(1380, 320, bk * 0.9, medBox());
    const sk = pop(T, g1 + 0.2, 0.9);
    if (sk > 0) a += put(1400, 530, sk * 0.95, blister(r(T, g1 + 0.6, g1 + 1.2, 'out')));
    const lk = r(T, g2 + 0.3, g2 + 1.3, 'out');
    if (lk > 0) a += put(1390, 650, 0.95, label(T, lk));
    w += `<g opacity="${fadeAct.toFixed(3)}">${a}</g>`;
    // "never two at once": a lilac cross over the doubled glow
    const xk = env(T, once - 0.1, ord, 0.15, 0.3);
    if (xk > 0) w += put(1000, 540 - 0.95 * 26, xk, `<path d="M-26,-26 L26,26 M26,-26 L-26,26" stroke="${C.lilac}" stroke-width="12" stroke-linecap="round"/>`);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-05 .. c4-09: Python runs the program the same way; the interpreter ----------
  shots.push({ id: 'run', from: 'c4-05', xfade: 0.5, draw(lt, c) {
    const T = c.t, s5 = A('c4-05', 0), press = W('c4-06', 0, 'Run'), rd = W('c4-06', 1, 'reads'), co = W('c4-06', 1, 'carries');
    const m7 = W('c4-07', 0, 'moves'), nx = W('c4-07', 0, 'next line'), l8 = A('c4-08', 0), ot = A('c4-08', 1);
    const nm = A('c4-09', 0), hasName = W('c4-09', 0, 'has a name'), intp = A('c4-09', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s5 - 0.5, { x: 960, y: 540, z: 1.04 }], [press, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
    let w = sky(T, 'skyU', 0.0, 0.3);
    // replay (c4-08 s1): the prescription steps down in sync with the bar
    const rp = [ot + 0.5, ot + 1.25, ot + 2.0];
    const shiftR = r(T, ot - 0.2, ot + 0.5), shiftL = r(T, nm - 0.4, nm + 0.4);
    const px = E.lerp(E.lerp(960, 1230, shiftR), 640, shiftL), sc = E.lerp(1, 0.78, Math.max(shiftR, shiftL));
    let bar = null, barK = 0;
    if (T > rd - 0.3) {
      barK = T < nm ? r(T, rd - 0.25, rd + 0.1) : 0.7 + 0.3 * Math.sin((T - nm) * 5);
      if (T < rp[0] - 0.3) bar = r(T, m7 - 0.1, m7 + 0.25) + r(T, l8 + 0.05, l8 + 0.4);
      else if (T < rp[0]) bar = E.lerp(2, 0, r(T, rp[0] - 0.3, rp[0]));
      else bar = stepSlot(T, rp);
    }
    const typed = Math.floor(E.clamp((T - s5 - 0.3) / 1.5) * (PROG.join(' ').length));
    const outs = [{ s: OUTS[0], k: seg(T, co, co + 0.5) }, { s: OUTS[1], k: seg(T, nx, nx + 0.5) }, { s: OUTS[2], k: seg(T, l8 + 0.45, l8 + 0.95) }];
    const pk = pop(T, s5 - 0.1, 1.0);
    if (pk > 0) {
      let g = codePanel(T, { lines: PROG, typed, bar, barK, press: env(T, press - 0.05, press + 0.25, 0.08, 0.15) });
      g += `<g transform="translate(0 ${f(OUT_DY)})">${outPanel(T, outs)}</g>`;
      if (T < rd) g += dot(-300, lineY(3, 0) - 66 + Math.sin(T * 4) * 6, pop(T, s5 + 1.6, 0.9) * (1 - seg(T, rd - 0.25, rd)));
      w += put(px, 420, Math.min(1, pk) * sc, g);
    }
    // the prescription slides in beside the code
    const rin = r(T, ot - 0.2, ot + 0.5) * (1 - r(T, nm - 0.5, nm + 0.2));
    if (rin > 0) {
      const gl = [0, 1, 2].map((i) => (T >= rp[i] - 0.1 && (i === 2 || T < rp[i + 1] - 0.05) ? env(T, rp[i] - 0.1, i === 2 ? nm : rp[i + 1], 0.15, 0.15) : 0));
      w += put(E.lerp(-420, 400, rin), 470, 0.72, rxCard(T, gl));
    }
    // the new word: INTERPRETER
    if (T > hasName - 0.5) {
      w += newWord(1480, 300, pop(T, hasName - 0.3, 0.9));
      w += bigWord(T, 'INTERPRETER', 1480, 440, 88, intp - 0.05, 0.035);
      const mk = r(T, intp + 0.5, intp + 1.1);
      w += txt(1480, 520, 'The part of Python that reads your code', 32, '#E0E4FF', 600, 'Lexend', 'middle', mk);
      w += txt(1480, 566, 'and carries it out, one line at a time.', 32, '#E0E4FF', 600, 'Lexend', 'middle', mk);
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-10 .. c4-11: the bridge; the interpreter walks each line across ----------
  shots.push({ id: 'bridge', from: 'c4-10', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('c4-10', 0), s1 = A('c4-10', 1), lang = A('c4-11', 0), tag = W('c4-11', 0, 'called') - 0.1, end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 520, z: 1.06 }], [s1, { x: 960, y: 500, z: 1.0 }], [end + 0.5, { x: 960, y: 500, z: 1.0 }]]), T, 0.5);
    let w = sky(T, 'skyB', 0.05, 0) + cliffs(T) + bridge(T, 1, (i) => env(T, s0 + 0.3 + i * 0.08, s0 + 0.6 + i * 0.08, 0.1, 0.2));
    const t0 = [0, 1, 2].map((i) => s1 + 0.15 + i * 1.05), dur = 0.95;
    const arr = t0.map((t) => t + dur);
    let glow = 0, burst = 0;
    arr.forEach((t) => { glow = Math.max(glow, env(T, t - 0.05, t + 0.6, 0.1, 0.4)); burst = Math.max(burst, env(T, t - 0.05, t + 0.7, 0.1, 0.5)); });
    w += put(1660, TOP - 262, 1.05, computer(T, { face: T > arr[0] ? 'happy' : 'open', look: -0.6, blink: E.blink(T, 6), glow }));
    w += bitSwarm(T, 1660, TOP - 262, 0.45 + 0.5 * burst);
    // the little program on the left cliff; the bar marks the line being carried
    let bar = null;
    t0.forEach((t, i) => { if (T >= t - 0.2) bar = i; });
    w += put(300, TOP - 150, 0.42, codePanel(T, { lines: PROG, bar, barK: bar == null ? 0 : 1 }));
    // the chips: each line, carried by the amber dot, one at a time
    t0.forEach((ts, i) => {
      const k = seg(T, ts, ts + dur); if (k <= 0 || k >= 1) return;
      const p = E.ease.io(k), x = E.lerp(LX + 80, 1660, p), sag = Math.sin(E.clamp((x - LX) / (RX - LX)) * Math.PI) * 26;
      const y = TOP - 62 + sag - Math.sin(p * Math.PI) * 20, s = 1 - 0.7 * seg(k, 0.85, 1), wd = PROG[i].length * 26 * CW + 34;
      w += `<g opacity="${seg(k, 0, 0.12).toFixed(3)}">` + put(x, y, s, `<rect x="${f(-wd / 2)}" y="-28" width="${f(wd)}" height="56" rx="16" fill="${C.amber}"/>${txt(0, 9, E.esc(PROG[i]), 26, '#2A1A00', 700, MONO)}`) + '</g>';
      w += dot(x + wd / 2 * s + 18, y, 0.8);
      if (i === 0) w += txt(x, y - 42, 'interpreter', 28, C.amber, 700, 'Lexend', 'middle', env(T, ts, ts + dur, 0.2, 0.2));
    });
    // the name card, and its tag
    const nk = pop(T, lang - 0.2, 1.0);
    if (nk > 0) {
      const sw = Math.sin((T - tag) * 7) * 6 * Math.exp(-Math.max(0, T - tag) * 2.2), tk = pop(T, tag - 0.1, 1.0);
      w += put(960, 150, nk, `<rect x="-310" y="-50" width="620" height="100" rx="50" fill="${C.mint}"/>${txt(0, 20, 'INTERPRETER', 58, '#0B4A3A', 800)}`);
      if (tk > 0) w += put(960, 190, Math.min(1, tk), `<path d="M0,0 L0,40" stroke="${C.mint}" stroke-width="4"/>${put(0, 76, 1, `<rect x="-330" y="-34" width="660" height="68" rx="34" fill="${C.amber}"/>${txt(0, 12, 'Python = an interpreted language', 34, '#2A1A00', 800)}`, sw)}`, sw * 0.3);
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-12 .. c4-17: run = execute, output; the swap experiment; a label out of order ----------
  shots.push({ id: 'swap', from: 'c4-12', xfade: 0.5, draw(lt, c) {
    const T = c.t, ex = A('c4-12', 0), op = A('c4-13', 0), sm = A('c4-14', 0);
    const mv = W('c4-14', 1, 'Move'), top = W('c4-14', 1, 'to the top'), again = W('c4-14', 1, 'again');
    const dd = W('c4-15', 0, 'daily dose'), fi = W('c4-15', 0, 'first'), b16 = A('c4-16', 0), th = A('c4-16', 1);
    const lb = A('c4-17', 0), oo = A('c4-17', 1), ooE = A('c4-17', [1, 'end']), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[ex - 0.5, { x: 960, y: 540, z: 1.04 }], [ex + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
    let w = sky(T, 'skyS', 0.08, 0.3);
    const p = r(T, mv, top + 0.3), lift2 = env(T, mv - 0.1, top + 0.5, 0.25, 0.3);
    const slot = [p, 1 + p, 2 - 2 * p];
    const pressT = again + 0.1, b0 = pressT + 0.3;
    let bar = null, barK = 0;
    if (T > b0 - 0.2) { bar = r(T, fi + 0.15, fi + 0.45) + r(T, b16 + 0.1, b16 + 0.4); barK = r(T, b0 - 0.2, b0) * (1 - r(T, lb - 0.3, lb + 0.2)); }
    const clear = 1 - seg(T, again - 0.6, again - 0.15);
    const outs = T < again - 0.15
      ? OUTS.map((s) => ({ s, k: 1, op: clear }))
      : [{ s: OUTS[2], k: seg(T, b0 + 0.3, b0 + 0.8), hi: env(T, dd - 0.1, fi + 0.8, 0.2, 0.3) }, { s: OUTS[0], k: seg(T, fi + 0.5, fi + 1.0) }, { s: OUTS[1], k: seg(T, b16 + 0.45, b16 + 0.95) }];
    const runG = env(T, ex, op + 0.2, 0.2, 0.3), outG = env(T, op + 0.1, sm + 0.1, 0.2, 0.3);
    let g = codePanel(T, { lines: PROG, slot, lift: [0, 0, lift2], bar, barK, runGlow: runG, press: env(T, pressT - 0.05, pressT + 0.25, 0.08, 0.15) });
    g += `<g transform="translate(0 ${f(OUT_DY)})">${outPanel(T, outs, { glow: outG, titleK: outG })}</g>`;
    // RUN = EXECUTE
    const rk = pop(T, ex + 0.5, 0.9) * (1 - seg(T, sm - 0.3, sm + 0.1));
    if (rk > 0) g += pill(TW / 2 - 92, -panelH(3) / 2 - 62, Math.min(1, rk), 'RUN = EXECUTE', C.lilac, '#14113F', 36);
    // threads: each output row back to the code line that made it
    const tk = r(T, th + 0.1, th + 1.3) * (1 - seg(T, lb - 0.2, lb + 0.3));
    if (tk > 0) for (let j = 0; j < 3; j++) {
      const x0 = TW / 2 + 6, y0 = lineY(3, j) - 12, y1 = OUT_DY + outRowY(j) - 12, bx = x0 + 90 + j * 34;
      g += `<path d="M${x0},${f(y0)} C${f(bx)},${f(y0)} ${f(bx)},${f(y1)} ${x0},${f(y1)}" fill="none" stroke="${C.amber}" stroke-width="4" stroke-dasharray="900" stroke-dashoffset="${f(900 * (1 - E.clamp(tk * 1.2 - j * 0.1)))}" opacity="0.9"/>`;
      g += `<circle cx="${x0}" cy="${f(y0)}" r="7" fill="${C.amber}" opacity="${tk.toFixed(3)}"/><circle cx="${x0}" cy="${f(y1)}" r="7" fill="${C.amber}" opacity="${tk.toFixed(3)}"/>`;
    }
    const mvL = r(T, lb - 0.3, lb + 0.4);
    w += put(E.lerp(960, 640, mvL), 420, E.lerp(0.92, 0.8, mvL), g);
    // the label, written out of order, then put right
    const lk = pop(T, lb - 0.1, 1.0);
    if (lk > 0) {
      const fix = r(T, ooE + 0.1, ooE + 0.8);
      w += put(1560, 420, Math.min(1, lk) * 1.3, label3([E.lerp(1, 0, fix), E.lerp(2, 1, fix), E.lerp(0, 2, fix)]));
      const qk = pop(T, oo + 0.3, 0.9) * (1 - seg(T, ooE + 0.3, ooE + 0.9));
      if (qk > 0) w += put(1820, 440, Math.min(1.2, qk), txt(0, 0, '?', 110, C.lilac, 800));
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-18 .. c4-20: exam words: source code, checked, statement, bytecode, Python Virtual Machine ----------
  const ROWS = [['Source code = the code you write', 0], ['Checked first, then run', 0], ['statement by statement', 1], ['Statement = one instruction', 0], ['Source code → bytecode →', 0], ['Python Virtual Machine', 1]];
  function sticky(T, ks) {
    let s = `<rect x="-360" y="-250" width="720" height="500" rx="10" fill="#05041A" opacity="0.3" transform="translate(8 12)"/><rect x="-360" y="-250" width="720" height="500" rx="10" fill="${C.amber}"/>
      ${txt(-320, -196, 'EXAM NOTE', 28, '#5A3B00', 800, 'Gabarito', 'start')}`;
    ROWS.forEach(([t, ind], i) => { const k = E.clamp(ks[i]); if (k > 0) s += txt(-320 + ind * 40 + (1 - k) * 20, -130 + i * 62, E.esc(t), 34, '#2A1A00', 700, 'Lexend', 'start', k); });
    return s;
  }
  function engine(T, k, bar) {
    let s = `<rect x="-210" y="-130" width="420" height="260" rx="40" fill="#05041A" opacity="0.35" transform="translate(8 12)"/><rect x="-210" y="-130" width="420" height="260" rx="40" fill="#6E62F5"/>
      <rect x="-210" y="-130" width="420" height="60" rx="30" fill="#9C93FF" opacity="0.5"/>
      ${[-150, 150].map((x) => `<g transform="translate(${x} -100) rotate(${f(T * 90)})">${[0, 1, 2, 3, 4, 5].map((i) => `<rect x="-6" y="-26" width="12" height="16" rx="3" fill="#463BC4" transform="rotate(${i * 60})"/>`).join('')}<circle r="16" fill="#463BC4"/><circle r="6" fill="#9C93FF"/></g>`).join('')}
      <rect x="-150" y="-60" width="300" height="160" rx="20" fill="#14113F"/>`;
    for (let i = 0; i < 3; i++) s += `<rect x="-120" y="${-32 + i * 46}" width="${[200, 150, 230][i]}" height="12" rx="6" fill="#8B87F5" opacity="0.8"/>`;
    if (bar != null) s += `<rect x="-140" y="${f(-46 + bar * 46)}" width="280" height="40" rx="10" fill="${C.amber}" opacity="0.35"/><rect x="-140" y="${f(-46 + bar * 46)}" width="8" height="40" rx="4" fill="${C.amber}"/>`;
    return s;
  }
  function bytecard() {
    const rg = E.rng(77);
    let s = `<rect x="-150" y="-90" width="300" height="180" rx="22" fill="#0E0C2E" stroke="${C.lilac}" stroke-width="4"/>`;
    for (let row = 0; row < 5; row++) s += txt(-124, -52 + row * 30, Array.from({ length: 8 }, () => ((rg() * 256) | 0).toString(16).padStart(2, '0')).join(' '), 18, row % 2 ? '#8B87F5' : C.lilac, 600, MONO, 'start');
    return s;
  }
  shots.push({ id: 'exam', from: 'c4-18', xfade: 0.5, draw(lt, c) {
    const T = c.t, e0 = A('c4-18', 0), sc = W('c4-18', 1, 'source code'), ch = A('c4-19', 0), st = A('c4-19', 1), one = A('c4-19', 2);
    const bc = W('c4-20', 0, 'bytecode'), fold = A('c4-20', 0) + 0.3, vm = A('c4-20', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[e0 - 0.5, { x: 960, y: 540, z: 1.04 }], [e0 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
    let w = sky(T, 'skyE', 0.12, 0.3);
    // the sticky
    const sk = pop(T, e0 + 0.2, 1.0);
    const ks = [r(T, sc, sc + 0.5), r(T, st, st + 0.5), r(T, st + 0.8, st + 1.3), r(T, one + 0.2, one + 0.7), r(T, bc, bc + 0.5), r(T, vm + 0.4, vm + 0.9)];
    if (sk > 0) w += put(1450, 470, Math.min(1.06, sk), sticky(T, ks), -2);
    // the code panel, checked, then run statement by statement; then it folds into bytecode
    const fk = r(T, fold, fold + 0.9);
    const steps = [st + 0.1, st + 0.75, st + 1.4];
    const bar = T > st - 0.2 ? stepSlot(T, steps) : null, barK = r(T, st - 0.2, st + 0.1);
    const boxes = [0, 1, 2].map((i) => pop(T, one + 0.3 + i * 0.2, 0.8) * (1 - seg(T, fold - 0.3, fold)));
    if (fk < 1) {
      let g = codePanel(T, { lines: PROG, bar, barK, sweep: seg(T, ch + 0.3, ch + 1.3), boxes });
      const tg = pop(T, sc - 0.1, 0.9);
      if (tg > 0) g += pill(-TW / 2 + 190, -panelH(3) / 2 - 62, Math.min(1, tg), 'SOURCE CODE', C.lilac, '#14113F', 36);
      const ck = pop(T, ch + 1.3, 0.9);
      if (ck > 0) g += pill(TW / 2 - 150, -panelH(3) / 2 - 62, Math.min(1, ck), 'CHECKED', C.mint, '#0B4A3A', 36);
      w += `<g opacity="${(1 - fk).toFixed(3)}">${put(620, 400, E.lerp(0.8, 0.3, E.ease.io(fk)), g)}</g>`;
    }
    // bytecode card, then the Python Virtual Machine
    const drop = r(T, vm + 0.1, vm + 0.8, 'in');
    if (fk > 0) {
      const y = E.lerp(400, 760, drop), s = E.lerp(1, 0.5, drop);
      if (drop < 1) w += `<g opacity="${fk.toFixed(3)}">${put(620, y, s, bytecard())}</g>`;
      const bl = pop(T, bc + 0.3, 0.9) * (1 - seg(T, vm, vm + 0.3));
      if (bl > 0) w += pill(620, 270, Math.min(1, bl), 'BYTECODE', C.lilac, '#14113F', 38);
    }
    const ek = pop(T, vm - 0.3, 1.0);
    if (ek > 0) {
      const eb = T > vm + 0.8 ? stepSlot(T, [vm + 0.8, vm + 1.3, vm + 1.8], 0.3) : null;
      w += put(620, 780, Math.min(1, ek) * (1 + 0.05 * env(T, vm + 0.75, vm + 1.1, 0.1, 0.25)), engine(T, ek, eb));
      w += txt(620, 960, 'PYTHON VIRTUAL MACHINE', 36, C.lilac, 800, 'Gabarito', 'middle', r(T, vm, vm + 0.5));
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-21 .. c4-22: the rule, side by side; next: watch it run ----------
  shots.push({ id: 'close', from: 'c4-21', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('c4-21', 0), ol = W('c4-21', 1, 'one line'), tb = W('c4-21', 1, 'top to bottom'), nx = A('c4-22', 0), s1 = A('c4-22', 1);
    const sk = W('c4-22', 1, 'skips'), s1E = A('c4-22', [1, 'end']), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 540, z: 1.04 }], [s0 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 520, z: 1.06 }]]), T, 0.5);
    let w = sky(T, 'skyC', 0.1, 0) + ground(T, 'gC');
    const out1 = 1 - seg(T, nx - 0.2, nx + 0.4);
    if (out1 > 0) {
      const steps = [ol - 0.1, ol + 0.6, ol + 1.3];
      const gl = [0, 1, 2].map((i) => (T >= steps[i] - 0.1 && (i === 2 || T < steps[i + 1]) ? env(T, steps[i] - 0.1, i === 2 ? nx + 0.5 : steps[i + 1], 0.15, 0.15) : 0));
      const bar = T > steps[0] - 0.2 ? stepSlot(T, steps) : null;
      let g = put(520, 450, 0.78, rxCard(T, gl));
      g += put(1320, 450, 0.66, codePanel(T, { lines: PROG, bar, barK: r(T, steps[0] - 0.2, steps[0]) }));
      g += txt(960, 860, 'One line at a time.', 66, C.mint, 800, 'Gabarito', 'middle', r(T, ol, ol + 0.5));
      g += txt(960, 950, 'Top to bottom.', 66, C.amber, 800, 'Gabarito', 'middle', r(T, tb, tb + 0.5));
      w += `<g opacity="${out1.toFixed(3)}">${g}</g>`;
    }
    // next time: a longer program; the bar glides straight past its first line
    const pk = r(T, nx, nx + 0.6);
    if (pk > 0) {
      const glide = E.lerp(-0.7, 1, r(T, sk - 0.7, sk + 0.5, 'sine'));
      const bar = T > sk - 0.7 ? glide : null, barK = r(T, sk - 0.7, sk - 0.45);
      const dim = FIRST.map((_, i) => (i === 0 ? 0.55 + 0.25 * env(T, sk - 0.4, sk + 0.4, 0.2, 0.2) : 0.6 * (1 - 0.6 * r(T, sk + 0.3, sk + 0.8) * (i === 1 ? 1 : 0))));
      w += `<g opacity="${pk.toFixed(3)}">${put(960, 560, 0.86, codePanel(T, { lines: FIRST, dim, bar, barK }))}</g>`;
      const hq = pop(T, s1E + 0.1, 1.0);
      if (hq > 0) w += put(960, 160, hq, `<rect x="-280" y="-64" width="560" height="112" rx="56" fill="${C.amber}"/>${txt(0, 18, 'Watch it run', 62, '#2A1A00', 800)}`);
    }
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-1/c4'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      o.push({ t: A('c4-01', 1) + 0.5, name: 'pop', gain: 0.45 });
      o.push({ t: A('c4-02', 0) + 0.2, name: 'paper', gain: 0.55, dur: 0.6 });
      [W('c4-03', 0, 'first line'), A('c4-03', 1), A('c4-03', 2)].forEach((t) => o.push({ t, name: 'tick', gain: 0.7 }));
      o.push({ t: W('c4-03', 0, 'acts'), name: 'pop', gain: 0.5 });
      o.push({ t: A('c4-03', 1) + 0.6, name: 'tap', gain: 0.6 });
      o.push({ t: A('c4-03', 2) + 0.3, name: 'chalk', gain: 0.4, dur: 0.8 });
      o.push({ t: A('c4-04', 0) + 0.2, name: 'blink', gain: 0.5 });
      o.push({ t: W('c4-04', 0, 'at once'), name: 'tap', gain: 0.6 });
      o.push({ t: A('c4-04', 1) + 0.1, name: 'whoosh', gain: 0.35, dur: 0.5 });
      o.push({ t: A('c4-05', 0) - 0.3, name: 'whoosh', gain: 0.4, dur: 0.6 });
      for (let i = 0; i < 10; i++) o.push({ t: A('c4-05', 0) + 0.3 + i * 0.15, name: 'key', gain: 0.3 });
      o.push({ t: W('c4-06', 0, 'Run'), name: 'enter', gain: 0.6 });
      [W('c4-06', 1, 'reads'), W('c4-07', 0, 'moves'), A('c4-08', 0) + 0.1].forEach((t) => o.push({ t, name: 'tick', gain: 0.8 }));
      [W('c4-06', 1, 'carries'), W('c4-07', 0, 'next line'), A('c4-08', 0) + 0.45].forEach((t) => o.push({ t, name: 'pop', gain: 0.5 }));
      o.push({ t: A('c4-08', 1) - 0.2, name: 'whoosh', gain: 0.35, dur: 0.6 });
      [0, 0.75, 1.5].forEach((d) => o.push({ t: A('c4-08', 1) + 0.5 + d, name: 'tick', gain: 0.5 }));
      o.push({ t: W('c4-09', 0, 'has a name') - 0.3, name: 'chime', gain: 0.5 });
      o.push({ t: A('c4-09', 1) - 0.05, name: 'title', gain: 0.7 });
      o.push({ t: A('c4-10', 0) + 0.3, name: 'tap', gain: 0.4 });
      [0, 1, 2].forEach((i) => { const t = A('c4-10', 1) + 0.15 + i * 1.05; o.push({ t, name: 'whoosh', gain: 0.3, dur: 0.6 }); o.push({ t: t + 0.95, name: 'blink', gain: 0.55 }); });
      o.push({ t: A('c4-11', 0) - 0.2, name: 'pop', gain: 0.5 });
      o.push({ t: W('c4-11', 0, 'called') - 0.1, name: 'bell', gain: 0.4 });
      o.push({ t: A('c4-12', 0) + 0.5, name: 'pop', gain: 0.5 });
      o.push({ t: A('c4-13', 0) + 0.1, name: 'chime', gain: 0.4 });
      o.push({ t: W('c4-14', 1, 'Move'), name: 'whoosh', gain: 0.4, dur: 0.6 });
      o.push({ t: W('c4-14', 1, 'to the top') + 0.3, name: 'tap', gain: 0.6 });
      o.push({ t: W('c4-14', 1, 'again') + 0.1, name: 'enter', gain: 0.6 });
      o.push({ t: W('c4-14', 1, 'again') + 0.4, name: 'tick', gain: 0.7 });
      o.push({ t: W('c4-14', 1, 'again') + 0.7, name: 'pop', gain: 0.5 });
      o.push({ t: W('c4-15', 0, 'first') + 0.15, name: 'tick', gain: 0.7 });
      o.push({ t: W('c4-15', 0, 'first') + 0.5, name: 'pop', gain: 0.5 });
      o.push({ t: A('c4-16', 0) + 0.1, name: 'tick', gain: 0.7 });
      o.push({ t: A('c4-16', 0) + 0.45, name: 'pop', gain: 0.5 });
      o.push({ t: A('c4-16', 1) + 0.1, name: 'chalk', gain: 0.35, dur: 1.0 });
      o.push({ t: A('c4-17', 0) - 0.1, name: 'paper', gain: 0.5, dur: 0.6 });
      o.push({ t: A('c4-17', 1) + 0.3, name: 'pop', gain: 0.45 });
      o.push({ t: A('c4-17', [1, 'end']) + 0.1, name: 'whoosh', gain: 0.3, dur: 0.6 });
      o.push({ t: A('c4-18', 0) + 0.2, name: 'paper', gain: 0.55, dur: 0.6 });
      o.push({ t: W('c4-18', 1, 'source code'), name: 'chalk', gain: 0.4, dur: 0.6 });
      o.push({ t: A('c4-19', 0) + 0.3, name: 'whoosh', gain: 0.3, dur: 0.9 });
      o.push({ t: A('c4-19', 0) + 1.3, name: 'chime', gain: 0.4 });
      [0.1, 0.75, 1.4].forEach((d) => o.push({ t: A('c4-19', 1) + d, name: 'tick', gain: 0.7 }));
      o.push({ t: A('c4-19', 2) + 0.2, name: 'chalk', gain: 0.35, dur: 0.6 });
      o.push({ t: A('c4-20', 0) + 0.3, name: 'whoosh', gain: 0.45, dur: 0.8 });
      o.push({ t: A('c4-20', 1) - 0.3, name: 'pop', gain: 0.5 });
      o.push({ t: A('c4-20', 1) + 0.75, name: 'title', gain: 0.6 });
      [-0.1, 0.6, 1.3].forEach((d) => o.push({ t: W('c4-21', 1, 'one line') + d, name: 'tick', gain: 0.6 }));
      o.push({ t: W('c4-21', 1, 'top to bottom'), name: 'chime', gain: 0.45 });
      o.push({ t: A('c4-22', 0) - 0.1, name: 'whoosh', gain: 0.4, dur: 0.7 });
      o.push({ t: W('c4-22', 1, 'skips') - 0.4, name: 'whoosh', gain: 0.35, dur: 0.8 });
      o.push({ t: A('c4-22', [1, 'end']) + 0.1, name: 'pop', gain: 0.6 });
      return o;
    },
  };
})();
