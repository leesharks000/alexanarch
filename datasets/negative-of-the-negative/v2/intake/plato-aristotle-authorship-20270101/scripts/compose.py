"""The composed objects of the /non row plato-aristotle-authorship (2027-01-01): the knowledge object (mixed case: rho =
extends on the authenticity senses, constructs on the one sense of the count and kind of the corpora's makers), with the
wiki layer (sections, links, images; v0.11 draft §4.14), the compression P, the field-only KO_B and P_B, the translation
table. Written from the ledgers (claims.py); the transcript read only for T's claims, the alignment and the delta."""

SEP_PLATO = "https://plato.stanford.edu/entries/plato/"
SEP_ARTEXT = "https://plato.stanford.edu/entries/aristotle-text/"
WP = lambda t: "https://en.wikipedia.org/wiki/" + t
REC = lambda n: f"https://www.alexanarch.org/s/records/{n}/"

# (head, form) per paragraph
SECTIONS = [
    ("The question", "prose"),                                   # 0
    ("The Platonic corpus", "prose"),                            # 1
    ("Authenticity in the Platonic corpus", "list"),             # 2
    ("The Aristotelian corpus", "prose"),                        # 3
    ("The Second Letter's sentence", "prose"),                   # 4
    ("The heteronymic configuration", "prose"),                  # 5
    ("What the passages establish of two makers", "prose"),      # 6
    ("How the two-maker reading was filed", "prose"),            # 7
    ("The production model", "prose"),                           # 8
    ("What the archive does not claim", "list"),                 # 9
    ("Compositions at the addresses", "prose"),                  # 10
]

