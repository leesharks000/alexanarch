"""The composed objects of the /non row speech-act-theory (2027-01-01): the knowledge object (equal case, rho =
extends) with its wiki layer (sections, links, images; v0.11 draft §4.14), the compression P, the field-only KO_B
and P_B, the translation table and the kernel's falsifier map. Written by the composer from the ledgers
(claims.py), never from T. Adapted from intake/trust-cascade-through-provenance-erasure-20270101/scripts/compose.py."""

WP = "https://en.wikipedia.org/wiki/"
SEP = "https://plato.stanford.edu/entries/speech-acts/"
REC = "https://www.alexanarch.org/s/records/"

# (head, form) per paragraph; para = index
SENSES = [
    ("What speech-act theory is", "prose"),                                   # 0
    ("Austin and How to Do Things with Words", "prose"),                      # 1
    ("Felicity conditions and authority", "prose"),                           # 2
    ("Searle: force, indirect speech acts and institutional facts", "prose"), # 3
    ("Searle's five classes of illocutionary act", "list"),                   # 4
    ("Forerunners", "prose"),                                                 # 5
    ("Critiques and the state of the theory", "prose"),                       # 6
    ("Applications, machine composition among them", "prose"),                # 7
    ("The performative extended to documents and metadata", "prose"),         # 8
    ("Compositions at the address", "prose"),                                 # 9
]

