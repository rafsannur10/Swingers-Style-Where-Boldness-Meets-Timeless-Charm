import html,re,os
OUT=os.path.dirname(os.path.abspath(__file__))+'/../'
UPD='28 December 2026'
MAIL='Admin@paycryptify.com'
PAGES=[('privacy-policy','Privacy policy'),('terms-and-conditions','Terms and conditions'),('cookie-policy','Cookie policy'),('responsible-lending','Responsible lending')]
def P(t):return '<p>'+t+'</p>'
def UL(*a):return '<ul>'+''.join('<li>'+x+'</li>' for x in a)+'</ul>'
M=f'<a href="mailto:{MAIL}">{MAIL}</a>'
DOCS={
'privacy-policy':dict(intro='How Paycryptify collects, uses and protects your personal information when you visit our website or apply for a loan.',
short=['We collect only what we need to review your loan application.','We never ask for your wallet password, recovery phrase or private keys.','We do not sell your personal information.','You can ask to see, correct or delete your information at any time.'],
secs=[
('Who we are',P(f'Paycryptify is a lender based in New York, USA. In this policy, "we", "us" and "our" mean Paycryptify. If you have any question about your information, email us at {M}.')),
('Information we collect',P('When you apply for a loan, you give us:')+UL('<b>Your loan details:</b> the amount and length you choose.','<b>Your contact details:</b> name, email address, phone number and home address.','<b>Your income details:</b> your job or source of income and how much you earn.','<b>Your documents:</b> a photo ID, such as a passport, and a proof of address.')+P('When you visit our website, our server also records basic technical details, such as your IP address, browser type and the pages you visit. This helps us keep the website working and secure.')),
('How we use your information',UL('To review your application and decide whether we can offer you a loan.','To check your identity and help prevent fraud.','To contact you about your application and your loan.','To meet our legal and regulatory duties.','To keep our website safe and working well.')+P('We do not use your information for automated decisions without a person reviewing your application.')),
('Who we share it with',P('We share your information only when we need to, and only with:')+UL('<b>Service providers</b> who help us run our business, such as our website host and the email service that delivers your application to us. They may use your information only to provide their service to us.','<b>Authorities</b> such as courts, regulators or law enforcement, when the law requires it.','<b>A new owner</b> if our business is sold or merged, under the same protections as this policy.')+P('<b>We do not sell or rent your personal information to anyone.</b>')),
('Other services on our website',P('Some parts of our website load content from other companies. When they load, your browser connects to them and shares your IP address:')+UL('<b>Google Fonts</b> provides the font used on our pages.','<b>CoinGecko</b> and <b>Coinbase</b> provide the live crypto prices on our homepage.')+P('These companies have their own privacy policies. They do not receive anything you type into our application form.')),
('How long we keep it',P('We keep your application and documents only as long as we need them to review your application, manage your loan and meet our legal duties. After that, we delete them or make them anonymous.')),
('How we protect it',P('Our website uses an encrypted connection (HTTPS), so information you send us is protected in transit. Access to your application is limited to the people who need it to do their job.')+P('No method of sending or storing information online is completely secure, so we cannot promise absolute security. If we learn of a breach that affects you, we will tell you as the law requires.')),
('Your choices and rights',P('You can ask us to:')+UL('Show you the personal information we hold about you.','Correct information that is wrong or incomplete.','Delete your information, unless the law requires us to keep it.','Stop contacting you about anything other than your application or loan.')+P(f'Depending on where you live, such as California, you may have extra rights under local law. To make a request, email {M}. We may need to confirm your identity first, and we will reply within the time the law allows.')),
('Children',P('Our services are for adults only. We do not knowingly collect information from anyone under 18.')),
('Changes to this policy',P('We may update this policy from time to time. The date at the top shows when it last changed. If we make an important change, we will show a clear notice on our website.')),
]),
'terms-and-conditions':dict(intro='The rules for using the Paycryptify website and applying for a loan. Please read them before you apply.',
short=['Applying is free and does not commit you to a loan.','An application is not a loan offer. Your offer depends on our review.','Your loan agreement, which you read before signing, sets out your loan terms.','Never pay anyone a fee, tax or deposit to release a loan.'],
secs=[
('About these terms',P('These terms apply to your use of the Paycryptify website and to any application you send us. By using the website, you agree to them. If you do not agree, please do not use the website.')+P('"We", "us" and "our" mean Paycryptify, New York, USA. "You" means the person using the website or applying for a loan.')),
('Who can apply',P('To apply, you must:')+UL('Be at least 18 years old.','Be able to enter into a legal contract.','Apply for yourself, using your own true and complete information.')),
('Your application',P('Applying is free. Sending an application does not commit you to take a loan, and it is not a loan offer from us.')+P('We review every application. We may ask you for more information or documents, and we may decline an application. If we decline, we do not have to give a reason, unless the law requires it.')+P('You must give us true, complete and current information. If any information is false or misleading, we may decline your application or end your loan.')),
('Your loan offer and agreement',P('If we can lend to you, we will send you a loan offer. It shows the amount, the length, the interest rate, the monthly payment and the total you will repay.')+P('Your loan only starts when you sign a loan agreement. That agreement sets out your full loan terms and takes priority over anything on this website. Please read it carefully before you sign.')),
('Rates and examples',P('Rates, amounts and example loans on our website are a guide only. Your actual rate and payments depend on your application and may differ from any example.')),
('Security and your crypto',P('We do not ask you to hand over your bitcoin or any other property as security for your loan.')+P('We will <b>never</b> ask for your wallet password, recovery phrase or private keys. Never share them with anyone, including people who say they work for us.')),
('Fees and scams',P('There is no fee to apply. We will never ask you to pay a fee, tax, insurance or deposit to release a loan.')+P(f'If anyone asks you for money to release a loan, it is a scam. Do not pay, and report it to us at {M}.')),
('Using our website',P('You agree not to:')+UL('Use the website for anything unlawful or fraudulent.','Try to access parts of the website or our systems that you are not allowed to access.','Upload anything harmful, such as viruses.','Copy or reuse our content for commercial purposes without our written permission.')),
('Information on our website',P('The live crypto prices on our website come from other companies and may be delayed or wrong. They are for information only.')+P('Nothing on our website is financial, legal or tax advice. If you are not sure whether a loan is right for you, please get independent advice.')),
('Our content',P('The Paycryptify name, logo, text and design on this website belong to us. You may view and print pages for your own personal use.')),
('Our responsibility to you',P('We work to keep our website accurate and available, but we cannot promise it will always be error-free or available without interruption.')+P('As far as the law allows, we are not responsible for losses caused by using the website, by delays, or by websites we link to. Nothing in these terms limits any rights you have under law that cannot be limited.')),
('Changes to these terms',P('We may update these terms from time to time. The date at the top shows when they last changed. The terms in place when you send your application apply to that application.')),
('Governing law',P('These terms are governed by the laws of the State of New York, USA.')),
]),
'cookie-policy':dict(intro='What cookies are, which ones our website uses, and how you can control them.',
short=['We do not use advertising or tracking cookies.','We do not use analytics tools to follow you around the web.','Visitors do not need to accept any cookies to use our website.','You can block or delete cookies in your browser at any time.'],
secs=[
('What cookies are',P('Cookies are small text files that a website saves in your browser. Websites use them to remember things, such as whether you are logged in. Similar tools, such as local storage, work in the same way.')),
('Cookies we use',P('We keep cookies to a minimum. Visitors who use our website and apply for a loan do not need any cookies.')+'<div class="lg-tbl" role="region" aria-label="Cookies table" tabindex="0"><table><thead><tr><th scope="col">Type</th><th scope="col">Used for</th><th scope="col">Used on our website</th></tr></thead><tbody>'
 '<tr><td>Strictly necessary</td><td>Security and logging in to the website&rsquo;s admin area. Only set for our own staff.</td><td><span class="lg-y">Yes, staff only</span></td></tr>'
 '<tr><td>Analytics</td><td>Counting visits and tracking how people use a website.</td><td><span class="lg-n">No</span></td></tr>'
 '<tr><td>Advertising</td><td>Showing you ads and following you across websites.</td><td><span class="lg-n">No</span></td></tr>'
 '<tr><td>Social media</td><td>Share buttons and embedded posts.</td><td><span class="lg-n">No</span></td></tr></tbody></table></div>'),
('Other services on our pages',P('Some parts of our website load content from other companies. They do not set cookies through our website, but your browser shares your IP address with them so the content can load:')+UL('<b>Google Fonts</b>, for the font on our pages.','<b>CoinGecko</b> and <b>Coinbase</b>, for the live crypto prices on our homepage.')),
('How to control cookies',P('You can block or delete cookies in your browser settings. Here is where to find them:')+UL('<b>Chrome:</b> Settings, then Privacy and security, then Third-party cookies.','<b>Safari:</b> Settings, then Privacy.','<b>Firefox:</b> Settings, then Privacy and Security.','<b>Edge:</b> Settings, then Cookies and site permissions.')+P('Blocking cookies does not stop you using our website or applying for a loan.')),
('Changes to this policy',P('If we start using new cookies, we will update this policy first and, where the law requires it, ask for your consent. The date at the top shows when this policy last changed.')),
]),
'responsible-lending':dict(intro='How we lend responsibly, what to think about before you borrow, and where to get help if you need it.',
short=['We show you the full cost of your loan before you sign.','We check that a loan is affordable for you before we offer one.','We never charge a fee to apply or pressure you to borrow.','If you are worried about payments, talk to us early.'],
secs=[
('Our approach',P('A loan should help you, not cause you money problems. Our aim is to lend only when we believe you can comfortably repay, and to make every cost clear before you decide.')),
('Before you borrow',P('Ask yourself:')+UL('Do I really need this loan, and is now the right time?','Can I afford the monthly payment, even if my income goes down or my costs go up?','Have I compared the total cost with other options?','Do I understand what happens if I miss a payment?')+P('Only borrow what you need. A smaller loan or a shorter length usually means you pay less interest overall.')),
('Know the full cost',P('Before you sign, your loan offer shows the monthly payment, the total to repay and the total interest. Here is an example:')+'<div class="lg-ex"><div class="lg-ex-h">Example loan</div><dl><div><dt>Loan amount</dt><dd>$50,000</dd></div><div><dt>Length</dt><dd>2 years</dd></div><div><dt>Interest rate</dt><dd>8.99%</dd></div><div><dt>Monthly payment</dt><dd>$2,284</dd></div><div><dt>Total interest</dt><dd>$4,816</dd></div><div><dt>Fee to apply</dt><dd>$0</dd></div><div class="lg-ex-t"><dt>Total to repay</dt><dd>$54,816</dd></div></dl><p>This is an example only. Your offer depends on your application and may differ.</p></div>'),
('How we check affordability',P('When you apply, we look at your income, your identity and the loan you ask for. We may ask for more documents before we decide.')+P('If we think a loan would not be affordable for you, we will decline it or offer a smaller amount. We make this decision to protect you.')),
('What we will never do',UL('Charge you a fee to apply.','Ask you to pay a fee, tax or deposit to release a loan.','Ask for your wallet password, recovery phrase or private keys.','Ask you to hand over your bitcoin or other property as security.','Pressure you to borrow more, or to decide quickly.')),
('If you are struggling to pay',P(f'Contact us as soon as you think you may have trouble making a payment. The earlier you tell us, the more ways we may have to help. Email {M}.')+P('Your loan agreement explains what happens if a payment is late or missed. Please read it before you sign.')),
('Free, independent help',P('If you are worried about debt, these US organizations offer free, independent information and help:')+UL('<a href="https://www.consumerfinance.gov/" target="_blank" rel="noopener">Consumer Financial Protection Bureau</a>: guides on loans, credit and your rights.','<a href="https://www.nfcc.org/" target="_blank" rel="noopener">National Foundation for Credit Counseling</a>: free and low-cost credit counseling.')),
('Protect yourself from scams',P('Scammers sometimes pretend to be lenders. A real lender will never ask you to pay money before you receive a loan, or ask for your crypto wallet details.')+P(f'If you are unsure whether a message really comes from us, email {M} before you reply.')),
]),
}
def slug(t):return re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')
CSS=open(''+os.path.dirname(os.path.abspath(__file__))+'/legal.css').read()
JS=open(''+os.path.dirname(os.path.abspath(__file__))+'/legal.js').read()
for key,title in PAGES:
    d=DOCS[key]
    tabs=''.join(f'<a href="/{k}/"'+(' aria-current="page"' if k==key else '')+f'>{t}</a>' for k,t in PAGES)
    toc=''.join(f'<li><a href="#lg-{slug(h)}"><span>{i+1}</span>{h}</a></li>' for i,(h,_) in enumerate(d['secs']))
    secs=''.join(f'<section id="lg-{slug(h)}" class="lg-s"><h2><span class="lg-n2">{i+1}</span>{h}</h2>{b}</section>' for i,(h,b) in enumerate(d['secs']))
    short=''.join(f'<li><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10"/><path d="M6 10.4l2.6 2.6L14.2 7.4"/></svg><span>{x}</span></li>' for x in d['short'])
    page=f'''<!-- ===== Elementor HTML block: {title} page. Paste from here ===== -->
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<div id="pz-legal">
<div class="lg-top"><div class="lg-card">
<nav class="lg-crumb" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span>Legal</span></nav>
<h1>{title}</h1>
<p class="lg-intro">{d['intro']}</p>
<p class="lg-upd"><svg viewBox="0 0 20 20" aria-hidden="true"><rect x="2.5" y="3.5" width="15" height="14" rx="3"/><path d="M2.5 8h15M6.5 2v3M13.5 2v3"/></svg>Last updated {UPD}</p>
<svg class="lg-art" viewBox="0 0 260 260" aria-hidden="true"><rect x="58" y="34" width="150" height="196" rx="18"/><rect x="40" y="52" width="150" height="196" rx="18" class="f"/><path d="M68 98h94M68 122h94M68 146h70M68 170h86M68 194h52"/><circle cx="178" cy="210" r="34" class="s"/><path d="M164 210l10 10 20-20" class="c"/></svg>
</div>
<nav class="lg-tabs" aria-label="Legal pages">{tabs}</nav>
</div>
<div class="lg-body">
<aside class="lg-side"><details class="lg-toc" open><summary>On this page</summary><ol>{toc}</ol></details></aside>
<article class="lg-doc">
<div class="lg-short"><h2>In short</h2><ul>{short}</ul></div>
{secs}
<div class="lg-help"><div><h2>Questions about this page?</h2><p>Email us and we will reply as soon as we can.</p></div><a class="lg-btn" href="mailto:{MAIL}">Email {MAIL}</a></div>
<p class="lg-addr"><span>Paycryptify</span><span>New York, USA</span><a href="mailto:{MAIL}">{MAIL}</a></p>
</article>
</div>
</div>
<script>{JS}</script>
<!-- ===== paste to here ===== -->
'''
    open(OUT+f'paycryptify-{key}.txt','w').write(page)
    print(key,len(page))
