# Blog page: ba hero (three.js chain of guide blocks + search), bb posts grid (3 per row, filters on the right, live WordPress posts), bc CTA
import pathlib, json
HERE = pathlib.Path(__file__).resolve().parent
exec((HERE.parent / 's20' / 'lib.py').read_text())
ns12, ns14 = load(HERE)
REVEAL, page = ns14['REVEAL'], ns14['page']
HEX = ns12['HEX']
TOPICS = ['Scams', 'Tracing', 'Recovery', 'Safety', 'Reports', 'Exchanges', 'IC3']

# =====================================================================================
# BA: hero
# =====================================================================================
SCENE_B = r"""
scene.fog = new THREE.Fog(0x0F1216, 18, 52);
scene.add(new THREE.AmbientLight(0xffffff, .5));
const key = new THREE.DirectionalLight(0xffffff, 1.05); key.position.set(-6, 8, 12); scene.add(key);
const rim = new THREE.DirectionalLight(0x7FB2FF, .55); rim.position.set(8, -4, -8); scene.add(rim);
const G = new THREE.Group(); scene.add(G);
const NAMES = __NAMES__, N = NAMES.length;
const mkTex = draw => { const c = document.createElement('canvas'); c.width = c.height = 256; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  const r = { g:c.getContext('2d'), t, draw:(...a) => { r.g.clearRect(0, 0, 256, 256); draw(r.g, ...a); t.needsUpdate = true; } }; return r; };
const hGeo = n => { const g = new THREE.CylinderGeometry(n, n, n * .36, 6, 1); g.rotateX(Math.PI / 2); return g; };
const mat = () => new THREE.MeshPhysicalMaterial({ color:0x1a1f27, metalness:.35, roughness:.5, clearcoat:.35, clearcoatRoughness:.5, emissive:0x000000 });
const pts = []; for (let i = 0; i < N; i++) { const u = i / (N - 1); pts.push(new THREE.Vector3(-5.4 + u * 10.8, Math.sin(u * Math.PI * 1.6) * 1.5 - .1, Math.cos(u * Math.PI * 1.25) * 1.9)); }
const curve = new THREE.CatmullRomCurve3(pts);
const lMat = new THREE.MeshBasicMaterial({ color:0x3a424d, transparent:true, opacity:0 });
G.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 240, .035, 6, false), lMat));
const bGeo = hGeo(1.1), bE = new THREE.EdgesGeometry(bGeo);
const blocks = NAMES.map((name, i) => { const g = new THREE.Group(); const m = new THREE.Mesh(bGeo, mat()); const e = new THREE.LineSegments(bE, new THREE.LineBasicMaterial({ color:0x55606e }));
  const tx = mkTex((c, on) => { c.textAlign = 'center'; c.textBaseline = 'middle';
    c.font = '500 21px "Roboto Mono", monospace'; c.fillStyle = on ? '#FF5A4E' : '#7E868F'; c.fillText('#' + String(i + 1).padStart(3, '0'), 128, 76);
    c.font = '800 38px Manrope, sans-serif'; c.fillStyle = on ? '#F2EEE6' : '#AEB5BF'; c.fillText(name, 128, 122);
    c.fillStyle = on ? 'rgba(255,90,78,.55)' : 'rgba(174,181,191,.3)'; [[150, 120], [168, 150], [186, 86]].forEach(([y, w]) => c.fillRect(128 - w / 2, y, w, 7)); });
  tx.draw(false); const f = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.8), new THREE.MeshBasicMaterial({ map:tx.t, transparent:true, toneMapped:false })); f.position.z = .21;
  g.add(m, e, f); g.scale.setScalar(.0001); G.add(g); return { g, m, e, tx, on:false }; });
document.fonts && document.fonts.ready.then(() => blocks.forEach(b => b.tx.draw(b.on)));
const pk = Array.from({ length:6 }, () => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff5a4e, transparent:true, opacity:0, blending:THREE.AdditiveBlending, depthWrite:false })); s.scale.setScalar(.55); G.add(s); return s; });
const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map:dot, color:0xff5a4e, transparent:true, opacity:0, blending:THREE.AdditiveBlending, depthWrite:false })); halo.scale.setScalar(4.2); G.add(halo);
const dust = new THREE.Points((() => { const g = new THREE.BufferGeometry(), p = []; for (let i = 0; i < 420; i++) p.push((rnd() - .5) * 40, (rnd() - .5) * 26, -4 - rnd() * 14); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return g; })(),
  new THREE.PointsMaterial({ color:0x6b7684, size:.05, transparent:true, opacity:.7 })); scene.add(dust);
const chips = [...root.querySelectorAll('.P-tp')]; let hover = -1;
chips.forEach((c, i) => { c.addEventListener('pointerenter', () => hover = i); c.addEventListener('focus', () => hover = i); c.addEventListener('pointerleave', () => hover = -1); c.addEventListener('blur', () => hover = -1); });
const red = new THREE.Color(0xff4b3e), gray = new THREE.Color(0x55606e), blk = new THREE.Color(0);
let base = { cz:17 };
const layout = (w, h) => {
  __MOB__
  else base = { cz:17, x:w < 1200 ? 5 : 5.6, y:0, s:w < 1200 ? .66 : .76 };
  G.scale.setScalar(base.s); };
const tick = t => {
  const act = hover >= 0 ? hover : t < 1.6 ? -1 : Math.floor((t - 1.6) / 2) % N;
  lMat.opacity = ease((t - .2) / 1) * .9;
  blocks.forEach((b, i) => { const k = ease((t - .3 - i * .1) / .8), on = i === act;
    b.g.position.copy(pts[i]); b.g.position.y += Math.sin(t * .9 + i) * .1; b.g.position.z += on ? .7 : 0;
    b.g.scale.setScalar(Math.max(k, .0001) * (on ? 1.14 : 1)); b.g.lookAt(camera.position.x, camera.position.y, camera.position.z + 30);
    if (b.on !== on) { b.on = on; b.tx.draw(on); }
    b.e.material.color.copy(on ? red : gray); b.m.material.emissive.copy(on ? red : blk).multiplyScalar(on ? .14 : 0);
    if (chips[i]) chips[i].classList.toggle('on', on); });
  if (act >= 0) { halo.position.copy(blocks[act].g.position); halo.material.opacity = .26 + Math.sin(t * 2) * .05; } else halo.material.opacity = 0;
  pk.forEach((s, i) => { const u = (t * .07 + i / pk.length) % 1; s.position.copy(curve.getPointAt(u)); s.material.opacity = ease((t - 1.2) / .8) * (.5 + Math.sin(u * Math.PI) * .45); });
  dust.rotation.y = Math.sin(t * .05) * .08;
  G.position.set(base.x, base.y, 0); G.rotation.set(.1 - sy * .15, -.18 + sx * .35 + Math.sin(t * .15) * .08, 0);
  camera.position.set(sx * 1.6, -sy * .9, base.cz); camera.lookAt(base.x * .35, 0, 0);
};
""".replace('__NAMES__', json.dumps(TOPICS)).replace('__MOB__', mob(above=200, px=158, rad=6.2, smax=.6))

