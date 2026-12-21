# Thank-you page: ka hero (three.js "case received" seal), kb what happens next, kc while you wait (checklist + verify it is us), kd keep learning
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
exec((HERE / 'lib.py').read_text())
ns12, ns14 = load(HERE)
REVEAL, page = ns14['REVEAL'], ns14['page']
HEX = ns12['HEX']

# =====================================================================================
# KA: hero
# =====================================================================================
SCENE_K = r"""
scene.fog = new THREE.Fog(0x0F1216, 18, 52);
scene.add(new THREE.AmbientLight(0xffffff, .45));
const key = new THREE.DirectionalLight(0xffffff, 1.1); key.position.set(-6, 8, 12); scene.add(key);
const rim = new THREE.DirectionalLight(0x7FB2FF, .5); rim.position.set(8, -4, -8); scene.add(rim);
const G = new THREE.Group(); scene.add(G);
const S = new THREE.Group(); G.add(S);
const glow = new THREE.PointLight(0x3FCB7E, 0, 14, 1.6); glow.position.set(0, 0, 3); S.add(glow);
const hexPts = (r, z) => { const a = []; for (let i = 0; i < 6; i++) { const t = i * Math.PI / 3; a.push(new THREE.Vector3(Math.sin(t) * r, -Math.cos(t) * r, z)); } return a; };
const hGeo = n => { const g = new THREE.CylinderGeometry(n, n, n * .42, 6, 1); g.rotateX(Math.PI / 2); return g; };
const R = 3, D = 1.1;
const sGeo = new THREE.CylinderGeometry(R, R, D, 6, 1); sGeo.rotateX(Math.PI / 2);
const sMat = new THREE.MeshPhysicalMaterial({ color:0x1a1f27, metalness:.4, roughness:.42, clearcoat:.5, clearcoatRoughness:.4, transparent:true, opacity:0 });
const eMat = new THREE.LineBasicMaterial({ color:0xff4b3e, transparent:true, opacity:0 });
const iMat = new THREE.LineBasicMaterial({ color:0x55606e, transparent:true, opacity:0 });
S.add(new THREE.Mesh(sGeo, sMat), new THREE.LineSegments(new THREE.EdgesGeometry(sGeo), eMat), new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(hexPts(R * .8, D / 2 + .01)), iMat));
// check mark
const Z = D / 2 + .14;
const cp = new THREE.CurvePath(); const c0 = new THREE.Vector3(-1.3, .1, Z), c1 = new THREE.Vector3(-.38, -.82, Z), c2 = new THREE.Vector3(1.4, .98, Z);
cp.add(new THREE.LineCurve3(c0, c1)); cp.add(new THREE.LineCurve3(c1, c2));
const tGeo = new THREE.TubeGeometry(cp, 90, .19, 12, false); const tCount = tGeo.index.count; tGeo.setDrawRange(0, 0);
S.add(new THREE.Mesh(tGeo, new THREE.MeshBasicMaterial({ color:0x3FCB7E, toneMapped:false })));
// particles that assemble the seal
const NP = 900, pos = new Float32Array(NP * 3), col = new Float32Array(NP * 3), from = [], to = [], dl = [];
const corners = hexPts(R, D / 2 + .02);
for (let i = 0; i < NP; i++) { let p; const onHex = i < NP * .62;
  if (onHex) { const u = rnd() * 6, k = Math.floor(u); p = corners[k].clone().lerp(corners[(k + 1) % 6], u - k); } else p = cp.getPointAt(rnd()).clone();
  p.x += (rnd() - .5) * .1; p.y += (rnd() - .5) * .1; to.push(p);
  const a = rnd() * Math.PI * 2, b = (rnd() - .5) * Math.PI, r = 9 + rnd() * 9;
  from.push(new THREE.Vector3(Math.cos(a) * Math.cos(b) * r, Math.sin(b) * r * .7, Math.sin(a) * Math.cos(b) * r - 2)); dl.push(rnd() * .7);
  const c = new THREE.Color(onHex ? (rnd() < .55 ? 0xff5a4e : 0xF2EEE6) : 0x3FCB7E); col.set([c.r, c.g, c.b], i * 3); }
const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3)); pg.setAttribute('color', new THREE.BufferAttribute(col, 3));
const pm = new THREE.PointsMaterial({ size:.16, map:dot, vertexColors:true, transparent:true, blending:THREE.AdditiveBlending, depthWrite:false });
S.add(new THREE.Points(pg, pm));
// ripples
const rip = [0, 1, 2].map(i => { const l = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(hexPts(R, 0)), new THREE.LineBasicMaterial({ color:i === 0 ? 0x3FCB7E : 0xff5a4e, transparent:true, opacity:0 })); S.add(l); return l; });
// orbiting status nodes
const TAGS = [['Case received', 'g', 0x3FCB7E], ['Review queue', 'r', 0xff4b3e], ['We will reply', 'a', 0xF2A93B]];
const orb = TAGS.map(([t, c, hx], i) => { const g = new THREE.Group();
  const m = new THREE.Mesh(hGeo(.34), new THREE.MeshPhysicalMaterial({ color:0x1a1f27, metalness:.4, roughness:.45, emissive:hx, emissiveIntensity:.55 }));
  const tg = tag(t, c); tg.position.set(0, .8, 0); g.add(m, tg); g.scale.setScalar(.0001); G.add(g); return { g, el:tg.element, a:i / 3 * Math.PI * 2 }; });
const orbit = new THREE.Mesh(new THREE.TorusGeometry(5.3, .018, 6, 200), new THREE.MeshBasicMaterial({ color:0x2c333c, transparent:true, opacity:0 })); orbit.rotation.x = Math.PI / 2 - .32; G.add(orbit);
const dust = new THREE.Points((() => { const g = new THREE.BufferGeometry(), p = []; for (let i = 0; i < 420; i++) p.push((rnd() - .5) * 40, (rnd() - .5) * 26, -4 - rnd() * 14); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return g; })(),
  new THREE.PointsMaterial({ color:0x6b7684, size:.05, transparent:true, opacity:.7 })); scene.add(dust);
let base = { cz:17 };
const layout = (w, h) => {
  __MOB__
  else base = { cz:17, x:w < 1200 ? 5.2 : 5.8, y:.3, s:w < 1200 ? .72 : .82 };
  G.scale.setScalar(base.s); };
const V = new THREE.Vector3();
const tick = t => {
  for (let i = 0; i < NP; i++) { const k = ease((t - .2 - dl[i]) / 1.3); V.copy(from[i]).lerp(to[i], k);
    if (k >= 1) { V.x += Math.sin(t * 2 + i) * .02; V.y += Math.cos(t * 1.7 + i) * .02; } pos.set([V.x, V.y, V.z], i * 3); }
  pg.attributes.position.needsUpdate = true;
  const f = ease((t - 1.9) / .9); sMat.opacity = f; eMat.opacity = f; iMat.opacity = f * .8; pm.opacity = 1 - f * .96;
  tGeo.setDrawRange(0, Math.floor(tCount * ease((t - 2.3) / .8) / 3) * 3);
  glow.intensity = ease((t - 2.6) / .8) * (16 + Math.sin(t * 2.2) * 4);
  rip.forEach((l, i) => { if (t < 3) { l.material.opacity = 0; return; } const u = ((t - 3 + i * .9) / 2.7) % 1; l.scale.setScalar(1 + u * .95); l.material.opacity = (1 - u) * .4; });
  orbit.material.opacity = ease((t - 2.8) / .8) * .9;
  orb.forEach((o, i) => { const a = o.a + t * .22; o.g.position.set(Math.cos(a) * 5.3, Math.sin(a) * 5.3 * Math.sin(.32) * -1, Math.sin(a) * 5.3 * Math.cos(.32));
    o.g.scale.setScalar(Math.max(ease((t - 3 - i * .25) / .6), .0001)); o.g.lookAt(camera.position);
    o.el.classList.toggle('on', t > 3.2 + i * .3 && o.g.position.z > -2.2); });
  S.rotation.set(Math.sin(t * .5) * .06, Math.sin(t * .4) * .24, 0); S.position.y = Math.sin(t * .8) * .1;
  dust.rotation.y = Math.sin(t * .05) * .08;
  G.position.set(base.x, base.y, 0); G.rotation.set(-sy * .15, sx * .35, 0);
  camera.position.set(sx * 1.6, -sy * .9, base.cz); camera.lookAt(base.x * .35, 0, 0);
};
""".replace('__MOB__', mob(above=240, px=150, rad=5.3, smax=.62))

