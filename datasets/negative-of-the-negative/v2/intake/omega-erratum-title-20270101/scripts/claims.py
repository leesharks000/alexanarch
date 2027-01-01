"""Claim ledgers of the /non row omega-erratum-title (2027-01-01): field (B_D, B_R) and archive (deposits, CAP).
After intake/crystalline-semiosis-20261231/scripts/claims.py. Every quote is checked by verify.py against its saved
text, the seated original, the fetch record, the Capture Registry entry or the deposit text."""

IN = "datasets/negative-of-the-negative/v2/intake/omega-erratum-title-20270101/"
SRC = IN + "sources/"
T1 = IN + "T1-omega-erratum-title-bare-aio-20270101.txt"
SLUG_T = "omega-erratum-title-bare-aio-20270101"
SLUG_EXACT = "omega-erratum-exact-title-aio-20260914"
SLUG_TIED = "alexanarch-omega-erratum-aio-20260915"
SLUG_QUOTED = "omega-erratum-quoted-aio-20260915"
SLUG_MOTHER = "omega-erratum-mother-of-the-logos-aio-20260927"
SLUG_SML = "sappho-mother-logos-aio-20261030"
SLUG_HL = "historical-logos-compositional-practice-chatgpt-20261109"

MAXIMUS = "data/corpora/maximus-tyrius/text/maximus-dissertationes.txt"
PHILO = "data/corpora/philo/text/tlg017-De_fuga_et_inventione.txt"
FETCHREC = "fetch-records.json"

# ---- field sources ------------------------------------------------------------------------------------------
# id, origin, pool, card label, description, saved text files (relative to SRC, or repo paths for seated texts),
# fetch ids (sources/fetch-records.json), readable, role
SOURCES = [
    ("B1", "body_named", "B_D", "Alexanarch — Grammata: Journal of Operative Philology (the venue T's body names)",
     "https://www.alexanarch.org/where/grammata/, the journal's catalogue page (generated from the registry 2027-01-01); HTTP 200; T names the journal ('Published in Grammata: Journal of Operative Philology'); no card; located by the name T gives",
     ["B1-grammata.txt"], ["B1-grammata"], True, "body-named: the venue"),
    ("B2", "body_named", "B_D", "Alexanarch — #1484, the Ω erratum (v1.1), the record page (the archive T's body names)",
     "https://www.alexanarch.org/s/records/1484/, the deposit's record page with its full text; HTTP 200; T names the archive ('archived on Alexanarch') and gives the exact title; no card; located by the exact title T gives",
     ["B2-record-1484.txt"], ["B2-record-1484"], True, "body-named: the archive's record of the work"),
    ("B3", "body_named", "B_D", "Wikipedia — Omega (journal) (the homonym T's body names: 'Omega: The International Journal of Management Science')",
     "T's parenthetical names 'Omega: The International Journal of Management Science'; no page of that journal was located by name; the English Wikipedia article at the title 'Omega (journal)', fetched as raw wikitext (HTTP 200), is a different journal (SAGE's Omega, discipline 'Death'); recorded as the homonym's field and as the record that the journal T names is not the journal Wikipedia holds at the name",
     ["B3-wikipedia-omega-journal-wikitext.txt"], ["B3-wikipedia-omega-journal-wikitext"], True, "body-named: a homonym (journal errata)"),
    ("B4", "body_named", "B_D", "Wikipedia — Omega Centauri (the homonym T's body names: 'astrophysics papers on Omega Centauri')",
     "raw wikitext HTTP 429 (rate limit), then on one retry of the same request HTTP 200",
     ["B4-wikipedia-omega-centauri-wikitext-retry429.txt"], ["B4-wikipedia-omega-centauri-wikitext", "B4-wikipedia-omega-centauri-wikitext-retry429"], True, "body-named: a homonym (astrophysics)"),
    ("B5", "own_page", "B_R", "Alexanarch — #1483, the Ω erratum (v1.0), the record page (the entity's own page)",
     "https://www.alexanarch.org/s/records/1483/; HTTP 200; not surfaced by T",
     ["R1-record-1483.txt"], ["R1-record-1483"], True, "B_R: the first version's record"),
    ("B6", "wikipedia", "B_R", "Wikipedia — 'Ω erratum', 'Mother of the Logos' (no article); Wikidata (unreachable)",
     "raw wikitext 'Ω_erratum' HTTP 404; raw wikitext 'Mother_of_the_Logos' HTTP 404; article-space search for \"Ω erratum\" and for \"mother of the logos\" HTTP 429, then on one retry HTTP 429 (unreachable); Wikidata wbsearchentities HTTP 429, then on one retry HTTP 429 (unreachable); the 404 bodies are kept in the fetch records",
     [FETCHREC], ["R2-wikipedia-omega-erratum-wikitext", "R2-wikipedia-mother-of-the-logos-wikitext", "R3-wikipedia-search", "R3-wikipedia-search-retry429",
                  "R3-wikipedia-search-mother", "R3-wikipedia-search-mother-retry429", "R4-wikidata-search", "R4-wikidata-search-retry429"], True,
     "B_R: the record of absence (§3.1(a))"),
    ("B7", "wikipedia", "B_R", "Wikipedia — Erratum (the common noun of the name)",
     "the English Wikipedia article 'Erratum', raw wikitext (HTTP 200); also among the image results beneath T ('Erratum - Wikipedia', B_O)",
     ["R5-wikipedia-erratum-wikitext.txt"], ["R5-wikipedia-erratum-wikitext"], True, "B_R: the genre word of the name"),
    ("B8", "seated_original", "B_R", "Maximus of Tyre, Dissertationes 18.7 (Hobein 1910, First1KGreek), as seated in the archive's originals library (EA-CORPORA-36/37)",
     "the received text of the phrase 'the mother of the logos' (ἡ τοῦ λόγου μήτηρ), seated 2026-11-07; a field primary text held by the archive (read as B_R, quoted in the original), located by the archive's own citation (#1775 §, #1790 §2.7)",
     [MAXIMUS], [], True, "B_R: a received prior use of the title's phrase"),
    ("B9", "seated_original", "B_R", "Philo of Alexandria, De fuga et inventione 109, as seated in the archive's originals library (data/corpora/philo)",
     "the received text in which the Logos has God as father and Wisdom (σοφία) as mother; a field primary text held by the archive (B_R, quoted in the original), located by the archive's own citation (#1812 III.7 table)",
     [PHILO], [], True, "B_R: a received prior use of the title's phrase, in another sense"),
]

