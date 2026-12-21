# Home page hero, 5 new three.js tracing designs: ma globe, mb ledger tunnel, mc fund-flow rivers, md lens through noise, me evidence board
import pathlib, json
HERE = pathlib.Path(__file__).resolve().parent
exec((HERE.parent / 's20' / 'lib.py').read_text())
ns12, ns14 = load(HERE)
HEX = ns12['HEX']

COMMON = r"""
const hGeo = (n, d) => { const g = new THREE.CylinderGeometry(n, n, n * (d || .42), 6, 1); g.rotateX(Math.PI / 2); return g; };
const mat = (c, e, ei) => new THREE.MeshPhysicalMaterial({ color:c || 0x1a1f27, metalness:.38, roughness:.46, clearcoat:.4, clearcoatRoughness:.45, emissive:e || 0, emissiveIntensity:ei || 0 });
const mkTex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  const r = { g:c.getContext('2d'), t, draw:(...a) => { r.g.clearRect(0, 0, w, h); draw(r.g, ...a); t.needsUpdate = true; } }; return r; };
const COL = { r:0xff4b3e, a:0xF2A93B, g:0x3FCB7E, b:0x7FB2FF, n:0x8D97A5 };
const addDust = () => { const g = new THREE.BufferGeometry(), p = []; for (let i = 0; i < 420; i++) p.push((rnd() - .5) * 44, (rnd() - .5) * 28, -4 - rnd() * 16); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3));
  const d = new THREE.Points(g, new THREE.PointsMaterial({ color:0x6b7684, size:.05, transparent:true, opacity:.7 })); scene.add(d); return d; };
const lights = () => { scene.add(new THREE.AmbientLight(0xffffff, .5)); const k = new THREE.DirectionalLight(0xffffff, 1.05); k.position.set(-6, 8, 12); scene.add(k);
  const r = new THREE.DirectionalLight(0x7FB2FF, .55); r.position.set(8, -4, -8); scene.add(r); };
let base = { cz:17, x:0, y:0, s:1 };
const stdLayout = (w, h, o) => { if (w < 861) { const cz = 18, upp = 2 * cz * Math.tan(19 * Math.PI / 180) / h; base = { cz, x:o.mx || 0, y:(h / 2 - (h - o.above)) * upp, s:Math.min(o.smax || .75, o.px * upp / o.rad) }; }
  else base = { cz:17, x:w < 1200 ? o.x - .5 : o.x, y:o.y || 0, s:w < 1200 ? o.s * .88 : o.s }; };
const stdCam = () => { camera.position.set(sx * 1.6, -sy * .9, base.cz); camera.lookAt(base.x * .35, 0, 0); };
const drawTube = (geo, k) => geo.setDrawRange(0, Math.floor(geo.index.count * Math.min(Math.max(k, 0), 1) / 3) * 3);
const WP = new THREE.Vector3();
"""

