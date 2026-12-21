# Services page hero v2: 3 premium three.js scenes. Writes xa/xb/xc .html + -elementor.txt
import pathlib
OUT = pathlib.Path(__file__).parent
CONTACT = '/contact-crypto-scam-recovery/'
TEL, PHONE = 'tel:+13522195364', '+1 (352) 219-5364'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I_PHONE = '<path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'
HEX = 'polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%)'
SERV = ['Crypto tracing', 'Forensic reports', 'Investigations', 'Fraud assessment', 'Background checks', 'Risk management']

def h1(lines):
    return '<h1 id="P-title">' + ''.join(f'<span class="P-ln"><span style="transition-delay:{.15 + i * .12:.2f}s">{l}</span></span>' for i, l in enumerate(lines)) + '</h1>'
LEAD = ('Blockchain tracing for crypto fraud victims, plus investigations, background checks and risk management. '
        'A licensed Los Angeles firm, BBB accredited with an A+ rating since 2019.')
BTNS = (f'<div class="P-btns"><a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a>'
        f'<a class="P-ghost" href="{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true">{I_PHONE}</svg>Call {PHONE}</a></div>')

CSS = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  box-sizing:border-box!important;position:relative;overflow:hidden;contain:paint;isolation:isolate;min-height:min(100svh,960px);display:flex;align-items:center;padding:clamp(136px,11vw,164px) max(20px,8%) clamp(96px,8vw,120px);
  font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;background:#0F1216}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h1,.P p,.P ul,.P li{margin:0;padding:0}.P ul{list-style:none!important}.P li::marker{content:none}
