"""One-off builder for work/monexa.html, using work/capxa.html as the shell (header, footer, styles, lightbox).
Run from the repo root: python3 tools/make_monexa.py
"""
import json, re, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://digitallineup.com'
URL = SITE + '/work/monexa.html'
shell = (ROOT / 'work/capxa.html').read_text(encoding='utf-8')

TITLE = 'Monexa Brand Identity: Fintech SaaS Branding Case Study | Digital Lineup'
DESC = ('Brand identity design for Monexa, a loan management ERP: logo, cobalt colour system, '
        'Helvetica type, app icons, logo reel and launch campaign. A full fintech branding case study.')
LEAD = ('A lending ERP that has to win against paper registers and offline software. We built a brand identity '
        'that makes money feel exact: a two-ledger mark, a six-colour cobalt system, a Helvetica type scale, '
        'app icons, a logo reel and a launch campaign ready for Instagram, billboards and product screens.')


def srcset(name, widths):
    return ', '.join(f'/work/assets/img/{name}-{w}.webp {w}w' for w in widths)


KIT_ALT = [
    'Monexa logo mark in glowing cobalt glass with the tagline Money, exact',
    'Monexa primary logo lockup on light background',
    'Monexa primary logo lockup on dark background with the Money, exact pattern',
    'Monexa brand gradient from Void to Cobalt with the two-ledger symbol',
    'Monexa colour palette: Void, Ink, Midnight and Cobalt',
    'Monexa colour palette continued: Ice and White, leading into the Helvetica typography board',
    'Monexa typography system set in Helvetica: Light for headlines, Regular for body',
    'Monexa logo construction grid with clear space and app icon variants in dark glass, cobalt glass and frosted light',
    'Monexa brand positioning board: your loan book is still on registers and offline software',
    'Monexa product story board: cash, cheques and ledgers brought into one system',
    'Monexa dashboard presented on a large screen: every loan, accounted for',
    'Monexa dashboard on stage with recovery chart and disbursement data',
    'Monexa social media profile and launch post templates',
    'Monexa website hero: lending operations made exact for modern lenders',
    'Monexa social media post series: one system, nothing falls between, close the month calmly',
]
POST_ALT = [
    'Monexa logo embossed in deep blue textured paper with the tagline Money, exact',
    'Monexa campaign poster with layered blue waves: every loan, accounted for; ledgers that balance',
    'Monexa branded ledger notebook and cheque book in silver foil on cobalt',
    'Monexa billboard at dusk: Money, exact. The loan ERP for lenders who count every rupee',
    'Monexa app icon on a phone home screen: your ledger, in your pocket',
    'Monexa symbol as two 3D white ledger pages on cobalt: debit, credit, always balanced',
    'Monexa dashboard on a tablet in a bright office: everything due today, nothing missed',
    'Hands counting Pakistani rupee notes inside the Monexa symbol outline: no rupee untracked',
    'Monexa symbol in clear glass against a blue sky: transparent by design',
    'Monexa campaign photo of a man jumping in a navy suit across the giant Monexa wordmark',
]

kit = ''.join(
    f'<img src="/work/assets/img/monexa-kit-{i:02d}-800.webp" srcset="{srcset(f"monexa-kit-{i:02d}", (480, 800, 1200))}" '
    f'sizes="(max-width: 760px) 86vw, min(560px, calc(66vh * .8))" width="1200" height="1500" alt="{html.escape(a)}" '
    f'{"loading=\"lazy\" " if i > 3 else ""}decoding="async" draggable="false">'
    for i, a in enumerate(KIT_ALT, 1))

posts = ''.join(
    f'<button type="button" class="cell" data-lb="{i - 1}"><img src="/work/assets/img/monexa-{i:02d}-960.webp" '
    f'srcset="{srcset(f"monexa-{i:02d}", (320, 640, 960, 1200))}" sizes="(max-width: 980px) 50vw, 20vw" '
    f'width="1200" height="1500" alt="{html.escape(a)}" loading="lazy" decoding="async"></button>'
    for i, a in enumerate(POST_ALT, 1))

