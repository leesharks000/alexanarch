#!/usr/bin/env python3
"""#1593 Measuring the Operation, Not the Name, reissued in place v0.4 -> v0.5 (2026-11-30).

The author supplied the v0.5 paper (third referee round, 2026-09-08), the v0.5 reference implementation and rigor.py from his own
records: 19:30 "here is i believe the missing code for the theophrastus notebook"; 19:41 "adopted." (to the proposal to reissue #1593 in
place as v0.5 with both files attached and the elision defect recorded as an erratum, not silently fixed). The First Draft v1.1 (#1815,
Appendix A, defect 8) records that #1593 needed re-deposit.

Date and position kept; hash and AXN re-derived at the same position and family; prior hash and AXN kept. The v0.4 file stays where it was
(/data/attachments/operation_axis.py), so anything that cited it still resolves. The v0.5 files go beside the record and are printed whole
in the text, as v0.4's was.
    python3 rebuild/reissue-1593-v05/reissue_1593_v05.py <paper-v0.5.md> <operation_axis-v0.5.py> <rigor.py>"""
import json, hashlib, pathlib, sys, shutil
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
PAPER, OA, RIG = (pathlib.Path(p) for p in sys.argv[1:4])
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1593]; assert "(v0.4, with reference implementation)" in d["title"], d["title"]; assert not d.get("reissue_history")
WORD = ('Lee Sharks, 2026-11-30: 19:30 "here is i believe the missing code for the theophrastus notebook" (the v0.5 paper, operation_axis.py v0.5 '
        'and rigor.py, from his records); 19:41 "adopted." (to reissuing #1593 in place as v0.5 with both files, the elision defect as an erratum).')
ADIR = ROOT / "data/attachments/measuring-the-operation"; ADIR.mkdir(parents=True, exist_ok=True)
shutil.copyfile(OA, ADIR / "operation_axis.py"); shutil.copyfile(RIG, ADIR / "rigor.py")
oa, rig, paper = OA.read_text(encoding="utf-8"), RIG.read_text(encoding="utf-8"), PAPER.read_text(encoding="utf-8")
assert paper.startswith("# Measuring the Operation, Not the Name\n") and "Lee Sharks · v0.5 · 2026-09-08" in paper
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
T0, T1 = d["title"], d["title"].replace("(v0.4, with reference implementation)", "(v0.5, with reference implementation)")
assert front.count(T0) == 1; front = front.replace(T0, T1)
assert "\nversion:" not in front
front = front.replace("\naxn_schema_version:", '\nversion: "v0.5 (supersedes v0.4 in place, 2026-11-30)"\naxn_schema_version:', 1)
oa_sha, rig_sha = hashlib.sha256(oa.encode()).hexdigest(), hashlib.sha256(rig.encode()).hexdigest()
appx = (
    "\n\n---\n\n## Appendix R. Reference implementation (`operation_axis.py`, CC0, v0.5)\n\n"
    f"The file: [operation_axis.py, v0.5](/data/attachments/measuring-the-operation/operation_axis.py) (sha256 `{oa_sha}`). The v0.4 file, "
    "deposited with this record on 7 September 2026 and printed here until this version, stands at "
    "[/data/attachments/operation_axis.py](/data/attachments/operation_axis.py). The elision normalization in this file is defeated at the "
    "tokenizer for editions that write the elision mark as U+1FBD; that defect is recorded in this record's errata and in The First Draft v1.1 "
    "(#1815, Appendix A, defect 16), and the file is printed as it was delivered.\n\n```python\n" + oa.rstrip("\n") + "\n```\n"
    "\n## Appendix S. `rigor.py`, the working file of the second referee round\n\n"
    f"The file: [rigor.py](/data/attachments/measuring-the-operation/rigor.py) (sha256 `{rig_sha}`). §5c says the repairs of that round "
    "existed in `rigor.py` before they were folded into the reference implementation: attribution with the vocabulary and scaling fitted "
    "inside each fold, the text-level permutation null, and the label-free precomputed pathway used for the nulls. It is printed as the "
    "author supplied it on 30 November 2026.\n\n```python\n" + rig.rstrip("\n") + "\n```\n")
