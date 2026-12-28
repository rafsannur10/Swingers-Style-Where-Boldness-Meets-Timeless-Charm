const {chromium,devices}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';const f=n=>fs.readFileSync(D+n,'utf8');const logo=fs.readFileSync('logo3.png');
// WP admin bar: fixed 32px on desktop, 46px on <=782, absolute (scrolls away) on <=600
const ab=`<style>html{margin-top:32px!important}#wpadminbar{position:fixed;top:0;left:0;right:0;height:32px;background:#1d2327;z-index:99999}@media screen and (max-width:782px){html{margin-top:46px!important}#wpadminbar{height:46px}}@media screen and (max-width:600px){#wpadminbar{position:absolute}}</style><div id="wpadminbar"></div>`;
(async()=>{const b=await chromium.launch();
for(const [name,opt] of [['phone',{...devices['Pixel 7']}],['desktop',{viewport:{width:1440,height:900}}]])for(const admin of [true,false]){
const html=`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><body class="${admin?'admin-bar':''}" style="margin:0">${admin?ab:''}${f('paycryptify-header.txt')}${f('paycryptify-hero-B.txt')}${f('paycryptify-home-blue.txt')}`;
const c=await b.newContext(opt);const p=await c.newPage();const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route('https://loan.paycryptify.com/**',r=>r.fulfill({contentType:'image/png',body:logo}));await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:html}));
await p.goto('http://localhost/');await p.waitForTimeout(700);const t0=await p.evaluate(()=>Math.round(document.querySelector('#pz-nav .nv-bar').getBoundingClientRect().top));
await p.mouse.wheel(0,1500);await p.waitForTimeout(600);const t1=await p.evaluate(()=>Math.round(document.querySelector('#pz-nav .nv-bar').getBoundingClientRect().top));
if(name==='phone'&&admin)await p.screenshot({path:'m-adm.png',clip:{x:0,y:0,width:412,height:160}});
console.log(name,admin?'admin':'visitor','top at start',t0,'after scroll',t1,e);await c.close()}
await b.close()})();
