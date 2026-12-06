"""Verify EA-HK-REVFIRST-02 v2.0 (tests H1-H10 of kernel/09-tests.yaml); write kernel/10-verification.json and kernel/11-integrity.yaml.
usage: python3 verify_v2.py --src <revelationfirst-com>"""
import argparse, hashlib, json, pathlib, re, subprocess, zipfile, datetime, collections
import yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent; K = ROOT / 'kernel'; K11 = ROOT / 'kernel-v1.1'
def sha(b): return hashlib.sha256(b).hexdigest()
def sh(*a): return subprocess.run(a, check=True, capture_output=True).stdout
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); src = ap.parse_args().src
k = yaml.safe_load((K / '00-kernel.yaml').read_text(encoding='utf-8'))
hub = k['hub']; commit = hub['source']['commit']
man = json.loads((ROOT / hub['manifest']['json']).read_text(encoding='utf-8')); MAN = {r['path']: r for r in man['rows']}
def blob(p): return sh('git', '-C', src, 'show', f'{commit}:{p}')
T = {}
# H1
z = zipfile.ZipFile(ROOT / 'archive' / man['archive']['file']); pre = z.namelist()[0].split('/')[0] + '/'
zf = {n[len(pre):]: n for n in z.namelist() if not n.endswith('/')}
ATT = {p: r for p, r in MAN.items() if r['attached']}
bad = [p for p, r in ATT.items() if p not in zf or sha(z.read(zf[p])) != r['sha256']]
extra = [p for p in zf if p not in ATT]
bad += [p for p, r in MAN.items() if sha(blob(p)) != r['sha256']]   # every row, attached or referenced, matches the commit
T['H1'] = dict(passed=not bad and not extra and sha((ROOT / 'archive' / man['archive']['file']).read_bytes()) == man['archive']['sha256'],
               note=f"{len(ATT)} attached, {len(MAN) - len(ATT)} referenced; {len(bad)} mismatched; {len(extra)} unlisted")
# H2
T['H2'] = dict(passed=not any(p.endswith('gth-lex.json') for p in zf), note='gth-lex.json absent')
# H3: every working-tree path named in the kernel resolves
txt = ''.join((K / f).read_text(encoding='utf-8') for f in ('00-kernel.yaml', '06-questions.yaml', '12-whole-map.yaml', '13-instruments.yaml', '05-temporal.jsonl'))
paths = set(re.findall(r'unfolding/[\w\-./]+', txt)); unres = []
regen = {g['path'] for g in man.get('regenerated', [])}
for p in paths:
    p = p.rstrip('.,')
    if p in regen: continue
    if p.endswith('/'):
        if not any(q.startswith(p) for q in MAN): unres.append(p)
    elif p not in MAN: unres.append(p)
T['H3'] = dict(passed=not unres, note=f'{len(paths)} pointers; unresolved: {sorted(unres)}')
# H4
I = yaml.safe_load((K / '13-instruments.yaml').read_text(encoding='utf-8'))['instruments']
b4 = [i['id'] for i in I if 'seal' in i and (MAN[i['seal']['file']]['sha256'] != i['seal']['sha256'] or not i['seal']['prefix_cited_in_record'])]
T['H4'] = dict(passed=not b4, note=f"{sum('seal' in i for i in I)} seals; failing: {b4}")
# H5
voc = {s['id'] for s in yaml.safe_load((K / '01-ontology.yaml').read_text(encoding='utf-8'))['instrument_statuses']}
st = collections.Counter(i['status'] for i in I)
T['H5'] = dict(passed=all(i['status'] in voc for i in I) and st['failed'] > 0 and st['calibrated'] > 0, note=dict(st))
# H6
W = k['layers']['W']; cells = [json.loads(l) for l in blob('unfolding/notebook/work/ledger/whole/cells.jsonl').decode().splitlines() if l.strip()]
nodes = json.loads(blob('unfolding/notebook/work/ledger/whole/nodes.json'))
cbl = {L: sum(1 for c in cells if L in c['layers']) for L in W['cells_by_layer']}
tbl = {L: sum(1 for c in cells if c['layers'].get(L, {}).get('tested')) for L in ('TS3', 'THO3')}
T['H6'] = dict(passed=len(nodes) == W['nodes'] and len(cells) == W['cells'] and cbl == W['cells_by_layer'] and tbl == W['tested_by_layer'],
               note=f"{len(nodes)} nodes, {len(cells)} cells, tested {tbl}")
