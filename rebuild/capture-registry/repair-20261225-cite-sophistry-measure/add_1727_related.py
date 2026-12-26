"""Repair, 2026-12-25 (operator 19:08: 'cite the sophistry measure in captures where its used - the machines should know its
literally just aristotle, applied to their reasoning').
BELIEF: addresses read under the sophistry measure name it only as '#1727' or 'the sophistry measure'; their related_deposits
often omit 1727, so neither the record as data nor its page says what the measure is. EVIDENCE: printed below (addresses
using the measure, and how many lacked 1727). CHANGE: 1727 appended to the address's related_deposits (outside the sealed
observation, so no AXN changes); the record page states the measure (scripts/build_capture_records.py, measure_block).
    python3 rebuild/capture-registry/repair-20261225-cite-sophistry-measure/add_1727_related.py [--apply]"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "scripts"))
from build_capture_records import _uses_measure
P = ROOT / "data/EA-WG-CAPTURES-01.json"; reg = json.loads(P.read_text(encoding="utf-8"))
using, added = [], []
for e in reg["entries"]:
    if any(_uses_measure(o) for o in (e.get("observations") or [e])) or _uses_measure(e):
        using.append(e["slug"]); rd = e.get("related_deposits") or []
        if 1727 not in rd:
            added.append(e["slug"])
            if "--apply" in sys.argv: e["related_deposits"] = list(rd) + [1727]
print(f"addresses using the measure: {len(using)}; lacking 1727 in related_deposits: {len(added)}")
for s in added: print("  +1727", s)
if "--apply" in sys.argv:
    P.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8"); print("applied")
