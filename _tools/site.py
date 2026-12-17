#!/usr/bin/env python3
"""Rebuild archive.html and sitemap.xml from the story pages already in /stories.

Use this after editing story pages by hand: it does not touch index.html or the
story pages themselves, only the two indexes that list them.
"""
import os, re, html, datetime

SITE = 'https://thegangnewsofficial.github.io'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORDIR = os.path.join(ROOT, 'stories')
IDX = os.path.join(ROOT, 'index.html')
CSS = re.search(r'<style>.*?</style>', open(IDX, encoding='utf-8').read(), re.S).group(0)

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
        rows.append('<li><span class="ft" style="display:inline">%s</span> <span style="font-size:12px;color:var(--acc);text-transform:uppercase;letter-spacing:.05em">%s</span><br><a href="/stories/%s">%s</a></li>' % (day, html.escape(sec), f, html.escape(head)))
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

today = datetime.datetime.now().astimezone().strftime('%Y-%m-%d')
urls = [(SITE + '/', today), (SITE + '/archive.html', today), (SITE + '/about.html', today)]
for f in sorted(os.listdir(STORDIR)):
    if f.endswith('.html'):
        m = re.match(r'(\d{4}-\d{2}-\d{2})-', f)
        urls.append(('%s/stories/%s' % (SITE, f), m.group(1) if m else '2026-12-01'))
sm = ('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
      ''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, d) for u, d in urls) + '</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)
print('archive: %d stories, sitemap: %d urls' % (len(items), len(urls)))
