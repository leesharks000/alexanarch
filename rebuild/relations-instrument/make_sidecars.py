#!/usr/bin/env python3
"""make_sidecars.py — the JSON-LD graph of EA-MPAI-RELATIONS-01 v1.0 and its receipts zip.

The graph is generated from the sources beside it: the packet node and its citations; the instrument; the populations from the
catalog as served at the second traversal (catalog.served.json), each with its reading rule; the served routes from
traversal-2026-12-10-b.json; the publication checks; the three repairs; the inspection functions of the packet's §15; and the
predecessor and companion records. Vocabulary: schema.org with the archive's local inspection vocabulary, as in #1701 and #1702.
    python3 make_sidecars.py <deposit-number> <out-dir>
"""
import json, sys, pathlib, zipfile
H = pathlib.Path(__file__).resolve().parent
N, OUT = int(sys.argv[1]), pathlib.Path(sys.argv[2])
REC = lambda n: {'@id': f'https://www.alexanarch.org/s/records/{n}/'}
INST = 'https://www.revelationfirst.com/relations/'
CAT = json.load(open(H / 'catalog.served.json'))
TB = json.load(open(H / 'traversal-2026-12-10-b.json'))
C = CAT['counts']

packet = {'@id': f'https://www.alexanarch.org/s/records/{N}/', '@type': 'schema:CreativeWork',
          'schema:name': 'The Open Relations Instrument — inspection packet', 'schema:identifier': 'EA-MPAI-RELATIONS-01',
          'schema:version': 'v1.0', 'schema:creator': {'@id': 'https://orcid.org/0009-0000-1599-0703'}, 'schema:about': {'@id': INST},
          'schema:disambiguatingDescription': f'Deposited as Alexanarch #{N}, v1.0, 2026-12-10.', 'sp:status': 'deposited',
          'sp:sourceEpoch': 'traversals of 2026-12-10 (20:39 UTC at revelationfirst-com 92a67d2; 22:12 UTC at 811115a, after the repairs); receipts beside the packet',
          'sp:registers': ['documented', 'inferential'],
          'sp:checkStates': ['documented-source-read', 'executed-sample', 'check-available-not-run', 'repaired-before-freeze'],
          'schema:citation': [REC(n) for n in (1677, 1680, 1684, 1687, 1694, 1701, 1702, 1419, 1753, 1755, 1813, 1832, 1839)],
          'schema:dateModified': '2026-12-10'}
person = {'@id': 'https://orcid.org/0009-0000-1599-0703', '@type': 'schema:Person', 'schema:name': 'Lee Sharks'}
inst = {'@id': INST, '@type': ['schema:WebApplication', 'schema:Dataset'], 'schema:name': 'The Open Relations Instrument',
        'schema:alternateName': ['Relations', 'the relations instrument', 'Total Relations Inventory'],
        'schema:url': 'https://www.revelationfirst.com/relations/introduction/',
        'schema:isPartOf': {'@id': 'https://www.revelationfirst.com/'},
        'schema:codeRepository': 'https://github.com/leesharks000/revelationfirst-com/tree/811115a/relations',
        'schema:softwareVersion': CAT['version'], 'sp:dataRelease': '0.13.0', 'sp:repositoryState': '811115a',
        'sp:catalog': {'@id': INST + 'api/v1/catalog.json'}, 'sp:catalogSchema': CAT['schema'],
        'sp:catalogTitle': CAT['title'], 'sp:catalogSubtitle': CAT.get('subtitle'),
        'schema:creator': {'@id': 'https://orcid.org/0009-0000-1599-0703'},
        'sp:builtBy': 'LABOR (ChatGPT, OpenAI), at the author\'s direction, December 2026',
        'sp:programme': REC(1755),
        'sp:graphStanding': 'an explicit organizational hypothesis (the Revelation First working model) whose placements are not additional passage evidence',
        'sp:relationStanding': 'a relation does not by itself establish the direction of dependence',
        'sp:dataAccess': 'every public file retrievable by ordinary HTTP GET; no account, token or database',
        'sp:interfaceRequirement': 'the graph, the browsers and the measurement reader are JavaScript applications',
        'sp:scorePayloads': '75 gzip-packed binary score chunks, channel-major little-endian, Float32 contribution channels then Float64 totals; decoding required (relations/measure/README.md)',
        'schema:license': 'https://creativecommons.org/licenses/by/4.0/',
        'sp:licenceNote': 'the instrument\'s own work CC BY 4.0; the Scrolls rows under the source\'s noncommercial conditions; the UBS Parallel Passage Database CC BY-SA 4.0'}
