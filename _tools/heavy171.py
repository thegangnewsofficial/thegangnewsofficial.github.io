import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 171,.*?detail: "(.*?)", sources:', app, re.S); assert m, 'detail not found'
detail=m.group(1)
headline="Peru mudslide on the Interoceanic Highway kills at least 31"
srcs=[('AFP','https://www.afp.com/en/least-31-dead-new-peru-mudslide-linked-el-nino'),
('Associated Press','https://apnews.com/article/peru-landslide-san-gaban-deaths-3c312d4b018f6a3f7376697f5b7a1d28'),
('Andina','https://andina.pe/agencia/noticia-puno-huaico-san-gaban-deja-23-fallecidos-120-heridos-y-afecta-24-km-carretera-1104685.aspx'),
('El Comercio','https://elcomercio.pe/lima/sucesos/tragedia-en-puno-23-fallecidos-tras-caida-de-buses-que-fueron-arrastrados-por-huaico-en-la-carretera-interoceanica-noticia/')]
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
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/peru-slide-hero.jpg" alt="A red steel bridge carrying a paved road through green hills in San Gaban, Peru" loading="lazy">'
 '<figcaption>The Puente Lechemayo bridge in San Gaban, Puno region, on the Interoceanic Highway. File photo, not from the events described. Photo: Amazonia Puno - Madre de Dios, CC BY 2.0, via Wikimedia Commons.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">23 Dec 2026, 12:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">Sources: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>12:
    last=cards[-1]
    s=s[:last.start()]+s[last.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',html.escape(headline)[:40] in s)
