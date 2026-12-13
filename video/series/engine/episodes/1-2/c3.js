// Chapter 1.2, Episode 3 "Three popular IDEs": narrator-led, same look as Episodes 1 and 2 (the art kit below is copied from 1-2/c2.js).
// The three question-mark cards from the end of Episode 2 flip one by one: Jupyter Notebook (cells, output and a graph
// right below each cell; Anaconda, Google Colab), PyCharm (JetBrains, larger projects) and VS Code (Microsoft, Python extension).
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


  // ---------- shared pieces for Episode 3 ----------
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
  // code colours on a white notebook page
  function spansLight(s) {
    return s.split(/("[^"]*"|\b\d+\b|\bprint\b)/).filter(Boolean).map((p) => {
      const col = p[0] === '"' ? '#B45309' : /^\d+$/.test(p) ? '#BE185D' : p === 'print' ? '#1D4ED8' : '#1A1A22';
      return `<tspan fill="${col}">${E.esc(p)}</tspan>`;
    }).join('');
  }
  const CELLS = ['print("Drug: Paracetamol")', 'print("Daily dose:", 500 * 3, "mg")'];
  const CELL_OUT = ['Drug: Paracetamol', 'Daily dose: 1500 mg'];
  const SALES = [42, 35, 51, 38, 60, 72, 30], DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  const NBW = 1160, NBH = 820;
  // the notebook page. o: typed (chars over both cells), sel (cell index, may be fractional), runs [k1,k2,k3] (label number),
  //   outs [k1,k2] (output typed), press, c3 (third cell 0..1), grow (bars 0..1), days, title, scroll (px up)
  function notebookPage(T, o) {
    const w = NBW, h = NBH;
    let s = win(w, h, 'week.ipynb - Jupyter Notebook', '#FFFFFF', '#F6E7D7', '#5A3B00');
    // toolbar with Run
    s += `<path d="M${-w / 2},${-h / 2 + 116} L${w / 2},${-h / 2 + 116}" stroke="#ECE6DE" stroke-width="2"/>`;
    s += ['File', 'Edit', 'Cell'].map((t, i) => txt(-w / 2 + 40 + i * 90, -h / 2 + 98, t, 24, '#6B5A48', 500, 'Lexend', 'start')).join('');
    const pr = o.press || 0;
    s += put(w / 2 - 100, -h / 2 + 88, 1 - 0.14 * pr, `<rect x="-62" y="-22" width="124" height="44" rx="10" fill="#F1F1F4" stroke="#C9C9D4" stroke-width="2"/><path d="M-34,-11 L-34,11 L-16,0Z" fill="#1A1A22"/>${txt(14, 9, 'Run', 26, '#1A1A22', 700, 'Lexend')}`);
    // cells, clipped to the page body
    const top = -h / 2 + 130, bx = -w / 2 + 180, bw = w / 2 - 36 - bx;
    let g = '';
    const lab = (y, k, n) => txt(bx - 20, y + 48, k > 0.5 ? `In [${n}]:` : 'In [ ]:', 26, '#2F55B8', 600, MONO, 'end');
    let y = 30 - (o.scroll || 0), left = o.typed ?? 1e9;
    const sel = o.sel ?? 0;
    CELLS.forEach((code, i) => {
      const nn = Math.max(0, Math.min(code.length, left)); left -= code.length + 1;
      const on = Math.max(0, 1 - Math.abs(sel - i));
      g += `<rect x="${bx}" y="${f(y)}" width="${f(bw)}" height="76" rx="8" fill="#F5F5F8" stroke="#D8D8E2" stroke-width="2"/>`;
      if (on > 0) g += `<rect x="${bx - 160}" y="${f(y - 8)}" width="10" height="92" rx="5" fill="${C.amber}" opacity="${on.toFixed(3)}"/><rect x="${bx - 4}" y="${f(y - 4)}" width="${f(bw + 8)}" height="84" rx="10" fill="none" stroke="${C.amber}" stroke-width="4" opacity="${on.toFixed(3)}"/>`;
      g += lab(y, (o.runs || [])[i] || 0, i + 1);
      if (nn > 0) g += `<text x="${bx + 22}" y="${f(y + 50)}" font-family="${MONO}" font-weight="600" font-size="32" xml:space="preserve">${spansLight(code.slice(0, nn))}</text>`;
      const ok = (o.outs || [])[i] || 0;
      if (ok > 0) {
        const s2 = CELL_OUT[i].slice(0, Math.ceil(CELL_OUT[i].length * E.clamp(ok)));
        g += `<text x="${bx + 22}" y="${f(y + 128)}" font-family="${MONO}" font-weight="600" font-size="32" fill="#1A1A22" xml:space="preserve">${E.esc(s2)}</text>`;
      }
      y += 176;
    });
    // third cell: abstract code lines, then a bar graph right below
    const c3 = o.c3 || 0;
    if (c3 > 0) {
      let g3 = `<rect x="${bx}" y="0" width="${f(bw)}" height="96" rx="8" fill="#F5F5F8" stroke="#D8D8E2" stroke-width="2"/>`;
      const on = Math.max(0, 1 - Math.abs(sel - 2));
      if (on > 0) g3 += `<rect x="${bx - 160}" y="-8" width="10" height="112" rx="5" fill="${C.amber}" opacity="${on.toFixed(3)}"/><rect x="${bx - 4}" y="-4" width="${f(bw + 8)}" height="104" rx="10" fill="none" stroke="${C.amber}" stroke-width="4" opacity="${on.toFixed(3)}"/>`;
      g3 += lab(10, (o.runs || [])[2] || 0, 3);
      g3 += `<rect x="${bx + 22}" y="26" width="300" height="14" rx="7" fill="#9AA3C7"/><rect x="${bx + 22}" y="56" width="420" height="14" rx="7" fill="#9AA3C7"/>`;
      const gr = o.grow || 0;
      if (gr > 0) {
        const gx = bx + 70, gb = 500, bwid = 58, step = 90;
        g3 += `<path d="M${gx - 20},${gb} L${gx + 7 * step},${gb}" stroke="#55556A" stroke-width="3"/>`;
        SALES.forEach((v, j) => {
          const hh = v * 4 * E.clamp(gr * 1.6 - j * 0.09);
          if (hh > 0) g3 += `<rect x="${gx + j * step}" y="${f(gb - hh)}" width="${bwid}" height="${f(hh)}" rx="6" fill="${C.orange}"/>`;
          if ((o.days || 0) > 0) g3 += txt(gx + j * step + bwid / 2, gb + 36, DAYS[j], 24, '#55556A', 600, 'Lexend', 'middle', E.clamp(o.days * 1.5 - j * 0.07));
        });
        if ((o.title || 0) > 0) g3 += txt(gx + 3.5 * step - 16, 160, 'Strips sold this week', 30, '#1A1A22', 800, 'Lexend', 'middle', E.clamp(o.title));
      }
      g += `<g transform="translate(0 ${f(y)})" opacity="${E.clamp(c3 * 2).toFixed(3)}">${g3}</g>`;
    }
    s += `<clipPath id="nbclip"><rect x="${-w / 2}" y="${top}" width="${w}" height="${h / 2 - top - 10}"/></clipPath><g clip-path="url(#nbclip)"><g transform="translate(0 ${top})">${g}</g></g>`;
    return s;
  }
  // a small project tree (PyCharm): one folder, many files
  function projectTree(k) {
    let s = `<rect x="-200" y="-130" width="400" height="260" rx="18" fill="#0E0C2E" stroke="${C.mint}" stroke-width="3"/>`;
    s += `<rect x="-170" y="-104" width="34" height="24" rx="4" fill="${C.amber}"/>` + txt(-120, -84, 'pharmacy_app', 26, '#FFFFFF', 700, MONO, 'start');
    ['billing.py', 'stock.py', 'labels.py', 'reports.py'].forEach((t, i) => {
      const kk = E.clamp(k * 5 - i);
      if (kk > 0) s += `<g opacity="${kk.toFixed(3)}"><path d="M-150,${-70 + i * 46} L-150,${-44 + i * 46} L-126,${-44 + i * 46}" stroke="#5B4FC4" stroke-width="3" fill="none"/><rect x="-118" y="${-56 + i * 46}" width="20" height="26" rx="3" fill="#8B87F5"/>${txt(-86, -36 + i * 46, t, 24, '#E0E4FF', 600, MONO, 'start')}</g>`;
    });
    return s;
  }
  const puzzle = (col) => `<path d="M-60,-40 L-14,-40 a14,14 0 1 1 28,0 L60,-40 L60,40 L-60,40 Z" fill="${col}"/>${txt(0, 12, 'Py', 34, '#0B2A4A', 800, MONO)}`;

  // ---------- c3-01 .. c3-02: the three question-mark cards; the first flips to Jupyter Notebook ----------
  shots.push({ id: 'intro', from: 'c3-01', draw(lt, c) {
    const T = c.t, s0 = A('c3-01', 0), wr = A('c3-01', 1), tp = W('c3-01', 2, 'three popular');
    const b2 = A('c3-02', 0), jn = W('c3-02', 0, 'Jupyter'), da = W('c3-02', 1, 'data'), gr = W('c3-02', 1, 'graphs'), ex = W('c3-02', 1, 'step-by-step'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyI', 0.05, 0) + ground(T, 'gI');
    // the IDE from Episode 2 on the left, the cards beside it; at "three popular" the cards take the stage
    const mv = E.ease.io(r(T, tp - 0.2, tp + 0.8));
    const pOut = 1 - mv;
    if (pOut > 0) w += `<g opacity="${pOut.toFixed(3)}">${put(620, 520, 0.5 * Math.min(1, pop(T, s0 - 0.3, 1.0)), codePanel(T, { lines: C4, title: 'program.py' }))}</g>`;
    [0, 1, 2].forEach((i) => {
      const x = E.lerp(1180 + i * 230, CARD_X[i], mv), y = E.lerp(520 - 30 * Math.sin(T * 2 + i), CARD_Y, mv);
      const sc = E.lerp(0.5, 1, mv) * Math.min(1, pop(T, s0 + 0.2 + i * 0.15, 0.9));
      const flip = i === 0 ? r(T, jn - 0.1, jn + 0.45) : 0;
      if (sc > 0) w += put(x, y, sc, ideCard(i, flip), (i - 1) * 5 * (1 - mv));
    });
    w += tagPill(960, 110, pop(T, s0 + 0.1, 0.9) * (1 - seg(T, tp - 0.3, tp)), 'Episode 2: write, run and fix code in one place', '#2B2470', '#E0E4FF', 30);
    w += tagPill(960, 110, pop(T, tp + 0.1, 0.9), 'Three popular IDEs', C.amber, '#2A1A00', 36);
    // 02: what Jupyter is great for
    [[da, 'Data'], [gr, 'Graphs'], [ex, 'Step-by-step experiments']].forEach(([t0, s], j) => {
      const k = pop(T, t0, 0.9);
      if (k > 0) w += put(CARD_X[0], 760 + j * 84, Math.min(1.1, k), chip(s, '#2B2470', '#FFE2C2', 32, 'Lexend'));
    });
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-03 .. c3-06: inside a notebook: cells, output right below, a graph ----------
  shots.push({ id: 'notebook', from: 'c3-03', draw(lt, c) {
    const T = c.t, b3 = A('c3-03', 0), wy = W('c3-03', 0, 'write'), ce = W('c3-03', 0, 'cells'), oc = W('c3-03', 1, 'one cell');
    const b4 = A('c3-04', 0), rn = W('c3-04', 0, 'Run'), op = W('c3-04', 0, 'output'), nx = W('c3-04', 1, 'next cell');
    const b5 = A('c3-05', 0), gp = W('c3-05', 0, 'graph'), ru = W('c3-05', 0, 'right under'), lv = W('c3-05', 1, 'loved');
    const b6 = A('c3-06', 0), rj = W('c3-06', 0, 'Raj'), wk = W('c3-06', 0, 'week'), sl = W('c3-06', 0, 'sales'), sg = W('c3-06', 0, 'see the graph'), end = c.shot.end;
    const cam = camStill(T, b3, end);
    let w = sky(T, 'skyN', 0.03, 0.1);
    const press = env(T, rn - 0.05, rn + 0.35, 0.08, 0.15) + env(T, nx + 0.1, nx + 0.5, 0.08, 0.15) + env(T, gp + 0.1, gp + 0.5, 0.08, 0.15);
    const sel = r(T, nx - 0.1, nx + 0.3) + r(T, gp - 0.3, gp);
    const o = {
      typed: Math.floor(r(T, wy - 0.1, wy + 1.8) * 64), sel, press,
      runs: [seg(T, rn, rn + 0.2), seg(T, nx + 0.2, nx + 0.4), seg(T, gp + 0.2, gp + 0.4)],
      outs: [seg(T, op - 0.1, op + 0.5), seg(T, nx + 0.4, nx + 1.0)],
      c3: seg(T, gp - 0.5, gp - 0.1), grow: r(T, ru - 0.2, ru + 1.4), days: seg(T, wk - 0.1, wk + 0.8), title: seg(T, sl - 0.1, sl + 0.4),
      scroll: 362 * r(T, gp - 0.6, gp + 0.1),
    };
    w += put(680, 590, Math.min(1, pop(T, b3 - 0.2, 1.0)), notebookPage(T, o));
    w += tagPill(960, 110, pop(T, b3 + 0.1, 0.9) * (1 - seg(T, b5 - 0.3, b5)), 'Jupyter Notebook: code in cells', C.orange, '#3A1E00', 32);
    w += tagPill(960, 110, pop(T, ru, 0.9) * (1 - seg(T, b6 - 0.3, b6)), 'A graph, right under the code', C.orange, '#3A1E00', 32);
    w += tagPill(960, 110, pop(T, b6 + 0.1, 0.9), 'Campus Pharmacy: a week of sales', C.amber, '#2A1A00', 32);
    // right-hand side notes
    w += newWordBlock(T, 'cell', ['A small box of code', 'that you run on its own'], ce, b4, 1590);
    w += shown(T, 1590, 720, oc + 0.2, b4, chip('One cell at a time', '#2B2470', '#FFE2C2', 32, 'Lexend'));
    if (T < b5) {
      const k1 = pop(T, op + 0.3, 0.9) * (1 - seg(T, b5 - 0.3, b5));
      if (k1 > 0) w += put(1590, 460, Math.min(1.1, k1), `${chip('Output right below', C.mint, '#0B4A3A', 32, 'Lexend')}<path d="M-190,6 L-250,6 M-232,-10 L-252,6 L-232,22" stroke="${C.mint}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`);
    }
    w += shown(T, 1590, 640, lv, b6, chip('Loved for data work', C.orange, '#3A1E00', 32, 'Lexend'));
    // 06: Raj from Campus Pharmacy
    const rk = pop(T, rj, 0.9);
    if (rk > 0) w += put(1590, 480, Math.min(1.1, rk), `<circle cx="0" cy="-90" r="56" fill="#2B2470" stroke="${C.amber}" stroke-width="5"/><circle cx="0" cy="-104" r="20" fill="${C.amber}"/><path d="M-32,-56 Q0,-92 32,-56" fill="${C.amber}"/>${chip('Raj, Campus Pharmacy', C.amber, '#2A1A00', 30, 'Lexend')}`);
    w += shown(T, 1590, 640, sg, end + 1, chip('Numbers in, graph out', '#2B2470', '#FFE2C2', 30, 'Lexend'));
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-07 .. c3-13: the three cards: Anaconda and Colab, PyCharm, VS Code, summary, our pick ----------
  shots.push({ id: 'trio', from: 'c3-07', draw(lt, c) {
    const T = c.t, b7 = A('c3-07', 0), an = W('c3-07', 0, 'Anaconda'), gc = W('c3-07', 1, 'Google Colab');
    const b8 = A('c3-08', 0), pc = W('c3-08', 0, 'PyCharm'), jb = W('c3-08', 0, 'JetBrains');
    const b9 = A('c3-09', 0), mf = W('c3-09', 0, 'many files'), cm = W('c3-09', 1, 'Community');
    const b10 = A('c3-10', 0), vs = W('c3-10', 0, 'VS Code'), lw = W('c3-10', 0, 'lightweight');
    const b11 = A('c3-11', 0), pe = W('c3-11', 0, 'Python extension'), pw = W('c3-11', 0, 'powerful');
    const b12 = A('c3-12', 0), s1 = W('c3-12', 0, 'Jupyter'), s2 = W('c3-12', 1, 'PyCharm'), s3 = W('c3-12', 2, 'VS Code');
    const b13 = A('c3-13', 0), mu = W('c3-13', 0, 'most useful'), dg = W('c3-13', 1, 'data and graphs'), end = c.shot.end;
    const cam = camStill(T, b7, end);
    let w = sky(T, 'skyT', 0.06, 0) + ground(T, 'gT');
    const flips = [1, r(T, pc - 0.1, pc + 0.45), r(T, vs - 0.1, vs + 0.45)];
    const bests = [pop(T, s1, 0.9), pop(T, s2, 0.9), pop(T, s3, 0.9)];
    const pick = E.ease.io(r(T, mu - 0.6, mu + 0.3));
    const glow3 = seg(T, pw - 0.2, pw + 0.3) * (1 - seg(T, b12 - 0.3, b12));
    [0, 1, 2].forEach((i) => {
      const dim = i === 0 ? 0 : 0.6 * pick;
      const sc = (i === 0 ? 1 + 0.12 * pick : 1 - 0.08 * pick) * Math.min(1, pop(T, b7 - 0.3 + i * 0.1, 0.9));
      const y = CARD_Y - (i === 0 ? 30 * pick : 0);
      let g = ideCard(i, flips[i], bests[i], i === 0 ? pick : 0);
      if (i === 2 && glow3 > 0) g = E.glow(0, 0, 280, C.cyan, (0.4 * glow3).toFixed(3)) + g;
      if (sc > 0) w += `<g opacity="${(1 - dim).toFixed(3)}">${put(CARD_X[i], y, sc, g)}</g>`;
    });
    w += tagPill(960, 110, pop(T, b7, 0.9) * (1 - seg(T, b13 - 0.3, b13)), 'Three popular IDEs', C.amber, '#2A1A00', 36);
    w += tagPill(960, 110, pop(T, mu - 0.2, 0.9), 'Our pick for this course', C.amber, '#2A1A00', 36);
    // 07: Jupyter: Anaconda, Google Colab
    const j7 = 1 - seg(T, b8 - 0.3, b8);
    w += `<g opacity="${j7.toFixed(3)}">`;
    if (pop(T, an, 0.9) > 0 && j7 > 0) w += put(CARD_X[0], 760, Math.min(1.1, pop(T, an, 0.9)), chip('Comes with Anaconda', '#2B2470', '#FFE2C2', 30, 'Lexend'));
    if (pop(T, gc, 0.9) > 0 && j7 > 0) w += put(CARD_X[0] + 120, 860, Math.min(1.1, pop(T, gc, 0.9)), chip('Google Colab: free, online, in your browser', C.orange, '#3A1E00', 28, 'Lexend'));
    w += `</g>`;
    // 08..09: PyCharm: JetBrains, a project with many files, Community edition
    const p9 = 1 - seg(T, b10 - 0.3, b10);
    if (p9 > 0) {
      w += `<g opacity="${p9.toFixed(3)}">`;
      w += shown(T, CARD_X[1], 700, jb, end + 1, chip('Full-featured Python IDE', '#2B2470', '#C9F5E4', 28, 'Lexend'));
      const tk = pop(T, mf - 0.4, 1.0);
      if (tk > 0) w += put(CARD_X[1], 860, 0.8 * Math.min(1, tk), projectTree(r(T, mf - 0.3, mf + 0.9)));
      if (pop(T, cm, 0.9) > 0) w += put(CARD_X[1], 1000, Math.min(1.1, pop(T, cm, 0.9)), chip('Community edition: free', C.mint, '#0B4A3A', 28, 'Lexend'));
      w += `</g>`;
    }
    // 10..11: VS Code: lightweight, the Python extension snaps in
    const v11 = 1 - seg(T, b12 - 0.3, b12);
    if (v11 > 0) {
      w += `<g opacity="${v11.toFixed(3)}">`;
      w += shown(T, CARD_X[2], 700, lw, end + 1, `${chip('Free and lightweight', '#2B2470', '#CDEFFF', 28, 'Lexend')}<path d="M180,-14 q30,-34 60,-30 q-10,34 -50,40 z" fill="${C.ice}"/>`);
      const pk = r(T, pe - 0.3, pe + 0.6);
      if (pk > 0) w += put(E.lerp(1800, CARD_X[2], E.ease.io(pk)), E.lerp(900, 840, pk), 1.3, `${puzzle(C.cyan)}${txt(0, 84, 'Python extension', 26, '#CDEFFF', 700, 'Lexend')}`);
      if (pop(T, pw, 0.9) > 0) w += put(CARD_X[2], 1000, Math.min(1.1, pop(T, pw, 0.9)), chip('= a Python IDE', C.cyan, '#0B2A4A', 30, 'Lexend'));
      w += `</g>`;
    }
    // 13: why Jupyter for pharmacy
    const dk = pop(T, dg - 0.2, 0.9);
    if (dk > 0) w += put(960, 860, Math.min(1.1, dk), chip('Pharmacy work: mostly data and graphs', '#2B2470', '#FFE2C2', 34, 'Lexend'));
    if (pop(T, mu + 0.3, 0.9) > 0) w += put(CARD_X[0], 720, Math.min(1.1, pop(T, mu + 0.3, 0.9)), chip('or Google Colab', C.orange, '#3A1E00', 28, 'Lexend'));
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-14 .. c3-15: the exam note, then "why an IDE at all?" ----------
  shots.push({ id: 'end', from: 'c3-14', draw(lt, c) {
    const T = c.t, b14 = A('c3-14', 0), jr = W('c3-14', 1, 'Jupyter'), ob = W('c3-14', 1, 'right below');
    const b15 = A('c3-15', 0), np = W('c3-15', 0, 'Notepad'), nx = A('c3-15', 1), end = c.shot.end;
    const cam = camStill(T, b14, end);
    let w = sky(T, 'skyX', 0.05, 0) + ground(T, 'gX');
    const sOut = 1 - seg(T, b15 - 0.3, b15 + 0.2);
    if (sOut > 0) {
      const ks = [seg(T, jr - 0.2, jr + 0.3), seg(T, ob - 0.2, ob + 0.3)];
      const L = ['Jupyter: code in cells, output or graph below', 'PyCharm: JetBrains.  VS Code: Microsoft.'];
      w += `<g opacity="${sOut.toFixed(3)}">${shown(T, 960, 470, b14 - 0.2, end + 1, sticky(L.map(E.esc), ks, 560), -2)}</g>`;
    }
    if (T > b15 - 0.3) {
      w += put(520, 520, 0.62 * Math.min(1, pop(T, np - 0.3, 1.0)), notepad(1000, 400, 'Untitled - Notepad', L3), -2);
      w += put(1380, 500, 0.62 * Math.min(1, pop(T, b15, 1.0)), codePanel(T, { lines: C4, title: 'program.py' }));
      [[-260, -170], [250, -190], [300, 150], [-300, 160]].forEach(([dx, dy], i) => {
        const k = pop(T, nx + 0.2 + i * 0.15, 0.8);
        if (k > 0) w += put(1380 + dx, 500 + dy, Math.min(1.1, k) * 0.9, `<path d="M0,-30 L9,-9 L30,0 L9,9 L0,30 L-9,9 L-30,0 L-9,-9 Z" fill="${C.amber}"/>`, T * 40);
      });
      w += tagPill(960, 140, pop(T, b15 + 0.1, 0.9), 'Why use an IDE at all?', C.amber, '#2A1A00', 34);
      w += tagPill(960, 1000, pop(T, nx, 0.9), 'Next: the advantages of an IDE', '#2B2470', '#E0E4FF', 30);
    }
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-2/c3'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(W('c3-01', 2, 'three popular'), 'whoosh', 0.3, 0.8);
      add(W('c3-02', 0, 'Jupyter'), 'whoosh', 0.35, 0.5);
      add(W('c3-02', 1, 'data'), 'pop', 0.35); add(W('c3-02', 1, 'graphs'), 'pop', 0.35); add(W('c3-02', 1, 'step-by-step'), 'pop', 0.35);
      add(A('c3-03', 0), 'pop', 0.4);
      add(W('c3-03', 0, 'write'), 'key', 0.35, 1.8);
      add(W('c3-04', 0, 'Run'), 'tap', 0.55);
      add(W('c3-04', 0, 'output'), 'tick', 0.4);
      add(W('c3-04', 1, 'next cell') + 0.1, 'tap', 0.5);
      add(W('c3-04', 1, 'next cell') + 0.4, 'tick', 0.4);
      add(W('c3-05', 0, 'graph') + 0.1, 'tap', 0.5);
      add(W('c3-05', 0, 'right under'), 'chime', 0.35);
      add(W('c3-06', 0, 'Raj'), 'pop', 0.4);
      add(W('c3-07', 0, 'Anaconda'), 'pop', 0.4); add(W('c3-07', 1, 'Google Colab'), 'pop', 0.4);
      add(W('c3-08', 0, 'PyCharm'), 'whoosh', 0.35, 0.5);
      add(W('c3-09', 1, 'Community'), 'pop', 0.4);
      add(W('c3-10', 0, 'VS Code'), 'whoosh', 0.35, 0.5);
      add(W('c3-11', 0, 'Python extension') + 0.5, 'tap', 0.5);
      add(W('c3-11', 0, 'powerful'), 'chime', 0.3);
      add(W('c3-12', 0, 'Jupyter'), 'pop', 0.35); add(W('c3-12', 1, 'PyCharm'), 'pop', 0.35); add(W('c3-12', 2, 'VS Code'), 'pop', 0.35);
      add(W('c3-13', 0, 'most useful'), 'bell', 0.35);
      add(A('c3-14', 0), 'paper', 0.5, 0.6);
      add(A('c3-15', 0), 'whoosh', 0.25, 1.0);
      add(A('c3-15', 1), 'chime', 0.4);
      return o;
    },
  };
})();
