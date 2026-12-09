// Line by Line engine · props: the story's recurring objects, as SVG. Each takes a progress/state object and
// is drawn around its own origin so scenes can place, scale and animate it.
E.uid = () => 'u' + (E._uid = (E._uid || 0) + 1);
E.prop = E.prop || {};
const HAND = 'Kalam', CHALK = 'Patrick Hand', TITLE = 'Gabarito', BODY = 'Lexend', MONO = 'JetBrains Mono';
E.FONTS = { HAND, CHALK, TITLE, BODY, MONO };

// text that writes itself on, left to right (k 0..1), via a clip
E.writeOn = (x, y, text, k, attrs, w = 1600, h = 120) => {
  if (k <= 0) return '';
  const id = E.uid();
  const kx = k >= 1 ? w + 200 : w * E.clamp(k), x0 = /text-anchor="middle"/.test(attrs) ? x - w / 2 : x;
  return `<clipPath id="${id}"><rect x="${E.f(x0 - 20)}" y="${E.f(y - h)}" width="${E.f(kx + 20)}" height="${h * 1.6}"/></clipPath><text x="${x}" y="${y}" clip-path="url(#${id})" ${attrs}>${E.esc(text)}</text>`;
};
// a path that draws itself (stroke reveal), k 0..1
E.draw = (d, k, attrs) => (k <= 0 ? '' : `<path d="${d}" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="${E.f((1 - E.clamp(k)) * 1000) / 1000}" fill="none" ${attrs}/>`);

// ---------- the reader glow: soft amber light behind one line (the interpreter's light) ----------
E.prop.beam = (x, y, w, h, k = 1) => (k <= 0 ? '' : `<g opacity="${E.f(k * 100) / 100}">
  <rect x="${x - 16}" y="${y - 12}" width="${w + 32}" height="${h + 24}" rx="${(h + 24) / 2.6}" fill="#FBBF24" opacity="0.18" filter="url(#g8)"/>
  <rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${h / 2.6}" fill="#FFD166" opacity="0.22"/>
  <rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${h / 2.6}" fill="none" stroke="#F59E0B" stroke-width="4"/></g>`);
// the reader orb (amber, with two little eyes); s = scale
E.prop.orb = (x, y, s = 1, k = 1, t = 0) => (k <= 0 ? '' : `<g transform="translate(${E.f(x)} ${E.f(y + Math.sin(t * 2.4) * 4)}) scale(${E.f(s * (0.6 + 0.4 * k) * 100) / 100})" opacity="${E.f(k)}">
  <circle r="60" fill="#FBBF24" opacity="0.45" filter="url(#g20)"/><circle r="36" fill="url(#orbG)"/>
  <rect x="-13" y="-10" width="9" height="14" rx="4.5" fill="#3b1d06"/><rect x="5" y="-10" width="9" height="14" rx="4.5" fill="#3b1d06"/></g>`);

