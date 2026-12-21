# Services page: service grid, 3 designs (sa tabs grid / sb editorial rows / sc spotlight bento). Writes s?.html + s?-elementor.txt
import pathlib, math
OUT = pathlib.Path(__file__).parent
CONTACT = '/contact-crypto-scam-recovery/'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
HEX = 'polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%)'
CATS = {'crypto': 'Crypto fraud', 'risk': 'Investigations & risk'}
SV = [
 ('trace', 'crypto', 'Crypto tracing',
  'We follow stolen funds on the blockchain, hop by hop, across wallets, chains, bridges and mixers, and record every transaction we find.',
  ['Transaction path map', 'Linked wallet clusters', 'Cross-chain hops']),
 ('report', 'crypto', 'Forensic reports',
  'Our findings are written up in a clear, documented report with transaction graphs and evidence you can hand to police, IC3 or your attorney.',
  ['Evidence-ready PDF', 'Transaction graphs', 'Plain-language summary']),
 ('exchange', 'crypto', 'Exchange identification',
  'We identify the exchanges and services where traced funds landed, so the authorities know where account records can be requested.',
  ['Deposit addresses', 'Service attribution', 'Dates and amounts']),
 ('scam', 'crypto', 'Scam assessment',
  'Before or after you send money, we review the platform, wallet or offer and tell you plainly what the evidence shows about it.',
  ['Platform and domain review', 'Wallet history check', 'Red-flag summary']),
 ('le', 'crypto', 'Law enforcement support',
  'We prepare case files in the format police, the FBI IC3 and attorneys expect, and answer follow-up questions about our findings.',
  ['IC3-ready case file', 'Evidence index', 'Follow-up support']),
 ('invest', 'risk', 'Private investigations',
  'Discreet investigations for individuals and businesses, from fraud and misconduct to locating people and verifying claims.',
  ['Fact finding', 'Records research', 'Written findings']),
 ('bg', 'risk', 'Background checks',
  'Background checks on people and businesses before you hire, invest, partner or send money to someone you have never met.',
  ['Identity verification', 'Business records', 'Public records search']),
 ('risk', 'risk', 'Risk management',
  'We assess where your business is exposed to fraud, theft and loss, and recommend practical controls to reduce that risk.',
  ['Exposure review', 'Control recommendations', 'Action plan']),
 ('threat', 'risk', 'Threat & fraud assessment',
  'When you face a threat, a suspicious partner or an internal fraud concern, we assess the situation and advise on the next steps.',
  ['Situation review', 'Fraud indicators', 'Next-step advice']),
]

def hx(cx, cy, r):
    return ' '.join(f'{cx + r * math.cos(math.radians(a - 90)):.1f},{cy + r * math.sin(math.radians(a - 90)):.1f}' for a in range(0, 360, 60))
