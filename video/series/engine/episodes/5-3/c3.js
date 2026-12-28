// Chapter 5.3 film "Honest axes" (bite c3). A salesman's steep soap chart; Raj reads the axis; ylim, xticks and grid.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, codePanel, ease, person, chart, poly, BLUE } = K;
  const WK = [1, 2, 3, 4, 5], SO = [200, 202, 203, 205, 206], ZO = [199.7, 206.3], ZT = [200, 201, 202, 203, 204, 205, 206], FT = [0, 50, 100, 150, 200, 250];
  const outp = (T, t, x, y, w, rows) => shown(T, x, y, t, 1e6, `<rect x="${-w / 2}" y="-62" width="${w}" height="${54 + rows.length * 62}" rx="20" fill="#0B0926" stroke="${C.mint}" stroke-width="4"/>${txt(-w / 2 + 28, -24, 'OUTPUT', 24, C.mint, 800, 'Lexend', 'start')}${rows.map((r, i) => txt(-w / 2 + 28, 32 + i * 62, r, 48, '#FFFFFF', 600, MONO, 'start')).join('')}`);
  const soap = (s = 1) => `<g transform="scale(${s})"><rect x="-90" y="-60" width="180" height="120" rx="14" fill="#5FE3B0" stroke="#0B4A3A" stroke-width="5"/><rect x="-90" y="-16" width="180" height="46" fill="#FFFFFF"/>${txt(0, 20, 'SOAP', 38, '#0B4A3A', 800, 'Lexend')}</g>`;

  // ---------- c3-01, 02: the salesman and his chart ----------
  scene('Sa', 'c3-01', (T, end) => {
    const s = A('c3-01', 1), l = A('c3-01', 2), r = A('c3-01', 3), o = A('c3-02', 0), b = A('c3-02', 1), n = A('c3-02', 2), h = A('c3-02', 3), k = ease(seg(T, r, r + 1.6)); let w = '';
    w += put(960, 90, Math.min(1, pop(T, 0.2, 1)), `<rect x="-330" y="-46" width="660" height="92" rx="24" fill="#1C1852" stroke="${C.mint}" stroke-width="5"/>${txt(0, 20, 'Campus Pharmacy', 56, C.mint, 800, 'Lexend')}`);
    w += put(270, 420, 1.5 * Math.min(1, pop(T, 0.5, 1)), person({ shirt: '#F2784B', skin: '#B97A50' })) + put(1650, 420, 1.5 * Math.min(1, pop(T, 0.3, 1)), person({ shirt: '#3FA7F5', skin: '#C98E64', coat: 1 })) + put(1650, 660, Math.min(1, pop(T, 0.5, 1)), K.rajPill);
    if (T > s) { const c = chart({ w: 860, h: 480, xr: [0.8, 5.2], yr: ZO, xt: WK, yt: ZT.filter((v) => v % 2 === 0), fs: 36, m: [110, 90, 34, 66], title: 'My soap: pieces sold', hy: env(T, b, end, 0.2, 0.2), ky: 0.35 + 0.65 * seg(T, b, b + 0.4) }), P = WK.map((x, i) => [c.X(x), c.Y(SO[i])]), n0 = 4 * k, i = Math.min(3, Math.floor(n0)), u = n0 - i, rx = P[i][0] + (P[i + 1][0] - P[i][0]) * u, ry = P[i][1] + (P[i + 1][1] - P[i][1]) * u;
      w += put(960, 400, Math.min(1, pop(T, s, 0.95)), `<g transform="translate(-430 -240)">${c.svg}${poly(P, RED, k, 12)}${k > 0 && T < b ? `<g transform="translate(${f(rx)} ${f(ry)}) rotate(58)"><path d="M0,-52 q30,30 22,76 h-44 q-8,-46 22,-76Z" fill="#FFFFFF" stroke="#2B2470" stroke-width="5"/><circle cy="-6" r="10" fill="${C.cyan}"/><path d="M-22,8 l-20,30 20,-8 M22,8 l20,30 -20,-8" fill="${RED}"/><path d="M-12,28 L0,${f(58 + 10 * Math.sin(T * 30))} L12,28Z" fill="${C.amber}"/></g>` : ''}</g>`); }
    const c = (p, q, t, col, z = 50) => cap(T, 960, 755, p, q, t, col, z);
    return w + c(l, r - 0.1, 'Everybody is buying my soap!', '#FFB08A', 52) + c(o, b - 0.1, 'Raj wants to order 20 boxes', C.cyan) + c(b, n - 0.1, 'look at the numbers up the side', C.amber, 44) + c(n, h - 0.1, 'they do not begin at zero', C.amber) + c(h, end + 1, 'they begin near 200', RED, 54);
  }, { first: true });

  // code on the left, chart on the right
  const L0 = ['import matplotlib.pyplot as plt', '', 'weeks = [1, 2, 3, 4, 5]', 'qty = [200, 202, 203, 205, 206]', 'plt.plot(weeks, qty)'], CX = 890, CY = 60, CW = 950, CH = 600;
  const board = (T, lines, o) => put(440, 350, 0.78 * (o.s ?? 1), codePanel(T, { title: 'soap.py', lines, bar: o.bar ?? null, barK: o.barK || 0, press: o.press || 0, hi: o.hi || [] }));
  const pic = (z, o = {}) => { const yr = [ZO[0] * (1 - z), ZO[1] + (250 - ZO[1]) * z], old = z < 0.12; return chart({ w: CW, h: CH, xr: [0.8, 5.2], yr, xt: o.xt || [1, 2, 3, 4, 5], yt: old ? ZT : FT, ky: old ? 1 - z / 0.12 : seg(z, 0.5, 0.9), fs: 36, m: [116, 34, 34, 76], ...o }); };
  const line = (c, k = 1) => poly(WK.map((x, i) => [c.X(x), c.Y(SO[i])]), BLUE, k, 10);

  // ---------- c3-03 .. 07: the zoom, and ylim ----------
  scene('Zo', 'c3-03', (T, end) => {
    const q0 = A('c3-03', 0), q1 = A('c3-03', 1), d = A('c3-03', 2), l1 = A('c3-03', 3), l2 = A('c3-03', 4), m0 = A('c3-04', 0), m1 = A('c3-04', 1), m2 = A('c3-04', 2), g0 = A('c3-05', 0), g1 = A('c3-05', 1), g2 = A('c3-05', 2), y0 = A('c3-06', 0), y1 = A('c3-06', 1), y2 = A('c3-06', 2), y3 = A('c3-06', 3), f0 = A('c3-07', 0), f1 = A('c3-07', 1), f2 = A('c3-07', 2), f3 = A('c3-07', 3), yy = T > y0 - 0.1, z = ease(seg(T, f0, f0 + 1.8)), run = l2 + 1.7, G = T > g0 && T < y0 - 0.1;
    const L = [L0[0], '', cut(L0[2], seg(T, l1 - 0.1, l1 + 0.8)), cut(L0[3], seg(T, l1 + 1, l1 + 2)), cut(L0[4], seg(T, l2, l2 + 0.9))]; if (yy) L.push(cut('plt.ylim(0, 250)', seg(T, y0, y0 + 1)), 'plt.show()'); else L.push(cut('plt.show()', seg(T, l2 + 0.9, l2 + 1.3)), '');
    let w = board(T, L, { s: Math.min(1, pop(T, d - 0.5, 1)), bar: yy ? 6 : 5, barK: env(T, run - 0.3, run + 1, 0.15, 0.3) + env(T, f0 - 0.4, f0 + 1, 0.15, 0.3), press: press(T, run - 0.3) + press(T, f0 - 0.4), hi: [{ line: 5, a: 4, b: 8, col: C.amber, k: env(T, y0 + 0.9, y2 - 0.1, 0.2, 0.2) }, { line: 5, a: 9, b: 10, col: C.cyan, k: env(T, y2, f0 - 0.5, 0.2, 0.2) }, { line: 5, a: 12, b: 15, col: C.pink, k: env(T, W('c3-06', 2, 'highest'), f0 - 0.5, 0.2, 0.2) }] });
    if (T > run) { const c = pic(G ? 1 : z, { hy: env(T, f3, end, 0.2, 0.2), }); let q = c.svg; if (!G) { q += line(c, seg(T, run, run + 0.8)); const e = env(T, m1, g0 - 0.1, 0.2, 0.3); if (e > 0) q += `<g opacity="${e.toFixed(3)}">${put(c.X(1), c.Y(200), 1, `<circle r="26" fill="none" stroke="${C.pink}" stroke-width="9"/>${txt(44, 10, 'smallest: 200', 38, '#D6337F', 800, 'Lexend', 'start')}`)}${T > W('c3-04', 1, 'largest') - 0.2 ? put(c.X(5), c.Y(206), 1, `<circle r="26" fill="none" stroke="#1FA777" stroke-width="9"/>${txt(-44, 14, 'largest: 206', 38, '#168A60', 800, 'Lexend', 'end')}`) : ''}</g>`; } else q += txt(c.x0 + 400, 330, '?', 230, '#C9C5FF', 800, 'Lexend', 'middle', seg(T, g1, g1 + 0.4));
      w += put(CX + CW / 2, CY + CH / 2, Math.min(1, pop(T, run - 0.1, 0.95)), `<g transform="translate(${-CW / 2} ${-CH / 2})">${q}</g>`); }
    const c = (p, q, t, col, zz = 50) => cap(T, 1365, 742, p, q, t, col, zz);
    if (T < d - 0.3) w += shown(T, 960, 380, q0, d - 0.4, txt(0, 0, 'Did he cheat?', 120, C.amber, 800, 'Lexend'));
    return w + c(m0, m1 - 0.1, 'the axis fits the data', C.amber) + c(m2, g0 - 0.1, 'a small change fills the picture', RED, 46) + c(g0, g2 - 0.1, 'now starting from zero', C.cyan) + c(g2, y0 - 0.1, 'Make a guess', C.amber, 56) + c(y0 + 0.2, y2 - 0.1, 'ylim: limits of the y axis', C.amber, 48) + c(y2, y3 - 0.1, 'lowest first, then highest', C.cyan, 48) + c(y3, f0 - 0.1, 'from 0 to 250', C.pink, 54) + c(f1, f2 - 0.1, 'almost flat', C.mint, 56) + c(f2, f3 - 0.1, 'the data is the same', C.mint) + c(f3, end + 1, 'only the axis is different', C.amber);
  });

  // ---------- c3-08: the change as a number ----------
  scene('Nu', 'c3-08', (T, end) => {
    const b = A('c3-08', 1), s = A('c3-08', 2), p = A('c3-08', 3), run = s - 0.1; let w = board(T, ['qty = [200, 202, 203, 205, 206]', cut('rise = qty[-1] - qty[0]', seg(T, b - 0.1, b + 1.4)), cut('print(rise)', seg(T, b + 1.5, b + 2)), cut('print(round(rise / qty[0]', seg(T, b + 1.9, b + 2.5)), cut('            * 100, 1))', seg(T, b + 2.4, b + 2.8))], { bar: T < p ? 2 : 4, barK: env(T, run - 0.2, end, 0.15, 0.3), press: press(T, run - 0.3), hi: [{ line: 0, a: 27, b: 30, col: C.pink, k: env(T, b, end, 0.2, 0.2) }, { line: 0, a: 7, b: 10, col: C.cyan, k: env(T, b + 0.7, end, 0.2, 0.2) }] });
    w += outp(T, run, 1365, 560, 620, T > p ? ['6', '3.0'] : ['6', ' ']);
    const k = ease(seg(T, A('c3-08', 0), A('c3-08', 0) + 0.9)), g = Math.min(1, pop(T, s, 1)); w += `<rect x="930" y="170" width="${f(800 * k)}" height="110" rx="12" fill="${BLUE}"/>${txt(1330, 243, 'first week: 200', 54, '#FFFFFF', 800, 'Lexend', 'middle', k)}`; if (T > s) w += `<rect x="1730" y="170" width="24" height="110" fill="${C.amber}" opacity="${g}"/>${put(1742, 130, g, txt(0, 0, '+ 6', 64, C.amber, 800, 'Lexend'))}`;
    return w + cap(T, 1365, 370, b, s - 0.1, 'last minus first', C.amber, 48) + cap(T, 1365, 370, p, end + 1, 'only 3 percent more', C.mint, 54);
  });

  // ---------- c3-09: when zooming is fine ----------
  scene('Fv', 'c3-09', (T, end) => {
    const q = A('c3-09', 0), n = A('c3-09', 1), fv = A('c3-09', 2), z = A('c3-09', 3), ok = A('c3-09', 4), r = A('c3-09', 5), D = [37, 38, 39.5, 40.2, 40]; let w = shown(T, 960, 380, q, fv - 0.3, `${txt(0, T > n ? -30 : 20, 'Always wrong?', 110, C.amber, 800, 'Lexend')}${T > n ? txt(0, 110, 'No.', 110, C.mint, 800, 'Lexend') : ''}`);
    const ch = (x, yr, yt, t, title, hy) => { const c = chart({ w: 780, h: 540, xr: [0.8, 5.2], yr, xt: WK, yt, fs: 38, m: [106, 92, 34, 72], title, hy, yc: 2 }); return shown(T, x, 360, t, end + 1, `<g transform="translate(-390 -270)">${c.svg}${poly(D.map((v, i) => [c.X(i + 1), c.Y(v)]), RED, seg(T, t + 0.3, t + 1.2), 11)}</g>`); };
    w += ch(500, [0, 50], [0, 10, 20, 30, 40, 50], fv, 'fever (°C), from zero', 0) + ch(1420, [36, 41], [36, 37, 38, 39, 40, 41], ok, 'fever (°C), zoomed', env(T, r, end + 1, 0.2, 0.2));
    return w + cap(T, 500, 725, z, end + 1, 'dangerous, but looks flat', RED, 48) + cap(T, 1420, 725, ok + 0.8, r - 0.1, 'zooming is fine', C.mint, 50) + cap(T, 1420, 725, r, end + 1, 'say it: the axis begins at 36', C.amber, 48);
  });

  // ---------- c3-10, 11: xticks, grid, alpha; Raj orders ----------
  scene('Gr', 'c3-10', (T, end) => {
    const x = A('c3-10', 1), g = A('c3-10', 2), a = A('c3-11', 0), a2 = A('c3-11', 1), r = A('c3-11', 2), o = A('c3-11', 3), out = 1 - seg(T, r - 0.4, r - 0.05), xt = T > x + 1.2, gk = seg(T, g + 1.4, g + 1.9); let w = '';
    if (out > 0) { const c = pic(1, { ky: 1, xt: xt ? WK : [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5].map((v) => [v, v.toFixed(1)]), xs: xt ? 40 : 32, hx: env(T, x + 1, g - 0.1, 0.2, 0.2) }); let gr = ''; if (gk > 0) { FT.slice(1, -1).forEach((v) => (gr += `<path d="M${c.x0},${f(c.Y(v))} H${c.x1}"/>`)); WK.forEach((v) => (gr += `<path d="M${f(c.X(v))},${c.y0} V${c.y1}"/>`)); }
      w += `<g opacity="${out.toFixed(3)}">` + board(T, [...L0, 'plt.ylim(0, 250)', cut('plt.xticks(weeks)', seg(T, x, x + 0.9)), cut('plt.grid(True, alpha=0.3)', seg(T, g, g + 1.2)), 'plt.show()'], { hi: [{ line: 6, a: 0, b: 17, col: C.cyan, k: env(T, x + 0.9, g - 0.1, 0.2, 0.2) }, { line: 7, a: 0, b: 25, col: C.mint, k: env(T, g + 1.2, a - 0.1, 0.2, 0.2) }, { line: 7, a: 15, b: 24, col: C.amber, k: env(T, a, r, 0.2, 0.2) }] }) + `<g transform="translate(${CX} ${CY})">${c.svg}<g stroke="#8A86A8" stroke-width="4" opacity="${(0.45 * gk).toFixed(3)}">${gr}</g>${line(c)}</g>`;
      const cc = (p, q, t, col, z = 48) => cap(T, 1365, 742, p, q, t, col, z); w += cc(x, g - 0.1, 'xticks: a mark at every week', C.cyan) + cc(g, a - 0.1, 'grid: light helping lines', C.mint) + cc(a, a2 - 0.1, 'alpha: how strong the colour is', C.amber, 46) + cc(a2, r - 0.4, 'small alpha: pale lines', C.amber) + '</g>'; }
    if (T > r - 0.2) w += put(700, 390, 1.9 * Math.min(1, pop(T, r - 0.1, 1)), person({ shirt: '#3FA7F5', skin: '#C98E64', coat: 1 })) + put(700, 690, Math.min(1, pop(T, r, 1)), K.rajPill) + (T > o ? put(1220, 420, Math.min(1.1, pop(T, o, 1)), soap(1.9)) + cap(T, 1300, 660, o + 0.3, end + 1, 'a single box, as always', C.mint, 52) : '');
    return w;
  });

  // ---------- c3-12: exam note ----------
  scene('Ex', 'c3-12', (T) => K.examNote(T, 'honest axes', [['plt.ylim(0, 250)', 'the range of the y axis', A('c3-12', 1)], ['plt.xticks(weeks)', 'the marks along the bottom', A('c3-12', 2)], ['plt.grid(True)', 'helping lines', A('c3-12', 3)], ['first', 'read the axis, then the line', A('c3-12', 4)]], A('c3-12', 0) - 0.2, { x: -120 }));

  // ---------- c3-13: your turn (no answer shown) ----------
  scene('Yt', 'c3-13', (T, end) => {
    const s = A('c3-13', 0), a = A('c3-13', 1), c1 = A('c3-13', 2), c2 = A('c3-13', 3), l = A('c3-13', 4), q = A('c3-13', 5), D = [9, 8.2, 7, 5.9, 5]; let w = K.yourTurn(T, s - 0.1);
    [[540, 'Chart 1', [4.8, 9.2], c1], [1380, 'Chart 2', [-52, 14], c2]].forEach(([x, n, yr, t], i) => { const c = chart({ w: 700, h: 450, xr: [0.8, 5.2], yr, xt: [], yt: [], fs: 38, m: [120, 88, 34, 40], title: n }), y = [0.12, 0.5, 0.88].map((u) => txt(74, c.y0 + (c.y1 - c.y0) * u + 18, '?', 52, T > l ? '#D6337F' : '#8A86A8', 800, 'Lexend')).join(''); w += shown(T, x, 420, a + i * 0.4, end + 1, `<g transform="translate(-350 -225)">${c.svg}${T > l ? `<rect x="36" y="78" width="76" height="344" rx="16" fill="none" stroke="${C.amber}" stroke-width="9"/>` : ''}${y}${poly(D.map((v, j) => [c.X(j + 1), c.Y(v)]), BLUE, seg(T, t - 0.2, t + 0.8), 11)}</g>`); });
    return w + cap(T, 960, 740, q, end + 1, 'Why does the fall look so steep?', C.amber, 54);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['5-3/c3'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); add(A('c3-01', 1), 'paper', 0.35, 0.5); add(A('c3-01', 3), 'whoosh', 0.35, 1.6); add(A('c3-02', 1), 'low', 0.3); add(A('c3-03', 3), 'key', 0.35); add(A('c3-03', 4), 'key', 0.35); add(A('c3-03', 4) + 1.4, 'tap', 0.4); add(A('c3-03', 4) + 1.7, 'chime', 0.3); add(A('c3-04', 1), 'tick', 0.3); add(W('c3-04', 1, 'largest'), 'tick', 0.3); add(A('c3-05', 2), 'pop', 0.3); add(A('c3-06', 0), 'key', 0.35); add(A('c3-07', 0) - 0.4, 'tap', 0.4); add(A('c3-07', 0), 'whoosh', 0.3, 1.8); add(A('c3-07', 1) + 0.2, 'chime', 0.3);
    add(A('c3-08', 1), 'key', 0.35); add(A('c3-08', 2), 'pop', 0.35); add(A('c3-08', 3), 'chime', 0.35); add(A('c3-09', 1), 'pop', 0.3); add(A('c3-09', 2), 'pop', 0.25); add(A('c3-09', 4), 'pop', 0.3); add(A('c3-10', 1), 'key', 0.35); add(A('c3-10', 2), 'key', 0.35); add(A('c3-11', 3), 'tap', 0.4); add(A('c3-12', 0), 'paper', 0.35, 0.5); add(A('c3-13', 0), 'chime', 0.4);
    return o;
  } };
})();
