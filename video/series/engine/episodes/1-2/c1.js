// Chapter 1.2, Episode 1 "Installing Python": narrator-led, same look as chapter 1.1 (the art kit below is copied from 1-1/r2.js).
// The interpreter from 1.1 Episode 4 needs a home: python.org, the classic Windows installer with the PATH box ticked,
// Install Now, then python --version in Command Prompt (python3 on a Mac). One card on the newer install manager.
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
  function sticky(lines, ks) {
    let s = `<rect x="-380" y="-150" width="760" height="300" rx="10" fill="#05041A" opacity="0.3" transform="translate(8 12)"/><rect x="-380" y="-150" width="760" height="300" rx="10" fill="${C.amber}"/>${txt(-340, -96, 'EXAM NOTE', 28, '#5A3B00', 800, 'Gabarito', 'start')}`;
    lines.forEach((t, i) => { if (ks[i] > 0) s += `<text x="${f(-340 + (1 - ks[i]) * 20)}" y="${-30 + i * 64}" font-family="Lexend" font-weight="700" font-size="36" fill="#2A1A00" opacity="${E.clamp(ks[i]).toFixed(3)}" xml:space="preserve">${t}</text>`; });
    return s;
  }
  const mono = (s, col = '#2A1A00') => `<tspan font-family="${MONO}" fill="${col}">${E.esc(s)}</tspan>`;

  // ---------- c1-01 .. c1-03: the interpreter from 1.1 needs a home ----------
  shots.push({ id: 'interp', from: 'c1-01', draw(lt, c) {
    const T = c.t, s0 = A('c1-01', 0), rd = W('c1-01', 1, 'reads'), lbl = W('c1-01', 1, 'line by line');
    const b2 = A('c1-02', 0), ty = W('c1-02', 1, 'Type'), no = W('c1-02', 1, 'nothing');
    const b3 = A('c1-03', 0), put3 = W('c1-03', 0, 'putting'), fr = W('c1-03', 1, 'free'), fw = W('c1-03', 1, 'few minutes'), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 530, z: 1.05 }], [b2, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
    let w = sky(T, 'skyI', 0.04, 0) + ground(T, 'gI');
    // 01: the Episode 4 recap, fading out as the laptop arrives
    const out1 = 1 - seg(T, b2 - 0.4, b2 + 0.2);
    if (out1 > 0) {
      let g = pill(960, 110, Math.min(1, pop(T, s0 - 0.3, 0.9)), 'Lesson 1.1 · Episode 4', C.amber, '#2A1A00', 32);
      const pk = pop(T, s0 + 0.2, 1.0);
      if (pk > 0) {
        const times = [rd + 0.2, rd + 1.0, lbl + 0.3];
        const bar = stepSlot(T, times);
        const p = codePanel(T, { lines: C4, title: 'program.py', bar: Math.min(2, Math.floor(bar + 0.0001)), barK: seg(T, rd, rd + 0.3) });
        const rows = OUT3.map((s, j) => ({ s, col: '#FFFFFF', k: seg(T, times[j] + 0.15, times[j] + 0.45) }));
        g += put(700, 420, 0.82 * Math.min(1, pk), p + `<g transform="translate(0 ${f(odY(3, 3))})">${outPanelE(T, rows, 3)}</g>`);
      }
      g += shown(T, 1500, 470, rd - 0.2, end + 1, card(560, 260, 'INTERPRETER', C.amber, ['Reads your code and runs it,', 'one line at a time'], 44, 'Gabarito'));
      w += `<g opacity="${out1.toFixed(3)}">${g}</g>`;
    }
    // 02: a brand new laptop lands; a print line bounces off; the slot inside is empty
    const lk = pop(T, b2 - 0.1, 1.1);
    if (lk > 0) {
      const ly = E.lerp(-300, 0, E.clamp(r(T, b2 - 0.1, b2 + 0.5)));
      const ins = r(T, put3, put3 + 0.8);       // the interpreter drops in
      const lit = r(T, put3 + 0.8, put3 + 1.3);
      let inner = `<rect x="-200" y="-150" width="400" height="230" rx="22" fill="none" stroke="${E.mix('#5B4FC4', C.amber, lit)}" stroke-width="5" stroke-dasharray="${lit > 0.5 ? '0' : '18 14'}"/>`;
      inner += txt(0, -24, ins > 0.2 ? '' : 'interpreter?', 34, '#8B87F5', 700, 'Lexend', 'middle', 1 - E.clamp(ins * 4));
      if (ins > 0) inner += `<g transform="translate(0 ${f(E.lerp(-520, -35, ins))})">${interpBox(1, lit)}</g>`;
      w += put(960, 600 + ly, Math.min(1, lk), laptop(inner, lit));
      // the print line that bounces off the empty laptop
      const fl = r(T, ty, ty + 0.7), bo = r(T, no - 0.1, no + 0.7);
      if (fl > 0 && bo < 1) {
        const x = E.lerp(1700, 1270, fl) + 260 * bo, y = 300 - 120 * Math.sin(Math.PI * bo), rot = 30 * bo;
        w += `<g opacity="${(1 - bo).toFixed(3)}">${put(x, y, 1, chip('print("Drug: Paracetamol")', '#0E0C2E', '#E0E4FF', 30), rot)}</g>`;
        if (bo > 0) w += txt(1300, 250, '?', 90, C.amber, 800, 'Gabarito', 'middle', Math.min(1, bo * 3) * (1 - seg(T, b3 - 0.3, b3)));
      }
      w += tagPill(960, 140, pop(T, b2 + 0.2, 0.9) * (1 - seg(T, b3 - 0.3, b3)), 'A brand new laptop', '#2B2470', '#E0E4FF', 30);
      w += tagPill(960, 140, pop(T, b3 - 0.1, 0.9), 'Installing Python = putting the interpreter on your computer', C.amber, '#2A1A00', 30);
      w += tagPill(1520, 330, pop(T, fr - 0.1, 0.9), 'Free', C.mint, '#0B4A3A', 34);
      w += tagPill(1520, 430, pop(T, fw - 0.1, 0.9), 'A few minutes', C.cyan, '#0B2A4A', 34);
    }
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c1-04 .. c1-09: python.org, the installer, the PATH box, Install Now ----------
  shots.push({ id: 'install', from: 'c1-04', draw(lt, c) {
    const T = c.t, b4 = A('c1-04', 0), dl = W('c1-04', 1, 'Downloads'), wi = W('c1-04', 1, 'Windows installer');
    const b5 = A('c1-05', 0), bot = W('c1-05', 1, 'bottom');
    const b6 = A('c1-06', 0), box = W('c1-06', 0, 'Add python'), tk = A('c1-06', 1);
    const b7 = A('c1-07', 0), pl = W('c1-07', 0, 'list of places'), tb = A('c1-07', 1), ol = W('c1-07', 1, 'on that list');
    const b8 = A('c1-08', 0), nr = W('c1-08', 0, 'not recognized'), lb = A('c1-08', 1);
    const b9 = A('c1-09', 0), inow = W('c1-09', 0, 'Install Now'), fill = W('c1-09', 0, 'bar to fill'), end = c.shot.end;
    // camera: the browser, then the installer; ease down to the checkboxes; back out for PATH and Install Now
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 540, z: 1.04 }], [b4 + 0.6, { x: 960, y: 540, z: 1.0 }], [bot - 0.2, { x: 960, y: 540, z: 1.0 }],
      [bot + 0.9, { x: 780, y: 850, z: 1.7 }], [tk + 0.7, { x: 780, y: 850, z: 1.7 }], [b7 + 0.1, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.4);
    let w = sky(T, 'skyD', 0.04, 0.2);
    // 04: the browser on python.org
    const bOut = 1 - seg(T, b5 - 0.3, b5 + 0.2);
    if (bOut > 0) {
      const bk = pop(T, b4 - 0.3, 1.0);
      let g = win(1300, 720, 'python.org', '#F4F2FF', '#DAD6FF');
      g += `<rect x="-560" y="-280" width="1120" height="56" rx="28" fill="#FFFFFF" stroke="#C9C7FF" stroke-width="3"/>` + txt(-520, -242, 'python.org', 30, '#2B2470', 600, MONO, 'start');
      g += `<rect x="-650" y="-200" width="1300" height="90" fill="#2B2470"/>`;
      ['About', 'Downloads', 'Documentation', 'Community'].forEach((t, i) => {
        const x = -460 + i * 280, on = i === 1 ? seg(T, dl - 0.2, dl + 0.2) : 0;
        if (on > 0) g += `<rect x="${x - 110}" y="-188" width="220" height="66" rx="14" fill="${C.amber}" opacity="${on.toFixed(3)}"/>`;
        g += txt(x, -144, t, 30, on > 0.5 ? '#2A1A00' : '#E0E4FF', 700, 'Lexend');
      });
      const mk = pop(T, dl + 0.1, 0.9);
      if (mk > 0) {
        g += put(0, 40, Math.min(1, mk), `${txt(0, -80, 'Download the latest Python 3', 42, '#2B2470', 800)}`);
        const hot = seg(T, wi - 0.2, wi + 0.3);
        g += put(0, 110, Math.min(1, pop(T, dl + 0.4, 0.9)) * (1 + 0.06 * hot * (1 - seg(T, wi + 0.5, wi + 0.9))), `<rect x="-330" y="-50" width="660" height="100" rx="50" fill="${hot > 0.5 ? C.amber : '#6E62F5'}"/>${txt(0, 14, 'Windows installer (64-bit)', 36, hot > 0.5 ? '#2A1A00' : '#FFFFFF', 800)}`);
      }
      w += `<g opacity="${bOut.toFixed(3)}">${put(960, 540, Math.min(1, bk), g)}</g>`;
      const fd = r(T, wi + 0.6, wi + 1.3);
      if (fd > 0) w += `<g opacity="${bOut.toFixed(3)}">${put(E.lerp(960, 1560, fd), E.lerp(650, 960, fd), 1, chip('python-3.15.3-amd64.exe', C.mint, '#0B4A3A', 28))}</g>`;
    }
    // 05..09: the installer window (stays under the PATH card and the red message, comes back for Install Now)
    const iIn = pop(T, b5 - 0.2, 1.0), away = seg(T, b7 - 0.2, b7 + 0.3) * (1 - seg(T, lb - 0.2, lb + 0.3));
    if (iIn > 0) {
      const tick = seg(T, tk + 0.1, tk + 0.5), glow = seg(T, box - 0.2, box + 0.3), pr = env(T, inow - 0.1, inow + 0.3, 0.1, 0.15);
      const prog = r(T, inow + 0.4, fill + 0.8), done = seg(T, fill + 0.9, fill + 1.2);
      let g = win(1180, 760, 'Python 3.15.3 (64-bit) Setup', '#F4F2FF', '#DAD6FF');
      g += txt(-520, -250, 'Install Python 3.15.3 (64-bit)', 46, '#2B2470', 800, 'Gabarito', 'start');
      if (prog <= 0) {
        g += put(-120, -110, 1 - 0.06 * pr, `<rect x="-400" y="-70" width="800" height="140" rx="22" fill="${E.mix('#FFFFFF', '#DDD9FF', pr * 2)}" stroke="${E.mix('#C9C7FF', C.amber, seg(T, inow - 0.3, inow))}" stroke-width="4"/>
          <path d="M-360,-20 L-330,0 L-360,20 Z" fill="#6E62F5"/>${txt(-300, -8, 'Install Now', 40, '#2B2470', 800, 'Gabarito', 'start')}${txt(-300, 38, 'C:\\Users\\you\\AppData\\Local\\Programs\\Python', 24, '#6E6A99', 500, MONO, 'start')}`);
        g += put(-120, 70, 1, `<rect x="-400" y="-50" width="800" height="100" rx="22" fill="#FFFFFF" stroke="#C9C7FF" stroke-width="3"/><path d="M-360,-16 L-334,0 L-360,16 Z" fill="#9A98C8"/>${txt(-300, 12, 'Customize installation', 34, '#6E6A99', 700, 'Gabarito', 'start')}`);
      } else {
        g += txt(-520, -130, done > 0 ? 'Setup was successful' : 'Installing…', 40, '#2B2470', 700, 'Lexend', 'start');
        g += `<rect x="-520" y="-60" width="1040" height="44" rx="22" fill="#DDD9FF"/><rect x="-520" y="-60" width="${f(1040 * prog)}" height="44" rx="22" fill="${C.mint}"/>`;
        if (done > 0) g += put(0, 110, Math.min(1.1, pop(T, fill + 0.9, 0.8)), bigTick(1));
      }
      g += `<path d="M-560,190 L560,190" stroke="#DAD6FF" stroke-width="3"/>`;
      g += checkRow(-520, 250, 'Use admin privileges when installing py.exe', 0, 0, 28, '#6E6A99');
      g += checkRow(-520, 318, 'Add python.exe to PATH', tick, glow, 32);
      w += `<g opacity="${(1 - away).toFixed(3)}">${put(960, 560, Math.min(1, iIn), g)}</g>`;
      w += tagPill(960, 1000, pop(T, tk + 0.3, 0.9) * (1 - seg(T, b7 - 0.3, b7)), 'Tick this box', C.amber, '#2A1A00', 30);
    }
    // 07: PATH, the list of places Windows looks in
    const pOut = 1 - seg(T, b8 - 0.3, b8 + 0.1);
    if (T > b7 - 0.3 && pOut > 0) {
      const folders = ['C:\\Windows\\system32', 'C:\\Windows', 'C:\\Windows\\System32\\Wbem'];
      let g = `<rect x="-430" y="-250" width="860" height="500" rx="26" fill="#14113F" stroke="${C.cyan}" stroke-width="4"/>` + txt(-390, -180, 'PATH', 48, C.cyan, 800, MONO, 'start');
      folders.forEach((p, i) => { const k = seg(T, pl + i * 0.15, pl + i * 0.15 + 0.3); if (k > 0) g += `<g opacity="${k.toFixed(3)}">${txt(-390, -90 + i * 70, E.esc(p), 32, '#E0E4FF', 600, MONO, 'start')}</g>`; });
      const add = r(T, ol - 0.3, ol + 0.3);
      if (add > 0) g += `<g transform="translate(${f(E.lerp(500, 0, add))} 0)" opacity="${add.toFixed(3)}"><rect x="-400" y="${-90 + 3 * 70 - 44}" width="800" height="62" rx="14" fill="${C.mint}" opacity="0.25"/>${txt(-390, -90 + 3 * 70, '...\\Programs\\Python\\Python315', 32, C.mint, 700, MONO, 'start')}</g>`;
      if (seg(T, ol + 0.3, ol + 0.6) > 0) g += put(360, 120, Math.min(1.1, pop(T, ol + 0.3, 0.8)), `<g transform="scale(0.8)">${bigTick(1)}</g>`);
      w += `<g opacity="${pOut.toFixed(3)}">${put(700, 560, Math.min(1, pop(T, b7 - 0.1, 1.0)), g)}</g>`;
      w += `<g opacity="${pOut.toFixed(3)}">${newWordBlock(T, 'PATH', ['The list of places Windows', 'looks in for commands'], b7 + 0.2, b8 + 0.2, 1500)}</g>`;
    }
    // 08: skip it, and Windows says not recognized; then the ticked box again
    if (T > b8 - 0.3 && T < lb + 0.4) {
      const o = seg(T, b8 - 0.2, b8 + 0.2) * (1 - seg(T, lb - 0.2, lb + 0.3));
      const rows = [{ s: 'C:\\Users\\you> python', k: seg(T, b8, b8 + 0.6) }, { s: NOTREC[0], k: seg(T, nr - 0.4, nr), col: RED }, { s: NOTREC[1], k: seg(T, nr, nr + 0.3), col: RED }];
      w += `<g opacity="${o.toFixed(3)}">${put(960, 560, 1, terminal(1500, 380, 'Command Prompt', rows, 32))}</g>`;
      w += tagPill(960, 860, pop(T, b8 + 0.1, 0.9) * o, 'Box not ticked', RED, '#2A0000', 30);
    }
    w += tagPill(960, 1000, pop(T, lb + 0.1, 0.9) * (1 - seg(T, b9 - 0.3, b9)), 'One tick saves a lot of trouble', C.mint, '#0B4A3A', 30);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c1-10 .. c1-12: check it worked (Windows, then a Mac) ----------
  shots.push({ id: 'check', from: 'c1-10', draw(lt, c) {
    const T = c.t, b10 = A('c1-10', 0), op = W('c1-10', 1, 'Open Command'), tp = W('c1-10', 1, 'type python'), en = W('c1-10', 1, 'Enter');
    const b11 = A('c1-11', 0), vn = W('c1-11', 0, 'version number'), rdy = A('c1-11', 1);
    const b12 = A('c1-12', 0), mi = W('c1-12', 0, 'macOS installer'), tt = A('c1-12', 1), p3 = W('c1-12', 1, 'python three'), end = c.shot.end;
    const cam = camStill(T, b10, end);
    let w = sky(T, 'skyC', 0.04, 0.2);
    const cmd = 'python --version', typed = seg(T, tp, en - 0.1);
    const mv = r(T, b12 - 0.1, b12 + 0.6);
    const rows = [{ s: 'C:\\Users\\you> ' + cmd.slice(0, Math.ceil(cmd.length * typed)), k: seg(T, op, op + 0.3) }, { s: PYV, k: seg(T, en + 0.3, en + 0.6), col: C.mint }];
    let g = terminal(1100, 380, 'Command Prompt', rows, 40);
    const box = seg(T, vn - 0.2, vn + 0.2);
    if (box > 0) g += `<rect x="${f(-550 + 26)}" y="${f(-190 + 120 + 60 - 46)}" width="${f(PYV.length * 40 * CW + 22)}" height="62" rx="12" fill="none" stroke="${C.mint}" stroke-width="4" opacity="${box.toFixed(3)}"/>`;
    const pe = env(T, en - 0.1, en + 0.3, 0.1, 0.2);
    w += put(E.lerp(960, 560, mv), E.lerp(480, 420, mv), E.lerp(1, 0.72, mv) * Math.min(1, pop(T, b10 - 0.2, 1.0)), g);
    if (pe > 0) w += put(E.lerp(960, 560, mv), 760, 1, pill(0, 0, 1 + 0.1 * pe, 'Enter', C.amber, '#2A1A00', 30, pe));
    w += put(E.lerp(960, 560, mv), E.lerp(820, 680, mv), Math.min(1.1, pop(T, rdy, 0.8)), bigTick(1));
    w += tagPill(E.lerp(960, 560, mv), 140, pop(T, rdy + 0.2, 0.9), 'Python is ready', C.mint, '#0B4A3A', 32);
    // the Mac
    if (T > b12 - 0.3) {
      const mrows = [{ s: '% python3 --version', k: seg(T, p3 - 0.2, p3 + 1.0) }, { s: PYV, k: seg(T, p3 + 1.4, p3 + 1.7), col: C.mint }];
      w += put(1440, 560, 0.72 * Math.min(1, pop(T, b12, 1.0)), terminal(900, 380, 'Terminal', mrows, 40, true));
      w += tagPill(1440, 300, pop(T, b12 + 0.2, 0.9), 'On a Mac', C.lilac, '#2B2470', 30);
      w += tagPill(1440, 820, pop(T, mi - 0.1, 0.9), 'python.org: macOS installer', '#2B2470', '#E0E4FF', 28);
    }
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c1-13 .. c1-14: the install manager, then the exam note ----------
  shots.push({ id: 'note', from: 'c1-13', draw(lt, c) {
    const T = c.t, b13 = A('c1-13', 0), im = W('c1-13', 0, 'install manager'), su = A('c1-13', 1), nb = W('c1-13', 1, 'no box');
    const b14 = A('c1-14', 0), l1 = W('c1-14', 1, 'Tick'), l2 = W('c1-14', 1, 'check with'), end = c.shot.end;
    const cam = camStill(T, b13, end);
    let w = sky(T, 'skyN', 0.06, 0.2) + ground(T, 'gN');
    const mOut = 1 - seg(T, b14 - 0.3, b14 + 0.2);
    if (mOut > 0) {
      let g = card(820, 420, 'Python install manager', C.lilac, [], 44, 'Gabarito');
      g += txt(-370, -60, 'Also on python.org, newer', 30, '#9A98C8', 600, 'Lexend', 'start');
      ['python', 'py'].forEach((t, i) => { const k = pop(T, im + 0.2 + i * 0.25, 0.8); if (k > 0) g += put(-250 + i * 220, 40, Math.min(1.1, k), chip(t, C.cyan, '#0B2A4A', 40)); });
      const nk = seg(T, nb - 0.2, nb + 0.3);
      if (nk > 0) g += `<g opacity="${nk.toFixed(3)}">${txt(-370, 150, 'No PATH box to tick', 36, C.mint, 700, 'Lexend', 'start')}</g>` + put(300, 140, Math.min(1.1, pop(T, nb, 0.8)), `<g transform="scale(0.7)">${bigTick(1)}</g>`);
      w += `<g opacity="${mOut.toFixed(3)}">${put(960, 470, Math.min(1, pop(T, b13 + 0.1, 1.0)), g)}</g>`;
    }
    if (T > b14 - 0.4) {
      const ks = [seg(T, l1 - 0.2, l1 + 0.3), seg(T, l2 - 0.2, l2 + 0.3)];
      const L = [`1.  Tick ${mono('Add python.exe to PATH')}`, `2.  Check: ${mono('python --version')}`];
      w += shown(T, 960, 470, b14 - 0.2, end + 1, sticky(L, ks), -2);
    }
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c1-15: the interpreter is in place; where do you write the code? ----------
  shots.push({ id: 'next', from: 'c1-15', draw(lt, c) {
    const T = c.t, s0 = A('c1-15', 0), wh = A('c1-15', 1), np = W('c1-15', 2, 'Notepad'), sm = W('c1-15', 2, 'smarter'), nx = A('c1-15', 3), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 540, z: 1.04 }], [s0 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 560, z: 0.97 }]]), T, 0.5);
    let w = sky(T, 'skyX', 0.05, 0) + ground(T, 'gX');
    const inner = `<g transform="translate(0 -35)">${interpBox(1, 1)}</g>`;
    w += put(960, 640, 0.62 * Math.min(1, pop(T, s0 - 0.4, 1.0)), laptop(inner, 1));
    const nk = pop(T, np - 0.1, 0.9), ik = pop(T, sm - 0.1, 0.9);
    if (nk > 0) w += put(440, 380, Math.min(1, nk), `<rect x="-240" y="-140" width="480" height="280" rx="18" fill="#FFFFFF"/><rect x="-240" y="-140" width="480" height="50" rx="18" fill="#E5E5EA"/>${txt(0, -106, 'Notepad', 26, '#333333', 700, 'Lexend')}${txt(-210, -20, 'print("Hello")', 30, '#222222', 500, MONO, 'start')}${txt(0, 110, 'plain text', 26, '#888888', 600, 'Lexend')}`, -3);
    if (ik > 0) w += put(1480, 380, Math.min(1, ik), `<rect x="-240" y="-140" width="480" height="280" rx="18" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="4"/>${txt(-200, -90, 'IDE', 30, C.amber, 800, 'Gabarito', 'start')}<rect x="120" y="-118" width="96" height="40" rx="20" fill="${C.mint}"/>${txt(168, -90, 'Run', 24, '#0B4A3A', 800)}<text x="-210" y="-20" font-family="${MONO}" font-weight="600" font-size="30" xml:space="preserve">${spans('print("Hello")')}</text>${txt(-210, 40, 'Hello', 28, C.mint, 600, MONO, 'start')}`, 3);
    if (sm > 0 && T > sm + 0.3) w += txt(960, 400, '?', 140, C.amber, 800, 'Gabarito', 'middle', Math.min(1, pop(T, sm + 0.3, 0.8)));
    w += tagPill(960, 140, pop(T, wh, 0.9), 'Where do you write your code?', C.amber, '#2A1A00', 32);
    w += tagPill(960, 1010, pop(T, nx, 0.9), 'Next: text editor vs IDE', '#2B2470', '#E0E4FF', 30);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-2/c1'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
      add(0.3, 'pop', 0.4);
      add(A('c1-02', 0), 'whoosh', 0.3, 0.6);
      add(W('c1-02', 1, 'nothing') - 0.1, 'low', 0.3);
      add(W('c1-03', 0, 'putting') + 0.7, 'pop', 0.5);
      add(W('c1-04', 1, 'Downloads'), 'tap', 0.45);
      add(W('c1-04', 1, 'Windows installer') + 0.6, 'paper', 0.4, 0.5);
      add(A('c1-05', 0), 'pop', 0.4);
      add(A('c1-06', 1) + 0.1, 'tick', 0.6);
      add(W('c1-07', 1, 'on that list'), 'chime', 0.3);
      add(W('c1-08', 0, 'not recognized') - 0.2, 'low', 0.35);
      add(W('c1-09', 0, 'Install Now'), 'tap', 0.55);
      add(W('c1-09', 0, 'bar to fill') + 0.9, 'chime', 0.35);
      add(W('c1-10', 1, 'type python'), 'key', 0.35);
      add(W('c1-10', 1, 'Enter') - 0.1, 'tap', 0.5);
      add(A('c1-11', 1), 'tick', 0.5);
      add(A('c1-12', 0), 'pop', 0.4);
      add(W('c1-13', 1, 'no box'), 'tick', 0.4);
      add(A('c1-14', 0), 'paper', 0.5, 0.6);
      add(A('c1-15', 0), 'whoosh', 0.25, 1.0);
      add(A('c1-15', 3), 'chime', 0.4);
      return o;
    },
  };
})();
