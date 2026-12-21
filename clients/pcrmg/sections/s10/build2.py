# About page v2 (design 2 extended): more copy, approach, services, leadership photo, red verify, business FAQ.
import json, html as Hh
exec(open(__file__.replace('build2.py', 'build.py')).read().split("page('aa'")[0])

PHOTO = 'https://pcrmg.llc/wp-content/uploads/2026/12/CEO.png'
LEAD2 = ('Premier Consulting & Risk Management Group, LLC (PCRMG) is a California investigation and risk management company based in Los Angeles. '
         'We have been in business since April 2019, accredited by the Better Business Bureau since June 2019, and rated A+. '
         'We provide investigations, threat and fraud assessment, risk management, background checks and security, and we help victims of crypto fraud '
         'understand where their money went with clear blockchain tracing reports they can take to police, exchanges and attorneys.')
TIMELINE2 = [
 ('Apr 26, 2019', 'Business started', 'PCRMG opens in Los Angeles with one goal: give people and businesses clear, documented answers. Our first services are investigations, background checks and risk management.'),
 ('May 28, 2019', 'LLC formed', 'We register Premier Consulting & Risk Management Group, LLC with the California Secretary of State, entity No. 201915110707, so clients always work with a fully registered company.'),
 ('Jun 27, 2019', 'BBB accredited', 'One month after forming, we become accredited by the Better Business Bureau and commit to its standards for honesty and customer care. Today we hold an A+ rating.'),
 ('Today', '7 years in business', 'We offer investigations, threat and fraud assessment, risk management, background checks and security, plus blockchain tracing reports for people who have lost crypto to scams.'),
]
CREDS2 = [
 ('California investigation license', 'No. 188693', 'Issued by the California Bureau of Security and Investigative Services (BSIS), the state agency that licenses private investigators. Check the license status on the DCA license search.', DCA, 'Verify on CA DCA', 'lic'),
 ('California LLC registration', 'No. 201915110707', 'Registered with the California Secretary of State on May 28, 2019. Search the entity number on bizfile to see our company record.', SOS, 'Verify on CA SOS', 'llc'),
 ('BBB accreditation', 'A+ rating', 'Accredited since June 27, 2019, BBB file 1083734. See our rating, business details and complaint history on our BBB profile.', BBB, 'Verify on BBB', 'bbb'),
]
I_EYE = '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'
I_LOCK = '<rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/>'
I_SCALE = '<path d="M12 4v16M5 20h14M6 8h12"/><path d="m6 8-3 6a3 3 0 0 0 6 0zM18 8l-3 6a3 3 0 0 0 6 0z"/>'
I_DOC = '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>'
I_TRACE = '<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M7 7l3.8 9M17 7l-3.8 9M7.2 6h9.6"/>'
I_SEARCH = '<circle cx="10.5" cy="10.5" r="6"/><path d="m20 20-5-5"/>'
I_ALERT = '<path d="M12 3 2.5 20h19z"/><path d="M12 10v4M12 17h.01"/>'
I_SHIELD = '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/>'
I_USER = '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.4-6 8-6s6.5 2 8 6"/>'
I_KEY = '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3M15 8l2 2"/>'
APPROACH = [
 (I_EYE, 'Facts, not promises', 'Before any work begins, we tell you what can and cannot be traced in your case. We never guarantee that funds will be recovered.'),
 (I_DOC, 'Evidence you can use', 'Every finding in our reports is tied to real blockchain transactions and written so police, exchanges, banks and attorneys can follow it.'),
 (I_LOCK, 'Confidential by default', 'Your case details, documents and conversations are handled confidentially and used only for your investigation.'),
 (I_SCALE, 'Accountable', 'We are a registered California company with a public BBB profile, so you always know exactly who you are working with.'),
]
SERVICES2 = [
 (I_SEARCH, 'Investigations', 'Fact-finding for individuals and businesses, documented clearly so you can make decisions and take action.'),
 (I_TRACE, 'Crypto tracing reports', 'We follow stolen funds across wallets and blockchains and document where they went, including any exchanges they reached.'),
 (I_ALERT, 'Threat & fraud assessment', 'We review scams, suspicious contacts and fraud risks so you understand what you are dealing with before you act.'),
 (I_SHIELD, 'Risk management', 'Practical guidance to reduce your exposure to fraud, theft and other risks to your money and business.'),
 (I_USER, 'Background checks', 'Research on people and companies before you trust them with your money, information or business.'),
 (I_KEY, 'Security', 'Security consulting to help protect people, information and assets.'),
]
BIZ_FAQ = [
 ('Is PCRMG a registered company?', 'Yes. Premier Consulting & Risk Management Group, LLC is registered with the California Secretary of State as a limited liability company, entity No. 201915110707, formed on May 28, 2019. You can look it up on the Secretary of State\u2019s bizfile search.'),
 ('Is PCRMG licensed in California?', 'PCRMG holds California investigation license No. 188693, issued by the Bureau of Security and Investigative Services (BSIS). You can check the current status of the license at any time on the California DCA license search.'),
 ('Is PCRMG accredited by the BBB?', 'Yes. We have been accredited by the Better Business Bureau since June 27, 2019, and hold an A+ rating. Our BBB file number is 1083734, and you can see our full profile on bbb.org.'),
 ('Who leads PCRMG?', 'Frank Henry is the principal of Premier Consulting & Risk Management Group, LLC.'),
 ('Where is PCRMG based?', 'Our office is in Los Angeles, California, ZIP code 90045-6726.'),
 ('Can PCRMG recover my stolen crypto?', 'No. We do not recover, hold or freeze funds, and no one can honestly guarantee recovery. We trace where your crypto went and document it in a forensic report that police, exchanges and attorneys can act on.'),
 ('How is my information protected?', 'Your case details are handled confidentially and used only for your investigation.'),
 ('How do I contact PCRMG?', 'Call +1 (352) 219-5364, email support@pcrmg.llc, or submit your case through our contact form. An investigator will review it and reply with clear next steps.'),
]