# ---------------------------------------------------------------- MA: globe
SCENE_MA = COMMON + r"""
scene.fog = new THREE.Fog(0x0F1216, 18, 46); lights();
const G = new THREE.Group(); scene.add(G); const GL = new THREE.Group(); G.add(GL);
const R = 4, D2R = Math.PI / 180;
const ll = (lat, lon, r) => { const p = (90 - lat) * D2R, t = (lon + 180) * D2R; return new THREE.Vector3(-r * Math.sin(p) * Math.cos(t), r * Math.cos(p), r * Math.sin(p) * Math.sin(t)); };
const land = [], sea = []; const N = 5200;
for (let i = 0; i < N; i++) { const y = 1 - i / (N - 1) * 2, rr = Math.sqrt(1 - y * y), th = i * 2.399963; const x = Math.cos(th) * rr, z = Math.sin(th) * rr;
  const lat = Math.asin(y) / D2R, lon = Math.atan2(z, -x) / D2R - 180;
  const f = Math.sin(lon * D2R * 2.1 + 1) * Math.cos(lat * D2R * 2.6) + .65 * Math.sin(lat * D2R * 5.2 + lon * D2R * 1.4) + .35 * Math.cos(lon * D2R * 5 - lat * D2R * 3);
  (f > .32 ? land : sea).push(x * R, y * R, z * R); }
const pts = (a, c, s, o) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3)); return new THREE.Points(g, new THREE.PointsMaterial({ color:c, size:s, transparent:true, opacity:o })); };
GL.add(pts(land, 0x7b8693, .065, .95), pts(sea, 0x2a313a, .04, .8));
GL.add(new THREE.Mesh(new THREE.SphereGeometry(R * .985, 64, 48), new THREE.MeshBasicMaterial({ color:0x0F1216 })));
const atm = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff5a4e, transparent:true, opacity:.16, blending:THREE.AdditiveBlending, depthWrite:false })); atm.scale.setScalar(R * 3.1); G.add(atm);
[0, 1].forEach(k => { const m = new THREE.Mesh(new THREE.TorusGeometry(R * (1.18 + k * .1), .01, 6, 200), new THREE.MeshBasicMaterial({ color:0x2c333c, transparent:true, opacity:.8 })); m.rotation.set(Math.PI / 2 + .35, 0, k * .5); G.add(m); });
const ROUTE = [['Your wallet', 'b', 30, -150], ['Scam address', 'r', 50, -123], ['Hop 1', 'n', 16, -106], ['Mixer detected', 'a', 44, -86], ['Bridge', 'n', 8, -63], ['Exchange identified', 'g', 36, -38]];
const nodes = ROUTE.map(([n, c, la, lo]) => { const p = ll(la, lo, R * 1.01); const g = new THREE.Group(); g.position.copy(p); g.lookAt(p.clone().multiplyScalar(2));
  const m = new THREE.Mesh(hGeo(.24, .6), mat(0x1a1f27, COL[c], .9)); const ring = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints([...Array(6)].map((_, i) => new THREE.Vector3(Math.sin(i * Math.PI / 3) * .42, -Math.cos(i * Math.PI / 3) * .42, 0))), new THREE.LineBasicMaterial({ color:COL[c], transparent:true, opacity:0 }));
  const tg = tag(n, c === 'n' ? '' : c === 'b' ? '' : c); tg.position.set(0, 0, .55); g.add(m, ring, tg); g.scale.setScalar(.0001); GL.add(g); return { g, ring, el:tg.element }; });
const arcs = [];
for (let i = 0; i < ROUTE.length - 1; i++) { const a = nodes[i].g.position, b = nodes[i + 1].g.position; const mid = a.clone().add(b).multiplyScalar(.5); mid.setLength(R + a.distanceTo(b) * .42);
  const cv = new THREE.QuadraticBezierCurve3(a, mid, b); const geo = new THREE.TubeGeometry(cv, 64, .03, 6, false); geo.setDrawRange(0, 0);
  GL.add(new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color:COL[ROUTE[i + 1][1]], toneMapped:false })));
  const cm = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xffffff, transparent:true, opacity:0, blending:THREE.AdditiveBlending, depthWrite:false })); cm.scale.setScalar(.5); GL.add(cm);
  arcs.push({ cv, geo, cm }); }
const dust = addDust();
const layout = (w, h) => { stdLayout(w, h, { x:5.6, y:0, s:.92, above:240, px:135, rad:4.6, smax:.7 }); G.scale.setScalar(base.s); };
const T0 = 1, STEP = 1.25;
const tick = t => {
  GL.rotation.set(.32, Math.sin(t * .12) * .2 + sx * .25, 0);
  nodes.forEach((n, i) => { const at = i === 0 ? .6 : T0 + (i - 1) * STEP + 1.05; const k = ease((t - at) / .5); n.g.scale.setScalar(Math.max(k, .0001));
    const u = ((t - at) * .7) % 1; n.ring.scale.setScalar(1 + u * 1.6); n.ring.material.opacity = k * (1 - u) * .9;
    n.g.getWorldPosition(WP); n.el.classList.toggle('on', k > .5 && WP.z - G.position.z > -.5); });
  arcs.forEach((a, i) => { const s = T0 + i * STEP, k = (t - s) / 1.05; drawTube(a.geo, ease(k));
    if (k > 0 && k < 1) { a.cm.position.copy(a.cv.getPoint(ease(k))); a.cm.material.opacity = 1; }
    else if (k >= 1) { const u = ((t - s) * .35 + i * .2) % 1; a.cm.position.copy(a.cv.getPoint(u)); a.cm.material.opacity = Math.sin(u * Math.PI) * .9; } else a.cm.material.opacity = 0; });
  atm.material.opacity = .13 + Math.sin(t * 1.3) * .03; dust.rotation.y = Math.sin(t * .05) * .08;
  G.position.set(base.x, base.y, 0); G.rotation.set(-sy * .12, sx * .2, 0); stdCam();
};
"""

