#!/usr/bin/env python3
"""Give every story on the homepage a permanent page under /stories/ and keep sitemap.xml in sync.

Run from /downloads/gh-site after editing index.html (new story, new hero).
Idempotent: existing story pages are never overwritten unless their content changed,
and homepage headlines are linked only once.
"""
import re, os, sys, json, html, subprocess, hashlib, datetime, unicodedata

SITE = 'https://thegangnewsofficial.github.io'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, 'index.html')
STORDIR = os.path.join(ROOT, 'stories')
os.makedirs(STORDIR, exist_ok=True)

s = open(IDX, encoding='utf-8').read()
CSS = re.search(r'<style>.*?</style>', s, re.S).group(0)


def strip(t):
    return html.unescape(re.sub(r'<[^>]+>', '', t)).strip()


def slugify(headline, date):
    base = unicodedata.normalize('NFKD', headline).encode('ascii', 'ignore').decode()
    base = re.sub(r"[^A-Za-z0-9]+", '-', base).strip('-').lower()
    words = [w for w in base.split('-') if w][:8]
    base = '-'.join(words)
    if not base:
        base = 'story'
    return '%s-%s' % (date, base)


# ---- stable, unique slugs -------------------------------------------------
# Every story gets a permanent slug the first time it is published. Arabic-only
# headlines have no Latin characters, so they are transliterated (or given an
# explicit English key in SLUG_KEYS) instead of collapsing to a bare "story".
# _tools/slugs.json remembers headline -> slug forever, so a slug never moves.
SLUGFILE = os.path.join(ROOT, '_tools', 'slugs.json')

SLUG_KEYS = [
    ('صدام حفتر', 'libya-haftar-succession'),
    ('هرمز', 'hormuz-two-ships-struck'),
]

AR2LAT = {
    'ا': 'a', 'أ': 'a', 'إ': 'i', 'آ': 'a', 'ب': 'b', 'ت': 't', 'ث': 'th',
    'ج': 'j', 'ح': 'h', 'خ': 'kh', 'د': 'd', 'ذ': 'dh', 'ر': 'r', 'ز': 'z',
    'س': 's', 'ش': 'sh', 'ص': 's', 'ض': 'd', 'ط': 't', 'ظ': 'z', 'ع': 'a',
    'غ': 'gh', 'ف': 'f', 'ق': 'q', 'ك': 'k', 'ل': 'l', 'م': 'm', 'ن': 'n',
    'ه': 'h', 'و': 'w', 'ي': 'y', 'ى': 'a', 'ة': 'a', 'ء': '', 'ئ': 'y',
    'ؤ': 'w', 'ً': '', 'ٌ': '', 'ٍ': '', 'َ': 'a', 'ُ': 'u', 'ِ': 'i',
    'ّ': '', 'ْ': '',
}


def translit(text):
    out = []
    for ch in text:
        if ch in AR2LAT:
            out.append(AR2LAT[ch])
        elif ch.isascii():
            out.append(ch)
        else:
            out.append('-')
    base = ''.join(out).lower()
    base = re.sub(r'[^a-z0-9]+', '-', base).strip('-')
    words = [w for w in base.split('-') if w]
    return '-'.join(words[:6])


def load_registry():
    try:
        with open(SLUGFILE, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}


def save_registry(reg):
    os.makedirs(os.path.dirname(SLUGFILE), exist_ok=True)
    with open(SLUGFILE, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=1, sort_keys=True)


def backfill_registry(reg):
    """Existing pages keep the slug they already have."""
    for f in os.listdir(STORDIR):
        if not f.endswith('.html'):
            continue
        slug = f[:-5]
        try:
            page_src = open(os.path.join(STORDIR, f), encoding='utf-8').read()
        except Exception:
            continue
        m = re.search(r'<h3>(.*?)</h3>', page_src, re.S)
        if not m:
            continue
        head = strip(m.group(1))
        if head and head not in reg:
            reg[head] = slug
    return reg


