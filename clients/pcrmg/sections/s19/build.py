# FAQ page: qa hero (three.js topic constellation + search), qb FAQ hub (search, topics, accordions, JSON-LD),
# qc myth vs fact flip cards, qd scam-or-legit quiz, qe how to read a transaction + glossary, qf CTA (s9 c)
import pathlib, json, re, html as H
HERE = pathlib.Path(__file__).parent
SEC = HERE.parent
ns12 = {'__file__': str(HERE / 'build.py')}
s12 = (SEC / 's12' / 'build.py').read_text(); exec(s12[:s12.index("page('xa'")], ns12)
ns14 = {'__file__': str(HERE / 'build.py')}
s14 = (SEC / 's14' / 'build.py').read_text(); exec(s14[:s14.index("page('ra'")], ns14)
BASE, REVEAL, page, HEX, ARROW = ns14['BASE'], ns14['REVEAL'], ns14['page'], ns14['HEX'], ns14['ARROW']
SITE = 'https://pcrmg.llc'
CONTACT = SITE + '/contact-crypto-scam-recovery/'
PROCESS = SITE + '/crypto-fraud-recovery-process/'
SERVICES = SITE + '/cryptocurrency-scam-recovery-services/'
ABOUT = SITE + '/about-crypto-recovery-company/'
PRIVACY = SITE + '/privacy-policy/'
BBB = 'https://www.bbb.org/us/ca/los-angeles/profile/investigator/premier-consulting-risk-management-group-llc-1216-1083734'
P1, T1, P2, T2, EMAIL = '+1 (352) 219-5364', 'tel:+13522195364', '+1 (934) 201-3499', 'tel:+19342013499', 'support@pcrmg.llc'
BTN_RESET = '.P button{all:unset;box-sizing:border-box;cursor:pointer}\n.P button:focus-visible,.P input:focus-visible{outline:3px solid #fff;outline-offset:3px}\n'
def A(href, text, ext=False): return f'<a href="{href}"' + (' target="_blank" rel="noopener"' if ext else '') + f'>{text}</a>'

