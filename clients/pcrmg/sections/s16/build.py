# Site header, 3 designs: ha (glass bar + utility strip + drawer), hb (floating pill + sheet), hc (solid bar + mega menu + fullscreen overlay)
import pathlib, math
OUT = pathlib.Path(__file__).parent
LOGO = 'https://pcrmg.llc/wp-content/uploads/2026/12/a_clean_transparent_background_png_logo_graphic_de.png'
SITE = 'https://pcrmg.llc'
NAV = [('Home', '/home/'), ('About company', '/about-crypto-recovery-company/'), ('Our services', '/cryptocurrency-scam-recovery-services/'),
       ('Recovery process', '/crypto-fraud-recovery-process/'), ('Blog', '/crypto-scam-recovery-blog/'), ('FAQ', '/crypto-scam-recovery-faqs/'), ('Contact us', '/contact-crypto-scam-recovery/')]
CONTACT = SITE + '/contact-crypto-scam-recovery/'
TEL, PHONE, EMAIL = 'tel:+13522195364', '+1 (352) 219-5364', 'support@pcrmg.llc'
TEL2, PHONE2 = 'tel:+19342013499', '+1 (934) 201-3499'
BBB = 'https://www.bbb.org/us/ca/los-angeles/profile/investigator/premier-consulting-risk-management-group-llc-1216-1083734'
HEX = 'polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%)'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'
I_MAIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/></svg>'
I_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
I_DOWN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
def url(p): return SITE + p
LOGO_IMG = f'<a class="P-logo" href="{url("/home/")}" aria-label="PCRMG home"><img src="{LOGO}" alt="Premier Consulting &amp; Risk Management Group" width="200" height="46" decoding="async"></a>'
CTA = f'<a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a>'

BASE = """
.P{position:fixed!important;top:0;left:0;right:0;z-index:9990;font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;-webkit-font-smoothing:antialiased}
.admin-bar .P{top:32px}@media (max-width:782px){.admin-bar .P{top:46px}}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P ul,.P li,.P p{margin:0;padding:0;list-style:none!important}.P li::marker{content:none}
.P a{text-decoration:none!important;color:inherit}
.P button{all:unset;box-sizing:border-box;cursor:pointer}
.P a:focus-visible,.P button:focus-visible{outline:2px solid #fff!important;outline-offset:3px;border-radius:8px}
.P-logo{display:flex;align-items:center;flex:none}
.P-logo img{display:block;height:46px!important;width:auto!important;max-width:220px!important;transition:height .35s cubic-bezier(.2,.7,.2,1)}
.P-cta{display:inline-flex;align-items:center;gap:10px;height:48px;padding:0 6px 0 20px;border-radius:999px;background:#D2332A;color:#fff!important;font-weight:700;font-size:15px;white-space:nowrap;box-shadow:0 14px 30px -14px rgba(210,51,42,.9);transition:background-color .25s}
.P-cta i{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}
.P .P-burger{display:none!important;position:relative;width:48px;height:48px;border-radius:50%!important;border:1px solid rgba(255,255,255,.2)!important;background:rgba(15,18,22,.4)!important}
.P .P-burger i{position:absolute;left:14px;right:14px;height:2px;border-radius:2px;background:#F2EEE6;transition:transform .35s cubic-bezier(.2,.7,.2,1),top .35s}
.P .P-burger i:first-child{top:19px}.P .P-burger i:last-child{top:27px}
.P.open .P-burger i:first-child{top:23px;transform:rotate(45deg)}.P.open .P-burger i:last-child{top:23px;transform:rotate(-45deg)}
@media (max-width:1180px){.P-nav,.P-desk{display:none!important}.P .P-burger{display:block!important}}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}}
"""
COMMON_JS = """
const root = document.querySelector('.P'); if (!root) return;
const here = location.pathname.replace(/\\/+$/, '/') || '/';
root.querySelectorAll('a[data-nav]').forEach(a => { const p = new URL(a.href).pathname; if (p === here || (p === '/home/' && here === '/')) { a.classList.add('on'); a.setAttribute('aria-current', 'page'); } });
const btn = root.querySelector('.P-burger'), menu = root.querySelector('.P-menu');
const setOpen = o => { root.classList.toggle('open', o); btn.setAttribute('aria-expanded', o); btn.setAttribute('aria-label', o ? 'Close menu' : 'Open menu'); menu.toggleAttribute('inert', !o); document.documentElement.style.overflow = o && root.dataset.lock ? 'hidden' : ''; if (o) setTimeout(() => menu.querySelector('a').focus({ preventScroll: true }), 300); };
menu.setAttribute('inert', '');
btn.addEventListener('click', () => setOpen(!root.classList.contains('open')));
addEventListener('keydown', e => { if (e.key === 'Escape' && root.classList.contains('open')) { setOpen(false); btn.focus(); } });
menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setOpen(false)));
matchMedia('(min-width:1181px)').addEventListener('change', e => e.matches && setOpen(false));
let last = scrollY; const onScroll = () => { const y = scrollY; root.classList.toggle('scrolled', y > 24);
  if (root.dataset.hide) root.classList.toggle('hid', y > last && y > 160 && !root.classList.contains('open')); last = y; onS && onS(y); };
let onS = null;
"""
def nav_links(cls=''):
    return ''.join(f'<li><a data-nav href="{url(p)}"{cls}>{t}</a></li>' for t, p in NAV)

