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
  // the type board: fill[i] 0..1 writes row i; cur = the row being taught
  function typeBoard(fill, cur = -1) {
    const w = 600, h = 470;
    let s = `<rect x="${-w / 2 + 8}" y="${-h / 2 + 12}" width="${w}" height="${h}" rx="30" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="30" fill="#14113F" stroke="${C.lilac}" stroke-width="4"/>`;
    s += txt(-w / 2 + 40, -h / 2 + 66, 'Data types', 40, C.lilac, 800, 'Gabarito', 'start');
    TYPES.forEach(([t, d, col], i) => {
      const y = -h / 2 + 150 + i * 88, k = E.clamp(fill[i] || 0);
      if (i === cur && k > 0) s += `<rect x="${-w / 2 + 18}" y="${y - 38}" width="${w - 36}" height="72" rx="14" fill="${col}" opacity="0.14"/>`;
      if (k > 0) {
        s += `<g opacity="${k.toFixed(3)}">${put(-w / 2 + 100, y - 2, 0.85 * Math.min(1.1, 0.6 + 0.4 * k), typeTag(i))}</g>`;
        s += `<text x="${-w / 2 + 196}" y="${y + 10}" font-family="Lexend" font-weight="700" font-size="32" fill="#FFFFFF" opacity="${k.toFixed(3)}">${E.esc(d.slice(0, Math.ceil(d.length * k)))}</text>`;
      } else s += `<rect x="${-w / 2 + 50}" y="${y - 12}" width="100" height="24" rx="12" fill="#2B2470"/><rect x="${-w / 2 + 196}" y="${y - 6}" width="${[230, 210, 240, 200][i]}" height="12" rx="6" fill="#2B2470"/>`;
    });
    return s;
  }
  // a True / False switch; on 0..1 slides the knob to True
  function toggle(on) {
    const e = E.clamp(on), kx = -58 + 116 * (e * e * (3 - 2 * e));
    let s = `<rect x="-110" y="-46" width="220" height="92" rx="46" fill="${E.mix('#5B5880', C.mint, e)}"/>`;
    s += `<circle cx="${f(kx)}" cy="0" r="36" fill="#FFFFFF"/>`;
    s += txt(-136, 12, 'False', 32, '#A9A7C8', 800, 'Lexend', 'end', 1 - 0.6 * e) + txt(136, 12, 'True', 32, C.mint, 800, 'Lexend', 'start', 0.4 + 0.6 * e);
    return s;
  }

  // ---------- Episode 4: the code the panels show (the same lines the episode source runs) ----------
  const CODE4 = {
    INT: 'print(type(500))',
    FLOAT: 'print(type(52.5))',
    BOOL: 'print(type(True))',
    STR: 'print(type("500"))',
    VAR: 'weight_kg = 52.5\nprint(type(weight_kg))',
  };
  // each question: the code, the value asked about, Python's answer, which type (index in TYPES)
  const ASKS = [
    [CODE4.INT, '500', "<class 'int'>", 0],
    [CODE4.FLOAT, '52.5', "<class 'float'>", 1],
    [CODE4.BOOL, 'True', "<class 'bool'>", 3],
    [CODE4.STR, '"500"', "<class 'str'>", 2],
  ];
  const valCol = (i) => TYPES[i][2];
  // the type( ) tool: the word, an empty slot, and a value that slides in (k 0..1)
  function typeTool(k, v = '500') {
    const fs = 80, a = 'type(', wA = a.length * fs * CW, sw = 230;
    const w = wA + sw + fs * CW, x0 = -w / 2;
    let s = `<rect x="${f(x0 - 40)}" y="-80" width="${f(w + 80)}" height="160" rx="36" fill="#14113F" stroke="${C.lilac}" stroke-width="5"/>`;
    s += `<text x="${f(x0)}" y="28" font-family="${MONO}" font-weight="800" font-size="${fs}" fill="${C.lilac}">${a}</text>`;
    s += `<rect x="${f(x0 + wA + 10)}" y="-46" width="${sw - 20}" height="92" rx="16" fill="none" stroke="#5B5880" stroke-width="4" stroke-dasharray="12 10"/>`;
    s += `<text x="${f(x0 + wA + sw)}" y="28" font-family="${MONO}" font-weight="800" font-size="${fs}" fill="${C.lilac}">)</text>`;
    if (k > 0) { const e = E.clamp(k), sx = x0 + wA + sw / 2 + (1 - e * e * (3 - 2 * e)) * -520; s += `<g opacity="${Math.min(1, e * 2).toFixed(3)}">${put(sx, 0, 1.1, valChip(v, C.pink, 52))}</g>`; }
    return s;
  }
  // Python's answers board: rows fill as each answer arrives
  function answersBoard(fill, cur = -1) {
    const w = 600, h = 470;
    let s = `<rect x="${-w / 2 + 8}" y="${-h / 2 + 12}" width="${w}" height="${h}" rx="30" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="30" fill="#14113F" stroke="${C.lilac}" stroke-width="4"/>`;
    s += txt(-w / 2 + 40, -h / 2 + 66, "Python's answers", 40, C.lilac, 800, 'Gabarito', 'start');
    ASKS.forEach(([, v, , ti], i) => {
      const y = -h / 2 + 150 + i * 88, k = E.clamp(fill[i] || 0);
      if (i === cur && k > 0) s += `<rect x="${-w / 2 + 18}" y="${y - 38}" width="${w - 36}" height="72" rx="14" fill="${valCol(ti)}" opacity="0.14"/>`;
      if (k > 0) {
        s += `<g opacity="${k.toFixed(3)}">${put(-w / 2 + 140, y - 2, 0.8, valChip(v, valCol(ti), 40))}`;
        s += `<path d="M${-w / 2 + 270},${y - 2} L${-w / 2 + 340},${y - 2} M${-w / 2 + 326},${y - 14} L${-w / 2 + 340},${y - 2} L${-w / 2 + 326},${y + 10}" fill="none" stroke="#8B87F5" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`;
        s += `${put(-w / 2 + 440, y - 2, 0.9 * Math.min(1.1, 0.6 + 0.4 * k), typeTag(ti))}</g>`;
      } else s += `<rect x="${-w / 2 + 70}" y="${y - 12}" width="140" height="24" rx="12" fill="#2B2470"/><rect x="${-w / 2 + 390}" y="${y - 12}" width="100" height="24" rx="12" fill="#2B2470"/>`;
    });
    return s;
  }
  const neq = `<path d="M-34,-14 L34,-14 M-34,14 L34,14 M18,-40 L-18,40" stroke="${C.amber}" stroke-width="10" stroke-linecap="round"/>`;

  // ---------- c4-01 .. c4-02: the untagged box; the type( ) tool ----------
  shots.push({ id: 'open', from: 'c4-01', draw(lt, c) {
    const T = c.t, s0 = A('c4-01', 0), b2 = A('c4-02', 0), tl = A('c4-02', 1), ins = W('c4-02', 2, 'inside'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyO', 0.04, 0) + ground(T, 'gO');
    w += tagPill(400, 110, pop(T, s0 + 0.2, 0.9), 'Episode 3', '#2B2470', C.lilac, 30);
    const dn = seg(T, b2, b2 + 0.9), sm = dn * dn * (3 - 2 * dn);
    TYPES.forEach(([, , col, nm, v], i) => {
      const x = 200 + i * 330;
      w += `<g opacity="${(1 - 0.6 * sm).toFixed(3)}">${put(x, 560 + 120 * sm, 0.7 * Math.min(1, pop(T, s0 - 0.2 + i * 0.12, 1.0)), varBox({ name: nm, vals: [{ s: v, col, k: 1 }] }))}${shown(T, x, 740 + 120 * sm, s0 + 0.3, end + 1, typeTag(i, 34))}</g>`;
    });
    const mx = 1600;
    w += put(mx, 560 + 120 * sm, 0.7 * Math.min(1, pop(T, s0 + 0.5, 1.0)), varBox({ name: 'dose', vals: [{ s: '"500"', col: C.lilac, k: 1 }], glow: env(T, A('c4-01', 1), b2 + 0.6, 0.3, 0.3), glowCol: C.lilac }));
    w += shown(T, mx, 740 + 120 * sm, s0 + 0.7, end + 1, qTag);
    const hv = Math.sin(T * 2.2) * 10, gk = pop(T, A('c4-01', 1), 1.0), go = 1 - seg(T, b2, b2 + 0.5);
    if (gk > 0 && go > 0) w += `<g opacity="${go.toFixed(3)}">${put(mx + 110, 370 + hv, Math.min(1.1, gk), `<circle r="62" fill="#FFFFFF" opacity="0.12" stroke="${C.amber}" stroke-width="12"/><path d="M44,44 L96,96" stroke="${C.amber}" stroke-width="18" stroke-linecap="round"/>`)}</g>`;
    if (T > tl - 0.4) w += put(960, 300, Math.min(1.1, pop(T, tl - 0.3, 1.0)), typeTool(seg(T, ins, ins + 0.9)));
    w += shown(T, 960, 470, W('c4-02', 2, 'data type') - 0.2, end + 1, txt(0, 12, 'finds the data type', 40, '#FFFFFF', 800, 'Lexend'));
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-03 .. c4-09: ask Python, four times ----------
  shots.push({ id: 'ask', from: 'c4-03', draw(lt, c) {
    const T = c.t, end = c.shot.end;
    const b = (i, k = 0) => A(`c4-${String(i).padStart(2, '0')}`, k);
    const s3 = b(3), s4 = b(4), s5 = b(5), s6 = b(6), s7 = b(7), s8 = b(8), s9 = b(9);
    const cam = camStill(T, s3, end);
    let w = sky(T, 'skyA', 0.02, 0) + ground(T, 'gA');
    // when each answer arrives
    const at = [s4 + 0.1, W('c4-05', 0, 'the answer'), W('c4-06', 0, 'gives'), s8 + 0.1];
    const fill = at.map((t) => seg(T, t + 0.3, t + 1.0));
    const qi = T >= s7 ? 3 : T >= s6 ? 2 : T >= s5 ? 1 : 0;
    w += put(1530, 520, Math.min(1, pop(T, s3 + 0.4, 1.0)), answersBoard(fill, qi));
    const PX = 640, CY = 230, ps = 0.9;
    const [code, , ans, ti] = ASKS[qi], t0 = [s3, s5, s6, s7][qi];
    const hi = [];
    if (qi === 0) {
      hi.push({ line: 0, a: 0, b: 6, col: C.amber, k: env(T, W('c4-03', 0, 'wrap') - 0.2, s4, 0.3, 0.3) });
      hi.push({ line: 0, a: 6, b: 11, col: C.lilac, k: env(T, s3 + 0.5, W('c4-03', 0, 'wrap') - 0.2, 0.3, 0.3) });
    }
    if (qi === 3) [11, 15].forEach((a) => hi.push({ line: 0, a, b: a + 1, col: C.amber, k: env(T, W('c4-07', 1, 'quotes') - 0.2, end + 1, 0.3, 0.3) }));
    const typed = Math.floor(code.length * seg(T, t0, t0 + (qi === 0 ? 1.2 : 0.8)));
    const run = at[qi];
    w += put(PX, CY, ps * Math.min(1, pop(T, s3 - 0.1, 1.0)), codePanel(T, { lines: [code], title: 'program.py', typed, hi, press: env(T, run - 0.1, run + 0.2, 0.1, 0.15) }));
    // the answer, with the type word lit; 'class' lit while it is explained
    const oy = CY + odY(1, 1) * ps, tw = ans.length - 10;
    const rng = [{ a: 8, b: 8 + tw, col: valCol(ti), k: env(T, run + 0.6, end + 1, 0.3, 0.3) }];
    if (qi === 0) rng.push({ a: 1, b: 6, col: C.amber, k: env(T, W('c4-04', 1, 'read class'), s5, 0.3, 0.3) });
    if (T > run) w += put(PX, oy, ps * Math.min(1, pop(T, run, 0.9)), outPanelE(T, [{ s: ans, k: seg(T, run, run + 0.5), rng }], 1));
    if (qi === 0) w += shown(T, PX, 520, W('c4-04', 1, 'read class'), s5, txt(0, 12, 'class = type', 40, C.amber, 800, 'Lexend'));
    // the value being asked about, big, and its tag once Python answers
    if (T < s8 + 0.2) {
      const v = ASKS[qi][1], vo = qi === 3 ? 1 - seg(T, s8 - 0.1, s8 + 0.2) : 1;
      w += `<g opacity="${vo.toFixed(3)}">${put(PX, 700, 1.6 * Math.min(1, pop(T, t0 + 0.3, 0.9)), valChip(v, valCol(ti), 46))}</g>`;
      if (T > run + 0.5) w += `<g opacity="${vo.toFixed(3)}">${put(PX, 840, Math.min(1.1, pop(T, run + 0.5, 0.9)), typeTag(ti, 44))}</g>`;
    }
    // 500 against "500": the quotes change the type
    if (T >= s8 - 0.2) {
      const k1 = pop(T, W('c4-08', 1, 'In quotes') - 0.3, 1.0), k2 = pop(T, W('c4-08', 1, 'In quotes'), 1.0);
      const qg = env(T, s9, end + 1, 0.3, 0.3) * (0.6 + 0.4 * Math.sin(T * 5));
      w += put(380, 760, 0.62 * Math.min(1, k1), varBox({ name: 'dose', vals: [{ s: '500', col: C.pink, k: 1 }] }));
      w += shown(T, 380, 900, W('c4-08', 1, 'In quotes'), end + 1, typeTag(0, 34));
      w += put(900, 760, 0.62 * Math.min(1, k2), varBox({ name: 'dose', vals: [{ s: '"500"', col: C.cyan, k: 1 }], glow: qg, glowCol: C.amber }));
      w += shown(T, 900, 900, W('c4-08', 1, 'In quotes') + 0.3, end + 1, typeTag(2, 34));
      w += shown(T, 640, 760, s9, end + 1, neq);
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-10: type() on a box ----------
  shots.push({ id: 'var', from: 'c4-10', draw(lt, c) {
    const T = c.t, s10 = A('c4-10', 0), ask = A('c4-10', 1), hold = A('c4-10', 2), end = c.shot.end;
    const cam = camStill(T, s10, end);
    let w = sky(T, 'skyV', 0.03, 0) + ground(T, 'gV');
    w += put(1530, 520, 1, answersBoard([1, 1, 1, 1]));
    const lines = CODE4.VAR.split('\n'), PX = 640, CY = 250, ps = 0.9;
    const run = W('c4-10', 1, 'Python checks');
    w += put(PX, CY, ps * Math.min(1, pop(T, s10 - 0.1, 1.0)), codePanel(T, { lines, title: 'program.py', typed: Math.floor(CODE4.VAR.length * seg(T, s10, s10 + 1.4)), bar: T > ask ? stepSlot(T, [ask, ask + 1.0], 0.3) : null, barK: env(T, ask, end + 1, 0.3, 0.3), press: env(T, run, run + 0.3, 0.1, 0.15), hi: [{ line: 1, a: 11, b: 20, col: C.orange, k: env(T, W('c4-10', 1, 'weight'), end + 1, 0.3, 0.3) }] }));
    const oy = CY + odY(2, 1) * ps;
    if (T > run) w += put(PX, oy, ps * Math.min(1, pop(T, run, 0.9)), outPanelE(T, [{ s: "<class 'float'>", k: seg(T, run + 0.8, run + 1.3), rng: [{ a: 8, b: 13, col: C.orange, k: env(T, W('c4-10', 2, 'float') - 0.3, end + 1, 0.3, 0.3) }] }], 1));
    const lift = env(T, run + 0.1, run + 1.4, 0.3, 0.4);
    w += put(PX, 790, 0.7 * Math.min(1, pop(T, s10 + 1.0, 1.0)), varBox({ name: 'weight_kg', vals: [{ s: '52.5', col: C.orange, k: 1, dy: -60 * lift }], glow: env(T, hold, end + 1, 0.3, 0.3), glowCol: C.orange }));
    w += shown(T, PX, 930, W('c4-10', 2, 'float'), end + 1, typeTag(1, 34));
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-11: exam note ----------
  shots.push({ id: 'exam', from: 'c4-11', draw(lt, c) {
    const T = c.t, s11 = A('c4-11', 0), wr = A('c4-11', 1), end = c.shot.end;
    const cam = camStill(T, s11, end);
    let w = sky(T, 'skyE', 0.05, 0.02) + ground(T, 'gE');
    const k1 = seg(T, W('c4-11', 0, 'type, with') - 0.1, W('c4-11', 0, 'type, with') + 0.4), k2 = seg(T, wr, wr + 0.4);
    let g = `<rect x="-592" y="-258" width="1200" height="540" rx="12" fill="#05041A" opacity="0.3"/><rect x="-600" y="-270" width="1200" height="540" rx="12" fill="${C.amber}"/>${txt(-550, -200, 'EXAM NOTE: checking the type', 32, '#5A3B00', 800, 'Gabarito', 'start')}`;
    if (k1 > 0) g += `<g opacity="${k1.toFixed(3)}"><text x="-550" y="-110" font-family="${MONO}" font-weight="800" font-size="44" fill="#2A1A00">type(value)</text><text x="-200" y="-110" font-family="Lexend" font-weight="700" font-size="38" fill="#2A1A00">gives its data type</text></g>`;
    if (k2 > 0) g += `<g opacity="${k2.toFixed(3)}"><text x="-550" y="-10" font-family="${MONO}" font-weight="800" font-size="44" fill="#2A1A00" style="font-variant-ligatures:none">print(type(52.5))</text><text x="560" y="-10" text-anchor="end" font-family="${MONO}" font-weight="700" font-size="40" fill="#6A4A00">&lt;class 'float'&gt;</text></g>`;
    [0, 1, 2, 3].forEach((i) => { const k = seg(T, W('c4-11', 0, 'data type') + i * 0.3, W('c4-11', 0, 'data type') + i * 0.3 + 0.4); if (k > 0) g += `<g opacity="${k.toFixed(3)}">${put(-420 + i * 280, 130, 1.1, typeTag(i, 40))}</g>`; });
    w += put(960, 510, Math.min(1, pop(T, s11 - 0.2, 1.0)), g);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-12: why does it matter? ----------
  shots.push({ id: 'next', from: 'c4-12', draw(lt, c) {
    const T = c.t, s12 = A('c4-12', 0), nx = A('c4-12', 1), end = c.shot.end;
    const cam = camStill(T, s12, end);
    let w = sky(T, 'skyN', 0.04, 0) + ground(T, 'gN');
    w += put(560, 540, 0.85 * Math.min(1, pop(T, s12 - 0.2, 1.0)), varBox({ name: 'dose', vals: [{ s: '500', col: C.pink, k: 1 }] }));
    w += shown(T, 560, 730, s12 + 0.2, end + 1, typeTag(0, 36));
    w += put(1360, 540, 0.85 * Math.min(1, pop(T, s12 + 0.3, 1.0)), varBox({ name: 'dose', vals: [{ s: '"500"', col: C.cyan, k: 1 }] }));
    w += shown(T, 1360, 730, s12 + 0.5, end + 1, typeTag(2, 36));
    const hv = Math.sin(T * 2.4) * 8;
    w += shown(T, 960, 470 + hv, W('c4-12', 1, 'sums') - 0.2, end + 1, `<circle r="56" fill="#2B2470" stroke="${C.amber}" stroke-width="5"/><path d="M-22,-22 L22,22 M22,-22 L-22,22" stroke="${C.amber}" stroke-width="10" stroke-linecap="round"/>`);
    w += shown(T, 960, 600 + hv, W('c4-12', 1, 'surprise') - 0.2, end + 1, `<circle r="34" fill="#2B2470" stroke="${C.lilac}" stroke-width="4"/>${txt(0, 15, '?', 44, C.lilac, 800)}`);
    w += tagPill(960, 900, pop(T, W('c4-12', 1, 'surprise'), 0.9), 'Next: why data types matter', C.mint, '#0B4A3A', 38);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-3/c4'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(W('c4-02', 2, 'inside') + 0.8, 'tap', 0.4);
      for (const t of [A('c4-04', 0) + 0.1, W('c4-05', 0, 'the answer'), W('c4-06', 0, 'gives'), A('c4-08', 0) + 0.1]) add(t, 'tick', 0.3);
      add(A('c4-08', 0) + 0.6, 'chime', 0.35);
      add(W('c4-10', 1, 'Python checks'), 'tick', 0.3);
      add(A('c4-11', 0), 'paper', 0.35, 0.5);
      add(W('c4-12', 1, 'surprise'), 'chime', 0.4);
      return o;
    },
  };
})();
