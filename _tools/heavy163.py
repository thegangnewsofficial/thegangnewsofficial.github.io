import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 163,.*?detail: "(.*?)", sources:', app, re.S); assert m, 'detail not found'
detail=m.group(1)
headline="إيران تغلق مؤسساتها الثلاثاء في ثالث تعطيل شامل خلال شهر وسط أزمة غاز غير مسبوقة"
srcs=[('بي بي سي','https://www.bbc.com/news/articles/cmx2254qlqpvo'),
('التلفزيون العربي','https://www.alaraby.com/news/%D8%A3%D8%B2%D9%85%D8%A9-%D8%A7%D9%84%D8%B7%D8%A7%D9%82%D8%A9-%D8%AA%D8%B6%D8%B1%D8%A8-%D8%A5%D9%8A%D8%B1%D8%A7%D9%86-%D8%A5%D8%BA%D9%84%D8%A7%D9%82-%D8%A7%D9%84%D9%85%D8%A4%D8%B3%D8%B3%D8%A7%D8%AA-%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D9%8A%D8%A9-%D9%8A%D9%88%D9%85-%D8%A7%D9%84%D8%AB%D9%84%D8%A7%D8%AB%D8%A7%D8%A1'),
('إيران إنترناشونال','https://www.iranintl.com/ar/202612204677'),
('فوكس نيوز','https://www.foxnews.com/world/iran-orders-third-nationwide-shutdown-energy-shortages-gas-crisis-spark-blackouts')]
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
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/tehran-hero.jpg" alt="أفق مدينة طهران مع جبال البرز في الخلفية" loading="lazy">'
 '<figcaption dir="rtl">أفق طهران وجبال البرز. صورة أرشيفية وليست من الحدث. الصورة: Ninara، رخصة CC BY-SA 3.0، عبر ويكيميديا كومنز.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">22 Dec 2026, 09:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">Sources: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>12:
    last=cards[-1]
    s=s[:last.start()]+s[last.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',html.escape(headline)[:40] in s)
