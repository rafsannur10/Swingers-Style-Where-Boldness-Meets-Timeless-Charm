# About page: 3 designs. Writes aa/ab/ac .html + -elementor.txt
import pathlib
OUT = pathlib.Path(__file__).parent
CONTACT = '/contact-crypto-scam-recovery/'
BBB = 'https://www.bbb.org/us/ca/los-angeles/profile/investigator/premier-consulting-risk-management-group-llc-1216-1083734'
DCA = 'https://search.dca.ca.gov/'
SOS = 'https://bizfileonline.sos.ca.gov/search/business'
EXT = ' target="_blank" rel="noopener"'

H1 = 'A licensed Los Angeles investigation firm.'
LEAD = ('Premier Consulting & Risk Management Group (PCRMG) is a California investigation and risk management company, '
        'in business since 2019. Today we also help crypto fraud victims with blockchain tracing reports they can take to police, exchanges and attorneys.')
STATS = [('2019', 'In business since'), ('A+', 'BBB rating'), ('2019', 'BBB accredited since June'), ('0', 'BBB complaints in the last 3 years')]
NOTE = 'Figures from our BBB profile, December 2026.'
CREDS = [
    ('California investigation license', 'No. 188693', 'Bureau of Security and Investigative Services', DCA, 'Verify on CA DCA', 'lic'),
    ('California LLC registration', 'No. 201915110707', 'California Secretary of State, formed May 28, 2019', SOS, 'Verify on CA SOS', 'llc'),
    ('BBB accreditation', 'A+ rating', 'Better Business Bureau, file 1083734, since June 27, 2019', BBB, 'Verify on BBB', 'bbb'),
]
SHEET = [('Legal name', 'Premier Consulting & Risk Management Group, LLC'), ('Structure', 'Limited Liability Company'),
         ('Location', 'Los Angeles, CA 90045-6726'), ('Business started', 'April 26, 2019'),
         ('LLC formed', 'May 28, 2019'), ('Principal', 'Frank Henry')]
SERVICES = ['Investigations', 'Crypto tracing reports', 'Threat & fraud assessment', 'Risk management', 'Background checks', 'Security']
DO = ['Trace your funds on the blockchain', 'Document findings in a clear report', 'Guide you to police, IC3, exchanges or your attorney']
DONT = ['Guarantee that funds will be recovered', 'Hold, freeze or move your assets', 'Ask for fees to “release” your money']
TIMELINE = [('Apr 26, 2019', 'Business started', 'PCRMG opens in Los Angeles, offering investigation and risk management services.'),
            ('May 28, 2019', 'LLC formed', 'Registered with the California Secretary of State, entity No. 201915110707.'),
            ('Jun 27, 2019', 'BBB accredited', 'Accredited by the Better Business Bureau, now rated A+.'),
            ('Today', '7 years in business', 'Investigations, risk management and blockchain tracing reports for crypto fraud victims.')]

ICON = {
 'lic': '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.2"/><path d="M5.8 16.2c.7-1.6 1.8-2.3 3.2-2.3s2.5.7 3.2 2.3M14.5 10h4M14.5 13.5h3"/>',
 'llc': '<path d="M4 21V8l8-5 8 5v13"/><path d="M9 21v-6h6v6M4 21h16"/>',
 'bbb': '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>',
}
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
EXTI = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
CROSS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'

