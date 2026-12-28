const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';
const M=fs.readFileSync(D+'paycryptify-home-blue.txt','utf8');
const steps=[['Choose your loan','Pick an amount from $5,000 to $2 million and a length of 1 or 2 years.'],
['Fill in the application','Tell the lender about yourself, your address and your income.'],
['Read your offer','If you are approved, check the full terms and total cost before you sign anything.']];
const ill=[
`<div class="mi"><small>I want to borrow</small><b class="big">$20,000</b><div class="sl"><i></i></div><div class="two"><span class="on">1 year</span><span>2 years</span></div></div>`,
`<div class="mi"><small>About you</small><div class="f"><span>First name</span><span>Last name</span></div><div class="f1">Email</div><div class="f1 up">Upload your photo ID</div></div>`,
`<div class="mi"><small>Your offer</small><div class="nv"><span>Monthly payment</span><b>$1,754</b></div><div class="rw"><span>Total to repay</span><b>$21,048</b></div><div class="rw"><span>Fee to apply</span><b>$0</b></div></div>`];
const common=`
#s3{font-family:"DM Sans",system-ui,sans-serif;color:#141d3a;-webkit-font-smoothing:antialiased;background:radial-gradient(70% 90% at 50% 0%,#f7f8fd,#e9edf8 60%,#dfe5f4)}
#s3 *{box-sizing:border-box;margin:0;padding:0}
#s3 h2{font-size:clamp(36px,3.4vw,56px);line-height:1.06;letter-spacing:-.04em;font-weight:700;color:#1a2b6d}
#s3 .lead{font-size:clamp(17px,1.25vw,20px);color:#525b78;line-height:1.55;max-width:30em;margin-top:18px}
#s3 h3{font-size:22px;letter-spacing:-.02em;font-weight:700;color:#1a2b6d}
#s3 .st p{font-size:16.5px;line-height:1.55;color:#525b78;margin-top:8px;max-width:28em}
#s3 .n{width:40px;height:40px;border-radius:50%;display:grid;place-items:center;font-weight:700;font-size:16px;background:#2F5BFF;color:#fff;flex:none}
#s3 .btn{display:inline-flex;align-items:center;min-height:56px;padding:0 30px;border-radius:10px;background:#2F5BFF;color:#fff;font-weight:600;font-size:17px}
#s3 .mi{background:#fff;border-radius:16px;padding:18px 20px;box-shadow:0 24px 50px -28px rgba(26,43,109,.45);font-size:14px;color:#16202e}
#s3 .mi small{display:block;color:#525b78;font-size:13px;margin-bottom:8px}
#s3 .mi .big{font-size:32px;letter-spacing:-.03em;color:#1a2b6d}
#s3 .sl{height:6px;border-radius:4px;background:#d6dae2;margin:14px 0;position:relative}#s3 .sl::before{content:"";position:absolute;left:0;top:0;bottom:0;width:28%;background:#2F5BFF;border-radius:4px}#s3 .sl i{position:absolute;left:28%;top:50%;width:20px;height:20px;margin:-10px;border-radius:50%;background:#fff;border:5px solid #2F5BFF}
#s3 .two{display:grid;grid-template-columns:1fr 1fr;gap:8px}#s3 .two span{border:1.5px solid #d6dae2;border-radius:8px;padding:9px;text-align:center;font-weight:600}#s3 .two .on{background:#2F5BFF;border-color:#2F5BFF;color:#fff}
#s3 .f{display:grid;grid-template-columns:1fr 1fr;gap:8px}#s3 .f span,#s3 .f1{border:1.5px solid #d6dae2;border-radius:8px;padding:10px;color:#8a90a3}#s3 .f1{margin-top:8px}#s3 .f1.up{border:1.5px dashed #2F5BFF;color:#1a2b6d;font-weight:600}
#s3 .nv{background:#2F5BFF;color:#fff;border-radius:10px;padding:12px 14px;display:flex;justify-content:space-between;align-items:baseline}#s3 .nv b{font-size:22px}
#s3 .rw{display:flex;justify-content:space-between;padding:10px 2px;border-bottom:1px solid #eceef2}#s3 .rw:last-child{border:0}#s3 .rw span{color:#525b78}`;
const O={
/* 1: three cards, each with a small screen of that step */
c1:{css:`
#s3{padding:110px 5.2vw 120px}
#s3 .hd{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;margin-bottom:56px}
#s3 .cs{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
#s3 .cd{background:rgba(255,255,255,.65);border:1px solid #fff;border-radius:28px;padding:16px 16px 30px}
#s3 .art{background:linear-gradient(155deg,#3d66ff,#2F5BFF 45%,#1a2b6d);border-radius:20px;padding:34px 30px;height:270px;display:flex;align-items:center}
#s3 .art .mi{width:100%}
#s3 .st{padding:26px 14px 0}#s3 .st .row{display:flex;gap:14px;align-items:center}
@media(max-width:1020px){#s3{padding:64px 20px 72px}#s3 .hd{display:block;margin-bottom:32px}#s3 .hd .btn{margin-top:24px;width:100%;justify-content:center}#s3 .cs{grid-template-columns:1fr;gap:16px}#s3 .art{height:auto;padding:28px 22px}}`,
html:()=>`<div class="hd"><div><h2>How it works</h2><p class="lead">Three steps from choosing your loan to reading your offer. Applying is free.</p></div><span class="btn">Apply now</span></div>
<div class="cs">${steps.map((s,i)=>`<div class="cd"><div class="art">${ill[i]}</div><div class="st"><div class="row"><span class="n">${i+1}</span><h3>${s[0]}</h3></div><p>${s[1]}</p></div></div>`).join('')}</div>`},
/* 2: same 50/50 grid; steps left, blue card with the three screens stacked right */
c2:{css:`
#s3 .g{display:grid;grid-template-columns:50% 50%;min-height:820px}
#s3 .tx{padding:96px 5.2vw;display:flex;flex-direction:column;justify-content:center}
#s3 ol{list-style:none;margin-top:44px;position:relative}
#s3 ol::before{content:"";position:absolute;left:19px;top:20px;bottom:40px;width:2px;background:linear-gradient(#2F5BFF,#c3cad9)}
#s3 li{display:flex;gap:22px;padding-bottom:34px;position:relative}
#s3 .tx .btn{align-self:flex-start;margin-top:8px}
#s3 .art{margin:44px 44px 44px 0;border-radius:28px;background:linear-gradient(155deg,#3d66ff,#2F5BFF 40%,#1a2b6d);position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;padding:50px}
#s3 .art::after{content:"";position:absolute;inset:0;background:radial-gradient(55% 45% at 72% 18%,rgba(255,255,255,.22),transparent 70%)}
#s3 .stack{position:relative;z-index:1;width:min(420px,100%);display:grid;gap:18px}
#s3 .stack .mi:nth-child(1){transform:rotate(-3deg) translateX(-26px)}#s3 .stack .mi:nth-child(2){transform:translateX(26px)}#s3 .stack .mi:nth-child(3){transform:rotate(2.5deg) translateX(-10px)}
@media(max-width:1020px){#s3 .g{grid-template-columns:1fr;min-height:0}#s3 .tx{padding:64px 24px 36px}#s3 .tx .btn{width:100%;justify-content:center}#s3 .art{margin:0 16px 28px;border-radius:24px;padding:40px 30px}#s3 .stack .mi{transform:none!important}}`,
html:()=>`<div class="g"><div class="tx"><h2>How it works</h2><p class="lead">Three steps from choosing your loan to reading your offer. Applying is free.</p>
<ol>${steps.map((s,i)=>`<li class="st"><span class="n">${i+1}</span><div><h3>${s[0]}</h3><p>${s[1]}</p></div></li>`).join('')}</ol><span class="btn">Apply now</span></div>
<div class="art"><div class="stack">${ill.join('')}</div></div></div>`},
/* 3: deep navy inset band, steps joined by a line */
c3:{css:`
#s3{padding:44px}
#s3 .band{border-radius:28px;background:linear-gradient(160deg,#22378a,#1a2b6d 55%,#121f52);padding:96px 5vw 90px;position:relative;overflow:hidden;color:#fff}
#s3 .band::after{content:"";position:absolute;inset:0;background:radial-gradient(45% 60% at 85% 0%,rgba(47,91,255,.45),transparent 70%);pointer-events:none}
#s3 .band>*{position:relative;z-index:1}
#s3 .band h2{color:#fff;text-align:center}#s3 .band .lead{color:#c3cae6;text-align:center;margin:18px auto 0}
#s3 .row{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;margin-top:70px;position:relative}
#s3 .row::before{content:"";position:absolute;left:16.6%;right:16.6%;top:199px;height:2px;z-index:0;background:repeating-linear-gradient(90deg,#5a7cff 0 8px,transparent 8px 16px)}
#s3 .st{text-align:center}
#s3 .st .mi{width:100%;max-width:300px;margin:0 auto;height:200px;text-align:left;position:relative;z-index:1}
#s3 .st .n{margin:-20px auto 0;position:relative;z-index:2;box-shadow:0 0 0 8px #1a2b6d}
#s3 .st h3{color:#fff;margin-top:22px}#s3 .st p{color:#c3cae6;margin:8px auto 0;max-width:20em}
#s3 .cta{text-align:center;margin-top:56px}#s3 .cta .btn{background:#fff;color:#1a2b6d}
@media(max-width:1020px){#s3{padding:0 16px 28px}#s3 .band{padding:56px 20px;border-radius:24px}#s3 .row{grid-template-columns:1fr;gap:44px;margin-top:44px}#s3 .row::before{display:none}#s3 .cta .btn{width:100%;justify-content:center}}`,
html:()=>`<div class="band"><h2>How it works</h2><p class="lead">Three steps from choosing your loan to reading your offer. Applying is free.</p>
<div class="row">${steps.map((s,i)=>`<div class="st">${ill[i]}<span class="n">${i+1}</span><h3>${s[0]}</h3><p>${s[1]}</p></div>`).join('')}</div><div class="cta"><span class="btn">Apply now</span></div></div>`}};
const page=(o)=>`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><body style="margin:0">${M}<style>${common}${o.css}</style><section id="s3">${o.html()}</section>`;
(async()=>{const b=await chromium.launch();
for(const [k,o] of Object.entries(O)) for(const [w,h,d] of [[1440,900,'desktop'],[390,844,'mobile']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:page(o)}));await p.goto('http://localhost/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
 const y=await p.evaluate(()=>{const s=document.querySelector('#bl-root .side')||document.querySelector('#bl-root');const r=s.getBoundingClientRect();return Math.max(0,r.top+scrollY+r.height*0.55)});
 const H=await p.evaluate(()=>document.documentElement.scrollHeight),sw=await p.evaluate(()=>document.documentElement.scrollWidth);
 await p.screenshot({fullPage:true,clip:{x:0,y,width:w,height:H-y},path:`${D}hero-options/section3-${k}-${d}.png`});console.log(k,d,sw,errs);await p.close()}
await b.close()})();
