// The shared art kit of the Line by Line films (chapter 2.1 onward): sky, planet, computer, code and output panels, pills,
// captions, exam note, strips, toolboxes, terminal. Films before 2.1 carry their own copy. A film starts with
//   const K = E.kit, { shots, scene } = K.film();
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
  const KEYWORD = /^(if|elif|else|for|in|while|break|continue|def|return|and|or|not|True|False|import|as|from|with)$/;
  function spans(s) {
    if (s.startsWith('#')) return `<tspan fill="#8B87F5" font-style="italic">${E.esc(s)}</tspan>`;
    return s.split(/("[^"]*"|(?<![\w.])-?\d+(?:\.\d+)?\b|\b(?:print|input|float|int|str|range|len|round|if|elif|else|for|in|while|break|continue|def|return|and|or|not|True|False|import|as|from|with)\b)/).filter(Boolean).map((p) => {
      const col = p[0] === '"' ? C.orange : /^-?[\d.]+$/.test(p) ? C.pink : /^(print|input|float|int|str|range|len|round)$/.test(p) ? C.cyan : KEYWORD.test(p) ? '#B79CFF' : '#E0E4FF';
      return `<tspan fill="${col}">${E.esc(p)}</tspan>`;
    }).join('');
  }

  // the code panel: a dark tile with line numbers, a file name, a Run button and the amber reading bar
  const TW = 900, FS = 42, LH = 72; // the longest line here is 31 characters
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
  const OS = 40, OX = -TW / 2 + 36;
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

  function sticky(lines, ks, hw = 380) {
    let s = `<rect x="${-hw}" y="-150" width="${2 * hw}" height="300" rx="10" fill="#05041A" opacity="0.3" transform="translate(8 12)"/><rect x="${-hw}" y="-150" width="${2 * hw}" height="300" rx="10" fill="${C.amber}"/>${txt(-hw + 40, -96, 'EXAM NOTE', 28, '#5A3B00', 800, 'Gabarito', 'start')}`;
    lines.forEach((t, i) => { if (ks[i] > 0) s += `<text x="${f(-hw + 40 + (1 - ks[i]) * 20)}" y="${-30 + i * 64}" font-family="Lexend" font-weight="700" font-size="36" fill="#2A1A00" opacity="${E.clamp(ks[i]).toFixed(3)}" xml:space="preserve">${t}</text>`; });
    return s;
  }
  const mono = (s, col = '#2A1A00') => `<tspan font-family="${MONO}" fill="${col}">${E.esc(s)}</tspan>`;
  const cross = (k) => (k > 0 ? `<circle r="40" fill="${RED}"/><path d="M-15,-15 L15,15 M15,-15 L-15,15" stroke="#2A0000" stroke-width="9" stroke-linecap="round"/>` : '');
  const cursorAt = (T, x, y, h = 40) => (Math.floor(T * 2.2) % 2 === 0 ? `<rect x="${f(x)}" y="${f(y - h + 8)}" width="20" height="${h}" fill="${C.amber}"/>` : '');

  // ---------- shared pieces for chapter 1.3: the labelled box (a variable) ----------
  const BOX_W = 330, BOX_H = 210;
  // a valued chip that sits inside a box: dark tile with the value in its colour
  const valChip = (s, col, size = 46) => { const wd = s.length * size * CW + 40; return `<rect x="${f(-wd / 2)}" y="-36" width="${f(wd)}" height="72" rx="16" fill="#14113F" stroke="${col}" stroke-width="4"/>${txt(0, 16, E.esc(s), size, col, 800, MONO)}`; };
  // o: name, labelK (0..1 of the name shown), vals [{ s, col, k, dy }], glow (amber ring), lidOpen (0..1, lifts the inside view)
  function varBox(o = {}) {
    const name = o.name || '', lw0 = Math.max(name.length * 36 * CW + 44, 150), w = Math.max(BOX_W, lw0 + 50), h = BOX_H; // long names get a wider box
    let s = `<ellipse cx="0" cy="${h / 2 + 18}" rx="${w / 2 + 20}" ry="22" fill="#05041A" opacity="0.35"/>`;
    s += `<path d="M${-w / 2 + 26},${-h / 2 - 46} L${w / 2 - 26},${-h / 2 - 46} L${w / 2},${-h / 2} L${-w / 2},${-h / 2} Z" fill="#7A4E26"/>`;
    s += `<path d="M${-w / 2 + 26},${-h / 2 - 46} L${w / 2 - 26},${-h / 2 - 46}" stroke="#B9824B" stroke-width="6" stroke-linecap="round"/>`;
    (o.vals || []).forEach((v) => { if (v.k > 0) s += `<g opacity="${E.clamp(v.k).toFixed(3)}">${put(0, -h / 2 - 34 + (v.dy || 0), Math.min(1.1, 0.6 + 0.4 * v.k), valChip(v.s, v.col || C.pink))}</g>`; });
    s += `<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="18" fill="#D99A5B" stroke="#A8723A" stroke-width="5"/>`;
    s += `<path d="M${-w / 2 + 10},${-h / 2 + 34} L${w / 2 - 10},${-h / 2 + 34}" stroke="#C4864A" stroke-width="4"/>`;
    const lw = Math.max(name.length * 36 * CW + 44, 150);
    s += `<rect x="${f(-lw / 2)}" y="-22" width="${f(lw)}" height="76" rx="12" fill="#FFFDF6" stroke="#E8D9B8" stroke-width="3"/>`;
    const nn = Math.ceil(name.length * E.clamp(o.labelK ?? 1));
    if (nn > 0) s += txt(0, 30, E.esc(name.slice(0, nn)), 36, '#2B2470', 800, MONO);
    if (o.glow > 0) s += `<rect x="${-w / 2 - 14}" y="${-h / 2 - 60}" width="${w + 28}" height="${h + 74}" rx="26" fill="none" stroke="${o.glowCol || C.amber}" stroke-width="6" opacity="${E.clamp(o.glow).toFixed(3)}"/>`;
    return s;
  }
  // the pharmacy shelf with three labelled boxes; o: lab (label glow), hold (middle value lifts), gone (middle box hidden)
  const SHELF = [['Paracetamol', '500 mg', C.pink], ['Amoxicillin', '250 mg', C.orange], ['Cetirizine', '10 mg', C.cyan]];
  function shelf(T, o = {}) {
    let s = `<rect x="-760" y="150" width="1520" height="34" rx="10" fill="#463BC4"/><rect x="-760" y="146" width="1520" height="10" rx="5" fill="#9C93FF"/>`;
    s += `<rect x="-720" y="184" width="26" height="180" fill="#2B2470"/><rect x="694" y="184" width="26" height="180" fill="#2B2470"/>`;
    s += put(0, -260, 1, chip('CAMPUS PHARMACY', C.mint, '#0B4A3A', 40, 'Gabarito'));
    SHELF.forEach(([nm, v, col], i) => {
      if (i === 1 && o.gone) return;
      const lift = i === 1 ? (o.hold || 0) : 0;
      s += put((i - 1) * 470, 150 - BOX_H / 2 * 0.95, 0.95, varBox({ name: nm, vals: [{ s: v, col, k: 1, dy: -40 * lift }], glow: o.lab ? 0.8 * o.lab : 0, glowCol: C.lilac }));
    });
    return s;
  }
  // a chip flying along an arc from (x0,y0) to (x1,y1) as k goes 0..1
  function fly(x0, y0, x1, y1, k, svg, arc = 120) {
    if (k <= 0 || k >= 1) return '';
    const e = 0.5 - 0.5 * Math.cos(Math.PI * k), x = x0 + (x1 - x0) * e, y = y0 + (y1 - y0) * e - arc * Math.sin(Math.PI * e);
    return put(x, y, 1, svg);
  }
  // a dotted beam from (x0,y0) toward (x1,y1), drawn by k, with a travelling dot
  function beam(x0, y0, x1, y1, k, col = C.amber) {
    if (k <= 0) return '';
    const kk = E.clamp(k), x = x0 + (x1 - x0) * kk, y = y0 + (y1 - y0) * kk;
    return `<path d="M${f(x0)},${f(y0)} L${f(x)},${f(y)}" stroke="${col}" stroke-width="6" stroke-dasharray="4 14" stroke-linecap="round"/>${E.glow(x, y, 40, col, 0.6)}<circle cx="${f(x)}" cy="${f(y)}" r="12" fill="${col}"/>`;
  }
  // a chalk slate with 'x = y'
  function slate(k = 1) {
    let s = `<rect x="-202" y="-126" width="420" height="260" rx="20" fill="#05041A" opacity="0.35"/><rect x="-210" y="-140" width="420" height="260" rx="20" fill="#1F3B34" stroke="#8B6A3E" stroke-width="10"/>`;
    s += txt(-170, -90, 'In maths', 28, '#BFD8CF', 700, 'Lexend', 'start');
    s += txt(0, 10, 'x = y', 84, '#F2F2EA', 700, 'Gabarito');
    s += txt(0, 80, 'both sides the same', 28, '#BFD8CF', 600, 'Lexend');
    return `<g opacity="${E.clamp(k).toFixed(3)}">${s}</g>`;
  }
  // panel helpers: where a code character sits on screen for a panel put at (px, py) with scale ps
  const codePt = (px, py, ps, n, line, col) => [px + ps * colX(col), py + ps * (lineY(n, line) - 13)];


  // ---------- shared pieces for Episode 2 ----------
  // Python's real error text in a red panel; lines typed by ks[i]; width fits the longest line
  const EF2 = 26, ELH2 = 42;
  const errW = (lines) => Math.max(700, Math.max(...lines.map((l) => l.length)) * EF2 * CW + 72);
  function errBox(lines, ks, o = {}) {
    const n = lines.length, H = 70 + n * ELH2, w = errW(lines), x0 = -w / 2 + 36;
    let s = `<rect x="${-w / 2 + 8}" y="${f(-H / 2 + 12)}" width="${f(w)}" height="${f(H)}" rx="22" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${f(-H / 2)}" width="${f(w)}" height="${f(H)}" rx="22" fill="#2A1020" stroke="${RED}" stroke-width="4"/>`;
    s += txt(-w / 2 + 30, -H / 2 + 32, 'OUTPUT', 20, RED, 800, 'Gabarito', 'start');
    lines.forEach((ln, i) => {
      const k = ks[i] || 0; if (k <= 0) return;
      const y = -H / 2 + 80 + i * ELH2, nn = Math.ceil(ln.length * E.clamp(k));
      const em = i >= (o.errFrom ?? n - 1);
      if (em && o.hl > 0) s += `<rect x="${f(x0 - 6)}" y="${f(y - 28)}" width="${f(ln.trimEnd().length * EF2 * CW * E.clamp(o.hl) + 12)}" height="38" rx="8" fill="${RED}" opacity="0.28"/>`;
      s += `<text x="${f(x0)}" y="${f(y)}" font-family="${MONO}" font-weight="${em ? 700 : 600}" font-size="${EF2}" style="font-variant-ligatures:none" fill="${em ? '#FFD9D9' : '#E8C9D4'}" xml:space="preserve">${E.esc(ln.slice(0, nn))}</text>`;
    });
    return s;
  }

  // the four types: name, what it holds, colour, the box it fills
  const TYPES = [
    ['int', 'whole numbers', C.pink, 'tablets', '30'],
    ['float', 'decimal point', C.orange, 'weight_kg', '52.5'],
    ['str', 'text in quotes', C.cyan, 'drug', '"Amoxicillin"'],
    ['bool', 'True or False', C.mint, 'in_stock', 'True'],
  ];
  // a type tag that hangs under a box
  const typeTag = (i, size = 34) => { const [t, , col] = TYPES[i], wd = t.length * size * CW + 44; return `<rect x="${f(-wd / 2)}" y="${f(-size * 0.8)}" width="${f(wd)}" height="${f(size * 1.5)}" rx="${f(size * 0.75)}" fill="${col}"/>${txt(0, size * 0.32, t, size, '#14113F', 800, MONO)}`; };
  const qTag = `<circle r="30" fill="#2B2470" stroke="${C.lilac}" stroke-width="4"/>${txt(0, 13, '?', 38, C.lilac, 800)}`;

  // ---------- shared pieces for chapter 1.7: strips, toolboxes, the shelf, the terminal, the store and the van ----------
  const pillBox = (w, h = 96, col = '#4A44A8') => `<rect x="${-w / 2 + 5}" y="${-h / 2 + 8}" width="${w}" height="${h}" rx="28" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="28" fill="#14113F" stroke="${col}" stroke-width="4"/>`;
  const LEX = (s, size = 44, col = '#E0E4FF') => txt(0, size * 0.34, s, size, col, 800, 'Lexend');
  const cap = (T, x, y, tin, tout, s, col = '#E0E4FF', size = 48) => shown(T, x, y, tin, tout, pillBox(s.length * size * 0.6 + 90, size * 2, col === '#FFFFFF' ? '#4A44A8' : E.mix(col, '#14113F', 0.5)) + LEX(s, size, col));
  const cut = (s, k) => s.slice(0, Math.ceil(s.length * E.clamp(k)));
  const press = (T, t0) => env(T, t0 - 0.15, t0 + 0.15, 0.1, 0.12);
  const rajPill = `<circle cy="-46" r="40" fill="none" stroke="${C.amber}" stroke-width="6"/><circle cy="-56" r="14" fill="${C.amber}"/><path d="M-24,-22 Q0,-48 24,-22" fill="${C.amber}"/><rect x="-190" y="8" width="380" height="60" rx="30" fill="${C.amber}"/>${txt(0, 49, 'Raj, Campus Pharmacy', 34, '#3A2600', 800)}`;
  const PXL = 480, PXR = 1410, PS = 0.9, PY = 250;
  // a strip of ten: n tablets filled
  const strip = (n) => `<rect x="-92" y="-208" width="200" height="440" rx="24" fill="#05041A" opacity="0.35"/><rect x="-100" y="-220" width="200" height="440" rx="24" fill="#C9D3E6" stroke="#8D97B5" stroke-width="4"/><path d="M-80,-200 V200" stroke="#FFFFFF" stroke-width="8" opacity="0.5" stroke-linecap="round"/>${Array.from({ length: 10 }, (_, i) => { const x = i % 2 ? 44 : -44, y = -168 + Math.floor(i / 2) * 84; return i < n ? `<circle cx="${x}" cy="${y}" r="32" fill="#FFFFFF" stroke="#FF6FB5" stroke-width="5"/><path d="M${x - 20},${y} H${x + 20}" stroke="#FFB9DA" stroke-width="5" stroke-linecap="round"/>` : `<circle cx="${x}" cy="${y}" r="30" fill="#AEB9D2" stroke="#8D97B5" stroke-width="4" stroke-dasharray="8 8"/>`; }).join('')}`;
  // a toolbox stands for a library; open lifts the lid and shows its tools
  function toolbox(label, col, open = 0, tools = []) {
    const dk = E.mix(col, '#000000', 0.3), hi = E.mix(col, '#FFFFFF', 0.25), o = E.clamp(open);
    let t = '';
    if (o > 0) tools.forEach((s, i) => { const n = tools.length, x = (i - (n - 1) / 2) * 124; t += `<g transform="translate(${f(x)} ${f(-60 - 96 * o)}) scale(${o.toFixed(3)})">${chip(s, '#FFFFFF', '#14113F', 36)}</g>`; });
    const w = Math.max(280, label.length * 44 * CW + 70);
    return `<ellipse cx="0" cy="112" rx="${w / 2 + 14}" ry="16" fill="#05041A" opacity="0.35"/>${o > 0 ? `<g><rect x="${-w / 2 + 6}" y="${f(-46 - 62 * o)}" width="${w - 12}" height="${f(30 + 62 * o)}" rx="14" fill="${hi}"/><rect x="${-w / 2 + 24}" y="${f(-46 - 46 * o)}" width="${w - 48}" height="${f(30 + 30 * o)}" rx="10" fill="${dk}" opacity="0.55"/></g>` : `<path d="M-52,-72 V-92 Q-52,-112 -32,-112 H32 Q52,-112 52,-92 V-72" fill="none" stroke="${dk}" stroke-width="16"/><rect x="${-w / 2}" y="-80" width="${w}" height="40" rx="14" fill="${hi}"/>`}${t}<rect x="${-w / 2}" y="-46" width="${w}" height="154" rx="18" fill="${col}"/><rect x="${-w / 2}" y="-46" width="${w}" height="26" rx="12" fill="${dk}" opacity="0.5"/><rect x="${-w / 2 + 22}" y="-4" width="${w - 44}" height="80" rx="14" fill="#FFFDF6"/>${txt(0, 52, label, 44, '#14113F', 800, MONO)}`;
  }
  const gap = (label, k, w = 300) => `<rect x="${-w / 2}" y="-80" width="${w}" height="188" rx="20" fill="${C.amber}" opacity="${(0.1 + 0.16 * k).toFixed(3)}"/><rect x="${-w / 2}" y="-80" width="${w}" height="188" rx="20" fill="none" stroke="${C.amber}" stroke-width="6" stroke-dasharray="18 14"/>${txt(0, 0, '?', 74, C.amber, 800)}${txt(0, 76, label, 44, C.amber, 800, MONO)}`;
  const plank = (w) => `<rect x="${-w / 2 + 8}" y="14" width="${w}" height="34" rx="10" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="0" width="${w}" height="34" rx="10" fill="#A9713C"/><rect x="${-w / 2}" y="0" width="${w}" height="10" rx="5" fill="#C98F55"/>`;
  // the shelf on the right: math and random above, statistics and an empty place (or numpy) below
  function shelfR(T, x, y, s, o) {
    let g = put(0, -40, 1, plank(800)) + put(0, 240, 1, plank(800));
    g += put(-200, -150, 1, toolbox('math', C.mint)) + put(200, -150, 1, toolbox('random', C.pink)) + put(-200, 130, 1, toolbox('datetime', '#8B80FF'));
    if ((o.in || 0) < 1) g += put(200, 130, 1, gap('numpy', o.blink || 0));
    if ((o.in || 0) > 0) { const k = E.clamp(o.in), e = k * k; g += `<g opacity="${Math.min(1, k * 3).toFixed(3)}">${put(200, 130 - 300 * (1 - e), 1, toolbox('numpy', C.cyan))}</g>`; }
    return put(x, y, s, g);
  }
  // the terminal: square corners, black, grey text, a > prompt, so it never looks like the code panel
  function term(T, w, h, lines, cur) {
    let g = `<rect x="${-w / 2 + 8}" y="${-h / 2 + 12}" width="${w}" height="${h}" rx="10" fill="#05041A" opacity="0.4"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="10" fill="#050505" stroke="#C9C9D2" stroke-width="5"/><path d="M${-w / 2 + 3},${-h / 2 + 62} V${-h / 2 + 10} Q${-w / 2 + 3},${-h / 2 + 3} ${-w / 2 + 10},${-h / 2 + 3} H${w / 2 - 10} Q${w / 2 - 3},${-h / 2 + 3} ${w / 2 - 3},${-h / 2 + 10} V${-h / 2 + 62} Z" fill="#D5D7E0"/>${txt(-w / 2 + 30, -h / 2 + 44, 'Terminal', 36, '#14113F', 800, 'Lexend', 'start')}<g stroke="#14113F" stroke-width="5" stroke-linecap="round"><path d="M${w / 2 - 130},${-h / 2 + 34} h24"/><path d="M${w / 2 - 52},${-h / 2 + 22} l22,22 m0,-22 l-22,22"/></g>`;
    lines.forEach((l, i) => { if (l.s) g += txt(-w / 2 + 34, -h / 2 + 126 + i * 62, E.esc(l.s), l.size || 44, l.col || '#F1F1F1', 700, MONO, 'start').replace('<text', '<text xml:space="preserve"'); });
    if (cur) g += cursorAt(T, -w / 2 + 34 + cur.col * 44 * CW, -h / 2 + 126 + cur.row * 62, 42);
    return g;
  }
  const store = `<ellipse cx="0" cy="214" rx="330" ry="22" fill="#05041A" opacity="0.4"/><rect x="-290" y="-110" width="580" height="320" rx="16" fill="#6E62F5"/><path d="M-320,-110 L-280,-200 H280 L320,-110 Z" fill="${C.amber}"/>${Array.from({ length: 5 }, (_, i) => `<path d="M${-256 + i * 128 - 32},-110 L${-224 + i * 112 - 28},-200 h56 L${-256 + i * 128 + 32},-110 Z" fill="#FFFFFF" opacity="0.85"/>`).join('')}<rect x="-190" y="-292" width="380" height="104" rx="22" fill="#14113F" stroke="${C.amber}" stroke-width="6"/>${txt(0, -218, 'PyPI', 74, C.amber, 800, 'Lexend')}<rect x="-258" y="-76" width="340" height="206" rx="12" fill="#BFE9FF"/><rect x="112" y="-76" width="140" height="286" rx="12" fill="#3A32A0"/><circle cx="136" cy="76" r="9" fill="${C.amber}"/>`;
  const van = (T, load) => `<ellipse cx="10" cy="92" rx="190" ry="14" fill="#05041A" opacity="0.4"/><rect x="-170" y="-86" width="230" height="150" rx="16" fill="${C.mint}"/><path d="M60,-40 H118 L160,14 V64 H60 Z" fill="${E.mix(C.mint, '#000000', 0.18)}"/><path d="M76,-24 H112 L140,14 H76 Z" fill="#BFE9FF"/>${txt(-55, 14, 'pip', 78, '#0B4A3A', 800, 'Lexend')}${[-104, 104].map((x) => `<g transform="translate(${x} 70)"><circle r="32" fill="#14113F"/><circle r="14" fill="#C9D3E6"/><path d="M-12,0 H12 M0,-12 V12" stroke="#14113F" stroke-width="4" transform="rotate(${f(T * 260)})"/></g>`).join('')}`;
  // code panel with its output panel below; o.ps scale, o.px centre, o.no0 rows
  function desk(T, tin, o, no, py = PY) {
    const n = o.lines.length, ps = o.ps || PS, px = o.px || PXL, k = Math.min(1, pop(T, tin, 1.0)), oy = py + odY(n, no) * ps;
    return put(px, py, ps * k, codePanel(T, { title: 'pack.py', ...o })) + put(px, oy, ps * Math.min(1, pop(T, tin + 0.2, 1.0)), outPanelE(T, o.rows || [], no, o.red || 0) + (o.err > 0 ? txt(-TW / 2 + 36, outRowY(no, 0) - 2, E.esc(o.errText || "ModuleNotFoundError: No module named 'numpy'"), o.errSize || 31, '#FFB3B3', 700, MONO, 'start', E.clamp(o.err)) : ''));
  }
  const ease = (k) => 0.5 - 0.5 * Math.cos(Math.PI * E.clamp(k));
  // a ball that carries a value along timed points [[t, x, y]]
  function ball(T, text, pts, tin, col = C.amber, rad = 42) {
    const k = Math.min(1.1, pop(T, tin, 0.9)); if (k <= 0) return '';
    let [, x, y] = pts[0];
    for (let i = 1; i < pts.length; i++) { const e = ease(seg(T, pts[i - 1][0], pts[i][0])); if (T > pts[i - 1][0]) { x = pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * e; y = pts[i - 1][2] + (pts[i][2] - pts[i - 1][2]) * e; } }
    return E.glow(x, y, rad * 1.7, col, 0.35) + put(x, y, k, `<circle r="${rad}" fill="${col}" stroke="#14113F" stroke-width="5"/>${txt(0, rad * 0.38, E.esc(text), rad * 1.05, '#2A1A00', 800, MONO)}`);
  }
  const verdict = (T, t0, ok, x, y, s = 1.15) => put(x, y, s * Math.min(1.1, pop(T, t0, 0.9)), ok ? bigTick(1) : cross(1));
  // a question card (cyan) and a result tag that fills with its colour when lit
  const qCard = (s, col = C.cyan, w = 368) => `<rect x="${-w / 2 + 8}" y="-50" width="${w - 4}" height="116" rx="30" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="-58" width="${w}" height="116" rx="30" fill="#14113F" stroke="${col}" stroke-width="5"/>${txt(0, 18, E.esc(s), 50, col, 800, MONO)}`;
  const resTag = (s, col, lit = 0, w = 330, size = 46) => `<rect x="${-w / 2}" y="-50" width="${w}" height="100" rx="26" fill="${E.mix('#14113F', col, E.clamp(lit))}" stroke="${col}" stroke-width="5"/>${txt(0, size * 0.36, E.esc(s), size, lit > 0.5 ? '#14113F' : col, 800, 'Lexend')}`;
  // a dotted road from (x0,y0) to (x1,y1)
  const dots = (x0, y0, x1, y1, col = '#8B87F5', op = 0.7) => `<path d="M${f(x0)},${f(y0)} L${f(x1)},${f(y1)}" stroke="${col}" stroke-width="10" stroke-dasharray="4 20" stroke-linecap="round" opacity="${op}"/>`;
  const arrow = (x0, y0, x1, y1, col, k = 1) => { if (k <= 0) return ''; const a = Math.atan2(y1 - y0, x1 - x0), x = x0 + (x1 - x0) * E.clamp(k), y = y0 + (y1 - y0) * E.clamp(k), h = (d) => `${f(x - 24 * Math.cos(a + d))},${f(y - 24 * Math.sin(a + d))}`; return `<path d="M${f(x0)},${f(y0)} L${f(x)},${f(y)} M${h(0.6)} L${f(x)},${f(y)} L${h(-0.6)}" fill="none" stroke="${col}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>`; };

  // scissors pointing down, blades opening by a (degrees)
  const scissors = (a) => { const half = (d) => `<g transform="rotate(${f(d * a)})"><path d="M${-7 * d},-6 L${2 * d},92 L${9 * d},-6 Z" fill="#E8ECF8" stroke="#8D97B5" stroke-width="3" stroke-linejoin="round"/><path d="M${1 * d},-6 L${-14 * d},-44" stroke="#FF6FB5" stroke-width="13" stroke-linecap="round"/><circle cx="${-24 * d}" cy="-68" r="24" fill="none" stroke="#FF6FB5" stroke-width="12"/></g>`; return half(1) + half(-1) + '<circle r="6" fill="#5A6382"/>'; };
  // ---------- shared scenes, used by every film from chapter 2.1 ----------
  // the exam note: rows [[left, right, tin]]; x is where the right-hand text starts
  function examNote(T, title, rows, tin, o = {}) {
    const n = rows.length, H = 210 + n * 150, top = -H / 2, sz = o.size || 54;
    let g = `<rect x="-752" y="${top + 12}" width="1520" height="${H}" rx="14" fill="#05041A" opacity="0.3"/><rect x="-760" y="${top}" width="1520" height="${H}" rx="14" fill="${C.amber}"/>${txt(-700, top + 80, 'EXAM NOTE: ' + title, 44, '#5A3B00', 800, 'Gabarito', 'start')}`;
    rows.forEach(([ex, say, t0, fam], i) => {
      const k = seg(T, t0 - 0.1, t0 + 0.35), y = top + 220 + i * 150;
      if (k > 0) g += `<g opacity="${k.toFixed(3)}" transform="translate(${f((1 - k) * 30)} 0)"><rect x="-710" y="${y - 66}" width="1420" height="124" rx="18" fill="#FFFFFF" opacity="0.35"/>${txt(-670, y + 17, E.esc(ex), sz + 4, '#4F2FB8', 800, fam || 'Lexend', 'start')}${txt(o.x ?? 0, y + 17, E.esc(say), sz, '#2A1A00', 700, 'Lexend', 'start')}</g>`;
    });
    return put(960, 480, Math.min(1, pop(T, tin, 1.0)), g);
  }
  const yourTurn = (T, t0) => put(960, 120, 1.1 * Math.min(1.1, pop(T, t0, 0.9)), `<rect x="-190" y="-54" width="380" height="104" rx="52" fill="${C.mint}"/>${txt(0, 18, 'Your turn', 60, '#0B4A3A', 800)}`);
  // o.film: collects the shots of one film; scene(id, from, (T, end) => svg) adds sky, ground and camera
  function film() {
    const shots = [];
    const scene = (id, from, draw, o = {}) => shots.push({ id, from, draw(lt, c) {
      const T = c.t, end = c.shot.end;
      let w = sky(T, 'sky' + id, o.hue ?? 0.04, 0) + ground(T, 'g' + id) + draw(T, end);
      if (o.first) w += fadeIn(T, 0);
      if (o.last) w += fadeTo(T, end);
      return { world: E.layer(w, camStill(T, A(from, 0), end)) };
    } });
    return { shots, scene };
  }

  // A data table (Units 4 and 5). Top left corner at 0,0. cols: [{ n, w, col, k, hi, num }], rows: [{ l, v, y, k, hi, col, vc, vo }],
  // where y is the row's place (may be a fraction while it moves), k its opacity, hi its highlight, vc/vo colour/opacity per cell.
  function table(o) {
    const h = o.h || 84, lw = o.lw ?? 230, fs = o.fs || 46, n = o.n || o.rows.length, W0 = lw + o.cols.reduce((a, c) => a + c.w, 0), lk = o.lk ?? 1; let x = lw, w = '';
    w += `<rect x="6" y="9" width="${W0}" height="${h * (n + 1)}" rx="24" fill="#05041A" opacity="0.4"/><rect x="0" y="0" width="${W0}" height="${h * (n + 1)}" rx="24" fill="#14113F" stroke="${o.stroke || '#5B4FC4'}" stroke-width="5"/><path d="M0,${h} v-${h - 24} q0,-24 24,-24 h${W0 - 48} q24,0 24,24 v${h - 24}Z" fill="#2B2470"/>`;
    const X = []; for (const c of o.cols) { X.push(x); if (c.hi > 0) w += `<rect x="${x + 5}" y="5" width="${c.w - 10}" height="${h * (n + 1) - 10}" rx="18" fill="${c.col || C.amber}" opacity="${(0.28 * c.hi).toFixed(3)}"/>`; x += c.w; }
    if (o.idx) w += txt(26, h * 0.5 + fs * 0.34, o.idx, fs * 0.8, '#C9C5FF', 700, MONO, 'start', lk);
    o.cols.forEach((c, i) => { w += txt(X[i] + c.w - 26, h * 0.5 + fs * 0.34, c.n, fs, c.col || C.cyan, 800, MONO, 'end', c.k ?? 1); });
    o.rows.forEach((r, j) => { const y = h * (1 + (r.y ?? j)), k = r.k ?? 1; if (k <= 0) return;
      w += `<g opacity="${k.toFixed(3)}" transform="translate(${f(r.x || 0)} ${f(y)})">` + (r.hi > 0 ? `<rect x="6" y="5" width="${W0 - 12}" height="${h - 10}" rx="16" fill="${r.col || C.amber}" opacity="${(0.32 * r.hi).toFixed(3)}"/>` : '') + (r.solid ? `<rect x="4" y="3" width="${W0 - 8}" height="${h - 6}" rx="16" fill="#231E63" stroke="${r.col || C.amber}" stroke-width="4"/>` : '')
        + (r.l != null ? txt(26, h * 0.5 + fs * 0.34, r.l, fs * (o.lfs || 1), r.lc || '#FFFFFF', 700, o.lfont || 'Lexend', 'start', lk * (r.lk ?? 1)) : '')
        + r.v.map((v, i) => { const c = o.cols[i], g = o.cell && o.cell[0] === j && o.cell[1] === i ? o.cell[2] : 0; return (g > 0 ? `<rect x="${X[i] + 8}" y="7" width="${c.w - 16}" height="${h - 14}" rx="16" fill="${C.amber}" opacity="${g.toFixed(3)}"/>` : '') + (v == null || v === '' ? '' : txt(X[i] + c.w - 26, h * 0.5 + fs * 0.34, v, fs, g > 0.5 ? '#14113F' : (r.vc && r.vc[i]) || '#FFFFFF', 700, MONO, 'end', (c.k ?? 1) * ((r.vo && r.vo[i]) ?? 1))); }).join('') + '</g>'; });
    return w;
  }

  // A text file on paper. Top left corner at 0,0; hi: highlight per line, op: opacity per line.
  const paperSize = (lines, o = {}) => [o.w || 420, 74 + lines.length * (o.lh || 72)];
  function paper(name, lines, o = {}) {
    const [w, h] = paperSize(lines, o), lh = o.lh || 72, fs = o.fs || 46;
    return `<rect x="9" y="12" width="${w}" height="${h}" rx="10" fill="#05041A" opacity="0.4"/><path d="M0,0 H${w - 54} L${w},54 V${h} H0Z" fill="#FFFDF6"/><path d="M${w - 54},0 V54 H${w}Z" fill="#C9D3E6"/>${txt(26, 44, name, 30, '#8B87C9', 600, MONO, 'start')}`
      + lines.map((s, i) => { const g = (o.hi && o.hi[i]) || 0, y = 62 + i * lh; return (g > 0 ? `<rect x="12" y="${y}" width="${w - 24}" height="${lh - 8}" rx="12" fill="${(o.hc && o.hc[i]) || (i ? '#FFD77A' : '#FFA9D2')}" opacity="${(0.75 * g).toFixed(3)}"/>` : '') + `<g opacity="${((o.op && o.op[i]) ?? 1).toFixed(3)}"><text x="28" y="${y + lh * 0.66}" font-family="${MONO}" font-weight="700" font-size="${fs}" fill="${i ? '#2B2470' : '#B0106A'}" xml:space="preserve">${s.split(',').join('<tspan fill="#E8453C">,</tspan>')}</text></g>`; }).join('');
  }

  // A simple person, about 230 high. o: shirt, skin, hair, long (hair), glasses, mood ('sad')
  const person = (o = {}) => { const sh = o.shirt || '#4FB6E8', sk = o.skin || '#C98E64', ha = o.hair || '#2A1B16'; return `<ellipse cx="0" cy="128" rx="78" ry="12" fill="#05041A" opacity="0.35"/><path d="M-66,124 v-60 q0,-56 66,-56 q66,0 66,56 v60Z" fill="${sh}"/><path d="M-20,8 q20,22 40,0 v-22 h-40Z" fill="${sk}"/><circle cy="-52" r="50" fill="${sk}"/><path d="M-52,-54 q-4,-56 52,-56 q56,0 52,56 q-16,-34 -52,-32 q-36,-2 -52,32Z" fill="${ha}"/>${o.long ? `<path d="M-50,-60 q-20,70 -4,92 M50,-60 q20,70 4,92" stroke="${ha}" stroke-width="16" fill="none" stroke-linecap="round"/>` : ''}<circle cx="-17" cy="-48" r="5.5" fill="#2A1B16"/><circle cx="17" cy="-48" r="5.5" fill="#2A1B16"/>${o.glasses ? '<g fill="none" stroke="#2A1B16" stroke-width="4"><circle cx="-17" cy="-48" r="14"/><circle cx="17" cy="-48" r="14"/><path d="M-3,-48 h6"/></g>' : ''}<path d="${o.mood === 'sad' ? 'M-15,-18 q15,-14 30,0' : 'M-15,-26 q15,14 30,0'}" stroke="#2A1B16" stroke-width="5" fill="none" stroke-linecap="round"/>${o.coat ? '<path d="M-66,124 v-60 q0,-50 50,-56 l16,40 l16,-40 q50,6 50,56 v60Z" fill="#FFFFFF"/><path d="M0,48 v76" stroke="#C9D3E6" stroke-width="4"/>' : ''}`; };

  // A chart on white paper. chart({w, h, xr, yr, xt, yt, xl, yl, title, fs, m:[left, top, right, bottom], kx, ky, hx, hy, grid, xs})
  // gives { svg, X(v), Y(v), clip }: put marks after svg, in the same group. xt and yt: numbers, or [value, 'text'] pairs.
  const chart = (o) => { const fs = o.fs || 32, [ml, mt, mr, mb] = o.m || [104, o.title ? 76 : 34, 34, o.xl ? 104 : 66], x0 = ml, x1 = o.w - mr, y0 = o.h - mb, y1 = mt, X = (v) => x0 + ((v - o.xr[0]) / (o.xr[1] - o.xr[0])) * (x1 - x0), Y = (v) => y0 - ((v - o.yr[0]) / (o.yr[1] - o.yr[0])) * (y0 - y1), kx = o.kx ?? 1, ky = o.ky ?? 1, INK = '#2B2470';
    const tk = (a) => (Array.isArray(a) ? a : [a, String(a)]); let q = `<rect x="6" y="8" width="${o.w}" height="${o.h}" rx="22" fill="#05041A" opacity="0.35"/><rect width="${o.w}" height="${o.h}" rx="22" fill="#FFFFFF"/>`;
    if (o.hx) q += `<rect x="${x0 - 30}" y="${y0 + 4}" width="${x1 - x0 + 60}" height="${fs + 22}" rx="14" fill="${C.amber}" opacity="${(0.55 * o.hx).toFixed(3)}"/>`; if (o.hy) q += `<rect x="${x0 - fs * 0.62 * (o.yc || 3) - 22}" y="${y1 - 18}" width="${fs * 0.62 * (o.yc || 3) + 16}" height="${y0 - y1 + 36}" rx="14" fill="${C.amber}" opacity="${(0.55 * o.hy).toFixed(3)}"/>`;
    for (const a of o.yt || []) { const [v, s] = tk(a), y = Y(v); if (o.grid) q += `<path d="M${x0},${f(y)} H${x1}" stroke="#E4E1F5" stroke-width="3"/>`; q += `<g opacity="${ky.toFixed(3)}"><path d="M${x0 - 10},${f(y)} H${x0}" stroke="${INK}" stroke-width="4"/>${txt(x0 - 18, y + fs * 0.35, s, fs, INK, 600, 'Lexend', 'end')}</g>`; }
    for (const a of o.xt || []) { const [v, s] = tk(a), x = X(v); q += `<g opacity="${kx.toFixed(3)}"><path d="M${f(x)},${y0} V${y0 + 10}" stroke="${INK}" stroke-width="4"/>${txt(x, y0 + 16 + fs * 0.85, s, o.xs || fs, INK, 600, 'Lexend')}</g>`; }
    q += `<rect x="${x0}" y="${y1}" width="${x1 - x0}" height="${y0 - y1}" fill="none" stroke="${INK}" stroke-width="4"/>`;
    if (o.xl) q += txt((x0 + x1) / 2, o.h - 20, o.xl, fs + 2, '#4B3FB0', 700, 'Lexend', 'middle', o.kxl ?? kx); if (o.yl) q += `<g transform="translate(${fs + 8} ${(y0 + y1) / 2}) rotate(-90)">${txt(0, 0, o.yl, fs + 2, '#4B3FB0', 700, 'Lexend', 'middle', o.kyl ?? ky)}</g>`; if (o.title) q += txt((x0 + x1) / 2, mt - 24, o.title, fs + 8, INK, 800, 'Lexend', 'middle', o.kt ?? 1);
    return { svg: q, X, Y, x0, x1, y0, y1 }; };
  // A line through pts [[x, y], …] in pixels, drawn up to k (0..1)
  const poly = (pts, col, k = 1, sw = 8, dash = '') => { if (k <= 0 || pts.length < 2) return ''; const n = (pts.length - 1) * Math.min(1, k), i = Math.floor(n), r = pts.slice(0, i + 1); if (i < pts.length - 1) { const a = pts[i], b = pts[i + 1], t = n - i; r.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]); } return `<path d="M${r.map((p) => f(p[0]) + ',' + f(p[1])).join(' L')}" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round" ${dash ? `stroke-dasharray="${dash}"` : ''}/>`; };
  const BLUE = '#1F77B4', ORANGE = '#FF7F0E';

  E.kit = { chart, poly, BLUE, ORANGE, person, paper, paperSize, table, A, W, r, seg, env, f, C, PXR, PS, PY, FS, LH, OX, BOX_H, STEP_COL, STEPS, pop, put, txt, sky, ground, computer, MONO, darken, pill, newWord, ADV, bigWord, fadeTo, CW, FIRST, OUT4, RED, KEYWORD, spans, TW, panelH, lineY, TX, colX, codePanel, OS, OH, outRowY, outX, dot, stepSlot, hop, card, shown, newWordBlock, chip, odY, RC, outPanelE, typeRows, tagPill, fadeIn, camStill, bigTick, sticky, mono, cross, cursorAt, BOX_W, valChip, varBox, SHELF, shelf, fly, beam, slate, codePt, EF2, errW, errBox, TYPES, typeTag, qTag, pillBox, LEX, cap, cut, press, rajPill, PXL, strip, toolbox, gap, plank, shelfR, term, store, van, desk, examNote, yourTurn, film, ease, ball, verdict, qCard, resTag, dots, arrow, scissors };
})();