// ---------- prescription ----------
// o: { lines: [..3], glow: [k,k,k] (amber light per line), w, h, write: 0..1 } centred at (0,0)
E.prop.prescription = (o = {}) => {
  const w = o.w || 1080, h = o.h || 760, x0 = -w / 2, y0 = -h / 2, lines = o.lines || [];
  const ly = (i) => y0 + 300 + i * 120;
  let s = `<g filter="url(#rs)"><rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="18" fill="#F7F2E6"/></g>
  <rect x="${x0}" y="${y0}" width="${w}" height="120" rx="18" fill="#E9F3EE"/><rect x="${x0}" y="${y0 + 100}" width="${w}" height="20" fill="#E9F3EE"/>
  <rect x="${x0 + 44}" y="${y0 + 36}" width="230" height="20" rx="10" fill="#0B7A5E" opacity="0.55"/><rect x="${x0 + 44}" y="${y0 + 70}" width="340" height="14" rx="7" fill="#0B7A5E" opacity="0.3"/>
  <rect x="${x0 + w - 300}" y="${y0 + 46}" width="250" height="14" rx="7" fill="#0B7A5E" opacity="0.3"/><rect x="${x0 + w - 230}" y="${y0 + 74}" width="180" height="14" rx="7" fill="#0B7A5E" opacity="0.3"/>
  <text x="${x0 + 50}" y="${y0 + 222}" font-family="${TITLE}" font-weight="800" font-size="76" fill="#0B7A5E">R<tspan font-size="50" dy="12">x</tspan></text>
  <path d="M${x0 + 170},${y0 + 200} L${x0 + w - 50},${y0 + 200}" stroke="#C9C2AC" stroke-width="3"/>`;
  lines.forEach((l, i) => {
    const g = o.glow ? o.glow[i] || 0 : 0;
    s += E.prop.beam(x0 + 70, ly(i) - 66, w - 140, 92, g);
    s += `<text x="${x0 + 92}" y="${ly(i)}" font-family="${HAND}" font-weight="700" font-size="58" fill="#1E2A6E">${i + 1}.</text>`;
    s += E.writeOn(x0 + 160, ly(i), l, o.write === undefined ? 1 : E.clamp(o.write * lines.length - i), `font-family="${HAND}" font-weight="700" font-size="60" fill="#1E2A6E"`, w - 200, 90);
  });
  s += `<path d="M${x0 + w - 330},${y0 + h - 70} c30,-40 50,10 80,-20 s40,-10 60,10 s30,-30 70,-6" stroke="#1E2A6E" stroke-width="4" fill="none" opacity="0.8"/><rect x="${x0 + w - 340}" y="${y0 + h - 54}" width="250" height="3" fill="#C9C2AC"/>`;
  return s;
};
// a fingertip arriving from below (Meera's or Leela's hand), with the reader's warm light under it
E.prop.fingertip = (x, y, o = {}) => {
  const skin = o.skin || E.k.meera.skin, sleeve = o.sleeve || E.k.meera.coat;
  return `${o.glow ? `<circle cx="${x}" cy="${y - 6}" r="54" fill="#FBBF24" opacity="${E.f(0.55 * o.glow)}" filter="url(#g20)"/>` : ''}
  <g filter="url(#rs)">${E.cap(x + 90, y + 560, x + 40, y + 190, 130, sleeve)}
  <path d="M${x - 14},${y + 70} Q${x - 40},${y + 120} ${x - 26},${y + 200} L${x + 92},${y + 212} Q${x + 104},${y + 120} ${x + 70},${y + 84} Q${x + 40},${y + 60} ${x + 18},${y + 66}Z" fill="${skin}"/>
  ${E.cap(x + 4, y + 76, x + 2, y + 2, 30, skin)}${E.cap(x + 32, y + 90, x + 40, y + 120, 28, skin)}${E.cap(x + 58, y + 98, x + 66, y + 128, 28, skin)}${E.cap(x + 80, y + 112, x + 86, y + 140, 26, skin)}</g>
  <path d="M${x + 28},${y + 106} q12,6 24,0 M${x + 54},${y + 114} q12,6 22,0" stroke="${E.darken(skin, 0.25)}" stroke-width="3" fill="none" opacity="0.6"/>
  <ellipse cx="${x + 4}" cy="${y - 10}" rx="9" ry="7" fill="#fff" opacity="0.35"/>`;
};
// a Vox-style tag pinned to something: pill with a coloured pin, optional leader line to (tx, ty)
E.prop.tag = (x, y, text, k = 1, o = {}) => {
  if (k <= 0) return '';
  const fs = o.size || 50, w = text.length * fs * 0.56 + (o.n ? 96 : 70), h = fs + 34, col = o.col || E.brand.amberUi;
  const sc = E.ease.back(E.clamp(k));
  const lead = o.to ? E.draw(`M${x},${y + h / 2} L${o.to[0]},${o.to[1]}`, E.clamp(k * 1.5), `stroke="${col}" stroke-width="4" stroke-linecap="round"`) + (k > 0.6 ? `<circle cx="${o.to[0]}" cy="${o.to[1]}" r="9" fill="${col}"/>` : '') : '';
  return `${lead}<g transform="translate(${x} ${y}) rotate(${o.rot || 0}) scale(${E.f(sc * 100) / 100})" opacity="${E.f(E.clamp(k * 2))}">
    <rect x="${-w / 2 + 6}" y="10" width="${w}" height="${h}" rx="${h / 2}" fill="#0E0B2E" opacity="0.35"/>
    <rect x="${-w / 2}" y="0" width="${w}" height="${h}" rx="${h / 2}" fill="${o.bg || '#FEF3C7'}"/>
    ${o.n ? `<circle cx="${-w / 2 + 40}" cy="${h / 2}" r="26" fill="${col}"/><text x="${-w / 2 + 40}" y="${h / 2 + 12}" text-anchor="middle" font-family="${TITLE}" font-weight="800" font-size="34" fill="#1E1B4B">${o.n}</text>` : `<circle cx="${-w / 2 + 30}" cy="${h / 2}" r="11" fill="${col}"/>`}
    <text x="${-w / 2 + (o.n ? 80 : 52)}" y="${h / 2 + fs * 0.36}" font-family="${BODY}" font-weight="600" font-size="${fs}" fill="#1E1B4B">${E.esc(text)}</text></g>`;
};

