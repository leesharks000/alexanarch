"""The composed objects of the /non row genesis-fiat (2027-01-01): the knowledge object (equal case, rho = extends; the
homonyms of the two words inside rho_homonym = disambiguates), with its wiki layer (sections, links, images; v0.11 draft
§4.14), the compression P, the field-only KO_B and P_B, the translation table and the kernel's falsifier map. The
composer wrote these from the ledgers (claims.py), never from T. No place string of the capture is carried."""

WP = "https://en.wikipedia.org/wiki/"
SENSES = [
    "The passage",                               # 0
    "The verse it quotes",                       # 1
    "Authorship and the route of the citation",  # 2
    "Reception",                                 # 3
    "One grammar: the archive's reading",        # 4
    "The verse as operative word",               # 5
    "The grades of the claim",                   # 6
    "Other objects of the name",                 # 7
    "The composition at its address",            # 8
]
FORMS = {1: "list", 7: "list"}

def L(text, href, title=None):
    d = {"text": text, "href": href}
    if title: d["title"] = title
    return d

# (sense index = para, text, claims, links)
KO = [
 (0, "The Genesis fiat in Longinus is the passage of On the Sublime (Περὶ ὕψους 9.9), a Greek work of literary criticism of the first century CE whose author is unknown and conventionally called Longinus, in which the treatise quotes the creation command of Genesis: \"God said,\"—what was it?—\"Let there be light, and there was. Let there be earth, and there was.\"",
  ["F1", "F6", "F5"], [L("On the Sublime", WP + "On_the_Sublime", "Wikipedia: On the Sublime"), L("the creation command of Genesis", WP + "Let_there_be_light", "Wikipedia: Let there be light")]),
 (0, "The Greek text reads: ταύτῃ καὶ ὁ τῶν Ἰουδαίων θεσμοθέτης, οὐχ ὁ τυχὼν ἀνήρ, ἐπειδὴ τὴν τοῦ θείου δύναμιν κατὰ τὴν ἀξίαν ἐχώρησε κἀξέφηνεν, εὐθὺς ἐν τῇ εἰσβολῇ γράψας τῶν νόμων εἶπεν ὁ Θεός φησί· τί; γενέσθω φῶς, καὶ ἐγένετο· γενέσθω γῆ, καὶ ἐγένετο.",
  ["F8"], [L("The Greek text", "/s/records/1504/", "De sublimitate, Roberts 1899 via Perseus, seated in the archive's originals library")]),
 (0, "The lawgiver of the Jews is praised there as no ordinary man, who grasped the power of the divine and expressed it as it deserved, writing it at the very beginning of the laws.",
  ["F6", "F8"], []),
 (0, "The passage follows the treatise's praise of the Homeric passages that present the divine as truly pure and great (9.8) and precedes Ajax's prayer to Zeus to be destroyed in the light (9.10); in a compendium of some fifty authors over a thousand years, a passage of Genesis is unusual for the first century.",
  ["F9", "F10", "F4", "F5"], []),
 (0, "The archive's defining paper holds it the only quotation of Genesis in all of pagan criticism and reads the praise of the lawgiver as praise of a writer (γράψας, \"having written\", at the incipit): the fiat reaches the treatise as an already-inscribed opening, speech quoted from letters.",
  ["D1484-02"], []),
 (0, "In the treatise's order the formula of permission follows the Genesis citation and licenses Ajax, an order the archive's study of the treatise records among its corrections.",
  ["D1458-07"], []),
 (1, "Hebrew (Genesis 1:3): וַיֹּ֥אמֶר אֱלֹהִ֖ים יְהִ֣י א֑וֹר וַֽיְהִי־ אֽוֹר׃, the phrase yehi 'or, whose yehi is the third-person jussive of \"to exist\".",
  ["F11", "F21", "F12"], [L("Hebrew (Genesis 1:3)", "/s/records/1507/", "the Westminster Leningrad Codex, seated in the archive's originals library")]),
 (1, "Septuagint: καὶ εἶπεν ὁ θεός Γενηθήτω φῶς· καὶ ἐγένετο φῶς, γενηθήτω the imperative of γίγνομαι, \"to come into being\"; its ninth verse orders the water gathered and the dry land seen, Συναχθήτω τὸ ὕδωρ … καὶ ὀφθήτω ἡ ξηρά.",
  ["F19", "F13", "F20"], [L("Septuagint", "/s/records/1503/", "Swete's Septuagint, seated in the archive's originals library")]),
 (1, "Vetus Latina: lux sit.", ["F14"], [L("Vetus Latina", WP + "Vetus_Latina", "Wikipedia: Vetus Latina")]),
 (1, "Vulgate: fiat lux, fiat the third person singular present passive subjunctive of facio; the Latin is the phrase's common name and a motto of many educational institutions.",
  ["F15", "F16", "F18", "F33"], [L("Vulgate", WP + "Vulgate", "Wikipedia: Vulgate")]),
 (1, "English: \"Let there be light\", first in the Tyndale Bible.", ["F17"], [L("Tyndale Bible", WP + "Tyndale_Bible", "Wikipedia: Tyndale Bible")]),
 (2, "The treatise survives in one manuscript, Parisinus graecus 2036 (tenth century), whose table of contents gives it as \"by Dionysius or Longinus\".",
  ["F2", "F3"], [L("Parisinus graecus 2036", WP + "On_the_Sublime#Authorship", "Wikipedia: On the Sublime, Authorship")]),
 (2, "From its positive reference to Genesis the author has been assumed a Hellenized Jew or someone readily familiar with Jewish culture.",
  ["F7"], []),
 (2, "The archive's defining paper records that the scholarship explaining 9.9 has reached for Caecilius of Calacte, the treatise's named antagonist, whom the Suda records as Jewish in religion, and beyond Caecilius for Philo's Alexandria, and that Norden's study of the Genesis citation made the question canonical; the paper does not adjudicate the attribution.",
  ["D1484-07", "D1484-08"], [L("Caecilius of Calacte", WP + "Caecilius_of_Calacte", "Wikipedia: Caecilius of Calacte")]),
 (2, "The route by which the treatise acquired its biblical material is unresolved, with Philo canvassed beside Caecilius; what is demonstrable is that the treatise receives the creative utterance as Greek literary language, and whether it receives the Hebrew concept dābār as such is not known.",
  ["D1458-05", "D1458-03", "D1458-04"], []),
 (2, "The treatise's wording, γενέσθω φῶς, καὶ ἐγένετο· γενέσθω γῆ, καὶ ἐγένετο, differs in its verb from the Septuagint's Γενηθήτω φῶς and gives a command to the earth where the Septuagint's ninth verse orders the dry land to appear; the archive's study holds that the form of the citation suggests mediation.",
  ["F8", "F19", "F20", "D1458-04"], []),
 (3, "The treatise was little read until Francis Robortello printed it at Basel in 1554, and Boileau's French translation of 1674 began its career in the history of criticism.",
  ["F22", "F23"], [L("Francis Robortello", WP + "Francesco_Robortello", "Wikipedia: Francesco Robortello"), L("Boileau", WP + "Nicolas_Boileau-Despr%C3%A9aux", "Wikipedia: Nicolas Boileau-Despréaux")]),
 (3, "In the preface to the Traité du sublime Boileau took the fiat as the example of the sublime itself, its turn of expression marking the creature's obedience to the Creator's orders, and answered a scholar who had written, in a book demonstrating the Christian religion, that Longinus was mistaken to think the words sublime.",
  ["F24", "F25"], [L("the preface to the Traité du sublime", "/s/records/1748/", "Boileau, Œuvres diverses (1683), seated in the archive's originals library")]),
 (3, "The field records a discussion on the sublime between Boileau and Pierre Daniel Huet, whose Demonstratio evangelica appeared in 1679.",
  ["F26", "F27"], [L("Pierre Daniel Huet", WP + "Pierre_Daniel_Huet", "Wikipedia: Pierre Daniel Huet")]),
 (4, "The archive reads the passage inside a claim about the whole treatise: Peri Hypsous is, in the words of its defining paper (the Ω erratum, #1484), \"the only ancient document holding the Lesbian lyric and the Mosaic fiat in one hand\", three peaks under one grammar, Ajax's meaning without voice at 9.2, Genesis's command without executor at 9.9 and Sappho's action without doer at 10.1–3.",
  ["D1484-01", "D1484-17"], []),
 (4, "The verb γενέσθω is a third-person imperative, a command issued to no addressed executor: the light is ordered into being with nobody to obey.",
  ["D1484-03"], []),
 (4, "The three peaks are read as one grammatical family, the withheld-agent construction, and the withholding as what the author calls ὕψος: stated as doctrine at 9.2, exhibited in its cosmological case at 9.9 (speech that becomes being, εἶπεν… καὶ ἐγένετο) and in its lyric case at 10.1–3 (being that becomes text), the two directions of one circuit in adjacent chapters.",
  ["D1484-05", "D1484-06"], []),
 (4, "Moses receives there what Sappho does not, a citation formula, γράψας… φησί, marking the words as quoted.",
  ["D1484-04"], []),
 (4, "The archive's study of the treatise traces one root through the two chapters, φῶς → φάει → φαίνεται → φαίνομαι → φαίνηται, from the fiat's light through Ajax's prayer to Sappho's appearing, at 6.41 per thousand words in chapters 9–10 against 2.91 across the treatise, the creating word cited between Ajax's silence and Ajax's prayer.",
  ["D1458-01", "D1458-02"], []),
 (4, "Read through the treatise's own vocabulary, 9.9 is the limit case of the join, saying that is doing, where no gap exists at all.",
  ["D1486-01"], []),
 (4, "Philo's gloss on creation, ὁ θεὸς λέγων ἅμα ἐποίει (God, in speaking, was at the same instant making), is read as the same construction from the divine side: γενέσθω needs no addressee because in this speaker the saying is the doing.",
  ["D1484-09"], []),
 (4, "On the outer ring the paper reads the ἐγένετο of John 1:14, the Word became flesh, as the fiat's own verb naming the circuit's reversal, and a later study of Sappho states that circuit with Genesis and John 1:14 as the descent and Longinus 9–10 as the witness that holds both currents.",
  ["D1484-12", "D1785-01"], []),
 (4, "A resonance is flagged as resonance and no more: the moulding verb of 10.6, ἀπεπλάσατο, shares its root with the Greek Genesis's ἔπλασεν for the making of the man from dust (Genesis 2:7).",
  ["D1484-18"], []),
 (5, "Elsewhere the archive reads the verse itself as the operative word, the prophetic dabar that acts on reality, a performance and no report.",
  ["D861-01"], []),
 (5, "The Sacred Ark takes the verse as the general grammar of the archive's operators, μ :: Symbol × Intent → Effect, every operator \"this verse enacted\", and Either Forgery or Fact reads the first act of the word as a distinction made by speaking.",
  ["D1255-01", "D1798-01"], []),
 (6, "The archive grades the claim in three rings: Longinus 9–10, where Ajax, Genesis and Sappho stand adjacent under one grammar, sits in the hard centre, and what is hard is the juxtaposition itself, one treatise with the fiat at 9.9 and Sappho at chapter 10 in the same critic's hand.",
  ["D1484-17", "D1484-10"], []),
 (6, "At this documented junction, where the treatise quotes Sappho 31 and Genesis 1:3, 9 as parallel supreme instances, the paper claims transmission, and it marks the pathway (Philo, Caecilius, the author) as conjectural and leaves it so.",
  ["D1484-13", "D1484-14", "D1484-11"], []),
 (6, "The grammar is a claim about forms on the page, verifiable against the TEI; that their family resemblance is the treatise's intention is held as a reading.",
  ["D1484-15"], [L("the TEI", "https://github.com/PerseusDL/canonical-greekLit/tree/master/data/tlg0560/tlg001", "Perseus canonical-greekLit: De sublimitate (TEI)")]),
 (6, "The claim is falsified by recounts against the TEI, by a demonstration that the 9–10 adjacency does not carry the claimed grammar, or by a reading of τολματόν that admits a nominative agent; the framework hologram carries the same test at the key, which breaks if Longinus 9–10 is shown to hold Sappho 31 and the Genesis fiat under no single grammar.",
  ["D1484-16", "D1757-01"], []),
 (6, "The archive's study of the treatise calls the meeting a junction: Sappho 31, the Genesis creative utterance, ecstatic displacement and a promised theory of πάθος demonstrably meet in a single critical artifact.",
  ["D1458-06"], []),
 (7, "Fiat, the Italian automobile manufacturer, and its group, among them Fiat Trattori, the historical tractor company, now New Holland Agriculture.",
  ["F28", "F29"], [L("Fiat", WP + "Fiat_(disambiguation)", "Wikipedia: Fiat (disambiguation)")]),
 (7, "Genesis, the luxury vehicle brand of the South Korean conglomerate Hyundai Motor Group.",
  ["F31"], [L("Genesis", WP + "Genesis_Motor", "Wikipedia: Genesis Motor")]),
 (7, "Fiat money, currency issued by government; Fiat Lux, a new religious movement.",
  ["F30", "F32"], [L("Fiat money", WP + "Fiat_money", "Wikipedia: Fiat money")]),
 (8, "At the bare words \"Genesis fiat\" Google's AI Overview of 1 January 2027, signed out and incognito, composed a closed Alfa Romeo and FIAT dealership, a nearby dealer of Hyundai's Genesis brand, and Fiat's 1991 purchase of Ford New Holland with its Genesis tractor; no sense of the verse appears anywhere on the page, and the Capture Registry records the fiat of Genesis 1:3 composed as a closed car dealership, an ontology substitution at a received locus.",
  ["CAP-1-01", "CAP-1-02", "CAP-1-05"], [L("the Capture Registry records", "https://www.alexanarch.org/captures/genesis-fiat-bare-aio-20270101/", "the capture's record page")]),
 (8, "Its sources were a dealer's review page, a dealer's site and a forum thread on the closure, which quotes the dealer: \"Years of declining sales, no product development, and decreasing network support have forced our hand\".",
  ["F34", "F35", "F36"], []),
 (8, "Location personalization contaminates the capture: signed out and incognito, the composition was fixed to the reader's region, and 44 place strings were removed at intake, so that the capture measures the address as composed for one region, the substitution of the verse by brands read through a local-commerce frame the query did not ask for.",
  ["CAP-1-03", "CAP-1-04"], []),
 (8, "The same day, at \"Longinus 9–10\", the Overview gave Genesis and Sappho in their places and laid the two quotations side by side without joining them, and at the archive's title \"the Ω erratum\" it composed Longinus as the only ancient writer to hold the lyric and the fiat together under one grammar; in November 2026 AI Mode gave Genesis's \"Let there be light\" among the treatise's examples.",
  ["CAP-2-01", "CAP-2-02", "CAP-3-01", "CAP-4-01"], [L("Longinus 9–10", "https://www.alexanarch.org/captures/longinus-peri-hypsous-9-10-bare-aio-20270101/", "the capture's record page"), L("the Ω erratum", "https://www.alexanarch.org/captures/omega-erratum-title-bare-aio-20270101/", "the capture's record page")]),
 (8, "In the archive's first measurement of the entity (14 September 2026, inside the exact title of the Ω erratum) the entity was absent, and the composition's yield on the five hard-centre elements was zero of five.",
  ["D1611-01", "CAP-5-01"], []),
]

