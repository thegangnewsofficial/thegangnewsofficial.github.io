import json, re, sys
SITE='/downloads/gh-site/index.html'
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
def card(it):
    attrs=' lang="ar" dir="rtl"' if it['lang']=='ar' else ''
    if it.get('image'):
        pic=('<figure class="pic"><img src="/photos/flash/%s.jpg" alt="File photo" loading="lazy">'
             '<figcaption dir="ltr">File photo, not from the event. %s</figcaption></figure>')%(it['image'],esc(it['credit']))
    else:
        pic=('<div class="tile" aria-hidden="true"><img src="/logo.jpg" alt="" width="44" height="44">'
             '<span>TheGangNewsOfficial</span></div>')
    srcs=', '.join('<a href="%s" rel="noopener">%s</a>'%(u,esc(n)) for n,u in it['sources'])
    return ('<div class="flash"%s>%s<p class="ft" dir="ltr">%s</p><p><strong>%s</strong>%s</p>'
            '<p class="src">Sources: %s</p></div>')%(attrs,pic,esc(it['time']),esc(it['headline']),esc(it['text']),srcs)
def blocks(s,start,stop):
    out=[];i=s.find('<div class="flash',start)
    while i!=-1 and (stop is None or i<stop):
        depth=0;j=i;end=None
        while True:
            m=re.compile(r'<div\b|</div>').search(s,j)
            if not m: break
            if m.group(0)=='</div>':
                depth-=1
                if depth==0: end=m.end();break
            else: depth+=1
            j=m.end()
        if end is None: break
        out.append((i,end));i=s.find('<div class="flash',end)
    return out
it=json.load(open(sys.argv[1],encoding='utf-8'))
s=open(SITE,encoding='utf-8').read()
i_en=s.find('id="english"');i_ar=s.find('id="arabic"')
if it['lang']=='ar':
    head='<h2>آخر الأخبار بالعربية</h2>';pos=s.find(head)+len(head);start,stop=i_ar,None
else:
    head='<h2>Latest news in English</h2>';pos=s.find(head)+len(head);start,stop=i_en,i_ar
s=s[:pos]+card(it)+s[pos:]
cap=3 if it['lang']=='ar' else 12
bs=blocks(s,start,stop)
if len(bs)>cap:
    for (a,b) in reversed(bs[cap:]): s=s[:a]+s[b:]
open(SITE,'w',encoding='utf-8').write(s)
print('inserted; cards in column now',min(len(bs),cap))
