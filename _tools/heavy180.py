import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 180,.*?detail: "(.*?)", sources:', app, re.S); assert m, 'detail not found'
detail=m.group(1)
headline="الإمارات دبي الوطني يستحوذ على حصة أغلبية في دبي الإسلامي بصفقة أسهم بقيمة 4.8 مليار دولار"
srcs=[("وام","https://www.wam.ae/en/article/c3wagde-emirates-nbd-signs-purchase-agreement-acquire"),
("بلومبرغ","https://news.bloomberglaw.com/mergers-and-acquisitions/dubai-deepens-bank-shakeup-with-4-8-billion-emirates-nbd-deal"),
("ذا ناشيونال","https://www.thenationalnews.com/business/banking/2026/12/23/dubai-consolidates-banks-as-emirates-nbd-moves-to-take-majority-stake-in-dib/")]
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
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/dubai-banks-hero.jpg" alt="منظر جوي لأبراج دبي والطرق السريعة في وسط المدينة" loading="lazy">'
 '<figcaption>صورة أرشيفية لوسط دبي وليست من الحدث. Photo: pelican، CC BY-SA 2.0، عبر ويكيميديا كومنز.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">24 Dec 2026, 15:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">المصادر: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>12:
    last=cards[-1]
    s=s[:last.start()]+s[last.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',html.escape(headline)[:30] in s)