TXT_BA = ('<div class="P-txt"><span class="P-kick">Blog</span>'
  + ns12['h1'](['Guides for', '<span class="P-r">crypto fraud</span>', '<span class="P-o">victims.</span>'])
  + '<p class="P-lead P-fade">Plain-English guides on how crypto scams work, how tracing works and how to protect yourself, written by our investigators.</p>'
  f'<form class="P-srch P-fade" role="search" action="{URL["blog"]}"><label class="P-sl" for="P-sq">{ic("search")}<span class="P-vh">Search the blog</span></label>'
  f'<input id="P-sq" type="search" name="q" placeholder="Search guides, e.g. &ldquo;USDT&rdquo;" autocomplete="off"><button type="submit">Search <i>{ARROW}</i></button></form>'
  '<div class="P-tps P-fade"><span>Popular topics</span>' + ''.join(f'<button class="P-tp" type="button" data-q="{t}">{t}</button>' for t in TOPICS) + '</div></div>')
CSS_BA = BTN_RESET + """
.P{min-height:min(88svh,880px)}
.P-shade{background:linear-gradient(90deg,#0F1216 0%,rgba(15,18,22,.92) 32%,rgba(15,18,22,.3) 54%,transparent 66%),linear-gradient(0deg,#0F1216 0,transparent 18%)}
.P-txt{max-width:640px}
.P-vh{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.P-srch{position:relative;display:flex;align-items:center;gap:8px;margin-top:32px;height:64px;padding:0 7px 0 20px;border-radius:999px;background:rgba(21,25,31,.82);border:1px solid rgba(255,255,255,.16);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);transition:border-color .25s,box-shadow .25s}
.P-srch:focus-within{border-color:#FF5A4E;box-shadow:0 0 0 4px rgba(255,90,78,.18)}
.P-sl svg{width:22px;height:22px;fill:none;stroke:#8F8A81;stroke-width:2;stroke-linecap:round;display:block}
.P .P-srch input{flex:1;min-width:0;height:100%;border:0!important;background:transparent!important;color:#F2EEE6!important;font:600 16.5px "Manrope",sans-serif;outline:none!important;box-shadow:none!important;padding:0 4px!important;margin:0!important}
.P .P-srch input::placeholder{color:#7E7970}
.P .P-srch button{display:inline-flex;align-items:center;gap:10px;height:50px;padding:0 6px 0 20px;border-radius:999px;background:#D2332A;color:#fff;font-weight:700;font-size:15px;transition:background-color .25s}
.P .P-srch button:hover{background:#B92A22}
.P-srch button i{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:rgba(255,255,255,.18)}
.P-srch svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P-tps{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:18px}
.P-tps>span{margin-right:4px;font:500 12.5px "Roboto Mono",monospace;color:#8F8A81}
.P .P-tp{display:inline-flex;align-items:center;height:36px;padding:0 14px;border-radius:999px;border:1px solid rgba(255,255,255,.12);background:rgba(15,18,22,.55);backdrop-filter:blur(6px);font-size:13.5px;font-weight:700;color:#C9C4BA;transition:border-color .3s,background-color .3s,color .3s}
.P .P-tp:hover,.P .P-tp.on{color:#fff;border-color:#FF5A4E;background:rgba(210,51,42,.18)}
@media (max-width:860px){.P-shade{background:linear-gradient(180deg,#0F1216 0%,rgba(15,18,22,.95) 62%,rgba(15,18,22,.2) 70%,transparent 76%)}.P{padding-bottom:390px!important}
.P-srch{height:58px;padding-left:16px}.P .P-srch button{width:46px;height:46px;padding:0;justify-content:center;font-size:0;gap:0}.P-srch button i{background:none}
.P-tps>span{width:100%}.P .P-tp{height:34px;font-size:12.5px;padding:0 12px}}
"""
BA_JS = """
const form = root.querySelector('.P-srch'), inp = root.querySelector('#P-sq');
const go = q => { const list = document.getElementById('blog-posts');
  if (list) { dispatchEvent(new CustomEvent('pcrmg-blog', { detail:{ q } })); list.scrollIntoView({ behavior:reduce ? 'auto' : 'smooth' }); }
  else location.href = 'https://pcrmg.llc/crypto-scam-recovery-blog/?q=' + encodeURIComponent(q) + '#blog-posts'; };
form.addEventListener('submit', e => { e.preventDefault(); go(inp.value.trim()); });
root.querySelectorAll('.P-tp').forEach(b => b.addEventListener('click', () => { inp.value = b.dataset.q; go(b.dataset.q); }));
"""

