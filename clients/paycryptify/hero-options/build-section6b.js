const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';
const F=fs.readFileSync(D+'paycryptify-questions.txt','utf8');
const m=t=>`<mark>${t}</mark>`;
const facts=[['$5,000 to $2M','Loan amounts'],['1 or 2 years','Loan length'],['From 6.49%','Interest rate'],['$0','Fee to apply']];
const det=[['Company',m('add legal company name')],['Address',m('add office address and country')],['Lending licence',m('add licence number')],['Regulator',m('add regulator name and link')],['Email',m('add company email')]];
const say=`Paycryptify gives loans in US dollars to people who hold crypto. You keep your bitcoin: we do not ask you to sell it or hand it over as security.`;
const say2=`You choose the amount and length, apply online in five steps, and read the full terms before you sign anything.`;
const dl=cls=>`<dl class="${cls}">${det.map(d=>`<div><dt>${d[0]}</dt><dd>${d[1]}</dd></div>`).join('')}</dl>`;
const fx=`<div class="fx">${facts.map(f=>`<div><b>${f[0]}</b><span>${f[1]}</span></div>`).join('')}</div>`;
const common=`
#s6{box-sizing:border-box;font-family:"DM Sans",system-ui,sans-serif;color:#141d3a;-webkit-font-smoothing:antialiased;background:radial-gradient(70% 90% at 50% 100%,#f7f8fd,#e9edf8 60%,#dfe5f4)}
#s6 *{box-sizing:border-box;margin:0;padding:0}
#s6 h2{font-size:clamp(36px,3.4vw,56px);line-height:1.06;letter-spacing:-.04em;font-weight:700;color:#1a2b6d}
#s6 .lead{font-size:clamp(17px,1.25vw,20px);color:#525b78;line-height:1.6;max-width:32em;margin-top:18px}
#s6 mark{background:#ffe9a8;color:#4a3700;border-radius:5px;padding:1px 7px}
#s6 dl div{display:flex;justify-content:space-between;gap:20px;padding:17px 0;border-bottom:1px solid #e6e9f2;font-size:16.5px}#s6 dl div:last-child{border:0}
#s6 dt{color:#525b78}#s6 dd{font-weight:600;color:#1a2b6d;text-align:right}
#s6 .note{font-size:15px;color:#525b78;margin-top:16px}
#s6 .fx{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
#s6 .fx div{background:#fff;border-radius:18px;padding:22px 20px;box-shadow:0 20px 40px -30px rgba(26,43,109,.35)}
#s6 .fx b{display:block;font-size:clamp(22px,1.8vw,28px);letter-spacing:-.03em;color:#1a2b6d;font-weight:700;line-height:1.2}#s6 .fx span{display:block;font-size:15px;color:#525b78;margin-top:6px}`;
const ico={
c:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>',
k:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9.5 8h4a2 2 0 010 4h-4m0 0h4.5a2 2 0 010 4H9.5M9.5 8v8M11 6.5V8m0 8v1.5"/></svg>',
s:'<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6l7-3z"/><path d="M9 12l2 2 4-4"/></svg>'};
const pts=[[ico.c,'Clear costs','You see the monthly payment and the total to repay before you sign anything.'],
[ico.k,'Your crypto stays yours','We do not ask you to sell it or hand it over as security.'],
[ico.s,'Safe to apply','Applying is free, and we never ask for your recovery phrase or private keys.']];
const O={
/* 1: 50/50 grid. Story + facts left, navy details card right */
a1:{css:`#s6 .g{display:grid;grid-template-columns:50% 50%;min-height:760px}
#s6 .l{padding:96px 5.2vw;display:flex;flex-direction:column;justify-content:center}#s6 .l .fx{margin-top:44px;grid-template-columns:1fr 1fr}
#s6 .r{padding:44px 44px 44px 0;display:flex}
#s6 .card{flex:1;border-radius:28px;background:linear-gradient(160deg,#22378a,#1a2b6d 55%,#121f52);padding:64px 4.5vw;display:flex;flex-direction:column;justify-content:center;color:#fff;position:relative;overflow:hidden}
#s6 .card::after{content:"";position:absolute;inset:0;background:radial-gradient(45% 60% at 85% 0%,rgba(47,91,255,.45),transparent 70%)}#s6 .card>*{position:relative}
#s6 .card h3{font-size:26px;letter-spacing:-.02em;margin-bottom:12px}#s6 .card dl div{border-color:rgba(255,255,255,.16)}#s6 .card dt{color:#c3cae6}#s6 .card dd{color:#fff}#s6 .card .note{color:#c3cae6}
@media(max-width:1020px){#s6 .g{grid-template-columns:1fr;min-height:0}#s6 .l{padding:64px 24px 32px}#s6 .r{padding:0 16px 28px}#s6 .card{padding:40px 22px;border-radius:24px}#s6 dl div{flex-direction:column;gap:4px}#s6 dd{text-align:left}}`,
html:()=>`<div class="g"><div class="l"><h2>About Paycryptify</h2><p class="lead">${say}</p><p class="lead">${say2}</p>${fx}</div>
<div class="r"><div class="card"><h3>Company details</h3>${dl('')}<p class="note">Check these details on the regulator&rsquo;s website before you apply.</p></div></div></div>`},
/* 2: centred statement, facts row, three points */
a2:{css:`#s6{padding:110px 44px 110px}#s6 .w{max-width:1100px;margin:0 auto}
#s6 .st{font-size:clamp(26px,2.4vw,38px);line-height:1.3;letter-spacing:-.025em;font-weight:600;color:#1a2b6d;max-width:26em;margin-top:28px}
#s6 .st span{color:#525b78;font-weight:500}
#s6 .fx{margin-top:56px}
#s6 .pts{margin-top:20px;background:#fff;border-radius:28px;padding:40px;display:grid;grid-template-columns:repeat(3,1fr);gap:0;box-shadow:0 34px 70px -34px rgba(26,43,109,.4)}
#s6 .pt{padding:0 32px;border-left:1px solid #e6e9f2}#s6 .pt:first-child{padding-left:0;border:0}#s6 .pt:last-child{padding-right:0}
#s6 .pt i{width:52px;height:52px;border-radius:14px;background:#eef1f9;color:#2F5BFF;display:grid;place-items:center;margin-bottom:20px}
#s6 .pt h3{font-size:20px;letter-spacing:-.02em;color:#1a2b6d;font-weight:700}#s6 .pt p{font-size:16.5px;line-height:1.6;color:#525b78;margin-top:8px}
@media(max-width:1020px){#s6{padding:64px 16px 72px}#s6 .w{padding:0 8px}#s6 .fx{grid-template-columns:1fr 1fr;gap:10px}#s6 .pts{grid-template-columns:1fr;padding:8px 22px;border-radius:24px}#s6 .pt{padding:24px 0;border-left:0;border-top:1px solid #e6e9f2}#s6 .pt:first-child{border-top:0}}`,
html:()=>`<div class="w"><h2>About Paycryptify</h2><p class="st">${say} <span>${say2}</span></p>${fx}<div class="pts">${pts.map(p=>`<div class="pt"><i>${p[0]}</i><h3>${p[1]}</h3><p>${p[2]}</p></div>`).join('')}</div></div>`},
/* 3: blue band with statement, white details card overlapping */
a3:{css:`#s6{padding:44px}
#s6 .band{border-radius:28px;background:linear-gradient(155deg,#3d66ff,#2F5BFF 40%,#1a2b6d);padding:80px 5vw;display:grid;grid-template-columns:1.05fr .95fr;gap:56px;align-items:center;position:relative;overflow:hidden}
#s6 .band::after{content:"";position:absolute;inset:0;background:radial-gradient(55% 45% at 20% 15%,rgba(255,255,255,.22),transparent 70%)}#s6 .band>*{position:relative}
#s6 .band h2{color:#fff}#s6 .band .lead{color:#dbe2ff}
#s6 .chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:36px}#s6 .chips span{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.28);color:#fff;border-radius:999px;padding:10px 18px;font-size:15.5px}#s6 .chips b{font-weight:700}
#s6 .card{background:#fff;border-radius:24px;padding:30px 34px;box-shadow:0 40px 70px -30px rgba(10,20,60,.55)}#s6 .card h3{font-size:24px;letter-spacing:-.02em;color:#1a2b6d;margin-bottom:6px}
@media(max-width:1020px){#s6{padding:0 16px 28px}#s6 .band{grid-template-columns:1fr;padding:48px 20px;gap:32px;border-radius:24px}#s6 .card{padding:22px 20px}#s6 dl div{flex-direction:column;gap:4px}#s6 dd{text-align:left}}`,
html:()=>`<div class="band"><div><h2>About Paycryptify</h2><p class="lead">${say}</p><p class="lead">${say2}</p>
<div class="chips">${facts.map(f=>`<span>${f[1]}: <b>${f[0]}</b></span>`).join('')}</div></div>
<div class="card"><h3>Company details</h3>${dl('')}<p class="note">Check these details on the regulator&rsquo;s website before you apply.</p></div></div>`}};
const page=o=>`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><body style="margin:0">${F}<style>${common}${o.css}</style><section id="s6">${o.html()}</section>`;
(async()=>{const b=await chromium.launch();
for(const [k,o] of Object.entries(O).filter(e=>e[0]=='a2')) for(const [w,h,d] of [[1440,900,'desktop'],[390,844,'mobile']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:page(o)}));await p.goto('http://localhost/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 const y=await p.evaluate(()=>{const r=document.querySelector('#pz-faq .fq-r').getBoundingClientRect();return r.top+scrollY+r.height*0.55});
 const H=await p.evaluate(()=>document.documentElement.scrollHeight),sw=await p.evaluate(()=>document.documentElement.scrollWidth);
 await p.screenshot({fullPage:true,clip:{x:0,y,width:w,height:H-y},path:`${D}hero-options/section6-${k}b-${d}.png`});console.log(k,d,sw,errs);await p.close()}
await b.close()})();
