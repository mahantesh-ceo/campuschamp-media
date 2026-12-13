// Chapter 1.2, Episode 7 "When Python gets stuck": narrator-led, same look as Episodes 1 to 6 (the art kit below is copied from 1-2/w1.js).
// python --version typed at >>> gives a NameError (exit() and the terminal fix it); import numpyy gives ModuleNotFoundError;
// a Campus Pharmacy order; two reminder cards (PATH, Notepad .py.txt); the exam note; the hook to the first task.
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
      const pl = E.clamp(o.plain || 0);
      if (nn > 0 && pl < 1) s += `<text x="${f(TX + dx(i))}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="${FS}" xml:space="preserve" opacity="${((1 - 0.7 * dim) * (1 - pl)).toFixed(3)}">${spans(ln.slice(0, nn))}</text>`;
      if (nn > 0 && pl > 0) s += `<text x="${f(TX + dx(i))}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="${FS}" xml:space="preserve" fill="#A9A7C8" opacity="${pl.toFixed(3)}">${E.esc(ln.slice(0, nn))}</text>`;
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
  const tagPill = (x, y, k, text, bg, ink, size = 26) => (k > 0 ? pill(x, y, Math.min(1.1, k), text, bg, ink, size) : '');
  const fadeIn = (T, t0) => { const o = 1 - seg(T, t0, t0 + 0.6); return o > 0 ? `<rect x="-400" y="-400" width="2720" height="1880" fill="#07061C" opacity="${o.toFixed(3)}"/>` : ''; };
  const camStill = (T, t0, end) => E.drift(E.camPath(T, [[t0 - 0.5, { x: 960, y: 540, z: 1.04 }], [t0 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
  const bigTick = (k) => (k > 0 ? `<circle r="40" fill="${C.mint}"/><path d="M-18,2 L-5,15 L20,-12" fill="none" stroke="#0B4A3A" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>` : '');

  // ---------- shared pieces for chapter 1.2 ----------
  const PYV = 'Python 3.15.3';
  const C4 = ['print("Drug: Paracetamol")', 'print("Strength:", 500, "mg")', 'print("Daily dose:", 500 * 3, "mg")'];
  const OUT3 = ['Drug: Paracetamol', 'Strength: 500 mg', 'Daily dose: 1500 mg'];
  const NOTREC = ["'python' is not recognized as an internal or external command,", 'operable program or batch file.'];
  // a laptop on the planet: screen (w x h) above a keyboard deck; inner is drawn inside the screen
  function laptop(inner = '', glow = 0) {
    return `<ellipse cx="0" cy="214" rx="380" ry="28" fill="#05041A" opacity="0.35"/>
      <path d="M-380,200 L380,200 L340,160 L-340,160 Z" fill="#463BC4"/><rect x="-380" y="196" width="760" height="18" rx="9" fill="#6E62F5"/>
      <rect x="-60" y="198" width="120" height="8" rx="4" fill="#2B2470"/>
      <rect x="-320" y="-230" width="640" height="392" rx="30" fill="#6E62F5"/>
      <rect x="-296" y="-206" width="592" height="344" rx="16" fill="#14113F"/>
      ${glow ? `<rect x="-296" y="-206" width="592" height="344" rx="16" fill="${C.amber}" opacity="${(0.14 * glow).toFixed(3)}"/>` : ''}
      ${inner}`;
  }
  // the interpreter as a part: a dark block with the amber reading bar and three code lines
  function interpBox(k = 1, lit = 1) {
    return `<g opacity="${E.clamp(k).toFixed(3)}"><rect x="-170" y="-92" width="340" height="184" rx="24" fill="#1E1A5C" stroke="${C.amber}" stroke-width="5"/>
      ${E.glow(-120, -20, 50, C.amber, (0.4 * lit).toFixed(3))}
      ${[0, 1, 2].map((i) => `<rect x="-110" y="${-48 + i * 34}" width="${[190, 150, 210][i]}" height="14" rx="7" fill="${i === 1 ? C.amber : '#5B4FC4'}" opacity="${i === 1 ? (0.4 + 0.6 * lit).toFixed(3) : '1'}"/>`).join('')}
      <rect x="-138" y="-24" width="10" height="30" rx="5" fill="${C.amber}"/>
      ${txt(0, 70, 'INTERPRETER', 26, C.amber, 800)}</g>`;
  }
  // a desktop-app window: title bar with three dots and a title; body colour; returns the frame only
  function win(w, h, title, body = '#F4F2FF', bar = '#DAD6FF', ink = '#2B2470') {
    return `<rect x="${f(-w / 2 + 10)}" y="${f(-h / 2 + 14)}" width="${w}" height="${h}" rx="22" fill="#05041A" opacity="0.4"/>
      <rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="22" fill="${body}"/>
      <path d="M${-w / 2},${-h / 2 + 60} L${-w / 2},${-h / 2 + 22} Q${-w / 2},${-h / 2} ${-w / 2 + 22},${-h / 2} L${w / 2 - 22},${-h / 2} Q${w / 2},${-h / 2} ${w / 2},${-h / 2 + 22} L${w / 2},${-h / 2 + 60} Z" fill="${bar}"/>
      ${[0, 1, 2].map((i) => `<circle cx="${-w / 2 + 34 + i * 30}" cy="${-h / 2 + 30}" r="9" fill="${['#FF6B6B', C.amber, C.mint][i]}"/>`).join('')}
      ${txt(0, -h / 2 + 40, E.esc(title), 26, ink, 700, 'Lexend')}`;
  }
  // a checkbox row: box (ticked by k), label
  function checkRow(x, y, label, tick, glow = 0, size = 30, ink = '#2B2470') {
    let s = '';
    if (glow > 0) s += `<rect x="${f(x - 18)}" y="${f(y - 30)}" width="${f(label.length * size * 0.55 + 90)}" height="60" rx="14" fill="${C.amber}" opacity="${(0.45 * E.clamp(glow)).toFixed(3)}"/>`;
    s += `<rect x="${f(x)}" y="${f(y - 17)}" width="34" height="34" rx="7" fill="#FFFFFF" stroke="#6E62F5" stroke-width="4"/>`;
    if (tick > 0) s += `<path d="M${f(x + 7)},${f(y)} L${f(x + 15)},${f(y + 9)} L${f(x + 29)},${f(y - 9)}" fill="none" stroke="#0B4A3A" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="40" stroke-dashoffset="${f(40 * (1 - E.clamp(tick)))}"/>`;
    s += txt(x + 52, y + 11, E.esc(label), size, ink, 600, 'Lexend', 'start');
    return s;
  }
  // a terminal: dark window with monospaced rows [{ s, k, col }]
  function terminal(w, h, title, rows, size = 34, light = false) {
    let s = win(w, h, title, light ? '#1B1B2B' : '#0B0A1F', light ? '#C9C7D9' : '#2B2470', light ? '#2B2470' : '#C9C7FF');
    rows.forEach((o, i) => {
      if (!o || o.k <= 0) return;
      const nn = Math.ceil(o.s.length * E.clamp(o.k));
      s += `<text x="${f(-w / 2 + 36)}" y="${f(-h / 2 + 120 + i * size * 1.5)}" font-family="${MONO}" font-weight="600" font-size="${size}" fill="${o.col || '#E0E4FF'}" xml:space="preserve">${E.esc(o.s.slice(0, nn))}</text>`;
    });
    return s;
  }
  function sticky(lines, ks, hw = 380) {
    let s = `<rect x="${-hw}" y="-150" width="${2 * hw}" height="300" rx="10" fill="#05041A" opacity="0.3" transform="translate(8 12)"/><rect x="${-hw}" y="-150" width="${2 * hw}" height="300" rx="10" fill="${C.amber}"/>${txt(-hw + 40, -96, 'EXAM NOTE', 28, '#5A3B00', 800, 'Gabarito', 'start')}`;
    lines.forEach((t, i) => { if (ks[i] > 0) s += `<text x="${f(-hw + 40 + (1 - ks[i]) * 20)}" y="${-30 + i * 64}" font-family="Lexend" font-weight="700" font-size="36" fill="#2A1A00" opacity="${E.clamp(ks[i]).toFixed(3)}" xml:space="preserve">${t}</text>`; });
    return s;
  }
  const mono = (s, col = '#2A1A00') => `<tspan font-family="${MONO}" fill="${col}">${E.esc(s)}</tspan>`;

  // ---------- shared pieces for Episode 2 ----------
  const L3 = C4, L3CUT = [C4[0].slice(0, -1), C4[1], C4[2]];
  // Notepad: white window, every character the same plain black
  function notepad(w, h, title, lines, typed = 1e9, flash = 0) {
    let s = win(w, h, title, '#FFFFFF', '#E9E9EF', '#333344');
    s += ['File', 'Edit', 'View'].map((t, i) => txt(-w / 2 + 40 + i * 90, -h / 2 + 96, t, 24, '#555566', 500, 'Lexend', 'start')).join('');
    s += `<path d="M${-w / 2},${-h / 2 + 116} L${w / 2},${-h / 2 + 116}" stroke="#E0E0E8" stroke-width="2"/>`;
    let left = typed;
    lines.forEach((ln, i) => {
      const nn = Math.max(0, Math.min(ln.length, left)); left -= ln.length + 1;
      const y = -h / 2 + 180 + i * 60;
      if (flash > 0) [[0, 5], [6, ln.indexOf('"', 7) + 1]].forEach(([a, b], j) => { s += `<rect x="${f(-w / 2 + 40 + a * 34 * CW - 4)}" y="${f(y - 34)}" width="${f((b - a) * 34 * CW + 8)}" height="46" rx="8" fill="#B9B9C8" opacity="${(0.45 * env(flash, j * 0.3, j * 0.3 + 0.4, 0.1, 0.1)).toFixed(3)}"/>`; });
      if (nn > 0) s += `<text x="${f(-w / 2 + 40)}" y="${f(y)}" font-family="${MONO}" font-weight="500" font-size="34" fill="#1A1A22" xml:space="preserve">${E.esc(ln.slice(0, nn))}</text>`;
    });
    return s;
  }
  const wavy = (x0, x1, y) => { let d = `M${f(x0)},${f(y)}`; for (let x = x0; x < x1; x += 16) d += ` q4,-7 8,0 t8,0`; return `<path d="${d}" fill="none" stroke="${RED}" stroke-width="4" stroke-linecap="round"/>`; };
  function paperSlip() {
    let s = `<rect x="-200" y="-240" width="400" height="480" rx="14" fill="#05041A" opacity="0.3" transform="translate(8 12)"/><rect x="-200" y="-240" width="400" height="480" rx="14" fill="#F7F3E8"/>`;
    s += txt(-150, -160, 'Rx', 60, '#2B2470', 800, 'Gabarito', 'start');
    [[-80, 260], [-10, 220], [60, 240], [130, 180]].forEach(([y, wd]) => { s += `<path d="M-150,${y} q${wd / 4},-10 ${wd / 2},0 t${wd / 2},0" fill="none" stroke="#4F46E5" stroke-width="5" stroke-linecap="round"/>`; });
    return s;
  }
  function software(kSpell, kWarn, kLabel) {
    let s = win(560, 480, 'Pharmacy billing', '#14113F', '#2B2470', '#C9C7FF');
    [['Drug', 'Paracetamol 500 mg'], ['Dose', '1 tablet, 3 times a day'], ['Patient', 'Ananya']].forEach(([a, b], i) => {
      s += txt(-240, -110 + i * 70, a, 24, '#9A98C8', 600, 'Lexend', 'start') + txt(-110, -110 + i * 70, b, 28, '#FFFFFF', 600, 'Lexend', 'start');
    });
    if (kSpell > 0) s += put(-150, 140, Math.min(1.1, kSpell), chip('Spelling ✓', C.mint, '#0B4A3A', 26, 'Lexend'));
    if (kWarn > 0) s += put(60, 140, Math.min(1.1, kWarn), `<path d="M-30,22 L0,-30 L30,22 Z" fill="${C.amber}" stroke="${C.amber}" stroke-width="6" stroke-linejoin="round"/>${txt(0, 14, '!', 34, '#2A1A00', 800)}${txt(46, 12, 'Check dose', 24, C.amber, 700, 'Lexend', 'start')}`);
    if (kLabel > 0) s += `<g transform="translate(0 ${f(240 + 70 * E.clamp(kLabel))})" opacity="${E.clamp(kLabel * 2).toFixed(3)}"><rect x="-200" y="-40" width="400" height="80" rx="10" fill="#FFFFFF"/>${txt(0, -8, 'CAMPUS PHARMACY', 22, '#2B2470', 800)}${txt(0, 24, 'Paracetamol 500 mg', 22, '#2B2470', 600, 'Lexend')}</g>`;
    return s;
  }


  const puzzle = (col) => `<path d="M-60,-40 L-14,-40 a14,14 0 1 1 28,0 L60,-40 L60,40 L-60,40 Z" fill="${col}"/>${txt(0, 12, 'Py', 34, '#0B2A4A', 800, MONO)}`;
  const IDES = [
    { name: 'Jupyter Notebook', sub: 'cells and graphs', best: 'Data and graphs', col: C.orange, ink: '#3A1E00' },
    { name: 'PyCharm', sub: 'by JetBrains', best: 'Larger projects', col: C.mint, ink: '#0B4A3A' },
    { name: 'VS Code', sub: 'by Microsoft', best: 'All-round coding', col: C.cyan, ink: '#0B2A4A' },
  ];
  // simple generic icons (no brand logos)
  function ideIcon(i) {
    const col = IDES[i].col;
    if (i === 0) return `<rect x="-46" y="-56" width="92" height="112" rx="12" fill="${col}"/>${[-30, -2, 26].map((y) => `<rect x="-56" y="${y}" width="22" height="10" rx="5" fill="#14113F"/>`).join('')}
      <rect x="-22" y="-34" width="52" height="14" rx="5" fill="#3A1E00" opacity="0.55"/>${[[-18, 18], [-2, 30], [14, 8], [30, 22]].map(([x, hh]) => `<rect x="${x - 2}" y="${40 - hh}" width="12" height="${hh}" rx="3" fill="#3A1E00"/>`).join('')}`;
    if (i === 3) return `${cloud(IDES[3].col)}<rect x="-22" y="-6" width="44" height="30" rx="4" fill="#3A1E00"/><path d="M-12,6 L12,6 M-12,15 L6,15" stroke="${IDES[3].col}" stroke-width="4"/>`;
    if (i === 1) return `<rect x="-56" y="-56" width="112" height="112" rx="22" fill="${col}"/><path d="M-30,-30 L-30,30 M-30,-14 L4,-14 M-30,18 L4,18" stroke="#0B4A3A" stroke-width="8" stroke-linecap="round" fill="none"/>
      <rect x="6" y="-24" width="28" height="20" rx="4" fill="#0B4A3A"/><rect x="6" y="8" width="28" height="20" rx="4" fill="#0B4A3A"/>`;
    return `<rect x="-56" y="-56" width="112" height="112" rx="22" fill="${col}"/>${txt(0, 18, '{ }', 54, '#0B2A4A', 800, MONO)}`;
  }
  // an IDE card: flip 0 shows the question-mark back, 1 the face; best = 0..1 lights the 'best for' pill
  function ideCard(i, flip, best = 0, ring = 0) {
    const c = IDES[i], W2 = 220, H2 = 190, sx = Math.max(0.02, Math.abs(Math.cos(Math.PI * E.clamp(flip))));
    let s = `<rect x="${-W2 + 8}" y="${-H2 + 12}" width="${2 * W2}" height="${2 * H2}" rx="30" fill="#05041A" opacity="0.35"/>`;
    if (ring > 0) s += E.glow(0, 0, 300, C.amber, (0.35 * ring).toFixed(3)) + `<rect x="${-W2 - 14}" y="${-H2 - 14}" width="${2 * W2 + 28}" height="${2 * H2 + 28}" rx="40" fill="none" stroke="${C.amber}" stroke-width="8" opacity="${E.clamp(ring).toFixed(3)}"/>`;
    s += `<rect x="${-W2}" y="${-H2}" width="${2 * W2}" height="${2 * H2}" rx="30" fill="#14113F" stroke="${c.col}" stroke-width="5"/>`;
    if (flip < 0.5) s += txt(0, 50, '?', 160, c.col, 800);
    else {
      s += put(0, -88, 1, ideIcon(i));
      s += txt(0, 34, c.name, c.name.length > 10 ? 40 : 48, '#FFFFFF', 800);
      s += txt(0, 78, c.sub, 26, '#9A98C8', 600, 'Lexend');
      if (best > 0) s += put(0, 140, Math.min(1.1, best), chip(c.best, c.col, c.ink, 28, 'Lexend'));
    }
    return `<g transform="scale(${sx.toFixed(3)} 1)">${s}</g>`;
  }
  const CARD_X = [420, 960, 1500], CARD_Y = 440;

  // ---------- shared pieces for Episode 7 ----------
  // a terminal whose rows sit on a fixed grid; rows [{ s, k, col, cur, box: [a, b, k, col] }]
  const TS = 30, TLH = 46;
  const tX = (w, col) => -w / 2 + 36 + col * TS * CW;
  function term(T, w, h, title, rows) {
    let s = win(w, h, title, '#0B0A1F', '#2B2470', '#C9C7FF');
    rows.forEach((o, i) => {
      if (!o || o.k <= 0) return;
      const y = -h / 2 + 112 + i * TLH, nn = Math.ceil(o.s.length * E.clamp(o.k));
      if (o.box && o.box[2] > 0) { const [a, b, k, col] = o.box; s += `<rect x="${f(tX(w, a) - 8)}" y="${f(y - 34)}" width="${f((b - a) * TS * CW + 16)}" height="46" rx="10" fill="${col}" opacity="${(0.22 * E.clamp(k)).toFixed(3)}" stroke="${col}" stroke-width="3"/>`; }
      s += `<text x="${f(tX(w, 0))}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="${TS}" fill="${o.col || '#E0E4FF'}" xml:space="preserve">${E.esc(o.s.slice(0, nn))}</text>`;
      if (o.cur && Math.floor(T * 2.2) % 2 === 0) s += `<rect x="${f(tX(w, nn) + 2)}" y="${f(y - 26)}" width="16" height="32" fill="${C.amber}"/>`;
    });
    return s;
  }
  const typed = (T, s, t0, dur) => s.slice(0, Math.floor(s.length * r(T, t0, t0 + dur)));
  const cross = (k) => (k > 0 ? `<circle r="40" fill="${RED}"/><path d="M-15,-15 L15,15 M15,-15 L-15,15" stroke="#2A0000" stroke-width="9" stroke-linecap="round"/>` : '');
  const ERR11 = ['Traceback (most recent call last):', '  File "program.py", line 2, in <module>', '    print("Weight:", weight)', '                     ^^^^^^', "NameError: name 'weight' is not defined"];
  const MOD = ['Traceback (most recent call last):', '  File "program.py", line 1, in <module>', '    import numpyy', "ModuleNotFoundError: No module named 'numpyy'"];
  // a small red message card
  const errCard = (text) => { const wd = Math.max(300, text.length * 28 * CW + 60); return `<rect x="${f(-wd / 2 + 8)}" y="-58" width="${f(wd)}" height="128" rx="20" fill="#05041A" opacity="0.35"/><rect x="${f(-wd / 2)}" y="-70" width="${f(wd)}" height="128" rx="20" fill="#1E0F2E" stroke="${RED}" stroke-width="4"/>${txt(0, -24, '!', 34, RED, 800)}${txt(0, 26, E.esc(text), 28, '#FFD9D9', 700, MONO)}`; };

  // ---------- e1-01 .. e1-02: the name error from lesson 1.1; small problems ----------
  shots.push({ id: 'intro', from: 'e1-01', draw(lt, c) {
    const T = c.t, s0 = A('e1-01', 0), aw = W('e1-01', 0, 'a word'), b2 = A('e1-02', 0), sm = W('e1-02', 1, 'small'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyE', 0.02, 0.05) + ground(T, 'gE');
    const o1 = 1 - seg(T, b2 - 0.2, b2 + 0.3);
    if (o1 > 0) {
      const rows = ERR11.map((s, j) => ({ s, col: j === 4 ? RED : '#E0E4FF', k: seg(T, s0 + 0.3 + j * 0.15, s0 + 0.6 + j * 0.15), rng: j === 4 ? [{ a: 0, b: 9, col: RED, k: seg(T, aw - 0.3, aw) }] : [] }));
      w += `<g opacity="${o1.toFixed(3)}">${put(960, 470, 0.95 * Math.min(1, pop(T, s0 - 0.2, 1.0)), outPanelE(T, rows, 5, 1))}`;
      w += shown(T, 960, 780, aw, end + 1, chip("NameError = a word Python doesn't know", C.lilac, '#2B2470', 34, 'Lexend'));
      w += tagPill(960, 110, pop(T, s0 + 0.1, 0.9), 'Lesson 1.1, Episode 6: When Python gets stuck', '#2B2470', '#E0E4FF', 30) + `</g>`;
    }
    if (T > b2 - 0.2) {
      ['NameError', 'ModuleNotFoundError', 'not recognized'].forEach((s, i) => {
        const k = pop(T, b2 + 0.2 + i * 0.35, 0.9);
        if (k > 0) w += put([470, 960, 1450][i], 470, Math.min(1.08, k), errCard(s), [-4, 0, 4][i] * Math.min(1, k));
      });
      w += tagPill(960, 110, pop(T, b2 + 0.1, 0.9), 'Setup messages', RED, '#2A0000', 32);
      w += tagPill(960, 720, pop(T, sm, 0.9), 'Small problems, easy fixes', C.mint, '#0B4A3A', 36);
    }
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-03 .. e1-09: python --version typed at >>> ----------
  shots.push({ id: 'repl', from: 'e1-03', draw(lt, c) {
    const T = c.t, b3 = A('e1-03', 0), op = W('e1-03', 1, 'open Python'), pr = W('e1-03', 1, 'prompt'), ar = W('e1-03', 1, 'three arrows');
    const ty = W('e1-04', 0, 'python, space'), b5 = A('e1-05', 0), nd = W('e1-05', 0, 'not defined');
    const b6 = A('e1-06', 0), tc = W('e1-06', 1, 'terminal command'), cp = W('e1-06', 2, 'Command Prompt'), ni = W('e1-06', 2, 'not inside');
    const b7 = A('e1-07', 0), nk = W('e1-07', 0, 'does not know'), se = A('e1-07', 1);
    const b8 = A('e1-08', 0), ex = W('e1-08', 1, 'exit'), en = W('e1-08', 1, 'press Enter');
    const b9 = A('e1-09', 0), va = W('e1-09', 0, 'version appears'), e1 = W('e1-09', 0, 'Episode 1'), end = c.shot.end;
    const cam = camStill(T, b3, end);
    let w = sky(T, 'skyR', 0.05, 0.02) + ground(T, 'gR');
    const WT = 960, HT = 640;
    const cmd = 'python --version';
    const pyIn = T < en + 0.2; // still inside Python before exit() runs
    const rows = [
      { s: 'C:\\> python', k: seg(T, op - 0.3, op + 0.4) },
      { s: `${PYV} (...) on win32`, col: '#9A98C8', k: seg(T, op + 0.5, op + 0.8) },
      { s: '>>> ' + typed(T, cmd, ty, 1.6), k: T > pr - 0.1 ? 1 : 0, cur: T < b5 + 0.1, box: [4, 10, seg(T, nk - 0.4, nk) * (1 - seg(T, b8 - 0.3, b8)), C.amber] },
      ...[MOD[0], '  File "<python-input-0>", line 1, in <module>', '    python --version', '    ^^^^^^', "NameError: name 'python' is not defined"].map((s, j) => ({
        s, col: j === 4 ? RED : '#E0E4FF', k: seg(T, b5 + 0.2 + j * 0.14, b5 + 0.45 + j * 0.14),
        box: j === 4 ? [0, 39, seg(T, nd - 0.2, nd + 0.2), RED] : null })),
      { s: '>>> ' + typed(T, 'exit()', ex - 0.1, 0.5), k: T > b5 + 1.0 ? 1 : 0, cur: T > b5 + 1.0 && pyIn },
      { s: 'C:\\> ' + typed(T, cmd, b9 + 0.3, 1.2), k: T > en + 0.2 ? 1 : 0, cur: T > en + 0.2 && T < b9 + 1.6 },
      { s: PYV, col: C.mint, k: seg(T, va - 0.3, va), box: [0, PYV.length, seg(T, va, va + 0.3), C.mint] },
    ];
    w += put(640, 560, Math.min(1, pop(T, b3 - 0.2, 1.0)), term(T, WT, HT, 'Command Prompt', rows));
    // right-hand notes
    w += shown(T, 1480, 380, ar, b5, chip('>>>  =  inside Python', C.lilac, '#2B2470', 34, MONO));
    w += shown(T, 1480, 380, nd + 0.3, b6, chip('NameError', RED, '#2A0000', 40, MONO));
    // 06: the two places
    const o6 = 1 - seg(T, b7 - 0.3, b7);
    if (T > b6 - 0.1 && o6 > 0) {
      w += `<g opacity="${o6.toFixed(3)}">`;
      [['Terminal: Command Prompt', 'C:\\>', C.mint, 330, cp], ['Inside Python', '>>>', C.lilac, 640, ni]].forEach(([a, b, col, y, t0], j) => {
        const k = pop(T, b6 + 0.1 + j * 0.3, 0.9);
        if (k <= 0) return;
        let g = `<rect x="-300" y="-90" width="600" height="180" rx="24" fill="#14113F" stroke="${col}" stroke-width="4"/>${txt(-260, -30, a, 32, col, 700, 'Lexend', 'start')}${txt(-260, 50, E.esc(b), 54, '#FFFFFF', 700, MONO, 'start')}`;
        const mk = pop(T, t0 + 0.2, 0.8);
        if (mk > 0) g += put(j === 0 ? 255 : 220, j === 0 ? -40 : 10, 0.8 * Math.min(1.1, mk), j === 0 ? bigTick(1) : cross(1));
        w += put(1480, y, Math.min(1.08, k), g);
      });
      // the command chip slides from between the cards into the terminal card
      const ck = pop(T, tc, 0.9);
      if (ck > 0) { const m = E.ease.io(r(T, cp - 0.2, cp + 0.4)); w += put(E.lerp(1480, 1570, m), E.lerp(485, 372, m), Math.min(1.08, ck) * E.lerp(1, 0.7, m), chip(cmd, C.amber, '#2A1A00', 34, MONO)); }
      w += `</g>`;
    }
    // 07: python is just a name
    w += shown(T, 1480, 400, nk - 0.2, b8, chip("python: a name Python doesn't know", C.lilac, '#2B2470', 28, 'Lexend'));
    w += shown(T, 1480, 500, se, b8, chip('Same error as lesson 1.1', '#2B2470', '#E0E4FF', 30, 'Lexend'));
    // 08 .. 09: exit() and the terminal
    w += shown(T, 1480, 400, ex, end + 1, chip('exit()  leaves Python', C.amber, '#2A1A00', 36, MONO));
    w += shown(T, 1480, 500, en + 0.1, end + 1, chip('C:\\>  =  the terminal again', C.mint, '#0B4A3A', 30, MONO));
    if (pop(T, va, 0.8) > 0) w += put(1480, 640, Math.min(1.1, pop(T, va, 0.8)), bigTick(1));
    w += tagPill(960, 110, pop(T, b3 + 0.1, 0.9) * (1 - seg(T, b6 - 0.3, b6)), 'A common slip', '#2B2470', '#E0E4FF', 32);
    w += tagPill(960, 110, pop(T, b6 + 0.1, 0.9) * (1 - seg(T, b8 - 0.3, b8)), 'A terminal command, typed inside Python', RED, '#2A0000', 30);
    w += tagPill(960, 110, pop(T, b8 + 0.1, 0.9) * (1 - seg(T, e1 - 0.3, e1)), 'The fix: exit(), then the terminal', C.amber, '#2A1A00', 32);
    w += tagPill(960, 110, pop(T, e1, 0.9), 'Episode 1: the version check', C.mint, '#0B4A3A', 32);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-10 .. e1-13: import numpyy ----------
  shots.push({ id: 'module', from: 'e1-10', draw(lt, c) {
    const T = c.t, b10 = A('e1-10', 0), ey = W('e1-10', 1, 'extra y'), b11 = A('e1-11', 0), cf = W('e1-11', 1, 'could not find');
    const b12 = A('e1-12', 0), oy = W('e1-12', 1, 'one y'), b13 = A('e1-13', 0), pp = W('e1-13', 1, 'pip'), end = c.shot.end;
    const cam = camStill(T, b10, end);
    let w = sky(T, 'skyM', 0.06, 0) + ground(T, 'gM');
    const fixed = T > oy;
    let g = codePanel(T, { lines: [fixed ? 'import numpy' : 'import numpyy'], typed: Math.floor(r(T, b10 + 0.2, b10 + 1.2) * 13), title: 'program.py', press: env(T, b11 - 0.1, b11 + 0.3, 0.08, 0.15),
      hi: [{ line: 0, a: 12, b: 13, col: C.amber, k: seg(T, ey - 0.2, ey + 0.2) * (fixed ? 0 : 1) }] });
    // the extra y lifts off and fades
    if (T > oy - 0.4 && T < oy + 1.2) { const m = r(T, oy - 0.4, oy + 0.6); g += `<g opacity="${(1 - m).toFixed(3)}">${txt(colX(12) + FS * CW / 2 + 120 * m, lineY(1, 0) - 160 * m, 'y', FS + 4, C.amber, 800, MONO)}</g>`; }
    const dimOut = 1 - 0.6 * seg(T, oy, oy + 0.4);
    const rows = MOD.map((s, j) => ({ s, op: dimOut, col: j === 3 ? RED : '#E0E4FF', k: seg(T, b11 + 0.3 + j * 0.15, b11 + 0.6 + j * 0.15), rng: j === 3 ? [{ a: 0, b: 19, col: RED, k: seg(T, b11 + 1.2, b11 + 1.6) }] : [] }));
    if (T > b11 - 0.1) g += `<g transform="translate(0 ${f(odY(1, 4))})" opacity="${seg(T, b11 - 0.1, b11 + 0.2).toFixed(3)}">${outPanelE(T, rows, 4, 1)}</g>`;
    w += put(700, 420, 0.86 * Math.min(1, pop(T, b10 - 0.2, 1.0)), g);
    w += shown(T, 1530, 300, cf - 0.3, end + 1, chip('Module = a library', '#2B2470', '#E0E4FF', 30, 'Lexend'));
    [[oy, 'Check the spelling', C.mint, '#0B4A3A', 420, 1], [pp - 1.2, 'Not installed yet?', C.amber, '#2A1A00', 540, 0], [pp, 'pip: later in the course', C.amber, '#2A1A00', 630, 0]].forEach(([t0, s, bg, ink, y, tk]) => {
      const k = pop(T, t0, 0.9);
      if (k > 0) w += put(1530, y, Math.min(1.1, k), (tk ? `<g transform="translate(${-s.length * 9.5 - 50} 0) scale(0.45)">${bigTick(1)}</g>` : '') + chip(s, bg, ink, 32, 'Lexend'));
    });
    w += tagPill(960, 110, pop(T, b10 + 0.1, 0.9) * (1 - seg(T, b11 - 0.3, b11)), 'Bringing in a library: import', '#2B2470', '#E0E4FF', 32);
    w += tagPill(960, 110, pop(T, b11 + 0.1, 0.9) * (1 - seg(T, b12 - 0.3, b12)), 'ModuleNotFoundError: library not found', RED, '#2A0000', 30);
    w += tagPill(960, 110, pop(T, b12 + 0.1, 0.9) * (1 - seg(T, b13 - 0.3, b13)), 'First: check the spelling', C.mint, '#0B4A3A', 32);
    w += tagPill(960, 110, pop(T, b13 + 0.1, 0.9), 'Spelled right? Then install it', C.amber, '#2A1A00', 32);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-14: an order at Campus Pharmacy ----------
  shots.push({ id: 'pharmacy', from: 'e1-14', draw(lt, c) {
    const T = c.t, b14 = A('e1-14', 0), no = W('e1-14', 1, 'name on the order'), sh = W('e1-14', 1, 'check the shelf'), end = c.shot.end;
    const cam = camStill(T, b14, end);
    let w = sky(T, 'skyP', 0.08, 0) + ground(T, 'gP');
    // the order slip
    const sk = pop(T, b14 - 0.1, 1.0);
    if (sk > 0) {
      let g = `<rect x="-232" y="-272" width="464" height="544" rx="16" fill="#05041A" opacity="0.3" transform="translate(8 12)"/><rect x="-232" y="-272" width="464" height="544" rx="16" fill="#F7F3E8"/>
        <rect x="-232" y="-272" width="464" height="70" rx="16" fill="${C.mint}"/>${txt(0, -226, 'CAMPUS PHARMACY', 26, '#0B4A3A', 800)}${txt(-190, -150, 'ORDER', 30, '#2B2470', 800, 'Gabarito', 'start')}`;
      const items = ['Paracetamool 500 mg', 'Cetirizine 10 mg', 'ORS sachets'];
      items.forEach((s, i) => { g += txt(-190, -70 + i * 70, E.esc(s), 26, '#1A1A22', 600, MONO, 'start'); });
      const nk = seg(T, no - 0.2, no + 0.3), x0 = -190 + 10 * 26 * CW;
      if (nk > 0) g += `<rect x="${f(x0 - 4)}" y="-100" width="${f(26 * CW + 8)}" height="40" rx="8" fill="${C.amber}" opacity="${(0.5 * nk).toFixed(3)}"/><path d="M${f(x0 - 6)},-58 L${f(x0 + 26 * CW + 6)},-92" stroke="${RED}" stroke-width="5" stroke-linecap="round" opacity="${nk.toFixed(3)}"/>`;
      g += put(0, 200, 1, `<path d="M-120,0 q30,-14 60,0 t60,0 t60,0 t60,0" fill="none" stroke="#4F46E5" stroke-width="5" stroke-linecap="round"/>`);
      w += put(560, 520, Math.min(1, sk), g);
    }
    // the shelf with one gap
    const hk = pop(T, b14 + 0.3, 1.0);
    if (hk > 0) {
      let g = `<rect x="-330" y="-250" width="660" height="500" rx="14" fill="#8A5A3C"/><rect x="-306" y="-226" width="612" height="452" rx="8" fill="#3B2A4E"/>`;
      [-60, 200].forEach((y) => { g += `<rect x="-306" y="${y}" width="612" height="18" fill="#8A5A3C"/>`; });
      const boxes = [[C.cyan, C.pink, null, C.orange, C.mint], [C.amber, C.lilac, C.cyan, C.pink, C.mint]];
      boxes.forEach((row, ri) => row.forEach((col, i) => {
        const x = -250 + i * 125, y = ri === 0 ? -60 : 200;
        if (col) g += `<rect x="${x - 46}" y="${y - 130}" width="92" height="130" rx="8" fill="${col}"/><rect x="${x - 30}" y="${y - 96}" width="60" height="26" rx="4" fill="#FFFFFF" opacity="0.7"/>`;
        else g += `<rect x="${x - 46}" y="${y - 130}" width="92" height="130" rx="8" fill="none" stroke="#C9C7FF" stroke-width="4" stroke-dasharray="12 10"/>${txt(x, y - 52, '?', 54, '#C9C7FF', 800)}`;
      }));
      const gk = seg(T, sh - 0.2, sh + 0.3);
      if (gk > 0) g += `<circle cx="-0" cy="-125" r="${f(80 + 6 * Math.sin(T * 6))}" fill="none" stroke="${C.amber}" stroke-width="6" opacity="${gk.toFixed(3)}"/>`;
      w += put(1320, 520, Math.min(1, hk), g);
    }
    w += shown(T, 560, 880, no, end + 1, chip('Check the name = spelling', C.mint, '#0B4A3A', 30, 'Lexend'));
    w += shown(T, 1320, 880, sh, end + 1, chip('Check the shelf = installed?', C.amber, '#2A1A00', 30, 'Lexend'));
    w += tagPill(960, 110, pop(T, b14 + 0.1, 0.9), 'Campus Pharmacy: an item is missing', '#2B2470', '#E0E4FF', 32);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-15 .. e1-16: two quick reminder cards ----------
  shots.push({ id: 'cards', from: 'e1-15', draw(lt, c) {
    const T = c.t, b15 = A('e1-15', 0), nr = W('e1-15', 1, 'not recognized'), bt = W('e1-15', 2, 'box ticked');
    const b16 = A('e1-16', 0), dt = W('e1-16', 0, 'dot txt'), af = W('e1-16', 1, 'All files'), end = c.shot.end;
    const cam = camStill(T, b15, end);
    let w = sky(T, 'skyC', 0.04, 0) + ground(T, 'gC');
    const k1 = pop(T, b15 + 0.1, 1.0);
    if (k1 > 0) {
      let g = win(780, 500, 'Episode 1: PATH', '#14113F', '#2B2470', '#C9C7FF');
      NOTREC.forEach((s, i) => { g += `<text x="-360" y="${-120 + i * 34}" font-family="${MONO}" font-weight="600" font-size="19" fill="${RED}" opacity="${seg(T, nr - 0.2 + i * 0.2, nr + 0.1 + i * 0.2).toFixed(3)}">${E.esc(s)}</text>`; });
      const ik = seg(T, A('e1-15', 2) - 0.2, A('e1-15', 2) + 0.3);
      if (ik > 0) g += `<g opacity="${ik.toFixed(3)}"><rect x="-350" y="-30" width="700" height="230" rx="18" fill="#F4F2FF"/>${txt(-320, 20, 'Install Python', 28, '#2B2470', 800, 'Lexend', 'start')}${checkRow(-320, 110, 'Add python.exe to PATH', seg(T, bt - 0.2, bt + 0.3), seg(T, bt - 0.1, bt + 0.4), 32)}</g>`;
      w += `<g opacity="${(1 - 0.45 * seg(T, b16, b16 + 0.4)).toFixed(3)}">${put(510, 500, Math.min(1, k1), g)}</g>`;
    }
    const k2 = pop(T, b16 + 0.1, 1.0);
    if (k2 > 0) {
      let g = win(780, 500, 'Save As', '#F4F2FF', '#DAD6FF', '#2B2470');
      const sk = seg(T, dt - 0.2, dt + 0.3), ak = seg(T, af - 0.2, af + 0.2);
      g += txt(-340, -90, 'File name:', 28, '#2B2470', 700, 'Lexend', 'start') + `<rect x="-130" y="-124" width="460" height="52" rx="10" fill="#FFFFFF" stroke="#B9B6E8" stroke-width="3"/>`;
      g += txt(-110, -88, 'program.py', 28, '#1A1A22', 600, MONO, 'start');
      const tx = -110 + 10 * 28 * CW;
      g += `<text x="${f(tx)}" y="-88" font-family="${MONO}" font-weight="600" font-size="28" fill="${E.mix('#1A1A22', RED, sk)}" opacity="${(1 - ak).toFixed(3)}">.txt</text>`;
      if (sk > 0) g += `<path d="M${f(tx - 4)},-98 L${f(tx + 4 * 28 * CW + 4)},-98" stroke="${RED}" stroke-width="5" opacity="${(sk * (1 - ak)).toFixed(3)}"/>`;
      g += txt(-340, 20, 'Save as type:', 28, '#2B2470', 700, 'Lexend', 'start');
      if (ak > 0) g += `<rect x="-120" y="-24" width="470" height="70" rx="14" fill="${C.amber}" opacity="${(0.5 * ak).toFixed(3)}"/>`;
      g += `<rect x="-110" y="-14" width="450" height="52" rx="10" fill="#FFFFFF" stroke="#B9B6E8" stroke-width="3"/>${txt(-90, 22, ak > 0.5 ? 'All files (*.*)' : 'Text Documents (*.txt)', 26, '#1A1A22', 600, 'Lexend', 'start')}`;
      if (ak > 0) g += put(0, 150, Math.min(1.1, pop(T, af + 0.3, 0.8)), chip('program.py', C.mint, '#0B4A3A', 36, MONO));
      w += put(1410, 500, Math.min(1, k2), g);
    }
    w += tagPill(960, 110, pop(T, b15 + 0.1, 0.9) * (1 - seg(T, b16 - 0.3, b16)), 'Quick reminder from Episode 1', '#2B2470', '#E0E4FF', 32);
    w += tagPill(960, 110, pop(T, b16 + 0.1, 0.9), 'And from Episode 2: keep it .py', '#2B2470', '#E0E4FF', 32);
    w += shown(T, 510, 860, bt, end + 1, chip('Tick the PATH box', C.mint, '#0B4A3A', 32, 'Lexend'));
    w += shown(T, 1410, 860, af + 0.2, end + 1, chip('Save as: All files', C.mint, '#0B4A3A', 32, 'Lexend'));
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- e1-17 .. e1-18: the exam note, then the hook to the first task ----------
  shots.push({ id: 'end', from: 'e1-17', draw(lt, c) {
    const T = c.t, b17 = A('e1-17', 0), b18 = A('e1-18', 0), end = c.shot.end;
    const cam = camStill(T, b17, end);
    let w = sky(T, 'skyX', 0.05, 0) + ground(T, 'gX');
    const o = 1 - seg(T, b18 - 0.3, b18 + 0.2);
    if (o > 0) {
      const L = ['Read the last line first.', `NameError at ${mono('>>>')}: ${mono('exit()')}, then the terminal.`, 'ModuleNotFoundError: check spelling, or install.'];
      const ks = [b17 + 0.3, A('e1-17', 1), A('e1-17', 1) + 0.8].map((t0) => pop(T, t0, 0.9));
      w += `<g opacity="${o.toFixed(3)}">${put(960, 520, Math.min(1, pop(T, b17 - 0.2, 1.0)), sticky(L, ks, 560))}</g>`;
    }
    if (T > b18 - 0.3) {
      let g = codePanel(T, { lines: [''], title: 'my_task.py', bar: 0, barK: seg(T, b18, b18 + 0.4) });
      if (Math.floor(T * 2.2) % 2 === 0) g += `<rect x="${f(TX)}" y="${f(lineY(1, 0) - 32)}" width="20" height="40" fill="${C.amber}"/>`;
      w += put(960, 470, 0.9 * Math.min(1, pop(T, b18 - 0.2, 1.0)), g);
      w += tagPill(960, 760, pop(T, b18 + 0.6, 0.9), 'Next: your first task in an IDE', '#2B2470', '#E0E4FF', 34);
    }
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-2/e1'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(W('e1-01', 0, 'a word'), 'low', 0.3);
      [0, 1, 2].forEach((i) => add(A('e1-02', 0) + 0.2 + i * 0.35, 'paper', 0.3, 0.3));
      add(W('e1-02', 1, 'small'), 'chime', 0.3);
      add(W('e1-03', 1, 'open Python'), 'key', 0.3, 0.5);
      add(W('e1-04', 0, 'python, space'), 'key', 0.35, 1.6);
      add(A('e1-05', 0) + 0.2, 'low', 0.45);
      add(W('e1-06', 2, 'Command Prompt'), 'whoosh', 0.25, 0.5);
      add(W('e1-06', 2, 'not inside'), 'tap', 0.35);
      add(W('e1-08', 1, 'exit'), 'key', 0.35, 0.5);
      add(W('e1-08', 1, 'press Enter'), 'tap', 0.4);
      add(A('e1-09', 0) + 0.3, 'key', 0.35, 1.2);
      add(W('e1-09', 0, 'version appears'), 'chime', 0.4);
      add(A('e1-10', 0) + 0.2, 'key', 0.3, 1.0);
      add(A('e1-11', 0), 'tap', 0.45);
      add(A('e1-11', 0) + 0.4, 'low', 0.4);
      add(W('e1-12', 1, 'one y'), 'whoosh', 0.3, 0.6);
      add(W('e1-12', 1, 'one y') + 0.4, 'tick', 0.4);
      add(W('e1-13', 1, 'pip'), 'pop', 0.35);
      add(A('e1-14', 0), 'paper', 0.4, 0.5);
      add(W('e1-14', 1, 'name on the order'), 'chalk', 0.3, 0.4);
      add(W('e1-14', 1, 'check the shelf'), 'bell', 0.3);
      add(A('e1-15', 0), 'pop', 0.4);
      add(W('e1-15', 2, 'box ticked'), 'tick', 0.45);
      add(A('e1-16', 0), 'pop', 0.4);
      add(W('e1-16', 1, 'All files'), 'chime', 0.35);
      add(A('e1-17', 0), 'paper', 0.4, 0.5);
      add(A('e1-18', 0), 'chime', 0.4);
      return o;
    },
  };
})();
