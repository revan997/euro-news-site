import urllib.request, json, re, html, datetime
import xml.etree.ElementTree as ET
SOURCES=[("Euronews","https://www.euronews.com/rss?format=mrss&level=vertical&name=news"),
("BBC Europe","https://feeds.bbci.co.uk/news/world/europe/rss.xml"),
("The Guardian","https://www.theguardian.com/europe/rss"),
("DW Europe","https://rss.dw.com/rdf/rss-en-eu"),
("Politico Europe","https://www.politico.eu/feed/")]
def txt(el,tag):
    for c in el:
        if c.tag.split('}')[-1]==tag: return (c.text or '').strip()
    return ''
def clean(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
arts=[]
for name,url in SOURCES:
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 EuroToday/1.0'})
        data=urllib.request.urlopen(req,timeout=25).read()
        root=ET.fromstring(data)
        items=[e for e in root.iter() if e.tag.split('}')[-1]=='item'][:25]
        for it in items:
            title=clean(txt(it,'title')); link=txt(it,'link')
            if not title or not link: continue
            img=''
            for c in it:
                t=c.tag.split('}')[-1]
                if t in ('content','thumbnail','enclosure') and c.get('url'): img=c.get('url'); break
            if not img:
                m=re.search(r'<img[^>]+src=["\']([^"\']+)',txt(it,'description'))
                if m: img=m.group(1)
            arts.append({'title':title,'desc':clean(txt(it,'description'))[:280],'link':link,'source':name,'date':txt(it,'pubDate') or txt(it,'date'),'image':img})
        print(name,len(items))
    except Exception as e: print(name,'ERR',e)
seen=set(); out=[]
for a in arts:
    k=re.sub(r'[^a-z0-9]+',' ',a['title'].lower()).strip()
    if k in seen: continue
    seen.add(k); out.append(a)
def key(a):
    try: return datetime.datetime.strptime(a['date'][:25],'%a, %d %b %Y %H:%M:%S')
    except: return datetime.datetime.min
out.sort(key=key,reverse=True)
payload={'generated':datetime.datetime.now(datetime.timezone.utc).isoformat(),'articles':out[:80]}
open('news.json','w').write(json.dumps(payload,ensure_ascii=False))
print('total',len(out[:80]))
