#!/usr/bin/env python3
"""EA-CORPORA-46, the second-custody corpus: build the seats.

    python3 -I build_seats46.py <stage-dir> <seats-dir> [corpus ...]

<stage-dir> holds what was fetched in session: tei/<key>/<file>.xml (each from raw.githubusercontent.com at the
commit named in tei46.tsv) and ia/<identifier>/<file>_djvu.txt (each from https://archive.org/download/<id>/<file>,
the file named in ia-metadata.json). <seats-dir> is a staging folder while the seating is assembled, data/corpora/
when the operator says seat.

TEI is reduced to plain text by tei_text() of rebuild/corpora/ea-corpora-27/seat.py (the reducer of every TEI seat
since EA-CORPORA-27); the Internet Archive's text layers are kept as served, line endings normalized. Every seat
verifies the loci named in LOCI; a locus not found is recorded, never an error.
"""
import csv, hashlib, json, pathlib, shutil, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[2]
sys.path.insert(0, str(ROOT / "rebuild/corpora/ea-corpora-27")); from seat import tei_text
ST = pathlib.Path(sys.argv[1]); SEATS = pathlib.Path(sys.argv[2]); ONLY = sys.argv[3:]
META = json.loads((H / "ia-metadata.json").read_text(encoding="utf-8"))
TEI = {r[0]: r for r in csv.reader((H / "tei46.tsv").open(encoding="utf-8"), delimiter="\t") if r and not r[0].startswith("#")}
REPO = {"F1K": ("OpenGreekAndLatin", "First1KGreek", "ed91552c52530c8f5a3ddf2dd767e899372a804c", "First Thousand Years of Greek (Open Greek and Latin)"),
        "CGL": ("PerseusDL", "canonical-greekLit", "cc8a039fd0cecbf2d03738b8bf013f0335595303", "Perseus Digital Library, canonical-greekLit"),
        "CLL": ("PerseusDL", "canonical-latinLit", "73723c273e0a3da6189d0fe09c0e6d724d87376b", "Perseus Digital Library, canonical-latinLit"),
        "CSEL": ("OpenGreekAndLatin", "csel-dev", "2813e3a52b4206df0324299e5110e5bd0d95cee4", "Corpus Scriptorum Ecclesiasticorum Latinorum (Open Greek and Latin, csel-dev)")}
TODAY = "2026-12-03"
TRANSPORT = "in-session fetch (Transport D); No-Double-Draw"
RULING = ("Lee Sharks, 2026-12-03 EST: 13:13, \"standalone on the second custody, altho it can be a Wells piece, too - this is "
          "about projection of a narrative, i.e. historical narrative, rather than fictiveness or speculation\"; 13:15, \"lets gather "
          "up what we need for the seating - gather more rather than less, we like a comprehensive library\"; the standing rule for "
          "originals-library seatings, 2026-10-18: \"original language where available always\".")
RESEARCH = {"study": "Sparrow Wells, The Second Custody: How the Books Came to Be Held (working title; a standalone narrative, not yet drafted)",
            "for": "the history the received account projects onto the books, from the Flavian household and the letters from Rome to "
                   "the Roman list and Constantine's copies: who held the books, by what office, and how the holding was narrated"}
SPINE = "EA-CORPORA-46 (assembled 2026-12-03, not seated, not deposited)"
SEAT_REC = "CC-BY-4.0 applies to this seat record only."
NORM_TEI = ("Originals as fetched under original/<repository>/, pinned to the commit named in origin.items. text/<slug>.txt is the TEI "
            "reduced to plain text by seat.py (rebuild/corpora/ea-corpora-27), notes and apparatus dropped, divisions kept. No text "
            "was corrected by hand.")
NORM_IA = ("The Internet Archive's own text layer (_djvu.txt) as served, under original/<identifier>/, copied to text/<identifier>.ocr.txt "
           "with line endings normalized. The scan is held by reference at its Archive URL and not copied. No text was corrected "
           "by hand; the loci keep the OCR's readings.")
TEI_LIC = "The TEI is {src}'s, CC BY-SA 4.0, redistributed under the same licence and attributed."

