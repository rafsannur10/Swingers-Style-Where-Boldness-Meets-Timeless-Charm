# Services page, sections after the grid: recovery process (ra/rb/rc), cases (sx), report anatomy (sy), recovery-scam flags (sz), FAQ (sf), CTA (sg)
import pathlib, json, html as H
HERE = pathlib.Path(__file__).parent
src = (HERE.parent / 's13' / 'build.py').read_text()
exec(src[:src.index('# ---------------- A: tabbed card grid')])
OUT = HERE
TEL, PHONE = 'tel:+13522195364', '+1 (352) 219-5364'
BBB = 'https://www.bbb.org/us/ca/los-angeles/profile/investigator/premier-consulting-risk-management-group-llc-1216-1083734'
SOS = 'https://bizfileonline.sos.ca.gov/search/business'

ICON['lock'] = f'''<path d="M60 12 L96 26 V58 C96 82 80 98 60 108 C40 98 24 82 24 58 V26 Z" fill="#1A1F26" stroke="{G}" stroke-width="1.6" stroke-linejoin="round"/>
<rect x="44" y="56" width="32" height="26" rx="5" fill="{R}"/><path d="M50 56 v-7 a10 10 0 0 1 20 0 v7" fill="none" stroke="{C}" stroke-width="3.2" stroke-linecap="round"><animate attributeName="d" values="M50 56 v-7 a10 10 0 0 1 20 0 v7;M50 56 v-7 a10 10 0 0 1 20 0 v-3;M50 56 v-7 a10 10 0 0 1 20 0 v7;M50 56 v-7 a10 10 0 0 1 20 0 v7" keyTimes="0;.15;.3;1" dur="4s" repeatCount="indefinite"/></path>
<circle cx="60" cy="67" r="3.2" fill="#fff"/><path d="M60 69v6" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>
<path d="M60 12 L96 26 V58 C96 82 80 98 60 108 C40 98 24 82 24 58 V26 Z" fill="none" stroke="{R}" stroke-width="2" stroke-dasharray="300" stroke-dashoffset="300"><animate attributeName="stroke-dashoffset" values="300;0;0" keyTimes="0;.5;1" dur="4s" repeatCount="indefinite"/></path>'''
ICON['handoff'] = f'''<rect x="12" y="34" width="40" height="52" rx="6" fill="#1A1F26" stroke="{G}" stroke-width="1.6"/><path d="M20 46h22M20 55h16M20 64h20" stroke="{G}" stroke-width="3" stroke-linecap="round"/><path d="M20 76 L27 71 L33 74 L42 66" fill="none" stroke="{R}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
<path id="P-hp" d="M54 60 C66 60, 70 60, 80 60" fill="none" stroke="{R}" stroke-width="1.6" stroke-dasharray="3 4"/>
<circle r="3.4" fill="{R}"><animateMotion dur="1.6s" repeatCount="indefinite"><mpath href="#P-hp"/></animateMotion></circle>
<path d="M82 50 L96 42 L110 50 Z M85 53v18 M92 53v18 M100 53v18 M107 53v18 M82 74h28" fill="none" stroke="{C}" stroke-width="1.8" stroke-linejoin="round"/>
<g transform="translate(106 86)"><circle r="10" fill="#3FCB7E"><animate attributeName="r" values="10;11.5;10" dur="1.6s" repeatCount="indefinite"/></circle><path d="M-4.5 0 L-1 3.5 L5 -3" fill="none" stroke="#0F1216" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>'''

# ---------- recovery steps ----------
STEPS = [
 ('lock', 'Secure', 'Stop and secure', 'Right away',
  ['Stop sending money, even if you are asked for fees or taxes to release your funds.', 'Change passwords, turn on two-factor login and move any remaining crypto to a wallet only you control.'],
  ['On first contact, we tell you what to stop and what to lock down before anything else.']),
 ('report', 'Evidence', 'Preserve the evidence', 'Day 1',
  ['Save wallet addresses, transaction IDs, screenshots, chats, emails and website links.', 'Do not delete the conversation or confront the scammer.'],
  ['We send you a checklist of what to collect and review everything you send for gaps.']),
 ('le', 'Report', 'Report the crime', 'Day 1 to 3',
  ['File a complaint with the FBI IC3 at ic3.gov and with your local police.', 'Tell the exchange you sent funds from, and keep every reference number.'],
  ['We explain where to report, what to include and how to describe the transactions clearly.']),
 ('trace', 'Trace', 'Trace the funds', 'After case review',
  ['Answer our follow-up questions and send any new details as they come in.'],
  ['We follow your funds hop by hop across wallets, chains, bridges and mixers, and record every transaction.']),
 ('exchange', 'Identify', 'Identify where funds landed', 'During tracing',
  ['Review our findings with us and ask anything that is unclear.'],
  ['We identify the exchanges and services that received your funds, with addresses, dates and amounts.']),
 ('handoff', 'Act', 'Report and follow up', 'On delivery',
  ['Share the report with police, IC3, the exchanges involved or your attorney.'],
  ['We deliver the forensic report, guide you on where to send it and answer follow-up questions from authorities.']),
]
HEAD_TXT = ('<span class="P-kick">Recovery process</span><h2 id="P-title">What happens after<br><span class="P-o">a crypto scam.</span></h2>'
            '<p class="P-lead">No one can guarantee you will get your money back. What helps is acting fast, keeping the evidence and getting a clear report to the people who can act on it. '
            'Here is what you do, and what we do, at each stage.</p>')
NOTE = ('<div class="P-note P-up"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16.5v.01"/></svg>'
        '<p><b>What recovery can look like.</b> An exchange may freeze funds after a request from law enforcement, your attorney may pursue a civil claim, or your report becomes the record for your complaint. '
        'Which of these happens depends on the case and the authorities, not on us.</p></div>')
def lanes(s, cls='P-lane'):
    _, _, _, _, you, we = s
    return (f'<div class="{cls} P-you"><span>You do</span><ul>' + ''.join(f'<li>{x}</li>' for x in you) + '</ul></div>'
            f'<div class="{cls} P-we"><span>We do</span><ul>' + ''.join(f'<li>{x}</li>' for x in we) + '</ul></div>')
REC_CSS = """
.P-lane>span{display:inline-flex;align-items:center;gap:8px;font:500 12px "Roboto Mono",monospace;color:#8F8A81;margin-bottom:10px}
.P-lane>span::before{content:"";width:8px;height:8px;border-radius:50%;background:#8F8A81}
.P-we>span{color:#FF8A80}.P-we>span::before{background:#FF5A4E;box-shadow:0 0 0 3px rgba(255,90,78,.2)}
.P .P-lane ul{display:grid;gap:8px}.P-lane li{position:relative;padding-left:16px;font-size:15px;line-height:1.55;color:#C9C4BA}
.P-lane li::before{content:"";position:absolute;left:0;top:.62em;width:6px;height:6px;border-radius:50%;background:rgba(242,238,230,.35)}
.P-we li{color:#E7E2D8}.P-we li::before{background:#FF5A4E}
.P-note{display:flex;gap:16px;align-items:flex-start;margin-top:clamp(36px,4vw,56px);padding:22px 26px;border-radius:20px;border:1px solid rgba(242,169,59,.3);background:rgba(242,169,59,.06)}
.P-note svg{flex:none;width:24px;height:24px;fill:none;stroke:#F2A93B;stroke-width:2;stroke-linecap:round;margin-top:2px}
.P-note p{color:#C9C4BA;font-size:15.5px;line-height:1.6}.P-note b{color:#F7C77A;font-weight:700}
@media (max-width:860px){.P-note{padding:18px;gap:12px}.P-note p{font-size:14.5px}}
"""

