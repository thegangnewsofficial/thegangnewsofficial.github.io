#!/usr/bin/env python3
"""Tell a stale read from a site fault in one line: compare what the CDN serves with the file on disk.

A month-old copy cannot carry today's etag or last-modified. If the served etag/last-modified
match the local file but the body looks old, the stale copy is in the reader's fetching layer,
not on the site.

Usage (from /downloads/gh-site): python3 _tools/freshness.py [url]
Exit 0 = the edge is serving the current build. Exit 1 = it is not (or the check could not run).
"""
import hashlib, os, re, subprocess, sys, time

URL = sys.argv[1] if len(sys.argv) > 1 else 'https://thegangnewsofficial.github.io/'
IDX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'index.html')
local = open(IDX, 'rb').read()
hero = re.search(r'<h3>(.*?)</h3>', open(IDX, encoding='utf-8').read(), re.S)
hero_txt = re.sub(r'\s+', ' ', hero.group(1))[:60] if hero else ''

sep = '?' if '?' not in URL else '&'
out = subprocess.run(['curl', '-sS', '-D', '-', '-o', '/tmp/freshness.html', '--no-sessionid',
                      URL + sep + 'cb=%d' % time.time_ns()], capture_output=True, text=True)
if out.returncode != 0:
    print('could not fetch:', out.stderr.strip()[:200])
    sys.exit(1)
hdrs = out.stdout
def h(name):
    m = re.search(r'^%s:\s*(.+)$' % name, hdrs, re.I | re.M)
    return m.group(1).strip() if m else '-'
body = open('/tmp/freshness.html', 'rb').read()

print('url            ', URL)
m = re.search(r'HTTP/\S+ (\d+)', hdrs)
print('status         ', m.group(1) if m else '-')
for k in ('last-modified', 'etag', 'age', 'cache-control', 'x-cache', 'x-served-by'):
    print('%-15s' % k, h(k))
print('served bytes   ', len(body))
print('local bytes    ', len(local))
print('local sha256   ', hashlib.sha256(local).hexdigest()[:16])
print('served sha256  ', hashlib.sha256(body).hexdigest()[:16])
print('hero on disk   ', hero_txt)
print('hero in served ', 'yes' if hero_txt and hero_txt.split('&')[0][:40] in body.decode('utf-8', 'ignore') else 'NO')
same = hashlib.sha256(local).hexdigest() == hashlib.sha256(body).hexdigest()
print('VERDICT        ', 'edge serves the current build' if same else 'edge differs from disk: either the deploy is still propagating, or a cache in front is serving an older object')
sys.exit(0 if same else 1)
