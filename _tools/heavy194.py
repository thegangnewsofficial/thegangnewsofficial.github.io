import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 194,.*?name: "(.*?)", detail: "(.*?)", sources:', app, re.S); assert m, 'detail not found'
headline=m.group(1); detail=m.group(2)
srcs=[("الجزيرة نت","https://www.aljazeera.net/news/2026/12/26/%d9%85%d9%82%d8%aa%d9%84-24-%d8%ac%d9%86%d8%af%d9%8a%d8%a7-%d8%aa%d8%b4%d8%a7%d8%af%d9%8a%d8%a7-%d9%88%d8%a5%d8%b5%d8%a7%d8%a8%d8%a9-114-%d9%81%d9%8a-%d9%87%d8%ac%d9%88%d9%85"),
("لو موند / وكالة الصحافة الفرنسية","https://www.lemonde.fr/afrique/article/2026/12/26/tchad-plusieurs-militaires-tues-lors-d-une-attaque-de-boko-haram-emmanuel-macron-denonce-un-nouvel-acte-de-terrorisme_6825361_3212.html"),
("شينخوا","https://english.news.cn/20261226/fe9d429558144eb5a103142b701d477c/c.html"),
("ذا ديفينس بوست","https://thedefensepost.com/2026/12/25/chad-says-56-soldiers-killed-in-boko-haram-attack-near-niger-border/")]
i=s.find('<section class="hero"'); j=s.find('</section>',i)+len('</section>')
hero=s[i:j]
h_img=re.search(r'<img src="([^"]+)" alt="([^"]*)"',hero)
h_cap=re.search(r'<figcaption[^>]*>(.*?)</figcaption>',hero,re.S).group(1)
h_h3=re.search(r'<h3>(.*?)</h3>',hero,re.S).group(1)
ps=re.findall(r'<p(?: class="[^"]*")?>(.*?)</p>',hero,re.S)
h_body=next(p for p in ps if not p.strip().startswith('Sources') and not p.strip().startswith('المصادر'))
h_src=next(p for p in ps if p.strip().startswith('Sources') or p.strip().startswith('المصادر'))
sec=re.search(r'<div class="sec">(.*?)</div>',hero)
card=('<article class="story"><img src="'+h_img.group(1)+'" alt="'+h_img.group(2)+'" loading="lazy"><div class="in"><div class="sec">'
 +(sec.group(1) if sec else 'Africa')+'</div><h3>'+h_h3+'</h3><p class="cap">'+h_cap+'</p><p>'+h_body+'</p><p class="src">'+h_src+'</p></div></article>')
anchor='<section id="stories">'; assert anchor in s
s=s.replace(anchor,anchor+card,1)
links=', '.join('<a href="%s" rel="noopener">%s</a>'%(u,html.escape(n)) for n,u in srcs)
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/lake-chad-shore.jpg" alt="شاطئ بحيرة تشاد" loading="lazy">'
 '<figcaption>شاطئ بحيرة تشاد. صورة أرشيفية وليست من الهجوم. الصورة: Coolthoom1 / ويكيميديا كومنز، رخصة CC BY-SA 4.0.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft">26 Dec 2026, 07:50 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">المصادر: '+links+'</p></section>')
assert hero in s
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>12:
    last=cards[-1]
    s=s[:last.start()]+s[last.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',html.escape(headline)[:40] in s)
