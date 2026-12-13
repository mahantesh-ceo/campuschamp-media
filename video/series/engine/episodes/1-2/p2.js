// Chapter 1.2, Episode 9 "Setup check report" (practice): narrator-led, same look as Episodes 1 to 8 (the art kit below is copied from 1-2/p1.js).
// Sets the task: a four-line report printed exactly, spaces included, with Python calculating the test sum. The solution lines are never shown.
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

  // ---------- shared pieces for Episode 9 ----------
  const REPORT = ['=== SETUP CHECK ===', 'Python  : installed', 'IDE     : VS Code', 'Test sum: 500'];
  const STARTER = '# Setup check report';
  const cross = (k) => (k > 0 ? `<circle r="40" fill="${RED}"/><path d="M-15,-15 L15,15 M15,-15 L-15,15" stroke="#2A0000" stroke-width="9" stroke-linecap="round"/>` : '');
  const cursorAt = (T, x, y, h = 40) => (Math.floor(T * 2.2) % 2 === 0 ? `<rect x="${f(x)}" y="${f(y - h + 8)}" width="20" height="${h}" fill="${C.amber}"/>` : '');
  const RF = 50, RCW = RF * CW, RX = -300, RY = (i) => -70 + i * 72;
  const rx = (col) => RX + col * RCW;
  // the report task card; o: glow[i] per line, colon (0..1), dots (0..1), counts (0..1), vs, sum
  function reportCard(T, o = {}) {
    let s = `<rect x="-440" y="-226" width="900" height="470" rx="30" fill="#05041A" opacity="0.35"/><rect x="-450" y="-240" width="900" height="470" rx="30" fill="#14113F" stroke="${C.amber}" stroke-width="5"/>`;
    s += put(-340, -182, 1, chip('TASK', C.amber, '#2A1A00', 30, 'Gabarito')) + txt(-262, -172, 'Print this report exactly:', 34, '#E0E4FF', 600, 'Lexend', 'start');
    REPORT.forEach((ln, i) => { const g = o.glow ? o.glow[i] : 0; if (g > 0) s += `<rect x="${f(rx(0) - 12)}" y="${f(RY(i) - 46)}" width="${f(ln.length * RCW + 24)}" height="62" rx="12" fill="${C.amber}" opacity="${(0.28 * E.clamp(g)).toFixed(3)}"/>`; });
    if (o.vs > 0) s += `<rect x="${f(rx(10) - 6)}" y="${f(RY(2) - 46)}" width="${f(7 * RCW + 12)}" height="62" rx="12" fill="${C.cyan}" opacity="${(0.4 * E.clamp(o.vs)).toFixed(3)}"/>`;
    if (o.sum > 0) s += `<rect x="${f(rx(10) - 8)}" y="${f(RY(3) - 48)}" width="${f(3 * RCW + 16)}" height="66" rx="12" fill="none" stroke="${C.pink}" stroke-width="5" opacity="${E.clamp(o.sum).toFixed(3)}"/>`;
    if (o.colon > 0) { const x = rx(8) + RCW / 2, k = E.clamp(o.colon); s += `<rect x="${f(x - RCW / 2 - 2)}" y="${f(RY(1) - 50)}" width="${f(RCW + 4)}" height="${f((RY(3) - RY(1) + 66) * k)}" rx="10" fill="${C.amber}" opacity="0.35"/>`; }
    REPORT.forEach((ln, i) => { s += `<text x="${f(rx(0))}" y="${f(RY(i))}" font-family="${MONO}" font-weight="700" font-size="${RF}" fill="#FFFFFF" xml:space="preserve" style="font-variant-ligatures:none">${E.esc(ln)}</text>`; });
    if (o.dots > 0) [[1, [6, 7]], [2, [3, 4, 5, 6, 7]]].forEach(([i, cols]) => cols.forEach((col, j) => { const k = E.clamp(o.dots * 6 - j); if (k > 0) s += `<circle cx="${f(rx(col) + RCW / 2)}" cy="${f(RY(i) - 12)}" r="${f(6 * k)}" fill="${C.amber}"/>`; }));
    if (o.counts > 0) [['2', 1], ['5', 2], ['0', 3]].forEach(([n, i], j) => { const k = pop(o.counts, j * 0.3, 0.8); if (k > 0) s += put(370, RY(i) - 14, Math.min(1.1, k), `<circle r="26" fill="${C.amber}"/>${txt(0, 11, n, 32, '#2A1A00', 800, MONO)}`); });
    return s;
  }

  // ---------- p2-01: Episode 6's output; your report ----------
  shots.push({ id: 'intro', from: 'p2-01', draw(lt, c) {
    const T = c.t, s0 = A('p2-01', 0), nw = A('p2-01', 1), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyI', 0.03, 0.04) + ground(T, 'gI');
    const OUTW = ['Python is installed!', 'Test sum: 500', 'All set for BP101T'];
    w += put(960, 460, 0.95 * Math.min(1, pop(T, s0 - 0.3, 1.0)), outPanelE(T, typeRows(T, OUTW, s0 + 0.4, '#FFFFFF', 0.4, 0.4), 3));
    w += tagPill(960, 110, pop(T, s0 + 0.1, 0.9), 'Episode 6: the setup check worked', '#2B2470', '#E0E4FF', 32);
    w += tagPill(960, 800, pop(T, nw, 0.9), 'Now: your own report', C.amber, '#2A1A00', 40);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- p2-02 .. p2-06: the report, the colons and the spaces ----------
  shots.push({ id: 'task', from: 'p2-02', draw(lt, c) {
    const T = c.t, b2 = A('p2-02', 0), fl = W('p2-02', 1, 'four lines'), b3 = A('p2-03', 0), tl = W('p2-03', 0, 'title'), th = W('p2-03', 0, 'three');
    const b4 = A('p2-04', 0), co = W('p2-04', 0, 'colons'), sp = W('p2-04', 1, 'spaces'), b5 = A('p2-05', 0), cn = W('p2-05', 0, 'count');
    const b6 = A('p2-06', 0), vs = W('p2-06', 0, 'VS Code'), end = c.shot.end;
    const cam = camStill(T, b2, end);
    let w = sky(T, 'skyT', 0.05, 0) + ground(T, 'gT');
    const off = (1 - seg(T, b4 - 0.3, b4));
    const glow = [seg(T, tl - 0.2, tl + 0.2) * off, ...[0, 1, 2].map((j) => seg(T, th + 0.2 + j * 0.4, th + 0.5 + j * 0.4) * off)];
    const o = { glow, colon: r(T, co - 0.1, co + 0.6), dots: r(T, sp - 0.2, sp + 0.8), counts: T > cn - 0.2 ? T - (cn - 0.2) : 0, vs: seg(T, vs - 0.2, vs + 0.2) };
    w += put(960, 500, Math.min(1, pop(T, b2 + 0.1, 1.0)), reportCard(T, o));
    w += shown(T, 960, 860, fl, b3, chip('4 lines', '#2B2470', '#E0E4FF', 34, 'Lexend'));
    w += shown(T, 960, 860, co + 0.4, b5, chip('Colons in a single column', C.amber, '#2A1A00', 32, 'Lexend'));
    w += shown(T, 960, 860, cn + 0.5, b6, chip('Spaces inside quotes count', C.amber, '#2A1A00', 32, 'Lexend'));
    w += shown(T, 960, 860, vs + 0.3, end + 1, chip('Print it as shown', C.cyan, '#0B2A4A', 32, 'Lexend'));
    w += tagPill(960, 110, pop(T, b2 + 0.1, 0.9) * (1 - seg(T, b4 - 0.3, b4)), 'Your task: a setup check report', C.amber, '#2A1A00', 34);
    w += tagPill(960, 110, pop(T, b4 + 0.1, 0.9) * (1 - seg(T, b6 - 0.3, b6)), 'Look at the colons', C.amber, '#2A1A00', 34);
    w += tagPill(960, 110, pop(T, b6 + 0.1, 0.9), 'Keep the IDE line as it is', C.cyan, '#0B2A4A', 34);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- p2-07 .. p2-09: Python must work out the sum ----------
  shots.push({ id: 'rule', from: 'p2-07', draw(lt, c) {
    const T = c.t, b7 = A('p2-07', 0), ts = W('p2-07', 1, 'test sum'), b8 = A('p2-08', 0), an = W('p2-08', 0, 'answer'), si = W('p2-08', 1, 'sum itself');
    const b9 = A('p2-09', 0), end = c.shot.end;
    const cam = camStill(T, b7, end);
    let w = sky(T, 'skyR', 0.06, 0) + ground(T, 'gR');
    w += put(960, 360, 0.72 * Math.min(1, pop(T, b7 - 0.2, 1.0)), reportCard(T, { glow: [0, 0, 0, seg(T, ts - 0.2, ts + 0.2)], sum: seg(T, ts + 0.2, ts + 0.6) }));
    const k1 = pop(T, an - 0.1, 0.9), k2 = pop(T, si, 0.9);
    if (k1 > 0) w += put(620, 720, Math.min(1.08, k1), `<rect x="-250" y="-90" width="500" height="180" rx="24" fill="#2A1424" stroke="${RED}" stroke-width="4"/>${txt(-60, 10, '500', 64, '#FFD9D9', 800, MONO)}${txt(-60, 62, 'typed by hand', 26, '#FFB3B3', 600, 'Lexend')}<g transform="translate(150 0) scale(0.9)">${cross(pop(T, an + 0.5, 0.8))}</g>`);
    if (k2 > 0) w += put(1300, 720, Math.min(1.08, k2), `<rect x="-300" y="-90" width="600" height="180" rx="24" fill="#10302A" stroke="${C.mint}" stroke-width="4"/>${txt(-70, 10, '250 + 250', 60, '#FFFFFF', 800, MONO)}${txt(-70, 62, 'worked out by Python', 26, C.mint, 600, 'Lexend')}<g transform="translate(210 0) scale(0.9)">${bigTick(pop(T, si + 0.8, 0.8))}</g>`);
    w += tagPill(960, 110, pop(T, b7 + 0.1, 0.9) * (1 - seg(T, b9 - 0.3, b9)), 'The important rule: Python does the sum', C.pink, '#3A0A24', 32);
    w += tagPill(960, 110, pop(T, b9 + 0.1, 0.9), 'Episode 6: text and a sum on the same line', '#2B2470', '#E0E4FF', 30);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- p2-10: Campus Pharmacy totals are calculated ----------
  shots.push({ id: 'pharmacy', from: 'p2-10', draw(lt, c) {
    const T = c.t, b10 = A('p2-10', 0), hd = W('p2-10', 0, 'in his head'), sw = A('p2-10', 1), end = c.shot.end;
    const cam = camStill(T, b10, end);
    let w = sky(T, 'skyP', 0.08, 0) + ground(T, 'gP');
    const k = pop(T, b10 + 0.1, 1.0);
    if (k > 0) {
      let g = `<rect x="-400" y="-250" width="800" height="500" rx="24" fill="#05041A" opacity="0.35" transform="translate(10 14)"/><rect x="-400" y="-250" width="800" height="500" rx="24" fill="#F7F3E8"/>
        <rect x="-400" y="-250" width="800" height="76" rx="24" fill="${C.mint}"/>${txt(0, -200, 'CAMPUS PHARMACY · STOCK', 30, '#0B4A3A', 800)}`;
      [['Morning delivery', '120 strips'], ['Afternoon delivery', '80 strips']].forEach(([a, b], i) => { g += txt(-350, -90 + i * 80, a, 34, '#2B2470', 600, 'Lexend', 'start') + txt(340, -90 + i * 80, b, 34, '#2B2470', 700, MONO, 'end'); });
      g += `<path d="M-350,40 L350,40" stroke="#2B2470" stroke-width="3"/>`;
      const tk = seg(T, sw, sw + 0.6);
      g += txt(-350, 120, 'Total', 40, '#2B2470', 800, 'Lexend', 'start') + `<text x="340" y="120" font-family="${MONO}" font-weight="800" font-size="40" fill="#0B4A3A" text-anchor="end" opacity="${tk.toFixed(3)}">200 strips</text>`;
      if (tk > 0) g += `<rect x="20" y="70" width="340" height="72" rx="14" fill="${C.mint}" opacity="${(0.3 * tk).toFixed(3)}"/>`;
      g += txt(0, 210, tk > 0.5 ? 'worked out by the software' : '', 28, '#0B4A3A', 600, 'Lexend');
      w += put(860, 520, Math.min(1, k), g);
    }
    // a thought bubble with a crossed-out head sum
    const hk = pop(T, hd - 0.2, 0.9);
    if (hk > 0) w += put(1520, 380, Math.min(1.08, hk), `<ellipse cx="0" cy="0" rx="190" ry="110" fill="#E0E4FF"/><circle cx="-120" cy="130" r="22" fill="#E0E4FF"/><circle cx="-160" cy="180" r="12" fill="#E0E4FF"/>${txt(-20, 18, '120 + 80 = ?', 40, '#2B2470', 800, MONO)}<g transform="translate(150 -70) scale(0.7)">${cross(1)}</g>`);
    if (pop(T, sw + 0.5, 0.8) > 0) w += put(1520, 700, Math.min(1.1, pop(T, sw + 0.5, 0.8)), chip('Calculated, never guessed', C.mint, '#0B4A3A', 32, 'Lexend'));
    w += tagPill(960, 110, pop(T, b10 + 0.1, 0.9), 'Campus Pharmacy: every total is calculated', '#2B2470', '#E0E4FF', 32);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- p2-11 .. p2-12: write, run, compare; count the spaces ----------
  shots.push({ id: 'steps', from: 'p2-11', draw(lt, c) {
    const T = c.t, b11 = A('p2-11', 0), pr = W('p2-11', 1, 'Press Run'), cm = W('p2-11', 1, 'compare'), b12 = A('p2-12', 0), cs = W('p2-12', 0, 'count the spaces'), end = c.shot.end;
    const cam = camStill(T, b11, end);
    let w = sky(T, 'skyS', 0.04, 0.02) + ground(T, 'gS');
    let g = codePanel(T, { lines: [STARTER, ''], title: 'report.py', press: env(T, pr - 0.1, pr + 0.3, 0.08, 0.15), bar: 1, barK: 1 });
    g += cursorAt(T, TX, lineY(2, 1));
    if (T > pr) g += `<g transform="translate(0 ${f(odY(2, 1))})" opacity="${seg(T, pr, pr + 0.4).toFixed(3)}">${outPanelE(T, [], 1)}${txt(0, 30, '?', 72, C.amber, 800)}</g>`;
    w += put(600, 440, 0.86 * Math.min(1, pop(T, b11 - 0.2, 1.0)), g);
    w += put(1460, 330, 0.5 * Math.min(1, pop(T, cm - 0.3, 1.0)), reportCard(T, { colon: T > b12 ? 1 : 0 }));
    // 12: a line with the colon out of place, against the card's line
    if (T > b12 - 0.2) {
      const k = pop(T, b12, 0.9), ck = seg(T, cs - 0.2, cs + 0.6);
      let s = `<rect x="-330" y="-100" width="660" height="200" rx="20" fill="#14113F" stroke="#5B4FC4" stroke-width="3"/>`;
      s += `<text x="-290" y="-24" font-family="${MONO}" font-weight="700" font-size="40" fill="${RED}" xml:space="preserve">Python : installed</text>`;
      s += `<text x="-290" y="60" font-family="${MONO}" font-weight="700" font-size="40" fill="${C.mint}" xml:space="preserve">Python  : installed</text>`;
      const cw = 40 * CW;
      if (ck > 0) [[-24, [6]], [60, [6, 7]]].forEach(([y, cols]) => cols.forEach((col) => { s += `<circle cx="${f(-290 + col * cw + cw / 2)}" cy="${f(y - 12)}" r="6" fill="${C.amber}" opacity="${ck.toFixed(3)}"/>`; }));
      s += put(270, -36, 0.55, cross(1)) + put(270, 48, 0.55, bigTick(1));
      w += put(1460, 720, Math.min(1.06, k), s);
    }
    w += tagPill(960, 110, pop(T, b11 + 0.1, 0.9) * (1 - seg(T, b12 - 0.3, b12)), 'Write, run, compare every line', '#2B2470', '#E0E4FF', 32);
    w += tagPill(960, 110, pop(T, b12 + 0.1, 0.9), 'Colon out of place? Count the spaces', C.amber, '#2A1A00', 32);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- p2-13: your turn ----------
  shots.push({ id: 'end', from: 'p2-13', draw(lt, c) {
    const T = c.t, b13 = A('p2-13', 0), end = c.shot.end;
    const cam = camStill(T, b13, end);
    let w = sky(T, 'skyX', 0.05, 0) + ground(T, 'gX');
    let g = codePanel(T, { lines: [STARTER, ''], title: 'report.py', bar: 1, barK: 1 });
    g += cursorAt(T, TX, lineY(2, 1));
    w += put(600, 470, 0.8 * Math.min(1, pop(T, b13 - 0.3, 1.0)), g);
    w += put(1460, 430, 0.6 * Math.min(1, pop(T, b13, 1.0)), reportCard(T, {}));
    w += put(1460, 640, Math.min(1.1, pop(T, b13 + 0.5, 0.9)), chip('PRACTICE', C.amber, '#2A1A00', 34, 'Gabarito'));
    w += tagPill(960, 110, pop(T, b13 + 0.1, 0.9), 'Your turn: Python does the sum', C.amber, '#2A1A00', 34);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-2/p2'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(A('p2-01', 1), 'chime', 0.35);
      add(A('p2-02', 0) + 0.1, 'paper', 0.4, 0.5);
      add(W('p2-04', 0, 'colons'), 'chalk', 0.3, 0.6);
      add(W('p2-04', 1, 'spaces'), 'tick', 0.3);
      add(W('p2-05', 0, 'count'), 'tick', 0.35);
      add(W('p2-06', 0, 'VS Code'), 'pop', 0.3);
      add(W('p2-07', 1, 'test sum'), 'bell', 0.3);
      add(W('p2-08', 0, 'answer') + 0.5, 'low', 0.35);
      add(W('p2-08', 1, 'sum itself') + 0.8, 'chime', 0.35);
      add(A('p2-10', 0), 'paper', 0.4, 0.5);
      add(A('p2-10', 1), 'chime', 0.3);
      add(W('p2-11', 1, 'Press Run'), 'tap', 0.45);
      add(A('p2-12', 0), 'pop', 0.35);
      add(A('p2-13', 0), 'chime', 0.4);
      return o;
    },
  };
})();
