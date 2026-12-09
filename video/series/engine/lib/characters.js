// Line by Line engine · characters. Parameterised from the approved "D · Signature" models.
// Every character: feet at (0,0), about 540 px tall at scale 1, light from the left, no outlines.
// Common options (all optional):
//   t      time (idle breathing and sway)      mouth  0..1 talk opening (use E.mouth(who, t))
//   blink  0..1 (use E.blink(t, seed))          look   [dx, dy] eye direction in px
//   expr   expression name, expr2 + ek to blend toward a second one (see E.EX)
//   tilt   head tilt in degrees                nod    head dip in px (a nod is a short dip)
//   arms   per-character pose name, or { L: {e, h}, R: {e, h} } joint positions (elbow, hand)
// (E is the engine namespace declared in core.js)

// ---------- faces ----------
E.EX = {
  smile: { curve: 9, w: 11 },
  neutral: { curve: 3, w: 10 },
  fade: { curve: -1, w: 10, browIn: 3, lid: 1 },
  worried: { curve: -4, w: 10, browIn: 5, browUp: 3 },
  grin: { curve: 12, w: 15, open: 0.6, teeth: 1, happy: 0.0, browUp: 3 },
  gasp: { curve: 0, w: 9, open: 0.85, round: 1, wide: 0.28, browUp: 10 },
  wince: { curve: -3, w: 14, open: 0.3, teeth: 1, lid: 5, browIn: 4 },
  smug: { curve: 7, w: 12, lid: 4.5, browUp: 4, skew: 4 },
  suppress: { curve: 1, w: 13, lid: 2, happy: 1, cheek: 1 },
  squint: { curve: 0, w: 9, lid: 5.5, browIn: -3 },
  focus: { curve: 0, w: 8, lid: 1.5, browIn: -2 },
  surprised: { curve: 2, w: 8, open: 0.35, round: 0.8, wide: 0.2, browUp: 8 },
  happy: { curve: 10, w: 12, happy: 1 },
  proud: { curve: 11, w: 12, lid: 1, browUp: 2 },
  amused: { curve: 7, w: 11, lid: 2, browUp: 2, skew: 2 },
};
const EXK = ['curve', 'w', 'open', 'round', 'wide', 'browUp', 'browIn', 'lid', 'teeth', 'happy', 'cheek', 'skew'];
E.expr = (o) => {
  const a = E.EX[o.expr || 'smile'] || E.EX.smile, b = o.expr2 ? E.EX[o.expr2] : null, k = b ? E.clamp(o.ek ?? 1) : 0, out = {};
  for (const key of EXK) out[key] = E.lerp(a[key] || 0, b ? (b[key] || 0) : (a[key] || 0), k);
  return out;
};
// p: { ex (eye half-spacing), ey, my (mouth y), browY, browCol, lipCol, s } + options o
E.face = (p, o) => {
  const x = E.expr(o), s = p.s || 1, bl = E.clamp(o.blink || 0), [lx, ly] = o.look || [0, 0];
  let out = '';
  // eyes
  const rx = 6.5 * s * (1 + x.wide), ryOpen = Math.max(1.2, (8.5 * (1 + x.wide) - x.lid) * s);
  const ry = Math.max(0.9, ryOpen * (1 - bl * 0.94));
  for (const sd of [-1, 1]) {
    const cx = sd * p.ex + lx, cy = p.ey + ly;
    if (x.happy > 0.5) out += `<path d="M${E.f(cx - 8 * s)},${E.f(cy + 2)} q${E.f(8 * s)},${E.f(-10 * s)} ${E.f(16 * s)},0" stroke="#1A1430" stroke-width="${E.f(4.5 * s)}" fill="none" stroke-linecap="round"/>`;
    else {
      out += `<ellipse cx="${E.f(cx)}" cy="${E.f(cy + (ryOpen - ry) * 0.6)}" rx="${E.f(rx)}" ry="${E.f(ry)}" fill="#1A1430"/>`;
      if (ry > 3) out += `<circle cx="${E.f(cx + 2 * s)}" cy="${E.f(cy - 3 * s + (ryOpen - ry) * 0.6)}" r="${E.f(2.2 * s)}" fill="#fff"/>`;
    }
  }
  // brows: outer end, a soft arch, inner end (browIn lifts the inner end: worry; negative: concentration)
  const by = p.browY - x.browUp;
  for (const sd of [-1, 1]) {
    const ox = sd * (p.ex + 10), ix = sd * (p.ex - 10), iy = by - x.browIn + (sd > 0 ? x.skew * -0.5 : 0);
    out += `<path d="M${E.f(ox)},${E.f(by + 1)} Q${E.f(sd * p.ex)},${E.f(by - 6)} ${E.f(ix)},${E.f(iy)}" stroke="${p.browCol}" stroke-width="${p.browW || 5}" stroke-linecap="round" fill="none"/>`;
  }
  // cheeks
  out += `<circle cx="${-p.ex - 14}" cy="${p.my - 8}" r="${9 + x.cheek * 3}" fill="#E36F7A" opacity="${0.26 + x.cheek * 0.2}"/><circle cx="${p.ex + 14}" cy="${p.my - 8}" r="${9 + x.cheek * 3}" fill="#E36F7A" opacity="${0.26 + x.cheek * 0.2}"/>`;
  // mouth: closed is a curved stroke; open is a filled lens whose opening follows speech
  const talk = E.clamp(o.mouth || 0), open = Math.max(x.open, talk * 0.9), w = x.w * s * (1 - talk * 0.12), my = p.my, sk = x.skew;
  if (open < 0.06) {
    out += `<path d="M${E.f(-w)},${E.f(my - x.curve * 0.15 + sk * 0.4)} Q0,${E.f(my + x.curve * 0.85)} ${E.f(w)},${E.f(my - x.curve * 0.15 - sk * 0.6)}" stroke="${p.lipCol}" stroke-width="${E.f(4.5 * s)}" fill="none" stroke-linecap="round"/>`;
  } else if (x.round > 0.5 && talk < x.open) {
    out += `<ellipse cx="0" cy="${E.f(my + 3)}" rx="${E.f(w * 0.7)}" ry="${E.f((5 + open * 9) * s)}" fill="#3A1620"/><ellipse cx="0" cy="${E.f(my + 3 + (3 + open * 5) * s)}" rx="${E.f(w * 0.4)}" ry="${E.f(3 * s)}" fill="#C4566A"/>`;
  } else {
    const h = (3 + open * 15) * s, cy0 = my - x.curve * 0.15, top = my + x.curve * 0.25 - h * 0.18, bot = my + x.curve * 0.6 + h;
    out += `<path d="M${E.f(-w)},${E.f(cy0)} Q0,${E.f(top - 2)} ${E.f(w)},${E.f(cy0)} Q0,${E.f(bot + 4)} ${E.f(-w)},${E.f(cy0)}Z" fill="#3A1620"/>`;
    if (x.teeth > 0.5) out += `<path d="M${E.f(-w * 0.8)},${E.f(cy0 + 1)} Q0,${E.f(top + 1)} ${E.f(w * 0.8)},${E.f(cy0 + 1)} L${E.f(w * 0.7)},${E.f(cy0 + 5)} Q0,${E.f(top + 7)} ${E.f(-w * 0.7)},${E.f(cy0 + 5)}Z" fill="#fff"/>`;
    if (h > 6) out += `<ellipse cx="0" cy="${E.f(bot - h * 0.18)}" rx="${E.f(w * 0.5)}" ry="${E.f(Math.min(5, h * 0.22))}" fill="#C4566A"/>`;
  }
  return out;
};
// idle: slow breathing (body scale about the feet) and a little head sway
const idle = (o, seed) => {
  const t = o.t || 0;
  return { br: 1 + 0.006 * Math.sin(t * 1.9 + seed), sway: (o.tilt || 0) + 1.2 * E.noise(t * 0.35, seed), nod: o.nod || 0 };
};
const headG = (inner, sway, nod, neckY = -404) => `<g transform="translate(0 ${E.f(nod)}) rotate(${E.f(sway)} 0 ${neckY})">${inner}</g>`;
const limb = (s, e, h, col, w1, w2) => E.cap(s[0], s[1], e[0], e[1], w1, col) + E.cap(e[0], e[1], h[0], h[1], w2, col);
const lerpP = (a, b, k) => [E.lerp(a[0], b[0], k), E.lerp(a[1], b[1], k)];
// blend two arm poses (joint positions), so gestures ease between named poses
E.armBlend = (A, B, k) => ({ L: { e: lerpP(A.L.e, B.L.e, k), h: lerpP(A.L.h, B.L.h, k) }, R: { e: lerpP(A.R.e, B.R.e, k), h: lerpP(A.R.h, B.R.h, k) } });
const pose = (lib, arms, from, k) => {
  const a = typeof arms === 'string' ? lib[arms] : arms || lib[Object.keys(lib)[0]];
  if (from === undefined) return a;
  const b = typeof from === 'string' ? lib[from] : from;
  return E.armBlend(b, a, k);
};

