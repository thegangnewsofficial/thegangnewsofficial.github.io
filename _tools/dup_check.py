import subprocess, sys, re
terms=sys.argv[1:]
if not terms: print('usage: dup_check.py term [term...]'); raise SystemExit(2)
log=subprocess.run(['git','log','-p','--','index.html','stories'],capture_output=True,text=True).stdout
hits=[]
cur=None
for line in log.splitlines():
    m=re.match(r'^commit ([0-9a-f]{7,})', line)
    if m: cur=m.group(1)
    if line.startswith('Date:'): cur=cur+' '+line[6:].strip()
    if line.startswith('+'):
        low=line.lower()
        for term in terms:
            i=low.find(term.lower())
            if i>=0:
                hits.append((cur, line[max(0,i-90):i+130].strip()))
                break
print(f'terms: {terms}  hits: {len(hits)}')
for h in hits[:20]: print(h[0], '|', h[1])
raise SystemExit(1 if hits else 0)
