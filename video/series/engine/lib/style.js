// Line by Line engine · style: the approved "D · Signature" look as reusable pieces.
// Flat vector, no outlines. One warm key light from the left: every solid gets a warm rim on its lit edge
// and a cool core shade on its far edge from one SVG filter (#rs, #rss), so the world is lit consistently.
// Deep indigo gradients, soft glows and light motes; amber is the reader (interpreter) only.
// (E is the engine namespace declared in core.js)

// mulberry32, the generator the approved style frames used (keeps the neem canopy identical)
E.rng32 = (seed) => { let a = seed >>> 0; return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };

E.brand = {
  indigo: '#4F46E5', indigoDeep: '#1E1A5C', night: '#0E0B2E', violet: '#8B87F5', lilac: '#C9C7FF',
  emerald: '#12B886', emeraldDeep: '#0B7A5E', mint: '#5EE0B0', mintText: '#6EE7B7',
  amber: '#FFB627', amberGlow: '#FFD166', amberUi: '#F59E0B', ember: '#F97316',
  label: '#FFFFFF', paper: '#F7F5EF', ink: '#14123A', error: '#F0524F', cream: '#FEF3C7',
  chalk: '#EEF0FF', slate: '#1D2547', slateDeep: '#121733',
};
E.themes = {
  sig: { // Indigo Hour: dawn at the gate
    name: 'Indigo Hour', sky: ['#17134C', '#3A2E8E', '#A9649D', '#FFAE78'], sun: '#FFE2B0', haze: '#B57AA8',
    far: '#6D5CB6', mid: '#4B3D9E', near: '#2F2575', ground: ['#3C3190', '#1C1652'],
    wall: '#E9E4FF', wallShade: '#B9B0F0', trim: '#2B2272', glass: ['#FFD58A', '#FF9F5A'], glow: '#FFC46B',
    rim: '#FFB98A', shade: '#1C1652', shadeOp: 0.34, leaf: ['#0A4E4A', '#0D7060', '#16A07A', '#62D9A4'], trunk: '#3B2C66',
    room: ['#2A2270', '#14104A'], counter: '#6B4BB8', counterTop: '#8A6AD6', shelf: '#3A2F86', codeBg: ['#221C68', '#0E0B2E'],
  },
  // inside the pharmacy: the same indigo world, lit by warm lamps (rim warmer, shade deeper)
  shop: {
    name: 'Counter', sky: ['#17134C', '#3A2E8E', '#A9649D', '#FFAE78'], sun: '#FFE2B0', haze: '#7E6BC8',
    far: '#6D5CB6', mid: '#4B3D9E', near: '#2F2575', ground: ['#2B2373', '#15114A'],
    wall: '#2E2780', wallShade: '#221C68', trim: '#1B1656', glass: ['#3B3394', '#2A2378'], glow: '#FFC46B',
    rim: '#FFC08F', shade: '#120E3D', shadeOp: 0.36, leaf: ['#0A4E4A', '#0D7060', '#16A07A', '#62D9A4'], trunk: '#3B2C66',
    room: ['#2A2270', '#14104A'], counter: '#6B4BB8', counterTop: '#8A6AD6', shelf: '#3A2F86', codeBg: ['#221C68', '#0E0B2E'],
  },
};
E.th = E.themes.sig;

// character colours (fixed in every mood)
E.k = {
  meera: { skin: '#8D5634', hair: '#1B1433', kurta: '#C7848F', leggings: '#2B2760', coat: '#F5F4FF', dupatta: '#F0A92E', lanyard: '#14A3A0', notebook: '#1F8A5B', gold: '#FFD15C', sandal: '#6B3A2A' },
  leela: { skin: '#A8704E', hair: '#DAD8EA', saree: '#3FA7A0', border: '#2F5FB8', coat: '#F5F4FF', frame: '#2B2440', chain: '#E8B04A' },
  raj: { skin: '#74462C', hair: '#1E1830', grey: '#B9B6CC', shirt: '#4C78CF', check: '#9DB8F0', beard: '#241A2A', calc: '#33325A', screen: '#A8E6C4', pen: '#1E1A5C' },
  kabir: { skin: '#946040', hair: '#1A1426', hoodie: '#F08A3C', tee: '#1E1A5C', jeans: '#33437E', bag: '#2B6CB0', phones: '#14123A' },
  goli: { fur: '#F29A3E', stripe: '#D6742A', light: '#FFC27A' },
  // the customer in c1 (not a recurring cast member): an elderly woman in a green saree
  patient: { skin: '#9A6242', hair: '#E4E1EE', saree: '#2FA36B', border: '#F0C25A', shawl: '#1E7A55', bag: '#C9844A' },
};