BASE = """
.P{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;
  position:relative;overflow:hidden;isolation:isolate;padding:clamp(80px,9vw,128px) max(20px,10%);font-family:"Manrope",system-ui,sans-serif;color:#F2EEE6;background:#0F1216}
.P *,.P *::before,.P *::after{box-sizing:border-box}
.P h1,.P h2,.P h3,.P p,.P ul,.P li,.P dl,.P dt,.P dd{margin:0;padding:0}
.P ul{list-style:none!important}.P li::marker{content:none}
.P a{text-decoration:none!important}
.P-floor{position:absolute;left:-30%;right:-30%;top:-4%;height:1400px;z-index:-2;pointer-events:none;
  background-image:linear-gradient(rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.10) 1px,transparent 1px),linear-gradient(rgba(150,165,185,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(150,165,185,.04) 1px,transparent 1px);
  background-size:96px 96px,96px 96px,12px 12px,12px 12px;transform:perspective(1100px) rotateX(38deg);transform-origin:50% 0;mask-image:linear-gradient(180deg,transparent,#000 12%,#000 55%,transparent)}
.P-glow{position:absolute;left:0;right:0;top:0;height:900px;z-index:-2;pointer-events:none;background:radial-gradient(640px 480px at 50% 20%,rgba(210,51,42,.16),transparent 70%)}
.P-in{max-width:1240px;margin:0 auto}
.P h1{font-weight:800;font-size:clamp(44px,5.4vw,84px);line-height:.96;letter-spacing:-.05em;color:#F2EEE6}
.P h2{font-weight:800;font-size:clamp(32px,3.2vw,48px);line-height:1;letter-spacing:-.04em;color:#F2EEE6}
.P-kick{display:inline-flex;align-items:center;gap:10px;margin-bottom:22px;font:500 13.5px "Roboto Mono",monospace;color:#FF5A4E}
.P-kick::before{content:"";width:8px;height:8px;border-radius:50%;background:#FF5A4E;box-shadow:0 0 0 4px rgba(255,90,78,.2)}
.P-lead{margin-top:20px!important;color:#B4AFA5;font-size:18px;line-height:1.65;max-width:38em}
.P-sec{margin-top:clamp(72px,8vw,120px)}
.P-sh{display:flex;flex-direction:column;gap:12px;margin-bottom:32px}
.P-sh p{color:#A9A49A;font-size:17px;line-height:1.6;max-width:36em}
.P-card{border-radius:22px;background:linear-gradient(180deg,#1A1F26,#13161B);border:1px solid rgba(255,255,255,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.05),0 30px 60px -40px rgba(0,0,0,.9)}
.P-cta{display:inline-flex;align-items:center;gap:12px;height:56px;padding:0 8px 0 28px;border-radius:999px;background:#D2332A;color:#fff!important;font-weight:700;font-size:16px;white-space:nowrap;box-shadow:0 20px 40px -18px rgba(210,51,42,.8);transition:background-color .25s}
.P-cta i{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .3s cubic-bezier(.2,.7,.2,1)}
.P-cta svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.P-cta:hover{background:#B92A22}.P-cta:hover i{transform:translateX(3px)}
.P a:focus-visible{outline:3px solid #fff;outline-offset:4px;border-radius:12px}
.P-hx{position:relative;flex:none;width:52px;height:52px;display:grid;place-items:center;color:#fff}
.P-hx::before{content:"";position:absolute;inset:0;clip-path:polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%);background:linear-gradient(160deg,#FF5A4E,#A8241D)}
.P-hx svg{position:relative;width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
/* stats */
.P-stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.P-st{padding:28px 26px;display:flex;flex-direction:column;gap:8px;min-width:0}
.P-st b{font-size:clamp(40px,4vw,60px);font-weight:800;letter-spacing:-.05em;line-height:1;color:#F2EEE6}
.P-st span{color:#A9A49A;font-size:15.5px;line-height:1.4}
.P-st:first-child b{color:#FF5A4E}
.P-note{margin-top:12px!important;font:500 12.5px "Roboto Mono",monospace;color:#7E7A72}
/* credentials */
.P-creds{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.P-cr{display:flex;flex-direction:column;gap:18px;padding:28px;min-width:0;transition:border-color .3s}
.P-cr:hover{border-color:rgba(255,90,78,.45)}
.P-cr small{font:500 12.5px "Roboto Mono",monospace;color:#A9A49A;letter-spacing:.03em}
.P-cr h3{font-size:clamp(24px,2.1vw,30px);font-weight:800;letter-spacing:-.03em;line-height:1.1;color:#F2EEE6;margin-top:6px!important;overflow-wrap:anywhere}
.P-cr p{color:#B4AFA5;font-size:15.5px;line-height:1.55}
.P-vf{margin-top:auto;display:inline-flex;align-items:center;gap:8px;align-self:flex-start;height:42px;padding:0 16px;border-radius:999px;border:1px solid rgba(255,255,255,.18);color:#F2EEE6!important;font-weight:700;font-size:14.5px;transition:border-color .25s,background-color .25s}
.P-vf svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P-vf:hover{border-color:#FF5A4E;background:rgba(255,90,78,.08)}
/* fact sheet */
.P-dl{display:grid}
.P-dl div{display:grid;grid-template-columns:minmax(0,150px) minmax(0,1fr);gap:20px;padding:16px 0;border-top:1px solid rgba(255,255,255,.07)}
.P-dl div:first-child{border-top:0}
.P-dl dt{font:500 13px "Roboto Mono",monospace;color:#A9A49A;padding-top:3px}
.P-dl dd{color:#F2EEE6;font-weight:600;font-size:16.5px;line-height:1.45}
/* services + standards */
.P-chips{display:flex;flex-wrap:wrap;gap:10px}
.P-chips li{display:inline-flex;align-items:center;gap:10px;height:46px;padding:0 18px;border-radius:999px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);font-weight:600;font-size:15.5px;color:#E4E0D8}
.P-chips li::before{content:"";width:7px;height:7px;clip-path:polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%);background:#FF5A4E}
.P-std{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.P-std>div{padding:28px}
.P-std h3{font-size:20px;font-weight:800;letter-spacing:-.02em;margin-bottom:18px!important}
.P-std li{display:flex;gap:12px;align-items:flex-start;color:#D9D4CB;font-size:16px;line-height:1.5}
.P-std li+li{margin-top:14px}
.P-std li svg{flex:none;width:22px;height:22px;padding:4px;border-radius:50%;fill:none;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;margin-top:1px}
.P-do li svg{background:rgba(63,203,126,.16);stroke:#3FCB7E}
.P-dont li svg{background:rgba(255,90,78,.16);stroke:#FF5A4E}
/* leader */
.P-ld{display:flex;align-items:center;gap:20px;padding:24px 28px}
.P-mono{flex:none;width:72px;height:72px;display:grid;place-items:center;clip-path:polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%);background:linear-gradient(160deg,#2C333C,#1A1F26);font-weight:800;font-size:22px;letter-spacing:-.02em;color:#F2EEE6}
.P-ld>div>b{display:block;font-size:21px;font-weight:800;letter-spacing:-.02em}
.P-ld>div>span{display:block;margin-top:4px;color:#A9A49A;font-size:15px}
/* closing */
.P-end{margin-top:clamp(72px,8vw,112px);display:flex;align-items:center;justify-content:space-between;gap:24px;padding:clamp(28px,3.5vw,44px);border-radius:26px;background:linear-gradient(140deg,#D2332A,#8E1F19);box-shadow:0 40px 80px -40px rgba(210,51,42,.6)}
.P-end h2{color:#fff;font-size:clamp(26px,2.6vw,38px)}
.P-end p{margin-top:8px!important;color:rgba(255,255,255,.85);font-size:16.5px}
.P-end .P-cta{background:#fff;color:#B92A22!important;box-shadow:none}.P-end .P-cta i{background:rgba(185,42,34,.12)}.P-end .P-cta:hover{background:#F2EEE6}
.P-rv{opacity:0;transform:translateY(18px);transition:opacity .7s ease,transform .8s cubic-bezier(.2,.7,.2,1)}
.P-rv.in{opacity:1;transform:none}
"""
MOBILE = """
@media (max-width:980px){.P-creds{grid-template-columns:1fr}.P-std{grid-template-columns:1fr}.P-stats{grid-template-columns:1fr 1fr}}
@media (max-width:860px){
.P{padding:64px 16px!important}
.P h1{font-size:42px}.P h2{font-size:32px}
.P-lead{font-size:16.5px}
.P-sec{margin-top:64px}.P-sh{margin-bottom:24px}.P-sh p{font-size:16px}
.P-st{padding:22px 18px}.P-st b{font-size:40px}.P-st span{font-size:14.5px}
.P-cr{padding:22px}.P-std>div{padding:22px}
.P-dl div{grid-template-columns:1fr;gap:4px;padding:14px 0}
.P-chips li{height:42px;padding:0 14px;font-size:14.5px}
.P-ld{padding:20px}.P-mono{width:60px;height:60px;font-size:19px}
.P-end{flex-direction:column;align-items:stretch;margin-top:64px;padding:26px 22px;border-radius:22px}
.P-cta{width:100%;justify-content:space-between}
}
@media (prefers-reduced-motion:reduce){.P *{transition:none!important;animation:none!important}.P-rv{opacity:1;transform:none}}
"""