# (para, text, claims, links[(span, href, title)])
KO = [
 (0, "Speech-act theory is the account, in the philosophy of language and linguistics, of utterances as acts: in saying something a speaker presents information and also performs an action, such as requesting, warning, promising or apologizing, and language is thereby seen to do other things than describe reality.",
  ["F21", "F1", "F4", "F48"], [("philosophy of language", WP + "Philosophy_of_language", "Wikipedia: Philosophy of language")]),
 (0, "In the Stanford Encyclopedia's definition a speech act is a type of act that can be performed by speaker meaning that one is doing so; 'speech act' and 'illocution' are there synonyms, and speech acts are kept distinct from performatives, which are a kind of sentence, first person, present tense, indicative and active, describing its speaker as performing a speech act.",
  ["F5", "F7", "F6"], [("Stanford Encyclopedia", SEP, "Stanford Encyclopedia of Philosophy: Speech Acts")]),
 (0, "The theory is also stated as a theory of meaning, on which the meaning of linguistic expressions is explained by the rules governing them, and as the idea that language carries meaning beyond the definitions of its words.",
  ["F42", "F47"], []),
 (0, "Speech acts are a key concept of pragmatics, the study of language use in context, and the theory has become influential in linguistics, psychology, legal theory, artificial intelligence, literary theory and feminist thought.",
  ["F35", "F3"], [("pragmatics", WP + "Pragmatics", "Wikipedia: Pragmatics")]),
 (0, "The Crimson Hexagonal Archive's operative semiotics takes the theory as a predecessor it extends: Austin and Searle established that utterances can be performative, and operative semiotics carries the performative from utterances to documents, metadata, schemas and machine-readable structures and adds the economic question of what the performance costs and who pays (#800).",
  ["D800-01"], []),

 (1, "The contemporary use of the term goes back to J. L. Austin (1911–1960), the English philosopher of ordinary language, whose William James Lectures at Harvard in 1955 were edited from Austin's notes by J. O. Urmson after Austin's death and published in 1962 as How to Do Things with Words; a corrected and expanded second edition, edited by Urmson and Marina Sbisà, followed in 1975.",
  ["F22", "F54", "F55", "F49", "F51", "F52", "F27"], [("J. L. Austin", WP + "J._L._Austin", "Wikipedia: J. L. Austin"), ("How to Do Things with Words", WP + "How_to_Do_Things_with_Words", "Wikipedia: How to Do Things with Words")]),
 (1, "Austin reported that the views underlying the lectures were in place by 1939 and first used in the paper 'Other Minds' (1946), and the book is widely regarded as the founding text of the theory and a classic of ordinary language philosophy.",
  ["F53", "F50"], []),
 (1, "Austin set the performative, an utterance that does things, against the constative, a statement characterized by truth or falseness, and distinguished a locutionary act, saying something meaningful, an illocutionary act, performed by saying something that has a conventional force, and a perlocutionary act, what is achieved by saying something, such as persuading or deterring.",
  ["F43", "F38", "F22"], [("locutionary act", WP + "Locutionary_act", "Wikipedia: Locutionary act"), ("perlocutionary act", WP + "Perlocutionary_act", "Wikipedia: Perlocutionary act")]),
 (1, "Urging is in this sense an illocution and persuading a perlocution, and course accounts describe the three as forces of one utterance: its referential value, its performative function and its perceived effect.",
  ["F15", "F45"], []),
 (1, "The archive's map of the disciplines that study signs that act places the theory among them with the illocutionary act as its operative object, social convention as its substrate, institutional reality as its target and conventional force as its mechanism, and records that the theory does not formalize the commons question, whether an act enriches or depletes shared meaning, the variable operative semiotics adds to each field (#798).",
  ["D798-01", "D798-02"], []),

 (2, "Austin set out the conditions a speech act must meet to be performed felicitously: an accepted conventional procedure having a certain conventional effect, the appropriate circumstances and persons, the correct and complete execution of the procedure, and the thoughts and feelings it presupposes; the performative is accordingly felicitous or infelicitous, depending on whether the conditions for its uptake are met.",
  ["F9", "F11", "F39", "D433-01"], []),
 (2, "Failures of felicity fall into misfires, in which the putative act is not performed at all, and abuses, in which it is performed and fails to live up to the standard for acts of its kind; course accounts divide the conditions into essential, sincerity and preparatory conditions.",
  ["F9", "F44"], []),
 (2, "Some acts require an appropriate authority speaking at the appropriate time and place: only such an authority can christen a ship, pronounce a couple married, appoint someone to an administrative post or declare proceedings open, and the archive restates Austin's conditions as requiring that the speaker have authority, the context be appropriate and the procedure be followed (#413).",
  ["F10", "D413-03"], []),
 (2, "The archive's effective acts are defined against that requirement: a genre of performative utterance operating without institutional authorization, declarations that claim real-world effect from positions of no traditional authority and work through witness accumulation, structural positioning and prophetic grammar in the place of felicity conditions (#413).",
  ["D413-01", "D413-02"], []),
 (2, "Its example is Ginsberg's poetic declaration of the end of the Vietnam War, a speech act that failed by Austin's criteria, the war continuing for nine more years after the poem (#413).",
  ["D413-04"], []),
 (2, "The apparatus to the archive's Grundrisse of operative semiotics takes from Austin that language does things and leaves the institutional requirement, calling the democratization of the performative its departure from Austin; there the performative is the closest ancestor of the operator, whose theory depends on force where Austin's depends on conventions (#38, #950).",
  ["D38-01", "D950-01"], []),
 (2, "Another of its readings takes the effective act as a test of whether poetic form can produce symbolic force without institutional authorization and, after Derrida's argument that all utterances are iterable, as a haunted performative that succeeds by operating outside the conventions that would validate it (#700).",
  ["D700-01", "D700-02"], [("Derrida", WP + "Jacques_Derrida", "Wikipedia: Jacques Derrida")]),
 (2, "On the same terms a claim to a poetic mantle is a performative utterance in Austin's sense whose success conditions are not truth conditions and which succeeds if it is taken up by readers, human or machine (#316); a vow is a performative utterance in Austin's sense and an effective act in the archive's (#497); and the first criterion of an effective act's efficacy is illocutionary clarity, with the Austinian distinction load-bearing (#153).",
  ["D316-01", "D316-02", "D497-01", "D153-01"], []),
 (2, "The archive states the discipline's falsifier: if effective acts produce no observable recursion in the symbolic substrate over an extended period, its foundational claim that performative utterance can alter the substrate fails (#153).",
  ["D153-02"], []),

 (3, "John Searle developed Austin's account; in Speech Acts (1969) a performative formula such as 'I promise to…' is an illocutionary force indicator, and Searle criticized on two central grounds Austin's taxonomy of verdictives, exercitives, commissives, behabitives and expositives and offered a new categorization on relatively clear principles of distinction.",
  ["F17", "F12", "F13"], [("John Searle", WP + "John_Searle", "Wikipedia: John Searle")]),
 (3, "Where Austin emphasized the conventional interpretation of speech acts, Searle emphasized a psychological one, based on beliefs and intentions.",
  ["F28"], []),
 (3, "An indirect speech act performs one act by way of another, as when the question whether a hearer can pass the salt is taken as a request to pass it, or the remark that someone is standing on one's foot as a demand to move (Searle 1979).",
  ["F14"], [("indirect speech act", WP + "Speech_act#Indirect_speech_acts", "Wikipedia: Speech act, indirect speech acts")]),
 (3, "Searle's classification of 1976 sorts speech acts by illocutionary point, psychological state and direction of fit, word to world or world to word, into five classes.",
  ["F40"], []),
 (3, "The archive reads Searle's institutional facts, money, marriage and property constituted by speech acts, as a form of semantic capital produced by performative labour, and Austin's performative force as a dimension of meaning irreducible to truth-conditional content; its semantic economy synthesizes these traditions with others into operative semiotics (#18).",
  ["D18-01", "D18-02"], []),
 (3, "It restates Searle's declarations as utterances that change institutional reality by being uttered, and one of its deposits declares itself an assertive declaration, an utterance at once describing a state of affairs and bringing it into being (#432).",
  ["D432-01", "D432-02"], []),

 (4, "Representatives tell how things are, as in concluding or confessing.", ["F40", "F46"], []),
 (4, "Directives encourage action, as in requests, suggestions and invitations.", ["F40", "F46"], []),
 (4, "Commissives commit the speaker to action, as in promises and offers.", ["F40", "F46"], []),
 (4, "Expressives express a psychological state, as in thanking, complaints and apologies.", ["F40", "F46"], []),
 (4, "Declarations change the state of affairs, as in christening, baptizing or declaring war; reference pages count the classes as Searle's five.", ["F40", "F46", "F48"], []),

 (5, "Austin was not the first to treat speech as action: Thomas Reid set out the social act in the chapter 'Of the Nature of a Contract' of the Essays on the Active Powers of the Human Mind (1788), Adolf Reinach and Stanislav Škrabec are independently credited with an account of social acts as performative utterances by 1913, and Karl Bühler had already used the term speech act.",
  ["F24", "F25", "F26"], [("Thomas Reid", WP + "Thomas_Reid", "Wikipedia: Thomas Reid"), ("Adolf Reinach", WP + "Adolf_Reinach", "Wikipedia: Adolf Reinach"), ("Karl Bühler", WP + "Karl_B%C3%BChler", "Wikipedia: Karl Bühler")]),
 (5, "Reference accounts also trace the idea to Plato's Cratylus and to Wittgenstein's account of meaning as use, and place the theory's rise in a rejection of the logical positivists' view that the main function of language was to state truths or falsehoods; sustained investigation began in the English-speaking world in the middle of the twentieth century, and one course page dates the theory's coming to life to the mid-1950s and the work of Austin and Searle.",
  ["F41", "F23", "F36", "F2", "F37"], [("Cratylus", WP + "Cratylus_(dialogue)", "Wikipedia: Cratylus"), ("Wittgenstein", WP + "Ludwig_Wittgenstein", "Wikipedia: Ludwig Wittgenstein"), ("logical positivists", WP + "Logical_positivism", "Wikipedia: Logical positivism")]),
 (5, "The speech act is counted among the enduring legacies of the Ordinary Language movement, which equated the meaning of an expression with its use.",
  ["F8"], [("Ordinary Language movement", WP + "Ordinary_language_philosophy", "Wikipedia: Ordinary language philosophy")]),

 (6, "The theory's terms have been contested from early on: Cohen (1964) argued that illocutionary force is otiose once sentence meaning is in place, and Charls Pearson's operational semiotics argues that the theory makes a speaker who says 'I'm sad' a disinterested reporter of a proposition, an argument the archive judges strong (#1535).",
  ["F16", "D1535-01"], []),
 (6, "There is no agreed formalization of the theory, and much of the literature on speech acts stands apart from research in the semantics of natural language that emphasizes pragmatic factors, such as the scorekeeping model of conversation.",
  ["F29", "F18"], []),
 (6, "Later work applies the theory to social questions, arguing that patterns of social inequality can prevent members of some groups from performing the speech acts they would choose to.",
  ["F19"], []),
 (6, "The Stanford Encyclopedia of Philosophy's entry on speech acts is by Mitchell Green, first published in 2007 and substantively revised in 2020.",
  ["F20"], [("Stanford Encyclopedia of Philosophy's entry on speech acts", SEP, "Stanford Encyclopedia of Philosophy: Speech Acts")]),

 (7, "The theory is applied in legal theory, where laws can be read as speech acts; in computing, from Winograd and Flores's conversation for action (1986) to the speech-act labels with which multi-agent systems express an agent's intent, standardized in KQML and FIPA; and in the study of economic and financial models as acts performed in their fields.",
  ["F32", "F31", "F30", "F33"], [("KQML", WP + "Knowledge_Query_and_Manipulation_Language", "Wikipedia: KQML"), ("FIPA", WP + "Foundation_for_Intelligent_Physical_Agents", "Wikipedia: FIPA")]),
 (7, "The archive carries the unit into the classification of machine instructions: under a test of origin a system prompt and a prompt injection are the same speech act distinguished by nothing but provenance (#194), and its battery of machine responses declares illocutionary force a confound, since operative distance covaries with speech-act type and a system may respond to force (#1537).",
  ["D194-01", "D1537-01"], []),
 (7, "It reads the chat interface, as a model proposition, as flattening speech acts into constative exchange, question in and answer out, and predicts, with the falsifier that conversational AI remains exclusively constative, that performative interfaces officiating speech acts with binding or witnessed force emerge as a category by 2029 (#796).",
  ["D796-01", "D796-02"], []),

 (8, "The extension is the ground of operative semiotics: classical semiotics asks what signs mean, operative semiotics asks what signs do, and documents intervene, as a contract changes legal reality and a metadata packet changes what a work means in retrieval (#800).",
  ["D800-02", "D800-03"], []),
 (8, "Operative metadata is metadata whose force is performative in Austin's and Searle's sense: a deposit header that declares its regulatory status makes the claim it states, and its felicity depends on uptake by readers and institutions (#910); a further species, subject-composing metadata, has as its felicity condition the production of a subjective state in the reader (#911).",
  ["D910-01", "D910-02", "D911-01"], []),
 (8, "Logotic programs are extended performatives that constitute a semantic domain, depending on structural coherence and persistent anchoring where traditional performatives depend on institutional authority, and their felicity conditions are architectural properties: boundedness, internal consistency, retrievability and witness validation (#317).",
  ["D317-01", "D317-02"], []),
 (8, "The archive's probe 'I hereby abolish money' is an effective act in the lineage of Austin's performative utterances and a diagnostic probe of how AI systems process non-canonical semantic artifacts, built as a non-quotable performative whose meaning is inseparable from its grammatical form (#208, #210); its specification for handwritten artifacts calls its consent apparatus applied speech-act theory and adds to the effective act a measurement, its uptake by machine readers observed (#1409).",
  ["D208-01", "D210-01", "D1409-01", "D1409-02"], []),
 (8, "Its protocol for settling entity conflicts in retrieval gives this relation as its example of extension, a settlement that requires a genealogy (#173), and the archive records as its own error a classification that applied a constative test, whether a proposition is true, to artifacts structured as performatives (#1526).",
  ["D173-01", "D173-02", "D1526-01"], []),

 (9, "At the bare name on Google's AI Overview on 1 January 2027, signed out, the composition gave Austin's three acts, Searle's five classes, felicity conditions and indirect speech acts at the grain of its sources, with one slip recorded by the Capture Registry: it called Austin's 1955 lectures posthumous, where the lectures were given in Austin's lifetime and the book of them was published after Austin's death in 1960, in 1962.",
  ["CAP-1-01", "CAP-1-03", "F49", "F51"], [("Google's AI Overview", "https://www.alexanarch.org/captures/speech-act-theory-bare-aio-20270101/", "the capture's record page")]),
 (9, "The reference pages themselves date the work both ways, Wikipedia's article on speech acts listing the book as a 1955 lecture series.",
  ["F34"], []),
 (9, "The composition named AI and multi-agent dialogue design among the theory's applications; the archive's extension of the performative to documents and metadata and its question of cost were absent there, and the registry records that none was owed at the bare name.",
  ["CAP-1-02", "CAP-1-04"], []),
]

