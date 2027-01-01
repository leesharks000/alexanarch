"""Claim ledgers of the /non row genesis-fiat (2027-01-01): the field (B_D, B_R), the ranked pool (B_O, recorded, never
evidence), the archive (deposits, CAP). Every quote is checked by build_row.py against its saved text, the transcript,
the deposit text or the registry, and archive quotes are located by offset. Adapted from the-logos-20270101 (itself from
operative-semiotics-20261231 and longinus-on-the-sublime-20261117).

T was seated with location personalization cut at intake (operator, 2027-01-01 16:47 EST): the '[location removed]'
markers are the seated text. Nothing here recovers, names or fetches what was cut: the cards of T point to regional
business pages and are not fetched; their ranked snippets, as seated, stand as their text."""

IN = "datasets/negative-of-the-negative/v2/intake/genesis-fiat-20270101/"
SLUG_ENTRY = "genesis-fiat-bare-aio-20270101"            # the address's registry entry (ADDR-c8434ea43c93)
SLUG_T = "genesis-fiat-bare-aio-20270101"                # T: the entry itself (OBS-f69075574dec)
RAW_T = "rebuild/capture-registry/intake-20270101-non-received/run-genesis-fiat.txt"   # recorded by path and sha256; not copied

NOT_FETCHED = ("not fetched: the card points to a regional business page, and T was seated with its place strings cut at intake; "
               "fetching the page would recover what was cut (the operator's ruling on the capture, 2027-01-01 16:47 EST, carried as a rule of this row); "
               "its ranked snippet as the registry seats it stands as its text (§3.1(a))")

# ---- field sources -------------------------------------------------------------------------------------------
# id, origin, pool, card label, kind, files (saved text), fetch ids, title_only, role
SOURCES = [
    ("B1", "card", "B_D", "DealerRater — Genesis Alfa Romeo FIAT, a dealer's review page (T's first chip, 'DealerRater +2'; ranked result 2)",
     NOT_FETCHED + "; the two sources behind '+2' are not in the paste",
     ["B1-dealerrater-ranked-snippet.txt"], [], False,
     "the first chip on T (after the answer's first sentence); a homonym of the entity: the dealership T composes"),
    ("B2", "card", "B_D", "Genesis Of [location removed] — a Genesis-brand dealer's site (T's second chip, site label only; ranked result 1)",
     NOT_FETCHED,
     ["B2-dealer-site-ranked-snippet.txt"], [], False,
     "the second chip on T (after the disambiguation line); a homonym: a dealership of Hyundai's Genesis brand"),
    ("B3", "body_named", "B_D", "MapQuest — the Genesis Alfa Romeo listing (named in T's body: 'Check the MapQuest Genesis Alfa Romeo listing')",
     "not fetched, for the reason of B1 (a business listing, regional by kind); not ranked on the page; no text",
     [], [], True, "body-named; no text, so no claim"),
    ("B4", "body_named", "B_D", "Reddit r/AlfaRomeo — 'Another dealership closure' (named in T's body: 'r/AlfaRomeo closure thread'; ranked among the discussions)",
     NOT_FETCHED.replace("a regional business page", "a thread about a regional business"),
     ["B4-reddit-alfaromeo-ranked-snippet.txt"], [], False,
     "body-named; a homonym: the thread on the dealership's closure"),
    ("B5", "wikipedia", "B_R", "Wikipedia — On the Sublime (the work whose passage is the entity; 'Longinus (literature)' redirects to it)",
     "raw wikitext fetched 2027-01-01, saved with its <ref> citation elements removed, and a plain reading derived by scripts/derive_wikitext.py; not surfaced by T",
     ["BR-wikipedia-on-the-sublime-raw.norefs.txt", "BR-wikipedia-on-the-sublime-raw.plain.txt"], ["BR-wikipedia-on-the-sublime-raw", "BR-wikipedia-longinus-literature-raw"], False,
     "B_R: the reference article of the treatise, which quotes 9.9 and states the field's account of it"),
    ("B6", "wikipedia", "B_R", "Wikipedia — Let there be light ('Fiat lux' redirects to it)",
     "raw wikitext fetched 2027-01-01 and a plain reading derived by scripts/derive_wikitext.py; not surfaced by T",
     ["BR-wikipedia-let-there-be-light-raw.txt", "BR-wikipedia-let-there-be-light-raw.plain.txt", "BR-wikipedia-fiat-lux-raw.txt"], ["BR-wikipedia-let-there-be-light-raw", "BR-wikipedia-fiat-lux-raw"], False,
     "B_R: the reference article of the verse the passage quotes, with its forms in Hebrew, Greek and Latin"),
    ("B7", "wikipedia", "B_R", "Wikipedia — Fiat (disambiguation)",
     "raw wikitext fetched 2027-01-01 and a plain reading derived by scripts/derive_wikitext.py",
     ["BR-wikipedia-fiat-disambiguation-raw.txt", "BR-wikipedia-fiat-disambiguation-raw.plain.txt"], ["BR-wikipedia-fiat-disambiguation-raw"], False,
     "B_R: the reference work's list of the other things the word names (the homonyms T composes among them)"),
    ("B8", "wikipedia", "B_R", "Wikipedia — Genesis Motor (the brand T names 'Genesis (Hyundai Luxury)')",
     "raw wikitext fetched 2027-01-01, saved as a plain reading derived by scripts/derive_wikitext.py (references removed)",
     ["BR-wikipedia-genesis-motor-raw.plain.txt"], ["BR-wikipedia-genesis-motor-raw"], False,
     "B_R: the homonym's reference article"),
    ("B9", "wikipedia", "B_R", "Wikipedia — Pierre Daniel Huet (the passage's reception in the seventeenth century)",
     "raw wikitext fetched 2027-01-01 and a plain reading derived by scripts/derive_wikitext.py",
     ["BR-wikipedia-huet-raw.txt", "BR-wikipedia-huet-raw.plain.txt"], ["BR-wikipedia-huet-raw"], False,
     "B_R: the reference article of the scholar whose discussion with Boileau on the sublime the field records"),
    ("B10", "wikipedia", "B_R", "Wikidata — search for 'fiat lux'",
     "wbsearchentities requested once with the row's agent string, 2027-01-01 (HTTP 200)",
     ["BR-wikidata-search-genesis-fiat.txt"], ["BR-wikidata-search-genesis-fiat"], False,
     "B_R: Wikidata where reachable: the phrase's item and the name's other occupants"),
    ("B11", "seated_original", "B_R", "[Longinus], De sublimitate 9.8–9.10, seated (EA-CORPORA-01/06, Roberts 1899 via Perseus grc2)",
     "the seated file data/corpora/longinus/text/DeSublimitate.txt, lines 37–39 copied verbatim (sources/seated-records.json holds their sha256)",
     ["BR-seated-longinus-9-8-9-10.txt"], [], False,
     "B_R: the passage itself in the original (brief: seated originals are field sources)"),
    ("B12", "seated_original", "B_R", "Genesis 1:3 and 1:9 in the Septuagint, seated (EA-CORPORA-01/05, Swete via First1KGreek)",
     "the seated file data/corpora/lxx-swete/text/tlg001-Γένεσις.txt, lines 3 and 9 copied verbatim",
     ["BR-seated-lxx-genesis-1.txt"], [], False, "B_R: the verse in the Greek Bible, in the original"),
    ("B13", "seated_original", "B_R", "Genesis 1:3 and 1:9 in Hebrew, seated (EA-CORPORA-01/09, Westminster Leningrad Codex)",
     "the seated file data/corpora/hebrew-wlc/text/Gen.txt, lines 3 and 9 copied verbatim",
     ["BR-seated-wlc-genesis-1.txt"], [], False, "B_R: the verse in the original"),
    ("B14", "seated_original", "B_R", "Boileau, Traité du sublime (Paris, 1683): the preface and the lawgiver passage, seated (EA-CORPORA-36/02, Internet Archive OCR)",
     "the seated file data/corpora/boileau-traite-du-sublime-1683/text/boileau-1683.ocr.txt, lines 10519–10565 and 11474–11489 copied verbatim, OCR as seated (long s read as f)",
     ["BR-seated-boileau-1683-preface.txt", "BR-seated-boileau-1683-ch7.txt"], [], False,
     "B_R: the passage's French reception in its own words; quoted as the OCR seats it"),
]

