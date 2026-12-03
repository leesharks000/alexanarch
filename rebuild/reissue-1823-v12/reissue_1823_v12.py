#!/usr/bin/env python3
"""#1823 EA-REVFIRST-PAUL-01 (Erasing the Reader) reissued in place v1.1 -> v1.2 (2026-12-03). The author, 2026-12-03: 08:30 "we need a
reframing: the citation strengthens all thr other arguments. and it needs a rehearsal of the core argument of revelation first first ... lets look
at the whole argument - we need to reflow"; 08:42-08:48 on scripture's embedded letters, the Epistle of Jeremiah, and the burden on the received
account; 08:44 "lets write"; 08:52, with a reader's report (ChatGPT), "lets address and version". Same pattern as reissue-1823-v11.
    python3 rebuild/reissue-1823-v12/reissue_1823_v12.py"""
import json, hashlib, pathlib, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1823]; assert d["version"].startswith("v1.1"), d["version"]
TODAY = "2026-12-03"
WORD = ('Lee Sharks, 2026-12-03: 08:30 "chatgpt is still not connecting the citation sufficiently to direction. we need a reframing: the '
        'citation strengthens all thr other arguments. and it needs a rehearsal of the core argument of revelation first first. epistles do not '
        'have direct scriptural literary antecedents. revelation does. it supplies a seven church letter format and a commission for future '
        'writing ... lets look at the whole argument - we need to reflow"; 08:42 "it has embedded letters, like revelation. what it does not have '
        'is the epistle as a standalone genre organized as a commission of writing to seven churches and an ancient witness saying paul followed '
        'his predecessor john"; 08:44 "that letter did not stand as a book at paul\'s time ... lets write"; 08:46 "they must explain why a '
        'citation formed according to ancient citational convention ... makes more sense to read as something besides a citation, and especially '
        'why the editorial history has systematically prevented the question from even occurring"; 08:52 "lets address and version".')
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
title = "Erasing the Reader: How to Write Paul from Revelation"
s = (HERE / "candidate-v1.2.md").read_text(encoding="utf-8")
assert s.startswith("# " + title + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "EA-REVFIRST-PAUL-01, v1.2, 3 December 2026, reissued in place" in body and "Not yet reissued" not in body
assert "https://alexanarch.org/data/attachments/" not in body, "supplementary links must use the www form, or the mint ingests them"
treated, h3 = SP.treat(body, {"number": 1823, "hex": d["hex"], "short": "Erasing the Reader", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks", "position": "writing in Grammata: Journal of Operative Philology", "date": d["date"], "registry": D})
V = "v1.2 (supersedes v1.1 in place, 2026-12-03)"
import re as _re; _m = _re.search(r'\nversion: "v1\.1[^"\n]*"\n', front); assert _m, front[:400]; front = front.replace(_m.group(0), f'\nversion: "{V}"\n', 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("Reflowed with the citation as the hinge. New section 1 states the received account and scripture's letters (Jer 36 LXX, 2 Chr 21, 30, "
      "2 Macc 1, Bar 1); new section 2 rehearses Revelation First: scripture's letters are embedded, the standalone epistle under a commission "
      "to churches is not in scripture, the formulae have no ancestor, the Epistle of Jeremiah stands as a book only in the codices and editions "
      "after Paul, Revelation's members have scriptural antecedents (Hab 2:2, Isa 30:8, Jer 37:2 and 36:1 LXX, Ezek 3, Dan 12:4) and it supplies "
      "the letters' form and an open commission; the Muratorian list moved here; the literary case; Revelation's two beginnings, both taken "
      "by Galatians. 0.3-0.5 rewritten (the citation strengthens each argument; where the burden lies). New 4.5, the defences and what each "
      "costs. New 5.1, the address: Galatians alone in Paul to churches in the plural, as Revelation. 3.6: προγράφω in its other uses (Rom 15:4, "
      "Eph 3:3, Jude 4, 1 Macc 10:36) and the places where the letter says what is received of Jesus Christ. 3.7: marked and incorporated "
      "incipits. 4.2: the chain stated without contradiction. 8.7, 10.1, 10.4, 11.2 rewritten. A reader's report (ChatGPT) on the draft, "
      "checked before it was taken in. The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.2 (reflowed: the genealogy of the form rehearsed first, the citation as the hinge)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.2 (3 December 2026, in place) rehearses the core argument of Revelation First "
    "before the citation: scripture's letters are embedded in other books, and the standalone epistle written under a commission to churches "
    "first appears in Revelation, which supplies the letters' frame; the oldest list of the letters says Paul followed John. The citation is "
    "then read as what that genealogy predicts, and the received account is asked to explain both the reading and the history that kept the "
    "question from being asked.")
d["falsification_conditions"] = d["falsification_conditions"].rstrip() + (" At v1.2: the genealogy weakens if a standalone letter opening "
    "and closing in the Pauline formulae, or a set of letters to congregations written under a prophetic commission, is shown in scripture "
    "or in Jewish scriptural writing before Paul.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.2 sets out two genealogies of the epistle. On the received account the "
    "letter to churches begins with Paul and has no scriptural ancestor; on the Revelation First account it begins in Revelation, whose "
    "commission to write, book sent as letter, eaten scroll and unsealed prophecy each have scriptural antecedents. Galatians takes "
    "Revelation's two beginnings, the letter's prescript and the book's title, the second as the source of its gospel.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.2 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261203-1823-v12.json", "w"), ensure_ascii=False, indent=1)
print(1823, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
