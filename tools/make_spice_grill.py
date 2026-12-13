"""Build work/spice-and-grill.html: brand identity plus the food photography, menu, reels and
social media campaigns. Uses the Shangrilla Gardens page as the shell. Run from repo root."""
import json, re, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
shell = (ROOT / 'work/shangrilla-gardens.html').read_text()
URL = 'https://digitallineup.com/work/spice-and-grill.html'
TITLE = 'Spice &amp; Grill: Restaurant Branding, Food Photography &amp; Social Media | Digital Lineup'
DESC = ('Brand identity, menu design, food photography, reels and social media campaigns for Spice &amp; Grill, '
        'a desi restaurant in DHA Multan. Breakfast launch, family platters and scroll-stopping menu posts by Digital Lineup.')
ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
         'stroke-linejoin="round"><path d="M7 17L17 7M9 7h8v8"/></svg>')
PLAY = '<svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg>'
n = [0]


def srcset(b):
    return f'{b}-320.webp 320w, {b}-640.webp 640w, {b}-960.webp 960w, {b}-1200.webp 1200w'


def img(i, alt):
    k = n[0]; n[0] += 1
    b = f'/work/assets/img/spicegrill-{i:02d}'
    return (f'<button type="button" class="cell" data-lb="{k}"><img src="{b}-960.webp" alt="{html.escape(alt)}" loading="lazy" '
            f'width="1200" height="1500" srcset="{srcset(b)}" sizes="(max-width: 600px) 76vw, (max-width: 980px) 42vw, 300px" decoding="async"></button>')


def menu_page(k, alt):
    i = n[0]; n[0] += 1
    b = f'/work/assets/img/spicegrill-menu-{k}'
    return (f'<button type="button" class="cell mp" data-lb="{i}"><img src="{b}-960.webp" alt="{html.escape(alt)}" loading="lazy" '
            f'width="1200" height="1553" srcset="{srcset(b)}" sizes="(max-width: 760px) 100vw, 50vw" decoding="async"></button>')


def film(src, poster, cap):
    return (f'<figure class="film"><div class="fv" data-player><video src="{src}" poster="{poster}" muted loop playsinline preload="none"></video>'
            f'<button type="button" class="pb" aria-label="Play {html.escape(cap)} with sound">{PLAY}</button></div>'
            f'<figcaption>{html.escape(cap)}</figcaption></figure>')


def rail(label, count, items, note=''):
    nt = f'<p class="note">{note}</p>' if note else ''
    return (f'<div class="set"><div class="seth"><div><h3>{label}<small>{count}</small></h3>{nt}</div>'
            f'<div class="ra"><button type="button" data-rp aria-label="Scroll back">&larr;</button>'
            f'<button type="button" data-rn aria-label="Scroll forward">&rarr;</button></div></div>'
            f'<div class="rl" data-rail>{"".join(items)}</div></div>')


def section(sid, eyebrow, h2, lead, body):
    return (f'<section class="blk mon" id="{sid}"><div class="wrap"><div class="mh"><span class="eyebrow">{eyebrow}</span>'
            f'<h2>{h2}</h2><p>{lead}</p></div>{body}</div></section>')


posts = section('menu-posts', 'Social media &middot; Menu posts', 'Copy that talks like Multan',
    'Every dish gets a line people repeat at the table. Shot on the olive-and-wood set, written in the way customers actually talk.',
    rail('Menu posts', '7 posts', [
        img(1, 'Karachi biryani poster: Karachi ki biryani naseeb mein nahi'),
        img(2, 'Chicken qorma poster: Na lifafa, na rishtedar'),
        img(3, 'Daal chawal poster: Bachpan mein daal chawal dekh ke rote the'),
        img(4, 'Seekh kabab close-up: Kabab mein haddi?'),
        img(5, 'Grilled fish poster: Thandi shaam, machli ke naam'),
        img(6, 'Hot and sour soup poster for winter'),
        img(7, 'Chicken achari handi poster')]))

breakfast = section('breakfast', 'Campaign &middot; Breakfast launch', 'Nashta E Khaas: launching breakfast',
    'A family conversation told one dish at a time, from nihari to halwa puri. Launch posts, a six-slide carousel and a chai or lassi engagement post.',
    rail('Nashta E Khaas campaign', '9 posts', [
        img(8, 'Nashta E Khaas by Spice and Grill launch poster'),
        img(9, 'Aa jao, nashta lag gaya hai breakfast spread'),
        img(10, 'Breakfast carousel: Wife says the chanay will finish'),
        img(11, 'Breakfast carousel: Nihari, paise baad mein'),
        img(12, 'Breakfast carousel: Baba, aaj halwa'),
        img(13, 'Breakfast carousel: Puri garam honi chahiye'),
        img(14, 'Breakfast carousel: Paratha, par ghar jaisa'),
        img(15, 'Breakfast carousel: Sab ki farmaish, ek address'),
        img(16, 'Chai or lassi comment-to-vote post')],
        'Carousel: swipe the family, one craving per slide.'))

