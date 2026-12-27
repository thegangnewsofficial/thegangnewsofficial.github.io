import re, glob, subprocess, html, sys
def strip(t): return html.unescape(re.sub('<[^>]+>', '', t)).strip()
DATE=re.compile(r'^\d{2} [A-Za-z]{3} \d{4}, \d{2}:\d{2} Cairo$')

def hero_map():
    commits=subprocess.run(['git','log','--format=%H','--since=2026-12-20','--','index.html'],
                           capture_output=True,text=True,timeout=180).stdout.split()
    H={}
    for c in commits:
        s=subprocess.run(['git','show',c+':index.html'],capture_output=True,text=True,timeout=60).stdout
        m=re.search(r'<section class="hero">(.*?)</section>',s,re.S)
        if not m: continue
        hb=m.group(1); hm=re.search(r'<h3>(.*?)</h3>',hb,re.S)
        if not hm: continue
        h=strip(hm.group(1))
        if h in H: continue
        ps=re.findall(r'<p(?: class="([^"]*)")?>(.*?)</p>',hb,re.S)
        srcs=next((c for k,c in ps if strip(c).startswith(('Sources','المصادر'))),'')
        if len(strip(srcs))>10: H[h]=srcs
    return H
H=hero_map(); print('hero sources known:',len(H))

def clean_block(block):
    hm=re.search(r'<h3>(.*?)</h3>',block,re.S)
    if not hm: return block,0,0
    h=strip(hm.group(1))
    ps=list(re.finditer(r'<p class="src">(.*?)</p>',block,re.S))
    filled=[m for m in ps if len(strip(m.group(1)))>10]
    empties=[m for m in ps if len(strip(m.group(1)))<=10]
    changed=0
    # drop empties when a filled one exists, or fill the first empty from history
    if filled and empties:
        for m in reversed(empties):
            block=block[:m.start()]+block[m.end():]; changed+=1
    elif not filled:
        srcs=H.get(h,'')
        if not srcs: return block,0,0
        if empties:
            m=empties[0]
            block=block[:m.start()]+'<p class="src">'+srcs+'</p>'+block[m.end():]; changed+=1
        else:
            i=block.find('</div>')
            if i!=-1:
                block=block[:i]+'<p class="src">'+srcs+'</p>'+block[i:]; changed+=1
    return block,changed,(1 if filled else 0)

idx=open('index.html',encoding='utf-8').read(); tot=0
def rep(m):
    global tot
    b,c,_=clean_block(m.group(0)); tot+=c; return b
idx=re.sub(r'<article class="story">.*?</article>',rep,idx,flags=re.S)
open('index.html','w',encoding='utf-8').write(idx)
print('card src fixes:',tot)

bad=[]
for f in sorted(glob.glob('stories/*.html')):
    s=open(f,encoding='utf-8').read()
    art=re.search(r'<article class="story".*?</article>',s,re.S).group(0)
    new,c,_=clean_block(art)
    if c: s=s.replace(art,new,1); open(f,'w',encoding='utf-8').write(s)
    ps=re.findall(r'<p(?: class="([^"]*)")?>(.*?)</p>',new,re.S)
    body=next((x for k,x in ps if k==''),''); srcs=[x for k,x in ps if k=='src']
    if len(strip(body))<200 or not any(len(strip(x))>10 for x in srcs):
        bad.append((f,len(strip(body)),len(srcs)))
print('pages still bad:',len(bad))
for b in bad: print(' ',b)
if bad: sys.exit(1)
