// Line by Line engine · sets. Each set returns depth layers as SVG strings so a scene can slot characters
// between them and move the camera with parallax. Heavy static art is defined once (E.use) and reused.
// World units are pixels at camera zoom 1.

// ---------- static art cache: defined once in the page's <defs>, drawn with <use> ----------
E._defined = new Set();
E.use = (id, build, attrs = '') => {
  if (!E._defined.has(id)) {
    const lib = document.getElementById('lib');
    lib.insertAdjacentHTML('beforeend', `<g id="${id}">${build()}</g>`);
    E._defined.add(id);
  }
  return `<use href="#${id}" ${attrs}/>`;
};

E.set = {};
// Raj's thick paper register with the hand-lettered card taped to it (R = bottom centre on the desk)
E.prop = E.prop || {};
E.prop.register = (R, o = {}) => `<g filter="url(#rss)"><rect x="${R[0] - 120}" y="${R[1] - 40}" width="240" height="44" rx="8" fill="#6B2E2E"/><rect x="${R[0] - 112}" y="${R[1] - 50}" width="232" height="14" rx="4" fill="#F4F1E6"/><rect x="${R[0] - 120}" y="${R[1] - 64}" width="240" height="20" rx="8" fill="#7E3838"/></g>
    ${o.card === 'down' ? `<rect x="${R[0] - 112}" y="${R[1] - 144}" width="224" height="84" rx="8" fill="#D9CFB4" transform="rotate(-3 ${R[0]} ${R[1] - 100})"/>` : `<g transform="rotate(-3 ${R[0]} ${R[1] - 100})"><rect x="${R[0] - 112}" y="${R[1] - 144}" width="224" height="84" rx="8" fill="#FFF6DE"/>
      <text x="${R[0]}" y="${R[1] - 110}" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="30" fill="#14123A">NO ERRORS</text>
      <text x="${R[0]}" y="${R[1] - 74}" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="30" fill="#14123A">SINCE 1998</text></g>`}`;

