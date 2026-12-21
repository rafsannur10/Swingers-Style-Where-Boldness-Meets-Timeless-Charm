# Builds the final Section 2 Elementor block from design sd1.
import pathlib
HERE = pathlib.Path(__file__).parent
s = (HERE / 'sd1-elementor.txt').read_text()
R = [
 ('data-email="info@pcrmg.llc" novalidate>',
  'data-endpoint="/wp-admin/admin-ajax.php" data-redirect="https://pcrmg.llc/thank-you/" novalidate>\n  <div class="sd1-hp" aria-hidden="true"><label for="sd1-web">Website</label><input id="sd1-web" name="website" tabindex="-1" autocomplete="off"></div>'),
 ("""    const d = Object.fromEntries(new FormData(f));
    const body = `Name: ${d.name}\\nEmail: ${d.email}\\nPhone: ${d.phone}\\nAmount lost: $${d.amount || 'not given'}\\n\\n${d.message}`;
    location.href = `mailto:${f.dataset.email}?subject=${encodeURIComponent('New case: ' + d.name)}&body=${encodeURIComponent(body)}`;
    status.textContent = 'Your email app is opening with the case details. Press send there to submit.'; status.classList.add('ok');""",
  """    const btn = f.querySelector('.sd1-send'), fd = new FormData(f); fd.append('action', 'pcrmg_case');
    btn.disabled = true; btn.querySelector('span').textContent = 'Sending…';
    fetch(f.dataset.endpoint, { method:'POST', body:fd, credentials:'same-origin' })
      .then(r => r.json()).then(j => { if (!j || !j.success) throw new Error(); location.href = f.dataset.redirect; })
      .catch(() => { btn.disabled = false; btn.querySelector('span').textContent = 'Send case';
        status.innerHTML = 'Your case didn\\'t send. Try again, or call <a href="tel:+13235285393">(323) 528-5393</a>.'; status.classList.add('bad'); });"""),
 ('.sd1{--bg:', '.sd1{width:100vw!important;max-width:100vw!important;margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important;--bg:'),
 ('.sd1-status.ok{color:#1D7A44}', '.sd1-status.ok{color:#1D7A44}.sd1-status.bad{color:var(--r2)}.sd1-status a{color:inherit;font-weight:700}\n.sd1-hp{position:absolute!important;left:-9999px;width:1px;height:1px;overflow:hidden}\n.sd1-send[disabled]{opacity:.7;cursor:progress}'),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
MOBILE = '''
@media (max-width:980px){
.sd1{padding:64px 20px!important}
.sd1-head,.sd1-grid{grid-template-columns:1fr!important}
.sd1-head{gap:14px;margin-bottom:28px}
.sd1-grid{gap:40px}
.sd1-vid{align-self:stretch}
.sd1.in-view .sd1-vid::before{transform:translate(10px,10px)}
.sd1-vid::after{left:-14px;top:-14px}
.sd1-logos{grid-template-columns:repeat(3,1fr)!important}
}
@media (max-width:600px){
.sd1 h2{font-size:42px}
.sd1-head p{font-size:16px}
.sd1-side h3+p a{white-space:nowrap}
.sd1-side h3{font-size:34px}
.sd1-play span{width:68px;height:68px}.sd1-play svg{width:26px;height:26px;margin-left:4px}
.sd1-cap{left:14px;bottom:12px;font-size:12px}.sd1-cap b{font-size:16px}
.sd1-chip{right:12px;top:12px;padding:5px 9px;font-size:11.5px}
.sd1-row{grid-template-columns:1fr!important;gap:0}
.sd1-f textarea{min-height:110px;height:110px}
.sd1-logos{grid-template-columns:repeat(2,1fr)!important;gap:12px}
.sd1-logos li{height:84px}
.sd1-logos li:last-child{grid-column:1/-1}
}
'''
s = s.replace('</style>', MOBILE + '</style>', 1)
(HERE.parent / 'pcrmg-section2-elementor.txt').write_text(s)
print('ok')