# =====================================================================================
# The questions
# =====================================================================================
TOPICS = [
 ('start', 'Getting started', 'Start', '<path d="M5 12h14M13 6l6 6-6 6"/>'),
 ('trace', 'Crypto tracing', 'Tracing', '<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M7 7l3.8 9M17 7l-3.8 9M7.2 6h9.6"/>'),
 ('report', 'Reports and evidence', 'Reports', '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>'),
 ('recover', 'Recovery and outcomes', 'Outcomes', '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/>'),
 ('cost', 'Cost and process', 'Process', '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3 10h18M7 15h4"/>'),
 ('safety', 'Safety and trust', 'Safety', '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>'),
 ('about', 'About PCRMG', 'About us', '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.01"/>'),
]
FAQ = [
 ('start', 'What should I do first if I have been scammed?',
  f'Stop sending money, even if you are asked for a fee to release your funds. Save every wallet address, transaction ID, screenshot and message. Then report the crime at {A("https://www.ic3.gov", "ic3.gov", True)} and to your local police, and tell the exchange you sent the funds from.'),
 ('start', 'How do I submit my case?',
  f'Use the form on our {A(CONTACT, "contact page")}, email {A("mailto:" + EMAIL, EMAIL)} or call {A(T1, P1)} or {A(T2, P2)}. Tell us what happened and send whatever evidence you have.'),
 ('start', 'What happens after I submit my case?',
  'An investigator reviews what you sent and explains what can be traced, what it will cost and what to expect. You get a written quote before any work begins.'),
 ('start', 'What information do you need from me?',
  'Wallet addresses, transaction IDs, the dates and amounts you sent, and any chats or emails with the scammer. If you are missing something, send what you have and we will tell you what else would help.'),
 ('start', 'Can you help if the scam happened months or years ago?',
  'Often, yes. Blockchain records are permanent, so older transactions can still be traced. The funds may have moved further since, and your case review will show where they went.'),
 ('trace', 'What is crypto tracing?',
  'Following stolen funds on the blockchain, transfer by transfer, from your wallet to wherever they ended up. Every step is recorded with addresses, dates and amounts so others can check it.'),
 ('trace', 'Which coins and blockchains can you trace?',
  'Most cases involve Bitcoin, Ethereum and stablecoins such as USDT on Ethereum or Tron. Tell us which coins and networks were used and we confirm what we can trace before any work begins.'),
 ('trace', 'Can you trace USDT and other stablecoins?',
  'Yes. Stablecoin transfers are recorded on public blockchains like any other token. The companies that issue some stablecoins have frozen tokens in the past, usually after a request from law enforcement.'),
 ('trace', 'Can you trace funds that went through a mixer or a bridge?',
  'Mixers and bridges make tracing harder, but not always impossible. We follow what the blockchain shows, and the report says clearly where the trail becomes uncertain.'),
 ('trace', 'Can you find out who the scammer is?',
  'A wallet address is not a name. If funds reach an exchange that verifies its users, that exchange holds identity records that law enforcement can request. We document where the funds went so the right authority can ask.'),
 ('trace', 'How long does tracing take?',
  'It depends on how many transactions, coins and blockchains are involved. After we review your case, we give you an estimated timeline together with the written quote.'),
 ('report', 'What is in the forensic report?',
  'A summary of your case, a map of how the funds moved, every transaction we traced with dates and amounts, the services and exchanges that received funds, and the evidence behind each finding.'),
 ('report', 'Who can I give the report to?',
  'Police, the FBI through IC3, the exchanges that received your funds, your attorney and, where relevant, your bank. We explain where to send it and what to say.'),
 ('report', 'Will the police accept your report?',
  'We cannot promise how any agency will act. Our reports list every transaction so investigators can check the findings for themselves.'),
 ('report', 'Do I still need to report to IC3 and the police?',
  f'Yes. File at {A("https://www.ic3.gov", "ic3.gov", True)} and with your local police as soon as you can. Our report supports those complaints; it does not replace them.'),
 ('report', 'Can the report be used in court?',
  'It can support a civil claim or a criminal case. Whether it is used is up to your attorney, the prosecutor and the court. We answer follow-up questions about our findings.'),
 ('recover', 'Can you guarantee I will get my money back?',
  'No, and no honest investigator can. Decisions to freeze or return funds belong to exchanges, courts and law enforcement. We give them the evidence they need and tell you honestly what your trace shows.'),
 ('recover', 'Can an exchange freeze the stolen funds?',
  'Sometimes. Exchanges usually act on requests from law enforcement or on court orders. Our report shows where the funds went; the decision belongs to the exchange and the authorities.'),
 ('recover', 'How does money actually come back to victims?',
  'Usually through an exchange returning frozen funds after a legal process, a court order in a civil case, or a seizure by law enforcement. It can take a long time and is never certain.'),
 ('recover', 'What if the funds were already cashed out?',
  'Getting the money back directly becomes unlikely. The report still supports your police and IC3 complaints and any civil claim your attorney brings.'),
 ('recover', 'Can you hack the scammer or reverse the transaction?',
  'No. Blockchain transactions cannot be reversed, and anyone who offers to hack a scammer for you is very likely running a scam themselves.'),
 ('cost', 'How much does a case cost?',
  'Every case is different. After reviewing your information, we give you a clear written quote before any work begins, so you know the cost up front.'),
 ('cost', 'What are the steps of the process?',
  f'Secure your accounts, preserve the evidence, report the crime, then we trace the funds, identify where they landed and deliver the report. See the full {A(PROCESS, "recovery process")}.'),
 ('cost', 'Will you contact the scammer?',
  'No. We work from blockchain data and the evidence you give us. Contacting the scammer can alert them, speed up the movement of funds and put you at risk.'),
 ('cost', 'Do you need access to my wallet or accounts?',
  'No. We never need your seed phrase, private keys or passwords. Public wallet addresses and transaction IDs are enough to trace funds.'),
 ('safety', 'How do I know you are not a recovery scam?',
  f'Check us independently. Our {A(BBB, "BBB profile", True)} shows accreditation since 2019 with an A+ rating. We never guarantee recovery, never ask for a fee to release funds and never ask for your seed phrase.'),
 ('safety', 'What are the warning signs of a recovery scam?',
  'Guaranteed results, fees or taxes to release your funds, requests for your seed phrase or remote access, pressure to pay quickly, and messages that claim to come from the FBI or another agency.'),
 ('safety', 'Someone contacted me offering to recover my crypto. Is it real?',
  'Be very careful. Unsolicited offers, especially ones that guarantee recovery or claim to be from a government agency, are a common follow-up scam aimed at people who were already scammed.'),
 ('safety', 'Are you part of the FBI or the police?',
  'No. We are a private investigations firm. We help you report to the authorities and give them evidence, but we do not act on their behalf.'),
 ('safety', 'What do you do with my information?',
  f'We use it to review and work on your case. Read our {A(PRIVACY, "privacy policy")} for the details.'),
 ('about', 'Who is Premier Consulting &amp; Risk Management Group?',
  f'A Los Angeles investigations firm in business since 2019, BBB accredited with an A+ rating. Read more {A(ABOUT, "about us")}.'),
 ('about', 'What other services do you offer?',
  f'Private investigations, background checks, risk management and threat and fraud assessments for individuals and businesses. See {A(SERVICES, "our services")}.'),
 ('about', 'Where are you located and how do I reach you?',
  f'Our office is in Los Angeles, CA 90045-6726. Call {A(T1, P1)} or {A(T2, P2)}, or email {A("mailto:" + EMAIL, EMAIL)}.'),
]
def slug(q): return 'faq-' + re.sub(r'[^a-z0-9]+', '-', H.unescape(q).lower()).strip('-')[:60]
COUNT = {k: sum(1 for c, _, _ in FAQ if c == k) for k, *_ in TOPICS}
SEARCH_I = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
I_PH = '<path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'
I_ML = '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>'
def ic(p, cls='P-ic'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'

# =====================================================================================
# QA: hero, topic constellation + search
# =====================================================================================
SCENE_Q = r"""
scene.fog = new THREE.Fog(0x0F1216, 20, 54);
scene.add(new THREE.AmbientLight(0xffffff, .5));
const key = new THREE.DirectionalLight(0xffffff, 1.05); key.position.set(-6, 8, 12); scene.add(key);
const rim = new THREE.DirectionalLight(0x7FB2FF, .55); rim.position.set(8, -4, -8); scene.add(rim);
const G = new THREE.Group(); scene.add(G);
const NAMES = __NAMES__, N = NAMES.length;
const mkTex = (draw) => { const c = document.createElement('canvas'); c.width = c.height = 256; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  const r = { g:c.getContext('2d'), t, draw:(...a) => { r.g.clearRect(0, 0, 256, 256); draw(r.g, ...a); t.needsUpdate = true; } }; return r; };
const hGeo = n => { const g = new THREE.CylinderGeometry(n, n, n * .42, 6, 1); g.rotateX(Math.PI / 2); return g; };
const mat = () => new THREE.MeshPhysicalMaterial({ color:0x1a1f27, metalness:.35, roughness:.5, clearcoat:.35, clearcoatRoughness:.5, emissive:0x000000 });
// centre "?"
const cGeo = hGeo(1.45);
const centre = new THREE.Group(); G.add(centre);
const cm = new THREE.Mesh(cGeo, mat()); cm.material.emissive.set(0xff4b3e); cm.material.emissiveIntensity = .12;
const ce = new THREE.LineSegments(new THREE.EdgesGeometry(cGeo), new THREE.LineBasicMaterial({ color:0xff4b3e }));
const qT = mkTex(g => { g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '800 190px Manrope, sans-serif'; g.fillStyle = '#F2EEE6'; g.fillText('?', 128, 140); });
const qf = new THREE.Mesh(new THREE.PlaneGeometry(2.1, 2.1), new THREE.MeshBasicMaterial({ map:qT.t, transparent:true, toneMapped:false })); qf.position.z = .32;
centre.add(cm, ce, qf);
const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff5a4e, transparent:true, opacity:.3, blending:THREE.AdditiveBlending, depthWrite:false })); halo.scale.setScalar(4.8); G.add(halo);
const orbitR = new THREE.Mesh(new THREE.TorusGeometry(4.7, .02, 6, 220), new THREE.MeshBasicMaterial({ color:0x2c333c })); orbitR.rotation.x = Math.PI / 2; G.add(orbitR);
// topic nodes
const nGeo = hGeo(.95), nE = new THREE.EdgesGeometry(nGeo);
const nodes = NAMES.map((n, i) => { const g = new THREE.Group(); const m = new THREE.Mesh(nGeo, mat()); const e = new THREE.LineSegments(nE, new THREE.LineBasicMaterial({ color:0x55606e, transparent:true, opacity:.8 }));
  const tx = mkTex((c, on) => { c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = '800 46px Manrope, sans-serif'; c.fillStyle = on ? '#F2EEE6' : '#AEB5BF'; c.fillText(n, 128, 128); });
  tx.draw(false); const f = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.5), new THREE.MeshBasicMaterial({ map:tx.t, transparent:true, toneMapped:false })); f.position.z = .21;
  g.add(m, e, f); g.scale.setScalar(.0001); G.add(g);
  const geo = new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(), new THREE.Vector3()]); const ln = new THREE.Line(geo, new THREE.LineBasicMaterial({ color:0x3a424d, transparent:true, opacity:.8 })); G.add(ln);
  const pu = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff5a4e, transparent:true, opacity:.9, blending:THREE.AdditiveBlending, depthWrite:false })); pu.scale.setScalar(.55); G.add(pu);
  return { g, m, e, tx, ln, pu, on:false, ph:i / N }; });
document.fonts && document.fonts.ready.then(() => { qT.draw(); nodes.forEach(n => n.tx.draw(n.on)); });
const dust = new THREE.Points((() => { const g = new THREE.BufferGeometry(), p = []; for (let i = 0; i < 420; i++) p.push((rnd() - .5) * 40, (rnd() - .5) * 26, -4 - rnd() * 14); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return g; })(),
  new THREE.PointsMaterial({ color:0x6b7684, size:.05, transparent:true, opacity:.7 })); scene.add(dust);
const chips = [...root.querySelectorAll('.P-tp')]; let hover = -1;
chips.forEach((c, i) => { c.addEventListener('pointerenter', () => hover = i); c.addEventListener('focus', () => hover = i); c.addEventListener('pointerleave', () => hover = -1); c.addEventListener('blur', () => hover = -1); });
const red = new THREE.Color(0xff4b3e), gray = new THREE.Color(0x55606e), lg = new THREE.Color(0x3a424d);
let base = { cz:17 };
const layout = (w, h) => {
  if (w < 861) { const cz = 18, upp = 2 * cz * Math.tan(19 * Math.PI / 180) / h; base = { cz, x:0, y:(h / 2 - (h - 230)) * upp, s:Math.min(.6, 170 * upp / 6.4) }; }
  else base = { cz:17, x:w < 1200 ? 5.4 : 6, y:.1, s:w < 1200 ? .68 : .78 };
  G.scale.setScalar(base.s); };
const P0 = new THREE.Vector3(), P1 = new THREE.Vector3();
const tick = t => {
  const auto = t < 1.4 ? -1 : Math.floor((t - 1.4) / 2.1) % N, act = hover >= 0 ? hover : auto;
  const rot = t * .12;
  nodes.forEach((n, i) => { const k = ease((t - .3 - i * .08) / .8); const a = rot + i / N * Math.PI * 2;
    n.g.position.set(Math.cos(a) * 4.7, Math.sin(a * 2 + i) * .4, Math.sin(a) * 4.7);
    n.g.scale.setScalar(Math.max(k, .0001) * (i === act ? 1.12 : 1)); n.g.lookAt(camera.position);
    const on = i === act; if (n.on !== on) { n.on = on; n.tx.draw(on); }
    n.e.material.color.copy(on ? red : gray); n.m.material.emissive.copy(on ? red : new THREE.Color(0)).multiplyScalar(on ? .16 : 0);
    const pos = n.ln.geometry.attributes.position; pos.setXYZ(0, 0, 0, 0); pos.setXYZ(1, n.g.position.x, n.g.position.y, n.g.position.z); pos.needsUpdate = true;
    n.ln.material.color.copy(on ? red : lg);
    const u = ((t * .45 + n.ph) % 1); n.pu.position.copy(n.g.position).multiplyScalar(on ? 1 - u : u); n.pu.material.opacity = on ? .95 : .35;
    if (chips[i]) chips[i].classList.toggle('on', on); });
  centre.lookAt(camera.position); centre.position.y = Math.sin(t * .9) * .12; halo.material.opacity = .2 + Math.sin(t * 1.8) * .05;
  dust.rotation.y = Math.sin(t * .05) * .08;
  G.position.set(base.x, base.y, 0); G.rotation.set(.55 - sy * .15, sx * .35, 0);
  camera.position.set(sx * 1.6, -sy * .9, base.cz); camera.lookAt(base.x * .35, 0, 0);
};
""".replace('__NAMES__', json.dumps([t[2] for t in TOPICS]))
LEAD_QA = ('Everything people ask us about crypto tracing, forensic reports, cost and safety, in plain English. '
           'Search for your question or pick a topic below.')
TXT_QA = (f'<div class="P-txt"><span class="P-kick">FAQ</span>'
  + ns12['h1'](['Questions.', '<span class="P-r">Answered</span>', '<span class="P-o">honestly.</span>'])
  + f'<p class="P-lead P-fade">{LEAD_QA}</p>'
  f'<form class="P-srch P-fade" role="search" action="#faq-hub"><label class="P-sl" for="P-sq">{SEARCH_I}<span class="P-vh">Search the FAQ</span></label>'
  f'<input id="P-sq" type="search" name="q" placeholder="Try &ldquo;mixer&rdquo; or &ldquo;cost&rdquo;" autocomplete="off"><button type="submit">Search <i>{ARROW}</i></button></form>'
  '<div class="P-tps P-fade" aria-label="Browse by topic">' + ''.join(
      f'<button class="P-tp" type="button" data-c="{k}">{ic(p)}{s}<b>{COUNT[k]}</b></button>' for k, n, s, p in TOPICS) + '</div>'
  f'<p class="P-tot P-fade"><b>{len(FAQ)}</b> answers, written by our investigators. Can&rsquo;t find yours? Call <a href="{T1}">{P1}</a></p></div>')
CSS_QA = BTN_RESET + """
.P-shade{background:linear-gradient(90deg,#0F1216 0%,rgba(15,18,22,.92) 32%,rgba(15,18,22,.3) 54%,transparent 66%),linear-gradient(0deg,#0F1216 0,transparent 18%)}
.P-txt{max-width:640px}
.P-vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.P-srch{position:relative;display:flex;align-items:center;gap:8px;margin-top:32px;height:64px;padding:0 7px 0 20px;border-radius:999px;background:rgba(21,25,31,.82);border:1px solid rgba(255,255,255,.16);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);transition:border-color .25s,box-shadow .25s}
.P-srch:focus-within{border-color:#FF5A4E;box-shadow:0 0 0 4px rgba(255,90,78,.18)}
.P-sl svg{width:22px;height:22px;fill:none;stroke:#8F8A81;stroke-width:2;stroke-linecap:round;display:block}
.P .P-srch input{flex:1;min-width:0;height:100%;border:0!important;background:transparent!important;color:#F2EEE6!important;font:600 16.5px "Manrope",sans-serif;outline:none!important;box-shadow:none!important;padding:0 4px!important;margin:0!important}
.P .P-srch input::placeholder{color:#7E7970}
.P .P-srch button{display:inline-flex;align-items:center;gap:10px;height:50px;padding:0 6px 0 20px;border-radius:999px;background:#D2332A;color:#fff;font-weight:700;font-size:15px;transition:background-color .25s}
.P .P-srch button:hover{background:#B92A22}
.P-srch button i{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:rgba(255,255,255,.18)}
.P-srch svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P-tps{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.P .P-tp{display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 8px 0 13px;border-radius:999px;border:1px solid rgba(255,255,255,.12);background:rgba(15,18,22,.55);backdrop-filter:blur(6px);font-size:13.5px;font-weight:700;color:#C9C4BA;transition:border-color .3s,background-color .3s,color .3s}
.P-tp .P-ic{width:15px;height:15px;fill:none;stroke:#8F8A81;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:stroke .3s}
.P-tp b{display:grid;place-items:center;min-width:24px;height:24px;padding:0 6px;border-radius:999px;background:rgba(255,255,255,.07);font:500 11.5px "Roboto Mono",monospace;color:#8F8A81}
.P .P-tp:hover,.P .P-tp.on{color:#fff;border-color:#FF5A4E;background:rgba(210,51,42,.18)}.P .P-tp.on .P-ic,.P .P-tp:hover .P-ic{stroke:#FF5A4E}.P-tp.on b{background:#D2332A;color:#fff}
.P-tot{margin-top:24px!important;font-size:14.5px;color:#8F8A81}.P-tot b{color:#F2EEE6}.P-tot a{color:#F2EEE6!important;font-weight:700;text-decoration:underline!important;text-underline-offset:3px}
@media (max-width:860px){.P-shade{background:linear-gradient(180deg,#0F1216 0%,rgba(15,18,22,.95) 62%,rgba(15,18,22,.2) 70%,transparent 76%)}.P{padding-bottom:440px!important}
.P-srch{height:58px;padding-left:16px}.P .P-srch button{width:46px;height:46px;padding:0;justify-content:center;font-size:0;gap:0}.P-srch button i{background:none}
.P .P-tp{height:34px;font-size:12.5px}.P-tp .P-ic{display:none}}
"""
QA_JS = """
const form = root.querySelector('.P-srch'), inp = root.querySelector('#P-sq');
const go = (q, c) => { dispatchEvent(new CustomEvent('pcrmg-faq', { detail:{ q, c } })); const hub = document.getElementById('faq-hub');
  if (hub) hub.scrollIntoView({ behavior:reduce ? 'auto' : 'smooth' }); else location.href = 'https://pcrmg.llc/crypto-scam-recovery-faqs/#faq-hub'; };
form.addEventListener('submit', e => { e.preventDefault(); go(inp.value.trim(), 'all'); });
root.querySelectorAll('.P-tp').forEach(b => b.addEventListener('click', () => go('', b.dataset.c)));
"""
def hero():
    ns12['page']('qa', TXT_QA, CSS_QA, SCENE_Q, bs='.45', bt='.38')
    for f in (HERE / 'qa.html', HERE / 'qa-elementor.txt'):
        t = f.read_text().replace('id="services-hero"', 'id="faq-hero"')
        t = t.replace("const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;", "const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;\n" + QA_JS.replace("'.P-", "'.qa-").replace("'#P-", "'#qa-"), 1)
        f.write_text(t)

# =====================================================================================
# QB: FAQ hub
# =====================================================================================
def items():
    out = []
    for k, n, s, p in TOPICS:
        qs = [(q, a) for c, q, a in FAQ if c == k]
        out.append(f'<section class="P-grp" data-c="{k}" aria-labelledby="P-h-{k}"><h3 id="P-h-{k}">{ic(p, "P-gi")}{n}<em>{len(qs)}</em></h3><div class="P-its">' + ''.join(
            f'<div class="P-it" id="{slug(q)}" data-c="{k}"><button class="P-qb" type="button" aria-expanded="false"><span class="P-qt">{q}</span><i aria-hidden="true"></i></button>'
            f'<div class="P-a"><div><p>{a}</p><button class="P-cp" type="button" data-id="{slug(q)}">Copy link to this answer</button></div></div></div>' for q, a in qs) + '</div></section>')
    return ''.join(out)
HTML_QB = (f'<div class="P-in"><header class="P-head P-up"><span class="P-kick">All questions</span><h2 id="P-title">Find your <span class="P-o">answer.</span></h2>'
  f'<p class="P-lead">{len(FAQ)} answers in {len(TOPICS)} topics. Search, or filter by topic. Every answer is written to be honest about what tracing can and cannot do.</p></header>'
  '<div class="P-g"><aside class="P-side">'
  f'<div class="P-sb">{SEARCH_I}<input id="P-q" type="search" placeholder="Search questions" aria-label="Search questions" autocomplete="off"><button class="P-x" type="button" aria-label="Clear search" hidden>&times;</button></div>'
  '<nav class="P-cats" aria-label="Topics"><button class="P-cat on" type="button" data-c="all" aria-pressed="true"><span>All questions</span><b>' + str(len(FAQ)) + '</b></button>' + ''.join(
      f'<button class="P-cat" type="button" data-c="{k}" aria-pressed="false">{ic(p)}<span>{n}</span><b>{COUNT[k]}</b></button>' for k, n, s, p in TOPICS) + '</nav>'
  f'<div class="P-help"><b>Still not sure?</b><p>Ask an investigator directly.</p><a href="{T1}">{ic(I_PH)}{P1}</a><a href="{T2}">{ic(I_PH)}{P2}</a><a href="mailto:{EMAIL}">{ic(I_ML)}{EMAIL}</a></div>'
  '</aside><div class="P-main"><p class="P-count" aria-live="polite"></p>' + items()
  + f'<div class="P-empty" hidden><b>No answers match <span class="P-eq"></span>.</b><p>Try a shorter word, or ask us directly and an investigator will answer.</p><a class="P-cta" href="{CONTACT}">Ask your question <i>{ARROW}</i></a></div>'
  '</div></div></div>')
LD = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": H.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": H.unescape(re.sub(r'<[^>]+>', '', a))}} for _, q, a in FAQ]}, ensure_ascii=False)
HTML_QB += f'<script type="application/ld+json">{LD}</script>'
CSS_QB = BTN_RESET + """
.P{overflow:clip;background:#0F1216}
.P-head{max-width:760px}.P-head .P-lead{margin-top:20px!important}
.P-g{display:grid;grid-template-columns:300px minmax(0,1fr);gap:clamp(36px,5vw,80px);align-items:start;margin-top:clamp(40px,4vw,64px)}
.P-side{position:sticky;top:104px;display:grid;gap:18px}
.P-sb{position:relative;display:flex;align-items:center;gap:10px;height:54px;padding:0 10px 0 16px;border-radius:16px;background:#161B21;border:1px solid rgba(255,255,255,.12);transition:border-color .25s,box-shadow .25s}
.P-sb:focus-within{border-color:#FF5A4E;box-shadow:0 0 0 4px rgba(255,90,78,.16)}
.P-sb>svg{flex:none;width:20px;height:20px;fill:none;stroke:#8F8A81;stroke-width:2;stroke-linecap:round}
.P .P-sb input{flex:1;min-width:0;height:100%;border:0!important;background:transparent!important;color:#F2EEE6!important;font:600 15.5px "Manrope",sans-serif;outline:none!important;box-shadow:none!important;padding:0!important;margin:0!important}
.P .P-sb input::placeholder{color:#7E7970}.P .P-sb input::-webkit-search-cancel-button{display:none}
.P .P-x{display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:rgba(255,255,255,.08);color:#D9D4CB;font-size:18px;line-height:1}
.P .P-x[hidden]{display:none}
.P-cats{display:grid;gap:4px}
.P .P-cat{display:flex;align-items:center;gap:11px;padding:11px 12px;border-radius:12px;font-size:15px;font-weight:700;color:#B4AFA5;transition:background-color .25s,color .25s}
.P-cat .P-ic{flex:none;width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P-cat span{flex:1}.P-cat b{font:500 12px "Roboto Mono",monospace;color:#6E747C}
.P .P-cat:hover{background:rgba(255,255,255,.04);color:#F2EEE6}
.P .P-cat.on{background:rgba(210,51,42,.14);color:#fff;box-shadow:inset 3px 0 0 #FF5A4E}.P-cat.on b{color:#FF8A80}
.P-help{padding:20px;border-radius:18px;background:linear-gradient(140deg,rgba(210,51,42,.2),rgba(255,255,255,.02) 70%);border:1px solid rgba(255,90,78,.3)}
.P-help b{font-size:17px;font-weight:800}.P-help p{margin:4px 0 12px!important;font-size:14px;color:#B4AFA5}
.P .P-help a{display:flex;align-items:center;gap:10px;padding:7px 0;font-size:14.5px;font-weight:700;color:#F2EEE6}
.P .P-help a:hover{color:#FF8A80}.P-help .P-ic{flex:none;width:16px;height:16px;fill:none;stroke:#FF5A4E;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P-count{min-height:22px;margin-bottom:6px!important;font:500 12.5px "Roboto Mono",monospace;color:#8F8A81}
.P-grp{scroll-margin-top:110px}.P-grp+.P-grp{margin-top:44px}
.P-grp h3{display:flex;align-items:center;gap:12px;margin-bottom:14px!important;font-size:24px}
.P-gi{width:42px;height:46px;padding:12px;clip-path:""" + HEX + """;background:#1C2229;fill:none;stroke:#FF5A4E;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P-grp h3 em{font:500 12px "Roboto Mono",monospace;color:#6E747C;font-style:normal;margin-left:2px}
.P-its{display:grid;gap:10px}
.P-it{border-radius:18px;border:1px solid rgba(255,255,255,.08);background:#14191F;transition:border-color .3s,background-color .3s;scroll-margin-top:110px}
.P-it:hover{border-color:rgba(255,255,255,.16)}
.P-it.open{border-color:rgba(255,90,78,.4);background:linear-gradient(120deg,rgba(210,51,42,.1),#14191F 55%)}
.P .P-qb{display:flex;align-items:center;justify-content:space-between;gap:18px;width:100%;padding:20px 22px;font-size:17px;font-weight:700;line-height:1.4;color:#F2EEE6}
.P-qb i{position:relative;flex:none;width:32px;height:32px;border-radius:50%;border:1px solid rgba(255,255,255,.16);transition:background-color .3s,border-color .3s}
.P-qb i::before,.P-qb i::after{content:"";position:absolute;left:50%;top:50%;width:11px;height:1.7px;margin:-.85px 0 0 -5.5px;background:#D9D4CB;transition:transform .35s}
.P-qb i::after{transform:rotate(90deg)}.P-it.open .P-qb i{background:#D2332A;border-color:#D2332A}.P-it.open .P-qb i::after{transform:rotate(0)}.P-it.open .P-qb i::before,.P-it.open .P-qb i::after{background:#fff}
.P-a{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s cubic-bezier(.2,.7,.2,1)}
.P-it.open .P-a{grid-template-rows:1fr}
.P-a>div{overflow:hidden;padding:0 22px}
.P-a p{padding-bottom:12px;font-size:16px;line-height:1.7;color:#C9C4BA;max-width:62em}
.P-a a{color:#FF8A80!important;text-decoration:underline!important;text-underline-offset:3px}
.P .P-cp{margin-bottom:20px;font:500 12px "Roboto Mono",monospace;color:#8F8A81;padding:4px 0;border-bottom:1px dashed rgba(255,255,255,.25)}
.P .P-cp:hover{color:#F2EEE6}
.P mark{background:rgba(255,90,78,.28);color:#fff;border-radius:3px;padding:0 2px}
.P-grp[hidden],.P-it[hidden]{display:none!important}
.P-empty{padding:40px 32px;border-radius:22px;border:1px dashed rgba(255,255,255,.18);text-align:center}
.P-empty[hidden]{display:none}.P-empty b{display:block;font-size:22px;font-weight:800}.P-empty p{margin:8px auto 22px!important;color:#B4AFA5;max-width:30em}
@media (max-width:960px){.P-g{grid-template-columns:1fr;gap:24px}
.P-side{top:64px;z-index:5;margin:0 -16px;padding:12px 16px;background:rgba(15,18,22,.94);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid rgba(255,255,255,.06);gap:10px}
.P-sb{height:48px}
.P-cats{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin:0 -16px;padding:0 16px}.P-cats::-webkit-scrollbar{display:none}
.P .P-cat{flex:none;padding:8px 12px;border-radius:999px;border:1px solid rgba(255,255,255,.12);font-size:13.5px;gap:7px}.P .P-cat.on{box-shadow:none;border-color:#FF5A4E}
.P-cat .P-ic{display:none}.P-help{display:none}}
@media (max-width:860px){.P .P-qb{padding:17px 16px;font-size:16px;gap:12px}.P-a>div{padding:0 16px}.P-a p{font-size:15.5px}.P-grp h3{font-size:21px}.P-gi{width:36px;height:40px;padding:10px}}
"""
JS_QB = REVEAL + """
root.id = 'faq-hub';
const items = [...root.querySelectorAll('.P-it')], grps = [...root.querySelectorAll('.P-grp')], cats = [...root.querySelectorAll('.P-cat')];
const inp = root.querySelector('#P-q'), clr = root.querySelector('.P-x'), cnt = root.querySelector('.P-count'), empty = root.querySelector('.P-empty');
items.forEach(it => { const qt = it.querySelector('.P-qt'); it._q = qt.textContent; it._a = it.querySelector('.P-a p').textContent.toLowerCase(); });
const esc = s => s.replace(/[&<>"]/g, c => ({ '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;' }[c]));
const toggle = (it, o) => { it.classList.toggle('open', o); it.querySelector('.P-qb').setAttribute('aria-expanded', o); };
items.forEach(it => it.querySelector('.P-qb').addEventListener('click', () => toggle(it, !it.classList.contains('open'))));
let cat = 'all';
const run = () => { const q = inp.value.trim().toLowerCase(); clr.hidden = !q; let n = 0;
  items.forEach(it => { const qt = it.querySelector('.P-qt'), inQ = q && it._q.toLowerCase().includes(q), inA = q && it._a.includes(q);
    const show = (cat === 'all' || it.dataset.c === cat) && (!q || inQ || inA); it.hidden = !show; if (show) n++;
    qt.innerHTML = inQ ? esc(it._q).replace(new RegExp('(' + q.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&') + ')', 'ig'), '<mark>$1</mark>') : esc(it._q);
    if (q && show && inA && !inQ) toggle(it, true); });
  grps.forEach(g => g.hidden = !g.querySelector('.P-it:not([hidden])'));
  empty.hidden = n > 0; root.querySelector('.P-eq').textContent = '\\u201c' + inp.value.trim() + '\\u201d';
  cnt.textContent = q || cat !== 'all' ? n + (n === 1 ? ' answer' : ' answers') + (q ? ' for \\u201c' + inp.value.trim() + '\\u201d' : '') : ''; };
const setCat = c => { cat = c; cats.forEach(b => { const on = b.dataset.c === c; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); run(); };
cats.forEach(b => b.addEventListener('click', () => { setCat(b.dataset.c); if (innerWidth > 960) root.querySelector('.P-main').scrollIntoView({ behavior:'smooth', block:'start' }); }));
let tm; inp.addEventListener('input', () => { clearTimeout(tm); tm = setTimeout(run, 120); });
clr.addEventListener('click', () => { inp.value = ''; run(); inp.focus(); });
addEventListener('pcrmg-faq', e => { const d = e.detail || {}; inp.value = d.q || ''; setCat(d.c || 'all'); });
root.querySelectorAll('.P-cp').forEach(b => b.addEventListener('click', () => { const u = location.href.split('#')[0] + '#' + b.dataset.id;
  (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(() => { b.textContent = 'Link copied'; setTimeout(() => b.textContent = 'Copy link to this answer', 1800); }, () => { location.hash = b.dataset.id; }); }));
const deep = () => { const id = location.hash.slice(1); const it = id && document.getElementById(id); if (it && root.contains(it)) { setCat('all'); toggle(it, true); setTimeout(() => it.scrollIntoView({ block:'center' }), 200); } };
deep(); addEventListener('hashchange', deep);
const qs = new URLSearchParams(location.search).get('q'); if (qs) { inp.value = qs; run(); }
"""

