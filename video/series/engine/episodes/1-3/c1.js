// Chapter 1.3, Episode 1 "What is a variable?": narrator-led, same look as chapters 1.1 and 1.2 (the art kit below is copied from 1-2/r2.js).
// The 1.1 label typed 250 twice; a variable is a labelled box; = means store (assignment); use it by name; change it; the label rewritten.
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
    const w = BOX_W, h = BOX_H, name = o.name || '';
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

  const L_STR = 'print("Strength  :", 250, "mg")', L_DAY = 'print("Daily dose:", 250 * 3, "mg")';
  const N250 = L_STR.indexOf('250'), D250 = L_DAY.indexOf('250');
  const STORE = 'dose_mg = 500';
  const USE = ['dose_mg = 500', 'print("Dose:", dose_mg, "mg")'];
  const CHANGE = ['dose_mg = 500', 'dose_mg = 650', 'print("Dose:", dose_mg, "mg")'];
  const NEWL = ['strength_mg = 250', 'print("Strength  :", strength_mg, "mg")', 'print("Daily dose:", strength_mg * 3, "mg")'];
  const DM = USE[1].indexOf('dose_mg'), SM = NEWL[1].indexOf('strength_mg');

  // ---------- c1-01 .. c1-02: the 1.1 label, with 250 typed twice ----------
  shots.push({ id: 'label', from: 'c1-01', draw(lt, c) {
    const T = c.t, s0 = A('c1-01', 0), tw = W('c1-01', 1, 'two hundred and fifty'), b2 = A('c1-02', 0), fe = W('c1-02', 1, 'find every'), ch = W('c1-02', 1, 'change each'), ms = A('c1-02', 2), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyL', 0, 0.02) + ground(T, 'gL');
    w += tagPill(400, 110, pop(T, s0 + 0.2, 0.9), 'Lesson 1.1 · Episode 8', '#2B2470', C.lilac, 30);
    const flipped = T > fe + 0.5;
    const lines = [flipped ? L_STR.replace('250', '500') : L_STR, L_DAY];
    const glow = env(T, tw - 0.1, b2 + 0.3, 0.2, 0.3);
    const hi = [{ line: 0, a: N250, b: N250 + 3, col: flipped ? C.mint : C.amber, k: flipped ? 1 : glow }, { line: 1, a: D250, b: D250 + 3, col: T > ch + 0.3 ? RED : C.amber, k: T > ch + 0.3 ? 1 : glow }];
    const px = 700, py = 380, ps = 1.05;
    w += put(px, py, ps * Math.min(1, pop(T, s0 - 0.2, 1.0)), codePanel(T, { lines, title: 'label.py', hi, red: [0, seg(T, ms, ms + 0.4)] }));
    // the prescription changes
    const rk = pop(T, b2, 1.0);
    if (rk > 0) w += put(1560, 360, Math.min(1, rk) * 0.9, card(460, 280, 'Rx', C.pink, ['Amoxicillin', 'Strength: 500 mg', 'was 250 mg'], 56, 'Gabarito'));
    // run it: the daily dose is wrong
    if (T > ms - 0.1) {
      const rows = [{ s: 'Strength  : 500 mg', k: seg(T, ms - 0.1, ms + 0.2) }, { s: 'Daily dose: 750 mg', col: '#FFD9D9', k: seg(T, ms + 0.2, ms + 0.5), rng: [{ a: 12, b: 15, col: RED, k: seg(T, ms + 0.6, ms + 0.9) }] }];
      w += put(px, py + odY(2, 2) * ps, ps * Math.min(1, pop(T, ms - 0.2, 0.9)), outPanelE(T, rows, 2, seg(T, ms + 0.5, ms + 0.8)));
      w += shown(T, 1560, 660, ms + 0.6, end + 1, `${put(-150, 0, 1, cross(1))}${txt(-90, 14, 'Label wrong', 44, RED, 800, 'Gabarito', 'start')}`);
      w += shown(T, 1560, 740, ms + 1.0, end + 1, txt(0, 10, 'should be 1500 mg', 30, '#E0E4FF', 600, 'Lexend'));
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c1-03 .. c1-04: a shelf of labelled boxes; the new word ----------
  shots.push({ id: 'shelf', from: 'c1-03', draw(lt, c) {
    const T = c.t, s3 = A('c1-03', 0), lab = A('c1-03', 1), hold = W('c1-03', 2, 'box holds'), s4 = A('c1-04', 0), vv = W('c1-04', 1, 'variables'), end = c.shot.end;
    const cam = camStill(T, s3, end);
    let w = sky(T, 'skyS', 0.02, 0) + ground(T, 'gS');
    const sk = pop(T, s3 - 0.1, 1.0), so = 1 - seg(T, s4, s4 + 0.6);
    const m0v = seg(T, s4 + 0.1, s4 + 1.0), mv = m0v * m0v * (3 - 2 * m0v);
    if (sk > 0 && so > 0) w += `<g opacity="${so.toFixed(3)}">${put(960, 470, Math.min(1, sk), shelf(T, { lab: env(T, lab, hold, 0.2, 0.4), hold: env(T, hold, s4, 0.3, 0.3), gone: T > s4 + 0.1 }))}</g>`;
    if (T > s4 + 0.1) {
      // the middle box leaves the shelf and comes forward
      const x = 960 + (640 - 960) * mv, y = 470 + 150 - BOX_H / 2 * 0.95 + (560 - (470 + 150 - BOX_H / 2 * 0.95)) * mv, sc = 0.95 + 0.35 * mv;
      w += put(x, y, sc, varBox({ name: 'Amoxicillin', vals: [{ s: '250 mg', col: C.orange, k: 1, dy: -20 * seg(T, vv, vv + 0.4) }] }));
      const nk = pop(T, s4 + 1.2, 0.9), vk = pop(T, s4 + 1.7, 0.9);
      if (nk > 0) w += `${put(250, 600, Math.min(1.1, nk), chip('name', C.lilac, '#2B2470', 40, 'Lexend'))}<path d="M320,600 L${f(640 - 150)},${f(600)}" stroke="${C.lilac}" stroke-width="5" stroke-linecap="round" opacity="${E.clamp(nk).toFixed(3)}"/>`;
      if (vk > 0) w += `${put(250, 360, Math.min(1.1, vk), chip('value', C.orange, '#3A1E00', 40, 'Lexend'))}<path d="M330,360 Q420,360 ${f(640 - 170)},${f(560 - 1.3 * (BOX_H / 2 + 26))}" fill="none" stroke="${C.orange}" stroke-width="5" stroke-linecap="round" opacity="${E.clamp(vk).toFixed(3)}"/>`;
      w += newWordBlock(T, 'VARIABLE', ['a labelled box', 'that stores a value'], vv - 0.1, end + 1, 1450);
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c1-05 .. c1-08: dose_mg = 500 makes a box; = means store; assignment ----------
  shots.push({ id: 'make', from: 'c1-05', draw(lt, c) {
    const T = c.t, s5 = A('c1-05', 0), dh = W('c1-05', 0, 'dose underscore'), fh = W('c1-05', 0, 'five hundred'), s6 = A('c1-06', 0), wr = W('c1-06', 0, 'writes'), pu = W('c1-06', 0, 'puts');
    const st = W('c1-07', 0, 'as store'), st2 = A('c1-07', 1), m0 = A('c1-08', 0), py = A('c1-08', 1), asg = A('c1-08', 2), end = c.shot.end;
    const cam = camStill(T, s5, end);
    let w = sky(T, 'skyM', 0, 0) + ground(T, 'gM');
    const px = 960, py0 = 230, ps = 1.0;
    const typed = Math.floor(STORE.length * seg(T, dh - 0.1, fh + 0.5));
    const eq = env(T, st - 0.3, end + 1, 0.3, 0.3);
    w += put(px, py0, Math.min(1, pop(T, s5 - 0.2, 1.0)), codePanel(T, { lines: [STORE], typed, title: 'program.py', hi: [{ line: 0, a: 8, b: 9, col: C.amber, k: eq }] }));
    if (T < s6 + 0.2 && typed < STORE.length) { const [x, y] = codePt(px, py0, ps, 1, 0, typed); w += cursorAt(T, x + 4, y + 24); }
    // the box appears, the name flies to the label, 500 drops in
    const bx = 960, by = 640, bs = 1.1;
    const lk = seg(T, wr + 0.5, wr + 0.9), vf = seg(T, pu - 0.1, pu + 0.8), drop = seg(T, pu + 0.6, pu + 1.0);
    const bk = pop(T, s6, 1.0);
    if (bk > 0) w += put(bx, by, bs * Math.min(1, bk), varBox({ name: 'dose_mg', labelK: lk, vals: [{ s: '500', col: C.pink, k: vf >= 1 ? 1 : 0, dy: -200 * (1 - drop) }], glow: env(T, st2, st2 + 2.0, 0.3, 0.5) }));
    const [nx, ny] = codePt(px, py0, ps, 1, 0, 3.5), [vx, vy] = codePt(px, py0, ps, 1, 0, 11.5);
    w += fly(nx, ny, bx, by + 6 * bs, seg(T, wr, wr + 0.6), chip('dose_mg', '#FFFDF6', '#2B2470', 36));
    w += fly(vx, vy, bx, by - bs * (BOX_H / 2 + 6) - 200, vf, valChip('500', C.pink), 80);
    // = means store
    w += tagPill(px + colX(8.5), 352, pop(T, st - 0.1, 0.9) * (1 - seg(T, m0 - 0.3, m0)), 'store', C.amber, '#2A1A00', 34);
    const ak = seg(T, st2, st2 + 0.8);
    if (ak > 0) {
      const x0 = px + colX(11.5), x1 = px + colX(3.5), y = 200;
      w += `<path d="M${f(x0)},${f(y)} Q${f((x0 + x1) / 2)},${f(y - 50)} ${f(x1)},${f(y)}" fill="none" stroke="${C.amber}" stroke-width="6" stroke-linecap="round" stroke-dasharray="500" stroke-dashoffset="${f(500 * (1 - ak))}"/>`;
      if (ak > 0.9) w += `<path d="M${f(x1 + 4)},${f(y - 22)} L${f(x1)},${f(y)} L${f(x1 + 22)},${f(y - 8)}" fill="none" stroke="${C.amber}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>`;
    }
    // maths vs Python
    const sk = pop(T, m0, 1.0);
    if (sk > 0) {
      const grey = seg(T, py, py + 0.5);
      w += put(380, 680, Math.min(1, sk) * 0.95, slate(1 - 0.55 * grey) + (grey > 0 ? put(190, -120, Math.min(1.1, pop(T, py + 0.2, 0.9)), cross(1)) : ''));
    }
    const rk = pop(T, py + 0.1, 1.0);
    if (rk > 0) {
      let g = `<rect x="-262" y="-126" width="540" height="260" rx="26" fill="#05041A" opacity="0.35"/><rect x="-270" y="-140" width="540" height="260" rx="26" fill="#14113F" stroke="${C.amber}" stroke-width="4"/>`;
      g += txt(-230, -90, 'In Python', 28, C.amber, 700, 'Lexend', 'start');
      g += `<text x="0" y="0" text-anchor="middle" font-family="${MONO}" font-weight="800" font-size="50" xml:space="preserve"><tspan fill="${C.lilac}">dose_mg</tspan><tspan fill="${C.amber}"> ← </tspan><tspan fill="${C.pink}">500</tspan></text>`;
      g += txt(0, 76, 'store the right in the left', 28, '#E0E4FF', 600, 'Lexend');
      w += put(1530, 680, Math.min(1, rk) * 0.95, g);
    }
    if (T > asg - 0.4) {
      w += newWord(1530, 860, pop(T, asg - 0.3, 0.9));
      w += bigWord(T, 'ASSIGNMENT', 1530, 960, 58, asg, 0.03);
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c1-09 .. c1-12: use it by name; change it ----------
  shots.push({ id: 'use', from: 'c1-09', draw(lt, c) {
    const T = c.t, s9 = A('c1-09', 0), lk = W('c1-09', 1, 'looks inside'), ps9 = W('c1-09', 1, 'print shows'), nl = A('c1-10', 1), s11 = A('c1-11', 0), s11b = A('c1-11', 1), s12 = A('c1-12', 0), fi = W('c1-12', 0, 'finds'), end = c.shot.end;
    const cam = camStill(T, s9, end);
    let w = sky(T, 'skyU', 0.03, 0) + ground(T, 'gU');
    const px = 620, py = 270, ps = 0.95;
    const three = T > nl;
    const lines = three ? CHANGE : USE, n = lines.length, pl = n - 1;
    const typed = three ? 1e9 : USE[0].length + 1 + Math.floor(USE[1].length * seg(T, s9 + 0.2, s9 + 1.5));
    let bar = null, barK = 0;
    if (!three) { if (T > lk - 0.9) { bar = T > lk - 0.3 ? 1 : 0; barK = env(T, lk - 0.9, ps9 + 1.6, 0.15, 0.3); } }
    else if (T > s12) { bar = stepSlot(T, [s12, s12 + 0.5, s12 + 1.0]); barK = env(T, s12, end + 1, 0.15, 0.3); bar = Math.round(bar); }
    const hi = three ? [{ line: 1, a: 10, b: 13, col: C.mint, k: env(T, nl, s12, 0.2, 0.4) }] : [];
    w += put(px, py, ps * Math.min(1, pop(T, s9 - 0.2, 1.0)), codePanel(T, { lines, typed, title: 'program.py', bar, barK, hi }));
    // the box on the right
    const bx = 1480, by = 560;
    const out500 = seg(T, s11, s11 + 0.8), in650 = seg(T, s11b - 0.3, s11b + 0.3);
    const hover = three ? pop(T, nl + 0.2, 0.9) : 0;
    const vals = [{ s: '500', col: C.pink, k: 1 - out500, dy: -180 * out500 }, { s: '650', col: C.mint, k: Math.min(1, hover), dy: -170 * (1 - in650) }];
    w += put(bx, by, 1.0, varBox({ name: 'dose_mg', vals }));
    // print looks inside the box
    const src = (ln) => codePt(px, py, ps, n, ln, DM + 3.5);
    const top = [bx, by - BOX_H / 2 - 40];
    if (!three) { const [x, y] = src(pl); w += `<g opacity="${(1 - seg(T, ps9 + 1.2, ps9 + 1.6)).toFixed(3)}">${beam(x, y - 30, top[0], top[1], seg(T, lk, lk + 0.6))}</g>`; }
    else if (T > s12 + 1.0) { const [x, y] = src(pl); w += `<g opacity="${(1 - seg(T, end - 0.6, end)).toFixed(3)}">${beam(x, y - 30, top[0], top[1], seg(T, s12 + 1.1, s12 + 1.6))}</g>`; }
    // output
    const rows = three ? [{ s: 'Dose: 650 mg', k: seg(T, fi - 0.2, fi + 0.2), rng: [{ a: 6, b: 9, col: C.mint, k: seg(T, fi + 0.3, fi + 0.6) }] }] : [{ s: 'Dose: 500 mg', k: seg(T, ps9, ps9 + 0.3), rng: [{ a: 6, b: 9, col: C.pink, k: seg(T, ps9 + 0.4, ps9 + 0.7) }] }];
    if (T > (three ? s12 : lk)) w += put(px, py + odY(n, 1) * ps, ps * Math.min(1, pop(T, three ? s12 + 0.8 : ps9 - 0.3, 0.9)), outPanelE(T, rows, 1));
    w += tagPill(bx, 860, pop(T, s11b + 0.2, 0.9), 'holds only the newest value', '#2B2470', C.mint, 30);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c1-13: the label, rewritten with a variable ----------
  shots.push({ id: 'label2', from: 'c1-13', draw(lt, c) {
    const T = c.t, s13 = A('c1-13', 0), kp = A('c1-13', 1), sg = W('c1-13', 2, 'single line'), end = c.shot.end;
    const cam = camStill(T, s13, end);
    let w = sky(T, 'skyB', 0.02, 0) + ground(T, 'gB');
    const px = 620, py = 270, ps = 0.95, n = 3;
    const fl = T > sg - 0.3;
    const lines = [fl ? 'strength_mg = 500' : NEWL[0], NEWL[1], NEWL[2]];
    const lk = env(T, kp + 0.3, end + 1, 0.3, 0.3);
    const hi = [{ line: 1, a: SM, b: SM + 11, col: fl ? C.mint : C.lilac, k: lk }, { line: 2, a: SM, b: SM + 11, col: fl ? C.mint : C.lilac, k: lk }, { line: 0, a: 14, b: 17, col: C.amber, k: fl ? 1 : 0 }];
    w += put(px, py, ps * Math.min(1, pop(T, s13 - 0.2, 1.0)), codePanel(T, { lines, title: 'label.py', hi }));
    const bx = 1480, by = 560, ch = seg(T, sg - 0.3, sg + 0.4);
    w += put(bx, by, Math.min(1, pop(T, s13 + 0.3, 1.0)), varBox({ name: 'strength_mg', vals: [{ s: '250', col: C.orange, k: 1 - ch, dy: -150 * ch }, { s: '500', col: C.mint, k: ch, dy: -150 * (1 - ch) }], glow: fl ? 0.8 : 0, glowCol: C.mint }));
    // link lines from every use to the box
    [1, 2].forEach((ln, j) => {
      const y = codePt(px, py, ps, n, ln, 0)[1], x = px + ps * TW / 2 - 10;
      const k = seg(T, kp + 0.3 + j * 0.25, kp + 0.8 + j * 0.25);
      if (k > 0) w += `<path d="M${f(x)},${f(y)} L${f(x + (bx - BOX_W / 2 - x - 20) * k)},${f(y + (by - y) * k)}" stroke="${fl ? C.mint : C.lilac}" stroke-width="5" stroke-dasharray="4 12" stroke-linecap="round"/>`;
    });
    if (fl) {
      const rows = [{ s: 'Strength  : 500 mg', col: C.mint, k: seg(T, sg + 0.6, sg + 0.9) }, { s: 'Daily dose: 1500 mg', col: C.mint, k: seg(T, sg + 0.9, sg + 1.2) }];
      w += put(px, py + odY(n, 2) * ps, ps * Math.min(1, pop(T, sg + 0.4, 0.9)), outPanelE(T, rows, 2));
      w += shown(T, px + 440, py + odY(n, 2) * ps, sg + 1.4, end + 1, bigTick(1));
      w += tagPill(bx, 860, pop(T, sg + 0.2, 0.9), 'one change, every use', '#2B2470', C.mint, 30);
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c1-14: exam note ----------
  shots.push({ id: 'exam', from: 'c1-14', draw(lt, c) {
    const T = c.t, s14 = A('c1-14', 0), e2 = A('c1-14', 1), end = c.shot.end;
    const cam = camStill(T, s14, end);
    let w = sky(T, 'skyE', 0.05, 0.02) + ground(T, 'gE');
    const ks = [seg(T, s14 + 0.4, s14 + 0.8), seg(T, s14 + 1.6, s14 + 2.0), seg(T, e2, e2 + 0.4)];
    w += put(960, 420, 1.1 * Math.min(1, pop(T, s14 - 0.2, 1.0)), sticky(['Variable: a named place in memory', 'that stores a value.', `${mono('dose_mg = 500')}   = means store`], ks, 560));
    w += put(960, 850, 0.7 * Math.min(1, pop(T, e2 - 0.2, 1.0)), varBox({ name: 'dose_mg', vals: [{ s: '500', col: C.pink, k: 1 }] }));
    return { world: E.layer(w, cam) };
  } });

  // ---------- c1-15: next, good names ----------
  shots.push({ id: 'next', from: 'c1-15', draw(lt, c) {
    const T = c.t, s15 = A('c1-15', 0), wh = A('c1-15', 1), end = c.shot.end;
    const cam = camStill(T, s15, end);
    let w = sky(T, 'skyN', 0.04, 0) + ground(T, 'gN');
    w += put(960, 400, 0.72 * Math.min(1, pop(T, s15 - 0.2, 1.0)), shelf(T, {}));
    w += put(960, 730, Math.min(1, pop(T, s15 + 0.6, 1.0)), `<rect x="-170" y="-40" width="340" height="80" rx="12" fill="#FFFDF6" stroke="${C.amber}" stroke-width="4" stroke-dasharray="12 10"/>${txt(0, 14, 'a good name?', 34, '#2B2470', 800, 'Lexend')}`);
    w += shown(T, 640, 870, wh, end + 1, chip('patient_weight', '#14113F', C.mint, 44));
    w += shown(T, 640, 965, wh + 0.4, end + 1, bigTick(1));
    w += shown(T, 1280, 870, wh + 0.7, end + 1, chip('patient weight', '#14113F', RED, 44));
    w += shown(T, 1280, 965, wh + 1.1, end + 1, `<circle r="40" fill="${RED}"/>${txt(0, 18, '?', 54, '#2A0000', 800)}`);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-3/c1'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(W('c1-02', 1, 'find every') + 0.5, 'tap', 0.4);
      add(A('c1-02', 2) + 0.6, 'low', 0.35);
      add(A('c1-03', 0), 'pop', 0.35);
      add(W('c1-04', 1, 'variables'), 'chime', 0.35);
      add(A('c1-06', 0), 'pop', 0.4);
      add(W('c1-06', 0, 'puts') + 0.9, 'tap', 0.45);
      add(A('c1-08', 1) + 0.2, 'low', 0.25);
      add(A('c1-08', 2), 'chime', 0.35);
      add(W('c1-09', 1, 'print shows'), 'tick', 0.3);
      add(A('c1-11', 1), 'tap', 0.4);
      add(W('c1-12', 0, 'finds'), 'tick', 0.3);
      add(W('c1-13', 2, 'single line') + 1.4, 'chime', 0.4);
      add(A('c1-14', 0), 'paper', 0.35, 0.5);
      add(A('c1-15', 1), 'pop', 0.35);
      return o;
    },
  };
})();