TXT_KA = ('<div class="P-txt"><span class="P-kick">Case received</span>'
  + ns12['h1'](['Thank you.', '<span class="P-r">We have</span>', '<span class="P-o">your case.</span>'])
  + '<p class="P-lead P-fade">Your case is now in our review queue. An investigator will read everything you sent and contact you by phone or email with clear next steps.</p>'
  f'<div class="P-btns P-fade"><a class="P-cta" href="{URL["home"]}">Back to home <i>{ARROW}</i></a>'
  f'<a class="P-ghost" href="{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true">{I["phone"]}</svg>Call {PHONE}</a></div>'
  f'<div class="P-safe P-fade">{ic("shield")}<p><b>Stay safe while you wait.</b> Do not send money to anyone who contacts you about this case. We will never ask for your seed phrase or private keys.</p></div>'
  f'<p class="P-from P-fade">{ic("mail")}Our replies come from <a href="mailto:{EMAIL}">{EMAIL}</a>. Check your spam folder too.</p></div>')
CSS_KA = TAG_G + """
.P-shade{background:linear-gradient(90deg,#0F1216 0%,rgba(15,18,22,.92) 34%,rgba(15,18,22,.25) 56%,transparent 68%),linear-gradient(0deg,#0F1216 0,transparent 18%)}
.P-txt{max-width:640px}
.P-ic{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P-safe{display:flex;gap:14px;align-items:flex-start;margin-top:30px;padding:16px 20px;border-radius:18px;background:rgba(21,25,31,.8);border:1px solid rgba(63,203,126,.28);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);max-width:560px}
.P-safe .P-ic{flex:none;width:24px;height:24px;color:#3FCB7E;margin-top:1px}
.P-safe p{margin:0;font-size:14.5px;line-height:1.55;color:#B4AFA5}.P-safe b{color:#F2EEE6}
.P-from{margin-top:18px!important;font-size:14px;line-height:1.6;color:#8F8A81}
.P-from .P-ic{width:16px;height:16px;color:#FF5A4E;vertical-align:-3px;margin-right:8px}.P-from a{color:#F2EEE6!important;font-weight:700;text-decoration:underline!important;text-underline-offset:3px}
@media (max-width:860px){.P-shade{background:linear-gradient(180deg,#0F1216 0%,rgba(15,18,22,.95) 64%,rgba(15,18,22,.2) 72%,transparent 78%)}.P{padding-bottom:450px!important}
.P-safe{padding:14px 16px}.P-safe p{font-size:14px}}
"""