# =====================================================================================
# QC: myth vs fact flip cards
# =====================================================================================
MYTHS = [
 ('Crypto can&rsquo;t be traced.', 'Most blockchains are public ledgers. Every transfer is recorded permanently, which is exactly what makes tracing possible.'),
 ('Someone can reverse the transaction for me.', 'Blockchain transfers can&rsquo;t be reversed. Funds come back only when an exchange, a token issuer or a court acts.'),
 ('Paying a &ldquo;release fee&rdquo; will unlock my funds.', 'No real platform or agency charges a fee to release stolen funds. A request like that is a second scam.'),
 ('A mixer makes funds impossible to follow.', 'Mixers make tracing harder, not always impossible. An honest report says exactly where certainty ends.'),
 ('Reporting to the police is pointless.', 'Exchanges and courts usually need an official report before they act. Your IC3 and police reports are the record they rely on.'),
 ('A firm that promises 100% recovery is the safest choice.', 'No one can guarantee recovery. A promise like that is one of the clearest warning signs of a recovery scam.'),
]
HTML_QC = (f'<div class="P-in"><div class="P-top P-up"><div><span class="P-kick">Myth or fact</span><h2 id="P-title">What people get <span class="P-o">wrong.</span></h2></div>'
  '<p class="P-lead">Six things scam victims are often told, and what is actually true. Tap a card to flip it.</p></div>'
  '<ul class="P-cards">' + ''.join(
    f'<li class="P-up" style="--d:{.05 + i * .06:.2f}s"><button class="P-fc" type="button" aria-pressed="false"><span class="P-fi">'
    f'<span class="P-fr"><span class="P-tg P-tm">Myth</span><b>{m}</b><span class="P-hint">Tap to see the fact <i>{ARROW}</i></span><span class="P-num">0{i + 1}</span></span>'
    f'<span class="P-bk"><span class="P-tg P-tf">Fact</span><span class="P-ft">{f}</span><span class="P-hint">Tap to flip back</span></span></span></button></li>'
    for i, (m, f) in enumerate(MYTHS)) + '</ul>'
  '<div class="P-dots" aria-hidden="true">' + '<i></i>' * len(MYTHS) + '</div></div>')
