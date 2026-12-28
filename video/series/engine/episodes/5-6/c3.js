// Chapter 5.6 film "Does the batch pass? Every tablet counts" (bite c3). Six vessels, the number Q, stage S1 and stage S2.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, codePanel, ease, arrow, cross, bigTick, person, chart, BLUE, newWordBlock } = K;
  const V = [86, 91, 84, 78, 88, 90], V2 = [89, 85, 92, 87, 90, 86];
  const tab = (s, col = '#FF8FC0') => `<g transform="scale(${s})"><ellipse cy="6" rx="40" ry="20" fill="#B8467A"/><ellipse rx="40" ry="20" fill="${col}"/><path d="M-22,-6 L22,6" stroke="#FFFFFF" stroke-width="5" opacity="0.8"/></g>`;
  // glass 220 wide; d = dissolved 0..1; tb = tablet shown and its height above the bottom
  const glass = (T, d, o = {}) => { const tint = E.mix('#BFE6FF', '#FF9CCB', 0.75 * d), sp = o.spin ? Math.cos(T * 5 + (o.ph || 0)) : 1; let q = `<path d="M-100,-60 V90 a30,30 0 0 0 30,30 H70 a30,30 0 0 0 30,-30 V-60Z" fill="${tint}" opacity="0.92"/>`; if (o.tab !== undefined) q += put(0, 96 - o.tab, 1, tab(Math.max(0.12, 1 - 0.85 * d) * (o.ts || 1))); if (o.spin !== undefined) q += `<path d="M0,-170 V20" stroke="#8A86A8" stroke-width="10"/><rect x="${f(-52 * sp)}" y="16" width="${f(Math.max(6, 104 * Math.abs(sp)))}" height="26" rx="6" fill="#5E5A86" ${sp < 0 ? `transform="translate(${f(104 * sp)} 0)"` : ''}/>`; for (let i = 0; i < Math.round(14 * d); i++) q += `<circle cx="${f(-78 + ((i * 47) % 156))}" cy="${f(-40 + ((i * 61 + T * 12) % 130))}" r="6" fill="#FF6FB0" opacity="0.75"/>`; return q + `<path d="M-108,-130 V90 a38,38 0 0 0 38,38 H70 a38,38 0 0 0 38,-38 V-130" fill="none" stroke="${o.col || '#FFFFFF'}" stroke-width="${o.sw || 7}" stroke-linecap="round" opacity="0.95"/>`; };
  const outp = (T, t, x, y, w, rows) => `<g transform="translate(${x} ${y})"><rect x="${-w / 2}" y="-62" width="${w}" height="${62 + rows.length * 54}" rx="20" fill="#0B0926" stroke="${C.mint}" stroke-width="4"/>${txt(-w / 2 + 28, -28, 'OUTPUT', 22, C.mint, 800, 'Lexend', 'start')}${T > t ? rows.map((r, i) => txt(-w / 2 + 28, 22 + i * 52, r, 42, '#FFFFFF', 600, MONO, 'start')).join('') : ''}</g>`;

  // ---------- c3-01: a stone or a tablet ----------
  scene('St', 'c3-01', (T, end) => {
    const s = A('c3-01', 1), b = A('c3-01', 2), d = ease(seg(T, 0.8, s - 0.3)), g = Math.min(1, pop(T, 0.2, 1)), fall = 210 * (1 - ease(seg(T, 0.3, 0.9))); let w = put(560, 350, 1.7 * g, glass(T, d, { tab: fall })) + put(1360, 350, 1.7 * g, glass(T, 0, { tab: fall }));
    if (T > s) w += put(1360, 480, Math.min(1, pop(T, s, 1)), `<path d="M-90,40 L-66,-26 -10,-48 56,-34 92,40Z" fill="#8A86A8" stroke="#5E5A86" stroke-width="6"/><path d="M-30,-10 L10,-20 M20,10 L50,2" stroke="#5E5A86" stroke-width="6" stroke-linecap="round"/>`);
    return w + cap(T, 560, 690, 1.2, b - 0.1, 'it dissolves: it can help', C.mint, 48) + cap(T, 1360, 690, s, b - 0.1, 'like a stone: no help', RED, 48) + cap(T, 960, 720, b, end + 1, 'every batch is tested first', C.amber, 54);
  }, { first: true });

  // ---------- c3-02, 03: six glasses, the sample ----------
  const GX = (i) => 200 + i * 304;
  scene('Ve', 'c3-02', (T, end) => {
    const e = A('c3-02', 1), p = A('c3-02', 2), s = A('c3-03', 0), h = A('c3-03', 1), n = A('c3-03', 2), dk = ease(seg(T, p, n)); let w = '';
    V.forEach((v, i) => { const t = 0.2 + i * 0.12, tt = e - 0.3 + i * 0.22; w += put(GX(i), 330, Math.min(1, pop(T, t, 1)), glass(T, (v / 100) * dk, { spin: T > p - 0.2 ? 1 : 0, ph: T > p - 0.2 ? i * 0.6 : 0, ...(T > tt || T < e ? { tab: T < tt ? undefined : 300 * (1 - ease(seg(T, tt, tt + 0.5))) } : {}) }).replace('undefined', '0')) + txt(GX(i), 520, 'V' + (i + 1), 46, C.lilac, 700, 'Lexend', 'middle', seg(T, t, t + 0.3)); if (T < tt) w += put(GX(i), 60, Math.min(1, pop(T, t + 0.4, 1)), tab(1)); if (T > n + i * 0.35) w += put(GX(i), 610, Math.min(1.1, pop(T, n + i * 0.35, 1)), txt(0, 0, v + ' %', 74, C.amber, 800, 'Lexend')); });
    if (T > s - 0.1 && T < h + 1.4) { const u = seg(T, s, s + 1); w += put(960, 720, Math.min(1, pop(T, s, 1)), `${pillBox(520, 130, C.cyan)}<circle cx="-170" r="42" fill="#FFFFFF"/><path d="M-170,0 V-28 M-170,0 L${f(-170 + 26 * Math.sin(u * 4.7))},${f(-26 * Math.cos(u * 4.7))}" stroke="#2B2470" stroke-width="8" stroke-linecap="round"/>${txt(50, 24, Math.round(45 * u) + ' min', 64, '#FFFFFF', 800, 'Lexend')}`); }
    return w + cap(T, 960, 720, e, p - 0.1, 'warm water: 37 °C', C.cyan, 52) + cap(T, 960, 720, p, s - 0.2, 'a paddle stirs, slowly and evenly', C.mint, 48) + cap(T, 960, 740, n + 0.2, end + 1, 'dissolved after 45 minutes', C.amber, 50);
  });

  // ---------- c3-04: the number Q ----------
  scene('Qu', 'c3-04', (T, end) => {
    const r = A('c3-04', 1), n = A('c3-04', 2), m = A('c3-04', 3), v = A('c3-04', 4), k = ease(seg(T, v, v + 1)); let w = shown(T, 960, 340, 0.1, r - 0.3, txt(0, 0, 'Is that enough?', 110, C.amber, 800, 'Lexend'));
    w += shown(T, 470, 300, r - 0.1, end + 1, `<g transform="rotate(-4)"><path d="M-270,-190 H250 V200 H-270Z" fill="#05041A" opacity="0.35" transform="translate(12 14)"/><rect x="-280" y="-200" width="540" height="400" rx="16" fill="#8E2F3C"/><rect x="-262" y="-184" width="508" height="368" rx="8" fill="#FFFDF6"/>${txt(-8, -104, 'RULE BOOK', 62, '#8E2F3C', 800, 'Lexend')}${[0, 1, 2].map((i) => `<path d="M-220,${-44 + i * 38} H${[190, 200, 120][i]}" stroke="#C9C5E6" stroke-width="12" stroke-linecap="round"/>`).join('')}${T > n ? txt(-8, 136, T > v ? 'Q = 75 %' : 'Q = ?', 84, '#2B2470', 800, 'Lexend') : ''}</g>`) + (T > n - 0.2 ? newWordBlock(T, 'Q', ['the share that should', 'be dissolved by then'], n, end + 1, 1390) : '');
    if (T > v) w += put(1040, 775, Math.min(1, pop(T, v, 1)), `<rect x="-560" y="-34" width="1120" height="68" rx="34" fill="#1C1852" stroke="${C.lilac}" stroke-width="4"/><rect x="-556" y="-30" width="${f(1112 * 0.75 * k)}" height="60" rx="30" fill="#FF6FB0"/><path d="M${-560 + 1120 * 0.75},-56 V56" stroke="${C.amber}" stroke-width="10"/>${txt(-560 + 1120 * 0.75, -72, 'Q', 54, C.amber, 800, 'Lexend')}`);
    return w;
  });

  // ---------- c3-05 .. 07: results, stage S1 ----------
  scene('Re', 'c3-05', (T, end) => {
    const m = A('c3-05', 1), fa = A('c3-05', 2), q = A('c3-05', 3), g = A('c3-05', 4), n = A('c3-06', 0), s1 = A('c3-06', 1), ev = A('c3-06', 2), e8 = A('c3-06', 3), f4 = A('c3-07', 0), v78 = A('c3-07', 1), ab = A('c3-07', 2), no = A('c3-07', 3); let w = '';
    V.forEach((v, i) => { const bad = i === 3 && T > f4, chk = T > ev + i * 0.2 && T < f4, ok = T > f4 && i !== 3; w += `<g opacity="${ok ? 0.45 : 1}">` + put(GX(i), 300, bad ? 1.06 : 1, glass(T, v / 100, { spin: 1, ph: i * 0.6, tab: 0, col: bad ? RED : chk ? C.amber : '#FFFFFF', sw: bad || chk ? 11 : 7 })) + txt(GX(i), 500, 'V' + (i + 1), 44, C.lilac, 700, 'Lexend') + put(GX(i), 590, Math.min(1, pop(T, 0.1 + i * 0.1, 1)) * (bad ? 1.2 : 1), txt(0, 0, v + ' %', 74, bad ? RED : C.amber, 800, 'Lexend')) + '</g>'; });
    const two = (t, a, b, ca, cb, u) => shown(T, 960, 725, t, u, `<g transform="translate(-270 0)">${pillBox(460, 116, ca)}${txt(0, 22, a, 56, ca, 800, 'Lexend')}</g><g transform="translate(270 0)">${pillBox(460, 116, cb)}${txt(0, 22, b, 56, cb, 800, 'Lexend')}</g>`);
    return w + two(m, 'mean: 86', T > fa ? 'Q: 75' : 'Q: ?', C.mint, C.lilac, q - 0.1) + cap(T, 960, 725, q, n - 0.1, T > g ? 'Does the batch pass? Make a guess' : 'Does the batch pass?', C.amber, 52) + cap(T, 960, 725, n, ev - 0.1, T > s1 ? 'Stage S1 is strict' : 'Not yet', RED, 56) + cap(T, 960, 725, ev, f4 - 0.1, T > e8 ? 'each tablet: at least 75 + 5 = 80' : 'each tablet: at least Q + 5', C.amber, 54) + cap(T, 960, 725, v78, ab - 0.1, 'V4: only 78', RED, 58) + cap(T, 960, 725, ab, no - 0.1, 'above Q (75), but below 80', C.amber, 52) + cap(T, 960, 725, no, end + 1, 'the good mean does not help', RED, 52);
  });

  // ---------- c3-08: the patient ----------
  scene('Pa', 'c3-08', (T, end) => {
    const n = A('c3-08', 1), s = A('c3-08', 2), t = A('c3-08', 3); let w = put(960, 330, 1.7 * Math.min(1, pop(T, 0.2, 1)), person({ shirt: '#3DC48F', skin: '#C98E64', long: 1, mood: T > t ? 'sad' : '' }));
    w += shown(T, 420, 330, n, end + 1, `<rect x="-230" y="-130" width="460" height="260" rx="30" fill="#14113F" stroke="${C.lilac}" stroke-width="5"/>${txt(0, -20, 'the mean', 60, '#FFFFFF', 700, 'Lexend')}${txt(0, 76, '86 %', 88, C.mint, 800, 'Lexend')}<path d="M-200,110 L200,-110" stroke="${RED}" stroke-width="14" stroke-linecap="round" opacity="${seg(T, n + 1, n + 1.3).toFixed(2)}"/>`);
    w += shown(T, 1500, 330, s, end + 1, `<rect x="-230" y="-130" width="460" height="260" rx="30" fill="#14113F" stroke="${C.amber}" stroke-width="5"/><g transform="translate(0 -40)">${tab(1.7)}</g>${txt(0, 90, T > t ? 'V4: 78 %' : 'a single tablet', T > t ? 74 : 54, T > t ? RED : '#FFFFFF', 800, 'Lexend')}`) + (T > s + 0.3 ? arrow(1240, 330, 1130, 330, C.amber, seg(T, s + 0.3, s + 0.8)) : '');
    return w + cap(T, 960, 700, t, end + 1, 'and that may be the slow tablet', RED, 52);
  });

  // ---------- c3-09, 10: in Python ----------
  scene('Co', 'c3-09', (T, end) => {
    const l = A('c3-09', 1), is = A('c3-09', 2), co = A('c3-09', 3), b0 = A('c3-10', 0), z = A('c3-10', 1), nn = A('c3-10', 2), h = A('c3-10', 3), run = h + 0.1;
    const L = [cut('done = [86, 91, 84, 78, 88, 90]', seg(T, 0.3, 1.5)), cut('Q = 75', seg(T, 1.7, 2.1)), cut('below = 0', seg(T, l - 0.6, l - 0.2)), cut('for v in done:', seg(T, l, l + 0.7)), cut('    if v < Q + 5:', seg(T, is - 0.2, is + 0.7)), cut('        below = below + 1', seg(T, co, co + 0.9)), cut('print(below)', seg(T, b0, b0 + 0.6)), cut('if below == 0:', seg(T, z, z + 0.7)), cut('    print("S1: pass")', seg(T, z + 0.8, z + 1.6)), cut('else:', seg(T, nn, nn + 0.3)), cut('    print("S1: test 6 more")', seg(T, nn + 0.4, nn + 1.4))], hl = (line, a, b, col, u, v) => ({ line, a, b, col, k: env(T, u, v, 0.2, 0.2) });
    let w = put(435, 330, 0.7 * Math.min(1, pop(T, 0.1, 1)), codePanel(T, { title: 'batch.py', lines: L, bar: 10, barK: env(T, run, end, 0.2, 0.2), press: press(T, run - 0.3), hi: [hl(4, 7, 16, C.amber, is + 0.7, co - 0.1), hl(5, 8, 25, C.pink, co + 0.9, b0 - 0.1), hl(7, 3, 13, C.mint, z + 0.7, nn - 0.1)] })) + outp(T, run, 435, 740, 600, ['1', 'S1: test 6 more']);
    const st = co + 1.1, dt = Math.max(0.35, (z - 0.2 - st) / 6), below = T > st + 4 * dt ? 1 : 0;
    V.forEach((v, i) => { const x = 1010 + (i % 3) * 330, y = 150 + Math.floor(i / 3) * 220, t = 0.5 + i * 0.15, ck = T > st + i * dt, cur = ck && T < st + (i + 1) * dt, bad = v < 80; w += put(x + 30, y, Math.min(1, pop(T, t, 1)) * (cur ? 1.08 : 1), `<rect x="-145" y="-85" width="290" height="170" rx="26" fill="${ck ? E.mix('#14113F', bad ? RED : C.mint, 0.3) : '#14113F'}" stroke="${ck ? (bad ? RED : C.mint) : C.lilac}" stroke-width="${cur ? 9 : 5}"/>${txt(0, ck ? 2 : 26, v, 76, '#FFFFFF', 800, 'Lexend')}${ck ? txt(0, 60, bad ? 'True: count it' : 'False', 36, bad ? '#FFB3B3' : C.mint, 700, 'Lexend') : ''}`); });
    w += shown(T, 1370, 560, l - 0.4, end + 1, `${pillBox(560, 116, below ? RED : C.lilac)}${txt(-240, 20, 'below', 56, '#FFFFFF', 700, MONO, 'start')}${txt(240, 24, below, 72, C.amber, 800, 'Lexend', 'end')}`);
    return w + cap(T, 1370, 740, is, co - 0.1, 'less than Q + 5 = 80?', C.amber, 52) + cap(T, 1370, 740, b0, z - 0.1, 'below: the slow tablets', C.pink, 50) + cap(T, 1370, 740, z, nn - 0.1, 'zero: the stage is passed', C.mint, 50) + cap(T, 1370, 740, nn, h - 0.1, 'if not: test more', C.amber, 54) + cap(T, 1370, 740, h, end + 1, 'a single slow tablet', RED, 54);
  });

  // ---------- c3-11: the chart ----------
  scene('Ch', 'c3-11', (T, end) => {
    const b = A('c3-11', 1), ax = A('c3-11', 2), h = A('c3-11', 3), g = ease(seg(T, b + 1.2, b + 2.1)), l1 = seg(T, ax + 1.4, ax + 2.2), l2 = seg(T, h + 0.7, h + 1.5);
    let w = put(430, 390, 0.74 * Math.min(1, pop(T, 0.1, 1)), codePanel(T, { title: 'batch.py', lines: ['import matplotlib.pyplot as plt', '', 'done = [86, 91, 84, 78, 88, 90]', 'Q = 75', 'glass = ["V1", "V2", "V3",', '         "V4", "V5", "V6"]', cut('plt.bar(glass, done)', seg(T, b, b + 1)), cut('plt.axhline(Q, color="red")', seg(T, ax, ax + 1.2)), cut('plt.axhline(Q + 5,', seg(T, h - 0.4, h)), cut('            color="orange")', seg(T, h, h + 0.5)), cut('plt.show()', seg(T, h + 0.5, h + 0.7))], hi: [{ line: 7, a: 12, b: 13, col: RED, k: env(T, ax + 1.2, end, 0.2, 0.2) }, { line: 8, a: 12, b: 17, col: C.amber, k: env(T, h + 0.2, end, 0.2, 0.2) }] }));
    if (T > b + 1) { const o = chart({ w: 960, h: 620, xr: [-0.69, 5.69], yr: [0, 95.55], xt: V.map((_, i) => [i, 'V' + (i + 1)]), yt: [0, 20, 40, 60, 80], fs: 38, m: [96, 34, 34, 76] }); let q = o.svg; V.forEach((v, i) => { const y = o.Y(v * g), hot = i === 3 && T > h + 1.4; q += `<rect x="${f(o.X(i - 0.4))}" y="${f(y)}" width="${f(o.X(0.4) - o.X(-0.4))}" height="${f(o.y0 - y)}" fill="${BLUE}" ${hot ? `stroke="${RED}" stroke-width="10"` : ''}/>`; if (g > 0.95) q += txt(o.X(i), y + 190, v, 50, '#FFFFFF', 800, 'Lexend'); }); q += `<path d="M${o.x0},${f(o.Y(75))} H${f(o.x0 + (o.x1 - o.x0) * l1)}" stroke="#FF0000" stroke-width="8"/><path d="M${o.x0},${f(o.Y(80))} H${f(o.x0 + (o.x1 - o.x0) * l2)}" stroke="#FFA500" stroke-width="8"/>`; w += put(1375, 370, Math.min(1, pop(T, b + 1, 0.95)), `<g transform="translate(-480 -310)">${q}</g>`); }
    return w + cap(T, 1375, 755, ax, h - 0.1, 'axhline: a line across', C.amber, 50) + cap(T, 1375, 755, h, h + 1.6, 'at the height you want', C.amber, 50) + cap(T, 1375, 755, h + 1.7, end + 1, 'V4 stops between the lines', RED, 50);
  });

  // ---------- c3-12, 13: stage S2 ----------
  scene('S2', 'c3-12', (T, end) => {
    const n = A('c3-12', 1), g2 = A('c3-12', 2), six = A('c3-12', 3), m = A('c3-13', 0), no = A('c3-13', 1), fa = A('c3-13', 2), bi = A('c3-13', 3); let w = shown(T, 960, 70, g2, end + 1, `${pillBox(420, 100, C.cyan)}${txt(0, 20, 'STAGE S2', 58, C.cyan, 800, 'Lexend')}`);
    V.forEach((v, i) => { w += put(200 + i * 304, 270, 0.62, glass(T, v / 100, { spin: 1, ph: i, tab: 0, col: i === 3 ? RED : '#FFFFFF' })) + txt(200 + i * 304 + 84, 285, v, 48, i === 3 ? RED : C.amber, 800, 'Lexend', 'start'); const t = six + i * 0.12, u = ease(seg(T, t, t + 0.7)); if (u > 0) w += put(200 + i * 304 + 1700 * (1 - u), 500, 0.62, glass(T, (V2[i] / 100) * ease(seg(T, t + 0.8, m)), { spin: 1, ph: i, tab: 0, col: C.cyan })) + (T > m - 0.2 ? txt(200 + i * 304 + 84, 515, V2[i], 48, C.cyan, 800, 'Lexend', 'start') : ''); });
    const cond = (x, t, a) => shown(T, x, 690, t, end + 1, `${pillBox(800, 116, C.mint)}${txt(0, 20, a, 48, '#FFFFFF', 700, 'Lexend')}`);
    return w + shown(T, 960, 500, 0.2, six - 0.2, txt(0, 0, T > n ? 'No. It gets a second chance.' : 'Throw it away?', 80, T > n ? C.mint : C.amber, 800, 'Lexend')) + cond(500, m, 'mean of all 12: at least Q') + cond(1420, no, 'none more than 15 below Q') + cap(T, 960, 815, fa, bi - 0.1, 'that is fair', C.mint, 50) + cap(T, 960, 815, bi, end + 1, 'a bad tablet still stops the batch', C.amber, 46);
  });

  // ---------- c3-14: exam note ----------
  scene('Ex', 'c3-14', (T) => K.examNote(T, 'the dissolution test', [['Q', 'share dissolved at the set time', A('c3-14', 1)], ['S1', '6 tablets: each at least Q + 5', A('c3-14', 2)], ['S2', '12 tablets: mean at least Q', A('c3-14', 3)]], A('c3-14', 0) - 0.2, { x: -340 }));

  // ---------- c3-15: your turn (no answer shown) ----------
  scene('Yt', 'c3-15', (T, end) => {
    const s = A('c3-15', 0), a = A('c3-15', 1), l = A('c3-15', 2), k = A('c3-15', 3), q = A('c3-15', 4); let w = K.yourTurn(T, s - 0.1); for (let i = 0; i < 6; i++) { const cur = T > k && T < q && Math.floor((T - k) / 0.35) % 6 === i; w += put(230 + i * 292, 370, 0.9 * Math.min(1, pop(T, a + i * 0.1, 1)) * (cur ? 1.08 : 1), glass(T, 0.5, { spin: 1, ph: i, col: cur ? C.amber : '#FFFFFF', sw: cur ? 11 : 7 })) + txt(230 + i * 292, 570, '? %', 64, C.amber, 800, 'Lexend', 'middle', seg(T, a + i * 0.1, a + 0.3 + i * 0.1)); }
    return w + shown(T, 960, 680, a + 1, end + 1, `<g transform="translate(-250 0)">${pillBox(430, 112, C.pink)}${txt(0, 22, 'Q = ?', 58, C.pink, 800, 'Lexend')}</g>${T > l ? `<g transform="translate(250 0)">${pillBox(430, 112, C.cyan)}${txt(0, 22, 'limit = ?', 58, C.cyan, 800, 'Lexend')}</g>` : ''}`) + cap(T, 960, 815, q, end + 1, 'What happens to this batch at S1?', C.amber, 50);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['5-6/c3'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.3); add(0.9, 'tap', 0.3); add(A('c3-01', 1), 'low', 0.35); add(A('c3-01', 2), 'chime', 0.3); for (let i = 0; i < 6; i++) add(A('c3-02', 1) + i * 0.22 + 0.1, 'tap', 0.25); add(A('c3-02', 2), 'whoosh', 0.2, 2); add(A('c3-03', 0) + 1, 'bell', 0.3); for (let i = 0; i < 6; i++) add(A('c3-03', 2) + i * 0.35, 'pop', 0.25); add(A('c3-04', 1), 'paper', 0.35, 0.5); add(A('c3-04', 2), 'title', 0.35); add(A('c3-04', 4), 'whoosh', 0.22, 1); add(A('c3-05', 1), 'pop', 0.3); add(A('c3-05', 4), 'pop', 0.25);
    add(A('c3-06', 1), 'low', 0.3); for (let i = 0; i < 6; i++) add(A('c3-06', 2) + i * 0.2, 'tick', 0.2); add(A('c3-07', 1), 'low', 0.35); add(A('c3-08', 1), 'pop', 0.3); add(A('c3-08', 2), 'pop', 0.3); add(A('c3-09', 0), 'key', 0.35); add(A('c3-09', 1), 'key', 0.3); add(A('c3-09', 2), 'key', 0.3); add(A('c3-09', 3), 'key', 0.3); add(A('c3-10', 1), 'key', 0.35); add(A('c3-10', 2), 'key', 0.35); add(A('c3-10', 3) - 0.2, 'tap', 0.4); add(A('c3-10', 3) + 0.1, 'chime', 0.3);
    add(A('c3-11', 1), 'key', 0.35); add(A('c3-11', 1) + 1.2, 'whoosh', 0.22, 0.9); add(A('c3-11', 2), 'key', 0.35); add(A('c3-11', 2) + 1.4, 'chalk', 0.3, 0.8); add(A('c3-11', 3) + 0.7, 'chalk', 0.3, 0.8); add(A('c3-12', 1), 'chime', 0.35); add(A('c3-12', 3), 'whoosh', 0.28, 1.2); add(A('c3-13', 0), 'pop', 0.3); add(A('c3-13', 1), 'pop', 0.3); add(A('c3-14', 0), 'paper', 0.35, 0.5); add(A('c3-15', 0), 'chime', 0.4);
    return o;
  } };
})();
