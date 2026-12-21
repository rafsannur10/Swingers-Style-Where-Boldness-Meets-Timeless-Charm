# Work process: 3 centered timeline designs. Writes pa/pb/pc .html + -elementor.txt
import pathlib
OUT = pathlib.Path(__file__).parent
CONTACT = '/contact-crypto-scam-recovery/'
STEPS = [
    ('Submit your case', 'Tell us what happened through our secure case form. Share the wallet addresses, transaction IDs (hashes), dates, amounts and any screenshots or messages from the scammer. The more detail you give, the more we can trace.',
     '<path d="M12 15V4M7.5 8.5 12 4l4.5 4.5"/><path d="M4 14v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/>'),
    ('Case review', 'A licensed investigator reviews your information and confirms which transactions can be followed on the blockchain. We explain what is realistic for your case before any work begins, with no false promises.',
     '<circle cx="10.5" cy="10.5" r="6"/><path d="m20 20-5-5"/><path d="M8 10.5h5"/>'),
    ('Blockchain tracing', 'Using professional blockchain analysis tools, we follow your funds from wallet to wallet and across chains, mixers and bridges. We map where the money went and flag any exchange or service it reached.',
     '<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M7 7l3.8 9M17 7l-3.8 9M7.2 6h9.6"/>'),
    ('Forensic report', 'You receive a clear, professional report with a visual fund-flow map, the wallets involved, transaction details and our findings. It is written so police, banks, exchanges and attorneys can understand it.',
     '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6"/><path d="m9 17 1.6 1.6L14 15.2"/>'),
    ('Next steps', 'We guide you on where to take your report: local police, the FBI IC3, the exchanges that received the funds, or your attorney. If they need more information, we can support them with our findings.',
     '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="M9 12h6M12.5 9l3 3-3 3"/>'),
]

