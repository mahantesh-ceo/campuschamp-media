"""Minimal, Apple-style line artwork for the B M Patil proposal (pure SVG, no external images)."""
INK, GREY, LINE, BLUE, BLUE2 = "#1d1d1f", "#86868b", "#d2d2d7", "#0071e3", "#5e5ce6"
GRAD = f'''<defs><linearGradient id="g{{id}}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{BLUE2}"/></linearGradient></defs>'''

def svg(w, h, body, cls=""):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" fill="none" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'

def grad(i):
    return GRAD.replace("{id}", str(i))

def hero_art():
    """A precise chip with traces: the 'brain' of the lab."""
    traces = []
    for k in range(5):
        y = 58 + k * 16
        traces.append(f'<path d="M20 {y} H70 l8 {(-1)**k*6} H96" stroke="{LINE}" stroke-width="1.3"/><circle cx="20" cy="{y}" r="2.4" fill="{LINE}"/>')
        traces.append(f'<path d="M244 {y} H194 l-8 {(-1)**k*6} H168" stroke="{LINE}" stroke-width="1.3"/><circle cx="244" cy="{y}" r="2.4" fill="{LINE}"/>')
    for k in range(4):
        x = 108 + k * 16
        traces.append(f'<path d="M{x} 18 V44" stroke="{LINE}" stroke-width="1.3"/><circle cx="{x}" cy="18" r="2.4" fill="{LINE}"/>')
        traces.append(f'<path d="M{x} 166 V140" stroke="{LINE}" stroke-width="1.3"/><circle cx="{x}" cy="166" r="2.4" fill="{LINE}"/>')
    pins = "".join(f'<rect x="{102+k*12}" y="44" width="4" height="8" rx="1" fill="{GREY}"/><rect x="{102+k*12}" y="132" width="4" height="8" rx="1" fill="{GREY}"/>' for k in range(6))
    pins += "".join(f'<rect x="88" y="{68+k*12}" width="8" height="4" rx="1" fill="{GREY}"/><rect x="168" y="{68+k*12}" width="8" height="4" rx="1" fill="{GREY}"/>' for k in range(5))
    return svg(264, 184, f'''{grad(1)}
      {''.join(traces)}{pins}
      <rect x="96" y="52" width="72" height="80" rx="14" style="fill:#1d1d1f"/>
      <rect x="104" y="60" width="56" height="64" rx="9" stroke="url(#g1)" stroke-width="1.6"/>
      <text x="132" y="98" text-anchor="middle" font-family="Inter" font-weight="700" font-size="22" style="fill:#ffffff" stroke="none">AI</text>
    ''', cls="hero-art")

def _ico(body, gid):
    return svg(36, 36, grad(gid) + body, cls="gicon")

def icon(kind):
    s = f'stroke="{INK}" stroke-width="1.6"'
    a = f'stroke="url(#g{{}})" stroke-width="1.8"'
    ids = {"ct": 11, "code": 12, "robot": 13, "ai": 14, "data": 15, "iot": 16}
    g = ids[kind]; a = a.format(g)
    body = {
     "ct": f'<rect x="4" y="5" width="10" height="8" rx="2.5" {s}/><rect x="22" y="14" width="10" height="8" rx="2.5" {a}/><rect x="4" y="23" width="10" height="8" rx="2.5" {s}/><path d="M14 9 H27 V14 M27 22 V27 H14" {s}/>',
     "code": f'<path d="M12 10 L5 18 L12 26" {s}/><path d="M24 10 L31 18 L24 26" {s}/><path d="M20.5 7 L15.5 29" {a}/>',
     "robot": f'<rect x="7" y="11" width="22" height="17" rx="5" {s}/><path d="M18 11 V6" {s}/><circle cx="18" cy="5" r="1.6" {a}/><circle cx="13.5" cy="19" r="1.8" {a}/><circle cx="22.5" cy="19" r="1.8" {a}/><path d="M4 17 V22 M32 17 V22" {s}/>',
     "ai": f'<path d="M18 4 l2.6 8.4 L29 15 l-8.4 2.6 L18 26 l-2.6 -8.4 L7 15 l8.4 -2.6 Z" {a}/><path d="M28 24 l1 3 l3 1 l-3 1 l-1 3 l-1 -3 l-3 -1 l3 -1 Z" {s}/>',
     "data": f'<path d="M5 31 H31" {s}/><path d="M9 26 V20 M15 26 V14 M21 26 V17 M27 26 V8" stroke-width="3" stroke="{INK}"/><path d="M8 15 L15 9 L21 12 L28 4" {a}/>',
     "iot": f'<circle cx="18" cy="24" r="3" {a}/><path d="M11 17 a10 10 0 0 1 14 0" {s}/><path d="M6.5 12.5 a16 16 0 0 1 23 0" {s}/><path d="M18 27 V32" {s}/>',
    }[kind]
    return _ico(body, g)

