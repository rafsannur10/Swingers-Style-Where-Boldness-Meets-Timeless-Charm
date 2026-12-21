# FAQ: 3 designs. Writes fa/fb/fc .html + -elementor.txt
import pathlib, json, html as H
OUT = pathlib.Path(__file__).parent
CONTACT = '/contact-crypto-scam-recovery/'
I_TRACE = '<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M7 7l3.8 9M17 7l-3.8 9M7.2 6h9.6"/>'
I_DOC = '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6"/><path d="m9 17 1.6 1.6L14 15.2"/>'
I_SHIELD = '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>'
CATS = [('trace', 'Tracing', I_TRACE), ('report', 'Your report', I_DOC), ('safety', 'Cost & safety', I_SHIELD)]
FAQ = [
 ('trace', 'Can you get my stolen crypto back?',
  'We do not recover funds, and no one can honestly guarantee recovery. What we do is trace where your crypto went and document it in a forensic report. Police, exchanges and attorneys can use that report to act, and exchanges can sometimes freeze funds when they receive clear evidence.'),
 ('report', 'What is a crypto tracing report?',
  'It is a professional document that shows how your funds moved on the blockchain. It includes a visual fund-flow map, the wallets involved, transaction details and our findings, written so non-technical readers can follow it.'),
 ('report', 'What do I need to start a case?',
  'Send us the wallet addresses involved, the transaction IDs (hashes), dates and amounts, plus any screenshots, emails or chat messages from the scammer. If you are missing something, send what you have and we will tell you what else helps.'),
 ('trace', 'How long does an investigation take?',
  'It depends on how many transactions, wallets and blockchains are involved. After we review your case, we give you a clear timeline before any work begins.'),
 ('report', 'Can I give the report to police or the FBI IC3?',
  'Yes. The report is written to support complaints to local police and the FBI Internet Crime Complaint Center (IC3), and requests to exchanges or your attorney. We guide you on where to send it.'),
 ('safety', 'How much does an investigation cost?',
  'Every case is different. After reviewing your information, we give you a clear quote for your case before any work begins, so you know the cost up front.'),
 ('safety', 'Is my information kept private?',
  'Yes. Your case details are handled confidentially and used only for your investigation.'),
 ('safety', 'Someone offered to recover my funds for a fee. Is that real?',
  'Be very careful. Recovery scams often target people who have already lost crypto. Legitimate investigators do not guarantee recovery and do not ask you to pay to unlock or release funds. If in doubt, contact us before you pay anyone.'),
]

