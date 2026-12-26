"""Build the rich service pages (/digital-marketing-services/<slug>/) from tools/services/*.html.

Each source file starts with a JSON header inside an HTML comment, then the page body.
The shell adds the header with the Services mega-menu, the FAQ, the lead form,
the footer and the JSON-LD (Service, BreadcrumbList, FAQPage).
Shared CSS and JS live in /services/assets/.
"""
import json, pathlib, re, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from footer import footer_html, HEAD as FOOT_HEAD, SCRIPTS as FOOT_JS
from header import MENU, header_html, HEAD as HEAD_CSS, SCRIPTS as HEAD_JS

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'tools' / 'services'
SVC_CSS = (ROOT / 'services' / 'assets' / 'svc.css').read_text(encoding='utf-8')
SITE = 'https://digitallineup.com'
LEADS_URL = 'https://script.google.com/macros/s/AKfycbzxXJoWIFjgC3vkHPjD8hULkTI7GZZrGoFeuULeVolUNI9fhGg2DP7Lt_m7JjRn-85CKQ/exec'
VER = '20261024a'

BUDGETS = ['PKR 120K to 250K', 'PKR 250K to 500K', 'PKR 500K plus', 'in USD, let\'s talk', 'not decided yet']
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def esc(s):
    return html.escape(s, quote=True)


def faq_html(faqs):
    items = ''.join(f'<details><summary>{esc(q)}<i aria-hidden="true"></i></summary><div class="a"><p>{a}</p></div></details>' for q, a in faqs)
    return (f'<section class="s" id="faq"><div class="wrap faq"><div><span class="eyebrow">FAQ</span><h2 class="h-l" data-split style="margin-top:24px">Questions, answered.</h2>'
            f'<p class="lead mut" style="margin-top:22px" data-rv>Anything else, ask us on <a href="https://wa.me/923009590042" style="text-decoration:underline">WhatsApp</a>. A person replies, not a bot.</p></div>'
            f'<div class="qa" data-rv>{items}</div></div></section>')


def form_html(service):
    lower = {n: n.lower() for c, n, d, u, ic in MENU}
    lower['Meta Ads'] = 'Meta ads'
    opts = ''.join(f'<option value="{esc(n)}"{" selected" if n == service else ""}>{esc(lower[n])}</option>' for c, n, d, u, ic in MENU)
    opts = ('<option value="" disabled' + ('' if service in lower else ' selected') + '>pick a service</option>') + opts + '<option value="Not sure yet">not sure yet</option>'
    budgets = ''.join(f'<option>{esc(b)}</option>' for b in BUDGETS)
    arrow = '<span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M9 7h8v8"/></svg></span>'
    return f'''<section class="contact" id="contact"><div class="wrap">
<div class="ml-card" data-rv>
<span class="eyebrow" style="background:transparent;color:#fff;border-color:rgba(255,255,255,.25)">Start something cool</span>
<form id="lead" class="ml" novalidate autocomplete="on" data-url="{LEADS_URL}" toolname="requestServiceQuote" tooldescription="Request a quote or consultation from Digital Lineup for this marketing service. The team replies within one working day.">
<input class="hp" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
<p>Hi Digital Lineup, I&rsquo;m
<label class="fld"><span class="sr">Name</span><input name="name" required placeholder="your name" autocomplete="name"></label>
from <label class="fld"><span class="sr">Company or brand</span><input name="business" placeholder="your brand" autocomplete="organization"></label>
and you can reach me at
<span class="nw"><label class="fld"><span class="sr">Email</span><input type="email" name="email" required placeholder="your@email.com" autocomplete="email"></label>.</span>
I&nbsp;need
<label class="fld sel"><span class="sr">Service</span><select name="service" required>{opts}</select></label>
and the budget in&nbsp;hand&nbsp;is
<span class="nw"><label class="fld sel"><span class="sr">Budget</span><select name="budget" required><option value="" disabled selected>pick a range</option>{budgets}</select></label>.</span>
</p>
<p class="err" role="alert"></p>
<div class="mact"><button type="submit" class="btn lime big">Send now {arrow}</button>
<span class="mnote">Packages start from PKR 120,000. Or skip the form: <a href="https://wa.me/923009590042" target="_blank" rel="noopener">WhatsApp +92 300 959 0042</a></span></div>
<div class="ok" role="status"><b>Got it, thank you.</b>We will reply within one working day. For anything urgent, message us on <a href="https://wa.me/923009590042">WhatsApp</a>.</div>
</form>
</div>
<ul class="cinfo" data-rv><li><small>WhatsApp</small><a href="https://wa.me/923009590042">+92 300 959 0042</a></li>
<li><small>Email</small><a href="mailto:hello@digitallineup.com">hello@digitallineup.com</a></li>
<li><small>Studio</small><span>Office #1, Basement, Al Shifa Hospital, Masoom Shah Rd, Multan, Pakistan</span></li>
<li><small>Clients</small><span>Pakistan and worldwide, briefed remotely</span></li></ul>
</div></section>'''


