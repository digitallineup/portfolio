"""Give every page machine-readable dates, taken from git.

Runs after build + sitemap_lastmod. For each page it knows the source of:
- adds <meta property="article:published_time"/"article:modified_time"> to <head>,
- adds datePublished/dateModified to the page's main JSON-LD object (the one whose
  "url" is the page URL) when missing,
- case studies (/work/*.html) and playbooks also get an Article JSON-LD block,
- blog posts: dateModified is raised to the post file's last git change when that is newer.
Dates are real: first and last commit dates of the page's source file(s).
"""
import glob, html, json, os, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://digitallineup.com'


def git_dates(paths):
    first, last = [], []
    for p in paths:
        out = subprocess.run(['git', 'log', '--format=%cs', '--', str(p)], cwd=ROOT,
                             capture_output=True, text=True, timeout=30).stdout.split()
        if out:
            last.append(out[0]); first.append(out[-1])
    return (min(first) if first else ''), (max(last) if last else '')


src = {'/': ['index.html'], '/work/': ['work/index.html'], '/installers/': ['installers/index.html']}
for f in glob.glob(str(ROOT / 'tools/services/*.html')):
    m = re.search(r'"path"\s*:\s*"([^"]+)"', open(f, encoding='utf-8').read(2000))
    if m:
        src.setdefault(m.group(1), []).append(f)
for f in glob.glob(str(ROOT / 'tools/pages/*.md')):
    m = re.search(r'^path:\s*(\S+)', open(f, encoding='utf-8').read(3000), re.M)
    if m:
        src.setdefault(m.group(1), []).append(f)
for f in glob.glob(str(ROOT / 'blog/posts/*.md')):
    src['/blog/' + Path(f).stem + '/'] = [f]
for f in glob.glob(str(ROOT / 'work/*.html')):
    if not f.endswith('index.html'):
        gen = ROOT / 'tools' / ('make_' + Path(f).stem.replace('-', '_') + '.py')
        src.setdefault('/work/' + os.path.basename(f), [f] + ([gen] if gen.exists() else []))

ORG = {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'Digital Lineup', 'url': SITE + '/'}
n = 0
for path, files in src.items():
    out = ROOT / (path.strip('/') + ('/index.html' if path.endswith('/') else '')) if path != '/' else ROOT / 'index.html'
    if not out.exists():
        continue
    pub, mod = git_dates(files)
    if not mod:
        continue
    s = out.read_text(encoding='utf-8')
    url = SITE + path
    if path.startswith('/blog/') and path != '/blog/':
        def bump(m):
            return '"dateModified": "%s"' % max(m.group(1), mod)
        s = re.sub(r'"dateModified": "([0-9-]{10})"', bump, s)
        dm = re.search(r'"datePublished": "([0-9-]{10})"', s)
        pub = dm.group(1) if dm else pub
        mod = max(re.findall(r'"dateModified": "([0-9-]{10})"', s) or [mod])
    else:
        def patch(m):
            block = m.group(0)
            if '"dateModified"' in block or ('"url": "%s"' % url) not in block:
                return block
            return block.replace('"url": "%s"' % url, '"url": "%s", "datePublished": "%s", "dateModified": "%s"' % (url, pub, mod), 1)
        s = re.sub(r'<script type="application/ld\+json">.*?</script>', patch, s, flags=re.S)
        if (path.startswith('/work/') and path != '/work/') or (path.startswith('/playbooks/') and path != '/playbooks/'):
            if '"@type": "Article"' not in s:
                t = re.search(r'<title>(.*?)</title>', s, re.S)
                img = re.search(r'<meta property="og:image" content="([^"]+)"', s)
                desc = re.search(r'<meta name="description" content="([^"]*)"', s)
                art = {'@context': 'https://schema.org', '@type': 'Article',
                       'headline': html.unescape(t.group(1).split(' | ')[0].strip()) if t else '',
                       'description': html.unescape(desc.group(1)) if desc else '',
                       'url': url, 'mainEntityOfPage': url, 'datePublished': pub, 'dateModified': mod,
                       'author': ORG, 'publisher': ORG}
                if img:
                    art['image'] = img.group(1)
                s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(art, ensure_ascii=False) + '</script></head>', 1)
    if 'article:modified_time' not in s:
        s = s.replace('</head>', f'<meta property="article:published_time" content="{pub}"><meta property="article:modified_time" content="{mod}"></head>', 1)
    out.write_text(s, encoding='utf-8')
    n += 1
print('page dates set on', n, 'pages')
