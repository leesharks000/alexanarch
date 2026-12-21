#!/usr/bin/env python3
"""#1865 EA-REVFIRST-APOKALYPSIS-01 (An Abundance of Apocalypses) reissued in place v1.0 -> v1.1 (2026-12-21), in the pattern of
rebuild/reissue-1836-v11/reissue_1836_v11.py. Text: rebuild/abundance/ABUNDANCE-v1.1.md.
    python3 rebuild/abundance/reissue_v11.py"""
import json, hashlib, pathlib, sys, importlib.util, re
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
RP = ROOT / "data/registry.json"; raw = RP.read_text(encoding="utf-8"); COMPACT = "\n" not in raw[:2000]
R = json.loads(raw); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1865]; assert d["version"] == "v1.0", d["version"]
TODAY = "2026-12-21"
T_OLD = d["title"]
T_NEW = ("An Abundance of Apocalypses: The Noun ἀποκάλυψις and the Verb ἀποκαλύπτω in the New Testament and Beyond, Read as Possible References to the Book "
         "of Revelation (EA-REVFIRST-APOKALYPSIS-01)")
WORD = ('Lee Sharks, 2026-12-21: 09:38 "the job is to take every single reference to revelation, and show how it can be productively read as referring to or developing '
        'from the book of revelation"; "we should expand to the verb and other forms as well"; 09:50 "even in loci where its measured as conventional reading more reach, we '
        'give the best reading able to make sense of it as a reference to the book ... some examples can be open exercises in interpretive virtuosity"; his runs at John 12:38 '
        '(10:23), Gal 3:23 (10:32) with the rotation of the citation through Galatians (10:33), and Matt 10:26 (10:54); 11:51 "lets go ahead and do our best to enhance the '
        'remaining interpretive exercises, and lets strengthen the overall revelation first frame ... then version".')
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
src = (HERE / "ABUNDANCE-v1.1.md").read_text(encoding="utf-8")
assert src.startswith("# " + T_NEW + "\n"), src[:200]
body = src.split("\n", 1)[1].strip("\n") + "\n"
assert "v1.1, 21 December 2026" in body and "## VIII. The verb ἀποκαλύπτω" in body and "## IX. The census in the Revelation First program" in body
treated, h3 = SP.treat(body, {"number": 1865, "hex": d["hex"], "short": "An Abundance of Apocalypses", "title": T_NEW, "title_line": T_NEW,
                              "name": "Rebekah Cranes and Johannes Sigil", "name_note": "heteronyms of Lee Sharks",
                              "position": "writing in Provenance: Journal of Forensic Semiotics", "date": d["date"], "registry": D})
V = "v1.1 (supersedes v1.0 in place, 2026-12-21)"
m = re.search(r'\nversion: "?v1\.0"?\n', front); assert m, front[:800]
front = front.replace(m.group(0), f'\nversion: "{V}"\n', 1)
mt = re.search(r'\ntitle: [^\n]*\n', front); assert mt
front = front.replace(mt.group(0), "\ntitle: " + json.dumps(T_NEW, ensure_ascii=False) + "\n", 1)
ka = "\n  - apokalypsis\n"; assert front.count(ka) == 1
front = front.replace(ka, ka + "  - ἀποκαλύπτω\n  - \"Galatians 3:23\"\n  - \"John 12:38\"\n  - \"Habakkuk 2:2\"\n  - book of life\n", 1)
new = front + "\n# " + T_NEW + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("Adds the verb ἀποκαλύπτω, all 26 New Testament uses, under the same procedure (Part VIII), with an entry for it (Appendix B); gives the book reading its best run at "
      "every locus, including where the received reading has the wider reach, and marks the runs that need a step the locus does not give as exercises (0.2, 0.7, 8.3); "
      "re-reads the six noun loci where v1.0 had recorded that the book 'adds nothing' (6.2b: Gal 2:2 and Eph 3:3 now book wider; 1 Cor 1:7, 1 Pet 4:13 and 1 Cor 14:6 even); "
      "adds Habakkuk 2:2-4 as the frame of Rom 1:17, Gal 2:2 and Phil 3:12-15, the rotation of the citation through Galatians (8.17a), faith, knowledge and thought in Revelation "
      "(8.19a), and the census's place in the Revelation First program (Part IX). Runs at John 12:38, Gal 3:23 and Matt 10:26, and the rotation, are Lee Sharks's, credited at each. "
      "Tally of the 43 loci: book wider 15, even 24, received wider 4. Title extended to name the verb. SPXI v0.2 layers re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": T_OLD, "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (the verb; the best run at every locus; the program)"})
d.update({"title": T_NEW, "version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.1 (21 December 2026, in place) adds the verb ἀποκαλύπτω, 26 uses in the New Testament and none in Revelation, whose one "
    "use of the family is its title; gives the book reading its best run at every locus; and places the census in the Revelation First program. Of 43 loci, the book reading has "
    "the wider reach at 15, the received reading at 4. Galatians turns the title through case, voice and time (1:12, 1:16, 2:2, 3:23); Habakkuk's written vision frames Rom 1:17, "
    "Gal 2:2 and Phil 3.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.1 extends the census to the verb ἀποκαλύπτω, which Revelation never uses, and gives every locus its best run as a "
    "reference to the book. Of the 43 New Testament loci of the noun and the verb, the book reading has the wider reach at 15 and the received reading at 4.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.1 at the author's word; prior hash, AXN and title in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(new, encoding="utf-8")
RP.write_text(json.dumps(R, separators=(",", ":"), ensure_ascii=False) if COMPACT else json.dumps(R, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261221-1865-v11.json", "w"), ensure_ascii=False, indent=1)
print(1865, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