def footer():
    word = ''
    for i, ch in enumerate('digital lineup.'):
        cls = ' class="g"' if ch == '.' else ''
        word += f'<span style="--i:{i}"{cls}>' + ('&nbsp;' if ch == ' ' else ch) + '</span>' 
    svc = ''.join(f'<a href="{u}">{esc(n)}</a>' for c, n, d, u, ic in MENU)
    return f'''<footer class="ft"><div class="wrap">
<div class="cols"><div><h6>Studio</h6><address>Office #1, Basement, Al Shifa Hospital, Masoom Shah Rd, Ahmad Park Colony, Multan, Pakistan.<br><br>Working with brands worldwide.</address></div>
<div><h6>Services</h6>{svc}</div>
<div><h6>Company</h6><a href="/work/">Work</a><a href="/about/">About</a><a href="/blog/">Blog</a><a href="/playbooks/">Playbooks</a><a href="/free-tools/">Free Tools</a><a href="/contact/">Contact</a><a href="/ali-hannan-siddique/">Founder</a></div>
<div><h6>Follow</h6><a href="https://www.instagram.com/digitallineup_/">Instagram</a><a href="https://www.linkedin.com/company/digital-lineup-agency">LinkedIn</a><a href="https://www.facebook.com/digitallineup1">Facebook</a><a href="https://www.youtube.com/@DigitalLineup">YouTube</a><a href="https://wa.me/923009590042">WhatsApp</a></div></div>
<div class="big" aria-hidden="true">{word}</div>
<div class="base"><span>&copy; <span data-year>2026</span> Digital Lineup. All rights reserved.</span><span><a href="/privacy-policy/">Privacy</a></span></div>
</div></footer>'''


def playbooks():
    """Every source page that declares a "playbook" block, ordered by its number."""
    out = []
    for f in sorted(SRC.glob('*.html')):
        m = re.match(r'\s*<!--(.*?)-->', f.read_text(encoding='utf-8'), re.S)
        meta = json.loads(m.group(1))
        if meta.get('playbook') and not meta.get('noindex'):
            out.append(meta)
    return sorted(out, key=lambda x: x['playbook']['n'])


def tools_list():
    """Every source page that declares a "tool" block, ordered by its number."""
    out = []
    for f in sorted(SRC.glob('*.html')):
        m = re.match(r'\s*<!--(.*?)-->', f.read_text(encoding='utf-8'), re.S)
        meta = json.loads(m.group(1))
        if meta.get('page') == 'tool' and not meta.get('noindex'):
            out.append(meta)
    return sorted(out, key=lambda x: x['tool'].get('n', '99'))


