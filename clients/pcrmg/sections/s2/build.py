# Generates three Section 2 designs + Elementor txt exports.
import pathlib
OUT = pathlib.Path(__file__).parent
VIDEO = "https://pcrmg.llc/wp-content/uploads/2026/12/Untitled-design-9.mp4"

FORM = """
<form class="P-form" data-email="info@pcrmg.llc" novalidate>
  <div class="P-formhead"><h3>Submit a case</h3><span class="P-free">Free review</span></div>
  <div class="P-row">
    <div class="P-f"><label for="P-name">Name</label><input id="P-name" name="name" autocomplete="name" required><p class="P-err" id="P-name-e"></p></div>
    <div class="P-f"><label for="P-email">Email</label><input id="P-email" name="email" type="email" autocomplete="email" required><p class="P-err" id="P-email-e"></p></div>
  </div>
  <div class="P-row">
    <div class="P-f"><label for="P-phone">Phone</label><input id="P-phone" name="phone" type="tel" autocomplete="tel" required><p class="P-err" id="P-phone-e"></p></div>
    <div class="P-f"><label for="P-amt">Amount lost (USD)</label><div class="P-money"><input id="P-amt" name="amount" inputmode="decimal" placeholder="25,000"></div><p class="P-err" id="P-amt-e"></p></div>
  </div>
  <div class="P-f"><label for="P-msg">Message</label><textarea id="P-msg" name="message" placeholder="What happened, when, and which coin or platform." required></textarea><p class="P-err" id="P-msg-e"></p></div>
  <button class="P-send" type="submit"><span>Send case</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11.5 21 3l-8.5 18-2.2-7.3z"/></svg></button>
  <p class="P-status" role="status" aria-live="polite"></p>
</form>"""

VIDEO_HTML = """<video preload="metadata" playsinline src="%s"></video>
<button class="P-play" type="button" aria-label="Play video"><span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5 19.5 12 7 19.5z"/></svg></span></button>""" % VIDEO

BASE_CSS = """
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P{position:relative;overflow:hidden;isolation:isolate;padding:clamp(72px,9vw,128px) clamp(20px,4vw,56px)}
.P-in{position:relative;max-width:1360px;margin:0 auto}
.P-grid{display:grid!important;grid-template-columns:minmax(0,1.62fr) minmax(0,1fr);gap:clamp(24px,3vw,44px);align-items:center}
.P-vid{position:relative;width:100%!important;max-width:none!important;aspect-ratio:16/9;margin:0!important}
.P-vid video{position:absolute;inset:0;display:block;width:100%!important;height:100%!important;max-width:none!important;object-fit:cover;background:#000}
.P-play{position:absolute;inset:0;z-index:3;display:grid;place-items:center;border:0;padding:0;background:transparent;cursor:pointer;transition:opacity .3s ease-out}
.P-play:focus-visible{outline:3px solid currentColor;outline-offset:-8px}
.P-vid.is-playing .P-play,.P-vid.is-playing .P-over{opacity:0;pointer-events:none}
.P-row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.P-f{display:flex;flex-direction:column;gap:6px;margin-bottom:12px;min-width:0}
.P-f label{font-size:13.5px;font-weight:500}
.P-f input,.P-f textarea{width:100%;min-height:46px;padding:10px 13px;font:15px/1.4 inherit;font-family:inherit;border-radius:8px;transition:border-color .15s ease-out,box-shadow .15s ease-out}
.P-f textarea{min-height:88px;height:88px;resize:vertical}
.P-money{position:relative}.P-money input{padding-left:28px}
.P-money::before{content:"$";position:absolute;left:13px;top:50%;transform:translateY(-50%);opacity:.6}
.P-err{margin:0;font-size:12.5px}.P-err:empty{display:none}
.P-formhead{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:16px}
.P-formhead h3{margin:0;font-size:22px;font-weight:600;letter-spacing:-.01em}
.P-free{font-size:12.5px;font-weight:600;padding:5px 10px;border-radius:999px}
.P-send{position:relative;overflow:hidden;width:100%;min-height:50px;display:flex;align-items:center;justify-content:center;gap:10px;border:0;border-radius:8px;font:600 16px inherit;font-family:inherit;cursor:pointer;transition:background-color .2s ease-out,transform .15s ease-out}
.P-send svg{width:17px;height:17px;fill:currentColor;transition:transform .25s ease-out}
.P-send:hover svg{transform:translate(3px,-3px)}.P-send:active{transform:scale(.99)}
.P-send:focus-visible{outline:3px solid currentColor;outline-offset:3px}
.P-status{margin:10px 0 0;font-size:14px;font-weight:500}.P-status:empty{display:none}
.P-safe{margin:14px 2px 0;font-size:13px;line-height:1.5;display:flex;gap:8px;align-items:flex-start}
.P-safe svg{flex:none;width:16px;height:16px;margin-top:1px}
.P [data-rv]{opacity:0;transform:translateY(18px);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1)}
.P.in-view [data-rv]{opacity:1;transform:none}
@media (max-width:980px){.P-grid{grid-template-columns:1fr}}
@media (max-width:520px){.P-row{grid-template-columns:1fr;gap:0}}
@media (prefers-reduced-motion:reduce){.P *{animation:none!important;transition:none!important}.P [data-rv]{opacity:1;transform:none}}
"""