POP = [('work-nodes', 'Work nodes', C['canonicalWorkNodes'], 'registered works; unmapped labels retained'),
       ('passage-evidence', 'Passage evidence', C['totalIndexedRecords'], f"records across {C['totalIndexedWorks']} indexed works; the same configuration can have many records; counts are not unique relations"),
       ('aggregate-cells', 'Whole-map aggregate cells', C['aggregate'], 'aggregate cells and lenses; not granular edges'),
       ('ubs-groups', 'Received cross-reference groups (UBS)', C['ubsGroups'], 'edition-specific; masks do not transfer between editions'),
       ('methods', 'Methods records', C['methodsObservations'], f"in {C['methodsExperiments']} dataset projections; not passage evidence; not independent samples"),
       ('scholarship', 'Scholarship entries', C['scholarshipRegistryEntries'], 'a discovery tag is not an endorsement and does not imply that an inaccessible work was read'),
       ('texts', 'Registered text files', C['textCatalogFiles'], f"{C['browserTextWorks']} browser-adapted works; an edition and file count"),
       ('measurement-nt', 'Measurement: New Testament feature verses', 7943, 'against all 405 verses of Revelation; a replay of LINKS v0.3.1; a rank is correspondence, not direction'),
       ('ingestion', 'Ingestion candidate files', C['ingestionCandidateFiles'], 'candidates for intake, not intake')]
pops = [{'@id': f'urn:alexanarch:EA-MPAI-RELATIONS-01:population:{k}', '@type': 'sp:Population', 'schema:name': nm, 'sp:count': n,
         'sp:readingRule': rule, 'schema:isPartOf': {'@id': INST}, 'sp:countSource': {'@id': INST + 'api/v1/catalog.json'},
         'sp:notAddableTo': 'any other population'} for k, nm, n, rule in POP]
routes = [{'@id': r['url'], '@type': 'schema:WebPage' if 'html' in (r.get('content_type') or '') else 'sp:ServedFile',
           'schema:isPartOf': {'@id': INST if '/relations/' in r['url'] else 'https://www.revelationfirst.com/'},
           'sp:httpStatus': r['status'], 'sp:bytes': r['bytes'], 'sp:sha256': r['sha256'] or None, 'schema:name': r.get('title'),
           'sp:observedAt': TB['utc']} for r in TB['routes']]
checks = [{'@id': 'urn:alexanarch:EA-MPAI-RELATIONS-01:check:v0.13.0', '@type': 'sp:PublicationCheck', 'sp:release': '0.13.0',
           'sp:filesMatched': 54, 'sp:record': {'@id': INST + 'api/v1/deployment-checks-v0.13.0.json'}, 'sp:browserChecks': 26,
           'sp:nature': 'performed at the release; not an automatic system'},
          {'@id': 'urn:alexanarch:EA-MPAI-RELATIONS-01:check:v0.14.0', '@type': 'sp:PublicationCheck', 'sp:release': '0.14.0',
           'sp:filesMatched': 127, 'sp:againstCommit': 'd987436', 'sp:record': {'@id': INST + 'api/v1/links-deployment-checks.json'},
           'sp:browserChecks': 19, 'sp:nature': 'performed at the release; not an automatic system; files changed since are not covered'}]
