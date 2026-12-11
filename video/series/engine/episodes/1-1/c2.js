// Episode 2 "What is a programming language?": narrator-led, same look as Episode 1 (the art kit below is copied from c1.js).
// English bounces off the computer; inside it is only switches, 0 and 1; a bridge between people and the machine is a
// programming language; what we write in one is code; many bridges; why Python? Every time comes from the timeline (E.at).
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

  // ---------- switch (toggle) ----------
  function toggle(on, w = 52, glowK = 1) {
    const h = w / 2, kx = on ? w / 2 - h / 2 : -w / 2 + h / 2;
    return `<rect x="${f(-w / 2)}" y="${f(-h / 2)}" width="${f(w)}" height="${f(h)}" rx="${f(h / 2)}" fill="${on ? C.cyan : '#2A2275'}"/>` +
      (on && glowK ? `<rect x="${f(-w / 2)}" y="${f(-h / 2)}" width="${f(w)}" height="${f(h)}" rx="${f(h / 2)}" fill="none" stroke="#BFE9FF" stroke-width="${f(w / 26)}" opacity="${(0.6 * glowK).toFixed(3)}"/>` : '') +
      `<circle cx="${f(kx)}" cy="0" r="${f(h * 0.38)}" fill="${on ? '#FFFFFF' : '#6E62F5'}"/>`;
  }
  // the grid of tiny switches inside the computer; digits: 0..1 morphs each switch into its 0 or 1
  function grid(T, op, digits = 0, dim = 0) {
    if (op <= 0) return '';
    let o = '';
    for (let row = 0; row < 12; row++) for (let col = 0; col < 22; col++) {
      const x = -140 + col * 104 + (row % 2) * 52, y = -40 + row * 100;
      const ph = Math.sin(col * 0.55 + row * 0.8 - T * 2.2) + Math.sin(col * 1.7 - row * 0.6 + T * 1.3) * 0.6 + ((col * 7 + row * 13) % 5 - 2) * 0.35;
      const on = ph > 0.15;
      if (digits > 0) {
        o += `<g opacity="${(1 - digits).toFixed(3)}" transform="translate(${x} ${y})">${toggle(on, 66, 0.5)}</g>`;
        o += txt(x, y + 18, on ? '1' : '0', 54, on ? C.cyan : '#8B87F5', 800, MONO, 'middle', digits);
      } else o += `<g transform="translate(${x} ${y})">${toggle(on, 66, 0.5)}</g>`;
    }
    return `<g opacity="${(op * (1 - dim)).toFixed(3)}">${o}</g>`;
  }

  // ---------- c2-01 .. c2-02: the English steps bounce off ----------
  shots.push({ id: 'send', from: 'c2-01', draw(lt, c) {
    const T = c.t, s0 = A('c2-01', 0), go = A('c2-01', 1), no = A('c2-02', 0), off = A('c2-02', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[0, { x: 960, y: 560, z: 1.04 }], [go, { x: 960, y: 540, z: 1.0 }], [off + 1.2, { x: 1080, y: 520, z: 1.08 }], [end - 0.7, { x: 1300, y: 500, z: 1.25 }], [end + 0.5, { x: 1300, y: 490, z: 3.2 }]]), T, 0.6);
    let w = sky(T, 'skyP', 0, 0) + ground(T, 'gP');
    const hits = [];
    for (let i = 0; i < 4; i++) {
      const k = pop(T, s0 + 0.2 + i * 0.12, 0.9); if (k <= 0) continue;
      const y0 = 250 + i * 120, launch = go + 0.45 + i * 0.28, hit = launch + 0.75; hits.push(hit);
      const fl = seg(T, launch, hit);
      if (T < hit) {
        const p = E.ease.in(fl), x = E.lerp(120, 1110, p), y = E.lerp(y0, 380 + i * 22, p) - Math.sin(p * Math.PI) * 120;
        w += put(x, y, 1 - 0.5 * p, stepBlock(i, 560), 0);
      } else {
        // the block bursts into question marks that fly back
        const age = T - hit;
        if (age < 2.2) {
          const rg = E.rng32(31 + i);
          for (let j = 0; j < 7; j++) {
            const vx = -260 - rg() * 520, vy = -380 - rg() * 380, sp = (rg() - 0.5) * 360;
            const x = 1240 + vx * age, y = 400 + i * 22 + vy * age + 620 * age * age;
            w += `<text x="${f(x)}" y="${f(y)}" transform="rotate(${f(E.clamp(sp * age / 360, -0.5, 0.5) * 90)} ${f(x)} ${f(y)})" font-family="Gabarito" font-weight="800" font-size="${f(80 + rg() * 60)}" fill="${C.amber}" text-anchor="middle" opacity="${(1 - age / 2.2).toFixed(3)}">?</text>`;
          }
        }
      }
    }
    const lastHit = hits.length ? hits[hits.length - 1] : 1e9;
    const flinch = hits.reduce((b, h) => b + (T > h ? Math.sin((T - h) * 40) * 10 * Math.exp(-(T - h) * 7) : 0), 0);
    const face = T > hits[0] ? (T > off ? 'worried' : 'open') : 'open';
    w += put(1400 + flinch, 500, 1.0, computer(T, { face, look: T > off ? Math.sin((T - off) * 3) * 0.6 : -0.5, blink: E.blink(T, 5) }), flinch * 0.2);
    // "Nothing." the screen stays dark: a small flat line
    const nl = env(T, no - 0.05, off + 0.8, 0.2, 0.4);
    if (nl > 0 && T > lastHit) w += txt(1400, 640, '...', 60, '#C9C7FF', 800, 'Gabarito', 'middle', nl);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c2-03 .. c2-05: inside, only switches; off is 0, on is 1 ----------
  shots.push({ id: 'inside', from: 'c2-03', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('c2-03', 0), langs = [A('c2-03', 1), A('c2-03', 2), A('c2-03', 3)];
    const sw = A('c2-04', 0), bil = A('c2-04', 1), eo = A('c2-04', 2), offW = W('c2-04', 2, 'off'), onW = W('c2-04', 2, 'or on') + 0.2;
    const zero = W('c2-05', 0, 'zero'), one = W('c2-05', 1, 'one'), alpha = A('c2-05', 2), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 520, z: 1.25 }], [sw, { x: 960, y: 520, z: 1.12 }], [bil, { x: 960, y: 520, z: 1.12 }], [bil + 1.4, { x: 960, y: 520, z: 0.86 }], [eo - 0.2, { x: 960, y: 520, z: 0.92 }], [eo + 0.4, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 540, z: 1.02 }]]), T, 0.5);
    let w = sky(T, 'skyI', 0.0, 0.35);
    const gOp = 0.25 + 0.75 * r(T, sw - 0.3, sw + 0.8);
    const dim = Math.max(0.7 * env(T, eo - 0.2, alpha, 0.4, 0.5), 0.55 * seg(T, alpha + 0.4, alpha + 1.0));
    w += grid(T, gOp, r(T, alpha - 0.1, alpha + 0.8), dim);
    // language tags: crossed out one by one
    const tags = ['English', 'Hindi', 'Kannada'];
    const tagOut = r(T, sw - 0.6, sw + 0.1, 'in');
    tags.forEach((s, i) => {
      const k = pop(T, langs[i] - 0.15, 0.85); if (k <= 0 || tagOut >= 1) return;
      const x = 480 + i * 480, y = 470 + Math.sin(T * 2 + i) * 6 - tagOut * 700, st = seg(T, langs[i] + 0.25, langs[i] + 0.55);
      const hw = s.length * 72 * 0.28 + 60;
      w += `<g opacity="${(1 - 0.45 * st).toFixed(3)}">${pill(x, y, k, s, '#FFFFFF', '#14113F', 72)}</g>`;
      if (st > 0) w += `<path d="M${f(x - hw)},${y} L${f(x - hw + 2 * hw * st)},${y}" stroke="#14113F" stroke-width="16" stroke-linecap="round"/>`;
    });
    // two big switches: off, then on; then 0 and 1 above them
    const bo = pop(T, offW - 0.15, 0.9), bn = pop(T, onW - 0.15, 0.9), bigOut = r(T, alpha + 0.3, alpha + 0.9, 'in');
    const flip = r(T, onW + 0.15, onW + 0.35);
    if (bo > 0 && bigOut < 1) w += put(640, 520, bo * 5 * (1 - bigOut), toggle(false, 70));
    if (bn > 0 && bigOut < 1) w += (flip > 0.5 ? E.glow(1280, 520, 260, C.cyan, 0.4 * (1 - bigOut)) : '') + put(1280, 520, bn * 5 * (1 - bigOut), toggle(flip > 0.5, 70));
    const z0 = pop(T, zero - 0.12, 0.9), z1 = pop(T, one - 0.12, 0.9);
    if (z0 > 0 && bigOut < 1) w += put(640, 300, z0 * (1 - bigOut), txt(0, 0, '0', 200, '#C9C7FF', 800, MONO));
    if (z1 > 0 && bigOut < 1) w += put(1280, 300, z1 * (1 - bigOut), E.glow(0, -70, 120, C.cyan, 0.4) + txt(0, 0, '1', 200, C.cyan, 800, MONO));
    if (bo > 0 && bigOut < 1) w += txt(640, 720, 'off', 56, '#C9C7FF', 700, 'Lexend', 'middle', bo * (1 - bigOut) * Math.min(1, bo));
    if (bn > 0 && bigOut < 1) w += txt(1280, 720, 'on', 56, C.cyan, 700, 'Lexend', 'middle', Math.min(1, bn) * (1 - bigOut));
    // "the computer's whole alphabet": just two symbols
    const al = pop(T, alpha + 0.5, 1.0);
    if (al > 0) w += put(960, 470, al, `<rect x="-330" y="-110" width="660" height="210" rx="105" fill="#14113F" stroke="#FFFFFF" stroke-width="6"/>${txt(-120, 52, '0', 150, '#C9C7FF', 800, MONO)}${txt(120, 52, '1', 150, C.cyan, 800, MONO)}`) + `<rect x="700" y="600" width="520" height="76" rx="38" fill="#14113F" opacity="${Math.min(1, al).toFixed(3)}"/>` + txt(960, 652, 'the whole alphabet', 46, '#FFFFFF', 700, 'Lexend', 'middle', Math.min(1, al));
    return { world: E.layer(w, cam) };
  } });

  // ---------- c2-06 .. c2-07: one word becomes a wall of zeros and ones ----------
  shots.push({ id: 'bits', from: 'c2-06', xfade: 0.5, draw(lt, c) {
    const T = c.t, wd = W('c2-06', 0, 'Paracetamol'), bec = W('c2-06', 0, 'becomes'), im = A('c2-07', 0), hand = A('c2-07', 1), nob = A('c2-07', 2), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[wd - 0.6, { x: 960, y: 520, z: 1.0 }], [im, { x: 960, y: 520, z: 1.0 }], [im + 1.2, { x: 960, y: 540, z: 0.94 }], [end + 0.5, { x: 1060, y: 560, z: 1.02 }]]), T, 0.5);
    let w = sky(T, 'skyW', 0.0, 0.35) + grid(T, 0.18);
    const WORD = 'Paracetamol';
    const wallK = r(T, im + 0.2, hand + 0.6);
    // the word, letter by letter
    const colsOp = 1 - wallK;
    WORD.split('').forEach((ch, i) => {
      const k = pop(T, wd - 0.2 + i * 0.04, 0.8); if (k <= 0) return;
      w += `<g opacity="${colsOp.toFixed(3)}">${put(440 + i * 96, 170, k, txt(0, 0, ch, 110, STEP_COL[i % 4], 800))}</g>`;
    });
    // each letter flips into its real 8-digit code (ASCII), in two columns
    WORD.split('').forEach((ch, i) => {
      const t0 = bec + i * 0.2, k = pop(T, t0, 0.8); if (k <= 0) return;
      const colI = i < 6 ? 0 : 1, row = i < 6 ? i : i - 6;
      const x = colI ? 1060 : 260, y = 300 + row * 82;
      const bits = ch.charCodeAt(0).toString(2).padStart(8, '0');
      const shown = bits.split('').map((b, j) => (T > t0 + j * 0.03 ? b : '·')).join('');
      w += `<g opacity="${colsOp.toFixed(3)}">${put(x, y, Math.min(1, k), `${txt(0, 0, ch, 58, STEP_COL[i % 4], 800, 'Gabarito', 'middle')}${txt(46, -2, '→', 44, '#C9C7FF', 700, 'Lexend', 'start')}${txt(110, 0, shown, 56, '#FFFFFF', 700, MONO, 'start')}`)}</g>`;
    });
    // the wall: rows of digits multiply until they fill the sky
    if (wallK > 0) {
      const rows = Math.ceil(16 * wallK), rg = E.rng32(5);
      let o = '';
      for (let rr = 0; rr < 16; rr++) {
        const line = Array.from({ length: 64 }, () => (rg() > 0.5 ? '1' : '0')).join('');
        if (rr >= rows) continue;
        const sh = ((T * (40 + rr * 9)) % 60);
        o += txt(-180 - sh, 30 + rr * 54, line, 46, rr % 3 === 0 ? C.cyan : '#B9B2FF', 700, MONO, 'start', 0.75);
      }
      w += `<g opacity="${Math.min(1, wallK * 1.5).toFixed(3)}">${o}</g>`;
    }
    // a small person with a pencil at the foot of the wall; the pencil drops on "Nobody can work like that"
    const pin = r(T, hand - 0.6, hand + 0.1, 'out');
    if (pin > 0) {
      const tired = r(T, hand + 0.4, nob + 0.4), drop = seg(T, nob + 0.1, nob + 0.6);
      const px = E.lerp(2200, 1460, pin);
      w += `<ellipse cx="${f(px)}" cy="772" rx="170" ry="22" fill="#05041A" opacity="0.6"/>`;
      w += put(px, 560, 1.0, person(T, tired, '#A8704E', C.orange));
      const py = 600 + 300 * E.ease.in(drop), pr = 30 + 160 * drop;
      w += `<g transform="translate(${f(px + 90)} ${f(py)}) rotate(${f(pr)})"><rect x="-8" y="-60" width="16" height="100" rx="4" fill="${C.amber}"/><path d="M-8,40 L0,62 L8,40Z" fill="#FFE2B0"/></g>`;
      const sweat = env(T, hand + 0.3, end, 0.3, 0.3);
      if (sweat > 0) [0, 1].forEach((j) => { const k = ((T * 0.9 + j * 0.5) % 1); w += `<path d="M0,-14 Q10,2 0,10 Q-10,2 0,-14Z" transform="translate(${f(px + 70 + j * 24)} ${f(470 + k * 50)})" fill="${C.ice}" opacity="${(sweat * (1 - k)).toFixed(3)}"/>`; });
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- the gap: two cliffs, a person on the left, the computer on the right ----------
  const LX = 540, RX = 1380, TOP = 650;
  function cliffs(T) {
    const rock = '#3B2F9A', rockHi = '#5B4FC4';
    return `<path d="M-400,${TOP} L${LX},${TOP} L${LX - 30},${TOP + 120} L${LX + 10},${TOP + 260} L${LX - 50},1480 L-400,1480Z" fill="${rock}"/>
      <path d="M-400,${TOP} L${LX},${TOP} L${LX - 6},${TOP + 18} L-400,${TOP + 18}Z" fill="${rockHi}"/>
      <path d="M2320,${TOP} L${RX},${TOP} L${RX + 30},${TOP + 140} L${RX - 10},${TOP + 280} L${RX + 50},1480 L2320,1480Z" fill="${rock}"/>
      <path d="M2320,${TOP} L${RX},${TOP} L${RX + 6},${TOP + 18} L2320,${TOP + 18}Z" fill="${rockHi}"/>`;
  }
  const PLANK = ['print', '( )', '=', 'if', '" "', ':', 'for', '#', '+'];
  // the bridge as a row of planks; k = how many are built (0..1); click: 0..1 per-plank snap bounce
  function bridge(T, k, click = null) {
    const n = PLANK.length, span = RX - LX + 40, pw = span / n;
    let o = '';
    for (let i = 0; i < n; i++) {
      const pk = E.clamp(k * n - i); if (pk <= 0) continue;
      const x = LX - 20 + i * pw + pw / 2, sag = Math.sin(((i + 0.5) / n) * Math.PI) * 26;
      const b = click ? click(i) : 0;
      const y = TOP - 6 + sag - (1 - pk) * 160 - b * 18;
      o += `<g transform="translate(${f(x)} ${f(y)})" opacity="${Math.min(1, pk * 2).toFixed(3)}"><rect x="${f(-pw / 2 + 3)}" y="-26" width="${f(pw - 6)}" height="56" rx="12" fill="${STEP_COL[i % 4]}"/>${txt(0, 12, E.esc(PLANK[i]), PLANK[i].length > 3 ? 26 : 32, '#14113F', 700, MONO)}</g>`;
    }
    const rail = E.clamp(k * 1.2 - 0.2);
    if (rail > 0) o += `<path d="M${LX - 20},${TOP - 70} Q960,${TOP - 34} ${f(LX - 20 + (RX - LX + 40) * rail)},${TOP - 70}" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="0.55"/>`;
    return o;
  }
  function gapScene(T, id, o = {}) {
    let w = sky(T, id, 0.05, 0) + cliffs(T);
    w += put(o.px || 300, TOP - 252, 1.2, person(T, o.tired || 0, '#8D5634', '#C7848F'));
    w += put(o.cx || 1660, TOP - 262, 1.05, computer(T, { face: o.face || 'open', look: o.look || 0, blink: E.blink(T, 6), glow: o.glow || 0 }));
    return w;
  }
  // 0 and 1 swarm around the computer
  function bitSwarm(T, cx, cy, op) {
    if (op <= 0) return '';
    let o = '';
    for (let i = 0; i < 14; i++) {
      const a = T * (0.6 + (i % 3) * 0.2) + i * 0.9, rr = 210 + (i % 4) * 30;
      o += txt(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr * 0.6, i % 2 ? '1' : '0', 40 + (i % 3) * 10, i % 2 ? C.cyan : '#B9B2FF', 800, MONO, 'middle', op * 0.85);
    }
    return o;
  }

  // ---------- c2-08 .. c2-11: the problem, the bridge, the name ----------
  shots.push({ id: 'gap', from: 'c2-08', xfade: 0.5, draw(lt, c) {
    const T = c.t, p0 = A('c2-08', 0), weC = A('c2-08', 1), itC = A('c2-08', 2), need = A('c2-09', 0);
    const nm = A('c2-10', 0), pl = W('c2-10', 0, 'programming'), mean = A('c2-10', 1), carry = W('c2-10', 1, 'carry');
    const strict = A('c2-11', 0), every = A('c2-11', 1), nog = A('c2-11', 2), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[p0 - 0.5, { x: 960, y: 520, z: 1.06 }], [weC, { x: 960, y: 520, z: 1.0 }], [need, { x: 960, y: 520, z: 1.0 }], [end + 0.5, { x: 960, y: 520, z: 1.0 }]]), T, 0.5);
    const crossed = T > carry + 0.6;
    let w = gapScene(T, 'skyG', { face: crossed ? 'happy' : T > itC ? 'worried' : 'open', tired: 0, look: T > itC && !crossed ? Math.sin((T - itC) * 3) * 0.6 : -0.6, glow: crossed && T < carry + 1.6 ? 0.6 : 0 });
    // the English bubble from the person
    const eb = pop(T, p0 + 0.1, 0.9), ebFly = seg(T, itC + 0.2, itC + 1.4);
    if (eb > 0 && ebFly < 1) {
      const x = E.lerp(470, 860, ebFly), y = 190 + 760 * ebFly * ebFly;
      w += put(x, y, eb * (1 - 0.3 * ebFly), bubble(0, 0, 1, 'Print the label', '#FFFFFF', '#14113F', 46, [-90, 70]), 40 * ebFly);
    }
    // "We cannot write in zeros and ones": the 0/1 swarm, and the person shakes their head
    w += bitSwarm(T, 1660, 370, env(T, weC - 0.1, nm, 0.4, 0.5));
    // falling pebbles into the gap
    for (let i = 0; i < 5; i++) {
      const k = ((T * 0.35 + i * 0.21) % 1);
      w += `<circle cx="${f(LX + 30 + i * 120 + Math.sin(i) * 40)}" cy="${f(TOP + 40 + k * 600)}" r="${6 + (i % 3) * 3}" fill="#5B4FC4" opacity="${(0.6 * (1 - k)).toFixed(3)}"/>`;
    }
    // "We need a bridge": a dashed outline
    const dash = r(T, need - 0.1, need + 0.9);
    if (dash > 0 && T < nm + 1.5) { let d = ''; for (let q = 0; q <= 40 * dash; q++) { const p = q / 40, u = 1 - p; d += `${q ? 'L' : 'M'}${f(u * u * (LX - 20) + 2 * u * p * 960 + p * p * (RX + 20))},${f(u * u * TOP + 2 * u * p * (TOP + 52) + p * p * TOP)}`; } w += `<path d="${d}" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-dasharray="22 18" stroke-linecap="round" opacity="${(0.8 * (1 - seg(T, nm + 0.5, nm + 1.5))).toFixed(3)}"/>`; }
    // the bridge builds itself, plank by plank
    const bk = r(T, nm + 0.1, nm + 2.0, 'out');
    const click = (i) => { const t0 = every + 0.1 + i * 0.12; return T > t0 ? Math.exp(-(T - t0) * 6) * Math.sin((T - t0) * 16) : 0; };
    w += bridge(T, bk, click);
    // an instruction pulse crosses on "carry out"
    const cp = seg(T, carry - 0.2, carry + 0.8);
    if (cp > 0 && cp < 1) { const x = E.lerp(LX - 20, RX + 260, E.ease.io(cp)), y = TOP - 40 + Math.sin(cp * Math.PI) * 20 - (cp > 0.8 ? (cp - 0.8) * 400 : 0); w += E.glow(x, y, 50, C.pink, 0.8) + `<circle cx="${f(x)}" cy="${f(y)}" r="18" fill="${C.pink}"/>`; }
    // the name and its simple meaning
    const titleOut = seg(T, strict - 0.3, strict + 0.3);
    if (T > pl - 0.4 && titleOut < 1) {
      const nw = pop(T, pl - 0.4, 0.9);
      w += `<g opacity="${(1 - titleOut).toFixed(3)}">${newWord(960, 80, nw)}`;
      w += bigWord(T, 'PROGRAMMING LANGUAGE', 930, 190, 78, pl - 0.05);
      const mOp = r(T, mean - 0.2, mean + 0.4);
      w += txt(930, 262, 'A language with strict rules, for writing', 40, '#E0E4FF', 600, 'Lexend', 'middle', mOp) + txt(930, 314, 'instructions a computer can carry out.', 40, '#E0E4FF', 600, 'Lexend', 'middle', mOp) + `</g>`;
    }
    // "Strict, like a prescription": the Episode 1 card floats beside the bridge; "No guessing"
    const rk = pop(T, strict - 0.15, 1.0), rOut = seg(T, end - 0.5, end);
    if (rk > 0) w += `<g opacity="${(1 - rOut).toFixed(3)}">${put(860, 330, 0.56 * rk, rx(T), -3)}</g>`;
    const ng = pop(T, nog - 0.12, 0.9);
    if (ng > 0) w += pill(1180, 470, ng, 'No guessing', C.cyan, '#14113F', 44, 1 - rOut);
    return { world: E.layer(w, cam) };
  } });

  // ---------- c2-12 .. c2-14: one line of code on the bridge; the word "code" ----------
  const LINE = 'print("Drug: Paracetamol")';
  const LINE2 = 'print("Strength: 500 mg")';
  function codeSpans(s, n, hiPrint = 0, hiStr = 0) {
    // syntax colours: name cyan, brackets white, string orange
    const shown = s.slice(0, n);
    const parts = [];
    const m = /^(\w+)(\()("[^"]*"?)?(\))?$/.exec(shown) || [null, shown];
    const [_, nameP = '', open = '', str = '', close = ''] = m;
    parts.push([nameP, hiPrint ? '#FFFFFF' : C.cyan, hiPrint]);
    parts.push([open, '#E0E4FF', 0]); parts.push([str, hiStr ? '#FFFFFF' : C.orange, hiStr]); parts.push([close, '#E0E4FF', 0]);
    return parts.map(([t, col, h]) => (t ? `<tspan fill="${col}"${h ? ' font-weight="800"' : ''}>${E.esc(t)}</tspan>` : '')).join('');
  }
  shots.push({ id: 'code', from: 'c2-12', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('c2-12', 0), look = A('c2-13', 0), read = A('c2-13', 1), pr = A('c2-13', 2), dr = A('c2-13', 3);
    const cd = A('c2-14', 0), cw = W('c2-14', 0, 'code'), wr = A('c2-14', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 520, z: 1.0 }], [s0 + 0.6, { x: 960, y: 520, z: 1.03 }], [cd, { x: 960, y: 520, z: 1.04 }], [end + 0.5, { x: 960, y: 520, z: 1.02 }]]), T, 0.5);
    let w = gapScene(T, 'skyC2', { face: 'happy' }) + bridge(T, 1);
    // the code tile, hovering over the middle of the bridge
    const tk = pop(T, s0 - 0.1, 1.0), n = Math.floor(E.clamp((T - s0 - 0.2) / 1.3) * LINE.length);
    const two = r(T, wr + 0.3, wr + 0.7), twoOut = seg(T, end - 1.0, end - 0.4), h2 = 70 * two * (1 - twoOut);
    const hiP = env(T, pr - 0.1, dr - 0.1, 0.15, 0.2), hiS = env(T, dr - 0.1, cd - 0.1, 0.15, 0.3);
    if (tk > 0) {
      let tile = `<rect x="-470" y="${f(-78 - h2 / 2)}" width="940" height="${f(156 + h2)}" rx="28" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="4"/>
        ${[0, 1, 2].map((i) => `<circle cx="${-430 + i * 30}" cy="${f(-52 - h2 / 2)}" r="9" fill="${['#8B87F5', '#6E62F5', '#463BC4'][i]}"/>`).join('')}
        <text x="-420" y="${f(24 - h2 / 2)}" font-family="${MONO}" font-weight="600" font-size="50" fill="#E0E4FF">${codeSpans(LINE, n, hiP > 0.5, hiS > 0.5)}</text>`;
      if (two > 0) { const n2 = Math.floor(E.clamp((T - wr - 0.4) / 1.1) * LINE2.length); tile += `<text x="-420" y="${f(24 + h2 / 2)}" font-family="${MONO}" font-weight="600" font-size="50" fill="#E0E4FF" opacity="${(two * (1 - twoOut)).toFixed(3)}">${codeSpans(LINE2, n2)}</text>`; }
      // the caret
      if (n < LINE.length || T < look) tile += `<rect x="${f(-420 + n * 30.1)}" y="${f(-20 - h2 / 2)}" width="5" height="56" fill="#FFFFFF" opacity="${(Math.sin(T * 9) > 0 ? 0.9 : 0.2).toFixed(2)}"/>`;
      // "you can almost read it": a glow sweeps along the line
      const sw = seg(T, read - 0.1, read + 1.0);
      if (sw > 0 && sw < 1) tile += `<rect x="${f(-440 + 860 * sw)}" y="${f(-50 - h2 / 2)}" width="90" height="100" rx="20" fill="#FFFFFF" opacity="${(0.18 * Math.sin(sw * Math.PI)).toFixed(3)}"/>`;
      if (hiP > 0) tile += `<rect x="-424" y="${f(40 - h2 / 2)}" width="${f(5 * 30.1 + 8)}" height="8" rx="4" fill="${C.cyan}" opacity="${hiP.toFixed(3)}"/>`;
      if (hiS > 0) tile += `<rect x="${f(-420 + 6 * 30.1)}" y="${f(40 - h2 / 2)}" width="${f(19 * 30.1)}" height="8" rx="4" fill="${C.orange}" opacity="${hiS.toFixed(3)}"/>`;
      w += put(920, 450, Math.min(1.0, tk) * 0.96, tile);
    }
    // the word: CODE, and its simple meaning
    if (T > cw - 0.5) {
      w += newWord(920, 92, pop(T, cw - 0.5, 0.9));
      w += bigWord(T, 'CODE', 920, 225, 130, cw - 0.05, 0.05);
      w += txt(920, 296, 'Instructions written in a programming language.', 38, '#E0E4FF', 600, 'Lexend', 'middle', r(T, cw + 0.3, cw + 0.9));
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c2-15 .. c2-16: many bridges, same job ----------
  const BR = [['C', '#9C93FF', 110], ['Java', C.orange, 220], ['JavaScript', C.pink, 330], ['Python', C.cyan, 440]];
  const arcPt = (i, p) => { const [, , hgt] = BR[i]; const x0 = LX - 10 - i * 26, x1 = RX + 10 + i * 26; const cx = 960, cy = TOP - hgt * 2; const u = 1 - p; return [u * u * x0 + 2 * u * p * cx + p * p * x1, u * u * TOP + 2 * u * p * cy + p * p * TOP]; };
  shots.push({ id: 'bridges', from: 'c2-15', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('c2-15', 0), names = [1, 2, 3, 4].map((i) => A('c2-15', i)), same = A('c2-16', 0), carries = A('c2-16', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 500, z: 1.1 }], [names[0], { x: 960, y: 470, z: 0.98 }], [names[3] + 0.5, { x: 960, y: 450, z: 0.94 }], [end + 0.5, { x: 960, y: 450, z: 0.96 }]]), T, 0.5);
    const busy = T > carries;
    let w = gapScene(T, 'skyB2', { face: busy ? 'happy' : 'open', glow: busy ? 0.4 + 0.3 * Math.sin(T * 10) : 0 });
    w += `<g opacity="${(1 - seg(T, names[0] - 0.4, names[0] + 0.3)).toFixed(3)}">${bridge(T, 1)}</g>`;
    BR.forEach(([name, col], i) => {
      const k = r(T, names[i] - 0.25, names[i] + 0.55, 'out'); if (k <= 0) return;
      const N = 40; let d = '';
      for (let j = 0; j <= N * k; j++) { const [x, y] = arcPt(i, j / N); d += `${j ? 'L' : 'M'}${f(x)},${f(y)}`; }
      w += `<path d="${d}" fill="none" stroke="${darken(col, 0.45)}" stroke-width="30" stroke-linecap="round" transform="translate(0 8)"/><path d="${d}" fill="none" stroke="${col}" stroke-width="26" stroke-linecap="round"/>`;
      const lk = pop(T, names[i] + 0.15, 0.85);
      if (lk > 0) { const [x, y] = arcPt(i, 0.5); w += pill(x, y, lk, name, col, '#14113F', 40); }
    });
    // pulses run across every bridge into the computer, which turns them into 0 and 1 sparks
    if (T > same - 0.2) {
      for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) {
        const t0 = same - 0.2 + i * 0.25 + j * 1.3, p = seg(T, t0, t0 + 1.4); if (p <= 0 || p >= 1) continue;
        const [x, y] = arcPt(i, E.ease.io(p));
        w += E.glow(x, y - 22, 36, BR[i][1], 0.7) + `<circle cx="${f(x)}" cy="${f(y - 22)}" r="14" fill="${BR[i][1]}"/>`;
      }
      const rg = E.rng32(12);
      for (let i = 0; i < 40; i++) {
        const born = carries + rg() * (end - carries - 0.6), a = -Math.PI * (0.15 + rg() * 0.7), sp = 220 + rg() * 260, age = T - born;
        if (age < 0 || age > 1.3) continue;
        w += txt(1660 + Math.cos(a) * sp * age, 380 + Math.sin(a) * sp * age, i % 2 ? '1' : '0', 40, i % 2 ? C.cyan : '#C9C7FF', 800, MONO, 'middle', 1 - age / 1.3);
      }
    }
    return { world: E.layer(w, cam) };
  } });

  // ---------- c2-17: hundreds of languages; why Python? ----------
  const LANGS = ['Ruby', 'Go', 'Rust', 'Swift', 'Kotlin', 'R', 'PHP', 'Perl', 'Fortran', 'COBOL', 'Pascal', 'Lisp', 'Haskell', 'Scala', 'Dart', 'Julia', 'MATLAB', 'Lua', 'Elixir', 'C++', 'C#', 'TypeScript', 'SQL', 'BASIC', 'Ada', 'Prolog', 'Erlang', 'Clojure', 'Groovy', 'Zig', 'OCaml', 'Scratch', 'Java', 'C', 'JavaScript', 'Assembly', 'Delphi', 'Racket', 'Smalltalk', 'Nim'];
  shots.push({ id: 'close', from: 'c2-17', xfade: 0.5, draw(lt, c) {
    const T = c.t, s0 = A('c2-17', 0), py = W('c2-17', 1, 'Python'), why = A('c2-17', 1), end = c.shot.end;
    const cam = E.drift(E.camPath(T, [[s0 - 0.5, { x: 960, y: 560, z: 1.0 }], [py, { x: 960, y: 540, z: 1.0 }], [end + 0.5, { x: 960, y: 520, z: 1.08 }]]), T, 0.6);
    let w = sky(T, 'skyZ2', 0.12, 0) + ground(T, 'gZ2');
    const dimO = 0.7 * seg(T, py - 0.2, py + 0.5);
    const rg = E.rng32(44);
    LANGS.forEach((name, i) => {
      const born = s0 - 0.6 + rg() * 2.4, x0 = 80 + rg() * 1760, sp = 130 + rg() * 90, sz = 28 + rg() * 20, age = T - born;
      if (age < 0) return;
      const y = 760 - age * sp, x = x0 + Math.sin(age * 1.4 + i) * 20;
      if (y < -80) return;
      const col = STEP_COL[i % 4];
      w += `<g opacity="${((1 - dimO) * Math.min(1, age * 3) * 0.9).toFixed(3)}">${pill(x, y, 1, name, darken(col, 0.15), '#14113F', sz)}</g>`;
    });
    // Python rises to the front
    const pk = pop(T, py - 0.15, 1.1), rise = r(T, py - 0.15, py + 1.0, 'out');
    if (pk > 0) w += E.glow(960, E.lerp(760, 470, rise), 260, C.cyan, 0.4 * Math.min(1, pk)) + pill(960, E.lerp(760, 470, rise), pk * 1.6, 'Python', C.cyan, '#14113F', 56);
    // "Why Python?"
    const hq = pop(T, why + 1.2, 1.0);
    if (hq > 0) w += put(960, 160, hq, `<rect x="-330" y="-64" width="660" height="112" rx="56" fill="${C.amber}"/>${txt(0, 18, 'Why Python?', 64, '#2A1A00', 800)}`);
    w += fadeTo(T, end);
    return { world: E.layer(w, cam) };
  } });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['1-1/c2'] = {
    shots,
    music: 'bright',
    sfx() {
      const o = [];
      [0, 1, 2, 3].forEach((i) => o.push({ t: A('c2-01', 0) + 0.2 + i * 0.12, name: 'pop', gain: 0.45 }));
      o.push({ t: A('c2-01', 1) + 0.45, name: 'whoosh', gain: 0.5, dur: 0.8 });
      [0, 1, 2, 3].forEach((i) => o.push({ t: A('c2-01', 1) + 1.2 + i * 0.28, name: 'tap', gain: 0.75 }));
      o.push({ t: A('c2-03', 0) - 0.3, name: 'whoosh', gain: 0.5, dur: 0.8 });
      [1, 2, 3].forEach((i) => { o.push({ t: A('c2-03', i) - 0.15, name: 'pop', gain: 0.55 }); o.push({ t: A('c2-03', i) + 0.25, name: 'chalk', gain: 0.4, dur: 0.3 }); });
      o.push({ t: W('c2-04', 2, 'off') - 0.15, name: 'pop', gain: 0.6 });
      o.push({ t: W('c2-04', 2, 'or on') + 0.45, name: 'tick', gain: 0.8 });
      o.push({ t: W('c2-05', 0, 'zero') - 0.12, name: 'pop', gain: 0.55 });
      o.push({ t: W('c2-05', 1, 'one') - 0.12, name: 'pop', gain: 0.55 });
      o.push({ t: A('c2-05', 2) + 0.5, name: 'chime', gain: 0.5 });
      for (let i = 0; i < 11; i++) o.push({ t: W('c2-06', 0, 'becomes') + i * 0.2, name: 'key', gain: 0.35 });
      o.push({ t: A('c2-07', 0) + 0.2, name: 'whoosh', gain: 0.5, dur: 1.0 });
      o.push({ t: A('c2-07', 2) + 0.55, name: 'tap', gain: 0.6 });
      o.push({ t: A('c2-08', 0) + 0.1, name: 'pop', gain: 0.5 });
      o.push({ t: A('c2-08', 2) + 0.2, name: 'whoosh', gain: 0.45, dur: 0.8 });
      o.push({ t: A('c2-09', 0) - 0.1, name: 'chalk', gain: 0.5, dur: 0.9 });
      for (let i = 0; i < 12; i++) o.push({ t: A('c2-10', 0) + 0.1 + i * 0.15, name: 'tick', gain: 0.35 });
      o.push({ t: W('c2-10', 0, 'programming') - 0.05, name: 'title', gain: 0.7 });
      o.push({ t: A('c2-11', 0) - 0.15, name: 'paper', gain: 0.5, dur: 0.6 });
      for (let i = 0; i < 12; i++) o.push({ t: A('c2-11', 1) + 0.1 + i * 0.12, name: 'tick', gain: 0.3 });
      o.push({ t: A('c2-11', 2) - 0.12, name: 'pop', gain: 0.55 });
      for (let i = 0; i < 9; i++) o.push({ t: A('c2-12', 0) + 0.2 + i * 0.15, name: 'key', gain: 0.35 });
      o.push({ t: W('c2-14', 0, 'code') - 0.05, name: 'title', gain: 0.7 });
      for (let i = 0; i < 6; i++) o.push({ t: A('c2-14', 1) + 0.4 + i * 0.18, name: 'key', gain: 0.3 });
      [1, 2, 3, 4].forEach((i) => o.push({ t: A('c2-15', i) - 0.2, name: 'whoosh', gain: 0.4, dur: 0.5 }));
      [1, 2, 3, 4].forEach((i) => o.push({ t: A('c2-15', i) + 0.15, name: 'pop', gain: 0.5 }));
      o.push({ t: W('c2-17', 1, 'Python') - 0.15, name: 'chime', gain: 0.6 });
      o.push({ t: A('c2-17', 1) + 1.2, name: 'pop', gain: 0.6 });
      return o;
    },
  };
})();