# =====================================================================================
# KB: what happens next
# =====================================================================================
STEPS = [
 ('done', 'Done', 'Case received', 'Your details and files reached our team. Everything you shared is kept confidential.', 'Nothing more to send right now.'),
 ('now', 'Next', 'Case review', 'An investigator reads your case, checks the transactions you listed and notes anything that is missing.', f'Remembered something new? Email it to {EMAIL}.'),
 ('', 'Then', 'We contact you', 'We call or email you to go through what can be traced, what it would cost and what to expect.', 'Have your wallet or exchange history open when we talk.'),
 ('', 'After', 'Your written quote', 'If tracing makes sense for your case, you get a clear written quote before any work begins.', 'Take your time. Ask us anything before you decide.'),
]
HTML_KB = ('<div class="P-in"><header class="P-head P-up"><span class="P-kick">What happens next</span>'
  '<h2 id="P-title">Four steps <span class="P-o">from here.</span></h2>'
  '<p class="P-lead">You do not need to chase us. This is how your case moves, and what helps at each step.</p></header>'
  '<ol class="P-tl"><span class="P-bar" aria-hidden="true"></span>' + ''.join(
    f'<li class="P-st {c} P-up" style="--d:{.15 + i * .12:.2f}s"><span class="P-hx" aria-hidden="true">{ic("check") if c == "done" else i + 1}</span>'
    f'<div class="P-card"><span class="P-pill">{st}</span><h3>{h}</h3><p>{p}</p><div class="P-you"><small>What you can do</small>{y}</div></div></li>'
    for i, (c, st, h, p, y) in enumerate(STEPS)) + '</ol>'
  f'<div class="P-end P-up"><div><b>Need to talk sooner?</b><p>Call {PHONE} or email {EMAIL}. Have your name ready so we can find your case.</p></div>'
  f'<a class="P-cta" href="{TEL}">Call an investigator <i>{ARROW}</i></a></div></div>')
