#!/usr/bin/env python3
"""#1836 EA-REVFIRST-NTNC-01 (The New Testament Is Not a Christian Book) reissued in place v1.0 -> v1.1 (2026-12-07). Same pattern as reissue-1833-v11.
    python3 rebuild/reissue-1836-v11/prepare_candidate_v11.py && python3 rebuild/reissue-1836-v11/reissue_1836_v11.py"""
import json, hashlib, pathlib, sys, importlib.util, re
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1836]; assert d["version"].startswith("v1.0"), d["version"]
TODAY = "2026-12-07"
WORD = ('Lee Sharks, 2026-12-07, on a ChatGPT reading of #1836 from its record page\'s Ask string (seated as v12.996): 20:30 "it misses the most important function of the socket '
        'philo created for the name jesus, the completion of which as in revelation is a natural operation. its treatment of universalizing and particularizing is extremely binary. '
        'i *do* deny the historicity of christ in any normal or common usage way that is meant. i do not deny the historicity of the *logos* ... it doesnt really build the sense of what a '
        '*threat* a unified diaspora ... could pose, or the consistency of the jews role as leading cultural producers. or the extent of the pogroms"; 20:56 "the closest thing to a historical '
        'jesus is josephus as john the baptist, also a heteronym, and the books take great pains to make sure we do not make that mistake. the book of revelation constitutes the historical '
        'jesus ... yes - lets revise. its all over the place"; 21:01 "we could start w tacitus and josephus on the signs in the temple"; 21:14 "lets work the revisions through the paper, '
        'tighten it up"; 21:51 "a navigable outline or holographic kernel"; 21:55 "lets version".')
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
t0 = "The New Testament Is Not a Christian Book: Fragmenting a Tradition"
s = (HERE / "candidate-v1.1.md").read_text(encoding="utf-8")
assert s.startswith("# " + t0 + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "Version 1.1 · 7 December 2026" in body and "The signs before the fall" in body
treated, h3 = SP.treat(body, {"number": 1836, "hex": d["hex"], "short": "The New Testament Is Not a Christian Book", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks, with Sparrow Wells and Dr. Orin Trace", "name_note": "Sparrow Wells and Dr. Orin Trace are heteronyms of Lee Sharks",
                             "position": "in the Revelation First programme", "date": d["date"], "registry": D})
V = "v1.1 (supersedes v1.0 in place, 2026-12-07)"
m = re.search(r'\nversion: "?v1\.0[^"\n]*"?\n', front); assert m, front[:600]; front = front.replace(m.group(0), f'\nversion: "{V}"\n', 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("Opens on the signs before the fall (Josephus, War VI.288-315; Tacitus, Histories V.13; Suetonius, Vespasian 4.5) read as transformations of Revelation (#1737), the historians' unnamed writing read as the book. "
      "A kernel, one line per section, after the cast of voices. §6: Philo's socket for the name built and Revelation's naming as its natural completion (the caution to a note); Revelation constitutes "
      "the historical Jesus; the room for an ordinary historical Jesus nearly empty; the witness who is not the light, Josephus behind John (#832). §4 and §11: universal and particular as halves of one "
      "practice the custodies cut apart. §8: the diaspora Rome faced, as a rival universality, and the ancient counts of the killing given as reported. Tightened throughout (about 20,650 words to 19,400 "
      "with the opening and the kernel): §2's naming section, the commentators, the disclosure of the name, Yavneh and the benediction compressed; §12 one movement; digressions cut (the mask, McConnell, "
      "the machine-reception paragraph). The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (the signs before the fall; the socket filled; Revelation constitutes the historical Jesus; the diaspora; tightened)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.1 (7 December 2026, in place) opens on the signs before the fall of the Temple in Josephus and Tacitus, read as transformations of Revelation: "
    "the historians narrate the fall through a Jewish book they will not name and give its world ruler to their emperor. It builds Philo's socket for the name Jesus, which Revelation fills; "
    "holds that Revelation constitutes the historical Jesus, with the witness who is not the light, John, as the nearest historical person in that place; treats universal and particular as "
    "halves of one practice the custodies cut apart; and sets the diaspora Rome faced, and the ancient counts of its killing, inside the first custody.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.1 opens on the signs that Josephus and Tacitus report before the fall of the Temple, read as transformations of the Book of Revelation, "
    "and holds that Revelation constitutes the historical Jesus.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261207-1836-v11.json", "w"), ensure_ascii=False, indent=1)
print(1836, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
