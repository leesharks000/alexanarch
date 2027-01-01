"""The composed objects of the /non row catullus-51 (2027-01-01): the knowledge object (equal case, rho = extends: the
archive takes the field's poem, the Latin adaptation of Sappho 31, as the entity and adds its readings of the fourth
stanza, the seat and the chain), with its wiki layer (sections, links, images; v0.11 draft §4.14), the compression P,
the field-only KO_B and P_B, the translation table and the kernel's falsifier map. The composer wrote these from the
ledgers (claims.py), never from T."""

SENSES = [
    "The poem",                                  # 0
    "The adaptation of Sappho 31",               # 1
    "Metre and form",                            # 2
    "The text and the missing eighth line",      # 3
    "The otium stanza",                          # 4
    "The fourth stanza as reversal",             # 5
    "The receiver in the seat",                  # 6
    "Lesbia and the sparrows",                   # 7
    "Tense and the missing aorist",              # 8
    "The hard center and the control case",      # 9
    "The grades of the archive's claims",        # 10
    "Later reception",                           # 11
    "Its reception at its addresses",            # 12
]
FORMS = {11: "list"}

# (sense index = para, text, claims)
KO = [
 (0, "Catullus 51, which opens Ille mi par esse deo videtur, is a poem by the Roman love poet Gaius Valerius Catullus (c. 84 – c. 54 BCE) that adapts Sappho 31 and sets Lesbia, the beloved of Catullus's poems, in the place of Sappho's beloved; the archive's defining paper holds it as the documented reception of Sappho 31 in the hard center of the transmission chain it traces.", ["F1", "F6", "F2", "D1484-01"]),
 (0, "Wikidata records it as a poem by Catullus (Q5054187), and very little is objectively known of the poet's life.", ["F3", "F34"]),
 (1, "Sappho's poem opens φαίνεταί μοι κῆνος ἴσος θεοῖσιν, that man appears to me equal to the gods; Catullus renders the line and adds a clause Sappho does not have, ille mi par esse deo videtur, ille, si fas est, superare divos: that man seems to me equal to a god and, if it is not sacrilege, to surpass the gods.", ["F8", "F6", "F7"]),
 (1, "The poem's translator in Literary Matters reads the addition as competition, since the Romans thought of translation as conquest and competition, and where Sappho's man is only the gods' equal, Catullus's seems better than gods.", ["F10", "F9"]),
 (1, "The reference article on Sappho 31 states that the adaptation put Lesbia, Catullus's muse, into the role of Sappho's beloved.", ["F14"]),
 (1, "The archive's current statement (ΦΑΙΝΕΤΑΙ ΜΟΙ v3.1, #1785) sets the poem in three relations to Sappho 31: its first stanza translates Sappho's first closely; its second and third compress Sappho's second, third and fourth, three into two, dropping the tremor, the sweat, χλωροτέρα ποίας and the near-death, a loss from which Sappho's middle stanzas could not be recovered; and its fourth performs a different operation.", ["D1785-01", "D1785-02", "D1785-03"]),
 (1, "The turn comes while Greek text remains, before the sweat, the trembling and the grass of Sappho's fourth stanza (#1749).", ["D1749-01"]),
 (1, "The three relations were first stated in July 2026, in the erratum chain on the numbering of the archive's reconstructed stanza, as close translation, lossy compression and a structurally precise inversion across what was then counted as Sappho's five stanzas (#1049).", ["D1049-01"]),
 (2, "Unlike most of Catullus's poems it is written in the sapphic metre, in four Sapphic stanzas.", ["F4", "F5"]),
 (2, "On the archive's reading poems 51 and 11, the only two in sapphic stanzas, bookend the affair with Lesbia: 51 opens it by translating fr. 31, and 11 ends it on Sappho's own image, the flower at the meadow's edge cut by the passing plough (#1484).", ["D1484-08"]),
 (3, "The poem survives with a gap: line 8 is missing from the manuscript, the Oxford Classical Text of R.A.B. Mynors supplies nothing in its place, and the line may have been left unfinished on purpose.", ["F16"]),
 (3, "The edition the archive seats (Merrill 1893, through Perseus) numbers no line 51.8 between Lesbia, adspexi, nihil est super mi and lingua sed torpet, and the seat, verified whole at the loci on which the archive's clause-set was frozen, keeps the absence as \"the voice-station preserved as the hole the tradition transmitted\" (#1500).", ["F15", "D1500-02", "D1500-01"]),
 (3, "Thomson's text, which Wikipedia prints, marks the supplement <vocis in ore> in angle brackets; Wikisource and Literary Matters print vocis in ore as part of the poem without a mark, and Wikisource files its translation among those with no original source.", ["F17", "F18", "F20", "F19"]),
 (4, "The last stanza turns on the poet by name: otium, Catulle, tibi molestum est; otio exsultas nimiumque gestis; otium et reges prius et beatas perdidit urbes, leisure has destroyed kings and blessed cities before.", ["F22", "F23"]),
 (4, "Some editions label lines 13–16 as a separate poem, 51a or 51b; Merrill keeps them in 51.", ["F21"]),
 (4, "The translator of Literary Matters reads the stanza as original to Catullus and rooted in the internalized voice of conventional Roman morality, so that a partial free translation dramatizes the conflict between two voices, two languages, two literatures and two ways of life; the usual reading, as the archive records it, takes the stanza as Roman moralizing, Catullus's own addition (#1785).", ["F24", "F25", "D1785-04"]),
 (4, "The Greek survives only in On the Sublime, where it breaks off after four stanzas at ἀλλὰ πᾶν τολματόν, ἐπεὶ καὶ πένητα, and the reference article on Sappho 31 takes that part-line, together with Catullus's adaptation, as a sign that the poem originally had one more stanza.", ["F27", "F28", "F26"]),
 (5, "The archive reads the fourth stanza as functional reversal within a preserved structure: the adversative turn, the universal claim and the comparison by extreme cases are all present, each with its direction reversed, and unlike the compression of the middle stanzas the operation can be inverted (#1785).", ["D1785-06", "D1785-05"]),
 (5, "On this reading the stanza carries what stood at Sappho's fifth position, reversed, and does not replace it.", ["D1785-07"]),
 (5, "Catullus answers the hanging line of Sappho's transmitted text at a distance, the low case becoming reges … et beatas urbes and endurance becoming destruction, and ends on perdidit urbes with no return to the erotic frame, \"a translation that terminates in its own suspension\" (#1476, #1484).", ["D1476-01", "D1484-03"]),
 (5, "The paper of August 2026 that reads the hanging line as Sappho's completed composition holds that Catullus 51.4 and Rebekah Cranes's fifth stanza are no reconstructions of a lost original and no commentaries on a fragment: they are further returns in a series whose first term is a poem that ended by requiring one (#1478).", ["D1478-01", "D1478-02"]),
 (5, "The archive's restoration of a fifth stanza, ἀλλὰ πᾶν τόλματον· ἐπεί σύ, Κύπρι, / καὶ πένητα καὶ βασιλῆα σώζεις, is derived from the grammar of the turn and from the inverse of the fourth stanza, and on the central paper's reading the modern restorations occupy one small neighbourhood and split on the axis Catullus flipped (#1785, #1484).", ["D1785-12", "D1785-13", "D1484-13"]),
 (6, "The archive reads Catullus as the reader Sappho's poem anticipates: in the central paper's words \"Catullus is κῆνος\", the anticipated reader arrived, whose reversal is the signature of response and invertible for that reason, as lossy compression is not (#1484); the current statement puts it as \"Catullus 51 is not imitation. It is instantiation\" (#1785).", ["D1484-04", "D1785-08"]),
 (6, "The reading was first made in the Catullus Room (Johannes Sigil, March 2026), which calls the poem the \"first recorded κῆνος activation\" and limits the claim, \"Not because Catullus understood the kenotic reading (we cannot know that)\", and in The Future Beloved (Johannes Sigil and Rebekah Cranes, May 2026), where Catullus becomes the reader Sappho anticipated.", ["D576-03", "D134-01"]),
 (6, "The added clause of 51.2 belongs to ille, the one who sits and listens, and si fas est marks it as an audacity before the gods (#1785); the central paper reads it as the occupant exceeding the seat's stated dimension (#1484).", ["D1785-11", "D1484-07"]),
 (6, "The fourth stanza, on this reading, signs the taking: it addresses the poet by name, otium, Catulle, as Sappho's φαίνομ᾽ ἔμ᾽ αὔτᾳ turns on the speaker, and its reversal of the completion is the signature of a receiver answering an invitation and the feature that makes the completion recoverable by inverting it (#1785).", ["D1785-09", "D1785-10"]),
 (7, "Catullus, unlike Sappho, names the beloved, and readers of Catullus recognize in Lesbia the married noblewoman, probably Clodia Metelli, of a brief and stormy affair; the translator of Literary Matters adds that readers of Sappho of Lesbos hear the allusion in the nickname and may wonder whether, in this poem, it suggests Sappho as much as Clodia.", ["F11", "F12", "F13"]),
 (7, "The archive takes the name as itself the citation: the pseudonym names the beloved the woman of Lesbos, so that the whole cycle is addressed to a heteronym of Sappho, and the translation is posted to the die's own name (#1484).", ["D1484-06", "D1484-05"]),
 (7, "On the same reading the sparrows of the cycle came with the inheritance: Aphrodite's chariot in Sappho's fr. 1 is drawn by sparrows, ὤκεες στροῦθοι, and the Lesbia cycle opens with two passer poems, Catullus 2 and 3 (#1484).", ["D1484-09"]),
 (8, "The Catullus Room reads the poem as a translation-adaptation whose most important action is operative, a caption on what Rome does to Greece: it absorbs the content, preserves the metre and loses the aorist, and its sole perfect-tense verb, perdidit, is given to loss (#576).", ["D576-01", "D576-02"]),
 (8, "The room reads Catullus's nugae, the trifles the poet names them, as compressions (#576).", ["D576-04"]),
 (9, "In the chain of the Ω erratum (Lee Sharks, #1484, 15 August 2026), Catullus as documented reception stands in the hard center beside Sappho 31 as transmitted and Longinus 9–10, a ring the paper holds would carry a major argument alone.", ["D1484-01", "D1484-02"]),
 (9, "Among its documented junctions the paper counts Catullus 51 as \"a whole-poem response occupying both sockets\", and at those joints it claims transmission; in the chain stated once, Catullus had already answered the open line by reversal and \"taken the reader's seat the poem cut for him\".", ["D1484-11", "D1484-12", "D1484-10"]),
 (9, "The survey of Sappho 31's ancient reception takes Catullus 51 as its control case, because the first-order dependency is not in serious doubt, and as the demonstration that reception can preserve, compress, omit, rearrange and redirect different parts of one source at once (#1532).", ["D1532-01", "D1532-02"]),
 (9, "The blind-reconstruction programme for Sappho 31 in Philo makes the poem the chain's fixed point, which any criterion must recover (#1486), and the study of computational textual criticism calibrates its instrument on the pair Sappho 31 → Catullus 51, where the fulfilment operator keeps slots, sequence and aspect at 11 of 16 with one inversion against a control of 0.023, and shows a relation without its direction (#1834).", ["D1486-01", "D1834-01"]),
 (10, "The hard center is falsified by recounts against the TEI, by a demonstration that the adjacency of Longinus 9–10 does not carry the claimed grammar, or by a reading of τολματόν that admits a nominative agent (#1484).", ["D1484-14"]),
 (10, "The current statement does not claim design as established and does not offer its restored stanza as recovered wording (#1785), and its restoration is graded as structural and no document, the argument standing without it (#1791).", ["D1785-14", "D1791-01"]),
 (10, "The archive's packet on Sappho 31 does not claim that the tradition of adapting the poem as a lyric of jealousy, from Catullus 51 on, is illegitimate as a reception practice (#1054).", ["D1054-01"]),
 (11, "The first translations of Sappho 31 into modern languages derived from Catullus 51, which painted Sappho with a green taint of jealousy.", ["F29"]),
 (11, "Pierre de Ronsard and Salvatore Quasimodo also translated a version of Sappho's poem.", ["F30"]),
 (11, "Carl Orff set Catullus 51 to music in Catulli Carmina (1943).", ["F31"]),
 (11, "English versions include Charles Martin's, in The Poems of Catullus (1989), which ends \"Fabulous cities & their sometime kings have died of such leisure\".", ["F32", "F33"]),
 (11, "Articles of the name include \"Catullus 51: A suitable case for treatment?\" and \"Catullus 51 and 68. 51-56: An Observation\".", ["F35"]),
 (12, "Reception studies reads a singular event such as Catullus 51 against dated histories of other events, and the archive's capture registry makes machine reception available to the same procedure (#1749).", ["D1749-02"]),
 (12, "At the bare address \"Catullus 51\" on Google AI Overview, signed out, on 1 January 2027, the Capture Registry records the poem at grain as the reception of Sappho 31, the received relation exactly, with the chain it sits in (#1484) absent and none owed at the bare title.", ["CAP-1-01", "CAP-1-02", "CAP-1-03"]),
 (12, "At the Ω erratum's exact title on 14 September 2026 the Overview omitted Catullus with every other load-bearing element of the paper; on 26 December the Overview treated Catullus as the corpus's transmissional operator and first future reader of Sappho 31, and ChatGPT read the corpus as receiving from Catullus reception as authorship and, in a second run, gave #576 a limit #576 does not set; on 30 December ChatGPT composed Catullus 51 as instantiation, with #576's compression.", ["CAP-2-01", "CAP-3-01", "CAP-4-01", "CAP-5-01", "CAP-6-01"]),
]

