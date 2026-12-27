// Chapter 1.5 film "input() always gives text" (bite c2): narrator-led, same look as chapters 1.3 and 1.4 (the art kit below is copied from 1-4/c3.js).
// Raj types a child's weight, 12, and the dose comes out as 12 written ten times: the box holds text. float() around input() fixes it.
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
  const TW = 1080, FS = 42, LH = 72; // the longest line here is 37 characters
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

  // ---------- shared pieces for chapter 1.5: caption pills, the desk, scales, machines, keys ----------
  const RX = 1480; // centre of the scene on the right of the code
  const pillBox = (w, h = 96, col = '#4A44A8') => `<rect x="${-w / 2 + 5}" y="${-h / 2 + 8}" width="${w}" height="${h}" rx="28" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="28" fill="#14113F" stroke="${col}" stroke-width="4"/>`;
  const LEX = (s, size = 44, col = '#E0E4FF') => txt(0, size * 0.34, s, size, col, 800, 'Lexend');
  const cap = (T, x, y, tin, tout, s, col = '#E0E4FF', size = 50) => shown(T, x, y, tin, tout, pillBox(s.length * size * 0.6 + 90, size * 2) + LEX(s, size, col));
  const cut = (s, k) => s.slice(0, Math.ceil(s.length * E.clamp(k)));
  const press = (T, t0) => env(T, t0 - 0.15, t0 + 0.15, 0.1, 0.12);
  const rajPill = `<circle cy="-46" r="40" fill="none" stroke="${C.amber}" stroke-width="6"/><circle cy="-56" r="14" fill="${C.amber}"/><path d="M-24,-22 Q0,-48 24,-22" fill="${C.amber}"/><rect x="-190" y="8" width="380" height="60" rx="30" fill="${C.amber}"/>${txt(0, 49, 'Raj, Campus Pharmacy', 34, '#3A2600', 800)}`;
  // code panel plus output panel on the left, same place in every scene with the full program
  const PX = 560, PS = 0.94, CY = 240;
  function desk(T, tin, o, no = 2) {
    const n = o.lines.length, k = Math.min(1, pop(T, tin, 1.0)), oy = CY + odY(n, no) * PS;
    return put(PX, CY, PS * k, codePanel(T, { title: 'dose.py', ...o })) + put(PX, oy, PS * Math.min(1, pop(T, tin + 0.2, 1.0)), outPanelE(T, o.rows || [], no) + (o.cur ? cursorAt(T, outX(o.cur.col) + 4, outRowY(no, o.cur.row), 40) : ''));
  }
  // a weighing scale with a display
  const scale = (s, col = C.mint) => `<ellipse cx="0" cy="128" rx="190" ry="20" fill="#05041A" opacity="0.35"/><rect x="-150" y="-6" width="300" height="124" rx="26" fill="#6E62F5"/><rect x="-176" y="-40" width="352" height="44" rx="22" fill="#C9D3E6"/><rect x="-176" y="-40" width="352" height="16" rx="8" fill="#FFFFFF" opacity="0.6"/><rect x="-108" y="22" width="216" height="76" rx="14" fill="#14113F" stroke="${col}" stroke-width="4"/>${txt(0, 78, s, 50, col, 800, MONO)}`;
  // a little teddy bear sitting on a scale: stands for the child without drawing one
  const teddy = (col = '#D99A5B') => { const dk = E.mix(col, '#000000', 0.22); return `<circle cx="-34" cy="-150" r="20" fill="${col}"/><circle cx="34" cy="-150" r="20" fill="${col}"/><circle cx="-34" cy="-150" r="10" fill="${dk}"/><circle cx="34" cy="-150" r="10" fill="${dk}"/><ellipse cx="0" cy="-32" rx="54" ry="56" fill="${col}"/><ellipse cx="0" cy="-26" rx="32" ry="36" fill="#F3DDBF"/><circle cx="0" cy="-112" r="50" fill="${col}"/><circle cx="-18" cy="-120" r="6" fill="#1B1748"/><circle cx="18" cy="-120" r="6" fill="#1B1748"/><ellipse cx="0" cy="-98" rx="20" ry="15" fill="#F3DDBF"/><circle cx="0" cy="-104" r="6" fill="#1B1748"/><ellipse cx="-52" cy="-48" rx="16" ry="30" fill="${col}" transform="rotate(24 -52 -48)"/><ellipse cx="52" cy="-48" rx="16" ry="30" fill="${col}" transform="rotate(-24 52 -48)"/><ellipse cx="-34" cy="12" rx="26" ry="20" fill="${dk}"/><ellipse cx="34" cy="12" rx="26" ry="20" fill="${dk}"/>`; };
  const child = (s, col, dcol) => put(0, -48, 1, teddy(col)) + scale(s, dcol);
  const bottle = `<ellipse cx="0" cy="172" rx="110" ry="16" fill="#05041A" opacity="0.35"/><rect x="-44" y="-190" width="88" height="56" rx="12" fill="#FFFDF6"/><path d="M-36,-134 L36,-134 L36,-104 Q96,-86 96,-30 L96,140 Q96,168 68,168 L-68,168 Q-96,168 -96,140 L-96,-30 Q-96,-86 -36,-104 Z" fill="#C8642C"/><path d="M-78,-20 L-78,130" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" opacity="0.25"/><rect x="-96" y="-10" width="192" height="116" fill="#FFFDF6"/>${txt(0, 38, 'Paracetamol', 26, '#14113F', 800, 'Lexend')}${txt(0, 80, 'syrup', 30, '#4F46E5', 800, 'Lexend')}`;
  const slipHead = `<rect x="-216" y="-236" width="450" height="490" rx="22" fill="#05041A" opacity="0.35"/><rect x="-225" y="-245" width="450" height="490" rx="22" fill="#FFFDF6"/><path d="M-225,-223 Q-225,-245 -203,-245 L203,-245 Q225,-245 225,-223 L225,-172 L-225,-172 Z" fill="${C.mint}"/>${txt(0, -194, 'CAMPUS PHARMACY', 36, '#0B4A3A', 800)}`;
  const slip = (hi) => `${slipHead}${txt(-190, -96, 'Rx', 60, '#4F46E5', 800, 'Gabarito', 'start')}${txt(-190, -30, 'Paracetamol syrup', 36, '#14113F', 700, 'Lexend', 'start')}${hi > 0 ? `<rect x="-206" y="10" width="412" height="130" rx="16" fill="${C.amber}" opacity="${(0.75 * E.clamp(hi)).toFixed(3)}"/>` : ''}${txt(-190, 70, '10 mg', 62, '#14113F', 800, 'Gabarito', 'start')}${txt(-190, 122, 'for every kg', 40, '#14113F', 700, 'Lexend', 'start')}<path d="M60,196 q24,-26 48,0 t48,0" fill="none" stroke="#4F46E5" stroke-width="5" stroke-linecap="round"/>`;
  // a machine block with a function's name on it
  const machine = (name, w, col, bg, h = 150) => `<rect x="${-w / 2 + 8}" y="${-h / 2 + 12}" width="${w}" height="${h}" rx="34" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="34" fill="${bg}" stroke="${col}" stroke-width="6"/>${txt(0, 22, name, 62, '#FFFFFF', 800, MONO)}`;
  const downArrow = (len, col = C.lilac) => `<path d="M0,0 L0,${len}" stroke="${col}" stroke-width="7" stroke-linecap="round"/><path d="M-15,${len - 16} L0,${len} L15,${len - 16}" fill="none" stroke="${col}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>`;
  const enterKey = (p) => `<rect x="-130" y="-46" width="260" height="110" rx="24" fill="#3A32A0"/><g transform="translate(0 ${f(14 * p)})"><rect x="-130" y="-60" width="260" height="106" rx="24" fill="#8B80FF"/>${txt(-22, 12, 'Enter', 50, '#FFFFFF', 800)}<path d="M92,-26 L92,2 L58,2 M70,-10 L58,2 L70,14" fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>`;
  const L_ASK = 'weight = input("Weight (kg): ")', L_FLT = 'weight = float(input("Weight (kg): "))', L_DOSE = 'dose = weight * 10', L_PRT = 'print("Dose:", dose, "mg")';
  const LONG = '12'.repeat(10);
  const cueEnd = (id, n) => { const q = E.beat(id).cues[n]; return q.start + q.dur; };

  // ---------- c2-01: the prescription ----------
  shots.push({ id: 'open', from: 'c2-01', draw(lt, c) {
    const T = c.t, s0 = A('c2-01', 0), s1 = A('c2-01', 1), end = c.shot.end;
    let w = sky(T, 'skyO', 0.04, 0) + ground(T, 'gO');
    w += put(480, 370, Math.min(1, pop(T, 0.2, 1.0)), slip(seg(T, s1 - 0.1, s1 + 0.4)), -3);
    w += shown(T, 480, 760, W('c2-01', 0, 'campus') - 0.1, end + 1, rajPill);
    w += put(1000, 420, 1.15 * Math.min(1.05, pop(T, 0.5, 1.0)), bottle);
    w += shown(T, 1500, 270, W('c2-01', 1, 'every') - 0.2, end + 1, pillBox(420, 150, C.cyan) + LEX('1 kg', 84, C.cyan));
    w += shown(T, 1500, 365, W('c2-01', 1, 'every'), end + 1, downArrow(80));
    w += shown(T, 1500, 540, W('c2-01', 1, 'kilogram') - 0.3, end + 1, pillBox(420, 150, C.amber) + LEX('10 mg', 84, C.amber));
    w += fadeIn(T, 0);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c2-02: every child has a different weight ----------
  shots.push({ id: 'scales', from: 'c2-02', draw(lt, c) {
    const T = c.t, s0 = A('c2-02', 0), s1 = A('c2-02', 1), s2 = A('c2-02', 2), end = c.shot.end;
    let w = sky(T, 'skyA', 0.05, 0) + ground(T, 'gA');
    [['#D99A5B', 0.86], ['#B9A3E8', 1.0], ['#F2A7B8', 0.72]].forEach(([col, k], i) => { w += shown(T, 250 + i * 390, 560, i === 0 ? s0 : s1 + (i - 1) * 0.5, end + 1, put(0, -40, 1, `<g transform="translate(0 0)">${put(0, -48, k * 1.25, teddy(col))}${scale('? kg', C.amber)}</g>`)); });
    const kc = pop(T, s2 - 0.2, 1.0);
    if (kc > 0) w += put(1540, 440, 1.05 * Math.min(1.05, kc), computer(T, { face: 'worried', look: -0.8, blink: env(T, s2 + 1.1, s2 + 1.25, 0.06, 0.06) }));
    w += cap(T, 1540, 800, W('c2-02', 2, 'know') - 0.4, end + 1, 'Which weight?', C.amber);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c2-03, 04, 05: the prompt, the waiting, the answer ----------
  shots.push({ id: 'ask', from: 'c2-03', draw(lt, c) {
    const T = c.t, end = c.shot.end, a3 = A('c2-03', 0), q3 = A('c2-03', 1), p3 = A('c2-03', 2), a4 = A('c2-04', 0), n4 = A('c2-04', 1), a5 = A('c2-05', 0), b5 = A('c2-05', 1);
    let w = sky(T, 'skyB', 0.02, 0) + ground(T, 'gB');
    const run = W('c2-03', 1, 'shows') - 0.2, ty = W('c2-05', 0, 'twelve'), ent = W('c2-05', 0, 'enter') + 0.1, PR = 'Weight (kg): ';
    const typed = T > ty + 0.3 ? '12' : T > ty ? '1' : '';
    const hi = [{ line: 0, a: 9, b: 14, col: C.mint, k: env(T, q3, p3, 0.3, 0.3) }, { line: 0, a: 15, b: 30, col: C.orange, k: env(T, p3, a4, 0.3, 0.3) }];
    w += desk(T, a3 - 0.2, { lines: [cut(L_ASK, seg(T, a3 + 0.1, a3 + 1.3))], hi, bar: T > run ? 0 : null, barK: env(T, run, ent + 0.6, 0.2, 0.4), press: press(T, run),
      rows: [{ s: PR + typed, k: T > ty ? 1 : seg(T, run + 0.4, run + 1.0), rng: [{ a: 0, b: 12, col: C.orange, k: env(T, p3, a4, 0.3, 0.3) }, { a: 13, b: 15, col: C.cyan, k: T > ty + 0.3 ? env(T, ty + 0.3, end + 1, 0.2, 0.3) : 0 }] }],
      cur: T > run + 1.0 && T < ent ? { row: 0, col: PR.length + typed.length } : null }, 1);
    const pw = W('c2-03', 2, 'prompt') - 0.3;
    w += shown(T, RX, 430, a3 + 0.2, pw - 0.2, put(0, 0, 0.95, computer(T, { face: 'open', look: -0.8, blink: env(T, a3 + 1.4, a3 + 1.55, 0.06, 0.06) })));
    w += newWordBlock(T, 'PROMPT', ['the question on the screen'], pw, a4 + 0.2, RX);
    // waiting: a clock whose hand turns while nothing else moves
    const ck = shown(T, RX, 350, a4 + 0.1, a5 + 0.1, `<circle cx="8" cy="12" r="150" fill="#05041A" opacity="0.35"/><circle r="150" fill="#14113F" stroke="${C.amber}" stroke-width="10"/>${Array.from({ length: 12 }, (_, i) => `<rect x="-4" y="-132" width="8" height="${i % 3 ? 14 : 26}" rx="4" fill="${C.lilac}" transform="rotate(${i * 30})"/>`).join('')}<rect x="-6" y="-104" width="12" height="112" rx="6" fill="${C.amber}" transform="rotate(${f((T - a4) * 60)})"/><circle r="14" fill="${C.amber}"/>`);
    w += ck + cap(T, RX, 590, a4 + 0.3, a5 + 0.1, 'Python waits', C.amber);
    // Enter key, then the answer drops into the closed box
    w += shown(T, PX, 640, W('c2-04', 1, 'enter') - 0.3, b5 + 0.6, put(0, 0, 1.15, enterKey(press(T, ent))));
    w += put(RX, 480, 1.35 * Math.min(1, pop(T, a5 + 0.2, 1.0)), varBox({ name: 'weight', glow: env(T, b5 + 0.9, b5 + 2.2, 0.2, 0.5), glowCol: C.mint }));
    const fl = seg(T, b5, b5 + 0.9), e = 0.5 - 0.5 * Math.cos(Math.PI * fl);
    if (T > b5 && fl < 1) w += `<g opacity="${(1 - seg(T, b5 + 0.75, b5 + 0.9)).toFixed(3)}">${put(420 + (RX - 420) * e, 400 + 70 * Math.sin(Math.PI * e) - 110 * e, 1.1, `<rect x="-62" y="-46" width="124" height="92" rx="18" fill="#14113F" stroke="${C.cyan}" stroke-width="5"/>${txt(0, 20, '12', 58, C.cyan, 800, MONO)}`)}</g>`;
    return { world: E.layer(w, camStill(T, a3, end)) };
  } });

  // ---------- c2-06 .. 09: the strange dose ----------
  shots.push({ id: 'strange', from: 'c2-06', draw(lt, c) {
    const T = c.t, end = c.shot.end, a6 = A('c2-06', 0), m6 = A('c2-06', 1), a7 = A('c2-07', 0), run = A('c2-08', 0) - 0.3, d8 = A('c2-08', 2), a9 = A('c2-09', 0), r9 = A('c2-09', 2);
    let w = sky(T, 'skyC', 0.06, 0) + ground(T, 'gC');
    const l2 = cut(L_DOSE, seg(T, a6 + 0.6, m6 + 0.9)), l3 = cut(L_PRT, seg(T, W('c2-06', 1, 'print') - 0.4, W('c2-06', 1, 'print') + 0.8));
    const bad = 'Dose: ' + LONG + ' mg', done = T > run;
    const pairs = Array.from({ length: 10 }, (_, i) => ({ a: 6 + i * 2, b: 8 + i * 2, col: i % 2 ? C.pink : C.cyan, k: seg(T, d8 + i * 0.22, d8 + 0.15 + i * 0.22) }));
    w += desk(T, a6 - 0.3, { lines: [L_ASK, l2, l3], hi: [{ line: 1, a: 7, b: 18, col: C.amber, k: env(T, m6, a7, 0.3, 0.3) }], bar: done ? stepSlot(T, [run, run + 0.35, run + 0.7], 0.25) : null, barK: env(T, run, d8, 0.15, 0.4), press: press(T, run),
      rows: [{ s: 'Weight (kg): 12', k: T > a7 ? seg(T, a7, a7 + 0.4) : 0 }, { s: bad, k: seg(T, run + 0.8, run + 1.5), rng: pairs }] });
    // right: weight * 10 goes to dose
    const out1 = d8;
    w += shown(T, RX, 270, a6, out1, put(0, 0, 0.9, varBox({ name: 'weight' })));
    w += shown(T, RX, 425, m6 + 0.2, out1, LEX('* 10', 64, C.amber));
    w += shown(T, RX, 480, m6 + 0.5, out1, downArrow(56, C.amber));
    w += shown(T, RX, 665, m6 + 0.7, out1, put(0, 0, 0.9, varBox({ name: 'dose', vals: [{ s: '?', col: C.amber, k: 1 }] })));
    w += cap(T, PX, 730, a7 + 0.1, run, 'Make a guess', C.amber, 56);
    // the ten copies
    for (let i = 0; i < 10; i++) w += shown(T, RX - 130 + (i % 2) * 260, 160 + Math.floor(i / 2) * 118, d8 + 0.1 + i * 0.22, a9 + 0.1 + i * 0.01, `<rect x="-105" y="-48" width="210" height="96" rx="20" fill="#14113F" stroke="${i % 2 ? C.pink : C.cyan}" stroke-width="5"/>${txt(0, 22, '12', 64, i % 2 ? C.pink : C.cyan, 800, MONO)}`);
    w += cap(T, PX, 730, d8 + 0.8, a9, '12, written ten times', C.pink);
    // no error, so read the answer
    w += cap(T, PX, 730, a9 + 0.1, end + 1, 'No error message', C.lilac);
    const mk = r9 - 0.1;
    w += shown(T, RX, 340, mk, end + 1, `<g transform="rotate(-38)"><rect x="-20" y="150" width="40" height="150" rx="20" fill="#8B80FF"/></g><circle r="168" fill="#14113F" stroke="#8B80FF" stroke-width="22"/>${txt(0, -10, '1212...', 60, C.pink, 800, MONO)}${txt(0, 66, 'mg ?', 58, C.amber, 800, 'Lexend')}`);
    w += cap(T, RX, 690, W('c2-09', 2, 'makes sense') - 0.5, end + 1, 'Does it make sense?', C.amber);
    return { world: E.layer(w, camStill(T, a6, end)) };
  } });

  // ---------- c2-10: open the box ----------
  shots.push({ id: 'inside', from: 'c2-10', draw(lt, c) {
    const T = c.t, s0 = A('c2-10', 0), s1 = A('c2-10', 1), s2 = A('c2-10', 2), end = c.shot.end;
    let w = sky(T, 'skyD', 0.03, 0) + ground(T, 'gD');
    const up = seg(T, s0 + 0.5, s0 + 1.2);
    w += put(520, 520, 1.6 * Math.min(1, pop(T, s0 - 0.2, 1.0)), varBox({ name: 'weight', vals: [{ s: '"12"', col: C.orange, k: up, dy: 30 - 62 * up }] }));
    if (T > s1) w += [-1, 1].map((d) => { const k = env(T, s1 + 0.4, end + 1, 0.3, 0.3); return `<circle cx="${520 + d * 67}" cy="230" r="25" fill="none" stroke="${C.amber}" stroke-width="6" opacity="${k.toFixed(3)}"/>`; }).join('');
    const row = (y, tin, v, col, lab, ok) => shown(T, 1330, y, tin, end + 1, `<rect x="-372" y="-92" width="760" height="200" rx="34" fill="#05041A" opacity="0.35"/><rect x="-380" y="-104" width="760" height="200" rx="34" fill="#14113F" stroke="${col}" stroke-width="6"/>${txt(-190, 24, v, 92, col, 800, MONO)}${txt(20, 20, lab, 58, '#FFFFFF', 800, 'Lexend', 'start')}${put(320, -4, 1.05, ok ? bigTick(1) : cross(1))}`);
    w += row(270, W('c2-10', 2, 'text') - 0.2, E.esc('"12"'), C.orange, 'text', true);
    w += row(530, W('c2-10', 2, 'number') - 0.3, '12', C.pink, 'number', false);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c2-11: the rule ----------
  shots.push({ id: 'rule', from: 'c2-11', draw(lt, c) {
    const T = c.t, s0 = A('c2-11', 0), s1 = A('c2-11', 1), end = c.shot.end;
    let w = sky(T, 'skyE', 0.07, 0) + ground(T, 'gE');
    w += shown(T, 960, 130, s1 - 0.1, end + 1, `<text x="0" y="24" font-family="Gabarito" font-weight="800" font-size="86" text-anchor="middle" fill="#FFFFFF"><tspan fill="${C.mint}" font-family="${MONO}" font-size="76">input()</tspan> always gives text</text>`);
    w += put(960, 480, Math.min(1.03, pop(T, s0, 1.0)), machine('input()', 400, C.mint, '#0E5C48', 460));
    [['Ravi', 0], ['12', 1], ['8.5', 2]].forEach(([v, i]) => {
      const t0 = s1 + 0.1 + i * 0.75, y = 330 + i * 150, a = seg(T, t0 + 0.35, t0 + 0.85), b = seg(T, t0 + 0.95, t0 + 1.4);
      const x0 = 400 + 330 * a;
      if (b <= 0 && T > t0) w += `<g opacity="${(1 - seg(T, t0 + 0.7, t0 + 0.85)).toFixed(3)}">${put(x0, y, 1.35 * Math.min(1, pop(T, t0, 0.8)), valChip(v, '#E0E4FF'))}</g>`;
      if (b > 0) w += `<g opacity="${b.toFixed(3)}">${put(1190 + 260 * b, y, 1.35, valChip(`"${v}"`, C.orange))}</g>` + shown(T, 1720, y, t0 + 1.4, end + 1, chip('str', C.cyan, '#14113F', 44));
      if (b > 0) w += `<g opacity="${(0.3 * b).toFixed(3)}">${put(400, y, 1.35, valChip(v, '#E0E4FF'))}</g>`;
    });
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c2-12: the same keys ----------
  shots.push({ id: 'keys', from: 'c2-12', draw(lt, c) {
    const T = c.t, s0 = A('c2-12', 0), s1 = A('c2-12', 1), s2 = A('c2-12', 2), end = c.shot.end;
    let w = sky(T, 'skyF', 0.02, 0) + ground(T, 'gF');
    const hit = [W('c2-12', 2, 'name'), W('c2-12', 2, 'phone'), W('c2-12', 2, 'weight')];
    let kb = `<rect x="-540" y="-128" width="1096" height="300" rx="34" fill="#05041A" opacity="0.35"/><rect x="-548" y="-142" width="1096" height="300" rx="34" fill="#463BC4"/>`;
    for (let rr = 0; rr < 3; rr++) for (let i = 0; i < 12; i++) { const lit = hit.reduce((v, h, j) => Math.max(v, (i * 7 + rr * 5) % 9 === j * 3 ? env(T, h, h + 0.5, 0.1, 0.3) : v), 0); kb += `<rect x="${-520 + i * 88}" y="${-116 + rr * 86}" width="72" height="68" rx="14" fill="${E.mix('#8B80FF', C.amber, lit)}"/>`; }
    w += put(960, 640, Math.min(1.02, pop(T, s1 - 0.1, 1.0)), kb);
    [['Ravi', 'a name', C.cyan, 340], ['98765 43210', 'a phone number', C.pink, 960], ['12', 'a weight', C.amber, 1580]].forEach(([v, lab, col, x], i) => {
      w += shown(T, x, 250, hit[i] - 0.1, end + 1, `<rect x="-262" y="-122" width="540" height="260" rx="34" fill="#05041A" opacity="0.35"/><rect x="-270" y="-134" width="540" height="260" rx="34" fill="#14113F" stroke="${col}" stroke-width="5"/>${txt(0, -26, v, 62, col, 800, MONO)}${txt(0, 52, lab, 44, '#E0E4FF', 700, 'Lexend')}`);
      w += shown(T, x, 402, W('c2-12', 2, 'same') + i * 0.2, end + 1, chip('str: text', C.cyan, '#14113F', 44));
    });
    w += shown(T, 960, 250, s0, hit[0] - 0.1, LEX('Python cannot guess', 84, '#FFFFFF'));
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c2-13: the star repeats text ----------
  shots.push({ id: 'repeat', from: 'c2-13', draw(lt, c) {
    const T = c.t, s0 = A('c2-13', 0), s1 = A('c2-13', 1), end = c.shot.end;
    let w = sky(T, 'skyG', 0.05, 0) + ground(T, 'gG');
    w += shown(T, 960, 200, s0 - 0.1, end + 1, `${pillBox(900, 190, C.lilac)}<text x="0" y="36" font-family="${MONO}" font-weight="800" font-size="104" text-anchor="middle" xml:space="preserve"><tspan fill="${C.orange}">"12"</tspan><tspan fill="${C.amber}"> * </tspan><tspan fill="${C.pink}">10</tspan></text>`);
    for (let i = 0; i < 10; i++) w += shown(T, 960 + (i - 4.5) * 168, 470, s1 + 0.1 + i * 0.16, end + 1, `<rect x="-78" y="-66" width="156" height="132" rx="16" fill="#14113F" stroke="${i % 2 ? C.pink : C.cyan}" stroke-width="5"/>${txt(0, 26, '12', 78, i % 2 ? C.pink : C.cyan, 800, MONO)}`);
    w += cap(T, 960, 680, s1 + 1.2, end + 1, 'repeats, does not multiply', '#FFFFFF', 54);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c2-14, 15, 16: float() around input() ----------
  shots.push({ id: 'fix', from: 'c2-14', draw(lt, c) {
    const T = c.t, end = c.shot.end, a14 = A('c2-14', 0), p14 = A('c2-14', 1), a15 = A('c2-15', 0), i15 = A('c2-15', 1), f15 = A('c2-15', 2), run = A('c2-16', 0) - 0.1, d16 = A('c2-16', 1);
    let w = sky(T, 'skyH', 0.03, 0) + ground(T, 'gH');
    const wrap = p14 + 0.1, on = T > wrap, PR = 'Weight (kg): 12', ran = T > run;
    const hi = [{ line: 0, a: 9, b: 15, col: C.mint, k: on ? Math.max(env(T, wrap, a15, 0.2, 0.3), env(T, f15, run, 0.3, 0.3)) : 0 }, { line: 0, a: 37, b: 38, col: C.mint, k: on ? Math.max(env(T, wrap, a15, 0.2, 0.3), env(T, f15, run, 0.3, 0.3)) : 0 }, { line: 0, a: 15, b: 37, col: C.orange, k: env(T, i15, f15, 0.3, 0.3) }];
    w += desk(T, a14 - 0.3, { lines: [on ? L_FLT : L_ASK, L_DOSE, L_PRT], hi, bar: ran ? stepSlot(T, [run, run + 1.5, run + 1.9], 0.25) : null, barK: env(T, run, d16 + 1.6, 0.15, 0.4), press: press(T, run),
      rows: [{ s: PR, k: seg(T, run + 0.5, run + 1.2) }, { s: 'Dose: 120.0 mg', k: seg(T, d16 - 0.1, d16 + 0.4), rng: [{ a: 6, b: 11, col: C.mint, k: env(T, d16 + 0.4, end + 1, 0.3, 0.3) }] }] });
    // 14: one function around the other
    const o14 = a15 + 0.1;
    w += shown(T, RX, 400, wrap, o14, `<rect x="-340" y="-180" width="680" height="360" rx="44" fill="#0E5C48" stroke="${C.mint}" stroke-width="7"/>${txt(0, -106, 'float(        )', 58, '#FFFFFF', 800, MONO)}`);
    w += shown(T, RX, 440, a14 + 0.2, o14, machine('input()', 460, C.orange, '#5A3416', 190));
    // 15: from the inside out
    const o15 = run + 0.2;
    w += shown(T, RX, 110, a15 + 0.3, o15, `<rect x="-90" y="-44" width="180" height="88" rx="20" fill="#14113F" stroke="${C.lilac}" stroke-width="4"/>${txt(0, 20, '12', 58, '#E0E4FF', 800, MONO)}`);
    w += shown(T, RX, 162, i15 - 0.1, o15, downArrow(38));
    w += shown(T, RX, 272, i15, o15, put(0, 0, 0.88, machine('input()', 430, C.orange, '#5A3416')));
    w += shown(T, RX, 344, W('c2-15', 1, 'text') - 0.5, o15, downArrow(38));
    w += shown(T, RX, 430, W('c2-15', 1, 'text') - 0.3, o15, put(-60, 0, 1.15, valChip('"12"', C.orange)) + put(150, 0, 1, LEX('text', 44, C.orange)));
    w += shown(T, RX, 482, f15 - 0.1, o15, downArrow(38));
    w += shown(T, RX, 592, f15, o15, put(0, 0, 0.88, machine('float()', 430, C.mint, '#0E5C48')));
    w += shown(T, RX, 664, W('c2-15', 2, 'number') - 0.5, o15, downArrow(38));
    w += shown(T, RX, 750, W('c2-15', 2, 'number') - 0.3, o15, `<rect x="-255" y="-54" width="520" height="108" rx="28" fill="#14113F" opacity="0.9"/>` + put(-90, 0, 1.15, valChip('12.0', C.pink)) + put(120, 0, 1, LEX('number', 44, C.pink)));
    // 16: the right dose
    w += put(RX, 430, 1.45 * Math.min(1, pop(T, run + 0.5, 1.0)), varBox({ name: 'dose', vals: [{ s: '120.0', col: C.mint, k: seg(T, d16, d16 + 0.4) }], glow: env(T, d16 + 0.3, end + 1, 0.3, 0.3), glowCol: C.mint }));
    w += put(RX + 290, 190, 1.4 * Math.min(1.1, pop(T, d16 + 1.6, 0.9)), bigTick(1));
    w += cap(T, RX, 690, d16 + 1.0, end + 1, '12 kg needs 120 mg', C.mint);
    return { world: E.layer(w, camStill(T, a14, end)) };
  } });

  // ---------- c2-17: float or int ----------
  shots.push({ id: 'kinds', from: 'c2-17', draw(lt, c) {
    const T = c.t, s0 = A('c2-17', 0), s1 = A('c2-17', 1), s2 = A('c2-17', 2), end = c.shot.end;
    let w = sky(T, 'skyI', 0.06, 0) + ground(T, 'gI');
    const big = (name, col, inner, lab, g) => `<rect x="-402" y="-312" width="820" height="640" rx="40" fill="#05041A" opacity="0.35"/><rect x="-410" y="-325" width="820" height="640" rx="40" fill="#14113F" stroke="${col}" stroke-width="${f(5 + 6 * g)}"/>${txt(0, -212, name, 92, col, 800, MONO)}${inner}${txt(0, 268, lab, 52, '#FFFFFF', 800, 'Lexend')}`;
    w += shown(T, 510, 430, s0, end + 1, big('float()', C.mint, put(0, 90, 0.95, child('8.5 kg', '#D99A5B', C.mint)), 'things you measure', env(T, s1, s2, 0.3, 0.3)));
    const tabs = Array.from({ length: 6 }, (_, i) => put((i % 3 - 1) * 170, -30 + Math.floor(i / 3) * 130, 1, `<circle cx="3" cy="6" r="48" fill="#05041A" opacity="0.3"/><circle r="48" fill="#FFFFFF" stroke="#B9C3DA" stroke-width="6"/>${txt(0, 18, String(i + 1), 50, '#4F2FB8', 800)}`)).join('');
    w += shown(T, 1410, 430, s2 - 0.1, end + 1, big('int()', C.pink, tabs, 'things you count', env(T, s2, end + 1, 0.3, 0.3)));
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c2-18: the next child ----------
  shots.push({ id: 'next', from: 'c2-18', draw(lt, c) {
    const T = c.t, s0 = A('c2-18', 0), s1 = A('c2-18', 1), s2 = A('c2-18', 2), end = c.shot.end;
    let w = sky(T, 'skyJ', 0.03, 0) + ground(T, 'gJ');
    const run = W('c2-18', 0, 'eight') - 0.6, res = s2 + 0.2, wt = W('c2-18', 0, 'eight');
    w += desk(T, s0 - 0.3, { lines: [L_FLT, L_DOSE, L_PRT], hi: [], bar: T > run ? stepSlot(T, [run, s2 - 0.3, s2], 0.25) : null, barK: env(T, run, res + 1.2, 0.15, 0.4), press: press(T, run),
      rows: [{ s: 'Weight (kg): ' + (T > wt + 0.2 ? '8.5'.slice(0, Math.ceil(3 * seg(T, wt + 0.2, wt + 0.9))) : ''), k: 1, op: seg(T, run + 0.2, run + 0.4), rng: [{ a: 13, b: 16, col: C.cyan, k: env(T, wt + 0.9, end + 1, 0.3, 0.3) }] }, { s: 'Dose: 85.0 mg', k: seg(T, res, res + 0.4), rng: [{ a: 6, b: 10, col: C.mint, k: env(T, res + 0.4, end + 1, 0.3, 0.3) }] }],
      cur: T > run + 0.4 && T < wt + 0.2 ? { row: 0, col: 13 } : null });
    w += shown(T, RX, 480, s0, end + 1, put(0, 0, 1.45, child(T > wt ? '8.5 kg' : '? kg', '#F2A7B8', T > wt ? C.cyan : C.amber)));
    w += cap(T, PX, 720, s1, end + 1, 'Same program, new answer', '#FFFFFF');
    w += put(RX + 330, 300, 1.4 * Math.min(1.1, pop(T, res + 0.8, 0.9)), bigTick(1));
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c2-19: the unit goes in the question ----------
  shots.push({ id: 'unit', from: 'c2-19', draw(lt, c) {
    const T = c.t, s0 = A('c2-19', 0), s1 = A('c2-19', 1), s2 = A('c2-19', 2), end = c.shot.end;
    let w = sky(T, 'skyK', 0.05, 0) + ground(T, 'gK');
    const g = env(T, W('c2-19', 1, 'unit') - 0.2, end + 1, 0.3, 0.3), cw = 88 * CW;
    w += shown(T, 960, 230, s0, end + 1, `${pillBox(1240, 220, C.orange)}<rect x="${f(-22 * cw / 2 + 14 * cw - 4)}" y="-54" width="${f(4 * cw + 8)}" height="104" rx="18" fill="${C.amber}" opacity="${(0.45 * g).toFixed(3)}"/><text x="${f(-22 * cw / 2)}" y="28" font-family="${MONO}" font-weight="800" font-size="88" xml:space="preserve"><tspan fill="${C.cyan}">input</tspan><tspan fill="#E0E4FF">(</tspan><tspan fill="${C.orange}">"Weight (kg): "</tspan><tspan fill="#E0E4FF">)</tspan></text>`);
    const ans = (x, tin, v, ok) => shown(T, x, 570, tin, end + 1, `<rect x="-292" y="-102" width="600" height="224" rx="36" fill="#05041A" opacity="0.35"/><rect x="-300" y="-115" width="600" height="224" rx="36" fill="#14113F" stroke="${ok ? C.mint : RED}" stroke-width="7"/>${txt(-60, 34, v, 104, ok ? C.mint : '#FFB3B3', 800, MONO)}${put(210, -2, 1.3, ok ? bigTick(1) : cross(1))}`);
    w += ans(590, W('c2-19', 2, 'number') - 0.3, '12', true) + ans(1330, W('c2-19', 2, 'nothing') - 0.2, '12 kg', false);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c2-20: exam note ----------
  shots.push({ id: 'exam', from: 'c2-20', draw(lt, c) {
    const T = c.t, s0 = A('c2-20', 0), end = c.shot.end;
    let w = sky(T, 'skyL', 0.05, 0.02) + ground(T, 'gL');
    let g = `<rect x="-712" y="-318" width="1440" height="660" rx="14" fill="#05041A" opacity="0.3"/><rect x="-720" y="-330" width="1440" height="660" rx="14" fill="${C.amber}"/>${txt(-660, -250, 'EXAM NOTE: reading an answer', 44, '#5A3B00', 800, 'Gabarito', 'start')}`;
    [['input(...)', 'str', 'text, always', 1], ['int(input(...))', 'int', 'whole number', 2], ['float(input(...))', 'float', 'decimal number', 3]].forEach(([ex, ty, say, cue], i) => {
      const t0 = A('c2-20', cue), k = seg(T, t0 - 0.1, t0 + 0.35), y = -110 + i * 150;
      if (k > 0) g += `<g opacity="${k.toFixed(3)}" transform="translate(${f((1 - k) * 30)} 0)"><rect x="-670" y="${y - 66}" width="1340" height="124" rx="18" fill="#FFFFFF" opacity="0.35"/>${txt(-630, y + 20, ex, 56, '#2A1A00', 800, MONO, 'start')}${txt(110, y + 20, ty, 60, '#4F2FB8', 800, MONO)}${txt(250, y + 17, say, 48, '#2A1A00', 700, 'Lexend', 'start')}</g>`;
    });
    w += put(960, 480, Math.min(1, pop(T, s0 - 0.2, 1.0)), g);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  // ---------- c2-21: your turn (no answer shown) ----------
  shots.push({ id: 'turn', from: 'c2-21', draw(lt, c) {
    const T = c.t, s0 = A('c2-21', 0), s1 = A('c2-21', 1), s2 = A('c2-21', 2), end = c.shot.end;
    let w = sky(T, 'skyN', 0.04, 0) + ground(T, 'gN');
    w += put(960, 130, 1.1 * Math.min(1.1, pop(T, s0 - 0.1, 0.9)), `<rect x="-190" y="-54" width="380" height="104" rx="52" fill="${C.mint}"/>${txt(0, 18, 'Your turn', 60, '#0B4A3A', 800)}`);
    w += shown(T, 480, 400, s1, end + 1, put(0, 0, 1.1, machine('input()', 460, C.orange, '#5A3416', 220)));
    w += shown(T, 480, 590, W('c2-21', 1, 'nobody') - 0.1, end + 1, LEX('no int(), no float()', 46, C.lilac));
    w += shown(T, 960, 400, W('c2-21', 2, 'star') - 0.4, end + 1, `<circle cx="6" cy="10" r="110" fill="#05041A" opacity="0.35"/><circle r="110" fill="#14113F" stroke="${C.amber}" stroke-width="8"/>${txt(0, 66, '*', 190, C.amber, 800, MONO)}`);
    w += shown(T, 1440, 400, W('c2-21', 2, 'do') - 0.1, end + 1, put(0, 0, 1 + 0.03 * Math.sin(T * 3), `<rect x="-242" y="-108" width="500" height="240" rx="40" fill="#05041A" opacity="0.35"/><rect x="-250" y="-120" width="500" height="240" rx="40" fill="#14113F" stroke="${C.lilac}" stroke-width="7"/>${txt(0, 52, '? ? ?', 140, '#FFFFFF', 800)}`));
    w += cap(T, 960, 770, W('c2-21', 2, 'do') + 0.2, end + 1, 'What will the star do?', '#FFFFFF', 56);
    w += fadeTo(T, end);
    return { world: E.layer(w, camStill(T, s0, end)) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-5/c2'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'bell', 0.35); add(W('c2-01', 1, 'every') - 0.2, 'pop', 0.3); add(W('c2-01', 1, 'kilogram') - 0.3, 'pop', 0.3);
      for (const t of [A('c2-02', 0), A('c2-02', 1), A('c2-02', 1) + 0.5]) add(t, 'pop', 0.3);
      add(A('c2-03', 0) + 0.2, 'key', 0.35); add(W('c2-03', 1, 'shows') - 0.2, 'tap', 0.4); add(W('c2-03', 2, 'prompt') - 0.3, 'title', 0.35);
      for (let i = 0; i < 6; i++) add(A('c2-04', 0) + 0.5 + i, 'tick', 0.16);
      add(W('c2-05', 0, 'twelve'), 'key', 0.4); add(W('c2-05', 0, 'twelve') + 0.3, 'key', 0.4); add(W('c2-05', 0, 'enter') + 0.1, 'tap', 0.45); add(A('c2-05', 1) + 0.85, 'pop', 0.35);
      add(A('c2-06', 0) + 0.6, 'key', 0.35); add(W('c2-06', 1, 'print') - 0.4, 'key', 0.35);
      add(A('c2-08', 0) - 0.3, 'tap', 0.4); add(A('c2-08', 0) + 0.5, 'low', 0.35);
      for (let i = 0; i < 10; i++) add(A('c2-08', 2) + 0.1 + i * 0.22, 'tick', 0.24);
      add(A('c2-10', 0) + 0.6, 'whoosh', 0.3, 0.5); add(A('c2-10', 1) + 0.4, 'pop', 0.3);
      for (const i of [0, 1, 2]) add(A('c2-11', 1) + 1.05 + i * 0.75, 'pop', 0.3);
      for (const t of ['name', 'phone', 'weight']) add(W('c2-12', 2, t), 'key', 0.4);
      for (let i = 0; i < 10; i++) add(A('c2-13', 1) + 0.1 + i * 0.16, 'tick', 0.24);
      add(A('c2-14', 1) + 0.1, 'chime', 0.35);
      add(A('c2-15', 1), 'pop', 0.3); add(A('c2-15', 2), 'pop', 0.3);
      add(A('c2-16', 0) - 0.1, 'tap', 0.4); add(A('c2-16', 1) + 1.6, 'chime', 0.4);
      add(A('c2-17', 2) - 0.1, 'pop', 0.3);
      add(W('c2-18', 0, 'eight') + 0.3, 'key', 0.4); add(A('c2-18', 2) + 1.0, 'chime', 0.35);
      add(W('c2-19', 2, 'number') - 0.3, 'pop', 0.3); add(W('c2-19', 2, 'nothing') - 0.2, 'low', 0.3);
      add(A('c2-20', 0), 'paper', 0.35, 0.5);
      add(A('c2-21', 0), 'chime', 0.4);
      return o;
    },
  };
})();