// ---------- Meera ----------
// arms: hold (notebook at chest) | write (notebook flat in her left hand, pencil hand moving) | point (right
// hand forward; set o.pointAt [x, y] for the fingertip) | type | gasp (hand to cheek) | phone | wave
// o.notebook: 'chest' | 'write' | 'none'   o.pencil: pencil offset along the page 0..1 (for writing)
E.MEERA_ARMS = {
  hold: { L: { e: [-86, -276], h: [-22, -246] }, R: { e: [84, -270], h: [24, -262] } },
  down: { L: { e: [-92, -262], h: [-84, -176] }, R: { e: [92, -262], h: [84, -176] } },
  write: { L: { e: [-96, -266], h: [-46, -236] }, R: { e: [98, -280], h: [40, -262] } },
  type: { L: { e: [-96, -270], h: [-54, -214] }, R: { e: [96, -270], h: [54, -214] } },
  gasp: { L: { e: [-104, -318], h: [-44, -404] }, R: { e: [84, -270], h: [24, -262] } },
  phone: { L: { e: [-92, -262], h: [-84, -176] }, R: { e: [96, -276], h: [44, -318] } },
  reach: { L: { e: [-86, -276], h: [-22, -246] }, R: { e: [126, -318], h: [196, -318] } },
  point: { L: { e: [-86, -276], h: [-22, -246] }, R: { e: [120, -300], h: [176, -290] } },
};
E.meera = (o = {}) => {
  const c = E.k.meera, cap = E.cap, I = idle(o, 1);
  const A = pose(E.MEERA_ARMS, o.arms || 'hold', o.armsFrom, o.armsK);
  if (o.pointAt) A.R.h = o.pointAt;
  const nb = o.notebook || (o.arms === 'hold' || !o.arms ? 'chest' : 'none');
  const plait = Array.from({ length: 12 }, (_, i) => `<ellipse cx="${-46 - i * 1.2 + (i % 2 ? 4 : -4)}" cy="${-424 + i * 16}" rx="${14 - i * 0.45}" ry="11" transform="rotate(${i % 2 ? 28 : -28} ${-46 - i * 1.2} ${-424 + i * 16})" fill="${c.hair}"/>`).join('');
  const head = `<g filter="url(#rs)"><circle cx="-58" cy="-458" r="13" fill="${c.skin}"/><circle cx="58" cy="-458" r="13" fill="${c.skin}"/><circle cx="0" cy="-462" r="60" fill="${c.skin}"/></g>
    <circle cx="-60" cy="-446" r="4.5" fill="${c.gold}"/><circle cx="60" cy="-446" r="4.5" fill="${c.gold}"/>
    <path d="M-62,-462 C-66,-536 66,-536 62,-462 C54,-494 26,-506 4,-494 C-18,-508 -52,-496 -62,-462Z" fill="${c.hair}"/>
    <path d="M-66,-512 L-40,-468" stroke="#FFC233" stroke-width="9" stroke-linecap="round"/><path d="M-40,-468 l4,8" stroke="#3A2A1A" stroke-width="5" stroke-linecap="round"/>
    <path d="M-4,-444 q4,4 8,0" stroke="#5E361F" stroke-width="3.5" fill="none" stroke-linecap="round"/>
    ${E.face({ ex: 20, ey: -458, my: -428, browY: -482, browCol: c.hair, lipCol: '#4A2616' }, o)}`;
  const notebookChest = `<g transform="rotate(-10 -10 -290)"><rect x="-66" y="-344" width="92" height="118" rx="10" fill="${c.notebook}"/><rect x="-66" y="-344" width="16" height="118" rx="6" fill="#16704A"/></g>`;
  const notebookWrite = `<g transform="rotate(-8 -40 -240)"><rect x="-104" y="-272" width="128" height="70" rx="8" fill="${c.notebook}"/><rect x="-96" y="-266" width="112" height="58" rx="5" fill="#F7F5EF"/>
    ${[0, 1, 2].map((i) => `<rect x="-88" y="${-256 + i * 16}" width="${E.f(30 + 60 * E.clamp((o.pencil || 0) * 3 - i))}" height="4" rx="2" fill="#5B5878" opacity="0.7"/>`).join('')}</g>`;
  const pencilAt = (h) => `<path d="M${h[0] - 4},${h[1] + 6} l-22,26" stroke="#FFC233" stroke-width="7" stroke-linecap="round"/><path d="M${h[0] - 26},${h[1] + 32} l-4,5" stroke="#3A2A1A" stroke-width="4" stroke-linecap="round"/>`;
  const phoneAt = (h) => `<g transform="rotate(-8 ${h[0]} ${h[1]})"><rect x="${h[0] - 22}" y="${h[1] - 56}" width="44" height="80" rx="8" fill="#20204A"/><rect x="${h[0] - 18}" y="${h[1] - 51}" width="36" height="68" rx="5" fill="#8EE8C8" opacity="0.9"/><circle cx="${h[0] + 12}" cy="${h[1] + 14}" r="4" fill="#3FA34D"/></g>`;
  return `<g class="meera" transform="scale(1 ${E.f(I.br * 1000) / 1000})">
  ${headG(`<path d="M-46,-500 C-90,-490 -96,-420 -66,-392 L-40,-420Z" fill="${c.hair}"/>`, I.sway, I.nod)}
  <g filter="url(#rs)">
    ${cap(-19, -150, -21, -22, 30, c.leggings)}${cap(19, -150, 21, -22, 30, c.leggings)}
    <rect x="-44" y="-22" width="40" height="20" rx="10" fill="${c.sandal}"/><rect x="6" y="-22" width="40" height="20" rx="10" fill="${c.sandal}"/>
    <path d="M-58,-372 L58,-372 L74,-138 Q74,-128 64,-128 L-64,-128 Q-74,-128 -74,-138Z" fill="${c.kurta}"/>
    <path d="M-12,-372 L-66,-372 Q-86,-366 -88,-340 L-100,-176 Q-100,-164 -88,-164 L-16,-164Z" fill="${c.coat}"/>
    <path d="M12,-372 L66,-372 Q86,-366 88,-340 L100,-176 Q100,-164 88,-164 L16,-164Z" fill="${c.coat}"/>
  </g>
  <path d="M-12,-372 L-34,-372 L-14,-318Z M12,-372 L34,-372 L14,-318Z" fill="#DCDAF5"/>
  <g filter="url(#rs)">
    <path d="M-62,-380 Q-40,-392 -22,-376 L-40,-200 Q-46,-188 -58,-196Z" fill="${c.dupatta}"/>
    <path d="M62,-380 Q40,-392 22,-376 L44,-214 Q50,-202 62,-210Z" fill="${c.dupatta}"/>
  </g>
  <path d="M-16,-372 L4,-300 M16,-372 L8,-300" stroke="${c.lanyard}" stroke-width="5" fill="none"/>
  <rect x="-10" y="-302" width="32" height="42" rx="6" fill="#fff"/><rect x="-10" y="-302" width="32" height="12" rx="5" fill="${c.lanyard}"/>
  <g filter="url(#rs)">
    ${limb([70, -356], A.R.e, A.R.h, c.coat, 34, 30)}
    ${nb === 'chest' ? notebookChest : ''}${nb === 'write' ? notebookWrite : ''}
    ${limb([-70, -356], A.L.e, A.L.h, c.coat, 34, 30)}
  </g>
  <g filter="url(#rss)"><circle cx="${A.R.h[0]}" cy="${A.R.h[1]}" r="15" fill="${c.skin}"/><circle cx="${A.L.h[0]}" cy="${A.L.h[1]}" r="15" fill="${c.skin}"/></g>
  ${o.arms === 'write' || o.pencilHand ? pencilAt(A.R.h) : ''}${o.arms === 'phone' ? phoneAt(A.R.h) : ''}
  ${plait}<path d="M-62,-232 L-50,-232 L-44,-214 L-66,-214Z" fill="${c.dupatta}"/><path d="M-62,-214 l-6,22 l8,-4 l4,6 l6,-6 l6,4 l-6,-22Z" fill="${c.hair}"/>
  <g filter="url(#rs)"><rect x="-13" y="-412" width="26" height="44" rx="10" fill="${c.skin}"/></g>
  ${headG(head, I.sway, I.nod)}
  ${o.arms === 'gasp' ? `<g filter="url(#rss)"><circle cx="${A.L.h[0]}" cy="${A.L.h[1]}" r="15" fill="${c.skin}"/></g>` : ''}
  </g>`;
};