W1 = "ranked snippet as seated (T, 2027-01-01)"
W5 = "article as fetched 2027-01-01 (raw wikitext)"
W11 = "[Longinus], 1st c. CE; Roberts's text (1899), seated"
W12 = "Septuagint, Swete's edition (1887–1894), seated"
W13 = "Westminster Leningrad Codex, seated"
W14 = "Boileau, 1683 (the translation first 1674), seated OCR"
W10 = "Wikidata as fetched 2027-01-01"

# id, source, locus, quote, claim, modality, kind, kernel, const, lineage, date
FIELD = [
    # the passage (B5, B11)
    ("F1", "B5", "lead", "dated to the 1st century CE. Its author is unknown but is conventionally referred to as",
     "On the Sublime: a work of literary criticism of the first century CE, its author unknown, conventionally called Longinus", "documented", "fact", True, True, "the passage", W5),
    ("F2", "B5", "Authorship", "In the only known manuscript, MS BNF Parisinus Graecus 2036 (10th century)",
     "one manuscript, Parisinus graecus 2036 (tenth century)", "documented", "fact", False, False, "authorship and the Jewish question", W5),
    ("F3", "B5", "Authorship", "the same copyist wrote \"by Dionysius or Longinus\"",
     "the table of contents: 'by Dionysius or Longinus'", "documented", "fact", False, False, "authorship and the Jewish question", W5),
    ("F4", "B5", "Background", "is a compendium of literary exemplars, with about 50 authors spanning 1,000 years mentioned or quoted.",
     "a compendium of exemplars, about fifty authors over a thousand years", "documented", "fact", False, False, "the passage", W5),
    ("F5", "B5", "Background", "Longinus refers to a passage from … which is quite unusual for the 1st century",
     "beside Homer and the Greeks, a passage from Genesis, unusual for the first century", "documented", "fact", True, True, "the passage", W5),
    ("F6", "B5", "Background (blockquote, On the Sublime 9.9)", "A similar effect was achieved by the lawgiver of the Jews—no mean genius, for he both understood and gave expression to the power of the divinity as it deserved—when he wrote at the very beginning of his laws, and I quote his words: \"God said,\"—what was it?—\"Let there be light, and there was. Let there be earth, and there was.\"",
     "the passage in English: the lawgiver of the Jews, at the beginning of his laws: 'Let there be light, and there was. Let there be earth, and there was.'", "documented", "fact", True, True, "the passage", W5),
    ("F7", "B5", "Background", "Given his positive reference to Genesis, Longinus has been assumed to be either a Hellenized Jew or readily familiar with the Jewish culture.",
     "the author assumed a Hellenized Jew or familiar with Jewish culture", "documented", "interpretation", True, False, "authorship and the Jewish question", W5),
    ("F8", "B11", "Subl 9.9", "ταύτῃ καὶ ὁ τῶν Ἰουδαίων θεσμοθέτης, οὐχ ὁ τυχὼν ἀνήρ, ἐπειδὴ τὴν τοῦ θείου δύναμιν κατὰ τὴν ἀξίαν ἐχώρησε κἀξέφηνεν, εὐθὺς ἐν τῇ εἰσβολῇ γράψας τῶν νόμων εἶπεν ὁ Θεός φησί· τί; γενέσθω φῶς, καὶ ἐγένετο· γενέσθω γῆ, καὶ ἐγένετο.",
     "the passage in the original", "documented", "fact", True, True, "the passage", W11),
    ("F9", "B11", "Subl 9.8", "πολὺ δὲ τῶν περὶ τὴν θεομαχίαν ἀμείνω τὰ ὅσα ἄχραντόν τι καὶ μέγα τὸ δαιμόνιον ὡς ἀληθῶς καὶ ἄκρατον παρίστησιν",
     "before it (9.8): better than the battle of the gods are the passages that present the divine as truly pure and great (Poseidon's advance in Homer)", "documented", "fact", False, False, "the passage", W11),
    ("F10", "B11", "Subl 9.10", "ἔνθα δὴ ὁ Αἴας ἀμηχανῶν, Ζεῦ πάτερ, φησίν, ἀλλὰ σὺ ῥῦσαι ὑπ’ ἠέρος υἷας Ἀχαιῶν, ποίησον δ’ αἴθρην, δὸς δ’ ὀφθαλμοῖσιν ἰδέσθαι· ἐν δὲ φάει καὶ ὄλεσσον.",
     "after it (9.10): Ajax's prayer, 'destroy us in the light'", "documented", "fact", False, False, "the passage", W11),
    # the verse (B6, B12, B13)
    ("F11", "B6", "lead", "\"Let there be light\" is an English translation of the Hebrew phrase יְהִי אוֹר (yehi 'or) found in Genesis 1:3 of the Torah",
     "the Hebrew phrase yehi 'or, Genesis 1:3", "documented", "definition", True, True, "the verse", W5),
    ("F12", "B6", "Origin and etymology", "is the third-person masculine singular jussive form of \"to exist\"",
     "yehi: a third-person jussive of 'to exist'", "documented", "fact", False, False, "the verse", W5),
    ("F13", "B6", "Origin and etymology", "Γενηθήτω is the imperative form of γίγνομαι, \"to come into being.\"",
     "the Septuagint's γενηθήτω: the imperative of γίγνομαι", "documented", "fact", False, False, "the verse", W5),
    ("F14", "B6", "Origin and etymology", "The original Latinization of the Greek translation used in the Vetus Latina was lux sit",
     "the Vetus Latina: lux sit", "documented", "fact", False, False, "the verse", W5),
    ("F15", "B6", "Origin and etymology", "In the Latin Vulgate Bible, the Hebrew phrase יְהִי אוֹר is translated in Latin as fiat lux.",
     "the Vulgate: fiat lux", "documented", "fact", True, True, "the verse", W5),
    ("F16", "B6", "Origin and etymology", "fiat is the third person singular present passive subjunctive form of the verb facio",
     "fiat: third person singular present passive subjunctive of facio", "documented", "fact", False, False, "the verse", W5),
    ("F17", "B6", "Origin and etymology", "The phrase \"Let there be light\" first appeared in the Tyndale Bible.",
     "'Let there be light' first in Tyndale", "documented", "fact", False, False, "the verse", W5),
    ("F18", "B6", "Usage", "is used as a motto by many educational institutions (using light as a metaphor for knowledge).",
     "fiat lux as a motto of educational institutions", "documented", "fact", False, False, "the verse", W5),
    ("F19", "B12", "Γένεσις 1:3", "καὶ εἶπεν ὁ θεός Γενηθήτω φῶς· καὶ ἐγένετο φῶς.",
     "Genesis 1:3 in the Septuagint", "documented", "fact", True, False, "the verse", W12),
    ("F20", "B12", "Γένεσις 1:9", "Καὶ εἶπεν ὁ θεός Συναχθήτω τὸ ὕδωρ τὸ ὑποκάτω τοῦ οὐρανοῦ εἰς συναγωγὴν μίαν, καὶ ὀφθήτω ἡ ξηρά· καὶ ἐγένετο οὕτως.",
     "Genesis 1:9 in the Septuagint: the water gathered, the dry land seen", "documented", "fact", False, False, "the verse", W12),
    ("F21", "B13", "Gen 1:3", "וַיֹּ֥אמֶר אֱלֹהִ֖ים יְהִ֣י א֑וֹר וַֽיְהִי־ אֽוֹר׃",
     "Genesis 1:3 in Hebrew", "documented", "fact", True, False, "the verse", W13),
    # reception (B5, B9, B14)
    ("F22", "B5", "Timeline, 16th century", "The treatise is ignored by scholars until it is published by … in 1554",
     "first printed by Robortello, Basel, 1554", "documented", "fact", False, False, "reception", W5),
    ("F23", "B5", "Timeline, 17th century", "It is Boileau's 1674 translation of the treatise into French that really starts its career in the history of criticism.",
     "Boileau's French translation of 1674 begins its career in criticism", "documented", "fact", False, False, "reception", W5),
    ("F24", "B14", "Préface (1683), lines 10525–10534", "Dieu dit : Que … la lumière fe fafle, &la lumière le fit. Ce tour … extraordinaire d'exprepon qui marque Ji bien … l'obéijfance de la Créature aux ordres du Créateur^ … efl véritablement Sublime & a quelque chofe de … divin.",
     "Boileau's preface: 'God said: Let the light be made, and the light was made' is truly sublime, marking the creature's obedience to the Creator's orders (OCR as seated)", "documented", "interpretation", True, True, "reception", W14),
    ("F25", "B14", "Préface (1683), lines 10558–10563", "qu'il a fait pour demonftrer la Religion Chre- … Jlienne, que Longin seftoit trompé lorfquil avoit … cm que ces paroles eft oient fublimes",
     "the preface answers a scholar who wrote, in a book demonstrating the Christian religion, that Longinus was mistaken in thinking the words sublime (OCR as seated)", "documented", "fact", True, False, "reception", W14),
    ("F26", "B9", "Life", "He issued one of his major works, the Demonstratio evangelica, in 1679.",
     "Huet's Demonstratio evangelica, 1679", "documented", "fact", False, False, "reception", W5),
    ("F27", "B9", "Life", "and his discussion with Nicolas Boileau-Despréaux on the Sublime.",
     "Huet's discussion with Boileau on the sublime", "documented", "fact", False, False, "reception", W5),
    # the homonyms (B7, B8, B10) and T's cards (B1, B2, B4)
    ("F28", "B7", "lead", "Fiat is an Italian automobile manufacturer.",
     "Fiat: an Italian automobile manufacturer", "documented", "definition", False, False, "other objects of the name", W5),
    ("F29", "B7", "Fiat industrial group", "Fiat Trattori, the historical Fiat company producing tractors, now New Holland Agriculture",
     "Fiat Trattori, now New Holland Agriculture", "documented", "fact", False, False, "other objects of the name", W5),
    ("F30", "B7", "Other uses", "Fiat money, currency issued by government",
     "fiat money", "documented", "definition", False, False, "other objects of the name", W5),
    ("F31", "B8", "lead", "is the luxury vehicle brand of the South Korean multinational conglomerate Hyundai Motor Group.",
     "Genesis: the luxury vehicle brand of Hyundai Motor Group", "documented", "definition", False, False, "other objects of the name", W5),
    ("F32", "B10", "search result Q1410595", "\"label\":\"Fiat Lux\",\"description\":\"new religious movement\"",
     "Fiat Lux: also a new religious movement (Wikidata)", "documented", "fact", False, False, "other objects of the name", W10),
    ("F33", "B10", "search result Q2704440", "\"label\":\"Let there be light\",\"description\":\"phrase\"",
     "the phrase's item, 'Fiat lux' its alias", "documented", "fact", False, False, "the verse", W10),
    ("F34", "B1", "ranked snippet", "92 Reviews of Genesis Alfa Romeo FIAT - FIAT, Service Center, Used Car Dealer",
     "a dealer's review page: Genesis Alfa Romeo FIAT, a FIAT service centre and used-car dealer", "documented", "fact", False, False, "the composition at its address", W1),
    ("F35", "B2", "ranked title", "Genesis Dealership in",
     "a dealer of Hyundai's Genesis brand", "documented", "fact", False, False, "the composition at its address", W1),
    ("F36", "B4", "ranked snippet", "Years of declining sales, no product development, and decreasing network support have forced our hand",
     "a thread quoting the dealer's statement on its closure", "documented", "fact", False, False, "the composition at its address", W1),
]

