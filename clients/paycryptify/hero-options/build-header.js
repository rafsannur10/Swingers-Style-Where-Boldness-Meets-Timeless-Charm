const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';
const H=fs.readFileSync(D+'paycryptify-hero-B.txt','utf8');const logo=fs.readFileSync(__dirname+'/logo.png');
const L='https://loan.paycryptify.com/wp-content/uploads/2026/12/Glossy-Neon-Paycryptify-App-Icon.png';
const nav=['How it works','Live prices','Questions','About us'];
const burger=`<span class="bg" aria-hidden="true"><i></i><i></i><i></i></span>`;
const brand=c=>`<span class="br" style="color:${c}"><img src="${L}" alt="">Paycryptify</span>`;
const common=`
#hd{box-sizing:border-box;font-family:"DM Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased;position:relative;z-index:5}
#hd *{box-sizing:border-box;margin:0;padding:0}
#hd .in{max-width:1352px;margin:0 auto;display:flex;align-items:center;gap:36px;height:84px;padding:0 24px}
#hd .br{display:inline-flex;align-items:center;gap:10px;font-size:21px;font-weight:700;letter-spacing:-.02em;flex:none}#hd .br img{width:40px;height:40px;border-radius:10px}
#hd nav{display:flex;gap:30px;font-size:16px;font-weight:500}
#hd .cta{display:flex;gap:12px;margin-left:auto;align-items:center}
#hd .b{display:inline-flex;align-items:center;justify-content:center;height:46px;padding:0 20px;border-radius:10px;font-size:15.5px;font-weight:600;white-space:nowrap}
#hd .p{background:#2F5BFF;color:#fff}#hd .s{border:1.5px solid #c9d1e6;color:#1a2b6d;background:#fff}
#hd .bg{display:none;width:46px;height:46px;border-radius:10px;border:1.5px solid #c9d1e6;flex-direction:column;justify-content:center;align-items:center;gap:5px}#hd .bg i{width:20px;height:2px;border-radius:2px;background:#1a2b6d}
@media(max-width:1020px){#hd .in{height:68px;gap:12px;padding:0 16px}#hd nav,#hd .cta .s{display:none}#hd .bg{display:flex}#hd .b{height:42px;padding:0 13px;font-size:14.5px}#hd .br{font-size:18px;gap:8px}#hd .br img{width:32px;height:32px}#hd .cta{gap:8px}#hd .bg{width:42px;height:42px}}`;
const O={
/* 1: clean white bar, links centred */
h1:{css:`#hd{background:#fff;border-bottom:1px solid #e6e9f2}#hd nav{margin:0 auto;color:#3b4566}#hd .cta{margin-left:0}#hd nav span:first-child{color:#2F5BFF}`,
html:()=>`<div class="in">${brand('#1a2b6d')}<nav>${nav.map(n=>`<span>${n}</span>`).join('')}</nav><div class="cta"><span class="b s">Open account</span><span class="b p">Apply for a loan</span>${burger}</div></div>`},
/* 2: floating white pill over the hero tint */
h2:{css:`#hd{position:absolute;left:0;right:0;top:20px;padding:0 44px}#hd .in{background:rgba(255,255,255,.82);backdrop-filter:blur(14px);border:1px solid #fff;border-radius:999px;height:72px;padding:0 12px 0 16px;box-shadow:0 20px 40px -26px rgba(26,43,109,.4)}
#hd nav{color:#3b4566}#hd .b{border-radius:999px}#hd .s{border-color:transparent;background:#eef1f9}
#pz-hero{padding-top:96px!important}
@media(max-width:1020px){#pz-hero{padding-top:84px!important}#hd{top:12px;padding:0 12px}#hd .in{height:62px;padding:0 8px 0 12px}#hd .bg{border-radius:999px;border-color:transparent;background:#eef1f9}}`,
html:()=>`<div class="in">${brand('#1a2b6d')}<nav>${nav.map(n=>`<span>${n}</span>`).join('')}</nav><div class="cta"><span class="b s">Open account</span><span class="b p">Apply for a loan</span>${burger}</div></div>`},
/* 3: navy bar */
h3:{css:`#hd{background:#121f52}#hd nav{color:#c3cae6}#hd nav span:first-child{color:#fff}#hd .s{background:transparent;border-color:rgba(255,255,255,.35);color:#fff}#hd .p{background:#fff;color:#1a2b6d}#hd .bg{border-color:rgba(255,255,255,.35)}#hd .bg i{background:#fff}`,
html:()=>`<div class="in">${brand('#fff')}<nav>${nav.map(n=>`<span>${n}</span>`).join('')}</nav><div class="cta"><span class="b s">Open account</span><span class="b p">Apply for a loan</span>${burger}</div></div>`},
/* 4: two rows: info strip + white bar */
h4:{css:`#hd .top{background:#1a2b6d;color:#c3cae6;font-size:14px}#hd .top .w{max-width:1352px;margin:0 auto;display:flex;gap:28px;align-items:center;height:40px;padding:0 24px}#hd .top b{color:#fff;font-weight:600}#hd .top .r{margin-left:auto}
#hd .main{background:#fff;border-bottom:1px solid #e6e9f2}#hd nav{color:#3b4566;margin-left:12px}
@media(max-width:1020px){#hd .top .w{height:34px;font-size:12.5px;padding:0 16px;gap:14px}#hd .top .hide{display:none}#hd .top .r{margin-left:0}}`,
html:()=>`<div class="top"><div class="w"><span class="hide">Admin@paycryptify.com</span><span class="hide">New York, USA</span><span class="r"><b>Applying is free.</b> We never ask for your recovery phrase.</span></div></div>
<div class="main"><div class="in">${brand('#1a2b6d')}<nav>${nav.map(n=>`<span>${n}</span>`).join('')}</nav><div class="cta"><span class="b s">Open account</span><span class="b p">Apply for a loan</span>${burger}</div></div></div>`},
/* 5: blue bar inset as a rounded card, matching the section cards */
h5:{css:`#hd{padding:16px 44px 0;background:radial-gradient(70% 90% at 80% 30%,#f7f8fd,#e9edf8 60%,#dfe5f4)}#hd .in{border-radius:20px;background:linear-gradient(155deg,#3d66ff,#2F5BFF 45%,#1f45d6);padding:0 14px 0 20px;height:76px;box-shadow:0 20px 40px -24px rgba(26,43,109,.55)}
#hd nav{color:#dbe2ff;margin-left:8px}#hd nav span:first-child{color:#fff}#hd .s{background:rgba(255,255,255,.14);border-color:rgba(255,255,255,.35);color:#fff}#hd .p{background:#fff;color:#1a2b6d}#hd .bg{border-color:rgba(255,255,255,.35)}#hd .bg i{background:#fff}
@media(max-width:1020px){#hd{padding:12px 12px 0}#hd .in{height:64px;border-radius:16px;padding:0 10px 0 14px}}`,
html:()=>`<div class="in">${brand('#fff')}<nav>${nav.map(n=>`<span>${n}</span>`).join('')}</nav><div class="cta"><span class="b s">Open account</span><span class="b p">Apply for a loan</span>${burger}</div></div>`}};
const page=o=>`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap" rel="stylesheet"><body style="margin:0"><div style="position:relative"><style>${common}${o.css}</style><header id="hd">${o.html()}</header>${H}</div>`;
(async()=>{const b=await chromium.launch();
for(const [k,o] of Object.entries(O)) for(const [w,h,d] of [[1440,900,'desktop'],[390,844,'mobile']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://loan.paycryptify.com/**',r=>r.fulfill({contentType:'image/png',body:logo}));
 await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:page(o)}));await p.goto('http://localhost/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1200);
 const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
 await p.screenshot({path:`${D}hero-options/header-${k}-${d}.png`,clip:{x:0,y:0,width:w,height:d=='desktop'?760:844}});console.log(k,d,sw,errs);await p.close()}
await b.close()})();