.P a{text-decoration:none!important}
.P-floor{position:absolute;left:-30%;right:-30%;top:-10%;bottom:-40%;z-index:-3;pointer-events:none;
  background-image:linear-gradient(rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.10) 1px,transparent 1px);
  background-size:96px 96px;transform:perspective(1100px) rotateX(38deg);transform-origin:50% 0;mask-image:linear-gradient(180deg,transparent,#000 15%,#000 75%,transparent)}
.P-stage{position:absolute;inset:0;z-index:-2;opacity:0;transition:opacity 1.4s ease}
.P.gl .P-stage{opacity:1}
.P-stage canvas{display:block;width:100%!important;height:100%!important}
.P-labels{position:absolute!important;inset:0;pointer-events:none}
.P-shade{position:absolute;inset:0;z-index:-1;pointer-events:none}
.P-in{position:relative;width:100%;max-width:1320px;margin:0 auto}
.P-kick{display:inline-flex;align-items:center;gap:10px;margin-bottom:26px;font:500 13.5px "Roboto Mono",monospace;color:#FF5A4E}
.P-kick::before{content:"";width:8px;height:8px;border-radius:50%;background:#FF5A4E;box-shadow:0 0 0 4px rgba(255,90,78,.2);animation:P-pulse 2s ease-in-out infinite}
@keyframes P-pulse{50%{box-shadow:0 0 0 8px rgba(255,90,78,0)}}
.P h1{font-weight:800;font-size:clamp(48px,6vw,96px);line-height:.92;letter-spacing:-.055em;color:#F2EEE6}
.P-ln{display:block;overflow:hidden;padding-bottom:.07em;margin-bottom:-.07em}
.P-ln>span{display:inline-block;transform:translateY(110%);transition:transform 1.1s cubic-bezier(.2,.8,.15,1)}
.P.in .P-ln>span{transform:none}
.P-ln .P-o{background:linear-gradient(180deg,#F2EEE6 0%,rgba(242,238,230,.28) 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.P-ln .P-r{color:#FF5A4E}
.P-lead{margin-top:26px!important;color:#B9B4AA;font-size:18.5px;line-height:1.6;max-width:32em}
.P-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:36px}
.P-cta,.P-ghost{display:inline-flex;align-items:center;gap:12px;height:58px;border-radius:999px;font-weight:700;font-size:16px;white-space:nowrap;transition:background-color .25s,border-color .25s}
.P-cta{padding:0 8px 0 28px;background:#D2332A;color:#fff!important;box-shadow:0 20px 40px -18px rgba(210,51,42,.85)}
.P-cta i{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P-ghost{padding:0 24px 0 20px;color:#F2EEE6!important;border:1px solid rgba(255,255,255,.22);background:rgba(15,18,22,.4);backdrop-filter:blur(6px)}.P-ghost:hover{border-color:#F2EEE6}
.P-cta svg,.P-ghost svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P a:focus-visible{outline:3px solid #fff;outline-offset:4px}
.P-fade{opacity:0;transform:translateY(16px);transition:opacity .9s ease .55s,transform 1s cubic-bezier(.2,.7,.2,1) .55s}
.P.in .P-fade{opacity:1;transform:none}
.P-tag{display:inline-flex;align-items:center;gap:7px;padding:6px 11px;border-radius:999px;background:rgba(15,18,22,.82);border:1px solid rgba(255,255,255,.14);
  font:500 11.5px "Roboto Mono",monospace;color:#D9D4CB;white-space:nowrap;transform:translateY(-30px);opacity:0;transition:opacity .6s ease;backdrop-filter:blur(4px)}
.P-tag.on{opacity:1}
.P-tag::before{content:"";width:6px;height:6px;border-radius:50%;background:#8D97A5}
.P-tag.r{border-color:rgba(255,90,78,.5)}.P-tag.r::before{background:#FF5A4E}
.P-tag.a{border-color:rgba(242,169,59,.6);color:#F7C77A}.P-tag.a::before{background:#F2A93B}
"""
MOBILE = """
@media (max-width:860px){
.P{min-height:0;flex-direction:column;align-items:stretch;padding:104px 16px 440px!important}
.P h1{font-size:46px}
.P-lead{font-size:16.5px}
.P-btns{flex-direction:column}.P-cta,.P-ghost{width:100%;justify-content:space-between}.P-ghost{justify-content:center}
.P-tag{font-size:10.5px;padding:5px 9px}
}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}.P-ln>span,.P-fade{transform:none;opacity:1}}
"""

# ---------- shared WebGL boot ----------
BOOT = """
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { CSS2DRenderer, CSS2DObject } from 'three/addons/renderers/CSS2DRenderer.js';
__EXTRA__
const root = document.querySelector('.P'); if (root) {
requestAnimationFrame(() => root.classList.add('in'));
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const stage = root.querySelector('.P-stage');
let renderer;
try { renderer = new THREE.WebGLRenderer({ antialias:true, powerPreference:'high-performance' }); } catch (e) { renderer = null; }
if (renderer) {
const isMob = () => root.clientWidth < 861;
renderer.setPixelRatio(Math.min(devicePixelRatio, isMob() ? 1.6 : 2));
renderer.toneMapping = THREE.ACESFilmicToneMapping;
stage.appendChild(renderer.domElement);
const scene = new THREE.Scene(); scene.background = new THREE.Color(0x0F1216);
const camera = new THREE.PerspectiveCamera(38, 1, .1, 300);
const labels = new CSS2DRenderer(); labels.domElement.className = 'P-labels'; stage.appendChild(labels.domElement);
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(1, 1), __BS__, .5, __BT__); composer.addPass(bloom);
composer.addPass(new OutputPass());
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const dot = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d');
  const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.35, 'rgba(255,255,255,.7)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
const tag = (text, cls) => { const el = document.createElement('div'); el.className = 'P-tag ' + (cls || ''); el.textContent = text; return new CSS2DObject(el); };
let px = 0, py = 0, sx = 0, sy = 0;
root.addEventListener('pointermove', e => { const r = root.getBoundingClientRect(); px = (e.clientX - r.left) / r.width - .5; py = (e.clientY - r.top) / r.height - .5; });
const ease = x => 1 - Math.pow(1 - Math.min(Math.max(x, 0), 1), 3);
__SCENE__
const size = () => { const w = stage.clientWidth, h = stage.clientHeight; renderer.setSize(w, h, false); composer.setSize(w, h); bloom.setSize(w, h); labels.setSize(w, h);
  camera.aspect = w / h; camera.updateProjectionMatrix(); layout(w, h); };
size(); addEventListener('resize', size);
let visible = true; new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(root);
const clock = new THREE.Clock();
const frame = t => { sx += (px - sx) * .05; sy += (py - sy) * .05; tick(t); composer.render(); labels.render(scene, camera); };
root.classList.add('gl');
if (reduce) { frame(9); } else { const loop = () => { requestAnimationFrame(loop); if (visible) frame(clock.getElapsedTime()); }; loop(); }
} }
"""

# ---------- A: 3D fund-flow graph ----------
SCENE_A = """
scene.fog = new THREE.Fog(0x0F1216, 20, 46);
scene.add(new THREE.AmbientLight(0xffffff, .5));
const key = new THREE.DirectionalLight(0xffffff, 1.4); key.position.set(5, 9, 12); scene.add(key);
const red = new THREE.PointLight(0xff5a4e, 30, 30, 1.7); red.position.set(2, 2, 5); scene.add(red);
const grid = new THREE.GridHelper(160, 80, 0x2b3139, 0x191e25); grid.position.y = -6; scene.add(grid);
const G = new THREE.Group(); scene.add(G);
const COLS = 7, cols = [];
for (let c = 0; c < COLS; c++) { const a = []; const n = 12; for (let i = 0; i < n; i++) a.push(new THREE.Vector3(-9.6 + c * 3.2 + (rnd() - .5) * 1.4, (rnd() - .5) * 7.5, (rnd() - .5) * 9)); cols.push(a); }
const path = cols.map((a, c) => { const tgt = new THREE.Vector3(-9.6 + c * 3.2, Math.sin(c * .95) * 1.7, Math.cos(c * .8) * 1.4); let b = a[0], bd = 1e9; a.forEach(p => { const d = p.distanceTo(tgt); if (d < bd) { bd = d; b = p; } }); return b; });
const others = cols.map(a => a.filter(p => !path.includes(p)));
const hexGeo = new THREE.CylinderGeometry(.34, .34, .16, 6); hexGeo.rotateX(Math.PI / 2);
const ringGeo = new THREE.CylinderGeometry(.36, .36, .17, 6, 1, true); ringGeo.rotateX(Math.PI / 2);
const flat = others.flat(); const colOf = []; others.forEach((a, c) => a.forEach(() => colOf.push(c)));
const inst = new THREE.InstancedMesh(hexGeo, new THREE.MeshStandardMaterial({ color:0x262c35, metalness:.7, roughness:.32, emissive:0x090b0e }), flat.length);
const instE = new THREE.InstancedMesh(ringGeo, new THREE.MeshBasicMaterial({ color:0x4b5562, wireframe:true, transparent:true, opacity:.45 }), flat.length);
G.add(inst, instE);
const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), s3 = new THREE.Vector3();
const setInst = t => { flat.forEach((p, i) => { const k = ease((t - .2 - colOf[i] * .16) / .8); s3.setScalar(Math.max(k, .0001)); q.setFromAxisAngle(new THREE.Vector3(0, 0, 1), (i % 6) * .1); m4.compose(p, q, s3); inst.setMatrixAt(i, m4); instE.setMatrixAt(i, m4); }); inst.instanceMatrix.needsUpdate = instE.instanceMatrix.needsUpdate = true; };
const edges = [], ep = [];
const allCols = cols;
for (let c = 0; c < COLS - 1; c++) allCols[c].forEach(p => { const nx = [...allCols[c + 1]].sort((a, b) => a.distanceTo(p) - b.distanceTo(p)); const k = 1 + (rnd() > .55 ? 1 : 0); for (let j = 0; j < k; j++) { edges.push([p, nx[j]]); ep.push(p.x, p.y, p.z, nx[j].x, nx[j].y, nx[j].z); } });
const eg = new THREE.BufferGeometry(); eg.setAttribute('position', new THREE.Float32BufferAttribute(ep, 3));
const eMat = new THREE.LineBasicMaterial({ color:0x6b7686, transparent:true, opacity:0 }); G.add(new THREE.LineSegments(eg, eMat));
const curve = new THREE.CatmullRomCurve3(path, false, 'catmullrom', .35);
const TS = 420, RS = 8;
const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, TS, .045, RS), new THREE.MeshBasicMaterial({ color:0xff4b3e })); G.add(tube);
const glowTube = new THREE.Mesh(new THREE.TubeGeometry(curve, TS, .16, RS), new THREE.MeshBasicMaterial({ color:0xff4b3e, transparent:true, opacity:.12, depthWrite:false })); G.add(glowTube);
const pNodes = path.map((p, i) => { const last = i === path.length - 1; const m = new THREE.Mesh(hexGeo, new THREE.MeshStandardMaterial({ color:last ? 0xF2A93B : 0xD2332A, emissive:last ? 0xF2A93B : 0xD2332A, emissiveIntensity:last ? 1.4 : .9, metalness:.3, roughness:.3 }));
  m.position.copy(p); m.scale.setScalar(0.0001); G.add(m); return m; });
const halo = new THREE.Mesh(new THREE.RingGeometry(.75, .8, 6), new THREE.MeshBasicMaterial({ color:0xF2A93B, transparent:true, opacity:.9, side:THREE.DoubleSide })); halo.position.copy(path[path.length - 1]); G.add(halo);
const halo2 = halo.clone(); halo2.material = halo.material.clone(); G.add(halo2);
const head = new THREE.Mesh(new THREE.SphereGeometry(.13, 16, 16), new THREE.MeshBasicMaterial({ color:0xffffff })); G.add(head);
const TR = 18, trail = []; for (let i = 0; i < TR; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff6a5e, transparent:true, opacity:(1 - i / TR) * .9, depthWrite:false, blending:THREE.AdditiveBlending })); s.scale.setScalar(.55 * (1 - i / TR) + .1); G.add(s); trail.push(s); }
const NP = 46, pp = new Float32Array(NP * 3), pd = []; for (let i = 0; i < NP; i++) pd.push({ e:Math.floor(rnd() * edges.length), u:rnd(), v:.12 + rnd() * .25 });
const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pp, 3));
const pts = new THREE.Points(pg, new THREE.PointsMaterial({ map:dot, color:0xff8f84, size:.32, transparent:true, opacity:0, depthWrite:false, blending:THREE.AdditiveBlending })); G.add(pts);
const L = [['Victim wallet', 'r', 0], ['0x7a3…e91c', '', 1], ['Hop 3  0x21…9b07', '', 3], ['Bridge', '', 4], ['Exchange identified', 'a', 6]].map(([t, c, i]) => { const o = tag(t, c); o.position.copy(path[i]); G.add(o); return [o, i]; });
let base = { x:5.2, y:-.2, s:1, cz:19 };
const layout = w => { base = w < 861 ? { x:0, y:-5.6, s:.6, cz:21 } : w < 1100 ? { x:4.6, y:-.3, s:.64, cz:20 } : { x:6.7, y:-1.5, s:.66, cz:19 }; G.scale.setScalar(base.s); };
const v = new THREE.Vector3();
const tick = t => {
  setInst(t);
  eMat.opacity = .24 * ease((t - .6) / 1.2);
  const draw = ease((t - 1.1) / 2.2); const segs = Math.floor(draw * TS);
  tube.geometry.setDrawRange(0, segs * RS * 6); glowTube.geometry.setDrawRange(0, segs * RS * 6);
  pNodes.forEach((m, i) => { const k = ease((draw - i / (path.length - 1)) * 6 + 1); m.scale.setScalar(Math.max(k * 1.45, .0001)); m.rotation.z = t * .3 + i; });
  L.forEach(([o, i]) => o.element.classList.toggle('on', draw >= i / (path.length - 1) - .001 && t > 1.2));
  const done = t > 3.4;
  head.visible = done; trail.forEach(s => s.visible = done);
  if (done) { const u0 = ((t - 3.4) * .16) % 1; for (let i = 0; i < TR; i++) { const u = u0 - i * .012; trail[i].visible = u > 0; if (u > 0) curve.getPointAt(u, trail[i].position); } curve.getPointAt(u0, head.position); }
  const hk = (t % 2.4) / 2.4; halo.scale.setScalar(1 + hk * 1.4); halo.material.opacity = (1 - hk) * .9 * draw; const hk2 = ((t + 1.2) % 2.4) / 2.4; halo2.scale.setScalar(1 + hk2 * 1.4); halo2.material.opacity = (1 - hk2) * .9 * draw;
  halo.lookAt(camera.position); halo2.lookAt(camera.position);
  pts.material.opacity = .9 * ease((t - 1.6) / 1.5);
  pd.forEach((d, i) => { d.u += d.v * .016; if (d.u > 1) { d.u = 0; d.e = Math.floor(rnd() * edges.length); } const [a, b] = edges[d.e]; v.lerpVectors(a, b, d.u); pp[i * 3] = v.x; pp[i * 3 + 1] = v.y; pp[i * 3 + 2] = v.z; }); pg.attributes.position.needsUpdate = true;
  G.position.set(base.x, base.y + Math.sin(t * .5) * .12, 0);
  G.rotation.y = Math.sin(t * .12) * .2 - .12 + sx * .45; G.rotation.x = .06 + sy * .14;
  camera.position.set(sx * 1.5, 1.3 - sy * .8, base.cz); camera.lookAt(0, base.y * .35, 0);
};
"""

# ---------- B: 3D ledger chain ----------
SCENE_B = """
scene.fog = new THREE.Fog(0x0F1216, 16, 52);
scene.add(new THREE.AmbientLight(0xffffff, .45));
const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(-6, 10, 12); scene.add(key);
const rim = new THREE.DirectionalLight(0x7FB2FF, .6); rim.position.set(8, 4, -10); scene.add(rim);
const scanL = new THREE.PointLight(0xff4b3e, 80, 14, 1.6); scene.add(scanL);
const grid = new THREE.GridHelper(200, 100, 0x2b3139, 0x171c22); grid.position.y = -3.4; scene.add(grid);
const G = new THREE.Group(); scene.add(G);
const N = 11;
const PT = []; for (let i = 0; i < N; i++) PT.push(new THREE.Vector3(-13 + i * 2.75, Math.sin(i * .7) * .55, 3.5 - i * 1.35));
const curve = new THREE.CatmullRomCurve3(PT);
const face = i => { const c = document.createElement('canvas'); c.width = 256; c.height = 256; const g = c.getContext('2d');
  g.fillStyle = 'rgba(0,0,0,0)'; g.fillRect(0, 0, 256, 256);
  g.font = '500 22px "Roboto Mono", monospace'; g.fillStyle = i === N - 1 ? '#F2A93B' : '#FF5A4E'; g.fillText('BLOCK', 26, 52);
  g.font = '800 54px Manrope, sans-serif'; g.fillStyle = '#F2EEE6'; g.fillText(String(184 + i * 7).padStart(3, '0'), 24, 116);
  g.font = '500 17px "Roboto Mono", monospace'; g.fillStyle = '#8D97A5';
  const hx = '0123456789abcdef'; let h = '0x'; for (let k = 0; k < 8; k++) h += hx[Math.floor(rnd() * 16)]; g.fillText(h + '…', 26, 160);
  for (let k = 0; k < 4; k++) { g.fillStyle = 'rgba(255,255,255,.08)'; g.fillRect(26, 180 + k * 14, 204, 6); g.fillStyle = 'rgba(255,255,255,.28)'; g.fillRect(26, 180 + k * 14, 40 + rnd() * 150, 6); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; };
const bGeo = new RoundedBoxGeometry(1.9, 1.9, 1.9, 5, .2);
const eGeo = new THREE.EdgesGeometry(new THREE.BoxGeometry(1.94, 1.94, 1.94));
const blocks = PT.map((p, i) => {
  const g = new THREE.Group(); g.position.copy(p);
  const m = new THREE.Mesh(bGeo, new THREE.MeshPhysicalMaterial({ color:0x1b2028, metalness:.35, roughness:.28, clearcoat:1, clearcoatRoughness:.18, emissive:0x000000 }));
  const e = new THREE.LineSegments(eGeo, new THREE.LineBasicMaterial({ color:0x55606e, transparent:true, opacity:.7 }));
  const f = new THREE.Mesh(new THREE.PlaneGeometry(1.62, 1.62), new THREE.MeshBasicMaterial({ map:face(i), transparent:true, toneMapped:false })); f.position.z = .962;
  g.add(m, e, f); g.rotation.y = -.42; g.scale.setScalar(.0001); G.add(g); return { g, m, e }; });
const links = []; for (let i = 0; i < N - 1; i++) { const a = PT[i], b = PT[i + 1]; const len = a.distanceTo(b) - 1.9;
  const l = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, len, 10), new THREE.MeshBasicMaterial({ color:0x3a424d }));
  l.position.lerpVectors(a, b, .5); l.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize()); G.add(l); links.push(l); }
const ring = new THREE.Mesh(new THREE.TorusGeometry(1.75, .035, 12, 96), new THREE.MeshBasicMaterial({ color:0xff4b3e })); G.add(ring);
const ring2 = new THREE.Mesh(new THREE.TorusGeometry(1.75, .16, 12, 96), new THREE.MeshBasicMaterial({ color:0xff4b3e, transparent:true, opacity:.12, depthWrite:false })); G.add(ring2);
const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff5a4e, transparent:true, opacity:.55, blending:THREE.AdditiveBlending, depthWrite:false })); sp.scale.setScalar(5); G.add(sp);
const lab0 = tag('Victim wallet', 'r'); lab0.position.copy(PT[0]).add(new THREE.Vector3(0, 1.6, 0)); G.add(lab0);
const labN = tag('Exchange identified', 'a'); labN.position.copy(PT[N - 1]).add(new THREE.Vector3(0, 1.6, 0)); G.add(labN);
const labS = tag('Tracing hop 1', 'r'); G.add(labS);
const amber = new THREE.Color(0xF2A93B), redC = new THREE.Color(0xff4b3e), gray = new THREE.Color(0x55606e), lgray = new THREE.Color(0x3a424d);
let base = { y:-2.7, s:1, cz:17, cy:2.6 };
const layout = w => { base = w < 861 ? { y:-5.6, s:.9, cz:18, cy:1.0 } : { y:-6.4, s:.9, cz:17, cy:4.2 }; G.scale.setScalar(base.s); };
const tan = new THREE.Vector3(), up = new THREE.Vector3(0, 0, 1);
const tick = t => {
  blocks.forEach((b, i) => { const k = ease((t - .3 - i * .09) / .9); b.g.scale.setScalar(Math.max(k, .0001)); b.g.position.y = PT[i].y + Math.sin(t * .8 + i * .6) * .12 + (1 - k) * 2; });
  const on = t > 1.6;
  const cyc = on ? ((t - 1.6) * .085) % 1.18 : 0, u = Math.min(cyc, 1);
  ring.visible = ring2.visible = sp.visible = on && cyc <= 1;
  curve.getPointAt(u, ring.position); ring2.position.copy(ring.position); sp.position.copy(ring.position); scanL.position.copy(ring.position).multiplyScalar(base.s).add(G.position).add(new THREE.Vector3(0, 1, 2));
  curve.getTangentAt(u, tan); ring.quaternion.setFromUnitVectors(up, tan); ring2.quaternion.copy(ring.quaternion);
  const hop = Math.round(u * (N - 1));
  blocks.forEach((b, i) => { const done = on && i <= hop && cyc <= 1.12; const last = i === N - 1;
    b.e.material.color.copy(done ? (last ? amber : redC) : gray); b.e.material.opacity = done ? 1 : .6;
    b.m.material.emissive.copy(done ? (last ? amber : redC) : new THREE.Color(0)).multiplyScalar(done ? (i === hop ? .22 : .06) : 0); });
  links.forEach((l, i) => l.material.color.copy(on && i < hop && cyc <= 1.12 ? redC : lgray));
  labS.position.copy(ring.position).add(new THREE.Vector3(0, -1.9, 0)); labS.element.textContent = 'Tracing hop ' + (hop + 1);
  labS.element.classList.toggle('on', ring.visible && hop < N - 1);
  lab0.element.classList.toggle('on', t > 1.2); labN.element.classList.toggle('on', on && hop >= N - 1 && cyc <= 1.16);
  G.position.set(0, base.y, 0);
  camera.position.set(Math.sin(t * .07) * 1.2 + sx * 2.2, base.cy - sy * 1.1, base.cz); camera.lookAt(0, base.y * .55, -2);
};
"""

# ---------- C: particle terrain + money arcs + infographic ----------
SCENE_C = """
scene.fog = new THREE.Fog(0x0F1216, 14, 44);
const NX = 170, NZ = 90; const pos = new Float32Array(NX * NZ * 3);
for (let i = 0; i < NX; i++) for (let j = 0; j < NZ; j++) { const k = (i * NZ + j) * 3; pos[k] = -34 + i * .4; pos[k + 1] = 0; pos[k + 2] = -26 + j * .4; }
const tg = new THREE.BufferGeometry(); tg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
const H = 'float h(vec2 p,float t){return sin(p.x*.22+t*.35)*.55+cos(p.y*.28-t*.3)*.45+sin((p.x+p.y)*.12+t*.2)*.6;}';
const tMat = new THREE.ShaderMaterial({ transparent:true, depthWrite:false, uniforms:{ uT:{ value:0 }, uIn:{ value:0 }, fogColor:{ value:new THREE.Color(0x0F1216) } },
  vertexShader: H + 'uniform float uT;uniform float uIn;varying float vA;varying float vH;void main(){vec3 p=position;float hh=h(p.xz,uT);p.y=hh-2.6;vH=hh;vec4 mv=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mv;gl_PointSize=(2.4+hh*.8)*(26./-mv.z);float d=-mv.z;vA=uIn*smoothstep(46.,12.,d);}',
  fragmentShader:'varying float vA;varying float vH;void main(){vec2 c=gl_PointCoord-.5;if(length(c)>.5)discard;vec3 col=mix(vec3(.38,.43,.5),vec3(1.,.36,.3),smoothstep(.9,1.5,vH));gl_FragColor=vec4(col,vA*(.55+smoothstep(.6,1.5,vH)*.45));}' });
