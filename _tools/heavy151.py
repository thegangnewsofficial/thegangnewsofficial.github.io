import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 151,.*?detail: "(.*?)", sources:', app, re.S); assert m
detail=m.group(1)
headline='Jordan executes nine people convicted over the Karak church attack and other cases'
srcs=[('Ammon','https://www.ammonnews.net/article/1053738'),
('Roya News','https://royanews.tv/news/403903'),
('Al Jazeera','https://www.aljazeera.net/politics/2026/12/19/9-%d9%85%d8%af%d8%a7%d9%86%d9%8a%d9%86-%d9%8a%d9%88%d8%a7%d8%ac%d9%87%d9%88%d9%86-%d8%a7%d9%84%d8%a5%d8%b9%d8%af%d8%a7%d9%85-%d9%81%d9%8a-%d8%a7%d9%84%d8%a3%d8%b1%d8%af%d9%86')]
i=s.find('<section class="hero"'); j=s.find('</section>',i)+len('</section>')
hero=s[i:j]
h_img=re.search(r'<img src="([^"]+)" alt="([^"]*)"',hero)
h_cap=re.search(r'<figcaption[^>]*>(.*?)</figcaption>',hero,re.S).group(1)
h_h3=re.search(r'<h3>(.*?)</h3>',hero,re.S).group(1)
ps=re.findall(r'<p(?: class="[^"]*")?>(.*?)</p>',hero,re.S)
h_body=next(p for p in ps if not p.strip().startswith('Sources'))
h_src=next(p for p in ps if p.strip().startswith('Sources'))
sec=re.search(r'<div class="sec">(.*?)</div>',hero)
card=('<article class="story"><img src="'+h_img.group(1)+'" alt="'+h_img.group(2)+'" loading="lazy"><div class="in"><div class="sec">'
 +(sec.group(1) if sec else 'World')+'</div><h3>'+h_h3+'</h3><p class="cap">'+h_cap+'</p><p>'+h_body+'</p><p class="src">'+h_src+'</p></div></article>')
anchor='<section id="stories">'; assert anchor in s
s=s.replace(anchor,anchor+card,1)
links=', '.join('<a href="%s" rel="noopener">%s</a>'%(u,html.escape(n)) for n,u in srcs)
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/kerak.jpg" alt="The Crusader castle of Karak on its hill above the town, seen from a distance at sunset" loading="lazy">'
 '<figcaption dir="ltr">The castle of Karak in southern Jordan, seen from outside the town. File photo, not from the events in this story. Photo: Justwiki, CC0, via Wikimedia Commons.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">20 Dec 2026, 00:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">Sources: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',headline in s)
