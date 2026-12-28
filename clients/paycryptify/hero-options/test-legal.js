const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';
const Hd=fs.readFileSync(D+'paycryptify-header.txt','utf8'),Ft=fs.readFileSync(D+'paycryptify-footer.txt','utf8');const logo=fs.readFileSync('logo2.png');
const pages=['privacy-policy','terms-and-conditions','cookie-policy','responsible-lending'];
(async()=>{const b=await chromium.launch();
for(const k of pages){const body=fs.readFileSync(D+`legal/paycryptify-${k}.txt`,'utf8');
const html=`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><style>h1,h2,h3{color:red;text-transform:uppercase}li{list-style:disc}a{color:red}table td,table th{border:2px solid red;background:yellow}</style><body style="margin:0">${Hd}<div class="elementor" style="max-width:1140px;margin:0 auto;padding:0 10px"><div class="e-con">${body}</div></div>${Ft}`;
for(const [w,h,d] of [[1440,900,'desktop'],[390,844,'mobile']]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://loan.paycryptify.com/**',r=>r.fulfill({contentType:'image/png',body:logo}));
await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:html}));await p.goto(`http://localhost/${k}/`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(700);
const i=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,card:Math.round(document.querySelector('#pz-legal .lg-card').getBoundingClientRect().top),nav:Math.round(document.querySelector('#pz-nav .nv-bar').getBoundingClientRect().bottom),toc:document.querySelector('.lg-toc').open,h1:getComputedStyle(document.querySelector('#pz-legal h1')).color}));
await p.screenshot({path:D+`legal/preview-${k}-${d}.png`});
// click last TOC link
if(d=='mobile')await p.click('.lg-toc summary');
const n=await p.$$eval('.lg-toc a',a=>a.length);await p.click(`.lg-toc a >> nth=${n-2}`);await p.waitForTimeout(1200);
const j=await p.evaluate(()=>{const a=[...document.querySelectorAll('.lg-toc a')];const c=a.findIndex(x=>x.getAttribute('aria-current')==='true');const id=a[a.length-2].getAttribute('href');return{cur:c,len:a.length,top:Math.round(document.querySelector(id).getBoundingClientRect().top)}});
if(k==='privacy-policy')await p.screenshot({path:D+`legal/preview-${k}-${d}-scrolled.png`});
console.log(k,d,JSON.stringify(i),JSON.stringify(j),errs);await p.close()}}
await b.close()})();
