# Legal pages. Privacy: va hero (three.js), vb at a glance, vc full policy (sticky contents + progress). Terms: wa, wb, wc (same system).
import pathlib, json
HERE = pathlib.Path(__file__).resolve().parent
exec((HERE.parent / 's20' / 'lib.py').read_text())
ns12, ns14 = load(HERE)
REVEAL, page = ns14['REVEAL'], ns14['page']
HEX = ns12['HEX']
UPDATED = 'December 21, 2026'
def A(h, t, ext=False): return f'<a href="{h}"' + (' target="_blank" rel="noopener"' if ext else '') + f'>{t}</a>'
MAILA, TELA = A(f'mailto:{EMAIL}', EMAIL), A(TEL, PHONE)
def ul(items): return '<ul class="P-ul">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def call(text, k=''): return f'<div class="P-call {k}">{ic("check" if k == "g" else "alert" if k == "r" else "shield")}<p>{text}</p></div>'
CONTACT_HTML = (f'<p>If you have a question about this page or want to use your rights, contact us:</p>'
  f'<div class="P-card"><b>{CO}</b><a href="mailto:{EMAIL}">{ic("mail")}{EMAIL}</a><a href="{TEL}">{ic("phone")}{PHONE}</a><span>{ic("pin")}{ADDR}</span></div>')

