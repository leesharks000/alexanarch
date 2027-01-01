"""The composed objects of the /non row aristotle-theophrastus-seam (2027-01-01): the knowledge object (witness case,
rho = constructs, as at Theophrastus, Appendix C of #1726), with the wiki layer (sections, links, images; v0.11 draft
§4.14), the compression P, the field-only KO_B and P_B, and the translation table with its receiving texts. Written from
the ledgers (claims.py); the transcript read only for T's claims, the alignment and the delta."""

WP = "https://en.wikipedia.org/wiki/"
AX = "https://www.alexanarch.org/"
SEP = "https://plato.stanford.edu/entries/theophrastus/"
CAPU = AX + "captures/"

SENSES = [
    "The seam",                                   # 0
    "The hinge in the Metaphysics",               # 1
    "The received reading of the same pages",     # 2
    "The division by name",                       # 3
    "The catalogues and the transmission",        # 4
    "Where the second name enters",               # 5
    "The persons the receiving texts describe",   # 6
    "What the instruments measure",               # 7
    "Bounds and falsifiers",                      # 8
    "Composition at the seam",                    # 9
]
FORMS = {8: "list"}

def L(text, href, title=None):
    d = {"text": text, "href": href}
    if title: d["title"] = title
    return d

# (sense index, text, claims, links)
KO = [
 (0, "The Aristotle–Theophrastus seam is the place where one continuous inquiry is divided by name: at the short Metaphysics transmitted under Theophrastus's name, whose sixth and seventh sections write the hinge of Aristotle's Metaphysics Λ from inside, the name at the head of the roll changes while the inquiry runs on.",
  ["D1588-02", "D1583-02", "D1583-04", "F33"],
  [L("Aristotle's Metaphysics Λ", WP + "Metaphysics_(Aristotle)", "Metaphysics (Aristotle) — Wikipedia")]),
 (0, "The name of the place is the archive's, from Aristotelian or Theophrastan: The Hinge in Theophrastus's Metaphysics and the Division of One Work by Name (#1583, September 2026), which reads one continuous text across the seam; the received account has no article or term for it, and holds the line between the two corpora as the line between two authors, Theophrastus being Aristotle's close colleague and successor as head of the Lyceum.",
  ["F32", "F36", "D1583-13", "F57", "F22", "F6"],
  [L("Lyceum", WP + "Lyceum_(classical)", "Lyceum (classical) — Wikipedia")]),
 (0, "On the archive's reading the surviving corpora under the two names do not support treating the names as two distinct author-variables, the inherited distinction describing a naming and transmission structure before it describes two authors; two historical persons are not denied, and the count of makers is open because uncounted.",
  ["D1588-01", "D1588-04", "V1-01", "D1588-05"],
  [L("two distinct author-variables", AX + "s/records/1588/", "Aristotle and Theophrastus ≠ Two Distinct Authors (#1588)")]),
 (1, "The hinge reads μέχρι μὲν δὴ τούτων οἷον ἄρτιος ὁ λόγος … τὸ δὲ μετὰ ταῦτ᾽ ἤδη λόγου δεῖται πλείονος περὶ τῆς ἐφέσεως, ποία καὶ τίνων: up to this point the account is, as it were, complete, and what comes after now requires more argument, concerning the desire, of what kind and of what things.",
  ["F47", "F48", "D1583-16"],
  [L("μέχρι μὲν δὴ τούτων οἷον ἄρτιος ὁ λόγος", AX + "data/corpora/theophrastus/text/tlg006.txt", "Theophrastus, Metaphysics, as seated (First1KGreek tlg0093.tlg006)")]),
 (1, "The sentence has the form by which Λ moves between its own chapters, and Λ 8 opens on the question the fragment names next: πότερον δὲ μίαν θετέον τὴν τοιαύτην οὐσίαν ἢ πλείους, καὶ πόσας, δεῖ μὴ λανθάνειν.",
  ["D1583-17", "F50"],
  [L("πότερον δὲ μίαν θετέον τὴν τοιαύτην οὐσίαν ἢ πλείους", AX + "data/corpora/aristotle/text/tlg025-Metaphysics.txt", "Aristotle, Metaphysics, as seated")]),
 (1, "The sections that follow contest Λ 8's count of the spheres in Λ 8's own terms, τὸ δὲ κατὰ τὸ πλῆθος τῶν σφαιρῶν τῆς αἰτίας μείζονα ζητεῖ λόγον· οὐ γὰρ ὅ γε τῶν ἀστρολόγων, refusing by name the method Λ used, and the questions land on Λ 10's unresolved aporiai in Λ 10's own word, the episodic (ἐπεισοδιώδη τὴν τοῦ παντὸς οὐσίαν ποιοῦσιν).",
  ["F49", "D1602-01", "D1583-03", "F51"], []),
 (1, "No marker of a second person stands at the hinge: no φησί, no ἐκεῖνος, no \"he says\" against \"I ask\".", ["D1583-07"], []),
 (1, "The facing edition under the name Sigil reads the fragment's demands as a specification stated early, compactly and once, which Λ fills; the line's reading tests put the same seam in both orders of method, and the order of argument is not settled by a reader's sense of it either.",
  ["D1597-01", "D1834-03"], [L("facing edition", AX + "s/records/1597/", "The Metaphysics of Sigil II (#1597)")]),
 (2, "The received account reads the same pages as a pupil's questions about a master's theology, aporiai addressed from outside to the doctrine of Λ: the Metaphysics, or On First Principles, is held an integral and independent work, most probably written during Theophrastus's stay in Assos or at the latest at the beginning of Aristotle's final stay in Athens, commenting chiefly on book Lambda in ignorance of the central and latest books, its aporetic character compared with Metaphysics B.",
  ["D1583-01", "F15", "F16", "F17"],
  [L("On First Principles", SEP, "Theophrastus — Stanford Encyclopedia of Philosophy")]),
 (2, "On that account Theophrastus was doubtful of Aristotle's teleology, preferred to develop the difficulties more than to solve them, and placed the cause of the heavens' motion in the heavens themselves, abandoning the Prime Unmoved Mover, though it has also been argued that the point was to supplement the postulate.",
  ["F28", "F3", "F29", "F18", "F19"],
  [L("Prime Unmoved Mover", WP + "Unmoved_mover", "Unmoved mover — Wikipedia")]),
 (2, "The archive reads the received account as conceding that the fragment continues Λ's inquiry, and as holding that the change of name marks a change of hand, which the page does not show.",
  ["D1583-10", "D1583-07"], []),
 (3, "Three readings of the division are weighed: a change of person, a librarian's partition, and an author's own editorial division of the work at the seam of named authorial function.",
  ["D1583-05"], []),
 (3, "The seam's placement, at the very sentence where the account changes status from complete to needing-more, discriminates against the librarian and for the author; between person and function the page cannot decide, and the paper claims continuity of the inquiry and asserts nothing about dates or hands.",
  ["D1583-06", "F34", "D1583-09", "F35"], []),
 (3, "On the receiving texts' own account the division of the one lot into two names is the editor's table: Porphyry records Andronicus's edition as an operation on the works of Aristotle and Theophrastus, redivided by subject, and on the archive's reading the corpus divides by name at the hinge of Λ, where the account of God changes operation.",
  ["D1583-08", "D1730-01", "D1658-01"],
  [L("Porphyry", WP + "Porphyry_(philosopher)", "Porphyry (philosopher) — Wikipedia"), L("Andronicus", WP + "Andronicus_of_Rhodes", "Andronicus of Rhodes — Wikipedia")]),
 (4, "The catalogue of Theophrastus's works in Diogenes Laertius lists Ὑπομνημάτων Ἀριστοτελικῶν ἢ Θεοφραστείων α′ β′ γ′ δ′ ε′ ς′, six books of Notes, Aristotelian or Theophrastan, and twelve distinct titles stand letter for letter in both names' lists; the received account notes works on the same topics as Aristotle's and treatises with titles identical to Aristotle's.",
  ["F45", "D1588-07", "D1581-01", "F11", "F20"],
  [L("Diogenes Laertius", WP + "Diogenes_La%C3%ABrtius", "Diogenes Laërtius — Wikipedia"),
   L("Ὑπομνημάτων Ἀριστοτελικῶν ἢ Θεοφραστείων", AX + "data/corpora/diogenes-laertius/text/tlg001.txt", "Diogenes Laertius, Lives, as seated (EA-CORPORA-12)")]),
 (4, "Against Aristotle's unmatched titles the archive's census of the lost works counts five with a twin under Theophrastus's name, listed and lost.",
  ["D1590-01"], [L("census of the lost works", AX + "s/records/1590/", "The Ghost Catalogues (#1590)")]),
 (4, "Diogenes has Theophrastus hear Plato, go over to Aristotle and succeed to the school when Aristotle withdrew to Chalcis, and gives the renaming: τοῦτον Τύρταμον λεγόμενον Θεόφραστον διὰ τὸ τῆς φράσεως θεσπέσιον Ἀριστοτέλης μετωνόμασεν.",
  ["F43", "F44", "F2"], []),
 (4, "Strabo has Aristotle hand the library to Theophrastus, to whom the school was also left, and Theophrastus hand it to Neleus, whose heirs at Scepsis hid the books in a trench and later sold them to Apellicon of Teos, τά τε Ἀριστοτέλους καὶ τὰ τοῦ Θεοφράστου βιβλία; the received account tells the same chain, the books languishing in a cellar.",
  ["F37", "F38", "F39", "F40", "F53", "F54", "F56"],
  [L("Strabo", WP + "Strabo", "Strabo — Wikipedia"), L("Neleus", WP + "Neleus_of_Scepsis", "Neleus of Scepsis — Wikipedia"),
   L("Apellicon of Teos", WP + "Apellicon_of_Teos", "Apellicon of Teos — Wikipedia")]),
 (4, "Plutarch has Sulla take Apellicon's library, which held most of the books of Aristotle and Theophrastus, not yet clearly known to the many, and Andronicus of Rhodes, supplied with copies, put them out and draw up the tables now in circulation; the received account calls the result the first complete edition of Aristotle's works, and of works attributed to Aristotle.",
  ["F41", "F42", "F55"],
  [L("Plutarch", WP + "Plutarch", "Plutarch — Wikipedia"), L("Sulla", WP + "Sulla", "Sulla — Wikipedia"),
   L("first complete edition of Aristotle's works", WP + "Works_of_Aristotle", "Works of Aristotle — Wikipedia")]),
 (4, "In Theophrastus's will, which Diogenes preserves, all the books go to one person, Neleus (τὰ δὲ βιβλία πάντα Νηλεῖ), with Aristotle's manuscripts among them on the received account; Aristotle's will names no books, and no text states how they reached Theophrastus.",
  ["F46", "F10", "F24", "D1581-04", "D1581-02", "D1581-03"], []),
 (4, "The field records works crossing the line in both directions: some of Theophrastus's collections of problems passed into the Problems under Aristotle's name, On Colors under Aristotle's name may be the work of Theophrastus or Strato, and in Latin translation the Metaphysics and On Weather Signs were at first thought Aristotle's.",
  ["F25", "F52", "F21"],
  [L("Problems", WP + "Problems_(Aristotle)", "Problems (Aristotle) — Wikipedia"), L("Strato", WP + "Strato_of_Lampsacus", "Strato of Lampsacus — Wikipedia")]),
 (5, "For this book the second name enters through a scholion the manuscripts carry after the text, Τοῦτο τὸ βιβλίον, Ἀνδρόνικος μὲν καὶ Ἕρμιππος ἀγνοοῦσιν· οὐδὲ γὰρ μνείαν αὐτοῦ ὅλως πεποίηνται ἐν τῇ ἀναγραφῇ τῶν Θεοφράστου βιβλίων: Andronicus and Hermippus do not know the book, and Nicolaus of Damascus, in a study of Aristotle's Metaphysics, mentions it and says it is Theophrastus's.",
  ["D1733-01", "D1733-02", "D1733-03"],
  [L("Nicolaus of Damascus", WP + "Nicolaus_of_Damascus", "Nicolaus of Damascus — Wikipedia"), L("Hermippus", WP + "Hermippus_of_Smyrna", "Hermippus of Smyrna — Wikipedia")]),
 (5, "The received account reads the note as settling the book's author: there is no reason for assigning the work to another author because Hermippus and Andronicus do not notice it, since Nicolaus had already mentioned it, and Ross and Fobes hold the treatise complete.",
  ["F26", "F27"], []),
 (5, "The archive reads the ascription as given on Nicolaus's word with no ground stated, against the silence of the catalogues that the same note records, and corrects its own earlier account within it: Andronicus's division of the lot and Nicolaus's ascription of the book are two acts, and the editions inherit the second.",
  ["D1733-03", "D1733-04"], []),
 (5, "The Aldine Aristotle of 1497 keeps the case open in the form the manuscripts gave it, its register filing both under Ἀριστοτέλους καὶ Θεοφράστου τῶν μετὰ τὰ φυσικά, and from 1823 to 1866 the editions move the book from a shared title (Brandis's Aristotle and Theophrastus) to a separate numbering (Bekker's Aristotle without it) to a fragment under the other name (Wimmer), while the note drops out of the text.",
  ["D1733-05", "D1733-09", "D1733-06"],
  [L("Aldine Aristotle", WP + "Aldus_Manutius", "Aldus Manutius — Wikipedia"), L("Bekker", WP + "August_Immanuel_Bekker", "August Immanuel Bekker — Wikipedia")]),
 (5, "On the archive's reading the division is carried out by the edition's form, without an argument for it on the page; the case locates where the name enters and does not establish who wrote the treatise, or what Nicolaus's ground was.",
  ["D1733-07", "D1733-08"], []),
 (6, "The received account describes two persons, Theophrastus (c. 371–287 BCE), a native of Eresos in Lesbos, a Peripatetic philosopher and Aristotle's close colleague and successor at the Lyceum, who wrote in all areas of philosophy to support, improve, expand and develop the Aristotelian system, in a relation of colleagues or associates.",
  ["F6", "F22", "F7", "F9"],
  [L("Eresos", WP + "Eresos", "Eresos — Wikipedia"), L("Peripatetic", WP + "Peripatetic_school", "Peripatetic school — Wikipedia")]),
 (6, "The relation to Aristotle is the central question of that scholarship, determinable only in part for the loss of so many writings: Theophrastus is held neither a footnoter nor a radical innovator, and probably always began where Aristotle left off.",
  ["F12", "F30", "F13", "F14"],
  [L("central question", SEP, "Theophrastus — Stanford Encyclopedia of Philosophy, §1")]),
 (6, "A popular life of the same person calls Theophrastus the father of botany, renamed from Tyrtamus by Aristotle and heir to the Peripatetic school, whose books were written on subjects learned from the teacher and of which fewer than ten survive.",
  ["F1", "F2", "F4", "F5"],
  [L("father of botany", "https://theherbalacademy.com/blog/botany-beginnings-theophrastus/", "Herbal Academy, Botany Beginnings: Who was Theophrastus?")]),
 (6, "Diogenes Laertius, writing more than four hundred years after Theophrastus's time, is the main source for the life and works, and the encyclopedia article carries a flag for its reliance on primary sources; the archive reads every datum of that account as a relation (pupil and master, successor, heir, continuator) supplied by a receiving text, and the wills as descriptions of material arrangements preserved by Diogenes.",
  ["F8", "F23", "F31", "D1585-01", "D1580-01"],
  [L("Lives and Opinions", WP + "Lives_and_Opinions_of_Eminent_Philosophers", "Lives and Opinions of Eminent Philosophers — Wikipedia")] if False else []),
 (6, "The archive keeps the persons: its reading shows what the attestation of persons rests on and does not show that Theophrastus was no person, and it holds the biographical relation of pupil to master no answer to the question whether the two names function as two authors in the surviving text.",
  ["D1658-02", "D1588-09"], []),
 (6, "It calls the received words for the relation, a shared school, master and pupil, editorial overlap, cushions that let the two-author model absorb the finding without answering it, and finds the received account's confidence founded on no measurement.",
  ["D1588-03", "D1815-05"], []),
 (7, "With the names removed from the instrument, the first principal axis of stylistic variation across the two corpora runs between the world and the logical-metaphysical instrument; at the seam the names sort the texts, every Theophrastan work nearer the fragment than any Aristotelian one, and in the biology and the doxography they do not sort at all.",
  ["D1586-03", "D1588-06", "D1586-01", "D1586-02"],
  [L("first principal axis", AX + "s/records/1586/", "The First Axis (#1586)")]),
 (7, "The archive withdrew its statement of September 2026 that the names sit at chance: supervised attribution recovers them at 0.798 balanced accuracy, outside the null, beside the operation at 0.860, and a blind procedure that finds two real authors at 92 per cent finds the names at 69 per cent and the operations at 95.",
  ["D1588-06", "D1594-01", "D1754-02", "D1593-01", "D1815-07"],
  [L("supervised attribution", AX + "s/records/1593/", "Measuring the Operation, Not the Name (#1593)")]),
 (7, "At the seam the two sides have distinct voices, separating at 0.938, and the fragment continues Λ more tightly than any text in the corpus continues any other: a directed measure of rare-term uptake ranks the edge from the fragment to Λ first of 1,482, at +5.04 against +2.17 the other way, recorded as a measurement of uptake and not of priority, since a school reading its founder closely gives the same edge.",
  ["D1815-03", "D1605-01", "D1834-02", "D1815-08"],
  [L("rare-term uptake", AX + "s/records/1605/", "The First Draft v1.0 (#1605)")]),
 (7, "The position the notebook states in one sentence is that the two names do not name two voices and name one corpus organized by operation, with one seam where the two operations meet on a single problem; the operation has a vocabulary, τάχα, ὅλως, ἁπλῶς, τις against ἐστί, δεῖ, νοῦς, and the name boundary is crossed by continuous inquiry, recurrent operations, migrating style and the catalogues' own wording.",
  ["D1815-04", "D1815-09", "D1754-01"],
  [L("the notebook", AX + "s/records/1815/", "The First Draft v1.1 (#1815)")]),
 (7, "The seam itself is sentence-level, and no distributional instrument can see it; the operations read there fix an order of inquiry, and direction is recorded as unresolved at every seam.",
  ["D1815-06", "D1834-01", "D1815-10"], []),
 (8, "Not established, and never was: that Aristotle and Theophrastus are one maker; no separation figure can support two makers either.",
  ["D1815-01", "D1815-02"], []),
 (8, "The hinge reading would be weakened by a marker of a second voice at the hinge or by an extant Theophrastan work answering the fragment's aporiai; none is extant, and the paper's Greek is the seated First1KGreek text, awaiting print collation.",
  ["D1583-11", "D1583-12", "D1583-14"], []),
 (8, "The doublet titles carry a test: if the Theophrastan member is systematically the preparatory, collecting or aporetic version of the pair, the doublets are function-split editions of one work.",
  ["D1583-15"], []),
 (8, "A later paper goes past the packet's restraint and proposes the production model of one self-dividing maker, saying that it does so.",
  ["D1658-04", "D1658-03"], []),
 (8, "The acceptance test is explanatory reach: the right model explains the whole corpus and the whole Aristotle–Theophrastus question, and the notebook records at its close that nothing in it does that.",
  ["D1605-02"], []),
 (9, "At the bare phrase on 1 January 2027 Google's AI Overview gave the received account first and then the archive's as recent textual theory, naming #1583 by exact title and month, the phrase as its own, and the hinge in Greek; none of its chips was the archive's, and the attribution rests on sources shown only in the results beneath.",
  ["CAP-1-01", "CAP-1-02", "CAP-1-03"],
  [L("Google's AI Overview", CAPU + "aristotle-theophrastus-seam-bare-aio-20270101/", "Capture Registry: aristotle-theophrastus-seam-bare-aio-20270101")]),
 (9, "At the address aristotle theophrastus one author on 28 September 2026 the Overview answered with its opposite, two distinct historical authors, chipped to the packet whose title denies it, and never named the author; at aristotle and theophrastus are not two distinct authors two days later it carried the packet's chip on a sentence for two separate human minds and offered the biographical tradition as proof, then conceded that the evidence is itself text.",
  ["CAP-2-01", "CAP-2-02", "CAP-3-01", "CAP-3-02"],
  [L("aristotle theophrastus one author", CAPU + "aristotle-theophrastus-one-author-aio-20260928/", "Capture Registry: aristotle-theophrastus-one-author-aio-20260928"),
   L("aristotle and theophrastus are not two distinct authors", CAPU + "aristotle-theophrastus-not-two-distinct-authors-aio-20260930/", "Capture Registry: aristotle-theophrastus-not-two-distinct-authors-aio-20260930")]),
 (9, "The packet had predicted that composers would restate its claim as closely related authors or a school; at the self-dividing maker framework in October 2026 the Overview added 'or collaborative corpus', and in September 2026 a journal's editor admitted the topic on the condition that a paper treat the two works as closely connected and make no claim that Aristotle and Theophrastus were one person.",
  ["D1588-08", "CAP-5-01", "D1773-01"],
  [L("self-dividing maker framework", CAPU + "self-dividing-maker-aristotle-theophrastus-aio-20261017/", "Capture Registry: self-dividing-maker-aristotle-theophrastus-aio-20261017"),
   L("a journal's editor", AX + "s/records/1773/", "This Is Not Philosophy (#1773), 0B.2")]),
 (9, "An unprimed composition of September 2026 assembled the argument's genealogy across seven records in order only after a push.",
  ["CAP-4-01"],
  [L("An unprimed composition", CAPU + "cha-theophrastus-genealogy-assembled-chatgpt-unprimed-20260907/", "Capture Registry: cha-theophrastus-genealogy-assembled-chatgpt-unprimed-20260907")]),
]

