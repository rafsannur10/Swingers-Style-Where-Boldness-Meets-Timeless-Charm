const {chromium}=require('playwright');const fs=require('fs');
const OUT='/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/hero-options/';
const V=[
{id:1,font:'Red Hat Display',ink:'#13294B',acc:'#1E3A66',panel:'linear-gradient(160deg,#f3f4f6,#e3e6ea)',bg:'#fff',txt:'#13294B',mut:'#4b5a6e',
 h:'Cash when you need it.<br>Keep your bitcoin.',p:'Borrow from $5,000 to $2 million for 1 or 2 years. See your rate and monthly payment before you apply.',cta:'Estimate my loan',two:'How it works',
 note:'Applying is free. Your final offer may differ.',g:'tilt'},
{id:2,font:'Plus Jakarta Sans',ink:'#12271d',acc:'#1b5a41',panel:'linear-gradient(170deg,#eaf1ec,#d6e3da)',bg:'#fff',txt:'#12271d',mut:'#4a5b52',
 h:'Borrow up to $2&nbsp;million without selling your bitcoin',p:'Pick an amount and a length. Your rate starts at 6.49% and drops as you borrow more.',cta:'Check my rate',two:'See all rates',
 note:'Applying is free. Never pay a fee to release a loan.',g:'upright'},
{id:3,font:'Sora',ink:'#0f1b2d',acc:'#F5B83D',panel:'radial-gradient(120% 90% at 30% 40%,#1d2f4a,#0b1524)',bg:'#fff',txt:'#0f1b2d',mut:'#4b5566',
 h:'A loan in dollars.<br>Your bitcoin stays yours.',p:'You do not hand over bitcoin or any other property as security. Choose how much you need and for how long.',cta:'Start my application',two:'Questions',
 note:'Loans are provided by Paycryptify.',g:'dark'},
{id:4,font:'Manrope',ink:'#0e3b43',acc:'#0f6b73',panel:'linear-gradient(165deg,#eef5f5,#d9e8e8)',bg:'#fff',txt:'#0e2a30',mut:'#4a6066',
 h:'See your rate before you apply',p:'Four simple tiers. The more you borrow, the lower your rate. No hidden fees to apply.',cta:'Estimate my loan',two:'How it works',
 note:'Your final offer may differ.',g:'cards'},
{id:5,font:'DM Sans',ink:'#1a2b6d',acc:'#2F5BFF',panel:'linear-gradient(160deg,#f3f5fb,#e2e7f5)',bg:'#fff',txt:'#141d3a',mut:'#525b78',
 h:'Five short steps<br>to your loan offer',p:'Tell us about your loan, yourself and your income, upload your ID, then check everything before you send.',cta:'Apply now',two:'What you need',
 note:'Applying is free. We never ask for your recovery phrase.',g:'two'}];