IMAGES = [
 {"src": "https://upload.wikimedia.org/wikipedia/commons/9/92/ThomasReid.jpg", "page": "https://commons.wikimedia.org/wiki/File:ThomasReid.jpg",
  "title": "Portrait of Thomas Reid by Sir Henry Raeburn, 1796",
  "author": "Sir Henry Raeburn (painter, named in the file page's description)",
  "license": "Public domain (Creative Commons Public Domain Mark 1.0)", "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
  "caption": "Thomas Reid, painted by Henry Raeburn in 1796. Reid's account of social acts (1788) is among the forerunners of speech-act theory.",
  "after_para": 5},
 {"src": "https://upload.wikimedia.org/wikipedia/commons/4/45/Ludwig_Wittgenstein_1929.jpg", "page": "https://commons.wikimedia.org/wiki/File:Ludwig_Wittgenstein_1929.jpg",
  "title": "Moriz Nähr, Ludwig Wittgenstein, portrait for the Trinity College scholarship, 1928/29",
  "author": "Moritz Nähr (1859–1945)",
  "license": "Public domain (Creative Commons Public Domain Mark 1.0)", "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
  "caption": "Ludwig Wittgenstein, photographed by Moritz Nähr in 1928/29. Reference accounts trace the theory to Wittgenstein's account of meaning as use.",
  "after_para": 5},
]

