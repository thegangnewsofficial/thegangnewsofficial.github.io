import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 156,.*?detail: "(.*?)", sources:', app, re.S); assert m, 'detail not found'
detail=m.group(1)
headline="Hezbollah fills central Beirut and the presidency answers back as the standoff with the state deepens"
srcs=[('BBC','https://www.bbc.com/news/articles/cq3dd9xlz8x9o'),
('Al Jazeera','https://www.aljazeera.com/news/2026/12/20/hezbollah-rallies-near-government-hq-as-lebanon-power-struggle-intensifies'),
('AP','https://apnews.com/article/hezbollah-lebanon-beirut-israel-1a1f0f8a5976e4c25bc5ad5976f13bb8'),
('Sky News Arabia','https://www.skynewsarabia.com/middle-east/1912477-%D8%A7%D9%84%D8%B1%D8%A6%D8%A7%D8%B3%D8%A9-%D8%A7%D9%84%D9%84%D8%A8%D9%86%D8%A7%D9%86%D9%8A%D8%A9-%D8%AA%D8%B1%D8%AF-%D9%82%D8%A7%D8%B3%D9%85-%D9%88%D8%AA%D8%B1%D9%81%D8%B6-%D8%A7%D9%84%D8%AA%D8%AE%D9%88%D9%8A%D9%86-%D9%88%D8%A7%D9%84%D8%AA%D9%87%D8%AF%D9%8A%D8%AF'),
('Annahar','https://www.annahar.com/lebanon/376903/%D8%B1%D8%A6%D8%A7%D8%B3%D8%A9-%D8%A7%D9%84%D8%AC%D9%85%D9%87%D9%88%D8%B1%D9%8A%D8%A9-%D8%A7%D9%84%D9%84%D8%A8%D9%86%D8%A7%D9%86%D9%8A%D8%A9-%D8%AA%D8%B1%D8%AF-%D8%B9%D9%84%D9%89-%D9%86%D8%B9%D9%8A%D9%85-%D9%82%D8%A7%D8%B3%D9%85-%D8%B9%D9%88%D9%86-%D9%84%D8%A7-%D9%8A%D8%AA%D9%84%D9%82%D9%89-%D8%A3%D9%88%D8%A7%D9%85%D8%B1-%D9%85%D9%86-%D8%A3%D8%AD%D8%AF'),
('Al Arabiya','https://www.alarabiya.net/arab-and-world/2026/12/20/%D9%84%D8%A8%D9%86%D8%A7%D9%86-%D9%85%D9%82%D8%AA%D9%84-%D8%B4%D8%AE%D8%B5-%D9%88%D8%A7%D8%B5%D8%A7%D8%A8%D8%A9-%D8%A7%D8%AE%D8%B1%D9%8A%D9%86-%D8%A8%D8%A7%D8%B7%D9%84%D8%A7%D9%82-%D9%86%D8%A7%D8%B1-%D8%A8%D9%85%D9%86%D8%B7%D9%82%D8%A9-%D8%A7%D9%84%D9%83%D9%88%D9%84%D8%A7-%D8%A8%D8%A8%D9%8A%D8%B1%D9%88%D8%AA')]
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
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/beirut-serail.jpg" alt="The Grand Serail, the Lebanese government palace, seen from below against a clear sky" loading="lazy">'
 '<figcaption dir="ltr">The Grand Serail, Lebanon&rsquo;s government palace in central Beirut, where Sunday&rsquo;s rally was held nearby. File photo, not from the rally. Photo: Pjposullivan1, CC BY-SA 2.0, via Wikimedia Commons.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">20 Dec 2026, 21:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">Sources: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>12:
    last=cards[-1]
    s=s[:last.start()]+s[last.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',html.escape(headline)[:40] in s)
