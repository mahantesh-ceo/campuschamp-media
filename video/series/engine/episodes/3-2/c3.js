// Chapter 3.2 film "Dictionaries: find it by name" (bite c3). The price list is a cabinet: every drawer has a label (the
// key) and something inside (the value). Python looks for the label, never for a place number.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, newWordBlock, rajPill, ease, cross, bigTick, arrow } = K;
  const COL = { Soap: C.cyan, Gel: C.pink, Mask: C.amber, Balm: C.mint }, CX = 1420, DW = 700, DH = 128, DP = 146, PX = 400, SC = 0.78;
  const chip = (s, col, w = 210) => `<rect x="${-w / 2 + 4}" y="-38" width="${w}" height="86" rx="20" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="-44" width="${w}" height="86" rx="20" fill="${col}"/>${txt(0, 20, s, 58, '#14113F', 800, MONO)}`;
  // one drawer: the label on the left, a door on the right that opens (o 0..1) and shows what is inside
  const drawer = (label, val, o = 0, lit = 0, col) => { const c = col || COL[label] || C.lilac, dw = 270, k = Math.max(0.05, 1 - o); return `<rect x="${-DW / 2 + 6}" y="${-DH / 2 + 8}" width="${DW}" height="${DH}" rx="24" fill="#05041A" opacity="0.35"/><rect x="${-DW / 2}" y="${-DH / 2}" width="${DW}" height="${DH}" rx="24" fill="${E.mix('#2B2470', c, 0.35 * lit)}" stroke="${E.mix('#6E67E0', c, lit)}" stroke-width="${f(5 + 3 * lit)}"/>`
    + `<rect x="${-DW / 2 + 26}" y="-42" width="330" height="84" rx="14" fill="#FFFDF6"/><rect x="${-DW / 2 + 26}" y="-42" width="16" height="84" rx="8" fill="${c}"/>${txt(-DW / 2 + 200, 20, label, 56, '#2B2470', 800, MONO)}`
    + `<rect x="${DW / 2 - dw - 26}" y="-48" width="${dw}" height="96" rx="16" fill="#0A0920"/>${val !== '' ? put(DW / 2 - dw / 2 - 26, 0, 0.95, chip(val, c)) : ''}`
    + (o < 1 ? `<g transform="translate(${DW / 2 - 26} 0) scale(${f(k)} 1)"><rect x="${-dw}" y="-48" width="${dw}" height="96" rx="16" fill="#6E62F5" stroke="#A9A5FF" stroke-width="4"/><circle cx="${-dw + 40}" cy="0" r="14" fill="#E0E4FF"/></g>` : ''); };
  const dy = (i, n) => 330 + (i - (n - 1) / 2) * DP;
  // a cabinet: rows [{label,val,k,o,lit,x,y}]
  const cab = (rows, cx = CX, n = rows.length) => rows.map((d, i) => (d.k > 0 ? put(cx, d.y ?? dy(i, n), Math.min(1.04, d.k), drawer(d.label, d.val, d.o || 0, d.lit || 0)) : '')).join('');
  const oc = (T, a, b) => ease(seg(T, a, a + 0.5)) * (1 - ease(seg(T, b, b + 0.4)));

  // ---------- c3-01, 02: a list knows only place numbers ----------
  scene('Li', 'c3-01', (T, end) => {
    const q = A('c3-01', 0), l = A('c3-01', 1), n = A('c3-02', 0), wh = A('c3-02', 1), rm = A('c3-02', 2), hu = A('c3-02', 3), V = [40, 85, 10], mv = ease(seg(T, l - 0.6, l));
    let w = shown(T, 960, 180, q + 0.2, end + 1, `<path d="M-60,60 L-110,130 L20,62 Z" fill="#FFFDF6"/><rect x="-470" y="-74" width="940" height="140" rx="50" fill="#FFFDF6"/>${txt(0, 18, 'How much is the hand gel?', 58, '#2B2470', 800, 'Lexend')}`);
    for (let i = 0; i < 3; i++) { const x = 960 + (i - 1) * 260, k = pop(T, l + 0.4 + i * 0.25, 0.9);
      if (k > 0) w += put(x, 440, Math.min(1.05, k), `<rect x="-100" y="-76" width="200" height="152" rx="28" fill="#1C1852" stroke="#8B87F5" stroke-width="6"/>${txt(0, 30, String(V[i]), 84, '#FFFFFF', 800, MONO)}`);
      if (T > n) w += put(x, 562, Math.min(1.1, pop(T, W('c3-02', 0, 'place') + i * 0.25, 0.9)), `<circle r="34" fill="#2B2470" stroke="${C.amber}" stroke-width="4"/>${txt(0, 16, String(i), 46, C.amber, 800, MONO)}`);
      if (T > wh) w += put(x + 92, 366, Math.min(1.1, pop(T, wh + 0.2 + i * 0.15, 0.9)), `<circle r="36" fill="${RED}"/>${txt(0, 18, '?', 52, '#FFFFFF', 800)}`); }
    w += shown(T, 330, 420, 0.5, hu - 0.2, rajPill);
    if (T > hu) for (let i = 0; i < 40; i++) { const c = i % 20, row = Math.floor(i / 20), t0 = hu + 0.5 + i * 0.04; w += put(70 + c * 94, 670 + row * 92, 0.42 * Math.min(1, pop(T, t0, 0.8)), `<rect x="-94" y="-76" width="188" height="152" rx="28" fill="#1C1852" stroke="#6E67E0" stroke-width="8"/>${txt(0, 30, String((i * 37 + 15) % 90 + 10), 84, C.lilac, 800, MONO)}`); }
    return w;
  }, { first: true });

  // ---------- c3-03, 04: labels on drawers ----------
  scene('La', 'c3-03', (T, end) => {
    const lb = A('c3-03', 1), rd = W('c3-03', 2, 'read'), op = W('c3-03', 2, 'open'), pr = W('c3-03', 2, 'price'), nw = A('c3-04', 0), ky = A('c3-04', 1), va = A('c3-04', 2), mv = ease(seg(T, nw - 0.5, nw + 0.2)), cx = 960 - 500 * mv;
    const R = [['Soap', '40'], ['Gel', '85'], ['Mask', '10']], see = seg(T, rd, rd + 0.4);
    let w = ''; const fade = 1 - 0.8 * seg(T, ky - 0.3, ky + 0.2);
    R.forEach(([label, val], i) => { w += `<g opacity="${(i === 1 ? 1 : fade).toFixed(3)}">${put(cx, dy(i, 3), Math.min(1.04, pop(T, A('c3-03', 0) + i * 0.15, 0.9)), drawer(T > lb + 0.3 + i * 0.3 ? label : '', val, i === 1 ? ease(seg(T, op, op + 0.6)) : 0, i === 1 ? see : 0, COL[label]))}</g>`; });
    if (T > nw) w += `<g transform="translate(0 -60)">${newWordBlock(T, 'DICTIONARY', ['finds a value by its name'], nw, end + 1, 1380)}</g>`;
    const kp = pop(T, W('c3-04', 1, 'key') - 0.2, 0.9), vp = pop(T, W('c3-04', 2, 'value') - 0.2, 0.9);
    if (T > ky) w += `<circle cx="${cx - 150}" cy="330" r="0"/><rect x="${cx - 332}" y="280" width="346" height="100" rx="20" fill="none" stroke="${C.cyan}" stroke-width="7" opacity="${seg(T, ky, ky + 0.3).toFixed(3)}"/>` + put(cx - 170, 650, Math.min(1.05, kp), `${pillBox(280, 104, C.cyan)}${txt(0, 20, 'key', 60, C.cyan, 800, 'Lexend')}`) + (kp > 0 ? arrow(cx - 170, 590, cx - 170, 392, C.cyan, seg(T, W('c3-04', 1, 'key'), W('c3-04', 1, 'key') + 0.4)) : '');
    if (T > va) w += `<rect x="${cx + 48}" y="272" width="282" height="116" rx="20" fill="none" stroke="${C.amber}" stroke-width="7" opacity="${seg(T, va, va + 0.3).toFixed(3)}"/>` + put(cx + 190, 650, Math.min(1.05, vp), `${pillBox(300, 104, C.amber)}${txt(0, 20, 'value', 60, C.amber, 800, 'Lexend')}`) + (vp > 0 ? arrow(cx + 190, 590, cx + 190, 400, C.amber, seg(T, W('c3-04', 2, 'value'), W('c3-04', 2, 'value') + 0.4)) : '');
    return w;
  });

  // ---------- c3-05 .. 14: code and cabinet ----------
  const D0 = ['price = {', '    "Soap": 40,', '    "Gel": 85,', '    "Mask": 10', '}'];
  scene('Co', 'c3-05', (T, end) => {
    const a = A('c3-05', 0), cu = W('c3-05', 0, 'curly') - 0.2, k1 = A('c3-05', 1), fk = W('c3-05', 1, 'key') - 0.2, fc = W('c3-05', 1, 'colon') - 0.2, fv = W('c3-05', 1, 'value') - 0.2, ap = A('c3-05', 2);
    const nk = W('c3-06', 2, 'key') - 0.6, lk0 = A('c3-07', 0), fo = W('c3-07', 0, 'finds'), oo = W('c3-07', 0, 'opens'), r1 = A('c3-07', 1);
    const m0 = A('c3-08', 0), mk = A('c3-08', 1), mv = W('c3-08', 1, 'value') - 0.5, gu = A('c3-09', 0), g1 = A('c3-09', 1), g2 = A('c3-09', 2), an = A('c3-10', 0), on = A('c3-10', 1), r2 = A('c3-10', 2);
    const b0 = A('c3-11', 0), b1 = A('c3-11', 1), b2 = A('c3-11', 2), no = A('c3-12', 0), ma = A('c3-12', 1), r3 = A('c3-12', 2);
    const e0 = A('c3-13', 0), e1 = A('c3-13', 1), e2 = A('c3-13', 2), x0 = A('c3-14', 0), x1 = A('c3-14', 1), df = A('c3-14', 2), ex = A('c3-14', 3);
    const L = [cut(D0[0], seg(T, a + 0.4, cu + 0.6)), T < fk ? '' : cut('    "Soap"', seg(T, fk, fk + 0.6)) + (T > fc ? ':' : '') + (T > fv ? ' ' + cut('40', seg(T, fv, fv + 0.3)) : '') + (T > ap + 0.4 ? ',' : ''), cut(D0[2], seg(T, ap + 0.9, ap + 1.5)), cut(D0[3], seg(T, ap + 1.5, ap + 2.1)), T > cu + 0.4 ? '}' : ''];
    let ex3 = [];
    if (T < m0) ex3 = [T < nk ? '' : cut('print(price["Gel"])', seg(T, nk, nk + 1.2))];
    else if (T < b0) ex3 = [T < mk ? '' : T < mv ? cut('price["Mask"] = ', seg(T, mk, mk + 1.2)) : 'price["Mask"] = 15', T > gu ? cut('print(price["Mask"])', seg(T, gu, gu + 0.8)) : ''];
    else if (T < e0) ex3 = ['price["Mask"] = 15', T < b2 ? '' : cut('price["Balm"] = 60', seg(T, b2, b2 + 1.2)), T < ma ? '' : cut('print(len(price))', seg(T, ma, ma + 0.9))];
    else ex3 = ['price["Mask"] = 15', 'price["Balm"] = 60', cut('print(price["gel"])', seg(T, e1, e1 + 1.2))];
    const lines = L.concat(ex3); while (lines.length < 8) lines.push('');
    const runs = [[lk0, 5, m0], [an, 5, b0], [no, 6, e0], [x0 - 0.4, 7, end + 1]], rr = runs.find(([t0, , t1]) => T >= t0 && T < t1); let bar = rr ? rr[1] : null; if (rr === runs[1] && T > r2 - 0.2) bar = 6; if (rr === runs[2] && T > r3 - 0.2) bar = 7;
    const out = [[r1, m0, '85'], [r2 + 0.3, b0, '15'], [r3 + 0.2, e0, '4']].find(([t0, t1]) => T >= t0 && T < t1), er = T > x1 ? seg(T, x1, x1 + 0.3) : 0;
    let w = desk(T, a - 0.8, { px: PX, ps: SC, title: 'price.py', lines, bar, barK: rr ? env(T, rr[0], rr[2], 0.15, 0.3) : 0, press: runs.reduce((q, [t]) => q + press(T, t), 0), hi: [{ line: 1, a: 4, b: 10, col: C.cyan, k: env(T, fk, ap, 0.2, 0.3) }, { line: 1, a: 12, b: 14, col: C.amber, k: env(T, fv, ap, 0.2, 0.3) }, { line: 5, a: 12, b: 17, col: C.pink, k: env(T, nk + 0.8, lk0, 0.2, 0.3) }, { line: 7, a: 13, b: 14, col: RED, k: env(T, df, end + 1, 0.2, 0.3) }], rows: [er > 0 ? { s: '', k: 0 } : out ? { s: out[2], k: seg(T, out[0], out[0] + 0.3) } : { s: '', k: 0 }], red: er, err: er, errText: "KeyError: 'gel'" }, 1, 300);
    // the cabinet
    const four = ease(seg(T, ma, ma + 0.7)), n = 3 + four, Y = (i) => 330 + (i - (n - 1) / 2) * DP;
    const scan = (i, t0, t1) => env(T, t0 + (t1 - t0) * i / 3, t0 + (t1 - t0) * (i + 1) / 3, 0.1, 0.15);
    const oS = 0, sG = seg(T, fo, fo + 0.2) * (1 - seg(T, m0 - 0.2, m0)), oG = oc(T, oo, m0 - 0.4), sM = env(T, mk + 0.5, b0, 0.2, 0.3), oM = oc(T, an, b0 - 0.2);
    const swap = seg(T, an + 0.7, an + 1.3), mval = T < an + 0.9 ? '10' : '15';
    const born = (i) => pop(T, i === 0 ? fk : ap + 0.6 + i * 0.6 - 0.3, 0.9);
    const rows = [{ label: 'Soap', val: '40', k: born(0), o: oS, lit: scan(0, lk0, fo + 0.3) + scan(0, no, no + 1.5) + scan(0, x0 - 0.3, x1), y: Y(0) }, { label: 'Gel', val: '85', k: born(1), o: oG, lit: Math.max(sG, scan(1, no, no + 1.5) + scan(1, x0 - 0.3, x1), env(T, df, end + 1, 0.2, 0.3)), y: Y(1) }, { label: 'Mask', val: mval, k: born(2), o: oM, lit: Math.max(sM, scan(2, no, no + 1.5) + scan(2, x0 - 0.3, x1)), y: Y(2) }, { label: 'Balm', val: '60', k: T > ma ? pop(T, ma, 1) : 0, o: oc(T, ma + 0.7, e0 - 0.4), lit: env(T, ma, e0, 0.2, 0.3), y: Y(3) }];
    w += cab(rows);
    if (swap > 0 && swap < 1) w += put(CX + 190 + 160 * swap, Y(2) - 160 * swap, 1 - 0.5 * swap, chip('10', '#C9D3E6'));
    const BY = 800, cp = (t0, t1, s, col, z = 50, x = CX) => cap(T, x, BY - (n > 3.5 ? 0 : 70), t0, t1, s, col, z);
    w += cp(ap + 0.2, A('c3-06', 0) - 0.1, 'key : value ,', C.cyan, 54) + cp(A('c3-06', 1), lk0 - 0.1, 'no place number, the key', C.pink, 46) + cp(oo, m0 - 0.1, 'found by its name', C.mint, 50);
    if (T > g1 && T < an) w += shown(T, CX - 190, 680, g1, an - 0.1, `${pillBox(350, 130, C.amber)}${txt(0, -8, 'a second', 40, '#FFFFFF', 800, 'Lexend')}${txt(0, 40, 'drawer?', 40, '#FFFFFF', 800, 'Lexend')}`) + shown(T, CX + 190, 680, g2, an - 0.1, `${pillBox(350, 130, C.amber)}${txt(0, -8, 'a new', 40, '#FFFFFF', 800, 'Lexend')}${txt(0, 40, 'price?', 40, '#FFFFFF', 800, 'Lexend')}`);
    w += cp(on, b0 - 0.1, 'each key only once', C.amber, 50) + cp(b1 + 0.2, no - 0.1, 'a new key: Balm', C.mint, 50) + cp(r3, e0 - 0.1, '4 drawers', C.mint, 54) + cp(e2, x0 - 0.1, 'Make a guess', C.amber, 56);
    if (T > df) w += shown(T, CX, 812, df, ex - 0.1, `${pillBox(620, 110, RED)}${txt(-150, 22, 'gel', 62, '#FFB3B3', 800, MONO)}${txt(0, 20, 'is not', 40, '#E0E4FF', 700, 'Lexend')}${txt(150, 22, 'Gel', 62, C.pink, 800, MONO)}`);
    return w + cap(T, CX, 812, ex, end + 1, 'match the key exactly', C.mint, 50);
  });

  // ---------- c3-15: list or dictionary? ----------
  scene('Wh', 'c3-15', (T, end) => {
    const l = A('c3-15', 1), d = A('c3-15', 2);
    const lb = [30, 45, 20].map((v, i) => put(-190 + i * 190, -20, 0.9, `<rect x="-88" y="-66" width="176" height="132" rx="24" fill="#1C1852" stroke="${C.cyan}" stroke-width="6"/>${txt(0, 26, String(v), 74, '#FFFFFF', 800, MONO)}${txt(0, 128, String(i), 48, C.amber, 800, MONO)}`)).join('');
    return shown(T, 510, 370, l - 0.2, end + 1, `${pillBox(780, 580, C.cyan)}${txt(0, -190, 'List', 78, C.cyan, 800, 'Lexend')}${lb}${txt(0, 236, 'the order matters', 48, '#E0E4FF', 800, 'Lexend')}`)
      + shown(T, 1410, 370, d - 0.2, end + 1, `${pillBox(780, 580, C.pink)}${txt(0, -190, 'Dictionary', 78, C.pink, 800, 'Lexend')}${put(0, -76, 0.86, drawer('Soap', '40', 1, 0))}${put(0, 62, 0.86, drawer('Gel', '85', 1, 0))}${txt(0, 236, 'find it by name', 48, '#E0E4FF', 800, 'Lexend')}`);
  });

  // ---------- c3-16: exam note ----------
  scene('Ex', 'c3-16', (T) => K.examNote(T, 'dictionary', [['{ key : value }', 'a pair in curly braces', A('c3-16', 1)], ['An old key', 'changes the value', A('c3-16', 2)], ['A new key', 'adds a pair', A('c3-16', 3)], ['A wrong key', 'KeyError', A('c3-16', 3) + 1.2]], A('c3-16', 0) - 0.2, { x: -80 }));

  // ---------- c3-17: your turn (no answer shown) ----------
  scene('Yt', 'c3-17', (T, end) => {
    const s0 = A('c3-17', 0), a = A('c3-17', 1), k = W('c3-17', 1, 'key') - 0.2, rd = A('c3-17', 2), q = A('c3-17', 3); let w = K.yourTurn(T, s0 - 0.1);
    for (let i = 0; i < 3; i++) w += put(1240, 300 + i * 134, 0.86 * Math.min(1, pop(T, a + i * 0.2, 0.9)), drawer('?', '?', 0, env(T, rd + i * 0.35, rd + i * 0.35 + 0.4, 0.1, 0.2), [C.cyan, C.pink, C.amber][i]));
    w += shown(T, 440, 420, k, end + 1, `${pillBox(420, 130, C.pink)}${txt(0, 26, '[ "?" ]', 70, C.pink, 800, MONO)}`) + arrow(670, 420, 890, 420, C.pink, seg(T, k + 0.3, k + 0.8));
    return w + cap(T, 960, 730, q, end + 1, 'Which drawer opens? What is inside?', C.amber, 50);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['3-2/c3'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); for (let i = 0; i < 3; i++) add(A('c3-01', 1) + 0.4 + i * 0.25, 'pop', 0.25); add(A('c3-02', 1) + 0.2, 'low', 0.3); add(A('c3-02', 3) + 0.5, 'tick', 0.25); for (let i = 0; i < 3; i++) add(A('c3-03', 1) + 0.3 + i * 0.3, 'tap', 0.3); add(W('c3-03', 2, 'open'), 'whoosh', 0.25, 0.5); add(A('c3-04', 0), 'title', 0.35);
    for (const [b, i] of [['c3-05', 0], ['c3-05', 1], ['c3-05', 2], ['c3-06', 2], ['c3-08', 1], ['c3-11', 2], ['c3-12', 1], ['c3-13', 1]]) add(A(b, i) + 0.3, 'key', 0.35);
    add(A('c3-07', 0), 'tap', 0.4); add(W('c3-07', 0, 'opens'), 'whoosh', 0.25, 0.5); add(A('c3-07', 1), 'chime', 0.35); add(A('c3-10', 0), 'tap', 0.4); add(A('c3-10', 0) + 0.7, 'whoosh', 0.25, 0.5); add(A('c3-10', 2) + 0.3, 'chime', 0.3); add(A('c3-12', 1), 'pop', 0.4); add(A('c3-12', 2) + 0.2, 'chime', 0.3); add(A('c3-14', 1), 'low', 0.4);
    add(A('c3-15', 1), 'pop', 0.3); add(A('c3-15', 2), 'pop', 0.3); add(A('c3-16', 0), 'paper', 0.35, 0.5); add(A('c3-17', 0), 'chime', 0.4);
    return o;
  } };
})();
