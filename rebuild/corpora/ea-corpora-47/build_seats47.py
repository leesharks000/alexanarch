#!/usr/bin/env python3
"""EA-CORPORA-47, the intermediary record of the discipline and the churches (Hegel to 1930): build the seats.

    python3 -I build_seats47.py <stage-dir> <seats-dir> [corpus ...]

<stage-dir> holds ia/<identifier>/<file>_djvu.txt, each fetched in session from https://archive.org/download/<id>/<file>,
the file named in ia-metadata.json. <seats-dir> is a staging folder while the seating is assembled, data/corpora/ when
the operator says seat. Every seat of this seating is an Internet Archive text layer, kept as served (line endings
normalized). A file name with characters other than letters, digits, '.', '_' and '-' is given a plain name, and the
name as served is kept in the seat record. Every seat verifies the loci named in LOCI; a locus not found is recorded,
never an error. The form of build_seats46.py.
"""
import hashlib, json, pathlib, re, shutil, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
ST = pathlib.Path(sys.argv[1]); SEATS = pathlib.Path(sys.argv[2]); ONLY = sys.argv[3:]
META = json.loads((H / "ia-metadata.json").read_text(encoding="utf-8"))
TODAY = "2026-12-03"
TRANSPORT = "in-session fetch (Transport D); No-Double-Draw"
RULING = ("Lee Sharks, 2026-12-03 EST: \"lets build the intermediary and other contemporary disciplinary and scholarly "
          "record contextually for jsnt ... we'll need to build a ea-corpora for it. i wonder if this should have non-academic "
          "ecclesiastical materials with it? im curious how the disciplinary formation maps to sectarian development\"; \"dont "
          "neglect the right hegelians\"; \"this is a large gathering. lets begin collecting it\"; the standing rule for "
          "originals-library seatings, 2026-10-18: \"original language where available always\".")
RESEARCH = {"study": "the audit of the Journal for the Study of the New Testament (the JSNT census, begun 2026-12-03)",
            "for": "the intermediary record between the received texts and the journal: how the discipline of New Testament "
                   "criticism formed, from the split of Hegel's school to 1930, and how that formation maps onto the churches "
                   "that formed beside it"}
SPINE = "EA-CORPORA-47 (assembled 2026-12-03, not seated, not deposited)"
SEAT_REC = "CC-BY-4.0 applies to this seat record only."
NORM_IA = ("The Internet Archive's own text layer (_djvu.txt) as served, under original/<identifier>/, copied to text/<slug>.ocr.txt "
           "with line endings normalized. The scan is held by reference at its Archive URL and not copied. No text was corrected "
           "by hand; the loci keep the OCR's readings.")

def year(i):
    return int(re.search(r"\d{4}", str(META[i].get("date"))).group())

JBL = sorted((i for i in META if i.startswith("sim_journal-of-biblical-literature") and year(i) <= 1921), key=lambda i: (year(i), i))
COGE = sorted((i for i in META if i.startswith("sim_church-of-god-evangel_") and year(i) <= 1922), key=lambda i: i)
ZNW = sorted((i for i in META if i.startswith("zeitschrift")), key=lambda i: (year(i), i))

