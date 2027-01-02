import json,subprocess,time,urllib.parse,pathlib,sys
rows="allen-ginsberg catullus-51 genesis-fiat howl-and-other-poems knowledge-graph-as-substrate lhc-trigger-foreclosure longinus-peri-hypsous-9-10 peircean-semiosis plato-aristotle-authorship revelation-white-stone speech-act-theory".split()
out=[]
for k in rows:
    ko=json.load(open(f'rows/{k}.json'))['objects']['KO']
    d=pathlib.Path(f'intake/{k}-wiki-20270101/sources'); d.mkdir(parents=True,exist_ok=True)
    for im in ko['images']:
        name=im['page'].split('File:')[-1]; title='File:'+urllib.parse.unquote(name).replace('_',' ')
        for t in range(4):
            r=subprocess.run(['curl','-sG','-w','\n%{http_code}','https://commons.wikimedia.org/w/index.php','--data-urlencode',f'title={title}','--data-urlencode','action=raw','-A','alexanarch-seating/1.0 (https://www.alexanarch.org)'],capture_output=True,text=True)
            body,code=r.stdout.rsplit('\n',1)
            if code=='200' and body.strip(): break
            time.sleep(30)
        ok=code=='200' and body.strip()
        if ok: (d/f'IMG-{name}.wikitext.txt').write_text(body,encoding='utf-8')
        out.append(dict(row=k,name=name,code=code,author=im['author'],license=im['license'],
            lic_hits=[x for x in ['CC0','cc-zero','Cc-by-sa-3.0','cc-by-sa-4.0','Cc-by-sa-2.5','PD-','cc-by-3.0','cc-by-4.0','cc-by-2.0','GFDL','Cc-by-sa-2.0','self|'] if x.lower() in body.lower()] if ok else None,
            author_in=(im['author'].split('(')[0].strip()[:20].lower() in body.lower()) if ok else None))
        time.sleep(3)
json.dump(out,open('/tmp/imgfix/out.json','w'),indent=1,ensure_ascii=False)
for o in out: print(o)
