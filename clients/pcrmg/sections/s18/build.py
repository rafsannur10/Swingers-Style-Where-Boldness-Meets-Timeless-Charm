# Recovery process page: pa hero (three.js six-step dial), pb scroll 3D path (from s14 ra), pc first 72 hours,
# pd where the trail ends (outcome tree), pe evidence readiness checklist, pf FAQ (s8 b), pg CTA (s9 c)
import pathlib, json
HERE = pathlib.Path(__file__).parent
SEC = HERE.parent

# ---- borrow hero framework (s12) and section framework (s14) in separate namespaces
ns12 = {'__file__': str(HERE / 'build.py')}
s12 = (SEC / 's12' / 'build.py').read_text(); exec(s12[:s12.index("page('xa'")], ns12)
ns14 = {'__file__': str(HERE / 'build.py')}
s14 = (SEC / 's14' / 'build.py').read_text(); exec(s14[:s14.index("page('ra'")], ns14)
BASE, REVEAL, page, HEX, ARROW = ns14['BASE'], ns14['REVEAL'], ns14['page'], ns14['HEX'], ns14['ARROW']
CONTACT = 'https://pcrmg.llc/contact-crypto-scam-recovery/'
STEPS = ns14['STEPS']

# =====================================================================================
# PA: hero with a 3D six-step dial
# =====================================================================================
SHORT = [s[1] for s in STEPS]
SCENE_D = r"""
scene.fog = new THREE.Fog(0x0F1216, 20, 52);
scene.add(new THREE.AmbientLight(0xffffff, .5));
const key = new THREE.DirectionalLight(0xffffff, 1.05); key.position.set(-6, 8, 12); scene.add(key);
const rim = new THREE.DirectionalLight(0x7FB2FF, .55); rim.position.set(8, -4, -8); scene.add(rim);
const glow = new THREE.PointLight(0xff4b3e, 26, 8, 1.8); scene.add(glow);
const G = new THREE.Group(); scene.add(G);
const NAMES = __SHORT__; const N = 6, R = 4.3;
const ang = c => Math.PI / 2 - c * Math.PI * 2 / N;
const at = (c, r = R) => new THREE.Vector3(Math.cos(ang(c)) * r, Math.sin(ang(c)) * r, 0);
const faces = [];
const draw = (i, on) => { const f = faces[i]; const g = f.g; g.clearRect(0, 0, 256, 256);
  g.textAlign = 'center'; g.font = '500 30px "Roboto Mono", monospace'; g.fillStyle = on ? '#FF5A4E' : '#8D97A5'; g.fillText('0' + (i + 1), 128, 104);
  g.font = '800 40px Manrope, sans-serif'; g.fillStyle = on ? '#F2EEE6' : '#AEB5BF'; g.fillText(NAMES[i], 128, 156); f.t.needsUpdate = true; f.on = on; };
const hGeo = new THREE.CylinderGeometry(1.22, 1.22, .5, 6, 1); hGeo.rotateX(Math.PI / 2);
const eGeo = new THREE.EdgesGeometry(hGeo);
const hexes = NAMES.map((n, i) => {
  const g = new THREE.Group(); g.position.copy(at(i));
  const m = new THREE.Mesh(hGeo, new THREE.MeshPhysicalMaterial({ color:0x1a1f27, metalness:.35, roughness:.5, clearcoat:.35, clearcoatRoughness:.5, emissive:0x000000 }));
  const e = new THREE.LineSegments(eGeo, new THREE.LineBasicMaterial({ color:0x55606e, transparent:true, opacity:.75 }));
  const c = document.createElement('canvas'); c.width = c.height = 256; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  faces[i] = { g:c.getContext('2d'), t, on:null }; draw(i, false);
  const f = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 1.7), new THREE.MeshBasicMaterial({ map:t, transparent:true, toneMapped:false })); f.position.z = .26;
  g.add(m, e, f); g.scale.setScalar(.0001); G.add(g); return { g, m, e }; });
document.fonts && document.fonts.ready.then(() => faces.forEach((f, i) => draw(i, f.on)));
const ring = new THREE.Mesh(new THREE.TorusGeometry(R, .03, 8, 200), new THREE.MeshBasicMaterial({ color:0x2c333c })); G.add(ring);
const outer = new THREE.Points((() => { const g = new THREE.BufferGeometry(), p = []; for (let i = 0; i < 180; i++) { const a = i / 180 * Math.PI * 2; p.push(Math.cos(a) * (R + 1.9), Math.sin(a) * (R + 1.9), 0); } g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return g; })(),
  new THREE.PointsMaterial({ color:0x55606e, size:.06 })); G.add(outer);
const spokes = hexes.map((h, i) => { const g = new THREE.BufferGeometry().setFromPoints([at(i, 1.5), at(i, R - 1.25)]);
  const l = new THREE.Line(g, new THREE.LineDashedMaterial({ color:0x3a424d, dashSize:.18, gapSize:.14 })); l.computeLineDistances(); G.add(l); return l; });
const core = new THREE.Mesh(new THREE.IcosahedronGeometry(1.15, 1), new THREE.MeshBasicMaterial({ color:0xff4b3e, wireframe:true, transparent:true, opacity:.35 })); G.add(core);
const coreIn = new THREE.Mesh(new THREE.IcosahedronGeometry(.55, 2), new THREE.MeshPhysicalMaterial({ color:0x2a1414, emissive:0xff4b3e, emissiveIntensity:.5, roughness:.3 })); G.add(coreIn);
const coreGlow = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff5a4e, transparent:true, opacity:.35, blending:THREE.AdditiveBlending, depthWrite:false })); coreGlow.scale.setScalar(3.6); G.add(coreGlow);
const comet = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff6a5e, transparent:true, opacity:.95, blending:THREE.AdditiveBlending, depthWrite:false })); comet.scale.setScalar(.85); G.add(comet);
const trail = Array.from({ length:16 }, (_, k) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff4b3e, transparent:true, opacity:.5 * (1 - k / 16), blending:THREE.AdditiveBlending, depthWrite:false })); s.scale.setScalar(.9 * (1 - k / 20)); G.add(s); return s; });
const dust = new THREE.Points((() => { const g = new THREE.BufferGeometry(), p = []; for (let i = 0; i < 420; i++) p.push((rnd() - .5) * 40, (rnd() - .5) * 26, -4 - rnd() * 14); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return g; })(),
  new THREE.PointsMaterial({ color:0x6b7684, size:.05, transparent:true, opacity:.7 })); scene.add(dust);
const lab = tag('', 'r'); G.add(lab);
const chips = [...root.querySelectorAll('.P-stp li')];
const red = new THREE.Color(0xff4b3e), gray = new THREE.Color(0x55606e), dgray = new THREE.Color(0x3a424d);
let base = { cz:16 };
const layout = (w, h) => {
  if (w < 861) { const cz = 17, upp = 2 * cz * Math.tan(19 * Math.PI / 180) / h, s = Math.min(.6, 172 * upp / (R + 1.3));
    base = { cz, x:0, y:(h / 2 - (h - 238)) * upp, s, rx:-.06 }; }
  else { base = { cz:16, x:w < 1200 ? 4.9 : 5.3, y:0, s:w < 1200 ? .62 : .72, rx:-.14 }; }
  G.scale.setScalar(base.s); };
const ePos = new THREE.Vector3();
const tick = t => {
  hexes.forEach((h, i) => { const k = ease((t - .25 - i * .1) / .8); h.g.scale.setScalar(Math.max(k, .0001)); });
  const T0 = 1.3, D = 1.75, p = t < T0 ? -1 : ((t - T0) / D) % 7.2;
  const s = Math.floor(p), f = p - s; let c = 0, cur = -1, lit = -1;
  if (p < 0) { c = 0; } else if (s <= 5) { const from = s === 0 ? 0 : s - 1; c = from + (s - from) * ease(Math.min(f / .42, 1)); lit = f >= .42 ? s : s - 1; cur = lit; } else { c = 5; lit = 5; cur = -1; }
  comet.visible = p >= 0 && s <= 6; comet.position.copy(at(c, R)); comet.position.z = .35;
  trail.forEach((tr, k) => { const cc = Math.max(0, c - (k + 1) * .035); tr.position.copy(at(cc, R)); tr.position.z = .3; tr.visible = comet.visible && c - (k + 1) * .035 > -0.02; });
  hexes.forEach((h, i) => { const on = i <= lit, isCur = i === cur;
    h.e.material.color.copy(on ? red : gray); h.e.material.opacity = on ? 1 : .7;
    h.m.material.emissive.copy(on ? red : new THREE.Color(0)).multiplyScalar(isCur ? .14 : on ? .045 : 0);
    const sc = h.g.scale.x; if (sc > .99) h.g.scale.setScalar(isCur ? 1.08 + Math.sin(t * 6) * .015 : 1);
    if (faces[i].on !== on) draw(i, on);
    spokes[i].material.color.copy(on ? red : dgray);
    if (chips[i]) { chips[i].classList.toggle('on', on); chips[i].classList.toggle('cur', isCur); } });
  if (cur >= 0) { lab.position.copy(at(cur, R)).add(new THREE.Vector3(0, -1.75, .4)); lab.element.textContent = 'Step ' + (cur + 1) + ' of 6'; }
  lab.element.classList.toggle('on', cur >= 0 && f > .5);
  core.rotation.set(t * .21, t * .33, 0); coreIn.rotation.set(-t * .3, t * .2, 0); coreGlow.material.opacity = .28 + Math.sin(t * 2.2) * .07 + (s === 6 ? .2 : 0);
  outer.rotation.z = -t * .04; dust.rotation.y = Math.sin(t * .05) * .08;
  G.position.set(base.x, base.y, 0); G.rotation.set(base.rx - sy * .18, -.22 + sx * .32, 0);
  comet.getWorldPosition(ePos); glow.position.copy(ePos).add(new THREE.Vector3(0, 0, 1.6));
  camera.position.set(sx * 1.6, -sy * .9, base.cz); camera.lookAt(base.x * .35, 0, 0);
};
""".replace('__SHORT__', json.dumps(SHORT))

