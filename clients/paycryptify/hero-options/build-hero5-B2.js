const {chromium}=require('playwright');const fs=require('fs');
let OLD=fs.readFileSync('/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/paycryptify-hero.txt','utf8');
OLD=OLD.replace(/(--img:url\(data:image\/webp;base64,)[A-Za-z0-9+\/=]+/, (m,a)=>a+fs.readFileSync(__dirname+'/coins-blue.webp').toString('base64')).replace('--pic:#939d97','--pic:#99a4bc');
const phones=`<div class="ph l"><div class="sc"><div class="sb"><span>9:41</span><i></i></div><div class="st"><b>Application</b><small>4 of 5</small></div>
<div class="stp"><p class="d"><i>&#10003;</i>Loan</p><p class="d"><i>&#10003;</i>About you</p><p class="d"><i>&#10003;</i>Income</p><p class="c"><i>4</i>Verification</p><p><i>5</i>Review</p></div>
<div class="up"><b>Upload your photo ID</b><span>passport.pdf &middot; 1.2 MB</span></div><div class="b1">Continue</div></div></div>
<div class="ph r"><div class="sc"><div class="sb"><span>9:41</span><i></i></div><div class="st"><b>Your offer</b><small>Example</small></div>
<div class="nv"><small>Loan amount</small><div class="amt">$50,000</div><div class="bl"><span>2 years</span><span>8.99% interest</span></div></div>
<div class="rows"><p><span>Monthly payment</span><b>$2,284</b></p><p><span>Total to repay</span><b>$54,816</b></p><p><span>Fee to apply</span><b>$0</b></p></div>
<div class="b1">Read full terms</div><div class="b2">Not now</div></div></div>`;
const base=`
#pz{--ink:#12271d;--mut:#4a5b52;--b:#1b5a41;--bd:#134431;--tr:#d3ddd7;--soft:#f0f4f1;--on:#e3f0e9;font-family:"BL Sans",sans-serif;color:var(--ink);background:#fff;-webkit-font-smoothing:antialiased}
#pz *{box-sizing:border-box;margin:0;padding:0}
#pz .g{display:grid;grid-template-columns:50% 50%;min-height:860px}
@media(min-width:1021px){#bl-root .hero{grid-template-columns:50% 50%!important}}
#bl-root{--ink:#1a2b6d!important;--mut:#525b78!important;--b:#2F5BFF!important;--bd:#1f45d6!important;--tr:#d6dae2!important;--soft:#eef1f9!important;--on:#e6ecff!important;font-family:"DM Sans",sans-serif!important}
#bl-root h1,#bl-root .big,#bl-root .rate{letter-spacing:-.04em;font-weight:700}
#bl-root .txt{background:var(--tint)}

#bl-root .card{position:relative;z-index:1;box-shadow:0 34px 70px -24px rgba(26,43,109,.45)}
#bl-root .tiers button[aria-pressed=true]{border-color:var(--b);background:var(--on)}
#bl-root .tiers button{background:#f3f5fb}

#pz .art{position:relative;overflow:hidden}
#pz .stage{position:absolute;left:50%;top:50%;width:820px;height:840px;transform:translate(-50%,-50%) scale(var(--k,1))}
#pz .txt{display:flex;flex-direction:column;justify-content:center;padding:60px 5.2vw}
#pz h1{font-size:clamp(40px,3.95vw,72px);line-height:1.06;letter-spacing:-.035em;font-weight:650;text-wrap:balance}
#pz .s{font-size:clamp(19px,1.25vw,23px);color:var(--mut);margin-top:24px;max-width:30em;line-height:1.5}
#pz .ct{display:flex;gap:28px;align-items:center;margin-top:38px}
#pz .p{background:var(--b);color:#fff;font-size:19px;font-weight:600;padding:18px 30px;border-radius:8px}
#pz .q{font-size:19px;font-weight:600;color:var(--b);text-decoration:underline;text-underline-offset:5px}
#pz .nt{font-size:16px;color:var(--mut);margin-top:40px}
#pz .ph{position:absolute;width:340px;height:690px;border-radius:56px;background:#14211b;padding:12px;box-shadow:inset 0 0 0 2px #33443b}
#pz .ph.l{left:70px;top:60px;transform:rotate(-7deg)}
#pz .ph.r{left:410px;top:110px;transform:rotate(6deg)}
#pz .sc{width:100%;height:100%;border-radius:45px;background:#f7f9f8;padding:22px 22px;overflow:hidden;font-size:15px}
#pz .sb{display:flex;justify-content:space-between;align-items:center;font-size:14px;font-weight:600}#pz .sb i{width:104px;height:30px;border-radius:20px;background:#14211b;margin-right:90px}
#pz .st{display:flex;justify-content:space-between;align-items:baseline;margin:22px 0 14px}#pz .st b{font-size:23px;letter-spacing:-.02em;font-weight:650}#pz .st small{font-size:13px;color:var(--mut)}
#pz .stp p{display:flex;gap:14px;align-items:center;padding:11px 0;font-size:16px;color:#8a978f}
#pz .stp i{width:30px;height:30px;border-radius:50%;border:1.5px solid #c3cfc8;display:grid;place-items:center;font-style:normal;font-size:13px;font-weight:700}
#pz .stp p.d,#pz .stp p.c{color:var(--ink)}#pz .stp p.d i{background:var(--b);border-color:var(--b);color:#fff}#pz .stp p.c{font-weight:650}#pz .stp p.c i{border:2px solid var(--b);color:var(--b)}
#pz .up{background:#fff;border:1.5px dashed var(--b);border-radius:14px;padding:14px 16px;margin-top:12px}#pz .up b{display:block;font-size:15px}#pz .up span{font-size:13px;color:var(--mut)}
#pz .nv{background:var(--b);color:#fff;border-radius:20px;padding:20px}#pz .nv small{font-size:14px;opacity:.85}
#pz .amt{font-size:44px;font-weight:650;letter-spacing:-.03em;margin:2px 0 8px}#pz .bl{display:flex;justify-content:space-between;font-size:13px;opacity:.9}
#pz .rows{background:#fff;border-radius:18px;padding:4px 16px;margin-top:12px}#pz .rows p{display:flex;justify-content:space-between;padding:13px 0;font-size:15px;border-bottom:1px solid #e6ece8}#pz .rows p:last-child{border:0}#pz .rows span{color:var(--mut)}
#pz .b1,#pz .b2{text-align:center;font-weight:650;font-size:16px;padding:15px;border-radius:12px;margin-top:12px}#pz .b1{background:var(--b);color:#fff}#pz .b2{border:1.5px solid var(--tr)}
@media(max-width:1020px){#pz .g{grid-template-columns:1fr;min-height:0}#pz .txt{order:-1;padding:48px 24px 36px}#pz .art{height:118vw}#pz .ct{flex-wrap:wrap}#pz .p{width:100%;text-align:center}}`;
const A=`
/* A: blue-grey phone panel, soft blue tint on the text side */
#pz{--ink:#1a2b6d;--mut:#525b78;--b:#2F5BFF;--bd:#1f45d6;--tr:#d6dae2;font-family:"DM Sans",sans-serif}
#pz h1{color:#1a2b6d;font-weight:700;letter-spacing:-.04em}
#pz .ph{background:#16181c;box-shadow:inset 0 0 0 2px #3a3d44}#pz .sb i{background:#16181c}
#pz .st b,#pz .stp p.d,#pz .stp p.c,#pz .rows b{color:#16202e}#pz .q{color:#1a2b6d;text-decoration:none;border-bottom:1.5px solid #1a2b6d;padding-bottom:3px}
#pz .p{border-radius:10px}
#pz{background:linear-gradient(180deg,#f8f9fd,#eef1f9)}
#bl-root{--tint:linear-gradient(180deg,#eef1f9,#f8f9fd)}
#pz .art{background:linear-gradient(160deg,#f3f5fb,#dfe5f4)}
#pz .ph{filter:drop-shadow(0 46px 46px rgba(26,43,109,.28))}`;
const B=`
/* B: phones on a rounded cobalt card, framed by a soft blue tint */
#pz{--ink:#1a2b6d;--mut:#525b78;--b:#2F5BFF;--bd:#1f45d6;--tr:#d6dae2;font-family:"DM Sans",sans-serif}
#pz h1{color:#1a2b6d;font-weight:700;letter-spacing:-.04em}
#pz .ph{background:#16181c;box-shadow:inset 0 0 0 2px #3a3d44}#pz .sb i{background:#16181c}
#pz .st b,#pz .stp p.d,#pz .stp p.c,#pz .rows b{color:#16202e}#pz .q{color:#1a2b6d;text-decoration:none;border-bottom:1.5px solid #1a2b6d;padding-bottom:3px}
#pz .p{border-radius:10px}
#pz{background:radial-gradient(70% 90% at 80% 30%,#f7f8fd,#e9edf8 60%,#dfe5f4)}
#bl-root{--tint:radial-gradient(70% 90% at 20% 60%,#f7f8fd,#e9edf8 60%,#dfe5f4)}
#pz .art{padding:44px 0 44px 44px}
#pz .art::before{content:"";position:absolute;inset:44px 0 44px 44px;border-radius:28px;background:linear-gradient(155deg,#3d66ff,#2F5BFF 40%,#1a2b6d)}
#pz .art::after{content:"";position:absolute;inset:44px 0 44px 44px;border-radius:28px;background:radial-gradient(55% 45% at 28% 18%,rgba(255,255,255,.22),transparent 70%)}
#pz .stage{z-index:2}
#pz .ph{filter:drop-shadow(0 40px 44px rgba(10,20,60,.42))}
#pz .ph .sc{background:#fff}
@media(max-width:1020px){#pz .art::before,#pz .art::after{inset:0 16px 28px 16px}}
@media(min-width:1021px){#bl-root .side{margin:44px 44px 44px 0;border-radius:28px;overflow:hidden;box-shadow:0 30px 60px -30px rgba(26,43,109,.35)}}
@media(max-width:1020px){#bl-root .side{margin:0 16px 28px;border-radius:24px;overflow:hidden}}`;
const page=(css)=>`<!doctype html><meta charset="utf-8"><meta name=viewport content="width=device-width"><body style="margin:0"><link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap" rel="stylesheet">
${OLD.slice(0,OLD.indexOf('</style>')+8).replace(/#bl-root\{[^}]*\}/,m=>m)}<style>${base}${css}</style>
<section id="pz"><div class="g"><div class="art"><div class="stage">${phones}</div></div><div class="txt"><h1>Five short steps to your loan offer</h1><p class="s">Tell us about your loan, yourself and your income, upload your ID, then check everything before you send.</p><div class="ct"><span class="p">Apply now</span><span class="q">What you need</span></div><p class="nt">Applying is free. We never ask for your recovery phrase.</p></div></div></section>
${OLD.slice(OLD.indexOf('</style>')+8)}
<script>(function(){var a=document.querySelector('#pz .art'),s=document.querySelector('#pz .stage');var cs=getComputedStyle(a);var w=a.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight)-40,h=a.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom)-40;s.style.setProperty('--k',Math.min(w/820,h/840,1))})()</script>`;
(async()=>{const b=await chromium.launch();
for(const [n,css] of [['A',A],['B',B]]){
 for(const [w,h,d] of [[1440,900,'desktop'],[390,844,'mobile']]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});
 await p.route('http://localhost/**',r=>r.fulfill({contentType:'text/html',body:page(css)}));await p.goto('http://localhost/');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 await p.screenshot({fullPage:true,path:`/home/user/Swingers-Style-Where-Boldness-Meets-Timeless-Charm/clients/paycryptify/hero-options/hero5-B2-${n}-${d}.png`});await p.close()}}
await b.close()})();