// ---------- Leela ma'am ----------
// o.glasses: 0 = resting on their chain at her chest, 1 = on her nose (the "this matters" cue).
// While o.glasses is between 0 and 1 her left hand carries them (o.lifting = true makes the hand follow).
// arms: rest | counter (both hands on the counter top) | tap (right forefinger taps, o.tapK 0..1) |
//       tumbler (holds the steel tumbler; o.sip 0..1 raises it) | slate (holds the slate low) | nodTo (open palm)
E.LEELA_ARMS = {
  rest: { L: { e: [-90, -260], h: [-62, -188] }, R: { e: [92, -260], h: [64, -188] } },
  counter: { L: { e: [-104, -282], h: [-70, -300] }, R: { e: [104, -282], h: [70, -300] } },
  tap: { L: { e: [-104, -282], h: [-70, -300] }, R: { e: [118, -300], h: [150, -312] } },
  slide: { L: { e: [-104, -282], h: [-70, -300] }, R: { e: [140, -300], h: [214, -306] } },
  tumbler: { L: { e: [-104, -282], h: [-70, -300] }, R: { e: [104, -276], h: [60, -306] } },
  open: { L: { e: [-104, -282], h: [-70, -300] }, R: { e: [128, -316], h: [196, -350] } },
  openL: { L: { e: [-128, -316], h: [-196, -350] }, R: { e: [104, -282], h: [70, -300] } },
  slate: { L: { e: [-104, -282], h: [-64, -290] }, R: { e: [104, -282], h: [64, -290] } },
};
E.leela = (o = {}) => {
  const c = E.k.leela, cap = E.cap, I = idle(o, 2);
  const A = pose(E.LEELA_ARMS, o.arms || 'rest', o.armsFrom, o.armsK);
  const g = E.clamp(o.glasses ?? 0), gm = E.ease.io(g);
  // glasses: nose (0,-458) <-> chest (0,-318); they tip as they travel
  const gy = E.lerp(-318, -458, gm), grot = Math.sin(gm * Math.PI) * -10, gsc = E.lerp(0.92, 1, gm);
  const carrying = o.lifting && g > 0.02 && g < 0.98;
  if (carrying) { A.L.h = [-50, gy + 8]; A.L.e = [-118, E.lerp(-300, -340, gm)]; }
  // tumbler and sip
  const sip = E.clamp(o.sip || 0);
  if (o.arms === 'tumbler' && sip > 0) { A.R.h = lerpP(A.R.h, [26, -420], E.ease.io(sip)); A.R.e = lerpP(A.R.e, [110, -330], E.ease.io(sip)); }
  if (o.reachR) { const k = E.clamp(o.reachR.k ?? 1); A.R.h = lerpP(A.R.h, o.reachR.h, k); A.R.e = lerpP(A.R.e, o.reachR.e, k); }
  if (o.arms === 'tap') A.R.h = [150, -312 - 12 * Math.abs(Math.sin((o.tapK || 0) * Math.PI))];
  const chainPts = (x0, y0, x1, y1, sag) => Array.from({ length: 13 }, (_, i) => { const k = i / 12; return [E.lerp(x0, x1, k), E.lerp(y0, y1, k) + Math.sin(k * Math.PI) * sag]; });
  // chain runs from behind each ear to the glasses' outer corners
  const gx = 44 * gsc;
  const chain = [-1, 1].map((sd) => chainPts(sd * 50, -420, sd * gx, gy, E.lerp(30, 70, gm)).map(([x, y]) => `<circle cx="${E.f(x)}" cy="${E.f(y)}" r="3" fill="${c.chain}"/>`).join('')).join('');
  const glassesSvg = `<g transform="translate(0 ${E.f(gy + 458)}) rotate(${E.f(grot)} 0 -458) scale(${gsc}) " >
    <g fill="none" stroke="${c.frame}" stroke-width="5"><rect x="-44" y="-472" width="36" height="28" rx="10"/><rect x="8" y="-472" width="36" height="28" rx="10"/><path d="M-8,-462 q8,-6 16,0"/></g>
    <rect x="-44" y="-472" width="36" height="28" rx="10" fill="#fff" opacity="0.2"/><rect x="8" y="-472" width="36" height="28" rx="10" fill="#fff" opacity="0.2"/></g>`;
  const tumbler = (h) => `<g filter="url(#rss)"><path d="M${h[0] - 20},${h[1] - 46} L${h[0] + 20},${h[1] - 46} L${h[0] + 16},${h[1] + 14} L${h[0] - 16},${h[1] + 14}Z" fill="#C9CDE0"/></g><rect x="${h[0] - 14}" y="${h[1] - 42}" width="6" height="52" rx="3" fill="#fff" opacity="0.6"/>
    ${sip < 0.3 ? [0, 1].map((i) => `<path d="M${h[0] - 6 + i * 12},${h[1] - 54} q-6,-14 0,-26 q6,-12 0,-24" stroke="#fff" stroke-width="3" fill="none" opacity="${0.25 - 0.1 * i}"/>`).join('') : ''}`;
  const head = `<g filter="url(#rs)"><circle cx="-58" cy="-460" r="12" fill="${c.skin}"/><circle cx="58" cy="-460" r="12" fill="${c.skin}"/><circle cx="0" cy="-464" r="60" fill="${c.skin}"/></g>
    <path d="M-64,-470 C-72,-540 72,-540 64,-470 C56,-500 30,-512 0,-504 C-30,-512 -56,-500 -64,-470Z" fill="${c.hair}"/>
    <circle cx="64" cy="-446" r="26" fill="${c.hair}"/><path d="M56,-484 L94,-416" stroke="#FFC233" stroke-width="7" stroke-linecap="round"/>
    <path d="M-40,-440 q4,8 2,14 M40,-440 q-4,8 -2,14" stroke="#8A5638" stroke-width="2.5" fill="none" opacity="0.6"/>
    <path d="M-4,-444 q4,4 8,0" stroke="#7A4A2E" stroke-width="3.5" fill="none" stroke-linecap="round"/>
    ${E.face({ ex: 21, ey: -456, my: -430, browY: -482, browCol: '#9C98B0', lipCol: '#5A2E1A' }, { ...o, expr: o.expr || 'smile' })}
    ${gm > 0.5 ? chain + glassesSvg : ''}`;
  return `<g class="leela" transform="scale(1 ${E.f(I.br * 1000) / 1000})">
  <g filter="url(#rs)">
    <path d="M-62,-372 L62,-372 L86,-80 L-86,-80Z" fill="${c.saree}"/>
    <path d="M-8,-372 L-70,-372 Q-92,-366 -94,-336 L-106,-80 L-20,-80Z" fill="${c.coat}"/>
    <path d="M8,-372 L70,-372 Q92,-366 94,-336 L106,-80 L20,-80Z" fill="${c.coat}"/>
  </g>
  <path d="M-18,-372 L28,-372 L20,-200 L-14,-150Z" fill="${c.saree}"/><path d="M28,-372 L36,-372 L26,-196 L18,-200Z" fill="${c.border}"/>
  <rect x="34" y="-300" width="44" height="26" rx="5" fill="#fff"/><rect x="34" y="-300" width="44" height="8" rx="3" fill="${c.border}"/>
  <g filter="url(#rs)"><rect x="-13" y="-412" width="26" height="44" rx="10" fill="${c.skin}"/></g>
  ${headG(head, I.sway, I.nod)}
  ${gm <= 0.5 ? chain + glassesSvg : ''}
  <g filter="url(#rs)">${limb([74, -356], A.R.e, A.R.h, c.coat, 34, 30)}${limb([-74, -356], A.L.e, A.L.h, c.coat, 34, 30)}</g>
  <g filter="url(#rss)"><circle cx="${E.f(A.R.h[0])}" cy="${E.f(A.R.h[1])}" r="15" fill="${c.skin}"/><circle cx="${E.f(A.L.h[0])}" cy="${E.f(A.L.h[1])}" r="15" fill="${c.skin}"/></g>
  ${o.arms === 'tap' || o.arms === 'open' ? cap(A.R.h[0] + 6, A.R.h[1] + 2, A.R.h[0] + 22, A.R.h[1] + 4, 9, c.skin) : ''}
  ${o.arms === 'tumbler' ? tumbler([A.R.h[0] - 8, A.R.h[1] - 8]) : ''}
  </g>`;
};

