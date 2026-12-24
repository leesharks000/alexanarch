"""#1530 consent clause dated (Lee Sharks, 2026-12-24 13:35 EST: "yes, both").
Belief and evidence: #1530's substrate field said the originating observation was "named with her standing consent" — a present state,
untrue since the withdrawal of 2026-10-22, and the clause #1527 had dated on 2026-10-24 and #1528 on 2026-12-22. Searched first: every
"standing consent" in records, pages and deposit files; the others are dated errata records of the earlier corrections, and #1434's change
log of its own date. The clause sits in the registry substrate and the deposit file's frontmatter, not the seated text: the hash and AXN
are unaffected.
    python3 rebuild/withdrawals-20261220/consent_clause_1530_20261224.py ; python3 scripts/rerender_records.py 1530 ; python3 scripts/regenerate_surfaces.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
OLD = "published independently as a correspondent's paper on 2026-08-20, named with her standing consent,."
NEW = "published independently as a correspondent's paper on 2026-08-20, named at deposit with her consent, which she withdrew on 2026-10-22."
regp = ROOT / "data/registry.json"; reg = json.loads(regp.read_text(encoding="utf-8"))
e = next(d for d in reg["deposits"] if d["deposit_number"] == 1530)
s = e["substrate"]; assert s.count(OLD) == 1; e["substrate"] = s.replace(OLD, NEW)
dp = ROOT / f"data/deposits/AXN-{e['hex']}.md"; t = dp.read_text(encoding="utf-8"); assert t.count(OLD) == 1; dp.write_text(t.replace(OLD, NEW), encoding="utf-8")
e.setdefault("modifications", []).append({"date": "2026-12-24", "field": "substrate", "reason": "consent clause dated, as on #1527 (2026-10-24) and #1528 (2026-12-22)", "was": s, "now": e["substrate"]})
e["errata"] = (e.get("errata") or []) + [{"date": "2026-12-24", "kind": "metadata correction", "locus": "the substrate disclosure",
    "was": "the originating observation said to be named with a consent that read as current", "now": "\"named at deposit with her consent, which she withdrew on 2026-10-22\"",
    "reason": "A statement true at deposit, dated so that it does not read as current; #1527 and #1528 carry the same clause dated.", "raised_by": "Lee Sharks, 2026-12-24 13:35 EST", "status": "recorded"}]
e["date_modified"] = "2026-12-24"
regp.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"); print("1530 ok", e["axn"])
