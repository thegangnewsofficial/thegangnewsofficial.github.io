import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 150,.*?detail: "(.*?)", sources:', app, re.S); assert m
detail=m.group(1)
headline='Russian drones turn Kramatorsk into a kill zone as its last residents hold on'
srcs=[('AP','https://apnews.com/article/russia-ukraine-war-drones-civilians-kramatorsk-front-9b87764335c5c5020e77283813c752ee'),
('Hromadske','https://hromadske.ua/en/war/275803-a-city-that-lives-five-hours-a-day-inside-ukraines-frontline-kramatorsk')]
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
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/kramatorsk.jpg" alt="A night aerial view of the central square and Palace of Culture in Kramatorsk, with a lit fountain and streets around it" loading="lazy">'
 '<figcaption dir="ltr">The central square of Kramatorsk in July 2020, before the war reached the city. File photo, not from this week. Photo: Konstantin Brizhnichenko / Wikimedia Commons, CC BY-SA 4.0.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">19 Dec 2026, 21:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">Sources: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',headline in s)