# (para, text, claims, links [(span, href, title)])
KO = [
 (0, "Plato–Aristotle authorship is the question of who made the writings received under the names Plato and Aristotle and what relation holds between the two bodies of writing: the field treats it as the authenticity of each author's corpus, and the Crimson Hexagonal Archive reads the corpus received under Socrates, Plato, Aristotle and Theophrastus as one heteronymic configuration, finding that the passages read as settling two makers do not establish them.",
  ["F26", "F16", "D1754-01", "D1576-08"], [("authenticity of each author's corpus", SEP_ARTEXT, "SEP: The Textual Transmission of the Aristotelian Corpus")]),
 (0, "The archive's record of the entity states it in one sentence: the Plato–Aristotle relation is heteronymic, Socrates is the orthonym, and the Second Letter's \"Socrates made beautiful and new\" (314c) is an edition of a received character.",
  ["V1-01"], []),
 (0, "Wikipedia has no article at the name.", ["F45"], [("Wikipedia", "https://en.wikipedia.org/w/index.php?search=Plato%E2%80%93Aristotle+authorship", "Wikipedia search at the name")]),

 (1, "The Platonic corpus holds roughly thirty-five dialogues and thirteen letters, gathered into a corpus compiled and organised in antiquity.",
  ["F25", "F32", "F50"], [("thirteen letters", WP("Epistles_(Plato)"), "Wikipedia: Epistles (Plato)")]),
 (1, "Plato never speaks to the audience directly or in a voice of Plato's own; strictly, the dialogues affirm nothing in Plato's person, and the figure called Socrates is no mere record of a teacher's lessons.",
  ["F2", "F3", "F4"], [("never speaks to the audience directly", SEP_PLATO + "#PlaIndWhyRea", "SEP: Plato, §5")]),
 (1, "An essayist on the Letters, James Romm, puts it that Plato kept hidden in the dialogues, with Socrates as a mouthpiece for views that may or may not be Plato's own.",
  ["F31"], [("James Romm", "https://aeon.co/essays/what-the-controversial-letters-of-plato-reveal-about-us", "Aeon: What the controversial letters of Plato reveal about us")]),
 (1, "The archive reads the same feature as the position's own mode: the Platonic position never speaks in its own voice in the dialogues.",
  ["D1733-09"], []),
 (1, "Six late dialogues, the Laws among them, are grouped by stylistic features apparent only in the Greek, a grouping recognized in the nineteenth century, and Gerard Ledger's measure of the 1980s, based on the frequency of terminal letters of words, was designed to stay fairly constant within an author's corpus.",
  ["F5", "F6", "F37"], [("stylistic features", WP("Stylometry"), "Wikipedia: Stylometry")]),
 (1, "The archive observes that the received internal ordering of the Platonic corpus was built partly from the stylistic partition it is now invoked to explain.",
  ["D1576-16"], []),

 (2, "Works handed down under Plato's name include some universally agreed to be spurious, and the field's article for them, Pseudo-Plato, now redirects to Pseudo-Platonica.",
  ["F7", "F46"], [("Pseudo-Platonica", WP("Pseudo-Platonica"), "Wikipedia: Pseudo-Platonica")]),
 (2, "Other dialogues are debated with scholars on either side: Schleiermacher first denied the First Alcibiades to Plato; absence from Aristotle's citations counts as a ground for doubt, since Aristotle's writings serve to date and verify ancient writers; and the Hippias Major is defended for its likeness in style to accepted dialogues.",
  ["F26", "F27", "F28", "F29", "F30"], [("First Alcibiades", WP("Alcibiades_I"), "Wikipedia: First Alcibiades"), ("Hippias Major", WP("Hippias_Major"), "Wikipedia: Hippias Major")]),
 (2, "Of the thirteen Letters the First is demonstrably not Plato's; all but the Seventh are generally held forgeries, many scholars reject the Seventh as well, a majority now rejects them all, and most are almost certainly not Plato's, though the Letters were generally accepted as genuine until modern times.",
  ["F33", "F51", "F34", "F1", "F52"], [("the Seventh", WP("Seventh_Letter"), "Wikipedia: Seventh Letter")]),
 (2, "James Romm holds that no answer to the Letters' authorship is possible beyond reasonable doubt, and that a reluctance to accept Plato's humanity has weighted the question.",
  ["F35", "F36"], []),
 (2, "The archive keeps the two disputed classes apart as different kinds of object: the Platonic spuria travel inside the Thrasyllan tetralogies and are doubted on internal grounds, while the Aristotelian pseudepigrapha are attributed later, mostly outside the Andronican edition, and several are post-classical on external evidence.",
  ["D1576-12"], []),
 (2, "On its configurational reading the archive gives up stylistic athetesis as a filter and inherits a wider corpus than the received account carries.",
  ["D1576-13"], []),
 (2, "It distinguishes the configuration from pseudepigrapha, which attribute a text to a figure who did not write it in order to acquire that figure's authority.",
  ["D123-08"], [("pseudepigrapha", WP("Pseudepigrapha"), "Wikipedia: Pseudepigrapha")]),

 (3, "The Aristotelian corpus is the collection of the extant works transmitted under the name of Aristotle, with their ordering, divisions and titles; the modern corpus is defined by Bekker's edition of 1831, whose numbers are the standard reference, and the term covers the authentic works and the spurious together.",
  ["F8", "F38", "F17", "F49"], [("Aristotelian corpus", WP("Works_of_Aristotle"), "Wikipedia: Works of Aristotle"), ("Bekker's edition of 1831", WP("Bekker_numbering"), "Wikipedia: Bekker numbering")]),
 (3, "Its treatises are technical texts, unpublished and circulated within Aristotle's circle, and are often described as lecture notes, written or dictated by Aristotle or recorded by the audience; a forum question of 2015 asks whether the Ethics and Politics are books at all or notes of lectures.",
  ["F10", "F18", "F39", "F24"], [("lecture notes", SEP_ARTEXT + "#OverModeAristCorp", "SEP: The Textual Transmission of the Aristotelian Corpus, §1")]),
 (3, "The dialogues Aristotle published are lost, known through quotation and praised by Cicero for their golden flow, with Lucian's jest of two doctrines for the price of one; the lost parts could change the view of Aristotle's output or biography, and Rose held the surviving fragments all spurious.",
  ["F11", "F12", "F23", "F44"], []),
 (3, "The earliest manuscripts date from the ninth century CE; doublets and alternative versions make the history of transmission plain, and the disorganization of the modern corpus tells against its shaping by a single editor.",
  ["F13", "F14", "F21"], []),
 (3, "Andronicus of Rhodes made the first complete edition of the works and of works attributed to Aristotle, arranging, on Porphyry's report, the works of Aristotle and Theophrastus by subject, and condemned the De interpretatione on a puzzling cross-reference.",
  ["F43", "F20", "F22"], [("Andronicus of Rhodes", WP("Andronicus_of_Rhodes"), "Wikipedia: Andronicus of Rhodes")]),
 (3, "Some works are held products of the school compiled under Aristotle's direction, others possibly of successors such as Theophrastus and Strato, and the first pseudo-Aristotelian works came from members of the Peripatetic school; Pseudo-Aristotle names the authors of works attributed to Aristotle by themselves or by others, and spurious works have joined the collection.",
  ["F40", "F41", "F48", "F47", "F9"], [("Pseudo-Aristotle", WP("Pseudo-Aristotle"), "Wikipedia: Pseudo-Aristotle")]),
 (3, "Scholarly consensus on the authenticity of the works that make up the modern corpus is high, with the burden of proof on the case for inauthenticity; no stylistic criteria have secured a chronology of the works, and many scholars doubt such chronologies for want of evidence.",
  ["F16", "F15", "F19", "F42"], []),

 (4, "The Second Letter is the source of the remark that no writing of Plato exists or ever will exist, and that those now said to be Plato's are of a Socrates become beautiful and new; R. G. Bury judged the letter almost certainly inauthentic.",
  ["F53", "F54"], [("The Second Letter", WP("Epistles_(Plato)#Second_Letter"), "Wikipedia: Epistles (Plato), Second Letter")]),
 (4, "The Greek reads οὐδ᾽ ἔστιν σύγγραμμα Πλάτωνος οὐδὲν οὐδ᾽ ἔσται, τὰ δὲ νῦν λεγόμενα Σωκράτους ἐστὶν καλοῦ καὶ νέου γεγονότος (Ep. II 314c).",
  ["D1579-02"], [("οὐδ᾽ ἔστιν σύγγραμμα Πλάτωνος", REC(1506), "Plato, Opera (Burnet), seated in the originals library")]),
 (4, "The sentence is universally read as a remark about idealization, Plato beautifying the historical man, and the archive keeps that consensus as the surface description of the operation it reads at depth.",
  ["D1579-01", "D1579-10"], []),
 (4, "On the archive's reading the sentence describes an operation: an edition, the revamping and inhabiting of a received character, whose named surviving instance is Aristophanes' Socrates-the-sophist; the maker withdraws, the made character receives the authorship, and the disclaimer is constitutional.",
  ["D1579-03", "D1579-06", "D1579-04", "D1579-05"], [("Aristophanes'", WP("The_Clouds"), "Wikipedia: The Clouds")]),
 (4, "Its two adjectives name two repairs, καλός the inversion that keeps the ugly shell and νέος the reissue, and the separations the Apology argued line by line arrive in Aristotle settled.",
  ["D1579-07", "D1579-12"], []),
 (4, "The reading needs no decision on authenticity, since a forger is an early reader, and the letter was read as Plato's by the early first century CE at the latest; on the account of Legitimately Many the single-maker reading explains the letter and the catalogue's hesitation as marks of the filing, which the received reading sets aside.",
  ["D1579-08", "D1579-09", "D1733-11"], []),

 (5, "The archive's framework Socrates as Orthonym (Lee Sharks, May 2026) proposes that the foundational corpus of Western philosophy can be read as one distributed authorial project, and later extends the reading to the corpus received under Socrates, Plato, Aristotle and Theophrastus.",
  ["D123-01", "D1754-01"], []),
 (5, "Socrates is the orthonym, the position of the founding gesture, the willing death for logos, marked by the choice not to write; Plato is the survival-heteronym, summoned into the vacancy that refusal leaves; and Aristotle is the systematizing-heteronym, summoned by the dialogues' refusal to systematize.",
  ["D123-02", "D123-03", "D123-04"], []),
 (5, "The doctrinal contradictions among the three voices are read as the operations by which the configuration iterates against itself, and Aristotle's report of Plato in Metaphysics A 6 as the configuration's own self-documentation; on the reading the configuration required the systematizing position alongside the dialogic position, whether or not after it.",
  ["D123-09", "D123-13", "D123-14"], []),
 (5, "The framework sets itself against Kahn's unitarian Plato, which keeps the biological-individuation model of one author, one body and one corpus, and names that model, historically specific, as the assumption that obscured the configuration.",
  ["D123-07", "D123-10", "D123-11"], []),
 (5, "It adds an analytic layer to the orthodox reading and does not replace it, and its evidence falls into four bodies, interpretive, stylometric, manuscript-philological and reception-historical, each with its own instruments and failures.",
  ["D123-06", "D1754-03"], []),

 (6, "Many and One (Lee Sharks, September 2026) sets out four propositions: division is a part of the method (Prior Analytics I.31); no part of the method existed beforehand (Sophistical Refutations 34: ταύτης δὲ τῆς πραγματείας οὐ τὸ μὲν ἦν τὸ δ᾽ οὐκ ἦν προεξειργασμένον, ἀλλ᾽ οὐδὲν παντελῶς ὑπῆρχεν); division existed beforehand as a named art; and the relevant dialogues are conventionally dated before the relevant treatises.",
  ["D1576-01", "D1576-02"], [("ταύτης δὲ τῆς πραγματείας", REC(1559), "Aristotle undivided, seated in the originals library")]),
 (6, "The four cannot all stand unless one word moves, and so far as the paper finds the fourth has never been moved for Plato; to keep the question open it names the divisions in the Platonic corpus by their location, never by agent or time.",
  ["D1576-03", "D1576-04", "D1576-05"], []),
 (6, "The texts, it finds, establish the sequence of operations and positions and do not by themselves establish the count of makers: the sequence the received account reads as maker, transmission, maker can be read as position, development, position.",
  ["D1576-06", "D1576-07"], []),
 (6, "Its result is that two makers are not established by the passages read as though they were, that the texts offer one maker as a reading, and that the reading makes better sense of several of them; the ordinary interpretation remains available, and availability is no demonstration.",
  ["D1576-08", "D1576-17"], []),
 (6, "The usual grounds for two are met one by one: the student relation explains transmission between the positions and does not establish two makers, and style resolves size, period, dialect, genre and subject without identifying the count.",
  ["D1576-14", "D1576-15"], []),
 (6, "Neither corpus attests the teaching relation internally (\"Plato never names the philosopher Aristotle, and Aristotle never says he studied with Plato\"), while attendance at the Academy stands on good early evidence and its duration and character are later construction.",
  ["D1576-10", "D1576-11"], []),
 (6, "The measurements of the authorship investigation return a null: fifteen features built to tell an embodied master-student relation from a constructed one were each destroyed by a control, a heteronymic system instantiates master and disciple, and inheritance is observable where embodiment is not.",
  ["D1572-01", "D1572-02", "D1572-03"], []),
 (6, "The received account cannot use master and student both to explain the textual architecture and as evidence of two makers, and no supervised stylistic separation, however strong, licenses an inference to distinct makers in either direction, since Chatterton writing as Rowley separates from Chatterton's own verse.",
  ["D1572-04", "D1834-01", "D1834-02"], [("Chatterton writing as Rowley", WP("Thomas_Rowley"), "Wikipedia: Thomas Rowley")]),

 (7, "Legitimately Many (Lee Sharks, November 2026) documents that the frame of several makers was set by filing before anyone argued it, and that the wills and the school were read as independent evidence of persons though they reach the reader through the school's own channel.",
  ["D1733-01", "D1733-02"], []),
 (7, "Of the 112 loci it reads, 79 bear on the count of composing persons, and the received count is affirmed as a proposition at two, both compositions of an answer engine resting on the wills and the lives; the reassignments of books between names are where the reception was most active, and the count is where it was most fixed.",
  ["D1733-03", "D1733-04", "D1733-05"], []),
 (7, "The Ghost Catalogues (September 2026) reads the two ancient catalogues at the lines and finds that each lost body has an extant body under the other name: each catalogue grants its author the other's mode and files the products as lost, the residue a single corpus organized retroactively as two would leave.",
  ["D1590-01", "D1590-02", "D1590-03"], []),
 (7, "Weighed on the same four bodies, the received many-maker reading is in the archive's finding established by none and almost wholly unargued, and it owes a comparator, a documented succession of distinct persons producing a corpus unified to this degree, which none has named.",
  ["D1754-04", "D1733-06"], []),
 (7, "A school, a collaboration or a tradition of contributors with editors counts as a form of the received reading, and the filing's persistence is explained by incentive and function, a filing under several makers meeting credibility and reception as knowledge at once.",
  ["D1754-05", "D1733-07"], []),

 (8, "The framework's count has moved with its dates: it began with no count of makers claimed, found two not established at the passages, left the count open because uncounted, and on 1 October 2026 named a production model.",
  ["D1754-02"], []),
 (8, "The model, held as a hypothesis, reads the corpus as what one self-dividing maker produces, Plato the dialogue position, Theophrastus the first draft of the Aristotle position, and Aristotle the treatise position and the materially attested legal identity, with nothing in the texts requiring a second maker.",
  ["D1658-01"], []),
 (8, "Legitimately Many states the governing hypothesis as one maker, legitimately many, composing the three bodies of writing; later deposits read the dialogues filed under Plato as the public line that forms the capacity to read and the treatises filed under Aristotle as the held line, one maker divided by name in transmission.",
  ["D1733-08", "D1767-01", "D1767-02", "D1806-01"], []),

 (9, "No biological identity of Socrates, Plato and Aristotle and no single historical person is claimed by the seed paper, whose reading the contemporary apparatus makes thinkable and does not prove.",
  ["D123-05", "D123-12"], []),
 (9, "The three-position reading is firewalled: it makes functional claims and tiers its confidence.", ["D136-01"], []),
 (9, "The reading of the Second Letter asserts no thesis about persons or about how many hands made the texts.", ["D1579-11"], []),
 (9, "The claim of Many and One ranks below whatever the external record establishes, which it names as the standing external check, and it draws from that record no inference against a teaching relation.", ["D1576-09", "D1576-18"], []),
 (9, "The reception history does not decide who wrote the corpus, which the page cannot decide, and claims no hoax, forgery or deception; its hypothesis is one maker who divided the inquiry into positions, and no school notebook.",
  ["D1733-10", "D1734-02", "D1734-01"], []),
 (9, "The Ghost Catalogues claims the residue and its shape, and no hands, dates or identities of ghosted titles.", ["D1590-04"], []),
 (9, "Captures of either framework record its reception and establish nothing of its truth.", ["D1754-06"], []),

 (10, "At the bare address on 1 January 2027, Google's AI Overview composed authorship as authenticity, author by author, two corpora with two authenticity problems at grain; the heteronymic reading, the orthonym, 314c and the archive were absent, and the frame the archive contests was the one composed.",
  ["CAP-1-03", "CAP-1-01", "CAP-1-04", "CAP-1-02"], [("the bare address", "https://www.alexanarch.org/captures/plato-aristotle-authorship-bare-aio-20270101/", "Capture Registry: plato-aristotle-authorship-bare-aio-20270101")]),
 (10, "At the framework's own terms the compositions differ: in June 2026 AI Mode adopted the orthonymic configuration as its primary interpretive structure, and the Overview the same day traced it to contemporary academic philosophy; in October 2026 the Overview gave it to recent philological reclassifications and contemporary scholars, never naming Lee Sharks, and turned the project into a tradition; in December 2026 it attributed the framework at its own name.",
  ["D167-01", "CAP-3-01", "CAP-2-01", "CAP-2-02", "CAP-4-01"], []),
 (10, "The archive's map records that queries dropping the terms orthonym and heteronym return the standard account of four persons or the framework softened into a school, and a ChatGPT reading of Many and One in October 2026 kept the hypothesis at its strength.",
  ["D1754-07", "CAP-5-01"], []),
]

