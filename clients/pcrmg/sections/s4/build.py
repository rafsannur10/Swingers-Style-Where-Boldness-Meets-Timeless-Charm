# Section 4 (services): five dark grid designs. Writes sN.html + sN-elementor.txt.
import pathlib
OUT = pathlib.Path(__file__).parent
SERV = [  # name, short line
    ('Crypto Tracing', 'Follow funds across wallets and chains'),
    ('Forensic Report', 'Clear, evidence-ready findings'),
    ('Wallet Investigation', 'Map linked addresses'),
    ('Exchange Identification', 'Find where funds landed'),
    ('Scam Assessment', 'Check a platform before you pay'),
    ('Law Enforcement Support', 'Case files for police and IC3'),
]
IC = [
    '<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M7 7l3.8 9M17 7l-3.8 9M7.2 6h9.6"/>',
    '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h3"/><path d="m14 17 1.5 1.5L19 15"/>',
    '<path d="M4 7.5A2.5 2.5 0 0 1 6.5 5H18v4"/><path d="M4 7.5V18a2 2 0 0 0 2 2h14V9H6.5A2.5 2.5 0 0 1 4 7.5z"/><circle cx="16" cy="14.5" r="1.3"/>',
    '<path d="M3 21h18M4 10h16M12 3 3.5 8h17zM6 10v8M10 10v8M14 10v8M18 10v8"/>',
    '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="M12 8.5v4.5M12 16h.01"/>',
    '<path d="M12 2.8 14.6 8l5.7.8-4.1 4 1 5.7L12 15.8l-5.2 2.7 1-5.7-4.1-4 5.7-.8z"/>',
]
ic = lambda i, c='ic': f'<svg class="P-{c}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{IC[i]}</svg>'

