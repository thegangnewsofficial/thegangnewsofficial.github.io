import re, html

IDX = '/downloads/gh-site/index.html'
APP = '/downloads/gn3/src/App.tsx'

s = open(IDX, encoding='utf-8').read()
app = open(APP, encoding='utf-8').read()

# story 146 detail from the File source
m = re.search(r'number: 146,.*?detail: "(.*?)", sources:', app, re.S)
assert m, 'story 146 not found'
detail = m.group(1)
headline = 'The UN fails to agree on a new secretary-general and turns to a two-month caretaker'
srcs = [('AP', 'https://apnews.com/article/un-secretary-general-caretaker-guterres-cb05abe0f85a96b4f96c03bd8e9c9361'),
        ('Al Jazeera', 'https://www.aljazeera.com/news/2026/12/19/un-to-appoint-caretaker-leader-after-failing-to-pick-new-secretary-general'),
        ('Devex', 'https://www.devex.com/news/un-powers-propose-interim-leader-as-race-to-succeed-guterres-stalls-114163')]

# ---- 1) turn the current hero into a story card ----
i = s.find('<section class="hero"')
j = s.find('</section>', i) + len('</section>')
hero = s[i:j]

h_img = re.search(r'<img src="([^"]+)" alt="([^"]*)"', hero)
h_cap = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', hero, re.S).group(1)
h_h3 = re.search(r'<h3>(.*?)</h3>', hero, re.S).group(1)
ps = re.findall(r'<p(?: class="[^"]*")?>(.*?)</p>', hero, re.S)
h_body = next(p for p in ps if not p.strip().startswith('Sources'))
h_src = next(p for p in ps if p.strip().startswith('Sources'))

card = ('<article class="story"><img src="' + h_img.group(1) + '" alt="' + h_img.group(2) +
        '" loading="lazy"><div class="in"><div class="sec">Asia Pacific</div><h3>' + h_h3 +
        '</h3><p class="cap">' + h_cap + '</p><p>' + h_body + '</p><p class="src">' + h_src +
        '</p></div></article>')

anchor = '<section id="stories">'
assert anchor in s
s = s.replace(anchor, anchor + card, 1)

# ---- 2) new hero for story 146 ----
links = ', '.join('<a href="%s" rel="noopener">%s</a>' % (u, html.escape(n)) for n, u in srcs)
new_hero = ('<section class="hero"><figure class="pic"><img src="/photos/unga.jpg" alt="The General Assembly Hall of '
            'the United Nations in New York, seen from the gallery with delegates seated below" loading="lazy">'
            '<figcaption dir="ltr">The UN General Assembly Hall in New York. File photo, not from Friday&#x27;s '
            'consultations. Photo: Basil D Soufi / Wikimedia Commons, CC BY-SA 3.0.</figcaption></figure>'
            '<span class="badge">TOP STORY</span><p class="ft" dir="ltr">19 Dec 2026, 09:00 Cairo</p>'
            '<h3>' + html.escape(headline) + '</h3><p>' + html.escape(detail) + '</p>'
            '<p class="src">Sources: ' + links + '</p></section>')

s = s.replace(hero, new_hero, 1)

# ---- 3) drop the duplicated ECB card (second copy) ----
arts = list(re.finditer(r'<article class="story">.*?</article>', s, re.S))
ecb = [a for a in arts if 'ecb-raises-interest-rates-for-the-third-time' in a.group(0)]
assert len(ecb) == 2, len(ecb)
s = s[:ecb[1].start()] + s[ecb[1].end():]

open(IDX, 'w', encoding='utf-8').write(s)
print('cards now', len(re.findall(r'<article class="story">', s)))
print('hero has 146 headline:', headline in s)
print('detail count', s.count(html.escape(detail)[:60]))
