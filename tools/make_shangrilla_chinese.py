"""Build work/shangrilla-chinese.html from the Shangrilla Gardens page shell.
December 2026 campaign first, then November 2026. Run from repo root."""
import json, re, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
shell = (ROOT / 'work/shangrilla-gardens.html').read_text()
URL = 'https://digitallineup.com/work/shangrilla-chinese.html'
TITLE = 'Shangrilla Chinese: Restaurant Food Photography &amp; Social Media | Digital Lineup'
DESC = ('Food photography, menu posters, reels and monthly social media management for Shangrilla Chinese '
        'restaurant in Multan. December winter campaign and November menu launch by Digital Lineup.')

ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
         'stroke-linejoin="round"><path d="M7 17L17 7M9 7h8v8"/></svg>')
PLAY = '<svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg>'

n = [0]


def img(i, alt):
    k = n[0]; n[0] += 1
    b = f'/work/assets/img/schinese-{i:02d}'
    a = html.escape(alt)
    return (f'<button type="button" class="cell" data-lb="{k}"><img src="{b}-960.webp" alt="{a}" loading="lazy" '
            f'width="1200" height="1500" srcset="{b}-320.webp 320w, {b}-640.webp 640w, {b}-960.webp 960w, '
            f'{b}-1200.webp 1200w" sizes="(max-width: 600px) 76vw, (max-width: 980px) 42vw, 300px" decoding="async"></button>')


def film(name, cap):
    m = f'/media/shangrilla-chinese-{name}'
    return (f'<figure class="film"><div class="fv" data-player><video src="{m}.mp4" poster="{m}.poster-608.webp" '
            f'muted loop playsinline preload="none"></video><button type="button" class="pb" aria-label="Play {html.escape(cap)} with sound">'
            f'{PLAY}</button></div><figcaption>{html.escape(cap)}</figcaption></figure>')


def rail(label, count, items):
    return (f'<div class="set"><div class="seth"><h3>{label}<small>{count}</small></h3>'
            f'<div class="ra"><button type="button" data-rp aria-label="Scroll back">&larr;</button>'
            f'<button type="button" data-rn aria-label="Scroll forward">&rarr;</button></div></div>'
            f'<div class="rl" data-rail>{"".join(items)}</div></div>')


def month(mid, eyebrow, h2, lead, films, sets):
    return (f'<section class="blk mon" id="{mid}"><div class="wrap"><div class="mh"><span class="eyebrow">{eyebrow}</span>'
            f'<h2>{h2}</h2><p>{lead}</p></div>'
            f'<div class="set"><div class="seth"><h3>Reels and films<small>{len(films)} films</small></h3></div>'
            f'<div class="films f5">{"".join(films)}</div></div>{"".join(sets)}</div></section>')


dec = month(
    'december', 'December 2026 &middot; Latest campaign',
    'December just got hotter: the winter menu campaign',
    'Soups, sizzling fish and a new look for cold nights. Shot, designed and edited by our team for the feed, stories and ads.',
    [film('menu', 'Menu reveal reel'), film('soups', 'Winter soups film'), film('fish-pepper', 'Fish with black pepper sizzle'),
     film('listener', 'Yaps and listens concept reel'), film('waiter', 'Waiter service concept reel')],
    [rail('Winter Favourites carousel', '6 slides', [
        img(1, 'Winter Favourites carousel cover, Shangrilla Chinese soups'),
        img(2, 'Szechuan soup food photography'),
        img(3, 'Chicken mushroom and vegetable soup'),
        img(4, 'Fish with garlic sauce on a sizzling plate'),
        img(5, 'Prawns with black pepper and chillies'),
        img(6, 'Chicken with mushrooms and vegetables')]),
     rail('Campaign posts', '5 posts', [
        img(7, 'December just got hotter campaign post'),
        img(8, 'Fish with garlic sauce poster'),
        img(9, 'Chilli dry chicken tag-a-friend post'),
        img(10, 'The December case file: pick your suspect'),
        img(11, 'A table worth gathering for, winter poster')])])

nov = month(
    'november', 'November 2026',
    'A season of flavours: the menu launch',
    'A chef film, a magnifying-glass carousel and a full set of menu posters, all from one shoot on the red-and-wood set.',
    [film('chef', 'Chef film: 30+ years in the kitchen'), film('making', 'In the wok: making film'),
     film('dishes', 'All dishes reel'), film('past-present-future', 'Past, present, future concept'),
     film('menu-flatlay', 'Menu flat-lay reel')],
    [rail('&ldquo;Wait&hellip; what are those?&rdquo; glass carousel', '5 slides', [
        img(12, 'Wait, what are those? carousel cover'),
        img(13, 'Magnifying glass over the Shangrilla Chinese menu'),
        img(14, 'Finger fish and fries under the lens'),
        img(15, 'Shangrilla special soup under the lens'),
        img(16, 'Chicken with almonds under the lens')]),
     rail('Menu posters', '9 posts', [
        img(17, 'Chicken with almonds menu poster'),
        img(18, 'Chicken chowmein poster with chopsticks'),
        img(19, 'Chowmein close-up food photography'),
        img(20, 'Finger fish and chips poster'),
        img(21, 'Masala rice poster'),
        img(22, 'Exotic mushroom soup poster'),
        img(23, 'Shangrilla special soup poster'),
        img(24, 'A season of flavours three-dish poster'),
        img(25, 'Restaurant menu poster with full spread')])])