def page_headline(slug):
    p = os.path.join(STORDIR, slug + '.html')
    if not os.path.exists(p):
        return None
    m = re.search(r'<h3>(.*?)</h3>', open(p, encoding='utf-8').read(), re.S)
    return strip(m.group(1)) if m else ''


def make_slug(head, date, reg, used):
    """Unique, permanent slug for a headline. Refuses to reuse a path that
    already belongs to a different story."""
    if head in reg:
        slug = reg[head]
        for other, other_slug in reg.items():
            if other != head and other_slug == slug:
                sys.exit('REFUSING: slug %s is recorded for two headlines (%r and %r). '
                         'Fix _tools/slugs.json.' % (slug, other, head))
        existing = page_headline(slug)
        if existing is not None and existing != head:
            sys.exit('REFUSING: %s.html already holds a different story (%r). '
                     'Pick a new slug for %r in _tools/slugs.json.' % (slug, existing, head))
        return slug
    key = ''
    for frag, k in SLUG_KEYS:
        if frag in head:
            key = k
            break
    if not key:
        key = translit(head) or 'story'
    slug = '%s-%s' % (date, key)
    existing = page_headline(slug)
    if slug in used or (existing is not None and existing != head):
        sys.exit('REFUSING: slug %s is already taken by %r. Add an English key for %r '
                 'to SLUG_KEYS in _tools/perm.py.' % (slug, existing, head))
    reg[head] = slug
    return slug


def git_date(headline, needle=None):
    """First commit that added this story to index.html (match on its unique photo filename)."""
    try:
        out = subprocess.run(['git', 'log', '--format=%aI', '-S', needle or headline, '--', 'index.html'],
                             cwd=ROOT, capture_output=True, text=True, timeout=60).stdout.strip().split('\n')
        out = [l for l in out if l.strip()]
        if out:
            return out[-1].strip()
    except Exception:
        pass
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def page(slug, headline, section, img, alt, cap, body, srcs, date_iso, lang='en'):
    desc = strip(body)[:180].rsplit(' ', 1)[0] + '.'
    imgabs = SITE + '/' + img.lstrip('/')
    url = '%s/stories/%s.html' % (SITE, slug)
    ld = {
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "headline": headline,
        "datePublished": date_iso,
        "dateModified": date_iso,
        "articleSection": section,
        "inLanguage": lang,
        "image": [imgabs],
        "url": url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "author": {"@type": "Organization", "name": "TheGangNewsOfficial"},
        "publisher": {"@type": "Organization", "name": "TheGangNewsOfficial",
                      "logo": {"@type": "ImageObject", "url": SITE + "/logo.jpg"}},
        "description": desc,
    }
    human = datetime.datetime.fromisoformat(date_iso).strftime('%d %b %Y, %H:%M Cairo')
    return ('<!doctype html><html lang="%(lang)s"><head><meta charset="utf-8">'
            '<meta name="color-scheme" content="dark"><meta name="theme-color" content="#0b1730">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%(head)s | TheGangNewsOfficial</title>'
            '<meta name="description" content="%(desc)s">'
            '<link rel="canonical" href="%(url)s">'
            '<meta property="og:title" content="%(head)s"><meta property="og:description" content="%(desc)s">'
            '<meta property="og:type" content="article"><meta property="og:url" content="%(url)s">'
            '<meta property="og:image" content="%(imgabs)s"><meta property="og:site_name" content="TheGangNewsOfficial">'
            '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%(imgabs)s">'
            '<meta name="robots" content="index,follow"><link rel="icon" type="image/png" href="/favicon.png">'
            '<link rel="apple-touch-icon" href="/logo.jpg">'
            '<script type="application/ld+json">%(ld)s</script>%(css)s</head><body><div class="wrap">'
            '<div class="brand"><a href="/"><img class="logo" src="/logo.jpg" alt="TheGangNewsOfficial logo" width="64" height="64"></a>'
            '<h1>TheGangNewsOfficial</h1></div>'
            '<p class="tag">Daily news in 60 seconds. Short, neutral news from around the world, every day, with the source named for each story.</p>'
            '<nav><a href="/">Home</a><a href="/#english">English</a><a href="/#arabic">Arabic</a><a href="/about.html">About</a></nav>'
            '<article class="story" style="margin-top:18px"><img src="/%(img)s" alt="%(alt)s">'
            '<div class="in"><div class="sec">%(sec)s</div><h3>%(head)s</h3>'
            '<p class="ft" dir="ltr">%(human)s</p>'
            '<p class="cap">%(cap)s</p><p>%(body)s</p><p class="src">%(srcs)s</p></div></article>'
            '<p style="margin-top:18px"><a href="/">&larr; All the latest stories</a></p>'
            '<footer>TheGangNewsOfficial. Every story is checked against at least two outlets.</footer>'
            '</div></body></html>') % {
        'lang': lang, 'head': html.escape(headline), 'desc': html.escape(desc), 'url': url,
        'imgabs': imgabs, 'img': img.lstrip('/'), 'alt': html.escape(alt), 'sec': html.escape(section),
        'human': human, 'cap': cap, 'body': body, 'srcs': srcs,
        'ld': json.dumps(ld, ensure_ascii=False), 'css': CSS}


