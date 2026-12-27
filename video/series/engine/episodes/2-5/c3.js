// Chapter 2.5 film "Functions: return or print?" (bite c3). A function drawn as a machine: a funnel for what goes in,
// a way out for what return gives back. With print in place of return it has a screen, and the way out is closed.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, newWordBlock, rajPill, ease, cross, arrow, PXL } = K;
  const gear = (x, y, rad, a, col) => `<g transform="translate(${x} ${y}) rotate(${f(a)})">${Array.from({ length: 8 }, (_, i) => `<rect x="-9" y="${-rad - 11}" width="18" height="24" rx="4" fill="${col}" transform="rotate(${i * 45})"/>`).join('')}<circle r="${rad}" fill="${col}"/><circle r="${rad * 0.42}" fill="#14113F"/></g>`;
  const num = (s, col = C.amber, w = 0) => { const wd = w || String(s).length * 34 + 56; return `<rect x="${-wd / 2 + 5}" y="-34" width="${wd}" height="78" rx="20" fill="#05041A" opacity="0.35"/><rect x="${-wd / 2}" y="-40" width="${wd}" height="78" rx="20" fill="${col}"/>${txt(0, 18, String(s), 52, '#14113F', 800, MONO)}`; };
  // the machine. o: name, need (funnel label), sum, run (0..1 gears turning), out: 0 closed..1 open, screen (text), kind, sleep
  function machine(T, o = {}) {
    const a = (o.spin || 0) * 200, scr = o.kind === 'print';
    return `<ellipse cx="0" cy="176" rx="240" ry="16" fill="#05041A" opacity="0.4"/>`
      + `<path d="M-96,-236 H96 L52,-148 H-52 Z" fill="#8B87F5"/><rect x="-108" y="-250" width="216" height="26" rx="10" fill="#A9A5FF"/>${o.need ? txt(0, -180, o.need, 34, '#14113F', 800, MONO) : ''}`
      + (scr ? `<rect x="190" y="26" width="42" height="64" fill="#4A44A8"/>${put(246, 58, 0.95 * (o.shut ?? 1), cross(1))}` : `<path d="M190,20 H256 a44,44 0 0 1 44,44 V92 H236 V78 H190 Z" fill="${E.mix('#4A44A8', C.mint, o.out || 0)}"/><rect x="222" y="88" width="92" height="24" rx="8" fill="${E.mix('#5B54C0', C.mint, o.out || 0)}"/>`)
      + `<rect x="-200" y="-150" width="400" height="320" rx="38" fill="#6E62F5"/><rect x="-200" y="-150" width="400" height="320" rx="38" fill="none" stroke="#A9A5FF" stroke-width="6"/>`
      + (scr ? `<rect x="-160" y="-116" width="320" height="104" rx="18" fill="#0A0920" stroke="${C.cyan}" stroke-width="5"/>${o.screen ? txt(0, -44, o.screen, 62, C.cyan, 800, MONO) : ''}` : gear(-62, -62, 38, a, C.amber) + gear(26, -44, 30, -a * 1.27 + 20, C.pink))
      + (o.sum ? `<rect x="-160" y="12" width="320" height="62" rx="14" fill="#14113F"/>${txt(0, 54, o.sum, 36, '#E0E4FF', 700, MONO)}` : '')
      + (o.name ? `<rect x="-110" y="92" width="220" height="60" rx="14" fill="#FFFDF6"/>${txt(0, 136, o.name, 44, '#2B2470', 800, MONO)}` : '')
      + (o.sleep > 0 ? `<g opacity="${o.sleep.toFixed(3)}">${[0, 1, 2].map((i) => txt(230 + i * 34, -150 - i * 44 - 8 * Math.sin(T * 2 + i), 'z', 40 + i * 14, C.lilac, 800)).join('')}</g>` : '');
  }
  // the box that keeps what comes back
  const tray = (name, val, col = C.amber, lit = 0) => `<rect x="-192" y="-56" width="396" height="132" rx="26" fill="#05041A" opacity="0.35"/><rect x="-200" y="-66" width="400" height="132" rx="26" fill="${E.mix('#14113F', C.mint, 0.25 * lit)}" stroke="${C.mint}" stroke-width="6"/>${txt(-168, 17, name, 50, C.mint, 800, MONO, 'start')}<rect x="-8" y="-48" width="188" height="96" rx="18" fill="#05041A" opacity="0.45"/>${val ? put(86, 0, 1, num(val, col)) : ''}`;
  const fall = (T, t0, y0, y1, s, x = 0, col = C.amber) => { const k = seg(T, t0, t0 + 0.7); return k > 0 && k < 1 ? put(x, y0 + (y1 - y0) * k * k, 1 - 0.35 * seg(T, t0 + 0.45, t0 + 0.7), num(s, col)) : ''; };

  // ---------- c3-01: the same sum all day ----------
  scene('Ra', 'c3-01', (T, end) => {
    const a = A('c3-01', 0), day = A('c3-01', 1), sm = A('c3-01', 2), S = [2, 5, 1, 4];
    let w = put(960, 632, 1, K.plank(1660)) + shown(T, 1660, 540, 0.8, end + 1, rajPill);
    for (let i = 0; i < 4; i++) w += put(260 + i * 150, 510, Math.min(1, pop(T, 0.4 + i * 0.15, 0.9)) * 0.56, K.strip(10));
    w += shown(T, 485, 270, W('c3-01', 0, 'twenty') - 0.2, end + 1, num('20 rupees', C.mint, 360));
    S.forEach((n, i) => { w += shown(T, 1210, 110 + i * 112, day + i * 0.45, end + 1, `${pillBox(700, 96, C.cyan)}${txt(-310, 18, `${n} x 20`, 52, '#FFFFFF', 800, MONO, 'start')}${T > sm - 0.3 + i * 0.25 ? txt(310, 18, `= ${n * 20}`, 52, C.amber, 800, MONO, 'end') : ''}`); });
    return w;
  }, { first: true });

  // ---------- c3-02, 03: a machine for it ----------
  scene('Ma', 'c3-02', (T, end) => {
    const a = A('c3-02', 0), p = A('c3-02', 1), g = A('c3-02', 2), bk = W('c3-02', 2, 'gives'), nw = W('c3-03', 0, 'function') - 0.4, nm = W('c3-03', 1, 'name'), mv = ease(seg(T, nw - 0.5, nw + 0.2)), x = 960 - 440 * mv;
    let w = fall(T, p + 0.8, 60, 250, '3', x) + put(x, 440, Math.min(1, pop(T, a + 0.2, 1)), machine(T, { need: 'input', name: T > nm ? 'price' : '', spin: Math.max(0, Math.min(T, bk) - g) + 0.01, out: seg(T, bk - 0.2, bk + 0.2) }));
    const o = seg(T, bk, bk + 0.6); if (o > 0) w += put(x + 268, 560 + 60 * ease(o), Math.min(1, o * 1.6), num('60', C.mint));
    if (T > p) w += shown(T, x, 60, p, p + 0.85, num('3'));
    w += cap(T, 960 - 420, 250, p + 0.2, nw - 0.5, 'goes in', C.amber, 50) + cap(T, 1480, 400, bk + 0.3, nw - 0.5, 'comes back', C.mint, 50);
    w += newWordBlock(T, 'FUNCTION', ['a block of code with a name'], nw, end + 1, 1390);
    return w;
  });

  // ---------- c3-04 .. 10: build it, call it ----------
  const L = ['def price(strips):', '    return strips * 20', '', 'cost = price(3)', 'print(cost)'];
  const MX = 1330, MY = 350, TRX = 1580, TRY = 620, py = 262;
  scene('Bu', 'c3-04', (T, end) => {
    const d1 = A('c3-04', 0), nm = A('c3-04', 1), br = A('c3-04', 2), ns = A('c3-04', 3), su = A('c3-05', 0), re = A('c3-05', 1), run0 = A('c3-06', 0), no = A('c3-06', 1), ca = A('c3-07', 0), wr = A('c3-07', 1), pt = W('c3-07', 1, 'put');
    const wa = A('c3-08', 0), go = A('c3-08', 1), wk = A('c3-08', 2), rt = A('c3-08', 3), pl = W('c3-08', 3, 'place'), an = A('c3-09', 0), p1 = A('c3-09', 1), ag = A('c3-10', 0), de = A('c3-10', 1), ad = A('c3-10', 2), sv = A('c3-10', 3);
    const l1 = T < nm ? cut('def ', seg(T, d1 + 0.4, d1 + 0.8)) : T < br ? 'def ' + cut('price', seg(T, nm, nm + 0.6)) : 'def price' + cut('(strips):', seg(T, br + 0.2, ns + 0.8));
    const l2 = T < re ? cut('    ', 1) + (T > su ? '       ' + cut('strips * 20', seg(T, su + 0.2, su + 1.2)) : '') : cut('    return', seg(T, re, re + 0.5)).padEnd(11) + 'strips * 20';
    const l5 = T < ad ? cut(L[4], seg(T, p1, p1 + 0.7)) : 'print(cost' + cut(' + 10', seg(T, ad, ad + 0.6)) + ')';
    const lines = [l1, T < su ? '' : l2, '', cut(L[3], seg(T, wr, pt + 0.8)), l5];
    const steps = [[run0, 0], [no, 0], [wa, 3], [go, 0], [wk, 1], [pl, 3], [p1 + 0.8, 4], [ad + 0.8, 3], [sv - 0.3, 4]]; let bar = 0; for (let i = 1; i < steps.length; i++) bar += (steps[i][1] - steps[i - 1][1]) * ease(seg(T, steps[i][0], steps[i][0] + 0.3));
    const barK = env(T, run0, ca - 0.2, 0.15, 0.3) + env(T, wa, end + 1, 0.15, 0.3), o6 = seg(T, p1 + 0.9, p1 + 1.2), o7 = seg(T, sv, sv + 0.3);
    let w = desk(T, d1 - 0.6, { title: 'price.py', lines, bar: T > run0 ? bar : null, barK, press: press(T, run0) + press(T, wa) + press(T, ad + 0.8), hi: [{ line: 0, a: 0, b: 3, col: C.pink, k: env(T, d1 + 0.8, nm + 0.2, 0.2, 0.3) }, { line: 1, a: 4, b: 10, col: C.mint, k: env(T, re + 0.4, run0, 0.2, 0.3) }], rows: [T > ad + 0.8 ? { s: '70', k: o7 } : { s: '60', k: o6 }] }, 1, py);
    const lit = seg(T, go, go + 0.3);
    w += fall(T, go, 70, 210, '3', MX);
    if (T > wa - 0.1 && T < go) w += shown(T, MX, 70, wa, go + 1, num('3'));
    const spin = Math.max(0, Math.min(T, rt + 0.3) - go - 0.6), dimM = T > run0 && T < ca ? env(T, no, ca, 0.3, 0.3) : 0;
    w += put(MX, MY, Math.min(1, pop(T, d1 + 0.2, 1)) * 0.94, machine(T, { need: T > br ? cut('strips', seg(T, ns - 0.4, ns + 0.4)) : '', name: T > nm ? 'price' : '', sum: T > su ? (T > wk + 0.8 && T < an ? '3 * 20 = 60' : 'strips * 20') : '', spin, out: Math.max(env(T, re, run0, 0.2, 0.3), seg(T, rt, rt + 0.3)), sleep: dimM }));
    const tk = seg(T, wr + 0.3, wr + 0.6), mv = seg(T, rt + 0.2, pl + 0.2), kc = seg(T, ad, ad + 0.4);
    if (tk > 0) w += `<g opacity="${tk.toFixed(3)}">${put(TRX, TRY - 10, 0.95, tray('cost', mv >= 1 ? '60' : '', C.amber, env(T, pl, an + 1, 0.2, 0.4)))}</g>`;
    if (mv > 0 && mv < 1) w += put(MX + 250 + (TRX + 82 - MX - 250) * ease(mv), MY + 110 + (TRY - 10 - MY - 110) * mv * mv, 0.95, num('60'));
    w += cap(T, PXL, 700, no + 0.2, ca - 0.1, 'Built, but not used', C.lilac, 50) + cap(T, PXL, 700, ca + 0.1, wa - 0.1, 'call it by its name', C.cyan, 50) + cap(T, PXL, 700, pl - 0.1, p1, 'back to where we called', C.mint, 46) + cap(T, PXL, 700, de, end + 1, '+ 10 rupees for delivery', C.pink, 46);
    return w;
  });

  // ---------- c3-11 .. 15: print in place of return ----------
  scene('Pr', 'c3-11', (T, end) => {
    const a = A('c3-11', 0), ch = A('c3-11', 1), nt = A('c3-11', 2), run = A('c3-12', 0), gu = A('c3-12', 1), qu = A('c3-12', 2), s6 = A('c3-13', 0), ok = A('c3-13', 1), sn = A('c3-13', 2), wn = W('c3-13', 2, 'none') - 0.1;
    const m1 = A('c3-14', 0), m2 = A('c3-14', 1), m3 = A('c3-14', 2), n1 = A('c3-15', 0), n2 = A('c3-15', 1), n3 = A('c3-15', 2), sw = seg(T, nt, nt + 0.7), pr = sw > 0.5;
    const l2 = pr ? '    ' + cut('print(', seg(T, nt + 0.35, nt + 0.7)) + 'strips * 20' + (sw >= 1 ? ')' : '') : '    return strips * 20';
    const steps = [[s6 - 0.6, 3], [s6 - 0.2, 1], [ok, 3], [sn, 4]]; let bar = 3; for (let i = 1; i < steps.length; i++) bar += (steps[i][1] - steps[i - 1][1]) * ease(seg(T, steps[i][0], steps[i][0] + 0.3));
    const bad = T > n3, lines = [L[0], l2, '', L[3], L[4]];
    let w = desk(T, a - 1.4, { title: 'price.py', lines, bar: T > s6 - 0.6 ? bar : null, barK: env(T, s6 - 0.6, m1, 0.15, 0.4), press: press(T, run + 0.4), hi: [{ line: 1, a: 4, b: pr ? 9 : 10, col: pr ? RED : C.mint, k: env(T, ch, s6 - 0.6, 0.25, 0.3) }], rows: [{ s: '60', k: seg(T, s6 + 0.2, s6 + 0.5) }, { s: 'None', k: seg(T, wn, wn + 0.3) }] }, 2, py - 12);
    const kd = pr ? 'print' : 'return', on = T > s6 + 0.1;
    w += T > s6 - 0.6 ? fall(T, s6 - 0.6, 70, 210, '3', MX) : shown(T, MX, 70, run + 0.4, 1e6, num('3'));
    w += put(MX, MY, 0.94, machine(T, { need: 'strips', name: 'price', sum: 'strips * 20', kind: kd, shut: 1, screen: on ? '60' : '', spin: 0, out: pr ? 0 : 0.6 }));
    if (T > m2) w += `<circle cx="${MX + 231}" cy="${MY + 54}" r="${f(66 + 6 * Math.sin(T * 6))}" fill="none" stroke="${RED}" stroke-width="8" opacity="${env(T, W('c3-14', 0, 'no') - 0.2, n1, 0.2, 0.3).toFixed(3)}"/>`;
    w += put(TRX, TRY - 10, 0.95, tray('cost', T > n1 + 0.3 ? 'None' : '', '#C9D3E6'));
    w += cap(T, 1410, 745, gu, s6 - 0.7, 'Make a guess', C.amber, 56) + cap(T, PXL, 735, sn, m1 - 0.1, 'None? Where does it come from?', RED, 42);
    w += cap(T, 1300, 745, W('c3-14', 0, 'screen') - 0.2, m3 - 0.1, 'a screen, but no way out', C.cyan, 48) + cap(T, 1300, 745, m3, n1 - 0.1, 'nothing came back', RED, 50) + cap(T, 1300, 745, n2, n3 - 0.1, 'None = nothing', C.lilac, 52);
    if (bad) w += shown(T, PXL, 745, n3, end + 1, `${pillBox(620, 104, RED)}${txt(-40, 18, 'None + 10', 54, '#FFB3B3', 800, MONO)}`) + put(PXL + 230, 740, 0.9 * Math.min(1.1, pop(T, n3 + 1.2, 0.9)), cross(1));
    return w;
  });

  // ---------- c3-16: the difference ----------
  scene('Di', 'c3-16', (T, end) => {
    const p = A('c3-16', 1), q = A('c3-16', 2), you = W('c3-16', 1, 'you') - 0.2, pg = W('c3-16', 2, 'program') - 0.2;
    const card = (x, tin, word, col, pic, line) => shown(T, x, 370, tin, end + 1, `${pillBox(760, 560, col)}${txt(0, -180, word, 84, col, 800, MONO)}${pic}${txt(0, 226, line, 50, '#E0E4FF', 800, 'Lexend')}`);
    const eye = `<path d="M-110,0 Q0,-96 110,0 Q0,96 -110,0 Z" fill="#FFFDF6"/><circle r="40" fill="#5CC8FF"/><circle r="19" fill="#14113F"/>`;
    const w = card(530, p - 0.2, 'print', C.cyan, put(-150, 10, 1, num('60')) + (T > you ? put(150, 10, Math.min(1, pop(T, you, 0.9)), eye) : ''), 'shows it to you')
      + card(1390, q - 0.2, 'return', C.mint, put(-200, 10, 1, num('60')) + arrow(-120, 10, 0, 10, C.mint, seg(T, pg - 0.4, pg)) + (T > pg ? put(170, 10, Math.min(1, pop(T, pg, 0.9)), `<rect x="-140" y="-92" width="280" height="184" rx="20" fill="#0A0920" stroke="#8B87F5" stroke-width="5"/>${[0, 1, 2, 3].map((i) => `<rect x="${-112 + (i % 2) * 26}" y="${-62 + i * 34}" width="${[190, 130, 160, 100][i]}" height="16" rx="8" fill="${[C.pink, C.cyan, C.amber, C.mint][i]}"/>`).join('')}`) : ''), 'gives it to the program');
    return w;
  });

  // ---------- c3-17: exam note ----------
  scene('Ex', 'c3-17', (T) => K.examNote(T, 'functions', [['def', 'builds a function', A('c3-17', 1)], ['price(3)', 'calls it', A('c3-17', 2)], ['return', 'sends the answer back', A('c3-17', 3)], ['No return', 'you get None', A('c3-17', 4)]], A('c3-17', 0) - 0.2, { x: -20 }));

  // ---------- c3-18: your turn (no answer shown) ----------
  scene('Yt', 'c3-18', (T, end) => {
    const s0 = A('c3-18', 0), a = A('c3-18', 1), i1 = A('c3-18', 3), o1 = A('c3-18', 4), l1 = A('c3-18', 5);
    let w = K.yourTurn(T, s0 - 0.1) + put(960, 440, 0.86 * Math.min(1, pop(T, a, 1)), machine(T, { spin: Math.max(0, T - a) * 0.4, out: seg(T, o1, o1 + 0.3), sum: '? ? ?' }));
    const lab = (x, y, s, col, tin) => shown(T, x, y, tin, end + 1, `${pillBox(600, 112, col)}${txt(-268, 20, s, 52, col, 800, 'Lexend', 'start')}${txt(262, 22, '?', 66, '#FFFFFF', 800)}`);
    return w + lab(440, 300, 'What goes in', C.amber, i1 - 0.1) + lab(1590, 400, 'What comes back', C.mint, o1 - 0.1) + cap(T, 960, 720, l1, end + 1, 'What does the last line print?', C.pink, 54);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['2-5/c3'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); for (let i = 0; i < 4; i++) add(A('c3-01', 1) + i * 0.45, 'tick', 0.25); add(A('c3-02', 0) + 0.2, 'pop', 0.35); add(A('c3-02', 1) + 0.9, 'whoosh', 0.25, 0.6); add(W('c3-02', 2, 'gives'), 'chime', 0.3); add(W('c3-03', 0, 'function') - 0.4, 'title', 0.35);
    for (const [b, i] of [['c3-04', 0], ['c3-04', 1], ['c3-04', 3], ['c3-05', 0], ['c3-05', 1], ['c3-07', 1], ['c3-09', 1], ['c3-10', 2]]) add(A(b, i) + 0.2, 'key', 0.35);
    add(A('c3-06', 0), 'tap', 0.4); add(A('c3-08', 0), 'tap', 0.4); add(A('c3-08', 1), 'whoosh', 0.25, 0.6); add(W('c3-08', 3, 'place') + 0.1, 'pop', 0.4); add(A('c3-09', 1) + 0.9, 'chime', 0.35); add(A('c3-10', 3), 'chime', 0.35);
    add(A('c3-11', 2) + 0.3, 'key', 0.4); add(A('c3-12', 0) + 0.4, 'tap', 0.4); add(A('c3-13', 0) + 0.2, 'pop', 0.35); add(W('c3-13', 2, 'none'), 'low', 0.35); add(A('c3-15', 2) + 1.2, 'pop', 0.3);
    add(A('c3-16', 1), 'pop', 0.3); add(A('c3-16', 2), 'pop', 0.3); add(A('c3-17', 0), 'paper', 0.35, 0.5); add(A('c3-18', 0), 'chime', 0.4);
    return o;
  } };
})();