// ---------- medicine label ----------
// o: { lines, k (write-on 0..1), hand ('fast' slants and scrawls), w, h } centred at (0,0)
E.prop.label = (o = {}) => {
  const w = o.w || 980, h = o.h || 440, x0 = -w / 2, y0 = -h / 2, lines = o.lines || [], fast = o.hand === 'fast';
  let s = `<g filter="url(#rs)"><rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="22" fill="#FFFFFF"/></g>
  <rect x="${x0}" y="${y0}" width="${w}" height="84" rx="22" fill="${E.brand.emeraldDeep}"/><rect x="${x0}" y="${y0 + 60}" width="${w}" height="24" fill="${E.brand.emeraldDeep}"/>
  <circle cx="${x0 + 52}" cy="${y0 + 42}" r="22" fill="#fff"/><rect x="${x0 + 46}" y="${y0 + 26}" width="12" height="32" rx="3" fill="${E.brand.emerald}"/><rect x="${x0 + 36}" y="${y0 + 36}" width="32" height="12" rx="3" fill="${E.brand.emerald}"/>
  <text x="${x0 + 92}" y="${y0 + 56}" font-family="Plus Jakarta Sans" font-weight="800" font-size="36" letter-spacing="2" fill="#fff">CAMPUS PHARMACY</text>`;
  const n = lines.length, gap = n > 2 ? 92 : 110, top = y0 + 84 + (h - 84 - gap * (n - 1)) / 2 + 22;
  lines.forEach((l, i) => {
    const kk = E.clamp((o.k ?? 1) * n - i);
    s += `<g transform="${fast ? `rotate(-4 ${x0 + 60} ${top + i * gap}) ` : ''}">${E.writeOn(x0 + 60, top + i * gap, l, kk, `font-family="${HAND}" font-weight="700" font-size="${fast ? 70 : 58}" fill="#1E2A6E" ${fast ? 'font-style="italic"' : ''}`, w - 100, 100)}</g>`;
  });
  return s;
};
// a blister strip of tablets (the label goes on it); o: { w, label: svg string to place on it }
E.prop.strip = (o = {}) => {
  const w = o.w || 300, h = o.h || 130;
  return `<g filter="url(#rss)"><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="16" fill="#C9CDE0"/></g>
  ${Array.from({ length: 10 }, (_, i) => `<circle cx="${-w / 2 + 34 + (i % 5) * ((w - 68) / 4)}" cy="${i < 5 ? -h / 4 : h / 4}" r="${h / 6}" fill="#F7F7FF"/><circle cx="${-w / 2 + 30 + (i % 5) * ((w - 68) / 4)}" cy="${(i < 5 ? -h / 4 : h / 4) - 4}" r="${h / 16}" fill="#fff"/>`).join('')}
  ${o.label || ''}`;
};