platters = section('platters', 'Photography &middot; Platters &amp; grill', 'Family platters and the tawa piece',
    'Big-table photography built for sharing posts and ads: the Family Signature Platter, its close-ups, and a seamless two-slide tawa carousel.',
    rail('Family Platter campaign', '6 posts', [
        img(17, 'Family platter: Kahin udaas dikh jaon'),
        img(18, 'Toh Spice and Grill ka Family Platter khilany ly jana'),
        img(19, 'Family Signature Platter carousel cover'),
        img(20, 'Family platter close-up with kababs'),
        img(21, 'Family platter close-up with grilled chicken'),
        img(22, 'Tawa piece close-up with green chillies')]) +
    rail('Opening &amp; signature posts', '5 posts', [
        img(23, 'Spice and Grill restaurant exterior at night'),
        img(24, 'Tawa Piece seamless carousel, slide 1'),
        img(25, 'Tawa Piece seamless carousel, slide 2'),
        img(26, 'Family signature platter with naan'),
        img(27, 'Sweet crumbs dessert cups')],
        'Slides 2 and 3 are one seamless tawa carousel.'))

films = section('films', 'Videography &middot; Reels', 'Reels from the kitchen',
    'Fire, the tandoor and the handi reveal: short vertical films for Instagram, TikTok and ads, plus the reel that revealed the mark.',
    '<div class="films f4">' + ''.join([
        film('/media/spice-grill-making.mp4', '/media/spice-grill-making.poster-608.webp', 'Kitchen fire: making film'),
        film('/media/spice-grill-handi.mp4', '/media/spice-grill-handi.poster-608.webp', 'Chicken achari handi reveal'),
        film('/media/spice-grill-concept.mp4', '/media/spice-grill-concept.poster-608.webp', 'Biryani to rice concept reel'),
        film('../media/spice-grill.mp4', '/media/spice-grill.poster-608.webp', 'Brand mark reel')]) + '</div>')

brand = section('brand', 'Brand identity &middot; Menu design', 'The identity and the menu',
    'A flame mark, an olive and cream palette, and a menu system that sells the signature platters first. Scroll the full brand book below.',
    '<div class="set"><div class="seth"><h3>Menu design<small>2 pages</small></h3></div><div class="mpg">'
    + menu_page(1, 'Spice and Grill menu: breakfast, lunch and dinner') + menu_page(2, 'Spice and Grill menu: signature platters, soups and drinks')
    + '</div></div><div class="set"><div class="seth"><h3>Brand book<small>Scroll inside</small></h3></div>'
      '<div class="book"><div class="bs" data-book><img src="/img/bk-spice-960.webp" alt="Spice and Grill brand book" loading="lazy" srcset="/img/bk-spice-320.webp 320w, /img/bk-spice-640.webp 640w, /img/bk-spice-960.webp 960w, /img/bk-spice-1080.webp 1080w" sizes="(max-width: 760px) 100vw, 760px" width="1080" height="7541" decoding="async"></div><span class="hint">Scroll inside</span></div></div>')

hero = '''<section class="chero"><div class="wrap">
  <a class="back" href="./">&larr; All work</a>
  <div class="cg">
    <div class="ct">
      <span class="eyebrow">F&amp;B &middot; Desi restaurant &middot; DHA Multan</span>
      <h1>Spice &amp; Grill</h1>
      <p class="lead">A desi restaurant in DHA Multan, built by us from the first sketch. We made the brand and the menu, then shoot the food, film the reels and run the feed with copy people quote back at the counter.</p>
      <div class="serv"><span>Brand identity</span><span>Menu design</span><span>Food photography</span><span>Reels</span><span>Social media management</span></div>
    </div>
    <div class="cm"><img fetchpriority="high" src="/work/assets/img/spicegrill-08-960.webp" alt="Nashta E Khaas by Spice and Grill breakfast poster" srcset="''' + srcset('/work/assets/img/spicegrill-08') + '''" sizes="(max-width: 760px) 60vw, 33vw" width="1200" height="1500" decoding="async"></div>
  </div>
  <div class="stats"><div class="st"><b>29</b><span>posts, carousels and menu pages on this page</span></div><div class="st"><b>4</b><span>reels and brand films</span></div><div class="st"><b>1</b><span>brand book, cover to cover</span></div></div>
  <nav class="jump" aria-label="Jump to section"><a href="#menu-posts">Menu posts</a><a href="#breakfast">Breakfast launch</a><a href="#platters">Platters</a><a href="#films">Reels</a><a href="#brand">Brand &amp; menu</a></nav>
</div></section>'''

