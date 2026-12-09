// Style sample k1 "What is a program?": narrator-led, Kurzgesagt-like. One cute computer, a new picture on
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
  function stepBlock(i, w = 560) {
    const col = STEP_COL[i];
    return `<g><rect x="4" y="8" width="${w}" height="96" rx="26" fill="#05041A" opacity="0.35"/>
      <rect x="0" y="0" width="${w}" height="96" rx="26" fill="${col}"/>
      <rect x="0" y="0" width="${w}" height="48" rx="26" fill="#FFFFFF" opacity="0.14"/>
      <circle cx="52" cy="48" r="30" fill="#14113F"/>${txt(52, 61, String(i + 1), 36, '#FFFFFF', 800)}
      ${txt(104, 62, E.esc(STEPS[i]), 38, '#14113F', 700, 'Lexend', 'start')}</g>`;
  }

  // the printed label
  function label(T, k = 1) {
    return `<g><rect x="-170" y="0" width="340" height="${f(200 * k)}" rx="14" fill="#FFFFFF"/>
      <g opacity="${seg(k, 0.5, 1).toFixed(3)}">
      <rect x="-170" y="0" width="340" height="40" rx="14" fill="${C.mint}"/><rect x="-170" y="24" width="340" height="16" fill="${C.mint}"/>
      ${txt(0, 29, 'CAMPUS PHARMACY', 22, '#0B4A3A', 800)}
      ${txt(-146, 84, 'Paracetamol 500 mg', 26, '#14113F', 700, 'Lexend', 'start')}${txt(-146, 124, 'Take 1 tablet', 24, '#14113F', 500, 'Lexend', 'start')}${txt(-146, 162, '3 times a day, after food', 24, '#14113F', 500, 'Lexend', 'start')}</g></g>`;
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

  // ---- k-01 .. k-03: meet the computer, its speed, its weakness (one continuous shot) ----
  shots.push({ id: 'meet', from: 'k-01', draw(lt, c) {
    const T = c.t;
    const in0 = A('k-01', 0) - 0.7, n0 = A('k-02', 0), n1 = A('k-02', [0, 'end']), tired0 = A('k-02', 1), bored = A('k-02', 2);
    const weak = A('k-03', 0), guess = A('k-03', 1);
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 560, z: 0.92 }], [n0, { x: 960, y: 540, z: 1 }], [tired0 - 0.2, { x: 860, y: 540, z: 0.96 }], [weak, { x: 860, y: 540, z: 0.96 }], [guess, { x: 1060, y: 430, z: 1.16 }], [c.shot.end + 1, { x: 1060, y: 420, z: 1.2 }]]), T, 0.7);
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
  shots.push({ id: 'freeze', from: 'k-04', xfade: 0.4, draw(lt, c) {
    const T = c.t, s0 = A('k-04', 0), hit = W('k-04', 0, 'freezes') - 0.05, q = [A('k-04', 1), A('k-04', 2), A('k-04', 3)], idea = A('k-04', 4);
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
  shots.push({ id: 'steps', from: 'k-05', xfade: 0.4, draw(lt, c) {
    const T = c.t, s0 = A('k-05', 0), st = [1, 2, 3, 4].map((i) => A('k-05', i)), pr = A('k-06', 0), every = A('k-06', 1);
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

  // ---- k-07: the name: a program ----
  shots.push({ id: 'name', from: 'k-07', xfade: 0.45, draw(lt, c) {
    const T = c.t, s0 = A('k-07', 0), nm = A('k-07', 1), def = A('k-07', 2);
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
    // the definition, keywords lighting up as they are said
    const parts = [['A list of ', '#E0E4FF'], ['clear instructions', C.cyan, W('k-07', 2, 'clear')], [', written ', '#E0E4FF'], ['in order', C.orange, W('k-07', 2, 'order') - 0.2], [',', '#E0E4FF']];
    const parts2 = [['that a computer follows ', '#E0E4FF'], ['exactly', C.pink, W('k-07', 2, 'exactly')], ['.', '#E0E4FF']];
    const dOp = r(T, def - 0.2, def + 0.3);
    const line = (ps, y) => `<text x="1250" y="${y}" font-family="Lexend" font-weight="600" font-size="46" text-anchor="middle" opacity="${dOp.toFixed(3)}">${ps.map(([s, col, at]) => `<tspan fill="${at && T >= at ? col : at ? '#E0E4FF' : col}" ${at && T >= at ? 'font-weight="800"' : ''}>${E.esc(s)}</tspan>`).join('')}</text>`;
    w += line(parts, 640) + line(parts2, 710);
    return { world: E.layer(w, cam) };
  } });

  // ---- k-08: sound familiar? the prescription ----
  shots.push({ id: 'rx', from: 'k-08', xfade: 0.45, draw(lt, c) {
    const T = c.t, s0 = A('k-08', 0), seen = A('k-08', 1), pres = A('k-08', 2);
    const cam = E.drift(E.camPath(T, [[s0 - 0.4, { x: 960, y: 500, z: 1.0 }], [c.shot.end + 0.5, { x: 960, y: 560, z: 1.08 }]]), T, 0.6);
    let w = shelves(T);
    const up = r(T, seen - 0.2, seen + 0.8, 'out');
    const lit = [0, 1, 2].map((i) => seg(T, seen + 0.9 + i * 0.35, seen + 1.2 + i * 0.35));
    w += put(960, E.lerp(1500, 560, up), 1, rx(T, lit), E.lerp(-8, -2, up));
    const lab = pop(T, pres - 0.1, 0.9);
    if (lab > 0) w += put(960, 930, lab, `<rect x="-260" y="-56" width="520" height="96" rx="48" fill="${C.amber}"/>${txt(0, 12, `A prescription`, 54, '#2A1A00', 800)}`);
    return { world: E.layer(w, cam) };
  } });

  // ---- k-09: written for a patient | written for a computer ----
  shots.push({ id: 'equal', from: 'k-09', xfade: 0.45, draw(lt, c) {
    const T = c.t, a = A('k-09', 0), b = A('k-09', 1);
    const cam = E.drift({ x: 960, y: 540, z: 1 }, T, 0.6);
    let w = sky(T, 'skyE', 0.05, 0);
    const L = r(T, a - 0.3, a + 0.4, 'out'), R = r(T, b - 0.3, b + 0.4, 'out');
    w += `<rect x="958" y="160" width="4" height="760" rx="2" fill="#C9C7FF" opacity="0.3"/>`;
    // left: prescription -> patient
    w += `<g opacity="${L.toFixed(3)}">${put(320, 470, 0.7, rx(T))}${put(730, 520, 1.0, person(T, 0, '#A8704E', C.cyan))}
      <path d="M520,470 L600,470" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/><path d="M590,450 L612,470 L590,490" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      ${txt(480, 900, `written for a <tspan fill="${C.cyan}" font-weight="800">patient</tspan>`, 48, '#FFFFFF', 700, 'Lexend')}</g>`;
    // right: program -> computer
    w += `<g opacity="${R.toFixed(3)}">${[0, 1, 2, 3].map((i) => put(1020, 290 + i * 80, 0.62, stepBlock(i))).join('')}${put(1650, 470, 0.72, computer(T, { face: 'happy' }))}
      <path d="M1395,470 L1435,470" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/><path d="M1430,450 L1452,470 L1430,490" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      ${txt(1440, 900, `written for a <tspan fill="${C.pink}" font-weight="800">computer</tspan>`, 48, '#FFFFFF', 700, 'Lexend')}</g>`;
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['sample/k1'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      o.push({ t: A('k-01', 0) - 0.7, name: 'pop', gain: 0.8 });
      [1, 2].forEach((i) => o.push({ t: A('k-03', 1) - 0.15, name: 'pop', gain: 0.6 }));
      o.push({ t: A('k-04', 0) + 0.1, name: 'whoosh', gain: 0.6, dur: 0.6 });
      o.push({ t: W('k-04', 0, 'freezes') - 0.05, name: 'tap', gain: 0.9 });
      [1, 2, 3].forEach((i) => o.push({ t: A('k-04', i) - 0.12, name: 'pop', gain: 0.55 }));
      [1, 2, 3, 4].forEach((i) => o.push({ t: A('k-05', i) - 0.18, name: 'pop', gain: 0.5 }));
      [1, 2, 3, 4].forEach((i) => o.push({ t: A('k-05', i) + 0.5, name: 'tick', gain: 0.6 }));
      o.push({ t: A('k-06', 0) - 0.1, name: 'paper', gain: 0.6, dur: 0.6 });
      [0, 1, 2].forEach((i) => o.push({ t: A('k-06', 1) + i * 0.22, name: 'paper', gain: 0.4, dur: 0.35 }));
      o.push({ t: A('k-07', 1) - 0.1, name: 'title', gain: 0.7 });
      o.push({ t: A('k-08', 1) - 0.2, name: 'whoosh', gain: 0.5, dur: 0.6 });
      o.push({ t: A('k-08', 2) - 0.1, name: 'pop', gain: 0.6 });
      return o;
    },
  };
})();
