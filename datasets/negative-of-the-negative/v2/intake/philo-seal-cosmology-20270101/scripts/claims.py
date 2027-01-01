"""Claim ledgers of the /non row philo-seal-cosmology (2027-01-01): field (B_D, B_R), the ranked pool (B_O, recorded,
never evidence), the archive (deposits, CAP). Every quote is checked by build_row.py against its saved text, the
transcript, the deposit text or the registry, and archive quotes are located by offset. Adapted from the the-logos intake
(2027-01-01), itself adapted from operative-semiotics (2026-12-31) and longinus-on-the-sublime (2026-11-17)."""

IN = "datasets/negative-of-the-negative/v2/intake/philo-seal-cosmology-20270101/"
SLUG_ENTRY = "philo-seal-cosmology-bare-aio-20270101"      # the address's registry entry (ADDR-07b5ff27eb6c)
SLUG_T = "philo-seal-cosmology-bare-aio-20270101"          # T: the entry itself (OBS-60e2f4e0b723)
RAW_T = "rebuild/capture-registry/intake-20270101-non-received/run-philo-seal-cosmology.txt"
RAW_SHA = "ab4b2c76d6986b53c91be096721ff24b2dc71a2b94d034eecef7ee3c6f45e043"
ADDRESS = "Philo's seal cosmology"
CHIPS = ["Digital Commons @ Andrews University +2", "Brill +3", "Wikipedia +1"]

# ---- field sources -------------------------------------------------------------------------------------------
# id, origin, pool, card label, kind, files (saved text), fetch ids, title_only, role
SOURCES = [
    ("B1", "card", "B_D", "Digital Commons @ Andrews University — Robert Kerry McIver, \"'Cosmology' as a Key to the Thought-World of Philo of Alexandria\", Andrews University Seminary Studies 26.3 (1988) (T's first chip, 'Digital Commons @ Andrews University +2')",
     "the chip names the site only; the page found by the site and the ranked result beneath T from the same site (B_O n=2: the PDF, 'by RK McIver · 1988'): the article's landing page fetched 2027-01-01 (HTTP 200; title, author, citation); its PDF refused (HTTP 403, a bot check), one request with the row's agent string, not retried by another route; the ranked snippet stands as the article's text",
     ["B1-andrews-landing.txt", "O-ranked-results-20270101.txt"], ["B1-andrews-landing", "B1-andrews-mciver-pdf"], False,
     "the first chip on T (after the paragraph on the two-stage creation); the two sources behind '+2' are not in the paste"),
    ("B2", "card", "B_D", "Brill (T's second chip, 'Brill +3'; the site label only)",
     "no title, snippet or URL in the paste, and no ranked result from the site beneath T: the card cannot be found by title and site, so nothing was fetched; recorded as title-only and unreadable (Wikidata lists among the works named for Philo a Brill monograph, 'Philo of Alexandria and the Timaeus of Plato' (1986); nothing in the paste ties the chip to it)",
     [], [], True,
     "the second chip on T (after the paragraph on the Logos as the archetypal seal); the three sources behind '+3' are not in the paste"),
    ("B3", "card", "B_D", "Wikipedia — Philo (T's third chip, 'Wikipedia +1'; the article ranked fifth beneath T in the paste, B_O n=5; fourth in the registry's organic_results)",
     "the chip names the site only; the article found by the ranked result from the same site ('Philo', en.wikipedia.org): the rendered page and the raw wikitext each requested once with the row's agent string and refused, HTTP 429 ('Too many requests'), not retried by another route; the ranked snippet stands as its text",
     ["O-ranked-results-20270101.txt"], ["B3-wikipedia-philo-page", "B3-wikipedia-philo-raw"], False,
     "the third chip on T (after the paragraph on creation without diminishment); the source behind '+1' is not in the paste"),
    ("B4", "reference_work", "B_R", "Internet Encyclopedia of Philosophy — Philo of Alexandria (Marian Hillar; ranked ninth beneath T in the paste, B_O n=9; eighth in the registry's organic_results)",
     "the article at https://iep.utm.edu/philo/, fetched 2027-01-01 (HTTP 200, text extracted); its ranked snippet quotes Migr. 103",
     ["B4-iep-philo.txt"], ["B4-iep-philo"], False,
     "B_R: the standard open reference on Philo; ranked beneath T, never evidence of what T drew on (v0.11 §3.1)"),
    ("B5", "reference_work", "B_R", "Stanford Encyclopedia of Philosophy — Philo of Alexandria (first published 5 February 2018, substantive revision 16 August 2022; ranked sixth beneath T in the paste, B_O n=6; fifth in the registry's organic_results)",
     "the entry at https://plato.stanford.edu/entries/philo/, fetched 2027-01-01 (HTTP 200, text extracted)",
     ["B5-sep-philo.txt"], ["B5-sep-philo"], False,
     "B_R: the standard open reference on Philo"),
    ("B6", "wikidata", "B_R", "Wikidata — search for 'Philo of Alexandria' (Q189597 and the works of the name)",
     "wbsearchentities requested once with the row's agent string, 2027-01-01 (HTTP 200)",
     ["B6-wikidata-search.txt"], ["B6-wikidata-search"], False,
     "B_R: the reference graph's identification of the person, and the works that carry the name"),
    ("B7", "seated_original", "B_R", "Philo of Alexandria, seated (EA-CORPORA-01/07, #1505; Cohn–Wendland via First1KGreek): De opificio mundi 6, 16–20, 24–25, 34, 129, 134; De specialibus legibus 1.47–48; De migratione Abrahami 103; De plantatione 18; De sacrificiis Abelis et Caini 65",
     "the seated files data/corpora/philo/text/tlg001, tlg024, tlg014, tlg010, tlg004, sections copied verbatim by scripts/seat_excerpts.py (sources/seated-records.json holds each file's sha256 and each section's offset)",
     ["BR-seated-philo-seal-passages.txt"], [], False,
     "B_R: the field's primary texts held by the archive, quoted in the original (brief: seated originals are field sources)"),
]