# ---------------------------------------------------------------- MB: ledger tunnel
SCENE_MB = COMMON + r"""
scene.fog = new THREE.Fog(0x0F1216, 14, 58);
scene.add(new THREE.AmbientLight(0xffffff, .6)); const k2 = new THREE.DirectionalLight(0xffffff, .9); k2.position.set(-4, 6, 10); scene.add(k2);
const G = new THREE.Group(); scene.add(G); const TN = new THREE.Group(); G.add(TN);
const lamp = new THREE.PointLight(0xffffff, 60, 40, 1.4); lamp.position.set(0, 0, 9); G.add(lamp);
const redL = new THREE.PointLight(0xff4b3e, 0, 14, 1.6); G.add(redL);
const RINGS = 30, PER = 14, RAD = 5.2, GAP = 1.75;
const tGeo = new THREE.CylinderGeometry(.74, .74, .16, 6); tGeo.rotateX(Math.PI / 2);
const inst = new THREE.InstancedMesh(tGeo, new THREE.MeshPhysicalMaterial({ color:0xffffff, metalness:.35, roughness:.5, clearcoat:.4 }), RINGS * PER);
const dm = new THREE.Object3D(), tz = [], flick = [];
for (let r = 0, k = 0; r < RINGS; r++) for (let j = 0; j < PER; j++, k++) { const a = j / PER * Math.PI * 2 + r * .19; dm.position.set(Math.cos(a) * RAD, Math.sin(a) * RAD, 6 - r * GAP);
  dm.lookAt(0, 0, dm.position.z); dm.updateMatrix(); inst.setMatrixAt(k, dm.matrix); tz.push(dm.position.z); flick.push(rnd() < .07 ? rnd() * 6 : -1); }
TN.add(inst);
const tp = []; for (let k = 0; k <= 60; k++) { const z = 3 - k * .78; tp.push(new THREE.Vector3(Math.sin(k * .16) * 1.5, Math.cos(k * .16) * 1.5 - .4, z)); }
const cv = new THREE.CatmullRomCurve3(tp);
G.add(new THREE.Mesh(new THREE.TubeGeometry(cv, 400, .035, 6, false), new THREE.MeshBasicMaterial({ color:0x4a525d, transparent:true, opacity:.8 })));
const hot = new THREE.Mesh(new THREE.TubeGeometry(cv, 400, .06, 8, false), new THREE.MeshBasicMaterial({ color:0xff5a4e, toneMapped:false })); G.add(hot);
const TR = 18, trail = [...Array(TR)].map((_, i) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:i ? 0xff5a4e : 0xffffff, transparent:true, blending:THREE.AdditiveBlending, depthWrite:false })); s.scale.setScalar(i ? .9 - i * .04 : 1.1); G.add(s); return s; });
const STOPS = [[.03, 'Your wallet', ''], [.14, 'Scam address', 'r'], [.29, 'Hop 3', ''], [.47, 'Mixer detected', 'a'], [.7, 'Exchange identified', 'g']];
const stops = STOPS.map(([u, n, c]) => { const o = tag(n, c); o.position.copy(cv.getPointAt(u)); o.position.y += .5; G.add(o);
  const m = new THREE.Mesh(hGeo(.22, .5), mat(0x1a1f27, c === 'g' ? COL.g : c === 'a' ? COL.a : COL.r, .9)); m.position.copy(cv.getPointAt(u)); G.add(m); return { u, el:o.element, m }; });
const dark = new THREE.Color(0x2b323c), red = new THREE.Color(0xff4b3e), amb = new THREE.Color(0xF2A93B), tmp = new THREE.Color();
const layout = (w, h) => { if (w < 861) { const cz = 18, upp = 2 * cz * Math.tan(19 * Math.PI / 180) / h; base = { cz, x:0, y:(h / 2 - (h - 235)) * upp, s:.62, m:1 }; } else base = { cz:17, x:w < 1200 ? 4 : 4.8, y:0, s:1 }; G.scale.setScalar(base.s); };
const CYC = 11;
const tick = t => {
  const u = ((t * 1) % CYC) / CYC, head = cv.getPointAt(u);
  drawTube(hot.geometry, u);
  trail.forEach((s, i) => { const v = Math.max(u - i * .006, 0); s.position.copy(cv.getPointAt(v)); s.material.opacity = (1 - i / TR) * .9; });
  redL.position.copy(head); redL.intensity = 24;
  for (let k = 0; k < tz.length; k++) { const d = Math.abs(tz[k] - head.z), g = Math.max(0, 1 - d / 4.5);
    tmp.copy(dark).lerp(red, g * .85); if (flick[k] > 0 && Math.sin(t * 2 + flick[k]) > .6) tmp.lerp(amb, .5); inst.setColorAt(k, tmp); }
  inst.instanceColor.needsUpdate = true;
  stops.forEach(s => { const on = u > s.u && t > .8 && (u - s.u < .2 || s.u > .6); s.el.classList.toggle('on', on); s.m.scale.setScalar(on ? 1 : .0001); });
  TN.rotation.z = t * .025;
  if (base.m) { G.position.set(0, base.y * .6, 0); G.rotation.set(Math.atan(base.y / 18) * 1.05 - sy * .04, sx * .05, 0); camera.position.set(0, 0, base.cz); camera.lookAt(0, 0, 0); }
  else { G.position.set(base.x, base.y, 0); G.rotation.set(-sy * .05, -.1 + sx * .08, 0);
  camera.position.set(sx * 1.2, base.y * .3 - sy * .8, base.cz + Math.sin(t * .3) * .4); camera.lookAt(base.x * .55, base.y * .6, -12); }
};
"""

