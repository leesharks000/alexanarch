"""Editorial withdrawal of two /removals captures (operator, 2026-12-31 handoff, data-rhizome capture-holds/20261231-removals/HANDOFF.md;
reaffirmed 2027-01-01 15:07 EST: "i think we should withdraw the two captures to privately held that heavily redact enli material..really
im not trying to extend the conflict. and keep just the first one read /removals as a poem").

Withdrawn: removals-read-as-poem-rounds-chatgpt-20261222 (AXN:0E6F.CAPTURE), removals-page-reading-chatgpt-20261224 (AXN:0E8B.CAPTURE).
Kept: removals-read-as-poem-chatgpt-20261221 (AXN:0E64.CAPTURE), with its moved-ledger entry as it stands.
An editorial decision, not a compelled removal: the positions go to the withdrawn ledger with a neutral notice and are NOT listed on /removals/.
Exact private copies: data-rhizome capture-holds/20261231-removals/ (snapshot of 2026-12-31, current-state-20270101.json, working-files/).
    python3 rebuild/capture-registry/withdraw-20270101-editorial/withdraw.py"""
import json, pathlib, hashlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
S = {"removals-read-as-poem-rounds-chatgpt-20261222": "0E6F", "removals-page-reading-chatgpt-20261224": "0E8B"}
NOTICE = "Withdrawn from public circulation by editorial decision, 2026-12-31."
sh = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()

P = ROOT / "data/EA-WG-CAPTURES-01.json"; C = json.loads(P.read_text(encoding="utf-8"))
gone = [e for e in C["entries"] if e["slug"] in S]; assert len(gone) == 2
C["entries"] = [e for e in C["entries"] if e["slug"] not in S]
have = {r.get("slug_sha256") for r in C.get("_removals") or []}
for s in S:
    if sh(s) not in have:
        C["_removals"].append({"slug_sha256": sh(s), "date": "2027-01-01", "kind": "editorial withdrawal (decided 2026-12-31); not a compelled removal"})
if "total_captures" in C: C["total_captures"] = len(C["entries"])
P.write_text(json.dumps(C, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

A_P = ROOT / "data/captures/axn.json"; A = json.loads(A_P.read_text(encoding="utf-8"))
for s, hx in S.items():
    a = A["addresses"].pop(s, None)
    if a is None: continue
    assert a["hex"] == hx
    A["withdrawn"]["positions"][hx] = {"hex": hx, "root": a["root"], "allocated": a.get("allocated"), "status": "WITHDRAWN", "kind": "editorial",
        "withdrawn_at": "2027-01-01", "decided": "2026-12-31", "withdrawn_reason": NOTICE,
        "observations": [{"axn": o["axn"], "sha256": o["sha256"], "date": o.get("date"), "surface": o.get("surface")} for o in a["observations"].values()]}
A["withdrawn"]["_what_this_is"] = A["withdrawn"]["_what_this_is"].replace(" Rendered at /s/axn/<HEX>/ and listed on /removals/.",
    " Rendered at /s/axn/<HEX>/. Positions withdrawn at the operator's ruling of 2026-12-20 are listed on /removals/; positions of kind 'editorial' (2026-12-31) are withdrawn by editorial decision and are not.")
A_P.write_text(json.dumps(A, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

for s in S:
    f = ROOT / f"data/captures/sealed/{s}.json"
    if f.exists(): f.unlink()

V_P = ROOT / "vercel.json"; V = json.loads(V_P.read_text(encoding="utf-8"))
addr = {"removals-read-as-poem-rounds-chatgpt-20261222": "/addresses/lets-read-removals-as-a-poem-ground-in-broadwr-archival-context-httpswwwalexanar",
        "removals-page-reading-chatgpt-20261224": "/addresses/whats-this-research-the-associated-links-records-and-context-httpswwwalexanarcho"}
srcs = {r["source"] for r in V["redirects"]}
for s, hx in S.items():
    for src in (f"/captures/{s}/", f"/captures/{s}", f"/captures/{s}/:p*", f"/data/captures/sealed/{s}.json", addr[s] + "/", addr[s]):
        if src not in srcs: V["redirects"].append({"source": src, "destination": f"/s/axn/{hx}/", "permanent": True})
V_P.write_text(json.dumps(V, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("withdrawn", list(S), "entries now", len(C["entries"]))