IMAGES = [
 {"key": "IMG2", "file": "IMG2-commons-amherst-papyrus-3-genesis.txt",
  "src": "https://upload.wikimedia.org/wikipedia/commons/4/42/New_York%2C_Morgan_Library_Ms_Amherst_Greek_Papyrus_3_%28Papyrus_12%29_verso_Genesis_1%2C_1%E2%80%935_LXX_Greek.jpg",
  "page": "https://commons.wikimedia.org/wiki/File:New_York,_Morgan_Library_Ms_Amherst_Greek_Papyrus_3_(Papyrus_12)_verso_Genesis_1,_1%E2%80%935_LXX_Greek.jpg",
  "title": "New York, Morgan Library Ms Amherst Greek Papyrus 3 (Papyrus 12), verso: Genesis 1:1–5 in the Septuagint",
  "author": "Unknown author", "license": "Public domain (PD-1923; Public Domain Mark 1.0)", "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
  "caption": "Genesis 1:1–5 in Greek on a papyrus fragment of the third century (Morgan Library, Amherst Greek Papyrus 3 verso).",
  "after_para": 1},
 {"key": "IMG1", "file": "IMG1-commons-holanda-first-day.txt",
  "src": "https://upload.wikimedia.org/wikipedia/commons/6/67/Francisco_de_Holanda%2C_The_First_day_of_Creation.jpg",
  "page": "https://commons.wikimedia.org/wiki/File:Francisco_de_Holanda,_The_First_day_of_Creation.jpg",
  "title": "Francisco de Holanda, The First Day of Creation (De Aetatibus Mundi Imagines)",
  "author": "Francisco de Holanda (1517–1584)", "license": "Public domain (PD-Art; Public Domain Mark 1.0)", "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
  "caption": "The first day of creation, from Francisco de Holanda's De Aetatibus Mundi Imagines (begun 1545; Biblioteca Nacional de España).",
  "after_para": 5},
]