# ---------------------------------------------------------------- MC: fund-flow rivers
SCENE_MC = COMMON + r"""
scene.fog = new THREE.Fog(0x0F1216, 18, 48); lights();
const G = new THREE.Group(); scene.add(G);
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const SRC = V(-6, 0, 0), EXA = V(6, 1.6, 0), EXB = V(6, -1.7, 0);
const STREAMS = [
  { w:.24, c:0xff4b3e, pts:[SRC, V(-3, 1.9, 1), V(0, 2.3, -.6), V(3, 1.3, .6), EXA], amt:'9,400 USDT', at:2 },
  { w:.16, c:0xff7a62, pts:[SRC, V(-3, -.3, -1), V(0, -.1, 1), V(3, -1.2, -.4), EXB], amt:'5,480 USDT', at:2 },
  { w:.11, c:0xF2A93B, pts:[SRC, V(-3, -2.2, .7), V(-.4, -2.9, 0), V(3, -1.9, -.6), EXB], amt:'2,600 USDT', at:2 } ];
const flows = STREAMS.map((s, i) => { const cv = new THREE.CatmullRomCurve3(s.pts, false, 'catmullrom', .5);
  const geo = new THREE.TubeGeometry(cv, 180, s.w, 14, false); geo.setDrawRange(0, 0);
  const m = new THREE.Mesh(geo, new THREE.MeshPhysicalMaterial({ color:s.c, emissive:s.c, emissiveIntensity:.35, transparent:true, opacity:.5, roughness:.3, metalness:.1, depthWrite:false })); G.add(m);
  const core = new THREE.Mesh(new THREE.TubeGeometry(cv, 180, s.w * .22, 6, false), new THREE.MeshBasicMaterial({ color:s.c, toneMapped:false })); core.geometry.setDrawRange(0, 0); G.add(core);
  const n = Math.round(60 * s.w / .11), pa = new Float32Array(n * 3), off = [...Array(n)].map(() => [(rnd() - .5) * s.w * 1.4, (rnd() - .5) * s.w * 1.4, rnd()]);
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pa, 3));
  const pm = new THREE.Points(pg, new THREE.PointsMaterial({ size:.16, map:dot, color:0xffffff, transparent:true, opacity:0, blending:THREE.AdditiveBlending, depthWrite:false })); G.add(pm);
  const lb = tag(s.amt, i === 2 ? 'a amt' : 'r amt'); lb.position.copy(cv.getPointAt(i === 2 ? .28 : .5)); lb.position.y += s.w + .45; G.add(lb);
  return { cv, geo, core, pa, pg, pm, off, el:lb.element, i }; });
const hub = (p, c, r, name, cls, tall, dn) => { const g = new THREE.Group(); g.position.copy(p);
  const geo = tall ? new THREE.CylinderGeometry(r, r, 2.4, 6) : hGeo(r, .5); const m = new THREE.Mesh(geo, mat(0x1a1f27, c, .45)); const e = new THREE.LineSegments(new THREE.EdgesGeometry(geo), new THREE.LineBasicMaterial({ color:c }));
  const lb = tag(name, cls); lb.position.set(0, tall ? 1.75 : (dn ? -(r + .55) : r + .55), 0); g.add(m, e, lb); g.scale.setScalar(.0001); G.add(g); return { g, el:lb.element }; };
const H = [hub(SRC, 0xff4b3e, .75, 'Scam address, 17,480 USDT', 'r', false, -1), hub(V(-.4, -2.9, 0), 0xF2A93B, .42, 'Mixer detected', 'a', false, -1), hub(EXA, 0x3FCB7E, .62, 'Exchange A, KYC', 'g', true), hub(EXB, 0x3FCB7E, .62, 'Exchange B, KYC', 'g', true)];
const HAT = [.4, 2.4, 3.6, 3.8];
const floor = new THREE.GridHelper(40, 40, 0x232a32, 0x181d23); floor.position.y = -4.2; G.add(floor);
const dust = addDust();
const layout = (w, h) => { stdLayout(w, h, { x:6, y:.2, s:.62, above:240, px:122, rad:7.4, mx:.1, smax:.6 }); G.scale.setScalar(base.s); };
const tick = t => {
  H.forEach((h, i) => { const k = ease((t - HAT[i]) / .6); h.g.scale.setScalar(Math.max(k, .0001)); h.el.classList.toggle('on', k > .6); h.g.rotation.y = Math.sin(t * .5 + i) * .15; });
  flows.forEach(f => { const k = ease((t - .8 - f.i * .2) / 2.4); drawTube(f.geo, k); drawTube(f.core.geometry, k); f.el.classList.toggle('on', k > .7);
    f.pm.material.opacity = ease((t - 3) / .8);
    f.off.forEach((o, j) => { const u = (o[2] + t * .09) % 1, p = f.cv.getPointAt(u); f.pa.set([p.x + o[0], p.y + o[1], p.z], j * 3); }); f.pg.attributes.position.needsUpdate = true; });
  dust.rotation.y = Math.sin(t * .05) * .08;
  G.position.set(base.x, base.y, 0); G.rotation.set(.16 - sy * .15, -.32 + sx * .35 + Math.sin(t * .14) * .06, 0); stdCam();
};
"""