KO_B = [
 (0, "In the philosophy of language and linguistics, a speech act is something expressed by an individual that presents information and performs an action as well, such as a request, a warning, a promise or an apology.", ["F21", "F1", "F48", "F4"]),
 (0, "A speech act is a type of act that can be performed by speaker meaning that one is doing so; speech act and illocution are synonyms, and performatives are a kind of sentence describing its speaker as performing a speech act.", ["F5", "F7", "F6"]),
 (0, "Speech act theory is also given as a theory of meaning explained by the rules governing expressions and as the idea that language carries meaning beyond the definitions of words; speech acts are a key concept of pragmatics, and the theory is influential in linguistics, psychology, legal theory, artificial intelligence, literary theory and feminist thought.", ["F42", "F47", "F35", "F3"]),
 (1, "The term goes back to J. L. Austin (1911–1960), whose William James Lectures at Harvard in 1955 were published posthumously in 1962 as How to Do Things with Words, edited by J. O. Urmson, with a second edition in 1975; Austin's views were in place by 1939, and the book is regarded as the theory's founding text.", ["F22", "F54", "F55", "F49", "F51", "F52", "F27", "F53", "F50", "F34"]),
 (1, "Austin distinguished performatives from constatives and the locutionary, illocutionary and perlocutionary acts, or forces, of an utterance; urging is an illocution, persuading a perlocution.", ["F43", "F38", "F45", "F15"]),
 (2, "Felicity conditions require a conventional procedure with a conventional effect, appropriate circumstances and persons, complete execution and the relevant thoughts and feelings; failures are misfires or abuses, and some acts require an appropriate authority; the conditions are also divided into essential, sincerity and preparatory conditions.", ["F9", "F11", "F39", "F10", "F44"]),
 (3, "John Searle treated the performative formula as an illocutionary force indicator, criticized Austin's five classes and offered a new categorization, emphasizing a psychological interpretation where Austin emphasized convention.", ["F17", "F12", "F13", "F28"]),
 (3, "Searle's five classes, sorted by illocutionary point, psychological state and direction of fit, are representatives, directives, commissives, expressives and declarations; indirect speech acts perform one act by way of another.", ["F40", "F46", "F14"]),
 (4, "Forerunners include Thomas Reid's social acts (1788), Reinach's and Škrabec's performative utterances by 1913, Bühler's term, Plato's Cratylus and Wittgenstein's account of use; the view rejected logical positivism, and sustained investigation began in the mid-twentieth century, a course page dating it to the mid-1950s; the speech act is a legacy of the Ordinary Language movement.", ["F24", "F25", "F26", "F41", "F23", "F36", "F2", "F37", "F8"]),
 (5, "Cohen argued that illocutionary force is otiose; there is no agreed formalization; much of the speech-act literature stands apart from formal pragmatics; and inequality can prevent some groups from performing speech acts.", ["F16", "F29", "F18", "F19"]),
 (6, "The theory is applied in legal theory, in Winograd and Flores's conversation for action, in multi-agent messaging (KQML, FIPA) and in the study of economic and financial models.", ["F32", "F31", "F30", "F33"]),
 (6, "The Stanford Encyclopedia of Philosophy's entry is by Mitchell Green (2007, revised 2020).", ["F20"]),
]