CSS_QC = BTN_RESET + """
.P{background:#12161B}
.P-top{display:flex;justify-content:space-between;align-items:flex-end;gap:24px 60px;flex-wrap:wrap}.P-top .P-lead{max-width:26em}
.P .P-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:clamp(40px,4vw,60px)}
.P .P-fc{display:block;width:100%;height:290px;perspective:1400px;cursor:pointer}
.P-fi{position:relative;display:block;width:100%;height:100%;transform-style:preserve-3d;transition:transform .8s cubic-bezier(.3,.8,.2,1)}
.P-fc[aria-pressed="true"] .P-fi{transform:rotateY(180deg)}
.P-fr,.P-bk{position:absolute;inset:0;display:flex;flex-direction:column;padding:26px;border-radius:24px;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden}
.P-fr{background:#181D24;border:1px solid rgba(255,255,255,.09)}
.P-fr::after{content:"";position:absolute;right:-40px;bottom:-60px;width:180px;height:200px;clip-path:""" + HEX + """;background:radial-gradient(circle at 40% 40%,rgba(210,51,42,.25),transparent 70%)}
.P-fc:hover .P-fr{border-color:rgba(255,90,78,.4)}
.P-bk{transform:rotateY(180deg);background:linear-gradient(150deg,#123224,#14191F 70%);border:1px solid rgba(63,203,126,.45)}
.P-tg{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border-radius:999px;font:500 12px "Roboto Mono",monospace}
.P-tm{background:rgba(210,51,42,.16);color:#FF8A80}.P-tm::before{content:"\\2715";font-size:10px}
.P-tf{background:rgba(63,203,126,.16);color:#6FE3A4}.P-tf::before{content:"\\2713";font-size:11px}
.P-fr b{position:relative;margin-top:22px;font-size:25px;font-weight:800;line-height:1.18;letter-spacing:-.03em;color:#F2EEE6;text-decoration:line-through;text-decoration-color:rgba(255,90,78,.0);transition:text-decoration-color .4s}
.P-fc:hover .P-fr b{text-decoration-color:rgba(255,90,78,.7)}
.P-ft{margin-top:20px;font-size:17px;line-height:1.6;color:#E7E2D8;font-weight:600}
.P-hint{position:relative;margin-top:auto;display:inline-flex;align-items:center;gap:8px;font-size:13.5px;font-weight:700;color:#8F8A81}
.P-hint i{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;border:1px solid rgba(255,255,255,.16)}
.P-hint svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P-num{position:absolute;right:24px;top:24px;font:500 12px "Roboto Mono",monospace;color:#5E636B}
.P-dots{display:none}
@media (max-width:1080px){.P .P-cards{grid-template-columns:1fr 1fr}}
@media (max-width:860px){.P .P-cards{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin:32px -16px 0;padding:0 16px 4px;scrollbar-width:none}.P-cards::-webkit-scrollbar{display:none}
.P-cards li{flex:0 0 84%;scroll-snap-align:center}.P .P-fc{height:300px}.P-fr b{font-size:23px}
.P-dots{display:flex;justify-content:center;gap:6px;margin-top:18px}.P-dots i{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.2);transition:background-color .3s,width .3s}.P-dots i.on{width:22px;border-radius:4px;background:#FF5A4E}}
"""
JS_QC = REVEAL + """
root.querySelectorAll('.P-fc').forEach(b => b.addEventListener('click', () => b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true')));
const ul = root.querySelector('.P-cards'), dots = [...root.querySelectorAll('.P-dots i')];
const sd = () => { const w = ul.firstElementChild.offsetWidth + 12, i = Math.round(ul.scrollLeft / w); dots.forEach((d, k) => d.classList.toggle('on', k === i)); };
ul.addEventListener('scroll', sd, { passive:true }); sd();
"""

