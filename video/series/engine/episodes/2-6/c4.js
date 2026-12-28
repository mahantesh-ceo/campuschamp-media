// Chapter 2.6 film "Safety checks inside a function" (bite c4). A road from weight to dose, with a guard before the sum
// and a guard after it. The numbers belong to an example medicine, and the screen says so.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, ease, bigTick, cross, arrow } = K;
  const PX = 400, SC = 0.78, X0 = 880, G1 = 1070, BX = 1340, G2 = 1610, XO = 1800, Y = 440;
  const chip = (s, col = C.amber) => { const wd = s.length * 30 + 44; return `<rect x="${-wd / 2 + 5}" y="-34" width="${wd}" height="78" rx="38" fill="#05041A" opacity="0.4"/><rect x="${-wd / 2}" y="-40" width="${wd}" height="78" rx="38" fill="${col}"/>${txt(0, 16, s, 46, '#14113F', 800, 'Lexend')}`; };
  // a guard: st 0 waiting, 1 lets it pass, 2 stops it
  const guard = (T, col, st, no) => `<rect x="-58" y="-70" width="116" height="150" rx="34" fill="${col}"/><rect x="-14" y="-70" width="28" height="150" fill="#FFFFFF" opacity="0.18"/><circle cx="0" cy="-112" r="46" fill="#E8B58A"/><path d="M-52,-126 Q-48,-176 0,-178 Q48,-176 52,-126 Z" fill="#8B87F5"/><rect x="-60" y="-132" width="120" height="16" rx="8" fill="#C9C6FF"/><circle cx="0" cy="-152" r="9" fill="${C.amber}"/><circle cx="-16" cy="-104" r="5" fill="#2A1A00"/><circle cx="16" cy="-104" r="5" fill="#2A1A00"/><path d="${st === 2 ? 'M-12,-84 Q0,-92 12,-84' : 'M-12,-88 Q0,-78 12,-88'}" fill="none" stroke="#2A1A00" stroke-width="5" stroke-linecap="round"/><circle cx="0" cy="-8" r="30" fill="#FFFDF6"/>${txt(0, 8, String(no), 44, '#14113F', 800)}`
    + `<circle cx="86" cy="-60" r="22" fill="${st === 1 ? C.mint : st === 2 ? RED : '#4A44A8'}" stroke="#14113F" stroke-width="5"/>${st ? `<circle cx="86" cy="-60" r="34" fill="none" stroke="${st === 1 ? C.mint : RED}" stroke-width="4" opacity="${(0.5 + 0.4 * Math.sin(T * 8)).toFixed(3)}"/>` : ''}`;
  const gate = (k, col) => `<g transform="rotate(${f(-78 * k)})"><rect x="-8" y="-8" width="16" height="92" rx="8" fill="${col}"/><rect x="-8" y="14" width="16" height="16" fill="#FFFFFF"/><rect x="-8" y="48" width="16" height="16" fill="#FFFFFF"/></g>`;
  // the road. o: g1, g2 (how far each guard has appeared), s1, s2 (states), box (0..1 lit), sum text
  function road(T, tin, o = {}) {
    const k = Math.min(1, pop(T, tin, 1)), lab = (x, s, col, a) => (a > 0 ? put(x, Y + 122, Math.min(1.05, a), `${pillBox(s.length * 25 + 60, 78, col)}${txt(0, 14, s, 40, col, 800, MONO)}`) : '');
    let s = `<g opacity="${E.clamp(k).toFixed(3)}"><rect x="${X0 - 60}" y="${Y - 48}" width="${XO - X0 + 130}" height="96" rx="48" fill="#2B2470" stroke="#6E67E0" stroke-width="5"/><path d="M${X0 - 20},${Y} H${XO + 30}" stroke="#8B87F5" stroke-width="7" stroke-dasharray="26 22" opacity="0.7"/></g>`;
    s += o.chip || '';
    s += put(BX, Y, k, `<rect x="-106" y="-88" width="212" height="176" rx="30" fill="${E.mix('#6E62F5', C.amber, 0.35 * (o.box || 0))}" stroke="#A9A5FF" stroke-width="6"/><rect x="-88" y="-36" width="176" height="72" rx="16" fill="#14113F"/>${txt(0, 15, o.sum || 'kg * 10', 38, '#FFFFFF', 800, MONO)}`);
    if (o.g1 > 0) s += put(G1, Y - 132, Math.min(1, o.g1), guard(T, C.cyan, o.s1 || 0, 1)) + `<g transform="translate(${G1} ${Y - 44})">${gate(o.s1 === 1 ? 1 : 0, C.cyan)}</g>` + lab(G1, 'kg <= 0 ?', C.cyan, o.l1 ?? o.g1);
    if (o.g2 > 0) s += put(G2, Y - 132, Math.min(1, o.g2), guard(T, C.pink, o.s2 || 0, 2)) + `<g transform="translate(${G2} ${Y - 44})">${gate(o.s2 === 1 ? 1 : 0, C.pink)}</g>` + lab(G2 + 20, 'dose > 400 ?', C.pink, o.l2 ?? o.g2);
    return s;
  }
  // a chip that travels: pts [[t, x], ...] eased between; the text and colour change with time
  const go = (T, pts, label, col, y = Y) => { if (T < pts[0][0]) return ''; let x = pts[0][1]; for (let i = 1; i < pts.length; i++) x += (pts[i][1] - pts[i - 1][1]) * ease(seg(T, pts[i][0] - (pts[i][2] || 0.9), pts[i][0])); return put(x, y, Math.min(1, pop(T, pts[0][0], 0.8)), chip(label, col)); };
  const outBadge = (T, t0, ok, y) => put(PX + 330, y, 0.95 * Math.min(1.1, pop(T, t0, 0.9)), ok ? bigTick(1) : cross(1));
  const bars = (T, st) => { let b = st[0][1]; for (let i = 1; i < st.length; i++) b += (st[i][1] - st[i - 1][1]) * ease(seg(T, st[i][0], st[i][0] + 0.25)); return b; };
  const TAG = (T, tin, end) => shown(T, 1700, 740, tin, end, `<rect x="-190" y="-30" width="380" height="60" rx="30" fill="#14113F" stroke="${C.lilac}" stroke-width="3"/>${txt(0, 12, 'Example medicine', 34, C.lilac, 700, 'Lexend')}`);

  // ---------- c4-01: the rule ----------
  scene('Ru', 'c4-01', (T, end) => {
    const ru = A('c4-01', 1), ten = W('c4-01', 1, 'ten') - 0.2, ev = W('c4-01', 1, 'every') - 0.1;
    const child = `<ellipse cx="0" cy="212" rx="170" ry="14" fill="#05041A" opacity="0.4"/><rect x="-140" y="160" width="280" height="50" rx="16" fill="#E9EEF8"/><rect x="-60" y="168" width="120" height="34" rx="8" fill="#14113F"/>${txt(0, 195, '20 kg', 28, C.mint, 800, MONO)}<rect x="-46" y="92" width="34" height="72" rx="14" fill="#3E63D8"/><rect x="12" y="92" width="34" height="72" rx="14" fill="#3E63D8"/><rect x="-62" y="-20" width="124" height="130" rx="40" fill="${C.pink}"/><rect x="-96" y="-10" width="40" height="96" rx="20" fill="${C.pink}" transform="rotate(12 -76 30)"/><rect x="56" y="-10" width="40" height="96" rx="20" fill="${C.pink}" transform="rotate(-12 76 30)"/><circle cx="0" cy="-88" r="72" fill="#E8B58A"/><path d="M-74,-92 Q-70,-172 0,-172 Q70,-172 74,-92 Q40,-128 -10,-124 Q-50,-120 -74,-92 Z" fill="#2A1A2E"/><circle cx="-25" cy="-82" r="8" fill="#2A1A00"/><circle cx="25" cy="-82" r="8" fill="#2A1A00"/><path d="M-22,-52 Q0,-34 22,-52" fill="none" stroke="#2A1A00" stroke-width="6" stroke-linecap="round"/>`;
    let w = put(500, 440, Math.min(1, pop(T, 0.4, 1)), child);
    w += shown(T, 1300, 200, W('c4-01', 0, 'dose') - 0.2, end + 1, `${pillBox(860, 130, C.mint)}${txt(0, 22, 'Dose calculator', 66, C.mint, 800, 'Lexend')}`);
    w += shown(T, 1300, 430, ru, end + 1, `${pillBox(860, 250, C.amber)}${txt(0, -46, 'Our example medicine', 46, C.lilac, 700, 'Lexend')}${T > ten ? put(-190, 52, Math.min(1.05, pop(T, ten, 0.9)), chip('10 mg')) : ''}${T > ev ? txt(-70, 70, 'for every kg', 54, '#FFFFFF', 800, 'Lexend', 'start') : ''}`);
    return w;
  }, { first: true });

  // ---------- c4-02 .. 06: the short function ----------
  scene('Sh', 'c4-02', (T, end) => {
    const a = A('c4-02', 0), tk = A('c4-02', 1), rt = W('c4-02', 1, 'returns'), c1 = A('c4-03', 0), r1 = A('c4-03', 1), p1 = A('c4-03', 2), ok = A('c4-03', 3), m = A('c4-04', 0), mi = W('c4-04', 0, 'minus') - 0.1, gu = A('c4-04', 1), p2 = A('c4-05', 0), un = A('c4-05', 1), ne = A('c4-05', 2), os = A('c4-05', 3), t3 = A('c4-06', 0), p3 = A('c4-06', 1), lf = A('c4-06', 2), nv = W('c4-06', 2, 'never') - 0.2, py = 230;
    const kg = T < mi ? 20 : T < t3 ? -20 : 60, call = T < mi ? cut('print(find_dose(20))', seg(T, c1, c1 + 1.2)) : `print(find_dose(${kg}))`;
    const lines = [cut('def find_dose(kg):', seg(T, a + 0.4, a + 1.4)), cut('    return kg * 10', seg(T, tk + 0.4, rt + 1.2)), '', call];
    const RN = [[r1, p1, 1e6 * 0 + mi - 0.5, 20], [gu + 1.4, p2, t3 - 0.3, -20], [t3 + 0.9, p3 + 0.2, end + 1, 60]], ri = T < mi ? 0 : T < t3 ? 1 : 2, [s, p] = RN[ri];
    const st = [[s, 3], [s + 0.3, 0], [s + 0.6, 1], [p - 0.1, 3]], out = String(kg * 10);
    let w = desk(T, a - 0.6, { px: PX, ps: SC, title: 'dose.py', lines, bar: T > s ? bars(T, st) : null, barK: env(T, s, RN[ri][2], 0.15, 0.3), press: press(T, s), hi: [{ line: 3, a: 16, b: 16 + String(kg).length, col: C.amber, k: env(T, ri === 1 ? mi : t3, ri === 1 ? s : s, 0.2, 0.3) * (ri ? 1 : 0) }], rows: [{ s: out, k: seg(T, p, p + 0.3) * (T < RN[ri][2] ? 1 : 0) }] }, 1, py);
    const tb = Math.min(s + 1.0, p - 0.3), ts = ri === 1 ? mi : ri === 0 ? c1 + 0.4 : t3 + 0.2;
    let ch = ''; if (T < RN[ri][2] + 0.2) ch = T < tb ? go(T, [[ts, X0], [s + 0.9, BX - 60, 0.8]], `${kg} kg`, C.amber) : go(T, [[tb, BX + 60], [Math.max(p, tb + 0.6), XO - 20, 0.6]], `${out} mg`, ri === 0 ? C.mint : T > p ? RED : C.amber);
    w += road(T, tk, { chip: ch, box: env(T, s + 0.9, s + 1.7, 0.2, 0.3), sum: T > s + 1.0 && T < RN[ri][2] ? `${kg}*10` : 'kg * 10' });
    const oy = 498;
    w += ri === 0 ? (T > ok ? outBadge(T, ok, true, oy) : '') : ri === 1 ? (T > un ? outBadge(T, un, false, oy) : '') : (T > lf ? outBadge(T, nv + 0.4, false, oy) : '');
    w += cap(T, PX, 640, gu, p2 - 0.1, 'Make a guess', C.amber, 56) + cap(T, 1340, 640, un, ne - 0.1, 'No dose can be less than zero', RED, 48) + cap(T, 1340, 640, ne, os - 0.1, 'No error message', C.lilac, 50) + cap(T, 1340, 640, os, t3 - 0.1, 'Python only does the sum', C.cyan, 50);
    w += shown(T, 1340, 660, lf, end + 1, `<g transform="rotate(-2)"><rect x="-372" y="-62" width="760" height="140" rx="14" fill="#05041A" opacity="0.35"/><rect x="-380" y="-70" width="760" height="140" rx="14" fill="#FFFDF6"/><rect x="-380" y="-70" width="760" height="34" rx="14" fill="${C.pink}"/>${txt(-350, -44, 'LEAFLET', 26, '#2A0018', 800, 'Lexend', 'start')}${txt(0, 34, 'Never more than 400 mg', 52, '#2B2470', 800, 'Lexend', 'middle', seg(T, nv, nv + 0.3))}</g>`);
    return w + TAG(T, a, lf - 0.1);
  });

  // ---------- c4-07 .. 15: the guards ----------
  const F = ['def find_dose(kg):', '    if kg <= 0:', '        return 0', '    dose = kg * 10', '    if dose > 400:', '        dose = 400', '    return dose', ''];
  const py = 318;
  scene('Gu', 'c4-07', (T, end) => {
    const a = A('c4-07', 0), ns = A('c4-07', 1), so = A('c4-07', 2), tw = W('c4-07', 2, 'two') - 0.1, g1 = A('c4-08', 0), l2 = A('c4-08', 2), l3 = A('c4-08', 3), e0 = A('c4-09', 0), e1 = A('c4-09', 1), su = A('c4-10', 0), nm = A('c4-10', 1), g2 = A('c4-11', 0), ck = A('c4-11', 1), ab = A('c4-11', 2), br = W('c4-11', 2, 'brings') - 0.1, rt = A('c4-11', 3);
    const r1 = A('c4-12', 0), r1b = A('c4-12', 1), r1c = A('c4-12', 2), r2 = A('c4-13', 0), r2b = A('c4-13', 1), r2c = A('c4-13', 2), r2d = A('c4-13', 3), gu = A('c4-13', 4), r3 = A('c4-14', 0), r3b = A('c4-14', 1), r4 = A('c4-15', 0), r4b = A('c4-15', 1), r4c = A('c4-15', 2);
    const ty = [a - 9, l2, l3, nm - 0.6, ab, br, rt], du = [0.1, 0.9, 0.8, 1.2, 1.0, 1.0, 0.9];
    const kg = T < r2 - 0.1 ? -20 : T < r4 - 0.1 ? 60 : 20;
    const lines = F.map((s, i) => (i < 7 ? cut(s, seg(T, ty[i], ty[i] + du[i])) : '')).concat(cut(`print(find_dose(${kg}))`, seg(T, r1 - 0.4, r1 + 0.6)));
    const run = kg === -20 ? r1 + 0.9 : kg === 60 ? r2 + 1.0 : r4 + 0.7;
    const st = kg === -20 ? [[run, 8], [run + 0.3, 0], [r1b - 0.1, 1], [r1b + 0.9, 2], [r1c, 8]] : kg === 60 ? [[run, 8], [run + 0.3, 0], [r2b - 0.1, 1], [r2c, 3], [r2d, 4], [r3 - 0.1, 5], [r3b + 0.5, 6], [r3b + 1.3, 8]] : [[run, 8], [run + 0.25, 0], [r4b, 1], [r4b + 0.5, 3], [r4b + 1.0, 4], [r4b + 1.5, 6], [r4c, 8]];
    const dk = env(T, e1, su, 0.3, 0.3), d1 = kg === -20 && T > r1b ? env(T, r1b + 0.9, r2 - 0.2, 0.3, 0.2) : 0, dm = Math.max(dk, d1);
    const O = kg === -20 ? ['0', r1c] : kg === 60 ? ['400', r3 + 0.3] : ['200', r4c + 0.6];
    let w = desk(T, a - 1.4, { px: PX, ps: SC, title: 'dose.py', lines: lines.map((s, i) => (dk > 0 && i >= 3 && i <= 6 && !s ? '' : s)), bar: T > run ? bars(T, st) : null, barK: env(T, run, end + 1, 0.15, 0.3), press: press(T, run), dim: [0, 0, 0, dm, dm, dm, dm, 0, 0].map((d) => d * 1.0), hi: [{ line: 2, a: 8, b: 14, col: C.amber, k: env(T, e0, su, 0.2, 0.3) }], rows: [{ s: O[0], k: seg(T, O[1], O[1] + 0.3) }] }, 1, py);
    const kA = pop(T, tw, 1), kB = pop(T, tw + 0.35, 1);
    let s1 = 0, s2 = 0; if (T > r1b && T < r2 - 0.2) s1 = 2; if (T > r2b && T < r2d) s1 = 1; if (T > r2d + 0.2 && T < r3b + 0.3) s2 = 2; if (T > r3b + 0.3 && T < r4 - 0.2) s2 = 1; if (T > r4b && T < end + 1) s1 = 1; if (T > r4b + 0.9 && T < end + 1) s2 = 1;
    const mover = T > e1 && T < su ? 0 : 0;
    // the chips go behind the box
    let ch = '';
    if (kg === -20 && T > r1 && T < r2 - 0.1) {
      if (T < r1c) ch += go(T, [[r1 + 0.2, X0 - 10], [r1b + 0.1, G1 - 110, 0.7]], '-20 kg', T > r1b ? RED : C.amber);
      else ch += T < r1c + 0.9 ? K.fly(G1 - 60, Y, XO - 20, Y, seg(T, r1c, r1c + 0.9), chip('0', C.mint), 330) : put(XO - 20, Y, 1, chip('0', C.mint));
    } else if (kg === 60 && T > r2) {
      if (T < r2c + 0.5) ch += go(T, [[r2 + 0.2, X0 - 10], [r2b + 0.2, G1 - 100, 0.6], [r2c + 0.4, BX - 40, 0.9]], '60 kg', C.amber);
      else ch += go(T, [[r2c + 0.5, BX + 40], [r2d, G2 - 80, 0.7], [r3b + 1.4, XO - 10, 1.0]], T > r3 ? '400' : '600', T > r3 ? C.mint : C.amber);
    } else if (kg === 20 && T > r4) {
      if (T < r4b + 0.95) ch += go(T, [[r4 + 0.2, X0 - 10], [r4b + 0.85, BX - 40, 1.0]], '20 kg', C.amber);
      else ch += go(T, [[r4b + 0.95, BX + 40], [r4c + 0.3, XO - 10, 1.1]], '200', C.mint);
    }
    w += road(T, a - 1.2, { chip: ch, g1: T > tw ? kA : 0, g2: T > tw + 0.35 ? kB : 0, s1, s2, l1: T > l2 ? pop(T, l2, 0.9) : 0, l2: T > ck ? pop(T, ck, 0.9) : 0, box: Math.max(env(T, su, g2, 0.2, 0.3), env(T, r2c - 0.1, r2d, 0.2, 0.3)), sum: kg === 60 && T > r2c && T < r4 ? '60*10' : kg === 20 && T > r4b + 0.7 ? '20*10' : 'kg * 10' });
    // spotlight on the guard being described
    [[G1, g1, e0, C.cyan], [G2, g2, r1 - 0.4, C.pink]].forEach(([x, t0, t1, col]) => { const k = env(T, t0, t1, 0.3, 0.3); if (k > 0) w += `<circle cx="${x}" cy="${Y - 164}" r="${f(140 + 5 * Math.sin(T * 5))}" fill="none" stroke="${col}" stroke-width="7" opacity="${k.toFixed(3)}"/>`; });
    const CY = 680;
    w += cap(T, 1340, CY, ns, so - 0.1, 'Correct sum, unsafe answer', RED, 48) + cap(T, 1340, CY, g1 + 0.2, l2 - 0.1, 'Guard 1 checks what comes in', C.cyan, 48) + cap(T, 1340, CY, l2 + 0.2, e0 - 0.1, 'zero or less: return 0', C.cyan, 48) + cap(T, 1340, CY, e0 + 0.1, su - 0.1, 'return ends the function', C.amber, 50) + cap(T, 1340, CY, su, g2 - 0.1, 'the sum', C.lilac, 50) + cap(T, 1340, CY, g2 + 0.2, ab - 0.1, 'Guard 2 checks the answer', C.pink, 48) + cap(T, 1340, CY, ab, r1 - 0.5, 'above the limit: down to 400', C.pink, 48);
    w += cap(T, 1340, CY, r1b, r1c - 0.1, 'Stopped at the door', RED, 50) + cap(T, 1340, CY, gu, r3 - 0.1, 'Make a guess', C.amber, 56) + cap(T, 1340, CY, r3b, r4 - 0.2, 'Down to the limit', C.pink, 50) + cap(T, 1340, CY, r4b + 0.2, end + 1, 'Both guards let it pass', C.mint, 50);
    return w;
  });

  // ---------- c4-16: why inside ----------
  scene('In', 'c4-16', (T, end) => {
    const a = A('c4-16', 0), ev = A('c4-16', 1), no = A('c4-16', 2), P = [['Label printer', C.amber], ['Phone app', C.cyan], ['Ward list', C.pink]];
    let w = put(1390, 350, Math.min(1, pop(T, a - 0.2, 1)), `${pillBox(640, 420, C.mint)}${txt(0, -140, 'find_dose(kg)', 58, C.mint, 800, MONO)}`) + put(1240, 400, Math.min(1, pop(T, a + 0.3, 1)) * 0.95, guard(T, C.cyan, 1, 1)) + put(1520, 400, Math.min(1, pop(T, a + 0.5, 1)) * 0.95, guard(T, C.pink, 1, 2));
    P.forEach(([s, col], i) => { const t0 = ev - 0.1 + i * 0.4, y = 180 + i * 170; w += shown(T, 430, y, t0, end + 1, `${pillBox(520, 118, col)}${txt(0, 20, s, 54, col, 800, 'Lexend')}`) + arrow(710, y, 1040, 350 + (i - 1) * 90, col, seg(T, t0 + 0.3, t0 + 0.7)); });
    return w + cap(T, 960, 690, no, end + 1, 'Safe for everyone who calls it', C.mint, 54);
  });

  // ---------- c4-17: exam note ----------
  scene('Ex', 'c4-17', (T) => K.examNote(T, 'safety checks in a function', [['1  Input', 'refuse impossible values', A('c4-17', 1)], ['2  Sum', 'work out the answer', A('c4-17', 2)], ['3  Result', 'keep it inside the limit', A('c4-17', 3)], ['return in an if', 'ends the function early', A('c4-17', 4)]], A('c4-17', 0) - 0.2, { x: -120 }));

  // ---------- c4-18: your turn (no answer shown) ----------
  scene('Yt', 'c4-18', (T, end) => {
    const s0 = A('c4-18', 0), a = A('c4-18', 1), fo = A('c4-18', 2), q = A('c4-18', 3);
    let w = K.yourTurn(T, s0 - 0.1) + `<g transform="translate(-380 40)">${road(T, a - 0.2, { g1: pop(T, a, 1), g2: pop(T, a + 0.3, 1), l1: 0, l2: 0, sum: '? ? ?' })}${go(T, [[a + 0.4, X0 - 10], [fo + 1.4, G1 - 100, 1.2]], '? kg', C.amber)}</g>`;
    return w + cap(T, 960, 700, q, end + 1, 'Where does it stop, and what comes back?', C.pink, 50);
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['2-6/c4'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); add(A('c4-01', 1), 'pop', 0.35); for (const [b, i] of [['c4-02', 0], ['c4-02', 1], ['c4-03', 0], ['c4-08', 2], ['c4-08', 3], ['c4-10', 1], ['c4-11', 2], ['c4-11', 3]]) add(A(b, i) + 0.3, 'key', 0.35);
    add(A('c4-03', 1), 'tap', 0.4); add(A('c4-03', 3), 'chime', 0.35); add(A('c4-05', 0), 'low', 0.35); add(W('c4-06', 2, 'never'), 'low', 0.3);
    add(W('c4-07', 2, 'two') - 0.1, 'pop', 0.35); add(W('c4-07', 2, 'two') + 0.25, 'pop', 0.35); add(A('c4-08', 0), 'pop', 0.3); add(A('c4-11', 0), 'pop', 0.3);
    add(A('c4-12', 1), 'low', 0.35); add(A('c4-12', 2), 'whoosh', 0.3, 0.8); add(A('c4-13', 1), 'pop', 0.3); add(A('c4-14', 0), 'pop', 0.4); add(A('c4-14', 1) + 1.3, 'chime', 0.35); add(A('c4-15', 1), 'pop', 0.3); add(A('c4-15', 1) + 0.9, 'pop', 0.3); add(A('c4-15', 2) + 0.5, 'chime', 0.35);
    for (let i = 0; i < 3; i++) add(A('c4-16', 1) + i * 0.4, 'pop', 0.25); add(A('c4-17', 0), 'paper', 0.35, 0.5); add(A('c4-18', 0), 'chime', 0.4);
    return o;
  } };
})();
