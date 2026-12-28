const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';const f=n=>fs.readFileSync(D+n,'utf8');const logo=fs.readFileSync('logo3.png');
const wrap=(c)=>`<div data-elementor-type="wp-post" class="elementor"><div class="e-con" style="padding:10px"><div class="elementor-widget-html">${c}</div></div></div>`;
const pages={home:['paycryptify-hero-B.txt','paycryptify-home-blue.txt'],legal:['legal/paycryptify-privacy-policy.txt'],ty:['paycryptify-thank-you.txt']};
(async()=>{const b=await chromium.launch();
for(const [k,list] of Object.entries(pages))for(const [w,d] of [[1440,'desktop'],[390,'mobile']]){
const html=`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><style>html{margin-top:32px!important}#wpadminbar{position:fixed;top:0;left:0;right:0;height:32px;background:#1d2327;z-index:99999}body{margin:0;background:#fff}</style><body class="admin-bar"><div id="wpadminbar"></div><header id="masthead">${wrap(f('paycryptify-header.txt'))}</header><div class="elementor" style="max-width:1140px;margin:0 auto">${list.map(x=>wrap(f(x))).join('')}</div><footer id="colophon">${wrap(f('paycryptify-footer.txt'))}</footer>`;
const p=await b.newPage({viewport:{width:w,height:700},deviceScaleFactor:1});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route('https://loan.paycryptify.com/**',r=>r.fulfill({contentType:'image/png',body:logo}));await p.route('**/api.coingecko.com/**',r=>r.abort());
await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:html}));await p.goto('http://localhost/x/');await p.waitForTimeout(900);
// sample pixel color just below admin bar at the right edge
const px=await p.screenshot({clip:{x:w-6,y:34,width:2,height:30}});
const {PNG}=(()=>{try{return require('pngjs')}catch(_){return {}}})();
await p.screenshot({path:`top-${k}-${d}.png`,clip:{x:0,y:0,width:w,height:180}});
console.log(k,d,await p.evaluate(()=>({mh:getComputedStyle(document.getElementById('masthead')).display,sw:document.documentElement.scrollWidth,sp:getComputedStyle(document.getElementById('pz-nav-sp')).display})),e);await p.close()}
await b.close()})();