CSS_KB = """
.P-head{max-width:760px}.P-head .P-lead{margin-top:20px!important}
.P .P-tl{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin:clamp(44px,5vw,72px) 0 0;padding:0;list-style:none}
.P-tl::before{content:"";position:absolute;left:28px;right:28px;top:30px;height:2px;background:rgba(255,255,255,.1)}
.P-bar{position:absolute;left:28px;top:30px;height:2px;width:0;background:linear-gradient(90deg,#3FCB7E,#FF5A4E);transition:width 1.8s cubic-bezier(.2,.7,.2,1) .4s}
.P.in .P-bar{width:calc((100% - 56px) * .34)}
.P .P-st{position:relative;display:flex;flex-direction:column;gap:22px}
.P-hx{position:relative;z-index:1;display:grid;place-items:center;width:56px;height:62px;clip-path:""" + HEX + """;background:#1C2229;font:500 17px "Roboto Mono",monospace;color:#8F8A81;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)}
.P-hx .P-ic{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.P-st.done .P-hx{background:#3FCB7E;color:#0F1216}
.P-st.now .P-hx{background:#D2332A;color:#fff;animation:P-beat 2.2s ease-in-out infinite}
@keyframes P-beat{50%{filter:drop-shadow(0 0 14px rgba(255,90,78,.7))}}
.P-card{flex:1;padding:24px 22px;border-radius:22px;background:#14191F;border:1px solid rgba(255,255,255,.08);transition:border-color .3s,transform .4s cubic-bezier(.2,.7,.2,1)}
.P-st:hover .P-card{border-color:rgba(255,255,255,.18);transform:translateY(-4px)}
.P-st.now .P-card{border-color:rgba(255,90,78,.4);background:linear-gradient(160deg,rgba(210,51,42,.13),#14191F 60%)}
.P-pill{display:inline-block;margin-bottom:14px;padding:5px 11px;border-radius:999px;background:rgba(255,255,255,.06);font:500 11.5px "Roboto Mono",monospace;color:#8F8A81}
.P-st.done .P-pill{background:rgba(63,203,126,.14);color:#7FE0AA}.P-st.now .P-pill{background:rgba(255,90,78,.16);color:#FF8A80}
.P-card h3{font-size:21px}.P-card p{margin-top:10px!important;font-size:15px;line-height:1.6;color:#B4AFA5}
.P-you{margin-top:18px;padding-top:16px;border-top:1px dashed rgba(255,255,255,.14);font-size:14px;line-height:1.5;color:#D9D4CB;overflow-wrap:anywhere}
.P-you small{display:block;margin-bottom:5px;font:500 11.5px "Roboto Mono",monospace;color:#8F8A81}
@media (max-width:1100px){.P .P-tl{grid-template-columns:repeat(2,minmax(0,1fr))}.P-tl::before,.P-bar{display:none}}
@media (max-width:860px){.P .P-tl{grid-template-columns:1fr;gap:14px}
.P .P-st{display:grid;grid-template-columns:48px minmax(0,1fr);gap:14px;align-items:start}
.P-hx{width:48px;height:54px;font-size:15px}
.P-tl::before{display:block;left:23px;right:auto;top:30px;bottom:30px;width:2px;height:auto}
.P-bar{display:block;left:23px;top:30px;width:2px!important;height:0;background:linear-gradient(180deg,#3FCB7E,#FF5A4E);transition:height 1.8s cubic-bezier(.2,.7,.2,1) .4s}
.P.in .P-bar{height:calc((100% - 60px) * .3)}
.P-card{padding:20px 18px}.P-card h3{font-size:19px}}
"""

