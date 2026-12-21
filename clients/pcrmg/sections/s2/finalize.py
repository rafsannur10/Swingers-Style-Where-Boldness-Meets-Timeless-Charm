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
(HERE.parent / 'pcrmg-section2-elementor.txt').write_text(s)
print('ok')
