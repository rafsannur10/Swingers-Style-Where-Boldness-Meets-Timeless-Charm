import build as B, build2 as C
TOP_CSS = """
.P-head{display:grid;grid-template-columns:1.7fr 1fr;gap:clamp(24px,3vw,48px);align-items:end;margin-bottom:clamp(36px,4vw,56px)}
.P h2{margin:0;font-weight:800;font-size:clamp(40px,4.8vw,76px);line-height:.96;letter-spacing:-.045em}
.P h2 .ln{display:block;overflow:hidden}.P h2 .ln>span{display:block;transform:translateY(105%);transition:transform .9s cubic-bezier(.2,.75,.15,1)}
.P h2 .ln:nth-child(2)>span{transition-delay:.1s;color:var(--r)}.P.in-view h2 .ln>span{transform:none}
.P-head p{margin:0;font-size:17px;line-height:1.6;color:var(--mute)}
.P-vid{border-radius:4px}.P-vid video,.P-over{border-radius:4px}
.P-vid::before{content:"";position:absolute;z-index:-1;inset:0;border-radius:4px;background:var(--r);transition:transform 1s cubic-bezier(.2,.7,.2,1) .5s}
.P.in-view .P-vid::before{transform:translate(18px,18px)}
.P-vid::after{content:"";position:absolute;z-index:-2;left:-28px;top:-28px;width:42%;height:60%;background-image:radial-gradient(var(--dot,#B8C3D2) 1.4px,transparent 1.6px);background-size:14px 14px}
.P-partners{margin-top:clamp(64px,7vw,104px)}
.P-partners h4{margin:0 0 18px;font-size:15px;font-weight:600;color:var(--mute)}
.P-logos{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.P-logos li{position:relative;display:grid;place-items:center;height:100px;border-radius:12px;overflow:hidden;transition:transform .25s ease-out,box-shadow .25s ease-out,border-color .25s}
.P-logos li:hover{transform:translateY(-4px)}
.P.in-view .P-logos li{animation:P-pop .7s cubic-bezier(.2,.7,.2,1.2) both}
.P.in-view .P-logos li:nth-child(2){animation-delay:.08s}.P.in-view .P-logos li:nth-child(3){animation-delay:.16s}.P.in-view .P-logos li:nth-child(4){animation-delay:.24s}.P.in-view .P-logos li:nth-child(5){animation-delay:.32s}
@keyframes P-pop{from{opacity:0;transform:translateY(16px) scale(.96)}to{opacity:1;transform:none}}
@media (max-width:980px){.P-head{grid-template-columns:1fr}.P-logos{grid-template-columns:repeat(2,1fr)}}
"""
HEAD = """<header class="P-head"><h2 id="P-title" data-rv="0"><span class="ln"><span>Every transfer</span></span><span class="ln"><span>leaves a trail.</span></span></h2>
   <p data-rv="200">Watch how Frank Henry's team follows stolen crypto, then tell us what happened. A licensed investigator reads every case.</p></header>"""
def sec(extra_top='', cls=''):
    return f"""
<section class="P{cls}" id="contact" aria-labelledby="P-title">{extra_top}
 <div class="P-in">
  {HEAD}
  <div class="P-grid">{C.VID}{C.SIDE(C.SUB)}</div>
  <div class="P-partners" data-rv="400"><h4>Our partners</h4><ul class="P-logos">{C.LOGO_LIS()}</ul></div>
 </div>
</section>"""
FIX = ".P-money input{padding-left:28px!important}"

# 1: light, clean cards with red sweep underline on hover
D1 = C.COMMON + TOP_CSS + FIX + """
.P-logos li{background:#fff;border:1px solid var(--line)}
.P-logos li::after{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;background:var(--r);transform:scaleX(0);transform-origin:left;transition:transform .35s ease-out}
.P-logos li:hover{box-shadow:0 18px 30px -18px rgba(14,27,44,.35)}.P-logos li:hover::after{transform:scaleX(1)}
.P-logos img{filter:grayscale(1);opacity:.75;transition:filter .3s,opacity .3s}.P-logos li:hover img{filter:none;opacity:1}
"""
B.page('sd1', 'Section 2 D1', C.FONTS, D1, sec())

# 2: dark ink version
D2 = C.COMMON + TOP_CSS + FIX + """
.P{--bg:#0E1B2C;--mute:#9DAAC0;--line:#24354E;--dot:#2E4566;color:#fff;background:radial-gradient(900px 500px at 90% 0%,rgba(210,51,42,.18),transparent 60%),var(--bg)}
.P h2{color:#fff}.P-side h3{color:#fff}.P-side h3+p{color:var(--mute)}.P-side h3+p a{color:#fff}
.P-form{box-shadow:0 30px 60px -30px rgba(0,0,0,.7)}
.P-logos li{background:#132339;border:1px solid var(--line)}
.P-logos li:hover{border-color:var(--r);box-shadow:0 0 0 1px var(--r),0 20px 40px -20px rgba(210,51,42,.5)}
.P-logos img{filter:brightness(0) invert(1);opacity:.7;transition:opacity .3s}.P-logos li:hover img{opacity:1}
.P-band{position:absolute;inset:0;z-index:-1;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:56px 56px;mask-image:linear-gradient(180deg,#000,transparent 70%)}
"""
B.page('sd2', 'Section 2 D2', C.FONTS, D2, sec('<div class="P-band" aria-hidden="true"></div>'))

# 3: light with giant outline word + joined logo strip
D3 = C.COMMON + TOP_CSS + FIX + """
.P-word{position:absolute;right:-2%;top:clamp(20px,3vw,40px);z-index:-1;font:800 clamp(140px,20vw,320px)/1 "Manrope",sans-serif;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:1.5px #DCE2EA;opacity:.7;pointer-events:none;user-select:none}
.P-partners{display:grid;grid-template-columns:auto 1fr;align-items:stretch;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden}
.P-partners h4{margin:0;display:flex;align-items:center;padding:0 32px;color:#fff;background:var(--r);font-size:16px}
.P-logos{gap:0}
.P-logos li{border-radius:0;height:110px;background:#fff}
.P-logos li+li{border-left:1px solid var(--line)}
.P-logos li:hover{transform:none;background:#F6F8FB}
.P-logos img{transition:transform .3s ease-out}.P-logos li:hover img{transform:scale(1.08)}
@media (max-width:980px){.P-partners{grid-template-columns:1fr}.P-partners h4{padding:16px 20px}.P-logos li:nth-child(odd){border-left:0}.P-logos li:nth-child(n+3){border-top:1px solid var(--line)}}
"""
B.page('sd3', 'Section 2 D3', C.FONTS, D3, sec('<div class="P-word" aria-hidden="true">TRACE</div>'))
print('ok')
