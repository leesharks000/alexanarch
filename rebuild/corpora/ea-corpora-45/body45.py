#!/usr/bin/env python3
"""Write the EA-CORPORA-45 deposit issue body and packet from the sixty-one seat records (the form of body44.py).
    python3 rebuild/corpora/ea-corpora-45/body45.py
-> data/issue-bodies/EA-CORPORA-45-issue.md, data/issue-bodies/EA-CORPORA-45-packet.json"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]; A = ROOT / "data/corpora"
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from names45 import SEATS
lic = lambda l: l["payload"] if isinstance(l, dict) else str(l)

GROUPS = [(1, 11, "The Greek fathers and the Byzantines"), (3, 8, None), (12, 20, "The Latin middle ages"),
          (21, 29, "The Reformation and after"), (30, 37, "The German nineteenth century, on Galatians"),
          (38, 49, "The English nineteenth century, and Galatians to 1903"), (50, 61, "To 1930, and the other letters")]
HEAD = {1: "The Greek fathers and the Byzantines; the Latin fathers", 12: "The Latin middle ages", 21: "The Reformation and after",
        30: "The German nineteenth century, on Galatians", 38: "The English nineteenth century, and Galatians to 1903",
        50: "To 1930, and the other letters"}


def section(i, corpus, label):
    s = json.loads((A / corpus / "source.json").read_text(encoding="utf-8"))
    o = [f"### Seat 45/{i:02d}: {label}", "", s["title"], "", f"- Author: {s['author']}", f"- Edition: {s['edition']}",
         f"- Language: {s['language']}", f"- Licence: {lic(s['license'])}",
         f"- Volumes: {s['works']['count']}; lines: {s['lines_total']:,}"]
    o += [f"- Verified locus: {v}" for v in s["verified_loci"]] + [f"- Locus not found: {v}" for v in s.get("loci_not_found") or []]
    if s.get("pinned_originals"):
        o += [f"- Pinned, not carried: {s['pinned_originals']['note']}"]
    o += [f"- Files: [the seat](https://www.alexanarch.org/data/corpora/{corpus}/) ([source.json](https://www.alexanarch.org/data/corpora/{corpus}/source.json), "
          f"[MANIFEST.sha256](https://www.alexanarch.org/data/corpora/{corpus}/MANIFEST.sha256)). Shelf: "
          f"[traininglayerliterature.org/originals/{corpus}/](https://traininglayerliterature.org/originals/{corpus}/)", ""]
    return o, s


TITLE = ("EA-CORPORA-45: The Forty-Fifth Seating: The Epistolary Reception and Commentary Corpus — the Pauline and Catholic "
         "Letters in Commentary, from Chrysostom and the Latin Fathers through the Middle Ages, the Reformation and the Nineteenth "
         "Century to the International Critical Commentary (sixty-one seats)")
DESC = ("The forty-fifth seating of the originals shelf, sixty-one seats and 110 volumes: commentary on the Pauline and catholic letters "
        "in the language each was written in, gathered for the reading of Gal 1:12 in Erasing the Reader and for the letters the Revelation "
        "First notebook opens after it. The Greek fathers and the Byzantines (Chrysostom, Theodoret, the commentaries under Oecumenius' "
        "name, Theophylact, Cramer's catenae); the Latin fathers (Victorinus, Ambrosiaster, Jerome, Pelagius, Augustine, Theodore of "
        "Mopsuestia in Latin); the Latin middle ages (Bede, Sedulius Scottus, Hrabanus, the Glossa ordinaria, Haymo, Lanfranc, Bruno, "
        "Hervaeus, Lombard); Luther on Galatians (1519 and 1535), Calvin, Beza's New Testament of 1588, Estius, Grotius, a Lapide and Bengel; "
        "the German commentaries on Galatians from Winer (1828) to Sieffert (1899); the English from Ellicott, Lightfoot, Eadie, Jowett and "
        "Alford to Burton's ICC (1920); and the other letters in Westcott, Mayor, Hort, Godet, Tholuck, Huther, B. Weiss, Zahn and the ICC. "
        "What is not seated is declared with its reason.")
KW = ("EA-CORPORA, originals shelf, Pauline letters, catholic letters, Galatians, Gal 1:12, commentary, reception history, patristic "
      "exegesis, Chrysostom, Theodoret, Oecumenius, Theophylact, catena, Cramer, Marius Victorinus, Ambrosiaster, Jerome, Pelagius, "
      "Augustine, Theodore of Mopsuestia, Bede, Glossa ordinaria, Peter Lombard, Luther, Calvin, Beza, Grotius, Bengel, Winer, Meyer, "
      "Lightfoot, Ellicott, Burton, International Critical Commentary, Revelation First, Erasing the Reader")
DECLARED = [
    ("Commentary after 1930", "in copyright and behind paywalls: declared, not pursued. The one open item found in session is an intermediate Greek reader on Galatians under CC BY-NC-SA, which is not a commentary"),
    ("J. E. Frame, Thessalonians (ICC, 1912)", "public domain in the United States, the author not seventy years dead: pinned by address, size and SHA-256 in seat 45/54, not carried"),
    ("Translations of works whose originals are seated or owed: Meyer on Galatians in English (1873), Olshausen, Delitzsch and Lünemann in English, Luther and Calvin in English", "not seated, under the rule of 2026-10-18, original language where available always. Meyer's German first edition is seat 45/34"),
    ("The CSEL editions of Victorinus (83), Ambrosiaster (81) and Augustine (84); Locher's Victorinus (Teubner, 1972); Staab, Pauluskommentare aus der griechischen Kirche (1933); Betz, Martyn and Longenecker on Galatians", "in copyright: declared, not pursued. Migne and Swete stand for the fathers here"),
    ("John of Damascus on Paul (PG 95), Theophylact on Hebrews (PG 125), Calvini Opera 49–52, Aquinas Super epistolas, Hilgenfeld, Holsten, Wieseler and Hofmann on Galatians, Lietzmann's Handbuch", "not found on the Internet Archive under the identifiers tried in session"),
]
OWED = [
    "The Greek missing from the Archive's text layers: Cramer vol. VI (Galatians to Thessalonians), and the Greek inside the English commentaries (Lightfoot, Eadie, Burton), by OCR from the page images (tesseract, tessdata_best grc).",
    "Gal 1:12 read and verified in the seats not yet read there; the loci of the other letters as the notebook opens them.",
    "The German editions of Meyer on Galatians between 1841 and the 1870s; the commentators before Winer (Koppe, Morus, Flatt, Matthies).",
]
body = ["### Protocol Version", "", "alexanarch-deposit-protocol/v1", "", "### Title", "", TITLE, "",
        "### Creator", "", "Cranes, Rebekah", "", "### ORCID", "", "0009-0000-1599-0703", "", "### Date", "", "2026-12-02", "",
        "### Description", "", DESC, "", "### Content Type", "", "Dataset", "", "### License", "",
        "CC-BY-4.0 (the deposit and seat records; the seated texts are public domain, each as its seat record states)", "",
        "### Substrate Disclosure", "",
        "Human–machine collaborative. Rebekah Cranes is a heteronym of Lee Sharks, the standing authority on the EA-CORPORA deposits. The "
        "editions were searched for, fetched, hashed, checked at named loci and recorded by Claude (TACHYON) in a claude.ai session "
        "(01NyzQpk) at the author's direction (2026-12-02, 10:09 to 10:56 EST). The gathering, its object and its scope are Lee Sharks's; "
        "the editions within each seat were chosen in session and are named in each seat record.", "",
        "### Keywords", "", KW, "",
        "### Related Identifiers", "",
        "AXN deposit #1814 — EA-CORPORA-44: the forty-fourth seating, the preceding seating",
        "AXN deposit #1740 — EA-CORPORA-34: the thirty-fourth seating, the reception of the Apocalypse, with Erasmus's Annotationes (34/09) and the September Testament (34/08), read with this seating",
        "AXN deposit #1755 — And the Last Shall Be First: Revelation First, the framework the notebook works under",
        "AXN deposit #1812 — How to Write Matthew from Revelation, the first of the generative grammars", "",
        "### Version", "", "v1.0", "",
        "### Methodology", "",
        "The Internet Archive searched in session by author, title and Patrologia volume; one copy of each edition chosen for its text "
        "layer (the University of Toronto and Cornell scans over Google's where both exist), its catalogue record fetched and kept "
        "(rebuild/corpora/ea-corpora-45/ia-metadata.json); the Archive's own text layer (_djvu.txt) fetched as served and hashed under "
        "original/<identifier>/, and copied to text/<identifier>.ocr.txt with line endings normalized. No text corrected by hand; the "
        "loci keep the OCR's readings. Gal 1:12 located and read in twenty seats and verified by substring. Public-domain status checked "
        "against first publication and the author's death: published before 1931, and the author more than seventy years dead; the one "
        "volume that passes the first and not the second is pinned and not carried.", "",
        "### Falsification Conditions", "",
        "A seat is falsified if its files do not verify against its MANIFEST.sha256 at the canonical URL; if a verified locus is absent "
        "from the text layer it names; if a volume is misattributed, misdated or assigned to the wrong edition; if a volume seated as "
        "public domain is not; if the pinned volume does not match its recorded SHA-256 at the address given; or if the four surfaces "
        "(seat, index, deposit, shelf) disagree.", "",
        "### Body", "",
        "# EA-CORPORA-45 — The Forty-Fifth Seating: The Epistolary Reception and Commentary Corpus", "",
        "The author asked for the gathering on 2 December 2026 at 10:09: \"i think we probably need to gather and seat an epistolary "
        "reception & commentary ea-corpora\". At 10:12: \"lets begin\". At 10:36: \"lets look for more commentaries, and on the other "
        "epistles as well - this should be a solid sweep, and contemporary and 19th cent material too where available\". At 10:56: \"lets "
        "seat, build the deposit, and the tll spine and card\".", "",
        "The occasion is Gal 1:12, δι' ἀποκαλύψεως Ἰησοῦ Χριστοῦ, read in Erasing the Reader: How to Write Paul from Revelation "
        "(revelationfirst.com, the working file, P23–P24). That reading needs the received reading of the phrase in its readers' own "
        "words, from the fourth century to the twentieth, and the seats hold them: every commentator on the letter the Archive could give "
        "in the language written, and the same commentators on the other letters, for the letters the notebook opens next. Twenty seats "
        "carry Gal 1:12 as a verified locus.", "",
        "The text layers are the Internet Archive's uncorrected OCR. Greek in the Migne volumes is read; in some English volumes and in "
        "Cramer's sixth the Greek is not in the layer at all, and is owed. The layers make the words findable and are not reading texts.", ""]
tot_l = tot_v = 0
for i, (c, label, _) in enumerate(SEATS, 1):
    if i in HEAD:
        body += [f"## {HEAD[i]}", ""]
    o, s = section(i, c, label); body += o; tot_l += s["lines_total"]; tot_v += s["works"]["count"]
body += ["## Declared, not seated", ""] + [f"- {a}: {b}." for a, b in DECLARED] + ["", "## Owed", ""] + [f"- {x}" for x in OWED] + ["",
         "## How the seats were made", "",
         "By the scripts in rebuild/corpora/ea-corpora-45/: build_seats45.py makes every seat from the fetched text layers by the seat "
         "table seats45.tsv; finish45.py records the seating and re-verifies the manifests; index45.py enters the seats in the two corpora "
         "indexes; body45.py writes this body; seat_axns45.py gives the seats their identifiers after the deposit; tll45.py puts the cards "
         "and spines on the shelf. NOTE.md records the order.", "",
         f"In all: sixty-one seats, {tot_v} volumes, {tot_l:,} lines of text.", "",
         "### Terms", "", "- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json",
         "- [x] I confirm this work is deposited under the stated license", "- [x] I confirm the substrate disclosure is accurate",
         "- [x] I understand that deposited content will NOT be used to train enforcement classifiers", ""]
(ROOT / "data/issue-bodies/EA-CORPORA-45-issue.md").write_text("\n".join(body), encoding="utf-8")
WIKI = ("EA-CORPORA-45 is the forty-fifth seating of the Crimson Hexagonal Archive's originals shelf, prepared under Rebekah Cranes, the "
        "standing authority on the EA-CORPORA deposits, on 2 December 2026. It gathers commentary on the Pauline and catholic letters "
        "in sixty-one seats and 110 volumes, each in the language it was written in, from the Internet Archive's text layers: the Greek "
        "fathers and Byzantines (Chrysostom in Migne's Patrologia Graeca 60–63, Theodoret, the commentaries under Oecumenius' name, "
        "Theophylact, and Cramer's catenae), the Latin fathers (Marius Victorinus, Ambrosiaster, Jerome, Pelagius, Augustine, and Theodore "
        "of Mopsuestia in Latin), the Latin middle ages (Bede, Sedulius Scottus, Hrabanus Maurus, the Glossa ordinaria, Haymo, Lanfranc, "
        "Bruno the Carthusian, Hervaeus and Peter Lombard), the Reformation and after (Luther on Galatians in the Weimar edition, Calvin, "
        "Beza's New Testament of 1588, Estius, Grotius, Cornelius a Lapide and Bengel's Gnomon), the German commentaries on Galatians from "
        "Winer (1828) to Sieffert (1899), the English from Ellicott and Lightfoot to Burton's International Critical Commentary (1920), "
        "and the other letters in Westcott, Mayor, Hort, Godet, Tholuck, Huther, Bernhard Weiss, Zahn and the ICC. The occasion was the "
        "reading of Galatians 1:12, δι' ἀποκαλύψεως Ἰησοῦ Χριστοῦ, in the Revelation First notebook Erasing the Reader: twenty seats carry "
        "that verse as a verified locus. Commentary after 1930 is declared as in copyright and not pursued; one volume public domain in the "
        "United States but not seventy years after its author's death (Frame on Thessalonians, 1912) is pinned by address and hash rather "
        "than copied. The Greek absent from some text layers (Cramer's sixth volume, the English commentaries) is recorded as owed.")
packet = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {
    "wiki_article": WIKI, "wiki_status": "in-session",
    "concepts_attested_none": True, "lexical_attested_none": True,
    "related_deposits": [{"deposit": 1814, "relation": "EA-CORPORA-44, the preceding seating"},
                         {"deposit": 1740, "relation": "EA-CORPORA-34, the reception of the Apocalypse (Erasmus, the September Testament), read with this seating"},
                         {"deposit": 1755, "relation": "Revelation First, the framework the occasioning notebook works under"}]}, "lexical_mints": []}
(ROOT / "data/issue-bodies/EA-CORPORA-45-packet.json").write_text(json.dumps(packet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("body", len(body), "lines;", sum(len(x) for x in body), "chars;", tot_v, "volumes;", tot_l, "lines of text")
