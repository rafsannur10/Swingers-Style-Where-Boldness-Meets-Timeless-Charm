# Section 2, round 2: three variants of design B (light evidence).
import build as B
LOGOS = ['lpr', 'ellipal', 'primerio', 'semto', 'nordic']
URL = 'https://pcrmg.llc/wp-content/uploads/2026/12/{}-logo.svg'
FORM = B.FORM.replace('<div class="P-formhead"><h3>Submit a case</h3><span class="P-free">Free review</span></div>\n', '')

COMMON = """
.P{--bg:#EDF0F4;--ink:#0E1B2C;--mute:#55627A;--line:#CDD5E0;--r:#D2332A;--r2:#B92A22;--card:#fff;
  background:var(--bg);color:var(--ink);font-family:"Manrope",system-ui,sans-serif;padding-left:max(20px,10%);padding-right:max(20px,10%)}
.P-in{max-width:none}
.P-grid{grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:clamp(24px,3vw,48px);align-items:stretch}
.P-side{display:flex;flex-direction:column;justify-content:center}
.P-side h3{margin:0;font-weight:800;font-size:clamp(30px,2.9vw,46px);line-height:1;letter-spacing:-.04em}
.P-side h3+p{margin:10px 0 18px;font-size:15px;line-height:1.5;color:var(--mute)}
.P-side h3+p a{color:var(--ink);font-weight:700;text-underline-offset:3px}
/* compact form */
.P-form{background:var(--card);border-radius:16px;padding:20px 20px 18px;box-shadow:0 24px 50px -28px rgba(14,27,44,.35)}
.P-row{gap:10px}.P-f{gap:5px;margin-bottom:10px}
.P-f label{font-size:12.5px;font-weight:600;color:var(--ink)}
.P-f input,.P-f textarea{min-height:42px;padding:8px 12px;font-size:14.5px;color:var(--ink);background:#F5F7FA;border:1.5px solid #C3CCD8}
.P-f textarea{min-height:72px;height:72px}
.P-f input::placeholder,.P-f textarea::placeholder{color:#8794A8}
.P-f input:hover,.P-f textarea:hover{border-color:#8E9BB0}
.P-f input:focus-visible,.P-f textarea:focus-visible{outline:none;border-color:var(--ink);box-shadow:0 0 0 3px rgba(14,27,44,.14);background:#fff}
.P-f [aria-invalid="true"]{border-color:var(--r)}.P-err{color:var(--r2)}
.P-money input{padding-left:28px!important}
.P-send{min-height:46px;font-size:15px;color:#fff;background:var(--r)}.P-send:hover{background:var(--r2)}
.P-send::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.35) 50%,transparent 70%);transform:translateX(-100%);animation:P-shine 4s ease-in-out infinite 1.5s}
@keyframes P-shine{35%,100%{transform:translateX(100%)}}
.P-status.ok{color:#1D7A44}
.P-safe{margin-top:12px;font-size:12.5px;color:var(--mute)}.P-safe svg{color:var(--r)}
/* video */
.P-vid{align-self:center;background:#000}
.P-cap{position:absolute;left:24px;bottom:20px;color:#fff;font-size:14px;font-weight:500}
.P-cap b{display:block;font-size:clamp(18px,1.6vw,24px);font-weight:700;letter-spacing:-.01em}
.P-chip{position:absolute;right:20px;top:18px;padding:7px 12px;border-radius:999px;background:#fff;color:var(--ink);font:600 13px "Roboto Mono",monospace}
.P-over{position:absolute;inset:0;z-index:2;overflow:hidden;pointer-events:none;transition:opacity .3s;background:linear-gradient(0deg,rgba(14,27,44,.72),rgba(14,27,44,0) 50%)}
.P-play span{position:relative;width:100px;height:100px;border-radius:50%;display:grid;place-items:center;background:var(--r);color:#fff;transition:transform .25s cubic-bezier(.3,.7,.2,1.4)}
.P-play span::before,.P-play span::after{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid #fff;animation:P-wave 2.4s ease-out infinite}
.P-play span::after{animation-delay:1.2s}
@keyframes P-wave{from{transform:scale(1);opacity:.8}to{transform:scale(1.8);opacity:0}}
.P-play svg{width:36px;height:36px;margin-left:6px;fill:currentColor}
.P-play:hover span{transform:scale(1.07)}
/* partners */
.P-partners{margin:clamp(56px,6vw,88px) 0 0}
.P-partners h4{margin:0 0 22px;font-size:15px;font-weight:600;color:var(--mute)}
.P-logos{list-style:none;margin:0;padding:0}
.P-logos img{display:block;height:34px;width:auto;max-width:150px;object-fit:contain}
@media (max-width:980px){.P{padding-left:20px;padding-right:20px}}
"""
VID = '<div class="P-vid" data-rv="200">' + B.VIDEO_HTML + '<div class="P-over" aria-hidden="true"><span class="P-chip">3:15</span><div class="P-cap"><b>How we trace stolen crypto</b>Frank Henry, principal investigator</div></div></div>'
SIDE = lambda sub: f'<div class="P-side" data-rv="350"><h3>Submit a case</h3><p>{sub}</p>{FORM}{B.SAFE}</div>'
LOGO_LIS = lambda: ''.join(f'<li><img src="{URL.format(n)}" alt="{n.capitalize()}" loading="lazy" decoding="async"></li>' for n in LOGOS)
FONTS = 'family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500;600'
SUB = 'Free and confidential. Prefer to talk? Call <a href="tel:+13235285393">(323) 528-5393</a>.'

