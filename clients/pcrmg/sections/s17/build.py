# Site footer, 3 designs: fa (case-file wordmark + trace line), fb (signal: red grid ticker + big phone + network canvas), fc (cream light with dark case card)
import pathlib
OUT = pathlib.Path(__file__).parent
LOGO = 'https://pcrmg.llc/wp-content/uploads/2026/12/a_clean_transparent_background_png_logo_graphic_de.png'
SITE = 'https://pcrmg.llc'
def url(p): return SITE + p
CONTACT = url('/contact-crypto-scam-recovery/')
SERVICES_URL = url('/cryptocurrency-scam-recovery-services/')
TEL, PHONE, EMAIL = 'tel:+13522195364', '+1 (352) 219-5364', 'support@pcrmg.llc'
TEL2, PHONE2 = 'tel:+19342013499', '+1 (934) 201-3499'
ADDR1, ADDR2 = 'Los Angeles, CA', '<span style="white-space:nowrap">90045-6726</span>'
BBB = 'https://www.bbb.org/us/ca/los-angeles/profile/investigator/premier-consulting-risk-management-group-llc-1216-1083734'
HEX = 'polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%)'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
UP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg>'
I_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'
I_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/></svg>'
I_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
I_SHIELD = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.2 7.5 9.5 4.3-1.3 7.5-4.9 7.5-9.5V6z"/><path d="m8.8 12 2.3 2.3 4.2-4.6"/></svg>'
I_DOWN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'

COMPANY = [('Home', '/home/'), ('About us', '/about-crypto-recovery-company/'), ('Recovery process', '/crypto-fraud-recovery-process/'),
           ('Blog', '/crypto-scam-recovery-blog/'), ('FAQ', '/crypto-scam-recovery-faqs/'), ('Contact', '/contact-crypto-scam-recovery/')]
SERVICES = ['Crypto tracing', 'Forensic reports', 'Exchange identification', 'Scam assessment', 'Law enforcement support',
            'Private investigations', 'Background checks', 'Risk management']
LEGAL = [('Privacy policy', '/privacy-policy/'), ('Terms and conditions', '/terms-and-conditions/'), ('Reviews', '/trust-pilot-review/')]
BLURB = ('Premier Consulting &amp; Risk Management Group traces stolen cryptocurrency and documents the evidence for exchanges, '
         'attorneys and law enforcement. Private investigations and risk management from Los Angeles.')
DISCLAIMER = ('PCRMG provides investigative, tracing and consulting services. We do not guarantee the recovery of funds: outcomes depend on '
              'the facts of each case and on action taken by exchanges, courts and law enforcement. We will never ask for your seed phrase or '
              'private keys. Be wary of anyone who promises guaranteed recovery for an upfront fee.')
LOGO_IMG = f'<a class="P-logo" href="{url("/home/")}" aria-label="PCRMG home"><img src="{LOGO}" alt="Premier Consulting &amp; Risk Management Group" width="220" height="56" loading="lazy" decoding="async"></a>'

def links(items):  return ''.join(f'<li><a href="{url(p)}">{t}</a></li>' for t, p in items)
def svc_links():    return ''.join(f'<li><a href="{SERVICES_URL}">{t}</a></li>' for t in SERVICES)
LEGAL_HTML = ''.join(f'<a href="{url(p)}">{t}</a>' for t, p in LEGAL)
COPY = '&copy; <span data-year>2026</span> Premier Consulting &amp; Risk Management Group, LLC. All rights reserved.'

