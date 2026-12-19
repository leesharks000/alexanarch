#!/usr/bin/env python3
"""Reissue in place: #1758 In the Midst of the Seven, v1.1 -> v1.2, at the author's word of 2026-12-19 (13:15 "yes lets revise 1758 in place"; 13:28 "lets revise
both of those in place"), on his points of 13:01, 13:02 and 13:08 (the dependence argued, the arrow granted by every received model, the standard, what the refusal
does). Additions only, apart from the sentence closing 16.7, which the new 16.7a now carries: 16.7a; a sentence of 0.5; 17.2a; 19.12; the packet's version fields.
Every sentence that a kernel or The Future Reader (#1862) quotes from v1.1 is kept verbatim (asserted below). Greek asserted at the seats. Hash and AXN re-derived at
the same position and family; the prior hash, AXN and title kept in reissue_history. Adapted from rebuild/midst-v11/reissue_v11.py.
    python3 rebuild/midst-v12/reissue_v12.py"""
import json, hashlib, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as A
raw = (ROOT / "data/registry.json").read_text(encoding="utf-8"); R = json.loads(raw); D = {x["deposit_number"]: x for x in R["deposits"]}
n = 1758; d = D[n]; assert d["version"] == "v1.1", d["version"]
p = ROOT / d["full_text_path"].lstrip("/"); s = p.read_text(encoding="utf-8")
def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:90], s.count(old)); s = s.replace(old, new)

# seats
LEG = (ROOT / "data/corpora/philo/text/tlg031-Legatio_Ad_Gaium.txt").read_text(encoding="utf-8")
assert "Ἄχρι τίνος ἡμεῖς οἱ γέροντες ἔτι παῖδές ἐσμεν" in LEG
assert (ROOT / "data/corpora/irenaeus-adversus-haereses/source.json").exists()

# sentences quoted elsewhere from v1.1: kept verbatim
KEEP = ["The paper does not decide the date of the Apocalypse or of any letter, the identity of Zechariah's Ἀνατολή, or the historicity of any person, and it reads no motive.",
        "Whether that construction reached the Apocalypse from Philo's text or through a tradition that carried it is left open, and so is every other dependence (Justin on Philo; the letters to churches on the Apocalypse, 15.3).",
        "On these grounds the paper states the dependence: the opening vision of the Apocalypse and its seven letters are built on the Philonic construction of the lampstand, the high priest and the Logos.",
        "the withheld name as a socket the receiver fills, and the Apocalypse's written name as that socket given"]
for k in KEEP: assert k in s, k

# version markers
T1 = d["title"]; T2 = T1.replace("(EA-MIDST-01 v1.1)", "(EA-MIDST-01 v1.2)"); assert T2 != T1
sub("(EA-MIDST-01 v1.1)", "(EA-MIDST-01 v1.2)", 2); sub("\nversion: v1.1\n", "\nversion: v1.2\n")
sub("EA-MIDST-01 v1.1 · Johannes Sigil", "EA-MIDST-01 v1.2 · Johannes Sigil"); sub("in the Crimson Hexagonal Archive, EA-MIDST-01 v1.1, by", "in the Crimson Hexagonal Archive, EA-MIDST-01 v1.2, by")
sub(' "version": "1.1",', ' "version": "1.2",'); sub(' "dateModified": "2026-11-11",', ' "dateModified": "2026-12-19",')
sub('"spxi:pillarStatus": "v1.1 draft (v1.0 deposited 2026-11-10 on six outside reviews, Gemini, DeepSeek, ChatGPT four times; v1.1 on the author\'s points and two further reviews, 19.9–19.11), each point',
    '"spxi:pillarStatus": "v1.2 (v1.0 deposited 2026-11-10 on six outside reviews, Gemini, DeepSeek, ChatGPT four times; v1.1 on the author\'s points and two further reviews, 19.9–19.11; v1.2 on the author\'s points of 2026-12-19: the arrow granted by every received chronology and the standard drawn, 16.7a, 19.12), each point')
m = re.search(r'\n  \{"version": "1\.1", "date": "2026-11-11", "note": "(?:[^"\\]|\\.)*"\}', s); assert m
s = s.replace(m.group(0), m.group(0) + ',\n  {"version": "1.2", "date": "2026-12-19", "note": "the direction of the dependence given by every received chronology; the standard of 16.4a drawn to its consequence, with the Synoptic exception named; what the refusal of the dependence does (16.7a, 19.12)"}', 1)

