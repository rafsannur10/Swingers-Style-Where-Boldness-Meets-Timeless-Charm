# Final CTA: 3 designs. Writes ga/gb/gc .html + -elementor.txt
import pathlib
OUT = pathlib.Path(__file__).parent
CONTACT = '/contact-crypto-scam-recovery/'
PHONE, TEL = '+1 (934) 201-3499', 'tel:+19342013499'
EMAIL = 'support@pcrmg.llc'
ADDR = 'Los Angeles, CA 90045-6726'
MAP = 'https://www.google.com/maps/search/?api=1&query=Los+Angeles%2C+CA+90045-6726'
I_PHONE = '<path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'
I_MAIL = '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>'
I_PIN = '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ITEMS = [('Call us', PHONE, TEL, I_PHONE, ''), ('Email us', EMAIL, 'mailto:' + EMAIL, I_MAIL, ''),
         ('Office', ADDR, MAP, I_PIN, ' target="_blank" rel="noopener"')]
H2 = 'Lost crypto to a scam? Start with the facts.'
LEAD = 'Talk to a licensed investigator. We review your case and explain what can be traced, with no false promises.'

BASE = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  position:relative;overflow:hidden;isolation:isolate;padding:clamp(80px,9vw,136px) max(20px,10%);font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;background:#0F1216}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h2,.P h3,.P p{margin:0;padding:0}
.P a{text-decoration:none!important}
.P-floor{position:absolute;left:-30%;right:-30%;top:-10%;bottom:-40%;z-index:-2;pointer-events:none;
  background-image:linear-gradient(rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(rgba(150,165,185,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.04) 1px,transparent 1px);
  background-size:96px 96px,96px 96px,12px 12px,12px 12px;transform:perspective(1100px) rotateX(38deg);transform-origin:50% 0;mask-image:linear-gradient(180deg,transparent,#000 15%,#000 75%,transparent)}
.P h2{font-weight:800;font-size:clamp(40px,4.6vw,72px);line-height:.98;letter-spacing:-.05em;color:#F2EEE6}
.P-lead{margin-top:18px!important;color:#B4AFA5;font-size:18px;line-height:1.6;max-width:34em}
.P-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
.P-cta,.P-ghost{display:inline-flex;align-items:center;gap:12px;height:58px;border-radius:999px;font-weight:700;font-size:16px;white-space:nowrap;transition:background-color .25s,border-color .25s,color .25s}
.P-cta{padding:0 8px 0 28px;background:#D2332A;color:#fff!important;box-shadow:0 20px 40px -18px rgba(210,51,42,.8)}
.P-cta i{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P-ghost{padding:0 26px 0 20px;color:#F2EEE6!important;border:1px solid rgba(255,255,255,.2)}
.P-ghost:hover{border-color:#F2EEE6}
.P-cta svg,.P-ghost svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P-cta:focus-visible,.P-ghost:focus-visible,.P-c:focus-visible{outline:3px solid #fff;outline-offset:4px}
.P-c{display:flex;align-items:center;gap:16px;min-width:0;color:#F2EEE6!important}
.P-hx{position:relative;flex:none;width:52px;height:52px;display:grid;place-items:center;color:#FF5A4E}
.P-hx::before{content:"";position:absolute;inset:0;clip-path:polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%);background:rgba(210,51,42,.16);transition:background .3s}
.P-hx svg{position:relative;width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;transition:color .3s}
.P-c:hover .P-hx::before{background:linear-gradient(160deg,#FF5A4E,#A8241D)}.P-c:hover .P-hx{color:#fff}
.P-ct{display:flex;flex-direction:column;gap:4px;min-width:0}
.P-ct small{font:500 12.5px "Roboto Mono",monospace;color:#A9A49A;letter-spacing:.04em}
.P-ct b{font-size:clamp(16px,1.3vw,19px);font-weight:700;letter-spacing:-.01em;overflow-wrap:anywhere}
.P-rv{opacity:0;transform:translateY(18px);transition:opacity .7s ease,transform .8s cubic-bezier(.2,.7,.2,1)}
.P.in .P-rv{opacity:1;transform:none}
"""
MOBILE = """
@media (max-width:860px){
.P{padding:68px 16px!important}
.P h2{font-size:38px}
.P-lead{font-size:16.5px}
.P-btns{flex-direction:column;margin-top:26px}
.P-cta,.P-ghost{width:100%;justify-content:space-between}
.P-ghost{justify-content:center}
.P-hx{width:46px;height:46px}
}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}.P-rv{opacity:1;transform:none}}
"""

# A: big red panel with animated trace graphic + contact strip under it
A = """
.P-panel{position:relative;overflow:hidden;max-width:1240px;margin:0 auto;border-radius:32px;padding:clamp(40px,5vw,72px);
  background:radial-gradient(700px 420px at 85% 20%,#FF5A4E 0,transparent 60%),linear-gradient(140deg,#D2332A,#8E1F19);box-shadow:0 50px 100px -50px rgba(210,51,42,.7);display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:40px;align-items:center}
.P-panel::before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:48px 48px;mask-image:linear-gradient(90deg,transparent 30%,#000);pointer-events:none}
.P-panel h2,.P-panel .P-lead{color:#fff}.P-panel .P-lead{color:rgba(255,255,255,.85)}
.P-panel .P-cta{background:#fff;color:#B92A22!important;box-shadow:0 20px 40px -20px rgba(0,0,0,.5)}
.P-panel .P-cta i{background:rgba(185,42,34,.12)}.P-panel .P-cta:hover{background:#F2EEE6}
.P-panel .P-ghost{border-color:rgba(255,255,255,.45);color:#fff!important}.P-panel .P-ghost:hover{border-color:#fff;background:rgba(255,255,255,.08)}
.P-txt{position:relative}
.P-art{position:relative;width:100%;aspect-ratio:1/1;max-width:420px;justify-self:end}
.P-art svg{width:100%;height:100%;overflow:visible}
.P-strip{max-width:1240px;margin:20px auto 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.P-strip .P-c{padding:22px 24px;border-radius:20px;background:linear-gradient(180deg,#1A1F26,#13161B);border:1px solid rgba(255,255,255,.08);transition:border-color .3s}
.P-strip .P-c:hover{border-color:rgba(255,90,78,.45)}
@media (max-width:980px){.P-panel{grid-template-columns:1fr}.P-art{display:none}.P-strip{grid-template-columns:1fr}}
@media (max-width:860px){.P-panel{border-radius:24px;padding:34px 22px}.P-strip{margin-top:12px;gap:10px}.P-strip .P-c{padding:18px}}
"""
ART = """<div class="P-art" aria-hidden="true"><svg viewBox="0 0 400 400">
<g fill="none" stroke="rgba(255,255,255,.35)" stroke-width="1.5"><path id="P-p" d="M60 300 L150 210 L250 250 L330 120"/><path d="M150 210 L170 90 M250 250 L300 330"/></g>
<g fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="1.5">
<polygon points="60,282 76,291 76,309 60,318 44,309 44,291"/><polygon points="150,190 167,200 167,220 150,230 133,220 133,200"/>
<polygon points="250,232 266,241 266,259 250,268 234,259 234,241"/><polygon points="170,76 182,83 182,97 170,104 158,97 158,83"/><polygon points="300,318 311,324 311,336 300,342 289,336 289,324"/></g>
<g class="P-tgt"><circle cx="330" cy="120" r="34" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="4 6"/><polygon points="330,96 351,108 351,132 330,144 309,132 309,108" fill="#fff"/>
<path d="M322 120l6 6 11-12" fill="none" stroke="#B92A22" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>
<circle r="6" fill="#fff"><animateMotion dur="3.2s" repeatCount="indefinite" calcMode="linear"><mpath href="#P-p"/></animateMotion></circle>
<g font-family="Roboto Mono,monospace" font-size="12" fill="rgba(255,255,255,.85)"><text x="80" y="345">0x7a3…e91c</text><text x="262" y="78">Exchange identified</text></g>
</svg></div>"""

# B: centered statement on graphite, contact tiles row
B = """
.P-glow{position:absolute;inset:0;z-index:-2;pointer-events:none;background:radial-gradient(700px 460px at 50% 40%,rgba(210,51,42,.2),transparent 70%)}
.P-head{text-align:center;max-width:900px;margin:0 auto}
.P-head .P-lead{margin-left:auto;margin-right:auto}
.P-head .P-btns{justify-content:center}
.P-mark{position:relative;width:88px;height:88px;margin:0 auto 32px;display:grid;place-items:center}
.P-mark i{position:absolute;inset:0;clip-path:polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%);background:linear-gradient(160deg,#FF5A4E,#A8241D)}
.P-mark svg{position:relative;width:34px;height:34px;fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.P-mark::before,.P-mark::after{content:"";position:absolute;inset:-14px;border-radius:50%;border:1.5px solid rgba(255,90,78,.6);opacity:0}
.P.in .P-mark::before{animation:P-ring 3s cubic-bezier(.2,.7,.2,1) infinite}.P.in .P-mark::after{animation:P-ring 3s 1.5s cubic-bezier(.2,.7,.2,1) infinite}
@keyframes P-ring{0%{transform:scale(.7);opacity:.9}70%,100%{transform:scale(1.5);opacity:0}}
.P-row{max-width:1140px;margin:clamp(48px,6vw,80px) auto 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid rgba(255,255,255,.1)}
.P-row .P-c{flex-direction:column;align-items:center;text-align:center;gap:14px;padding:36px 20px 6px}
.P-row .P-c+.P-c{border-left:1px solid rgba(255,255,255,.1)}
.P-row .P-ct{align-items:center}
@media (max-width:860px){.P-mark{width:72px;height:72px;margin-bottom:24px}.P-mark svg{width:28px;height:28px}
.P-row{grid-template-columns:1fr;margin-top:40px}.P-row .P-c{flex-direction:row;text-align:left;padding:20px 4px}.P-row .P-ct{align-items:flex-start}
.P-row .P-c+.P-c{border-left:0;border-top:1px solid rgba(255,255,255,.1)}}
"""
# C: split card: statement left, red contact card right
C = """
.P-glow{position:absolute;inset:0;z-index:-2;pointer-events:none;background:radial-gradient(600px 500px at 75% 50%,rgba(210,51,42,.16),transparent 70%)}
.P-card{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);border-radius:32px;overflow:hidden;
  background:linear-gradient(180deg,#1A1F26,#13161B);border:1px solid rgba(255,255,255,.08);box-shadow:0 50px 100px -50px rgba(0,0,0,.9)}
.P-l{padding:clamp(40px,5vw,72px)}
.P-r{position:relative;padding:clamp(32px,4vw,56px);background:linear-gradient(150deg,#D2332A,#8E1F19);display:flex;flex-direction:column;justify-content:center;gap:8px}
.P-r::before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:40px 40px;pointer-events:none}
.P-r h3{position:relative;font:500 13px "Roboto Mono",monospace;letter-spacing:.06em;color:rgba(255,255,255,.75);margin-bottom:10px!important}
.P-r .P-c{position:relative;padding:18px;border-radius:18px;background:rgba(0,0,0,.16);border:1px solid rgba(255,255,255,.14);transition:background-color .3s}
.P-r .P-c:hover{background:rgba(0,0,0,.28)}
.P-r .P-hx{color:#fff}.P-r .P-hx::before{background:rgba(255,255,255,.16)}
.P-r .P-c:hover .P-hx::before{background:#fff}.P-r .P-c:hover .P-hx{color:#B92A22}
.P-r .P-ct small{color:rgba(255,255,255,.72)}
.P-go{margin-left:auto;flex:none;width:20px;height:20px;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;opacity:.7;transition:transform .3s}
.P-r .P-c:hover .P-go{transform:translateX(3px);opacity:1}
.P-note{display:flex;align-items:center;gap:10px;margin-top:28px!important;color:#A9A49A;font-size:15px}
.P-note::before{content:"";width:8px;height:8px;border-radius:50%;background:#3FCB7E;box-shadow:0 0 0 4px rgba(63,203,126,.18)}
@media (max-width:980px){.P-card{grid-template-columns:1fr}}
@media (max-width:860px){.P-card{border-radius:24px}.P-l{padding:34px 22px}.P-r{padding:26px 16px}.P-r .P-c{padding:14px}}
"""
GO = '<svg class="P-go" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def contacts(go=False):
    return ''.join(f'<a class="P-c" href="{h}"{x}><span class="P-hx" aria-hidden="true"><svg viewBox="0 0 24 24">{ic}</svg></span>'
                   f'<span class="P-ct"><small>{l}</small><b>{v}</b></span>{GO if go else ""}</a>' for l, v, h, ic, x in ITEMS)
BTNS = (f'<div class="P-btns"><a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a>'
        f'<a class="P-ghost" href="{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true">{I_PHONE}</svg>Call {PHONE}</a></div>')

def body(k):
    if k == 'a':
        return (f'<div class="P-panel P-rv"><div class="P-txt"><h2 id="P-title">{H2}</h2><p class="P-lead">{LEAD}</p>{BTNS}</div>{ART}</div>'
                f'<div class="P-strip P-rv" style="transition-delay:.15s">{contacts()}</div>')
    if k == 'b':
        return (f'<div class="P-glow" aria-hidden="true"></div><div class="P-head P-rv"><div class="P-mark" aria-hidden="true"><i></i><svg viewBox="0 0 24 24">{I_PHONE}</svg></div>'
                f'<h2 id="P-title">{H2}</h2><p class="P-lead">{LEAD}</p>{BTNS}</div><div class="P-row P-rv" style="transition-delay:.15s">{contacts()}</div>')
    return (f'<div class="P-glow" aria-hidden="true"></div><div class="P-card P-rv"><div class="P-l"><h2 id="P-title">{H2}</h2><p class="P-lead">{LEAD}</p>'
            f'<div class="P-btns"><a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a></div><p class="P-note">Your information stays confidential.</p></div>'
            f'<div class="P-r"><h3>Contact an investigator</h3>{contacts(True)}</div></div>')

JS = """
(() => { const r = document.querySelector('.P'); if (!r) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches){ r.classList.add('in'); return; }
  new IntersectionObserver((es, o) => es.forEach(e => { if (e.isIntersecting){ r.classList.add('in'); o.disconnect(); } }), { threshold:.1 }).observe(r);
  const s = r.querySelector('svg[viewBox="0 0 400 400"]');
  if (s && s.pauseAnimations) new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? s.unpauseAnimations() : s.pauseAnimations())).observe(s);
})();
"""
def page(P, k, css):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE}{css}{MOBILE}</style>
<section class="P" id="get-help" aria-labelledby="P-title">
<div class="P-floor" aria-hidden="true"></div>
{body(k)}
</section>
<script>{JS}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), (' P-', f' {P}-')]:
        block = block.replace(a, b)
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body style="margin:0;background:#0F1216">\n{block}\n</body></html>\n')
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')
page('ga', 'a', A)
page('gb', 'b', B)
page('gc', 'c', C)
print('ok')