LEAD_PA = ('Acting fast and keeping the evidence gives your case its best chance. Here is what happens from the first hour to the final '
           'forensic report: what you do, what we do, and what the authorities can do with it. No guaranteed outcomes, just a clear process.')
TXT_PA = (f'<div class="P-txt"><span class="P-kick">Recovery process</span>'
          + ns12['h1'](['From scam', 'to <span class="P-r">evidence.</span>', '<span class="P-o">Step by step.</span>'])
          + f'<p class="P-lead P-fade">{LEAD_PA}</p><div class="P-fade">{ns12["BTNS"].replace(ns12["CONTACT"], CONTACT)}</div>'
          + '<ol class="P-stp P-fade" aria-label="The six steps">' + ''.join(f'<li><b>0{i + 1}</b>{n}</li>' for i, n in enumerate(SHORT)) + '</ol></div>')
CSS_PA = """
.P-shade{background:linear-gradient(90deg,#0F1216 0%,rgba(15,18,22,.92) 30%,rgba(15,18,22,.3) 52%,transparent 64%),linear-gradient(0deg,#0F1216 0,transparent 18%)}
.P-txt{max-width:620px}
.P .P-stp{display:flex;flex-wrap:wrap;gap:8px;margin:34px 0 0;padding:0;list-style:none}
.P-stp li{display:inline-flex;align-items:center;gap:9px;height:38px;padding:0 14px 0 6px;border-radius:999px;border:1px solid rgba(255,255,255,.12);background:rgba(15,18,22,.55);backdrop-filter:blur(6px);font-size:13.5px;font-weight:700;color:#AEB5BF;transition:border-color .4s,background-color .4s,color .4s}
.P-stp b{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:rgba(255,255,255,.06);font:500 11.5px "Roboto Mono",monospace;color:#8D97A5;transition:background-color .4s,color .4s}
.P-stp li.on{color:#F2EEE6;border-color:rgba(255,90,78,.45)}.P-stp li.on b{color:#FF8A80;background:rgba(255,90,78,.14)}
.P-stp li.cur{background:rgba(210,51,42,.2);border-color:#FF5A4E}.P-stp li.cur b{background:#D2332A;color:#fff}
@media (max-width:860px){.P-shade{background:linear-gradient(180deg,#0F1216 0%,rgba(15,18,22,.95) 56%,rgba(15,18,22,.2) 64%,transparent 70%)}.P{padding-bottom:480px!important}
.P .P-stp{margin-top:26px;gap:6px}.P-stp li{height:34px;font-size:12.5px;padding:0 11px 0 4px}.P-stp b{width:26px;height:26px}}
"""