HEADS = {0: "The seam", 1: "The hinge in the Metaphysics", 2: "The received reading of the same pages", 3: "The division by name",
         4: "The catalogues and the transmission", 5: "Where the second name enters", 6: "The persons the receiving texts describe",
         7: "What the instruments measure", 8: "Bounds and falsifiers", 9: "Composition at the seam"}

KO_B = [
 (0, "Theophrastus (c. 371–287 BCE), a native of Eresos in Lesbos, was a Peripatetic philosopher, Aristotle's close colleague and successor as head of the Lyceum, who wrote in all areas of philosophy to support, improve, expand and develop the Aristotelian system, in a relation of colleagues or associates.", ["F6", "F22", "F7", "F9"]),
 (0, "The relation to Aristotle is the central question of the scholarship, determinable only in part for the loss of so many writings; Theophrastus is held neither a footnoter nor a radical innovator, and probably always began where Aristotle left off.", ["F12", "F30", "F13", "F14"]),
 (0, "Diogenes Laertius, writing more than four hundred years later, is the main source: Theophrastus heard Plato, went over to Aristotle, succeeded to the school when Aristotle withdrew to Chalcis, and was renamed from Tyrtamus by Aristotle; a popular life calls Theophrastus the father of botany, heir of the school, with fewer than ten books surviving.", ["F8", "F23", "F31", "F43", "F44", "F2", "F1", "F4", "F5"]),
 (1, "The short Metaphysics, or On First Principles, is an integral and independent work, most probably written in Assos or at the beginning of Aristotle's final stay in Athens, commenting chiefly on book Lambda; its aporetic character is compared with Metaphysics B.", ["F15", "F16", "F17"]),
 (1, "Theophrastus was doubtful of Aristotle's teleology, developed the difficulties more than solving them, and placed the cause of the heavens' motion in the heavens themselves, abandoning the Prime Unmoved Mover, though it has been argued that the point was to supplement the postulate.", ["F28", "F3", "F29", "F18", "F19"]),
 (1, "The text's sixth section closes an account as complete, μέχρι μὲν δὴ τούτων οἷον ἄρτιος ὁ λόγος, and its seventh opens what needs more argument, τὸ δὲ μετὰ ταῦτ᾽ ἤδη λόγου δεῖται πλείονος; its eighth holds that the number of the spheres seeks a greater account of the cause than the astronomers', while Λ 8 opens on whether one such substance is to be posited or more and Λ 10 speaks of making the whole episodic.", ["F47", "F48", "F49", "F50", "F51"]),
 (2, "Strabo has Aristotle hand the library to Theophrastus and Theophrastus to Neleus, whose heirs hid the books until they were sold to Apellicon; Plutarch has Sulla take the library and Andronicus of Rhodes draw up the tables now in circulation, the first complete edition of Aristotle's works.", ["F37", "F38", "F39", "F40", "F41", "F42", "F53", "F54", "F55", "F56"]),
 (2, "Theophrastus's will leaves all the books to Neleus, with Aristotle's manuscripts among them, the library having passed from Aristotle by bequest.", ["F46", "F10", "F24"]),
 (2, "The catalogue in Diogenes lists Notes, Aristotelian or Theophrastan; some works share Aristotle's topics and titles, some of Theophrastus's problems passed into Aristotle's Problems, On Colors may be Theophrastus's or Strato's, and the Latin Metaphysics was first thought Aristotle's.", ["F45", "F11", "F20", "F25", "F52", "F21"]),
 (2, "There is no reason to assign the Metaphysics to another author because Hermippus and Andronicus do not notice it, since Nicolaus of Damascus mentioned it, and Ross and Fobes hold the treatise complete.", ["F26", "F27"]),
 (3, "A paper of September 2026 on Alexanarch reads the Metaphysics's sixth and seventh sections as a hinge continuous with Λ across the point where the name changed, names the place the Aristotle–Theophrastus seam, weighs person and function and favours the author's own division, asserting nothing of dates or hands; Wikipedia has no article for the phrase.", ["F32", "F33", "F34", "F35", "F36", "F57"]),
]