BASE = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  position:relative;overflow:hidden;isolation:isolate;padding:clamp(80px,9vw,136px) max(20px,10%);font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;background:#0F1216;--g:18px}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h2,.P h3,.P p,.P ol,.P li{margin:0;padding:0}
.P-floor{position:absolute;left:-30%;right:-30%;top:-10%;bottom:-40%;z-index:-2;pointer-events:none;
  background-image:linear-gradient(rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(rgba(150,165,185,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.04) 1px,transparent 1px);
  background-size:96px 96px,96px 96px,12px 12px,12px 12px;transform:perspective(1100px) rotateX(38deg);transform-origin:50% 0;mask-image:linear-gradient(180deg,transparent,#000 15%,#000 75%,transparent)}
.P-glow{position:absolute;inset:0;z-index:-2;pointer-events:none;background:radial-gradient(560px 700px at 50% 55%,rgba(210,51,42,.14),transparent 70%)}
.P-head{text-align:center;max-width:760px;margin:0 auto clamp(48px,6vw,76px)}
.P h2{font-weight:800;font-size:clamp(42px,4.8vw,76px);line-height:.95;letter-spacing:-.05em}
.P-head p{margin-top:16px;color:#A9A49A;font-size:17.5px;line-height:1.55}
.P-steps{list-style:none!important;display:grid;grid-template-columns:1fr;gap:var(--g);margin:0 auto!important}
.P-s{position:relative;list-style:none!important;min-width:0}.P-s::marker{content:none}
.P-node{position:relative;z-index:1;width:72px;height:72px;display:grid;place-items:center;flex:none}
.P-hex{position:absolute;inset:0;clip-path:polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%);background:#2C333C;transition:background .5s}
.P-hex::after{content:"";position:absolute;inset:2px;clip-path:inherit;background:linear-gradient(160deg,#1C2128,#12151A);transition:background .5s}
.P-node svg{position:relative;width:28px;height:28px;fill:none;stroke:#9AA9C2;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;transition:stroke .5s}
.P-ping{position:absolute;inset:-10px;border-radius:50%;border:1.5px solid #FF5A4E;opacity:0}
.P-track,.P-line{position:absolute;width:2px;border-radius:2px}
.P-track{background:rgba(255,255,255,.1)}
.P-line{background:linear-gradient(180deg,#D2332A,#FF5A4E);transform:scaleY(0);transform-origin:top;transition:transform .5s cubic-bezier(.6,0,.2,1)}
.P-dot{position:absolute;left:-4px;top:0;width:10px;height:10px;border-radius:50%;background:#fff;box-shadow:0 0 0 4px rgba(255,90,78,.25),0 0 16px 4px rgba(255,90,78,.7);opacity:0}
.P-card{position:relative;z-index:1;display:flex;flex-direction:column;gap:10px;padding:30px 34px 32px;border-radius:22px;
  background:linear-gradient(180deg,#1A1F26,#13161B);border:1px solid rgba(255,255,255,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.05),0 30px 60px -40px rgba(0,0,0,.9);transition:border-color .4s}
.P-n{font:500 13.5px "Roboto Mono",monospace;color:#FF5A4E;letter-spacing:.04em}
.P-card h3{font-size:clamp(22px,1.9vw,28px);font-weight:800;letter-spacing:-.025em;line-height:1.2;color:#F2EEE6}
.P-card p{font-size:17px;line-height:1.6;color:#B4AFA5}
.P-s:hover .P-card{border-color:rgba(255,90,78,.45)}
.P-card,.P-node{opacity:0;transform:translateY(18px);transition:opacity .6s ease,transform .7s cubic-bezier(.2,.7,.2,1),border-color .4s}
.P.in .P-card,.P.in .P-node{opacity:1;transform:none}
.P.in .P-hex{background:linear-gradient(160deg,#FF5A4E,#A8241D)}
.P.in .P-hex::after{background:linear-gradient(160deg,#3A1513,#1A0F10)}
.P.in .P-node svg{stroke:#fff}
.P.in .P-line{transform:none}
.P.live .P-dot{animation:P-run 5s linear infinite}
.P.live .P-ping{animation:P-ping 5s cubic-bezier(.2,.7,.2,1) infinite}
@keyframes P-run{0%{top:0;opacity:0}2%{opacity:1}17%{opacity:1}19%{top:100%;opacity:0}100%{top:100%;opacity:0}}
@keyframes P-ping{0%{transform:scale(.7);opacity:.9}14%{transform:scale(1.25);opacity:0}100%{opacity:0}}
.P-end{display:flex;justify-content:center;margin-top:clamp(40px,5vw,64px)}
.P-cta{display:inline-flex;align-items:center;gap:12px;height:56px;padding:0 8px 0 28px;border-radius:999px;background:#D2332A;color:#fff!important;text-decoration:none!important;font-weight:700;font-size:16px;box-shadow:0 20px 40px -18px rgba(210,51,42,.8);transition:background-color .25s}
.P-cta i{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P-cta:focus-visible{outline:3px solid #fff;outline-offset:4px}
"""
MOBILE_BASE = """
@media (max-width:860px){
.P{padding:68px 16px!important;--g:14px}
.P-head{margin-bottom:36px;padding:0 4px}.P-head p{font-size:16px}
.P-card{padding:22px 20px 24px;gap:8px;border-radius:18px}
.P-card h3{font-size:21px}.P-card p{font-size:16px}
.P-end{margin-top:32px}.P-cta{width:100%;justify-content:space-between}
}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}.P-card,.P-node{opacity:1;transform:none}}
"""
RAIL_MOBILE = """
@media (max-width:860px){
.P-steps{max-width:none!important}
.P-s{display:grid!important;grid-template-columns:56px minmax(0,1fr)!important;column-gap:12px!important;align-items:start!important}
.P-s .P-node{grid-column:1!important;grid-row:1!important;width:56px;height:56px;margin:12px 0 0!important}.P-node svg{width:22px;height:22px}
.P-s .P-card{grid-column:2!important;grid-row:1!important;text-align:left!important;align-items:stretch!important}
.P-s .P-track,.P-s .P-line{left:27px!important;right:auto!important;top:76px!important;height:calc(100% + var(--g) - 70px)!important}
}
"""

# A: centered single column, rail on the left of cards
A = """
.P-steps{max-width:880px}
.P-s{display:grid;grid-template-columns:72px minmax(0,1fr);column-gap:24px;align-items:start}
.P-node{margin-top:14px}
.P-track,.P-line{left:35px;top:92px;height:calc(100% + var(--g) - 84px)}
"""
# B: centered spine, cards alternate left / right
B = """
.P-steps{max-width:1140px}
.P-s{display:grid;grid-template-columns:minmax(0,1fr) 72px minmax(0,1fr);column-gap:32px;align-items:center}
.P-node{grid-column:2;grid-row:1}
.P-s:nth-child(odd) .P-card{grid-column:1;grid-row:1;text-align:right;align-items:flex-end}
.P-s:nth-child(even) .P-card{grid-column:3;grid-row:1}
.P-track,.P-line{left:calc(50% - 1px);top:calc(50% + 40px);height:calc(100% + var(--g) - 80px)}
.P-card::after{content:"";position:absolute;top:50%;width:32px;height:2px;background:rgba(255,90,78,.5)}
.P-s:nth-child(odd) .P-card::after{right:-33px}.P-s:nth-child(even) .P-card::after{left:-33px}
@media (max-width:860px){.P-card::after{display:none}}
"""
# C: centered stack, node above each card, line runs through the middle
C = """
.P-steps{max-width:760px}
.P-s{display:flex;flex-direction:column;align-items:center}
.P-node{margin-bottom:-36px;z-index:2}
.P-card{width:100%;text-align:center;align-items:center;padding:58px 40px 34px}
.P-card p{max-width:30em}
.P-track,.P-line{left:calc(50% - 1px);top:36px;height:calc(100% + var(--g));z-index:0}
.P-s:last-child .P-track,.P-s:last-child .P-line{display:none}
@media (max-width:860px){.P-card{padding:56px 20px 24px!important}}
"""

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def steps():
    out = []
    for i, (t, d, ic) in enumerate(STEPS):
        conn = '' if i == len(STEPS) - 1 else (f'<span class="P-track" aria-hidden="true"></span><span class="P-line" style="transition-delay:{.35 + i*.45:.2f}s" aria-hidden="true">'
                                              f'<span class="P-dot" style="animation-delay:{i}s"></span></span>')
        out.append(f'<li class="P-s">{conn}<span class="P-node" style="transition-delay:{i*.45:.2f}s" aria-hidden="true"><span class="P-hex"></span>'
                   f'<svg viewBox="0 0 24 24">{ic}</svg><span class="P-ping" style="animation-delay:{i}s"></span></span>'
                   f'<div class="P-card" style="transition-delay:{.1 + i*.45:.2f}s"><span class="P-n">0{i+1}</span><h3>{t}</h3><p>{d}</p></div></li>')
    return ''.join(out)

HTML = f"""<section class="P" id="process" aria-labelledby="P-title">
<div class="P-floor" aria-hidden="true"></div><div class="P-glow" aria-hidden="true"></div>
<header class="P-head"><h2 id="P-title">How it works.</h2><p>Five clear steps, from your first message to a finished forensic report. Here is exactly what happens after you contact us.</p></header>
<ol class="P-steps">{steps()}</ol>
<div class="P-end"><a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a></div>
</section>"""
JS = """
(() => { const r = document.querySelector('.P'); if (!r) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches){ r.classList.add('in'); return; }
  let t; new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting){ r.classList.add('in'); clearTimeout(t); t = setTimeout(() => r.classList.add('live'), 2600); }
    else r.classList.remove('live');
  }), { threshold:.1 }).observe(r);
})();
"""
def page(P, css):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE}{css}{MOBILE_BASE}</style>
{HTML}
<script>{JS}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), (' P-', f' {P}-')]:
        block = block.replace(a, b)
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body style="margin:0">\n{block}\n</body></html>\n')
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')
page('pa', A + RAIL_MOBILE)
page('pb', B + RAIL_MOBILE)
page('pc', C)
print('ok')