# ---------------- HA ----------------
HTML_A = (f'<div class="P-util"><div class="P-w"><span class="P-bbb"><i></i>BBB accredited since 2019, A+ rating</span><span class="P-uc"><a href="{TEL}">{I_PHONE}{PHONE}</a><a href="{TEL2}">{I_PHONE}{PHONE2}</a><a href="mailto:{EMAIL}">{I_MAIL}{EMAIL}</a><span>{I_PIN}Los Angeles, CA</span></span></div></div>'
          f'<div class="P-bar"><div class="P-w">{LOGO_IMG}<nav class="P-nav" aria-label="Main"><ul>{nav_links()}</ul><span class="P-ind" aria-hidden="true"></span></nav>'
          f'<div class="P-right"><span class="P-tel P-desk">{I_PHONE}<span><a href="{TEL}" aria-label="Call {PHONE}">{PHONE}</a><a href="{TEL2}" aria-label="Call {PHONE2}">{PHONE2}</a></span></span><span class="P-desk">{CTA}</span>'
          f'<a class="P-cta P-mcta" href="{CONTACT}"><span class="P-lg">Submit your case</span><span class="P-sm">Submit case</span> <i>{ARROW}</i></a>'
          '<button class="P-burger" type="button" aria-expanded="false" aria-controls="P-menu" aria-label="Open menu"><i></i><i></i></button></div></div></div>'
          f'<div class="P-scrim" aria-hidden="true"></div><div class="P-menu" id="P-menu"><nav aria-label="Mobile"><ul>' + ''.join(
              f'<li style="--i:{i}"><a data-nav href="{url(p)}">{t}<em>{ARROW}</em></a></li>' for i, (t, p) in enumerate(NAV)) +
          f'</ul></nav><div class="P-mf">{CTA}<a class="P-mc" href="{TEL}">{I_PHONE}{PHONE}</a><a class="P-mc" href="{TEL2}">{I_PHONE}{PHONE2}</a><a class="P-mc" href="mailto:{EMAIL}">{I_MAIL}{EMAIL}</a>'
          f'<a class="P-mb" href="{BBB}" target="_blank" rel="noopener"><b>A+</b><span>BBB accredited since 2019</span></a></div></div>')