# ---------- RA: scroll-driven 3D path through six gates ----------
HTML_RA = ('<div class="P-in"><header class="P-head P-up">' + HEAD_TXT + '</header><div class="P-sc"><div class="P-stage" aria-hidden="true"><div class="P-cv"></div>'
           '<div class="P-hud"><b class="P-hn">01</b><span>/ 06</span><i><em></em></i><small class="P-ht">Stop and secure</small></div></div><div class="P-steps">' +
           ''.join(f'<article class="P-st{" on" if i == 0 else ""}" data-i="{i}"><div class="P-sh"><span class="P-num">Step {i + 1} of 6</span><span class="P-time">{s[3]}</span></div>'
                   f'<h3>{s[2]}</h3><div class="P-lns">{lanes(s)}</div></article>' for i, s in enumerate(STEPS)) + '</div></div>' + NOTE + '</div>')
CSS_RA = REC_CSS + """
.P{overflow:clip!important;background:radial-gradient(900px 600px at 20% 30%,rgba(210,51,42,.10),transparent 70%),#0F1216}
.P-head{max-width:760px;margin-bottom:clamp(40px,5vw,64px)}.P-head .P-lead{margin-top:22px}
.P-sc{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(32px,4vw,64px);align-items:start}
.P-stage{position:sticky;top:96px;height:min(calc(100vh - 140px),720px);border-radius:30px;overflow:hidden;border:1px solid rgba(255,255,255,.08);background:radial-gradient(circle at 50% 60%,#1A1F26,#0C0F13 75%)}
.P-cv{position:absolute;inset:0}.P-cv canvas{display:block;width:100%!important;height:100%!important}
.P-hud{position:absolute;left:24px;right:24px;bottom:22px;display:flex;align-items:center;gap:12px;font:500 13px "Roboto Mono",monospace;color:#8F8A81}
.P-hud b{font:800 34px "Manrope",sans-serif;letter-spacing:-.04em;color:#F2EEE6}
.P-hud i{flex:1;height:3px;border-radius:3px;background:rgba(255,255,255,.1);overflow:hidden}.P-hud em{display:block;height:100%;width:16.6%;background:#FF5A4E;transition:width .5s cubic-bezier(.2,.7,.2,1)}
.P-hud small{font-size:13px;color:#D9D4CB}
.P-tg{transition:opacity .4s,color .4s,border-color .4s!important;padding:6px 11px;border-radius:999px;background:rgba(15,18,22,.85);border:1px solid rgba(255,255,255,.14);font:500 11.5px "Roboto Mono",monospace;color:#B4AFA5;white-space:nowrap;transition:color .4s,border-color .4s;transform:translateY(-34px)}
.P-tg.on{color:#FF8A80;border-color:rgba(255,90,78,.55)}.P-tg.end.on{color:#F7C77A;border-color:rgba(242,169,59,.6)}
.P-steps{display:grid}
.P-st{min-height:min(64vh,560px);display:flex;flex-direction:column;justify-content:center;padding:28px 0;opacity:.32;transition:opacity .5s}
.P-st.on{opacity:1}
.P-sh{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.P-num{font:500 13px "Roboto Mono",monospace;color:#FF5A4E}
.P-time{padding:5px 10px;border-radius:999px;border:1px solid rgba(255,255,255,.14);font-size:12.5px;font-weight:600;color:#D9D4CB}
.P-st h3{font-size:clamp(28px,2.6vw,40px);letter-spacing:-.04em}
.P-lns{display:grid;gap:14px;margin-top:22px}
.P-lane{padding:18px 20px;border-radius:18px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08)}
.P-we{background:linear-gradient(120deg,rgba(210,51,42,.12),rgba(255,255,255,.02));border-color:rgba(255,90,78,.25)}
@media (max-width:860px){
.P-sc{grid-template-columns:1fr;gap:0}
.P-stage{top:0;height:40svh;margin:0 -16px;border-radius:0 0 24px 24px;z-index:2;border-width:0 0 1px}
.P-hud{left:16px;right:16px;bottom:14px}.P-hud b{font-size:26px}.P-hud small{display:none}
.P-st{min-height:0;padding:34px 0 10px;opacity:1}
.P-st h3{font-size:27px}
.P-tg{font-size:10px;padding:4px 8px}}
"""
JS_RA = """
const root = document.querySelector('.P'); root.classList.add('in');
"""
MOD_RA = r"""
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { CSS2DRenderer, CSS2DObject } from 'three/addons/renderers/CSS2DRenderer.js';
const root = document.querySelector('.P'), host = root.querySelector('.P-cv'), steps = [...root.querySelectorAll('.P-st')];
const hn = root.querySelector('.P-hn'), ht = root.querySelector('.P-ht'), bar = root.querySelector('.P-hud em');
const NAMES = __NAMES__, SHORT = __SHORT__;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.outputColorSpace = THREE.SRGBColorSpace;
host.appendChild(renderer.domElement);
const labels = new CSS2DRenderer(); labels.domElement.style.cssText = 'position:absolute;inset:0;pointer-events:none'; host.appendChild(labels.domElement);
const scene = new THREE.Scene(); scene.fog = new THREE.Fog(0x0c0f13, 14, 46);
const cam = new THREE.PerspectiveCamera(42, 1, .1, 120);
const RED = new THREE.Color(0xff5a4e), AMB = new THREE.Color(0xf2a93b), GRY = new THREE.Color(0x4a5361);
// path
const G = []; for (let i = 0; i < 6; i++) G.push(new THREE.Vector3(Math.sin(i * 1.25) * 2.6, Math.cos(i * .95) * .7, -i * 6.5));
const pts = [new THREE.Vector3(-1.5, .6, 7), ...G, new THREE.Vector3(G[5].x + 2, G[5].y, -42)];
const curve = new THREE.CatmullRomCurve3(pts, false, 'centripetal');
const N = 600, samples = curve.getSpacedPoints(N);
const uG = G.map(g => { let b = 0, d = 1e9; samples.forEach((p, k) => { const e = p.distanceToSquared(g); if (e < d) { d = e; b = k; } }); return b / N; });
const base = new THREE.Mesh(new THREE.TubeGeometry(curve, 600, .035, 6), new THREE.MeshBasicMaterial({ color: 0x3a424e, transparent: true, opacity: .8 })); scene.add(base);
const progGeo = new THREE.TubeGeometry(curve, 600, .045, 8);
const prog = new THREE.Mesh(progGeo, new THREE.MeshBasicMaterial({ color: RED })); scene.add(prog);
const glowM = new THREE.Mesh(new THREE.TubeGeometry(curve, 600, .14, 8), new THREE.MeshBasicMaterial({ color: RED, transparent: true, opacity: .07, blending: THREE.AdditiveBlending, depthWrite: false })); scene.add(glowM);
const perSeg = progGeo.index.count / 600;
// gates
const gates = G.map((g, i) => {
  const grp = new THREE.Group(); grp.position.copy(g);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(1.35, .04, 8, 6), new THREE.MeshBasicMaterial({ color: GRY.clone() })); ring.rotation.z = Math.PI / 6;
  const ring2 = new THREE.Mesh(new THREE.TorusGeometry(1.75, .015, 6, 6), new THREE.MeshBasicMaterial({ color: GRY.clone(), transparent: true, opacity: .5 })); ring2.rotation.z = Math.PI / 6;
  const fill = new THREE.Mesh(new THREE.CircleGeometry(1.3, 6), new THREE.MeshBasicMaterial({ color: RED, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide })); fill.rotation.z = Math.PI / 6;
  grp.add(ring, ring2, fill);
  const t = document.createElement('div'); t.className = 'P-tg' + (i === 5 ? ' end' : ''); t.textContent = String(i + 1).padStart(2, '0') + ' ' + SHORT[i];
  const l = new CSS2DObject(t); l.position.set(0, 1.9, 0); grp.add(l);
  grp.rotation.y = .5; scene.add(grp); return { grp, ring, ring2, fill, t, k: 0 };
});
// floor points
{ const p = []; for (let x = -16; x <= 16; x += 1) for (let z = 10; z >= -48; z -= 1) p.push(x, -2.6 + Math.sin(x * .4 + z * .3) * .12, z);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3));
  scene.add(new THREE.Points(g, new THREE.PointsMaterial({ color: 0x5b6573, size: .05, transparent: true, opacity: .55 }))); }
// dust
{ const p = []; for (let i = 0; i < 260; i++) p.push((Math.random() - .5) * 26, Math.random() * 8 - 2, 8 - Math.random() * 54);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3));
  scene.add(new THREE.Points(g, new THREE.PointsMaterial({ color: 0xff8a80, size: .05, transparent: true, opacity: .5 }))); }
// comet
const cv = document.createElement('canvas'); cv.width = cv.height = 64; const cx = cv.getContext('2d'); const gr = cx.createRadialGradient(32, 32, 0, 32, 32, 32);
gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.25, 'rgba(255,120,100,.8)'); gr.addColorStop(1, 'rgba(255,90,78,0)'); cx.fillStyle = gr; cx.fillRect(0, 0, 64, 64);
const head = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(cv), blending: THREE.AdditiveBlending, depthWrite: false })); head.scale.setScalar(.8); scene.add(head);
const composer = new EffectComposer(renderer); composer.addPass(new RenderPass(scene, cam));
const bloom = new UnrealBloomPass(new THREE.Vector2(1, 1), .42, .45, .32); composer.addPass(bloom); composer.addPass(new OutputPass());
const size = () => { const w = host.clientWidth, h = host.clientHeight; renderer.setSize(w, h, false); composer.setSize(w, h); labels.setSize(w, h); cam.aspect = w / h; cam.fov = w < 600 ? 55 : 42; cam.updateProjectionMatrix(); };
new ResizeObserver(size).observe(host); size();
// scroll -> step
let target = 0, cur = 0, active = -1;
const onScroll = () => { const mid = innerHeight * (innerWidth < 861 ? .62 : .5); let f = 0;
  const c = steps.map(s => { const r = s.getBoundingClientRect(); return r.top + r.height / 2; });
  if (mid <= c[0]) f = 0; else if (mid >= c[5]) f = 5; else for (let i = 0; i < 5; i++) if (mid >= c[i] && mid < c[i + 1]) f = i + (mid - c[i]) / (c[i + 1] - c[i]);
  target = f; const a = Math.round(f);
  if (a !== active) { active = a; steps.forEach((s, i) => s.classList.toggle('on', i === a)); hn.textContent = String(a + 1).padStart(2, '0'); ht.textContent = NAMES[a]; bar.style.width = (a + 1) / 6 * 100 + '%'; } };
addEventListener('scroll', onScroll, { passive: true }); addEventListener('resize', onScroll); onScroll();
const uAt = f => { const i = Math.floor(f), k = f - i; return i >= 5 ? uG[5] : uG[i] + (uG[i + 1] - uG[i]) * k; };
let vis = true; new IntersectionObserver(es => vis = es[0].isIntersecting).observe(host);
const tmp = new THREE.Vector3(), look = new THREE.Vector3(), camPos = new THREE.Vector3(); let first = true;
const frame = t => {
  cur += (target - cur) * (reduce ? 1 : .06);
  const u = Math.max(.02, uAt(cur));
  prog.geometry.setDrawRange(0, Math.floor(u * 600) * perSeg); glowM.geometry.setDrawRange(0, Math.floor(u * 600) * perSeg);
  curve.getPointAt(u, tmp); head.position.copy(tmp); head.scale.setScalar(.8 + Math.sin(t * .006) * .12);
  curve.getPointAt(u, camPos); curve.getPointAt(Math.min(1, u + .04), look);
  camPos.add(innerWidth < 861 ? new THREE.Vector3(6, 5.5, 12) : new THREE.Vector3(8, 5.5, 11));
  if (first) { cam.position.copy(camPos); first = false; } else cam.position.lerp(camPos, reduce ? 1 : .05);
  cam.lookAt(look);
  gates.forEach((g, i) => { const reached = cur >= i - .35; g.k += ((reached ? 1 : 0) - g.k) * .08; const col = i === 5 ? AMB : RED;
    g.ring.material.color.copy(GRY).lerp(col, g.k); g.ring2.material.color.copy(GRY).lerp(col, g.k); g.fill.material.opacity = Math.round(cur) === i ? g.k * (.14 + Math.sin(t * .004) * .05) : 0;
    g.ring2.rotation.z = Math.PI / 6 + t * .0003 * (i % 2 ? 1 : -1); g.t.classList.toggle('on', reached); const ai = Math.round(cur); g.t.style.opacity = i === ai ? 1 : i === ai + 1 ? .55 : 0; });
  composer.render(); labels.render(scene, cam);
};
if (reduce) { frame(0); addEventListener('scroll', () => requestAnimationFrame(() => frame(0)), { passive: true }); }
else renderer.setAnimationLoop(t => { if (vis) frame(t); });
"""
MOD_RA = MOD_RA.replace('__NAMES__', json.dumps([s[2] for s in STEPS])).replace('__SHORT__', json.dumps([s[1] for s in STEPS]))

