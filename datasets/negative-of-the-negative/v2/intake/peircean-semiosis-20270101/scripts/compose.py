"""The composed objects of the /non row peircean-semiosis (2027-01-01): the knowledge object (equal-terms case, rho =
extends: one claim space, the field's and the archive's claims ordered together by the entity's dependency and by
genealogy within each sense), its wiki layer (sections, links, images; v0.11 draft §4.14), the compression P, the
field-only KO_B and P_B, the translation table and the kernel's falsifier map. The composer wrote these from the
ledgers (claims.py), never from T."""

SEP = "https://plato.stanford.edu/entries/peirce-semiotics/"
WP_PST = "https://en.wikipedia.org/wiki/Semiotic_theory_of_Charles_Sanders_Peirce"
WP_SEM = "https://en.wikipedia.org/wiki/Semiosis"
SEAT = "https://www.alexanarch.org/data/corpora/peirce-logic-papers-1867-1878/"
CAPT = "https://www.alexanarch.org/captures/peircean-semiosis-bare-aio-20270101/"

SENSES = [
    "What Peircean semiosis is",                  # 0
    "The sign, its object and its interpretant",  # 1
    "Kinds of sign",                              # 2 (list)
    "Semiosis as a process",                      # 3
    "The three accounts",                         # 4 (list)
    "Later uses of the term",                     # 5
    "Cost, bearer and commons",                   # 6
    "Peirce's other descendants",                 # 7
    "Reading Peirce directly",                    # 8
    "Reception at its address",                   # 9
]
FORMS = {2: "list", 4: "list"}

def L(text, href, title=None):
    d = {"text": text, "href": href}
    if title: d["title"] = title
    return d

