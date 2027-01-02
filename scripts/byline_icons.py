#!/usr/bin/env python3
"""Byline icons: the held icons of a deposit's contributors, derived from its creator line.
Operator, 2027-01-01 20:26-21:08 EST: deposit cards on home should carry small icons of their contributing authors — the
heteronyms by their photo-realistic portraits, the Assembly's mantles by their Material Symbols, and the Crimson Hexagonal Archive
by its own; "we dont want to have to do it by hand - the cards (and their source records) can automatically add held icons on intake".
The held set is data/byline-icons.json (one entry per contributor: name, kind, icon, link, and the patterns that find it in a
creator line). icons_for(creator) returns the ids in the order the line names them; a name with no held icon gets none (no invented
face, no substituted substrate: Claude named bare is not TACHYON). mint_deposit.py writes entry["byline_icons"] at intake; this
script backfills the registry and reports what it could not place.
    python3 scripts/byline_icons.py            # report
    python3 scripts/byline_icons.py --apply    # write byline_icons on every registry entry"""
import json, re, sys, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parents[1]
ICONS = ROOT / "data/byline-icons.json"; REG = ROOT / "data/registry.json"
_cache = None
def _held():
    global _cache
    if _cache is None:
        d = json.loads(ICONS.read_text(encoding="utf-8"))
        _cache = [(x["id"], [re.compile(p) for p in x["match"]]) for x in d["icons"]]
    return _cache
def icons_for(creator):
    # a work the line cites ("after Rex Fraction's Autonomous Semantic Warfare") is not a contributor
    s = re.sub(r"\bafter\b[^;·]*", "", creator or ""); hits = []
    for iid, pats in _held():
        pos = [m.start() for p in pats for m in p.finditer(s)]
        if pos: hits.append((min(pos), iid))
    return [iid for _, iid in sorted(hits)]
def main():
    reg = json.loads(REG.read_text(encoding="utf-8")); none = collections.Counter(); n = 0
    for e in reg["deposits"]:
        ids = icons_for(e.get("creator"))
        if not ids: none[e.get("creator") or ""] += 1
        if "--apply" in sys.argv:
            if ids: e["byline_icons"] = ids
            else: e.pop("byline_icons", None)
        n += bool(ids)
    print(f"{n} of {len(reg['deposits'])} entries carry at least one held icon")
    for c, k in none.most_common(25): print(f"  none ×{k}: {c[:100]}")
    if "--apply" in sys.argv:
        with open(REG, "w") as f:
            json.dump(reg, f, ensure_ascii=False, separators=(",", ":")); f.write("\n")
if __name__ == "__main__": main()