scene.add(new THREE.Points(tg, tMat));
const ht = (x, z, t) => Math.sin(x * .22 + t * .35) * .55 + Math.cos(z * .28 - t * .3) * .45 + Math.sin((x + z) * .12 + t * .2) * .6 - 2.6;
const arcMat = (col, off, sp) => new THREE.ShaderMaterial({ transparent:true, depthWrite:false, blending:THREE.AdditiveBlending, uniforms:{ uT:{ value:0 }, uC:{ value:new THREE.Color(col) }, uO:{ value:off }, uS:{ value:sp }, uIn:{ value:0 } },
  vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'uniform float uT;uniform vec3 uC;uniform float uO;uniform float uS;uniform float uIn;varying vec2 vUv;void main(){float x=vUv.x;if(x>uIn)discard;float hd=fract(uT*uS+uO);float d=hd-x;float c=d>0.?exp(-d*9.):0.;c+= .16;gl_FragColor=vec4(uC*(.6+c*1.6),c);}' });
const arcs = [], ends = [];
const mk = (a, b, hgt, col, off, sp, r) => { const m = new THREE.Vector3().lerpVectors(a, b, .5); m.y += hgt; const cv = new THREE.QuadraticBezierCurve3(a, m, b);
  const mesh = new THREE.Mesh(new THREE.TubeGeometry(cv, 140, r, 8), arcMat(col, off, sp)); scene.add(mesh); arcs.push(mesh); return cv; };
