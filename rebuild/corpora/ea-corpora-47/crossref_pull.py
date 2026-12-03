import json, urllib.request, urllib.parse, time, hashlib, gzip, sys
ISSN,name=sys.argv[1],sys.argv[2]; out=[]; cursor="*"; h=hashlib.sha256()
while True:
    u=f"https://api.crossref.org/journals/{ISSN}/works?rows=1000&cursor={urllib.parse.quote(cursor)}&mailto=archive@alexanarch.org"
    b=None
    for k in range(6):
        try: b=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"alexanarch-census/1.0 (mailto:archive@alexanarch.org)"}),timeout=180).read(); break
        except Exception as e: time.sleep(5*(k+1))
    if b is None: print(name,'FAILED at',len(out)); break
    h.update(b); m=json.loads(b)["message"]; items=m["items"]; out+=items
    if not items or len(out)>=m.get("total-results",0): break
    cursor=m["next-cursor"]
json.dump(out,gzip.open(f"{name}-raw.json.gz","wt"))
print(name,ISSN,len(out),"sha256",h.hexdigest(),flush=True)