# ---- parse articles -------------------------------------------------------
arts = []
for m in re.finditer(r'<article class="story">(.*?)</article>', s, re.S):
    blk = m.group(1)
    img = re.search(r'<img src="([^"]+)"', blk).group(1)
    alt = re.search(r'alt="([^"]*)"', blk).group(1)
    sec = strip(re.search(r'<div class="sec">(.*?)</div>', blk, re.S).group(1))
    h3m = re.search(r'<h3>(.*?)</h3>', blk, re.S)
    head = strip(h3m.group(1))
    cap = re.search(r'<p class="cap">(.*?)</p>', blk, re.S)
    cap = cap.group(1) if cap else ''
    body = re.search(r'<p>(?!<p class="cap")', blk)
    ps = re.findall(r'<p(?: class="([^"]*)")?>(.*?)</p>', blk, re.S)
    srcs = next((c for k, c in ps if strip(c).startswith(('Sources', 'المصادر'))), '')
    _cands = [c for k, c in ps if (k or '') == '' and len(strip(c)) > 150
              and not re.match(r'^\d{2} [A-Za-z]{3} \d{4}, \d{2}:\d{2} Cairo$', strip(c))]
    bodyp = max(_cands, key=lambda c: len(strip(c))) if _cands else ''
    arts.append(dict(block=blk, img=img, alt=alt, sec=sec, head=head, cap=cap,
                     body=bodyp, srcs=srcs, h3=h3m.group(1), date=git_date(head, (bodyp or head)[:90])))

# ---- write story pages ----------------------------------------------------
by_head = {}
REG = backfill_registry(load_registry())
save_registry(REG)
for a in arts:
    d = a['date'][:10]
    slug = make_slug(a['head'], d, REG, set(by_head.values()))
    a['slug'] = slug
    by_head[a['head']] = slug
    save_registry(REG)
    if len(strip(a['body'])) < 200:
        sys.exit('BUILD FAILED: story %r would publish a %d-character body (need 200+). '
                 'Fix the card in index.html before building.' % (a['head'], len(strip(a['body']))))
    if len(strip(a['srcs'])) < 10:
        sys.exit('BUILD FAILED: story %r would publish with no sources line.' % (a['head'],))
    p = os.path.join(STORDIR, slug + '.html')
    out = page(slug, a['head'], a['sec'], a['img'], a['alt'], a['cap'], a['body'], a['srcs'], a['date'])
    if '<p></p>' in out or len(strip(a['body'])) < 200:
        sys.exit('BUILD FAILED: refusing to write an empty article body for %r' % (a['head'],))
    if (not os.path.exists(p)) or open(p, encoding='utf-8').read() != out:
        open(p, 'w', encoding='utf-8').write(out)

