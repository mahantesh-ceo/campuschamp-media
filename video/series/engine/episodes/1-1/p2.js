// Episode 8 "Make a medicine label": narrator-led, same look as Episodes 1-7 (the art kit below is copied from p1.js).
// A real prescription for Ananya and the seven-line label to print, with Python multiplying the daily dose;
// spaces inside quotes count, spaces before a line stop Python (read where and why); start at the left edge.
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

  // ---------- shared pieces for Episode 8 ----------
  const LBL = ['======== CAMPUS PHARMACY ========', 'Patient   : Ananya', 'Drug      : Amoxicillin', 'Strength  : 250 mg', 'Frequency : 3 times a day', 'Daily dose: 750 mg', '================================='];
  const HELLO = 'Hello, I am a future pharmacist!';
  const INDENT = ['print("Drug: Paracetamol")', '  print("Strength: 500 mg")'], INDENT_FIX = ['print("Drug: Paracetamol")', 'print("Strength: 500 mg")'];
  const IND_OUT = ['  File "program.py", line 2', '    print("Strength: 500 mg")', 'IndentationError: unexpected indent'];
  const FIX_OUT = ['Drug: Paracetamol', 'Strength: 500 mg'];
  const GREY = '#9A98C8';
  const tickMark = (x, y, k, sz = 1) => (k > 0 ? put(x, y, Math.min(1.1, k) * sz, `<path d="M-9,0 L-3,7 L10,-8" fill="none" stroke="${C.mint}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`) : '');
  const bigTick = (k) => (k > 0 ? `<circle r="40" fill="${C.mint}"/><path d="M-18,2 L-5,15 L20,-12" fill="none" stroke="#0B4A3A" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>` : '');
  // Ananya's prescription; glow[i] lights line i
  function rxAnanya(glow) {
    const L = ['Patient: Ananya', 'Amoxicillin 250 mg', '3 times a day'];
    let s = `<rect x="-290" y="-270" width="580" height="540" rx="22" fill="#05041A" opacity="0.3" transform="translate(10 14)"/>
      <rect x="-290" y="-270" width="580" height="540" rx="22" fill="#FFF8EC"/>
      <rect x="-290" y="-270" width="580" height="70" rx="22" fill="${C.mint}"/><rect x="-290" y="-226" width="580" height="26" fill="${C.mint}"/>
      ${txt(0, -222, 'CAMPUS PHARMACY', 30, '#0B4A3A', 800)}
      <text x="-240" y="-120" font-family="Gabarito" font-weight="800" font-size="72" fill="#4F46E5">R<tspan font-size="44" dy="16">x</tspan></text>`;
    L.forEach((t, i) => {
      const y = -20 + i * 92;
      if (glow[i] > 0) s += `<rect x="-266" y="${y - 40}" width="536" height="76" rx="18" fill="${C.amber}" opacity="${(0.5 * E.clamp(glow[i])).toFixed(3)}"/>`;
      s += txt(-236, y + 12, E.esc(t), i === 0 ? 38 : 36, '#14113F', i === 0 ? 800 : 600, 'Lexend', 'start');
    });
    return s + `<path d="M60,210 q30,-30 60,0 t60,0" fill="none" stroke="#4F46E5" stroke-width="5" stroke-linecap="round"/>`;
  }
  // the task card with the seven-line label. o: lineK[] (0..1 each), hide (0..1 the dose is under a box), dots, col, tick
  const LS = 38, LH2 = 56, LW = 980, LBH = 170 + 7 * LH2;
  const lblX = (col) => -LBL[0].length * LS * CW / 2 + col * LS * CW;
  const lblY = (i) => -LBH / 2 + 178 + i * LH2;
  function labelCard(T, o = {}) {
    const lk = o.lineK || LBL.map(() => 1), boxL = lblX(0) - 32, boxR = lblX(LBL[0].length) + 32;
    let s = `<rect x="${-LW / 2 + 10}" y="${-LBH / 2 + 12}" width="${LW}" height="${LBH}" rx="30" fill="#05041A" opacity="0.35"/>
      <rect x="${-LW / 2}" y="${-LBH / 2}" width="${LW}" height="${LBH}" rx="30" fill="#14113F" stroke="${C.amber}" stroke-width="4"/>`;
    s += pill(-LW / 2 + 130, -LBH / 2 + 60, 1, 'TASK 2', C.amber, '#2A1A00', 34);
    s += txt(-LW / 2 + 240, -LBH / 2 + 72, 'Print this label exactly:', 36, '#E0E4FF', 600, 'Lexend', 'start');
    s += `<rect x="${f(boxL)}" y="${f(lblY(0) - 52)}" width="${f(boxR - boxL)}" height="${f(6 * LH2 + 80)}" rx="18" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="3"/>`;
    if ((o.col || 0) > 0) s += `<rect x="${f(lblX(10) - 6)}" y="${f(lblY(1) - 42)}" width="${f(LS * CW + 12)}" height="${f(4 * LH2 + 58)}" rx="10" fill="${C.amber}" opacity="${(0.4 * E.clamp(o.col)).toFixed(3)}"/>`;
    LBL.forEach((ln, i) => {
      if (lk[i] <= 0) return;
      s += `<text x="${f(lblX(0))}" y="${f(lblY(i))}" font-family="${MONO}" font-weight="600" font-size="${LS}" fill="#FFFFFF" xml:space="preserve" opacity="${E.clamp(lk[i]).toFixed(3)}">${E.esc(ln)}</text>`;
      if (o.ticks) s += tickMark(boxR + 34, lblY(i) - 12, pop(T, o.ticks + i * 0.2, 0.6));
    });
    // dots in the spaces that line up the colons
    if ((o.dots || 0) > 0) LBL.slice(1, 6).forEach((ln, j) => { for (let c = ln.indexOf(' '); c < 10; c++) if (ln[c] === ' ') s += `<circle cx="${f(lblX(c + 0.5))}" cy="${f(lblY(j + 1) - 12)}" r="4" fill="${C.mint}" opacity="${(0.9 * E.clamp(o.dots)).toFixed(3)}"/>`; });
    // the daily dose, hidden under an amber box with a question mark
    if ((o.hide || 0) > 0) { const x0 = lblX(12), wd = 3 * LS * CW; s += put(x0 + wd / 2, lblY(5) - 12, Math.min(1.1, o.hide), `<rect x="${f(-wd / 2 - 8)}" y="-30" width="${f(wd + 16)}" height="56" rx="10" fill="${C.amber}"/>${txt(0, 14, '?', 40, '#2A1A00', 800)}`); }
    if ((o.pulse || 0) > 0) s += `<rect x="${f(lblX(0) - 12)}" y="${f(lblY(5) - 46)}" width="${f(LBL[5].length * LS * CW + 24)}" height="62" rx="12" fill="none" stroke="${C.amber}" stroke-width="4" opacity="${E.clamp(o.pulse).toFixed(3)}"/>`;
    return s;
  }

  // ---------- p2-01 .. p2-02: the hello works; a real prescription for Ananya ----------
  shots.push({ id: 'rx', from: 'p2-01', draw(lt, c) {
    const T = c.t, s0 = A('p2-01', 0), nw = A('p2-01', 1), an = W('p2-01', 1, 'Ananya'), dr = A('p2-02', 0), fq = A('p2-02', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 530, z: 1.05 }], [nw, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
    let w = sky(T, 'skyR', 0.05, 0.2);
    // the hello from Episode 7, in the Output panel with a green tick; it slides aside
    const aw = r(T, nw - 0.3, nw + 0.5);
    if (aw < 1) {
      const g = outPanelE(T, [{ s: HELLO, k: 1 }], 1) + put(TW / 2 - 60, 0, 1, bigTick(1));
      w += `<g opacity="${(1 - aw).toFixed(3)}">${put(960 - 700 * E.ease.io(aw), 540, 1.0 * Math.min(1, pop(T, 0.2, 1)), g)}</g>`;
    }
    const gl = [env(T, an - 0.3, dr, 0.2, 0.3), env(T, dr - 0.1, fq, 0.2, 0.3), r(T, fq - 0.1, fq + 0.2)];
    const rk = r(T, nw - 0.1, nw + 0.7, 'out');
    if (rk > 0) w += put(960, E.lerp(1000, 540, rk), 0.95, rxAnanya(gl));
    w += fadeIn(T, 0);
    return { world: E.layer(w, cam) };
  } });

  // ---------- p2-03 .. p2-05: the task: seven lines; let Python multiply; spaces inside quotes count ----------
  shots.push({ id: 'task', from: 'p2-03', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('p2-03', 0), sv = A('p2-03', 1), dd = A('p2-04', 0), mu = W('p2-04', 2, 'multiply'), ep = W('p2-04', 2, 'Episode');
    const sp = A('p2-05', 0), cl = W('p2-05', 0, 'colons'), iq = A('p2-05', 1), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyT', 0.1, 0.3);
    const lineK = LBL.map((_, i) => r(T, s0 + 0.3 + i * 0.12, s0 + 0.6 + i * 0.12));
    const ck = pop(T, s0 - 0.2, 1.0);
    if (ck > 0) w += put(700, 540, 0.95 * Math.min(1, ck), labelCard(T, { lineK, ticks: sv - 0.1, hide: pop(T, dd + 0.2, 0.8), pulse: env(T, dd - 0.1, sp, 0.2, 0.3) * (0.6 + 0.4 * Math.sin(T * 6)), dots: r(T, cl - 0.2, cl + 0.4), col: r(T, cl + 0.2, cl + 0.6) }));
    // right column: the prescription, then the Episode 5 sum, then spaces count
    w += shown(T, 1590, 520, s0 + 0.2, mu - 0.1, put(0, 0, 0.62, rxAnanya([0, 1, 1])));
    const ek = pop(T, mu - 0.2, 0.9);
    if (ek > 0 && T < iq + 0.3) {
      const out = 1 - seg(T, iq - 0.1, iq + 0.2), ans = r(T, ep + 0.1, ep + 0.5);
      let s = card(520, 300, 'Episode 5', C.lilac, [], 34, 'Gabarito') + put(0, 10, 1, chip('500 * 3', C.cyan, '#14113F', 56));
      s += `<g opacity="${ans.toFixed(3)}">${txt(0, 108, '→  1500', 48, C.amber, 800, MONO)}</g>`;
      w += `<g opacity="${out.toFixed(3)}">${put(1590, 520, Math.min(1.1, ek), s)}</g>`;
    }
    const tk = pop(T, iq + 0.2, 0.9);
    if (tk > 0) {
      let s = card(560, 300, 'SPACES', C.mint, ['Inside the quotes, spaces', 'are part of the label.', 'Copy them exactly.'], 38, 'Gabarito');
      s += put(200, -80, 1, bigTick(1));
      w += put(1600, 520, Math.min(1.1, tk), s);
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- p2-06 .. p2-08: spaces before a line: Python stops; read where and why; start at the left edge ----------
  shots.push({ id: 'indent', from: 'p2-06', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('p2-06', 0), run = W('p2-06', 1, 'Run'), stp = W('p2-06', 1, 'stops');
    const rm = A('p2-07', 0), wh = W('p2-07', 1, 'Line two'), why = W('p2-07', 1, 'why');
    const fx = A('p2-08', 0), le = W('p2-08', 0, 'left edge'), run2 = A('p2-08', 1), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyI', 0.08, 0.3);
    const fixed = T > le;
    const dotsOff = r(T, fx + 0.3, le);
    const press = env(T, run - 0.05, run + 0.25, 0.08, 0.15) + env(T, run2 - 0.05, run2 + 0.25, 0.08, 0.15);
    let g = codePanel(T, { lines: fixed ? INDENT_FIX : INDENT, title: 'program.py', press, hi: [{ line: 1, a: 0, b: 2, col: C.orange, k: env(T, wh - 0.1, fx + 0.3, 0.2, 0.3) }] });
    // two orange dots for the two spaces; they slide away to the left
    if (!fixed) [0, 1].forEach((cI) => { const x = colX(cI + 0.5) - 50 * dotsOff; g += `<circle cx="${f(x)}" cy="${f(lineY(2, 1) - 13)}" r="9" fill="${C.orange}" opacity="${(Math.max(0, 1 - 1.6 * dotsOff) * r(T, s0 + 0.3, s0 + 0.7)).toFixed(3)}"/>`; });
    if (T > le && T < le + 0.5) g += `<rect x="${f(colX(0) - 6)}" y="${f(lineY(2, 1) - 40)}" width="8" height="54" rx="4" fill="${C.mint}" opacity="${(1 - seg(T, le, le + 0.5)).toFixed(3)}"/>`;
    const OD = odY(2, 3), redK = fixed ? 0 : r(T, stp - 0.4, stp);
    const dimO = 0.6 * env(T, rm + 0.2, fx, 0.3, 0.3);
    let rows;
    if (!fixed) {
      rows = typeRows(T, IND_OUT, stp - 0.4, RED);
      rows[1].op = 1 - dimO;
      const iL = IND_OUT[0].indexOf('line 2');
      rows[0].rng = [{ a: iL, b: iL + 6, k: env(T, wh - 0.1, fx, 0.2, 0.3) }];
      if (T < wh) rows[0].op = 1 - dimO;
      rows[2].rng = [{ a: 0, b: IND_OUT[2].length, k: env(T, why - 0.1, fx, 0.2, 0.3) }];
      if (T < why) rows[2].op = 1 - dimO;
    } else rows = typeRows(T, FIX_OUT, run2 + 0.25, '#FFFFFF');
    g += `<g transform="translate(0 ${f(OD)})">${outPanelE(T, rows, 3, redK)}</g>`;
    if (!fixed) {
      const fo = 1 - seg(T, fx - 0.3, fx);
      g += tagPill(TW / 2 + 80, OD + RC(3, 0) - 12, pop(T, wh + 0.1, 0.9) * fo, 'WHERE', C.amber, '#2A1A00');
      g += tagPill(TW / 2 + 80, OD + RC(3, 2) - 12, pop(T, why + 0.1, 0.9) * fo, 'WHY', C.amber, '#2A1A00');
    }
    w += put(660, 400, 0.95 * Math.min(1, pop(T, s0 - 0.2, 1)), g);
    // the left edge, called out as the fix lands
    const lek = env(T, le - 0.3, end + 1, 0.3, 0.3);
    if (lek > 0) w += txt(1560, 300, 'Start at the left edge', 40, C.mint, 700, 'Lexend', 'middle', lek);
    const ckk = pop(T, stp, 1.0);
    if (ckk > 0) w += put(1560, 600, 0.62 * Math.min(1, ckk), computer(T, { face: T > run2 + 0.6 ? 'happy' : 'worried', look: -0.8, blink: E.blink(T, 4) }));
    return { world: E.layer(w, cam) };
  } });

  // ---------- p2-09: your turn: the empty tile, the label task beside it, PRACTICE ----------
  shots.push({ id: 'close', from: 'p2-09', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('p2-09', 0), wr = A('p2-09', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 540, z: 1.04 }], [s0 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 520, z: 1.05 }]]), T, 0.5);
    let w = sky(T, 'skyC', 0.1, 0) + ground(T, 'gC');
    let g = codePanel(T, { lines: ['# Prescription label', ''], title: 'program.py' });
    if (Math.floor(T * 1.8) % 2 === 0) g += `<rect x="${f(colX(0))}" y="${f(lineY(2, 1) - 34)}" width="5" height="44" fill="${C.amber}"/>`;
    g += tagPill(-TW / 2 + 110, -panelH(2) / 2 - 40, pop(T, wr + 0.3, 0.9), 'PRACTICE', C.pink, '#3A0A24', 30);
    w += put(540, 360, 0.8, g);
    w += put(1440, 420, 0.8, labelCard(T, { hide: 1 }));
    w += put(540, 760, 0.45 * Math.min(1, pop(T, s0, 1)), computer(T, { face: 'open', look: 0.8, blink: E.blink(T, 5) }));
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-1/p2'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(A('p2-01', 1) - 0.2, 'whoosh', 0.35, 0.6);
      add(A('p2-01', 1) + 0.2, 'paper', 0.5, 0.6);
      add(W('p2-01', 1, 'Ananya') - 0.2, 'tick', 0.6);
      add(A('p2-02', 0) - 0.1, 'tick', 0.6);
      add(A('p2-02', 1) - 0.1, 'tick', 0.6);
      add(A('p2-03', 0) - 0.2, 'paper', 0.5, 0.6);
      for (let i = 0; i < 7; i++) add(A('p2-03', 1) - 0.1 + i * 0.2, 'tick', 0.4);
      add(A('p2-04', 0) + 0.2, 'pop', 0.5);
      add(W('p2-04', 2, 'multiply') - 0.2, 'pop', 0.45);
      add(W('p2-04', 2, 'Episode') + 0.1, 'chime', 0.35);
      add(W('p2-05', 0, 'colons') - 0.2, 'whoosh', 0.25, 0.6);
      add(A('p2-05', 1) + 0.2, 'pop', 0.5);
      add(A('p2-06', 0) - 0.2, 'whoosh', 0.35, 0.6);
      add(W('p2-06', 1, 'Run'), 'enter', 0.6);
      add(W('p2-06', 1, 'stops') - 0.4, 'low', 0.9);
      add(W('p2-07', 1, 'Line two') + 0.1, 'pop', 0.5);
      add(W('p2-07', 1, 'why') + 0.1, 'pop', 0.5);
      add(A('p2-08', 0) + 0.3, 'whoosh', 0.25, 0.6);
      add(W('p2-08', 0, 'left edge'), 'key', 0.5);
      add(A('p2-08', 1), 'enter', 0.6);
      add(A('p2-08', 1) + 0.3, 'pop', 0.4);
      add(A('p2-09', 1) + 0.3, 'pop', 0.55);
      return o;
    },
  };
})();