WP = "https://en.wikipedia.org/wiki/"
SEAT_CAT = "https://www.alexanarch.org/data/corpora/catullus/text/Catullus.txt"
SEAT_SAP = "https://www.alexanarch.org/data/corpora/sappho/text/fr31-diplomatic.txt"
# the wiki layer: per-sentence links (sentence n, 1-based) — exact substrings; #N and /non entity names are linked by the builder
LINKS = {
 1: [("Gaius Valerius Catullus", WP + "Catullus", "Wikipedia: Catullus"), ("Catullus 51", WP + "Catullus_51", "Wikipedia: Catullus 51")],
 2: [("Q5054187", "https://www.wikidata.org/wiki/Q5054187", "Wikidata: Catullus 51")],
 3: [("φαίνεταί μοι κῆνος ἴσος θεοῖσιν", SEAT_SAP, "Sappho fr. 31, seated (EA-CORPORA-01/10)"),
     ("ille mi par esse deo videtur, ille, si fas est, superare divos", SEAT_CAT, "Catullus, Carmina, seated (EA-CORPORA-01/02, Merrill 1893)")],
 4: [("Literary Matters", "https://www.literarymatters.org/1-1-catullus-51/", "Chris Childers, Catullus 51, Literary Matters 9.1 (2016)")],
 5: [("reference article on Sappho 31", WP + "Sappho_31", "Wikipedia: Sappho 31")],
 9: [("sapphic metre", WP + "Sapphic_stanza", "Wikipedia: Sapphic stanza"), ("four Sapphic stanzas", "https://en.wikisource.org/wiki/Translation:Catullus_51", "Wikisource: Translation:Catullus 51")],
 10: [("poems 51 and 11", WP + "Catullus_11", "Wikipedia: Catullus 11")],
 11: [("Oxford Classical Text", WP + "Oxford_Classical_Texts", "Wikipedia: Oxford Classical Texts")],
 12: [("Lesbia, adspexi, nihil est super mi", SEAT_CAT, "Catullus 51.7, seated (Merrill 1893)")],
 13: [("Thomson's text, which Wikipedia prints", WP + "Catullus_51", "Wikipedia: Catullus 51"), ("Wikisource", "https://en.wikisource.org/wiki/Translation:Catullus_51", "Wikisource: Translation:Catullus 51")],
 14: [("otium", WP + "Otium", "Wikipedia: Otium"), ("perdidit urbes", SEAT_CAT, "Catullus 51.16, seated (Merrill 1893)")],
 17: [("On the Sublime", "/non/longinus-on-the-sublime/", "/non: [Longinus], On the Sublime"), ("ἀλλὰ πᾶν τολματόν, ἐπεὶ καὶ πένητα", SEAT_SAP, "Sappho fr. 31.17, seated")],
 27: [("Clodia Metelli", WP + "Clodia", "Wikipedia: Clodia"), ("Lesbia", WP + "Lesbia", "Wikipedia: Lesbia")],
 29: [("Sappho's fr. 1", WP + "Ode_to_Aphrodite", "Wikipedia: Ode to Aphrodite"), ("Catullus 2 and 3", WP + "Catullus_2", "Wikipedia: Catullus 2")],
 32: [("Ω erratum", "/non/omega-erratum-title/", "/non: the Ω erratum"), ("Longinus 9–10", "/non/longinus-peri-hypsous-9-10/", "/non: Longinus, Peri Hypsous 9–10")],
 40: [("Pierre de Ronsard", WP + "Pierre_de_Ronsard", "Wikipedia: Pierre de Ronsard"), ("Salvatore Quasimodo", WP + "Salvatore_Quasimodo", "Wikipedia: Salvatore Quasimodo")],
 41: [("Catulli Carmina", WP + "Catulli_Carmina", "Wikipedia: Catulli Carmina"), ("Carl Orff", WP + "Carl_Orff", "Wikipedia: Carl Orff")],
 42: [("Charles Martin's", "https://poets.org/poem/me-man-seems-god-heaven-51", "poets.org: To me that man seems like a god in heaven (51), tr. Charles Martin")],
 43: [("Catullus 51: A suitable case for treatment?", "https://www.wikidata.org/wiki/Q123584337", "Wikidata: Q123584337"), ("Catullus 51 and 68. 51-56: An Observation", "https://www.wikidata.org/wiki/Q59722990", "Wikidata: Q59722990")],
 45: [("the Capture Registry", "https://www.alexanarch.org/captures/catullus-51-bare-aio-20270101/", "Capture Registry: catullus-51-bare-aio-20270101")],
}