# ---------------------------------------------------------------- MD: lens through noise
SCENE_MD = COMMON + r"""
scene.fog = new THREE.Fog(0x0F1216, 18, 46); lights();
const G = new THREE.Group(); scene.add(G);
const NP = 2400, pos = new Float32Array(NP * 3), col = new Float32Array(NP * 3), P = [];
for (let i = 0; i < NP; i++) { const p = new THREE.Vector3((rnd() - .5) * 16, (rnd() - .5) * 9, (rnd() - .5) * 3.5); P.push(p); pos.set([p.x, p.y, p.z], i * 3); }
const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3)); pg.setAttribute('color', new THREE.BufferAttribute(col, 3));
G.add(new THREE.Points(pg, new THREE.PointsMaterial({ size:.11, map:dot, vertexColors:true, transparent:true, depthWrite:false, blending:THREE.AdditiveBlending })));
const lp = []; for (let i = 0; i < 900; i++) { const a = P[Math.floor(rnd() * NP)]; let b = null, bd = 9; for (let k = 0; k < 14; k++) { const c = P[Math.floor(rnd() * NP)], d = a.distanceTo(c); if (d < bd && d > .1) { bd = d; b = c; } } if (b && bd < 1.6) lp.push(a.x, a.y, a.z, b.x, b.y, b.z); }
const lg = new THREE.BufferGeometry(); lg.setAttribute('position', new THREE.Float32BufferAttribute(lp, 3));
G.add(new THREE.LineSegments(lg, new THREE.LineBasicMaterial({ color:0x55606e, transparent:true, opacity:.16 })));
const TP = [[-7, -1.2], [-5, 1.6], [-2.8, .4], [-.8, 2.4], [1.2, .2], [3, -2], [5, -.4], [7, 1.4]].map(([x, y], i) => new THREE.Vector3(x, y, (i % 2 ? .6 : -.4)));
const cv = new THREE.CatmullRomCurve3(TP, false, 'centripetal');
const tube = new THREE.Mesh(new THREE.TubeGeometry(cv, 300, .05, 8, false), new THREE.MeshBasicMaterial({ color:0xff5a4e, toneMapped:false })); G.add(tube);
const LBL = [[0, 'Your wallet', ''], [1, 'Scam address', 'r'], [3, 'Hop 2', ''], [5, 'Mixer detected', 'a'], [7, 'Exchange identified', 'g']];
const marks = LBL.map(([i, n, c]) => { const g = new THREE.Group(); g.position.copy(TP[i]); const m = new THREE.Mesh(hGeo(.26, .5), mat(0x1a1f27, c === 'g' ? COL.g : c === 'a' ? COL.a : COL.r, .9));
  const o = tag(n, c); o.position.set(0, .62, 0); g.add(m, o); g.scale.setScalar(.0001); G.add(g); return { g, el:o.element, u:i / (TP.length - 1) }; });
const LENS = new THREE.Group(); G.add(LENS);
const lr = 2.1;
LENS.add(new THREE.Mesh(new THREE.TorusGeometry(lr, .045, 8, 120), new THREE.MeshBasicMaterial({ color:0xff5a4e, toneMapped:false })));
LENS.add(new THREE.Mesh(new THREE.TorusGeometry(lr + .28, .012, 6, 120), new THREE.MeshBasicMaterial({ color:0xF2EEE6, transparent:true, opacity:.35 })));
const ticks = []; for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2; ticks.push(Math.cos(a) * (lr + .1), Math.sin(a) * (lr + .1), 0, Math.cos(a) * (lr + .55), Math.sin(a) * (lr + .55), 0); }
const tg = new THREE.BufferGeometry(); tg.setAttribute('position', new THREE.Float32BufferAttribute(ticks, 3)); LENS.add(new THREE.LineSegments(tg, new THREE.LineBasicMaterial({ color:0xF2EEE6 })));
const glass = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff5a4e, transparent:true, opacity:.14, blending:THREE.AdditiveBlending, depthWrite:false })); glass.scale.setScalar(lr * 2.6); LENS.add(glass);
const dust = addDust();
const gray = new THREE.Color(0x3a434e), hiW = new THREE.Color(0xF2EEE6), hiR = new THREE.Color(0xff5a4e), tmp = new THREE.Color();
const layout = (w, h) => { stdLayout(w, h, { x:6, y:0, s:.56, above:235, px:150, rad:8.6, smax:.55 }); G.scale.setScalar(base.s); };
const CYC = 13; let rev = 0, lastC = -1;
const tick = t => {
  const c = Math.floor(t / CYC), u = Math.min(((t % CYC) / CYC) * 1.15, 1); if (c !== lastC) { lastC = c; rev = 0; }
  const lu = ease(u * 1.02); const lp = cv.getPointAt(Math.min(lu, 1)); LENS.position.set(lp.x, lp.y, 1.4); LENS.rotation.z = t * .4;
  rev = Math.max(rev, lu); drawTube(tube.geometry, rev);
  for (let i = 0; i < NP; i++) { const p = P[i], d = Math.hypot(p.x - lp.x, p.y - lp.y), k = Math.max(0, 1 - d / lr);
    tmp.copy(gray).lerp(k > .55 ? hiR : hiW, Math.min(k * 1.6, 1)); col.set([tmp.r, tmp.g, tmp.b], i * 3); }
  pg.attributes.color.needsUpdate = true;
  marks.forEach(m => { const on = rev >= m.u - .01; m.g.scale.setScalar(on ? 1 : .0001); m.el.classList.toggle('on', on); });
  glass.material.opacity = .12 + Math.sin(t * 3) * .03; dust.rotation.y = Math.sin(t * .05) * .08;
  G.position.set(base.x, base.y, 0); G.rotation.set(-.08 - sy * .12, -.12 + sx * .3, 0); stdCam();
};
"""

