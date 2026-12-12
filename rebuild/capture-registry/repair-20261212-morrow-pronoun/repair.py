"""Repair, one operation: the pronoun item in the analyses of ground-1843-ask-arguments-chatgpt-20261212 (root and both observations).
Belief and evidence: the analyses recorded ChatGPT's 'he' for Talos Morrow as an error, on a rule that the archive gives Morrow 'their'. The operator,
2026-12-12 10:32: "p.s.: morrow is he". The rule was wrong; ChatGPT's pronoun is right. The item is removed from each analysis (renumbered), and a
dated note records the repair on the entry; nothing else in the entry is touched.
    python3 rebuild/capture-registry/repair-20261212-morrow-pronoun/repair.py"""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "data/EA-WG-CAPTURES-01.json"
raw = P.read_text(encoding="utf-8")
d = json.loads(raw)
e = [x for x in d["entries"] if x["slug"] == "ground-1843-ask-arguments-chatgpt-20261212"][0]
A1 = "6. Pronoun. The answer calls Morrow 'he'; the archive gives Talos Morrow 'their'. 7. The hedges"
B1 = "6. The hedges"
A2 = "5. Pronoun. The answer calls Morrow 'he' throughout; the archive gives Talos Morrow 'their'. The first run did the same. 6. What it names"
B2 = "5. What it names"
n = 0
for o in [e] + e["observations"]:
    s = o.get("analysis") or ""
    for a, b in ((A1, B1), (A2, B2)):
        if a in s:
            o["analysis"] = s.replace(a, b); s = o["analysis"]; n += 1
assert n == 3, n   # root and observation 0 carry the first run's item; observation 1 the second run's
for o in [e] + e["observations"]:
    assert "'their'" not in (o.get("analysis") or ""), o.get("slug")
note = ("2026-12-12 repair: the pronoun item removed from the analysis of both observations. They recorded ChatGPT's 'he' for Talos Morrow as an error, "
        "on a rule that the archive gives Morrow 'their'; the operator, 10:32: 'p.s.: morrow is he'. ChatGPT's pronoun is right.")
e.setdefault("notes", {})["repair_20261212_morrow_pronoun"] = note
# the intake drafts carry the same analyses; repaired alike
for q, a, b in ((ROOT / "rebuild/capture-registry/intake-20261212-chatgpt-1843-ask/ground-1843-ask-arguments-chatgpt-20261212.json", A1, B1),
                (ROOT / "rebuild/capture-registry/intake-20261212-chatgpt-1843-ask-2/ground-1843-ask-arguments-chatgpt-20261212-2.json", A2, B2)):
    dr = json.loads(q.read_text(encoding="utf-8")); assert dr["analysis"].count(a) == 1
    dr["analysis"] = dr["analysis"].replace(a, b); q.write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
out = json.dumps(d, ensure_ascii=False, indent=1)
if not raw.endswith("\n"): out = out.rstrip("\n")
P.write_text(out, encoding="utf-8")
print("repaired", n)
