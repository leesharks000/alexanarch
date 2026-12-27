#!/usr/bin/env python3
"""check_capture_registry.py — the registry gate (2026-09-05). Three checks, any failure stops the build.

  SCHEMA   every entry validates against rebuild/capture-registry/EA-WG-CAPTURES-01.schema.json
           (additionalProperties false — a new field is a schema change first).
  NO-LOSS  against the last committed registry (git HEAD or --base <rev>): no entry loses or shortens its
           transcript, loses an image path, or loses an image URL. One exception: an excision recorded in
           `_excisions` at the operator's ruling, both hashes matching (2026-12-03). This is the defect the registry was rebuilt
           from the ground up to end — transcripts and images were being discarded on repair.
  ORDER    entries are grouped by section `s` with sections alphabetical (file order is meaningful).

Usage: python3 scripts/check_capture_registry.py [--base origin/main]
"""
import json, sys, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
REG = ROOT / "data/EA-WG-CAPTURES-01.json"; SCHEMA = ROOT / "rebuild/capture-registry/EA-WG-CAPTURES-01.schema.json"
def main():
    base = sys.argv[sys.argv.index("--base")+1] if "--base" in sys.argv else "HEAD"
    import jsonschema
    P = json.load(open(REG)); E = P["entries"]; S = json.load(open(SCHEMA)); v = jsonschema.Draft7Validator(S)
    fails = []
    for e in E:
        for err in v.iter_errors(e): fails.append(f"SCHEMA {e.get('slug')}: {'/'.join(map(str, err.absolute_path)) or '(entry)'}: {err.message[:90]}")
    try:
        prev = json.loads(subprocess.run(["git", "show", f"{base}:data/EA-WG-CAPTURES-01.json"], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
        pb = {x["slug"]: x for x in prev["entries"]}
        for e in E:
            p = pb.get(e["slug"])
            if not p: continue
            pt, ct = (p.get("transcript") or ""), (e.get("transcript") or "")
            if len(ct) < len(pt):
                # An excision at the operator's ruling (2026-12-03, the LABOR turn of #1824's capture) is admitted
                # only where `_excisions` names the slug and its hashes match the base transcript and this one.
                x = (P.get("_excisions") or {}).get(e["slug"]) or {}
                sh = lambda s: __import__("hashlib").sha256(s.encode()).hexdigest()
                if not (x.get("prior_sha256") == sh(pt) and x.get("sha256") == sh(ct)):
                    fails.append(f"NO-LOSS {e['slug']}: transcript shortened {len(pt)} → {len(ct)}")
                else:
                    print(f"no-loss: {e['slug']} shortened {len(pt)} → {len(ct)} by the excision recorded in _excisions ({x.get('date')})")
            for k in ("imgs", "img_urls"):
                lost = set(p.get(k) or []) - set(e.get(k) or [])
                if lost: fails.append(f"NO-LOSS {e['slug']}: {k} lost {sorted(lost)[:2]}")
        # A slug may leave `entries` only by moving, never by vanishing (MANUS ruling 2026-09-07):
        # (a) to `registers` — held with its bytes and a stated reason, rendered by no gallery; or
        # (b) to a new slug declared in `_alias_redirects` whose target is present and carries no
        #     shorter transcript. Anything else is loss.
        held = {x["slug"] for x in (P.get("registers") or [])}
        cur = {e["slug"]: e for e in E}
        redirected = set()
        for old_slug, r in (P.get("_alias_redirects") or {}).items():
            tgt = (r or {}).get("target")
            if old_slug in pb and tgt in cur and len(cur[tgt].get("transcript") or "") >= len(pb[old_slug].get("transcript") or ""):
                redirected.add(old_slug)
        for x in (P.get("registers") or []):
            pr = pb.get(x["slug"])
            if pr and len(x.get("transcript") or "") < len(pr.get("transcript") or ""):
                fails.append(f"NO-LOSS {x['slug']}: transcript shortened on the way to registers")
        # (c) A removal at the operator's ruling (2026-12-20): `_removals` lists the SHA-256 of each removed
        #     slug and the date, and nothing else, so a removal leaves no name in the registry.
        sh8 = lambda s: __import__("hashlib").sha256(s.encode()).hexdigest()
        removed = {s for s in pb if sh8(s) in {r.get("slug_sha256") for r in (P.get("_removals") or [])}}
        # (d) A hold at the operator's ruling (2026-12-27): `_held` lists the SHA-256 of each held slug and its date; the
        #     observation is kept privately and its AXN position, with the hash of the sealed observation, stays HELD.
        removed |= {s for s in pb if sh8(s) in {r.get("slug_sha256") for r in (P.get("_held") or [])}}
        missing = set(pb) - set(cur) - held - redirected - removed
        if missing: fails.append(f"NO-LOSS entries removed: {sorted(missing)[:5]}")
    except subprocess.CalledProcessError:
        print(f"no-loss: no base at {base}; skipped")
    secs = [s for s, _ in __import__("itertools").groupby(e["s"] for e in E)]
    if secs != sorted(secs) or len(secs) != len(set(secs)): fails.append(f"ORDER sections not grouped/alphabetical: {secs[:6]}…")
    # PER-DIM STANDARD (2026-10-29). Recorded, never a failure (laws record): every observation seated without per_dim is
    # counted, with those that carry a stated reason (per_dim_pending.reason), those flagged as breaches, and those that carry
    # no pending record at all (seated before the standard, or written around the intake).
    un = {"unscored": 0, "reason": 0, "breach": 0, "unrecorded": 0}
    for e in E:
        for o in (e.get("observations") or [e]):
            if o.get("per_dim") or (o is not e and e.get("per_dim") and o.get("obs_id") == e.get("obs_id")): continue
            un["unscored"] += 1
            pd = o.get("per_dim_pending") or (e.get("per_dim_pending") if o.get("obs_id") == e.get("obs_id") else None)
            un["unrecorded" if not pd else ("breach" if pd.get("breach") else "reason")] += 1
    print("per-dim: %(unscored)d observation(s) unscored · %(reason)d with a stated reason · %(breach)d breach(es) · %(unrecorded)d with no pending record" % un)
    # ERASURE SKEW AT INTAKE (2026-11-21, ES-CREDIT-v0). Recorded, never a failure: observations coded, screened indicated and
    # left uncoded with a stated reason, breaches (no reason, or a coding that does not reconstruct its answer).
    es = {"coded": 0, "coding_breach": 0, "pending_reason": 0, "pending_breach": 0}
    for e in E:
        for o in (e.get("observations") or [e]):
            if isinstance(o.get("es"), dict):
                es["coded"] += 1; es["coding_breach"] += bool(o["es"].get("breach"))
            elif isinstance(o.get("es_pending"), dict):
                es["pending_breach" if o["es_pending"].get("breach") else "pending_reason"] += 1
    print("erasure skew: %(coded)d coded (%(coding_breach)d coding breach(es)) · %(pending_reason)d indicated and pending with a reason · %(pending_breach)d pending breach(es)" % es)
    for f in fails[:40]: print("✗", f)
    print(f"check_capture_registry: {len(E)} entries · {len(fails)} failure(s) · schema {SCHEMA.name} · base {base}")
    return 1 if fails else 0
if __name__ == "__main__": sys.exit(main())
