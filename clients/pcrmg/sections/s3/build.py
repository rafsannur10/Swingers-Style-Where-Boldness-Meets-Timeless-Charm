# Section 3 (certificates): three designs, mobile first. Writes cN.html + cN-elementor.txt.
import pathlib
OUT = pathlib.Path(__file__).parent
U = 'https://pcrmg.llc/wp-content/uploads/2026/12/'
CERTS = [
    (U + 'California-company-certificate-.jpeg', 'California Company Certificate', 'State registration', 'SOS #201915110707'),
    (U + 'Crypto-agent-certificate-.jpeg', 'Crypto Agent Certificate', 'Crypto investigations', 'Certified agent'),
    (U + 'Blockchain-Analyst-Certificate.jpeg.jpeg', 'Blockchain Analyst Certificate', 'On-chain analysis', 'Certified analyst'),
    (U + 'BBB-Business-certificate.jpeg', 'BBB Business Certificate', 'Better Business Bureau', 'A+ rated since 2019'),
]
ICONS = [  # building, coin, nodes, shield-star
    '<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6M9 10h.01M15 10h.01"/>',
    '<circle cx="12" cy="12" r="8.5"/><path d="M9.5 8.5h3.8a2 2 0 0 1 0 4H9.5m0 0h4.3a2 2 0 0 1 0 4H9.5zm2-6V7m0 10.5V16"/>',
    '<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M7 7l3.8 9M17 7l-3.8 9M7.2 6h9.6"/>',
    '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m12 8 1.3 2.6 2.9.4-2.1 2 .5 2.9L12 14.6l-2.6 1.3.5-2.9-2.1-2 2.9-.4z"/>',
]
icon = lambda i, c='': f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[i]}</svg>'
ZOOM = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2M11 8.5v5M8.5 11h5"/></svg>'