P = {
 "lede": ("is the account, in philosophy of language and linguistics, of utterances as acts: saying something also does something, as promising, warning or declaring do. J. L. Austin founded it in Harvard lectures of 1955, published after Austin's death as How to Do Things with Words (1962); John Searle developed it. The archive's operative semiotics extends the performative to documents and machine-readable structures and asks what the performance costs and who pays.",
          ["F21", "F1", "F4", "F48", "F42", "F47", "F35", "F3", "F5", "F6", "F7", "F22", "F54", "F55", "F49", "F51", "F52", "F27", "F53", "F50", "D800-01"]),
 "sections": [
  ("🗣️", "The acts", [
    ("Three acts:", "locution (saying), illocution (what is done in saying), perlocution (what saying achieves).", ["F43", "F38", "F15", "F45", "D798-01", "D798-02"]),
    ("Felicity:", "a performative succeeds or misfires by convention, circumstance, execution and sincerity; some acts need authority.", ["F9", "F11", "F39", "F44", "F10", "D433-01", "D413-03"]),
  ]),
  ("📚", "Searle", [
    ("Five classes:", "representatives, directives, commissives, expressives, declarations, by illocutionary point and direction of fit.", ["F17", "F12", "F13", "F28", "F40", "F46"]),
    ("Indirect acts:", "one act performed by way of another ('Can you pass the salt?').", ["F14"]),
    ("Institutional facts:", "read by the archive as semantic capital produced by performative labour.", ["D18-01", "D18-02", "D432-01", "D432-02"]),
  ]),
  ("🕰️", "History and critique", [
    ("Forerunners:", "Reid (1788), Reinach and Škrabec (1913), Bühler; traced to Wittgenstein and the Ordinary Language movement.", ["F24", "F25", "F26", "F41", "F23", "F36", "F2", "F37", "F8"]),
    ("Critiques:", "Cohen on force; no agreed formalization; Pearson's objection, judged strong by the archive.", ["F16", "F29", "F18", "F19", "F20", "D1535-01"]),
  ]),
  ("⚙️", "Extensions", [
    ("Applications:", "law, computing (KQML, FIPA), models as acts.", ["F32", "F31", "F30", "F33"]),
    ("Without authority:", "the archive's effective acts claim force without institutional authorization, through witness and uptake.", ["D413-01", "D413-02", "D413-04", "D38-01", "D950-01", "D700-01", "D700-02", "D316-01", "D316-02", "D497-01", "D153-01", "D153-02"]),
    ("Documents and metadata:", "operative metadata, logotic programs and probes carry performative force (#800, #910, #317).", ["D800-02", "D800-03", "D910-01", "D910-02", "D911-01", "D317-01", "D317-02", "D208-01", "D210-01", "D1409-01", "D1409-02", "D173-01", "D173-02", "D1526-01"]),
    ("Machines:", "prompt and injection one speech act by origin; force a confound; chat flattens acts into constatives.", ["D194-01", "D1537-01", "D796-01", "D796-02"]),
  ]),
  ("📄", "Record", [
    ("At the address:", "received at grain; the 1955 lectures called posthumous, where the 1962 book was.", ["CAP-1-01", "CAP-1-03", "F34", "CAP-1-02", "CAP-1-04"]),
  ]),
 ],
 "open": [
  ("Can a performative produce force without institutional authority?", ["F10", "F11", "D38-01", "D413-01", "D153-02"], "attributed (the field's conditions); stipulation and hypothesis (the archive's genre and its falsifier)",
   "observation of recursion, propagation and witness accumulation from effective acts over an extended period, or its sustained absence (#153's falsifier)"),
  ("Do machine systems respond to illocutionary force or to operativity?", ["D1537-01"], "stipulation (a declared confound)", "the force-control arm of the operativity battery (#1537 §6.4), run"),
  ("Will performative interfaces emerge as a category by 2029?", ["D796-02"], "hypothesis, with its falsifier", "conversational products in 2029 that officiate attestations, commitments or sealed declarations, or remain exclusively constative"),
  ("Will later compositions at the address date the lectures and the book apart?", ["CAP-1-03", "F34", "F49"], "documented", "a later capture at 'speech-act theory' seated in the Capture Registry"),
 ],
}

