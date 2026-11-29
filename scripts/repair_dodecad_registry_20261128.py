#!/usr/bin/env python3
"""repair_dodecad_registry_20261128.py — the old Dodecad registry stops presenting as the current one.

Lee, 2026-11-28: "that registry is wrong. check leesharks.com and lets update that registry,
it repeatedly propagates error - and its not the only registry, its the old one".

Two records carry the title "Dodecad Heteronym Provenance Registry v1.1", both ACTIVE:

  #90  (AXN:0261)  body says "Version: 1.0"; §3 seats Viola Arquette eleventh and has no Sen Kuro.
                   Its registry title was set to "... v1.1 ..." on 2026-07-28 by a fuzzy match
                   (0.92) to the Zenodo title of the later version. Mislabelled, and unlinked
                   from its successor.
  #994 (AXN:03EE)  the v1.1 correction: §0 Correction Notice restores Sen Kuro to the sixth
                   position and moves Arquette to Adjacent. Its twelve are the twelve on
                   leesharks.com (checked 2026-11-28).

A reader landing on #90 is told by its own title that it is v1.1 and by its status that it is
current. This repair, without touching #90's body text and without minting anything:
  - #90 title: "v1.1" -> "v1.0" (what its body says it is); logged in title_repair_log.
  - #90 status ACTIVE -> SUPERSEDED, superseded_by_deposit_number 994, with a reason.
  - #994 gains supersedes_deposit_number 90.
  - #90's page: title corrected; the superseded banner and axn:retired marker added in the
    form the 2026-10-15 ruling set (indexable, canonical to itself, banner names what to cite).
Derived indexes that hold #90's title are not edited here; they are listed by --plan.

    python3 scripts/repair_dodecad_registry_20261128.py --plan
    python3 scripts/repair_dodecad_registry_20261128.py --apply
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import record_modification as rm
import retire

ROOT = pathlib.Path(__file__).resolve().parents[1]
REGP = ROOT / "data/registry.json"
ON = "2026-11-28"
OLD, NEW = 90, 994
T_WAS = ("Dodecad Heteronym Provenance Registry v1.1 — Consolidated Registry of the Twelve "
         "Heteronymic Positions of the Crimson Hexagonal Archive")
T_NOW = T_WAS.replace("Registry v1.1", "Registry v1.0")
RULING = "that registry is wrong... its not the only registry, its the old one (Lee, 2026-11-28)"
REASON = ("Version 1.0 of the registry. Its §3 seats Viola Arquette as the eleventh of the twelve and "
          "omits Sen Kuro. Version 1.1, deposit #994 (AXN:03EE), restores Sen Kuro to the sixth position "
          "and places Arquette as adjacent to the twelve (its §0 Correction Notice).")


def main():
    apply = "--apply" in sys.argv
    reg = json.loads(REGP.read_text())
    D = {d["deposit_number"]: d for d in reg["deposits"] if d.get("deposit_number")}
    o, n = D[OLD], D[NEW]
    body = (ROOT / "data/texts/AXN-0261-text.md").read_text()
    nb = (ROOT / "data/texts/AXN-03EE-text.md").read_text()
    checks = {
        "#90 body declares Version: 1.0": bool(re.search(r"Version:\**\s*1\.0", body)),
        "#90 body seats Arquette, has no Sen Kuro": "Viola Arquette" in body and "Sen Kuro" not in body,
        "#994 body carries the Correction Notice": "Arquette is Adjacent" in nb and "Sen Kuro" in nb,
        "#90 title is the mislabelled one": o["title"] == T_WAS,
        "#90 is ACTIVE and unlinked": o.get("status") == "ACTIVE" and not o.get("superseded_by_deposit_number"),
    }
    for k, v in checks.items():
        print(("ok   " if v else "FAIL ") + k)
    if not all(checks.values()):
        print("state is not as mapped; nothing changed"); return 1
    page = ROOT / f"s/records/{OLD}/index.html"
    s = page.read_text(errors="replace")
    print(f"page: {s.count(T_WAS)} occurrence(s) of the mislabelled title; retired marker present: {'axn:retired' in s}")
    if not apply:
        print("plan only. would set on #90: title, status SUPERSEDED, superseded_by_deposit_number 994; on #994: supersedes_deposit_number 90")
        return 0
    o.setdefault("title_repair_log", []).append({
        "at": ON + "T00:00:00Z", "defect": "title_carried_successor_version_label",
        "was": T_WAS, "now": T_NOW,
        "basis": "The body of this record declares Version: 1.0. The 2026-07-28 repair matched it (0.92) to the "
                 "Zenodo title of v1.1, which is deposit #994. " + RULING})
    o["title"] = T_NOW
    rm.touch(o, "title", "version label corrected to the one the body declares; " + RULING, was=T_WAS, now=T_NOW, when=ON)
    rm.touch(o, "status", "superseded by the v1.1 correction at #994; " + RULING, was="ACTIVE", now="SUPERSEDED", when=ON)
    o["status"] = "SUPERSEDED"
    o["superseded_by_deposit_number"] = NEW
    o["superseded_by_axn"] = n["axn"]
    o["superseded_reason"] = REASON
    o["superseded_at"] = ON
    rm.touch(o, "superseded_by_deposit_number", REASON, was=None, now=NEW, when=ON)
    n["supersedes_deposit_number"] = OLD
    rm.touch(n, "supersedes_deposit_number", "names the v1.0 record it corrects; " + RULING, now=OLD, when=ON)
    REGP.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n")
    # page layer, in the 2026-10-15 form: banner + marker, indexable, canonical to itself
    s = s.replace(T_WAS, T_NOW)
    if "axn:retired" not in s:
        banner = retire.BANNER_SUP.format(kind="superseded edition", target=NEW, ttitle=n["title"][:70])
        s = s.replace("</head>", '<meta name="axn:retired" content="superseded">\n</head>', 1)
        m = re.search(r'<div class="wrap">', s)
        if m:
            s = s[:m.end()] + "\n" + banner + s[m.end():]
        else:
            print("no wrap div: banner not placed")
    page.write_text(s)
    print("applied")
    return 0


if __name__ == "__main__":
    sys.exit(main())