# number, corpus, language, author, items (TEI keys or IA identifiers), scope, payload licence (the edition's status)
S = [
 ("cassius-dio-boissevain-iii", "grc", "Cassius Dio", ["ia:cassii-dionis-historiarum-romanarum-quae-supersunt-3"],
  "Cassius Dio, Historiae Romanae, ed. U. P. Boissevain, vol. III (books 61–80 in the epitomes), with the epitome of 67.14: Flavius Clemens, Domitilla and the charge of ἀθεότης",
  "Boissevain's edition (Berlin, 1901; Boissevain died 1927) is public domain."),
 ("suetonius-claudius-to-domitian", "lat", "Suetonius", ["suetonius-claudius", "suetonius-nero", "suetonius-vespasian", "suetonius-titus", "suetonius-domitian"],
  "Suetonius, the lives from Claudius to Domitian (Claudius, Nero, Vespasian, Titus, Domitian), ed. M. Ihm (Teubner, 1908): Chrestus, the Christiani, Flavius Clemens",
  "Ihm's edition (Leipzig, 1908; Ihm died 1913) is public domain."),
 ("clement-of-rome-greek", "grc", "Clement of Rome; works under his name", ["1-clement", "2-clement", "clement-tlg003"],
  "1 Clement and 2 Clement (ed. K. Lake, 1912), and the Epistle of Peter to James that opens the Clementine Homilies (ed. A. Schwegler, 1847)",
  "Lake's text (1912; Lake died 1946) and Schwegler's (1847) are public domain."),
 ("ignatius-greek", "grc", "Ignatius of Antioch", ["ignatius-epistulae", "ignatius-epistulae-interpolatae"],
  "The seven letters of Ignatius (ed. K. Lake, 1912), and the long recension with the spurious letters (ed. F. X. Funk and F. Diekamp, 1913)",
  "Lake's text (1912; died 1946) and Funk–Diekamp (1913; Funk died 1907, Diekamp 1943) are public domain."),
 ("polycarp-and-martyrium", "grc", "Polycarp; the church of Smyrna", ["polycarp-philippians", "martyrium-polycarpi"],
  "Polycarp to the Philippians (ed. K. Lake, 1912), with the collection of Ignatius' letters it sends, and the Martyrdom of Polycarp (ed. Lake, 1917)",
  "Lake's text (1912, 1917; died 1946) is public domain."),
 ("hermas-pastor", "grc", "Hermas", ["hermas-pastor"],
  "The Shepherd of Hermas (ed. K. Lake, 1917), with Vis. 2.4.3: Clement charged with sending to the cities abroad",
  "Lake's text (1917; died 1946) is public domain."),
 ("didache", "grc", "anonymous", ["didache"],
  "The Didache, the Teaching of the Twelve Apostles (ed. K. Lake, 1912): the church order, its apostles and prophets, and the instruction on whom to receive",
  "Lake's text (1912; died 1946) is public domain."),
 ("barnabas", "grc", "under Barnabas' name", ["barnabas"],
  "The Epistle of Barnabas (ed. K. Lake, 1912)", "Lake's text (1912; died 1946) is public domain."),
 ("lightfoot-apostolic-fathers-1889-1890", "grc, lat, eng", "J. B. Lightfoot (ed.)",
  ["ia:apostolicfathers0101clem", "ia:apostolicfathers0102clem", "ia:apostolicfathers0201clem", "ia:p2apostolicfathe02clemuoft", "ia:apostolicfathep2v3clemuoft"],
  "Lightfoot, The Apostolic Fathers, Part I: S. Clement of Rome (2 vols, 1890), with the essay on Flavius Clemens and Domitilla, and Part II: S. Ignatius, S. Polycarp (3 vols, 1889)",
  "Lightfoot died 1889; the printings of 1889–1890 are public domain."),
 ("lightfoot-harmer-apostolic-fathers-1891", "grc, eng", "J. B. Lightfoot and J. R. Harmer (eds)", ["ia:apostolicfathers00lighuoft"],
  "Lightfoot and Harmer, The Apostolic Fathers (1891): the texts in one volume, with Papias' fragments and the Epistle to Diognetus",
  "Lightfoot died 1889, Harmer 1944; the printing of 1891 is public domain."),
 ("funk-patres-apostolici-1901", "grc, lat", "F. X. Funk (ed.)", ["ia:patresapostolic00piongoog", "ia:patres-apostolici"],
  "Funk, Patres apostolici (Tübingen, 1901): vol. 1, and a second copy of both volumes (Funk1, Funk2), the texts with the Latin facing",
  "Funk died 1907; the printing of 1901 is public domain."),
 ("pliny-epistulae", "lat", "Pliny the Younger", ["pliny-epistulae", "ia:epistularumlibr00plingoog"],
  "Pliny's letters, with Book 10 and the letter on the Christians (10.96) and Trajan's reply (10.97): the Perseus TEI, and Keil's edition (Leipzig, 1886)",
  "Keil's edition (1886; Keil died 1894) is public domain; the Perseus TEI does not name its source edition."),
 ("lucian-peregrinus-alexander", "grc", "Lucian", ["ia:lucianus01luci", "ia:lucianus02luci", "lucian-alexander"],
  "Lucian, ed. I. Bekker (Leipzig, 1853, 2 vols), with the Peregrinus (the Christians of Palestine and their books, 11–16) and the Alexander (Pontus 'full of Christians', 25, 38); the Alexander also in Harmon's text (Loeb IV, 1925)",
  "Bekker's edition (1853; Bekker died 1871) and Harmon's vol. IV (1925; Harmon died 1950) are public domain. The Perseus Peregrinus (Harmon, Loeb V, 1936) is not carried: published after 1930."),
 ("marcus-aurelius-ad-se-ipsum", "grc", "Marcus Aurelius", ["marcus-aurelius"],
  "Marcus Aurelius, Ad se ipsum, ed. J. H. Leopold (Teubner, 1908), with 11.3 on the Christians", "Leopold's edition (1908) is public domain."),
 ("justin-apologiae", "grc", "Justin", ["justin-apologiae"],
  "Justin, the two Apologies, ed. G. Rauschen (Florilegium Patristicum 2, 1911): the memoirs of the apostles read with the prophets (1 Apol. 67) (the Dialogue is seat 34/03)",
  "Rauschen's edition (1911; Rauschen died 1917) is public domain."),
 ("tatian-oratio", "grc", "Tatian", ["tatian-oratio"], "Tatian, Oratio ad Graecos, ed. J. C. T. Otto (Corpus apologetarum 6, 1851)",
  "Otto's edition (1851; Otto died 1897) is public domain."),
 ("athenagoras", "grc", "Athenagoras", ["athenagoras-legatio", "athenagoras-resurrectione"],
  "Athenagoras, Legatio and De resurrectione (ed. F. A. March and W. B. Owen, New York, 1876)", "The edition of 1876 is public domain."),
 ("theophilus-ad-autolycum", "grc", "Theophilus of Antioch", ["theophilus-autolycum"],
  "Theophilus, Ad Autolycum, ed. J. C. T. Otto (Corpus apologetarum 8, 1861)", "Otto's edition (1861; died 1897) is public domain."),
 ("minucius-felix-csel-02", "lat", "Minucius Felix; Firmicus Maternus", ["minucius-csel-02"],
  "CSEL 2 (ed. K. Halm, 1867): Minucius Felix, Octavius, with Firmicus Maternus, De errore profanarum religionum", "Halm's edition (1867; Halm died 1882) is public domain."),
 ("routh-reliquiae-sacrae-1846", "grc, lat", "M. J. Routh (ed.)",
  ["ia:reliquiaesacrae07routgoog", "ia:reliquiaesacrae06routgoog", "ia:reliquiaesacrae08routgoog", "ia:reliquiaesacraes04rout", "ia:reliquiaesacrae02routgoog"],
  "Routh, Reliquiae sacrae, the second edition (Oxford, 1846–48), five volumes, one copy of each as identified by its running heads: I (Papias, Hegesippus, Melito, Dionysius of Corinth, Polycrates), II, III, IV, V",
  "Routh died 1854; the printings of 1846–48 are public domain."),
 ("clement-of-alexandria", "grc", "Clement of Alexandria",
  ["clement-alexandria-protrepticus", "clement-alexandria-paedagogus", "clement-alexandria-stromateis", "clement-alexandria-tlg005", "clement-alexandria-tlg006", "clement-alexandria-tlg007"],
  "Clement of Alexandria, ed. O. Stählin (GCS, 1905–09): Protrepticus, Paedagogus, Stromateis, Eclogae propheticae, Quis dives salvetur, Excerpta ex Theodoto",
  "Stählin's edition (1905–09; Stählin died 1949) is public domain."),
 ("origen-contra-celsum", "grc", "Origen", ["origen-contra-celsum"], "Origen, Contra Celsum, ed. P. Koetschau (GCS, 1899)",
  "Koetschau's edition (1899; died 1939) is public domain."),
 ("hippolytus-refutatio", "grc", "Hippolytus", ["hippolytus-refutatio"], "Refutatio omnium haeresium, ed. P. Wendland (GCS, 1916)",
  "Wendland's edition (1916; Wendland died 1915) is public domain."),
 ("tertullian-csel", "lat", "Tertullian",
  ["tertullian-adv-marcionem", "tertullian-adv-valentinianos", "tertullian-adv-praxean", "tertullian-ad-nationes", "tertullian-de-pudicitia", "tertullian-scorpiace", "tertullian-carnis-resurrectione"],
  "Tertullian from CSEL 20 (Reifferscheid and Wissowa, 1890) and 47 (Kroymann, 1906): Adversus Marcionem, Adversus Valentinianos, Adversus Praxean, Ad nationes, De pudicitia, Scorpiace, De carnis resurrectione",
  "Reifferscheid–Wissowa (1890; died 1887 and 1931) and Kroymann (1906; died 1951) are public domain."),
 ("tertullian-de-praescriptione-1893", "lat", "Tertullian", ["ia:depraescription00tertgoog"],
  "Tertullian, De praescriptione haereticorum, Ad martyras, Ad Scapulam (1893): who may read the scriptures, and whose they are",
  "The printing of 1893 is public domain."),
 ("tertullian-oehler-1853-1854", "lat", "Tertullian; F. Oehler (ed.)",
  ["ia:quintiseptimiifl0001fanc", "ia:quintiseptimiifl0003fran", "ia:quaesupersuntom01oehlgoog", "ia:quintiseptimiif04tertgoog", "ia:quaesupersuntom00oehlgoog"],
  "Oehler, Tertulliani quae supersunt omnia (Leipzig, 1853–54): tom. I (quintiseptimiifl0001fanc); tom. II (quaesupersuntom00oehlgoog, with De praescriptione, Adversus Marcionem, Adversus Valentinianos and Adversus Praxean, identified by content at v1.1); tom. III (quintiseptimiifl0003fran and quaesupersuntom01oehlgoog); and one copy the catalogue does not number (quintiseptimiif04tertgoog)",
  "Oehler died 1904; the printings of 1853–54 are public domain."),
 ("tertullian-migne-pl2", "lat", "Tertullian", ["ia:patrologiaecursu0002mign"], "Patrologia Latina 2 (Migne, 1844): Tertullian, the second volume",
  "The printing of 1844 is public domain."),
 ("cyprian-csel-03", "lat", "Cyprian", ["cyprian-csel-03-1", "cyprian-csel-03-2", "cyprian-csel-03-3"],
  "Cyprian, CSEL 3.1–3.3 (ed. W. Hartel, 1868–71): the treatises, among them De catholicae ecclesiae unitate, the letters, and the works under his name",
  "Hartel's edition (1868–71; Hartel died 1907) is public domain."),
 ("eusebius-vc-pe-de", "grc", "Eusebius", ["eusebius-vita-constantini", "eusebius-praeparatio", "eusebius-demonstratio"],
  "Eusebius, Vita Constantini (ed. I. A. Heikel, 1902), with 4.36, the fifty copies; Praeparatio and Demonstratio evangelica (ed. W. Dindorf, 1867) (the Historia ecclesiastica is seat 34/01)",
  "Heikel (1902; died 1926) and Dindorf (1867; died 1883) are public domain."),
 ("lactantius", "lat", "Lactantius", ["lactantius-mortibus", "lactantius-csel-19", "lactantius-csel-27"],
  "Lactantius, De mortibus persecutorum, and CSEL 19 and 27 (ed. S. Brandt and G. Laubmann, 1890–97): the Divinae institutiones and the shorter works",
  "Brandt–Laubmann (1890–97; Brandt died 1938, Laubmann 1896) is public domain."),
 ("optatus-csel-26", "lat", "Optatus of Milevis", ["optatus-csel-26"],
  "Optatus, Contra Parmenianum Donatistam, with the appendix of documents, CSEL 26 (ed. K. Ziwsa, 1893): the Roman list from Peter (2.3)",
  "Ziwsa's edition (1893) is public domain."),
 ("duchesne-liber-pontificalis-i", "lat, fra", "L. Duchesne (ed.)", ["ia:duchesne01"],
  "Duchesne, Le Liber pontificalis, I (Paris, 1886): the text, the catalogues and the commentary", "Duchesne died 1922; the printing of 1886 is public domain."),
 ("mommsen-chronica-minora-i", "lat", "Th. Mommsen (ed.)", ["ia:chronicaminorasa09momm"],
  "Mommsen, Chronica minora I (MGH AA IX, 1892): the Chronograph of 354, with the Liberian catalogue of the Roman bishops",
  "Mommsen died 1903; the printing of 1892 is public domain."),
 ("lipsius-chronologie-1869", "deu", "R. A. Lipsius", ["ia:chronologiederr00lipsgoog"],
  "Lipsius, Chronologie der römischen Bischöfe bis zur Mitte des vierten Jahrhunderts (Kiel, 1869)", "Lipsius died 1892; the printing of 1869 is public domain."),
 ("harnack-altchristliche-litteratur-1893", "deu", "A. Harnack", ["ia:geschichtederalt0001harn_a8t0", "ia:p1geschichtedera02harnuoft", "ia:p2geschichtedera02harnuoft"],
  "Harnack, Geschichte der altchristlichen Litteratur bis Eusebius (Leipzig, 1893–1904): I, Die Überlieferung und der Bestand, and II.1–2, Die Chronologie",
  "Harnack died 1930; the printings of 1893–1904 are public domain."),
 ("zahn-geschichte-kanons-1888-1892", "deu", "Th. Zahn", ["ia:geschichtedesneu0000zahn", "ia:geschichtedesneu0002zahn", "ia:p1geschichtedesn02zahnuoft"],
  "Zahn, Geschichte des neutestamentlichen Kanons (Erlangen, 1888–92), the Archive's copies as catalogued",
  "Zahn died 1933; the printings of 1888–92 are public domain."),
]

