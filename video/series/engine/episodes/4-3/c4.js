// Chapter 4.3 film "describe(): what the average hides" (bite c4). Six patients, six bars. A single long wait pulls the mean line
// away from everybody else; the median line stays where it is.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, codePanel, ease, arrow, person, bigTick } = K;
  const N = ['Asha', 'Ravi', 'Meera', 'Imran', 'Divya', 'John'], V = [5, 10, 5, 90, 10, null], P = [{ shirt: '#4FB6E8', long: 1 }, { shirt: '#3FC79A', skin: '#8F5B3A' }, { shirt: '#F2A93B', long: 1, skin: '#E0AC82' }, { shirt: '#E8734A', skin: '#A8704A' }, { shirt: '#9A7CF0', long: 1, skin: '#D39B70' }, { shirt: '#5AA9C9', skin: '#8F5B3A', hair: '#8E8E9A' }], BC = [C.cyan, C.mint, C.amber, '#FF8A5C', C.lilac, '#6F6AA8'];
  const card = (s, k = 1) => `<rect x="-78" y="-44" width="166" height="98" rx="18" fill="#05041A" opacity="0.35"/><rect x="-83" y="-50" width="166" height="98" rx="18" fill="#FFFDF6"/>${s === '' ? '<rect x="-60" y="-28" width="120" height="54" rx="10" fill="none" stroke="#B9B4E8" stroke-width="5" stroke-dasharray="12 9"/>' : txt(0, 18, s, 56, '#2B2470', 800, MONO, 'middle', k)}`;
  const clock = (T) => { const a = T * 1.6; return `<circle r="70" fill="#FFFFFF"/><circle r="70" fill="none" stroke="#8B87F5" stroke-width="10"/><path d="M0,0 L${f(44 * Math.sin(a))},${f(-44 * Math.cos(a))}" stroke="#2B2470" stroke-width="9" stroke-linecap="round"/><path d="M0,0 L${f(28 * Math.sin(a / 12))},${f(-28 * Math.cos(a / 12))}" stroke="#E8453C" stroke-width="9" stroke-linecap="round"/><circle r="8" fill="#2B2470"/>`; };

  // ---------- c4-01, 02: the waiting room ----------
  scene('Wa', 'c4-01', (T, end) => {
    const six = A('c4-01', 1), wr = A('c4-01', 2), q = A('c4-02', 0), q2 = A('c4-02', 1); let w = put(960, 130, Math.min(1, pop(T, 0.3, 1)), clock(T));
    N.forEach((n, i) => { const x = 285 + i * 270; w += put(x, 360, Math.min(1, pop(T, six - 0.2 + i * 0.13, 1)), person({ ...P[i], mood: i === 3 && T > wr ? 'sad' : '' })) + (T > six ? txt(x, 226, n, 40, '#FFFFFF', 700, 'Lexend', 'middle', seg(T, six + i * 0.13, six + 0.4 + i * 0.13)) : '') + put(x, 565, Math.min(1.05, pop(T, wr + 0.5 + i * 0.28, 0.9)), card(V[i] == null ? '' : V[i])); });
    return w + cap(T, 960, 690, wr + 2.4, q - 0.1, 'waiting time in minutes', C.cyan, 48) + shown(T, 960, 700, q2, end + 1, `<rect x="-560" y="-56" width="1120" height="112" rx="40" fill="#FFFDF6"/>${txt(0, 20, 'Do our patients wait too long?', 58, '#2B2470', 800, 'Lexend')}`);
  }, { first: true });

  // ---------- bars: one per patient. ord: place of each patient (may move), mx: length of Imran's bar ----------
  const BX = 260, U = 4.2, RH = 62;
  function bars(T, o = {}) {
    let w = `<rect x="60" y="0" width="720" height="${RH * 6 + 42}" rx="28" fill="#14113F" fill-opacity="0.86" stroke="#5B4FC4" stroke-width="4"/>`;
    N.forEach((n, i) => { const y = 22 + RH * (o.ord ? o.ord[i] : i), v = i === 3 && o.mx ? o.mx : V[i], k = o.k ? o.k(i) : 1, g = o.hi ? o.hi[i] || 0 : 0, d = o.dim ? o.dim[i] || 0 : 0; if (k <= 0) return;
      w += `<g opacity="${(1 - 0.65 * d).toFixed(3)}">` + txt(BX - 20, y + 42, n, 40, g > 0.5 ? C.amber : '#FFFFFF', 700, 'Lexend', 'end') + (v == null ? `<rect x="${BX}" y="${y + 9}" width="150" height="44" rx="12" fill="none" stroke="${g > 0.5 ? C.amber : '#8B87C9'}" stroke-width="5" stroke-dasharray="12 9"/>${g > 0.5 ? txt(BX + 75, y + 44, '?', 38, C.amber, 800, 'Lexend') : ''}` : `<rect x="${BX}" y="${y + 9}" width="${f(Math.min(384, v * U) * k)}" height="44" rx="12" fill="${BC[i]}" stroke="#FFFFFF" stroke-width="${f(6 * g)}"/>${txt(762, y + 43, (i === 3 && o.mxs) || v, 38, '#FFFFFF', 700, MONO, 'end', k)}`) + '</g>'; });
    const vline = (v, k, col, s, up) => k > 0 ? `<g opacity="${k.toFixed(3)}"><path d="M${f(BX + v * U)},-14 V${RH * 6 + 56}" stroke="${col}" stroke-width="7" stroke-dasharray="14 10"/><rect x="${f(BX + v * U - 82)}" y="${up ? -66 : RH * 6 + 46}" width="164" height="54" rx="27" fill="${col}"/>${txt(BX + v * U, up ? -28 : RH * 6 + 84, s, 36, '#14113F', 800, 'Lexend')}</g>` : '';
    return w + vline(o.mean ?? 24, o.mk || 0, C.amber, 'mean', 1) + vline(o.med ?? 10, o.dk || 0, C.mint, 'median', 0);
  }
  const L = ['import pandas as pd', '', 'df = pd.read_csv("visits.csv")', 'print(df.describe().round(1))'];
  const O = [['', 'wait'], ['count', '5.0'], ['mean', '24.0'], ['std', '37.0'], ['min', '5.0'], ['25%', '5.0'], ['50%', '10.0'], ['75%', '10.0'], ['max', '90.0']];
  const big = (T, t0, hi) => { if (T < t0) return ''; let w = `<rect x="0" y="0" width="560" height="694" rx="28" fill="#0E0C2E" stroke="${C.mint}" stroke-width="5"/>${txt(30, 40, 'OUTPUT', 28, C.mint, 700, 'Lexend', 'start')}`; O.forEach(([a, b], j) => { const g = hi[j] || 0, y = 52 + j * 70, k = seg(T, t0 + j * 0.12, t0 + 0.25 + j * 0.12); w += (g > 0 ? `<rect x="14" y="${y + 3}" width="532" height="64" rx="16" fill="${g > 0 ? (hi.col && hi.col[j]) || C.amber : ''}" opacity="${(0.9 * g).toFixed(3)}"/>` : '') + txt(40, y + 51, a, 48, g > 0.5 ? '#14113F' : C.cyan, 700, MONO, 'start', k) + txt(520, y + 51, b, 48, g > 0.5 ? '#14113F' : '#FFFFFF', 700, MONO, 'end', k); }); return w; };

  // ---------- c4-03 .. 05: read, describe, run ----------
  scene('De', 'c4-03', (T, end) => {
    const a = A('c4-03', 0), sx = A('c4-03', 1), yr = A('c4-03', 2), nb = A('c4-03', 3), d = A('c4-04', 0), wd = A('c4-04', 1), lk = A('c4-04', 2), rn = A('c4-05', 0), lot = A('c4-05', 1), dw = A('c4-05', 2), sl = A('c4-05', 3), r = rn + 0.7;
    let w = put(400, 175, 0.78 * Math.min(1, pop(T, a - 0.8, 1)), codePanel(T, { title: 'visits.py', lines: [cut(L[0], seg(T, a - 0.2, a + 0.5)), '', cut(L[2], seg(T, a + 0.5, a + 2)), cut(L[3], seg(T, wd - 0.2, wd + 2))], bar: T > r - 0.3 ? 3 : null, barK: seg(T, r - 0.3, r), press: press(T, r - 0.3), hi: [{ line: 3, a: 9, b: 19, col: C.amber, k: env(T, wd + 1.2, rn, 0.2, 0.3) }] }));
    if (T > sx - 0.4) w += put(-20, 385, 1, bars(T, { k: (i) => ease(seg(T, sx - 0.4 + i * 0.1, sx + 0.2 + i * 0.1)) }));
    // a year of rows scrolls by
    const yk = env(T, yr, d - 0.1, 0.3, 0.3);
    if (yk > 0) { let r2 = ''; for (let i = 0; i < 26; i++) { const y = ((i * 44 - (T - yr) * 300) % 1144 + 1144) % 1144 - 60; r2 += `<rect x="30" y="${f(y)}" width="${120 + (i * 37) % 60}" height="22" rx="8" fill="#8B87C9"/><rect x="250" y="${f(y)}" width="${40 + (i * 53) % 230}" height="22" rx="8" fill="${BC[i % 5]}"/>`; } w += `<clipPath id="yr"><rect x="0" y="0" width="560" height="640" rx="28"/></clipPath><g opacity="${yk.toFixed(3)}" transform="translate(1110 40)"><rect width="560" height="640" rx="28" fill="#14113F" stroke="#5B4FC4" stroke-width="5"/><g clip-path="url(#yr)">${r2}</g></g>` + cap(T, 1390, 740, nb, d - 0.1, 'Nobody reads all this', C.amber, 50); }
    w += shown(T, 1390, 330, d, rn - 0.1, `${pillBox(720, 230, C.amber)}${txt(0, 8, 'describe()', 92, C.amber, 800, MONO)}${txt(0, 78, 'a summary of the numbers', 46, '#FFFFFF', 600, 'Lexend')}`) + cap(T, 1390, 560, lk, rn - 0.1, 'every column of numbers', C.cyan, 48);
    w += T > r ? put(1110, 40, 1, big(T, r, {})) : '';
    return w + cap(T, 1390, 800, dw, end + 1, 'slowly, from the top', C.mint, 48);
  });

  // ---------- c4-06 .. 13: line by line ----------
  scene('Li', 'c4-06', (T, end) => {
    const c0 = A('c4-06', 0), c1 = A('c4-06', 1), six = A('c4-06', 2), ms = A('c4-06', 3), fg = A('c4-06', 4), m0 = A('c4-07', 0), m1 = A('c4-07', 1), fi = A('c4-07', 2), qu = A('c4-07', 4), x0 = A('c4-08', 0), x1 = A('c4-08', 1), lo = A('c4-08', 2), si = A('c4-09', 0), pu = A('c4-09', 1), nb = A('c4-09', 2), g0 = A('c4-10', 0), g1 = A('c4-10', 1), so = A('c4-10', 2), md = A('c4-10', 3), te = A('c4-10', 4), l0 = A('c4-11', 0), im = A('c4-11', 1), mj = A('c4-11', 2), mn = A('c4-11', 3), an = A('c4-12', 0), h0 = A('c4-13', 0), sd = A('c4-13', 1), qr = A('c4-13', 2);
    const an0 = T > an - 0.3 && T < h0 - 0.1, hi = { 1: env(T, c0, m0 - 0.1, 0.2, 0.3), 2: env(T, m0, x0 - 0.1, 0.2, 0.3) + env(T, pu, g0, 0.2, 0.3), 4: env(T, x0, si, 0.2, 0.3), 8: env(T, x0 + 0.8, si, 0.2, 0.3), 6: env(T, g1, an - 0.3, 0.2, 0.3), 3: env(T, sd, qr - 0.1, 0.2, 0.3), 5: env(T, qr, end + 1, 0.2, 0.3), 7: env(T, qr, end + 1, 0.2, 0.3), col: { 6: C.mint, 5: C.lilac, 7: C.lilac, 1: C.cyan } };
    // place of each patient, sorted by waiting time (John has no value and leaves)
    const q = ease(seg(T, so, so + 1.2)), to = [0, 2, 1, 4, 3, 5], ord = to.map((t, i) => i + (t - i) * q);
    const day = ease(seg(T, im + 0.3, im + 2)) * (1 - seg(T, an - 0.4, an)), mx = 90 + 1350 * day, mean = Math.min(90, 24 + 270 * day), mk = Math.max(env(T, m1, g0, 0.3, 0.4), env(T, im - 0.4, an - 0.2, 0.3, 0.3)), dk = env(T, md, end + 1, 0.3, 0.3), ex = env(T, x0, si, 0.2, 0.3), far = env(T, nb, g0, 0.2, 0.3), oth = env(T, si, nb, 0.2, 0.3);
    const o = { hi: { 5: env(T, ms, m0, 0.2, 0.3), 0: ex, 2: ex, 3: Math.max(env(T, x0 + 0.8, nb, 0.2, 0.3), env(T, im, mn, 0.2, 0.3)), 1: 0, }, ord, mk, dk, mean, mx: day > 0 ? mx : 0, mxs: day > 0 ? Math.round(mx) : '', dim: { 5: seg(T, so, so + 0.5) * 0.9, 0: oth, 1: oth, 2: oth, 4: oth } };
    if (T > md && T < l0) o.hi[1] = env(T, md, l0, 0.2, 0.3);
    let w = put(-20 + 40, 210, 1.04, bars(T, o)) + (an0 ? '' : put(1110, 40, 1, big(T, -9, hi)));
    const c = (a, b, s, col, z = 48) => cap(T, 450, 760, a, b, s, col, z);
    w += c(c1, six - 0.1, 'five values', C.cyan, 52) + c(six, ms - 0.1, 'but six patients', '#FFFFFF', 52) + c(ms, fg - 0.1, 'a value is missing', C.amber, 52) + c(fg, m0 - 0.1, 'nobody wrote it down', C.amber, 48) + c(m1, qu - 1.6, 'the average', C.amber, 52) + c(qu, x0 - 0.3, 'Did most wait like that?', C.amber, 50) + c(x1, lo - 0.1, 'smallest and largest', '#FFFFFF', 50) + c(lo, si - 0.1, 'the longest: 90 minutes', RED, 50) + c(pu, nb - 0.1, 'pulls the average up', RED, 50) + c(nb, g0 - 0.1, 'nobody else is near it', C.amber, 50) + c(so, md - 0.1, 'in order, then the middle', C.mint, 48) + c(te, l0 - 0.1, 'median: 10 minutes', C.mint, 54) + c(im, mj - 0.1, 'imagine: a whole day', RED, 54) + c(mj, mn - 0.1, 'the mean jumps', C.amber, 54) + c(mn, an - 0.3, 'the median stays', C.mint, 54);
    if (an0) { const m2 = A('c4-12', 1), sb = A('c4-12', 2), wy = W('c4-12', 2, 'why') - 0.3; w += put(1390, 170, Math.min(0.9, pop(T, an - 0.2, 0.9)), person({ coat: 1, shirt: '#3FC79A', skin: '#D39B70', glasses: 1 })) + shown(T, 1390, 390, m2, h0 - 0.2, `${pillBox(760, 130, C.mint)}${txt(0, 20, 'most: about 10 minutes', 54, C.mint, 800, 'Lexend')}`) + shown(T, 1390, 550, sb, h0 - 0.2, `${pillBox(760, 130, RED)}${txt(0, 20, 'somebody: 90 minutes', 54, '#FF9A9A', 800, 'Lexend')}`) + cap(T, 1390, 700, wy, h0 - 0.2, 'Find out why', C.amber, 54); }
    w += c(sd, qr - 0.1, 'std: how far they spread', C.amber, 48) + c(qr, end + 1, 'quarters of the values', C.lilac, 48);
    return w;
  });

  // ---------- c4-14: exam note ----------
  scene('Ex', 'c4-14', (T) => K.examNote(T, 'describe()', [['count', 'are values missing?', A('c4-14', 1)], ['mean, 50%', 'average, and median', A('c4-14', 2)], ['min, max', 'the extremes', A('c4-14', 3)]], A('c4-14', 0) - 0.2, { x: -160 }) + cap(T, 960, 890, A('c4-14', 4), A('c4-15', 0), 'Never trust the mean alone', C.amber, 50));

  // ---------- c4-15: your turn (no answer shown) ----------
  scene('Yt', 'c4-15', (T, end) => {
    const s0 = A('c4-15', 0), a = A('c4-15', 1), m = A('c4-15', 2), n = A('c4-15', 3), q = A('c4-15', 4), li = W('c4-15', 1, 'limit') - 0.3, row = (y, l, g) => `<g transform="translate(0 ${y})"><rect x="-290" y="-52" width="580" height="104" rx="26" fill="${E.mix('#2B2470', C.amber, 0.75 * g)}"/>${txt(-250, 20, l, 60, g > 0.5 ? '#14113F' : C.cyan, 800, MONO, 'start')}${txt(250, 20, '? ? . ?', 56, g > 0.5 ? '#14113F' : '#FFFFFF', 800, MONO, 'end')}</g>`;
    return K.yourTurn(T, s0 - 0.1) + put(560, 400, Math.min(1, pop(T, a, 1)), `<rect x="-330" y="-160" width="660" height="320" rx="36" fill="#0E0C2E" stroke="${C.mint}" stroke-width="5"/>${row(-70, 'mean', env(T, m, n, 0.2, 0.3))}${row(70, 'min', env(T, n, end + 1, 0.2, 0.3))}`)
      + shown(T, 1390, 400, li, end + 1, `${pillBox(700, 200, C.lilac)}${txt(0, -30, 'the limit', 48, C.lilac, 700, 'Lexend')}${txt(0, 50, 'from ? to ?', 68, '#FFFFFF', 800, 'Lexend')}`) + cap(T, 960, 710, q, end + 1, 'What do you conclude?', C.amber, 56);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['4-3/c4'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); for (let i = 0; i < 6; i++) add(A('c4-01', 2) + 0.5 + i * 0.28, 'pop', 0.22); add(A('c4-02', 1), 'pop', 0.35); add(A('c4-03', 0), 'key', 0.35); add(A('c4-03', 1) - 0.3, 'whoosh', 0.2, 0.7); add(A('c4-03', 2), 'whoosh', 0.3, 1.2); add(A('c4-04', 0), 'title', 0.3); add(A('c4-04', 1), 'key', 0.35);
    add(A('c4-05', 0) + 0.4, 'tap', 0.4); add(A('c4-05', 0) + 0.8, 'chime', 0.35); add(A('c4-06', 0), 'tick', 0.35); add(A('c4-06', 3), 'low', 0.3); add(A('c4-07', 0), 'tick', 0.35); add(A('c4-08', 0), 'tick', 0.35); add(A('c4-08', 2), 'low', 0.3); add(A('c4-09', 1), 'whoosh', 0.25, 0.8);
    add(A('c4-10', 1), 'tick', 0.35); add(A('c4-10', 2), 'whoosh', 0.25, 1); add(A('c4-10', 3), 'chime', 0.35); add(A('c4-11', 1) + 0.3, 'whoosh', 0.35, 1.6); add(A('c4-11', 3), 'chime', 0.35); add(A('c4-12', 1), 'pop', 0.3); add(A('c4-12', 2), 'low', 0.3); add(A('c4-13', 1), 'tick', 0.3); add(A('c4-13', 2), 'tick', 0.3); add(A('c4-14', 0), 'paper', 0.35, 0.5); add(A('c4-15', 0), 'chime', 0.4);
    return o;
  } };
})();