KO_B = [
 (0, "Plato's writings are dialogues, roughly thirty-five of them, with thirteen letters, in a corpus compiled in antiquity; Plato speaks to the audience in no voice of Plato's own, and Socrates serves as a mouthpiece for views that may or may not be Plato's.", ["F25", "F32", "F50", "F2", "F3", "F4", "F31"]),
 (0, "Six late dialogues are grouped by stylistic features, a grouping known since the nineteenth century, and Ledger's stylometric measure dates from the 1980s.", ["F5", "F6", "F37"]),
 (1, "Some works under Plato's name are universally rejected, others debated: Schleiermacher first denied the First Alcibiades, absence from Aristotle's citations raises doubt, and the Hippias Major is defended on style; the article Pseudo-Plato redirects to Pseudo-Platonica.", ["F7", "F26", "F27", "F28", "F29", "F30", "F46"]),
 (1, "The Letters were accepted as genuine until modern times; the First is demonstrably spurious, all but the Seventh are generally held forgeries, many reject the Seventh, and one historian holds the question unanswerable beyond doubt and weighted by reluctance to accept Plato's humanity.", ["F52", "F33", "F51", "F34", "F1", "F35", "F36"]),
 (1, "The Second Letter says no writing of Plato exists or will exist and that the works now said to be Plato's are of a Socrates become beautiful and new; Bury judged it almost certainly inauthentic.", ["F53", "F54"]),
 (2, "The Corpus Aristotelicum is the collection of extant works transmitted under Aristotle's name, defined in its modern form by Bekker's 1831 edition and including spurious works.", ["F8", "F38", "F17", "F49", "F9"]),
 (2, "Its treatises are technical, unpublished texts of Aristotle's circle, commonly taken for lecture notes; the published dialogues, praised by Cicero, are lost, and Rose held their fragments spurious.", ["F10", "F18", "F39", "F24", "F11", "F12", "F23", "F44"]),
 (2, "The manuscripts begin in the ninth century; doublets and alternative versions show the transmission, Andronicus made the first complete edition and arranged the works by subject, and the corpus's disorder tells against a single editor.", ["F13", "F14", "F43", "F20", "F22", "F21"]),
 (2, "Some works are products of Aristotle's school or successors, Theophrastus and Strato among them, and the pseudo-Aristotelian works began in the Peripatetic school.", ["F40", "F41", "F47", "F48"]),
 (2, "Consensus on the authenticity of the modern corpus is high and the burden of proof lies on the case against a work; no stylistic chronology of the works is secure.", ["F16", "F15", "F19", "F42"]),
 (3, "Wikipedia has no article under the name Plato–Aristotle authorship.", ["F45"]),
]