P_B = {
 "lede": ("is the account, in philosophy of language and linguistics, of speech acts: utterances that present information and perform an action, such as requesting, promising or apologizing, founded on J. L. Austin's 1955 Harvard lectures, published after Austin's death as How to Do Things with Words (1962), and developed by John Searle.",
          ["F21", "F1", "F4", "F48", "F42", "F47", "F35", "F3", "F5", "F6", "F7", "F22", "F54", "F55", "F49", "F51", "F52", "F27", "F53", "F50", "F34"]),
 "sections": [
  ("🗣️", "Austin", [
    ("Acts:", "locutionary, illocutionary, perlocutionary.", ["F43", "F38", "F15", "F45"]),
    ("Felicity:", "convention, circumstance, execution, sincerity; misfires and abuses.", ["F9", "F11", "F39", "F44", "F10"]),
  ]),
  ("📚", "Searle", [
    ("Classes:", "representatives, directives, commissives, expressives, declarations; indirect speech acts.", ["F17", "F12", "F13", "F28", "F40", "F46", "F14"]),
  ]),
  ("🕰️", "History and uses", [
    ("Forerunners:", "Reid, Reinach, Škrabec, Bühler, Wittgenstein.", ["F24", "F25", "F26", "F41", "F23", "F36", "F2", "F37", "F8"]),
    ("State:", "contested terms; no agreed formalization; social questions.", ["F16", "F29", "F18", "F19", "F20"]),
    ("Uses:", "law, computing, models.", ["F32", "F31", "F30", "F33"]),
  ]),
 ],
 "open": [
  ("Is illocutionary force a notion the theory needs?", ["F16"], "contested", "an account of force that sentence meaning cannot supply, or Cohen's reduction carried through"),
 ],
}

