// Chapter 3.7 film "The checker" (bite c2). Three batches of hand gel. The rule lives in a panel with two lamps, check(b);
// every batch drops into it and comes back with a list of problems. When the rule changes, a single number changes.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, ease, cross, bigTick, arrow } = K;
  const B = [{ id: 'G1', ml: 100, ph: 6, bad: [] }, { id: 'G2', ml: 94, ph: 6, bad: ['ml'] }, { id: 'G3', ml: 92, ph: 9, bad: ['ml', 'ph'] }], GEL = ['#7FE3F0', '#8EE6B8', '#F5B6E0'];
  // a pump bottle, 150 x 250, filled in proportion to its ml
  const bottle = (i, g = 0) => { const h = 150 * (1 - (100 - B[i].ml) * 0.045); return `<ellipse cx="0" cy="104" rx="80" ry="12" fill="#05041A" opacity="0.35"/><path d="M-16,-96 h32 v26 h-32Z" fill="#E8EDFA"/><path d="M-46,-128 h70 q18,0 18,16 v18 h-60 v-14 h-28Z" fill="#FFFFFF"/><path d="M-60,-30 q0,-40 40,-40 h40 q40,0 40,40 v110 q0,20 -20,20 h-80 q-20,0 -20,-20Z" fill="#FFFFFF" fill-opacity="0.3" stroke="${E.mix('#FFFFFF', C.amber, g)}" stroke-width="${f(5 + 4 * g)}"/><path d="M-54,${f(94 - h)} h108 v${f(h - 16)} q0,16 -16,16 h-76 q-16,0 -16,-16Z" fill="${GEL[i]}" opacity="0.9"/><rect x="-42" y="-4" width="84" height="56" rx="12" fill="#14113F"/>${txt(0, 38, B[i].id, 42, '#FFFFFF', 800, MONO)}`; };
  const vals = (i, m = 0, p = 0) => `${txt(0, -8, `${B[i].ml} ml`, 46, E.mix('#FFFFFF', '#FF9A9A', m), 800, 'Lexend', 'start')}${txt(0, 50, `pH ${B[i].ph}`, 46, E.mix('#FFFFFF', '#FF9A9A', p), 800, 'Lexend', 'start')}`;
  const verdict = (i) => B[i].bad.length ? `<rect x="-84" y="-32" width="168" height="64" rx="32" fill="${RED}"/>${txt(0, 15, 'FAIL', 42, '#FFFFFF', 800, 'Lexend')}` : `<rect x="-84" y="-32" width="168" height="64" rx="32" fill="${C.mint}"/>${txt(0, 15, 'PASS', 42, '#0B4A3A', 800, 'Lexend')}`;
  // the check: two lamps. l1, l2: 0 off, 1 green, 2 red
  const lamp = (x, l) => `<circle cx="${x}" cy="0" r="25" fill="${l === 1 ? C.mint : l === 2 ? RED : '#3A3486'}" stroke="#FFFFFF" stroke-width="5"/>`;
  function checker(o = {}) {
    const row = (y, s, k, l, g) => k > 0 ? `<g opacity="${Math.min(1, k).toFixed(3)}" transform="translate(0 ${y})"><rect x="-300" y="-46" width="600" height="92" rx="24" fill="${E.mix('#2B2470', C.amber, 0.35 * (g || 0))}"/>${txt(-262, 18, s, 52, '#FFFFFF', 700, MONO, 'start')}${lamp(244, l)}</g>` : '';
    return `<rect x="-332" y="-146" width="664" height="300" rx="40" fill="#0E0C2E" stroke="#8B87F5" stroke-width="7"/><rect x="-140" y="-178" width="280" height="68" rx="22" fill="#8B87F5"/>${txt(0, -128, 'check(b)', 46, '#14113F', 800, MONO)}${row(-44, `ml < ${o.min || 97} ?`, o.k1 ?? 1, o.l1 || 0, o.g1)}${row(66, 'ph > 7 ?', o.k2 ?? 1, o.l2 || 0, o.g2)}`;
  }
  // the list called bad
  const list = (words, ks = [1, 1], lit = 0) => { const x0 = words.length === 2 ? [-52, 108] : [0]; return `<rect x="-290" y="-62" width="580" height="124" rx="28" fill="#14113F" stroke="${E.mix('#FF8A5C', '#FFFFFF', lit)}" stroke-width="6"/>${txt(-254, 18, 'bad', 48, '#FF8A5C', 800, MONO, 'start')}${txt(-142, 26, '[', 72, '#FFFFFF', 700, MONO)}${txt(250, 26, ']', 72, '#FFFFFF', 700, MONO)}${words.map((s, i) => put((words.length === 2 ? x0[i] : 40) + 16, 0, Math.min(1.1, ks[i]), `<rect x="-74" y="-40" width="148" height="80" rx="20" fill="${C.amber}"/>${txt(0, 17, `'${s}'`, 48, '#14113F', 800, MONO)}`)).join('')}`; };
  const ICON = [(c) => `<path d="M-46,-60 h62 l34,34 v92 h-96Z" fill="#FFFDF6"/><path d="M16,-60 v34 h34Z" fill="#C9D3E6"/>${[-10, 14, 38].map((y) => `<path d="M-30,${y} h62" stroke="${c}" stroke-width="8" stroke-linecap="round"/>`).join('')}`, (c) => `<circle cx="-8" cy="-10" r="42" fill="none" stroke="#FFFFFF" stroke-width="12"/><path d="M24,22 L58,58" stroke="#FFFFFF" stroke-width="16" stroke-linecap="round"/><path d="M-26,-10 l14,16 l26,-32" stroke="${c}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`, (c) => [[-40, 40], [0, 76], [40, 110]].map(([x, h], i) => `<rect x="${x - 15}" y="${58 - h}" width="30" height="${h}" rx="7" fill="${[C.cyan, C.pink, c][i]}"/>`).join(''), (c) => `<rect x="-48" y="-60" width="96" height="124" rx="12" fill="#FFFDF6"/><rect x="-22" y="-72" width="44" height="24" rx="8" fill="${c}"/>${[-22, 8, 38].map((y) => `<path d="M-32,${y} l8,9 l14,-18" stroke="#1E9E6A" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M4,${y} h30" stroke="#8B87C9" stroke-width="7" stroke-linecap="round"/>`).join('')}`];
  const STN = ['load', 'check', 'count', 'report'], SC = [C.cyan, C.amber, C.pink, C.mint];
  const station = (i, g = 0, d = 0) => `<g opacity="${(1 - 0.6 * d).toFixed(3)}"><rect x="-150" y="-130" width="300" height="260" rx="40" fill="${E.mix('#14113F', SC[i], 0.22 * g)}" stroke="${SC[i]}" stroke-width="${f(6 + 4 * g)}"/><g transform="translate(0 -26)">${ICON[i](SC[i])}</g>${txt(0, 102, STN[i], 46, '#FFFFFF', 800, 'Lexend')}</g>`;
  const line = (T, y, t, g, d) => [0, 1, 2, 3].map((i) => { const x = 330 + i * 420; return (i < 3 ? arrow(x + 168, y, x + 252, y, '#C9C5FF', seg(T, t(i + 1) - 0.3, t(i + 1))) : '') + put(x, y, Math.min(1.05, pop(T, t(i), 0.9)), station(i, g ? E.clamp(g(i)) : 0, d ? E.clamp(d(i)) : 0)); }).join('');

  // ---------- c2-01 .. 03: the job and the rule ----------
  scene('Jo', 'c2-01', (T, end) => {
    const m = A('c2-01', 1), wh = A('c2-01', 2), s0 = A('c2-02', 0), t = [1, 2, 3, 4].map((i) => A('c2-02', i)), kn = A('c2-02', 5), h = A('c2-03', 0), r1 = A('c2-03', 2), r2 = A('c2-03', 3), go = 1 - seg(T, s0 - 0.5, s0 - 0.1), up = ease(seg(T, h - 0.4, h + 0.4)), pH = W('c2-01', 1, 'pH') - 0.2, vo = W('c2-01', 1, 'volume') - 0.2;
    let w = '';
    if (go > 0) w += `<g opacity="${go.toFixed(3)}">${B.map((b, i) => put(400 + i * 520, 380, 1.3 * Math.min(1, pop(T, 0.3 + i * 0.25, 1)), bottle(i)) + `<g transform="translate(${520 + i * 520} 370)"><g opacity="${seg(T, vo + i * 0.15, vo + 0.3 + i * 0.15).toFixed(3)}">${txt(0, -8, `${b.ml} ml`, 50, '#FFFFFF', 800, 'Lexend', 'start')}</g><g opacity="${seg(T, pH + i * 0.15, pH + 0.3 + i * 0.15).toFixed(3)}">${txt(0, 54, `pH ${b.ph}`, 50, C.cyan, 800, 'Lexend', 'start')}</g></g>`).join('')}</g>`;
    if (T > s0 - 0.1) w += line(T, 380 - 180 * up, (i) => t[i], (i) => (i === 1 ? seg(T, h, h + 0.3) : 0) + env(T, kn, h - 0.1, 0.2, 0.3) * 0.6, (i) => (i === 1 ? 0 : seg(T, h, h + 0.3)));
    const rule = (x, t0, a, b, col) => shown(T, x, 540, t0, end + 1, `${pillBox(720, 200, col)}${txt(0, -14, a, 62, col, 800, 'Lexend')}${txt(0, 58, b, 44, '#FFFFFF', 600, 'Lexend')}`);
    return w + cap(T, 960, 680, wh, s0 - 0.5, 'Which can go out to the shops?', C.amber, 54) + cap(T, 960, 640, kn, h - 0.4, 'You know every piece', C.mint, 54) + rule(560, r1, 'at least 97 ml', 'enough gel', C.cyan) + rule(1360, r2, 'pH not above 7', 'kind to the skin', C.pink);
  }, { first: true });

  // ---------- c2-04 .. 07: build the function ----------
  const F = ['def check(b):', '    bad = []', '    if b["ml"] < 97:', '        bad.append("ml")', '    if b["ph"] > 7:', '        bad.append("ph")', '    return bad'];
  const CX = 1400, BX = 1010;
  scene('Fu', 'c2-04', (T, end) => {
    const a = A('c2-04', 0), gb = A('c2-04', 1), em = A('c2-04', 2), f1 = A('c2-05', 0), t1 = A('c2-05', 1), wd = W('c2-05', 1, 'word') - 0.3, s0 = A('c2-06', 0), lk = A('c2-06', 1), bo = A('c2-06', 2), en = A('c2-07', 0), e2 = A('c2-07', 1), fi = A('c2-07', 2);
    const lines = [cut(F[0], seg(T, a + 0.8, a + 2.2)), cut(F[1], seg(T, em, em + 0.9)), cut(F[2], seg(T, f1 + 0.4, f1 + 2)), cut(F[3], seg(T, wd, wd + 1.2)), cut(F[4], seg(T, s0, s0 + 1.4)), cut(F[5], seg(T, s0 + 1.4, s0 + 2.6)), cut(F[6], seg(T, en, en + 0.8))];
    const l1 = T > t1 + 0.8 && T < en ? 2 : 0, l2 = T > bo + 0.6 && T < en ? 2 : 0;
    let w = put(400, 330, 0.78 * Math.min(1, pop(T, a - 0.8, 1)), K.codePanel(T, { title: 'gel.py', lines, bar: null, hi: [{ line: 0, a: 10, b: 11, col: C.amber, k: env(T, gb, em, 0.2, 0.3) }, { line: 1, a: 10, b: 12, col: C.pink, k: env(T, em + 0.9, f1, 0.2, 0.3) }, { line: 4, a: 4, b: 6, col: C.mint, k: env(T, lk, en, 0.2, 0.3) }, { line: 2, a: 4, b: 6, col: C.mint, k: env(T, lk, en, 0.2, 0.3) }] }));
    w += put(CX, 260, Math.min(1, pop(T, a + 0.4, 1)), checker({ k1: seg(T, f1, f1 + 0.4), k2: seg(T, s0, s0 + 0.4), l1, l2, g1: env(T, f1, s0, 0.2, 0.3), g2: env(T, s0, en, 0.2, 0.3) }));
    const words = T > en - 0.1 ? [] : T > bo + 0.6 ? ['ml', 'ph'] : T > wd ? ['ml'] : [];
    w += put(CX, 560, Math.min(1, pop(T, em, 0.9)), list(words, T > bo + 0.6 ? [1, pop(T, bo + 0.7, 0.8)] : [pop(T, wd, 0.8)], env(T, e2, end + 1, 0.2, 0.3)));
    const c = (x0, x1, s, col, z = 48) => cap(T, CX, 700, x0, x1, s, col, z);
    return w + c(em, f1 - 0.1, 'empty: no problems yet', C.pink, 46) + c(t1, wd - 0.1, 'not enough gel?', C.cyan) + c(lk, bo - 0.1, 'if, and not elif', C.mint, 52) + c(bo, en - 0.1, 'a batch can fail both', C.amber) + c(e2, end + 1, '[ ] = this batch is fine', C.mint);
  });

  // ---------- c2-08 .. 13: the loop ----------
  const L = ['for b in batches:', '    bad = check(b)', '    if bad:', '        print(b["id"], bad)', '    else:', '        print(b["id"], "PASS")'];
  scene('Lo', 'c2-08', (T, end) => {
    const a = A('c2-08', 0), ca = W('c2-08', 0, 'calls') - 0.3, th = A('c2-08', 1), sh = A('c2-08', 2), i0 = A('c2-09', 0), i1 = A('c2-09', 1), i2 = A('c2-09', 2), i3 = A('c2-09', 3), rn = A('c2-10', 0), g1 = A('c2-10', 1), g1e = A('c2-10', 2), o1 = A('c2-10', 3), g2 = A('c2-11', 0), g2l = A('c2-11', 1), o2 = W('c2-11', 1, 'see') - 0.3, g3 = A('c2-12', 0), g3v = A('c2-12', 1), an = A('c2-13', 0), bo = A('c2-13', 1), el = A('c2-13', 2);
    const lines = [cut(L[0], seg(T, a, a + 1)), cut(L[1], seg(T, ca, ca + 1)), cut(L[2], seg(T, i1, i1 + 0.7)), cut(L[3], seg(T, i1 + 0.8, i1 + 2)), cut(L[4], seg(T, i2, i2 + 0.5)), cut(L[5], seg(T, i2 + 0.5, i2 + 2))];
    let cur = -1; if (T > g1 - 0.2) cur = 0; if (T > g2 - 0.2) cur = 1; if (T > g3 - 0.2) cur = 2;
    const st = [g1, g2, g3][Math.max(0, cur)], res = [g1e, g2l, an][Math.max(0, cur)], pr = [o1, o2, bo + 0.6][Math.max(0, cur)];
    const bar = cur < 0 ? null : T < st + 0.2 ? 0 : T < res + 0.4 ? 1 : T < pr - 0.1 ? 2 : B[cur].bad.length ? 3 : 5;
    let w = desk(T, a - 0.8, { px: 400, ps: 0.78, title: 'gel.py', lines, bar, barK: bar == null ? 0 : 1, press: press(T, rn), hi: [{ line: 1, a: 10, b: 18, col: C.lilac, k: env(T, ca + 1, i0, 0.2, 0.3) }, { line: 2, a: 7, b: 10, col: C.pink, k: env(T, i1 + 0.7, rn, 0.2, 0.3) }], rows: [{ s: 'G1 PASS', k: seg(T, o1, o1 + 0.3) }, { s: "G2 ['ml']", k: seg(T, o2, o2 + 0.3) }, { s: "G3 ['ml', 'ph']", k: seg(T, bo + 0.6, bo + 0.9) }] }, 3, 318);
    // three bottles wait on the left of the checker; the one that is tested stands out
    for (let i = 0; i < 3; i++) { const y = 130 + i * 215, on = cur === i ? 1 : 0, dn = T > [o1, o2, bo + 0.6][i]; w += `<g opacity="${cur >= 0 && !on && !dn ? 0.55 : 1}">${put(855, y, 0.72 * Math.min(1, pop(T, a - 0.2 + i * 0.12, 1)) * (1 + 0.08 * on), bottle(i, on))}${T > a + 0.3 ? `<g transform="translate(925 ${y}) scale(0.72)">${vals(i)}</g>` : ''}</g>` + (dn ? put(985, y + 74, 0.62 * Math.min(1.1, pop(T, [o1, o2, bo + 0.6][i], 0.8)), verdict(i)) : ''); }
    const X = 1465, L1 = cur < 0 || T < st + 0.5 || (cur === 2 && T < an) ? 0 : B[cur].ml < 97 ? 2 : 1, L2 = cur < 0 || T < st + 1.1 || (cur === 2 && T < an + 0.3) ? 0 : B[cur].ph > 7 ? 2 : 1;
    w += put(X, 260, Math.min(1, pop(T, a, 1)), checker({ l1: L1, l2: L2, g1: cur >= 0 && T > st + 0.3 && T < st + 0.9 ? 1 : 0, g2: cur >= 0 && T > st + 0.9 && T < st + 1.5 ? 1 : 0 }));
    if (cur >= 0) { const k = ease(seg(T, st - 0.1, st + 0.3)); w += arrow(1050, 130 + cur * 215, 1118, 200 + cur * 60, C.amber, k); }
    const wd = cur < 0 ? [] : cur === 0 ? [] : cur === 1 ? (T > g2l - 0.2 ? ['ml'] : []) : T > an ? ['ml', 'ph'] : [];
    w += put(X, 560, Math.min(1, pop(T, a + 0.2, 0.9)), list(wd, cur === 2 ? [pop(T, an, 0.8), pop(T, an + 0.3, 0.8)] : [pop(T, g2l - 0.2, 0.8)], env(T, g1e, g2 - 0.2, 0.2, 0.3)));
    if (cur === 2 && T > g3v && T < an) w += put(X + 60, 560, Math.min(1.1, pop(T, g3v, 0.9)), txt(0, 32, '?', 90, C.amber, 800));
    const c = (x0, x1, s, col, z = 48) => cap(T, X, 700, x0, x1, s, col, z);
    w += c(th, sh - 0.1, 'the thinking is in check', C.lilac, 46) + c(sh, i0 - 0.1, 'the loop stays short', C.mint);
    w += shown(T, X, 715, i2, rn - 0.1, `<rect x="-300" y="-44" width="600" height="88" rx="24" fill="#14113F" stroke="${RED}" stroke-width="5"/>${txt(-20, 18, '[ ]', 52, '#FFFFFF', 700, MONO, 'end')}${txt(30, 18, 'is like False', 44, '#FFB3B3', 700, 'Lexend', 'start')}`) + shown(T, X, 818, i3, rn - 0.1, `<rect x="-300" y="-44" width="600" height="88" rx="24" fill="#14113F" stroke="${C.mint}" stroke-width="5"/>${txt(-20, 18, "['ml']", 52, '#FFFFFF', 700, MONO, 'end')}${txt(30, 18, 'is like True', 44, C.mint, 700, 'Lexend', 'start')}`);
    return w + c(g1e, o1 - 0.1, 'the list stays empty', C.mint) + c(g2l, g3 - 0.3, 'and we see the problem', C.amber) + c(g3v, an - 0.5, 'Make a guess', C.amber, 56) + c(bo, el - 0.1, 'it fails both tests', RED, 50) + c(el, end + 1, 'elif would hide the second', C.pink, 44);
  });

  // ---------- c2-14: the rule changes ----------
  scene('Ru', 'c2-14', (T, end) => {
    const r = A('c2-14', 0), n = A('c2-14', 1), no = A('c2-14', 2), ch = A('c2-14', 3), ev = A('c2-14', 4), ck = W('c2-14', 3, 'number') - 0.3;
    let w = line(T, 200, (i) => r - 0.6 + i * 0.1, (i) => (i === 1 ? seg(T, ch, ch + 0.3) : 0), (i) => (i === 1 ? 0 : env(T, ch, ev, 0.3, 0.3)));
    w += put(750, 540, Math.min(1, pop(T, r + 0.4, 1)), checker({ min: T > ck ? 98 : 97, g1: env(T, ch, end + 1, 0.2, 0.3) })) + arrow(750, 335, 750, 356, C.amber, seg(T, ch, ch + 0.4));
    if (T > n && T < ch) w += shown(T, 1430, 520, n, no - 0.1, `${pillBox(560, 160, C.cyan)}${txt(0, 24, '97  →  98 ml', 64, C.cyan, 800, 'Lexend')}`);
    return w + cap(T, 1440, 520, no, ch - 0.1, 'search everywhere?', RED, 52) + cap(T, 1490, 470, ck, end + 1, 'one number, one place', C.mint, 52) + cap(T, 1490, 600, ev, end + 1, 'the rest stays the same', C.lilac, 48);
  });

  // ---------- c2-15: exam note ----------
  scene('Ex', 'c2-15', (T) => K.examNote(T, 'a check in a project', [['The rule', 'in a function', A('c2-15', 1)], ['return bad', 'a list of problems', A('c2-15', 2)], ['Empty list', 'the batch passed', A('c2-15', 3)]], A('c2-15', 0) - 0.2, { x: -160 }));

  // ---------- c2-16: your turn (no answer shown) ----------
  scene('Yt', 'c2-16', (T, end) => {
    const s0 = A('c2-16', 0), a = A('c2-16', 1), d = A('c2-16', 2), q = A('c2-16', 3), Q = (y, k) => k > 0 ? `<g opacity="${k.toFixed(3)}" transform="translate(0 ${y})"><rect x="-300" y="-46" width="600" height="92" rx="24" fill="#2B2470"/>${txt(-262, 18, '? ? ?', 52, '#FFFFFF', 700, MONO, 'start')}${lamp(244, 0)}</g>` : '';
    return K.yourTurn(T, s0 - 0.1) + put(620, 420, Math.min(1, pop(T, a, 1)), `<rect x="-332" y="-146" width="664" height="300" rx="40" fill="#0E0C2E" stroke="#8B87F5" stroke-width="7"/><rect x="-140" y="-178" width="280" height="68" rx="22" fill="#8B87F5"/>${txt(0, -128, 'check(b)', 46, '#14113F', 800, MONO)}${Q(-44, seg(T, d, d + 0.3))}${Q(66, seg(T, d + 0.4, d + 0.7))}`)
      + arrow(980, 420, 1100, 420, C.amber, seg(T, d + 1, d + 1.5)) + shown(T, 1420, 420, d + 1.2, end + 1, list([]) + txt(60, 26, '?', 78, C.amber, 800)) + cap(T, 960, 710, q, end + 1, 'What does the function return?', C.amber, 54);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['3-7/c2'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); for (let i = 1; i < 5; i++) add(A('c2-02', i), 'pop', 0.3); add(A('c2-02', 5), 'chime', 0.3); add(A('c2-03', 2), 'pop', 0.3); add(A('c2-03', 3), 'pop', 0.3);
    add(A('c2-04', 0) + 0.8, 'key', 0.35); add(A('c2-04', 2), 'key', 0.3); add(A('c2-05', 0) + 0.4, 'key', 0.35); add(W('c2-05', 1, 'word') - 0.3, 'pop', 0.35); add(A('c2-06', 0), 'key', 0.35); add(A('c2-06', 2) + 0.7, 'pop', 0.35); add(A('c2-07', 0), 'key', 0.35); add(A('c2-07', 1), 'chime', 0.3);
    add(A('c2-08', 0), 'key', 0.35); add(A('c2-09', 1), 'key', 0.35); add(A('c2-09', 2), 'pop', 0.25); add(A('c2-09', 3), 'pop', 0.25); add(A('c2-10', 0), 'tap', 0.4); add(A('c2-10', 3), 'chime', 0.35); add(A('c2-11', 1) - 0.2, 'low', 0.3); add(A('c2-13', 0), 'low', 0.3); add(A('c2-13', 0) + 0.3, 'low', 0.3);
    add(W('c2-14', 3, 'number') - 0.3, 'tick', 0.4); add(A('c2-14', 4), 'chime', 0.35); add(A('c2-15', 0), 'paper', 0.35, 0.5); add(A('c2-16', 0), 'chime', 0.4);
    return o;
  } };
})();
