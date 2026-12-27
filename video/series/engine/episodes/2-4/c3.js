// Chapter 2.4 film "The while loop, and how it stops" (bite c3). Raj fills 100 ml bottles from a can of cough syrup.
// The level in the can is the condition: when it falls below 100 ml the loop ends; when it never falls, the loop never ends.
(function () {
  const K = E.kit, { shots, scene } = K.film();
  const { A, W, seg, env, f, C, RED, MONO, pop, put, txt, shown, cap, cut, press, pillBox, desk, newWordBlock, rajPill, colX, lineY, ease, bigTick, cross, arrow, PXL, PS } = K;
  const SY = '#FF7A59', SYL = '#FFB199';
  // ---------- art ----------
  // the can: ml 0..500, o.show writes the amount, o.line draws the 100 ml mark
  function can(T, ml, o = {}) {
    const H = 320, h = H * ml / 500, top = 170 - h, w = 4 * Math.sin(T * 2.2);
    return `<ellipse cx="0" cy="206" rx="190" ry="16" fill="#05041A" opacity="0.4"/><rect x="-150" y="-190" width="300" height="390" rx="34" fill="#E9EEF8" stroke="#A9B6CF" stroke-width="6"/><rect x="-60" y="-226" width="120" height="44" rx="10" fill="#A9B6CF"/><clipPath id="cn${o.id || 0}"><rect x="-126" y="-150" width="252" height="${H}" rx="18"/></clipPath><rect x="-126" y="-150" width="252" height="${H}" rx="18" fill="#2B2470"/><g clip-path="url(#cn${o.id || 0})"><path d="M-140,${f(top + w)} Q-70,${f(top - 10 - w)} 0,${f(top)} T140,${f(top - w)} V190 H-140 Z" fill="${SY}"/><path d="M-140,${f(top + w)} Q-70,${f(top - 10 - w)} 0,${f(top)} T140,${f(top - w)}" fill="none" stroke="${SYL}" stroke-width="8"/></g>${o.line ? `<path d="M-126,106 H126" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="14 10"/>${txt(-112, 96, '100', 30, '#FFFFFF', 800, MONO, 'start')}` : ''}<path d="M150,140 h46 v34 h-26 v-10 h-20 z" fill="#8592AE"/><rect x="160" y="112" width="18" height="30" rx="6" fill="#8592AE"/>${o.show ? put(0, -20, o.show, `<rect x="-112" y="-46" width="224" height="88" rx="22" fill="#14113F" opacity="0.92"/>${txt(0, 18, Math.round(ml) + ' ml', 52, '#FFFFFF', 800, MONO)}`) : ''}`;
  }
  const bottle = (k = 1) => `${k >= 0.999 ? '<rect x="-24" y="-92" width="48" height="26" rx="7" fill="#FFFDF6"/>' : ''}<rect x="-16" y="-68" width="32" height="18" fill="#C9D3E6"/><rect x="-42" y="-52" width="84" height="120" rx="16" fill="#C9D3E6" opacity="0.35"/><clipPath id="bt${f(k)}"><rect x="-42" y="${f(68 - 112 * k)}" width="84" height="${f(112 * k + 1)}"/></clipPath><rect x="-42" y="-52" width="84" height="120" rx="16" fill="${SY}" clip-path="url(#bt${f(k)})"/><rect x="-42" y="-52" width="84" height="120" rx="16" fill="none" stroke="#FFFFFF" stroke-width="5"/><rect x="-30" y="-10" width="60" height="44" rx="6" fill="#FFFDF6"/>${txt(0, 22, '100', 28, '#2B2470', 800, MONO)}`;
  // the question card with its answer. ans: '', '?', 'True', 'False'
  const ask = (ans, k = 1) => { const col = ans === 'True' ? C.mint : ans === 'False' ? RED : C.amber; return `${pillBox(780, 112, C.cyan)}${txt(-350, 20, 'syrup >= 100 ?', 54, C.cyan, 800, MONO, 'start')}${ans ? put(270, 0, k, `<rect x="-96" y="-38" width="192" height="76" rx="38" fill="${col}"/>${txt(0, 17, ans, 46, '#0F1B2A', 800, 'Lexend')}`) : ''}`; };
  const stand = (w, y0, y1) => `<rect x="${-w / 2}" y="${y0}" width="${w}" height="${y1 - y0}" rx="10" fill="#8A5A2B"/><rect x="${-w / 2 - 14}" y="${y0}" width="${w + 28}" height="20" rx="8" fill="#A9713A"/>`;
  const stream = (x, y0, y1, k) => (k > 0 ? `<path d="M${x},${y0} V${f(y0 + (y1 - y0) * k)}" stroke="${SY}" stroke-width="14" stroke-linecap="round"/>` : '');

  // ---------- c3-01, 02: the can ----------
  scene('Ca', 'c3-01', (T, end) => {
    const b1 = A('c3-01', 1), b2 = A('c3-01', 2), q = A('c3-02', 0), no = A('c3-02', 1), ru = A('c3-02', 3), nx = W('c3-02', 3, 'fills');
    const fk = ease(seg(T, b1 + 0.4, b1 + 2.2)), mv = ease(seg(T, b2 - 0.2, b2 + 0.7)), f2 = ease(seg(T, nx, nx + 1.6));
    let w = put(960, 632, 1, K.plank(1660)) + put(420, 0, 1, stand(250, 480, 632)) + put(420, 285, Math.min(1, pop(T, 0.3, 1)), can(T, 500 - 45 * fk - 45 * f2, { id: 1 }));
    [[fk, b1, 0], [f2, nx, 1]].forEach(([k, t0, i]) => {
      if (T < t0 - 0.5) return;
      w += k > 0 && k < 1 ? stream(603, 456, 600 - 90 * k, 1) : '';
      w += put(i ? 603 : 603 + 190 * mv, 562, Math.min(1, pop(T, t0 - 0.5, 0.9)), bottle(k));
    });
    w += cap(T, 1250, 340, b2 + 0.1, q - 0.1, 'each bottle: 100 ml', C.mint, 54) + cap(T, 1330, 110, q, end + 1, 'How many bottles?', C.amber, 56);
    w += shown(T, 1680, 540, no - 0.1, end + 1, rajPill) + shown(T, 1330, 300, ru - 0.1, end + 1, `${pillBox(900, 210, C.cyan)}${txt(-410, -18, 'While there is enough,', 56, C.cyan, 800, 'Lexend', 'start')}${txt(-410, 60, 'fill the next bottle', 56, '#FFFFFF', 800, 'Lexend', 'start')}`);
    return w;
  }, { first: true });

  // ---------- c3-03, 04: the idea ----------
  scene('Wh', 'c3-03', (T, end) => {
    const nw = W('c3-03', 1, 'while') - 0.4, a = A('c3-04', 0), t1 = A('c3-04', 1), bl = W('c3-04', 1, 'runs') - 0.1, bk = A('c3-04', 2), fa = A('c3-04', 3), st = W('c3-04', 3, 'stops') - 0.2;
    const up = ease(seg(T, a - 0.6, a)), node = (x, y, w0, s, col, tin, lit = 0) => put(x, y, Math.min(1.05, pop(T, tin, 0.9)), `<rect x="${-w0 / 2 + 8}" y="-52" width="${w0}" height="120" rx="32" fill="#05041A" opacity="0.35"/><rect x="${-w0 / 2}" y="-60" width="${w0}" height="120" rx="32" fill="${E.mix('#14113F', col, lit)}" stroke="${col}" stroke-width="6"/>${txt(0, 20, s, 56, lit > 0.5 ? '#0F1B2A' : col, 800, 'Lexend')}`);
    let w = '';
    const o = 1 - seg(T, a - 0.5, a - 0.1);
    if (o > 0) w += `<g opacity="${o.toFixed(3)}">${put(960, 180, 1, `${pillBox(1100, 130, C.cyan)}${txt(0, 20, 'While there is enough, fill the next bottle', 50, '#FFFFFF', 800, 'Lexend')}`)}<g transform="translate(0 40)">${newWordBlock(T, 'WHILE LOOP', ['repeats while the answer is True'], nw, end + 1, 960)}</g></g>`;
    if (T > a - 0.1) {
      w += '<g transform="translate(0 70)">';
      const round = 1.7, lp = T > bk + 0.9 ? ((T - bk - 0.9) % round) / round : 0, qx = 620, bx = 1330;
      const q2 = env(T, bk + 0.6, bk + 1.4, 0.2, 0.4);
      w += node(qx, 250, 560, 'Ask the question', C.cyan, a, 0.25 * q2) + arrow(qx + 290, 230, bx - 215, 230, C.mint, seg(T, t1, t1 + 0.4)) + (T > t1 ? txt(985, 200, 'True', 44, C.mint, 800, 'Lexend') : '') + node(bx, 250, 410, 'Run the block', C.mint, bl, env(T, bl, bk, 0.2, 0.3));
      const bkK = seg(T, bk - 0.1, bk + 0.8);
      if (bkK > 0) w += `<path d="M${bx},186 C${bx},60 ${qx},60 ${qx},170" fill="none" stroke="${C.amber}" stroke-width="10" stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="${f(900 * (1 - bkK))}"/>` + (bkK > 0.95 ? `<path d="M${qx - 24},146 L${qx},176 L${qx + 24},146" fill="none" stroke="${C.amber}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>` : '') + shown(T, 975, 64, bk + 0.4, end + 1, txt(0, 0, 'again', 46, C.amber, 800, 'Lexend'));
      w += arrow(qx, 324, qx, 470, RED, seg(T, fa, fa + 0.4)) + (T > fa ? txt(qx + 30, 412, 'False', 44, RED, 800, 'Lexend', 'start') : '') + (T > st - 0.4 ? node(qx, 540, 300, 'Stop', RED, st, seg(T, st, st + 0.4)) : '') + '</g>';
    }
    return w;
  });

  // ---------- c3-05 .. 11: write it, run it ----------
  const L = ['syrup = 450', 'bottles = 0', 'while syrup >= 100:', '    syrup -= 100', '    bottles += 1', 'print(bottles)'];
  const py = 285, BX = (i) => 1794 - i * 116;
  const counter = (n, lit = 0, col = C.mint) => `${pillBox(420, 100, col)}<rect x="-210" y="-50" width="420" height="100" rx="28" fill="${col}" opacity="${(0.4 * lit).toFixed(3)}"/>${txt(-180, 16, 'bottles', 44, col, 800, MONO, 'start')}${txt(180, 22, String(n), 64, '#FFFFFF', 800, MONO, 'end')}`;
  const backArrow = (k, op = 1) => { if (k <= 0 || op <= 0) return ''; const x = PXL + PS * colX(17.5), y1 = py + PS * (lineY(6, 4) - 13), y0 = py + PS * (lineY(6, 2) - 13) + 6, xe = PXL + PS * colX(19.6); return `<g opacity="${op.toFixed(3)}"><path d="M${f(x)},${f(y1)} C${f(x + 110)},${f(y1)} ${f(xe + 90)},${f(y0)} ${f(xe + 14)},${f(y0)}" fill="none" stroke="${C.amber}" stroke-width="8" stroke-linecap="round" stroke-dasharray="330" stroke-dashoffset="${f(330 * (1 - E.clamp(k)))}"/>${k > 0.95 ? `<path d="M${f(xe + 34)},${f(y0 - 18)} L${f(xe + 10)},${f(y0)} L${f(xe + 34)},${f(y0 + 18)}" fill="none" stroke="${C.amber}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>` : ''}</g>`; };
  scene('Lo', 'c3-05', (T, end) => {
    const l1 = A('c3-05', 1), l2 = A('c3-05', 2), l3 = A('c3-06', 1), qk = A('c3-06', 2), l4 = A('c3-07', 0) + 0.4, l5 = A('c3-07', 1), l6 = A('c3-07', 2) + 0.3;
    const run = A('c3-08', 0), q1 = A('c3-08', 1), y1 = A('c3-08', 2), f1 = A('c3-08', 3) + 0.2, b2 = A('c3-09', 0), y2 = A('c3-09', 1), f2 = A('c3-09', 2) + 0.1, look = A('c3-10', 0), gu = A('c3-10', 2), no = A('c3-11', 0), fa = A('c3-11', 2), pr = A('c3-11', 3);
    const F = [f1, f2, f2 + 1.3, f2 + 2.6];
    const lines = [cut(L[0], seg(T, l1, l1 + 0.8)), cut(L[1], seg(T, l2, l2 + 0.8)), cut(L[2], seg(T, l3, l3 + 1.0)), cut(L[3], seg(T, l4, l4 + 0.8)), cut(L[4], seg(T, l5, l5 + 0.8)), cut(L[5], seg(T, l6, l6 + 0.8))];
    const steps = [[run, 0], [run + 0.35, 1], [q1 - 0.1, 2]]; F.forEach((t0) => steps.push([t0, 3], [t0 + 0.5, 4], [t0 + 0.95, 2])); steps.push([pr, 5]);
    let bar = 0; for (let i = 1; i < steps.length; i++) bar += (steps[i][1] - steps[i - 1][1]) * ease(seg(T, steps[i][0], steps[i][0] + 0.25));
    let w = desk(T, A('c3-05', 0) - 0.5, { title: 'filling.py', lines, bar: T > run ? bar : null, barK: env(T, run, end + 1, 0.15, 0.4), press: press(T, run), rows: [{ s: '4', k: seg(T, W('c3-11', 3, 'prints'), W('c3-11', 3, 'prints') + 0.3) }] }, 1, py);
    w += backArrow(seg(T, b2, b2 + 0.6), 1 - seg(T, f2 - 0.1, f2 + 0.2));
    let ml = 450, n = 0; F.forEach((t0) => { ml -= 100 * ease(seg(T, t0 + 0.1, t0 + 0.8)); if (T > t0 + 0.75) n++; });
    const lit = F.reduce((v, t0) => Math.max(v, env(T, t0 + 0.75, t0 + 1.0, 0.08, 0.35)), 0);
    w += shown(T, 1180, 0, l1 - 0.1, end + 1, stand(216, 512, 632)) + shown(T, 1180, 350, l1 - 0.1, end + 1, '<g transform="scale(0.8)">' + can(T, ml, { id: 2, show: Math.min(1, pop(T, l1 + 0.5, 0.9)), line: T > l3 + 0.6 }) + '</g>');
    w += put(1435, 632, 1, `<g opacity="${seg(T, l1 - 0.1, l1 + 0.3).toFixed(3)}">${K.plank(840)}</g>`) + shown(T, 1610, 300, l2, end + 1, counter(n, lit));
    if (T > l3) w += '';
    F.forEach((t0, i) => { const k = ease(seg(T, t0 + 0.1, t0 + 0.8)); if (T > t0 - 0.1) w += (k > 0 && k < 1 ? stream(1327, 488, 600 - 90 * k, 1) : '') + put(1327 + (BX(i) - 1327) * ease(seg(T, t0 + 0.85, t0 + 1.25)), 562, Math.min(1, pop(T, t0 - 0.1, 0.4)), bottle(k)); });
    const ans = T < y1 ? '' : T < f1 + 0.95 ? 'True' : T < y2 ? '' : T < F[3] + 0.95 ? 'True' : T < gu ? '' : T < no ? '?' : 'False', t0 = T < y2 ? y1 : T < gu ? y2 : T < no ? gu : no;
    w += shown(T, 1410, 110, l3 + 0.8, end + 1, ask(ans, Math.min(1.08, pop(T, t0, 0.8))));
    w += cap(T, PXL, 748, qk, A('c3-07', 0) - 0.1, 'asked before every round', C.cyan, 46) + cap(T, PXL, 748, gu, no - 0.1, 'Make a guess', C.amber, 56) + cap(T, PXL, 748, fa, pr - 0.2, 'The loop stops', RED, 50);
    if (T > look) w += `<ellipse cx="1180" cy="334" rx="${f(112 + 5 * Math.sin(T * 6))}" ry="${f(56 + 4 * Math.sin(T * 6))}" fill="none" stroke="${C.amber}" stroke-width="7" opacity="${env(T, W('c3-10', 1, 'fifty') - 0.2, gu + 0.4, 0.2, 0.3).toFixed(3)}"/>`;
    return w;
  });

  // ---------- c3-12 .. 14: the loop that never stops ----------
  scene('In', 'c3-12', (T, end) => {
    const a = A('c3-12', 0), fo = A('c3-12', 1), ln = A('c3-12', 2), gone = A('c3-13', 0) - 0.5, run = A('c3-13', 0), full = A('c3-13', 1), alw = A('c3-13', 2), nw = W('c3-14', 0, 'infinite') - 0.4, ne = A('c3-14', 1), no = A('c3-14', 2);
    const g = seg(T, gone - 0.5, gone), x0 = PXL + PS * (colX(4) - 14), y = py + PS * (lineY(6, 3) - 48), wd = PS * (12 * 42 * 0.602 + 28), h = PS * 68;
    const n = T > run + 0.8 ? Math.floor((T - run - 0.8) * 2.2 + Math.max(0, T - full) * 9) + 1 : 0, ph = ((T - run) * 2.6) % 1, bar = T > run ? (T < full ? 2 + 2 * (ph < 0.5 ? 0 : 1) : 2 + 2 * (((T - run) * 6) % 1 < 0.5 ? 0 : 1)) : null;
    let w = desk(T, a - 1.4, { title: 'filling.py', lines: [L[0], L[1], L[2], g < 1 ? L[3] : '', L[4], L[5]], bar, barK: seg(T, run, run + 0.2), press: press(T, run), dim: [0, 0, 0, g, 0, T > alw ? 0.6 : 0], rows: [] }, 1, py);
    const mk = env(T, fo, end + 1, 0.3, 0.3);
    w += `<rect x="${f(x0)}" y="${f(y)}" width="${f(wd)}" height="${f(h)}" rx="14" fill="${RED}" fill-opacity="${(0.12 * mk).toFixed(3)}" stroke="${RED}" stroke-width="5" stroke-dasharray="${g > 0.5 ? '14 10' : 'none'}" opacity="${mk.toFixed(3)}"/>` + (g > 0.6 ? txt(x0 + wd / 2, y + h / 2 + 12, 'missing line', 34, '#FF9F9F', 700, 'Lexend', 'middle', g) : '');
    w += shown(T, 1180, 0, a - 1.2, end + 1, stand(216, 512, 632)) + shown(T, 1180, 350, a - 1.2, end + 1, '<g transform="scale(0.8)">' + can(T, 450, { id: 3, show: 1, line: true }) + '</g>') + shown(T, 1610, 300, a - 1.2, end + 1, counter(n, T > run + 0.8 ? 0.25 + 0.2 * Math.sin(T * 14) : 0, T > full ? RED : C.mint));
    w += shown(T, 1410, 110, a - 1.0, end + 1, ask(T > run + 0.3 ? 'True' : '', T > alw ? 1 + 0.06 * Math.sin(T * 9) : Math.min(1.08, pop(T, run + 0.3, 0.8))));
    w += put(1435, 632, 1, `<g opacity="${seg(T, a - 1.2, a - 0.8).toFixed(3)}">${K.plank(840)}</g>`);
    if (n > 0) { const sp = T < full ? 0 : (T - full) * 260; w += `<clipPath id="inf"><rect x="1296" y="440" width="560" height="196"/></clipPath><g clip-path="url(#inf)">${Array.from({ length: 7 }, (_, i) => (i < n || T > full ? put(1240 + (((6 - i) * 116 + sp) % 812), 562, 1, bottle(1)) : '')).join('')}</g>`; }
    w += cap(T, 1180, 735, full, alw - 0.1, 'still 450 ml', RED, 50) + cap(T, PXL, 748, alw + 0.2, nw - 0.1, 'round and round', RED, 50);
    if (T > nw) w += put(PXL, 750, Math.min(1, pop(T, nw, 0.9)), `${pillBox(620, 116, RED)}${txt(0, 22, 'INFINITE LOOP', 60, '#FF9F9F', 800)}`);
    w += cap(T, 1410, 740, ne, no - 0.1, 'No error message', '#E0E4FF', 50) + cap(T, 1410, 740, no, end + 1, 'No output. It looks stuck.', '#E0E4FF', 50);
    return w;
  });

  // ---------- c3-15, 16: how to stop it ----------
  scene('St', 'c3-15', (T, end) => {
    const p = A('c3-15', 1), kc = A('c3-15', 2), pc = W('c3-15', 2, 'press'), sf = A('c3-15', 3), a = A('c3-16', 0), q = A('c3-16', 1), he = A('c3-16', 2), o = 1 - seg(T, a - 0.4, a);
    const key = (s, k, w0) => `<rect x="${-w0 / 2}" y="${f(-62 + 14 * k)}" width="${w0}" height="136" rx="24" fill="#8592AE"/><rect x="${-w0 / 2}" y="${f(-76 + 14 * k)}" width="${w0}" height="128" rx="24" fill="#F4F7FD"/>${txt(0, 8 + 14 * k, s, 60, '#2B2470', 800, 'Lexend')}`;
    let w = '';
    if (o > 0) w += `<g opacity="${o.toFixed(3)}">${shown(T, 500, 330, p - 0.2, end + 1, `${pillBox(620, 420, RED)}<rect x="-190" y="-110" width="380" height="150" rx="36" fill="${E.mix(RED, '#FFFFFF', 0.25 * press(T, p + 1))}"/><rect x="-150" y="-65" width="60" height="60" rx="10" fill="#2A0000"/>${txt(40, -14, 'Stop', 72, '#2A0000', 800, 'Lexend')}${txt(0, 134, 'in your IDE', 48, '#E0E4FF', 700, 'Lexend')}`)}${shown(T, 1370, 330, kc - 0.2, end + 1, `${pillBox(760, 420, C.cyan)}${put(-150, -30, 1, key('Ctrl', env(T, kc + 0.6, end, 0.2, 0.2), 250))}${txt(26, -10, '+', 70, C.cyan, 800)}${put(170, -30, 1, key('C', env(T, pc, pc + 0.7, 0.12, 0.2), 170))}${txt(0, 134, 'in a terminal', 48, '#E0E4FF', 700, 'Lexend')}`)}${cap(T, 960, 680, sf, end + 1, 'Your computer is safe', C.mint, 54)}</g>`;
    if (T > a - 0.3) {
      const row = (y, s, col, tin, sh, tag) => shown(T, 960, y, tin, end + 1, `${pillBox(1240, 130, col)}<rect x="${f(-570 + sh * 60 * 0.602 - 10)}" y="-42" width="${f(5 * 60 * 0.602 + 20)}" height="84" rx="14" fill="${C.amber}" opacity="${(0.35 * seg(T, he, he + 0.4)).toFixed(3)}"/><text x="-570" y="20" font-family="${MONO}" font-weight="700" font-size="60" xml:space="preserve">${K.spans(s)}</text>${txt(570, 18, tag, 48, col, 800, 'Lexend', 'end')}`);
      w += cap(T, 960, 130, a - 0.1, end + 1, 'Which line changes the condition?', C.amber, 60) + row(340, 'while syrup >= 100:', C.cyan, q + 0.2, 6, 'the condition') + row(510, '    syrup -= 100', C.mint, he - 0.1, 4, 'changes it');
    }
    return w;
  });

  // ---------- c3-17: exam note ----------
  scene('Ex', 'c3-17', (T) => K.examNote(T, 'the while loop', [['while loop', 'repeats while it is True', A('c3-17', 1)], ['Inside', 'change the condition', A('c3-17', 2)], ['No change', 'infinite loop', A('c3-17', 3)]], A('c3-17', 0) - 0.2, { x: -40 }));

  // ---------- c3-18: your turn (no answer shown) ----------
  scene('Yt', 'c3-18', (T, end) => {
    const s0 = A('c3-18', 0), fi = A('c3-18', 1), ch = A('c3-18', 2), q = A('c3-18', 3);
    const box = (x, y, w0, s, col, tin, o = 1) => shown(T, x, y, tin, end + 1, `<g opacity="${o}">${pillBox(w0, 112, col)}${txt(-w0 / 2 + 40, 20, s, 54, col, 800, MONO, 'start')}</g>`);
    let w = K.yourTurn(T, s0 - 0.1) + box(660, 300, 720, 'while  ? ? ?', C.cyan, fi - 0.2);
    w += shown(T, 750, 440, ch - 0.1, end + 1, `<rect x="-330" y="-54" width="660" height="108" rx="26" fill="${C.amber}" fill-opacity="0.1" stroke="${C.amber}" stroke-width="6" stroke-dasharray="18 14"/>${txt(0, 18, 'the line that changes it', 48, C.amber, 700, 'Lexend')}`);
    w += put(1380, 370, Math.min(1, pop(T, q, 0.9)), `<circle r="120" fill="#14113F" stroke="${C.pink}" stroke-width="8"/>${txt(0, 52, '?', 150, C.pink, 800)}`) + cap(T, 960, 690, q + 0.2, end + 1, 'What will happen if it is missing?', C.pink, 54);
    return w;
  }, { last: true });

  E.EPISODES = E.EPISODES || {};
  E.EPISODES['2-4/c3'] = { shots, music: 'bright', sfx() {
    const o = [], add = (t, name, gain, dur) => o.push(dur ? { t, name, gain, dur } : { t, name, gain });
    add(0.3, 'bell', 0.35); add(A('c3-01', 1) + 0.4, 'whoosh', 0.2, 1.4); add(A('c3-02', 0), 'pop', 0.3); add(W('c3-03', 1, 'while') - 0.4, 'title', 0.35);
    add(A('c3-04', 1), 'pop', 0.3); add(A('c3-04', 2), 'whoosh', 0.25, 0.6); add(A('c3-04', 3), 'pop', 0.3);
    for (const [b, i] of [['c3-05', 1], ['c3-05', 2], ['c3-06', 1], ['c3-07', 0], ['c3-07', 1], ['c3-07', 2]]) add(A(b, i) + 0.2, 'key', 0.35);
    add(A('c3-08', 0), 'tap', 0.4); const F = [A('c3-08', 3) + 0.2, A('c3-09', 2) + 0.1, A('c3-09', 2) + 1.4, A('c3-09', 2) + 2.7]; F.forEach((t) => add(t + 0.75, 'pop', 0.35));
    add(A('c3-11', 0), 'low', 0.35); add(W('c3-11', 3, 'prints'), 'chime', 0.4);
    add(A('c3-12', 1), 'pop', 0.3); add(A('c3-13', 0), 'tap', 0.4); for (let i = 0; i < 12; i++) add(A('c3-13', 1) + i * 0.4, 'tick', 0.18); add(W('c3-14', 0, 'infinite') - 0.4, 'title', 0.3);
    add(A('c3-15', 1) + 0.9, 'tap', 0.4); add(W('c3-15', 2, 'press'), 'key', 0.4); add(A('c3-15', 3), 'chime', 0.3); add(A('c3-16', 2), 'pop', 0.3); add(A('c3-17', 0), 'paper', 0.35, 0.5); add(A('c3-18', 0), 'chime', 0.4);
    return o;
  } };
})();