# ---------- RB: swimlane infographic ----------
HTML_RB = ('<div class="P-in"><header class="P-head P-up">' + HEAD_TXT + '</header><div class="P-sw"><div class="P-lbl" aria-hidden="true"><span></span><span>You do</span><span>We do</span></div>'
           '<ol class="P-cols">' + ''.join(
               f'<li class="P-col P-up" style="--d:{.1 + i * .08:.2f}s"><div class="P-top"><div class="P-ic">{icon(s[0])}</div><span class="P-time">{s[3]}</span><h3><small>Step {i + 1}</small>{s[2]}</h3></div>'
               f'<div class="P-node" aria-hidden="true"><i></i></div>{lanes(s)}</li>' for i, s in enumerate(STEPS)) + '</ol><div class="P-trk" aria-hidden="true"><i></i></div></div>' + NOTE + '</div>')
CSS_RB = REC_CSS + """
.P{background:linear-gradient(180deg,#0F1216,#12161B)}
.P-head{text-align:center;max-width:820px;margin:0 auto clamp(48px,5vw,72px)}.P-head .P-lead{margin:22px auto 0}
.P-sw{position:relative}
.P-lbl{display:none!important}
.P-lbl{display:grid;grid-template-rows:var(--th,250px) 40px 1fr 1fr;gap:12px}
.P-lbl span{display:flex;align-items:center;justify-content:flex-end;font:500 12px "Roboto Mono",monospace;color:#8F8A81;writing-mode:vertical-rl;transform:rotate(180deg);justify-content:center}
.P-lbl span:nth-child(2){grid-row:3}.P-lbl span:nth-child(3){grid-row:4;color:#FF8A80}
.P .P-cols{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));grid-template-rows:auto 40px auto auto;gap:12px;padding:0;margin:0;list-style:none!important}
.P-col{display:grid;grid-row:span 4;grid-template-rows:subgrid;gap:12px}
.P-top{display:flex;flex-direction:column;align-items:flex-start;gap:12px;padding:20px 18px;border-radius:22px;background:#171B21;border:1px solid rgba(255,255,255,.08)}
.P-ic{width:72px;height:72px}
.P-time{padding:4px 9px;border-radius:999px;border:1px solid rgba(255,255,255,.14);font-size:11.5px;font-weight:600;color:#D9D4CB}
.P-top h3{font-size:19px;letter-spacing:-.025em}.P-top h3 small{display:block;margin-bottom:4px;font:500 11.5px "Roboto Mono",monospace;color:#FF5A4E;letter-spacing:0}
.P-node{position:relative;display:grid;place-items:center}
.P-node i{position:relative;z-index:1;width:16px;height:18px;clip-path:""" + HEX + """;background:#2A313B;transition:background .4s var(--d,0s)}
.P.in .P-node i{background:#FF5A4E}.P-col:last-child .P-node i{background:#2A313B}.P.in .P-col:last-child .P-node i{background:#F2A93B}
.P-trk{position:absolute;left:0;right:0;top:calc(var(--th,250px) + 31px);height:2px;background:rgba(255,255,255,.1);pointer-events:none}
.P-trk i{display:block;height:100%;width:0;background:linear-gradient(90deg,#FF5A4E,#F2A93B);transition:width 2.2s cubic-bezier(.4,0,.2,1) .3s;box-shadow:0 0 12px rgba(255,90,78,.7)}
.P.in .P-trk i{width:100%}
.P-lane{padding:16px;border-radius:18px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08)}
.P-lane li{font-size:14px}
.P-we{background:linear-gradient(160deg,rgba(210,51,42,.14),rgba(255,255,255,.02));border-color:rgba(255,90,78,.25)}
.P-col:hover .P-top{border-color:rgba(255,90,78,.4)}
@media (max-width:1180px){.P-sw{grid-template-columns:1fr}.P-lbl,.P-trk{display:none}
.P .P-cols{grid-template-columns:1fr 1fr 1fr;grid-template-rows:none}.P-col{grid-row:auto;grid-template-rows:none;align-content:start}.P-node{display:none}.P-lane>span{display:inline-flex}}
@media (max-width:860px){.P-head{text-align:left}.P-head .P-lead{margin:18px 0 0}
.P .P-cols{grid-template-columns:1fr;gap:0;position:relative;padding-left:34px}
.P .P-cols::before{content:"";position:absolute;left:8px;top:10px;bottom:10px;width:2px;background:linear-gradient(#FF5A4E,#F2A93B)}
.P-col{position:relative;gap:10px;padding-bottom:30px}
.P-col::before{content:"";position:absolute;left:-34px;top:26px;width:18px;height:20px;clip-path:""" + HEX + """;background:#FF5A4E}
.P-col:last-child::before{background:#F2A93B}
.P-top{flex-direction:row;flex-wrap:wrap;align-items:center;padding:16px;gap:10px 14px}.P-ic{width:56px;height:56px}.P-top h3{flex:1 1 60%;font-size:20px}.P-time{order:3}
.P-lane{padding:14px 16px}}
"""
JS_RB = REVEAL + """
const fit = () => { const t = [...root.querySelectorAll('.P-top')]; t.forEach(x => x.style.minHeight = ''); const h = Math.max(...t.map(x => x.offsetHeight)); root.style.setProperty('--th', h + 'px'); };
addEventListener('resize', fit); document.fonts && document.fonts.ready.then(fit); fit();
"""