PD = lambda who: f"{who}; published before 1931, public domain."
# corpus, language, author, items (IA identifiers), scope, payload licence (the edition's status)
S = [
 ("hegel-religionsphilosophie-1832-1840", "deu", "G. W. F. Hegel; Ph. Marheineke (ed.)", ["bub_gb_1N3YUcHSN-sC", "georgwilhelmfri08hegegoog"],
  "Hegel, Vorlesungen über die Philosophie der Religion, ed. Ph. Marheineke: Werke XI in the first edition (Berlin, 1832), and the volume of the second edition (1840) as the Archive catalogues it, with the Gottmensch of the consummate religion",
  PD("Hegel died 1831, Marheineke 1846")),
 ("daub-judas-ischariot-1816-1818", "deu", "Carl Daub", ["10040253bsb", "10040254bsb", "10040255bsb"],
  "Daub, Judas Ischariot, oder Betrachtungen über das Böse im Verhältniß zum Guten (Heidelberg, 1816–18), the three parts (BSB)",
  PD("Daub died 1836")),
 ("daub-vorlesungen-1834-1838", "deu", "Carl Daub; Ph. Marheineke and Th. W. Dittenberger (eds)",
  ["10040256bsb", "dcarldaubsphilo00daubgoog", "dcarldaubsphilo01daubgoog", "dcarldaubsphilo03daubgoog"],
  "Daub, the lectures as edited after his death: the volume of 1834 (BSB), and three volumes of the Philosophische und theologische Vorlesungen (Berlin, 1838), the Band of the 00 copy to be confirmed",
  PD("Daub died 1836; the editors before 1880")),
 ("marheineke-theologische-vorlesungen-1847", "deu", "Philipp Marheineke", ["dphilippmarhein00mattgoog", "dphilippmarhein01mattgoog"],
  "Marheineke, Theologische Vorlesungen (Berlin, 1847), two volumes, with the Gottmensch as the identity of the two sides",
  PD("Marheineke died 1846; his editors before 1880")),
 ("goeschel-beitraege-gottmensch-1838", "deu", "Carl Friedrich Göschel", ["10043318bsb"],
  "Göschel, Beiträge zur spekulativen Philosophie von Gott und dem Menschen und von dem Gott-Menschen, with regard to Strauss's Christology (Berlin, 1838)",
  PD("Göschel died 1861")),
 ("gabler-hegelsche-philosophie-1843", "deu", "Georg Andreas Gabler", ["diehegelschephi00gablgoog"],
  "Gabler, Die Hegelsche Philosophie: Beiträge zu ihrer richtigeren Beurtheilung und Würdigung (Berlin, 1843)", PD("Gabler died 1853")),
 ("rosenkranz-hegels-leben-1844", "deu", "Karl Rosenkranz", ["georgwilhelmfri00rosegoog"],
  "Rosenkranz, Georg Wilhelm Friedrich Hegel's Leben (Berlin, 1844)", PD("Rosenkranz died 1879")),
 ("strauss-leben-jesu-1835-1837", "deu", "David Friedrich Strauss", ["bub_gb_wskrAAAAYAAJ", "11685229bsb", "11685228bsb"],
  "Strauss, Das Leben Jesu, kritisch bearbeitet: the copy of 1835, and the two volumes of 1836–37 (BSB), as the Archive catalogues them",
  PD("Strauss died 1874")),
 ("strauss-streitschriften-1837-1838", "deu", "David Friedrich Strauss", ["10776745bsb", "10776746bsb", "10944925bsb", "10944926bsb", "10944927bsb"],
  "Strauss, Streitschriften zur Vertheidigung meiner Schrift über das Leben Jesu (Tübingen, 1837–38), the BSB copies, with Heft 3: the right, the centre and the left of Hegel's school",
  PD("Strauss died 1874")),
 ("speculative-theology-journals-1836-1837", "deu", "B. Bauer (ed.); I. H. Fichte (ed.)", ["bub_gb_blkMAAAAIAAJ", "bub_gb_XZUNAAAAQAAJ"],
  "Bruno Bauer's Zeitschrift für spekulative Theologie (1836), and I. H. Fichte's Zeitschrift für Philosophie und spekulative Theologie (1837). The layer of Bauer's Zeitschrift fails the Fraktur test (the only copy on the Archive): findable, not a reading text",
  PD("Bauer died 1882, Fichte 1879")),
 ("bruno-bauer-synoptiker-1841-1846", "deu", "Bruno Bauer", ["11116720", "11116721", "11116722", "kritikderevange03bauegoog"],
  "Bauer, Kritik der evangelischen Geschichte der Synoptiker (Leipzig, 1841–42), the three volumes, and the Kritik der evangelischen Geschichte der Synoptiker und des Johannes (1846)",
  PD("Bauer died 1882")),
 ("feuerbach-wesen-des-christenthums-1841", "deu", "Ludwig Feuerbach", ["10773491bsb"],
  "Feuerbach, Das Wesen des Christenthums (Leipzig, 1841), the BSB copy", PD("Feuerbach died 1872")),
 ("dorner-person-christi-1839-1856", "deu", "Isaak August Dorner", ["entwicklungsgesc00dorn", "entwicklungsges00dorngoog", "10480832bsb"],
  "Dorner, Entwicklungsgeschichte der Lehre von der Person Christi: the first edition (Stuttgart, 1839), with its closing answer to Strauss, and the second edition's Theil II (1853, 1856)",
  PD("Dorner died 1884")),
 ("baur-1835-1853", "deu", "Ferdinand Christian Baur", ["diesogenanntenpa0000baur", "paulusderapostel00baur", "kritischeuntersu0000baur", "daschristenthum00baurgoog"],
  "Baur: Die sogenannten Pastoralbriefe (1835), Paulus, der Apostel Jesu Christi (1845), Kritische Untersuchungen über die kanonischen Evangelien (1847), Das Christenthum und die christliche Kirche der drei ersten Jahrhunderte (1853)",
  PD("Baur died 1860")),
 ("wrede-1901-1904", "deu", "William Wrede", ["dasmessiasgeheim00wred", "charakterundten00wredgoog", "paulus0000wred_k6r6"],
  "Wrede: Das Messiasgeheimnis in den Evangelien (1901), Charakter und Tendenz des Johannesevangeliums (1903), Paulus (1904)",
  PD("Wrede died 1906")),
 ("deissmann-licht-vom-osten-1909", "deu", "Adolf Deissmann", ["lichtvomostendas00deis"],
  "Deissmann, Licht vom Osten: das Neue Testament und die neuentdeckten Texte der hellenistisch-römischen Welt (Tübingen, 1908–09)",
  PD("Deissmann died 1937")),
 ("renan-antechrist-1873", "fra", "Ernest Renan", ["lantechrist00renagoog"],
  "Renan, L'Antéchrist (Histoire des origines du christianisme IV; Paris, 1873): Nero and the Apocalypse", PD("Renan died 1892")),
 ("bousset-offenbarung-1906", "deu", "Wilhelm Bousset", ["dieoffenbarungjo0000bous"],
  "Bousset, Die Offenbarung Johannis (Meyer XVI; Göttingen, 1906), the edition between the 1896 and the 1913 seated in 34/10, with the history of interpretation and Nero redivivus",
  PD("Bousset died 1920")),
 ("swete-apocalypse-1906", "grc, eng", "Henry Barclay Swete", ["apocalypseofstj00swet"],
  "Swete, The Apocalypse of St John: the Greek text, with introduction, notes and indices (London, 1906)", PD("Swete died 1917")),
 ("jbl-1881-1921", "eng", "Society of Biblical Literature and Exegesis", JBL,
  "The Journal of the Society of Biblical Literature and Exegesis (1881–88) and the Journal of Biblical Literature (1890–1921), vols 1–40, in the microfilm series the Archive holds (no volume dated 1889). Vols 41–49 (1922–30) are not carried: their editors, George Dahl and Carl H. Kraeling, are not established as more than seventy years dead",
  "Published 1881–1921, public domain; the editors of these volumes, from Frederic Gardiner to Max L. Margolis, all died before 1956."),
 ("znw-1900-1912", "deu", "Erwin Preuschen (ed.)", ZNW,
  "The Zeitschrift für die neutestamentliche Wissenschaft und die Kunde des Urchristentums, ed. E. Preuschen: the ten volumes of 1900–1912 the Archive holds in readable copies",
  PD("Preuschen died 1920")),
 ("enchiridion-biblicum-1927", "lat", "Pontifical Biblical Commission", ["EnchiridionBiblicum1927"],
  "Enchiridion Biblicum: documenta ecclesiastica Sacram Scripturam spectantia (Rome, 1927), from Providentissimus Deus to the Commission's responses",
  PD("An official collection")),
 ("pascendi-lamentabili-1907-francais", "fra", "Pius X; the Holy Office", ["lettre-encyclique-de-notre-tres-saint-pere-le-pape-pie-x-a-lepiscopat-catholique"],
  "Pius X, the encyclical Pascendi dominici gregis on the doctrines of the modernists, with the decree Lamentabili sane exitu (1907), in the French text the Archive holds",
  PD("An official text")),
 ("modernism-loisy-sabatier-1904-1909", "fra", "Alfred Loisy; Paul Sabatier", ["lvangileetlg00loisuoft", "simplesrflexi00lois", "lesmodernistesno00sabauoft"],
  "Loisy, L'Évangile et l'Église (1904 printing), and Simples réflexions sur le décret Lamentabili et l'encyclique Pascendi (1908); Sabatier, Les modernistes (1909)",
  PD("Loisy died 1940, Sabatier 1928")),
 ("irving-catholic-apostolic-1824-1878", "eng", "Edward Irving; the Catholic Apostolic Church", ["babylonandinfid00irvigoog", "frerejameshatleyesq.prophecy.dan.revetc.irvingism.19thcent"],
  "Irving, Babylon and Infidelity Foredoomed (1828), and the Archive's Irvingism collection: Irving's sermons, orations, the Lacunza translation (1827) and the Exposition of the Book of Revelation (1831); the Morning Watch (1829–33); Baxter's Narrative of Facts (1833) on the tongues in Irving's congregation; the trials; the lives (Oliphant, Wilks); the histories of the Catholic Apostolic Church (Miller, 1878); Warfield, Counterfeit Miracles (1918)",
  "Every file carried was published 1824–1918, before 1931: public domain. Not carried from the collection: Stunt (1965), in copyright, and Root (1912), the author's death not established."),
 ("uriah-smith-daniel-revelation-1907", "eng", "Uriah Smith", ["danielrevelation00smit_1"],
  "Smith, Daniel and the Revelation: the response of history to the voice of prophecy (Seventh-day Adventist, the edition of 1907)", PD("Smith died 1903")),
 ("darby-new-testament-1884", "eng", "John Nelson Darby", ["compiled-the-gospels-acts-epistles-and-book-of-revelation-commonly-called-the-new-testament"],
  "Darby, The Gospels, Acts, Epistles, and Book of Revelation: a new translation (London, 1884)", PD("Darby died 1882")),
 ("scofield-reference-bible-1917", "eng", "C. I. Scofield (ed.)", ["scofieldreferenc00unse"],
  "The Scofield Reference Bible, the edition of 1917: the dispensations distinguished", PD("Scofield died 1921")),
 ("the-fundamentals-1910-1917", "eng", "A. C. Dixon, Louis Meyer, R. A. Torrey (eds)",
  ["cu31924031663168", "fundamentalstest0002vari", "fundamentalstest05chic", "fundamentalstest09chic", "fundamentalstest00unse", "fundamentalstest910unse"],
  "The Fundamentals: a testimony to the truth (Chicago, 1910–15), the volumes the Archive holds, with the four-volume reissue of 1917 (vol. 2)",
  PD("Dixon died 1925, Meyer 1913, Torrey 1928")),
 ("princeton-warfield-hodge-1872-1899", "eng", "Charles Hodge; B. B. Warfield", ["systematictheol02hodggoog", "anintroductiont00warfgoog"],
  "Hodge, Systematic Theology (1872), the volume the Archive holds, and Warfield, An Introduction to the Textual Criticism of the New Testament (1899)",
  PD("Hodge died 1878, Warfield 1921")),
 ("holiness-and-pentecost-1908-1923", "eng", "various",
  ["fullblessingpent00murruoft", "bwb_S0-AUM-426", "the-latter-rain-evangel-january-1909", "lookingbackfromb00whitrich", "signswondersgodw0000wood",
   "thisisthatperson00mcphrich", "thisisthatperson0000mcph", "g.t._haywood_-_victim_of_the_flaming_sword"],
  "Murray, The Full Blessing of Pentecost (1908); Barratt, In the Days of the Latter Rain (1909); the Latter Rain Evangel, January 1909; Alma White, Looking Back from Beulah (1910); Woodworth-Etter, Signs and Wonders (1916); McPherson, This Is That (1919 and 1923); Haywood, The Victim of the Flaming Sword (1923)",
  "All published before 1931, public domain; Murray died 1917, Barratt 1940, White 1946, Woodworth-Etter 1924, McPherson 1944, Haywood 1931; the Latter Rain Evangel was edited by W. H. Piper (died 1911)."),
 ("church-of-god-evangel-1910-1922", "eng", "A. J. Tomlinson (ed.); the Church of God (Cleveland, Tennessee)", COGE,
  "The Evening Light and Church of God Evangel, later the Church of God Evangel (Cleveland, Tennessee), the weekly: every issue of 1910–1922 the Archive holds (none for 1911–13). 1923–30 is not carried: the editors after Tomlinson's removal in 1923 are not established",
  "Published 1910–1922 under A. J. Tomlinson's editorship (he died 1943); public domain."),
]