// ---------- thought bubble with an icon and a question mark ----------
// icon: 'tablet' | 'clock' | 'plate'; k: 0..1 appear; pop: 0..1 (bursts like a soap bubble)
E.prop.bubble = (x, y, icon, k = 1, pop = 0, t = 0, o = {}) => {
  if (k <= 0 || pop >= 1) return '';
  const r = 92 * (o.s || 1), sc = E.ease.back(E.clamp(k)) * (1 + pop * 0.35), op = 1 - pop;
  const icons = {
    tablet: `<g transform="rotate(-20)"><rect x="-44" y="-22" width="88" height="44" rx="22" fill="#F7F7FF"/><rect x="-44" y="-22" width="44" height="44" rx="22" fill="#FFB3C1"/><rect x="-22" y="-22" width="22" height="44" fill="#FFB3C1"/></g>`,
    clock: `<circle r="42" fill="#F7F7FF"/><circle r="42" fill="none" stroke="#4F46E5" stroke-width="6"/><path d="M0,0 L0,-26 M0,0 L18,10" stroke="#1E1B4B" stroke-width="6" stroke-linecap="round"/>`,
    plate: `<circle r="44" fill="#F7F7FF"/><circle r="30" fill="none" stroke="#C9C7FF" stroke-width="5"/><path d="M-62,-30 L-62,34 M-70,-30 L-70,-6 M-54,-30 L-54,-6 M62,-30 Q74,0 62,6 L62,34" stroke="#C9C7FF" stroke-width="5" stroke-linecap="round" fill="none"/>`,
  };
  const bob = Math.sin(t * 2 + x * 0.01) * 6;
  return `<g transform="translate(${E.f(x)} ${E.f(y + bob)}) scale(${E.f(sc * 100) / 100})" opacity="${E.f(op)}">
    ${o.tail ? `<circle cx="${o.tail[0] * 0.5}" cy="${o.tail[1] * 0.5}" r="14" fill="#fff" opacity="0.85"/><circle cx="${o.tail[0] * 0.8}" cy="${o.tail[1] * 0.8}" r="8" fill="#fff" opacity="0.8"/>` : ''}
    <circle r="${r}" fill="#FFFFFF" opacity="0.95"/><circle r="${r}" fill="none" stroke="#C9C7FF" stroke-width="4"/>
    <ellipse cx="${-r * 0.4}" cy="${-r * 0.5}" rx="${r * 0.28}" ry="${r * 0.14}" fill="#fff" transform="rotate(-30 ${-r * 0.4} ${-r * 0.5})"/>
    <g transform="translate(-10 4) scale(${(o.s || 1)})">${icons[icon]}</g>
    <circle cx="${r * 0.72}" cy="${-r * 0.6}" r="30" fill="${E.brand.amberUi}"/><text x="${r * 0.72}" y="${-r * 0.6 + 14}" text-anchor="middle" font-family="${TITLE}" font-weight="800" font-size="42" fill="#1E1B4B">?</text>
  </g>${pop > 0 ? Array.from({ length: 8 }, (_, i) => { const a = i / 8 * 6.283, d = r * (1 + pop * 0.9); return `<circle cx="${E.f(x + Math.cos(a) * d)}" cy="${E.f(y + Math.sin(a) * d)}" r="${E.f(7 * (1 - pop))}" fill="#fff" opacity="${E.f(1 - pop)}"/>`; }).join('') : ''}`;
};