SW = [('Void', '#05070B', '5 · 7 · 11', 'Backgrounds, depth'), ('Ink', '#0B1B2B', '11 · 27 · 43', 'Text on light, panels'),
      ('Midnight', '#0E2A4A', '14 · 42 · 74', 'Surfaces, gradients'), ('Cobalt', '#2F5BFF', '47 · 91 · 255', 'The brand colour, actions'),
      ('Ice', '#BFD9F5', '191 · 217 · 245', 'Highlights, light UI'), ('White', '#FFFFFF', '255 · 255 · 255', 'Type on dark, space')]
swatches = ''.join(
    f'<div class="sw"><i style="background:{h}"></i><b>{n}</b><code>{h}</code><span>RGB {r}</span><small>{u}</small></div>'
    for n, h, r, u in SW)

FAQ = [
    ('What is included in a brand identity project?',
     'A brand identity covers the logo and symbol, logo lockups for light and dark backgrounds, a colour system with exact codes, typography rules, '
     'app icons, brand guidelines and the first set of applications such as social media templates, stationery and a launch campaign. '
     'For Monexa that meant 15 guideline boards, a logo reel and 10 launch posts.'),
    ('Do you design branding for SaaS, fintech and software products?',
     'Yes. Software brands need an identity that works inside the product as well as in marketing, so we design the dashboard look, app icons and '
     'UI colour roles together with the logo. Monexa, a loan management ERP, is a full example.'),
    ('Can you revamp or rebrand an existing business?',
     'Yes. A brand revamp keeps what customers already recognise and fixes what holds the brand back: a dated logo, inconsistent colours, '
     'or posts that look different every week. We start from your current assets and deliver new guidelines your team can follow.'),
    ('Do you also do branding for restaurants and retail brands?',
     'Yes. Restaurant branding is a large part of our work, from logo and menu design to packaging and signage. See the Spice & Grill identity '
     'and our restaurant branding guide for examples.'),
    ('Are you a branding agency or a marketing company?',
     'Both. Digital Lineup is a branding and marketing company: we build the brand identity, then run the social media, content and Meta ads '
     'that put it in front of customers, from our studio in Multan for brands in Pakistan and worldwide.'),
]
faq_html = ''.join(f'<details class="fq"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in FAQ)
faq_html = faq_html.replace('Spice &amp; Grill identity', '<a href="spice-and-grill.html">Spice &amp; Grill identity</a>').replace(
    'restaurant branding guide', '<a href="/blog/restaurant-branding-in-pakistan/">restaurant branding guide</a>')

CSS = '''
.pano{position:relative;margin-top:6px}
.pano .ps{display:flex;gap:0;overflow-x:auto;overflow-y:hidden;scroll-behavior:smooth;scrollbar-width:none;border-radius:22px;background:#05070B;cursor:grab;-webkit-overflow-scrolling:touch;overscroll-behavior-x:contain}
.pano .ps::-webkit-scrollbar{display:none}
.pano .ps.drag{cursor:grabbing;scroll-behavior:auto}
.pano img{flex:0 0 auto;display:block;height:min(66vh,700px);width:auto;aspect-ratio:4/5;user-select:none;-webkit-user-drag:none}
.pano .pn{position:absolute;top:50%;transform:translateY(-50%);width:52px;height:52px;border-radius:50%;border:0;background:rgba(251,246,239,.92);color:var(--ink);cursor:pointer;display:grid;place-items:center;box-shadow:0 10px 30px rgba(0,0,0,.25);transition:opacity .3s,transform .3s}
.pano .pn svg{width:22px;height:22px}.pano .pn.l{left:14px}.pano .pn.r{right:14px}.pano .pn[disabled]{opacity:0;pointer-events:none}
.pbar{display:flex;align-items:center;gap:14px;margin-top:14px;font-size:13px;font-weight:600;color:var(--muted)}
.pbar .tr{flex:1;height:3px;border-radius:3px;background:var(--line);overflow:hidden}.pbar .tr i{display:block;height:100%;width:10%;background:var(--ink);border-radius:3px;transition:width .15s linear}
.lede{max-width:62ch;font-size:clamp(16px,1.3vw,19px);line-height:1.6;color:var(--ink-2)}
.mx-split{display:grid;grid-template-columns:minmax(0,340px) 1fr;gap:clamp(24px,4vw,64px);align-items:center}
.mx-split .film{max-width:340px}
.mx-split h3{font-size:clamp(22px,2vw,28px);letter-spacing:-.02em;line-height:1.2;margin-bottom:10px}
.mx-split p{font-size:17px;line-height:1.65;color:var(--ink-2);max-width:56ch}.mx-split p+p{margin-top:14px}
.parts{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.part{background:#fff;border:1px solid var(--line);border-radius:22px;padding:clamp(22px,2.4vw,32px)}
.part h3{font-size:clamp(20px,1.7vw,24px);letter-spacing:-.02em;line-height:1.25;margin-bottom:10px}
.part p{font-size:16px;line-height:1.6;color:var(--ink-2)}
.part.dark{background:#05070B;color:#fff;border-color:#05070B}.part.dark p{color:#BFD9F5}
.sws{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;margin-top:18px}
.sw{display:flex;flex-direction:column;gap:3px;font-size:12.5px}.sw i{display:block;aspect-ratio:1;border-radius:14px;border:1px solid var(--line);margin-bottom:6px}
.sw b{font-size:14px}.sw code{font-family:inherit;font-weight:600}.sw span,.sw small{color:var(--muted)}
.type-demo{margin-top:16px;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;line-height:1.1}
.type-demo .t1{font-size:clamp(40px,4.6vw,64px);font-weight:300;letter-spacing:-.03em}.type-demo .t2{font-size:17px;margin-top:10px}.type-demo .t3{font-size:13px;letter-spacing:.14em;text-transform:uppercase;margin-top:12px;color:#BFD9F5}
.lines{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.lines span{font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:9px 13px;border-radius:999px;border:1.5px solid var(--line)}
.pgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}.pgrid .cell{margin:0;aspect-ratio:4/5}.pgrid .cell img{width:100%;height:100%;object-fit:cover;display:block}
.fqs{max-width:900px}.fq{border-top:1px solid var(--line)}.fq:last-child{border-bottom:1px solid var(--line)}
.fq summary{list-style:none;cursor:pointer;padding:20px 0;font-size:clamp(17px,1.5vw,21px);font-weight:600;display:flex;justify-content:space-between;gap:20px}
.fq summary::-webkit-details-marker{display:none}.fq summary:after{content:"+";font-weight:400;font-size:26px;line-height:1;transition:transform .3s}.fq[open] summary:after{transform:rotate(45deg)}
.fq p{padding:0 0 22px;font-size:16.5px;line-height:1.65;color:var(--ink-2);max-width:72ch}.fq a{text-decoration:underline}
.mx-cta{border-radius:28px;background:#05070B;color:#fff;padding:clamp(28px,4vw,56px);display:grid;grid-template-columns:1.2fr .8fr;gap:24px;align-items:end;background-image:radial-gradient(ellipse at 85% 0%,rgba(47,91,255,.55),transparent 60%)}
.mx-cta h2{font-size:clamp(28px,3.4vw,48px);letter-spacing:-.03em;line-height:1.08}.mx-cta p{color:#BFD9F5;margin-top:14px;font-size:17px;line-height:1.55;max-width:52ch}
.mx-cta .bt{display:flex;flex-wrap:wrap;gap:10px;justify-content:flex-end}
.mx-cta a{display:inline-flex;align-items:center;gap:10px;padding:14px 22px;border-radius:999px;font-weight:600;text-decoration:none}
.mx-cta a.p{background:var(--lime);color:var(--lime-ink)}.mx-cta a.s{border:1.5px solid rgba(255,255,255,.3);color:#fff}
@media(max-width:980px){.parts{grid-template-columns:1fr}.mx-split{grid-template-columns:1fr}.mx-split .film{max-width:300px}.sws{grid-template-columns:repeat(3,1fr)}.pgrid{grid-template-columns:repeat(2,1fr)}.mx-cta{grid-template-columns:1fr}.mx-cta .bt{justify-content:flex-start}}
@media(max-width:760px){.pano img{height:auto;width:86vw}.pano .pn{display:none}.pano .ps{border-radius:16px}}
'''

MAIN = f'''<main id="top">
<section class="chero"><div class="wrap">
  <a class="back" href="./">&larr; All work</a>
  <div class="cg">
    <div class="ct">
      <span class="eyebrow">Fintech SaaS &middot; Brand identity &middot; 2026</span>
      <h1>Monexa</h1>
      <p class="lead">{LEAD}</p>
      <div class="serv"><span>Brand identity design</span><span>Logo design</span><span>Brand guidelines</span><span>SaaS branding</span><span>Logo animation</span><span>Launch campaign</span></div>
    </div>
    <div class="cm"><img fetchpriority="high" src="/work/assets/img/monexa-kit-01-800.webp" alt="{html.escape(KIT_ALT[0])}" srcset="{srcset('monexa-kit-01', (480, 800, 1200))}" sizes="(max-width: 760px) 60vw, 33vw" width="1200" height="1500" decoding="async"></div>
  </div>
  <div class="stats"><div class="st"><b>15</b><span>brand guideline boards, one continuous system</span></div><div class="st"><b>6</b><span>colours and 1 typeface, every value defined</span></div><div class="st"><b>10</b><span>launch campaign posts plus a logo reel</span></div></div>
</div></section>

<section class="blk"><div class="wrap">
  <div class="bh"><span class="eyebrow">Brand guidelines</span><h2>The Monexa brand identity, board by board</h2>
  <p class="lede">Fifteen boards built as one unbroken story, so each panel flows into the next. Swipe, drag or use the arrows to move from the mark to the logo lockups, colour system, typography, app icons, product screens and social templates.</p></div>
  <div class="pano" data-pano>
    <div class="ps" tabindex="0" role="region" aria-label="Monexa brand guidelines, scroll sideways">{kit}</div>
    <button type="button" class="pn l" aria-label="Previous boards" disabled><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M15 6l-6 6 6 6"/></svg></button>
    <button type="button" class="pn r" aria-label="Next boards"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M9 6l6 6-6 6"/></svg></button>
  </div>
  <div class="pbar"><span>01</span><div class="tr"><i></i></div><span>15</span></div>
</div></section>

<section class="blk"><div class="wrap">
  <div class="bh"><span class="eyebrow">Inside the brand</span><h2>Brand identity design, decision by decision</h2></div>
  <div class="parts">
    <div class="part dark"><h3>The logo: two ledger pages, debit and credit</h3><p>The Monexa symbol is two open ledger pages that lean towards each other and never touch. One side is debit, the other is credit, and the gap between them is the balance. It reads as an open book and as an upward step, the two promises a lending business makes: clean records and growth.</p></div>
    <div class="part"><h3>Typography: one family, three jobs</h3><p>Helvetica carries the whole system. Light for headlines, Regular for body and numbers, SemiBold only inside the logo. One typeface keeps product screens, invoices and billboards speaking the same language, and tabular figures keep every rupee aligned.</p>
      <div class="type-demo" style="background:#05070B;color:#fff;border-radius:16px;padding:20px 22px"><div class="t1">Money, exact.</div><div class="t2">Every loan, accounted for.</div><div class="t3">0123456789 PKR %</div></div></div>
  </div>
  <div class="part" style="margin-top:16px"><h3>Colour system: from Void to Cobalt</h3><p>Six colours with fixed roles. The dark range builds depth and calm for a product people open every morning; Cobalt is reserved for the brand and for actions. Green, red and amber exist only as ERP status colours, so a "paid" or "overdue" badge never competes with the brand.</p><div class="sws">{swatches}</div></div>
  <div class="part" style="margin-top:16px"><h3>Brand voice: short, exact, numeric</h3><p>Every line is a promise a finance manager can check. No exclamation marks, no buzzwords, just statements about accuracy that the product proves on screen.</p>
    <div class="lines"><span>Money, exact.</span><span>Every loan, accounted for.</span><span>Ledgers that balance.</span><span>No rupee untracked.</span><span>Debit. Credit. Always balanced.</span><span>Transparent by design.</span><span>Your ledger, in your pocket.</span></div></div>
</div></section>

<section class="blk"><div class="wrap">
  <div class="mx-split">
    <figure class="film"><div class="fv" data-player><video src="../media/monexa.mp4" poster="/media/monexa.poster-608.webp" muted loop playsinline preload="none"></video><button type="button" class="pb" aria-label="Play with sound"><svg viewBox="0 0 24 24"><path d="M8 5l11 7-11 7z" fill="currentColor"/></svg></button></div><figcaption>Monexa logo reel</figcaption></figure>
    <div><span class="eyebrow">Logo animation</span><h2 style="font-size:clamp(28px,3.4vw,48px);letter-spacing:-.03em;line-height:1.08;margin:12px 0 18px">A logo reel where the books close exactly</h2>
      <p>The two ledger pages slide together, entries post one by one, and the ledger settles at a perfect balance: cash received, cheque cleared, installment paid. The animation tells the product story in twenty seconds, before a single feature is listed.</p>
      <p>It opens app launches, ends sales demos and runs as the first reel on Monexa's Instagram, so the brand moves the same way everywhere it appears.</p></div>
  </div>
</div></section>

<section class="blk"><div class="wrap">
  <div class="bh"><span class="eyebrow">10 posts</span><h2>Launch campaign: social media brand design</h2>
  <p class="lede">The identity at work. Ten Instagram posts that move from the logo to real use: printed stationery, a city billboard, the app on a phone, the dashboard on a tablet and the money it keeps track of.</p></div>
  <div class="pgrid">{posts}</div>
</div></section>

<section class="blk story"><div class="wrap"><div class="bh"><span class="eyebrow">The project</span><h2>SaaS branding for a loan management ERP</h2></div><div class="st">
  <h3>The brief</h3><p>Monexa is loan management software for lending companies in Pakistan. It connects disbursement, installments, collections, cheques, cash and bank, and every ledger in one system. Its real competitor is not another app: it is the paper register and the offline software already on the desk. The brand had to look more trustworthy than both on day one.</p>
  <h3>What we made</h3><p>A complete brand identity, from brand development to launch: the two-ledger symbol and wordmark, light and dark lockups, a construction grid with clear space rules, a six-colour system with UI status colours, a Helvetica type scale, three app icon styles, product dashboard styling, social media templates, a logo reel and a ten-post launch campaign.</p>
  <h3>Why it works</h3><p>Finance software sells on trust. Calm dark tones, one confident accent colour and short numeric lines make Monexa feel precise before anyone opens the product, and the 15-board guideline system gives the team clear brand management rules, so every future screen, post and billboard stays on brand.</p>
</div></div></section>

<section class="blk"><div class="wrap"><div class="bh"><span class="eyebrow">Questions</span><h2>Branding and brand identity: common questions</h2></div><div class="fqs">{faq_html}</div></div></section>

<section class="blk"><div class="wrap"><div class="mx-cta"><div><span class="eyebrow" style="color:#BFD9F5">Branding &amp; identity</span><h2>Building a new brand or planning a brand revamp?</h2><p>We design brand identities for SaaS products, restaurants, retail and service businesses, then market them with content, social media and ads. One studio, one standard.</p></div><div class="bt"><a class="p" href="/branding-agency/">See our branding service</a><a class="s" href="/contact/">Start a project</a></div></div></div></section>

<section class="next"><div class="wrap"><a href="capxa.html" class="nx"><span class="eyebrow">Next project</span><b>Capxa</b><img src="/work/assets/img/capxa-06-960.webp" alt="" srcset="/work/assets/img/capxa-06-320.webp 320w, /work/assets/img/capxa-06-640.webp 640w, /work/assets/img/capxa-06-960.webp 960w, /work/assets/img/capxa-06-1200.webp 1200w" sizes="(max-width: 760px) 60vw, 33vw" width="1200" height="1500" decoding="async" loading="lazy"><span class="go"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M9 7h8v8"/></svg></span></a></div></section>
</main>'''

PANO_JS = '''<script>
(function(){
  var w=document.querySelector('[data-pano]'); if(!w) return;
  var s=w.querySelector('.ps'), l=w.querySelector('.pn.l'), r=w.querySelector('.pn.r'), bar=document.querySelector('.pbar i'), lab=document.querySelector('.pbar span');
  function step(){ var im=s.querySelector('img'); return im ? im.getBoundingClientRect().width*Math.max(1,Math.floor(s.clientWidth/im.getBoundingClientRect().width)) : s.clientWidth; }
  function upd(){ var m=s.scrollWidth-s.clientWidth, p=m>0?s.scrollLeft/m:0, vis=s.clientWidth/s.scrollWidth;
    bar.style.width=Math.max(vis,0)*100+(1-vis)*p*100+'%'; l.disabled=s.scrollLeft<4; r.disabled=s.scrollLeft>m-4;
    var im=s.querySelector('img'); if(im){ var n=Math.min(15,Math.floor(s.scrollLeft/im.getBoundingClientRect().width+0.5)+1); lab.textContent=(n<10?'0':'')+n; } }
  l.addEventListener('click',function(){s.scrollBy({left:-step()});}); r.addEventListener('click',function(){s.scrollBy({left:step()});});
  s.addEventListener('scroll',upd,{passive:true}); addEventListener('resize',upd); upd();
  s.addEventListener('keydown',function(e){ if(e.key==='ArrowRight'){s.scrollBy({left:step()});e.preventDefault();} if(e.key==='ArrowLeft'){s.scrollBy({left:-step()});e.preventDefault();} });
  var down=false,x0=0,sl=0,moved=false;
  s.addEventListener('pointerdown',function(e){ if(e.pointerType!=='mouse') return; down=true; moved=false; x0=e.clientX; sl=s.scrollLeft; s.classList.add('drag'); });
  addEventListener('pointermove',function(e){ if(!down) return; var dx=e.clientX-x0; if(Math.abs(dx)>3) moved=true; s.scrollLeft=sl-dx; });
  addEventListener('pointerup',function(){ if(!down) return; down=false; s.classList.remove('drag'); });
})();
</script>'''

ld_bc = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
    {'@type': 'ListItem', 'position': 2, 'name': 'Work', 'item': SITE + '/work/'},
    {'@type': 'ListItem', 'position': 3, 'name': 'Monexa', 'item': URL}]}
