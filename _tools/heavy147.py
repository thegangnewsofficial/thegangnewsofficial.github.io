import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 147,.*?detail: "(.*?)", sources:', app, re.S); assert m
detail=m.group(1)
headline='Trump ties US troops in South Korea to the trade deficit as Seoul offers investment'
srcs=[('AP','https://apnews.com/article/trump-north-korea-kim-jong-un-55b3f6798eb92913e829684806f891f6'),
('The Guardian','https://www.theguardian.com/world/2026/dec/19/trump-tells-south-korean-president-us-troops-will-be-pulled-unless-trade-deficit-reduced'),
('Korea Herald','https://www.koreaherald.com/article/10974787'),
('Korea JoongAng Daily','https://www.koreajoongangdaily.com/korea/trump-floats-us-troop-withdrawal-as-he-presses-lee-on-defense-costs-trade-deficit/13031258'),
('Anadolu Agency','https://aa.com.tr/en/world/morning-briefing-dec-19-2026/4164362')]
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
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/seoul.jpg" alt="The Seoul skyline seen across the Han River, with high-rise apartment blocks and hills behind the water" loading="lazy">'
 '<figcaption dir="ltr">Seoul, seen across the Han River. File photo, not from Friday&#x27;s summit at Mar-a-Lago. Photo: USAGI_POST / Wikimedia Commons, CC0.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">19 Dec 2026, 12:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">Sources: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
open(IDX,'w',encoding='utf-8').write(s)
print('cards now',len(re.findall(r'<article class="story">',s)))
print('hero ok', headline in s)