// ---------- Leela's chalk slate (a "let's imagine" board) ----------
E.prop.slate = (w, h, inner = '') => `<g filter="url(#rs)"><rect x="${-w / 2 - 30}" y="${-h / 2 - 30}" width="${w + 60}" height="${h + 60}" rx="26" fill="#8A5A3A"/></g>
  <rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="12" fill="${E.brand.slate}"/>
  <rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="12" fill="url(#slateG)"/>
  <defs><radialGradient id="slateG" cx="0.35" cy="0.3" r="0.9"><stop offset="0" stop-color="#2C3766" stop-opacity="0.9"/><stop offset="1" stop-color="#121733" stop-opacity="0.6"/></radialGradient></defs>
  ${[[-0.3, -0.2, 0.25], [0.2, 0.25, 0.2], [0.35, -0.3, 0.15]].map(([a, b2, c]) => `<ellipse cx="${a * w}" cy="${b2 * h}" rx="${c * w}" ry="${c * h * 0.5}" fill="#fff" opacity="0.03"/>`).join('')}
  <rect x="${-w / 2 + 40}" y="${h / 2 - 8}" width="${w - 80}" height="14" rx="6" fill="#6E4630"/><rect x="${w / 2 - 200}" y="${h / 2 - 16}" width="60" height="14" rx="5" fill="#F4F1E6"/>
  <g filter="url(#chalk)">${inner}</g>`;
const ch = (extra = '') => `stroke="${E.brand.chalk}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" ${extra}`;
E.chalk = {
  text: (x, y, text, k = 1, size = 56, o = {}) => E.writeOn(x, y, text, k, `font-family="${CHALK}" font-size="${size}" fill="${o.col || E.brand.chalk}" ${o.anchor ? `text-anchor="${o.anchor}"` : ''}`, o.w || text.length * size * 0.6, size * 1.4),
  // a friendly box computer with two dot eyes; o: { k draw-on, eyes: 'calm'|'wide', smile, wobble }
  computer: (x, y, o = {}) => {
    const k = o.k ?? 1, wide = o.eyes === 'wide', blink = o.blink || 0;
    const er = wide ? 16 : 11, ery = Math.max(1.5, er * (1 - blink * 0.9));
    return `<g transform="translate(${x} ${y}) scale(${o.s || 1})">
      ${E.draw('M-150,-120 L150,-120 Q170,-120 170,-100 L170,90 Q170,110 150,110 L-150,110 Q-170,110 -170,90 L-170,-100 Q-170,-120 -150,-120Z', k, ch())}
      ${E.draw('M-130,-96 L130,-96 L130,70 L-130,70Z', k * 1.2 - 0.2, ch('stroke-width="5" opacity="0.7"'))}
      ${E.draw('M-40,110 L-60,170 M40,110 L60,170 M-110,172 L110,172', k * 1.3 - 0.3, ch())}
      ${k > 0.7 ? `<ellipse cx="-50" cy="-20" rx="${er}" ry="${ery}" fill="${E.brand.chalk}"/><ellipse cx="50" cy="-20" rx="${er}" ry="${ery}" fill="${E.brand.chalk}"/>` : ''}
      ${k > 0.85 && !wide ? E.draw('M-30,30 Q0,50 30,30', 1, ch('stroke-width="6"')) : ''}
      ${k > 0.85 && wide ? `<ellipse cx="0" cy="38" rx="14" ry="12" fill="none" ${ch('stroke-width="6"')}/>` : ''}
      ${o.slot ? `<path d="M-90,96 L90,96" ${ch('stroke-width="6"')}/>` : ''}
    </g>`;
  },
  tick: (x, y, k = 1, s = 1) => E.draw(`M${x - 16 * s},${y} L${x - 4 * s},${y + 14 * s} L${x + 22 * s},${y - 18 * s}`, k, `stroke="${E.brand.mint}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"`),
  bubble: (x, y, w, h, k = 1) => E.draw(`M${x},${y} L${x + w},${y} Q${x + w + 20},${y} ${x + w + 20},${y + 20} L${x + w + 20},${y + h - 20} Q${x + w + 20},${y + h} ${x + w},${y + h} L${x + 80},${y + h} L${x + 30},${y + h + 50} L${x + 40},${y + h} L${x},${y + h} Q${x - 20},${y + h} ${x - 20},${y + h - 20} L${x - 20},${y + 20} Q${x - 20},${y} ${x},${y}Z`, k, ch('stroke-width="6"')),
  underline: (x, y, w, k = 1, col) => E.draw(`M${x},${y} q${w / 2},10 ${w},-4`, k, `stroke="${col || E.brand.chalk}" stroke-width="6" stroke-linecap="round"`),
  circle: (x, y, rx, ry, k = 1, col) => E.draw(`M${x - rx},${y} a${rx},${ry} 0 1,0 ${rx * 2},0 a${rx},${ry} 0 1,0 ${-rx * 2 + 8},-6`, k, `stroke="${col || E.brand.chalk}" stroke-width="6" stroke-linecap="round"`),
  arrow: (x1, y1, x2, y2, k = 1, col) => { const a = Math.atan2(y2 - y1, x2 - x1), c = col || E.brand.chalk; return E.draw(`M${x1},${y1} L${x2},${y2}`, k, `stroke="${c}" stroke-width="6" stroke-linecap="round"`) + (k >= 1 ? `<path d="M${E.f(x2 - Math.cos(a - 0.5) * 22)},${E.f(y2 - Math.sin(a - 0.5) * 22)} L${x2},${y2} L${E.f(x2 - Math.cos(a + 0.5) * 22)},${E.f(y2 - Math.sin(a + 0.5) * 22)}" stroke="${c}" stroke-width="6" stroke-linecap="round" fill="none"/>` : ''); },
};