story = '''<section class="blk story"><div class="wrap"><div class="bh"><span class="eyebrow">The project</span><h2>Branding, food photography and social media for a desi restaurant</h2></div><div class="st"><h3>The brief</h3><p>Spice &amp; Grill opened in Ritz Arcade, DHA Multan, and needed everything: a name people remember, a menu that sells, and a feed that fills tables from day one.</p><h3>What we made</h3><p>The identity and brand book, the printed menu, a breakfast launch campaign, family platter and tawa campaigns, menu posts for every signature dish, and kitchen reels. All shot on one olive-and-wood set so the feed reads as one brand.</p><h3>Why it works</h3><p>The copy does the selling. Lines like &ldquo;Na lifafa, na rishtedar&rdquo; and &ldquo;Kabab mein haddi?&rdquo; are written the way Multan talks, so people tag friends and repeat them. The photography makes the plate the hero, and the same shoot feeds posts, carousels, stories and ads.</p></div></div></section>'''

nxt = f'''<section class="next"><div class="wrap"><a href="hamid-enterprises.html" class="nx"><span class="eyebrow">Next client</span><b>Hamid Enterprises</b><img src="/work/assets/img/hamid-01-960.webp" alt="" srcset="/work/assets/img/hamid-01-320.webp 320w, /work/assets/img/hamid-01-640.webp 640w, /work/assets/img/hamid-01-960.webp 960w" sizes="200px" width="1080" height="1350" decoding="async" loading="lazy"><span class="go">{ARROW}</span></a></div></section>'''

CSS_JS = (ROOT / 'tools/_case_rail.txt').read_text()
ns = {}
exec(CSS_JS, ns)
css = ns['css'].replace('</style>', '.seth .note{font-size:13px;color:var(--muted);margin-top:4px}'
    '.films.f4{grid-template-columns:repeat(4,minmax(0,1fr))}'
    '.mpg{display:grid;grid-template-columns:1fr 1fr;gap:14px}.mpg .cell{margin:0;aspect-ratio:1200/1553}'
    '@media(max-width:980px){.films.f4{display:grid;grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:38%;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}.films.f4::-webkit-scrollbar{display:none}.films.f4 .film{scroll-snap-align:start}}'
    '@media(max-width:600px){.films.f4{grid-auto-columns:62%;gap:10px;margin-inline:calc(-1*clamp(20px,3vw,40px));padding-inline:clamp(20px,3vw,40px)}.mpg{grid-template-columns:1fr;gap:10px}}'
    '</style>').replace('id="sc-css"', 'id="case-css"')
rail_js = ns['rail_js']

i = shell.find('<main id="top">'); j = shell.find('</main>')
head, tail = shell[:i], shell[j:]
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, flags=re.S)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + DESC, head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + DESC, head)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + TITLE, head)
head = head.replace('https://digitallineup.com/work/shangrilla-gardens.html', URL)
head = re.sub(r'(<meta property="og:image" content=")[^"]*', r'\g<1>https://digitallineup.com/work/assets/img/spicegrill-08.jpg', head)
crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://digitallineup.com/"},
    {"@type": "ListItem", "position": 2, "name": "Work", "item": "https://digitallineup.com/work/"},
    {"@type": "ListItem", "position": 3, "name": "Spice & Grill", "item": URL}]}
vids = [('spice-grill-making', 'Kitchen fire making film'), ('spice-grill-handi', 'Chicken achari handi reveal'),
        ('spice-grill-concept', 'Biryani to rice concept reel'), ('spice-grill', 'Brand mark reel')]
cw = {"@context": "https://schema.org", "@type": "CreativeWork", "name": "Spice & Grill case study", "url": URL,
      "description": html.unescape(DESC), "creator": {"@id": "https://digitallineup.com/#org"},
      "keywords": "restaurant branding, menu design, restaurant food photography, social media management for restaurants, restaurant marketing Multan, food reels",
      "image": "https://digitallineup.com/work/assets/img/spicegrill-08.jpg",
      "video": [{"@type": "VideoObject", "name": f"Spice & Grill: {t}", "description": f"{t} for Spice & Grill by Digital Lineup.",
                 "thumbnailUrl": f"https://digitallineup.com/media/{k}.poster.jpg", "contentUrl": f"https://digitallineup.com/media/{k}.mp4",
                 "uploadDate": "2026-12-01"} for k, t in vids]}
lds = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', head, flags=re.S))
assert len(lds) == 2
head = head[:lds[0].start()] + f'<script type="application/ld+json">{json.dumps(crumb)}</script><script type="application/ld+json">{json.dumps(cw)}</script>' + head[lds[1].end():]
head = head.replace('</head>', css + '</head>', 1)
main = '<main id="top">\n' + '\n'.join([hero, posts, breakfast, platters, films, brand, story, nxt]) + '\n'
out = head + main + tail.replace('</body>', rail_js + '</body>', 1)
assert '—' not in out
(ROOT / 'work/spice-and-grill.html').write_text(out)
print('cells', n[0], len(out))
