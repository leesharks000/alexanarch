"""The composed objects of the /non row longinus-peri-hypsous-9-10 (2027-01-01): the knowledge object (equal case,
rho = extends: one claim space, the field's chapters and the archive's reading of them ordered together), with its wiki
layer (sections, links, images; v0.11 draft §4.14), the compression P, the field-only KO_B and P_B, the translation
table and the kernel's falsifier map. The composer wrote these from the ledgers (claims.py), never from T."""

VIVA9 = "https://viva.pressbooks.pub/arieti-longinus-commentary/chapter/chapter-9-nobility-of-nature-homer/"
VIVA10 = "https://viva.pressbooks.pub/arieti-longinus-commentary/chapter/chapter-10-selection/"
WOTS = "https://en.wikipedia.org/wiki/On_the_Sublime"
WS31 = "https://en.wikipedia.org/wiki/Sappho_31"
SEATL = "https://www.alexanarch.org/data/corpora/longinus/text/DeSublimitate.txt"
SEATLXX = "https://www.alexanarch.org/data/corpora/lxx-swete/text/tlg001-%CE%93%CE%AD%CE%BD%CE%B5%CF%83%CE%B9%CF%82.txt"
SEATOD = "https://www.alexanarch.org/data/corpora/homer/text/tlg002-Odyssey.txt"
LM = "https://www.literarymatters.org/1-1-sappho-31/"
GUT = "https://www.gutenberg.org/ebooks/17957"
CAPU = "https://www.alexanarch.org/captures/"

SENSES = [
    "The locus",                                        # 0
    "The chapters in the treatise",                     # 1
    "The echo and the silence (9.2)",                   # 2
    "The gods and the lawgiver (9.5–9.9)",              # 3
    "The Genesis citation and its questions",           # 4
    "Ajax's prayer and the Odyssey (9.10–9.15)",        # 5
    "Selection and combination (10.1–10.3)",            # 6
    "The quotation of Sappho 31",                       # 7
    "The storm and the stamp (10.4–10.7)",              # 8
    "Three peaks, one grammar",                         # 9
    "The first filling",                                # 10
    "Grades and falsifiers",                            # 11
    "Text, manuscript and author",                      # 12
    "Other bearers of the name",                        # 13
    "Composition at its addresses",                     # 14
]
FORMS = {11: "list", 13: "list", 14: "list"}

