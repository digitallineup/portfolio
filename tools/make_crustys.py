"""Build work/crustys.html: Crusty's deals, anniversary campaign, menu posters, reels and ad results.
Uses the Shangrilla Gardens page as the shell. Run from repo root."""
import json, re, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
shell = (ROOT / 'work/shangrilla-gardens.html').read_text()
URL = 'https://digitallineup.com/work/crustys.html'
TITLE = 'Crusty&rsquo;s: Fast Food Deals, Food Photography, Reels &amp; Meta Ads | Digital Lineup'
DESC = ('Deals, pricing, posters, food photography, reels and Meta ads for Crusty&rsquo;s, a pizza and burger brand in Multan. '
        '763 order chats from ads in Nov and Dec 2026, all from real shoots by Digital Lineup.')
ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
         'stroke-linejoin="round"><path d="M7 17L17 7M9 7h8v8"/></svg>')
PLAY = '<svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg>'
n = [0]


W = {i: (1200 if i <= 10 else 1080) for i in range(1, 18)}


def srcset(b, w=1200):
    return f'{b}-320.webp 320w, {b}-640.webp 640w, {b}-960.webp 960w, {b}-{w}.webp {w}w'


def img(i, alt):
    k = n[0]; n[0] += 1
    b = f'/work/assets/img/crustys-{i:02d}'; w = W[i]
    return (f'<button type="button" class="cell" data-lb="{k}"><img src="{b}-960.webp" alt="{html.escape(alt)}" loading="lazy" '
            f'width="{w}" height="{int(w*1.25)}" srcset="{srcset(b, w)}" sizes="(max-width: 600px) 76vw, (max-width: 980px) 42vw, 300px" decoding="async"></button>')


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



deals = section('deals', 'Deals &middot; Priced and designed by us', 'December deals, built from the menu up',
    'We did not just design these. Our team put the deals together and set the prices, then shot every item for real on a clean white set that makes the food the only colour on the page.',
    rail('December deals', '6 posts', [
        img(1, 'Deep Solo deal: 1 deep dish large and 1 litre drink, Rs 1599'),
        img(2, 'Deep Twins deal: 2 deep dish large, Rs 2799'),
        img(3, 'Pan Duo deal: 2 pan pizzas, Rs 1699'),
        img(4, 'Crunch Solo deal: zinger, broast, fries and drink, Rs 599'),
        img(5, 'Crunch Duo deal: 2 zingers, 2 broast, fries and drinks, Rs 1199'),
        img(6, 'Crunch Squad deal: 4 zingers, 4 broast, 4 fries and a 1.5 litre drink, Rs 1999')],
        'Deal structure and pricing by Digital Lineup.'))

anniv = section('anniversary', 'Campaign &middot; One year of Crusty&rsquo;s', 'The first anniversary: 30% off and all you can eat',
    'A full campaign for the brand&rsquo;s first birthday: the reveal, the 30% offer, free home delivery and an all-you-can-eat pizza night at Rs 699.',
    rail('Anniversary campaign', '6 posts', [
        img(7, 'One year anniversary celebration poster'),
        img(8, '30% discount on the entire menu, one year'),
        img(9, '30% off pizza, free home delivery'),
        img(10, 'Free home delivery rider at night, 30% off'),
        img(11, 'All you can eat pizza, Rs 699'),
        img(12, 'All you can eat, first anniversary discount')]))

menu = section('menu', 'Photography &middot; Menu posters', 'Red, loud and made to sell',
    'Hero posters for the burgers, pizza and fish range. Every product is a real shoot in Crusty&rsquo;s kitchen, styled and lit by our crew.',
    rail('Menu posters', '5 posts', [
        img(13, 'Your hunger&rsquo;s worst nightmare: burger deal, Rs 999'),
        img(14, 'Crunchin&rsquo; crazy zinger burger, Rs 349'),
        img(15, 'Large extreme pizza with drink, Rs 1800'),
        img(16, 'Fish box: fish burger, strips, sauce and drink, Rs 1199'),
        img(17, 'Fish strips, 8 pieces, Rs 1199')]))