# ---------- RC: interactive auto-playing stepper ----------
HTML_RC = ('<div class="P-in"><div class="P-wrap"><header class="P-head P-up">' + HEAD_TXT + '</header><div class="P-ui P-up"><div class="P-tabs" role="tablist" aria-label="Recovery steps">' + ''.join(
              f'<button type="button" role="tab" id="P-t{i}" aria-controls="P-p{i}" aria-selected="{"true" if i == 0 else "false"}"><span class="P-n">{i + 1:02d}</span><span class="P-tt"><b>{s[2]}</b><small>{s[3]}</small></span><i class="P-pg"></i></button>'
              for i, s in enumerate(STEPS)) + '</div><div class="P-panels">' + ''.join(
              f'<div class="P-pn{" on" if i == 0 else ""}" role="tabpanel" id="P-p{i}" aria-labelledby="P-t{i}"{"" if i == 0 else " hidden"}><div class="P-vis"><div class="P-big">{icon(s[0])}</div><span class="P-cnt">Step {i + 1} of 6</span></div>'
              f'<div class="P-det"><span class="P-time">{s[3]}</span><h3>{s[2]}</h3><div class="P-lns">{lanes(s)}</div></div></div>' for i, s in enumerate(STEPS)) +
           '</div></div></div>' + NOTE + '</div>')