def tier_art(t):
    s = f'stroke="{INK}" stroke-width="1.5"'
    a = f'stroke="url(#g2{t})" stroke-width="1.8"'
    if t == 1:
        body = f'<rect x="6" y="14" width="16" height="16" rx="4" {s}/><rect x="26" y="14" width="16" height="16" rx="4" {a}/><rect x="16" y="34" width="16" height="16" rx="4" {s}/>'
    elif t == 2:
        body = (f'<rect x="12" y="12" width="28" height="28" rx="7" {s}/><rect x="18" y="18" width="16" height="16" rx="4" {a}/>'
                + "".join(f'<path d="M{18+k*8} 12 V6 M{18+k*8} 40 V46 M12 {18+k*8} H6 M40 {18+k*8} H46" {s}/>' for k in range(3)))
    else:
        body = (f'<path d="M26 6 l4 12 l12 4 l-12 4 l-4 12 l-4 -12 l-12 -4 l12 -4 Z" {a}/>'
                f'<path d="M42 36 l1.6 4.4 l4.4 1.6 l-4.4 1.6 l-1.6 4.4 l-1.6 -4.4 l-4.4 -1.6 l4.4 -1.6 Z" {s}/><path d="M10 38 l1 3 l3 1 l-3 1 l-1 3 l-1 -3 l-3 -1 l3 -1 Z" {s}/>')
    return svg(52, 52, grad(f"2{t}") + body, cls="tier-art")

def journey_art():
    nodes, x0, dx = [], 40, 80
    for i, c in enumerate(range(3, 11)):
        x = x0 + i * dx
        hi = c in (9, 10)
        nodes.append(f'<circle cx="{x}" cy="46" r="{7 if hi else 5.5}" fill="{"url(#g3)" if hi else "#fff"}" stroke="{"none" if hi else INK}" stroke-width="1.5"/>'
                     f'<text x="{x}" y="76" text-anchor="middle" font-family="Inter" font-size="15" font-weight="{700 if hi else 500}" fill="{INK}" stroke="none">{c}</text>')
    brackets = ""
    for (a, b, label) in ((0, 2, "Think & code"), (3, 5, "Build robots"), (6, 7, "AI & data science")):
        xa, xb = x0 + a * dx - 14, x0 + b * dx + 14
        brackets += (f'<path d="M{xa} 24 V20 H{xb} V24" stroke="{GREY}" stroke-width="1"/>'
                     f'<text x="{(xa+xb)/2}" y="13" text-anchor="middle" font-family="Inter" font-size="9.5" font-weight="600" fill="{GREY}" stroke="none" letter-spacing=".6">{label.upper()}</text>')
    return svg(640, 86, grad(3) + f'<path d="M{x0} 46 H{x0+7*dx}" stroke="{LINE}" stroke-width="2"/>'
               f'<path d="M{x0+6*dx} 46 H{x0+7*dx}" stroke="url(#g3)" stroke-width="2.4"/>' + brackets + "".join(nodes)
               + f'<text x="0" y="76" font-family="Inter" font-size="9" fill="{GREY}" stroke="none">CLASS</text>', cls="journey-art")

def lab_plan():
    def zone(x, y, w, h, title, sub, accent=False):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{"#eef5fe" if accent else "#f5f5f7"}" stroke="{BLUE if accent else LINE}" stroke-width="1"/>'
                f'<text x="{x+8}" y="{y+15}" font-family="Inter" font-size="8.4" font-weight="700" fill="{INK}" stroke="none">{title}</text>'
                f'<text x="{x+8}" y="{y+26}" font-family="Inter" font-size="6.8" fill="{GREY}" stroke="none">{sub}</text>')
    tables = "".join(f'<rect x="{20+(i%2)*60}" y="{50+(i//2)*58}" width="48" height="28" rx="6" fill="#fff" stroke="{INK}" stroke-width="1"/>'
                     + "".join(f'<circle cx="{26+(i%2)*60+k*12}" cy="{86+(i//2)*58}" r="3" fill="none" stroke="{GREY}" stroke-width="1"/>' for k in range(4))
                     for i in range(4))
    return svg(300, 190, f'''
      <rect x="1" y="1" width="298" height="188" rx="12" fill="#fff" stroke="{INK}" stroke-width="1.4"/>
      {zone(10, 10, 126, 170, "Robotics benches", "4 tables · groups of 10")}{tables}
      {zone(146, 10, 144, 62, "AI & Data corner", "Laptops · AI cameras · data kits", True)}
      {"".join(f'<rect x="{160+k*42}" y="44" width="30" height="19" rx="3" fill="#fff" stroke="{BLUE}" stroke-width="1"/>' for k in range(3))}
      {zone(146, 80, 70, 56, "Junior zone", "Floor robots, mats")}
      {zone(222, 80, 68, 56, "Storage", "Labelled kit boxes")}
      {zone(146, 144, 144, 36, "Safety corner", "Extinguisher · first aid · posters")}
      <path d="M128 189 H160" stroke="#fff" stroke-width="3"/><path d="M128 189 A32 32 0 0 1 160 157" stroke="{GREY}" stroke-width="1" stroke-dasharray="2 2"/>
    ''', cls="lab-plan")

def prob_icon(i):
    s = f'stroke="{INK}" stroke-width="1.6"'
    a = f'stroke="url(#g4{i})" stroke-width="1.8"'
    body = [
      f'<rect x="4" y="6" width="20" height="18" rx="4" {s}/><path d="M4 12 H24 M10 3 V8 M18 3 V8" {s}/><circle cx="14" cy="18" r="2" {a}/>',
      f'<circle cx="12" cy="9" r="4.5" {s}/><path d="M3 25 c0 -6 4 -9 9 -9 s9 3 9 9" {s}/><path d="M22 6 a3 3 0 1 1 3 3 v2" {a}/><circle cx="25" cy="15" r=".6" {a}/>',
      f'<path d="M14 3 L25 9 V20 L14 26 L3 20 V9 Z" {s}/><path d="M3 9 L14 15 L25 9 M14 15 V26" {a}/>',
      f'<circle cx="14" cy="14" r="11" {s}/><path d="M14 8 V14 L18 17" {a}/>',
    ][i]
    return svg(28, 28, grad(f"4{i}") + body, cls="picon")
