# Rebuild the one-file page bundles from the section files.
import re
FONTS = '''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Roboto+Mono:wght@500&display=swap" rel="stylesheet">'''
def bundle(name, title, files, gap_after=None, gap_text=''):
    out = [f'<!-- ===== Elementor HTML block: PCRMG {title} (all sections) - paste from here ===== -->', FONTS]
    for i, (n, f) in enumerate(files):
        t = open(f).read(); t = re.sub(r'<!-- ===== Elementor HTML block: paste (from|to) here ===== -->\n?', '', t)
        for l in FONTS.split('\n'): t = t.replace(l + '\n', '').replace(l, '')
        out.append(f'\n<!-- ===== {i + 1}. {n} ===== -->\n' + t.strip())
        if gap_after == i: out.append(f'\n<!-- ===== {gap_text} ===== -->')
    out.append('\n<!-- ===== Elementor HTML block: paste to here ===== -->\n')
    open(name, 'w').write('\n'.join(out))
bundle('pcrmg-services-page-all.txt', 'Services page', [('Hero', 'pcrmg-services-hero.txt'), ('Service grid', 'pcrmg-services-grid.txt'), ('Scams we investigate', 'pcrmg-services-scams-we-trace.txt'),
       ('What is inside a forensic report', 'pcrmg-services-report.txt'), ('How to spot a recovery scam', 'pcrmg-services-recovery-scams.txt'), ('FAQ', 'pcrmg-services-faq.txt'), ('Final CTA', 'pcrmg-services-cta.txt')],
       1, 'Recovery process section goes here (design not chosen yet)')
bundle('pcrmg-contact-page-all.txt', 'Contact page', [('Hero', 'pcrmg-contact-hero.txt'), ('Contact form', 'pcrmg-contact-form.txt'), ('Address and map', 'pcrmg-contact-nap-map.txt'), ('FAQ', 'pcrmg-contact-faq.txt')])
print('ok')
