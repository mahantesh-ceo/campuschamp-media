// Chapter 4.5 film "Two conditions: or, and" (bite c3). Raj's shelf: what is low, what expires soon? Two columns of True and False
// are joined row by row, with | (any True) and with & (both True).
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, codePanel, ease, arrow, table, person, rajPill } = K;
  const N = ['ORS', 'Soap', 'Syrup', 'Cream', 'Cotton'], ST = [4, 30, 40, 6, 50], MO = [20, 12, 2, 1, 30], LOW = ST.map((v) => v < 10), SOON = MO.map((v) => v < 3), COL = ['#5CC8FF', '#5FE3B0', '#FF9A5C', '#FF8FC0', '#D9D6FF'];
  const chip = (s, on, k = 1, g = 0) => `<g opacity="${k.toFixed(3)}"><rect x="-68" y="-32" width="136" height="64" rx="32" fill="${s === '?' ? '#1C1852' : on ? C.mint : '#4A3560'}" stroke="${s === '?' ? C.amber : on ? '#FFFFFF' : '#FF9A9A'}" stroke-width="${f(3 + 4 * g)}"/>${txt(0, 13, s, 36, s === '?' ? C.amber : on ? '#0B4A3A' : '#FFC2C2', 800, MONO)}</g>`;
  // a product standing on the shelf, about 150 wide, bottom at 0
  const prod = (i) => { const c = COL[i]; return [`<rect x="-52" y="-150" width="104" height="150" rx="10" fill="${c}"/><rect x="-52" y="-112" width="104" height="58" fill="#FFFFFF"/>${txt(0, -70, 'ORS', 36, '#1B4F8F', 800, 'Lexend')}`, `<rect x="-76" y="-84" width="152" height="84" rx="26" fill="${c}"/><rect x="-46" y="-62" width="92" height="40" rx="18" fill="#FFFFFF" opacity="0.7"/>`, `<rect x="-20" y="-176" width="40" height="34" rx="6" fill="#FFFFFF"/><path d="M-26,-142 h52 q24,14 24,42 v84 q0,16 -16,16 h-68 q-16,0 -16,-16 v-84 q0,-28 24,-42Z" fill="${c}"/><rect x="-50" y="-88" width="100" height="50" fill="#FFFFFF"/>`, `<path d="M-46,-150 h92 l-14,122 h-64Z" fill="${c}"/><rect x="-34" y="-28" width="68" height="28" rx="6" fill="#FFFFFF"/>`, `<rect x="-60" y="-130" width="120" height="130" rx="34" fill="${c}"/><circle cx="0" cy="-66" r="30" fill="#FFFFFF"/>`][i]; };

  // ---------- c3-01: the shelf ----------
  scene('Sh', 'c3-01', (T, end) => {
    const r = A('c3-01', 1), e = A('c3-01', 2), b = A('c3-01', 3); let w = put(960, 105, 1, rajPill);
    w += `<rect x="150" y="470" width="1620" height="34" rx="10" fill="#B9834A"/><rect x="150" y="500" width="1620" height="16" fill="#7A4E26"/>`;
    N.forEach((n, i) => { const x = 330 + i * 315, few = ST[i] < 10, soon = MO[i] < 3, hot = (few && T > r) || (soon && T > e); if (!few) w += put(x - 78, 470, 0.92 * Math.min(1, pop(T, 0.4 + i * 0.12, 1)), prod(i)) + put(x + 78, 470, 0.92 * Math.min(1, pop(T, 0.45 + i * 0.12, 1)), prod(i)); else w += put(x, 470, 0.92 * Math.min(1, pop(T, 0.4 + i * 0.12, 1)), prod(i)) + (T > r ? `<path d="M${x + 80},460 v-110 M${x - 80},460 v-110" stroke="#8B87C9" stroke-width="4" stroke-dasharray="12 10"/>` : '');
      w += txt(x, 572, n, 44, hot ? C.amber : '#FFFFFF', 700, 'Lexend');
      if (few && T > r) w += put(x + (soon ? -62 : 0), 634, Math.min(1, pop(T, r + 0.1, 0.9)), `<rect x="-56" y="-28" width="112" height="56" rx="28" fill="${C.cyan}"/>${txt(0, 13, 'low', 36, '#14113F', 800, 'Lexend')}`);
      if (soon && T > e) w += put(x + (few ? 70 : 0), 634, Math.min(1, pop(T, e + 0.1, 0.9)), `<rect x="-64" y="-28" width="128" height="56" rx="28" fill="${C.pink}"/>${txt(0, 13, 'soon', 36, '#14113F', 800, 'Lexend')}`); });
    return w + cap(T, 960, 760, b, end + 1, 'find both, before a customer does', C.amber, 50);
  }, { first: true });

  // ---------- c3-02 .. 11: table, two masks, | and & ----------
  const TX = 810, TY = 80, H = 88, X1 = 1412, X2 = 1598, X3 = 1812;
  const OR = [['    name  stock  months'], ['0    ORS      4      20'], ['2  Syrup     40       2'], ['3  Cream      6       1']].map((r) => r[0]), AND = [OR[0], OR[3]];
  scene('Mk', 'c3-02', (T, end) => {
    const st = A('c3-02', 1), mo = A('c3-02', 2), q1 = A('c3-03', 0), q1b = A('c3-03', 2), vf = A('c3-03', 3), mk = A('c3-03', 4), q2 = A('c3-04', 0), q2b = A('c3-04', 2), pr = A('c3-04', 3), o0 = A('c3-05', 0), ob = A('c3-05', 1), g0 = A('c3-06', 0), g1 = A('c3-06', 1), g2 = A('c3-06', 2), g3 = A('c3-06', 3), gg = A('c3-06', 4), r0 = A('c3-07', 0), rows = [A('c3-07', 1), null, A('c3-07', 2), A('c3-07', 3), null], rs = A('c3-07', 4), a0 = A('c3-08', 0), a2 = A('c3-08', 2), b0 = A('c3-09', 0), bg = A('c3-09', 3), n0 = A('c3-10', 0), n2 = A('c3-10', 2), w0 = A('c3-11', 0), wt = A('c3-11', 1), we = A('c3-11', 2), wc = A('c3-11', 3), wu = A('c3-11', 4);
    const amp = T > a2, err = T > wt + 1, lp = 'print(df[low ';
    const l6 = T < g0 ? '' : T < a0 ? cut('print(df[low | soon])', seg(T, g0, g0 + 1.2)) : T < b0 - 0.2 ? 'print(df[low | soon])' : T < wt ? 'print(df[low & soon])' : 'print(df[low or soon])';
    let rowsO = [], ot = 0; if (T > r0 && T < a0) { rowsO = OR; ot = r0; } if (T > n0 && T < w0 - 0.1) { rowsO = AND; ot = n0; } const er = ['ValueError: The truth value of a', 'Series is ambiguous. Use a.empty,', 'a.bool(), a.item(), a.any() or', 'a.all().'];
    if (err) { rowsO = er; ot = wt + 1; }
    const runs = [r0, n0, wt + 1], ba = runs.reduce((q, r) => q + env(T, r - 0.3, r + 1.4, 0.15, 0.3), 0);
    let w = desk(T, q1 - 1.2, { px: 390, ps: 0.76, title: 'shelf.py', lines: ['import pandas as pd', '', 'df = pd.read_csv("shelf.csv")', cut('low = df["stock"] < 10', seg(T, q1, q1 + 1.6)), cut('soon = df["months"] < 3', seg(T, q2, q2 + 1.7)), l6], bar: ba > 0 ? 5 : null, barK: ba, press: runs.reduce((q, r) => q + press(T, r - 0.3), 0), hi: [{ line: 5, a: 13, b: 14, col: amp ? C.pink : C.amber, k: T < wt ? env(T, g0 + 1.2, wt, 0.2, 0.2) : 0 }, { line: 5, a: 13, b: 15, col: RED, k: env(T, wt, end + 1, 0.2, 0.2) }], rows: rowsO.map((s, j) => ({ s, k: seg(T, ot + j * 0.12, ot + 0.25 + j * 0.12), col: err ? '#FF9A9A' : j === 0 ? '#9C97D6' : undefined })), red: err ? 1 : 0 }, 4, 278);
    // which rows stay?
    const joinT = (i) => (T < a0 ? (rows[i] ?? rs) : n0 + 0.3 + i * 0.15), res = (i) => (T < a0 ? LOW[i] || SOON[i] : LOW[i] && SOON[i]), out = N.map((_, i) => (T < a0 ? (res(i) ? 0 : env(T, rs + 0.2, a0, 0.4, 0.3)) : res(i) ? 0 : env(T, n2, w0, 0.4, 0.3)));
    const hi = N.map((_, i) => (T < a0 ? (res(i) ? env(T, joinT(i), a0, 0.2, 0.3) : 0) : res(i) ? env(T, n0, w0, 0.2, 0.3) : 0) * 0.8 + (T > g1 && T < gg ? env(T, g1 + i * 0.9, g1 + 0.9 + i * 0.9, 0.15, 0.2) : 0));
    w += `<g opacity="${seg(T, end - 999, end - 998)}">` + put(TX - 110 * (1 - ease(seg(T, q1 - 1.4, q1 - 0.6))), TY, 1, table({ cols: [{ n: 'stock', w: 160, col: C.cyan, k: seg(T, st - 0.3, st + 0.1), hi: env(T, st, mo, 0.2, 0.2) + env(T, q1, q2 - 0.1, 0.2, 0.3) }, { n: 'months', w: 190, col: C.pink, k: seg(T, mo - 0.3, mo + 0.1), hi: env(T, mo, q1 - 0.2, 0.2, 0.2) + env(T, q2, o0, 0.2, 0.3) }], lw: 170, h: H, fs: 44, rows: N.map((l, i) => ({ l, v: [ST[i], MO[i]], k: 1 - 0.7 * out[i], hi: Math.min(1, hi[i]), col: T > a0 ? C.pink : C.mint })) })) + '</g>';
    const y = (i) => TY + H * (i + 1) + H / 2, hd = (x, s, col, k) => txt(x, TY + 58, s, 44, col, 800, MONO, 'middle', k);
    w += hd(X1, 'low', C.cyan, seg(T, q1 + 0.6, q1 + 1)) + hd(X2, 'soon', C.pink, seg(T, q2 + 0.6, q2 + 1));
    const wh = env(T, wc, end + 1, 0.3, 0.3);
    N.forEach((_, i) => { const t1 = q1b + 0.3 + i * 0.25, t2 = q2b + 0.2 + i * 0.2, d = 1 - 0.7 * out[i], g = hi[i] > 0.4 ? 1 : 0; if (T > t1) w += put(X1, y(i), Math.min(1.05, pop(T, t1, 0.9)), chip(LOW[i] ? 'True' : 'False', LOW[i], d, g)); if (T > t2) w += put(X2, y(i), Math.min(1.05, pop(T, t2, 0.9)), chip(SOON[i] ? 'True' : 'False', SOON[i], d, g));
      if (T > g1 && T < w0 - 0.1) { const an = T < a0 ? T > joinT(i) : T > b0 ? T > joinT(i) : false; if (T < a0 || T > b0) w += txt((X2 + X3) / 2, y(i) + 15, '=', 46, '#C9C5FF', 800, MONO, 'middle', d) + put(X3, y(i), 1, an ? chip(res(i) ? 'True' : 'False', res(i), d, res(i) ? 1 : 0) : chip('?', 0)); } });
    if (wh > 0) w += `<rect x="${X1 - 82}" y="${TY + H + 2}" width="164" height="${H * 5 - 4}" rx="30" fill="none" stroke="${RED}" stroke-width="7" opacity="${wh.toFixed(3)}"/>`;
    // the sign between the masks
    if (T > ob && T < w0) w += put((X1 + X2) / 2, TY + 42, Math.min(1.1, pop(T, amp ? a2 : ob, 0.9)) * 0.9, `<circle r="32" fill="${amp ? C.pink : C.amber}"/>${txt(0, 17, amp ? '&amp;' : '|', 50, '#14113F', 800, MONO)}`);
    const c = (p, q, s, col, z = 48, x = 1340) => cap(T, x, 700, p, q, s, col, z);
    return w + c(mo, q1 - 0.1, 'months left until it expires', C.pink, 46, 960) + c(q1b, vf - 0.1, 'an answer for every row', C.cyan) + c(vf, mk - 0.1, 'like the vaccine fridge', C.cyan) + c(mk, q2 - 0.1, 'a mask', C.amber, 56) + c(pr, o0 - 0.1, 'a pair of masks', C.amber, 54) + c(o0, ob - 0.1, 'low, or expires soon', '#FFFFFF', 50) + c(ob, g0 - 0.1, '| is called the bar: or', C.amber, 50) + c(g2, g3 - 0.1, 'any True: the row stays', C.mint) + c(g3, gg - 1.6, 'both False: the row goes', '#FF9A9A') + c(gg - 1.4, r0 - 0.1, 'How many rows will stay?', C.amber, 50) + c(r0, rs - 0.1, '3 rows stay', C.mint, 54) + c(rs, a0 - 0.1, 'soap and cotton are gone', '#C9C5FF', 46)
      + c(a0, a2 - 0.1, 'low, and expires soon', '#FFFFFF', 50) + c(a2, b0 - 0.1, '& is called the ampersand: and', C.pink, 44) + c(b0, bg - 0.1, 'both must be True', C.pink, 54) + c(bg, n0 - 0.1, 'Make a guess', C.amber, 56) + c(n0, n2 - 0.1, 'only the cream', C.mint, 54) + c(n2, w0 - 0.1, 'a single False is enough', '#FF9A9A', 46) + c(we, wc - 0.1, 'or needs a single answer', C.amber, 46) + c(wc, wu - 0.1, 'here: a whole column', RED, 50) + c(wu, end + 1, 'use the signs | and &', C.mint, 50);
  });

  // ---------- c3-12, 13: round brackets; two doors ----------
  scene('Br', 'c3-12', (T, end) => {
    const a = A('c3-12', 0), b = A('c3-12', 1), n = A('c3-12', 2), d = A('c3-13', 0), o = A('c3-13', 1), an = A('c3-13', 2), k1 = 1 - seg(T, d - 0.4, d - 0.05); let w = '';
    if (k1 > 0) { const br = seg(T, b, b + 0.4), g = (s) => `<tspan fill="${E.mix('#FFFFFF', C.amber, br)}" font-weight="800">${s}</tspan>`, ln = (y, s, k) => `<text x="0" y="${y}" font-family="${MONO}" font-size="68" font-weight="600" fill="#FFFFFF" text-anchor="middle" opacity="${k.toFixed(3)}" xml:space="preserve">${s}</text>`;
      w += `<g opacity="${k1.toFixed(3)}">` + put(960, 330, Math.min(1, pop(T, a - 0.2, 1)), `<rect x="-640" y="-230" width="1280" height="460" rx="40" fill="#0E0C2E" stroke="${C.lilac}" stroke-width="5"/>${ln(-104, g('(') + 'df[<tspan fill="#FFB454">"stock"</tspan>] &lt; <tspan fill="#C792EA">10</tspan>' + g(')'), seg(T, a, a + 0.4))}${ln(22, '<tspan fill="#FF6FB5" font-weight="800">|</tspan>', seg(T, a + 0.6, a + 1))}${ln(150, g('(') + 'df[<tspan fill="#FFB454">"months"</tspan>] &lt; <tspan fill="#C792EA">3</tspan>' + g(')'), seg(T, a + 1, a + 1.4))}`) + cap(T, 960, 660, b, n - 0.1, 'each question in round brackets', C.amber, 52) + cap(T, 960, 660, n, d - 0.1, 'without them: joined in the wrong order', RED, 48) + '</g>'; }
    if (T > d) { const door = (x, t0, wd, s, sg, col, inn, cp) => { const k = seg(T, t0, t0 + 0.4), op = ease(seg(T, t0 + 0.2, t0 + 1)) * wd; let q = `<g opacity="${(0.25 + 0.75 * k).toFixed(3)}" transform="translate(${x} 0)">${txt(0, 130, s, 72, col, 800, MONO)}<rect x="-250" y="170" width="500" height="390" rx="20" fill="#2B2470" stroke="${col}" stroke-width="6"/><rect x="${f(-op)}" y="200" width="${f(2 * op)}" height="360" fill="#FFF3CF"/>`; inn.forEach((i, j) => { q += put((j - (inn.length - 1) / 2) * 125, 556, 0.82 * (T > t0 + 0.9 ? Math.min(1, pop(T, t0 + 0.9 + j * 0.25, 1)) : 0), prod(i)); }); return q + `</g>` + shown(T, x, 635, t0 + 0.8, end + 1, `${pillBox(540, 92, col)}${txt(0, 17, cp, 48, col, 700, 'Lexend')}`); }; w += door(560, o, 215, '|  or', '', C.amber, [0, 2, 3], 'wide: more rows') + door(1360, an, 78, '&amp;  and', '', C.pink, [3], 'narrow: fewer rows'); }
    return w;
  });

  // ---------- c3-14: exam note ----------
  scene('Ex', 'c3-14', (T) => K.examNote(T, 'two conditions', [['|', 'or: any answer is True', A('c3-14', 1)], ['&', 'and: both are True', A('c3-14', 2)], ['( )', 'around every condition', A('c3-14', 3)]], A('c3-14', 0) - 0.2, { x: -160 }));

  // ---------- c3-15: your turn (no answer shown) ----------
  scene('Yt', 'c3-15', (T, end) => {
    const s0 = A('c3-15', 0), a = A('c3-15', 1), sg = A('c3-15', 2), rw = A('c3-15', 3), h = A('c3-15', 4), sel = T > sg && T < rw; let w = K.yourTurn(T, s0 - 0.1);
    const mk = (x, col, n, t0) => { let q = shown(T, x, 420, t0, end + 1, `${pillBox(270, 400, col)}${txt(0, -140, n, 46, col, 700, 'Lexend')}`); for (let i = 0; i < 3; i++) if (T > t0) q += put(x, 340 + i * 92, Math.min(1, pop(T, t0 + 0.15 + i * 0.1, 0.9)), chip('?', 0, 1, env(T, rw + i * 0.8, rw + 0.8 + i * 0.8, 0.15, 0.2))); return q; };
    w += mk(560, C.cyan, 'mask', a) + mk(1000, C.pink, 'mask', a + 0.3) + shown(T, 780, 430, a + 0.8, end + 1, `<circle r="${sel ? 78 : 68}" fill="${C.amber}"/>${txt(0, 28, '?', 84, '#14113F', 800, 'Lexend')}`) + (T > rw ? txt(1190, 445, '=', 70, '#C9C5FF', 800, MONO) + mk(1380, C.mint, 'answer', rw) : '');
    return w + cap(T, 960, 715, sg, rw - 0.1, 'or? and?', C.amber, 56) + cap(T, 960, 715, h, end + 1, 'How many are True?', C.amber, 56);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['4-5/c3'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); add(A('c3-01', 1), 'low', 0.25); add(A('c3-01', 2), 'low', 0.25); add(A('c3-02', 1) - 0.2, 'pop', 0.25); add(A('c3-02', 2) - 0.2, 'pop', 0.25); add(A('c3-03', 0), 'key', 0.35); add(A('c3-04', 0), 'key', 0.35);
    for (let i = 0; i < 5; i++) { add(A('c3-03', 2) + 0.3 + i * 0.25, 'pop', 0.2); add(A('c3-04', 2) + 0.2 + i * 0.2, 'pop', 0.2); }
    add(A('c3-05', 1), 'title', 0.3); add(A('c3-06', 0), 'key', 0.35); for (const [r, s] of [[A('c3-07', 0), 'chime'], [A('c3-10', 0), 'chime'], [A('c3-11', 1) + 1, 'low']]) { add(r - 0.3, 'tap', 0.4); add(r, s, 0.35); }
    add(A('c3-07', 4) + 0.2, 'whoosh', 0.2, 0.7); add(A('c3-08', 2), 'title', 0.3); add(A('c3-10', 2), 'whoosh', 0.2, 0.7); add(A('c3-12', 0), 'pop', 0.3); add(A('c3-12', 1), 'tick', 0.35); add(A('c3-13', 1), 'whoosh', 0.25, 0.7); add(A('c3-13', 2), 'whoosh', 0.2, 0.5); add(A('c3-14', 0), 'paper', 0.35, 0.5); add(A('c3-15', 0), 'chime', 0.4);
    return o;
  } };
})();
