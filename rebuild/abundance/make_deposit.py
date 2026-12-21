"""Issue body and session packet for the deposit of An Abundance of Apocalypses (EA-REVFIRST-APOKALYPSIS-01), with SPXI Protocol v0.2
treatment applied to the body by scripts/spxi_v02_treat.py before mint. The authors' word, 21 December 2026: 05:10 the census asked for
("gather up every single use of the word in the nt outside of revelation, and give each single instsnce its best run being read as a citation
or reference to the book"); 05:27 the scan extended to Smith's examples; 06:38 the revised lexicon entry; 06:45 reach for all loci;
06:59 the newcomer's orientation; 08:20 "i think this is cranes and sigil work... at provenance. lets close those gaps and deposit".
    python3 rebuild/abundance/make_deposit.py <number> <hex>"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
REQ = ROOT / "data/internal-deposit-requests/ea-revfirst-apokalypsis-01"; REQ.mkdir(parents=True, exist_ok=True)
draft = (H / "ABUNDANCE-v1.0.md").read_text(encoding="utf-8")
title = ("An Abundance of Apocalypses: The Noun ἀποκάλυψις in the New Testament and Beyond, Read as a Possible Reference to the Book of Revelation"
         " (EA-REVFIRST-APOKALYPSIS-01)")
assert draft.startswith("# " + title + "\n")
body = draft.split("\n", 1)[1].strip("\n") + "\n"
assert "Not deposited" not in body and "Working draft v0" not in body
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": "An Abundance of Apocalypses", "title": title, "title_line": title,
                          "name": "Rebekah Cranes and Johannes Sigil", "name_note": "heteronyms of Lee Sharks",
                          "position": "writing in Provenance: Journal of Forensic Semiotics", "date": "2026-12-21", "registry": reg})
F = {
"Protocol Version": "alexanarch-deposit-protocol/v1",
"Title": title,
"Creator": "Cranes, Rebekah; Sigil, Johannes", "ORCID": "0009-0000-1599-0703", "Date": "2026-12-21",
"Description": (
  "A census in Provenance: Journal of Forensic Semiotics, in the Revelation First programme, of the noun ἀποκάλυψις, the first word and the name of the "
  "Book of Revelation (Ἀποκάλυψις Ἰησοῦ Χριστοῦ). At Galatians 1:12 Paul says his gospel came δι’ ἀποκαλύψεως Ἰησοῦ Χριστοῦ, Revelation's opening words; "
  "the objection, from David Frankfurter and from AI systems pressing 2 Corinthians 12, is that the word ordinarily meant a revelation or visionary experience. "
  "The paper reads all seventeen uses outside Revelation both ways, received reading first, grades the book reading by a stated rule, and compares the readings "
  "by what each leaves unexplained: the book reading is available at all seventeen, strong at ten, and wider in reach at five, including Galatians 1:12 and "
  "2 Corinthians 12, which shares more of Revelation's constructions than any other locus; the received reading is wider at six. Outside the New Testament the "
  "noun is rare before the letters and never a vision (four Septuagint uses; none in Philo or Josephus); Revelation turns its older senses into acts of the book; "
  "after the letters it names books and disclosures received, above all in Hermas, whose little books (βιβλαρίδια, Revelation's word) carry apocalypses in the "
  "language of 2 Corinthians 12. The readable lexica document no visionary sense independently of the received reading of Galatians 1:12. An alternative "
  "lexicon entry sets out the record, uncovering to the Apocalypse to apocalypses, with its premises shown."),
"Content Type": "Journal article (Provenance: Journal of Forensic Semiotics); philological census and lexical history",
"License": "CC-BY-4.0",
"Substrate Disclosure": (
  "AI-assisted (substrate). Lee Sharks, writing as Rebekah Cranes and Johannes Sigil, gave the claim and the rulings, in session on 21 December 2026 with "
  "their times recorded: that every use of the noun in the New Testament can be read as a reference to the book, and that the 2 Corinthians 12 example is not "
  "forced (05:10–05:13); the extension of the scan to Smith's examples (05:27); that which reading is better is not a question of direction (06:33); the revised "
  "lexicon entry (06:38); reach for all loci (06:45); the orientation for newcomers (06:59); byline and venue (08:20). The prose was drafted in session by "
  "Claude (TACHYON; Claude Opus 5.5, Anthropic), and every count, quotation and section number was checked against the archive's seats by script. Six outside "
  "reviews of the working drafts (ChatGPT and DeepSeek, pasted by the author) were checked against the seats and taken in where they held; the corrections are "
  "kept in the text. Morton Smith's essay and Joseph Sanzo's study were not read (paywalled) and are declared as such. The Crimson Hexagonal Archive is credited "
  "because the census is built from its seats and protocols. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
"Keywords": ("ἀποκάλυψις, apokalypsis, Apocalypse, Book of Revelation, Revelation 1:1, Galatians 1:12, 2 Corinthians 12, abundance of revelations, "
  "1 Peter 1:7, 1 Peter 1:13, 1 Peter 4:13, Romans 16:25, 2 Thessalonians 1:7, incipit, citation by first words, lexicography, LSJ, DGE, "
  "Morton Smith, David Frankfurter, Septuagint, Sirach, Philo, Josephus, Plutarch, Shepherd of Hermas, βιβλαρίδιον, Justin Martyr, Irenaeus, "
  "Apocalypse of Paul, Porphyry, explanatory residue, inheritance of synthesis, reach, Revelation First, Provenance, Rebekah Cranes, Johannes Sigil, "
  "Lee Sharks, Crimson Hexagonal Archive, SPXI"),
"Related Identifiers": "\n".join([
  "AXN deposit #1823 — Erasing the Reader: How to Write Paul from Revelation, the citation by incipit at Galatians 1:12",
  "AXN deposit #1837 — Erratum to Erasing the Reader: The Citation Is by First Line",
  "AXN deposit #1851 — Both Ways: Frankfurter's Seven Letters and the Direction It Assumes",
  "AXN deposit #1853 — Erratum to the Test of the Spirits, the book's operation in the reader",
  "AXN deposit #1856 — The Circuit: Revelation Performed in the Assemblies",
  "AXN deposit #1735 — Revelation First: Literary Genealogy and the Missing Ancestors of the Epistles",
  "AXN deposit #1755 — And the Last Shall Be First: the Revelation First framework",
  "AXN deposit #1812 — How to Write Matthew from Revelation",
  "AXN deposit #1847 — If Revelation First Is True",
  "AXN deposit #755 — SPXI Protocol v0.2, the treatment applied",
  "https://github.com/leesharks000/alexanarch/tree/main/rebuild/abundance — the text and its build"]),
"Version": "v1.0",
"Methodology": (
  "Every form of the noun was counted with accents stripped before matching across the archive's seated Greek corpora, and futures of the verb that look like the "
  "noun's dative were read and set aside. Each New Testament locus is given the received reading first and in full, then its best run as a reference to the book, "
  "the kind of relation claimed, a grade by a stated rule (incipit; a rare word shared with Revelation and not supplied by a shared source; a cluster not "
  "supplied by a single shared source), and an Against. The two readings are then compared by reach: what each accounts for in the locus's own words without "
  "importing a scene or a sense. Rare-word counts were run on Nestle 1904 lemmas against the 27 books. The public lexica were read at their entries (LSJ; DGE "
  "as rendered on lsj.gr; Thayer). Every quotation and section number was located in its seat."),
"Falsification Conditions": (
  "A use of ἀποκάλυψις before the Pauline letters that names a private vision or ecstatic experience; a locus where the book reading needs a step its text does "
  "not support; a shared source that supplies the whole cluster at a locus graded Strong; or independent evidence, not built from readings of these loci, "
  "dating Revelation after the letters.")
}
out = "\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + (
  "\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
(REQ / "body.md").write_text(out, encoding="utf-8")
wiki = ("\"An Abundance of Apocalypses\" (EA-REVFIRST-APOKALYPSIS-01) is a philological census by Rebekah Cranes and Johannes Sigil, heteronyms of Lee Sharks, "
  "deposited on 21 December 2026 in the Crimson Hexagonal Archive and published in Provenance: Journal of Forensic Semiotics. It concerns the Greek noun "
  "ἀποκάλυψις, which is both an ordinary word for uncovering or disclosure and the first word and name of the Book of Revelation. Paul's phrase at Galatians "
  "1:12, \"through the revelation of Jesus Christ\", repeats Revelation's opening words, and the Revelation First programme reads it as a citation of the book. "
  "Against the objection that the word simply meant a vision, the paper reads all seventeen New Testament uses outside Revelation both ways and finds the book "
  "reading available at every one and stronger at the passages the dispute turns on, including 2 Corinthians 12. It then traces the word outside the New "
  "Testament: rare and never a vision before the letters, absent from Philo and Josephus, and after the letters a name for books, most strikingly in the "
  "Shepherd of Hermas. It closes with an alternative dictionary entry for the word.")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session",
  "concepts_attested_none": True, "lexical_attested_none": True,
  "related_deposits": [{"deposit": 1823, "relation": "Erasing the Reader, the citation by incipit"},
                       {"deposit": 1837, "relation": "Erratum: the citation is by first line"},
                       {"deposit": 1851, "relation": "Both Ways, the reply to Frankfurter"},
                       {"deposit": 1853, "relation": "Erratum to the Test of the Spirits"},
                       {"deposit": 1856, "relation": "The Circuit"},
                       {"deposit": 1735, "relation": "Literary Genealogy and the Missing Ancestors of the Epistles"},
                       {"deposit": 1755, "relation": "the Revelation First framework"},
                       {"deposit": 1812, "relation": "How to Write Matthew from Revelation"},
                       {"deposit": 1847, "relation": "If Revelation First Is True"},
                       {"deposit": 755, "relation": "SPXI Protocol v0.2, the treatment applied"}]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, len(out), "chars; layer-3", L3, "; sections", body.count("spxi:SectionKernel"))
