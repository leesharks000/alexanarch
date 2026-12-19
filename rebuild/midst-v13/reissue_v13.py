#!/usr/bin/env python3
"""Reissue in place: #1758 In the Midst of the Seven, v1.2 -> v1.3, at the author's word of 2026-12-19 14:09 ("yes adopted on 1758 and the hologram"),
on his statements of 13:44 and 13:56 (Revelation Last as an actively maintained reapportionment of evidence, standing, reading and inference) and a ChatGPT
reading he supplied with them, adopted at the same word (the claim stated directly; the precise interpretive act and the chronological work it performs).
Additions only: 16.7a(e); 19.13; the packet's version fields. Every sentence quoted from v1.2 by the holograms and #1862 kept verbatim. Hash and AXN
re-derived at the same position and family. Adapted from rebuild/midst-v12/reissue_v12.py.    python3 rebuild/midst-v13/reissue_v13.py"""
import json, hashlib, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as A
raw = (ROOT / "data/registry.json").read_text(encoding="utf-8"); R = json.loads(raw); D = {x["deposit_number"]: x for x in R["deposits"]}
n = 1758; d = D[n]; assert d["version"] == "v1.2", d["version"]
p = ROOT / d["full_text_path"].lstrip("/"); s = p.read_text(encoding="utf-8")
def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:90], s.count(old)); s = s.replace(old, new)
KEEP = ["The paper does not decide the date of the Apocalypse or of any letter, the identity of Zechariah's Ἀνατολή, or the historicity of any person, and it reads no motive.",
        "Whether that construction reached the Apocalypse from Philo's text or through a tradition that carried it is left open, and so is every other dependence (Justin on Philo; the letters to churches on the Apocalypse, 15.3).",
        "On these grounds the paper states the dependence: the opening vision of the Apocalypse and its seven letters are built on the Philonic construction of the lampstand, the high priest and the Logos.",
        "What stays open is the route, Philo's text or a tradition that carried his reading.", "No received chronology puts the Apocalypse before them.",
        "A standard that refuses this dependence refuses the field's conceptual dependences with it, Hebrews and 1 Corinthians among them.",
        "Withholding the admission keeps that reception model in place.",
        "the withheld name as a socket the receiver fills, and the Apocalypse's written name as that socket given"]
for k in KEEP: assert k in s, k
for k in ["16.6. What the record shows.", "Now this cannot be an accident.", "either way, the question is heard. The same question for the Apocalypse, on a denser and transformed cluster, was filed (16.6)."]:
    assert k in s, k
T1 = d["title"]; T2 = T1.replace("(EA-MIDST-01 v1.2)", "(EA-MIDST-01 v1.3)"); assert T2 != T1
sub("(EA-MIDST-01 v1.2)", "(EA-MIDST-01 v1.3)", 2); sub("\nversion: v1.2\n", "\nversion: v1.3\n")
sub("EA-MIDST-01 v1.2 · Johannes Sigil", "EA-MIDST-01 v1.3 · Johannes Sigil"); sub("in the Crimson Hexagonal Archive, EA-MIDST-01 v1.2, by", "in the Crimson Hexagonal Archive, EA-MIDST-01 v1.3, by")
sub(' "version": "1.2",', ' "version": "1.3",')
sub("v1.2 on the author's points of 2026-12-19: the arrow granted by every received chronology and the standard drawn, 16.7a, 19.12), each point",
    "v1.2 on the author's points of 2026-12-19: the arrow granted by every received chronology and the standard drawn, 16.7a, 19.12; v1.3 the same day: Revelation Last as a maintained reapportionment, 16.7a(e), 19.13), each point")
m = re.search(r'\n  \{"version": "1\.2", "date": "2026-12-19", "note": "(?:[^"\\]|\\.)*"\}', s); assert m
s = s.replace(m.group(0), m.group(0) + ',\n  {"version": "1.3", "date": "2026-12-19", "note": "Revelation Last as an actively maintained reapportionment of evidence, standing, reading and inference, shown at the paper\'s own joins (16.7a(e), 19.13)"}', 1)

E = ("(e) Revelation Last, maintained. The refusal is one act of a kind. Revelation Last is not an accident of reception: it is actively maintained, through a reapportionment of evidence, standing, reading and inference. "
     "At the evidentiary joins, interpretive decisions assign a relation its direction, grant witnesses unequal authority, and distribute the burden of explanation unequally; the received chronology is then presented as the ground "
     "of decisions that have helped to produce it. This paper's joins show the act and the chronological work it does. At 1:12 Charles files the Philonic lampstand as inheritance, \"after-thoughts\" of which the Seer was "
     "\"probably wholly unconscious\", and at 21:19–20 he credits the Seer with design, \"Now this cannot be an accident\" (16.6): the filing decides on which side of the join the Philonic reading falls, and with it what the "
     "book could have known when it was written. Hebrews' dependence on Philo is heard, and the Apocalypse's denser cluster is filed (16.4a): the same kind of evidence, given unequal standing. The direction a relation receives "
     "follows the place the book is already given, and the place is then confirmed by the direction. Recovering each decision, locus by locus, makes the arrangement available for judgment again.")