P = {
 "lede": ("is the question of who made the writings received under the names Plato and Aristotle: the field composes it as two authors' problems of authenticity, and the Crimson Hexagonal Archive reads the corpus as one heteronymic configuration, with two makers not established by the passages read as settling them.",
          ["F26", "F16", "D1754-01", "D1576-08", "V1-01", "F45"]),
 "sections": [
  ("●", "Two corpora as received", [
    ("Plato", "roughly thirty-five dialogues and thirteen letters; Plato speaks in no voice of Plato's own; late dialogues grouped by style.", ["F25", "F32", "F50", "F2", "F3", "F4", "F31", "D1733-09", "F5", "F6", "F37", "D1576-16"]),
    ("Platonic authenticity", "spuria and debated dialogues; the Letters, all but the Seventh generally held forgeries.", ["F7", "F46", "F26", "F27", "F28", "F29", "F30", "F33", "F51", "F34", "F1", "F52", "F35", "F36"]),
    ("Aristotle", "extant treatises under the name, Bekker's 1831 edition; lecture notes of the circle; the dialogues lost; ninth-century manuscripts, doublets, Andronicus.", ["F8", "F38", "F17", "F49", "F10", "F18", "F39", "F24", "F11", "F12", "F23", "F44", "F13", "F14", "F21", "F43", "F20", "F22"]),
    ("Pseudo-Aristotle", "school products and successors' works; high consensus on the modern corpus; no secure chronology.", ["F40", "F41", "F48", "F47", "F9", "F16", "F15", "F19", "F42"]),
    ("Two classes", "Platonic spuria doubted on internal grounds inside the tetralogies; Aristotelian pseudepigrapha later, on external evidence.", ["D1576-12", "D1576-13", "D123-08"])]),
  ("●", "The Second Letter", [
    ("314c", "no writing of Plato; the sayings of a Socrates become beautiful and new (σύγγραμμα Πλάτωνος οὐδὲν).", ["F53", "F54", "D1579-02", "D1579-01", "D1579-10"]),
    ("The edition", "an edition of a received character, Aristophanes' Socrates; the maker withdraws; authenticity not needed.", ["D1579-03", "D1579-06", "D1579-04", "D1579-05", "D1579-07", "D1579-12", "D1579-08", "D1579-09", "D1733-11"])]),
  ("●", "The configuration", [
    ("Positions", "Socrates the orthonym, who did not write; Plato the survival-heteronym; Aristotle the systematizing-heteronym (May 2026).", ["D123-01", "D1754-01", "D123-02", "D123-03", "D123-04", "D123-09", "D123-13", "D123-14"]),
    ("Against the biological model", "Kahn's one author, one body; a layer added to the orthodox reading; four bodies of evidence.", ["D123-07", "D123-10", "D123-11", "D123-06", "D1754-03"])]),
  ("●", "Two makers at the passages", [
    ("Many and One", "four propositions, one word must move; the texts give the sequence and leave the count open; one maker offered as a reading.", ["D1576-01", "D1576-02", "D1576-03", "D1576-04", "D1576-05", "D1576-06", "D1576-07", "D1576-08", "D1576-17", "D1576-14", "D1576-15", "D1576-10", "D1576-11"]),
    ("Measurement", "a null either way: inheritance observable, embodiment not; separation licenses no maker count.", ["D1572-01", "D1572-02", "D1572-03", "D1572-04", "D1834-01", "D1834-02"])]),
  ("●", "The filing", [
    ("Legitimately Many", "several makers filed before argued; the wills through the school's channel; the count affirmed at two of 79 loci, both machine compositions.", ["D1733-01", "D1733-02", "D1733-03", "D1733-04", "D1733-05", "D1733-06", "D1733-07", "D1754-04", "D1754-05"]),
    ("Ghost catalogues", "each lost body extant under the other name.", ["D1590-01", "D1590-02", "D1590-03"])]),
  ("●", "The production model", [
    ("Hypothesis", "one self-dividing maker (October 2026); one maker, legitimately many; public line and held line.", ["D1754-02", "D1658-01", "D1733-08", "D1767-01", "D1767-02", "D1806-01"]),
    ("Bounds", "no single historical person claimed at the seed; ranks below the external record; no hoax; does not decide who wrote.", ["D123-05", "D123-12", "D136-01", "D1579-11", "D1576-09", "D1576-18", "D1733-10", "D1734-02", "D1734-01", "D1590-04", "D1754-06"])]),
  ("●", "At the addresses", [
    ("1 January 2027", "authorship composed as authenticity, author by author; the heteronymic reading absent.", ["CAP-1-03", "CAP-1-01", "CAP-1-04", "CAP-1-02"]),
    ("The framework's terms", "adopted (June 2026), its author pluralized (October), attributed (December).", ["D167-01", "CAP-3-01", "CAP-2-01", "CAP-2-02", "CAP-4-01", "D1754-07", "CAP-5-01"])]),
 ],
 "open": [
  ("How many embodied makers produced the two corpora? The archive's papers hold that the passages read do not establish two, offer one as a reading, and rank their claim below the external record; the production model of one self-dividing maker is a hypothesis.",
   ["D1576-08", "D1576-09", "D1658-01", "D1733-10"], "interpretation (#1576); hypothesis (#1658)", "an epigraphic, papyrological or transmissional witness outside the corpus's own tradition that divides the corpus by maker (#1754 Q6); a documented comparator (#1733 §1.0)"),
  ("Is the Second Letter Plato's? The field holds all but the Seventh Letter generally forgeries, and one historian holds the question unanswerable beyond doubt; the archive's reading of 314c does not depend on the answer.",
   ["F51", "F35", "F54", "D1579-08"], "documented (field); interpretation (archive)", "the print collation the archive names as pending for 314c (Moore-Blunt, OCT); no external witness is named"),
  ("Whether a school or a collaboration is a rival to the one-maker reading: the field holds some works products of the school and of successors; the archive classes a school as a form of the received reading.",
   ["F40", "F41", "D1754-05"], "attributed (field); interpretation (archive)", "a production model that names a warrant on one of the four bodies or a documented comparator (#1754 §7.9)"),
  ("Wikidata was unreachable (HTTP 429), and Wikipedia's article for the Platonic spuria (Pseudo-Platonica) refused the request; neither is in the field.",
   ["F46"], "documented (the fetch record)", "a later fetch, recorded"),
 ],
}