# =====================================================================================
# QD: scam or legit quiz
# =====================================================================================
QUIZ = [
 ('Telegram', 'Crypto Recovery Agent', 'We located your stolen BTC. Pay the 12% recovery tax today and we release it to your wallet within 24 hours.', 'scam',
  'Scam. No one charges a tax or fee to release stolen funds, and real investigators do not contact victims out of the blue.'),
 ('Email', 'Case investigator', 'Before we start, we will send you a written quote. We cannot promise recovery, but we will show you exactly what the blockchain shows.', 'legit',
  'Good signs. A written quote up front and an honest &ldquo;no promises&rdquo; are what a real firm sounds like. Still check them on BBB before you pay.'),
 ('Text message', 'FBI Asset Recovery', 'Your claim is approved. To verify your wallet, reply with your 12-word recovery phrase.', 'scam',
  'Scam. No agency, exchange or investigator will ever ask for your recovery phrase. Anyone who has it can empty your wallet.'),
 ('In-app help center', 'Exchange support', 'We have received your report. Please share the transaction ID and your police report number so we can review the transfer.', 'legit',
  'Good signs. It came through the exchange&rsquo;s own app and asks only for a transaction ID and report number, never passwords or keys.'),
 ('Instagram DM', 'Stranger', 'I got all my money back with this hacker. He guarantees 100% recovery in 48 hours. DM him now before he is fully booked!', 'scam',
  'Scam. Guarantees, &ldquo;hackers&rdquo; and pressure to act fast are classic recovery-scam signs. Many of these accounts are run by the same scammers.'),
]
HTML_QD = (f'<div class="P-in"><div class="P-g"><div class="P-l P-up"><span class="P-kick">Test yourself</span><h2 id="P-title">Scam or <span class="P-o">legit?</span></h2>'
  '<p class="P-lead">After a scam, victims are often targeted again by fake &ldquo;recovery&rdquo; offers. Read each message and decide. Five messages, under a minute.</p>'
  '<div class="P-score"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52" class="P-sbg"/><circle cx="60" cy="60" r="52" class="P-sfg" pathLength="100"/></svg>'
  f'<div><b><span class="P-sn">0</span>/{len(QUIZ)}</b><span class="P-sl">correct so far</span></div></div></div>'
  '<div class="P-r P-up" style="--d:.1s"><div class="P-prog" aria-hidden="true">' + '<i></i>' * len(QUIZ) + '</div>'
  '<div class="P-stack">' + ''.join(
    f'<article class="P-q" data-a="{ans}"{"" if i == 0 else " hidden"} aria-label="Message {i + 1} of {len(QUIZ)}"><div class="P-ph"><span class="P-ch">{ch}</span><span class="P-n">{i + 1}/{len(QUIZ)}</span></div>'
    f'<div class="P-msg"><span class="P-av" aria-hidden="true">{fr[0]}</span><div><b>{fr}</b><p>{m}</p></div></div>'
    f'<div class="P-ans"><button class="P-b P-bs" type="button" data-v="scam">Scam</button><button class="P-b P-bl" type="button" data-v="legit">Looks legit</button></div>'
    f'<div class="P-fb" hidden><b class="P-res"></b><p>{why}</p><button class="P-nx" type="button">{"Next message" if i < len(QUIZ) - 1 else "See my result"} <i>{ARROW}</i></button></div></article>'
    for i, (ch, fr, m, ans, why) in enumerate(QUIZ))
  + f'<article class="P-end2" hidden><b class="P-big"></b><p class="P-ew"></p><div class="P-eb"><a class="P-cta" href="{CONTACT}">Talk to an investigator <i>{ARROW}</i></a><button class="P-again" type="button">Try again</button></div></article>'
  '</div></div></div></div>')
