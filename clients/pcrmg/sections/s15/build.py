# Contact page sections: form (ca), NAP + map (cb), FAQ (cf). Writes c?.html + -elementor.txt and pcrmg-contact-*.txt
import pathlib, json
HERE = pathlib.Path(__file__).parent
s14 = (HERE.parent / 's14' / 'build.py').read_text()
exec(s14[:s14.index("page('ra'")])
OUT = HERE
EMAIL = 'support@pcrmg.llc'
ADDR1, ADDR2 = 'Los Angeles, CA 90045-6726', 'United States'
MAPQ = 'https://www.google.com/maps/search/?api=1&query=Los+Angeles%2C+CA+90045-6726'
EMBED = 'https://maps.google.com/maps?q=Los%20Angeles%2C%20CA%2090045-6726&z=13&output=embed'
SEND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11.5 21 3l-8.5 18-2.2-7.3z"/></svg>'
I_PHONE = '<path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'
I_MAIL = '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>'
I_PIN = '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'
I_BLD = '<path d="M4 21V8l8-5 8 5v13"/><path d="M9 21v-6h6v6M3 21h18"/>'
I_SHLD = '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>'
def ic(p): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'

# ================= CA: process + form =================
PROC = [
 ('Send your details', 'Fill in the form or call us. Tell us what happened, in your own words.'),
 ('We review your case', 'An investigator reads everything you send and may ask follow-up questions.'),
 ('Get a clear plan and quote', 'We explain what can be traced, the cost and the timeline before any work begins.'),
]
READY = ['Wallet addresses', 'Transaction IDs (hashes)', 'Dates and amounts', 'Screenshots and chats']
TYPES = ['Crypto scam', 'Investment platform', 'Romance scam', 'Phishing or drainer', 'Background check', 'Something else']
FORM = ('<form class="P-form" data-endpoint="/wp-admin/admin-ajax.php" data-redirect="https://pcrmg.llc/thank-you/" novalidate>'
        '<div class="P-hp" aria-hidden="true"><label for="P-web">Website</label><input id="P-web" name="website" tabindex="-1" autocomplete="off"></div>'
        '<div class="P-fh"><b>Submit your case</b><span>Takes about 2 minutes</span></div>'
        '<fieldset class="P-types"><legend>What is it about?</legend><div>' + ''.join(
            f'<label><input type="radio" name="ctype" value="{t}"{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, t in enumerate(TYPES)) + '</div></fieldset>'
        '<div class="P-row"><div class="P-f"><label for="P-name">Full name</label><input id="P-name" name="name" autocomplete="name" required><p class="P-err" id="P-name-e"></p></div>'
        '<div class="P-f"><label for="P-email">Email</label><input id="P-email" name="email" type="email" autocomplete="email" required><p class="P-err" id="P-email-e"></p></div></div>'
        '<div class="P-row"><div class="P-f"><label for="P-phone">Phone</label><input id="P-phone" name="phone" type="tel" autocomplete="tel" required><p class="P-err" id="P-phone-e"></p></div>'
        '<div class="P-f"><label for="P-amt">Amount lost <small>(optional)</small></label><div class="P-money"><input id="P-amt" name="amount" inputmode="decimal" placeholder="25,000"></div><p class="P-err" id="P-amt-e"></p></div></div>'
        '<div class="P-f"><label for="P-msg">What happened?</label><textarea id="P-msg" name="message" rows="5" placeholder="When it happened, which coin or platform, and how you sent the funds." required></textarea><p class="P-err" id="P-msg-e"></p></div>'
        f'<button class="P-send" type="submit"><span>Send my case</span><i>{SEND}</i></button>'
        '<p class="P-status" role="status" aria-live="polite"></p>'
        f'<p class="P-priv">{ic(I_SHLD)}Your details stay confidential and are used only for your case.</p></form>')
HTML_CA = ('<div class="P-in"><div class="P-g"><div class="P-l"><div class="P-up"><span class="P-kick">Start your case</span><h2 id="P-title">Tell us what <span class="P-o">happened.</span></h2>'
           '<p class="P-lead">Send us the basics. An investigator reviews your case and tells you plainly what can be traced and what to do next.</p></div>'
           '<ol class="P-proc">' + ''.join(f'<li class="P-up" style="--d:{.15 + i * .12:.2f}s"><b>{i + 1}</b><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(PROC)) + '</ol>'
           '<div class="P-ready P-up" style="--d:.5s"><span>Helpful to have ready</span><ul>' + ''.join(f'<li>{r}</li>' for r in READY) + '</ul></div>'
           f'<a class="P-call P-up" style="--d:.6s" href="{TEL}"><i>{ic(I_PHONE)}</i><span><small>Prefer to talk?</small><b>Call {PHONE}</b></span></a></div>'
           '<div class="P-r P-up" style="--d:.2s"><div class="P-card">' + FORM + '</div></div></div></div>')
CSS_CA = """
.P{background:radial-gradient(800px 600px at 85% 40%,rgba(210,51,42,.12),transparent 70%),#0F1216}
.P-g{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(40px,5vw,88px);align-items:start}
.P-l .P-lead{margin-top:20px}
.P .P-proc{position:relative;display:grid;gap:0;margin:40px 0 0;padding:0;list-style:none!important}
.P-proc::before{content:"";position:absolute;left:21px;top:24px;bottom:24px;width:2px;background:rgba(255,255,255,.1)}
.P-proc::after{content:"";position:absolute;left:21px;top:24px;width:2px;height:0;background:linear-gradient(#FF5A4E,#F2A93B);transition:height 1.6s cubic-bezier(.4,0,.2,1) .5s}
.P.in .P-proc::after{height:calc(100% - 48px)}
.P-proc li{position:relative;display:flex;gap:20px;padding:12px 0}
.P-proc b{position:relative;z-index:1;display:grid;place-items:center;flex:none;width:44px;height:49px;clip-path:""" + HEX + """;background:#D2332A;color:#fff;font-weight:800;font-size:16px}
.P-proc li:last-child b{background:#F2A93B;color:#0F1216}
.P-proc h3{font-size:19px;margin-top:4px}.P-proc p{margin-top:5px!important;color:#ABA69C;font-size:15px;line-height:1.6;max-width:30em}
.P-ready{margin-top:30px;padding:20px 22px;border-radius:20px;border:1px dashed rgba(255,255,255,.16)}
.P-ready>span{font:500 12.5px "Roboto Mono",monospace;color:#8F8A81}
.P .P-ready ul{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}
.P-ready li{display:inline-flex;align-items:center;gap:8px;padding:7px 12px;border-radius:999px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.09);font-size:13.5px;color:#D9D4CB}
.P-ready li::before{content:"";width:7px;height:8px;clip-path:""" + HEX + """;background:#FF5A4E}
.P-call{display:inline-flex;align-items:center;gap:14px;margin-top:26px;color:#F2EEE6!important}
.P-call i{display:grid;place-items:center;width:50px;height:50px;border-radius:50%;border:1px solid rgba(255,255,255,.2);transition:background-color .3s,border-color .3s}
.P-call:hover i{background:#D2332A;border-color:#D2332A}
.P-call svg,.P-priv svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.P-call small{display:block;font:500 12px "Roboto Mono",monospace;color:#8F8A81}.P-call b{font-size:18px;font-weight:800;letter-spacing:-.02em}
.P-card{position:relative;padding:clamp(24px,3vw,40px);border-radius:30px;background:linear-gradient(170deg,rgba(28,33,40,.92),rgba(18,22,27,.92));border:1px solid rgba(255,255,255,.1);box-shadow:0 60px 120px -50px rgba(0,0,0,.9);backdrop-filter:blur(12px)}
.P-card::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;pointer-events:none;background:linear-gradient(160deg,rgba(255,90,78,.7),transparent 35%,transparent 70%,rgba(242,169,59,.4));-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.P-fh{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin-bottom:22px}.P-fh b{font-size:24px;font-weight:800;letter-spacing:-.03em}
.P-fh span{font:500 12px "Roboto Mono",monospace;color:#8F8A81}
.P-hp{position:absolute!important;left:-9999px!important;width:1px;height:1px;overflow:hidden}
.P-types{border:0!important;margin:0 0 18px!important;padding:0!important;min-width:0}
.P-types legend{padding:0;margin-bottom:10px;font-size:14px;font-weight:700;color:#D9D4CB}
.P-types>div{display:flex;flex-wrap:wrap;gap:8px}
.P-types label{position:relative;cursor:pointer;margin:0}
.P-types input{position:absolute;opacity:0;width:1px;height:1px}
.P-types span{display:inline-flex;align-items:center;height:38px;padding:0 14px;border-radius:999px;border:1px solid rgba(255,255,255,.14);font-size:13.5px;font-weight:600;color:#C9C4BA;transition:background-color .25s,border-color .25s,color .25s}
.P-types label:hover span{border-color:rgba(255,255,255,.35)}
.P-types input:checked+span{background:rgba(210,51,42,.18);border-color:#FF5A4E;color:#fff}
.P-types input:focus-visible+span{outline:2px solid #fff;outline-offset:2px}
.P-row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.P-f{display:grid;gap:7px;margin-bottom:14px}
.P-f label{font-size:14px;font-weight:700;color:#D9D4CB}.P-f label small{font-weight:500;color:#8F8A81}
.P .P-f input,.P .P-f textarea{width:100%!important;box-sizing:border-box!important;margin:0!important;padding:0 16px!important;height:52px!important;border-radius:14px!important;border:1px solid rgba(255,255,255,.12)!important;background:rgba(10,12,15,.6)!important;color:#F2EEE6!important;font:500 15.5px "Manrope",sans-serif!important;box-shadow:none!important;outline:none!important;transition:border-color .25s,box-shadow .25s,background-color .25s}
.P .P-f textarea{height:auto!important;min-height:132px;padding:14px 16px!important;line-height:1.55;resize:vertical}
.P .P-f input::placeholder,.P .P-f textarea::placeholder{color:#6E6960!important;opacity:1}
.P .P-f input:hover,.P .P-f textarea:hover{border-color:rgba(255,255,255,.24)!important}
.P .P-f input:focus,.P .P-f textarea:focus{border-color:#FF5A4E!important;background:rgba(10,12,15,.85)!important;box-shadow:0 0 0 4px rgba(255,90,78,.15)!important}
.P .P-f [aria-invalid="true"]{border-color:#FF5A4E!important}
.P-money{position:relative}.P-money::before{content:"$";position:absolute;left:16px;top:50%;transform:translateY(-50%);color:#8F8A81;font-weight:700;pointer-events:none}
.P .P-money input{padding-left:32px!important}
.P-err{min-height:0;color:#FF8A80;font-size:13px}.P-err:empty{display:none}
.P .P-send{all:unset;box-sizing:border-box;cursor:pointer;display:flex!important;align-items:center;justify-content:space-between;width:100%;height:60px;margin-top:6px;padding:0 8px 0 26px!important;border-radius:999px!important;background:#D2332A!important;color:#fff!important;font:700 17px "Manrope",sans-serif!important;box-shadow:0 22px 44px -18px rgba(210,51,42,.9);transition:background-color .25s}
.P .P-send:hover{background:#B92A22!important}.P .P-send:disabled{opacity:.7;cursor:wait}
.P .P-send:focus-visible{outline:3px solid #fff;outline-offset:3px}
.P-send i{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:rgba(255,255,255,.18);transition:transform .35s cubic-bezier(.2,.7,.2,1)}
.P-send:hover i{transform:translate(3px,-3px) rotate(-8deg)}
.P-send svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linejoin:round}
.P-status{margin-top:12px!important;font-size:14px;color:#D9D4CB}.P-status:empty{display:none}.P-status.bad{color:#FF8A80}.P-status a{color:#fff!important;text-decoration:underline!important}
.P-priv{display:flex;align-items:center;gap:9px;margin-top:16px!important;font-size:13.5px;color:#8F8A81}.P-priv svg{width:17px;height:17px;color:#3FCB7E;flex:none}
@media (max-width:1000px){.P-g{grid-template-columns:1fr}.P-r{order:0}}
@media (max-width:1000px){.P-g{display:flex;flex-direction:column;gap:0}.P-l{display:contents}.P-l>.P-up:first-child{order:1}.P-r{order:2;margin-top:32px}.P .P-proc{order:3;margin-top:44px}.P-ready{order:4}.P-call{order:5;align-self:flex-start}}
@media (max-width:860px){.P-row{grid-template-columns:1fr;gap:0}.P-card{padding:22px 18px;border-radius:24px}.P-fh b{font-size:21px}
.P-types span{height:36px;padding:0 12px;font-size:13px}.P .P-proc{margin-top:30px}.P-proc h3{font-size:18px}}
"""
JS_CA = REVEAL + """
const f = root.querySelector('.P-form'), status = f.querySelector('.P-status');
const rules = {
  name: v => v.trim() ? '' : 'Enter your name.',
  email: v => /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v.trim()) ? '' : 'Enter an email like name@example.com.',
  phone: v => v.replace(/\\D/g, '').length >= 7 ? '' : 'Enter a phone number we can call.',
  amount: v => !v.trim() || /^[\\d,]+(\\.\\d{1,2})?$/.test(v.trim()) ? '' : 'Numbers only, for example 25,000.',
  message: v => v.trim().length >= 10 ? '' : 'Tell us briefly what happened.'
};
const check = el => { const m = rules[el.name](el.value), e = document.getElementById(el.id + '-e');
  e.textContent = m; el.setAttribute('aria-invalid', m ? 'true' : 'false'); m ? el.setAttribute('aria-describedby', e.id) : el.removeAttribute('aria-describedby'); return !m; };
const fields = [...f.elements].filter(el => rules[el.name]);
fields.forEach(el => { el.addEventListener('blur', () => el.value && check(el)); el.addEventListener('input', () => el.getAttribute('aria-invalid') === 'true' && check(el)); });
f.addEventListener('submit', ev => {
  ev.preventDefault(); status.textContent = ''; status.className = 'P-status';
  const bad = fields.filter(el => !check(el)); if (bad.length) { bad[0].focus(); return; }
  const btn = f.querySelector('.P-send'), fd = new FormData(f), t = fd.get('ctype');
  fd.set('message', 'Case type: ' + t + '\\n\\n' + fd.get('message')); fd.delete('ctype'); fd.append('action', 'pcrmg_case');
  btn.disabled = true; btn.querySelector('span').textContent = 'Sending...';
  fetch(f.dataset.endpoint, { method: 'POST', body: fd, credentials: 'same-origin' })
    .then(r => r.json()).then(j => { if (!j || !j.success) throw new Error(); location.href = f.dataset.redirect; })
    .catch(() => { btn.disabled = false; btn.querySelector('span').textContent = 'Send my case';
      status.innerHTML = 'Your case did not send. Try again, or call <a href="__TEL__">__PHONE__</a>.'; status.classList.add('bad'); });
});
""".replace('__TEL__', TEL).replace('__PHONE__', PHONE)

# ================= CB: NAP + map =================
NAP = [
 (I_BLD, 'Business', 'Premier Consulting & Risk Management Group, LLC', None),
 (I_PIN, 'Office', f'{ADDR1}<br>{ADDR2}', MAPQ),
 (I_PHONE, 'Phone', PHONE, TEL),
 (I_MAIL, 'Email', EMAIL, 'mailto:' + EMAIL),
]
def nap_row(i, t, v, h):
    inner = f'<i>{ic(i)}</i><span><small>{t}</small><b>{v}</b></span>'
    if h:
        x = ' target="_blank" rel="noopener"' if h.startswith('http') else ''
        return f'<li><a href="{h}"{x}>{inner}<em aria-hidden="true">{ARROW}</em></a></li>'
    return f'<li><div>{inner}</div></li>'
HTML_CB = ('<div class="P-in"><div class="P-g"><div class="P-l P-up"><span class="P-kick">Find us</span><h2 id="P-title">Based in <span class="P-o">Los Angeles.</span></h2>'
           '<p class="P-lead">Reach us by phone or email, or send your case through the form. Every message is read by an investigator.</p>'
           '<ul class="P-nap" itemscope itemtype="https://schema.org/ProfessionalService">' + ''.join(nap_row(*n) for n in NAP) + '</ul>'
           f'<div class="P-bbb"><span class="P-badge"><b>A+</b><small>BBB</small></span><p>BBB accredited since 2019.</p><a href="{BBB}" target="_blank" rel="noopener">Verify {ARROW}</a></div></div>'
           '<div class="P-r P-up" style="--d:.15s"><div class="P-map"><div class="P-ph" aria-hidden="true"><svg viewBox="0 0 600 600" preserveAspectRatio="xMidYMid slice">'
           '<defs><pattern id="P-gr" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="rgba(150,165,185,.12)"/></pattern></defs>'
           '<rect width="600" height="600" fill="#12161B"/><rect width="600" height="600" fill="url(#P-gr)"/>'
           '<path d="M0 410 C160 380 260 450 600 330 M120 0 C150 200 90 380 170 600 M0 180 C220 210 380 140 600 200 M380 0 C360 160 440 320 400 600" fill="none" stroke="rgba(242,238,230,.14)" stroke-width="6"/></svg></div>'
           f'<iframe title="Map of {ADDR1}" src="{EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>'
           '<div class="P-pin" aria-hidden="true"><i></i><i></i><b></b></div>'
           f'<div class="P-mc"><span class="P-co">33.96° N, 118.39° W</span><b>{ADDR1}</b><a href="{MAPQ}" target="_blank" rel="noopener">Get directions {ARROW}</a></div></div></div></div></div>')
CSS_CB = """
.P{background:linear-gradient(180deg,#0F1216,#12161B)}
.P-g{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:clamp(40px,5vw,80px);align-items:stretch}
.P-l .P-lead{margin-top:20px}
.P .P-nap{display:grid;gap:10px;margin:32px 0 0;padding:0}
.P-nap a,.P-nap li>div{display:flex;align-items:center;gap:16px;padding:16px 18px;border-radius:18px;border:1px solid rgba(255,255,255,.08);background:rgba(255,255,255,.025);color:#F2EEE6!important;transition:border-color .3s,background-color .3s}
.P-nap a:hover{border-color:rgba(255,90,78,.45);background:rgba(210,51,42,.08)}
.P-nap i{display:grid;place-items:center;flex:none;width:46px;height:51px;clip-path:""" + HEX + """;background:#1F252D;transition:background .3s}
.P-nap a:hover i{background:#D2332A}
.P-nap i svg{width:20px;height:20px;fill:none;stroke:#F2EEE6;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.P-nap span{flex:1;min-width:0}.P-nap small{display:block;font:500 12px "Roboto Mono",monospace;color:#8F8A81;margin-bottom:3px}
.P-nap b{display:block;font-size:17px;font-weight:700;line-height:1.35;overflow-wrap:anywhere}
.P-nap em{display:grid;place-items:center;flex:none;width:38px;height:38px;border-radius:50%;border:1px solid rgba(255,255,255,.16);transition:transform .3s,background-color .3s,border-color .3s}
.P-nap a:hover em{background:#D2332A;border-color:#D2332A;transform:rotate(-35deg)}
.P-nap em svg,.P-bbb a svg,.P-mc a svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.P-bbb{display:flex;align-items:center;gap:14px;margin-top:18px;padding:14px 18px;border-radius:18px;background:linear-gradient(100deg,rgba(210,51,42,.16),transparent)}
.P-badge{display:grid;place-items:center;flex:none;width:52px;height:58px;clip-path:""" + HEX + """;background:#D2332A;line-height:1}
.P-badge b{font-size:18px;font-weight:800}.P-badge small{font:500 9px "Roboto Mono",monospace}
.P-bbb p{flex:1;color:#D9D4CB;font-size:15px}
.P-bbb a{display:inline-flex;align-items:center;gap:8px;height:42px;padding:0 16px;border-radius:999px;background:#D2332A;color:#fff!important;font-weight:700;font-size:14.5px;transition:background-color .25s}.P-bbb a:hover{background:#B92A22}
.P-r{display:flex}
.P-map{position:relative;flex:1;min-height:560px;border-radius:30px;overflow:hidden;border:1px solid rgba(255,255,255,.1);background:#12161B;box-shadow:0 60px 120px -50px rgba(0,0,0,.9)}
.P-ph,.P-ph svg{position:absolute;inset:0;width:100%;height:100%}
.P-map iframe{position:absolute;inset:0;width:100%!important;height:100%!important;border:0!important;margin:0!important;filter:grayscale(1) invert(.92) contrast(.88) brightness(.95);opacity:.92}
.P-map::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(15,18,22,.35),transparent 30%,transparent 60%,rgba(15,18,22,.85));box-shadow:inset 0 0 0 1px rgba(255,255,255,.04)}
.P-pin{position:absolute;left:50%;top:50%;z-index:2;width:0;height:0;pointer-events:none}
.P-pin i{position:absolute;left:-40px;top:-40px;width:80px;height:80px;border-radius:50%;border:2px solid #FF5A4E;opacity:0;animation:P-ring 2.4s ease-out infinite}
.P-pin i+i{animation-delay:1.2s}
@keyframes P-ring{0%{transform:scale(.2);opacity:.9}100%{transform:scale(1.4);opacity:0}}
.P-pin b{position:absolute;left:-11px;top:-12px;width:22px;height:24px;clip-path:""" + HEX + """;background:#FF5A4E;box-shadow:0 0 30px #FF5A4E}
.P-mc{position:absolute;left:20px;right:20px;bottom:20px;z-index:3;display:flex;align-items:center;flex-wrap:wrap;gap:6px 16px;padding:18px 20px;border-radius:20px;background:rgba(15,18,22,.82);border:1px solid rgba(255,255,255,.12);backdrop-filter:blur(10px)}
.P-co{width:100%;font:500 11.5px "Roboto Mono",monospace;color:#FF8A80}
.P-mc b{flex:1;font-size:17px;font-weight:800;letter-spacing:-.02em}
.P-mc a{display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 18px;border-radius:999px;background:#F2EEE6;color:#0F1216!important;font-weight:700;font-size:14.5px;transition:background-color .25s}.P-mc a:hover{background:#fff}
@media (max-width:1000px){.P-g{grid-template-columns:1fr}.P-map{min-height:440px}}
@media (max-width:860px){.P-nap a,.P-nap li>div{padding:14px;gap:12px}.P-nap i{width:40px;height:44px}.P-nap b{font-size:15.5px}.P-nap em{display:none}
.P-bbb{flex-wrap:wrap}.P-map{min-height:400px;border-radius:24px}.P-mc{left:12px;right:12px;bottom:12px;padding:14px 16px}.P-mc a{width:100%;justify-content:space-between}}
"""
JS_CB = REVEAL
LD_CB = json.dumps({"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Premier Consulting & Risk Management Group, LLC",
                    "url": "https://pcrmg.llc/", "telephone": "+1-934-201-3499", "email": EMAIL,
                    "address": {"@type": "PostalAddress", "addressLocality": "Los Angeles", "addressRegion": "CA", "postalCode": "90045-6726", "addressCountry": "US"},
                    "sameAs": [BBB]}, ensure_ascii=False)
HTML_CB += f'\n<script type="application/ld+json">{LD_CB}</script>'

page('ca', HTML_CA, CSS_CA, JS_CA, 'submit-case')
page('cb', HTML_CB, CSS_CB, JS_CB, 'find-us')

# ================= CF: FAQ (approved design 2) =================
FAQ3 = [
 ('report', 'What should I include when I contact you?',
  'Tell us what happened and when. If you have them, include wallet addresses, transaction IDs, dates and amounts, and screenshots of chats, emails or the platform. Send what you have; we will tell you what else helps.'),
 ('report', 'What happens after I submit the form?',
  'An investigator reviews your case and contacts you by email or phone. We may ask follow-up questions, then explain what can be traced, the cost and the timeline before any work begins.'),
 ('safety', 'Do I have to pay to talk to you?',
  'You can send us your case and ask questions before you decide anything. If you choose to go ahead, you receive a written quote first, so you know the cost up front.'),
 ('safety', 'Is my information kept confidential?',
  'Yes. Your case details are handled confidentially and used only for your investigation.'),
 ('trace', 'Should I report to the police before contacting you?',
  'You can contact us at any time. We still recommend filing with the FBI at ic3.gov and with your local police as soon as you can, and keeping every reference number.'),
 ('trace', 'I am not in Los Angeles. Can you still help?',
  'Blockchain tracing works from public records, so many cases do not depend on where you live. Tell us where you are and what happened, and we will confirm whether we can take your case.'),
 ('safety', 'Someone contacted me saying they are from PCRMG. How do I check?',
  'Only use the phone number and email on this website. If anyone reaches out first offering to recover your funds, call us on the number here before you share anything or pay.'),
 ('report', 'Can I send documents or screenshots?',
  'Yes. Describe them in the form, and after we reply you can send files to support@pcrmg.llc.'),
]
s8 = (HERE.parent / 's8' / 'build.py').read_text()
ns = {'__file__': str(HERE.parent / 's8' / 'build.py')}
exec(s8[:s8.index("page('fa'")], ns)
ns['OUT'] = OUT; ns['FAQ'] = FAQ3; ns['CONTACT'] = '#submit-case'
ns['HEAD'] = '<h2 id="P-title">Before you reach out.</h2><p class="P-lead">Quick answers about contacting us, what to send and what happens next.</p>'
ns['LD'] = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, q, a in FAQ3]}, ensure_ascii=False)
ns['BASE'] = ns['BASE'].replace('position:relative;overflow:hidden;isolation', 'box-sizing:border-box!important;position:relative;overflow:hidden;isolation', 1)
ns['page']('cf', 'b', ns['B'])
for f in (OUT / 'cf.html', OUT / 'cf-elementor.txt'):
    f.write_text(f.read_text().replace('id="faq"', 'id="contact-faq"'))
print('ok')