def hero():
    ns12['page']('pa', TXT_PA, CSS_PA, SCENE_D, bs='.45', bt='.38')
    for f in (HERE / 'pa.html', HERE / 'pa-elementor.txt'):
        f.write_text(f.read_text().replace('id="services-hero"', 'id="recovery-hero"'))

# =====================================================================================
# PB: the six steps, scroll-driven 3D path (s14 ra)
# =====================================================================================
def steps():
    page('pb', ns14['HTML_RA'].replace('<span class="P-kick">Recovery process</span>', '<span class="P-kick">The six steps</span>'), ns14['CSS_RA'], ns14['JS_RA'], 'recovery-steps', ns14['MOD_RA'])

# =====================================================================================
# PC: the first 72 hours
# =====================================================================================
CHK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
XI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7 7 17"/></svg>'
PHASES = [
 ('Hour 0 to 1', 'The first hour', 'Stop the damage',
  ['Stop all payments, including any "fee", "tax" or "unlock" charge you are asked to pay.',
   'Stop replying. Do not warn or confront the scammer.',
   'Screenshot the chats, the website or app and your balance before they disappear.']),
 ('Hour 1 to 24', 'The first day', 'Lock down and log',
  ['Contact the exchange or wallet provider you sent from and ask them to flag the transfer.',
   'Change passwords, turn on two-factor login and revoke wallet approvals you do not recognize.',
   'Write down every transaction ID (TXID), date, amount and receiving address.']),
 ('Hour 24 to 72', 'Within three days', 'Report and get help',
  ['File a complaint at <a href="https://www.ic3.gov" target="_blank" rel="noopener">ic3.gov</a> and with your local police. Keep the reference numbers.',
   'Report the scammer to the app or site where you met them.',
   f'Send your case to us for a review. <a href="{CONTACT}">Submit your case</a>']),
]
NEVER = ['Never share your seed phrase or private keys, with anyone.', 'Never pay a "release fee" or "tax" to get your money back.', 'Never let a stranger take remote control of your computer.']
DIAL = ('<svg class="P-dial" viewBox="0 0 320 320" aria-hidden="true"><defs><linearGradient id="P-gr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF5A4E"/><stop offset="1" stop-color="#D2332A"/></linearGradient></defs>'
        '<circle cx="160" cy="160" r="150" fill="none" stroke="rgba(255,255,255,.06)" stroke-width="1"/>'
        + ''.join(f'<line x1="160" y1="16" x2="160" y2="{26 if i % 6 else 34}" stroke="{"rgba(255,255,255,.35)" if i % 6 == 0 else "rgba(255,255,255,.12)"}" stroke-width="1.5" transform="rotate({i * 5} 160 160)"/>' for i in range(72))
        + ''.join(f'<path class="P-arc" data-i="{i}" d="" fill="none" stroke-width="18" stroke-linecap="butt"/>' for i in range(3))
        + '<circle cx="160" cy="160" r="86" fill="#141920" stroke="rgba(255,255,255,.08)"/>'
        '<g class="P-hand"><line x1="160" y1="70" x2="160" y2="44" stroke="#FF5A4E" stroke-width="3" stroke-linecap="round"/><circle cx="160" cy="44" r="6" fill="#0F1216" stroke="#FF5A4E" stroke-width="3"/></g>'
        ''
        '</svg>')
HTML_PC = (f'<div class="P-in"><div class="P-g">'
  f'<div class="P-l"><div class="P-up"><span class="P-kick">Act fast</span><h2 id="P-title">The first <span class="P-o">72 hours.</span></h2>'
  f'<p class="P-lead">Scam websites go offline and funds keep moving. What you do in the first three days decides how much evidence survives. Tap a window to see what to do.</p></div>'
  f'<div class="P-dw P-up" style="--d:.1s">{DIAL}<div class="P-dc"><b class="P-dn">0 to 1</b><span>hours</span></div>'
  + ''.join(f'<button class="P-dl" type="button" data-i="{i}" aria-label="Show {p[1]}">{p[0].replace("Hour ", "")}h</button>' for i, p in enumerate(PHASES)) + '</div></div>'
  f'<div class="P-r"><ol class="P-ph">' + ''.join(
    f'<li class="P-c P-up" style="--d:{.1 + i * .08:.2f}s" data-i="{i}"><button class="P-cb" type="button" aria-expanded="false"><span class="P-ct">{p[0]}</span><span class="P-ttl"><b>{p[1]}</b><em>{p[2]}</em></span><i aria-hidden="true"></i></button>'
    f'<ul class="P-cl">' + ''.join(f'<li>{CHK}<span>{x}</span></li>' for x in p[3]) + '</ul></li>' for i, p in enumerate(PHASES)) + '</ol>'
  f'<div class="P-nv P-up" style="--d:.35s"><b>At any stage</b><ul>' + ''.join(f'<li>{XI}<span>{x}</span></li>' for x in NEVER) + '</ul></div></div>'
  '</div></div>')