CSS_QD = BTN_RESET + """
.P-g{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(40px,6vw,96px);align-items:center}
.P-l .P-lead{margin-top:22px!important}
.P-score{display:flex;align-items:center;gap:20px;margin-top:36px}
.P-score svg{width:110px;height:110px;transform:rotate(-90deg)}
.P-sbg{fill:none;stroke:rgba(255,255,255,.08);stroke-width:9}
.P-sfg{fill:none;stroke:#3FCB7E;stroke-width:9;stroke-linecap:round;stroke-dasharray:100;stroke-dashoffset:100;transition:stroke-dashoffset .8s cubic-bezier(.3,.8,.2,1)}
.P-score b{display:block;font-size:40px;font-weight:800;letter-spacing:-.04em;line-height:1}.P-sn{color:#3FCB7E}
.P-sl{font:500 12px "Roboto Mono",monospace;color:#8F8A81}
.P-prog{display:flex;gap:6px;margin-bottom:14px}.P-prog i{flex:1;height:4px;border-radius:4px;background:rgba(255,255,255,.1);transition:background-color .4s}
.P-prog i.ok{background:#3FCB7E}.P-prog i.no{background:#FF5A4E}.P-prog i.cur{background:rgba(255,255,255,.45)}
.P-stack{position:relative}
.P-q,.P-end2{padding:26px;border-radius:26px;background:#161B21;border:1px solid rgba(255,255,255,.1);box-shadow:0 30px 60px -40px rgba(0,0,0,.9);animation:P-in .6s cubic-bezier(.2,.7,.2,1)}
.P-q[hidden],.P-end2[hidden],.P-fb[hidden]{display:none!important}
@keyframes P-in{from{opacity:0;transform:translateY(18px) scale(.98)}}
.P-ph{display:flex;justify-content:space-between;align-items:center;font:500 12px "Roboto Mono",monospace;color:#8F8A81}
.P-ch{display:inline-flex;align-items:center;gap:8px}.P-ch::before{content:"";width:7px;height:7px;border-radius:50%;background:#8F8A81}
.P-msg{display:flex;gap:14px;margin-top:20px}
.P-av{flex:none;display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:#262C35;font-weight:800;color:#D9D4CB}
.P-msg b{display:block;font-size:14px;color:#B4AFA5}
.P-msg p{margin-top:6px!important;padding:16px 18px;border-radius:4px 18px 18px 18px;background:#222830;font-size:17px;line-height:1.55;color:#F2EEE6}
.P-ans{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:22px}
.P .P-b{display:grid;place-items:center;height:56px;border-radius:16px;font-size:16px;font-weight:800;border:1.5px solid rgba(255,255,255,.14);transition:background-color .25s,border-color .25s,transform .2s}
.P .P-b:hover{transform:translateY(-2px)}
.P .P-bs:hover{border-color:#FF5A4E;background:rgba(210,51,42,.12)}.P .P-bl:hover{border-color:#3FCB7E;background:rgba(63,203,126,.1)}
.P .P-b[disabled]{pointer-events:none;opacity:.45}.P .P-b.pick{opacity:1}
.P .P-bs.pick{background:#D2332A;border-color:#D2332A;color:#fff}.P .P-bl.pick{background:#2BA866;border-color:#2BA866;color:#fff}
.P-fb{margin-top:18px;padding:18px;border-radius:16px;background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.08);animation:P-in .45s ease}
.P-res{display:flex;align-items:center;gap:8px;font-size:16px}.P-res.ok{color:#6FE3A4}.P-res.no{color:#FF8A80}
.P-fb p{margin-top:6px!important;font-size:15px;line-height:1.6;color:#C9C4BA}
.P .P-nx,.P .P-again{display:inline-flex;align-items:center;gap:10px;margin-top:14px;font-weight:800;font-size:15px;color:#F2EEE6}
.P-nx i{display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:#D2332A}.P-nx svg{width:15px;height:15px;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P-end2{text-align:left}.P-big{display:block;font-size:30px;font-weight:800;letter-spacing:-.03em}.P-ew{margin:10px 0 22px!important;color:#C9C4BA;font-size:16px;line-height:1.6}
.P-eb{display:flex;flex-wrap:wrap;align-items:center;gap:18px}.P .P-again{margin:0;text-decoration:underline;text-underline-offset:4px}
@media (max-width:960px){.P-g{grid-template-columns:1fr}.P-score{margin-top:26px}.P-score svg{width:80px;height:80px}.P-score b{font-size:30px}}
@media (max-width:860px){.P-q,.P-end2{padding:20px}.P-msg p{font-size:16px}.P-eb .P-cta{width:100%;justify-content:space-between}}
"""
JS_QD = REVEAL + """
const qs = [...root.querySelectorAll('.P-q')], bars = [...root.querySelectorAll('.P-prog i')], end = root.querySelector('.P-end2');
const sfg = root.querySelector('.P-sfg'), sn = root.querySelector('.P-sn'); let score = 0, idx = 0;
const show = i => { qs.forEach((q, k) => q.hidden = k !== i); end.hidden = i < qs.length; bars.forEach((b, k) => b.classList.toggle('cur', k === i && !b.classList.contains('ok') && !b.classList.contains('no'))); };
const RES = [[0, 'Keep this page handy.', 'Recovery scammers are convincing. Before you trust any offer, check the company on BBB, and never pay a fee to release funds.'],
  [3, 'Good instincts.', 'You spotted most of them. The rule to remember: no one honest asks for your recovery phrase or a fee to release funds.'],
  [5, 'Perfect score.', 'You know the warning signs. If you need help with a real case, talk to an investigator who will not promise what no one can.']];
qs.forEach((q, i) => { const fb = q.querySelector('.P-fb'), res = q.querySelector('.P-res');
  q.querySelectorAll('.P-b').forEach(b => b.addEventListener('click', () => { const ok = b.dataset.v === q.dataset.a; if (ok) score++;
    q.querySelectorAll('.P-b').forEach(x => { x.disabled = true; }); b.classList.add('pick');
    res.className = 'P-res ' + (ok ? 'ok' : 'no'); res.textContent = ok ? 'Correct' : 'Not quite';
    fb.hidden = false; bars[i].classList.remove('cur'); bars[i].classList.add(ok ? 'ok' : 'no');
    sn.textContent = score; sfg.style.strokeDashoffset = 100 - score / qs.length * 100; q.querySelector('.P-nx').focus({ preventScroll:true }); }));
  q.querySelector('.P-nx').addEventListener('click', () => { idx = i + 1; show(idx);
    if (idx >= qs.length) { const r = RES.filter(x => score >= x[0]).pop(); end.querySelector('.P-big').textContent = score + ' out of ' + qs.length + '. ' + r[1]; end.querySelector('.P-ew').textContent = r[2]; } }); });
root.querySelector('.P-again').addEventListener('click', () => { score = 0; sn.textContent = 0; sfg.style.strokeDashoffset = 100; bars.forEach(b => b.className = '');
  qs.forEach(q => { q.querySelector('.P-fb').hidden = true; q.querySelectorAll('.P-b').forEach(x => { x.disabled = false; x.classList.remove('pick'); }); }); idx = 0; show(0); });
show(0);
"""