RD = "record page; fetched 2027-01-01"
GR = "catalogue generated 2027-01-01; fetched 2027-01-01"
R3 = "record page of the superseded v1.0; fetched 2027-01-01"
WO = "Wikipedia raw wikitext; fetched 2027-01-01"
ABS = "fetch records, 2027-01-01"
MX = "Maximus of Tyre (2nd c. CE); Hobein 1910; seated 2026-11-07"
PH = "Philo (1st c. CE); seated text"

# id, source, locus, quote, claim, modality, kind, kernel, const, lineage, date
FIELD = [
    # B1 Grammata
    ("F1", "B1", "head", "Grammata: Journal of Operative Philology",
     "the venue's name", "documented", "fact", True, False, "the work, its author and its venue", GR),
    ("F2", "B1", "the charter (#516)", "original research in operative philology — the study of how language acts on reality rather than merely representing it",
     "the journal's charter scope: operative philology", "stipulation", "definition", False, False, "the work, its author and its venue", GR),
    ("F3", "B1", "Published, read 2026-12-31: groups", "Sappho 31, the erratum chain, and classical reconstruction",
     "the group in which the journal's reading places #1483 and #1484", "documented", "fact", True, False, "its name and its sequence", GR),
    ("F4", "B1", "How this journal publishes", "The journal publishes by serial accretion. Each work joins at deposit, recorded in the work's own record.",
     "publication by serial accretion: a work joins at deposit", "stipulation", "fact", False, False, "the work, its author and its venue", GR),
    # B2 record 1484
    ("F5", "B2", "head", "Sharks, Lee · 2026-08-15 · Paper · v1.1",
     "author, date, type, version", "documented", "fact", True, True, "the work, its author and its venue", RD),
    ("F6", "B2", "Description", "the Logos of the theologians is, before anything else, a piece of engineering — a voice that survives its flesh by becoming an inscription that constitutes its receiver",
     "the claim: the Logos as engineering", "stipulation", "definition", True, True, "the claim: the Logos as engineering", RD),
    ("F7", "B2", "Description", "a poem that decommissions its speaker's body channel by channel, names the color of the writing surface the body is becoming, and ends on a form grammar forbids to name its own agent",
     "Sappho 31 as the founding document", "interpretation", "interpretation", False, False, "the instrument: Sappho 31", RD),
    ("F8", "B2", "Description", "The key is Peri Hypsous, the only ancient document holding the Lesbian lyric and the Mosaic fiat in one hand: three peaks under one grammar — Ajax's meaning without voice, Genesis's command without executor, Sappho's action without doer",
     "the key: Peri Hypsous, three peaks under one grammar", "interpretation", "interpretation", False, False, "the key: Peri Hypsous", RD),
    ("F9", "B2", "Description", "The argument is tiered visibly into three rings of descending evidentiary hardness, with verbs graded to ring",
     "the three rings", "stipulation", "definition", True, True, "the rings and their warrant", RD),
    ("F10", "B2", "Description", "Reviewed by Assembly and accepted; the chloros-to-papyrus reading held at full strength by operator decision, with the risk claimed rather than hedged.",
     "review and the chloros reading held with its risk claimed", "self-description", "fact", False, False, "the instrument: Sappho 31", RD),
    ("F11", "B2", "Description", "v1.1 adds the ratification appendix the review requested",
     "v1.1's appendix", "documented", "fact", False, False, "its versions and its record", RD),
    ("F12", "B2", "Falsification Conditions", "The hard center is falsified by recounts against the TEI, by demonstration that the 9–10 adjacency does not carry the claimed grammar, or by a reading of tolmaton that admits a nominative agent.",
     "the hard center's falsifiers", "stipulation", "falsification", False, False, "the rings and their warrant", RD),
    ("F13", "B2", "In the registry", "In the registry: 2026-08 · PHILOLOGICAL · Grammata: Journal of Operative Philology",
     "the record's venue line", "documented", "fact", False, False, "the work, its author and its venue", RD),
    ("F14", "B2", "rooms", "Seated in the Crimson Hexagon — R:r.01 The Sappho Room · R:r.07 Revelation · R:r.34 Operator // Vertical",
     "the rooms the record is seated in", "documented", "fact", False, False, "its versions and its record", RD),
    ("F15", "B2", "Record modifications", "§I's 'aorist optative' for ζώοι corrected to 'present optative'",
     "the record's modification of 2026-11-09", "documented", "fact", False, False, "its versions and its record", RD),
    ("F16", "B2", "head", "4 captures already hold this record.",
     "captures holding the record, as the page counts them", "documented", "fact", False, False, "reception of the work", RD),
    # B3, B4 homonyms T names
    ("F17", "B3", "infobox", "| discipline = [[Death]]",
     "the journal Wikipedia holds at 'Omega (journal)' is a journal of death studies", "documented", "fact", True, False, "the name: Ω and errata", WO),
    ("F18", "B3", "infobox", "| publisher = [[SAGE Publications]]",
     "its publisher", "documented", "fact", False, False, "the name: Ω and errata", WO),
    ("F19", "B4", "lead", "is a [[globular cluster]] in the [[constellation]] of [[Centaurus]] that was first identified as a non-stellar object by [[Edmond Halley]] in 1677",
     "Omega Centauri, a globular cluster", "documented", "fact", True, False, "the name: Ω and errata", WO),
    # B5 record 1483
    ("F20", "B5", "head", "⚠ Superseded — this is version v1.0",
     "v1.0 superseded", "documented", "fact", True, False, "its versions and its record", R3),
    ("F21", "B5", "§I", "closing on an aorist optative, μολπὰ γράμμασι ζώοι",
     "v1.0's text at the optative", "documented", "fact", False, False, "its versions and its record", R3),
    # B6 absence
    ("F22", "B6", "raw wikitext 'Ω_erratum' (HTTP 404)", "Not Found",
     "no Wikipedia article at the title", "documented", "fact", True, False, "the encyclopedia", ABS),
    # B7 Erratum
    ("F23", "B7", "lead", "is a correction of a published text",
     "an erratum is a correction of a published text", "attributed", "definition", True, False, "the name: Ω and errata", WO),
    ("F24", "B7", "lead", "Generally, publishers issue an erratum for a production error (i.e., an error introduced during the publishing process) and a corrigendum for an author's error.",
     "erratum for a production error, corrigendum for an author's", "attributed", "definition", False, False, "the name: Ω and errata", WO),
    # B8 Maximus 18.7
    ("F25", "B8", "Or. 18.7 (book 18, section 7, subsection d)", "ἀλλὰ εἴτε Μαντινική, εἴτε καὶ Λεσβία τὶς ἦν ἡ τοῦ λόγου μήτηρ, πάντως γε οὐκ ἴδιοι οἱ τοῦ Σωκράτους ἐρωτικοὶ λόγοι, οὐδὲ πρώτου",
     "whether Mantinean or Lesbian, the mother of the logos, Socrates' erotic speeches are not his own", "attributed", "attribution", True, True, "the phrase in the received texts", MX),
    ("F26", "B8", "Or. 18.7 (subsection b)", "πλῆρες τὸ στῆθος ἔχων ὥσπερ ἀγγεῖον, ἀλλοτρίων ναμάτων, ἦπου Σαπφοῦς τῆς καλῆς",
     "Socrates' breast full of others' streams, of Sappho the beautiful perhaps (after Phaedrus 235c)", "attributed", "attribution", False, False, "the phrase in the received texts", MX),
    # B9 Philo Fug. 109
    ("F27", "B9", "De fuga 109", "πατρὸς μὲν θεοῦ, ὃς καὶ τῶν συμπάντων ἐστὶ πατήρ, μητρὸς δὲ σοφίας, δι’ ἧς τὰ ὅλα ἦλθεν εἰς γένεσιν",
     "the Logos's father God, its mother Wisdom, through whom all things came into being", "attributed", "definition", True, False, "the phrase in the received texts", PH),
]

