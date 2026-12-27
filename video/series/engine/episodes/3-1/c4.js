// Chapter 3.1 film "Lists: index and slice" (bite c4). Five boxes stay at the top of the screen for the whole film.
// An index stands at the left edge of its box, so a slice is two cuts with the scissors of chapter 1.6.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, codePanel, outPanelE, newWordBlock, rajPill, ease, cross, bigTick, scissors, arrow } = K;
  const V = [30, 45, 20, 60, 35], DAY = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], VC = [C.amber, C.pink, C.cyan, C.mint, C.lilac];
  const P = 210, BY = 200, bx = (i, x0 = 960) => x0 + (i - 2) * P, py = 610, oy = 700;
  const box = (s, col, g = 0, w = 164) => `<rect x="${-w / 2 + 6}" y="-56" width="${w}" height="132" rx="24" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="-66" width="${w}" height="132" rx="24" fill="${E.mix('#1C1852', col, 0.2 + 0.7 * g)}" stroke="${col}" stroke-width="${f(5 + 3 * g)}"/>${txt(0, 24, s, 72, E.mix('#FFFFFF', '#14113F', g > 0.5 ? 1 : 0), 800, MONO)}`;
  // the row. o: y, sc, day(i), num(i), edge 0..1 (index moves to the left edge), pick(i), dim(i), tray (0..1), ink(i), gap(i)
  function row(T, o = {}) {
    const y = o.y ?? BY, sc = o.sc ?? 1, e = o.edge || 0; let s = '';
    if (o.tray > 0) s += `<g opacity="${o.tray.toFixed(3)}"><rect x="${960 - 2.5 * P * sc - 26}" y="${y - 96 * sc}" width="${5 * P * sc + 52}" height="${192 * sc}" rx="34" fill="#14113F" opacity="0.75"/><rect x="${960 - 2.5 * P * sc - 26}" y="${y - 96 * sc}" width="${5 * P * sc + 52}" height="${192 * sc}" rx="34" fill="none" stroke="#8B87F5" stroke-width="5"/>${put(960 - 2.5 * P * sc - 138, y, 1, `<rect x="-88" y="-44" width="176" height="88" rx="22" fill="#8B87F5"/>${txt(0, 18, 'sold', 52, '#14113F', 800, MONO)}`)}</g>`;
    for (let i = 0; i < 5; i++) {
      const k = o.ink ? o.ink(i) : 1, g = o.pick ? E.clamp(o.pick(i)) : 0, d = o.dim ? E.clamp(o.dim(i)) : 0, x = 960 + (i - 2) * P * sc;
      if (k <= 0) continue;
      s += `<g opacity="${(1 - 0.6 * d).toFixed(3)}">${put(x, y - 12 * g, Math.min(1.08, k) * sc, box(String(V[i]), VC[i], g))}</g>`;
      const dy = o.day ? o.day(i) : 0; if (dy > 0) s += `<g opacity="${E.clamp(dy).toFixed(3)}">${txt(x, y - 118 * sc, DAY[i], 40, VC[i], 700, 'Lexend')}</g>`;
      const n = o.num ? o.num(i) : 0;
      if (n > 0) { const xe = x - (P / 2) * sc * e; s += (e > 0 ? `<path d="M${f(xe)},${y - 84} V${y + 100}" stroke="${C.amber}" stroke-width="5" stroke-dasharray="4 12" stroke-linecap="round" opacity="${(0.8 * e).toFixed(3)}"/>` : '') + put(xe, y + 138, Math.min(1.12, n), `<circle r="32" fill="${E.mix('#2B2470', C.amber, g)}" stroke="${C.amber}" stroke-width="4"/>${txt(0, 15, String(i), 42, g > 0.5 ? '#14113F' : C.amber, 800, MONO)}`); }
    }
    return s;
  }
  // the scissors cut at the left edge of box i
  function snip(T, i, t0, tout) {
    const x = bx(i) - P / 2, k = seg(T, t0, t0 + 0.8), out = 1 - seg(T, tout - 0.3, tout); if (T < t0 - 0.4 || out <= 0) return '';
    return `<g opacity="${(Math.min(1, seg(T, t0 - 0.4, t0 - 0.1)) * out).toFixed(3)}"><path d="M${x},${BY - 88} V${f(BY - 88 + 196 * k)}" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/>${put(x, BY - 116 + 26 * k, 0.8, scissors(k < 1 ? 6 + 16 * Math.abs(Math.cos(k * Math.PI * 2.5)) : 8))}</g>`;
  }
  // the new list that comes out: copies of boxes a..b-1 fly down and stand between brackets
  function piece(T, a, b, t0, tout) {
    const n = b - a, sc = 0.72, p = 138, cx = 1410, cy = 500, o = seg(T, t0, t0 + 0.2) * (1 - seg(T, tout - 0.3, tout)); if (o <= 0) return '';
    let s = ''; const br = seg(T, t0 + 0.8, t0 + 1.1), wd = n * p / 2 + 24;
    for (let j = 0; j < n; j++) { const k = ease(seg(T, t0 + j * 0.12, t0 + 0.8 + j * 0.12)), x = bx(a + j) + (cx + (j - (n - 1) / 2) * p - bx(a + j)) * k, y = BY + (cy - BY) * k; s += put(x, y, 1 + (sc - 1) * k, box(String(V[a + j]), VC[a + j], 1)); }
    return `<g opacity="${o.toFixed(3)}">${s}<g opacity="${br.toFixed(3)}">${txt(cx - wd, cy + 34, '[', 110, '#FFFFFF', 800, MONO)}${txt(cx + wd, cy + 34, ']', 110, '#FFFFFF', 800, MONO)}</g></g>`;
  }

  // ---------- c4-01 .. 03: many numbers, one list ----------
  scene('Mn', 'c4-01', (T, end) => {
    const a = A('c4-01', 0), d = A('c4-01', 1), m = A('c4-02', 0), y = A('c4-02', 1), b = A('c4-02', 2), l = A('c4-03', 0), l2 = A('c4-03', 1), od = W('c4-03', 1, 'order') - 0.2, un = W('c4-03', 1, 'name') - 0.3, up = ease(seg(T, l - 0.7, l));
    let w = row(T, { y: 380 - 180 * up, tray: seg(T, un, un + 0.4), ink: (i) => pop(T, d + i * 0.3, 0.9), day: (i) => seg(T, d + i * 0.3 + 0.1, d + i * 0.3 + 0.4) * (1 - 0) }) + shown(T, 960, 640, 0.6, m - 0.1, rajPill);
    const N = ['mon = 30', 'tue = 45', 'wed = 20', 'thu = 60', 'fri = 35'], fd = 1 - seg(T, l - 0.6, l - 0.2);
    if (T > m && fd > 0) { w += `<g opacity="${fd.toFixed(3)}">`; for (let i = 0; i < 5; i++) w += put(bx(i), 560, 0.62 * Math.min(1, pop(T, m + 0.4 + i * 0.2, 0.9)), `${pillBox(310, 100, VC[i])}${txt(0, 16, N[i], 46, '#FFFFFF', 700, MONO)}`);
      for (let i = 0; i < 27; i++) { const t0 = y + 0.5 + i * 0.05; w += put(120 + (i % 9) * 210, 640 + Math.floor(i / 9) * 62, 0.5 * Math.min(1, pop(T, t0, 0.8)), `${pillBox(330, 96, '#4A44A8')}${txt(0, 16, `day${i + 6} = ?`, 44, C.lilac, 700, MONO)}`); }
      w += put(960, 690, 1.7 * Math.min(1.1, pop(T, b, 0.9)), cross(1)) + '</g>'; }
    w += `<g transform="translate(0 46)">${newWordBlock(T, 'LIST', ['many values, in order, in one variable'], l, end + 1, 960)}</g>`;
    return w;
  }, { first: true });

  // ---------- c4-04 .. 08: brackets, index ----------
  const L0 = 'sold = [30, 45, 20, 60, 35]';
  scene('Ix', 'c4-04', (T, end) => {
    const a = A('c4-04', 0), sq = W('c4-04', 0, 'square'), cm = W('c4-04', 0, 'comma'), i0 = A('c4-05', 0), i1 = A('c4-05', 1), i3 = A('c4-05', 3), z = W('c4-05', 3, 'zero') - 0.3, f0 = A('c4-06', 0), wz = W('c4-06', 0, 'zero') - 0.3, p0 = A('c4-06', 1), g = A('c4-07', 0), gu = A('c4-07', 1), s2 = A('c4-08', 0), be = A('c4-08', 1);
    const l3 = T < g ? cut('print(sold[0])', seg(T, wz - 0.4, wz + 0.8)) : 'print(sold[2])', cg = (i) => ({ line: 0, a: i, b: i + 1, col: C.cyan, k: env(T, cm, i0, 0.2, 0.3) });
    let w = put(480, py, 0.9 * Math.min(1, pop(T, a - 0.8, 1)), codePanel(T, { title: 'sales.py', lines: [cut(L0, seg(T, a, a + 2)), '', l3], bar: T > p0 - 0.4 ? 2 : null, barK: env(T, p0 - 0.4, g, 0.15, 0.3) + env(T, s2 - 0.4, end + 1, 0.15, 0.3), press: press(T, p0 - 0.4) + press(T, s2 - 0.4), hi: [{ line: 0, a: 7, b: 8, col: C.pink, k: env(T, sq, i0, 0.2, 0.3) }, { line: 0, a: 26, b: 27, col: C.pink, k: env(T, sq, i0, 0.2, 0.3) }, cg(10), cg(14), cg(18), cg(22), { line: 2, a: 11, b: 12, col: C.amber, k: env(T, g, s2, 0.2, 0.3) }] }))
      + put(1410, oy, 0.9 * Math.min(1, pop(T, a - 0.6, 1)), outPanelE(T, [T < g ? { s: '30', k: seg(T, p0, p0 + 0.3) } : { s: '20', k: seg(T, s2, s2 + 0.3) }], 1, 0));
    const cnt = [0, 1, 2].map((i) => be + 0.2 + i * 0.35);
    w += row(T, { tray: 1, day: () => 1 - seg(T, i0 - 0.2, i0 + 0.2), num: (i) => pop(T, z + i * 0.3, 0.9), pick: (i) => (i === 0 ? env(T, p0 - 0.3, g, 0.2, 0.3) : i === 2 ? seg(T, s2 - 0.2, s2 + 0.1) : 0) + (T > be && i < 2 ? env(T, cnt[i], cnt[i] + 0.4, 0.1, 0.2) : 0) });
    w += cap(T, 1410, 500, i1, f0 - 0.1, 'index = place number', C.amber, 50) + cap(T, 1410, 500, p0, g - 0.1, 'index 0: the first value', C.amber, 46) + cap(T, 1410, 500, gu, s2 - 0.1, 'Make a guess', C.amber, 56) + cap(T, 1410, 500, s2 + 0.1, end + 1, 'index 2: the third box', C.cyan, 48);
    return w;
  });

  // ---------- c4-09 .. 17: the slice ----------
  scene('Sl', 'c4-09', (T, end) => {
    const o1 = A('c4-09', 1), o2 = A('c4-09', 2), r = A('c4-10', 0), sm = A('c4-10', 1), ts = A('c4-10', 2), wr = A('c4-10', 3), st = W('c4-10', 3, 'start') - 0.3, co = W('c4-10', 3, 'colon') - 0.3, sp = W('c4-10', 3, 'stop') - 0.3;
    const th = A('c4-11', 0), le = A('c4-11', 1), k1 = W('c4-11', 2, 'start') - 0.6, k2 = W('c4-11', 2, 'stop') - 0.6, ou = A('c4-12', 0), nl = W('c4-12', 0, 'new') - 0.2, lk = A('c4-13', 0), no = A('c4-13', 1), cb = A('c4-13', 2), so = A('c4-13', 3), qk = A('c4-14', 0), sb = A('c4-14', 1);
    const br = A('c4-15', 0), nn = A('c4-15', 1), pr = A('c4-15', 2), cy = A('c4-15', 3), op = A('c4-16', 0), ns = A('c4-16', 1), nst = A('c4-17', 0), go = W('c4-17', 0, 'end') - 0.5;
    const body = T < co ? cut('1', seg(T, st, st + 0.1)) : T < sp ? '1:' : '1:4';
    const l3 = T < ts ? 'print(sold[2])' : T < br ? `print(sold[${T < st ? ' ' : body}])` : T < op ? 'print(sold)' : T < nst ? 'print(sold[:2])' : 'print(sold[3:])';
    const outs = [[nl, br, '[45, 20, 60]'], [pr, op, '[30, 45, 20, 60, 35]'], [ns + 1.4, nst, '[30, 45]'], [go, end + 9, '[60, 35]']], cur = outs.find(([t0, t1]) => T >= t0 && T < t1);
    const runs = [ou, pr - 0.4, ns + 0.9, go - 0.4];
    let w = put(480, py, 0.9, codePanel(T, { title: 'sales.py', lines: [L0, '', l3], bar: T > ou ? 2 : null, barK: env(T, ou, lk, 0.15, 0.3) + env(T, pr - 0.4, op, 0.15, 0.3) + env(T, ns + 0.9, nst, 0.15, 0.3) + env(T, go - 0.4, end + 9, 0.15, 0.3), press: runs.reduce((q, t) => q + press(T, t), 0), hi: [{ line: 2, a: 11, b: 12, col: C.amber, k: env(T, st, th, 0.2, 0.3) + env(T, k1, k1 + 1, 0.2, 0.2) }, { line: 2, a: 13, b: 14, col: C.pink, k: env(T, sp, th, 0.2, 0.3) + env(T, k2, k2 + 1.2, 0.2, 0.2) }] }))
      + put(1410, oy, 0.9, outPanelE(T, [cur ? { s: cur[2], k: seg(T, cur[0], cur[0] + 0.3) } : { s: '', k: 0 }], 1, 0));
    const ed = seg(T, le, le + 0.7), inn = (i, a, b, t0, t1) => (i >= a && i < b ? env(T, t0, t1, 0.25, 0.3) : 0), out = (i, a, b, t0, t1) => (i < a || i >= b ? env(T, t0, t1, 0.25, 0.3) : 0);
    w += row(T, { tray: 1, num: () => 1, edge: ed, pick: (i) => inn(i, 1, 4, o1 + 0.2, r) + inn(i, 1, 4, ou, br - 0.2) + inn(i, 0, 5, pr, op - 0.2) + inn(i, 0, 2, ns + 1.0, nst - 0.2) + inn(i, 3, 5, nst + 0.6, end + 9), dim: (i) => out(i, 1, 4, ou, br - 0.2) * (i === 4 && T > no && T < qk ? 0 : 1) + out(i, 0, 2, ns + 1.0, nst - 0.2) + out(i, 3, 5, nst + 0.6, end + 9) });
    w += snip(T, 1, k1, br - 0.2) + snip(T, 4, k2, br - 0.2) + snip(T, 2, W('c4-16', 1, 'begins') - 0.7, nst - 0.1) + snip(T, 3, nst + 0.3, end + 9);
    w += piece(T, 1, 4, ou, cy < T ? op - 0.2 : op - 0.2) + piece(T, 0, 2, ns + 1.4, nst - 0.1) + piece(T, 3, 5, go, end + 9);
    if (T > no && T < qk) w += put(bx(4), BY, 1.1 * Math.min(1.1, pop(T, no, 0.9)), cross(1));
    w += cap(T, 1410, 500, o2, r - 0.1, 'How do we take a part?', C.cyan, 48) + cap(T, 1410, 500, ts, th - 0.1, 'slice = [start : stop]', C.amber, 48) + cap(T, 1410, 500, le, ou - 0.4, 'index = left edge of the box', C.amber, 42);
    const Y2 = 855; w += shown(T, 1190, Y2, so + 0.1, br - 0.1, `${pillBox(400, 92, C.mint)}${txt(-36, 16, 'start: in', 46, C.mint, 800, 'Lexend')}${put(142, 0, 0.62, bigTick(1))}`) + shown(T, 1630, Y2, W('c4-13', 3, 'stop') - 0.2, br - 0.1, `${pillBox(400, 92, RED)}${txt(-36, 16, 'stop: out', 46, RED, 800, 'Lexend')}${put(142, 0, 0.62, cross(1))}`);
    w += cap(T, 480, 840, sb, br - 0.1, '4 - 1 = 3 values', C.cyan, 52) + cap(T, 480, 840, cy, op - 0.1, 'A slice is only a copy', C.mint, 48) + cap(T, 480, 840, ns, nst - 0.1, 'no start: from the first', C.pink, 46) + cap(T, 480, 840, nst, end + 1, 'no stop: to the end', C.pink, 48);
    return w;
  });

  // ---------- c4-18: exam note ----------
  scene('Ex', 'c4-18', (T) => K.examNote(T, 'list index and slice', [['First index', '0', A('c4-18', 1)], ['Start', 'is in the slice', A('c4-18', 2)], ['Stop', 'is not in the slice', A('c4-18', 3)], ['The list', 'does not change', A('c4-18', 4)]], A('c4-18', 0) - 0.2, { x: -200 }));

  // ---------- c4-19: your turn (no answer shown) ----------
  scene('Yt', 'c4-19', (T, end) => {
    const s0 = A('c4-19', 0), a = A('c4-19', 1), ix = A('c4-19', 2), dc = A('c4-19', 3), q = A('c4-19', 4); let w = K.yourTurn(T, s0 - 0.1);
    for (let i = 0; i < 5; i++) w += put(bx(i), 400, Math.min(1, pop(T, a + i * 0.12, 0.9)), box('?', VC[i])) + put(bx(i) - P / 2, 550, Math.min(1.1, pop(T, ix + i * 0.18, 0.9)), `<circle r="32" fill="#2B2470" stroke="${C.amber}" stroke-width="4"/>${txt(0, 15, '?', 42, C.amber, 800, MONO)}`);
    const sw = Math.sin((T - dc) * 1.6), x = bx(2) + sw * 1.5 * P; if (T > dc) w += put(x, 292, 0.85 * Math.min(1, pop(T, dc, 0.9)), scissors(6 + 14 * Math.abs(Math.sin(T * 5))));
    return w + cap(T, 960, 690, q, end + 1, 'Which values are between the cuts?', C.pink, 52);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['3-1/c4'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.2, 'bell', 0.35); for (let i = 0; i < 5; i++) add(A('c4-01', 1) + i * 0.3, 'pop', 0.25); add(A('c4-02', 1) + 0.5, 'tick', 0.25); add(A('c4-02', 2), 'pop', 0.3); add(A('c4-03', 0), 'title', 0.35);
    add(A('c4-04', 0), 'key', 0.35); add(A('c4-04', 0) + 1, 'key', 0.3); for (let i = 0; i < 5; i++) add(W('c4-05', 3, 'zero') - 0.3 + i * 0.3, 'tick', 0.25); add(A('c4-06', 1) - 0.4, 'tap', 0.4); add(A('c4-06', 1), 'chime', 0.3); add(A('c4-08', 0), 'chime', 0.35);
    add(W('c4-10', 3, 'start') - 0.3, 'key', 0.35); add(W('c4-10', 3, 'stop') - 0.3, 'key', 0.35); add(W('c4-11', 2, 'start') - 0.5, 'shutter', 0.4); add(W('c4-11', 2, 'stop') - 0.5, 'shutter', 0.4); add(A('c4-12', 0), 'whoosh', 0.3, 0.7); add(W('c4-12', 0, 'new'), 'chime', 0.35);
    add(A('c4-13', 1), 'low', 0.3); add(A('c4-14', 1), 'pop', 0.3); add(A('c4-15', 2), 'chime', 0.3); add(W('c4-16', 1, 'begins') - 0.6, 'shutter', 0.4); add(A('c4-16', 1) + 1.4, 'chime', 0.3); add(A('c4-17', 0) + 0.4, 'shutter', 0.4); add(W('c4-17', 0, 'end') - 0.5, 'chime', 0.3);
    add(A('c4-18', 0), 'paper', 0.35, 0.5); add(A('c4-19', 0), 'chime', 0.4);
    return o;
  } };
})();