CSS_RC = REC_CSS + """
.P{background:radial-gradient(900px 520px at 100% 0,rgba(210,51,42,.12),transparent 70%),#0F1216}
.P-head{max-width:780px;margin-bottom:clamp(40px,4vw,56px)}.P-head .P-lead{margin-top:22px}
.P-ui{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,2fr);gap:18px}
.P-tabs{display:grid;gap:8px;align-content:start}
.P-tabs button{all:unset;box-sizing:border-box;position:relative;cursor:pointer;display:flex!important;align-items:center;gap:16px;padding:16px 18px!important;border-radius:18px!important;border:1px solid rgba(255,255,255,.08)!important;background:rgba(255,255,255,.02)!important;overflow:hidden;transition:background-color .3s,border-color .3s}
.P-tabs button:hover{border-color:rgba(255,255,255,.22)!important}
.P-tabs button[aria-selected="true"]{background:#171B21!important;border-color:rgba(255,90,78,.45)!important}
.P-n{display:grid;place-items:center;flex:none;width:42px;height:46px;clip-path:""" + HEX + """;background:#232932;font:800 14px "Manrope",sans-serif;color:#B4AFA5;transition:background .3s,color .3s}
button[aria-selected="true"] .P-n{background:#D2332A;color:#fff}
.P-tt{display:grid;gap:2px}.P-tt b{font:700 16px "Manrope",sans-serif;color:#F2EEE6}.P-tt small{font:500 12px "Roboto Mono",monospace;color:#8F8A81}
.P-pg{position:absolute;left:0;bottom:0;height:2px;width:0;background:#FF5A4E}
.P-panels{position:relative;border-radius:30px;border:1px solid rgba(255,255,255,.08);background:linear-gradient(160deg,#181C22,#12161B);overflow:hidden;min-height:520px}
.P-pn{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);height:100%}
.P-pn[hidden]{display:none!important}
.P-pn.on{animation:P-in .6s cubic-bezier(.2,.7,.2,1)}
@keyframes P-in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.P-vis{position:relative;display:grid;place-items:center;border-right:1px solid rgba(255,255,255,.07);
  background:radial-gradient(circle at 50% 50%,rgba(255,90,78,.16),transparent 60%),linear-gradient(rgba(150,165,185,.07) 1px,transparent 1px) 0 0/28px 28px,linear-gradient(90deg,rgba(150,165,185,.07) 1px,transparent 1px) 0 0/28px 28px}
.P-big{width:min(78%,260px);aspect-ratio:1}
.P-cnt{position:absolute;left:22px;top:20px;font:500 12.5px "Roboto Mono",monospace;color:#FF5A4E}
.P-det{padding:clamp(28px,3vw,44px);display:flex;flex-direction:column;justify-content:center}
.P-time{align-self:flex-start;padding:5px 10px;border-radius:999px;border:1px solid rgba(255,255,255,.14);font-size:12.5px;font-weight:600;color:#D9D4CB}
.P-det h3{margin-top:14px;font-size:clamp(28px,2.6vw,38px);letter-spacing:-.04em}
.P-lns{display:grid;gap:12px;margin-top:22px}
.P-lane{padding:16px 18px;border-radius:16px;background:rgba(255,255,255,.03);border:1px solid rgba(255,255,255,.08)}
.P-we{background:linear-gradient(120deg,rgba(210,51,42,.12),rgba(255,255,255,.02));border-color:rgba(255,90,78,.25)}
@media (max-width:1100px){.P-ui{grid-template-columns:1fr}.P-tabs{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:860px){
.P-tabs{display:flex;overflow-x:auto;margin:0 -16px;padding:0 16px 4px;scrollbar-width:none;gap:8px}.P-tabs::-webkit-scrollbar{display:none}
.P-tabs button{flex:none;padding:10px 14px 10px 10px!important;gap:10px;border-radius:999px!important}
.P-n{width:30px;height:33px;font-size:12px}.P-tt small{display:none}.P-tt b{font-size:14px;white-space:nowrap}
.P-panels{min-height:0;border-radius:24px}
.P-pn{grid-template-columns:1fr}.P-vis{height:200px;border-right:0;border-bottom:1px solid rgba(255,255,255,.07)}.P-big{width:150px}
.P-det{padding:22px 18px}.P-det h3{font-size:26px}}
"""
JS_RC = REVEAL + """
const tabs = [...root.querySelectorAll('[role="tab"]')], pns = [...root.querySelectorAll('[role="tabpanel"]')], still = matchMedia('(prefers-reduced-motion: reduce)').matches;
let cur = 0, auto = !still, t0 = performance.now(), DUR = 7000, paused = false, seen = false;
const show = (i, focus) => { cur = i; tabs.forEach((t, k) => { t.setAttribute('aria-selected', k === i ? 'true' : 'false'); t.tabIndex = k === i ? 0 : -1; t.querySelector('.P-pg').style.width = '0'; });
  pns.forEach((p, k) => { p.hidden = k !== i; p.classList.toggle('on', k === i); });
  if (focus) tabs[i].focus(); if (innerWidth < 861) tabs[i].scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' }); t0 = performance.now(); };
tabs.forEach((t, i) => { t.addEventListener('click', () => { auto = false; show(i); });
  t.addEventListener('keydown', e => { const d = e.key === 'ArrowDown' || e.key === 'ArrowRight' ? 1 : e.key === 'ArrowUp' || e.key === 'ArrowLeft' ? -1 : 0; if (d) { e.preventDefault(); auto = false; show((i + d + 6) % 6, true); } }); });
const ui = root.querySelector('.P-ui'); ui.addEventListener('pointerenter', () => paused = true); ui.addEventListener('pointerleave', () => { paused = false; t0 = performance.now(); });
new IntersectionObserver(es => { seen = es[0].isIntersecting; if (seen) t0 = performance.now(); }, { threshold: .4 }).observe(ui);
const loop = now => { if (auto && seen && !paused) { const k = Math.min(1, (now - t0) / DUR); tabs[cur].querySelector('.P-pg').style.width = k * 100 + '%'; if (k >= 1) show((cur + 1) % 6); } requestAnimationFrame(loop); };
requestAnimationFrame(loop);
"""

# ---------- SX: scams we trace ----------
I24 = {
 'chart': '<path d="M3 20h18"/><path d="M5 16l4-5 3 3 6-7"/><path d="M15 7h3v3"/><path d="M19 13l-3 4" stroke="#FF5A4E"/>',
 'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M9 11h2l1-2 1.5 4 1-2H16" stroke="#FF5A4E"/>',
 'hook': '<path d="M12 3v9a4 4 0 1 1-4-4"/><path d="M8 8l-2 2" /><rect x="14" y="14" width="7" height="6" rx="1.5" stroke="#FF5A4E"/>',
 'bank': '<path d="M3 9l9-5 9 5z"/><path d="M5 10v8M10 10v8M14 10v8M19 10v8M3 20h18"/><path d="M8 3l8 18" stroke="#FF5A4E"/>',
 'mask': '<path d="M4 6c3 1 13 1 16 0v5c0 4.5-3.6 8-8 8s-8-3.5-8-8z"/><path d="M8 11h2M14 11h2" stroke="#FF5A4E"/><path d="M9.5 15.5c1.5 1 3.5 1 5 0"/>',
 'lockx': '<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/><path d="M10 13l4 4M14 13l-4 4" stroke="#FF5A4E"/>',
 'repeat': '<path d="M4 9a8 8 0 0 1 14-3l2 2"/><path d="M20 4v4h-4"/><path d="M20 15a8 8 0 0 1-14 3l-2-2"/><path d="M4 20v-4h4"/><path d="M12 9v4M12 15.5v.01" stroke="#FF5A4E"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/><path d="M15 15h6M18 12v6" stroke="#FF5A4E"/>',
}
CASES = [
 ('chart', 'Investment platform scams', 'Trading sites that show fake profits, then block your withdrawals or demand more fees.'),
 ('heart', 'Romance and pig-butchering', 'A trusted online contact slowly steers you into a fake crypto investment.'),
 ('hook', 'Phishing and wallet drainers', 'A fake site, link or approval request that empties your wallet in seconds.'),
 ('bank', 'Fake exchanges and apps', 'Lookalike exchanges or apps that take deposits and never let you withdraw.'),
 ('mask', 'Impersonation scams', 'Someone posing as a bank, government agency, employer or support team.'),
 ('lockx', 'Extortion and ransom', 'Crypto payments demanded under threat, from sextortion to ransomware.'),
 ('repeat', 'Recovery scams', 'People who promise to get your money back, then take a fee and disappear.'),
 ('mail', 'Business payment fraud', 'Fake invoices or changed payment details that send company funds to a scammer.'),
]
HTML_SX = ('<div class="P-in"><div class="P-top"><div class="P-up"><span class="P-kick">Cases we trace</span><h2 id="P-title">Scams we <span class="P-o">investigate.</span></h2></div>'
           '<p class="P-lead P-up">Every scam leaves a record on the blockchain. These are the cases we see most often. If yours is not listed, tell us what happened anyway.</p></div>'
           '<ul class="P-cs">' + ''.join(f'<li class="P-c P-up" style="--d:{.05 * (i % 4):.2f}s"><span class="P-ci"><svg viewBox="0 0 24 24" aria-hidden="true">{I24[k]}</svg></span><h3>{t}</h3><p>{d}</p></li>' for i, (k, t, d) in enumerate(CASES)) + '</ul></div>')