# =====================================================================================
# Content
# =====================================================================================
PRIVACY = [
 ('Who we are', f'<p>This privacy policy explains how {CO} (&ldquo;PCRMG&rdquo;, &ldquo;we&rdquo;, &ldquo;us&rdquo;) collects, uses, shares and protects personal information. '
   'It applies to our website, pcrmg.llc, and to the services we provide, including crypto tracing, forensic reports and investigations.</p>'
   f'<p>We are based in {ADDR}. You can reach us at {MAILA} or {TELA}.</p>'),
 ('Information we collect', '<p>We collect three kinds of information:</p>' + ul([
   '<b>Information you give us.</b> Your name, email address and phone number; what happened; wallet addresses, transaction IDs, amounts and dates; screenshots, chats, emails and documents; and anything else you send while we work on your case.',
   '<b>Information collected automatically.</b> When you visit our website, your browser sends technical information such as your IP address, browser and device type, the pages you view and the time of your visit. Some of this comes from cookies (see section 7).',
   '<b>Information from other sources.</b> Public blockchain records, public business and court records, and information from exchanges, law enforcement or other parties when it relates to your case and the law allows it.'])
   + call('<b>Never send us your seed phrase, private keys or passwords.</b> We do not need them to trace funds, and we will never ask for them.', 'r')),
 ('How we use your information', '<p>We use personal information to:</p>' + ul([
   'Review your case and tell you what can be traced.', 'Provide the services you engage us for, including tracing, investigations and reports.',
   'Talk to you about your case by phone, email or another method you choose.', 'Prepare reports you can share with law enforcement, exchanges or your attorney.',
   'Send quotes and invoices, and keep accurate business records.', 'Protect our clients, our business and our website against fraud and misuse.',
   'Meet our legal obligations and respond to lawful requests.', 'Understand how our website is used, so we can improve it.'])
   + call('We do not use your case information for marketing, and <b>we do not sell your personal information.</b>', 'g')),
 ('Blockchain data', '<p>Most blockchains are public. Transactions, wallet addresses and amounts are visible to anyone and cannot be changed or deleted, by us or anyone else. '
   'When we trace funds, we analyze this public data together with the details you give us.</p>'
   '<p>We can delete our own copies of your information as described in this policy, but we cannot remove records from a public blockchain.</p>'),
 ('How we share information', '<p>We share personal information only when we need to for the work you ask us to do, or when the law requires it:</p>' + ul([
   '<b>At your direction or with your consent.</b> For example, when you ask us to send our findings to the police, the FBI&rsquo;s IC3, an exchange or your attorney.',
   '<b>With service providers.</b> Companies that help us run our business, such as website hosting, email, secure file storage and payment processing. They may use the information only to provide services to us.',
   '<b>For legal reasons.</b> When a law, subpoena or court order requires it, or to protect the rights, safety and property of our clients, our team or others.',
   '<b>In a business transfer.</b> If our business is merged or sold, information may pass to the new owner under the same protections.'])),
 ('How long we keep it', '<p>We keep personal information only as long as we need it: to work on your case, to keep accurate business records and to meet legal, tax and accounting requirements. '
   'When we no longer need it, we delete it or remove the details that identify you.</p>'),
 ('Cookies and analytics', '<p>Our website uses cookies and similar technologies. Some are needed for the website to work, such as security and form settings. Others help us understand how visitors use the site so we can improve it.</p>'
   '<p>You can block or delete cookies in your browser settings. If you do, some parts of the website may not work as expected.</p>'
   + call('Tools on our pages, such as the evidence checklist, save your choices only in your own browser. That information is not sent to us.', 'g')),
 ('How we protect it', '<p>We use reasonable administrative, technical and physical safeguards to protect personal information, including limiting access to the people who need it to work on your case.</p>'
   f'<p>No website, email or storage system is completely secure, so we cannot guarantee absolute security. If you think your information has been put at risk, contact us right away at {MAILA}.</p>'),
 ('Your California privacy rights', '<p>If you live in California, the California Consumer Privacy Act (CCPA), as amended by the California Privacy Rights Act, gives you the right to:</p>' + ul([
   '<b>Know</b> what personal information we collect, use and disclose, and get a copy of it.', '<b>Delete</b> personal information we collected from you, with some legal exceptions.',
   '<b>Correct</b> personal information that is inaccurate.', '<b>Opt out</b> of the sale or sharing of personal information. We do not sell personal information.',
   '<b>Limit</b> the use of sensitive personal information, where the law gives you that right.', '<b>Not be treated differently</b> for using any of these rights.'])
   + f'<p>To make a request, email {MAILA} or call {TELA}. We will verify your identity before we act on a request, and we will respond within the time the law requires. '
   'You can also ask an authorized agent to make a request for you.</p>'),
 ('Other US states', '<p>Residents of some other states have similar rights under their state laws. Contact us and we will respond to your request as your state&rsquo;s law requires.</p>'),
 ('Children', '<p>Our website and services are not directed to children under 16, and we do not knowingly collect their personal information. If you believe a child has sent us personal information, contact us and we will delete it.</p>'),
 ('Links to other websites', '<p>Our website links to other sites, such as the BBB, IC3 and Google Maps. We are not responsible for their privacy practices. Please read their policies before you share information with them.</p>'),
 ('Changes to this policy', '<p>We may update this policy from time to time. When we do, we will change the &ldquo;Last updated&rdquo; date at the top of this page. If the changes are significant, we will take reasonable steps to let you know.</p>'),
 ('Contact us', CONTACT_HTML),
]
TERMS = [
 ('Agreement to these terms', f'<p>These terms and conditions (&ldquo;terms&rdquo;) govern your use of pcrmg.llc and the services of {CO} (&ldquo;PCRMG&rdquo;, &ldquo;we&rdquo;, &ldquo;us&rdquo;). '
   'By using our website or submitting a case, you agree to these terms. If you do not agree, please do not use the website or our services.</p>'),
 ('Who we are', '<p>We are a private investigations and consulting firm based in Los Angeles, California. We are not a law firm and we do not give legal advice. '
   'We are not a government or law enforcement agency, and we do not act on behalf of the FBI, the police or any exchange.</p>'
   + call(f'Anyone who says they are from PCRMG must use our phone number, {PHONE}, an @pcrmg.llc email address or this website. If in doubt, call us.')),
 ('Our services', '<p>Our services include blockchain tracing, forensic reports, crypto fraud assessments, private investigations, background checks and risk management.</p>'
   '<p>Submitting a case through our website asks us to review it. It does not create an engagement. An engagement begins only when we agree the scope of work and the fee with you in writing. '
   'If a written engagement agreement conflicts with these terms, the engagement agreement controls.</p>'),
 ('No guarantee of recovery', '<p>Tracing shows where funds went. Whether funds can be frozen or returned depends on exchanges, law enforcement, courts and other parties outside our control.</p>'
   '<p>We do not guarantee that any funds will be recovered, frozen or returned, and we do not guarantee any particular outcome. Results in other cases do not predict the result in yours.</p>'
   + call('<b>Be careful of anyone who promises guaranteed recovery</b> or asks for a fee or tax to release your funds. These are common signs of a recovery scam.', 'r')),
 ('Your responsibilities', '<p>When you use our website or services, you agree to:</p>' + ul([
   'Give us information that is true, complete and yours to share.', 'Tell us promptly if anything changes or you learn something new about your case.',
   'Use our findings only for lawful purposes, such as reporting to authorities, working with exchanges or taking legal action.',
   'Not send us anyone else&rsquo;s personal information unless you have the right to share it.', 'Keep your seed phrase, private keys and passwords to yourself. We never need them.'])),
 ('Fees and payment', '<p>We give you a written quote before any work begins. Fees, payment terms and any refund terms are set out in your written engagement agreement.</p>'
   + call('We will never ask you for a fee or tax to release frozen funds.', 'g')),
 ('Confidentiality', f'<p>We treat the information you share about your case as confidential. We use and share it only as described in our {A(URL["privacy"], "privacy policy")}, with your consent, or when the law requires it.</p>'),
 ('Reports and intellectual property', '<p>The content of this website, including text, graphics, logos and design, belongs to PCRMG or its licensors and is protected by law. You may view and print pages for your own personal, non-commercial use.</p>'
   '<p>Reports we prepare for you are for your use, and for sharing with law enforcement, regulators, exchanges, your attorney and the courts in connection with your case. Please do not alter our reports or present them as someone else&rsquo;s work.</p>'),
 ('Using our website', '<p>You agree not to:</p>' + ul([
   'Use the website for any unlawful purpose.', 'Try to gain unauthorized access to the website, our systems or other people&rsquo;s information.',
   'Upload viruses or harmful code, or interfere with how the website works.', 'Copy, scrape or republish website content without our written permission.',
   'Submit false information or pretend to be someone else.'])),
 ('Links to other websites', '<p>Our website links to other websites and services, such as the BBB, IC3 and Google Maps. We do not control them and are not responsible for their content, policies or practices.</p>'),
 ('Disclaimers', '<p>The information on our website, including blog posts, guides and FAQ answers, is general information. It is not legal, financial or tax advice, and it may not fit your situation.</p>'
   '<p>The website is provided &ldquo;as is&rdquo; and &ldquo;as available&rdquo;. To the extent the law allows, we make no warranties about the website, including that it will always be available or free of errors.</p>'),
 ('Limitation of liability', '<p>To the fullest extent the law allows, PCRMG and its owners, employees and contractors are not liable for any indirect, incidental, special or consequential damages, '
   'or for lost profits, lost data or lost funds, arising from your use of the website or our services.</p>'
   '<p>Our total liability for any claim relating to our services is limited to the fees you paid us for the service that gave rise to the claim. Some laws do not allow these limits, so they may not apply to you.</p>'),
 ('Indemnity', '<p>You agree to defend and hold harmless PCRMG and its owners, employees and contractors from claims, losses and costs, including reasonable attorney fees, '
   'that arise from your misuse of the website, your breach of these terms, or information you gave us that was false or that you had no right to share.</p>'),
 ('Governing law', '<p>These terms are governed by the laws of the State of California, without regard to its conflict of law rules. Any dispute relating to these terms or the website will be heard '
   'in the state or federal courts located in Los Angeles County, California, unless your engagement agreement says otherwise.</p>'),
 ('Changes to these terms', '<p>We may update these terms from time to time. The &ldquo;Last updated&rdquo; date at the top shows when they last changed. Using the website after an update means you accept the new terms.</p>'),
 ('Contact us', CONTACT_HTML.replace('or want to use your rights', '')),
]
GLANCE = {
 'privacy': ([('doc', 'What we collect', 'Contact details, case details, wallet addresses and the evidence you send.', 2),
   ('eye', 'Why we use it', 'To review your case, trace funds, prepare reports and talk to you.', 3),
   ('users', 'Who sees it', 'Our team, providers that help us work, and anyone you ask us to send findings to.', 5),
   ('clock', 'How long we keep it', 'Only as long as your case and our legal records need it.', 6),
   ('lock', 'How we protect it', 'Limited access and reasonable security safeguards.', 8),
   ('scale', 'Your rights', 'Know, delete, correct and more under California law.', 9)],
   'We do not sell your personal information.', 'And we will never ask for your seed phrase or private keys.'),
 'terms': ([('trace', 'What we do', 'Trace crypto, run investigations and prepare forensic reports.', 3),
   ('alert', 'What we cannot promise', 'Recovery depends on exchanges, police and courts, not on us.', 4),
   ('hand', 'What we ask of you', 'True information, lawful use, and keep your keys private.', 5),
   ('card', 'Fees', 'A written quote before any work begins.', 6),
   ('lock', 'Confidentiality', 'Your case details stay confidential.', 7),
   ('scale', 'Governing law', 'California law and Los Angeles County courts.', 14)],
   'We never guarantee recovery.', 'And we will never ask for a fee or tax to release your funds.'),
}