# =====================================================================================
# BB: posts grid + filters
# =====================================================================================
# Shown only in local previews (not on pcrmg.llc, where the real WordPress posts load)
SAMPLE = [
 ('How to spot a crypto investment scam before you send money', 'Scams', 'The warning signs we see in almost every case: guaranteed returns, pressure to act fast and platforms you cannot withdraw from.', '2026-12-16', 7),
 ('What to do in the first 24 hours after a crypto scam', 'Recovery', 'Stop sending money, save the evidence and report it. A simple checklist for the first day.', '2026-12-09', 6),
 ('How blockchain tracing follows stolen crypto', 'Tracing', 'Every transfer leaves a public record. Here is how investigators follow funds from wallet to wallet.', '2026-12-02', 9),
 ('Recovery scams: when someone offers to get your money back', 'Safety', 'Why people who were scammed once are often targeted again, and how to check who you are talking to.', '2026-11-25', 5),
 ('How to file an IC3 complaint for crypto fraud', 'IC3', 'A step-by-step guide to reporting crypto fraud to the FBI, and what to include so your report is useful.', '2026-11-18', 8),
 ('What is in a forensic crypto tracing report?', 'Reports', 'The sections of a tracing report, and how police, exchanges and attorneys use each one.', '2026-11-11', 6),
 ('Can an exchange freeze stolen crypto?', 'Exchanges', 'When exchanges can act on stolen funds, who can ask them to, and what evidence they need.', '2026-11-04', 7),
 ('Pig butchering scams explained', 'Scams', 'How long-con romance and investment scams build trust over weeks before asking for money.', '2026-10-28', 10),
 ('How to find your transaction ID (TXID)', 'Tracing', 'Where to find the transaction ID in common wallets and exchanges, and why it matters for tracing.', '2026-10-21', 4),
 ('Seed phrases: why you should never share yours', 'Safety', 'Your seed phrase is the master key to your wallet. No real investigator or exchange will ever ask for it.', '2026-10-14', 4),
 ('USDT on Tron: why scammers prefer it', 'Tracing', 'Why so many scams ask for USDT on the Tron network, and what that means for tracing.', '2026-10-07', 6),
 ('Working with police on a crypto fraud case', 'Reports', 'What local police can and cannot do, and how a clear report helps your case move.', '2026-09-30', 8),
]
SAMPLE_JS = json.dumps([dict(title=t, cats=[c], excerpt=e, date=d, mins=m, url=URL['blog']) for t, c, e, d, m in SAMPLE])
HTML_BB = ('<div class="P-in"><header class="P-head P-up"><div><span class="P-kick">All guides</span><h2 id="P-title">Latest from <span class="P-o">the blog.</span></h2></div>'
  '<p class="P-lead">Search, filter by topic or reading time, and sort. Every guide is written to be clear about what tracing can and cannot do.</p></header>'
  '<div class="P-g"><div class="P-main">'
  f'<div class="P-tb"><p class="P-count" aria-live="polite">Loading guides&hellip;</p><button class="P-fbtn" type="button" aria-controls="P-side" aria-expanded="false">{ic("filter")}Filters<b hidden></b></button></div>'
  '<div class="P-act" aria-label="Active filters"></div>'
  '<div class="P-grid" aria-busy="true">' + '<div class="P-sk" aria-hidden="true"><i></i><b></b><b></b><b></b></div>' * 6 + '</div>'
  f'<div class="P-empty" hidden><span class="P-ei">{ic("search")}</span><b>No guides match.</b><p>Try another word or clear the filters. You can also ask an investigator directly.</p>'
  f'<div class="P-eb"><button class="P-clr" type="button">Clear filters</button><a class="P-cta" href="{URL["contact"]}">Ask a question <i>{ARROW}</i></a></div></div>'
  '<div class="P-more" hidden><button class="P-mb" type="button">Load more guides</button><span class="P-mc"></span></div>'
  '</div>'
  '<aside class="P-side" id="P-side" aria-label="Filter guides"><div class="P-sh"><b>Filters</b><button class="P-close" type="button" aria-label="Close filters">&times;</button></div>'
  '<div class="P-sbody">'
  f'<div class="P-blk"><label class="P-lbl" for="P-q">Search</label><div class="P-sb">{ic("search")}<input id="P-q" type="search" placeholder="Search guides" autocomplete="off"><button class="P-x" type="button" aria-label="Clear search" hidden>&times;</button></div></div>'
  '<div class="P-blk"><span class="P-lbl" id="P-lt">Topics</span><div class="P-cats" role="group" aria-labelledby="P-lt"></div></div>'
  '<div class="P-blk"><span class="P-lbl" id="P-lr">Reading time</span><div class="P-seg" data-k="time" role="group" aria-labelledby="P-lr">'
  '<button type="button" data-v="any" aria-pressed="true">Any</button><button type="button" data-v="s" aria-pressed="false">Under 5 min</button><button type="button" data-v="m" aria-pressed="false">5 to 10</button><button type="button" data-v="l" aria-pressed="false">10+ min</button></div></div>'
  '<div class="P-blk"><span class="P-lbl" id="P-ls">Sort by</span><div class="P-seg" data-k="sort" role="group" aria-labelledby="P-ls">'
  '<button type="button" data-v="new" aria-pressed="true">Newest</button><button type="button" data-v="old" aria-pressed="false">Oldest</button><button type="button" data-v="az" aria-pressed="false">A to Z</button></div></div>'
  '<button class="P-reset" type="button">Reset all filters</button>'
  f'<div class="P-help"><span class="P-hk">Need help now?</span><b>Lost crypto to a scam?</b><p>Tell us what happened. An investigator reviews every case.</p>'
  f'<a class="P-cta" href="{URL["contact"]}">Submit your case <i>{ARROW}</i></a><a class="P-tel" href="{TEL}">{ic("phone")}{PHONE}</a></div>'
  '</div><div class="P-sf"><button class="P-apply" type="button">Show results</button></div></aside>'
  '</div></div><div class="P-scrim" aria-hidden="true"></div>')
