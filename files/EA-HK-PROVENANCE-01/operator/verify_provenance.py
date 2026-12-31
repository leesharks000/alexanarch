#!/usr/bin/env python3
"""Verifier of EA-HK-PROVENANCE-01 (after verify_daffodils.py, #1753 T1-T17 as they apply). Laws record; they do not prevent:
results are written to 10-verification.json and nothing is blocked.
   python3 verify_provenance.py <alexanarch root> <kernel dir>"""
import json, sys, pathlib, re, hashlib, yaml
ROOT, KD = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
REG = {r["deposit_number"]: r for r in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
L = lambda f: [json.loads(l) for l in (KD / f).read_text(encoding="utf-8").splitlines() if l.strip()]
Y = lambda f: yaml.safe_load((KD / f).read_text(encoding="utf-8"))
K, O, Q, T9, I = Y("00-kernel.yaml"), Y("01-ontology.yaml"), Y("06-questions.yaml")["questions"], Y("09-tests.yaml"), Y("11-integrity.yaml")
G = json.loads((KD / "02-graph.jsonld").read_text(encoding="utf-8")); C = L("03-claims.jsonl"); CL = {c["id"]: c for c in C}
norm = lambda s: re.sub(r"\s+", " ", (s or "").replace("*", "").replace("\u2019", "'").replace("\u2018", "'"))
nodes = {x["@id"]: x for x in G["@graph"]}; res = {}
def T(n, ok, d): res[n] = {"pass": bool(ok), "detail": d}

# T1 — every seated record resolves to its registry AXN and hash
bad = [x["@id"] for x in G["@graph"] if x.get("@type") == "Record" and (x["axn"] != REG[x["deposit"]]["axn"] or x["sha256"] != REG[x["deposit"]]["hash"])]
nrec = sum(1 for x in G["@graph"] if x.get("@type") == "Record"); nsurf = sum(1 for x in G["@graph"] if x.get("@type") == "SurfaceRecord")
T("T1 records resolve", not bad, f"{nrec} seated records, {nsurf} retrieved witnesses; mismatched: {bad}")

# T2 — every quotation binds to its record's seated text or description
SURF = {x["@id"]: x for x in G["@graph"] if x.get("@type") == "SurfaceRecord"}
SEED = KD.parent / "seed"
def src(rec):
    if str(rec).startswith("rec:"):
        n = int(rec[4:]); r = REG[n]
        return norm((ROOT / r["full_text_path"].lstrip("/")).read_text(encoding="utf-8", errors="ignore")) + " " + norm(r.get("description"))
    name = rec.split(":", 1)[1]
    return norm((SEED / f"{name}.md").read_text(encoding="utf-8", errors="ignore"))
unb = [c["id"] for c in C if c["target"].get("exact") and norm(c["target"]["exact"]) not in src(c["target"]["record"])]
T("T2 quotations bind", not unb, f"{len(C)} claims; unbound: {unb}")

# T3 — every witness is retrieved, hashed, and its stored text matches the hash the kernel carries
import hashlib as _h
uw = O["seed_witnesses"]
nohash = [k for k, w in uw.items() if not w.get("text_sha256") or not w.get("basis")]
stale = [k for k, w in uw.items()
         if (SEED / f"{k.split(':')[1]}.md").exists()
         and _h.sha256((SEED / f"{k.split(':')[1]}.md").read_bytes()).hexdigest() != w["text_sha256"]]
missing = [k for k in uw if not (SEED / f"{k.split(':')[1]}.md").exists()]
surf_claims = [c["id"] for c in C if not str(c["target"]["record"]).startswith("rec:")]
T("T3 seed retrieved and hashed", not nohash and not stale and not missing,
  f"{len(uw)} witnesses, {len(surf_claims)} claims bound to them; without a hash or basis: {nohash}; stale: {stale}; text absent: {missing}")

# T4 — relations in policy
pol = O["relation_policy"]; ev = [e for e in G["edges"] if e["family"] == "evidentiary"]
off = [f"{e['source']} -{e['relation']}-> {e['target']}" for e in ev if e["relation"] not in pol or e["licensed_dimension"] != pol[e["relation"]]]
T("T4 relations in policy", not off, f"{len(ev)} evidentiary edges; off-policy: {off}")

# T5 — every introduction carries a basis; unresolved ones are marked
T("T5 introductions marked", all(c["introduced"].get("basis") for c in C),
  f"unresolved and marked: {[c['id'] for c in C if c['introduced'].get('date') is None]}")

# T6 — every edge endpoint is declared
ids = set(nodes) | {f"claim:{c['id']}" for c in C} | {f"body:{b}" for b in O["evidence_bodies"]} | {f"stratum:{s}" for s in O["strata"]} | {f"cluster:{c}" for c in O["clusters"]}
und = sorted({e[k] for e in G["edges"] for k in ("source", "target") if e[k] not in ids})
T("T6 endpoints declared", not und, f"undeclared: {und}")

# T7 — every node declares a body and a stratum
nb = [x["@id"] for x in G["@graph"] if x.get("@type") in ("Record", "SurfaceRecord") and (not x.get("body") or not x.get("stratum"))]
T("T7 nodes carry body and stratum", not nb, f"nodes without a body or stratum: {nb}")

# T8 — historical reconstruction: at 2026-08-14, before the backward extension, no claim of S6 or S7 is introduced
late = [c["id"] for c in C if c["target"]["record"] in ("rec:1485","rec:1512","rec:1823","rec:1846") and (c["introduced"].get("date") or "9999") <= "2026-08-14"]
T("T8 historical reconstruction at 2026-08-14", not late, f"backward-extension claims wrongly present before 2026-08-15: {late}")

# T9 — every body states its rule, and every claim's body is defined
nr = [b for b, v in O["evidence_bodies"].items() if not v.get("rule")]
ub = sorted({c["body"] for c in C} - set(O["evidence_bodies"]))
T("T9 bodies and rules", not nr and not ub, f"{len(O['evidence_bodies'])} bodies; without a rule: {nr}; claim bodies undefined: {ub}")

# T10 — captures state their limit
caps = L("07-captures.jsonl")
cb = [c["slug"] for c in caps if "address only" not in (c.get("establishes") or "") or not c.get("distortion")]
T("T10 captures bounded", not cb, f"{len(caps)} captures; unbounded or without a recorded distortion: {cb}")

# T11 — questions complete
need = ("posed_by", "body", "bears_on", "instrument", "read_first", "how_a_researcher_asks", "how_a_machine_investigates", "advances", "retreats")
qbad = [q["id"] for q in Q if any(not q.get(k) for k in need)]
T("T11 questions complete", not qbad, f"{len(Q)} questions; incomplete: {qbad}")

# T12 — the symmetric ledger: a row per body, both sides stated, something withheld from both
rows = K["symmetric_ledger"]["rows"]; asym = []
for b, row in rows.items():
    for side in ("framework", "rival"):
        cell = row.get(side) or {}
        if not cell.get("text"): asym.append(f"{b}:{side} has no text")
        for w in cell.get("warrants", []):
            if w not in CL: asym.append(f"{b}:{side}:{w} is not a claim")
    if not row.get("withheld_from_both"): asym.append(f"{b}: nothing withheld stated")
T("T12 ledger symmetric", not asym and set(rows) == set(O["evidence_bodies"]),
  f"rows {sorted(rows)}; bodies {sorted(O['evidence_bodies'])}; defects: {asym}")

# T13 — the rival is carried with a status on every body
rv = K["rival"]["status_by_body"]; rvbad = [b for b in O["evidence_bodies"] if b not in rv or not rv[b].get("state")]
T("T13 rival evaluated on every body", not rvbad and bool(K["rival"].get("stated_at_strength")),
  f"bodies without a rival status: {rvbad}; rival stated at its own strength: {bool(K['rival'].get('stated_at_strength'))}")

# TA — every adversarial query names a defined failure flag
flags = set(O["failure_flags"]); unk = [a["query"] for a in T9["adversarial_queries"] if not set(a.get("fail_if") or []) & flags]
T("TA adversarial queries name defined flags", not unk, f"{len(T9['adversarial_queries'])} queries; naming no defined flag: {unk}; flags defined: {len(flags)}")

# T16 — the kernel's prose agrees with its own lists
summ = K["compression_survival_summary"]; t16 = []
for n in ("The phrase is not the framework", "Martin", "22 November 2025", "2 January", "6 January", "#210", "#250", "#716", "#1469", "#1386", "#1485", "#1512", "#1757", "#1823", "#1846", "#1889", "Two hundred and ninety-seven", "two of its three core dimensions", "nine and a half months"):
    if n not in summ: t16.append(f"{n} missing from the summary")
if K["framework"]["extent"]["active_records_naming_the_term"] != 297: t16.append("extent count disagrees")
if not all(q in K["lines_of_research"] for q in [x["id"] for x in Q]): t16.append("a question is not listed in lines_of_research")
if set(K["failure_flags"]) != set(O["failure_flags"]): t16.append("failure flags differ between kernel and ontology")
if not O.get("fragment_not_whole"): t16.append("FRAGMENT != WHOLE not declared")
for inv in ("forward_and_backward", "extraction_not_omission", "received_cited", "later_not_rival", "frame_level_provenance"):
    if inv not in K["invariants"]: t16.append(f"{inv} is not an invariant")
if "no later" not in K["rival"]["built_from"]: t16.append("rival not declared free of later use")
if not K["map"].get("sha256"): t16.append("map not hashed into the kernel")
T("T16 prose agrees with lists", not t16, f"defects: {t16}")

# T17 — integrity manifest hashes every file it does not except
files = sorted(p.name for p in KD.iterdir() if p.is_file() and p.name not in ("11-integrity.yaml", "10-verification.json"))
stale = [f for f in files if I["files"].get(f) != hashlib.sha256((KD / f).read_bytes()).hexdigest()]
T("T17 integrity manifest current", not stale, f"{len(files)} files hashed; stale: {stale}")

# back-projection v0.1 — structural presence of the must-survive list in scope A (00 + 01)
A = json.dumps(K, ensure_ascii=False) + json.dumps(O, ensure_ascii=False)
probe = {
 "the identity and its status": ["EA-HK-PROVENANCE-01", "not yet deposited"],
 "the five bodies and their rules": ["RA:", "RM:", "RH:", "RP:", "R4 of #1753"],
 "the received use, cited": ["Martin", "Past & Present", "gtaf032", "Toshakhana"],
 "the phrase is not the framework": ["phrase_not_framework", "PHRASE_AS_FRAMEWORK", "not the source of the framework"],
 "the founding": ["#209", "#250", "PER = Uᵤ / Uₜ"],
 "the definition and extraction": ["systematic loss of authorial lineage", "extraction, not omission"],
 "both extensions": ["forward", "backward", "reading-capacity erasure"],
 "the political economy": ["Erasure Skew", "whom the loss falls on"],
 "the third domain": ["AI-mediated production", "process provenance"],
 "the backward spine": ["first summary layer", "2,600-year"],
 "the capacity form": ["Galatians 1:12", "capacity"],
 "Marx": ["symbolic alienation overturned first"],
 "the frame-level finding": ["frame_provenance", "two of its three core dimensions"],
 "the priority record": ["Zhou", "nine and a half months", "priority of conception"],
 "later not rival": ["later_not_rival", "LATER_AS_PRIOR"],
 "the rival at its strength": ["stated_at_strength", "descriptive"],
 "the symmetric ledger": ["withheld_from_both"],
 "the lines of research": ["Q2-correction-uptake", "Q4-1878-erratum"],
 "FRAGMENT != WHOLE": ["fragment_not_whole"],
}
present = {k: all(p in A for p in v) for k, v in probe.items()}
y = sum(present.values()) / len(present)
T("BP v0.1 structural presence (scope A; string probes, not reconstruction)", y >= K["acceptance"]["threshold"],
  f"yield {y:.3f} against {K['acceptance']['threshold']}; missing: {[k for k, v in present.items() if not v]}")

out = {"id": K["id"] + "/verification", "mode": "against the archive clone", "kernel_version": K["version"], "built": K["built"],
       "results": res, "passed": sum(v["pass"] for v in res.values()), "of": len(res),
       "not_checked": ["whether a proposition is right or a warrant sufficient",
                       "back-projection v1.0 (reconstructive validity), which needs a reader on scope A",
                       "whether the S0 search is exhaustive; it is bounded and stated as such",
                       "whether the composition layer's behaviour has changed since the two captures"]}
(KD / "10-verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in res.items(): print(("PASS " if v["pass"] else "FAIL ") + k + " — " + v["detail"][:190])
print(f"\n{out['passed']} of {out['of']} passed")