CSS_A = """
.P-w{max-width:1320px;margin:0 auto;padding:0 max(20px,4vw);display:flex;align-items:center;gap:24px}
.P-util{height:38px;background-color:#D2332A;background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:18px 18px;background-position:center;font-size:13px;color:#fff;overflow:hidden;transition:height .35s cubic-bezier(.2,.7,.2,1),opacity .3s}
.P-util .P-w{height:100%;justify-content:space-between}
.P-bbb{display:inline-flex;align-items:center;gap:9px;font:500 12px "Roboto Mono",monospace;color:#fff}
.P-bbb i{width:9px;height:10px;clip-path:""" + HEX + """;background:#fff}
.P-uc{display:inline-flex;gap:22px}.P-uc>*{display:inline-flex;align-items:center;gap:7px}.P-uc a:hover{color:#fff}.P-uc svg{width:14px;height:14px}
.P.scrolled .P-util{height:0;opacity:0}
.P-bar{position:relative;background:#0F1216;box-shadow:0 1px 0 rgba(255,255,255,.07);transition:background-color .35s,box-shadow .35s,backdrop-filter .35s}
body:has(section.xa,section.xb,section.xc) .P:not(.scrolled):not(.open) .P-bar{background:transparent;box-shadow:none}
.P-sp{display:block;height:124px;width:100vw;max-width:none;margin-left:calc(50% - 50vw);background:#0F1216;pointer-events:none}
body:has(section.xa,section.xb,section.xc) .P-sp{display:none}
@media (max-width:1180px){.P-sp{height:72px}}
.P .P-nav a{color:#D9D4CB!important}.P .P-nav a:hover,.P .P-nav a.on{color:#fff!important}.P .P-tel,.P .P-uc a,.P .P-uc span,.P .P-menu a{color:#F2EEE6!important}.P .P-menu nav a.on{color:#FF5A4E!important}
.P-bar .P-w{height:86px;transition:height .35s cubic-bezier(.2,.7,.2,1)}
.P.scrolled .P-bar,.P.open .P-bar{background:rgba(15,18,22,.97);backdrop-filter:blur(16px) saturate(140%);-webkit-backdrop-filter:blur(16px) saturate(140%);box-shadow:0 1px 0 rgba(255,255,255,.07),0 20px 40px -30px rgba(0,0,0,.9)}
.P.scrolled .P-bar .P-w{height:70px}.P.scrolled .P-logo img{height:40px!important}
.P-nav{position:relative;margin:0 auto}
.P-nav ul{display:flex;gap:4px}
.P-nav a{position:relative;display:block;padding:12px 14px;font-size:15px;font-weight:600;color:#D9D4CB;transition:color .25s}
.P .P-nav a{white-space:nowrap}@media (max-width:1560px){.P .P-tel.P-desk{display:none}}@media (max-width:1320px){.P .P-nav a{padding:12px 10px;font-size:14.5px}.P .P-nav ul{gap:0}}
.P-nav a:hover,.P-nav a.on{color:#fff}
.P-ind{position:absolute;left:0;bottom:2px;height:2px;width:0;border-radius:2px;background:#FF5A4E;box-shadow:0 0 12px rgba(255,90,78,.8);transition:transform .45s cubic-bezier(.2,.7,.2,1),width .45s cubic-bezier(.2,.7,.2,1),opacity .3s;opacity:0}
.P-ind::after{content:"";position:absolute;left:50%;top:-4px;width:8px;height:9px;margin-left:-4px;clip-path:""" + HEX + """;background:#FF5A4E}
.P-right{display:flex;align-items:center;gap:18px;margin-left:auto}
.P-nav+.P-right{margin-left:0}
.P-tel{display:inline-flex;align-items:center;gap:10px;font-weight:700;font-size:15px;color:#F2EEE6!important}
.P-tel svg{width:40px;height:40px;padding:11px;border-radius:50%;border:1px solid rgba(255,255,255,.2);transition:background-color .25s,border-color .25s}
.P-tel:hover svg{background:#D2332A;border-color:#D2332A}
.P-tel small{display:block;font:500 11px "Roboto Mono",monospace;color:#8F8A81}
.P .P-tel>span{display:flex;flex-direction:column;gap:1px;line-height:1.25}.P .P-tel>span a{font-size:14px;font-weight:700;white-space:nowrap;color:#F2EEE6!important;text-decoration:none}.P .P-tel>span a:hover{color:#FF5A4E!important}
.P-scrim{position:fixed;inset:0;z-index:-1;background:rgba(5,6,8,.6);opacity:0;pointer-events:none;transition:opacity .4s}
.P.open .P-scrim{opacity:1;pointer-events:auto}
.P-menu{position:fixed;top:0;right:0;bottom:0;width:min(88vw,420px);z-index:-1;display:flex;flex-direction:column;padding:110px 24px 28px;background:#12161B;border-left:1px solid rgba(255,255,255,.08);transform:translateX(102%);transition:transform .5s cubic-bezier(.2,.7,.2,1);overflow-y:auto}
.P.open .P-menu{transform:none}
.P-menu li{opacity:0;transform:translateX(24px);transition:opacity .4s calc(.12s + var(--i)*.05s),transform .5s cubic-bezier(.2,.7,.2,1) calc(.12s + var(--i)*.05s)}
.P.open .P-menu li{opacity:1;transform:none}
.P-menu nav a{display:flex;align-items:center;justify-content:space-between;padding:15px 4px;border-bottom:1px solid rgba(255,255,255,.08);font-size:22px;font-weight:800;letter-spacing:-.02em}
.P-menu nav a.on{color:#FF5A4E}.P-menu em svg{width:18px;height:18px;color:#8F8A81}
.P-mf{display:grid;gap:10px;margin-top:auto;padding-top:28px}
.P-mf .P-cta{justify-content:space-between;height:54px}
.P-mc{display:flex;align-items:center;gap:10px;height:50px;padding:0 18px;border-radius:999px;border:1px solid rgba(255,255,255,.14);font-weight:600;font-size:15px}
.P-mb{display:flex;align-items:center;gap:12px;margin-top:6px;font-size:13.5px;color:#B4AFA5}
.P-mb b{display:grid;place-items:center;width:38px;height:42px;clip-path:""" + HEX + """;background:#D2332A;color:#fff;font-size:13px}
@media (max-width:1180px){.P-util{display:none}.P-bar .P-w{height:72px}.P.scrolled .P-bar .P-w{height:64px}.P-logo img{height:40px!important}.P.scrolled .P-logo img{height:36px!important}}
.P .P-mcta{display:none}.P-mcta .P-sm{display:none}
@media (max-width:1180px){.P .P-mcta{display:inline-flex}.P-right{gap:10px}}
@media (max-width:560px){.P .P-mcta{height:44px;padding:0 4px 0 16px;gap:8px;font-size:14px}.P-mcta i{width:34px;height:34px}.P-mcta .P-lg{display:none}.P-mcta .P-sm{display:inline}.P .P-burger{width:44px;height:44px}.P .P-burger i{left:13px;right:13px}.P .P-burger i:first-child{top:17px}.P .P-burger i:last-child{top:25px}.P.open .P-burger i:first-child,.P.open .P-burger i:last-child{top:21px}.P-bar .P-w{gap:10px}.P-logo img{height:34px!important;max-width:calc(100vw - 210px)!important;object-fit:contain;object-position:left}.P.scrolled .P-logo img{height:32px!important}}
@media (max-width:370px){.P .P-mcta{padding:0 16px}.P-mcta i{display:none}}
"""
JS_A = COMMON_JS + """
const nav = root.querySelector('.P-nav'), ind = root.querySelector('.P-ind');
const move = a => { if (!a) { ind.style.opacity = 0; return; } const r = a.getBoundingClientRect(), n = nav.getBoundingClientRect();
  ind.style.opacity = 1; ind.style.width = (r.width - 28) + 'px'; ind.style.transform = `translateX(${r.left - n.left + 14}px)`; };
const act = () => nav.querySelector('a.on');
nav.querySelectorAll('a').forEach(a => { a.addEventListener('pointerenter', () => move(a)); a.addEventListener('focus', () => move(a)); });
nav.addEventListener('pointerleave', () => move(act())); addEventListener('resize', () => move(act()));
document.fonts && document.fonts.ready.then(() => move(act())); move(act());
root.querySelector('.P-scrim').addEventListener('click', () => setOpen(false));
root.dataset.lock = 1;
addEventListener('scroll', onScroll, { passive: true }); onScroll();
const sp = root.nextElementSibling;
const fit = () => { if (!sp || getComputedStyle(sp).display === 'none') return;
  const H = (matchMedia('(max-width:1180px)').matches ? 72 : 124) + (parseFloat(getComputedStyle(root).top) || 0);
  sp.style.height = '0px'; sp.style.marginTop = '0px'; sp.style.marginBottom = '0px';
  const wrap = sp.closest('[data-elementor-type="header"]') || sp.closest('.elementor-location-header') || sp.parentElement;
  const top = sp.getBoundingClientRect().top + scrollY, below = wrap.getBoundingClientRect().bottom - sp.getBoundingClientRect().bottom;
  sp.style.marginTop = -(top - (parseFloat(getComputedStyle(root).top) || 0)) + 'px';
  sp.style.height = (H - (parseFloat(getComputedStyle(root).top) || 0)) + 'px'; sp.style.marginBottom = -Math.max(0, below) + 'px'; };
const bodyBg = getComputedStyle(document.body).backgroundColor;
const solid = el => { for (; el && el !== document.body && el !== document.documentElement; el = el.parentElement) { const c = getComputedStyle(el); if (c.backgroundImage !== 'none' || (c.backgroundColor !== bodyBg && !/rgba\\(0, 0, 0, 0\\)|transparent/.test(c.backgroundColor))) return true; } return false; };
const close = () => { if (!sp || getComputedStyle(sp).display === 'none' || scrollY > 2) return; const hb = root.getBoundingClientRect().bottom; let gap = 0;
  for (let y = Math.ceil(hb) + 1; y < hb + 64; y += 2) { const el = document.elementFromPoint(innerWidth / 2, y); if (!el || root.contains(el) || el === sp) continue; if (solid(el)) { gap = Math.max(0, Math.floor(y - hb - 1)); break; } }
  if (gap) sp.style.marginBottom = (parseFloat(sp.style.marginBottom) || 0) - gap + 'px'; };
const run = () => { fit(); requestAnimationFrame(close); };
run(); addEventListener('resize', run); addEventListener('load', () => { run(); setTimeout(run, 600); });
"""

