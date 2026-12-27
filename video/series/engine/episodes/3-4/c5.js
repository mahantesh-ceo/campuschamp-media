// Chapter 3.4 film "NumPy: keep only what you need" (bite c5). Five fridge readings stand at the top. As a list they are
// separate boxes; as an array they are one block. The answers True and False become a card with windows that slides over the block.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, codePanel, outPanelE, newWordBlock, ease, cross, arrow } = K;
  const V = [5, 9, 4, 11, 6], DAY = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], HOT = V.map((v) => v > 8), WARM = '#FF8A5C', COOL = C.cyan;
  const P = 190, RY = 170, CY = 370, CODEX = 480, CODEY = 716, RX = 1410;
  const cell = (s, col, g, w, rx) => `<rect x="${f(-w / 2)}" y="-66" width="${f(w)}" height="132" rx="${rx}" fill="${E.mix('#1C1852', col, 0.2 + 0.7 * g)}" stroke="${col}" stroke-width="${f(5 + 3 * g)}"/>${txt(0, 24, s, 72, E.mix('#FFFFFF', '#14113F', g > 0.5 ? 1 : 0), 800, MONO)}`;
  // the five readings. o: x, y, sc, join (0 list .. 1 array), ink(i), pick(i), day(i), vals, tag
  function row(T, o = {}) {
    const x0 = o.x ?? 960, y = o.y ?? RY, sc = o.sc ?? 1, j = o.join || 0, p = (P + 26 * (1 - j)) * sc; let s = '';
    if (o.tag) s += put(x0 - 2.5 * p - 40 * sc - (o.tag.length * 17 + 30), y, sc, `<rect x="${-(o.tag.length * 17 + 34)}" y="-44" width="${o.tag.length * 34 + 68}" height="88" rx="22" fill="#8B87F5"/>${txt(0, 18, o.tag, 52, '#14113F', 800, MONO)}`);
    if (j > 0) s += `<rect x="${f(x0 - 2.5 * p - 12)}" y="${f(y - 78 * sc)}" width="${f(5 * p + 24)}" height="${f(156 * sc)}" rx="30" fill="none" stroke="#8B87F5" stroke-width="8" opacity="${j.toFixed(3)}"/>`;
    for (let i = 0; i < 5; i++) {
      const k = o.ink ? o.ink(i) : 1, g = o.pick ? E.clamp(o.pick(i)) : 0, x = x0 + (i - 2) * p; if (k <= 0) continue;
      s += put(x, y, Math.min(1.08, k) * sc, cell(o.vals ? o.vals[i] : String(V[i]), g > 0 && HOT[i] && !o.vals ? E.mix(COOL, WARM, g) : COOL, g, P - 26 * 0 - 14 + 14 * j, f(24 - 18 * j)));
      if (o.day) s += txt(x, y - 92 * sc, DAY[i], 38, C.lilac, 700, 'Lexend', 'middle', E.clamp(k));
    }
    return s;
  }
  // the mask: a card with windows; open (True) and closed (False)
  function mask(y, k, o = {}) {
    if (k <= 0) return ''; const w = 5 * P + 40, op = o.open || ((i) => HOT[i]);
    let hole = '', inn = '';
    for (let i = 0; i < 5; i++) {
      const x = (i - 2) * P, a = -P / 2 + 14, b = P - 28;
      if (op(i) === true) { hole += `M${x + a},-62 h${b} v124 h${-b}Z`; inn += `<rect x="${x + a}" y="-62" width="${b}" height="124" rx="10" fill="none" stroke="${C.mint}" stroke-width="6"/>`; }
      else inn += `<rect x="${x + a}" y="-62" width="${b}" height="124" rx="10" fill="#332C86" stroke="#6E67E0" stroke-width="4"/>${[-36, -12, 12, 36].map((d) => `<path d="M${x + a + 14},${d} h${b - 28}" stroke="#6E67E0" stroke-width="5" stroke-linecap="round"/>`).join('')}`;
      if (o.num && o.num(i) > 0) inn += put(x, 0, Math.min(1.1, o.num(i)), `<circle r="46" fill="${HOT[i] ? C.mint : '#C9D3E6'}"/>${txt(0, 24, HOT[i] ? '1' : '0', 66, '#14113F', 800, MONO)}`);
      inn += txt(x, 104, o.lab ? o.lab[i] : HOT[i] ? 'True' : 'False', 40, o.lab ? C.lilac : HOT[i] ? C.mint : '#C9C5FF', 800, MONO);
    }
    return `<g opacity="${k.toFixed(3)}" transform="translate(960 ${f(y)})"><path fill-rule="evenodd" d="M${-w / 2},-84 h${w} v208 h${-w}Z ${hole}" fill="#1F1A63" stroke="#8B87F5" stroke-width="5" stroke-linejoin="round" opacity="0.97"/>${inn}</g>`;
  }
  // a fridge with a display; sc 1 is 320 x 520
  const fridge = (disp, warn = 0) => `<ellipse cx="0" cy="268" rx="190" ry="16" fill="#05041A" opacity="0.4"/><rect x="-160" y="-260" width="320" height="520" rx="34" fill="#E8EDFA" stroke="#AEB9D6" stroke-width="6"/><rect x="-128" y="-140" width="256" height="368" rx="18" fill="#BFE6FF" stroke="#7FA6CC" stroke-width="5"/>${[-26, 90, 206].map((y) => `<path d="M-128,${y} h256" stroke="#7FA6CC" stroke-width="6"/>`).join('')}${[[-90, -26], [-40, -26], [30, -26], [84, -26], [-80, 90], [-20, 90], [66, 90], [-60, 206], [10, 206], [78, 206]].map(([x, y], i) => `<rect x="${x - 15}" y="${y - 56}" width="30" height="53" rx="7" fill="#FFFFFF" stroke="#8FA3C4" stroke-width="3"/><rect x="${x - 15}" y="${y - 38}" width="30" height="16" fill="${[C.mint, C.pink, C.amber][i % 3]}"/><rect x="${x - 11}" y="${y - 68}" width="22" height="14" rx="4" fill="#8B87F5"/>`).join('')}<rect x="-128" y="-232" width="256" height="70" rx="16" fill="#0E0C2E"/>${txt(0, -180, disp, 50, warn > 0.5 ? WARM : C.mint, 800, MONO)}`;
  const alarm = `<path d="M0,-62 L70,58 H-70Z" fill="${C.amber}" stroke="#14113F" stroke-width="8" stroke-linejoin="round"/><path d="M0,-18 V18" stroke="#14113F" stroke-width="13" stroke-linecap="round"/><circle cy="40" r="8" fill="#14113F"/>`;
  const lens = `<path d="M52,52 L104,104" stroke="#C97B2F" stroke-width="22" stroke-linecap="round"/><circle r="78" fill="#FFFFFF" opacity="0.12"/><circle r="78" fill="none" stroke="#FFFFFF" stroke-width="12"/>`;

  // ---------- c5-01, 02: the fridge ----------
  scene('Fr', 'c5-01', (T, end) => {
    const li = A('c5-01', 1), ev = A('c5-01', 2), w0 = A('c5-02', 0), lp = A('c5-02', 1), fs = A('c5-02', 2), X = 1200;
    let cur = -1; V.forEach((_, i) => { if (T > ev + 0.3 + i * 0.45) cur = i; });
    const d = cur < 0 ? '-- °C' : `${V[cur]} °C`;
    let w = put(330, 400, Math.min(1, pop(T, 0.3, 1)), fridge(d, cur >= 0 && HOT[cur] ? 1 : 0));
    w += shown(T, X, 330, li, ev - 0.1, `${pillBox(620, 140, C.amber)}${txt(0, 25, 'never above 8 °C', 64, C.amber, 800, 'Lexend')}`);
    w += row(T, { x: X, y: 330, sc: 0.95, day: 1, ink: (i) => pop(T, ev + 0.3 + i * 0.45, 0.9), pick: (i) => { const t = lp + 0.5 + i * 0.6; return env(T, t, t + 0.36, 0.1, 0.1) * (T > lp ? 1 : 0); } });
    if (T > lp && T < fs) { const u = E.clamp((T - lp - 0.5) / 0.6, 0, 4), i0 = Math.floor(u), x = X + (i0 + ease(E.clamp((u - i0 - 0.6) / 0.4)) - 2) * 216 * 0.95; w += put(x, 330, Math.min(1, pop(T, lp, 0.9)) * (1 - seg(T, fs - 0.3, fs)), lens); }
    return w + cap(T, X, 560, w0, lp - 0.1, 'Which mornings were too warm?', C.amber, 50) + cap(T, X, 560, lp + 0.2, fs - 0.1, 'a loop: box after box', C.lilac, 50) + cap(T, X, 560, fs, end + 1, 'a faster way?', C.mint, 56);
  }, { first: true });

  // ---------- c5-03: NumPy and the array ----------
  scene('Ar', 'c5-03', (T, end) => {
    const a = A('c5-03', 0), l = A('c5-03', 1), ar = W('c5-03', 1, 'array') - 0.2, tg = A('c5-03', 2), j = ease(seg(T, ar, ar + 0.8));
    const box = `<path d="M-60,-92 v-34 q0,-20 20,-20 h80 q20,0 20,20 v34" fill="none" stroke="#C97B2F" stroke-width="16"/><rect x="-190" y="-92" width="380" height="190" rx="24" fill="${C.coral || '#FF6B5E'}"/><rect x="-190" y="-92" width="380" height="58" rx="24" fill="#D9483E"/><rect x="-24" y="-54" width="48" height="40" rx="8" fill="${C.amber}"/>${txt(0, 56, 'NumPy', 72, '#FFFFFF', 800, 'Lexend')}`;
    let w = put(560, 230, Math.min(1, pop(T, a + 0.2, 0.9)), box);
    w += row(T, { x: 560, y: 500, sc: 0.78, join: j, ink: (i) => pop(T, l - 0.2 + i * 0.1, 0.9), pick: (i) => env(T, tg + 0.8, tg + 2.2, 0.2, 0.4) * 0.6 * (HOT[i] ? 0 : 1) + (HOT[i] ? 0 : 0) });
    w += cap(T, 560, 645, l, ar - 0.1, 'a list', C.lilac, 50) + cap(T, 560, 645, ar + 0.3, end + 1, 'an array', C.mint, 54);
    return w + newWordBlock(T, 'ARRAY', ['a row of numbers', 'that work together'], ar, end + 1, 1480);
  });

  // ---------- c5-04 .. 14: ask, filter, count ----------
  const L = ['import numpy as np', '', 'days = [5, 9, 4, 11, 6]', 't = np.array(days)', ''];
  scene('Co', 'c5-04', (T, end) => {
    const a = A('c5-04', 0), b = A('c5-04', 1), ar = W('c5-04', 1, 'array') - 0.3, nt = A('c5-04', 2), q0 = A('c5-05', 0), q1 = A('c5-05', 1), q2 = A('c5-05', 2), gu = A('c5-05', 3), e0 = A('c5-06', 0), e1 = A('c5-06', 1), e2 = A('c5-06', 2);
    const m0 = A('c5-07', 0), m1 = A('c5-07', 1), m2 = A('c5-07', 2), m3 = A('c5-07', 3), k0 = A('c5-08', 0), sl = A('c5-09', 0), st = A('c5-09', 1), wm = A('c5-09', 2), rd = A('c5-10', 0), g1 = A('c5-10', 1), g2 = W('c5-10', 1, 'where') - 0.3;
    const h0 = A('c5-11', 0), t1 = A('c5-11', 1), f0 = A('c5-11', 2), su = A('c5-11', 3), p2 = A('c5-12', 0), me = A('c5-12', 1), be = A('c5-13', 0), sm = A('c5-13', 1), er = A('c5-14', 0), li = A('c5-14', 1), on = A('c5-14', 2), ch = A('c5-14', 3);
    const Q = [[q1 - 0.2, 'print(t > 8)'], [k0, 'print(t[t > 8])'], [su, 'print((t > 8).sum())'], [sm, 'print(days > 8)']]; let line = ''; Q.forEach(([t0, s]) => { if (T >= t0) line = cut(s, seg(T, t0, t0 + 1.2)); });
    const lines = [cut(L[0], seg(T, a, a + 1.2)), '', cut(L[2], seg(T, b - 0.6, b + 0.5)), cut(L[3], seg(T, ar - 0.6, ar + 0.6)), '', line];
    const runs = [e0 - 0.4, sl - 0.4, p2 - 0.4, er - 0.4], on5 = (t0, t1) => env(T, t0, t1, 0.15, 0.3);
    const hi = [{ line: 0, a: 16, b: 18, col: C.amber, k: env(T, W('c5-04', 0, 'short') - 0.2, b, 0.2, 0.3) }, { line: 3, a: 0, b: 1, col: C.amber, k: env(T, nt, q0, 0.2, 0.3) }, { line: 5, a: 7, b: 8, col: C.pink, k: env(T, k0 + 1, sl, 0.2, 0.3) }, { line: 5, a: 13, b: 14, col: C.pink, k: env(T, k0 + 1, sl, 0.2, 0.3) }, { line: 5, a: 6, b: 7, col: C.cyan, k: env(T, g1, h0, 0.2, 0.3) }, { line: 5, a: 8, b: 13, col: C.mint, k: env(T, g2, h0, 0.2, 0.3) }, { line: 5, a: 14, b: 20, col: C.amber, k: env(T, su + 1.1, p2, 0.2, 0.3) }, { line: 5, a: 6, b: 10, col: RED, k: env(T, li, on, 0.2, 0.3) }];
    let w = put(CODEX, CODEY, 0.78 * Math.min(1, pop(T, a - 0.8, 1)), codePanel(T, { title: 'fridge.py', lines, bar: T > q1 ? 5 : null, barK: on5(e0 - 0.4, m0) + on5(sl - 0.4, rd) + on5(p2 - 0.4, be) + on5(er - 0.4, li), press: runs.reduce((s, t) => s + press(T, t), 0), hi }));
    const OUT = [[e0, k0, '[False  True False  True False]'], [st, h0, '[ 9 11]'], [p2, be, '2']], o = OUT.find(([x, y]) => T >= x && T < y), red = seg(T, er, er + 0.2);
    w += T < sm ? put(RX, 730, 0.86 * Math.min(1, pop(T, a - 0.6, 1)), outPanelE(T, [o ? { s: o[2], k: seg(T, o[0], o[0] + 0.3) } : { s: '', k: 0 }], 1, 0)) : put(RX, 762, 0.86, outPanelE(T, [{ s: "TypeError: '>' not supported", k: seg(T, er, er + 0.2), col: '#FFB3B3' }, { s: "between instances of 'list'", k: seg(T, er + 0.1, er + 0.3), col: '#FFB3B3' }, { s: "and 'int'", k: seg(T, er + 0.2, er + 0.4), col: '#FFB3B3' }], 3, red));
    // the readings: list -> array -> (list again) -> array
    const j = ease(seg(T, ar, ar + 0.7)) * (1 - ease(seg(T, be, be + 0.6))) + ease(seg(T, ch + 0.6, ch + 1.3));
    const isT = (T > nt && T < be) || T > ch + 1.0;
    const pick = (i) => HOT[i] ? env(T, e1, m0, 0.3, 0.3) + env(T, sl + 1.0, h0 - 0.2, 0.3, 0.3) + env(T, me, be, 0.2, 0.3) : 0;
    w += row(T, { join: j, ink: (i) => pop(T, b - 0.5 + i * 0.1, 0.9), pick, tag: isT ? 't' : T > b ? 'days' : '' });
    // one question for the whole row
    const qk = (env(T, q1, m0 - 0.1, 0.25, 0.3)) + env(T, sm + 0.4, on - 0.1, 0.25, 0.3);
    if (qk > 0) w += `<g opacity="${E.clamp(qk).toFixed(3)}"><rect x="${960 - 2.5 * P - 12}" y="266" width="${5 * P + 24}" height="66" rx="24" fill="${T > li ? RED : C.amber}"/>${txt(960, 316, '> 8 ?', 50, '#14113F', 800, MONO)}</g>` + (T > li ? put(960 + 2.5 * P + 70, 299, 1.0 * Math.min(1.1, pop(T, li, 0.9)), cross(1)) : '');
    // the answers, then the mask
    if (T < m0 + 0.2) V.forEach((_, i) => { const t0 = e1 - 0.1 + i * 0.52; w += put(960 + (i - 2) * P, 392, Math.min(1.08, pop(T, t0, 0.9)), `<rect x="-82" y="-44" width="164" height="88" rx="22" fill="${HOT[i] ? C.mint : '#453E9E'}"/>${txt(0, 17, HOT[i] ? 'True' : 'False', 48, HOT[i] ? '#14113F' : '#FFFFFF', 800, MONO)}`); });
    const up = ease(seg(T, sl, sl + 1.0)) * (1 - ease(seg(T, h0, h0 + 0.8)));
    if (T > m0 && T < be) w += mask(CY + (RY - CY) * up, seg(T, m0, m0 + 0.4) * (1 - seg(T, be - 0.3, be)), { num: (i) => (HOT[i] ? pop(T, t1 + 0.4, 0.9) : pop(T, f0 + 0.4, 0.9)) });
    if (T > m1 && T < k0) for (let i = 0; i < 5; i++) { const g = HOT[i] ? env(T, m2 + 0.5, m3 - 0.1, 0.2, 0.3) : env(T, m3, k0, 0.2, 0.3); if (g > 0) w += `<rect x="${960 + (i - 2) * P - 81}" y="${CY - 62}" width="162" height="124" rx="10" fill="${HOT[i] ? C.mint : C.lilac}" opacity="${(0.3 * g).toFixed(3)}"/>`; }
    w += `<g transform="translate(186 -50)">${newWordBlock(T, 'MASK', ['True = open', 'False = closed'], m0 + 0.4, k0 - 0.1)}</g>`;
    // the values that stay fall out as a new array
    if (T > st && T < h0) { const fo = 1 - seg(T, h0 - 0.3, h0); [1, 3].forEach((ix, n) => { const k = ease(seg(T, st + n * 0.15, st + 0.9 + n * 0.15)), x = 960 + (ix - 2) * P, x1 = 1160 + n * P; w += `<g opacity="${fo.toFixed(3)}">${put(x + (x1 - x) * k, RY + (430 - RY) * k, 1, cell(String(V[ix]), WARM, 1, P, 6))}</g>`; }); }
    // the fridge needs help
    w += shown(T, 1680, 258, me, be - 0.1, `<g transform="scale(0.78)">${fridge('11 °C', 1)}</g><g transform="translate(118 150) scale(1.1)">${alarm}</g>`);
    const c = (t0, t1, s, col, z = 48) => cap(T, RX, 580, t0, t1, s, col, z);
    w += c(ar + 0.4, nt - 0.1, 'list in, array out', C.mint) + c(q2, gu - 0.1, 'one question for all', C.amber) + c(gu, e0 - 0.5, 'Make a guess', C.amber, 56) + c(e2, m0 - 0.1, 'no loop', C.mint, 56) + c(k0, sl - 0.1, 'the mask goes in [ ]', C.pink) + c(sl, st - 0.1, 'the mask slides over', C.lilac) + c(wm, rd - 0.1, 'the warm mornings', WARM, 50);
    w += shown(T, 1130, 580, g1, h0 - 0.1, `${pillBox(340, 100, C.cyan)}${txt(0, 18, 'give me t', 50, C.cyan, 800, 'Lexend')}`) + shown(T, 1560, 580, g2, h0 - 0.1, `${pillBox(440, 100, C.mint)}${txt(0, 18, 'where t > 8', 50, C.mint, 800, 'Lexend')}`);
    return w + c(h0, t1 - 0.1, 'How many?', C.amber, 56) + c(t1, su - 0.1, 'True = 1, False = 0', C.mint) + c(su, me - 0.1, '0 + 1 + 0 + 1 + 0 = 2'.slice(0, T < p2 ? 17 : 21), C.amber) + c(me, be - 0.1, 'two warm mornings', WARM) + c(sm + 0.3, er - 0.5, 'Can a list do it?', C.amber, 52) + c(li, on - 0.1, 'not a list', RED, 54) + c(on, ch - 0.1, 'only an array', C.mint, 54) + c(ch, end + 1, 'first np.array(days)', C.mint, 50);
  });

  // ---------- c5-15: exam note ----------
  scene('Ex', 'c5-15', (T) => K.examNote(T, 'asking an array', [['t > 8', 'True and False', A('c5-15', 1)], ['t[t > 8]', 'only the True values', A('c5-15', 2)], ['(t > 8).sum()', 'how many are True', A('c5-15', 3)]], A('c5-15', 0) - 0.2, { x: -100 }));

  // ---------- c5-16: your turn (no answer shown) ----------
  scene('Yt', 'c5-16', (T, end) => {
    const s0 = A('c5-16', 0), a = A('c5-16', 1), t = A('c5-16', 2), q = A('c5-16', 3);
    return K.yourTurn(T, s0 - 0.1) + row(T, { y: 340, join: 1, vals: ['?', '?', '?', '?', '?'], ink: (i) => pop(T, a + i * 0.1, 0.9) }) + mask(540, seg(T, t, t + 0.4), { open: () => false, lab: ['?', '?', '?', '?', '?'] }) + cap(T, 960, 770, q, end + 1, 'Which values stay?', C.amber, 56);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['3-4/c5'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); for (let i = 0; i < 5; i++) add(A('c5-01', 2) + 0.3 + i * 0.45, 'tick', 0.3); for (let i = 0; i < 5; i++) add(A('c5-02', 1) + 0.5 + i * 0.6, 'tick', 0.2); add(A('c5-02', 2), 'chime', 0.3);
    add(A('c5-03', 0) + 0.2, 'pop', 0.3); add(W('c5-03', 1, 'array') - 0.2, 'title', 0.35); add(A('c5-04', 0), 'key', 0.35); add(A('c5-04', 1), 'key', 0.3); add(W('c5-04', 1, 'array') - 0.3, 'whoosh', 0.25, 0.6);
    add(A('c5-05', 1), 'key', 0.35); add(A('c5-06', 0) - 0.4, 'tap', 0.4); for (let i = 0; i < 5; i++) add(A('c5-06', 1) - 0.1 + i * 0.52, 'pop', 0.3); add(A('c5-07', 0), 'title', 0.3); add(A('c5-08', 0), 'key', 0.35); add(A('c5-09', 0) - 0.4, 'tap', 0.4); add(A('c5-09', 0), 'whoosh', 0.3, 0.8); add(A('c5-09', 1), 'chime', 0.4);
    add(A('c5-11', 1) + 0.4, 'pop', 0.3); add(A('c5-11', 2) + 0.4, 'pop', 0.3); add(A('c5-11', 3), 'key', 0.35); add(A('c5-12', 0) - 0.4, 'tap', 0.4); add(A('c5-12', 0), 'chime', 0.35); add(A('c5-13', 1), 'key', 0.35); add(A('c5-14', 0) - 0.4, 'tap', 0.4); add(A('c5-14', 0), 'low', 0.35); add(A('c5-14', 3) + 0.6, 'chime', 0.3); add(A('c5-15', 0), 'paper', 0.35, 0.5); add(A('c5-16', 0), 'chime', 0.4);
    return o;
  } };
})();
