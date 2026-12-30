import json, re, sys
from pathlib import Path
from urllib.parse import urlsplit
outlets=json.loads(Path('_tools/outlets.json').read_text())
def norm(s): return re.sub(r'\s+',' ',s).strip()
h=Path('index.html').read_text()
bad=[]; unmapped=set(); n=0
for m in re.finditer(r'<p class="src"[^>]*>(.*?)</p>', h, re.S):
    head=re.sub(r'<[^>]+>','',m.group(1).split('<a ')[0]).strip()
    if not (head.startswith('Sources:') or head.startswith('المصادر:')): continue
    pairs=re.findall(r'<a href="(https://[^"]+)"[^>]*>([^<]*)</a>', m.group(1))
    n+=1
    if len(pairs)<2: bad.append(('too few sources', m.group(1)[:120]))
    for url,label in pairs:
        lab=norm(label); host=urlsplit(url).hostname or ''
        if urlsplit(url).path in ('','/'):
            bad.append(('bare homepage link, not an article', url)); continue
        allowed=outlets.get(lab)
        if allowed is None: unmapped.add(lab); continue
        if host not in allowed: bad.append((f'{lab} -> {host} (expected {allowed})', url))
print(f'source lines: {n}, mismatches: {len(bad)}, unmapped labels: {len(unmapped)}')
for b in bad[:20]: print('MISMATCH', b[0], '|', b[1][:110])
if unmapped: print('UNMAPPED (add to _tools/outlets.json):', ', '.join(sorted(unmapped)))
raise SystemExit(1 if bad else 0)