// ---------- shared defs: light filters, glows, chalk ----------
E.defs = (t = E.th) => `<defs>
  <filter id="rs" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">
    <feOffset in="SourceAlpha" dx="-15" dy="-9" result="o1"/><feComposite in="SourceAlpha" in2="o1" operator="out" result="m1"/>
    <feFlood flood-color="${t.shade}" flood-opacity="${t.shadeOp}"/><feComposite in2="m1" operator="in" result="shade"/>
    <feOffset in="SourceAlpha" dx="5" dy="4" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="m2"/>
    <feFlood flood-color="${t.rim}" flood-opacity="0.85"/><feComposite in2="m2" operator="in" result="rim"/>
    <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="shade"/><feMergeNode in="rim"/></feMerge>
  </filter>
  <filter id="rss" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">
    <feOffset in="SourceAlpha" dx="-7" dy="-4" result="o1"/><feComposite in="SourceAlpha" in2="o1" operator="out" result="m1"/>
    <feFlood flood-color="${t.shade}" flood-opacity="${t.shadeOp}"/><feComposite in2="m1" operator="in" result="shade"/>
    <feOffset in="SourceAlpha" dx="3" dy="2" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="m2"/>
    <feFlood flood-color="${t.rim}" flood-opacity="0.85"/><feComposite in2="m2" operator="in" result="rim"/>
    <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="shade"/><feMergeNode in="rim"/></feMerge>
  </filter>
  <filter id="g4" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>
  <filter id="g8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
  <filter id="g20" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20"/></filter>
  <filter id="g50" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="50"/></filter>
  <filter id="dof" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="7"/></filter>
  <filter id="chalk" x="-5%" y="-5%" width="110%" height="110%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="3.5" result="d"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -1.6 1.25" result="grain"/>
    <feComposite in="d" in2="grain" operator="in"/>
  </filter>
  <radialGradient id="dot" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset="0.35" stop-color="#fff" stop-opacity="0.6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
  <radialGradient id="orbG" cx="0.35" cy="0.3" r="0.75"><stop offset="0" stop-color="#FFF7D6"/><stop offset="0.45" stop-color="#FBBF24"/><stop offset="1" stop-color="#F97316"/></radialGradient>
</defs>`;
E.cap = (x1, y1, x2, y2, w, col, extra = '') => `<path d="M${E.f(x1)},${E.f(y1)} L${E.f(x2)},${E.f(y2)}" stroke="${col}" stroke-width="${w}" stroke-linecap="round" fill="none" ${extra}/>`;
E.glow = (cx, cy, r, col, op = 0.6) => `<circle cx="${E.f(cx)}" cy="${E.f(cy)}" r="${r}" fill="${col}" opacity="${op}" filter="url(#g50)"/>`;
// floating light motes that drift upward slowly and twinkle (seeded, a pure function of t)
E.motes = (seed, n, box, col, t = 0, maxR = 6, op = 0.7) => {
  const r = E.rng32(seed); let o = '';
  for (let i = 0; i < n; i++) {
    const x0 = box[0] + r() * box[2], y0 = box[1] + r() * box[3], rr = 1.5 + r() * maxR, sp = 4 + r() * 14, ph = r() * 6.28;
    const x = x0 + Math.sin(t * 0.3 + ph) * 14, y = box[1] + ((y0 - box[1] - t * sp) % box[3] + box[3]) % box[3];
    const tw = 0.6 + 0.4 * Math.sin(t * 1.3 + ph * 3);
    const o1 = op * (0.35 + r() * 0.65) * tw;
    o += `<circle cx="${E.f(x)}" cy="${E.f(y)}" r="${E.f(rr * 2.4)}" fill="url(#dot)" opacity="${o1.toFixed(2)}"/><circle cx="${E.f(x)}" cy="${E.f(y)}" r="${E.f(rr * 0.5)}" fill="${col}" opacity="${(op * tw).toFixed(2)}"/>`;
  }
  return o;
};

