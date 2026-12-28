const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';
const A=fs.readFileSync(D+'paycryptify-about.txt','utf8');
const nav=['How it works','Live prices','Questions','About us'],legal=['Privacy policy','Loan terms'];
const lic=`Loans are provided by Paycryptify, licence <mark>add number</mark>.`;
const safe=`We never ask for your recovery phrase or private keys.`;
const logo=(c)=>`<span class="lg" style="color:${c}"><svg width="30" height="30" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#2F5BFF"/><path d="M11 23V9h6.2a4.6 4.6 0 010 9.2H11" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>Paycryptify</span>`;
const mini=`<div class="mi"><small>Your loan</small><b class="big">$20,000</b><div class="sl"><i></i></div><div class="two"><span class="on">1 year</span><span>2 years</span></div><div class="go">Continue</div></div>`;
const common=`
#s7{box-sizing:border-box;font-family:"DM Sans",system-ui,sans-serif;color:#141d3a;-webkit-font-smoothing:antialiased;background:radial-gradient(70% 90% at 50% 0%,#f7f8fd,#e9edf8 60%,#dfe5f4)}
#s7 *{box-sizing:border-box;margin:0;padding:0}
#s7 h2{font-size:clamp(36px,3.6vw,60px);line-height:1.05;letter-spacing:-.04em;font-weight:700}
#s7 .lead{font-size:clamp(17px,1.25vw,20px);line-height:1.55;margin-top:16px;max-width:30em}
#s7 mark{background:#ffe9a8;color:#4a3700;border-radius:5px;padding:1px 7px}
#s7 .lg{display:inline-flex;align-items:center;gap:10px;font-size:21px;font-weight:700;letter-spacing:-.02em}
#s7 .btn{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:0 30px;border-radius:10px;font-weight:600;font-size:17px}
#s7 .mi{background:#fff;border-radius:18px;padding:20px 22px;box-shadow:0 30px 60px -28px rgba(0,0,0,.5);font-size:14px;color:#16202e;width:300px}
#s7 .mi small{display:block;color:#525b78;font-size:13px;margin-bottom:6px}#s7 .mi .big{display:block;font-size:34px;letter-spacing:-.03em;color:#1a2b6d}
#s7 .sl{height:6px;border-radius:4px;background:#d6dae2;margin:14px 0;position:relative}#s7 .sl::before{content:"";position:absolute;left:0;top:0;bottom:0;width:28%;background:#2F5BFF;border-radius:4px}#s7 .sl i{position:absolute;left:28%;top:50%;width:20px;height:20px;margin:-10px;border-radius:50%;background:#fff;border:5px solid #2F5BFF}
#s7 .two{display:grid;grid-template-columns:1fr 1fr;gap:8px}#s7 .two span{border:1.5px solid #d6dae2;border-radius:8px;padding:9px;text-align:center;font-weight:600}#s7 .two .on{background:#2F5BFF;border-color:#2F5BFF;color:#fff}
#s7 .go{background:#2F5BFF;color:#fff;border-radius:10px;padding:12px;text-align:center;font-weight:700;margin-top:10px}
#s7 .ft{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:40px}
#s7 .ft h4{font-size:15px;font-weight:600;margin-bottom:14px}#s7 .ft ul{list-style:none}#s7 .ft li{font-size:16px;margin:10px 0}
#s7 .ft .ab p{font-size:15.5px;line-height:1.6;margin-top:16px;max-width:26em}
#s7 .bt{display:flex;justify-content:space-between;gap:12px 24px;flex-wrap:wrap;font-size:14.5px;padding-top:26px;margin-top:44px}`;
const footer=(dark)=>`<div class="ft"><div class="ab">${logo(dark?'#fff':'#1a2b6d')}<p>Loans in US dollars for people who hold crypto. You keep your bitcoin.</p></div>
<div><h4>On this page</h4><ul>${nav.map(n=>`<li>${n}</li>`).join('')}</ul></div><div><h4>Legal</h4><ul>${legal.map(n=>`<li>${n}</li>`).join('')}</ul></div></div>
<div class="bt"><span>${lic}</span><span>&copy; 2026 Paycryptify. ${safe}</span></div>`;
const O={
/* 1: blue CTA card, then navy footer */
k1:{css:`#s7{padding:44px 44px 0}
#s7 .cta{border-radius:28px;background:linear-gradient(155deg,#3d66ff,#2F5BFF 40%,#1a2b6d);color:#fff;padding:72px 5vw;display:grid;grid-template-columns:1.3fr 1fr;align-items:center;gap:40px;position:relative;overflow:hidden}
#s7 .cta::after{content:"";position:absolute;inset:0;background:radial-gradient(55% 60% at 15% 10%,rgba(255,255,255,.22),transparent 70%)}#s7 .cta>*{position:relative}
#s7 .cta .lead{color:#dbe2ff}#s7 .cta .btn{background:#fff;color:#1a2b6d;margin-top:32px}
#s7 .cta .mi{justify-self:center;transform:rotate(4deg)}
#s7 .fw{margin:44px -44px 0;background:#121f52;color:#c3cae6;padding:72px calc(44px + 5vw) 36px}
#s7 .fw h4{color:#fff}#s7 .fw .bt{border-top:1px solid rgba(255,255,255,.14)}
@media(max-width:1020px){#s7{padding:0 16px}#s7 .cta{grid-template-columns:1fr;padding:48px 22px;border-radius:24px}#s7 .cta .btn{width:100%}#s7 .cta .mi{width:100%;max-width:300px}
#s7 .fw{margin:28px -16px 0;padding:52px 24px 30px}#s7 .ft{grid-template-columns:1fr 1fr;gap:28px}#s7 .ft .ab{grid-column:1/-1}#s7 .bt{flex-direction:column}}`,
html:()=>`<div class="cta"><div><h2>Ready to get your loan offer?</h2><p class="lead">It takes five short steps. Applying is free, and you see the full cost before you sign.</p><span class="btn">Apply now</span></div>${mini}</div>
<div class="fw">${footer(true)}</div>`},
/* 2: one navy panel: big CTA on top, footer links below */
k2:{css:`#s7{padding:44px}
#s7 .pn{border-radius:28px;background:linear-gradient(160deg,#22378a,#1a2b6d 55%,#121f52);color:#c3cae6;padding:84px 5vw 36px;position:relative;overflow:hidden}
#s7 .pn::after{content:"";position:absolute;inset:0;background:radial-gradient(45% 50% at 85% 0%,rgba(47,91,255,.5),transparent 70%);pointer-events:none}#s7 .pn>*{position:relative}
#s7 .top{display:flex;justify-content:space-between;align-items:flex-end;gap:32px;flex-wrap:wrap;padding-bottom:64px;margin-bottom:56px;border-bottom:1px solid rgba(255,255,255,.14)}
#s7 .top h2{color:#fff;max-width:12em}#s7 .top .lead{color:#c3cae6}
#s7 .top .bs{display:flex;gap:14px;flex-wrap:wrap}#s7 .top .btn.p{background:#2F5BFF;color:#fff}#s7 .top .btn.s{border:1.5px solid rgba(255,255,255,.4);color:#fff}
#s7 .pn h4{color:#fff}#s7 .bt{border-top:1px solid rgba(255,255,255,.14)}
@media(max-width:1020px){#s7{padding:0 16px 16px}#s7 .pn{padding:52px 22px 28px;border-radius:24px}#s7 .top{padding-bottom:44px;margin-bottom:40px}#s7 .top .bs{width:100%}#s7 .top .btn{flex:1}
#s7 .ft{grid-template-columns:1fr 1fr;gap:28px}#s7 .ft .ab{grid-column:1/-1}#s7 .bt{flex-direction:column}}`,
html:()=>`<div class="pn"><div class="top"><div><h2>Get cash without selling your bitcoin</h2><p class="lead">Five short steps. Applying is free.</p></div><div class="bs"><span class="btn p">Apply now</span><span class="btn s">See how it works</span></div></div>${footer(true)}</div>`},
/* 3: light: 50/50 CTA with blue card on the right, light footer */
k3:{css:`#s7 .g{display:grid;grid-template-columns:50% 50%;min-height:560px}
#s7 .tx{padding:72px 5.2vw;display:flex;flex-direction:column;justify-content:center}#s7 .tx h2{color:#1a2b6d}#s7 .tx .lead{color:#525b78}
#s7 .tx .row{display:flex;gap:24px;align-items:center;margin-top:32px;flex-wrap:wrap}#s7 .tx .btn{background:#2F5BFF;color:#fff}#s7 .tx .row span.n{font-size:15px;color:#525b78}
#s7 .art{margin:44px 44px 44px 0;border-radius:28px;background:linear-gradient(155deg,#3d66ff,#2F5BFF 40%,#1a2b6d);display:grid;place-items:center;position:relative;overflow:hidden}
#s7 .art::after{content:"";position:absolute;inset:0;background:radial-gradient(55% 45% at 72% 18%,rgba(255,255,255,.22),transparent 70%)}#s7 .art .mi{position:relative;z-index:1;transform:rotate(-4deg)}
#s7 .fw{background:#fff;color:#525b78;padding:64px calc(44px + 5vw) 32px;border-radius:28px 28px 0 0}#s7 .fw h4{color:#1a2b6d}#s7 .fw li{color:#1a2b6d}#s7 .bt{border-top:1px solid #e6e9f2}
@media(max-width:1020px){#s7 .g{grid-template-columns:1fr;min-height:0}#s7 .tx{padding:56px 24px 32px}#s7 .tx .btn{width:100%}#s7 .art{margin:0 16px 28px;border-radius:24px;padding:48px 20px}#s7 .art .mi{width:100%;max-width:300px}
#s7 .fw{padding:48px 24px 28px;border-radius:24px 24px 0 0}#s7 .ft{grid-template-columns:1fr 1fr;gap:28px}#s7 .ft .ab{grid-column:1/-1}#s7 .bt{flex-direction:column}}`,
html:()=>`<div class="g"><div class="tx"><h2>Ready to get your loan offer?</h2><p class="lead">It takes five short steps. Applying is free, and you see the full cost before you sign.</p><div class="row"><span class="btn">Apply now</span><span class="n">${safe}</span></div></div><div class="art">${mini}</div></div>
<div class="fw">${footer(false)}</div>`}};
const page=o=>`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><body style="margin:0">${A}<style>${common}${o.css}</style><section id="s7">${o.html()}</section>`;
(async()=>{const b=await chromium.launch();
for(const [k,o] of Object.entries(O)) for(const [w,h,d] of [[1440,900,'desktop'],[390,844,'mobile']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:page(o)}));await p.goto('http://localhost/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 const y=await p.evaluate(()=>{const r=document.querySelector('#pz-about .ab-two').getBoundingClientRect();return r.top+scrollY+r.height*0.6});
 const H=await p.evaluate(()=>document.documentElement.scrollHeight),sw=await p.evaluate(()=>document.documentElement.scrollWidth);
 await p.screenshot({fullPage:true,clip:{x:0,y,width:w,height:H-y},path:`${D}hero-options/section7-${k}-${d}.png`});console.log(k,d,sw,errs);await p.close()}
await b.close()})();
