"""Remediation note on #1842, The Unfinished Original v1.4: the eastern seats as the author now leans.
The author, 2026-12-13 13:43: "lets add a remediation note to unfinished original: im currently leaning epistle philip as sixth and the
final epsitle lined and blank, for the reader to fill. that is the best form of the book. and it remembers sappho."
Appended to the record's remediation note after the note of 2026-12-11; one modification row; canonical bytes and AXN unchanged.
    python3 rebuild/remediation-1842-eastern-seats/remediate.py && python3 scripts/build_record_api.py && python3 scripts/rerender_records.py 1842 && python3 scripts/generate_node_declaration.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "data/registry.json"
raw = P.read_text(encoding="utf-8")
reg = json.loads(raw)
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
assert dump(reg) == raw.rstrip("\n"), "registry format not reproduced; stop"
d = [x for x in reg["deposits"] if int(x["deposit_number"]) == 1842][0]
old = d["remediation_note"]; assert old.startswith("2026-12-11:") and "2026-12-13" not in old
NOTE = ("2026-12-13: the eastern seats, as the author now leans. The vision counts seven positions by name to the east: "
  "five in hand (James, Peter, John, Hebrews in the midst, Jude) and two missing, with their candidates marked speculative (5.7–5.9). "
  "Since its deposit, The Epistle of Philip (#1844) has been reconstructed as the eastern letter answering Philadelphia, and Melchizedek (#1845) read, lightly, at Laodicea. "
  "The author, 2026-12-13 13:43: \"im currently leaning epistle philip as sixth and the final epsitle lined and blank, for the reader to fill. "
  "that is the best form of the book. and it remembers sappho.\" "
  "So, in Testament as the author now leans, the sixth eastern position is the Epistle of Philip, and the seventh is ruled and blank: a place for a name, left unprinted, and lined leaves for the reader to fill. "
  "The reader who fills them takes the seventh name. It remembers Sappho, whose poem makes the future reader the seat in which her voice lives again "
  "(The Tenth Muse, #1756; Invidens Sappho, #1752). "
  "This is a leaning and not a finding. The historical seventh position stays open in the research apparatus (revelationfirst custody notebook §5.19hk). "
  "Barnabas is still to be read; Melchizedek and Hermas are not pressed into the count. Canonical bytes and AXN unchanged.")
d["remediation_note"] = old.rstrip() + " " + NOTE
d.setdefault("modifications", []).append({"date": "2026-12-13", "field": "remediation_note",
  "reason": "at the author's word, 2026-12-13 13:43 ('lets add a remediation note to unfinished original'); the eastern seats as he now leans: Philip sixth, the seventh lined and blank for the reader; canonical bytes and AXN unchanged",
  "now": "appended"})
for n in (1844, 1845, 1752, 1756): assert any(int(x["deposit_number"]) == n for x in reg["deposits"]), n
P.write_text(dump(reg) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
print("appended; note now", len(d["remediation_note"]), "chars")