FLOOR_CSS = """
.P-floor{position:absolute;left:-30%;right:-30%;top:-10%;bottom:-40%;z-index:-2;pointer-events:none;
  background-image:linear-gradient(rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(rgba(150,165,185,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.04) 1px,transparent 1px);
  background-size:96px 96px,96px 96px,12px 12px,12px 12px;transform:perspective(1100px) rotateX(38deg);transform-origin:50% 0;mask-image:linear-gradient(180deg,transparent,#000 15%,#000 75%,transparent)}
.P-glow{position:absolute;inset:0;z-index:-2;pointer-events:none;background:radial-gradient(620px 520px at 50% 30%,rgba(210,51,42,.13),transparent 70%)}
"""
BASE = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  position:relative;overflow:hidden;isolation:isolate;padding:clamp(80px,9vw,136px) max(20px,10%);font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;background:#0F1216}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h2,.P h3,.P p{margin:0;padding:0}
.P h2{font-weight:800;font-size:clamp(42px,4.8vw,76px);line-height:.95;letter-spacing:-.05em;color:#F2EEE6}
.P-lead{margin-top:16px!important;color:#A9A49A;font-size:17.5px;line-height:1.55}
.P-q{margin:0!important;border:0!important;padding:0!important;background:none!important}
.P-q summary{list-style:none!important;display:flex;align-items:center;gap:18px;cursor:pointer;outline:none;padding:24px 28px;color:#F2EEE6;font-weight:700;font-size:clamp(18px,1.45vw,21px);line-height:1.35;letter-spacing:-.015em;-webkit-tap-highlight-color:transparent}
.P-q summary::-webkit-details-marker{display:none}.P-q summary::marker{content:none}
.P-q summary:focus-visible{outline:2px solid #FF5A4E;outline-offset:-2px;border-radius:14px}
.P-qt{flex:1;min-width:0}
.P-pm{position:relative;flex:none;width:38px;height:38px;border-radius:50%;border:1px solid rgba(255,255,255,.14);transition:background-color .3s,border-color .3s,transform .4s cubic-bezier(.2,.7,.2,1)}
.P-pm::before,.P-pm::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:2px;margin:-1px 0 0 -7px;border-radius:2px;background:#F2EEE6;transition:transform .4s cubic-bezier(.2,.7,.2,1)}
.P-pm::after{transform:rotate(90deg)}
.P-q[open] .P-pm{background:#D2332A;border-color:#D2332A;transform:rotate(180deg)}
.P-q[open] .P-pm::after{transform:rotate(0)}
.P-q summary:hover .P-pm{border-color:#FF5A4E}
.P-a{overflow:hidden}
.P-a p{padding:0 28px 26px;color:#B4AFA5;font-size:16.5px;line-height:1.7;max-width:62em}
.P-cta{display:inline-flex;align-items:center;gap:12px;height:56px;padding:0 8px 0 28px;border-radius:999px;background:#D2332A;color:#fff!important;text-decoration:none!important;font-weight:700;font-size:16px;box-shadow:0 20px 40px -18px rgba(210,51,42,.8);transition:background-color .25s}
.P-cta i{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P-cta:focus-visible{outline:3px solid #fff;outline-offset:4px}
.P-ic{fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.P-rv{opacity:0;transform:translateY(16px);transition:opacity .6s ease,transform .7s cubic-bezier(.2,.7,.2,1)}
.P.in .P-rv{opacity:1;transform:none}
"""
MOBILE = """
@media (max-width:860px){
.P{padding:68px 16px!important}
.P-lead{font-size:16px}
.P-q summary{padding:20px 18px;gap:14px;font-size:17px}
.P-pm{width:34px;height:34px}
.P-a p{padding:0 18px 22px;font-size:16px}
.P-cta{width:100%;justify-content:space-between}
}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}.P-rv{opacity:1;transform:none}}
"""

# A: one centered ledger panel with hairline rows and numbers
A = """
.P-head{text-align:center;max-width:760px;margin:0 auto clamp(44px,5vw,64px)}
.P-list{max-width:900px;margin:0 auto;border-radius:24px;background:linear-gradient(180deg,#1A1F26,#13161B);border:1px solid rgba(255,255,255,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.05),0 40px 80px -50px rgba(0,0,0,.9);overflow:hidden}
.P-q{position:relative}
.P-q+.P-q{border-top:1px solid rgba(255,255,255,.07)!important}
.P-q::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:linear-gradient(180deg,#FF5A4E,#B92A22);transform:scaleY(0);transform-origin:top;transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.P-q[open]::before{transform:none}
.P-q[open]{background:rgba(255,255,255,.02)!important}
.P-n{flex:none;width:30px;font:500 13.5px "Roboto Mono",monospace;color:#FF5A4E}
.P-a p{padding-left:76px}
.P-end{display:flex;flex-direction:column;align-items:center;gap:16px;margin-top:clamp(40px,5vw,60px);text-align:center}
.P-end p{color:#A9A49A;font-size:16.5px}
@media (max-width:860px){.P-head{margin-bottom:32px}.P-list{border-radius:18px}.P-n{display:none}.P-a p{padding-left:18px}.P-end{margin-top:32px}}
"""
# B: left header + help card, right separate cards
B = """
.P-wrap{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(40px,5vw,80px);max-width:1240px;margin:0 auto;align-items:start}
.P-side{position:sticky;top:100px}
.P-help{margin-top:36px;padding:28px;border-radius:22px;background:linear-gradient(160deg,#D2332A,#8E1F19);box-shadow:0 30px 60px -30px rgba(210,51,42,.6);position:relative;overflow:hidden}
.P-help h3{font-size:22px;font-weight:800;letter-spacing:-.02em;color:#fff}
.P-help p{margin-top:8px!important;color:rgba(255,255,255,.82);font-size:16px;line-height:1.6}
.P-help .P-cta{margin-top:22px;background:#fff;color:#B92A22!important;box-shadow:none}
.P-help .P-cta i{background:rgba(185,42,34,.12)}
.P-help .P-cta:hover{background:#F2EEE6}
.P-list{display:grid;gap:12px}
.P-q{border-radius:18px!important;background:linear-gradient(180deg,#1A1F26,#13161B)!important;border:1px solid rgba(255,255,255,.08)!important;transition:border-color .3s}
.P-q[open]{border-color:rgba(255,90,78,.45)!important}
.P-q:hover{border-color:rgba(255,255,255,.16)!important}
.P-q[open]:hover{border-color:rgba(255,90,78,.6)!important}
@media (max-width:980px){.P-wrap{grid-template-columns:1fr;gap:32px}.P-side{position:static;text-align:center}.P-help{text-align:left}}
@media (max-width:860px){.P-help{margin-top:28px;padding:22px}.P-list{gap:10px}.P-q{border-radius:16px!important}}
"""
# C: centered header, category tabs, card accordion with category hex
C = """
.P-head{text-align:center;max-width:760px;margin:0 auto 32px}
.P-tabs{display:flex;justify-content:center;flex-wrap:wrap;gap:10px;margin:0 auto clamp(32px,4vw,48px)}
.P .P-tab,.P .P-tab:hover,.P .P-tab:focus{all:unset;box-sizing:border-box!important;display:inline-flex!important;align-items:center!important;gap:9px!important;height:46px!important;padding:0 20px!important;border-radius:999px!important;cursor:pointer!important;
  font:600 15px/1 "Manrope",system-ui,sans-serif!important;color:#C9C4BA!important;background:rgba(255,255,255,.04)!important;border:1px solid rgba(255,255,255,.1)!important;white-space:nowrap!important;text-transform:none!important;transition:background-color .25s,color .25s,border-color .25s!important}
.P .P-tab svg{width:17px;height:17px}
.P .P-tab:hover{color:#fff!important;border-color:rgba(255,255,255,.22)!important}
.P .P-tab[aria-selected="true"]{background:#D2332A!important;border-color:#D2332A!important;color:#fff!important}
.P .P-tab:focus-visible{outline:2px solid #fff!important;outline-offset:3px!important}
.P-list{max-width:900px;margin:0 auto;display:grid;gap:12px}
.P-q{border-radius:18px!important;background:linear-gradient(180deg,#1A1F26,#13161B)!important;border:1px solid rgba(255,255,255,.08)!important;transition:border-color .3s}
.P-q[open]{border-color:rgba(255,90,78,.45)!important}
.P-q[hidden]{display:none!important}
.P-hx{position:relative;flex:none;width:44px;height:44px;display:grid;place-items:center;color:#FF5A4E}
.P-hx::before{content:"";position:absolute;inset:0;clip-path:polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%);background:rgba(210,51,42,.16)}
.P-hx svg{position:relative;width:20px;height:20px}
.P-q[open] .P-hx::before{background:linear-gradient(160deg,#FF5A4E,#A8241D)}.P-q[open] .P-hx{color:#fff}
.P-a p{padding-left:90px}
.P-end{display:flex;flex-direction:column;align-items:center;gap:16px;margin-top:clamp(40px,5vw,60px);text-align:center}
.P-end p{color:#A9A49A;font-size:16.5px}
@media (max-width:860px){.P-head{margin-bottom:24px}.P-tabs{flex-wrap:nowrap;justify-content:flex-start;overflow-x:auto;margin:0 -16px 24px;padding:0 16px;scrollbar-width:none}.P-tabs::-webkit-scrollbar{display:none}
.P .P-tab{height:42px!important;padding:0 16px!important;font-size:14.5px!important}.P-hx{width:38px;height:38px}.P-a p{padding-left:18px}.P-end{margin-top:32px}}
"""

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICONS = {k: ic for k, _, ic in CATS}

def items(kind):
    out = []
    for i, (cat, q, a) in enumerate(FAQ):
        lead = ''
        if kind == 'a': lead = f'<span class="P-n">{i+1:02d}</span>'
        if kind == 'c': lead = f'<span class="P-hx" aria-hidden="true"><svg class="P-ic" viewBox="0 0 24 24">{ICONS[cat]}</svg></span>'
        op = ' open' if i == 0 else ''
        out.append(f'<details class="P-q P-rv" data-cat="{cat}" style="transition-delay:{.1+i*.06:.2f}s"{op}><summary>{lead}<span class="P-qt">{H.escape(q)}</span><span class="P-pm" aria-hidden="true"></span></summary>'
                   f'<div class="P-a"><p>{H.escape(a)}</p></div></details>')
    return ''.join(out)

HEAD = '<h2 id="P-title">Questions, answered.</h2><p class="P-lead">Straight answers about crypto tracing, our reports and what to expect.</p>'
END = f'<div class="P-end P-rv"><p>Have a question about your own case?</p><a class="P-cta" href="{CONTACT}">Talk to an investigator <i>{ARROW}</i></a></div>'
def body(kind):
    if kind == 'a':
        return f'<header class="P-head P-rv">{HEAD}</header><div class="P-list">{items("a")}</div>{END}'
    if kind == 'b':
        return (f'<div class="P-wrap"><aside class="P-side P-rv">{HEAD}<div class="P-help"><h3>Still have questions?</h3><p>Tell us about your case. An investigator will review it and reply with clear next steps.</p>'
                f'<a class="P-cta" href="{CONTACT}">Talk to an investigator <i>{ARROW}</i></a></div></aside><div class="P-list">{items("b")}</div></div>')
    tabs = '<button class="P-tab" type="button" role="tab" aria-selected="true" data-f="all">All questions</button>' + ''.join(
        f'<button class="P-tab" type="button" role="tab" aria-selected="false" data-f="{k}"><svg class="P-ic" viewBox="0 0 24 24" aria-hidden="true">{ic}</svg>{n}</button>' for k, n, ic in CATS)
    return f'<header class="P-head P-rv">{HEAD}</header><div class="P-tabs P-rv" role="tablist" aria-label="FAQ topics">{tabs}</div><div class="P-list">{items("c")}</div>{END}'

JS = """
(() => { const r = document.querySelector('.P'); if (!r) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce) r.classList.add('in'); else new IntersectionObserver((es, o) => es.forEach(e => { if (e.isIntersecting){ r.classList.add('in'); o.disconnect(); } }), { threshold:.08 }).observe(r);
  const qs = [...r.querySelectorAll('.P-q')];
  const anim = (d, open) => { const a = d.querySelector('.P-a');
    if (reduce || !a.animate){ d.open = open; return; }
    if (open){ d.open = true; const h = a.scrollHeight; a.animate([{height:'0px',opacity:0},{height:h+'px',opacity:1}],{duration:380,easing:'cubic-bezier(.2,.7,.2,1)'}); }
    else { const h = a.scrollHeight; const k = a.animate([{height:h+'px',opacity:1},{height:'0px',opacity:0}],{duration:280,easing:'cubic-bezier(.4,0,.2,1)'}); k.onfinish = () => { d.open = false; }; } };
  qs.forEach(d => d.querySelector('summary').addEventListener('click', ev => { ev.preventDefault();
    const open = !d.open; if (open) qs.forEach(o => { if (o !== d && o.open) anim(o, false); }); anim(d, open); }));
  r.querySelectorAll('.P-tab').forEach(t => t.addEventListener('click', () => {
    r.querySelectorAll('.P-tab').forEach(b => b.setAttribute('aria-selected', b === t ? 'true' : 'false'));
    const f = t.dataset.f; qs.forEach(d => { d.hidden = !(f === 'all' || d.dataset.cat === f); });
  }));
})();
"""
LD = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, q, a in FAQ]}, ensure_ascii=False)

def page(P, kind, css):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE}{FLOOR_CSS}{css}{MOBILE}</style>
<section class="P" id="faq" aria-labelledby="P-title">
<div class="P-floor" aria-hidden="true"></div><div class="P-glow" aria-hidden="true"></div>
{body(kind)}
</section>
<script type="application/ld+json">{LD}</script>
<script>{JS}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), (' P-', f' {P}-')]:
        block = block.replace(a, b)
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body style="margin:0">\n{block}\n</body></html>\n')
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')
page('fa', 'a', A)
page('fb', 'b', B)
page('fc', 'c', C)
print('ok')
