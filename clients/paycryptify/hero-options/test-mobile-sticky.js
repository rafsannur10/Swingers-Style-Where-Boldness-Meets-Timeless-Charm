const {chromium,devices}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';const f=n=>fs.readFileSync(D+n,'utf8');const logo=fs.readFileSync('logo3.png');
const html=`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><body style="margin:0">${f('paycryptify-header.txt')}${f('paycryptify-hero-B.txt')}${f('paycryptify-home-blue.txt')}`;
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['Pixel 7']});const p=await c.newPage();
await p.route('https://loan.paycryptify.com/**',r=>r.fulfill({contentType:'image/png',body:logo}));await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:html}));
await p.goto('http://localhost/');await p.waitForTimeout(800);await p.screenshot({path:'m-top.png',clip:{x:0,y:0,width:412,height:200}});
await p.mouse.wheel(0,1500);await p.waitForTimeout(600);
console.log(await p.evaluate(()=>{const r=document.querySelector('#pz-nav .nv-bar').getBoundingClientRect();return{top:r.top,left:r.left,w:r.width,sw:document.documentElement.scrollWidth}}));
await p.screenshot({path:'m-scr.png',clip:{x:0,y:0,width:412,height:200}});await b.close()})();