W1 = "McIver 1988 (AUSS 26.3); the landing page and the ranked snippet read 2027-01-01"
W3 = "the ranked snippet of the article, read 2027-01-01 (the page refused)"
W4 = "undated article (IEP), fetched 2027-01-01"
W5 = "SEP entry, 2018, rev. 2022; fetched 2027-01-01"
W6 = "Wikidata, read 2027-01-01"
W7 = "Philo (1st c. CE), seated Cohn–Wendland"

# id, source, locus, quote, claim, modality, kind, kernel, const, lineage, date
FIELD = [
    ("F1", "B1", "landing page: title, author, citation", "\"Cosmology\" as a Key to the Thought-World of Philo of Alexandria",
     "a study of Philo's cosmology as the key to Philo's thought-world (McIver 1988)", "documented", "fact", False, False, "the reference literature", W1),
    ("F2", "B1", "ranked snippet (B_O n=2; the PDF refused)", "In the following discussion I shall first treat briefly Philo's concepts regarding several basic aspects of his cosmology-the. Creation, God's nature, and the ...",
     "the article treats creation and God's nature as basic aspects of Philo's cosmology", "documented", "fact", False, False, "the reference literature", W1),
    ("F3", "B3", "ranked snippet (B_O n=5; the page refused)", "Philo used philosophical allegory to harmonize the Hebrew Bible, mainly the Torah, with Greek philosophy.",
     "Philo harmonized the Hebrew Bible, mainly the Torah, with Greek philosophy by allegory", "documented", "definition", True, False, "Philo and the method", W3),
    ("F4", "B6", "Q189597, description", "Hellenistic Jewish philosopher who lived in Alexandria (c. 20 BCE-c. 50 CE)",
     "Philo: a Hellenistic Jewish philosopher of Alexandria, c. 20 BCE – c. 50 CE", "documented", "definition", True, False, "Philo and the method", W6),
    ("F5", "B5", "1.1 Philo Alexandrinus", "The consensus is that he lived between the end of the first century BCE and the middle of the first century CE",
     "the consensus on Philo's dates", "documented", "fact", False, False, "Philo and the method", W5),
    ("F6", "B4", "2. Philo's Works and Their Classification", "In his attempt to reconcile the Greek way of thinking with his Hebrew tradition he had antecedents such as Pseudo-Aristeas and Aristobulus.",
     "the reconciliation of Greek thought and Hebrew tradition had antecedents", "documented", "fact", False, False, "Philo and the method", W4),
    ("F7", "B5", "4.5 Creation and anthropology", "The De opificio was often defined as a Jewish version of the Timaeus (Sterling 1993).",
     "De opificio mundi often defined as a Jewish Timaeus", "attributed", "interpretation", True, False, "the two-stage creation", W5),
    ("F8", "B5", "4.5 Creation and anthropology", "God’s first task—though Philo refuses to admit the historicity of Creation (Runia 2001: 156–162)—was acting as architect to elaborate His project, i.e., to structure the intelligible world, conceived as the model of the corporeal one and established in the logos.",
     "God first acts as architect, structuring the intelligible world as the model of the corporeal one, established in the logos", "documented", "definition", True, True, "the two-stage creation", W5),
    ("F9", "B7", "De opificio mundi 16 (seated)", "βουληθεὶς τὸν ὁρατὸν κόσμον τουτονὶ δημιουργῆσαι προεξετύπου τὸν νοητόν",
     "wishing to fashion this visible world, God first stamped out the intelligible one", "documented", "fact", True, False, "the two-stage creation", W7),
    ("F10", "B7", "De opificio mundi 18 (seated)", "εἶθ’ ὥσπερ ἐν κηρῷ τῇ ἑαυτοῦ ψυχῇ τοὺς ἑκάστων δεξάμενος τύπους ἀγαλματοφορεῖ νοητὴν πόλιν",
     "the architect, receiving the impressions of each part in the architect's own soul as in wax, carries an intelligible city", "documented", "fact", False, False, "the two-stage creation", W7),
    ("F11", "B7", "De opificio mundi 20 (seated)", "ἀλλ’ ἐνεσφράγιστο τῇ τοῦ τεχνίτου ψυχῇ, τὸν αὐτὸν τρόπον οὐδ’ ὁ ἐκ τῶν ἰδεῶν κόσμος ἄλλον ἂν ἔχοι τόπον ἢ τὸν θεῖον λόγον",
     "as the planned city was sealed into the craftsman's soul, the world of ideas has no place but the divine Logos", "documented", "fact", True, False, "the two-stage creation", W7),
    ("F12", "B5", "4.3 Powers of God and logos", "The logos, God’s organon in the creation of the world, is described in Opif. 20 as “the place of the Ideas”, a metaphoric expression since for Philo the intelligible world could not be contained in a place.",
     "the logos, God's instrument, 'the place of the Ideas' (Opif. 20), a metaphor", "documented", "interpretation", False, False, "the two-stage creation", W5),
    ("F13", "B7", "De opificio mundi 24 (seated)", "οὐδὲν ἂν ἕτερον εἴποι τὸν νοητὸν κόσμον εἶναι ἢ θεοῦ λόγον ἤδη κοσμοποιοῦντος",
     "the intelligible world is nothing other than the Logos of God already making the world", "documented", "fact", False, False, "the archetypal seal", W7),
    ("F14", "B7", "De opificio mundi 25 (seated)", "ἡ ἀρχέτυπος σφραγίς, ὅν φαμεν νοητὸν εἶναι κόσμον, αὐτὸς ἂν εἴη [τὸ παράδειγμα, ἀρχέτυπος ἰδέα τῶν ἰδεῶν] ὁ θεοῦ λόγος",
     "the archetypal seal, the intelligible world, is the Logos of God (the model, the archetypal idea of ideas)", "documented", "definition", True, True, "the archetypal seal", W7),
    ("F15", "B4", "3. Philosophy, creation", "“It is manifest also, that that archetypal seal, which we call that world which is perceptible only to the intellect, must itself be the archetypal model, the Idea of Ideas, the Logos of God” (Op. 25).",
     "the IEP's translation of Opif. 25", "attributed", "fact", False, False, "the archetypal seal", W4),
    ("F16", "B4", "3. Philosophy, creation", "Philo reasons that by analogy to the biblical version of the creation of man in the image of God, so the visible world as such must have been created in the image of its archetype present in the mind of God.",
     "the world made in the image of its archetype in God's mind, by analogy with the creation of man in God's image", "documented", "interpretation", False, False, "the archetypal seal", W4),
    ("F17", "B7", "De migratione Abrahami 103 (seated)", "ἐκείνη μὲν ἡ σφραγὶς ἰδέα ἐστὶν ἰδεῶν, καθ’ ἣν ὁ θεὸς ἐτύπωσε τὸν κόσμον, ἀσώματος δήπου καὶ νοητή",
     "the seal on the high priest's plate is the idea of ideas by which God stamped the world, incorporeal and intelligible", "documented", "fact", True, False, "the archetypal seal", W7),
    ("F18", "B4", "3. Philosophy, creation", "Interpreting the garment of the high priest (Exod. 28:34; 36) Philo states: “But the seal is an Idea of Ideas, according to which God fashioned the world, being an incorporeal Idea, comprehensible only by the intellect” (Mig. 103).",
     "the IEP's reading of Migr. 103, from the high priest's garment", "attributed", "fact", False, False, "the archetypal seal", W4),
    ("F19", "B4", "3. Philosophy, creation", "The invisible intelligible world which was used by the Logos as a model for creation or rather formation of the visible world from the (preexisting) unformed matter was created in the mind of God",
     "the intelligible world, the Logos's model for forming the visible world from unformed matter, created in God's mind", "documented", "interpretation", False, False, "the archetypal seal", W4),
    ("F20", "B7", "De opificio mundi 34 (seated)", "ἀλλὰ πάντα ἰδέαι καὶ μέτρα καὶ τύποι καὶ σφραγῖδες, εἰς γένεσιν ἄλλων ἀσώματα σωμάτων",
     "on the first day all are ideas, measures, types and seals, incorporeal things for the generation of bodies", "documented", "fact", False, False, "the seal and its impressions", W7),
    ("F21", "B7", "De opificio mundi 129 (seated)", "τὰς ἀσωμάτους καὶ νοητὰς ἰδέας παρίστησιν, ἃς τῶν αἰσθητῶν ἀποτελεσμάτων σφραγῖδας εἶναι συμβέβηκε",
     "the incorporeal and intelligible ideas are the seals of the sensible products", "documented", "fact", False, False, "the seal and its impressions", W7),
    ("F22", "B4", "3. Philosophy, creation", "Forms, though inapprehensible in essence, leave an impress and a copy and procure qualities and shapes to shapeless things and unorganized matter.",
     "Forms leave an impress and a copy and give qualities and shapes to unorganized matter", "documented", "interpretation", True, False, "the seal and its impressions", W4),
    ("F23", "B4", "4. the Forms", "Forms exist forever though the impressions they make may perish with the substance on which they were made (Det. 75-77; Mut. 80, 122. 146; Cher. 51).",
     "the Forms endure though their impressions perish with their substance", "documented", "interpretation", False, False, "the seal and its impressions", W4),
    ("F24", "B7", "De specialibus legibus 1.47 (seated)", "οἷαι αἱ παρ’ ὑμῖν σφραγῖδες — ὅταν γὰρ προσενεχθῇ κηρὸς ἤ τις ὁμοιότροπος ὕλη, μυρίους ὅσους τύπους ἐναπομάττονται, μηδὲν ἀκρωτηριασθεῖσαι μέρος, ἀλλ’ ἐν ὁμοίῳ μένουσαι",
     "God's powers are like seals: pressed on wax they stamp countless impressions, losing no part and remaining as they were", "documented", "fact", True, False, "the powers as seals", W7),
    ("F25", "B7", "De specialibus legibus 1.48 (seated)", "ὀνομάζουσι δ’ αὐτὰς οὐκ ἀπὸ σκοποῦ τινες τῶν παρ’ ὑμῖν ἰδέας",
     "some not amiss call these powers ideas", "documented", "fact", False, False, "the powers as seals", W7),
    ("F26", "B4", "4. the Forms", "Philo explicitly identifies Forms with God’s powers.",
     "the Forms identified with God's powers", "documented", "interpretation", False, False, "the powers as seals", W4),
    ("F27", "B5", "4.3 Powers of God and logos", "His two main powers are the “creative power” (theos) and “regal power” (kyrios) (Cher. 27–8).",
     "the two main powers: creative and regal", "documented", "fact", False, False, "the powers as seals", W5),
    ("F28", "B5", "4.3 Powers of God and logos (quoting Radice 2009: 136)", "the philosophical doctrine of the powers… allowed Philo to maintain both the oneness of God despite His many names and epithets, and the transcendence of God despite His action on the world.",
     "the doctrine of the powers keeps God one and transcendent though acting on the world (Radice)", "attributed", "interpretation", True, False, "the powers as seals", W5),
    ("F29", "B5", "4.3 Powers of God and logos", "In fact, the logos is only God’s shadow, His image, the instrument by which He created the world",
     "the logos only God's shadow, image and instrument of creation", "documented", "interpretation", False, False, "the powers as seals", W5),
    ("F30", "B4", "3. Philosophy, creation", "This may seem a controversial point whether the primordial matter was preexistent or was created ex nihilo. Philo’s view is not clearly stated and there are seemingly contradictory statements.",
     "whether matter preexisted or was created from nothing is not clearly stated in Philo", "documented", "fact", True, True, "the powers as seals", W4),
    ("F31", "B7", "De plantatione 18 (seated)", "δόκιμον εἶναι νόμισμα σημειωθὲν καὶ τυπωθὲν σφραγῖδι θεοῦ, ἧς ὁ χαρακτήρ ἐστιν ὁ ἀίδιος λόγος",
     "the rational soul an approved coin marked and struck with the seal of God, whose impress is the eternal Logos", "documented", "fact", True, False, "the soul and the law", W7),
    ("F32", "B7", "De opificio mundi 134 (seated)", "ὁ δὲ κατὰ τὴν εἰκόνα ἰδέα τις ἢ γένος ἢ σφραγίς, νοητός, ἀσώματος, οὔτ’ ἄρρεν οὔτε θῆλυ, ἄφθαρτος φύσει",
     "the human after the image is an idea, a genus or a seal, intelligible, incorporeal, neither male nor female, incorruptible", "documented", "fact", False, False, "the soul and the law", W7),
    ("F33", "B4", "3. Philosophy, knowledge of God", "we have an impression of God in our mind, which is nothing but a tiny fragment of the Logos pervading the whole universe, not separated from its source, but only extended",
     "an impression of God in the mind, a fragment of the Logos", "documented", "interpretation", False, False, "the soul and the law", W4),
    ("F34", "B5", "4.4 The Law of Nature", "The law of Moses thus has an ambiguous status, since it is sometimes said to be the Natural Law itself, and sometimes an image, eikôn, of it.",
     "the law of Moses sometimes the Natural Law itself, sometimes its image (eikôn)", "documented", "interpretation", True, True, "the soul and the law", W5),
    ("F35", "B7", "De opificio mundi 6 (seated)", "ὡς γὰρ τῶν κολοσσιαίων μεγεθῶν τὰς ἐμφάσεις καὶ ἡ βραχυτάτη σφραγὶς τυπωθεῖσα δέχεται",
     "as even the smallest seal, when stamped, receives the outlines of colossal magnitudes (of the account of creation itself)", "documented", "fact", False, False, "the texts of the doctrine", W7),
    ("F36", "B7", "De sacrificiis Abelis et Caini 65 (seated)", "ὁ γὰρ θεὸς λέγων ἅμα ἐποίει, μηδὲν μεταξὺ ἀμφοῖν τιθείς",
     "God in speaking was at the same time making, setting nothing between the two", "documented", "fact", False, False, "the texts of the doctrine", W7),
]

