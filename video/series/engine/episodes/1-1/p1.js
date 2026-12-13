// Episode 7 "Say hello": narrator-led, same look as Episodes 1-6 (the art kit below is copied from e1.js).
// The first program the learner writes alone: one line, exactly as written, checked character by character.
// One warning first: curly quotes copied from a chat stop Python (read where and why); straight quotes run.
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

  // ---------- shared pieces for Episode 7 ----------
  const HELLO = 'Hello, I am a future pharmacist!';
  const CURLY = 'print(“Good morning”)', STRAIGHT = 'print("Good morning")';
  const CURLY_OUT = ['  File "program.py", line 1', '    print(“Good morning”)', '          ^', "SyntaxError: invalid character '“' (U+201C)"];
  const GREY = '#9A98C8';
  // the task card: TASK 1, the instruction, and the sentence in a code box; marks [{i, k, label}] glow characters
  function taskCard(T, k, marks = [], size = 56, w = 1300) {
    const tw = HELLO.length * size * CW, sx = -tw / 2, by = 46;
    let s = `<rect x="${-w / 2 + 10}" y="-160" width="${w}" height="330" rx="30" fill="#05041A" opacity="0.35"/>
      <rect x="${-w / 2}" y="-172" width="${w}" height="330" rx="30" fill="#14113F" stroke="${C.amber}" stroke-width="4"/>`;
    s += pill(-w / 2 + 130, -112, 1, 'TASK 1', C.amber, '#2A1A00', 34);
    s += txt(-w / 2 + 240, -100, 'Make the screen show exactly:', 36, '#E0E4FF', 600, 'Lexend', 'start');
    s += `<rect x="${f(sx - 36)}" y="${by - 62}" width="${f(tw + 72)}" height="92" rx="18" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="3"/>`;
    marks.forEach((m) => { if (m.k > 0) s += `<rect x="${f(sx + m.i * size * CW - 4)}" y="${by - 50}" width="${f(size * CW + 8)}" height="66" rx="10" fill="${C.amber}" opacity="${(0.5 * E.clamp(m.k)).toFixed(3)}"/>`; });
    s += `<text x="${f(sx)}" y="${by}" font-family="${MONO}" font-weight="600" font-size="${size}" fill="#FFFFFF" xml:space="preserve">${E.esc(HELLO)}</text>`;
    marks.forEach((m) => { if (m.k > 0 && m.label) { const x = sx + (m.i + 0.5) * size * CW; s += `<path d="M${f(x)},${by + 30} l0,20" stroke="${C.amber}" stroke-width="4" opacity="${E.clamp(m.k).toFixed(3)}"/>` + txt(x + (m.anchor === 'end' ? 14 : m.anchor === 'start' ? -14 : 0), by + 84, m.label, 30, C.amber, 700, 'Lexend', m.anchor || 'middle', E.clamp(m.k)); } });
    return k >= 1 ? s : `<g opacity="${E.clamp(k).toFixed(3)}">${s}</g>`;
  }
  // a printed Campus Pharmacy label with one letter missing from the drug name
  function shortLabel(T, ring, fix) {
    const nm = 'Paracetmol 500 mg', sz = 28, x0 = -150, gx = x0 + 7 * sz * CW;
    let s = `<rect x="-180" y="-110" width="360" height="240" rx="16" fill="#05041A" opacity="0.3" transform="translate(6 10)"/><rect x="-180" y="-110" width="360" height="240" rx="16" fill="#FFFFFF"/>
      <rect x="-180" y="-110" width="360" height="44" rx="16" fill="${C.mint}"/><rect x="-180" y="-82" width="360" height="16" fill="${C.mint}"/>${txt(0, -80, 'CAMPUS PHARMACY', 22, '#0B4A3A', 800)}
      <text x="${x0}" y="8" font-family="${MONO}" font-weight="700" font-size="${sz}" fill="#14113F" xml:space="preserve">${nm}</text>
      ${txt(x0, 54, 'Take 1 tablet', 24, '#14113F', 500, 'Lexend', 'start')}${txt(x0, 92, '3 times a day, after food', 24, '#14113F', 500, 'Lexend', 'start')}`;
    if (ring > 0) s += put(gx, -2, Math.min(1.1, ring), `<circle r="24" fill="none" stroke="${C.pink}" stroke-width="4"/>`);
    if (fix > 0) s += `<g opacity="${E.clamp(fix).toFixed(3)}">${txt(gx, -36, 'a', 28, C.pink, 800, MONO)}<path d="M${f(gx - 9)},-26 l9,-8 l9,8" fill="none" stroke="${C.pink}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>`;
    return s;
  }
  // a message in the class group chat, holding one copied line of code
  function chatBubble(k) {
    const tw = CURLY.length * 34 * CW, w = tw + 70;
    return `<g opacity="${E.clamp(k).toFixed(3)}"><rect x="${f(-w / 2 + 8)}" y="-74" width="${f(w)}" height="160" rx="26" fill="#05041A" opacity="0.35"/>
      <path d="M${f(-w / 2)},-86 h${f(w)} a26,26 0 0 1 26,26 v108 a26,26 0 0 1 -26,26 h${f(-w + 60)} l-34,26 l4,-26 a26,26 0 0 1 -26,-26 v-108 a26,26 0 0 1 26,-26z" fill="#2A2275" stroke="#9C93FF" stroke-width="4"/>
      ${txt(-w / 2 + 34, -40, 'Class group', 26, '#9C93FF', 700, 'Lexend', 'start')}
      <text x="${f(-tw / 2 + 13)}" y="12" font-family="${MONO}" font-weight="600" font-size="34" fill="#FFFFFF" xml:space="preserve">${E.esc(CURLY)}</text>
      ${txt(w / 2 - 10, 54, '10:42', 22, '#9C93FF', 600, 'Lexend', 'end')}</g>`;
  }
  // the zoom on the two kinds of quote: curly gets a grey cross, straight gets a green tick
  function quoteZoom(T, cross, tick) {
    let s = `<rect x="-350" y="-210" width="700" height="420" rx="30" fill="#05041A" opacity="0.35" transform="translate(8 12)"/><rect x="-350" y="-210" width="700" height="420" rx="30" fill="#14113F" stroke="#5B4FC4" stroke-width="4"/>`;
    s += txt(-160, 70, '“', 260, '#E0E4FF', 700, 'Lexend', 'middle', 1 - 0.45 * E.clamp(cross)) + txt(160, 100, '"', 240, '#E0E4FF', 600, MONO);
    s += txt(-160, 170, 'curly', 34, GREY, 700, 'Lexend') + txt(160, 170, 'straight', 34, GREY, 700, 'Lexend');
    if (cross > 0) s += put(-160, -10, Math.min(1.1, cross), `<path d="M-70,-70 L70,70 M70,-70 L-70,70" stroke="${GREY}" stroke-width="16" stroke-linecap="round"/>`);
    if (tick > 0) s += put(260, -110, Math.min(1.1, tick), `<circle r="44" fill="${C.mint}"/><path d="M-20,2 L-6,16 L22,-14" fill="none" stroke="#0B4A3A" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>`);
    return s;
  }
  const tickMark = (x, y, k) => (k > 0 ? put(x, y, Math.min(1.1, k), `<path d="M-9,0 L-3,7 L10,-8" fill="none" stroke="${C.mint}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`) : '');

  // ---------- p1-01 .. p1-02: your turn: the task, exactly as written ----------
  shots.push({ id: 'task', from: 'p1-01', draw(lt, c) {
    const T = c.t, s0 = A('p1-01', 0), tk = A('p1-01', 1), ex = A('p1-02', 0), end = c.shot.end;
    const cm = W('p1-02', 1, 'comma'), ci = W('p1-02', 1, 'capital'), em = W('p1-02', 1, 'exclamation');
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 520, z: 1.06 }], [tk, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
    let w = sky(T, 'skyT', 0.1, 0);
    // where Episode 6 ended: the empty tile, the computer and the amber pill, on the planet; they sink as the task arrives
    const away = r(T, tk - 0.2, tk + 0.6);
    if (away < 1) {
      let g = ground(T, 'gT');
      let cp = codePanel(T, { lines: [''], title: 'program.py' });
      if (Math.floor(T * 1.8) % 2 === 0) cp += `<rect x="${f(colX(0))}" y="${f(lineY(1, 0) - 34)}" width="5" height="44" fill="${C.amber}"/>`;
      g += put(700, 470, 0.95, cp) + put(1540, 560, 0.85, computer(T, { face: 'open', look: -0.7, blink: E.blink(T, 5) }));
      g += put(960, 160, 1, `<rect x="-220" y="-64" width="440" height="112" rx="56" fill="${C.amber}"/>${txt(0, 18, 'Your turn', 62, '#2A1A00', 800)}`);
      w += `<g opacity="${(1 - away).toFixed(3)}" transform="translate(0 ${f(80 * away)})">${g}</g>`;
    }
    const marks = [{ i: 5, k: env(T, cm - 0.1, end + 1, 0.2, 0.2), label: 'comma', anchor: 'end' }, { i: 7, k: env(T, ci - 0.1, end + 1, 0.2, 0.2), label: 'capital I', anchor: 'start' },
      { i: HELLO.length - 1, k: env(T, em - 0.1, end + 1, 0.2, 0.2), label: 'exclamation mark', anchor: 'end' }];
    const ck = pop(T, tk + 0.1, 1.0);
    if (ck > 0) w += put(960, 520 - 10 * env(T, ex, ex + 0.8, 0.2, 0.4), 1.15 * Math.min(1, ck), taskCard(T, 1, marks));
    w += fadeIn(T, 0);
    return { world: E.layer(w, cam) };
  } });

  // ---------- p1-03: why so strict: a label with one wrong letter; checked character by character ----------
  shots.push({ id: 'strict', from: 'p1-03', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('p1-03', 0), lb = A('p1-03', 1), wl = W('p1-03', 1, 'wrong label'), cb = W('p1-03', 2, 'character by character'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyS', 0.06, 0.25);
    const lk = pop(T, lb - 0.2, 1.0);
    if (lk > 0) w += put(960, 340, 1.9 * Math.min(1, lk), shortLabel(T, pop(T, wl - 0.3, 0.9), r(T, wl + 0.4, wl + 0.9)));
    // the sentence, and a tick under every character in turn
    const sz = 60, tw = HELLO.length * sz * CW, sx = 960 - tw / 2, y = 800, sk = r(T, A('p1-03', 2) - 0.3, A('p1-03', 2) + 0.2);
    if (sk > 0) {
      w += `<rect x="${f(sx - 34)}" y="${y - 62}" width="${f(tw + 68)}" height="88" rx="18" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="3" opacity="${sk.toFixed(3)}"/>`;
      w += `<text x="${f(sx)}" y="${y}" font-family="${MONO}" font-weight="600" font-size="${sz}" fill="#FFFFFF" xml:space="preserve" opacity="${sk.toFixed(3)}">${E.esc(HELLO)}</text>`;
      HELLO.split('').forEach((ch, i) => { if (ch !== ' ') w += tickMark(sx + (i + 0.5) * sz * CW, y + 50, pop(T, cb - 0.1 + i * 0.075, 0.6)); });
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- p1-04 .. p1-07: one warning: curly quotes from a chat message; read where and why; straight quotes run ----------
  shots.push({ id: 'curly', from: 'p1-04', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('p1-04', 0), cp = A('p1-04', 1), run = W('p1-04', 2, 'Run'), rd = W('p1-04', 2, 'red');
    const rm = A('p1-05', 0), arw = W('p1-05', 1, 'little arrow'), why = W('p1-05', 1, 'why');
    const ch = A('p1-06', 0), acc = W('p1-06', 1, 'accepts'), st = W('p1-06', 1, 'straight');
    const fx = A('p1-07', 0), run2 = W('p1-07', 0, 'Run'), wk = W('p1-07', 0, 'works'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyU', 0.08, 0.3);
    // the line flies from the chat bubble into the tile, and is pasted there
    const fly = seg(T, cp + 1.6, cp + 2.3), pasted = T > cp + 2.3;
    const fixed = T > fx + 0.1, fixK = env(T, fx + 0.1, fx + 1.6, 0.1, 0.4);
    const iq = CURLY.indexOf('“'), iq2 = CURLY.indexOf('”');
    const hi = [{ line: 0, a: iq, b: iq + 1, col: C.amber, k: env(T, arw - 0.1, ch + 0.5, 0.2, 0.3) }];
    if (fixed) hi.push({ line: 0, a: iq, b: iq + 1, col: C.mint, k: fixK }, { line: 0, a: iq2, b: iq2 + 1, col: C.mint, k: fixK });
    const press = env(T, run - 0.05, run + 0.25, 0.08, 0.15) + env(T, run2 - 0.05, run2 + 0.25, 0.08, 0.15);
    let g = codePanel(T, { lines: [fixed ? STRAIGHT : (pasted ? CURLY : '')], title: 'program.py', press, hi });
    // the output: the red message, then cleared, then Good morning
    const OD = odY(1, 4), redK = fixed ? 0 : r(T, rd - 0.3, rd + 0.2), dimO = 0.6 * env(T, rm + 0.2, fx, 0.3, 0.3);
    let rows = [];
    if (!fixed) {
      rows = typeRows(T, CURLY_OUT, rd - 0.3, RED);
      rows.forEach((o, j) => { if (j < 2) o.op = 1 - dimO; });
      rows[1].rng = [{ a: 10, b: 11, k: env(T, arw - 0.1, ch + 0.5, 0.2, 0.3) }];
      rows[2].rng = [{ a: 10, b: 11, k: env(T, arw - 0.1, ch + 0.5, 0.2, 0.3) }];
      rows[3].rng = [{ a: 0, b: CURLY_OUT[3].length, k: env(T, why - 0.1, ch + 0.5, 0.2, 0.3) }];
    } else rows = [{ s: 'Good morning', k: seg(T, run2 + 0.25, run2 + 0.6) }];
    g += `<g transform="translate(0 ${f(OD)})">${outPanelE(T, rows, 4, redK)}</g>`;
    if (!fixed) {
      g += tagPill(TW / 2 + 80, OD + RC(4, 2) - 12, pop(T, arw + 0.1, 0.9) * (1 - seg(T, fx - 0.3, fx)), 'WHERE', C.amber, '#2A1A00');
      g += tagPill(TW / 2 + 80, OD + RC(4, 3) - 12, pop(T, why + 0.1, 0.9) * (1 - seg(T, fx - 0.3, fx)), 'WHY', C.amber, '#2A1A00');
    }
    w += put(600, 390, 0.95 * Math.min(1, pop(T, s0 - 0.2, 1)), g);
    // the chat bubble, then its flight into the tile
    const bk = pop(T, cp - 0.1, 0.9);
    if (bk > 0 && fly < 1) {
      const bx = E.lerp(1480, 600 + 0.95 * (colX(0) + CURLY.length * FS * CW / 2), E.ease.io(fly)), by = E.lerp(380, 390 + 0.95 * (lineY(1, 0) - 13), E.ease.io(fly));
      w += put(bx, by, Math.min(1.1, bk) * E.lerp(1, 0.8, fly), chatBubble(1 - seg(fly, 0.7, 1)));
    }
    // the zoom on the two quotes
    w += shown(T, 1500, 400, ch - 0.1, end + 1, quoteZoom(T, pop(T, acc - 0.1, 0.9), pop(T, st - 0.1, 0.9)));
    // the computer: worried at the red message, happy when it works
    const ckk = pop(T, rd + 0.2, 1.0);
    if (ckk > 0) {
      const lo = r(T, ch - 0.4, ch + 0.4), cx = 1500, cy = E.lerp(560, 840, lo), sc = E.lerp(0.62, 0.42, lo);
      w += put(cx, cy, sc * Math.min(1, ckk), computer(T, { face: T > wk - 0.4 ? 'happy' : 'worried', look: -0.8, blink: E.blink(T, 4) }));
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- p1-08: you already know everything you need; if it turns red, read where and why ----------
  shots.push({ id: 'kit', from: 'p1-08', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('p1-08', 0), wh = W('p1-08', 1, 'where'), wy = W('p1-08', 1, 'why'), end = c.shot.end;
    const cam = camStill(T, s0, end);
    let w = sky(T, 'skyK', 0.1, 0.3);
    const K = [['print()', C.cyan, 'shows it on screen'], ['( )', C.lilac, 'brackets'], ['" "', C.orange, 'quotes around text']];
    K.forEach(([t, col, cap], i) => {
      const k = pop(T, s0 + 0.4 + i * 0.45, 0.9);
      if (k > 0) w += put(500 + i * 460, 440, Math.min(1.1, k), chip(t, col, '#14113F', 84) + txt(0, 140, cap, 38, '#E0E4FF', 600, 'Lexend'));
    });
    w += tagPill(820, 780, pop(T, wh - 0.1, 0.9), 'WHERE', C.amber, '#2A1A00', 44);
    w += tagPill(1100, 780, pop(T, wy - 0.1, 0.9), 'WHY', C.amber, '#2A1A00', 44);
    return { world: E.layer(w, cam) };
  } });

  // ---------- p1-09: your turn: the empty tile, the task beside it, PRACTICE ----------
  shots.push({ id: 'close', from: 'p1-09', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('p1-09', 0), wr = A('p1-09', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 540, z: 1.04 }], [s0 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 520, z: 1.05 }]]), T, 0.5);
    let w = sky(T, 'skyC', 0.1, 0) + ground(T, 'gC');
    let g = codePanel(T, { lines: ['# Write your code below', ''], title: 'program.py' });
    if (Math.floor(T * 1.8) % 2 === 0) g += `<rect x="${f(colX(0))}" y="${f(lineY(2, 1) - 34)}" width="5" height="44" fill="${C.amber}"/>`;
    g += tagPill(-TW / 2 + 110, -panelH(2) / 2 - 40, pop(T, wr + 0.3, 0.9), 'PRACTICE', C.pink, '#3A0A24', 30);
    w += put(580, 430, 0.82, g);
    w += put(1460, 440, 0.8, taskCard(T, 1, [], 40, 900));
    w += put(1460, 790, 0.45 * Math.min(1, pop(T, s0, 1)), computer(T, { face: 'open', look: -0.8, blink: E.blink(T, 5) }));
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-1/p1'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(A('p1-01', 1) - 0.1, 'whoosh', 0.35, 0.6);
      add(A('p1-01', 1) + 0.15, 'paper', 0.5, 0.6);
      add(W('p1-02', 1, 'comma') - 0.1, 'pop', 0.45);
      add(W('p1-02', 1, 'capital') - 0.1, 'pop', 0.45);
      add(W('p1-02', 1, 'exclamation') - 0.1, 'pop', 0.45);
      add(A('p1-03', 1) - 0.2, 'paper', 0.45, 0.6);
      add(W('p1-03', 1, 'wrong label') - 0.3, 'tap', 0.5);
      for (let i = 0; i < 8; i++) add(W('p1-03', 2, 'character by character') + i * 0.3, 'tick', 0.35);
      add(A('p1-04', 1) - 0.1, 'pop', 0.5);
      add(A('p1-04', 1) + 1.6, 'whoosh', 0.3, 0.7);
      add(A('p1-04', 1) + 2.3, 'key', 0.5);
      add(W('p1-04', 2, 'Run'), 'enter', 0.6);
      add(W('p1-04', 2, 'red') - 0.35, 'low', 0.9);
      add(W('p1-05', 1, 'little arrow') + 0.1, 'pop', 0.5);
      add(W('p1-05', 1, 'why') + 0.1, 'pop', 0.5);
      add(A('p1-06', 0) - 0.1, 'pop', 0.5);
      add(W('p1-06', 1, 'accepts') - 0.1, 'tap', 0.5);
      add(W('p1-06', 1, 'straight') - 0.1, 'chime', 0.4);
      add(A('p1-07', 0) + 0.1, 'key', 0.5);
      add(W('p1-07', 0, 'Run'), 'enter', 0.6);
      add(W('p1-07', 0, 'Run') + 0.3, 'pop', 0.4);
      [0, 1, 2].forEach((i) => add(A('p1-08', 0) + 0.4 + i * 0.45, 'pop', 0.45));
      add(W('p1-08', 1, 'where') - 0.1, 'pop', 0.5);
      add(W('p1-08', 1, 'why') - 0.1, 'pop', 0.5);
      add(A('p1-09', 1) + 0.3, 'pop', 0.55);
      return o;
    },
  };
})();
