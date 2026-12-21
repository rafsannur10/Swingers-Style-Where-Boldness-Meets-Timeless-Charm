# Final heroes: xa -> About us, xb -> Our services, xc -> Contact us
import pathlib
src = (pathlib.Path(__file__).parent / 'build.py').read_text()
exec(src[:src.index("page('xa'")])
SEC = pathlib.Path(__file__).parent.parent
EMAIL = 'support@pcrmg.llc'
MAP = 'https://www.google.com/maps/search/?api=1&query=Los+Angeles%2C+CA+90045-6726'
BBB = 'https://www.bbb.org/us/ca/los-angeles/profile/investigator/premier-consulting-risk-management-group-llc-1216-1083734'

# ---- About us (design 1)
LEAD_A = ('Premier Consulting & Risk Management Group is a Los Angeles investigations firm, in business since 2019. '
          'We trace crypto fraud on the blockchain, run investigations and background checks, and assess risk for people and businesses. '
          'BBB accredited with an A+ rating.')
FACTS_A = ['In business since 2019', 'BBB accredited since 2019', 'A+ BBB rating', 'Los Angeles, CA']
TXT_A2 = (f'<div class="P-txt"><span class="P-kick">About us</span>'
          + h1(['Follow', 'the money.', '<span class="P-r">Find</span> <span class="P-o">the facts.</span>'])
          + f'<p class="P-lead P-fade">{LEAD_A}</p><div class="P-fade">{BTNS}</div>'
          + '<ul class="P-svc P-fade">' + ''.join(f'<li>{s}</li>' for s in FACTS_A) + '</ul></div>')

# ---- Our services (design 2)
LEAD_B = LEAD.replace('A licensed Los Angeles firm', 'A Los Angeles firm')
TXT_B2 = TXT_B.replace(LEAD, LEAD_B)

# ---- Contact us (design 3)
LEAD_C = ('Tell us what happened. Send wallet addresses, transaction IDs, dates and any messages from the scammer, '
          'and we will review your case and explain the next steps. Every report is based on the evidence; no recovery is promised.')
BTNS_C = (f'<div class="P-btns"><a class="P-cta" href="mailto:{EMAIL}">Email your case <i>{ARROW}</i></a>'
          f'<a class="P-ghost" href="{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true">{I_PHONE}</svg>Call {PHONE}</a></div>')
CARDS = [(TEL, PHONE, 'Call us'), (f'mailto:{EMAIL}', EMAIL, 'Email us'),
         (MAP, 'Los Angeles, CA 90045', 'Office location'), (BBB, 'BBB A+', 'Accredited since 2019')]
TXT_C2 = (f'<div class="P-txt"><span class="P-kick">Contact us</span>'
          + h1(['Trace it.', 'Prove it.', '<span class="P-o">Report it.</span>'])
          + f'<p class="P-lead P-fade">{LEAD_C}</p><div class="P-fade">{BTNS_C}</div></div>'
          + '<div class="P-facts P-ct P-fade">' + ''.join(
              f'<a href="{h}"' + ('' if h.startswith(('tel', 'mailto')) else ' target="_blank" rel="noopener"') + f'><b>{v}</b><span>{l}</span></a>'
              for h, v, l in CARDS) + '</div>')
CSS_C2 = CSS_C.replace('.P-facts>div', '.P-facts>a') + """
.P-ct>a{text-decoration:none!important;color:inherit!important;transition:background .3s}
.P-ct>a:hover{background:rgba(210,51,42,.12)}
.P-ct>a:focus-visible{outline:2px solid #FF5A4E;outline-offset:-4px}
.P-ct b{font-size:clamp(18px,1.55vw,24px)!important;letter-spacing:-.02em!important;overflow-wrap:anywhere}
@media (min-width:861px){.P .P-lead{max-width:540px}}
@media (max-width:860px){.P-ct{grid-template-columns:1fr!important}.P-ct>a{flex-direction:row!important;align-items:baseline;justify-content:space-between;padding:15px 18px!important}.P-ct>a+a{border-left:0!important;border-top:1px solid rgba(255,255,255,.08)!important}.P-ct b{font-size:16px!important}.P-ct span{text-align:right}}
"""

def final(P, sid, name, txt, css, scene, imp, bs, bt):
    global BOOT
    page(P, txt, css, scene, imp, bs, bt)
    for f in (OUT / f'{P}.html', OUT / f'{P}-elementor.txt'):
        f.write_text(f.read_text().replace('id="services-hero"', f'id="{sid}"'))
    (SEC / name).write_text((OUT / f'{P}-elementor.txt').read_text())

final('xa', 'about-hero', 'pcrmg-about-hero.txt', TXT_A2, CSS_A + '@media (min-width:861px){.P .P-lead{max-width:540px}}\n', SCENE_A, '', '.55', '.3')
final('xb', 'services-hero', 'pcrmg-services-hero.txt', TXT_B2, CSS_B, SCENE_B, "import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';", '.5', '.42')
final('xc', 'contact-hero', 'pcrmg-contact-hero.txt', TXT_C2, CSS_C2, SCENE_C, '', '.75', '.2')
print('ok')