# (para, text, claims, links[(span, href, title)])
KO = [
 (0, "Longinus, Peri Hypsous 9–10 are the ninth and tenth chapters of On the Sublime, the Greek treatise of the first century CE ascribed to Longinus, which open its demonstration with the first source of sublimity, nobility of nature, and the selecting and binding of details into a unity, a kind of body; in the archive's defining paper they are the only ancient document that holds the Lesbian lyric and the Mosaic fiat in one hand, three peaks under one grammar.",
  ["F53", "F1", "F2", "F31", "D1484-00"], [("On the Sublime", WOTS, "Wikipedia: On the Sublime")]),
 (0, "Chapter 9 gives the echo of greatness of mind and Ajax's silence (9.2), Homer's gods, the lawgiver of the Jews and the opening of Genesis (9.9), Ajax's prayer for light (9.10) and the Odyssey as a setting sun (9.13); chapter 10 gives Sappho's poem 31, quoted whole (10.1–3), the storm at sea, Aratus and Homer's ὑπὲκ θανάτοιο (10.4–6), and Archilochus and Demosthenes (10.7).",
  ["F8", "F16", "F28", "F29", "F34", "F47", "F49", "F51"], [("Sappho's poem 31", WS31, "Wikipedia: Sappho 31")]),
 (1, "The translator Havell's analysis sets both chapters under grandeur of thought, chapter 9 as the natural outcome of nobility of soul and chapter 10 as the choice of the most striking circumstances, with Sappho's ode as the example.",
  ["F4"], [("analysis", GUT, "Project Gutenberg #17957: Havell's translation")]),
 (1, "Arieti and Crossett read the opening word of chapter 10, \"the other of two\", against the division of chapter 8, where two sources arise from nature, a solid thrust of conception and intense emotion, and hold that chapter 9 treats the first and chapter 10 the second.",
  ["F3", "F59"], [("Arieti and Crossett", VIVA10, "Arieti and Crossett, ch. 10")]),
 (1, "The reference account gives the first and most important source as the power of forming great conceptions; Gibbon called the ninth chapter one of the finest monuments of antiquity.",
  ["F5", "F6"], []),
 (2, "The treatise defines the sublime at 9.2 as an echo: ὕψος μεγαλοφροσύνης ἀπήχημα. ὅθεν καὶ φωνῆς δίχα θαυμάζεταί ποτε ψιλὴ καθ’ ἑαυτὴν ἡ ἔννοια δι’ αὐτὸ τὸ μεγαλόφρον, ὡς ἡ τοῦ Αἴαντος ἐν Νεκυίᾳ σιωπὴ μέγα καὶ παντὸς ὑψηλότερον λόγου, \"sublimity is the resonance of greatness of mind\", so that a bare thought without a voice is wonderful, \"as the silence of Ajax in the Nekuia is great and more sublime than any speech\".",
  ["F7", "F8", "F10"], [("ὕψος μεγαλοφροσύνης ἀπήχημα", SEATL, "De Sublimitate, seated Greek (EA-CORPORA-01/06)")]),
 (2, "ἀπήχημα is usually translated \"echo\", and the silence is Odyssey 11.563, where Ajax answers Odysseus nothing and goes off among the shades: ὣς ἐφάμην, ὁ δέ μʼ οὐδὲν ἀμείβετο, βῆ δὲ μετʼ ἄλλας; a Homeric scholiast already ranked that silence above the speeches of the tragedians.",
  ["F9", "F11", "F12"], [("Odyssey 11.563", SEATOD, "Odyssey, seated Greek (EA-CORPORA-12/01)")]),
 (2, "Four of the sentence's operative words, ἀπήχημα, φωνῆς δίχα, Νεκυίᾳ and σιωπή, occur nowhere else in the treatise, and on the archive's census the treatise spends its rarest vocabulary at these junctions.",
  ["D1476-01", "D1484-24"], []),
 (2, "The archive reads the passage as meaning with no utterance, the supreme instance of sublimity a man asked to speak who does not speak, and notes that the definition arrives as the echo of a lost text of the author's own (γέγραφά που καὶ ἑτέρωθι); The Echo and the Stamp (#1458) draws from it that \"the sublime is what survives the removal of the voice. That is a definition of writing.\"",
  ["D1484-05", "D1484-06", "D1458-06"], []),
 (2, "The same papers hold that the definition stands one section before the quotation of Sappho, and that the choice of the poem after it is itself the argument: \"The selection is the argument.\"",
  ["D1785-01", "D1476-02"], []),
 (3, "Homer's Battle of the Gods, frightening as it is, is impious and unobservant of what is fitting unless taken as allegory (9.7).",
  ["F14"], []),
 (3, "In the same way, at 9.9, the lawgiver of the Jews, \"a man who did not just happen\", wrote at the very opening of the laws: ταύτῃ καὶ ὁ τῶν Ἰουδαίων θεσμοθέτης, οὐχ ὁ τυχὼν ἀνήρ, ἐπειδὴ τὴν τοῦ θείου δύναμιν κατὰ τὴν ἀξίαν ἐχώρησε κἀξέφηνεν, εὐθὺς ἐν τῇ εἰσβολῇ γράψας τῶν νόμων εἶπεν ὁ Θεός φησί· τί; γενέσθω φῶς, καὶ ἐγένετο· γενέσθω γῆ, καὶ ἐγένετο, \"God said\"—what?—\"Let there be light, and there was; let there be earth, and there was\".",
  ["F15", "F16"], [("lawgiver of the Jews", VIVA9, "Arieti and Crossett, ch. 9")]),
 (3, "A reference to Genesis is quite unusual for the first century, and the archive's paper calls it the only quotation of Genesis in all of pagan criticism, the lawgiver praised as a writer (γράψας, at the incipit) and the fiat reaching the treatise as an already inscribed opening, with a citation formula, γράψας… φησί, that the quotation of Sappho in the next chapter does not receive.",
  ["F17", "D1484-07", "D1484-09"], []),
 (3, "The Echo and the Stamp holds as demonstrable that the treatise receives the Genesis creative utterance as Greek literary language.",
  ["D1458-04"], []),
 (4, "A biblical citation by a Greek critic is almost unique, and the passage has been suspected as inauthentic; D. A. Russell's commentary, as Arieti and Crossett report it, puts the burden of proof on those who think it interpolated and reads it as a parenthesis that illustrates Homer by similarity, as Hesiod at 9.5 does by contrast.",
  ["F18", "F19"], []),
 (4, "The wording does not match the Septuagint, which reads καὶ εἶπεν ὁ θεός Γενηθήτω φῶς· καὶ ἐγένετο φῶς (Genesis 1:3): either the author quoted from memory or, if Jewish like Caecilius, made a translation of the author's own.",
  ["F20", "F21"], [("Γενηθήτω φῶς", SEATLXX, "Septuagint, Genesis, seated Greek (EA-CORPORA-01/05)")]),
 (4, "Philo's Life of Moses calls Moses \"the lawgiver of the Jews\" on its opening page, and the commentators hold it possible that the author read it; on their reading the treatise introduces an alien author to a pagan audience with a respect equal to Homer's, and William Smith heard reverence in the interposed question τί.",
  ["F22", "F23", "F24"], []),
 (4, "The reference account records that the author has been assumed a Hellenized Jew or familiar with Jewish culture, and that the treatise's figures draw on Caecilius of Calacte; the archive's paper records that the attribution scholarship has reached for Caecilius, whom the Suda records as Jewish in religion, and for Philo's Alexandria, and that Norden's study made the question canonical.",
  ["F25", "F26", "D1484-16"], []),
 (4, "On the archive's account the proximate source of the citation is unknown (the Greek biblical tradition, Caecilius, Philo or another mediator, the form of the citation suggesting mediation), the pathway from Philo through Caecilius to the author is left conjectural, and the framework hologram of the Historical Logos marks the join from Philo to Peri Hypsous as unsettled, declared so.",
  ["D1458-05", "D1484-19", "D1757-03"], []),
 (5, "At 9.10 Ajax, in the mist, prays Ζεῦ πάτερ, φησίν, ἀλλὰ σὺ ῥῦσαι ὑπ’ ἠέρος υἷας Ἀχαιῶν, ποίησον δ’ αἴθρην, δὸς δ’ ὀφθαλμοῖσιν ἰδέσθαι· ἐν δὲ φάει καὶ ὄλεσσον: the hero does not pray to live, a request too low for a hero, and asks for light; at 9.13 Homer in the Odyssey is a setting sun whose greatness remains apart from its intensity.",
  ["F27", "F28", "F29"], []),
 (5, "The Echo and the Stamp reads an unbroken arc from 9.6 to 10.3, the six-leaf lacuna falling earlier, at 9.4, built on one root, φῶς, φάει, φαίνεται, φαίνομαι, which runs at 6.41 per thousand words across chapters 9–10 against 2.91 in the treatise as a whole; Ajax stands at both ends, silent at 9.2 and asking at 9.10 to be visible while being destroyed.",
  ["D1458-01", "D1458-02", "D1458-03"], []),
 (6, "In chapter 10 sublimity comes from selecting what is just right \"and [2] of setting it together so as to make a unity, a kind of body\".",
  ["F31"], [("selecting what is just right", VIVA10, "Arieti and Crossett, ch. 10")]),
 (6, "Sappho is the example: δεινὴ καὶ ἐκλέξαι καὶ εἰς ἄλληλα συνδῆσαι, \"powerful at selecting the high points of these emotional experiences and their hypertensed moments\" and binding them to each other (10.1).",
  ["F32", "F33"], []),
 (6, "After the quotation the critic asks, οὐ θαυμάζεις, ὡς ὑπὸ τὸ αὐτὸ τὴν ψυχὴν τὸ σῶμα τὰς ἀκοὰς τὴν γλῶσσαν τὰς ὄψεις τὴν χρόαν, πάνθ’ ὡς ἀλλότρια διοιχόμενα ἐπιζητεῖ, and concludes that the taking of the high points and their gathering into one experience made the poem's excellence, \"the selection of the most striking of them and their combination into a single whole\" in Roberts's version; the word σύνοδος, \"intersection\", is apt for a poem that combines opposite sensations.",
  ["F35", "F36", "F37", "F38"], [("Roberts's version", LM, "Literary Matters: Sappho 31 (Childers), with the note on Longinus")]),
 (6, "The archive has read the passage since January 2026 as the treatment of the poem as technical achievement, the marshaling of symptoms into sublime effect, and its later papers hold that the treatise quotes the poem as the work of a maker, grades Sappho a maker, and leaves the pieces and their binding hers.",
  ["D283-01", "D1752-01", "D1785-05", "D1791-01"], []),
 (7, "Chapter 10 is the poem's only manuscript and one of only two extensive quotations of Sappho to survive; the seated Greek verifies the quotation whole at 10.2.",
  ["F39", "D1504-01"], []),
 (7, "The manuscript writes the quotation out as prose, as it does the other verse quotations; four stanzas are well preserved, then part of one more line, and the quotation ends τεθνάκην δ’ ὀλίγω ʼπιδεύην φαίνομαι. ἀλλὰ πᾶν τολματόν, ἐπεὶ καὶ πένητα, a last line whose text is corrupt and whose sense can only be approximate.",
  ["F40", "F43", "F34", "F41"], [("four stanzas are well preserved", WS31, "Wikipedia: Sappho 31")]),
 (7, "That break, with Catullus's adaptation, has suggested to scholars a further stanza, and the quotation leaves off one line into the fifth, which begins \"Still, all must be endured, since even a poor…\".",
  ["F42"], []),
 (7, "The reference accounts give the poem as quoted for the intensity of its emotion, the so-called Ode to Jealousy, and scholars have disputed the man of the first stanza and whether the symptoms are of eros or of envy; the archive's study of the jealousy reading holds that a poem can be an accomplished selection of symptoms and represent jealousy, neither cancelling the other.",
  ["F44", "F45", "F46", "D1752-02"], []),
 (7, "A survey of the poem's ancient reception (#1532) calls chapter 10 sui generis, at once a material preservation event, an interpretation of the fragment and a theory of what such writing does.",
  ["D1532-01"], []),
 (8, "Where Aratus, writing \"a plank wards off Hades\", made Homer's danger petty and smooth, Homer forced together prepositions that do not compound, ὑπὲκ θανάτοιο, \"torturing the verse into being similar to the emotion which befell the men\" and almost stamping the idiom of danger into the diction: καὶ μόνον οὐκ ἐνετύπωσε τῇ λέξει τοῦ κινδύνου τὸ ἰδίωμα ὑπὲκ θανάτοιο φέρονται (10.6).",
  ["F47", "F48", "F49"], []),
 (8, "The commentators gloss the verb's family as a grammatical pun: Homer made a private idiom into a public form; and Archilochus and Demosthenes, at 10.7, purify the best pieces and set them one on another with nothing bombastic, frigid or pedantic between.",
  ["F50", "F51"], []),
 (8, "The same commentators observe that the critic's prose repeatedly imitates what it describes, the sentence at 9.6 splitting as the cosmos does and the close of chapter 10 doing what it discusses.",
  ["F30", "F52"], []),
 (8, "The archive's papers find one preposition carried across three materials in the chapter, Sappho binding εἰς ἄλληλα (10.1), the critic gathering εἰς ταὐτό (10.3) and Homer forcing εἰς ἀλλήλας (10.6); they note that the stamping verb at 10.6 precedes the naming noun ἀποτύπωσις at 13.4 by three chapters, and conclude that the treatise performs the operation and names it afterward: \"The doctrine is downstream of the act.\"",
  ["D1476-03", "D1484-13", "D1476-04", "D1484-14"], []),
 (9, "The archive's defining paper, the Ω erratum (Lee Sharks, #1484, 15 August 2026), holds that Peri Hypsous reaches its own summit three times in two chapters and that the three summits are one grammatical object: at 9.2 meaning without voice, at 9.9 a command without an executor, γενέσθω a third-person imperative addressed to no one, and at 10.1–3 an act with no doer, the quotation ending at a verbal adjective that cannot take an agent and followed, without formula, by the filling.",
  ["D1484-04", "D1484-08", "D1484-10"], [("the Ω erratum", "https://www.alexanarch.org/s/records/1484/", "#1484, the Ω erratum (v1.1)")]),
 (9, "\"The treatise's three peaks are a single grammatical family — the withheld-agent construction — and the withholding is what its author calls ὕψος\": speech becoming being at 9.9 and being becoming text at 10.1–3 are, on this reading, the two directions of one circuit in adjacent chapters.",
  ["D1484-11", "D1484-12"], []),
 (9, "The paper calls Longinus \"the key. Not a link\", the one place the chain it traces from Sappho 31 to the Apocalypse is visible as one chain; what it grades as hard is the juxtaposition itself, one treatise with Sappho at chapter 10 and the fiat at 9.9 in the same critic's hand, a documented junction of two parallel supreme instances.",
  ["D1484-01", "D1484-18", "D1484-21"], []),
 (9, "With John 1:14 read as the circuit's reverse current, the Word become flesh against the poem's flesh become word, the treatise that quotes the source texts of both currents is the key that shows them one machine; the later article ΦΑΙΝΕΤΑΙ ΜΟΙ restates the circuit with Longinus 9–10 as \"the witness that holds both currents\", and the framework hologram carries the join as the bridge from Sappho 31 to Peri Hypsous in its hard center.",
  ["D1484-20", "D1785-02", "D1757-01"], []),
 (9, "An earlier paper of the Historical Logos had already called the poem's preservation through quotation \"Logotically significant\".",
  ["D626-01"], []),
 (10, "The Socket and the Stamp (#1478) reads 10.2–3 as the first filling of the poem's open last position: the critic names a silence as the highest sublimity at 9.2, quotes a poem that ends in one at 10.2, fills its socket in the critic's own dialect at 10.3, demonstrates the joining operation on Homer's word at 10.6 and names the mechanism at 13.2 and 13.4.",
  ["D1478-01", "D1478-02"], []),
 (10, "On that reading the words ἐπεὶ καὶ πένητα fill the withheld agent at its lowest case, a poor man, the object of the critic's own θαυμάζεις, and the sentence turns to a second person it does not name; the archive carries the attribution of the words to Longinus as the author's conjecture, and The Future Reader (#1862) lists 10.2–3 among its sockets as a filling, argued.",
  ["D1785-03", "D1785-04", "D1862-01"], []),
 (11, "The paper places Longinus 9–10 in its hard center, where Ajax, Genesis and Sappho stand adjacent under one grammar, a ring it holds would carry a major argument alone.",
  ["D1484-02", "D1484-03"], []),
 (11, "The three-peaks grammar is a claim about forms on the page, verifiable against the TEI; the family resemblance as the treatise's intention is graded a reading.",
  ["D1484-22"], []),
 (11, "The hard center falls to recounts against the TEI, to a demonstration that the 9–10 adjacency does not carry the claimed grammar, or to a reading of τολματόν that admits a nominative agent; the framework's bridge breaks if Longinus 9–10 is shown not to hold Sappho 31 and the Genesis fiat under one grammar.",
  ["D1484-23", "D1757-02"], []),
 (11, "The paper does not adjudicate the attribution of the treatise.",
  ["D1484-17"], []),
 (11, "The archive's papers do not claim that the five sources misstate what the treatise says it is doing, that Longinus consciously theorized what the chapters perform, or any authorial intention.",
  ["D1458-07", "D1476-05", "D1478-03"], []),
 (12, "The treatise is a Roman-era Greek work of literary criticism of the first century CE, about a third of it lost, whose author is unknown and conventionally called Longinus; chapter 9 itself breaks at a lacuna of six leaves, about twelve per cent of the work, before 9.4.",
  ["F53", "F57", "F55", "F13"], [("a Roman-era Greek work of literary criticism", WOTS, "Wikipedia: On the Sublime")]),
 (12, "Its only known manuscript, Parisinus Graecus 2036 of the tenth century, heads the work \"by Dionysius Longinus\" (Διονυσίου Λογγίνου) and lists it in the table of contents \"by Dionysius or Longinus\" (Διονυσίου ἢ Λογγίνου), a disjunction the archive's paper reads as an open author-slot.",
  ["F54", "D1484-15"], []),
 (12, "The chapters are read in English in Arieti and Crossett's open translation and commentary, among others.",
  ["F59"], []),
 (13, "Cassius Longinus, the third-century rhetorician to whom the work was long attributed, is a dubious candidate because the treatise cites nothing later than the first century.",
  ["F56"], []),
 (13, "Wikipedia's \"Longinus (literature)\" is a redirect to the treatise.",
  ["F58"], []),
 (13, "At the address \"Longinus 9–10\" the ordinary search results are Persona 2's bosses \"Longinus 8, 9 & 10\", Beyblade tops, Gaius Cassius Longinus and the Spear of Longinus, with one result, the chapter 10 page of the open translation, the treatise.",
  ["CAP-1-05"], [("Longinus 9–10", CAPU + "longinus-peri-hypsous-9-10-bare-aio-20270101/", "the capture record")]),
 (14, "Google's AI Overview, asked \"Longinus 9–10\" signed out on 1 January 2027, gives the chapters at grain, Genesis and Sappho in their places, and lays the two quotations side by side as separate illustrations; the Capture Registry records the grammar that joins them, the reading of Longinus as key, and the archive absent: \"#1484's reading is that the join is the point.\"",
  ["CAP-1-01", "CAP-1-03", "CAP-1-04", "CAP-1-02"], []),
 (14, "The same day, at the archive's own short title \"the Ω erratum\", the Overview composed the reading at grain, Longinus as the only ancient writer to hold the lyric and the fiat together under one grammar of action without a present executor, with no chip and no archive result on the page.",
  ["CAP-3-01", "CAP-3-02"], [("the Ω erratum", CAPU + "omega-erratum-title-bare-aio-20270101/", "the capture record")]),
 (14, "At the paper's exact title on 14 September 2026 the Overview credited Longinus with binding symptoms into a unified whole, which the registry codes as the reading #1484 corrects, and carried none of the five hard-center elements.",
  ["CAP-2-01", "CAP-2-02"], []),
 (14, "At \"longinus on the sublime\" on 17 November 2026 the composition named Sappho only in a list; ChatGPT, asked on 3 October 2026 for Longinus on alexanarch.org, did not reach #1476, #1478 or #1484; and asked on 12 October for the arguments of #1476, it first set the paper against the conventional account of textual loss and then corrected itself in the same sitting.",
  ["CAP-4-01", "CAP-5-01", "CAP-6-01", "CAP-6-02"], []),
]