# =====================================================================================
# Hero scene: central hex with an icon, scanning ring, orbiting topic nodes; privacy adds incoming data, terms adds stacked pages
# =====================================================================================
SCENE_L = r"""
scene.fog = new THREE.Fog(0x0F1216, 18, 52);
scene.add(new THREE.AmbientLight(0xffffff, .5));
const key = new THREE.DirectionalLight(0xffffff, 1.05); key.position.set(-6, 8, 12); scene.add(key);
const rim = new THREE.DirectionalLight(0x7FB2FF, .55); rim.position.set(8, -4, -8); scene.add(rim);
const MODE = '__MODE__', ICON = '__ICON__', NAMES = __NAMES__;
const G = new THREE.Group(); scene.add(G);
const hGeo = (n, d) => { const g = new THREE.CylinderGeometry(n, n, n * (d || .42), 6, 1); g.rotateX(Math.PI / 2); return g; };
const mat = () => new THREE.MeshPhysicalMaterial({ color:0x1a1f27, metalness:.38, roughness:.46, clearcoat:.4, clearcoatRoughness:.45, emissive:0x000000 });
const C = new THREE.Group(); G.add(C);
const cGeo = hGeo(2, .4), cm = new THREE.Mesh(cGeo, mat()); cm.material.emissive.set(0xff4b3e); cm.material.emissiveIntensity = .05;
const ce = new THREE.LineSegments(new THREE.EdgesGeometry(cGeo), new THREE.LineBasicMaterial({ color:0xff4b3e }));
const cv = document.createElement('canvas'); cv.width = cv.height = 256; const g2 = cv.getContext('2d');
g2.translate(128, 128); g2.scale(7.2, 7.2); g2.translate(-12, -12); g2.lineWidth = 1.6; g2.lineCap = g2.lineJoin = 'round'; g2.strokeStyle = '#F2EEE6';
ICON.split('|').forEach(d => g2.stroke(new Path2D(d)));
const ct = new THREE.CanvasTexture(cv); ct.colorSpace = THREE.SRGBColorSpace;
const cf = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 2.2), new THREE.MeshBasicMaterial({ map:ct, transparent:true, toneMapped:false })); cf.position.z = .42;
C.add(cm, ce, cf); C.scale.setScalar(.0001);
const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff5a4e, transparent:true, opacity:.1, blending:THREE.AdditiveBlending, depthWrite:false })); halo.scale.setScalar(5); G.add(halo);
const scan = new THREE.Mesh(new THREE.TorusGeometry(2.9, .025, 6, 160), new THREE.MeshBasicMaterial({ color:0xff5a4e, transparent:true, opacity:0, toneMapped:false })); scan.rotation.x = Math.PI / 2 - .3; G.add(scan);
const ring = new THREE.Mesh(new THREE.TorusGeometry(4.9, .018, 6, 220), new THREE.MeshBasicMaterial({ color:0x2c333c, transparent:true, opacity:0 })); ring.rotation.x = Math.PI / 2 - .3; G.add(ring);
const nGeo = hGeo(.3);
const nodes = NAMES.map((n, i) => { const g = new THREE.Group(); const m = new THREE.Mesh(nGeo, mat()); m.material.emissive.set(i % 2 ? 0xF2A93B : 0xff4b3e); m.material.emissiveIntensity = .5;
  const tg = tag(n, i % 2 ? 'a' : 'r'); tg.position.set(0, .7, 0); g.add(m, tg); g.scale.setScalar(.0001); G.add(g); return { g, el:tg.element, a:i / NAMES.length * Math.PI * 2 }; });
let stream = null, plates = [];
if (MODE === 'privacy') {
  const NP = 220, pos = new Float32Array(NP * 3), col = new Float32Array(NP * 3), seed0 = [];
  for (let i = 0; i < NP; i++) seed0.push({ y:(rnd() - .5) * 7, z:(rnd() - .5) * 5, ph:rnd(), sp:.12 + rnd() * .1, ang:rnd() * Math.PI * 2, r:.6 + rnd() * 1.4 });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const p = new THREE.Points(g, new THREE.PointsMaterial({ size:.14, map:dot, vertexColors:true, transparent:true, opacity:0, blending:THREE.AdditiveBlending, depthWrite:false })); G.add(p);
  const R = new THREE.Color(0xff5a4e), W = new THREE.Color(0xC9D2DC), tmp = new THREE.Color();
  stream = t => { p.material.opacity = ease((t - 1) / 1);
    seed0.forEach((s, i) => { const u = (t * s.sp + s.ph) % 1; let x, y, z;
      if (u < .62) { const k = u / .62; x = -13 + k * 13 * .78; y = s.y * (1 - k * .8); z = s.z * (1 - k * .8); }
      else { const k = (u - .62) / .38, a = s.ang + k * 6; x = Math.cos(a) * s.r * (1 - k * .3); y = Math.sin(a) * s.r * (1 - k * .3); z = .6 + k * .2; }
      pos.set([x, y, z], i * 3); tmp.copy(R).lerp(W, ease((u - .5) / .14)); col.set([tmp.r, tmp.g, tmp.b], i * 3); });
    g.attributes.position.needsUpdate = true; g.attributes.color.needsUpdate = true; };
} else {
  const mk = () => { const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'); x.fillStyle = 'rgba(174,181,191,.35)';
    [[70, 110], [92, 150], [114, 130], [136, 150], [158, 96], [180, 140]].forEach(([y, w]) => x.fillRect(128 - w / 2, y, w, 7)); x.fillStyle = 'rgba(255,90,78,.7)'; x.fillRect(128 - 50, 44, 100, 9);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const tex = mk(), pGeo = hGeo(1.7, .08);
  for (let i = 0; i < 3; i++) { const g = new THREE.Group(); const m = new THREE.Mesh(pGeo, mat()); const e = new THREE.LineSegments(new THREE.EdgesGeometry(pGeo), new THREE.LineBasicMaterial({ color:0x55606e, transparent:true, opacity:.8 }));
    const f = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 2.2), new THREE.MeshBasicMaterial({ map:tex, transparent:true, toneMapped:false })); f.position.z = .08;
    g.add(m, e, f); g.scale.setScalar(.0001); G.add(g); plates.push({ g, e }); }
}
const dust = new THREE.Points((() => { const g = new THREE.BufferGeometry(), p = []; for (let i = 0; i < 420; i++) p.push((rnd() - .5) * 40, (rnd() - .5) * 26, -4 - rnd() * 14); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return g; })(),
  new THREE.PointsMaterial({ color:0x6b7684, size:.05, transparent:true, opacity:.7 })); scene.add(dust);
let base = { cz:17 };
const layout = (w, h) => {
  __MOB__
  else base = { cz:17, x:w < 1200 ? 5.2 : 5.8, y:0, s:w < 1200 ? .72 : .82 };
  G.scale.setScalar(base.s); };
const red = new THREE.Color(0xff4b3e), gray = new THREE.Color(0x55606e);
const tick = t => {
  C.scale.setScalar(Math.max(ease((t - .2) / 1), .0001)); C.rotation.set(Math.sin(t * .5) * .06, Math.sin(t * .4) * .18, 0); C.position.y = Math.sin(t * .8) * .1;
  halo.material.opacity = .1 + Math.sin(t * 1.6) * .03;
  const sp = (t * .35) % 1; scan.position.y = -2.6 + sp * 5.2; scan.material.opacity = ease((t - 1.2) / .6) * Math.sin(sp * Math.PI) * .9;
  ring.material.opacity = ease((t - 1.4) / .8) * .9;
  nodes.forEach((n, i) => { const a = n.a + t * .18; n.g.position.set(Math.cos(a) * 4.9, -Math.sin(a) * 4.9 * Math.sin(.3), Math.sin(a) * 4.9 * Math.cos(.3));
    n.g.scale.setScalar(Math.max(ease((t - 1.6 - i * .15) / .6), .0001)); n.g.lookAt(camera.position); n.el.classList.toggle('on', t > 1.9 + i * .15 && n.g.position.z > -2); });
  if (stream) stream(t);
  plates.forEach((p, i) => { const k = ease((t - .5 - i * .15) / .9); p.g.scale.setScalar(Math.max(k, .0001));
    p.g.position.set(-.9 - i * .75 + Math.sin(t * .6 + i) * .06, .7 + i * .55 + Math.sin(t * .7 + i) * .08, -1 - i * 1); p.g.rotation.copy(C.rotation);
    const hit = Math.abs(scan.position.y - p.g.position.y) < .5 && scan.material.opacity > .2; p.e.material.color.copy(hit ? red : gray); });
  dust.rotation.y = Math.sin(t * .05) * .08;
  G.position.set(base.x, base.y, 0); G.rotation.set(.12 - sy * .15, sx * .35, 0);
  camera.position.set(sx * 1.6, -sy * .9, base.cz); camera.lookAt(base.x * .35, 0, 0);
};
"""
CANVAS_ICON = {'lock': 'M5 12.5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2z|M8 10.5V8a4 4 0 0 1 8 0v2.5|M12 14.5v2.5',
               'doc': 'M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z|M14 3v5h5|M9 13h6|M9 17h4'}
