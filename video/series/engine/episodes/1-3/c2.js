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


  // ---------- Episode 2: the code the panels show (the same lines the episode source runs) ----------
  const CODE2 = {
    NUM: '2nd_dose = 250',
    SPACE: 'patient weight = 52',
    HYPHEN: 'dose-mg = 500',
    CASE: 'weight = 52\nWeight = 60\nprint(weight, Weight)',
    CASE_ERR: 'weight = 52\nprint(Weight)',
    KEYWORD: 'True = 5',
  };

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
  // the naming rules board; fill[i] 0..1 writes row i and ticks it; cur = the row being taught
  const RULES = ['letters, numbers, _', 'no number first', 'no spaces', 'case-sensitive', 'no keywords'];
  function rulesBoard(fill, cur = -1) {
    const w = 600, h = 520;
    let s = `<rect x="${-w / 2 + 8}" y="${-h / 2 + 12}" width="${w}" height="${h}" rx="30" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="30" fill="#14113F" stroke="${C.lilac}" stroke-width="4"/>`;
    s += txt(-w / 2 + 40, -h / 2 + 66, 'Naming rules', 40, C.lilac, 800, 'Gabarito', 'start');
    RULES.forEach((t, i) => {
      const y = -h / 2 + 140 + i * 78, k = E.clamp(fill[i] || 0);
      if (i === cur && k > 0) s += `<rect x="${-w / 2 + 18}" y="${y - 34}" width="${w - 36}" height="66" rx="14" fill="${C.amber}" opacity="0.16"/>`;
      s += `<circle cx="${-w / 2 + 62}" cy="${y}" r="22" fill="${k > 0 ? C.mint : '#2B2470'}"/>`;
      s += k > 0.6 ? `<path d="M${-w / 2 + 51},${y + 1} L${-w / 2 + 59},${y + 9} L${-w / 2 + 74},${y - 8}" fill="none" stroke="#0B4A3A" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>` : txt(-w / 2 + 62, y + 9, String(i + 1), 24, '#8B87F5', 800);
      if (k > 0) s += `<text x="${-w / 2 + 104}" y="${y + 12}" font-family="Lexend" font-weight="700" font-size="34" fill="#FFFFFF" opacity="${k.toFixed(3)}">${E.esc(t.slice(0, Math.ceil(t.length * k)))}</text>`;
      else s += `<rect x="${-w / 2 + 104}" y="${y - 6}" width="${[300, 260, 200, 240, 220][i]}" height="12" rx="6" fill="#2B2470"/>`;
    });
    return s;
  }
  // a code chip: a dark tile with a short line of code and a tick or cross
  const codeChip = (s, col, mark) => { const wd = s.length * 40 * CW + 120; return `<rect x="${f(-wd / 2)}" y="-40" width="${f(wd)}" height="80" rx="18" fill="#14113F" stroke="${col}" stroke-width="4"/><text x="${f(-wd / 2 + 30)}" y="14" font-family="${MONO}" font-weight="700" font-size="40" xml:space="preserve">${spans(s)}</text>${put(wd / 2 - 46, 0, 0.62, mark)}`; };
  const lock = `<rect x="-14" y="-4" width="28" height="22" rx="5" fill="${C.amber}"/><path d="M-8,-4 L-8,-12 Q-8,-22 0,-22 Q8,-22 8,-12 L8,-4" fill="none" stroke="${C.amber}" stroke-width="5"/>`;

  const ERR_NUM = ['  File "program.py", line 1', '    2nd_dose = 250', '    ^', 'SyntaxError: invalid decimal literal'];
  const ERR_SPACE = ['  File "program.py", line 1', '    patient weight = 52', '            ^^^^^^', 'SyntaxError: invalid syntax'];
  // Python prints the hyphen message on one line; it is wrapped here to stay readable on a phone
  const ERR_HYPHEN = ['  File "program.py", line 1', '    dose-mg = 500', '    ^^^^^^^', 'SyntaxError: cannot assign to expression here.', "Maybe you meant '==' instead of '='?"];
  const ERR_CASE = ['Traceback (most recent call last):', '  File "program.py", line 2, in <module>', '    print(Weight)', '          ^^^^^^', "NameError: name 'Weight' is not defined.", "Did you mean: 'weight'?"]; // one line in Python; wrapped to stay readable
  const ERR_KEY = ['  File "program.py", line 1', '    True = 5', '    ^^^^', 'SyntaxError: cannot assign to True'];

  // ---------- c2-01 .. c2-02: the Episode 1 box; what can a label say? ----------
  shots.push({ id: 'open', from: 'c2-01', draw(lt, c) {
    const T = c.t, s0 = A('c2-01', 0), q = A('c2-01', 1), b2 = A('c2-02', 0), br = A('c2-02', 1), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyO', 0, 0.02) + ground(T, 'gO');
    w += tagPill(400, 110, pop(T, s0 + 0.2, 0.9), 'Episode 1', '#2B2470', C.lilac, 30);
    const slide = seg(T, b2, b2 + 0.8), sm = slide * slide * (3 - 2 * slide);
    w += put(760 - 260 * sm, 560, 1.15 - 0.15 * sm, varBox({ name: 'dose_mg', vals: [{ s: '500', col: C.pink, k: 1 }] }));
    // a blank label with a blinking cursor
    const lk = pop(T, q - 0.2, 0.9), lo = 1 - seg(T, b2, b2 + 0.5);
    if (lk > 0 && lo > 0) w += `<g opacity="${lo.toFixed(3)}">${put(1260, 560, Math.min(1.1, lk), `<rect x="-200" y="-44" width="400" height="88" rx="14" fill="#FFFDF6" stroke="${C.amber}" stroke-width="5" stroke-dasharray="14 10"/>${txt(0, 14, '?', 46, '#B9A77A', 800)}`)}${cursorAt(T, 1260 - 170, 560 + 20)}</g>`;
    // the rules board rises with empty rows
    const rk = pop(T, b2 + 0.4, 1.0);
    if (rk > 0) w += put(1500, 470, Math.min(1, rk), rulesBoard([0, 0, 0, 0, 0]));
    // break one, and the program stops
    if (T > br) {
      w += shown(T, 500, 880, br + 0.1, end + 1, codeChip('2nd_dose = 250', RED, cross(1)));
      w += shown(T, 1500, 880, br + 0.6, end + 1, txt(0, 12, 'stops before any line runs', 34, RED, 800, 'Lexend'));
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c2-03 .. c2-10: the five rules, each with Python's real message ----------
  shots.push({ id: 'rules', from: 'c2-03', draw(lt, c) {
    const T = c.t, end = c.shot.end;
    const b = (i, k = 0) => A(`c2-${String(i).padStart(2, '0')}`, k);
    const s3 = b(3), s4 = b(4), s5 = b(5), s6 = b(6), s7 = b(7), fx7 = b(7, 1), s8 = b(8), s9 = b(9), s10 = b(10), kw = W('c2-10', 1, 'keywords');
    const cam = camStill(T, s3, end);
    let w = sky(T, 'skyR', 0.02, 0) + ground(T, 'gR');
    const fill = [seg(T, s3 + 0.3, s3 + 1.0), seg(T, s4 + 0.3, s4 + 1.0), seg(T, s6 + 0.3, s6 + 1.0), seg(T, s8 + 0.3, s8 + 1.0), seg(T, kw, kw + 0.7)];
    const cur = T >= s10 ? 4 : T >= s8 ? 3 : T >= s7 ? 0 : T >= s6 ? 2 : T >= s4 ? 1 : 0; // a hyphen breaks rule one
    w += put(1500, 470, 1, rulesBoard(fill, cur));
    const PX = 640, CY = 250, ps = 0.9;
    const inn = (t0, t1) => (T >= t0 && T < t1);
    const fadeOf = (t1) => 1 - seg(T, t1 - 0.35, t1);
    // rule 1: good names
    if (inn(s3, s4)) {
      const us = W('c2-03', 1, 'underscore joins');
      ['dose_mg', 'patient2', 'weight_kg'].forEach((nm, i) => {
        const y = 300 + i * 150;
        w += `<g opacity="${fadeOf(s4).toFixed(3)}">${shown(T, PX, y, s3 + 0.6 + i * 0.35, end + 1, `${chip(nm, '#14113F', C.mint, 56)}${put(nm.length * 56 * CW / 2 + 70, -8, 0.8, bigTick(1))}`)}</g>`;
        const at = nm.indexOf('_');
        if (at >= 0 && T > us) { const x = PX - nm.length * 56 * CW / 2 + (at + 0.5) * 56 * CW; w += `<g opacity="${fadeOf(s4).toFixed(3)}"><rect x="${f(x - 20)}" y="${f(y - 50)}" width="40" height="76" rx="10" fill="${C.amber}" opacity="${(0.45 * env(T, us, s4, 0.3, 0.3)).toFixed(3)}"/></g>`; }
      });
    }
    // an error scene: the bad line in red, Python's real message, then the fix
    function scene(t0, t1, lines, err, o = {}) {
      if (!inn(t0, t1)) return '';
      const n = lines.length, op = fadeOf(t1);
      let g = put(PX, CY, ps * Math.min(1, pop(T, t0 - 0.1, 1.0)), codePanel(T, { lines, title: 'program.py', red: lines.map((_, i) => (o.redAll || i === n - 1 ? seg(T, t0 + 0.3, t0 + 0.7) : 0)), hi: o.hi || [], tags: o.tags || [] }));
      if (err) {
        const ew = errW(err), es = Math.min(1.3, 1060 / ew), ey = CY + panelH(n) * ps / 2 + 30 + (70 + err.length * ELH2) * es / 2;
        g += put(PX, ey, es * Math.min(1, pop(T, t0 + 0.6, 0.9)), errBox(err, err.map((_, i) => seg(T, t0 + 0.7 + i * 0.22, t0 + 1.0 + i * 0.22)), { hl: seg(T, t0 + 1.9, t0 + 2.4), errFrom: o.errFrom }));
      }
      if (o.fix) g += shown(T, PX, 860, o.fixAt, end + 1, codeChip(o.fix, C.mint, bigTick(1)));
      return `<g opacity="${op.toFixed(3)}">${g}</g>`;
    }
    w += scene(s4, s6, [CODE2.NUM], ERR_NUM, { fix: 'dose_2 = 250', fixAt: s5 + 0.2 });
    w += scene(s6, s7, [CODE2.SPACE], ERR_SPACE, { fix: 'patient_weight = 52', fixAt: s7 - 1.6 });
    w += scene(s7, s8, [CODE2.HYPHEN], ERR_HYPHEN, { errFrom: 3, fix: 'dose_mg = 500', fixAt: fx7, hi: [{ line: 0, a: 4, b: 5, col: RED, k: env(T, W('c2-07', 0, 'minus') - 0.3, s8, 0.2, 0.3) }], tags: [{ line: 0, text: '- means minus', k: pop(T, W('c2-07', 0, 'minus') - 0.2, 0.9) }] });
    // case-sensitive: two boxes, then the NameError
    if (inn(s8, s9)) {
      const op = fadeOf(s9), cl = CODE2.CASE.split('\n');
      let g = put(PX, CY, ps * Math.min(1, pop(T, s8 - 0.1, 1.0)), codePanel(T, { lines: cl, title: 'program.py', hi: [{ line: 1, a: 0, b: 1, col: C.amber, k: env(T, W('c2-08', 0, 'capital W'), s9, 0.2, 0.3) }] }));
      const oy = CY + odY(3, 1) * ps;
      g += put(PX, oy, ps * Math.min(1, pop(T, s8 + 0.6, 0.9)), outPanelE(T, [{ s: '52 60', k: seg(T, s8 + 0.8, s8 + 1.0) }], 1));
      const tw = W('c2-08', 0, 'two different');
      g += put(PX - 230, 810, 0.72 * Math.min(1, pop(T, tw - 0.6, 1.0)), varBox({ name: 'weight', vals: [{ s: '52', col: C.pink, k: 1 }] }));
      g += put(PX + 230, 810, 0.72 * Math.min(1, pop(T, tw - 0.2, 1.0)), varBox({ name: 'Weight', vals: [{ s: '60', col: C.cyan, k: 1 }], glow: env(T, tw, s9, 0.3, 0.3) }));
      w += `<g opacity="${op.toFixed(3)}">${g}</g>`;
    }
    w += scene(s9, s10, CODE2.CASE_ERR.split('\n'), ERR_CASE, { errFrom: 4, hi: [{ line: 1, a: 6, b: 7, col: C.amber, k: env(T, s9 + 0.4, s10, 0.3, 0.3) }] });
    // keywords: locked words, then True = 5
    if (inn(s10, end + 1)) {
      ['True', 'if', 'for'].forEach((k, i) => { w += shown(T, 240 + i * 200, 110, W('c2-10', 0, ['True', 'if', 'for'][i]) - 0.1, end + 1, `${chip(k, '#2B2470', C.amber, 40)}${put(k.length * 40 * CW / 2 + 34, -4, 1, lock)}`); });
      if (T > kw - 0.4) w += put(900, 110, Math.min(1.1, pop(T, kw - 0.3, 0.9)), `${put(0, 0, 0.8, `<rect x="-120" y="-34" width="240" height="64" rx="32" fill="${C.mint}"/>${txt(0, 10, 'New word', 32, '#0B4A3A', 800)}`)}${txt(120, 14, 'keyword', 44, '#FFFFFF', 800, 'Gabarito', 'start')}`);
      const t0 = s10 + 0.2;
      let g = put(PX, CY + 90, ps * Math.min(1, pop(T, t0, 1.0)), codePanel(T, { lines: [CODE2.KEYWORD], title: 'program.py', red: [seg(T, t0 + 0.3, t0 + 0.7)] }));
      const ew = errW(ERR_KEY), ey = CY + 90 + panelH(1) * ps / 2 + 30 + (70 + ERR_KEY.length * ELH2) / 2;
      g += put(PX, ey + 60, 1.3 * Math.min(1, pop(T, t0 + 0.6, 0.9)), errBox(ERR_KEY, ERR_KEY.map((_, i) => seg(T, t0 + 0.7 + i * 0.22, t0 + 1.0 + i * 0.22)), { hl: seg(T, t0 + 1.9, t0 + 2.4) }));
      w += `<g opacity="${(1 - seg(T, end - 0.35, end)).toFixed(3)}">${g}</g>`;
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c2-11 .. c2-13: good names say what is inside ----------
  shots.push({ id: 'habit', from: 'c2-11', draw(lt, c) {
    const T = c.t, s11 = A('c2-11', 0), gh = A('c2-11', 1), s12 = A('c2-12', 0), wk = A('c2-12', 1), s13 = A('c2-13', 0), end = c.shot.end;
    const cam = camStill(T, s11, end);
    let w = sky(T, 'skyH', 0.03, 0) + ground(T, 'gH');
    const bo = seg(T, s11 + 0.8, s11 + 1.6);
    if (bo < 1) w += `<g opacity="${(1 - bo).toFixed(3)}">${put(1500 + 300 * bo, 470, 1, rulesBoard([1, 1, 1, 1, 1]))}</g>`;
    w += shown(T, 960, 150, s11, s11 + 1.6, chip('All five rules', C.mint, '#0B4A3A', 40, 'Lexend'));
    const k1 = pop(T, gh, 1.0), k2 = pop(T, gh + 0.4, 1.0);
    w += put(560, 540, Math.min(1, k1), varBox({ name: 'x', vals: [{ s: '52.5', col: C.orange, k: 1 }] }));
    w += put(1300, 540, Math.min(1, k2), varBox({ name: 'patient_weight_kg', vals: [{ s: '52.5', col: C.orange, k: 1 }], glow: env(T, wk, end + 1, 0.3, 0.3), glowCol: C.mint }));
    w += shown(T, 560, 330, s12 + 0.2, end + 1, `<circle r="40" fill="#5B5880"/>${txt(0, 18, '?', 54, '#E0E4FF', 800)}`);
    w += shown(T, 1300, 330, wk + 0.2, end + 1, bigTick(1));
    if (T > s13) {
      w += tagPill(960, 800, pop(T, s13, 0.9), 'small letters + underscores', C.mint, '#0B4A3A', 36);
      ['dose_mg', 'patient_weight_kg', 'in_stock'].forEach((nm, i) => { w += shown(T, 480 + i * 480, 920, s13 + 0.8 + i * 0.3, end + 1, chip(nm, '#14113F', C.mint, 40)); });
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c2-14: exam note ----------
  shots.push({ id: 'exam', from: 'c2-14', draw(lt, c) {
    const T = c.t, s14 = A('c2-14', 0), end = c.shot.end;
    const t = [A('c2-14', 1), 0, A('c2-14', 2), W('c2-14', 2, 'no spaces'), W('c2-14', 2, 'no keywords'), A('c2-14', 3)];
    const cam = camStill(T, s14, end);
    let w = sky(T, 'skyE', 0.05, 0.02) + ground(T, 'gE');
    const rows = [['Letters, numbers, _ only', 'dose_mg'], ['No number first', 'dose_2'], ['No spaces', 'patient_weight'], ['No keywords', 'not True'], ['Case-sensitive', 'weight ≠ Weight']];
    const ks = [t[0], t[2], t[3], t[4], t[5]].map((x) => seg(T, x, x + 0.4));
    let g = `<rect x="-592" y="-288" width="1200" height="600" rx="12" fill="#05041A" opacity="0.3"/><rect x="-600" y="-300" width="1200" height="600" rx="12" fill="${C.amber}"/>${txt(-550, -230, 'EXAM NOTE: rules for naming variables', 32, '#5A3B00', 800, 'Gabarito', 'start')}`;
    rows.forEach(([a, ex], i) => {
      const k = ks[i]; if (k <= 0) return;
      const y = -140 + i * 92;
      g += `<g opacity="${E.clamp(k).toFixed(3)}"><text x="${f(-550 + (1 - k) * 20)}" y="${y}" font-family="Lexend" font-weight="700" font-size="40" fill="#2A1A00">${i + 1}. ${E.esc(a)}</text><text x="560" y="${y}" text-anchor="end" font-family="${MONO}" font-weight="700" font-size="36" fill="#6A4A00">${E.esc(ex)}</text></g>`;
    });
    w += put(960, 500, Math.min(1, pop(T, s14 - 0.2, 1.0)), g);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c2-15: next, data types ----------
  shots.push({ id: 'next', from: 'c2-15', draw(lt, c) {
    const T = c.t, s15 = A('c2-15', 0), bt = A('c2-15', 1), nx = A('c2-15', 2), end = c.shot.end;
    const cam = camStill(T, s15, end);
    let w = sky(T, 'skyN', 0.04, 0) + ground(T, 'gN');
    const B4 = [['tablets', '30', C.pink, s15 + 0.2], ['drug', '"Amoxicillin"', C.cyan, W('c2-15', 1, 'text') - 0.2], ['weight_kg', '52.5', C.orange, W('c2-15', 1, 'decimal') - 0.2], ['in_stock', 'True', C.mint, W('c2-15', 1, 'True') - 0.2]];
    B4.forEach(([nm, v, col, t0], i) => {
      w += put(270 + i * 460, 560, 0.82 * Math.min(1, pop(T, t0, 1.0)), varBox({ name: nm, vals: [{ s: v, col, k: 1 }] }));
      w += shown(T, 270 + i * 460, 770, nx + i * 0.2, end + 1, `<circle r="30" fill="#2B2470" stroke="${C.lilac}" stroke-width="4"/>${txt(0, 13, '?', 38, C.lilac, 800)}`);
    });
    w += tagPill(960, 900, pop(T, nx + 0.6, 0.9), 'Next: data types', C.mint, '#0B4A3A', 38);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-3/c2'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(A('c2-02', 0) + 0.4, 'paper', 0.3, 0.5);
      add(A('c2-02', 1) + 0.1, 'low', 0.3);
      for (const [id, k] of [['c2-04', 0], ['c2-06', 0], ['c2-07', 0], ['c2-09', 0], ['c2-10', 0]]) add(A(id, k) + 0.8, 'low', 0.25);
      add(A('c2-05', 0) + 0.2, 'tap', 0.4);
      add(A('c2-07', 1), 'tap', 0.4);
      add(W('c2-10', 1, 'keywords'), 'chime', 0.35);
      add(A('c2-12', 1) + 0.2, 'chime', 0.3);
      add(A('c2-14', 0), 'paper', 0.35, 0.5);
      add(A('c2-15', 2), 'chime', 0.4);
      return o;
    },
  };
})();