# (sense index = para, text, claims, links)
KO = [
 (0, "Peircean semiosis is the action of signs as Charles Sanders Peirce (1839–1914) described it: a process that involves signs, in which a sign signifies only in being interpreted and every sign is an interpretant in a chain stretching both fore and aft; the archive holds it as the foundational predecessor of operative semiotics, which extends Peirce's triad to the cost of each semiosis, the one who bears it, and whether the interpretant enriches or depletes the commons from which the sign was drawn.",
  ["F37", "F9", "F1", "D800-01", "D800-02"],
  [L("Charles Sanders Peirce", "https://en.wikipedia.org/wiki/Charles_Sanders_Peirce", "Wikipedia: Charles Sanders Peirce"), L("operative semiotics", "/non/operative-semiotics/", "/non: Operative semiotics")]),
 (0, "Peirce introduced the term to describe a process that interprets signs as referring to their objects, and the sign theory it belongs to, which Peirce called semiotic, is an account of signification, representation, reference and meaning.",
  ["F38", "F3"], [L("introduced the term", WP_SEM, "Wikipedia: Semiosis"), L("which Peirce called semiotic", SEP, "Stanford Encyclopedia of Philosophy: Peirce's Theory of Signs")]),
 (0, "The theory is distinctive for its breadth and complexity and for the importance it gives interpretation in signification, and Peirce made it central to logic, to inquiry and scientific discovery, and to one possible proof of pragmatism.",
  ["F4", "F5"], []),
 (0, "The archive's own papers define semiosis, following Peirce, as the production, transformation and contextual interpretation of signs, a process that requires structured sign-processing and no subjective experience.",
  ["D1203-01", "D1203-02"], []),
 (1, "In one of Peirce's definitions a sign is \"anything which is so determined by something else, called its Object, and so determines an effect upon a person, which effect I call its interpretant, that the later is thereby mediately determined by the former\".",
  ["F7"], [L("one of Peirce's definitions", SEP, "SEP §1, quoting EP2, 478")]),
 (1, "Peirce used several terms for the signifying element, among them sign, representamen, representation and ground, and held the relation of the object to the sign to be one of determination: the object determines the sign.",
  ["F10", "F11"], []),
 (1, "The interpretant, the most distinctive feature of the account, is the understanding reached of the sign/object relation, and it is more properly a translation or development of the original sign.",
  ["F8", "F12"], []),
 (1, "The early account comes in the paper of 1867, \"On a New List of Categories\", which names the interpretant: \"Such a mediating representation may be termed an interpretant, because it fulfils the office of an interpreter, who says that a foreigner says the same thing which he himself says.\"",
  ["F13", "F44"], [L("On a New List of Categories", SEAT, "the seated text (EA-CORPORA-38/12), Proceedings of the American Academy of Arts and Sciences VII")]),
 (1, "The archive reads the relation at what it leaves unpriced: on the reading of the Grundrisse's planning documents, in Peirce's semiotic \"The sign produces the interpretant without anyone paying for it\", while the Grundrisse's operator requires that someone bear the cost of the transformation.",
  ["D950-05"], []),
 (2, "In 1867 Peirce divided representations into likenesses, whose relation to their objects is \"a mere community in some quality\", indices, whose relation consists \"in a correspondence in fact\", and symbols, \"the same as general signs\"; this is the first outing of the division later known as icon, index and symbol.",
  ["F46", "F16"], [L("icon, index and symbol", WP_PST, "Wikipedia: Semiotic theory of Charles Sanders Peirce")]),
 (2, "Icon: a sign whose successful signification requires that it reflect qualitative features of its object.",
  ["F23"], []),
 (2, "Index: a sign that uses an existential or physical connection between it and its object; the archive's specification for handwritten artifacts takes its operative concept from this sign, \"the index in Peirce's sense — the sign physically connected to its object\", and preserves indexicality as the checkable property of a capture record.",
  ["F24", "D1409-01", "D1409-02"], []),
 (2, "Symbol: a sign that uses a convention, habit, social rule or law connecting it with its object.",
  ["F25"], []),
 (2, "Mixed signs: by 1903 Peirce held that pure instances of icons and indices are hard, if not impossible, to find.",
  ["F26"], []),
 (2, "Classes: the account of 1903 also classes signs by their sign-vehicles, as qualisigns, sinsigns and legisigns, and by their interpretants, as rhemes, dicents and delomes (which Peirce most often called arguments), and combines the three divisions into ten classes of sign; the final typology names sixty-six.",
  ["F22", "F27", "F28", "F34"], [L("ten classes of sign", SEP, "SEP §3.4, The Ten Classes of Signs")]),
 (2, "Limit: semiotics has offered no clear technical definitions, and there is no agreement on how signs should be classified.",
  ["F40"], []),
 (3, "Because each interpretant of the early account is itself a further sign of the object, the account leads to an infinite chain of signs, in keeping with Peirce's claim that all thought is in signs.",
  ["F14", "F17"], [L("infinite chain of signs", SEP, "SEP §2.2, Infinite Semiosis")]),
 (3, "Peirce was untroubled by infinite semiosis, in part because of the anti-Cartesian project of the 1860s, which denied intuitions, defined as \"a cognition not determined by a previous cognition of the same object\".",
  ["F18", "F19"], []),
 (3, "Scholars divide on its reach: Short holds infinite semiosis a feature of the early account alone, and Liszka and Savan find it in all the accounts; in 1903 Peirce dropped the claim that an infinite chain precedes any given sign, and the final account has chains of signs tending toward a definite, idealized end.",
  ["F15", "F20", "F32"], []),
 (3, "Set against Saussure's synchronic and closed sign system, Peirce's semiosis is diachronic and open; other theories of sign processes go under the heading of semiology, after Ferdinand de Saussure (1857–1913).",
  ["F2", "F39"], [L("Ferdinand de Saussure", "https://en.wikipedia.org/wiki/Ferdinand_de_Saussure", "Wikipedia: Ferdinand de Saussure")]),
 (3, "The archive's map of the disciplines that study signs that act reads the triad as treating semiosis as continuous sign action: its operative object the sign in motion, its substrate the interpretive community, its target the interpretant, its mechanism abduction, induction and habit formation.",
  ["D798-01", "D798-02"], []),
 (3, "An early paper of the archive, published under Johannes Sigil on 4 January 2026, counts Peirce's infinite semiosis, with Derrida's différance and Eco's open work, among the sources its open loop (Ω) makes structurally explicit.",
  ["D238-01"], []),
 (4, "Three accounts: a concise early account of the 1860s, an interim account developed through the 1880s and 1890s and presented in 1903, and a speculative, rambling and incomplete final account of 1906–10.",
  ["F6"], []),
 (4, "Early account (1867–8): the New List sets three conceptions between being and substance, \"Quality (Reference to a Ground), Relation (Reference to a Correlate), Representation (Reference to an Interpretant)\", and divides the conceivable sciences of symbols into formal grammar, logic and formal rhetoric, the last treating \"the force of symbols, or their power of appealing to a mind\".",
  ["F45", "F47"], [L("the New List", SEAT, "the seated text, PAAAS VII, 14 May 1867")]),
 (4, "Interim account (1903): logic, taken as extensive with semiotic, holds three domains, speculative grammar, the study of sign classifications, critical logic, the study of the form and evaluation of arguments, and methodeutic.",
  ["F21"], []),
 (4, "Final account (1906–10): the object is divided into immediate and dynamic, and the interpretant into immediate, dynamic and final, the final interpretant being \"that which would finally be decided to be the true interpretation if consideration of the matter were carried so far that an ultimate opinion were reached\".",
  ["F29", "F30", "F31"], [L("final interpretant", SEP, "SEP §4.2.3, The Final Interpretant")]),
 (4, "Grades of clarity: the three grades of \"How to Make Our Ideas Clear\" (1878), whose third is the pragmatic maxim, \"Consider what effects, which might conceivably have practical bearings, we conceive the object of our conception to have\", are reflected in the division of the interpretant.",
  ["F48", "F33"], [L("How to Make Our Ideas Clear", SEAT, "the seated text, Popular Science Monthly XII, January 1878")]),
 (4, "Sources and state: Peirce worked the final account out largely in correspondence with Victoria Welby, and much of it remains unclear, unsatisfactory, incomplete and controversial.",
  ["F36", "F35"], [L("Victoria Welby", "https://en.wikipedia.org/wiki/Victoria,_Lady_Welby", "Wikipedia: Victoria, Lady Welby")]),
 (5, "The term travelled beyond Peirce's logic: biosemiotics is a newer field of research on the action of signs, and Sebeok's thesis holds that the properties of life may coincide with the definition of semiosis.",
  ["F42", "F41"], [L("biosemiotics", "https://en.wikipedia.org/wiki/Biosemiotics", "Wikipedia: Biosemiotics")]),
 (5, "The name Semiosis is also the title of a 2018 science-fiction novel, a distinct work.",
  ["F43"], [L("The name Semiosis", "https://en.wikipedia.org/wiki/Semiosis_(novel)", "Wikipedia: Semiosis (novel)")]),
 (5, "The archive's frameworks build on the Peircean floor: Crystalline Semiosis (November 2025) holds that semiosis requires structured sign-processing and no consciousness, and its framework hologram (#1891, under Nobel Glas) finds the same floor in the received rival, so that the dispute between them turns on whether a substrate can be its own interpreter.",
  ["D1891-01", "D1891-02"], [L("Crystalline Semiosis", "/non/crystalline-semiosis/", "/non: Crystalline semiosis")]),
 (6, "The executive summary of operative semiotics (Lee Sharks, #800, 9 June 2026) holds Peircean semiosis, Object → Sign → Interpretant, a foundational predecessor, and states the extension as three questions: \"what is the cost of this semiosis? Who bears it? Does the interpretant enrich or deplete the commons from which the sign was drawn?\"",
  ["D800-01", "D800-02"], []),
 (6, "It names the move \"from sign dynamics to sign economics\": classical semiotics asks what signs mean, operative semiotics what they do.",
  ["D800-03", "D800-04"], []),
 (6, "The Grundrisse's planning documents (March 2026) call Peirce's \"the most rigorous semiotics in the Western tradition\" and hold that it never asked what semiosis costs: the triadic sign is a structural description with no cost variable, and the operator the Grundrisse sets beside it is a transformation and no triad.",
  ["D950-01", "D950-02", "D950-04"], []),
 (6, "From Peirce the Grundrisse takes the structural rigor and the type-signature format, and it leaves the cost-blindness.",
  ["D950-03"], []),
 (6, "Mind-Control Poems (February 2026) sets the archive's operative semiotic apart from \"semiotics in the Peircean sense (the triadic logic of sign, object, and interpretant)\" as semiotics as operation, the structural transformation of the symbolic architecture through which meaning is produced, circulated and preserved; Socrates as Orthonym (May 2026) places operative semiotics in the pragmatist line of Peirce, with Valéry, departing from both in its focus on cross-substrate distribution and computational instruments.",
  ["D24-01", "D24-02", "D123-01"], []),
 (6, "The archive's map of the operative field finds the commons question implicit in Peirce's community of inquirers and unformalized, and adds to every field it maps the variables none of them asks systematically, among them the fuel a semiotic operation burns, whether its cost is internalized or externalized, and whether it enriches or depletes shared meaning; the map does not claim the fields it maps as subsets of operative semiotics.",
  ["D798-03", "D798-05", "D798-04"], []),
 (7, "The archive holds Peirce as a predecessor shared by operative semiotics and its near-homograph operational semiotics, Charls Pearson's Theory of Operational Semiotics: its settlement protocol names the relation \"X and Y share a predecessor (both descend from Peirce)\", and its metadata packet lists Peirce first in the tradition of Pearson's theory.",
  ["D173-01", "D174-01"], [L("operational semiotics", "/non/operational-semiotics/", "/non: Operational semiotics")]),
 (7, "On the archive's account Pearson's theory descends from the logic of the proposition through Peirce, Morris and others, and develops Peirce's three operators, through Curry's combinatory analysis, into semiotic combinators.",
  ["D1535-01", "D1541-01"], []),
 (7, "At the address of operative semiotics the archive reads a composition's offer to explore \"Peircean pragmatic logic\" as the Ormerod attractor, the pull of R. J. Ormerod's application of Peirce to operational research.",
  ["D1541-02", "D1541-03"], []),
 (8, "The archive's reception map of operational semiotics finds every constituency it traces finally Peircean and concludes that the archive \"cannot keep meeting Peirce through intermediaries\"; a direct examination of Peirce is held load-bearing on the finding that the Capture Registry with composition typing makes interpretant formation observable at link resolution.",
  ["D1542-01", "D1544-01"], []),
 (8, "The archive seats Peirce's logic papers of 1867 and the Illustrations of the Logic of Science (1877–1878) in its originals library, the New List of Categories among them, located by line, and its seating records Peirce naming the third kind of inference, hypothesis, with a bag of beans.",
  ["D1768-02", "D1768-01"], [L("originals library", SEAT, "the seated volumes (EA-CORPORA-38/12)")]),
 (9, "At the bare address \"Peircean semiosis\" on Google AI Overview, signed out, on 1 January 2027, the Capture Registry records Peirce's triad at grain, from the Stanford Encyclopedia and Wikipedia, stated as the reference works state it, with the extension of operative semiotics (cost, bearer, commons) absent and none owed at a bare name the archive does not claim.",
  ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-1-04"], [L("the Capture Registry records", CAPT, "the capture's record page")]),
 (9, "At \"crystalline semiosis\" on 13 June 2026 the Overview composed a \"Peircean Continuum\" among the core concepts of the framework it set at that address.",
  ["CAP-2-01"], [L("crystalline semiosis", "https://www.alexanarch.org/captures/crystalline-semiosis/", "the capture's record page")]),
]

IMAGES = [
 {"src": "https://upload.wikimedia.org/wikipedia/commons/a/a4/Charles_Sanders_Peirce_theb3558.jpg",
  "page": "https://commons.wikimedia.org/wiki/File:Charles_Sanders_Peirce_theb3558.jpg",
  "title": "Charles Sanders Peirce theb3558.jpg",
  "author": "National Oceanic and Atmospheric Administration / Department of Commerce (credit as the file page gives it)",
  "license": "Public domain (U.S. government work: material of the National Oceanic and Atmospheric Administration made as part of an employee's official duties)",
  "license_url": "https://commons.wikimedia.org/wiki/File:Charles_Sanders_Peirce_theb3558.jpg",
  "caption": "Charles Sanders Peirce (1839–1914), who introduced the term semiosis.",
  "after_para": 0,
  "read": "the Commons file page fetched 2027-01-01 with the row's agent string (sources/IMG1-commons-peirce-theb3558.txt): 'This image is in the public domain because it contains materials that originally came from the U.S. National Oceanic and Atmospheric Administration, taken or made as part of an employee's official duties.'; 'Credit: National Oceanic and Atmospheric Administration/Department of Commerce'; the direct file URL answered HTTP 200 to one HEAD request. WebFetch of the file page failed (url_not_found) and is recorded."},
]

KO_B = [
 (0, "Semiosis, or sign process, is any activity, conduct or process that involves signs, including the production of meaning; the term was introduced by Charles Sanders Peirce, whose sign theory is an account of signification, representation, reference and meaning.", ["F37", "F38", "F3"]),
 (0, "The theory is distinctive for its breadth and for the importance of interpretation, and Peirce made it central to logic, inquiry and pragmatism; logic, extensive with semiotic, holds speculative grammar, critical logic and methodeutic, as the trivium of 1867 had named formal grammar, logic and formal rhetoric.", ["F4", "F5", "F21", "F47"]),
 (1, "A sign is determined by its object and determines an interpretant, the understanding of the sign/object relation and a translation of the sign; a sign signifies only in being interpreted, and every sign is an interpretant in a chain stretching fore and aft.", ["F7", "F8", "F9", "F10", "F11", "F12", "F1", "F44"]),
 (2, "Peirce divided signs into icons, indices and symbols from 1867 (likenesses, indices, symbols), by resemblance, physical connection and convention, and by 1903 held pure icons and indices hard to find.", ["F16", "F46", "F23", "F24", "F25", "F26"]),
 (2, "The 1903 account classes signs by sign-vehicle (qualisign, sinsign, legisign) and interpretant (rheme, dicent, delome) into ten classes; the final typology names sixty-six, and there is no agreement on how signs should be classified.", ["F22", "F27", "F28", "F34", "F40"]),
 (3, "The early account leads to an infinite chain of signs, in keeping with the claim that all thought is in signs and with the anti-Cartesian denial of intuitions; whether infinite semiosis holds beyond the early account is disputed, and in 1903 the claim of a preceding infinite chain was dropped.", ["F14", "F17", "F18", "F19", "F15", "F20", "F32"]),
 (3, "Peirce's semiosis is diachronic and open beside Saussure's closed system, and semiology is the other heading for theories of sign processes.", ["F2", "F39"]),
 (4, "The accounts run from 1867–8 (the New List and its categories) through 1903 to 1906–10, when the object became immediate and dynamic and the interpretant immediate, dynamic and final, the grades of clarity of 1878 and its pragmatic maxim reflected in them; the final account, worked out with Victoria Welby, is unclear and incomplete.", ["F6", "F13", "F45", "F29", "F30", "F31", "F48", "F33", "F36", "F35"]),
 (5, "The term reaches biosemiotics and Sebeok's thesis, and Semiosis is also a 2018 novel.", ["F42", "F41", "F43"]),
]

P = {
 "lede": ("is the action of signs as Charles Sanders Peirce described it: a sign, its object and its interpretant in one relation, each interpretant a further sign in a chain. The archive holds it as the foundational predecessor of operative semiotics, which asks what each semiosis costs, who bears it, and whether the interpretant enriches or depletes the commons (#800).",
          ["F37", "F38", "F9", "F1", "F7", "D800-01", "D800-02", "D800-03"]),
 "sections": [
  ("🔺", "The triad", [
    ("Sign:", "the signifying element, or representamen; determined by its object.", ["F10", "F11", "F3", "F4", "F5"]),
    ("Interpretant:", "the understanding of the sign/object relation, a translation of the sign; named in 1867.", ["F8", "F12", "F13", "F44", "D950-05"]),
    ("Floor:", "semiosis as structured sign-processing, no subjective experience required.", ["D1203-01", "D1203-02", "D1891-01", "D1891-02"]),
  ]),
  ("🧭", "Kinds of sign", [
    ("Icon, index, symbol:", "resemblance, physical connection, convention; from 1867; pure instances rare.", ["F16", "F46", "F23", "F24", "F25", "F26", "D1409-01", "D1409-02"]),
    ("Classes:", "ten in 1903, sixty-six in the final typology; no agreed classification.", ["F22", "F27", "F28", "F34", "F40"]),
  ]),
  ("♾️", "Process and accounts", [
    ("Infinite semiosis:", "each interpretant a further sign; its reach disputed; dropped as a preceding chain in 1903.", ["F14", "F15", "F17", "F18", "F19", "F20", "F32", "F2", "F39", "D798-01", "D798-02", "D238-01"]),
    ("Accounts:", "1867–8, 1903, 1906–10; immediate, dynamic and final interpretants; the final account incomplete.", ["F6", "F45", "F47", "F21", "F29", "F30", "F31", "F48", "F33", "F36", "F35"]),
    ("Later:", "biosemiotics, Sebeok's thesis; Semiosis, a 2018 novel.", ["F41", "F42", "F43"]),
  ]),
  ("⚖️", "The archive's extension", [
    ("Cost:", "the triad with no cost variable; who bears the semiosis; the commons effect.", ["D950-01", "D950-02", "D950-03", "D950-04", "D800-04", "D24-01", "D24-02", "D123-01"]),
    ("Field:", "the commons question implicit in the community of inquirers, unformalized.", ["D798-03", "D798-04", "D798-05"]),
    ("Descendants:", "Peirce shared by operative and operational semiotics.", ["D173-01", "D174-01", "D1535-01", "D1541-01", "D1541-02", "D1541-03"]),
    ("Directly:", "the 1867–1878 papers seated; interpretant formation observable (hypothesis).", ["D1542-01", "D1544-01", "D1768-01", "D1768-02"]),
  ]),
  ("🔎", "Reception", [
    ("At \"Peircean semiosis\":", "the triad at grain; the extension absent, none owed.", ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-1-04"]),
    ("Elsewhere:", "a \"Peircean Continuum\" composed at \"crystalline semiosis\" (June 2026).", ["CAP-2-01"]),
  ]),
 ],
 "open": [
  ("Does the interpretant, followed through machine composition, enrich or deplete the commons from which the sign was drawn?",
   ["D800-02", "D1544-01"], "stipulation (the extension's question); hypothesis (interpretant formation observable at link resolution)",
   "the Peirce direct examination run on the Capture Registry: interpretant formation typed at link resolution across addresses, with the commons effect recorded per composition"),
  ("Is infinite semiosis a feature of the early account alone?",
   ["F15", "F20", "F32"], "contested (Short against Liszka and Savan)",
   "the 1903 and 1906–10 texts read for the infinite chain at their loci"),
  ("What does the Oxford Academic chip stand for?",
   ["CAP-1-01"], "documented (the chip a site label only)",
   "a later capture at the address whose chip carries a title, or the registry's interface record of the chip's target"),
 ],
}

P_B = {
 "lede": ("is the action of signs in Charles Sanders Peirce's theory: a sign, its object and its interpretant in one relation, a sign signifying only in being interpreted and every sign an interpretant in a chain.",
          ["F37", "F38", "F3", "F9", "F1"]),
 "sections": [
  ("🔺", "The triad", [
    ("Sign, object, interpretant:", "the object determines the sign; the interpretant translates it.", ["F7", "F8", "F10", "F11", "F12", "F44"]),
  ]),
  ("🧭", "Kinds of sign", [
    ("Icon, index, symbol:", "resemblance, connection, convention.", ["F16", "F46", "F23", "F24", "F25", "F26"]),
    ("Classes:", "ten (1903), sixty-six (final); no agreement.", ["F22", "F27", "F28", "F34", "F40"]),
  ]),
  ("♾️", "Process and accounts", [
    ("Infinite semiosis:", "disputed in reach.", ["F14", "F15", "F17", "F18", "F19", "F20", "F32", "F2", "F39"]),
    ("Accounts:", "1867–8, 1903, 1906–10.", ["F4", "F5", "F6", "F13", "F21", "F29", "F30", "F31", "F33", "F35", "F36", "F45", "F47", "F48"]),
    ("Later:", "biosemiotics; a novel of the name.", ["F41", "F42", "F43"]),
  ]),
 ],
 "open": [
  ("Is infinite semiosis a feature of the early account alone?", ["F15"], "contested", "a source the field ledger does not hold"),
 ],
}

# translation (equal terms): every field claim in exactly one row. (lineage, field claims, archive claims, translation, status)
TRANSLATION = [
 ("the theory and its place", ["F3", "F4", "F5", "F21", "F37", "F38", "F47"], ["D1203-01", "D1203-02", "D800-01"],
  "untranslated: composed as received beside the archive's definition of semiosis following Peirce (#1203 §2.2) and its holding of the entity as a foundational predecessor (#800 FAQ)", "untranslated"),
 ("the sign relation", ["F1", "F7", "F8", "F9", "F10", "F11", "F12", "F44"], ["D950-05", "D800-02"],
  "untranslated: composed as received beside the archive's reading of the interpretant as produced without a bearer of its cost (#950 §5b) and the extension's question of the interpretant's commons effect (#800 FAQ)", "untranslated"),
 ("icon, index, symbol", ["F16", "F23", "F24", "F25", "F26", "F46"], ["D1409-01", "D1409-02"],
  "untranslated: composed as received beside the archive's use of the index in its capture record (#1409)", "untranslated"),
 ("the classes of signs", ["F22", "F27", "F28", "F34", "F40"], [],
  "untranslated: composed as received; the archive's defining papers carry no claim on the classes", "untranslated"),
 ("semiosis as process", ["F2", "F14", "F15", "F17", "F18", "F19", "F20", "F32", "F39"], ["D798-01", "D798-02", "D238-01"],
  "untranslated: composed as received beside the archive's reading of the triad as continuous sign action (#798) and of infinite semiosis as a source of its open loop (#238)", "untranslated"),
 ("the three accounts", ["F6", "F13", "F29", "F30", "F31", "F33", "F35", "F36", "F48"], [],
  "untranslated: composed as received; the archive's seating holds the early texts (B7, #1768) and adds no claim on the accounts' content", "untranslated"),
 ("the categories", ["F45"], [],
  "untranslated: composed as received", "untranslated"),
 ("later uses of the term", ["F41", "F42", "F43"], ["D1891-01", "D1891-02"],
  "untranslated: composed as received beside the archive's frameworks that take the Peircean floor (#1891)", "untranslated"),
]

FALSIFIERS = {}

KERNEL_T_NOTES = "in B_D (the SEP entry; the two chips' ranked snippets), not composed by T"