LOCI = {
 "hegel-religionsphilosophie-1832-1840": [("the possibility of a philosophy of religion", "bub_gb_1N3YUcHSN-sC", "die Möglichkeit einer Philoſophie der Religion"),
                                          ("Christ called the Gottmensch in the church", "georgwilhelmfri08hegegoog", "der Kirhe der Gottmenſch genannt worden")],
 "daub-judas-ischariot-1816-1818": [("the title of part 1", "10040253bsb", "Judas Ischariot oder das Böse in Verhältniß zum Guten")],
 "daub-vorlesungen-1834-1838": [("the lectures on dogmatics", "dcarldaubsphilo01daubgoog", "Vorlefungen über die Dogmatik")],
 "marheineke-theologische-vorlesungen-1847": [("the Gottmensch, the identity of both sides", "dphilippmarhein00mattgoog", "oder ber Gottmenſch")],
 "goeschel-beitraege-gottmensch-1838": [("the Gottmensch, with regard to Strauss", "10043318bsb", "von dem Gottmenschen Mit Rücksicht auf Dr. D. F. Strauss Christologie")],
 "strauss-streitschriften-1837-1838": [("Heft 3, the right, the left and the centre", "10944927bsb", "die rechte, die dritte die linke Seite, die zweite aber das Centrum nennen")],
 "feuerbach-wesen-des-christenthums-1841": [("theology long since become anthropology", "10773491bsb", "Theologie iſt laͤngſt zur Anthropologie geworden")],
 "bruno-bauer-synoptiker-1841-1846": [("the preface, self-consciousness", "11116720", "nur im Selbſtbewußtſeyn")],
 "dorner-person-christi-1839-1856": [("the review of Strauss's Leben Jesu", "entwicklungsgesc00dorn", "Leben Jefu) 1835")],
 "baur-1835-1853": [("the Petrine and the Christ party", "paulusderapostel00baur", "die Petriner und Chriſtianer")],
 "wrede-1901-1904": [("the title", "dasmessiasgeheim00wred", "Das Messiasgeheimnis in den Evangelien. Zugleich ein Beitrag zum Verständnis des Markusevangeliums")],
 "deissmann-licht-vom-osten-1909": [("the papyri and the ostraca", "lichtvomostendas00deis", "b) Die Papyri 13 c) Die Ostraka")],
 "renan-antechrist-1873": [("Jesus and Nero, Christ and Antichrist", "lantechrist00renagoog", "Jésus et Néron, le Christ et l'Antéchrist")],
 "bousset-offenbarung-1906": [("Nero redivivus as king of the Jews", "dieoffenbarungjo0000bous", "Nero redivivus wird nad) ihm unter falfchem Namen")],
 "jbl-1881-1921": [("the Society meets, December 1881", "*", "The Society of Biblical Literature and Exegesis met in the Chapel of the Union Theological Seminary")],
 "znw-1900-1912": [("the first volume, Preuschen editor", "*", "herausgegeben von Dr. ERWIN PREUSCHEN Erster Jahrgang")],
 "enchiridion-biblicum-1927": [("Providentissimus Deus, 18 November 1893", "EnchiridionBiblicum1927", "Providentissimus Deus* 18 Nov. 1893")],
 "pascendi-lamentabili-1907-francais": [("the modernist's several persons", "*", "les modernistes assemblent et mélangent pour ainsi dire en eux plusieurs personhages")],
 "modernism-loisy-sabatier-1904-1909": [("Jesus announced the kingdom, and it is the Church that came", "lvangileetlg00loisuoft", "Jésus annonçait le royaume, et c'est lEglise cjui est venue"),
                                        ("the decree Lamentabili", "simplesrflexi00lois", "le texte du décret Lamentabili")],
 "irving-catholic-apostolic-1824-1878": [("speaking with tongues and prophesying", "*", "to gainsay or impede the work of speaking with tongues and prophesying")],
 "uriah-smith-daniel-revelation-1907": [("the mark of the beast", "danielrevelation00smit_1", "them that had received the mark of the beast")],
 "scofield-reference-bible-1917": [("the dispensations distinguished", "scofieldreferenc00unse", "dispensations are distinguished")],
 "the-fundamentals-1910-1917": [("the critics who claim to pass infallibly", "fundamentalstest05chic", "who claim to be able to pass infallibly upon the style and contents of each book of the Bible")],
 "princeton-warfield-hodge-1872-1899": [("Warfield's preface, a primer to the art", "anintroductiont00warfgoog", "a primer to the art of textual criticism rather than to the science")],
 "holiness-and-pentecost-1908-1923": [("Woodworth-Etter, speaking in unknown tongues", "signswondersgodw0000wood", "includ- ing speaking in unknown tongues"),
                                      ("McPherson, the baptism of the Holy Spirit preached", "thisisthatperson0000mcph", "Here he began to preach the baptism of the Holy")],
 "church-of-god-evangel-1910-1922": [("the masthead, Acts 10:46", "*", "For they heard them speak with tongues, and magnify God")],
}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def norm(s):
    return " ".join(unicodedata.normalize("NFC", s).split())