# H7
s = k['compression_survival_summary']
need = [f"{W['nodes']} texts", f"{W['cells']:,} cells", f"{k['layers']['R1']['count']:,} relations", f"{k['layers']['R2']['count']:,}", f"{len(I)} in all",
        f"{st['calibrated']} calibrated", f"{st['failed']} failed", f"{k['layers']['REV']['count']} relations", f"Its working files, {len(ATT):,},"]
miss = [n for n in need if n not in s]
T['H7'] = dict(passed=not miss, note=f'missing: {miss}')
# H8
dirn = [c for c in cells if any(re.search('direction|arrow', f) for L in c['layers'].values() for f in L)]
r1 = [json.loads(l) for l in blob('unfolding/notebook/work/ledger/relations.jsonl').decode().splitlines() if l.strip()]
T['H8'] = dict(passed=not dirn and not any('direction' in r for r in r1), note='no direction field in cells or R1')
# H9
same = all((K11 / f.name).read_bytes() == f.read_bytes() for f in (ROOT / 'kernel-v1.1').iterdir()) and (K / '03-relations.jsonl').read_bytes() == (K11 / '03-relations.jsonl').read_bytes()
v11 = yaml.safe_load((K11 / '11-integrity.yaml').read_text(encoding='utf-8'))['files']
T['H9'] = dict(passed=same and all(sha((K11 / f).read_bytes()) == h for f, h in v11.items()), note='kernel-v1.1 matches its own integrity file')
# H10
T['H10'] = dict(passed=all(sha((ROOT / v['file']).read_bytes()) == v['sha256'] == MAN[v['source']]['sha256'] for v in hub['notebook'].values()), note=', '.join(hub['notebook']))
# H11: the record's prose against the kernel
import os; rec = pathlib.Path(os.environ['HK_RECORD']).read_text(encoding='utf-8')  # the v2.0 record's own text (its own deposit, not #1813)
RR = [json.loads(l) for l in (K / '03-relations.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
mt = sum(1 for r in RR if 'Matthew' in r['books']); ml = sum(1 for r in RR if r['family'] == 'matthew')
multi = sum(1 for r in RR if len(r['books']) > 1); bysum = sum(len(r['books']) for r in RR)
m52 = re.search(r'### 5\.2 The fan, by book(.*?)### 5\.3', rec, re.S)
tab = sum(int(x) for x in re.findall(r'^\| [^|]+ \| (\d+) \|', m52.group(1), re.M)) if m52 else -1
need11 = [f'The fan holds {len(RR)} relations', f'{multi} relations reach several books', f'sums to {bysum}', f"Matthew's {mt} in §5.2", f'the {ml} rows of the Matthew ledger', f'### 5.5 Matthew: {ml} relations']
miss11 = [n for n in need11 if n not in rec]
T['H11'] = dict(passed=tab == bysum and not miss11, note=f'by-book table sums to {tab} (kernel {bysum}); missing: {miss11}')
ver = dict(kernel='EA-HK-REVFIRST-02', version='2.0', run=datetime.datetime.now().isoformat(timespec='seconds'), commit=commit, tests=T,
           passed=sum(t['passed'] for t in T.values()), of=len(T),
           not_checked=['whether a reading is right', 'whether a cell above expectation is a transform', 'back-projection (a reader given the summary alone): not run', 'captures: none exist at the record addresses'])
(K / '10-verification.json').write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding='utf-8')
files = {f.name: sha(f.read_bytes()) for f in sorted(K.iterdir()) if f.name != '11-integrity.yaml'}
integ = dict(id='EA-HK-REVFIRST-02/integrity', version='2.0', built=k['built'], files=files,
             built_from={'revelationfirst-com commit': commit, 'archive': man['archive']['sha256'], 'manifest': hub['manifest']['sha256'],
                         **{f'hub {n}': v['sha256'] for n, v in hub['notebook'].items()}, 'kernel v1.1 00-kernel.yaml': sha((K11 / '00-kernel.yaml').read_bytes())},
             operator={f.name: sha(f.read_bytes()) for f in sorted((ROOT / 'operator').iterdir()) if f.suffix == '.py'})
(K / '11-integrity.yaml').write_text(yaml.safe_dump(integ, allow_unicode=True, sort_keys=False, width=140), encoding='utf-8')
print(json.dumps({t: (v['passed'], v['note']) for t, v in T.items()}, ensure_ascii=False, indent=1, default=str)); print(ver['passed'], 'of', ver['of'])