CSS_PC = """
.P button{all:unset;box-sizing:border-box;cursor:pointer}
.P-g{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(40px,6vw,96px);align-items:start}
.P-l .P-lead{margin-top:22px!important}
.P-dw{position:relative;width:min(100%,380px);aspect-ratio:1;margin-top:clamp(36px,4vw,56px)}
.P-dial{display:block;width:100%;height:100%;overflow:visible}
.P-arc{stroke:#252b33;transition:stroke .5s}.P-arc.on{stroke:url(#P-gr);filter:drop-shadow(0 0 10px rgba(255,90,78,.45))}
.P-arc.done{stroke:rgba(210,51,42,.38)}
.P-hand{transform-origin:160px 160px;transition:transform 1s cubic-bezier(.3,.8,.2,1)}
.P-dc{position:absolute;inset:0;display:grid;place-content:center;text-align:center;pointer-events:none}
.P-dn{font-weight:800;font-size:clamp(30px,3vw,40px);letter-spacing:-.04em;line-height:1}.P-dc span{font:500 12px "Roboto Mono",monospace;color:#8F8A81;margin-top:6px}
.P .P-dl{position:absolute;white-space:nowrap;padding:6px 11px;border-radius:999px;background:#1A1F26;border:1px solid rgba(255,255,255,.12);font:500 11.5px "Roboto Mono",monospace;color:#B4AFA5;cursor:pointer;transition:background-color .3s,color .3s,border-color .3s;transform:translate(-50%,-50%)}
.P .P-dl.on{background:#D2332A;border-color:#D2332A;color:#fff}
.P .P-dl:nth-of-type(1){left:22%;top:5%}.P .P-dl:nth-of-type(2){left:97%;top:50%}.P .P-dl:nth-of-type(3){left:9%;top:80%}
.P .P-ph{display:grid;gap:14px;padding:0;margin:0}
.P-c{border-radius:22px;border:1px solid rgba(255,255,255,.09);background:rgba(255,255,255,.025);transition:border-color .4s,background-color .4s}
.P-c.on{border-color:rgba(255,90,78,.5);background:linear-gradient(120deg,rgba(210,51,42,.14),rgba(255,255,255,.02) 60%)}
.P .P-cb{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:18px;width:100%;padding:22px 24px;cursor:pointer}
.P-ct{font:500 12px "Roboto Mono",monospace;color:#8F8A81;white-space:nowrap;padding:6px 10px;border-radius:8px;background:rgba(255,255,255,.05)}
.P-c.on .P-ct{color:#fff;background:#D2332A}
.P-ttl b{display:block;font-size:21px;font-weight:800;letter-spacing:-.025em;color:#F2EEE6}.P-ttl em{font-style:normal;font-size:14.5px;color:#8F8A81}
.P-cb i{position:relative;width:30px;height:30px;border-radius:50%;border:1px solid rgba(255,255,255,.16)}
.P-cb i::before,.P-cb i::after{content:"";position:absolute;left:50%;top:50%;width:10px;height:1.6px;margin:-.8px 0 0 -5px;background:#D9D4CB;transition:transform .35s}
.P-cb i::after{transform:rotate(90deg)}.P-c.on .P-cb i::after{transform:rotate(0)}
.P .P-cl{display:grid;gap:12px;padding:0 24px;max-height:0;overflow:hidden;opacity:0;transition:max-height .6s cubic-bezier(.2,.7,.2,1),opacity .4s,padding .4s}
.P-c.on .P-cl{max-height:420px;opacity:1;padding:2px 24px 24px}
.P-cl li{display:flex;gap:12px;font-size:15.5px;line-height:1.55;color:#D9D4CB}
.P-cl svg{flex:none;width:22px;height:22px;padding:4px;margin-top:1px;border-radius:50%;background:rgba(63,203,126,.14);fill:none;stroke:#3FCB7E;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.P-cl a,.P-nv a{color:#FF8A80!important;text-decoration:underline!important;text-underline-offset:3px}
.P-nv{margin-top:18px;padding:20px 24px;border-radius:22px;border:1px dashed rgba(255,90,78,.45);background:rgba(210,51,42,.06)}
.P-nv b{display:block;font:500 12px "Roboto Mono",monospace;color:#FF8A80;margin-bottom:12px}
.P .P-nv ul{display:grid;gap:10px}.P-nv li{display:flex;gap:11px;font-size:15px;line-height:1.5;color:#E7E2D8;font-weight:600}
.P-nv svg{flex:none;width:22px;height:22px;padding:4px;border-radius:50%;background:#D2332A;fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round}
@media (max-width:960px){.P-g{grid-template-columns:1fr}.P-dw{width:min(100%,320px);margin:36px auto 0}}
@media (max-width:860px){.P .P-cb{padding:18px;gap:12px;grid-template-columns:1fr auto}.P-ct{grid-column:1/-1;justify-self:start}.P-cb i{grid-row:2;grid-column:2}.P-ttl b{font-size:19px}
.P .P-cl{padding:0 18px}.P-c.on .P-cl{padding:0 18px 20px}.P-cl li{font-size:15px}.P-nv{padding:18px}}
"""
JS_PC = REVEAL + """
const arcs = [...root.querySelectorAll('.P-arc')], cards = [...root.querySelectorAll('.P-c')], dls = [...root.querySelectorAll('.P-dl')];
const hand = root.querySelector('.P-hand'), dn = root.querySelector('.P-dn');
const SEG = [[-58, 2], [4, 178], [180, 298]], LBL = ['0 to 1', '1 to 24', '24 to 72'];
const pt = a => { const r = (a - 90) * Math.PI / 180; return [160 + 128 * Math.cos(r), 160 + 128 * Math.sin(r)]; };
arcs.forEach((p, i) => { const [a, b] = SEG[i], [x1, y1] = pt(a), [x2, y2] = pt(b); p.setAttribute('d', `M${x1} ${y1} A128 128 0 ${b - a > 180 ? 1 : 0} 1 ${x2} ${y2}`); });
let cur = -1, auto = true, timer = 0;
const set = i => { cur = i; arcs.forEach((a, k) => { a.classList.toggle('on', k === i); a.classList.toggle('done', k < i); });
  cards.forEach((c, k) => { c.classList.toggle('on', k === i); c.querySelector('.P-cb').setAttribute('aria-expanded', k === i); });
  dls.forEach((d, k) => d.classList.toggle('on', k === i));
  hand.style.transform = `rotate(${SEG[i][1] - 4}deg)`; dn.textContent = LBL[i]; };
const user = i => { auto = false; clearInterval(timer); set(i); };
cards.forEach((c, i) => c.querySelector('.P-cb').addEventListener('click', () => user(i)));
dls.forEach((d, i) => d.addEventListener('click', () => user(i)));
set(0);
new IntersectionObserver(es => { if (es[0].isIntersecting && auto && !timer && !matchMedia('(prefers-reduced-motion:reduce)').matches) timer = setInterval(() => auto && set((cur + 1) % 3), 5200); }, { threshold:.35 }).observe(root);
"""