# ---------------- HB ----------------
HTML_B = (f'<div class="P-pill">{LOGO_IMG}<nav class="P-nav" aria-label="Main"><span class="P-hl" aria-hidden="true"></span><ul>{nav_links()}</ul></nav>'
          f'<div class="P-right"><a class="P-tel P-desk" href="{TEL}" aria-label="Call {PHONE}">{I_PHONE}</a><span class="P-desk">{CTA}</span>'
          '<button class="P-burger" type="button" aria-expanded="false" aria-controls="P-menu" aria-label="Open menu"><i></i><i></i></button></div></div>'
          '<div class="P-menu" id="P-menu"><nav aria-label="Mobile"><ul>' + ''.join(
              f'<li style="--i:{i}"><a data-nav href="{url(p)}"><span>{t}</span></a></li>' for i, (t, p) in enumerate(NAV)) +
          f'</ul></nav><div class="P-mf">{CTA}<a class="P-mc" href="{TEL}">{I_PHONE}Call {PHONE}</a></div></div>')
CSS_B = """
.P{padding:16px max(12px,2vw) 0;transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.P.hid{transform:translateY(-130%)}
.P-pill{position:relative;display:flex;align-items:center;gap:20px;max-width:1240px;margin:0 auto;height:72px;padding:0 10px 0 22px;border-radius:999px;
  background:rgba(18,22,27,.62);border:1px solid rgba(255,255,255,.1);backdrop-filter:blur(18px) saturate(150%);-webkit-backdrop-filter:blur(18px) saturate(150%);
  box-shadow:0 24px 60px -30px rgba(0,0,0,.95),inset 0 1px 0 rgba(255,255,255,.06);transition:background-color .35s,height .35s}
.P.scrolled .P-pill{background:rgba(14,17,21,.86);height:64px}
.P-pill::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;pointer-events:none;background:linear-gradient(90deg,rgba(255,90,78,.55),transparent 25%,transparent 75%,rgba(255,90,78,.35));-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.P-logo img{height:40px!important}
.P-nav{position:relative;margin:0 auto}
.P-nav ul{position:relative;display:flex;gap:2px}
.P-nav a{display:block;padding:10px 16px;border-radius:999px;font-size:14.5px;font-weight:600;color:#C9C4BA;transition:color .25s}
.P-nav a:hover,.P-nav a.on{color:#fff}
.P-nav a.on::after{content:"";display:block;width:5px;height:5px;margin:3px auto -8px;border-radius:50%;background:#FF5A4E}
.P-hl{position:absolute;left:0;top:0;height:100%;width:0;border-radius:999px;background:rgba(255,255,255,.08);opacity:0;transition:transform .4s cubic-bezier(.2,.7,.2,1),width .4s cubic-bezier(.2,.7,.2,1),opacity .25s}
.P-right{display:flex;align-items:center;gap:10px}
.P-tel{display:grid;place-items:center;width:48px;height:48px;border-radius:50%;border:1px solid rgba(255,255,255,.16);color:#F2EEE6!important;transition:background-color .25s,border-color .25s}
.P-tel:hover{background:#D2332A;border-color:#D2332A}
.P-menu{max-width:1240px;margin:10px auto 0;padding:14px;border-radius:28px;background:rgba(18,22,27,.96);border:1px solid rgba(255,255,255,.1);backdrop-filter:blur(18px);
  box-shadow:0 40px 80px -30px rgba(0,0,0,.95);transform-origin:50% 0;transform:translateY(-10px) scale(.97);opacity:0;visibility:hidden;transition:opacity .3s,transform .45s cubic-bezier(.2,.7,.2,1),visibility 0s .45s}
.P.open .P-menu{opacity:1;transform:none;visibility:visible;transition:opacity .3s,transform .45s cubic-bezier(.2,.7,.2,1)}
.P-menu ul{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.P-menu li{opacity:0;transform:translateY(8px);transition:opacity .35s calc(.08s + var(--i)*.04s),transform .45s cubic-bezier(.2,.7,.2,1) calc(.08s + var(--i)*.04s)}
.P.open .P-menu li{opacity:1;transform:none}
.P-menu nav a{display:flex;align-items:center;min-height:58px;padding:0 18px;border-radius:18px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.06);font-size:16.5px;font-weight:700}
.P-menu nav a.on{background:rgba(210,51,42,.16);border-color:rgba(255,90,78,.45)}
.P-mf{display:grid;gap:8px;margin-top:12px}.P-mf .P-cta{justify-content:space-between;height:56px}
.P-mc{display:flex;align-items:center;justify-content:center;gap:10px;height:52px;border-radius:999px;border:1px solid rgba(255,255,255,.14);font-weight:700;font-size:15px}
@media (max-width:1180px){.P-pill{height:64px;padding:0 8px 0 18px}.P-logo img{height:36px!important}.P-right{margin-left:auto}}
@media (max-width:420px){.P-menu ul{grid-template-columns:1fr}}
"""
JS_B = COMMON_JS + """
const ul = root.querySelector('.P-nav ul'), hl = root.querySelector('.P-hl');
ul.querySelectorAll('a').forEach(a => a.addEventListener('pointerenter', () => { hl.style.opacity = 1; hl.style.width = a.offsetWidth + 'px'; hl.style.transform = `translateX(${a.parentNode.offsetLeft}px)`; }));
ul.addEventListener('pointerleave', () => hl.style.opacity = 0);
document.addEventListener('click', e => { if (root.classList.contains('open') && !root.contains(e.target)) setOpen(false); });
root.dataset.hide = 1;
addEventListener('scroll', onScroll, { passive: true }); onScroll();
"""