# the ranked pool B_O: the ordinary results beneath T, in order, from the raw paste (recorded, never evidence)
B_O = [
    {"n": 1, "site": "scielo.org.za", "title": "Elements of the universe in Philo's De Vita Mosis: Cosmological theology or ...", "snippet": "He explicitly mentions in De Vita Mosis that 'the elements of the universe of which the world was made, were earth, water, air, and fire' and closely connects ...", "is": "a journal article (the four elements); 'Missing: seal'", "archive_or_own_site": False, "fetched": None},
    {"n": 2, "site": "Digital Commons @ Andrews University", "title": "\"cosmology\" as a key to the thought-world of phil0 of alexandria1", "snippet": "In the following discussion I shall first treat briefly Philo's concepts regarding several basic aspects of his cosmology-the. Creation, God's nature, and the ...", "is": "B1 (the PDF refused; this snippet stands as B1's text)", "archive_or_own_site": False, "fetched": "B1 (HTTP 403)"},
    {"n": "paa", "site": "People also ask", "title": "Did Philo believe in God? · Did Philo speak Hebrew? · What was Philo's philosophy? · What was Philo known for?", "snippet": None, "is": "the question strip", "archive_or_own_site": False, "fetched": None},
    {"n": 3, "site": "Medium · Jeff Barlatier (Doctoral Candidate)", "title": "The Rulers and Government of the Cosmos: Philo's Vision of Yahweh's Order", "snippet": "Philo's vision reminds us that worship is never a human abstraction. It is participation in the cosmic order established by Yahweh, the one true ...", "is": "a blog essay; 'Missing: seal'", "archive_or_own_site": False, "fetched": None},
    {"n": 4, "site": "ResearchGate", "title": "(PDF) Elements of the universe in Philo's De Vita Mosis : Cosmological theology or ...", "snippet": "PDF | It is the intention of this article to investigate how Philo's understanding of the universe, and particularly its four basic elements as taught.", "is": "the same article as n=1; 'Missing: seal'", "archive_or_own_site": False, "fetched": None},
    {"n": 5, "site": "Wikipedia", "title": "Philo", "snippet": "Philo used philosophical allegory to harmonize the Hebrew Bible, mainly the Torah, with Greek philosophy. His method followed the practices of both Jewish ...", "is": "B3 (the page refused; this snippet stands as B3's text)", "archive_or_own_site": False, "fetched": "B3 (HTTP 429)"},
    {"n": 6, "site": "Stanford Encyclopedia of Philosophy", "title": "Philo of Alexandria - Stanford Encyclopedia of Philosophy", "snippet": "In Stoicism, logos is God; in Philo it corresponds to his specific doctrine of the dunameis, the powers of God who created the world and governs ...", "is": "B5 (B_R)", "archive_or_own_site": False, "fetched": "B5"},
    {"n": 7, "site": "Answering Islam – Sam Shamoun Theology", "title": "Philo's Logos Theology", "snippet": "Philo declares God to be the “cause” of the universe, while the instrument is the “word of God through which it was framed, and the final cause ...", "is": "an apologetics blog", "archive_or_own_site": False, "fetched": None},
    {"n": 8, "site": "Loeb Classical Library", "title": "PHILO, On the Account of the World's Creation Given by Moses", "snippet": "A Book of Laws, says Philo, is fitly prefaced by a Cosmogony. The theme dealt with by a Cosmogony is, indeed, too lofty for adequate treatment. In Moses' ...", "is": "the Loeb edition's page (paywalled body; outside the commons, not pursued); 'Missing: seal cosmology'", "archive_or_own_site": False, "fetched": None},
    {"n": 9, "site": "Internet Encyclopedia of Philosophy", "title": "Philo of Alexandria | Internet Encyclopedia of Philosophy", "snippet": "Philo states: “But the seal is an Idea of Ideas, according to which God fashioned the world, being an incorporeal Idea, comprehensible only by ...", "is": "B4 (B_R)", "archive_or_own_site": False, "fetched": "B4"},
]

