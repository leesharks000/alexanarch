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
    python3 scripts/byline_icons.py --apply    # write byline_icons on every registry entry
    python3 scripts/byline_icons.py --records [--apply]   # the record pages' contributor strip, retroactively
Operator 2027-01-01 21:23 EST: "lets go ahead and add larger icons to the record pages retroactively"; the home-card icons enlarged
(28 px, 34 px on narrow screens) because they were too small on mobile."""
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
def _icon_map():
    d = json.loads(ICONS.read_text(encoding="utf-8")); return {x["id"]: x for x in d["icons"]}
def record_block(entry):
    """The record page's contributor strip: the held icons, larger, each with its name, linked to its position.
    Marked with data-byline-icons so the retroactive pass (--records) can replace it in place."""
    import html as _h
    ids = entry.get("byline_icons") or icons_for(entry.get("creator")); M = _icon_map()
    ids = [i for i in ids if i in M]
    if not ids: return ""
    items = "".join(
        f'<a href="{_h.escape(M[i]["href"])}" title="{_h.escape(M[i]["name"])}" style="display:inline-flex;align-items:center;gap:7px;margin:0 14px 8px 0;text-decoration:none;color:#444">'
        f'<img src="{M[i]["icon"]}" alt="" width="48" height="48" loading="lazy" style="width:48px;height:48px;border-radius:50%;object-fit:cover;border:1px solid #ddd">'
        f'<span style="font-size:.86em">{_h.escape(M[i]["name"])}</span></a>' for i in ids)
    return f'<div data-byline-icons="1" style="display:flex;flex-wrap:wrap;align-items:center;margin:6px 0 4px">{items}</div>\n'
def records(apply):
    """Retroactive pass: insert (or refresh) the contributor strip on every existing record page, under the title."""
    reg = json.loads(REG.read_text(encoding="utf-8")); n = 0; miss = 0
    pat = re.compile(r'(</h1>\n)(?:<div data-byline-icons="1"[^\n]*\n)?(<div style="font-size:\.85em;color:#777;margin-bottom:10px">)')
    for e in reg["deposits"]:
        p = ROOT / f"s/records/{e['deposit_number']}/index.html"
        if not p.exists(): continue
        h = p.read_text(encoding="utf-8"); blk = record_block(e)
        h2, k = pat.subn(lambda m: m.group(1) + blk + m.group(2), h, count=1)
        if not k: miss += 1; continue
        if h2 != h:
            n += 1
            if apply: p.write_text(h2, encoding="utf-8")
    print(f"record pages: {n} given the strip; {miss} without the title/byline seam")
def main():
    if "--records" in sys.argv: return records("--apply" in sys.argv)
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
