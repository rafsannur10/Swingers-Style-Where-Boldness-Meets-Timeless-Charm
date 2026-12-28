const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';
const A=fs.readFileSync(D+'paycryptify-about.txt','utf8'),E=fs.readFileSync(D+'paycryptify-footer.txt','utf8');
const logo=fs.readFileSync('logo.png');
const page=`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><style>h2,h3{color:red;font-size:40px;text-transform:uppercase}li{list-style:disc;margin-left:30px}a{color:red;text-decoration:underline}footer{background:yellow;padding:30px}</style><body style="margin:0"><div style="max-width:1140px;margin:0 auto;padding:0 10px">${A}${E}</div>`;
(async()=>{const b=await chromium.launch();
for(const [w,h,d] of [[1440,900,'desktop'],[390,844,'mobile']]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://loan.paycryptify.com/**',r=>r.fulfill({contentType:'image/png',body:logo}));
await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:page}));await p.goto('http://localhost/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.evaluate(()=>document.getElementById('pz-end').scrollIntoView());await p.waitForTimeout(300);
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);console.log(d,sw,errs);
await (await p.$('#pz-end')).screenshot({path:D+`hero-options/footer-final-${d}.png`});
await p.click('#pz-end a[href="#pz-about"]');await p.waitForTimeout(900);console.log('about top',await p.evaluate(()=>Math.round(document.getElementById('pz-about').getBoundingClientRect().top)));
await p.click('#pz-end a.en-btn').catch(()=>{});await p.evaluate(()=>location.hash='apply');await p.waitForTimeout(100);console.log('cta hidden',await p.evaluate(()=>document.querySelector('#pz-end .en-cta').hidden));await p.close()}
await b.close()})();