// ---------- Raj ----------
// Upper body only (he works behind the billing desk). arms: calc (calculator raised in his left hand, right
// hand resting) | tap (right forefinger taps the register card at o.tapAt, o.tapK 0..1 per tap) | pat (palm on it)
E.raj = (o = {}) => {
  const c = E.k.raj, cap = E.cap, I = idle(o, 3);
  const chk = `<pattern id="rajchk" width="26" height="26" patternUnits="userSpaceOnUse"><rect width="26" height="26" fill="${c.shirt}"/><rect width="26" height="8" fill="${c.check}" opacity="0.55"/><rect width="8" height="26" fill="${c.check}" opacity="0.55"/></pattern>`;
  const [tx, ty] = o.tapAt || [150, -150];
  const tk = Math.abs(Math.sin((o.tapK || 0) * Math.PI));
  const hx = tx, hy = ty - (o.arms === 'tap' ? 26 * tk : 0);
  const shake = o.expr === 'suppress' ? Math.sin((o.t || 0) * 40) * 1.5 : 0;
  const head = `<g filter="url(#rs)"><circle cx="-62" cy="-460" r="13" fill="${c.skin}"/><circle cx="62" cy="-460" r="13" fill="${c.skin}"/><circle cx="0" cy="-462" r="64" fill="${c.skin}"/></g>
    <path d="M-60,-470 Q-56,-410 -30,-398 Q0,-386 30,-398 Q56,-410 60,-470 Q52,-440 30,-432 Q0,-440 -30,-432 Q-52,-440 -60,-470Z" fill="${c.beard}"/>
    <path d="M-20,-424 q20,-10 40,0 q-20,4 -40,0Z" fill="${c.beard}"/>
    <path d="M-64,-466 C-70,-540 70,-540 64,-466 C60,-500 40,-508 0,-506 C-40,-508 -60,-500 -64,-466Z" fill="${c.hair}"/>
    <path d="M-64,-470 q-2,-22 6,-34 l4,28Z M64,-470 q2,-22 -6,-34 l-4,28Z" fill="${c.grey}"/>
    ${E.face({ ex: 22, ey: -460, my: -412, browY: -488, browCol: c.hair, browW: 6, lipCol: '#F2E6EA' }, { ...o, expr: o.expr || 'neutral' })}
    <g fill="none" stroke="#E8EEFF" stroke-width="3" opacity="0.9"><rect x="-46" y="-474" width="40" height="28" rx="8"/><rect x="6" y="-474" width="40" height="28" rx="8"/><path d="M-6,-464 l12,0"/></g>`;
  const calc = o.arms === 'calc' || !o.arms;
  return `<g class="raj" transform="translate(${E.f(shake)} 0) scale(1 ${E.f(I.br * 1000) / 1000})"><defs>${chk}</defs>
  <g filter="url(#rs)">
    <path d="M-86,-372 L86,-372 Q112,-366 114,-330 L120,-60 L-120,-60 L-114,-330 Q-112,-366 -86,-372Z" fill="url(#rajchk)"/>
    ${cap(-100, -350, -128, -268, 52, 'url(#rajchk)')}
  </g>
  <path d="M-22,-372 L0,-336 L22,-372Z" fill="#E6EEFF"/><path d="M0,-336 L0,-100" stroke="#3A5AA8" stroke-width="3"/>
  <rect x="34" y="-320" width="44" height="40" rx="4" fill="${c.check}" opacity="0.7"/><rect x="48" y="-338" width="8" height="40" rx="3" fill="${c.pen}"/>
  <g filter="url(#rs)">${cap(-128, -268, calc ? -124 : -96, calc ? -196 : -150, 34, c.skin)}<rect x="-15" y="-414" width="30" height="46" rx="10" fill="${c.skin}"/></g>
  ${headG(head, I.sway, I.nod, -410)}
  ${calc ? `<g transform="rotate(-8 -124 -196)"><rect x="-162" y="-250" width="74" height="104" rx="12" fill="${c.calc}"/><rect x="-152" y="-240" width="54" height="24" rx="4" fill="${c.screen}"/>
  ${[0, 1, 2].map((r) => [0, 1, 2].map((q) => `<rect x="${-152 + q * 19}" y="${-208 + r * 18}" width="14" height="12" rx="3" fill="#6E6CA0"/>`).join('')).join('')}</g>
  <g filter="url(#rss)"><circle cx="-112" cy="-190" r="17" fill="${c.skin}"/></g>` : `<g filter="url(#rss)"><circle cx="-96" cy="-146" r="17" fill="${c.skin}"/></g>`}
  ${o.arms === 'tap' || o.arms === 'pat' ? `<g filter="url(#rs)">${cap(100, -350, 136, -268, 52, 'url(#rajchk)')}${cap(136, -268, hx, hy, 34, c.skin)}</g>
  <g filter="url(#rss)"><circle cx="${E.f(hx)}" cy="${E.f(hy)}" r="18" fill="${c.skin}"/>${o.arms === 'tap' ? cap(hx + 4, hy + 6, hx + 10, hy + 34, 11, c.skin) : cap(hx - 10, hy + 8, hx + 14, hy + 16, 16, c.skin)}</g>`
    : `<g filter="url(#rs)">${cap(100, -350, 120, -268, 52, 'url(#rajchk)')}${cap(120, -268, 96, -150, 34, c.skin)}</g><g filter="url(#rss)"><circle cx="96" cy="-146" r="17" fill="${c.skin}"/></g>`}
  </g>`;
};

