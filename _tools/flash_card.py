from pathlib import Path
from html import escape as e
from urllib.parse import urlsplit
from datetime import datetime
from zoneinfo import ZoneInfo
import json, re, sys

cfg=json.loads(Path(sys.argv[1]).read_text()); lang=cfg['lang']; assert lang in ('en','ar')
src_pairs=[tuple(s) for s in cfg['sources']]
assert 2<=len(src_pairs)<=3, len(src_pairs)
for label,url in src_pairs:
    u=urlsplit(url); assert u.scheme=='https' and u.hostname and not u.username and not u.password, url
    assert label.strip(), url
p=Path('index.html'); old=p.read_text()
assert cfg['headline'] not in old
rtl=' dir="rtl"' if lang=='ar' else ''; ltr=' dir="ltr"' if rtl else ''
head=f'<div class="flash" lang="{lang}"{rtl}>'
start=old.index(head) if lang=='en' else old.index('<h2>آخر الأخبار بالعربية</h2>\n')+len('<h2>آخر الأخبار بالعربية</h2>\n')
end=old.index('<section id="arabic"',start) if lang=='en' else old.index('</section>',start)
r=old[start:end]; matches=list(re.finditer(re.escape(head)+r'.*?</p>\n</div>\n',r,re.S)); assert len(matches)>=6, len(matches)
media='<div class="tile" aria-hidden="true">\n<img src="/logo.jpg" alt="" width="44" height="44">\n<span>TheGangNewsOfficial</span>\n</div>'
if 'image' in cfg:
    img, alt, caption=cfg['image']; assert re.fullmatch(r'photos/[a-zA-Z0-9.-]+', img) and Path(img).is_file()
    extra=''
    if 'image_license_url' in cfg:
        licence=cfg['image_license_url']; assert urlsplit(licence).scheme=='https' and urlsplit(licence).hostname=='creativecommons.org'
        extra=f' <a href="{e(licence)}" rel="noopener">License</a>.'
    media=f'<figure class="pic"><img src="/{img}" alt="{e(alt)}" loading="lazy"><figcaption>{e(caption)}{extra}</figcaption></figure>'
links=', '.join(f'<a href="{e(u)}" rel="noopener">{e(n)}</a>' for n,u in src_pairs)
stamp=datetime.now(ZoneInfo('Africa/Cairo')).strftime('%d %b %Y, %H:%M Cairo')
src='Sources' if lang=='en' else 'المصادر'
card=f'{head}\n{media}\n<p class="ft"{ltr}>{stamp}</p>\n<p>\n<strong>{e(cfg["headline"])}</strong> {e(cfg["body"])}\n</p>\n<p class="src"{ltr}>{src}: {links}</p>\n</div>\n'
last=matches[-1]
new=old[:start]+card+r[:last.start()]+r[last.end():]+old[end:]
for token in ['class="flash" lang="en"','class="flash" lang="ar"','<article class="story">','<section']:
    assert new.count(token)==old.count(token),(token,old.count(token),new.count(token))
assert new.count('<div')==new.count('</div>')
assert new.count(e(cfg['headline']))==1
p.write_text(new)
print(cfg['headline'])