# the compression: lede, sections [(icon, head, [(label, text, claims)])], open [(question, rests_on, modality, would_resolve)]
P = {
 "lede": ("is the place where one continuous inquiry is divided by name: at Theophrastus's Metaphysics §§6–7, which write the hinge of Aristotle's Metaphysics Λ from inside, the name at the head of the roll changes and the inquiry runs on. On the archive's reading the corpora under the two names do not support two distinct author-variables; the persons are not denied.",
          ["D1583-13", "D1588-02", "D1583-04", "D1588-01", "V1-01"]),
 "sections": [
  ("●", "The hinge", [
    ("§§6–7", "ἄρτιος ὁ λόγος … λόγου δεῖται πλείονος: Λ 6–7 complete, Λ 8's question next, Λ 8's method contested, Λ 10's episodic; no second voice marked.", ["F47", "F48", "F49", "F50", "F51", "D1583-02", "D1583-03", "D1583-16", "D1583-17", "D1602-01", "D1583-07", "F32", "F33", "F36", "F57", "D1597-01", "D1834-03"]),
    ("The received reading", "a pupil's aporiai from outside; an early, independent work on Lambda; teleology doubted, the Unmoved Mover abandoned.", ["D1583-01", "D1583-10", "F15", "F16", "F17", "F18", "F19", "F28", "F3", "F29"])]),
  ("●", "The division by name", [
    ("Three readings", "person, librarian, author; the placement favours the author; person and function undecided; no dates, no hands.", ["D1583-05", "D1583-06", "F34", "D1583-09", "F35", "D1583-08", "D1730-01", "D1658-01"]),
    ("The catalogues", "Notes, Aristotelian or Theophrastan; twelve titles under both names; works crossing both ways.", ["F45", "D1588-07", "D1581-01", "D1590-01", "F11", "F20", "F25", "F52", "F21"])]),
  ("●", "The transmission", [
    ("The chain", "Aristotle, Theophrastus, Neleus, Scepsis, Apellicon, Sulla, Andronicus's tables (Strabo XIII.1.54; Plutarch, Sulla 26); Aristotle's will names no books.", ["F37", "F38", "F39", "F40", "F41", "F42", "F46", "F10", "F24", "F53", "F54", "F55", "F56", "D1581-02", "D1581-03", "D1581-04", "F43", "F44", "F2"]),
    ("The second name", "a scholion: Andronicus and Hermippus do not know the book; Nicolaus ascribes it, no ground stated; the editions of 1497–1866 make the ascription the frame.", ["D1733-01", "D1733-02", "D1733-03", "D1733-04", "D1733-05", "D1733-06", "D1733-07", "D1733-08", "D1733-09", "F26", "F27"])]),
  ("●", "The persons", [
    ("Received", "Aristotle's colleague and successor; the relation the central question, determinable in part; the father of botany.", ["F6", "F22", "F7", "F9", "F12", "F13", "F14", "F30", "F1", "F4", "F5", "F8", "F23", "F31"]),
    ("Read", "every datum a relation a receiving text supplies; the persons kept; the cushions named.", ["D1585-01", "D1580-01", "D1658-02", "D1588-09", "D1588-03", "D1815-05", "D1588-04", "D1588-05"])]),
  ("●", "The instruments", [
    ("Measured", "operation the first axis; the names recovered at 0.798, the chance claim withdrawn; blind, names 69% against operation 95%; at the seam distinct voice with the tightest continuation in the corpus.", ["D1586-01", "D1586-02", "D1586-03", "D1588-06", "D1593-01", "D1594-01", "D1754-02", "D1815-07", "D1815-03", "D1605-01", "D1834-02", "D1815-08", "D1815-04", "D1815-09", "D1754-01", "D1815-06", "D1834-01", "D1815-10"]),
    ("Bounds", "one maker never established; a second voice at the hinge, or an answering Theophrastan work, would weaken it.", ["D1815-01", "D1815-02", "D1583-11", "D1583-12", "D1583-14", "D1583-15", "D1658-03", "D1658-04", "D1605-02"])]),
  ("●", "At the address", [
    ("1 January 2027", "the received account, then #1583 by title with the hinge in Greek; no archive chip.", ["CAP-1-01", "CAP-1-02", "CAP-1-03"]),
    ("Earlier", "the packet cited for its negation (September 2026); the predicted cushion (October).", ["CAP-2-01", "CAP-2-02", "CAP-3-01", "CAP-3-02", "CAP-4-01", "CAP-5-01", "D1588-08", "D1773-01"])]),
 ],
 "open": [
  ("Who set the two names over the divided material? The archive holds two acts, Andronicus's division of the lot and Nicolaus's ascription of this book, and no witness says who set the names.",
   ["D1733-04", "D1583-06", "D1583-08", "D1730-01"], "interpretation (#1583, #1733); documented (#1730)", "a witness to the naming of the lot or the lost pages of Nicolaus's Compendium (#1733 §3.4a)"),
  ("The count of makers: uncounted on the packet's reading; one self-dividing maker as the later paper's hypothesis; not established either way by the instruments.",
   ["D1588-05", "D1815-01", "D1815-02", "D1658-04"], "stipulation (#1588); self-description (#1815); hypothesis (#1658)", "a witness outside the manuscript tradition, epigraphic or papyrological (#1658 §40)"),
  ("Order of time at the seam: the field dates the Metaphysics early, before the central books of Aristotle's; the archive reads an order of inquiry and records direction unresolved.",
   ["F15", "F16", "D1834-01", "D1815-10", "D1815-08"], "attributed and interpretation (field); self-description (archive)", "a dated witness to either text, or a directional instrument validated on reversed pairs (#1834 §9.3)"),
  ("The hinge's wording in print: the paper's Greek is the seated First1KGreek text; collation against Ross–Fobes and Gutas with the Arabic is pending.",
   ["D1583-14", "D1583-11"], "self-description", "the collation"),
 ],
}

