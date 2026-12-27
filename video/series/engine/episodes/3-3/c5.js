// Chapter 3.3 film "Counting with a dictionary" (bite c5). Blood bags stand in a row; a tally sheet becomes a cabinet of
// drawers. In every round the old count goes to the box "old", gets one more, and goes back into the drawer.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, ease, cross, arrow, fly, spans } = K;
  const G = ['O', 'B', 'O', 'A', 'O'], GC = { O: C.pink, B: C.cyan, A: C.amber }, PX = 400, SC = 0.78, CX = 1190, OX = 1660, py = 282;
  const chip = (s, col, w = 130) => `<rect x="${-w / 2 + 4}" y="-40" width="${w}" height="90" rx="22" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="-46" width="${w}" height="90" rx="22" fill="${col}"/>${txt(0, 22, s, 62, '#14113F', 800, MONO)}`;
  const bag = (g, lit = 0) => `<path d="M0,-92 V-70" stroke="#C9D3E6" stroke-width="10" stroke-linecap="round"/><rect x="-62" y="-72" width="124" height="156" rx="30" fill="#05041A" opacity="0.3" transform="translate(6 8)"/><rect x="-62" y="-72" width="124" height="156" rx="30" fill="#E5394F" stroke="${E.mix('#FF8A9A', '#FFFFFF', lit)}" stroke-width="${f(5 + 5 * lit)}"/><path d="M-62,-30 H62" stroke="#FF8A9A" stroke-width="4" opacity="0.7"/><path d="M-20,84 V106 M20,84 V106" stroke="#E5394F" stroke-width="10" stroke-linecap="round"/><rect x="-42" y="-22" width="84" height="84" rx="16" fill="#FFFDF6"/>${txt(0, 42, g, 64, '#B3123A', 800, 'Lexend')}`;
  const bags = (T, y, s, x0, dx, o = {}) => G.map((g, i) => { const k = o.ink ? o.ink(i) : 1, l = o.lit ? E.clamp(o.lit(i)) : 0, d = o.dim ? E.clamp(o.dim(i)) : 0; return k > 0 ? `<g opacity="${(1 - 0.6 * d).toFixed(3)}">${put(x0 + i * dx, y - 10 * l, Math.min(1.05, k) * s, bag(g, l))}${l > 0.2 && o.tag ? put(x0 + i * dx + 62 * s, y - 88 * s, 0.9 * l, `<circle r="30" fill="${C.amber}"/>${txt(0, 13, 'g', 42, '#14113F', 800, MONO)}`) : ''}</g>` : ''; }).join('');
  const tally = (n, x0 = 0, col = '#14113F') => Array.from({ length: Math.ceil(n) }, (_, i) => `<path d="M${x0 + i * 34},-34 l-6,${f(68 * Math.min(1, n - i))}" stroke="${col}" stroke-width="10" stroke-linecap="round"/>`).join('');
  // a drawer: the group on the label, the count in the window
  const DW = 520, drawer = (g, n, lit = 0) => { const c = GC[g] || C.lilac; return `<rect x="${-DW / 2 + 6}" y="-54" width="${DW}" height="124" rx="24" fill="#05041A" opacity="0.35"/><rect x="${-DW / 2}" y="-62" width="${DW}" height="124" rx="24" fill="${E.mix('#2B2470', c, 0.35 * lit)}" stroke="${E.mix('#6E67E0', c, lit)}" stroke-width="${f(5 + 3 * lit)}"/><rect x="${-DW / 2 + 24}" y="-40" width="230" height="80" rx="14" fill="#FFFDF6"/><rect x="${-DW / 2 + 24}" y="-40" width="16" height="80" rx="8" fill="${c}"/>${txt(-DW / 2 + 146, 22, g === '?' ? '?' : `"${g}"`, 58, '#2B2470', 800, MONO)}<rect x="${DW / 2 - 226}" y="-46" width="202" height="92" rx="16" fill="#0A0920"/>${n !== '' && n != null ? put(DW / 2 - 125, 0, 0.88, chip(String(n), c, 150)) : ''}`; };

  // ---------- c5-01 .. 03: from paper to dictionary ----------
  scene('Pa', 'c5-01', (T, end) => {
    const a = A('c5-01', 0), b = A('c5-01', 1), q = A('c5-01', 2), p = A('c5-02', 0), w1 = A('c5-02', 1), nx = A('c5-02', 2), d = A('c5-03', 0), ky = A('c5-03', 1), va = A('c5-03', 2), sh = ease(seg(T, p - 0.6, p));
    let w = shown(T, 960, 560, q, p - 0.2, `<rect x="-520" y="-64" width="1040" height="130" rx="46" fill="#FFFDF6"/><path d="M-430,60 l-30,60 l90,-58 z" fill="#FFFDF6"/>${txt(0, 18, 'How many bags of each group?', 56, '#2B2470', 800, 'Lexend')}`);
    // tally times: every bag draws one line
    const tt = [w1 + 0.8, w1 + 1.6, nx + 0.9, nx + 1.8, nx + 2.6], cnt = (g) => G.reduce((s, x, i) => s + (x === g ? seg(T, tt[i], tt[i] + 0.3) : 0), 0);
    const morph = ease(seg(T, d, d + 0.8));
    w += bags(T, 290 - 150 * sh, 1.15 - 0.3 * sh, 960 - 2 * (230 - 40 * sh), 230 - 40 * sh, { ink: (i) => pop(T, 0.4 + i * 0.15, 0.9), lit: (i) => env(T, b + 0.2 + i * 0.25, b + 0.6 + i * 0.25, 0.1, 0.2) + env(T, tt[i] - 0.2, tt[i] + 0.4, 0.1, 0.2) });
    if (T > p && morph < 1) w += `<g opacity="${(1 - morph).toFixed(3)}">${put(960, 490, Math.min(1, pop(T, p, 1)), `<rect x="-392" y="-212" width="800" height="440" rx="14" fill="#05041A" opacity="0.35"/><rect x="-400" y="-220" width="800" height="440" rx="14" fill="#FFFDF6"/>${[0, 1, 2].map((i) => `<path d="M-360,${-86 + i * 140} H360" stroke="#C9D3F0" stroke-width="3"/>`).join('')}${['O', 'B', 'A'].map((g, i) => { const t0 = tt[[0, 1, 3][i]] - 0.3; return T > t0 ? txt(-300, -114 + i * 140, g, 84, '#B3123A', 800, 'Lexend') + `<g transform="translate(-140 ${-146 + i * 140})">${tally(cnt(g))}</g>` : ''; }).join('')}`)}</g>`;
    if (morph > 0) { w += ['O', 'B', 'A'].map((g, i) => `<g opacity="${morph.toFixed(3)}">${put(960, 350 + i * 142, 1, drawer(g, [3, 1, 1][i], 0))}</g>`).join('');
      w += shown(T, 480, 350, ky, end + 1, `${pillBox(300, 104, C.pink)}${txt(0, 19, 'key: group', 44, C.pink, 800, 'Lexend')}`) + shown(T, 1470, 350, va, end + 1, `${pillBox(380, 104, C.amber)}${txt(0, 19, 'value: how many', 40, C.amber, 800, 'Lexend')}`); }
    return w;
  }, { first: true });

  // ---------- c5-04 .. 14: the program and its rounds ----------
  const L = ['camp = ["O", "B", "O",', '        "A", "O"]', 'count = {}', 'for g in camp:', '    old = count.get(g, 0)', '    count[g] = old + 1', 'print(count)'];
  scene('Co', 'c5-04', (T, end) => {
    const a = A('c5-04', 0), c = A('c5-04', 1), em = A('c5-04', 2), fo = A('c5-05', 0), ev = A('c5-05', 2), wn = A('c5-06', 0), lk = A('c5-06', 1), nd = A('c5-06', 2), ke = A('c5-06', 3), gt = A('c5-07', 0), g1 = A('c5-07', 1), g0 = A('c5-07', 2), ad = A('c5-08', 0), pb = W('c5-08', 0, 'put') - 0.3;
    const run = A('c5-09', 0), r1 = A('c5-09', 1), z1 = A('c5-09', 2), o1 = A('c5-09', 3), r2 = A('c5-10', 0), n2 = A('c5-10', 1), d2 = A('c5-10', 2), r3 = A('c5-11', 0), q3 = A('c5-11', 1), a3 = A('c5-12', 1), p3 = A('c5-12', 2), nn = A('c5-12', 3), r4 = A('c5-13', 1), r5 = A('c5-13', 2), dn = A('c5-14', 0), an = A('c5-14', 1);
    const RD = [{ s: r1, get: z1 + 1.0, put: o1 }, { s: r2, get: n2, put: d2 }, { s: r3, get: a3, put: p3 }, { s: r4 - 0.2, get: r4 + 0.4, put: r4 + 1.2 }, { s: r5 - 0.1, get: r5 + 0.6, put: r5 + 1.5 }];
    let cur = -1; RD.forEach((r, i) => { if (T >= r.s) cur = i; }); if (T > dn) cur = 5;
    const cnt = (g) => G.reduce((n, x, i) => n + (x === g && T > RD[i].put + 0.9 ? 1 : 0), 0), firstPut = (g) => RD[G.indexOf(g)].put;
    const lines = [cut(L[0], seg(T, a, a + 1)), cut(L[1], seg(T, a + 1, a + 1.6)), cut(L[2], seg(T, c, c + 0.8)), cut(L[3], seg(T, fo, fo + 0.9)), T < gt ? '' : cut(L[4], seg(T, gt + 0.4, gt + 2.2)), cut(L[5], seg(T, ad, ad + 1.8)), T < run - 1.2 ? '' : cut(L[6], seg(T, run - 1.0, run - 0.4))];
    let bar = null; if (cur >= 0 && cur < 5) { const r = RD[cur]; bar = T < r.get - 0.2 ? 3 : T < r.put ? 4 : 5; } else if (cur === 5) bar = T < dn + 0.8 ? 3 : 6;
    const ok = seg(T, an - 0.3, an + 0.3);
    let w = desk(T, a - 0.8, { px: PX, ps: SC, title: 'count.py', lines, bar, barK: bar == null ? 0 : 1, press: press(T, run + 0.2), hi: [{ line: 2, a: 8, b: 10, col: C.pink, k: env(T, em, fo, 0.2, 0.3) }, { line: 4, a: 20, b: 21, col: C.pink, k: env(T, g1, g0, 0.2, 0.3) }, { line: 4, a: 23, b: 24, col: C.amber, k: env(T, g0, ad, 0.2, 0.3) }], rows: [{ s: "{'O': 3, 'B': 1, 'A': 1}", k: ok }] }, 1, py);
    // bags
    w += bags(T, 110, 0.74, 930, 190, { ink: (i) => pop(T, a + 0.3 + i * 0.15, 0.9), tag: true, lit: (i) => (T < run ? env(T, ev + i * 0.35, i === 4 ? ev + 1.7 : ev + i * 0.35 + 0.3, 0.1, 0.15) + (i === 0 ? env(T, lk, run - 0.2, 0.2, 0.3) : 0) : cur === i ? 1 : 0), dim: (i) => (cur > i ? 1 : 0) });
    // the cabinet
    const Y = { O: 310, B: 450, A: 590 };
    if (T > c) w += `<g opacity="${(seg(T, c, c + 0.4)).toFixed(3)}"><rect x="${CX - 286}" y="226" width="572" height="448" rx="34" fill="#14113F" opacity="0.6" stroke="#6E67E0" stroke-width="4" stroke-dasharray="14 12"/></g>` + cap(T, CX, 450, em, fo - 0.1, 'empty', C.lilac, 54);
    ['O', 'B', 'A'].forEach((g) => { const t0 = firstPut(g); if (T > t0) { const v = cnt(g), act = cur >= 0 && cur < 5 && G[cur] === g; w += put(CX, Y[g], Math.min(1.05, pop(T, t0, 0.9)), drawer(g, v || '', act ? 1 : seg(T, an, an + 0.3) * 0.6)); } });
    if (T > nd && T < gt) w += shown(T, CX, 310, nd, gt - 0.1, `<rect x="-250" y="-56" width="500" height="112" rx="22" fill="none" stroke="${RED}" stroke-width="6" stroke-dasharray="14 12"/>${txt(0, 18, 'no drawer "O"', 48, '#FFB3B3', 800, 'Lexend')}`);
    // what get asks
    w += shown(T, CX, 340, g1, ad - 0.1, `${pillBox(520, 104, C.pink)}${txt(0, 18, 'the value of g', 48, C.pink, 800, 'Lexend')}`) + shown(T, CX, 500, g0, ad - 0.1, `${pillBox(520, 104, C.amber)}${txt(0, 18, 'no key? give 0', 48, C.amber, 800, 'Lexend')}`);
    // the box "old"
    const has = cur >= 0 && cur < 5, r = has ? RD[cur] : null, oldV = has ? G.slice(0, cur).filter((x) => x === G[cur]).length : 0;
    if (T > g1) { w += put(OX, 380, Math.min(1, pop(T, g1, 0.9)), `<rect x="-130" y="-74" width="260" height="190" rx="28" fill="#14113F" stroke="#8B87F5" stroke-width="6"/>${txt(0, 98, 'old', 46, C.lilac, 800, MONO)}`); }
    if (T > ad && T < run) w += shown(T, OX, 560, ad + 0.2, run - 0.1, `${pillBox(260, 100, C.mint)}${txt(0, 20, '+ 1', 58, C.mint, 800, MONO)}`) + arrow(OX - 140, 560, CX + 300, 560, C.mint, seg(T, pb, pb + 0.6));
    if (has) {
      const y0 = Y[G[cur]], inOld = T > r.get + 0.5, up = seg(T, r.get, r.get + 0.5), back = seg(T, r.put, r.put + 0.9), col = GC[G[cur]];
      if (cur === 2 && T > q3 && T < r.get) w += put(OX, 368, Math.min(1.1, pop(T, q3, 0.9)), txt(0, 26, '?', 96, C.amber, 800));
      if (up > 0 && up < 1) w += oldV ? fly(CX + 135, y0, OX, 374, up, chip(String(oldV), col), 60) : put(OX, 374, up, chip('0', '#C9D3E6'));
      const pv = cur - 1; if (cur > 0 && T <= r.get && !(cur === 2 && T > q3)) { const ov = G.slice(0, pv).filter((x) => x === G[pv]).length; w += put(OX, 374, 1, chip(String(ov), ov ? GC[G[pv]] : '#C9D3E6')); }
      if (inOld) w += put(OX, 374, 1, chip(String(oldV), oldV ? col : '#C9D3E6'));
      if (T > r.put && back < 1) w += fly(OX, 374, CX + 135, y0, back, chip(String(oldV + 1), col), 70) + (back < 0.5 ? put(OX + 190, 390 - 30 * back, 1 - back, txt(0, 0, '+1', 72, C.mint, 800, MONO)) : '');
    }
    const CY = 742, cc = (t0, t1, s, col, z = 48) => cap(T, 1370, CY, t0, t1, s, col, z);
    w += cc(ev, wn - 0.1, 'g = the group on the bag', C.amber) + cc(wn, lk - 0.1, 'old count + 1', C.mint, 54) + cc(ke, gt - 0.1, 'count["O"] : KeyError', RED, 50) + cc(z1, r2 - 0.1, 'no drawer yet: get gives 0', C.amber, 46) + cc(n2, r3 - 0.1, 'also new: 0, then 1', C.cyan) + cc(q3, a3 - 0.6, 'Make a guess', C.amber, 56) + cc(a3, nn - 0.1, 'get gives the old count: 1', C.pink, 46) + cc(nn, r4 - 0.4, 'the same drawer', C.pink) + cc(an, end + 1, 'The answer for the doctor', C.mint);
    return w;
  });

  // ---------- c5-15, 16: one line, and what it can count ----------
  scene('On', 'c5-15', (T, end) => {
    const a = A('c5-15', 0), o1 = W('c5-15', 2, 'old') - 0.2, z = W('c5-15', 2, 'zero') - 0.2, pl = A('c5-15', 3), pb = A('c5-15', 4), m = A('c5-16', 0), q1 = A('c5-16', 1), q2 = A('c5-16', 2), up = ease(seg(T, m - 0.5, m + 0.1));
    const S0 = 'count[g] = count.get(g, 0) + 1', cw = 1560 / 32, x0 = 960 - S0.length * cw / 2, fs = cw / 0.6;
    const hl = (i, j, t0, t1, col) => { const k = env(T, t0, t1, 0.2, 0.3); return k > 0 ? `<rect x="${f(x0 + i * cw - 6)}" y="-62" width="${f((j - i) * cw + 12)}" height="104" rx="16" fill="${col}" opacity="${(0.38 * k).toFixed(3)}"/>` : ''; };
    let w = put(960, 330 - 170 * up, Math.min(1, pop(T, a, 1)) * (1 - 0.15 * up), `<g transform="translate(-960 0)"><rect x="150" y="-110" width="1620" height="200" rx="34" fill="#14113F" stroke="#8B87F5" stroke-width="6"/>${hl(11, 26, o1, pl, C.pink)}${hl(23, 24, z, pl, C.amber)}${hl(27, 30, pl, pb, C.mint)}${hl(0, 8, pb, m, C.cyan)}<text x="${f(x0)}" y="14" font-family="${MONO}" font-weight="700" font-size="${f(fs)}" fill="#FFFFFF" xml:space="preserve">${spans(S0)}</text></g>`);
    w += cap(T, 960, 540, o1, pl - 0.1, 'old count, or 0', C.pink, 60) + cap(T, 960, 540, pl, pb - 0.1, '+ 1', C.mint, 70) + cap(T, 960, 540, pb, m - 0.3, 'put it back', C.cyan, 60);
    const cd = (x, t0, h, rows, col) => shown(T, x, 480, t0, end + 1, `${pillBox(560, 420, col)}${txt(0, -140, h, 54, col, 800, 'Lexend')}${rows.map(([n, v], i) => `<rect x="-230" y="${-96 + i * 96}" width="460" height="78" rx="18" fill="#2B2470"/>${txt(-200, -42 + i * 96, n, 42, '#FFFFFF', 700, 'Lexend', 'start')}${txt(200, -42 + i * 96, v, 46, C.amber, 800, MONO, 'end')}`).join('')}`);
    return w + cd(340, m, 'Blood groups', [['O', '3'], ['B', '1'], ['A', '1']], C.pink) + cd(960, q1, 'Products', [['Soap', '24'], ['Gel', '31'], ['Mask', '58']], C.cyan) + cd(1580, q2, 'Villages', [['Hosur', '12'], ['Belur', '7'], ['Sagar', '19']], C.mint);
  });

  // ---------- c5-17: exam note ----------
  scene('Ex', 'c5-17', (T) => K.examNote(T, 'counting with a dictionary', [['count = { }', 'start empty', A('c5-17', 1)], ['get(g, 0)', 'old count, or zero', A('c5-17', 2)], ['+ 1', 'add one', A('c5-17', 3)], ['count[g] =', 'put it back', W('c5-17', 3, 'put')]], A('c5-17', 0) - 0.2, { x: -140 }));

  // ---------- c5-18: your turn (no answer shown) ----------
  scene('Yt', 'c5-18', (T, end) => {
    const s0 = A('c5-18', 0), a = A('c5-18', 1), d = A('c5-18', 2), q = A('c5-18', 3); let w = K.yourTurn(T, s0 - 0.1);
    for (let i = 0; i < 4; i++) w += put(300 + i * 150, 400, Math.min(1, pop(T, a + i * 0.15, 0.9)), `<circle r="58" fill="#1C1852" stroke="${C.lilac}" stroke-width="6"/>${txt(0, 26, '?', 70, '#FFFFFF', 800)}`);
    for (let i = 0; i < 2; i++) w += put(1360, 340 + i * 146, 1.05 * Math.min(1, pop(T, d + i * 0.35, 0.9)), drawer('?', '?', 0));
    return w + arrow(880, 400, 1040, 400, C.amber, seg(T, d, d + 0.5)) + cap(T, 960, 690, q, end + 1, 'What is the count at the end?', C.amber, 54);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['3-3/c5'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); add(A('c5-01', 2), 'pop', 0.3); add(A('c5-02', 0), 'paper', 0.35, 0.5); for (const t of [A('c5-02', 1) + 0.8, A('c5-02', 1) + 1.6, A('c5-02', 2) + 0.9, A('c5-02', 2) + 1.8, A('c5-02', 2) + 2.6]) add(t, 'chalk', 0.3); add(A('c5-03', 0), 'whoosh', 0.25, 0.7); add(A('c5-03', 1), 'pop', 0.25); add(A('c5-03', 2), 'pop', 0.25);
    for (const [b, i] of [['c5-04', 0], ['c5-04', 1], ['c5-05', 0], ['c5-07', 0], ['c5-08', 0]]) add(A(b, i) + 0.3, 'key', 0.35); add(A('c5-06', 3), 'low', 0.35);
    add(A('c5-09', 0) + 0.2, 'tap', 0.4); for (const t of [A('c5-09', 3), A('c5-10', 2), A('c5-12', 2), A('c5-13', 1) + 1.2, A('c5-13', 2) + 1.5]) { add(t, 'whoosh', 0.2, 0.6); add(t + 0.9, 'pop', 0.35); } add(A('c5-14', 1), 'chime', 0.4);
    add(W('c5-15', 2, 'old') - 0.2, 'tick', 0.3); add(A('c5-15', 3), 'tick', 0.3); add(A('c5-15', 4), 'tick', 0.3); add(A('c5-16', 0), 'pop', 0.3); add(A('c5-16', 1), 'pop', 0.3); add(A('c5-16', 2), 'pop', 0.3); add(A('c5-17', 0), 'paper', 0.35, 0.5); add(A('c5-18', 0), 'chime', 0.4);
    return o;
  } };
})();