def stats(cls='P-stats P-card P-rv'):
    s = ''.join(f'<div class="P-st"><b>{n}</b><span>{l}</span></div>' for n, l in STATS)
    return f'<div class="{cls}">{s}</div><p class="P-note">{NOTE}</p>'
def creds():
    return '<div class="P-creds">' + ''.join(
        f'<article class="P-cr P-card P-rv"><span class="P-hx" aria-hidden="true"><svg viewBox="0 0 24 24">{ICON[k]}</svg></span>'
        f'<div><small>{t}</small><h3>{n}</h3></div><p>{d}</p><a class="P-vf" href="{u}"{EXT}>{v} {EXTI}</a></article>' for t, n, d, u, v, k in CREDS) + '</div>'
def sheet():
    return '<dl class="P-dl">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in SHEET) + '</dl>'
def chips():
    return '<ul class="P-chips">' + ''.join(f'<li>{s}</li>' for s in SERVICES) + '</ul>'
def std():
    do = ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in DO)
    dn = ''.join(f'<li>{CROSS}<span>{x}</span></li>' for x in DONT)
    return f'<div class="P-std"><div class="P-do P-card P-rv"><h3>What we do</h3><ul>{do}</ul></div><div class="P-dont P-card P-rv"><h3>What we never do</h3><ul>{dn}</ul></div></div>'
