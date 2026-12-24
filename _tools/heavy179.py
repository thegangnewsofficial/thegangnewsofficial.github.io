import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 179,.*?detail: "(.*?)", sources:', app, re.S); assert m, 'detail not found'
detail=m.group(1)
headline="معدل الفقر في مصر يقفز إلى 36.6% في أول مسح منذ 2020"
srcs=[('الجزيرة نت','https://www.aljazeera.net/ebusiness/2026/12/22/%d9%81%d9%8a-%d8%a3%d9%88%d9%84-%d9%85%d8%b3%d8%ad-%d9%85%d9%86%d8%b0-2020-%d9%85%d8%b9%d8%af%d9%84-%d8%a7%d9%84%d9%81%d9%82%d8%b1-%d9%81%d9%8a-%d9%85%d8%b5%d8%b1-%d9%8a%d9%82%d9%81%d8%b2'),
('المصري اليوم','https://www.almasryalyoum.com/news/details/4446489'),
('رويترز (عبر أفريكا نيوز)','https://www.africanews.com/2026/12/23/egypts-poverty-rate-rises-to-366-driven-by-high-inflation-survey/'),
('المنصة','https://almanassa.com/en/news/35661')]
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
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/egypt-poverty-hero.jpg" alt="منظر ليلي لوسط القاهرة وكوبري جامعة الدول العربية على النيل" loading="lazy">'
 '<figcaption>صورة أرشيفية لوسط القاهرة وليست من الحدث. Photo: Wael El Sisi، CC BY-SA 3.0، عبر ويكيميديا كومنز.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">24 Dec 2026, 12:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">المصادر: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>12:
    last=cards[-1]
    s=s[:last.start()]+s[last.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',html.escape(headline)[:30] in s)