BASE = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  box-sizing:border-box!important;position:relative;overflow:hidden;isolation:isolate;font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;background:#0F1216;-webkit-font-smoothing:antialiased}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h2,.P h3,.P p,.P ul,.P li{margin:0;padding:0}.P ul{list-style:none!important}.P li::marker{content:none}
.P a{text-decoration:none!important;color:inherit}
.P button{all:unset;box-sizing:border-box;cursor:pointer}
.P a:focus-visible,.P button:focus-visible,.P summary:focus-visible{outline:2px solid #FF5A4E!important;outline-offset:3px;border-radius:6px}
.P svg{fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.P-in{position:relative;max-width:1320px;margin:0 auto;padding:0 max(20px,4vw)}
.P-logo{display:inline-flex}.P-logo img{display:block;height:56px!important;width:auto!important;max-width:240px!important}
.P-k{display:block;margin:0 0 18px;font:500 12px/1 "Roboto Mono",monospace;letter-spacing:.04em;color:#8F8A81}
.P .P-ls a{display:inline-block;padding:7px 0;font-size:15px;font-weight:600;color:#C9C4BA;transition:color .2s,transform .25s cubic-bezier(.2,.7,.2,1)}
.P .P-ls a:hover{color:#fff;transform:translateX(4px)}
.P-cta{display:inline-flex;align-items:center;gap:12px;height:56px;padding:0 7px 0 24px;border-radius:999px;background:#D2332A;color:#fff!important;font-weight:700;font-size:16px;white-space:nowrap;box-shadow:0 16px 34px -16px rgba(210,51,42,.95);transition:background-color .25s}
.P-cta i{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta svg{width:18px;height:18px}.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P-bbb{display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:16px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.03);transition:border-color .25s,background-color .25s}
.P-bbb:hover{border-color:#D2332A;background:rgba(210,51,42,.08)}
.P-bbb b{flex:none;display:grid;place-items:center;width:44px;height:50px;clip-path:""" + HEX + """;background:#D2332A;color:#fff;font-size:15px;font-weight:800}
.P-bbb span{font-size:13.5px;line-height:1.45;color:#B4AFA5}.P-bbb strong{display:block;white-space:nowrap;font-size:15px;color:#F2EEE6}
.P-ct{display:grid;gap:14px}
.P .P-ct a,.P-ct div{display:flex;align-items:flex-start;gap:12px;font-size:15px;line-height:1.5;font-weight:600;color:#E4DFD6}
.P-ct svg{flex:none;width:38px;height:38px;padding:10px;border-radius:50%;border:1px solid rgba(255,255,255,.16);color:#FF5A4E;transition:background-color .25s,color .25s,border-color .25s}
.P .P-ct a:hover svg{background:#D2332A;border-color:#D2332A;color:#fff}
.P-ct small{display:block;font:500 11px/1.6 "Roboto Mono",monospace;color:#8F8A81}
.P-bot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 28px;padding:24px 0;border-top:1px solid rgba(255,255,255,.1);font-size:13.5px;color:#8F8A81}
.P-legal{display:flex;flex-wrap:wrap;gap:6px 22px}.P .P-legal a{color:#B4AFA5;transition:color .2s}.P .P-legal a:hover{color:#fff}
.P-disc{padding:0 0 28px;font-size:12.5px;line-height:1.7;color:#7E7970;max-width:1040px}
.P-top{display:grid;place-items:center;width:48px;height:54px;clip-path:""" + HEX + """;background:#1C2128;color:#F2EEE6;transition:background-color .25s,transform .3s}
.P-top svg{width:20px;height:20px}.P-top:hover{background:#D2332A;transform:translateY(-3px)}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}}
"""
COMMON_JS = """
const root = document.currentScript ? document.currentScript.previousElementSibling : null; const R = root && root.classList.contains('P') ? root : document.querySelector('.P'); if (!R) return;
R.querySelectorAll('[data-year]').forEach(n => n.textContent = new Date().getFullYear());
R.querySelectorAll('[data-top]').forEach(b => b.addEventListener('click', e => { e.preventDefault(); scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); }));
"""

def contact_block():
    return (f'<div class="P-ct"><a href="{TEL}">{I_PHONE}<span><small>Call</small>{PHONE}</span></a>'
            f'<a href="{TEL2}">{I_PHONE}<span><small>Call</small>{PHONE2}</span></a>'
            f'<a href="mailto:{EMAIL}">{I_MAIL}<span><small>Email</small>{EMAIL}</span></a>'
            f'<div>{I_PIN}<span><small>Office</small>{ADDR1} {ADDR2}</span></div></div>')
def bbb_card():
    return f'<a class="P-bbb" href="{BBB}" target="_blank" rel="noopener"><b>A+</b><span><strong>BBB accredited since 2019</strong>Verify our rating on BBB.org</span></a>'

# ---------------- FA: case-file wordmark ----------------
HTML_A = f"""<div class="P-grid" aria-hidden="true"></div>
<div class="P-in">
  <div class="P-band">
    <div><span class="P-k">Next step</span><h2 class="P-h">Lost crypto to a scam? Start with a case review.</h2></div>
    <div class="P-acts"><a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a><a class="P-call" href="{TEL}">{I_PHONE}<span><small>Or call</small>{PHONE}</span></a></div>
  </div>
  <div class="P-cols">
    <div class="P-brand">{LOGO_IMG}<p class="P-blurb">{BLURB}</p>{bbb_card()}</div>
    <nav aria-label="Company"><span class="P-k">Company</span><ul class="P-ls">{links(COMPANY)}</ul></nav>
    <nav aria-label="Services"><span class="P-k">Services</span><ul class="P-ls P-two">{svc_links()}</ul></nav>
    <div><span class="P-k">Contact</span>{contact_block()}</div>
  </div>
</div>
<div class="P-mark" aria-hidden="true"><svg viewBox="0 0 1200 230" preserveAspectRatio="xMidYMax meet"><text x="600" y="214" text-anchor="middle">PCRMG</text>
<path class="P-trace" d="M0 150 C 160 150 190 70 330 80 S 520 190 640 120 S 860 40 960 96 S 1110 150 1200 120"/>
<g class="P-dots"><circle cx="330" cy="80" r="6"/><circle cx="640" cy="120" r="6"/><circle cx="960" cy="96" r="6"/></g></svg></div>
<div class="P-in">
  <p class="P-disc">{DISCLAIMER}</p>
  <div class="P-bot"><span>{COPY}</span><div class="P-legal">{LEGAL_HTML}</div><a class="P-top" href="#" data-top aria-label="Back to top">{UP}</a></div>
</div>"""
CSS_A = """
.P{padding-top:clamp(64px,7vw,104px)}
.P-grid{position:absolute;inset:0;z-index:-1;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:56px 56px;-webkit-mask-image:radial-gradient(120% 70% at 50% 0,#000 20%,transparent 75%);mask-image:radial-gradient(120% 70% at 50% 0,#000 20%,transparent 75%)}
.P-band{display:flex;align-items:flex-end;justify-content:space-between;gap:32px 48px;flex-wrap:wrap;padding-bottom:clamp(44px,5vw,64px);border-bottom:1px solid rgba(255,255,255,.1)}
.P-h{max-width:640px;font-size:clamp(32px,4vw,54px)!important;line-height:1.04!important;font-weight:800!important;letter-spacing:-.035em;color:#F2EEE6!important;font-family:inherit!important}
.P-acts{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.P-call{display:inline-flex;align-items:center;gap:12px;font-weight:700;font-size:16px;color:#F2EEE6!important}
.P-call svg{width:48px;height:48px;padding:13px;border-radius:50%;border:1px solid rgba(255,255,255,.2);transition:background-color .25s,border-color .25s}
.P-call:hover svg{background:#D2332A;border-color:#D2332A}
.P-call small{display:block;font:500 11px "Roboto Mono",monospace;color:#8F8A81}
.P-cols{display:grid;grid-template-columns:1.3fr .7fr 1.55fr 1.05fr;gap:40px clamp(28px,4vw,64px);padding:clamp(48px,5vw,72px) 0 0}
.P-blurb{margin:22px 0 24px!important;max-width:400px;font-size:15px;line-height:1.7;color:#B4AFA5}
.P-brand .P-bbb{max-width:360px}
.P .P-two{display:grid;grid-template-columns:auto auto;justify-content:start;column-gap:22px}
.P-mark{position:relative;margin:clamp(24px,4vw,48px) auto -2px;max-width:1500px;padding:0 max(12px,2vw);pointer-events:none}
.P-mark svg{display:block;width:100%;height:auto;overflow:visible}
.P-mark text{font:800 270px "Manrope",sans-serif;letter-spacing:-12px;fill:none;stroke:rgba(242,238,230,.13);stroke-width:1.4}
.P-trace{stroke:#FF5A4E;stroke-width:2.4;fill:none;stroke-dasharray:14 12;filter:drop-shadow(0 0 6px rgba(255,90,78,.7));animation:P-flow 2.6s linear infinite}
.P-dots circle{fill:#0F1216;stroke:#FF5A4E;stroke-width:3;animation:P-pulse 2.6s ease-in-out infinite}
.P-dots circle:nth-child(2){animation-delay:.85s}.P-dots circle:nth-child(3){animation-delay:1.7s}
@keyframes P-flow{to{stroke-dashoffset:-52}}
@keyframes P-pulse{0%,100%{fill:#0F1216}45%{fill:#FF5A4E}}
.P-mark+.P-in{border-top:0}
@media (max-width:1080px){.P-cols{grid-template-columns:1fr 1fr}.P-brand{grid-column:1/-1}}
@media (max-width:640px){.P-band{align-items:flex-start}.P-acts{width:100%;flex-direction:column;align-items:stretch;gap:16px}.P-acts .P-cta{justify-content:space-between}
 .P-cols{grid-template-columns:1fr;gap:36px}.P-cols>nav:first-of-type .P-ls{display:grid;grid-template-columns:1fr 1fr;column-gap:24px}
 .P-bot{flex-direction:column;align-items:flex-start;position:relative;padding-right:64px}.P-top{position:absolute;right:0;top:22px}}
"""
JS_A = COMMON_JS

# ---------------- FB: signal ----------------
TICK = ''.join(f'<span>{t}</span><i></i>' for t in SERVICES)
def acc(title, inner, open_=False):
    return f'<details class="P-acc"{" open" if open_ else ""}><summary><span class="P-k">{title}</span>{I_DOWN}</summary>{inner}</details>'
HTML_B = f"""<div class="P-tick" aria-hidden="true"><div class="P-tr">{TICK}{TICK}</div></div>
<canvas class="P-cv" aria-hidden="true"></canvas>
<div class="P-in">
  <div class="P-main">
    <div class="P-lead">
      {LOGO_IMG}
      <span class="P-k P-kk">Talk to an investigator</span>
      <a class="P-big" href="{TEL}">{PHONE}</a>
      <a class="P-mail" href="mailto:{EMAIL}">{I_MAIL}{EMAIL}</a>
      <p class="P-addr">{I_PIN}{ADDR1} {ADDR2}</p>
      <div class="P-row"><a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a>{bbb_card()}</div>
    </div>
    <div class="P-nav">
      {acc('Company', f'<ul class="P-ls">{links(COMPANY)}</ul>')}
      {acc('Services', f'<ul class="P-ls">{svc_links()}</ul>')}
      {acc('Legal', '<ul class="P-ls">' + ''.join(f'<li><a href="{url(p)}">{t}</a></li>' for t, p in LEGAL) + '</ul>')}
    </div>
  </div>
  <p class="P-disc">{DISCLAIMER}</p>
  <div class="P-bot"><span>{COPY}</span><a class="P-top" href="#" data-top aria-label="Back to top">{UP}</a></div>
</div>"""
CSS_B = """
.P-tick{position:relative;overflow:hidden;height:46px;display:flex;align-items:center;background-color:#D2332A;background-image:linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px);background-size:18px 18px;background-position:center}
.P-tr{display:flex;align-items:center;gap:26px;width:max-content;padding-left:26px;animation:P-mq 42s linear infinite;font:500 13px "Roboto Mono",monospace;color:#fff;white-space:nowrap}
.P-tr i{width:9px;height:10px;clip-path:""" + HEX + """;background:#fff;opacity:.85}
.P-tick:hover .P-tr{animation-play-state:paused}
@keyframes P-mq{to{transform:translateX(-50%)}}
.P-cv{position:absolute;inset:46px 0 0;width:100%;height:calc(100% - 46px);z-index:-1;opacity:.75}
.P-main{display:grid;grid-template-columns:1.2fr 1fr;gap:48px clamp(40px,6vw,110px);padding:clamp(64px,7vw,100px) 0 clamp(48px,5vw,72px)}
.P-kk{margin:40px 0 10px}
.P .P-big{display:inline-block;font-size:clamp(32px,4.3vw,64px);line-height:1;white-space:nowrap;font-weight:800;letter-spacing:-.045em;color:#F2EEE6;background:linear-gradient(90deg,#F2EEE6 50%,#FF5A4E 50%) 100% 0/200% 100% no-repeat;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;background-position:0 0;transition:background-position .6s cubic-bezier(.2,.7,.2,1)}
.P .P-big:hover{background-position:-100% 0}
.P .P-mail,.P-addr{display:flex;align-items:center;gap:10px;margin-top:16px!important;font-size:17px;font-weight:600;color:#D9D4CB}
.P .P-mail:hover{color:#fff}.P-mail svg,.P-addr svg{width:20px;height:20px;color:#FF5A4E}
.P-addr{margin-top:10px!important;color:#B4AFA5;font-weight:500}
.P-row{display:flex;flex-wrap:wrap;align-items:center;gap:16px;margin-top:36px}
.P-row .P-bbb{padding:10px 16px 10px 10px}
.P-nav{display:grid;grid-template-columns:1fr 1.25fr .9fr;gap:32px;align-content:start;padding-top:8px}
.P-acc summary{display:flex;justify-content:space-between;align-items:center;list-style:none;cursor:default;pointer-events:none}
.P-acc summary::-webkit-details-marker{display:none}.P-acc summary svg{display:none;width:20px;height:20px;transition:transform .3s}
.P-acc .P-k{margin:0 0 14px}
.P-bot{position:relative}
@media (max-width:1080px){.P-main{grid-template-columns:1fr}}
@media (max-width:640px){
 .P-nav{grid-template-columns:1fr;gap:0;border-top:1px solid rgba(255,255,255,.1)}
 .P-acc{border-bottom:1px solid rgba(255,255,255,.1)}
 .P-acc summary{pointer-events:auto;cursor:pointer;padding:20px 2px}.P-acc summary svg{display:block;color:#8F8A81}.P-acc[open] summary svg{transform:rotate(180deg)}
 .P-acc .P-k{margin:0;font-size:13px;color:#F2EEE6}
 .P-acc .P-ls{display:grid;grid-template-columns:1fr 1fr;column-gap:16px;padding:0 2px 18px}
 .P-row{flex-direction:column;align-items:stretch}.P-row .P-cta{justify-content:space-between}
 .P-bot{padding-right:64px}.P-top{position:absolute;right:0;top:50%;margin-top:-27px}}
"""
JS_B = COMMON_JS + """
const mq = matchMedia('(max-width:640px)');
const sync = () => R.querySelectorAll('.P-acc').forEach(d => d.open = !mq.matches); sync(); mq.addEventListener('change', sync);
const cv = R.querySelector('.P-cv'), cx = cv.getContext('2d'); let W = 0, H = 0, pts = [], raf = 0, vis = false;
const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;
const size = () => { const d = Math.min(devicePixelRatio || 1, 2); W = cv.clientWidth; H = cv.clientHeight; cv.width = W * d; cv.height = H * d; cx.setTransform(d, 0, 0, d, 0, 0);
  const n = Math.round(Math.min(70, W * H / 16000)); pts = Array.from({ length: n }, (_, i) => ({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .22, vy: (Math.random() - .5) * .22, hot: i % 9 === 0 })); };
const hex = (x, y, r) => { cx.beginPath(); for (let k = 0; k < 6; k++) { const a = Math.PI / 3 * k + Math.PI / 6; cx[k ? 'lineTo' : 'moveTo'](x + r * Math.cos(a), y + r * Math.sin(a)); } cx.closePath(); };
const draw = () => { cx.clearRect(0, 0, W, H); const L = 150;
  for (let i = 0; i < pts.length; i++) { const p = pts[i]; if (!reduce) { p.x += p.vx; p.y += p.vy; if (p.x < 0 || p.x > W) p.vx *= -1; if (p.y < 0 || p.y > H) p.vy *= -1; }
    for (let j = i + 1; j < pts.length; j++) { const q = pts[j], dx = p.x - q.x, dy = p.y - q.y, d = Math.hypot(dx, dy); if (d < L) { const hot = p.hot || q.hot;
      cx.strokeStyle = hot ? `rgba(255,90,78,${(1 - d / L) * .55})` : `rgba(242,238,230,${(1 - d / L) * .12})`; cx.lineWidth = hot ? 1.2 : 1; cx.beginPath(); cx.moveTo(p.x, p.y); cx.lineTo(q.x, q.y); cx.stroke(); } } }
  pts.forEach(p => { hex(p.x, p.y, p.hot ? 4.5 : 2.4); cx.fillStyle = p.hot ? '#FF5A4E' : 'rgba(242,238,230,.35)'; cx.fill(); });
  if (vis && !reduce) raf = requestAnimationFrame(draw); };
new IntersectionObserver(es => { vis = es[0].isIntersecting; cancelAnimationFrame(raf); if (vis) draw(); }).observe(R);
size(); draw(); addEventListener('resize', () => { size(); draw(); });
"""

# ---------------- FC: cream light ----------------
HTML_C = f"""<div class="P-in">
  <div class="P-card">
    <svg class="P-hx" viewBox="0 0 200 230" aria-hidden="true"><path d="M100 4 196 59v112l-96 55-96-55V59z"/><path d="M100 44 161 79v72l-61 35-61-35V79z"/><path d="M100 84 126 99v32l-26 15-26-15V99z"/></svg>
    <div class="P-ct1"><span class="P-k">Case review</span><h2 class="P-h">Tell us what happened. An investigator reviews every case.</h2></div>
    <div class="P-acts"><a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a><div class="P-calls"><a class="P-call" href="{TEL}">{I_PHONE}{PHONE}</a><a class="P-call" href="{TEL2}">{I_PHONE}{PHONE2}</a></div></div>
  </div>
  <div class="P-cols">
    <div class="P-brand">{LOGO_IMG}<p class="P-blurb">{BLURB}</p></div>
    <nav aria-label="Company"><span class="P-k">Company</span><ul class="P-ls">{links(COMPANY)}</ul></nav>
    <nav aria-label="Services"><span class="P-k">Services</span><ul class="P-ls">{svc_links()}</ul></nav>
    <div><span class="P-k">Contact</span>{contact_block()}</div>
  </div>
  <div class="P-facts">
    <a class="P-f" href="{BBB}" target="_blank" rel="noopener"><b>A+</b><span><strong>BBB rating</strong>Accredited since 2019</span></a>
    <div class="P-f"><b class="P-ic">{I_PIN}</b><span><strong>Los Angeles, CA</strong>Office: 90045-6726</span></div>
    <div class="P-f"><b class="P-ic">{I_SHIELD}</b><span><strong>No seed phrases, ever</strong>We never ask for your private keys</span></div>
  </div>
  <p class="P-disc">{DISCLAIMER}</p>
  <div class="P-bot"><span>{COPY}</span><div class="P-legal">{LEGAL_HTML}</div><a class="P-top" href="#" data-top aria-label="Back to top">{UP}</a></div>
</div>"""
CSS_C = """
.P{background:#F2EEE6;color:#1A1E24;padding-top:clamp(56px,6vw,96px)}
.P-k{color:#7A746A}
.P-card{position:relative;overflow:hidden;display:grid;grid-template-columns:1fr auto;align-items:end;gap:28px 48px;padding:clamp(32px,4vw,56px);border-radius:28px;background:#0F1216;color:#F2EEE6}
.P .P-hx{position:absolute;right:-120px;top:50%;width:300px;height:345px;transform:translateY(-50%);stroke:rgba(255,90,78,.35);stroke-width:1.2;pointer-events:none}
.P-hx path:nth-child(2){stroke:rgba(255,90,78,.22)}.P-hx path:nth-child(3){fill:rgba(210,51,42,.25);stroke:#FF5A4E}
.P-card .P-k{color:#FF8F86}
.P-h{position:relative;max-width:640px;font-size:clamp(28px,3.4vw,46px)!important;line-height:1.08!important;font-weight:800!important;letter-spacing:-.03em;color:#F2EEE6!important;font-family:inherit!important}
.P-acts{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:14px}
.P-calls{display:flex;flex-wrap:wrap;gap:8px 20px}.P .P-call{display:inline-flex;align-items:center;gap:10px;padding-left:6px;font-weight:700;color:#F2EEE6}.P .P-call:hover{color:#FF8F86}.P-call svg{width:18px;height:18px;color:#FF5A4E}
.P-cols{display:grid;grid-template-columns:1.3fr .8fr 1fr 1.05fr;gap:40px clamp(28px,4vw,64px);padding:clamp(52px,5vw,76px) 0 clamp(40px,4vw,56px)}
.P-brand .P-logo{padding:12px 18px;border-radius:16px;background:#0F1216}.P-blurb{margin:22px 0 0!important;max-width:380px;font-size:15px;line-height:1.7;color:#4D4A45}
.P .P-ls a{color:#2A2E35}.P .P-ls a:hover{color:#D2332A}
.P .P-ct a,.P-ct div{color:#1A1E24}.P-ct svg{border-color:rgba(15,18,22,.16);color:#D2332A}.P-ct small{color:#7A746A}
.P-facts{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding-bottom:36px}
.P-f{display:flex;align-items:center;gap:14px;padding:16px 18px;border-radius:18px;background:#fff;border:1px solid rgba(15,18,22,.08);transition:border-color .25s,transform .3s cubic-bezier(.2,.7,.2,1)}
a.P-f:hover{border-color:#D2332A;transform:translateY(-2px)}
.P-f b{flex:none;display:grid;place-items:center;width:44px;height:50px;clip-path:""" + HEX + """;background:#D2332A;color:#fff;font-size:15px;font-weight:800}
.P-f b.P-ic{background:#0F1216}.P-f b svg{width:20px;height:20px;color:#fff}
.P-f span{font-size:13.5px;line-height:1.45;color:#5E5A53}.P-f strong{display:block;font-size:15px;color:#1A1E24}
.P-disc{color:#7A746A}
.P-bot{border-top-color:rgba(15,18,22,.12);color:#6E695F}.P .P-legal a{color:#3E3B36}.P .P-legal a:hover{color:#D2332A}
.P-top{background:#0F1216}
@media (max-width:1080px){.P-cols{grid-template-columns:1fr 1fr}.P-brand{grid-column:1/-1}.P-card{grid-template-columns:1fr}}
@media (max-width:640px){.P-card{border-radius:22px}.P-acts{align-items:stretch}.P-acts .P-cta{justify-content:space-between}
 .P-cols{gap:34px 20px}.P-cols>div:last-child{grid-column:1/-1}
 .P-facts{grid-template-columns:1fr}
 .P-bot{flex-direction:column;align-items:flex-start;position:relative;padding-right:64px}.P-top{position:absolute;right:0;top:22px}}
@media (max-width:380px){.P-cols{grid-template-columns:1fr}}
"""
JS_C = COMMON_JS

FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">"""

def page(P, html, css, js):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
{FONTS}
<style>{BASE}{css}</style>
<footer class="P" id="site-footer">
{html}
</footer>
<script>(()=>{{{js}}})();</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'P-", f"'{P}-"), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), (' P-', f' {P}-'),
                 ("contains('P')", f"contains('{P}')"), ("querySelector('.P')", f"querySelector('.{P}')"), (".P'", f".{P}'")]:
        block = block.replace(a, b)
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')
    filler = '<div style="height:420px;background:#0F1216;color:#555;font:600 20px sans-serif;display:grid;place-items:center">Page content above the footer</div>'
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body style="margin:0;background:#fff">\n{filler}\n{block}\n</body></html>\n')

page('fa', HTML_A, CSS_A, JS_A)
page('fb', HTML_B, CSS_B, JS_B)
page('fc', HTML_C, CSS_C, JS_C)
print('ok')
