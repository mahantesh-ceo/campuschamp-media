// Chapter 5.1 film "Your first line plot" (bite c1). A child's fever, five readings: from two lists, pair by pair, to points and a line.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, codePanel, ease, arrow, person, cross, chart, poly, BLUE, newWordBlock } = K;
  const H = [0, 4, 8, 12, 16], TM = [103, 102, 100, 101, 99];

  // ---------- c1-01, 02: a child in bed, five readings ----------
  scene('Fe', 'c1-01', (T, end) => {
    const e = A('c1-01', 1), s = A('c1-01', 2), b = A('c1-02', 0), r = A('c1-02', 1), p = A('c1-02', 2); let w = '';
    w += put(560, 330, Math.min(1, pop(T, 0.3, 1)), `<rect x="-350" y="-170" width="36" height="420" rx="12" fill="#8A5A2E"/><rect x="314" y="-40" width="36" height="290" rx="12" fill="#8A5A2E"/><rect x="-330" y="70" width="660" height="120" rx="20" fill="#FFFFFF"/><rect x="-306" y="-46" width="230" height="130" rx="44" fill="#E9E6FF"/><g transform="translate(-186 4) scale(0.95)">${person({ shirt: '#F2A93B', skin: '#C98E64', mood: T > p ? '' : 'sad' })}</g><path d="M-276,70 q90,-56 190,-20 h370 q40,0 40,40 v110 h-600Z" fill="#6C8BFF"/><path d="M-276,96 q90,-50 190,-18 h380" stroke="#A9BBFF" stroke-width="10" fill="none"/>`);
    w += put(790, 170, Math.min(1, pop(T, 0.8, 1)), `<g transform="rotate(24)"><rect x="-20" y="-120" width="40" height="190" rx="20" fill="#FFFFFF"/><circle cy="84" r="34" fill="#E8453C"/><rect x="-8" y="${f(-60 + 6 * Math.sin(T * 2))}" width="16" height="140" rx="8" fill="#E8453C"/></g>`);
    H.forEach((h, i) => { const t = e + 0.4 + i * 0.5, x = 1390, y = 150 + i * 108; if (T > t) w += put(x, y, Math.min(1, pop(T, t, 0.95)), `<rect x="-310" y="-46" width="620" height="92" rx="24" fill="${E.mix('#1C1852', C.amber, 0.45 * env(T, r + i * 0.35, r + 0.35 + i * 0.35, 0.1, 0.15))}" stroke="${C.lilac}" stroke-width="4"/>${txt(-276, 18, 'hour ' + h, 50, C.cyan, 700, 'Lexend', 'start')}${txt(276, 20, TM[i] + ' °F', 56, '#FFFFFF', 800, 'Lexend', 'end')}`); });
    return w + cap(T, 560, 690, b, r - 0.1, 'Is the child getting better?', C.amber, 52) + cap(T, 560, 690, p, end + 1, 'A picture would show it', C.mint, 52);
  }, { first: true });

  // ---------- c1-03 .. 12: the program and the chart ----------
  const CX = 880, CY = 56, CW = 960, CH = 610;
  scene('Pl', 'c1-03', (T, end) => {
    const i0 = A('c1-03', 0), nw = A('c1-03', 1), im = A('c1-03', 2), l0 = A('c1-04', 0), lh = A('c1-04', 1), lt = A('c1-04', 2), ls = A('c1-04', 3), p0 = A('c1-05', 0), px = A('c1-05', 1), pxn = A('c1-05', 2), py = A('c1-05', 3), pyn = A('c1-05', 4), f0 = A('c1-06', 0), f1 = A('c1-06', 1), f2 = A('c1-06', 2), j0 = A('c1-07', 0), j1 = A('c1-07', 1), g0 = A('c1-08', 0), g1 = A('c1-08', 1), g3 = A('c1-08', 3), h0 = A('c1-09', 0), h1 = A('c1-09', 1), h2 = A('c1-09', 2), h3 = A('c1-09', 3), m0 = A('c1-10', 0), m1 = A('c1-10', 1), m2 = A('c1-10', 2), m3 = A('c1-10', 3), y0 = A('c1-11', 0), y1 = A('c1-11', 1), y2 = A('c1-11', 2), s0 = A('c1-12', 0), s1 = A('c1-12', 1), s2 = A('c1-12', 2), s3 = A('c1-12', 3), sw = T > s0 + 0.2, mk = T > m1 - 0.1 && !sw;
    let L = [cut('import matplotlib.pyplot as plt', seg(T, im - 0.2, im + 1.8)), '', cut('hours = [0, 4, 8, 12, 16]', seg(T, lh - 0.2, lh + 0.9)), cut('temp = [103, 102, 100, 101, 99]', seg(T, lt - 0.2, lt + 1.1))];
    if (sw) L.push('plt.plot(' + (T > s0 + 0.9 ? 'temp, hours)' : ''), 'plt.show()', ''); else if (mk) L.push('plt.plot(hours, temp,', cut('         marker="o")', seg(T, m1, m1 + 1)), 'plt.show()'); else L.push(cut('plt.plot(hours, temp)', seg(T, p0, p0 + 1.2)), cut('plt.show()', seg(T, j1, j1 + 0.7)), '');
    const runs = [j1 + 1.6, m1 + 1.5, s1], ba = runs.reduce((q, r) => q + env(T, r - 0.3, r + 1, 0.15, 0.3), 0), hiP = env(T, h2, m0 - 0.1, 0.2, 0.3), pr = (i) => env(T, i === 0 ? f0 : f2 + (i - 1) * 0.55, i === 0 ? f2 : f2 + i * 0.55, 0.15, 0.15);
    const pos = [9, 12, 15, 18, 22], pos2 = [8, 13, 18, 23, 28];
    const hi = [{ line: 4, a: 9, b: 14, col: C.cyan, k: env(T, px, py - 0.1, 0.2, 0.2) }, { line: 4, a: 16, b: 20, col: C.pink, k: env(T, py, f0 - 0.1, 0.2, 0.2) }, { line: 5, a: 9, b: 19, col: C.amber, k: env(T, m1 + 1, y0 - 0.1, 0.2, 0.2) }, { line: 4, a: 9, b: 20, col: RED, k: env(T, s0 + 0.9, end + 1, 0.2, 0.2) }, { line: 3, a: 23, b: 26, col: C.amber, k: hiP }];
    H.forEach((_, i) => { const a = pos[i], b2 = pos2[i]; hi.push({ line: 2, a, b: a + String(H[i]).length, col: C.cyan, k: Math.max(pr(i), env(T, ls, p0 - 0.2, 0.2, 0.2)) }, { line: 3, a: b2, b: b2 + String(TM[i]).length, col: C.pink, k: Math.max(pr(i), env(T, ls, p0 - 0.2, 0.2, 0.2)) }); });
    let w = put(435, 330, 0.8 * Math.min(1, pop(T, i0 - 0.6, 1)), codePanel(T, { title: 'fever.py', lines: L, bar: ba > 0 ? (mk ? 6 : 5) : null, barK: ba, press: runs.reduce((q, r) => q + press(T, r - 0.3), 0), hi }));
    if (T > nw - 0.1 && T < l0 + 0.3) w += `<g transform="translate(400 -80)">${newWordBlock(T, 'MATPLOTLIB', ['a library for pictures of data'], nw, l0 - 0.2, 960)}</g>`;
    // the chart
    const ck = Math.min(1, seg(T, p0, p0 + 0.5)); if (ck > 0) {
      const swp = T > s1, a = swp ? { xr: [98.8, 103.2], yr: [-0.8, 16.8], xt: [99, 100, 101, 102, 103], yt: [0, 4, 8, 12, 16] } : { xr: [-0.8, 16.8], yr: [98.8, 103.2], xt: H, yt: [99, 100, 101, 102, 103] }, zk = env(T, y2, s0 - 0.1, 0.5, 0.4);
      const o = chart({ w: CW, h: CH, ...a, fs: 36, kx: seg(T, px, px + 0.4), ky: seg(T, py, py + 0.4), hx: env(T, pxn, py - 0.1, 0.2, 0.2), hy: Math.max(env(T, pyn, f0 - 0.1, 0.2, 0.2), env(T, y0, y2, 0.2, 0.3)), m: [120, 34, 34, 80] }), pts = H.map((h, i) => (swp ? [o.X(TM[i]), o.Y(h)] : [o.X(h), o.Y(TM[i])]));
      let q = o.svg; const lk = swp ? seg(T, s1, s1 + 1) : T > m1 + 1.4 || T > j0 ? ease(seg(T, j0, j0 + 2.4)) : 0, pale = env(T, m2, y0 - 0.1, 0.3, 0.3);
      H.forEach((h, i) => { const t = i === 0 ? f1 : f2 + (i - 1) * 0.55 + 0.3, g = pr(i); if (g > 0 && !swp) q += `<path d="M${f(pts[i][0])},${o.y0} V${f(pts[i][1])} M${o.x0},${f(pts[i][1])} H${f(pts[i][0])}" stroke="${C.pink}" stroke-width="6" stroke-dasharray="14 10" opacity="${g.toFixed(3)}"/>`; });
      q += `<g opacity="${(1 - 0.6 * pale).toFixed(3)}">${poly(pts, BLUE, lk, 9)}</g>`;
      H.forEach((h, i) => { const t = i === 0 ? f1 : f2 + (i - 1) * 0.55 + 0.3, on = T > t && T < j1 + 1.6 ? Math.min(1, pop(T, t, 0.9)) : 0, mm = T > m1 + 1.5 && !swp ? Math.min(1.2, pop(T, m1 + 1.5 + i * 0.12, 1)) : 0, s = Math.max(on, mm); if (s > 0) q += put(pts[i][0], pts[i][1], s, `<circle r="17" fill="${BLUE}"/>`); });
      const hp = env(T, h0, m0 - 0.1, 0.2, 0.3); if (hp > 0) q += `<circle cx="${f(pts[3][0])}" cy="${f(pts[3][1])}" r="${f(40 + 4 * Math.sin(T * 5))}" fill="none" stroke="${RED}" stroke-width="9" opacity="${hp.toFixed(3)}"/><path d="M${f(pts[3][0])},${o.y0 - 6} V${f(pts[3][1] + 46)}" stroke="${RED}" stroke-width="6" stroke-dasharray="14 10" opacity="${hp.toFixed(3)}"/>`;
      if (mk && pale > 0) q += `<g opacity="${pale.toFixed(3)}">${txt((pts[0][0] + pts[1][0]) / 2 + 34, (pts[0][1] + pts[1][1]) / 2 - 24, 'nobody measured here', 34, '#7A6CD0', 700, 'Lexend', 'start')}</g>`;
      w += `<g opacity="${(ck * (1 - zk)).toFixed(3)}" transform="translate(${CX} ${CY})">${q}</g>`;
      if (zk > 0) { const mini = (x, yr, yt, t, col) => { const c2 = chart({ w: 500, h: 520, xr: [-0.8, 16.8], yr, xt: [0, 8, 16], yt, fs: 34, m: [100, 84, 26, 70], title: t }); return `<g transform="translate(${x} 100)">${c2.svg}${poly(H.map((h, i) => [c2.X(h), c2.Y(TM[i])]), col, 1, 9)}</g>`; }; w += `<g opacity="${zk.toFixed(3)}">${mini(850, [98.8, 103.2], [99, 101, 103], 'zoomed in', BLUE)}${mini(1375, [0, 110], [0, 50, 100], 'from zero', BLUE)}</g>`; } }
    const c = (t, u, s, col, z = 50) => cap(T, 1360, 742, t, u, s, col, z);
    return w + c(ls, p0 - 0.1, 'same length: 5 and 5', C.amber) + c(pxn, py - 0.1, 'x: along the bottom', C.cyan) + c(pyn, f0 - 0.1, 'y: up the side', C.pink) + c(f1, f2 - 0.1, 'a pair is a point: (0, 103)', C.amber, 46) + c(j0, j1 - 0.1, 'joined in the order of the lists', C.mint, 46) + c(j1 + 1.6, g0 - 0.1, 'show: the picture is ready', C.mint, 46) + c(g3, h0 - 0.1, 'Make a guess', C.amber, 56) + c(h0, h2 - 0.1, 'hour 12: up again', RED, 54) + c(h2, m0 - 0.1, 'your eye finds it at once', C.mint, 48) + c(m1, m2 - 0.1, 'a circle for every measurement', C.mint, 46) + c(m3, y0 - 0.1, 'the line only helps the eye', C.amber, 46) + c(y0, y1 - 0.1, 'read the numbers on the axis', C.amber, 46) + c(y1, y2 - 0.1, 'it does not start at zero', C.amber, 48) + c(y2, s0 - 0.1, 'the same data, two pictures', C.amber, 48) + c(s1, s2 - 0.1, 'no error message', C.lilac) + c(s2, s3 - 0.1, 'the hours go up the side', RED, 48) + c(s3, end + 1, 'x first, then y', C.mint, 54);
  });

  // ---------- c1-13: exam note ----------
  scene('Ex', 'c1-13', (T) => K.examNote(T, 'line plot', [['import', 'matplotlib.pyplot as plt', A('c1-13', 1)], ['plt.plot(x, y)', 'x first, then y', A('c1-13', 2)], ['plt.show()', 'brings it to the screen', A('c1-13', 3)]], A('c1-13', 0) - 0.2, { x: -120 }));

  // ---------- c1-14: your turn (no answer shown) ----------
  scene('Yt', 'c1-14', (T, end) => {
    const s0 = A('c1-14', 0), a = A('c1-14', 1), b = A('c1-14', 2), g = A('c1-14', 4), q = A('c1-14', 5); let w = K.yourTurn(T, s0 - 0.1);
    [['x', C.cyan], ['y', C.pink]].forEach(([n, col], r) => { w += `<g opacity="${seg(T, a + r * 0.2, a + 0.4 + r * 0.2).toFixed(3)}">${txt(300, 340 + r * 200, n + ' =', 76, col, 800, MONO)}${txt(430, 340 + r * 200, '[', 90, '#FFFFFF', 700, MONO)}${txt(920, 340 + r * 200, ']', 90, '#FFFFFF', 700, MONO)}</g>`; for (let i = 0; i < 3; i++) if (T > a + 0.3) w += put(530 + i * 150, 314 + r * 200, Math.min(1, pop(T, a + 0.3 + i * 0.12, 0.95)), `<rect x="-58" y="-54" width="116" height="108" rx="22" fill="#1C1852" stroke="${col}" stroke-width="5"/>${txt(0, 24, '?', 66, '#FFFFFF', 800, 'Lexend')}`); });
    [0, 1, 2].forEach((i) => { const t = i === 0 ? b : g + (i - 1) * 0.5, k = seg(T, t, t + 0.3); if (k > 0) w += `<rect x="${530 + i * 150 - 70}" y="246" width="140" height="336" rx="30" fill="none" stroke="${C.amber}" stroke-width="7" stroke-dasharray="18 12" opacity="${k.toFixed(3)}"/>`; });
    if (T > b) { const o = chart({ w: 640, h: 440, xr: [0, 10], yr: [0, 10], xt: [], yt: [], fs: 34, m: [60, 40, 40, 60] }); w += `<g opacity="${seg(T, b, b + 0.4).toFixed(3)}" transform="translate(1120 190)">${o.svg}${txt(350, 262, '?', 130, '#C9C5FF', 800, 'Lexend')}</g>`; }
    return w + cap(T, 960, 725, q, end + 1, 'Which points does the line join?', C.amber, 54);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['5-1/c1'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); for (let i = 0; i < 5; i++) add(A('c1-01', 1) + 0.4 + i * 0.5, 'pop', 0.25); add(A('c1-03', 1), 'title', 0.35); add(A('c1-03', 2), 'key', 0.35); add(A('c1-04', 1), 'key', 0.35); add(A('c1-04', 2), 'key', 0.35); add(A('c1-05', 0), 'key', 0.35); add(A('c1-05', 1), 'tick', 0.3); add(A('c1-05', 3), 'tick', 0.3); add(A('c1-06', 1), 'pop', 0.35); for (let i = 1; i < 5; i++) add(A('c1-06', 2) + (i - 1) * 0.55 + 0.3, 'pop', 0.3);
    add(A('c1-07', 0), 'chalk', 0.3, 1.8); add(A('c1-07', 1), 'key', 0.3); add(A('c1-07', 1) + 1.3, 'tap', 0.4); add(A('c1-07', 1) + 1.6, 'chime', 0.35); add(A('c1-09', 0), 'chime', 0.35); add(A('c1-10', 1), 'key', 0.35); add(A('c1-10', 1) + 1.2, 'tap', 0.4); add(A('c1-11', 2), 'whoosh', 0.25, 0.8); add(A('c1-12', 0) + 0.2, 'key', 0.35); add(A('c1-12', 1) - 0.3, 'tap', 0.4); add(A('c1-12', 2), 'low', 0.3); add(A('c1-13', 0), 'paper', 0.35, 0.5); add(A('c1-14', 0), 'chime', 0.4);
    return o;
  } };
})();
