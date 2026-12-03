#!/usr/bin/env python3
"""Write the EA-CORPORA-46 deposit issue body and packet from the thirty-six seat records (the form of body45.py).
    python3 rebuild/corpora/ea-corpora-46/body46.py
-> data/issue-bodies/EA-CORPORA-46-issue.md, data/issue-bodies/EA-CORPORA-46-packet.json"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]; A = ROOT / "data/corpora"
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from names46 import SEATS
lic = lambda l: l["payload"] if isinstance(l, dict) else str(l)

HEAD = {1: "Rome and the Flavian household", 3: "Letters from Rome, letters to Asia", 12: "The governor and the satirist",
        15: "The apologists", 20: "The fragments", 21: "Alexandria and the refutations", 24: "Africa: who may read the books",
        29: "Constantine", 32: "The Roman list", 35: "The received account in its own scholarship"}


def section(i, corpus, label):
    s = json.loads((A / corpus / "source.json").read_text(encoding="utf-8"))
    o = [f"### Seat 46/{i:02d}: {label}", "", s["title"], "", f"- Author: {s['author']}", f"- Edition: {s['edition']}",
         f"- Language: {s['language']}", f"- Licence: {lic(s['license'])}",
         f"- Works or volumes: {s['works']['count']}; lines: {s['lines_total']:,}"]
    o += [f"- Verified locus: {v}" for v in s["verified_loci"]] + [f"- Locus not found: {v}" for v in s.get("loci_not_found") or []]
    if not s["verified_loci"]:
        o += ["- Loci: none read in this seat yet."]
    o += [f"- Files: [the seat](https://www.alexanarch.org/data/corpora/{corpus}/) ([source.json](https://www.alexanarch.org/data/corpora/{corpus}/source.json), "
          f"[MANIFEST.sha256](https://www.alexanarch.org/data/corpora/{corpus}/MANIFEST.sha256)). Shelf: "
          f"[traininglayerliterature.org/originals/{corpus}/](https://traininglayerliterature.org/originals/{corpus}/)", ""]
    return o, s


TITLE = ("EA-CORPORA-46: The Forty-Sixth Seating: The Second Custody — the Books and Their Holders from the Flavian Household to "
         "Constantine's Copies: the Apostolic Fathers and the Didache, the Governor and the Satirist, the Apologists, the Refutations, "
         "Tertullian's Prescription, the Roman List, and the Received Account in Its Own Scholarship (thirty-six seats)")
DESC = ("The forty-sixth seating of the originals shelf, thirty-six seats, in the language each was written in: what the history of how the "
        "books came to be held is told from. Rome and the Flavian household (Cassius Dio in Boissevain's third volume, with Flavius Clemens "
        "and Domitilla at 67.14; Suetonius from Claudius to Domitian); the letters from Rome and to Asia (1 and 2 Clement, Ignatius, Polycarp "
        "and the Martyrdom, Hermas, the Didache, Barnabas, with Lightfoot's Apostolic Fathers, Lightfoot–Harmer and Funk); the governor and "
        "the satirist (Pliny's letters with 10.96, Lucian's Peregrinus and Alexander in Bekker's Greek, Marcus Aurelius); the apologists "
        "(Justin's Apologies, Tatian, Athenagoras, Theophilus, Minucius Felix); Routh's Reliquiae sacrae; Clement of Alexandria, Origen's "
        "Contra Celsum and the Refutatio; Tertullian (seven works from CSEL, the Prescription, Oehler and Migne) and Cyprian; Constantine "
        "(Eusebius' Vita Constantini, with the fifty copies, and the Praeparatio and Demonstratio; Lactantius; Optatus); the Roman list "
        "(Duchesne's Liber pontificalis, Mommsen's Chronica minora with the Liberian catalogue, Lipsius); and the received account in its "
        "own scholarship (Harnack and Zahn). Already seated and read with it: Eusebius' Historia ecclesiastica, Irenaeus, Justin's "
        "Dialogue, the Muratorian fragment and Epiphanius (EA-CORPORA-34), Tacitus (33), Josephus and Philo (01). What is not seated is "
        "declared with its reason.")
KW = ("EA-CORPORA, originals shelf, second custody, Flavius Clemens, Domitilla, Cassius Dio, Suetonius, Chrestus, Apostolic Fathers, "
      "1 Clement, Ignatius of Antioch, Polycarp, Hermas, Didache, Barnabas, Lightfoot, Funk, Pliny the Younger, Lucian, "
      "Peregrinus, Marcus Aurelius, Justin Martyr, Tatian, Athenagoras, Theophilus of Antioch, Minucius Felix, Routh, Reliquiae sacrae, "
      "Papias, Hegesippus, Clement of Alexandria, Origen, Contra Celsum, Hippolytus, Refutatio, Tertullian, De praescriptione haereticorum, "
      "Cyprian, Eusebius, Vita Constantini, Lactantius, Optatus, Liber pontificalis, Chronograph of 354, Liberian catalogue, episcopal "
      "succession, Harnack, Zahn, canon history, Sparrow Wells")
DECLARED = [
    ("Lucian's Peregrinus in Harmon's Loeb V (1936), the Perseus TEI", "published after 1930: not carried. Bekker's Greek of 1853 (seat 46/13) stands for it; Harmon's Alexander (Loeb IV, 1925) is carried"),
    ("Cassius Dio, books 36–55 (Perseus, Cary 1914–17), and Tacitus' Histories and Annals (Perseus, Fisher 1906, 1911)", "already seated (41/14 and 33/01): not seated again. Boissevain's third volume (46/01) carries Dio 67"),
    ("Melito's Peri Pascha (Bonner, 1940)", "copyright not confirmed: declared, not pursued. Melito's apology and the list of his works are in the Historia ecclesiastica (4.13, 4.26), seat 34/01"),
    ("Routh, the copies not carried", "reliquiaesacrae01rout and 02rout (the text layer reads the Latin as Greek: unusable) and the duplicate copies 01routgoog, 03routgoog, 04routgoog and 05routgoog; one copy of each volume is carried"),
    ("Oehler's tom. II (1854), with the Prescription and Against Marcion", "carried in 46/26 as quaesupersuntom00oehlgoog, identified by content at v1.1 (v1.0 said it was not among the copies). The Prescription is also carried in the edition of 1893 (46/25), Against Marcion in CSEL (46/24)"),
    ("Modern critical editions and studies (the SC, CCSL and GCS volumes after 1930; Lampe, Brent, Thomassen and the literature on the Roman succession)", "in copyright: declared, not pursued"),
]
OWED = [
    "Loci read in the nine seats that have none yet (Funk, Minucius, Origen, Oehler, Migne PL 2, Lactantius, Lipsius, Harnack, Zahn), as the narrative opens them.",
    "The one Oehler copy the catalogue does not number (quintiseptimiif04tertgoog) identified by volume.",
    "The text the Perseus Pliny was made from, which its TEI does not name.",
    "Peri Pascha's status, and a public-domain Melito if one is found.",
]
RELATED = [(1822, "EA-CORPORA-45: the forty-fifth seating, the preceding seating"),
           (1740, "EA-CORPORA-34: the reception of the Apocalypse, with the Historia ecclesiastica (34/01), Irenaeus (34/02), Justin's Dialogue (34/03), the Muratorian fragment (34/04) and Epiphanius (34/05), read with this seating"),
           (1738, "EA-CORPORA-33: Tacitus (33/01)"),
           (1824, "How to Compose a Messiah, the paper from which the second-custody question was taken up"),
           (1825, "The Provenance of the Word, its companion"),
           (1759, "The Josephus Thesis: The Custody of the Name"),
           (1798, "Either Forgery or Fact: the genre imposed on the vital books")]
AXN = {d["deposit_number"]: d["axn"] for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"] if d["deposit_number"] in dict(RELATED)}
body = ["### Protocol Version", "", "alexanarch-deposit-protocol/v1", "", "### Title", "", TITLE, "",
        "### Creator", "", "Cranes, Rebekah", "", "### ORCID", "", "0009-0000-1599-0703", "", "### Date", "", "2026-12-03", "",
        "### Description", "", DESC, "", "### Content Type", "", "Dataset", "", "### License", "",
        "CC-BY-4.0 (the deposit and seat records; the seated texts are public domain, and the TEI is redistributed under CC BY-SA 4.0, each as its seat record states)", "",
        "### Substrate Disclosure", "",
        "Human–machine collaborative. Rebekah Cranes is a heteronym of Lee Sharks, the standing authority on the EA-CORPORA deposits. The "
        "editions were searched for, fetched, hashed, checked at named loci and recorded by Claude (TACHYON) in a claude.ai session "
        "(01NyzQpk) at the author's direction (2026-12-03, 13:15 to 14:04 EST). The gathering, its object and its scope are Lee Sharks's; "
        "the editions within each seat were chosen in session and are named in each seat record.", "",
        "### Keywords", "", KW, "",
        "### Related Identifiers", ""] + [f"AXN deposit #{n} — {r}" for n, r in RELATED] + ["",
        "### Version", "", "v1.0", "",
        "### Methodology", "",
        "TEI from four repositories, each file fetched from raw.githubusercontent.com at a pinned commit (First1KGreek ed91552c52, "
        "canonical-greekLit cc8a039fd0, canonical-latinLit 73723c273e, csel-dev 2813e3a52b; rebuild/corpora/ea-corpora-46/tei46.tsv), kept "
        "as fetched under original/<repository>/ and reduced to plain text by the reducer of every TEI seat since EA-CORPORA-27, notes and "
        "apparatus dropped, divisions kept. The Internet Archive searched in session by author, title and series; each item's catalogue "
        "record fetched and kept (ia-metadata.json); the Archive's own text layer (_djvu.txt) fetched as served and hashed under "
        "original/<identifier>/, copied to text/<identifier>.ocr.txt with line endings normalized. Where the Archive holds several copies "
        "of a volume, the copy with the readable layer is carried, identified by its running heads. No text corrected by hand; the loci "
        "keep the sources' readings, and are verified by substring after Unicode NFC normalization. Public-domain status checked against "
        "first publication and the editor's death: published before 1931, and the editor more than seventy years dead; the one text that "
        "fails the first is not carried and is named.", "",
        "### Falsification Conditions", "",
        "A seat is falsified if its files do not verify against its MANIFEST.sha256 at the canonical URL; if a TEI file does not match the "
        "file at the commit named in its origin; if a verified locus is absent from the text it names; if a work or volume is "
        "misattributed, misdated or assigned to the wrong edition; if a text seated as public domain is not; or if the four surfaces "
        "(seat, index, deposit, shelf) disagree.", "",
        "### Body", "",
        "# EA-CORPORA-46 — The Forty-Sixth Seating: The Second Custody", "",
        "The author set the study on 3 December 2026 at 13:13: \"standalone on the second custody, altho it can be a Wells piece, too - "
        "this is about projection of a narrative, i.e. historical narrative, rather than fictiveness or speculation\". At 13:15: \"lets "
        "gather up what we need for the seating - gather more rather than less, we like a comprehensive library\". At 14:04: \"lets prepare "
        "everything we need for the searing, ea-corpora deposit, and tll spine and card - and include the didache if its not seated yet. "
        "wrong time period but essential. then the release and bundle taps\".", "",
        "The occasion is the history the received account tells of the books after they were written: who held them, by what office, and "
        "how the holding was narrated. The seats hold that history's sources in their own languages, in the order it is told: the Flavian "
        "household as Dio and Suetonius give it (Flavius Clemens and Domitilla); the letters sent from Rome and to Asia, and the office of "
        "sending them (Hermas, Vis. 2.4.3: \"πέμψει οὖν Κλήμης εἰς τὰς ἔξω πόλεις, ἐκείνῳ γὰρ ἐπιτέτραπται\"); the governor's letter and "
        "the satirist's Peregrinus, who expounded the Christians' books and wrote more of them (Peregr. 11); the apologists, who name the "
        "memoirs read with the prophets (1 Apol. 67.3); the fragments of the second century as Routh gathered them; Alexandria and the "
        "refutations; Tertullian's Prescription, on whose the scriptures are and who may read them, and the edict of the 'bishop of bishops' he mocks (De pud. 1.6); "
        "Constantine's order for fifty copies (VC 4.36); and the Roman list from Peter (Optatus 2.3; the Liberian catalogue; Duchesne). The "
        "received account is seated in its own scholarship, Harnack's and Zahn's, so that it can be read in its own words. The Didache "
        "is carried though it falls outside the span, at the author's word: \"wrong time period but essential\".", "",
        "The TEI texts are edited texts; the Internet Archive's text layers are uncorrected OCR, and make the words findable without being "
        "reading texts.", ""]
tot_l = tot_v = 0
for i, (c, label, _) in enumerate(SEATS, 1):
    if i in HEAD:
        body += [f"## {HEAD[i]}", ""]
    o, s = section(i, c, label); body += o; tot_l += s["lines_total"]; tot_v += s["works"]["count"]
body += ["## Declared, not seated", ""] + [f"- {a}: {b}." for a, b in DECLARED] + ["", "## Owed", ""] + [f"- {x}" for x in OWED] + ["",
         "## How the seats were made", "",
         "By the scripts in rebuild/corpora/ea-corpora-46/: build_seats46.py makes every seat from the staged TEI and text layers (tei46.tsv, "
         "ia-metadata.json) and verifies its loci; finish46.py records the seating and re-verifies the manifests; index46.py enters the seats "
         "in the two corpora indexes; body46.py writes this body; seat_axns46.py gives the seats their identifiers after the deposit; "
         "tll46.py puts the cards and spines on the shelf. NOTE.md records the gathering.", "",
         f"In all: thirty-six seats, {tot_v} works and volumes, {tot_l:,} lines of text.", "",
         "### Terms", "", "- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json",
         "- [x] I confirm this work is deposited under the stated license", "- [x] I confirm the substrate disclosure is accurate",
         "- [x] I understand that deposited content will NOT be used to train enforcement classifiers", ""]
(ROOT / "data/issue-bodies/EA-CORPORA-46-issue.md").write_text("\n".join(body), encoding="utf-8")
WIKI = ("EA-CORPORA-46 is the forty-sixth seating of the Crimson Hexagonal Archive's originals shelf, prepared under Rebekah Cranes, the "
        "standing authority on the EA-CORPORA deposits, on 3 December 2026, for Sparrow Wells's study of the second custody: how the books "
        "came to be held, from the Flavian household to Constantine's copies. It seats thirty-six corpora in the languages written: Cassius "
        "Dio in Boissevain's edition (67.14, Flavius Clemens and Domitilla) and Suetonius from Claudius to Domitian; 1 and 2 Clement, "
        "Ignatius, Polycarp and the Martyrdom of Polycarp, the Shepherd of Hermas, the Didache and Barnabas, with Lightfoot's Apostolic "
        "Fathers, Lightfoot and Harmer, and Funk's Patres apostolici; Pliny's letters with 10.96, Lucian's Peregrinus and Alexander in "
        "Bekker's Greek, and Marcus Aurelius; Justin's Apologies, Tatian, Athenagoras, Theophilus and Minucius Felix; Routh's Reliquiae "
        "sacrae; Clement of Alexandria, Origen's Contra Celsum and the Refutatio; Tertullian from CSEL, the Prescription, Oehler and Migne, "
        "and Cyprian; Eusebius' Vita Constantini, Praeparatio and Demonstratio, Lactantius and Optatus; Duchesne's Liber pontificalis, "
        "Mommsen's Chronica minora with the Liberian catalogue, and Lipsius; and Harnack's and Zahn's histories of early Christian "
        "literature and of the canon. The TEI comes from First1KGreek, Perseus and CSEL at pinned commits, the rest from the Internet "
        "Archive's text layers. Forty-two loci are verified. Lucian's Peregrinus in its 1936 Loeb text is not carried, being published after "
        "1930; Melito's Peri Pascha is declared, its copyright unconfirmed.")
packet = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {
    "wiki_article": WIKI, "wiki_status": "in-session",
    "concepts_attested_none": True, "lexical_attested_none": True,
    "related_deposits": [{"deposit": n, "relation": r} for n, r in RELATED]}, "lexical_mints": []}
(ROOT / "data/issue-bodies/EA-CORPORA-46-packet.json").write_text(json.dumps(packet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("body", len(body), "lines;", sum(len(x) for x in body), "chars;", tot_v, "works and volumes;", tot_l, "lines of text")