BASE_JS = """
(() => {
  const root = document.querySelector('.P'); if (!root) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  root.querySelectorAll('[data-rv]').forEach((el, i) => el.style.transitionDelay = (el.dataset.rv || i * 80) + 'ms');
  new IntersectionObserver((es, io) => es.forEach(e => { if (e.isIntersecting){ root.classList.add('in-view'); io.disconnect(); startCounts(); } }), { threshold:.18 }).observe(root);
  // video
  const box = root.querySelector('.P-vid'), vid = box.querySelector('video');
  box.querySelector('.P-play').addEventListener('click', () => { vid.controls = true; vid.play(); box.classList.add('is-playing'); vid.focus(); });
  // counters: only numeric data-count values animate; "##" placeholders stay as typed
  function startCounts(){
    const nums = [...root.querySelectorAll('[data-count]')].filter(b => /^\\d+$/.test(b.dataset.count));
    const fin = b => Number(b.dataset.count).toLocaleString('en-US') + (b.dataset.suffix || '');
    if (reduce){ nums.forEach(b => b.textContent = fin(b)); return; }
    const t0 = performance.now(); const tick = t => { const k = Math.min(1, (t - t0) / 1600), e = 1 - Math.pow(1 - k, 3);
      nums.forEach(b => b.textContent = k === 1 ? fin(b) : Math.round(b.dataset.count * e).toLocaleString('en-US')); if (k < 1) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  }
  // form
  const f = root.querySelector('.P-form'), status = f.querySelector('.P-status');
  const rules = {
    name: v => v.trim() ? '' : 'Enter your name.',
    email: v => /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v.trim()) ? '' : 'Enter an email like name@example.com.',
    phone: v => v.replace(/\\D/g, '').length >= 7 ? '' : 'Enter a phone number we can call.',
    amount: v => !v.trim() || /^[\\d,]+(\\.\\d{1,2})?$/.test(v.trim()) ? '' : 'Numbers only, for example 25,000.',
    message: v => v.trim().length >= 10 ? '' : 'Tell us briefly what happened.'
  };
  const check = el => { const m = rules[el.name](el.value), e = document.getElementById(el.id + '-e');
    e.textContent = m; el.setAttribute('aria-invalid', m ? 'true' : 'false'); m ? el.setAttribute('aria-describedby', e.id) : el.removeAttribute('aria-describedby'); return !m; };
  const fields = [...f.elements].filter(el => rules[el.name]);
  fields.forEach(el => el.addEventListener('blur', () => el.value && check(el)));
  f.addEventListener('submit', ev => {
    ev.preventDefault(); status.textContent = ''; status.className = 'P-status';
    const bad = fields.filter(el => !check(el)); if (bad.length){ bad[0].focus(); return; }
    const d = Object.fromEntries(new FormData(f));
    const body = `Name: ${d.name}\\nEmail: ${d.email}\\nPhone: ${d.phone}\\nAmount lost: $${d.amount || 'not given'}\\n\\n${d.message}`;
    location.href = `mailto:${f.dataset.email}?subject=${encodeURIComponent('New case: ' + d.name)}&body=${encodeURIComponent(body)}`;
    status.textContent = 'Your email app is opening with the case details. Press send there to submit.'; status.classList.add('ok');
  });
})();
"""

SHIELD = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/></svg>'
SAFE = '<p class="P-safe">' + SHIELD + '<span>We never ask for seed phrases or passwords, and never charge an upfront "recovery fee".</span></p>'