def leader(cls='P-ld P-card P-rv'):
    return f'<div class="{cls}"><span class="P-mono" aria-hidden="true">FH</span><div><b>Frank Henry</b><span>Principal, Premier Consulting & Risk Management Group</span></div></div>'
CTA = f'<a class="P-cta" href="{CONTACT}">Talk to an investigator <i>{ARROW}</i></a>'
END = f'<div class="P-end P-rv"><div><h2>Need answers about a crypto scam?</h2><p>Tell us what happened. We review your case and explain what can be traced.</p></div>{CTA}</div>'
SEC = lambda h, p, inner, extra='': f'<section class="P-sec"{extra}><div class="P-sh P-rv"><h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>{inner}</section>'
CRED_P = 'Every number below is public. Check it yourself on the official sites.'
STD_P = 'We give you facts, not promises.'

# ---------- A: case file
A = """
.P-hero{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(36px,5vw,72px);align-items:center}
.P-file{position:relative;padding:30px 32px 18px}
.P-file::before{content:"";position:absolute;left:32px;top:-1px;width:120px;height:3px;border-radius:0 0 3px 3px;background:#FF5A4E}
.P-fh{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:10px;font:500 13px "Roboto Mono",monospace;color:#A9A49A}
.P-fh b{display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 12px;border-radius:999px;background:rgba(63,203,126,.14);color:#3FCB7E;font-weight:500}
.P-hero .P-cta{margin-top:32px}
.P-two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;align-items:start}
.P-two .P-card{padding:28px}
.P-two h3{font-size:20px;font-weight:800;letter-spacing:-.02em;margin-bottom:18px!important}
.P-two .P-ld{padding:0;margin-top:26px;background:none;border:0;box-shadow:none}
.P-stats .P-st+.P-st{border-left:1px solid rgba(255,255,255,.07)}
@media (max-width:980px){.P-hero,.P-two{grid-template-columns:1fr}.P-stats .P-st:nth-child(3){border-left:0}.P-stats .P-st:nth-child(n+3){border-top:1px solid rgba(255,255,255,.07)}}
@media (max-width:860px){.P-file{padding:24px 20px 10px}.P-file::before{left:20px}.P-two .P-card{padding:22px}}
"""
def body_a():
    hero = (f'<div class="P-hero"><div class="P-rv"><span class="P-kick">About PCRMG</span><h1 id="P-title">{H1}</h1><p class="P-lead">{LEAD}</p>{CTA}</div>'
            f'<div class="P-file P-card P-rv"><div class="P-fh"><span>Company record</span><b>BBB A+</b></div>{sheet()}</div></div>')
    two = (f'<div class="P-two"><div class="P-card P-rv"><h3>Our services</h3>{chips()}{leader("P-ld")}</div>'
           f'<div class="P-card P-rv P-do"><h3>What we do</h3><ul>{"".join(f"<li>{CHECK}<span>{x}</span></li>" for x in DO)}</ul>'
           f'<h3 style="margin-top:28px">What we never do</h3><ul class="P-dont">{"".join(f"<li>{CROSS}<span>{x}</span></li>" for x in DONT)}</ul></div></div>')
    return (hero + f'<section class="P-sec">{stats()}</section>' + SEC('Licensed, registered and accredited.', CRED_P, creds())
            + SEC('Who we are.', '', two) + END)