CSS_HERO = TAG_G + """
.P{min-height:min(82svh,820px)}
.P-shade{background:linear-gradient(90deg,#0F1216 0%,rgba(15,18,22,.92) 34%,rgba(15,18,22,.28) 56%,transparent 68%),linear-gradient(0deg,#0F1216 0,transparent 18%)}
.P-txt{max-width:640px}
.P-ic{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P-meta{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}
.P-meta span{display:inline-flex;align-items:center;gap:8px;height:36px;padding:0 14px;border-radius:999px;background:rgba(21,25,31,.8);border:1px solid rgba(255,255,255,.12);backdrop-filter:blur(6px);font:500 12.5px "Roboto Mono",monospace;color:#C9C4BA}
.P-meta .P-ic{width:15px;height:15px;color:#FF5A4E}
@media (max-width:860px){.P-shade{background:linear-gradient(180deg,#0F1216 0%,rgba(15,18,22,.95) 64%,rgba(15,18,22,.2) 72%,transparent 78%)}.P{padding-bottom:400px!important}
.P-meta span{height:32px;font-size:11.5px;padding:0 12px}}
"""
def hero_txt(kick, lines, lead, sid, mins):
    return (f'<div class="P-txt"><span class="P-kick">{kick}</span>' + ns12['h1'](lines) + f'<p class="P-lead P-fade">{lead}</p>'
      f'<div class="P-meta P-fade"><span>{ic("pen")}Last updated {UPDATED}</span><span>{ic("clock")}About {mins} min read</span></div>'
      f'<div class="P-btns P-fade"><a class="P-cta" href="#{sid}-summary">Read the summary <i>{ARROW}</i></a>'
      f'<a class="P-ghost" href="mailto:{EMAIL}"><svg viewBox="0 0 24 24" aria-hidden="true">{I["mail"]}</svg>Ask a question</a></div></div>')

