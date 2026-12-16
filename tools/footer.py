"""One footer for the whole site (v3, Dec 2026: structured dark footer, replaces the pill-pit footer).
Used by build_blog.py, build_services.py and apply_footer.py (work pages). The homepage carries the same markup inline."""
import datetime

import pathlib as _p
from header import MENU
HEAD = '<style id="ft-css">' + (_p.Path(__file__).resolve().parent.parent / 'css/footer.css').read_text(encoding='utf-8').replace('\n', '') + '</style>'
SCRIPTS = ''
CERT = 'https://techbehemoths.com/awards-2026/certificates/01a27b23-03c0-7370-abf0-3b98dee206c5'
ARW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M9 7h8v8"/></svg>'


def footer_html(contact_href='/contact/'):
    y = datetime.date.today().year
    services = ''.join(f'<a href="{u}">{n}</a>' for c, n, d, u, ic in MENU)
    return f'''<footer class="foot3" id="footer">
 <div class="f3w">
  <div class="f3top">
   <h2>Your brand should look <em>as good as it is.</em></h2>
   <a class="f3cta" href="{contact_href}">Start a project {ARW}</a>
  </div>
  <div class="f3grid">
   <div class="f3c">
    <h3>Multan</h3>
    <p>Office #1, Basement, Al Shifa Hospital, Masoom Shah Rd, Multan, Pakistan.</p>
    <a class="f3m" href="https://wa.me/923009590042" target="_blank" rel="noopener">+92 300 959 0042</a>
    <a class="f3m" href="mailto:hello@digitallineup.com">hello@digitallineup.com</a>
   </div>
   <div class="f3c"><h4>Services</h4><nav class="f3l" aria-label="Services">{services}</nav></div>
   <div class="f3c"><h4>Company</h4><nav class="f3l" aria-label="Company"><a href="/work/">Work</a><a href="/about/">About</a><a href="/blog/">Blog</a><a href="/playbooks/">Playbooks</a><a href="/free-tools/">Free Tools</a><a href="/ali-hannan-siddique/">Founder</a><a href="/contact/">Contact</a></nav></div>
   <nav class="f3s" aria-label="Social links">
    <a href="https://www.instagram.com/digitallineup_/" target="_blank" rel="noopener">Instagram</a>
    <a href="https://www.linkedin.com/company/digital-lineup-agency" target="_blank" rel="noopener">LinkedIn</a>
    <a href="https://www.facebook.com/digitallineup1" target="_blank" rel="noopener">Facebook</a>
    <a href="https://www.youtube.com/@DigitalLineup" target="_blank" rel="noopener">YouTube</a>
    <a href="https://www.tiktok.com/@digitallineup" target="_blank" rel="noopener">TikTok</a>
    <a href="https://www.google.com/maps?cid=114504805028664053" target="_blank" rel="noopener">Google 5.0</a>
   </nav>
  </div>
  <a class="f3aw" href="{CERT}" target="_blank" rel="noopener" aria-label="Digital Lineup is a TechBehemoths Awards 2026 winner in Pakistan for Advertising, Social Media Marketing and Branding. Open the verified certificate.">
   <img src="/img/techbehemoths-award-2026.png" alt="TechBehemoths 2026 Winner badge" width="615" height="435" loading="lazy" decoding="async">
   <span><small>TechBehemoths Awards 2026</small><b>Award-winning agency in Pakistan</b><i>Advertising, Social Media Marketing and Branding</i></span>
   <u>Verify certificate {ARW}</u>
  </a>
  <div class="f3bot">
   <span>&copy; {y} Digital Lineup. Multan, Pakistan.</span>
   <nav aria-label="Legal"><a href="/privacy-policy/">Privacy Policy</a><a href="/contact/">Contact</a></nav>
   <a class="f3up" href="#">Back to top <i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg></i></a>
  </div>
 </div>
</footer>'''