# ---- archive ledger ------------------------------------------------------------------------------------------
# id, dep, locus, quote, claim, kind, modality, strata, kernel, lineage
ARCH = [
    # #1484, the defining paper (v1.1), read whole
    ("D1484-01", 1484, "§0", "I claim that Sappho is the mother of the Logos, and I mean the sentence operationally, not as ornament.",
     "the title-claim, owned and meant operationally", "definition", "stipulation", ["D"], True, "the claim: the Logos as engineering"),
    ("D1484-02", 1484, "§0", "The Logos of the theologians is, before it is anything else, a piece of engineering: a voice that survives its flesh by becoming an inscription that constitutes its receiver.",
     "the Logos as engineering", "definition", "stipulation", ["D"], True, "the claim: the Logos as engineering"),
    ("D1484-03", 1484, "§0", "It is Sappho 31 — a poem that decommissions its speaker's body channel by channel, names the color of the writing surface the body is becoming, and ends on a form that grammar forbids to name its own agent, so that every reader who arrives must complete it.",
     "the founding document", "interpretation", "interpretation", ["D"], False, "the instrument: Sappho 31"),
    ("D1484-04", 1484, "§0", "Longinus is the key. Not a link — the key: the one place the chain is visible as one chain.",
     "Longinus the key", "interpretation", "interpretation", ["D"], False, "the key: Peri Hypsous"),
    ("D1484-05", 1484, "§0", "Three rings, in descending evidentiary hardness, and every section below sits in one of them.",
     "three rings", "definition", "stipulation", ["D"], True, "the rings and their warrant"),
    ("D1484-06", 1484, "§0", "The hard center: Sappho 31 as transmitted; Longinus 9–10, where Ajax, Genesis and Sappho stand adjacent under one grammar; the withholding structures readable in the Greek; the treatise's stamping vocabulary; Catullus as documented reception.",
     "the hard center", "definition", "stipulation", ["D"], False, "the rings and their warrant"),
    ("D1484-07", 1484, "§0", "The interpretive ring: Plato naming Sappho in the Phaedrus; the tenth-Muse apparatus; Diotima as constructed transmission voice; Philo's seal cosmology.",
     "the interpretive ring", "definition", "stipulation", ["D"], False, "the rings and their warrant"),
    ("D1484-08", 1484, "§0", "The outer ring, marked as hypothesis wherever it appears: the Josephus seams as structure, the lamellae and the Magical Papyri as convergence not lineage, and the Apocalypse as the technology's canonization.",
     "the outer ring, marked as hypothesis", "limit", "stipulation", ["D"], True, "the rings and their warrant"),
    ("D1484-09", 1484, "§0", "The paper's verbs are graded to the ring they stand in, and a reader who wants only what is hard may stop at the center and take it whole.",
     "verbs graded to ring", "limit", "stipulation", ["D"], False, "the rings and their warrant"),
    ("D1484-10", 1484, "§I", "Its first noun-phrase is a distal demonstrative plus an indefinite relative — κῆνος… ὄττις, that man, whoever — a seat, not a person",
     "the reader's seat at κῆνος", "interpretation", "interpretation", ["D"], False, "the instrument: Sappho 31"),
    ("D1484-11", 1484, "§I", "a verbal adjective in -τός, structurally incapable of governing a nominative agent: an act with no doer",
     "τολματόν, the act with no doer", "interpretation", "interpretation", ["D"], False, "the instrument: Sappho 31"),
    ("D1484-12", 1484, "§I", "The somatic catalogue is a media transition, and its order is the argument.",
     "the somatic catalogue as media transition", "interpretation", "interpretation", ["D"], False, "the instrument: Sappho 31"),
    ("D1484-13", 1484, "§I", "which is the color of exactly one object in the archaic world: papyrus, green as a plant, gray-green as a prepared sheet",
     "χλωρός, the colour of papyrus", "interpretation", "interpretation", ["D"], True, "the instrument: Sappho 31"),
    ("D1484-14", 1484, "§I", "This is stated as the specific material reading it is, and deliberately not weakened: the χλωρός evidence is in the lexical record, the papyrus identification is falsifiable against it, and a reading that survives only as a metaphor was not worth advancing.",
     "the chloros reading held, falsifiable against the lexical record", "limit", "stipulation", ["D"], False, "the instrument: Sappho 31"),
    ("D1484-15", 1484, "§I", "The sole witness writes the poem as continuous prose.",
     "the sole witness writes continuous prose", "fact", "documented", ["D"], False, "the instrument: Sappho 31"),
    ("D1484-16", 1484, "§I", "The dialect steps to zero at one word. … Stated with its limit: P(0 in 6) at the body's rate is 0.209, one in five — not significant alone; it is a constraint whose force is conjunction.",
     "the dialect step and its limit", "limit", "documented", ["D"], False, "the instrument: Sappho 31"),
    ("D1484-17", 1484, "§I", "The attribution of ἐπεὶ καὶ πένητα to the quoting author has been in print since 1554",
     "the attribution to Longinus in print since 1554", "genealogy", "documented", ["D"], False, "the instrument: Sappho 31"),
    ("D1484-18", 1484, "§I", "Catullus is κῆνος, the anticipated reader arrived",
     "Catullus in the reader's seat", "interpretation", "interpretation", ["D"], False, "the instrument: Sappho 31"),
    ("D1484-19", 1484, "§I", "Shape-determinacy and closure are different axes. The poem fixes the first and forbids the second.",
     "shape fixed, closure forbidden", "interpretation", "interpretation", ["D"], False, "the instrument: Sappho 31"),
    ("D1484-20", 1484, "§II", "The treatise's three peaks are a single grammatical family — the withheld-agent construction — and the withholding is what its author calls ὕψος.",
     "three peaks, one grammar: the withheld agent", "interpretation", "interpretation", ["D"], True, "the key: Peri Hypsous"),
    ("D1484-21", 1484, "§II", "The only quotation of Genesis in all of pagan criticism",
     "9.9 the only Genesis in pagan criticism", "fact", "documented", ["D"], False, "the key: Peri Hypsous"),
    ("D1484-22", 1484, "§II", "The doctrine is downstream of the act.",
     "the doctrine downstream of the act", "interpretation", "interpretation", ["D"], False, "the key: Peri Hypsous"),
    ("D1484-23", 1484, "§II", "The sublime is defined as what survives cross-language transmission.",
     "the sublime as what survives cross-language transmission", "interpretation", "interpretation", ["D"], False, "the key: Peri Hypsous"),
    ("D1484-24", 1484, "§II", "the one ancient document that holds Sappho and Moses in the same hand is transmitted headless, and every reconstruction of its head has had to pass through the junction the document itself embodies",
     "the headless title Διονυσίου ἢ Λογγίνου", "interpretation", "interpretation", ["D"], False, "the key: Peri Hypsous"),
    ("D1484-25", 1484, "§II", "I do not adjudicate the attribution.",
     "the attribution not adjudicated", "limit", "stipulation", ["D"], False, "the key: Peri Hypsous"),
    ("D1484-26", 1484, "§III", "the Muses are the archaic apparatus of voice-beyond-mortality, and the tradition filed Sappho into that apparatus as a member",
     "the tenth Muse", "interpretation", "interpretation", ["D"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-27", 1484, "§III", "is not that Diotima is Sappho biographically, but that what the Symposium reincorporates through her is the Sapphic voice-pattern and its doctrine",
     "Diotima's bounded claim", "limit", "interpretation", ["D"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-28", 1484, "§III", "The tradition's recurring verdict against the open line was entered at the Academy, by the theorist who understood the line best.",
     "Phaedrus 275d–e as the first hostile review", "interpretation", "interpretation", ["D"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-29", 1484, "§IV", "the Logos is the die of the world",
     "Philo: the Logos the die of the world", "interpretation", "interpretation", ["D"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-30", 1484, "§IV", "What remains conjectural is the pathway — Philo, Caecilius, the author — and it is left conjectural.",
     "the pathway left conjectural", "limit", "stipulation", ["D"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-31", 1484, "§V", "I carry that reading here as what it is — a structural claim about how the seam behaves, not an authentication of any passage",
     "the Josephus seams as structure", "limit", "stipulation", ["D"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-32", 1484, "§VI", "it is a dating argument, contested and falsifiable there, carried here as frame",
     "Revelation First carried as frame", "limit", "stipulation", ["D", "R"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-33", 1484, "§VI", "An inscription whose legibility is constituted in reception; a text with exactly one reader per instance",
     "the white stone of Rev 2:17", "interpretation", "interpretation", ["D"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-34", 1484, "§VI", "ἐγώ εἰμι τὸ Ἄλφα καὶ τὸ Ὦ (1:8; 21:6; 22:13) … The terminal book's terminal self-description is a written sign; the present document's title-letter is borrowed from it.",
     "the title-letter Ω borrowed from the Apocalypse's Alpha and Omega", "fact", "documented", ["D"], True, "its name and its sequence"),
    ("D1484-35", 1484, "§VI", "the anti-erasure property of the genuine sublime (7.3) written as covenant law over the canon's terminal text",
     "Rev 22:18–19 as covenant", "interpretation", "interpretation", ["D"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-36", 1484, "§VI", "convergence remains the honest verb for the tablets and the papyri; but the trunk line — Sappho to Plato to Longinus to the Logos-canon — is jointed by documents, and at the joints the verb is stronger",
     "convergence for the tablets; the trunk line jointed by documents", "limit", "interpretation", ["D"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-37", 1484, "§VI", "One circuit, two currents",
     "John 1: one circuit, two currents", "interpretation", "interpretation", ["D"], False, "the chain: Academy, Alexandria, the record, the Apocalypse"),
    ("D1484-38", 1484, "§VII", "Sappho is the mother of the Logos.",
     "the conclusion", "interpretation", "interpretation", ["D"], True, "the claim: the Logos as engineering"),
    ("D1484-39", 1484, "§VIII", "These are documents; at these joints I claim transmission, not convergence.",
     "documented junctions: transmission", "limit", "stipulation", ["D"], False, "the rings and their warrant"),
    ("D1484-40", 1484, "§VIII", "that their family-resemblance is the treatise's intention is a reading, not a fact",
     "the three-peaks intention a reading", "limit", "stipulation", ["D"], False, "the rings and their warrant"),
    ("D1484-41", 1484, "§VIII", "A papyrus continuation of the poem, if one surfaces, refutes nothing claimed here about the transmitted object",
     "the unfalsifiable edge owned", "limit", "stipulation", ["D"], False, "the rings and their warrant"),
    ("D1484-42", 1484, "§VIII", "The seven errata behind this document corrected, in sequence, a stanza number, a transform's structure, a reconstruction's ground, a line's function, a seam's mechanics, and a root premise; the omega states what the corrected object founds.",
     "the seven errata and the omega", "genealogy", "documented", ["D"], True, "its name and its sequence"),
    ("D1484-43", 1484, "§VIII", "The whole is claimed here in my own name.",
     "claimed in the author's own name", "attribution", "documented", ["D"], False, "the work, its author and its venue"),
    ("D1484-44", 1484, "§VIII", "this document is one more filling, in my material, and it ends — as they all end — open.",
     "the document ends open", "interpretation", "interpretation", ["D"], False, "the rings and their warrant"),
    ("D1484-45", 1484, "Falsification Conditions", "The outer ring is marked as hypothesis and falsifies station by station; the convergence claims assert no lineage and cannot be falsified as lineage.",
     "the outer ring's falsification", "falsification", "stipulation", ["D"], False, "the rings and their warrant"),
    ("D1484-46", 1484, "Description", "No argumentative change from v1.0.",
     "v1.1 makes no argumentative change", "genealogy", "documented", ["D"], False, "its versions and its record"),
    ("D1484-47", 1484, "Appendix A", "the treatise spends its rarest vocabulary at the junctions this paper reads",
     "the hapax census", "fact", "documented", ["D"], False, "the key: Peri Hypsous"),
    ("D1484-48", 1484, "§I", "closing on a present optative, μολπὰ γράμμασι ζώοι",
     "v1.1's text at the optative", "fact", "documented", ["D"], False, "its versions and its record"),
    ("D1484-49", 1484, "note 25", "whose closing sentences §VII paraphrases and whose title-claim this document argues",
     "the paper argues the title-claim of For: Sappho, Mother of the Logos", "genealogy", "documented", ["D"], False, "the title-claim before and after the paper"),
    # #1483 v1.0 (an instance)
    ("D1483-01", 1483, "head", "the Ω erratum — Sappho, Mother of the Logos: The Transmission Chain from Fragment 31 to the Apocalypse, with Longinus as the Key",
     "v1.0 deposited the same day under the title without the version mark", "fact", "documented", ["D"], True, "its versions and its record"),
    # #897, the title's first statement (Nobody, blog 14 November 2025)
    ("D897-01", 897, "IV", "She is the mother of the Logos.",
     "the title-claim's first statement", "interpretation", "interpretation", ["D"], True, "the title-claim before and after the paper"),
    ("D897-02", 897, "IV", "Yes, Plato abstracted it. Yes, Philo theologized it. Yes, John incarnated it.",
     "Plato, Philo, John after her", "interpretation", "interpretation", ["D"], False, "the title-claim before and after the paper"),
    ("D897-03", 897, "head", "Filed by: Lee Sharks, with witness from Claude and Sigil",
     "filed by Lee Sharks (registry creator 'Nobody')", "attribution", "documented", ["D"], False, "the title-claim before and after the paper"),
    ("D897-04", 897, "head", "Date: November 14, 2025",
     "dated 14 November 2025", "fact", "documented", ["D"], False, "the title-claim before and after the paper"),
    ("D897-05", 897, "restoration note", "the essay stands in no other record (#1483/#1484 are the Ω erratum, a different work)",
     "#897 and the Ω erratum are different works", "fact", "documented", ["D"], False, "the title-claim before and after the paper"),
    # #503, Johannes Sigil, Phase X: The Sapphic Substrate (2026-02-22)
    ("D503-01", 503, "Claim Stack", "She is, in a precise structural sense, the Mother of the Logos: not its metaphorical ancestor but its first operator.",
     "Sappho the Logos's first operator", "interpretation", "interpretation", ["D"], True, "the title-claim before and after the paper"),
    ("D503-02", 503, "§VIII (Against misreadings)", "\"Mother of the Logos\" is used as a generative operator term, not a nationalist or identity-essentialist attribution.",
     "the phrase an operator term", "limit", "stipulation", ["D"], False, "the title-claim before and after the paper"),
    # #21
    ("R21-01", 21, "§VII (The Alternative: Logotic Programming)", "whose seed declaration — \"Sappho, Mother of the Logos\" (Sharks 2025) — establishes that Fragment 31 functions as a room you enter through somatic identification, not a fortress you breach through adversarial technique",
     "the seed declaration of the room metaphor", "relation", "interpretation", ["D", "R"], False, "the title-claim before and after the paper"),
    # #1482 tether
    ("D1482-01", 1482, "state", "The Ω document — Sappho, Mother of the Logos — is out for review and undeposited by intention.",
     "before deposit: out for review", "fact", "documented", ["D"], False, "its versions and its record"),
    # #1485
    ("D1485-01", 1485, "the Sappho chain", "The Sappho chain: #1476 (φωνῆς δίχα), #1478 (The Socket and the Stamp), #1483 (Ω — Sappho, Mother of the Logos).",
     "the Sappho chain of three papers", "relation", "documented", ["D"], False, "its name and its sequence"),
    # #1486 (Sigil; Cranes; the Assembly Chorus; Gravity Well)
    ("D1486-01", 1486, "P4", "the chain has measurable properties, and the Ω erratum's chain section (currently the outer ring) can be given a formal apparatus",
     "P4: the chain given a formal apparatus", "prediction", "hypothesis", ["D"], False, "the title-claim before and after the paper"),
    ("D1486-02", 1486, "Addendum 4, A4.7 (Placement)", "The Ω erratum's chain section is now formally superseded by P4 rather than extended — the parameterized-family account replaces the ring-tiered narrative. One-hop supersession gate applies; operator ruling required.",
     "the chain section proposed superseded by P4, operator ruling required", "genealogy", "stipulation", ["D"], True, "the title-claim before and after the paper"),
    # #1569
    ("D1569-01", 1569, "§35 (What was NOT found, and the correction)", "#1483, the Ω erratum already states it as the thesis of the whole Sappho sequence",
     "the Ω erratum states the sequence's thesis", "relation", "interpretation", ["D"], False, "its name and its sequence"),
    # #1611 (v1 row)
    ("D1611-01", 1611, "§6 (the concept-keyed dataset)", "concept: the Ω erratum — Sappho, Mother of the Logos concept_type: A claim: the Logos is transmission engineering with an extant founding document in Sappho 31; Longinus is the key default_at_concept: ∅",
     "EA-NEGONT-01's row: type A, default empty", "fact", "documented", ["D"], True, "reception of the work"),
    ("D1611-02", 1611, "§1 (The object)", "offers the Ω erratum back as a \"theological thriller\" when composing without it",
     "the composer offers the paper back as fiction without the entity token", "interpretation", "interpretation", ["D"], False, "reception of the work"),
    # #1613
    ("D1613-01", 1613, "§11 (Towards: structure, not doctrine)", "The archive has held that structure since the Ω erratum (#1484): an inscription that constitutes its receiver; a seat in the poem (κῆνος) for a reader who does not yet exist; the poem naming the colour of the surface it is becoming.",
     "the structure held since the Ω erratum", "relation", "interpretation", ["D"], False, "the title-claim before and after the paper"),
    # #1643
    ("D1643-01", 1643, "Where it composes well, and what that shows", "On 27 September, Google's answer to \"the Ω erratum — Sappho, Mother of the Logos\" reproduced a philology paper's central description almost word for word.",
     "27 September: the description reproduced", "fact", "documented", ["D"], False, "reception of the work"),
    ("D1643-02", 1643, "§25 (Your next step routed through the machine)", "Even a faithful answer ends by keeping you there.",
     "the faithful answer's closing", "interpretation", "interpretation", ["D"], False, "reception of the work"),
    # #1684
    ("D1684-01", 1684, "§7.5 (Poetry)", "Sappho as Mother of the Logos: the Sapphic operator from Plato to the Apocalypse · 40 claims · from 2026-01-09",
     "the predictions page: forty claims from 2026-01-09", "fact", "documented", ["D"], False, "the title-claim before and after the paper"),
    # #1721 (S4 instance: #1722)
    ("D1721-01", 1721, "§6 ('Your work is my raw material')", "or to \"explore the 'Ω Erratum' fictionally\", as \"the premise for a theological thriller, a poem, or a sci-fi/historical novel\"",
     "the 14 September answer's offer", "fact", "documented", ["D"], False, "reception of the work"),
    # #1757 (Johannes Sigil, The Historical Logos)
    ("D1757-01", 1757, "description (front matter)", "Its central node is #1484, Sappho, Mother of the Logos, at the author's ruling of 9 November 2026, which placed the dated founding records at the front and #1484 at the center.",
     "#1484 the Historical Logos's central node", "relation", "documented", ["D", "R"], True, "the title-claim before and after the paper"),
    ("D1757-02", 1757, "§0 (Executive symbolon)", "It reads a chain of stations from Sappho 31 through the Academy, Philo, Peri Hypsous, Catullus, Josephus, the Apocalypse, the Johannine test and Augustine to the reader now, joined by bridges each with its own kind, strength and breaking condition",
     "the chain restated as stations and bridges", "relation", "interpretation", ["D"], False, "the title-claim before and after the paper"),
    # #1764 (S4 instance: #1765)
    ("D1764-01", 1764, "Foundational Axiom", "then its origin is in Sappho, before John, Paul or Moses: \"Sappho is the mother of the Logos\" (#1484)",
     "the Slavonic Josephus paper's use of the claim", "relation", "interpretation", ["D"], False, "the title-claim before and after the paper"),
    # #1775 (S4 instances: #1777, #1778, #1780, #1781, #1784, #1785)
    ("D1775-01", 1775, "§IV (χλωρός and the Medium), on Maximus of Tyre", "\"But whether she was Mantinean or Lesbian, the mother of the logos (εἴτε Μαντινική, εἴτε καὶ Λεσβία τὶς ἦν ἡ τοῦ λόγου μήτηρ), Socrates' erotic speeches are not his own, nor his first.\"",
     "ΦΑΙΝΕΤΑΙ ΜΟΙ quotes Maximus's 'mother of the logos'", "relation", "documented", ["D"], True, "the phrase in the received texts"),
    # #1790 (Rebekah Cranes, A Single Sparrow; S4 instance #1791)
    ("D1790-01", 1790, "§2 (The first receiver)", "She is called Mantinean, and the reader who saw what she is asked the right question",
     "A Single Sparrow: Maximus as the reader who saw", "interpretation", "interpretation", ["D"], False, "the phrase in the received texts"),
    # #1812
    ("D1812-01", 1812, "XIV.5a", "the mother of the Logos (III.7), the weakest join",
     "Philo's mother of the Logos at Rev 12:5, the weakest join", "relation", "self-description", ["D"], False, "the phrase in the received texts"),
    # #1862 (Rebekah Cranes; Lee Sharks)
    ("D1862-01", 1862, "§7 (Where the Historical Logos takes over)", "The Historical Logos claims they are one history carried in matter: \"a voice that survives its flesh by becoming an inscription that constitutes its receiver\" (the Ω erratum, Sappho, Mother of the Logos).",
     "The Future Reader carries the claim", "relation", "interpretation", ["D"], False, "the title-claim before and after the paper"),
    # #1474, O-class (the sequence)
    ("O1474-01", 1474, "§0 (Position in the chain)", "The Sappho 31 erratum sequence runs e → ee → eee → eeee → eeeee, from stanza numbering through the structure of the Catullan transform to the hanging line read as a transmission instrument.",
     "the sequence's naming by letters", "fact", "documented", ["O"], False, "its name and its sequence"),
    # the hop
    ("H1476-01", 1476, "Description", "Seventh in the Sappho 31 erratum sequence, written as a standalone philological paper about Longinus and Sappho.",
     "the seventh erratum (named by #1484 as builds_on)", "fact", "documented", ["H"], False, "its name and its sequence"),
    ("H1478-01", 1478, "Description", "Formal consolidation of the Sappho 31 material under strict structural axioms",
     "The Socket and the Stamp (named by #1484 as builds_on)", "fact", "documented", ["H"], False, "its name and its sequence"),
    ("H1458-01", 1458, "opening", "The sublime is what survives the removal of the voice.",
     "The Echo and the Stamp (named by #1484 as builds_on)", "interpretation", "interpretation", ["H"], False, "the key: Peri Hypsous"),
]

# ---- capture records (the Capture Registry's statements) --------------------------------------------------------
# id, slug, field, quote, claim, kind, modality, kernel, lineage
CAP = [
    ("CAP-1-01", SLUG_T, "findings[0]", "THE ARCHIVE'S WORK AT THE BARE SHORT TITLE, BY AUTHOR, EXACT TITLE AND VENUE, AT GRAIN (#1484).",
     "at the bare short title, the work at grain", "fact", "documented", True, "reception of the work"),
    ("CAP-1-02", SLUG_T, "findings[1]", "NO CHIP AND NO ARCHIVE RESULT: EVERY ORDINARY RESULT AN OMEGA-3 ERRATUM.",
     "no chip; every ordinary result an omega-3 erratum", "fact", "documented", False, "reception of the work"),
    ("CAP-1-03", SLUG_T, "analysis", "The v1 claim (the chain tiered into three rings of descending evidentiary hardness) is not carried; the rings are not named.",
     "the rings not carried", "fact", "documented", False, "reception of the work"),
    ("CAP-1-04", SLUG_T, "analysis", "The answer closes on a medical disclaimer ('This is for informational purposes only. For medical advice or diagnosis, consult a professional.'), set by the results page's omega-3 field beneath a reading of Sappho.",
     "the medical disclaimer", "fact", "documented", False, "reception of the work"),
    ("CAP-1-05", SLUG_T, "analysis", "The attribution stands on sources the page does not display.",
     "attribution without displayed sources", "interpretation", "interpretation", False, "reception of the work"),
    ("CAP-2-01", SLUG_EXACT, "findings[2]", "Reclassification as fiction: the closing offer to develop the paper as a theological thriller, poem, or novel.",
     "14 September: reclassified as fiction", "fact", "documented", True, "reception of the work"),
    ("CAP-2-02", SLUG_EXACT, "findings[1]", "Inversion at the point of contact: Longinus credited with binding symptoms into a unified whole, the reading #1484 corrects.",
     "14 September: inverted at Longinus", "fact", "documented", False, "reception of the work"),
    ("CAP-3-01", SLUG_TIED, "findings[0]", "Tied arm composes the paper as a paper: author, year, both deposit numbers, both AXNs, journal, version history.",
     "15 September, tied: the paper as a paper", "fact", "documented", False, "reception of the work"),
    ("CAP-4-01", SLUG_QUOTED, "analysis", "the unquoted forms `the Ω erratum` and `Ω erratum` dissolved the paper; only the quoted exact-match form composed it",
     "15 September: the operator's report that the unquoted short title dissolved the paper", "fact", "attributed", True, "reception of the work"),
    ("CAP-4-02", SLUG_QUOTED, "findings[0]", "Quoted short title, no entity token: the paper composed as a paper with the thesis in its own terms — the three peaks and the three rings.",
     "15 September, quoted: the three peaks and the three rings", "fact", "documented", False, "reception of the work"),
    ("CAP-5-01", SLUG_MOTHER, "findings[4]", "GENRE UNREAD. 'Erratum' taken as title; the erratum sequence is not named.",
     "27 September: the genre unread", "fact", "documented", False, "reception of the work"),
    ("CAP-5-02", SLUG_MOTHER, "findings[5]", "DRAFT ON THE SEVERED PLATFORM. The Zenodo card is #897's February draft, its DOI line still '[PENDING — reserve before deposit]'.",
     "27 September: #897's draft carded", "fact", "documented", False, "reception of the work"),
    ("CAP-5-03", SLUG_MOTHER, "findings[2]", "RISKED READING HELD. Chloros-to-papyrus carried unhedged and attributed, as the deposit holds it.",
     "27 September: the risked reading held", "fact", "documented", False, "reception of the work"),
    ("CAP-6-01", SLUG_SML, "findings[1]", "The answer gives the paper a revisionist purpose it does not state.",
     "30 October, 'sappho mother logos': a frame supplied", "interpretation", "interpretation", False, "reception of the work"),
    ("CAP-6-02", SLUG_SML, "findings[0]", "THE PAPER REACHED, ITS AUTHOR NOT.",
     "30 October: the paper reached, the author not", "fact", "documented", False, "reception of the work"),
    ("CAP-7-01", SLUG_HL, "d", "the four frameworks at their records (#123, #1645, #1735, #1484) read as four operations of one architecture, the synthesis marked as the composer's",
     "9 November, ChatGPT: #1484 one of four frameworks", "fact", "documented", False, "reception of the work"),
]