# =====================================================================================
# PD: where the trail ends (outcome tree)
# =====================================================================================
OUT_CARDS = [
 ('g', 'Regulated exchange', 'Funds reached an exchange that verifies its users',
  'The exchange can be asked to freeze the account. It usually acts on a request from law enforcement or a court order, and the report gives it the addresses and transactions.', 'Possible: freeze request'),
 ('a', 'Private wallet', 'Funds are still sitting in a wallet',
  'The address is documented and can be watched. If the funds later move to an exchange, that exchange can be contacted with the evidence.', 'Possible: watch and report'),
 ('r', 'Mixer, bridge or privacy coin', 'Funds went through a mixer or bridge',
  'Tracing gets harder and can stop. The report shows exactly where the trail becomes uncertain, so no one is misled about what is known.', 'Possible: document the trail'),
 ('s', 'Cashed out', 'Funds were cashed out or sent overseas',
  'Getting the money back directly is unlikely. The report still supports your police and IC3 complaints and any civil claim your attorney brings.', 'Possible: support legal claims'),
]
ACTORS = [('Exchanges', 'freeze accounts on valid requests'), ('Law enforcement', 'investigate and send requests'), ('Courts and attorneys', 'issue orders and bring claims'), ('PCRMG', 'trace, document and report')]
NODE_I = {
 'src': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="18" height="13" rx="2.5"/><path d="M16 12.5h2M3 9.5h18"/></svg>',
 'tr': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="5" cy="6" r="2"/><circle cx="19" cy="6" r="2"/><circle cx="12" cy="18" r="2"/><path d="M7 6h10M6 8l5 8.5M18 8l-5 8.5"/></svg>',
}
HTML_PD = (f'<div class="P-in"><header class="P-head P-up"><span class="P-kick">Possible outcomes</span><h2 id="P-title">Where the trail <span class="P-o">can lead.</span></h2>'
  '<p class="P-lead">Every trace ends somewhere. Where it ends decides what can happen next, and who can act. These are the four places funds usually end up.</p></header>'
  '<div class="P-tree"><svg class="P-wires" aria-hidden="true"></svg>'
  f'<div class="P-src"><div class="P-nd P-up"><span class="P-ni">{NODE_I["src"]}</span><b>Your funds</b><em>Sent to the scammer</em></div>'
  f'<div class="P-nd P-nd2 P-up" style="--d:.12s"><span class="P-ni">{NODE_I["tr"]}</span><b>Traced hop by hop</b><em>Wallets, chains and services</em></div></div>'
  '<ul class="P-outs">' + ''.join(
    f'<li class="P-oc P-{k} P-up" style="--d:{.2 + i * .1:.2f}s"><span class="P-tg"><i></i>{t}</span><h3>{h}</h3><p>{d}</p><span class="P-ps">{ps}</span></li>' for i, (k, t, h, d, ps) in enumerate(OUT_CARDS))
  + '</ul></div>'
  '<div class="P-who P-up"><b class="P-wh">Who can act</b><ul>' + ''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a, b in ACTORS) + '</ul></div>'
  + ns14['NOTE'].replace('What recovery can look like.', 'These are possibilities, not promises.').replace(
      'An exchange may freeze funds after a request from law enforcement, your attorney may pursue a civil claim, or your report becomes the record for your complaint. Which of these happens depends on the case and the authorities, not on us.',
      'Decisions to freeze or return funds belong to exchanges, courts and law enforcement. We tell you honestly what your trace shows and what it does not.')
  + '</div>')
