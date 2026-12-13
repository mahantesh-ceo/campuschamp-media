// Episode 6 "When Python gets stuck": narrator-led, same look as Episodes 1-5 (the art kit below is copied from w1.js).
// A pharmacist stops at a smudged line; a name error stops Python at line 2 (where and why); missing quotes give
// the same error; a missing bracket is a syntax error that stops everything before it starts; bug, debugging, a bug
// that gives a wrong answer; interpreted, so easy to test and debug; next: your turn.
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

  // ---------- shared pieces from Episode 5 ----------
  const CW = 0.602; // JetBrains Mono advance per em
  const FIRST = ['# My first Python program', 'print("Welcome to Campus Champ!")', 'print("Drug: Paracetamol")', 'print("Strength:", 500, "mg")', 'print("Daily dose:", 500 * 3, "mg")'];
  const OUT4 = ['Welcome to Campus Champ!', 'Drug: Paracetamol', 'Strength: 500 mg', 'Daily dose: 1500 mg'];
  const RED = '#FF6B6B';
  // syntax colours: print cyan, strings orange, numbers pink, comments lilac, the rest pale
  function spans(s) {
    if (s.startsWith('#')) return `<tspan fill="#8B87F5" font-style="italic">${E.esc(s)}</tspan>`;
    return s.split(/("[^"]*"|\b\d+\b|\bprint\b)/).filter(Boolean).map((p) => {
      const col = p[0] === '"' ? C.orange : /^\d+$/.test(p) ? C.pink : p === 'print' ? C.cyan : '#E0E4FF';
      return `<tspan fill="${col}">${E.esc(p)}</tspan>`;
    }).join('');
  }

  // the code panel: a dark tile with line numbers, a file name, a Run button and the amber reading bar
  const TW = 1000, FS = 38, LH = 62;
  const panelH = (n) => 170 + (n - 1) * LH;
  const lineY = (n, i) => -panelH(n) / 2 + 112 + i * LH; // text baseline of display slot i
  const TX = -TW / 2 + 90;
  const colX = (col) => TX + col * FS * CW; // x of a character column in the code panel
  // o: lines, typed, slot[], lift[], dim[], red[] (0..1 per line), bar (slot or null), barK, barCol, press, title, tags[] {line, text, k},
  //    hi[] {line, a, b, col, k} soft glow behind characters a..b, box[] {line, a, b, k} outline, swap {line, col, ch, k}
  function codePanel(T, o) {
    const lines = o.lines, n = lines.length, H = panelH(n), w = TW;
    let s = `<rect x="${-w / 2 + 8}" y="${f(-H / 2 + 12)}" width="${w}" height="${f(H)}" rx="28" fill="#05041A" opacity="0.4"/>
      <rect x="${-w / 2}" y="${f(-H / 2)}" width="${w}" height="${f(H)}" rx="28" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="4"/>
      ${[0, 1, 2].map((i) => `<circle cx="${-w / 2 + 40 + i * 30}" cy="${f(-H / 2 + 34)}" r="9" fill="${['#8B87F5', '#6E62F5', '#463BC4'][i]}"/>`).join('')}`;
    if (o.title) s += txt(0, -H / 2 + 44, E.esc(o.title), 26, '#8B87F5', 700, MONO, 'middle', o.titleK ?? 1);
    const pr = o.press || 0;
    s += put(w / 2 - 92, -H / 2 + 38, 1 - 0.14 * pr, `<rect x="-64" y="-25" width="128" height="50" rx="25" fill="${C.mint}"/><path d="M-38,-12 L-38,12 L-18,0Z" fill="#0B4A3A"/>${txt(14, 10, 'Run', 28, '#0B4A3A', 800)}`);
    if (o.bar != null && (o.barK ?? 1) > 0) {
      const y = lineY(n, o.bar), bc = o.barCol || C.amber;
      s += `<g opacity="${E.clamp(o.barK ?? 1).toFixed(3)}">${E.glow(-w / 2 + 40, y - 13, 60, bc, 0.35)}<rect x="${-w / 2 + 14}" y="${f(y - 42)}" width="${w - 28}" height="58" rx="14" fill="${bc}" opacity="0.2"/><rect x="${-w / 2 + 14}" y="${f(y - 42)}" width="10" height="58" rx="5" fill="${bc}"/></g>`;
    }
    const sl = (i) => (o.slot ? o.slot[i] : i), dx = (i) => (o.lift ? o.lift[i] : 0) * 36;
    lines.forEach((ln, i) => {
      const lift = o.lift ? o.lift[i] : 0;
      if (lift > 0) s += `<rect x="${f(-w / 2 + 76 + dx(i))}" y="${f(lineY(n, sl(i)) - 42)}" width="${f(ln.length * FS * CW + 28)}" height="58" rx="12" fill="#1E1A5C" stroke="${C.amber}" stroke-width="3" opacity="${lift.toFixed(3)}"/>`;
    });
    (o.hi || []).forEach((h) => { if (h.k > 0) s += `<rect x="${f(colX(h.a) - 5 + dx(h.line))}" y="${f(lineY(n, sl(h.line)) - 38)}" width="${f((h.b - h.a) * FS * CW + 10)}" height="50" rx="10" fill="${h.col}" opacity="${(0.4 * E.clamp(h.k)).toFixed(3)}"/>`; });
    let left = o.typed ?? 1e9;
    lines.forEach((ln, i) => {
      const nn = Math.max(0, Math.min(ln.length, left)); left -= ln.length + 1;
      const y = lineY(n, sl(i)), dim = o.dim ? o.dim[i] : 0, rd = o.red ? o.red[i] : 0;
      if (nn > 0) s += `<text x="${f(TX + dx(i))}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="${FS}" xml:space="preserve" opacity="${(1 - 0.7 * dim).toFixed(3)}">${spans(ln.slice(0, nn))}</text>`;
      if (rd > 0 && nn > 0) s += `<text x="${f(TX + dx(i))}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="${FS}" xml:space="preserve" fill="${RED}" opacity="${E.clamp(rd).toFixed(3)}">${E.esc(ln.slice(0, nn))}</text>`;
    });
    (o.box || []).forEach((b) => { if (b.k > 0) { const bk = Math.min(1.1, b.k); s += `<g transform="translate(${f(colX((b.a + b.b) / 2) + dx(b.line))} ${f(lineY(n, sl(b.line)) - 13)}) scale(${bk.toFixed(3)})"><rect x="${f(-(b.b - b.a) * FS * CW / 2 - 9)}" y="-31" width="${f((b.b - b.a) * FS * CW + 18)}" height="60" rx="14" fill="none" stroke="${b.col || C.lilac}" stroke-width="4"/></g>`; } });
    if (o.swap && o.swap.k > 0) {
      const sw = o.swap, x = colX(sw.col), y = lineY(n, sl(sw.line));
      s += `<g opacity="${E.clamp(sw.k).toFixed(3)}"><rect x="${f(x - 2)}" y="${f(y - 36)}" width="${f(FS * CW + 4)}" height="46" fill="#3A3320"/>${txt(x + FS * CW / 2, y, sw.ch, FS + 6, C.amber, 800, MONO)}</g>`;
    }
    (o.tags || []).forEach((t) => { if (t.k > 0) s += put(w / 2 - 40, lineY(n, sl(t.line)) - 12, Math.min(1.1, t.k), txt(0, 10, E.esc(t.text), 28, '#9A98C8', 700, 'Lexend', 'end')); });
    for (let i = 0; i < n; i++) s += txt(-w / 2 + 48, lineY(n, i), String(i + 1), 28, '#5B4FC4', 700, MONO, 'middle');
    return s;
  }
  const OS = 34, OX = -TW / 2 + 36;
  const OH = (n) => 78 + n * 52;
  const outRowY = (n, i) => -OH(n) / 2 + 92 + i * 52;
  const outX = (col) => OX + col * OS * CW;
  const dot = (x, y, k) => (k > 0 ? E.glow(x, y, 50, C.amber, (0.8 * Math.min(1, k)).toFixed(3)) + `<circle cx="${f(x)}" cy="${f(y)}" r="${f(16 * Math.min(1.2, k))}" fill="${C.amber}"/>` : '');
  // where the amber bar sits while it steps through slots at the given times
  const stepSlot = (T, times, dur = 0.35) => times.reduce((v, t0, i) => (i === 0 ? 0 : v + r(T, t0, t0 + dur)), 0);
  // an amber hop: a curved arrow on the left that jumps from y0 to y1 (k draws it)
  function hop(x, y0, y1, k, col = C.amber) {
    if (k <= 0) return '';
    let s = `<path d="M${f(x)},${f(y0)} Q${f(x - 90)},${f((y0 + y1) / 2)} ${f(x)},${f(y1)}" fill="none" stroke="${col}" stroke-width="6" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="${f(400 * (1 - E.clamp(k)))}"/>`;
    if (k > 0.85) s += `<path d="M${f(x - 18)},${f(y1 - 12)} L${f(x)},${f(y1)} L${f(x - 18)},${f(y1 + 12)}" fill="none" stroke="${col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>`;
    return s;
  }
  // a notebook card for the right-hand side
  function card(w, h, head, col, lines, hs = 44, hf = MONO) {
    let s = `<rect x="${f(-w / 2 + 8)}" y="${f(-h / 2 + 12)}" width="${w}" height="${h}" rx="26" fill="#05041A" opacity="0.35"/>
      <rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="26" fill="#14113F" stroke="${col}" stroke-width="4"/>`;
    s += txt(-w / 2 + 40, -h / 2 + 70, head, hs, col, 800, hf, 'start');
    lines.forEach((t, i) => { s += txt(-w / 2 + 40, -h / 2 + 134 + i * 48, E.esc(t), 32, '#E0E4FF', 600, 'Lexend', 'start'); });
    return s;
  }
  // a piece that pops in at tin and fades up and away at tout
  function shown(T, x, y, tin, tout, svg, rot = 0) {
    const pk = pop(T, tin, 0.9), out = 1 - seg(T, tout - 0.35, tout);
    if (pk <= 0 || out <= 0) return '';
    return `<g opacity="${out.toFixed(3)}">${put(x, y - (1 - out) * 30, Math.min(1.1, pk), svg, rot)}</g>`;
  }
  // a new word: the 'New word' tag, the word letter by letter, and its meaning
  function newWordBlock(T, word, desc, tin, tout, x = 1490) {
    const out = 1 - seg(T, tout - 0.35, tout);
    if (T < tin - 0.4 || out <= 0) return '';
    let s = newWord(x, 330, pop(T, tin - 0.3, 0.9)) + bigWord(T, word, x, 470, 92, tin - 0.05, 0.035);
    const mk = r(T, tin + 0.5, tin + 1.1);
    desc.forEach((d, i) => { s += txt(x, 550 + i * 46, E.esc(d), 32, '#E0E4FF', 600, 'Lexend', 'middle', mk); });
    return `<g opacity="${out.toFixed(3)}">${s}</g>`;
  }
  const chip = (text, bg, ink, size, fam = MONO) => { const wd = text.length * size * CW + 30; return `<rect x="${f(-wd / 2)}" y="${f(-size * 0.85)}" width="${f(wd)}" height="${f(size * 1.5)}" rx="${f(size * 0.4)}" fill="${bg}"/>${txt(0, size * 0.25, E.esc(text), size, ink, 700, fam)}`; };

  // ---------- shared pieces for Episode 6 ----------
  const NAMEERR = ['print("Patient: Ravi")', 'print("Weight:", weight)', 'print("Dose calculated")'];
  const NE_OUT = ['Patient: Ravi', 'Traceback (most recent call last):', '  File "program.py", line 2, in <module>', '    print("Weight:", weight)', '                     ^^^^^^', "NameError: name 'weight' is not defined"];
  const NOQ = 'print(Paracetamol)';
  const NQ_OUT = ['Traceback (most recent call last):', '  File "program.py", line 1, in <module>', '    print(Paracetamol)', '          ^^^^^^^^^^^', "NameError: name 'Paracetamol' is not defined"];
  const SYN = ['print("Line 1")', 'print("Line 2"', 'print("Line 3")'];
  const SYN_FIX = ['print("Line 1")', 'print("Line 2")', 'print("Line 3")'];
  const SYN_OUT = ['  File "program.py", line 2', '    print("Line 2"', '         ^', "SyntaxError: '(' was never closed"];
  const FIX_OUT = ['Line 1', 'Line 2', 'Line 3'];
  const odY = (nc, no) => panelH(nc) / 2 + 30 + OH(no) / 2; // output panel centre below the code panel centre
  const RC = (no, j) => outRowY(no, j);
  // the output panel; rows: [{ s, k (typed 0..1), col, op, rng: [{a, b, col, k}] }]; red: border turns red
  function outPanelE(T, rows, n, red = 0) {
    const H = OH(n), w = TW, bc = E.mix(C.mint, RED, E.clamp(red));
    let s = `<rect x="${-w / 2}" y="${f(-H / 2)}" width="${w}" height="${f(H)}" rx="24" fill="#14113F" stroke="${bc}" stroke-width="3"/>`;
    s += txt(-w / 2 + 28, -H / 2 + 36, 'OUTPUT', 22, bc, 800, 'Gabarito', 'start');
    rows.forEach((oo, i) => {
      if (!oo || oo.k <= 0) return;
      const y = outRowY(n, i), nn = Math.ceil(oo.s.length * E.clamp(oo.k)), op = oo.op ?? 1;
      (oo.rng || []).forEach((g) => { if (g.k > 0) s += `<rect x="${f(outX(g.a) - 5)}" y="${f(y - 36)}" width="${f((g.b - g.a) * OS * CW + 10)}" height="48" rx="10" fill="${g.col || C.amber}" opacity="${(0.4 * E.clamp(g.k) * op).toFixed(3)}"/>`; });
      s += `<text x="${OX}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="${OS}" fill="${oo.col || '#FFFFFF'}" xml:space="preserve" opacity="${op.toFixed(3)}">${E.esc(oo.s.slice(0, nn))}</text>`;
    });
    return s;
  }
  // rows typed one after another from t0 (each takes dur), in a colour
  const typeRows = (T, lines, t0, col, step = 0.18, dur = 0.3) => lines.map((s, j) => ({ s, col, k: seg(T, t0 + j * step, t0 + j * step + dur) }));
  // the red strip from the end of Episode 5 (no message yet), in code-panel coordinates
  function redStrip(y, k) {
    if (k <= 0) return '';
    return `<g opacity="${E.clamp(k).toFixed(3)}"><rect x="${-TW / 2}" y="${f(y)}" width="${TW}" height="92" rx="22" fill="#3A1426" stroke="${RED}" stroke-width="4"/>
      <circle cx="${-TW / 2 + 56}" cy="${f(y + 46)}" r="28" fill="${RED}"/>${txt(-TW / 2 + 56, y + 60, '!', 40, '#3A1426', 800)}
      <rect x="${-TW / 2 + 110}" y="${f(y + 30)}" width="420" height="12" rx="6" fill="${RED}" opacity="0.35"/><rect x="${-TW / 2 + 110}" y="${f(y + 54)}" width="260" height="12" rx="6" fill="${RED}" opacity="0.25"/></g>`;
  }
  // a small label beside a line or row ('WHERE', 'WHY', 'never ran')
  const tagPill = (x, y, k, text, bg, ink, size = 26) => (k > 0 ? pill(x, y, Math.min(1.1, k), text, bg, ink, size) : '');
  // the medicine box, the doctor's phone, the magnifying glass and the beetle
  function medBox() {
    return `<rect x="-150" y="-80" width="300" height="160" rx="16" fill="#05041A" opacity="0.3" transform="translate(6 10)"/><rect x="-150" y="-80" width="300" height="160" rx="16" fill="#FFFFFF"/>
      <rect x="-150" y="-80" width="300" height="52" rx="16" fill="${C.cyan}"/><rect x="-150" y="-48" width="300" height="20" fill="${C.cyan}"/>
      ${txt(0, -44, 'PARACETAMOL', 28, '#0B2A4A', 800)}${txt(0, 44, '500 mg', 44, '#14113F', 800, 'Lexend')}`;
  }
  function phone(T, ring) {
    const wv = (i) => `<path d="M${70 + i * 22},-70 q${18 + i * 6},${40} 0,${80}" fill="none" stroke="${C.mint}" stroke-width="6" stroke-linecap="round" opacity="${(ring * (0.5 + 0.5 * Math.sin(T * 9 - i))).toFixed(3)}"/>`;
    return `<rect x="-62" y="-112" width="124" height="224" rx="22" fill="#05041A" opacity="0.35" transform="translate(6 10)"/><rect x="-62" y="-112" width="124" height="224" rx="22" fill="#2A2275" stroke="#9C93FF" stroke-width="5"/>
      <rect x="-48" y="-88" width="96" height="160" rx="10" fill="#14113F"/>${txt(0, -38, 'Doctor', 24, '#FFFFFF', 700, 'Lexend')}
      <circle cx="0" cy="22" r="26" fill="${C.mint}"/><path d="M-11,12 q4,-6 8,0 l-2,6 q4,9 10,12 l6,-2 q6,4 0,8 q-16,6 -26,-14 q-2,-6 4,-10z" fill="#0B4A3A"/>
      <circle cx="0" cy="92" r="8" fill="#463BC4"/>${wv(0)}${wv(1)}`;
  }
  function magnifier(k = 1) {
    return `<g opacity="${E.clamp(k).toFixed(3)}"><circle r="54" fill="#BFE9FF" opacity="0.18"/><circle r="54" fill="none" stroke="${C.amber}" stroke-width="10"/>
      <path d="M38,38 L92,92" stroke="${C.amber}" stroke-width="18" stroke-linecap="round"/><path d="M-26,-30 q14,-14 34,-10" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="0.6"/></g>`;
  }
  function beetle(T, walk = 0) {
    const leg = (i, side) => { const sw = Math.sin(T * 30 + i * 2 + side) * 6 * walk; return `<path d="M${-10 + i * 12},${side * 10} l${f(sw)},${side * 18}" stroke="#2B1A33" stroke-width="5" stroke-linecap="round"/>`; };
    return `${[0, 1, 2].map((i) => leg(i, 1) + leg(i, -1)).join('')}<ellipse cx="0" cy="0" rx="26" ry="18" fill="${C.pink}"/><path d="M-26,0 L26,0" stroke="#2B1A33" stroke-width="3"/>
      <circle cx="-8" cy="-8" r="4" fill="#2B1A33"/><circle cx="10" cy="7" r="4" fill="#2B1A33"/><circle cx="32" cy="0" r="11" fill="#2B1A33"/>
      <path d="M38,-6 q10,-12 18,-10 M38,6 q10,12 18,10" fill="none" stroke="#2B1A33" stroke-width="3" stroke-linecap="round"/>`;
  }
  // the prescription with a coffee smudge on line 2 (smudge 0..1) and line 3 dimmed (dim3 0..1)
  function rxSmudged(T, glow, smudge, dim3) {
    const L = ['Paracetamol 500 mg', 'Take 1 tablet', '3 times a day, after food'];
    let s = `<rect x="-290" y="-300" width="580" height="600" rx="22" fill="#05041A" opacity="0.3" transform="translate(10 14)"/>
      <rect x="-290" y="-300" width="580" height="600" rx="22" fill="#FFF8EC"/>
      <rect x="-290" y="-300" width="580" height="70" rx="22" fill="${C.mint}"/><rect x="-290" y="-256" width="580" height="26" fill="${C.mint}"/>
      ${txt(0, -252, 'CAMPUS PHARMACY', 30, '#0B4A3A', 800)}
      <text x="-240" y="-150" font-family="Gabarito" font-weight="800" font-size="72" fill="#4F46E5">R<tspan font-size="44" dy="16">x</tspan></text>`;
    L.forEach((t, i) => {
      const y = -58 + i * 92, op = i === 2 ? 1 - 0.65 * dim3 : 1;
      if (glow[i] > 0) s += `<rect x="-266" y="${y - 38}" width="536" height="76" rx="18" fill="${C.amber}" opacity="${(0.5 * E.clamp(glow[i])).toFixed(3)}"/>`;
      s += `<g opacity="${op.toFixed(3)}"><circle cx="-230" cy="${y}" r="22" fill="${STEP_COL[i]}"/>${txt(-230, y + 9, String(i + 1), 26, '#14113F', 800)}${txt(-190, y + 11, E.esc(t), 32, '#14113F', 600, 'Lexend', 'start')}</g>`;
    });
    if (smudge > 0) s += put(-60, 34, Math.min(1.1, smudge), `<ellipse cx="0" cy="0" rx="150" ry="44" fill="#8B5A2B" opacity="0.55"/><ellipse cx="40" cy="-6" rx="96" ry="30" fill="#6E4420" opacity="0.6"/><circle cx="-130" cy="-30" r="10" fill="#8B5A2B" opacity="0.6"/><circle cx="160" cy="22" r="7" fill="#8B5A2B" opacity="0.6"/><ellipse cx="0" cy="0" rx="150" ry="44" fill="none" stroke="#6E4420" stroke-width="5" opacity="0.5"/>`);
    return s + `<path d="M60,220 q30,-30 60,0 t60,0" fill="none" stroke="#4F46E5" stroke-width="5" stroke-linecap="round"/>`;
  }
  function sticky(T, lines, ks) {
    let s = `<rect x="-330" y="-160" width="660" height="320" rx="10" fill="#05041A" opacity="0.3" transform="translate(8 12)"/><rect x="-330" y="-160" width="660" height="320" rx="10" fill="${C.amber}"/>${txt(-290, -108, 'EXAM NOTE', 28, '#5A3B00', 800, 'Gabarito', 'start')}`;
    lines.forEach(([t, wt], i) => { if (ks[i] > 0) s += txt(-290 + (1 - ks[i]) * 20, -48 + i * 54, E.esc(t), 34, '#2A1A00', wt, 'Lexend', 'start', ks[i]); });
    return s;
  }
  const fadeIn = (T, t0) => { const o = 1 - seg(T, t0, t0 + 0.6); return o > 0 ? `<rect x="-400" y="-400" width="2720" height="1880" fill="#07061C" opacity="${o.toFixed(3)}"/>` : ''; };
  const camStill = (T, t0, end) => E.drift(E.camPath(T, [[t0 - 0.5, { x: 960, y: 540, z: 1.04 }], [t0 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
  const iW = NAMEERR[1].indexOf('weight'), iL2 = NE_OUT[2].indexOf('line 2');

  // ---------- e1-01: the stuck program from the end of Episode 5; mistakes are normal ----------
  shots.push({ id: 'open', from: 'e1-01', draw(lt, c) {
    const T = c.t, nm = W('e1-01', 2, 'normal'), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 530, z: 1.06 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
    let w = sky(T, 'skyO', 0.1, 0) + ground(T, 'gO');
    const calm = r(T, nm - 0.1, nm + 0.6);
    const lines = FIRST.map((s, i) => (i === 3 ? s.slice(0, -1) : s));
    let g = codePanel(T, { lines, title: 'first_program.py', red: [0, 0, 0, 1, 0], bar: 3, barK: 1 - 0.5 * calm, dim: FIRST.map((_, i) => (i === 0 ? 0.55 : 0)) });
    g += redStrip(panelH(5) / 2 + 30, 1);
    w += put(700, 420, 0.8, g);
    w += put(1540, 560 - 8 * env(T, nm, nm + 0.7, 0.2, 0.4), 0.85, computer(T, { face: T > nm + 0.1 ? 'open' : 'worried', look: -0.7, blink: E.blink(T, 5) }));
    w += put(960, 120, 1, `<rect x="-380" y="-60" width="760" height="104" rx="52" fill="${C.amber}"/>${txt(0, 16, 'When Python gets stuck', 54, '#2A1A00', 800)}`);
    w += fadeIn(T, 0);
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-02: a pharmacist meets a smudged line: she stops and asks ----------
  shots.push({ id: 'rx', from: 'e1-02', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('e1-02', 0), l1 = A('e1-02', 1), acts = W('e1-02', 1, 'acts'), l2 = A('e1-02', 2), ng = A('e1-02', 3), ask = A('e1-02', 4), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyR', 0.05, 0.25);
    const blinkK = T > ng ? 0.55 + 0.45 * Math.cos((T - ng) * 6) : 1;
    const gl = [env(T, l1, l2 + 0.1, 0.2, 0.25), T > l2 + 0.1 ? r(T, l2 + 0.1, l2 + 0.4) * blinkK : 0, 0];
    w += put(680, E.lerp(900, 540, r(T, s0 + 0.1, s0 + 0.8, 'out')), 0.95, rxSmudged(T, gl, pop(T, l2 - 0.1, 0.8), r(T, l2 + 0.4, l2 + 1.0)));
    // line one: she acts on it
    w += shown(T, 1400, 300, acts - 0.1, end + 1, medBox());
    // line two: she doesn't guess; a question mark, then the call to the doctor
    const qk = pop(T, ng + 0.1, 0.9);
    if (qk > 0) w += put(1000, 540 - 0.95 * 26 - 4, Math.min(1.1, qk), txt(0, 22, '?', 84, C.lilac, 800));
    w += shown(T, 1420, 650, ask + 0.6, end + 1, phone(T, r(T, ask + 0.8, ask + 1.1)), -6 + 3 * Math.sin(T * 14) * env(T, ask + 0.8, end, 0.2, 0.3));
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-03 .. e1-08: a name error: where and why ----------
  shots.push({ id: 'name', from: 'e1-03', xfade: 0.5, draw(lt, c) {
    const T = c.t, t3 = A('e1-03', 0), pr = A('e1-03', 2), fl = A('e1-03', 3), pt = W('e1-03', 3, 'prints');
    const n4 = A('e1-04', 0), wd = W('e1-04', 0, 'weight'), nb = A('e1-04', 1), st = A('e1-04', 2), rd = W('e1-04', 2, 'red');
    const nv = A('e1-05', 1), er = W('e1-06', 0, 'error'), wh = A('e1-06', 3);
    const why = A('e1-07', 0), nd = A('e1-07', 2), ne = A('e1-08', 0), lb = A('e1-08', 1), end = c.shot.end;
    const cam = camStill(T, t3, end);
    let w = sky(T, 'skyN', 0.0, 0.3);
    const toL = r(T, er - 0.6, er + 0.2), GX = E.lerp(960, 600, toL), GY = 351, SC = 0.9, OD = odY(3, 6);
    // the bar: lands on line 1 as the first line runs, moves to line 2 and turns red there
    let bar = null, barK = 0;
    if (T > fl - 0.2) { bar = r(T, n4 + 0.1, n4 + 0.45); barK = r(T, fl - 0.2, fl + 0.1); }
    const redK = r(T, st, st + 0.4);
    const hi = [{ line: 1, a: iW, b: iW + 6, col: E.mix(C.amber, RED, redK), k: env(T, wd - 0.1, end + 1, 0.2, 0.2) }];
    const tags = [{ line: 2, text: 'never ran', k: pop(T, nv + 0.1, 0.9) }];
    let g = codePanel(T, { lines: NAMEERR, title: 'program.py', bar, barK, barCol: E.mix(C.amber, RED, redK), press: env(T, pr - 0.05, pr + 0.25, 0.08, 0.15), hi, tags, dim: [0, 0, 0.6 * r(T, nv, nv + 0.4)] });
    // the output: the patient's name, then the red message
    const dimO = 0.6 * r(T, wh - 0.2, wh + 0.3);
    const rows = [{ s: NE_OUT[0], k: seg(T, pt - 0.1, pt + 0.4) }, ...typeRows(T, NE_OUT.slice(1), rd - 0.3, RED)];
    rows.forEach((o, j) => { if (j !== 2 && j !== 5) o.op = 1 - dimO; });
    rows[2].rng = [{ a: iL2, b: iL2 + 6, k: r(T, wh, wh + 0.3) }];
    rows[5].rng = [{ a: 0, b: NE_OUT[5].length, k: r(T, why, why + 0.3) }];
    if (T < why) rows[5].op = 1 - dimO;
    g += `<g transform="translate(0 ${f(OD)})">${outPanelE(T, rows, 6, r(T, rd - 0.3, rd + 0.2))}</g>`;
    g += tagPill(TW / 2 - 70, OD + RC(6, 2) - 12, pop(T, wh + 0.1, 0.9), 'WHERE', C.amber, '#2A1A00');
    g += tagPill(TW / 2 - 70, OD + RC(6, 5) - 12 - 6 * env(T, nd, nd + 0.6, 0.1, 0.3), pop(T, why + 0.1, 0.9), 'WHY', C.amber, '#2A1A00');
    const pk = pop(T, t3 - 0.1, 1.0);
    if (pk > 0) w += put(GX, GY, SC * Math.min(1, pk), g);
    // the computer, watching; it looks worried when the message turns red
    const ck = 1 - seg(T, er - 0.8, er - 0.3);
    if (ck > 0) w += `<g opacity="${ck.toFixed(3)}">${put(1680, 620, 0.6 * Math.min(1, pop(T, t3 + 0.4, 1)), computer(T, { face: T > st + 0.3 ? 'worried' : 'open', look: -0.8, blink: E.blink(T, 4) }))}</g>`;
    // the new word, then what a name error means
    w += newWordBlock(T, 'ERROR', ['A message from Python:', 'where it got stuck, and why.'], er - 0.1, ne - 0.3);
    w += shown(T, 1490, 380, ne - 0.1, end + 1, card(640, 250, 'NameError', RED, ['A word Python', "doesn't know."], 44));
    // the word, letter by letter, under the magnifying glass
    const mk = r(T, lb - 0.3, lb + 0.2);
    if (mk > 0) {
      const word = 'weight', sz = 84, adv = sz * CW * 1.35, x0 = 1490 - (word.length - 1) * adv / 2, mp = seg(T, lb + 0.2, lb + 2.2);
      const mx = E.lerp(x0, x0 + (word.length - 1) * adv, mp);
      word.split('').forEach((ch, i) => { const on = E.clamp(1 - Math.abs(mx - (x0 + i * adv)) / adv); w += txt(x0 + i * adv, 720 + 26, ch, sz, E.mix('#E0E4FF', C.amber, on), 700, MONO, 'middle', mk); });
      w += put(mx + 10, 700, mk, magnifier(1));
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-09: forget the quotes: the same error; the quotes come back ----------
  shots.push({ id: 'quotes', from: 'e1-09', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('e1-09', 0), s1 = A('e1-09', 1), nm = W('e1-09', 1, 'name'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyQ', 0.06, 0.3);
    const pr = s0 + 0.6, red0 = pr + 0.5, q0 = nm - 0.2, q1 = q0 + 0.9, OD = odY(1, 5);
    const m = r(T, q0, q1);
    let g = codePanel(T, { lines: [m > 0 ? '' : NOQ], title: 'program.py', press: env(T, pr - 0.05, pr + 0.25, 0.08, 0.15),
      hi: [{ line: 0, a: 6, b: 17, col: RED, k: env(T, red0, q0 + 0.2, 0.2, 0.3) }] });
    if (m > 0) {
      // the line redrawn while two quote marks drift in around the word and glow green
      const y = lineY(1, 0), word = 'Paracetamol';
      g += `<text x="${f(colX(0))}" y="${y}" font-family="${MONO}" font-weight="600" font-size="${FS}" fill="${C.cyan}">print(</text>`;
      g += `<text x="${f(colX(6 + m))}" y="${y}" font-family="${MONO}" font-weight="600" font-size="${FS}" fill="${E.mix('#E0E4FF', C.orange, m)}">${word}</text>`;
      g += `<text x="${f(colX(17 + 2 * m))}" y="${y}" font-family="${MONO}" font-weight="600" font-size="${FS}" fill="#E0E4FF">)</text>`;
      [6, 17 + m].forEach((cc, i) => { g += `<text x="${f(colX(cc))}" y="${f(y - 70 * (1 - m))}" font-family="${MONO}" font-weight="800" font-size="${FS}" fill="${C.mint}" opacity="${m.toFixed(3)}">"</text>`; });
      const gk = env(T, q1 - 0.1, end + 1, 0.2, 0.2);
      [6, 18].forEach((cc) => { g += `<rect x="${f(colX(cc) - 4)}" y="${f(y - 38)}" width="${f(FS * CW + 8)}" height="50" rx="10" fill="${C.mint}" opacity="${(0.35 * gk).toFixed(3)}"/>`; });
    }
    const fixed = r(T, q1 + 0.2, q1 + 0.6);
    let rows = typeRows(T, NQ_OUT, red0, RED);
    rows.forEach((o) => { o.op = 1 - fixed; });
    if (fixed > 0) rows = [{ s: 'Paracetamol', k: seg(T, q1 + 0.6, q1 + 1.0) }];
    g += `<g transform="translate(0 ${f(OD)})">${outPanelE(T, rows, 5, r(T, red0 - 0.2, red0 + 0.2) * (1 - fixed))}</g>`;
    w += put(960, 366, 0.95 * Math.min(1, pop(T, s0 - 0.1, 1.0)), g);
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-10 .. e1-14: a missing bracket: a syntax error stops everything; fixed, every line runs ----------
  shots.push({ id: 'syntax', from: 'e1-10', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('e1-10', 0), mb = A('e1-10', 1), p11 = A('e1-11', 0), ne = A('e1-11', 2);
    const rem = A('e1-12', 1), sx = W('e1-13', 0, 'syntax'), se = W('e1-13', 1, 'syntax error'), fx = A('e1-14', 0), prs = W('e1-14', 0, 'press'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyS', 0.08, 0.3);
    const toL = r(T, sx - 0.6, sx + 0.2), GX = E.lerp(960, 600, toL), GY = 397, SC = 0.9, OD = odY(3, 4);
    const fixK = T > fx + 0.3 ? 1 : 0, runAt = prs + 0.1, steps = [runAt + 0.3, runAt + 0.75, runAt + 1.2];
    let bar = null, barK = 0;
    if (T > steps[0] - 0.15) { bar = stepSlot(T, steps, 0.3); barK = r(T, steps[0] - 0.15, steps[0]); }
    const press = Math.max(env(T, p11 - 0.05, p11 + 0.25, 0.08, 0.15), env(T, runAt - 0.05, runAt + 0.25, 0.08, 0.15));
    const box = [{ line: 1, a: 14, b: 15, col: C.amber, k: (0.75 + 0.25 * Math.sin(T * 7)) * env(T, mb + 0.6, fx + 0.3, 0.2, 0.2) }];
    const tags = [{ line: 0, text: 'never ran', k: pop(T, ne + 0.1, 0.9) * (1 - seg(T, fx, fx + 0.3)) }];
    const hi = [{ line: 1, a: 14, b: 15, col: C.mint, k: env(T, fx + 0.3, prs, 0.15, 0.3) }];
    let g = codePanel(T, { lines: fixK ? SYN_FIX : SYN, title: 'program.py', bar, barK, press, box, tags, hi, dim: [0.6 * r(T, ne, ne + 0.4) * (1 - fixK), 0, 0] });
    // the check runs down from the top, catches on the missing bracket and stops
    const sk = r(T, rem + 0.2, rem + 1.2, 'in'), sOut = 1 - seg(T, rem + 2.6, rem + 3.1);
    if (sk > 0 && sOut > 0) {
      const y = E.lerp(-panelH(3) / 2 + 50, lineY(3, 1) + 12, sk) + (sk >= 1 ? Math.sin(T * 40) * 4 * env(T, rem + 1.2, rem + 1.8, 0.05, 0.3) : 0);
      const hit = sk >= 1 ? 1 : 0;
      g += `<rect x="${-TW / 2 + 14}" y="${f(y - 34)}" width="${TW - 28}" height="34" rx="12" fill="${hit ? RED : '#FFFFFF'}" opacity="${((hit ? 0.35 : 0.3) * sOut).toFixed(3)}"/>`;
    }
    // the output: only the red message, then, after the fix, all three lines
    const clr = seg(T, fx + 0.1, fx + 0.4);
    let rows = typeRows(T, SYN_OUT, p11 + 0.5, RED);
    rows.forEach((o) => { o.op = 1 - clr; });
    if (T > fx + 0.4) rows = FIX_OUT.map((s, j) => ({ s, k: seg(T, steps[j] + 0.15, steps[j] + 0.45) }));
    g += `<g transform="translate(0 ${f(OD)})">${outPanelE(T, rows, 4, r(T, p11 + 0.3, p11 + 0.6) * (1 - clr))}</g>`;
    w += put(GX, GY, SC * Math.min(1, pop(T, s0 - 0.1, 1.0)), g);
    // the new words
    w += newWordBlock(T, 'SYNTAX', ['The grammar rules of a language:', 'where brackets, quotes and commas go.'], sx - 0.1, fx + 0.3);
    w += shown(T, 1490, 790, se - 0.1, fx + 0.3, card(660, 260, 'SYNTAX ERROR', RED, ['A writing mistake that breaks', "those rules. Python won't start", 'until you fix it.'], 40, 'Gabarito'));
    // after the fix: the computer smiles
    const ck = pop(T, fx + 0.5, 1.0);
    if (ck > 0) w += put(1500, 560, 0.8 * Math.min(1, ck), computer(T, { face: T > steps[2] + 0.5 ? 'happy' : 'open', look: -0.8, blink: E.blink(T, 4) }));
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-15: a bug, and debugging ----------
  shots.push({ id: 'bug', from: 'e1-15', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('e1-15', 0), bg = W('e1-15', 0, 'bug'), db = W('e1-15', 1, 'debugging'), rd = A('e1-15', 2), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyB', 0.1, 0.3);
    const steps = [rd + 0.3, rd + 1.1, rd + 1.9];
    let g = codePanel(T, { lines: SYN_FIX, title: 'program.py', hi: steps.map((t, i) => ({ line: i, a: 0, b: SYN_FIX[i].length, col: C.amber, k: env(T, t - 0.1, i === 2 ? end + 1 : steps[i + 1], 0.15, 0.2) })) });
    // the beetle scuttles out of the gap where the bracket was missing, and off the edge of the tile
    const bk = seg(T, s0 + 0.2, s0 + 1.8);
    if (bk > 0 && bk < 1) {
      const x = E.lerp(colX(14.5), TW / 2 + 120, E.ease.io(bk)), y = lineY(3, 1) - 13 + Math.sin(bk * 9) * 6;
      g += `<g opacity="${(1 - seg(bk, 0.85, 1)).toFixed(3)}">${put(x, y, 1.1, beetle(T, 1))}</g>`;
    }
    // the magnifying glass moves down the code, line by line
    const mk = r(T, rd, rd + 0.3);
    if (mk > 0) g += put(colX(16) + 40, lineY(3, stepSlot(T, steps, 0.4)) - 13, 0.8, magnifier(mk));
    w += put(600, 530, 0.9, g);
    w += shown(T, 1490, 390, bg - 0.1, end + 1, card(680, 250, 'BUG', C.pink, ['A mistake in your code that makes', 'it stop, or give a wrong result.'], 48, 'Gabarito'));
    w += shown(T, 1490, 700, db - 0.1, end + 1, card(680, 200, 'DEBUGGING', C.mint, ['Finding and fixing bugs.'], 48, 'Gabarito'));
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-16: a bug that doesn't stop: the label that said ten tablets ----------
  shots.push({ id: 'wrong', from: 'e1-16', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('e1-16', 0), s1 = A('e1-16', 1), tt = W('e1-16', 1, 'ten tablets'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyW', 0.1, 0) + ground(T, 'gW');
    w += put(640, 560, 0.9, computer(T, { face: 'happy', look: 0.7, blink: E.blink(T, 5) }));
    // a music note bobs over the oblivious computer
    w += txt(820 + Math.sin(T * 2) * 10, 300 + Math.sin(T * 3) * 12, '♪', 64, C.lilac, 800, 'Gabarito', 'middle', r(T, s0 + 0.5, s0 + 1.0));
    // the label prints
    const lk = r(T, s0 + 0.3, s0 + 1.2, 'out');
    if (lk > 0) {
      let s = `<rect x="-170" y="0" width="340" height="${f(200 * lk)}" rx="14" fill="#FFFFFF"/><g opacity="${seg(lk, 0.5, 1).toFixed(3)}">
        <rect x="-170" y="0" width="340" height="40" rx="14" fill="${C.mint}"/><rect x="-170" y="24" width="340" height="16" fill="${C.mint}"/>${txt(0, 29, 'CAMPUS PHARMACY', 22, '#0B4A3A', 800)}
        ${txt(-146, 84, 'Paracetamol 500 mg', 26, '#14113F', 700, 'Lexend', 'start')}
        <text x="-146" y="124" font-family="Lexend" font-weight="500" font-size="24" fill="#14113F">Take <tspan fill="#E5484D" font-weight="800">10</tspan> tablets</text>
        ${txt(-146, 162, '3 times a day, after food', 24, '#14113F', 500, 'Lexend', 'start')}</g>`;
      // the beetle walks over and sits on the 10
      const bw = seg(T, tt - 0.8, tt + 0.2);
      if (bw > 0) s += put(E.lerp(220, -64, E.ease.out(bw)), E.lerp(70, 112, bw), 0.62, beetle(T, bw < 1 ? 1 : 0));
      w += put(1300, 260, 1.45, s);
    }
    w += txt(1300, 640, 'No red message. Just a wrong answer.', 40, C.lilac, 700, 'Lexend', 'middle', r(T, s1 + 0.2, s1 + 0.8));
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-17 .. e1-18: when Python stops, it points at the exact line: easy to test and debug ----------
  shots.push({ id: 'exam', from: 'e1-17', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('e1-17', 0), it = W('e1-17', 1, 'interpreted'), nmL = A('e1-18', 0), rm = A('e1-18', 1), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyE', 0.12, 0.3);
    const OD = odY(3, 6);
    let g = codePanel(T, { lines: NAMEERR, title: 'program.py', bar: 1, barK: r(T, s0 + 0.2, s0 + 0.6), barCol: RED, hi: [{ line: 1, a: iW, b: iW + 6, col: RED, k: 1 }], dim: [0, 0, 0.6] });
    const whereK = r(T, s0 + 0.4, s0 + 0.8), whyK = r(T, rm, rm + 0.4);
    const rows = [{ s: NE_OUT[0], k: 1 }, ...NE_OUT.slice(1).map((s) => ({ s, k: 1, col: RED }))];
    rows[2].rng = [{ a: iL2, b: iL2 + 6, k: whereK }];
    rows[5].rng = [{ a: 0, b: NE_OUT[5].length, k: whyK }];
    g += `<g transform="translate(0 ${f(OD)})">${outPanelE(T, rows, 6, 1)}</g>`;
    g += tagPill(TW / 2 - 70, OD + RC(6, 2) - 12, pop(T, s0 + 0.5, 0.9), 'WHERE', C.amber, '#2A1A00');
    g += tagPill(TW / 2 - 70, OD + RC(6, 5) - 12, pop(T, rm + 0.1, 0.9), 'WHY', C.amber, '#2A1A00');
    // a thread from WHERE in the message to the line in the code
    const tk = r(T, s0 + 0.8, s0 + 1.6);
    if (tk > 0) { const x0 = TW / 2 + 6, y0 = lineY(3, 1) - 12, y1 = OD + RC(6, 2) - 12, bx = x0 + 110; g += `<path d="M${x0},${f(y0)} C${bx},${f(y0)} ${bx},${f(y1)} ${x0 + 0},${f(y1)}" fill="none" stroke="${C.amber}" stroke-width="5" stroke-dasharray="900" stroke-dashoffset="${f(900 * (1 - tk))}"/>`; }
    w += put(600, 351, 0.9 * Math.min(1, pop(T, s0 - 0.2, 1)), g);
    const L = [['Interpreted, so easy to', 800], ['test and debug: Python', 600], ['stops at the exact line.', 600]];
    const ks = [r(T, it + 0.2, it + 0.7), r(T, it + 1.0, it + 1.5), r(T, it + 1.6, it + 2.1)];
    w += shown(T, 1490, 360, it - 0.2, end + 1, sticky(T, L, ks), -2);
    // the computer gives a small nod
    const ck = pop(T, nmL, 1.0);
    if (ck > 0) w += put(1500, 800 + 10 * Math.max(0, Math.sin((T - rm) * 7)) * env(T, rm + 0.8, rm + 2.2, 0.2, 0.4), 0.55 * Math.min(1, ck), computer(T, { face: 'happy', look: -0.8, blink: E.blink(T, 4) }));
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-19: next: your turn ----------
  shots.push({ id: 'close', from: 'e1-19', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('e1-19', 0), tn = W('e1-19', 0, 'turn'), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 540, z: 1.04 }], [s0 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 520, z: 1.06 }]]), T, 0.5);
    let w = sky(T, 'skyC', 0.1, 0) + ground(T, 'gC');
    let g = codePanel(T, { lines: [''], title: 'program.py' });
    if (Math.floor(T * 1.8) % 2 === 0) g += `<rect x="${f(colX(0))}" y="${f(lineY(1, 0) - 34)}" width="5" height="44" fill="${C.amber}"/>`;
    w += put(700, 470, 0.95, g);
    w += put(1540, 560, 0.85, computer(T, { face: 'open', look: -0.7, blink: E.blink(T, 5) }));
    const hq = pop(T, tn - 0.2, 1.0);
    if (hq > 0) w += put(960, 160, hq, `<rect x="-220" y="-64" width="440" height="112" rx="56" fill="${C.amber}"/>${txt(0, 18, 'Your turn', 62, '#2A1A00', 800)}`);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-1/e1'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(W('e1-01', 2, 'normal'), 'chime', 0.35);
      add(A('e1-02', 0) + 0.1, 'paper', 0.5, 0.6);
      add(A('e1-02', 1), 'tick', 0.7);
      add(W('e1-02', 1, 'acts') - 0.1, 'pop', 0.5);
      add(A('e1-02', 2) - 0.1, 'tap', 0.6);
      add(A('e1-02', 3) + 0.1, 'pop', 0.4);
      add(A('e1-02', 4) + 0.6, 'pop', 0.5);
      [0.8, 1.6, 2.4].forEach((d) => add(A('e1-02', 4) + d, 'blink', 0.6));
      add(A('e1-03', 0) - 0.2, 'whoosh', 0.35, 0.6);
      add(A('e1-03', 2), 'enter', 0.6);
      add(A('e1-03', 3) - 0.2, 'tick', 0.8);
      add(W('e1-03', 3, 'prints') - 0.1, 'pop', 0.45);
      add(A('e1-04', 0) + 0.1, 'tick', 0.8);
      add(W('e1-04', 2, 'red') - 0.35, 'low', 0.9);
      add(A('e1-05', 1) + 0.1, 'tap', 0.4);
      add(W('e1-06', 0, 'error') - 0.4, 'chime', 0.45);
      add(W('e1-06', 0, 'error') - 0.05, 'title', 0.55);
      add(A('e1-06', 3) + 0.1, 'pop', 0.5);
      add(A('e1-07', 0) + 0.1, 'pop', 0.5);
      add(A('e1-08', 0) - 0.1, 'pop', 0.5);
      add(A('e1-08', 1) + 0.2, 'whoosh', 0.25, 2.0);
      add(A('e1-09', 0) - 0.2, 'whoosh', 0.35, 0.6);
      add(A('e1-09', 0) + 0.6, 'enter', 0.55);
      add(A('e1-09', 0) + 1.0, 'low', 0.7);
      add(W('e1-09', 1, 'name') - 0.2, 'whoosh', 0.3, 0.8);
      add(W('e1-09', 1, 'name') + 0.7, 'chime', 0.4);
      add(A('e1-10', 0) - 0.2, 'whoosh', 0.35, 0.6);
      add(A('e1-11', 0), 'enter', 0.6);
      add(A('e1-11', 0) + 0.5, 'low', 0.8);
      add(A('e1-11', 2) + 0.1, 'tap', 0.4);
      add(A('e1-12', 1) + 0.2, 'whoosh', 0.3, 1.0);
      add(A('e1-12', 1) + 1.2, 'tap', 0.8);
      add(W('e1-13', 0, 'syntax') - 0.4, 'chime', 0.45);
      add(W('e1-13', 0, 'syntax') - 0.05, 'title', 0.55);
      add(W('e1-13', 1, 'syntax error') - 0.1, 'pop', 0.5);
      add(A('e1-14', 0) + 0.3, 'key', 0.5);
      add(W('e1-14', 0, 'press') + 0.1, 'enter', 0.6);
      [0.3, 0.75, 1.2].forEach((d) => { add(W('e1-14', 0, 'press') + 0.1 + d, 'tick', 0.7); add(W('e1-14', 0, 'press') + 0.25 + d, 'pop', 0.35); });
      add(A('e1-15', 0) + 0.2, 'whoosh', 0.25, 1.4);
      add(W('e1-15', 0, 'bug') - 0.1, 'pop', 0.5);
      add(W('e1-15', 1, 'debugging') - 0.1, 'pop', 0.5);
      [0.3, 1.1, 1.9].forEach((d) => add(A('e1-15', 2) + d, 'tick', 0.6));
      add(A('e1-16', 0) + 0.3, 'paper', 0.5, 0.8);
      add(W('e1-16', 1, 'ten tablets') + 0.2, 'tap', 0.5);
      add(A('e1-17', 0) + 0.8, 'chalk', 0.35, 0.8);
      add(W('e1-17', 1, 'interpreted') - 0.2, 'paper', 0.5, 0.6);
      add(A('e1-18', 1) + 0.1, 'pop', 0.45);
      add(W('e1-19', 0, 'turn') - 0.2, 'pop', 0.6);
      return o;
    },
  };
})();
