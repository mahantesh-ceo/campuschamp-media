// Chapter 2.3 film "The for loop: adding up, one round at a time" (bite c4). A delivery of four boxes at Campus Pharmacy.
// The boxes pass one by one, and a trace table fills round by round while the amber bar walks through the code.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, MONO, pop, put, txt, shown, cap, cut, press, desk, newWordBlock, rajPill, colX, lineY, ease, pillBox, bigTick, qTag, PXL, PS } = K;
  const N = [12, 8, 20, 5], SUM = [12, 20, 40, 45];
  const crate = (n, glow = 0, dim = 0) => `<g opacity="${(1 - 0.6 * dim).toFixed(3)}"><rect x="-88" y="-68" width="184" height="152" rx="12" fill="#05041A" opacity="0.35"/><rect x="-92" y="-76" width="184" height="152" rx="12" fill="#D99A5B" stroke="${glow > 0 ? C.amber : '#A8723A'}" stroke-width="${f(5 + 5 * glow)}"/><path d="M-92,-40 H92" stroke="#B97F45" stroke-width="5"/><rect x="-22" y="-76" width="44" height="36" fill="#EBC492"/><rect x="-60" y="-22" width="120" height="80" rx="10" fill="#FFFDF6"/>${txt(0, 38, String(n), 62, '#2B2470', 800, MONO)}</g>`;
  const counter = (v, lit = 0, w = 560) => `<rect x="${-w / 2 + 8}" y="-88" width="${w}" height="196" rx="30" fill="#05041A" opacity="0.35"/><rect x="${-w / 2}" y="-100" width="${w}" height="196" rx="30" fill="${E.mix('#14113F', '#2B5A4E', lit)}" stroke="${C.mint}" stroke-width="6"/>${txt(-w / 2 + 34, -44, 'total', 40, C.mint, 800, MONO, 'start')}${txt(0, 62, String(v), 120, '#FFFFFF', 800, MONO)}`;
  const belt = (T, x0, x1, y) => `<rect x="${x0}" y="${y}" width="${x1 - x0}" height="40" rx="20" fill="#3A347F" stroke="#8B87F5" stroke-width="4"/>${Array.from({ length: Math.floor((x1 - x0) / 80) }, (_, i) => `<circle cx="${x0 + 40 + i * 80}" cy="${y + 20}" r="9" fill="#8B87F5"/>`).join('')}`;

  // ---------- the trace table. rows: [round, n, total, k, lit] ----------
  const CX = [1120, 1400, 1690], RY = (i) => 92 + i * 70;
  function table(rows, o = {}) {
    const n = o.n || 5, H = 26 + (n + 1) * 70;
    let s = put(1410, RY(0) - 48 + H / 2, 1, `<rect x="-402" y="${-H / 2 + 12}" width="820" height="${H}" rx="26" fill="#05041A" opacity="0.35"/><rect x="-410" y="${-H / 2}" width="820" height="${H}" rx="26" fill="#14113F" stroke="${C.lilac}" stroke-width="4"/>`);
    ['round', 'n', 'total'].forEach((h, i) => { s += txt(CX[i], RY(0) + 12, h, 42, [C.lilac, C.amber, C.mint][i], 800, i ? MONO : 'Lexend'); });
    rows.forEach(([a, b, c, k, lit], i) => {
      const y = RY(i + 1); if (k <= 0) return;
      s += `<g opacity="${E.clamp(k).toFixed(3)}">${lit > 0 ? `<rect x="1016" y="${y - 33}" width="788" height="66" rx="16" fill="${C.amber}" opacity="${(0.22 * E.clamp(lit)).toFixed(3)}"/>` : ''}<path d="M1030,${y - 35} H1790" stroke="#4A44A8" stroke-width="3"/>${txt(CX[0], y + 14, a, 42, '#E0E4FF', 700, 'Lexend')}${txt(CX[1], y + 16, b, 48, b === '?' ? '#FFFFFF' : C.amber, 800, MONO)}${txt(CX[2], y + 16, c, 50, c === '?' ? '#FFFFFF' : C.mint, 800, MONO)}</g>`;
    });
    return s;
  }
  const BX = (i) => 1090 + i * 212, BYY = 640;
  // the four boxes under the table; act: index of the box being read (or -1), actK, done count
  const row4 = (T, act, k, done, tin) => N.map((n, i) => { const on = i === act ? k : 0; return shown(T, BX(i), BYY - 26 * on, tin + i * 0.15, 1e6, put(0, 0, 0.86, crate(n, on, i < done && !on ? 1 : 0)) + (on > 0 ? `<g opacity="${on.toFixed(3)}"><circle cx="70" cy="-78" r="32" fill="${C.amber}"/>${txt(70, -64, 'n', 44, '#2A1A00', 800, MONO)}</g>` : '')); }).join('');
  const L = ['boxes = [12, 8, 20, 5]', 'total = 0', 'for n in boxes:', '    total += n', 'print(total)'];
  // the arrow that takes Python back to the top of the loop
  const back = (py, k, op = 1) => { if (k <= 0) return ''; const x = PXL + PS * colX(17), y1 = py + PS * (lineY(5, 3) - 13), y0 = py + PS * (lineY(5, 2) - 13); return `<g opacity="${op.toFixed(3)}"><path d="M${f(x)},${f(y1)} C${f(x + 100)},${f(y1)} ${f(x + 100)},${f(y0)} ${f(x + 20)},${f(y0)}" fill="none" stroke="${C.amber}" stroke-width="8" stroke-linecap="round" stroke-dasharray="260" stroke-dashoffset="${f(260 * (1 - E.clamp(k)))}"/>${k > 0.9 ? `<path d="M${f(x + 40)},${f(y0 - 18)} L${f(x + 16)},${f(y0)} L${f(x + 40)},${f(y0 + 18)}" fill="none" stroke="${C.amber}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>` : ''}</g>`; };

  // ---------- c4-01 .. 04: the delivery ----------
  scene('De', 'c4-01', (T, end) => {
    const q = A('c4-02', 1), many = A('c4-02', 3), a3 = A('c4-03', 0), t3 = A('c4-03', 1), ad = A('c4-03', 2), nx = A('c4-03', 3), ag = W('c4-03', 3, 'again'), a4 = A('c4-04', 0), nw = W('c4-04', 0, 'loop') - 0.4;
    let w = belt(T, -60, 1980, 660);
    // two boxes move under the counter in beat 3
    const shift = 330 * (ease(seg(T, t3, t3 + 0.9)) + ease(seg(T, nx, nx + 0.9)));
    const inn = (i) => 900 * (1 - ease(seg(T, 0.3 + i * 0.35, 1.5 + i * 0.35)));
    const op = 1 - seg(T, a4 - 0.3, a4);
    N.forEach((n, i) => { const x = 460 + i * 330 + inn(i) - (T > t3 ? shift - 0 : 0) + (T > a3 ? 330 * ease(seg(T, a3 - 0.2, a3 + 0.5)) : 0); if (x > -150) w += put(x, 584, 1, crate(n, 0)); });
    const cc = T < t3 + 0.2 ? '' : '';
    if (op > 0) {
      const v = T < q ? null : T < a3 ? '?' : T < ad + 0.6 ? 0 : T < nx + 1.4 ? 12 : 20, lit = env(T, ad + 0.6, ad + 1.0, 0.1, 0.4) + env(T, nx + 1.4, nx + 1.8, 0.1, 0.4);
      if (v !== null) w += `<g opacity="${op.toFixed(3)}">${put(460, 300, Math.min(1.05, pop(T, q, 0.9)), counter(v, lit))}</g>`;
      w += cc;
    }
    // each number flies up to the counter
    [[ad, 12], [nx + 0.9, 8]].forEach(([t0, n]) => { w += K.fly(460, 590, 460, 330, seg(T, t0, t0 + 0.6), txt(0, 20, '+' + n, 70, C.amber, 800, MONO), 0); });
    w += shown(T, 1380, 230, W('c4-02', 0, 'raj') - 0.2, many, rajPill) + cap(T, 1330, 260, many + 0.2, a3 - 0.1, 'A busy day: 100 boxes', C.pink, 52);
    [['1  Take a box', t3, C.cyan], ['2  Add its number', ad, C.mint], ['3  Do it again', nx + 0.6, C.amber]].forEach(([s, t0, col], i) => { w += shown(T, 1380, 130 + i * 130, t0, a4 - 0.1, `${pillBox(660, 108, col)}${txt(-280, 18, s, 52, col, 800, 'Lexend', 'start').replace('<text', '<text xml:space="preserve"')}`); });
    w += newWordBlock(T, 'LOOP', ['the same steps, again and again'], nw, end + 1, 960).replace(/^/, '<g transform="translate(0 -170)">') + '</g>';
    return w;
  }, { first: true });

  // ---------- c4-05 .. 14: write it, then walk through it ----------
  scene('Lo', 'c4-05', (T, end) => {
    const l1 = A('c4-05', 1), l2 = A('c4-06', 0), bf = A('c4-06', 1), l3 = A('c4-07', 1), rd = A('c4-07', 2), l4 = A('c4-08', 1), l5 = A('c4-08', 2), py = 270;
    const S0 = A('c4-09', 0), n1 = A('c4-09', 1), t1 = A('c4-09', 2), b2 = A('c4-10', 0), n2 = A('c4-10', 1), t2 = A('c4-10', 2), b3 = A('c4-11', 0), n3 = A('c4-11', 1), t3 = A('c4-12', 0), n4 = A('c4-12', 1), t4 = A('c4-12', 2), b5 = t4 + 1.6, e0 = A('c4-13', 0), e1 = A('c4-13', 1), it = A('c4-14', 0), run = S0 - 0.1;
    const lines = [cut(L[0], seg(T, l1 - 0.1, l1 + 1.4)), cut(L[1], seg(T, l2, l2 + 0.7)), cut(L[2], seg(T, l3 + 0.5, l3 + 1.6)), cut(L[3], seg(T, l4, l4 + 0.8)), cut(L[4], seg(T, l5 + 0.4, l5 + 1.2))];
    const steps = [[run, 0], [run + 0.5, 1], [n1 - 0.1, 2], [t1 - 0.1, 3], [b2 + 0.4, 2], [t2 - 0.1, 3], [b3 + 0.4, 2], [t3 - 0.2, 3], [n4 - 0.3, 2], [t4 - 0.1, 3], [e0, 2], [e1, 4]];
    let bar = null; if (T > run) { bar = 0; for (let i = 1; i < steps.length; i++) bar += (steps[i][1] - steps[i - 1][1]) * ease(seg(T, steps[i][0], steps[i][0] + 0.3)); }
    let w = desk(T, A('c4-05', 0) - 0.5, { title: 'delivery.py', lines, bar, barK: env(T, run, it, 0.15, 0.4), press: press(T, run),
      hi: [{ line: 0, a: 8, b: 9, col: C.pink, k: env(T, l1 + 1.6, l2, 0.2, 0.3) }, { line: 0, a: 21, b: 22, col: C.pink, k: env(T, l1 + 1.6, l2, 0.2, 0.3) }, { line: 2, a: 4, b: 5, col: C.amber, k: env(T, W('c4-08', 0, 'n') - 0.2, l4, 0.2, 0.3) }],
      rows: [{ s: '45', k: seg(T, W('c4-13', 1, 'prints') - 0.1, W('c4-13', 1, 'prints') + 0.3) }] }, 1, py);
    w += cap(T, PXL, 720, bf, l3 - 0.3, 'Before the loop: only once', C.mint, 46) + cap(T, PXL, 720, rd, A('c4-08', 0) - 0.1, 'for each number in boxes', C.cyan, 46);
    [[b2, n2 - 0.1], [b3, n3 - 0.1], [n4 - 0.7, n4 + 0.4]].forEach(([a, b]) => { w += back(py, seg(T, a, a + 0.5), 1 - seg(T, b, b + 0.3)); });
    // which box, which row
    const act = T < n1 ? -1 : T < n2 - 0.1 ? 0 : T < n3 - 0.1 ? 1 : T < n4 - 0.1 ? 2 : T < e0 ? 3 : -1, st = [n1, n2, n3, n4][act] ?? 0, done = T < n1 ? 0 : act < 0 ? 4 : act;
    if (T < A('c4-08', 0) - 0.2 || T >= A('c4-08', 0) - 0.2) w += row4(T, act, act < 0 ? 0 : seg(T, st - 0.1, st + 0.3), done, l1 + 0.1);
    const rowK = [n1, n2, n3, n4], totK = [t1, t2, t3, t4], tb = l2 - 0.2, lit4 = env(T, W('c4-14', 1, 'four') - 0.2, end + 1, 0.3, 0.3);
    const rows = [['start', '', T > l2 + 0.7 ? '0' : '', T > l2 + 0.6 ? 1 : 0, env(T, bf, l3, 0.3, 0.3)]];
    N.forEach((n, i) => rows.push([String(i + 1), String(n), T > totK[i] + 0.5 ? String(SUM[i]) : i === 2 && T > A('c4-11', 2) ? '?' : '', seg(T, rowK[i], rowK[i] + 0.3), Math.max(env(T, rowK[i], [n2, n3, n4, e0][i], 0.2, 0.3), T > it ? seg(T, W('c4-14', 1, 'four') + i * 0.15, W('c4-14', 1, 'four') + i * 0.15 + 0.2) : 0)]));
    if (T > tb) w += `<g opacity="${seg(T, tb, tb + 0.4).toFixed(3)}">${table(rows)}</g>`;
    N.forEach((n, i) => { w += K.fly(BX(i), BYY, CX[1], RY(i + 2), seg(T, rowK[i] - 0.35, rowK[i] + 0.15), txt(0, 16, String(n), 60, C.amber, 800, MONO), 0); });
    w += cap(T, PXL, 720, A('c4-11', 2), t3 - 0.1, 'Make a guess', C.amber, 56);
    w += cap(T, PXL, 720, e0 + 0.2, e1 - 0.1, 'No more boxes', C.lilac, 50);
    w += cap(T, PXL, 720, W('c4-14', 0, 'iteration') - 0.2, end + 1, 'iteration = one round', C.amber, 50) + (T > it ? put(120, 645, Math.min(1, pop(T, W('c4-14', 0, 'iteration') - 0.3, 0.9)) * 0.8, '') : '');
    return w;
  });

  // ---------- c4-15, 16: inside or outside ----------
  scene('In', 'c4-15', (T, end) => {
    const a = A('c4-15', 0), e = A('c4-15', 1), pu = A('c4-15', 3), sl = W('c4-15', 3, 'push') - 0.1, q = A('c4-16', 0), r2 = A('c4-16', 1), run = r2 - 0.2, k = ease(seg(T, sl, sl + 0.8)), py = 260;
    const lines = k >= 1 ? [...L.slice(0, 4), '    print(total)'] : L, four = T > sl;
    const o4 = SUM.map((v, i) => ({ s: String(v), k: seg(T, run + 0.8 + i * 0.7, run + 1.0 + i * 0.7) }));
    const rr = (T - run - 0.5) / 0.7, bar = T > run ? (rr < 0 ? 2 : rr < 4 ? 2 + 2 * E.clamp((rr % 1) * 1.6) : 2) : null;
    let w = desk(T, a - 1.4, { title: 'delivery.py', lines, bar, barK: env(T, run, run + 4.2, 0.15, 0.4), press: press(T, run), dim: [0, 0, 0, 0, k > 0 && k < 1 ? 1.42 : 0], hi: [{ line: 4, a: k >= 1 ? 4 : 0, b: k >= 1 ? 16 : 12, col: C.amber, k: k > 0 && k < 1 ? 0 : env(T, a + 0.3, run, 0.3, 0.3) }], rows: four ? o4 : [{ s: '45', k: 1 }] }, four ? 4 : 1, py);
    if (k > 0 && k < 1) w += `<g transform="translate(${f(PXL + PS * k * 4 * 42 * 0.602)} ${py}) scale(${PS})"><text x="${f(colX(0))}" y="${f(lineY(5, 4))}" font-family="${MONO}" font-weight="600" font-size="42">${K.spans('print(total)')}</text></g>`;
    const cardR = (y, s, t, col, tin, on) => shown(T, 1410, y, tin, end + 1, `<g opacity="${(0.4 + 0.6 * on).toFixed(3)}">${pillBox(780, 190, col)}${txt(-340, -16, s, 52, col, 800, 'Lexend', 'start')}${txt(-340, 56, t, 44, '#E0E4FF', 700, 'Lexend', 'start')}</g>`);
    const on = seg(T, sl + 0.4, sl + 0.9);
    w += cardR(230, 'At the left edge', 'after the loop: runs once', C.mint, e, 1 - 0.8 * on) + cardR(470, '4 spaces in', 'in the loop: runs every round', C.amber, q - 0.1, 1);
    w += cap(T, 1410, 470, pu, q - 0.2, 'What if we push it in?', C.amber, 54) + cap(T, 1410, 660, A('c4-16', 2), end + 1, '4 rounds, 4 lines', C.cyan, 54);
    return w;
  });

  // ---------- c4-17: a hundred boxes ----------
  scene('Hu', 'c4-17', (T, end) => {
    const a = A('c4-17', 0), ch = A('c4-17', 1), sm = A('c4-17', 2);
    let w = belt(T, -100, 2020, 690);
    for (let i = 0; i < 13; i++) { const x = ((i * 190 + T * 110) % 2470) - 200; w += put(x, 628, 0.75, crate([14, 6, 30, 9, 12, 25, 8, 18, 10, 22, 7, 16, 11][i])); }
    w += shown(T, 960, 200, ch - 0.1, end + 1, `${pillBox(1300, 130, C.pink)}<text x="-600" y="20" font-family="${MONO}" font-weight="700" font-size="50" xml:space="preserve">${K.spans('boxes = [14, 6, 30, 9, ...]')}</text>`);
    w += shown(T, 960, 400, sm - 0.1, end + 1, `${pillBox(1300, 190, C.mint)}<text x="-600" y="-18" font-family="${MONO}" font-weight="700" font-size="50" xml:space="preserve">${K.spans('for n in boxes:')}</text><text x="-600" y="54" font-family="${MONO}" font-weight="700" font-size="50" xml:space="preserve">${K.spans('    total += n')}</text>${txt(600, 20, 'the same', 54, C.mint, 800, 'Lexend', 'end')}`) + shown(T, 1410, 200, ch + 0.4, end + 1, txt(150, 20, 'changed', 54, C.pink, 800, 'Lexend', 'end'));
    w += cap(T, 960, 300, a + 0.2, ch - 0.3, '100 boxes?', C.amber, 70);
    return w;
  });

  // ---------- c4-18: exam note ----------
  scene('Ex', 'c4-18', (T) => K.examNote(T, 'adding up with a for loop', [['Before the loop', 'total = 0', A('c4-18', 2)], ['Inside the loop', 'total += n', A('c4-18', 3)], ['After the loop', 'print(total)', A('c4-18', 4)]], A('c4-18', 0) - 0.2, { x: 40 }));

  // ---------- c4-19: your turn (no answer shown) ----------
  scene('Yt', 'c4-19', (T, end) => {
    const s0 = A('c4-19', 0), tb = A('c4-19', 2), wr = A('c4-19', 3), q = A('c4-19', 4);
    let w = K.yourTurn(T, s0 - 0.1);
    const k = seg(T, tb - 0.1, tb + 0.4);
    if (k > 0) w += `<g opacity="${k.toFixed(3)}" transform="translate(-450 180)">${table([1, 2, 3].map((i) => [String(i), T > wr ? '?' : '', T > wr + 0.6 ? '?' : '', seg(T, tb + 0.3 + i * 0.2, tb + 0.6 + i * 0.2), 0]), { n: 3 })}</g>`;
    w += cap(T, 960, 720, q, end + 1, 'What is the total at the end?', C.amber, 54);
    return w;
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['2-3/c4'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); for (let i = 0; i < 4; i++) add(1.4 + i * 0.35, 'tick', 0.25);
    add(A('c4-02', 1), 'pop', 0.3); add(A('c4-03', 2) + 0.6, 'pop', 0.35); add(A('c4-03', 3) + 1.4, 'pop', 0.35); add(W('c4-04', 0, 'loop') - 0.4, 'title', 0.35);
    for (const [b, i] of [['c4-05', 1], ['c4-06', 0], ['c4-07', 1], ['c4-08', 1], ['c4-08', 2]]) add(A(b, i) + 0.1, 'key', 0.35);
    add(A('c4-09', 0) - 0.1, 'tap', 0.4); for (const [b, i] of [['c4-09', 2], ['c4-10', 2], ['c4-12', 0], ['c4-12', 2]]) add(A(b, i) + 0.5, 'pop', 0.35);
    for (const [b, i] of [['c4-10', 0], ['c4-11', 0]]) add(A(b, i), 'whoosh', 0.25, 0.6);
    add(W('c4-13', 1, 'prints'), 'chime', 0.4); add(W('c4-14', 0, 'iteration') - 0.2, 'title', 0.3);
    add(W('c4-15', 3, 'push') - 0.1, 'whoosh', 0.3, 0.8); add(A('c4-16', 1) - 0.2, 'tap', 0.4); for (let i = 0; i < 4; i++) add(A('c4-16', 1) + 0.6 + i * 0.7, 'pop', 0.3);
    add(A('c4-17', 1), 'pop', 0.3); add(A('c4-17', 2), 'chime', 0.3); add(A('c4-18', 0), 'paper', 0.35, 0.5); add(A('c4-19', 0), 'chime', 0.4);
    return o;
  } };
})();
