// Episode 1 "What is a program?" (grown from the approved style sample k1): narrator-led, Kurzgesagt-like. One cute computer, a new picture on
// every line, continuous camera, bold flat colour on deep indigo. Every time comes from the timeline (E.at).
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

  // a simple person (Kurzgesagt-like): big round head, small body. tired: 0..1 droops the eyes and head
  function person(T, tired = 0, skin = '#8D5634', top = '#C7848F') {
    const lid = E.clamp(tired) * 0.9, tilt = Math.sin(T * 1.6) * 3 * tired + tired * 10;
    return `<g><ellipse cx="0" cy="210" rx="110" ry="18" fill="#05041A" opacity="0.3"/>
      <path d="M-80,210 Q-86,70 0,64 Q86,70 80,210 Z" fill="${top}"/>
      <g transform="rotate(${f(tilt)} 0 40)">
        <circle cx="0" cy="-20" r="80" fill="${skin}"/>
        <path d="M-84,-26 Q-80,-112 0,-108 Q82,-110 84,-28 Q60,-70 0,-74 Q-50,-72 -84,-26Z" fill="#1B1433"/>
        ${[-30, 30].map((x) => `<ellipse cx="${x}" cy="-14" rx="11" ry="${f(14 * (1 - lid))}" fill="#1B1433"/><rect x="${x - 14}" y="${f(-30)}" width="28" height="${f(16 * lid + 1)}" fill="${skin}"/>`).join('')}
        <path d="M-16,26 Q0,${f(34 - tired * 12)} 16,26" fill="none" stroke="#3A1F14" stroke-width="5" stroke-linecap="round"/>
      </g></g>`;
  }

  // a coloured step block: number disc + text
  function stepBlock(i, w = 560, text = null, size = 38) {
    const col = STEP_COL[i];
    return `<g><rect x="4" y="8" width="${w}" height="96" rx="26" fill="#05041A" opacity="0.35"/>
      <rect x="0" y="0" width="${w}" height="96" rx="26" fill="${col}"/>
      <rect x="0" y="0" width="${w}" height="48" rx="26" fill="#FFFFFF" opacity="0.14"/>
      <circle cx="52" cy="48" r="30" fill="#14113F"/>${txt(52, 61, String(i + 1), 36, '#FFFFFF', 800)}
      ${txt(104, 48 + size * 0.36, text || E.esc(STEPS[i]), size, '#14113F', 700, 'Lexend', 'start')}</g>`;
  }

  // the printed label
  function label(T, k = 1, dose = 'Take 1 tablet') {
    return `<g><rect x="-170" y="0" width="340" height="${f(200 * k)}" rx="14" fill="#FFFFFF"/>
      <g opacity="${seg(k, 0.5, 1).toFixed(3)}">
      <rect x="-170" y="0" width="340" height="40" rx="14" fill="${C.mint}"/><rect x="-170" y="24" width="340" height="16" fill="${C.mint}"/>
      ${txt(0, 29, 'CAMPUS PHARMACY', 22, '#0B4A3A', 800)}
      ${txt(-146, 84, 'Paracetamol 500 mg', 26, '#14113F', 700, 'Lexend', 'start')}${txt(-146, 124, dose, 24, '#14113F', 500, 'Lexend', 'start')}${txt(-146, 162, '3 times a day, after food', 24, '#14113F', 500, 'Lexend', 'start')}</g></g>`;
  }

  // a speech bubble with text
  function bubble(x, y, s, text, col = '#FFFFFF', ink = '#14113F', size = 40, tail = [-40, 60]) {
    const w = text.length * size * 0.56 + 60, h = size * 1.9;
    return put(x, y, s, `<path d="M${f(-w / 2 + 30)},${f(h / 2 - 2)} L${tail[0]},${tail[1]} L${f(-w / 2 + 80)},${f(h / 2 - 2)}Z" fill="${col}"/>
      <rect x="${f(-w / 2)}" y="${f(-h / 2)}" width="${f(w)}" height="${f(h)}" rx="${f(h / 2)}" fill="${col}"/>${txt(0, size * 0.36, E.esc(text), size, ink, 700, 'Lexend')}`);
  }

  // the prescription card
  function rx(T, lit = [1, 1, 1]) {
    const L = ['Paracetamol 500 mg', 'Take 1 tablet', '3 times a day, after food'];
    return `<g><rect x="-290" y="-300" width="580" height="600" rx="22" fill="#05041A" opacity="0.3" transform="translate(10 14)"/>
      <rect x="-290" y="-300" width="580" height="600" rx="22" fill="#FFF8EC"/>
      <rect x="-290" y="-300" width="580" height="70" rx="22" fill="${C.mint}"/><rect x="-290" y="-256" width="580" height="26" fill="${C.mint}"/>
      <text x="0" y="-252" font-family="Gabarito" font-weight="800" font-size="30" fill="#0B4A3A" text-anchor="middle">CAMPUS PHARMACY</text>
      <text x="-240" y="-150" font-family="Gabarito" font-weight="800" font-size="72" fill="#4F46E5">R<tspan font-size="44" dy="16">x</tspan></text>
      ${L.map((s, i) => `<g opacity="${(0.25 + 0.75 * lit[i]).toFixed(3)}"><circle cx="-230" cy="${-58 + i * 92}" r="22" fill="${STEP_COL[i]}"/><text x="-230" y="${-49 + i * 92}" font-family="Gabarito" font-weight="800" font-size="26" fill="#14113F" text-anchor="middle">${i + 1}</text>
        <text x="-190" y="${-47 + i * 92}" font-family="Lexend" font-weight="600" font-size="32" fill="#14113F">${E.esc(s)}</text></g>`).join('')}
      <path d="M60,220 q30,-30 60,0 t60,0" fill="none" stroke="#4F46E5" stroke-width="5" stroke-linecap="round"/></g>`;
  }

  // flat pharmacy shelves (backdrop for the prescription)
  function shelves(T) {
    const rg = E.rng32(9); let o = '';
    for (let row = 0; row < 4; row++) {
      const y = 170 + row * 210;
      o += `<rect x="-200" y="${y + 120}" width="2320" height="22" fill="#2A2275"/><rect x="-200" y="${y + 116}" width="2320" height="6" fill="#5B4FC4"/>`;
      for (let x = -160; x < 2100;) {
        const w = 40 + rg() * 50, h = 60 + rg() * 60, col = [C.cyan, C.pink, C.orange, C.mint, C.amber, '#9C93FF'][Math.floor(rg() * 6)];
        o += `<rect x="${f(x)}" y="${f(y + 116 - h)}" width="${f(w)}" height="${f(h)}" rx="10" fill="${col}" opacity="0.55"/><rect x="${f(x + 6)}" y="${f(y + 116 - h - 14)}" width="${f(w - 12)}" height="16" rx="5" fill="${col}" opacity="0.75"/>`;
        x += w + 14 + rg() * 20;
      }
    }
    return `<rect x="-400" y="-400" width="2720" height="1880" fill="#1E1866"/>${o}${E.glow(960, 120, 520, '#FFC46B', 0.3)}<rect x="-400" y="-400" width="2720" height="1880" fill="#0B0A2A" opacity="0.45"/>`;
  }

  // numbers streaming out of the computer (a pure function of time)
  function numbers(T, t0, t1, cx, cy) {
    if (T < t0 || T > t1 + 1.2) return '';
    const rg = E.rng32(77); let o = '';
    const fade = 1 - seg(T, t1, t1 + 1.2);
    for (let i = 0; i < 90; i++) {
      const born = t0 + rg() * (t1 - t0), ang = rg() * Math.PI * 2, sp = 380 + rg() * 520, spin = (rg() - 0.5) * 1.6, d = rg();
      const age = T - born; if (age < 0 || age > 1.6) continue;
      const a = ang + spin * age, dist = sp * age;
      const x = cx + Math.cos(a) * dist, y = cy + Math.sin(a) * dist * 0.7;
      const glyph = ['7', '+', '42', '×', '3', '=', '9', '1', '0', '÷', '15', '8'][i % 12];
      const col = [C.cyan, C.pink, C.amber, C.mint][i % 4];
      o += `<text x="${f(x)}" y="${f(y)}" font-family="Gabarito" font-weight="800" font-size="${f(26 + d * 30)}" fill="${col}" text-anchor="middle" opacity="${(Math.min(1, age * 5) * (1 - age / 1.6) * fade).toFixed(3)}">${glyph}</text>`;
    }
    return o;
  }

  const shots = [];

  // ---------- c1-01 .. c1-03 props: three everyday machines, and the chip inside each ----------
  function billing(T) {
    const rows = [['Paracetamol 500', 'Rs 24'], ['ORS sachet x3', 'Rs 63'], ['Cetirizine 10', 'Rs 18']];
    return `<g><ellipse cx="0" cy="210" rx="200" ry="20" fill="#05041A" opacity="0.35"/>
      <rect x="-26" y="120" width="52" height="80" fill="#463BC4"/><rect x="-110" y="190" width="220" height="24" rx="12" fill="#6E62F5"/>
      <rect x="-200" y="-150" width="400" height="280" rx="30" fill="#6E62F5"/><rect x="-176" y="-126" width="352" height="232" rx="16" fill="#F4F6FF"/>
      <rect x="-176" y="-126" width="352" height="44" rx="16" fill="${C.mint}"/><rect x="-176" y="-100" width="352" height="18" fill="${C.mint}"/>
      ${txt(0, -95, 'CAMPUS PHARMACY', 22, '#0B4A3A', 800)}
      ${rows.map(([a, b], i) => txt(-156, -40 + i * 42, a, 22, '#14113F', 600, 'Lexend', 'start') + txt(156, -40 + i * 42, b, 22, '#14113F', 600, 'Lexend', 'end')).join('')}
      <rect x="-156" y="72" width="312" height="3" fill="#C9C7FF"/>${txt(-156, 100, 'Total', 24, '#14113F', 800, 'Lexend', 'start')}${txt(156, 100, 'Rs 105', 24, '#4F46E5', 800, 'Lexend', 'end')}</g>`;
  }
  function glucometer(T) {
    return `<g><ellipse cx="0" cy="190" rx="120" ry="16" fill="#05041A" opacity="0.35"/>
      <rect x="-22" y="-200" width="44" height="70" rx="6" fill="#FFF8EC"/><rect x="-22" y="-200" width="44" height="18" fill="${C.pink}"/>
      <rect x="-110" y="-150" width="220" height="330" rx="60" fill="${C.pink}"/><rect x="-110" y="-150" width="220" height="150" rx="60" fill="#FFFFFF" opacity="0.12"/>
      <rect x="-80" y="-110" width="160" height="120" rx="18" fill="#1E1A5C"/>
      ${txt(0, -42, '112', 64, C.mint, 800)}${txt(0, -6, 'mg/dL', 22, '#BFE9FF', 600, 'Lexend')}
      <circle cx="-38" cy="90" r="24" fill="#FFFFFF" opacity="0.85"/><circle cx="38" cy="90" r="24" fill="#FFFFFF" opacity="0.85"/></g>`;
  }
  function phone(T) {
    const ic = [C.cyan, C.orange, C.mint, C.amber, C.pink, '#9C93FF', C.mint, C.cyan, C.orange];
    return `<g><ellipse cx="0" cy="200" rx="120" ry="16" fill="#05041A" opacity="0.35"/>
      <rect x="-100" y="-180" width="200" height="370" rx="34" fill="#14113F"/><rect x="-88" y="-164" width="176" height="338" rx="24" fill="#2B2580"/>
      <rect x="-24" y="-158" width="48" height="10" rx="5" fill="#14113F"/>
      ${ic.map((col, i) => `<rect x="${-66 + (i % 3) * 48}" y="${-120 + Math.floor(i / 3) * 56}" width="36" height="36" rx="10" fill="${col}"/>`).join('')}
      <rect x="-66" y="64" width="132" height="70" rx="14" fill="#FFFFFF" opacity="0.9"/>${txt(0, 108, 'Reminder: 8 am', 16, '#14113F', 700, 'Lexend')}</g>`;
  }
  function chip(T, k) {
    const pins = [-30, -10, 10, 30].map((p) => `<rect x="${p - 4}" y="-58" width="8" height="16" rx="3" fill="${C.mint}"/><rect x="${p - 4}" y="42" width="8" height="16" rx="3" fill="${C.mint}"/><rect x="-58" y="${p - 4}" width="16" height="8" rx="3" fill="${C.mint}"/><rect x="42" y="${p - 4}" width="16" height="8" rx="3" fill="${C.mint}"/>`).join('');
    return `<g opacity="${Math.min(1, k).toFixed(3)}">${E.glow(0, 0, 130, C.mint, 0.55 + 0.2 * Math.sin(T * 6))}${pins}
      <rect x="-44" y="-44" width="88" height="88" rx="14" fill="#14113F" stroke="${C.mint}" stroke-width="6"/>
      <rect x="-20" y="-20" width="40" height="40" rx="6" fill="${C.mint}" opacity="0.8"/></g>`;
  }
  // rows of instruction bars flowing across the sky (each lane its own speed)
  function flow(T, op) {
    if (op <= 0) return '';
    let o = '';
    for (let lane = 0; lane < 5; lane++) {
      const y = 150 + lane * 120, sp = 140 + lane * 35, col = STEP_COL[lane % 4];
      for (let j = 0; j < 7; j++) {
        const x = ((T * sp + j * 380 + lane * 170) % 2660) - 350, w = 70 + ((j * 37 + lane * 11) % 90);
        o += `<rect x="${f(x)}" y="${y}" width="${w}" height="18" rx="9" fill="${col}" opacity="${(0.45 * op).toFixed(3)}"/>`;
      }
    }
    return o;
  }

  // ---- c1-01 .. c1-03: machines all around you follow instructions; a computer inside each ----
  shots.push({ id: 'hook', from: 'c1-01', draw(lt, c) {
    const T = c.t, s0 = A('c1-01', 0), dev = [W('c1-02', 0, 'billing'), A('c1-02', 1), A('c1-02', 2)], inside = W('c1-03', 0, 'computer'), same = A('c1-03', 1);
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 560, z: 1.08 }], [s0 + 2, { x: 960, y: 540, z: 1.0 }], [same, { x: 960, y: 540, z: 1.0 }], [c.shot.end + 0.6, { x: 960, y: 390, z: 1.9 }]]), T, 0.6);
    let w = sky(T, 'skyH', 0, 0) + flow(T, env(T, 0.2, dev[0] + 0.6, 0.8, 0.8) * 0.9 + 0.25 * seg(T, dev[0], dev[0] + 1)) + ground(T, 'gH');
    const pos = [[420, 430, billing], [960, 440, glucometer], [1500, 440, phone]], SC = 1.32;
    pos.forEach(([x, y, fn], i) => {
      const k = pop(T, dev[i] - 0.15, 1.0); if (k <= 0) return;
      const bob = Math.sin(T * 1.8 + i * 2) * 6;
      w += put(x, y + bob, k * SC, fn(T));
      // instruction bars feed into each machine
      const ck = pop(T, inside - 0.1 + i * 0.12, 0.9);
      if (ck > 0) w += put(x, y - (i === 1 ? 50 : 0) + bob, ck * 1.15, chip(T, ck));
    });
    // "every computer works the same way": the three chips pulse together
    if (T > same) { const p = (T - same) % 0.9 / 0.9; pos.forEach(([x, y], i) => { w += `<circle cx="${x}" cy="${y - (i === 1 ? 50 : 0)}" r="${f(70 + p * 180)}" fill="none" stroke="${C.mint}" stroke-width="5" opacity="${(0.6 * (1 - p)).toFixed(3)}"/>`; }); }
    return { world: E.layer(w, cam) };
  } });

  // ---- k-01 .. k-03: meet the computer, its speed, its weakness (one continuous shot) ----
  shots.push({ id: 'meet', from: 'c1-04', xfade: 0.6, draw(lt, c) {
    const T = c.t;
    const in0 = A('c1-04', 0) - 0.7, n0 = A('c1-05', 0), n1 = A('c1-05', [0, 'end']), tired0 = A('c1-05', 1), bored = A('c1-05', 2);
    const weak = A('c1-06', 0), guess = A('c1-06', 1);
    const cam = E.drift(E.camPath(T, [[in0, { x: 960, y: 560, z: 0.92 }], [n0, { x: 960, y: 540, z: 1 }], [tired0 - 0.2, { x: 860, y: 540, z: 0.96 }], [weak, { x: 860, y: 540, z: 0.96 }], [guess, { x: 1060, y: 430, z: 1.16 }], [c.shot.end + 1, { x: 1060, y: 420, z: 1.2 }]]), T, 0.7);
    const s = pop(T, in0, 1.2), personIn = r(T, tired0 - 0.6, tired0 + 0.1, 'out'), tiredK = r(T, tired0 + 0.3, tired0 + 1.4);
    const personOut = r(T, weak - 0.3, weak + 0.3, 'in');
    let face = 'open', look = 0;
    if (T > bored - 0.1 && T < weak) face = 'happy';
    if (T > weak) { face = 'worried'; look = Math.sin((T - weak) * 3.2); }
    const counter = Math.round(1000000 * E.ease.out(seg(T, n0 + 0.3, n1)));
    let w = sky(T, 'skyA', 0, 0.35 * r(T, weak, weak + 0.8)) + ground(T, 'gA');
    // a calm ring of light behind the computer
    w += `<circle cx="1100" cy="410" r="${f(330 + 20 * Math.sin(T * 2))}" fill="none" stroke="#8B87F5" stroke-width="3" opacity="${(0.35 * s).toFixed(3)}"/>`;
    w += numbers(T, n0 + 0.15, Math.min(n1 + 2.6, weak - 0.2), 1100, 400);
    w += put(1100, 432, 1.13 * s, computer(T, { face, look, blink: E.blink(T, 4), glow: T > n0 && T < weak ? 0.5 + 0.5 * Math.sin(T * 14) : 0 }), Math.sin(T * 2.2) * 1.5);
    if (personIn > 0 && personOut < 1) {
      const px = E.lerp(-200, 520, personIn) - personOut * 700;
      w += put(px, 492, 1.25, person(T, tiredK));
      const zz = seg(T, tired0 + 0.9, tired0 + 1.3) * (1 - personOut);
      for (let i = 0; i < 3; i++) { const k = ((T - tired0) * 0.8 + i / 3) % 1; w += txt(px + 90 + k * 70 + i * 16, 340 - k * 140, 'z', 38 + i * 8, '#C9C7FF', 800, 'Gabarito', 'middle', zz * (1 - k)); }
    }
    // the million counter
    const cOp = env(T, n0 + 0.2, weak - 0.1, 0.25, 0.4);
    if (cOp > 0) w += txt(1100, 120, `${counter.toLocaleString('en-US')}`, 92, C.amber, 800, 'Gabarito', 'middle', cOp) + txt(1100, 170, `sums`, 34, '#E0E4FF', 600, 'Lexend', 'middle', cOp);
    // "It cannot guess": one big amber question mark
    const q = pop(T, guess - 0.15, 1.1);
    if (q > 0) w += put(1100 + Math.sin(T * 2.5) * 6, 120, q, `${E.glow(0, -40, 120, C.amber, 0.45)}<text x="0" y="40" font-family="Gabarito" font-weight="800" font-size="210" fill="${C.amber}" text-anchor="middle">?</text>`);
    return { world: E.layer(w, cam) };
  } });

  // ---- k-04: "make a label" freezes it; the questions it can't answer ----
  shots.push({ id: 'freeze', from: 'c1-07', xfade: 0.4, draw(lt, c) {
    const T = c.t, s0 = A('c1-07', 0), hit = W('c1-07', 0, 'freezes') - 0.05, q = [A('c1-07', 1), A('c1-07', 2), A('c1-07', 3)], idea = A('c1-07', 4);
    const cam = E.drift(E.camPath(T, [[s0 - 0.4, { x: 960, y: 560, z: 1.0 }], [hit, { x: 990, y: 530, z: 1.03 }], [idea, { x: 990, y: 520, z: 1.05 }], [c.shot.end + 0.5, { x: 990, y: 520, z: 1.07 }]]), T, T > hit && T < idea ? 0.05 : 0.7);
    const frozen = T >= hit && T < idea + 0.2;
    const shake = frozen ? 0 : 0;
    let w = sky(T, 'skyB', 0.1, 0) + ground(T, 'gB');
    if (frozen) w += `<rect x="-400" y="-400" width="2720" height="1880" fill="#8FD3FF" opacity="${(0.12 * r(T, hit, hit + 0.3)).toFixed(3)}"/>`;
    const face = frozen ? 'frozen' : T >= idea ? 'worried' : 'open';
    const shrug = T >= idea ? Math.sin((T - idea) * 5) * 5 * Math.exp(-(T - idea) * 1.2) : 0;
    w += put(1060 + shake, 425, 1.15, computer(T, { face, look: T >= idea ? Math.sin((T - idea) * 3) : 0, frost: frozen ? r(T, hit, hit + 0.5) : 0, blink: E.blink(T, 6) }), shrug);
    // the order flies in from the left and hits the screen
    const fly = r(T, s0 + 0.1, hit, 'io');
    if (T < hit + 0.35) {
      const bx = E.lerp(-360, 600, fly), squash = 1 - 0.25 * env(T, hit - 0.08, hit + 0.3, 0.08, 0.25);
      w += put(bx, 250, squash * (1 - seg(T, hit + 0.15, hit + 0.35)), bubble(0, 0, 1, 'Make a label.', '#FFFFFF', '#14113F', 60, [70, 84]));
    }
    // three question bubbles in amber, each on its word
    const qs = ['Which drug?', 'How much?', 'How often?'], pos = [[470, 520], [1060, 115], [1610, 520]];
    qs.forEach((s, i) => { const k = pop(T, q[i] - 0.12, 0.9); if (k > 0) w += bubble(pos[i][0], pos[i][1] + Math.sin(T * 2 + i) * 6, k, s, C.amber, '#2A1A00', 58, [i === 0 ? 90 : i === 2 ? -90 : 0, 70]); });
    return { world: E.layer(w, cam) };
  } });

  // ---- k-05 .. k-06: clear steps in order, then it prints a perfect label every time ----
  shots.push({ id: 'steps', from: 'c1-08', xfade: 0.4, draw(lt, c) {
    const T = c.t, s0 = A('c1-08', 0), st = [1, 2, 3, 4].map((i) => A('c1-08', i)), pr = A('c1-09', 0), every = A('c1-09', 1);
    const cam = E.drift(E.camPath(T, [[s0 - 0.4, { x: 960, y: 540, z: 1 }], [st[3] + 0.6, { x: 960, y: 560, z: 1 }], [pr + 0.6, { x: 990, y: 560, z: 1.0 }], [c.shot.end + 0.5, { x: 990, y: 560, z: 1.0 }]]), T, 0.7);
    let w = sky(T, 'skyC', 0, 0) + ground(T, 'gC');
    for (let i = 0; i < 4; i++) {
      const k = pop(T, st[i] - 0.18, 0.9); if (k <= 0) continue;
      const y = 230 + i * 130 - (1 - Math.min(1, k)) * 60;
      w += put(200, y, 1, stepBlock(i), 0);
      // a pulse runs from the block to the computer as it is read
      const p = seg(T, st[i] - 0.05, st[i] + 0.55);
      if (p > 0 && p < 1) w += `<circle cx="${f(E.lerp(780, 1190, E.ease.io(p)))}" cy="${f(E.lerp(y + 48, 380, E.ease.io(p)))}" r="16" fill="${STEP_COL[i]}"/>${E.glow(E.lerp(780, 1190, E.ease.io(p)), E.lerp(y + 48, 380, E.ease.io(p)), 40, STEP_COL[i], 0.8)}`;
    }
    const got = st.reduce((n, t) => n + (T > t + 0.5 ? 1 : 0), 0);
    const face = T > pr - 0.2 ? 'happy' : got ? 'open' : 'open';
    const bounce = st.reduce((b, t) => b + Math.exp(-Math.max(0, T - t - 0.5) * 8) * (T > t + 0.5 ? 1 : 0) * 0.04, 0);
    // the label slides out from behind the screen; then three more pile up on it
    const pk = r(T, pr - 0.1, pr + 0.8, 'out');
    [2, 1, 0].forEach((i) => {
      const k = r(T, every + i * 0.22, every + i * 0.22 + 0.45, 'out'); if (k <= 0) return;
      w += put(E.lerp(1300, 1660 - (i + 1) * 14, k), 420 + (i + 1) * 46 * k, 0.85, label(T, 1), (i + 1) * 5 * k - 4);
    });
    if (pk > 0) w += put(E.lerp(1300, 1660, pk), 400, 0.85, label(T, pk), -4 * pk);
    w += put(1300, 500, 1.0 * (1 + bounce), computer(T, { face, glow: got ? 0.4 + 0.15 * got : 0, blink: E.blink(T, 8) }));
    if (T > every + 0.4) w += `<g opacity="${seg(T, every + 0.4, every + 0.8).toFixed(3)}">${[[1130, 200], [1560, 230], [1840, 330]].map(([x, y], i) => put(x, y, 0.6 + 0.2 * Math.sin(T * 5 + i), `<path d="M0,-30 L8,-8 L30,0 L8,8 L0,30 L-8,8 L-30,0 L-8,-8Z" fill="${C.amber}"/>`)).join('')}</g>`;
    return { world: E.layer(w, cam) };
  } });

  // ---- c1-10 .. c1-12: exactly means exactly; a smudged dose is printed without a question ----
  function pharmacist(T, cross) {
    return `<g>${person(T, 0, '#8D5634', '#FFFFFF')}
      <path d="M-30,80 Q-40,150 -10,170 M30,80 Q40,150 10,170" fill="none" stroke="#4F46E5" stroke-width="7" stroke-linecap="round"/><circle cx="0" cy="172" r="12" fill="#4F46E5"/>
      ${cross ? `<path d="M-44,-56 L-16,-44 M44,-56 L16,-44" stroke="#1B1433" stroke-width="8" stroke-linecap="round"/>` : ''}</g>`;
  }
  shots.push({ id: 'smudge', from: 'c1-10', xfade: 0.45, draw(lt, c) {
    const T = c.t, catchT = A('c1-10', 0), exact = A('c1-10', 1), more = A('c1-10', 2), less = A('c1-10', 3);
    const sm = A('c1-11', 0), drop = W('c1-11', 0, 'ten') - 0.25, stop = A('c1-11', 1), ask = A('c1-11', 2), prt = A('c1-11', 3);
    const ph = A('c1-12', 0), never = A('c1-12', 1), fix = A('c1-12', 2);
    const cam = E.drift(E.camPath(T, [[catchT - 0.4, { x: 960, y: 540, z: 1.0 }], [sm, { x: 920, y: 540, z: 1.04 }], [prt, { x: 960, y: 540, z: 1.0 }], [ph, { x: 1060, y: 520, z: 1.02 }], [fix, { x: 960, y: 540, z: 1.0 }], [c.shot.end + 0.5, { x: 960, y: 540, z: 1.0 }]]), T, 0.6);
    let w = sky(T, 'skyS', 0.05, 0) + ground(T, 'gS');
    const bad = T > drop + 0.35 && T < fix + 0.3, ok = T > fix + 0.3;
    const DOSE = bad ? `Write the dose: <tspan fill="#C81E4A" font-weight="800">10</tspan> tablets` : 'Write the dose: 1 tablet';
    for (let i = 0; i < 4; i++) {
      const k = pop(T, catchT - 0.3 + i * 0.08, 0.9); if (k <= 0) continue;
      const y = 230 + i * 130;
      w += put(110, y, 1, stepBlock(i, i === 1 ? 600 : 560, i === 1 ? DOSE : null, i === 1 ? 32 : 38));
      // "exactly what you write": a pulse from each block into the computer
      const p = seg(T, exact + i * 0.18, exact + 0.6 + i * 0.18);
      if (p > 0 && p < 1) { const x = E.lerp(i === 1 ? 720 : 680, 1010, E.ease.io(p)), yy = E.lerp(y + 48, 420, E.ease.io(p)); w += `<circle cx="${f(x)}" cy="${f(yy)}" r="14" fill="${STEP_COL[i]}"/>`; }
      if (ok) { const ck = pop(T, fix + 0.35 + i * 0.12, 0.8); if (ck > 0) w += put(762, y + 48, ck, `<circle r="30" fill="${C.mint}"/><path d="M-13,0 L-3,11 L15,-11" fill="none" stroke="#0B4A3A" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>`); }
    }
    // the ink drop and its splat on step 2
    const fall = seg(T, drop - 0.45, drop);
    if (fall > 0 && fall < 1) w += `<path d="M0,-34 Q24,0 0,20 Q-24,0 0,-34Z" transform="translate(560 ${f(E.lerp(-80, 360, E.ease.in(fall)))})" fill="#2A1F7A"/>`;
    if (bad) { const sp = pop(T, drop, 0.6); w += put(560, 374, sp, `<ellipse rx="44" ry="20" fill="#2A1F7A" opacity="0.55"/><circle cx="-40" cy="-14" r="8" fill="#2A1F7A" opacity="0.55"/><circle cx="46" cy="10" r="6" fill="#2A1F7A" opacity="0.55"/>`); }
    // "Nothing more. Nothing less."
    [[more, 'Nothing more.'], [less, 'Nothing less.']].forEach(([t0, s], i) => { const op = env(T, t0 - 0.1, sm - 0.1, 0.2, 0.3); if (op > 0) w += txt(1240 + i * 360, 150, s, 52, i ? C.amber : '#FFFFFF', 800, 'Gabarito', 'middle', op); });
    // the computer: happy and unbothered the whole time
    const nod = T > stop ? Math.sin((T - stop) * 6) * 2 : 0;
    w += put(1010, 500, 0.95, computer(T, { face: T > exact - 0.1 ? 'happy' : 'open', blink: E.blink(T, 7), glow: T > prt - 0.2 && T < prt + 1 ? 0.6 : 0 }), nod);
    // "It does not ask": a question mark that gets crossed out
    const qa = pop(T, ask - 0.15, 0.8), qOff = 1 - seg(T, prt, prt + 0.4);
    if (qa > 0 && qOff > 0) w += `<g opacity="${qOff.toFixed(3)}">${put(1010, 150, qa, `<text x="0" y="50" font-family="Gabarito" font-weight="800" font-size="150" fill="${C.amber}" text-anchor="middle">?</text><path d="M-70,-50 L70,80" stroke="#FF5C6C" stroke-width="16" stroke-linecap="round"/>`)}</g>`;
    // the printed label slides out, with the wrong dose
    const pk = r(T, prt - 0.05, prt + 0.8, 'out');
    if (pk > 0) {
      const shake = T > ph && T < fix ? Math.sin((T - ph) * 30) * 6 * Math.exp(-(T - ph) * 2.5) : 0;
      const dose = ok ? 'Take 1 tablet' : `Take <tspan fill="#C81E4A" font-weight="800">10</tspan> tablets`;
      const lx = E.lerp(1010, 1440, pk) + shake;
      w += put(lx, 330, 1.15, label(T, pk, dose), -2 * pk);
      if (T > ph - 0.2 && !ok) w += `<rect x="${f(lx - 156 * 1.15)}" y="${f(330 + 96 * 1.15)}" width="${f(196 * 1.15)}" height="${f(40 * 1.15)}" rx="10" fill="none" stroke="#FF5C6C" stroke-width="6" opacity="${seg(T, ph - 0.2, ph + 0.2).toFixed(3)}"/>`;
    }
    // "A pharmacist would catch that": she walks in, spots it, and frowns
    const pin = r(T, ph - 0.5, ph + 0.2, 'out'), pout = r(T, fix + 0.6, fix + 1.3, 'in');
    if (pin > 0 && pout < 1) {
      const px = E.lerp(2150, 1740, pin) + pout * 500;
      w += put(px, 620, 1.05, pharmacist(T, !ok));
      const ex = pop(T, ph + 0.15, 0.8);
      if (ex > 0 && !ok) w += put(px + 30, 380, ex, `<circle r="46" fill="#FF5C6C"/>${txt(0, 22, '!', 66, '#FFFFFF', 800)}`);
    }
    // "A computer never will": a little note bobs above the oblivious computer
    const nv = env(T, never - 0.1, fix, 0.2, 0.3);
    if (nv > 0) w += `<g opacity="${nv.toFixed(3)}">${put(1180, 210 + Math.sin(T * 4) * 10, 1, `<path d="M0,0 L0,-60 L36,-70 L36,-14" fill="none" stroke="${C.lilac}" stroke-width="8" stroke-linecap="round"/><ellipse cx="-10" cy="2" rx="16" ry="12" fill="${C.lilac}"/><ellipse cx="26" cy="-12" rx="16" ry="12" fill="${C.lilac}"/>`)}</g>`;
    return { world: E.layer(w, cam) };
  } });

  // ---- c1-13: the name: a program ----
  shots.push({ id: 'name', from: 'c1-13', xfade: 0.45, draw(lt, c) {
    const T = c.t, s0 = A('c1-13', 0), nm = A('c1-13', 1), def = A('c1-13', 2);
    const cam = E.drift(E.camPath(T, [[s0 - 0.4, { x: 960, y: 540, z: 1.06 }], [c.shot.end + 0.5, { x: 960, y: 540, z: 1 }]]), T, 0.6);
    let w = sky(T, 'skyD', 0.15, 0);
    // the stack, smaller, with a bracket
    for (let i = 0; i < 4; i++) w += put(170, 250 + i * 104, 0.8, stepBlock(i));
    const br = r(T, s0 + 0.2, s0 + 0.9, 'out');
    w += `<path d="M650,${f(250 - 6)} q30,0 30,30 L680,${f(250 + 400 * br - 30)} q0,30 -30,30" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="${br.toFixed(3)}"/>`;
    // PROGRAM, letter by letter
    const word = 'PROGRAM';
    word.split('').forEach((ch, i) => {
      const k = pop(T, nm - 0.1 + i * 0.05, 0.8); if (k <= 0) return;
      w += put(800 + i * 128, 470, k, `${txt(0, 0, `${ch}`, 190, STEP_COL[i % 4], 800)}`);
    });
    if (T > nm) w += E.glow(1230, 400, 380, C.pink, 0.18 * seg(T, nm, nm + 0.6));
    const nw = pop(T, nm - 0.3, 0.9);
    if (nw > 0) w += put(1184, 262, nw, `<rect x="-120" y="-34" width="240" height="64" rx="32" fill="${C.mint}"/>${txt(0, 10, 'New word', 32, '#0B4A3A', 800)}`);
    // the definition, keywords lighting up as they are said
    const parts = [['A list of ', '#E0E4FF'], ['clear instructions', C.cyan, W('c1-13', 2, 'clear')], [', written ', '#E0E4FF'], ['in order', C.orange, W('c1-13', 2, 'order') - 0.2], [',', '#E0E4FF']];
    const parts2 = [['that a computer follows ', '#E0E4FF'], ['exactly', C.pink, W('c1-13', 2, 'exactly')], ['.', '#E0E4FF']];
    const dOp = r(T, def - 0.2, def + 0.3);
    const line = (ps, y) => `<text x="1250" y="${y}" font-family="Lexend" font-weight="600" font-size="46" text-anchor="middle" opacity="${dOp.toFixed(3)}">${ps.map(([s, col, at]) => `<tspan fill="${at && T >= at ? col : at ? '#E0E4FF' : col}" ${at && T >= at ? 'font-weight="800"' : ''}>${E.esc(s)}</tspan>`).join('')}</text>`;
    w += line(parts, 640) + line(parts2, 710);
    return { world: E.layer(w, cam) };
  } });

  // ---- k-08: sound familiar? the prescription ----
  shots.push({ id: 'rx', from: 'c1-14', xfade: 0.45, draw(lt, c) {
    const T = c.t, s0 = A('c1-14', 0), seen = A('c1-14', 1), pres = A('c1-14', 2);
    const cam = E.drift(E.camPath(T, [[s0 - 0.4, { x: 960, y: 500, z: 1.0 }], [A('c1-15', 0) - 0.3, { x: 960, y: 560, z: 1.04 }], [A('c1-15', 0) + 0.4, { x: 1140, y: 560, z: 1.0 }], [c.shot.end + 0.5, { x: 1140, y: 560, z: 1.0 }]]), T, 0.6);
    let w = shelves(T);
    const up = r(T, seen - 0.2, seen + 0.8, 'out');
    const lit = [0, 1, 2].map((i) => seg(T, seen + 0.9 + i * 0.35, seen + 1.2 + i * 0.35));
    w += put(960, E.lerp(1500, 520, up), 1, rx(T, lit), E.lerp(-8, -2, up));
    const lab = pop(T, pres - 0.1, 0.9);
    if (lab > 0) w += put(960, 876, lab, `<rect x="-260" y="-56" width="520" height="96" rx="48" fill="${C.amber}"/>${txt(0, 12, `A prescription`, 54, '#2A1A00', 800)}`);
    // c1-15 "Clear steps. In order. Followed exactly."
    [['Clear steps', C.cyan], ['In order', C.orange], ['Followed exactly', C.pink]].forEach(([s, col], i) => {
      const k = pop(T, A('c1-15', i) - 0.12, 0.85); if (k <= 0) return;
      const wd = s.length * 24 + 110;
      w += put(1320 + wd / 2, 420 + i * 120, k, `<rect x="${-wd / 2}" y="-44" width="${wd}" height="88" rx="44" fill="${col}"/><circle cx="${-wd / 2 + 44}" cy="0" r="26" fill="#14113F"/><path d="M${-wd / 2 + 32},0 L${-wd / 2 + 41},10 L${-wd / 2 + 57},-10" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>${txt(-wd / 2 + 84, 14, s, 40, '#14113F', 800, 'Lexend', 'start')}`);
    });
    return { world: E.layer(w, cam) };
  } });

  // ---- k-09: written for a patient | written for a computer ----
  shots.push({ id: 'equal', from: 'c1-16', xfade: 0.45, draw(lt, c) {
    const T = c.t, a = A('c1-16', 0), b = A('c1-16', 1);
    const cam = E.drift({ x: 960, y: 540, z: 1 }, T, 0.6);
    let w = sky(T, 'skyE', 0.05, 0);
    const L = r(T, a - 0.3, a + 0.4, 'out'), R = r(T, b - 0.3, b + 0.4, 'out');
    w += `<rect x="958" y="160" width="4" height="760" rx="2" fill="#C9C7FF" opacity="0.3"/>`;
    // left: prescription -> patient
    w += `<g opacity="${L.toFixed(3)}">${put(320, 470, 0.7, rx(T))}${put(730, 520, 1.0, person(T, 0, '#A8704E', C.cyan))}
      <path d="M520,470 L600,470" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/><path d="M590,450 L612,470 L590,490" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      ${txt(480, 830, `written for a <tspan fill="${C.cyan}" font-weight="800">patient</tspan>`, 48, '#FFFFFF', 700, 'Lexend')}</g>`;
    // right: program -> computer
    w += `<g opacity="${R.toFixed(3)}">${[0, 1, 2, 3].map((i) => put(1020, 290 + i * 80, 0.62, stepBlock(i))).join('')}${put(1650, 470, 0.72, computer(T, { face: 'happy' }))}
      <path d="M1395,470 L1435,470" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/><path d="M1430,450 L1452,470 L1430,490" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      ${txt(1440, 830, `written for a <tspan fill="${C.pink}" font-weight="800">computer</tspan>`, 48, '#FFFFFF', 700, 'Lexend')}</g>`;
    return { world: E.layer(w, cam) };
  } });

  // ---- c1-17: but it cannot read English. So how do we talk to it? ----
  shots.push({ id: 'close', from: 'c1-17', xfade: 0.45, draw(lt, c) {
    const T = c.t, s0 = A('c1-17', 0), eng = W('c1-17', 1, 'English'), cant = W('c1-17', 1, 'cannot'), how = A('c1-17', 2);
    const cam = E.drift(E.camPath(T, [[s0 - 0.4, { x: 960, y: 560, z: 1.0 }], [how - 0.2, { x: 960, y: 520, z: 1.04 }], [c.shot.end + 0.5, { x: 960, y: 500, z: 1.1 }]]), T, 0.6);
    let w = sky(T, 'skyZ', 0.12, 0) + ground(T, 'gZ');
    const GL = '#%&@*?!<>{}=~';
    for (let i = 0; i < 4; i++) {
      const k = pop(T, s0 + 0.4 + i * 0.1, 0.9); if (k <= 0) continue;
      const y = 250 + i * 120;
      // after "cannot", the English words turn to noise as they reach the computer
      const sc = seg(T, cant + i * 0.15, cant + 0.5 + i * 0.15), n = Math.floor(T * 14);
      const text = sc > 0 ? STEPS[i].split('').map((ch, j) => ch === ' ' || ((j * 7 + i) % 10) / 10 > sc ? ch : GL[(j + n + i * 3) % GL.length]).join('') : STEPS[i];
      w += put(120, y, 1, stepBlock(i, 560, E.esc(text)));
    }
    // "in English": a small tag on the stack
    const tg = pop(T, eng - 0.15, 0.85);
    if (tg > 0) w += put(300, 190, tg, `<rect x="-110" y="-32" width="220" height="64" rx="32" fill="#FFFFFF"/>${txt(0, 11, 'English', 34, '#14113F', 800)}`);
    const face = T > cant ? 'worried' : 'open';
    w += put(1300, 500, 1.0, computer(T, { face, look: T > cant ? Math.sin((T - cant) * 3) : -0.6, blink: E.blink(T, 5) }));
    const qq = pop(T, cant + 0.3, 1.0);
    if (qq > 0 && T < how + 0.3) w += put(1300 + Math.sin(T * 2.5) * 6, 160, qq * (1 - seg(T, how - 0.1, how + 0.3)), `<text x="0" y="40" font-family="Gabarito" font-weight="800" font-size="170" fill="${C.amber}" text-anchor="middle">?</text>`);
    // "So how do we talk to it?"
    const hq = pop(T, how - 0.1, 1.0);
    if (hq > 0) w += put(960, 150, hq, `<rect x="-470" y="-64" width="940" height="112" rx="56" fill="${C.amber}"/>${txt(0, 18, 'How do we talk to it?', 60, '#2A1A00', 800)}`);
    const out = seg(T, c.shot.end - 1.0, c.shot.end);
    if (out > 0) w += `<rect x="-400" y="-400" width="2720" height="1880" fill="#07061C" opacity="${out.toFixed(3)}"/>`;
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-1/c1'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      [W('c1-02', 0, 'billing'), A('c1-02', 1), A('c1-02', 2)].forEach((t) => o.push({ t: t - 0.15, name: 'pop', gain: 0.6 }));
      [0, 1, 2].forEach((i) => o.push({ t: W('c1-03', 0, 'computer') - 0.1 + i * 0.12, name: 'tick', gain: 0.55 }));
      o.push({ t: A('c1-03', 1) + 0.6, name: 'whoosh', gain: 0.5, dur: 0.8 });
      o.push({ t: W('c1-11', 0, 'ten') - 0.25, name: 'tap', gain: 0.8 });
      o.push({ t: A('c1-11', 3) - 0.05, name: 'paper', gain: 0.6, dur: 0.6 });
      o.push({ t: A('c1-12', 0) + 0.15, name: 'pop', gain: 0.6 });
      [0, 1, 2, 3].forEach((i) => o.push({ t: A('c1-12', 2) + 0.35 + i * 0.12, name: 'tick', gain: 0.5 }));
      [0, 1, 2].forEach((i) => o.push({ t: A('c1-15', i) - 0.12, name: 'pop', gain: 0.5 }));
      o.push({ t: A('c1-17', 2) - 0.1, name: 'pop', gain: 0.6 });
      o.push({ t: A('c1-04', 0) - 0.7, name: 'pop', gain: 0.8 });
      [1, 2].forEach((i) => o.push({ t: A('c1-06', 1) - 0.15, name: 'pop', gain: 0.6 }));
      o.push({ t: A('c1-07', 0) + 0.1, name: 'whoosh', gain: 0.6, dur: 0.6 });
      o.push({ t: W('c1-07', 0, 'freezes') - 0.05, name: 'tap', gain: 0.9 });
      [1, 2, 3].forEach((i) => o.push({ t: A('c1-07', i) - 0.12, name: 'pop', gain: 0.55 }));
      [1, 2, 3, 4].forEach((i) => o.push({ t: A('c1-08', i) - 0.18, name: 'pop', gain: 0.5 }));
      [1, 2, 3, 4].forEach((i) => o.push({ t: A('c1-08', i) + 0.5, name: 'tick', gain: 0.6 }));
      o.push({ t: A('c1-09', 0) - 0.1, name: 'paper', gain: 0.6, dur: 0.6 });
      [0, 1, 2].forEach((i) => o.push({ t: A('c1-09', 1) + i * 0.22, name: 'paper', gain: 0.4, dur: 0.35 }));
      o.push({ t: A('c1-13', 1) - 0.1, name: 'title', gain: 0.7 });
      o.push({ t: A('c1-14', 1) - 0.2, name: 'whoosh', gain: 0.5, dur: 0.6 });
      o.push({ t: A('c1-14', 2) - 0.1, name: 'pop', gain: 0.6 });
      return o;
    },
  };
})();