CSS_PD = ns14['REC_CSS'] + """
.P-head{max-width:760px}.P-head .P-lead{margin-top:20px!important}
.P-tree{position:relative;display:grid;grid-template-columns:minmax(0,.62fr) minmax(0,1fr);gap:clamp(60px,9vw,150px);align-items:center;margin-top:clamp(44px,5vw,72px)}
.P-wires{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}
.P-wires path{fill:none;stroke:rgba(255,255,255,.14);stroke-width:1.5}
.P-wires path.P-fl{stroke:url(#P-wg);stroke-width:2;stroke-dasharray:6 10;animation:P-dash 1.6s linear infinite}
@keyframes P-dash{to{stroke-dashoffset:-32}}
.P-wires circle{fill:#FF5A4E;filter:drop-shadow(0 0 6px rgba(255,90,78,.9))}
.P-src{position:relative;display:grid;gap:clamp(40px,5vw,70px)}
.P-nd{position:relative;z-index:1;display:grid;grid-template-columns:auto 1fr;column-gap:16px;align-items:center;padding:20px 22px;border-radius:22px;border:1px solid rgba(255,255,255,.1);background:#151a20}
.P-nd b{font-size:19px;font-weight:800;letter-spacing:-.02em}.P-nd em{grid-column:2;font-style:normal;font-size:14px;color:#8F8A81}
.P-ni{grid-row:1/3;display:grid;place-items:center;width:52px;height:58px;clip-path:""" + HEX + """;background:#232931;color:#D9D4CB}
.P-ni svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.P-nd2{border-color:rgba(255,90,78,.45);background:linear-gradient(120deg,rgba(210,51,42,.18),#151a20 70%)}.P-nd2 .P-ni{background:#D2332A;color:#fff}
.P .P-outs{position:relative;z-index:1;display:grid;gap:14px;padding:0;margin:0}
.P .P-oc{position:relative;padding:20px 22px 20px 26px;border-radius:20px;border:1px solid rgba(255,255,255,.09);background:#14181E;transition:border-color .3s,transform .35s cubic-bezier(.2,.7,.2,1)}
.P-oc:hover{transform:translateX(4px);border-color:rgba(255,255,255,.2)}
.P-oc::before{content:"";position:absolute;left:-1px;top:18px;bottom:18px;width:3px;border-radius:3px;background:var(--c)}
.P-g{--c:#3FCB7E}.P-a{--c:#F2A93B}.P-r{--c:#FF5A4E}.P-s{--c:#8D97A5}
.P-tg{display:inline-flex;align-items:center;gap:8px;font:500 12px "Roboto Mono",monospace;color:var(--c)}
.P-tg i{width:8px;height:9px;clip-path:""" + HEX + """;background:var(--c)}
.P-oc h3{margin-top:8px!important;font-size:19px}
.P-oc p{margin-top:8px!important;font-size:15px;line-height:1.6;color:#B4AFA5}
.P-ps{display:inline-block;margin-top:12px;padding:6px 11px;border-radius:999px;font-size:12.5px;font-weight:700;color:#E7E2D8;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1)}
.P-who{display:flex;align-items:center;gap:22px;margin-top:clamp(40px,4vw,56px);padding:18px 22px;border-radius:20px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.02)}
.P-wh{flex:none;font:500 12px "Roboto Mono",monospace;color:#8F8A81}
.P .P-who ul{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;flex:1}
.P .P-who li{display:grid;gap:3px;padding-left:14px;border-left:1px solid rgba(255,255,255,.1)}
.P-who strong{font-size:15px;color:#F2EEE6}.P-who span{font-size:13.5px;color:#8F8A81;line-height:1.45}
.P-who li:last-child strong{color:#FF8A80}
@media (max-width:960px){.P-tree{grid-template-columns:1fr;gap:16px}.P-src{gap:16px}.P-wires{display:none}
.P .P-outs{padding-left:22px;border-left:1.5px dashed rgba(255,90,78,.45);margin-left:26px}
.P-oc::after{content:"";position:absolute;left:-30px;top:26px;width:13px;height:14px;clip-path:""" + HEX + """;background:var(--c)}
.P-nd2::after{content:"";position:absolute;left:50%;bottom:-17px;width:1.5px;height:16px;background:rgba(255,90,78,.5)}
.P-src .P-nd:first-child::after{content:"";position:absolute;left:50%;bottom:-17px;width:1.5px;height:16px;background:rgba(255,255,255,.2)}
.P-who{flex-direction:column;align-items:flex-start}.P .P-who ul{grid-template-columns:1fr 1fr;width:100%}}
@media (max-width:860px){.P-nd{padding:16px 18px}.P .P-oc{padding:18px 18px 18px 22px}.P-oc h3{font-size:18px}.P-oc p{font-size:14.5px}}
"""
JS_PD = REVEAL + """
const svg = root.querySelector('.P-wires'), tree = root.querySelector('.P-tree'), NS = 'http://www.w3.org/2000/svg';
const wire = () => { if (getComputedStyle(svg).display === 'none') return; const T = tree.getBoundingClientRect();
  const r = el => { const b = el.getBoundingClientRect(); return { l:b.left - T.left, r:b.right - T.left, t:b.top - T.top, b:b.bottom - T.top, cy:(b.top + b.bottom) / 2 - T.top, cx:(b.left + b.right) / 2 - T.left }; };
  const a = r(root.querySelector('.P-nd')), b = r(root.querySelector('.P-nd2'));
  let h = `<defs><linearGradient id="P-wg" x1="0" x2="1"><stop offset="0" stop-color="#FF5A4E" stop-opacity=".3"/><stop offset="1" stop-color="#FF5A4E"/></linearGradient></defs>`;
  h += `<path class="P-fl" d="M${a.cx} ${a.b} L${b.cx} ${b.t}"/>`;
  root.querySelectorAll('.P-oc').forEach((o, i) => { const c = r(o), x1 = b.r, y1 = b.cy, x2 = c.l, y2 = c.cy, m = (x1 + x2) / 2;
    const d = `M${x1} ${y1} C${m} ${y1} ${m} ${y2} ${x2} ${y2}`; h += `<path d="${d}"/><path class="P-fl" d="${d}" style="animation-delay:${-i * .4}s"/>`;
    h += `<circle r="4"><animateMotion dur="${2.4 + i * .3}s" repeatCount="indefinite" path="${d}" begin="${i * .5}s"/></circle>`; });
  svg.setAttribute('viewBox', `0 0 ${tree.clientWidth} ${tree.clientHeight}`); svg.innerHTML = h; };
wire(); addEventListener('resize', wire); document.fonts && document.fonts.ready.then(wire); new ResizeObserver(wire).observe(tree);
"""