// ---------- Kabir ----------
// o.walk: walk-cycle phase in steps (legs and arms swing), o.arms: 'phoneOut' holds his phone at arm's length
E.kabir = (o = {}) => {
  const c = E.k.kabir, cap = E.cap, I = idle(o, 4);
  const w = o.walk !== undefined ? Math.sin(o.walk * Math.PI) : 0, bob = o.walk !== undefined ? -Math.abs(Math.cos(o.walk * Math.PI)) * 6 : 0;
  const curls = Array.from({ length: 13 }, (_, i) => { const a = Math.PI * (1.02 + i / 12 * 0.96); return `<circle cx="${(Math.cos(a) * 56).toFixed(1)}" cy="${(-560 + Math.sin(a) * 50).toFixed(1)}" r="20" fill="${c.hair}"/>`; }).join('');
  const out = o.arms === 'phoneOut';
  const head = `<g filter="url(#rs)"><circle cx="0" cy="-532" r="54" fill="${c.skin}"/></g>
    <path d="M-34,-470 Q-40,-440 0,-436 Q40,-440 34,-470" stroke="${c.phones}" stroke-width="10" fill="none"/><rect x="-46" y="-480" width="16" height="26" rx="7" fill="${c.phones}"/><rect x="30" y="-480" width="16" height="26" rx="7" fill="${c.phones}"/>
    ${curls}${E.face({ ex: 18, ey: -528, my: -504, browY: -552, browCol: c.hair, lipCol: '#4A2616', s: 0.9 }, { ...o, expr: o.expr || (out ? 'gasp' : 'grin') })}`;
  return `<g class="kabir" transform="translate(0 ${E.f(bob)}) scale(1 ${E.f(I.br * 1000) / 1000})">
  <g filter="url(#rs)">
    <path d="M58,-430 Q92,-420 96,-380 L100,-290 Q100,-270 80,-270 L58,-270Z" fill="${c.bag}"/>
    ${cap(-20, -230, -27 + w * 26, -20, 32, c.jeans)}${cap(20, -230, 30 - w * 26, -20, 32, c.jeans)}
    <rect x="${E.f(-53 + w * 26)}" y="-24" width="48" height="24" rx="12" fill="#F4F4FA"/><rect x="${E.f(8 - w * 26)}" y="-24" width="48" height="24" rx="12" fill="#F4F4FA"/>
    <path d="M-64,-450 L64,-450 Q80,-444 80,-420 L74,-220 L-74,-220 L-80,-420 Q-80,-444 -64,-450Z" fill="${c.hoodie}"/>
  </g>
  <path d="M-18,-450 L18,-450 L14,-220 L-14,-220Z" fill="${c.tee}"/>
  <path d="M40,-450 L56,-300" stroke="#1F4F86" stroke-width="12" stroke-linecap="round"/>
  <g filter="url(#rs)">${cap(-70, -430, -84 - w * 10, -320, 30, c.hoodie)}${cap(-84 - w * 10, -320, -60 - w * 22, -246, 28, c.hoodie)}
    ${out ? cap(70, -430, 150, -420, 30, c.hoodie) + cap(150, -420, 230, -440, 28, c.hoodie) : cap(70, -430, 80 + w * 10, -330, 30, c.hoodie) + cap(80 + w * 10, -330, 70 + w * 22, -250, 28, c.hoodie)}
    <rect x="-13" y="-486" width="26" height="42" rx="10" fill="${c.skin}"/></g>
  ${headG(head, I.sway * 1.5, I.nod, -480)}
  <g filter="url(#rss)"><circle cx="${E.f(-58 - w * 22)}" cy="-246" r="14" fill="${c.skin}"/>${out ? `<circle cx="232" cy="-442" r="14" fill="${c.skin}"/>` : `<circle cx="${E.f(70 + w * 22)}" cy="-250" r="14" fill="${c.skin}"/>`}</g>
  ${out ? `<rect x="216" y="-506" width="34" height="58" rx="6" fill="#1A1A2E"/><rect x="220" y="-501" width="26" height="46" rx="4" fill="${o.phoneCol || '#F0524F'}"/>` : `<rect x="${E.f(-74 - w * 22)}" y="-292" width="28" height="48" rx="6" fill="#1A1A2E" transform="rotate(12 ${E.f(-60 - w * 22)} -268)"/>`}
  </g>`;
};