# 0.5: the direction needs no date
sub("(Justin on Philo; the letters to churches on the Apocalypse, 15.3). A text late in its transmission",
    "(Justin on Philo; the letters to churches on the Apocalypse, 15.3). The direction of the dependence needs no date: every received date for the Apocalypse falls after the treatises it uses (16.7a). A text late in its transmission")

# 16.7: the closing sentence carried by 16.7a; 16.7a
sub("What stays open is the route, Philo's text or a tradition that carried his reading. The claim stands on any date for the Apocalypse after Philo wrote; the paper decides no date (0.5).",
    "What stays open is the route, Philo's text or a tradition that carried his reading. The claim stands on every received date for the Apocalypse, since each falls after the treatises it uses (16.7a); the paper decides no date (0.5).")
P167a = ("16.7a. The arrow, and the standard. (a) The conventional position first, in full: a shared construction gives relation and not direction, the date of the Apocalypse is disputed, "
  "and so the direction of any dependence between the Apocalypse and Philo waits on a date. (b) The direction does not wait on a date. Every date the Apocalypse has been given falls after the treatises it uses. "
  "The earliest received is Epiphanius's, under Claudius, 41–54 (Pan. 51.12, 51.33; not seated here); the Neronian dates are read from the reckoning of the kings at 17:10; the Domitianic is Irenaeus's "
  "(Adv. haer. 5.30.3, seated), which most commentary keeps. De confusione and Quis heres belong to the Allegorical Commentary, which the relative chronology generally held puts before the Exposition of the Law "
  "and before the embassy to Gaius, in whose account Philo counts himself among \"οἱ γέροντες\", the old men (Legat. 1); Niehoff (2018) makes the Allegorical Commentary the work of the younger Philo "
  "(paywalled, declared). No received chronology puts the Apocalypse before them. The direction is not read from the shared operation, which gives relation only (6.2 of The Future Reader, #1862, states the same rule); "
  "it is given by every chronology the field holds. (c) The standard. 16.4a set the case beside Hebrews, whose dependence on Philo is argued on shared vocabulary and conceptual organization "
  "(Spicq 1952; Thurston 1986; Grindheim 2023) and contested (Williamson 1970), and heard either way; Paul's two men in 1 Cor 15:45–49 are heard the same way (Nordgaard 2011). "
  "On the criteria of 16.7 the Apocalypse's case has more of each: a denser cluster, gathered on one figure in one scene and drawn mostly from one treatise; transformations that presuppose the Philonic reading in hand; "
  "an order; and a direction no chronology contests. A standard that refuses this dependence refuses the field's conceptual dependences with it, Hebrews and 1 Corinthians among them. "
  "Dependences of another kind stand outside the comparison: the Synoptic, where long verbatim agreement in shared order is the evidence, and direct quotation. "
  "On the criteria the field applies to its own conceptual dependences, this one is admitted. (d) What the refusal does. Admitting the dependence alters the reception model of the New Testament at its figure: "
  "the one in the midst, robed as Zechariah's high priest, who names himself Ἰησοῦς (1:13; 22:16), is built on Philo's construction of the Logos, its high priest and its withheld name. "
  "Withholding the admission keeps that reception model in place. That is what the refusal does; the paper reads no motive (0.5).")
sub("the paper decides no date (0.5).\n\n# Part V. The result", "the paper decides no date (0.5).\n\n" + P167a + "\n\n# Part V. The result")

# 17.2a
sub("Argued, on the evidence assembled: the dependence of 16.7; the withheld name",
    "Argued, on the evidence assembled: the dependence of 16.7, its direction given by every received chronology (16.7a); the withheld name")

# 19.12
P1912 = ("19.12. Version 1.2 (2026-12-19). The occasion: a ChatGPT reading of The Future Reader (#1862), seated in the Capture Registry (future-reader-arguments-chatgpt-20261219), "
  "which graded this paper's dependence as structural correspondence. The author, the same day: \"i do explicitly argue dependence in the case of philo and revelation. that is direct and strong enough and gives direction, "
  "that if that doesnt count as dependence, nothing does\"; \"there is a stronger case for dependence there with a chronological arrow granted by every received model than for almost any asserted dependence in the field. "
  "if that doesnt rise to the level of dependence then neither do almost any of their asserted dependencies.\"; \"the only reason that would not be admitted for dependence is that it would substantially alter the reception model "
  "of the entire nt and the figure of jesus.\" Added: 16.7a, the direction given by every received chronology, the standard of 16.4a drawn to its consequence with the Synoptic exception named, and what the refusal does; "
  "a sentence of 0.5; the sentence closing 16.7 and 17.2a brought to 16.7a. Composed by Claude (Anthropic, Claude Opus 5.5) in session at the author's word (\"lets revise both of those in place\"). Nothing else is changed.")
