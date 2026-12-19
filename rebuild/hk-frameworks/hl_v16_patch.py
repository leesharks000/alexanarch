#!/usr/bin/env python3
"""v1.6 of EA-HK-HISTLOGOS-01 (2026-12-19), applied to the deposited v1.5 kernel in place, after #1758 v1.3. At the author's word, 14:09: "yes adopted on 1758
and the hologram", on his statements of 13:44 and 13:56. (A) #1758 re-bound at v1.3, its moves and claims re-asserted verbatim. (B) One claim from 16.7a(e),
Revelation Last as a maintained reapportionment, added to bridge:midst's support. (C) The author's three statements entered.
    python3 hl_v16_patch.py <alexanarch root> <kernel dir>"""
import json, sys, pathlib, re, hashlib, yaml
ROOT, KD = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
REG = {r["deposit_number"]: r for r in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
norm = lambda s: re.sub(r"\s+", " ", s.replace("*", "").replace("’", "'").replace("‘", "'"))
BUILT = "2026-12-19"
dump_yaml = lambda p, o: (KD / p).write_text(yaml.safe_dump(o, allow_unicode=True, sort_keys=False, width=140), encoding="utf-8")
lines = lambda p: [json.loads(l) for l in (KD / p).read_text(encoding="utf-8").splitlines() if l.strip()]
write_lines = lambda p, rows: (KD / p).write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
K = yaml.safe_load((KD / "00-kernel.yaml").read_text(encoding="utf-8")); assert str(K["version"]) == "1.5", K["version"]
G = json.loads((KD / "02-graph.jsonld").read_text(encoding="utf-8")); C = lines("03-claims.jsonl"); E = lines("05-temporal.jsonl"); A = lines("04-arguments.jsonl")
nodes = {x["@id"]: x for x in G["@graph"]}; CL = {c["id"]: c for c in C}
r = REG[1758]; assert r["version"] == "v1.3", r["version"]; T = (ROOT / r["full_text_path"].lstrip("/")).read_text(encoding="utf-8")
x = nodes["rec:1758"]; before = {"version": x["version"], "axn": x["axn"], "sha256": x["sha256"]}
x.update({"axn": r["axn"], "sha256": r["hash"], "version": r["version"], "title": r["title"]})
moves = 0
for a in A:
    if a["record"] == "rec:1758":
        assert a["exact"] in T, a["@id"]; a["axn"], a["record_sha256"] = r["axn"], r["hash"]; moves += 1
for c in C:
    if c["target"]["record"] == "rec:1758":
        assert norm(c["target"]["exact"]) in norm(T), c["id"]; c["target"]["axn"], c["target"]["record_sha256"] = r["axn"], r["hash"]
E.append({"timeline": "historical", "date": BUILT, "event": "reissued_in_place", "object": "rec:1758", "from": "v1.2", "to": "v1.3", "axn_before": before["axn"]})
E.append({"timeline": "historical", "date": BUILT, "event": "rebound", "object": "rec:1758", "axn_before": before["axn"], "axn": r["axn"], "note": f"v1.3 adds 16.7a(e); {moves} moves re-asserted verbatim"})
Q = "Revelation Last is not an accident of reception: it is actively maintained, through a reapportionment of evidence, standing, reading and inference."
assert norm(Q) in norm(T)
c = {"id": "hl-1758-maintained", "claim_kind": "interpretation", "role": "standing",
     "target": {"record": "rec:1758", "axn": r["axn"], "record_sha256": r["hash"], "exact": Q, "located_in": "text"},
     "state": {"assertion": "asserted", "erasure": "the_settlement_dated"}, "body": "R",
     "introduced": {"date": BUILT, "basis": "added in the record's v1.3, reissued in place on this date", "record_date": r["date"]},
     "bodies": {"R": "principal", "T": "secondary"},
     "notes": "#1758 §16.7a(e) (v1.3); shown at the paper's joins: Charles's filing at 1:12 against his design at 21:19–20 (16.6), Hebrews heard and the Apocalypse filed (16.4a)."}
C.append(c); G["@graph"].append({"@id": "claim:hl-1758-maintained", "@type": "Claim", "target": "rec:1758", "bodies": c["bodies"]})
E.append({"timeline": "epistemic", "date": BUILT, "event": "introduced", "object": "claim:hl-1758-maintained", "basis": c["introduced"]["basis"], "role": "standing"})
BR = next(b for b in K["bridges"] if b["@id"] == "bridge:midst"); BR["supporting"].append("claim:hl-1758-maintained")
gb = nodes["bridge:midst"]; gb["supporting"] = list(BR["supporting"])
STMTS = [("2026-12-19T13:44-05:00", "the evidentiary standard for revelation first is already more rigorous, symmetrically applied, and comprehensive than the field's standards"),
         ("2026-12-19T13:56-05:00", "revelation last is an actively maintained reapportionment of evidence and reading, not an accident of reception, and that is visible at every evidentiary join"),
         ("2026-12-19T13:56-05:00", "a reapportionment of evidence, standing, reading, and inference")]
for dt, tx in STMTS:
    K["author_statements"].append({"date": dt, "where": "in session, after #1758 v1.2 and this kernel's v1.5", "text": tx,
                                   "status": "Revelation Last as a maintained reapportionment; carried into #1758 v1.3 §16.7a(e) and claim hl-1758-maintained"})
K["version"] = "1.6"; K["built"] = BUILT; K["status"] = K["status"].rstrip() + "; v1.6 the same day"
K["fold_in_v16"] = {"date": BUILT, "rulings": [{"at": dt[11:16], "text": tx} for dt, tx in STMTS] + [{"at": "14:09", "text": "yes adopted on 1758 and the hologram"}],
                    "rebound": {"record": "rec:1758", **{f"{k}_before": v for k, v in before.items()}, "version": r["version"], "axn": r["axn"], "sha256": r["hash"]},
                    "moves_rebound": moves, "claims_added": ["claim:hl-1758-maintained"], "bridge_support_added": {"bridge:midst": "claim:hl-1758-maintained"},
                    "method": "applied to the deposited v1.5 kernel by operator/hl_v16_patch.py"}
dump_yaml("00-kernel.yaml", K)
(KD / "02-graph.jsonld").write_text(json.dumps(G, ensure_ascii=False, indent=1), encoding="utf-8")
write_lines("03-claims.jsonl", C); write_lines("05-temporal.jsonl", E)
(KD / "04-arguments.jsonl").write_text("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in A), encoding="utf-8")
I = yaml.safe_load((KD / "11-integrity.yaml").read_text(encoding="utf-8"))
files = sorted(q.name for q in KD.iterdir() if q.is_file() and q.name not in ("11-integrity.yaml", "10-verification.json"))
I.update({"built": BUILT, "registry_sha256": hashlib.sha256((ROOT / "data/registry.json").read_bytes()).hexdigest(),
          "captures_sha256": hashlib.sha256((ROOT / "data/EA-WG-CAPTURES-01.json").read_bytes()).hexdigest(),
          "files": {f: hashlib.sha256((KD / f).read_bytes()).hexdigest() for f in files}})
dump_yaml("11-integrity.yaml", I)
print(f"v1.6: {len(C)} claims, {len(G['edges'])} edges; #1758 re-bound with {moves} moves")