# =====================================================================================
# QE: how to read a transaction + glossary
# =====================================================================================
FIELDS = [
 ('TXID', 'Transaction ID', 'The unique code for one transfer. Send us one for every payment you made; it lets anyone look the transfer up.'),
 ('Status', 'Status and confirmations', 'Shows the transfer went through. Once confirmed, it cannot be cancelled or reversed.'),
 ('Time', 'Date and time', 'When the transfer was recorded, usually in UTC. Match it to your own payment records.'),
 ('From', 'From address', 'The wallet the crypto left. In your first payment, this is your wallet or your exchange.'),
 ('To', 'To address', 'Where the crypto went. This is the address the scammer gave you, and where tracing starts.'),
 ('Amount', 'Amount and token', 'How much moved and which coin or token, for example USDT on the Tron network.'),
]
GLOSS = [
 ('Blockchain', 'A public record of every transfer on a network, which anyone can read and no one can edit.'),
 ('Wallet address', 'A string of letters and numbers that receives crypto, like an account number.'),
 ('Seed phrase', 'The 12 or 24 secret words that control a wallet. Never share it with anyone.'),
 ('Exchange', 'A company where people buy, sell and hold crypto. Many verify their users\u2019 identity.'),
 ('KYC', '\u201cKnow your customer\u201d: the identity checks regulated exchanges do on their users.'),
 ('Stablecoin', 'A token pegged to a currency, such as USDT or USDC pegged to the US dollar.'),
 ('Hop', 'One transfer in a chain of transfers. Scammers often move funds through many hops.'),
 ('Mixer', 'A service that pools and shuffles crypto from many users to hide where it came from.'),
 ('Bridge', 'A service that moves crypto from one blockchain to another.'),
 ('IC3', 'The FBI\u2019s Internet Crime Complaint Center, where US victims report online fraud.'),
]
def tx_card():
    rows = [('TXID', '<span class="P-mono">7f3c9a1e…e91a4b02</span><button class="P-cpy" type="button" tabindex="-1" aria-hidden="true">copy</button>'),
            ('Status', '<span class="P-ok">Success</span><span class="P-mono P-dim">19 confirmations</span>'),
            ('Time', '<span class="P-mono">2026-03-14 09:42:17 UTC</span>'),
            ('From', '<span class="P-mono">TQ7x…9fKp</span><span class="P-lb">Your wallet</span>'),
            ('To', '<span class="P-mono">TLa2…m4Zq</span><span class="P-lb P-lr">Scammer&rsquo;s address</span>'),
            ('Amount', '<b class="P-amt">12,500.00</b><span class="P-tok">USDT</span><span class="P-mono P-dim">TRC-20</span>')]
    return ('<div class="P-tx"><div class="P-txh"><span><i></i><i></i><i></i></span><em>Sample transaction, shown on a blockchain explorer</em></div><dl>' + ''.join(
        f'<div class="P-row" data-k="{i}"><dt><span class="P-pin">{i + 1}</span>{k}</dt><dd>{v}</dd></div>' for i, (k, v) in enumerate(rows)) + '</dl></div>')
HTML_QE = (f'<div class="P-in"><header class="P-head P-up"><span class="P-kick">Know the terms</span><h2 id="P-title">How to read a <span class="P-o">transaction.</span></h2>'
  '<p class="P-lead">Your wallet or exchange keeps a record of every transfer. These six details are what we need to trace your funds. Hover or tap a number to see what each one means.</p></header>'
  f'<div class="P-g"><div class="P-l P-up" style="--d:.1s">{tx_card()}</div>'
  '<ol class="P-fl">' + ''.join(
    f'<li class="P-up" style="--d:{.1 + i * .05:.2f}s"><button class="P-fx" type="button" data-k="{i}"><span class="P-pin">{i + 1}</span><span><b>{t}</b><em>{d}</em></span></button></li>' for i, (_, t, d) in enumerate(FIELDS)) + '</ol></div>'
  '<div class="P-gl P-up"><div class="P-glh"><h3>Glossary</h3><p>Words you will see in your case and in our report.</p></div><dl class="P-terms">' + ''.join(
    f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in GLOSS) + '</dl></div></div>')
