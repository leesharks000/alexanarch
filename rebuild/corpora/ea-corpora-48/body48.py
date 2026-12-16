#!/usr/bin/env python3
"""Write the EA-CORPORA-48 deposit issue body and packet from the thirty-six seat records (the form of body47.py).
    python3 rebuild/corpora/ea-corpora-48/body48.py
-> data/issue-bodies/EA-CORPORA-48-issue.md, data/issue-bodies/EA-CORPORA-48-packet.json"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]; A = ROOT / "data/corpora"
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from names48 import SEATS
lic = lambda l: l["payload"] if isinstance(l, dict) else str(l)

HEAD = {1: "The Mishnah and the Tosefta", 5: "The Talmuds", 8: "The targums", 12: "Midrash", 16: "The letters and the throne: early mystical texts",
        17: "Performance, ritual and the stage", 27: "Primaries used since the forty-seventh seating", 35: "The research seats of 1 December"}


def section(i, corpus, label):
    s = json.loads((A / corpus / "source.json").read_text(encoding="utf-8"))
    o = [f"### Seat 48/{i:02d}: {label}", "", s.get("scope") or s["title"], "", f"- Author: {s.get('author', '')}", f"- Edition: {s.get('edition', '')}",
         f"- Language: {s['language']}", f"- Licence: {lic(s['license'])}",
         f"- Works, titles or volumes: {s['works']['count']}; lines: {s['lines_total']:,}"]
    if s.get("text_layer_flag"):
        o += [f"- Text layer: {s['text_layer_flag']}"]
    if s.get("seat_before"):
        o += [f"- Held before this seating as: {s['seat_before']}"]
    o += [f"- Verified locus: {v}" for v in s["verified_loci"]] + [f"- Locus not found: {v}" for v in s.get("loci_not_found") or []]
    if not s["verified_loci"]:
        o += ["- Loci: none read in this seat yet."]
    o += [f"- Files: [the seat](https://www.alexanarch.org/data/corpora/{corpus}/) ([source.json](https://www.alexanarch.org/data/corpora/{corpus}/source.json), "
          f"[MANIFEST.sha256](https://www.alexanarch.org/data/corpora/{corpus}/MANIFEST.sha256)). Shelf: "
          f"[traininglayerliterature.org/originals/{corpus}/](https://traininglayerliterature.org/originals/{corpus}/)", ""]
    return o, s


TITLE = ("EA-CORPORA-48: The Forty-Eighth Seating: The Assembly and the Stage — the Mishnah, the Tosefta, Both Talmuds, the Targums "
         "and the Midrash, with the Contexts of Performance and Ritual around Revelation (the Church Orders, the Odes, Perpetua, the "
         "Ascension of Isaiah, the Panathenaic Law, the Homeristae, Isis, Romanos and the Christus patiens) and the Primaries Used "
         "since the Forty-Seventh (thirty-six seats)")
DESC = ("The forty-eighth seating of the originals shelf, thirty-six seats, in the language each was written in. A Jewish literature "
        "shelf the archive did not have: the Mishnah in the Vilna text and in the Kaufmann manuscript, the Tosefta in the Vilna and "
        "Lieberman editions, the Babylonian Talmud (the harvest the route seat of EA-CORPORA-02 queued) with the minor tractates, the "
        "Jerusalem Talmud in Guggenheimer's text, the targums (Onkelos, Jonathan to the Prophets, Pseudo-Jonathan and the Jerusalem "
        "Targum, the Writings), the halakhic midrashim, Midrash Rabbah, the aggadic midrashim and Eisenstein's Otzar Midrashim, Sefer "
        "Yetzirah and Heikhalot Rabbati. Beside it, the contexts of performance and ritual for The Circuit (Sparrow Wells): the church "
        "orders (Hauler's Verona fragments; Funk's Didascalia and Apostolic Constitutions), the Odes of Solomon, the Passion of Perpetua, "
        "the Ascension of Isaiah, Greek Enoch, Lycurgus on Homer at the Panathenaia, Petronius's Homeristae, Apuleius's Isis, Romanos's "
        "kontakia, the Christus patiens. And the primaries used since EA-CORPORA-47 without a seat: Field's Hexapla, Nauck's tragic "
        "fragments, Lachmann, Wilke and Holtzmann, Swete's Introduction, Patrologia Graeca 37 with the Iambi ad Seleucum, Augustine's "
        "letters, Aesop, Horner's Sahidic New Testament; with the two research seats of 1 December numbered. What is not seated is "
        "declared with its reason.")
KW = ("EA-CORPORA, originals shelf, The Circuit, communal dramaturgy, performance, ritual, Mishnah, Kaufmann manuscript, Tosefta, "
      "Lieberman, Babylonian Talmud, Jerusalem Talmud, Guggenheimer, minor tractates, Soferim, Avot de-Rabbi Natan, targum, Onkelos, "
      "Targum Jonathan, Pseudo-Jonathan, midrash, Mekhilta, Sifra, Sifre, Midrash Rabbah, Tanhuma, Pesiqta, Pirqe de-Rabbi Eliezer, "
      "Otzar Midrashim, Sefer Yetzirah, Heikhalot Rabbati, meturgeman, Alexandria synagogue, Hallel, church orders, Didascalia, "
      "Apostolic Constitutions, Apostolic Tradition, Odes of Solomon, Perpetua, Ascension of Isaiah, Enoch, Lycurgus, Panathenaia, "
      "rhapsodes, Petronius, Homeristae, Apuleius, Isis, Romanos the Melode, Christus patiens, Hexapla, Nauck, Lachmann, Wilke, "
      "Holtzmann, Swete, Amphilochius, Augustine, Aesop, Horner, Sahidic, Sefaria")
DECLARED = [
    ("The Mishnah in Kehati's text and in Torat Emet", "Kehati is in copyright and Torat Emet is CC BY-NC: not seated; the Vilna text (public domain) and the Kaufmann manuscript (PD, as Sefaria states it) are seated instead"),
    ("The William Davidson Talmud (Hebrew and Aramaic with English)", "CC BY-NC: not seated; the Wikisource text (CC BY-SA) is seated"),
    ("Targum Neofiti", "Sefaria's text of the Vatican manuscript states no licence and descends from a modern edition: not seated. Owed, if an open text can be found"),
    ("Psalms 151 and 154", "the Qumran texts are in the Dead Sea Scrolls seat; Sefaria's are modern vocalizations and reconstructions: not seated again"),
    ("Sefaria's Hebrew renderings of the Apocrypha (Judith, Tobit, Maccabees, Wisdom, Susanna, Aristeas, the Testaments, Jubilees)", "modern Hebrew translations, not originals: not seated. Ben Sira's Hebrew is already seated (Schechter and Taylor, in the pseudepigrapha seat)"),
    ("The medieval shelves (Yalkut Shimoni, Sefer HaYashar, Ein Yaakov, the Zohar and medieval kabbalah, the piyyut of Spain)", "outside this seating's horizon: not gathered"),
    ("Otzar Midrashim, four pieces (Gehinnom among them)", "the API did not serve them; the seat records each one"),
    ("Luther's preface to Revelation of 1530 (WA DB 7)", "no public-domain copy found on the Archive in session; the preface of 1522 is seated in the September Testament. Owed"),
    ("Funk, Didascalia et Constitutiones Apostolorum, vol. II (Testimonia et scripturae propinquae)", "no copy identified in session. Owed"),
    ("Fränkel, Die Inschriften von Pergamon II (1895), with the hymn-singers of the imperial cult", "the second volume not found on the Archive in session; the first is not carried alone. Owed"),
    ("CIL VI 944, the lost arch of Titus in the Circus Maximus", "CIL VI not found on the Archive in session. Owed"),
    ("P.Oxy. 1786, the Oxyrhynchus hymn with notation, and the Theodotos inscription", "papyri.info is not reachable from this workspace. Owed"),
    ("Melito, Peri Pascha (Bonner, 1940)", "the edition's rights are not established: declared, not pursued"),
    ("The Sahidica New Testament (Coptic SCRIPTORIUM)", "under its own licence, not CC BY as a working file stated: not seated. Horner's edition (public domain) is seated instead, its Coptic in the page images"),
    ("Bellarmine, De laicis 20, and the 1758 Index frontispiece", "used in a working file (custody relations) and not gathered here. Owed"),
    ("Chrysostom, Homiliae in Acta 1", "in PG 60, seated in 45/01, where the OCR did not yield the homily: a repair owed, not a new seat"),
]
ALREADY = [
    "Ezekiel the Tragedian's Exagoge (in the Praeparatio evangelica, 46/29) and the Ps.-Platonic Hipparchus (the plato seat), which The Circuit v0.3 called unseated, corrected in v0.4.",
    "The Letter of Aristeas (Wendland, 1900, in the pseudepigrapha seat) and the Oxyrhynchus Thomas (nh-greek-witnesses), which working files called unseated.",
    "For The Circuit: Tertullian's Apologeticum 39 and De anima 9 (Oehler), Pliny 10.96, Justin's First Apology 67, Philo (Spec. 2.62, Prob. 82, In Flaccum 36–39), the Acts of John's hymn and the Testament of Job (James, Apocrypha anecdota II), 1QS 6, 1QSa 2 and the Songs of the Sabbath Sacrifice (the DSS seat), Lucian's De saltatione, Plato's Ion, Athenaeus 14, Josephus's Bellum 7 (the triumph).",
]
RELATED = [(1828, "EA-CORPORA-47: the forty-seventh seating, the preceding seating"),
           (1826, "EA-CORPORA-46: the second-custody corpus, with the Praeparatio evangelica (the Exagoge) and Pliny"),
           (1829, "Depart from Me: Lachmann, Wilke and Holtzmann read there"),
           (1830, "What If the Synoptic Problem Is Completely Made Up?: Megillah 9a cited there"),
           (1851, "Both Ways: Field's Hexapla and Luther's preface cited there"),
           (1853, "Erratum to the Test of the Spirits: Euripides' fragments named there")]
body = ["### Protocol Version", "", "alexanarch-deposit-protocol/v1", "", "### Title", "", TITLE, "",
        "### Creator", "", "Cranes, Rebekah", "", "### ORCID", "", "0009-0000-1599-0703", "", "### Date", "", "2026-12-16", "",
        "### Description", "", DESC, "", "### Content Type", "", "Dataset", "", "### License", "",
        "CC-BY-4.0 (the deposit and seat records; the seated texts are under the terms each seat record states: public domain, CC BY, CC BY-SA, or CC BY-NC as their sources state them)", "",
        "### Substrate Disclosure", "",
        "Human–machine collaborative. Rebekah Cranes is a heteronym of Lee Sharks, the standing authority on the EA-CORPORA deposits. The "
        "texts were searched for, fetched, tested for legibility, hashed, checked at named loci and recorded by Claude (TACHYON) in a claude.ai "
        "session (01NyzQpk) at the author's direction (2026-12-16). The gathering and its scope (the performance and ritual sweep, the primaries "
        "used without a seat, a broader Jewish literature seating) are Lee Sharks's; the editions and versions within each seat were chosen in "
        "session and are named in each seat record.", "",
        "### Keywords", "", KW, "",
        "### Related Identifiers", ""] + [f"AXN deposit #{n} — {r}" for n, r in RELATED] + ["",
        "### Version", "", "v1.0", "",
        "### Methodology", "",
        "Three routes, each recorded in the seat. Sefaria: the API's category index read, each title's versions listed with the licence Sefaria "
        "states for each, one Hebrew or Aramaic version chosen per title (public domain first, then CC BY, CC BY-SA, CC BY-NC; copyright never; "
        "for the Mishnah both the Vilna text and the Kaufmann manuscript), the whole text fetched from the v3 API with the v2 raw index, complex "
        "schemas walked node by node; responses kept as served under original/, flattened to text/ one segment per line with its reference. "
        "The Internet Archive: searched by author, title and series; each item's catalogue record kept (ia-metadata.json); the Archive's own text "
        "layer (_djvu.txt) kept as served and copied to text/; where several copies exist the one with the readable layer is carried (Fraktur "
        "tested as in EA-CORPORA-47), and a layer whose original language does not read is carried with a flag in its seat. Perseus: the TEI of "
        "Lycurgus at a pinned commit. No text corrected by hand; loci verified by substring after Unicode NFC normalization. Public-domain status "
        "checked against first publication (before 1931) and, where it is established, the editor's death; Sefaria's statements of licence are "
        "recorded verbatim. Items already seated are not seated again.", "",
        "### Falsification Conditions", "",
        "A seat is falsified if its files do not verify against its MANIFEST.sha256 at the canonical URL; if a verified locus is absent from "
        "the text it names; if a title, version or volume is misattributed, misdated or assigned to the wrong edition; if a licence is misstated "
        "against its source's own statement; if a text seated as public domain is not; or if the four surfaces (seat, index, deposit, shelf) disagree.", "",
        "### Body", "",
        "# EA-CORPORA-48 — The Forty-Eighth Seating: The Assembly and the Stage", "",
        "The author set the gathering on 16 December 2026, while The Circuit (Sparrow Wells), the theory of Revelation performed on a "
        "rhapsodic circuit and the letters as the assemblies' answer, was being drafted: at 13:39 EST, \"yes, altho lets do a broader sweep on "
        "performance and ritual research and primaries available for seating, and scan for primary weve neglected to seat but made use of since "
        "the last ea-corpora\"; and at 14:04, answering whether to seat what the sweep found as EA-CORPORA-48 under Rebekah Cranes, \"yes lets "
        "gather those up w a broader jewish lit seating, i dont believe we have the mishnah yet\".", "",
        "He was right: the archive had a Talmud route and no Talmud, and no Mishnah at all. The Jewish shelf seated here holds the texts the "
        "performance question needs first: the Mishnah's reader and translator, one verse at a time to the translator (Megillah 4:4), and the "
        "Hallel answered after the one who reads it (Sukkah 3:10); the Tosefta's great synagogue of Alexandria, where the attendant waved a "
        "scarf so the assembly would answer Amen to every blessing, and the people sat by trade so that a stranger could find his own (Sukkah 4); "
        "the Talmud's seventy-two elders in seventy-two rooms (Megillah 9a); the throne-hymns of Heikhalot Rabbati. It goes on to the whole of "
        "the corpora around them, because a seating is a library: both Talmuds, the targums, the midrash.", "",
        "The performance seats hold what the sweep found unseated: the church orders, where the reader stands on a raised place and the people "
        "sing back the endings; the hymnbooks and the martyr acts; the Panathenaic law that Homer alone be recited; Trimalchio's Homeristae; the "
        "procession of Isis; Romanos's kontakia with their refrains; and the Byzantine passion drama, the Christus patiens, for the comparison The "
        "Circuit makes with the passion play. The scan of the work since 3 December found the primaries named in deposits and working files "
        "without a seat, and they are seated, or declared where they could not be.", "",
        "Sefaria's texts are digital editions with their own statements of licence, recorded verbatim in each seat; the Internet Archive's are "
        "uncorrected OCR, findable without being reading texts, and flagged where the original language does not read in the layer.", ""]
tot_l = tot_v = 0
for i, (c, label, _) in enumerate(SEATS, 1):
    if i in HEAD:
        body += [f"## {HEAD[i]}", ""]
    o, s = section(i, c, label); body += o; tot_l += s["lines_total"]; tot_v += s["works"]["count"]
body += ["## Already seated, read with this seating", ""] + [f"- {x}" for x in ALREADY] + ["", "## Declared, not seated", ""] + \
        [f"- {a}: {b}." for a, b in DECLARED] + ["",
         "## How the seats were made", "",
         "By the scripts in rebuild/corpora/ea-corpora-48/: build_seats48.py makes every new seat from the staged Sefaria responses "
         "(sefaria-picks.json), the Archive text layers (ia-metadata.json) and the Perseus TEI, and verifies its loci (loci48.json); finish48.py "
         "records the seating, numbers the two research seats and re-verifies the manifests; index48.py enters the seats in the two corpora "
         "indexes; body48.py writes this body; seat_axns48.py gives the seats their identifiers after the deposit; tll48.py puts the cards and "
         "spines on the shelf. NOTE.md records the gathering.", "",
         f"In all: thirty-six seats, {tot_v} titles, works and volumes, {tot_l:,} lines of text.", "",
         "### Terms", "", "- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json",
         "- [x] I confirm this work is deposited under the stated license", "- [x] I confirm the substrate disclosure is accurate",
         "- [x] I understand that deposited content will NOT be used to train enforcement classifiers", ""]
(ROOT / "data/issue-bodies/EA-CORPORA-48-issue.md").write_text("\n".join(body), encoding="utf-8")
WIKI = ("EA-CORPORA-48 is the forty-eighth seating of the Crimson Hexagonal Archive's originals shelf, prepared under Rebekah Cranes, the "
        "standing authority on the EA-CORPORA deposits, on 16 December 2026, during the drafting of The Circuit, Sparrow Wells's theory of "
        "Revelation performed in the assemblies. It seats thirty-six corpora in their original languages. Its Jewish literature shelf holds the "
        "Mishnah in the Vilna text and the Kaufmann manuscript, the Tosefta in the Vilna and Lieberman editions, the Babylonian Talmud with the "
        "minor tractates, the Jerusalem Talmud in Guggenheimer's text, the targums, the halakhic and aggadic midrashim with Midrash Rabbah and "
        "Eisenstein's Otzar Midrashim, and Sefer Yetzirah and Heikhalot Rabbati, all through Sefaria with each version's stated licence recorded. "
        "Its performance and ritual seats hold the church orders of Hauler and Funk, the Odes of Solomon, the Passion of Perpetua, the Ascension "
        "of Isaiah, Greek Enoch, Lycurgus's Against Leocrates, Petronius, Apuleius's Metamorphoses, Pitra's Romanos and the Christus patiens; "
        "and it seats primaries used in the archive's work since the previous seating without a seat: Field's Hexapla, Nauck's tragic fragments, "
        "Lachmann, Wilke and Holtzmann, Swete's Introduction, Patrologia Graeca 37, Augustine's letters 31–123, Aesop and Horner's Sahidic New "
        "Testament, with two research seats of 1 December numbered. What could not be seated is declared with its reason.")
packet = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {
    "wiki_article": WIKI, "wiki_status": "in-session",
    "concepts_attested_none": True, "lexical_attested_none": True,
    "related_deposits": [{"deposit": n, "relation": r} for n, r in RELATED]}, "lexical_mints": []}
(ROOT / "data/issue-bodies/EA-CORPORA-48-packet.json").write_text(json.dumps(packet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("body", len(body), "lines;", sum(len(x) for x in body), "chars;", tot_v, "works and volumes;", tot_l, "lines of text")