B2 = """
.P .P-vf{background:#D2332A;border-color:#D2332A;color:#fff!important;box-shadow:0 14px 28px -14px rgba(210,51,42,.8)}
.P .P-vf:hover{background:#B92A22;border-color:#B92A22}
.P-cr p{font-size:16px;line-height:1.6}
.P-g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.P-g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.P-tile{padding:28px;display:flex;flex-direction:column;gap:14px;min-width:0;transition:border-color .3s}
.P-tile:hover{border-color:rgba(255,90,78,.4)}
.P-tile h3{font-size:20px;font-weight:800;letter-spacing:-.02em;line-height:1.2}
.P-tile p{color:#B4AFA5;font-size:16px;line-height:1.6}
.P-tile .P-hx{width:46px;height:46px}.P-tile .P-hx svg{width:21px;height:21px}
.P-sv{flex-direction:row;align-items:flex-start;gap:18px}
.P-sv>div{display:flex;flex-direction:column;gap:8px;min-width:0}
.P-sv .P-hx::before{background:rgba(210,51,42,.16)}.P-sv .P-hx{color:#FF5A4E}
.P-sv:hover .P-hx::before{background:linear-gradient(160deg,#FF5A4E,#A8241D)}.P-sv:hover .P-hx{color:#fff}
.P-lead2{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:16px;align-items:stretch}
.P-photo{position:relative;overflow:hidden;min-height:420px;padding:0}
.P-photo img{position:absolute;inset:0;width:100%!important;height:100%!important;max-width:none!important;object-fit:cover;object-position:50% 15%;border-radius:0!important}
.P-photo::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 55%,rgba(15,18,22,.92))}
.P-pn{position:absolute;left:24px;right:24px;bottom:22px;z-index:1}
.P-pn b{display:block;font-size:24px;font-weight:800;letter-spacing:-.02em}
.P-pn span{display:inline-flex;margin-top:8px;height:30px;align-items:center;padding:0 12px;border-radius:999px;background:#D2332A;color:#fff;font-size:13.5px;font-weight:700}
.P-bio{padding:32px;display:flex;flex-direction:column;gap:22px}
.P-bio h3{font-size:clamp(24px,2.2vw,32px);font-weight:800;letter-spacing:-.03em;line-height:1.1}
.P-bio>p{color:#B4AFA5;font-size:16.5px;line-height:1.7}
.P-faq{max-width:960px;margin:0 auto;display:grid;gap:12px}
.P-q{margin:0!important;padding:0!important;border-radius:18px!important;background:linear-gradient(180deg,#1A1F26,#13161B)!important;border:1px solid rgba(255,255,255,.08)!important;transition:border-color .3s}
.P-q[open]{border-color:rgba(255,90,78,.45)!important}
.P-q summary{list-style:none!important;display:flex;align-items:center;gap:18px;cursor:pointer;outline:none;padding:22px 26px;color:#F2EEE6;font-weight:700;font-size:clamp(17px,1.4vw,20px);line-height:1.35;-webkit-tap-highlight-color:transparent}
.P-q summary::-webkit-details-marker{display:none}.P-q summary::marker{content:none}
.P-q summary:focus-visible{outline:2px solid #FF5A4E;outline-offset:-2px;border-radius:18px}
.P-qt{flex:1;min-width:0}
.P-pm{position:relative;flex:none;width:36px;height:36px;border-radius:50%;border:1px solid rgba(255,255,255,.14);transition:background-color .3s,border-color .3s,transform .4s cubic-bezier(.2,.7,.2,1)}
.P-pm::before,.P-pm::after{content:"";position:absolute;left:50%;top:50%;width:14px;height:2px;margin:-1px 0 0 -7px;border-radius:2px;background:#F2EEE6;transition:transform .4s cubic-bezier(.2,.7,.2,1)}
.P-pm::after{transform:rotate(90deg)}
.P-q[open] .P-pm{background:#D2332A;border-color:#D2332A;transform:rotate(180deg)}.P-q[open] .P-pm::after{transform:rotate(0)}
.P-a{overflow:hidden}.P-a p{padding:0 26px 24px;color:#B4AFA5;font-size:16.5px;line-height:1.7}
@media (max-width:1100px){.P-g4{grid-template-columns:1fr 1fr}}
@media (max-width:980px){.P-g3{grid-template-columns:1fr}.P-lead2{grid-template-columns:1fr}.P-photo{min-height:0;aspect-ratio:4/4.4}}
@media (max-width:860px){.P-g4{grid-template-columns:1fr;gap:12px}.P-g3{gap:12px}.P-tile{padding:22px}.P-bio{padding:22px}
.P-q summary{padding:18px;gap:14px;font-size:17px}.P-pm{width:32px;height:32px}.P-a p{padding:0 18px 20px;font-size:16px}}
"""