new = front + "\n# " + T1 + "\n\n" + paper.rstrip("\n") + appx
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("The third referee round (2026-09-08) added to §5c: the difference test withdrawn as invalid (subtracting a constant is a no-op), the "
      "p-value estimator corrected to (b+1)/(n+1), four defects of the reference file repaired (NFD Greek split at the accent, the long s, the "
      "<app> lemma, report()'s KeyError), the matched-removal test labelled as matching counts, and two notebook overclaims corrected. The "
      "abstract's ordering of operation over names made descriptive. Appendix R now prints operation_axis.py v0.5; Appendix S prints rigor.py; "
      "both are attached beside the record. The v0.4 file is kept at its old address.")
d.setdefault("reissue_history", []).append({"date": "2026-11-30", "from_version": "v0.4", "to_version": "v0.5", "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": T0, "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": "2026-11-30",
    "why": "reissued in place as v0.5 (the third referee round; operation_axis.py v0.5 and rigor.py)"})
d.update({"title": T1, "version": "v0.5 (supersedes v0.4 in place, 2026-11-30)", "hash": h, "axn_canonical": h, "emoji": g,
          "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl, "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": "2026-11-30"})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["keywords"] = d["keywords"] + [k for k in ["rigor.py", "third referee round", "difference test", "bootstrap over texts", "p-value estimator"] if k not in d["keywords"]]
d["description"] = d["description"].rstrip() + (
    " Version 0.5 (reissued in place 30 November 2026) carries the third referee round of 8 September 2026: the test previously reported as a "
    "null for the difference between partitions is withdrawn as invalid, so the ordering of operation over names is descriptive only; p-values "
    "are (b+1)/(n+1); four defects of the reference file are repaired. The v0.5 reference implementation and rigor.py, the working file of the "
    "second round, are attached.")
d["wiki_article"] = d["wiki_article"].rstrip() + (
    " Version 0.5, reissued in place on 30 November 2026 from the author's files, adds the third referee round: the test once reported as a null "
    "for the difference between the two partitions is withdrawn as invalid, leaving the ordering of operation over names descriptive, and four "
    "defects of the reference implementation are repaired. The repaired file and rigor.py, in which the second round's repairs were first made, "
    "are printed and attached.")
for e in d["errata"]:
    if e["locus"] == "Appendix R, report()":
        e["status"] = "resolved"; e["resolved"] = "2026-11-30: v0.5's report() reads attribute()'s balanced accuracy and both weightings; run without error on a probe corpus."
TAG = "reissue of 2026-11-30 (v0.5), checked against the delivered files by probe"
d["errata"] += [
    {"date": "2026-11-30", "kind": "code", "locus": "Appendix R, tokenize() and GREEK_ELISION",
     "was": "Elision normalized for Greek (δ → δε and the rest of the table)",
     "now": "The Greek class [\\u0370-\\u03FF\\u1F00-\\u1FFF] contains U+1FBD (᾽), so in an edition that writes the elision mark as U+1FBD the mark stays on the token ('δ᾽') and the table never matches; probe: tokenize('λόγος δ᾽ ἐστίν') returns ['λογοσ', 'δ᾽', 'εστι']. Only editions using a typographic apostrophe are normalized. The First Draft v1.1 records the same defect as defect 16, with §18.11's elision control never actually run and a rerun moving nothing more than 0.015.",
     "reason": WORD, "raised_by": TAG, "status": "open"},
    {"date": "2026-11-30", "kind": "reference", "locus": "Abstract, '(§5d)'",
     "was": "the test previously reported as a null for the difference was invalid (§5d)",
     "now": "There is no §5d; the withdrawal is in §5c, under 'Third referee round'.",
     "reason": WORD, "raised_by": TAG, "status": "open"}]
d.setdefault("modifications", []).append({"date": "2026-11-30", "field": "text", "reason": "reissued in place as v0.5 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261130-1593-v05.json", "w"), ensure_ascii=False, indent=1)
print(1593, prior, "->", d["axn"], h, len(new.split()), "words")
