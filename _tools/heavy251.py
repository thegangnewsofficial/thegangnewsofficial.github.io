import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 251,.*?name: "(.*?)", detail: "(.*?)", sources:', app, re.S); assert m
headline=m.group(1); detail=m.group(2).replace('\\"','"')
srcs=[("العربية","https://www.alarabiya.net/arab-and-world/gulf/2027/01/02/%D8%A7%D9%84%D8%AF%D9%81%D8%A7%D8%B9-%D8%A7%D9%84%D8%B3%D8%B9%D9%88%D8%AF%D9%8A%D8%A9-%D8%AA%D8%AF%D9%85%D9%8A%D8%B1-5-%D8%B5%D9%88%D8%A7%D8%B1%D9%8A%D8%AE-%D8%A8%D8%A7%D9%84%D9%8A%D8%B3%D8%AA%D9%8A%D8%A9-%D8%A7%D8%B7%D9%84%D9%82%D8%AA%D9%87%D8%A7-%D8%A7%D9%8A%D8%B1%D8%A7%D9%86-%D8%A8%D8%A7%D8%AA%D8%AC%D8%A7%D9%87-%D9%85%D8%AD%D8%A7%D9%81%D8%B8%D8%A9-%D8%A7%D9%84%D8%AE%D8%B1%D8%AC-"),("بي بي سي","https://www.bbc.com/news/live/cm9wwgg2vnk9t"),("عربي21","https://arabi21.com/story/1812635/%D8%A7%D9%84%D8%B9%D8%B1%D8%A7%D9%82-%D9%8A%D8%BA%D9%84%D9%82-%D9%85%D8%AC%D8%A7%D9%84%D9%87-%D8%A7%D9%84%D8%AC%D9%88%D9%8A-%D8%A5%D8%AB%D8%B1-%D8%A7%D9%84%D9%87%D8%AC%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D9%85%D8%B1%D9%8A%D9%83%D9%8A%D8%A9-%D8%A7%D9%84%D8%A5%D8%B3%D8%B1%D8%A7%D8%A6%D9%8A%D9%84%D9%8A%D8%A9-%D8%B9%D9%84%D9%89-%D8%A5%D9%8A%D8%B1%D8%A7%D9%86")]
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
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/riyadh-skyline.jpg" alt="أفق مدينة الرياض عند الغروب" loading="lazy">'
 '<figcaption>أفق مدينة الرياض. صورة أرشيفية وليست من الأحداث. الصورة: B.alotaby، CC BY-SA 4.0، عبر ويكيميديا كومنز.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">02 Jan 2027, 05:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">المصادر: '+links+'</p></section>')
assert hero in s
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>11:
    for c in cards[11:][::-1]:
        s=s[:c.start()]+s[c.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ts ok','02 Jan 2027, 05:00 Cairo' in s,'headline ok',html.escape(headline)[:40] in s)