films = section('films', 'Videography &middot; Reels', 'Shot in the kitchen, cut for the feed',
    'Cheese pulls, the deep dish going into the box, the peri peri pizza made from scratch. Real kitchen footage, cut into reels that run as ads.',
    '<div class="films f4">' + ''.join([
        film('/media/crustys-burger.mp4', '/media/crustys-burger.poster-608.webp', 'Burger build reel'),
        film('/media/crustys-falling-pizza.mp4', '/media/crustys-falling-pizza.poster-608.webp', 'Pari pari pizza concept'),
        film('/media/crustys-pizza-box.mp4', '/media/crustys-pizza-box.poster-608.webp', 'Deep dish box concept'),
        film('/media/crustys-peri-peri.mp4', '/media/crustys-peri-peri.poster-608.webp', 'Peri peri pizza reel')]) + '</div>'
    '<div class="set"><div class="seth"><h3>Deep dish film<small>Landscape</small></h3></div><div class="films"><figure class="film land wide"><div class="fv" data-player>'
    '<video src="/media/crustys-deep-dish.mp4" poster="/media/crustys-deep-dish.poster-960.webp" muted loop playsinline preload="none"></video>'
    '<button type="button" class="pb" aria-label="Play deep dish film with sound">' + PLAY + '</button></div><figcaption>Deep dish tikka pizza, from dough to box</figcaption></figure></div></div>')

ads = section('results', 'Meta ads &middot; Nov to Dec 2026', 'The posters brought the orders',
    'These creatives ran as Facebook and Instagram ads straight into WhatsApp and Messenger. The kitchen is now busy with orders.',
    '<div class="res"><div><b>763</b><span>order chats on WhatsApp and Messenger</span></div><div><b>Rs 26</b><span>average cost per order chat</span></div>'
    '<div><b>Rs 13</b><span>per chat on the creator video, 4.68% CTR</span></div><div><b>3,098</b><span>Instagram profile visits at Rs 1.91, 5.00% CTR</span></div></div>'
    '<p class="rn">Read from Meta Ads Manager on 14 December 2026. <a href="/meta-ads-agency/#latest">See the full campaign breakdown</a>.</p>')

hero = """<section class="chero"><div class="wrap">
  <a class="back" href="./">&larr; All work</a>
  <div class="cg">
    <div class="ct">
      <span class="eyebrow">F&amp;B &middot; Pizza &amp; burgers &middot; Multan</span>
      <h1>Crusty&rsquo;s</h1>
      <p class="lead">A pizza and burger brand in Multan. We build the deals and set the prices, shoot every item for real, design the posters, film the reels and run the ads that fill the order line.</p>
      <div class="serv"><span>Deals &amp; pricing</span><span>Food photography</span><span>Reels</span><span>Social media management</span><span>Meta ads</span></div>
    </div>
    <div class="cm"><img fetchpriority="high" src="/work/assets/img/crustys-11-960.webp" alt="Crusty's all you can eat pizza poster" srcset=\"""" + srcset('/work/assets/img/crustys-11', 1080) + """\" sizes="(max-width: 760px) 60vw, 33vw" width="1080" height="1350" decoding="async"></div>
  </div>
  <div class="stats"><div class="st"><b>17</b><span>deal, campaign and menu posters</span></div><div class="st"><b>5</b><span>reels and kitchen films</span></div><div class="st"><b>763</b><span>order chats from ads in Nov and Dec</span></div></div>
  <nav class="jump" aria-label="Jump to section"><a href="#deals">December deals</a><a href="#anniversary">Anniversary</a><a href="#menu">Menu posters</a><a href="#films">Reels</a><a href="#results">Ad results</a></nav>
</div></section>"""

story = """<section class="blk story"><div class="wrap"><div class="bh"><span class="eyebrow">The project</span><h2>Deals, food photography and Meta ads for a fast food brand</h2></div><div class="st"><h3>The brief</h3><p>Crusty&rsquo;s sells pizza, burgers and fish in Multan, in a market full of the same red deal posters. It needed offers people actually order and creative that stands out in the feed.</p><h3>What we made</h3><p>The December deals, built and priced by our team. The first anniversary campaign with 30% off and an all-you-can-eat night. Red menu posters for the burger, pizza and fish range. Five reels from real kitchen shoots. Then the Meta ads that put it all in front of hungry people.</p><h3>Why it works</h3><p>A deal sells when the price feels right and the food looks real. Because we set the deal, shoot the food and run the ad, every poster is built to turn into a WhatsApp order, and the numbers show it: 763 order chats in two months.</p></div></div></section>"""