G, R, A, C = '#4A5361', '#FF5A4E', '#F2A93B', '#F2EEE6'
S = f'fill="none" stroke="{G}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
ICON = {
 'trace': f'''<path d="M16 92 L42 64 L68 78 L98 30" {S} stroke-dasharray="3 5"/>
<path d="M16 92 L42 64 L68 78 L98 30" fill="none" stroke="{R}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="130" stroke-dashoffset="130"><animate attributeName="stroke-dashoffset" values="130;0;0;130" keyTimes="0;.45;.8;1" dur="4s" repeatCount="indefinite"/></path>
<polygon points="{hx(16,92,7)}" fill="#1A1F26" stroke="{R}" stroke-width="1.6"/><polygon points="{hx(42,64,7)}" fill="#1A1F26" stroke="{R}" stroke-width="1.6"/><polygon points="{hx(68,78,7)}" fill="#1A1F26" stroke="{R}" stroke-width="1.6"/>
<polygon points="{hx(98,30,9)}" fill="{A}"/><circle cx="98" cy="30" r="12" fill="none" stroke="{A}" stroke-width="1.4"><animate attributeName="r" values="11;20" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0" dur="2s" repeatCount="indefinite"/></circle>
<circle r="3.2" fill="#fff"><animateMotion dur="4s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.45;1" calcMode="linear" path="M16 92 L42 64 L68 78 L98 30"/></circle>
<path d="M30 30 L52 22 M52 22 L70 34 M84 70 L104 82" {S}/><circle cx="30" cy="30" r="2.6" fill="{G}"/><circle cx="52" cy="22" r="2.6" fill="{G}"/><circle cx="70" cy="34" r="2.6" fill="{G}"/><circle cx="104" cy="82" r="2.6" fill="{G}"/>''',
 'report': f'''<rect x="30" y="14" width="56" height="78" rx="7" fill="#1A1F26" stroke="{G}" stroke-width="1.6"/>
<path d="M40 30h26" stroke="{C}" stroke-width="3" stroke-linecap="round"/>
''' + ''.join(f'<rect x="40" y="{42 + i * 9}" height="3" rx="1.5" fill="{R if i == 2 else G}" width="0"><animate attributeName="width" values="0;{[34, 28, 22, 30][i]};{[34, 28, 22, 30][i]};0" keyTimes="0;.3;.85;1" begin="{i * .25}s" dur="4s" repeatCount="indefinite"/></rect>' for i in range(4)) + f'''
<path d="M40 82 L48 76 L56 79 L66 70 L76 73" fill="none" stroke="{R}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="translate(86 92)"><circle r="13" fill="{R}"><animate attributeName="r" values="13;14.5;13" dur="2s" repeatCount="indefinite"/></circle><path d="M-5.5 0 L-1.5 4 L6 -4" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>''',
 'exchange': ''.join(f'<path id="P-ex{i}" d="M14 {y} C44 {y}, 50 60, 74 60" fill="none" stroke="{A}" stroke-opacity=".55" stroke-width="1.5" stroke-dasharray="3 4"/><circle cx="14" cy="{y}" r="5" fill="#1A1F26" stroke="{G}" stroke-width="1.6"/><circle r="2.8" fill="{A}"><animateMotion dur="2.4s" begin="{i * .6}s" repeatCount="indefinite"><mpath href="#P-ex{i}"/></animateMotion></circle>' for i, y in enumerate([28, 60, 92])) + f'''
<rect x="74" y="42" width="34" height="36" rx="7" fill="#1A1F26" stroke="{A}" stroke-width="1.8"/><path d="M81 52 L91 47 L101 52 Z M83 55v13 M89 55v13 M95 55v13 M101 55v13 M80 70h22" fill="none" stroke="{A}" stroke-width="1.6" stroke-linejoin="round"/>
<rect x="70" y="38" width="42" height="44" rx="10" fill="none" stroke="{A}" stroke-width="1"><animate attributeName="opacity" values=".7;0;.7" dur="2.4s" repeatCount="indefinite"/></rect>''',
 'scam': f'''<defs><linearGradient id="P-sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{R}" stop-opacity="0"/><stop offset="1" stop-color="{R}" stop-opacity=".55"/></linearGradient></defs>
<circle cx="60" cy="60" r="44" {S}/><circle cx="60" cy="60" r="30" {S}/><circle cx="60" cy="60" r="16" {S}/><path d="M60 14v92M14 60h92" {S} stroke-opacity=".6"/>
<g><path d="M60 60 L60 16 A44 44 0 0 1 98 38 Z" fill="url(#P-sw)"/><animateTransform attributeName="transform" type="rotate" from="0 60 60" to="360 60 60" dur="3.2s" repeatCount="indefinite"/></g>
<circle cx="60" cy="60" r="3.5" fill="{C}"/><circle cx="82" cy="40" r="5" fill="{R}"><animate attributeName="opacity" values=".25;1;.25" dur="3.2s" repeatCount="indefinite"/></circle><circle cx="82" cy="40" r="10" fill="none" stroke="{R}" stroke-width="1.2"><animate attributeName="r" values="6;14" dur="1.6s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="1.6s" repeatCount="indefinite"/></circle>
<circle cx="44" cy="80" r="2.6" fill="{G}"/><circle cx="78" cy="84" r="2.6" fill="{G}"/>''',
 'le': f'''<path d="M14 36 a6 6 0 0 1 6 -6 h22 l8 8 h34 a6 6 0 0 1 6 6 v44 a6 6 0 0 1 -6 6 h-64 a6 6 0 0 1 -6 -6 Z" fill="#1A1F26" stroke="{G}" stroke-width="1.6" stroke-linejoin="round"/>
<path d="M26 56h30M26 66h40M26 76h22" stroke="{G}" stroke-width="3" stroke-linecap="round"/>
<g transform="translate(88 82)"><circle r="22" fill="none" stroke="{R}" stroke-width="1.2" stroke-dasharray="2 4"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="12s" repeatCount="indefinite"/></circle><circle r="15" fill="{R}"/>
<path d="M0 -8 L2.4 -2.6 L8.2 -2.4 L3.6 1.2 L5.2 7 L0 3.6 L-5.2 7 L-3.6 1.2 L-8.2 -2.4 L-2.4 -2.6 Z" fill="#fff"/></g>''',
 'invest': ''.join(f'<circle cx="{18 + c * 14}" cy="{22 + r * 14}" r="1.8" fill="{R if (c, r) == (4, 3) else G}"/>' for c in range(7) for r in range(6)) + f'''
<g><circle cx="0" cy="0" r="17" fill="rgba(255,90,78,.08)" stroke="{C}" stroke-width="2.4"/><path d="M12 12 L24 24" stroke="{C}" stroke-width="5" stroke-linecap="round"/>
<animateTransform attributeName="transform" type="translate" values="40 44;86 40;74 64;46 80;40 44" keyTimes="0;.3;.55;.8;1" dur="6s" repeatCount="indefinite"/></g>''',
 'bg': f'''<rect x="14" y="26" width="92" height="66" rx="9" fill="#1A1F26" stroke="{G}" stroke-width="1.6"/>
<circle cx="38" cy="52" r="10" fill="none" stroke="{C}" stroke-width="1.8"/><path d="M22 80 a16 12 0 0 1 32 0" fill="none" stroke="{C}" stroke-width="1.8"/>
<path d="M64 46h30M64 57h22M64 68h27M64 79h16" stroke="{G}" stroke-width="3" stroke-linecap="round"/>
<rect x="14" y="26" width="92" height="2.5" fill="{R}" opacity=".9"><animate attributeName="y" values="28;88;28" dur="3s" repeatCount="indefinite"/></rect>
<g transform="translate(98 28)"><circle r="10" fill="#3FCB7E"/><path d="M-4.5 0 L-1 3.5 L5 -3" fill="none" stroke="#0F1216" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>''',
 'risk': f'''<path d="M60 12 L96 26 V58 C96 82 80 98 60 108 C40 98 24 82 24 58 V26 Z" fill="#1A1F26" stroke="{G}" stroke-width="1.6" stroke-linejoin="round"/>
<path d="M38 72 A22 22 0 0 1 82 72" fill="none" stroke="{G}" stroke-width="5" stroke-linecap="round"/>
<path d="M38 72 A22 22 0 0 1 53 51.3" fill="none" stroke="#3FCB7E" stroke-width="5" stroke-linecap="round"/><path d="M67 51.3 A22 22 0 0 1 82 72" fill="none" stroke="{R}" stroke-width="5" stroke-linecap="round"/>
<g><path d="M60 72 L60 52" stroke="{C}" stroke-width="3" stroke-linecap="round"/><animateTransform attributeName="transform" type="rotate" values="-55 60 72;40 60 72;-20 60 72;-55 60 72" dur="5s" repeatCount="indefinite"/></g><circle cx="60" cy="72" r="4.5" fill="{C}"/>''',
 'threat': f'''<circle cx="60" cy="60" r="20" fill="none" stroke="{A}" stroke-width="1.4"><animate attributeName="r" values="20;48" dur="2.6s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="2.6s" repeatCount="indefinite"/></circle>
<circle cx="60" cy="60" r="20" fill="none" stroke="{A}" stroke-width="1.4"><animate attributeName="r" values="20;48" dur="2.6s" begin="1.3s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0" dur="2.6s" begin="1.3s" repeatCount="indefinite"/></circle>
<path d="M60 30 L88 80 H32 Z" fill="#1A1F26" stroke="{A}" stroke-width="2.2" stroke-linejoin="round"/><path d="M60 47v15" stroke="{A}" stroke-width="3.6" stroke-linecap="round"/><circle cx="60" cy="70" r="2.4" fill="{A}"/>
<circle cx="20" cy="26" r="2.6" fill="{G}"/><circle cx="100" cy="92" r="2.6" fill="{G}"/><circle cx="98" cy="24" r="2.6" fill="{G}"/>''',
}
def icon(k): return f'<svg class="P-svg" viewBox="0 0 120 120" aria-hidden="true">{ICON[k]}</svg>'

