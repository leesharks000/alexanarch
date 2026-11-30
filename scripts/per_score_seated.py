#!/usr/bin/env python3
"""per_score_seated.py — dimensional PER for captures already seated without it, from a reader's spans (2026-11-30).

Intake scores a draft that carries per_reading (capture_intake.py, per_intake_score.py). A capture seated with per_dim_pending
has no second door: per_backlog.py is bound to its batch of 2026-10-29. This is that door. It takes a file of readings,
    {"by": "...", "brief": "...", "readings": {"<slug>": {per_reading as per_intake_score.py describes}}}
scores each through per_intake_score.score (spans and record quotes verified and the score computed by per_backlog.py), writes
per_dim on the entry, clears per_dim_pending, and logs each change in correction_log. A reading that cannot be scored is listed
with its reason and nothing is written for it. per, per_v and per_corrected are untouched.
    python3 scripts/per_score_seated.py <readings.json> [--check]
"""
import datetime, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts"))
import per_intake_score as P
PR = ROOT / "data/EA-WG-CAPTURES-01.json"

def main():
    src = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")); reg = json.loads(PR.read_text(encoding="utf-8"))
    by = {e["slug"]: e for e in reg["entries"]}; done, failed = [], []
    for slug, rd in src["readings"].items():
        e = by.get(slug)
        if e is None: failed.append((slug, "no such entry")); continue
        if e.get("per_dim"): failed.append((slug, "already scored; left alone")); continue
        pd, why = P.score(slug, e["transcript"], e["q"], e["date"], e["surface"], rd, brief=src.get("brief"), by=src.get("by") or "session reader; spans and record quotes checked verbatim by scripts/per_backlog.py")
        if pd is None: failed.append((slug, why)); continue
        done.append((slug, pd, (e.get("per_dim_pending") or {}).get("reason")))
    for slug, why in failed: print("NOT SCORED", slug, "—", why)
    for slug, pd, _ in done: print("scored", slug, pd.get("scores"), "| target", (pd.get("target") or {}).get("name"))
    if "--check" in sys.argv or not done: return 0
    today = datetime.date.today().isoformat(); old = reg["version"]; mj, mn = old.split("."); reg["version"] = f"{mj}.{int(mn) + 1}"; reg["date"] = today
    for slug, pd, was in done:
        e = by[slug]; e["per_dim"] = pd; e["per_dim_pending"] = None
        reg.setdefault("correction_log", []).append({"date": today, "slug": slug, "fields": ["per_dim", "per_dim_pending"], "was": {"per_dim": None, "per_dim_pending.reason": was},
            "now": {"per_dim.scores": pd.get("scores")}, "reason": src.get("reason") or "dimensional PER scored after seating", "by": src.get("by")})
    PR.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8"); print("written", len(done), "registry", old, "→", reg["version"])
    return 0

if __name__ == "__main__":
    sys.exit(main())