# ---------- B1: centered headline + outline coin marquee, white-framed video, logo row
B1_CSS = COMMON + """
.P-marq{position:absolute;left:0;right:0;top:clamp(30px,4vw,60px);z-index:-1;overflow:hidden;white-space:nowrap;pointer-events:none}
.P-marq div{display:inline-block;font:800 clamp(90px,13vw,200px)/1 "Manrope",sans-serif;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:1.5px #D5DCE6;animation:P-mq 70s linear infinite}
.P-marq span{margin-right:.35em}.P-marq span.on{-webkit-text-stroke:1.5px rgba(210,51,42,.22)}
@keyframes P-mq{to{transform:translateX(-50%)}}
.P-head{text-align:center;max-width:900px;margin:0 auto clamp(40px,4.5vw,64px)}
.P h2{margin:0;font-weight:800;font-size:clamp(40px,5vw,78px);line-height:.98;letter-spacing:-.045em;text-wrap:balance}
.P h2 em{font-style:normal;color:var(--r);position:relative;white-space:nowrap}
.P h2 em::after{content:"";position:absolute;left:0;right:0;bottom:.02em;height:.09em;background:var(--r);transform:scaleX(0);transform-origin:left;transition:transform 1s cubic-bezier(.2,.7,.2,1) .7s}
.P.in-view h2 em::after{transform:scaleX(1)}
.P-head p{margin:18px auto 0;max-width:34em;font-size:18px;line-height:1.6;color:var(--mute)}
.P-vid{border-radius:18px;box-shadow:0 30px 60px -24px rgba(14,27,44,.45),0 0 0 8px #fff}.P-vid video,.P-over{border-radius:18px}
.P-partners{text-align:center;padding-top:clamp(36px,4vw,52px);border-top:1px solid var(--line)}
.P-logos{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:clamp(28px,5vw,80px)}
.P-logos img{filter:grayscale(1);opacity:.6;transition:filter .3s,opacity .3s}
.P-logos li:hover img{filter:none;opacity:1}
"""
B1 = f"""
<section class="P" id="contact" aria-labelledby="P-title">
 <div class="P-marq" aria-hidden="true"><div><span>BITCOIN</span><span class="on">ETHEREUM</span><span>USDT</span><span>TRON</span><span class="on">SOLANA</span><span>BNB</span><span>BITCOIN</span><span class="on">ETHEREUM</span><span>USDT</span><span>TRON</span><span class="on">SOLANA</span><span>BNB</span></div></div>
 <div class="P-in">
  <header class="P-head"><h2 id="P-title" data-rv="0">Every transfer leaves a trail. <em>Show us yours.</em></h2>
   <p data-rv="150">Watch the briefing, then send your case. We reply with a clear next step, not a sales pitch.</p></header>
  <div class="P-grid">{VID}{SIDE(SUB)}</div>
  <div class="P-partners" data-rv="400"><h4>Our partners</h4><ul class="P-logos">{LOGO_LIS()}</ul></div>
 </div>
</section>"""
B.page('sb1', 'Section 2 B1', FONTS, B1_CSS, B1)

