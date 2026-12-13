// Chapter 1.2, Episode 4 "Advantages of IDEs": narrator-led, same look as Episodes 1 to 3 (the art kit below is copied from 1-2/c3.js).
// One program in the IDE; five features light up in turn on a checklist (highlighting, auto-completion, error hints,
// one-click run, the debugger stepping the amber bar), two more rows, the one thing an IDE cannot do, and the exam table.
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

  // ---------- shared pieces for Episode 4 ----------
  const FEATS = ['Syntax highlighting', 'Auto-completion', 'Error hints', 'One-click run', 'Debugger', 'Project files', 'Easy installs'];
  const FCOL = [C.cyan, C.pink, RED, C.mint, C.amber, C.lilac, C.orange];
  const L1CUT = C4[0].slice(0, 24) + C4[0].slice(25); // the closing quote mark left out
  // the checklist card: ks[i] = how far row i is filled (0 shows an empty dashed slot); shown[i] = row visible at all
  function checklist(ks, shown) {
    const w = 720, h = 640;
    let s = `<rect x="${-w / 2 + 8}" y="${-h / 2 + 12}" width="${w}" height="${h}" rx="28" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="28" fill="#14113F" stroke="#5B4FC4" stroke-width="4"/>`;
    s += txt(-w / 2 + 40, -h / 2 + 64, 'What an IDE does for you', 36, '#FFFFFF', 800, 'Gabarito', 'start');
    FEATS.forEach((t, i) => {
      const sh = shown[i] ?? 0;
      if (sh <= 0) return;
      const y = -h / 2 + 140 + i * 70, k = ks[i] || 0;
      let g = '';
      if (k <= 0) g += `<rect x="${-w / 2 + 40}" y="${y - 26}" width="${w - 80}" height="52" rx="14" fill="none" stroke="#3A3390" stroke-width="3" stroke-dasharray="10 8"/>${txt(-w / 2 + 70, y + 10, String(i + 1), 28, '#3A3390', 800, MONO)}`;
      else {
        g += `<rect x="${-w / 2 + 40}" y="${y - 26}" width="${w - 80}" height="52" rx="14" fill="${FCOL[i]}" opacity="${(0.16 * E.clamp(k)).toFixed(3)}"/>`;
        g += put(-w / 2 + 72, y, 0.5 * Math.min(1.15, k), bigTick(1));
        g += `<text x="${f(-w / 2 + 110 + (1 - E.clamp(k)) * 20)}" y="${y + 11}" font-family="Lexend" font-weight="700" font-size="32" fill="#FFFFFF" opacity="${E.clamp(k).toFixed(3)}">${E.esc(t)}</text>`;
      }
      s += `<g opacity="${E.clamp(sh).toFixed(3)}">${g}</g>`;
    });
    return s;
  }
  // toolbar extras on the code panel (panel coordinates): a bug button (debugger) and a Step button
  function debugBtns(H, bug, step, press) {
    let s = '';
    if (bug > 0) s += `<g opacity="${E.clamp(bug * 2).toFixed(3)}">${E.glow(TW / 2 - 210, -H / 2 + 38, 50, C.amber, (0.5 * E.clamp(bug)).toFixed(3))}${put(TW / 2 - 210, -H / 2 + 38, 1, `<rect x="-44" y="-25" width="88" height="50" rx="25" fill="${C.amber}"/><ellipse cx="0" cy="3" rx="11" ry="14" fill="#2A1A00"/><circle cx="0" cy="-13" r="6" fill="#2A1A00"/><path d="M-17,-4 L-10,-1 M17,-4 L10,-1 M-17,8 L-10,6 M17,8 L10,6" stroke="#2A1A00" stroke-width="3" stroke-linecap="round"/>`)}</g>`;
    if (step > 0) s += `<g opacity="${E.clamp(step * 2).toFixed(3)}">${put(TW / 2 - 340, -H / 2 + 38, 1 - 0.14 * press, `<rect x="-66" y="-25" width="132" height="50" rx="25" fill="#2B2470" stroke="${C.amber}" stroke-width="3"/><path d="M-44,-8 L-30,4 L-16,-8" stroke="${C.amber}" stroke-width="4" fill="none" stroke-linecap="round"/>${txt(14, 10, 'Step', 26, C.amber, 800)}`)}</g>`;
    return s;
  }

  // ---------- c4-01 .. c4-11: one program, the checklist fills feature by feature ----------
  shots.push({ id: 'list', from: 'c4-01', draw(lt, c) {
    const T = c.t, s0 = A('c4-01', 0), ls = A('c4-01', 1), b2 = A('c4-02', 0), lu = A('c4-02', 1);
    const sh = W('c4-03', 0, 'syntax'), cw = W('c4-03', 1, 'colours');
    const ac = W('c4-04', 0, 'auto'), ty = W('c4-04', 1, 'Type'), sg = W('c4-04', 1, 'suggests'), en = A('c4-04', 2);
    const eh = W('c4-05', 0, 'error'), lo = W('c4-05', 1, 'Leave out'), rw = W('c4-05', 1, 'red wavy');
    const b6 = A('c4-06', 0), oc = W('c4-06', 0, 'one click'), pr = W('c4-06', 1, 'Press Run'), op = W('c4-06', 1, 'output');
    const db = W('c4-07', 0, 'debugger'), lbl = W('c4-07', 1, 'line by line');
    const b8 = A('c4-08', 0), ab = W('c4-08', 0, 'amber bar');
    const b9 = A('c4-09', 0), t1 = W('c4-09', 0, 'move that bar'), t2 = W('c4-09', 0, 'one step'), sw = W('c4-09', 0, 'stop wherever');
    const b10 = A('c4-10', 0), pf = W('c4-10', 1, 'project files'), il = W('c4-10', 1, 'installs');
    const b11 = A('c4-11', 0), wf = W('c4-11', 0, 'write faster'), fm = W('c4-11', 0, 'fewer mistakes'), fb = W('c4-11', 0, 'find bugs'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyL', 0.04, 0.05) + ground(T, 'gL');
    // the lines: Episode 2's missing bracket at the start, auto-completion on line 3, the missing quote mark on line 1
    const line3 = (() => {
      const L = C4[2];
      if (T < ty) return L;
      if (T < ty + 0.3) return L.slice(0, Math.ceil(L.length * (1 - r(T, ty, ty + 0.3))));
      if (T < en + 0.35) return 'pri'.slice(0, Math.ceil(3 * r(T, ty + 0.4, ty + 1.0))) + (T > en + 0.2 ? 'nt' : '');
      return L.slice(0, 5 + Math.ceil((L.length - 5) * r(T, en + 0.45, en + 1.6)));
    })();
    const l1 = T < b2 ? C4[0].slice(0, -1) : (T > lo && T < b6 + 0.1 ? L1CUT : C4[0]);
    const lines = [l1, C4[1], line3];
    const plain = (T < b2 ? 0 : 1) * (1 - r(T, cw - 0.2, cw + 0.6));
    const press = env(T, pr - 0.05, pr + 0.35, 0.08, 0.15);
    const sPress = env(T, t1 - 0.05, t1 + 0.3, 0.08, 0.12) + env(T, t2 - 0.05, t2 + 0.3, 0.08, 0.12);
    const barK = seg(T, ab - 0.2, ab + 0.3) * (1 - seg(T, b10 - 0.2, b10 + 0.3));
    const slot = stepSlot(T, [ab, t1, t2]);
    let g = codePanel(T, { lines, title: 'program.py', press, plain, bar: barK > 0 ? slot : null, barK });
    const H = panelH(3);
    g += debugBtns(H, seg(T, db - 0.2, db + 0.3), seg(T, db + 0.3, db + 0.7), sPress);
    // Episode 2's red wavy line under the open bracket, then the missing quote mark's line
    const wv0 = 1 - seg(T, b2 - 0.4, b2);
    if (wv0 > 0) g += `<g opacity="${wv0.toFixed(3)}">${wavy(TX, TX + (C4[0].length - 1) * FS * CW, lineY(3, 0) + 12)}</g>`;
    const wk = seg(T, rw - 0.2, rw + 0.2) * (1 - seg(T, b6 - 0.2, b6 + 0.1));
    if (wk > 0) {
      g += `<g opacity="${wk.toFixed(3)}">${wavy(TX + 6 * FS * CW, TX + L1CUT.length * FS * CW, lineY(3, 0) + 12)}</g>`;
      g += `<g opacity="${wk.toFixed(3)}">${put(TX + 120, H / 2 + 60, Math.min(1.1, pop(T, rw + 0.2, 0.9)), `<path d="M30,-34 L50,-58 L70,-34 Z" fill="${RED}"/><rect x="-20" y="-34" width="${f(27 * 30 * CW + 60)}" height="68" rx="14" fill="#2B2470" stroke="${RED}" stroke-width="3"/>${txt(10, 10, 'unterminated string literal', 30, '#FFFFFF', 600, MONO, 'start')}`)}</g>`;
    }
    // the auto-completion box under line 3
    const dk = pop(T, sg - 0.1, 0.8) * (1 - seg(T, en + 0.25, en + 0.45));
    if (dk > 0) g += put(TX + 130, lineY(3, 2) + 80, Math.min(1.05, dk), `<rect x="-130" y="-56" width="260" height="112" rx="12" fill="#1E1A5C" stroke="${C.pink}" stroke-width="3"/><rect x="-122" y="-48" width="244" height="48" rx="8" fill="${C.pink}" opacity="${(0.35 + 0.4 * env(T, en - 0.05, en + 0.3, 0.05, 0.1)).toFixed(3)}"/>${txt(-104, -14, 'print', 30, '#FFFFFF', 700, MONO, 'start')}${txt(-104, 38, 'property', 30, '#C9C7FF', 600, MONO, 'start')}`);
    // the output: after Run, then line by line under the debugger
    const runOut = T > pr && T < b8 + 0.4;
    if (runOut) {
      const oo = 1 - seg(T, b8 - 0.2, b8 + 0.3);
      g += `<g transform="translate(0 ${f(odY(3, 3))})" opacity="${oo.toFixed(3)}">${outPanelE(T, OUT3.map((s, j) => ({ s, col: '#FFFFFF', k: seg(T, op + j * 0.25, op + 0.3 + j * 0.25) })), 3)}</g>`;
    }
    if (T > t1 - 0.2) {
      const oi = seg(T, t1 - 0.2, t1) * (1 - seg(T, b10 - 0.2, b10 + 0.3));
      const rows = [{ s: OUT3[0], col: '#FFFFFF', k: seg(T, t1 + 0.1, t1 + 0.4) }, { s: OUT3[1], col: '#FFFFFF', k: seg(T, t2 + 0.1, t2 + 0.4) }, null];
      g += `<g transform="translate(0 ${f(odY(3, 3))})" opacity="${oi.toFixed(3)}">${outPanelE(T, rows, 3)}</g>`;
    }
    // a red stop dot in the margin of line 3
    const sk = pop(T, sw, 0.8) * (1 - seg(T, b10 - 0.2, b10 + 0.3));
    if (sk > 0) g += put(-TW / 2 + 22, lineY(3, 2) - 12, Math.min(1.1, sk), `<circle r="13" fill="${RED}"/>`);
    w += put(580, 460, 0.8 * Math.min(1, pop(T, s0 - 0.3, 1.0)), g);
    // the checklist
    const shown = [b2, b2 + 0.1, b2 + 0.2, b2 + 0.3, b2 + 0.4].map((t0) => seg(T, t0, t0 + 0.3)).concat([seg(T, pf - 0.2, pf + 0.1), seg(T, il - 0.2, il + 0.1)]);
    const ks = [sh, ac, eh, oc, db, pf, il].map((t0) => pop(T, t0, 0.9));
    const ck = pop(T, ls - 0.1, 1.0);
    if (ck > 0) w += put(E.lerp(2300, 1450, Math.min(1, ck)), 500, 0.95, checklist(ks, shown));
    // top notes
    w += tagPill(960, 110, pop(T, s0 + 0.1, 0.9) * (1 - seg(T, ls - 0.3, ls)), 'Episode 2: an IDE caught a missing bracket', '#2B2470', '#E0E4FF', 30);
    w += tagPill(960, 110, pop(T, ab, 0.9) * (1 - seg(T, b9 - 0.3, b9)), 'The amber bar: the line Python runs now', C.amber, '#2A1A00', 30);
    w += tagPill(960, 110, pop(T, b9 + 0.1, 0.9) * (1 - seg(T, b10 - 0.3, b10)), 'Debugger: you move the bar, step by step', C.amber, '#2A1A00', 30);
    w += tagPill(960, 110, pop(T, lbl, 0.9) * (1 - seg(T, b8 - 0.3, b8)), 'Runs line by line to find bugs', C.amber, '#2A1A00', 30);
    // 11: the three gains
    [[wf, 'Write faster', 470], [fm, 'Fewer mistakes', 960], [fb, 'Find bugs sooner', 1450]].forEach(([t0, s, x]) => {
      const k = pop(T, t0, 0.9);
      if (k > 0) w += put(x, 960, Math.min(1.1, k), chip(s, C.amber, '#2A1A00', 38, 'Lexend'));
    });
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-12: the one thing an IDE cannot do ----------
  shots.push({ id: 'needs', from: 'c4-12', draw(lt, c) {
    const T = c.t, b12 = A('c4-12', 0), wp = W('c4-12', 1, 'without Python'), ui = A('c4-12', 2), ep = W('c4-12', 2, 'Episode'), end = c.shot.end;
    const cam = camStill(T, b12, end);
    let w = sky(T, 'skyQ', 0.07, 0) + ground(T, 'gQ');
    const out = r(T, wp - 0.3, wp + 0.6) * (1 - r(T, ui + 0.2, ui + 1.1));
    const lk = Math.min(1, pop(T, b12 - 0.3, 1.0));
    w += put(600, 640, 0.62 * lk, laptop('', 1 - out));
    w += put(600, E.lerp(618, 250, out), 0.62 * lk, interpBox(1, 1 - 0.7 * out), out * 8);
    // a small IDE window whose Run button depends on the interpreter
    const grey = out;
    let ide = win(640, 400, 'program.py', '#0E0C2E', '#2B2470', '#C9C7FF');
    C4.forEach((ln, i) => { ide += `<text x="-280" y="${-60 + i * 56}" font-family="${MONO}" font-weight="600" font-size="24" xml:space="preserve">${spans(ln)}</text>`; });
    ide += put(200, 140, 1, `<rect x="-72" y="-28" width="144" height="56" rx="28" fill="${E.mix(C.mint, '#55537A', grey)}"/><path d="M-44,-13 L-44,13 L-22,0Z" fill="${E.mix('#0B4A3A', '#2B2470', grey)}"/>${txt(16, 10, 'Run', 30, E.mix('#0B4A3A', '#2B2470', grey), 800)}`);
    if (grey > 0.05) ide += `<g opacity="${E.clamp(grey).toFixed(3)}"><path d="M164,104 L236,176 M236,104 L164,176" stroke="${RED}" stroke-width="10" stroke-linecap="round"/></g>`;
    w += put(1380, 520, Math.min(1, pop(T, b12 + 0.2, 1.0)), ide);
    w += tagPill(960, 110, pop(T, b12 + 0.1, 0.9), 'One thing an IDE cannot do', RED, '#2A0000', 34);
    w += tagPill(960, 960, pop(T, wp, 0.9) * (1 - seg(T, ui - 0.3, ui)), 'No Python installed: nothing runs', RED, '#2A0000', 32);
    w += tagPill(960, 960, pop(T, ep - 0.3, 0.9), 'The IDE uses the interpreter from Episode 1', C.amber, '#2A1A00', 32);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-13 .. c4-14: the exam table, then the NOT-an-advantage note ----------
  const TROWS = ['Syntax highlighting (colours)', 'Auto-completion (suggestions)', 'Error hints while you type', 'Run with one click', 'Debugger (line by line)', 'Project and file management', 'Install libraries and extensions'];
  function examTable(T, xs, ts) {
    const w = 1400, h = 640;
    let s = `<rect x="${-w / 2 + 8}" y="${-h / 2 + 12}" width="${w}" height="${h}" rx="28" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="28" fill="#14113F" stroke="#5B4FC4" stroke-width="4"/>`;
    s += txt(-w / 2 + 50, -h / 2 + 70, 'Feature', 32, '#9A98C8', 800, 'Gabarito', 'start') + txt(250, -h / 2 + 70, 'Text editor', 32, '#9A98C8', 800) + txt(520, -h / 2 + 70, 'IDE', 32, C.amber, 800);
    s += `<path d="M${-w / 2 + 30},${-h / 2 + 100} L${w / 2 - 30},${-h / 2 + 100}" stroke="#3A3390" stroke-width="3"/>`;
    TROWS.forEach((t, i) => {
      const y = -h / 2 + 160 + i * 66;
      if (i % 2 === 0) s += `<rect x="${-w / 2 + 20}" y="${y - 38}" width="${w - 40}" height="62" rx="12" fill="#1B1752"/>`;
      s += txt(-w / 2 + 50, y + 4, E.esc(t), 32, '#FFFFFF', 600, 'Lexend', 'start');
      if (xs[i] > 0) s += put(250, y - 6, 0.45 * Math.min(1.15, xs[i]), `<circle r="40" fill="${RED}"/><path d="M-15,-15 L15,15 M15,-15 L-15,15" stroke="#2A0000" stroke-width="9" stroke-linecap="round"/>`);
      if (ts[i] > 0) s += put(520, y - 6, 0.45 * Math.min(1.15, ts[i]), bigTick(1));
    });
    return s;
  }
  shots.push({ id: 'exam', from: 'c4-13', draw(lt, c) {
    const T = c.t, b13 = A('c4-13', 0), nn = W('c4-13', 1, 'none'), ha = W('c4-13', 2, 'them all');
    const b14 = A('c4-14', 0), na = W('c4-14', 0, 'NOT'), wo = W('c4-14', 0, 'without Python'), end = c.shot.end;
    const cam = camStill(T, b13, end);
    let w = sky(T, 'skyE4', 0.05, 0.08);
    const tOut = 1 - seg(T, b14 - 0.2, b14 + 0.3);
    if (tOut > 0) {
      const xs = TROWS.map((_, i) => pop(T, nn + i * 0.12, 0.8)), ts = TROWS.map((_, i) => pop(T, ha + i * 0.12, 0.8));
      w += `<g opacity="${tOut.toFixed(3)}">${put(960, 560, 0.95 * Math.min(1, pop(T, b13 - 0.2, 1.0)), examTable(T, xs, ts))}</g>`;
      w += tagPill(960, 110, pop(T, b13 + 0.1, 0.9) * tOut, 'For the exam: a favourite table', C.amber, '#2A1A00', 34);
    }
    if (T > b14 - 0.3) {
      const ks = [seg(T, na - 0.2, na + 0.3), seg(T, wo - 0.2, wo + 0.3)];
      w += shown(T, 960, 520, b14, end + 1, sticky(['NOT an advantage:', 'running code without Python installed'].map(E.esc), ks, 560), -2);
    }
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c4-15: no laptop, only a phone? ----------
  shots.push({ id: 'end', from: 'c4-15', draw(lt, c) {
    const T = c.t, b15 = A('c4-15', 0), op = W('c4-15', 0, 'only a phone'), nx = A('c4-15', 1), end = c.shot.end;
    const cam = camStill(T, b15, end);
    let w = sky(T, 'skyX', 0.05, 0) + ground(T, 'gX');
    const lo = 1 - seg(T, op - 0.6, op);
    if (lo > 0) w += `<g opacity="${lo.toFixed(3)}">${put(960, 640, 0.62 * Math.min(1, pop(T, b15 - 0.3, 1.0)), laptop(`<g transform="translate(0 -35)">${interpBox(1, 1)}</g>`, 1))}</g>`;
    const pk = r(T, op - 0.3, op + 0.6);
    if (pk > 0) w += put(960, E.lerp(900, 560, E.ease.io(pk)), 0.9, `<rect x="-130" y="-250" width="260" height="500" rx="40" fill="#6E62F5"/><rect x="-112" y="-220" width="224" height="430" rx="22" fill="#14113F"/><rect x="-30" y="-238" width="60" height="8" rx="4" fill="#2B2470"/>${txt(0, 60, '?', 180, C.amber, 800)}`, 4 * Math.sin(T * 2));
    w += tagPill(960, 140, pop(T, b15 + 0.1, 0.9), 'No laptop? Only a phone?', C.amber, '#2A1A00', 34);
    w += tagPill(960, 1000, pop(T, nx, 0.9), 'Next: no laptop? Use the browser', '#2B2470', '#E0E4FF', 30);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-2/c4'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(A('c4-01', 1), 'whoosh', 0.3, 0.6);
      add(W('c4-03', 0, 'syntax'), 'tick', 0.4); add(W('c4-03', 1, 'colours'), 'chime', 0.3);
      add(W('c4-04', 0, 'auto'), 'tick', 0.4);
      add(W('c4-04', 1, 'Type') + 0.4, 'key', 0.35, 0.6);
      add(W('c4-04', 1, 'suggests'), 'pop', 0.35);
      add(A('c4-04', 2) + 0.1, 'tap', 0.5);
      add(A('c4-04', 2) + 0.5, 'key', 0.3, 1.1);
      add(W('c4-05', 0, 'error'), 'tick', 0.4);
      add(W('c4-05', 1, 'red wavy'), 'low', 0.35);
      add(W('c4-06', 0, 'one click'), 'tick', 0.4);
      add(W('c4-06', 1, 'Press Run'), 'tap', 0.55);
      add(W('c4-06', 1, 'output'), 'tick', 0.35);
      add(W('c4-07', 0, 'debugger'), 'tick', 0.4);
      add(W('c4-08', 0, 'amber bar'), 'chime', 0.3);
      add(W('c4-09', 0, 'move that bar'), 'tap', 0.5); add(W('c4-09', 0, 'one step'), 'tap', 0.5);
      add(W('c4-09', 0, 'stop wherever'), 'pop', 0.4);
      add(W('c4-10', 1, 'project files'), 'tick', 0.4); add(W('c4-10', 1, 'installs'), 'tick', 0.4);
      add(W('c4-11', 0, 'write faster'), 'pop', 0.35); add(W('c4-11', 0, 'fewer mistakes'), 'pop', 0.35); add(W('c4-11', 0, 'find bugs'), 'pop', 0.35);
      add(W('c4-12', 1, 'without Python'), 'low', 0.4);
      add(A('c4-12', 2) + 0.4, 'chime', 0.35);
      add(A('c4-13', 0), 'paper', 0.45, 0.6);
      add(W('c4-13', 2, 'them all'), 'chime', 0.3);
      add(A('c4-14', 0), 'paper', 0.5, 0.6);
      add(W('c4-15', 0, 'only a phone'), 'whoosh', 0.3, 0.8);
      add(A('c4-15', 1), 'chime', 0.4);
      return o;
    },
  };
})();
