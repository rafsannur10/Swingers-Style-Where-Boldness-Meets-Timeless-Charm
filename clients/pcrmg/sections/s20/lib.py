# Shared helpers for the thank-you, blog and legal pages (s20, s21, s22)
import pathlib, json, re, html as H
SEC = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://pcrmg.llc'
URL = {k: SITE + v for k, v in dict(home='/home/', about='/about-crypto-recovery-company/', services='/cryptocurrency-scam-recovery-services/',
       process='/crypto-fraud-recovery-process/', blog='/crypto-scam-recovery-blog/', faq='/crypto-scam-recovery-faqs/', contact='/contact-crypto-scam-recovery/',
       privacy='/privacy-policy/', terms='/terms-and-conditions/', thanks='/thank-you/', reviews='/trust-pilot-review/').items()}
PHONE, TEL, EMAIL = '+1 (934) 201-3499', 'tel:+19342013499', 'support@pcrmg.llc'
ADDR = 'Los Angeles, CA 90045-6726'
BBB = 'https://www.bbb.org/us/ca/los-angeles/profile/investigator/premier-consulting-risk-management-group-llc-1216-1083734'
CO = 'Premier Consulting &amp; Risk Management Group, LLC'
BTN_RESET = '.P button{all:unset;box-sizing:border-box;cursor:pointer}\n.P button:focus-visible,.P input:focus-visible,.P select:focus-visible{outline:3px solid #fff;outline-offset:3px}\n'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I = dict(
    phone='<path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    mail='<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    pin='<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    check='<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    x='<path d="M6 6l12 12M18 6 6 18"/>',
    shield='<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.3 7.5 9.5 4.3-1.2 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
    lock='<rect x="5" y="10.5" width="14" height="10" rx="2.2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5M12 14.5v2.5"/>',
    doc='<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
    eye='<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    users='<circle cx="9" cy="8" r="3.2"/><path d="M3 20a6 6 0 0 1 12 0M16 4.8a3.2 3.2 0 0 1 0 6.4M18 14.5a6 6 0 0 1 3 5.5"/>',
    clock='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    search='<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    trace='<circle cx="5" cy="6" r="2.2"/><circle cx="19" cy="6" r="2.2"/><circle cx="12" cy="18" r="2.2"/><path d="M7 7l3.8 9M17 7l-3.8 9M7.2 6h9.6"/>',
    scale='<path d="M12 4v16M7 20h10M5 8h14M5 8l-3 6a3 3 0 0 0 6 0zM19 8l-3 6a3 3 0 0 0 6 0z"/>',
    card='<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3 10h18M7 15h4"/>',
    alert='<path d="M12 3 2 20h20z"/><path d="M12 10v4.5M12 17.2v.01"/>',
    book='<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>',
    help='<circle cx="12" cy="12" r="9"/><path d="M9.5 9.2a2.6 2.6 0 0 1 5 .9c0 1.8-2.5 2.3-2.5 3.9M12 17v.01"/>',
    route='<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.5"/>',
    grid='<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    print='<path d="M7 9V3h10v6M7 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2"/><rect x="7" y="14" width="10" height="7" rx="1"/>',
    home='<path d="M3 11 12 4l9 7"/><path d="M5.5 9.5V20h13V9.5"/>',
    filter='<path d="M4 6h16M7 12h10M10 18h4"/>',
    cookie='<path d="M20.5 12.5A8.5 8.5 0 1 1 11.5 3.5a3 3 0 0 0 3.5 3.5 3 3 0 0 0 3.5 3.5 3 3 0 0 0 2 2z"/><path d="M8.5 10v.01M9 15v.01M14 15.5v.01"/>',
    trash='<path d="M4 7h16M9 7V4h6v3M6.5 7l1 13h9l1-13"/>',
    globe='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    child='<circle cx="12" cy="6.5" r="3"/><path d="M6 21v-5a6 6 0 0 1 12 0v5"/>',
    pen='<path d="M4 20h4L19.5 8.5a2.8 2.8 0 0 0-4-4L4 16z"/>',
    link='<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    hand='<path d="M7 11V6a1.5 1.5 0 0 1 3 0v4M10 10V4.5a1.5 1.5 0 0 1 3 0V10M13 10V5.5a1.5 1.5 0 0 1 3 0V12M16 9.5a1.5 1.5 0 0 1 3 0V14a7 7 0 0 1-7 7h-.5A6.5 6.5 0 0 1 5 15.5L3.8 12a1.5 1.5 0 0 1 2.8-1z"/>',
)
def ic(p, cls='P-ic'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I.get(p, p)}</svg>'
REDUCE = "const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;"
TAG_G = '.P-tag.g{border-color:rgba(63,203,126,.55);color:#9BE8BE}.P-tag.g::before{background:#3FCB7E}\n'

def load(here):
    here = pathlib.Path(here)
    ns12 = {'__file__': str(here / 'build.py')}
    s12 = (SEC / 's12' / 'build.py').read_text(); exec(s12[:s12.index("page('xa'")], ns12)
    ns14 = {'__file__': str(here / 'build.py')}
    s14 = (SEC / 's14' / 'build.py').read_text(); exec(s14[:s14.index("page('ra'")], ns14)
    return ns12, ns14

def hero(ns12, here, P, sid, txt, css, scene, extra_js='', bs='.45', bt='.38'):
    ns12['page'](P, txt, css, scene, '', bs, bt)
    for f in (here / f'{P}.html', here / f'{P}-elementor.txt'):
        t = f.read_text().replace('id="services-hero"', f'id="{sid}"')
        if extra_js:
            t = t.replace(REDUCE, REDUCE + '\n' + extra_js.replace("'.P-", f"'.{P}-").replace("'#P-", f"'#{P}-"), 1)
        f.write_text(t)

def cta(here, P, sid, h2, lead):
    s9 = (SEC / 's9' / 'build.py').read_text(); ns = {'__file__': str(SEC / 's9' / 'build.py')}
    exec(s9[:s9.index("page('ga'")], ns)
    ns['OUT'] = here; ns['H2'] = h2; ns['LEAD'] = lead
    ns['BASE'] = ns['BASE'].replace('position:relative;overflow:hidden;isolation', 'box-sizing:border-box!important;position:relative;overflow:hidden;isolation', 1)
    ns['page'](P, 'c', ns['C'])
    for f in (here / f'{P}.html', here / f'{P}-elementor.txt'):
        f.write_text(f.read_text().replace('id="get-help"', f'id="{sid}"').replace('href="/contact', 'href="https://pcrmg.llc/contact'))

def ship(here, pairs, prefix):
    for p, n in pairs:
        (SEC / f'{prefix}-{n}.txt').write_text((here / f'{p}-elementor.txt').read_text())

# Mobile placement of a hero scene: object centre ~`above` px over the bottom, radius `rad` world units -> `px` pixels
MOB = "if (w < 861) { const cz = 18, upp = 2 * cz * Math.tan(19 * Math.PI / 180) / h; base = { cz, x:0, y:(h / 2 - (h - __ABOVE__)) * upp, s:Math.min(__SMAX__, __PX__ * upp / __RAD__) }; }"
def mob(above=230, px=165, rad=5.4, smax=.7):
    return MOB.replace('__ABOVE__', str(above)).replace('__PX__', str(px)).replace('__RAD__', str(rad)).replace('__SMAX__', str(smax))