# ---------------------------------------------------------------- ME: evidence board
CARDS = [('WALLET', 'Your wallet', 'bc1q\u20267f3a', 'Sent 14,880 USDT', '#3B6FD8'), ('TXID', 'First transfer', '0x9b\u202602de', '19 confirmations', '#8D97A5'),
         ('ADDRESS', 'Scam address', 'TQ8v\u2026n41k', 'Received 14,880', '#D2332A'), ('MIXER', 'Mixing service', 'Detected', '8,950 USDT in', '#C9871F'),
         ('BRIDGE', 'Chain hop', 'ETH to TRON', '5,480 USDT', '#8D97A5'), ('EXCHANGE', 'Receiving exchange', 'KYC account', 'Identified', '#2E9E5F')]
SCENE_ME = COMMON + r"""
scene.fog = new THREE.Fog(0x0F1216, 18, 46); lights();
const G = new THREE.Group(); scene.add(G);
const CARDS = __CARDS__;
const POS = [[-5.4, 1.5, -.4, .07], [-3, -1.3, .6, -.06], [-.4, 1.7, -.8, .05], [2, -1.1, .4, -.04], [4.4, 1.6, -.5, .06], [6.4, -1.3, .7, -.05]];
const rr = (g, x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
const cards = CARDS.map(([k, t, v, s, c], i) => { const tx = mkTex(512, 336, (g, on) => {
    rr(g, 4, 4, 504, 328, 26); g.fillStyle = '#F2EEE6'; g.fill(); g.lineWidth = 6; g.strokeStyle = on ? '#D2332A' : 'rgba(15,18,22,.08)'; g.stroke();
    g.fillStyle = c; rr(g, 32, 34, 22 + k.length * 15.5, 40, 20); g.fill(); g.fillStyle = '#fff'; g.font = '500 22px "Roboto Mono", monospace'; g.textBaseline = 'middle'; g.fillText(k, 44, 55);
    g.fillStyle = 'rgba(15,18,22,.35)'; g.font = '500 20px "Roboto Mono", monospace'; g.textAlign = 'right'; g.fillText('#' + String(i + 1).padStart(2, '0'), 476, 55); g.textAlign = 'left';
    g.fillStyle = '#0F1216'; g.font = '800 46px Manrope, sans-serif'; g.fillText(t, 32, 134);
    g.font = '500 32px "Roboto Mono", monospace'; g.fillStyle = '#2a3038'; g.fillText(v, 32, 192);
    g.strokeStyle = 'rgba(15,18,22,.12)'; g.lineWidth = 2; g.beginPath(); g.moveTo(32, 240); g.lineTo(480, 240); g.stroke();
    g.font = '800 30px Manrope, sans-serif'; g.fillStyle = i === 5 ? '#2E9E5F' : '#0F1216'; g.fillText(s, 32, 282); });
  tx.draw(false);
  const grp = new THREE.Group(); const [x, y, z, rot] = POS[i]; grp.position.set(x, y, z); grp.rotation.z = rot;
  const card = new THREE.Mesh(new THREE.PlaneGeometry(3.3, 2.16), new THREE.MeshBasicMaterial({ map:tx.t, transparent:true, color:0xd9d5cc }));
  const sh = new THREE.Mesh(new THREE.PlaneGeometry(3.8, 2.6), new THREE.MeshBasicMaterial({ map:dot, color:0x000000, transparent:true, opacity:.55, depthWrite:false })); sh.position.set(.12, -.16, -.06);
  const pin = new THREE.Mesh(new THREE.SphereGeometry(.13, 20, 14), new THREE.MeshPhysicalMaterial({ color:0xff4b3e, emissive:0xff4b3e, emissiveIntensity:.4, clearcoat:1, roughness:.2 })); pin.position.set(0, .94, .14);
  grp.add(sh, card, pin); grp.scale.setScalar(.0001); G.add(grp); return { grp, tx, pin, on:false, rot }; });
document.fonts && document.fonts.ready.then(() => cards.forEach(c => c.tx.draw(c.on)));
const strings = []; for (let i = 0; i < cards.length - 1; i++) { cards[i].grp.updateMatrixWorld(); }
const pinW = i => { const c = cards[i]; const p = c.pin.position.clone(); p.applyAxisAngle(new THREE.Vector3(0, 0, 1), c.rot); return p.add(c.grp.position); };
for (let i = 0; i < cards.length - 1; i++) { const a = pinW(i), b = pinW(i + 1), m = a.clone().add(b).multiplyScalar(.5); m.y -= .75; m.z += .15;
  const cv = new THREE.QuadraticBezierCurve3(a, m, b); const geo = new THREE.TubeGeometry(cv, 60, .022, 6, false); geo.setDrawRange(0, 0);
  G.add(new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color:0xff4b3e, toneMapped:false }))); strings.push(geo); }
const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff5a4e, transparent:true, opacity:0, blending:THREE.AdditiveBlending, depthWrite:false })); halo.scale.set(5, 3.6, 1); G.add(halo);
const board = new THREE.Mesh(new THREE.PlaneGeometry(26, 14), new THREE.MeshBasicMaterial({ color:0x12161b })); board.position.z = -2.2; G.add(board);
const bgrid = new THREE.GridHelper(26, 26, 0x1d232a, 0x1d232a); bgrid.rotation.x = Math.PI / 2; bgrid.position.z = -2.18; G.add(bgrid);
const stamp = tag('Trace complete', 'g'); stamp.position.set(6.4, -2.75, .8); G.add(stamp);
const layout = (w, h) => { stdLayout(w, h, { x:4.7, y:0, s:.64, above:230, px:150, rad:7.4, smax:.55 }); G.scale.setScalar(base.s); };
const tick = t => {
  const act = t < 5 ? -1 : Math.floor((t - 5) / 1.8) % cards.length;
  cards.forEach((c, i) => { const k = ease((t - .3 - i * .35) / .7); c.grp.scale.setScalar(Math.max(k, .0001)); const on = i === act;
    c.grp.position.z = POS[i][2] + (on ? .7 : 0) + Math.sin(t * .8 + i) * .06; c.grp.rotation.x = Math.sin(t * .6 + i) * .04; if (c.on !== on) { c.on = on; c.tx.draw(on); } });
  strings.forEach((g, i) => drawTube(g, ease((t - 2.4 - i * .45) / .5)));
  if (act >= 0) { halo.position.set(cards[act].grp.position.x, cards[act].grp.position.y, cards[act].grp.position.z - .2); halo.material.opacity = .22; } else halo.material.opacity = 0;
  stamp.element.classList.toggle('on', t > 5);
  G.position.set(base.x, base.y, 0); G.rotation.set(.05 - sy * .12, -.2 + sx * .3 + Math.sin(t * .12) * .05, 0); stdCam();
};
""".replace('__CARDS__', json.dumps(CARDS))

