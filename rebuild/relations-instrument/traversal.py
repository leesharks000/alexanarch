#!/usr/bin/env python3
"""traversal.py — the second traversal of the Open Relations Instrument for EA-MPAI-RELATIONS-01 (2026-12-10 22:12 UTC).
Fetches each public route and machine file over HTTPS with no account; records status, byte count, SHA-256, content type and
page title; checks the root llms.txt for the instrument's name and the measurement reader, and the catalog's title and count.
The first traversal (traversal-2026-12-10.json, 20:39 UTC) used the same fields over the first 25 routes."""
import json, hashlib, re, ssl, urllib.request, urllib.error, datetime, sys
CA = sys.argv[1] if len(sys.argv) > 1 else None
ctx = ssl.create_default_context(cafile=CA) if CA else ssl.create_default_context()
first = json.load(open('traversal-2026-12-10.json'))
paths = [r['url'].replace('https://www.revelationfirst.com', '') for r in first['routes']]
for extra in ['/relations/README.md', '/relations/measure/README.md', '/relations/api/v1/links-deployment-checks.json', '/relations/api/v1/deployment-checks-v0.13.0.json']:
    if extra not in paths: paths.insert(len(paths) - 3, extra)
out = []
utc = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
for p in paths:
    u = 'https://www.revelationfirst.com' + p
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'alexanarch-traversal/1.0'}), context=ctx, timeout=60) as r:
            b, st, ct = r.read(), r.status, r.headers.get('content-type')
    except urllib.error.HTTPError as e:
        b, st, ct = b'', e.code, e.headers.get('content-type')
    t = None
    if b and 'html' in (ct or ''):
        m = re.search(rb'<title>(.*?)</title>', b, re.S); t = m.group(1).decode('utf8', 'replace').strip() if m else None
    rec = {'url': u, 'status': st, 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest() if b else '', 'content_type': ct, 'title': t}
    if p == '/llms.txt':
        s = b.decode('utf8', 'replace'); rec.update(names_instrument='Open Relations Instrument' in s, names_measure='/relations/measure/' in s, gospel_dataset_phrase='existing gospel relations dataset' in s)
    if p == '/relations/api/v1/catalog.json':
        d = json.loads(b); rec.update(catalog_title=d['title'], catalog_version=d['version'], totalIndexedRecords=d['counts']['totalIndexedRecords'])
    out.append(rec)
json.dump({'traversal': '2026-12-10 (second, after the discovery fixes)', 'utc': utc, 'site_commit': '811115a', 'routes': out}, open('traversal-2026-12-10-b.json', 'w'), ensure_ascii=False, indent=1)
print(utc, len(out))
