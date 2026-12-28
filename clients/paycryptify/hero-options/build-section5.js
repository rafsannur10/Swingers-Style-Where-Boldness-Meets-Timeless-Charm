const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/';
const L=fs.readFileSync(D+'paycryptify-live-prices.txt','utf8');const data=fs.readFileSync(__dirname+'/cg6.json','utf8');
const Q=[['Do I need to give my bitcoin as security?','No. You do not hand over bitcoin or any other property.'],
['Do I pay anything before I receive the loan?','No. Applying is free. If anyone asks you for a fee, tax or deposit to release a loan, do not pay it.'],
['Which documents will I need?','A photo ID, such as a passport, and a proof of address from the last 3 months.'],
['Will you ask for my wallet password or recovery phrase?','Never. Do not share them with anyone, including people who say they work here.']];
const plus='<i class="pl" aria-hidden="true"></i>';
const acc=(open)=>Q.map((q,i)=>`<div class="qa${i===open?' o':''}"><div class="qq"><span>${q[0]}</span>${plus}</div>${i===open?`<p class="aa">${q[1]}</p>`:''}</div>`).join('');
const shield=`<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6l7-3z"/><path d="M9 12l2 2 4-4"/></svg>`;
const common=`
#s5{box-sizing:border-box;font-family:"DM Sans",system-ui,sans-serif;color:#141d3a;-webkit-font-smoothing:antialiased;background:radial-gradient(70% 90% at 50% 0%,#f7f8fd,#e9edf8 60%,#dfe5f4)}
#s5 *{box-sizing:border-box;margin:0;padding:0}
#s5 h2{font-size:clamp(36px,3.4vw,56px);line-height:1.06;letter-spacing:-.04em;font-weight:700;color:#1a2b6d}
#s5 .lead{font-size:clamp(17px,1.25vw,20px);color:#525b78;line-height:1.55;max-width:28em;margin-top:18px}
#s5 .qa{border-bottom:1px solid #e6e9f2}#s5 .qa:last-child{border-bottom:0}
#s5 .qq{display:flex;justify-content:space-between;align-items:center;gap:24px;padding:26px 0;font-size:19px;font-weight:600;color:#1a2b6d;letter-spacing:-.01em}
#s5 .pl{width:36px;height:36px;border-radius:50%;background:#eef1f9;flex:none;position:relative}
#s5 .pl::before,#s5 .pl::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:2px;margin:-1px -7px;background:#2F5BFF;border-radius:2px}#s5 .pl::after{transform:rotate(90deg)}
#s5 .o .pl{background:#2F5BFF}#s5 .o .pl::before{background:#fff}#s5 .o .pl::after{display:none}
#s5 .aa{font-size:17px;line-height:1.6;color:#525b78;padding:0 60px 26px 0;margin-top:-8px}
#s5 svg{flex:none}
#s5 .btn{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:0 30px;border-radius:10px;background:#2F5BFF;color:#fff;font-weight:600;font-size:17px}`;
const O={
/* 1: same 50/50 grid: heading + blue safety card left, questions right */
f1:{css:`#s5 .g{display:grid;grid-template-columns:50% 50%;min-height:760px}
#s5 .l{padding:44px 0 44px 44px;display:flex}
#s5 .card{flex:1;border-radius:28px;background:linear-gradient(155deg,#3d66ff,#2F5BFF 40%,#1a2b6d);color:#fff;padding:64px 5vw;display:flex;flex-direction:column;justify-content:space-between;position:relative;overflow:hidden}
#s5 .card::after{content:"";position:absolute;inset:0;background:radial-gradient(55% 45% at 28% 18%,rgba(255,255,255,.22),transparent 70%)}#s5 .card>*{position:relative}
#s5 .card h2{color:#fff}#s5 .card .lead{color:#dbe2ff}
#s5 .safe{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:20px;padding:26px;display:flex;gap:18px;align-items:flex-start;margin-top:40px}
#s5 .safe b{display:block;font-size:19px;margin-bottom:6px}#s5 .safe p{font-size:16px;line-height:1.55;color:#dbe2ff}
#s5 .r{padding:72px 5.2vw;display:flex;flex-direction:column;justify-content:center}
@media(max-width:1020px){#s5 .g{grid-template-columns:1fr;min-height:0}#s5 .l{padding:0 16px}#s5 .card{padding:48px 22px;border-radius:24px}#s5 .r{padding:24px 24px 56px}#s5 .qq{font-size:17px;padding:22px 0}#s5 .aa{padding-right:0;font-size:16px}}`,
html:()=>`<div class="g"><div class="l"><div class="card"><div><h2>Questions</h2><p class="lead">Short answers to what people ask before they apply.</p></div>
<div class="safe">${shield}<div><b>We never ask for your recovery phrase</b><p>Nobody needs your wallet password or private keys to give you a loan. If someone asks, do not share them.</p></div></div></div></div>
<div class="r">${acc(0)}</div></div>`},
/* 2: centred, one white rounded card */
f2:{css:`#s5{padding:110px 44px 120px}
#s5 .hd{text-align:center;margin-bottom:48px}#s5 .hd .lead{margin:18px auto 0}
#s5 .card{max-width:920px;margin:0 auto;background:#fff;border-radius:28px;padding:16px 48px;box-shadow:0 34px 70px -34px rgba(26,43,109,.4)}
#s5 .ft{display:flex;justify-content:center;align-items:center;gap:20px;flex-wrap:wrap;margin-top:40px;font-size:17px;color:#525b78}
@media(max-width:1020px){#s5{padding:64px 16px 72px}#s5 .card{padding:6px 22px;border-radius:24px}#s5 .qq{font-size:17px;padding:22px 0}#s5 .aa{padding-right:0;font-size:16px}#s5 .ft{flex-direction:column}#s5 .btn{width:100%}}`,
html:()=>`<div class="hd"><h2>Questions</h2><p class="lead">Short answers to what people ask before they apply.</p></div>
<div class="card">${acc(1)}</div><div class="ft"><span>Ready when you are. Applying is free.</span><span class="btn">Apply now</span></div>`},
/* 3: all answers visible in a 2x2 grid, plus a safety strip */
f3:{css:`#s5{padding:110px 44px 110px}
#s5 .hd{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;flex-wrap:wrap;margin:0 auto 44px;max-width:1352px;padding:0 24px}
#s5 .grid{max-width:1352px;margin:0 auto;display:grid;grid-template-columns:1fr 1fr;gap:20px}
#s5 .it{background:#fff;border-radius:24px;padding:34px 36px;box-shadow:0 24px 50px -34px rgba(26,43,109,.35)}
#s5 .it .n{width:40px;height:40px;border-radius:50%;background:#eef1f9;color:#2F5BFF;display:grid;place-items:center;font-weight:700;font-size:18px;margin-bottom:20px}
#s5 .it h3{font-size:21px;line-height:1.3;letter-spacing:-.02em;color:#1a2b6d;font-weight:700}#s5 .it p{font-size:17px;line-height:1.6;color:#525b78;margin-top:10px}
#s5 .strip{max-width:1352px;margin:20px auto 0;border-radius:24px;background:linear-gradient(160deg,#22378a,#1a2b6d 55%,#121f52);color:#fff;padding:30px 36px;display:flex;align-items:center;gap:22px}
#s5 .strip b{font-size:19px}#s5 .strip p{color:#c3cae6;font-size:16px;margin-top:4px}#s5 .strip .btn{margin-left:auto;background:#fff;color:#1a2b6d;flex:none}
@media(max-width:1020px){#s5{padding:64px 16px 72px}#s5 .hd{padding:0 8px}#s5 .grid{grid-template-columns:1fr;gap:14px}#s5 .it{padding:26px 22px}#s5 .strip{flex-wrap:wrap;padding:26px 22px}#s5 .strip .btn{margin:8px 0 0;width:100%}}`,
html:()=>`<div class="hd"><div><h2>Questions</h2><p class="lead">Short answers to what people ask before they apply.</p></div></div>
<div class="grid">${Q.map(q=>`<div class="it"><span class="n">?</span><h3>${q[0]}</h3><p>${q[1]}</p></div>`).join('')}</div>
<div class="strip">${shield}<div><b>We never ask for your recovery phrase</b><p>Nobody needs your wallet password or private keys to give you a loan.</p></div><span class="btn">Apply now</span></div>`}};
const page=o=>`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1"><body style="margin:0">${L}<style>${common}${o.css}</style><section id="s5">${o.html()}</section>`;
(async()=>{const b=await chromium.launch();
for(const [k,o] of Object.entries(O)) for(const [w,h,d] of [[1440,900,'desktop'],[390,844,'mobile']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://api.coingecko.com/**',r=>r.fulfill({contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:data}));
 await p.routeWebSocket('wss://ws-feed.exchange.coinbase.com/',ws=>{ws.onMessage(()=>{})});
 await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:page(o)}));await p.goto('http://localhost/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(700);
 const y=await p.evaluate(()=>{const r=document.querySelector('#pz-mkt .mk-card').getBoundingClientRect();return r.top+scrollY+r.height*0.6});
 const H=await p.evaluate(()=>document.documentElement.scrollHeight),sw=await p.evaluate(()=>document.documentElement.scrollWidth);
 await p.screenshot({fullPage:true,clip:{x:0,y,width:w,height:H-y},path:`${D}hero-options/section5-${k}-${d}.png`});console.log(k,d,sw,errs);await p.close()}
await b.close()})();