// ---------- Goli ----------
// o.sleep (eyes closed), o.stretch 0..1 (front low, rump up, long), o.bat 0..1 (a paw swipe), o.yawn 0..1, o.tail (swish phase)
E.goli = (o = {}) => {
  const c = E.k.goli, st = E.ease.sine(E.clamp(o.stretch || 0)), bat = E.clamp(o.bat || 0), yawn = E.clamp(o.yawn || 0);
  const t = o.t || 0, tail = Math.sin((o.tail ?? t * 1.4)) * 10;
  const br = 1 + 0.02 * Math.sin(t * 1.6);
  const sx = 1 + st * 0.18, headDy = st * 22, rump = -st * 16;
  const paw = bat > 0 ? `<g filter="url(#rss)">${E.cap(-70, -12, -100 - Math.sin(bat * Math.PI) * 46, -14 - Math.sin(bat * Math.PI) * 30, 18, c.fur)}</g>` : '';
  const eyes = o.sleep ? `<path d="M-70,-30 q6,5 12,0 M-50,-30 q6,5 12,0" stroke="#5A2E12" stroke-width="3.5" fill="none" stroke-linecap="round"/>`
    : `<ellipse cx="-64" cy="-32" rx="4.5" ry="${E.f(6 * (1 - E.blink(t, 9) * 0.9))}" fill="#2A1A0A"/><ellipse cx="-44" cy="-32" rx="4.5" ry="${E.f(6 * (1 - E.blink(t, 9) * 0.9))}" fill="#2A1A0A"/>`;
  return `<g class="goli" transform="scale(${E.f(sx * 100) / 100} ${E.f(br * 100) / 100})">
  <g transform="rotate(${E.f(tail)} 70 -16)"><g filter="url(#rss)"><path d="M60,-2 C90,-6 108,-30 96,-52 C84,-40 70,-22 40,-14Z" fill="${c.fur}"/></g></g>
  <g filter="url(#rss)"><path d="M-80,0 C-86,-50 -40,${-74 + rump} 10,${-70 + rump} C60,${-66 + rump} 86,-40 80,0Z" fill="${c.fur}"/></g>
  ${[-6, 14, 34].map((x) => `<path d="M${x},${-68 + rump} q8,14 2,28" stroke="${c.stripe}" stroke-width="7" fill="none" stroke-linecap="round"/>`).join('')}
  <g transform="translate(${E.f(-st * 10)} ${E.f(headDy)})">
    <g filter="url(#rss)"><circle cx="-56" cy="-30" r="30" fill="${c.fur}"/></g>
    <path d="M-80,-50 l-6,-26 l20,14Z M-46,-56 l8,-24 l10,22Z" fill="${c.fur}"/><path d="M-78,-54 l-3,-14 l10,8Z" fill="#E8826F"/>
    ${eyes}
    ${yawn > 0.05 ? `<ellipse cx="-54" cy="-12" rx="${E.f(5 + yawn * 4)}" ry="${E.f(2 + yawn * 9)}" fill="#7A2E2A"/>` : `<path d="M-58,-14 q4,3 8,0" stroke="#5A2E12" stroke-width="3" fill="none"/>`}
  </g>
  ${paw}
  </g>`;
};