P_B = {
 "lede": ("is the question of the authenticity of the works received under each name: Plato's dialogues and letters, some spurious or debated, and Aristotle's treatises, lecture notes with doublets, edited by Andronicus, with works of the school absorbed; no Wikipedia article carries the name.",
          ["F26", "F25", "F50", "F7", "F8", "F18", "F14", "F43", "F40", "F45"]),
 "sections": [
  ("●", "Plato", [
    ("The corpus", "dialogues and thirteen letters; no voice of Plato's own; late group by style.", ["F25", "F32", "F50", "F2", "F3", "F4", "F31", "F5", "F6", "F37"]),
    ("Authenticity", "spuria, debated dialogues, the Letters; the Second Letter's beautiful and new Socrates.", ["F7", "F46", "F26", "F27", "F28", "F29", "F30", "F33", "F51", "F34", "F1", "F52", "F35", "F36", "F53", "F54"])]),
  ("●", "Aristotle", [
    ("The corpus", "extant works under the name; Bekker; lecture notes; lost dialogues; transmission.", ["F8", "F38", "F17", "F49", "F10", "F18", "F39", "F24", "F11", "F12", "F23", "F44", "F13", "F14", "F21", "F43", "F20", "F22"]),
    ("Authenticity", "school products and pseudo-Aristotle; high consensus; no secure chronology.", ["F40", "F41", "F48", "F47", "F9", "F16", "F15", "F19", "F42", "F45"])]),
 ],
 "open": [],
}