# =====================================================================================
# At a glance
# =====================================================================================
def glance(key, sid, title):
    tiles, b1, b2 = GLANCE[key]
    return (f'<div class="P-in"><div class="P-top P-up"><div><span class="P-kick">At a glance</span><h2 id="P-title">The short <span class="P-o">version.</span></h2></div>'
      f'<p class="P-lead">The key points of our {title}. The full text below is what applies, so please read it too.</p></div>'
      '<div class="P-tiles">' + ''.join(
        f'<a class="P-t P-up" style="--d:{.08 + i * .06:.2f}s" href="#{sid}-{n}"><span class="P-ti">{ic(k)}</span><b>{h}</b><p>{d}</p><span class="P-sec">Section {n:02d} {ARROW}</span></a>'
        for i, (k, h, d, n) in enumerate(tiles)) + '</div>'
      f'<div class="P-ban P-up"><span class="P-bi">{ic("shield")}</span><p><b>{b1}</b> {b2}</p></div></div>')
CSS_GLANCE = """
.P-top{display:flex;align-items:flex-end;justify-content:space-between;gap:20px 48px;flex-wrap:wrap}.P-top .P-lead{max-width:28em}
.P-tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:clamp(36px,4vw,56px)}
.P .P-t{position:relative;display:flex;flex-direction:column;padding:26px 24px 22px;border-radius:24px;background:#14191F;border:1px solid rgba(255,255,255,.08);color:#F2EEE6!important;overflow:hidden;transition:border-color .3s,transform .45s cubic-bezier(.2,.7,.2,1)}
.P .P-t::after{content:"";position:absolute;right:-50px;bottom:-60px;width:150px;height:166px;clip-path:""" + HEX + """;background:radial-gradient(circle,rgba(210,51,42,.3),transparent 70%);opacity:0;transition:opacity .4s}
.P .P-t:hover{border-color:rgba(255,90,78,.45);transform:translateY(-5px)}.P .P-t:hover::after{opacity:1}
.P-ti{display:grid;place-items:center;width:50px;height:56px;margin-bottom:20px;clip-path:""" + HEX + """;background:#1F262E}
.P-ic{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P-ti .P-ic{width:23px;height:23px;color:#FF5A4E}
.P-t b{font-size:20px;font-weight:800;letter-spacing:-.025em}.P-t p{flex:1;margin-top:8px!important;font-size:15px;line-height:1.55;color:#B4AFA5}
.P-sec{display:inline-flex;align-items:center;gap:8px;margin-top:18px;font:500 12px "Roboto Mono",monospace;color:#8F8A81;transition:color .3s}
.P-sec svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:transform .3s}
.P-t:hover .P-sec{color:#FF8A80}.P-t:hover .P-sec svg{transform:translateX(4px)}
.P-ban{display:flex;align-items:center;gap:18px;margin-top:16px;padding:22px 26px;border-radius:24px;background:linear-gradient(110deg,rgba(63,203,126,.16),rgba(255,255,255,.02) 60%);border:1px solid rgba(63,203,126,.3)}
.P-bi{flex:none;display:grid;place-items:center;width:50px;height:56px;clip-path:""" + HEX + """;background:#3FCB7E;color:#0F1216}.P-bi .P-ic{width:24px;height:24px;stroke-width:2.2}
.P-ban p{font-size:17px;line-height:1.5;color:#C9C4BA}.P-ban b{color:#F2EEE6}
@media (max-width:1000px){.P-tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.P-tiles{grid-template-columns:1fr;gap:12px}.P .P-t{display:grid;grid-template-columns:50px minmax(0,1fr);column-gap:16px;padding:20px 18px}.P-ti{grid-row:span 3;margin:0}
.P-sec{margin-top:10px}.P-t b{font-size:18px}.P-ban{align-items:flex-start;padding:18px}.P-ban p{font-size:15.5px}}
"""