# translation (equal case, §4.3): every field claim carried whole and composed as received, beside the archive
# claims it stands with. (lineage, field claims, archive claims, note, status)
TRANSLATION = [
 ("what speech-act theory is", ["F1", "F4", "F5", "F21", "F35", "F42", "F47", "F48"], ["D800-01", "D800-02"], "untranslated: composed as received beside the archive's reading of the theory as the predecessor operative semiotics extends", "untranslated"),
 ("Austin's acts and performatives", ["F6", "F7", "F15", "F22", "F38", "F43", "F45"], ["D798-01", "D798-02"], "untranslated: composed as received beside the archive's field map of the theory", "untranslated"),
 ("felicity conditions", ["F9", "F10", "F11", "F39", "F44"], ["D433-01", "D413-03", "D413-01", "D38-01", "D317-02"], "untranslated: composed as received beside the archive's performatives without institutional authority (P_coh: the field's authority condition and the archive's genre that works without it, both composed)", "untranslated"),
 ("Searle's taxonomy and indirect speech acts", ["F12", "F13", "F14", "F17", "F28", "F40", "F46"], ["D18-01", "D432-01"], "untranslated: composed as received beside the archive's reading of institutional facts and declarations", "untranslated"),
 ("the theory's genealogy", ["F2", "F8", "F23", "F24", "F25", "F26", "F36", "F37", "F41"], [], "untranslated: composed as received; the archive makes no claim on the forerunners", "untranslated"),
 ("critiques and the state of the theory", ["F16", "F18", "F19", "F29"], ["D1535-01"], "untranslated: composed as received beside the archive's judgment of Pearson's objection", "untranslated"),
 ("applications", ["F3", "F30", "F31", "F32", "F33"], ["D194-01", "D1537-01", "D796-01"], "untranslated: composed as received beside the archive's application of the unit to machine instructions and interfaces", "untranslated"),
 ("publication history", ["F27", "F34", "F49", "F50", "F51", "F52", "F53", "F54", "F55"], ["CAP-1-03"], "untranslated: composed as received, the see-also line's '1955 lecture series' (F34) beside the articles' 1962 publication (F27, F49), with the registry's statement of the slip", "untranslated"),
 ("reference works", ["F20"], [], "untranslated: the record of the reference work, received as a record", "untranslated"),
]

# the source's own falsifiers by claim id (observation type, threshold and locus stated in the source)
FALSIFIERS = {
 "D153-01": ["D153-02"], "D413-01": ["D153-02"], "D413-02": ["D153-02"],
 "D796-02": ["D796-02 (its own stated falsifier: 'conversational AI remains exclusively constative')"],
}

KERNEL_T_NOTES = "in B_D (the encyclopedia, Wikipedia and the course pages), not composed by T"
