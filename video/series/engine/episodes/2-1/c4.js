// Chapter 2.1 film "if-elif-else: one of many paths" (bite c4). The vaccine fridge at Campus Pharmacy.
// The code is on the left; on the right the reading travels as a ball down a road of question cards and turns off at the first True.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, desk, chip, LEX, pillBox, bigTick, cross, newWordBlock, rajPill, stepSlot, PXL, PXR, colX, lineY, PS } = K;
  const ease = (k) => 0.5 - 0.5 * Math.cos(Math.PI * E.clamp(k));

  // ---------- the vaccine fridge ----------
  // o: temp (text), col, frost 0..1, heat 0..1
  function fridge(T, o) {
    const fr = E.clamp(o.frost || 0), ht = E.clamp(o.heat || 0), col = o.col || C.mint;
    const vial = (x, y, c) => `<g transform="translate(${x} ${y})"><rect x="-15" y="-78" width="30" height="16" rx="4" fill="${E.mix(c, '#000000', 0.25)}"/><rect x="-9" y="-64" width="18" height="12" fill="#DCE6F7"/><rect x="-22" y="-54" width="44" height="54" rx="9" fill="#F4F8FF"/><rect x="-22" y="-32" width="44" height="24" fill="${fr > 0.5 ? '#BFE9FF' : c}"/></g>`;
    const cols = [C.cyan, C.pink, C.mint, C.orange];
    let g = `<ellipse cx="0" cy="306" rx="230" ry="20" fill="#05041A" opacity="0.4"/><rect x="-190" y="-300" width="380" height="600" rx="34" fill="#B4C0DC"/><rect x="-200" y="-308" width="380" height="600" rx="34" fill="#E6EDFA"/>
      <rect x="-176" y="-196" width="332" height="462" rx="18" fill="${E.mix('#1E2A66', '#5A1E3A', ht)}" stroke="#B4C0DC" stroke-width="8"/>`;
    [-66, 78, 222].forEach((y, r0) => { g += `<rect x="-168" y="${y}" width="316" height="9" fill="#8FA0C8"/>` + [0, 1, 2, 3].map((i) => vial(-126 + i * 78, y, cols[(i + r0) % 4])).join(''); });
    if (ht > 0) g += `<g opacity="${ht.toFixed(3)}">${[-100, -10, 80].map((x, i) => { const d = Math.sin(T * 3 + i) * 8; return `<path d="M${x},${f(-90 + d)} q18,-24 0,-48 q-18,-24 0,-48" fill="none" stroke="#FF8A6B" stroke-width="9" stroke-linecap="round" opacity="0.8"/>`; }).join('')}</g>`;
    if (fr > 0) g += `<g opacity="${fr.toFixed(3)}"><rect x="-172" y="-192" width="324" height="454" rx="16" fill="#CFEFFF" opacity="0.32"/>${[[-120, -150, 26], [90, -140, 34], [-70, 20, 30], [110, 40, 24], [-130, 150, 28], [60, 170, 34]].map(([x, y, s]) => [0, 60, 120].map((a) => `<path transform="translate(${x} ${y}) rotate(${a})" d="M0,${-s} V${s}" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>`).join('')).join('')}</g>`;
    g += `<path d="M-150,-170 L-60,-170 L-150,40 Z" fill="#FFFFFF" opacity="0.10"/><rect x="120" y="-70" width="14" height="170" rx="7" fill="#E6EDFA"/>`;
    return g + `<rect x="-130" y="-288" width="240" height="76" rx="14" fill="#14113F" stroke="${col}" stroke-width="4"/>${txt(-10, -234, o.temp || '', 48, col, 800, MONO)}`;
  }

  // ---------- the road of questions ----------
  const RX = 1190, TX2 = 1645, BALL0 = 66;
  const qCard = (s, col, k = 1) => `<rect x="-176" y="-50" width="364" height="116" rx="30" fill="#05041A" opacity="0.35"/><rect x="-184" y="-58" width="368" height="116" rx="30" fill="#14113F" stroke="${col}" stroke-width="${f(5 + 3 * k)}"/>${txt(0, 18, E.esc(s), 50, col, 800, MONO)}`;
  // cards: [{ y, q, res, col, dim 0..1, k (pop), lit 0..1 }]; the road runs from the top to yEnd
  function road(cards, yEnd, k = 1) {
    const yk = BALL0 + 46 + (yEnd - BALL0 - 46) * E.clamp(k), ys = cards.filter((c) => (c.k ?? 1) > 0).map((c) => c.y).sort((p, q) => p - q);
    const line = (y0, y1) => (Math.min(y1, yk) - y0 > 4 ? `<path d="M${RX},${f(y0)} V${f(Math.min(y1, yk))}" stroke="#8B87F5" stroke-width="10" stroke-dasharray="4 20" stroke-linecap="round" opacity="0.7"/>` : '');
    let s = '', y0 = BALL0 + 46;
    ys.forEach((y) => { s += line(y0, y - 62); y0 = y + 66; });
    s += line(y0, yEnd);
    cards.forEach((c, i) => {
      const kk = Math.min(1.1, c.k ?? 1); if (kk <= 0) return;
      const op = 1 - 0.72 * E.clamp(c.dim || 0), els = c.q === 'else', lit = E.clamp(c.lit || 0);
      let g = `<path d="M${RX + 184},${c.y} H${TX2 - 178}" stroke="${c.col}" stroke-width="9" stroke-linecap="round" opacity="0.85"/><path d="M${TX2 - 196},${c.y - 16} L${TX2 - 174},${c.y} L${TX2 - 196},${c.y + 16}" fill="none" stroke="${c.col}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>`;
      if (!els) g += txt(RX + 226, c.y - 24, 'True', 32, C.mint, 800, 'Lexend');
      if (!els && !c.last) g += txt(RX + 24, c.y + 104, 'False', 32, C.lilac, 800, 'Lexend', 'start');
      g += put(RX, c.y, kk, qCard(els ? 'else' : c.q + ' ?', els ? C.lilac : C.cyan, 0));
      const w = 330;
      g += put(TX2, c.y, kk, `<rect x="${-w / 2}" y="-50" width="${w}" height="100" rx="26" fill="${E.mix('#14113F', c.col, lit)}" stroke="${c.col}" stroke-width="5"/>${txt(0, 17, E.esc(c.res), 46, lit > 0.5 ? '#14113F' : c.col, 800, 'Lexend')}`);
      s += `<g opacity="${op.toFixed(3)}">${g}</g>`;
    });
    return s;
  }
  // the ball with the reading, along timed points [[t, x, y]]
  function ball(T, text, pts, tin, col = C.amber) {
    const k = Math.min(1.1, pop(T, tin, 0.9)); if (k <= 0) return '';
    let [, x, y] = pts[0];
    for (let i = 1; i < pts.length; i++) { const e = ease(seg(T, pts[i - 1][0], pts[i][0])); if (T > pts[i - 1][0]) { x = pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * e; y = pts[i - 1][2] + (pts[i][2] - pts[i - 1][2]) * e; } }
    return E.glow(x, y, 70, col, 0.35) + put(x, y, k, `<circle r="42" fill="${col}" stroke="#14113F" stroke-width="5"/>${txt(0, 16, text, 44, '#2A1A00', 800, MONO)}`);
  }
  // the ball goes behind a card it passes and in front of the result it reaches: draw it under or over the road
  const withBall = (T, tTop, b, rd) => (T < tTop ? b + rd : rd + b);
  const top = (y) => [TX2 + 158, y - 52];
  const L = {
    if: (t) => [`temp = ${t}`, 'if temp > 8:', '    print("Too warm")'],
    else: ['else:', '    print("Safe")'],
    cold: ['elif temp < 2:', '    print("Too cold")'],
    no: ['elif temp > 25:', '    print("Do not use")'],
  };
  const verdict = (T, t0, ok, x = 830, y = 0) => put(x, y, 1.15 * Math.min(1.1, pop(T, t0, 0.9)), ok ? bigTick(1) : cross(1));

  // ---------- c4-01, 02: the fridge ----------
  scene('Fr', 'c4-01', (T, end) => {
    const s0 = A('c4-01', 0), s1 = A('c4-01', 1), s2 = A('c4-01', 2), b0 = A('c4-02', 0), b1 = A('c4-02', 1), b2 = A('c4-02', 2);
    const ht = env(T, W('c4-01', 1, 'warm') - 0.3, s2 - 0.1, 0.5, 0.4), fr = env(T, W('c4-01', 2, 'freeze') - 0.3, b0, 0.5, 0.5);
    const mv = ease(seg(T, b0 - 0.4, b0 + 0.6)), v = 5 + 6 * ht - 8 * fr, col = ht > 0.3 ? RED : fr > 0.3 ? C.cyan : C.mint;
    let w = put(960 - 440 * mv, 400, 1.05 * Math.min(1, pop(T, 0.1, 1.1)), fridge(T, { temp: `${Math.round(v)} °C`, col, frost: fr, heat: ht }));
    w += cap(T, 1540, 300, W('c4-01', 1, 'warm') - 0.2, s2 - 0.1, 'Too warm: can spoil', RED, 50) + cap(T, 1540, 300, W('c4-01', 2, 'freeze') - 0.2, b0 - 0.2, 'Frozen: many spoil', C.cyan, 50);
    // the thermometer: 2 to 8 is the safe band
    const Y = (t) => 560 - (t - -2) * 34;
    w += shown(T, 1330, 0, b0 + 0.2, end + 1, `<rect x="-44" y="80" width="88" height="560" rx="44" fill="#F4F8FF" stroke="#8D97B5" stroke-width="6"/>${(() => { const k = pop(T, W('c4-02', 0, 'between') - 0.1, 0.9); return k > 0 ? `<rect x="70" y="${Y(8)}" width="420" height="${Y(2) - Y(8)}" rx="22" fill="${C.mint}" opacity="${(0.9 * Math.min(1, k)).toFixed(3)}"/>${txt(280, (Y(2) + Y(8)) / 2 + 22, '2 to 8 °C', 66, '#0B4A3A', 800, 'Lexend')}` : ''; })()}<rect x="-14" y="${f(Y(5 + 0.15 * Math.sin(T)))}" width="28" height="${f(590 - Y(5))}" rx="14" fill="${RED}"/><circle cy="590" r="36" fill="${RED}"/>${[0, 2, 4, 6, 8, 10].map((t) => `<path d="M-40,${Y(t)} H-14" stroke="#5B5F86" stroke-width="6"/>${txt(-62, Y(t) + 13, String(t), 38, t === 2 || t === 8 ? C.mint : '#C9C7FF', 800, MONO, 'end')}`).join('')}`);
    w += shown(T, 520, 838, W('c4-02', 1, 'raj') - 0.2, end + 1, rajPill);
    w += cap(T, 1420, 730, b2, end + 1, 'Can a program check it?', C.amber, 50);
    return w;
  }, { first: true });

  // ---------- c4-03: a condition ----------
  scene('Co', 'c4-03', (T, end) => {
    const s1 = A('c4-03', 1), s2 = A('c4-03', 2);
    let w = put(1330, 390, Math.min(1.05, pop(T, s1 - 0.6, 1.0)) * 1.25, qCard('temp > 8 ?', C.cyan, 0));
    const ex = (x, s, col, tin) => { const k = seg(T, tin, tin + 0.4); return k > 0 ? `<path d="M${1330 + x * 0.35},470 Q${1330 + x},480 ${1330 + x},${f(480 + 90 * k)}" fill="none" stroke="${col}" stroke-width="10" stroke-linecap="round" opacity="${k.toFixed(2)}"/>` + shown(T, 1330 + x, 630, tin + 0.2, end + 1, pillBox(280, 116, col) + LEX(s, 60, col)) : ''; };
    w += ex(-220, 'True', C.mint, W('c4-03', 1, 'true') - 0.2) + ex(220, 'False', RED, W('c4-03', 1, 'false') - 0.2);
    w += cap(T, 1330, 200, A('c4-03', 0) + 0.3, end + 1, 'Ask, then choose', C.lilac, 56);
    w += newWordBlock(T, 'CONDITION', ['a question that is', 'True or False'], W('c4-03', 2, 'condition') - 0.4, end + 1, 520);
    return w;
  });

  // ---------- c4-04 .. 09: one question ----------
  scene('If', 'c4-04', (T, end) => {
    const a4 = A('c4-04', 0), i4 = A('c4-04', 1), a5 = A('c4-05', 0), c5 = W('c4-05', 1, 'colon') - 0.2, s5 = W('c4-05', 2, 'four') - 0.2, a6 = A('c4-06', 0), a7 = A('c4-07', 0), a8 = A('c4-08', 0), g8 = A('c4-08', 1), a9 = A('c4-09', 0), f9 = A('c4-09', 1);
    const run1 = a7 - 0.1, run2 = a9 - 0.5, cold = T > a8 - 0.2, code = L.if(cold ? 5 : 11), pw = W('c4-04', 1, 'print') - 0.2;
    const lines = [cut(code[0], seg(T, a4 - 0.1, a4 + 0.6)), cut(code[1], seg(T, i4, i4 + 1.0)), cut(code[2], seg(T, pw, pw + 0.9))];
    const go = W('c4-07', 2, 'goes') - 0.2, pr = W('c4-07', 2, 'prints') - 0.1, py = 290;
    const bar = T > run2 ? stepSlot(T, [run2, run2 + 0.6], 0.3) : T > run1 ? stepSlot(T, [run1, run1 + 0.6, go], 0.3) : null;
    let w = desk(T, a4 - 0.6, { title: 'fridge.py', lines, bar, barK: Math.max(env(T, run1, a8 - 0.2, 0.15, 0.4), env(T, run2, end + 1, 0.15, 0.4)), press: press(T, run1) + press(T, run2),
      hi: [{ line: 0, a: 7, b: 8, col: C.amber, k: cold ? env(T, a8, run2, 0.2, 0.3) : 0 }],
      box: [{ line: 1, a: 11.15, b: 11.95, col: C.pink, k: pop(T, c5, 0.8) * (1 - seg(T, a7 - 0.4, a7)) }],
      rows: [{ s: 'Too warm', k: cold ? 0 : seg(T, pr, pr + 0.4), rng: [] }] }, 1, py);
    // four spaces: four small squares, then a bracket
    for (let i = 0; i < 4; i++) { const k = pop(T, s5 + i * 0.16, 0.7) * (1 - seg(T, a7 - 0.4, a7)); if (k > 0) w += put(PXL + PS * colX(i + 0.5), py + PS * (lineY(3, 2) - 13), Math.min(1.1, k), `<rect x="-10" y="-20" width="20" height="40" rx="6" fill="${C.mint}"/>`); }
    w += cap(T, PXL, 690, c5, s5, 'colon at the end', C.pink) + cap(T, PXL, 690, s5 + 0.1, W('c4-06', 0, 'indentation') - 0.3, '4 spaces', C.mint) + cap(T, PXL, 690, W('c4-06', 0, 'indentation') - 0.2, a7 - 0.1, '4 spaces = indentation', C.mint);
    const bk = env(T, A('c4-06', 1), a7 - 0.1, 0.3, 0.3); if (bk > 0) { const x = PXL + PS * colX(22.5), y1 = py + PS * (lineY(3, 1) - 13), y2 = py + PS * (lineY(3, 2) - 13); w += `<path d="M${x},${y1} H${x + 34} V${y2} H${x + 14}" fill="none" stroke="${C.mint}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity="${bk.toFixed(3)}"/>`; }
    // the road
    const y = 300, reach = pr - 0.1, dn = f9;
    const rd = road([{ y, q: 'temp > 8', res: 'Too warm', col: C.pink, k: pop(T, i4 + 0.3, 0.9), lit: env(T, reach, a8 - 0.2, 0.2, 0.3), dim: seg(T, dn, dn + 0.5), last: false }], 620, seg(T, i4 + 0.3, i4 + 1.0));
    const b1 = cold ? '' : ball(T, '11', [[run1 + 0.5, RX, BALL0], [go, RX, y], [reach, ...top(y)]], run1);
    const b2 = cold ? ball(T, '5', [[f9 - 0.2, RX, BALL0], [f9 + 0.7, RX, y], [f9 + 1.6, RX, 640]], a8 + 0.4) : '';
    w += withBall(T, cold ? f9 + 0.8 : go + 0.1, b1 + b2, rd);
    w += cap(T, 1540, 500, g8, a9 - 0.4, 'Make a guess', C.amber, 56) + cap(T, 1520, 640, f9 + 1.2, end + 1, 'Line skipped', C.lilac, 52);
    w += cap(T, PXL, 690, a9, end + 1, 'Nothing printed', C.lilac);
    return w;
  });

  // ---------- c4-10: else ----------
  scene('El', 'c4-10', (T, end) => {
    const a = A('c4-10', 0), e1 = W('c4-10', 1, 'else') - 0.2, m = A('c4-10', 2), base = L.if(5), y2 = 520, run = m + 0.3;
    const lines = [...base, cut(L.else[0], seg(T, e1, e1 + 0.3)), cut(L.else[1], seg(T, e1 + 0.4, e1 + 1.0))];
    let w = desk(T, a - 1.4, { title: 'fridge.py', lines, bar: T > run ? E.clamp(seg(T, run + 0.4, run + 0.7)) + 2 * seg(T, run + 0.9, run + 1.2) + seg(T, run + 1.4, run + 1.7) : null, barK: seg(T, run, run + 0.2), press: press(T, run), rows: [{ s: 'Safe', k: seg(T, run + 1.7, run + 2.0) }] }, 1, 290);
    const rd = road([{ y: 260, q: 'temp > 8', res: 'Too warm', col: C.pink, dim: seg(T, run + 1.0, run + 1.4) * 0.6 }, { y: y2, q: 'else', res: 'Safe', col: C.mint, k: pop(T, e1 + 0.3, 0.9), lit: seg(T, run + 1.8, run + 2.0) }], y2 - 60);
    w += withBall(T, run + 1.4, ball(T, '5', [[run, RX, BALL0], [run + 0.9, RX, 260], [run + 1.4, RX, y2], [run + 2.0, ...top(y2)]], a), rd);
    w += cap(T, 1440, 700, m, end + 1, 'in every other case', C.lilac, 50);
    return w;
  });

  // ---------- c4-11: frozen, and the program says Safe ----------
  scene('Fz', 'c4-11', (T, end) => {
    const a = A('c4-11', 0), v = A('c4-11', 1), p = A('c4-11', 2), t3 = W('c4-11', 0, 'minus') - 0.2, run = p - 0.4, k = seg(T, a, t3 + 0.4);
    let w = desk(T, a - 1.4, { title: 'fridge.py', lines: [...L.if(T > t3 ? -3 : 5), ...L.else], hi: [{ line: 0, a: 7, b: 9, col: C.cyan, k: env(T, t3, run, 0.2, 0.3) }], bar: T > run ? 4 : null, barK: seg(T, run, run + 0.2), press: press(T, run), rows: [{ s: 'Safe', k: seg(T, W('c4-11', 2, 'safe') - 0.2, W('c4-11', 2, 'safe') + 0.1) }] }, 1, 290);
    w += put(1410, 400, 1.08 * Math.min(1, pop(T, a - 0.5, 1.0)), fridge(T, { temp: `${Math.round(5 - 8 * k)} °C`, col: k > 0.5 ? C.cyan : C.mint, frost: seg(T, a + 0.8, t3 + 1.0) }));
    w += verdict(T, W('c4-11', 2, 'safe') + 0.5, false, 850, 617);
    return w;
  });

  // ---------- c4-12 .. 14: elif ----------
  scene('Ei', 'c4-12', (T, end) => {
    const a = A('c4-12', 0), e = W('c4-12', 1, 'write') - 0.1, sh = A('c4-12', 2), b = A('c4-13', 0), q1 = A('c4-13', 1), f1 = A('c4-13', 2), q2 = A('c4-13', 3), t2 = A('c4-13', 4), o2 = A('c4-13', 5), s = A('c4-14', 0), fw = A('c4-14', 2);
    const k = ease(seg(T, e - 0.6, e)), base = L.if(-3), run = b - 0.1, py = 312;
    const lines = [...base, cut(L.cold[0], seg(T, e, e + 0.7)), cut(L.cold[1], seg(T, e + 0.8, e + 1.5)), ...L.else];
    let w = desk(T, a - 1.4, { title: 'fridge.py', lines, slot: [0, 1, 2, 3, 4, 3 + 2 * k, 4 + 2 * k], lift: [0, 0, 0, 0, 0, 0, 0],
      bar: T > run ? seg(T, q1 - 0.2, q1) + 2 * seg(T, q2 - 0.3, q2) + seg(T, o2 - 0.2, o2) : null, barK: seg(T, run, run + 0.2), press: press(T, run), dim: [0, 0, 0, 0, 0, seg(T, s + 0.6, s + 1.1), seg(T, s + 0.6, s + 1.1)],
      hi: [{ line: 3, a: 0, b: 4, col: C.mint, k: env(T, sh, b, 0.3, 0.3) }], rows: [{ s: 'Too cold', k: seg(T, W('c4-13', 5, 'too') - 0.1, W('c4-13', 5, 'too') + 0.3) }] }, 1, py);
    const y1 = 260 - 70 * k, y2 = 390, y3 = 520 + 70 * k, dm = seg(T, s + 0.6, s + 1.1);
    const rd = road([{ y: y1, q: 'temp > 8', res: 'Too warm', col: C.pink, dim: 0.6 * seg(T, f1, f1 + 0.4) }, { y: y2, q: 'temp < 2', res: 'Too cold', col: C.cyan, k: pop(T, e + 0.4, 0.9), lit: seg(T, o2, o2 + 0.3) }, { y: y3, q: 'else', res: 'Safe', col: C.mint, dim: dm }], y3 - 60);
    w += withBall(T, t2 + 0.4, ball(T, '-3', [[q1, RX, BALL0 - 6], [f1, RX, y1], [q2 + 0.4, RX, y2], [t2 + 0.3, RX, y2], [o2 + 0.3, ...top(y2)]], b - 0.3), rd);
    w += cap(T, 1440, 725, sh, b - 0.1, 'elif = else if', C.mint, 50) + cap(T, 1440, 725, fw, end + 1, 'The first True wins', C.amber, 50);
    return w;
  });

  // ---------- c4-15 .. 17: the wrong order ----------
  scene('Wr', 'c4-15', (T, end) => {
    const a = A('c4-15', 0), r2 = A('c4-15', 2), ad = A('c4-15', 3), n = A('c4-16', 0), g = A('c4-16', 1), q = A('c4-16', 2), p = A('c4-17', 0), f1 = A('c4-17', 1), nv = A('c4-17', 2), hot = T > W('c4-16', 0, 'thirty') - 0.2, run = p - 0.4, k = ease(seg(T, ad - 0.2, ad + 0.4)), py = 312, tw = W('c4-17', 0, 'too');
    const lines = [...L.if(hot ? 30 : 5), cut(L.no[0], seg(T, ad + 0.4, ad + 1.2)), cut(L.no[1], seg(T, ad + 1.3, ad + 2.0)), ...L.else];
    let w = desk(T, a - 1.4, { title: 'fridge.py', lines, slot: [0, 1, 2, 3, 4, 3 + 2 * k, 4 + 2 * k], lift: [0, 0, 0, 0, 0, 0, 0], hi: [{ line: 0, a: 7, b: 9, col: RED, k: hot ? env(T, n, run, 0.2, 0.3) : 0 }, { line: 3, a: 5, b: 14, col: C.amber, k: env(T, nv, end + 1, 0.3, 0.3) }],
      bar: T > run ? stepSlot(T, [run, run + 0.4, run + 0.8], 0.25) : null, barK: seg(T, run, run + 0.2), press: press(T, run), dim: [0, 0, 0, 0, 0, 0.8 * seg(T, f1, f1 + 0.4), 0.8 * seg(T, f1, f1 + 0.4)], rows: [{ s: 'Too warm', k: seg(T, tw - 0.1, tw + 0.3) }] }, 1, py);
    w += verdict(T, tw + 0.7, false, 850, 668);
    const fo = env(T, n - 0.2, run - 0.1, 0.4, 0.4), op = 1 - fo;
    const y1 = 260 - 70 * k, y3 = 520 + 70 * k, dm = seg(T, f1, f1 + 0.5), pt = run + 0.9;
    const rd = road([{ y: y1, q: 'temp > 8', res: 'Too warm', col: C.pink, lit: seg(T, tw, tw + 0.3) }, { y: 390, q: 'temp > 25', res: 'Do not use', col: C.amber, k: pop(T, ad + 0.6, 0.9), dim: 0.7 * dm }, { y: y3, q: 'else', res: 'Safe', col: C.mint, dim: dm }], y3 - 60);
    if (op > 0) w += `<g opacity="${op.toFixed(3)}">${withBall(T, pt, ball(T, '30', [[run + 0.3, RX, BALL0 - 6], [pt, RX, y1], [tw, ...top(y1)]], run - 0.2), rd)}</g>`;
    if (fo > 0) { const ht = seg(T, n + 0.4, W('c4-16', 0, 'thirty')); w += `<g opacity="${fo.toFixed(3)}">${put(1410, 370, 1.0, fridge(T, { temp: `${Math.round(5 + 25 * ht)} °C`, col: ht > 0.3 ? RED : C.mint, heat: ht }))}</g>`; }
    w += cap(T, 1440, 725, r2, ad - 0.1, 'New rule: above 25, do not use', C.amber, 46) + cap(T, 1410, 745, q, run - 0.2, 'What will it print?', C.amber, 54) + cap(T, 1440, 725, nv, end + 1, 'Never reached', C.amber, 50);
    return w;
  });

  // ---------- c4-18: the right order ----------
  scene('Ri', 'c4-18', (T, end) => {
    const a = A('c4-18', 0), ch = A('c4-18', 1), rn = W('c4-18', 1, 'run') - 0.2, rt = A('c4-18', 2), k = ease(seg(T, ch, ch + 0.8)), sw = ch + 0.4, py = 312;
    const wrong = [...L.if(30), ...L.no, ...L.else], right = ['temp = 30', 'if temp > 25:', '    print("Do not use")', 'elif temp > 8:', '    print("Too warm")', ...L.else];
    const lf = env(T, ch - 0.1, ch + 1.0, 0.25, 0.3);
    let w = desk(T, a - 1.4, { title: 'fridge.py', lines: T < sw ? wrong : right, slot: T < sw ? [0, 1 + 2 * k, 2 + 2 * k, 3 - 2 * k, 4 - 2 * k, 5, 6] : [0, 3 - 2 * k, 4 - 2 * k, 1 + 2 * k, 2 + 2 * k, 5, 6], lift: [0, 0, 0, 0, 0, 0, 0], bar: T > rn ? stepSlot(T, [rn, rn + 0.4, rn + 0.8], 0.25) : null, barK: seg(T, rn, rn + 0.2), press: press(T, rn), hi: [{ line: T < sw ? 3 : 1, a: 0, b: T < sw ? 15 : 13, col: C.amber, k: lf }], rows: [{ s: 'Do not use', k: seg(T, rn + 1.2, rn + 1.6) }] }, 1, py);
    const dx = Math.sin(Math.PI * k), y1 = 190 + 200 * k, y2 = 390 - 200 * k, cs = [{ y: y1, q: 'temp > 8', res: 'Too warm', col: C.pink, dim: Math.max(0.7 * dx, 0.8 * seg(T, rn + 1.4, rn + 1.8)) }, { y: y2, q: 'temp > 25', res: 'Do not use', col: C.amber, lit: seg(T, rn + 1.3, rn + 1.5) }, { y: 590, q: 'else', res: 'Safe', col: C.mint, dim: 0.8 * seg(T, rn + 1.4, rn + 1.8) }];
    w += withBall(T, rn + 0.9, ball(T, '30', [[rn, RX, BALL0 - 6], [rn + 0.8, RX, 190], [rn + 1.3, ...top(190)]], a), road(cs, 530));
    w += verdict(T, rt, true, 850, 668) + cap(T, 1440, 725, W('c4-18', 0, 'strictest') - 0.3, end + 1, 'Strictest question first', C.mint, 50);
    return w;
  });

  // ---------- c4-19: exam note ----------
  scene('Ex', 'c4-19', (T) => K.examNote(T, 'if, elif, else', [['Order', 'checked from top to bottom', A('c4-19', 1)], ['First True', 'runs; the rest are skipped', A('c4-19', 2)], ['else', 'runs if nothing above is True', A('c4-19', 3)]], A('c4-19', 0) - 0.2, { x: -260 }));

  // ---------- c4-20: your turn (no answer shown) ----------
  scene('Yt', 'c4-20', (T, end) => {
    const s0 = A('c4-20', 0), s1 = A('c4-20', 1), s2 = A('c4-20', 2), q = A('c4-20', 3);
    let w = K.yourTurn(T, s0 - 0.1);
    [['if', C.pink], ['elif', C.amber], ['else', C.mint]].forEach(([n, col], i) => {
      const y = 280 + i * 150, on = i < 2 ? seg(T, s2 + 0.3 + i * 0.5, s2 + 0.6 + i * 0.5) * (1 - 0.7 * seg(T, s2 + 0.8 + i * 0.5, s2 + 1.1 + i * 0.5)) : 0;
      w += shown(T, 520, y, s1 + i * 0.25, end + 1, `${pillBox(640, 120, E.mix(col, '#FFFFFF', on))}${txt(-270, 20, n, 56, col, 800, MONO, 'start')}${txt(120, 24, i < 2 ? '? ? ?' : '', 66, '#FFFFFF', 800, 'Lexend')}`);
    });
    w += shown(T, 1400, 400, q, end + 1, `${pillBox(700, 250, C.mint)}${txt(-310, -66, 'OUTPUT', 34, C.mint, 800, 'Gabarito', 'start')}${txt(0, 66, '?', 150, C.amber, 800)}`);
    w += cap(T, 960, 720, W('c4-20', 2, 'first') - 0.2, end + 1, 'Find the first True', C.amber, 54);
    return w;
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['2-1/c4'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); add(W('c4-01', 1, 'warm') - 0.2, 'low', 0.3); add(W('c4-01', 2, 'freeze') - 0.2, 'low', 0.3); add(W('c4-02', 0, 'between'), 'pop', 0.3);
    add(W('c4-03', 1, 'true') - 0.1, 'pop', 0.3); add(W('c4-03', 1, 'false') - 0.1, 'pop', 0.3); add(W('c4-03', 2, 'condition') - 0.4, 'title', 0.35);
    add(A('c4-04', 1), 'key', 0.35); add(W('c4-04', 1, 'print') - 0.2, 'key', 0.35); add(W('c4-05', 1, 'colon') - 0.2, 'pop', 0.3); for (let i = 0; i < 4; i++) add(W('c4-05', 2, 'four') - 0.2 + i * 0.16, 'tick', 0.3);
    add(A('c4-07', 0) - 0.1, 'tap', 0.4); add(W('c4-07', 2, 'prints'), 'chime', 0.35); add(A('c4-09', 0) - 0.5, 'tap', 0.4); add(A('c4-09', 1) + 0.6, 'whoosh', 0.28, 0.9);
    add(W('c4-10', 1, 'else') - 0.2, 'key', 0.35); add(A('c4-10', 2) + 2.2, 'chime', 0.35);
    add(W('c4-11', 0, 'minus') - 0.2, 'low', 0.3); add(W('c4-11', 2, 'safe') + 0.5, 'low', 0.35);
    add(W('c4-12', 1, 'write'), 'key', 0.35); add(W('c4-12', 1, 'write') + 0.4, 'pop', 0.3); add(A('c4-13', 0) - 0.1, 'tap', 0.4); add(A('c4-13', 2), 'tick', 0.3); add(A('c4-13', 5), 'chime', 0.35);
    add(A('c4-15', 3) + 0.4, 'key', 0.35); add(W('c4-16', 0, 'fails') - 0.1, 'low', 0.35); add(A('c4-17', 0) - 0.4, 'tap', 0.4); add(W('c4-17', 0, 'too') + 0.7, 'low', 0.35);
    add(A('c4-18', 1), 'whoosh', 0.3, 0.9); add(W('c4-18', 1, 'run') - 0.2, 'tap', 0.4); add(A('c4-18', 2), 'chime', 0.4);
    add(A('c4-19', 0), 'paper', 0.35, 0.5); add(A('c4-20', 0), 'chime', 0.4);
    return o;
  } };
})();