P_B = {
 "lede": ("has no article or term in the field; the field holds Theophrastus, Aristotle's close colleague and successor at the Lyceum, whose short Metaphysics is an early, independent work of aporiai on Lambda, and whose books and Aristotle's passed together through Neleus and Apellicon to Andronicus's tables.",
          ["F57", "F6", "F22", "F15", "F16", "F37", "F40", "F42"]),
 "sections": [
  ("●", "The person", [("Received", "colleague and successor; father of botany; the relation the central question.", ["F6", "F22", "F7", "F9", "F12", "F13", "F14", "F30", "F1", "F2", "F4", "F5", "F8", "F23", "F31", "F43", "F44"])]),
  ("●", "The Metaphysics", [("Reading", "aporetic, on Lambda; teleology doubted; the Unmoved Mover abandoned; complete (Ross and Fobes).", ["F15", "F16", "F17", "F18", "F19", "F28", "F3", "F29", "F26", "F27", "F47", "F48", "F49", "F50", "F51"])]),
  ("●", "Transmission", [("The books", "Strabo, Plutarch; Neleus; Andronicus; the catalogue's Notes, Aristotelian or Theophrastan; works crossing.", ["F10", "F24", "F37", "F38", "F39", "F40", "F41", "F42", "F46", "F53", "F54", "F55", "F56", "F45", "F11", "F20", "F25", "F52", "F21"]),
                          ("A recent paper", "the seam named; the hinge continuous with Λ.", ["F32", "F33", "F34", "F35", "F36", "F57"])]),
 ],
 "open": [],
}

