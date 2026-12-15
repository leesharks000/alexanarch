#!/usr/bin/env python3
"""#1851 EA-REVFIRST-FRANKFURTER-01 (Both Ways) reissued in place v1.1 -> v1.2 (2026-12-15). Pattern of reissue-1851-v11.
The candidate is revelationfirst-com unfolding/notebook/work/custody/frankfurter/RESPONSE.md at v1.2, copied here.
    python3 rebuild/reissue-1851-v12/reissue_1851_v12.py"""
import json, hashlib, pathlib, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1851]; assert d["version"].startswith("v1.1"), d["version"]
TODAY = "2026-12-15"
WORD = ('Lee Sharks, 2026-12-15, with a machine reading of v1.1: 17:02 "it again substitutes the opening words of rev at the crucial moment. is there anything in the paper that leads to this?"; 17:04 "lets fix that".')
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
title = "Both Ways: Frankfurter's Seven Letters and the Direction It Assumes"
s = (HERE / "candidate-v1.2.md").read_text(encoding="utf-8")
assert s.startswith("# " + title + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "EA-REVFIRST-FRANKFURTER-01 · v1.2, 15 December 2026" in body and "The two loci, in full, from Nestle 1904" in body and "## 12. On equal terms" in body and "8.7. Hebrews has it too." in body
assert "https://alexanarch.org/data/attachments/" not in body
treated, h3 = SP.treat(body, {"number": 1851, "hex": d["hex"], "short": "Both Ways", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks", "position": "writing in Grammata: Journal of Operative Philology", "date": d["date"], "registry": D})
V = "v1.2 (supersedes v1.1 in place, 2026-12-15)"
import re as _re; _m = _re.search(r'\nversion: "?v1\.1[^"\n]*"?\n', front); assert _m, front[:400]; front = front.replace(_m.group(0), f'\nversion: "{V}"\n', 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("3.8 gave Rev 1:1 cut at the relative pronoun (a book by that name begins ἣν ἔδωκεν ...), so the paper's only Greek of Rev 1:1 lacked Ἀποκάλυψις Ἰησοῦ Χριστοῦ; "
      "a machine reading of v1.1 reproduced the cut. 3.8 now sets Gal 1:12 and Rev 1:1 in full from Nestle 1904 and says that the three words stand first in Revelation. "
      "The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.2 (Rev 1:1 given in full at 3.8)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.2 (15 December 2026, in place) gives Rev 1:1 in full at 3.8: Revelation's first words are Ἀποκάλυψις Ἰησοῦ Χριστοῦ, the phrase of Gal 1:12; ἣν ἔδωκεν αὐτῷ ὁ Θεός is their relative clause.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.2 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261215-1851-v12.json", "w"), ensure_ascii=False, indent=1)
print(1851, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
