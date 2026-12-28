const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';
const f=n=>fs.readFileSync(D+n,'utf8');
const blocks=['paycryptify-header.txt','paycryptify-hero-B.txt','paycryptify-home-blue.txt','paycryptify-how-it-works.txt','paycryptify-live-prices.txt','paycryptify-questions.txt','paycryptify-about.txt','paycryptify-footer.txt'].map(f);
const logo=fs.readFileSync(__dirname+'/logo.png'),cg=fs.readFileSync(__dirname+'/cg6.json','utf8');
const page=`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><style>h2,h3{color:red}li{list-style:disc}a{color:red;text-decoration:underline}</style><body style="margin:0"><div class="elementor" style="max-width:1140px;margin:0 auto;padding:0 10px">${blocks.map(b=>`<div class="e-con" style="overflow:hidden">${b}</div>`).join('')}</div>`;
(async()=>{const b=await chromium.launch();
for(const [w,h,d] of [[1440,900,'desktop'],[390,844,'mobile']]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://loan.paycryptify.com/**',r=>r.fulfill({contentType:'image/png',body:logo}));
await p.route('https://api.coingecko.com/**',r=>r.fulfill({contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:cg}));
await p.routeWebSocket('wss://ws-feed.exchange.coinbase.com/',ws=>{ws.onMessage(()=>{})});
await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:page}));await p.goto('http://localhost/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1200);
const info=()=>p.evaluate(()=>({sw:document.documentElement.scrollWidth,y:Math.round(scrollY),cur:[...document.querySelectorAll('#pz-nav ul.nv-ln a')].filter(a=>a.getAttribute('aria-current')==='true').map(a=>a.textContent).join(),parent:document.getElementById('pz-nav').parentNode.tagName,heroTop:Math.round(document.querySelector('#pz-hero .pz-g').getBoundingClientRect().top),navB:Math.round(document.querySelector('#pz-nav .nv-bar').getBoundingClientRect().bottom)}));
console.log(d,'start',JSON.stringify(await info()),errs);
await p.screenshot({path:D+`hero-options/header-final-${d}.png`});
const nav=async t=>{if(d=='mobile'){await p.click('#pz-nav .nv-mb');await p.waitForTimeout(150);if(t==='menu'){await p.screenshot({path:D+`hero-options/header-final-mobile-menu.png`});return}await p.click(`#nv-menu a[data-go="${t}"]`)}else await p.click(`#pz-nav ul.nv-ln a[data-go="${t}"]`);await p.waitForTimeout(1500)};
for(const t of ['bl-root','pz-how','pz-faq','pz-about']){await nav(t);const r=await p.evaluate(id=>Math.round(document.getElementById(id).getBoundingClientRect().top),t);console.log(' ',t,'top',r,JSON.stringify(await info()))}
if(d=='mobile')await nav('menu'),await p.keyboard.press('Escape');
await p.click('#pz-nav [data-apply]');await p.waitForTimeout(600);
console.log(' apply',await p.evaluate(()=>({hash:location.hash,app:!document.querySelector('#bl-root .app').hidden,sp:getComputedStyle(document.getElementById('pz-nav-sp')).display,appTop:Math.round(document.querySelector('#bl-root').getBoundingClientRect().top+scrollY)})));
await p.screenshot({path:`apply-${d}.png`});
if(d=='mobile'){await p.click('#pz-nav .nv-mb');await p.waitForTimeout(150);await p.click('#nv-menu a[data-go="pz-faq"]')}else await p.click('#pz-nav ul.nv-ln a[data-go="pz-faq"]');await p.waitForTimeout(1500);
console.log(' faq from form',await p.evaluate(()=>({hash:location.hash,app:!document.querySelector('#bl-root .app').hidden,faq:Math.round(document.getElementById('pz-faq').getBoundingClientRect().top)})));
await p.click('#pz-nav a.nv-br');await p.waitForTimeout(1500);console.log(' home',JSON.stringify(await info()));
console.log(' open account href',await p.getAttribute('#pz-nav .nv-cta a.nv-s','href'),errs);await p.close()}
await b.close()})();