# =====================================================================================
# KC: while you wait
# =====================================================================================
READY = [
 ('Your wallet or exchange account', 'The wallet app or exchange you sent the crypto from.'),
 ('Transaction IDs (TXIDs)', 'The long codes in your wallet or exchange history, one for each transfer.'),
 ('Receiving addresses', 'The addresses the scammer told you to send to. Copy them exactly.'),
 ('Dates, amounts and coins', 'When you sent each payment, how much, and which coin or token.'),
 ('Chats and emails', 'Screenshots or exports of every conversation with the scammer.'),
 ('Website or app details', 'The fake platform\u2019s web address or app name, plus screenshots of your \u201cbalance\u201d.'),
 ('Payment records', 'Bank transfers or card payments you made to buy the crypto.'),
 ('Report numbers', 'Your IC3 complaint number and police report number, if you have them.'),
]
NEVER = ['Ask for your seed phrase, private keys or wallet passwords.', 'Ask for a fee or tax to release frozen funds.', 'Promise that you will get your money back.', 'Contact you from any other phone number or email domain.']
HTML_KC = ('<div class="P-in"><header class="P-head P-up"><span class="P-kick">While you wait</span><h2 id="P-title">Use the time <span class="P-o">well.</span></h2>'
  '<p class="P-lead">Two things help most right now: getting your evidence together, and knowing how to spot anyone pretending to be us.</p></header><div class="P-g">'
  '<div class="P-ck P-up" style="--d:.1s"><div class="P-ckh"><div class="P-ring"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="50" pathLength="100"/><circle class="P-rf" cx="60" cy="60" r="50" pathLength="100"/></svg>'
  f'<span><b class="P-rn">0</b>/{len(READY)}</span></div><div><h3>Get your evidence ready</h3><p class="P-msg" aria-live="polite"></p></div></div>'
  '<ul class="P-list">' + ''.join(
    f'<li><button class="P-it" type="button" aria-pressed="false"><span class="P-box" aria-hidden="true">{ic("check")}</span><span class="P-tx"><b>{t}</b><em>{d}</em></span></button></li>' for t, d in READY)
  + '</ul><p class="P-note">Saved on this device only. Nothing here is sent to us.</p></div>'
  '<div class="P-us P-up" style="--d:.22s"><div class="P-id"><span class="P-kk">How to know it is really us</span>'
  f'<a class="P-row" href="{TEL}">{ic("phone")}<span><small>Our only phone number</small>{PHONE}</span></a>'
  f'<a class="P-row" href="mailto:{EMAIL}">{ic("mail")}<span><small>Email always ends in</small>@pcrmg.llc</span></a>'
  f'<div class="P-row">{ic("pin")}<span><small>Office</small>{ADDR}</span></div>'
  f'<a class="P-row P-bbb" href="{BBB}" target="_blank" rel="noopener"><span class="P-ap">A+</span><span><small>Check us independently</small>BBB accredited since 2019</span></a></div>'
  '<div class="P-nv"><b>We will never</b><ul>' + ''.join(f'<li>{ic("x")}{n}</li>' for n in NEVER) + '</ul>'
  '<p>If someone breaks one of these rules while using our name, stop replying and report it to us.</p></div></div></div></div>')