# =====================================================================================
# Full document
# =====================================================================================
def doc(items, sid, title):
    toc = ''.join(f'<li><a href="#{sid}-{i + 1}" data-i="{i}"><em>{i + 1:02d}</em><span>{h}</span></a></li>' for i, (h, _) in enumerate(items))
    body = ''.join(f'<section class="P-s" id="{sid}-{i + 1}" aria-labelledby="{sid}-h{i + 1}"><h3 id="{sid}-h{i + 1}"><em>{i + 1:02d}</em>{h}</h3>{b}</section>' for i, (h, b) in enumerate(items))
    return ('<div class="P-in"><div class="P-g">'
      f'<aside class="P-nav" aria-label="On this page"><button class="P-nb" type="button" aria-expanded="false">{ic("filter")}<span><small>On this page</small><b class="P-cur">{items[0][0]}</b></span><i aria-hidden="true"></i></button>'
      f'<div class="P-np"><div class="P-pr"><span>Reading progress</span><b class="P-pct">0%</b></div><div class="P-bar"><i></i></div><ol class="P-toc">{toc}</ol>'
      f'<a class="P-ask" href="mailto:{EMAIL}">{ic("mail")}Questions? {EMAIL}</a></div></aside>'
      f'<article class="P-doc"><header class="P-dh P-up"><span class="P-kick">Full {title}</span><h2 id="P-title">{title[0].upper() + title[1:]}</h2>'
      f'<p class="P-upd">Last updated {UPDATED} &middot; {CO}</p></header>{body}</article></div></div>')