def build_one(src):
    raw = src.read_text(encoding='utf-8')
    m = re.match(r'\s*<!--(.*?)-->\s*', raw, re.S)
    meta = json.loads(m.group(1))
    body = raw[m.end():]
    path, title, desc, svc = meta['path'], meta['seo_title'], meta['description'], meta['service']
    url = SITE + path
    faqs = meta.get('faqs', [])
    if meta.get('page') == 'contact':
        ld = [
            {'@context': 'https://schema.org', '@type': 'ContactPage', 'name': meta['title'], 'url': url, 'description': desc,
             'mainEntity': {'@type': 'ProfessionalService', '@id': SITE + '/#org', 'name': 'Digital Lineup', 'url': SITE + '/',
                            'address': {'@type': 'PostalAddress', 'streetAddress': 'Office #1, Basement, Al Shifa Hospital, Masoom Shah Rd, Ahmad Park Colony', 'addressLocality': 'Multan', 'postalCode': '60000', 'addressCountry': 'PK'},
                            'telephone': '+92 300 959 0042', 'email': 'hello@digitallineup.com', 'areaServed': 'Worldwide',
                            'contactPoint': {'@type': 'ContactPoint', 'contactType': 'sales', 'telephone': '+92 300 959 0042', 'email': 'hello@digitallineup.com', 'availableLanguage': ['English', 'Urdu']}}},
            {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Contact', 'item': url}]},
        ]
    elif meta.get('page') == 'about':
        ld = [
            {'@context': 'https://schema.org', '@type': 'AboutPage', 'name': meta['title'], 'url': url, 'description': desc,
             'mainEntity': {'@type': 'ProfessionalService', '@id': SITE + '/#org', 'name': 'Digital Lineup', 'url': SITE + '/',
                            'founder': {'@type': 'Person', 'name': 'Ali Hannan Siddique', 'url': SITE + '/ali-hannan-siddique/'},
                            'address': {'@type': 'PostalAddress', 'streetAddress': 'Office #1, Basement, Al Shifa Hospital, Masoom Shah Rd, Ahmad Park Colony', 'addressLocality': 'Multan', 'addressCountry': 'PK'},
                            'telephone': '+92 300 959 0042', 'email': 'hello@digitallineup.com', 'areaServed': 'Worldwide'}},
            {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': meta['title'], 'item': url}]},
        ]
    elif meta.get('page') == 'resource':
        crumbs = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}]
        if path.startswith('/playbooks/'):
            crumbs.append({'@type': 'ListItem', 'position': 2, 'name': 'Playbooks', 'item': SITE + '/playbooks/'})
        crumbs.append({'@type': 'ListItem', 'position': len(crumbs) + 1, 'name': meta['title'], 'item': url})
        ld = [
            {'@context': 'https://schema.org', '@type': 'WebPage', 'name': meta['title'], 'url': url, 'description': desc,
             'isPartOf': {'@id': SITE + '/#website'},
             'publisher': {'@type': 'ProfessionalService', '@id': SITE + '/#org', 'name': 'Digital Lineup', 'url': SITE + '/'}},
            {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': crumbs},
        ]
    elif meta.get('page') == 'tool':
        tl = meta.get('tool', {})
        ld = [
            {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': meta['title'], 'url': url, 'description': desc,
             'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any (runs in the browser)', 'browserRequirements': 'Requires JavaScript',
             'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
             'featureList': tl.get('features', []),
             'publisher': {'@type': 'ProfessionalService', '@id': SITE + '/#org', 'name': 'Digital Lineup', 'url': SITE + '/'}},
            {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Free Tools', 'item': SITE + '/free-tools/'},
                {'@type': 'ListItem', 'position': 3, 'name': meta['title'], 'item': url}]},
        ]
    elif meta.get('page') == 'tools':
        tls = tools_list()
        ld = [
            {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': meta['title'], 'url': url, 'description': desc,
             'isPartOf': {'@id': SITE + '/#website'},
             'mainEntity': {'@type': 'ItemList', 'itemListElement': [
                 {'@type': 'ListItem', 'position': i + 1, 'url': SITE + tm['path'], 'name': tm['title']} for i, tm in enumerate(tls)]}},
            {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Free Tools', 'item': url}]},
        ]
        cards = ''.join(f'''<a class="tl-card" href="{tm['path']}" data-rv><span class="tl-k">{esc(tm['tool']['kicker'])}</span><h2>{esc(tm['title'])}</h2><p>{esc(tm['tool']['summary'])}</p><span class="tl-go">Open the tool <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>''' for tm in tls)
        body = body.replace('<!--TOOLS-->', cards)
    elif meta.get('page') == 'playbooks':
        pbs = playbooks()
        ld = [
            {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': meta['title'], 'url': url, 'description': desc,
             'isPartOf': {'@id': SITE + '/#website'},
             'mainEntity': {'@type': 'ItemList', 'itemListElement': [
                 {'@type': 'ListItem', 'position': i + 1, 'url': SITE + pm['path'], 'name': pm['playbook']['name']} for i, pm in enumerate(pbs)]}},
            {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Playbooks', 'item': url}]},
        ]
        cards = ''.join(f'''<a class="pb-card" href="{pm['path']}" data-rv><span class="pb-n">{pm['playbook']['n']}</span><span class="pb-k">{esc(pm['playbook']['kicker'])}</span><h2>{esc(pm['playbook']['name'])}</h2><p>{esc(pm['playbook']['summary'])}</p><span class="pb-go">Open playbook <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>''' for pm in pbs)
        body = body.replace('<!--PLAYBOOKS-->', cards)
    else:
        ld = [
        {'@context': 'https://schema.org', '@type': 'Service', 'name': meta['title'], 'serviceType': meta.get('service_type', svc),
         'description': desc, 'url': url, 'areaServed': meta.get('area', ['Multan', 'Pakistan', 'Worldwide']),
         'provider': {'@type': 'ProfessionalService', 'name': 'Digital Lineup', 'url': SITE + '/',
                      'address': {'@type': 'PostalAddress', 'addressLocality': 'Multan', 'addressCountry': 'PK'}}},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Services', 'item': SITE + '/digital-marketing-services/'}]
            + ([{'@type': 'ListItem', 'position': 3, 'name': meta['title'], 'item': url}] if path != '/digital-marketing-services/' else [])}
            if not meta.get('top') else
            {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': meta['title'], 'item': url}]},
        ]
    if faqs:
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': html.unescape(q), 'acceptedAnswer': {'@type': 'Answer', 'text': html.unescape(re.sub('<[^>]+>', '', a))}} for q, a in faqs]})
    ldtag = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
    robots = '<meta name="robots" content="noindex,follow">' if meta.get('noindex') else ''
    og = SITE + meta.get('og_image', '/og-home.jpg')
    down = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg>'
    is_contact = meta.get('page') == 'contact'
    faq = faq_html(faqs) if faqs else ''
    if is_contact:
        main, cta = body.replace('<!--FAQ-->', faq), '#brief'
    else:
        main, cta = body + faq + form_html(svc), '#contact'
    page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FBF6EF"><link rel="icon" href="/img/mark-dark.svg">
<style id="svc-css">{SVC_CSS}</style>{HEAD_CSS}{FOOT_HEAD}{ldtag}</head><body>
<a class="sr" href="#main">Skip to content</a>
<div class="cur" aria-hidden="true"><span></span></div>
{header_html(meta.get('nav', 'services'), svc, cta)}
<main id="main">{main}</main>
{footer_html(cta)}
{HEAD_JS}<script src="/services/assets/svc.js?v={VER}" defer></script>{FOOT_JS}</body></html>
'''
    out = ROOT / path.strip('/') / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding='utf-8')
    return path


def add_to_sitemap(paths):
    sm = ROOT / 'sitemap.xml'
    if not sm.exists():
        return
    x = sm.read_text(encoding='utf-8')
    import datetime
    today = datetime.date.today().isoformat()
    for p in paths:
        loc = f'<loc>{SITE}{p}</loc>'
        if loc not in x:
            x = x.replace('</urlset>', f'<url>{loc}<lastmod>{today}</lastmod><priority>0.8</priority></url></urlset>')
    sm.write_text(x, encoding='utf-8')


REDIRECTS = {
    # Nov 2026: service pages moved out of /services/ (the folder Google refused to crawl for 4 weeks).
    '/services/': '/digital-marketing-services/',
    '/services/social-media-management/': '/social-media-marketing-agency/',
    '/services/meta-ads/': '/meta-ads-agency/',
    '/services/video-production/': '/video-production-company/',
    '/services/branding-identity/': '/branding-agency/',
    '/services/food-photography/': '/food-photography/',
    '/services/product-photography/': '/product-photography/',
    '/services/influencer-marketing/': '/influencer-marketing-agency/',
    '/services/website-design/': '/website-design-agency/',
    '/services/branding-agency-multan/': '/branding-agency/',
    '/services/video-production-multan/': '/video-production-company/',
    '/services/meta-ads-agency-pakistan/': '/meta-ads-agency/',
    '/services/social-media-management-pakistan/': '/social-media-marketing-agency/',
    '/services/website-design-pakistan/': '/website-design-agency/',
    '/checklist/': '/playbooks/meta-ads-checklist/',
}


def write_redirects():
    """GitHub Pages has no server redirects, so old URLs get a tiny page that points to the new one."""
    for old, new in REDIRECTS.items():
        out = ROOT / old.strip('/') / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Page moved | Digital Lineup</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><link rel="canonical" href="{SITE}{new}"><meta http-equiv="refresh" content="0; url={new}"></head><body><p>This page has moved to <a href="{new}">{SITE}{new}</a>.</p></body></html>
''', encoding='utf-8')


def drop_from_sitemap():
    sm = ROOT / 'sitemap.xml'
    if not sm.exists():
        return
    x = sm.read_text(encoding='utf-8')
    for old in REDIRECTS:
        x = re.sub(r'<url><loc>' + re.escape(SITE + old) + r'</loc>.*?</url>', '', x)
    sm.write_text(x, encoding='utf-8')


if __name__ == '__main__':
    public = []
    for f in sorted(SRC.glob('*.html')):
        path = build_one(f)
        print('built', path)
        meta = json.loads(re.match(r'\s*<!--(.*?)-->', f.read_text(encoding='utf-8'), re.S).group(1))
        if not meta.get('noindex'):
            public.append(path)
    add_to_sitemap(public)
    write_redirects()
    drop_from_sitemap()