const W = (x, z) => new THREE.Vector3(x, ht(x, z, 0) + .2, z);
const main = [W(-7, 2), W(-1, -4), W(5, -1), W(11, -7)];
const mainCv = []; for (let i = 0; i < 3; i++) mainCv.push(mk(main[i], main[i + 1], 3.2 + i * .6, 0xff4b3e, i * .33, .3, .055));
for (let i = 0; i < 9; i++) { const a = W(-20 + rnd() * 40, -20 + rnd() * 18), b = W(a.x + (rnd() - .5) * 14, a.z + (rnd() - .5) * 10); mk(a, b, 1.5 + rnd() * 3, 0x8b97a8, rnd(), .15 + rnd() * .15, .025); }
const nodeGeo = new THREE.CylinderGeometry(.32, .32, .14, 6);
const mNodes = main.map((p, i) => { const last = i === main.length - 1; const n = new THREE.Mesh(nodeGeo, new THREE.MeshBasicMaterial({ color:last ? 0xF2A93B : 0xff4b3e })); n.position.copy(p); scene.add(n);
  const h = new THREE.Mesh(new THREE.RingGeometry(.5, .56, 6), new THREE.MeshBasicMaterial({ color:last ? 0xF2A93B : 0xff4b3e, transparent:true, side:THREE.DoubleSide, depthWrite:false })); h.rotation.x = -Math.PI / 2; h.position.copy(p); scene.add(h); ends.push(h); return n; });