CSS_KC = BTN_RESET + """
.P-head{max-width:760px}.P-head .P-lead{margin-top:20px!important}
.P-g{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:24px;margin-top:clamp(40px,4vw,60px);align-items:start}
.P-ic{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P-ck{padding:28px;border-radius:26px;background:#14191F;border:1px solid rgba(255,255,255,.08)}
.P-ckh{display:flex;align-items:center;gap:20px;margin-bottom:20px}
.P-ring{position:relative;flex:none;width:92px;height:92px}
.P-ring svg{width:100%;height:100%;transform:rotate(-90deg)}
.P-ring circle{fill:none;stroke:rgba(255,255,255,.08);stroke-width:9}
.P-ring .P-rf{stroke:#3FCB7E;stroke-linecap:round;stroke-dasharray:100;stroke-dashoffset:100;transition:stroke-dashoffset .7s cubic-bezier(.2,.7,.2,1)}
.P-ring>span{position:absolute;inset:0;display:grid;place-items:center;font:500 14px "Roboto Mono",monospace;color:#8F8A81}
.P-ring b{font:800 26px "Manrope",sans-serif;color:#F2EEE6;letter-spacing:-.03em}
.P-ring>span{grid-auto-flow:column;align-content:center;justify-content:center;gap:2px;align-items:baseline}
.P-msg{margin-top:6px!important;font-size:14.5px;color:#B4AFA5;line-height:1.5}
.P .P-list{display:grid;gap:8px}
.P .P-it{display:flex;align-items:flex-start;gap:14px;width:100%;padding:14px 16px;border-radius:16px;border:1px solid rgba(255,255,255,.08);background:#0F1216;transition:border-color .25s,background-color .25s}
.P .P-it:hover{border-color:rgba(255,255,255,.2)}
.P-box{flex:none;display:grid;place-items:center;width:26px;height:26px;margin-top:1px;border-radius:8px;border:1.5px solid rgba(255,255,255,.25);color:transparent;transition:background-color .25s,border-color .25s,color .25s}
.P-box .P-ic{width:16px;height:16px;stroke-width:2.6}
.P-it[aria-pressed="true"]{border-color:rgba(63,203,126,.4);background:rgba(63,203,126,.07)}
.P-it[aria-pressed="true"] .P-box{background:#3FCB7E;border-color:#3FCB7E;color:#0F1216}
.P-tx b{display:block;font-size:15.5px;font-weight:700;color:#F2EEE6}.P-tx em{display:block;margin-top:3px;font-style:normal;font-size:14px;line-height:1.5;color:#9A958B}
.P-it[aria-pressed="true"] .P-tx b{text-decoration:line-through;text-decoration-color:rgba(63,203,126,.6)}
.P-note{margin-top:14px!important;font:500 11.5px "Roboto Mono",monospace;color:#6E747C}
.P-us{display:grid;gap:16px}
.P-id{padding:26px;border-radius:26px;background:linear-gradient(150deg,#D2332A,#A3211B);color:#fff;position:relative;overflow:hidden}
.P-id::after{content:"";position:absolute;right:-60px;top:-60px;width:220px;height:240px;clip-path:""" + HEX + """;background:rgba(255,255,255,.07)}
.P-kk{display:block;margin-bottom:10px;font:500 12.5px "Roboto Mono",monospace;color:rgba(255,255,255,.8)}
.P .P-row{position:relative;z-index:1;display:flex;align-items:center;gap:14px;padding:13px 0;border-top:1px solid rgba(255,255,255,.18);color:#fff!important;font-weight:800;font-size:17px}
.P-row:first-of-type{border-top:0}
.P-row>.P-ic{flex:none;width:40px;height:44px;padding:11px;clip-path:""" + HEX + """;background:rgba(255,255,255,.16)}
.P-row small{display:block;font:500 11.5px "Roboto Mono",monospace;color:rgba(255,255,255,.75);font-weight:500;margin-bottom:2px}
.P-ap{flex:none;display:grid;place-items:center;width:40px;height:44px;clip-path:""" + HEX + """;background:#fff;color:#D2332A;font-weight:800;font-size:14px}
a.P-row:hover span{text-decoration:underline;text-underline-offset:3px}
.P-nv{padding:24px 26px;border-radius:26px;background:#14191F;border:1px solid rgba(255,255,255,.08)}
.P-nv>b{display:block;font-size:19px;font-weight:800;margin-bottom:12px}
.P-nv li{display:flex;gap:12px;align-items:flex-start;padding:8px 0;font-size:15px;line-height:1.5;color:#D9D4CB}
.P-nv li .P-ic{flex:none;width:22px;height:22px;padding:4px;border-radius:50%;background:rgba(255,90,78,.16);color:#FF5A4E;stroke-width:2.6}
.P-nv p{margin-top:12px!important;padding-top:14px;border-top:1px dashed rgba(255,255,255,.14);font-size:14px;line-height:1.55;color:#9A958B}
@media (max-width:980px){.P-g{grid-template-columns:1fr}}
@media (max-width:860px){.P-ck,.P-id,.P-nv{padding:20px 18px;border-radius:22px}.P-ring{width:76px;height:76px}.P-ring b{font-size:22px}.P-ckh{gap:16px}.P-ckh h3{font-size:19px}
.P .P-it{padding:12px 14px;gap:12px}.P-tx b{font-size:15px}.P-tx em{font-size:13.5px}.P .P-row{font-size:16px}}
"""
JS_KC = REVEAL + """
const KEY = 'pcrmg-ready', items = [...root.querySelectorAll('.P-it')], n = items.length;
const rf = root.querySelector('.P-rf'), rn = root.querySelector('.P-rn'), msg = root.querySelector('.P-msg');
const MSG = ['Tick off what you already have. Even one transaction ID helps.', 'Good start. Send anything new to support@pcrmg.llc.', 'Most of the key evidence is ready for your review call.', 'Everything is ready for your review call.'];
let st = []; try { st = JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) {}
const upd = () => { const c = items.filter(b => b.getAttribute('aria-pressed') === 'true').length;
  rf.style.strokeDashoffset = 100 - c / n * 100; rn.textContent = c; msg.textContent = MSG[c === 0 ? 0 : c < 4 ? 1 : c < n ? 2 : 3];
  try { localStorage.setItem(KEY, JSON.stringify(items.map(b => b.getAttribute('aria-pressed') === 'true'))); } catch (e) {} };
items.forEach((b, i) => { if (st[i]) b.setAttribute('aria-pressed', 'true'); b.addEventListener('click', () => { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); upd(); }); });
upd();
"""

