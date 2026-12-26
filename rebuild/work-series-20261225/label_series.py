"""Work series, 2026-12-25 (operator 21:22: "adopted"). Memberships ruled on the list proposed that evening:
the Endogenous Sophon in four tiers (excluding #1425 and #1426, linked only through the CERN dispute), and Meaning Feudalism
(#643, #791, #1714, #1849, with #194 as its panel). Each member's registry entry gets work_series {id, name, role, ruled};
the change is recorded through record_modification.touch, so date_modified (and the sitemap lastmod) says the record changed.
Rendered by wire_deposit.regenerate_static_page (_work_series_html, _add_work_series)."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "scripts"))
import record_modification as RM
RULED = "operator 2026-12-25 21:22 ('adopted')"
SERIES = {
 "EA-SEI-ENDOGENOUS-SOPHON": ("The Endogenous Sophon", {
    "core": [935, 934, 931, 932, 933], "family": [1436],
    "battery": [1449, 1455, 1456, 1450, 1452, 1453, 1558, 1454], "extension": [1742, 1803, 1802, 1427]}),
 "EA-SEM-MEANING-FEUDALISM": ("Meaning Feudalism", {"installment": [643, 791, 1714, 1849], "panel": [194]}),
}
P = ROOT / "data/registry.json"; s = P.read_text(encoding="utf-8"); reg = json.loads(s)
ind = 2 if json.dumps(reg, ensure_ascii=False, indent=2) + "\n" == s else None
assert ind, "registry formatting not round-trip safe"
by = {d["deposit_number"]: d for d in reg["deposits"]}
n = 0
for sid, (name, roles) in SERIES.items():
    for role, nums in roles.items():
        for num in nums:
            d = by[num]; new = {"id": sid, "name": name, "role": role, "ruled": RULED}
            if d.get("work_series") != new:
                was = d.get("work_series"); d["work_series"] = new
                RM.touch(d, "work_series", f"series membership ruled: {name} ({role})", was=was, now=f"{sid} / {role}", when="2026-12-25"); n += 1
P.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("labelled", n, "records:", ", ".join(f"#{x}" for r in SERIES.values() for v in r[1].values() for x in v))
