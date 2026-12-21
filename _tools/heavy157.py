import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 157,.*?detail: "(.*?)", sources:', app, re.S); assert m, 'detail not found'
detail=m.group(1)
headline="Senate passes sweeping AI chip export controls as the Nvidia scandal reshapes Washington"
srcs=[('CNBC','https://www.cnbc.com/2026/12/20/senate-passed-chip-export-control-bills-nvidia-scandal-china.html'),
('Politico','https://www.politico.com/news/2026/12/20/senate-passes-chip-curbs-targeting-nvidia-at-11th-hour-01222266'),
('AFP','https://www.afp.com/en/us-senate-passes-chip-export-restrictions-wake-nvidia-scandal'),
('The Hill','https://thehill.com/policy/technology/6293375-senate-passes-ai-chip-export-controls/'),
('Reuters','https://www.staradvertiser.com/2026/12/20/breaking-news/u-s-senate-passes-export-control-legislation-amid-nvidia-concerns/'),
('Washington Post','https://www.washingtonpost.com/politics/2026/12/20/senate-passes-chip-export-control-bill-wake-nvidia-controversy/')]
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
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/capitol-noclip.jpg" alt="The United States Capitol in Washington, its dome rising above the building against a clear blue sky" loading="lazy">'
 '<figcaption dir="ltr">The US Capitol in Washington. File photo, not from this week&rsquo;s vote. Photo: Noclip, public domain, via Wikimedia Commons.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">21 Dec 2026, 09:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">Sources: '+links+'</p></section>')
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>12:
    last=cards[-1]
    s=s[:last.start()]+s[last.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ok',html.escape(headline)[:40] in s)
