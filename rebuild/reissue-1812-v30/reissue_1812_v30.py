#!/usr/bin/env python3
"""#1812 EA-REVFIRST-MATTHEW-01 reissued in place v2.1 -> v3.0 (2026-11-30). The author, 2026-11-30: 20:30 "im looking to expand how
to write matthew. the major argument is that once Rev is admitted as a source it is by occam's razor the simplest path, all else held
constant. lets proceed through to the revision - run whatever remaining tests there are and expand"; 20:41, with reviews of the v3.0
candidate by DeepSeek and ChatGPT pasted: "lets go ahead and version". Date and position kept; hash and AXN re-derived at the same
position and family; the prior hash and AXN kept.
    python3 rebuild/reissue-1812-v30/reissue_1812_v30.py"""
import json, hashlib, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1812]; assert d["version"].startswith("v2.1"), d["version"]
WORD = ('Lee Sharks, 2026-11-30: 20:30 "im looking to expand how to write matthew. the major argument is that once Rev is admitted as a source '
        'it is by occam\'s razor the simplest path, all else held constant. lets proceed through to the revision - run whatever remaining tests '
        'there are and expand"; 20:41 "lets go ahead and version" (with reviews of the candidate by DeepSeek and ChatGPT).')
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
s = (HERE / "candidate-v3.0.md").read_text(encoding="utf-8"); s = s[s.index("*Grammata: Journal of Operative Philology."):]
assert "v3.0, 30 November 2026 (v1.0, v1.1 and v2.1 on 27 November; reissued in place" in s
assert ' "version": "3.0",' in s and "not deposited" not in s and "](https://www.alexanarch.org/data/attachments/how-to-write-matthew/REV-TO-MATTHEW-BEARERS.png)" not in s
V0 = '\nversion: "v2.1 (supersedes v1.1 in place, 2026-11-27)"\n'; assert front.count(V0) == 1
front = front.replace(V0, '\nversion: "v3.0 (supersedes v2.1 in place, 2026-11-30)"\n')
KW = ["argument from economy", "Occam's razor", "Q source", "division of labour", "Dead Sea Scrolls", "second reader", "Cohen's kappa", "direction instruments"]
assert front.count("  - unexplained residue\n---") == 1
front = front.replace("  - unexplained residue\n---", "  - unexplained residue\n" + "".join(f"  - {k}\n" for k in KW) + "---")
SUB = (" For v3.0 the new sections were drafted the same way from the working files (rebuild/unfolding-map/sources, dss and arrow): the "
       "prediction of each source's function and the economy test were sealed by hash before they were run; 366 rows were coded by Claude as "
       "first reader, knowing the thesis; a stratified fifth was coded by a separate Claude instance as second reader, given the texts and the "
       "codebook and not the prediction, the totals or the first codes; reviews of the v3.0 candidate by DeepSeek and ChatGPT were pasted by the "
       "author, checked item by item against the data, and incorporated where they held.")
a = "found right on seven repairs including one miscount, and incorporated."
assert d["substrate"].count(a) == 1; d["substrate"] = d["substrate"].replace(a, a + SUB)
b = "reviews by ChatGPT (LABOR) and Gemini were pasted by the author, checked item by item and incorporated."
assert front.count(b) == 1; front = front.replace(b, b + SUB)
new = front + "\n# " + d["title"] + "\n\n" + s.rstrip("\n") + "\n"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("The argument is stated as the paper's: once Revelation is admitted as a source, it is by Occam's razor the simplest path, all else held "
      "constant. New section O counts it under seal on 366 rows coded from seven extant sources: without Revelation they reach 354 of Matthew's "
      "1,068 verses, with it 544; 131 verses in the remit of Q and M acquire an extant candidate; three of three sealed predictions held. O.8 "
      "keeps admissibility, economy, direction and history apart. Section S extended (S.9 to S.15): a sealed prediction of each source's main "
      "function, partial (four of seven); one instrument for words kept, with an exchanged baseline; a table of operations; a blind second "
      "reader on a stratified fifth (function kappa 0.64, staging 0.74, the other operations below the bar and read as one reader's codes). New "
      "section D, the Dead Sea Scrolls. E.13 counts the letters. M.2 adds the scrolls to the map (67.9 to 70.9 per cent) and M.2a sets the four "
      "measures of reach side by side. XIV.7a reports the direction instruments, calibrated on quotation and on retelling, none of which decides "
      "direction on the ledger. P.8's claims given what would count against each. XIV.9 tallies what held and failed. Appendix B rewritten for "
      "v3.0. Sections I to XII, E.1 to E.12, J and T stand as at v2.1.")
