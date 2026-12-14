#!/usr/bin/env python3
"""#1851 EA-REVFIRST-FRANKFURTER-01 (Both Ways) reissued in place v1.0 -> v1.1 (2026-12-14). Pattern of reissue-1823-v12.
The candidate is revelationfirst-com unfolding/notebook/work/custody/frankfurter/RESPONSE.md at v1.1, copied here.
    python3 rebuild/reissue-1851-v11/reissue_1851_v11.py"""
import json, hashlib, pathlib, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1851]; assert d["version"].startswith("v1.0"), d["version"]
TODAY = "2026-12-14"
WORD = ('Lee Sharks, 2026-12-14: 17:18 "why did we not discuss the logos of god, when looking at johannine language in revelation?"; 17:19 "yes, 1.1 - its the clearest '
        'example of not being able to fucking read"; 17:20 "a biblical studies scholar can say without blinking that revelation holds no johannune language when they share '
        'a unique overlap on the most distinctive johannine language. that is incompetencr"; 17:22, with a machine reading of v1.0, "lets use this as a foil against which to '
        'sharpen the argument"; 17:26 "we must taunt them. if they were confident enough to stand on equal terms they wouldnt need all this sleight of hand"; 17:27 "we must '
        'taunt them into applying an equal measure. they must show it - not assert it, not sneer about it, not magic it around - fucking show it. and keep the bar steady."; '
        '17:27 "yes, adopted".')
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
title = "Both Ways: Frankfurter's Seven Letters and the Direction It Assumes"
s = (HERE / "candidate-v1.1.md").read_text(encoding="utf-8")
assert s.startswith("# " + title + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "EA-REVFIRST-FRANKFURTER-01 · v1.1, 14 December 2026" in body and "## 12. On equal terms" in body and "8.7. Hebrews has it too." in body
assert "https://alexanarch.org/data/attachments/" not in body
treated, h3 = SP.treat(body, {"number": 1851, "hex": d["hex"], "short": "Both Ways", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks", "position": "writing in Grammata: Journal of Operative Philology", "date": d["date"], "registry": D})
V = "v1.1 (supersedes v1.0 in place, 2026-12-14)"
import re as _re; _m = _re.search(r'\nversion: "?v1\.0[^"\n]*"?\n', front); assert _m, front[:400]; front = front.replace(_m.group(0), f'\nversion: "{V}"\n', 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("The Word of God, listed in v1.0 in one line, developed (8.4-8.7): Revelation's five uses of the phrase, four of the word borne and one the name (19:13); "
      "John 1:14 joining the Word and the dwelling Revelation holds apart; Heb 4:12 and the two-edged sword, found only there and at Rev 1:16 and 2:12; the verdict of no Johannine "
      "language traced to Dionysius (HE 7.25.21-22), whose list does not name the Word. Sharpened against a machine reading of v1.0: 0.5 (the thesis is not that the direction is "
      "undetermined), 3.14 (the same bar for both orders), 6.4 (three standings of claim), 8.8 (the bar at language). New 12, On equal terms: the measure stated once and held still, "
      "applied to Revelation last and to Revelation first, with what Revelation first still owes named. The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (the Word of God; the same bar; On equal terms)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.1 (14 December 2026, in place) develops the Word of God: Revelation names Jesus Ὁ Λόγος τοῦ Θεοῦ (19:13), "
    "the one name for Jesus it shares only with the Johannine writings, so the claim of no Johannine language reads past it; the claim descends from Dionysius of Alexandria. "
    "It holds both chronologies to one measure, stated once: a claim of direction counts when it is shown at the loci, with the other direction tested there, and not when it is asserted.")
d["falsification_conditions"] = d["falsification_conditions"].rstrip() + (" At v1.1: the measure of 12.2 fails if it is shown applied to one order and not the other in this response.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.1 adds that Revelation calls Jesus the Word of God (19:13), a name otherwise found only in John's Gospel and First John, "
    "and ends by setting one standard of evidence for both orders of the books, listing what each must still show.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261214-1851-v11.json", "w"), ensure_ascii=False, indent=1)
print(1851, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