hero = f'''<section class="chero"><div class="wrap">
  <a class="back" href="./">&larr; All work</a>
  <div class="cg">
    <div class="ct">
      <span class="eyebrow">F&amp;B &middot; Chinese restaurant &middot; Multan</span>
      <h1>Shangrilla Chinese</h1>
      <p class="lead">Chinese restaurant in Multan. We run its social media month by month: food photography, menu posters, carousels and reels, all shot and designed in-house. December&rsquo;s winter campaign first, then November&rsquo;s menu launch.</p>
      <div class="serv"><span>Food photography</span><span>Social media management</span><span>Menu posters</span><span>Reels &amp; food films</span><span>Carousels</span></div>
    </div>
    <div class="cm"><img fetchpriority="high" src="/work/assets/img/schinese-01-960.webp" alt="Shangrilla Chinese Winter Favourites soups" srcset="/work/assets/img/schinese-01-320.webp 320w, /work/assets/img/schinese-01-640.webp 640w, /work/assets/img/schinese-01-960.webp 960w, /work/assets/img/schinese-01-1200.webp 1200w" sizes="(max-width: 760px) 60vw, 33vw" width="1200" height="1500" decoding="async"></div>
  </div>
  <div class="stats"><div class="st"><b>25</b><span>designs and photos on this page</span></div><div class="st"><b>10</b><span>reels and food films</span></div><div class="st"><b>2</b><span>monthly campaigns, Nov and Dec 2026</span></div></div>
  <nav class="jump" aria-label="Jump to month"><a href="#december">December 2026</a><a href="#november">November 2026</a></nav>
</div></section>'''

story = '''<section class="blk story"><div class="wrap"><div class="bh"><span class="eyebrow">The project</span><h2>Food photography and social media for a Chinese restaurant</h2></div><div class="st"><h3>The brief</h3><p>Shangrilla Chinese is the Chinese restaurant of the Shangrilla group in Multan. It needed a feed that looks as good as the food tastes, with new content every month that brings people to the table.</p><h3>What we made</h3><p>Two monthly campaigns on this page. November launched the menu with a chef film, a magnifying-glass carousel and nine menu posters. December turned to winter with soups, sizzling fish, a six-slide carousel, campaign posts and five reels.</p><h3>Why it works</h3><p>Every frame is real food from their kitchen, shot by our crew on one consistent set. The same shoot feeds the menu, posts, stories, reels and ads, so the restaurant gets a full month of content from one day of production.</p></div></div></section>'''

nxt = f'''<section class="next"><div class="wrap"><a href="shangrilla-gardens.html" class="nx"><span class="eyebrow">Next client</span><b>Shangrilla Gardens</b><img src="/work/assets/img/garden-18-960.webp" alt="" srcset="/work/assets/img/garden-18-320.webp 320w, /work/assets/img/garden-18-640.webp 640w, /work/assets/img/garden-18-960.webp 960w" sizes="200px" width="1200" height="1500" decoding="async" loading="lazy"><span class="go">{ARROW}</span></a></div></section>'''

css = '''<style id="sc-css">
.jump{display:flex;gap:8px;flex-wrap:wrap;margin-top:22px}.jump a{font-size:14px;font-weight:600;text-decoration:none;padding:10px 16px;border-radius:999px;border:1.5px solid var(--line)}.jump a:hover{border-color:var(--ink)}
.mon{border-top:1px solid var(--line)}.mh{max-width:760px;margin-bottom:clamp(24px,3vw,40px)}.mh h2{font-size:clamp(30px,4.2vw,58px);margin-top:14px}.mh p{color:var(--ink-2);font-size:clamp(16px,1.3vw,19px);margin-top:14px;max-width:56ch}
.set{margin-top:clamp(26px,3.4vw,44px)}.set:first-of-type{margin-top:0}
.seth{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;margin-bottom:14px}
.seth h3{font-size:clamp(18px,1.6vw,22px);letter-spacing:-.02em}.seth small{display:inline-block;margin-left:10px;font-size:13px;font-weight:600;color:var(--muted);letter-spacing:0}
.ra{display:flex;gap:8px;flex:none}.ra button{width:42px;height:42px;border-radius:50%;border:1.5px solid var(--line);background:#fff;cursor:pointer;font-size:18px;line-height:1;display:grid;place-items:center;transition:background .25s,border-color .25s}.ra button:hover{border-color:var(--ink)}.ra button:disabled{opacity:.35;cursor:default}
.rl{display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 42px)/4);gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch;overscroll-behavior-x:contain}
.rl::-webkit-scrollbar{display:none}
.rl .cell{margin:0;aspect-ratio:4/5;scroll-snap-align:start}
.films.f5{grid-template-columns:repeat(5,minmax(0,1fr))}
@media(max-width:980px){.rl{grid-auto-columns:42%}.films.f5{display:grid;grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:38%;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}.films.f5::-webkit-scrollbar{display:none}.films.f5 .film{scroll-snap-align:start}}
@media(max-width:600px){.seth small{display:block;margin:4px 0 0}.rl,.films.f5{margin-inline:calc(-1*clamp(20px,3vw,40px));padding-inline:clamp(20px,3vw,40px);scroll-padding-inline:clamp(20px,3vw,40px)}.rl{grid-auto-columns:76%;gap:10px}.films.f5{grid-auto-columns:62%;gap:10px}.ra button{width:38px;height:38px}}
</style>'''