CSS_QE = BTN_RESET + """
.P-head{max-width:780px}.P-head .P-lead{margin-top:20px!important}
.P-g{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:clamp(36px,5vw,80px);align-items:center;margin-top:clamp(40px,4vw,64px)}
.P-tx{border-radius:24px;background:#F2EEE6;color:#1A1E24;box-shadow:0 40px 80px -40px rgba(0,0,0,.95),0 0 0 1px rgba(255,255,255,.08);overflow:hidden;transform:perspective(1600px) rotateY(6deg) rotateX(2deg);transition:transform .8s cubic-bezier(.2,.7,.2,1)}
.P-tx:hover{transform:none}
.P-txh{display:flex;align-items:center;gap:16px;padding:14px 20px;background:#E4DED3;border-bottom:1px solid rgba(15,18,22,.08)}
.P-txh span{display:flex;gap:6px}.P-txh i{width:10px;height:10px;border-radius:50%;background:#C9C2B4}.P-txh i:first-child{background:#E46A5F}
.P-txh em{font:500 12px "Roboto Mono",monospace;color:#6E695F;font-style:normal}
.P-tx dl{margin:0;padding:8px 0}
.P-row{display:grid;grid-template-columns:150px 1fr;align-items:center;gap:12px;padding:14px 20px;border-bottom:1px solid rgba(15,18,22,.07);transition:background-color .3s}
.P-row:last-child{border-bottom:0}
.P-row.on{background:rgba(210,51,42,.1)}
.P-row dt{display:flex;align-items:center;gap:10px;font-size:14px;font-weight:700;color:#5E5A53}
.P-row dd{margin:0;display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;font-size:15px}
.P-pin{flex:none;display:grid;place-items:center;width:26px;height:28px;clip-path:""" + HEX + """;background:#1A1E24;color:#fff;font:500 12px "Roboto Mono",monospace;transition:background-color .3s,transform .3s}
.P-row.on .P-pin,.P-fx.on .P-pin{background:#D2332A;transform:scale(1.12)}
.P-mono{font:500 14px "Roboto Mono",monospace;color:#1A1E24}.P-dim{color:#8A847A}
.P .P-cpy{font:500 11px "Roboto Mono",monospace;padding:3px 8px;border-radius:6px;background:rgba(15,18,22,.08);color:#5E5A53;cursor:default}
.P-ok{display:inline-flex;align-items:center;gap:6px;padding:3px 10px;border-radius:999px;background:rgba(43,168,102,.14);color:#1F8A52;font-weight:800;font-size:13px}
.P-ok::before{content:"";width:7px;height:7px;border-radius:50%;background:#2BA866}
.P-lb{padding:3px 9px;border-radius:999px;background:rgba(15,18,22,.07);font-size:12.5px;font-weight:700;color:#5E5A53}.P-lr{background:rgba(210,51,42,.12);color:#B92A22}
.P-amt{font-size:22px;font-weight:800;letter-spacing:-.02em}.P-tok{padding:3px 9px;border-radius:6px;background:#26A17B;color:#fff;font-size:12.5px;font-weight:800}
.P .P-fl{display:grid;gap:8px;padding:0;margin:0}
.P .P-fx{display:flex;gap:14px;width:100%;padding:14px 16px;border-radius:16px;border:1px solid transparent;transition:background-color .3s,border-color .3s}
.P .P-fx:hover,.P .P-fx.on{background:#161B21;border-color:rgba(255,90,78,.35)}
.P-fx .P-pin{background:#232931;margin-top:2px}
.P-fx b{display:block;font-size:17px;font-weight:800;color:#F2EEE6}.P-fx em{display:block;margin-top:4px;font-style:normal;font-size:14.5px;line-height:1.55;color:#9C978D}
.P-gl{margin-top:clamp(56px,6vw,90px);padding-top:clamp(36px,4vw,52px);border-top:1px solid rgba(255,255,255,.08);display:grid;grid-template-columns:260px 1fr;gap:clamp(28px,4vw,64px)}
.P-glh p{margin-top:8px!important;font-size:15px;color:#8F8A81;line-height:1.55}
.P-terms{display:grid;grid-template-columns:repeat(2,1fr);gap:0 40px;margin:0}
.P-terms>div{padding:16px 0;border-bottom:1px solid rgba(255,255,255,.07)}
.P-terms dt{display:flex;align-items:center;gap:10px;font-size:16.5px;font-weight:800;color:#F2EEE6}
.P-terms dt::before{content:"";width:8px;height:9px;clip-path:""" + HEX + """;background:#FF5A4E}
.P-terms dd{margin:5px 0 0 18px;font-size:14.5px;line-height:1.55;color:#9C978D}
@media (max-width:1080px){.P-g{grid-template-columns:1fr}.P-tx{transform:none}}
@media (max-width:860px){.P-row{grid-template-columns:1fr;gap:6px;padding:12px 16px}.P-mono{font-size:13px}.P-txh em{font-size:11px}
.P-gl{grid-template-columns:1fr;gap:12px}.P-terms{grid-template-columns:1fr}.P .P-fx{padding:12px}}
"""
JS_QE = REVEAL + """
const rows = [...root.querySelectorAll('.P-row')], fx = [...root.querySelectorAll('.P-fx')]; let lock = -1, t = 0, cyc = 0;
const on = k => { rows.forEach((r, i) => r.classList.toggle('on', i === k)); fx.forEach((f, i) => f.classList.toggle('on', i === k)); };
fx.forEach((f, i) => { f.addEventListener('pointerenter', () => on(i)); f.addEventListener('focus', () => on(i)); f.addEventListener('click', () => { lock = i; clearInterval(t); on(i); }); });
rows.forEach((r, i) => r.addEventListener('pointerenter', () => on(i)));
root.querySelector('.P-g').addEventListener('pointerleave', () => on(lock));
new IntersectionObserver(es => { if (es[0].isIntersecting && !t && lock < 0 && !matchMedia('(prefers-reduced-motion:reduce)').matches) t = setInterval(() => { if (lock < 0) on(cyc++ % rows.length); }, 2400); }, { threshold:.4 }).observe(root.querySelector('.P-g'));
"""

# =====================================================================================
# QF: CTA (s9 design c)
# =====================================================================================
def cta():
    s9 = (SEC / 's9' / 'build.py').read_text(); ns = {'__file__': str(SEC / 's9' / 'build.py')}
    exec(s9[:s9.index("page('ga'")], ns)
    ns['OUT'] = HERE
    ns['ITEMS'].insert(1, ('Call us', P2, T2, ns['I_PHONE'], ''))
    ns['H2'] = 'Still have a question? Ask an investigator.'
    ns['LEAD'] = 'Tell us what happened. We review your case and explain what can be traced, what it costs and what to expect, with no false promises.'
    ns['BASE'] = ns['BASE'].replace('position:relative;overflow:hidden;isolation', 'box-sizing:border-box!important;position:relative;overflow:hidden;isolation', 1)
    ns['page']('qf', 'c', ns['C'])
    for f in (HERE / 'qf.html', HERE / 'qf-elementor.txt'):
        f.write_text(f.read_text().replace('id="get-help"', 'id="faq-cta"').replace('href="/contact', 'href="https://pcrmg.llc/contact'))

hero()
page('qb', HTML_QB, CSS_QB, JS_QB, 'faq-hub')
page('qc', HTML_QC, CSS_QC, JS_QC, 'myths')
page('qd', HTML_QD, CSS_QD, JS_QD, 'scam-quiz')
page('qe', HTML_QE, CSS_QE, JS_QE, 'read-a-transaction')
cta()
for p, n in [('qa', 'hero'), ('qb', 'questions'), ('qc', 'myths'), ('qd', 'quiz'), ('qe', 'transaction'), ('qf', 'cta')]:
    (SEC / f'pcrmg-faq-{n}.txt').write_text((HERE / f'{p}-elementor.txt').read_text())
print('ok')
