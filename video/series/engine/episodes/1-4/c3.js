// Chapter 1.4 film "Arithmetic operators" (bite c3): narrator-led, same look as chapter 1.3 (the art kit below is copied from 1-3/w1.js).
// Twenty five tablets and strips of ten: / gives 2.5, // counts the full strips, % counts the loose tablets; then 30 tablets, the float trap and **.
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
  const TW = 880, FS = 44, LH = 72; // narrower than 1.3 and larger type: the longest line here is 20 characters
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

  // ---------- shared pieces for chapter 1.4: tablets, strips of ten, the loose tray, the two question cards ----------
  const PITCH = 66, SX = 1430; // tablet spacing in a strip; centre of the counter scene
  const tablet = (glow = 0) => `${glow > 0 ? E.glow(0, 0, 46, C.amber, (0.8 * glow).toFixed(3)) : ''}<circle cx="2" cy="4" r="25" fill="#05041A" opacity="0.3"/><circle r="25" fill="#FFFFFF" stroke="${glow > 0.4 ? C.amber : '#B9C3DA'}" stroke-width="4"/><path d="M-14,0 L14,0" stroke="#C6CFE2" stroke-width="4" stroke-linecap="round"/>`;
  function strip(n = 10, o = {}) {
    const w = n * PITCH + 30;
    let s = `<rect x="${-w / 2 + 6}" y="-38" width="${w}" height="92" rx="20" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="-46" width="${w}" height="92" rx="20" fill="#93A1C6" stroke="${o.full ? C.mint : '#C9D3E6'}" stroke-width="${o.full ? 6 : 4}"/>`;
    for (let i = 0; i < n; i++) s += `<circle cx="${(i - (n - 1) / 2) * PITCH}" cy="0" r="29" fill="#7685AF"/>`;
    return s;
  }
  // a strip with its tablets already in place
  const stripOf = (n, filled) => strip(n, { full: filled === n }) + Array.from({ length: filled }, (_, i) => put((i - (n - 1) / 2) * PITCH, 0, 1, tablet())).join('');
  const slotX = (i) => SX + ((i % 10) - 4.5) * PITCH;
  const STRIP_Y = [330, 448, 566];
  // the tablets lying loose on the counter: a shaken grid, the last five along the bottom row
  const jit = (i, k) => (((Math.sin(i * 12.9898 + k * 78.233) * 43758.5453) % 1) + 1) % 1 - 0.5;
  function pileAt(i, total) {
    const rows = Math.ceil(total / 5), row = Math.floor(i / 5), col = i % 5;
    return [SX + (col - 2) * 118 + jit(i, 1) * 44, 300 + row * (rows > 5 ? 66 : 78) + jit(i, 2) * 20];
  }
  // one tablet moving from a to b as k goes 0..1, with a small hop
  const move = (a, b, k, arc = 60) => { const e = k <= 0 ? 0 : k >= 1 ? 1 : 0.5 - 0.5 * Math.cos(Math.PI * k); return [a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e - arc * Math.sin(Math.PI * e)]; };
  const tray = (o = {}) => `<rect x="-260" y="-52" width="520" height="104" rx="30" fill="#2B2470" stroke="${o.col || C.amber}" stroke-width="5" stroke-dasharray="${o.dash ? '16 12' : 'none'}"/>`;
  // a question card: 'Full strips' or 'Loose tablets', with ? or its answer
  function qCard(label, col, val, tickK = 0, glow = 0) {
    let s = `<rect x="-192" y="-72" width="400" height="156" rx="26" fill="#05041A" opacity="0.35"/><rect x="-200" y="-82" width="400" height="156" rx="26" fill="#14113F" stroke="${col}" stroke-width="${f(4 + 5 * glow)}"/>`;
    s += txt(-164, 8, label, 38, '#E0E4FF', 700, 'Lexend', 'start') + txt(150, 24, val, 84, val === '?' ? C.lilac : col, 800, 'Gabarito');
    if (tickK > 0) s += put(196, -76, 0.72 * Math.min(1.1, tickK), bigTick(1));
    return s;
  }
  const cards = (T, tin, a, b, ga = 0, gb = 0, x = SX) => put(x - 215, 130, Math.min(1, pop(T, tin, 0.9)), qCard('Full strips', C.mint, a.v, a.k, ga)) + put(x + 215, 130, Math.min(1, pop(T, tin + 0.0, 0.9)), qCard('Loose', C.amber, b.v, b.k, gb));
  // a Campus Pharmacy prescription slip for some tablets
  function slip(count, hi = 0) {
    return `<rect x="-186" y="-206" width="390" height="430" rx="22" fill="#05041A" opacity="0.35"/><rect x="-195" y="-215" width="390" height="430" rx="22" fill="#FFFDF6"/>
      <path d="M-195,-193 Q-195,-215 -173,-215 L173,-215 Q195,-215 195,-193 L195,-150 L-195,-150 Z" fill="${C.mint}"/>${txt(0, -170, 'CAMPUS PHARMACY', 32, '#0B4A3A', 800)}
      ${txt(-160, -84, 'Rx', 58, '#4F46E5', 800, 'Gabarito', 'start')}${txt(-160, -20, 'Paracetamol 500 mg', 30, '#14113F', 700, 'Lexend', 'start')}
      ${hi > 0 ? `<rect x="-176" y="16" width="352" height="96" rx="16" fill="${C.amber}" opacity="${(0.75 * E.clamp(hi)).toFixed(3)}"/>` : ''}${txt(-160, 84, `${count} tablets`, 58, '#14113F', 800, 'Gabarito', 'start')}
      <path d="M50,172 q24,-26 48,0 t48,0" fill="none" stroke="#4F46E5" stroke-width="5" stroke-linecap="round"/>`;
  }
  const rajPill = `<circle cy="-46" r="40" fill="none" stroke="${C.amber}" stroke-width="6"/><circle cy="-56" r="14" fill="${C.amber}"/><path d="M-24,-22 Q0,-48 24,-22" fill="${C.amber}"/><rect x="-190" y="8" width="380" height="60" rx="30" fill="${C.amber}"/>${txt(0, 49, 'Raj, Campus Pharmacy', 34, '#3A2600', 800)}`;
  const PX = 510, CY = 250, PS = 0.95; // the code panel on the left
  const cut = (s, k) => s.slice(0, Math.ceil(s.length * E.clamp(k)));
  // code panel plus output panel on the left; always three code lines and two output rows, so nothing jumps
  function desk(T, tin, o) {
    const k = Math.min(1, pop(T, tin, 1.0)), oy = CY + odY(3, 2) * PS;
    return put(PX, CY, PS * k, codePanel(T, { title: 'strips.py', ...o })) + put(PX, oy, PS * Math.min(1, pop(T, tin + 0.2, 1.0)), outPanelE(T, o.rows || [], 2));
  }
  const press = (T, t0) => env(T, t0 - 0.15, t0 + 0.15, 0.1, 0.12);
  const pillBox = (w, h = 96, col = '#4A44A8') => `<rect x="${-w / 2 + 5}" y="${-h / 2 + 8}" width="${w}" height="${h}" rx="28" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="28" fill="#14113F" stroke="${col}" stroke-width="4"/>`;
  const capAt = (T, x, y, tin, tout, svg, w = 600, h = 100) => shown(T, x, y, tin, tout, pillBox(w, h) + svg);
  const LEX = (s, size = 44, col = '#E0E4FF') => txt(0, size * 0.34, s, size, col, 800, 'Lexend');

  // ---------- c3-01, 02: the job at the counter ----------
  shots.push({ id: 'open', from: 'c3-01', draw(lt, c) {
    const T = c.t, s0 = A('c3-01', 0), s1 = A('c3-01', 1), q0 = A('c3-02', 0), q1 = A('c3-02', 1), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyO', 0.04, 0) + ground(T, 'gO');
    w += put(440, 380, 1.05 * Math.min(1, pop(T, 0.2, 1.0)), slip(25, seg(T, W('c3-01', 0, 'twenty five') - 0.2, W('c3-01', 0, 'twenty five') + 0.3)), -3);
    w += shown(T, 440, 740, W('c3-01', 0, 'raj') - 0.1, end + 1, rajPill);
    const drop = W('c3-01', 0, 'twenty five');
    for (let i = 0; i < 25; i++) {
      const [x, y] = pileAt(i, 25), t0 = drop + i * 0.05, k = seg(T, t0, t0 + 0.45);
      if (k > 0) w += put(x, y - 420 * (1 - k) * (1 - k), 1, tablet(), 0);
    }
    w += shown(T, SX, 790, s1 - 0.1, end + 1, strip(10));
    w += capAt(T, SX, 910, W('c3-01', 1, 'ten') - 0.1, end + 1, LEX('10 in each strip', 44), 460, 84);
    const ka = pop(T, W('c3-02', 0, 'full strips') - 0.1, 0.9), kb = pop(T, W('c3-02', 1, 'loose') - 0.1, 0.9);
    w += put(SX - 215, 130, Math.min(1.05, ka), qCard('Full strips', C.mint, '?', 0, env(T, q0, q1, 0.3, 0.3)));
    w += put(SX + 215, 130, Math.min(1.05, kb), qCard('Loose', C.amber, '?', 0, env(T, q1, end, 0.3, 0.3)));
    w += fadeIn(T, 0);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-03: by hand, or a program ----------
  shots.push({ id: 'many', from: 'c3-03', draw(lt, c) {
    const T = c.t, s0 = A('c3-03', 0), s1 = A('c3-03', 1), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyM', 0.05, 0) + ground(T, 'gM');
    [[60, 8], [25, -3], [15, -10], [42, 5], [90, -6]].forEach(([n, rot], i) => { w += shown(T, 230 + i * 205, 380 + (i % 2) * 60, s0 + (i === 1 ? 0 : 0.35 + i * 0.35), end + 1, put(0, 0, 0.8, slip(n), rot)); });
    w += capAt(T, 640, 790, W('c3-03', 0, 'every') - 0.1, end + 1, LEX('Count every time?', 48), 560);
    const kc = pop(T, s1, 1.0);
    if (kc > 0) w += put(1500, 440, 1.15 * Math.min(1.05, kc), computer(T, { face: T > W('c3-03', 1, 'program') ? 'happy' : 'open', look: -0.6, blink: env(T, s1 + 0.9, s1 + 1.05, 0.06, 0.06), glow: seg(T, W('c3-03', 1, 'program'), W('c3-03', 1, 'program') + 0.4) }));
    w += capAt(T, 1500, 850, W('c3-03', 1, 'small program') - 0.1, end + 1, LEX('One small program', 48, C.mint), 560);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-04, 05: "25" is text; int() makes it a number ----------
  shots.push({ id: 'convert', from: 'c3-04', draw(lt, c) {
    const T = c.t, s4 = A('c3-04', 0), n4 = A('c3-04', 1), s5 = A('c3-05', 0), i5 = A('c3-05', 1), end = c.shot.end;
    const cam = camStill(T, s4, end);
    let w = sky(T, 'skyT', 0.03, 0) + ground(T, 'gT');
    const wrap = i5 + 0.1, conv = W('c3-05', 1, 'whole number') - 0.3, done = T > conv;
    const L = T > wrap ? 'tablets = int("25")' : 'tablets = "25"';
    const hi = [{ line: 0, a: T > wrap ? 14 : 10, b: T > wrap ? 18 : 14, col: C.orange, k: env(T, W('c3-04', 0, 'text') - 0.2, wrap, 0.3, 0.2) }, { line: 0, a: 10, b: 13, col: C.mint, k: T > wrap ? env(T, wrap, end + 1, 0.2, 0.3) : 0 }];
    w += put(600, 250, 1.12 * Math.min(1, pop(T, s4 - 0.1, 1.0)), codePanel(T, { lines: [cut(L, T > wrap ? 1 : seg(T, s4 + 0.2, s4 + 1.4))], title: 'strips.py', hi }));
    // the box: its value changes from text to a number
    const bk = Math.min(1, pop(T, s4 + 0.8, 1.0));
    w += put(1500, 400, 1.25 * bk, varBox({ name: 'tablets', vals: [{ s: '"25"', col: C.orange, k: done ? 0 : 1 }, { s: '25', col: C.pink, k: done ? 1 : 0 }], glow: env(T, conv, conv + 1.6, 0.2, 0.5), glowCol: C.mint }));
    w += shown(T, 1500, 610, W('c3-04', 0, 'text') - 0.1, conv, put(0, 0, 1, chip('str: text', C.cyan, '#14113F', 44)));
    w += shown(T, 1500, 610, conv + 0.1, end + 1, put(0, 0, 1, chip('int: whole number', C.pink, '#14113F', 44)));
    // text cannot be divided
    w += shown(T, 600, 560, n4, s5 + 0.2, `${put(-190, 0, 1.25, valChip('"25"', C.orange))}${txt(0, 26, '/', 96, C.amber, 800, MONO)}${put(170, 0, 1.25, valChip('10', C.pink))}`);
    w += shown(T, 960, 560, W('c3-04', 1, 'cannot') - 0.1, s5 + 0.2, cross(1));
    // the int() machine
    const mx = 600, my = 580, ik = seg(T, i5 + 0.3, conv), ok = seg(T, conv, conv + 0.7);
    w += shown(T, mx, my, s5 + 0.2, end + 1, `<rect x="-150" y="-85" width="316" height="190" rx="34" fill="#05041A" opacity="0.35"/><rect x="-158" y="-95" width="316" height="190" rx="34" fill="#0E5C48" stroke="${C.mint}" stroke-width="6"/>${txt(0, 28, 'int( )', 74, '#FFFFFF', 800, MONO)}`);
    if (T > s5 + 0.5 && ik < 1) w += put(mx - 330 + 210 * ik, my, (1.25 - 0.5 * ik) * Math.min(1, pop(T, s5 + 0.5, 0.9)), valChip('"25"', C.orange));
    if (ok > 0) w += put(mx + 150 + 190 * ok, my, 0.7 + 0.6 * ok, valChip('25', C.pink));
    w += tagPill(mx, 740, pop(T, conv + 0.6, 0.9), 'type casting', '#2B2470', C.lilac, 40);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-06: the new word ----------
  shots.push({ id: 'operator', from: 'c3-06', draw(lt, c) {
    const T = c.t, s6 = A('c3-06', 0), d6 = A('c3-06', 1), end = c.shot.end;
    const cam = camStill(T, s6, end);
    let w = sky(T, 'skyP', 0.08, 0) + ground(T, 'gP');
    const OPS = ['+', '-', '*', '/', '//', '%', '**'], COL = [C.cyan, C.pink, C.orange, C.mint, C.mint, C.amber, C.lilac];
    OPS.forEach((o, i) => {
      const a = -Math.PI + (Math.PI * i) / 6, k = pop(T, s6 + 0.2 + i * 0.14, 0.9);
      const x = 960 + 760 * Math.cos(a), y = 560 + 400 * Math.sin(a) + 10 * Math.sin(T * 1.6 + i);
      if (k > 0) w += put(x, y, Math.min(1.1, k), `<circle cx="5" cy="9" r="72" fill="#05041A" opacity="0.35"/><circle r="72" fill="#14113F" stroke="${COL[i]}" stroke-width="6"/>${txt(0, 24, E.esc(o), o.length > 1 ? 62 : 74, COL[i], 800, MONO)}`);
    });
    const tw = W('c3-06', 1, 'operator') - 0.3;
    w += newWord(960, 380, 1.3 * Math.min(1, pop(T, tw - 0.3, 0.9))) + bigWord(T, 'OPERATOR', 960, 570, 150, tw - 0.1, 0.04);
    w += `<g opacity="${r(T, d6, d6 + 0.6).toFixed(3)}">${txt(960, 660, 'a symbol that does something with values', 46, '#E0E4FF', 700, 'Lexend')}</g>`;
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-07: plus, minus, star ----------
  shots.push({ id: 'school', from: 'c3-07', draw(lt, c) {
    const T = c.t, s7 = A('c3-07', 0), end = c.shot.end;
    const cam = camStill(T, s7, end);
    let w = sky(T, 'skyS', 0.03, 0) + ground(T, 'gS');
    [['+', 'add', '500 + 250', '750', C.cyan], ['-', 'subtract', '30 - 12', '18', C.pink], ['*', 'multiply', '500 * 3', '1500', C.orange]].forEach(([o, nm, ex, res, col], i) => {
      const t0 = A('c3-07', i + 1) - 0.1, g = env(T, t0, i < 2 ? A('c3-07', i + 2) : end, 0.2, 0.3), rk = r(T, t0 + 0.55, t0 + 0.9);
      w += put(400 + i * 560, 420, Math.min(1.05, pop(T, s7 + 0.1 + i * 0.12, 1.0)), `<rect x="-232" y="-232" width="480" height="500" rx="34" fill="#05041A" opacity="0.35"/><rect x="-240" y="-245" width="480" height="500" rx="34" fill="#14113F" stroke="${col}" stroke-width="${f(4 + 5 * g)}"/>${txt(0, -76, o, 170, col, 800, MONO)}<g opacity="${(0.3 + 0.7 * r(T, t0, t0 + 0.3)).toFixed(3)}">${txt(0, 20, nm, 46, '#E0E4FF', 700, 'Lexend')}${txt(0, 112, ex, 50, '#E0E4FF', 700, MONO)}</g><g opacity="${rk.toFixed(3)}">${txt(0, 200, res, 72, col, 800, MONO)}</g>`);
    });
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-08 .. 14: /, then //, then % ----------
  shots.push({ id: 'calc', from: 'c3-08', draw(lt, c) {
    const T = c.t, end = c.shot.end, b = (i, k = 0) => A(`c3-${String(i).padStart(2, '0')}`, k);
    const cam = camStill(T, b(8), end);
    let w = sky(T, 'skyC', 0.02, 0) + ground(T, 'gC');
    const tDiv = b(8, 1), run1 = b(9) - 0.15, back = b(10) - 0.1, dbl = W('c3-10', 0, 'twice') - 0.2, run2 = b(11) - 0.25, fill2 = b(11, 1) - 0.1, tMod = b(12, 1) - 0.1, run3 = b(14) - 0.3, five = b(14, 1) - 0.1;
    const l2 = T > dbl ? 'print(tablets // 10)' : cut('print(tablets / 10)', seg(T, b(8) + 0.3, tDiv + 0.4));
    const l3 = cut('print(tablets % 10)', seg(T, tMod - 0.2, tMod + 0.9));
    const hi = [
      { line: 1, a: 14, b: 15, col: C.pink, k: env(T, tDiv + 0.3, dbl, 0.3, 0.1) },
      { line: 1, a: 14, b: 16, col: C.mint, k: T > dbl ? env(T, dbl, b(12), 0.15, 0.4) : 0 },
      { line: 2, a: 14, b: 15, col: C.amber, k: env(T, tMod + 0.8, end + 1, 0.3, 0.3) },
    ];
    const barTimes = T > run3 ? [run3, run3 + 0.4, run3 + 0.8] : T > run2 ? [run2, run2 + 0.4] : [run1, run1 + 0.4];
    const barK = Math.max(env(T, run1, b(9) + 2.2, 0.15, 0.4), env(T, run2, b(11) + 2.0, 0.15, 0.4), env(T, run3, run3 + 3.2, 0.15, 0.4));
    let rows = [];
    if (T > run3) rows = [{ s: '2', k: seg(T, run3 + 0.5, run3 + 0.7) }, { s: '5', k: seg(T, run3 + 0.95, run3 + 1.15), rng: [{ a: 0, b: 1, col: C.amber, k: env(T, five - 0.2, end + 1, 0.3, 0.3) }] }];
    else if (T > run2) rows = [{ s: '2', k: seg(T, run2 + 0.5, run2 + 0.7), rng: [{ a: 0, b: 1, col: C.mint, k: env(T, run2 + 0.6, b(12), 0.3, 0.3) }] }];
    else if (T > run1) rows = [{ s: '2.5', k: seg(T, run1 + 0.5, run1 + 0.9), op: 1 - seg(T, dbl - 0.3, dbl), rng: [{ a: 0, b: 3, col: C.pink, k: env(T, run1 + 0.8, dbl, 0.3, 0.3) }] }];
    w += desk(T, b(8) - 0.2, { lines: ['tablets = int("25")', l2, l3], hi, bar: T > run1 ? stepSlot(T, barTimes, 0.25) : null, barK, press: press(T, run1) + press(T, run2) + press(T, run3), rows });

    // the counter: 25 tablets; 2.5 strips, back to loose, two full strips, five in the tray
    const s3 = env(T, run1 + 0.4, back + 0.2, 0.3, 0.3), s12 = Math.max(s3, T > fill2 - 0.5 ? seg(T, fill2 - 0.5, fill2) : 0);
    [0, 1].forEach((j) => { if (s12 > 0) w += `<g opacity="${s12.toFixed(3)}">${put(SX, STRIP_Y[j], 1, strip(10, { full: T > fill2 + 1.1 + j * 0.9 }))}</g>`; });
    if (s3 > 0) w += `<g opacity="${s3.toFixed(3)}">${put(SX, STRIP_Y[2], 1, strip(10))}</g>`;
    const trayIn = b(13) - 0.2, trayK = seg(T, trayIn, trayIn + 0.4), TY = 640;
    if (trayK > 0) w += `<g opacity="${trayK.toFixed(3)}">${put(SX, TY, 1, tray({ dash: T < five }))}</g>`;
    for (let i = 0; i < 25; i++) {
      const p0 = pileAt(i, 25), slot = [slotX(i), STRIP_Y[Math.floor(i / 10)]];
      let p = p0;
      if (T < back) p = move(p0, slot, seg(T, run1 + 0.5 + i * 0.035, run1 + 0.95 + i * 0.035));
      else if (T < fill2 - 0.3) p = move(slot, p0, seg(T, back + i * 0.012, back + 0.6 + i * 0.012), 20);
      else if (i < 20) p = move(p0, slot, seg(T, fill2 + i * 0.09, fill2 + 0.45 + i * 0.09), 80);
      else p = move(p0, [SX + (i - 22) * 88, TY], seg(T, trayIn + (i - 20) * 0.08, trayIn + 0.5 + (i - 20) * 0.08), 40);
      const glow = i >= 20 ? Math.max(env(T, b(12) + 0.1, b(12, 1), 0.3, 0.3), T > five ? seg(T, five + (i - 20) * 0.16, five + 0.2 + (i - 20) * 0.16) : 0) : 0;
      w += put(p[0], p[1], T > five && i >= 20 ? 1 + 0.18 * env(T, five + (i - 20) * 0.16, five + 0.25 + (i - 20) * 0.16, 0.1, 0.15) : 1, tablet(glow));
    }
    const fk = pop(T, fill2 + 2.4, 0.9), lk = pop(T, five + 1.0, 0.9);
    w += cards(T, b(8) - 0.2, { v: T > fill2 + 2.3 ? '2' : '?', k: fk }, { v: T > five + 0.9 ? '5' : '?', k: lk }, env(T, b(10), b(12), 0.3, 0.3) + env(T, W('c3-09', 1, 'question') - 0.4, b(10), 0.2, 0.2), env(T, b(12), end + 1, 0.3, 0.3) + env(T, W('c3-09', 1, 'question') - 0.4, b(10), 0.2, 0.2));

    // captions, one at a time
    const CX = PX, CAP = 790;
    w += capAt(T, SX, 700, W('c3-09', 0, 'two point') - 0.1, back, LEX('2.5 strips', 50, C.pink), 380, 88);
    w += capAt(T, CX, CAP, W('c3-09', 1, 'does not') - 0.2, back + 0.1, LEX('not what Raj asked', 48, C.pink));
    const fall = W('c3-10', 1, 'whole number') - 0.5, fk2 = seg(T, fall, fall + 0.8);
    w += capAt(T, CX, CAP, b(10, 1) - 0.1, b(11, 0) - 0.1, `${txt(-14 + 50 * fk2, 34, '2', 120, C.mint, 800, MONO, 'end')}<g transform="translate(${f(60 * fk2)} ${f(140 * fk2 * fk2)}) rotate(${f(40 * fk2)})" opacity="${(1 - fk2).toFixed(3)}">${txt(-14, 34, '.5', 120, C.pink, 800, MONO, 'start')}</g>`, 420, 160);
    w += capAt(T, CX, CAP, fill2 + 2.4, b(12) - 0.1, LEX('2 full strips', 54, C.mint));
    w += capAt(T, CX, CAP, W('c3-12', 2, 'nothing') - 0.3, b(13) - 0.1, `${txt(0, 22, '50% marks', 60, '#A9A7C8', 800, 'Lexend')}<path d="M-175,2 L${f(-175 + 350 * seg(T, W('c3-12', 2, 'nothing'), W('c3-12', 2, 'nothing') + 0.4))},2" stroke="${RED}" stroke-width="10" stroke-linecap="round"/>`);
    w += capAt(T, CX, CAP, b(13) + 0.1, run3, LEX('Make a guess', 58, C.amber), 560);
    w += capAt(T, CX, CAP, W('c3-14', 0, 'remainder') - 0.3, five, `${put(0, -44, 0.92, newWord(0, 0, 1))}${txt(0, 66, 'remainder: what is left', 46, C.amber, 800, 'Lexend')}`, 720, 230);
    w += capAt(T, CX, CAP, five + 0.6, end + 1, LEX('5 loose tablets', 54, C.amber));
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-15: the two operators side by side ----------
  shots.push({ id: 'pair', from: 'c3-15', draw(lt, c) {
    const T = c.t, s0 = A('c3-15', 0), a1 = A('c3-15', 1), a2 = A('c3-15', 2), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyQ', 0.06, 0) + ground(T, 'gQ');
    const big = (op, col, name, inner, g) => `<rect x="-402" y="-272" width="820" height="580" rx="40" fill="#05041A" opacity="0.35"/><rect x="-410" y="-285" width="820" height="580" rx="40" fill="#14113F" stroke="${col}" stroke-width="${f(5 + 6 * g)}"/>${txt(0, -70, op, 210, col, 800, MONO)}${inner}${txt(0, 226, name, 62, '#FFFFFF', 800, 'Lexend')}`;
    const five = Array.from({ length: 5 }, (_, i) => put((i - 2) * 88, 70, 1.25, tablet(seg(T, a2 + 0.6 + i * 0.12, a2 + 0.9 + i * 0.12)))).join('');
    w += shown(T, 510, 420, s0 + 0.1, end + 1, big('//', C.mint, 'full strips', put(0, 70, 1, stripOf(10, 10)), env(T, a1, a2, 0.3, 0.3)));
    w += shown(T, 1410, 420, s0 + 0.3, end + 1, big('%', C.amber, 'loose tablets', five, env(T, a2, end + 1, 0.3, 0.3)));
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-16: put them back together ----------
  shots.push({ id: 'check', from: 'c3-16', draw(lt, c) {
    const T = c.t, s0 = A('c3-16', 0), a1 = A('c3-16', 1), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyK', 0.04, 0) + ground(T, 'gK');
    const tS = W('c3-16', 1, 'strips') - 0.2, tL = W('c3-16', 1, 'loose') - 0.2, tE = W('c3-16', 1, 'same total') - 0.2;
    w += shown(T, 960, 110, s0 + 0.1, end + 1, LEX('Check the answer', 60, C.lilac));
    w += shown(T, 520, 290, tS, end + 1, stripOf(10, 10)) + shown(T, 520, 410, tS + 0.2, end + 1, stripOf(10, 10));
    w += shown(T, 980, 350, tL, end + 1, txt(0, 40, '+', 130, C.lilac, 800));
    w += shown(T, 1370, 350, tL + 0.1, end + 1, tray() + Array.from({ length: 5 }, (_, i) => put((i - 2) * 88, 0, 1, tablet(0.6))).join(''));
    const eq = [['2 * 10', C.mint, 450, tS + 0.5], ['+', C.lilac, 790, tL], ['5', C.amber, 940, tL + 0.3], ['=', C.lilac, 1090, tE], ['25', C.white, 1280, tE + 0.2]];
    eq.forEach(([t, col, x, t0]) => { w += shown(T, x, 640, t0, end + 1, txt(0, 0, t, 130, col, 800, MONO)); });
    w += put(1490, 598, 1.35 * Math.min(1.1, pop(T, tE + 0.8, 0.9)), bigTick(1));
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-17: why the loose tablets matter ----------
  shots.push({ id: 'bag', from: 'c3-17', draw(lt, c) {
    const T = c.t, s0 = A('c3-17', 0), a1 = A('c3-17', 1), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyB', 0.09, 0.02) + ground(T, 'gB');
    const bad = W('c3-17', 1, 'without') - 0.2, fix = A('c3-17', 1) + (E.beat('c3-17').cues[1].dur) + 0.05, okk = T > fix + 0.6;
    const col = okk ? C.mint : T > bad ? RED : C.lilac;
    // the bag: back, contents, front
    const BX = 960, BY = 520, bk = Math.min(1, pop(T, s0, 1.0));
    w += put(BX, BY, bk, `<path d="M-110,-190 Q-110,-330 0,-330 Q110,-330 110,-190" fill="none" stroke="#D9CDB0" stroke-width="16"/>`);
    [0, 1].forEach((j) => { w += put(BX, BY - 210 + j * 66 - 170 * (1 - seg(T, s0 + 0.4 + j * 0.3, s0 + 0.9 + j * 0.3)), 0.8 * bk, stripOf(10, 10)); });
    for (let i = 0; i < 5; i++) {
      const p = move([1590 + (i % 3 - 1) * 74, 620 + Math.floor(i / 3) * 74], [BX + (i - 2) * 74, BY - 60], seg(T, fix + i * 0.07, fix + 0.5 + i * 0.07), 420);
      if (!(T > fix + 0.5 + i * 0.07)) w += put(p[0], p[1], Math.min(1, pop(T, a1 + 0.2 + i * 0.06, 0.9)), tablet(env(T, W('c3-17', 1, 'loose') - 0.2, bad, 0.3, 0.3)));
    }
    w += put(BX, BY, bk, `<path d="M-330,-130 L330,-130 L300,240 L-300,240 Z" fill="#05041A" opacity="0.3" transform="translate(8 12)"/><path d="M-330,-130 L330,-130 L300,240 L-300,240 Z" fill="#FFFDF6" stroke="${col}" stroke-width="8" stroke-linejoin="round"/><rect x="-250" y="-70" width="500" height="80" rx="18" fill="${C.mint}"/>${txt(0, -14, 'CAMPUS PHARMACY', 44, '#0B4A3A', 800)}${txt(0, 90, '25 prescribed', 60, '#14113F', 800, 'Gabarito')}${txt(0, 170, okk ? '25 packed' : '20 packed', 50, okk ? '#0E7A5A' : T > bad ? '#C62828' : '#5A5784', 800, 'Lexend')}`);
    w += capAt(T, 1590, 800, W('c3-17', 1, 'forgets') - 0.1, fix, LEX('left behind', 46, C.amber), 380, 88);
    w += shown(T, 330, 480, bad, fix + 0.5, `${put(0, -100, 1.3, cross(1))}${LEX('5 tablets short', 48, '#FFB3B3')}`);
    w += shown(T, 330, 480, fix + 0.7, end + 1, `${put(0, -100, 1.3, bigTick(1))}${LEX('all 25', 54, C.mint)}`);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-18, 19, 20: thirty tablets; and / still gives a float ----------
  shots.push({ id: 'thirty', from: 'c3-18', draw(lt, c) {
    const T = c.t, end = c.shot.end, s0 = A('c3-18', 0), ch = A('c3-18', 1), gs = A('c3-18', 2), run = A('c3-19', 0) - 0.35, nl = A('c3-19', 1), one = A('c3-20', 0), sh = A('c3-20', 1), fl = A('c3-20', 2);
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyH', 0.03, 0) + ground(T, 'gH');
    const swap = W('c3-18', 1, 'number') - 0.2, toDiv = one + 0.3, run4 = sh - 0.2;
    const lines = [T > swap ? 'tablets = int("30")' : 'tablets = int("25")', T > toDiv ? 'print(tablets / 10)' : 'print(tablets // 10)', T > toDiv ? '' : 'print(tablets % 10)'];
    const hi = [{ line: 0, a: 15, b: 17, col: C.pink, k: env(T, ch, gs + 1, 0.3, 0.3) }, { line: 1, a: 14, b: 15, col: C.pink, k: T > toDiv ? env(T, toDiv, end + 1, 0.2, 0.3) : 0 }];
    let rows = [];
    if (T > run4) rows = [{ s: '3.0', k: seg(T, run4 + 0.5, run4 + 0.9), rng: [{ a: 1, b: 3, col: C.pink, k: env(T, W('c3-20', 1, 'point zero') - 0.2, end + 1, 0.3, 0.3) }] }];
    else if (T > run) rows = ['3', '0'].map((s, j) => ({ s, k: seg(T, run + 0.5 + j * 0.4, run + 0.7 + j * 0.4), op: 1 - seg(T, toDiv - 0.2, toDiv + 0.1), rng: [{ a: 0, b: 1, col: j ? C.amber : C.mint, k: j ? env(T, nl, one, 0.3, 0.3) : env(T, run + 0.7, nl, 0.3, 0.3) }] }));
    const bt = T > run4 ? [run4, run4 + 0.4] : [run, run + 0.4, run + 0.8];
    w += desk(T, s0 - 0.3, { lines, hi, bar: T > run ? stepSlot(T, bt, 0.25) : null, barK: Math.max(env(T, run, nl + 1, 0.15, 0.4), env(T, run4, run4 + 2.4, 0.15, 0.4)), press: press(T, run) + press(T, run4), rows });
    const fill = run + 0.2, sk = seg(T, fill - 0.3, fill + 0.1), TY = 700;
    [0, 1, 2].forEach((j) => { if (sk > 0) w += `<g opacity="${sk.toFixed(3)}">${put(SX, STRIP_Y[j], 1, strip(10, { full: T > fill + 0.75 + j * 0.4 }))}</g>`; });
    const tk = env(T, nl - 0.2, one + 0.4, 0.3, 0.3);
    if (tk > 0) w += `<g opacity="${tk.toFixed(3)}">${put(SX, TY, 1, tray({ dash: true }) + txt(0, 16, 'nothing left', 46, C.amber, 800, 'Lexend'))}</g>`;
    for (let i = 0; i < 30; i++) {
      const p0 = pileAt(i, 30), slot = [slotX(i), STRIP_Y[Math.floor(i / 10)]], pk = seg(T, s0 + 0.5 + i * 0.04, s0 + 0.95 + i * 0.04);
      if (pk <= 0) continue;
      const p = move([p0[0], p0[1] - 420 * (1 - pk) * (1 - pk)], slot, seg(T, fill + i * 0.04, fill + 0.4 + i * 0.04), 70);
      w += put(p[0], p[1], 1, tablet());
    }
    w += cards(T, s0 - 0.2, { v: T > run + 1.6 ? '3' : '?', k: pop(T, run + 1.7, 0.9) }, { v: T > nl + 0.5 ? '0' : '?', k: pop(T, nl + 0.6, 0.9) }, env(T, run, nl, 0.3, 0.3), env(T, nl, one, 0.3, 0.3));
    w += capAt(T, PX, 790, gs - 0.1, run, LEX('Make a guess', 58, C.amber));
    w += capAt(T, PX, 790, W('c3-20', 1, 'three point') - 0.1, fl, `${txt(-140, 22, '30 / 10', 60, '#E0E4FF', 800, MONO)}${txt(48, 22, '=', 60, C.lilac, 800, MONO)}${txt(170, 25, '3.0', 72, C.pink, 800, MONO)}`, 640);
    w += capAt(T, PX, 790, fl, end + 1, `${txt(-230, 26, '/', 84, C.pink, 800, MONO)}${txt(40, 20, 'always a float', 54, '#FFFFFF', 800, 'Lexend')}`, 640);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-21: power ----------
  shots.push({ id: 'power', from: 'c3-21', draw(lt, c) {
    const T = c.t, s0 = A('c3-21', 0), a1 = A('c3-21', 1), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyW', 0.07, 0) + ground(T, 'gW');
    const run = E.beat('c3-21').cues[1].start + E.beat('c3-21').cues[1].dur - 0.5;
    w += put(560, 300, 1.05 * Math.min(1, pop(T, s0 - 0.1, 1.0)), codePanel(T, { lines: [cut('print(2 ** 3)', seg(T, s0 + 0.2, s0 + 1.1))], title: 'program.py', hi: [{ line: 0, a: 8, b: 10, col: C.lilac, k: env(T, W('c3-21', 0, 'double star') - 0.2, end + 1, 0.3, 0.3) }], bar: T > run ? 0 : null, barK: env(T, run, end + 1, 0.15, 0.3), press: press(T, run) }));
    w += put(560, 300 + odY(1, 1) * 1.05, 1.05 * Math.min(1, pop(T, s0 + 0.1, 1.0)), outPanelE(T, [{ s: '8', k: seg(T, run + 0.3, run + 0.5), rng: [{ a: 0, b: 1, col: C.lilac, k: seg(T, run + 0.5, run + 0.9) }] }], 1));
    const tm = W('c3-21', 1, 'small raised') - 0.2;
    w += shown(T, 1450, 330, a1 - 0.1, end + 1, `<rect x="-272" y="-200" width="560" height="400" rx="30" fill="#05041A" opacity="0.35"/><rect x="-280" y="-212" width="560" height="400" rx="30" fill="#1F3B34" stroke="#8B6A3E" stroke-width="12"/>${txt(0, -142, 'In maths', 38, '#BFD8CF', 700, 'Lexend')}${txt(-30, 100, '2', 230, '#F2F2EA', 700)}`);
    w += shown(T, 1530, 290, tm, end + 1, txt(0, 0, '3', 110, C.amber, 800));
    w += capAt(T, 960, 770, tm + 0.7, end + 1, txt(0, 28, '2 * 2 * 2 = 8', 84, C.lilac, 800, MONO), 860, 140);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-22: exam note ----------
  shots.push({ id: 'exam', from: 'c3-22', draw(lt, c) {
    const T = c.t, s0 = A('c3-22', 0), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyE', 0.05, 0.02) + ground(T, 'gE');
    let g = `<rect x="-712" y="-318" width="1440" height="660" rx="14" fill="#05041A" opacity="0.3"/><rect x="-720" y="-330" width="1440" height="660" rx="14" fill="${C.amber}"/>${txt(-660, -250, 'EXAM NOTE: three ways to divide', 44, '#5A3B00', 800, 'Gabarito', 'start')}`;
    [['/', '25 / 10', '2.5', 'division: gives a float', 1], ['//', '25 // 10', '2', 'floor division: whole number', 2], ['%', '25 % 10', '5', 'modulus: the remainder', 3]].forEach(([, ex, res, say, cue], i) => {
      const t0 = A('c3-22', cue), k = seg(T, t0 - 0.1, t0 + 0.35), y = -110 + i * 150;
      if (k > 0) g += `<g opacity="${k.toFixed(3)}" transform="translate(${f((1 - k) * 30)} 0)"><rect x="-670" y="${y - 66}" width="1340" height="124" rx="18" fill="#FFFFFF" opacity="0.35"/>${txt(-630, y + 20, ex, 64, '#2A1A00', 800, MONO, 'start')}${txt(-170, y + 20, res, 72, '#4F2FB8', 800, MONO, 'middle')}${txt(-30, y + 17, say, 46, '#2A1A00', 700, 'Lexend', 'start')}</g>`;
    });
    w += put(960, 480, Math.min(1, pop(T, s0 - 0.2, 1.0)), g);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c3-23: your turn (no answer shown) ----------
  shots.push({ id: 'turn', from: 'c3-23', draw(lt, c) {
    const T = c.t, s0 = A('c3-23', 0), a1 = A('c3-23', 1), a2 = A('c3-23', 2), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyN', 0.04, 0) + ground(T, 'gN');
    w += put(960, 130, 1.1 * Math.min(1.1, pop(T, s0 - 0.1, 0.9)), `<rect x="-190" y="-54" width="380" height="104" rx="52" fill="${C.mint}"/>${txt(0, 18, 'Your turn', 60, '#0B4A3A', 800)}`);
    w += shown(T, 560, 330, W('c3-23', 1, 'new number') - 0.2, end + 1, `<rect x="-290" y="-90" width="580" height="180" rx="30" fill="#14113F" stroke="${C.lilac}" stroke-width="5"/>${put(-190, 0, 1.3, tablet())}${put(-110, 0, 1.3, tablet())}${txt(80, 30, '? tablets', 60, '#FFFFFF', 800, 'Lexend')}`);
    w += shown(T, 1330, 330, W('c3-23', 1, 'smaller') - 0.2, end + 1, put(0, 0, 1.45, strip(5)));
    [['/', C.pink], ['//', C.mint], ['%', C.amber]].forEach(([o, col], i) => { w += shown(T, 600 + i * 360, 620 + 8 * Math.sin(T * 2 + i), a2 + 0.1 + i * 0.25, end + 1, `<rect x="-122" y="-92" width="260" height="200" rx="34" fill="#05041A" opacity="0.35"/><rect x="-130" y="-102" width="260" height="200" rx="34" fill="#14113F" stroke="${col}" stroke-width="7"/>${txt(0, 40, o, 118, col, 800, MONO)}`); });
    w += capAt(T, 960, 850, W('c3-23', 2, 'left over') - 0.3, end + 1, LEX('Which one counts what is left?', 52, '#FFFFFF'), 940, 110);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-4/c3'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'bell', 0.35);
      for (let i = 0; i < 6; i++) add(W('c3-01', 0, 'twenty five') + 0.35 + i * 0.2, 'tick', 0.22);
      add(W('c3-02', 0, 'full strips') - 0.1, 'pop', 0.35); add(W('c3-02', 1, 'loose') - 0.1, 'pop', 0.35);
      add(A('c3-03', 0), 'paper', 0.35, 0.5); add(A('c3-03', 1), 'pop', 0.35);
      add(W('c3-04', 1, 'cannot') - 0.1, 'low', 0.3);
      add(W('c3-05', 1, 'whole number') - 0.3, 'chime', 0.35);
      add(W('c3-06', 1, 'operator') - 0.3, 'title', 0.35);
      for (const i of [1, 2, 3]) add(A('c3-07', i), 'tick', 0.3);
      add(A('c3-09', 0) - 0.15, 'tap', 0.4); add(W('c3-10', 0, 'twice') - 0.2, 'key', 0.4);
      add(A('c3-11', 0) - 0.25, 'tap', 0.4);
      for (let i = 0; i < 10; i++) add(A('c3-11', 1) + 0.3 + i * 0.18, 'tick', 0.2);
      add(A('c3-11', 1) + 2.3, 'chime', 0.4);
      add(A('c3-12', 1), 'key', 0.35);
      add(A('c3-14', 0) - 0.3, 'tap', 0.4); add(A('c3-14', 1) + 0.9, 'chime', 0.4);
      add(A('c3-15', 1), 'pop', 0.3); add(A('c3-15', 2), 'pop', 0.3);
      add(W('c3-16', 1, 'same total') + 0.6, 'chime', 0.4);
      add(W('c3-17', 1, 'without') - 0.2, 'low', 0.3);
      add(W('c3-18', 1, 'number') - 0.2, 'key', 0.4);
      add(A('c3-19', 0) - 0.35, 'tap', 0.4); add(A('c3-19', 1) + 0.6, 'chime', 0.35);
      add(A('c3-20', 1) - 0.2, 'tap', 0.4);
      add(W('c3-21', 1, 'small raised') - 0.2, 'chalk', 0.35, 0.5);
      add(A('c3-22', 0), 'paper', 0.35, 0.5);
      add(A('c3-23', 0), 'chime', 0.4);
      return o;
    },
  };
})();
