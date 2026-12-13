// Chapter 1.2, Episode 6 "Watch the setup check run": narrator-led, same look as Episodes 1 to 5 (the art kit below is copied from 1-2/c5.js).
// setup_check.py runs with the amber bar: the comment is skipped, each print fills the output panel in order; the same code
// gives the same output in Jupyter, PyCharm, VS Code and Champ Lab. A known weight on a new balance.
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

  // ---------- shared pieces for Episode 6 ----------
  const W1 = ['# Setup check', 'print("Python is installed!")', 'print("Test sum:", 250 + 250)', 'print("All set for BP101T")'];
  const W1OUT = ['Python is installed!', 'Test sum: 500', 'All set for BP101T'];
  // a small tool window: kind 0 Jupyter, 1 PyCharm, 2 VS Code, 3 Champ Lab; runK pulses its Run button; outK fills the output
  function toolWin(kind, runK, outK) {
    const w = 400, h = 380, light = kind === 0;
    const names = ['Jupyter', 'PyCharm', 'VS Code', 'Champ Lab'], cols = [C.orange, C.mint, C.cyan, C.amber];
    let s = win(w, h, names[kind], light ? '#FFFFFF' : '#0E0C2E', light ? '#F6E7D7' : '#2B2470', light ? '#5A3B00' : '#E0E4FF');
    s += `<rect x="${-w / 2}" y="${-h / 2 + 56}" width="${w}" height="6" fill="${cols[kind]}"/>`;
    W1.forEach((ln, i) => {
      const y = -h / 2 + 108 + i * 30, x0 = -w / 2 + (kind === 0 ? 72 : 24);
      if (kind === 0 && i === 0) s += txt(-w / 2 + 64, y, 'In [1]:', 14, '#2F55B8', 600, MONO, 'end');
      s += `<text x="${x0}" y="${y}" font-family="${MONO}" font-weight="600" font-size="15" xml:space="preserve" opacity="${light ? 1 : 1}">${light ? `<tspan fill="#1A1A22">${E.esc(ln)}</tspan>` : spans(ln)}</text>`;
    });
    // each tool's own Run button
    const pk = 1 + 0.18 * runK;
    const bx = w / 2 - 60, by = -h / 2 + 30;
    if (kind === 0) s += put(bx - 10, by + 0, pk, `<rect x="-44" y="-16" width="88" height="32" rx="6" fill="#F1F1F4" stroke="#C9C9D4" stroke-width="2"/><path d="M-30,-8 L-30,8 L-17,0Z" fill="#1A1A22"/>${txt(8, 7, 'Run', 18, '#1A1A22', 700, 'Lexend')}`);
    if (kind === 1) s += put(bx + 20, by, pk, `<path d="M-12,-16 L-12,16 L16,0Z" fill="${C.mint}"/>`);
    if (kind === 2) s += put(bx + 20, by, pk, `<path d="M-12,-16 L-12,16 L16,0Z" fill="none" stroke="${C.cyan}" stroke-width="4" stroke-linejoin="round"/>`);
    if (kind === 3) s += put(bx, by, pk, `<rect x="-40" y="-17" width="80" height="34" rx="17" fill="${C.mint}"/>${txt(0, 7, 'Run', 18, '#0B4A3A', 800)}`);
    if (runK > 0) s += put(kind === 0 ? bx - 10 : kind === 3 ? bx : bx + 20, by, 1, `<circle r="${f(30 + 20 * runK)}" fill="none" stroke="${cols[kind]}" stroke-width="3" opacity="${(0.8 * (1 - runK)).toFixed(3)}"/>`);
    // output
    const oy = -h / 2 + 238;
    s += `<rect x="${-w / 2 + 16}" y="${oy}" width="${w - 32}" height="${h / 2 - oy - 16}" rx="10" fill="${light ? '#F5F5F8' : '#14113F'}" stroke="${light ? '#D8D8E2' : C.mint}" stroke-width="2"/>`;
    W1OUT.forEach((t, j) => { const k = E.clamp(outK * 3 - j); if (k > 0) s += `<text x="${-w / 2 + 32}" y="${oy + 36 + j * 34}" font-family="${MONO}" font-weight="600" font-size="19" fill="${light ? '#1A1A22' : '#FFFFFF'}" opacity="${k.toFixed(3)}">${E.esc(t)}</text>`; });
    return s;
  }
  // a pharmacy weighing balance with a digital display; wk = weight placed (0..1), rd = reading shown (0..1)
  function balance(wk, rd) {
    let s = `<ellipse cx="0" cy="160" rx="300" ry="26" fill="#05041A" opacity="0.35"/>
      <rect x="-280" y="40" width="560" height="120" rx="26" fill="#E0E4FF"/><rect x="-250" y="70" width="300" height="64" rx="10" fill="#14113F"/>
      <rect x="90" y="78" width="56" height="48" rx="12" fill="${C.mint}"/><rect x="170" y="78" width="56" height="48" rx="12" fill="#C9C7FF"/>
      <rect x="-30" y="0" width="60" height="44" fill="#B8B6D8"/><rect x="-220" y="-14" width="440" height="22" rx="11" fill="#C9C7FF"/>`;
    s += txt(-100, 116, rd > 0.5 ? '100.00 g' : '0.00 g', 42, rd > 0.5 ? C.mint : '#7F7CB0', 700, MONO);
    if (wk > 0) {
      const y = E.lerp(-360, -70, E.ease.io(E.clamp(wk)));
      s += `<g transform="translate(0 ${f(y)})"><rect x="-70" y="-56" width="140" height="112" rx="12" fill="#8B87A8"/><rect x="-36" y="-82" width="72" height="30" rx="8" fill="#8B87A8"/><rect x="-20" y="-96" width="40" height="18" rx="6" fill="#6E6A90"/>${txt(0, 14, '100 g', 34, '#14113F', 800, 'Lexend')}</g>`;
    }
    return s;
  }

  // ---------- w1-01 .. w1-11: setup_check.py runs with the amber bar ----------
  shots.push({ id: 'run', from: 'w1-01', draw(lt, c) {
    const T = c.t, s0 = A('w1-01', 0), wr = A('w1-01', 1);
    const b2 = A('w1-02', 0), pi = W('w1-02', 0, 'installing Python'), id = W('w1-02', 0, 'an IDE'), ce = W('w1-02', 0, 'check');
    const b3 = A('w1-03', 0), sc = W('w1-03', 1, 'setup check'), fl = W('w1-03', 1, 'four lines');
    const b4 = A('w1-04', 0), ab = W('w1-04', 1, 'amber bar');
    const hs = W('w1-05', 0, 'hash'), cm = W('w1-05', 1, 'comment'), sk = W('w1-05', 1, 'skips');
    const b6 = A('w1-06', 0), oc = W('w1-06', 0, 'own colour');
    const b7 = A('w1-07', 0), pin = W('w1-07', 1, 'Python is installed'), pw = W('w1-07', 1, 'Python is working');
    const b8 = A('w1-08', 0), th = W('w1-08', 1, 'two hundred');
    const fh = W('w1-09', 0, 'five hundred'), cw = W('w1-09', 0, 'calculations');
    const b10 = A('w1-10', 0), as = W('w1-10', 1, 'all set');
    const b11 = A('w1-11', 0), so = W('w1-11', 1, 'same order'), tb = W('w1-11', 1, 'top to bottom'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyW', 0.04, 0.05) + ground(T, 'gW');
    // 01: Episode 4's debugger, stepping
    const o1 = 1 - seg(T, b2 - 0.7, b2 - 0.1);
    if (o1 > 0) {
      const slot = stepSlot(T, [s0 + 0.3, s0 + 1.8, s0 + 3.3]);
      let g = codePanel(T, { lines: C4, title: 'program.py', bar: slot, barK: seg(T, s0, s0 + 0.3) });
      w += `<g opacity="${o1.toFixed(3)}">${put(960, 470, 0.9 * Math.min(1, pop(T, s0 - 0.3, 1.0)), g)}`;
      w += tagPill(960, 110, pop(T, s0 + 0.1, 0.9), 'Episode 4: the debugger, step by step', '#2B2470', '#E0E4FF', 30);
      w += tagPill(960, 1000, pop(T, wr, 0.9), 'Now: watch a real program run', C.amber, '#2A1A00', 32);
      w += `</g>`;
    }
    // 02: why a setup check
    const o2 = 1 - seg(T, b3 - 0.3, b3 + 0.1);
    if (T > b2 - 0.3 && o2 > 0) {
      w += `<g opacity="${o2.toFixed(3)}">`;
      [[pi, 'Python installed', C.mint, '#0B4A3A', 340], [id, 'IDE open', C.mint, '#0B4A3A', 470], [ce, 'Does it all work?', C.amber, '#2A1A00', 640]].forEach(([t0, s, bg, ink, y], j) => {
        const k = pop(T, t0, 0.9);
        if (k > 0) w += put(960, y, Math.min(1.1, k), (j < 2 ? `<g transform="translate(${-s.length * 12 - 70} 0) scale(0.55)">${bigTick(1)}</g>` : '') + chip(s, bg, ink, j < 2 ? 40 : 48, 'Lexend'));
      });
      w += `</g>`;
    }
    // 03..11: the setup check
    if (T > b3 - 0.3) {
      const slot = stepSlot(T, [ab, sk, b8, b10]);
      const barK = seg(T, ab - 0.2, ab + 0.2) * (1 - seg(T, b11 - 0.2, b11 + 0.3));
      const typed = Math.floor(r(T, sc - 0.2, sc + 2.4) * 120);
      const press = env(T, b4 + 0.1, b4 + 0.5, 0.08, 0.15);
      const box = [{ line: 0, a: 0, b: 13, k: pop(T, oc - 0.2, 0.9) * (1 - seg(T, b7 - 0.3, b7)), col: C.lilac }];
      const hi = [{ line: 0, a: 0, b: 1, col: C.lilac, k: seg(T, hs, hs + 0.3) * (1 - seg(T, b6 - 0.3, b6)) }, { line: 2, a: 19, b: 28, col: C.pink, k: seg(T, th - 0.1, th + 0.3) * (1 - seg(T, b10 - 0.3, b10)) }];
      const tags = [{ line: 0, text: 'comment: a note for us', k: pop(T, cm, 0.9) * (1 - seg(T, b7 - 0.3, b7)) }];
      let g = codePanel(T, { lines: W1, typed, title: 'setup_check.py', press, bar: barK > 0 ? slot : null, barK, box, hi, tags });
      const rows = [
        { s: W1OUT[0], col: '#FFFFFF', k: seg(T, pin - 0.2, pin + 0.4) },
        { s: W1OUT[1], col: '#FFFFFF', k: seg(T, fh - 0.3, fh + 0.2), rng: [{ a: 10, b: 13, col: C.pink, k: seg(T, fh, fh + 0.3) * (1 - seg(T, b10 - 0.3, b10)) }] },
        { s: W1OUT[2], col: '#FFFFFF', k: seg(T, as - 0.2, as + 0.4) },
      ];
      if (T > b4) g += `<g transform="translate(0 ${f(odY(4, 3))})" opacity="${seg(T, b4, b4 + 0.3).toFixed(3)}">${outPanelE(T, rows, 3)}</g>`;
      // 11: arrows from each print line to its output line
      [1, 2, 3].forEach((ln, j) => {
        const k = r(T, so - 0.2 + j * 0.35, so + 0.4 + j * 0.35);
        if (k <= 0) return;
        const y1 = lineY(4, ln) - 12, y2 = odY(4, 3) + outRowY(3, j) - 12, x = TW / 2 + 12, bx = TW / 2 + 70 + j * 45;
        const col = [C.cyan, C.pink, C.mint][j];
        g += `<path d="M${x},${f(y1)} C${bx},${f(y1)} ${bx},${f(y2)} ${x},${f(y2)}" fill="none" stroke="${col}" stroke-width="5" stroke-linecap="round" stroke-dasharray="${f(800 * k)} 900"/>`;
        if (k > 0.95) g += `<path d="M${x + 16},${f(y2 - 10)} L${x},${f(y2)} L${x + 16},${f(y2 + 10)}" fill="none" stroke="${col}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`;
      });
      w += put(640, 440, 0.88 * Math.min(1, pop(T, b3 - 0.2, 1.0)), g);
      // right-hand notes
      w += shown(T, 1520, 300, fl, b4, chip('4 lines', '#2B2470', '#E0E4FF', 34, 'Lexend'));
      w += shown(T, 1520, 360, sk, b6, chip('Python skips comments', C.lilac, '#2B2470', 30, 'Lexend'));
      w += shown(T, 1520, 360, oc, b7, chip('Comments: their own colour', C.lilac, '#2B2470', 30, 'Lexend'));
      [[pw, 'Python works', 380], [cw, 'Sums work', 480], [as + 0.3, 'Ready for the course', 580]].forEach(([t0, s, y]) => {
        const k = pop(T, t0, 0.9) * (1 - seg(T, b11 - 0.3, b11));
        if (k > 0) w += put(1520, y, Math.min(1.1, k), `<g transform="translate(${-s.length * 9 - 50} 0) scale(0.45)">${bigTick(1)}</g>` + chip(s, C.mint, '#0B4A3A', 32, 'Lexend'));
      });
      w += shown(T, 1540, 480, tb, end + 1, `${chip('Same order: top to bottom', C.amber, '#2A1A00', 32, 'Lexend')}`);
      w += tagPill(960, 110, pop(T, b3 + 0.1, 0.9) * (1 - seg(T, b4 - 0.3, b4)), 'setup_check.py: a tiny test program', C.amber, '#2A1A00', 32);
      w += tagPill(960, 110, pop(T, b4 + 0.1, 0.9) * (1 - seg(T, b11 - 0.3, b11)), 'The amber bar: the line Python runs now', C.amber, '#2A1A00', 30);
      w += tagPill(960, 110, pop(T, b11 + 0.1, 0.9), 'Output order = code order', C.mint, '#0B4A3A', 32);
    }
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- w1-12 .. w1-13: the same code in four tools ----------
  shots.push({ id: 'tools', from: 'w1-12', draw(lt, c) {
    const T = c.t, b12 = A('w1-12', 0), b13 = A('w1-13', 0), bt = W('w1-13', 0, 'buttons'), es = W('w1-13', 1, 'exactly the same'), end = c.shot.end;
    const names = ['Jupyter', 'PyCharm', 'VS Code', 'Champ Lab'];
    const ts = names.map((n) => W('w1-12', 0, n === 'Jupyter' ? 'Jupyter' : n));
    const cam = camStill(T, b12, end);
    let w = sky(T, 'skyT6', 0.05, 0) + ground(T, 'gT6');
    [270, 723, 1177, 1630].forEach((x, i) => {
      const k = pop(T, ts[i] - 0.2, 1.0);
      if (k <= 0) return;
      const runK = env(T, bt + i * 0.25, bt + i * 0.25 + 0.6, 0.15, 0.45);
      w += put(x, 490, 1.05 * Math.min(1, k), toolWin(i, runK, r(T, ts[i] + 0.3, ts[i] + 1.3)));
    });
    [496, 950, 1404].forEach((x, i) => { const k = pop(T, es + i * 0.15, 0.8); if (k > 0) w += put(x, 620, Math.min(1.1, k), txt(0, 24, '=', 80, C.amber, 800)); });
    w += tagPill(960, 110, pop(T, b12 + 0.1, 0.9) * (1 - seg(T, b13 - 0.3, b13)), 'The same code in four tools', '#2B2470', '#E0E4FF', 32);
    w += tagPill(960, 110, pop(T, bt, 0.9) * (1 - seg(T, es - 0.3, es)), 'Only the buttons look different', C.amber, '#2A1A00', 32);
    w += tagPill(960, 110, pop(T, es, 0.9), 'The output is exactly the same', C.mint, '#0B4A3A', 32);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- w1-14: a known weight on a new balance ----------
  shots.push({ id: 'balance', from: 'w1-14', draw(lt, c) {
    const T = c.t, b14 = A('w1-14', 0), kw = W('w1-14', 0, 'known weight'), rr = W('w1-14', 1, 'reading'), tr = W('w1-14', 1, 'trust'), end = c.shot.end;
    const cam = camStill(T, b14, end);
    let w = sky(T, 'skyB', 0.07, 0) + ground(T, 'gB');
    w += put(960, 540, 1.1 * Math.min(1, pop(T, b14 - 0.2, 1.0)), balance(r(T, kw - 0.3, kw + 0.6), seg(T, kw + 0.5, kw + 0.7)));
    if (pop(T, rr + 0.3, 0.8) > 0) w += put(1430, 420, 0.9 * Math.min(1.1, pop(T, rr + 0.3, 0.8)), bigTick(1));
    w += tagPill(960, 110, pop(T, b14 + 0.1, 0.9), 'A new balance: check it with a known weight', '#2B2470', '#E0E4FF', 32);
    w += tagPill(960, 960, pop(T, tr, 0.9), 'Right reading: trust it for real work', C.mint, '#0B4A3A', 32);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- w1-15: what if Python gets stuck? ----------
  shots.push({ id: 'end', from: 'w1-15', draw(lt, c) {
    const T = c.t, b15 = A('w1-15', 0), gs = W('w1-15', 0, 'stuck'), nx = A('w1-15', 1), end = c.shot.end;
    const cam = camStill(T, b15, end);
    let w = sky(T, 'skyX', 0.05, 0) + ground(T, 'gX');
    const red = env(T, gs - 0.1, gs + 1.4, 0.2, 0.6);
    let g = codePanel(T, { lines: W1, title: 'setup_check.py' });
    g += `<g transform="translate(0 ${f(odY(4, 3))})">${outPanelE(T, W1OUT.map((s) => ({ s, col: E.mix('#FFFFFF', RED, red), k: 1 })), 3, red)}</g>`;
    w += put(960, 430, 0.8 * Math.min(1, pop(T, b15 - 0.3, 1.0)), g);
    w += tagPill(960, 110, pop(T, b15 + 0.1, 0.9), 'What if Python gets stuck?', RED, '#2A0000', 34);
    w += tagPill(960, 1000, pop(T, nx, 0.9), 'Next: when Python gets stuck', '#2B2470', '#E0E4FF', 30);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-2/w1'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      [1.1, 2.6, 4.1].forEach((t) => add(t, 'tick', 0.3));
      add(W('w1-02', 0, 'installing Python'), 'pop', 0.35); add(W('w1-02', 0, 'an IDE'), 'pop', 0.35); add(W('w1-02', 0, 'check'), 'pop', 0.4);
      add(A('w1-03', 0), 'pop', 0.4);
      add(W('w1-03', 1, 'setup check'), 'key', 0.35, 2.2);
      add(A('w1-04', 0) + 0.1, 'tap', 0.55);
      add(W('w1-04', 1, 'amber bar'), 'chime', 0.3);
      add(W('w1-05', 1, 'skips'), 'whoosh', 0.25, 0.4);
      add(W('w1-06', 0, 'own colour'), 'pop', 0.35);
      add(W('w1-07', 1, 'Python is installed'), 'tick', 0.4);
      add(W('w1-07', 1, 'Python is working'), 'chime', 0.25);
      add(A('w1-08', 0), 'tick', 0.3);
      add(W('w1-09', 0, 'five hundred'), 'tick', 0.4);
      add(W('w1-09', 0, 'calculations'), 'chime', 0.25);
      add(A('w1-10', 0), 'tick', 0.3);
      add(W('w1-10', 1, 'all set'), 'tick', 0.4);
      add(W('w1-11', 1, 'same order'), 'whoosh', 0.25, 1.0);
      ['Jupyter', 'PyCharm', 'VS Code', 'Champ Lab'].forEach((n) => add(W('w1-12', 0, n), 'pop', 0.35));
      add(W('w1-13', 0, 'buttons'), 'tap', 0.4);
      add(W('w1-13', 1, 'exactly the same'), 'chime', 0.35);
      add(W('w1-14', 0, 'known weight') + 0.4, 'tap', 0.5);
      add(W('w1-14', 1, 'reading'), 'bell', 0.35);
      add(W('w1-15', 0, 'stuck'), 'low', 0.4);
      add(A('w1-15', 1), 'chime', 0.4);
      return o;
    },
  };
})();