# =====================================================================================
# KD: keep learning
# =====================================================================================
LINKS = [
 ('help', 'FAQ', 'Answers to 33 common questions about tracing, cost and safety.', URL['faq'], 'Read the FAQ'),
 ('route', 'Recovery process', 'The six steps from first report to forensic findings.', URL['process'], 'See the process'),
 ('book', 'Blog', 'Guides on scams, tracing and protecting yourself.', URL['blog'], 'Read the blog'),
 ('grid', 'Our services', 'Crypto tracing, forensic reports, investigations and more.', URL['services'], 'View services'),
]
HTML_KD = ('<div class="P-in"><div class="P-top P-up"><div><span class="P-kick">Keep learning</span><h2 id="P-title">Know what to <span class="P-o">expect.</span></h2></div>'
  '<p class="P-lead">Plain-English guides written by our team, so you can follow every step of your case.</p></div>'
  '<div class="P-cards">' + ''.join(
    f'<a class="P-c P-up" style="--d:{.1 + i * .08:.2f}s" href="{h}"><span class="P-ci">{ic(k)}</span><b>{t}</b><p>{d}</p><span class="P-go">{l} {ARROW}</span></a>'
    for i, (k, t, d, h, l) in enumerate(LINKS)) + '</div>'
  f'<div class="P-trust P-up"><span class="P-ap">A+</span><p><b>BBB accredited since 2019.</b> Rated A+ by the Better Business Bureau. <a href="{BBB}" target="_blank" rel="noopener">View our BBB profile</a></p></div></div>')
