import gzip, json, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta
# canales de la lista (ids tvg)
ids=set()
import re
for l in open('canales-ids.txt'): ids.add(l.strip())
req=urllib.request.Request('https://www.tdtchannels.com/epg/TV.xml.gz',headers={'User-Agent':'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1','Accept':'*/*'})
data=urllib.request.urlopen(req,timeout=60).read()
root=ET.fromstring(gzip.decompress(data))
canales={}
for p in root.iter('programme'):
    cid=p.get('channel')
    if cid not in ids: continue
    def f(s):
        return datetime.strptime(s[:14],'%Y%m%d%H%M%S').replace(tzinfo=timezone(timedelta(hours=int(s[15:18])))).isoformat()
    t=p.findtext('title') or ''
    d=p.findtext('desc') or ''
    canales.setdefault(cid,[]).append({'inicio':f(p.get('start')),'fin':f(p.get('stop')),'titulo':t,'descripcion':d})
for v in canales.values(): v.sort(key=lambda x:x['inicio'])
out={'actualizado':datetime.now(timezone.utc).astimezone().strftime('%Y-%m-%d'),'canales':canales}
open('epg.json','w').write(json.dumps(out,ensure_ascii=False))
print(len(canales),sum(len(v) for v in canales.values()))
