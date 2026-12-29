import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 219,.*?name: "(.*?)", detail: "(.*?)", sources:', app, re.S); assert m
headline=m.group(1); detail=m.group(2)
srcs=[("Anadolu Agency","https://www.aa.com.tr/en/middle-east/iran-s-revolutionary-guard-navy-says-3-tankers-hit-sea-mines-in-strait-of-hormuz/4174120"),
("Arab News (Reuters)","https://www.arabnews.com/middle-east/2-tankers-struck-by-projectiles-near-oman-while-transiting-hormuz-ukmto-says-3018102"),
("NDTV","https://www.ndtv.com/world-news/sailor-killed-in-drone-attack-on-vessel-carrying-17-indian-seafarers-12524483"),
("Al Jazeera","https://www.aljazeera.net/news/liveblog/2026/12/29/%d8%a5%d9%8a%d8%b1%d8%a7%d9%86-%d9%85%d8%a8%d8%a7%d8%b4%d8%b1-%d8%aa%d8%b5%d8%a7%d8%b9%d8%af-%d8%a7%d9%84%d9%87%d8%ac%d9%85%d8%a7%d8%aa-%d9%81%d9%8a-%d9%87%d8%b1%d9%85%d8%b2")]
i=s.find('<section class="hero"'); j=s.find('</section>',i)+len('</section>')
hero=s[i:j]
h_img=re.search(r'<img src="([^"]+)" alt="([^"]*)"',hero)
h_cap=re.search(r'<figcaption[^>]*>(.*?)</figcaption>',hero,re.S).group(1)
h_h3=re.search(r'<h3>(.*?)</h3>',hero,re.S).group(1)
ps=re.findall(r'<p(?: class="[^"]*")?>(.*?)</p>',hero,re.S)
DATE_RE=re.compile(r'^\d{2} [A-Za-z]{3} \d{4}, \d{2}:\d{2} Cairo$')
def plain(p): return html.unescape(re.sub('<[^>]+>','',p)).strip()
h_body=next(p for p in ps if not p.strip().startswith(('Sources','المصادر')) and not DATE_RE.match(plain(p)) and len(plain(p))>150)
h_src=next(p for p in ps if p.strip().startswith(('Sources','المصادر')))
sec=re.search(r'<div class="sec">(.*?)</div>',hero)
card=('<article class="story"><img src="'+h_img.group(1)+'" alt="'+h_img.group(2)+'" loading="lazy"><div class="in"><div class="sec">'
 +(sec.group(1) if sec else 'World')+'</div><h3>'+h_h3+'</h3><p class="cap">'+h_cap+'</p><p>'+h_body+'</p><p class="src">'+h_src+'</p></div></article>')
anchor='<section id="stories">'; assert anchor in s
s=s.replace(anchor,anchor+card,1)
links=', '.join('<a href="%s" rel="noopener">%s</a>'%(u,html.escape(n)) for n,u in srcs)
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/tanker.jpg" alt="A large white crude oil carrier at sea, seen from the bow" loading="lazy">'
 '<figcaption>The crude carrier Hellespont Alhambra at sea. File photo of a tanker, not one of the vessels involved. Photo: PA2 Dan Tremper, US Coast Guard, public domain.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft">29 Dec 2026, 09:05 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">Sources: '+links+'</p></section>')
assert hero in s
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>11:
    for c in cards[11:][::-1]:
        s=s[:c.start()]+s[c.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ts ok','29 Dec 2026, 09:05 Cairo' in s,'headline ok',html.escape(headline)[:40] in s)