CSS_SX = """
.P{background:#0F1216}
.P-top{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:end;margin-bottom:clamp(36px,4vw,56px)}
.P .P-cs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid rgba(255,255,255,.1);border-left:1px solid rgba(255,255,255,.1)}
.P .P-c{position:relative;padding:30px 26px 32px;border-right:1px solid rgba(255,255,255,.1);border-bottom:1px solid rgba(255,255,255,.1);transition:background-color .35s}
.P-c::after{content:"";position:absolute;left:0;top:0;height:2px;width:0;background:#FF5A4E;transition:width .5s cubic-bezier(.2,.7,.2,1)}
.P-c:hover{background:rgba(255,255,255,.025)}.P-c:hover::after{width:100%}
.P-ci{display:grid;place-items:center;width:52px;height:58px;clip-path:""" + HEX + """;background:#1A1F26;margin-bottom:22px;transition:background .35s}
.P-c:hover .P-ci{background:#2A1A1A}
.P-ci svg{width:24px;height:24px;fill:none;stroke:#F2EEE6;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.P-c h3{font-size:19px}.P-c p{margin-top:9px!important;color:#ABA69C;font-size:14.5px;line-height:1.6}
@media (max-width:1100px){.P .P-cs{grid-template-columns:1fr 1fr}}
@media (max-width:860px){.P-top{grid-template-columns:1fr;gap:18px}
.P .P-cs{grid-template-columns:1fr 1fr;border:0;gap:10px}
.P .P-c{padding:18px 16px;border:1px solid rgba(255,255,255,.09);border-radius:18px;background:#14181D}
.P-ci{width:42px;height:46px;margin-bottom:14px}.P-ci svg{width:20px;height:20px}.P-c h3{font-size:16px}.P-c p{font-size:13.5px}}
@media (max-width:420px){.P .P-cs{grid-template-columns:1fr}.P .P-c{display:grid;grid-template-columns:42px 1fr;gap:4px 14px}.P-ci{grid-row:span 2;margin:0}.P-c p{margin-top:0!important}}
"""
JS_SX = REVEAL

# ---------- SY: report anatomy ----------
PARTS = [
 ('Case summary', 'Who, what and when: your loss, the wallets involved and the scope of our work, in plain language.'),
 ('Fund-flow map', 'A visual map of how your funds moved, hop by hop, so anyone can follow the trail.'),
 ('Transaction table', 'Every traced transaction with its ID, date, amount, sending and receiving address.'),
 ('Wallet clusters', 'Addresses we link to the same person or service, and the evidence for each link.'),
 ('Exchange findings', 'Where funds reached an exchange or service, with the deposit address and time.'),
 ('Method and appendix', 'How we traced, what tools and public data we used, and where the trail becomes uncertain.'),
]
FLOW = ('<svg viewBox="0 0 300 120" aria-hidden="true"><g fill="none" stroke="#C9C2B4" stroke-width="1.2"><path d="M22 60 C60 60 60 28 96 28 M22 60 C60 60 60 92 96 92 M108 28 C140 28 140 60 176 60 M108 92 C140 92 140 60 176 60 M188 60 C220 60 220 40 260 40" stroke-dasharray="3 3"/></g>'
        '<path d="M22 60 C60 60 60 28 96 28 M108 28 C140 28 140 60 176 60 M188 60 C220 60 220 40 260 40" fill="none" stroke="#D2332A" stroke-width="2.2" stroke-dasharray="320" stroke-dashoffset="320"><animate attributeName="stroke-dashoffset" values="320;0;0" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></path>'
        + ''.join(f'<polygon points="{hx(x, y, 8)}" fill="{f}" stroke="#0F1216" stroke-width="1"/>' for x, y, f in [(16, 60, '#0F1216'), (102, 28, '#D2332A'), (102, 92, '#8B8578'), (182, 60, '#D2332A')]) +
        f'<rect x="258" y="28" width="30" height="24" rx="5" fill="#F2A93B"/><path d="M265 36 L273 32 L281 36 Z M267 38v9 M273 38v9 M279 38v9" fill="none" stroke="#0F1216" stroke-width="1.4"/></svg>')
PAPER = ('<div class="P-paper" aria-hidden="true"><div class="P-ph"><span class="P-lg"><i></i>PCRMG</span><span>Blockchain Tracing Report</span><em>Sample layout</em></div>'
         '<div class="P-rg" data-n="1"><b class="P-mk">1</b><div class="P-sum"><div><small>Case</small><span>Sample case</span></div><div><small>Chains</small><span>Ethereum, Tron</span></div><div><small>Transfers</small><span>3 reported</span></div><div><small>Status</small><span class="P-ok">Traced</span></div></div></div>'
         f'<div class="P-rg" data-n="2"><b class="P-mk">2</b><small class="P-cap">Fund-flow map</small>{FLOW}</div>'
         '<div class="P-rg" data-n="3"><b class="P-mk">3</b><table><thead><tr><th>Tx ID</th><th>From</th><th>To</th><th>Amount</th></tr></thead><tbody>'
         + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in [('0x9f…21c', 'Victim', 'Hop 1', '4,000'), ('0x3a…e07', 'Hop 1', 'Hop 2', '3,980'), ('0x7d…b42', 'Hop 2', 'Exchange A', '3,950')]) +
         '</tbody></table></div><div class="P-two"><div class="P-rg" data-n="4"><b class="P-mk">4</b><small class="P-cap">Wallet clusters</small><div class="P-chips"><span>Cluster A · 4 addresses</span><span>Cluster B · 2 addresses</span></div></div>'
         '<div class="P-rg P-ex" data-n="5"><b class="P-mk">5</b><small class="P-cap">Exchange findings</small><p>Funds reached a deposit address attributed to Exchange A.</p></div></div>'
         '<div class="P-rg" data-n="6"><b class="P-mk">6</b><small class="P-cap">Method and appendix</small><div class="P-lines"><i></i><i></i><i></i></div></div></div>')
