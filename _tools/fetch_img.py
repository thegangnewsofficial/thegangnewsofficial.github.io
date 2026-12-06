import json, sys, re, urllib.parse, urllib.request
UA='TheGangNewsOfficialBot/1.0 (news site; thegangnewsofficial@users.noreply.github.com)'
def _get(url):
    req=urllib.request.Request(url, headers={'User-Agent':UA})
    return urllib.request.urlopen(req, timeout=30).read()
def find(q, limit=8):
    params={'action':'query','format':'json','generator':'search','gsrsearch':'filetype:bitmap '+q,
            'gsrnamespace':'6','gsrlimit':str(limit),'prop':'imageinfo','iiprop':'url|extmetadata','iiurlwidth':'900'}
    url='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(params)
    d=json.loads(_get(url).decode('utf-8'))
    out=[]
    for p in (d.get('query',{}).get('pages') or {}).values():
        ii=(p.get('imageinfo') or [{}])[0]; md=ii.get('extmetadata') or {}
        f=lambda k: re.sub('<[^>]+>','',md.get(k,{}).get('value','')).strip()
        out.append({'title':p.get('title'),'thumb':ii.get('thumburl'),'page':ii.get('descriptionurl'),
                    'lic':f('LicenseShortName'),'artist':f('Artist')})
    return out
def get(url): return _get(url)
if __name__=='__main__':
    for i,x in enumerate(find(sys.argv[1])): print(i, x['title'][:70],'|',x['lic'],'|',x['artist'][:30])
