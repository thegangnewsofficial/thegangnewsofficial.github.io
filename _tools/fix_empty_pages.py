import re, json, os, html
APP='/downloads/gn3/src/App.tsx'; ROOT='/downloads/gh-site'
app=open(APP,encoding='utf-8').read()
reg=json.load(open(os.path.join(ROOT,'_tools','slugs.json'),encoding='utf-8'))
stories={}
for m in re.finditer(r'\{ number: (\d+), section: "([^"]*)", name: "(.*?)", detail: "(.*?)", sources: \[(.*?)\] \},', app, re.S):
    srcs=re.findall(r'\["([^"]*)", "([^"]*)"\]', m.group(5))
    stories[html.unescape(m.group(3))]={'detail':m.group(4),'srcs':srcs,'sec':m.group(2)}
fixed=[]
for head,slug in reg.items():
    p=os.path.join(ROOT,'stories',slug+'.html')
    if not os.path.exists(p): continue
    s=open(p,encoding='utf-8').read()
    mm=re.search(r'<p>(.*?)</p><p class="src">(.*?)</p>', s, re.S)
    if not mm or len(mm.group(1).strip())>=40: continue
    st=stories.get(head)
    if not st: 
        print('no App.tsx entry for', head[:40]); continue
    body=html.escape(st['detail'])
    links=', '.join('<a href="%s" rel="noopener">%s</a>'%(u,html.escape(n)) for n,u in st['srcs'])
    s=s[:mm.start()]+'<p>'+body+'</p><p class="src">المصادر: '+links+'</p>'+s[mm.end():]
    open(p,'w',encoding='utf-8').write(s)
    fixed.append(slug)
print('fixed',len(fixed),fixed)