CSS_KD = """
.P-top{display:flex;align-items:flex-end;justify-content:space-between;gap:24px 48px;flex-wrap:wrap}.P-top .P-lead{max-width:26em}
.P-cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:clamp(36px,4vw,56px)}
.P .P-c{position:relative;display:flex;flex-direction:column;padding:26px 24px 24px;border-radius:24px;background:#14191F;border:1px solid rgba(255,255,255,.08);color:#F2EEE6!important;overflow:hidden;transition:border-color .3s,transform .45s cubic-bezier(.2,.7,.2,1)}
.P .P-c::before{content:"";position:absolute;inset:auto -40px -60px auto;width:160px;height:176px;clip-path:""" + HEX + """;background:radial-gradient(circle,rgba(210,51,42,.35),transparent 70%);opacity:0;transition:opacity .4s}
.P .P-c:hover{border-color:rgba(255,90,78,.45);transform:translateY(-6px)}.P .P-c:hover::before{opacity:1}
.P-ci{display:grid;place-items:center;width:52px;height:58px;margin-bottom:22px;clip-path:""" + HEX + """;background:#1F262E}
.P-ci .P-ic{width:24px;height:24px;fill:none;stroke:#FF5A4E;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P-c b{font-size:21px;font-weight:800;letter-spacing:-.03em}.P-c p{flex:1;margin-top:8px!important;font-size:15px;line-height:1.55;color:#B4AFA5}
.P-go{display:inline-flex;align-items:center;gap:8px;margin-top:22px;font-weight:700;font-size:15px;color:#FF8A80}
.P-go svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:transform .3s}.P-c:hover .P-go svg{transform:translateX(4px)}
.P-trust{display:flex;align-items:center;gap:16px;margin-top:20px;padding:18px 22px;border-radius:20px;border:1px solid rgba(255,255,255,.08)}
.P-ap{flex:none;display:grid;place-items:center;width:44px;height:48px;clip-path:""" + HEX + """;background:#D2332A;color:#fff;font-weight:800;font-size:15px}
.P-trust p{font-size:15px;color:#B4AFA5;line-height:1.5}.P-trust b{color:#F2EEE6}.P-trust a{color:#F2EEE6!important;font-weight:700;text-decoration:underline!important;text-underline-offset:3px}
@media (max-width:1100px){.P-cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:860px){.P-cards{grid-template-columns:1fr;gap:12px}.P .P-c{display:grid;grid-template-columns:52px minmax(0,1fr);column-gap:16px;padding:20px 18px}
.P-ci{grid-row:span 3;margin:0}.P-go{margin-top:12px}.P-c b{font-size:19px}.P-trust{align-items:flex-start;padding:16px}.P-trust p{font-size:14px}}
"""

hero(ns12, HERE, 'ka', 'thank-you', TXT_KA, CSS_KA, SCENE_K, bs='.38', bt='.4')
page('kb', HTML_KB, CSS_KB, REVEAL, 'next-steps')
page('kc', HTML_KC, CSS_KC, JS_KC, 'while-you-wait')
page('kd', HTML_KD, CSS_KD, REVEAL, 'keep-learning')
ship(HERE, [('ka', 'hero'), ('kb', 'next-steps'), ('kc', 'while-you-wait'), ('kd', 'keep-learning')], 'pcrmg-thankyou')
print('ok')