IMAGES = [
 {"src": "https://upload.wikimedia.org/wikipedia/commons/a/a7/Odysseus_Ajax_Louvre_F340.jpg",
  "page": "https://commons.wikimedia.org/wiki/File:Odysseus_Ajax_Louvre_F340.jpg",
  "title": "Dispute between Ajax and Odysseus for Achilles' armour, Attic black-figure oinochoe, c. 520 BCE (Louvre F 340)",
  "author": "Taleides Painter; photograph by Jastrow (2006)",
  "license": "Public domain (released by the photographer)",
  "license_url": "https://commons.wikimedia.org/wiki/File:Odysseus_Ajax_Louvre_F340.jpg#Licensing",
  "caption": "Ajax and Odysseus dispute the arms of Achilles (Attic oinochoe, c. 520 BCE). The quarrel is the grievance behind Ajax's silence in the Nekyia (Odyssey 11.543–564), which 9.2 calls greater than any speech.",
  "after_para": 2},
]

KO_B = [
 (0, "On the Sublime, a Roman-era Greek work of literary criticism of the first century CE by an unknown author conventionally called Longinus, survives in one manuscript, Parisinus Graecus 2036, headed \"Dionysius Longinus\" and listed \"Dionysius or Longinus\"; about a third is lost, and chapter 9 breaks at a lacuna of six leaves.", ["F53", "F55", "F54", "F57", "F13", "F58", "F56"]),
 (0, "Chapter 9 opens the demonstration with the first source, nobility of nature; Havell sets chapters 9 and 10 under grandeur of thought, Arieti and Crossett read chapter 10 as the second natural source, and the first source is the power of forming great conceptions.", ["F1", "F2", "F3", "F4", "F5", "F59", "F6"]),
 (1, "At 9.2 sublimity is the echo of greatness of mind, and Ajax's silence in the Nekyia (Odyssey 11.563), ranked by a scholiast above the tragedians' speeches, is greater than any speech.", ["F7", "F8", "F9", "F10", "F11", "F12"]),
 (1, "Homer's Battle of the Gods is impious unless allegorized, and at 9.9 the lawgiver of the Jews writes \"Let there be light, and there was; let there be earth, and there was\", a citation unusual for the first century.", ["F14", "F15", "F16", "F17"]),
 (1, "The citation is almost unique and has been suspected, though Russell puts the burden on those who think it interpolated; it differs from the Septuagint, may reflect Philo's \"lawgiver of the Jews\", and has led readers to think the author Jewish or close to Caecilius of Calacte, whose theories the treatise's figures use.", ["F18", "F19", "F20", "F21", "F22", "F23", "F24", "F25", "F26"]),
 (1, "At 9.10 Ajax prays for light to die in, and at 9.13 the Odyssey is a setting sun.", ["F27", "F28", "F29"]),
 (2, "At 10.1 sublimity comes from selecting the right details and setting them together into a kind of body, and Sappho excels at selecting the extremes and binding them, which the critic's comment after the quotation calls a combination into a single whole.", ["F31", "F32", "F33", "F35", "F36", "F37", "F38"]),
 (2, "The treatise is the poem's only manuscript and writes it as prose; four stanzas and part of a line survive, the last corrupt, ending ἀλλὰ πᾶν τολματόν, ἐπεὶ καὶ πένητα, and the poem, the so-called Ode to Jealousy, is quoted for its intensity while scholars dispute eros and envy.", ["F34", "F39", "F40", "F41", "F42", "F43", "F44", "F45", "F46"]),
 (2, "Aratus made Homer's storm petty, while Homer forced ὑπὲκ θανάτοιο together and almost stamped the idiom of danger into the diction; Archilochus and Demosthenes purify and join the best pieces, and the critic's prose imitates what it describes.", ["F47", "F48", "F49", "F50", "F51", "F30", "F52"]),
]

