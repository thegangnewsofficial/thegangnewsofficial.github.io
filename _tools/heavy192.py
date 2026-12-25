import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 192,.*?name: "(.*?)", detail: "(.*?)", sources:', app, re.S); assert m, 'detail not found'
headline=m.group(1); detail=m.group(2)
srcs=[("الجزيرة نت","https://www.aljazeera.com/news/liveblog/2026/12/25/iran-war-live-us-says-iran-lying-about-tankers-hitting-mines-in-hormuz"),
("الأناضول","https://www.aa.com.tr/en/middle-east/iran-says-2-tankers-hit-mines-catch-fire-east-of-strait-of-hormuz/4171379"),
("The Defense Post","https://thedefensepost.com/2026/12/25/us-says-iran-is-lying-about-tankers-hitting-mines-in-strait-of-hormuz/"),
("يورونيوز","https://www.euronews.com/2026/12/24/iran-says-four-oil-tankers-hit-sea-mines-and-caught-fire-in-strait-of-hormuz")]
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
 +(sec.group(1) if sec else 'Middle East')+'</div><h3>'+h_h3+'</h3><p class="cap">'+h_cap+'</p><p>'+h_body+'</p><p class="src">'+h_src+'</p></div></article>')
anchor='<section id="stories">'; assert anchor in s
s=s.replace(anchor,anchor+card,1)
links=', '.join('<a href="%s" rel="noopener">%s</a>'%(u,html.escape(n)) for n,u in srcs)
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/hormuz-strait-hero.jpg" alt="صورة بالأقمار الاصطناعية لمضيق هرمز وشبه جزيرة مسندم" loading="lazy">'
 '<figcaption>صورة بالأقمار الاصطناعية لمضيق هرمز وشبه جزيرة مسندم. صورة أرشيفية وليست من الحادث. الصورة: فريق موديس للاستجابة السريعة، مركز جودارد لرحلات الفضاء التابع لوكالة ناسا، ملكية عامة، عبر ويكيميديا كومنز.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft">26 Dec 2026, 01:05 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">المصادر: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>12:
    last=cards[-1]
    s=s[:last.start()]+s[last.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',html.escape(headline)[:40] in s)
