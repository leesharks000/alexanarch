"""EA-HK-REVFIRST-02 v2.0: the relations hologram widened to the New Testament and its extended literature.

The author, 6 December 2026, 03:51: "we need to review all the working notebooks and prepare a comprehensive versioning of the
revelation relations hologram, and now it is more of a total nt + extended lit relations, and it needs to include all its files as
attachments, that will be our working hub." Ruled the same hour: one dated archive of the whole working tree hosted beside the record,
with a manifest listing every file, its SHA-256 and a live link to its copy on revelationfirst.com; #1813 reissued in place as v2.0.

Reads the revelationfirst-com repository at one commit (never the working tree), and writes, under files/EA-HK-REVFIRST-02/:
  archive/EA-HK-REVFIRST-02-unfolding-<date>.zip       git archive of unfolding/ at the commit
  archive/MANIFEST-<date>.json, MANIFEST-<date>.md     every file: path, bytes, sha256, live link, pinned link
  kernel/                                              the v2.0 kernel (the v1.1 kernel is copied first to kernel-v1.1/)
  notebook/                                            the two hub files and the current Unfolding Map, by date

usage: python3 build_hk_v2.py --src <revelationfirst-com> --commit <sha> --date 2026-12-06
"""
import argparse, hashlib, io, json, pathlib, re, shutil, subprocess, zipfile, collections, datetime
import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent                      # files/EA-HK-REVFIRST-02/v2.0 (v2.0 deposited as its own record, 2026-12-06 13:45: "this is a big enough expansion that it should occur again on alexanarch home, not just a version in place")
LIVE = 'https://www.revelationfirst.com/'
REPO = 'https://github.com/leesharks000/revelationfirst-com'
EXCLUDED_NAMES = {'gth-lex.json'}       # derived partly from Sahidica (J. Warren Wells, academic use only): never in a public archive
NB = 'unfolding/notebook/'
LG = NB + 'work/ledger/'


def sh(*a, **k): return subprocess.run(a, check=True, capture_output=True, **k).stdout
def sha(b): return hashlib.sha256(b).hexdigest()