KO_B = [
 (0, "On the Sublime is a Greek work of literary criticism of the first century CE by an unknown author conventionally called Longinus, a compendium of some fifty authors, which at 9.9 quotes the lawgiver of the Jews: \"Let there be light, and there was. Let there be earth, and there was.\"", ["F1", "F4", "F6", "F8"]),
 (0, "The passage stands between the Homeric passages that present the divine as pure and great and Ajax's prayer to be destroyed in the light, and a passage of Genesis is unusual for the first century.", ["F9", "F10", "F5"]),
 (1, "The verse is Genesis 1:3, the Hebrew yehi 'or, a jussive of \"to exist\"; the Septuagint's γενηθήτω φῶς, an imperative of γίγνομαι, with 1:9's gathering of the waters; the Vetus Latina's lux sit; the Vulgate's fiat lux, a present passive subjunctive of facio; and Tyndale's \"Let there be light\".", ["F11", "F21", "F12", "F19", "F13", "F20", "F14", "F15", "F16", "F17", "F33"]),
 (1, "Fiat lux is a motto of many educational institutions.", ["F18"]),
 (2, "The treatise survives in Parisinus graecus 2036, whose table of contents reads \"by Dionysius or Longinus\", and from the Genesis reference its author has been assumed a Hellenized Jew or familiar with Jewish culture.", ["F2", "F3", "F7"]),
 (3, "Robortello printed it in 1554 and Boileau translated it in 1674; Boileau's preface held the fiat truly sublime against a scholar who denied it in a book demonstrating the Christian religion, and Huet, author of the Demonstratio evangelica (1679), discussed the sublime with Boileau.", ["F22", "F23", "F24", "F25", "F26", "F27"]),
 (4, "Fiat is also an Italian automobile maker, whose tractor company is now New Holland Agriculture; Genesis is Hyundai Motor Group's luxury brand; fiat money is currency issued by government; Fiat Lux is a new religious movement.", ["F28", "F29", "F31", "F30", "F32"]),
 (4, "At the bare words the disclosed sources are a dealer's review page, a dealer's site and a thread on a dealership's closure.", ["F34", "F35", "F36"]),
]

