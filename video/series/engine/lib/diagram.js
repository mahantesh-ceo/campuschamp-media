// Line by Line engine · diagram layer (screen space, HTML over the world): code tiles, the reader orb and
// beam, the output panel, arrows, Vox-style callouts and numbered captions, name tags, title and end cards.
// Ported from the approved animated sample style/d-signature/m-code-run.html (same sizes and colours).
// Every function returns { html, svg } pieces; E.ui.compose() stacks them. Text >= 32 px, code >= 34 px.
E.ui = {};
const op = (k) => E.f(E.clamp(k) * 100) / 100;

// Python syntax colouring (keyword/print amber, strings mint, numbers pink), as in the approved sample
E.py = (line) => {
  const out = []; let i = 0; const re = /(#.*$)|("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_]\w*\b)|(\s+)|(.)/y; let m;
  const kw = new Set(['print', 'if', 'else', 'elif', 'for', 'while', 'def', 'return', 'in', 'import', 'from', 'and', 'or', 'not', 'True', 'False', 'None', 'input', 'int', 'float', 'str', 'len', 'range']);
  while (i < line.length && (re.lastIndex = i, m = re.exec(line))) {
    const t = E.esc(m[0]);
    if (m[1]) out.push(`<span class="c">${t}</span>`); else if (m[2]) out.push(`<span class="s">${t}</span>`); else if (m[3]) out.push(`<span class="n">${t}</span>`);
    else if (m[4]) out.push(kw.has(m[4]) ? `<span class="k">${t}</span>` : t); else out.push(t);
    i = re.lastIndex;
  }
  return out.join('');
};

// code tiles: one rounded tile per line, numbered. o: { x, y, w, lines, gap, k (enter), active (index or -1), ran (lines already run) }
E.ui.codeTiles = (o) => {
  const gap = o.gap || 140, w = o.w || 1010; let html = '';
  o.lines.forEach((l, i) => {
    const a = E.clamp((o.k ?? 1) * o.lines.length - i * 0.6), act = o.active === i ? 1 : 0;
    const dim = o.active !== undefined && o.active >= 0 && o.active !== i && (o.ran || 0) > i;
    html += `<div class="tile" style="left:${o.x}px;top:${o.y + i * gap}px;width:${w}px;opacity:${op(a)};transform:translateX(${E.f((1 - E.ease.back(a)) * -60)}px) scale(${1 + 0.025 * act});${dim ? 'filter:brightness(.62) saturate(.7)' : ''}"><div class="num">${i + 1}</div><div class="code">${E.py(l)}</div></div>`;
  });
  return { html };
};
// the amber beam and the reader orb, at tile row y (screen px). k: visibility
E.ui.reader = (o) => {
  const k = E.clamp(o.k ?? 1), t = o.t || 0;
  return { html: `<div class="beam" style="left:${o.x - 12}px;top:${E.f(o.y - 12)}px;width:${(o.w || 1010) + 24}px;opacity:${op(k)}"></div>
    <div class="reader" style="left:${E.f(o.x - 78 + Math.sin(t * 3) * 3)}px;top:${E.f(o.y + 22 + Math.sin(t * 2.4) * 4)}px;opacity:${op(k)};transform:scale(${E.f(0.6 + 0.4 * E.ease.back(k))})"><i style="left:22px"></i><i style="left:41px"></i></div>` };
};
// output panel (mint header); lines type on: typed[i] = 0..1
E.ui.output = (o) => {
  const k = E.clamp(o.k ?? 1);
  const rows = (o.lines || []).map((l, i) => { const n = Math.floor(l.length * E.clamp(o.typed ? o.typed[i] : 1)); return `<div class="ol${o.error ? ' err' : ''}" style="top:${96 + i * 74}px">${E.esc(l.slice(0, n))}${n > 0 && n < l.length ? '▍' : ''}</div>`; }).join('');
  return { html: `<div class="out" style="left:${o.x}px;top:${o.y}px;width:${o.w || 600}px;height:${o.h || 396}px;opacity:${op(k)}"><div class="outh">${o.title || 'Output'}</div>${rows}</div>` };
};
// dashed amber arrow (screen space), drawn on with k, flowing with t
E.ui.arrow = (x1, y1, x2, y2, k = 1, t = 0, o = {}) => {
  if (k <= 0) return { svg: '' };
  const c = o.col || '#f59e0b', bend = o.bend ?? 70;
  return { svg: `<path d="M${x1} ${y1} C${x1 + bend} ${y1} ${x2 - bend} ${y2} ${x2} ${y2}" fill="none" stroke="${c}" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round" marker-end="url(#ah)" opacity="${op(k)}" style="stroke-dashoffset:${E.f(-t * 60)}"/>` };
};
// a cream Vox note box with an optional leader line to (tx, ty)
E.ui.note = (o) => {
  const k = E.clamp(o.k ?? 1); if (k <= 0) return { html: '' };
  return {
    html: `<div class="note" style="left:${o.x}px;top:${E.f(o.y + (1 - E.ease.back(k)) * 24)}px;opacity:${op(k * 1.6)}${o.w ? `;width:${o.w}px` : ''}">${o.html}</div>`,
    svg: o.to ? `<path d="M${o.from ? o.from[0] : o.x} ${o.from ? o.from[1] : o.y} L${o.to[0]} ${o.to[1]}" stroke="#FEF3C7" stroke-width="4" stroke-linecap="round" opacity="${op(k)}"/><circle cx="${o.to[0]}" cy="${o.to[1]}" r="8" fill="#FEF3C7" opacity="${op(k)}"/>` : '',
  };
};
// numbered step caption, bottom left (the series' Vox-style step label)
E.ui.caption = (o) => {
  const k = E.clamp(o.k ?? 1); if (k <= 0) return { html: '' };
  return { html: `<div class="cap" style="${o.x !== undefined ? `left:${o.x}px;` : ''}${o.bottom !== undefined ? `bottom:${o.bottom}px;` : ''}opacity:${op(k)};transform:translateY(${E.f((1 - E.ease.io(k)) * 16)}px)"><span class="c">${o.n}</span>${E.esc(o.text)}</div>` };
};
// a character name tag: label box with a leader line and a dot on the character
E.ui.nameTag = (o) => {
  const k = E.clamp(o.k ?? 1); if (k <= 0) return { html: '', svg: '' };
  const lk = E.clamp(k * 2), bk = E.clamp(k * 2 - 0.6);
  const [tx, ty] = o.to, [bx, by] = [o.x, o.y];
  const ex = E.lerp(tx, bx, E.ease.out(lk)), ey = E.lerp(ty, by, E.ease.out(lk));
  return {
    svg: `<circle cx="${tx}" cy="${ty}" r="${E.f(10 * E.ease.back(lk))}" fill="${o.col || '#FFD166'}"/><circle cx="${tx}" cy="${ty}" r="${E.f(22 * lk)}" fill="none" stroke="${o.col || '#FFD166'}" stroke-width="3" opacity="${op(1 - lk * 0.6)}"/>
      <path d="M${tx} ${ty} L${E.f(ex)} ${E.f(ey)}" stroke="${o.col || '#FFD166'}" stroke-width="4" stroke-linecap="round"/>`,
    html: `<div class="name ${o.side === 'left' ? 'l' : ''}" style="left:${bx}px;top:${by}px;opacity:${op(bk)};transform:translate(${o.side === 'left' ? '-100%' : '0'},-50%) translateX(${E.f((1 - E.ease.out(bk)) * (o.side === 'left' ? 30 : -30))}px)">
      <div class="nm">${E.esc(o.name)}</div>${o.role ? `<div class="rl">${E.esc(o.role)}</div>` : ''}</div>`,
  };
};
// title card: series, chapter/episode line, episode title
E.ui.title = (o) => {
  const k = E.clamp(o.k ?? 1); if (k <= 0) return { html: '' };
  const a = E.clamp(k * 1.6), b = E.clamp(k * 1.6 - 0.3), c = E.clamp(k * 1.6 - 0.6);
  return { html: `<div class="titlecard" style="opacity:${op(o.out ?? 1)}">
    <div class="tc-series" style="opacity:${op(a)};transform:translateY(${E.f((1 - E.ease.out(a)) * 20)}px);letter-spacing:${E.f(0.32 - 0.1 * E.ease.out(a))}em">LINE BY LINE</div>
    <div class="tc-ep" style="opacity:${op(b)}">${E.esc(o.ep)}</div>
    <div class="tc-title" style="opacity:${op(c)};transform:translateY(${E.f((1 - E.ease.out(c)) * 24)}px)">${E.esc(o.title)}</div></div>` };
};
E.ui.endCard = (o) => {
  const k = E.clamp(o.k ?? 1); if (k <= 0) return { html: '' };
  const b = E.clamp(k * 1.5 - 0.4);
  return { html: `<div class="endcard" style="opacity:${op(k)}"><div class="ec-next" style="opacity:${op(b)};transform:translateY(${E.f((1 - E.ease.out(b)) * 20)}px)">Next</div>
    <div class="ec-title" style="opacity:${op(b)};transform:translateY(${E.f((1 - E.ease.out(b)) * 30)}px)">${E.esc(o.next)}</div><div class="ec-series" style="opacity:${op(b)}">LINE BY LINE · ${E.esc(o.ep)}</div></div>` };
};
E.ui.compose = (parts) => {
  const html = parts.map((p) => p.html || '').join(''), svg = parts.map((p) => p.svg || '').join('');
  return `${svg ? `<svg class="uis" width="1920" height="1080" viewBox="0 0 1920 1080"><defs><marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#f59e0b"/></marker></defs>${svg}</svg>` : ''}${html}`;
};
// CSS for the diagram layer (injected once by the stage)
E.ui.css = `
#ui{position:absolute;inset:0;pointer-events:none;font-family:Lexend,sans-serif;color:#eef0ff}
#ui .uis{position:absolute;left:0;top:0}
.tile{position:absolute;height:116px;border-radius:26px;background:linear-gradient(#1c2058,#151946);box-shadow:inset 0 0 0 2px rgba(129,140,248,.28),0 18px 40px rgba(5,8,30,.45);display:flex;align-items:center;transform-origin:left center}
.num{width:64px;height:64px;margin:0 30px 0 26px;border-radius:50%;background:#312e81;color:#c7d2fe;display:grid;place-items:center;font:700 34px Gabarito}
.code{font:500 37px "JetBrains Mono",monospace;white-space:pre;color:#e2e8f0}
.k{color:#fbbf24}.s{color:#6ee7b7}.n{color:#f9a8d4}.c{color:#8b92c9}
.beam{position:absolute;height:140px;border-radius:32px;box-shadow:0 0 0 4px #f59e0b,0 0 40px 8px rgba(245,158,11,.55),inset 0 0 60px rgba(251,191,36,.18)}
.reader{position:absolute;width:72px;height:72px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff7d6,#fbbf24 45%,#f97316);box-shadow:0 0 40px 12px rgba(251,191,36,.55)}
.reader i{position:absolute;top:26px;width:9px;height:14px;border-radius:5px;background:#3b1d06}
.out{position:absolute;border-radius:30px;background:linear-gradient(#10143a,#0c0f2c);box-shadow:inset 0 0 0 2px rgba(110,231,183,.35),0 24px 60px rgba(0,0,0,.45)}
.outh{position:absolute;left:36px;top:26px;font:600 32px Lexend;color:#6ee7b7}
.ol{position:absolute;left:36px;font:500 36px "JetBrains Mono",monospace;color:#fef3c7;white-space:pre}.ol.err{color:#F0524F}
.note{position:absolute;white-space:nowrap;padding:14px 24px;border-radius:18px;background:#fef3c7;color:#1e1b4b;font:600 34px/1.3 Lexend;box-shadow:0 12px 30px rgba(0,0,0,.35)}
.note b{font-family:"JetBrains Mono";color:#be185d}
.cap{position:absolute;left:120px;bottom:96px;font:500 40px Lexend;color:#eef0ff;text-shadow:0 2px 18px rgba(14,11,46,.85)}
.cap .c{display:inline-grid;place-items:center;width:58px;height:58px;border-radius:50%;background:#f59e0b;color:#1e1b4b;font:700 32px Gabarito;margin-right:18px;vertical-align:middle;text-shadow:none}
.name{position:absolute;padding:14px 26px 16px;border-radius:20px;background:rgba(14,11,46,.82);box-shadow:inset 0 0 0 2px rgba(255,209,102,.5),0 14px 40px rgba(5,8,30,.45);white-space:nowrap}
.name .nm{font:700 46px/1.05 Gabarito;color:#fff;letter-spacing:.01em}.name .rl{font:500 32px Lexend;color:#C9C7FF;margin-top:4px}
.titlecard{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.tc-series{font:800 40px Gabarito;color:#FFD166;letter-spacing:.3em}
.tc-ep{font:500 36px Lexend;color:#C9C7FF;margin-top:22px}
.tc-title{font:800 112px/1.05 Gabarito;color:#fff;margin-top:18px;letter-spacing:-.01em;text-shadow:0 8px 60px rgba(79,70,229,.6)}
.endcard{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:radial-gradient(1200px 800px at 50% 40%,#2a2770 0%,#171a4a 50%,#0b1023 100%)}
.ec-next{font:600 40px Lexend;color:#FFD166;letter-spacing:.12em;text-transform:uppercase}
.ec-title{font:800 96px/1.08 Gabarito;color:#fff;margin-top:20px}
.ec-series{font:600 34px Lexend;color:#a5b4fc;margin-top:40px;letter-spacing:.1em}
`;
