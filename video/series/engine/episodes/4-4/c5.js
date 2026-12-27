// Chapter 4.4 film "Missing values: drop them or fill them?" (bite c5). A health check with two gaps. A zero is wrong, dropping
// can throw away good values, and a filled value is an estimate that never belongs in a record.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, ease, arrow, table, person, bigTick, cross } = K;
  const N = ['Asha', 'Ravi', 'Meera', 'Imran', 'Divya'], PU = [72, null, 80, 68, 76], SL = [7, 6, null, 8, 5], P = [{ shirt: '#4FB6E8', long: 1 }, { shirt: '#3FC79A', skin: '#8F5B3A' }, { shirt: '#F2A93B', long: 1, skin: '#E0AC82' }, { shirt: '#E8734A', skin: '#A8704A' }, { shirt: '#9A7CF0', long: 1, skin: '#D39B70' }];
  const heart = (c = '#FF5C7A') => `<path d="M0,40 C-60,0 -52,-46 -22,-46 C-8,-46 0,-34 0,-26 C0,-34 8,-46 22,-46 C52,-46 60,0 0,40Z" fill="${c}"/>`, moon = () => `<path d="M14,-46 a46,46 0 1 0 34,66 a38,38 0 0 1 -34,-66Z" fill="${C.amber}"/>`;
  // the table. o: nan (0 blank .. 1 NaN), pu/sl overrides, y places, k opacity, x shift, hi per row
  const tb = (o = {}) => table({ cols: [{ n: 'pulse', w: 220, col: '#FF9DB0', k: o.ck ? o.ck[0] : 1, hi: o.h0 || 0 }, { n: 'sleep', w: 220, col: C.amber, k: o.ck ? o.ck[1] : 1, hi: o.h1 || 0 }], lw: 210, h: 92, fs: 48, rows: N.map((l, i) => { const gap = (v, a) => (v == null ? (a != null ? a : (o.nan ?? 1) > 0.5 ? 'NaN' : '') : v); return { l, v: [gap(PU[i], o.pu), gap(SL[i], o.sl)], vc: [PU[i] == null ? (o.pc || '#FF9A9A') : null, SL[i] == null ? (o.sc || '#FF9A9A') : null], vo: o.vo ? o.vo(i) : null, y: o.y ? o.y[i] : i, k: o.k ? o.k[i] : 1, x: o.x ? o.x[i] : 0, hi: o.hi ? o.hi[i] || 0 : 0, col: (o.hc && o.hc[i]) || C.amber }; }) });
  const qm = (T, t0, t1) => (T > t0 && T < t1 ? put(400, 575, Math.min(1.0, pop(T, t0, 0.9)), `<circle r="44" fill="${C.amber}"/>${txt(0, 24, '?', 68, '#14113F', 800, 'Lexend')}`) : '');

  // ---------- c5-01, 02: the health check ----------
  scene('He', 'c5-01', (T, end) => {
    const fi = A('c5-01', 1), pu = W('c5-01', 1, 'pulse') - 0.2, sl = W('c5-01', 1, 'hours') - 0.2, g = A('c5-02', 0), r = A('c5-02', 1), m = A('c5-02', 2), nn = A('c5-02', 3), nt = A('c5-02', 4), mv = ease(seg(T, g - 0.6, g + 0.2)); let w = '';
    N.forEach((n, i) => { const sel = (i === 1 && T > r && T < m) || (i === 2 && T > m && T < nn), x = 300 + i * 330, x2 = 240 + (i % 3) * 210 + (i > 2 ? 105 : 0), y2 = i > 2 ? 560 : 250; w += put(x + (x2 - x) * mv, 330 + (y2 - 330) * mv, (1.15 - 0.4 * mv) * Math.min(1, pop(T, 0.3 + i * 0.15, 1)) * (sel ? 1.12 : 1), person(P[i])) + txt(x, 170, n, 44, '#FFFFFF', 700, 'Lexend', 'middle', (1 - mv) * seg(T, fi, fi + 0.4))
      + `<g opacity="${(1 - mv).toFixed(3)}"><g opacity="${seg(T, pu + i * 0.12, pu + 0.3 + i * 0.12).toFixed(3)}" transform="translate(${x - 62} 560)"><g transform="scale(0.72)">${heart(PU[i] == null ? '#6F6AA8' : undefined)}</g>${txt(0, 86, PU[i] ?? '', 50, '#FFFFFF', 800, MONO)}</g><g opacity="${seg(T, sl + i * 0.12, sl + 0.3 + i * 0.12).toFixed(3)}" transform="translate(${x + 62} 560)"><g transform="scale(0.72)">${moon()}</g>${txt(0, 86, SL[i] ?? '', 50, '#FFFFFF', 800, MONO)}</g></g>`; });
    if (mv > 0) w += `<g opacity="${mv.toFixed(3)}" transform="translate(1000 90)">${tb({ nan: T > nn ? 1 : 0 })}</g>`;
    const ring = (x, y, t0) => (T > t0 ? `<rect x="${x}" y="${y}" width="204" height="76" rx="18" fill="none" stroke="${T > nn ? C.amber : RED}" stroke-width="7" stroke-dasharray="${T > nn ? 'none' : '16 10'}" opacity="${seg(T, t0, t0 + 0.3).toFixed(3)}"/>` : '');
    w += ring(1218, 282, r) + ring(1438, 374, m);
    return w + cap(T, 1330, 710, r, m - 0.1, 'nobody took his pulse', '#FF9A9A', 48) + cap(T, 1330, 710, m, nn - 0.1, 'she forgot to say it', '#FF9A9A', 48) + cap(T, 1330, 710, nt, end + 1, 'NaN = not a number', C.amber, 52);
  }, { first: true });

  // ---------- c5-03 .. 10: skip, zero, drop, fill ----------
  const TX = 1010, TY = 90;
  scene('Do', 'c5-03', (T, end) => {
    const a = A('c5-03', 0), am = A('c5-03', 1), sk = A('c5-03', 2), wk = A('c5-03', 3), z0 = A('c5-04', 0), zz = A('c5-04', 1), zf = A('c5-04', 2), zq = A('c5-04', 4), f0 = A('c5-05', 0), f2 = A('c5-05', 2), f3 = A('c5-05', 3), f4 = A('c5-05', 4), f5 = A('c5-05', 5), d0 = A('c5-06', 0), d1 = A('c5-06', 2), dq = A('c5-06', 4), t0 = A('c5-07', 0), t1 = A('c5-07', 1), t2 = A('c5-07', 2), t3 = A('c5-07', 3), t4 = A('c5-07', 4), s0 = A('c5-08', 0), s1 = A('c5-08', 1), s2 = A('c5-08', 2), i0 = A('c5-09', 0), i1 = A('c5-09', 1), i2 = A('c5-09', 2), p0 = A('c5-10', 0), pf = W('c5-10', 0, 'fill') - 0.2, p1 = A('c5-10', 1), p2 = A('c5-10', 2);
    // the program
    let l4, l5 = '', l6 = '', out = '', ot = 0;
    if (T < d0 - 0.2) { l4 = T < zf ? cut('p = df["pulse"]', seg(T, a + 0.3, a + 1.3)) : 'p = df["pulse"]' + cut('.fillna(0)', seg(T, zf, zf + 1)); l5 = cut('print(p.mean())', seg(T, am, am + 0.8)); if (T > am + 1.3 && T < zf - 0.2) { out = '74.0'; ot = am + 1.3; } if (T > f0) { out = '59.2'; ot = f0; } }
    else if (T < i0 - 0.2) { l4 = T < s0 ? cut('d = df.dropna()', seg(T, d1, d1 + 1.1)) : T < s1 ? 'd = df.dropna()' : 'd = df.dropna(' + cut('subset=["pulse"]', seg(T, s1, s1 + 1.4)) + ')'; l5 = cut('print(len(d))', seg(T, d1 + 1.2, d1 + 2)); if (T > t0 && T < s0 + 0.3) { out = '3'; ot = t0; } if (T > s2 + 0.8) { out = '4'; ot = s2 + 0.8; } }
    else { l4 = cut('s = df["sleep"]', seg(T, p0, p0 + 0.9)); l5 = cut('s = s.fillna(s.median())', seg(T, pf, pf + 1.6)); l6 = cut('print(list(s))', seg(T, p1 - 0.4, p1 + 0.2)); if (T > p1 + 0.6) { out = '[7.0, 6.0, 6.5, 8.0, 5.0]'; ot = p1 + 0.6; } }
    const runs = [am + 1.3, f0, t0, s2 + 0.8, p1 + 0.6], ba = runs.reduce((q, r) => q + env(T, r - 0.3, r + 1.3, 0.15, 0.3), 0);
    let w = desk(T, a - 0.8, { px: 400, ps: 0.78, title: 'health.py', lines: ['import pandas as pd', '', 'df = pd.read_csv("health.csv")', l4, l5, l6], bar: ba > 0 ? (T > i0 ? 5 : 4) : null, barK: ba, press: runs.reduce((q, r) => q + press(T, r - 0.3), 0), hi: [{ line: 3, a: 15, b: 25, col: C.amber, k: env(T, zf + 1, d0 - 0.3, 0.2, 0.3) }, { line: 3, a: 14, b: 30, col: C.mint, k: env(T, s1 + 1.4, i0 - 0.3, 0.2, 0.3) }], rows: [{ s: out, k: seg(T, ot, ot + 0.3), col: T > f0 && T < d0 ? '#FF9A9A' : undefined }] }, 1, 280);
    // the table: which rows are gone?
    const g1 = ease(seg(T, t1, t1 + 0.8)), g2a = ease(seg(T, W('c5-07', 1, 'Meera') - 0.1, W('c5-07', 1, 'Meera') + 0.7)), back = ease(seg(T, s2, s2 + 0.8)), g2 = g2a * (1 - back), nw = ease(seg(T, i0 - 0.5, i0)), gr = g1 * (1 - nw), up = (j) => (j > 1 ? gr : 0) + (j > 2 ? g2 : 0), hm = env(T, t3, s0, 0.2, 0.3);
    const zero = T > zf + 0.8 && T < d0 - 0.2, fil = T > p1;
    const sm = env(T, i0, p0 - 0.3, 0.3, 0.3);
    if (sm < 1) w += `<g opacity="${(1 - sm).toFixed(3)}" transform="translate(${TX} ${TY})">${tb({ pu: zero ? '0' : null, pc: zero ? RED : undefined, sl: fil ? '6.5' : null, sc: fil ? C.mint : undefined, y: N.map((_, j) => j - up(j)), k: [1, 1 - gr, 1 - g2 * (1 - 0.0), 1, 1], x: [0, 260 * gr, 260 * g2, 0, 0], hi: [0, env(T, sk, wk, 0.2, 0.3) + env(T, f2, d0 - 0.2, 0.2, 0.3), Math.max(env(T, t3, t4 + 1, 0.2, 0.3) * (1 - g2), env(T, s2 + 0.8, i0 - 0.6, 0.2, 0.3)), 0, 0], hc: { 1: RED, 2: C.mint }, h0: env(T, a, d0 - 0.2, 0.2, 0.3) * 0.7 + env(T, s1, i0 - 0.5, 0.2, 0.3), h1: env(T, p0, end + 1, 0.2, 0.3) })}</g>`;
    // Meera's good value, thrown away
    if (hm > 0) w += `<g opacity="${hm.toFixed(3)}">${put(1340, 545, 1, `<rect x="-300" y="-52" width="600" height="104" rx="26" fill="#1C1852" stroke="${C.mint}" stroke-width="6"/>${txt(-262, 18, 'Meera', 48, '#FFFFFF', 700, 'Lexend', 'start')}${txt(40, 18, '80', 56, C.mint, 800, MONO)}${txt(258, 18, 'NaN', 48, '#FF9A9A', 700, MONO, 'end')}`)}</g>`;
    // Ravi waves
    if (T > f3 && T < d0 - 0.3) w += put(860, 560, 0.8 * Math.min(1, pop(T, f3, 0.9)), person(P[1]) + `<path d="M58,40 L${f(104 + 10 * Math.sin(T * 9))},-36" stroke="#8F5B3A" stroke-width="22" stroke-linecap="round"/>`);
    // the median of the sleep column
    if (sm > 0) { const v = [5, 6, 7, 8]; w += `<g opacity="${sm.toFixed(3)}">${txt(1390, 170, 'sleep, in order', 48, C.amber, 700, 'Lexend')}${v.map((q, j) => put(1390 + (j - 1.5) * 190, 300, Math.min(1.05, pop(T, i0 + 0.3 + j * 0.15, 0.9)), `<rect x="-76" y="-60" width="152" height="120" rx="26" fill="${j === 1 || j === 2 ? E.mix('#1C1852', C.mint, 0.5 * seg(T, i1, i1 + 0.4)) : '#1C1852'}" stroke="${C.amber}" stroke-width="5"/>${txt(0, 24, q, 66, '#FFFFFF', 800, MONO)}`)).join('')}${put(1390, 470, Math.min(1.1, pop(T, W('c5-09', 1, 'median') - 0.2, 0.9)), `<path d="M0,-96 V-60" stroke="${C.mint}" stroke-width="8"/><rect x="-190" y="-60" width="380" height="120" rx="30" fill="${C.mint}"/>${txt(0, 22, 'median 6.5', 58, '#0B4A3A', 800, 'Lexend')}`)}</g>`; }
    w += qm(T, zq, f0 - 0.1) + qm(T, dq, t0 - 0.1);
    const c = (x0, x1, s, col, z = 48) => cap(T, 1335, 720, x0, x1, s, col, z);
    return w + c(sk, z0 - 0.1, 'mean() skips the gap', C.mint) + c(zz, zf - 0.1, 'write a zero there?', C.amber) + c(zf, zq - 0.1, 'fillna(0)', C.amber, 56) + c(zq, f0 - 0.1, 'Make a guess', C.amber, 56) + c(f0 + 0.2, f2 - 0.1, 'far too low', RED, 54) + c(f2, f3 - 0.1, 'a pulse of zero?', RED, 54) + c(f3, f4 - 0.1, 'alive and well', C.mint, 54) + c(f4, f5 - 0.1, 'empty is not zero', C.amber, 54) + c(f5, d0 - 0.2, 'we do not know', C.amber, 54)
      + c(d1, dq - 0.1, 'drop rows with a gap', C.cyan) + c(dq, t0 - 0.1, 'Make a guess', C.amber, 56) + c(t0, t1 - 0.1, 'only 3 rows stay', RED, 54) + c(t3, t4 - 0.1, 'her pulse was fine', C.mint, 52) + c(t4, s0 - 0.1, 'a good value, thrown away', RED, 46) + c(s1, s2 - 0.1, 'look only at pulse', C.mint, 52) + c(s2, i0 - 0.4, 'Meera stays', C.mint, 54) + cap(T, 1390, 640, i2, p0 - 0.2, 'no strange value can pull it', C.mint, 44) + c(p1, end + 1, 'an estimate: 6.5', C.mint, 52);
  });

  // ---------- c5-11 .. 13: be honest ----------
  scene('Ho', 'c5-11', (T, end) => {
    const a = A('c5-11', 0), no = A('c5-11', 1), mu = A('c5-11', 2), rec = A('c5-11', 3), th = A('c5-11', 4), co = A('c5-12', 0), rp = A('c5-12', 1), w0 = A('c5-13', 0), q = [1, 2, 3].map((i) => A('c5-13', i)), o1 = 1 - seg(T, co - 0.4, co - 0.05), o2 = seg(T, co, co + 0.3) * (1 - seg(T, w0 - 0.4, w0 - 0.05)); let w = '';
    if (o1 > 0) {
      const lab = T > W('c5-11', 3, 'lab') - 0.5, fixed = T > th;
      const doc = (x, t0, title, col) => put(x, 330, Math.min(1, pop(T, t0, 1)), `<rect x="-250" y="-250" width="512" height="512" rx="24" fill="#05041A" opacity="0.35"/><rect x="-256" y="-260" width="512" height="512" rx="24" fill="#FFFDF6"/><rect x="-256" y="-260" width="512" height="92" rx="24" fill="${col}"/>${txt(0, -198, title, 46, '#FFFFFF', 800, 'Lexend')}${txt(-210, -88, 'Meera', 46, '#2B2470', 700, 'Lexend', 'start')}${txt(-210, 8, 'pulse', 44, '#6F6AA8', 600, 'Lexend', 'start')}${txt(210, 8, '80', 50, '#2B2470', 800, MONO, 'end')}${txt(-210, 104, 'sleep', 44, '#6F6AA8', 600, 'Lexend', 'start')}${fixed ? '<rect x="70" y="58" width="146" height="66" rx="12" fill="none" stroke="#E8453C" stroke-width="5" stroke-dasharray="12 8"/>' : txt(210, 104, '6.5', 50, '#1E9E6A', 800, MONO, 'end')}${fixed ? txt(0, 200, 'measure again', 42, '#E8453C', 700, 'Lexend') : ''}`);
      w += `<g opacity="${o1.toFixed(3)}">` + doc(620, a, 'Patient record', '#4B3FB0') + (T > mu && !fixed ? put(620, 515, Math.min(1.05, pop(T, mu, 0.8)), `<g transform="rotate(-5)"><rect x="-210" y="-54" width="420" height="108" rx="16" fill="#FFFDF6" fill-opacity="0.9" stroke="#E8453C" stroke-width="10"/>${txt(0, 22, 'MADE UP', 64, '#E8453C', 800, 'Lexend')}</g>`) : '');
      w += shown(T, 1370, 220, no, co, `${pillBox(760, 130, C.amber)}${txt(0, 20, 'nobody measured 6.5', 54, C.amber, 800, 'Lexend')}`) + shown(T, 1370, 380, rec, co, `${pillBox(760, 130, RED)}${txt(0, 20, 'not allowed in a record', 52, '#FF9A9A', 800, 'Lexend')}`) + shown(T, 1370, 540, th, co, `${pillBox(760, 130, C.mint)}${txt(0, 20, 'there, a gap stays a gap', 52, C.mint, 800, 'Lexend')}`) + '</g>';
    }
    if (o2 > 0) {
      const v = [7, 6, 6.5, 8, 5]; w += `<g opacity="${o2.toFixed(3)}">` + put(560, 330, 1, `<rect x="-380" y="-250" width="760" height="500" rx="36" fill="#0E0C2E" stroke="${C.lilac}" stroke-width="5"/>${txt(0, -186, 'a copy, for a chart', 48, C.lilac, 700, 'Lexend')}<path d="M-320,170 H320" stroke="#C9C5FF" stroke-width="6" stroke-linecap="round"/>${v.map((q2, i) => { const h = 34 * q2 * ease(seg(T, co + 0.3 + i * 0.12, co + 0.9 + i * 0.12)), x = -270 + i * 122; return `<rect x="${x}" y="${f(166 - h)}" width="84" height="${f(h)}" rx="10" fill="${i === 2 ? 'none' : C.amber}" ${i === 2 ? `stroke="${C.mint}" stroke-width="6" stroke-dasharray="14 9"` : ''}/>${txt(x + 42, 214, N[i], 32, '#FFFFFF', 600, 'Lexend')}`; }).join('')}`);
      w += shown(T, 1380, 330, rp, w0, `<rect x="-370" y="-170" width="740" height="340" rx="20" fill="#FFFDF6"/>${txt(-320, -100, 'Report', 46, '#4B3FB0', 800, 'Lexend', 'start')}<path d="M-320,-68 H320" stroke="#C9C5FF" stroke-width="4"/>${txt(-320, 0, '1 missing value in sleep,', 46, '#2B2470', 600, 'Lexend', 'start')}${txt(-320, 66, 'filled with the median (6.5).', 46, '#2B2470', 600, 'Lexend', 'start')}`) + '</g>'; }
    if (T > w0 - 0.1) { const cd = (x, t0, n, s1, s2, col) => shown(T, x, 380, t0, end + 1, `${pillBox(520, 360, col)}<circle cy="-94" r="48" fill="${col}"/>${txt(0, -74, n, 58, '#14113F', 800, 'Lexend')}${txt(0, 40, s1, 50, '#FFFFFF', 700, 'Lexend')}${txt(0, 108, s2, 50, '#FFFFFF', 700, 'Lexend')}`); w += txt(960, 130, 'Before you touch a gap', 60, '#FFFFFF', 800, 'Lexend', 'middle', seg(T, w0, w0 + 0.4)) + cd(380, q[0], '1', 'Which column', 'do I need?', C.cyan) + cd(960, q[1], '2', 'Is this', 'a record?', C.pink) + cd(1540, q[2], '3', 'Will people know', 'what I did?', C.amber); }
    return w;
  });

  // ---------- c5-14: exam note ----------
  scene('Ex', 'c5-14', (T) => K.examNote(T, 'missing values', [['NaN', 'missing, not zero', A('c5-14', 1)], ['dropna()', 'removes rows with a gap', A('c5-14', 2)], ['fillna(x)', 'puts x into the gap', A('c5-14', 3)]], A('c5-14', 0) - 0.2, { x: -160 }));

  // ---------- c5-15: your turn (no answer shown) ----------
  scene('Yt', 'c5-15', (T, end) => {
    const s0 = A('c5-15', 0), a = A('c5-15', 1), g = A('c5-15', 2), q = A('c5-15', 4), dr = W('c5-15', 1, 'drop') - 0.2, r = (i) => env(T, g + i * 0.7, g + 0.7 + i * 0.7, 0.15, 0.2);
    return K.yourTurn(T, s0 - 0.1) + `<g opacity="${seg(T, a, a + 0.4).toFixed(3)}" transform="translate(250 230)">${table({ cols: [{ n: '?', w: 200, col: '#FF9DB0' }, { n: '?', w: 200, col: C.amber }], lw: 200, h: 96, fs: 50, rows: [0, 1, 2].map((i) => ({ l: '?', v: ['?', '?'], hi: r(i) })) })}</g>` + arrow(900, 420, 1020, 420, C.amber, seg(T, dr, dr + 0.5)) + shown(T, 1370, 420, dr, end + 1, `${pillBox(620, 170, C.cyan)}${txt(0, 26, '.dropna()', 78, C.cyan, 800, MONO)}`) + cap(T, 960, 720, q, end + 1, 'How many rows will stay?', C.amber, 56);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['4-4/c5'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); add(W('c5-01', 1, 'pulse') - 0.2, 'pop', 0.3); add(W('c5-01', 1, 'hours') - 0.2, 'pop', 0.3); add(A('c5-02', 0) - 0.5, 'whoosh', 0.25, 0.8); add(A('c5-02', 1), 'low', 0.25); add(A('c5-02', 2), 'low', 0.25); add(A('c5-02', 3), 'title', 0.3);
    add(A('c5-03', 0) + 0.3, 'key', 0.3); add(A('c5-03', 1), 'key', 0.3); add(A('c5-04', 2), 'key', 0.35); add(A('c5-06', 2), 'key', 0.35); add(A('c5-08', 1), 'key', 0.35); add(A('c5-10', 0), 'key', 0.35); add(W('c5-10', 0, 'fill') - 0.2, 'key', 0.3);
    for (const [r, s] of [[A('c5-03', 1) + 1.3, 'chime'], [A('c5-05', 0), 'low'], [A('c5-07', 0), 'low'], [A('c5-08', 2) + 0.8, 'chime'], [A('c5-10', 1) + 0.6, 'chime']]) { add(r - 0.3, 'tap', 0.4); add(r, s, 0.35); }
    add(A('c5-07', 1), 'whoosh', 0.25, 0.8); add(A('c5-08', 2), 'whoosh', 0.2, 0.8); add(A('c5-09', 0) + 0.3, 'pop', 0.25); add(W('c5-09', 1, 'median') - 0.2, 'chime', 0.3); add(A('c5-11', 2), 'shutter', 0.35); add(A('c5-11', 4), 'tick', 0.35); add(A('c5-12', 0) + 0.3, 'pop', 0.25); add(A('c5-12', 1), 'paper', 0.3, 0.5);
    for (let i = 1; i < 4; i++) add(A('c5-13', i), 'pop', 0.3); add(A('c5-14', 0), 'paper', 0.35, 0.5); add(A('c5-15', 0), 'chime', 0.4);
    return o;
  } };
})();