nxt = f"""<section class="next"><div class="wrap"><a href="shangrilla-chinese.html" class="nx"><span class="eyebrow">Next client</span><b>Shangrilla Chinese</b><img src="/work/assets/img/schinese-07-960.webp" alt="" srcset="/work/assets/img/schinese-07-320.webp 320w, /work/assets/img/schinese-07-640.webp 640w, /work/assets/img/schinese-07-960.webp 960w" sizes="200px" width="1200" height="1500" decoding="async" loading="lazy"><span class="go">{ARROW}</span></a></div></section>"""

CSS_JS = (ROOT / 'tools/_case_rail.txt').read_text()
ns = {}
exec(CSS_JS, ns)
css = ns['css'].replace('</style>', '.seth .note{font-size:13px;color:var(--muted);margin-top:4px}'
    '.films.f4{grid-template-columns:repeat(4,minmax(0,1fr))}'
    '.mpg{display:grid;grid-template-columns:1fr 1fr;gap:14px}.mpg .cell{margin:0;aspect-ratio:1200/1553}'
    '.film.wide{grid-column:1/-1;max-width:980px}.res{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.res div{border-radius:20px;padding:22px;background:var(--sand)}.res div:first-child{background:var(--green);color:var(--cream)}.res div:first-child span{color:rgba(251,246,239,.75)}.res b{display:block;font-size:clamp(30px,3.4vw,52px);letter-spacing:-.05em;line-height:1}.res span{display:block;margin-top:8px;font-size:14px;color:var(--ink-2)}.rn{margin-top:14px;font-size:13px;color:var(--muted)}.rn a{color:var(--ink)}@media(max-width:860px){.res{grid-template-columns:1fr 1fr}}'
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
head = re.sub(r'(<meta property="og:image" content=")[^"]*', r'\g<1>https://digitallineup.com/work/assets/img/crustys-11.jpg', head)
crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://digitallineup.com/"},
    {"@type": "ListItem", "position": 2, "name": "Work", "item": "https://digitallineup.com/work/"},
    {"@type": "ListItem", "position": 3, "name": "Crusty's", "item": URL}]}
vids = [('crustys-burger', 'Burger build reel'), ('crustys-falling-pizza', 'Pari pari pizza concept'), ('crustys-pizza-box', 'Deep dish box concept'), ('crustys-peri-peri', 'Peri peri pizza reel'), ('crustys-deep-dish', 'Deep dish tikka pizza film')]
cw = {"@context": "https://schema.org", "@type": "CreativeWork", "name": "Crusty's case study", "url": URL,
      "description": html.unescape(DESC), "creator": {"@id": "https://digitallineup.com/#org"},
      "keywords": "fast food marketing, restaurant deals design, food photography, food reels, Meta ads for restaurants, restaurant marketing Multan",
      "image": "https://digitallineup.com/work/assets/img/crustys-11.jpg",
      "video": [{"@type": "VideoObject", "name": f"Crusty's: {t}", "description": f"{t} for Crusty's by Digital Lineup.",
                 "thumbnailUrl": f"https://digitallineup.com/media/{k}.poster.jpg", "contentUrl": f"https://digitallineup.com/media/{k}.mp4",
                 "uploadDate": "2026-12-01"} for k, t in vids]}
lds = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', head, flags=re.S))
assert len(lds) == 2
head = head[:lds[0].start()] + f'<script type="application/ld+json">{json.dumps(crumb)}</script><script type="application/ld+json">{json.dumps(cw)}</script>' + head[lds[1].end():]
head = head.replace('</head>', css + '</head>', 1)
main = '<main id="top">\n' + '\n'.join([hero, deals, anniv, menu, films, ads, story, nxt]) + '\n'
out = head + main + tail.replace('</body>', rail_js + '</body>', 1)
assert '—' not in out
(ROOT / 'work/crustys.html').write_text(out)
print('cells', n[0], len(out))
