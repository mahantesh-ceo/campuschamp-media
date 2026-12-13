// Episode 5 "Watch it run": narrator-led, same look as Episodes 1-4 (the art kit below is copied from c4.js). The
// five-line program from the end of Episode 4 runs line by line: the bar glides past the comment; print, strings,
// commas, number or text (dynamically typed), the star; threads from each line to its output; the output beside a
// real label; the shuffle; next: when Python gets stuck.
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

  // ---------- shared pieces for Episode 5 ----------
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
  // o: lines, typed, slot[], lift[], dim[], red[] (0..1 per line), bar (slot or null), barK, press, title,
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
      const y = lineY(n, o.bar);
      s += `<g opacity="${E.clamp(o.barK ?? 1).toFixed(3)}">${E.glow(-w / 2 + 40, y - 13, 60, C.amber, 0.35)}<rect x="${-w / 2 + 14}" y="${f(y - 42)}" width="${w - 28}" height="58" rx="14" fill="${C.amber}" opacity="0.2"/><rect x="${-w / 2 + 14}" y="${f(y - 42)}" width="10" height="58" rx="5" fill="${C.amber}"/></g>`;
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
    for (let i = 0; i < n; i++) s += txt(-w / 2 + 48, lineY(n, i), String(i + 1), 28, '#5B4FC4', 700, MONO, 'middle');
    return s;
  }
  // the output panel; outs: [{ s, k (typed 0..1), hi (0..1), op }]
  const OS = 34, OX = -TW / 2 + 36;
  const OH = (n) => 78 + n * 52;
  const outRowY = (n, i) => -OH(n) / 2 + 92 + i * 52;
  const outX = (col) => OX + col * OS * CW;
  const OUT_DY = panelH(5) / 2 + 30 + OH(4) / 2; // output panel centre below the code panel centre
  const rowY = (i) => OUT_DY + outRowY(4, i); // an output row's baseline, in code-panel coordinates
  function outPanel(T, outs, n = 4) {
    const H = OH(n), w = TW;
    let s = `<rect x="${-w / 2}" y="${f(-H / 2)}" width="${w}" height="${f(H)}" rx="24" fill="#14113F" stroke="${C.mint}" stroke-width="3"/>`;
    s += txt(-w / 2 + 28, -H / 2 + 36, 'OUTPUT', 22, C.mint, 800, 'Gabarito', 'start');
    outs.forEach((oo, i) => {
      if (!oo || oo.k <= 0) return;
      const y = outRowY(n, i), nn = Math.ceil(oo.s.length * E.clamp(oo.k)), op = oo.op ?? 1;
      if (oo.hi > 0) s += `<rect x="${-w / 2 + 18}" y="${f(y - 36)}" width="${f(oo.s.length * OS * CW + 36)}" height="50" rx="12" fill="${C.amber}" opacity="${(0.3 * oo.hi * op).toFixed(3)}"/>`;
      s += `<text x="${OX}" y="${f(y)}" font-family="${MONO}" font-weight="600" font-size="${OS}" fill="#FFFFFF" xml:space="preserve" opacity="${op.toFixed(3)}">${E.esc(oo.s.slice(0, nn))}</text>`;
    });
    return s;
  }

  // the prescription, with an amber reading glow per line and a pencil note in its margin
  const RXL = ['Paracetamol 500 mg', 'Take 1 tablet', '3 times a day, after food'];
  function rxCard(T, glow = [0, 0, 0], noteK = 0) {
    let s = `<rect x="-290" y="-300" width="580" height="600" rx="22" fill="#05041A" opacity="0.3" transform="translate(10 14)"/>
      <rect x="-290" y="-300" width="580" height="600" rx="22" fill="#FFF8EC"/>
      <rect x="-290" y="-300" width="580" height="70" rx="22" fill="${C.mint}"/><rect x="-290" y="-256" width="580" height="26" fill="${C.mint}"/>
      ${txt(0, -252, 'CAMPUS PHARMACY', 30, '#0B4A3A', 800)}
      <text x="-240" y="-150" font-family="Gabarito" font-weight="800" font-size="72" fill="#4F46E5">R<tspan font-size="44" dy="16">x</tspan></text>`;
    // the pencil note: grey, slanted, for people only
    if (noteK > 0) s += `<ellipse cx="150" cy="-168" rx="140" ry="44" fill="${C.lilac}" opacity="${(0.35 * E.clamp(noteK)).toFixed(3)}"/>`;
    s += `<g transform="rotate(-6 150 -168)">${txt(150, -160, 'check stock', 34, '#6B6F86', 500, 'Lexend', 'middle')}<path d="M60,-142 q45,8 90,0 t90,0" fill="none" stroke="#8A8EA3" stroke-width="3" stroke-linecap="round"/></g>`;
    RXL.forEach((t, i) => {
      const y = -58 + i * 92;
      if (glow[i] > 0) s += `<rect x="-266" y="${y - 38}" width="536" height="76" rx="18" fill="${C.amber}" opacity="${(0.5 * E.clamp(glow[i])).toFixed(3)}"/>`;
      s += `<circle cx="-230" cy="${y}" r="22" fill="${STEP_COL[i]}"/>${txt(-230, y + 9, String(i + 1), 26, '#14113F', 800)}${txt(-190, y + 11, E.esc(t), 32, '#14113F', 600, 'Lexend', 'start')}`;
    });
    return s + `<path d="M60,220 q30,-30 60,0 t60,0" fill="none" stroke="#4F46E5" stroke-width="5" stroke-linecap="round"/>`;
  }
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
  const IX = {
    str: [FIRST[3].indexOf('"Strength:"'), FIRST[3].indexOf('500'), FIRST[3].lastIndexOf('"mg"')],
    commas: [FIRST[3].indexOf(','), FIRST[3].lastIndexOf(',')],
    star: FIRST[4].indexOf('*'), sum: FIRST[4].indexOf('500'), three: FIRST[4].indexOf('3,'),
  };
  const SHUF = [0, 3, 4, 1, 2]; // display slot of each line when the four print lines are shuffled

  // ---------- w1-01 .. w1-14: the whole program, run line by line ----------
  shots.push({ id: 'run', from: 'w1-01', draw(lt, c) {
    const T = c.t, end = c.shot.end;
    const t01 = A('w1-01', 1);
    const press = W('w1-02', 0, 'Run'), hash = W('w1-02', 1, 'hash'), wb = A('w1-02', 2), ds = A('w1-02', 3);
    const g0 = wb + 0.3, g1 = ds + 1.0; // the bar glides over the comment
    const c3 = A('w1-03', 0), pn = W('w1-03', 0, 'pencil note'), sk3 = A('w1-03', 1), cm = W('w1-03', 2, 'comment');
    const nl = A('w1-04', 0), there = A('w1-04', 1), pd = W('w1-04', 2, 'print');
    const c5 = A('w1-05', 0), q5 = W('w1-05', 0, 'come out'), ev = A('w1-05', 1), ex = W('w1-05', 1, 'exclamation'), st = W('w1-05', 2, 'string');
    const c6 = A('w1-06', 0), nw = W('w1-06', 1, 'new line');
    const c7 = A('w1-07', 0), it3 = W('w1-07', 0, 'three items'), cms = W('w1-07', 0, 'commas'), sh7 = A('w1-07', 1), sp7 = W('w1-07', 1, 'space');
    const fh = W('w1-08', 1, 'five hundred'), nt = A('w1-08', 2);
    const dy = W('w1-09', 1, 'dynamically'), kd = A('w1-09', 2);
    const c10 = A('w1-10', 0), star = W('w1-10', 1, 'star'), mul = W('w1-10', 1, 'multiply');
    const t3 = W('w1-11', 0, 'times three'), tf = A('w1-11', 1), first = W('w1-11', 1, 'first'), prints = W('w1-11', 1, 'prints');
    const c12 = A('w1-12', 0), cq = W('w1-12', 1, 'comment');
    const c13 = A('w1-13', 0), lfl = A('w1-13', 1);
    const c14 = A('w1-14', 0), sh14 = A('w1-14', 1), ord = A('w1-14', 2);
    const land7 = sh7 + 1.15;
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 540, z: 1.05 }], [t01 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.5);
    let w = sky(T, 'skyW', 0.0, 0.3);
    // layout: centred, then moved left to make room for the notebook cards, then a little more for the label
    const lay = r(T, t01 - 0.2, t01 + 0.8), toL = r(T, c3 - 0.3, c3 + 0.6), toL2 = r(T, c13 - 0.2, c13 + 0.6);
    const GX = E.lerp(E.lerp(960, 580, toL), 540, toL2), GY = E.lerp(530, 410, lay), SC = E.lerp(0.9, 0.95, lay);
    const toW = (x, y) => [GX + SC * x, GY + SC * y];

    // ----- the amber bar -----
    let bar = null, barK = 0, prs = env(T, press - 0.05, press + 0.25, 0.08, 0.15);
    if (T > press + 0.2) {
      barK = r(T, press + 0.2, press + 0.5);
      bar = E.lerp(-0.75, 1, r(T, g0, g1, 'sine'));
      if (T > g1 && T < nl) barK = 0.55;
      if (T >= nl) barK = 0.55 + 0.45 * r(T, nl, nl + 0.15);
      bar += r(T, c6, c6 + 0.35) + r(T, c7, c7 + 0.35) + r(T, c10 + 0.1, c10 + 0.45);
      barK *= 1 - seg(T, c12, c12 + 0.5);
    }
    const dimAll = 0.6 * (1 - r(T, t01, t01 + 0.6));
    const passK = bar == null ? 0 : E.clamp(1 - Math.abs(bar) / 0.6) * (T < g1 + 0.2 ? 1 : 0);
    const dim = FIRST.map((_, i) => Math.max(dimAll, i === 0 ? 0.55 * r(T, g1 - 0.9, g1 - 0.2) : 0));

    // ----- the shuffle (w1-14): the four print lines move like cards, then come back -----
    const MV = 0.7, mv1 = c14 + 0.3, mv2 = ord - 0.1;
    const shK = r(T, mv1, mv1 + MV) * (1 - r(T, mv2, mv2 + MV));
    const slot = FIRST.map((_, i) => E.lerp(i, SHUF[i], shK));
    const lift = FIRST.map((_, i) => (i === 0 ? 0 : Math.min(1, env(T, mv1 - 0.1, mv1 + MV + 0.2, 0.2, 0.3) + env(T, mv2 - 0.1, mv2 + MV + 0.2, 0.2, 0.3))));
    const run1 = sh14 - 0.25, run2 = mv2 + MV + 0.25;
    [run1, run2].forEach((rt) => {
      prs = Math.max(prs, env(T, rt - 0.05, rt + 0.25, 0.08, 0.15));
      if (T > rt && T < rt + 2.3) { bar = 1 + stepSlot(T, [rt + 0.1, rt + 0.55, rt + 1.0, rt + 1.45]); barK = env(T, rt, rt + 2.3, 0.15, 0.4); }
    });

    // ----- character glows -----
    const hi = [
      { line: 0, a: 0, b: 1, col: C.lilac, k: Math.max(env(T, hash - 0.1, wb, 0.2, 0.3), passK) },
      { line: 1, a: 0, b: 5, col: C.cyan, k: env(T, pd - 0.1, c5, 0.2, 0.3) },
      { line: 1, a: 7, b: 30, col: C.orange, k: 0.6 * env(T, c5 + 0.4, ev, 0.3, 0.3) },
      { line: 1, a: 6, b: 7, col: C.orange, k: env(T, c5, ev, 0.2, 0.3) },
      { line: 1, a: 31, b: 32, col: C.orange, k: env(T, c5, ev, 0.2, 0.3) },
      { line: 3, a: IX.commas[0], b: IX.commas[0] + 1, col: C.lilac, k: env(T, cms - 0.1, sh7 + 0.6, 0.2, 0.3) },
      { line: 3, a: IX.commas[1], b: IX.commas[1] + 1, col: C.lilac, k: env(T, cms - 0.1, sh7 + 0.6, 0.2, 0.3) },
      { line: 3, a: IX.str[1], b: IX.str[1] + 3, col: C.pink, k: env(T, fh - 0.1, c10 - 0.2, 0.2, 0.3) },
      { line: 3, a: IX.str[0], b: IX.str[0] + 11, col: C.orange, k: env(T, nt, c10 - 0.2, 0.2, 0.3) },
      { line: 3, a: IX.str[2], b: IX.str[2] + 4, col: C.orange, k: env(T, nt, c10 - 0.2, 0.2, 0.3) },
      { line: 4, a: IX.star, b: IX.star + 1, col: C.amber, k: env(T, star - 0.1, mul + 0.8, 0.2, 0.3) },
      { line: 4, a: IX.sum, b: IX.sum + 7, col: C.amber, k: env(T, t3 - 0.2, prints, 0.2, 0.3) },
    ];
    const box = [0, 1, 2].map((i) => ({ line: 3, a: IX.str[i], b: IX.str[i] + [11, 3, 4][i], k: pop(T, it3 + i * 0.2, 0.8) * (1 - seg(T, land7 - 0.3, land7)) }));
    const swap = { line: 4, col: IX.star, ch: '×', k: env(T, star + 0.3, mul + 0.6, 0.15, 0.2) };

    // ----- the output rows -----
    let outs = [
      { s: OUT4[0], k: seg(T, there, there + 0.6), hi: env(T, q5 + 0.6, ev + 0.4, 0.15, 0.3) },
      { s: OUT4[1], k: seg(T, c6 + 0.5, c6 + 1.0), hi: env(T, nw - 0.1, nw + 1.4, 0.2, 0.3) },
      { s: OUT4[2], k: T >= land7 ? 1 : 0, hi: env(T, land7, land7 + 0.8, 0.1, 0.4) },
      { s: OUT4[3], k: seg(T, prints - 0.1, prints + 0.4) },
    ];
    if (T > c14 + 0.1) {
      if (T < run1 + 0.2) { const cl = 1 - seg(T, c14 + 0.1, c14 + 0.4); outs = outs.map((o) => ({ ...o, hi: 0, op: cl })); }
      else if (T < mv2 + 0.2) outs = [3, 4, 1, 2].map((ln, j) => ({ s: OUT4[ln - 1], k: seg(T, run1 + 0.3 + j * 0.45, run1 + 0.55 + j * 0.45), op: 1 - seg(T, mv2 - 0.1, mv2 + 0.2) }));
      else outs = OUT4.map((s, j) => ({ s, k: seg(T, run2 + 0.3 + j * 0.45, run2 + 0.55 + j * 0.45) }));
    }

    // ----- the group: code panel and output panel -----
    let g = codePanel(T, { lines: FIRST, title: 'first_program.py', titleK: r(T, 0.2, 0.9), dim, bar, barK, press: prs, hi, box, swap, slot, lift });
    g += `<g opacity="${lay.toFixed(3)}" transform="translate(0 ${f(OUT_DY)})">${outPanel(T, outs)}</g>`;
    // w1-03: the hop over the comment
    g += hop(-TW / 2 + 70, lineY(5, -0.7) - 13, lineY(5, 1) - 13, r(T, sk3, sk3 + 0.6) * (1 - seg(T, nl - 0.6, nl)));
    // w1-05: the words inside the quotes lift out and land on the output row, exactly as written
    const fk = r(T, q5 - 0.2, q5 + 0.6), fo = env(T, q5 - 0.2, q5 + 0.9, 0.1, 0.25);
    if (fo > 0) g += `<text x="${f(E.lerp(colX(7), OX, fk))}" y="${f(E.lerp(lineY(5, 1), rowY(0), fk) - Math.sin(fk * Math.PI) * 40)}" font-family="${MONO}" font-weight="600" font-size="${f(E.lerp(FS, OS, fk))}" fill="${C.orange}" xml:space="preserve" opacity="${fo.toFixed(3)}">${E.esc(OUT4[0])}</text>`;
    // every letter, every space: a glint runs along the row; the exclamation mark bounces
    const gl = seg(T, ev, ex);
    if (gl > 0 && gl < 1) g += `<rect x="${f(outX(E.lerp(0, 24, gl)) - 14)}" y="${f(rowY(0) - 36)}" width="28" height="50" rx="8" fill="#FFFFFF" opacity="${(0.45 * Math.sin(gl * Math.PI)).toFixed(3)}"/>`;
    const bk = seg(T, ex, ex + 0.55);
    if (bk > 0 && bk < 1 && T < c14) {
      const x = outX(23), hb = Math.sin(bk * Math.PI);
      g += `<rect x="${f(x - 2)}" y="${f(rowY(0) - 36)}" width="${f(OS * CW + 4)}" height="46" fill="#14113F"/>` + put(x + OS * CW / 2, rowY(0) - hb * 22, 1 + 0.5 * hb, txt(0, 0, '!', OS, C.amber, 800, MONO));
    }
    // w1-06: a small arrow at the new row
    const ak = env(T, nw - 0.1, c7 + 0.2, 0.2, 0.3);
    if (ak > 0) g += `<path d="M${-TW / 2 - 70},${f(rowY(1) - 12)} L${-TW / 2 - 20},${f(rowY(1) - 12)} M${-TW / 2 - 38},${f(rowY(1) - 28)} L${-TW / 2 - 20},${f(rowY(1) - 12)} L${-TW / 2 - 38},${f(rowY(1) + 4)}" fill="none" stroke="${C.amber}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity="${ak.toFixed(3)}"/>`;
    // w1-07: the three items slide down onto the output row, one after another
    [[IX.str[0] + 1, 0, 'Strength:'], [IX.str[1], 10, '500'], [IX.str[2] + 1, 14, 'mg']].forEach(([cc, oc, t], i) => {
      const k = seg(T, sh7 + 0.2 + i * 0.12, sh7 + 0.95 + i * 0.12);
      if (k <= 0 || T >= land7) return;
      const e = E.ease.io(k);
      g += `<text x="${f(E.lerp(colX(cc), outX(oc), e))}" y="${f(E.lerp(lineY(5, 3), rowY(2), e))}" font-family="${MONO}" font-weight="700" font-size="${f(E.lerp(FS, OS, e))}" fill="${i === 1 ? C.pink : C.orange}" xml:space="preserve">${E.esc(t)}</text>`;
    });
    // ... with a space between each
    const spk = env(T, sp7 - 0.1, sp7 + 1.8, 0.2, 0.4);
    if (spk > 0 && T < c14) [9, 13].forEach((cc) => { g += `<rect x="${f(outX(cc) + 2)}" y="${f(rowY(2) + 8)}" width="${f(OS * CW - 4)}" height="8" rx="4" fill="${C.amber}" opacity="${spk.toFixed(3)}"/>`; });
    // w1-11: '3 times a day, after food' ghosts in beside the 3
    const gk = env(T, t3 - 0.2, tf - 0.1, 0.3, 0.4);
    if (gk > 0) {
      const x = colX(IX.three) + FS * CW / 2;
      g += `<g opacity="${(0.92 * gk).toFixed(3)}"><path d="M${f(x)},${f(lineY(5, 4) + 12)} L${f(x)},${f(lineY(5, 4) + 34)}" stroke="${C.amber}" stroke-width="4"/>${put(x + 60, lineY(5, 4) + 70, 1, chip('3 times a day, after food', '#FFF8EC', '#14113F', 30, 'Lexend'))}</g>`;
    }
    // w1-12: threads link each print line to the row it made; the comment has none
    const thOut = 1 - seg(T, c13 + 0.2, c13 + 0.7);
    for (let j = 0; j < 4; j++) {
      const tk = r(T, c12 + 0.3 + j * 0.5, c12 + 0.9 + j * 0.5) * thOut;
      if (tk <= 0) continue;
      const x0 = TW / 2 + 6, y0 = lineY(5, j + 1) - 12, y1 = rowY(j) - 12, bx = x0 + 80 + j * 34;
      g += `<path d="M${x0},${f(y0)} C${f(bx)},${f(y0)} ${f(bx)},${f(y1)} ${x0},${f(y1)}" fill="none" stroke="${C.amber}" stroke-width="4" stroke-dasharray="900" stroke-dashoffset="${f(900 * (1 - tk))}" opacity="0.9"/>`;
      g += `<circle cx="${x0}" cy="${f(y0)}" r="7" fill="${C.amber}" opacity="${tk.toFixed(3)}"/><circle cx="${x0}" cy="${f(y1)}" r="7" fill="${C.amber}" opacity="${tk.toFixed(3)}"/>`;
    }
    const skk = r(T, cq - 0.1, cq + 0.4) * thOut;
    if (skk > 0) g += `<g opacity="${skk.toFixed(3)}"><rect x="${-TW / 2 + 76}" y="${f(lineY(5, 0) - 42)}" width="${f(FIRST[0].length * FS * CW + 28)}" height="58" rx="12" fill="none" stroke="${C.lilac}" stroke-width="3" stroke-dasharray="10 8"/>${txt(TW / 2 - 40, lineY(5, 0), 'skipped', 30, C.lilac, 700, 'Lexend', 'end')}</g>`;
    w += put(GX, GY, SC, g);

    // ----- the notebook side (world coordinates) -----
    // w1-03: the prescription with its pencil note; the reading glow passes straight over the note
    const rk = pop(T, c3 + 0.1, 1.0), rOut = 1 - seg(T, cm - 0.7, cm - 0.3);
    if (rk > 0 && rOut > 0) {
      const steps = [sk3 + 0.35, sk3 + 0.8, sk3 + 1.25];
      const gls = steps.map((t, i) => env(T, t - 0.05, i === 2 ? cm - 0.5 : steps[i + 1], 0.12, 0.15));
      let rs = rxCard(T, gls, env(T, pn - 0.1, sk3 + 0.2, 0.25, 0.3));
      rs += hop(-272, -190, -66, r(T, sk3, sk3 + 0.4));
      w += `<g opacity="${rOut.toFixed(3)}">${put(1490, 530, 0.74 * Math.min(1, rk), rs)}</g>`;
    }
    w += newWordBlock(T, 'COMMENT', ['A note for people, after a # sign.', 'Python skips it.'], cm - 0.1, pd - 0.3);
    w += shown(T, 1490, 520, pd - 0.1, st - 0.4, card(600, 250, 'print( )', C.cyan, ['Shows text or numbers', 'on the screen.']));
    w += newWordBlock(T, 'STRING', ['Text inside quotes,', 'shown exactly as written.'], st - 0.1, c7 - 0.2);
    w += shown(T, 1490, 520, cms - 0.1, fh - 0.4, card(640, 300, 'a, b, c', C.lilac, ['Commas separate the items.', 'Python shows them in a row,', 'with a space between each.']));
    // w1-08: number or text?
    {
      const up = r(T, dy - 0.6, dy);
      const rows = [['"Strength:"', C.orange, 'text', nt + 0.1], ['500', C.pink, 'number', fh], ['"mg"', C.orange, 'text', nt + 0.3]];
      let s = `<rect x="-312" y="-162" width="640" height="340" rx="26" fill="#05041A" opacity="0.35"/><rect x="-320" y="-170" width="640" height="340" rx="26" fill="#14113F" stroke="${C.pink}" stroke-width="4"/>${txt(0, -110, 'Number or text?', 38, '#FFFFFF', 800)}`;
      rows.forEach(([code, col, tag, t0], i) => {
        const k = pop(T, t0, 0.8); if (k <= 0) return;
        s += put(-110, -30 + i * 76, Math.min(1.1, k), chip(code, '#0E0C2E', col, 34)) + `<path d="M40,${-40 + i * 76} L90,${-40 + i * 76}" stroke="#8B87F5" stroke-width="4"/>` + put(190, -30 + i * 76, Math.min(1.1, k), chip(tag, col, '#14113F', 30, 'Lexend'));
      });
      w += shown(T, 1490, E.lerp(520, 330, up), fh - 0.2, c10 - 0.3, s);
    }
    // w1-09: EXAM NOTE
    {
      const ks = [r(T, dy + 0.2, dy + 0.7), r(T, kd, kd + 0.5), r(T, kd + 0.6, kd + 1.1), r(T, kd + 1.2, kd + 1.7)];
      const L = [['Dynamically typed:', 800], ['Python works out by itself', 600], ['whether a value is', 600], ['a number or text.', 600]];
      let s = `<rect x="-330" y="-160" width="660" height="320" rx="10" fill="#05041A" opacity="0.3" transform="translate(8 12)"/><rect x="-330" y="-160" width="660" height="320" rx="10" fill="${C.amber}"/>${txt(-290, -108, 'EXAM NOTE', 28, '#5A3B00', 800, 'Gabarito', 'start')}`;
      L.forEach(([t, wt], i) => { if (ks[i] > 0) s += txt(-290 + (1 - ks[i]) * 20, -48 + i * 54, E.esc(t), 34, '#2A1A00', wt, 'Lexend', 'start', ks[i]); });
      w += shown(T, 1490, 760, dy - 0.2, c10 - 0.3, s, -2);
    }
    // w1-10: the star means multiply
    w += shown(T, 1490, 330, mul - 0.2, c12 + 0.3, card(600, 250, '*  =  ×', C.amber, ['The star sign means', 'multiply.'], 56));
    // w1-11: the sum lifts out, spins like a calculator wheel and becomes 1500; only then does it print
    {
      const [sx, sy] = toW(colX(IX.sum) + 3.5 * FS * CW, lineY(5, 4) - 13), CX = 1490, CY = 660;
      const fly = r(T, tf, tf + 0.7), done = first + 0.4;
      if (fly > 0 && fly < 1) w += put(E.lerp(sx, CX, fly), E.lerp(sy, CY - 70, fly) - Math.sin(fly * Math.PI) * 60, E.lerp(SC, 1, fly), chip('500 * 3', C.amber, '#2A1A00', 38));
      const ck = pop(T, tf + 0.6, 0.9), cOut = 1 - seg(T, c12 - 0.1, c12 + 0.3);
      if (ck > 0 && cOut > 0) {
        let s = `<rect x="-232" y="-142" width="480" height="260" rx="26" fill="#05041A" opacity="0.35"/><rect x="-240" y="-150" width="480" height="260" rx="26" fill="#14113F" stroke="${C.amber}" stroke-width="4"/>`;
        s += put(0, -70, 1, chip('500 * 3', C.amber, '#2A1A00', 38));
        const spin = T < done, val = spin ? String(1000 + ((Math.floor(T * 17) * 7919) % 9000)) : '1500';
        const vk = spin ? 1 : Math.min(1.15, pop(T, done, 0.8));
        s += put(0, 56, vk, txt(0, 0, val, 92, spin ? '#8B87F5' : C.pink, 800, MONO));
        if (spin) s += `<rect x="-130" y="-20" width="260" height="10" fill="#14113F" opacity="0.6"/><rect x="-130" y="52" width="260" height="10" fill="#14113F" opacity="0.6"/>`;
        w += `<g opacity="${cOut.toFixed(3)}">${put(CX, CY, Math.min(1.1, ck), s)}</g>`;
        w += pill(CX, 860, Math.min(1, pop(T, tf + 1.0, 0.9)), 'daily dose = strength × times a day', C.amber, '#2A1A00', 28, cOut);
      }
      // the 1500 travels to the output, then the line prints
      const go = r(T, prints - 0.6, prints - 0.1);
      if (go > 0 && go < 1) { const [ox, oy] = toW(outX(12) + 2 * OS * CW, rowY(3) - 12); w += put(E.lerp(CX, ox, go), E.lerp(CY + 30, oy, go) - Math.sin(go * Math.PI) * 50, E.lerp(1, SC * 0.6, go), txt(0, 30, '1500', 92, C.pink, 800, MONO)); }
    }
    // w1-13: a real label beside the output; row by row they match; the welcome row gets a wink
    {
      const lin = r(T, c13 + 0.1, c13 + 0.8, 'out'), lout = r(T, c14 + 0.1, c14 + 0.7, 'in');
      if (lin > 0 && lout < 1) {
        const yb = (i) => GY + SC * rowY(i), LXc = E.lerp(2300, 1440, lin) + lout * 900;
        const top = yb(1) - 82, bot = yb(3) + 28;
        let s = `<rect x="-224" y="${f(top + 10)}" width="460" height="${f(bot - top)}" rx="14" fill="#05041A" opacity="0.3"/><rect x="-230" y="${f(top)}" width="460" height="${f(bot - top)}" rx="14" fill="#FFFFFF"/>
          <rect x="-230" y="${f(top)}" width="460" height="42" rx="14" fill="${C.mint}"/><rect x="-230" y="${f(top + 26)}" width="460" height="16" fill="${C.mint}"/>${txt(0, top + 30, 'CAMPUS PHARMACY', 22, '#0B4A3A', 800)}`;
        [1, 2, 3].forEach((i) => { s += txt(-200, yb(i), E.esc(OUT4[i]), 28, '#14113F', i === 1 ? 700 : 500, 'Lexend', 'start'); });
        w += put(LXc, 0, 1, s);
        // the ticks, row by row, from the drug line down
        const ox = GX + SC * (OX + 20 * OS * CW) + 24;
        [1, 2, 3].forEach((i, j) => {
          const tk = pop(T, lfl + j * 0.45, 0.8) * (1 - lout);
          if (tk <= 0) return;
          const y = yb(i) - 10;
          w += `<path d="M${f(ox)},${f(y)} L${f(LXc - 244)},${f(y)}" stroke="${C.amber}" stroke-width="3" stroke-dasharray="8 8" opacity="${Math.min(1, tk).toFixed(3)}"/>`;
          w += put((ox + LXc - 244) / 2, y, Math.min(1.15, tk), `<circle r="22" fill="${C.mint}"/><path d="M-10,0 L-3,8 L11,-8" fill="none" stroke="#0B4A3A" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`);
        });
        const wk = pop(T, lfl + 1.5, 0.9) * (1 - lout);
        if (wk > 0) {
          const x = GX + SC * (OX + OUT4[0].length * OS * CW) + 50, y = yb(0) - 12;
          w += put(x, y, Math.min(1.15, wk), `<circle r="24" fill="${C.amber}"/><circle cx="-8" cy="-5" r="4" fill="#2A1A00"/><path d="M3,-5 L13,-5" stroke="#2A1A00" stroke-width="4" stroke-linecap="round"/><path d="M-10,6 Q0,15 10,6" fill="none" stroke="#2A1A00" stroke-width="4" stroke-linecap="round"/>`);
        }
      }
    }
    // w1-14: the rule
    {
      const k1 = r(T, ord + 0.2, ord + 0.7), k2 = r(T, ord + 1.0, ord + 1.5);
      if (k1 > 0) { w += txt(1490, 500, 'The order you write', 52, C.mint, 800, 'Gabarito', 'middle', k1); w += txt(1490, 580, 'is the order you get.', 52, C.amber, 800, 'Gabarito', 'middle', k2); }
    }
    // the opening: the pill from the end of Episode 4, and a fade in from black
    const pk = 1 - seg(T, press - 0.4, press);
    if (pk > 0) w += put(960, 120, 1, `<g opacity="${pk.toFixed(3)}"><rect x="-280" y="-64" width="560" height="112" rx="56" fill="${C.amber}"/>${txt(0, 18, 'Watch it run', 62, '#2A1A00', 800)}</g>`);
    w += `<rect x="-400" y="-400" width="2720" height="1880" fill="#07061C" opacity="${(1 - seg(T, 0, 0.6)).toFixed(3)}"/>`;
    return { world: E.layer(w, cam) };
  } });

  // ---------- w1-15: one line with a mistake; next: when Python gets stuck ----------
  shots.push({ id: 'close', from: 'w1-15', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('w1-15', 0), mk = W('w1-15', 0, 'mistake'), nx = A('w1-15', 1), gs = W('w1-15', 1, 'gets stuck'), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 540, z: 1.04 }], [s0 + 0.5, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 520, z: 1.06 }]]), T, 0.5);
    let w = sky(T, 'skyX', 0.1, 0) + ground(T, 'gX');
    const lose = mk + 0.1;
    const lines = FIRST.map((s, i) => (i === 3 && T > lose ? s.slice(0, -1) : s));
    const red = FIRST.map((_, i) => (i === 3 ? r(T, lose + 0.2, lose + 0.6) : 0));
    const steps = [nx + 0.1, nx + 0.5, nx + 0.9];
    let bar = null, barK = 0;
    if (T > nx - 0.2) {
      bar = 1 + stepSlot(T, steps, 0.3);
      if (T > steps[2] + 0.3) bar += Math.sin(T * 38) * 0.05;
      barK = r(T, nx - 0.2, nx + 0.1);
    }
    let g = codePanel(T, { lines, title: 'first_program.py', red, bar, barK, dim: FIRST.map((_, i) => (i === 0 ? 0.55 : 0)) });
    // the closing bracket drops off
    const dk = seg(T, lose, lose + 0.8);
    if (dk > 0 && dk < 1) g += `<g opacity="${(1 - dk).toFixed(3)}">${put(colX(28) + FS * CW / 2, lineY(5, 3) - 13 + 140 * dk * dk, 1, txt(0, 13, ')', FS, '#E0E4FF', 600, MONO), 70 * dk)}</g>`;
    // a red strip slides in under the code tile: no message yet
    const rs = r(T, lose + 0.6, lose + 1.2, 'out');
    if (rs > 0) {
      const y = panelH(5) / 2 + 30 + (1 - rs) * 40;
      g += `<g opacity="${rs.toFixed(3)}"><rect x="${-TW / 2}" y="${f(y)}" width="${TW}" height="92" rx="22" fill="#3A1426" stroke="${RED}" stroke-width="4"/>
        <circle cx="${-TW / 2 + 56}" cy="${f(y + 46)}" r="28" fill="${RED}"/>${txt(-TW / 2 + 56, y + 60, '!', 40, '#3A1426', 800)}
        <rect x="${-TW / 2 + 110}" y="${f(y + 30)}" width="420" height="12" rx="6" fill="${RED}" opacity="0.35"/><rect x="${-TW / 2 + 110}" y="${f(y + 54)}" width="260" height="12" rx="6" fill="${RED}" opacity="0.25"/></g>`;
    }
    w += put(700, 420, 0.8, g);
    w += put(1540, 560, 0.85, computer(T, { face: T > lose + 0.7 ? 'worried' : 'open', look: -0.7, blink: E.blink(T, 5) }));
    const hq = pop(T, gs - 0.2, 1.0);
    if (hq > 0) w += put(960, 120, hq, `<rect x="-380" y="-60" width="760" height="104" rx="52" fill="${C.amber}"/>${txt(0, 16, 'When Python gets stuck', 54, '#2A1A00', 800)}`);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-1/w1'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      const press = W('w1-02', 0, 'Run'), g0 = A('w1-02', 2) + 0.3;
      o.push({ t: press, name: 'enter', gain: 0.6 });
      o.push({ t: W('w1-02', 1, 'hash'), name: 'blink', gain: 0.45 });
      o.push({ t: g0, name: 'whoosh', gain: 0.3, dur: 2.2 });
      o.push({ t: A('w1-03', 0) + 0.1, name: 'paper', gain: 0.5, dur: 0.6 });
      o.push({ t: A('w1-03', 1), name: 'whoosh', gain: 0.3, dur: 0.5 });
      [0.35, 0.8, 1.25].forEach((d) => o.push({ t: A('w1-03', 1) + d, name: 'tick', gain: 0.6 }));
      o.push({ t: W('w1-03', 2, 'comment') - 0.4, name: 'chime', gain: 0.5 });
      o.push({ t: W('w1-03', 2, 'comment') - 0.05, name: 'title', gain: 0.6 });
      o.push({ t: A('w1-04', 0), name: 'tick', gain: 0.8 });
      for (let i = 0; i < 6; i++) o.push({ t: A('w1-04', 1) + i * 0.1, name: 'key', gain: 0.3 });
      o.push({ t: W('w1-04', 2, 'print'), name: 'pop', gain: 0.5 });
      o.push({ t: W('w1-05', 0, 'come out') - 0.2, name: 'whoosh', gain: 0.35, dur: 0.7 });
      o.push({ t: W('w1-05', 0, 'come out') + 0.6, name: 'pop', gain: 0.5 });
      o.push({ t: W('w1-05', 1, 'exclamation'), name: 'blink', gain: 0.55 });
      o.push({ t: W('w1-05', 2, 'string') - 0.4, name: 'chime', gain: 0.5 });
      o.push({ t: W('w1-05', 2, 'string') - 0.05, name: 'title', gain: 0.6 });
      o.push({ t: A('w1-06', 0), name: 'tick', gain: 0.8 });
      for (let i = 0; i < 5; i++) o.push({ t: A('w1-06', 0) + 0.5 + i * 0.1, name: 'key', gain: 0.3 });
      o.push({ t: W('w1-06', 1, 'new line'), name: 'tap', gain: 0.5 });
      o.push({ t: A('w1-07', 0), name: 'tick', gain: 0.8 });
      [0, 0.2, 0.4].forEach((d) => o.push({ t: W('w1-07', 0, 'three items') + d, name: 'tap', gain: 0.55 }));
      o.push({ t: A('w1-07', 1) + 0.2, name: 'whoosh', gain: 0.35, dur: 0.8 });
      o.push({ t: A('w1-07', 1) + 1.15, name: 'pop', gain: 0.55 });
      o.push({ t: W('w1-07', 1, 'space'), name: 'blink', gain: 0.4 });
      o.push({ t: W('w1-08', 1, 'five hundred'), name: 'pop', gain: 0.5 });
      o.push({ t: A('w1-08', 2) + 0.1, name: 'pop', gain: 0.45 });
      o.push({ t: W('w1-09', 1, 'dynamically') - 0.2, name: 'paper', gain: 0.5, dur: 0.6 });
      o.push({ t: W('w1-09', 1, 'dynamically') + 0.2, name: 'chalk', gain: 0.4, dur: 0.7 });
      o.push({ t: A('w1-10', 0) + 0.1, name: 'tick', gain: 0.8 });
      o.push({ t: W('w1-10', 1, 'star') + 0.3, name: 'blink', gain: 0.5 });
      o.push({ t: W('w1-10', 1, 'multiply') - 0.2, name: 'pop', gain: 0.5 });
      o.push({ t: W('w1-11', 0, 'times three') - 0.2, name: 'paper', gain: 0.4, dur: 0.5 });
      o.push({ t: A('w1-11', 1), name: 'whoosh', gain: 0.35, dur: 0.7 });
      for (let t = A('w1-11', 1) + 0.8; t < W('w1-11', 1, 'first') + 0.35; t += 0.12) o.push({ t, name: 'key', gain: 0.25 });
      o.push({ t: W('w1-11', 1, 'first') + 0.4, name: 'chime', gain: 0.5 });
      o.push({ t: W('w1-11', 1, 'prints') - 0.6, name: 'whoosh', gain: 0.3, dur: 0.5 });
      o.push({ t: W('w1-11', 1, 'prints') - 0.1, name: 'pop', gain: 0.5 });
      o.push({ t: A('w1-12', 0) + 0.3, name: 'chalk', gain: 0.35, dur: 2.0 });
      o.push({ t: W('w1-12', 1, 'comment'), name: 'tap', gain: 0.5 });
      o.push({ t: A('w1-13', 0) + 0.1, name: 'paper', gain: 0.5, dur: 0.6 });
      [0, 0.45, 0.9].forEach((d) => o.push({ t: A('w1-13', 1) + d, name: 'tick', gain: 0.7 }));
      o.push({ t: A('w1-13', 1) + 1.5, name: 'blink', gain: 0.5 });
      const mv1 = A('w1-14', 0) + 0.3, mv2 = A('w1-14', 2) - 0.1, run1 = A('w1-14', 1) - 0.25, run2 = mv2 + 0.95;
      o.push({ t: mv1, name: 'whoosh', gain: 0.4, dur: 0.7 });
      o.push({ t: mv2, name: 'whoosh', gain: 0.4, dur: 0.7 });
      [run1, run2].forEach((rt) => { o.push({ t: rt, name: 'enter', gain: 0.5 }); [0.1, 0.55, 1.0, 1.45].forEach((d) => o.push({ t: rt + d, name: 'tick', gain: 0.5 })); });
      o.push({ t: A('w1-14', 2) + 0.2, name: 'chime', gain: 0.45 });
      o.push({ t: A('w1-15', 0) - 0.1, name: 'whoosh', gain: 0.4, dur: 0.6 });
      o.push({ t: W('w1-15', 0, 'mistake') + 0.1, name: 'tap', gain: 0.6 });
      o.push({ t: W('w1-15', 0, 'mistake') + 0.7, name: 'blink', gain: 0.5 });
      [0.1, 0.5, 0.9].forEach((d) => o.push({ t: A('w1-15', 1) + d, name: 'tick', gain: 0.6 }));
      o.push({ t: W('w1-15', 1, 'gets stuck') - 0.2, name: 'pop', gain: 0.6 });
      return o;
    },
  };
})();
