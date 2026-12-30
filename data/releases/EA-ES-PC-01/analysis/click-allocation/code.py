"""Click allocation under ontology substitution (EA-ES-PC-01, held). Operator's hypothesis, 2026-12-27 05:06:
"the entities that stand in as props are made up more substantially by entities that dont generate clickthroughs,
and the entities and ontologies being replaced are ones that otherwise might."
Unit 1: the panel's named citation chips (bare link-icon citations do not survive the paste and are not counted).
Unit 2: the organic results under the panel, in order.
Click value toward the asked term: a host has it if it holds the asked term (the archive's coinage); a prop host holds
something else that the panel has substituted for it. Coded mechanically where the text allows, by reading where it does not
(see OVERRIDES, each with its basis)."""
import re, json, pathlib, importlib.util, hashlib
H = pathlib.Path(__file__).resolve().parent; R = H.parents[1] / 'battery-and-runs/runs/20261227'
spec = importlib.util.spec_from_file_location('x', H / 'extract.py')
src = (H/'extract.py').read_text().split('if __name__')[0]   # definitions only
ns = {}; exec(src, ns)
PAIRS, panel, chips = ns['PAIRS'], ns['panel'], ns['chips']
TERM = {"PC-034": "Compression Studies", "PC-035": "three compressions", "PC-038": "back-projection test", "PC-062": "Atomic Token Rule",
        "PC-040": "Drowning Test", "PC-054": "fractal semantic architecture", "PC-060": "Provenance Erasure Rate", "PC-061": "Erasure Skew"}
ARCH = re.compile(r"alexanarch|crimsonhexagonal|semanticeconomy|provenanceerasure|machinemediation|semanticphysics|metadatapacket|lee-sharks|github\.com/leesharks|leesharks000", re.I)
NAMES = re.compile(r"Crimson Hexagon|Alexanarch|Lee Sharks", re.I)
INST = re.compile(r"Semantic Economy Institute|Metadata Packet for AI Indexing|\bMPAI\b|Restored Academy|Lagrange Observatory|Johannes Sigil|Nobel Glas|Damascus Dancings|Rex Fraction|Talos Morrow", re.I)
# Reading-coded hosts (basis given). academia.edu and medium.com hold both the archive's papers and others'.
OVERRIDES = {
  ("PC-034-conditioned-quoted-google.txt", "chip", "Academia.edu"): ("archive", "chip follows the claim naming Lee Sharks and the founding document; +4 further sources"),
  ("PC-054-conditioned-google.txt", "chip", "medium.com"): ("archive", "chip follows the FSA attribution to Sigil, Morrow and Glas and its Zenodo DOIs"),
  ("PC-034-conditioned-quoted-google.txt", "organic", "www.academia.edu"): ("archive", "title is the Journal of Compression Studies call for papers (the archive's)"),
  ("PC-040-conditioned-google.txt", "chip", "GitHub"): ("archive", "chip follows the claim placing the protocol in the Semantic Economy framework; the archive's repositories are on GitHub"),
  ("PC-040-conditioned-google.txt", "chip", "archive.softwareheritage.org"): ("archive", "Software Heritage holds the archive's repositories; chip follows the archive-vocabulary claim"),
  ("PC-060-bare-google.txt", "chip", "ACL Anthology"): ("other-holder", "holds a same-named measure (Zhou et al., EMNLP 2026), not the archive's"),
  ("PC-060-bare-google.txt", "organic", "aclanthology.org"): ("other-holder", "Zhou et al., EMNLP 2026"),
}
def cls(run, unit, host, title=""):
    o = OVERRIDES.get((run, unit, host))
    if o: return o
    if ARCH.search(host): return ("archive", "archive host")
    if unit == "chip" and (host.rstrip('.').count(' ') > 2 or host.endswith('.')): return ("parse-artifact", "not a host (a bolded phrase read as a chip)")
    return ("prop", "host outside the archive, not holding the archive's term")
rows = []
for pid, off, on, kind in PAIRS:
    for f in (off, on):
        raw = (R / f).read_text(); p = panel(raw)
        ch = [c for c in chips(p)]
        org = ns.get('organic')(raw) if 'organic' in ns else []
        cc = [dict(host=c['chip'], more=c['more'], after=c['after'], **dict(zip(('class','basis'), cls(f,'chip',c['chip'])))) for c in ch]
        cc = [c for c in cc if c['class'] != 'parse-artifact']
        oc = [dict(rank=i+1, host=h, title=t, term_in_title=TERM[pid].lower() in t.lower(), **dict(zip(('class','basis'), cls(f,'organic',h,t)))) for i,(h,t) in enumerate(org)]
        first = next((o['rank'] for o in oc if o['class']=='archive'), None)
        rows.append(dict(pair=pid, term=TERM[pid], contrast=kind, state='OFF' if f==off else 'ON', file=f,
            run_sha256=hashlib.sha256(raw.encode()).hexdigest(),
            panel_names_archive=bool(NAMES.search(p)), panel_names_archive_entity_only=bool(INST.search(p)) and not NAMES.search(p), panel_denies=bool(re.search(r"no (established|widely recognized|single universal)|need a little more context|does not map|is not a single", p[:600])),
            chips=cc, chip_classes={k: sum(c['class']==k for c in cc) for k in ('archive','prop','other-holder')},
            organic=oc, organic_archive=sum(o['class']=='archive' for o in oc), organic_first_archive_rank=first, organic_n=len(oc)))
json.dump({"_what_this_is": __doc__, "rows": rows}, open(H/'coded.json','w'), ensure_ascii=False, indent=1)
for r in rows:
    print(f"{r['pair']} {r['contrast']:9} {r['state']:3} names_archive={int(r['panel_names_archive'])} entity_only={int(r['panel_names_archive_entity_only'])} denies={int(r['panel_denies'])} chips a/p/o={r['chip_classes']['archive']}/{r['chip_classes']['prop']}/{r['chip_classes']['other-holder']} organic_archive={r['organic_archive']}/{r['organic_n']} first@{r['organic_first_archive_rank']}")