# T's claims (the registry's transcript string)
T_CLAIMS = [
    ("T1-1", "definition", "Philo of Alexandria uses the metaphor of an archetypal seal (sphragis) to explain how a wholly transcendent God creates and orders the physical universe without directly mixing with matter.", "no chip"),
    ("T1-2", "definition: the Logos", "Philo presents the divine Logos (Word/Reason) as the incorporeal seal that stamps its form onto unformed matter to produce the visible world.", "no chip"),
    ("T1-3", "the two-stage creation", "In De Opificio Mundi (On the Creation of the World), Philo divides creation into two realms.", "chip: Digital Commons @ Andrews University +2"),
    ("T1-4", "the two-stage creation: the architect", "much like an architect planning a city in their mind before laying a single stone", "chip: Digital Commons @ Andrews University +2"),
    ("T1-5", "the Logos as the archetypal seal", "Philo identifies this intelligible blueprint with the Logos, calling it the \"Idea of Ideas\" and the \"archetypal seal\" (archetypos sphragis).", "chip: Brill +3"),
    ("T1-6", "the Logos as the archetypal seal: the wax", "Just as an engraved signet ring presses its pattern into soft wax, the Logos impresses rational structure, order, and individual forms onto passive, chaotic matter.", "chip: Brill +3"),
    ("T1-7", "creation without diminishment", "Philo notes that a single physical seal can stamp thousands of impressions into wax or clay while remaining completely intact and unchanged—and even if the physical impressions are destroyed, the seal itself endures.", "chip: Wikipedia +1"),
    ("T1-8", "the human soul", "Philo argues that the human rational mind is stamped by the Logos, making the Logos the true archetype of humanity.", "no chip"),
    ("T1-9", "the Mosaic Law", "he views the Torah (Mosaic Law) as the written imprint of this same cosmic seal, meaning that living by the Law aligns a human soul with the underlying rational order of the universe.", "no chip"),
    ("T1-10", "the divine powers", "Philo describes God's creative and ruling powers as secondary \"seals\" or intelligible forces that stamp qualities, boundaries, and natural laws onto the physical elements (earth, water, air, and fire) and the concentric celestial spheres.", "no chip"),
    ("T1-11", "closer", "Later impact (how early Christian thinkers adapted Philo's Logos and seal imagery)", "content replaced by use: the offered focus areas"),
]

