// Chapter 2.2 film "Nested if: which else belongs to which if?" (bite c2). Prescriptions at the counter of Campus Pharmacy.
// The second question lives in a room that opens only when the first answer is True; coloured guides join each else to its if.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, desk, newWordBlock, rajPill, stepSlot, colX, lineY, ease, ball, verdict, qCard, resTag, dots, arrow, pillBox, chip } = K;
  const IN = C.cyan, OUT = C.pink;
  const PS2 = 0.78, PX2 = 400, CW9 = 9;

  // ---------- pictures ----------
  const medBox = (col, rx) => `<rect x="-112" y="-82" width="236" height="180" rx="16" fill="#05041A" opacity="0.35"/><rect x="-120" y="-92" width="236" height="180" rx="16" fill="#FFFDF6"/><path d="M-120,-76 Q-120,-92 -104,-92 H100 Q116,-92 116,-76 V-40 H-120 Z" fill="${col}"/>${rx ? txt(0, 46, 'Rx', 76, '#C0392B', 800, 'Lexend') : `<rect x="-60" y="-6" width="116" height="56" rx="28" fill="${col}" opacity="0.8"/><path d="M-2,-6 V50" stroke="#FFFDF6" stroke-width="6"/>`}`;
  const slip = `<rect x="-62" y="-84" width="132" height="176" rx="8" fill="#05041A" opacity="0.3"/><rect x="-70" y="-92" width="132" height="176" rx="8" fill="#FFFDF6"/>${txt(-46, -40, 'Rx', 44, '#C0392B', 800, 'Lexend', 'start')}${[0, 1, 2, 3].map((i) => `<rect x="-48" y="${-18 + i * 24}" width="${[88, 70, 84, 46][i]}" height="9" rx="4" fill="#B9C3DA"/>`).join('')}`;
  // the map. o: room 0..1 (glow), open, lit: 'sell'|'ask'|'none', dimRoom, dimOut, kq2, kr (results), wrong (else moved inside)
  const Q1 = [985, 170], Q2 = [1560, 200], R1 = [1385, 470], R2 = [1735, 470], RO = [985, 620];
  function map(o) {
    const L = o.lit || {}, dr = E.clamp(o.dimRoom || 0);
    let s = '';
    if (o.kroom > 0) s += `<g opacity="${(1 - 0.72 * dr).toFixed(3)}">${put(1560, 330, Math.min(1.03, o.kroom), `<rect x="-332" y="-268" width="680" height="560" rx="40" fill="#05041A" opacity="0.35"/><rect x="-340" y="-280" width="680" height="560" rx="40" fill="#1A1652" stroke="${IN}" stroke-width="${f(5 + 6 * (o.room || 0))}"/>${txt(-300, -222, 'inside', 34, IN, 700, 'Lexend', 'start')}`)}
      ${o.kq2 > 0 ? put(...Q2, Math.min(1.08, o.kq2), qCard('has_rx ?', IN, 340)) : ''}${o.kr1 > 0 ? arrow(1490, 262, 1420, 404, C.mint) + txt(1405, 340, 'True', 32, C.mint, 800, 'Lexend') + put(...R1, Math.min(1.08, o.kr1), resTag('Sell it', C.mint, L.sell, 300)) : ''}${o.kr2 > 0 ? arrow(1630, 262, 1700, 404, C.lilac) + txt(1718, 340, 'False', 32, C.lilac, 800, 'Lexend') + put(...R2, Math.min(1.08, o.kr2), resTag(o.r2 || 'Ask for Rx', o.c2 || C.amber, L.ask, 300, o.s2 || 46)) : ''}</g>`;
    if (o.kq1 > 0) s += `${o.kroom > 0 ? arrow(Q1[0] + 148, Q1[1], 1212, Q1[1], C.mint) : ''}${put(...Q1, Math.min(1.08, o.kq1), qCard('needs_rx ?', OUT, 288).replace('font-size="50"', 'font-size="42"'))}`;
    if (o.kroom > 0) s += txt(1170, Q1[1] - 34, 'True', 30, C.mint, 800, 'Lexend');
    if (o.ko > 0) s += dots(Q1[0] - 60, Q1[1] + 74, RO[0] - 60, RO[1] - 66) + txt(Q1[0] - 36, 440, 'False', 32, C.lilac, 800, 'Lexend', 'start') + `<g opacity="${(1 - 0.72 * E.clamp(o.dimOut || 0)).toFixed(3)}">${put(RO[0], RO[1], Math.min(1.06, o.ko), resTag('No Rx needed', OUT, L.none, 330, 44))}</g>`;
    return s;
  }
  // a coloured guide that joins an else (line b) to its if (line a) at column col
  const guide = (n, py, a, b, col, c, k, px = PX2, ps = PS2) => { if (k <= 0) return ''; const x = px + ps * colX(col + 0.5), y0 = py + ps * (lineY(n, a) + 12), y1 = py + ps * (lineY(n, b) - 42), e = E.clamp(k); return `<path d="M${f(x)},${f(y0)} V${f(y0 + (y1 - y0) * e)}" stroke="${c}" stroke-width="8" stroke-linecap="round"/>`; };
  const band = (n, py, a, b, c0, c, k) => (k > 0 ? `<rect x="${f(PX2 + PS2 * colX(c0) - 1)}" y="${f(py + PS2 * (lineY(n, a) - 46))}" width="${f(PS2 * 4 * 42 * 0.602 - 4)}" height="${f(PS2 * ((b - a) * 72 + 62))}" rx="10" fill="${c}" opacity="${(0.32 * E.clamp(k)).toFixed(3)}"/>${txt(PX2 + PS2 * colX(c0 + 2) - 2, py + PS2 * (lineY(n, b) + 62), '4', 34, c, 800, MONO, 'middle', E.clamp(k))}` : '');
  const L = ['needs_rx = True', 'has_rx = False', 'if needs_rx:', '    if has_rx:', '        print("Sell it")', '    else:', '        print("Ask for Rx")', 'else:', '    print("No Rx needed")'];
  const PY9 = 318;

  // ---------- c2-01, 02: the counter and the first question ----------
  scene('Ct', 'c2-01', (T, end) => {
    const s1 = A('c2-01', 1), s2 = A('c2-01', 2), b = A('c2-02', 0), q = A('c2-02', 1), n = A('c2-02', 2);
    let w = put(520, 660, Math.min(1, pop(T, 0.1, 1.0)), `<rect x="-400" y="0" width="800" height="150" rx="18" fill="#7A4E26"/><rect x="-420" y="-24" width="840" height="36" rx="14" fill="#C98F55"/>${txt(0, 98, 'CAMPUS PHARMACY', 48, '#FFE9C7', 800)}`);
    w += shown(T, 330, 540, s1, end + 1, put(0, 0, 1.0, medBox('#FF8A8A', true))) + shown(T, 710, 540, s2, end + 1, put(0, 0, 1.0, medBox(C.cyan, false)));
    w += cap(T, 310, 370, s1 + 0.6, end + 1, 'prescription', '#FF9F9F', 34) + cap(T, 740, 370, s2 + 0.4, end + 1, 'no prescription', C.cyan, 34);
    w += shown(T, 520, 220, W('c2-01', 0, 'raj') - 0.2, end + 1, rajPill);
    w += shown(T, 1440, 250, q, end + 1, qCard('Needs a prescription?', OUT, 760)) + (T > n ? arrow(1440, 326, 1440, 456, C.lilac, seg(T, n, n + 0.4)) + txt(1470, 400, 'No', 40, C.lilac, 800, 'Lexend', 'start') : '') + shown(T, 1440, 530, n + 0.4, end + 1, resTag('Give it', C.mint, seg(T, W('c2-02', 2, 'gives') - 0.1, W('c2-02', 2, 'gives') + 0.2), 420, 54));
    return w;
  }, { first: true });

  // ---------- c2-03, 04: the second question lives inside ----------
  scene('Ro', 'c2-03', (T, end) => {
    const a = A('c2-03', 0), q = A('c2-03', 1), i = A('c2-04', 1), nw = W('c2-04', 3, 'nested') - 0.3;
    let w = put(400, 250, Math.min(1, pop(T, a - 0.6, 1.0)), qCard('Needs a prescription?', OUT, 700)) + arrow(400, 326, 400, 400, C.mint, seg(T, a + 0.4, a + 0.8)) + txt(430, 376, 'Yes', 40, C.mint, 800, 'Lexend', 'start');
    const g = env(T, i - 0.1, nw, 0.4, 0.5), k = Math.min(1.03, pop(T, a + 0.7, 1.0));
    w += put(520, 560, k, `<rect x="-392" y="-136" width="800" height="290" rx="40" fill="#05041A" opacity="0.35"/><rect x="-400" y="-148" width="800" height="290" rx="40" fill="#1A1652" stroke="${IN}" stroke-width="${f(5 + 8 * g)}"/>${txt(-360, -92, 'inside', 36, IN, 700, 'Lexend', 'start')}`);
    w += shown(T, 480, 570, q, end + 1, qCard('Does the customer have one?', IN, 660).replace('font-size="50"', 'font-size="38"')) + put(850, 440, 0.8 * Math.min(1.1, pop(T, W('c2-03', 1, 'have') - 0.1, 0.9)), slip, 6);
    w += newWordBlock(T, 'NESTED IF', ['an if inside another if'], nw, end + 1, 1450);
    w += cap(T, 1450, 420, W('c2-04', 2, 'only') - 0.2, nw - 0.3, 'Asked only after a yes', C.mint, 50);
    return w;
  });

  // ---------- c2-05 .. 12: the program, its two else lines, and two runs ----------
  scene('Pg', 'c2-05', (T, end) => {
    const a5 = A('c2-05', 0), f1 = A('c2-05', 2), f2 = W('c2-05', 2, 'customer') - 0.2, a6 = A('c2-06', 0), m6 = A('c2-06', 1), a7 = A('c2-07', 0), m7 = A('c2-07', 1), a8 = A('c2-08', 0), e8 = A('c2-08', 1), b8 = A('c2-08', 2), a9 = A('c2-09', 0), b9 = A('c2-09', 1), p9 = A('c2-09', 2);
    const r1 = A('c2-10', 0) - 0.1, t1 = A('c2-10', 1), t2 = A('c2-10', 2), o1 = A('c2-10', 3), a11 = A('c2-11', 0), n11 = A('c2-11', 1), g11 = A('c2-11', 2), a12 = A('c2-12', 0), sk = A('c2-12', 1), oe = W('c2-12', 1, 'outer') - 0.2, r2 = a12 - 0.5;
    const two = T > n11, ty = (s, t0, d = 0.6) => cut(s, seg(T, t0, t0 + d));
    const lines = [two ? 'needs_rx = False' : ty(L[0], f1 - 0.1), ty(L[1], f2, 0.7), ty(L[2], a6), ty(L[3], a7), ty(L[4], m7 - 0.2, 0.8), ty(L[5], e8 - 0.1, 0.4), ty(L[6], e8 + 0.5, 1.0), ty(L[7], a9 - 0.1, 0.4), ty(L[8], a9 + 0.5, 1.0)];
    const bar = T > r2 ? 7 * 0 + stepSlot(T, [r2, r2 + 0.4, a12], 0.25) + 6 * seg(T, oe, oe + 0.6) : T > r1 ? stepSlot(T, [r1, r1 + 0.35, r1 + 0.7, t2 - 0.4], 0.25) + 2 * seg(T, t2 + 0.6, t2 + 1.0) + seg(T, o1, o1 + 0.3) : null;
    const dimIn = T > r2 ? 0.8 * seg(T, sk, sk + 0.5) : 0;
    let w = desk(T, a5 - 0.4, { ps: PS2, px: PX2, title: 'counter.py', lines, bar, barK: Math.max(env(T, r1, a11, 0.15, 0.4), env(T, r2, end + 1, 0.15, 0.3)), press: press(T, r1) + press(T, r2), dim: [0, 0, 0, dimIn, dimIn, dimIn, dimIn, 0, 0],
      hi: [{ line: 0, a: 11, b: two ? 16 : 15, col: OUT, k: Math.max(env(T, f1 + 0.4, a6, 0.2, 0.3), env(T, n11, r2, 0.2, 0.3)) }, { line: 1, a: 9, b: 14, col: IN, k: env(T, f2 + 0.6, a6, 0.2, 0.3) }],
      rows: [two ? { s: 'No Rx needed', k: seg(T, oe + 0.6, oe + 1.0) } : { s: 'Ask for Rx', k: seg(T, W('c2-10', 3, 'ask') - 0.2, W('c2-10', 3, 'ask') + 0.2), op: 1 - seg(T, a11, a11 + 0.3) }] }, 1, PY9);
    w += band(9, PY9, 3, 4, 0, OUT, env(T, m6, a8, 0.3, 0.3)) + band(9, PY9, 4, 4, 4, IN, env(T, W('c2-07', 1, 'four') - 0.2, a8, 0.3, 0.3));
    const gk = 1 - seg(T, r1 - 0.4, r1);
    w += `<g opacity="${gk.toFixed(3)}">${guide(9, PY9, 3, 5, 4, IN, seg(T, b8, b8 + 0.7))}${guide(9, PY9, 2, 7, 0, OUT, seg(T, b9, b9 + 0.8))}</g>`;
    // the map on the right grows with the code
    const m = { kq1: pop(T, a6 + 0.3, 0.9), kroom: pop(T, m6, 1.0), kq2: pop(T, a7 + 0.4, 0.9), kr1: pop(T, m7 + 0.4, 0.9), kr2: pop(T, e8 + 0.8, 0.9), ko: pop(T, a9 + 0.8, 0.9), room: env(T, m6, a7, 0.3, 0.3) + env(T, b8, a9, 0.3, 0.3), dimRoom: T > r2 ? seg(T, sk, sk + 0.5) : 0, dimOut: T < a11 ? seg(T, t1 - 1.0, t1 - 0.5) * (T > r1 ? 1 : 0) : 0, lit: { ask: env(T, o1 + 0.2, a11, 0.2, 0.3), none: T > r2 ? seg(T, oe + 0.5, oe + 0.8) : 0 } };
    const kk = 1 - seg(T, a11 - 0.1, a11 + 0.3);
    const b1 = T < a11 + 0.3 ? `<g opacity="${kk.toFixed(3)}">${ball(T, 'Rx', [[r1 + 0.4, Q1[0] - 60, 60], [r1 + 1.1, Q1[0] - 60, Q1[1] - 46], [W('c2-10', 1, 'inside') + 0.3, 1410, Q2[1]], [t2 + 0.7, 1560, Q2[1] - 60], [o1 + 0.3, R2[0] + 140, R2[1] - 50]].map(([t, x, y], i) => [t, i === 1 ? x + 60 : x, y]), r1)}</g>` : '';
    const b2 = T > n11 ? ball(T, 'OK', [[r2 + 0.5, Q1[0] - 60, 60], [sk - 0.3, Q1[0] - 60, Q1[1]], [oe, Q1[0] - 60, 400], [oe + 0.6, RO[0] + 160, RO[1] - 50]], n11 + 0.2, C.mint, 40) : '';
    const under = T > r2 && T < sk + 0.2;
    w += under ? b2 + map(m) : map(m) + b1 + b2;
    w += shown(T, 1330, 330, f1 - 0.4, a6 - 0.1, put(-230, 0, 1.3, medBox('#FF8A8A', true)) + put(230, 0, 1.4, `<g opacity="0.45">${slip}</g>`)) + verdict(T, f1 + 0.6, true, 1230, 210, 1.15 * (T < a6 ? 1 : 0)) + verdict(T, f2 + 0.6, false, 1660, 210, 1.15 * (T < a6 ? 1 : 0)) + cap(T, 1330, 580, a5 + 0.4, a6 - 0.1, 'rx = prescription', C.lilac, 50);
    w += cap(T, 1450, 745, b8, a9 - 0.1, 'belongs to the inner if', IN, 46) + cap(T, 1450, 745, b9, p9 - 0.1, 'belongs to the outer if', OUT, 46) + cap(T, 1450, 745, p9, r1 - 0.1, 'same indentation = a pair', C.amber, 46);
    w += cap(T, 1450, 745, g11, r2, 'Make a guess', C.amber, 52) + cap(T, 1450, 745, A('c2-12', 2), end + 1, 'Second question: never asked', C.lilac, 44);
    return w;
  });

  // ---------- c2-13 .. 17: four small spaces ----------
  scene('Sp', 'c2-13', (T, end) => {
    const a = A('c2-13', 0), h = A('c2-13', 1), one = A('c2-13', 2), sh = W('c2-14', 0, 'pushes') - 0.1, ne = A('c2-14', 2), f0 = A('c2-15', 0), rd = A('c2-15', 1), q = A('c2-15', 2), run = A('c2-16', 0) - 0.4, o = W('c2-16', 0, 'prescription') - 0.5, wr = A('c2-16', 1), b = A('c2-17', 0), fo = A('c2-17', 1);
    const k = ease(seg(T, sh, sh + 0.9)), py = 312, ps = 0.86, px = 440, dx = k * 4 * 42 * 0.602, n = 7;
    const S0 = ['needs_rx = True', 'has_rx = False', 'if needs_rx:', '    if has_rx:', '        print("Sell it")', 'else:', '    print("No Rx needed")'];
    const lines = k < 1 ? S0 : [...S0.slice(0, 5), '    else:', '        print("No Rx needed")'];
    let w = desk(T, h - 0.5, { ps, px, title: 'counter.py', lines, lift: k > 0 && k < 1 ? [0, 0, 0, 0, 0, 0, 0] : undefined, bar: T > run ? stepSlot(T, [run, run + 0.25, run + 0.5, run + 0.75], 0.2) + 3 * seg(T, run + 1.0, run + 1.4) : null, barK: seg(T, run, run + 0.2), press: press(T, run),
      hi: [{ line: 0, a: 11, b: 15, col: OUT, k: env(T, f0, run, 0.3, 0.3) }, { line: 1, a: 9, b: 14, col: IN, k: env(T, W('c2-15', 0, 'customer') - 0.2, run, 0.3, 0.3) }],
      dim: [0, 0, 0, 0, 0, k > 0 && k < 1 ? 1.42 : 0, k > 0 && k < 1 ? 1.42 : 0], rows: [{ s: 'No Rx needed', k: seg(T, o, o + 0.4) }] }, 1, py);
    // while they slide, the last two lines are drawn on their own
    if (k > 0 && k < 1) w += [5, 6].map((i) => `<g transform="translate(${f(px + ps * dx)} ${py}) scale(${ps})"><text x="${f(colX(0))}" y="${f(lineY(n, i))}" font-family="${MONO}" font-weight="600" font-size="42" xml:space="preserve">${K.spans(S0[i])}</text></g>`).join('');
    w += guide(n, py, 2, 5, 0, OUT, seg(T, one, one + 0.7) * (k > 0 ? 0 : 1), px, ps) + guide(n, py, 3, 5, 4, IN, Math.max(seg(T, b, b + 0.7), 0), px, ps);
    // right: the picture of which if the else is joined to
    const pairY = 400, tie = (yy, col, lab, sub, on) => `<g opacity="${(0.35 + 0.65 * on).toFixed(3)}">${put(1400, yy, 1 + 0.04 * on, `${pillBox(760, 150, col)}${txt(-330, 20, lab, 54, col, 800, MONO, 'start')}${txt(330, 20, sub, 44, on > 0.5 ? C.amber : '#8B87F5', 800, 'Lexend', 'end')}`)}</g>`;
    const sw = seg(T, sh + 0.5, sh + 0.9), kf = seg(T, h, h + 0.5) * (1 - seg(T, f0 - 0.3, f0)) + seg(T, b - 0.3, b + 0.1);
    if (kf > 0) w += `<g opacity="${E.clamp(kf).toFixed(3)}">${txt(1400, 120, 'The else belongs to', 52, '#E0E4FF', 800, 'Lexend')}${tie(250, OUT, 'if needs_rx:', T > one ? (sw < 0.5 ? 'else' : '') : '', 1 - sw)}${tie(440, IN, 'if has_rx:', sw > 0.5 ? 'else' : '', sw)}</g>`;
    w += cap(T, 1400, 640, W('c2-14', 0, 'four') - 0.2, ne - 0.1, '4 spaces to the right', C.amber, 50) + cap(T, 1400, 640, ne, f0 - 0.2, 'No error message', C.lilac, 50);
    const fk = f0 - 0.1; w += shown(T, 1400, 320, fk, b - 0.4, put(-200, 0, 1.5, medBox('#FF8A8A', true)) + put(230, 0, 1.6, `<g opacity="0.45">${slip}</g>`)) + (T < b - 0.4 ? verdict(T, f0 + 0.8, true, 1340, 170) + verdict(T, W('c2-15', 0, 'none') - 0.1, false, 1760, 170) : '');
    w += cap(T, 1400, 620, q, run, 'What will it print?', C.amber, 54) + cap(T, 1400, 620, wr, b - 0.3, 'Wrong, and dangerous', RED, 54) + cap(T, 1400, 640, fo, end + 1, 'Python follows the spaces', C.amber, 50);
    w += verdict(T, wr - 0.1, false, 800, 645);
    return w;
  });

  // ---------- c2-18: exam note ----------
  scene('Ex', 'c2-18', (T) => K.examNote(T, 'nested if', [['Nested if', 'an if inside another if', A('c2-18', 1)], ['Each level', '4 more spaces', A('c2-18', 2)], ['else', 'pairs with the if above it', A('c2-18', 3), MONO]].map((r, i) => (i === 2 ? ['else', 'joins the if it lines up with', r[2]] : r)), A('c2-18', 0) - 0.2, { x: -240 }));

  // ---------- c2-19: your turn (no answer shown) ----------
  scene('Yt', 'c2-19', (T, end) => {
    const s0 = A('c2-19', 0), s1 = A('c2-19', 1), up = W('c2-19', 1, 'up') - 0.6, q = A('c2-19', 2);
    let w = K.yourTurn(T, s0 - 0.1);
    [['if', 0], ['if', 1], ['else', 1], ['else', 0]].forEach(([n, lv], i) => { const el = n === 'else'; w += shown(T, 560 + lv * 180, 260 + i * 130, s0 + 0.5 + i * 0.2, end + 1, `${pillBox(420, 104, el ? C.amber : C.lilac)}${txt(-160, 20, n, 58, el ? C.amber : C.lilac, 800, MONO, 'start')}${txt(130, 24, el ? '?' : '', 66, '#FFFFFF', 800, 'Lexend')}`); });
    const y = 60 * seg(T, up, up + 0.7), b = 0.5 + 0.5 * Math.sin(T * 3);
    w += shown(T, 1360, 420, up, end + 1, `<path d="M0,${f(110)} V${f(-110 - 10 * b)} M-50,${f(-56 - 10 * b)} L0,${f(-112 - 10 * b)} L50,${f(-56 - 10 * b)}" fill="none" stroke="${C.mint}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>`);
    w += cap(T, 1360, 640, q, end + 1, 'Which if does it meet?', C.amber, 54);
    return w;
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['2-2/c2'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); add(A('c2-01', 1), 'pop', 0.3); add(A('c2-01', 2), 'pop', 0.3); add(A('c2-02', 1), 'pop', 0.3); add(W('c2-02', 2, 'gives'), 'chime', 0.3);
    add(A('c2-03', 0) + 0.7, 'whoosh', 0.28, 0.8); add(A('c2-03', 1), 'pop', 0.3); add(W('c2-04', 3, 'nested') - 0.3, 'title', 0.35);
    for (const [b, i] of [['c2-05', 2], ['c2-06', 0], ['c2-07', 0], ['c2-08', 1], ['c2-09', 0]]) add(A(b, i), 'key', 0.35);
    add(A('c2-06', 1), 'pop', 0.3); add(A('c2-08', 2), 'chalk', 0.3, 0.7); add(A('c2-09', 1), 'chalk', 0.3, 0.7);
    add(A('c2-10', 0) - 0.1, 'tap', 0.4); add(A('c2-10', 2), 'tick', 0.3); add(A('c2-10', 3) + 0.2, 'chime', 0.35);
    add(A('c2-12', 0) - 0.5, 'tap', 0.4); add(W('c2-12', 1, 'outer') + 0.4, 'chime', 0.35);
    add(W('c2-14', 0, 'pushes'), 'whoosh', 0.3, 0.9); add(A('c2-16', 0) - 0.4, 'tap', 0.4); add(A('c2-16', 1), 'low', 0.4); add(A('c2-17', 0), 'chalk', 0.3, 0.7);
    add(A('c2-18', 0), 'paper', 0.35, 0.5); add(A('c2-19', 0), 'chime', 0.4);
    return o;
  } };
})();
