#!/usr/bin/env python3
"""#1853 EA-ERRATUM-COMEINFLESH-01 reissued in place v1.3 -> v1.4 (2026-12-15). Pattern of reissue-1853-v13.
The candidate is rebuild/reissue-1853-v13/candidate-v1.3.md with 3.7.2 added and the review fixes, as candidate-v1.4.md here.
    python3 rebuild/reissue-1853-v13/reissue_1853_v13.py"""
import json, hashlib, pathlib, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1853]; assert d["version"].startswith("v1.3"), d["version"]
TODAY = "2026-12-15"
WORD = ('Lee Sharks, 2026-12-15, on two forwarded reviews (DeepSeek; ChatGPT, 13:01): 13:05 "doesnt revelation discuss spirits in a way that is directly relevant to interpreting john here?"; 13:15 "yup"')

fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
title = "Erratum to the Test of the Spirits: What Has Come in Flesh Is the Revelation Received, Struck and Named (EA-ERRATUM-COMEINFLESH-01)"
s = (HERE / "candidate-v1.4.md").read_text(encoding="utf-8")
assert s.startswith("# " + title + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "EA-ERRATUM-COMEINFLESH-01 · v1.4, 15 December 2026" in body and "3.7.2. *The spirits in Revelation.*" in body and "3.14.1." in body
assert "https://alexanarch.org/data/attachments/" not in body
treated, h3 = SP.treat(body, {"number": 1853, "hex": d["hex"], "short": "Erratum to the Test of the Spirits", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks", "position": "in the Revelation First programme", "date": d["date"], "registry": D})
V = "v1.4 (supersedes v1.3 in place, 2026-12-15)"
import re as _re; _m = _re.search(r'\nversion: "?v1\.3[^"\n]*"?\n', front); assert _m, front[:400]; front = front.replace(_m.group(0), f'\nversion: "{V}"\n', 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("New 3.7.2, the spirits in Revelation (1:2, 4; 2:7; 5:6; 11:11; 13:15; 16:13-14; 19:10; 22:6, 17): spirits as speakings from prophets' mouths, the spirit of prophecy as the testimony of Jesus, which is the book. 2.6: the unmarked received reading is the reading as given, 2.2's form the strongest defence (marked at 3.2.8.2). 3.11.2: Cerinthus joined to the sentence and grounded (Adv. haer. III.11.1); Pilate displays the content; the false christs as the claim in deceivers' mouths. 3.14.1 marked as the reading argued here, function not motive, conclusion. 4.1, 4.4 narrowed; 0.5, 4.3, 4.5-4.7 and section 6 updated. The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.4 (the spirits in Revelation; the reviews)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.4 reads 1 John's spirits through Revelation: spirits as speakings from prophets' mouths (Rev 16:13-14), and the spirit of prophecy as the testimony of Jesus (19:10), which is the book.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.4 adds that Revelation has already given what the spirits are: speakings from prophets' mouths, the true one defined as the testimony of Jesus.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.4 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261215-1853-v13.json", "w"), ensure_ascii=False, indent=1)
print(1853, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
