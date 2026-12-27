import re, glob, subprocess, html, os, sys
def strip(t): return html.unescape(re.sub('<[^>]+>', '', t)).strip()
DATE=re.compile(r'^\d{2} [A-Za-z]{3} \d{4}, \d{2}:\d{2} Cairo$')

def hero_map():
    commits=subprocess.run(['git','log','--format=%H','--since=2026-12-20','--','index.html'],
                           capture_output=True,text=True,timeout=180).stdout.split()
    heroes={}
    for c in commits:
        s=subprocess.run(['git','show',c+':index.html'],capture_output=True,text=True,timeout=60).stdout
        m=re.search(r'<section class="hero">(.*?)</section>',s,re.S)
        if not m: continue
        hb=m.group(1)
        hm=re.search(r'<h3>(.*?)</h3>',hb,re.S)
        if not hm: continue
        h=strip(hm.group(1))
        if h in heroes: continue
        ps=re.findall(r'<p(?: class="([^"]*)")?>(.*?)</p>',hb,re.S)
        srcs=next((c for k,c in ps if strip(c).startswith(('Sources','المصادر'))),'')
        cands=[c for k,c in ps if k=='' and len(strip(c))>150 and not DATE.match(strip(c))]
        body=max(cands,key=lambda c:len(strip(c))) if cands else ''
        if len(strip(body))>150 and len(strip(srcs))>10:
            heroes[h]=(body,srcs)
    return heroes

H=hero_map()
print('heroes with body+sources:',len(H))

def fix_block(block):
    ps=list(re.finditer(r'<p(?: class="([^"]*)")?>(.*?)</p>',block,re.S))
    if not ps: return block,False
    srcs_p=next((m for m in ps if strip(m.group(2)).startswith(('Sources','المصادر'))),None)
    body_p=next((m for m in ps if (m.group(1) or '')=='' and len(strip(m.group(2)))<150),None)
    if body_p is None: return block,False
    hm=re.search(r'<h3>(.*?)</h3>',block,re.S)
    if not hm: return block,False
    h=strip(hm.group(1))
    if h not in H: return block,False
    body,srcs=H[h]
    out=block[:body_p.start()]+'<p>'+body+'</p>'+block[body_p.end():]
    if srcs_p is not None:
        # recompute offsets after replacement
        ps2=list(re.finditer(r'<p(?: class="([^"]*)")?>(.*?)</p>',out,re.S))
        sp=next((m for m in ps2 if strip(m.group(2)).startswith(('Sources','المصادر'))),None)
        if sp is not None and len(strip(sp.group(2)))<10:
            out=out[:sp.start()]+'<p class="src">'+srcs+'</p>'+out[sp.end():]
    else:
        # no sources paragraph at all: add after body
        i=out.find('</div></article>')
        if i!=-1: out=out[:i]+'<p class="src">'+srcs+'</p>'+out[i:]
    return out,True

# 1. homepage cards
idx=open('index.html',encoding='utf-8').read()
n=0
def rep(m):
    global n
    blk,ok=fix_block(m.group(0))
    if ok: n+=1
    return blk
idx2=re.sub(r'<article class="story">.*?</article>',rep,idx,flags=re.S)
open('index.html','w',encoding='utf-8').write(idx2)
print('cards fixed on homepage:',n)

# 2. story pages
fixed=0; still=[]
for f in sorted(glob.glob('stories/*.html')):
    s=open(f,encoding='utf-8').read()
    art=re.search(r'<article class="story".*?</article>',s,re.S).group(0)
    ps=re.findall(r'<p(?: class="([^"]*)")?>(.*?)</p>',art,re.S)
    body=next((c for k,c in ps if k==''),''); srcs=next((c for k,c in ps if k=='src'),'')
    if len(strip(body))>=200 and len(strip(srcs))>=10:
        continue
    new,ok=fix_block(art)
    if ok:
        s=s.replace(art,new,1)
        # refresh description metadata from the real body
        b=strip(re.search(r'<p>(.*?)</p>',new,re.S).group(1))
        desc=html.escape(b[:180].rsplit(' ',1)[0]+'.')
        s=re.sub(r'<meta name="description" content="[^"]*"','<meta name="description" content="'+desc+'"',s,1)
        s=re.sub(r'<meta property="og:description" content="[^"]*"','<meta property="og:description" content="'+desc+'"',s,1)
        s=re.sub(r'"description": "[^"]*"','"description": "'+desc+'"',s,1)
        open(f,'w',encoding='utf-8').write(s)
        fixed+=1
    else:
        still.append(f)
print('story pages fixed:',fixed)
if still:
    print('STILL BROKEN:'); [print('  ',x) for x in still]

# 3. verify
bad=0
for f in sorted(glob.glob('stories/*.html')):
    s=open(f,encoding='utf-8').read()
    art=re.search(r'<article class="story".*?</article>',s,re.S).group(0)
    ps=re.findall(r'<p(?: class="([^"]*)")?>(.*?)</p>',art,re.S)
    body=next((c for k,c in ps if k==''),''); srcs=next((c for k,c in ps if k=='src'),'')
    if len(strip(body))<200 or len(strip(srcs))<10:
        bad+=1; print('BAD',f,len(strip(body)),len(strip(srcs)))
print('remaining bad pages:',bad)
if bad: sys.exit(1)
