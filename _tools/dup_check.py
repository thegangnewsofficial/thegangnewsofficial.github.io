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
    if line.startswith('+') and any(t.lower() in line.lower() for t in terms):
        hits.append((cur, line.strip()[:180]))
print(f'terms: {terms}  hits: {len(hits)}')
for h in hits[:20]: print(h[0], '|', h[1])
raise SystemExit(1 if hits else 0)
