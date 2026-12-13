// Episode 10 "Summary": narrator-led, same look as Episodes 1-9 (the art kit below is copied from p3.js).
// The Episode 9 bug is solved on screen (case-sensitive), then a strip of ten episode tiles walks back through the
// chapter in order, ending on the amber bar: one line at a time, top to bottom. Then the next lesson is named.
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

  // ---------- shared pieces for Episode 9 ----------
  const LBL = ['======== CAMPUS PHARMACY ========', 'Patient   : Ananya', 'Drug      : Amoxicillin', 'Strength  : 250 mg', 'Frequency : 3 times a day', 'Daily dose: 750 mg', '================================='];
  const STARTER = 'Print("Drug: Amoxicillin")', GOAL = 'Drug: Amoxicillin';
  const bigTick = (k) => (k > 0 ? `<circle r="40" fill="${C.mint}"/><path d="M-18,2 L-5,15 L20,-12" fill="none" stroke="#0B4A3A" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>` : '');
  function magnifier(k = 1) {
    return `<g opacity="${E.clamp(k).toFixed(3)}"><circle r="54" fill="#BFE9FF" opacity="0.18"/><circle r="54" fill="none" stroke="${C.amber}" stroke-width="10"/>
      <path d="M38,38 L92,92" stroke="${C.amber}" stroke-width="18" stroke-linecap="round"/><path d="M-26,-30 q14,-14 34,-10" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="0.6"/></g>`;
  }
  // the task card: TASK 3, fix it so it prints, and the goal in a code box
  function taskCard3(w = 1180) {
    const sz = 44, tw = GOAL.length * sz * CW;
    let s = `<rect x="${-w / 2 + 10}" y="-64" width="${w}" height="140" rx="30" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="-76" width="${w}" height="140" rx="30" fill="#14113F" stroke="${C.amber}" stroke-width="4"/>`;
    s += pill(-w / 2 + 120, -6, 1, 'TASK 3', C.amber, '#2A1A00', 34);
    s += txt(-w / 2 + 226, 6, 'Fix it so it prints:', 38, '#E0E4FF', 600, 'Lexend', 'start');
    const bx = w / 2 - tw - 70;
    s += `<rect x="${f(bx - 24)}" y="-42" width="${f(tw + 48)}" height="72" rx="16" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="3"/>`;
    s += `<text x="${f(bx)}" y="8" font-family="${MONO}" font-weight="600" font-size="${sz}" fill="#FFFFFF" xml:space="preserve">${E.esc(GOAL)}</text>`;
    return s;
  }

  // ---------- shared pieces for Episode 10 ----------
  const FIXED = 'print("Drug: Amoxicillin")';
  const ERR = ['Traceback (most recent call last):', '  File "program.py", line 1, in <module>', '    Print("Drug: Amoxicillin")', '    ^^^^^', "NameError: name 'Print' is not defined. Did you mean: 'print'?"];
  const C4 = ['print("Drug: Paracetamol")', 'print("Strength:", 500, "mg")', 'print("Daily dose:", 500 * 3, "mg")'];
  const OUT3 = ['Drug: Paracetamol', 'Strength: 500 mg', 'Daily dose: 1500 mg'];
  const NAMEERR = ['print("Patient: Ravi")', 'print("Weight:", weight)', 'print("Dose calculated")'];
  const SYNTAX = ['print("Line 1")', 'print("Line 2"', 'print("Line 3")'];
  const HELLO = 'Hello, I am a future pharmacist!';
  const TILES = ['Program', 'Language', 'Python', 'Interpreter', 'Watch it run', 'Errors', 'Say hello', 'Label', 'Find the bug', 'Summary'];
  const TILE_COL = [C.cyan, C.pink, C.orange, C.amber, C.mint, C.lilac, C.cyan, C.pink, C.orange, C.mint];

  // a wide output panel with its own width and font size (the error's last line is long)
  function outPanelW(rows, n, w, os, red = 0) {
    const lh = os * 1.5, H = 70 + n * lh, bc = E.mix(C.mint, RED, E.clamp(red)), ox = -w / 2 + 32, cw = os * CW;
    let s = `<rect x="${-w / 2}" y="${f(-H / 2)}" width="${w}" height="${f(H)}" rx="24" fill="#14113F" stroke="${bc}" stroke-width="3"/>`;
    s += txt(-w / 2 + 28, -H / 2 + 34, 'OUTPUT', 22, bc, 800, 'Gabarito', 'start');
    rows.forEach((oo, i) => {
      if (!oo || oo.k <= 0) return;
      const y = -H / 2 + 50 + (i + 1) * lh - 8, nn = Math.ceil(oo.s.length * E.clamp(oo.k)), op = oo.op ?? 1;
      (oo.rng || []).forEach((g) => { if (g.k > 0) s += `<rect x="${f(ox + g.a * cw - 5)}" y="${f(y - os * 1.05)}" width="${f((g.b - g.a) * cw + 10)}" height="${f(os * 1.4)}" rx="10" fill="${g.col || C.amber}" opacity="${(0.45 * E.clamp(g.k)).toFixed(3)}"/>`; });
      s += `<text x="${f(ox)}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="${os}" fill="${oo.col || '#FFFFFF'}" xml:space="preserve" opacity="${op.toFixed(3)}">${E.esc(oo.s.slice(0, nn))}</text>`;
    });
    return s;
  }
  const WP = 1560, WOS = 30, WH = 70 + 5 * WOS * 1.5;
  // a new word with its own size, letter by letter, and its meaning
  function newWordAt(T, word, desc, tin, x, y, size) {
    if (T < tin - 0.4) return '';
    let s = newWord(x, y - 140, pop(T, tin - 0.3, 0.9)) + bigWord(T, word, x, y, size, tin - 0.05, 0.035);
    const mk = r(T, tin + 0.5, tin + 1.1);
    desc.forEach((d, i) => { s += txt(x, y + 80 + i * 46, E.esc(d), 32, '#E0E4FF', 600, 'Lexend', 'middle', mk); });
    return s;
  }
  // one episode tile in the strip
  function tile(i, act, k) {
    if (k <= 0) return '';
    const col = TILE_COL[i], a = E.clamp(act);
    return put(0, 0, Math.min(1.1, k), `<rect x="-70" y="-48" width="140" height="96" rx="20" fill="${E.mix('#14113F', darken(col, 0.55), a)}" stroke="${E.mix('#3A3480', col, 0.35 + 0.65 * a)}" stroke-width="${f(3 + 2 * a)}"/>
      ${txt(0, 4, String(i + 1), 44, E.mix('#8B87F5', col, a), 800)}${txt(0, 36, E.esc(TILES[i]), 17, E.mix('#9A98C8', '#FFFFFF', a), 700, 'Lexend')}`);
  }
  const tileX = (i) => 960 + (i - 4.5) * 162;
  // a little prescription slip
  function rxSlip(T, k3) {
    let s = `<rect x="-228" y="-268" width="470" height="560" rx="22" fill="#05041A" opacity="0.35"/><rect x="-240" y="-280" width="480" height="560" rx="22" fill="#F7F3E8"/>
      <rect x="-240" y="-280" width="480" height="92" rx="22" fill="${C.cyan}"/><rect x="-240" y="-210" width="480" height="22" fill="${C.cyan}"/>
      ${txt(0, -222, 'CAMPUS PHARMACY', 34, '#0B2A4A', 800)}${txt(-190, -110, 'Rx', 64, '#2B2470', 800, 'Gabarito', 'start')}`;
    ['Paracetamol 500 mg', 'Three times a day', 'After food'].forEach((t, i) => {
      const y = -10 + i * 90, kk = k3[i];
      s += `<rect x="-200" y="${y - 40}" width="400" height="62" rx="14" fill="${C.amber}" opacity="${(0.35 * kk).toFixed(3)}"/>`;
      s += txt(-180, y, String(i + 1), 30, '#6E62F5', 800, 'Gabarito', 'start') + txt(-145, y, t, 28, '#2B2470', 600, 'Lexend', 'start');
    });
    return s;
  }
  // a ticked row inside a card
  const tickRow = (text, col, k) => (k > 0 ? `<g opacity="${E.clamp(k).toFixed(3)}"><circle cx="-320" cy="-10" r="26" fill="${col}"/><path d="M-332,-10 L-323,0 L-306,-20" fill="none" stroke="#14113F" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>${txt(-276, 2, E.esc(text), 38, '#E0E4FF', 600, 'Lexend', 'start')}</g>` : '');

  // ---------- r2-01 .. r2-04: the Episode 9 bug, solved ----------
  shots.push({ id: 'bug', from: 'r2-01', draw(lt, c) {
    const T = c.t, s0 = A('r2-01', 0), hw = A('r2-01', 1), run = W('r2-02', 0, 'Run'), ne = A('r2-02', 1), pk = W('r2-02', 2, 'Print');
    const rd = A('r2-03', 0), sg = W('r2-03', 1, 'suggests'), b4 = A('r2-04', 0), let4 = W('r2-04', 0, 'letter'), r4 = W('r2-04', 0, 'press Run');
    const cs = A('r2-04', 2), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 530, z: 1.05 }], [hw, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
    let w = sky(T, 'skyB', 0.06, 0.25);
    const mv = r(T, b4 - 0.1, b4 + 0.6);           // the group slides left for the fix
    const gx = E.lerp(960, 600, mv);
    // amber pill and the Episode 9 task card
    const top = 1 - seg(T, b4 - 0.2, b4 + 0.3);
    if (top > 0) {
      w += `<g opacity="${top.toFixed(3)}">${pill(960, 120, Math.min(1, pop(T, s0 - 0.2, 0.9)), 'Summary', C.amber, '#2A1A00', 34)}`;
      const ck = pop(T, s0 + 0.3, 1.0);
      if (ck > 0) w += put(960, 260, 0.85 * Math.min(1, ck), taskCard3());
      w += '</g>';
    }
    // the code tile: Run pressed, the capital P glows, then flips to a small p
    const tk = pop(T, s0 + 0.6, 1.0);
    if (tk > 0) {
      const fixed = T >= r4 - 0.05, press = env(T, run - 0.1, run + 0.25, 0.08, 0.15) + env(T, r4 - 0.1, r4 + 0.25, 0.08, 0.15);
      const pGlow = env(T, pk - 0.2, b4 + 0.2, 0.3, 0.3);
      const o = { lines: [fixed ? FIXED : STARTER], title: 'program.py', press, hi: [{ line: 0, a: 0, b: 1, col: C.amber, k: pGlow }] };
      if (!fixed) o.swap = { line: 0, col: 0, ch: 'p', k: r(T, let4 - 0.1, let4 + 0.3) };
      if (fixed) o.hi.push({ line: 0, a: 0, b: 1, col: C.mint, k: 1 - seg(T, cs, cs + 1.0) });
      let g = codePanel(T, o);
      // the fixed output, with a green tick
      const fk = seg(T, r4 + 0.25, r4 + 0.6);
      if (mv > 0) {
        g += `<g transform="translate(0 ${f(odY(1, 1))})" opacity="${mv.toFixed(3)}">${outPanelE(T, [{ s: GOAL, k: fk }], 1)}</g>`;
        const tick = pop(T, r4 + 0.6, 0.9);
        if (tick > 0) g += put(TW / 2 - 60, odY(1, 1), Math.min(1.1, tick), bigTick(1));
      }
      w += put(gx, 470, Math.min(1, tk), g);
    }
    // the red message, wide, below the code tile
    const ek = 1 - seg(T, b4 - 0.2, b4 + 0.3);
    if (T > run && ek > 0) {
      const dimOthers = 1 - 0.65 * r(T, sg - 0.2, sg + 0.3);
      const rows = ERR.map((s, j) => {
        const row = { s, col: RED, k: seg(T, run + 0.15 + j * 0.15, run + 0.45 + j * 0.15), rng: [] };
        if (j === 1) row.rng.push({ a: s.indexOf('line 1'), b: s.indexOf('line 1') + 6, col: C.amber, k: env(T, ne, rd + 0.1, 0.3, 0.3) });
        if (j === 4) {
          const wa = s.indexOf('Did');
          row.rng.push({ a: 0, b: wa - 1, col: C.amber, k: env(T, pk - 0.3, rd + 0.1, 0.3, 0.3) });
          row.rng.push({ a: wa, b: s.length, col: C.amber, k: r(T, sg - 0.2, sg + 0.3) });
        } else row.op = dimOthers;
        return row;
      });
      let g = outPanelW(rows, 5, WP, WOS, 1);
      g += tagPill(WP / 2 - 110, -WH / 2 + 26, pop(T, ne, 0.9) * (1 - seg(T, rd - 0.2, rd)), 'WHERE', C.amber, '#2A1A00', 24);
      g += tagPill(WP / 2 - 110, WH / 2 - 26, pop(T, pk - 0.2, 0.9) * (1 - seg(T, rd - 0.2, rd)), 'WHY', C.amber, '#2A1A00', 24);
      g += tagPill(WP / 2 - 150, WH / 2 - 26, pop(T, sg + 0.2, 0.9), 'THE FIX', C.mint, '#0B4A3A', 24);
      w += `<g opacity="${ek.toFixed(3)}">${put(960, 470 + panelH(1) / 2 + 34 + WH / 2, 1, g)}</g>`;
    }
    // the new word: case-sensitive
    w += newWordAt(T, 'CASE-SENSITIVE', ['Capital and small letters', 'are different letters.'], cs, 1480, 560, 62);
    w += fadeIn(T, 0);
    return { world: E.layer(w, cam) };
  } });

  // ---------- r2-05 .. r2-14: the chapter, back in order ----------
  const RB = ['r2-05', 'r2-06', 'r2-07', 'r2-08', 'r2-09', 'r2-10', 'r2-12', 'r2-13', 'r2-14', 'r2-15'];
  shots.push({ id: 'recap', from: 'r2-05', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('r2-05', 0), s1 = A('r2-05', 1), end = c.shot.end;
    const win = (i) => env(T, A(RB[i], 'start') - 0.05, A(RB[i + 1], 'start') + 0.05, 0.45, 0.4);
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyR', 0.08, 0.2);
    // which tile is lit: keys of [time, index]
    const g13 = W('r2-13', 1, 'greeting'), m13 = W('r2-13', 2, 'medicine'), b13 = W('r2-13', 3, 'bug'), sw0 = A('r2-14', 0), sw1 = A('r2-14', [0, 'end']);
    const keys = [[s1, 0], [A('r2-07', 0), 1], [A('r2-08', 0), 2], [A('r2-09', 0), 3], [A('r2-10', 0), 4], [A('r2-12', 0), 5], [g13, 6], [m13, 7], [b13, 8]];
    let pos = 0;
    keys.forEach(([t0, i], j) => { if (j > 0) pos += (i - keys[j - 1][1]) * r(T, t0 - 0.2, t0 + 0.3); });
    let sweep = T > sw0 - 0.3 ? E.lerp(pos, 9, r(T, sw0, sw1, 'sine')) : pos;
    if (T < sw0 - 0.3) sweep = pos;
    const barOn = r(T, s1 - 0.2, s1 + 0.3);
    for (let i = 0; i < 10; i++) {
      const k = pop(T, s0 + 0.15 + i * 0.1, 0.9), act = barOn * Math.max(0, 1 - Math.abs(sweep - i)) + (T > sw1 ? 0.6 : 0) * r(T, sw1, sw1 + 0.4);
      w += put(tileX(i), 110, 1, tile(i, Math.min(1, act), k));
    }
    if (barOn > 0) w += `<rect x="${f(tileX(0) - 60 + sweep * 162)}" y="170" width="120" height="10" rx="5" fill="${C.amber}" opacity="${barOn.toFixed(3)}"/>` + E.glow(tileX(0) + sweep * 162, 175, 70, C.amber, 0.3 * barOn);

    // r2-05: the computer, ready to go back through it all
    let k = win(0);
    if (k > 0) w += `<g opacity="${k.toFixed(3)}">${put(960, 560, 0.9 * Math.min(1, pop(T, s0 + 0.2, 1)), computer(T, { face: 'happy' }))}${txt(960, 900, 'Every piece, back in order.', 46, C.lilac, 700, 'Lexend', 'middle', r(T, s1, s1 + 0.5))}</g>`;

    // r2-06: Episode 1, a program is like a prescription
    k = win(1);
    if (k > 0) {
      const b = 'r2-06', t0 = A(b, 0), ex = W(b, 0, 'exactly');
      const k3 = [0, 1, 2].map((i) => env(T, t0 + 0.6 + i * 0.7, t0 + 1.3 + i * 0.7, 0.2, 0.3) + (T > ex ? r(T, ex, ex + 0.4) * 0.6 : 0));
      let g = put(560, 600, Math.min(1, pop(T, t0, 1)), rxSlip(T, k3));
      g += put(1360, 470, Math.min(1, pop(T, t0 + 0.3, 1)), card(720, 300, 'PROGRAM', C.cyan, ['A list of clear instructions,', 'in order, that a computer', 'follows exactly.']));
      g += tagPill(1110, 720, pop(T, W(b, 0, 'clear') - 0.1, 0.9), 'clear', C.cyan, '#08304A', 30);
      g += tagPill(1320, 720, pop(T, W(b, 0, 'in order') - 0.1, 0.9), 'in order', C.pink, '#3A0A24', 30);
      g += tagPill(1580, 720, pop(T, ex - 0.1, 0.9), 'followed exactly', C.orange, '#3A1A00', 30);
      g += txt(1360, 880, 'Like a prescription.', 44, C.amber, 700, 'Lexend', 'middle', r(T, A(b, 1), A(b, 1) + 0.5));
      w += `<g opacity="${k.toFixed(3)}">${g}</g>`;
    }

    // r2-07: Episode 2, a programming language both sides understand
    k = win(2);
    if (k > 0) {
      const b = 'r2-07', t0 = A(b, 0), t1 = A(b, 1), cd = W(b, 1, 'code');
      const arrive = r(T, cd - 0.2, cd + 0.8);
      let g = put(560, 640, 0.72 * Math.min(1, pop(T, t0, 1)), computer(T, { face: arrive > 0.9 ? 'happy' : 'open', look: -0.6, blink: E.blink(T, 7) }));
      // English bounces off: a speech bubble and a puzzled question mark
      const eb = env(T, t0 + 0.3, t1 + 0.2, 0.3, 0.4);
      if (eb > 0) g += `<g opacity="${eb.toFixed(3)}">${put(300 + 30 * Math.sin(T * 3) * seg(T, t0 + 1.2, t0 + 1.6), 340, 1, `<rect x="-170" y="-50" width="340" height="100" rx="40" fill="#E0E4FF"/><path d="M60,44 L100,90 L110,40Z" fill="#E0E4FF"/>${txt(0, 12, 'Hello, computer!', 34, '#1B1748', 700, 'Lexend')}`)}${txt(700, 400, '?', 110, C.lilac, 800, 'Gabarito', 'middle', seg(T, t0 + 1.2, t0 + 1.6))}</g>`;
      // code walks across
      if (T > cd - 0.3) g += put(E.lerp(160, 470, arrive), 330 + 40 * Math.sin(Math.PI * arrive), Math.min(1, pop(T, cd - 0.3, 0.9)), chip('print("Hello")', '#0E0C2E', C.cyan, 36));
      g += put(1380, 430, Math.min(1, pop(T, t0 + 0.4, 1)), card(780, 250, 'PROGRAMMING LANGUAGE', C.pink, ['Words that both you and', 'the computer understand.'], 40));
      g += put(1380, 720, Math.min(1, pop(T, cd - 0.1, 1)), card(780, 200, 'CODE', C.orange, ['Instructions written in it.']));
      w += `<g opacity="${k.toFixed(3)}">${g}</g>`;
    }

    // r2-08: Episode 3, why Python
    k = win(3);
    if (k > 0) {
      const b = 'r2-08', t0 = A(b, 0);
      let g = `<rect x="-452" y="-258" width="920" height="540" rx="34" fill="#05041A" opacity="0.35"/><rect x="-460" y="-270" width="920" height="540" rx="34" fill="#14113F" stroke="${C.orange}" stroke-width="4"/>`;
      g += txt(0, -150, 'Python', 96, C.amber, 800);
      g += put(0, -30, 1, tickRow('Reads almost like English', C.cyan, pop(T, W(b, 0, 'reads') - 0.1, 0.9)));
      g += put(0, 70, 1, tickRow('Free to use', C.mint, pop(T, W(b, 1, 'free') - 0.1, 0.9)));
      g += put(0, 170, 1, tickRow('Used in pharmacy, more and more', C.pink, pop(T, W(b, 1, 'pharmacy') - 0.1, 0.9)));
      w += `<g opacity="${k.toFixed(3)}">${put(960, 600, Math.min(1, pop(T, t0, 1)), g)}</g>`;
    }

    // r2-09: Episode 4, the interpreter, one line at a time
    k = win(4);
    if (k > 0) {
      const b = 'r2-09', t0 = A(b, 0), i0 = A(b, 1), i1 = W(b, 1, 'one line'), i2 = W(b, 1, 'from top'), i3 = W(b, 1, 'bottom');
      const times = [i1, i2, i3], slot = stepSlot(T, times), barK = r(T, i1 - 0.3, i1);
      let g = codePanel(T, { lines: C4, title: 'program.py', bar: Math.round(slot * 100) / 100, barK, press: env(T, i1 - 0.4, i1 - 0.1, 0.08, 0.15) });
      const rows = OUT3.map((s, j) => ({ s, k: seg(T, times[j] + 0.15, times[j] + 0.45) }));
      g += `<g transform="translate(0 ${f(odY(3, 3))})">${outPanelE(T, rows, 3)}</g>`;
      g += hop(-TW / 2 - 20, lineY(3, 0) - 13, lineY(3, 1) - 13, r(T, i2 - 0.3, i2 + 0.1)) + hop(-TW / 2 - 20, lineY(3, 1) - 13, lineY(3, 2) - 13, r(T, i3 - 0.3, i3 + 0.1));
      let s = put(640, 440, 0.9 * Math.min(1, pop(T, t0, 1)), g);
      const ik = pop(T, i0 - 0.1, 1.0);
      if (ik > 0) s += E.glow(1450, 470, 260, C.amber, 0.18 * Math.min(1, ik)) + put(1450, 470, Math.min(1, ik), card(620, 300, 'INTERPRETER', C.amber, ['Runs your code', 'one line at a time,', 'from top to bottom.']));
      w += `<g opacity="${k.toFixed(3)}">${s}</g>`;
    }

    // r2-10 and r2-11: Episode 5, print, quotes, the star, and the comment
    k = win(5);
    if (k > 0) {
      const b = 'r2-10', t0 = A(b, 0), pr = W(b, 0, 'print'), qu = W(b, 1, 'quotes'), st = W(b, 1, 'multiply'), hs = A('r2-11', 0), sk = A('r2-11', 1);
      const hi = [];
      FIRST.forEach((ln, i) => { let m; const re = /"[^"]*"/g; while ((m = re.exec(ln))) hi.push({ line: i, a: m.index, b: m.index + m[0].length, col: C.orange, k: env(T, qu - 0.2, hs, 0.3, 0.3) }); });
      hi.push({ line: 4, a: FIRST[4].indexOf('*'), b: FIRST[4].indexOf('*') + 1, col: C.pink, k: env(T, st - 0.2, hs, 0.3, 0.3) });
      hi.push({ line: 0, a: 0, b: FIRST[0].length, col: C.lilac, k: env(T, hs - 0.1, sk + 0.2, 0.3, 0.3) });
      const dim = [r(T, sk - 0.1, sk + 0.4), 0, 0, 0, 0];
      let g = codePanel(T, { lines: FIRST, title: 'program.py', hi, dim, tags: [{ line: 0, text: 'skipped', k: pop(T, sk, 0.9) }] });
      g += `<g transform="translate(0 ${f(odY(5, 4))})">${outPanelE(T, OUT4.map((s, j) => ({ s, k: seg(T, t0 + 0.3 + j * 0.15, t0 + 0.6 + j * 0.15) })), 4)}</g>`;
      let s = put(700, 380, 0.8 * Math.min(1, pop(T, t0, 1)), g);
      s += put(1530, 390, Math.min(1.1, pop(T, pr - 0.1, 0.9)), chip('print()', '#0E0C2E', C.cyan, 44));
      s += put(1530, 510, Math.min(1.1, pop(T, qu - 0.1, 0.9)), chip('"text"', '#0E0C2E', C.orange, 44));
      s += put(1530, 630, Math.min(1.1, pop(T, st - 0.1, 0.9)), chip('*  multiply', '#0E0C2E', C.pink, 44));
      s += put(1530, 750, Math.min(1.1, pop(T, hs + 0.2, 0.9)), chip('#  comment', '#0E0C2E', C.lilac, 44));
      w += `<g opacity="${k.toFixed(3)}">${s}</g>`;
    }

    // r2-12: Episode 6, reading an error
    k = win(6);
    if (k > 0) {
      const b = 'r2-12', t0 = A(b, 0), n1 = A(b, 1), s2 = A(b, 2);
      let s = tagPill(840, 290, pop(T, W(b, 0, 'where') - 0.1, 0.9), 'WHERE', C.amber, '#2A1A00', 34) + tagPill(1080, 290, pop(T, W(b, 0, 'why') - 0.1, 0.9), 'WHY', C.amber, '#2A1A00', 34);
      const lk = pop(T, n1 - 0.1, 1.0);
      if (lk > 0) {
        let g = codePanel(T, { lines: NAMEERR, title: 'program.py', red: [0, r(T, n1 + 0.3, n1 + 0.6), 0], dim: [0, 0, r(T, n1 + 0.6, n1 + 1.0)], tags: [{ line: 2, text: 'never ran', k: pop(T, n1 + 0.9, 0.9) }] });
        s += put(520, 580, 0.75 * Math.min(1, lk), g) + tagPill(520, 420, lk, 'NAME ERROR', RED, '#3A0A0A', 28) + txt(520, 780, 'Stops at that line.', 36, '#E0E4FF', 600, 'Lexend', 'middle', r(T, n1 + 0.4, n1 + 0.9));
      }
      const sk = pop(T, s2 - 0.1, 1.0);
      if (sk > 0) {
        const dd = r(T, s2 + 0.4, s2 + 0.9);
        let g = codePanel(T, { lines: SYNTAX, title: 'program.py', red: [0, dd, 0], dim: [dd, 0, dd] });
        s += put(1400, 580, 0.75 * Math.min(1, sk), g) + tagPill(1400, 420, sk, 'SYNTAX ERROR', RED, '#3A0A0A', 28) + txt(1400, 780, 'Stops everything,', 36, '#E0E4FF', 600, 'Lexend', 'middle', dd) + txt(1400, 828, 'before any line runs.', 36, '#E0E4FF', 600, 'Lexend', 'middle', dd);
      }
      w += `<g opacity="${k.toFixed(3)}">${s}</g>`;
    }

    // r2-13: Episodes 7, 8 and 9, your own code
    k = win(7);
    if (k > 0) {
      const pane = (x, tin, rows, cap, sc = 0.56) => {
        const kk = pop(T, tin - 0.1, 1.0);
        if (kk <= 0) return '';
        const n = rows.length;
        let g = outPanelE(T, rows.map((s) => ({ s, k: 1 })), n) + put(TW / 2 - 50, -OH(n) / 2 + 50, Math.min(1.1, pop(T, tin + 0.4, 0.9)), bigTick(1));
        return put(x, 560, sc * Math.min(1, kk), g) + txt(x, 560 + OH(n) * sc / 2 + 56, cap, 32, '#E0E4FF', 600, 'Lexend', 'middle', r(T, tin + 0.2, tin + 0.6));
      };
      let s = pane(330, g13, [HELLO], 'Say hello') + pane(960, m13, LBL, 'A medicine label', 0.6) + pane(1590, b13, [GOAL], 'A bug, found and fixed');
      s += txt(960, 330, 'Code of your own.', 48, C.lilac, 700, 'Lexend', 'middle', r(T, A('r2-13', 0), A('r2-13', 0) + 0.5));
      w += `<g opacity="${k.toFixed(3)}">${s}</g>`;
    }

    // r2-14: remember the amber bar
    k = win(8);
    if (k > 0) {
      const t1 = A('r2-14', 1);
      let s = put(960, 560, 0.85 * Math.min(1, pop(T, sw0, 1)), computer(T, { face: 'happy' }));
      s += txt(960, 900, 'Line by line, from top to bottom.', 52, C.amber, 800, 'Lexend', 'middle', r(T, t1 - 0.1, t1 + 0.4));
      w += `<g opacity="${k.toFixed(3)}">${s}</g>`;
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- r2-15: the next lesson ----------
  shots.push({ id: 'next', from: 'r2-15', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('r2-15', 0), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 540, z: 1.04 }], [s0 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 520, z: 1.05 }]]), T, 0.5);
    let w = sky(T, 'skyN', 0.1, 0) + ground(T, 'gN');
    const ck = pop(T, s0, 1.0);
    if (ck > 0) {
      let g = `<rect x="-552" y="-138" width="1110" height="290" rx="36" fill="#05041A" opacity="0.35"/><rect x="-560" y="-150" width="1110" height="290" rx="36" fill="#14113F" stroke="${C.mint}" stroke-width="4"/>`;
      g += pill(-380, -70, 1, 'Next lesson', C.mint, '#0B4A3A', 32);
      g += txt(-470, 70, '1.2', 120, C.amber, 800, 'Gabarito', 'start');
      g += txt(-250, 50, 'Installing Python', 56, '#FFFFFF', 800, 'Gabarito', 'start') + txt(-250, 112, 'and IDEs', 56, '#FFFFFF', 800, 'Gabarito', 'start');
      w += put(960, 330, Math.min(1, ck), g);
    }
    const bob = 10 * Math.sin(T * 3) * seg(T, s0 + 1, s0 + 1.5);
    w += put(960, 740 + bob, 0.6 * Math.min(1, pop(T, s0 + 0.4, 1)), computer(T, { face: 'happy' }));
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-1/r2'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(A('r2-01', 0) + 0.3, 'paper', 0.5, 0.6);
      add(W('r2-02', 0, 'Run') - 0.1, 'tap', 0.55);
      add(W('r2-02', 0, 'Run') + 0.2, 'low', 0.35);
      add(W('r2-03', 1, 'suggests') - 0.1, 'chime', 0.3);
      add(W('r2-04', 0, 'letter'), 'tap', 0.45);
      add(W('r2-04', 0, 'press Run') - 0.1, 'tap', 0.55);
      add(W('r2-04', 0, 'press Run') + 0.6, 'tick', 0.5);
      add(A('r2-04', 2) - 0.2, 'pop', 0.5);
      add(A('r2-05', 0), 'whoosh', 0.35, 0.6);
      ['r2-06', 'r2-07', 'r2-08', 'r2-09', 'r2-10', 'r2-12'].forEach((b) => add(A(b, 0) - 0.1, 'pop', 0.4));
      add(W('r2-09', 1, 'one line'), 'tap', 0.4); add(W('r2-09', 1, 'from top'), 'tap', 0.4); add(W('r2-09', 1, 'bottom'), 'tap', 0.4);
      add(A('r2-12', 1) + 0.3, 'low', 0.25);
      add(W('r2-13', 1, 'greeting'), 'tick', 0.4); add(W('r2-13', 2, 'medicine'), 'tick', 0.4); add(W('r2-13', 3, 'bug'), 'tick', 0.4);
      add(A('r2-14', 0), 'whoosh', 0.25, 1.5);
      add(A('r2-15', 0), 'chime', 0.4);
      return o;
    },
  };
})();