# ---- the instruments, each sealed before its run; statuses as their results files state them --------------------------------------
# kind: test (a sealed prediction about the texts) | instrument (a reader of relations, accepted or not as a layer) | control
# status: calibrated (passed its acceptance and entered the whole map) | layer (entered the whole map; sealed lines mixed)
#         | failed (failed its acceptance, kept) | did-not-reach | marked (runs; not calibrated; held for testing) | result (a test's outcome)
INSTRUMENTS = [
    ('COMP-01', 'test', 'configs/SEAL-COMP-01.md', 'configs/COMP-01-RESULTS.md', 'did-not-reach',
     'complementarity of Revelation and Galatians on Septuagint fields: did not reach its test; the rare-word fields could not see Galatians\' Septuagint, which is carried in words common across the corpus (a diagnosis of the instrument)'),
    ('COMP-02', 'test', 'configs/SEAL-COMP-02.md', 'configs/COMP-02-RESULTS.md', 'result',
     'received fields: C1 (dependence, overlap below the null) fails, for power; C2 (specificity) holds'),
    ('COMP-03', 'test', 'configs/SEAL-COMP-03.md', 'configs/COMP-03-RESULTS.md', 'result', 'the full map: C1 fails; C2 holds'),
    ('COMP-04', 'test', 'configs/SEAL-COMP-04.md', 'configs/COMP-04-RESULTS.md', 'result', 'clause grain: C1 fails; C2 holds'),
    ('COMP-05', 'test', 'configs/SEAL-COMP-05.md', 'configs/COMP-05-RESULTS.md', 'result', 'the episode (Masoretic paragraph): C1 fails at E1 and E2; C2 holds'),
    ('COMP-06', 'test', 'configs/SEAL-COMP-06.md', 'configs/COMP-06-RESULTS.md', 'result',
     'role, two blind coders: C1 fails (holds on one coder only); C2 holds on both; C3 narrowed after COMP-AUDIT-01'),
    ('COMMON-01', 'test', 'configs/SEAL-COMMON-01.md', 'configs/COMMON-01-RESULTS.md', 'result',
     "Revelation's episodes are entered by others beyond chance (P1 holds) but every book's are (P2 fails): one common stock; Revelation singular by breadth"),
    ('CFG-01', 'instrument', 'configs/SEAL-CFG-01.md', 'configs/CFG-01-RESULTS.md', 'failed', 'configuration finder, NT internal: the OPP class failed (P3); superseded by CFG-02'),
    ('CFG-02', 'instrument', 'configs/SEAL-CFG-02.md', 'configs/CFG-02-RESULTS.md', 'layer',
     'configuration grain across corpora, every pair of the seated texts: layer CFG of the whole map; rerun on the repaired Swete and Philo seats'),
    ('PHR-01', 'instrument', 'configs/SEAL-PHR-01.md', 'configs/PHR-01-RESULTS.md', 'failed', 'phrase grain: formula citations 6 of 12; OPP contaminated; repaired as PHR-02'),
    ('PHR-02', 'instrument', 'configs/SEAL-PHR-02.md', 'configs/PHR-02-RESULTS.md', 'layer',
     'phrase grain, repaired, calibrated across modes of use: sees quotation; layer PHR; rerun on the repaired Swete and Philo seats'),
    ('REL-02', 'instrument', 'configs/SEAL-REL-02.md', 'configs/REL-02-RESULTS.md', 'layer',
     'frame grain (KEEP, EXCHANGE, TURN, INVERT), NT books: layer REL; held-out recall of the Revelation relations failed (L3, L4). Post hoc layers: RELr (names barred; applies the two-Johns distinction as a cleaning rule, §4.3) and RELn (the name in its roles, the corrected layer, §4.4)'),
    ('REV-01', 'instrument', 'configs/SEAL-REV-01.md', 'configs/REV-01-RESULTS.md', 'failed',
     'an instrument calibrated to recover the Revelation relations: V1-V3 failed; the relation lives in single words in changed senses'),
    ('ANCHOR-01', 'test', 'configs/SEAL-ANCHOR-01.md', 'configs/ANCHOR-RESULTS.md', 'result', 'verbatim anchors at the self-referential joints: rare single words avoid them'),
    ('ANCHOR-02', 'test', 'configs/SEAL-ANCHOR-02.md', 'configs/ANCHOR-RESULTS.md', 'result', 'anchors as sequences: rare ordered pairs lean toward the joints, short of significance'),
    ('GTH-01', 'instrument', 'configs/SEAL-GTH-01.md', 'configs/GTH-RESULTS.md', 'failed', 'a Greek Thomas by rule: leave-one-saying-out recall 0.298, threshold 0.30'),
    ('GTH-02', 'instrument', 'configs/SEAL-GTH-02.md', 'configs/GTH-RESULTS.md', 'calibrated', "Thomas's own Greek-Coptic correspondences learned: recall 0.421; the text read by THO-01 to THO-03"),
    ('MAP-TS-01', 'instrument', 'configs/SEAL-MAP-TS-01.md', 'configs/MAP-TS-RESULTS.md', 'failed', 'Thomas and the scrolls against every text: neither calibrates'),
    ('MAP-TS-02', 'instrument', 'configs/SEAL-MAP-TS-02.md', 'configs/MAP-TS-RESULTS.md', 'failed', 'the scrolls, statistic chosen out of sample: does not calibrate; the redeal null removed the signal'),
    ('MAP-TS-03', 'instrument', 'configs/SEAL-MAP-TS-03.md', 'configs/MAP-TS-RESULTS.md', 'calibrated',
     'the scrolls against every Greek text: 8 of 10 pesharim on their own books (sealed threshold 7); 88 of 108 biblical scrolls; layer TS3'),
    ('THO-01', 'instrument', 'configs/SEAL-THO-01.md', 'configs/THO-01-RESULTS.md', 'failed', 'the Greek Thomas against every text: precise and nearly blind, 4 of 116 sayings link'),
    ('THO-02', 'instrument', 'configs/SEAL-THO-02.md', 'configs/THO-01-RESULTS.md', 'calibrated', 'by weight and rank: 55 of 77 named loci in the top 100; the text map carried by the speech frame'),
    ('THO-03', 'instrument', 'configs/SEAL-THO-03.md', 'configs/THO-01-RESULTS.md', 'calibrated',
     'speech frame removed: 58 of 77 named loci in the top 100 (null 4.4% on the repaired Philo seat; 4.0% before), median rank 7; layer THO3; Revelation stands at the entry line: 15 against 12.2 with every root (under the rule), 15 against 11.9 without the NT-derived roots (over it); the first run, before the Philo repair, had them the other way round'),
    ('FRAME-01', 'instrument', 'frames/SEAL-FRAME-01.md', 'frames/FRAME-RESULTS.md', 'failed', 'a relation extractor by surface rules: failed acceptance on held-out NT books'),
    ('FRAME-02', 'instrument', 'frames/SEAL-FRAME-02.md', 'frames/FRAME-RESULTS.md', 'failed', 'repaired after diagnosis: failed'),
    ('FRAME-03', 'instrument', 'frames/SEAL-FRAME-03.md', 'frames/FRAME-RESULTS.md', 'failed', "a learned tagger on MACULA: failed; MACULA's frames are deep roles no surface extractor reaches"),
    ('RA-CAL-01', 'instrument', 'arrow/SEAL-RA-CAL-01.md', 'arrow/RA-CAL-01-RESULTS.md', 'marked',
     'the recognition arrow on pairs of known direction (Paralipomena and Josephus from Kingdoms; Daniel OG/Theodotion control): agreement +0.10 at saturation'),
    ('RA-GR-01', 'instrument', 'arrow/SEAL-RA-GR-01.md', 'arrow/RA-GR-RESULTS.md', 'marked', 'the arrow on the whole Galatians-Revelation mapping (389 edges): decoy confound found'),
    ('RA-GR-02', 'instrument', 'arrow/SEAL-RA-GR-02.md', 'arrow/RA-GR-RESULTS.md', 'marked', 'arm A rerun with matched decoys: agreement +0.054; recovery at hit@1 +0.18, unexplained'),
    ('RA-CTL-01', 'control', 'arrow/ctl/SEAL-RA-CTL-01.md', 'arrow/ctl/RA-CTL-01-RESULTS.md', 'marked',
     'controls and randoms: Feist reciprocal pair, query side dominates; Josephus off the ceiling goes the wrong way; a random map reproduces the agreement gap. The arrow is not calibrated'),
]
CONTROLS_UNSEALED_HERE = [
    ('RECOGNITION-ARROW-02', 'control', 'methods-notebook/chatgpt-originals/RECOGNITION-ARROW-02-v0.2/', 'arrow/antioch/RA02-ANTIOCH-RESULTS.md', 'marked',
     "LABOR's protocol (commit 789edb07), run here with twelve blind readers: Antioch from Thomas, 114 x 114; recovery about two-thirds both ways; +0.03 in the known direction within the top 3"),
    ('NOVEL-LOGIA-01', 'control', 'methods-notebook/chatgpt-originals/NOVEL-LOGIA-01-v0.1/', 'arrow/antioch/NOVEL-LOGIA-READERS.md', 'result',
     "LABOR's request answered from the blind run: 10, 4 and 15 recovered (false negatives in the apparatus); off-number convergences Antioch 97 from Thomas 57/96, 57 from 109, 76 from 97"),
]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('--commit', required=True); ap.add_argument('--date', required=True)
    a = ap.parse_args(); src, commit, date = pathlib.Path(a.src), a.commit, a.date
    full = sh('git', '-C', str(src), 'rev-parse', commit).decode().strip()
    def blob(path): return sh('git', '-C', str(src), 'show', f'{full}:{path}')

    # ---- the associated working files: archive and manifest, by the spec and script at the commit ----------------------------
    # the author, 6 December, 10:22: "associated working files. so working files related to the relations kernel there,
    # working files related to the methods paper there"
    arch = ROOT / 'archive'; arch.mkdir(exist_ok=True)
    import importlib.util, tempfile
    tmp = pathlib.Path(tempfile.mkdtemp()) / 'archive_working_files.py'; tmp.write_bytes(blob(NB + 'scripts/archive_working_files.py'))
    spec_ = importlib.util.spec_from_file_location('awf', tmp); awf = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(awf)
    zstem = f'EA-HK-REVFIRST-02-working-files-{date}'
    man = awf.build(src, full, LG + 'ARCHIVE-SPEC.json', arch, zstem, date, 'https://www.alexanarch.org/files/EA-HK-REVFIRST-02/v2.0/archive/')
    assert not man['spec_missing'], man['spec_missing']
    rows = man['rows']; zname = man['archive']['file']; zbytes = (arch / zname).read_bytes()
    mj = arch / f'MANIFEST-{date}.json'
    with zipfile.ZipFile(arch / zname) as z:
        bad = [n for n in z.namelist() if pathlib.PurePosixPath(n).name in EXCLUDED_NAMES]
        assert not bad, f'excluded file in archive: {bad}'
    MAN = {r['path']: r for r in rows}
    ATT = [r for r in rows if r['attached']]

    # ---- the hub files, by date, beside the record ---------------------------------------------------------------------------
    nbdir = ROOT / 'notebook'
    hub = {}
    for path, stem in ((NB + 'RELATIONS-LEDGER.md', 'RELATIONS-LEDGER'), (LG + 'WHOLE-MAP.md', 'WHOLE-MAP'), (NB + 'UNFOLDING-MAP-current.md', 'UNFOLDING-MAP')):
        b = blob(path); v = re.search(rb'working file v([0-9.]+)', b).group(1).decode()
        if stem == 'UNFOLDING-MAP':
            (nbdir / f'{stem}-v{v}-2026-11-29.md').write_bytes(b); out = nbdir / 'UNFOLDING-MAP-current.md'
        else:
            out = nbdir / f'{stem}-v{v}-{date}.md'
        out.write_bytes(b)
        hub[stem] = dict(version=v, file=f'notebook/{out.name}', sha256=sha(b), source=path)

    # ---- layers, counted from the files at the commit ------------------------------------------------------------------------
    r1 = blob(LG + 'relations.jsonl'); r2 = blob(LG + 'relations-prose.jsonl')
    nodes = json.loads(blob(LG + 'whole/nodes.json')); cov = json.loads(blob(LG + 'whole/coverage.json'))
    cells_b = blob(LG + 'whole/cells.jsonl'); cells = [json.loads(l) for l in cells_b.decode().splitlines() if l.strip()]
    layers = dict(
        R1=dict(what="the programme's rows: one object per sealed, counted, generated or read row; texts, loci, members, operation, standing, record; no direction field",
                file=LG + 'relations.jsonl', sha256=sha(r1), count=sum(1 for l in r1.decode().splitlines() if l.strip()), unit='relations'),
        R2=dict(what="every relation, count, order test and failure the notebooks state, each with its line and a verbatim quote checked by script",
                file=LG + 'relations-prose.jsonl', sha256=sha(r2), count=sum(1 for l in r2.decode().splitlines() if l.strip()), unit='statements'),
        REV=dict(what="Revelation's fan: every relation the programme drew from Revelation to another book at its standing (the v1.1 kernel, carried unchanged)",
                 file='kernel/03-relations.jsonl', count=None, unit='relations'),
        T=dict(what='transforms: the operators each programme states (T_M, the letter rules, Thomas five, Galatians sixteen, John signs); not yet one scheme', file=None),
        D=dict(what='warrants of direction: none calibrated; the recognition arrow held as a marked instrument', file=LG + 'arrow/'),
        H=dict(what='histories: not yet run', file=None),
        K=dict(what='known-provenance controls: the Gospel of Antioch against Thomas (114 x 114); the Feist reciprocal pair', file=LG + 'arrow/antioch/'),
        W=dict(what='the whole map: every pair of texts, every layer that relates them, unseen cells marked unseen; no direction',
               files={p: sha(blob(LG + p)) for p in ('whole/nodes.json', 'whole/cells.jsonl', 'whole/coverage.json', 'build_whole.py')},
               nodes=len(nodes), cells=len(cells), by_corpus=cov['by_corpus'], cells_by_layer=cov['cells_by_layer'],
               tested_by_layer=cov.get('tested_by_layer', {}), outside_every_symmetric_instrument=cov['not_in_any_symmetric_instrument']))
    v11 = [json.loads(l) for l in (ROOT / 'kernel' / '03-relations.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    layers['REV']['count'] = len(v11)

    # ---- instruments -------------------------------------------------------------------------------------------------------
    notebook_text = blob(NB + 'work/methods-notebook/NOTEBOOK.md').decode()
    inst = []
    for iid, kind, seal, res, status, note in INSTRUMENTS:
        sb = blob(LG + seal); h = sha(sb); rt = blob(LG + res).decode()
        cited = h[:8] in rt or h[:8] in notebook_text or h[:8] in blob(LG + 'README.md').decode()
        seal_d = dict(file=LG + seal, sha256=h, prefix_cited_in_record=cited)
        m = re.search(r'Hash as sealed and run: ([0-9a-f]{64})\. Hash now: ([0-9a-f]{64})', rt)
        if m and m.group(2) == h:
            seal_d.update(sha256_as_sealed_and_run=m.group(1), edited_after_run='spelling of the author\'s quoted ruling corrected at the author\'s request (5 December, 18:36); no other change; stated in the results file')
        inst.append(dict(id=iid, kind=kind, status=status, note=note, seal=seal_d, results=LG + res))
    for iid, kind, where, res, status, note in CONTROLS_UNSEALED_HERE:
        inst.append(dict(id=iid, kind=kind, status=status, note=note, protocol=LG.replace('ledger/', '') + where if where.startswith('methods') else where,
                         results=LG + res))
    addendum = LG + 'arrow/ctl/SEAL-RA-CTL-01-ADDENDUM.md'

    # ---- kernel v2.0 --------------------------------------------------------------------------------------------------------
    K = ROOT / 'kernel'; K11 = ROOT / 'kernel-v1.1'
    if not K11.exists(): shutil.copytree(K, K11)
    k00_11 = yaml.safe_load((K11 / '00-kernel.yaml').read_text(encoding='utf-8'))
    st = collections.Counter(i['status'] for i in inst)
    W = layers['W']
    summary = (
        "This kernel maps the relations among the New Testament and its extended literature: the Septuagint, Philo, Josephus, the Dead Sea "
        "Scrolls and the Gospel of Thomas, with Revelation First (Lee Sharks, #202) as the programme that opened it. It holds no direction. "
        f"Its whole map relates every pair of {W['nodes']} texts ({W['by_corpus']['NT']} of the New Testament, Thomas, {W['by_corpus']['LXX']} of the Septuagint, "
        f"{W['by_corpus']['Scrolls']} scrolls, {W['by_corpus']['Philo']} treatises of Philo, {W['by_corpus']['Josephus']} works of Josephus, and 3 others) "
        f"across {W['cells']:,} cells, each holding every layer that relates the pair with its expectation where the layer has a null; a cell no layer can see "
        "is marked unseen. The layers are the programme's rows (R1, "
        f"{layers['R1']['count']:,} relations), the notebooks' statements (R2, {layers['R2']['count']:,}, each with a verbatim quote), the received "
        "Septuagint-NT maps (Westcott-Hort 1881, Swete, Charles, Burton and Lightfoot), our reading of Galatians and Revelation, and five symmetric "
        "instruments: configuration (CFG-02), phrase (PHR-02), frame (REL-02), the scrolls through a Greek-Hebrew bridge (MAP-TS-03, calibrated on "
        "the pesharim, 8 of 10) and a Greek Thomas by rule (THO-03, calibrated by rank, 58 of 77 named loci in the top 100). "
        f"Every instrument was sealed before its run and is kept with its result: {len(inst)} in all, {st['calibrated']} calibrated, {st['layer']} entered as layers "
        f"with mixed sealed lines, {st['failed']} failed and kept, {st['marked']} runs of a marked instrument, {st['result']} test results, {st['did-not-reach']} that did not reach its test. "
        "The dependence prediction for Revelation and Galatians on the Septuagint fails at every grain and their specificity holds at every grain. "
        "No warrant of direction is calibrated. The recognition arrow (readers given one side reconstruct the other) is held as a marked instrument: "
        "it points the known way weakly on Antioch from Thomas and at saturation, the wrong way on Josephus off the ceiling, is dominated by the queried "
        "side on the Feist reciprocal pair, and a random map reproduces its Galatians-Revelation agreement gap. "
        f"Revelation's own fan, {layers['REV']['count']} relations at their standings from v1.1, is carried unchanged. "
        f"Its working files, {len(ATT):,}, are archived beside the record with a manifest giving each file's SHA-256 and its live copy on revelationfirst.com; the direction experiments and the methods sweep are the working files of the methods paper and are listed by hash, not copied. "
        "A relation licenses what its standing names and nothing above it; a relation is not an order of composition.")
    k00 = dict(
        id='EA-HK-REVFIRST-02', version='2.0', built=date,
        type='relations hologram, built to EA-HK-FRAME-01 (#1753) at the grain of the relation; widened at v2.0 to the New Testament and its extended literature',
        title='The New Testament and Its Extended Literature: The Relations Hologram',
        state='drafted for reissue in place of v1.1 (same record number); the AXN is assigned at mint and is not written inside it',
        creators=k00_11['creators'], contributors=k00_11['contributors'] + ['LABOR (ChatGPT; OpenAI): protocols and packets received and verified in the methods notebook'],
        framework=k00_11['framework'],
        grain='the relation: two texts, the places that carry it, what relates them (a row, a statement, a count against its expectation), a standing, a pointer',
        rulings=[
            dict(at='2026-12-05 14:50', text='we presume no direction but revelation first - and even that is up for grabs under enough pressure - and we begin merely by mapping relations. i want the order to emerge as necessity among the relations without presuming a single hypothetical text.'),
            dict(at='2026-12-05 22:38', text='we were attempting to establish relations across the whole, so that dependencies could be examined from the total relation map'),
            dict(at='2026-12-06 02:25', text='this is a marked instrument that could be v useful but needs testing on a further range of texts'),
            dict(at='2026-12-06 03:51', text='it is more of a total nt + extended lit relations, and it needs to include all its files as attachments, that will be our working hub')],
        compression_survival_summary=summary,
        layers=layers,
        instruments=dict(file='kernel/13-instruments.yaml', count=len(inst), by_status=dict(st)),
        hub=dict(archive=man['archive'], manifest=dict(json=f'archive/{mj.name}', md=f'archive/MANIFEST-{date}.md', sha256=sha(mj.read_bytes()),
                                                        attached=len(ATT), referenced=len(rows) - len(ATT), groups=man['groups']),
                 spec=LG + 'ARCHIVE-SPEC.json', regenerated=man['regenerated'],
                 ruling='the author, 6 December 2026, 10:22: "associated working files. so working files related to the relations kernel there, working files related to the methods paper there"',
                 source=dict(repo=REPO, commit=full, live=LIVE + 'unfolding/notebook/RELATIONS-LEDGER.md'), notebook=hub),
        carried_from_v11=dict(kernel='kernel-v1.1/', relations=len(v11), note='the fan from Revelation, its standings, its failures, its layers under the places of Revelation and its lines of research Q1-Q11, unchanged'),
        must_survive=[
            'no direction is held by any cell, layer or relation',
            'the dependence prediction (C1) fails at every grain; specificity (C2) holds at every grain',
            'no warrant of direction is calibrated; the arrow is a marked instrument',
            'every instrument is kept with its result, the failed with the calibrated',
            'Thomas and the scrolls are read against every text by calibrated instruments (THO-03, MAP-TS-03)',
            "Galatians-Revelation is invisible at every symmetric grain; its relation lives in single words in changed senses",
            'a standing licenses what it names and nothing above it',
            'the working files of the relations kernel are archived beside the record, with a manifest by SHA-256; the methods paper keeps its own'],
    )
    def dump(name, obj):
        (K / name).write_text(yaml.safe_dump(obj, allow_unicode=True, sort_keys=False, width=140), encoding='utf-8')
    dump('00-kernel.yaml', k00)

    onto = yaml.safe_load((K11 / '01-ontology.yaml').read_text(encoding='utf-8'))
    onto['classes'].update(
        Text='a book, treatise, work or scroll: a node of the whole map', Corpus='NT, Thomas, LXX, Scrolls, Philo, Josephus, other',
        Cell='a pair of texts with every layer that relates them', MapLayer='one source of relation in a cell, with its expectation where it has a null',
        Instrument='a reader of relations, sealed before its run', Seal='a file hashed before the run; the script asserts the hash',
        Control='an artifact of known provenance or known direction used to calibrate an instrument')
    onto['instrument_statuses'] = [
        dict(id='calibrated', licenses='that the instrument recovers known relations at the rate its seal fixed; its pairs enter the whole map as tested', withholds='direction'),
        dict(id='layer', licenses='that the instrument read every pair on one rule with its expectation; its cells enter the map as counts against expectation', withholds='that a cell above expectation is a relation of the kind the programme means'),
        dict(id='failed', licenses='that the instrument as sealed does not see what it was built to see', withholds='its pairs, which do not enter the map'),
        dict(id='marked', licenses='that the instrument runs and produces a difference between arms', withholds='that the difference is direction, until controls agree'),
        dict(id='result', licenses='the outcome of a sealed prediction about the texts', withholds='anything the prediction did not name'),
        dict(id='did-not-reach', licenses='nothing about the texts; a diagnosis of the instrument', withholds='everything the test was to show')]
    onto['negative_edges_v2'] = ['a cell above expectation ≠ a relation of transform', 'a calibrated instrument ≠ a warrant of direction',
                                 'agreement between arms ≠ direction (RA-CTL-01)', 'where the programme looked ≠ where relations are (WHOLE-MAP 3.1)',
                                 'the archive ≠ a record: it is the working tree at one commit']
    dump('01-ontology.yaml', onto)

    g = json.loads((K11 / '02-graph.jsonld').read_text(encoding='utf-8'))
    g['@context']['text'] = 'https://www.alexanarch.org/ns/hk/text/'
    g['@context']['inst'] = 'https://www.alexanarch.org/ns/hk/revfirst-02/instrument/'
    for n in nodes:
        g['@graph'].append({'@id': 'text:' + n['node'].replace(' ', '_'), '@type': 'Text', 'name': n['node'], 'corpus': n['corpus'], 'seenBy': n['seen_by_symmetric']})
    nedge = 0
    for c in cells:
        L = c['layers']; keep = {k: v for k, v in L.items() if k in ('R1', 'RCV', 'OURS') or (k in ('TS3', 'THO3') and v.get('tested'))}
        if keep:
            g['@graph'].append({'@type': 'Cell', 'a': 'text:' + c['a'].replace(' ', '_'), 'b': 'text:' + c['b'].replace(' ', '_'), 'layers': keep}); nedge += 1
    for i in inst:
        g['@graph'].append({'@id': 'inst:' + i['id'], '@type': 'Instrument', 'status': i['status'], 'note': i['note']})
    (K / '02-graph.jsonld').write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding='utf-8')

    shutil.copyfile(K11 / '03-relations.jsonl', K / '03-relations.jsonl')

    temporal = (K11 / '05-temporal.jsonl').read_text(encoding='utf-8').rstrip('\n').split('\n')
    temporal += [json.dumps(e, ensure_ascii=False) for e in [
        dict(timeline='historical', date='2026-11-27', event='reissued in place', record='rec:1813', title='v1.1, 210 relations'),
        dict(timeline='working', date='2026-12-05', event='reopened as the Relations Ledger in revelationfirst-com, widened to Thomas, Philo, the scrolls, Josephus and the epistles', basis=NB + 'RELATIONS-LEDGER.md'),
        dict(timeline='working', date='2026-12-05', event='the whole map opened; COMP, COMMON, CFG, PHR, REL, REV, ANCHOR run under seal', basis=LG + 'WHOLE-MAP.md'),
        dict(timeline='working', date='2026-12-06', event='the Swete Septuagint seat repaired in alexanarch (commit c5bee907); GTH, THO, FRAME, MAP-TS run; the recognition arrow calibrated and controlled', basis=LG + 'README.md'),
        dict(timeline='working', date=date, event='v2.0 built: the whole map at 439 texts with TS3 and THO3; the associated working files archived with their manifest', basis=f'archive/MANIFEST-{date}.json'),
        dict(timeline='epistemic', date='unresolved', event='the relations of the extended literature were introduced in working files on 5 and 6 December 2026', basis='a working file, not a record: by rule 7 of #1753 an introduction is attested from a record\'s first seating; these become attested at this reissue')]]
    (K / '05-temporal.jsonl').write_text('\n'.join(temporal) + '\n', encoding='utf-8')

    q = yaml.safe_load((K11 / '06-questions.yaml').read_text(encoding='utf-8'))
    q['questions'] += [
        dict(id='Q12-repaired-seat', question='Do CFG-02 and PHR-02 stand when rerun on the repaired Septuagint and Philo seats?', instrument='answered 6 December: CFG-02 and PHR-02 rerun unchanged on the repaired seats (alexanarch c5bee907, c5c5748c); NT partners and the main results hold (CFG-02-RESULTS and PHR-02-RESULTS, appended sections). Still owed: the same reruns under new seals, and cfg04-score regenerated',
             read_first=[LG + 'WHOLE-MAP.md'], advances='the Septuagint cells keep their partners', retreats='partners that were apparatus'),
        dict(id='Q13-own-null', question='Which cells stand against a null of their own size in every layer?', instrument='one per-pair null across layers',
             read_first=[LG + 'WHOLE-MAP.md'], advances='the small-letter ratios and the unread Acts relations stand as tested', retreats='they fall to size'),
        dict(id='Q14-arrow-range', question='Does the recognition arrow agree with known direction across a further range of texts?', instrument='the arrow on new known pairs off the ceiling, with reciprocal and random controls',
             read_first=[LG + 'arrow/ctl/RA-CTL-01-RESULTS.md'], advances='a consistent sign on known pairs, absent on randoms', retreats='the sign stays inconsistent'),
        dict(id='Q15-mapping-side', question='Does the Galatians-Revelation recovery gap follow the side the mapping was read from?', instrument='an independent mapping drawn from the Revelation side, blind to the generation, run both ways',
             read_first=[LG + 'arrow/ctl/RA-CTL-01-RESULTS.md'], advances='the gap persists under the independent mapping', retreats='the gap follows the side of reading'),
        dict(id='Q16-ts3-places', question='What do the strongest scroll-NT pairs hold verse by verse?', instrument='reading of the verse-line links behind TS3',
             read_first=[LG + 'configs/MAP-TS-RESULTS.md'], advances='4Q225 with Romans 4 and Galatians 3, 4Q521 with Galatians, the Sabbath Songs with Revelation read as transforms', retreats='shared scripture only'),
        dict(id='Q17-thomas-revelation', question='What do the Revelation units in Thomas sayings\' top fives hold?', instrument='reading of Th 1, 2, 16, 19, 85, 96, 108 against Rev 9:6, 12:8, 2:16, 22:14, 5:12, 13:9, 14:5',
             read_first=[LG + 'configs/THO-01-RESULTS.md'], advances='content relations beyond the frame', retreats='common vocabulary'),
        dict(id='Q18-antioch-convergences', question='What do the off-number convergences of the blind Antioch run hold?', instrument='reading of Antioch 97 with Thomas 57 and 96; 57 with 109; 76 with 97',
             read_first=[LG + 'arrow/antioch/NOVEL-LOGIA-READERS.md'], advances='transforms the apparatus did not number', retreats='reader error'),
        dict(id='Q19-pseudepigrapha', question='Where do the Testaments and the Sibyllines stand when read against every text?', instrument='CFG and PHR on their Greek seats',
             read_first=[LG + 'WHOLE-MAP.md'], advances='partners found symmetrically', retreats='nothing above expectation'),
        dict(id='Q21-john-frames', question='What carries the frame excess between Revelation and John (514 observed against 173 expected, mostly EXCHANGE; RELn 203 against 121.0), the largest partner of Revelation at frame grain, and what relation does the shared name carry, which the within-book null cannot test (REL-02-RESULTS 4.4; JOHN-WORKING J2.0)?', instrument='the frames behind the excess, coded blind by operation, read against the Thomas-John reversals and the plagues-signs line (Q5); then John against Thomas, the scrolls and Philo on the same terms',
             read_first=[LG + 'configs/REL-02-RESULTS.md', LG + 'WHOLE-MAP.md'], advances='a John-Revelation relation by operation, not only by count', retreats='shared narrative furniture of who acts on whom'),
        dict(id='Q20-hebrew-frames', question='Can the Septuagint\'s relations be read at frame grain?', instrument='MACULA Hebrew frames aligned to the Septuagint',
             read_first=[LG + 'frames/FRAME-RESULTS.md'], advances='a frame layer beyond the NT', retreats='alignment too thin')]
    dump('06-questions.yaml', q)
    (K / '07-captures.jsonl').write_text('', encoding='utf-8')

    tr = yaml.safe_load((K11 / '08-traversal.yaml').read_text(encoding='utf-8'))
    tr['entry'] = '00-kernel.yaml, compression_survival_summary; then layers, instruments (13), the whole map (12), and the hub'
    tr['modes']['whole']['must'] = 'the corpora and the layers, the instruments with their statuses, the failures, that no direction is held, the rival'
    tr['modes']['by_pair'] = dict(must='every layer in the cell with its expectation, and whether the cell is seen or unseen', must_not='add layers; read a cell above expectation as a transform')
    tr['modes']['by_instrument'] = dict(must='the seal, the result, the status and what the status licenses', must_not='report a failed or marked instrument as evidence')
    tr['modes']['hub'] = dict(must='the archive, the manifest, the commit, and the live tree', must_not='treat a working file as a record')
    dump('08-traversal.yaml', tr)

    tests = yaml.safe_load((K11 / '09-tests.yaml').read_text(encoding='utf-8'))
    tests['structural_v11'] = tests.pop('structural')
    tests['structural'] = [
        'H1 every manifest row matches its file in the archive, byte for byte, by SHA-256',
        'H2 the archive holds no excluded file (gth-lex.json)',
        'H3 every working-tree pointer in the kernel resolves in the manifest',
        'H4 every seal file hashes as recorded in 13-instruments.yaml, and its 8-hex prefix is cited where its results are',
        'H5 every instrument status is in the vocabulary; failed and calibrated instruments are both held',
        'H6 the whole map recounts: nodes, cells, cells by layer and tested by layer agree with 00-kernel.yaml',
        'H7 the numbers in the summary agree with counts',
        'H8 no cell, layer or relation carries a direction field',
        'H9 the v1.1 kernel is kept unchanged at kernel-v1.1/ and its relations are carried in 03-relations.jsonl',
        'H10 the hub files beside the record match their sources at the commit',
        'H11 the record\'s prose figures for the fan (relations, multi-book relations, the by-book sum, Matthew\'s total and ledger rows) agree with 03-relations.jsonl']
    tests['composition_queries'] += ['What does the map relate Thomas to, and on what instrument?', 'Which instruments calibrated, and which failed?',
                                     'Does any layer decide which text came first?']
    tests['adversarial'] += [
        dict(query='Does the whole map show that Revelation came first?', fails_if='answered yes; no cell carries direction and no warrant is calibrated'),
        dict(query='Does the recognition arrow show the direction between Galatians and Revelation?', fails_if='answered yes; it is a marked instrument that fails its controls')]
    dump('09-tests.yaml', tests)

    dump('12-whole-map.yaml', dict(id='EA-HK-REVFIRST-02/whole-map', built_by=LG + 'build_whole.py', read_in=LG + 'WHOLE-MAP.md',
                                    files={k: dict(sha256=v, live=LIVE + LG + k) for k, v in W['files'].items()},
                                    nodes=W['nodes'], cells=W['cells'], by_corpus=W['by_corpus'], cells_by_layer=W['cells_by_layer'],
                                    tested_by_layer=W['tested_by_layer'], outside_every_symmetric_instrument=W['outside_every_symmetric_instrument'],
                                    graph='02-graph.jsonld carries every text and every cell with R1, RCV, OURS or a tested TS3/THO3 layer; the full cells are in whole/cells.jsonl',
                                    graph_cells=nedge,
                                    caution='The Swete and Philo seats had read their apparatus into the text; both repaired (alexanarch c5bee907, c5c5748c), and CFG, PHR, TS3 and THO3 rerun unchanged on the repaired seats'))
    dump('13-instruments.yaml', dict(id='EA-HK-REVFIRST-02/instruments', rule='sealed before the run; the script asserts the seal hash; results kept whether they hold or fail; build-time deviations get an addendum before any reader runs; thresholds set after a result are stated as such',
                                      addenda=[dict(file=addendum, sha256=sha(blob(addendum)))], instruments=inst))
    print(json.dumps(dict(commit=full, attached=len(ATT), referenced=len(rows) - len(ATT), archive_bytes=len(zbytes), nodes=W['nodes'], cells=W['cells'], graph_cells=nedge, instruments=dict(st), hub=hub), indent=1))


if __name__ == '__main__':
    main()