// ---------- Meera's green notebook: a term card in her handwriting ----------
// o: { term, meaning, k (writes on), w } centred at (0,0)
E.prop.notebookCard = (o = {}) => {
  const w = o.w || 1120, h = o.h || 420, x0 = -w / 2, y0 = -h / 2;
  const words = (o.meaning || '').split(' '); const rows = []; let cur = '';
  for (const wd of words) { if ((cur + ' ' + wd).trim().length > (o.wrap || 38)) { rows.push(cur.trim()); cur = wd; } else cur += ' ' + wd; } if (cur.trim()) rows.push(cur.trim());
  const k = o.k ?? 1;
  let s = `<g filter="url(#rs)"><rect x="${x0 - 26}" y="${y0 - 22}" width="${w + 52}" height="${h + 44}" rx="26" fill="${E.k.meera.notebook}"/></g>
    <rect x="${x0 - 26}" y="${y0 - 22}" width="40" height="${h + 44}" rx="16" fill="#16704A"/>
    <rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="12" fill="#FBF8EE"/>
    ${Array.from({ length: 6 }, (_, i) => `<rect x="${x0 + 30}" y="${y0 + 120 + i * 62}" width="${w - 60}" height="2" fill="#A9C7E8" opacity="0.6"/>`).join('')}
    <rect x="${x0 + 110}" y="${y0}" width="2" height="${h}" fill="#F0524F" opacity="0.35"/>`;
  s += E.writeOn(x0 + 140, y0 + 100, o.term || '', E.clamp(k * 3), `font-family="Caveat" font-weight="700" font-size="92" fill="#1E2A6E"`, w, 110);
  const tw = (o.term || '').length * 46;
  s += E.writeOn(x0 + 140 + tw + 24, y0 + 96, '—', E.clamp(k * 3 - 1), `font-family="Caveat" font-weight="700" font-size="70" fill="#1E2A6E"`, 80, 90);
  rows.forEach((r, i) => { s += E.writeOn(x0 + 140, y0 + 176 + i * 62, r, E.clamp((k * 3 - 1) * (rows.length) / 2 - i), `font-family="Caveat" font-weight="600" font-size="56" fill="#1E2A6E"`, w - 160, 80); });
  return s;
};
// ---------- the yellow EXAM NOTE sticky (one per episode at most) ----------
E.prop.sticky = (o = {}) => {
  const w = o.w || 520, h = o.h || 380;
  const rows = (o.text || '').match(new RegExp(`.{1,${o.wrap || 24}}(\\s|$)`, 'g')) || [];
  return `<g transform="rotate(${o.rot ?? -2})"><rect x="${-w / 2 + 10}" y="${-h / 2 + 14}" width="${w}" height="${h}" fill="#0E0B2E" opacity="0.3" filter="url(#g8)"/>
    <rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" fill="#FFE27A"/><path d="M${w / 2 - 60},${h / 2} L${w / 2},${h / 2 - 60} L${w / 2},${h / 2}Z" fill="#E8C24A"/>
    <circle cx="0" cy="${-h / 2 + 18}" r="10" fill="${E.brand.ember}"/>
    <text x="${-w / 2 + 34}" y="${-h / 2 + 78}" font-family="${TITLE}" font-weight="800" font-size="40" letter-spacing="2" fill="#1E1B4B">EXAM NOTE</text>
    ${rows.map((r, i) => `<text x="${-w / 2 + 34}" y="${-h / 2 + 140 + i * 46}" font-family="${BODY}" font-weight="500" font-size="34" fill="#1E1B4B">${E.esc(r.trim())}</text>`).join('')}</g>`;
};