d.setdefault("reissue_history", []).append({"date": "2026-11-30", "from_version": "v2.1", "to_version": "v3.0", "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": "2026-11-30", "why": "reissued in place as v3.0 (the argument from economy; the sources coded; the scrolls)"})
d.update({"version": "v3.0 (supersedes v2.1 in place, 2026-11-30)", "hash": h, "axn_canonical": h, "emoji": g,
          "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl, "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": "2026-11-30"})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["keywords"] = d["keywords"] + [k for k in KW if k not in d["keywords"]]
d["description"] = d["description"].rstrip() + (
    " Version 3.0 (30 November 2026, in place) states the argument from economy and counts it under seal. On one coding of 366 rows from "
    "seven extant sources (the Septuagint cited by formula and used tacitly, Revelation, Philo through Revelation, the letters, Josephus and "
    "the Dead Sea Scrolls), admitting Revelation and changing nothing else raises the verses of Matthew reached from 354 to 544 of 1,068 "
    "(33.1 to 50.9 per cent). Within the received account's own bins, the material shared with Luke alone, the remit of the sayings source, "
    "goes from 40.2 to 63.6 per cent and Matthew's own material, the remit of its special sources, from 34.8 to 55.5; 131 verses in those "
    "two remits acquire an extant candidate. The predictions sealed with the test held. The paper also codes how Matthew handles each source: "
    "a prediction of each source's main function, sealed before coding, held for four of seven; a blind second reader reproduced the function "
    "codes and the staging of sayings as events, and not the other operations. Neither the economy count nor the direction instruments "
    "built so far decide which book came first, and the count lacks its control, a book from outside the system run the same way.")
d["methodology"] = d["methodology"].rstrip() + (
    " At v3.0: every row that held under its own record's rule (366) was coded for what it supplies (seven functions) and for seventeen "
    "operations and six measures, by one reader knowing the thesis, after a prediction of each source's main function was sealed by hash; a "
    "second reader, blind to the prediction, the totals and the first codes, coded a stratified fifth (73 rows), and agreement is Cohen's "
    "kappa against a bar of 0.6 set in advance. Words kept were scored on one instrument for every Greek source (word families after the "
    "preverb, stop words dropped, fixed opposites), against twenty spans of Matthew of the same length; the scrolls through a Greek–Hebrew "
    "bridge. The economy test was sealed by hash before it ran: the same rows, the same rule of reach and the same allocation of verses into "
    "the received account's bins, with and without Revelation.")
d["falsification_conditions"] = d["falsification_conditions"].rstrip() + (
    " At v3.0: a book from outside the hypothesized system, given a ledger the same way by a reader blind to Matthew, reaching as many "
    "verses in the remit of Q and M as Revelation does, would leave the economy count without force; a second blind reader failing to "
    "reproduce the function codes or the staging on a new sample would withdraw those findings to the first reader's habit.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 3.0, reissued in place on 30 November 2026, puts the argument from economy at "
    "the head of the paper. Holding a coded set of 366 relations from seven extant sources constant and admitting Revelation alone, it reports "
    "that the share of Matthew reached rises from about a third to about half, and that 131 verses in the remit of the hypothetical sayings "
    "source and of Matthew's special material acquire an extant candidate. It codes how Matthew handles each source, with a prediction sealed "
    "beforehand that held in part and a blind second reader, adds the Dead Sea Scrolls as a source of practice, and reports direction "
    "instruments calibrated on known retellings that do not decide the order of the two books. It states that the count lacks a control from "
    "outside the hypothesized system.")
d.setdefault("modifications", []).append({"date": "2026-11-30", "field": "text", "reason": "reissued in place as v3.0 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261130-1812-v30.json", "w"), ensure_ascii=False, indent=1)
print(1812, prior, "->", d["axn"], h, len(new.split()), "words")