// ---------- neem: drooping pinnate sprays, built in depth layers (from the approved style frame) ----------
E.spray = (x, y, ang, len, col, k = 1) => {
  const o = []; const ex = x + Math.cos(ang) * len, ey = y + Math.sin(ang) * len + len * 0.28;
  const cx = x + Math.cos(ang) * len * 0.5, cy = y + Math.sin(ang) * len * 0.5 - len * 0.06;
  o.push(`<path d="M${x.toFixed(1)},${y.toFixed(1)} Q${cx.toFixed(1)},${cy.toFixed(1)} ${ex.toFixed(1)},${ey.toFixed(1)}" stroke="${col}" stroke-width="${2.2 * k}" fill="none"/>`);
  const n = 8;
  for (let i = 1; i <= n; i++) {
    const t = i / (n + 0.6), u = 1 - t;
    const px = u * u * x + 2 * u * t * cx + t * t * ex, py = u * u * y + 2 * u * t * cy + t * t * ey;
    const tx = 2 * u * (cx - x) + 2 * t * (ex - cx), ty = 2 * u * (cy - y) + 2 * t * (ey - cy); const a0 = Math.atan2(ty, tx);
    const L = (15 + 7 * Math.sin(t * Math.PI)) * k, W = 4.2 * k;
    for (const sd of [-1, 1]) {
      const a = a0 + sd * 0.95, qx = px + Math.cos(a) * L, qy = py + Math.sin(a) * L + 3 * k;
      const nx = -Math.sin(a) * W, ny = Math.cos(a) * W, mx = px + Math.cos(a) * L * 0.45, my = py + Math.sin(a) * L * 0.45;
      o.push(`<path d="M${px.toFixed(1)},${py.toFixed(1)} Q${(mx + nx).toFixed(1)},${(my + ny).toFixed(1)} ${qx.toFixed(1)},${qy.toFixed(1)} Q${(mx - nx).toFixed(1)},${(my - ny).toFixed(1)} ${px.toFixed(1)},${py.toFixed(1)}Z" fill="${col}"/>`);
    }
  }
  const a = Math.atan2(ey - cy, ex - cx), L = 18 * k;
  o.push(`<path d="M${ex.toFixed(1)},${ey.toFixed(1)} q${(Math.cos(a) * L * 0.5 - Math.sin(a) * 4 * k).toFixed(1)},${(Math.sin(a) * L * 0.5 + Math.cos(a) * 4 * k).toFixed(1)} ${(Math.cos(a) * L).toFixed(1)},${(Math.sin(a) * L).toFixed(1)} q${(-Math.cos(a) * L * 0.5 - Math.sin(a) * 4 * k).toFixed(1)},${(-Math.sin(a) * L * 0.5 + Math.cos(a) * 4 * k).toFixed(1)} ${(-Math.cos(a) * L).toFixed(1)},${(-Math.sin(a) * L).toFixed(1)}Z" fill="${col}"/>`);
  return o.join('');
};
// clumps: [x, y, radius]; layers dark to light, the lit layer offset toward the key light (upper left).
// Returns separate depth layers so a scene can sway them independently.
E.canopyLayers = (clumps, seed, t = E.th, k = 1) => {
  const r = E.rng32(seed); const L = t.leaf;
  const base = `<g fill="${L[0]}">${clumps.map(([x, y, R]) => `<ellipse cx="${x}" cy="${y + R * 0.1}" rx="${R * 0.78}" ry="${R * 0.5}"/>`).join('')}</g>`;
  const layer = (col, dx, dy, frac, nPer) => clumps.map(([x, y, R]) => { let s = ''; const n = Math.round(nPer * R / 140); for (let i = 0; i < n; i++) { const a = r() * Math.PI * 2, d = Math.sqrt(r()) * R * frac; const sx = x + dx + Math.cos(a) * d, sy = y + dy + Math.sin(a) * d * 0.62; const ang = Math.atan2(sy - y, sx - x) * 0.55 + (r() - 0.5) * 0.9 + (r() < 0.5 ? 0 : Math.PI); s += E.spray(sx, sy, ang, (60 + r() * 50) * k, col, k); } return s; }).join('');
  return [base + layer(L[0], 0, 14, 1.0, 26), layer(L[1], -8, 0, 0.85, 22), layer(L[2], -22, -18, 0.6, 13) + layer(L[3], -34, -34, 0.35, 5)];
};
