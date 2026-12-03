#!/usr/bin/env python3
"""quotecheck_sc.py — every Greek and Latin quotation in The Second Custody, asserted verbatim against its seat.

    python3 rebuild/second-custody/quotecheck_sc.py [draft]

Text and needle are both Unicode-NFC'd and whitespace-collapsed. Where the seat's OCR differs from the quoted form,
the note says so and the check uses the layer's form (LAYER). Every quotation listed must also appear in the draft.
"""
import glob, pathlib, sys, unicodedata
ROOT = pathlib.Path(__file__).resolve().parents[2]; C = ROOT / "data/corpora"
DRAFT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).parent / "candidate-second-custody-v1.0.md"
N = lambda s: " ".join(unicodedata.normalize("NFC", s).split())
def seat(*globs):
    return N(" ".join(pathlib.Path(f).read_text(encoding="utf-8", errors="ignore") for g in globs for f in glob.glob(str(C / g))))
JOS, HE, IRL = seat("josephus/text/*"), seat("eusebius-historia-ecclesiastica/text/historia-ecclesiastica.txt"), seat("irenaeus-adversus-haereses/text/harvey-*.txt")
Q = [  # (quotation as in the draft, seat text, layer form if different)
 ("βιβλίων ἱερῶν ἔλαβον χαρισαμένου Τίτου", JOS, None),
 ("contemptissimae inertiae", seat("suetonius-claudius-to-domitian/text/suetonius-domitian.txt"), None),
 ("repente ex tenuissima suspicione", seat("suetonius-claudius-to-domitian/text/suetonius-domitian.txt"), None),
 ("ἔγκλημα ἀθεότητος", seat("cassius-dio-boissevain-iii/text/*"), None),
 ("ἔγκλημα ἀθεότητος, ὑφ᾽ ἧς καὶ ἄλλοι ἐς τὰ τῶν Ιουδαίων ἤϑη ἐξοκέλλοντες", seat("cassius-dio-boissevain-iii/text/*"), None),
 ("Stephanus, Domitillae procurator", seat("suetonius-claudius-to-domitian/text/suetonius-domitian.txt"), None),
 ("ἡ παροικοῦσα Ῥώμην", seat("clement-of-rome-greek/text/1-clement.txt"), None),
 ("κατανοήσωμεν τοὺς στρατευομένους τοῖς ἡγουμένοις ἡμῶν", seat("clement-of-rome-greek/text/1-clement.txt"), None),
 ("Καὶ οἱ ἀπόστολοι ἡμῶν ἔγνωσαν διὰ τοῦ κυρίου ἡμῶν Ἰησοῦ Χριστοῦ, ὅτι ἔρις ἔσται ἐπὶ τοῦ ὀνόματος τῆς ἐπισκοπῆς.", seat("clement-of-rome-greek/text/1-clement.txt"), None),
 ("Ἀναλάβετε τὴν ἐπιστολὴν τοῦ μακαρίου Παύλου τοῦ ἀποστόλου", seat("clement-of-rome-greek/text/1-clement.txt"), None),
 ("πέμψει οὖν Κλήμης εἰς τὰς ἔξω πόλεις, ἐκείνῳ γὰρ ἐπιτέτραπται", seat("hermas-pastor/text/hermas-pastor.txt"), None),
 ("ἐν ᾗ ἀνέγνωμεν ὑμῶν τὴν ἐπιστολὴν", HE, None),
 ("ὅπου ἂν φανῇ ὁ ἐπίσκοπος, ἐκεῖ τὸ πλῆθος ἤτω", seat("ignatius-greek/text/ignatius-epistulae.txt"), None),
 ("ἐὰν μὴ ἐν τοῖς ἀρχείοις εὕρω ἐν τῷ εὐαγγελίῳ οὐ πιστεύω", seat("ignatius-greek/text/ignatius-epistulae.txt"), None),
 ("πρόκειται", seat("ignatius-greek/text/ignatius-epistulae.txt"), None),
 ("ἐμοὶ δὲ ἀρχεῖά ἐστιν Ἰησοῦς Χριστός", seat("ignatius-greek/text/ignatius-epistulae.txt"), None),
 ("τὰς ἐπιστολὰς Ἰγνατίου τὰς πεμφθείσας ἡμῖν ὑπ’ αὐτοῦ καὶ ἄλλας, ὅσας εἴχομεν παῤ ἡμῖν, ἐπέμψαμεν ὑμῖν", seat("polycarp-and-martyrium/text/polycarp-philippians.txt"), None),
 ("πᾶς δὲ ἀπόστολος ἐρχόμενος πρὸς ὑμᾶς δεχθήτω ὡς κύριος", seat("didache/text/didache.txt"), None),
 ("Καὶ πάντα προφήτην λαλοῦντα ἐν πνεύματι οὐ πειράσετε οὐδὲ διακρινεῖτε", seat("didache/text/didache.txt"),
  ["Καὶ πάντα προφήτην λαλοῦντα ἐν πνεύματι", "οὐ πειράσετε οὐδὲ διακρινεῖτε"]),  # the layer sets the reference Mt. 12, 31 between them
 ("οὐ πᾶς δὲ ὁ λαλῶν ἐν πνεύματι προφήτης ἐστίν, ἀλλ’ ἐὰν ἔχῃ τοὺς τρόπους κυρίου. ἀπὸ οὖν τῶν τρόπων γνωσθήσεται ὁ ψευδοπροφήτης καὶ ὁ προφήτης.", seat("didache/text/didache.txt"), None),
 ("Χειροτονήσατε οὖν ἑαυτοῖς ἐπισκόπους καὶ διακόνους", seat("didache/text/didache.txt"), None),
 ("ὑμῖν γὰρ λειτουργοῦσι καὶ αὐτοὶ τὴν λειτουργίαν τῶν προφητῶν καὶ διδασκάλων", seat("didache/text/didache.txt"), None),
 ("Cognitionibus de Christianis interfui numquam", seat("pliny-epistulae/text/pliny-epistulae.txt"), None),
 ("non nemo etiam ante viginti", seat("pliny-epistulae/text/pliny-epistulae.txt"), None),
 ("carmenque Christo quasi deo dicere secum invicem", seat("pliny-epistulae/text/pliny-epistulae.txt"), None),
 ("τὴν θαυμαστὴν σοφίαν τῶν χριστιανῶν ἐξέμαθε", seat("lucian-peregrinus-alexander/text/lucianus02luci.ocr.txt"), ["τὴν δαυμαστὴν σοφίαν τῶν χριστιανῶν ἐξέμαϑε"]),
 ("καὶ τῶν βίβλων τὰς μὲν ἐξηγεῖτο καὶ διεσάφει, πολλὰς δὲ αὐτὸς καὶ συνέγραφε", seat("lucian-peregrinus-alexander/text/lucianus02luci.ocr.txt"),
  ["καὶ τῶν βίβλων τὰς , μὲν ἐξηγεῖτο καὶ διεσάφει, πολλὰς δὲ αὐτὸς καὶ συνέγραφε"]),  # the layer has a stray comma
 ("τὰ ἀπομνημονεύματα τῶν ἀποστόλων ἢ τὰ συγγράμματα τῶν προφητῶν ἀναγινώσκεται, μέχρις ἐγχωρεῖ", seat("justin-apologiae/text/justin-apologiae.txt"), None),
 ("ἀνήρ τις, ᾧ ὄνομα Ἰωάννης, εἷς τῶν ἀποστόλων τοῦ Χριστοῦ, ἐν ἀποκαλύψει γενομένῃ αὐτῷ", seat("justin-dialogus/text/dialogus.txt"), None),
 ("in ciuitatem Galilaeae Capharnaum", seat("tertullian-csel/text/tertullian-adv-marcionem.txt"), None),
 ("ἐφόδια πέμπειν", HE, None),
 ("τῶν κυριακῶν", HE, None),
 ("καὶ τῆς ἀποκαλύψεως Ἰωάννου", HE, None),
 ("ἡ γὰρ καθ’ ἡμὰς φιλοσοφία πρότερον μὲν ἐν βαρβάροις ἤκμασεν", HE, None),
 ("οὐδὲ γὰρ πρὸ πολλοῦ χρόνου ἑωράθη", HE, None),
 ("ἔδωκεν ἡμῖν τετράμορφον τὸ εὐαγγέλιον", IRL, None),
 ("Quadriformia autem animalia, et quadriforme Evangelium", IRL, None),
 ("qui solvit Jesum", IRL, ["solvit Jesum"]),  # the layer reads "?qui solvit Jesum"
 ("potentiorem principalitatem necesse est omnem convenire Ecclesiam", IRL, None),
 ("μεγάλα στοιχεῖα κεκοίμηται", HE, None),
 ("ἱερεὺς τὸ πέταλον πεφορηκὼς", HE, None),
 ("ἀκοινωνήτους πάντας ἄρδην τοὺς ἐκεῖσε ἀνακηρύττων ἀδελφούς", HE, None),
 ("Ergo non ad scripturas provocandum est", seat("tertullian-de-praescriptione-1893/text/*"), None),
 ("Mea est possessio, olim possideo, prior possideo, habeo origines firmas ab ipsis auctoribus, quorum fuit res. Ego sum heres apostolorum.", seat("tertullian-de-praescriptione-1893/text/*"), None),
 ("pontifex scilicet maximus, quod est episcopus episcoporum, edicit", seat("tertullian-csel/text/tertullian-de-pudicitia.txt"), None),
 ("διάλεκτον μέντοι καὶ γλῶτταν οὐκ ἀκριβῶς ἑλληνίζουσαν αὐτοῦ βλέπω", HE, None),
 ("διαδοχὴν ἐποιησάμην μέχρις Ἀνικήτου", HE, None),
 ("τοῦ κατὰ σάρκα λεγομένου αὐτοῦ ἀδελφοῦ", HE, ["τοῦ κατὰ σάρκα λεγομένου αὐτοῦ"]),  # the edition's quotation mark falls before ἀδελφοῦ
 ("οὐ γὰρ τὰ ἐκ τῶν βιβλίων", HE, None),
 ("ζώσης φωνῆς καὶ μενούσης", HE, None),
 ("POST ASCENSVM EIVS BEATISSIMVS PETRVS EPISCOPATVM SVSCEPIT", seat("mommsen-chronica-minora-i/text/*"), None),
 ("PER SVCCESSIONEIM DISPOSITVM", seat("mommsen-chronica-minora-i/text/*"), None),
 ("cathedram unicam, quae est prima de dotibus, sedit prior Petrus, cui successit Linus, Lino successit Clemens", seat("optatus-csel-26/text/*"), None),
 ("Siricius, hodie qui noster est socius", seat("optatus-csel-26/text/*"), None),
 ("πεντήκοντα σωμάτια ἐν διφθέραις ἐγκατασκεύοις εὐανάγνωστά τε καὶ πρὸς τὴν χρῆσιν εὐμετακόμιστα", seat("eusebius-vc-pe-de/text/eusebius-vita-constantini.txt"), None),
 ("γράψον εἰς βιβλίον καὶ πέμψον ταῖς ἑπτὰ ἐκκλησίαις", seat("gnt-nestle1904/text/*"), None),
 ("κανόνα τῆς πίστεως ἀκολουθοῦντες", HE, None),
 ("ἐκοινώνησαν ἑαυτοῖς", HE, None),
 ("character corporis Christi secundum successiones episcoporum", IRL, None),
 ("εἴ γε φανείη", HE, None),
 ("ἡ Ἰωάννου Ἀποκάλυψις, εἰ φανείη", HE, None),
]
D = N(DRAFT.read_text(encoding="utf-8"))
bad = 0
for q, text, layer in Q:
    forms = layer or [q]
    miss = [f for f in forms if N(f) not in text]
    if miss: bad += 1; print("NOT IN SEAT:", q, "| missing", miss)
    if N(q) not in D: bad += 1; print("NOT IN DRAFT:", q)
print(f"{len(Q)} quotations; {bad} failure(s)")
sys.exit(1 if bad else 0)
