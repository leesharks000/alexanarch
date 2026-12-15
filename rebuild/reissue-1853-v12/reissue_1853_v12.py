#!/usr/bin/env python3
"""#1853 EA-ERRATUM-COMEINFLESH-01 reissued in place v1.1 -> v1.2 (2026-12-15). Pattern of reissue-1853-v11.
The candidate is rebuild/reissue-1853-v11/candidate-v1.1.md with 3.11.2 and 3.14.1 added, as candidate-v1.2.md here.
    python3 rebuild/reissue-1853-v12/reissue_1853_v12.py"""
import json, hashlib, pathlib, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1853]; assert d["version"].startswith("v1.1"), d["version"]
TODAY = "2026-12-15"
WORD = ('Lee Sharks, 2026-12-15: 11:17 "to read it in the conventional way is to make 1 john stupid, as shown with a single example of a false spirit that gives the statement that hesus christ came in the body - and there are so many. why would they make 1 john stupid?"; 11:18 "find a single evil person who said or says that jeaus christ came in a body to earth" and "there are SO MANY! to read it this way, is not only to read it weirdly, but to make it a FALSE TEST THAT CANT DISTINGUISH ANYTHING"; 11:19 "it is to make 1 john a DECEIVER that teaches people they can DISTINGUISH things by measures that cant DISTINGUISH them"; 11:20 "and yes - it must go into the erratum"; 11:21 "the hermeneutic of 1 john, strictly applied, makes of the received reading, a deceiving reading"; 11:22 "contrary to jesus christ having come in the flesh. relocating the decisive item to a propositional gate that cannot distinguish a thing."')

fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
title = "Erratum to the Test of the Spirits: What Has Come in Flesh Is the Revelation Received, Struck and Named (EA-ERRATUM-COMEINFLESH-01)"
s = (HERE / "candidate-v1.2.md").read_text(encoding="utf-8")
assert s.startswith("# " + title + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "EA-ERRATUM-COMEINFLESH-01 · v1.2, 15 December 2026" in body and "3.11.2. *Those the test would pass.*" in body and "3.14.1." in body
assert "https://alexanarch.org/data/attachments/" not in body
treated, h3 = SP.treat(body, {"number": 1853, "hex": d["hex"], "short": "Erratum to the Test of the Spirits", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks", "position": "in the Revelation First programme", "date": d["date"], "registry": D})
V = "v1.2 (supersedes v1.1 in place, 2026-12-15)"
import re as _re; _m = _re.search(r'\nversion: "?v1\.1[^"\n]*"?\n', front); assert _m, front[:400]; front = front.replace(_m.group(0), f'\nversion: "{V}"\n', 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("New 3.11.2: those the sentence-test would pass, from the received reading's own sources: Celsus (Contra Celsum 1.69-70), Cerinthus (Adv. haer. I.26.1), Pilate (John 19:5), the false christs (Matt 24:5, 24). New 3.14.1: the hermeneutic of 1 John, strictly applied, makes of the received reading a deceiving reading, a measure that cannot discriminate taught as one that can (2:26; 3:7; 4:6; 2 John 7; Rev 13:14; 19:20). The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.2 (those the sentence-test would pass; the received reading a deceiving reading by the letter's own measure)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.2 names those the sentence-test would pass, Celsus, Cerinthus, Pilate and the false christs, and argues that the letter's own hermeneutic, strictly applied, makes of the received reading a deceiving reading: a measure that cannot discriminate, taught as one that can.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.2 adds that, read as assent to a sentence, the test is passed by the church's opponent Celsus and by the false christs, so that by the letter's own measure the received reading is a deceiving one.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.2 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261215-1853-v12.json", "w"), ensure_ascii=False, indent=1)
print(1853, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