BASE = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  position:relative;overflow:hidden;isolation:isolate;padding:clamp(72px,9vw,128px) max(20px,10%);font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h2{margin:0;font-weight:800;line-height:.98;letter-spacing:-.045em;font-size:clamp(38px,4.4vw,68px)}
.P h3{margin:0;font-weight:700;letter-spacing:-.01em}
.P p{margin:0}
.P [data-rv]{opacity:0;transform:translateY(20px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1)}
.P.in-view [data-rv]{opacity:1;transform:none}
.P-grid-bg{position:absolute;left:-30%;right:-30%;top:-10%;bottom:-40%;z-index:-1;pointer-events:none;
  background-image:linear-gradient(rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(rgba(150,165,185,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.04) 1px,transparent 1px);
  background-size:96px 96px,96px 96px,12px 12px,12px 12px;transform:perspective(1100px) rotateX(38deg);transform-origin:50% 0;mask-image:linear-gradient(180deg,transparent,#000 15%,#000 75%,transparent)}
@media (max-width:980px){.P-grid-bg{background-size:64px 64px,64px 64px,10px 10px,10px 10px}}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}.P [data-rv]{opacity:1;transform:none}}
"""
JS = """
(() => { const r = document.querySelector('.P'); if (!r) return;
  r.querySelectorAll('[data-rv]').forEach(e => e.style.transitionDelay = (e.dataset.rv || 0) + 'ms');
  new IntersectionObserver((es, io) => es.forEach(e => { if (e.isIntersecting){ r.classList.add('in-view'); io.disconnect(); } }), { threshold:.1 }).observe(r); })();
"""
GRIDBG = '<div class="P-grid-bg" aria-hidden="true"></div>'

def page(P, title, css, html):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE}{css}</style>
{html}
<script>{JS}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P:', f'.{P}:'), ('.P.', f'.{P}.'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), (' P-', f' {P}-')]:
        block = block.replace(a, b)
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title></head>\n<body style="margin:0">\n{block}\n</body></html>\n')
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')

H = '<h2 id="P-title">What we do.</h2>'
SUB = 'Blockchain investigation for fraud victims.'
sec = lambda body, extra='': f'<section class="P" id="services" aria-labelledby="P-title">{extra}{body}</section>'

# ---------------------------------------------------------------- 1. Bento (hero graphite + floor grid)
S1_CSS = """
.P{background:#0F1216}
.P-head{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;margin-bottom:clamp(28px,4vw,48px)}
.P-head p{color:#A9A49A;font-size:17px}
.P-bento{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:minmax(170px,auto);gap:14px}
.P-t{position:relative;display:flex;flex-direction:column;justify-content:flex-end;gap:6px;padding:24px;border-radius:20px;background:rgba(28,33,40,.82);border:1px solid #2A3038;backdrop-filter:blur(4px);overflow:hidden;transition:border-color .3s,transform .35s cubic-bezier(.2,.7,.2,1)}
.P-t:hover{border-color:#D2332A;transform:translateY(-4px)}
.P-t .P-ic{position:absolute;top:22px;left:22px;width:44px;height:44px;padding:10px;border-radius:12px;background:#252B33;color:#F2EEE6}
.P-t h3{font-size:19px}.P-t p{font-size:14px;color:#A9A49A}
.P-t:nth-child(1){grid-column:span 2;grid-row:span 2;background:linear-gradient(150deg,#D2332A,#8E1F19);border:0}
.P-t:nth-child(1) .P-ic{background:rgba(255,255,255,.16)}.P-t:nth-child(1) p{color:#FFD9D4}.P-t:nth-child(1) h3{font-size:clamp(26px,2.4vw,36px);letter-spacing:-.03em}
.P-t:nth-child(4),.P-t:nth-child(5),.P-t:nth-child(6){grid-column:span 2}
.P-viz{position:absolute;right:-10px;top:30px;width:72%;opacity:.95}
.P-viz path{stroke-dasharray:6 8;animation:P-dash 2.4s linear infinite}
@keyframes P-dash{to{stroke-dashoffset:-56}}
@media (max-width:980px){
.P{padding:64px 16px!important}
.P-head{flex-direction:column;align-items:flex-start;gap:12px;padding:0 4px}.P-head p{font-size:16px}
.P-bento{grid-template-columns:1fr 1fr!important;grid-auto-rows:auto!important;gap:10px!important}
.P-t{padding:16px;min-height:150px;border-radius:16px;justify-content:flex-end}
.P-t .P-ic{top:16px;left:16px;width:38px;height:38px;padding:8px}
.P-t h3{font-size:15.5px}.P-t p{display:none}
.P-t:nth-child(1){grid-column:span 2!important;grid-row:auto!important;min-height:220px}
.P-t:nth-child(1) p{display:block;font-size:14px}.P-t:nth-child(1) h3{font-size:26px}
.P-t:nth-child(4),.P-t:nth-child(5){grid-column:auto!important}
.P-t:nth-child(6){grid-column:span 2!important;min-height:110px}
.P-viz{width:56%;top:18px;right:12px}
}
"""
VIZ = '<svg class="P-viz" viewBox="0 0 300 150" aria-hidden="true" fill="none"><path d="M20 120 L110 60 L190 95 L280 30" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/><g fill="#0F1216" stroke="#fff" stroke-width="2.4"><circle cx="20" cy="120" r="9"/><circle cx="110" cy="60" r="9"/><circle cx="190" cy="95" r="9"/><circle cx="280" cy="30" r="11"/></g><circle cx="280" cy="30" r="4" fill="#fff"/></svg>'
t1 = ''.join(f'<li class="P-t" data-rv="{80*k}">{ic(k)}{VIZ if k==0 else ""}<h3>{n}</h3><p>{d}</p></li>' for k, (n, d) in enumerate(SERV))
page('s1', 'Services 1: Bento', S1_CSS, sec(f'<header class="P-head" data-rv="0">{H}<p>{SUB}</p></header><ul class="P-bento">{t1}</ul>', GRIDBG))

# ---------------------------------------------------------------- 2. Ink tiles with big index + red hover fill
S2_CSS = """
.P{background:#0E1B2C}
.P::before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(700px 420px at 100% 0%,rgba(210,51,42,.22),transparent 65%)}
.P-head{text-align:center;margin:0 auto clamp(32px,4vw,56px);max-width:640px}
.P-head p{margin-top:12px;color:#9DAAC0;font-size:17px}
.P-g{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:#24354E;border:1px solid #24354E;border-radius:22px;overflow:hidden}
.P-c{position:relative;display:flex;flex-direction:column;gap:10px;padding:34px 30px 32px;background:#0E1B2C;transition:background-color .35s}
.P-c::before{content:"";position:absolute;inset:0;background:#D2332A;transform:scaleY(0);transform-origin:bottom;transition:transform .45s cubic-bezier(.2,.7,.2,1);z-index:0}
.P-c>*{position:relative;z-index:1}
.P-c:hover::before{transform:none}
.P-n{font:500 13px "Roboto Mono",monospace;color:#5E6E88;transition:color .3s}
.P-c .P-ic{width:46px;height:46px;color:#D2332A;margin:18px 0 8px;transition:color .3s}
.P-c h3{font-size:20px}.P-c p{font-size:14.5px;color:#9DAAC0;transition:color .3s}
.P-c:hover .P-ic,.P-c:hover p,.P-c:hover .P-n{color:#fff}
@media (max-width:980px){
.P{padding:64px 16px!important}
.P-head p{font-size:16px}
.P-g{grid-template-columns:1fr 1fr!important;border-radius:18px}
.P-c{padding:20px 16px 22px;gap:6px}
.P-c .P-ic{width:34px;height:34px;margin:8px 0 6px}
.P-c h3{font-size:15.5px}.P-c p{font-size:12.5px}
}
"""
t2 = ''.join(f'<li class="P-c" data-rv="{70*k}"><span class="P-n">0{k+1}</span>{ic(k)}<h3>{n}</h3><p>{d}</p></li>' for k, (n, d) in enumerate(SERV))
page('s2', 'Services 2: Ink grid', S2_CSS, sec(f'<header class="P-head" data-rv="0">{H}<p>{SUB}</p></header><ul class="P-g">{t2}</ul>'))

# ---------------------------------------------------------------- 3. Split: sticky heading + icon rows (graphite + floor grid)
S3_CSS = """
.P{background:#0F1216}
.P-in{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(32px,6vw,96px);align-items:start}
.P-head p{margin-top:16px;color:#A9A49A;font-size:17px;max-width:20em}
.P-head .P-bar{display:block;width:64px;height:4px;border-radius:2px;background:#D2332A;margin-top:28px}
.P-g{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:14px}
.P-c{display:flex;flex-direction:column;gap:14px;padding:24px;border-radius:18px;background:linear-gradient(180deg,#1A1F26,#14181D);border:1px solid #262C34;transition:border-color .3s,box-shadow .3s}
.P-c:hover{border-color:#3A424D;box-shadow:0 20px 40px -24px rgba(0,0,0,.8)}
.P-dot{display:grid;place-items:center;width:52px;height:52px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#E5463C,#A3241D);color:#fff;box-shadow:0 10px 24px -8px rgba(210,51,42,.7)}
.P-dot .P-ic{width:24px;height:24px}
.P-c h3{font-size:18px}.P-c p{font-size:14px;color:#A9A49A;margin-top:6px}
@media (max-width:980px){
.P{padding:64px 16px!important}
.P-in{grid-template-columns:1fr!important;gap:28px}
.P-head{padding:0 4px}.P-head p{font-size:16px}.P-head .P-bar{margin-top:18px}
.P-g{grid-template-columns:1fr!important;gap:10px}
.P-c{flex-direction:row;align-items:center;gap:14px;padding:14px 16px;border-radius:16px}
.P-dot{flex:none;width:46px;height:46px}.P-dot .P-ic{width:21px;height:21px}
.P-c h3{font-size:16px}.P-c p{font-size:13px;margin-top:3px}
}
"""
t3 = ''.join(f'<li class="P-c" data-rv="{70*k}"><span class="P-dot">{ic(k)}</span><div><h3>{n}</h3><p>{d}</p></div></li>' for k, (n, d) in enumerate(SERV))
page('s3', 'Services 3: Split', S3_CSS, sec(f'<div class="P-in"><header class="P-head" data-rv="0">{H}<p>{SUB}</p><span class="P-bar"></span></header><ul class="P-g">{t3}</ul></div>', GRIDBG))

# ---------------------------------------------------------------- 4. Red field with ink cards
S4_CSS = """
.P{background:#C42C24}
.P::before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(800px 500px at 0% 0%,#E2483E,transparent 60%),radial-gradient(700px 500px at 100% 100%,#8E1F19,transparent 60%)}
.P::after{content:"";position:absolute;inset:0;z-index:-1;background-image:radial-gradient(rgba(255,255,255,.14) 1px,transparent 1.4px);background-size:22px 22px;mask-image:linear-gradient(180deg,#000,transparent 70%)}
.P-head{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;margin-bottom:clamp(28px,4vw,48px)}
.P-head h2{color:#fff}.P-head p{color:#FFE1DD;font-size:17px}
.P-g{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.P-c{position:relative;display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto auto;column-gap:16px;row-gap:4px;align-items:center;padding:26px;border-radius:18px;background:#0F1216;box-shadow:0 24px 40px -24px rgba(60,0,0,.7);transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.P-c:hover{transform:translateY(-5px)}
.P-c .P-ic{grid-row:span 2;width:54px;height:54px;padding:13px;border-radius:14px;background:#D2332A;color:#fff}
.P-c h3{font-size:18px;align-self:end}.P-c p{font-size:14px;color:#A9A49A;align-self:start}
@media (max-width:980px){
.P{padding:64px 16px!important}
.P-head{flex-direction:column;align-items:flex-start;gap:12px;padding:0 4px}.P-head p{font-size:16px}
.P-g{grid-template-columns:1fr 1fr!important;gap:10px}
.P-c{grid-template-columns:1fr;padding:18px 16px;row-gap:10px;align-items:start}
.P-c .P-ic{grid-row:auto;width:42px;height:42px;padding:10px;border-radius:12px}
.P-c h3{font-size:15.5px}.P-c p{display:none}
}
"""
t4 = ''.join(f'<li class="P-c" data-rv="{70*k}">{ic(k)}<h3>{n}</h3><p>{d}</p></li>' for k, (n, d) in enumerate(SERV))
page('s4', 'Services 4: Red field', S4_CSS, sec(f'<header class="P-head" data-rv="0">{H}<p>{SUB}</p></header><ul class="P-g">{t4}</ul>'))

# ---------------------------------------------------------------- 5. Glass on hero glow (graphite + blue/red/amber glows like the hero graph)
S5_CSS = """
.P{background:#0F1216}
.P::before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(420px 320px at 15% 70%,rgba(91,130,214,.35),transparent 70%),radial-gradient(480px 340px at 55% 30%,rgba(210,51,42,.32),transparent 70%),radial-gradient(400px 320px at 90% 75%,rgba(242,169,59,.22),transparent 70%)}
.P-head{text-align:center;margin:0 auto clamp(32px,4vw,52px)}
.P-head p{margin-top:12px;color:#A9A49A;font-size:17px}
.P-g{list-style:none;margin:0 auto;padding:0;max-width:1180px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.P-c{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding:32px 22px;border-radius:22px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.10);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);transition:background-color .3s,border-color .3s}
.P-c:hover{background:rgba(255,255,255,.09);border-color:rgba(255,255,255,.22)}
.P-hex{display:grid;place-items:center;width:64px;height:64px;margin-bottom:8px;color:#fff;clip-path:polygon(25% 4%,75% 4%,100% 50%,75% 96%,25% 96%,0 50%)}
.P-hex .P-ic{width:26px;height:26px}
.P-c:nth-child(3n+1) .P-hex{background:linear-gradient(140deg,#7FB2FF,#3F68C4)}
.P-c:nth-child(3n+2) .P-hex{background:linear-gradient(140deg,#FF5A4E,#B92A22)}
.P-c:nth-child(3n) .P-hex{background:linear-gradient(140deg,#F7C46A,#D48A1C)}
.P-c h3{font-size:18px}.P-c p{font-size:14px;color:#A9A49A}
@media (max-width:980px){
.P{padding:64px 16px!important}
.P-head p{font-size:16px}
.P-g{grid-template-columns:1fr 1fr!important;gap:10px}
.P-c{padding:20px 12px;border-radius:18px;gap:6px}
.P-hex{width:52px;height:52px;margin-bottom:6px}.P-hex .P-ic{width:22px;height:22px}
.P-c h3{font-size:14.5px}.P-c p{display:none}
}
"""
t5 = ''.join(f'<li class="P-c" data-rv="{70*k}"><span class="P-hex">{ic(k)}</span><h3>{n}</h3><p>{d}</p></li>' for k, (n, d) in enumerate(SERV))
page('s5', 'Services 5: Glass', S5_CSS, sec(f'<header class="P-head" data-rv="0">{H}<p>{SUB}</p></header><ul class="P-g">{t5}</ul>', GRIDBG))
print('ok')