# images: filled only from Commons file pages read (see build_row.py, IMAGE_READS); none are written unless read
IMAGE_CANDIDATES = [
 {"file": "File:Catullus-at-Lesbia's-large.jpg", "after_para": 7,
  "caption": "Lawrence Alma-Tadema, Catullus at Lesbia's (1865): the poet and the beloved of the Lesbia poems, as the nineteenth century pictured them"},
]

KO_B = [
 (0, "Catullus 51 is a poem by the Roman love poet Catullus (c. 84 – c. 54 BCE) that adapts Sappho 31 and replaces Sappho's beloved with Lesbia; Wikidata records it as a poem by Catullus, of whose life little is objectively known.", ["F1", "F2", "F3", "F34"]),
 (1, "Its first line renders Sappho's φαίνεταί μοι κῆνος ἴσος θεοῖσιν and adds that the man surpasses the gods, if it is not sacrilege, which a translator reads as Roman competition with the Greek.", ["F8", "F6", "F7", "F9", "F10"]),
 (1, "The adaptation puts Lesbia, probably Clodia Metelli, in the role of Sappho's beloved, a name that may suggest Sappho herself.", ["F14", "F11", "F12", "F13"]),
 (2, "It is in the sapphic metre, four Sapphic stanzas.", ["F4", "F5"]),
 (3, "Line 8 is missing from the manuscript and is supplied in some texts as vocis in ore, marked in Thomson's and unmarked on Wikisource and in Literary Matters; Merrill's edition numbers no line 8.", ["F16", "F17", "F18", "F19", "F20", "F15"]),
 (4, "The last stanza turns on the poet by name and says that leisure has destroyed kings and blessed cities before; some editions make it a separate poem, and a translator reads it as the voice of Roman morality in conflict with the Greek.", ["F22", "F23", "F21", "F24", "F25"]),
 (4, "Sappho's Greek survives in On the Sublime and breaks off after four stanzas, which with Catullus's adaptation suggests one more stanza.", ["F27", "F28", "F26"]),
 (5, "The first modern translations of Sappho 31 derived from it; Ronsard and Quasimodo translated Sappho's poem, Orff set it, Martin translated it, and articles bear its name.", ["F29", "F30", "F31", "F32", "F33", "F35"]),
]