HTML_SY = ('<div class="P-in"><div class="P-g"><div class="P-l P-up"><div class="P-st">' + PAPER + '</div></div><div class="P-r"><div class="P-up"><span class="P-kick">Your report</span>'
           '<h2 id="P-title">What is inside a <span class="P-o">forensic report.</span></h2><p class="P-lead">Every case ends with a written report built to be read by police, exchanges and attorneys, and by you. Select a part to see it on the page.</p></div>'
           '<ol class="P-parts">' + ''.join(f'<li class="P-up" tabindex="0" data-n="{i + 1}" style="--d:{.06 * i:.2f}s"><b>{i + 1}</b><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(PARTS)) +
           '</ol><p class="P-fine P-up">Sample layout for illustration. Every real report is written for the specific case.</p></div></div></div>')
CSS_SY = """
.P{background:radial-gradient(800px 600px at 25% 50%,rgba(210,51,42,.12),transparent 70%),#0F1216}
.P-g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(40px,5vw,88px);align-items:center}
.P-st{perspective:1600px}
.P-paper{position:relative;padding:26px;border-radius:14px;background:#F2EEE6;color:#1B1F25;box-shadow:0 50px 100px -40px rgba(0,0,0,.9),0 0 0 1px rgba(255,255,255,.1);transform:rotateY(10deg) rotateX(4deg);transition:transform .8s cubic-bezier(.2,.7,.2,1);font-family:"Manrope",sans-serif}
.P-st:hover .P-paper{transform:rotateY(3deg) rotateX(1deg)}
.P-ph{display:flex;align-items:center;gap:12px;padding-bottom:14px;margin-bottom:16px;border-bottom:2px solid #1B1F25;font-weight:800;font-size:14px}
.P-lg{display:inline-flex;align-items:center;gap:6px;font:500 11px "Roboto Mono",monospace;color:#D2332A}.P-lg i{width:10px;height:11px;clip-path:""" + HEX + """;background:#D2332A}
.P-ph em{margin-left:auto;font:500 10px "Roboto Mono",monospace;font-style:normal;padding:4px 8px;border-radius:99px;background:#1B1F25;color:#F2EEE6}
.P-rg{position:relative;padding:12px;margin-bottom:10px;border-radius:10px;border:1.5px solid transparent;transition:border-color .3s,background-color .3s,opacity .3s}
.P-paper.hl .P-rg{opacity:.35}.P-paper.hl .P-rg.on{opacity:1;border-color:#D2332A;background:rgba(210,51,42,.06)}
.P-mk{position:absolute;right:-12px;top:-10px;display:grid;place-items:center;width:24px;height:27px;clip-path:""" + HEX + """;background:#D2332A;color:#fff;font-size:11.5px;font-weight:800}
.P-sum{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.P-sum small,.P-cap{display:block;font:500 9.5px "Roboto Mono",monospace;color:#7A7468;margin-bottom:3px}
.P-sum span{font-size:12.5px;font-weight:700}.P-ok{color:#1E8A52}
.P-rg svg{display:block;width:100%;height:auto}
.P table{width:100%;border-collapse:collapse;font-size:11px;margin:0;border:0}.P th,.P td{padding:6px 4px;text-align:left;border:0;border-bottom:1px solid #DDD6C9;background:none;color:#1B1F25}
.P th{font:500 9.5px "Roboto Mono",monospace;color:#7A7468}.P td:first-child{font-family:"Roboto Mono",monospace}
.P-two{display:grid;grid-template-columns:1fr 1fr;gap:10px}.P-two .P-rg{margin:0 0 10px}
.P-chips{display:flex;flex-wrap:wrap;gap:5px}.P-chips span{font-size:10.5px;font-weight:600;padding:4px 7px;border-radius:6px;background:#E4DED2}
.P-ex{background:rgba(242,169,59,.14)}.P-ex p{font-size:11.5px;font-weight:600;line-height:1.4}
.P-lines{display:grid;gap:6px}.P-lines i{height:5px;border-radius:3px;background:#DDD6C9}.P-lines i:nth-child(2){width:80%}.P-lines i:nth-child(3){width:60%}
.P-r .P-lead{margin-top:20px}
.P .P-parts{padding:0;display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:32px;list-style:none!important}
.P-parts li{display:flex;gap:14px;padding:16px;border-radius:16px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.02);cursor:default;transition:border-color .3s,background-color .3s;outline:none}
.P-parts li.on,.P-parts li:focus-visible{border-color:rgba(255,90,78,.5);background:rgba(210,51,42,.08)}
.P-parts b{display:grid;place-items:center;flex:none;width:28px;height:31px;clip-path:""" + HEX + """;background:#232932;font-size:12.5px;font-weight:800;transition:background .3s}
.P-parts li.on b{background:#D2332A}
.P-parts h3{font-size:16.5px}.P-parts p{margin-top:5px!important;color:#ABA69C;font-size:13.5px;line-height:1.55}
.P-fine{margin-top:18px!important;font:500 12px "Roboto Mono",monospace;color:#7F7A71}
@media (max-width:1100px){.P-g{grid-template-columns:1fr}.P-l{order:2}.P-paper{max-width:560px;margin:0 auto;transform:none}}
@media (max-width:860px){.P-paper{padding:16px;transform:none!important}.P-sum{grid-template-columns:1fr 1fr}.P th:nth-child(2),.P td:nth-child(2){display:none}
.P .P-parts{grid-template-columns:1fr;margin-top:24px}.P-parts li{padding:14px}.P-mk{right:-8px}}
"""
JS_SY = REVEAL + """
const paper = root.querySelector('.P-paper'), rg = [...root.querySelectorAll('.P-rg')], li = [...root.querySelectorAll('.P-parts li')];
const set = n => { paper.classList.toggle('hl', !!n); rg.forEach(r => r.classList.toggle('on', r.dataset.n === n)); li.forEach(l => l.classList.toggle('on', l.dataset.n === n)); };
li.forEach(l => { l.addEventListener('pointerenter', () => set(l.dataset.n)); l.addEventListener('focus', () => set(l.dataset.n)); l.addEventListener('pointerleave', () => set(null)); l.addEventListener('blur', () => set(null)); });
"""

# ---------- SZ: recovery-scam red flags ----------
FLAGS = [
 ('Guarantees you will get your money back.', 'Never guarantees recovery. We tell you what the evidence can support.'),
 ('Asks for a fee to "unlock" or "release" your funds.', 'Gives you a written quote for the investigation before any work begins.'),
 ('Claims they can hack the scammer or reverse transactions.', 'Works from public blockchain data and documented methods.'),
 ('Poses as the FBI, a government agency or an exchange.', 'Is a California LLC you can check on BBB and the Secretary of State.'),
 ('Messages you first on social media, email or text.', 'Lets you verify any contact using the phone and email on this website.'),
 ('Pressures you to pay now before "the window closes".', 'Gives you time to check us and ask questions before you decide.'),
]
X_I = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7 7 17"/></svg>'
V_I = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
HTML_SZ = ('<div class="P-in"><header class="P-head P-up"><span class="P-kick">Protect yourself</span><h2 id="P-title">How to spot a <span class="P-o">recovery scam.</span></h2>'
           '<p class="P-lead">People who have lost crypto are often targeted a second time by fake recovery services. Here is how to tell the difference.</p></header>'
           '<div class="P-tbl"><div class="P-th P-up"><span class="P-bad">Red flags</span><span class="P-good">How we work</span></div>' + ''.join(
               f'<div class="P-rw P-up" style="--d:{.07 * i:.2f}s"><div class="P-b"><i>{X_I}</i><p>{b}</p></div><div class="P-ar" aria-hidden="true"></div><div class="P-g2"><i>{V_I}</i><p>{g}</p></div></div>' for i, (b, g) in enumerate(FLAGS)) +
           '</div><div class="P-ver P-up"><p><b>Check us before you trust us.</b> Look up our business record and reviews yourself, then report any recovery scam to the FBI at ic3.gov.</p>'
           f'<div><a class="P-vb" href="{BBB}" target="_blank" rel="noopener">Verify on BBB {ARROW}</a><a class="P-vb" href="{SOS}" target="_blank" rel="noopener">CA Secretary of State {ARROW}</a></div></div></div>')
CSS_SZ = """
.P{background:linear-gradient(180deg,#12161B,#0F1216)}
.P-head{max-width:760px;margin-bottom:clamp(36px,4vw,56px)}.P-head .P-lead{margin-top:20px}
.P-tbl{display:grid;gap:10px}
.P-th,.P-rw{display:grid;grid-template-columns:minmax(0,1fr) 56px minmax(0,1fr);align-items:stretch}
.P-th span{font:500 13px "Roboto Mono",monospace;padding:0 4px 8px}.P-th .P-bad{color:#FF8A80}.P-th .P-good{grid-column:3;color:#6FE0A0}
.P-b,.P-g2{display:flex;gap:14px;align-items:center;padding:18px 20px;border-radius:18px}
.P-b{background:rgba(210,51,42,.08);border:1px solid rgba(255,90,78,.22)}
.P-g2{background:rgba(63,203,126,.06);border:1px solid rgba(63,203,126,.22)}
.P-b i,.P-g2 i{display:grid;place-items:center;flex:none;width:34px;height:34px;border-radius:50%}
.P-b i{background:rgba(255,90,78,.16)}.P-g2 i{background:rgba(63,203,126,.16)}
.P-b svg,.P-g2 svg{width:16px;height:16px;fill:none;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.P-b svg{stroke:#FF5A4E}.P-g2 svg{stroke:#3FCB7E}
.P-b p{color:#E2C9C5;font-size:15.5px;line-height:1.5}.P-g2 p{color:#E7E2D8;font-size:15.5px;line-height:1.5}
.P-ar{position:relative}.P-ar::before{content:"";position:absolute;left:12px;right:12px;top:50%;height:2px;background:linear-gradient(90deg,#FF5A4E,#3FCB7E);transform:scaleX(0);transform-origin:0 50%;transition:transform .7s cubic-bezier(.2,.7,.2,1) calc(var(--d,0s) + .4s)}
.P-ar::after{content:"";position:absolute;right:10px;top:calc(50% - 5px);width:10px;height:10px;border-top:2px solid #3FCB7E;border-right:2px solid #3FCB7E;transform:rotate(45deg);opacity:0;transition:opacity .3s calc(var(--d,0s) + 1s)}
.P.in .P-ar::before{transform:scaleX(1)}.P.in .P-ar::after{opacity:1}
.P-ver{display:flex;align-items:center;justify-content:space-between;gap:24px;margin-top:clamp(32px,4vw,48px);padding:24px 28px;border-radius:22px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.02)}
.P-ver p{color:#B4AFA5;font-size:15.5px;line-height:1.6;max-width:36em}.P-ver b{color:#F2EEE6}
.P-ver>div{display:flex;gap:10px;flex-wrap:wrap}
.P-vb{display:inline-flex;align-items:center;gap:10px;height:50px;padding:0 20px;border-radius:999px;background:#D2332A;color:#fff!important;font-weight:700;font-size:15px;white-space:nowrap;transition:background-color .25s}
.P-vb:hover{background:#B92A22}.P-vb svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
@media (max-width:860px){
.P-th{display:none}.P-rw{grid-template-columns:1fr;gap:0}
.P-ar{height:22px}.P-ar::before{left:31px;right:auto;top:0;bottom:0;height:auto;width:2px;background:linear-gradient(#FF5A4E,#3FCB7E);transform:scaleY(0);transform-origin:50% 0}.P.in .P-ar::before{transform:scaleY(1)}.P-ar::after{display:none}
.P-b,.P-g2{padding:14px 16px}.P-b p,.P-g2 p{font-size:14.5px}.P-rw+.P-rw{margin-top:14px}
.P-ver{flex-direction:column;align-items:stretch;padding:20px}.P-ver>div{flex-direction:column}.P-vb{justify-content:space-between}}
"""
JS_SZ = REVEAL

def page(P, html, css, js, sid, module=''):
    imp = ''
    if module:
        imp = ('<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script>\n'
               f'<script type="module">{module}</script>\n')
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE}{css}</style>
<section class="P" id="{sid}" aria-labelledby="P-title">
{html}
</section>
<script>(()=>{{{js}}})();</script>
{imp}<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'P-", f"'{P}-"), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), (' P-', f' {P}-')]:
        block = block.replace(a, b)
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body style="margin:0;background:#0F1216">\n{block}\n</body></html>\n')
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')
    return block