# ---------------- HC ----------------
SVC = [('Crypto fraud', ['Crypto tracing', 'Forensic reports', 'Exchange identification', 'Scam assessment', 'Law enforcement support']),
       ('Investigations & risk', ['Private investigations', 'Background checks', 'Risk management', 'Threat & fraud assessment'])]
def roll(t): return f'<span class="P-rl"><span>{t}</span><span aria-hidden="true">{t}</span></span>'
NAV_C = ''
for t, p in NAV:
    if t == 'Our services':
        NAV_C += (f'<li class="P-has"><a data-nav href="{url(p)}">{roll(t)}</a><button class="P-dd" type="button" aria-expanded="false" aria-controls="P-mega" aria-label="Show services">{I_DOWN}</button>'
                  '<div class="P-mega" id="P-mega"><div class="P-mg">' + ''.join(
                      f'<div><span class="P-mh">{h}</span><ul>' + ''.join(f'<li><a href="{url(p)}">{s}</a></li>' for s in items) + '</ul></div>' for h, items in SVC) +
                  f'<a class="P-mcard" href="{CONTACT}"><span class="P-mk"></span><b>Not sure which service fits?</b><span>Tell us what happened. An investigator reviews your case and recommends the next step.</span><em>Submit your case {ARROW}</em></a></div></div></li>')
    else:
        NAV_C += f'<li><a data-nav href="{url(p)}">{roll(t)}</a></li>'