LOCI = {  # corpus: [(label, file-slug, needle)] — the needle searched whitespace-normalized in that text file
 "cassius-dio-boissevain-iii": [("67.14, Flavius Clemens", "*", "Κλήμεντα"), ("67.14, Domitilla", "*", "Δομιτίλλαν"), ("67.14, the charge", "*", "ἀθεότητος")],
 "suetonius-claudius-to-domitian": [("Claudius 25.4, Chrestus", "suetonius-claudius", "Chresto"), ("Nero 16.2, the Christiani", "suetonius-nero", "Christiani"),
                                    ("Domitian 15.1, Flavius Clemens", "suetonius-domitian", "Clementem"), ("Domitian 17.1, Domitilla", "suetonius-domitian", "Domitill")],
 "clement-of-rome-greek": [("1 Clem. 47.1, Paul's letter taken up", "1-clement", "Ἀναλάβετε τὴν ἐπιστολὴν τοῦ μακαρίου Παύλου")],
 "ignatius-greek": [("the bishop, through the letters", "ignatius-epistulae", "ἐπισκόπ")],
 "polycarp-and-martyrium": [("Phil. 13.2, the letters of Ignatius sent", "polycarp-philippians", "ἐπιστολὰς Ἰγνατίου")],
 "hermas-pastor": [("Vis. 2.4.3, Clement and the cities abroad", "hermas-pastor", "πέμψει οὖν Κλήμης εἰς τὰς ἔξω πόλεις, ἐκείνῳ γὰρ ἐπιτέτραπται")],
 "didache": [("2.1, the second commandment of the teaching", "didache", "Δευτέρα δὲ ἐντολὴ τῆς διδαχῆς"), ("11, the apostles and prophets", "didache", "προφήτ")],
 "barnabas": [("4.3, the writing of Enoch", "barnabas", "περὶ οὖ γέγραπται, ὡς Ἐνὼχ")],
 "marcus-aurelius-ad-se-ipsum": [("11.3, as the Christians", "marcus-aurelius", "ὡς οἱ Χριστιανοί")],
 "athenagoras": [("Legatio, the address to Marcus Aurelius and Commodus", "athenagoras-legatio", "Αὐτοκράτορσιν Μάρκῳ Αὐρηλίῳ Ἀντωνίνῳ καὶ Λουκίῳ Αὐρηλίῳ Κομμόδῳ")],
 "tatian-oratio": [("18, Justin named", "tatian-oratio", "ὁ θαυμασιώτατος Ἰουστῖνος")],
 "theophilus-ad-autolycum": [("2.22, John named", "theophilus-autolycum", "ἐξ ὧν Ἰωάννης λέγει")],
 "clement-of-alexandria": [("Strom. 4.17, Clement of Rome's letter named", "clement-alexandria-stromateis", "ὁ Κλήμης ἐν τῇ πρὸς Κορινθίους ἐπιστολῇ")],
 "hippolytus-refutatio": [("9, Callistus", "hippolytus-refutatio", "Καὶ πῶς Κάλλιστος")],
 "optatus-csel-26": [("2.3, the one chair and its list", "optatus-csel-26", "sedit prior Petrus, cui successit Linus, Lino successit Clemens")],
 "cyprian-csel-03": [("De unitate 4, on one he builds the church", "cyprian-csel-03-1", "super unum aedificat ecclesiam")],
 "duchesne-liber-pontificalis-i": [("the catalogues compared, Peter to Clement", "duchesne01", "Petrus ann. XXV")],
 "lightfoot-harmer-apostolic-fathers-1891": [("the contents, Diognetus and Papias", "apostolicfathers00lighuoft", "the Epistle to Diognetus")],
 "lightfoot-apostolic-fathers-1889-1890": [("Part I, Flavius Clemens", "apostolicfathers0101clem", "Flavius Clemens"), ("Part I, Domitilla", "apostolicfathers0101clem", "Domitilla")],
 "pliny-epistulae": [("10.96, the hymn to Christ", "pliny-epistulae", "carmenque Christo quasi deo"), ("10.96, twenty years before", "pliny-epistulae", "ante viginti"),
                     ("10.96 in Keil", "epistularumlibr00plingoog", "Christo quasi deo")],
 "lucian-peregrinus-alexander": [("Peregrinus 11, the wisdom of the Christians", "lucianus02luci", "σοφίαν τῶν χριστιανῶν"),
                                 ("Peregrinus 11, the books", "lucianus02luci", "καὶ τῶν βίβλων τὰς"),
                                 ("Alexander 25, Pontus full of Christians", "lucianus02luci", "χριστιανῶν τὸν Πόντον")],
 "justin-apologiae": [("1 Apol. 67.3, the memoirs and the prophets", "justin-apologiae", "τὰ ἀπομνημονεύματα τῶν ἀποστόλων ἢ τὰ συγγράμματα τῶν προφητῶν ἀναγινώσκεται")],
 "routh-reliquiae-sacrae-1846": [("vol. I, Papias", "reliquiaesacrae07routgoog", "PAPIAS"), ("vol. I, Hegesippus", "reliquiaesacrae07routgoog", "HEGESIPP")],
 "tertullian-csel": [("Adv. Marc. 4.7, Capharnaum", "tertullian-adv-marcionem", "in ciuitatem Galilaeae Capharnaum"), ("De pud. 1.6, the edict", "tertullian-de-pudicitia", "pontifex scilicet maximus"), ("De pud. 1.6, bishop of bishops", "tertullian-de-pudicitia", "episcopus episcoporum")],
 "tertullian-de-praescriptione-1893": [("the incipit", "depraescription00tertgoog", "praesentium temporum")],
 "eusebius-vc-pe-de": [("VC 4.36, the fifty copies", "eusebius-vita-constantini", "πεντήκοντα σωμάτια ἐν διφθέραις")],
 "mommsen-chronica-minora-i": [("the Liberian catalogue, its heading", "chronicaminorasa09momm", "BEATISSIMVS PETRVS EPISCOPATVM SVSCEPIT"),
                               ("the Liberian catalogue, the succession", "chronicaminorasa09momm", "PER SVCCESSIONEIM DISPOSITVM")],
}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def norm(s):  # NFC first: the TEI and the needles may compose the same accents differently (oxia, tonos)
    return " ".join(unicodedata.normalize("NFC", s).split())