A += """
.P-two .P-do li,.P-two .P-dont li{display:flex;gap:12px;align-items:flex-start;color:#D9D4CB;font-size:16px;line-height:1.5}
.P-two .P-do li+li{margin-top:14px}
.P-two li svg{flex:none;width:22px;height:22px;padding:4px;border-radius:50%;fill:none;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;margin-top:1px}
.P-two .P-do li svg{background:rgba(63,203,126,.16);stroke:#3FCB7E}
.P-two .P-dont li svg{background:rgba(255,90,78,.16);stroke:#FF5A4E}
"""

# ---------- B: centered + timeline spine (matches the approved process style)
B = """
.P-hero{text-align:center;max-width:920px;margin:0 auto}
.P-hero .P-lead{margin-left:auto;margin-right:auto}
.P-hero .P-cta{margin-top:32px}
.P-stats{margin-top:clamp(56px,6vw,80px)}
.P-stats .P-st{align-items:center;text-align:center}
.P-stats .P-st+.P-st{border-left:1px solid rgba(255,255,255,.07)}
.P-note{text-align:center}
.P-sec>.P-sh{align-items:center;text-align:center}
.P-tl{position:relative;max-width:1040px;margin:0 auto;display:grid;gap:18px}
.P-tl::before{content:"";position:absolute;left:calc(50% - 1px);top:30px;bottom:30px;width:2px;background:linear-gradient(180deg,#D2332A,#FF5A4E 60%,rgba(255,90,78,.15))}
.P-ev{display:grid;grid-template-columns:minmax(0,1fr) 60px minmax(0,1fr);column-gap:28px;align-items:center}
.P-ev .P-dot{grid-column:2;grid-row:1;justify-self:center;width:22px;height:22px;clip-path:polygon(50% 0,93.3% 25%,93.3% 75%,50% 100%,6.7% 75%,6.7% 25%);background:#FF5A4E;box-shadow:0 0 0 6px rgba(255,90,78,.2)}
.P-ev .P-card{grid-row:1;padding:24px 28px}
.P-ev:nth-child(odd) .P-card{grid-column:1;text-align:right}
.P-ev:nth-child(even) .P-card{grid-column:3}
.P-ev small{font:500 13px "Roboto Mono",monospace;color:#FF5A4E}
.P-ev h3{margin:6px 0 8px!important;font-size:22px;font-weight:800;letter-spacing:-.02em}
.P-ev p{color:#B4AFA5;font-size:16px;line-height:1.6}
.P-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;margin-top:16px}
.P-row .P-card{padding:28px}
.P-row h3{font-size:20px;font-weight:800;letter-spacing:-.02em;margin-bottom:18px!important}
@media (max-width:980px){.P-stats .P-st:nth-child(3){border-left:0}.P-stats .P-st:nth-child(n+3){border-top:1px solid rgba(255,255,255,.07)}.P-row{grid-template-columns:1fr}}
@media (max-width:860px){.P-tl::before{left:15px}.P-ev{grid-template-columns:32px minmax(0,1fr);column-gap:12px;align-items:start}
.P-ev .P-dot{grid-column:1;margin-top:26px}.P-ev:nth-child(n) .P-card{grid-column:2;text-align:left;padding:20px}.P-row .P-card{padding:22px}}
"""
def body_b():
    hero = f'<div class="P-hero P-rv"><span class="P-kick">About PCRMG</span><h1 id="P-title">{H1}</h1><p class="P-lead">{LEAD}</p>{CTA}</div>'
    tl = '<div class="P-tl">' + ''.join(f'<div class="P-ev P-rv"><span class="P-dot" aria-hidden="true"></span><div class="P-card"><small>{d}</small><h3>{t}</h3><p>{x}</p></div></div>' for d, t, x in TIMELINE) + '</div>'
    row = f'<div class="P-row"><div class="P-card P-rv"><h3>Our services</h3>{chips()}</div><div class="P-card P-rv"><h3>Company record</h3>{sheet()}</div></div>'
    return (hero + stats() + SEC('Our story.', 'Seven years of investigation work in Los Angeles.', tl)
            + SEC('Licensed, registered and accredited.', CRED_P, creds()) + SEC('Who we are.', STD_P, std() + row)
            + f'<div style="margin-top:16px">{leader()}</div>' + END)

