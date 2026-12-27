// Chapter 4.2 film "read_csv: the whole file in a single line" (bite c1). The paper of the second shop comes back. The lines fly
// over into a table; every column gets a type. A single question mark on Monday turns the column back into text.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, ease, arrow, table, paper, tagPill, codePanel } = K;
  const S = ['item,qty', 'Soap,40', 'Gel,25', 'Mask,60'], MO = ['item,qty', 'Soap,40', 'Gel,?', 'Mask,60'];
  const type = (s, col) => `<rect x="-98" y="-34" width="196" height="68" rx="34" fill="${col}"/>${txt(0, 16, s, 44, '#14113F', 800, 'Lexend')}`;

  // ---------- c1-01, 02: the old file and the old program ----------
  const OLD = ['import csv', '', 'total = 0', 'with open("sales.csv") as f:', '    rows = csv.DictReader(f)', '    for row in rows:', '        n = int(row["qty"])', '        total = total + n', 'print(total)'];
  scene('Ol', 'c1-01', (T, end) => {
    const sh = A('c1-01', 1), ln = A('c1-01', 2), l0 = A('c1-02', 0), wk = A('c1-02', 1), m = ease(seg(T, l0 - 0.5, l0 + 0.4)), px = 1350 - 0 * m, w1 = ['opened', 'wrote', 'turned'].map((x) => W('c1-02', 0, x) - 0.2), hl = [[2, 4], [5, 5], [6, 6]];
    let w = put(750 + 390 * m - 0, 110, Math.min(1, pop(T, 0.3, 1)), paper('sales.csv', S, { hi: [0, 1, 2, 3].map((i) => (i ? env(T, ln + (i - 1) * 0.3, ln + 0.6 + (i - 1) * 0.3, 0.1, 0.3) : 0)) }));
    w += cap(T, 960, 640, sh, l0 - 0.5, 'from the second shop', C.lilac, 52);
    if (m > 0) w += `<g transform="translate(${f(-900 * (1 - m))} 0)">${put(540, 360, 0.9, codePanel(T, { title: 'sales.py', lines: OLD, bar: null, hi: w1.map((t, j) => ({ line: j === 0 ? 3 : hl[j][0], a: j === 0 ? 0 : j === 1 ? 4 : 8, b: j === 0 ? 28 : j === 1 ? 20 : 27, col: [C.cyan, C.pink, C.amber][j], k: env(T, t, w1[j + 1] || wk, 0.2, 0.3) })) }))}</g>`;
    return w + cap(T, 1350, 640, wk, end + 1, 'a lot of work for a total', C.amber, 48);
  }, { first: true });

  // ---------- c1-03 .. 10: one line, and what it does ----------
  scene('On', 'c1-03', (T, end) => {
    const a = A('c1-03', 0), wr = A('c1-03', 1), nm = W('c1-03', 1, 'name') - 0.2, rs = A('c1-03', 2), df = A('c1-03', 3), hd = A('c1-04', 1), hn = A('c1-04', 2), ro = A('c1-05', 0), cu = A('c1-05', 1), cl = A('c1-06', 0), lo = A('c1-06', 1), on = A('c1-06', 2), nu = A('c1-06', 3), tx = A('c1-06', 4), pr = A('c1-07', 0), al = A('c1-07', 1), lf = A('c1-07', 2), who = A('c1-07', 3), pd = A('c1-08', 0), no = A('c1-08', 1), zc = A('c1-08', 2), to = A('c1-09', 0), tk = A('c1-09', 1), nl = A('c1-09', 2), gu = A('c1-09', 3), an = A('c1-10', 0);
    const l4 = T < to ? cut('print(df)', seg(T, pr - 0.4, pr + 0.3)) : T < tk ? 'print(df' + ')' : 'print(df' + cut('["qty"].sum()', seg(T, tk + 0.3, tk + 2.2)) + ')', r1 = pr + 0.7, r2 = an - 0.2;
    const out = T > r2 ? ['125', '', '', ''] : T > r1 && T < to + 0.2 ? ['   item  qty', '0  Soap   40', '1   Gel   25', '2  Mask   60'] : ['', '', '', ''], ba = env(T, r1 - 0.2, r1 + 1.4, 0.15, 0.3) + env(T, r2 - 0.2, end + 1, 0.15, 0.3);
    let w = desk(T, a - 0.8, { px: 400, ps: 0.78, title: 'sales.py', lines: [cut('import pandas as pd', seg(T, a, a + 0.8)), '', cut('df = pd.read_csv("sales.csv")', seg(T, wr, wr + 2.6)), l4], bar: ba > 0 ? 3 : null, barK: ba, press: press(T, r1 - 0.2) + press(T, r2 - 0.2), hi: [{ line: 2, a: 5, b: 16, col: C.cyan, k: env(T, wr + 1.4, nm, 0.2, 0.3) }, { line: 2, a: 17, b: 28, col: C.amber, k: env(T, nm, rs, 0.2, 0.3) }, { line: 2, a: 0, b: 2, col: C.pink, k: env(T, df, hd, 0.2, 0.3) }], rows: out.map((s) => ({ s, k: s ? seg(T, T > r2 ? r2 : r1, (T > r2 ? r2 : r1) + 0.3) : 0 })) }, 4, 270);
    // the paper on the left of the picture area, the table grows from it
    const pg = 1 - seg(T, pr - 0.6, pr - 0.1), TX0 = 1290 - 140 * ease(seg(T, pr - 0.5, pr + 0.2)), TY = 230;
    if (pg > 0) w += `<g opacity="${pg.toFixed(3)}">${put(820, 150, 0.86 * Math.min(1, pop(T, a - 0.4, 1)), paper('sales.csv', S, { hi: [env(T, hd, ro, 0.2, 0.3), ...[0, 1, 2].map((i) => env(T, cu + i * 0.7, cu + 0.7 + i * 0.7, 0.1, 0.2))] }))}</g>`;
    if (T > rs) w += shown(T, 0, 0, rs, end + 1, '') + `<g opacity="${seg(T, rs, rs + 0.4).toFixed(3)}" transform="translate(${f(TX0)} ${TY})">${table({ cols: [{ n: 'item', w: 230, col: C.pink, k: seg(T, hd + 0.8, hd + 1), hi: env(T, lo, on, 0.1, 0.2) }, { n: 'qty', w: 210, col: C.cyan, k: seg(T, hd + 0.8, hd + 1), hi: env(T, on, tx, 0.2, 0.3) + env(T, tk, end + 1, 0.2, 0.3) }], lw: 100, h: 98, fs: 50, lfont: MONO, rows: ['0', '1', '2'].map((l, i) => { const t0 = cu + 0.5 + i * 0.7, g = seg(T, r1, r1 + 0.3); return { l, lc: '#C9C5FF', lk: T < r1 ? 0 : g, v: S[i + 1].split(','), vo: [seg(T, t0, t0 + 0.15), seg(T, t0, t0 + 0.15)], hi: 0 }; }) })}</g>`;
    // flying words: header, then the lines
    const flyTxt = (s, i, t0, x1, y1) => { const k = ease(seg(T, t0, t0 + 0.8)); return k > 0 && k < 1 ? s.split(',').map((q, j) => put(890 + j * 130 + (x1[j] - 890 - j * 130) * k, 236 + i * 62 + (y1 - 16 - 236 - i * 62) * k, 1, `<rect x="${-20 - q.length * 14}" y="-34" width="${40 + q.length * 28}" height="68" rx="20" fill="${i ? C.amber : C.pink}"/>${txt(0, 16, q, 44, '#14113F', 800, MONO)}`)).join('') : ''; };
    w += flyTxt(S[0], 0, hd + 0.1, [1560, 1760], TY + 64); for (let i = 0; i < 3; i++) w += flyTxt(S[i + 1], i + 1, cu - 0.2 + i * 0.7, [1560, 1760], TY + 162 + i * 98);
    // the lens and the type tags
    const lx = TX0 + 215 + 220 * ease(seg(T, on - 0.4, on + 0.2)), lk = env(T, cl + 0.6, tx + 0.6, 0.3, 0.3);
    if (lk > 0) w += `<g opacity="${lk.toFixed(3)}" transform="translate(${f(lx)} ${f(TY + 235 + 70 * Math.sin((T - cl) * 2.4))})"><circle r="62" fill="#FFFFFF" fill-opacity="0.14" stroke="#FFFFFF" stroke-width="10"/><path d="M44,44 L92,92" stroke="#FFFFFF" stroke-width="18" stroke-linecap="round"/></g>`;
    w += put(TX0 + 230, TY - 52, Math.min(1.05, pop(T, tx, 0.9)), type('text', C.pink)) + put(TX0 + 440, TY - 52, Math.min(1.05, pop(T, nu, 0.9)), type('number', C.cyan));
    // the index: who wrote these numbers?
    const ik = env(T, lf, to - 0.2, 0.2, 0.3); if (ik > 0) w += `<rect x="${f(TX0 + 8)}" y="${TY + 102}" width="92" height="288" rx="22" fill="none" stroke="${C.amber}" stroke-width="8" opacity="${ik.toFixed(3)}"/>` + arrow(TX0 - 130, TY + 246, TX0 - 16, TY + 246, C.amber, seg(T, lf, lf + 0.5) * (T < to - 0.2 ? 1 : 0));
    const X = 1370, c = (x0, x1, s, col, z = 48) => cap(T, X, 704, x0, x1, s, col, z);
    if (T > gu && T < r2) w += put(400, 565, Math.min(1.1, pop(T, gu, 0.9)), `<circle r="52" fill="${C.amber}"/>${txt(0, 28, '?', 80, '#14113F', 800, 'Lexend')}`);
    return w + c(wr, rs - 0.1, 'one line for everything', C.mint) + c(df, hd - 0.3, 'df: short for DataFrame', C.pink) + c(hn, ro - 0.1, 'header = column names', C.pink) + c(ro, cl - 0.1, 'a line = a row', C.amber, 52) + c(cl + 0.6, nu - 0.1, 'what is in this column?', '#FFFFFF') + c(nu, tx - 0.1, 'only numbers', C.cyan, 52) + c(tx, pr - 0.3, 'names stay text', C.pink, 52) + c(who, pd - 0.1, 'Who wrote these?', C.amber, 52) + c(pd, zc - 0.1, 'pandas counts the rows', C.mint) + c(zc, to - 0.1, 'it starts at zero', C.amber, 52) + c(nl, gu - 0.1, 'no loop, no int', C.mint, 52) + c(gu, r2 - 0.1, 'Make a guess', C.amber, 56) + c(an + 0.3, end + 1, 'the same answer', C.mint, 54);
  });

  // ---------- c1-11 .. 14: the strange value ----------
  scene('Mo', 'c1-11', (T, end) => {
    const a = A('c1-11', 0), mo = A('c1-11', 1), nb = A('c1-11', 2), r = A('c1-12', 0), th = A('c1-12', 1), ne = A('c1-13', 0), be = A('c1-13', 1), an = A('c1-13', 2), no = A('c1-14', 0), ha = A('c1-14', 1), af = A('c1-14', 2), cl = A('c1-14', 3), m = ease(seg(T, r - 0.6, r + 0.2)), o2 = 1 - seg(T, ha - 0.4, ha);
    let w = '';
    if (o2 > 0) {
      w += `<g opacity="${o2.toFixed(3)}">`;
      if (T > r - 0.6) w += `<g transform="translate(${f(-800 * (1 - m))} 0)">${desk(T, r - 2, { px: 400, ps: 0.78, title: 'sales.py', lines: ['import pandas as pd', '', 'df = pd.read_csv("' + (T < r + 0.8 ? 'sales' : cut('monday', seg(T, r + 0.8, r + 1.6))) + '.csv")', 'print(df["qty"].sum())'], bar: T > ne - 0.4 ? 3 : null, barK: seg(T, ne - 0.4, ne - 0.2), press: press(T, ne - 0.5), hi: [{ line: 2, a: 17, b: 29, col: C.amber, k: env(T, r + 1.6, th + 1, 0.2, 0.3) }], rows: [{ s: '40?60', k: seg(T, ne, ne + 0.3) }] }, 1, 320)}</g>`;
      w += put(750 + 190 * m, 130, (1 - 0.1 * m) * Math.min(1, pop(T, a, 1)), paper('monday.csv', MO, { hi: [0, 0, env(T, nb, th, 0.2, 0.3) + env(T, be, an, 0.2, 0.3), 0], hc: { 2: '#FFA3A3' } }));
      // the column and its type
      const chips = ['40', '?', '60'], jn = ease(seg(T, an + 0.4, an + 1.3));
      if (T > be) w += chips.map((s, i) => put(1610, 250 + i * 110, Math.min(1, pop(T, be + 0.2 + i * 0.12, 0.9)) * (1 - 0.0 * jn), `<rect x="-90" y="-44" width="180" height="88" rx="22" fill="${s === '?' ? '#FF9A9A' : C.pink}"/>${txt(0, 18, `'${s}'`, 50, '#14113F', 800, MONO)}`)).join('') + put(1610, 150, Math.min(1.05, pop(T, be + 0.6, 0.9)), type('text', C.pink));
      if (T > an) w += shown(T, 1500, 640, an + 0.6, end + 1, `${pillBox(520, 130, RED)}<text x="0" y="26" text-anchor="middle" font-family="${MONO}" font-weight="800" font-size="78" fill="#FFFFFF">40<tspan fill="#FF9A9A">?</tspan>60</text>`);
      if (T > th && T < ne - 0.3) w += put(400, 548, Math.min(0.9, pop(T, th, 0.9)), `<circle r="52" fill="${C.amber}"/>${txt(0, 28, '?', 80, '#14113F', 800, 'Lexend')}`);
      w += cap(T, 960, 620, nb, r - 0.6, 'nobody counted the gel', C.amber, 52) + cap(T, 1360, 640, th, ne - 0.4, 'an error? a number?', C.amber, 52) + cap(T, 440, 770, no, ha - 0.4, 'no error, just nonsense', RED, 48) + '</g>';
    }
    if (T > ha - 0.1) {
      const st = (x, t0, s, col, art) => shown(T, x, 330, t0, end + 1, `${pillBox(480, 360, col)}${art}${txt(0, 130, s, 52, col, 800, 'Lexend')}`), eye = `<path d="M-90,-20 Q0,-110 90,-20 Q0,70 -90,-20Z" fill="#FFFFFF"/><circle cy="-20" r="34" fill="#4B3FB0"/><circle cy="-20" r="15" fill="#14113F"/>`;
      w += st(400, af, 'read', C.cyan, `<g transform="translate(-70 -130) scale(0.36)">${paper('', MO)}</g>`) + st(960, W('c1-14', 2, 'look') - 0.2, 'look', C.amber, eye) + st(1520, W('c1-14', 2, 'count') - 0.2, 'then count', C.mint, txt(0, 20, 'sum()', 88, '#FFFFFF', 800, MONO)) + arrow(655, 330, 705, 330, '#C9C5FF', seg(T, W('c1-14', 2, 'look') - 0.2, W('c1-14', 2, 'look') + 0.2)) + arrow(1215, 330, 1265, 330, '#C9C5FF', seg(T, W('c1-14', 2, 'count') - 0.2, W('c1-14', 2, 'count') + 0.2)) + cap(T, 960, 640, cl, end + 1, 'cleaning: coming in chapter 4.4', C.lilac, 46);
    }
    return w;
  });

  // ---------- c1-15: exam note ----------
  scene('Ex', 'c1-15', (T) => K.examNote(T, 'reading a file with pandas', [['pd.read_csv()', 'a file becomes a table', A('c1-15', 1)], ['First line', 'names of the columns', A('c1-15', 2)], ['Only numbers', 'a column of numbers', A('c1-15', 3)]], A('c1-15', 0) - 0.2, { x: -130 }));

  // ---------- c1-16: your turn (no answer shown) ----------
  scene('Yt', 'c1-16', (T, end) => {
    const s0 = A('c1-16', 0), a = A('c1-16', 1), n = A('c1-16', 2), ad = A('c1-16', 3), q = A('c1-16', 4);
    return K.yourTurn(T, s0 - 0.1) + put(430, 260, 0.95 * Math.min(1, pop(T, a, 1)), paper('?.csv', ['????,???', '???,??', '????,??'])) + arrow(880, 400, 1010, 400, C.amber, seg(T, a + 0.8, a + 1.3))
      + `<g opacity="${seg(T, a + 1, a + 1.4).toFixed(3)}" transform="translate(1060 260)">${table({ cols: [{ n: '?', w: 220, col: C.pink }, { n: '?', w: 220, col: C.cyan, hi: env(T, n, end + 1, 0.2, 0.3) }], lw: 90, h: 96, fs: 50, rows: [0, 1].map(() => ({ l: '', v: ['?', '?'] })) })}</g>` + cap(T, 960, 710, q, end + 1, 'What will the screen show?', C.amber, 56);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['4-2/c1'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); add(0.5, 'paper', 0.3, 0.5); add(A('c1-02', 0) - 0.4, 'whoosh', 0.3, 0.8); add(A('c1-03', 0), 'key', 0.3); add(A('c1-03', 1), 'key', 0.35); add(A('c1-03', 1) + 1.2, 'key', 0.3); add(A('c1-03', 2), 'pop', 0.3);
    add(A('c1-04', 1), 'whoosh', 0.25, 0.7); for (let i = 0; i < 3; i++) add(A('c1-05', 1) + 0.5 + i * 0.7, 'pop', 0.3); add(A('c1-06', 3), 'pop', 0.35); add(A('c1-06', 4), 'pop', 0.35); add(A('c1-07', 0) + 0.5, 'tap', 0.4); add(A('c1-07', 0) + 0.8, 'chime', 0.3); add(A('c1-07', 2), 'tick', 0.35);
    add(A('c1-09', 1), 'key', 0.35); add(A('c1-10', 0) - 0.4, 'tap', 0.4); add(A('c1-10', 0) - 0.1, 'chime', 0.4); add(A('c1-11', 1), 'paper', 0.35, 0.5); add(A('c1-12', 0) + 0.8, 'key', 0.35); add(A('c1-13', 0) - 0.5, 'tap', 0.4); add(A('c1-13', 0), 'low', 0.35); add(A('c1-13', 2) + 0.6, 'low', 0.3);
    add(A('c1-14', 2), 'pop', 0.3); add(W('c1-14', 2, 'look') - 0.2, 'pop', 0.3); add(W('c1-14', 2, 'count') - 0.2, 'pop', 0.3); add(A('c1-15', 0), 'paper', 0.35, 0.5); add(A('c1-16', 0), 'chime', 0.4);
    return o;
  } };
})();