const beam = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, 9, 8, 1, true), new THREE.MeshBasicMaterial({ color:0xF2A93B, transparent:true, opacity:.5, depthWrite:false })); beam.position.copy(main[3]).add(new THREE.Vector3(0, 4.5, 0)); scene.add(beam);
const T = [['Victim wallet', 'r', 0], ['Hop 2', '', 1], ['Bridge', '', 2], ['Exchange identified', 'a', 3]].map(([s, c, i]) => { const o = tag(s, c); o.position.copy(main[i]).add(new THREE.Vector3(0, .5, 0)); scene.add(o); return [o, i]; });
let base = { x:-3.5, cz:17, cy:5.2, ly:-1.6 };
const layout = w => { base = w < 861 ? { x:1.5, cz:22, cy:3.2, ly:2.2 } : w < 1100 ? { x:-1.5, cz:18, cy:5, ly:-1.2 } : { x:-3.8, cz:16.5, cy:5.2, ly:-1.6 }; };
const tick = t => {
  tMat.uniforms.uT.value = t; tMat.uniforms.uIn.value = ease(t / 1.6);
  arcs.forEach((a, i) => { a.material.uniforms.uT.value = t; a.material.uniforms.uIn.value = ease((t - .8 - (i < 3 ? i * .45 : 1 + i * .08)) / 1.1); });
  mNodes.forEach((n, i) => { const k = ease((t - .9 - i * .45) / .6); n.scale.setScalar(Math.max(k, .0001)); n.rotation.y = t * .5; n.position.y = main[i].y + (ht(main[i].x, main[i].z, t) - ht(main[i].x, main[i].z, 0)); ends[i].position.y = n.position.y + .02; });
  ends.forEach((h, i) => { const k = ((t + i * .5) % 2) / 2; h.scale.setScalar(1 + k * 2.2); h.material.opacity = (1 - k) * .8 * ease((t - 1 - i * .45) / .6); });
  beam.material.opacity = .45 * ease((t - 2.6) / 1); beam.position.y = mNodes[3].position.y + 4.5;
  T.forEach(([o, i]) => { o.position.y = mNodes[i].position.y + .6; o.element.classList.toggle('on', t > 1.2 + i * .5); });
  camera.position.set(base.x + Math.sin(t * .05) * 1.5 + sx * 2, base.cy - sy * 1.2, base.cz); camera.lookAt(base.x + 2.4, base.ly + .8, -3);
};
"""

# ---------- texts / layouts ----------
TXT_A = (f'<div class="P-txt"><span class="P-kick">Our services</span>'
         + h1(['Follow', 'the money.', '<span class="P-r">Find</span> <span class="P-o">the facts.</span>'])
         + f'<p class="P-lead P-fade">{LEAD}</p><div class="P-fade">{BTNS}</div>'
         + '<ul class="P-svc P-fade">' + ''.join(f'<li>{s}</li>' for s in SERV) + '</ul></div>')
CSS_A = """
.P-shade{background:linear-gradient(90deg,#0F1216 0%,rgba(15,18,22,.92) 30%,rgba(15,18,22,.35) 52%,transparent 66%),linear-gradient(0deg,#0F1216 0,transparent 18%)}
.P-txt{max-width:640px}
.P .P-svc{display:flex;flex-wrap:wrap;gap:8px;margin-top:34px}
.P-svc li{height:36px;padding:0 14px;display:inline-flex;align-items:center;gap:8px;border-radius:999px;border:1px solid rgba(255,255,255,.12);background:rgba(15,18,22,.55);backdrop-filter:blur(6px);font-size:13.5px;font-weight:600;color:#D9D4CB}
.P-svc li::before{content:"";width:7px;height:7px;clip-path:""" + HEX + """;background:#FF5A4E}
@media (max-width:860px){.P-shade{background:linear-gradient(180deg,#0F1216 0%,rgba(15,18,22,.94) 55%,rgba(15,18,22,.2) 72%,transparent 80%)}.P .P-svc{margin-top:26px}.P-svc li{height:32px;font-size:12.5px;padding:0 11px}}
"""

TXT_B = (f'<div class="P-txt"><span class="P-kick">Our services</span>'
         + h1(['Every transaction', 'leaves a <span class="P-r">trail.</span>'])
         + f'<p class="P-lead P-fade">{LEAD}</p><div class="P-fade">{BTNS}</div></div>'
         + '<div class="P-marq" aria-hidden="true"><div>' + ''.join(f'<span>{s}</span><i></i>' for s in SERV * 2) + '</div></div>')
CSS_B = """
.P{align-items:flex-start}
.P-in{position:static}
.P-shade{background:linear-gradient(180deg,#0F1216 0%,rgba(15,18,22,.9) 34%,rgba(15,18,22,.15) 56%,transparent 70%),radial-gradient(800px 380px at 50% 18%,rgba(210,51,42,.14),transparent 70%)}
.P-txt{text-align:center;max-width:1000px;margin:0 auto}
.P-txt .P-lead{margin-left:auto;margin-right:auto}
.P-txt .P-btns{justify-content:center}
.P-marq{position:absolute;left:0;right:0;bottom:26px;overflow:hidden;mask-image:linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent);pointer-events:none}
.P-marq>div{display:flex;align-items:center;gap:34px;width:max-content;animation:P-mq 46s linear infinite}
.P-marq span{font-weight:800;font-size:clamp(34px,4vw,60px);letter-spacing:-.04em;color:transparent;-webkit-text-stroke:1.2px rgba(242,238,230,.22);white-space:nowrap}
.P-marq i{width:14px;height:16px;clip-path:""" + HEX + """;background:#D2332A;flex:none}
@keyframes P-mq{to{transform:translateX(-50%)}}
@media (min-width:861px){.P{min-height:min(100svh,980px)}}
@media (max-width:860px){.P-txt{text-align:left}.P-txt .P-lead{margin-left:0}.P-shade{background:linear-gradient(180deg,#0F1216 0%,rgba(15,18,22,.94) 58%,rgba(15,18,22,.2) 74%,transparent 82%)}.P-marq{bottom:14px}.P-marq span{font-size:30px}}
"""

FACTS = [('2019', 'In business since', 2019), ('A+', 'BBB rating', None), ('7', 'Years in Los Angeles', 7), ('188693', 'CA investigation license No.', None)]
TXT_C = (f'<div class="P-txt"><span class="P-kick">Our services</span>'
         + h1(['Trace it.', 'Prove it.', '<span class="P-o">Report it.</span>'])
         + f'<p class="P-lead P-fade">{LEAD}</p><div class="P-fade">{BTNS}</div></div>'
         + '<div class="P-facts P-fade">' + ''.join(
             f'<div><b{" data-n=" + chr(34) + str(n) + chr(34) if n else ""}>{v}</b><span>{l}</span></div>' for v, l, n in FACTS) + '</div>')
CSS_C = """
.P{flex-direction:column;justify-content:center;align-items:stretch}
.P-shade{background:linear-gradient(90deg,#0F1216 0%,rgba(15,18,22,.9) 28%,rgba(15,18,22,.2) 55%,transparent 70%),linear-gradient(0deg,#0F1216 0,transparent 22%)}
.P-txt{max-width:640px}
.P-facts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:clamp(40px,4vw,56px);border-radius:22px;background:rgba(21,25,31,.6);border:1px solid rgba(255,255,255,.1);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);overflow:hidden}
.P-facts>div{padding:24px 26px;display:flex;flex-direction:column;gap:6px;min-width:0}
.P-facts>div+div{border-left:1px solid rgba(255,255,255,.08)}
.P-facts b{font-weight:800;font-size:clamp(32px,3vw,46px);letter-spacing:-.045em;line-height:1;color:#F2EEE6;font-variant-numeric:tabular-nums}
.P-facts>div:first-child b{color:#FF5A4E}
.P-facts span{color:#A9A49A;font-size:14.5px}
@media (max-width:860px){.P-shade{background:linear-gradient(180deg,#0F1216 0%,rgba(15,18,22,.94) 52%,rgba(15,18,22,.25) 70%,transparent 80%)}
.P-facts{grid-template-columns:1fr 1fr;margin-top:34px;position:relative;z-index:1}.P-facts>div{padding:18px}.P-facts>div:nth-child(3){border-left:0}.P-facts>div:nth-child(n+3){border-top:1px solid rgba(255,255,255,.08)}.P-facts b{font-size:32px}.P-facts span{font-size:13px}}
@media (max-width:860px){.P{padding-bottom:400px!important}.P-facts{margin-top:28px}}
"""
COUNT_JS = """
const io2 = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; io2.disconnect();
  root.querySelectorAll('[data-n]').forEach(b => { const n = +b.dataset.n, from = n > 100 ? n - 40 : 0, t0 = performance.now();
    const st = now => { const k = Math.min((now - t0) / 1600, 1); b.textContent = Math.round(from + (n - from) * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(st); }; requestAnimationFrame(st); }); }), { threshold:.3 });
if (!reduce) io2.observe(root.querySelector('.P-facts'));
"""

def page(P, txt, css, scene, extra_import='', bs='.6', bt='.28'):
    js = BOOT.replace('__SCENE__', scene).replace('__EXTRA__', extra_import).replace('__BS__', bs).replace('__BT__', bt)
    if P == 'xc':
        js = js.replace("root.classList.add('gl');", "root.classList.add('gl');\n" + COUNT_JS)
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{CSS}{css}{MOBILE}</style>
<section class="P" id="services-hero" aria-labelledby="P-title">
<div class="P-floor" aria-hidden="true"></div>
<div class="P-stage" aria-hidden="true"></div><div class="P-shade" aria-hidden="true"></div>
<div class="P-in">{txt}</div>
</section>
<script type="importmap">{{"imports":{{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}}}</script>
<script type="module">{js}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'P-", f"'{P}-"), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), (' P-', f' {P}-')]:
        block = block.replace(a, b)
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body style="margin:0;background:#0F1216">\n{block}\n</body></html>\n')
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')

page('xa', TXT_A, CSS_A, SCENE_A, bs='.55', bt='.3')
page('xb', TXT_B, CSS_B, SCENE_B, "import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';", bs='.5', bt='.42')
page('xc', TXT_C, CSS_C, SCENE_C, bs='.75', bt='.2')
print('ok')