# ---------- C: bento
C = """
.P-hero{text-align:center;max-width:920px;margin:0 auto clamp(48px,6vw,72px)}
.P-hero .P-lead{margin-left:auto;margin-right:auto}
.P-bento{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.P-b{padding:28px;display:flex;flex-direction:column;gap:14px;min-width:0}
.P-b small{font:500 12.5px "Roboto Mono",monospace;color:#A9A49A}
.P-b h3{font-size:22px;font-weight:800;letter-spacing:-.02em;line-height:1.15}
.P-b p{color:#B4AFA5;font-size:15.5px;line-height:1.55}
.P-big{grid-column:span 2;grid-row:span 2;background:radial-gradient(500px 300px at 90% 0,#FF5A4E,transparent 60%),linear-gradient(150deg,#D2332A,#8E1F19)!important;border:0!important;justify-content:space-between}
.P-big small,.P-big p{color:rgba(255,255,255,.85)}
.P-big h3{font-size:clamp(36px,3.6vw,56px);letter-spacing:-.045em;line-height:1}
.P-big .P-vf{border-color:rgba(255,255,255,.5)}.P-big .P-vf:hover{background:rgba(255,255,255,.12);border-color:#fff}
.P-big .P-hx::before{background:rgba(255,255,255,.18)}
.P-num b{font-size:clamp(48px,4.6vw,72px);font-weight:800;letter-spacing:-.05em;line-height:1}
.P-num.r b{color:#FF5A4E}
.P-wide{grid-column:span 2}
.P-full{grid-column:1/-1}
.P-bento .P-ld{padding:28px}
.P-bento .P-std{grid-column:1/-1}
@media (max-width:980px){.P-bento{grid-template-columns:1fr 1fr}.P-big,.P-wide{grid-column:1/-1}.P-big{grid-row:auto}}
@media (max-width:860px){.P-bento{gap:12px}.P-b{padding:22px}.P-big h3{font-size:40px}.P-num b{font-size:44px}.P-bento .P-ld{padding:20px}}
"""
def body_c():
    l, s, b = CREDS
    hero = f'<div class="P-hero P-rv"><span class="P-kick">About PCRMG</span><h1 id="P-title">{H1}</h1><p class="P-lead">{LEAD}</p></div>'
    vf = lambda c: f'<a class="P-vf" href="{c[3]}"{EXT}>{c[4]} {EXTI}</a>'
    cells = (f'<article class="P-b P-big P-card P-rv"><span class="P-hx" aria-hidden="true"><svg viewBox="0 0 24 24">{ICON["lic"]}</svg></span>'
             f'<div><small>{l[0]}</small><h3 style="margin-top:10px">{l[1]}</h3></div><p>{l[2]}</p>{vf(l)}</article>'
             f'<div class="P-b P-num r P-card P-rv"><b>A+</b><p>BBB rating, accredited since June 27, 2019</p>{vf(b)}</div>'
             f'<div class="P-b P-num P-card P-rv"><b>2019</b><p>In business since April 26, 2019</p></div>'
             f'<div class="P-b P-num P-card P-rv"><b>0</b><p>BBB complaints in the last 3 years</p></div>'
             f'<div class="P-b P-card P-rv"><small>{s[0]}</small><h3>{s[1]}</h3><p>Formed May 28, 2019</p>{vf(s)}</div>'
             f'<div class="P-b P-wide P-card P-rv"><small>Services</small>{chips()}</div>'
             f'<div class="P-b P-wide P-tall P-card P-rv"><small>Company record</small>{sheet()}</div>'
             f'<div class="P-wide">{leader()}</div>'
             f'<div class="P-full">{std()}</div>')
    return hero + f'<div class="P-bento">{cells}</div><p class="P-note">{NOTE}</p>' + END