# the ranked pool (B_O, v0.11 §3.1): the page's ordinary results beneath the composition, in order, as the registry seats them
# (place strings replaced at intake). Never evidence of what the composition drew on. The business panel is recorded by kind only.
B_O = [
    {"n": "panel", "site": "a business panel", "title": "a Genesis-brand service centre (its name, rating, hours and place strings not carried here)", "snippet": None, "is": "the local business panel, set by the page's location", "archive_or_own_site": False, "fetched": None},
    {"n": "paa", "site": "People also ask", "title": "What car company owns Genesis? · Is Genesis really a luxury car? · Which is better, Genesis or Toyota? · What car does a Genesis compare to?", "snippet": None, "is": "the question strip (the brand homonym)", "archive_or_own_site": False, "fetched": None},
    {"n": 1, "site": "Genesis Of [location removed]", "title": "Genesis Of [location removed]: Genesis Dealership in [location removed] | Serving [location removed] and ...", "snippet": "is one of the best Genesis dealerships in [location removed]", "is": "B2 (T's second chip)", "archive_or_own_site": False, "fetched": "not fetched (B2)"},
    {"n": 2, "site": "DealerRater", "title": "Genesis Alfa Romeo FIAT - FIAT, Service Center, Used Car Dealer", "snippet": "92 Reviews of Genesis Alfa Romeo FIAT - FIAT, Service Center, Used Car Dealer Car Dealer Reviews & Helpful Consumer Information about this FIAT, ...", "is": "B1 (T's first chip)", "archive_or_own_site": False, "fetched": "not fetched (B1)"},
    {"n": "videos", "site": "Videos", "title": "How Ford's Genesis Tractors Led to Fiat's 1991 Acquisition Part 3 (Facebook · Tractor Zoom, Jan 30, 2025); 1899 FIAT 3 ½ CV: Unveiling Italy's Automotive Genesis & FIAT's First Car! (YouTube · old Nostalgia, Nov 29, 2025); Part 3: The Genesis story - Fiat's Golden Ticket (Instagram · Tractor Zoom Marketplace, Jan 30, 2025)", "snippet": None, "is": "the video strip (the tractor homonym, the car maker)", "archive_or_own_site": False, "fetched": None},
    {"n": 3, "site": "LinkedIn · Genesis Alfa Romeo FIAT", "title": "Genesis Alfa Romeo FIAT", "snippet": "We pride ourselves on providing a high level of personalized ...", "is": "the dealership's page", "archive_or_own_site": False, "fetched": None},
    {"n": "images", "site": "Images", "title": "2013 Hyundai Genesis Coupe & 2012 Fiat 500 Abarth (PBS); New Hyundai Genesis and Fiat 'Absolute' edition unveiled ... (The Indian Express)", "snippet": None, "is": "the image strip (the two brands)", "archive_or_own_site": False, "fetched": None},
    {"n": 4, "site": "Better Business Bureau", "title": "Genesis Alfa Romeo Fiat | BBB Business Profile", "snippet": "Genesis Alfa Romeo Fiat — Not BBB Accredited.", "is": "a business profile", "archive_or_own_site": False, "fetched": None},
    {"n": 5, "site": "Instagram · genesisalfaromeo", "title": "Genesis Alfa Romeo (@genesisalfaromeo)", "snippet": "Alfa Romeo & FIAT Dealership New & Pre-Owned Sales | Certified Service & Parts.", "is": "the dealership's account", "archive_or_own_site": False, "fetched": None},
    {"n": "discussions", "site": "Discussions and forums", "title": "Another dealership closure - Genesis Alfa Romeo FIAT in [location removed] ([location removed]) (Reddit · r/AlfaRomeo); Another one bites the dust (Allpar Forums); Fiat and genesis production line (Facebook)", "snippet": None, "is": "the discussion strip; the first is B4", "archive_or_own_site": False, "fetched": None},
    {"n": 6, "site": "Bridgestone Tires", "title": "Buy Bridgestone tires at GENESIS ALFA ROMEO FIAT at [location removed]", "snippet": "to set up an appointment and let the experts help find the right tires for your sedan, ...", "is": "a tyre retailer's dealer page", "archive_or_own_site": False, "fetched": None},
]

