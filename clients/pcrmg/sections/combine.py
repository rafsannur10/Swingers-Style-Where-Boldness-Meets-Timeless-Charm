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
    txt = '\n'.join(out); maps = re.findall(r'<script type="importmap">.*?</script>\n?', txt, flags=re.S)
    for m in maps[1:]: i = txt.rindex(m); txt = txt[:i] + txt[i + len(m):]
    open(name, 'w').write(txt)
bundle('pcrmg-services-page-all.txt', 'Services page', [('Hero', 'pcrmg-services-hero.txt'), ('Service grid', 'pcrmg-services-grid.txt'), ('Scams we investigate', 'pcrmg-services-scams-we-trace.txt'),
       ('What is inside a forensic report', 'pcrmg-services-report.txt'), ('How to spot a recovery scam', 'pcrmg-services-recovery-scams.txt'), ('FAQ', 'pcrmg-services-faq.txt'), ('Final CTA', 'pcrmg-services-cta.txt')],
       1, 'Recovery process section goes here (design not chosen yet)')
bundle('pcrmg-contact-page-all.txt', 'Contact page', [('Hero', 'pcrmg-contact-hero.txt'), ('Contact form', 'pcrmg-contact-form.txt'), ('Address and map', 'pcrmg-contact-nap-map.txt'), ('FAQ', 'pcrmg-contact-faq.txt')])
bundle('pcrmg-recovery-process-page-all.txt', 'Recovery process page', [('Hero', 'pcrmg-recovery-hero.txt'), ('The six steps', 'pcrmg-recovery-steps.txt'),
       ('The first 72 hours', 'pcrmg-recovery-first-72-hours.txt'), ('Where the trail can lead', 'pcrmg-recovery-outcomes.txt'), ('Get your case ready', 'pcrmg-recovery-checklist.txt'),
       ('FAQ', 'pcrmg-recovery-faq.txt'), ('Final CTA', 'pcrmg-recovery-cta.txt')])
bundle('pcrmg-faq-page-all.txt', 'FAQ page', [('Hero', 'pcrmg-faq-hero.txt'), ('All questions', 'pcrmg-faq-questions.txt'), ('Myth or fact', 'pcrmg-faq-myths.txt'),
       ('Scam or legit quiz', 'pcrmg-faq-quiz.txt'), ('How to read a transaction', 'pcrmg-faq-transaction.txt'), ('Final CTA', 'pcrmg-faq-cta.txt')])
bundle('pcrmg-thankyou-page-all.txt', 'Thank you page', [('Hero', 'pcrmg-thankyou-hero.txt'), ('What happens next', 'pcrmg-thankyou-next-steps.txt'),
       ('While you wait', 'pcrmg-thankyou-while-you-wait.txt'), ('Keep learning', 'pcrmg-thankyou-keep-learning.txt')])
bundle('pcrmg-blog-page-all.txt', 'Blog page', [('Hero', 'pcrmg-blog-hero.txt'), ('Posts and filters', 'pcrmg-blog-posts.txt'), ('Final CTA', 'pcrmg-blog-cta.txt')])
bundle('pcrmg-privacy-page-all.txt', 'Privacy policy page', [('Hero', 'pcrmg-privacy-hero.txt'), ('At a glance', 'pcrmg-privacy-summary.txt'), ('Full policy', 'pcrmg-privacy-full.txt')])
bundle('pcrmg-terms-page-all.txt', 'Terms and conditions page', [('Hero', 'pcrmg-terms-hero.txt'), ('At a glance', 'pcrmg-terms-summary.txt'), ('Full terms', 'pcrmg-terms-full.txt')])
print('ok')
