#!/usr/bin/env python3
"""#1853 EA-ERRATUM-COMEINFLESH-01 reissued in place v1.2 -> v1.3 (2026-12-15). Pattern of reissue-1853-v12.
The candidate is rebuild/reissue-1853-v12/candidate-v1.2.md with 2.6, 3.11.1, 3.11.2 and 3.14.1 revised, as candidate-v1.3.md here.
    python3 rebuild/reissue-1853-v13/reissue_1853_v13.py"""
import json, hashlib, pathlib, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1853]; assert d["version"].startswith("v1.2"), d["version"]
TODAY = "2026-12-15"
WORD = ('Lee Sharks, 2026-12-15, after a forwarded review (11:57): 11:59 "that is the whole point. that is the received interpretation as materially embedded in the translation. and it doesn\'t make sense as given. as given, it says, whatever spirit doesn\'t confess jesus christ came in a body, interpreted as walking around as one historically manifest individual, is antichrist. i am not inventing or ascribing more to it than that: that is the received meaning of those lines. and it doesn\'t make any sense at all."; 12:01 "and im not going to get pulled into any tunnels of made up doctrinal splitting of hairs at the source: make it make more sense there, as given, applied to a historical proposition. it does not."')

fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
title = "Erratum to the Test of the Spirits: What Has Come in Flesh Is the Revelation Received, Struck and Named (EA-ERRATUM-COMEINFLESH-01)"
s = (HERE / "candidate-v1.3.md").read_text(encoding="utf-8")
assert s.startswith("# " + title + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "EA-ERRATUM-COMEINFLESH-01 · v1.3, 15 December 2026" in body and "The reading as given is R2" in body and "3.14.1." in body
assert "https://alexanarch.org/data/attachments/" not in body
treated, h3 = SP.treat(body, {"number": 1853, "hex": d["hex"], "short": "Erratum to the Test of the Spirits", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks", "position": "in the Revelation First programme", "date": d["date"], "registry": D})
V = "v1.3 (supersedes v1.2 in place, 2026-12-15)"
import re as _re; _m = _re.search(r'\nversion: "?v1\.2[^"\n]*"?\n', front); assert _m, front[:400]; front = front.replace(_m.group(0), f'\nversion: "{V}"\n', 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("2.6 names the reading as given and practised, in the translation's words (NHEB 4:2; 2 John 7), as a test of affirming Jesus' historical embodiment; 3.11.1, 3.11.2 and 3.14.1 measure that reading; a defence that adds content carries its own burden from the letter and is not adjudicated. 3.11.2 adds that, applied as given to a historical proposition, the line does not make sense. The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.3 (the received reading measured as given and practised)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.3 measures the received reading as given in the translation and practised, a test of affirming Jesus' historical embodiment, and leaves defences that add content to carry their own burden from the letter.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.3 states that the received reading, applied as given to a historical proposition, does not make sense, and that a defence adding content to it must show that content from the letter.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.3 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261215-1853-v13.json", "w"), ensure_ascii=False, indent=1)
print(1853, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