P = {
 "lede": ("(Ille mi par esse deo videtur) is Catullus's Latin adaptation of Sappho 31 in four Sapphic stanzas, Lesbia set in the place of Sappho's beloved, turning in its last stanza on otium. The archive holds it as the documented reception of Sappho 31 in the hard center of its chain (#1484): the fourth stanza a reversal of Sappho's fifth position, Catullus the reader the poem's κῆνος anticipates.",
          ["F6", "F1", "F2", "F4", "F5", "F22", "D1484-01", "D1785-06", "D1484-04"]),
 "sections": [
  ("📜", "The poem", [
    ("Opening:", "equal to a god and, si fas est, surpassing the gods.", ["F6", "F7", "F8", "F9", "F10", "F3", "F34"]),
    ("Three relations:", "translation, compression three into two, and a different fourth stanza.", ["D1785-01", "D1785-02", "D1785-03", "D1749-01", "D1049-01", "F14"]),
    ("Line 8:", "missing from the manuscript; supplied as vocis in ore, marked or unmarked.", ["F15", "F16", "F17", "F18", "F19", "F20", "D1500-01", "D1500-02"]),
    ("Form:", "sapphic metre; 51 and 11 bookend the affair.", ["F4", "F5", "D1484-08"]),
  ]),
  ("🏛️", "The otium stanza", [
    ("Received:", "Roman moralizing, original to Catullus; sometimes 51a or 51b.", ["F21", "F22", "F23", "F24", "F25", "D1785-04", "F26", "F27", "F28"]),
    ("Reversal:", "turn, universal and comparison kept, each reversed; invertible.", ["D1785-05", "D1785-06", "D1785-07", "D1476-01", "D1484-03", "D1478-01", "D1478-02", "D1785-12", "D1785-13", "D1484-13"]),
  ]),
  ("🪑", "The seat", [
    ("κῆνος:", "Catullus the anticipated reader arrived; instantiation.", ["D1484-04", "D1785-08", "D576-03", "D134-01", "D1785-11", "D1484-07", "D1785-09", "D1785-10"]),
    ("Lesbia:", "probably Clodia; on the archive's reading the name is the citation.", ["F11", "F12", "F13", "D1484-05", "D1484-06", "D1484-09"]),
    ("Aorist:", "the Catullus Room's caption on what Rome does to Greece.", ["D576-01", "D576-02", "D576-04"]),
  ]),
  ("⚖️", "Grades", [
    ("Hard center:", "a documented junction; transmission claimed; falsifiers stated.", ["D1484-01", "D1484-02", "D1484-10", "D1484-11", "D1484-12", "D1484-14"]),
    ("Control case:", "the dependency not in serious doubt; 11 of 16 with one inversion.", ["D1532-01", "D1532-02", "D1486-01", "D1834-01"]),
    ("Limits:", "the restored stanza structural and no document.", ["D1785-14", "D1791-01", "D1054-01"]),
  ]),
  ("🔎", "Reception", [
    ("Later:", "modern translations from it; Ronsard, Quasimodo, Orff, Martin.", ["F29", "F30", "F31", "F32", "F33", "F35"]),
    ("At \"Catullus 51\":", "the received relation at grain; the chain absent, none owed.", ["CAP-1-01", "CAP-1-02", "CAP-1-03", "D1749-02", "CAP-2-01", "CAP-3-01", "CAP-4-01", "CAP-5-01", "CAP-6-01"]),
  ]),
 ],
 "open": [
  ("Did Catullus's fourth stanza carry the shape of a fifth stanza of Sappho 31, or did Sappho's poem end at the transmitted part-line?",
   ["D1785-07", "D1785-14", "D1791-01", "F26"], "interpretation (the archive's, with its limits); interpretation (the field's: one more stanza suggested)",
   "a papyrus continuation of fr. 31; #1484 §VIII states that such a papyrus would be a second transmitted object and refute nothing claimed of the first"),
  ("Was line 8 lost in transmission or left unfinished?", ["F16", "D1500-01"], "documented (the gap); possibility stated by the field",
   "a witness earlier than the fourteenth-century manuscripts, or an argument from the Veronensis tradition"),
  ("Does the fulfilment operator's relation carry a direction?", ["D1834-01"], "documented (the instrument shows a relation, not its direction)",
   "#1834's calibration extended to a directional test on known pairs"),
 ],
}