BASE_CSS = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  position:relative;overflow:hidden;isolation:isolate;padding:clamp(64px,9vw,128px) max(20px,10%);font-family:"Manrope",system-ui,sans-serif}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P button{font:inherit;color:inherit}
.P [data-rv]{opacity:0;transform:translateY(22px);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1)}
.P.in-view [data-rv]{opacity:1;transform:none}
.P h2{margin:0;font-weight:800;line-height:.96;letter-spacing:-.045em}
.P-lb{position:fixed;inset:0;z-index:99999;display:none;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:72px 88px 56px;background:rgba(8,14,24,.94);backdrop-filter:blur(6px);opacity:0;transition:opacity .25s;font-family:"Manrope",system-ui,sans-serif}
.P-lb.open{display:flex}.P-lb.show{opacity:1}
.P-lb figure{margin:0;flex:1;min-height:0;width:100%;display:flex;align-items:center;justify-content:center}
.P-lb img{max-width:100%;max-height:100%;object-fit:contain;border-radius:3px;box-shadow:0 30px 80px rgba(0,0,0,.6);transform:scale(.96);transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.P-lb.show img{transform:none}
.P-lb-cap{color:#fff;text-align:center;font-weight:700;font-size:18px}.P-lb-cap small{display:block;margin-top:4px;font-weight:500;font-size:13.5px;color:#AFBBCC}
.P-lb button,.P-lb button:focus,.P-lb button:active{all:unset;box-sizing:border-box!important;position:absolute!important;display:grid!important;place-items:center!important;width:52px!important;height:52px!important;padding:0!important;border-radius:50%!important;border:1px solid rgba(255,255,255,.25)!important;background:rgba(255,255,255,.06)!important;color:#fff!important;cursor:pointer!important}
.P-lb button:hover{all:unset;box-sizing:border-box!important;position:absolute!important;display:grid!important;place-items:center!important;width:52px!important;height:52px!important;border-radius:50%!important;border:1px solid rgba(255,255,255,.4)!important;background:rgba(255,255,255,.16)!important;color:#fff!important;cursor:pointer!important}.P-lb button:focus-visible{outline:3px solid #fff;outline-offset:2px}
.P-lb button svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.P-lb .P-x{top:16px!important;right:16px!important}.P-lb .P-prev{left:20px!important;top:50%!important;margin-top:-26px!important}.P-lb .P-next{right:20px!important;top:50%!important;margin-top:-26px!important}
.P-lb button svg{width:22px!important;height:22px!important;fill:none!important;stroke:#fff!important;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
@media (max-width:760px){.P-lb{padding:76px 14px 92px}.P-lb .P-prev,.P-lb .P-next{top:auto!important;bottom:18px!important;margin:0!important}.P-lb .P-prev{left:16px!important}.P-lb .P-next{right:16px!important}.P-lb-cap{font-size:16px}}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}.P [data-rv]{opacity:1;transform:none}}
"""
LB_HTML = """<div class="P-lb" role="dialog" aria-modal="true" aria-label="Certificate viewer">
  <figure><img alt=""></figure><p class="P-lb-cap" aria-live="polite"></p>
  <button class="P-x" type="button" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
  <button class="P-prev" type="button" aria-label="Previous certificate"><svg viewBox="0 0 24 24"><path d="m15 5-7 7 7 7"/></svg></button>
  <button class="P-next" type="button" aria-label="Next certificate"><svg viewBox="0 0 24 24"><path d="m9 5 7 7-7 7"/></svg></button>
</div>"""
BASE_JS = """
(() => {
  const root = document.querySelector('.P'); if (!root) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  root.querySelectorAll('[data-rv]').forEach(el => el.style.transitionDelay = (el.dataset.rv || 0) + 'ms');
  new IntersectionObserver((es, io) => es.forEach(e => { if (e.isIntersecting){ root.classList.add('in-view'); io.disconnect(); } }), { threshold:.12 }).observe(root);
  const data = [...root.querySelectorAll('[data-cert]')].map(el => ({ src:el.dataset.src, name:el.dataset.name, sub:el.dataset.sub }));
  const lb = root.querySelector('.P-lb'), img = lb.querySelector('img'), cap = lb.querySelector('.P-lb-cap');
  document.body.appendChild(lb);
  let i = 0, last = null;
  const show = n => { i = (n + data.length) % data.length; img.src = data[i].src; img.alt = data[i].name;
    cap.innerHTML = data[i].name + '<small>' + data[i].sub + ' \\u2014 ' + (i+1) + ' of ' + data.length + '</small>'; };
  const open = n => { last = document.activeElement; show(n); lb.classList.add('open'); requestAnimationFrame(() => lb.classList.add('show'));
    document.documentElement.style.overflow = 'hidden'; lb.querySelector('.P-x').focus(); };
  const close = () => { lb.classList.remove('show'); setTimeout(() => lb.classList.remove('open'), reduce ? 0 : 250); document.documentElement.style.overflow = ''; last && last.focus(); };
  root.addEventListener('click', e => { const t = e.target.closest('[data-open]'); if (t) open(+t.dataset.open); });
  lb.querySelector('.P-x').addEventListener('click', close);
  lb.querySelector('.P-prev').addEventListener('click', () => show(i - 1));
  lb.querySelector('.P-next').addEventListener('click', () => show(i + 1));
  lb.addEventListener('click', e => { if (e.target === lb || e.target.tagName === 'FIGURE') close(); });
  document.addEventListener('keydown', e => { if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') close(); else if (e.key === 'ArrowLeft') show(i - 1); else if (e.key === 'ArrowRight') show(i + 1);
    else if (e.key === 'Tab'){ const f = [...lb.querySelectorAll('button')], a = f.indexOf(document.activeElement); e.preventDefault(); f[(a + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus(); } });
  let sx = 0; lb.addEventListener('touchstart', e => sx = e.touches[0].clientX, { passive:true });
  lb.addEventListener('touchend', e => { const d = e.changedTouches[0].clientX - sx; if (Math.abs(d) > 50) show(i + (d < 0 ? 1 : -1)); });
  window.__P = { root, reduce, open };
})();
"""
GRID = '\n.P{background-color:#0F1216!important}\n.P::after{content:"";position:absolute;inset:0;z-index:-2;pointer-events:none;\n  background:radial-gradient(420px 320px at 10% 30%,rgba(91,130,214,.28),transparent 70%),radial-gradient(460px 340px at 55% 8%,rgba(210,51,42,.26),transparent 70%),radial-gradient(380px 300px at 92% 70%,rgba(242,169,59,.16),transparent 70%)}\n.P-grid{position:absolute;inset:0;z-index:-1;pointer-events:none;background-image:linear-gradient(rgba(150,165,185,.11) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.11) 1px,transparent 1px);background-size:58px 58px;mask-image:linear-gradient(180deg,transparent,#000 12%,#000 88%,transparent)}\n.P-grid i{position:absolute;width:6px;height:6px;border-radius:50%;background:#6E7A8A;opacity:.6}\n@media (max-width:980px){.P-grid{background-size:32px 32px}}\n'
DOTS = '<div class="P-grid" aria-hidden="true"><i style="left:8%;top:22%"></i><i style="left:46%;top:12%"></i><i style="left:72%;top:40%"></i><i style="left:20%;top:78%"></i><i style="left:88%;top:86%"></i><i style="left:60%;top:64%"></i></div>'
FLOOR = '\n.P{background:#0F1216!important}\n.P-grid{position:absolute;left:-30%;right:-30%;top:-10%;bottom:-40%;z-index:-1;pointer-events:none;\n  background-image:linear-gradient(rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(rgba(150,165,185,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.04) 1px,transparent 1px);\n  background-size:96px 96px,96px 96px,12px 12px,12px 12px;transform:perspective(1100px) rotateX(38deg);transform-origin:50% 0;\n  mask-image:linear-gradient(180deg,transparent,#000 15%,#000 75%,transparent)}\n@media (max-width:980px){.P-grid{background-size:64px 64px,64px 64px,10px 10px,10px 10px}}\n'
DATA = ''.join(f'<i hidden data-cert data-src="{s}" data-name="{n}" data-sub="{t}"></i>' for s, n, t, _ in CERTS)

def page(P, title, css, html, js='', bg=None):
    css = css + (bg or GRID)
    html = html.replace('aria-labelledby="P-title">', 'aria-labelledby="P-title">' + (DOTS if bg is None else '<div class="P-grid" aria-hidden="true"></div>'), 1)
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE_CSS}{css}</style>
{html.replace('</section>', DATA + LB_HTML + '</section>')}
<script>{BASE_JS}{js}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'P-", f"'{P}-"), (' P-', f' {P}-'), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '),
                 ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'),
                 ('animation:P-', f'animation:{P}-'), ('window.__P', f'window.__{P}'), ('__P.', f'__{P}.')]:
        block = block.replace(a, b)
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title></head>\n<body style="margin:0">\n{block}\n</body></html>\n')
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')

HEAD = '<h2 id="P-title" data-rv="0"><span>Licensed.</span> <span class="P-red">Certified.</span></h2>'

# ===================================================== 1. Dossier: dark, tabbed viewer, auto-cycling
C1_CSS = """
.P{--ink:#0F1216;--r:#D2332A;--mute:#A9A49A;--line:#2A3038;color:#F2EEE6;background:radial-gradient(800px 500px at 85% 10%,rgba(210,51,42,.16),transparent 60%),var(--ink)}
.P::before{display:none;content:"";position:absolute;inset:0;z-index:-1;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:56px 56px;mask-image:linear-gradient(180deg,#000,transparent 85%)}
.P h2{font-size:clamp(40px,4.6vw,72px)}.P-red{color:var(--r)}.P h2 span{display:block}
.P-wrap{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);grid-template-areas:'h s' 't s';column-gap:clamp(28px,5vw,80px);row-gap:8px;align-items:center}
.P-wrap>div{grid-area:h;align-self:end}.P-stage{grid-area:s}.P-tabs{grid-area:t;align-self:start}
.P-lede{margin:18px 0 32px;max-width:26em;font-size:17px;line-height:1.6;color:var(--mute)}
.P-tabs{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.P-tab{position:relative;display:grid;grid-template-columns:44px 1fr auto;gap:16px;align-items:center;width:100%;padding:18px 4px;border:0;border-bottom:1px solid var(--line);background:none;cursor:pointer;text-align:left;transition:padding .3s ease-out}
.P-tab .ic{width:44px;height:44px;padding:10px;border-radius:12px;background:#1C2128;color:var(--mute);transition:background-color .3s,color .3s}
.P-tab b{display:block;font-size:17px;font-weight:700;color:#CFC9BD;transition:color .3s}
.P-tab small{display:block;margin-top:2px;font-size:13.5px;color:#7C8AA3}
.P-tab em{font:500 12.5px "Roboto Mono",monospace;font-style:normal;color:#5E6E88}
.P-tab::after{content:"";position:absolute;left:0;bottom:-1px;height:2px;width:100%;background:var(--r);transform:scaleX(var(--p,0));transform-origin:left}
.P-tab[aria-selected="true"] .ic{background:var(--r);color:#fff}.P-tab[aria-selected="true"] b{color:#fff}.P-tab[aria-selected="true"]{padding-left:12px}
.P-tab:hover b{color:#fff}.P-tab:focus-visible{outline:3px solid #fff;outline-offset:2px;border-radius:6px}
.P-stage{position:relative;aspect-ratio:4/3.1;border-radius:18px;background:linear-gradient(160deg,#1C2128,#14181D);border:1px solid var(--line);display:block;width:100%;padding:0;cursor:zoom-in;box-shadow:0 40px 80px -30px rgba(0,0,0,.7)}
.P-stage:focus-visible{outline:3px solid #fff;outline-offset:4px}
.P-stage img{position:absolute;left:7%;top:7%;width:86%!important;height:72%!important;max-width:none!important;object-fit:contain;filter:drop-shadow(0 18px 30px rgba(0,0,0,.55));opacity:0;transform:translateY(14px) scale(.97);transition:opacity .5s,transform .6s cubic-bezier(.2,.7,.2,1)}
.P-stage img.on{opacity:1;transform:none}
.P-meta{position:absolute;left:24px;right:24px;bottom:18px;display:flex;justify-content:space-between;align-items:end;gap:12px;text-align:left}
.P-meta b{display:block;font-size:clamp(17px,1.6vw,22px);font-weight:800;letter-spacing:-.01em}
.P-meta small{display:block;margin-top:3px;font-size:13.5px;color:var(--mute)}
.P-zoom{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:#fff;color:var(--ink)}.P-zoom svg{width:18px;height:18px}
@media (max-width:980px){
.P{padding:64px 20px!important}
.P-wrap{grid-template-columns:1fr!important;grid-template-areas:'h' 's' 't'!important;gap:24px}
.P-lede{margin:14px 0 0;font-size:16px}
.P-tabs{order:3;display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;border:0;margin:0 -20px;padding:2px 20px 6px;scrollbar-width:none}
.P-tabs::-webkit-scrollbar{display:none}
.P-tabs li{flex:none;scroll-snap-align:start}
.P-tab{grid-template-columns:32px auto;gap:10px;padding:10px 14px 10px 10px!important;border:1px solid var(--line);border-radius:999px;background:#1C2128}
.P-tab .ic{width:32px;height:32px;padding:7px;border-radius:50%}
.P-tab b{font-size:14px;white-space:nowrap}.P-tab b .w{display:none}.P-tab small,.P-tab em{display:none}.P-tab::after{display:none}
.P-tab[aria-selected="true"]{background:#fff;border-color:#fff}.P-tab[aria-selected="true"] b{color:var(--ink)}
.P-stage{aspect-ratio:4/4.2}
.P-stage img{height:70%!important}
.P-meta{left:16px;right:16px;bottom:14px}
}
"""
tabs = ''.join(f'<li><button class="P-tab" type="button" role="tab" aria-selected="{"true" if k==0 else "false"}" data-i="{k}">{icon(k,"ic")}<span><b>{n.replace(' Certificate','<span class="w"> Certificate</span>')}</b><small>{t}</small></span><em>0{k+1}</em></button></li>' for k, (_, n, t, _) in enumerate(CERTS))
imgs = ''.join(f'<img src="{s}" alt="{n}" class="{"on" if k==0 else ""}" loading="lazy" decoding="async">' for k, (s, n, _, _) in enumerate(CERTS))
C1 = f"""
<section class="P" id="credentials" aria-labelledby="P-title">
 <div class="P-wrap">
  <div data-rv="0">{HEAD}<p class="P-lede">The licenses and certifications behind every trace we deliver.</p></div>
  <button class="P-stage" type="button" data-open="0" data-rv="150" aria-label="View {CERTS[0][1]} full size">{imgs}
    <span class="P-meta"><span><b>{CERTS[0][1]}</b><small>{CERTS[0][2]}</small></span><span class="P-zoom">{ZOOM}</span></span></button>
  <ul class="P-tabs" role="tablist" aria-label="Certificates" data-rv="250">{tabs}</ul>
 </div>
</section>"""
C1_JS = """
(() => {
  const { root, reduce } = window.__P, tabs = [...root.querySelectorAll('.P-tab')], stage = root.querySelector('.P-stage'), pics = [...stage.querySelectorAll('img')];
  const D = [...root.querySelectorAll('[data-cert]')].map(e => e.dataset), nm = stage.querySelector('.P-meta b'), sb = stage.querySelector('.P-meta small');
  let cur = 0, t0 = performance.now(), paused = reduce; const DUR = 5000;
  const pick = (k, user) => { cur = k; t0 = performance.now(); if (user) paused = true;
    tabs.forEach((t, j) => { t.setAttribute('aria-selected', j === k); t.style.setProperty('--p', 0); }); pics.forEach((p, j) => p.classList.toggle('on', j === k));
    nm.textContent = D[k].name; sb.textContent = D[k].sub; stage.dataset.open = k; stage.setAttribute('aria-label', 'View ' + D[k].name + ' full size'); };
  tabs.forEach((t, k) => t.addEventListener('click', () => { pick(k, true); if (matchMedia('(max-width:980px)').matches) t.scrollIntoView({ block:'nearest', inline:'center', behavior:'smooth' }); }));
  root.addEventListener('pointerenter', () => paused = true); root.addEventListener('focusin', () => paused = true);
  const loop = now => { if (!paused && root.classList.contains('in-view')){ const p = (now - t0) / DUR; tabs[cur].style.setProperty('--p', Math.min(p, 1)); if (p >= 1) pick((cur + 1) % tabs.length); } else t0 = now - (parseFloat(tabs[cur].style.getPropertyValue('--p')) || 0) * DUR; requestAnimationFrame(loop); };
  requestAnimationFrame(loop);
})();
"""
page('ca', 'Certificates 1: Dossier', C1_CSS, C1, C1_JS)

# ===================================================== 2. Gallery rail: light, big cards, swipe on mobile
C2_CSS = """
.P{--bg:#0F1216;--ink:#0E1B2C;--mute:#55627A;--line:#CDD5E0;--r:#D2332A;background:radial-gradient(700px 480px at 12% 0%,rgba(210,51,42,.14),transparent 60%),var(--bg);color:var(--ink)}
.P h2{color:#F2EEE6}.P .P-head p{color:#A9A49A}
.P-in{display:grid;grid-template-columns:minmax(0,.75fr) minmax(0,1.25fr);gap:clamp(32px,5vw,80px);align-items:center}
.P-head{display:flex;flex-direction:column;gap:20px}
.P h2{font-size:clamp(40px,4.6vw,72px)}.P h2 span{display:block}.P-red{color:var(--r)}
.P-head p{margin:0;max-width:24em;font-size:17px;line-height:1.6;color:var(--mute)}
.P-rail{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:clamp(14px,1.6vw,24px)}
.P-card{display:flex;flex-direction:column;width:100%;height:100%;padding:0;border:0;background:#fff;border-radius:18px;overflow:hidden;cursor:zoom-in;text-align:left;box-shadow:0 1px 2px rgba(14,27,44,.06),0 20px 40px -26px rgba(14,27,44,.45);transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s}
.P-card:hover{transform:translateY(-6px);box-shadow:0 1px 2px rgba(14,27,44,.06),0 36px 60px -30px rgba(14,27,44,.55)}
.P-card:focus-visible{outline:3px solid var(--r);outline-offset:4px}
.P-img{position:relative;display:block;aspect-ratio:4/3.2;background:linear-gradient(160deg,#F4F6F9,#E3E8EE);overflow:hidden}
.P-img img{position:absolute;left:8%;top:9%;width:84%!important;height:82%!important;max-width:none!important;object-fit:contain;filter:drop-shadow(0 10px 18px rgba(14,27,44,.28));transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.P-card:hover .P-img img{transform:scale(1.05) rotate(-1deg)}
.P-num{position:absolute;left:14px;top:12px;font:500 12px "Roboto Mono",monospace;color:#7C8AA3}
.P-zoom{position:absolute;right:12px;top:12px;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:var(--ink);color:#fff;transform:scale(.7);opacity:0;transition:transform .3s cubic-bezier(.3,.7,.2,1.4),opacity .25s}.P-zoom svg{width:16px;height:16px}
.P-card:hover .P-zoom,.P-card:focus-visible .P-zoom{opacity:1;transform:none}
.P-body{display:flex;gap:12px;align-items:flex-start;padding:18px 18px 20px;border-top:3px solid var(--r)}
.P-body .ic{flex:none;width:38px;height:38px;padding:8px;border-radius:10px;color:var(--r);background:#FBE9E7}
.P-body b{display:block;font-size:16.5px;line-height:1.25;font-weight:800;letter-spacing:-.01em}
.P-body small{display:block;margin-top:4px;font-size:13.5px;color:var(--mute)}
.P-dots{display:none}
@media (max-width:980px){
.P{padding:64px 16px!important}
.P-in{grid-template-columns:1fr!important;gap:28px}
.P-head{gap:14px;padding:0 4px}
.P-head p{font-size:16px}
.P-rail{gap:12px!important}
.P-card{border-radius:14px}
.P-img{aspect-ratio:1/1}
.P-num{left:10px;top:8px;font-size:11px}
.P-zoom{opacity:1;transform:none;width:30px;height:30px;right:8px;top:8px}.P-zoom svg{width:14px;height:14px}
.P-body{flex-direction:column;gap:8px;padding:12px 12px 14px}
.P-body .ic{width:30px;height:30px;padding:6px;border-radius:8px}
.P-body b{font-size:14px}.P-body small{font-size:12px}
}
"""
cards = ''.join(f'<li><button class="P-card" type="button" data-open="{k}" aria-label="View {n} full size"><span class="P-img"><img src="{s}" alt="{n}" loading="lazy" decoding="async"><span class="P-num">0{k+1}</span><span class="P-zoom">{ZOOM}</span></span><span class="P-body">{icon(k,"ic")}<span><b>{n}</b><small>{t}</small></span></span></button></li>' for k, (s, n, t, _) in enumerate(CERTS))
C2 = f"""
<section class="P" id="credentials" aria-labelledby="P-title">
  <div class="P-in"><header class="P-head" data-rv="0">{HEAD}<p>The licenses and certifications behind every trace we deliver.</p></header>
  <ul class="P-rail" data-rv="150">{cards}</ul></div>
</section>"""
C2_JS = """
(() => {
  const { root } = window.__P, rail = root.querySelector('.P-rail'), dots = [...root.querySelectorAll('.P-dots i')], items = [...rail.children];
  rail.addEventListener('scroll', () => { const x = rail.scrollLeft, k = items.reduce((b, li, j) => Math.abs(li.offsetLeft - rail.offsetLeft - 20 - x) < Math.abs(items[b].offsetLeft - rail.offsetLeft - 20 - x) ? j : b, 0);
    dots.forEach((d, j) => d.classList.toggle('on', j === k)); }, { passive:true });
})();
"""
page('cb', 'Certificates 2: Gallery', C2_CSS, C2, bg=FLOOR)

# ===================================================== 3. Wall: red band, plaque tiles, compact list on mobile
C3_CSS = """
.P{--bg:#0F1216;--ink:#0E1B2C;--mute:#55627A;--line:#D5DCE6;--r:#D2332A;background:var(--bg);color:var(--ink)}
.P-red{color:#0F1216!important}
.P-band{position:absolute;left:0;right:0;top:0;height:46%;z-index:-1;background:var(--r);overflow:hidden}
.P-band::before{display:none;content:"CERTIFIED";position:absolute;right:-1%;bottom:-.18em;font:800 clamp(90px,9vw,150px)/1 "Manrope",sans-serif;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:1.5px rgba(255,255,255,.3);white-space:nowrap}
.P-band::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.12) 50%,transparent 70%);animation:P-sweep 7s ease-in-out infinite}
@keyframes P-sweep{from{transform:translateX(-100%)}to{transform:translateX(100%)}}
.P-head{color:#fff;margin-bottom:clamp(32px,4vw,52px);display:flex;flex-direction:column;gap:14px}
.P-head{max-width:1100px;margin-left:auto!important;margin-right:auto!important}
.P h2{font-size:clamp(40px,4.6vw,72px)}.P h2 span{display:inline}.P-red{color:var(--ink)}
.P-head p{margin:0;max-width:22em;font-size:17px;line-height:1.6;color:rgba(255,255,255,.85)}
.P-wall{list-style:none!important;margin:0 auto!important;padding:0!important;max-width:1100px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(16px,2vw,24px)}
.P-wall>li{margin:0!important;padding:0!important;list-style:none!important;min-width:0}
.P .P-tile,.P .P-tile:hover,.P .P-tile:focus,.P .P-tile:active{all:unset;box-sizing:border-box!important;position:relative!important;display:grid!important;grid-template-columns:minmax(0,44%) minmax(0,1fr)!important;gap:18px!important;align-items:center!important;
  width:100%!important;height:100%!important;padding:12px!important;margin:0!important;background:#fff!important;color:var(--ink)!important;border:0!important;border-radius:10px!important;cursor:zoom-in!important;text-align:left!important;white-space:normal!important;
  text-transform:none!important;letter-spacing:normal!important;font:inherit!important;line-height:1.3!important;box-shadow:0 24px 44px -30px rgba(0,0,0,.7)!important;transition:transform .35s cubic-bezier(.2,.7,.2,1)!important}
.P .P-tile:hover{transform:translateY(-4px)!important}
.P .P-tile:focus-visible{outline:3px solid #fff!important;outline-offset:3px!important}
.P-tile::before{content:"";position:absolute;left:50%;top:-6px;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff,#C9D0DA 55%,#8E99A8);box-shadow:0 2px 4px rgba(0,0,0,.3)}
.P-pic{position:relative;display:block;aspect-ratio:4/3;background:#EEF1F5;border-radius:6px;overflow:hidden}
.P-pic img{position:absolute!important;inset:5%!important;width:90%!important;height:90%!important;max-width:none!important;margin:0!important;object-fit:contain!important;border:0!important;border-radius:0!important;box-shadow:none!important;filter:drop-shadow(0 6px 10px rgba(14,27,44,.25))}
.P-cap{display:flex!important;align-items:center;justify-content:space-between;gap:12px;min-width:0;padding:0 6px 0 0}
.P-cap>span:first-child{min-width:0}
.P-cap b{display:block;font-size:clamp(15px,1.25vw,18px);line-height:1.25;font-weight:800;letter-spacing:-.01em;color:var(--ink);white-space:normal!important;overflow-wrap:anywhere}
.P-cap small{display:block;margin-top:4px;font-size:13px;line-height:1.4;color:var(--mute);white-space:normal!important}
.P-chev{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;border:1.5px solid var(--line);color:var(--ink);transition:background-color .25s,color .25s,border-color .25s}.P-chev svg{width:15px;height:15px}
.P .P-tile:hover .P-chev{background:var(--r);border-color:var(--r);color:#fff}
@media (max-width:980px){
.P{padding:56px 16px!important}
.P-band{height:300px}.P-band::before{display:none}
.P-head{flex-direction:column;align-items:flex-start;gap:12px}
.P-head p{font-size:16px}
.P-wall{grid-template-columns:1fr!important;gap:12px}
.P .P-tile,.P .P-tile:hover{grid-template-columns:42% minmax(0,1fr)!important;gap:14px!important;padding:10px!important;border-radius:14px!important;transform:none!important}
.P-tile::before{display:none}
.P-pic{aspect-ratio:4/3.2;border-radius:8px}
.P-cap{padding:0 2px 0 0}
.P-cap b{font-size:15px}.P-cap small{font-size:12.5px}
.P-chev{width:30px;height:30px}
}
"""
tiles = ''.join(f'<li data-rv="{150+k*90}"><button class="P-tile" type="button" data-open="{k}" aria-label="View {n} full size"><span class="P-pic"><img src="{s}" alt="{n}" loading="lazy" decoding="async"></span><span class="P-cap"><span><b>{n}</b><small>{d}</small></span><span class="P-chev">{ZOOM}</span></span></button></li>' for k, (s, n, t, d) in enumerate(CERTS))
C3 = f"""
<section class="P" id="credentials" aria-labelledby="P-title">
  <div class="P-band" aria-hidden="true"></div>
  <header class="P-head" data-rv="0">{HEAD}<p>The licenses and certifications behind every trace we deliver.</p></header>
  <ul class="P-wall">{tiles}</ul>
</section>"""
page('cc', 'Certificates 3: Wall', C3_CSS, C3, bg=FLOOR)
print('ok')