CSS_BB = BTN_RESET + """
.P{overflow:clip;background:#0F1216}
.P-ic{fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.P-head{display:flex;align-items:flex-end;justify-content:space-between;gap:20px 48px;flex-wrap:wrap}.P-head .P-lead{max-width:28em}
.P-g{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:clamp(28px,3.4vw,48px);align-items:start;margin-top:clamp(36px,4vw,56px)}
.P-tb{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:40px}
.P-count{font:500 13px "Roboto Mono",monospace;color:#8F8A81}.P-count b{color:#F2EEE6;font-weight:500}
.P .P-fbtn{display:none}
.P-act{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 0}.P-act:empty{display:none}
.P .P-chip{display:inline-flex;align-items:center;gap:8px;height:32px;padding:0 6px 0 12px;border-radius:999px;background:rgba(210,51,42,.16);border:1px solid rgba(255,90,78,.4);font-size:13px;font-weight:700;color:#F2EEE6}
.P-chip i{display:grid;place-items:center;width:20px;height:20px;border-radius:50%;background:rgba(255,255,255,.12);font-style:normal;font-size:14px;line-height:1}
.P .P-chip:hover i{background:#D2332A}
.P-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:18px}
.P-sk{border-radius:22px;background:#14191F;border:1px solid rgba(255,255,255,.06);padding:0 0 22px;overflow:hidden}
.P-sk i{display:block;aspect-ratio:16/10;background:#1A2027}
.P-sk b{display:block;height:12px;margin:16px 20px 0;border-radius:6px;background:#1E252D}.P-sk b:nth-child(3){width:70%}.P-sk b:nth-child(4){width:45%}
.P-sk i,.P-sk b{background-image:linear-gradient(90deg,transparent,rgba(255,255,255,.05),transparent);background-size:200% 100%;animation:P-sh 1.4s linear infinite}
@keyframes P-sh{from{background-position:100% 0}to{background-position:-100% 0}}
.P-card{opacity:0;transform:translateY(18px);animation:P-in .7s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:calc(var(--i,0) * 60ms)}
@keyframes P-in{to{opacity:1;transform:none}}
.P .P-cl{display:flex;flex-direction:column;height:100%;border-radius:22px;background:#14191F;border:1px solid rgba(255,255,255,.08);overflow:hidden;color:#F2EEE6!important;transition:border-color .3s,transform .45s cubic-bezier(.2,.7,.2,1),box-shadow .45s}
.P .P-cl:hover{border-color:rgba(255,90,78,.45);transform:translateY(-6px);box-shadow:0 30px 60px -30px rgba(0,0,0,.8)}
.P-im{position:relative;aspect-ratio:16/10;overflow:hidden;background:#1A2027}
.P-im img,.P-im svg{display:block;width:100%;height:100%;object-fit:cover;transition:transform .8s cubic-bezier(.2,.7,.2,1)}
.P-cl:hover .P-im img,.P-cl:hover .P-im svg{transform:scale(1.05)}
.P-cat{position:absolute;left:14px;top:14px;padding:6px 11px;border-radius:999px;background:rgba(15,18,22,.82);backdrop-filter:blur(6px);font:500 11.5px "Roboto Mono",monospace;color:#F2EEE6;border:1px solid rgba(255,255,255,.14)}
.P-bd{display:flex;flex-direction:column;flex:1;padding:18px 20px 20px}
.P-meta{display:flex;flex-wrap:wrap;gap:6px 14px;font:500 11.5px "Roboto Mono",monospace;color:#8F8A81}
.P-meta span{display:inline-flex;align-items:center;gap:6px}.P-meta .P-ic{width:13px;height:13px}
.P-bd h3{margin-top:10px!important;font-size:19px;line-height:1.3;letter-spacing:-.02em;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.P-bd p{margin-top:8px!important;font-size:14.5px;line-height:1.55;color:#A9A49A;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;flex:1}
.P-rd{display:inline-flex;align-items:center;gap:8px;margin-top:16px;font-weight:700;font-size:14.5px;color:#FF8A80}
.P-rd svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;transition:transform .3s}.P-cl:hover .P-rd svg{transform:translateX(4px)}
.P mark{background:rgba(255,90,78,.3);color:#fff;border-radius:3px;padding:0}
.P-empty{margin-top:18px;padding:48px 28px;border-radius:24px;border:1px dashed rgba(255,255,255,.18);text-align:center}
.P-empty[hidden],.P-more[hidden],.P .P-x[hidden],.P-fbtn b[hidden]{display:none!important}
.P-ei{display:inline-grid;place-items:center;width:56px;height:62px;clip-path:""" + HEX + """;background:#1C2229;color:#FF5A4E}.P-ei .P-ic{width:24px;height:24px}
.P-empty b{display:block;margin-top:14px;font-size:22px;font-weight:800}.P-empty p{margin:8px auto 22px!important;color:#B4AFA5;max-width:30em;font-size:15px;line-height:1.6}
.P-eb{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;align-items:center}
.P .P-clr{height:56px;padding:0 24px;border-radius:999px;border:1px solid rgba(255,255,255,.22);font-weight:700;font-size:15px;color:#F2EEE6}.P .P-clr:hover{border-color:#F2EEE6}
.P-more{display:flex;flex-direction:column;align-items:center;gap:10px;margin-top:32px}
.P .P-mb{height:54px;padding:0 30px;border-radius:999px;border:1px solid rgba(255,255,255,.22);font-weight:700;font-size:15px;color:#F2EEE6;transition:border-color .25s,background-color .25s}
.P .P-mb:hover{border-color:#FF5A4E;background:rgba(210,51,42,.14)}
.P-mc{font:500 12px "Roboto Mono",monospace;color:#6E747C}
.P-side{position:relative;border-radius:24px;background:#14191F;border:1px solid rgba(255,255,255,.08)}
.P-sh,.P-sf{display:none}
.P-sbody{display:grid;gap:22px;padding:22px}.P-sbody>*{min-width:0}.P .P-sb input{width:auto!important}
.P-lbl{display:block;margin-bottom:10px;font:500 12px "Roboto Mono",monospace;color:#8F8A81}
.P-sb{display:flex;align-items:center;gap:10px;height:48px;padding:0 8px 0 14px;border-radius:14px;background:#0F1216;border:1px solid rgba(255,255,255,.12);transition:border-color .25s,box-shadow .25s}
.P-sb:focus-within{border-color:#FF5A4E;box-shadow:0 0 0 4px rgba(255,90,78,.16)}
.P-sb>.P-ic{flex:none;width:18px;height:18px;color:#8F8A81}
.P .P-sb input{flex:1;min-width:0;height:100%;border:0!important;background:transparent!important;color:#F2EEE6!important;font:600 15px "Manrope",sans-serif;outline:none!important;box-shadow:none!important;padding:0!important;margin:0!important}
.P .P-sb input::placeholder{color:#7E7970}.P .P-sb input::-webkit-search-cancel-button{display:none}
.P .P-x{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:rgba(255,255,255,.08);color:#D9D4CB;font-size:17px;line-height:1}
.P-cats{display:grid;gap:3px}
.P .P-ct{display:flex;align-items:center;gap:10px;width:100%;padding:9px 12px;border-radius:11px;font-size:14.5px;font-weight:700;color:#B4AFA5;transition:background-color .25s,color .25s}
.P-ct span{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.P-ct b{font:500 11.5px "Roboto Mono",monospace;color:#6E747C}
.P-ct::before{content:"";flex:none;width:8px;height:9px;clip-path:""" + HEX + """;background:#3A424D;transition:background-color .25s}
.P .P-ct:hover{background:rgba(255,255,255,.04);color:#F2EEE6}
.P .P-ct[aria-pressed="true"]{background:rgba(210,51,42,.14);color:#fff}.P-ct[aria-pressed="true"]::before{background:#FF5A4E}.P-ct[aria-pressed="true"] b{color:#FF8A80}
.P-seg{display:flex;flex-wrap:wrap;gap:6px}
.P .P-seg button{height:34px;padding:0 12px;border-radius:999px;border:1px solid rgba(255,255,255,.12);font-size:13px;font-weight:700;color:#B4AFA5;transition:border-color .25s,background-color .25s,color .25s}
.P .P-seg button:hover{color:#F2EEE6;border-color:rgba(255,255,255,.3)}
.P .P-seg button[aria-pressed="true"]{background:#F2EEE6;border-color:#F2EEE6;color:#0F1216}
.P .P-reset{justify-self:start;font:500 12.5px "Roboto Mono",monospace;color:#8F8A81;border-bottom:1px dashed rgba(255,255,255,.25);padding:2px 0}.P .P-reset:hover{color:#F2EEE6}
.P-help{position:relative;overflow:hidden;padding:20px;border-radius:18px;background:linear-gradient(150deg,#D2332A,#A3211B)}
.P-help::after{content:"";position:absolute;right:-50px;top:-50px;width:150px;height:166px;clip-path:""" + HEX + """;background:rgba(255,255,255,.08)}
.P-hk{display:block;font:500 11.5px "Roboto Mono",monospace;color:rgba(255,255,255,.75)}
.P-help b{display:block;margin-top:6px;font-size:19px;font-weight:800;letter-spacing:-.02em}.P-help p{margin:6px 0 16px!important;font-size:14px;line-height:1.5;color:rgba(255,255,255,.85)}
.P-help .P-cta{position:relative;z-index:1;width:100%;justify-content:space-between;height:50px;font-size:15px;background:#fff;color:#D2332A!important;box-shadow:none}
.P-help .P-cta i{width:36px;height:36px;background:rgba(210,51,42,.12)}.P-help .P-cta:hover{background:#F2EEE6}
.P .P-tel{position:relative;z-index:1;display:flex;align-items:center;justify-content:center;gap:8px;margin-top:12px;font-weight:700;font-size:15px;color:#fff!important}
.P-tel .P-ic{width:16px;height:16px}
.P-scrim{display:none}
@media (min-width:961px) and (min-height:1000px){.P-side{position:sticky;top:140px}}
@media (max-width:1240px){.P-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:960px){.P-g{grid-template-columns:1fr}
.P-tb{position:sticky;top:64px;z-index:4;margin:0 -16px;padding:10px 16px;background:rgba(15,18,22,.94);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid rgba(255,255,255,.06)}
.P .P-fbtn{display:inline-flex;align-items:center;gap:8px;height:42px;padding:0 16px;border-radius:999px;background:#F2EEE6;color:#0F1216;font-weight:800;font-size:14px}
.P-fbtn .P-ic{width:17px;height:17px;stroke-width:2.2}
.P-fbtn b{display:grid;place-items:center;min-width:20px;height:20px;padding:0 5px;border-radius:999px;background:#D2332A;color:#fff;font:500 11px "Roboto Mono",monospace}
.P-side{position:fixed;left:0;right:0;bottom:0;top:auto;z-index:100000;max-height:86vh;display:flex;flex-direction:column;border-radius:26px 26px 0 0;border:0;border-top:1px solid rgba(255,255,255,.12);box-shadow:0 -30px 60px rgba(0,0,0,.6);transform:translateY(105%);visibility:hidden;transition:transform .45s cubic-bezier(.2,.7,.2,1),visibility 0s .45s;overflow:hidden}
.P.open .P-side{transform:none;visibility:visible;transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.P-sh{display:flex;align-items:center;justify-content:space-between;padding:18px 20px 12px;border-bottom:1px solid rgba(255,255,255,.08)}.P-sh b{font-size:19px;font-weight:800}
.P .P-close{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.08);font-size:22px;line-height:1;color:#F2EEE6}
.P-sbody{overflow:auto;padding:18px 20px;flex:1}
.P-sf{display:block;padding:12px 20px calc(14px + env(safe-area-inset-bottom));border-top:1px solid rgba(255,255,255,.08);background:#14191F}
.P .P-apply{display:grid;place-items:center;width:100%;height:52px;border-radius:999px;background:#D2332A;color:#fff;font-weight:800;font-size:15.5px}
.P-help{display:none}
.P-scrim{display:block;position:fixed;inset:0;z-index:99999;background:rgba(5,7,9,.6);opacity:0;visibility:hidden;transition:opacity .35s,visibility 0s .35s}
.P.open .P-scrim{opacity:1;visibility:visible;transition:opacity .35s}}
@media (max-width:640px){.P-grid{grid-template-columns:1fr;gap:16px}.P-bd h3{font-size:18px}.P-head .P-lead{font-size:16px}}
"""
JS_BB = REVEAL + """
root.id = 'blog-posts';
const SAMPLE = __SAMPLE__;
const grid = root.querySelector('.P-grid'), cnt = root.querySelector('.P-count'), act = root.querySelector('.P-act'), empty = root.querySelector('.P-empty');
const more = root.querySelector('.P-more'), mb = root.querySelector('.P-mb'), mc = root.querySelector('.P-mc'), catsEl = root.querySelector('.P-cats');
const inp = root.querySelector('#P-q'), clr = root.querySelector('.P-x'), fbtn = root.querySelector('.P-fbtn'), side = root.querySelector('.P-side'), apply = root.querySelector('.P-apply');
const ARR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
const CLK = '<svg class="P-ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>';
const PAGE = 9; let posts = [], shown = PAGE, ready = false;
const S = { q:'', cat:'all', time:'any', sort:'new' };
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;' }[c]));
const strip = h => { const d = document.createElement('div'); d.innerHTML = h || ''; return (d.textContent || '').replace(/\\s+/g, ' ').trim(); };
const fmt = d => isNaN(d) ? '' : d.toLocaleDateString('en-US', { month:'short', day:'numeric', year:'numeric' });
const hash = s => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; };
const ACC = ['#FF5A4E', '#F2A93B', '#3FCB7E', '#FF5A4E', '#7FB2FF'];
const cover = p => { let r = hash(p.title); const rn = () => (r = Math.imul(r ^ (r >>> 15), 2246822507) >>> 0, (r % 1000) / 1000);
  const a = ACC[hash(p.cats[0] || 'x') % ACC.length]; let hx = '';
  for (let y = 0; y < 7; y++) for (let x = 0; x < 12; x++) { const cx = x * 40 + (y % 2) * 20, cy = y * 35, s = 15;
    const o = rn() < .12 ? .55 : .1; hx += '<path d="M' + cx + ' ' + (cy - s) + 'l' + (s * .866).toFixed(1) + ' ' + s / 2 + 'v' + s + 'l-' + (s * .866).toFixed(1) + ' ' + s / 2 + 'l-' + (s * .866).toFixed(1) + '-' + s / 2 + 'v-' + s + 'z" fill="none" stroke="' + (o > .3 ? a : '#8F98A3') + '" stroke-opacity="' + o + '"/>'; }
  let pts = [], x = 20; while (x < 420) { pts.push([x, 60 + rn() * 140]); x += 50 + rn() * 50; }
  const line = pts.map(q => q[0].toFixed(0) + ',' + q[1].toFixed(0)).join(' ');
  const dots = pts.map((q, i) => '<circle cx="' + q[0].toFixed(0) + '" cy="' + q[1].toFixed(0) + '" r="' + (i === pts.length - 1 ? 7 : 4) + '" fill="' + (i === pts.length - 1 ? a : '#F2EEE6') + '"/>').join('');
  const big = (p.cats[0] || 'Guide').slice(0, 1).toUpperCase();
  return '<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="250" fill="#161B22"/>' + hx +
    '<rect width="400" height="250" fill="url(#P-vg)" opacity="0"/><polyline points="' + line + '" fill="none" stroke="' + a + '" stroke-width="2.4" stroke-dasharray="6 6" opacity=".9"/>' + dots +
    '<path d="M330 40l52 30v60l-52 30-52-30V70z" fill="#0F1216" stroke="' + a + '" stroke-width="2"/><text x="330" y="114" text-anchor="middle" font-family="Manrope,sans-serif" font-weight="800" font-size="46" fill="#F2EEE6">' + esc(big) + '</text></svg>'; };
const hl = (s, q) => { const e = esc(s); if (!q) return e; return e.replace(new RegExp('(' + q.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&') + ')', 'ig'), '<mark>$1</mark>'); };
const card = (p, i) => '<article class="P-card" style="--i:' + (i % PAGE) + '"><a class="P-cl" href="' + esc(p.url) + '"><div class="P-im">' +
  (p.img ? '<img src="' + esc(p.img) + '" alt="' + esc(p.alt || '') + '" loading="lazy" decoding="async">' : cover(p)) +
  (p.cats[0] ? '<span class="P-cat">' + esc(p.cats[0]) + '</span>' : '') + '</div><div class="P-bd"><div class="P-meta"><time datetime="' + (isNaN(p.date) ? '' : p.date.toISOString().slice(0, 10)) + '">' + fmt(p.date) + '</time>' +
  '<span>' + CLK + p.mins + ' min read</span></div><h3>' + hl(p.title, S.q) + '</h3>' + (p.excerpt ? '<p>' + esc(p.excerpt) + '</p>' : '') + '<span class="P-rd">Read guide ' + ARR + '</span></div></a></article>';
const TIME = { any:() => true, s:m => m < 5, m:m => m >= 5 && m <= 10, l:m => m > 10 };
const TLBL = { s:'Under 5 min', m:'5 to 10 min', l:'10+ min' };
const list = () => { const q = S.q.toLowerCase();
  const r = posts.filter(p => (S.cat === 'all' || p.cats.includes(S.cat)) && TIME[S.time](p.mins) && (!q || (p.title + ' ' + p.excerpt + ' ' + p.cats.join(' ')).toLowerCase().includes(q)));
  r.sort((a, b) => S.sort === 'az' ? a.title.localeCompare(b.title) : S.sort === 'old' ? a.date - b.date : b.date - a.date); return r; };
const nAct = () => (S.q ? 1 : 0) + (S.cat !== 'all' ? 1 : 0) + (S.time !== 'any' ? 1 : 0);
const render = (keep) => { if (!ready) return; const r = list(); if (!keep) shown = PAGE;
  grid.setAttribute('aria-busy', 'false'); grid.innerHTML = r.slice(0, shown).map(card).join('');
  cnt.innerHTML = r.length ? 'Showing <b>' + Math.min(shown, r.length) + '</b> of <b>' + r.length + '</b> ' + (r.length === 1 ? 'guide' : 'guides') : 'No guides found';
  empty.hidden = r.length > 0; more.hidden = shown >= r.length; mc.textContent = (r.length - Math.min(shown, r.length)) + ' more';
  const chips = []; if (S.q) chips.push(['q', '\\u201c' + S.q + '\\u201d']); if (S.cat !== 'all') chips.push(['cat', S.cat]); if (S.time !== 'any') chips.push(['time', TLBL[S.time]]);
  act.innerHTML = chips.map(c => '<button class="P-chip" type="button" data-k="' + c[0] + '" aria-label="Remove filter ' + esc(c[1]) + '">' + esc(c[1]) + '<i aria-hidden="true">&times;</i></button>').join('');
  const n = nAct(), fb = fbtn.querySelector('b'); fb.hidden = !n; fb.textContent = n; clr.hidden = !S.q;
  catsEl.querySelectorAll('.P-ct').forEach(b => b.setAttribute('aria-pressed', b.dataset.v === S.cat));
  root.querySelectorAll('.P-seg').forEach(g => g.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.v === S[g.dataset.k])));
  apply.textContent = r.length ? 'Show ' + r.length + (r.length === 1 ? ' guide' : ' guides') : 'No guides match';
  try { const u = new URL(location.href); S.q ? u.searchParams.set('q', S.q) : u.searchParams.delete('q'); S.cat !== 'all' ? u.searchParams.set('topic', S.cat) : u.searchParams.delete('topic'); history.replaceState(null, '', u); } catch (e) {} };
const buildCats = () => { const m = {}; posts.forEach(p => p.cats.forEach(c => m[c] = (m[c] || 0) + 1));
  const top = Object.entries(m).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 12);
  catsEl.innerHTML = '<button class="P-ct" type="button" data-v="all" aria-pressed="true"><span>All topics</span><b>' + posts.length + '</b></button>' +
    top.map(([c, n]) => '<button class="P-ct" type="button" data-v="' + esc(c) + '" aria-pressed="false"><span>' + esc(c) + '</span><b>' + n + '</b></button>').join(''); };
const set = (k, v) => { S[k] = v; render(); };
catsEl.addEventListener('click', e => { const b = e.target.closest('.P-ct'); if (b) set('cat', b.dataset.v); });
root.querySelectorAll('.P-seg').forEach(g => g.addEventListener('click', e => { const b = e.target.closest('button'); if (b) set(g.dataset.k, b.dataset.v); }));
act.addEventListener('click', e => { const b = e.target.closest('.P-chip'); if (!b) return; const k = b.dataset.k; if (k === 'q') inp.value = ''; set(k, k === 'q' ? '' : k === 'cat' ? 'all' : 'any'); });
let tm; inp.addEventListener('input', () => { clearTimeout(tm); tm = setTimeout(() => set('q', inp.value.trim()), 140); });
clr.addEventListener('click', () => { inp.value = ''; set('q', ''); inp.focus(); });
const reset = () => { inp.value = ''; Object.assign(S, { q:'', cat:'all', time:'any', sort:'new' }); render(); };
root.querySelector('.P-reset').addEventListener('click', reset); root.querySelector('.P-clr').addEventListener('click', reset);
mb.addEventListener('click', () => { shown += PAGE; render(true); });
const open = o => { root.classList.toggle('open', o); fbtn.setAttribute('aria-expanded', o); document.documentElement.style.overflow = o ? 'hidden' : ''; if (o) setTimeout(() => side.querySelector('.P-close').focus(), 50); else fbtn.focus({ preventScroll:true }); };
fbtn.addEventListener('click', () => open(true));
root.querySelector('.P-close').addEventListener('click', () => open(false)); apply.addEventListener('click', () => { open(false); grid.scrollIntoView({ behavior:'smooth', block:'start' }); });
root.querySelector('.P-scrim').addEventListener('click', () => open(false));
addEventListener('keydown', e => { if (e.key === 'Escape' && root.classList.contains('open')) open(false); });
addEventListener('pcrmg-blog', e => { const q = (e.detail && e.detail.q) || ''; inp.value = q; S.cat = 'all'; set('q', q); });
const start = (arr, live) => { posts = arr; ready = true; buildCats();
  const u = new URLSearchParams(location.search); if (u.get('q')) { S.q = u.get('q'); inp.value = S.q; } if (u.get('topic') && posts.some(p => p.cats.includes(u.get('topic')))) S.cat = u.get('topic');
  render(); if (!posts.length) { cnt.textContent = live ? 'New guides are on the way.' : 'Guides could not be loaded. Please refresh the page.'; } };
const fromWP = arr => arr.map(p => { const em = p._embedded || {}, fm = (em['wp:featuredmedia'] || [])[0], sz = fm && fm.media_details && fm.media_details.sizes;
  const terms = (em['wp:term'] || [])[0] || []; const words = strip(p.content && p.content.rendered).split(' ').length;
  return { title:strip(p.title && p.title.rendered), url:p.link, excerpt:strip(p.excerpt && p.excerpt.rendered).replace(/\\s*(\\[\\u2026\\]|\\[\\.\\.\\.\\]|\\u2026)$/, '\\u2026'),
    date:new Date(p.date), cats:terms.map(c => strip(c.name)).filter(n => n && n !== 'Uncategorized'),
    img:fm && fm.source_url ? ((sz && (sz.medium_large || sz.large || sz.medium) || {}).source_url || fm.source_url) : '', alt:fm ? strip(fm.alt_text) : '', mins:Math.max(1, Math.round(words / 230)) }; });
const preview = !/pcrmg\\.llc$/.test(location.hostname);
const Q = 'per_page=100&_embed=wp:featuredmedia,wp:term';
const tryAll = urls => urls.length ? fetch(urls[0], { credentials:'same-origin' }).then(r => { if (!r.ok) throw 0; return r.json(); }).then(j => { if (!Array.isArray(j)) throw 0; return j; }).catch(() => tryAll(urls.slice(1))) : Promise.reject();
if (preview) start(SAMPLE.map(p => Object.assign({}, p, { date:new Date(p.date + 'T12:00:00') })), true);
else tryAll(['/wp-json/wp/v2/posts?' + Q, '/?rest_route=/wp/v2/posts&' + Q]).then(j => start(fromWP(j), true), () => start([], false));
""".replace('__SAMPLE__', SAMPLE_JS)

hero(ns12, HERE, 'ba', 'blog-hero', TXT_BA, CSS_BA, SCENE_B, BA_JS, bs='.45', bt='.38')
page('bb', HTML_BB, CSS_BB, JS_BB, 'blog-posts')
cta(HERE, 'bc', 'blog-cta', 'Lost crypto to a scam? Talk to an investigator.',
    'Guides help, but every case is different. Tell us what happened and we will explain what can be traced, what it costs and what to expect.')
ship(HERE, [('ba', 'hero'), ('bb', 'posts'), ('bc', 'cta')], 'pcrmg-blog')
print('ok')
