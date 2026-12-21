# Section 5 (work process): 5-step animated timeline. Writes wp.html + ../pcrmg-section5-process.txt
import pathlib
OUT = pathlib.Path(__file__).parent
CONTACT = '/contact-us/'

STEPS = [
    ('Submit your case', 'Share wallet addresses, transaction IDs and screenshots.',
     '<path d="M12 15V4M7.5 8.5 12 4l4.5 4.5"/><path d="M4 14v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/>'),
    ('Case review', 'An investigator checks what can be traced.',
     '<circle cx="10.5" cy="10.5" r="6"/><path d="m20 20-5-5"/><path d="M8 10.5h5"/>'),
    ('Blockchain tracing', 'We follow the funds across wallets and chains.',
     '<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M7 7l3.8 9M17 7l-3.8 9M7.2 6h9.6"/>'),
    ('Forensic report', 'Clear findings, ready to use as evidence.',
     '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6"/><path d="m9 17 1.6 1.6L14 15.2"/>'),
    ('Next steps', 'Take the report to police, IC3, exchanges or your attorney.',
     '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="M9 12h6M12.5 9l3 3-3 3"/>'),
]

CSS = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  position:relative;overflow:hidden;isolation:isolate;padding:clamp(80px,9vw,136px) max(20px,10%);font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;background:#0F1216;--g:16px}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h2,.P h3,.P p,.P ol,.P li{margin:0;padding:0}
.P-floor{position:absolute;left:-30%;right:-30%;top:-10%;bottom:-40%;z-index:-1;pointer-events:none;
  background-image:linear-gradient(rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(rgba(150,165,185,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.04) 1px,transparent 1px);
  background-size:96px 96px,96px 96px,12px 12px,12px 12px;transform:perspective(1100px) rotateX(38deg);transform-origin:50% 0;mask-image:linear-gradient(180deg,transparent,#000 15%,#000 75%,transparent)}
.P-glow{position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(640px 360px at 50% 44%,rgba(210,51,42,.14),transparent 70%)}

/* head */
.P-head{display:flex;justify-content:space-between;align-items:flex-end;gap:32px;margin-bottom:clamp(48px,6vw,84px)}
.P h2{font-weight:800;font-size:clamp(42px,4.8vw,76px);line-height:.95;letter-spacing:-.05em}
.P-head p{color:#A9A49A;font-size:16.5px;line-height:1.55;max-width:24em;text-align:right}

/* steps */
.P-steps{list-style:none!important;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:var(--g)}
.P-s{position:relative;list-style:none!important;display:flex;flex-direction:column;align-items:center;min-width:0}
.P-s::marker{content:none}

/* connector to next node (desktop: horizontal) */
.P-s:not(:last-child)::before{content:"";position:absolute;top:35px;left:calc(50% + 40px);width:calc(100% + var(--g) - 80px);height:2px;background:rgba(255,255,255,.1);border-radius:2px}
.P-line{position:absolute;top:35px;left:calc(50% + 40px);width:calc(100% + var(--g) - 80px);height:2px;border-radius:2px;background:linear-gradient(90deg,#D2332A,#FF5A4E);transform:scaleX(0);transform-origin:left;transition:transform .5s cubic-bezier(.6,0,.2,1)}
.P-dot{position:absolute;top:-4px;left:0;width:10px;height:10px;margin-left:-5px;border-radius:50%;background:#fff;box-shadow:0 0 0 4px rgba(255,90,78,.25),0 0 16px 4px rgba(255,90,78,.7);opacity:0}

/* node */
.P-node{position:relative;width:72px;height:72px;display:grid;place-items:center;flex:none}
.P-hex{position:absolute;inset:0;clip-path:polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%);background:#2C333C;transition:background .5s}
.P-hex::after{content:"";position:absolute;inset:2px;clip-path:inherit;background:linear-gradient(160deg,#1C2128,#12151A);transition:background .5s}
.P-node svg{position:relative;width:26px;height:26px;fill:none;stroke:#9AA9C2;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;transition:stroke .5s}
.P-ping{position:absolute;inset:-10px;border-radius:50%;border:1.5px solid #FF5A4E;opacity:0}

/* card */
.P-card{margin-top:22px;width:100%;flex:1;display:flex;flex-direction:column;gap:8px;padding:22px 20px 24px;border-radius:18px;text-align:center;
  background:linear-gradient(180deg,rgba(28,33,40,.9),rgba(18,21,26,.9));border:1px solid rgba(255,255,255,.07);box-shadow:inset 0 1px 0 rgba(255,255,255,.05);
  transition:border-color .4s,transform .5s cubic-bezier(.2,.7,.2,1)}
.P-n{font:500 12.5px "Roboto Mono",monospace;color:#FF5A4E;letter-spacing:.04em}
.P-card h3{font-size:18px;font-weight:700;letter-spacing:-.015em;line-height:1.25;color:#F2EEE6}
.P-card p{font-size:14px;line-height:1.5;color:#A9A49A}
.P-s:hover .P-card{border-color:rgba(255,90,78,.45);transform:translateY(-4px)}

/* reveal */
.P-card,.P-node{opacity:0;transform:translateY(18px);transition:opacity .6s ease,transform .7s cubic-bezier(.2,.7,.2,1),border-color .4s}
.P.in .P-card,.P.in .P-node{opacity:1;transform:none}
.P.in .P-s:hover .P-card{transform:translateY(-4px)}
.P.in .P-hex{background:linear-gradient(160deg,#FF5A4E,#A8241D)}
.P.in .P-hex::after{background:linear-gradient(160deg,#3A1513,#1A0F10)}
.P.in .P-node svg{stroke:#fff}
.P.in .P-line{transform:none}
.P.live .P-dot{animation:P-run 5s linear infinite}
.P.live .P-ping{animation:P-ping 5s cubic-bezier(.2,.7,.2,1) infinite}
@keyframes P-run{0%{left:0;opacity:0}2%{opacity:1}17%{opacity:1}19%{left:100%;opacity:0}100%{left:100%;opacity:0}}
@keyframes P-ping{0%{transform:scale(.7);opacity:.9}14%{transform:scale(1.25);opacity:0}100%{opacity:0}}

/* CTA */
.P-end{display:flex;justify-content:center;margin-top:clamp(40px,5vw,64px)}
.P-cta{display:inline-flex;align-items:center;gap:12px;height:54px;padding:0 8px 0 26px;border-radius:999px;background:#D2332A;color:#fff!important;text-decoration:none!important;font-weight:700;font-size:16px;box-shadow:0 20px 40px -18px rgba(210,51,42,.8);transition:background-color .25s}
.P-cta i{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P-cta:focus-visible{outline:3px solid #fff;outline-offset:4px}

/* tablet: 5 narrow columns get tight, keep text smaller */
@media (max-width:1180px){.P-card{padding:18px 14px 20px}.P-card h3{font-size:16px}.P-card p{font-size:13px}}

/* mobile: vertical timeline */
@media (max-width:860px){
.P{padding:68px 16px!important;--g:12px}
.P-head{flex-direction:column;align-items:flex-start;gap:14px;padding:0 4px;margin-bottom:36px}
.P-head p{text-align:left;font-size:16px}
.P-steps{grid-template-columns:1fr!important;gap:var(--g)}
.P-s{display:grid;grid-template-columns:56px minmax(0,1fr);column-gap:14px;align-items:start}
.P-node{width:56px;height:56px;margin-top:10px}
.P-node svg{width:22px;height:22px}
.P-s:not(:last-child)::before{top:72px;left:27px;width:2px;height:calc(100% + var(--g) - 68px)}
.P-line{top:72px;left:27px;width:2px;height:calc(100% + var(--g) - 68px);transform:scaleY(0);transform-origin:top;background:linear-gradient(180deg,#D2332A,#FF5A4E)}
.P.in .P-line{transform:none}
.P-dot{left:-4px;top:0;margin:0 0 0 0}
.P.live .P-dot{animation-name:P-runv}
@keyframes P-runv{0%{top:0;opacity:0}2%{opacity:1}17%{opacity:1}19%{top:100%;opacity:0}100%{top:100%;opacity:0}}
.P-card{margin-top:0;text-align:left;padding:16px 16px 18px;gap:5px;border-radius:16px}
.P-card h3{font-size:17px}.P-card p{font-size:14px}
.P-end{margin-top:32px}
.P-cta{width:100%;justify-content:space-between}
}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}.P-card,.P-node{opacity:1;transform:none}}
"""

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
lis = []
for i, (t, d, ic) in enumerate(STEPS):
    conn = '' if i == len(STEPS) - 1 else f'<span class="P-line" style="transition-delay:{.35 + i*.45:.2f}s" aria-hidden="true"><span class="P-dot" style="animation-delay:{i}s"></span></span>'
    lis.append(f'<li class="P-s">{conn}<span class="P-node" style="transition-delay:{i*.45:.2f}s" aria-hidden="true"><span class="P-hex"></span>'
               f'<svg viewBox="0 0 24 24">{ic}</svg><span class="P-ping" style="animation-delay:{i}s"></span></span>'
               f'<div class="P-card" style="transition-delay:{.1 + i*.45:.2f}s"><span class="P-n">0{i+1}</span><h3>{t}</h3><p>{d}</p></div></li>')

HTML = f"""<section class="P" id="process" aria-labelledby="P-title">
<div class="P-floor" aria-hidden="true"></div><div class="P-glow" aria-hidden="true"></div>
<header class="P-head"><h2 id="P-title">How it works.</h2><p>Five clear steps, from your first message to a finished report.</p></header>
<ol class="P-steps">{''.join(lis)}</ol>
<div class="P-end"><a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a></div>
</section>"""

JS = """
(() => { const r = document.querySelector('.P'); if (!r) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches){ r.classList.add('in'); return; }
  let t; new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting){ r.classList.add('in'); clearTimeout(t); t = setTimeout(() => r.classList.add('live'), 2600); }
    else r.classList.remove('live');
  }), { threshold:.15 }).observe(r);
})();
"""

P = 'wp'
block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{CSS}</style>
{HTML}
<script>{JS}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
             ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), ('animation-name:P-', f'animation-name:{P}-'), (' P-', f' {P}-')]:
    block = block.replace(a, b)
(OUT / 'wp.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Process</title></head>\n<body style="margin:0">\n{block}\n</body></html>\n')
(OUT.parent / 'pcrmg-section5-process.txt').write_text(block + '\n')
print('ok')