P = {
 "lede": ("are the ninth and tenth chapters of the first-century treatise On the Sublime: nobility of mind and Ajax's silence (9.2), the lawgiver's \"Let there be light\" (9.9), and Sappho 31, quoted whole as the model of selecting and binding (10.1–3). The archive reads them as three peaks under one grammar, the withheld agent, and as the only ancient document holding the Lesbian lyric and the Mosaic fiat in one hand.",
          ["F53", "F1", "F2", "F8", "F16", "F31", "F32", "F34", "D1484-00", "D1484-04", "D1484-11"]),
 "sections": [
  ("📜", "Chapter 9", [
    ("The echo:", "ὕψος μεγαλοφροσύνης ἀπήχημα; Ajax's silence above any speech.", ["F7", "F9", "F10", "F11", "F12", "D1476-01", "D1484-24", "D1484-05", "D1484-06", "D1458-06", "D1785-01", "D1476-02"]),
    ("The fiat:", "γενέσθω φῶς, the only Genesis in pagan criticism; authenticity and source disputed.", ["F14", "F15", "F17", "F18", "F19", "F20", "F21", "F22", "F23", "F24", "F25", "F26", "D1484-07", "D1484-09", "D1458-04", "D1484-16", "D1458-05", "D1484-19", "D1757-03"]),
    ("Light:", "Ajax's prayer to die in light; the Odyssey a setting sun.", ["F27", "F28", "F29", "D1458-01", "D1458-02", "D1458-03"]),
    ("Structure:", "both chapters grandeur of thought, or chapter 10 the second natural source.", ["F3", "F4", "F5", "F6", "F59"]),
  ]),
  ("🪶", "Chapter 10", [
    ("Selection:", "the high points chosen and bound into one body.", ["F33", "F35", "F36", "F37", "F38", "D283-01", "D1752-01", "D1785-05", "D1791-01"]),
    ("Sappho 31:", "its only manuscript, written as prose, ending ἐπεὶ καὶ πένητα.", ["F39", "F40", "F41", "F42", "F43", "F44", "F45", "F46", "D1504-01", "D1532-01", "D1752-02"]),
    ("The stamp:", "ὑπὲκ θανάτοιο, ἐνετύπωσε; the prose performs its subject.", ["F47", "F48", "F49", "F50", "F51", "F30", "F52", "D1476-03", "D1484-13", "D1476-04", "D1484-14"]),
  ]),
  ("🔑", "The archive's reading", [
    ("One grammar:", "silence without voice, command without executor, act without doer.", ["D1484-08", "D1484-10", "D1484-12", "D1484-01", "D1484-18", "D1484-21", "D1484-20", "D1785-02", "D1757-01", "D626-01"]),
    ("First filling:", "ἐπεὶ καὶ πένητα as the critic's completion, a conjecture.", ["D1478-01", "D1478-02", "D1785-03", "D1785-04", "D1862-01"]),
    ("Grades:", "forms on the page checkable; intention a reading; falsifiers stated.", ["D1484-02", "D1484-03", "D1484-22", "D1484-23", "D1757-02", "D1484-17", "D1458-07", "D1476-05", "D1478-03"]),
  ]),
  ("🔎", "Text, name and reception", [
    ("Text:", "Parisinus Graecus 2036, \"Dionysius or Longinus\"; a third lost.", ["F54", "F55", "F57", "F13", "D1484-15"]),
    ("Homonyms:", "Cassius Longinus; at the address, game bosses, Beyblades, the Spear.", ["F56", "F58", "CAP-1-05"]),
    ("At \"Longinus 9–10\":", "the chapters at grain, the join absent; at the archive's title, present.", ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-1-04", "CAP-3-01", "CAP-3-02", "CAP-2-01", "CAP-2-02", "CAP-4-01", "CAP-5-01", "CAP-6-01", "CAP-6-02"]),
  ]),
 ],
 "open": [
  ("Does the 9–10 adjacency carry the claimed grammar?", ["D1484-11", "D1484-22", "D1484-23", "D1757-02"], "interpretation; falsifiers stated",
   "#1484's own tests: recounts of the three forms against the TEI; a demonstration that the adjacency does not carry the grammar; a reading of τολματόν with a nominative agent"),
  ("Are ἐπεὶ καὶ πένητα the poem's words or the critic's?", ["D1785-04", "F34", "F41"], "hypothesis (the archive's conjecture); documented (the editions' corrupt line)",
   "a witness to the poem independent of Longinus that carries verse past τόλματον, or a reading of the transmitted words as Sapphic verse without emendation"),
  ("Where did the author get the Genesis wording?", ["D1458-05", "D1484-19", "F20", "F22"], "self-description (unknown; pathway conjectural); interpretation (the commentators)",
   "a source text matching the paraphrase; the open literature on 9.9 read at its page (de Jonge 2012 and Norden, the one paywalled and the other unread here)"),
  ("Does chapter 10 continue the first source or begin the second?", ["F3", "F4"], "interpretation, two readings", "the division of 8.1 read against 10.1's τι καὶ ἕτερον in the standard commentaries"),
 ],
}

P_B = {
 "lede": ("are the ninth and tenth chapters of On the Sublime, a first-century Greek treatise: nobility of mind, Ajax's silence and the Genesis fiat (ch. 9), and the selection and combination of details, with Sappho 31 quoted whole (ch. 10).",
          ["F53", "F1", "F2", "F8", "F16", "F31", "F34"]),
 "sections": [
  ("📜", "Chapter 9", [
    ("Greatness of mind:", "the echo; Ajax's silence; Homer's gods.", ["F7", "F9", "F10", "F11", "F12", "F14", "F5", "F6", "F3", "F4"]),
    ("Genesis:", "\"Let there be light\", unusual, suspected, not the Septuagint.", ["F15", "F17", "F18", "F19", "F20", "F21", "F22", "F23", "F24", "F25", "F26"]),
    ("Ajax and the Odyssey:", "the prayer for light; the setting sun.", ["F27", "F28", "F29", "F30"]),
  ]),
  ("🪶", "Chapter 10", [
    ("Sappho:", "selecting and binding; the only manuscript of the poem.", ["F32", "F33", "F35", "F36", "F37", "F38", "F39", "F40", "F41", "F42", "F43", "F44", "F45", "F46"]),
    ("The storm:", "Aratus's plank; ὑπὲκ θανάτοιο; Archilochus and Demosthenes.", ["F47", "F48", "F49", "F50", "F51", "F52"]),
  ]),
  ("🔎", "Text", [
    ("Manuscript:", "Parisinus Graecus 2036; author unknown; a third lost.", ["F54", "F55", "F56", "F57", "F58", "F13", "F59"]),
  ]),
 ],
 "open": [("Is the Genesis passage authentic, and where did its wording come from?", ["F18", "F19", "F20"], "documented (suspected); attributed (Russell)", "a source the field ledger does not hold")],
}

# translation (equal case): every field claim in exactly one row. (lineage, field claims, archive claims, translation, status)
TRANSLATION = [
 ("the chapters and their place", ["F1", "F2", "F3", "F4", "F5", "F6"], ["D1484-00", "D1458-07"],
  "untranslated: composed as received, the two readings of chapter 10's place (F3, F4) held side by side (P_coh); beside the archive's definition of the locus (D1484-00), which does not contest the five sources (D1458-07)", "untranslated"),
 ("the echo and the silence (9.2)", ["F7", "F8", "F9", "F10", "F11", "F12"], ["D1476-01", "D1484-24", "D1484-05", "D1484-06", "D1458-06", "D1785-01", "D1476-02"],
  "untranslated: composed as received beside the archive's reading of 9.2 (meaning with no utterance; the hapax census)", "untranslated"),
 ("the gods and the lawgiver (9.5–9.9)", ["F14", "F15", "F16", "F17"], ["D1484-07", "D1484-09", "D1458-04"],
  "untranslated: composed as received beside the archive's reading of 9.9 (the lawgiver as writer; the citation formula)", "untranslated"),
 ("the Genesis citation and its questions", ["F18", "F19", "F20", "F21", "F22", "F23", "F24", "F25", "F26"], ["D1484-16", "D1458-05", "D1484-19", "D1757-03"],
  "untranslated: composed as received; the archive's account keeps the source question open (D1458-05) and the pathway conjectural (D1484-19)", "untranslated"),
 ("Ajax's prayer and the Odyssey (9.10–9.15)", ["F27", "F28", "F29"], ["D1458-01", "D1458-02", "D1458-03"],
  "untranslated: composed as received beside the archive's count of the φῶς/φαίνω root (#1458 §IV)", "untranslated"),
 ("selection and combination (10.1–10.3)", ["F31", "F32", "F33", "F35", "F36", "F37", "F38"], ["D283-01", "D1752-01", "D1785-05", "D1791-01"],
  "untranslated: composed as received; the archive holds the same praise of the maker (D1785-05)", "untranslated"),
 ("Sappho 31 in the chapter", ["F34", "F39", "F40", "F41", "F42", "F43", "F44", "F45", "F46"], ["D1504-01", "D1532-01", "D1752-02", "D1785-04"],
  "untranslated: composed as received beside the archive's conjecture on the last words (D1785-04)", "untranslated"),
 ("the storm, Aratus and ὑπὲκ θανάτοιο (10.4–10.7)", ["F47", "F48", "F49", "F50", "F51"], ["D1476-03", "D1484-13", "D1476-04", "D1484-14"],
  "untranslated: composed as received beside the archive's reading of the stamp (D1484-13, D1484-14)", "untranslated"),
 ("the critic's prose performs its subject", ["F30", "F52"], ["D1476-04", "D1484-14"],
  "untranslated: the commentators' observation composed as received beside the archive's stronger reading that the treatise performs the operation before naming it", "untranslated"),
 ("the text transmitted", ["F13", "F53", "F54", "F55", "F57", "F59"], ["D1484-15", "D1458-01"],
  "untranslated: composed as received; the archive reads the index's disjunction as an open author-slot (D1484-15)", "untranslated"),
 ("other bearers of the name", ["F56", "F58"], ["CAP-1-05"],
  "untranslated: other bearers of the name, distinct entities", "untranslated"),
]

FALSIFIERS = {
 "D1484-00": ["D1484-23", "D1757-02"], "D1484-04": ["D1484-23", "D1757-02"], "D1484-11": ["D1484-23", "D1757-02"],
 "D1484-10": ["D1484-23"], "D1484-12": ["D1484-23"], "D1484-08": ["D1484-23"],
}

KERNEL_T_NOTES = "in B_D (the Arieti–Crossett chapters, the Literary Matters note), not composed by T"