C += """
.P-wide>.P-ld{height:100%}
@media (min-width:981px){.P-tall{grid-row:span 2}}
"""

JS = """
(() => { const r = document.querySelector('.P'); if (!r) return; const els = r.querySelectorAll('.P-rv');
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)){ els.forEach(e => e.classList.add('in')); return; }
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold:.12, rootMargin:'0px 0px -40px 0px' });
  els.forEach(e => io.observe(e));
})();
"""
def page(P, body, css):
    block = f"""<!-- ===== Elementor HTML block: paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">
<style>{BASE}{css}{MOBILE}</style>
<section class="P" id="about" aria-labelledby="P-title">
<div class="P-floor" aria-hidden="true"></div><div class="P-glow" aria-hidden="true"></div>
<div class="P-in">{body}</div>
</section>
<script>{JS}</script>
<!-- ===== Elementor HTML block: paste to here ===== -->"""
    for a, b in [('.P-', f'.{P}-'), ('"P-', f'"{P}-'), ("'.P'", f"'.{P}'"), ('.P ', f'.{P} '), ('.P{', f'.{P}{{'), ('.P.', f'.{P}.'), ('.P:', f'.{P}:'),
                 ('class="P"', f'class="{P}"'), ('#P-', f'#{P}-'), (' P-', f' {P}-'), ("'P-", f"'{P}-")]:
        block = block.replace(a, b)
    (OUT / f'{P}.html').write_text(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>\n<body style="margin:0;background:#0F1216">\n<style>.{P}-rv{{opacity:1!important;transform:none!important}}</style>\n{block}\n</body></html>\n')
    (OUT / f'{P}-elementor.txt').write_text(block + '\n')
page('aa', body_a(), A)
page('ab', body_b(), B)
page('ac', body_c(), C)
print('ok')
