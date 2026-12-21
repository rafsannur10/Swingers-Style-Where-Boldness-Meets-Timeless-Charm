# Section 4 (services), premium bento. Every card links to the contact page.
import pathlib
OUT = pathlib.Path(__file__).parent
CONTACT = '/contact-crypto-scam-recovery/'

BASE = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  position:relative;overflow:hidden;isolation:isolate;padding:clamp(80px,9vw,136px) max(20px,10%);font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;background:#0F1216}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h2,.P h3,.P p{margin:0}
.P-floor{position:absolute;left:-30%;right:-30%;top:-10%;bottom:-40%;z-index:-1;pointer-events:none;
  background-image:linear-gradient(rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(rgba(150,165,185,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.04) 1px,transparent 1px);
  background-size:96px 96px,96px 96px,12px 12px,12px 12px;transform:perspective(1100px) rotateX(38deg);transform-origin:50% 0;mask-image:linear-gradient(180deg,transparent,#000 15%,#000 75%,transparent)}
.P-glow{position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(520px 360px at 22% 42%,rgba(210,51,42,.16),transparent 70%),radial-gradient(420px 320px at 88% 90%,rgba(91,130,214,.10),transparent 70%)}

/* head */
.P-head{display:flex;justify-content:space-between;align-items:flex-end;gap:32px;margin-bottom:clamp(32px,4vw,52px)}
.P h2{font-weight:800;font-size:clamp(42px,4.8vw,76px);line-height:.95;letter-spacing:-.05em}
.P-side{display:flex;flex-direction:column;align-items:flex-end;gap:16px;text-align:right}
.P-side p{color:#A9A49A;font-size:16.5px;line-height:1.55;max-width:28em}
.P-cta{display:inline-flex;align-items:center;gap:10px;height:48px;padding:0 8px 0 22px;border-radius:999px;background:#D2332A;color:#fff!important;text-decoration:none!important;font-weight:700;font-size:15px;transition:background-color .25s}
.P-cta i{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P-cta svg,.P-go svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.P a:focus-visible{outline:3px solid #fff;outline-offset:4px}

/* bento */
.P-bento{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:236px;gap:14px}
.P-bento>li{display:flex;min-width:0}
.P-a{grid-column:span 2;grid-row:span 2}.P-w{grid-column:span 2}
.P-t{position:relative;flex:1;display:flex;flex-direction:column;justify-content:flex-end;padding:26px;border-radius:22px;overflow:hidden;isolation:isolate;
  color:inherit!important;text-decoration:none!important;background:linear-gradient(180deg,#181C22,#111419);border:1px solid rgba(255,255,255,.07);box-shadow:inset 0 1px 0 rgba(255,255,255,.05),0 30px 60px -40px rgba(0,0,0,.9);
  transition:transform .5s cubic-bezier(.2,.7,.2,1),border-color .3s}
.P-t::before{content:"";position:absolute;inset:0;z-index:-1;opacity:0;transition:opacity .35s;background:radial-gradient(380px circle at var(--mx,50%) var(--my,50%),rgba(255,255,255,.075),transparent 60%)}
.P-t:hover{transform:translateY(-4px);border-color:rgba(255,255,255,.16)}.P-t:hover::before{opacity:1}
.P-art{position:absolute;left:0;right:0;top:0;height:60%;z-index:-1;display:flex;align-items:center;justify-content:center;padding:18px 18px 0}
.P-art svg{width:100%;height:100%;overflow:visible}
.P-w .P-t{padding-right:56%}.P-w .P-art{left:auto;width:58%;height:100%;padding:18px 60px 18px 0}
.P-t h3{font-size:20px;font-weight:700;letter-spacing:-.015em;line-height:1.2}
.P-t p{margin-top:6px;font-size:14px;line-height:1.5;color:#A9A49A}
.P-go{position:absolute;right:18px;bottom:18px;display:grid;place-items:center;width:40px;height:40px;border-radius:50%;border:1px solid rgba(255,255,255,.16);color:#F2EEE6;transition:background-color .3s,border-color .3s,transform .4s cubic-bezier(.2,.7,.2,1)}
.P-t:hover .P-go{background:#D2332A;border-color:#D2332A;transform:rotate(-45deg)}
.P-t .P-txt{padding-right:44px}

/* hero card */
.P-a .P-t{background:linear-gradient(155deg,#DA3A30 0%,#A8241D 55%,#6E1712 100%);border:0;box-shadow:0 40px 80px -40px rgba(210,51,42,.65),inset 0 1px 0 rgba(255,255,255,.18)}
.P-a .P-t::after{content:"";position:absolute;inset:0;z-index:-2;background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:32px 32px;mask-image:radial-gradient(120% 90% at 70% 30%,#000,transparent 80%)}
.P-a .P-art{height:74%;padding:28px 28px 0}
.P-a h3{font-size:clamp(28px,2.6vw,40px);font-weight:800;letter-spacing:-.035em}
.P-a p{color:#FFD9D4;font-size:15.5px}
.P-a .P-go{width:48px;height:48px;right:22px;bottom:22px;background:#fff;border:0;color:#B92A22}
.P-a .P-t:hover .P-go{background:#fff;color:#B92A22}

/* motion (runs only while visible) */
.P [data-a]{animation-play-state:paused!important}.P.live [data-a]{animation-play-state:running!important}
.P-dash{stroke-dasharray:5 9;animation:P-dash 1.6s linear infinite}
@keyframes P-dash{to{stroke-dashoffset:-28}}
.P-ping{transform-box:fill-box;transform-origin:center;animation:P-ping 2.4s cubic-bezier(.2,.7,.2,1) infinite}
@keyframes P-ping{0%{transform:scale(.6);opacity:.9}100%{transform:scale(2.6);opacity:0}}
.P-scan{animation:P-scan 3.6s ease-in-out infinite alternate}
@keyframes P-scan{from{transform:translateY(0)}to{transform:translateY(98px)}}
.P-seal{transform-box:fill-box;transform-origin:center;animation:P-seal 3.6s cubic-bezier(.3,.7,.2,1.4) infinite}
@keyframes P-seal{0%,55%{transform:scale(0);opacity:0}70%,100%{transform:scale(1);opacity:1}}
.P-ray{stroke-dasharray:60;stroke-dashoffset:60;animation:P-ray 3.6s ease-in-out infinite}
@keyframes P-ray{0%{stroke-dashoffset:60}35%,70%{stroke-dashoffset:0}100%{stroke-dashoffset:-60}}
.P-sweep{transform-box:view-box;transform-origin:100px 75px;animation:P-spin 4.5s linear infinite}
.P-ring{transform-box:fill-box;transform-origin:center;animation:P-spin 14s linear infinite}
@keyframes P-spin{to{transform:rotate(360deg)}}
.P-sheet{animation:P-sheet 4s ease-in-out infinite}
@keyframes P-sheet{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
.P-t:hover .P-dash{animation-duration:.8s}

@media (max-width:1180px){.P-bento{grid-auto-rows:216px}.P-w .P-t{padding-right:50%}}
@media (max-width:980px){
.P{padding:68px 16px!important}
.P-head{flex-direction:column;align-items:flex-start!important;gap:16px;padding:0 4px;margin-bottom:28px}
.P-side{align-items:flex-start!important;text-align:left!important}.P-side p{font-size:16px}
.P-bento{grid-template-columns:1fr 1fr!important;grid-auto-rows:auto!important;gap:10px!important}
.P-a,.P-w{grid-column:span 2!important;grid-row:auto!important}
.P-t{padding:18px!important;border-radius:18px;min-height:200px}
.P-a .P-t{min-height:360px}
.P-a .P-art{height:68%;padding:20px 14px 0}
.P-w .P-t{min-height:150px;padding-right:48%!important}
.P-w .P-art{width:52%;padding:12px 52px 12px 0}
.P-art{height:56%;padding:14px 12px 0}
.P-t h3{font-size:16.5px}.P-a h3{font-size:30px}
.P-t p{font-size:13px}.P-b p{display:none}
.P-go{width:34px;height:34px;right:12px;bottom:12px}.P-a .P-go{width:42px;height:42px;right:16px;bottom:16px}
.P-t .P-txt{padding-right:36px}.P-b .P-txt{padding-right:0}.P-b h3{padding-right:34px}
}
@media (prefers-reduced-motion:reduce){.P [data-a]{animation:none!important}.P-t,.P-go{transition:none!important}}
"""

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
HEX = '<path id="P-hex" d="M0-17 14.7-8.5v17L0 17-14.7 8.5v-17z"/>'

# 1. Crypto tracing: transaction path with a travelling pulse
A_ART = f"""<svg viewBox="0 0 520 300" aria-hidden="true" font-family="Roboto Mono,monospace">
<defs>{HEX}<filter id="P-gl" x="-2" y="-2" width="5" height="5"><feGaussianBlur stdDeviation="4"/></filter></defs>
<g stroke="rgba(255,255,255,.28)" stroke-width="1.5" fill="none"><path d="M190 120 L300 36"/><path d="M310 180 L420 262"/><path d="M60 230 L150 280"/></g>
<g fill="rgba(255,255,255,.35)"><circle cx="300" cy="36" r="5"/><circle cx="420" cy="262" r="5"/><circle cx="150" cy="280" r="4"/></g>
<path class="P-dash" data-a d="M60 230 L190 120 L310 180 L452 70" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/>
<g fill="#7E1A15" stroke="#fff" stroke-width="2.2"><use href="#P-hex" x="60" y="230"/><use href="#P-hex" x="190" y="120"/><use href="#P-hex" x="310" y="180"/></g>
<circle class="P-ping" data-a cx="452" cy="70" r="18" fill="none" stroke="#fff" stroke-width="2"/>
<use href="#P-hex" x="452" y="70" fill="#fff"/><circle cx="452" cy="70" r="6" fill="#D2332A"/>
<circle r="9" fill="#fff" filter="url(#P-gl)"><animateMotion dur="4s" repeatCount="indefinite" path="M60 230 L190 120 L310 180 L452 70"/></circle>
<circle r="4.5" fill="#fff"><animateMotion dur="4s" repeatCount="indefinite" path="M60 230 L190 120 L310 180 L452 70"/></circle>
<g font-size="13" font-weight="500"><rect x="74" y="146" width="112" height="28" rx="14" fill="#8E1F19" stroke="rgba(255,255,255,.45)"/><text x="130" y="165" fill="#fff" text-anchor="middle">14,880 USDT</text>
<rect x="330" y="104" width="104" height="28" rx="14" fill="#8E1F19" stroke="rgba(255,255,255,.45)"/><text x="382" y="123" fill="#fff" text-anchor="middle">0x21…9b07</text></g>
</svg>"""

# 2. Forensic report: page with scanning line and a seal
B_ART = """<svg viewBox="0 0 200 150" aria-hidden="true">
<defs><linearGradient id="P-sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF5A4E" stop-opacity="0"/><stop offset="1" stop-color="#FF5A4E" stop-opacity=".28"/></linearGradient><clipPath id="P-pc"><rect x="56" y="10" width="88" height="124" rx="7"/></clipPath></defs>
<rect x="66" y="16" width="88" height="124" rx="7" fill="#1A1F26" stroke="rgba(255,255,255,.08)"/>
<rect x="56" y="10" width="88" height="124" rx="7" fill="#222830" stroke="rgba(255,255,255,.16)"/>
<g fill="rgba(255,255,255,.16)"><rect x="68" y="26" width="40" height="5" rx="2.5" fill="rgba(255,255,255,.4)"/><rect x="68" y="42" width="64" height="4" rx="2"/><rect x="68" y="52" width="54" height="4" rx="2"/><rect x="68" y="62" width="60" height="4" rx="2"/><rect x="68" y="80" width="64" height="4" rx="2"/><rect x="68" y="90" width="44" height="4" rx="2"/><rect x="68" y="108" width="34" height="4" rx="2"/></g>
<rect x="68" y="70" width="38" height="5" rx="2.5" fill="#D2332A"/>
<g clip-path="url(#P-pc)"><g class="P-scan" data-a><rect x="56" y="-6" width="88" height="22" fill="url(#P-sg)"/><rect x="56" y="15" width="88" height="2" fill="#FF5A4E"/></g></g>
<g class="P-seal" data-a><circle cx="140" cy="116" r="17" fill="#D2332A" stroke="#0F1216" stroke-width="3"/><path d="m132 116 5.5 5.5L148 111" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>"""

# 3. Wallet investigation: cluster lighting up around a wallet
pts = [(40, 40), (160, 34), (176, 98), (110, 138), (28, 110), (100, 14)]
rays = ''.join(f'<path class="P-ray" data-a style="animation-delay:{i*.35}s" d="M100 76 L{x} {y}"/>' for i, (x, y) in enumerate(pts))
sats = ''.join(f'<circle cx="{x}" cy="{y}" r="{7 if i==2 else 5.5}" fill="{"#D2332A" if i==2 else "#0F1216"}" stroke="{"#FF8A80" if i==2 else "#9AA9C2"}" stroke-width="2"/>' for i, (x, y) in enumerate(pts))
C_ART = f"""<svg viewBox="0 0 200 150" aria-hidden="true"><defs>{HEX}</defs>
<g stroke="rgba(255,255,255,.09)" stroke-width="1.5">{''.join(f'<path d="M100 76 L{x} {y}"/>' for x, y in pts)}</g>
<g stroke="#9AA9C2" stroke-width="1.8" fill="none" stroke-linecap="round">{rays}</g>
<circle class="P-ping" data-a cx="176" cy="98" r="7" fill="none" stroke="#FF5A4E" stroke-width="1.6"/>
{sats}<use href="#P-hex" fill="#D2332A" stroke="#FF8A80" stroke-width="1.6" transform="translate(100 76) scale(1.3)"/>
<path d="M93 72.5h10.5a2 2 0 0 1 2 2v6.5a2 2 0 0 1-2 2H95a2 2 0 0 1-2-2zm0 0 1.5-3h8" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/>
</svg>"""

# 4. Exchange identification: flows converging on an exchange
paths = ['M28 30 C120 30 140 75 214 75', 'M28 75 L214 75', 'M28 120 C120 120 140 75 214 75']
D_ART = f"""<svg viewBox="0 0 300 150" aria-hidden="true" font-family="Roboto Mono,monospace">
<g fill="none" stroke="rgba(255,255,255,.14)" stroke-width="1.6">{''.join(f'<path d="{p}"/>' for p in paths)}</g>
<g fill="none" stroke="#F2A93B" stroke-width="1.8" stroke-linecap="round" opacity=".75">{''.join(f'<path class="P-dash" data-a d="{p}"/>' for p in paths)}</g>
<g fill="#0F1216" stroke="#9AA9C2" stroke-width="2">{''.join(f'<circle cx="28" cy="{y}" r="7"/>' for y in (30, 75, 120))}</g>
{''.join(f'<circle r="4" fill="#F7C46A"><animateMotion dur="2.8s" begin="{i*.7}s" repeatCount="indefinite" path="{p}"/></circle>' for i, p in enumerate(paths))}
<rect x="212" y="42" width="78" height="66" rx="14" fill="#1E232A" stroke="#F2A93B" stroke-width="1.8"/>
<path d="M231 66h40M235 66v20m10-20v20m10-20v20m10-20v20M229 90h44M251 54l-20 10h40z" fill="none" stroke="#F7C46A" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
</svg>"""

# 5. Scam assessment: radar sweep with a flagged contact
E_ART = """<svg viewBox="0 0 200 150" aria-hidden="true">
<defs><linearGradient id="P-sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FF5A4E" stop-opacity="0"/><stop offset="1" stop-color="#FF5A4E" stop-opacity=".45"/></linearGradient></defs>
<g fill="none" stroke="rgba(255,255,255,.12)" stroke-width="1.4"><circle cx="100" cy="75" r="22"/><circle cx="100" cy="75" r="44"/><circle cx="100" cy="75" r="66"/><path d="M34 75h132M100 9v132"/></g>
<path class="P-sweep" data-a d="M100 75 L166 75 A66 66 0 0 0 146.7 28.3 Z" fill="url(#P-sw)"/>
<g fill="#6E7A8A"><circle cx="68" cy="104" r="3.5"/><circle cx="138" cy="106" r="3.5"/><circle cx="72" cy="44" r="3"/></g>
<circle class="P-ping" data-a cx="130" cy="50" r="6" fill="none" stroke="#FF5A4E" stroke-width="1.8"/>
<circle cx="130" cy="50" r="5" fill="#FF5A4E"/>
<circle cx="100" cy="75" r="4" fill="#F2EEE6"/>
</svg>"""

# 6. Law enforcement support: case file with a badge
F_ART = """<svg viewBox="0 0 300 150" aria-hidden="true" font-family="Roboto Mono,monospace">
<rect class="P-sheet" data-a x="58" y="22" width="112" height="92" rx="6" fill="#2A3038" style="animation-delay:-.6s"/>
<rect class="P-sheet" data-a x="50" y="30" width="112" height="92" rx="6" fill="#323942"/>
<path d="M36 46a8 8 0 0 1 8-8h34l10 10h70a8 8 0 0 1 8 8v66a8 8 0 0 1-8 8H44a8 8 0 0 1-8-8z" fill="#1E232A" stroke="rgba(255,255,255,.16)" stroke-width="1.5"/>
<rect x="52" y="70" width="58" height="5" rx="2.5" fill="rgba(255,255,255,.35)"/><rect x="52" y="82" width="86" height="4" rx="2" fill="rgba(255,255,255,.14)"/><rect x="52" y="92" width="70" height="4" rx="2" fill="rgba(255,255,255,.14)"/>
<circle class="P-ring" data-a cx="230" cy="75" r="44" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="1.6" stroke-dasharray="3 7"/>
<circle cx="230" cy="75" r="30" fill="#D2332A"/>
<path d="m230 59 4.6 9.4 10.4 1.5-7.5 7.3 1.8 10.3-9.3-4.9-9.3 4.9 1.8-10.3-7.5-7.3 10.4-1.5z" fill="#fff"/>
</svg>"""

CARDS = [
    ('a', 'Crypto Tracing', 'Follow stolen funds across wallets, chains and mixers.', A_ART),
    ('b', 'Forensic Report', 'Clear, evidence-ready findings.', B_ART),
    ('b', 'Wallet Investigation', 'Map every linked address.', C_ART),
    ('w', 'Exchange Identification', 'Find the exchange where funds landed.', D_ART),
    ('w', 'Scam Assessment', 'Check a platform before you send money.', E_ART),
    ('w', 'Law Enforcement Support', 'Case files ready for police and IC3.', F_ART),
]
lis = ''.join(f'<li class="P-{k}"><a class="P-t" href="{CONTACT}" aria-label="{n}: contact us"><span class="P-art">{art}</span>'
              f'<span class="P-txt"><h3>{n}</h3><p>{d}</p></span><span class="P-go" aria-hidden="true">{ARROW}</span></a></li>' for k, n, d, art in CARDS)

HTML = f"""<section class="P" id="services" aria-labelledby="P-title">
<div class="P-floor" aria-hidden="true"></div><div class="P-glow" aria-hidden="true"></div>
<header class="P-head"><h2 id="P-title">What we do.</h2>
<div class="P-side"><p>Blockchain investigation for crypto fraud victims.</p><a class="P-cta" href="{CONTACT}">Talk to an investigator <i>{ARROW}</i></a></div></header>
<ul class="P-bento">{lis}</ul>
</section>"""

JS = """
(() => { const r = document.querySelector('.P'); if (!r) return;
  const svgs = [...r.querySelectorAll('svg')].filter(s => s.pauseAnimations);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  svgs.forEach(s => s.pauseAnimations());
  if (!reduce) new IntersectionObserver(es => es.forEach(e => { r.classList.toggle('live', e.isIntersecting); svgs.forEach(s => e.isIntersecting ? s.unpauseAnimations() : s.pauseAnimations()); }), { threshold:.05 }).observe(r);
  r.querySelectorAll('.P-t').forEach(c => c.addEventListener('pointermove', e => { const b = c.getBoundingClientRect(); c.style.setProperty('--mx', (e.clientX - b.left) + 'px'); c.style.setProperty('--my', (e.clientY - b.top) + 'px'); }));
})();
"""

def build(P='svc'):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE}</style>
{HTML}
<script>{JS}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'.P'", f"'.{P}'"), ("'.P-", f"'.{P}-"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), (' P-', f' {P}-')]:
        block = block.replace(a, b)
    (OUT / 'svc.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Services</title></head>\n<body style="margin:0">\n{block}\n</body></html>\n')
    (OUT.parent / 'pcrmg-section4-services.txt').write_text(block + '\n')
build()
print('ok')
