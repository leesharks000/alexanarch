#!/usr/bin/env python3
"""mantle-bearing 1.44 (2026-12-10): the Open Relations Instrument's inspection packet, EA-MPAI-RELATIONS-01 v1.0 (#1840), entered beside the
fleet (#1702) and the datasets (#1701) as an inspectable evaluative document, at the author's word: 15:29, "lets make it an inspectable
capability inventory after the fashion of the living academy, datasets, or fleet deposits, and add to mantle bearing dataset on hf"; 17:08, "lets
address and go ahead and deposit and add to mantle-bearing". Its hologram, like theirs, is planned after EA-HK-FRAME-01 (#1753).
    python3 rebuild/mantle-bearing/v144_relations_instrument.py && python3 scripts/build_mantle_bearing_dataset.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "datasets/mantle-bearing/EA-MANTLE-BEARING-01-dataset.json"
d = json.loads(SRC.read_text(encoding="utf-8"))
if any(h["version"] == "1.44" for h in d["history"]): raise SystemExit("1.44 already applied")
assert d["history"][-1]["version"] == "1.43"
reg = {x["deposit_number"]: x for x in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
r, s = reg[1840], reg[1753]
assert "EA-MPAI-RELATIONS-01" in r["title"]
i = next(k for k, h in enumerate(d["holograms"]) if h["hologram"] == "hologram::hf-datasets")
# The specification as the registry now gives it (#1753 has been reissued since the fleet and datasets rows were entered; those rows are left as they stand).
spec = [{"deposit": 1753, "axn": s["axn"], "url": "https://www.alexanarch.org/s/records/1753/", "title": s["title"]}]
row = {"hologram": "hologram::relations-instrument", "item": "document::relations-instrument", "item_kind": "inspectable evaluative document",
       "governing_record": [{"deposit": 1840, "axn": r["axn"], "url": "https://www.alexanarch.org/s/records/1840/", "title": r["title"]}],
       "specification": spec,
       "status": "PLANNED: to be versioned after EA-HK-FRAME-01 (#1753), entered at the author's word of 2026-12-10",
       "hologram_record": None}
d["holograms"].insert(i + 1, row)
d["history"].append({"version": "1.44", "date": "2026-12-10", "note": (
    "The Open Relations Instrument (revelationfirst.com/relations/), its inspection packet EA-MPAI-RELATIONS-01 v1.0 (#1840), entered as an inspectable "
    "evaluative document beside the fleet (#1702) and the datasets (#1701), its hologram planned after EA-HK-FRAME-01 (#1753), at the author's word of "
    "2026-12-10 (15:29, 17:08). rebuild/mantle-bearing/v144_relations_instrument.py.")})
SRC.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
print("1.44 applied")