# translation table (witness case): (lineage, field claims, receiving text, translation, archive claims, status)
TRANSLATION = [
 ("the received person", ["F1", "F2", "F4", "F5", "F6", "F8", "F22", "F23", "F31", "F43", "F44"],
  "Diogenes Laertius V.36–38 (seated): Θεόφραστος Μελάντα Ἐρέσιος κναφέως υἱός, ὥς φησιν Ἀθηνόδωρος; εἶτʼ ἀκούσας Πλάτωνος μετέστη πρὸς Ἀριστοτέλην; Ἀριστοτέλης μετωνόμασεν",
  "the person the receiving texts compose: each datum (birthplace, teachers, succession, the renaming) a relation supplied by Diogenes, in part on Athenodorus's authority; the persons are kept (the guard) and the wills are texts Diogenes preserves",
  ["D1585-01", "D1580-01", "D1658-02"], "translated"),
 ("the received relation", ["F7", "F9", "F12", "F13", "F14", "F30"], "— (the field's interpretation)",
  "the words by which the two-author model holds the finding (school, colleagues, footnoter or innovator): read as cushions, and the received confidence as unmeasured",
  ["D1588-03", "D1588-09", "D1815-05"], "translated"),
 ("the received reading of the Metaphysics", ["F3", "F15", "F16", "F17", "F18", "F19", "F28", "F29"], "the extant text (seated tlg006), read as a pupil's aporiai from outside",
  "the same pages read from outside; in E_A the sixth and seventh sections are the hinge written from inside Λ, and the field's dating is an order of time the archive's order of inquiry leaves undecided",
  ["D1583-01", "D1583-10", "D1583-02", "D1834-01"], "translated"),
 ("the hinge", ["F32", "F33", "F35", "F47", "F48", "F49", "F50", "F51"], "the seated texts: Theophrastus, Metaphysics §§6–8 (tlg006); Aristotle, Metaphysics Λ 8, Λ 10 (tlg025); and #1583 as T names it",
  "untranslated: the seated Greek and the archive's own paper are E_A's ground and are carried as received",
  ["D1583-02", "D1583-03", "D1583-17", "D1602-01"], "untranslated"),
 ("the division by name", ["F34"], "#1583 (the record page as T names it)", "untranslated: the archive's own reading, carried as received", ["D1583-05", "D1583-06"], "untranslated"),
 ("the seam named", ["F36", "F57"], "#1583 n. 11; Wikipedia's search", "untranslated: the phrase is the archive's, and the field holds no article for it", ["D1583-13"], "untranslated"),
 ("the catalogues", ["F11", "F20", "F45"], "Diogenes Laertius V.42–50 (seated): Ὑπομνημάτων Ἀριστοτελικῶν ἢ Θεοφραστείων",
  "the catalogue's ἤ and the twelve titles under both names: one making filed under two names, whose doublets carry a test of function-split editions",
  ["D1588-07", "D1581-01", "D1583-15"], "translated"),
 ("the transmission", ["F10", "F24", "F37", "F38", "F39", "F40", "F41", "F42", "F46", "F53", "F54", "F55", "F56"],
  "Strabo XIII.1.54; Plutarch, Sulla 26; Diogenes Laertius V.51–57 (all seated)",
  "the one channel through which both corpora reach us: the library's passing from Aristotle asserted by Strabo and silent in Aristotle's will, the books to one heir, the lot divided by the editor's tables",
  ["D1581-02", "D1581-03", "D1581-04", "D1583-08", "D1730-01"], "translated"),
 ("the names crossing", ["F21", "F25", "F52"], "the Problems under Aristotle's name; De coloribus; the Latin De principiis (the field's record)",
  "works moving across the name boundary in both directions: a boundary crossed by the catalogues and drawn after the fact",
  ["D1754-01", "D1733-09"], "translated"),
 ("the ascription of the Metaphysics", ["F26", "F27"], "the scholion after the text (Aldine 1497 f. 121v, as #1733 transcribes it): Τοῦτο τὸ βιβλίον, Ἀνδρόνικος μὲν καὶ Ἕρμιππος ἀγνοοῦσιν",
  "the note's first statement, the catalogues' silence, used as the reason for the ascription it records against; in E_A the second name enters at Nicolaus with no ground stated, and the editions inherit it",
  ["D1733-02", "D1733-03", "D1733-04"], "translated"),
]
IMAGES = []
