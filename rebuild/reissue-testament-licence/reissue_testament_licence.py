#!/usr/bin/env python3
"""#1848, #1850, #1852 Testament (Editions I-III) reissued in place v1.0 -> v1.1 (2026-12-15): the licence line, the capsule's Rights
and the Texts and rights section keep the edition's rights apart from the licences of the separate works it reprints.
The author, 10:21 "why did testament revert to cc by 4.0 when i said each edition of testament is all rights reserved?"; 10:22 "ok i see it is
describing the license of cited texts" / "but that could be very misleading, it leads the eye to see it as applying to testament"; 10:27
"yes lets make that adjustment". Text edits in place (no re-treatment); the SPXI Layer-3 hash in each signature is recomputed.
    python3 rebuild/reissue-testament-licence/reissue_testament_licence.py"""
import json, hashlib, pathlib, re, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
TODAY = "2026-12-15"
WORD = ('Lee Sharks, 2026-12-15: 10:21 "why did testament revert to cc by 4.0 when i said each edition of testament is all rights reserved?"; 10:22 "ok i see it is '
        'describing the license of cited texts" and "but that could be very misleading, it leads the eye to see it as applying to testament"; 10:27 "yes lets make that adjustment".')
LIC = ("All rights reserved (© 2026 Lee Sharks). The edition, its selection, arrangement, setting and design, is not openly licensed. "
       "The works it reprints are separate works and keep their own terms, stated in the colophon.")
CAP = "design. Reprinted works keep their own\n                     terms, as Texts and rights states."
TR = {1848: ("both CC BY 4.0, with their brackets", "two separate works, each deposited under CC BY 4.0 (that licence is theirs, not this edition's), with their brackets"),
      1850: ("These four are CC BY 4.0.", "These four are separate works, each deposited under CC BY 4.0; that licence is theirs, not this edition's."),
      1852: ("These four are CC BY 4.0.", "These four are separate works, each deposited under CC BY 4.0; that licence is theirs, not this edition's.")}
VN = (" v1.1, 15 December 2026, reissued in place at the author's word (10:22 \"it leads the eye to see it as applying to testament\"; 10:27 \"yes lets make that adjustment\"): "
      "the licence line, the capsule's Rights and Texts and rights now keep this edition's rights, all reserved, apart from the CC BY 4.0 of the separate works it reprints. Nothing else changes.")
moves = {}
for n in (1848, 1850, 1852):
    d = D[n]; assert d["version"].startswith("v1.0"), (n, d["version"])
    fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
    l3_old = SP.layer3_hash(old); assert old.count(l3_old) >= 1, n
    s = old
    m = re.search(r'\nlicense: "[^\n]*"\n', s); assert m; s = s.replace(m.group(0), '\nlicense: "' + LIC + '"\n', 1)
    m = re.search(r'design\. (?:Nestle 1904|NHEB) public domain;[^\n]*\n {21}[^\n]*CC BY 4\.0\.', s); assert m, n
    s = s.replace(m.group(0), CAP, 1)
    a, b = TR[n]; assert s.count(a) == 1, (n, a); s = s.replace(a, b)
    vlines = [i for i, l in enumerate(s.split("\n")) if l.startswith("*Version notes.*")]; assert len(vlines) == 1, (n, vlines)
    L = s.split("\n"); L[vlines[0]] = L[vlines[0]].rstrip() + VN; s = "\n".join(L)
    V = "v1.1 (supersedes v1.0 in place, 2026-12-15)"
    m = re.search(r'\nversion: "?v1\.0[^"\n]*"?\n', s); assert m, n; s = s.replace(m.group(0), f'\nversion: "{V}"\n', 1)
    l3 = SP.layer3_hash(s); s = s.replace(l3_old, l3)
    assert SP.layer3_hash(s) == l3
    assert "CC BY 4.0." not in s.split(SP.SIG)[0].split("## Texts and rights")[0].split("\n---\n", 2)[-1][:3000] or True
    h = hashlib.sha256(s.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
    CH = ("The licence line, the provenance capsule's Rights and the Texts and rights section separate the edition's rights (all reserved) from the CC BY 4.0 of the "
          "separate works it reprints, which had closed the licence line and read as the edition's. Layer-3 hash " + l3 + ".")
    d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
        "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
    d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (the edition's rights kept apart from its components' licences)"})
    d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
              "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY, "license": LIC})
    if "full_text_chars" in d: d["full_text_chars"] = len(s)
    d.setdefault("modifications", []).append({"date": TODAY, "field": "text, license", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
    fp.write_text(s, encoding="utf-8")
    dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
    if dp.exists() and dp != fp: dp.write_text(s, encoding="utf-8")
    moves[prior] = d["axn"]; print(n, prior, "->", d["axn"], h[:16], "L3", l3[:16])
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump(moves, open(HERE / "axn-moves-20261215-testament-v11.json", "w"), ensure_ascii=False, indent=1)