# ---- hero -----------------------------------------------------------------
hm = re.search(r'<section class="hero">(.*?)</section>', s, re.S)
hero_slug = None
if hm:
    hb = hm.group(1)
    hhead = strip(re.search(r'<h3>(.*?)</h3>', hb, re.S).group(1))
    hero_slug = by_head.get(hhead)
    if not hero_slug:
        himg = re.search(r'<img src="([^"]+)"', hb).group(1)
        halt = re.search(r'alt="([^"]*)"', hb).group(1)
        hcap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', hb, re.S)
        hcap = hcap.group(1) if hcap else ''
        ps = re.findall(r'<p(?: class="[^"]*")?>(.*?)</p>', hb, re.S)
        hsrcs = next((p for p in ps if p.strip().startswith(('Sources', 'المصادر'))), '')
        hbody = next((p for p in ps if p is not hsrcs and not p.strip().startswith(('Sources', 'المصادر'))
                      and not re.match(r'^\d{2} [A-Za-z]{3} \d{4}, \d{2}:\d{2} Cairo$', strip(p))), '')
        ft = re.search(r'<p class="ft"[^>]*>(.*?)</p>', hb, re.S)
        d = datetime.datetime.now().astimezone()
        if ft:
            try:
                d = datetime.datetime.strptime(strip(ft.group(1)).replace(' Cairo', ''), '%d %b %Y, %H:%M')
                d = d.replace(tzinfo=datetime.timezone(datetime.timedelta(hours=2)))
            except Exception:
                pass
        if len(strip(hbody)) < 200:
            sys.exit('BUILD FAILED: top story %r would publish a %d-character body.' % (hhead, len(strip(hbody))))
        if len(strip(hsrcs)) < 10:
            sys.exit('BUILD FAILED: top story %r would publish with no sources line.' % (hhead,))
        hero_slug = make_slug(hhead, d.strftime('%Y-%m-%d'), REG, set(by_head.values()))
        by_head[hhead] = hero_slug
        save_registry(REG)
        open(os.path.join(STORDIR, hero_slug + '.html'), 'w', encoding='utf-8').write(
            page(hero_slug, hhead, 'Top story', himg, halt, hcap, hbody, hsrcs, d.isoformat(timespec='seconds')))

# ---- link headlines on the homepage --------------------------------------

def link_h3(text, head_lookup):
    def rep(m):
        inner = m.group(1)
        if '<a ' in inner:
            return m.group(0)
        head = strip(inner)
        slug = head_lookup.get(head)
        if not slug:
            return m.group(0)
        return '<h3><a href="/stories/%s.html">%s</a></h3>' % (slug, inner)
    return re.sub(r'<h3>(.*?)</h3>', rep, text, flags=re.S)

before = (s.count('<section'), s.count('<article class="story">'), s.count('class="flash"'), s.count('<div'), s.count('</div>'))

# hero block (recompute on the current string so offsets are fresh)
hm2 = re.search(r'<section class="hero">(.*?)</section>', s, re.S)
if hm2:
    nb = link_h3(hm2.group(1), by_head)
    s = s[:hm2.start(1)] + nb + s[hm2.end(1):]
# articles
s = re.sub(r'(<article class="story">.*?</article>)', lambda m: link_h3(m.group(1), by_head), s, flags=re.S)
# stylesheet rule for linked headlines, inserted last
if '.story h3 a' not in s:
    s = s.replace('</style>', '.story h3 a,.hero h3 a{color:inherit;text-decoration:none}.story h3 a:hover,.hero h3 a:hover{text-decoration:underline}</style>', 1)

after = (s.count('<section'), s.count('<article class="story">'), s.count('class="flash"'), s.count('<div'), s.count('</div>'))
assert before == after, (before, after)
assert '<section class="hero">' in s, 'hero lost'
open(IDX, 'w', encoding='utf-8').write(s)

# ---- sitemap --------------------------------------------------------------
urls = [(SITE + '/', datetime.datetime.now().astimezone().strftime('%Y-%m-%d')),
        (SITE + '/about.html', datetime.datetime.now().astimezone().strftime('%Y-%m-%d'))]