# ---------------------------------------------------------------- text + CSS
LEAD = ('We trace stolen cryptocurrency through wallets, mixers and bridges, identify the exchanges that received it, '
        'and give you a forensic report for the police, IC3 and your attorney.')
TRUST = [('BBB A+ accredited', 'Since 2019', 'shield'), ('No seed phrase needed', 'Public data only', 'lock'), ('Written quote first', 'Before any work', 'doc')]
def txt(lines, kick='Crypto fraud investigators, Los Angeles'):
    return (f'<div class="P-txt"><span class="P-kick">{kick}</span>' + ns12['h1'](lines) + f'<p class="P-lead P-fade">{LEAD}</p>'
      f'<div class="P-btns P-fade"><a class="P-cta" href="{URL["contact"]}">Submit your case <i>{ARROW}</i></a>'
      f'<a class="P-ghost" href="{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true">{I["phone"]}</svg>Call {PHONE}</a></div>'
      '<ul class="P-trust P-fade">' + ''.join(f'<li>{ic(k)}<span><b>{a}</b>{b}</span></li>' for a, b, k in TRUST) + '</ul></div>'
      '<p class="P-disc P-fade">Illustrative trace. Recovery depends on exchanges and law enforcement. We never promise it.</p>')
CSS = TAG_G + """
.P-shade{background:linear-gradient(90deg,#0F1216 0%,rgba(15,18,22,.93) 33%,rgba(15,18,22,.3) 55%,transparent 68%),linear-gradient(0deg,#0F1216 0,transparent 16%)}
.P-txt{max-width:660px}
.P-ic{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P .P-trust{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:38px}
.P-trust li{display:flex;align-items:center;gap:12px}
.P-trust .P-ic{flex:none;width:40px;height:44px;padding:11px;clip-path:""" + HEX + """;background:rgba(255,90,78,.14);color:#FF5A4E}
.P-trust b{display:block;font-size:15px;font-weight:800;color:#F2EEE6}.P-trust span{font-size:13.5px;color:#8F8A81;line-height:1.35}
.P-disc{position:absolute;right:0;bottom:-56px;max-width:30em;text-align:right;font:500 11.5px "Roboto Mono",monospace;color:#6E747C}
@media (max-width:1200px){.P-disc{display:none}}
@media (max-width:860px){.P .P-tag.amt{display:none}.P-shade{background:linear-gradient(180deg,#0F1216 0%,rgba(15,18,22,.95) 64%,rgba(15,18,22,.2) 72%,transparent 78%)}.P{padding-bottom:440px!important}
.P .P-trust{display:grid;gap:12px;margin-top:30px}.P-trust .P-ic{width:36px;height:40px;padding:10px}}
"""
CSS_FULL = CSS.replace(".P-shade{background:linear-gradient(90deg,#0F1216 0%,rgba(15,18,22,.93) 33%,rgba(15,18,22,.3) 55%,transparent 68%)",
                       ".P-shade{background:linear-gradient(90deg,#0F1216 0%,rgba(15,18,22,.9) 30%,rgba(15,18,22,.45) 50%,rgba(15,18,22,.05) 70%)")
R_ = lambda s: f'<span class="P-r">{s}</span>'
O_ = lambda s: f'<span class="P-o">{s}</span>'
DESIGNS = [
 ('ma', ['Follow the money.', R_('Across every'), O_('blockchain.')], CSS, SCENE_MA, '.5', '.34'),
 ('mb', ['Every transfer', R_('leaves a'), O_('trail.')], CSS_FULL, SCENE_MB, '.55', '.34'),
 ('mc', ['Stolen crypto', R_('still moves'), O_('in public.')], CSS, SCENE_MC, '.45', '.4'),
 ('md', ['We find the path', R_('through'), O_('the noise.')], CSS, SCENE_MD, '.5', '.36'),
 ('me', ['Evidence first.', R_('Answers'), O_('you can use.')], CSS, SCENE_ME, '.32', '.9'),
]
for P, lines, css, scene, bs, bt in DESIGNS:
    hero(ns12, HERE, P, 'home-hero', txt(lines), css, scene, bs=bs, bt=bt)
print('ok')
