"""Revise the 2026-12-14 observation on iftrue-1847-ask-arguments-chatgpt-20261213 in place with round 3 (received 10:56 EST,
after the two-round observation was seated). revise_capture_entry.py revises roots only; this replaces the observation's content
fields from the re-authored draft and keeps its identity (slug, obs_id, date, cite, axn) and its intake-computed fields
(per, per_dim, es_applicability), which rest on round 1's per_reading, unchanged by round 3."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]; H = pathlib.Path(__file__).resolve().parent
REG = ROOT / "data/EA-WG-CAPTURES-01.json"
reg = json.loads(REG.read_text(encoding="utf-8"))
dr = json.loads((H / "iftrue-1847-ask-arguments-chatgpt-20261214.json").read_text(encoding="utf-8"))
e = [x for x in reg["entries"] if x.get("slug") == "iftrue-1847-ask-arguments-chatgpt-20261213"]; assert len(e) == 1; e = e[0]
o = [x for x in e["observations"] if x.get("slug") == dr["slug"]]; assert len(o) == 1; o = o[0]
assert o["date"] == dr["date"] and e["q"] == dr["q"] and o["surface"] == dr["surface"]
before = len(o["transcript"])
for k in ("transcript", "d", "analysis", "findings", "reading", "transcript_class", "transcript_complete", "transcript_read", "per_note", "cite_list", "cites"):
    o[k] = dr[k]
print("transcript", before, "->", len(o["transcript"]))
# the registry's own serialization: detect and keep it
raw = REG.read_text(encoding="utf-8")
ind = 1 if raw.startswith("{\n \"") else (2 if raw.startswith("{\n  \"") else None)
REG.write_text(json.dumps(reg, ensure_ascii=False, indent=ind) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
