const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';const f=n=>fs.readFileSync(D+n,'utf8');const logo=fs.readFileSync('logo2.png');
const html=`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><style>h1,h2,h3{color:red;text-transform:uppercase}li{list-style:disc}a{color:red;text-decoration:underline}</style><body style="margin:0">${f('paycryptify-header.txt')}<div class="elementor" style="max-width:1140px;margin:0 auto;padding:0 10px"><div class="e-con">${f('paycryptify-thank-you.txt')}</div></div>${f('paycryptify-footer.txt')}`;
(async()=>{const b=await chromium.launch();for(const [w,d] of [[1440,'desktop'],[390,'mobile']]){const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:2});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route('https://loan.paycryptify.com/**',r=>r.fulfill({contentType:'image/png',body:logo}));await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:html}));
await p.goto('http://localhost/thank-you/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
await p.screenshot({path:D+`hero-options/thank-you-${d}.png`,fullPage:true});
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);await p.click('a[href="#ty-next"]');await p.waitForTimeout(1200);
console.log(d,sw,await p.evaluate(()=>Math.round(document.getElementById('ty-next').getBoundingClientRect().top)),e);await p.close()}await b.close()})();
