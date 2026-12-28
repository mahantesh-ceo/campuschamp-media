// Chapter 3.6 film "Check the data before you count" (bite c4). Five people of a health camp are five cards with a weight.
// A scale shows the average: first nothing, then 205 kg. A gate with two questions sends every card to the right tray.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, newWordBlock, ease, cross, bigTick, arrow } = K;
  const V = ['58', '62', 'None', '640', '60'], VC = [C.cyan, C.mint, '#C9D3E6', '#FF8A5C', C.lilac], SH = ['#4FB6E8', '#3FC79A', '#F2A93B', '#E8734A', '#9A7CF0'], SK = ['#C98E64', '#8F5B3A', '#E0AC82', '#A8704A', '#D39B70'];
  const person = (i, sc = 1) => `<g transform="scale(${sc})"><ellipse cx="0" cy="128" rx="78" ry="12" fill="#05041A" opacity="0.35"/><path d="M-66,124 v-60 q0,-56 66,-56 q66,0 66,56 v60Z" fill="${SH[i]}"/><path d="M-20,8 q20,22 40,0 v-22 h-40Z" fill="${SK[i]}"/><circle cy="-52" r="50" fill="${SK[i]}"/><path d="M-52,-54 q-4,-56 52,-56 q56,0 52,56 q-16,-34 -52,-32 q-36,-2 -52,32Z" fill="${i === 2 ? '#8E8E9A' : '#2A1B16'}"/>${i === 1 || i === 4 ? `<path d="M-50,-60 q-20,70 -4,92 M50,-60 q20,70 4,92" stroke="#2A1B16" stroke-width="16" fill="none" stroke-linecap="round"/>` : ''}<circle cx="-17" cy="-48" r="5.5" fill="#2A1B16"/><circle cx="17" cy="-48" r="5.5" fill="#2A1B16"/><path d="M-15,-26 q15,14 30,0" stroke="#2A1B16" stroke-width="5" fill="none" stroke-linecap="round"/></g>`;
  const card = (s, i, k = 1, w = 168) => `<rect x="${-w / 2 + 5}" y="-50" width="${w}" height="112" rx="18" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="-56" width="${w}" height="112" rx="18" fill="#FFFDF6"/><rect x="${-w / 2}" y="-56" width="${w}" height="16" rx="8" fill="${SH[i]}"/>${s ? txt(0, 26, s, s.length > 3 ? 48 : 60, '#2B2470', 800, MONO, 'middle', k) : ''}`;
  const chip = (i, g = 0) => { const n = V[i] === 'None'; return `<rect x="-80" y="-42" width="160" height="96" rx="22" fill="#05041A" opacity="0.35"/><rect x="-80" y="-48" width="160" height="96" rx="22" fill="${VC[i]}" stroke="#FFFFFF" stroke-width="${f(6 * g)}"/>${txt(0, 18, V[i], n ? 48 : 58, '#14113F', 800, MONO)}`; };
  // a bathroom scale with a display
  const scale = (s, col, bad = 0) => `<ellipse cx="0" cy="178" rx="270" ry="18" fill="#05041A" opacity="0.4"/><rect x="-260" y="-150" width="520" height="320" rx="56" fill="#DCE4F7"/><rect x="-260" y="-150" width="520" height="292" rx="56" fill="#F6F9FF" stroke="#AEB9D6" stroke-width="5"/><rect x="-190" y="-112" width="380" height="126" rx="26" fill="#0E0C2E"/>${txt(0, -27, s, s.length > 6 ? 62 : 74, col, 800, MONO)}<ellipse cx="-90" cy="86" rx="46" ry="34" fill="#C5D0EA"/><ellipse cx="90" cy="86" rx="46" ry="34" fill="#C5D0EA"/>`;

  // ---------- c4-01, 02: the camp ----------
  scene('Ca', 'c4-01', (T, end) => {
    const st = A('c4-01', 1), wt = W('c4-01', 1, 'writes') - 0.3, ty = A('c4-02', 0), em = A('c4-02', 1), nn = W('c4-02', 2, 'None') - 0.3, X = (i) => 300 + i * 330, up = ease(seg(T, ty - 0.4, ty + 0.4));
    let w = '';
    for (let i = 0; i < 5; i++) {
      const x = X(i), t0 = wt + i * 0.32, on = i === 2 && T > em ? env(T, em, end + 1, 0.2, 0.3) : 0;
      w += put(x, 300 - 60 * up, Math.min(1, pop(T, 0.3 + i * 0.18, 1)), person(i, 1.05)) + `<g opacity="${seg(T, st, st + 0.4).toFixed(3)}"><rect x="${x - 90}" y="${436 - 60 * up}" width="180" height="26" rx="13" fill="#DCE4F7"/></g>`;
      w += put(x, 560 - 40 * up, (1 + 0.1 * on) * Math.min(1.05, pop(T, t0, 0.9)), card(i === 2 ? (T > nn ? 'None' : '') : V[i], i)) + (on > 0 && T < nn ? `<circle cx="${x}" cy="${560 - 40 * up}" r="100" fill="none" stroke="${C.amber}" stroke-width="8" opacity="${on.toFixed(3)}"/>` : '');
    }
    if (T > ty) { const k = seg(T, ty, ty + 1.6); w += put(960, 690, Math.min(1, pop(T, ty, 1)), `<rect x="-640" y="-62" width="1280" height="124" rx="28" fill="#0E0C2E" stroke="#5B4FC4" stroke-width="4"/><text x="-590" y="22" font-family="${MONO}" font-weight="700" font-size="64" fill="#FFFFFF" xml:space="preserve">${K.spans(cut('kg = [58, 62, ' + (T > nn ? 'None' : '    ') + ', 640, 60]', k))}</text>`); }
    return w;
  }, { first: true });

  // ---------- c4-03 .. 06: the average ----------
  scene('Av', 'c4-03', (T, end) => {
    const a = A('c4-03', 0), s1 = A('c4-03', 1), dv = W('c4-03', 1, 'divide') - 0.2, wh = A('c4-03', 2), er = A('c4-04', 0), cn = A('c4-04', 1), ho = A('c4-04', 2), t0 = A('c4-05', 0), an = A('c4-05', 1), lk = A('c4-05', 2), cb = A('c4-05', 3), no = A('c4-06', 0), rs = A('c4-06', 1), si = A('c4-06', 2), fg = A('c4-06', 3), ne = A('c4-06', 4), pk = A('c4-06', 5);
    const l3 = T < dv ? cut('print(sum(kg)', seg(T, s1, s1 + 1.2)) : 'print(sum(kg)' + cut(' / len(kg))', seg(T, dv, dv + 1.0)), l1 = T < t0 + 0.3 ? 'kg = [58, 62, None, 640, 60]' : 'kg = [58, 62, 640, 60]', run2 = W('c4-05', 0, 'run') - 0.1;
    const red = env(T, er, t0 + 0.2, 0.2, 0.3), ok = seg(T, an, an + 0.3);
    let w = desk(T, a - 0.8, { title: 'average.py', py: 0, lines: [l1, '', l3], bar: T > er - 0.4 ? 2 : null, barK: env(T, er - 0.4, t0, 0.15, 0.3) + env(T, run2, end + 1, 0.15, 0.3), press: press(T, er - 0.4) + press(T, run2), hi: [{ line: 0, a: 14, b: 18, col: RED, k: env(T, cn, t0 + 0.2, 0.2, 0.2) }, { line: 0, a: 14, b: 17, col: C.amber, k: env(T, rs, end + 1, 0.2, 0.3) }], rows: red > 0 ? [{ s: 'TypeError: unsupported operand', k: seg(T, er, er + 0.2), op: red, col: '#FFB3B3' }, { s: "type(s) for +: 'int' and 'NoneType'", k: seg(T, er + 0.1, er + 0.3), op: red, col: '#FFB3B3' }] : [{ s: '205.0', k: ok }, { s: '', k: 0 }], red }, 2, 290);
    const disp = T < er ? '? kg' : T < t0 + 0.2 ? 'ERROR' : T < an ? '? kg' : '205.0 kg', dc = T >= er && T < t0 + 0.2 ? RED : T >= an ? '#FF8A5C' : C.mint;
    w += put(1410, 290, Math.min(1, pop(T, a, 1)), scale(disp, dc)) + shown(T, 1410, 90, dv, end + 1, txt(0, 14, 'average', 46, '#FFFFFF', 700, 'Lexend'));
    const c = (x0, x1, s, col, z = 48) => cap(T, 1410, 590, x0, x1, s, col, z);
    w += c(wh, er - 0.5, 'Make a guess', C.amber, 56) + c(cn, ho - 0.1, 'number + nothing', RED, 50) + c(ho, t0 - 0.1, 'annoying, but honest', C.mint, 50) + c(cb, no - 0.1, 'Can this be true?', C.amber, 54);
    // the lost point
    if (T > rs) { const lost = seg(T, fg, fg + 0.6), x0 = 1410; w += shown(T, x0, 610, rs, end + 1, `<rect x="-330" y="-78" width="660" height="156" rx="30" fill="#14113F" stroke="#FF8A5C" stroke-width="6"/>${put(-222, 0, 1, person(3, 0.5))}${txt(-60, 34, '64', 96, '#FFFFFF', 800, MONO)}${lost < 1 ? `<circle cx="16" cy="${f(28 - 260 * lost * (1 - lost) + 90 * lost)}" r="10" fill="${C.amber}" opacity="${(1 - seg(T, fg + 0.4, fg + 0.6)).toFixed(3)}"/>` : ''}${txt(62 - 36 * lost, 34, '0', 96, '#FFFFFF', 800, MONO)}${txt(180, 26, 'kg', 56, C.lilac, 700, 'Lexend')}`); }
    return w + cap(T, 480, 700, ne, end + 1, 'no error message', RED, 52) + cap(T, 1410, 760, pk, end + 1, 'Python does not know people', C.amber, 46);
  });

  // ---------- c4-07 .. 11: the gate ----------
  const L = ['kg = [58, 62, None, 640, 60]', 'good = []', 'for w in kg:', '    if w is None:', '        print("missing")', '    elif 20 < w < 200:', '        good.append(w)', '    else:', '        print("check", w)', 'print(sum(good) / len(good))'];
  const GX = 1340, GY = 330, gx = (i) => 960 + i * 190, TG = [1080, 640], TB = [1610, 640];
  scene('Ga', 'c4-07', (T, end) => {
    const a = A('c4-07', 0), gt = A('c4-07', 1), q1 = A('c4-07', 2), w1 = A('c4-07', 3), q2 = A('c4-08', 0), gr = A('c4-08', 1), ls = A('c4-08', 2), sl = A('c4-08', 3), gd = A('c4-09', 0), el = A('c4-09', 1), rn = A('c4-10', 0), f2 = A('c4-10', 1), em = A('c4-10', 2), ms = A('c4-10', 3), hv = A('c4-10', 4), la = A('c4-10', 5), av = A('c4-11', 0), sx = A('c4-11', 1), tr = A('c4-11', 2);
    const lines = [L[0], cut(L[1], seg(T, w1 - 0.8, w1 - 0.3)), cut(L[2], seg(T, w1 - 0.3, w1 + 0.3)), cut(L[3], seg(T, w1 + 0.3, w1 + 1.4)), cut(L[4], seg(T, w1 + 1.5, w1 + 2.2)), cut(L[5], seg(T, gr, sl + 0.4)), cut(L[6], seg(T, gd + 0.4, gd + 1.4)), cut(L[7], seg(T, el, el + 0.4)), cut(L[8], seg(T, el + 0.4, el + 1.4)), cut(L[9], seg(T, el + 1.6, el + 2.4))];
    const go = [f2 - 0.3, f2 + 0.7, em, hv - 0.2, la], ok = [1, 1, 0, 0, 1], out = [6, 6, 4, 8, 6]; let cur = -1; go.forEach((t, i) => { if (T > t) cur = i; });
    let bar = null; if (cur >= 0) bar = T > av ? 9 : T > go[cur] + 0.7 ? out[cur] : T > go[cur] + 0.35 && cur !== 2 ? 5 : 3;
    let w = desk(T, a - 0.8, { px: 395, ps: 0.76, title: 'clean.py', lines, bar, barK: bar == null ? 0 : 1, press: press(T, rn - 0.1), hi: [{ line: 3, a: 7, b: 16, col: C.amber, k: env(T, w1 + 1.4, q2, 0.2, 0.3) }, { line: 5, a: 9, b: 21, col: C.cyan, k: env(T, sl + 0.4, gd, 0.2, 0.3) }], rows: [{ s: 'missing', k: seg(T, ms, ms + 0.3) }, { s: 'check 640', k: seg(T, hv + 1.6, hv + 1.9) }, { s: '60.0', k: seg(T, sx, sx + 0.3) }] }, 3, 330);
    // the gate: two posts and a beam with two questions
    const gk = Math.min(1, pop(T, gt, 1)); const qg1 = env(T, q1, q2, 0.2, 0.3) + (cur >= 0 ? env(T, go[cur], go[cur] + 0.4, 0.05, 0.1) : 0), qg2 = env(T, q2, gd, 0.2, 0.3) + (cur >= 0 && cur !== 2 ? env(T, go[cur] + 0.35, go[cur] + 0.8, 0.05, 0.1) : 0);
    const qp = (x, s, col, g, sz) => `<rect x="${x - 205}" y="-46" width="410" height="92" rx="24" fill="${E.mix('#1C1852', col, 0.85 * E.clamp(g))}" stroke="${col}" stroke-width="6"/>${txt(x, 16, s, sz, E.mix('#FFFFFF', '#14113F', E.clamp(g)), 800, 'Lexend')}`;
    if (gk > 0) w += put(GX, GY, gk, `<path d="M-460,-20 v150 M460,-20 v150" stroke="#8B87F5" stroke-width="22" stroke-linecap="round"/><rect x="-480" y="-70" width="960" height="140" rx="36" fill="#0E0C2E" stroke="#8B87F5" stroke-width="7"/>${T > q1 - 0.1 ? qp(-226, '1. Is it there?', C.amber, qg1, 46) : ''}${T > q2 - 0.1 ? qp(226, '2. Can it be true?', C.cyan, qg2, 42) : ''}`);
    // the range as a ruler
    if (T > gr && T < gd) { const o = 1 - seg(T, gd - 0.3, gd), X = (v) => 940 + v * 1.18; w += `<g opacity="${(o * seg(T, gr, gr + 0.3)).toFixed(3)}"><path d="M930,560 H1770" stroke="${C.lilac}" stroke-width="8" stroke-linecap="round"/><path d="M${X(20)},560 H${f(X(20) + (X(200) - X(20)) * seg(T, ls, ls + 0.6))}" stroke="${C.mint}" stroke-width="22" stroke-linecap="round"/>${put(X(20), 560, Math.min(1.1, pop(T, gr + 0.6, 0.9)), `<path d="M0,-30 V30" stroke="${C.cyan}" stroke-width="8"/>${txt(0, 84, '20', 52, C.cyan, 800, MONO)}`)}${put(X(200), 560, Math.min(1.1, pop(T, ls, 0.9)), `<path d="M0,-30 V30" stroke="${C.cyan}" stroke-width="8"/>${txt(0, 84, '200', 52, C.cyan, 800, MONO)}`)}${put(X(640), 560, Math.min(1, pop(T, ls + 0.8, 0.9)), `<circle r="16" fill="#FF8A5C"/>${txt(0, -36, '640', 48, '#FF8A5C', 800, MONO)}`)}</g>` + cap(T, GX, 730, sl, gd - 0.1, 'one line, like in maths', C.cyan, 48); }
    // the trays
    const tray = (x, y, t0, s, col) => shown(T, x, y, t0, end + 1, `<path d="M-250,-60 V60 q0,20 20,20 H230 q20,0 20,-20 V-60" fill="#14113F" fill-opacity="0.7" stroke="${col}" stroke-width="7" stroke-linecap="round"/>${txt(0, 128, s, 44, col, 800, 'Lexend')}`);
    w += tray(TG[0], TG[1], gd, 'good', C.mint) + tray(TB[0], TB[1], el, 'ask again', '#FF8A5C');
    // the five values, one after the other through the gate
    let ng = 0, nb = 0;
    for (let i = 0; i < 5; i++) {
      const slot = ok[i] ? ng++ : nb++, t0 = go[i], k1 = ease(seg(T, t0, t0 + 0.35)), k2 = ease(seg(T, t0 + (i === 2 ? 0.35 : 0.75), t0 + (i === 2 ? 0.95 : 1.4))), X1 = ok[i] ? TG[0] - 160 + slot * 160 : TB[0] - 100 + slot * 200;
      const gx1 = GX + (i === 2 ? -226 : 226); let x = gx(i) + (gx1 - gx(i)) * k1, y = 140 + (GY - 90 - 140) * k1; x += (X1 - x) * k2; y += (TG[1] - y) * k2;
      const kk = Math.min(1, pop(T, a - 0.4 + i * 0.08, 0.9)); w += put(x, y, kk * (1 - 0.1 * k2 * (ok[i] ? 1 : 0)), chip(i, cur === i && k2 < 1 ? 1 : 0));
    }
    w += cap(T, GX, 480, tr, end + 1, 'That can be true', C.mint, 52);
    return w;
  });

  // ---------- c4-12, 13: what then, and the name of this work ----------
  scene('Cl', 'c4-12', (T, end) => {
    const a = A('c4-12', 0), mk = A('c4-12', 1), pc = A('c4-12', 2), ag = W('c4-12', 2, 'ask') - 0.2, nw = A('c4-13', 0), ne = A('c4-13', 1), re = A('c4-13', 2), o = 1 - seg(T, nw - 0.5, nw - 0.1);
    const opt = (x, t0, art, s, good, col) => shown(T, x, 340, t0, nw - 0.1, `${pillBox(520, 420, col)}${art}${txt(0, 158, s, 44, '#FFFFFF', 700, 'Lexend')}${put(218, -178, Math.min(1.1, pop(T, t0 + 0.5, 0.9)), good ? bigTick(1) : cross(1))}`);
    let w = '';
    if (o > 0) w += opt(360, mk, `<g transform="translate(0 -30)">${txt(0, 40, '65 ?', 130, '#FF8A5C', 800, MONO)}</g>`, 'make up a number', 0, RED) + opt(960, pc, put(0, -30, 1.5, card('64.0', 3)), 'look at the card', 1, C.mint) + opt(1560, ag, put(0, -50, 1.05, person(3)), 'ask the person', 1, C.mint);
    if (T > nw - 0.2) { w += newWordBlock(T, 'DATA CLEANING', ['find the missing and the impossible values', 'before you calculate'], nw, end + 1, 960).replace(/^/, '<g transform="translate(0 -120)">') + '</g>'; }
    const b = (y, s, wd, col, t0) => { const k = ease(seg(T, t0, t0 + 0.8)); return k > 0 ? `${txt(640, y + 18, s, 46, '#FFFFFF', 700, 'Lexend', 'end')}<rect x="670" y="${y - 32}" width="${f(wd * k)}" height="64" rx="20" fill="${col}"/>` : ''; };
    return w + b(570, 'cleaning', 760, C.amber, re) + b(660, 'counting', 260, C.cyan, re + 0.5);
  });

  // ---------- c4-14: exam note ----------
  scene('Ex', 'c4-14', (T) => K.examNote(T, 'missing and impossible values', [['w is None', 'is it missing?', A('c4-14', 1)], ['20 < w < 200', 'can it be true?', A('c4-14', 2)], ['Data cleaning', 'before you calculate', A('c4-14', 3)]], A('c4-14', 0) - 0.2, { x: -120 }));

  // ---------- c4-15: your turn (no answer shown) ----------
  scene('Yt', 'c4-15', (T, end) => {
    const s0 = A('c4-15', 0), a = A('c4-15', 1), g = A('c4-15', 2), q = A('c4-15', 3); let w = K.yourTurn(T, s0 - 0.1);
    for (let i = 0; i < 4; i++) w += put(400 + i * 180 + 14 * Math.sin((T - g) * 2) * seg(T, g, g + 0.5), 420, Math.min(1, pop(T, a + i * 0.12, 0.9)), card('?', i, 1, 150));
    w += put(1440, 420, Math.min(1, pop(T, g - 0.2, 1)), `<path d="M-250,-20 v190 M250,-20 v190" stroke="#8B87F5" stroke-width="22" stroke-linecap="round"/><rect x="-270" y="-80" width="540" height="140" rx="36" fill="#0E0C2E" stroke="#8B87F5" stroke-width="7"/>${txt(-110, 26, '?', 90, C.amber, 800)}${txt(110, 26, '?', 90, C.cyan, 800)}`) + arrow(1030, 420, 1140, 420, C.amber, seg(T, g, g + 0.5));
    return w + cap(T, 960, 710, q, end + 1, 'How many of them pass?', C.amber, 56);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['3-6/c4'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); for (let i = 0; i < 5; i++) add(W('c4-01', 1, 'writes') - 0.3 + i * 0.32, 'pop', 0.25); add(A('c4-02', 0), 'key', 0.35); add(A('c4-02', 0) + 0.8, 'key', 0.3); add(W('c4-02', 2, 'None') - 0.3, 'pop', 0.35);
    add(A('c4-03', 1), 'key', 0.35); add(A('c4-04', 0) - 0.4, 'tap', 0.4); add(A('c4-04', 0), 'low', 0.35); add(A('c4-05', 0) + 0.3, 'key', 0.3); add(A('c4-05', 1), 'chime', 0.3); add(A('c4-05', 3), 'low', 0.25); add(A('c4-06', 1), 'pop', 0.3); add(A('c4-06', 3) + 0.3, 'tick', 0.4);
    add(A('c4-07', 1), 'title', 0.3); add(A('c4-07', 3), 'key', 0.35); add(A('c4-08', 1), 'key', 0.35); add(A('c4-08', 2), 'pop', 0.3); add(A('c4-09', 0), 'key', 0.35); add(A('c4-09', 1), 'key', 0.35); add(A('c4-10', 0) - 0.1, 'tap', 0.4);
    for (const t of [A('c4-10', 1) + 1.1, A('c4-10', 1) + 2.1, A('c4-10', 5) + 1.4]) add(t, 'chime', 0.25); add(A('c4-10', 3), 'low', 0.3); add(A('c4-10', 4) + 1.2, 'low', 0.3); add(A('c4-11', 1), 'chime', 0.4);
    add(A('c4-12', 1), 'low', 0.25); add(A('c4-12', 2), 'pop', 0.3); add(W('c4-12', 2, 'ask') - 0.2, 'pop', 0.3); add(A('c4-13', 0), 'title', 0.35); add(A('c4-13', 2), 'whoosh', 0.2, 0.7); add(A('c4-14', 0), 'paper', 0.35, 0.5); add(A('c4-15', 0), 'chime', 0.4);
    return o;
  } };
})();
