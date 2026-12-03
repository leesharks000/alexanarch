#!/usr/bin/env python3
"""#1823 EA-REVFIRST-PAUL-01 (Erasing the Reader) reissued in place v1.0 -> v1.1 (2026-12-03). The author, 2026-12-02: 19:07 "we have erred
how are we arguing for a direct citation while also disavowing historical priority? it makes no sense. if paul is citing revelation, revelation
came first. that simple" (with the reading of the chain: the gospel from the book itself); 19:10 "my sense is that citing by first line is
entirely standard"; 19:21 "lets pay the full collation"; 2026-12-03 06:12 "the word". The body is re-treated with SPXI Protocol v0.2 (#755)
at the same number and hex, as at the mint. Date, position and family kept; hash and AXN re-derived; the prior hash and AXN kept in
reissue_history and axn_prior. The pattern is rebuild/reissue-1821-v11/.
    python3 rebuild/reissue-1823-v11/reissue_1823_v11.py"""
import json, hashlib, pathlib, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1823]; assert d["version"].startswith("v1.0"), d["version"]
TODAY = "2026-12-03"
WORD = ('Lee Sharks, 2026-12-02: 19:07 "we have erred how are we arguing for a direct citation while also disavowing historical priority? it '
        'makes no sense. if paul is citing revelation, revelation came first. that simple. also: the reception chain - my reading is that paul '
        'claims his gospel comes from the book itself. Jesus is a textual being, a word made text. that is the pauline innovation. they can have '
        'their sense of without mediation - so long as they understand that to mean directly mediated through a book"; 19:10 "we should also '
        'look some at ancient citation conventions. my sense is that citing by first line is entirely standard"; 19:21 "lets pay the full '
        'collation"; 2026-12-03 06:12 "the word".')
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
title = "Erasing the Reader: How to Write Paul from Revelation"
s = (HERE / "candidate-v1.1.md").read_text(encoding="utf-8")
assert s.startswith("# " + title + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "EA-REVFIRST-PAUL-01, v1.1, 3 December 2026, reissued in place" in body and "Not yet reissued" not in body
assert "https://alexanarch.org/data/attachments/" not in body, "supplementary links must use the www form, or the mint ingests them"
treated, h3 = SP.treat(body, {"number": 1823, "hex": d["hex"], "short": "Erasing the Reader", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks", "position": "writing in Grammata: Journal of Operative Philology", "date": d["date"], "registry": D})
V = "v1.1 (supersedes v1.0 in place, 2026-12-03)"
assert front.count("\nversion: v1.0\n") == 1; front = front.replace("\nversion: v1.0\n", f'\nversion: "{V}"\n')
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("The citation is the priority: if Gal 1:12 names Revelation, Revelation came first (0.0, 0.3, 0.4 claims 1 and 3, 3.4, 7.7.4, 9.1, A.4, "
      "A.8 rewritten; v1.0 had said the tests do not show direction, letting the tests' word stand for the order of the books). The chain of "
      "transmission is answered from the book itself, at the author's reading: Paul receives his gospel from the book, in which Jesus Christ is "
      "word (1.6; 2.2 step 2; 8.1; A.1), with Rev 1:2, 1:3, 1:11, 1:19, 19:13, 22:18-19 and Gal 1:16, 3:1 read in the seat. A new 1.7 collates "
      "citing by first words in the originals: Callimachus' Pinakes in Athenaeus; Dionysius, Ad Ammaeum 1 (an ancient proof of priority by the "
      "later work's mention of the earlier); Diogenes Laertius, books and letters by their beginnings; Origen in Eusebius HE 6.25.2; the "
      "Mishnah, Berakhot 2:2 and Megillah 3:4; Mark, Paul, Herodotus, Thucydides; Frogs; Ovid; Revelation named by its first word from the "
      "second century. 7.5's band for Gal 1 corrected to Rev 1, 12 and 22. The author's words of 2 December 19:07 and 19:10 added to 0.1. The "
      "working notebook v0.28 (P31-P32) attached beside v0.27. The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (the citation is the priority; the gospel from the book itself; citing by first words collated)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.1 (3 December 2026, in place) states that the citation is the priority: a letter "
    "that names a book as the source of its gospel was written after it. It reads Paul as claiming his gospel from the book itself, in which "
    "Jesus Christ is word, and collates the ancient practice of naming a book by its first words, including an ancient critic's proof of "
    "priority by the same form of argument.")
d["falsification_conditions"] = d["falsification_conditions"].rstrip() + (" At v1.1: the priority rests on the reading of Gal 1:12 as a "
    "citation; it falls with that reading, and not with the tests. A demonstration that ἀποκάλυψις Ἰησοῦ Χριστοῦ could not, in the period, "
    "name a work by its opening words would weaken it; the collation of 1.7 finds the practice ordinary.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.1, reissued in place on 3 December 2026, draws the consequence of the citation: "
    "if Paul names Revelation as the source of his gospel, Revelation was written first. It reads Paul's claim to have received his gospel "
    "from no human and by no teaching as a claim to have received it from the book, and shows from Greek, Hebrew and Latin sources that "
    "naming a book by its first words was ordinary practice.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261203-1823-v11.json", "w"), ensure_ascii=False, indent=1)
print(1823, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