// ============ exterior: the college gate, the neem, Campus Pharmacy (Indigo Hour) ============
// o: { shutter 0..1 (1 = fully up), door 0..1 (open), bell (seconds since the bell rang, or -1), t }
// returns { back, mid, front } : back = sky, skyline, gate; mid = ground, shop, neem (characters go after mid)
E.set.gate = (o = {}) => {
  const t = E.themes.sig, b = E.brand, cap = E.cap, tt = o.t || 0;
  const back = E.use('gate-back', () => {
    const r = E.rng32(11);
    const defs = `<linearGradient id="gSky" x1="0" y1="0" x2="0" y2="1">${t.sky.map((c, i) => `<stop offset="${[0, 0.3, 0.56, 0.74][i]}" stop-color="${c}"/>`).join('')}</linearGradient>
      <linearGradient id="gHaze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${t.haze}" stop-opacity="0"/><stop offset="1" stop-color="${t.haze}" stop-opacity="0.55"/></linearGradient>`;
    const sky = `<rect x="-400" y="-200" width="2720" height="1480" fill="url(#gSky)"/>
      ${E.glow(400, 650, 300, t.sun, 0.7)}${E.glow(400, 650, 120, '#FFFFFF', 0.55)}<circle cx="400" cy="660" r="62" fill="${t.sun}"/>
      <g fill="#FFFFFF">${Array.from({ length: 30 }, () => `<circle cx="${(900 + r() * 1300).toFixed(0)}" cy="${(-150 + r() * 380).toFixed(0)}" r="${(1 + r() * 2.2).toFixed(1)}" opacity="${(0.25 + r() * 0.5).toFixed(2)}"/>`).join('')}</g>
      <g fill="${t.far}">
        <rect x="-400" y="630" width="680" height="200"/><rect x="250" y="700" width="260" height="120"/><rect x="500" y="580" width="200" height="240"/><rect x="560" y="480" width="70" height="120"/>
        <path d="M550,480 L595,430 L640,480Z"/><circle cx="595" cy="522" r="18" fill="${E.mix(t.far, t.sun, 0.5)}"/>
        <rect x="690" y="620" width="330" height="200"/>
        ${Array.from({ length: 5 }, (_, i) => `<path d="M${700 + i * 60},820 L${700 + i * 60},680 a22,22 0 0 1 44,0 L${744 + i * 60},820Z" fill="${E.mix(t.far, t.sky[1], 0.35)}"/>`).join('')}
      </g>
      <rect x="-400" y="560" width="2720" height="260" fill="url(#gHaze)"/>
      <g fill="${t.mid}">${[[-200, 770, 120], [60, 760, 90], [180, 740, 110], [700, 750, 100], [820, 770, 80]].map(([x, y, R]) => `<circle cx="${x}" cy="${y}" r="${R}"/>`).join('')}<rect x="-400" y="760" width="1400" height="60"/></g>`;
    const gate = `<path d="M190,560 A230,230 0 0 1 650,560" fill="none" stroke="${t.trim}" stroke-width="16"/>
      <path d="M214,566 A206,206 0 0 1 626,566" fill="none" stroke="${t.trim}" stroke-width="6"/>
      ${Array.from({ length: 11 }, (_, i) => { const a = Math.PI * (1 + (i + 1) / 12); return cap(420 + Math.cos(a) * 206, 566 + Math.sin(a) * 206, 420 + Math.cos(a) * 230, 560 + Math.sin(a) * 230, 5, t.trim); }).join('')}
      <g fill="${t.trim}">${Array.from({ length: 6 }, (_, i) => `<rect x="${246 + i * 18}" y="600" width="6" height="226"/>`).join('')}<rect x="246" y="600" width="96" height="8"/><rect x="246" y="760" width="96" height="8"/>
      ${Array.from({ length: 6 }, (_, i) => `<rect x="${500 + i * 18}" y="600" width="6" height="226"/>`).join('')}<rect x="500" y="600" width="96" height="8"/><rect x="500" y="760" width="96" height="8"/></g>
      <g filter="url(#rs)"><rect x="150" y="540" width="80" height="300" rx="6" fill="${t.near}"/><rect x="610" y="540" width="80" height="300" rx="6" fill="${t.near}"/></g>
      <rect x="138" y="524" width="104" height="26" rx="6" fill="${E.mix(t.near, t.rim, 0.25)}"/><rect x="598" y="524" width="104" height="26" rx="6" fill="${E.mix(t.near, t.rim, 0.25)}"/>`;
    return `<defs>${defs}</defs>${sky}${gate}`;
  });
  const P = { x: 960, y: 300, w: 940, h: 560 };
  const shopStatic = E.use('gate-shop', () => `<defs><linearGradient id="gGnd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${t.ground[0]}"/><stop offset="1" stop-color="${t.ground[1]}"/></linearGradient>
      <linearGradient id="gWall" x1="0" x2="1"><stop offset="0" stop-color="${t.wall}"/><stop offset="1" stop-color="${E.mix(t.wall, t.wallShade, 0.55)}"/></linearGradient>
      <linearGradient id="gGlass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${t.glass[0]}"/><stop offset="1" stop-color="${t.glass[1]}"/></linearGradient></defs>
    <rect x="-400" y="810" width="2720" height="470" fill="url(#gGnd)"/><rect x="-400" y="806" width="2720" height="8" fill="${E.mix(t.ground[0], t.rim, 0.3)}"/>
    <g filter="url(#rs)"><rect x="${P.x}" y="${P.y}" width="${P.w + 400}" height="${P.h}" fill="url(#gWall)"/></g>
    <rect x="${P.x}" y="${P.y + 8}" width="${P.w + 400}" height="16" fill="${t.wallShade}" opacity="0.7"/>
    <rect x="${P.x}" y="${P.y + 470}" width="${P.w + 400}" height="90" fill="${t.wallShade}" opacity="0.45"/>
    <g filter="url(#rs)"><rect x="${P.x - 16}" y="${P.y - 26}" width="${P.w + 440}" height="34" rx="6" fill="${E.mix(t.wallShade, t.trim, 0.25)}"/></g>
    <g filter="url(#g20)" fill="${t.glow}" opacity="0.3"><path d="M1074,936 L1266,936 L1330,1080 L1010,1080Z"/><path d="M1374,862 L1816,862 L1900,1000 L1330,1000Z"/></g>
    <g filter="url(#rs)"><rect x="1120" y="340" width="740" height="112" rx="20" fill="${b.emeraldDeep}"/></g>
    <circle cx="1186" cy="396" r="38" fill="#FFFFFF"/><rect x="1176" y="370" width="20" height="52" rx="4" fill="${b.emerald}"/><rect x="1160" y="386" width="52" height="20" rx="4" fill="${b.emerald}"/>
    <text x="1246" y="420" font-family="Plus Jakarta Sans" font-weight="800" font-size="64" textLength="584" lengthAdjust="spacingAndGlyphs" fill="#FFFFFF">CAMPUS PHARMACY</text>
    <rect x="1060" y="520" width="220" height="340" rx="6" fill="${t.trim}"/><rect x="1074" y="534" width="192" height="326" rx="4" fill="url(#gGlass)"/>
    ${[0, 1, 2, 3].map((i) => `<rect x="1084" y="${590 + i * 66}" width="172" height="6" rx="3" fill="${E.mix(t.glass[1], t.trim, 0.4)}"/>` + Array.from({ length: 6 }, (_, j) => `<rect x="${1092 + j * 27}" y="${560 + i * 66 + (j % 2) * 8}" width="18" height="${30 - (j % 2) * 8}" rx="4" fill="${['#FFFFFF', b.mint, b.amberGlow][(i + j) % 3]}" opacity="0.8"/>`).join('')).join('')}
    <rect x="1360" y="520" width="470" height="270" rx="8" fill="${t.trim}"/><rect x="1374" y="534" width="442" height="242" rx="4" fill="url(#gGlass)"/>
    ${[0, 1, 2].map((i) => `<rect x="1384" y="${600 + i * 72}" width="422" height="6" rx="3" fill="${E.mix(t.glass[1], t.trim, 0.4)}"/>` + Array.from({ length: 11 }, (_, j) => `<rect x="${1392 + j * 38}" y="${566 + i * 72 + (j % 3) * 6}" width="${j % 2 ? 22 : 28}" height="${34 - (j % 3) * 6}" rx="${j % 2 ? 11 : 4}" fill="${['#FFFFFF', b.mint, b.amberGlow, '#FFB3C1'][(i + j) % 4]}" opacity="0.85"/>`).join('')).join('')}
    <path d="M1374,534 L1470,534 L1420,776 L1374,776Z" fill="#fff" opacity="0.2"/>
    <g filter="url(#rs)"><rect x="1010" y="860" width="320" height="34" rx="4" fill="${t.wallShade}"/><rect x="990" y="892" width="360" height="40" rx="4" fill="${E.mix(t.wallShade, t.near, 0.25)}"/></g>
    ${[[1050, 856], [1120, 858], [1300, 888], [1180, 922]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="9" ry="7" fill="#F2D04A"/><circle cx="${x - 3}" cy="${y - 2}" r="2.5" fill="#FFF3A8"/>`).join('')}`);
  // dynamic shop parts: the rolling shutter and the glass door with its brass bell
  const sh = E.clamp(o.shutter ?? 1), shY = 520 + (1 - sh) * 0, shH = (1 - sh) * 340;
  const shutter = (x, w, h0) => { const h = (1 - sh) * h0; if (h < 1) return ''; return `<g><rect x="${x}" y="520" width="${w}" height="${E.f(h)}" fill="${E.mix(t.wallShade, t.trim, 0.35)}"/>${Array.from({ length: Math.floor(h / 18) }, (_, i) => `<rect x="${x}" y="${520 + i * 18 + 13}" width="${w}" height="4" fill="${t.trim}" opacity="0.45"/>`).join('')}<rect x="${x}" y="${E.f(520 + h - 14)}" width="${w}" height="14" rx="3" fill="${t.trim}"/></g>`; };
  const door = E.clamp(o.door || 0), dw = 192 * (1 - 0.55 * E.ease.io(door));
  const bellA = o.bell >= 0 ? Math.sin(o.bell * 18) * 28 * Math.exp(-o.bell * 2.2) : 0;
  const dyn = `<rect x="1074" y="534" width="192" height="326" fill="${E.mix(t.glow, '#FFFFFF', 0.3)}" opacity="${E.f(0.9 * door)}"/>
    <g><rect x="1074" y="534" width="${E.f(dw)}" height="326" rx="4" fill="${t.trim}" opacity="${door > 0 ? 0.35 : 0}"/><path d="M1074,534 L${E.f(1074 + dw * 0.4)},534 L1090,860 L1074,860Z" fill="#fff" opacity="0.22"/>
    <rect x="${E.f(1074 + dw - 30)}" y="680" width="10" height="70" rx="5" fill="${t.trim}"/></g>
    ${shutter(1060, 220, 340)}${shutter(1360, 470, 270)}
    <rect x="1046" y="${E.f(486 + 0)}" width="248" height="36" rx="18" fill="${t.wallShade}"/><rect x="1346" y="486" width="498" height="36" rx="18" fill="${t.wallShade}"/>
    <g transform="rotate(${E.f(bellA)} 1250 520)"><path d="M1250,520 L1250,546" stroke="${t.trim}" stroke-width="3"/><path d="M1238,566 Q1238,544 1250,544 Q1262,544 1262,566Z" fill="#E7B54A"/><circle cx="1250" cy="568" r="4" fill="#C8902C"/></g>`;
  const trunk = E.use('gate-trunk', () => `<g filter="url(#rs)"><path d="M736,930 C752,800 744,640 770,540 C786,470 830,400 900,330 L918,350 C860,420 824,480 810,550 C792,650 806,800 816,930Z" fill="${t.trunk}"/>
    <path d="M774,560 C730,470 670,400 560,330 L572,312 C680,370 750,440 790,520Z" fill="${t.trunk}"/>
    <path d="M800,470 C810,380 800,290 790,200 L812,198 C826,290 832,390 822,480Z" fill="${t.trunk}"/></g>
    <g fill="${t.shade}" opacity="0.34"><ellipse cx="900" cy="944" rx="520" ry="52"/></g>
    <g filter="url(#g20)" fill="${t.sun}" opacity="0.16">${[[-0.12, 60], [0.05, 40], [0.2, 70]].map(([a, w]) => `<path d="M400,660 L${400 + Math.cos(a) * 1500},${660 + Math.sin(a) * 1500 - w} L${400 + Math.cos(a) * 1500},${660 + Math.sin(a) * 1500 + w}Z"/>`).join('')}</g>`);
  const clumps = [[420, 250, 120], [600, 170, 150], [820, 130, 160], [1010, 190, 130], [1150, 220, 80], [330, 330, 90], [690, 300, 120], [920, 290, 110], [520, 330, 100]];
  let cl = E._canopyGate; if (!cl) cl = E._canopyGate = E.canopyLayers(clumps, 7, t, 0.9);
  const sway = (i) => `transform="rotate(${E.f(Math.sin(tt * 0.6 + i) * 0.35 * (i + 1))} 800 560)"`;
  const canopy = cl.map((s, i) => E.use('gate-canopy' + i, () => s, sway(i))).join('');
  const mid = shopStatic + dyn + trunk + canopy;
  const front = E.motes(4, 42, [100, 380, 1200, 560], t.sun, tt, 5, 0.65) + E.glow(330, 760, 420, t.sun, 0.18);
  return { back, mid, front };
};

// ============ interior: the counter (layout fixed by the story bible) ============
// Left: Raj's billing desk (old cream-grey computer, register, label printer, STOCK SHEET on the wall).
// Centre: glass-fronted cabinets behind the L-shaped counter. Right: Leela's corner (slate, labels,
// receipt book), the cork notice board, the storeroom curtain. World is 3300 x 1080.
// Positions for actors (feet): Raj 430,1000 · Meera 1500,980 · Leela 1980,1000 · customer 2680,1010
E.SHOP = { raj: [330, 1000], meera: [1520, 985], leela: [1980, 1000], customer: [2610, 1082], counterTop: 712, deskTop: 742, counterX: [1080, 2780],
  monitor: [840, 520], register: [580, 742], slate: [2290, 700], glucometer: [1196, 662], stock: [1000, 228], width: 3300 };
E.set.shop = (o = {}) => {
  const t = E.themes.shop, b = E.brand, tt = o.t || 0, S = E.SHOP;
  // back wall, window light, cabinets, lamps, notice board, curtain
  const back = E.use('shop-back', () => {
    const r = E.rng32(21);
    const cab = (x, y, w, h, seed) => {
      const rr = E.rng32(seed);
      let s = `<g filter="url(#rs)"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="${t.shelf}"/></g><rect x="${x + 16}" y="${y + 16}" width="${w - 32}" height="${h - 32}" rx="8" fill="#211A63"/>`;
      const rows = Math.floor((h - 40) / 96);
      for (let i = 0; i < rows; i++) {
        const sy = y + 32 + i * 96;
        let cx = x + 30;
        while (cx < x + w - 60) {
          const kind = rr();
          const col = [b.mint, b.amberGlow, '#FFFFFF', '#FFB3C1', b.lilac, '#8FD3FF'][Math.floor(rr() * 6)];
          if (kind < 0.45) { const bw = 26 + rr() * 16, bh = 44 + rr() * 26; s += `<rect x="${E.f(cx)}" y="${E.f(sy + 74 - bh)}" width="${E.f(bw)}" height="${E.f(bh)}" rx="${E.f(bw * 0.3)}" fill="${col}" opacity="0.82"/><rect x="${E.f(cx + bw * 0.2)}" y="${E.f(sy + 74 - bh - 10)}" width="${E.f(bw * 0.6)}" height="12" rx="3" fill="${E.mix(col, '#211A63', 0.4)}"/><rect x="${E.f(cx + 3)}" y="${E.f(sy + 74 - bh * 0.6)}" width="${E.f(bw - 6)}" height="${E.f(bh * 0.3)}" rx="3" fill="#fff" opacity="0.55"/>`; cx += bw + 10; }
          else { const bw = 50 + rr() * 30; s += `<rect x="${E.f(cx)}" y="${sy + 30}" width="${E.f(bw)}" height="44" rx="6" fill="${col}" opacity="0.8"/><rect x="${E.f(cx + 6)}" y="${sy + 36}" width="${E.f(bw - 12)}" height="10" rx="3" fill="#211A63" opacity="0.35"/>`; cx += bw + 8; }
        }
        s += `<rect x="${x + 16}" y="${sy + 74}" width="${w - 32}" height="12" fill="${E.mix(t.shelf, '#FFC08F', 0.25)}"/>`;
      }
      // glass: a pale sheen
      s += `<path d="M${x + 16},${y + 16} L${x + 16 + w * 0.22},${y + 16} L${x + 16 + w * 0.06},${y + h - 16} L${x + 16},${y + h - 16}Z" fill="#fff" opacity="0.07"/><rect x="${x + w / 2 - 3}" y="${y + 16}" width="6" height="${h - 32}" fill="${t.shelf}"/>`;
      return s;
    };
    return `<defs><linearGradient id="sWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F1862"/><stop offset="0.6" stop-color="#2E2684"/><stop offset="1" stop-color="#3A3196"/></linearGradient>
      <linearGradient id="sFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B2373"/><stop offset="1" stop-color="#15114A"/></linearGradient>
      <radialGradient id="sLamp" cx="0.5" cy="0" r="1"><stop offset="0" stop-color="#FFD9A0" stop-opacity="0.55"/><stop offset="1" stop-color="#FFD9A0" stop-opacity="0"/></radialGradient></defs>
    <rect x="-300" y="-100" width="3900" height="1300" fill="url(#sWall)"/>
    <rect x="-300" y="905" width="3900" height="300" fill="url(#sFloor)"/><rect x="-300" y="900" width="3900" height="8" fill="#4A3FA8"/>
    <!-- high window on the left wall: morning light and neem shadows falling across the room -->
    <rect x="60" y="120" width="420" height="230" rx="16" fill="#151049"/><rect x="74" y="134" width="392" height="202" rx="10" fill="#FFCF96"/>
    <clipPath id="winClip"><rect x="74" y="134" width="392" height="202" rx="10"/></clipPath><g clip-path="url(#winClip)" opacity="0.9">${E.spray(60, 150, 0.3, 190, '#0D7060', 1.3)}${E.spray(300, 120, 0.9, 150, '#0A4E4A', 1.2)}${E.spray(480, 170, 2.6, 180, '#0D7060', 1.3)}${E.spray(200, 260, 0.1, 140, '#16A07A', 1)}</g>
    <rect x="262" y="134" width="12" height="202" fill="#151049"/><rect x="74" y="230" width="392" height="10" fill="#151049"/>
    <g filter="url(#g50)" opacity="0.32"><path d="M74,336 L466,336 L1300,1000 L500,1000Z" fill="#FFC890"/></g>
    ${cab(1150, 150, 500, 560, 31)}${cab(1670, 150, 500, 560, 32)}${cab(2190, 150, 230, 560, 33)}
    <!-- lamps -->
    ${[1370, 1900, 2560].map((x) => `<path d="M${x},-100 L${x},80" stroke="#120E3D" stroke-width="4"/><path d="M${x - 60},120 Q${x},50 ${x + 60},120Z" fill="#FFB86B"/><ellipse cx="${x}" cy="120" rx="60" ry="10" fill="#FFE6B8"/>${E.glow(x, 150, 220, '#FFC46B', 0.35)}<path d="M${x - 60},124 L${x - 320},900 L${x + 320},900 L${x + 60},124Z" fill="url(#sLamp)" opacity="0.35"/>`).join('')}
    <!-- cork notice board -->
    <g filter="url(#rs)"><rect x="2440" y="210" width="360" height="300" rx="14" fill="#B07A4A"/></g><rect x="2456" y="226" width="328" height="268" rx="8" fill="#C98F5A"/>
    ${[[2480, 250, 120, 90, '#F7F5EF', -4], [2620, 244, 140, 110, '#C9C7FF', 3], [2500, 370, 110, 100, '#8FE3C2', 2]].map(([x, y, w, h, c, a]) => `<g transform="rotate(${a} ${x + w / 2} ${y + h / 2})"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="4" fill="${c}"/>${[0, 1, 2].map((i) => `<rect x="${x + 12}" y="${y + 20 + i * 18}" width="${w - 24 - i * 14}" height="6" rx="3" fill="#5B5878" opacity="0.35"/>`).join('')}<circle cx="${x + w / 2}" cy="${y + 8}" r="6" fill="${b.ember}"/></g>`).join('')}
    <!-- storeroom doorway and curtain -->
    <rect x="2900" y="160" width="340" height="760" rx="20" fill="#120E3D"/>
    ${Array.from({ length: 7 }, (_, i) => `<path d="M${2910 + i * 46},170 q23,10 46,0 L${2956 + i * 46 + (i % 2 ? 6 : -4)},900 L${2910 + i * 46 + (i % 2 ? -4 : 6)},900Z" fill="${i % 2 ? '#5E3FB0' : '#6B4BC0'}"/>`).join('')}
    <rect x="2894" y="150" width="352" height="22" rx="8" fill="#B07A4A"/>
    <!-- Raj's corner wall: a calendar-free plain wall with a shelf of files -->
    <g filter="url(#rs)"><rect x="60" y="430" width="300" height="20" rx="6" fill="${t.shelf}"/></g>
    ${Array.from({ length: 7 }, (_, i) => `<rect x="${80 + i * 38}" y="${352 + (i % 3) * 6}" width="30" height="${78 - (i % 3) * 6}" rx="4" fill="${['#4C78CF', '#F0A92E', '#5EE0B0', '#C9C7FF'][i % 4]}" opacity="0.85"/>`).join('')}
    ${Array.from({ length: 12 }, () => `<circle cx="${E.f(r() * 3300)}" cy="${E.f(r() * 900)}" r="${E.f(30 + r() * 80)}" fill="#8B87F5" opacity="0.025"/>`).join('')}`;
  });
  // mid: desk, computer, register, printer, STOCK SHEET (between back wall and the actors behind it)
  const mid = E.use('shop-mid', () => `
    <!-- STOCK SHEET: Leela's printout pinned by the computer -->
    <g transform="rotate(2 ${S.stock[0] + 70} ${S.stock[1] + 110})"><rect x="${S.stock[0] - 4}" y="${S.stock[1] - 4}" width="148" height="208" rx="4" fill="#120E3D" opacity="0.4"/><rect x="${S.stock[0]}" y="${S.stock[1]}" width="140" height="200" rx="3" fill="#F4F1E6"/>
      <path d="M${S.stock[0] + 110},${S.stock[1] + 200} l30,-30 l0,30Z" fill="#D9D3BF"/>
      <text x="${S.stock[0] + 70}" y="${S.stock[1] + 34}" text-anchor="middle" font-family="Gabarito" font-weight="700" font-size="22" fill="#14123A">STOCK SHEET</text>
      ${Array.from({ length: 8 }, (_, i) => `<rect x="${S.stock[0] + 14}" y="${S.stock[1] + 54 + i * 17}" width="${60 + (i * 37) % 50}" height="6" rx="3" fill="#5B5878" opacity="0.45"/><rect x="${S.stock[0] + 100}" y="${S.stock[1] + 54 + i * 17}" width="24" height="6" rx="3" fill="#5B5878" opacity="0.45"/>`).join('')}
      <circle cx="${S.stock[0] + 70}" cy="${S.stock[1] + 8}" r="7" fill="${b.ember}"/></g>`);
  const desk = E.use('shop-desk', () => `
    <!-- billing desk -->
    <g filter="url(#rs)"><rect x="40" y="${S.deskTop}" width="990" height="26" rx="8" fill="#8A6AD6"/><rect x="60" y="${S.deskTop + 24}" width="950" height="250" rx="10" fill="#5A3FA8"/></g>
    ${[0, 1, 2].map((i) => `<rect x="${100 + i * 310}" y="${S.deskTop + 50}" width="230" height="190" rx="10" fill="#4C3496" opacity="0.8"/><rect x="${200 + i * 310}" y="${S.deskTop + 70}" width="40" height="8" rx="4" fill="#8A6AD6"/>`).join('')}
    <!-- old cream-grey desktop: a boxy monitor with tape across the top -->
    <g filter="url(#rs)"><rect x="${S.monitor[0] - 150}" y="${S.monitor[1] - 130}" width="300" height="250" rx="22" fill="#DCD6C4"/><path d="M${S.monitor[0] - 60},${S.monitor[1] + 118} L${S.monitor[0] + 60},${S.monitor[1] + 118} L${S.monitor[0] + 80},${S.deskTop} L${S.monitor[0] - 80},${S.deskTop}Z" fill="#C9C2AC"/></g>
    <rect x="${S.monitor[0] - 126}" y="${S.monitor[1] - 106}" width="252" height="186" rx="14" fill="#141A3A"/>
    <circle cx="${S.monitor[0] + 124}" cy="${S.monitor[1] + 102}" r="5" fill="#5EE0B0"/>
    <g transform="rotate(-4 ${S.monitor[0]} ${S.monitor[1] - 150})"><rect x="${S.monitor[0] - 118}" y="${S.monitor[1] - 166}" width="236" height="40" rx="3" fill="#F2E3B0" opacity="0.96"/>
      <text x="${S.monitor[0]}" y="${S.monitor[1] - 138}" text-anchor="middle" font-family="Kalam" font-weight="700" font-size="24" fill="#14123A">DO NOT SWITCH OFF</text></g>
    <!-- label printer -->
    <g filter="url(#rss)"><rect x="110" y="${S.deskTop - 70}" width="110" height="70" rx="12" fill="#3A3F7A"/></g><rect x="126" y="${S.deskTop - 58}" width="78" height="10" rx="4" fill="#141A3A"/><rect x="134" y="${S.deskTop - 64}" width="62" height="18" rx="2" fill="#fff"/>`);
  // counter front (in front of actors behind it)
  const counter = E.use('shop-counter', () => `
    <g filter="url(#rs)"><rect x="1060" y="${S.counterTop}" width="1720" height="30" rx="10" fill="${t.counterTop}"/><rect x="1080" y="${S.counterTop + 28}" width="1680" height="290" rx="12" fill="${t.counter}"/></g>
    ${Array.from({ length: 6 }, (_, i) => `<rect x="${1100 + i * 266}" y="${S.counterTop + 60}" width="240" height="200" rx="14" fill="#5A3FA8"/><rect x="${1110 + i * 266}" y="${S.counterTop + 70}" width="220" height="10" rx="5" fill="#8A6AD6" opacity="0.5"/>`).join('')}
    <rect x="1060" y="${S.counterTop}" width="1720" height="6" rx="3" fill="#C4B2FF" opacity="0.55"/>
    <!-- Leela's corner on the counter: label roll and the pink receipt book -->
    <g filter="url(#rss)"><circle cx="2350" cy="${S.counterTop - 24}" r="26" fill="#F7F5EF"/><rect x="2380" y="${S.counterTop - 22}" width="70" height="22" rx="4" fill="#FFB3C1"/></g><circle cx="2350" cy="${S.counterTop - 24}" r="9" fill="#C9C7FF"/>`);
  const register = E.prop.register(S.register);
  // the keyboard (dynamic: Meera pulls it towards her in c1-21); dx shifts it along the desk
  const keyboard = (dx = 0) => `<g transform="translate(${E.f(dx)} 0)"><g filter="url(#rss)"><path d="M${S.monitor[0] - 150},${S.deskTop - 4} L${S.monitor[0] + 150},${S.deskTop - 4} L${S.monitor[0] + 140},${S.deskTop - 24} L${S.monitor[0] - 140},${S.deskTop - 24}Z" fill="#CFC8B2"/></g>
    ${Array.from({ length: 12 }, (_, i) => `<rect x="${S.monitor[0] - 128 + i * 21.5}" y="${S.deskTop - 20}" width="16" height="6" rx="2" fill="#A8A08A"/>`).join('')}</g>`;
  const front = E.motes(14, 34, [200, 200, 2800, 700], '#FFD9A0', tt, 4, 0.45);
  return { back, mid, desk, counter, register, keyboard, front };
};