def seat(n, name, language, author, items, scope, pd):
    d = SEATS / name
    if d.exists():
        shutil.rmtree(d)
    (d / "text").mkdir(parents=True)
    works, origin, tei_srcs, files = [], [], set(), []
    for it in items:
        if it.startswith("ia:"):
            ident = it[3:]; m = META[ident]
            for fn, _ in m["djvu"]:
                rel = f"original/{ident}/{fn}"
                (d / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ST / "ia" / ident / fn, d / rel)
                slug = ident if len(m["djvu"]) == 1 else fn[:-len("_djvu.txt")]
                trel = f"text/{slug}.ocr.txt"
                (d / trel).write_text((d / rel).read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n"), encoding="utf-8")
                files += [rel, trel]
                works.append({"slug": slug, "work": str(m.get("title")), "volume": m.get("volume"), "date": m.get("date"), "text": trel,
                              "originals": [rel], "lines": (d / trel).read_text(encoding="utf-8").count("\n")})
            origin.append({"source": "Internet Archive", "identifier": ident, "url": f"https://archive.org/details/{ident}",
                           "files": [f for f, _ in m["djvu"]], "catalogue": {k: m.get(k) for k in ("title", "date", "creator", "volume")}})
        else:
            key, _, ck, path, wauthor, work = TEI[it]
            org, repo, commit, src = REPO[ck]
            fn = pathlib.Path(path).name
            rel = f"original/{repo}/{path}"
            (d / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ST / "tei" / key / fn, d / rel)
            trel = f"text/{key}.txt"
            (d / trel).write_text(tei_text(d / rel), encoding="utf-8")
            files += [rel, trel]; tei_srcs.add(src)
            works.append({"slug": key, "work": f"{wauthor}, {work}", "text": trel, "originals": [rel],
                          "lines": (d / trel).read_text(encoding="utf-8").count("\n")})
            origin.append({"url": f"https://raw.githubusercontent.com/{org}/{repo}/{commit}/{path}", "source": src,
                           "repository": f"https://github.com/{org}/{repo}", "commit": commit, "file": path})
    (d / "MANIFEST.sha256").write_text("".join(f"{sha(d / r)}  {r}\n" for r in sorted(files)))
    found, missing = [], []
    for label, fs, needle in LOCI.get(name, []):
        texts = [w["text"] for w in works] if fs == "*" else [w["text"] for w in works if w["slug"] == fs]
        hit = [t for t in texts if norm(needle) in norm((d / t).read_text(encoding="utf-8"))]
        (found if hit else missing).append(f"{label} — '{needle}' ({', '.join(hit or texts)})")
    lic = pd + ("" if not tei_srcs else " " + " ".join(TEI_LIC.format(src=s) for s in sorted(tei_srcs)))
    lic += " The archive asserts no licence over the payload."
    meta = {"corpus": name, "seat": f"EA-CORPORA-46/{n:02d}", "title": scope, "author": author, "language": language,
            "edition": "; ".join(w["work"] + (f", {w['volume']}" if w.get("volume") else "") + (f" ({str(w['date'])[:4]})" if w.get("date") else "") for w in works),
            "license": {"payload": lic, "record": SEAT_REC},
            "origin": {"items": origin, "transport": TRANSPORT},
            "works": {"count": len(works), "units": "one text file per TEI work or per Archive volume", "list": works},
            "normalization": " ".join(x for x, c in ((NORM_TEI, tei_srcs), (NORM_IA, any(i.startswith("ia:") for i in items))) if c),
            "scope": scope,
            "why_seated": "The second custody: how the books came to be held, from the Flavian household to Constantine's copies, for Sparrow Wells, The Second Custody.",
            "fetched": TODAY, "verified_loci": found, "loci_not_found": missing,
            "loci_note": None if LOCI.get(name) else "No locus read in this seat yet.",
            "lines_total": sum(w["lines"] for w in works),
            "ruling": RULING, "research": RESEARCH, "spine": SPINE, "axn": None,
            "axn_note": "assigned at deposit, derived from MANIFEST.sha256 as for every seat"}
    (d / "source.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{meta['seat']} {name:40} works {len(works):2}  lines {meta['lines_total']:>8}  loci {len(found)}  missing {len(missing)}")
    for m in missing:
        print("   MISSING", m)


for n, (name, language, author, items, scope, pd) in enumerate(S, 1):
    if ONLY and name not in ONLY:
        continue
    seat(n, name, language, author, items, scope, pd)
