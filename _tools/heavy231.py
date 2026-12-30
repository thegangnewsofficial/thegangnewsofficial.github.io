import re, html
IDX='/downloads/gh-site/index.html'; APP='/downloads/gn3/src/App.tsx'
s=open(IDX,encoding='utf-8').read(); app=open(APP,encoding='utf-8').read()
m=re.search(r'number: 231,.*?name: "(.*?)", detail: "(.*?)", sources:', app, re.S); assert m
headline=m.group(1); detail=m.group(2).replace('\\"','"')
srcs=[("AP","https://apnews.com/article/russia-ukraine-war-attack-prisoner-swap-ceasefire-d0b8232d8d353420dae9849ba5166116"),
("France 24","https://www.france24.com/en/europe/20261230-russia-and-ukraine-swap-350-pows-each-ahead-brief-new-year-ceasefire"),
("Kyiv Independent","https://kyivindependent.com/ukraine-russia-swap-350-pows-each-in-first-stage-of-new-years-exchange/"),
("TASS","https://tass.com/politics/2243493")]
i=s.find('<section class="hero"'); j=s.find('</section>',i)+len('</section>')
hero=s[i:j]
h_img=re.search(r'<img src="([^"]+)" alt="([^"]*)"',hero)
h_cap=re.search(r'<figcaption[^>]*>(.*?)</figcaption>',hero,re.S).group(1)
h_h3=re.search(r'<h3>(.*?)</h3>',hero,re.S).group(1)
ps=re.findall(r'<p(?: class="[^"]*")?>(.*?)</p>',hero,re.S)
DATE_RE=re.compile(r'^\d{2} [A-Za-z]{3} \d{4}, \d{2}:\d{2} Cairo$')
def plain(p): return html.unescape(re.sub('<[^>]+>','',p)).strip()
h_body=next(p for p in ps if not p.strip().startswith(('Sources','المصادر')) and not DATE_RE.match(plain(p)) and len(plain(p))>150)
h_src=next(p for p in ps if p.strip().startswith(('Sources','المصادر')))
sec=re.search(r'<div class="sec">(.*?)</div>',hero)
card=('<article class="story"><img src="'+h_img.group(1)+'" alt="'+h_img.group(2)+'" loading="lazy"><div class="in"><div class="sec">'
 +(sec.group(1) if sec else 'World')+'</div><h3>'+h_h3+'</h3><p class="cap">'+h_cap+'</p><p>'+h_body+'</p><p class="src">'+h_src+'</p></div></article>')
anchor='<section id="stories">'; assert anchor in s
s=s.replace(anchor,anchor+card,1)
links=', '.join('<a href="%s" rel="noopener">%s</a>'%(u,html.escape(n)) for n,u in srcs)
new_hero=('<section class="hero"><figure class="pic"><img src="/photos/noviyarylovychi.jpg" alt="The canopy of a border checkpoint with the Ukrainian coat of arms" loading="lazy">'
 '<figcaption>The Novi Yarylovychi checkpoint on Ukraine\'s border with Belarus. File photo, not from Wednesday\'s exchange. Photo: Дар Ветер, CC BY-SA 3.0, via Wikimedia Commons.</figcaption></figure>'
 '<span class="badge">TOP STORY</span><p class="ft">30 Dec 2026, 18:00 Cairo</p><h3>'+html.escape(headline)+'</h3><p>'+html.escape(detail)+'</p><p class="src">Sources: '+links+'</p></section>')
assert hero in s
s=s.replace(hero,new_hero,1)
cards=list(re.finditer(r'<article class="story">.*?</article>',s,re.S))
print('cards before trim',len(cards))
if len(cards)>11:
    for c in cards[11:][::-1]:
        s=s[:c.start()]+s[c.end():]
open(IDX,'w',encoding='utf-8').write(s)
print('cards',len(re.findall(r'<article class="story">',s)),'hero ts ok','30 Dec 2026, 18:00 Cairo' in s,'headline ok',html.escape(headline)[:40] in s)
