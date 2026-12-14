// Chapter 1.3, Episode 5 "Why data types matter": narrator-led, same look as the earlier 1.3 episodes (the art kit below is copied from c4.js).
// The pair of dose boxes from Episode 4; dose * 3 gives 1500 for the number and 500500500 for the text, with no error; the pharmacy label; store numbers, check with type().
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
  const TW = 1180, FS = 38, LH = 62; // wider than 1.2: the rewritten label's longest line is 44 characters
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

  // ---------- Episode 5: the code the panels show (the same lines the episode source runs) ----------
  const CODE5 = {
    NUM: 'dose = 500\nprint(dose * 3)',
    TEXT: 'dose = "500"\nprint(dose * 3)',
    CHECK: 'dose = "500"\nprint(type(dose))',
  };
  const warn = (col = RED) => `<path d="M0,-44 L48,38 L-48,38Z" fill="${col}" stroke="#2A0000" stroke-width="3" stroke-linejoin="round"/>${txt(0, 28, '!', 52, '#2A0000', 800)}`;
  const opChip = (s, size = 40) => chip(s, '#2B2470', C.amber, size);
  const arrow = (x, y, len = 60) => `<path d="M${x},${y} L${x + len},${y} M${x + len - 14},${y - 12} L${x + len},${y} L${x + len - 14},${y + 12}" fill="none" stroke="#8B87F5" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`;
  // same sum, two types: row 0 the number, row 1 the text; fill[i] 0..1, mark[i] tick / warning
  function sumBoard(fill, mark) {
    const w = 700, h = 400;
    let s = `<rect x="${-w / 2 + 8}" y="${-h / 2 + 12}" width="${w}" height="${h}" rx="30" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="30" fill="#14113F" stroke="${C.lilac}" stroke-width="4"/>`;
    s += txt(-w / 2 + 40, -h / 2 + 66, 'Same sum, two types', 40, C.lilac, 800, 'Gabarito', 'start');
    [['500', C.pink, '1500', 0], ['"500"', C.cyan, '500500500', 2]].forEach(([v, col, out, ti], i) => {
      const y = -h / 2 + 170 + i * 130, k = E.clamp(fill[i] || 0);
      if (k <= 0) { s += `<rect x="${-w / 2 + 50}" y="${y - 12}" width="170" height="24" rx="12" fill="#2B2470"/><rect x="${-w / 2 + 380}" y="${y - 12}" width="200" height="24" rx="12" fill="#2B2470"/>`; return; }
      s += `<g opacity="${k.toFixed(3)}">${put(-w / 2 + 110, y, 0.8, valChip(v, col, 40))}${txt(-w / 2 + 250, y + 13, '* 3', 36, C.amber, 800, MONO)}${arrow(-w / 2 + 300, y, 56)}`;
      s += `${txt(-w / 2 + 380, y + 14, out, 40, col, 800, MONO, 'start')}`;
      s += `${put(-w / 2 + 110, y + 58, 0.6, typeTag(ti, 34))}</g>`;
      const m = mark[i] || 0;
      if (m > 0) s += put(w / 2 - 50, y, Math.min(1.1, m) * 0.8, i === 0 ? bigTick(1) : warn());
    });
    return s;
  }
  // a Campus Pharmacy label; wrong: the text-dose total in red
  function label(wrong, hl = 0) {
    const w = 700, h = 360, col = wrong ? RED : C.mint;
    let s = `<rect x="${-w / 2 + 10}" y="${-h / 2 + 14}" width="${w}" height="${h}" rx="22" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="22" fill="#FFFDF6" stroke="${col}" stroke-width="7"/>`;
    s += `<rect x="${-w / 2 + 3.5}" y="${-h / 2 + 3.5}" width="${w - 7}" height="80" rx="19" fill="${C.mint}"/><rect x="${-w / 2 + 3.5}" y="${-h / 2 + 60}" width="${w - 7}" height="24" fill="${C.mint}"/>`;
    s += txt(0, -h / 2 + 56, 'CAMPUS PHARMACY', 36, '#0B4A3A', 800, 'Gabarito');
    s += txt(-w / 2 + 44, -20, 'Paracetamol 500 mg', 38, '#2B2470', 700, 'Lexend', 'start');
    s += txt(-w / 2 + 44, 60, 'Daily dose:', 36, '#5B5880', 700, 'Lexend', 'start');
    const v = wrong ? '500500500 mg' : '1500 mg', vx = -w / 2 + 44, vw = v.length * 46 * CW;
    if (hl > 0) s += `<rect x="${f(vx - 8)}" y="88" width="${f(vw + 16)}" height="60" rx="12" fill="${col}" opacity="${(0.3 * E.clamp(hl)).toFixed(3)}"/>`;
    s += txt(vx, 134, v, 46, wrong ? '#C0262D' : '#0B6A4A', 800, MONO, 'start');
    s += put(w / 2 - 70, -h / 2 + 150, 0.95, wrong ? warn() : bigTick(1));
    return s;
  }

  // ---------- c5-01 .. c5-02: the pair of dose boxes ----------
  shots.push({ id: 'open', from: 'c5-01', draw(lt, c) {
    const T = c.t, s0 = A('c5-01', 0), c1 = A('c5-01', 1), b2 = A('c5-02', 0), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyO', 0.04, 0) + ground(T, 'gO');
    w += tagPill(400, 110, pop(T, s0 + 0.2, 0.9), 'Episode 4', '#2B2470', C.lilac, 30);
    const tx = W('c5-01', 1, 'text that');
    w += put(560, 520, 0.85 * Math.min(1, pop(T, s0 - 0.2, 1.0)), varBox({ name: 'dose', vals: [{ s: '500', col: C.pink, k: 1 }], glow: env(T, c1, tx - 0.1, 0.3, 0.3), glowCol: C.pink }));
    w += shown(T, 560, 710, s0 + 0.3, end + 1, typeTag(0, 36));
    w += put(1360, 520, 0.85 * Math.min(1, pop(T, s0 + 0.3, 1.0)), varBox({ name: 'dose', vals: [{ s: '"500"', col: C.cyan, k: 1 }], glow: env(T, tx, b2 + 0.2, 0.3, 0.3), glowCol: C.cyan }));
    w += shown(T, 1360, 710, s0 + 0.6, end + 1, typeTag(2, 36));
    const sm = W('c5-02', 0, 'same sum'), wa = W('c5-02', 0, 'watch');
    w += shown(T, 560, 840, sm, end + 1, opChip('dose * 3', 44));
    w += shown(T, 1360, 840, sm + 0.25, end + 1, opChip('dose * 3', 44));
    const hv = Math.sin(T * 2.4) * 8;
    w += shown(T, 960, 520 + hv, wa, end + 1, `<circle r="44" fill="#2B2470" stroke="${C.lilac}" stroke-width="5"/>${txt(0, 18, '?', 54, C.lilac, 800)}`);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c5-03 .. c5-08: the number, then the text ----------
  shots.push({ id: 'sum', from: 'c5-03', draw(lt, c) {
    const T = c.t, end = c.shot.end;
    const b = (i, k = 0) => A(`c5-${String(i).padStart(2, '0')}`, k);
    const s3 = b(3), s5 = b(5), s6 = b(6), s7 = b(7), s8 = b(8);
    const run1 = b(4) + 0.1, run2 = s6 + 0.1;
    const cam = camStill(T, s3, end);
    let w = sky(T, 'skyS', 0.02, 0) + ground(T, 'gS');
    const wrongAt = W('c5-08', 1, 'wrong');
    w += put(1520, 330, Math.min(1, pop(T, s3 + 0.4, 1.0)), sumBoard([seg(T, run1 + 0.5, run1 + 1.1), seg(T, run2 + 1.6, run2 + 2.2)], [pop(T, run1 + 1.0, 0.9), pop(T, wrongAt, 0.9)]));
    const text = T >= s5, PX = 640, CY = 230, ps = 0.9;
    const code = text ? CODE5.TEXT : CODE5.NUM;
    const hi = [];
    if (!text) {
      hi.push({ line: 0, a: 7, b: 10, col: C.pink, k: env(T, b(3, 1), b(3, 2), 0.3, 0.3) });
      hi.push({ line: 1, a: 11, b: 14, col: C.amber, k: env(T, b(3, 2), run1, 0.3, 0.3) });
    } else {
      [7, 11].forEach((a) => hi.push({ line: 0, a, b: a + 1, col: C.amber, k: env(T, W('c5-05', 0, 'quote') - 0.2, s6, 0.3, 0.3) }));
      hi.push({ line: 1, a: 11, b: 14, col: C.amber, k: env(T, s7, b(7, 1), 0.3, 0.3) });
    }
    const typed = text ? 1e9 : Math.floor(code.length * seg(T, b(3, 1) - 0.2, b(3, 2) + 1.0));
    const run = text ? run2 : run1;
    w += put(PX, CY, ps * Math.min(1, pop(T, s3 - 0.1, 1.0)), codePanel(T, { lines: code.split('\n'), title: 'program.py', typed, hi, press: env(T, run - 0.1, run + 0.2, 0.1, 0.15) }));
    if (text && T < s5 + 0.6) { const k = 1 - seg(T, s5, s5 + 0.6); const [qx, qy] = codePt(PX, CY, ps, 2, 0, 7); w += `<g opacity="${k.toFixed(3)}">${E.glow(qx, qy, 70, C.amber, 0.7)}</g>`; }
    // the output: 1500, then 500500500 typed slowly, each 500 lit in turn
    const oy = CY + odY(2, 1) * ps;
    if (T > run) {
      const rows = !text
        ? [{ s: '1500', k: seg(T, run + 0.2, run + 0.6), rng: [{ a: 0, b: 4, col: C.pink, k: env(T, run + 0.6, end + 1, 0.3, 0.3) }] }]
        : [{ s: '500500500', k: seg(T, run + 0.2, run + 1.6), rng: [0, 1, 2].map((i) => ({ a: i * 3, b: i * 3 + 3, col: [C.cyan, C.lilac, C.cyan][i], k: env(T, run + 0.5 + i * 0.5, end + 1, 0.2, 0.3) })) }];
      w += put(PX, oy, ps * Math.min(1, pop(T, run, 0.9)), outPanelE(T, rows, 1));
    }
    // no error: calm output, but wrong
    w += shown(T, 880, oy, s8 + 0.2, end + 1, chip('No error', C.mint, '#0B4A3A', 30, 'Gabarito'));
    w += shown(T, 1080, oy, wrongAt, end + 1, chip('But wrong', RED, '#2A0000', 30, 'Gabarito'));
    // the box and what the star does to it
    const BX = 250, BY = 790;
    w += put(BX, BY, 0.62 * Math.min(1, pop(T, s3 + 0.6, 1.0)), varBox({ name: 'dose', vals: [{ s: text ? '"500"' : '500', col: text ? C.cyan : C.pink, k: text ? seg(T, s5 + 0.2, s5 + 0.6) : 1 }], glow: text ? env(T, s5, s6, 0.3, 0.3) : 0, glowCol: C.amber }));
    w += shown(T, BX, 930, s3 + 0.9, text ? s5 + 0.2 : end + 1, typeTag(0, 34));
    w += shown(T, BX, 930, s5 + 0.5, end + 1, typeTag(2, 34));
    if (!text) {
      const eq = run1 + 0.6;
      w += shown(T, 810, 810, b(3, 2) + 0.3, eq, `${txt(0, 20, '500 * 3 = ?', 60, '#FFFFFF', 800, MONO)}`);
      w += shown(T, 810, 810, eq, s5, `${txt(0, 20, '500 * 3 = 1500', 60, '#FFFFFF', 800, MONO)}`);
      w += shown(T, 1130, 795, eq + 0.4, s5, bigTick(1));
    } else {
      // three copies of the text, then joined into one
      w += shown(T, 810, 790, W('c5-05', 0, 'quote') - 0.2, run2, valChip('"500"', C.cyan, 60));
      w += shown(T, 810, 900, W('c5-05', 0, 'quote') + 0.3, run2, txt(0, 12, 'quote marks make it text', 36, '#E0E4FF', 700, 'Lexend'));
      const rp = W('c5-07', 1, 'repeats'), jn = W('c5-07', 1, 'joins'), j = seg(T, jn, jn + 0.6), jj = j * j * (3 - 2 * j);
      const one = seg(T, jn + 0.5, jn + 0.9);
      [0, 1, 2].forEach((i) => {
        const k = pop(T, rp + i * 0.3, 0.9); if (k <= 0 || one >= 1) return;
        const x = 600 + i * 210 + (810 - (600 + i * 210)) * jj * 0.55;
        w += `<g opacity="${(1 - one).toFixed(3)}">${put(x, 790, Math.min(1.1, k), valChip('"500"', C.cyan, 46))}</g>`;
      });
      w += shown(T, 360, 790, rp - 0.2, jn, opChip('* 3', 40));
      if (one > 0) w += `<g opacity="${one.toFixed(3)}">${put(810, 790, 1.15, valChip('"500500500"', C.cyan, 46))}</g>`;
      w += shown(T, 810, 900, jn + 0.6, end + 1, txt(0, 12, 'repeated, then joined', 36, '#E0E4FF', 700, 'Lexend'));
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c5-09: the pharmacy label ----------
  shots.push({ id: 'danger', from: 'c5-09', draw(lt, c) {
    const T = c.t, s9 = A('c5-09', 0), c1 = A('c5-09', 1), end = c.shot.end;
    const cam = camStill(T, s9, end);
    let w = sky(T, 'skyD', 0.08, 0.04) + ground(T, 'gD');
    w += tagPill(960, 150, pop(T, s9 + 0.3, 0.9), 'Dangerous in a pharmacy', RED, '#2A0000', 36);
    const ns = W('c5-09', 1, 'nonsense'), ins = W('c5-09', 1, 'instead');
    w += put(540, 560, Math.min(1, pop(T, c1 - 0.3, 1.0)), label(true, env(T, ns, end + 1, 0.3, 0.3)));
    w += shown(T, 540, 800, ns, end + 1, txt(0, 12, 'dose stored as "500"', 34, '#FFD9D9', 700, 'Lexend'));
    w += put(1390, 560, Math.min(1, pop(T, ins, 1.0)), label(false, env(T, ins + 0.4, end + 1, 0.3, 0.3)));
    w += shown(T, 1390, 800, ins + 0.3, end + 1, txt(0, 12, 'dose stored as 500', 34, '#D9FFF0', 700, 'Lexend'));
    return { world: E.layer(w, cam) };
  } });

  // ---------- c5-10: store numbers; check with type() ----------
  shots.push({ id: 'check', from: 'c5-10', draw(lt, c) {
    const T = c.t, s10 = A('c5-10', 0), ck = A('c5-10', 1), end = c.shot.end;
    const cam = camStill(T, s10, end);
    let w = sky(T, 'skyC', 0.03, 0) + ground(T, 'gC');
    const mv = seg(T, ck - 0.2, ck + 0.6), m = mv * mv * (3 - 2 * mv), L = (a, z) => a + (z - a) * m;
    const sc = L(0.8, 0.6);
    w += put(L(640, 1560), L(500, 330), sc * Math.min(1, pop(T, s10 - 0.2, 1.0)), varBox({ name: 'dose', vals: [{ s: '500', col: C.pink, k: 1 }] }));
    w += put(L(640, 1560), L(690, 470), Math.min(1, pop(T, s10 + 0.2, 0.9)) * L(1, 0.85), typeTag(0, 36));
    w += put(L(1280, 1560), L(500, 700), sc * Math.min(1, pop(T, s10 + 0.3, 1.0)), varBox({ name: 'weight_kg', vals: [{ s: '52.5', col: C.orange, k: 1 }] }));
    w += put(L(1280, 1560), L(690, 840), Math.min(1, pop(T, s10 + 0.5, 0.9)) * L(1, 0.85), typeTag(1, 36));
    w += tagPill(L(960, 1560), L(170, 140), pop(T, W('c5-10', 0, 'without'), 0.9), 'Numbers: no quotes', C.mint, '#0B4A3A', L(36, 30));
    if (T > ck - 0.1) {
      const PX = 640, CY = 250, ps = 0.9, run = W('c5-10', 1, 'with type') + 0.2;
      w += put(PX, CY, ps * Math.min(1, pop(T, ck, 1.0)), codePanel(T, { lines: CODE5.CHECK.split('\n'), title: 'program.py', typed: Math.floor(CODE5.CHECK.length * seg(T, ck + 0.2, run - 0.1)), press: env(T, run - 0.1, run + 0.2, 0.1, 0.15), hi: [{ line: 1, a: 6, b: 16, col: C.lilac, k: env(T, run - 0.4, end + 1, 0.3, 0.3) }] }));
      const oy = CY + odY(2, 1) * ps;
      if (T > run) w += put(PX, oy, ps * Math.min(1, pop(T, run, 0.9)), outPanelE(T, [{ s: "<class 'str'>", k: seg(T, run + 0.2, run + 0.6), rng: [{ a: 8, b: 11, col: C.cyan, k: env(T, run + 0.6, end + 1, 0.3, 0.3) }] }], 1));
      w += tagPill(260, 640, pop(T, W('c5-10', 1, 'Episode 4'), 0.9), 'Episode 4', '#2B2470', C.lilac, 30);
      w += shown(T, 640, 760, run + 0.7, end + 1, typeTag(2, 52));
      w += shown(T, 640, 880, run + 1.0, end + 1, chip('text, not a number', C.amber, '#2A1A00', 36, 'Lexend'));
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c5-11: exam note ----------
  shots.push({ id: 'exam', from: 'c5-11', draw(lt, c) {
    const T = c.t, s11 = A('c5-11', 0), c2 = A('c5-11', 2), end = c.shot.end;
    const cam = camStill(T, s11, end);
    let w = sky(T, 'skyE', 0.05, 0.02) + ground(T, 'gE');
    const k1 = seg(T, W('c5-11', 1, 'multiplies') - 0.1, W('c5-11', 1, 'multiplies') + 0.4), k2 = seg(T, W('c5-11', 1, 'repeats') - 0.1, W('c5-11', 1, 'repeats') + 0.4), k3 = seg(T, c2, c2 + 0.4);
    let g = `<rect x="-592" y="-258" width="1200" height="540" rx="12" fill="#05041A" opacity="0.3"/><rect x="-600" y="-270" width="1200" height="540" rx="12" fill="${C.amber}"/>${txt(-550, -200, 'EXAM NOTE: why data types matter', 32, '#5A3B00', 800, 'Gabarito', 'start')}`;
    const row = (y, k, code, out, note) => `<g opacity="${k.toFixed(3)}"><text x="-550" y="${y}" font-family="${MONO}" font-weight="800" font-size="46" fill="#2A1A00" xml:space="preserve">${E.esc(code)}</text><text x="-90" y="${y}" font-family="${MONO}" font-weight="700" font-size="46" fill="#6A4A00">${E.esc(out)}</text><text x="550" y="${y}" text-anchor="end" font-family="Lexend" font-weight="700" font-size="34" fill="#6A4A00">${note}</text></g>`;
    if (k1 > 0) g += row(-100, k1, '500 * 3', '1500', 'multiplies');
    if (k2 > 0) g += row(0, k2, '"500" * 3', '500500500', 'repeats');
    if (k3 > 0) g += `<g opacity="${k3.toFixed(3)}"><text x="-550" y="140" font-family="Lexend" font-weight="700" font-size="40" fill="#2A1A00">The data type decides what <tspan font-family="${MONO}" font-weight="800">*</tspan> does.</text></g>`;
    w += put(960, 510, Math.min(1, pop(T, s11 - 0.2, 1.0)), g);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c5-12: next, watch it run ----------
  shots.push({ id: 'next', from: 'c5-12', draw(lt, c) {
    const T = c.t, s12 = A('c5-12', 0), end = c.shot.end;
    const cam = camStill(T, s12, end);
    let w = sky(T, 'skyN', 0.04, 0) + ground(T, 'gN');
    const PX = 600, CY = 430, ps = 0.85, n = 5;
    let p = codePanel(T, { lines: ['', '', '', '', ''], title: 'patient_record.py', bar: 0, barK: env(T, W('c5-12', 0, 'line by line'), end + 1, 0.3, 0.3) * (0.7 + 0.3 * Math.sin(T * 4)) });
    [360, 300, 420, 280, 520].forEach((bw, i) => { p += `<rect x="${f(TX)}" y="${f(lineY(n, i) - 26)}" width="${bw}" height="22" rx="11" fill="#2B2470"/>`; });
    w += put(PX, CY, ps * Math.min(1, pop(T, s12 - 0.2, 1.0)), p);
    const names = ['patient_name', 'weight_kg', 'dose_mg_per_kg', 'in_stock'];
    names.forEach((nm, i) => {
      const x = 1380 + (i % 2) * 340, y = 300 + Math.floor(i / 2) * 300;
      w += put(x, y, 0.42 * Math.min(1, pop(T, W('c5-12', 0, 'each box') + i * 0.15 - 0.4, 1.0)), varBox({ name: nm, vals: [] }));
    });
    w += tagPill(960, 900, pop(T, W('c5-12', 0, 'patient record'), 0.9), 'Next: watch it run', C.mint, '#0B4A3A', 38);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-3/c5'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(W('c5-02', 0, 'same sum'), 'tap', 0.4);
      add(A('c5-04', 0) + 0.1, 'tick', 0.3);
      add(A('c5-04', 0) + 1.1, 'chime', 0.3);
      add(A('c5-06', 0) + 0.1, 'tick', 0.3);
      add(W('c5-07', 1, 'joins') + 0.5, 'pop', 0.35);
      add(W('c5-08', 1, 'wrong'), 'tap', 0.4);
      add(W('c5-10', 1, 'with type') + 0.2, 'tick', 0.3);
      add(A('c5-11', 0), 'paper', 0.35, 0.5);
      add(W('c5-12', 0, 'patient record'), 'chime', 0.4);
      return o;
    },
  };
})();