CSS_DOC = BTN_RESET + """
.P{overflow:clip;background:#0F1216}
.P-ic{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P-g{display:grid;grid-template-columns:290px minmax(0,780px);justify-content:space-between;gap:56px;align-items:start}
.P-nav{position:sticky;top:140px}
.P .P-nb{display:none}
.P-np{padding:22px;border-radius:24px;background:#14191F;border:1px solid rgba(255,255,255,.08)}
.P-pr{display:flex;justify-content:space-between;font:500 12px "Roboto Mono",monospace;color:#8F8A81}.P-pr b{color:#F2EEE6;font-weight:500}
.P-bar{height:4px;margin:10px 0 16px;border-radius:4px;background:rgba(255,255,255,.08);overflow:hidden}.P-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#FF5A4E,#F2A93B);border-radius:4px}
.P .P-toc{list-style:none;margin:0;padding:0;display:grid;gap:2px;max-height:calc(100vh - 360px);overflow:auto;scrollbar-width:thin;scrollbar-color:#2a3038 transparent}
.P .P-toc a{display:flex;gap:12px;padding:8px 10px;border-radius:10px;font-size:14px;font-weight:600;line-height:1.35;color:#9A958B;transition:background-color .25s,color .25s}
.P-toc em{flex:none;font:500 11.5px "Roboto Mono",monospace;font-style:normal;color:#5E646C;padding-top:2px}
.P .P-toc a:hover{color:#F2EEE6;background:rgba(255,255,255,.04)}
.P .P-toc a.on{color:#fff;background:rgba(210,51,42,.14);box-shadow:inset 3px 0 0 #FF5A4E}.P-toc a.on em{color:#FF8A80}
.P .P-ask{display:flex;align-items:center;gap:10px;margin-top:16px;padding-top:16px;border-top:1px solid rgba(255,255,255,.08);font-size:13.5px;font-weight:700;color:#D9D4CB!important;overflow-wrap:anywhere}
.P-ask .P-ic{flex:none;width:16px;height:16px;color:#FF5A4E}.P .P-ask:hover{color:#FF8A80!important}
.P-dh{padding-bottom:28px}.P-dh h2{font-size:clamp(36px,3.6vw,52px)}
.P-upd{margin-top:14px!important;font:500 12.5px "Roboto Mono",monospace;color:#8F8A81}
.P-s{padding:34px 0;border-top:1px solid rgba(255,255,255,.08);scroll-margin-top:140px}
.P-s h3{display:flex;align-items:center;gap:14px;margin-bottom:16px!important;font-size:25px}
.P-s h3 em{flex:none;display:grid;place-items:center;width:40px;height:44px;clip-path:""" + HEX + """;background:#1C2229;font:500 13px "Roboto Mono",monospace;font-style:normal;color:#FF5A4E}
.P-s p{font-size:17px;line-height:1.75;color:#C9C4BA;max-width:44em}.P-s p+p{margin-top:14px!important}
.P-s p a,.P-s li a{color:#FF8A80!important;text-decoration:underline!important;text-underline-offset:3px}
.P-s b{color:#F2EEE6}
.P .P-ul{display:grid;gap:10px;margin:14px 0 16px}
.P .P-ul li{position:relative;padding-left:26px;font-size:16.5px;line-height:1.7;color:#C9C4BA}
.P .P-ul li::before{content:"";position:absolute;left:4px;top:.72em;width:9px;height:10px;clip-path:""" + HEX + """;background:#FF5A4E}
.P-call{display:flex;gap:14px;align-items:flex-start;margin-top:18px;padding:16px 18px;border-radius:16px;background:rgba(242,169,59,.08);border:1px solid rgba(242,169,59,.3)}
.P-call>.P-ic{flex:none;width:22px;height:22px;color:#F2A93B;margin-top:2px}
.P-call p{font-size:15.5px;line-height:1.6}
.P-call.g{background:rgba(63,203,126,.08);border-color:rgba(63,203,126,.3)}.P-call.g>.P-ic{color:#3FCB7E;stroke-width:2.4}
.P-call.r{background:rgba(210,51,42,.1);border-color:rgba(255,90,78,.35)}.P-call.r>.P-ic{color:#FF5A4E}
.P-card{display:grid;gap:4px;margin-top:16px;padding:22px 24px;border-radius:20px;background:linear-gradient(150deg,#D2332A,#A3211B);color:#fff}
.P-card>b{font-size:18px;color:#fff!important;margin-bottom:8px}
.P .P-card a,.P-card span{display:flex;align-items:center;gap:10px;padding:5px 0;font-weight:700;font-size:16px;color:#fff!important;text-decoration:none!important;overflow-wrap:anywhere}
.P-card .P-ic{flex:none;width:18px;height:18px}.P .P-card a:hover{text-decoration:underline!important}
@media (max-width:1000px){.P-g{grid-template-columns:1fr;gap:12px}
.P-nav{top:64px;z-index:5;margin:0 -16px;padding:10px 16px;background:rgba(15,18,22,.95);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid rgba(255,255,255,.06)}
.P .P-nb{display:flex;align-items:center;gap:12px;width:100%;height:52px;padding:0 14px;border-radius:14px;background:#14191F;border:1px solid rgba(255,255,255,.1)}
.P-nb>.P-ic{flex:none;width:18px;height:18px;color:#FF5A4E}
.P-nb span{flex:1;min-width:0;text-align:left}.P-nb small{display:block;font:500 10.5px "Roboto Mono",monospace;color:#8F8A81}
.P-nb b{display:block;font-size:14.5px;font-weight:700;color:#F2EEE6;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.P-nb i{flex:none;width:10px;height:10px;border-right:2px solid #D9D4CB;border-bottom:2px solid #D9D4CB;transform:rotate(45deg) translateY(-3px);transition:transform .3s}
.P.open .P-nb i{transform:rotate(-135deg)}
.P-np{display:none;margin-top:8px;padding:16px;max-height:60vh;overflow:auto}.P.open .P-np{display:block}
.P .P-toc{max-height:none}.P-dh{padding-top:20px}}
@media (max-width:860px){.P-s{padding:28px 0;scroll-margin-top:150px}.P-s h3{font-size:21px;gap:12px}.P-s h3 em{width:34px;height:38px;font-size:12px}
.P-s p{font-size:16px}.P .P-ul li{font-size:15.5px}.P-card{padding:18px}}
"""
JS_DOC = REVEAL + """
const secs = [...root.querySelectorAll('.P-s')], links = [...root.querySelectorAll('.P-toc a')], cur = root.querySelector('.P-cur'), bar = root.querySelector('.P-bar i'), pct = root.querySelector('.P-pct');
const nb = root.querySelector('.P-nb'), docEl = root.querySelector('.P-doc');
let act = -1;
const setAct = i => { if (i === act) return; act = i; links.forEach((a, k) => a.classList.toggle('on', k === i)); cur.textContent = secs[i].querySelector('h3').textContent.replace(/^\\d+/, '');
  const l = links[i]; const box = l.closest('.P-toc'); if (innerWidth > 1000 && box.scrollHeight > box.clientHeight) box.scrollTop = l.offsetTop - box.clientHeight / 2; };
const onScroll = () => { const y = innerHeight * .3; let i = 0; secs.forEach((s, k) => { if (s.getBoundingClientRect().top < y) i = k; }); setAct(i);
  const r = docEl.getBoundingClientRect(), p = Math.min(Math.max((innerHeight * .5 - r.top) / r.height, 0), 1); bar.style.width = (p * 100).toFixed(1) + '%'; pct.textContent = Math.round(p * 100) + '%'; };
addEventListener('scroll', onScroll, { passive:true }); addEventListener('resize', onScroll); onScroll();
const open = o => { root.classList.toggle('open', o); nb.setAttribute('aria-expanded', o); };
nb.addEventListener('click', () => open(!root.classList.contains('open')));
links.forEach(a => a.addEventListener('click', () => open(false)));
"""