BIG = NAV
HTML_C = (f'<div class="P-bar"><div class="P-w">{LOGO_IMG}<nav class="P-nav" aria-label="Main"><ul>{NAV_C}</ul></nav>'
          f'<div class="P-right"><a class="P-tel P-desk" href="{TEL}"><small>Talk to an investigator</small><b>{PHONE}</b></a><span class="P-desk">{CTA}</span>'
          '<button class="P-burger" type="button" aria-expanded="false" aria-controls="P-menu" aria-label="Open menu"><i></i><i></i></button></div></div><i class="P-prog" aria-hidden="true"></i></div>'
          '<div class="P-menu" id="P-menu"><div class="P-glow" aria-hidden="true"></div><nav aria-label="Mobile"><ul>' + ''.join(
              f'<li style="--i:{i}"><a data-nav href="{url(p)}"><span>{t}</span>{ARROW}</a></li>' for i, (t, p) in enumerate(BIG)) +
          f'</ul></nav><div class="P-mf"><a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a><div class="P-mrow"><a href="{TEL}">{I_PHONE}<span><small>Call</small>{PHONE}</span></a>'
          f'<a href="mailto:{EMAIL}">{I_MAIL}<span><small>Email</small>{EMAIL}</span></a></div>'
          f'<a class="P-mb" href="{BBB}" target="_blank" rel="noopener"><b>A+</b><span>BBB accredited since 2019 · Los Angeles, CA</span></a></div></div>')
