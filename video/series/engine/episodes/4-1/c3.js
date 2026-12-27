// Chapter 4.1 film "DataFrame: a table that stays together" (bite c3). The first-aid box of a hostel. Three separate lists fall
// apart when somebody sorts one of them; in a table whole rows move, so nothing gets mixed up.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, newWordBlock, ease, arrow, table, tagPill } = K;
  const N = ['Bandage', 'Cotton', 'Gloves'], Q = [12, 5, 40], P = [20, 30, 8], IC = [C.pink, C.cyan, C.mint];
  // ---------- art ----------
  const bandage = () => `<ellipse cx="0" cy="78" rx="96" ry="13" fill="#05041A" opacity="0.35"/><rect x="-70" y="-64" width="140" height="136" rx="12" fill="#F6E7CF"/>${[-40, -14, 12, 38].map((x) => `<path d="M${x},-64 v136" stroke="#E2CBA3" stroke-width="4"/>`).join('')}<ellipse cx="0" cy="-64" rx="70" ry="22" fill="#FFF7E8"/><ellipse cx="0" cy="-64" rx="46" ry="14" fill="none" stroke="#E2CBA3" stroke-width="5"/><ellipse cx="0" cy="-64" rx="22" ry="7" fill="#D8BE92"/><path d="M70,20 q46,8 60,40 l-14,14 q-16,-22 -46,-20Z" fill="#F6E7CF"/>`;
  const cotton = () => `<ellipse cx="0" cy="78" rx="96" ry="13" fill="#05041A" opacity="0.35"/><path d="M-78,-4 h156 l-10,70 q-2,10 -14,10 h-108 q-12,0 -14,-10Z" fill="#4FB6E8"/><path d="M-78,-4 h156 l-3,18 h-150Z" fill="#2E8FC4"/>${[[-44, -22, 32], [0, -40, 40], [44, -22, 32], [-18, -8, 28], [24, -8, 28]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#FFFFFF"/>`).join('')}<circle cx="-10" cy="-50" r="16" fill="#E6EEFB"/><rect x="-26" y="26" width="52" height="30" rx="9" fill="#FFFFFF"/>`;
  const gloves = () => `<ellipse cx="0" cy="78" rx="96" ry="13" fill="#05041A" opacity="0.35"/><path d="M-40,72 v-54 q-30,-14 -36,-40 q-2,-16 12,-14 q12,2 22,26 v-56 q0,-13 12,-13 q12,0 12,13 v-10 q0,-13 12,-13 q12,0 12,13 v12 q0,-12 12,-12 q11,0 11,12 v18 q0,-11 10,-11 q11,0 11,13 v66 q0,18 -14,26 v24Z" fill="#7FE0B8" stroke="#3FB489" stroke-width="5" stroke-linejoin="round"/><rect x="-44" y="58" width="82" height="20" rx="9" fill="#3FB489"/>`;
  const ICON = [bandage, cotton, gloves];
  const strip3 = (xs, vals, col, o = {}) => vals.map((v, i) => put(xs[o.pos ? o.pos[i] : i], 0, 1, `<rect x="-140" y="-46" width="280" height="92" rx="22" fill="${o.fill || '#1C1852'}" stroke="${col}" stroke-width="5"/>${txt(0, 18, v, 50, '#FFFFFF', 700, typeof v === 'number' || /^\d/.test(v) ? MONO : 'Lexend')}`)).join('');

  // ---------- c3-01 .. 03: the box and the three lists ----------
  scene('Bo', 'c3-01', (T, end) => {
    const it = A('c3-01', 1), ev = A('c3-01', 2), pr = W('c3-01', 2, 'price') - 0.2, s0 = A('c3-02', 0), fi = A('c3-02', 1), po = A('c3-02', 2), so = A('c3-03', 0), lk = A('c3-03', 1), wr = A('c3-03', 2), ne = A('c3-03', 3), m = ease(seg(T, s0 - 0.4, s0 + 0.5)), X = [600, 1000, 1400];
    let w = '';
    if (m < 1) w += `<g opacity="${(1 - m).toFixed(3)}">${put(960, 330, Math.min(1, pop(T, 0.2, 1)), `<rect x="-640" y="-240" width="1280" height="420" rx="46" fill="#E8453C"/><rect x="-600" y="-204" width="1200" height="348" rx="30" fill="#FFF6F4"/><rect x="-90" y="-282" width="180" height="54" rx="24" fill="none" stroke="#B5302A" stroke-width="20"/><circle cx="560" cy="-168" r="0" fill="#fff"/>`)}</g>`;
    for (let i = 0; i < 3; i++) {
      const wd = W('c3-01', 1, ['bandages', 'cotton', 'gloves'][i]) - 0.2;
      w += put(560 + i * 400 + (X[i] - 560 - i * 400) * m, 290 - 170 * m, (1.15 - 0.5 * m) * Math.min(1.05, pop(T, wd, 1)), ICON[i]());
      if (m < 1) w += `<g opacity="${(1 - m).toFixed(3)}">${put(560 + i * 400, 440, 1, `<g opacity="${seg(T, ev + i * 0.12, ev + 0.3 + i * 0.12).toFixed(3)}">${txt(-74, 14, '× ' + Q[i], 46, '#2B2470', 800, 'Lexend')}</g><g opacity="${seg(T, pr + i * 0.12, pr + 0.3 + i * 0.12).toFixed(3)}">${txt(82, 14, '₹' + P[i], 46, '#D6336C', 800, 'Lexend')}</g>`)}</g>`;
    }
    if (T > s0 - 0.1) {
      const ro = [['name', N, C.pink], ['qty', Q, C.cyan], ['price', P, C.amber]], q = ease(seg(T, so, so + 1.2)), to = [1, 2, 0], bad = seg(T, lk, lk + 0.3);
      // the lines that hold the positions together
      const lines = seg(T, fi, fi + 0.6);
      if (lines > 0) for (let i = 0; i < 3; i++) { const x1 = X[i] + (X[to[i]] - X[i]) * q; w += `<path d="M${X[i]},270 V${f(270 + 100 * lines)} M${f(X[i])},410 L${f(x1)},${f(410 + 100 * lines)}" stroke="${q > 0.05 ? RED : '#C9C5FF'}" stroke-width="9" stroke-linecap="round"/>`; }
      ro.forEach(([n, v, col], j) => { const k = seg(T, s0 + j * 0.3, s0 + 0.4 + j * 0.3); w += k > 0 ? `<g opacity="${k.toFixed(3)}">${txt(400, 246 + j * 140, n, 48, col, 800, MONO, 'end')}<g transform="translate(0 ${230 + j * 140})">${v.map((s, i) => { const x = j === 2 ? X[i] + (X[to[i]] - X[i]) * q : X[i], z = j === 2 ? 46 * Math.sin(q * Math.PI) * (i === 2 ? 1 : 0.5) : 0, hot = bad > 0 && ((j === 0 && i === 0) || (j === 2 && i === 2)); return put(x, z, hot ? 1.08 : 1, `<rect x="-140" y="-46" width="280" height="92" rx="22" fill="${hot ? '#5A1E3A' : '#1C1852'}" stroke="${hot ? RED : col}" stroke-width="${hot ? 8 : 5}"/>${txt(0, 18, s, 50, '#FFFFFF', 700, j ? MONO : 'Lexend')}`); }).join('')}</g></g>` : ''; });
    }
    return w + cap(T, 1000, 660, po, so - 0.3, 'the position holds it together', C.lilac, 50) + cap(T, 1000, 660, so, lk - 0.1, 'somebody sorts the price list', C.amber, 50) + cap(T, 1000, 660, wr, ne - 0.1, 'bandages for ₹8? wrong!', RED, 54) + cap(T, 1000, 660, ne, end + 1, 'no error message', RED, 54);
  }, { first: true });

  // ---------- c3-04: new word ----------
  scene('Nw', 'c3-04', (T, end) => { const a = A('c3-04', 0), t2 = A('c3-04', 1), n = A('c3-04', 3), c1 = W('c3-04', 4, 'names') - 0.2, l1 = W('c3-04', 4, 'labels') - 0.2, up = ease(seg(T, n - 0.4, n + 0.3));
    let w = put(960 - 450 * up, 120 + 60 * up, 1, `<g transform="translate(-375 0)" opacity="${seg(T, a, a + 0.4).toFixed(3)}">${table({ cols: [{ n: 'qty', w: 240, col: C.cyan, hi: 0.8 * env(T, c1, l1, 0.2, 0.3) }, { n: 'price', w: 260, col: C.amber, hi: 0.8 * env(T, c1, l1, 0.2, 0.3) }], lw: 250, h: 100, fs: 54, rows: N.map((l, i) => ({ l, v: [Q[i], P[i]], hi: env(T, t2 + i * 0.25, n - 0.2, 0.2, 0.3) * 0.7, col: IC[i], lc: T > l1 ? C.pink : '#FFFFFF' })) })}</g>`);
    return w + newWordBlock(T, 'DataFrame', ['a table in Python:', 'columns with names,', 'rows with labels'], n, end + 1, 1420).replace(/^/, '<g transform="translate(0 -100)">') + '</g>'; });

  // ---------- c3-05 .. 13: build, run, read ----------
  const L = ['import pandas as pd', '', 'box = pd.DataFrame({', '    "qty": [12, 5, 40],', '    "price": [20, 30, 8]},', '    index=["Bandage", "Cotton",', '           "Gloves"])', ''];
  scene('Bu', 'c3-05', (T, end) => {
    const a = A('c3-05', 0), im = A('c3-05', 1), al = A('c3-05', 2), d = A('c3-06', 0), ky = A('c3-06', 1), va = A('c3-06', 2), ix = A('c3-07', 0), i2 = A('c3-07', 1), sit = A('c3-07', 2), pr = A('c3-08', 0), rd = A('c3-09', 0), rw = A('c3-09', 1), co = A('c3-09', 2), ta = A('c3-10', 0), br = A('c3-10', 1), al2 = A('c3-10', 2), se = A('c3-10', 3), sb = A('c3-11', 0), gu = A('c3-11', 1), an = A('c3-12', 0), f1 = A('c3-12', 1), f2 = A('c3-12', 2), nc = A('c3-12', 3), rem = A('c3-13', 0), srt = A('c3-13', 1), gl = A('c3-13', 2), al3 = A('c3-13', 3);
    const l8 = T < ta ? cut('print(box)', seg(T, pr - 0.5, pr + 0.2)) : T < sb ? 'print(box' + cut('["price"]', seg(T, br, br + 0.9)) + ')' : T < rem ? 'print(box["price"]' + cut('["Cotton"]', seg(T, sb + 0.4, sb + 1.6)) + ')' : T < srt ? 'print(box' + ')' : 'print(box' + cut('.sort_values("price")', seg(T, srt, srt + 1.4)) + ')';
    const r1 = pr + 0.8, r2 = br + 1.6, r3 = an - 0.3, r4 = srt + 1.9, lines = [cut(L[0], seg(T, im, im + 1.4)), '', cut(L[2], seg(T, d, d + 1.8)), cut(L[3], seg(T, ky, ky + 1.2)), cut(L[4], seg(T, ky + 1.3, ky + 2.5)), cut(L[5], seg(T, i2, i2 + 1.4)), cut(L[6], seg(T, i2 + 1.4, i2 + 1.9)), l8];
    const run = [r1, r2, r3, r4], out = T > r4 ? ['         qty  price', 'Gloves    40      8', 'Bandage   12     20', 'Cotton     5     30'] : T > r3 && T < rem ? ['30', '', '', ''] : T > r2 && T < sb ? ['Bandage    20', 'Cotton     30', 'Gloves      8', 'Name: price, dtype: int64'] : T > r1 && T < ta ? ['         qty  price', 'Bandage   12     20', 'Cotton     5     30', 'Gloves    40      8'] : ['', '', '', ''];
    const on = run.reduce((s, r) => s + env(T, r - 0.2, r + 1.4, 0.15, 0.3), 0), t0 = T > r4 ? r4 : T > r3 ? r3 : T > r2 ? r2 : r1;
    let w = desk(T, a - 0.8, { px: 400, ps: 0.76, title: 'firstaid.py', lines, bar: on > 0 ? 7 : null, barK: E.clamp(on), press: run.reduce((s, r) => s + press(T, r - 0.2), 0), hi: [{ line: 0, a: 17, b: 19, col: C.amber, k: env(T, al, d, 0.2, 0.3) }, { line: 3, a: 4, b: 9, col: C.cyan, k: env(T, ky + 0.8, va + 1, 0.2, 0.3) }, { line: 4, a: 4, b: 11, col: C.amber, k: env(T, ky + 2.2, va + 1.4, 0.2, 0.3) }], rows: out.map((s) => ({ s, k: seg(T, t0, t0 + 0.3) })) }, 4, 300);
    // the table on the right, made column by column
    const TXx = 1050, ck = [seg(T, ky + 0.3, ky + 0.7), seg(T, ky + 1.6, ky + 2)], lk = seg(T, sit - 0.6, sit), sq = ease(seg(T, r4 + 0.1, r4 + 1.3)), to = [1, 2, 0];
    if (T > d + 1) w += put(TXx, 150, 1, `<g opacity="${seg(T, d + 1, d + 1.5).toFixed(3)}">${table({ cols: [{ n: 'qty', w: 230, col: C.cyan, k: ck[0] }, { n: 'price', w: 260, col: C.amber, k: ck[1], hi: env(T, co, ta - 0.1, 0.2, 0.3) + env(T, br, sb - 0.1, 0.2, 0.3) + env(T, f1, rem - 0.1, 0.2, 0.3) + env(T, srt + 0.8, end + 1, 0.2, 0.3) * 0.6 }], lw: 250, h: 104, fs: 52, lk, cell: [1, 1, env(T, f2 + 0.5, rem - 0.1, 0.2, 0.3)], rows: N.map((l, i) => ({ l, v: [Q[i], P[i]], y: i + (to[i] - i) * sq, vo: [seg(T, va + i * 0.15, va + 0.3 + i * 0.15), seg(T, va + 0.5 + i * 0.15, va + 0.8 + i * 0.15)], hi: (i === 1 ? env(T, rw, co - 0.1, 0.2, 0.3) + env(T, f2, rem - 0.1, 0.2, 0.3) : 0) + (i === 2 ? env(T, gl, end + 1, 0.2, 0.3) : 0), col: i === 2 ? C.mint : C.pink })) })}</g>`);
    const X = 1420, c = (x0, x1, s, col, z = 48) => cap(T, X, 660, x0, x1, s, col, z);
    w += shown(T, X, 330, im, d + 0.9, `${pillBox(620, 260, C.pink)}${txt(0, -20, 'pandas', 96, C.pink, 800, 'Lexend')}${T > al ? txt(0, 76, 'short name: pd', 52, C.amber, 700, 'Lexend') : txt(0, 76, 'a library for tables', 48, '#FFFFFF', 600, 'Lexend')}`);
    if (T > gu && T < an - 0.3) w += put(400, 715, Math.min(1.1, pop(T, gu, 0.9)), `<circle r="52" fill="${C.amber}"/>${txt(0, 28, '?', 80, '#14113F', 800, 'Lexend')}`);
    return w + c(ky + 0.6, va - 0.1, 'key = name of the column', C.cyan, 46) + c(va, ix - 0.1, 'list = the values in it', C.amber, 46) + c(sit, pr - 0.6, 'a label for every row', C.pink) + c(A('c3-08', 2), rd - 0.1, 'the same picture', C.mint) + c(rw, co - 0.1, 'a row: one item', C.pink, 50) + c(co, ta - 0.1, 'a column: one question', C.amber, 50) + c(al2, se - 0.1, 'the labels come with it', C.pink) + c(se, sb - 0.1, 'one column = a Series', C.amber, 50) + c(gu, an - 0.4, 'Make a guess', C.amber, 56) + c(f1, f2 - 0.1, 'first the column', C.amber, 50) + c(f2, nc - 0.1, 'then the label', C.pink, 50) + c(nc, rem - 0.1, 'no counting of positions', C.mint, 48) + c(gl, al3 - 0.1, 'the quantity goes with it', C.mint, 46) + c(al3, end + 1, 'every row stays together', C.mint, 48);
  });

  // ---------- c3-14: exam note ----------
  scene('Ex', 'c3-14', (T) => K.examNote(T, 'pandas tables', [['DataFrame', 'a table', A('c3-14', 1)], ['Series', 'one column of it', A('c3-14', 2)], ['Index', 'the labels of the rows', A('c3-14', 3)]], A('c3-14', 0) - 0.2, { x: -160 }));

  // ---------- c3-15: your turn (no answer shown) ----------
  scene('Yt', 'c3-15', (T, end) => {
    const s0 = A('c3-15', 0), a = A('c3-15', 1), c1 = A('c3-15', 2), c2 = A('c3-15', 3), q = A('c3-15', 4), b2 = W('c3-15', 1, 'line') - 0.2;
    let w = K.yourTurn(T, s0 - 0.1) + put(230, 250, 1, `<g opacity="${seg(T, a, a + 0.4).toFixed(3)}">${table({ cols: [{ n: '?', w: 200, col: C.cyan, hi: 0 }, { n: '?', w: 200, col: C.amber, hi: env(T, c1, end + 1, 0.2, 0.3) }], lw: 220, h: 100, fs: 52, rows: ['?', '?'].map((l, i) => ({ l, v: ['?', '?'], hi: i === 1 ? env(T, c2, end + 1, 0.2, 0.3) : 0, col: C.pink })) })}</g>`);
    w += shown(T, 1400, 400, b2, end + 1, `${pillBox(820, 170, C.lilac)}${txt(-330, 24, '?', 72, '#FFFFFF', 700, MONO)}${txt(-120, 24, '["?"]', 72, C.amber, 700, MONO)}${txt(170, 24, '["?"]', 72, C.pink, 700, MONO)}`) + shown(T, 1280, 540, c1, end + 1, txt(0, 0, 'column', 48, C.amber, 800, 'Lexend')) + shown(T, 1570, 540, c2, end + 1, txt(0, 0, 'row', 48, C.pink, 800, 'Lexend'));
    return w + cap(T, 960, 710, q, end + 1, 'What will the screen show?', C.amber, 56);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['4-1/c3'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); for (const s of ['bandages', 'cotton', 'gloves']) add(W('c3-01', 1, s) - 0.2, 'pop', 0.3); add(A('c3-02', 0), 'pop', 0.25); add(A('c3-03', 0), 'whoosh', 0.3, 0.9); add(A('c3-03', 2), 'low', 0.35);
    add(A('c3-04', 3), 'title', 0.4); add(A('c3-05', 1), 'key', 0.35); for (const t of [A('c3-06', 0), A('c3-06', 1), A('c3-07', 1), A('c3-08', 0) - 0.4]) add(t, 'key', 0.35);
    for (const r of [A('c3-08', 0) + 0.8, A('c3-10', 1) + 1.6, A('c3-12', 0) - 0.3, A('c3-13', 1) + 1.9]) { add(r - 0.2, 'tap', 0.4); add(r + 0.1, 'chime', 0.3); }
    add(A('c3-09', 1), 'tick', 0.35); add(A('c3-09', 2), 'tick', 0.35); add(A('c3-12', 1), 'tick', 0.35); add(A('c3-12', 2), 'tick', 0.35); add(A('c3-13', 1) + 2, 'whoosh', 0.3, 1);
    add(A('c3-14', 0), 'paper', 0.35, 0.5); add(A('c3-15', 0), 'chime', 0.4);
    return o;
  } };
})();