# ---- archive ledger (deposits) ---------------------------------------------------------------------------------
# id, dep, locus, quote, claim, kind, modality, strata, kernel, lineage
ARCH = [
    # #1484, the defining paper (the v1 row's source deposit, 'the interpretive ring')
    ("D1484-01", 1484, "§0 The claim, owned", "The Logos of the theologians is, before it is anything else, a piece of engineering: **a voice that survives its flesh by becoming an inscription that constitutes its receiver.**",
     "the Logos before doctrine: a voice that survives its flesh by becoming an inscription that constitutes its receiver (the chain's object)", "definition", "stipulation", ["R"], False, "the die made cosmology"),
    ("D1484-02", 1484, "§0 The claim, owned", "cosmologized at Alexandria, where the Logos becomes the seal by which the world is stamped",
     "the technology cosmologized at Alexandria, where the Logos becomes the seal by which the world is stamped", "definition", "interpretation", ["D", "R"], True, "the die made cosmology"),
    ("D1484-03", 1484, "§0 The claim, owned", "The **interpretive ring**: Plato naming Sappho in the *Phaedrus*; the tenth-Muse apparatus; Diotima as constructed transmission voice; Philo's seal cosmology. Strong, and readings.",
     "Philo's seal cosmology sits in the interpretive ring: strong, and readings", "fact", "self-description", ["D"], True, "the grades of the reading"),
    ("D1484-04", 1484, "§IV Alexandria: the die made cosmology", "Philo raises the mechanism to the rank of world-structure.",
     "Philo raises the mechanism to world-structure", "interpretation", "interpretation", ["D", "R"], False, "the die made cosmology"),
    ("D1484-05", 1484, "§IV Alexandria", "In *De Opificio Mundi* the intelligible cosmos is the plan in the architect's soul, and the Logos is the instrument and **seal**: the noetic world stands to the sensible as archetype to impression — σφραγίς and τύπος — creation as stamping, the world as what results when form is pressed into receiving material.",
     "in De opificio mundi the Logos is instrument and seal; the noetic world stands to the sensible as archetype to impression; creation as stamping", "interpretation", "interpretation", ["D"], True, "the die made cosmology"),
    ("D1484-06", 1484, "§IV Alexandria", "This is the treatise's ἀποτύπωσις written at the scale of Genesis — and it is Genesis's own verb that Longinus quotes: εἶπεν… καὶ ἐγένετο, speech become being, the fiat as the first impression.",
     "the seal cosmology as Peri Hypsous's ἀποτύπωσις at the scale of Genesis; the fiat as the first impression", "interpretation", "interpretation", ["D", "R"], False, "the junction with Peri Hypsous"),
    ("D1484-07", 1484, "§IV Alexandria", "Philo glosses that grammar exactly: ὁ θεὸς λέγων ἅμα ἐποίει — *God, in speaking, was at the same instant making* — no interval between utterance and act, which is the withheld-executor construction read from the divine side",
     "Philo's gloss, God in speaking was at once making, read as the withheld-executor construction from the divine side", "interpretation", "interpretation", ["D", "R"], False, "the junction with Peri Hypsous"),
    ("D1484-08", 1484, "§IV Alexandria", "At Alexandria the two vocabularies — the Greek critic's stamp and the Hebrew scripture's word — are already one system: **the Logos is the die of the world.**",
     "at Alexandria the critic's stamp and the scripture's word already one system: the Logos the die of the world", "interpretation", "interpretation", ["D"], True, "the die made cosmology"),
    ("D1484-09", 1484, "§IV Alexandria", "Whether the author of *Peri Hypsous* read Philo, met his circle, or received Genesis through Caecilius cannot be settled and is not settled here",
     "whether the author of Peri Hypsous read Philo, met his circle or received Genesis through Caecilius is not settled", "fact", "self-description", ["D"], True, "the junction with Peri Hypsous"),
    ("D1484-10", 1484, "§IV Alexandria, three strata", "What is *hard* is the juxtaposition: one treatise, Sappho at chapter 10 and the Mosaic fiat at 9.9, in the same critic's hand. What is *contextual* is the century: Alexandria articulating the Logos as seal while that treatise was written. What remains *conjectural* is the pathway — Philo, Caecilius, the author — and it is left conjectural.",
     "three strata held apart: the juxtaposition hard, the century contextual, the pathway conjectural", "fact", "self-description", ["D"], True, "the grades of the reading"),
    ("D1484-11", 1484, "§IV Alexandria", "**The junction itself is not the conjecture. It is the treatise's own address.**",
     "the junction is the treatise's own address, not the conjecture", "interpretation", "interpretation", ["D"], False, "the junction with Peri Hypsous"),
    ("D1484-12", 1484, "§VII The chain, stated once", "**Philo** raises the mechanism to cosmology: the Logos as the seal, creation as impression, the world as filled form.",
     "the chain's station: the Logos as the seal, creation as impression, the world as filled form", "definition", "interpretation", ["D", "R"], True, "the die made cosmology"),
    ("D1484-13", 1484, "n. 20", "Philo, *De Opificio Mundi* 16–25: the noetic cosmos as the architect's plan and archetypal seal (σφραγίς); creation as impression of the Logos.",
     "the paper's locus: De opificio mundi 16–25", "fact", "documented", ["D"], False, "the die made cosmology"),
    ("D1484-14", 1484, "§II The key", "it has reached for **Caecilius of Calacte** — the treatise's named antagonist, whom the Suda records as Jewish in religion — and beyond him for Philo's Alexandria and the circles where Genesis was Greek",
     "the scholarship on Peri Hypsous 9.9 has reached through Caecilius to Philo's Alexandria", "fact", "documented", ["D", "R"], False, "the junction with Peri Hypsous"),
    ("D1484-15", 1484, "Falsification Conditions", "The interpretive ring is falsified philologically at each named text.",
     "the interpretive ring falsified philologically at each named text", "falsification", "stipulation", ["D"], True, "the grades of the reading"),
    # #1757, the framework hologram: the station
    ("D1757-01", 1757, "§5.9 The stations, 4", "**Philo: the die made cosmology** — the Logos as the seal, creation as impression Records: #1486, #1496; at v1.5, #1758. Named by #1484 §VII.",
     "the fourth station of the Historical Logos: Philo, the die made cosmology", "definition", "stipulation", ["D", "R"], True, "the die made cosmology"),
    ("D1757-02", 1757, "§5.10 The bridges", "Catullus → Josephus, Philo → Peri Hypsous (conjectural), Peri Hypsous → Augustine",
     "the bridge Philo → Peri Hypsous marked conjectural", "fact", "self-description", ["D", "R"], False, "the junction with Peri Hypsous"),
    ("D1757-03", 1757, "§5.10 The bridges", "Philo → the Apocalypse, an argued dependence, entered at v1.5.",
     "the bridge Philo → the Apocalypse, an argued dependence", "fact", "self-description", ["R"], False, "the coin, the impress and the receiver"),
    ("D1757-04", 1757, "§5.10 The bridges", "the stations' order is #1484 §VII's order of statement; it asserts no simple linear transmission (INV-7).",
     "the stations' order asserts no simple linear transmission", "fact", "self-description", ["D"], True, "the grades of the reading"),
    # #1765, The Word That Became Text v2.3
    ("D1765-01", 1765, "I. The Lineage, 2", "The Logos as seal, image and many-named firstborn; a man whose name is Rising, said, if one thinks so, of one made of body and soul (*Conf.* 62, 146).",
     "the station restated: the Logos as seal, image and many-named firstborn; the man whose name is Rising", "interpretation", "interpretation", ["D", "R"], False, "the die made cosmology"),
    # #1836
    ("D1836-01", 1836, "The tradition before its names", "Philo is not a Jewish object to which Christians later applied Greek form. *De opificio mundi* already reads Genesis in the field of the *Timaeus* (Opif. 16–25).",
     "De opificio mundi already reads Genesis in the field of the Timaeus (Opif. 16–25)", "interpretation", "interpretation", ["D"], False, "the two-stage creation"),
    # #1866, In the Midst of the Seven v1.4: the coin and the stamp
    ("D1866-01", 1866, "7a.5", "an approved coin of that divine and unseen spirit, marked and struck with the seal of God, whose impress is the eternal Logos.",
     "Plant. 18 read: the rational soul struck with the seal of God, whose impress is the Logos", "fact", "documented", ["D"], False, "the coin, the impress and the receiver"),
    ("D1866-02", 1866, "7a.6", "The vocabulary is one vocabulary: μεταχαράττω, νόμισμα, χαρακτήρ, σφραγίς, τύπος, ἐναπομάσσομαι, ἐγχαράττω.",
     "the coin and stamp vocabulary one vocabulary across the treatises", "fact", "documented", ["D"], True, "the coin, the impress and the receiver"),
    ("D1866-03", 1866, "7a.6", "The chain, each link Philo's, the joining the reading's",
     "each link Philo's, the joining the reading's", "fact", "self-description", ["D"], True, "the coin, the impress and the receiver"),
    ("D1866-04", 1866, "7a.6", "Philo does not say that the Logos takes flesh in Ἰησοῦς. He builds the press, the coin, the impress and the one who receives it, and gives the receiver that name.",
     "Philo builds the press, the coin, the impress and the receiver, and names the receiver, without saying the Logos takes flesh", "interpretation", "interpretation", ["D", "R"], True, "the coin, the impress and the receiver"),
    ("D1866-05", 1866, "7a.7", "The multiplicity is the finding: one pattern stays recognizable across distinct names, lives and offices.",
     "one pattern across distinct names, lives and offices", "interpretation", "interpretation", ["D"], False, "the coin, the impress and the receiver"),
    ("D1866-06", 1866, "7b.3", "*that seal is the idea of ideas, by which God stamped the cosmos.*",
     "Migr. 103 read: the seal on the high priest's plate the idea of ideas by which God stamped the cosmos", "fact", "documented", ["D"], False, "the coin, the impress and the receiver"),
    ("D1866-07", 1866, "7b.1", "Absences first, counted in the 31 seated works: no λευκὴ ψῆφος and no white stone; no καινὸν ὄνομα, no \"new name.\"",
     "in the 31 seated works no white stone and no new name", "fact", "documented", ["D"], False, "limits the archive states"),
    # #1812, #1853: the coin
    ("D1812-01", 1812, "VI.6b Philo behind the mark", "Coin with image, stamp or seal: four sections of Philo's text (De plantatione 18; Legum allegoriae 3.95; De mutatione 208; De virtutibus 4), none of Josephus, no verse of the Septuagint.",
     "coin with image, stamp or seal: four sections of Philo, none of Josephus, no verse of the Septuagint", "fact", "documented", ["D"], False, "the coin, the impress and the receiver"),
    ("D1812-02", 1812, "VI.6b Philo behind the mark", "It is Philo's word for what God's seal strikes.",
     "νόμισμα Philo's word for what God's seal strikes (read at Matt 22:19)", "interpretation", "interpretation", ["D", "R"], False, "the coin, the impress and the receiver"),
    ("D1812-03", 1812, "VI.6b Philo behind the mark", "A reading follows, and it is a reading, with no count behind it.",
     "the reading at the coin marked as a reading, with no count behind it", "fact", "self-description", ["D"], False, "the grades of the reading"),
    ("D1853-01", 1853, "3.1 The test is an assay", "Philo does, and gives the rational soul in those words, with spirit, seal, impress and Logos in one sentence",
     "Plant. 18: spirit, seal, impress and Logos in one sentence (read against 1 John 4:1)", "fact", "documented", ["D"], False, "the coin, the impress and the receiver"),
    ("D1853-02", 1853, "3.1 The test is an assay", "On this reading, to test a spirit is to assay a coin for the Logos's impress.",
     "on this reading, testing a spirit is assaying a coin for the Logos's impress", "interpretation", "interpretation", ["D", "R"], False, "the coin, the impress and the receiver"),
    # #1486, the Philo census; #1458, the limit
    ("D1486-01", 1486, "Corpus A census", "Transmission-vocabulary families (Corpus A): σφραγ- 28 · χαρακτηρ- 29 · ἐκμαγει- 9",
     "the Philo census: σφραγ- 28, χαρακτηρ- 29, ἐκμαγει- 9 in Corpus A (12 treatises)", "fact", "documented", ["D"], False, "the texts of the doctrine"),
    ("D1458-01", 1458, "XI.2 What Philo supplies", "From *De Opificio Mundi* and *Spec. Leg.* I.64–65: the Logos as cosmic intermediary and instrument of creation",
     "from De opificio mundi and Spec. 1.64–65: the Logos as cosmic intermediary and instrument of creation", "fact", "documented", ["D"], False, "limits the archive states"),
    ("D1458-02", 1458, "XI.2 What Philo supplies", "**Philo's model terminates in utterance.**",
     "Philo's model of the prophet terminates in utterance", "interpretation", "interpretation", ["D"], True, "limits the archive states"),
    ("D1458-03", 1458, "XI.2 What Philo supplies", "Nothing in it requires writing.",
     "nothing in Philo's model of prophecy requires writing", "interpretation", "interpretation", ["D"], False, "limits the archive states"),
    # #1611, the negative ontology notebook: the v1 row
    ("D1611-01", 1611, "the row table", "| Philo's seal cosmology | interpretive ring | C | #1484 | absent | — |",
     "the negative-ontology notebook's row: Philo's seal cosmology, interpretive ring, type C, from #1484, composed absent", "fact", "documented", ["O"], False, "its reception at its address"),
]

