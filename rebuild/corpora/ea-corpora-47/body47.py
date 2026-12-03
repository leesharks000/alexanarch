#!/usr/bin/env python3
"""Write the EA-CORPORA-47 deposit issue body and packet from the thirty-two seat records (the form of body46.py).
    python3 rebuild/corpora/ea-corpora-47/body47.py
-> data/issue-bodies/EA-CORPORA-47-issue.md, data/issue-bodies/EA-CORPORA-47-packet.json"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]; A = ROOT / "data/corpora"
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from names47 import SEATS
lic = lambda l: l["payload"] if isinstance(l, dict) else str(l)

HEAD = {1: "The split of Hegel's school", 14: "Tübingen and after", 17: "Revelation in the discipline", 20: "The journals",
        22: "Rome and the modernists", 25: "The churches", 31: "Holiness and Pentecost"}


def section(i, corpus, label):
    s = json.loads((A / corpus / "source.json").read_text(encoding="utf-8"))
    o = [f"### Seat 47/{i:02d}: {label}", "", s["title"], "", f"- Author: {s['author']}", f"- Edition: {s['edition']}",
         f"- Language: {s['language']}", f"- Licence: {lic(s['license'])}",
         f"- Works, volumes or issues: {s['works']['count']}; lines: {s['lines_total']:,}"]
    o += [f"- Verified locus: {v}" for v in s["verified_loci"]] + [f"- Locus not found: {v}" for v in s.get("loci_not_found") or []]
    if not s["verified_loci"]:
        o += ["- Loci: none read in this seat yet."]
    o += [f"- Files: [the seat](https://www.alexanarch.org/data/corpora/{corpus}/) ([source.json](https://www.alexanarch.org/data/corpora/{corpus}/source.json), "
          f"[MANIFEST.sha256](https://www.alexanarch.org/data/corpora/{corpus}/MANIFEST.sha256)). Shelf: "
          f"[traininglayerliterature.org/originals/{corpus}/](https://traininglayerliterature.org/originals/{corpus}/)", ""]
    return o, s


TITLE = ("EA-CORPORA-47: The Forty-Seventh Seating: The Discipline and the Churches — New Testament Criticism from the Split of "
         "Hegel's School to 1930, with the Churches That Formed Beside It: the Right Hegelians and Strauss, Bauer and Feuerbach, "
         "Tübingen and Wrede, the Apocalypse in the Critics, the Journal of Biblical Literature and the ZNW, Rome against the "
         "Modernists, Irving, Adventism, Dispensationalism and the Fundamentals, Holiness and Pentecost (thirty-two seats)")
DESC = ("The forty-seventh seating of the originals shelf, thirty-two seats, in the language each was written in: the intermediary "
        "record for the audit of the Journal for the Study of the New Testament, between the received texts and the journal. The "
        "split of Hegel's school over the Gottmensch (Hegel's philosophy of religion in Marheineke's editions; Daub, Marheineke, "
        "Göschel, Gabler, Rosenkranz; Strauss's Leben Jesu and the Streitschriften, where the school is divided into right, centre "
        "and left; the speculative-theology journals; Bruno Bauer's Synoptiker; Feuerbach; Dorner); Tübingen and after (Baur, Wrede, "
        "Deissmann); the Apocalypse in the discipline (Renan, Bousset 1906, Swete); the journals (the Journal of Biblical Literature "
        "1881–1921, the ZNW 1900–1912); Rome and the modernists (the Enchiridion Biblicum, Pascendi and Lamentabili, Loisy and "
        "Sabatier); the churches (Irving and the Catholic Apostolic Church, Uriah Smith, Darby's New Testament, the Scofield "
        "Reference Bible, The Fundamentals, Hodge and Warfield); and Holiness and Pentecost (Murray, Barratt, the Latter Rain "
        "Evangel, Alma White, Woodworth-Etter, McPherson, Haywood, and the Church of God Evangel 1910–1922). Already seated and read "
        "with it: the critics of the Apocalypse 1886–1920 (Vischer, Spitta, Gunkel, Bousset 1896 and 1913, Charles; EA-CORPORA-34). "
        "What is not seated is declared with its reason.")
KW = ("EA-CORPORA, originals shelf, JSNT audit, New Testament criticism, history of biblical criticism, Right Hegelians, Hegel, "
      "Philosophie der Religion, Gottmensch, Daub, Marheineke, Göschel, Gabler, Rosenkranz, David Friedrich Strauss, Leben Jesu, "
      "Streitschriften, Bruno Bauer, Feuerbach, Dorner, Ferdinand Christian Baur, Tübingen School, Wrede, Messiasgeheimnis, "
      "Deissmann, Renan, Bousset, Swete, Apocalypse, Journal of Biblical Literature, Society of Biblical Literature, ZNW, "
      "Enchiridion Biblicum, Pascendi, Lamentabili, modernism, Loisy, Edward Irving, Catholic Apostolic Church, Adventism, "
      "Uriah Smith, Darby, dispensationalism, Scofield Reference Bible, The Fundamentals, Warfield, Hodge, Pentecostalism, "
      "Church of God Evangel, Aimee Semple McPherson, Rebekah Cranes")
DECLARED = [
    ("Vischer 1886, Gunkel 1895, Bousset 1896, Charles 1920 (the same Archive copies)", "already seated in EA-CORPORA-34/10, the critics of the Apocalypse 1886–1920: not seated again. Bousset's 1906 edition, between the two seated there, is carried (47/18)"),
    ("The Journal of Biblical Literature, vols 41–49 (1922–30)", "the editors George Dahl (1922–29) and Carl H. Kraeling (1930–33) are not established as more than seventy years dead: not carried. The Archive's copies are unrestricted; Crossref holds the article metadata"),
    ("The Church of God Evangel, 1923–30 (394 issues)", "the editors after A. J. Tomlinson's removal in 1923 are not established: not carried"),
    ("Göschel, Hegel und seine Zeit (1832)", "both Archive copies fail the Fraktur test (unreadable layers): not carried"),
    ("Stunt, Irvingite Pentecostalism and the Early Brethren (1965), in the Irvingism collection", "in copyright: not carried"),
    ("Root, Edward Irving: Man, Preacher, Prophet (1912), in the Irvingism collection", "the author's death not established: not carried"),
    ("The Finished Mystery (1917, Studies in the Scriptures VII)", "the compilers' dates (C. J. Woodworth, G. H. Fisher) not all established: not carried"),
    ("Bosworth, Christ the Healer (1924); Frodsham, Things Which Must Shortly Come to Pass (1928); Akers, Tarry Ye (1930); Vajabedian, Jesus Only (1927); Buntain, The Holy Ghost and Fire; Wolfe, Pentecost and Tongues (1907)", "the authors more than seventy years dead not established (Bosworth died 1958, Frodsham 1969): pinned, not carried"),
    ("The founding Pentecostal papers: The Apostolic Faith (Los Angeles, 1906–08), Word and Witness, The Pentecost, Confidence, the Latter Rain Evangel run, the Pentecostal Evangel 1913–30; Parham; Bartleman", "not on the Archive; held by the Consortium of Pentecostal Archives, whose site this workspace cannot reach. Owed"),
    ("Schweitzer, Von Reimarus zu Wrede (1906)", "Schweitzer died 1965: not carried"),
    ("Modern scholarship and the journals after 1930 (NTS, NovT, JSNT)", "in copyright: declared, not pursued; their Crossref metadata is held with the JSNT census"),
]
OWED = [
    "Loci in the six seats that have none yet (Gabler, Rosenkranz, Strauss's Leben Jesu, the speculative-theology journals, Swete, Darby).",
    "The Band of the Daub copy dcarldaubsphilo00daubgoog, and the volume of Hegel's Religionsphilosophie the 1840 copy holds.",
    "The founding Pentecostal papers, from the Consortium of Pentecostal Archives, if they can be fetched or attached.",
    "The JBL and ZNW volumes joined to the census codebook, so that the founding decades count with JSNT.",
]
RELATED = [(1826, "EA-CORPORA-46: the forty-sixth seating, the preceding seating"),
           (1740, "EA-CORPORA-34: the reception of the Apocalypse, with the critics of 1886–1920 (34/10) read with this seating"),
           (1755, "And the Last Shall Be First: Revelation First, the framework the JSNT audit serves"),
           (1827, "The Second Custody: How the Books Came to Be Held, the preceding study")]
AXN = {d["deposit_number"]: d["axn"] for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"] if d["deposit_number"] in dict(RELATED)}
body = ["### Protocol Version", "", "alexanarch-deposit-protocol/v1", "", "### Title", "", TITLE, "",
        "### Creator", "", "Cranes, Rebekah", "", "### ORCID", "", "0009-0000-1599-0703", "", "### Date", "", "2026-12-03", "",
        "### Description", "", DESC, "", "### Content Type", "", "Dataset", "", "### License", "",
        "CC-BY-4.0 (the deposit and seat records; the seated texts are public domain, each as its seat record states)", "",
        "### Substrate Disclosure", "",
        "Human–machine collaborative. Rebekah Cranes is a heteronym of Lee Sharks, the standing authority on the EA-CORPORA deposits. The "
        "editions were searched for, fetched, tested for legibility, hashed, checked at named loci and recorded by Claude (TACHYON) in a "
        "claude.ai session (01NyzQpk) at the author's direction (2026-12-03). The gathering, its object and its scope (the discipline, the "
        "Right Hegelians, the churches) are Lee Sharks's; the editions within each seat were chosen in session and are named in each seat record.", "",
        "### Keywords", "", KW, "",
        "### Related Identifiers", ""] + [f"AXN deposit #{n} — {r}" for n, r in RELATED] + ["",
        "### Version", "", "v1.0", "",
        "### Methodology", "",
        "The Internet Archive searched in session by author, title, series and periodical; each item's catalogue record fetched and kept "
        "(ia-metadata.json, with every item staged, carried or not); the Archive's own text layer (_djvu.txt) fetched as served and hashed "
        "under original/<identifier>/, copied to text/<slug>.ocr.txt with line endings normalized. Where the Archive holds several copies, "
        "the copy with the readable layer is carried: German Fraktur was tested by the rate at which the layer misreads die, und, der, das "
        "(as bie, unb, ber, bas) and by its density of stray symbols, and a failing copy was replaced by a readable one (most often the "
        "Bavarian State Library's) or, where none exists, carried flagged or not carried, as each seat says. No text corrected by hand; the "
        "loci keep the layers' readings, verified by substring after Unicode NFC normalization. Public-domain status checked against first "
        "publication and the editor's (or author's) death: published before 1931, and dead more than seventy years; what fails or is not "
        "established is not carried and is named. Items already seated in an earlier seating are not seated again.", "",
        "### Falsification Conditions", "",
        "A seat is falsified if its files do not verify against its MANIFEST.sha256 at the canonical URL; if a verified locus is absent from "
        "the text it names; if a work, volume or issue is misattributed, misdated or assigned to the wrong edition; if a text seated as public "
        "domain is not; or if the four surfaces (seat, index, deposit, shelf) disagree.", "",
        "### Body", "",
        "# EA-CORPORA-47 — The Forty-Seventh Seating: The Discipline and the Churches", "",
        "The author set the gathering on 3 December 2026, after the first audit notebook of the Journal for the Study of the New Testament: "
        "\"lets build the intermediary and other contemporary disciplinary and scholarly record contextually for jsnt ... we'll need to build a "
        "ea-corpora for it. i wonder if this should have non-academic ecclesiastical materials with it? im curious how the disciplinary formation "
        "maps to sectarian development\"; then \"dont neglect the right hegelians\"; then \"this is a large gathering. lets begin collecting it\"; "
        "and at 17:31 EST, \"also lets build the seating, ea-corpora deposit, and tll spine and card\".", "",
        "The occasion is the journal's prehistory. JSNT's census counts what the discipline publishes now; this seating holds what the "
        "discipline was made from, in its own words and languages, together with what grew beside it. It opens with the split of Hegel's "
        "school over the God-man (Hegel, in Marheineke's edition, on Christ \"in der Kirche der Gottmensch genannt\"; Göschel and Marheineke "
        "on the right), the split Strauss names in the third Streitschrift, where he divides the school into right, centre and left; it "
        "goes through Bauer and Feuerbach (\"die Theologie ist längst zur Anthropologie geworden\") to Dorner, then Tübingen (Baur's Petrine "
        "and Pauline parties) to Wrede's Messiasgeheimnis and Deissmann's papyri; it holds the Apocalypse as the critics read it in the "
        "decades the seating spans (Renan's Nero, Bousset's Nero redivivus, Swete), and the two journals where the discipline met (JBL from "
        "its first volume, 1881; the ZNW under Preuschen). Beside the discipline it seats what the discipline was formed "
        "against and alongside: Rome's documents (the Enchiridion Biblicum; Pascendi and Lamentabili) and the modernists they condemned "
        "(Loisy: \"Jésus annonçait le royaume, et c'est l'Église qui est venue\"); the churches that read the same books by other rules: Irving "
        "and the tongues in his congregation, Adventism's Daniel and the Revelation, Darby's translation and the dispensations of the Scofield "
        "Bible, The Fundamentals against the critics, Princeton's Hodge and Warfield; and Holiness and Pentecost, from Murray and Barratt to "
        "McPherson and Haywood, with the Church of God Evangel's weekly run from 1910, its masthead \"For they heard them speak with tongues, "
        "and magnify God\" (Acts 10:46).", "",
        "Every seat is an Internet Archive text layer: uncorrected OCR, which makes the words findable without being a reading text.", ""]
tot_l = tot_v = 0
for i, (c, label, _) in enumerate(SEATS, 1):
    if i in HEAD:
        body += [f"## {HEAD[i]}", ""]
    o, s = section(i, c, label); body += o; tot_l += s["lines_total"]; tot_v += s["works"]["count"]
body += ["## Declared, not seated", ""] + [f"- {a}: {b}." for a, b in DECLARED] + ["", "## Owed", ""] + [f"- {x}" for x in OWED] + ["",
         "## How the seats were made", "",
         "By the scripts in rebuild/corpora/ea-corpora-47/: build_seats47.py makes every seat from the staged text layers (ia-metadata.json) "
         "and verifies its loci; finish47.py records the seating and re-verifies the manifests; index47.py enters the seats in the two corpora "
         "indexes; body47.py writes this body; seat_axns47.py gives the seats their identifiers after the deposit; tll47.py puts the cards and "
         "spines on the shelf. NOTE.md records the gathering.", "",
         f"In all: thirty-two seats, {tot_v} works, volumes and issues, {tot_l:,} lines of text.", "",
         "### Terms", "", "- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json",
         "- [x] I confirm this work is deposited under the stated license", "- [x] I confirm the substrate disclosure is accurate",
         "- [x] I understand that deposited content will NOT be used to train enforcement classifiers", ""]
(ROOT / "data/issue-bodies/EA-CORPORA-47-issue.md").write_text("\n".join(body), encoding="utf-8")
WIKI = ("EA-CORPORA-47 is the forty-seventh seating of the Crimson Hexagonal Archive's originals shelf, prepared under Rebekah Cranes, the "
        "standing authority on the EA-CORPORA deposits, on 3 December 2026, as the intermediary record for the archive's audit of the Journal "
        "for the Study of the New Testament: how New Testament criticism formed from the split of Hegel's school to 1930, and the churches that "
        "formed beside it. It seats thirty-two corpora in the languages written: Hegel's philosophy of religion in Marheineke's editions, Daub, "
        "Marheineke, Göschel, Gabler and Rosenkranz; Strauss's Leben Jesu and Streitschriften; the speculative-theology journals of Bruno Bauer "
        "and I. H. Fichte; Bauer's critique of the Synoptics; Feuerbach's Wesen des Christenthums; Dorner; F. C. Baur, Wrede and Deissmann; "
        "Renan's L'Antéchrist, Bousset's commentary of 1906 and Swete's Apocalypse; the Journal of Biblical Literature from 1881 to 1921 and "
        "the Zeitschrift für die neutestamentliche Wissenschaft from 1900 to 1912; the Enchiridion Biblicum, Pascendi and Lamentabili, Loisy "
        "and Sabatier; Edward Irving and the Catholic Apostolic Church, Uriah Smith, Darby's New Testament, the Scofield Reference Bible, The "
        "Fundamentals, Hodge and Warfield; and early Holiness and Pentecostal writing, with the Church of God Evangel from 1910 to 1922. The "
        "texts are the Internet Archive's text layers, the German Fraktur tested for legibility. Volumes already seated, those whose editors "
        "are not established as seventy years dead, and the founding Pentecostal papers the archive could not reach are declared.")
packet = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {
    "wiki_article": WIKI, "wiki_status": "in-session",
    "concepts_attested_none": True, "lexical_attested_none": True,
    "related_deposits": [{"deposit": n, "relation": r} for n, r in RELATED]}, "lexical_mints": []}
(ROOT / "data/issue-bodies/EA-CORPORA-47-packet.json").write_text(json.dumps(packet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("body", len(body), "lines;", sum(len(x) for x in body), "chars;", tot_v, "works and volumes;", tot_l, "lines of text")