# ---------- B2: left headline, red offset block behind video, scrolling logo band
B2_CSS = COMMON + """
.P-head{display:grid;grid-template-columns:1.7fr 1fr;gap:clamp(24px,3vw,48px);align-items:end;margin-bottom:clamp(36px,4vw,56px)}
.P h2{margin:0;font-weight:800;font-size:clamp(40px,4.8vw,76px);line-height:.96;letter-spacing:-.045em}
.P h2 .ln{display:block;overflow:hidden}.P h2 .ln>span{display:block;transform:translateY(105%);transition:transform .9s cubic-bezier(.2,.75,.15,1)}
.P h2 .ln:nth-child(2)>span{transition-delay:.1s;color:var(--r)}.P.in-view h2 .ln>span{transform:none}
.P-head p{margin:0;font-size:17px;line-height:1.6;color:var(--mute)}
.P-vid{border-radius:4px}.P-vid video,.P-over{border-radius:4px}
.P-vid::before{content:"";position:absolute;z-index:-1;inset:0;border-radius:4px;background:var(--r);transform:translate(0,0);transition:transform 1s cubic-bezier(.2,.7,.2,1) .5s}
.P.in-view .P-vid::before{transform:translate(18px,18px)}
.P-vid::after{content:"";position:absolute;z-index:-2;left:-28px;top:-28px;width:42%;height:60%;background-image:radial-gradient(#B8C3D2 1.4px,transparent 1.6px);background-size:14px 14px}
.P-partners{margin-left:calc(-1 * 12.5%);margin-right:calc(-1 * 12.5%);padding:30px 0;background:var(--ink);display:flex;align-items:center;gap:40px}
.P-partners h4{flex:none;margin:0;padding-left:max(20px,10%);color:#fff;font-size:16px}
.P-track{flex:1;overflow:hidden;mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.P-logos{display:flex;width:max-content;gap:72px;animation:P-mq 30s linear infinite}
.P-logos img{filter:brightness(0) invert(1);opacity:.75}
.P-partners:hover .P-logos{animation-play-state:paused}
@keyframes P-mq{to{transform:translateX(-50%)}}
@media (max-width:980px){.P-head{grid-template-columns:1fr}}
"""
B2 = f"""
<section class="P" id="contact" aria-labelledby="P-title">
 <div class="P-in">
  <header class="P-head"><h2 id="P-title" data-rv="0"><span class="ln"><span>Every transfer</span></span><span class="ln"><span>leaves a trail.</span></span></h2>
   <p data-rv="200">Watch how Frank Henry's team follows stolen crypto, then tell us what happened. A licensed investigator reads every case.</p></header>
  <div class="P-grid">{VID}{SIDE(SUB)}</div>
 </div>
 <div class="P-partners" data-rv="400"><h4>Our partners</h4><div class="P-track"><ul class="P-logos">{LOGO_LIS()}{LOGO_LIS().replace('alt="', 'aria-hidden="true" alt="')}</ul></div></div>
</section>"""
B2 = B2.replace('<div class="P-partners"', '</div><div class="P-partners"', 0)
B.page('sb2', 'Section 2 B2', FONTS, B2_CSS + ".P{padding-bottom:0}.P-partners{margin-top:clamp(64px,7vw,100px)}", B2)

# ---------- B3: ink band behind video, form card overlapping, logo cards
B3_CSS = COMMON + """
.P-band{position:absolute;left:0;right:0;top:0;height:min(64%,640px);z-index:-1;background:var(--ink);overflow:hidden}
.P-band::before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:48px 48px}
.P-band::after{content:"";position:absolute;width:520px;height:520px;right:-120px;top:-200px;border-radius:50%;background:radial-gradient(closest-side,rgba(210,51,42,.4),transparent);animation:P-float 9s ease-in-out infinite alternate}
@keyframes P-float{to{transform:translate(-140px,80px)}}
.P-head{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;margin-bottom:clamp(36px,4vw,56px);color:#fff}
.P h2{margin:0;font-weight:800;font-size:clamp(40px,4.8vw,74px);line-height:.97;letter-spacing:-.045em;max-width:12ch}
.P h2 em{font-style:normal;background:linear-gradient(90deg,#FF7A6E,var(--r),#FF7A6E);background-size:200% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:P-grad 4s linear infinite}
@keyframes P-grad{to{background-position:-200% 0}}
.P-head p{margin:0;max-width:24em;font-size:17px;line-height:1.6;color:#AFBBCC}
.P-vid{border-radius:14px;box-shadow:0 40px 80px -30px rgba(0,0,0,.6)}.P-vid video,.P-over{border-radius:14px}
.P-side h3{color:#fff}.P-side h3+p{color:#AFBBCC}.P-side h3+p a{color:#fff}
.P-side{justify-content:flex-start}
.P-partners h4{text-align:left}
.P-logos{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.P-logos li{display:grid;place-items:center;height:96px;border-radius:12px;background:#fff;border:1px solid var(--line);transition:transform .25s ease-out,box-shadow .25s ease-out}
.P-logos li:hover{transform:translateY(-4px);box-shadow:0 18px 30px -18px rgba(14,27,44,.35)}
@media (max-width:980px){.P-head{flex-direction:column;align-items:flex-start}.P-logos{grid-template-columns:repeat(2,1fr)}.P-band{height:44%}.P-side h3{color:var(--ink)}}
"""
B3 = f"""
<section class="P" id="contact" aria-labelledby="P-title">
 <div class="P-band" aria-hidden="true"></div>
 <div class="P-in">
  <header class="P-head"><h2 id="P-title" data-rv="0">Every transfer leaves a <em>trail.</em></h2>
   <p data-rv="200">Watch the briefing, then send your case. We reply with a clear next step, not a sales pitch.</p></header>
  <div class="P-grid">{VID}{SIDE(SUB)}</div>
  <div class="P-partners" data-rv="400"><h4>Our partners</h4><ul class="P-logos">{LOGO_LIS()}</ul></div>
 </div>
</section>"""
B.page('sb3', 'Section 2 B3', FONTS, B3_CSS, B3)
print('ok')