// ---------- the patient (c1): an elderly woman in a green saree with a shawl and a cloth bag ----------
// arms: rest | read (holds the strip close to her face; o.stripAt overrides) | wave
E.patient = (o = {}) => {
  const c = E.k.patient, cap = E.cap, I = idle(o, 5);
  const arms = o.arms || 'rest';
  const hR = arms === 'read' ? (o.stripAt || [40, -360]) : [62, -196], eR = arms === 'read' ? [104, -300] : [86, -268];
  const hL = arms === 'read' ? [-20, -352] : [-62, -196], eL = arms === 'read' ? [-96, -290] : [-86, -268];
  const strip = arms === 'read' ? `<g transform="rotate(-12 ${hR[0] - 30} ${hR[1]})"><rect x="${hR[0] - 74}" y="${hR[1] - 34}" width="92" height="54" rx="8" fill="#C9CDE0"/>
    ${[0, 1, 2, 3].map((i) => `<circle cx="${hR[0] - 58 + i * 20}" cy="${hR[1] - 18}" r="7" fill="#fff"/><circle cx="${hR[0] - 58 + i * 20}" cy="${hR[1] + 4}" r="7" fill="#fff"/>`).join('')}
    <rect x="${hR[0] - 72}" y="${hR[1] - 32}" width="${o.labelW || 52}" height="${o.labelH || 28}" rx="4" fill="#fff" opacity="${o.label ?? 1}"/></g>` : '';
  const head = `<g filter="url(#rs)"><circle cx="-56" cy="-452" r="12" fill="${c.skin}"/><circle cx="56" cy="-452" r="12" fill="${c.skin}"/><circle cx="0" cy="-456" r="58" fill="${c.skin}"/></g>
    <path d="M-60,-462 C-66,-528 66,-528 60,-462 C50,-492 26,-500 0,-494 C-26,-500 -50,-492 -60,-462Z" fill="${c.hair}"/>
    <circle cx="-50" cy="-500" r="24" fill="${c.hair}"/>
    <path d="M-34,-428 q4,8 2,12 M34,-428 q-4,8 -2,12" stroke="#7A4A2E" stroke-width="2.5" fill="none" opacity="0.6"/>
    <path d="M-4,-438 q4,4 8,0" stroke="#6A3A22" stroke-width="3.5" fill="none" stroke-linecap="round"/>
    <circle cx="0" cy="-478" r="4" fill="#E2552D"/>
    ${E.face({ ex: 20, ey: -452, my: -424, browY: -476, browCol: '#B8B4CA', lipCol: '#5A2E1A' }, { ...o, expr: o.expr || 'neutral' })}`;
  return `<g class="patient" transform="scale(1 ${E.f(I.br * 1000) / 1000})">
  <g filter="url(#rs)">
    <path d="M-30,-400 L30,-400 L40,-372 L-40,-372Z" fill="${c.skin}"/>
    <path d="M-60,-372 L60,-372 L84,-14 Q84,0 70,0 L-70,0 Q-84,0 -84,-14Z" fill="${c.saree}"/>
  </g>
  <path d="M-84,-40 L84,-40 L84,-14 Q84,0 70,0 L-70,0 Q-84,0 -84,-14Z" fill="${c.border}"/>
  <g filter="url(#rs)"><path d="M-66,-376 Q0,-396 66,-376 L76,-250 Q0,-226 -76,-250Z" fill="${c.shawl}"/></g>
  <path d="M60,-372 L100,-250" stroke="#8A5A2E" stroke-width="8" stroke-linecap="round"/>
  <g filter="url(#rs)"><path d="M84,-266 Q120,-262 120,-210 L118,-170 Q100,-160 80,-170 L78,-220Z" fill="${c.bag}"/></g>
  <g filter="url(#rs)">${limb([-66, -360], eL, hL, c.shawl, 32, 28)}${limb([66, -360], eR, hR, c.shawl, 32, 28)}<rect x="-12" y="-408" width="24" height="40" rx="10" fill="${c.skin}"/></g>
  ${headG(head, I.sway, I.nod, -400)}
  ${strip}
  <g filter="url(#rss)"><circle cx="${hR[0]}" cy="${hR[1]}" r="14" fill="${c.skin}"/><circle cx="${hL[0]}" cy="${hL[1]}" r="14" fill="${c.skin}"/></g>
  </g>`;
};