CSS_C = """
.P-w{max-width:1360px;margin:0 auto;padding:0 max(20px,3vw);height:80px;display:flex;align-items:center;gap:28px;transition:height .35s}
.P-bar{position:relative;background:linear-gradient(180deg,rgba(10,12,15,.92),rgba(10,12,15,.78));backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid rgba(255,255,255,.08);transition:background-color .35s}
.P.scrolled .P-w{height:68px}.P.scrolled .P-logo img{height:40px!important}
.P-prog{position:absolute;left:0;bottom:-1px;height:2px;width:100%;background:linear-gradient(90deg,#FF5A4E,#F2A93B);transform:scaleX(0);transform-origin:0 50%;box-shadow:0 0 10px rgba(255,90,78,.6)}
.P-nav{margin:0 auto}.P-nav>ul{display:flex;align-items:center;gap:6px}
.P-nav>ul>li{position:relative;display:flex;align-items:center}
.P-nav>ul>li>a{display:block;padding:10px 12px;font-size:15px;font-weight:600;color:#D9D4CB}
.P-rl{position:relative;display:block;overflow:hidden;height:1.35em;line-height:1.35}
.P-rl span{display:block;transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.P-rl span+span{position:absolute;left:0;top:100%;color:#FF5A4E}
.P-nav a:hover .P-rl span,.P-nav a:focus-visible .P-rl span{transform:translateY(-100%)}
.P-nav a.on{color:#fff}.P-nav a.on::before{content:"";position:absolute;left:50%;bottom:0;width:6px;height:7px;margin-left:-3px;clip-path:""" + HEX + """;background:#FF5A4E}
.P-nav>ul>li>a{position:relative}
.P .P-dd{display:grid!important;place-items:center;width:26px;height:26px;margin-left:-6px;border-radius:50%!important;color:#B4AFA5;transition:transform .3s,color .25s}
.P-dd svg{width:15px;height:15px}.P .P-has.mo .P-dd{transform:rotate(180deg);color:#fff}
.P-mega{position:absolute;left:50%;top:calc(100% + 18px);width:760px;margin-left:-300px;padding:10px;border-radius:26px;background:#14181D;border:1px solid rgba(255,255,255,.1);box-shadow:0 50px 100px -40px rgba(0,0,0,.95);
  opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .25s,transform .35s cubic-bezier(.2,.7,.2,1),visibility 0s .35s}
.P-mega::before{content:"";position:absolute;left:0;right:0;top:-20px;height:20px}
.P-has.mo .P-mega{opacity:1;visibility:visible;transform:none;transition:opacity .25s,transform .35s cubic-bezier(.2,.7,.2,1)}
.P-mg{display:grid;grid-template-columns:1fr 1fr 1.1fr;gap:6px}
.P-mg>div{padding:18px}
.P-mh{display:block;margin-bottom:10px;font:500 12px "Roboto Mono",monospace;color:#FF8A80}
.P-mg>div:nth-child(2) .P-mh{color:#F7C77A}
.P-mg li a{display:flex;align-items:center;gap:9px;padding:8px 0;font-size:14.5px;font-weight:600;color:#D9D4CB;transition:color .2s,padding .3s}
.P-mg li a::before{content:"";width:6px;height:7px;clip-path:""" + HEX + """;background:#3A424E;transition:background .2s}
.P-mg li a:hover{color:#fff;padding-left:4px}.P-mg li a:hover::before{background:#FF5A4E}
.P-mcard{position:relative;display:flex;flex-direction:column;gap:10px;padding:22px;border-radius:20px;background:linear-gradient(150deg,#D2332A,#8F1D17);overflow:hidden}
.P-mk{position:absolute;right:-30px;top:-30px;width:120px;height:132px;clip-path:""" + HEX + """;background:rgba(255,255,255,.08)}
.P-mcard b{font-size:19px;font-weight:800;letter-spacing:-.02em;line-height:1.2}.P-mcard>span:not(.P-mk){font-size:14px;line-height:1.55;color:rgba(255,255,255,.85)}
.P-mcard em{display:inline-flex;align-items:center;gap:8px;margin-top:auto;font-style:normal;font-weight:700;font-size:14.5px}
.P-right{display:flex;align-items:center;gap:20px}
.P-tel{display:block;text-align:right;line-height:1.25;color:#F2EEE6!important}
.P-tel small{display:block;font:500 11px "Roboto Mono",monospace;color:#8F8A81}.P-tel b{font-size:16px;font-weight:800;letter-spacing:-.01em;transition:color .25s}.P-tel:hover b{color:#FF5A4E}
.P-menu{position:fixed;inset:0;z-index:-1;display:flex;flex-direction:column;padding:104px max(20px,5vw) 28px;background:#0C0F13;overflow-y:auto;clip-path:circle(0 at calc(100% - 44px) 40px);transition:clip-path .7s cubic-bezier(.7,0,.2,1)}
.P.open .P-menu{clip-path:circle(150% at calc(100% - 44px) 40px)}
.P-glow{position:absolute;right:-20%;top:-10%;width:90vw;height:90vw;border-radius:50%;background:radial-gradient(circle,rgba(210,51,42,.28),transparent 65%);pointer-events:none}
.P-menu nav{position:relative}
.P-menu nav a{display:flex;align-items:center;justify-content:space-between;padding:12px 0;border-bottom:1px solid rgba(255,255,255,.08);font-size:clamp(30px,8.5vw,48px);font-weight:800;letter-spacing:-.045em;line-height:1.1}
.P-menu nav a span{display:block;transform:translateY(110%);transition:transform .7s cubic-bezier(.2,.7,.2,1) calc(.25s + var(--i)*.05s)}
.P-menu nav li{overflow:hidden}
.P.open .P-menu nav a span{transform:none}
.P-menu nav a svg{width:22px;height:22px;color:#FF5A4E;opacity:0;transition:opacity .4s calc(.5s + var(--i)*.05s)}.P.open .P-menu nav a svg{opacity:1}
.P-menu nav a.on{color:#FF5A4E}
.P-mf{position:relative;display:grid;gap:14px;margin-top:auto;padding-top:30px;opacity:0;transform:translateY(12px);transition:opacity .5s .6s,transform .6s cubic-bezier(.2,.7,.2,1) .6s}
.P.open .P-mf{opacity:1;transform:none}
.P-mf .P-cta{justify-content:space-between;height:58px;font-size:16px}
.P-mrow{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.P-mrow a{display:flex;align-items:center;gap:10px;padding:12px 14px;border-radius:18px;border:1px solid rgba(255,255,255,.12);font-weight:700;font-size:14px;min-width:0}
.P-mrow span{min-width:0;overflow-wrap:anywhere}.P-mrow small{display:block;font:500 11px "Roboto Mono",monospace;color:#8F8A81}
.P-mb{display:flex;align-items:center;gap:12px;font-size:13px;color:#B4AFA5}
.P-mb b{display:grid;place-items:center;flex:none;width:38px;height:42px;clip-path:""" + HEX + """;background:#D2332A;color:#fff;font-size:13px}
@media (max-width:1180px){.P-w{height:70px}.P.scrolled .P-w{height:64px}.P-logo img{height:38px!important}.P-right{margin-left:auto}}
@media (max-width:420px){.P-mrow{grid-template-columns:1fr}}
"""
JS_C = COMMON_JS + """
const has = root.querySelector('.P-has'), dd = root.querySelector('.P-dd'); let t;
const mo = o => { has.classList.toggle('mo', o); dd.setAttribute('aria-expanded', o); };
has.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { clearTimeout(t); mo(true); } });
has.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') t = setTimeout(() => mo(false), 180); });
dd.addEventListener('click', () => mo(!has.classList.contains('mo')));
has.addEventListener('focusout', e => { if (!has.contains(e.relatedTarget)) mo(false); });
addEventListener('keydown', e => { if (e.key === 'Escape' && has.classList.contains('mo')) { mo(false); dd.focus(); } });
const prog = root.querySelector('.P-prog');
onS = y => { const m = document.documentElement.scrollHeight - innerHeight; prog.style.transform = `scaleX(${m > 0 ? y / m : 0})`; };
root.dataset.lock = 1;
addEventListener('scroll', onScroll, { passive: true }); onScroll();
"""

def page(P, html, css, js):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE}{css}</style>
<header class="P" id="site-header">
{html}
</header>
<div class="P-sp" aria-hidden="true"></div>
<script>(()=>{{{js}}})();</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'P-", f"'{P}-"), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), (' P-', f' {P}-')]:
        block = block.replace(a, b)
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')
    hero = (OUT.parent / 's12' / 'xb.html').read_text()
    body = hero[hero.index('<!-- ===== Elementor'):hero.rindex('</body>')]
    filler = '<div style="height:1600px;background:linear-gradient(#0F1216,#151a20)"></div>'
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body style="margin:0;background:#0F1216">\n{block}\n{body}{filler}\n</body></html>\n')

page('ha', HTML_A, CSS_A, JS_A)
page('hb', HTML_B, CSS_B, JS_B)
page('hc', HTML_C, CSS_C, JS_C)
print('ok')
