#!/usr/bin/env python3
"""#1853 EA-ERRATUM-COMEINFLESH-01 reissued in place v1.0 -> v1.1 (2026-12-15). Pattern of reissue-1851-v11.
The candidate is rebuild/erratum-come-in-flesh/candidate-v1.0.md with the author's 10:48 correction, as candidate-v1.1.md here.
    python3 rebuild/reissue-1853-v11/reissue_1853_v11.py"""
import json, hashlib, pathlib, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1853]; assert d["version"].startswith("v1.0"), d["version"]
TODAY = "2026-12-15"
WORD = ('Lee Sharks, 2026-12-15 10:48: "im not sure this made it across in the erratum. i am not proposing that a revelation forms jesus christ in the flesh of the receiver. '
        'i am proposing, that the revelation of jesus christ, the book in which he is constituted as a living textual being, forms jesus christ in the flesh of the receiver."; 10:49: "whats deposited in the receiver by the reading hearing and keeping fast of the book of revelation, is the measure against which the spirits are measured.."')
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
title = "Erratum to the Test of the Spirits: What Has Come in Flesh Is the Revelation Received, Struck and Named (EA-ERRATUM-COMEINFLESH-01)"
s = (HERE / "candidate-v1.1.md").read_text(encoding="utf-8")
assert s.startswith("# " + title + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "EA-ERRATUM-COMEINFLESH-01 · v1.1, 15 December 2026" in body and "It is this book, read." in body
assert "https://alexanarch.org/data/attachments/" not in body
treated, h3 = SP.treat(body, {"number": 1853, "hex": d["hex"], "short": "Erratum to the Test of the Spirits", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks", "position": "in the Revelation First programme", "date": d["date"], "registry": D})
V = "v1.1 (supersedes v1.0 in place, 2026-12-15)"
import re as _re; _m = _re.search(r'\nversion: "?v1\.0[^"\n]*"?\n', front); assert _m, front[:400]; front = front.replace(_m.group(0), f'\nversion: "{V}"\n', 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("What forms Jesus Christ in the flesh of the receiver is named as the book: the Revelation of Jesus Christ, in which Jesus Christ is constituted as a living textual being, not a revelation in general. v1.0 had let 'the revelation received' stand ambiguous and defined it at 3.3 as both the book and what it names. Changed at 0.3, 1.6, 3.3, 3.7, 4.3, 4.5, 4.6, section 5 and section 6. New 3.12.2.1: what the reading, hearing and keeping of the book deposit in the receiver (Rev 1:3) is the measure against which the spirits are measured (the author, 10:49). The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (the book names what forms Christ in the receiver)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.1 (15 December 2026, in place) names what forms Jesus Christ in the flesh of the receiver as the book itself: the Revelation of Jesus Christ, in which Jesus Christ is constituted as a living textual being, not a revelation in general.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.1 makes explicit that what forms Christ in the reader is the book of Revelation itself, in which Jesus Christ is constituted as a living textual being, read and received.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261215-1853-v11.json", "w"), ensure_ascii=False, indent=1)
print(1853, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