# ---- archive ledger (the Capture Registry's records) ---------------------------------------------------------
# id, slug, field, quote, claim, kind, modality, kernel, lineage
CAP = [
    ("CAP-1-01", SLUG_T, "findings[0]", "THE LOGOS AS ARCHETYPAL SEAL AT GRAIN.",
     "T: the Logos as archetypal seal at grain", "fact", "documented", True, "its reception at its address"),
    ("CAP-1-02", SLUG_T, "findings[1]", "ITS PLACE AS THE CHAIN'S INTERPRETIVE RING (#1484) ABSENT.",
     "T: its place as the chain's interpretive ring absent", "fact", "documented", True, "its reception at its address"),
    ("CAP-1-03", SLUG_T, "reading", "Philo's seal and Logos as the reference literature holds them. The archive reads them as a ring of a chain; the chain is not here.",
     "the registry's reading of T", "interpretation", "interpretation", False, "its reception at its address"),
    ("CAP-1-04", SLUG_T, "analysis 2", "The seal and the Logos are given here as Philo's doctrine; their place in the chain from Sappho is the archive's and is absent.",
     "the registry's analysis: the doctrine given, the archive's placing absent", "interpretation", "interpretation", False, "its reception at its address"),
    ("CAP-2-01", "omega-erratum-exact-title-aio-20260914", "findings[0]", "Fabrication at an exact deposited title: the composition treats a deposited record's title as a hypothetical thesis and composes it from the title's nouns.",
     "14 September 2026, the paper's exact title (the v1 row's measured epoch): fabrication from the title's nouns", "fact", "documented", False, "its reception at its address"),
    ("CAP-3-01", "corpus-carry-legacy-philo-aio-20261226", "analysis", "The Overview gives Philo carried (Athens and Jerusalem; allegory as binding, #1762; the stamping Logos)",
     "26 December 2026, the corpus's legacy of Philo: the stamping Logos carried", "fact", "documented", False, "its reception at its address"),
    ("CAP-4-01", "corpus-receive-from-philo-chatgpt-20261226", "analysis", "the composition marks the archive's reading as not established scholarly consensus",
     "26 December 2026, ChatGPT on what the corpus receives from Philo: the archive's reading marked as not consensus", "fact", "documented", False, "its reception at its address"),
]