# =====================================================================================
# PE: get your case ready (interactive checklist)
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
HEXR = 'M100 6 181.4 53v94L100 194 18.6 147V53z'
HTML_PE = (f'<div class="P-in"><div class="P-g">'
  f'<div class="P-l"><div class="P-up"><span class="P-kick">Before you submit</span><h2 id="P-title">Get your case <span class="P-o">ready.</span></h2>'
  f'<p class="P-lead">The more of this you have, the faster we can review your case. Tick off what you have. Missing something? Send what you have and we will tell you what else would help.</p></div>'
  f'<div class="P-gauge P-up" style="--d:.1s"><svg viewBox="0 0 200 200" aria-hidden="true"><path d="{HEXR}" class="P-gb"/><path d="{HEXR}" class="P-gf" pathLength="100"/></svg>'
  f'<div class="P-gt"><b><span class="P-gn">0</span>/{len(READY)}</b><span class="P-gs">items ready</span></div></div>'
  f'<p class="P-msg P-up" aria-live="polite">Start with what you have. Even one transaction ID helps.</p>'
  f'<a class="P-cta P-up" href="{CONTACT}">Submit your case <i>{ARROW}</i></a></div>'
  f'<div class="P-r"><ul class="P-list">' + ''.join(
    f'<li class="P-up" style="--d:{.05 + i * .05:.2f}s"><button class="P-it" type="button" aria-pressed="false"><span class="P-bx" aria-hidden="true">{CHK}</span><span class="P-tx"><b>{t}</b><em>{d}</em></span><span class="P-no" aria-hidden="true">0{i + 1}</span></button></li>'
    for i, (t, d) in enumerate(READY)) + '</ul>'
  '<p class="P-priv P-up"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.2 7.5 9.5 4.3-1.3 7.5-4.9 7.5-9.5V6z"/></svg>This checklist stays in your browser. Nothing is sent until you submit your case. We will never ask for your seed phrase or private keys.</p>'
  '</div></div></div>')
CSS_PE = """
.P button{all:unset;box-sizing:border-box;cursor:pointer}
.P{background:#12161B;overflow:clip}
.P-g{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:clamp(40px,6vw,96px);align-items:start}
.P-l{position:sticky;top:120px}
.P-l .P-lead{margin-top:22px!important}
.P-gauge{position:relative;width:200px;height:200px;margin-top:40px}
.P-gauge svg{width:100%;height:100%;overflow:visible}
.P-gb{fill:#171C23;stroke:rgba(255,255,255,.1);stroke-width:10;stroke-linejoin:round}
.P-gf{fill:none;stroke:#FF5A4E;stroke-width:10;stroke-linejoin:round;stroke-linecap:round;stroke-dasharray:100;stroke-dashoffset:100;transition:stroke-dashoffset .8s cubic-bezier(.3,.8,.2,1),stroke .5s;filter:drop-shadow(0 0 10px rgba(255,90,78,.5))}
.P.full .P-gf{stroke:#3FCB7E;filter:drop-shadow(0 0 10px rgba(63,203,126,.5))}
.P-gt{position:absolute;inset:0;display:grid;place-content:center;text-align:center}
.P-gt b{font-size:46px;font-weight:800;letter-spacing:-.05em;line-height:1;font-variant-numeric:tabular-nums}.P-gn{color:#FF5A4E}.P.full .P-gn{color:#3FCB7E}
.P-gs{font:500 12px "Roboto Mono",monospace;color:#8F8A81;margin-top:6px}
.P-msg{margin:22px 0 22px!important;font-size:15.5px;line-height:1.6;color:#D9D4CB;max-width:26em;min-height:3.2em}
.P .P-list{display:grid;gap:10px}
.P .P-it{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:16px;width:100%;padding:18px 20px;border-radius:18px;border:1px solid rgba(255,255,255,.09);background:#161B21;cursor:pointer;transition:border-color .3s,background-color .3s,transform .3s cubic-bezier(.2,.7,.2,1)}
.P .P-it:hover{border-color:rgba(255,255,255,.22);transform:translateX(3px)}
.P-bx{display:grid;place-items:center;width:30px;height:30px;border-radius:9px;border:1.5px solid rgba(255,255,255,.25);transition:background-color .3s,border-color .3s}
.P-bx svg{width:18px;height:18px;fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:24;stroke-dashoffset:24;transition:stroke-dashoffset .35s ease .05s}
.P-it[aria-pressed="true"]{border-color:rgba(63,203,126,.45);background:linear-gradient(110deg,rgba(63,203,126,.1),#161B21 60%)}
.P-it[aria-pressed="true"] .P-bx{background:#3FCB7E;border-color:#3FCB7E}.P-it[aria-pressed="true"] .P-bx svg{stroke-dashoffset:0;stroke:#0F1216}
.P-tx b{display:block;font-size:17px;font-weight:800;letter-spacing:-.02em;color:#F2EEE6}.P-tx em{display:block;margin-top:3px;font-style:normal;font-size:14.5px;line-height:1.5;color:#9C978D}
.P-no{font:500 12px "Roboto Mono",monospace;color:#5E636B}
.P-priv{display:flex;gap:10px;align-items:flex-start;margin-top:18px!important;font-size:13.5px;line-height:1.55;color:#8F8A81}
.P-priv svg{flex:none;width:18px;height:18px;fill:none;stroke:#3FCB7E;stroke-width:1.8;margin-top:1px}
@media (max-width:960px){.P-g{grid-template-columns:1fr}.P-l{position:static;display:grid;grid-template-columns:auto 1fr;column-gap:22px;align-items:center}
.P-l>.P-up:first-child{grid-column:1/-1}.P-gauge{width:130px;height:130px;margin-top:30px;grid-row:2}.P-gt b{font-size:32px}.P-msg{grid-row:2;margin:30px 0 0!important;align-self:end}
.P-l .P-cta{grid-column:1/-1;margin-top:22px;justify-content:space-between}}
@media (max-width:860px){.P .P-it{padding:15px 16px;gap:12px}.P-tx b{font-size:16px}.P-tx em{font-size:14px}.P-no{display:none}.P .P-it{grid-template-columns:auto 1fr}}
"""
JS_PE = REVEAL + """
const KEY = 'pcrmg-ready', items = [...root.querySelectorAll('.P-it')], n = items.length;
const gf = root.querySelector('.P-gf'), gn = root.querySelector('.P-gn'), msg = root.querySelector('.P-msg');
const MSG = ['Start with what you have. Even one transaction ID helps.', 'Good start. Keep going, or send what you have now.', 'Most of the key evidence is ready. You can submit your case.', 'Everything is ready. Submit your case for review.'];
let st = []; try { st = JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (e) {}
const upd = () => { const c = items.filter(b => b.getAttribute('aria-pressed') === 'true').length;
  gf.style.strokeDashoffset = 100 - c / n * 100; gn.textContent = c; root.classList.toggle('full', c === n);
  msg.textContent = MSG[c === 0 ? 0 : c < 4 ? 1 : c < n ? 2 : 3];
  try { localStorage.setItem(KEY, JSON.stringify(items.map(b => b.getAttribute('aria-pressed') === 'true'))); } catch (e) {} };
items.forEach((b, i) => { if (st[i]) b.setAttribute('aria-pressed', 'true'); b.addEventListener('click', () => { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); upd(); }); });
upd();
"""

