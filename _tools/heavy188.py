import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 188,.*?name: "(.*?)", detail: "(.*?)", sources:', app, re.S); assert m, 'detail not found'
headline=m.group(1); detail=m.group(2)
srcs=[("الجزيرة نت","https://www.aljazeera.net/news/2026/12/25/%d8%a5%d8%b1%d9%87%d8%a7%d8%a8-%d9%84%d8%a7-%d9%8a%d8%b9%d8%b1%d9%81-%d8%a7%d9%84%d8%a3%d8%b9%d9%8a%d8%a7%d8%af-%d9%82%d8%b5%d9%81-%d8%a5%d8%b3%d8%b1%d8%a7%d8%a6%d9%8a%d9%84%d9%8a"),
("WION نقلاً عن أسوشيتد برس","https://www.wionews.com/world/israel-strikes-gaza-near-holy-family-church-christmas-eve-1798175141434"),
("Vatican Report","https://www.vaticanreport.com/articolo/gaza-israeli-strike-near-holy-family-church-on-christmas-eve-ap-reports-5778?lang=en")]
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
 +(sec.group(1) if sec else 'World')+'</div><h3>'+h_h3+'</h3><p class="cap">'+h_cap+'</p><p>'+h_body+'</p><p class="src">'+h_src+'</p></div></article>')
anchor='<section id="stories">'; assert anchor in s
s=s.replace(anchor,anchor+card,1)
links=', '.join('<a href="%s" rel="noopener">%s</a>'%(u,html.escape(n)) for n,u in srcs)
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/holy-family-gaza-hero.jpg" alt="واجهة كنيسة العائلة المقدسة الكاثوليكية في مدينة غزة" loading="lazy">'
 '<figcaption>كنيسة العائلة المقدسة الكاثوليكية في مدينة غزة. صورة أرشيفية وليست من الحدث. الصورة: دان بالراز / ويكيميديا كومنز، رخصة CC BY-SA 4.0.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft">25 Dec 2026, 14:45 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">المصادر: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>12:
    last=cards[-1]
    s=s[:last.start()]+s[last.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',html.escape(headline)[:40] in s)