// ---------- small objects around the shop ----------
E.prop.glucometer = (x, y, s = 1) => `<g transform="translate(${x} ${y}) scale(${s})"><g filter="url(#rss)"><rect x="-44" y="-80" width="88" height="140" rx="26" fill="#E9F3EE"/></g>
  <rect x="-32" y="-64" width="64" height="48" rx="8" fill="#123B4A"/><rect x="-22" y="-52" width="44" height="8" rx="4" fill="#5EE0B0" opacity="0.8"/><rect x="-22" y="-36" width="28" height="8" rx="4" fill="#5EE0B0" opacity="0.5"/>
  <circle cx="-14" cy="20" r="11" fill="#12B886"/><circle cx="16" cy="20" r="11" fill="#C9C7FF"/><rect x="-10" y="60" width="20" height="40" rx="3" fill="#F7F5EF"/></g>`;
E.prop.phone = (x, y, s = 1, screen = '') => `<g transform="translate(${x} ${y}) scale(${s})"><g filter="url(#rss)"><rect x="-60" y="-120" width="120" height="240" rx="22" fill="#D9DCF2" opacity="0.9"/></g>
  <rect x="-52" y="-112" width="104" height="224" rx="18" fill="#1A1A2E"/><rect x="-46" y="-100" width="92" height="196" rx="12" fill="#2A2770"/>${screen}
  <path d="M-58,-86 q10,-14 22,-6 q-6,12 -22,6Z" fill="#3FA34D"/></g>`;
