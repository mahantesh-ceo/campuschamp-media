// Chapter 3.5 film "CSV files: every row is a dictionary" (bite c3). A sheet of plain text lies on the left; its header
// line becomes the labels of a small cabinet, and every next line fills it. Values keep their quote marks until int() takes them off.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, newWordBlock, rajPill, ease, cross, arrow, fly } = K;
  const ROWS = [['Soap', '40'], ['Gel', '25'], ['Mask', '60']], INK = '#2B2470', PX = 400, SC = 0.78, py = 318;
  const FW = 420, LH = 78;
  // the sheet of text: rows of [a, b]; lit(i) 0..1 per line, comma glow, hide(i): line is gone up to the cabinet
  function sheet(T, o = {}) {
    const L = o.lines || [['item', 'qty'], ...ROWS], H = L.length * LH + 92, w = o.w || FW, cw = 46 * 0.6; let s = `<rect x="${-w / 2 + 8}" y="${-H / 2 + 12}" width="${w}" height="${H}" rx="14" fill="#05041A" opacity="0.4"/><path d="M${-w / 2},${-H / 2} h${w - 56} l56,56 v${H - 56} h${-w}Z" fill="#FFFDF6"/><path d="M${w / 2 - 56},${-H / 2} v56 h56Z" fill="#D9DDF0"/>${txt(-w / 2 + 28, -H / 2 + 48, o.name || 'sales.csv', 32, '#8B87C9', 700, MONO, 'start')}`;
    L.forEach((r, i) => {
      const y = -H / 2 + 92 + i * LH + 26, k = o.ink ? o.ink(i) : 1, g = o.lit ? E.clamp(o.lit(i)) : 0; if (k <= 0) return;
      if (g > 0) s += `<rect x="${-w / 2 + 14}" y="${y - 45}" width="${w - 28}" height="64" rx="12" fill="${i === 0 ? C.pink : C.amber}" opacity="${(0.45 * g).toFixed(3)}"/>`;
      const str = r.join(','), n = Math.ceil(str.length * Math.min(1, k)); let x = -w / 2 + 34;
      [...str.slice(0, n)].forEach((ch) => { const cm = ch === ',', gl = cm ? (o.comma || 0) : 0; if (gl > 0) s += `<circle cx="${f(x + cw / 2)}" cy="${y - 4}" r="${f(26 * gl)}" fill="${C.amber}" opacity="0.85"/>`; s += txt(x + cw / 2, y, ch, 46, cm ? '#C0392B' : i === 0 ? '#B3127A' : INK, 700, MONO); x += cw; });
    });
    return s;
  }
  // the row as a small cabinet: labels from the header, values with or without quote marks
  const CW = 500, val = (s, q, big = 1) => `<rect x="-104" y="-42" width="208" height="84" rx="16" fill="${q ? '#FFD98A' : C.mint}"/>${txt(0, 18, q ? `'${s}'` : s, 50 * big, '#14113F', 800, MONO)}`;
  const drawer = (key, inner, lit = 0) => `<rect x="${-CW / 2 + 6}" y="-54" width="${CW}" height="124" rx="24" fill="#05041A" opacity="0.35"/><rect x="${-CW / 2}" y="-62" width="${CW}" height="124" rx="24" fill="${E.mix('#2B2470', C.pink, 0.3 * lit)}" stroke="${E.mix('#6E67E0', C.pink, lit)}" stroke-width="${f(5 + 3 * lit)}"/><rect x="${-CW / 2 + 24}" y="-40" width="196" height="80" rx="14" fill="#FFFDF6"/><rect x="${-CW / 2 + 24}" y="-40" width="16" height="80" rx="8" fill="${C.pink}"/>${key ? txt(-CW / 2 + 128, 18, key, 52, '#B3127A', 800, MONO) : ''}<rect x="${CW / 2 - 246}" y="-46" width="222" height="92" rx="16" fill="#0A0920"/>${inner ? put(CW / 2 - 135, 0, 0.98, inner) : ''}`;
  const shop = `<ellipse cx="0" cy="150" rx="250" ry="16" fill="#05041A" opacity="0.4"/><rect x="-200" y="-70" width="400" height="220" rx="10" fill="#E8EDFA"/><rect x="-60" y="10" width="120" height="140" rx="8" fill="#8FA3C4"/><rect x="-176" y="10" width="92" height="80" rx="8" fill="#BFE6FF"/><rect x="84" y="10" width="92" height="80" rx="8" fill="#BFE6FF"/>${[0, 1, 2, 3, 4, 5].map((i) => `<path d="M${-222 + i * 74},-70 h74 v40 a37,30 0 0 1 -74,0Z" fill="${i % 2 ? '#FFFFFF' : C.mint}"/>`).join('')}<rect x="-150" y="-140" width="300" height="70" rx="12" fill="#14113F"/>${txt(0, -90, 'Second shop', 40, '#FFFFFF', 800, 'Lexend')}`;

  // ---------- c3-01 .. 03: the file ----------
  scene('Fi', 'c3-01', (T, end) => {
    const sd = A('c3-01', 1), nm = A('c3-01', 2), lk = A('c3-02', 0), tx = A('c3-02', 1), ln = A('c3-02', 2), cm = W('c3-02', 2, 'comma') - 0.2, wy = A('c3-02', 3), hd = A('c3-03', 0), h1 = A('c3-03', 1), nmz = A('c3-03', 2), it = A('c3-03', 3);
    const gone = 1 - seg(T, lk - 0.5, lk - 0.1), k = ease(seg(T, sd + 0.6, sd + 2.0)), z = ease(seg(T, lk - 0.3, lk + 0.5));
    let w = '';
    if (gone > 0) w += `<g opacity="${gone.toFixed(3)}">${put(400, 480, Math.min(1, pop(T, 0.4, 1)), shop)}${put(1500, 520, 1.1 * Math.min(1, pop(T, sd, 1)), rajPill)}</g>`;
    if (T > sd + 0.4) { const x = 420 + (1420 - 420) * k, y = 400 - 240 * Math.sin(Math.PI * k) - 110 * k; w += put(x + (560 - x) * z, y + (370 - y) * z, (0.5 + 0.58 * z) * Math.min(1, pop(T, sd + 0.4, 0.8)), sheet(T, { ink: (i) => (T < lk ? 0 : seg(T, tx - 0.4 + i * 0.3, tx + 0.1 + i * 0.3)), comma: env(T, cm, hd, 0.3, 0.3), lit: (i) => (T > ln && T < cm ? env(T, ln + i * 0.3, ln + 0.4 + i * 0.3, 0.1, 0.2) : 0) + (i === 0 ? seg(T, h1 - 0.1, h1 + 0.3) : 0) })); }
    w += cap(T, 960, 660, nm, lk - 0.5, 'sales.csv', C.amber, 56);
    w += newWordBlock(T, 'CSV', ['comma-separated values', 'a table, saved as text'], wy, hd - 0.1, 1400);
    w += shown(T, 1400, 220, h1, end + 1, `${pillBox(520, 110, C.pink)}${txt(0, 20, 'the header', 58, C.pink, 800, 'Lexend')}`) + arrow(1130, 226, 800, 240, C.pink, seg(T, h1 + 0.2, h1 + 0.7));
    w += shown(T, 1270, 420, it, end + 1, `${pillBox(260, 100, C.lilac)}${txt(0, 18, 'item', 54, '#FFFFFF', 800, MONO)}`) + shown(T, 1560, 420, W('c3-03', 3, 'quantity') - 0.2, end + 1, `${pillBox(260, 100, C.lilac)}${txt(0, 18, 'qty', 54, '#FFFFFF', 800, MONO)}`) + cap(T, 1410, 560, nmz, end + 1, 'the names of the columns', C.pink, 46);
    return w;
  }, { first: true });

  // ---------- c3-04 .. 08: open, read, print ----------
  const LA = ['import csv', '', 'with open("sales.csv") as f:', '    rows = csv.DictReader(f)', '    for row in rows:', '        print(row)'];
  const SX = 1090, SY = 310, DX = 1590, D1 = 240, D2 = 380;
  const cab = (T, h1, h2, v1, v2, lit = 0) => put(DX, D1, 1, drawer(h1, v1, lit)) + put(DX, D2, 1, drawer(h2, v2, lit));
  scene('Rd', 'c3-04', (T, end) => {
    const a = A('c3-04', 0), wi = A('c3-04', 1), cl = A('c3-04', 2), r0 = A('c3-05', 0), r1 = A('c3-05', 1), r2 = A('c3-05', 2), h0 = A('c3-06', 0), h1 = A('c3-06', 1), n0 = A('c3-06', 2), be = A('c3-06', 3), l0 = A('c3-07', 0), l1 = A('c3-07', 1), o0 = A('c3-08', 0), hd = A('c3-08', 1), nb = A('c3-08', 2), qm = A('c3-08', 3);
    const lines = [cut(LA[0], seg(T, a, a + 0.7)), '', cut(LA[2], seg(T, a + 0.7, a + 2.2)), cut(LA[3], seg(T, r1, r1 + 1.6)), cut(LA[4], seg(T, l0, l0 + 1.2)), cut(LA[5], seg(T, l1, l1 + 0.7))];
    const run = o0 - 0.4, ot = ROWS.map((_, i) => o0 + 0.2 + i * 0.7), O = ROWS.map(([n, q]) => `{'item': '${n}', 'qty': '${q}'}`), qg = seg(T, qm - 0.1, qm + 0.3);
    let cur = -1; ot.forEach((t, i) => { if (T > t - 0.4) cur = i; });
    let w = desk(T, a - 0.8, { px: PX, ps: SC, title: 'sales.py', lines, bar: T > run ? 5 : null, barK: env(T, run, end + 1, 0.15, 0.3), press: press(T, run), hi: [{ line: 2, a: 0, b: 4, col: C.pink, k: env(T, wi, r0, 0.2, 0.3) }, { line: 2, a: 26, b: 27, col: C.amber, k: env(T, W('c3-04', 0, 'call') - 0.1, wi, 0.2, 0.3) }], rows: O.map((s, i) => { const p = s.indexOf(`'${ROWS[i][1]}'`); return { s, k: seg(T, ot[i], ot[i] + 0.3), rng: [{ a: p, b: p + 4, k: qg, col: C.amber }] }; }) }, 3, py);
    // the sheet; a folder light that goes off when the block ends
    w += put(SX, SY, 0.92 * Math.min(1, pop(T, a - 0.4, 1)), sheet(T, { lit: (i) => (i === 0 ? env(T, h0, n0, 0.2, 0.3) : i === 1 ? env(T, n0, l0, 0.2, 0.3) + (cur === 0 ? 1 : 0) : cur === i - 1 ? 1 : 0) }));
    w += shown(T, SX, 560, a + 1.6, r0 - 0.1, `${pillBox(170, 88, C.amber)}${txt(0, 18, 'f', 56, C.amber, 800, MONO)}`);
    // header names fly to the labels, then the first line falls in
    const k1 = seg(T, h1 - 0.4, h1 + 0.5), k2 = seg(T, h1, h1 + 0.9), v1 = seg(T, n0 + 1.2, n0 + 2.0), v2 = seg(T, n0 + 1.6, n0 + 2.4), vis = pop(T, h0, 1);
    if (T > h0) {
      const now = cur >= 0 ? ROWS[cur] : ROWS[0], full = cur >= 0 ? 1 : 0;
      w += `<g opacity="${Math.min(1, vis).toFixed(3)}">${cab(T, k1 >= 1 ? 'item' : '', k2 >= 1 ? 'qty' : '', full || v1 >= 1 ? val(now[0], 1) : '', full || v2 >= 1 ? val(now[1], 1) : '', env(T, be, l0, 0.2, 0.3) + env(T, hd, nb, 0.2, 0.3))}</g>`;
      const lab = (s) => txt(0, 18, s, 52, '#FF8AD0', 800, MONO), hy = 236;
      if (k1 > 0 && k1 < 1) w += fly(SX - 110, hy, DX - 122, D1, k1, lab('item'), 50); if (k2 > 0 && k2 < 1) w += fly(SX + 30, hy, DX - 122, D2, k2, lab('qty'), 50);
      if (v1 > 0 && v1 < 1) w += fly(SX - 110, hy + 72, DX + 115, D1, v1, val('Soap', 1), 50); if (v2 > 0 && v2 < 1) w += fly(SX + 30, hy + 72, DX + 115, D2, v2, val('40', 1), 50);
    }
    const CX2 = 1370, c = (t0, t1, s, col, z = 48) => cap(T, CX2, 640, t0, t1, s, col, z);
    w += cap(T, CX2, 680, cl, r0 - 0.1, 'with closes the file', C.pink, 48) + shown(T, 1590, 310, r1, h0 - 0.1, `${pillBox(480, 170, C.cyan)}${txt(0, -8, 'DictReader', 58, C.cyan, 800, MONO)}${txt(0, 52, 'dictionary reader', 38, '#FFFFFF', 600, 'Lexend', 'middle', seg(T, r2, r2 + 0.3))}`);
    return w + c(h1, n0 - 0.1, 'header = the keys', C.pink) + c(be, l0 - 0.1, 'a line = a dictionary', C.mint) + c(hd, nb - 0.1, 'the header is the keys', C.pink) + c(qm, end + 1, "'40' has quote marks", C.amber);
  });

  // ---------- c3-09 .. 13: the total ----------
  const LB = ['import csv', '', 'total = 0', 'with open("sales.csv") as f:', '    rows = csv.DictReader(f)', '    for row in rows:', '        n = row["qty"]', '        total = total + n', 'print(total)'];
  scene('To', 'c3-09', (T, end) => {
    const z = W('c3-09', 1, 'zero') - 0.3, nq = A('c3-09', 2), ad = W('c3-09', 2, 'add') - 0.2, gu = A('c3-10', 0), er = A('c3-11', 0), te = A('c3-11', 1), nt = A('c3-11', 2), lo = A('c3-11', 3), no = A('c3-11', 4), fx = A('c3-12', 0), pi = A('c3-12', 1), nw = A('c3-12', 2), w0 = A('c3-13', 0), w1 = A('c3-13', 1), an = A('c3-13', 2);
    const t2 = W('c3-13', 1, 'gel') - 0.4, t3 = W('c3-13', 1, 'mask') - 0.4, rt = [w1, t2, t3], fix = seg(T, pi - 0.1, pi + 0.7), nl = fix > 0 ? '        n = int(row["qty"])' : LB[6];
    const lines = [LB[0], '', cut(LB[2], seg(T, z, z + 0.7)), LB[3], LB[4], LB[5], T < pi ? cut(LB[6], seg(T, nq + 0.2, nq + 1.4)) : nl, cut(LB[7], seg(T, ad, ad + 1.3)), cut(LB[8], seg(T, ad + 1.3, ad + 1.8))];
    const runs = [er - 0.4, w0 + 0.2]; let bar = null; if (T > er - 0.4 && T < fx) bar = 7; if (T > w1) { let c = 0; rt.forEach((t, i) => { if (T > t) c = i; }); bar = T > an - 0.2 ? 8 : T < rt[c] + 0.5 ? 6 : 7; }
    const red = env(T, er, fx + 0.6, 0.2, 0.3), ok = seg(T, an, an + 0.3);
    let w = desk(T, A('c3-09', 0) - 0.8, { px: PX, ps: SC, title: 'sales.py', lines, bar, barK: bar == null ? 0 : 1, press: runs.reduce((q, t) => q + press(T, t), 0), hi: [{ line: 6, a: 12, b: 22, col: C.pink, k: env(T, nq + 1.4, ad, 0.2, 0.3) }, { line: 6, a: 12, b: 16, col: C.mint, k: env(T, pi + 0.4, w0, 0.2, 0.3) }, { line: 6, a: 26, b: 27, col: C.mint, k: env(T, pi + 0.4, w0, 0.2, 0.3) }], rows: red > 0 ? [{ s: 'TypeError: unsupported operand', k: seg(T, er, er + 0.2), op: red, col: '#FFB3B3' }, { s: "type(s) for +: 'int' and 'str'", k: seg(T, er + 0.1, er + 0.3), op: red, col: '#FFB3B3' }] : [{ s: '125', k: ok }, { s: '', k: 0 }], red }, 2, py);
    let cur = -1; if (T >= w1) rt.forEach((t, i) => { if (T > t) cur = i; });
    const row = ROWS[Math.max(0, cur)], isNum = T > nw || cur >= 0, gone = cur >= 0;
    w += put(SX, SY, 0.92, sheet(T, { lit: (i) => (cur >= 0 ? (i - 1 === cur ? 1 : 0) : i === 1 && T > nq ? 1 : 0) }));
    w += cab(T, 'item', 'qty', T > nq || gone ? val(row[0], 1) : '', T > nq || gone ? val(row[1], 1) : '', 0);
    // the total box, and the value on its way to it
    const TY = 600, tot = cur < 0 ? 0 : ROWS.slice(0, cur + 1).reduce((s, r, i) => s + (T > rt[i] + 1.1 ? +r[1] : 0), 0);
    w += shown(T, DX, TY, z, end + 1, `<rect x="-250" y="-72" width="500" height="144" rx="28" fill="#14113F" stroke="${C.mint}" stroke-width="6"/>${txt(-216, 20, 'total', 52, C.mint, 800, MONO, 'start')}${put(120, 0, 1, val(String(tot), 0, 1.1))}`);
    if (T > er && T < fx) { const k = ease(seg(T, er - 0.2, er + 0.5)); w += put(DX + 115 + (1150 - DX - 115) * k, D2 + (TY - D2) * k, 1 + 0.15 * k, val('40', 1)) + put(1306, TY, Math.min(1.1, pop(T, er + 0.4, 0.8)) * 0.8 * k, cross(1)); }
    if (T > pi && T < w1) { const k = ease(seg(T, nw, nw + 0.4)); w += put(1150, TY, 1.15, k < 0.5 ? val('40', 1) : val('40', 0)) ; }
    if (T > fx && T <= pi) w += put(1150, TY, 1.15, val('40', 1));
    if (cur >= 0) { const k = seg(T, rt[cur] + 0.4, rt[cur] + 1.1); if (k > 0 && k < 1) w += fly(DX + 115, D2, DX + 120, TY, k, val(ROWS[cur][1], 0), 10); }
    const c = (t0, t1, s, col, z1 = 48) => cap(T, 1300, 770, t0, t1, s, col, z1);
    return w + c(nq + 0.6, ad - 0.1, 'by its name: "qty"', C.pink) + c(gu, er - 0.5, 'Make a guess', C.amber, 56) + c(te, nt - 0.1, 'in a file, everything is text', C.amber, 46) + c(nt, no - 0.1, "text '40' is not 40", C.amber) + c(no, fx - 0.1, 'number + text: not possible', RED, 46) + c(pi, w0 - 0.1, "int('40') = 40", C.mint, 54) + c(an, end + 1, 'The answer for Raj', C.mint, 52);
  });

  // ---------- c3-14: a new column in front ----------
  scene('Co', 'c3-14', (T, end) => {
    const a = A('c3-14', 0), d = A('c3-14', 1), y = A('c3-14', 2), n = A('c3-14', 3), nc = seg(T, W('c3-14', 0, 'column') - 0.3, W('c3-14', 0, 'column') + 0.4);
    const L0 = [['item', 'qty'], ...ROWS], D = ['date', '1 Feb', '1 Feb', '2 Feb'], lines = L0.map((r, i) => (nc > 0.5 ? [D[i], ...r] : r));
    let w = put(520, 350, 1.12, sheet(T, { w: 420 + 160 * ease(nc), lines, name: 'february.csv', lit: (i) => (i === 0 ? env(T, n, end + 1, 0.2, 0.3) : 0) }));
    w += put(1360, 230, 1.05, drawer('item', val('Soap', 1))) + put(1360, 375, 1.05, drawer('qty', val('40', 1), seg(T, y, y + 0.3)));
    if (nc > 0.5) w += put(1360, 520, 1.05 * Math.min(1, pop(T, W('c3-14', 0, 'column') + 0.3, 0.9)), drawer('date', val('1 Feb', 1, 0.86)));
    return w + cap(T, 960, 720, d, y - 0.1, 'Does it still work?', C.amber, 54) + cap(T, 960, 720, y, n - 0.1, 'Yes, it does', C.mint, 56) + cap(T, 960, 720, n, end + 1, 'found by name, not by place', C.pink, 52);
  });

  // ---------- c3-15: exam note ----------
  scene('Ex', 'c3-15', (T) => K.examNote(T, 'CSV files', [['First line', 'the header', A('c3-15', 1)], ['csv.DictReader', 'each row is a dictionary', A('c3-15', 2)], ['int( )  float( )', 'text to number', A('c3-15', 3)]], A('c3-15', 0) - 0.2, { x: -120 }));

  // ---------- c3-16: your turn (no answer shown) ----------
  scene('Yt', 'c3-16', (T, end) => {
    const s0 = A('c3-16', 0), a = A('c3-16', 1), p = A('c3-16', 2), q = A('c3-16', 3);
    return K.yourTurn(T, s0 - 0.1) + put(620, 440, 0.85 * Math.min(1, pop(T, a, 1)), sheet(T, { name: '?.csv', lines: [['????', '???'], ['???', '??'], ['????', '??']], lit: (i) => (T > p && i > 0 ? env(T, p + (i - 1) * 0.9, p + 0.8 + (i - 1) * 0.9, 0.15, 0.2) : 0) })) + arrow(850, 440, 1060, 440, C.amber, seg(T, a + 0.8, a + 1.3))
      + shown(T, 1370, 440, a + 1.0, end + 1, `<rect x="-250" y="-82" width="500" height="164" rx="28" fill="#14113F" stroke="${C.mint}" stroke-width="6"/>${txt(-216, 20, 'total', 56, C.mint, 800, MONO, 'start')}${txt(130, 30, '?', 90, C.amber, 800)}`) + cap(T, 960, 720, q, end + 1, 'What is in it at the end?', C.amber, 54);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['3-5/c3'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.4, 'bell', 0.35); add(A('c3-01', 1) + 0.6, 'whoosh', 0.3, 1.2); add(A('c3-01', 2), 'pop', 0.25); add(A('c3-02', 0), 'paper', 0.35, 0.5); add(W('c3-02', 2, 'comma') - 0.2, 'tick', 0.3); add(A('c3-02', 3), 'title', 0.35); add(A('c3-03', 1), 'pop', 0.3);
    add(A('c3-04', 0), 'key', 0.35); add(A('c3-05', 1), 'key', 0.35); add(A('c3-06', 1) - 0.4, 'whoosh', 0.2, 0.6); add(A('c3-06', 1) + 0.5, 'pop', 0.3); add(A('c3-06', 1) + 0.9, 'pop', 0.3); add(A('c3-06', 2) + 2.0, 'pop', 0.3); add(A('c3-06', 2) + 2.4, 'pop', 0.3); add(A('c3-07', 0), 'key', 0.35); add(A('c3-08', 0) - 0.4, 'tap', 0.4); for (let i = 0; i < 3; i++) add(A('c3-08', 0) + 0.2 + i * 0.7, 'tick', 0.3); add(A('c3-08', 3), 'pop', 0.3);
    add(W('c3-09', 1, 'zero') - 0.3, 'key', 0.3); add(A('c3-09', 2) + 0.2, 'key', 0.35); add(W('c3-09', 2, 'add') - 0.2, 'key', 0.35); add(A('c3-11', 0) - 0.4, 'tap', 0.4); add(A('c3-11', 0), 'low', 0.35); add(A('c3-12', 1), 'key', 0.35); add(A('c3-12', 2), 'chime', 0.3); add(A('c3-13', 0) + 0.2, 'tap', 0.4); for (const t of [A('c3-13', 1), W('c3-13', 1, 'gel') - 0.4, W('c3-13', 1, 'mask') - 0.4]) add(t + 1.1, 'pop', 0.35); add(A('c3-13', 2), 'chime', 0.4);
    add(W('c3-14', 0, 'column') - 0.3, 'whoosh', 0.25, 0.6); add(A('c3-14', 2), 'chime', 0.3); add(A('c3-15', 0), 'paper', 0.35, 0.5); add(A('c3-16', 0), 'chime', 0.4);
    return o;
  } };
})();