ld_cw = {'@context': 'https://schema.org', '@type': 'CreativeWork', 'name': 'Monexa brand identity case study', 'url': URL,
         'headline': 'Monexa: brand identity for a loan management ERP', 'description': LEAD,
         'creator': {'@id': SITE + '/#org'}, 'dateCreated': '2026-11',
         'keywords': 'brand identity design, logo design, SaaS branding, fintech branding, brand guidelines, brand development, brand management, logo animation',
         'image': [SITE + f'/work/assets/img/monexa-kit-{i:02d}-1200.webp' for i in (1, 3, 5, 8)] + [SITE + f'/work/assets/img/monexa-{i:02d}-1200.webp' for i in (4, 10)],
         'video': {'@type': 'VideoObject', 'name': 'Monexa logo reel', 'description': 'Logo animation for Monexa: the two ledger pages close and the books balance.',
                   'thumbnailUrl': SITE + '/media/monexa.poster.jpg', 'contentUrl': SITE + '/media/monexa.mp4', 'uploadDate': '2026-11-27', 'duration': 'PT20S'}}
ld_faq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}

out = shell
out = re.sub(r'<title>.*?</title>', f'<title>{html.escape(TITLE)}</title>', out, count=1)
out = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(DESC), out, count=1)
out = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(DESC), out, count=1)
out = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(TITLE), out, count=1)
out = out.replace('https://digitallineup.com/work/capxa.html', URL)
out = out.replace('content="https://digitallineup.com/og-home.jpg"', f'content="{SITE}/work/assets/img/monexa-og.jpg"')
out = re.sub(r'<script type="application/ld\+json">.*?</script><script type="application/ld\+json">.*?</script>',
             lambda m: ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld_bc, ld_cw, ld_faq)),
             out, count=1, flags=re.S)
out = out.replace('</style>', CSS + '</style>', 1)
out = re.sub(r'<main id="top">.*?</main>', lambda m: MAIN, out, count=1, flags=re.S)
out = out.replace('</body>', PANO_JS + '</body>', 1)
assert '—' not in out and '–' not in MAIN, 'dash found'
(ROOT / 'work/monexa.html').write_text(out, encoding='utf-8')
print('wrote work/monexa.html', len(out))