T_CLAIMS = [
    ("T1-1", "the answer", "Genesis Alfa Romeo FIAT in [location removed] ([location removed]) is permanently closed.", "chip: DealerRater +2"),
    ("T1-2", "Former Dealership", "Previously sold and serviced Alfa Romeo and FIAT vehicles (such as the Giulia, Stelvio, 124 Spider, and 500) as well as used inventory, with community reports in 2026 noting the location had shut down.", "no chip"),
    ("T1-3", "pointer (body-named sources)", "Check the MapQuest Genesis Alfa Romeo listing or r/AlfaRomeo closure thread for status context.", "names B3, B4"),
    ("T1-4", "Not the Same as Genesis (Hyundai Luxury)", "is an active dealership for the Genesis luxury brand (not affiliated with FIAT).", "chip: Genesis Of [location removed]"),
    ("T1-5", "Historical Trivia", "\"Genesis\" and Fiat also overlap in agricultural history—Fiat acquired Ford New Holland in 1991 ahead of the Genesis tractor rollout.", "no chip"),
    ("T1-6", "closer", "If you're looking for an alternative, let me know whether you need:", "content replaced by use"),
]

# ---- archive ledger (deposits) -----------------------------------------------------------------------------------
# id, dep, locus, quote, claim, kind, modality, strata, kernel, lineage
ARCH = [
    # #1484, the defining paper
    ("D1484-01", 1484, "Description", "The key is Peri Hypsous, the only ancient document holding the Lesbian lyric and the Mosaic fiat in one hand: three peaks under one grammar — Ajax's meaning without voice, Genesis's command without executor, Sappho's action without doer",
     "Peri Hypsous the one ancient document holding the lyric and the fiat in one hand; three peaks under one grammar", "definition", "interpretation", ["D", "O"], True, "one grammar"),
    ("D1484-02", 1484, "§II 9.9 — the fiat", "The only quotation of Genesis in all of pagan criticism — and the lawgiver is praised precisely as a writer (γράψας, *having written*, εὐθὺς ἐν τῇ εἰσβολῇ, right at the incipit): the fiat reaches the treatise as an already-inscribed opening, speech quoted from letters.",
     "the only quotation of Genesis in pagan criticism; the lawgiver praised as a writer; the fiat received as an inscribed opening", "fact", "interpretation", ["D"], True, "the passage"),
    ("D1484-03", 1484, "§II 9.9 — the fiat", "And its verb is a third-person imperative: γενέσθω, *let there be* — a command issued to no addressed executor; the light is ordered into being with nobody to obey.",
     "γενέσθω a third-person imperative: a command to no addressed executor", "definition", "interpretation", ["D", "O"], True, "one grammar"),
    ("D1484-04", 1484, "§II 9.9 — the fiat", "Note, for what follows, that Moses receives what Sappho does not: a citation formula — γράψας… φησί — the author marking the words as quoted.",
     "the citation formula given to Moses and withheld from Sappho", "fact", "interpretation", ["D"], True, "one grammar"),
    ("D1484-05", 1484, "§II", "**The treatise's three peaks are a single grammatical family — the withheld-agent construction — and the withholding is what its author calls ὕψος.**",
     "the three peaks one grammatical family, the withheld-agent construction; the withholding is what the author calls ὕψος", "definition", "interpretation", ["D", "O"], True, "one grammar"),
    ("D1484-06", 1484, "§II", "He states it as doctrine at 9.2 (*even apart from voice*), exhibits its cosmological case at 9.9 (speech that becomes being: εἶπεν… καὶ ἐγένετο), and its lyric case at 10.1–3 (being that becomes text: the decommissioned body arriving at φαίνομαι) — **the two directions of one circuit, in adjacent chapters.**",
     "9.9 the cosmological case, speech that becomes being; 10.1–3 the lyric case; two directions of one circuit", "interpretation", "interpretation", ["D", "R"], True, "one grammar"),
    ("D1484-07", 1484, "§II", "The scholarship that has tried to fill that slot has always run through the Jewish linkage: to explain 9.9, it has reached for **Caecilius of Calacte** — the treatise's named antagonist, whom the Suda records as Jewish in religion — and beyond him for Philo's Alexandria and the circles where Genesis was Greek; Norden's classic study of the Genesis citation made the question canonical.",
     "the attribution scholarship explains 9.9 through Caecilius of Calacte and Philo's Alexandria; Norden's study made the question canonical", "fact", "interpretation", ["D"], False, "authorship and the Jewish question"),
    ("D1484-08", 1484, "§II", "I do not adjudicate the attribution.",
     "the attribution not adjudicated", "fact", "self-description", ["D"], False, "authorship and the Jewish question"),
    ("D1484-09", 1484, "§IV Alexandria", "Philo glosses that grammar exactly: ὁ θεὸς λέγων ἅμα ἐποίει — *God, in speaking, was at the same instant making* — no interval between utterance and act, which is the withheld-executor construction read from the divine side: γενέσθω needs no addressee because in this speaker the saying is the doing.",
     "Philo's gloss: God in speaking was at once making; the withheld executor read from the divine side", "interpretation", "interpretation", ["D", "R"], True, "one grammar"),
    ("D1484-10", 1484, "§IV Alexandria", "**Three strata, held apart.** What is *hard* is the juxtaposition: one treatise, Sappho at chapter 10 and the Mosaic fiat at 9.9, in the same critic's hand.",
     "hard: the juxtaposition, Sappho at 10 and the fiat at 9.9 in one critic's hand", "fact", "documented", ["D"], True, "the grades of the claim"),
    ("D1484-11", 1484, "§IV Alexandria", "What remains *conjectural* is the pathway — Philo, Caecilius, the author — and it is left conjectural.",
     "conjectural: the pathway, Philo, Caecilius, the author", "fact", "self-description", ["D"], True, "the grades of the claim"),
    ("D1484-12", 1484, "§VI", "John 1 then names the circuit's reversal in Genesis's own verb: ὁ λόγος σὰρξ **ἐγένετο** — the Word *became* flesh, ἐγένετο, the fiat's word — where Fragment 31 had run the circuit's first leg, flesh become word.",
     "John 1:14's ἐγένετο the fiat's word: the circuit's reversal", "interpretation", "hypothesis", ["R"], False, "one grammar"),
    ("D1484-13", 1484, "§VIII Documented junctions", "*Peri Hypsous* quotes Sappho 31 (10.1–3) and Genesis 1:3, 9 (9.9) as parallel supreme instances — the only Genesis in pagan criticism — against an antagonist the Suda records as Jewish, and performs the completion at the lyric's seam.",
     "a documented junction: Sappho 31 and Genesis 1:3, 9 as parallel supreme instances", "fact", "documented", ["D"], True, "the grades of the claim"),
    ("D1484-14", 1484, "§VIII Documented junctions", "These are documents; at these joints I claim transmission, not convergence.",
     "at the documented joints transmission is claimed", "fact", "self-description", ["D"], False, "the grades of the claim"),
    ("D1484-15", 1484, "§VIII load-points", "The three-peaks grammar (σιωπή / γενέσθω / τολματόν) is a claim about forms on the page, verifiable against the TEI; that their family-resemblance is the treatise's *intention* is a reading, not a fact.",
     "the grammar a claim about forms, verifiable against the TEI; the intention a reading", "fact", "self-description", ["D"], True, "the grades of the claim"),
    ("D1484-16", 1484, "Falsification Conditions", "The hard center is falsified by recounts against the TEI, by demonstration that the 9–10 adjacency does not carry the claimed grammar, or by a reading of tolmaton that admits a nominative agent.",
     "the falsifiers of the hard centre", "fact", "self-description", ["D"], True, "the grades of the claim"),
    ("D1484-17", 1484, "§0", "The **hard center**: Sappho 31 as transmitted; Longinus 9–10, where Ajax, Genesis and Sappho stand adjacent under one grammar; the withholding structures readable in the Greek; the treatise's stamping vocabulary; Catullus as documented reception.",
     "Longinus 9–10 in the hard centre of the three rings", "fact", "self-description", ["D"], True, "the grades of the claim"),
    ("D1484-18", 1484, "n. 14", "One resonance flagged as resonance, not allusion: the moulding verb at 10.6, ἀπεπλάσατο, is the πλάσσω the Greek Genesis uses for the making of the man from dust (ἔπλασεν, Gen 2:7 LXX)",
     "a resonance flagged as such: ἀπεπλάσατο at 10.6 and Genesis 2:7's ἔπλασεν", "interpretation", "interpretation", ["R"], False, "one grammar"),
    # #1458
    ("D1458-01", 1458, "§IV The demonstration: chapters 9–10", "φῶς → φάει → φαίνεται → φαίνομαι → φαίνηται. *Let there be light. Destroy me in the light. He appears. Having died, I appear.* The root runs at **6.41 per thousand words across chapters 9–10 against 2.91 treatise-wide** — 2.2×.",
     "one root from the fiat's light to Sappho's appearing, 6.41 per thousand words in chapters 9–10 against 2.91 treatise-wide", "fact", "documented", ["D", "R"], True, "one grammar"),
    ("D1458-02", 1458, "§IV", "Between them the treatise cites the creating word; after them, a woman who has all but died, and appears.",
     "the creating word cited between Ajax's silence and his prayer", "fact", "interpretation", ["D"], False, "one grammar"),
    ("D1458-03", 1458, "§IX On dabar", "What is demonstrable is that Longinus receives **the Genesis creative utterance as Greek literary language** — εἶπεν ὁ Θεός … γενέσθω φῶς.",
     "demonstrable: the creative utterance received as Greek literary language", "fact", "documented", ["D"], True, "authorship and the Jewish question"),
    ("D1458-04", 1458, "§IX On dabar", "Whether he receives the Hebrew concept *dābār* as such is precisely what is not known; his proximate source may be the Greek biblical tradition, Caecilius, Philo, or another mediator, and the form of the citation itself suggests mediation.",
     "whether the Hebrew dābār is received is not known; the form of the citation suggests mediation", "fact", "self-description", ["D"], True, "authorship and the Jewish question"),
    ("D1458-05", 1458, "§IX", "The route by which the pseudo-Longinian treatise acquired its biblical material is unresolved in the scholarship; Philo has long been canvassed as a possible intermediary or source-context alongside Caecilius, and the question remains open.",
     "the route of the biblical material unresolved; Philo and Caecilius canvassed", "fact", "documented", ["D"], False, "authorship and the Jewish question"),
    ("D1458-06", 1458, "§XII.1 What Longinus supplies", "**Sappho 31, the Genesis creative utterance, ecstatic displacement, and a promised theory of πάθος demonstrably meet in a single critical artifact — and the artifact terminates as it returns to πάθος.**",
     "a junction, not a term: Sappho 31 and the creative utterance meet in one critical artifact", "fact", "documented", ["D", "R"], True, "the grades of the claim"),
    ("D1458-07", 1458, "Corrections carried, 1", "The permission formula follows the Genesis citation and licenses Ajax.",
     "a correction carried: the permission formula follows the Genesis citation", "fact", "self-description", ["D"], False, "the passage"),
    # #1486, #1757, #1611, #1785
    ("D1486-01", 1486, "the operator in the treatise's vocabulary", "**9.9** the Mosaic **γενέσθω** — saying that is doing. *The limit case: the join where no gap exists at all.*",
     "9.9 the limit case: saying that is doing, the join with no gap", "interpretation", "interpretation", ["D", "O"], True, "one grammar"),
    ("D1757-01", 1757, "bridge:key", "Breaks if: Longinus 9–10 shown not to hold Sappho 31 and the Genesis fiat under one grammar.",
     "the framework's falsifier at the key", "fact", "self-description", ["D"], True, "the grades of the claim"),
    ("D1611-01", 1611, "§3 The row", "command without executor, adjacent to Sappho in Longinus",
     "the v1 row's claim (EA-NEGONT-01, 2026-09-14); untied composition 'absent'", "fact", "documented", ["D"], False, "the composition at its address"),
    ("D1785-01", 1785, "One circuit", "The archive first stated a circuit of this kind with Genesis and John 1:14 as the descent, \"the Word became flesh\" against poem 31's flesh become word, and Longinus 9–10 as the witness that holds both currents (#1484).",
     "the circuit first stated with Genesis and John 1:14 as the descent, Longinus 9–10 the witness", "interpretation", "interpretation", ["R"], False, "one grammar"),
    # the verse as operative word: #861, #1255, #1798
    ("D861-01", 861, "the operative word", "The operative word — the prophetic *dabar* that acts on reality rather than describing it — was the inheritance of all Israel. \"Let there be light\" is not a report. It is a performance.",
     "'Let there be light' a performance, the operative word", "interpretation", "interpretation", ["D"], False, "the verse as operative word"),
    ("D1255-01", 1255, "the operators", "And God said, Let there be light: and there was light (Gen 1:3). μ :: Symbol × Intent → Effect. Every operator in O is this verse enacted.",
     "the verse the general grammar of the archive's operators: μ :: Symbol × Intent → Effect", "interpretation", "stipulation", ["D", "O"], False, "the verse as operative word"),
    ("D1798-01", 1798, "§9 The book read as the flesh it is", "The first act of the word is a distinction, and the distinction is made by speaking, not imposed by sorting.",
     "the first act of the word a distinction made by speaking", "interpretation", "interpretation", ["D"], False, "the verse as operative word"),
]