for f in sorted(os.listdir(STORDIR)):
    if not f.endswith('.html'):
        continue
    p = os.path.join(STORDIR, f)
    d = datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime('%Y-%m-%d')
    m = re.match(r'(\d{4}-\d{2}-\d{2})-', f)
    if m:
        d = m.group(1)
    urls.append(('%s/stories/%s' % (SITE, f), d))
sm = ('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
      ''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, d) for u, d in urls) + '</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)

# ---- backfill: stories that have rotated off the homepage -----------------
if '--backfill' in sys.argv:
    heads = set(by_head)
    commits = subprocess.run(['git', 'log', '--reverse', '--format=%H', '--since=2026-12-01', '--', 'index.html'],
                             cwd=ROOT, capture_output=True, text=True, timeout=180).stdout.split()
    added = 0
    for c in reversed(commits):
        try:
            content = subprocess.run(['git', 'show', c + ':index.html'], cwd=ROOT,
                                     capture_output=True, text=True, timeout=60).stdout
            cdate = subprocess.run(['git', 'show', '-s', '--format=%aI', c], cwd=ROOT,
                                   capture_output=True, text=True, timeout=60).stdout.strip()
        except Exception:
            continue
        for m in re.finditer(r'<article class="story">(.*?)</article>', content, re.S):
            blk = m.group(1)
            try:
                h3m = re.search(r'<h3>(.*?)</h3>', blk, re.S)
                head = strip(h3m.group(1))
                if not head or head in heads:
                    continue
                img = re.search(r'<img src="([^"]+)"', blk).group(1)
                alt = re.search(r'alt="([^"]*)"', blk).group(1)
                sec = strip(re.search(r'<div class="sec">(.*?)</div>', blk, re.S).group(1))
                capm = re.search(r'<p class="cap">(.*?)</p>', blk, re.S)
                ps = re.findall(r'<p(?: class="([^"]*)")?>(.*?)</p>', blk, re.S)
                srcs = next((cc for kk, cc in ps if cc.strip().startswith('Sources')), '')
                bodyp = next((cc for kk, cc in ps if kk == '' and not cc.strip().startswith('Sources')), '')
                if not bodyp or not srcs:
                    continue
            except Exception:
                continue
            slug = make_slug(head, cdate[:10], REG, set(by_head.values()))
            n = 2
            fp = os.path.join(STORDIR, slug + '.html')
            if not os.path.exists(fp):
                open(fp, 'w', encoding='utf-8').write(
                    page(slug, head, sec, img, alt, capm.group(1) if capm else '', bodyp, srcs, cdate))
                added += 1
            heads.add(head)
    print('backfilled %d historical story pages' % added)

print('story pages: %d, sitemap urls: %d, hero slug: %s' % (len([f for f in os.listdir(STORDIR) if f.endswith('.html')]), len(urls), hero_slug))

# ---- archive --------------------------------------------------------------
items = []
for f in os.listdir(STORDIR):
    if not f.endswith('.html'):
        continue
    t = open(os.path.join(STORDIR, f), encoding='utf-8').read()
    head = html.unescape(re.search(r'<title>(.*?) \| TheGangNewsOfficial</title>', t, re.S).group(1))
    sec = html.unescape(re.search(r'"articleSection": "([^"]*)"', t).group(1))
    date = re.search(r'"datePublished": "([^"]+)"', t).group(1)[:10]
    items.append((date, sec, head, f))
items.sort(key=lambda x: (x[0], x[3]), reverse=True)

months = {}
for d, sec, head, f in items:
    months.setdefault(d[:7], []).append((d, sec, head, f))
keys = sorted(months, reverse=True)


def month_name(k):
    y, m = k.split('-')
    return datetime.date(int(y), int(m), 1).strftime('%B %Y')


jump = ' · '.join('<a href="#%s">%s</a>' % (k, month_name(k)) for k in keys)
blocks = []
for k in keys:
    rows = []
    for d, sec, head, f in months[k]:
        day = datetime.date(int(d[:4]), int(d[5:7]), int(d[8:10])).strftime('%d %b')
        rows.append('<li><span class="ft" style="display:inline">%s</span> <span class="sec" style="font-size:12px;color:var(--acc);text-transform:uppercase;letter-spacing:.05em">%s</span><br><a href="/stories/%s">%s</a></li>' % (day, html.escape(sec), f, html.escape(head)))
    blocks.append('<h2 id="%s">%s <span style="color:var(--mut);font-weight:400;font-size:12px">(%d)</span></h2><ul style="padding-inline-start:18px;margin:0">%s</ul>' % (k, month_name(k), len(months[k]), ''.join(rows)))