# =====================================================================================
for key, P3, items, title, kick, lines, lead, mins, icon, names, sid in [
    ('privacy', 'v', PRIVACY, 'privacy policy', 'Privacy policy', ['Your data.', '<span class="P-r">Handled</span>', '<span class="P-o">with care.</span>'],
     'How Premier Consulting &amp; Risk Management Group collects, uses and protects your personal information when you visit pcrmg.llc or work with us.', 9, 'lock',
     ['Case details', 'Contact info', 'Wallet addresses', 'Documents'], 'privacy'),
    ('terms', 'w', TERMS, 'terms and conditions', 'Terms and conditions', ['The terms.', '<span class="P-r">In plain</span>', '<span class="P-o">English.</span>'],
     'The rules for using pcrmg.llc and working with Premier Consulting &amp; Risk Management Group. Please read them before you submit a case.', 10, 'doc',
     ['No guarantees', 'Written quote', 'Confidential', 'California law'], 'terms')]:
    scene = SCENE_L.replace('__MODE__', key).replace('__ICON__', CANVAS_ICON[icon]).replace('__NAMES__', json.dumps(names)).replace('__MOB__', mob(above=215, px=128, rad=5.2, smax=.62))
    hero(ns12, HERE, P3 + 'a', f'{sid}-hero', hero_txt(kick, lines, lead, sid, mins), CSS_HERO, scene, bs='.42', bt='.4')
    page(P3 + 'b', glance(key, sid, title), CSS_GLANCE, REVEAL, f'{sid}-summary')
    page(P3 + 'c', doc(items, sid, title), CSS_DOC, JS_DOC, f'{sid}-full')
    ship(HERE, [(P3 + 'a', 'hero'), (P3 + 'b', 'summary'), (P3 + 'c', 'full')], f'pcrmg-{key}')
print('ok')