P = {
 "lede": ("(On the Sublime 9.9) is the treatise's quotation of Genesis 1:3 and 1:9, \"Let there be light, and there was. Let there be earth, and there was\", praised as the lawgiver's. The archive reads it as one of three peaks under one grammar, Genesis's command without executor beside Ajax's silence and Sappho's act without doer (#1484).",
          ["F1", "F6", "F8", "F5", "D1484-01", "D1484-03", "D1484-17"]),
 "sections": [
  ("📜", "The passage and the verse", [
    ("Text:", "γενέσθω φῶς, καὶ ἐγένετο· γενέσθω γῆ, καὶ ἐγένετο, between Homer's gods and Ajax's prayer.", ["F8", "F9", "F10", "F4", "D1484-02", "D1458-07"]),
    ("Verse:", "Hebrew yehi 'or; Septuagint Γενηθήτω φῶς; Vetus Latina lux sit; Vulgate fiat lux.", ["F11", "F21", "F12", "F19", "F13", "F20", "F14", "F15", "F16", "F17", "F18", "F33"]),
    ("Source:", "one manuscript; the route unresolved; the wording suggests mediation.", ["F2", "F3", "F7", "D1484-07", "D1484-08", "D1458-03", "D1458-04", "D1458-05"]),
    ("Reception:", "Robortello 1554; Boileau 1674, the fiat truly sublime; Huet.", ["F22", "F23", "F24", "F25", "F26", "F27"]),
  ]),
  ("🪶", "One grammar", [
    ("Executor:", "γενέσθω, a command to no addressed executor.", ["D1484-03", "D1484-05", "D1484-06", "D1486-01", "D1484-09"]),
    ("Formula:", "Moses cited with γράψας… φησί; Sappho without.", ["D1484-04", "D1458-01", "D1458-02"]),
    ("Circuit:", "John 1:14's ἐγένετο the fiat's verb (outer ring).", ["D1484-12", "D1785-01", "D1484-18"]),
    ("Operative word:", "the verse as performance and as the grammar of operators.", ["D861-01", "D1255-01", "D1798-01"]),
  ]),
  ("⚖️", "Grades", [
    ("Hard centre:", "the juxtaposition; transmission claimed at the junction.", ["D1484-10", "D1484-13", "D1484-14", "D1458-06"]),
    ("Limits:", "the pathway conjectural; intention a reading; falsifiers stated.", ["D1484-11", "D1484-15", "D1484-16", "D1757-01"]),
  ]),
  ("🔎", "Other senses and the address", [
    ("Also:", "Fiat the car maker; Genesis, Hyundai's brand; fiat money; Fiat Lux.", ["F28", "F29", "F30", "F31", "F32"]),
    ("At \"Genesis fiat\":", "a closed dealership; the verse absent; the capture fixed to one region.", ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-1-04", "CAP-1-05", "F34", "F35", "F36"]),
    ("Elsewhere:", "in its place at \"Longinus 9–10\"; at grain under the archive's title.", ["CAP-2-01", "CAP-2-02", "CAP-3-01", "CAP-4-01", "CAP-5-01", "D1611-01"]),
  ]),
 ],
 "open": [
  ("Does the 9–10 adjacency carry the claimed grammar?", ["D1484-05", "D1484-15", "D1484-16", "D1757-01"], "interpretation; falsifier stated",
   "#1484's own test: the three peaks recounted against the TEI, and τολματόν read for an admissible nominative agent"),
  ("By what route did the treatise receive Genesis?", ["D1484-11", "D1458-04", "D1458-05", "F7"], "conjectural (the paper's own grade); unresolved in the scholarship",
   "a source that documents the treatise's biblical intermediary (Caecilius, Philo or another)"),
  ("What does the bare address compose when the page's location is not fixed to one region?", ["CAP-1-03", "CAP-1-04"], "documented (the registry's finding)",
   "a run of 'Genesis fiat' whose composition is not set by the reader's location, seated in the Capture Registry"),
 ],
}

P_B = {
 "lede": ("(On the Sublime 9.9) is the first-century treatise's quotation of the lawgiver of the Jews: \"Let there be light, and there was. Let there be earth, and there was\", from Genesis 1:3, yehi 'or, in Latin fiat lux.",
          ["F1", "F6", "F8", "F11", "F15"]),
 "sections": [
  ("📜", "The passage", [
    ("Text:", "between Homer's gods and Ajax's prayer; unusual for its century.", ["F4", "F5", "F9", "F10", "F2", "F3", "F7"]),
    ("Verse:", "Hebrew, Septuagint, Vetus Latina, Vulgate, Tyndale.", ["F21", "F12", "F19", "F13", "F20", "F14", "F16", "F17", "F18", "F33"]),
    ("Reception:", "Robortello 1554; Boileau 1674; Huet.", ["F22", "F23", "F24", "F25", "F26", "F27"]),
  ]),
  ("🔎", "Other senses", [
    ("Also:", "Fiat; Genesis (Hyundai); fiat money; Fiat Lux; the dealerships at the address.", ["F28", "F29", "F30", "F31", "F32", "F34", "F35", "F36"]),
  ]),
 ],
 "open": [
  ("How did the author know Genesis?", ["F7"], "interpretation (the field's assumption)", "a source the field ledger does not hold"),
 ],
}

# translation (equal case): every field claim in exactly one row. (lineage, field claims, archive claims, translation, status)
TRANSLATION = [
 ("the passage", ["F1", "F4", "F5", "F6", "F8", "F9", "F10"], ["D1484-02", "D1458-07", "D1484-01"],
  "untranslated: composed as received beside the archive's reading of the passage (the only Genesis in pagan criticism; the lawgiver praised as a writer)", "untranslated"),
 ("the verse", ["F11", "F12", "F13", "F14", "F15", "F16", "F17", "F18", "F19", "F20", "F21", "F33"], ["D861-01", "D1255-01", "D1798-01"],
  "untranslated: composed as received; the archive's readings of the verse as operative word stand beside it", "untranslated"),
 ("authorship and the route of the citation", ["F2", "F3", "F7"], ["D1484-07", "D1484-08", "D1458-03", "D1458-04", "D1458-05"],
  "untranslated: composed as received; the archive's account records the scholarship and leaves the attribution and the route open", "untranslated"),
 ("reception", ["F22", "F23", "F24", "F25", "F26", "F27"], [],
  "untranslated: composed as received; the archive's defining papers carry no claim on the passage's early-modern reception", "untranslated"),
 ("other objects of the name", ["F28", "F29", "F30", "F31", "F32"], [],
  "untranslated: homonyms of the two words, received as the reference works give them; distinct objects (ρ_homonym = disambiguates)", "untranslated"),
 ("the composition at its address", ["F34", "F35", "F36"], ["CAP-1-01", "CAP-1-05"],
  "untranslated: T's cards, the homonym's sources, composed as received beside the registry's record of the substitution", "untranslated"),
]

FALSIFIERS = {
 "D1484-01": ["D1484-16", "D1757-01"], "D1484-03": ["D1484-16"], "D1484-05": ["D1484-16", "D1757-01"], "D1484-06": ["D1484-16"],
 "D1484-17": ["D1484-16"], "D1458-01": ["D1484-16"],
}

KERNEL_T_NOTES = "in B_D, not composed by T"