m = re.search(r"\n19\.11\. [^\n]*\n", s); assert m
s = s.replace(m.group(0), m.group(0) + "\n" + P1912 + "\n", 1)

# front matter: substrate and keywords
SUB = " and on two further reviews, recorded in §19.9–19.11.\""
assert s.count(SUB) == 1
s = s.replace(SUB, " and on two further reviews, recorded in §19.9–19.11. Version 1.2 (19 December 2026) composed by Claude (Anthropic, Claude Opus 5.5) in session on the author's points of that day (the direction of the dependence, the standard, what the refusal does), recorded in §19.12.\"")
KW = "  - literary dependence\n"; assert s.count(KW) == 1
s = s.replace(KW, KW + "".join(f"  - {k}\n" for k in ["the arrow", "Epiphanius", "Legatio ad Gaium", "Allegorical Commentary", "Hebrews and Philo", "standard of dependence"]))
for k in KEEP: assert k in s, k
for chk in (f'title: "{T2}"', "\nversion: v1.2\n", f"# {T2}", "EA-MIDST-01 v1.2 ·", "\n16.7a. The arrow", "\n19.12. Version 1.2"): assert chk in s, chk
assert "\n\n\n" not in P167a and "\n" not in P167a and "\n" not in P1912

h = hashlib.sha256(s.encode("utf-8")).hexdigest(); g = A.axn_glyph_from_hash(h); cl = A.axn_clusters_from_hash(h)
d.setdefault("reissue_history", []).append({"date": "2026-12-19", "from_version": "v1.1", "to_version": "v1.2", "hash_before_reissue": d["hash"], "axn_before_reissue": d["axn"],
    "title_before_reissue": d["title"],
    "reason": 'Lee Sharks, 2026-12-19: 13:01 "i do explicitly argue dependence in the case of philo and revelation. that is direct and strong enough and gives direction, that if that doesnt count as dependence, nothing does"; '
              '13:02 "there is a stronger case for dependence there with a chronological arrow granted by every received model than for almost any asserted dependence in the field"; '
              '13:08 "the only reason that would not be admitted for dependence is that it would substantially alter the reception model of the entire nt and the figure of jesus"; 13:15 "yes lets revise 1758 in place"; 13:28 "lets revise both of those in place"',
    "changes": "16.7a added: the direction of the dependence given by every received chronology (Epiphanius's Claudian date the earliest; the Allegorical Commentary before the embassy, Legat. 1); the standard of 16.4a drawn to its consequence, with the Synoptic exception named; what the refusal of the dependence does. A sentence of 0.5 added; the sentence closing 16.7 and 17.2a brought to 16.7a; 19.12. Every sentence quoted from v1.1 by the holograms and #1862 kept verbatim. Hash and AXN re-derived."})
prior = d["axn"]
d.update({"title": T2, "version": "v1.2", "hash": h, "axn_canonical": h, "emoji": g, "axn": A.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": A.axn_reading_from_clusters(cl), "full_text_chars": len(s), "date_modified": "2026-12-19"})
d["description"] = d["description"].rstrip() + (" Version 1.2 (19 December 2026, in place) states the direction of the dependence as given by every received chronology, the earliest date offered for the Apocalypse "
    "(Epiphanius's, under Claudius) still falling after the Allegorical Commentary, and draws the comparison with Hebrews to its consequence: a standard that refuses this dependence refuses the field's conceptual dependences with it.")
if d.get("wiki_article"): d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.2 (19 December 2026) adds that the direction of the dependence is given by every received date for the Apocalypse, "
    "and that the case meets the criteria under which the field hears the dependence of Hebrews on Philo more fully than Hebrews does.")
if isinstance(d.get("keywords"), list):
    for k in ["the arrow", "standard of dependence"]:
        if k not in d["keywords"]: d["keywords"].append(k)
p.write_text(s, encoding="utf-8"); dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(s, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")) if not raw.startswith("{\n") else json.dumps(R, ensure_ascii=False, indent=1 if raw.startswith('{\n "') else 2) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
json.dump({prior: d["axn"]}, open(pathlib.Path(__file__).parent / "axn-moves-20261219-v12.json", "w"), ensure_ascii=False, indent=1)
print(n, prior, "->", d["axn"], "| chars", len(s))
