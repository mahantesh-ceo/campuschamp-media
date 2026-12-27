// Chapter 1.6 film "Slicing: a piece of a string" (bite c3): narrator-led, same look as chapters 1.3 to 1.5 (the art kit below is copied from 1-5/c2.js).
// The code on a medicine box, PCM-B12-2027, lies across the screen as twelve numbered tiles. Raj cuts out the medicine, the batch and the year.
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
    return s.split(/("[^"]*"|\b\d+\b|\b(?:print|input|float|int)\b)/).filter(Boolean).map((p) => {
      const col = p[0] === '"' ? C.orange : /^\d+$/.test(p) ? C.pink : /^(print|input|float|int)$/.test(p) ? C.cyan : '#E0E4FF';
      return `<tspan fill="${col}">${E.esc(p)}</tspan>`;
    }).join('');
  }

  // the code panel: a dark tile with line numbers, a file name, a Run button and the amber reading bar
  const TW = 780, FS = 42, LH = 72; // the longest line here is 22 characters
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

  // ---------- shared pieces for chapter 1.6: the tile band, scissors, the code and output pair ----------
  const pillBox = (w, h = 96, col = '#4A44A8') => `<rect x="${-w / 2 + 5}" y="${-h / 2 + 8}" width="${w}" height="${h}" rx="28" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="28" fill="#14113F" stroke="${col}" stroke-width="4"/>`;
  const LEX = (s, size = 44, col = '#E0E4FF') => txt(0, size * 0.34, s, size, col, 800, 'Lexend');
  const cap = (T, x, y, tin, tout, s, col = '#E0E4FF', size = 48) => shown(T, x, y, tin, tout, pillBox(s.length * size * 0.6 + 90, size * 2) + LEX(s, size, col));
  const cut = (s, k) => s.slice(0, Math.ceil(s.length * E.clamp(k)));
  const press = (T, t0) => env(T, t0 - 0.15, t0 + 0.15, 0.1, 0.12);
  const rajPill = `<circle cy="-46" r="40" fill="none" stroke="${C.amber}" stroke-width="6"/><circle cy="-56" r="14" fill="${C.amber}"/><path d="M-24,-22 Q0,-48 24,-22" fill="${C.amber}"/><rect x="-190" y="8" width="380" height="60" rx="30" fill="${C.amber}"/>${txt(0, 49, 'Raj, Campus Pharmacy', 34, '#3A2600', 800)}`;
  const S1 = 'PCM-B12-2027', S2 = 'IBU-C45-2028';
  const GC = [C.cyan, C.pink, C.amber]; // medicine, batch, expiry year
  const GRP = [0, 0, 0, -1, 1, 1, 1, -1, 2, 2, 2, 2];
  const PITCH = 132, BY = 205, tx = (i) => 960 + (i - 5.5) * PITCH;
  // one tile; g = 0..1 how strongly it is picked out in colour col
  const tile = (ch, col = '#4A44A8', g = 0, face = '#E0E4FF') => `<rect x="-55" y="-54" width="118" height="124" rx="20" fill="#05041A" opacity="0.35"/><rect x="-59" y="-62" width="118" height="124" rx="20" fill="${E.mix('#1C1852', col, 0.42 * g)}" stroke="${E.mix('#5A52C8', col, g)}" stroke-width="${f(4 + 3 * g)}"/>${txt(0, 27, ch, 78, E.mix(face, '#FFFFFF', g), 800, MONO)}`;
  // the whole code as numbered tiles. pick: [{a,b,col,k}] picks out tiles a..b-1; num / neg: 0..1 per index
  function band(T, o) {
    let s = '';
    for (let i = 0; i < 12; i++) {
      let g = 0, col = '#4A44A8';
      (o.pick || []).forEach((p) => { if (i >= p.a && i < p.b && p.k > g) { g = E.clamp(p.k); col = p.col; } });
      const k = o.ink ? o.ink(i) : 1, fl = o.flip ? o.flip(i) : 0, ch = (fl >= 0.5 ? o.str2 : (o.str || S1))[i];
      if (k <= 0) continue;
      s += `<g transform="translate(${tx(i)} ${f(BY - 14 * g)}) scale(1 ${f(Math.max(0.04, Math.abs(1 - 2 * fl)))}) scale(${f(Math.min(1.08, k))})">${tile(ch, col, g)}</g>`;
      const n = o.num ? o.num(i) : 1;
      if (n > 0) s += put(tx(i), BY + 112, Math.min(1.15, n), txt(0, 0, String(i), 46, g > 0 ? E.mix(C.lilac, '#FFFFFF', g) : C.lilac, 800, MONO));
      const m = o.neg ? o.neg(i) : 0;
      if (m > 0) s += put(tx(i), BY - 92, Math.min(1.15, m), txt(0, 0, String(i - 12), 40, C.orange, 800, MONO));
    }
    return s;
  }
  const mark = (T, i, tin, tout, s, bg, ink) => shown(T, tx(i), BY + 178, tin, tout, `<path d="M0,-46 l13,20 h-26 z" fill="${bg}"/>${pill(0, 0, 1, s, bg, ink, 34)}`);
  // scissors pointing down, blades opening by a (degrees)
  const scissors = (a) => { const half = (d) => `<g transform="rotate(${f(d * a)})"><path d="M${-7 * d},-6 L${2 * d},92 L${9 * d},-6 Z" fill="#E8ECF8" stroke="#8D97B5" stroke-width="3" stroke-linejoin="round"/><path d="M${1 * d},-6 L${-14 * d},-44" stroke="#FF6FB5" stroke-width="13" stroke-linecap="round"/><circle cx="${-24 * d}" cy="-68" r="24" fill="none" stroke="#FF6FB5" stroke-width="12"/></g>`; return half(1) + half(-1) + '<circle r="6" fill="#5A6382"/>'; };
  // the cut: scissors come down the gap just before tile i
  function snip(T, i, t0, tout) {
    const x = tx(i) - PITCH / 2, k = seg(T, t0, t0 + 0.7), out = 1 - seg(T, tout - 0.3, tout);
    if (T < t0 - 0.4 || out <= 0) return '';
    const a = 6 + 16 * Math.abs(Math.cos(k * Math.PI * 2.5));
    return `<g opacity="${(Math.min(1, seg(T, t0 - 0.4, t0 - 0.1)) * out).toFixed(3)}"><path d="M${x},${BY - 86} L${x},${f(BY - 86 + 190 * k)}" stroke="#FFFFFF" stroke-width="6" stroke-dasharray="14 12" stroke-linecap="round"/>${put(x, BY - 118 + 10 * k, 0.72, scissors(a))}</g>`;
  }
  const PXL = 490, PXR = 1410, PY = 625, PS = 0.95;
  const LAB = ['Medicine', 'Batch', 'Expires'];
  function desk(T, tin, o, no) {
    const k = Math.min(1, pop(T, tin, 1.0)), k2 = Math.min(1, pop(T, tin + 0.2, 1.0));
    let s = put(PXL, PY, PS * k, codePanel(T, { title: 'label.py', ...o }));
    let p = outPanelE(T, o.rows || [], no);
    (o.lab || []).forEach((q, j) => { if (q > 0) p += tagPill(TW / 2 - 130, outRowY(no, j) - 14, pop(1, 1 - q, 0.8) * (q < 1 ? q : 1), LAB[j], GC[j], '#1A1240', 25); });
    return s + put(PXR, PY, PS * k2, p);
  }
  // a copy of a piece flying from its tiles to its output row
  function fly(T, a, b, str, row, no, t0, col) {
    const k = seg(T, t0, t0 + 0.8), e = 0.5 - 0.5 * Math.cos(Math.PI * k);
    if (T < t0 || k >= 1) return '';
    const x0 = (tx(a) + tx(b - 1)) / 2, y0 = BY, x1 = PXR + (outX(1.5)) * PS, y1 = PY + (outRowY(no, row) - 14) * PS;
    return `<g opacity="${(1 - seg(T, t0 + 0.65, t0 + 0.8)).toFixed(3)}">${put(x0 + (x1 - x0) * e, y0 + (y1 - y0) * e, 1.5 - 0.7 * e, valChip(str, col))}</g>`;
  }

  // ---------- c3-01: the box ----------
  const L_BOX = 'batch = "PCM-B12-2027"', L_BOX2 = 'batch = "IBU-C45-2028"', L_A = 'print(batch[0:3])', L_A2 = 'print(batch[:3])', L_B = 'print(batch[4:7])', L_C = 'print(batch[-4:])';
  const medBox = (k) => `<ellipse cx="20" cy="232" rx="520" ry="34" fill="#05041A" opacity="0.4"/><path d="M-460,-170 L-390,-250 L530,-250 L460,-170 Z" fill="#FFFFFF"/><path d="M460,-170 L530,-250 L530,130 L460,220 Z" fill="#A9B4D0"/><rect x="-460" y="-170" width="920" height="390" fill="#EEF1FB"/><rect x="-460" y="-170" width="920" height="96" fill="${C.mint}"/>${txt(-420, -104, 'Paracetamol tablets', 56, '#0B4A3A', 800, 'Gabarito', 'start')}${txt(-420, 0, '500 mg', 60, '#14113F', 800, 'Gabarito', 'start')}<g transform="translate(330 -8)"><rect x="-86" y="-30" width="172" height="60" rx="30" fill="#FFFFFF" stroke="#B9C3DA" stroke-width="6"/><path d="M0,-30 V30" stroke="#B9C3DA" stroke-width="6"/></g><rect x="-420" y="62" width="840" height="116" rx="14" fill="${E.mix('#FFFFFF', C.amber, 0.55 * k)}" stroke="#14113F" stroke-width="5"/>${txt(0, 146, S1, 84, '#14113F', 800, MONO)}`;
  shots.push({ id: 'open', from: 'c3-01', draw(lt, c) {
    const T = c.t, s0 = A('c3-01', 0), s1 = A('c3-01', 1), end = c.shot.end;
    let w = sky(T, 'skyO', 0.04, 0) + ground(T, 'gO');
    w += put(900, 420, Math.min(1, pop(T, 0.3, 1.1)), medBox(seg(T, W('c3-01', 1, 'code') - 0.3, W('c3-01', 1, 'code') + 0.3)));
    w += shown(T, 960, 760, W('c3-01', 1, 'raj') - 0.1, end + 1, put(0, 0, 1.1, rajPill));
    w += fadeIn(T, 0);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c3-02: three hidden facts ----------
  shots.push({ id: 'facts', from: 'c3-02', draw(lt, c) {
    const T = c.t, s0 = A('c3-02', 0), s2 = A('c3-02', 2), end = c.shot.end;
    let w = sky(T, 'skyA', 0.05, 0) + ground(T, 'gA');
    const tm = [W('c3-02', 1, 'medicine') - 0.1, W('c3-02', 1, 'batch') - 0.1, W('c3-02', 1, 'year') - 0.1];
    w += `<g transform="translate(0 40)">` + band(T, { num: () => 0, ink: (i) => pop(T, s0 - 0.3 + i * 0.06, 0.9), pick: [[0, 3], [4, 7], [8, 12]].map(([a, b], j) => ({ a, b, col: GC[j], k: seg(T, tm[j], tm[j] + 0.3) })) }) + `</g>`;
    [[1, 'Medicine'], [5, 'Batch'], [9.5, 'Expires']].forEach(([i, lab], j) => {
      w += shown(T, tx(i), 480, tm[j], end + 1, `<path d="M0,-150 V-96" stroke="${GC[j]}" stroke-width="7" stroke-linecap="round"/>${pillBox(400, 180, GC[j])}${txt(0, -12, lab, 50, GC[j], 800, 'Lexend')}${txt(0, 56, '?', 64, '#FFFFFF', 800)}`);
    });
    w += cap(T, 960, 690, s2 + 0.2, end + 1, 'How to pull them apart?', '#FFFFFF', 52);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c3-03 .. 07: index ----------
  shots.push({ id: 'index', from: 'c3-03', draw(lt, c) {
    const T = c.t, end = c.shot.end, a3 = A('c3-03', 0), n3 = A('c3-03', 1), w3 = W('c3-03', 2, 'index') - 0.3, a4 = A('c3-04', 0), p4 = A('c3-04', 1), a5 = A('c3-05', 0), a6 = A('c3-06', 0), a7 = A('c3-07', 0), d7 = A('c3-07', 1);
    let w = sky(T, 'skyB', 0.02, 0) + ground(T, 'gB');
    const run5 = W('c3-05', 0, 'gives') - 0.3, run7 = a7 - 0.4;
    w += band(T, { num: (i) => pop(T, n3 + 0.1 + i * 0.13, 0.8), pick: [{ a: 0, b: 1, col: C.cyan, k: Math.max(env(T, p4, a5, 0.3, 0.3), env(T, run5 + 0.3, a6, 0.3, 0.3)) }, { a: 4, b: 5, col: C.pink, k: env(T, run7 + 0.4, end + 1, 0.3, 0.3) }, { a: 3, b: 4, col: C.amber, k: env(T, d7, end + 1, 0.3, 0.3) }] });
    w += `<g transform="translate(0 90)">` + newWordBlock(T, 'INDEX', ['the position number of a character'], w3, a4 + 0.1, 960) + `</g>`;
    // people count from 1, Python counts from 0
    const cnt = (y, tin, who, from, col) => shown(T, 960, y, tin, a5 - 0.1, `${pillBox(1080, 130, col)}${txt(-490, 18, who, 54, col, 800, 'Lexend', 'start')}${[0, 1, 2, 3].map((j) => { const k = pop(T, tin + 0.3 + j * 0.18, 0.8); return k > 0 ? put(110 + j * 115, 0, Math.min(1.1, k), `<circle r="44" fill="${E.mix('#14113F', col, 0.3)}"/>${txt(0, 20, String(from + j), 58, '#FFFFFF', 800, MONO)}`) : ''; }).join('')}`);
    w += cnt(480, a4 + 0.2, 'We count', 1, C.lilac) + cnt(640, W('c3-04', 0, 'zero') - 0.5, 'Python counts', 0, C.mint);
    const four = T > a6, ln = four ? 'print(batch[4])' : cut('print(batch[0])', seg(T, a5 + 0.3, a5 + 1.4)), run = four ? run7 : run5;
    w += desk(T, a5 - 0.2, { lines: [L_BOX, ln], hi: [{ line: 1, a: 11, b: 14, col: C.mint, k: Math.max(env(T, W('c3-05', 0, 'square') - 0.2, run5 + 0.4, 0.2, 0.3), env(T, a6 + 0.1, run7, 0.3, 0.3)) }], bar: T > run ? stepSlot(T, [run, run + 0.35], 0.25) : null, barK: env(T, run, run + 1.3, 0.15, 0.4), press: press(T, run),
      rows: [{ s: four ? 'B' : 'P', k: T > run + 0.7 ? 1 : 0, col: '#FFFFFF' }] }, 1);
    w += fly(T, 0, 1, 'P', 0, 1, run5 + 0.5, C.cyan) + fly(T, 4, 5, 'B', 0, 1, run7 + 0.4, C.pink);
    w += cap(T, PXR, 795, A('c3-06', 1), run7, 'Make a guess', C.amber, 54);
    w += cap(T, PXR, 795, d7 + 0.2, end + 1, 'The dash counts too', C.amber);
    return { world: E.layer(w, camStill(T, a3, end)) };
  } });

  // ---------- c3-08 .. 18: slices ----------
  shots.push({ id: 'slice', from: 'c3-08', draw(lt, c) {
    const T = c.t, end = c.shot.end, a8 = A('c3-08', 0), a9 = A('c3-09', 0), a10 = A('c3-10', 0), a11 = A('c3-11', 0), a12 = A('c3-12', 0), a13 = A('c3-13', 0), a14 = A('c3-14', 0), a15 = A('c3-15', 0), a16 = A('c3-16', 0), a17 = A('c3-17', 0), a18 = A('c3-18', 0);
    let w = sky(T, 'skyC', 0.05, 0) + ground(T, 'gC');
    const cutA = W('c3-10', 1, 'before') - 0.2, outA = A('c3-10', 2) - 0.6, sevT = W('c3-13', 1, 'seven') - 0.2, cutB = sevT + 0.5, outB = cutB + 0.8;
    const negT = A('c3-15', 1), outC = A('c3-16', 1) - 0.2, L17 = W('c3-17', 0, 'start') - 0.1, out17 = A('c3-17', 1);
    w += band(T, {
      neg: (i) => (T > negT ? pop(T, negT + (11 - i) * 0.13, 0.8) * (1 - seg(T, a18 - 0.1, a18 + 0.2)) : 0),
      pick: [
        { a: 4, b: 7, col: C.lilac, k: env(T, W('c3-08', 1, 'piece') - 0.2, a9, 0.3, 0.3) },
        { a: 0, b: 3, col: GC[0], k: Math.max(env(T, cutA + 0.5, a12, 0.3, 0.3), env(T, L17 + 0.5, a18, 0.3, 0.3)) },
        { a: 4, b: 7, col: GC[1], k: env(T, a12 + 0.3, a15, 0.4, 0.3) * (T < cutB + 0.5 ? 0.55 : 1) },
        { a: 11, b: 12, col: C.orange, k: env(T, W('c3-15', 2, 'last') - 0.1, a16, 0.3, 0.3) },
        { a: 8, b: 12, col: GC[2], k: env(T, a16 + 0.4, a17, 0.4, 0.3) },
        { a: 0, b: 12, col: C.mint, k: env(T, W('c3-18', 1, 'never') - 0.2, end + 1, 0.3, 0.3) * 0.7 },
      ],
    });
    // new word
    w += `<g transform="translate(0 90)">` + newWordBlock(T, 'SLICE', ['a piece of a string'], A('c3-08', 2) + 0.2, a9 - 0.1, 960) + `</g>`;
    // the program grows by one line for each piece
    const l1 = T > L17 ? L_A2 : cut(L_A, seg(T, a9 + 0.1, a9 + 1.5));
    const l2 = T > sevT ? L_B : cut('print(batch[4:?])', seg(T, a12 + 0.5, a12 + 1.8));
    const l3 = cut(L_C, seg(T, a16 + 0.1, a16 + 1.4));
    const n = T < a12 + 0.3 ? 1 : T < a16 ? 2 : 3;
    const runs = [cutA + 0.7, cutB + 0.6, outC, out17], live = runs.reduce((v, t, i) => (T > t ? i : v), -1);
    const hi = [
      { line: 1, a: 12, b: 13, col: C.mint, k: Math.max(env(T, W('c3-09', 0, 'start') - 0.1, cutA, 0.2, 0.3), env(T, a11, a12, 0.3, 0.3)) },
      { line: 1, a: 13, b: 14, col: C.amber, k: env(T, W('c3-09', 0, 'colon') - 0.1, a10, 0.2, 0.3) },
      { line: 1, a: 14, b: 15, col: RED, k: Math.max(env(T, W('c3-09', 0, 'end') - 0.1, a12, 0.2, 0.3), 0) },
      { line: 1, a: 11, b: 15, col: C.cyan, k: env(T, L17, a18, 0.2, 0.3) },
      { line: 2, a: 12, b: 13, col: C.mint, k: env(T, a12 + 1.8, a15, 0.3, 0.3) },
      { line: 2, a: 14, b: 15, col: RED, k: env(T, a12 + 1.8, a15, 0.3, 0.3) },
      { line: 3, a: 12, b: 14, col: C.mint, k: env(T, a16 + 1.4, a17, 0.3, 0.3) },
    ].filter((h) => h.line <= n);
    const LN = [1, 2, 3, 1];
    w += desk(T, a9 - 0.2, { lines: [L_BOX, l1, l2, l3].slice(0, n + 1), hi, bar: live >= 0 ? LN[live] : null, barK: live >= 0 ? env(T, runs[live], runs[live] + 1.4, 0.15, 0.4) : 0, press: runs.reduce((v, t) => Math.max(v, press(T, t)), 0),
      rows: [{ s: 'PCM', k: T > outA + 0.7 ? 1 : 0 }, { s: 'B12', k: T > outB + 0.7 ? 1 : 0 }, { s: '2027', k: T > outC + 0.9 ? 1 : 0 }],
      lab: [seg(T, outA + 0.8, outA + 1.1), seg(T, outB + 0.8, outB + 1.1), seg(T, outC + 1.0, outC + 1.3)] }, 3);
    // first cut
    w += mark(T, 0, W('c3-09', 0, 'start') - 0.1, a11, 'start', C.mint, '#0B4A3A') + mark(T, 3, W('c3-09', 0, 'end') - 0.1, a11, 'end', RED, '#2A0000');
    w += snip(T, 3, cutA, a12) + fly(T, 0, 3, 'PCM', 0, 3, outA, GC[0]);
    w += mark(T, 0, a11 + 0.1, a12, 'taken', C.mint, '#0B4A3A') + mark(T, 3, W('c3-11', 1, 'not') - 0.4, a12, 'not taken', RED, '#2A0000');
    w += cap(T, PXR, 800, A('c3-11', 2), a12, 'Many lose marks here', C.amber);
    // second cut
    w += mark(T, 4, W('c3-12', 1, 'four') - 0.3, a15, 'start', C.mint, '#0B4A3A') + mark(T, 7, sevT, a15, 'end', RED, '#2A0000');
    w += cap(T, PXR, 800, A('c3-12', 2), a13, 'What is the end?', C.amber, 54);
    w += snip(T, 7, cutB, a14) + fly(T, 4, 7, 'B12', 1, 3, outB, GC[1]);
    w += cap(T, PXR, 800, A('c3-14', 1) + 0.3, a15, '7 - 4 = 3 characters', C.mint);
    for (let i = 0; i < 3; i++) w += shown(T, tx(4 + i), BY - 116, W('c3-14', 2, 'count') + i * 0.4, a15, `<circle r="32" fill="${C.mint}"/>${txt(0, 15, String(i + 1), 44, '#0B4A3A', 800)}`);
    // from the end
    w += mark(T, 8, W('c3-16', 0, 'minus') - 0.1, a17, 'start: -4', C.mint, '#0B4A3A') + mark(T, 11, A('c3-16', 1) + 0.2, a17, 'to the end', C.amber, '#3A2600') + fly(T, 8, 12, '2027', 2, 3, outC + 0.1, GC[2]);
    // empty start
    w += mark(T, 0, L17 + 0.4, a18, 'first', C.mint, '#0B4A3A') + mark(T, 3, L17 + 0.4, a18, 'end', RED, '#2A0000') + cap(T, PXR, 800, out17 + 0.3, a18, '[:3] is the same as [0:3]', C.cyan, 40);
    // the code is never changed
    w += put(1800, BY - 6, 1.2 * Math.min(1.1, pop(T, W('c3-18', 1, 'never') + 0.2, 0.9)), bigTick(1));
    w += cap(T, PXR, 800, W('c3-18', 1, 'changes') - 0.1, end + 1, 'The code stays whole', C.mint);
    return { world: E.layer(w, camStill(T, a8, end)) };
  } });

  // ---------- c3-19: the next box ----------
  shots.push({ id: 'next', from: 'c3-19', draw(lt, c) {
    const T = c.t, s0 = A('c3-19', 0), s1 = A('c3-19', 1), end = c.shot.end;
    let w = sky(T, 'skyD', 0.03, 0) + ground(T, 'gD');
    const fl0 = s0 + 0.6, run = W('c3-19', 1, 'new') - 0.4, o = [run + 0.3, run + 0.8, run + 1.3], P = ['IBU', 'C45', '2028'];
    w += band(T, { str2: S2, flip: (i) => seg(T, fl0 + i * 0.07, fl0 + i * 0.07 + 0.4), pick: [[0, 3], [4, 7], [8, 12]].map(([a, b], j) => ({ a, b, col: GC[j], k: seg(T, o[j], o[j] + 0.3) })) });
    w += desk(T, s0 - 1.5, { lines: [T > fl0 + 0.5 ? L_BOX2 : L_BOX, L_A2, L_B, L_C], hi: [{ line: 0, a: 8, b: 22, col: C.orange, k: env(T, fl0, s1, 0.3, 0.3) }], bar: T > run ? stepSlot(T, [run, run + 0.3, run + 0.8, run + 1.3], 0.2) : null, barK: env(T, run, run + 2.4, 0.15, 0.4), press: press(T, run),
      rows: P.map((s, j) => ({ s, k: T > o[j] + 0.7 ? 1 : 0 })), lab: o.map((t) => seg(T, t + 0.8, t + 1.1)) }, 3);
    [[0, 3], [4, 7], [8, 12]].forEach(([a, b], j) => { w += fly(T, a, b, P[j], j, 3, o[j], GC[j]); });
    w += cap(T, PXR, 800, o[2] + 1.0, end + 1, 'Same program, new box', '#FFFFFF', 44);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c3-20: exam note ----------
  shots.push({ id: 'exam', from: 'c3-20', draw(lt, c) {
    const T = c.t, s0 = A('c3-20', 0), end = c.shot.end;
    let w = sky(T, 'skyL', 0.05, 0.02) + ground(T, 'gL');
    let g = `<rect x="-712" y="-318" width="1440" height="660" rx="14" fill="#05041A" opacity="0.3"/><rect x="-720" y="-330" width="1440" height="660" rx="14" fill="${C.amber}"/>${txt(-660, -250, 'EXAM NOTE: index and slice', 44, '#5A3B00', 800, 'Gabarito', 'start')}`;
    [['text[0]', 'first character', 1], ['text[start:end]', 'stops before the end', 2], ['text[-1]', 'last character', 3]].forEach(([ex, say, cue], i) => {
      const t0 = A('c3-20', cue), k = seg(T, t0 - 0.1, t0 + 0.35), y = -110 + i * 150;
      if (k > 0) g += `<g opacity="${k.toFixed(3)}" transform="translate(${f((1 - k) * 30)} 0)"><rect x="-670" y="${y - 66}" width="1340" height="124" rx="18" fill="#FFFFFF" opacity="0.35"/>${txt(-630, y + 20, ex, 60, '#4F2FB8', 800, MONO, 'start')}${txt(40, y + 17, say, 54, '#2A1A00', 700, 'Lexend', 'start')}</g>`;
    });
    w += put(960, 480, Math.min(1, pop(T, s0 - 0.2, 1.0)), g);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c3-21: your turn (no answer shown) ----------
  shots.push({ id: 'turn', from: 'c3-21', draw(lt, c) {
    const T = c.t, s0 = A('c3-21', 0), s1 = A('c3-21', 1), s2 = A('c3-21', 2), end = c.shot.end;
    let w = sky(T, 'skyN', 0.04, 0) + ground(T, 'gN');
    w += put(960, 130, 1.1 * Math.min(1.1, pop(T, s0 - 0.1, 0.9)), `<rect x="-190" y="-54" width="380" height="104" rx="52" fill="${C.mint}"/>${txt(0, 18, 'Your turn', 60, '#0B4A3A', 800)}`);
    for (let i = 0; i < 6; i++) { const k = pop(T, s1 + i * 0.09, 0.9); if (k > 0) w += put(960 + (i - 2.5) * 190, 380, 1.35 * Math.min(1.08, k), tile('?', C.lilac, 0.3)) + put(960 + (i - 2.5) * 190, 530, Math.min(1.1, k), txt(0, 0, String(i), 58, C.lilac, 800, MONO)); }
    const tb = [W('c3-21', 1, 'start') - 0.1, W('c3-21', 1, 'end') - 0.1];
    w += shown(T, 760, 640, tb[0], end + 1, pill(0, 0, 1, '[start', C.mint, '#0B4A3A', 54)) + shown(T, 960, 640, tb[0], end + 1, txt(0, 20, ':', 80, '#FFFFFF', 800, MONO)) + shown(T, 1150, 640, tb[1], end + 1, pill(0, 0, 1, 'end]', RED, '#2A0000', 54));
    w += cap(T, 960, 785, W('c3-21', 2, 'characters') - 0.3, end + 1, 'Which characters will it take?', '#FFFFFF', 54);
    w += fadeTo(T, end);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-6/c3'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'bell', 0.35); add(W('c3-01', 1, 'code') - 0.3, 'pop', 0.3);
      for (const t of ['medicine', 'batch', 'year']) add(W('c3-02', 1, t) - 0.1, 'pop', 0.3);
      for (let i = 0; i < 12; i++) add(A('c3-03', 1) + 0.1 + i * 0.13, 'tick', 0.2);
      add(W('c3-03', 2, 'index') - 0.3, 'title', 0.35);
      add(A('c3-04', 0) + 0.2, 'pop', 0.28); add(W('c3-04', 0, 'zero') - 0.5, 'pop', 0.3);
      add(A('c3-05', 0) + 0.3, 'key', 0.35); add(W('c3-05', 0, 'gives') - 0.3, 'tap', 0.4);
      add(A('c3-06', 0), 'key', 0.35); add(A('c3-07', 0) - 0.4, 'tap', 0.4); add(A('c3-07', 1), 'tick', 0.3);
      add(A('c3-08', 2) + 0.2, 'title', 0.35);
      add(A('c3-09', 0) + 0.1, 'key', 0.35);
      const cA = W('c3-10', 1, 'before') - 0.2, cB = W('c3-13', 1, 'seven') + 0.3;
      for (const t of [cA, cB]) { add(t, 'chalk', 0.35, 0.6); add(t + 0.7, 'tap', 0.35); }
      add(A('c3-10', 2) + 0.1, 'pop', 0.35); add(cB + 1.5, 'pop', 0.35);
      add(A('c3-11', 0) + 0.1, 'pop', 0.3); add(W('c3-11', 1, 'not') - 0.4, 'low', 0.3);
      add(A('c3-12', 0) + 0.5, 'key', 0.35);
      for (let i = 0; i < 3; i++) add(W('c3-14', 2, 'count') + i * 0.4, 'tick', 0.3);
      for (let i = 0; i < 12; i++) add(A('c3-15', 1) + i * 0.13, 'tick', 0.2);
      add(A('c3-16', 0) + 0.1, 'key', 0.35); add(A('c3-16', 1) + 0.7, 'pop', 0.35);
      add(W('c3-17', 0, 'start') - 0.1, 'key', 0.35);
      add(W('c3-18', 1, 'never') + 0.2, 'chime', 0.35);
      add(A('c3-19', 0) + 0.6, 'paper', 0.3, 0.8); add(W('c3-19', 1, 'new') - 0.4, 'tap', 0.4); add(W('c3-19', 1, 'new') + 1.9, 'chime', 0.4);
      add(A('c3-20', 0), 'paper', 0.35, 0.5);
      add(A('c3-21', 0), 'chime', 0.4);
      return o;
    },
  };
})();