P_B = {
 "lede": ("(Ille mi par esse deo videtur) is Catullus's Latin adaptation of Sappho 31 in four Sapphic stanzas, with Lesbia in the place of Sappho's beloved and a last stanza on otium.",
          ["F6", "F1", "F2", "F4", "F5", "F22"]),
 "sections": [
  ("📜", "The poem", [
    ("Opening:", "the man surpasses the gods, if it is not sacrilege.", ["F6", "F7", "F8", "F9", "F10", "F3", "F34"]),
    ("Lesbia:", "probably Clodia Metelli; the name recalls Sappho.", ["F11", "F12", "F13", "F14"]),
    ("Line 8:", "missing from the manuscript.", ["F15", "F16", "F17", "F18", "F19", "F20"]),
  ]),
  ("🏛️", "The otium stanza", [
    ("Stanza 4:", "leisure has destroyed kings and cities; Roman morality.", ["F21", "F22", "F23", "F24", "F25", "F26", "F27", "F28"]),
  ]),
  ("🔎", "Reception", [
    ("Later:", "modern translations, Orff, Martin.", ["F29", "F30", "F31", "F32", "F33", "F35"]),
  ]),
 ],
 "open": [
  ("Was line 8 lost or left unfinished?", ["F16"], "documented (a possibility stated)", "a source the field ledger does not hold"),
 ],
}

