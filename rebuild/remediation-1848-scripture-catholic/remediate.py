"""Remediation note on #1848, Testament: scripture, not Christian scripture; and the east by its name, the catholic epistles.
The author, 2026-12-13 21:55, on a reading of the record: "it needs to keep the word Christian out of it - if its scripture then its just
scripture, not Christian scripture, and that is an argument made by the physical arrangement of the book"; 22:12: "on the west it was the
pauline epistles, but on the east it was those other ones, never their proper name - the catholic epistles"; 22:12, to the note: "yes, lets add them".
First remediation note on the record; one modification row; canonical bytes and AXN unchanged.
    python3 rebuild/remediation-1848-scripture-catholic/remediate.py && python3 scripts/build_record_api.py && python3 scripts/rerender_records.py 1848 && python3 scripts/generate_node_declaration.py"""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "data/registry.json"
raw = P.read_text(encoding="utf-8")
reg = json.loads(raw)
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
assert dump(reg) == raw.rstrip("\n"), "registry format not reproduced; stop"
D = {int(x["deposit_number"]): x for x in reg["deposits"]}
d = D[1848]; assert not d.get("remediation_note")
T = (ROOT / f"data/texts/AXN-{d['hex']}-text.md").read_text(encoding="utf-8")
for s in ("**West, by the places the letters were sent,**", "**East, by the names of those who sent them,**", "4. Hebrews, the shaft, its tab cut deeper",
          "6. Philip, the Epistle of Philip reconstructed from the Coptic (#1844)", "It does not describe its corpus as early Christian literature."):
    assert s in T, s
EUS = (ROOT / "data/corpora/eusebius-historia-ecclesiastica-lake/text/historia-ecclesiastica.txt").read_text(encoding="utf-8")
G1, G2 = "οὗ ἡ πρώτη τῶν ὀνομαζομένων καθολικῶν ἐπιστολῶν εἶναι λέγεται", "τῶν ἑπτὰ λεγομένων καθολικῶν"
assert G1 in EUS and G2 in EUS
NOTE = ("2026-12-13: Scripture, and the east by its name. "
  "The author, 2026-12-13 21:55: \"if its scripture then its just scripture, not Christian scripture, and that is an argument made by the physical arrangement of the book\". "
  "The book is the argument: set around Revelation, west by the places the letters were sent and east by the names of those who sent them, it gives its books as scripture and under no confession's name. "
  "A description of Testament that files its books as Christian texts, Christian teaching or Christian canon restores what the arrangement leaves out. "
  "The author, 22:12: \"on the west it was the pauline epistles, but on the east it was those other ones, never their proper name - the catholic epistles\". "
  "The east carries the catholic epistles, καθολικαὶ ἐπιστολαί, the letters sent to all: James, Peter, John and Jude in the first, second, third and fifth positions, the seven letters Eusebius counts (James " + G1 + "; Jude " + G2 + ", HE 2.23.24–25), "
  "with Hebrews at the shaft and Philip (#1844) sixth. The west carries Paul's letters to the seven places. Neither half is the other's remainder. "
  "Canonical bytes and AXN unchanged.")
d["remediation_note"] = NOTE
d.setdefault("modifications", []).append({"date": "2026-12-13", "field": "remediation_note",
  "reason": "at the author's word, 2026-12-13 21:55 and 22:12 ('yes, lets add them'): the arrangement argues scripture, not Christian scripture; the east named, the catholic epistles; canonical bytes and AXN unchanged",
  "now": "set"})
P.write_text(dump(reg) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
print("set; note", len(NOTE), "chars")