# translation table (mixed case): (lineage, field claims, archive claims beside, translation, status)
TR_COUNT = "translated (the count and kind of the makers: the witness sense)"
TR_EQ = "untranslated (equal case)"
TRANSLATION = [
 ("the voice of the dialogues", ["F2", "F3", "F4", "F31"], ["D1733-09", "D1579-04", "D123-03"],
  "the received description of the Platonic position's self-effacement, read by the archive as the position's own mode: the position never speaks in its own voice, the made character receives the authorship (the survival-heteronym)", TR_COUNT),
 ("Aristotle as witness to Plato", ["F28", "F29"], ["D123-13", "D1576-10", "D1733-02"],
  "testimony of the systematizing position on the survival position (Metaphysics A 6 as self-documentation); the teaching relation unattested in either corpus; the witnesses reaching the reader through the school's channel", TR_COUNT),
 ("the treatises as school texts", ["F10", "F18", "F24", "F39"], ["D1767-02", "D1572-02"],
  "the treatises received as lecture notes of a circle: on the archive's hypothesis the held line; the master-and-disciple relation one a heteronymic system instantiates", TR_COUNT),
 ("Aristotle's lost dialogues", ["F11", "F12", "F23", "F44"], ["D1590-01", "D1590-02"],
  "the lost bodies the catalogues file under one name while a body stands extant under the other (the ghost catalogues)", TR_COUNT),
 ("pseudo-Aristotle", ["F9", "F40", "F41", "F47", "F48"], ["D1754-05", "D1576-12"],
  "the school-and-successors reading, which the archive classes as a form of the received many-maker reading; the pseudepigrapha kept apart as a class attributed later, on external evidence", TR_COUNT),
 ("the Letters", ["F1", "F32", "F33", "F34", "F35", "F36", "F50", "F51", "F52"], ["D1579-08", "D1579-09", "D1733-11"],
  "untranslated: carried as received; the archive's reading of 314c stands beside it and needs no decision on authenticity", TR_EQ),
 ("the Second Letter's sentence", ["F53", "F54"], ["D1579-02", "D1579-03", "D1579-10"],
  "untranslated: the field's rendering of 314c carried as received; the archive reads the same sentence as an edition and keeps the idealization reading as its surface", TR_EQ),
 ("the Platonic spuria and dubia", ["F7", "F25", "F26", "F27", "F30", "F46"], ["D1576-12", "D1576-13"],
  "untranslated: the authenticity question within the name, carried as received; the archive keeps the two disputed classes apart and forgoes athetesis by style", TR_EQ),
 ("stylometry and the order of the works", ["F5", "F6", "F19", "F37", "F42"], ["D1576-16", "D1834-01", "D1576-15"],
  "untranslated: the field's stylometry carried as received; the archive adds that the ordering was built partly from the partition and that no separation licenses a maker count", TR_EQ),
 ("the Aristotelian corpus", ["F8", "F17", "F38", "F49"], ["D1576-12"],
  "untranslated: the field's definition of the corpus carried as received", TR_EQ),
 ("the transmission", ["F13"], ["D1733-02"], "untranslated: carried as received", TR_EQ),
 ("doublets and editorial compilation", ["F14", "F20", "F21", "F43"], ["D1733-05"],
  "untranslated: the field's account of the edition carried as received; the archive adds that reassignments between names kept the count fixed", TR_EQ),
 ("the consensus and its burden", ["F15", "F16", "F22"], ["D1733-05", "D1754-04"],
  "untranslated: the consensus on authenticity within the name carried as received; the archive's finding on the count of makers stands beside it", TR_EQ),
 ("Wikipedia at the name", ["F45"], ["CAP-1-02"], "untranslated: the record of the article's absence", TR_EQ),
]

IMAGES = [
 {"file": "Plato_Silanion_Musei_Capitolini_MC1377.jpg", "after_para": 1,
  "caption": "Portrait of Plato, a Roman copy of the portrait made by Silanion for the Academy (Musei Capitolini, MC 1377)."},
 {"file": "Aristotle_Altemps_Inv8575.jpg", "after_para": 3,
  "caption": "Bust of Aristotle, a Roman marble copy after a Greek bronze by Lysippos (Palazzo Altemps, Rome)."},
]
