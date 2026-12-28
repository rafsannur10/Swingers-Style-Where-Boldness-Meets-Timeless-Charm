const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';
const F=fs.readFileSync(D+'paycryptify-questions.txt','utf8'),A=fs.readFileSync(D+'paycryptify-about.txt','utf8');
const page=`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><style>h2,h3{color:red;font-size:40px;text-transform:uppercase}li{list-style:disc;margin-left:30px}a{color:red;text-decoration:underline}</style><body style="margin:0"><div style="max-width:1140px;margin:0 auto;padding:0 10px">${F}${A}<p id="apply">form</p></div>`;
(async()=>{const b=await chromium.launch();
for(const [w,h,d] of [[1440,900,'desktop'],[390,844,'mobile']]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:page}));await p.goto('http://localhost/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);console.log(d,sw,errs);
await (await p.$('#pz-about')).screenshot({path:D+`hero-options/about-final-${d}.png`});
await p.click('#pz-about .ab-cta');await p.waitForTimeout(100);console.log('hidden',await p.evaluate(()=>document.getElementById('pz-about').hidden));await p.close()}
await b.close()})();
