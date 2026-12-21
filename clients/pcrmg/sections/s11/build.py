# Services page hero: 3 designs. Writes ha/hb/hc .html + -elementor.txt
import pathlib
OUT = pathlib.Path(__file__).parent
CONTACT = '/contact-crypto-scam-recovery/'
TEL, PHONE = 'tel:+19342013499', '+1 (934) 201-3499'
H1 = 'Investigation services built on evidence.'
LEAD = ('From blockchain tracing for crypto fraud victims to investigations, background checks and risk management. '
        'A licensed Los Angeles firm, BBB accredited with an A+ rating since 2019.')
SERV = [('Crypto tracing', '<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M7 7l3.8 9M17 7l-3.8 9M7.2 6h9.6"/>'),
        ('Forensic reports', '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>'),
        ('Investigations', '<circle cx="10.5" cy="10.5" r="6"/><path d="m20 20-5-5"/>'),
        ('Fraud assessment', '<path d="M12 3 2.5 20h19z"/><path d="M12 10v4M12 17h.01"/>'),
        ('Background checks', '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.4-6 8-6s6.5 2 8 6"/>'),
        ('Risk management', '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>')]
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I_PHONE = '<path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'
HEX = 'polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%)'

BASE = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  position:relative;overflow:hidden;isolation:isolate;min-height:min(100svh,900px);display:flex;align-items:center;padding:clamp(96px,10vw,140px) max(20px,10%);font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;background:#0F1216}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h1,.P p,.P ul,.P li{margin:0;padding:0}.P ul{list-style:none!important}.P li::marker{content:none}
.P a{text-decoration:none!important}
.P-floor{position:absolute;left:-30%;right:-30%;top:-10%;bottom:-40%;z-index:-2;pointer-events:none;
  background-image:linear-gradient(rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(rgba(150,165,185,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.04) 1px,transparent 1px);
  background-size:96px 96px,96px 96px,12px 12px,12px 12px;transform:perspective(1100px) rotateX(38deg);transform-origin:50% 0;mask-image:linear-gradient(180deg,transparent,#000 15%,#000 75%,transparent)}
.P-in{position:relative;width:100%;max-width:1240px;margin:0 auto}
.P-kick{display:inline-flex;align-items:center;gap:10px;margin-bottom:24px;font:500 13.5px "Roboto Mono",monospace;color:#FF5A4E}
.P-kick::before{content:"";width:8px;height:8px;border-radius:50%;background:#FF5A4E;box-shadow:0 0 0 4px rgba(255,90,78,.2)}
.P h1{font-weight:800;font-size:clamp(46px,5.6vw,88px);line-height:.95;letter-spacing:-.05em;color:#F2EEE6}
.P-lead{margin-top:22px!important;color:#B4AFA5;font-size:18.5px;line-height:1.6;max-width:33em}
.P-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}
.P-cta,.P-ghost{display:inline-flex;align-items:center;gap:12px;height:58px;border-radius:999px;font-weight:700;font-size:16px;white-space:nowrap;transition:background-color .25s,border-color .25s}
.P-cta{padding:0 8px 0 28px;background:#D2332A;color:#fff!important;box-shadow:0 20px 40px -18px rgba(210,51,42,.8)}
.P-cta i{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P-ghost{padding:0 24px 0 20px;color:#F2EEE6!important;border:1px solid rgba(255,255,255,.2)}.P-ghost:hover{border-color:#F2EEE6}
.P-cta svg,.P-ghost svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P a:focus-visible{outline:3px solid #fff;outline-offset:4px}
.P-trust{display:flex;flex-wrap:wrap;gap:10px 22px;margin-top:30px;color:#A9A49A;font-size:14.5px;font-weight:600}
.P-trust span{display:inline-flex;align-items:center;gap:8px}
.P-trust span::before{content:"";width:7px;height:7px;clip-path:""" + HEX + """;background:#FF5A4E}
.P-rv{opacity:0;transform:translateY(18px);transition:opacity .8s ease,transform .9s cubic-bezier(.2,.7,.2,1)}
.P.in .P-rv{opacity:1;transform:none}
.P-ic{fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
"""
MOBILE = """
@media (max-width:860px){
.P{min-height:0;padding:96px 16px 64px!important}
.P h1{font-size:44px}
.P-lead{font-size:16.5px}
.P-btns{flex-direction:column}.P-cta,.P-ghost{width:100%;justify-content:space-between}.P-ghost{justify-content:center}
.P-trust{font-size:13.5px;gap:8px 16px}
}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}.P-rv{opacity:1;transform:none}}
"""
BTNS = (f'<div class="P-btns"><a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a>'
        f'<a class="P-ghost" href="{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true">{I_PHONE}</svg>Call {PHONE}</a></div>')
TRUST = '<div class="P-trust"><span>CA license No. 188693</span><span>BBB A+ since 2019</span><span>Los Angeles, CA</span></div>'
TXT = f'<span class="P-kick">Our services</span><h1 id="P-title">{H1}</h1><p class="P-lead">{LEAD}</p>{BTNS}{TRUST}'

# ---------- A: text left, service network right (6 hexes around hub, pulses on spokes)
A = """
.P-grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(32px,4vw,64px);align-items:center}
.P-net{position:relative;width:100%;max-width:560px;aspect-ratio:1/1;justify-self:end}
.P-net svg.P-lines{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.P-hub{position:absolute;left:50%;top:50%;width:26%;aspect-ratio:1/1.08;transform:translate(-50%,-50%);display:grid;place-items:center;
  clip-path:""" + HEX + """;background:linear-gradient(160deg,#FF5A4E,#A8241D);box-shadow:0 0 80px rgba(255,90,78,.5)}
.P-hub b{font-weight:800;font-size:clamp(16px,1.6vw,22px);letter-spacing:-.02em;color:#fff}
.P-halo{position:absolute;left:50%;top:50%;width:40%;aspect-ratio:1;border-radius:50%;transform:translate(-50%,-50%);border:1px dashed rgba(255,90,78,.35)}
.P.live .P-halo{animation:P-spin 30s linear infinite}
@keyframes P-spin{to{transform:translate(-50%,-50%) rotate(360deg)}}
.P-node{position:absolute;width:30%;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}
.P-node i{width:64px;height:70px;display:grid;place-items:center;clip-path:""" + HEX + """;background:#2C333C;position:relative;color:#FF5A4E;transition:background .3s,color .3s}
.P-node i::before{content:"";position:absolute;inset:1.5px;clip-path:inherit;background:linear-gradient(160deg,#1E242C,#14181D)}
.P-node i svg{position:relative;width:26px;height:26px}
.P-node span{font-weight:700;font-size:14.5px;color:#E4E0D8;line-height:1.25}
.P-node:hover i{background:#FF5A4E}
@media (max-width:980px){.P-grid{grid-template-columns:1fr}.P-net{justify-self:center;max-width:460px}}
@media (max-width:860px){.P-net{margin-top:8px}.P-node i{width:50px;height:55px}.P-node i svg{width:21px;height:21px}.P-node span{font-size:12.5px}.P-node{gap:7px}}
"""
def body_a():
    import math
    nodes, lines = '', ''
    for i, (n, ic) in enumerate(SERV):
        a = math.radians(-90 + i * 60)
        x, y = 50 + 39 * math.cos(a), 50 + 39 * math.sin(a)
        nodes += f'<div class="P-node" style="left:{x:.2f}%;top:{y:.2f}%"><i><svg class="P-ic" viewBox="0 0 24 24">{ic}</svg></i><span>{n}</span></div>'
        lines += (f'<path id="P-l{i}" d="M50 50 L{x:.2f} {y - 3:.2f}" stroke="rgba(255,90,78,.35)" stroke-width=".3" fill="none"/>'
                  f'<circle r=".9" fill="#FF8A80"><animateMotion dur="2.4s" begin="{i * .4:.1f}s" repeatCount="indefinite"><mpath href="#P-l{i}"/></animateMotion></circle>')
    net = (f'<div class="P-net P-rv" aria-hidden="true"><svg class="P-lines" viewBox="0 0 100 100" preserveAspectRatio="none">{lines}</svg>'
           f'<div class="P-halo"></div><div class="P-hub"><b>PCRMG</b></div>{nodes}</div>')
    return f'<div class="P-grid"><div class="P-rv">{TXT}</div>{net}</div>'

# ---------- B: centered statement, service rail + animated trace line under it
B = """
.P-glow{position:absolute;inset:0;z-index:-2;pointer-events:none;background:radial-gradient(700px 480px at 50% 30%,rgba(210,51,42,.18),transparent 70%)}
.P-c{text-align:center;max-width:980px;margin:0 auto}
.P-c .P-lead{margin-left:auto;margin-right:auto}
.P-c .P-btns,.P-c .P-trust{justify-content:center}
.P .P-rail{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px;margin-top:clamp(48px,6vw,72px)}
.P-rail li{display:flex;flex-direction:column;align-items:center;gap:12px;padding:22px 10px 20px;border-radius:18px;background:linear-gradient(180deg,#1A1F26,#13161B);border:1px solid rgba(255,255,255,.08);text-align:center;transition:border-color .3s,transform .3s}
.P-rail li:hover{border-color:rgba(255,90,78,.45);transform:translateY(-3px)}
.P-rail i{width:46px;height:50px;display:grid;place-items:center;clip-path:""" + HEX + """;background:rgba(210,51,42,.16);color:#FF5A4E}
.P-rail i svg{width:21px;height:21px}
.P-rail span{font-weight:700;font-size:14.5px;line-height:1.25;color:#E4E0D8}
.P-trace{position:relative;margin-top:28px;height:90px}
.P-trace svg{width:100%;height:100%;overflow:visible}
.P-dash{stroke-dasharray:6 8;animation:P-flow 1.6s linear infinite paused}
.P.live .P-dash{animation-play-state:running}
@keyframes P-flow{to{stroke-dashoffset:-28}}
@media (max-width:1100px){.P-rail{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:860px){.P-c{text-align:left}.P-c .P-btns,.P-c .P-trust{justify-content:flex-start}.P-c .P-lead{margin-left:0}
.P .P-rail{grid-template-columns:1fr 1fr;gap:10px;margin-top:36px}.P-rail li{flex-direction:row;padding:14px;gap:10px;text-align:left}.P-rail i{width:38px;height:42px;flex:none}.P-rail i svg{width:18px;height:18px}.P-rail span{font-size:13.5px}.P-trace{display:none}}
"""
TRACE = """<div class="P-trace" aria-hidden="true"><svg viewBox="0 0 1200 90" preserveAspectRatio="none">
<path id="P-tp" class="P-dash" d="M0 60 C150 60 180 20 320 20 S520 70 640 50 S880 10 1000 30 S1140 60 1200 40" fill="none" stroke="rgba(255,90,78,.55)" stroke-width="2"/>
<circle r="5" fill="#fff"><animateMotion dur="6s" repeatCount="indefinite"><mpath href="#P-tp"/></animateMotion></circle>
<g fill="#0F1216" stroke="#FF5A4E" stroke-width="2"><circle cx="320" cy="20" r="7"/><circle cx="640" cy="50" r="7"/><circle cx="1000" cy="30" r="7"/></g>
<g font-family="Roboto Mono,monospace" font-size="12" fill="#A9A49A"><text x="290" y="50">Wallet</text><text x="610" y="80">Bridge</text><text x="955" y="62">Exchange</text></g>
</svg></div>"""
def body_b():
    rail = '<ul class="P-rail P-rv" style="transition-delay:.15s">' + ''.join(f'<li><i aria-hidden="true"><svg class="P-ic" viewBox="0 0 24 24">{ic}</svg></i><span>{n}</span></li>' for n, ic in SERV) + '</ul>'
    return f'<div class="P-glow" aria-hidden="true"></div><div class="P-c P-rv">{TXT}</div>{rail}{TRACE}'

# ---------- C: text left, "sample report" mock right
C = """
.P-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,4vw,64px);align-items:center}
.P-doc{position:relative;justify-self:end;width:100%;max-width:540px;padding:26px;border-radius:24px;background:linear-gradient(180deg,#1A1F26,#13161B);border:1px solid rgba(255,255,255,.1);box-shadow:0 60px 100px -50px rgba(0,0,0,.95),0 0 0 1px rgba(255,90,78,.08);transform:rotate(-1.5deg)}
.P-doc::after{content:"";position:absolute;inset:auto -30px -30px auto;width:180px;height:180px;border-radius:50%;background:radial-gradient(circle,rgba(210,51,42,.35),transparent 70%);z-index:-1}
.P-dh{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-bottom:18px;border-bottom:1px solid rgba(255,255,255,.08)}
.P-dh b{font-size:17px;font-weight:800;letter-spacing:-.01em}
.P-dh small{display:block;margin-top:4px;font:500 12px "Roboto Mono",monospace;color:#A9A49A}
.P-tag{height:28px;padding:0 12px;display:inline-flex;align-items:center;border-radius:999px;background:rgba(210,51,42,.16);color:#FF5A4E;font:500 12px "Roboto Mono",monospace;white-space:nowrap}
.P-map{position:relative;margin:18px 0;height:170px;border-radius:16px;background:#0F1216;border:1px solid rgba(255,255,255,.06);overflow:hidden}
.P-map svg{position:absolute;inset:0;width:100%;height:100%}
.P-scan{position:absolute;left:0;right:0;top:0;height:40px;background:linear-gradient(180deg,transparent,rgba(255,90,78,.18),transparent);opacity:0}
.P.live .P-scan{animation:P-scan 3.2s ease-in-out infinite}
@keyframes P-scan{0%{top:-40px;opacity:0}15%{opacity:1}85%{opacity:1}100%{top:170px;opacity:0}}
.P-steps{display:grid;gap:10px}
.P-steps li{display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:12px;background:rgba(255,255,255,.03);font-size:14.5px;font-weight:600;color:#D9D4CB}
.P-steps li em{margin-left:auto;font:500 12px "Roboto Mono",monospace;font-style:normal;color:#A9A49A}
.P-steps li i{width:22px;height:22px;flex:none;border-radius:50%;display:grid;place-items:center;background:rgba(63,203,126,.16)}
.P-steps li i svg{width:13px;height:13px;fill:none;stroke:#3FCB7E;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.P-steps li.on i{background:rgba(255,90,78,.16)}
.P-steps li.on i::before{content:"";width:8px;height:8px;border-radius:50%;background:#FF5A4E}
.P.live .P-steps li.on i::before{animation:P-blink 1.2s ease-in-out infinite}
@keyframes P-blink{50%{opacity:.25}}
.P-cap{margin-top:14px!important;font:500 11.5px "Roboto Mono",monospace;color:#7E7A72;text-align:center}
.P .P-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}
.P-chips li{height:38px;padding:0 14px;display:inline-flex;align-items:center;gap:8px;border-radius:999px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.03);font-size:14px;font-weight:600;color:#D9D4CB}
.P-chips li svg{width:15px;height:15px;color:#FF5A4E}
@media (max-width:980px){.P-grid{grid-template-columns:1fr}.P-doc{justify-self:center;transform:none}}
@media (max-width:860px){.P-doc{padding:18px;border-radius:20px}.P-map{height:140px}.P-steps li{font-size:13.5px;padding:10px 12px}}
"""
CHK = '<svg viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
MAP = """<svg viewBox="0 0 480 170" preserveAspectRatio="xMidYMid meet">
<g fill="none" stroke="rgba(255,90,78,.5)" stroke-width="1.5"><path id="P-mp" d="M40 120 L150 60 L270 105 L390 50"/><path d="M150 60 L210 25 M270 105 L330 145"/></g>
<circle r="4" fill="#fff"><animateMotion dur="3s" repeatCount="indefinite"><mpath href="#P-mp"/></animateMotion></circle>
<g stroke="#FF5A4E" stroke-width="1.5" fill="#1A1F26"><polygon points="40,108 50,114 50,126 40,132 30,126 30,114"/><polygon points="150,48 160,54 160,66 150,72 140,66 140,54"/><polygon points="270,93 280,99 280,111 270,117 260,111 260,99"/><polygon points="210,17 217,21 217,29 210,33 203,29 203,21"/><polygon points="330,137 337,141 337,149 330,153 323,149 323,141"/></g>
<polygon points="390,34 404,42 404,58 390,66 376,58 376,42" fill="#F2A93B"/>
<g font-family="Roboto Mono,monospace" font-size="10.5" fill="#A9A49A"><text x="20" y="150">Victim wallet</text><text x="350" y="24" fill="#F2A93B">Exchange</text></g>
</svg>"""
def body_c():
    doc = (f'<div class="P-doc P-rv" aria-hidden="true" style="transition-delay:.15s"><div class="P-dh"><div><b>Blockchain tracing report</b><small>Sample case file</small></div><span class="P-tag">In progress</span></div>'
           f'<div class="P-map">{MAP}<div class="P-scan"></div></div>'
           f'<ul class="P-steps"><li><i>{CHK}</i>Case received<em>Step 1</em></li><li><i>{CHK}</i>Case review<em>Step 2</em></li>'
           f'<li class="on"><i></i>Tracing funds across chains<em>Step 3</em></li></ul><p class="P-cap">Illustration only, not a real case.</p></div>')
    chips = '<ul class="P-chips">' + ''.join(f'<li><svg class="P-ic" viewBox="0 0 24 24" aria-hidden="true">{ic}</svg>{n}</li>' for n, ic in SERV) + '</ul>'
    return f'<div class="P-grid"><div class="P-rv">{TXT}{chips}</div>{doc}</div>'

JS = """
(() => { const r = document.querySelector('.P'); if (!r) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches){ r.classList.add('in'); r.querySelectorAll('svg').forEach(s => s.pauseAnimations && s.pauseAnimations()); return; }
  requestAnimationFrame(() => r.classList.add('in'));
  new IntersectionObserver(es => es.forEach(e => { r.classList.toggle('live', e.isIntersecting);
    r.querySelectorAll('svg').forEach(s => { if (s.pauseAnimations) e.isIntersecting ? s.unpauseAnimations() : s.pauseAnimations(); }); }), { threshold:0 }).observe(r);
})();
"""
def page(P, body, css):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE}{css}{MOBILE}</style>
<section class="P" id="services-hero" aria-labelledby="P-title">
<div class="P-floor" aria-hidden="true"></div>
<div class="P-in">{body}</div>
</section>
<script>{JS}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), (' P-', f' {P}-')]:
        block = block.replace(a, b)
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body style="margin:0;background:#0F1216">\n{block}\n</body></html>\n')
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')
page('ha', body_a(), A)
page('hb', body_b(), B)
page('hc', body_c(), C)
print('ok')
