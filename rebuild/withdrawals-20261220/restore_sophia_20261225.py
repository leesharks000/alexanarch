"""Restore "Sophia" in the registry metadata of #683, #934 and #935 (Lee Sharks, 2026-12-25 01:58 EST: "yes, sophia must be restored").
What is broken, and the evidence. The October name scrub replaced "Sophia" with "the correspondent" in registry fields where Sophia is
the Gnostic figure (#683: "The emanation of Sophia (here Biblios)") or the judgment-position named in The Endogenous Sophon (#934,
#935: "Sophia as judgment-position"). The seated texts were not touched and still read "Sophia" at each place, which is the
standard of repair; "the the correspondent frame" in #935's modification log shows the substitution mechanically. Metadata only: the
texts do not change, so the AXNs stand.
    python3 rebuild/withdrawals-20261220/restore_sophia_20261225.py
then  python3 scripts/rerender_records.py 683 934 935  and  python3 scripts/regenerate_surfaces.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
WHEN = "2026-12-25"
REASON = ("The October name scrub replaced \"Sophia\" with \"the correspondent\" in this field; Sophia here is not the correspondent. "
          "The seated text reads \"Sophia\" at this place, and the field is restored to it.")
FIX = {
 683: [(("entities", 23, "note"), "The emanation of the correspondent (here Biblios)", "The emanation of Sophia (here Biblios)")],
 934: [(("content_type",), "the endogenous sophon, the correspondent as judgment-position", "the endogenous sophon, Sophia as judgment-position"),
       (("keywords", 6), "the correspondent", "Sophia"),
       (("modifications", 2, "was"), "the correspondent is the name this manifesto gives", "Sophia is the name this manifesto gives")],
 935: [(("keywords", 5), "the correspondent as judgment-position", "Sophia as judgment-position"),
       (("entities", 5, "subject"), "the correspondent", "Sophia"),
       (("modifications", 6, "was"), "the the correspondent frame", "the Sophia frame")],
}
regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
by = {d["deposit_number"]: d for d in reg["deposits"]}
for n, fixes in FIX.items():
    e = by[n]; t = (ROOT / f"data/texts/AXN-{e['hex']}-text.md").read_text(encoding="utf-8")
    assert "Sophia" in t, n
    mods = []
    for path, o, nw in fixes:
        box = e
        for k in path[:-1]: box = box[k]
        s = box[path[-1]]
        assert s.count(o) == 1 or s == o, (n, path, o)
        box[path[-1]] = s.replace(o, nw, 1)
        mods.append({"date": WHEN, "field": ".".join(map(str, path)), "reason": REASON, "was": s, "now": box[path[-1]]})
    e.setdefault("modifications", []).extend(mods); e["date_modified"] = WHEN
    for bad in ("emanation of the correspondent", "the correspondent as judgment-position", "the the correspondent frame"):
        assert bad not in json.dumps({k: v for k, v in e.items() if k != "modifications"}, ensure_ascii=False), (n, bad)
regp.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("restored", list(FIX))