BASE = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  box-sizing:border-box!important;position:relative;overflow:hidden;isolation:isolate;padding:clamp(84px,8vw,132px) max(20px,8%);
  font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;background:#0F1216}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h2,.P h3,.P p,.P ul,.P li{margin:0;padding:0}.P ul{list-style:none!important}.P li::marker{content:none}
.P a{text-decoration:none!important}
.P-in{position:relative;max-width:1320px;margin:0 auto}
.P-kick{display:inline-flex;align-items:center;gap:10px;margin-bottom:22px;font:500 13.5px "Roboto Mono",monospace;color:#FF5A4E}
.P-kick::before{content:"";width:8px;height:8px;border-radius:50%;background:#FF5A4E;box-shadow:0 0 0 4px rgba(255,90,78,.2)}
.P h2{font-weight:800;font-size:clamp(40px,4.6vw,72px);line-height:.98;letter-spacing:-.05em;color:#F2EEE6}
.P h2 .P-o{background:linear-gradient(180deg,#F2EEE6 0%,rgba(242,238,230,.3) 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.P-lead{color:#B4AFA5;font-size:17.5px;line-height:1.65;max-width:34em}
.P h3{font-weight:800;font-size:23px;letter-spacing:-.03em;line-height:1.15;color:#F2EEE6}
.P-svg{display:block;width:100%;height:100%;overflow:visible}
.P-del li{display:flex;align-items:center;gap:9px;font-size:14px;color:#D9D4CB;line-height:1.35}
.P-del li::before{content:"";flex:none;width:7px;height:8px;clip-path:""" + HEX + """;background:#FF5A4E}
.P-cta{display:inline-flex;align-items:center;gap:12px;height:56px;padding:0 8px 0 26px;border-radius:999px;background:#D2332A;color:#fff!important;font-weight:700;font-size:16px;white-space:nowrap;box-shadow:0 20px 40px -18px rgba(210,51,42,.85);transition:background-color .25s}
.P-cta i{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P svg path,.P-cta svg{vector-effect:none}
.P-cta svg,.P-more svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P a:focus-visible,.P button:focus-visible{outline:3px solid #fff;outline-offset:3px}
.P-up{opacity:0;transform:translateY(22px);transition:opacity .8s ease var(--d,0s),transform .9s cubic-bezier(.2,.7,.2,1) var(--d,0s)}
.P.in .P-up{opacity:1;transform:none}
.P:not(.in) .P-svg{visibility:hidden}
.P-end{display:flex;align-items:center;justify-content:space-between;gap:24px;margin-top:clamp(40px,4vw,56px);padding:26px 28px 26px 32px;border-radius:24px;border:1px solid rgba(255,255,255,.1);background:linear-gradient(100deg,rgba(210,51,42,.16),rgba(255,255,255,.02) 55%)}
.P-end b{display:block;font-size:21px;font-weight:800;letter-spacing:-.025em}.P-end p{color:#B4AFA5;font-size:15.5px;margin-top:4px!important}
@media (max-width:860px){.P{padding:76px 16px!important}.P h2{font-size:40px}.P-lead{font-size:16px}.P h3{font-size:21px}
.P-end{flex-direction:column;align-items:stretch;padding:24px 20px}.P-cta{justify-content:space-between}}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}.P-up{opacity:1;transform:none}}
"""
END = (f'<div class="P-end P-up"><div><b>Not sure which service you need?</b><p>Tell us what happened and we will point you to the right one.</p></div>'
       f'<a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a></div>')
REVEAL = """
const root = document.querySelector('.P');
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { root.classList.add('in'); io.disconnect(); } }), { threshold: .12 });
io.observe(root);
"""

# ---------------- A: tabbed card grid ----------------
def card_a(i, s):
    k, c, t, d, dl = s
    return (f'<li class="P-card P-up" data-c="{c}" style="--d:{.05 * (i % 3) + .1:.2f}s"><div class="P-art"><span class="P-cat P-{c}">{CATS[c]}</span><div class="P-ico">{icon(k)}</div></div>'
            f'<div class="P-body"><h3>{t}</h3><p>{d}</p><ul class="P-del">' + ''.join(f'<li>{x}</li>' for x in dl) + '</ul>'
            f'<a class="P-more" href="{CONTACT}" aria-label="Ask about {t}">Ask about this service {ARROW}</a></div></li>')
TABS = [('all', 'All services', 9), ('crypto', 'Crypto fraud', 5), ('risk', 'Investigations & risk', 4)]
HTML_A = ('<div class="P-in"><div class="P-head P-up"><div><span class="P-kick">What we do</span><h2>Nine services.<br><span class="P-o">One standard of evidence.</span></h2></div>'
          '<div><p class="P-lead">From tracing stolen crypto to checking a business partner, every case gets the same careful, documented work. Pick a service to see what is included.</p>'
          '<div class="P-tabs" role="tablist" aria-label="Filter services">' + ''.join(
              f'<button type="button" role="tab" aria-selected="{"true" if f == "all" else "false"}" data-f="{f}">{l}<i>{n}</i></button>' for f, l, n in TABS) + '</div></div></div>'
          '<ul class="P-grid">' + ''.join(card_a(i, s) for i, s in enumerate(SV)) + '</ul>' + END + '</div>')
CSS_A = """
.P{background:radial-gradient(900px 500px at 85% 0,rgba(210,51,42,.10),transparent 70%),#0F1216}
.P-head{display:grid;grid-template-columns:1.1fr 1fr;gap:48px;align-items:end;margin-bottom:clamp(40px,4vw,60px)}
.P-tabs{display:flex;flex-wrap:wrap;gap:8px;margin-top:26px}
.P-tabs button{all:unset;box-sizing:border-box;cursor:pointer;display:inline-flex!important;align-items:center;gap:10px;height:46px!important;padding:0 8px 0 18px!important;border-radius:999px!important;border:1px solid rgba(255,255,255,.14)!important;background:rgba(255,255,255,.03)!important;color:#D9D4CB!important;font:700 14.5px "Manrope",sans-serif!important;transition:background-color .25s,border-color .25s,color .25s;white-space:nowrap}
.P-tabs button i{font-style:normal;display:grid;place-items:center;min-width:30px;height:30px;padding:0 8px;border-radius:999px;background:rgba(255,255,255,.08);font:500 12px "Roboto Mono",monospace}
.P-tabs button:hover{border-color:rgba(255,255,255,.4)!important}
.P-tabs button[aria-selected="true"]{background:#F2EEE6!important;color:#0F1216!important;border-color:#F2EEE6!important}
.P-tabs button[aria-selected="true"] i{background:#D2332A;color:#fff}
.P .P-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.P-card{display:flex;flex-direction:column;border-radius:26px;border:1px solid rgba(255,255,255,.09);background:linear-gradient(180deg,#171B21,#13171C);overflow:hidden;transition:border-color .35s,transform .45s cubic-bezier(.2,.7,.2,1),box-shadow .45s}
.P-card:hover{border-color:rgba(255,90,78,.45);transform:translateY(-4px);box-shadow:0 30px 60px -30px rgba(0,0,0,.8)}
.P-card.P-hide{display:none}
.P-art{position:relative;height:190px;display:grid;place-items:center;border-bottom:1px solid rgba(255,255,255,.07);
  background:radial-gradient(260px 160px at 50% 60%,rgba(255,90,78,.10),transparent 70%),linear-gradient(rgba(150,165,185,.07) 1px,transparent 1px) 0 0/24px 24px,linear-gradient(90deg,rgba(150,165,185,.07) 1px,transparent 1px) 0 0/24px 24px}
.P-art[data-x]{}
.P-ico{width:128px;height:128px}
.P-cat{position:absolute;top:16px;left:16px;padding:6px 11px;border-radius:999px;font:500 11.5px "Roboto Mono",monospace;background:rgba(15,18,22,.8);border:1px solid rgba(255,90,78,.4);color:#FF8A80}
.P-cat.P-risk{border-color:rgba(242,169,59,.45);color:#F7C77A}
.P-body{display:flex;flex-direction:column;flex:1;padding:26px 26px 24px}
.P-body>p{margin-top:12px!important;color:#ABA69C;font-size:15.5px;line-height:1.62}
.P .P-del{display:grid;gap:9px;margin:20px 0 24px;padding-top:20px;border-top:1px dashed rgba(255,255,255,.12)}
.P-more{margin-top:auto;display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:15px;color:#FF5A4E!important;transition:gap .3s}
.P-more:hover{gap:13px}
@media (max-width:1100px){.P .P-grid{grid-template-columns:1fr 1fr}.P-head{grid-template-columns:1fr;gap:20px}}
@media (max-width:860px){.P .P-grid{grid-template-columns:1fr;gap:14px}
.P-tabs{flex-wrap:nowrap;overflow-x:auto;margin:22px -16px 0;padding:0 16px;scrollbar-width:none}.P-tabs::-webkit-scrollbar{display:none}
.P-tabs button{height:42px!important;font-size:13.5px!important}
.P-card{display:grid;grid-template-columns:1fr}.P-art{height:150px}.P-ico{width:104px;height:104px}.P-body{padding:22px 20px 20px}.P-body>p{font-size:15px}}
"""
JS_A = REVEAL + """
const tabs = root.querySelectorAll('.P-tabs button'), cards = root.querySelectorAll('.P-card');
tabs.forEach(b => b.addEventListener('click', () => {
  tabs.forEach(x => x.setAttribute('aria-selected', x === b ? 'true' : 'false'));
  const f = b.dataset.f; let n = 0;
  cards.forEach(c => { const show = f === 'all' || c.dataset.c === f; c.classList.toggle('P-hide', !show);
    if (show && !matchMedia('(prefers-reduced-motion: reduce)').matches) { c.style.setProperty('--d', (n++ % 3) * .06 + 's'); c.classList.remove('P-up'); void c.offsetWidth;
      c.animate([{ opacity: 0, transform: 'translateY(16px)' }, { opacity: 1, transform: 'none' }], { duration: 600, delay: (n - 1) % 3 * 60, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards' }); } });
}));
"""

# ---------------- B: editorial rows ----------------
def row_b(s):
    k, c, t, d, dl = s
    return (f'<article class="P-row P-up"><div class="P-ic">{icon(k)}</div><div class="P-tx"><h3>{t}</h3><p>{d}</p></div>'
            '<ul class="P-del">' + ''.join(f'<li>{x}</li>' for x in dl) + f'</ul><a class="P-go" href="{CONTACT}" aria-label="Ask about {t}">{ARROW}</a></article>')
def grp_b(c):
    items = [s for s in SV if s[1] == c]
    return (f'<div class="P-grp" id="P-{c}"><div class="P-gh P-up"><span>{CATS[c]}</span><i>{len(items)} services</i></div>' + ''.join(row_b(s) for s in items) + '</div>')
HTML_B = ('<div class="P-in"><div class="P-wrap"><aside class="P-side P-up"><span class="P-kick">What we do</span><h2>Services built<br>around <span class="P-o">evidence.</span></h2>'
          '<p class="P-lead">Crypto fraud work and traditional investigations, handled by one Los Angeles team. Every service ends with documented findings you can act on.</p>'
          '<nav class="P-idx" aria-label="Service groups">' + ''.join(f'<a href="#P-{c}"><span>{CATS[c]}</span><i>{sum(1 for s in SV if s[1] == c)}</i></a>' for c in CATS) + '</nav>'
          f'<a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a></aside>'
          '<div class="P-list">' + grp_b('crypto') + grp_b('risk') + '</div></div></div>')
CSS_B = """
.P{background:linear-gradient(180deg,#0F1216,#12161B)}
.P-wrap{display:grid;grid-template-columns:minmax(0,.82fr) minmax(0,2fr);gap:clamp(40px,5vw,80px);align-items:start}
.P-side{position:sticky;top:110px}
.P-side h2{font-size:clamp(40px,3.7vw,58px)}
.P-side .P-lead{margin-top:22px!important;font-size:16.5px}
.P-idx{display:grid;margin:30px 0 32px;border-top:1px solid rgba(255,255,255,.1)}
.P-idx a{display:flex;justify-content:space-between;align-items:center;padding:15px 2px;border-bottom:1px solid rgba(255,255,255,.1);color:#D9D4CB!important;font-weight:700;font-size:15.5px;transition:color .25s,padding .3s}
.P-idx a:hover{color:#FF5A4E!important;padding-left:8px}
.P-idx i{font:500 12.5px "Roboto Mono",monospace;font-style:normal;color:#8F8A81}
.P-grp+.P-grp{margin-top:56px}
.P-gh{display:flex;align-items:baseline;justify-content:space-between;padding-bottom:16px;border-bottom:2px solid #F2EEE6}
.P-gh span{font-weight:800;font-size:15px;letter-spacing:.01em;color:#F2EEE6}
.P-gh i{font:500 12.5px "Roboto Mono",monospace;font-style:normal;color:#FF5A4E}
.P-row{position:relative;display:grid;grid-template-columns:104px minmax(0,1fr) 220px 46px;gap:28px;align-items:center;padding:30px 18px 30px 0;border-bottom:1px solid rgba(255,255,255,.09);transition:background-color .35s,padding .4s cubic-bezier(.2,.7,.2,1)}
.P-row::before{content:"";position:absolute;left:-1px;top:16px;bottom:16px;width:3px;border-radius:3px;background:#D2332A;transform:scaleY(0);transition:transform .4s cubic-bezier(.2,.7,.2,1)}
.P-row:hover{background:linear-gradient(90deg,rgba(210,51,42,.09),transparent 80%);padding-left:18px}
.P-row:hover::before{transform:scaleY(1)}
.P-ic{width:104px;height:104px;border-radius:22px;background:#171B21;border:1px solid rgba(255,255,255,.08);padding:10px}
.P-tx p{margin-top:9px!important;color:#ABA69C;font-size:15.5px;line-height:1.6;max-width:40em}
.P .P-del{display:grid;gap:9px}
.P-go{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;border:1px solid rgba(255,255,255,.18);color:#F2EEE6!important;transition:background-color .3s,border-color .3s,transform .3s}
.P-go svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P-row:hover .P-go{background:#D2332A;border-color:#D2332A;transform:rotate(-35deg)}
@media (max-width:1100px){.P-wrap{grid-template-columns:1fr}.P-side{position:static}.P-row{grid-template-columns:88px minmax(0,1fr) 46px}.P-ic{width:88px;height:88px}.P-row .P-del{grid-column:2;grid-row:2}.P-go{grid-column:3;grid-row:1}}
@media (max-width:860px){.P-idx{margin:24px 0}.P-side .P-cta{width:100%}
.P-row{grid-template-columns:64px minmax(0,1fr);gap:14px 16px;padding:24px 0!important;align-items:start}
.P-row:hover{background:none}.P-row::before{display:none}
.P-ic{width:64px;height:64px;border-radius:16px;padding:5px}
.P-tx{grid-column:1/-1;grid-row:2}.P-tx h3{display:none}
.P-row .P-del{grid-column:1/-1;grid-row:3;display:flex;flex-wrap:wrap;gap:7px}
.P-row .P-del li{padding:6px 11px;border-radius:999px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.09);font-size:12.5px}
.P-row .P-del li::before{width:6px;height:7px}
.P-go{display:none}
.P-row .P-h{display:flex}}
.P-h{display:none;grid-column:2;grid-row:1;align-self:center;font-weight:800;font-size:21px;letter-spacing:-.03em;line-height:1.15}
.P-grp+.P-grp{scroll-margin-top:90px}.P-grp{scroll-margin-top:90px}
"""
# mobile title next to icon: duplicate heading for mobile (aria-hidden)
HTML_B = HTML_B.replace('<div class="P-tx"><h3>', '<div class="P-h" aria-hidden="true">@@</div><div class="P-tx"><h3>')
for s in SV:
    HTML_B = HTML_B.replace('<div class="P-h" aria-hidden="true">@@</div><div class="P-tx"><h3>' + s[2], f'<div class="P-h" aria-hidden="true">{s[2]}</div><div class="P-tx"><h3>' + s[2], 1)
JS_B = REVEAL

# ---------------- C: spotlight bento + mobile carousel ----------------
def card_c(i, s, big=False):
    k, c, t, d, dl = s
    return (f'<li class="P-tile P-up{" P-big" if big else ""}" style="--d:{.06 * (i % 3):.2f}s"><div class="P-glow" aria-hidden="true"></div>'
            f'<div class="P-ico">{icon(k)}</div><div class="P-tb"><span class="P-cat P-{c}">{CATS[c]}</span><h3>{t}</h3><p>{d}</p>'
            '<ul class="P-del">' + ''.join(f'<li>{x}</li>' for x in dl) + '</ul></div></li>')
HTML_C = ('<div class="P-floor" aria-hidden="true"></div><div class="P-in"><div class="P-head P-up"><span class="P-kick">What we do</span><h2>Every service,<br><span class="P-o">one trail of evidence.</span></h2>'
          '<p class="P-lead">Nine services across crypto fraud, investigations and risk, all delivered by the same Los Angeles team and documented the same careful way.</p></div>'
          '<ul class="P-bento">' + card_c(0, SV[0], True) + ''.join(card_c(i, s) for i, s in enumerate(SV[1:], 1)) +
          f'<li class="P-tile P-ctacard P-up"><div><b>Not sure which service fits?</b><p>Tell us what happened. We will review it and recommend the right next step for your case.</p></div>'
          f'<a class="P-cta" href="{CONTACT}">Submit your case <i>{ARROW}</i></a></li></ul>'
          '<div class="P-bar" aria-hidden="true"><i></i></div></div>')
CSS_C = """
.P{background:radial-gradient(1000px 520px at 50% -10%,rgba(210,51,42,.16),transparent 70%),#0F1216}
.P-floor{position:absolute;left:-30%;right:-30%;top:0;height:900px;z-index:-1;pointer-events:none;
  background-image:linear-gradient(rgba(150,165,185,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.08) 1px,transparent 1px);
  background-size:88px 88px;transform:perspective(1000px) rotateX(55deg);transform-origin:50% 0;mask-image:linear-gradient(180deg,transparent,#000 20%,transparent 80%)}
.P-head{text-align:center;max-width:820px;margin:0 auto clamp(44px,5vw,68px)}.P-head .P-lead{margin:22px auto 0!important}
.P .P-bento{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;perspective:1400px}
.P .P-tile{--mx:50%;--my:50%;position:relative;display:flex;flex-direction:column;gap:22px;padding:28px;border-radius:28px;background:rgba(23,27,33,.72);border:1px solid rgba(255,255,255,.08);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);overflow:hidden;transform-style:preserve-3d;transition:transform .5s cubic-bezier(.2,.7,.2,1),border-color .3s}
.P-glow{position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .4s;background:radial-gradient(380px circle at var(--mx) var(--my),rgba(255,90,78,.16),transparent 60%)}
.P-tile::after{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;pointer-events:none;opacity:0;transition:opacity .4s;
  background:radial-gradient(260px circle at var(--mx) var(--my),rgba(255,90,78,.9),transparent 70%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.P-tile:hover .P-glow,.P-tile:hover::after{opacity:1}
.P-ico{width:112px;height:112px;border-radius:24px;padding:10px;background:#12161B;border:1px solid rgba(255,255,255,.07);box-shadow:inset 0 1px 0 rgba(255,255,255,.05)}
.P-cat{display:inline-block;margin-bottom:12px;font:500 11.5px "Roboto Mono",monospace;color:#FF8A80}.P-cat.P-risk{color:#F7C77A}
.P-tb p{margin-top:10px!important;color:#ABA69C;font-size:15.5px;line-height:1.6}
.P .P-tb .P-del{display:flex;flex-wrap:wrap;gap:7px;margin-top:20px}
.P-tb .P-del li{padding:6px 11px;border-radius:999px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.08);font-size:12.5px}
.P-tb .P-del li::before{width:6px;height:7px}
.P .P-big{grid-column:span 2;flex-direction:row;align-items:center;gap:40px;background:linear-gradient(120deg,rgba(210,51,42,.22),rgba(23,27,33,.72) 60%);border-color:rgba(255,90,78,.3)}
.P-big .P-ico{flex:none;width:240px;height:240px;border-radius:32px;padding:22px;background:radial-gradient(circle at 50% 55%,rgba(255,90,78,.16),#12161B 70%)}
.P-big h3{font-size:34px}.P-big .P-tb p{font-size:17px;max-width:30em}
.P .P-ctacard{grid-column:span 2;flex-direction:row;align-items:center;justify-content:space-between;gap:28px;background:linear-gradient(110deg,#D2332A,#9E2019);border-color:transparent}
.P-ctacard b{display:block;font-size:26px;font-weight:800;letter-spacing:-.03em}.P-ctacard p{margin-top:8px!important;color:rgba(255,255,255,.82);font-size:15.5px;line-height:1.55;max-width:34em}
.P-ctacard .P-cta{background:#0F1216;box-shadow:none;flex:none}.P-ctacard .P-cta:hover{background:#000}
.P-bar{display:none}
@media (max-width:1100px){.P .P-bento{grid-template-columns:1fr 1fr}.P-big,.P-ctacard{grid-column:span 2}}
@media (max-width:860px){
.P-head{text-align:left}.P-head .P-lead{margin:18px 0 0!important}
.P .P-bento{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -16px;padding:4px 16px 8px;scrollbar-width:none;perspective:none}
.P .P-bento::-webkit-scrollbar{display:none}
.P .P-tile{flex:0 0 84%;scroll-snap-align:center;padding:22px;gap:18px;border-radius:24px}
.P .P-big,.P .P-ctacard{flex-direction:column;align-items:flex-start;gap:18px}
.P-big .P-ico{width:112px;height:112px;padding:10px;border-radius:24px}.P-big h3{font-size:23px}.P-big .P-tb p{font-size:15.5px}
.P-ico{width:96px;height:96px}
.P .P .P-ctacard{justify-content:flex-end}.P-ctacard .P-cta{width:100%;justify-content:space-between}
.P-bar{display:block;height:3px;margin:22px 0 0;border-radius:3px;background:rgba(255,255,255,.1);overflow:hidden}
.P-bar i{display:block;height:100%;width:10%;border-radius:3px;background:#FF5A4E;transform-origin:0 0}}
"""
JS_C = REVEAL + """
const tiles = root.querySelectorAll('.P-tile'), fine = matchMedia('(hover:hover) and (pointer:fine)').matches, still = matchMedia('(prefers-reduced-motion: reduce)').matches;
if (fine) tiles.forEach(t => {
  t.addEventListener('pointermove', e => { const r = t.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    t.style.setProperty('--mx', x * 100 + '%'); t.style.setProperty('--my', y * 100 + '%');
    if (!still) t.style.transform = `rotateX(${(.5 - y) * 5}deg) rotateY(${(x - .5) * 6}deg) translateZ(0)`; });
  t.addEventListener('pointerleave', () => { t.style.transform = ''; });
});
const rail = root.querySelector('.P-bento'), bar = root.querySelector('.P-bar i');
const upd = () => { const m = rail.scrollWidth - rail.clientWidth; const p = m > 0 ? rail.scrollLeft / m : 0;
  bar.style.width = (100 * rail.clientWidth / rail.scrollWidth) + '%'; bar.style.transform = `translateX(${p * (rail.scrollWidth / rail.clientWidth - 1) * 100}%)`; };
rail.addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd();
"""

def page(P, html, css, js, sid):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE}{css}</style>
<section class="P" id="{sid}" aria-label="Our services">
{html}
</section>
<script>(()=>{{{js}}})();</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'P-", f"'{P}-"), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), ('keyframes P-', f'keyframes {P}-'), ('animation:P-', f'animation:{P}-'), (' P-', f' {P}-')]:
        block = block.replace(a, b)
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body style="margin:0;background:#0F1216">\n{block}\n</body></html>\n')
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')

page('sa', HTML_A, CSS_A, JS_A, 'services-grid')
page('sb', HTML_B, CSS_B, JS_B, 'services-grid')
page('sc', HTML_C, CSS_C, JS_C, 'services-grid')
print('ok')