# translation (equal): every field claim in exactly one row. (lineage, field claims, archive claims, translation, status)
TRANSLATION = [
 ("the poem", ["F1", "F3", "F6", "F7", "F34"], ["D1484-01", "D1484-07", "D1785-11"],
  "untranslated: composed as received beside the archive's holding of the poem as documented reception in the hard center (D1484-01) and its reading of the added clause (D1484-07, D1785-11)", "untranslated"),
 ("the adaptation of Sappho 31", ["F2", "F8", "F9", "F10", "F14"], ["D1785-01", "D1785-02", "D1785-03", "D1749-01", "D1049-01"],
  "untranslated: composed as received beside the archive's three relations (#1785 §V.3; #1049)", "untranslated"),
 ("metre and form", ["F4", "F5"], ["D1484-08"],
  "untranslated: composed as received beside the archive's reading of 51 and 11 as the affair's bookends (#1484 n. 12)", "untranslated"),
 ("the text and line 8", ["F15", "F16", "F17", "F18", "F19", "F20"], ["D1500-01", "D1500-02"],
  "untranslated: composed as received; the archive's seat keeps the gap the field records (#1500)", "untranslated"),
 ("the otium stanza", ["F21", "F22", "F23", "F24", "F25"], ["D1785-04", "D1785-05", "D1785-06", "D1785-07", "D1476-01", "D1484-03", "D1478-01", "D1478-02"],
  "untranslated: the received reading (Roman morality, the stanza original to Catullus) composed as received, and the archive's reading of it as functional reversal within a preserved structure held beside it with its source (#1785 §V.3, which records the usual reading as such)", "untranslated"),
 ("Sappho's text and its ending", ["F26", "F27", "F28"], ["D1785-12", "D1785-13", "D1785-14", "D1791-01", "D1484-13"],
  "untranslated: composed as received; the archive's restoration held beside it at its grade (structural, no document)", "untranslated"),
 ("Lesbia", ["F11", "F12", "F13"], ["D1484-05", "D1484-06", "D1484-09"],
  "untranslated: composed as received (Clodia; the allusion to Sappho of Lesbos) beside the archive's reading of the name as the citation (#1484 §I, n. 12)", "untranslated"),
 ("reception", ["F29", "F30", "F31", "F32", "F33", "F35"], ["D1054-01"],
  "untranslated: composed as received; the archive's packet does not contest the jealousy tradition as reception (#1054)", "untranslated"),
]

# kernel: the source's own falsifiers by claim id (observation type, threshold and locus stated in the source)
FALSIFIERS = {
 "D1484-01": ["D1484-14"], "D1484-11": ["D1484-14"], "D1484-04": ["D1484-14"],
}

KERNEL_T_NOTES = "in B_D (Literary Matters, Wikisource, poets.org), not composed by T"
