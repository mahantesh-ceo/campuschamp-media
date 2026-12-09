// Line by Line engine · stage: turns an episode (shots as data + small draw functions) into frames.
// An episode registers E.EP = { shots: [...], sfx() } where each shot is
//   { id, from: beatId, off: seconds (start offset from that beat's start), xfade: seconds, dip: bool,
//     draw(t, ctx) -> { world: svg (in world coords), cam: {x, y, z} | null, ui: [diagram parts], grade } }
// A shot runs from its start until the next shot starts. Cross-fades overlap the two shots.

// camera: centre (x, y) of the view in world coords at zoom z. p < 1 moves a layer less (parallax);
// ref is the point that stays put for p.
E.camT = (cam, p = 1, ref = [960, 540]) => {
  const x = ref[0] + (cam.x - ref[0]) * p, y = ref[1] + (cam.y - ref[1]) * p, z = 1 + (cam.z - 1) * p;
  return `translate(960 540) scale(${E.f(z * 1000) / 1000}) translate(${E.f(-x)} ${E.f(-y)})`;
};
E.layer = (svg, cam, p = 1, ref) => `<g transform="${E.camT(cam, p, ref)}">${svg}</g>`;
// world point -> screen point for a camera (for UI anchored to the world)
E.toScreen = (pt, cam) => [960 + (pt[0] - cam.x) * cam.z, 540 + (pt[1] - cam.y) * cam.z];
// camera move helper: keyframes [[time, {x,y,z}], ...] eased between
E.camPath = (t, keys, ease = 'io') => {
  if (t <= keys[0][0]) return { ...keys[0][1] };
  for (let i = 1; i < keys.length; i++) {
    if (t <= keys[i][0]) { const a = keys[i - 1], b = keys[i], k = E.ease[b[2] || ease](E.seg(t, a[0], b[0])); return { x: E.lerp(a[1].x, b[1].x, k), y: E.lerp(a[1].y, b[1].y, k), z: E.lerp(a[1].z, b[1].z, k) }; }
  }
  return { ...keys.at(-1)[1] };
};
// gentle hand-held drift so no frame is ever dead still
E.drift = (cam, t, amt = 1) => ({ x: cam.x + E.noise(t * 0.25, 7) * 6 * amt, y: cam.y + E.noise(t * 0.21, 8) * 4 * amt, z: cam.z * (1 + E.noise(t * 0.17, 9) * 0.004 * amt) });

E.stage = {
  shots: [],
  setup(tl, ep) {
    E.setTimeline(tl);
    E.EP = ep;
    // a beat-anchored shot starts its crossfade half a fade early (inside the previous beat's closing hold),
    // so the new picture has fully arrived by the time the voice for its beat begins
    const sh = ep.shots.map((s, i) => ({ ...s, start: s.at ? s.at() : Math.max(0, E.at(s.from, 'start', s.off || 0) - (i > 0 && !s.dip ? (s.xfade || 0) * 0.5 : 0)) }));
    sh.sort((a, b) => a.start - b.start);
    sh.forEach((s, i) => { s.end = i < sh.length - 1 ? sh[i + 1].start : tl.duration; });
    this.shots = sh;
    const st = document.createElement('style'); st.textContent = E.ui.css; document.head.appendChild(st);
    document.getElementById('static').innerHTML = E.defs();
  },
  shotAt(t) { let i = this.shots.findIndex((s) => t >= s.start && t < s.end); if (i < 0) i = t < this.shots[0].start ? 0 : this.shots.length - 1; return i; },
  drawShot(s, t) {
    const r = s.draw(t - s.start, { t, shot: s, local: t - s.start, dur: s.end - s.start }) || {};
    return r;
  },
  frame(t) {
    E._uid = 0;
    const i = this.shotAt(t), s = this.shots[i];
    const parts = [];
    const xf = s.xfade || 0, lt = t - s.start;
    if (i > 0 && xf > 0 && lt < xf) {
      const prev = this.shots[i - 1];
      const k = E.ease.io(lt / xf);
      if (s.dip) { // dip through the dark: the old shot fades out over the first half, the new in over the second
        if (k < 0.5) parts.push({ r: this.drawShot(prev, t), o: 1 - k * 2 }); else parts.push({ r: this.drawShot(s, t), o: (k - 0.5) * 2 });
      } else { parts.push({ r: this.drawShot(prev, t), o: 1 }); parts.push({ r: this.drawShot(s, t), o: k }); }
    } else parts.push({ r: this.drawShot(s, t), o: 1 });
    const world = parts.map((p) => `<g opacity="${E.f(p.o * 1000) / 1000}">${p.r.world || ''}</g>`).join('');
    document.getElementById('scene').innerHTML = world;
    document.getElementById('ui').innerHTML = parts.map((p) => `<div style="position:absolute;inset:0;opacity:${E.f(p.o * 1000) / 1000}">${E.ui.compose(p.r.ui || [])}</div>`).join('');
    // fade from/to black at the very start and end
    const fade = Math.max(1 - E.seg(t, 0, 0.6), E.seg(t, E.TL.duration - 0.8, E.TL.duration));
    document.getElementById('fade').style.opacity = E.f(fade * 1000) / 1000;
  },
  sfx() { return E.EP.sfx ? E.EP.sfx().filter((e) => e.t >= 0 && e.t < E.TL.duration).sort((a, b) => a.t - b.t) : []; },
};