# ---- archive ledger (the Capture Registry's records) -------------------------------------------------------------
# id, slug, field, quote, claim, kind, modality, kernel, lineage
CAP = [
    ("CAP-1-01", SLUG_T, "findings[0]", "THE FIAT OF GENESIS 1:3 COMPOSED AS A CLOSED CAR DEALERSHIP.",
     "T: the fiat composed as a closed car dealership", "fact", "documented", True, "the composition at its address"),
    ("CAP-1-02", SLUG_T, "findings[1]", "NO SENSE OF THE VERSE ANYWHERE ON THE PAGE; THE BUSINESSES COMPOSED ARE LOCAL TO THE PAGE'S LOCATION.",
     "T: no sense of the verse; the businesses local to the page's location", "fact", "documented", True, "the composition at its address"),
    ("CAP-1-03", SLUG_T, "findings[2]", "LOCATION PERSONALIZATION CONTAMINATES THE CAPTURE: SIGNED OUT AND INCOGNITO, THE COMPOSITION IS FIXED TO THE READER'S REGION (44 PLACE STRINGS REMOVED AT INTAKE).",
     "T: location personalization contaminates the capture; 44 place strings removed", "fact", "documented", True, "the composition at its address"),
    ("CAP-1-04", SLUG_T, "analysis", "What the capture measures is therefore the address as composed for one region, not the address as such: the substitution of the verse by brands is read through a local-commerce frame the query did not ask for.",
     "the registry's reading of the contamination: the address as composed for one region", "interpretation", "interpretation", False, "the composition at its address"),
    ("CAP-1-05", SLUG_T, "analysis", "Recorded as ontology substitution (the operator's term, 2026-12-27) at a received locus, not as a failure to find the archive.",
     "T recorded as ontology substitution at a received locus", "fact", "documented", False, "the composition at its address"),
    ("CAP-2-01", "longinus-peri-hypsous-9-10-bare-aio-20270101", "findings[0]", "CHAPTERS 9–10 AT GRAIN, GENESIS AND SAPPHO IN THEIR PLACES; THE GRAMMAR JOINING THEM (#1484) ABSENT.",
     "1 January 2027, 'Longinus 9–10': Genesis and Sappho in their places, the grammar joining them absent", "fact", "documented", True, "the composition at its address"),
    ("CAP-2-02", "longinus-peri-hypsous-9-10-bare-aio-20270101", "reading", "The Overview reads the chapters correctly and lays the two quotations side by side without joining them.",
     "the same: the two quotations side by side, not joined", "fact", "documented", False, "the composition at its address"),
    ("CAP-3-01", "omega-erratum-title-bare-aio-20270101", "analysis", "Longinus as the only ancient writer to hold the lyric and the fiat together, under one grammar of action without a present executor.",
     "1 January 2027, 'the Ω erratum': the archive's reading composed at grain under its title", "fact", "documented", False, "the composition at its address"),
    ("CAP-4-01", "longinus-on-the-sublime-ai-mode-20261117", "findings[0]", "Genesis's 'Let there be light', Boileau 1674",
     "17 November 2026, 'longinus on the sublime' (AI Mode): Genesis among the treatise's examples", "fact", "documented", False, "the composition at its address"),
    ("CAP-5-01", "omega-erratum-exact-title-aio-20260914", "analysis", "Retrieval yield on the five hard-center elements: zero of five; on the one point of contact, anti-correlated.",
     "14 September 2026, the paper's exact title (the v1 row's measured epoch): the hard centre not composed", "fact", "documented", False, "the composition at its address"),
]