// a tiny glowing list of steps, shown in a lens that grows out of an object (c1-20 "a program inside it")
E.prop.stepLens = (x, y, k = 1, t = 0, o = {}) => {
  if (k <= 0) return '';
  const n = o.n || 4, r = 110 * E.ease.back(E.clamp(k)), tw = (i) => 0.55 + 0.45 * Math.sin(t * 3 - i * 0.9);
  const link = o.from ? `<path d="M${o.from[0]},${o.from[1]} L${E.f(x)},${E.f(y)}" stroke="#5EE0B0" stroke-width="4" opacity="${E.f(0.8 * E.clamp(k * 2))}"/><circle cx="${o.from[0]}" cy="${o.from[1]}" r="9" fill="#5EE0B0" opacity="${E.f(E.clamp(k * 2))}"/>` : '';
  return `${link}<g transform="translate(${E.f(x)} ${E.f(y)})"><circle r="${E.f(r + 30)}" fill="#5EE0B0" opacity="0.18" filter="url(#g20)"/>
    <circle r="${E.f(r)}" fill="#120E3D" opacity="0.92"/><circle r="${E.f(r)}" fill="none" stroke="#5EE0B0" stroke-width="4" opacity="0.8"/>
    ${k > 0.4 ? Array.from({ length: n }, (_, i) => `<circle cx="-52" cy="${-48 + i * 32}" r="9" fill="#FFD166" opacity="${E.f(tw(i))}"/><rect x="-32" y="${-54 + i * 32}" width="${70 + (i * 23) % 30}" height="12" rx="6" fill="#5EE0B0" opacity="${E.f(0.4 + 0.6 * tw(i))}"/>`).join('') : ''}</g>`;
};
// the billing computer's screen, close up. o: { text, k (typed chars 0..1), cursor (seconds, for blinking), enter (0..1), zoom }
E.prop.screen = (o = {}) => {
  const text = o.text || '', n = Math.floor(text.length * E.clamp(o.k || 0)), typed = text.slice(0, n);
  const on = Math.floor((o.cursor || 0) * 1.8) % 2 === 0;
  const line2 = o.enter > 0.5;
  const cx = line2 ? -520 : -520 + typed.length * 30.6, cy = line2 ? 40 : -40;
  return `<g filter="url(#rs)"><rect x="-820" y="-480" width="1640" height="960" rx="60" fill="#DCD6C4"/></g>
    <rect x="-760" y="-420" width="1520" height="840" rx="40" fill="#0C1130"/>
    <rect x="-760" y="-420" width="1520" height="840" rx="40" fill="url(#crtG)"/>
    <defs><radialGradient id="crtG" cx="0.5" cy="0.45" r="0.7"><stop offset="0" stop-color="#1E2A6E" stop-opacity="0.9"/><stop offset="1" stop-color="#0C1130" stop-opacity="0"/></radialGradient></defs>
    <rect x="-600" y="-250" width="1200" height="520" rx="16" fill="#F4F1E6"/><rect x="-600" y="-250" width="1200" height="64" rx="16" fill="#C9C2AC"/><rect x="-600" y="-206" width="1200" height="20" fill="#C9C2AC"/>
    ${[0, 1, 2].map((i) => `<circle cx="${-560 + i * 34}" cy="-218" r="10" fill="${['#F0524F', '#FFB627', '#12B886'][i]}" opacity="0.7"/>`).join('')}
    <text x="0" y="-205" text-anchor="middle" font-family="${BODY}" font-weight="500" font-size="34" fill="#5B5878">untitled</text>
    <text x="-520" y="-26" font-family="${MONO}" font-weight="500" font-size="51" fill="#1E1B4B">${E.esc(typed)}</text>
    ${on ? `<rect x="${E.f(cx + 4)}" y="${cy - 30}" width="26" height="60" fill="#1E1B4B"/>` : ''}
    <path d="M-760,-300 L760,-300" stroke="#fff" stroke-width="2" opacity="0.04"/>
    ${Array.from({ length: 28 }, (_, i) => `<rect x="-760" y="${-420 + i * 30}" width="1520" height="2" fill="#fff" opacity="0.025"/>`).join('')}
    <path d="M-700,-380 Q-300,-430 200,-390 L200,-360 Q-300,-400 -700,-350Z" fill="#fff" opacity="0.05"/>
    <rect x="-140" y="-468" width="280" height="44" rx="4" fill="#F2E3B0" transform="rotate(-2)"/><text x="0" y="-436" text-anchor="middle" transform="rotate(-2)" font-family="Kalam" font-weight="700" font-size="32" fill="#14123A">DO NOT SWITCH OFF</text>`;
};