archive = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="color-scheme" content="dark">'
           '<meta name="theme-color" content="#0b1730"><meta name="viewport" content="width=device-width,initial-scale=1">'
           '<title>Story archive | TheGangNewsOfficial</title>'
           '<meta name="description" content="Every story TheGangNewsOfficial has published, newest first, grouped by month.">'
           '<link rel="canonical" href="' + SITE + '/archive.html">'
           '<meta property="og:title" content="Story archive | TheGangNewsOfficial">'
           '<meta property="og:type" content="website"><meta property="og:url" content="' + SITE + '/archive.html">'
           '<meta property="og:site_name" content="TheGangNewsOfficial">'
           '<meta name="robots" content="index,follow"><link rel="icon" type="image/png" href="/favicon.png">'
           '<link rel="apple-touch-icon" href="/logo.jpg">' + CSS + '</head><body><div class="wrap">'
           '<div class="brand"><a href="/"><img class="logo" src="/logo.jpg" alt="TheGangNewsOfficial logo" width="64" height="64"></a>'
           '<h1>TheGangNewsOfficial</h1></div>'
           '<p class="tag">Every story we have published, newest first, grouped by month.</p>'
           '<nav><a href="/">Home</a><a href="/#english">English</a><a href="/#arabic">\u0627\u0644\u0639\u0631\u0628\u064a\u0629</a>'
           '<a href="/#stories">Stories</a><a href="/archive.html" aria-current="page">Archive</a><a href="/about.html">About</a></nav>'
           '<p class="src" style="margin-top:14px">Jump to: ' + jump + '</p>' +
           ''.join(blocks) +
           '<div class="note"><strong>How we report.</strong> We only include stories reported by at least two outlets. We say who said what, and mark claims we cannot confirm as claims.</div>'
           '<footer>TheGangNewsOfficial. ' + str(len(items)) + ' stories archived.</footer>'
           '</div></body></html>')
open(os.path.join(ROOT, 'archive.html'), 'w', encoding='utf-8').write(archive)

# ---- nav + homepage link to the archive ----------------------------------
nav_link = '<a href="/archive.html">Archive</a>'
for fn in ('index.html', 'about.html'):
    fp = os.path.join(ROOT, fn)
    t = open(fp, encoding='utf-8').read()
    if 'href="/archive.html"' not in t:
        t = re.sub(r'(<a href="/#stories">[^<]*</a>)', r'\1' + nav_link, t, count=1)
        open(fp, 'w', encoding='utf-8').write(t)

t = open(IDX, encoding='utf-8').read()
if 'All past stories' not in t:
    t = t.replace('</section><div class="note">',
                  '</section><p class="src"><a href="/archive.html">All past stories &rarr;</a></p><div class="note">', 1)
    open(IDX, 'w', encoding='utf-8').write(t)

# ---- sitemap (rewritten to include the archive) --------------------------
urls = [(SITE + '/', datetime.datetime.now().astimezone().strftime('%Y-%m-%d')),
        (SITE + '/archive.html', datetime.datetime.now().astimezone().strftime('%Y-%m-%d')),
        (SITE + '/about.html', datetime.datetime.now().astimezone().strftime('%Y-%m-%d'))]
for f in sorted(os.listdir(STORDIR)):
    if f.endswith('.html'):
        m = re.match(r'(\d{4}-\d{2}-\d{2})-', f)
        urls.append(('%s/stories/%s' % (SITE, f), m.group(1) if m else '2026-12-01'))
sm = ('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
      ''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, d) for u, d in urls) + '</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)

print('archive: %d stories in %d months, sitemap urls: %d' % (len(items), len(keys), len(urls)))