sub("Withholding the admission keeps that reception model in place. That is what the refusal does; the paper reads no motive (0.5).",
    "Withholding the admission keeps that reception model in place. That is what the refusal does; the paper reads no motive (0.5). " + E)
P1913 = ("19.13. Version 1.3 (2026-12-19). The author, the same afternoon: \"the evidentiary standard for revelation first is already more rigorous, symmetrically applied, and comprehensive than the field's standards\" (13:44); "
         "\"revelation last is an actively maintained reapportionment of evidence and reading, not an accident of reception, and that is visible at every evidentiary join\"; \"a reapportionment of evidence, standing, reading, and inference\" (13:56). "
         "A ChatGPT reading of those statements, supplied by the author with his word of 14:09 (\"yes adopted on 1758 and the hologram\"), was checked against the paper and taken: the claim stated directly, as decisions that assign direction, "
         "grant witnesses unequal authority and distribute burdens unequally, the received chronology then presented as the ground of decisions that helped to produce it; and the demonstration placed where it is strongest, "
         "at the precise interpretive act and the chronological work it performs. The acts named are the paper's own (16.4a, 16.6). Added: 16.7a(e). Composed by Claude (Anthropic, Claude Opus 5.5) in session. Nothing else is changed.")
m = re.search(r"\n19\.12\. [^\n]*\n", s); assert m
s = s.replace(m.group(0), m.group(0) + "\n" + P1913 + "\n", 1)
SUB = "recorded in §19.12.\""; assert s.count(SUB) == 1
s = s.replace(SUB, "recorded in §19.12; version 1.3 the same day on the author's statements of 13:44 and 13:56, recorded in §19.13.\"")
KW = "  - standard of dependence\n"; assert s.count(KW) == 1
s = s.replace(KW, KW + "  - Revelation Last\n  - reapportionment of evidence\n")
for k in KEEP: assert k in s, k
assert "\n" not in E and "\n" not in P1913
h = hashlib.sha256(s.encode("utf-8")).hexdigest(); g = A.axn_glyph_from_hash(h); cl = A.axn_clusters_from_hash(h)
d.setdefault("reissue_history", []).append({"date": "2026-12-19", "from_version": "v1.2", "to_version": "v1.3", "hash_before_reissue": d["hash"], "axn_before_reissue": d["axn"],
    "title_before_reissue": d["title"],
    "reason": 'Lee Sharks, 2026-12-19: 13:44 "the evidentiary standard for revelation first is already more rigorous, symmetrically applied, and comprehensive than the field\'s standards"; 13:56 "revelation last is an actively maintained reapportionment of evidence and reading, not an accident of reception, and that is visible at every evidentiary join"; "a reapportionment of evidence, standing, reading, and inference"; 14:09 "yes adopted on 1758 and the hologram"',
    "changes": "16.7a(e) added: Revelation Last as an actively maintained reapportionment of evidence, standing, reading and inference, shown at the paper's own joins (Charles's filing at 1:12 against his design at 21:19–20, 16.6; Hebrews heard and the Apocalypse filed, 16.4a); 19.13. Every sentence quoted from v1.2 kept verbatim. Hash and AXN re-derived."})
prior = d["axn"]
d.update({"title": T2, "version": "v1.3", "hash": h, "axn_canonical": h, "emoji": g, "axn": A.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": A.axn_reading_from_clusters(cl), "full_text_chars": len(s), "date_modified": "2026-12-19"})
d["description"] = d["description"].rstrip() + (" Version 1.3 (the same day) states Revelation Last as an actively maintained reapportionment of evidence, standing, reading and inference, not an accident of reception, "
    "and shows the act at the paper's own joins: Charles's filing of the Philonic lampstand as inheritance where he credits an ordered join with design.")
if d.get("wiki_article"): d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.3 adds that the late placement of Revelation is actively maintained at each evidentiary join, and shows the act in Charles's commentary.")
if isinstance(d.get("keywords"), list) and "Revelation Last" not in d["keywords"]: d["keywords"].append("Revelation Last")
p.write_text(s, encoding="utf-8"); dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(s, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")) if not raw.startswith("{\n") else json.dumps(R, ensure_ascii=False, indent=1 if raw.startswith('{\n "') else 2) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
json.dump({prior: d["axn"]}, open(pathlib.Path(__file__).parent / "axn-moves-20261219-v13.json", "w"), ensure_ascii=False, indent=1)
print(n, prior, "->", d["axn"], "| chars", len(s))