repairs = [{'@id': f'urn:alexanarch:EA-MPAI-RELATIONS-01:repair:{k}', '@type': 'sp:Repair', 'sp:commit': '811115a',
            'sp:foundBy': 'first traversal, 2026-12-10 20:39 UTC', 'sp:before': b, 'sp:after': a, 'schema:about': {'@id': u}}
           for k, u, b, a in [('llms', 'https://www.revelationfirst.com/llms.txt', 'described /relations/ as an "existing gospel relations dataset"; named neither the introduction nor the measurement reader', 'names the Open Relations Instrument, its entrance, graph and standing, the measurement reader, the catalog and the GitHub front page'),
                              ('readme', 'https://github.com/leesharks000/revelationfirst-com/blob/811115a/relations/README.md', 'no relations/README.md; the repository README did not mention the instrument', 'relations/README.md written; repository README section added'),
                              ('catalog-title', INST + 'api/v1/catalog.json', 'title "The New Testament and Its Extended Literature — Total Relations Inventory"', 'title "The Open Relations Instrument", the former title kept as subtitle')]]
FUN = [('Find a work and its neighbours', '/relations/explorer/'), ('Read a record\'s source', '/relations/explorer/'),
       ('Read a passage in its edition', '/relations/field/'), ('Read Philo and the Scrolls natively', '/relations/native/'),
       ('Measure a verse against Revelation', '/relations/measure/'), ('Find a method\'s standing', '/relations/methods/'),
       ('Find a source\'s scholarship', '/relations/scholarship/'), ('Follow the custody notebook', '/relations/custody/'),
       ('Find a work across the research', '/relations/work-index/'), ('Read the whole as data', '/relations/api/v1/catalog.json'),
       ('Check a release', '/relations/api/v1/links-deployment-checks.json')]
funs = [{'@id': f'urn:alexanarch:EA-MPAI-RELATIONS-01:function:{i + 1}', '@type': 'sp:InspectionFunction', 'schema:name': nm,
         'sp:servedAt': {'@id': 'https://www.revelationfirst.com' + p}, 'schema:isPartOf': {'@id': INST}} for i, (nm, p) in enumerate(FUN)]
records = [{**REC(n), '@type': 'schema:CreativeWork', 'schema:name': nm, 'sp:relationToInstrument': rel} for n, nm, rel in [
    (1813, 'Revelation to the New Testament: The Relations Hologram (v1.1)', 'predecessor; succeeded'),
    (1832, 'The New Testament and Its Extended Literature: The Relations Hologram (v2.0)', 'predecessor; succeeded; its title kept as the catalog subtitle'),
    (1755, 'Revelation First, the framework', 'the programme the instrument serves'),
    (1839, 'Does the Way We Read the Epistles Make Sense?', 'a paper that draws on it'),
    (1680, 'The Living Academy, inspection packet', 'companion packet'), (1701, 'The leesharks Datasets on Hugging Face, inspection packet', 'companion packet'),
    (1702, 'The Fleet of the Crimson Hexagonal Archive, inspection packet', 'companion packet')]]
g = {'@context': {'schema': 'https://schema.org/', 'sp': 'urn:alexanarch:draft:inspection-vocab:'},
     '@graph': [packet, person, inst] + pops + checks + repairs + funs + records + routes}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'EA-MPAI-RELATIONS-01-v1.0.jsonld').write_text(json.dumps(g, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
with zipfile.ZipFile(OUT / 'ea-mpai-relations-01-receipts.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for f in ('traversal-2026-12-10.json', 'traversal-2026-12-10-b.json', 'traversal.py', 'catalog.served.json', 'make_sidecars.py'):
        z.write(H / f, f)
print('nodes', len(g['@graph']), 'populations', len(pops), 'routes', len(routes), 'functions', len(funs))