rail_js = '''<script>(function(){[].forEach.call(document.querySelectorAll('[data-rail]'),function(r){var s=r.parentNode,p=s.querySelector('[data-rp]'),n=s.querySelector('[data-rn]');if(!p)return;
function st(){var m=r.scrollWidth-r.clientWidth;p.disabled=r.scrollLeft<=2;n.disabled=r.scrollLeft>=m-2;}
function go(d){var c=r.querySelector('.cell');var w=c?c.getBoundingClientRect().width+14:r.clientWidth*.8;r.scrollBy({left:d*w,behavior:'smooth'});}
p.addEventListener('click',function(){go(-1)});n.addEventListener('click',function(){go(1)});r.addEventListener('scroll',st,{passive:true});addEventListener('resize',st);st();});})();</script>'''

i = shell.find('<main id="top">'); j = shell.find('</main>')
head, tail = shell[:i], shell[j:]

# head: title, meta, canonical, og, JSON-LD
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, flags=re.S)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + DESC, head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + DESC, head)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + TITLE, head)
head = head.replace('https://digitallineup.com/work/shangrilla-gardens.html', URL)
head = re.sub(r'(<meta property="og:image" content=")[^"]*', r'\g<1>https://digitallineup.com/work/assets/img/schinese-01.jpg', head)
crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://digitallineup.com/"},
    {"@type": "ListItem", "position": 2, "name": "Work", "item": "https://digitallineup.com/work/"},
    {"@type": "ListItem", "position": 3, "name": "Shangrilla Chinese", "item": URL}]}
vids = [("menu", "Menu reveal reel"), ("soups", "Winter soups film"), ("fish-pepper", "Fish with black pepper sizzle"),
        ("listener", "Yaps and listens concept reel"), ("waiter", "Waiter service concept reel"), ("chef", "Chef film"),
        ("making", "In the wok making film"), ("dishes", "All dishes reel"), ("past-present-future", "Past, present, future concept"),
        ("menu-flatlay", "Menu flat-lay reel")]
cw = {"@context": "https://schema.org", "@type": "CreativeWork", "name": "Shangrilla Chinese case study",
      "url": URL, "description": html.unescape(DESC), "creator": {"@id": "https://digitallineup.com/#org"},
      "keywords": "restaurant food photography, social media management for restaurants, Chinese restaurant marketing Multan, menu posters, food reels",
      "image": "https://digitallineup.com/work/assets/img/schinese-01.jpg",
      "video": [{"@type": "VideoObject", "name": f"Shangrilla Chinese: {t}", "description": f"{t} for Shangrilla Chinese by Digital Lineup.",
                 "thumbnailUrl": f"https://digitallineup.com/media/shangrilla-chinese-{k}.poster.jpg",
                 "contentUrl": f"https://digitallineup.com/media/shangrilla-chinese-{k}.mp4",
                 "uploadDate": "2026-12-01" if idx < 5 else "2026-11-01"} for idx, (k, t) in enumerate(vids)]}
lds = list(re.finditer(r'<script type="application/ld\+json">.*?</script>', head, flags=re.S))
assert len(lds) >= 2, len(lds)
new_ld = (f'<script type="application/ld+json">{json.dumps(crumb)}</script>'
          f'<script type="application/ld+json">{json.dumps(cw)}</script>')
head = head[:lds[0].start()] + new_ld + ''.join('' for _ in lds[2:]) + head[lds[-1].end():] if len(lds) == 2 else \
    head[:lds[0].start()] + new_ld + head[lds[1].end():]
head = head.replace('</head>', css + '</head>', 1)
assert 'sc-css' in head

main = '<main id="top">\n' + hero + '\n' + dec + '\n' + nov + '\n' + story + '\n' + nxt + '\n'
tail = tail.replace('</body>', rail_js + '</body>', 1)
out = head + main + tail
assert '—' not in out
(ROOT / 'work/shangrilla-chinese.html').write_text(out)
print('cells', n[0], 'bytes', len(out))