def creds2():
    return '<div class="P-creds">' + ''.join(
        f'<article class="P-cr P-card P-rv"><span class="P-hx" aria-hidden="true"><svg viewBox="0 0 24 24">{ICON[k]}</svg></span>'
        f'<div><small>{t}</small><h3>{n}</h3></div><p>{d}</p><a class="P-vf" href="{u}"{EXT}>{v} {EXTI}</a></article>' for t, n, d, u, v, k in CREDS2) + '</div>'
def tiles(items, cls, grid, svc=False):
    if svc:
        return f'<div class="{grid}">' + ''.join(f'<article class="P-tile P-sv P-card P-rv"><span class="P-hx" aria-hidden="true"><svg viewBox="0 0 24 24">{ic}</svg></span><div><h3>{t}</h3><p>{d}</p></div></article>' for ic, t, d in items) + '</div>'
    return f'<div class="{grid}">' + ''.join(f'<article class="P-tile P-card P-rv"><span class="P-hx" aria-hidden="true"><svg viewBox="0 0 24 24">{ic}</svg></span><h3>{t}</h3><p>{d}</p></article>' for ic, t, d in items) + '</div>'
def faq():
    return '<div class="P-faq">' + ''.join(
        f'<details class="P-q P-rv"{" open" if i == 0 else ""}><summary><span class="P-qt">{Hh.escape(q)}</span><span class="P-pm" aria-hidden="true"></span></summary><div class="P-a"><p>{Hh.escape(a)}</p></div></details>'
        for i, (q, a) in enumerate(BIZ_FAQ)) + '</div>'

