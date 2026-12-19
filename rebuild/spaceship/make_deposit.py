"""Candidate v1.0, issue body and session packet for the deposit of "Revelation Has a Spaceship" (EA-REVFIRST-SPACESHIP-01), by Jack Feist,
in New Human 2, with the SPXI Protocol v0.2 (#755) treatment applied before mint, in the form of the #1858-#1860 scripts.
The author, 2026-12-18 22:50: "and then rev has a spaceship, too. jack feist. new human 2." / "and revfirst" / "obviously once nero clears".
    python3 rebuild/spaceship/make_deposit.py 1861 <HEX>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/ea-revfirst-spaceship-01/body.md --issue-number 0 --family COMPOSITIONAL --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number 1861 --packet data/internal-deposit-requests/ea-revfirst-spaceship-01/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number 1861 --from-stage validate --no-push
  then the registry's journal field is set to "New Human 2" (the stored form on the venue's deposits), with snapshot_of."""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
SP = load("spxi", ROOT / "scripts/spxi_v02_treat.py")
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
slug = "ea-revfirst-spaceship-01"
WORK = "https://www.revelationfirst.com/unfolding/notebook/work/spaceship/REVELATION-HAS-A-SPACESHIP.md"
PAGE = "https://www.revelationfirst.com/revelation-has-a-spaceship/"
t0 = "Revelation Has a Spaceship"; title = t0 + " (EA-REVFIRST-SPACESHIP-01)"
s = (H / "working-v0.1.md").read_text(encoding="utf-8")
a = "*Working file v0.1, 18 December 2026. Draft, not deposited. Byline and venue to be settled at deposit.*"
assert s.count(a) == 1
s = s.replace(a, "**Designation:** EA-REVFIRST-SPACESHIP-01 · v1.0 · 18 December 2026\n\n**Byline:** Jack Feist · New Human 2\n\n"
    "**Status.** Deposited 18 December 2026 at Lee Sharks's word, 22:50: \"and then rev has a spaceship, too. jack feist. new human 2.\" The essay is as the author gave it, with \"QED\" as its last line at his word (\"QED to draft\", 22:30).")
assert s.startswith("# " + t0 + "\n") and s.rstrip().endswith("QED")
(H / "candidate-v1.0.md").write_text(s, encoding="utf-8")
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
FV = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": "Feist, Jack", "ORCID": "0009-0000-1599-0703", "Date": "2026-12-18",
 "Description": ("An essay by Jack Feist, in New Human 2, on the literary precedence of Revelation. It argues that Revelation is a greater literary work than any Pauline epistle, individually or in sum, and one of the greatest literary works ever made. "
   "Revelation makes a world: a city that descends from heaven with its own light, river, food and gates, a city that is a bride who speaks, and dragons. Its figures (the wounded lamb that stands, the woman clothed with the sun, the eaten book, Babylon and her merchants, the mark required for buying and selling) share a grammar, and its sevens, songs and refrains give its audience something to carry. "
   "The letters' great passages, collected, do not make that architecture; great images cannot be accumulated into a greater composition by arithmetic. Placing the book last as an appendix is named a failure of literary judgment. The measures of greatness offered are how much experience a work can continue to organize, and whether returning to it produces more than the interpretation that sent the reader there."),
 "Content Type": "Essay; literary criticism (New Human 2)",
 "License": "CC-BY-4.0",
 "Substrate Disclosure": ("Written by Lee Sharks under the heteronym Jack Feist and given in session on 18 December 2026 (22:30), with the instruction \"QED to draft\"; byline and venue at his word, 22:50. "
   "Claude (TACHYON; Claude Opus 5.5, Anthropic) prepared the deposit, added \"QED\" as the last line as instructed, and checked the verses the essay relies on against the seated Nestle 1904 (Rev 10:10; 18:13; 19:13; 21:25; 22:2; 22:17); the text is otherwise as given. "
   "The Crimson Hexagonal Archive is credited as contributor. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("Revelation Has a Spaceship, Jack Feist, New Human 2, Revelation, literary greatness, world-making, the New Jerusalem, the descending city, the bride, the dragon, the wounded lamb, the woman clothed with the sun, the eaten book, Babylon, the merchants of Babylon, the mark of the beast, "
   "the Logos, sevens, Pauline epistles, Dante, Milton, Blake, Revelation First, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([WORK + " — the working file", PAGE + " — the essay's page on revelationfirst.com",
   "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #1204 — New Human 2, the charter", "AXN deposit #755 — SPXI Protocol v0.2"]),
 "Version": "v1.0"}
body = s.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": t0, "title": title, "title_line": title,
                           "name": "Jack Feist", "name_note": "Jack Feist is a heteronym of Lee Sharks", "position": "in New Human 2", "date": "2026-12-18", "registry": reg})
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in FV.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
wiki = ("Revelation Has a Spaceship (EA-REVFIRST-SPACESHIP-01) is a 2026 essay by Jack Feist, a heteronym of Lee Sharks, published in New Human 2 and deposited in the Crimson Hexagonal Archive on 18 December 2026. "
  "It argues that Revelation is a greater literary work than any Pauline epistle, singly or together, because it makes a world: a descending city with its own light, river, food and open gates, figures that share one grammar, and an architecture of sevens and refrains that its audience can carry. "
  "It holds that the letters' great passages cannot be added up into such a composition, and that placing Revelation last as an appendix is a failure of literary judgment.")
rel = [(1755, "Revelation First, the framework hologram"), (1204, "New Human 2, the venue's charter"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
SNAP = {"surface": "the Revelation Has a Spaceship working file", "date": "2026-12-18", "living": [{"label": "revelationfirst.com, the working file", "url": WORK}, {"label": "revelationfirst.com/revelation-has-a-spaceship", "url": PAGE}]}
(H / "snapshot_of.json").write_text(json.dumps(SNAP, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