def page(name, title, fonts, css, html, js=''):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<style>{BASE_CSS}{css}</style>
{html}
<script>{BASE_JS}{js}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    P = name
    block = block.replace('.P-', f'.{P}-').replace('"P-', f'"{P}-').replace("'P-", f"'{P}-").replace(' P-', f' {P}-').replace("'.P'", f"'.{P}'").replace('.P ', f'.{P} ').replace('.P{', f'.{P}{{').replace('.P.', f'.{P}.').replace('class="P"', f'class="{P}"').replace('#P-', f'#{P}-').replace('keyframes P-', f'keyframes {P}-').replace('animation:P-', f'animation:{P}-')
    (OUT / f'{name}.html').write_text(f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{title}</title>\n</head>\n<body style="margin:0">\n{block}\n</body>\n</html>\n')
    (OUT / f'{name}-elementor.txt').write_text(block + '\n')

# ---------------------------------------------------------------- A: Forensic HUD (dark, matches hero)
A_CSS = """
.P{--bg:#0F1216;--txt:#F2EEE6;--mute:#A9A49A;--line:#2A2F36;--g:#5BD68A;--g2:#7BE3A2;--r:#FF5A4E;--a:#F2A93B;--c:#34C3B0;
  background:var(--bg);color:var(--txt);font-family:"Inter Tight",system-ui,sans-serif}
.P-net{position:absolute;inset:0;z-index:-1;width:100%;height:100%;opacity:.55}
.P-glow{position:absolute;z-index:-1;width:900px;height:900px;left:-200px;top:10%;border-radius:50%;background:radial-gradient(closest-side,rgba(91,214,138,.10),transparent);pointer-events:none}
.P-head{display:grid;grid-template-columns:auto 1fr;gap:28px 56px;align-items:end;margin-bottom:clamp(36px,4.5vw,60px)}
.P-kicker{grid-column:1/-1;display:flex;align-items:center;gap:10px;font:500 13px "JetBrains Mono",monospace;color:var(--g)}
.P-kicker i{width:8px;height:8px;border-radius:50%;background:var(--g);box-shadow:0 0 0 0 rgba(91,214,138,.6);animation:P-ping 2s infinite}
@keyframes P-ping{70%{box-shadow:0 0 0 10px rgba(91,214,138,0)}100%{box-shadow:0 0 0 0 rgba(91,214,138,0)}}
.P h2{margin:0;font-weight:600;font-size:clamp(40px,5.4vw,84px);line-height:.95;letter-spacing:-.04em}
.P h2 .w{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em}
.P h2 .w>span{display:inline-block;transform:translateY(105%);transition:transform .9s cubic-bezier(.2,.75,.15,1)}
.P.in-view h2 .w>span{transform:none}
.P h2 .hl{background:linear-gradient(90deg,var(--g) 0%,var(--c) 30%,var(--txt) 55%,var(--txt) 100%);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:P-sweep 6s ease-in-out infinite alternate}
@keyframes P-sweep{from{background-position:100% 0}to{background-position:0 0}}
.P-lede{margin:0 0 6px;max-width:30em;font-size:18px;line-height:1.6;color:var(--mute)}
/* video HUD */
.P-vid{border-radius:6px;background:#000;box-shadow:0 40px 80px -30px rgba(0,0,0,.8),0 0 0 1px var(--line)}
.P-vid video{border-radius:6px}
.P-br{position:absolute;z-index:4;width:28px;height:28px;border:2px solid var(--g);pointer-events:none}
.P-br.tl{left:-10px;top:-10px;border-right:0;border-bottom:0}.P-br.tr{right:-10px;top:-10px;border-left:0;border-bottom:0}
.P-br.bl{left:-10px;bottom:-10px;border-right:0;border-top:0}.P-br.brr{right:-10px;bottom:-10px;border-left:0;border-top:0}
.P-over{position:absolute;inset:0;z-index:2;border-radius:6px;overflow:hidden;pointer-events:none;transition:opacity .3s;background:linear-gradient(0deg,rgba(15,18,22,.75) 0%,rgba(15,18,22,0) 45%)}
.P-scan{position:absolute;left:0;right:0;height:120px;top:-120px;background:linear-gradient(180deg,transparent,rgba(91,214,138,.16) 85%,rgba(91,214,138,.55) 100%);animation:P-scan 3.6s cubic-bezier(.5,0,.5,1) infinite}
@keyframes P-scan{to{top:100%}}
.P-tag{position:absolute;left:18px;top:16px;display:flex;align-items:center;gap:8px;padding:6px 10px;border-radius:6px;background:rgba(15,18,22,.72);backdrop-filter:blur(6px);font:500 12px "JetBrains Mono",monospace;color:var(--txt)}
.P-tag i{width:7px;height:7px;border-radius:50%;background:var(--r);animation:P-blink 1.2s steps(2) infinite}
@keyframes P-blink{50%{opacity:.2}}
.P-cap{position:absolute;left:22px;bottom:18px;right:22px;display:flex;justify-content:space-between;align-items:end;font:500 12.5px "JetBrains Mono",monospace;color:#DAD5CB}
.P-cap b{display:block;font:600 20px "Inter Tight",sans-serif;color:#fff;margin-bottom:4px}
.P-play span{width:92px;height:92px;border-radius:50%;display:grid;place-items:center;background:var(--g);color:#05200F;box-shadow:0 0 0 12px rgba(91,214,138,.16),0 0 0 26px rgba(91,214,138,.07);transition:transform .25s cubic-bezier(.3,.7,.2,1.4)}
.P-play svg{width:32px;height:32px;margin-left:5px;fill:currentColor}
.P-play:hover span{transform:scale(1.08)}
.P-hash{position:relative;margin-top:16px;overflow:hidden;font:500 12px "JetBrains Mono",monospace;color:#6F7680;white-space:nowrap;mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.P-hash div{display:inline-block;animation:P-tick 38s linear infinite}
.P-hash em{font-style:normal;color:var(--g);margin:0 6px}
@keyframes P-tick{to{transform:translateX(-50%)}}
/* form */
.P-card{position:relative;padding:1.5px;border-radius:14px;background:conic-gradient(from var(--ang,0deg),var(--line) 0 70%,var(--g) 82%,var(--c) 88%,var(--line) 96%);animation:P-spin 6s linear infinite}
@property --ang{syntax:'<angle>';inherits:false;initial-value:0deg}
@keyframes P-spin{to{--ang:360deg}}
.P-form{border-radius:13px;background:#14181D;padding:24px 24px 22px}
.P-free{color:var(--g);background:rgba(91,214,138,.12)}
.P-f label{color:#DAD5CB}
.P-f input,.P-f textarea{color:var(--txt);background:#1B1F25;border:1.5px solid #3A3F47}
.P-f input::placeholder,.P-f textarea::placeholder{color:#7E7A72}
.P-f input:hover,.P-f textarea:hover{border-color:#5A6068}
.P-f input:focus-visible,.P-f textarea:focus-visible{outline:none;border-color:var(--g);box-shadow:0 0 0 3px rgba(91,214,138,.22)}
.P-f [aria-invalid="true"]{border-color:var(--r)}.P-err{color:#FF8A7A}
.P-send{color:#05200F;background:var(--g)}.P-send:hover{background:var(--g2)}
.P-send::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.45) 50%,transparent 70%);transform:translateX(-100%);animation:P-shine 3.5s ease-in-out infinite 1s}
@keyframes P-shine{40%,100%{transform:translateX(100%)}}
.P-status.ok{color:var(--g)}
.P-safe{color:var(--mute)}.P-safe svg{color:var(--g)}
/* infographic */
.P-stats{margin:clamp(56px,6vw,88px) 0 0;display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--line);border-radius:14px;background:rgba(20,24,29,.6)}
.P-st{position:relative;padding:28px 28px 26px;display:grid;grid-template-columns:1fr auto;gap:4px 16px;align-items:center}
.P-st+.P-st{border-left:1px solid var(--line)}
.P-st b{font-weight:600;font-size:clamp(38px,3.6vw,54px);line-height:1;letter-spacing:-.035em;font-variant-numeric:tabular-nums}
.P-st span{grid-column:1/-1;font-size:14.5px;color:var(--mute);margin-top:8px}
.P-st svg{grid-row:1;grid-column:2;width:64px;height:64px;overflow:visible}
.P-ring{fill:none;stroke-width:5;stroke-linecap:round}
.P-ring.bg{stroke:#262B32}.P-ring.fg{stroke-dasharray:176;stroke-dashoffset:176;transition:stroke-dashoffset 1.8s cubic-bezier(.2,.7,.2,1) .4s;transform:rotate(-90deg);transform-origin:center}
.P.in-view .P-ring.fg{stroke-dashoffset:var(--to)}
.P-spark{fill:none;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:200;stroke-dashoffset:200;transition:stroke-dashoffset 2s ease-out .5s}
.P.in-view .P-spark{stroke-dashoffset:0}
.P-tl{grid-column:1/-1;position:relative;height:6px;margin-top:14px;border-radius:3px;background:#262B32}
.P-tl i{position:absolute;inset:0;border-radius:3px;background:linear-gradient(90deg,var(--c),var(--g));transform-origin:left;transform:scaleX(0);transition:transform 1.8s cubic-bezier(.2,.7,.2,1) .5s}
.P.in-view .P-tl i{transform:scaleX(1)}
.P-tl small{position:absolute;top:12px;font:500 11.5px "JetBrains Mono",monospace;color:#7E7A72}
@media (max-width:980px){.P-head{grid-template-columns:1fr}.P-stats{grid-template-columns:1fr 1fr}.P-st:nth-child(3){border-left:0}.P-st:nth-child(n+3){border-top:1px solid var(--line)}}
"""
def words(t, hl=()):
    return ' '.join(f'<span class="w"><span style="transition-delay:{i*70}ms"{" class=\"hl\"" if w in hl else ""}>{w}</span></span>' for i, w in enumerate(t.split()))
A_HTML = f"""
<section class="P" id="contact" aria-labelledby="P-title">
 <canvas class="P-net" aria-hidden="true"></canvas><div class="P-glow" aria-hidden="true"></div>
 <div class="P-in">
  <header class="P-head">
    <p class="P-kicker" data-rv="0"><i></i>Free case review by licensed investigators</p>
    <h2 id="P-title">{words('Tell us what happened.', ('happened.',))}</h2>
    <p class="P-lede" data-rv="300">Watch how a trace works, then send your case. Frank Henry's team reviews every submission personally.</p>
  </header>
  <div class="P-grid">
   <div data-rv="200">
    <div class="P-vid">
      <i class="P-br tl"></i><i class="P-br tr"></i><i class="P-br bl"></i><i class="P-br brr"></i>
      {VIDEO_HTML}
      <div class="P-over" aria-hidden="true"><div class="P-scan"></div>
        <span class="P-tag"><i></i>Case briefing</span>
        <div class="P-cap"><div><b>How we trace stolen crypto</b>Frank Henry, principal investigator</div><span>3:15</span></div></div>
    </div>
    <div class="P-hash" aria-hidden="true"><div>TX 0x9b4e…02de <em>→</em> 0x77a1…e4f1 <em>→</em> mixer <em>→</em> bridge ETH/TRON <em>→</em> TQ8v…n41k <em>→</em> exchange deposit &nbsp;&nbsp;&nbsp; TX 3f1c…a9b0 <em>→</em> bc1q…7f3a <em>→</em> 0x21c0…9b07 <em>→</em> peel chain x4 <em>→</em> OTC wallet &nbsp;&nbsp;&nbsp; TX 0x9b4e…02de <em>→</em> 0x77a1…e4f1 <em>→</em> mixer <em>→</em> bridge ETH/TRON <em>→</em> TQ8v…n41k <em>→</em> exchange deposit &nbsp;&nbsp;&nbsp; TX 3f1c…a9b0 <em>→</em> bc1q…7f3a <em>→</em> 0x21c0…9b07 <em>→</em> peel chain x4 <em>→</em> OTC wallet &nbsp;&nbsp;&nbsp;</div></div>
   </div>
   <div data-rv="350"><div class="P-card">{FORM}</div>{SAFE}</div>
  </div>
  <!-- EDIT: replace ## with real, verifiable numbers (data-count too) -->
  <div class="P-stats" data-rv="500">
    <div class="P-st"><b data-count="##" data-suffix="+">##</b>
      <svg viewBox="0 0 64 64" aria-hidden="true"><polyline class="P-spark" stroke="#5BD68A" points="2,54 12,46 22,49 32,34 42,37 52,20 62,8"/><circle cx="62" cy="8" r="4" fill="#5BD68A"/></svg>
      <span>Cases traced</span></div>
    <div class="P-st"><b data-count="##">##</b>
      <svg viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="#34C3B0" stroke-width="2"><circle cx="32" cy="32" r="28"/><ellipse cx="32" cy="32" rx="12" ry="28"/><path d="M4 32h56M8 18h48M8 46h48"/></svg>
      <span>Countries served</span></div>
    <div class="P-st"><b>A+</b>
      <svg viewBox="0 0 64 64" aria-hidden="true"><circle class="P-ring bg" cx="32" cy="32" r="28"/><circle class="P-ring fg" cx="32" cy="32" r="28" stroke="#F2A93B" style="--to:0"/></svg>
      <span>BBB rating, accredited since 2019</span></div>
    <div class="P-st"><b>2019</b><div class="P-tl"><i></i></div>
      <span style="margin-top:22px">State-licensed, CA BSIS #188693</span></div>
  </div>
 </div>
</section>"""
A_JS = """
(() => {
  const root = document.querySelector('.P'), cv = root.querySelector('.P-net'), ctx = cv.getContext('2d');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let W, H, pts = [];
  const size = () => { const r = devicePixelRatio > 1 ? 2 : 1; W = root.clientWidth; H = root.clientHeight; cv.width = W*r; cv.height = H*r; ctx.setTransform(r,0,0,r,0,0);
    pts = Array.from({length: Math.round(W*H/26000)}, () => ({ x:Math.random()*W, y:Math.random()*H, vx:(Math.random()-.5)*.18, vy:(Math.random()-.5)*.18, g:Math.random()<.08 })); };
  size(); addEventListener('resize', size);
  let on = true; new IntersectionObserver(e => on = e[0].isIntersecting).observe(root);
  const draw = () => { if (on || reduce){ ctx.clearRect(0,0,W,H);
    for (const p of pts){ if (!reduce){ p.x += p.vx; p.y += p.vy; if (p.x<0||p.x>W) p.vx*=-1; if (p.y<0||p.y>H) p.vy*=-1; } }
    for (let i=0;i<pts.length;i++) for (let j=i+1;j<pts.length;j++){ const a=pts[i],b=pts[j],d=Math.hypot(a.x-b.x,a.y-b.y); if (d<140){ ctx.strokeStyle=`rgba(${a.g&&b.g?'91,214,138':'120,128,138'},${(1-d/140)*.35})`; ctx.lineWidth=1; ctx.beginPath(); ctx.moveTo(a.x,a.y); ctx.lineTo(b.x,b.y); ctx.stroke(); } }
    for (const p of pts){ ctx.fillStyle = p.g ? '#5BD68A' : '#4A5058'; ctx.beginPath(); ctx.arc(p.x,p.y,p.g?2.4:1.6,0,7); ctx.fill(); } }
    if (!reduce) requestAnimationFrame(draw); };
  draw();
})();
"""
page('sa', 'Section 2 A: Forensic', 'family=Inter+Tight:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500', A_CSS, A_HTML, A_JS)

# ---------------------------------------------------------------- B: Evidence (light, kinetic chain marquee + process infographic)
B_CSS = """
.P{--bg:#EDF0F4;--ink:#0E1B2C;--mute:#55627A;--line:#CDD5E0;--r:#D2332A;--r2:#B92A22;--card:#fff;
  background:var(--bg);color:var(--ink);font-family:"Manrope",system-ui,sans-serif}
.P-marq{position:absolute;left:0;right:0;top:clamp(30px,4vw,60px);z-index:-1;overflow:hidden;white-space:nowrap;pointer-events:none}
.P-marq div{display:inline-block;font:800 clamp(90px,13vw,200px)/1 "Manrope",sans-serif;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:1.5px #D5DCE6;opacity:.8;animation:P-mq 60s linear infinite}
.P-marq span{margin-right:.35em}.P-marq span.on{-webkit-text-stroke:1.5px rgba(210,51,42,.2)}
@keyframes P-mq{to{transform:translateX(-50%)}}
.P-head{text-align:center;max-width:860px;margin:0 auto clamp(28px,3vw,40px)}
.P h2{margin:0;font-weight:800;font-size:clamp(40px,5.2vw,80px);line-height:.98;letter-spacing:-.045em;text-wrap:balance}
.P h2 em{font-style:normal;color:var(--r);position:relative;white-space:nowrap}
.P h2 em::after{content:"";position:absolute;left:0;right:0;bottom:.04em;height:.1em;background:var(--r);transform:scaleX(0);transform-origin:left;transition:transform 1s cubic-bezier(.2,.7,.2,1) .7s}
.P.in-view h2 em::after{transform:scaleX(1)}
.P-lede{margin:18px auto 0;max-width:34em;font-size:18px;line-height:1.6;color:var(--mute)}
/* process infographic */
.P-steps{position:relative;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:0 auto clamp(40px,4.5vw,64px);max-width:1100px;padding:0;list-style:none;counter-reset:s}
.P-steps::before,.P-steps::after{content:"";position:absolute;left:12.5%;right:12.5%;top:21px;height:2px;background:var(--line)}
.P-steps::after{background:var(--r);transform:scaleX(0);transform-origin:left;transition:transform 2.4s cubic-bezier(.4,0,.2,1) .6s}
.P.in-view .P-steps::after{transform:scaleX(1)}
.P-steps li{position:relative;text-align:center;font-size:14.5px;font-weight:600}
.P-steps li small{display:block;margin-top:4px;font-weight:500;font-size:13px;color:var(--mute)}
.P-steps i{position:relative;z-index:1;display:grid;place-items:center;width:44px;height:44px;margin:0 auto 12px;border-radius:50%;background:var(--card);border:2px solid var(--line);color:var(--mute);transition:all .4s ease-out}
.P-steps i svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P.in-view .P-steps i{border-color:var(--r);color:#fff;background:var(--r)}
.P.in-view .P-steps li:nth-child(1) i{transition-delay:.6s}.P.in-view .P-steps li:nth-child(2) i{transition-delay:1.3s}.P.in-view .P-steps li:nth-child(3) i{transition-delay:2.1s}.P.in-view .P-steps li:nth-child(4) i{transition-delay:2.9s}
/* video */
.P-vid{border-radius:18px;background:#000;box-shadow:0 30px 60px -24px rgba(14,27,44,.45),0 0 0 8px #fff}
.P-vid video{border-radius:18px}
.P-over{position:absolute;inset:0;z-index:2;border-radius:18px;overflow:hidden;pointer-events:none;transition:opacity .3s;background:linear-gradient(0deg,rgba(14,27,44,.7),rgba(14,27,44,0) 50%)}
.P-cap{position:absolute;left:24px;bottom:20px;color:#fff;font-size:14px;font-weight:500}
.P-cap b{display:block;font-size:22px;font-weight:700;letter-spacing:-.01em}
.P-chip{position:absolute;right:20px;top:18px;padding:7px 12px;border-radius:999px;background:#fff;color:var(--ink);font:600 13px "Roboto Mono",monospace}
.P-play span{position:relative;width:96px;height:96px;border-radius:50%;display:grid;place-items:center;background:var(--r);color:#fff;transition:transform .25s cubic-bezier(.3,.7,.2,1.4)}
.P-play span::before,.P-play span::after{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid #fff;animation:P-wave 2.4s ease-out infinite}
.P-play span::after{animation-delay:1.2s}
@keyframes P-wave{from{transform:scale(1);opacity:.8}to{transform:scale(1.8);opacity:0}}
.P-play svg{width:34px;height:34px;margin-left:6px;fill:currentColor}
.P-play:hover span{transform:scale(1.07)}
/* form */
.P-form{position:relative;background:var(--card);border-radius:18px;padding:24px 24px 22px;box-shadow:0 30px 60px -30px rgba(14,27,44,.35);border-top:4px solid var(--r)}
.P-free{color:var(--r);background:#FBE9E7}
.P-f label{color:var(--ink)}
.P-f input,.P-f textarea{color:var(--ink);background:#F5F7FA;border:1.5px solid #C3CCD8}
.P-f input::placeholder,.P-f textarea::placeholder{color:#8794A8}
.P-f input:hover,.P-f textarea:hover{border-color:#8E9BB0}
.P-f input:focus-visible,.P-f textarea:focus-visible{outline:none;border-color:var(--ink);box-shadow:0 0 0 3px rgba(14,27,44,.14);background:#fff}
.P-f [aria-invalid="true"]{border-color:var(--r)}.P-err{color:var(--r2)}
.P-send{color:#fff;background:var(--r)}.P-send:hover{background:var(--r2)}
.P-status.ok{color:#1D7A44}
.P-safe{color:var(--mute)}.P-safe svg{color:var(--r)}
/* stats bars */
.P-stats{margin:clamp(56px,6vw,88px) 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(20px,3vw,48px)}
.P-st b{display:block;font-weight:800;font-size:clamp(44px,4.4vw,68px);line-height:1;letter-spacing:-.05em;font-variant-numeric:tabular-nums}
.P-st span{display:block;margin-top:10px;font-size:15px;font-weight:500;color:var(--mute)}
.P-bar{height:4px;margin-top:18px;background:var(--line);border-radius:2px;overflow:hidden}
.P-bar i{display:block;height:100%;width:var(--w);background:var(--ink);transform:scaleX(0);transform-origin:left;transition:transform 1.6s cubic-bezier(.2,.7,.2,1) .4s}
.P-st:nth-child(1) .P-bar i{background:var(--r)}
.P.in-view .P-bar i{transform:scaleX(1)}
@media (max-width:980px){.P-steps{grid-template-columns:1fr 1fr;row-gap:28px}.P-steps::before,.P-steps::after{display:none}.P-stats{grid-template-columns:1fr 1fr}}
"""
ic = lambda d: f'<svg viewBox="0 0 24 24">{d}</svg>'
B_HTML = f"""
<section class="P" id="contact" aria-labelledby="P-title">
 <div class="P-marq" aria-hidden="true"><div><span>BITCOIN</span><span class="on">ETHEREUM</span><span>USDT</span><span>TRON</span><span class="on">SOLANA</span><span>BNB</span><span>BITCOIN</span><span class="on">ETHEREUM</span><span>USDT</span><span>TRON</span><span class="on">SOLANA</span><span>BNB</span></div></div>
 <div class="P-in">
  <header class="P-head">
    <h2 id="P-title" data-rv="0">Every transfer leaves a trail. <em>Show us yours.</em></h2>
    <p class="P-lede" data-rv="150">Watch the briefing, then send your case. We reply with a clear next step, not a sales pitch.</p>
  </header>
  <ol class="P-steps" data-rv="250">
    <li><i>{ic('<path d="M4 4h16v12H8l-4 4z"/>')}</i>Send your case<small>Takes 2 minutes</small></li>
    <li><i>{ic('<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>')}</i>We trace on-chain<small>Wallets, mixers, bridges</small></li>
    <li><i>{ic('<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>')}</i>Written report<small>Evidence you can use</small></li>
    <li><i>{ic('<path d="M3 21h18M5 21V10M19 21V10M9 21v-7M15 21v-7M2 10l10-6 10 6"/>')}</i>Hand-off<small>Police, attorney, exchange</small></li>
  </ol>
  <div class="P-grid">
    <div class="P-vid" data-rv="300">{VIDEO_HTML}
      <div class="P-over" aria-hidden="true"><span class="P-chip">3:15</span><div class="P-cap"><b>How we trace stolen crypto</b>Frank Henry, principal investigator</div></div></div>
    <div data-rv="450">{FORM}{SAFE}</div>
  </div>
  <!-- EDIT: replace ## with real, verifiable numbers (data-count too) -->
  <div class="P-stats" data-rv="500">
    <div class="P-st"><b data-count="##" data-suffix="+">##</b><span>Cases traced</span><div class="P-bar"><i style="--w:86%"></i></div></div>
    <div class="P-st"><b data-count="##">##</b><span>Countries served</span><div class="P-bar"><i style="--w:64%"></i></div></div>
    <div class="P-st"><b>A+</b><span>BBB rating since 2019</span><div class="P-bar"><i style="--w:100%"></i></div></div>
    <div class="P-st"><b>0</b><span>BBB complaints in 3 years</span><div class="P-bar"><i style="--w:100%"></i></div></div>
  </div>
 </div>
</section>"""
page('sb', 'Section 2 B: Evidence', 'family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500;600', B_CSS, B_HTML)

# ---------------------------------------------------------------- C: Signal (deep navy, chain-linked stat blocks, color-wave type)
C_CSS = """
.P{--bg:#07101D;--txt:#EAF1F8;--mute:#93A4BC;--line:#1C2B42;--t:#34C3B0;--t2:#5ED8C7;--a:#F2A93B;--v:#7FB2FF;
  background:radial-gradient(1200px 600px at 80% 0%,#0E2238 0%,transparent 60%),var(--bg);color:var(--txt);font-family:"Sora",system-ui,sans-serif}
.P-grid-bg{position:absolute;inset:0;z-index:-1;background-image:linear-gradient(rgba(127,178,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(127,178,255,.06) 1px,transparent 1px);background-size:56px 56px;mask-image:radial-gradient(ellipse at 50% 30%,#000 20%,transparent 75%)}
.P-head{display:flex;justify-content:space-between;align-items:flex-end;gap:40px;margin-bottom:clamp(36px,4vw,56px)}
.P h2{margin:0;font-weight:600;font-size:clamp(40px,5vw,76px);line-height:1;letter-spacing:-.04em;max-width:11ch}
.P h2 .c{display:inline-block;animation:P-wavec 5s ease-in-out infinite;animation-delay:calc(var(--i)*70ms)}
@keyframes P-wavec{0%,60%,100%{color:var(--txt);transform:none}20%{color:var(--t2);transform:translateY(-.06em)}35%{color:var(--a)}}
.P-lede{margin:0;max-width:26em;font-size:17.5px;line-height:1.6;color:var(--mute)}
.P-lede a{color:var(--t2);font-weight:600;text-underline-offset:3px}
/* video */
.P-vid{border-radius:16px;padding:0;background:#000}
.P-vid::before{content:"";position:absolute;inset:-2px;z-index:-1;border-radius:18px;background:linear-gradient(120deg,var(--t),transparent 30%,transparent 70%,var(--v));filter:blur(.5px)}
.P-vid video{border-radius:16px}
.P-over{position:absolute;inset:0;z-index:2;border-radius:16px;overflow:hidden;pointer-events:none;transition:opacity .3s;background:linear-gradient(0deg,rgba(7,16,29,.8),rgba(7,16,29,0) 55%)}
.P-blocks{position:absolute;left:22px;right:22px;bottom:70px;display:flex;gap:8px;align-items:center}
.P-blocks i{flex:1;height:8px;border-radius:2px;background:rgba(234,241,248,.18);animation:P-blk 3s ease-in-out infinite;animation-delay:calc(var(--i)*.15s)}
@keyframes P-blk{0%,100%{background:rgba(234,241,248,.18)}30%{background:var(--t)}}
.P-cap{position:absolute;left:22px;right:22px;bottom:20px;display:flex;justify-content:space-between;align-items:end;font-size:13.5px;color:#C7D3E3}
.P-cap b{display:block;font-size:20px;font-weight:600;color:#fff;margin-bottom:3px}
.P-cap span{font:500 13px "IBM Plex Mono",monospace}
.P-play span{width:88px;height:88px;border-radius:24px;display:grid;place-items:center;color:#04231F;background:var(--t);transform:rotate(45deg);box-shadow:0 0 40px rgba(52,195,176,.55);transition:transform .3s cubic-bezier(.3,.7,.2,1.4),border-radius .3s}
.P-play svg{width:32px;height:32px;margin-left:5px;fill:currentColor;transform:rotate(-45deg)}
.P-play:hover span{transform:rotate(45deg) scale(1.08);border-radius:50%}
/* form */
.P-form{position:relative;border-radius:16px;padding:24px 24px 22px;background:linear-gradient(180deg,rgba(18,34,56,.85),rgba(12,24,40,.85));border:1px solid #23395A;backdrop-filter:blur(10px)}
.P-form::before{content:"";position:absolute;left:24px;right:24px;top:-1px;height:2px;background:linear-gradient(90deg,transparent,var(--t),transparent);animation:P-run 3s linear infinite;background-size:50% 100%;background-repeat:no-repeat}
@keyframes P-run{from{background-position:-100% 0}to{background-position:200% 0}}
.P-free{color:var(--t2);background:rgba(52,195,176,.12)}
.P-f label{color:#C7D3E3}
.P-f input,.P-f textarea{color:var(--txt);background:#0B1828;border:1.5px solid #29415F}
.P-f input::placeholder,.P-f textarea::placeholder{color:#6A7E99}
.P-f input:hover,.P-f textarea:hover{border-color:#3F5D83}
.P-f input:focus-visible,.P-f textarea:focus-visible{outline:none;border-color:var(--t);box-shadow:0 0 0 3px rgba(52,195,176,.22)}
.P-f [aria-invalid="true"]{border-color:#FF6B5E}.P-err{color:#FF8A7A}
.P-send{color:#04231F;background:linear-gradient(90deg,var(--t),var(--t2))}.P-send:hover{filter:brightness(1.08)}
.P-status.ok{color:var(--t2)}
.P-safe{color:var(--mute)}.P-safe svg{color:var(--t)}
/* chain-linked stats */
.P-stats{position:relative;margin:clamp(56px,6vw,88px) 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:28px}
.P-stats::before{content:"";position:absolute;left:4%;right:4%;top:50%;height:2px;background:repeat-x left/14px 2px linear-gradient(90deg,#2B4466 50%,transparent 0)}
.P-pulse{position:absolute;top:50%;left:4%;width:10px;height:10px;margin-top:-4px;border-radius:50%;background:var(--t);box-shadow:0 0 14px var(--t);animation:P-pulse 5s linear infinite}
@keyframes P-pulse{to{left:96%}}
.P-st{position:relative;z-index:1;padding:24px 22px;border-radius:14px;background:#0C1A2C;border:1px solid #213654;transition:transform .3s ease-out,border-color .3s}
.P-st:hover{transform:translateY(-4px);border-color:var(--t)}
.P-st em{display:block;font:500 12px "IBM Plex Mono",monospace;font-style:normal;color:#6A7E99;margin-bottom:14px}
.P-st b{display:block;font-weight:600;font-size:clamp(38px,3.6vw,54px);line-height:1;letter-spacing:-.04em;font-variant-numeric:tabular-nums;background:linear-gradient(180deg,#fff,#9FB4CF);-webkit-background-clip:text;background-clip:text;color:transparent}
.P-st span{display:block;margin-top:10px;font-size:14.5px;color:var(--mute)}
@media (max-width:980px){.P-head{flex-direction:column;align-items:flex-start}.P-stats{grid-template-columns:1fr 1fr}.P-stats::before,.P-pulse{display:none}}
"""
title = 'Your case starts with one message.'
_i = iter(range(999))
chars = ' '.join('<span style="white-space:nowrap">' + ''.join(f'<span class="c" style="--i:{next(_i)}">{ch}</span>' for ch in w) + '</span>' for w in title.split(' '))
C_HTML = f"""
<section class="P" id="contact" aria-labelledby="P-title">
 <div class="P-grid-bg" aria-hidden="true"></div>
 <div class="P-in">
  <header class="P-head">
    <h2 id="P-title" data-rv="0" aria-label="{title}"><span aria-hidden="true">{chars}</span></h2>
    <p class="P-lede" data-rv="200">Watch the 3-minute briefing, then tell us what happened. Prefer to talk? Call <a href="tel:+13235285393">(323) 528-5393</a>.</p>
  </header>
  <div class="P-grid">
    <div class="P-vid" data-rv="250">{VIDEO_HTML}
      <div class="P-over" aria-hidden="true"><div class="P-blocks">{''.join(f'<i style="--i:{i}"></i>' for i in range(12))}</div>
        <div class="P-cap"><div><b>How we trace stolen crypto</b>Frank Henry, principal investigator</div><span>03:15</span></div></div></div>
    <div data-rv="400">{FORM}{SAFE}</div>
  </div>
  <!-- EDIT: replace ## with real, verifiable numbers (data-count too) -->
  <div class="P-stats" data-rv="500"><i class="P-pulse" aria-hidden="true"></i>
    <div class="P-st"><em>block 01</em><b data-count="##" data-suffix="+">##</b><span>Cases traced</span></div>
    <div class="P-st"><em>block 02</em><b data-count="##">##</b><span>Countries served</span></div>
    <div class="P-st"><em>block 03</em><b>A+</b><span>BBB rating since 2019</span></div>
    <div class="P-st"><em>block 04</em><b>#188693</b><span>CA BSIS license</span></div>
  </div>
 </div>
</section>"""
page('sc', 'Section 2 C: Signal', 'family=Sora:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500', C_CSS, C_HTML)
print('built')