def body_b2():
    hero = f'<div class="P-hero P-rv"><span class="P-kick">About PCRMG</span><h1 id="P-title">{H1}</h1><p class="P-lead">{LEAD2}</p>{CTA}</div>'
    tl = '<div class="P-tl">' + ''.join(f'<div class="P-ev P-rv"><span class="P-dot" aria-hidden="true"></span><div class="P-card"><small>{d}</small><h3>{t}</h3><p>{x}</p></div></div>' for d, t, x in TIMELINE2) + '</div>'
    lead = (f'<div class="P-lead2"><figure class="P-photo P-card P-rv" style="margin:0"><img src="{PHOTO}" alt="Frank Henry, Principal of PCRMG" decoding="async">'
            f'<figcaption class="P-pn"><b>Frank Henry</b><span>Principal</span></figcaption></figure>'
            f'<div class="P-bio P-card P-rv"><h3>Led from Los Angeles since 2019.</h3>'
            f'<p>Frank Henry is the principal of Premier Consulting & Risk Management Group, LLC. Under his leadership, PCRMG has operated from Los Angeles since 2019, '
            f'built an A+ BBB rating, and grown from investigations and risk management into blockchain tracing for crypto fraud victims.</p>{sheet()}</div></div>')
    return (hero + stats()
            + SEC('Our story.', 'Seven years of investigation work in Los Angeles, from our first case to today.', tl)
            + SEC('Our approach.', 'Four principles guide every case we take on, big or small.', tiles(APPROACH, '', 'P-g4'))
            + SEC('What we do.', 'Investigation and risk services for individuals and businesses, including blockchain tracing for crypto fraud victims.', tiles(SERVICES2, '', 'P-g3', True))
            + SEC('Leadership.', 'The person responsible for our work and our clients.', lead)
            + SEC('Licensed, registered and accredited.', 'Every number below is public. Check each one yourself on the official government and BBB websites.', creds2())
            + SEC('Our standards.', 'We give you facts, not promises. Here is what you can expect from us, and what we will never do.', std())
            + SEC('Questions about PCRMG.', 'Common questions about our company, our credentials and how we work.', faq())
            + END)

FAQ_JS = """
(() => { const r = document.querySelector('.P'); if (!r) return; const qs = [...r.querySelectorAll('.P-q')];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const anim = (d, open) => { const a = d.querySelector('.P-a'); if (reduce || !a.animate){ d.open = open; return; }
    if (open){ d.open = true; const h = a.scrollHeight; a.animate([{height:'0px',opacity:0},{height:h+'px',opacity:1}],{duration:360,easing:'cubic-bezier(.2,.7,.2,1)'}); }
    else { const h = a.scrollHeight; a.animate([{height:h+'px',opacity:1},{height:'0px',opacity:0}],{duration:260,easing:'cubic-bezier(.4,0,.2,1)'}).onfinish = () => { d.open = false; }; } };
  qs.forEach(d => d.querySelector('summary').addEventListener('click', e => { e.preventDefault(); const o = !d.open; if (o) qs.forEach(x => { if (x !== d && x.open) anim(x, false); }); anim(d, o); }));
})();
"""
JS = JS + FAQ_JS
LD = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in BIZ_FAQ]}, ensure_ascii=False)
_page = page
def page(P, body, css):
    _page(P, body, css)
    for f in (OUT / f'{P}.html', OUT / f'{P}-elementor.txt'):
        t = f.read_text().replace('</section>\n<script>', f'</section>\n<script type="application/ld+json">{LD}</script>\n<script>', 1)
        f.write_text(t)
page('ab2', body_b2(), B + B2)
print('ok')