page('ra', HTML_RA, CSS_RA, JS_RA, 'recovery-process', MOD_RA)
page('rb', HTML_RB, CSS_RB, JS_RB, 'recovery-process')
page('rc', HTML_RC, CSS_RC, JS_RC, 'recovery-process')
page('sx', HTML_SX, CSS_SX, JS_SX, 'scams-we-trace')
page('sy', HTML_SY, CSS_SY, JS_SY, 'forensic-report')
page('sz', HTML_SZ, CSS_SZ, JS_SZ, 'recovery-scams')

# ---------- FAQ (approved design 2 from s8) ----------
FAQ2 = [
 ('trace', 'Can you guarantee I will get my crypto back?',
  'No, and no honest investigator can. We trace where your crypto went and document it in a forensic report. Police, exchanges and attorneys can use that report to act, and exchanges can sometimes freeze funds when they receive a valid request.'),
 ('trace', 'What does the recovery process involve?',
  'You secure your accounts, keep the evidence and report the crime. We review your case, trace the funds, identify the exchanges that received them and deliver a report you can share with police, IC3, the exchanges or your attorney.'),
 ('trace', 'Which coins and blockchains can you trace?',
  'Most cases involve Bitcoin, Ethereum and stablecoins such as USDT on Ethereum or Tron. Tell us which coins and networks were used and we confirm what we can trace before any work begins.'),
 ('trace', 'Can you trace funds that went through a mixer or a bridge?',
  'Mixers and bridges make tracing harder, but not always impossible. We follow what the blockchain shows, and the report says clearly where the trail becomes uncertain.'),
 ('report', 'Can an exchange freeze the stolen funds?',
  'Sometimes. Exchanges usually act on requests from law enforcement or on court orders. Our report shows where the funds went; the decision belongs to the exchange and the authorities.'),
 ('report', 'Do I still need to report to the police and IC3?',
  'Yes. File with the FBI Internet Crime Complaint Center at ic3.gov and with your local police as soon as you can. Our report supports those complaints but does not replace them.'),
 ('safety', 'How much does a case cost?',
  'Every case is different. After reviewing your information, we give you a clear written quote before any work begins, so you know the cost up front.'),
 ('safety', 'How do I know you are not a recovery scam?',
  'Check us independently. Our BBB profile shows accreditation since 2019 with an A+ rating, and our LLC record is on the California Secretary of State website. We never guarantee recovery and never ask for a fee to release funds.'),
 ('safety', 'Do you take cases that are not about crypto?',
  'Yes. We also handle private investigations, background checks, risk management and threat and fraud assessments for individuals and businesses.'),
]
s8 = (HERE.parent / 's8' / 'build.py').read_text()
ns = {'__file__': str(HERE.parent / 's8' / 'build.py')}
exec(s8[:s8.index("page('fa'")], ns)
ns['OUT'] = OUT; ns['FAQ'] = FAQ2
ns['HEAD'] = '<h2 id="P-title">Questions about the process.</h2><p class="P-lead">Straight answers about tracing, recovery and what to expect when you work with us.</p>'
ns['LD'] = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, q, a in FAQ2]}, ensure_ascii=False)
ns['BASE'] = ns['BASE'].replace('position:relative;overflow:hidden;isolation', 'box-sizing:border-box!important;position:relative;overflow:hidden;isolation', 1)
ns['page']('sf', 'b', ns['B'])
for f in (OUT / 'sf.html', OUT / 'sf-elementor.txt'):
    f.write_text(f.read_text().replace('id="faq"', 'id="services-faq"'))

# ---------- CTA (approved design 3 from s9) ----------
s9 = (HERE.parent / 's9' / 'build.py').read_text()
ns9 = {'__file__': str(HERE.parent / 's9' / 'build.py')}
exec(s9[:s9.index("page('ga'")], ns9)
ns9['OUT'] = OUT
ns9['H2'] = 'Ready to start? Get your case reviewed.'
ns9['LEAD'] = 'Tell us what happened. An investigator reviews your case and explains what can be traced, what it costs and what to expect, with no false promises.'
ns9['BASE'] = ns9['BASE'].replace('position:relative;overflow:hidden;isolation', 'box-sizing:border-box!important;position:relative;overflow:hidden;isolation', 1)
ns9['page']('sg', 'c', ns9['C'])
for f in (OUT / 'sg.html', OUT / 'sg-elementor.txt'):
    f.write_text(f.read_text().replace('id="get-help"', 'id="services-cta"'))
print('ok')
