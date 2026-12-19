"""Every Greek and Latin quotation of the essay, checked at its seat or record. python3 rebuild/future-reader/check_quotes.py"""
import pathlib, re, html, unicodedata
R = pathlib.Path(__file__).resolve().parents[2]; C = R / "data/corpora"
N = lambda s: re.sub(r" ([,.;:])", r"\1", re.sub(r"\s+", " ", unicodedata.normalize("NFC", s))).replace("’", "'")
def seat(p): return N((C / p).read_text(encoding="utf-8"))
def rec(n):
    s = (R / f"s/records/{n}/index.html").read_text(encoding="utf-8"); s = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", "", s)
    return N(html.unescape(re.sub(r"<[^>]+>", " ", s)))
NT = "gnt-nestle1904/text/"
CHECKS = [("Rev 1:3", seat(NT+"Rev.txt"), "Μακάριος ὁ ἀναγινώσκων καὶ οἱ ἀκούοντες"), ("Matt 24:15", seat(NT+"Matt.txt"), "ὁ ἀναγινώσκων νοείτω"),
 ("Mark 13:14", seat(NT+"Mark.txt"), "ὁ ἀναγινώσκων νοείτω"),
 ("Rev 2:17", seat(NT+"Rev.txt"), "δώσω αὐτῷ ψῆφον λευκήν, καὶ ἐπὶ τὴν ψῆφον ὄνομα καινὸν γεγραμμένον, ὃ οὐδεὶς οἶδεν εἰ μὴ ὁ λαμβάνων"),
 ("Rev 1:11", seat(NT+"Rev.txt"), "Ὃ βλέπεις γράψον εἰς βιβλίον καὶ πέμψον ταῖς ἑπτὰ ἐκκλησίαις"),
 ("Rev 10:4", seat(NT+"Rev.txt"), "Σφράγισον ἃ ἐλάλησαν αἱ ἑπτὰ βρονταί, καὶ μὴ αὐτὰ γράψῃς"),
 ("2 Cor 12:4", seat(NT+"2Cor.txt"), "ἄρρητα ῥήματα ἃ οὐκ ἐξὸν ἀνθρώπῳ λαλῆσαι"),
 ("Rev 22:10", seat(NT+"Rev.txt"), "Μὴ σφραγίσῃς τοὺς λόγους τῆς προφητείας τοῦ βιβλίου τούτου"),
 ("Gal 4:19", seat(NT+"Gal.txt"), "μέχρις οὗ μορφωθῇ Χριστὸς ἐν ὑμῖν"),
 ("Rev 13:18", seat(NT+"Rev.txt"), "Ὧδε ἡ σοφία ἐστίν. ὁ ἔχων νοῦν ψηφισάτω τὸν ἀριθμὸν τοῦ θηρίου· ἀριθμὸς γὰρ ἀνθρώπου ἐστίν"),
 ("Rev 17:9", seat(NT+"Rev.txt"), "Ὧδε ὁ νοῦς ὁ ἔχων σοφίαν"), ("Rev 13:3", seat(NT+"Rev.txt"), "μίαν ἐκ τῶν κεφαλῶν αὐτοῦ ὡς ἐσφαγμένην εἰς θάνατον"),
 ("Rev 1:13", seat(NT+"Rev.txt"), "ἐν μέσῳ τῶν λυχνιῶν"), ("Rev 1:13b", seat(NT+"Rev.txt"), "ἐνδεδυμένον ποδήρη"),
 ("Rev 1:1", seat(NT+"Rev.txt"), "Ἀποκάλυψις Ἰησοῦ Χριστοῦ"), ("Rev 22:16", seat(NT+"Rev.txt"), "Ἐγὼ Ἰησοῦς"),
 ("HE 3.25.2", seat("eusebius-historia-ecclesiastica-lake/text/historia-ecclesiastica.txt"), "ἐπὶ τούτοις τακτέον, εἴ γε φανείη, τὴν Ἀποκάλυψιν Ἰωάννου"),
 ("HE 3.25.4", seat("eusebius-historia-ecclesiastica-lake/text/historia-ecclesiastica.txt"), "ἡ Ἰωάννου Ἀποκάλυψις, εἰ φανείη· ἥν τινες"),
 ("HE 3.25.4b", seat("eusebius-historia-ecclesiastica-lake/text/historia-ecclesiastica.txt"), "ἀθετοῦσιν, ἕτεροι δὲ ἐγκρίνουσιν τοῖς ὁμολογουμένοις"),
 ("Cat 51.1", seat("catullus/text/Catullus.txt"), "Ille mi par esse deo videtur"), ("Cat 51.2", seat("catullus/text/Catullus.txt"), "ille, si fas est, superare divos"),
 ("#1658 socket", rec(1658), "a socket is a durable distinction in an imperishable substrate whose unresolved relation permits a later intelligence to couple to it"),
 ("#1658 inside", rec(1658), "cannot be completed from inside"), ("#1658 genitive", rec(1658), "ἄνευ τούτου οὐθὲν νοεῖ"),
 ("#1658 joint", rec(1658), "at the joint where the immortal part meets the perishable one"), ("#1658 cut", rec(1658), "one cut seen from its two ends"),
 ("#1658 division", rec(1658), "division lets another intelligence arise inside the maker"), ("#1658 πένητα", rec(1658), "ἐπεὶ καὶ πένητα"),
 ("#1658 subordinator", rec(1658), "a causal subordinator wanting its consequence"),
 ("#1785 position", rec(1785), "a position open to repeated occupation: a reader before the surface the speaker becomes"),
 ("#1785 passes", rec(1785), "passes to the one who sits opposite"),
 ("#1790 Longinus", rec(1790), "The first surviving receiver of the poem's text takes the seat and is the first to fill the socket"),
 ("#1790 Catullus", rec(1790), "fills the edge with otium, then reverses his filling, which preserves the edge for recovery"),
 ("#1790 seats", rec(1790), "themselves seats: a reader sits opposite Socrates as κῆνος sits opposite the voice"),
 ("#1790 276d", rec(1790), "παντὶ τῷ ταὐτὸν ἴχνος μετιόντι"), ("#1790 beautiful", rec(1790), "the beautiful Sappho"),
 ("#1603 positions", rec(1603), "the first person that undertook, the hearers who will pardon the omissions, and the one who asked"),
 ("#1603 art", rec(1603), "the completed art exercising its capacity on the reader"),
 ("#1842 leaf", rec(1842), "ruled and blank: a place for a name, left unprinted, and lined leaves for the reader to fill. The reader who fills them takes the seventh name. It remembers Sappho"),
 ("#1842 thunders", rec(1842), "The sealed thunders, given as withheld words"),
 ("#1839 words", rec(1839), "words that may not be spoken (Rev 10:4"),
 ("#1758 socket", rec(1758), "the socket in philo is the reader supplying the name of the missing referent, jesus"),
 ("#1758 17.2a", rec(1758), "the withheld name as a socket the receiver fills, and the Apocalypse's written name as that socket given"),
 ("#1860 Irenaeus", rec(1860), "sed nihil de eo affirmamus"), ("#1860 names", rec(1860), "ΕΥΑΝΘΑΣ, ΛΑΤΕΙΝΟΣ and ΤΕΙΤΑΝ"),
 ("#1860 Victorinus", rec(1860), "Neronem dicit … hunc ergo deus suscitatum mittere"), ("#1860 label", rec(1860), "sets the raised form over witnesses who give"),
 ("#1846 one book", rec(1846), "It is the one book on both lists, and on each its place is \"if it seems right\": a permission"),
 ("#1836 historical", rec(1836), "Revelation constitutes the historical Jesus"),
 ("#1484 voice", rec(1484), "a voice that survives its flesh by becoming an inscription that constitutes its receiver")]
miss = [k for k, t, q in CHECKS if N(q) not in t]
print(len(CHECKS), "checks;", len(miss), "misses", miss)