def plain(name):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-")


def seat(n, name, language, author, items, scope, pd):
    d = SEATS / name
    if d.exists():
        shutil.rmtree(d)
    (d / "text").mkdir(parents=True)
    works, origin, files = [], [], []
    for ident in items:
        m = META[ident]
        for fn, _ in m["djvu"]:
            pfn = plain(fn)
            rel = f"original/{ident}/{pfn}"
            (d / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ST / "ia" / ident / fn, d / rel)
            slug = ident if len(m["djvu"]) == 1 else plain(fn[:-len("_djvu.txt")])
            trel = f"text/{slug}.ocr.txt"
            (d / trel).write_text((d / rel).read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n"), encoding="utf-8")
            files += [rel, trel]
            w = {"slug": slug, "work": str(m.get("title")), "volume": m.get("volume"), "date": m.get("date"), "text": trel,
                 "originals": [rel], "lines": (d / trel).read_text(encoding="utf-8").count("\n")}
            if pfn != fn:
                w["served_as"] = fn
            works.append(w)
        origin.append({"source": "Internet Archive", "identifier": ident, "url": f"https://archive.org/details/{ident}",
                       "files": [f for f, _ in m["djvu"]], "catalogue": {k: m.get(k) for k in ("title", "date", "creator", "volume")}})
    (d / "MANIFEST.sha256").write_text("".join(f"{sha(d / r)}  {r}\n" for r in sorted(files)))
    found, missing = [], []
    for label, fs, needle in LOCI.get(name, []):
        texts = [w["text"] for w in works] if fs == "*" else [w["text"] for w in works if w["slug"] == fs]
        hit = [t for t in texts if norm(needle) in norm((d / t).read_text(encoding="utf-8"))]
        (found if hit else missing).append(f"{label} — '{needle}' ({', '.join(hit[:3] or texts[:3])}{' …' if len(hit or texts) > 3 else ''})")
    meta = {"corpus": name, "seat": f"EA-CORPORA-47/{n:02d}", "title": scope, "author": author, "language": language,
            "edition": "; ".join(dict.fromkeys(str(META[i].get("title")) + (f", {META[i].get('volume')}" if META[i].get("volume") else "") + (f" ({str(META[i].get('date'))[:4]})" if META[i].get("date") else "") for i in items)) if len(items) <= 12
                       else f"{len(items)} Archive items, {str(META[items[0]].get('date'))[:4]}–{str(META[items[-1]].get('date'))[:4]} (listed in origin.items)",
            "license": {"payload": pd + " The archive asserts no licence over the payload.", "record": SEAT_REC},
            "origin": {"items": origin, "transport": TRANSPORT},
            "works": {"count": len(works), "units": "one text file per Archive volume, issue or file", "list": works},
            "normalization": NORM_IA, "scope": scope,
            "why_seated": "The intermediary record for the JSNT audit: the formation of New Testament criticism from the split of Hegel's school to 1930, and the churches that formed beside it.",
            "fetched": TODAY, "verified_loci": found, "loci_not_found": missing,
            "loci_note": None if LOCI.get(name) else "No locus read in this seat yet.",
            "lines_total": sum(w["lines"] for w in works),
            "ruling": RULING, "research": RESEARCH, "spine": SPINE, "axn": None,
            "axn_note": "assigned at deposit, derived from MANIFEST.sha256 as for every seat"}
    (d / "source.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{meta['seat']} {name:42} works {len(works):4}  lines {meta['lines_total']:>8}  loci {len(found)}  missing {len(missing)}")
    for m in missing:
        print("   MISSING", m)


if __name__ == "__main__":
    for n, (name, language, author, items, scope, pd) in enumerate(S, 1):
        if ONLY and name not in ONLY:
            continue
        seat(n, name, language, author, items, scope, pd)
