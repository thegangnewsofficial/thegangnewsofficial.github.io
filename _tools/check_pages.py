#!/usr/bin/env python3
"""Refuse to publish headline-only pages.

Fails (exit 1) if any story page or homepage card has an article body under 200
characters of text or no sources line. Run before push.sh.
"""
import re, glob, html, sys
DATE=re.compile(r'^\d{2} [A-Za-z]{3} \d{4}, \d{2}:\d{2} Cairo$')
def strip(t): return html.unescape(re.sub('<[^>]+>', '', t)).strip()

def parts(block):
    ps=re.findall(r'<p(?: class="([^"]*)")?>(.*?)</p>', block, re.S)
    body=next((x for k,x in ps if (k or '')==''), '')
    srcs=max([x for k,x in ps if k=='src'], key=lambda x: len(strip(x)), default='')
    return body, srcs

bad=[]
idx=open('index.html',encoding='utf-8').read()
hero=re.search(r'<section class="hero">(.*?)</section>', idx, re.S)
if hero:
    ps=re.findall(r'<p(?: class="([^"]*)")?>(.*?)</p>', hero.group(1), re.S)
    cands=[x for k,x in ps if (k or '')=='' and not DATE.match(strip(x))]
    body=max(cands, key=lambda x: len(strip(x)), default='')
    srcs=max([x for k,x in ps if (k or '')=='src'], key=lambda x: len(strip(x)), default='')
    if len(strip(body))<200 or len(strip(srcs))<10:
        bad.append(('index.html hero', len(strip(body)), len(strip(srcs))))
for m in re.finditer(r'<article class="story">.*?</article>', idx, re.S):
    head=strip(re.search(r'<h3>(.*?)</h3>', m.group(0), re.S).group(1))
    body, srcs = parts(m.group(0))
    if len(strip(body))<200 or len(strip(srcs))<10:
        bad.append((head[:60], len(strip(body)), len(strip(srcs))))
for f in sorted(glob.glob('stories/*.html')):
    s=open(f,encoding='utf-8').read()
    m=re.search(r'<article class="story".*?</article>', s, re.S)
    if not m:
        bad.append((f,'no article',0)); continue
    body, srcs = parts(m.group(0))
    if len(strip(body))<200 or len(strip(srcs))<10:
        bad.append((f, len(strip(body)), len(strip(srcs))))
if bad:
    print('PAGE CHECK FAILED — %d item(s) would publish without an article body or sources:' % len(bad))
    for b in bad: print('  ', b)
    sys.exit(1)
print('page check OK: homepage hero, %d cards and %d story pages all carry a body and sources'
      % (len(re.findall(r'<article class="story">', idx)), len(glob.glob('stories/*.html'))))

# structural guard: exactly one doctype/head/body and no duplicated head fragment
for tok, want in [('<!doctype html>', 1), ('<head', 1), ('</head>', 1), ('<body', 1),
                  ('<meta charset="utf-8">', 1), ('<title>', 1)]:
    n = idx.count(tok)
    if n != want:
        print('PAGE CHECK FAILED — index.html has %d x %r (expected %d)' % (n, tok, want))
        sys.exit(1)
if idx.count('<html lang="en">') != 1:
    print('PAGE CHECK FAILED — index.html contains a duplicated head fragment')
    sys.exit(1)