const screenLoan=v=>`<div class="sb"><span>9:41</span><i></i></div><div class="st"><b>Your loan</b><small>Example</small></div>
<div class="nv"><small>Left to repay</small><div class="amt">$13,000</div><div class="bar"><u style="width:35%"></u></div><div class="bl"><span>$7,000 repaid</span><span>$20,000 borrowed</span></div></div>
<div class="rows"><p><span>Interest rate</span><b>9.49%</b></p><p><span>Loan length</span><b>1 year</b></p><p><span>Monthly payment</span><b>$1,754</b></p><p><span>Next payment</span><b>1 March</b></p></div>
<div class="b1">Make a payment</div><div class="b2">View schedule</div>`;
const screenCalc=v=>`<div class="sb"><span>9:41</span><i></i></div><div class="st"><b>Estimate</b><small>Step 1 of 5</small></div>
<div class="cal"><small>I want to borrow</small><div class="amt2">$120,000</div><div class="rng"><u style="width:46%"></u><em style="left:46%"></em></div>
<div class="tg"><span>9.49%<br><small>Under $50K</small></span><span>8.99%<br><small>$50K–$99K</small></span><span class="on">7.99%<br><small>$100K–$499K</small></span><span>6.49%<br><small>$500K–$2M</small></span></div>
<small>Loan length</small><div class="sg"><span class="on">1 year</span><span>2 years</span></div></div><div class="b1">Continue</div>`;
const screenSteps=v=>`<div class="sb"><span>9:41</span><i></i></div><div class="st"><b>Application</b><small>4 of 5</small></div>
<div class="stp">${['Loan','About you','Income','Verification','Review'].map((s,i)=>`<p class="${i<3?'d':i==3?'c':''}"><i>${i<3?'✓':i+1}</i>${s}</p>`).join('')}</div>
<div class="up"><b>Upload your photo ID</b><span>passport.pdf · 1.2 MB</span></div><div class="b1">Continue</div>`;
const screenOffer=v=>`<div class="sb"><span>9:41</span><i></i></div><div class="st"><b>Your offer</b><small>Example</small></div>
<div class="nv"><small>Loan amount</small><div class="amt">$50,000</div><div class="bl"><span>2 years</span><span>8.99% interest</span></div></div>
<div class="rows"><p><span>Monthly payment</span><b>$2,284</b></p><p><span>Total to repay</span><b>$54,816</b></p><p><span>Fee to apply</span><b>$0</b></p></div><div class="b1">Read full terms</div><div class="b2">Not now</div>`;
const phone=(s,cls='')=>`<div class="ph ${cls}"><div class="sc">${s}</div></div>`;
function graphic(v){
 if(v.g==='tilt')return `<div class="stage"><div class="flat">${phone(screenLoan(v))}</div></div>`;
 if(v.g==='upright')return `<div class="stage up">${phone(screenCalc(v),'u')}<div class="toast"><i>✓</i><div><b>Rate for $120,000</b><span>7.99% · 1 year</span></div></div><div class="chip">From 6.49%</div></div>`;
 if(v.g==='dark')return `<div class="stage"><div class="coin"><span>₿</span></div><div class="flat dk">${phone(screenLoan(v),'dark')}</div></div>`;
 if(v.g==='cards')return `<div class="stage"><div class="iso">
  <div class="cd c1"><small>Your rate</small><div class="big">7.99%</div><span>For $100,000 to $499,999</span></div>
  <div class="cd c2"><small>Interest rates</small>${[['Under $50,000','9.49%'],['$50,000 to $99,999','8.99%'],['$100,000 to $499,999','7.99%',1],['$500,000 to $2 million','6.49%']].map(r=>`<p class="${r[2]?'on':''}"><span>${r[0]}</span><b>${r[1]}</b></p>`).join('')}</div>
  <div class="cd c3"><small>Monthly payment</small><div class="big s">$10,438</div><span>$120,000 over 1 year</span></div></div></div>`;
 return `<div class="stage two">${phone(screenSteps(v),'l')}${phone(screenOffer(v),'r')}</div>`;}