# =====================================================================================
# PF FAQ (s8 design b) and PG CTA (s9 design c)
# =====================================================================================
FAQ = [
 ('trace', 'How long does the process take?',
  'It depends on how many transactions, coins and blockchains are involved. After we review your case, we give you an estimated timeline together with the written quote, before any work begins.'),
 ('trace', 'What do I need to get started?',
  'Wallet addresses, transaction IDs, dates and amounts, and any chats or emails with the scammer. If you do not have everything, send what you have and we will tell you what else would help.'),
 ('trace', 'Do I need to file a police report first?',
  'No, you can contact us first. But file with the FBI at ic3.gov and with your local police as soon as you can. Our report supports those complaints; it does not replace them.'),
 ('report', 'What is in the forensic report?',
  'A summary of your case, a map of how the funds moved, every transaction we traced with dates and amounts, the services and exchanges that received funds, and the evidence behind each finding.'),
 ('report', 'What happens after I receive the report?',
  'We explain where to send it: police, IC3, the exchanges involved or your attorney. We also answer follow-up questions from the authorities working on your case.'),
 ('safety', 'Can you guarantee I will get my money back?',
  'No, and no honest investigator can. Decisions to freeze or return funds belong to exchanges, courts and law enforcement. We give you the evidence they need to act and tell you honestly what your trace shows.'),
 ('safety', 'Will you contact the scammer?',
  'No. We work from blockchain data and the evidence you give us. Contacting the scammer can alert them, speed up the movement of funds and put you at risk.'),
 ('safety', 'How do I know you are not a recovery scam?',
  'Check us independently. Our BBB profile shows accreditation since 2019 with an A+ rating. We never guarantee recovery, never ask for a fee to release funds and never ask for your seed phrase.'),
]
def faq():
    s8 = (SEC / 's8' / 'build.py').read_text(); ns = {'__file__': str(SEC / 's8' / 'build.py')}
    exec(s8[:s8.index("page('fa'")], ns)
    ns['OUT'] = HERE; ns['FAQ'] = FAQ
    ns['HEAD'] = '<h2 id="P-title">Questions about the process.</h2><p class="P-lead">What to expect at each step, from your first message to the final report.</p>'
    ns['LD'] = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, q, a in FAQ]}, ensure_ascii=False)
    ns['BASE'] = ns['BASE'].replace('position:relative;overflow:hidden;isolation', 'box-sizing:border-box!important;position:relative;overflow:hidden;isolation', 1)
    ns['page']('pf', 'b', ns['B'])
    for f in (HERE / 'pf.html', HERE / 'pf-elementor.txt'):
        f.write_text(f.read_text().replace('id="faq"', 'id="process-faq"').replace('href="/contact', 'href="https://pcrmg.llc/contact'))
def cta():
    s9 = (SEC / 's9' / 'build.py').read_text(); ns = {'__file__': str(SEC / 's9' / 'build.py')}
    exec(s9[:s9.index("page('ga'")], ns)
    ns['OUT'] = HERE
    ns['ITEMS'].insert(1, ('Call us', '+1 (934) 201-3499', 'tel:+19342013499', ns['I_PHONE'], ''))
    ns['H2'] = 'The sooner you start, the more evidence survives.'
    ns['LEAD'] = 'Tell us what happened. An investigator reviews your case and explains what can be traced, what it costs and what to expect, with no false promises.'
    ns['BASE'] = ns['BASE'].replace('position:relative;overflow:hidden;isolation', 'box-sizing:border-box!important;position:relative;overflow:hidden;isolation', 1)
    ns['page']('pg', 'c', ns['C'])
    for f in (HERE / 'pg.html', HERE / 'pg-elementor.txt'):
        f.write_text(f.read_text().replace('id="get-help"', 'id="process-cta"').replace('href="/contact', 'href="https://pcrmg.llc/contact'))

hero(); steps()
page('pc', HTML_PC, CSS_PC, JS_PC, 'first-72-hours')
page('pd', HTML_PD, CSS_PD, JS_PD, 'possible-outcomes')
page('pe', HTML_PE, CSS_PE, JS_PE, 'case-checklist')
faq(); cta()

# ---- combined page + individual deliverables
ORDER = [('pa', 'hero'), ('pb', 'steps'), ('pc', 'first-72-hours'), ('pd', 'outcomes'), ('pe', 'checklist'), ('pf', 'faq'), ('pg', 'cta')]
for p, n in ORDER:
    (SEC / f'pcrmg-recovery-{n}.txt').write_text((HERE / f'{p}-elementor.txt').read_text())
print('ok')