const page=v=>`<!doctype html><html><head><link href="https://fonts.googleapis.com/css2?family=${v.font.replace(/ /g,'+')}:wght@400;500;600;700;800&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box;margin:0;padding:0}body{width:1440px;height:810px;overflow:hidden;font-family:'${v.font}',sans-serif;background:${v.bg};color:${v.txt}}
.h{display:grid;grid-template-columns:54% 46%;height:810px;position:relative}
.art{background:${v.panel};position:relative;overflow:hidden}
.txt{display:flex;flex-direction:column;justify-content:center;padding:0 88px 0 80px;position:relative}
nav{position:absolute;inset:0 0 auto 0;display:flex;align-items:center;justify-content:space-between;padding:34px 60px 0 56px;z-index:9;font-size:16px;font-weight:500}
.logo{font-weight:800;font-size:23px;letter-spacing:-.02em;color:${v.g==='dark'?'#fff':v.ink};display:flex;align-items:center;gap:10px}.logo i{width:30px;height:30px;border-radius:9px;background:${v.acc};color:${v.g==='dark'?'#0f1b2d':'#fff'};font-style:normal;display:grid;place-items:center;font-size:17px}
.links{display:flex;gap:36px;color:${v.txt};margin-left:auto}.links a{color:inherit;text-decoration:none}.links .si{margin-left:24px;font-weight:600}
h1{font-size:62px;line-height:1.04;letter-spacing:-.04em;font-weight:700;color:${v.ink}}
.txt p.s{font-size:20px;line-height:1.55;color:${v.mut};margin-top:26px;max-width:30em}
.ct{display:flex;gap:30px;align-items:center;margin-top:40px}.ct a{font-size:17px;font-weight:600;text-decoration:none}
.ct .p{background:${v.g==='dark'?v.ink:v.acc};color:#fff;padding:18px 28px;border-radius:10px}.ct .q{color:${v.ink}}
.nt{position:absolute;bottom:40px;left:80px;font-size:14px;color:${v.mut}}
.stage{position:absolute;inset:0;perspective:2200px}
.flat{position:absolute;left:50%;top:50%;transform:translate(-50%,-48%) rotateX(42deg) rotateZ(24deg);transform-style:preserve-3d;filter:drop-shadow(-40px 60px 50px rgba(20,30,50,.28))}
.ph{width:360px;height:740px;border-radius:58px;background:#16181c;padding:13px;box-shadow:inset 0 0 0 2px #3a3d44}
.ph .sc{width:100%;height:100%;border-radius:46px;background:#f6f7f9;padding:22px 24px;position:relative;overflow:hidden;color:#16202e}
.ph.dark .sc{background:#0d1626;color:#e9eef6}
.sb{display:flex;justify-content:space-between;align-items:center;font-size:14px;font-weight:600}.sb i{width:110px;height:32px;border-radius:20px;background:#16181c;margin-right:96px}
.st{display:flex;justify-content:space-between;align-items:baseline;margin:22px 0 16px}.st b{font-size:24px;letter-spacing:-.02em}.st small{font-size:13px;opacity:.6}
.nv{background:${v.g==='dark'?'linear-gradient(135deg,#F5B83D,#e39a1a)':v.acc};color:${v.g==='dark'?'#1a1205':'#fff'};border-radius:22px;padding:20px 22px}
.nv small{font-size:14px;opacity:.85}.amt{font-size:46px;font-weight:700;letter-spacing:-.03em;margin:4px 0 12px}
.bar{height:6px;border-radius:6px;background:rgba(255,255,255,.3)}.bar u{display:block;height:100%;border-radius:6px;background:#fff}
.ph.dark .bar{background:rgba(26,18,5,.2)}.ph.dark .bar u{background:#1a1205}
.bl{display:flex;justify-content:space-between;font-size:12.5px;margin-top:10px;opacity:.9}
.rows{background:${v.g==='dark'?'#16223a':'#fff'};border-radius:20px;padding:6px 18px;margin-top:14px}
.rows p{display:flex;justify-content:space-between;padding:14px 0;font-size:15px;border-bottom:1px solid ${v.g==='dark'?'#24324f':'#eceef2'}}.rows p:last-child{border:0}.rows span{opacity:.65}
.b1,.b2{text-align:center;font-weight:700;font-size:16px;padding:16px;border-radius:14px;margin-top:14px}
.b1{background:${v.g==='dark'?'#F5B83D':v.acc};color:${v.g==='dark'?'#1a1205':'#fff'}}.b2{border:1.5px solid ${v.g==='dark'?'#2a3a5a':'#d6dae2'}}
.coin{position:absolute;width:300px;height:300px;border-radius:50%;left:6%;top:8%;background:radial-gradient(circle at 35% 30%,#ffe08a,#f5b83d 45%,#b97a10);box-shadow:inset 0 -14px 30px rgba(0,0,0,.25),0 40px 80px rgba(0,0,0,.45);display:grid;place-items:center;transform:rotate(-14deg);opacity:.95}
.coin span{font-size:150px;font-weight:800;color:#a86c08;text-shadow:0 2px 0 #ffe7a6}
.dk{filter:drop-shadow(-40px 60px 60px rgba(0,0,0,.55))}
.up .ph.u{position:absolute;left:50%;top:84px;transform:translateX(-50%);height:780px;filter:drop-shadow(0 50px 60px rgba(18,50,36,.3))}
.cal small{display:block;font-size:14px;opacity:.65;margin-top:6px}.amt2{font-size:42px;font-weight:700;letter-spacing:-.03em}
.rng{height:7px;border-radius:7px;background:#d3ddd7;margin:18px 0;position:relative}.rng u{display:block;height:100%;background:${v.acc};border-radius:7px}.rng em{position:absolute;top:50%;width:26px;height:26px;border-radius:50%;background:#fff;border:6px solid ${v.acc};transform:translate(-50%,-50%)}
.tg{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:10px}.tg span{background:#eef3f0;border-radius:12px;padding:10px;font-weight:700;font-size:17px;text-align:center;border:1.5px solid transparent}.tg small{display:inline;margin:0;font-weight:400;font-size:12px}
.tg .on{border-color:${v.acc};background:#e3f0e9}.sg{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}.sg span{text-align:center;padding:12px;border-radius:12px;border:1.5px solid #d3ddd7;font-weight:600}.sg .on{background:${v.acc};color:#fff;border-color:${v.acc}}
.toast{position:absolute;left:6%;top:66%;background:#fff;border-radius:18px;padding:18px 22px;display:flex;gap:14px;align-items:center;box-shadow:0 30px 60px -20px rgba(18,50,36,.35)}.toast i{width:40px;height:40px;border-radius:50%;background:${v.acc};color:#fff;display:grid;place-items:center;font-style:normal;font-weight:700}
.toast b{display:block;font-size:16px}.toast span{font-size:14px;color:${v.mut}}
.chip{position:absolute;right:8%;top:22%;background:${v.acc};color:#fff;font-weight:700;font-size:18px;padding:14px 20px;border-radius:40px;box-shadow:0 20px 40px -16px rgba(18,50,36,.5)}
.iso{position:absolute;left:50%;top:52%;transform:translate(-50%,-50%) rotateX(50deg) rotateZ(-32deg);transform-style:preserve-3d;width:560px;height:520px}
.cd{position:absolute;background:#fff;border-radius:24px;padding:26px 30px;box-shadow:-30px 50px 60px -20px rgba(14,59,67,.3)}.cd small{font-size:15px;color:${v.mut}}.cd span{font-size:15px;color:${v.mut}}
.big{font-size:58px;font-weight:800;letter-spacing:-.04em;color:${v.acc}}.big.s{font-size:44px;color:${v.ink}}
.c2{left:0;top:110px;width:480px;transform:translateZ(0)}.c2 p{display:flex;justify-content:space-between;padding:14px 12px;border-bottom:1px solid #e4eeee;font-size:17px}.c2 p:last-child{border:0}.c2 p.on{background:#e3f1f1;border-radius:12px;font-weight:700;color:${v.ink}}
.c1{left:250px;top:-40px;width:300px;transform:translateZ(110px)}.c3{left:-40px;top:420px;width:320px;transform:translateZ(70px);background:${v.ink}}.c3 small,.c3 span{color:#b9d0d3}.c3 .big.s{color:#fff}
.two .ph{position:absolute;top:50%;height:720px;filter:drop-shadow(0 50px 50px rgba(26,43,109,.28))}.two .l{left:10%;transform:translateY(-44%) rotate(-8deg)}.two .r{left:44%;transform:translateY(-38%) rotate(6deg)}
.stp p{display:flex;gap:14px;align-items:center;padding:12px 0;font-size:16px;opacity:.5}.stp i{width:30px;height:30px;border-radius:50%;border:1.5px solid #c9cfdd;display:grid;place-items:center;font-style:normal;font-size:13px;font-weight:700}
.stp p.d{opacity:1}.stp p.d i{background:${v.acc};border-color:${v.acc};color:#fff}.stp p.c{opacity:1;font-weight:700}.stp p.c i{border-color:${v.acc};color:${v.acc};border-width:2px}
.up2,.up{} .sc .up{background:#fff;border:1.5px dashed ${v.acc};border-radius:16px;padding:16px;margin-top:14px}.sc .up b{display:block;font-size:15px}.sc .up span{font-size:13px;color:${v.mut}}
</style></head><body><div class="h"><div class="art">${graphic(v)}</div><div class="txt"><h1>${v.h}</h1><p class="s">${v.p}</p><div class="ct"><a class="p">${v.cta}</a><a class="q">${v.two}</a></div><p class="nt">${v.note}</p></div>
<nav><div class="logo"><i>₿</i>Paycryptify</div><div class="links"><a>Loans</a><a>Rates</a><a>Questions</a><a class="si">Sign in</a></div></nav></div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:810},deviceScaleFactor:+process.env.DPR||1});
for(const v of V){if(process.env.ONLY&&+process.env.ONLY!==v.id)continue;await p.setContent(page(v),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:(process.env.DPR?OUT:'./')+`paycryptify-hero-${v.id}.png`})}await b.close()})();
