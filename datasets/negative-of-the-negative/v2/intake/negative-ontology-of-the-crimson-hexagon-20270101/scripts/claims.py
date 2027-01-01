"""Claim ledgers of the /non row negative-ontology-of-the-crimson-hexagon (2027-01-01): the field (B_D, the nine
cards of T; B_R, Wikipedia's absence, Wikidata unreachable, the entity's own pages), the ranked pool B_O (none
recorded), the archive (deposits, CAP), T's claims and the corrective exhibit N. Every quote is checked by
build_row.py against its saved text, the transcript, the deposit text or the registry. Adapted from the
operative-semiotics intake (2026-12-31), itself adapted from longinus-on-the-sublime (2026-11-17)."""

IN = "datasets/negative-of-the-negative/v2/intake/negative-ontology-of-the-crimson-hexagon-20270101/"
SLUG_ENTRY = "negative-ontology-crimson-hexagon-aio-20261004"   # the address's registry entry (ADDR-a3a9e8cab720)
SLUG_T = "negative-ontology-crimson-hexagon-aio-20261004"       # T: the entry itself (OBS-cdc5ddf03144); no nested observations
RAW_T = "rebuild/capture-registry/intake-20261004-negative-ontology-crimson-hexagon-aio/paste-20261004-0111.txt"
SLUG_MEANING = "negative-ontology-crimson-hexagon-meaning-aio-20261004"
SLUG_ESSAY = "negative-ontology-crimson-hexagon-essay-aio-20261004"
SLUG_N = "negative-ontology-alexanarch-aio-20260922"
SLUG_HF = "leesharks-hf-datasets-negative-of-the-negative-aimode-20260917"
SLUG_GPT = "negative-of-the-negative-ask-chatgpt-20261012"
SLUG_NW = "nonwiki-aio-20261112"

PASTE = "the card as pasted (site, title, snippet), saved from the capture's raw paste"
NOT_FOUND = "not found by its title and site (two web searches, 2027-01-01); no request made, so no refusal to record; the pasted snippet stands as its only text (§3.1(a))"

# ---- field sources -------------------------------------------------------------------------------------------
# id, origin, pool, card label, kind, files (saved text), fetch ids, title_only, role
SOURCES = [
    ("B1", "card", "B_D", "Medium·Lee Sharks — \"AI Fucking Lies. Capital\" (card 1)",
     "the author's Medium copy of #1643, AI Fucking Lies (27 September 2026); " + NOT_FOUND + "; the work itself is the archive's deposit #1643, read in A",
     ["B1-card-paste.txt"], [], False, "card 1; archive-controlled (the author's own surface)"),
    ("B2", "card", "B_D", "www.machinemediation.org — \"Visual Schemas — Crimson Hexagonal Archive | MMRS\" (card 2)",
     "the MMRS page of #1031, the blog image corpus, fetched 2027-01-01 (the schema list loads by script: the page text reads 'Loading...'; the card snippet stands for its first item)",
     ["B2-machinemediation-schemas.txt", "B2-card-paste.txt"], ["B2-machinemediation-schemas"], False, "card 2; archive-controlled"),
    ("B3", "card", "B_D", "Literature Stack Exchange — \"What does the \\\"crimson hexagon\\\" represent in \\\"The Library of Babel\\\"?\" (card 3)",
     "question 991 and its accepted answer (answer 996, CC BY-SA 4.0), read through the Stack Exchange API by title and site (one request each), 2027-01-01",
     ["B3-lse-api-search.txt", "B3-lse-api-answers.txt", "B3-card-paste.txt"], ["B3-lse-api-search", "B3-lse-api-answers"], False, "card 3; the Borges sense"),
    ("B4", "card", "B_D", "www.crimsonhexagonal.org — \"Crimson Hexagonal Archive — Governed Operating Surface\" (card 4)",
     "the archive's interface home, fetched 2027-01-01 (the body lists the network; the card snippet is the page's meta description, not in the extracted body text, and stands as pasted)",
     ["B4-crimsonhexagonal-home.txt", "B4-card-paste.txt"], ["B4-crimsonhexagonal-home"], False, "card 4; archive-controlled"),
    ("B5", "card", "B_D", "Actualized.org — \"Žižek's Negative Ontology\" (card 5)",
     "a forum thread (posted 6 April 2025); " + NOT_FOUND, ["B5-card-paste.txt"], [], True, "card 5; the philosophical sense of the name"),
    ("B6", "card", "B_D", "PhilArchive — \"The Anti-Ontology Hypothesis (AOH)\" (card 6)",
     "a PhilArchive paper; " + NOT_FOUND, ["B6-card-paste.txt"], [], True, "card 6; the philosophical sense of the name"),
    ("B7", "card", "B_D", "Stanford University — \"The Library of Babel\" (card 7)",
     "Borges's story in an English translation on a Stanford course page (web.stanford.edu/class/history34q), fetched 2027-01-01",
     ["B7-stanford-library-of-babel.txt", "B7-card-paste.txt"], ["B7-stanford-library-of-babel"], False, "card 7; the Borges sense (the story)"),
    ("B8", "card", "B_D", "The Evergreen State College — \"Borges: The Library of Babel [pdf]\" (card 8)",
     "the story as a course PDF; " + NOT_FOUND + "; one lineage with B7 (the same story, another copy)", ["B8-card-paste.txt"], [], True, "card 8; the Borges sense (the story)"),
    ("B9", "card", "B_D", "huggingface.co — \"leesharks/spam-technicians · Datasets at Hugging Face\" (card 9)",
     "the dataset's Hub page (card and viewer preview), fetched 2027-01-01; the argument-as-dataset of #1611–#1613 (built 2026-09-15)",
     ["B9-hf-spam-technicians.txt", "B9-card-paste.txt"], ["B9-hf-spam-technicians"], False, "card 9; archive-controlled; the one card that states a claim of the entity"),
    ("B10", "wikipedia", "B_R", "Wikipedia — no article 'Negative ontology' (HTTP 404); full-text search for \"negative ontology of the crimson hexagon\": no results; the search for \"negative ontology\" refused (HTTP 429)",
     "the record of the article's absence and of the search (§3.1(a))", ["BR-wikipedia-search.txt"],
     ["BR-wikipedia-negative-ontology", "BR-wikipedia-search", "BR-wikipedia-search2"], False, "B_R: Wikipedia's absence, recorded with the search"),
    ("B11", "own_page", "B_R", "Wikidata — search 'negative ontology' (HTTP 429, unreachable)",
     "wbsearchentities, one request with the row's agent string, refused; not retried", [], ["BR-wikidata-search"], True, "B_R: Wikidata unreachable; no claim"),
    ("B12", "own_page", "B_R", "Hugging Face — leesharks/negative-of-the-negative (the entity's inverse projection, its dataset card)",
     "the dataset card as rendered on the Hub, fetched 2027-01-01 (counts 'as of 2027-01-01')", ["BR-hf-negative-of-the-negative.txt"], ["BR-hf-negative-of-the-negative"], False,
     "B_R: the entity's own page (the dataset #1611 §6 proposed); not surfaced by T"),
    ("B13", "own_page", "B_R", "alexanarch.org/non/about/ — NonWiki, status, method and procedure (the v2 surface of the negative of the negative)",
     "fetched 2027-01-01", ["BR-nonwiki-about.txt"], ["BR-nonwiki-about"], False, "B_R: the entity's own page (the v2 projection); not surfaced by T"),
]

W1 = "card of the capture, 2026-10-04 (work dated September 2026)"
W2 = "page fetched 2027-01-01 (surface observed 2026-07-13); card 2026-10-04"
W3 = "question 2017-01-25, answer edited 2024-11-08; read 2027-01-01"
W4 = "page fetched 2027-01-01; card 2026-10-04"
W5 = "card of the capture, 2026-10-04 (thread posted 2025-04-06)"
W6 = "card of the capture, 2026-10-04"
W7 = "the story (1941), this translation on the course page; fetched 2027-01-01"
W9 = "dataset built 2026-09-15; page fetched 2027-01-01"
W10 = "404 and search of 2027-01-01"
W12 = "card as of 2027-01-01 (premise since 2026-09-14; version 2 added 2026-10-08)"
W13 = "page fetched 2027-01-01"

# id, source, locus, quote, claim, modality, kind, kernel, const, lineage, date
FIELD = [
    ("F1", "B1", "card title and snippet", "AI Fucking Lies. Capital-alignment explains why, and why… | by Lee Sharks | Sep, 2026 | Medium",
     "an essay by Lee Sharks, AI Fucking Lies (September 2026), on Medium", "documented", "attribution", True, False, "the archive, as the cards present it", W1),
    ("F2", "B2", "page head", "Visual Schemas — Crimson Hexagonal Archive | MMRS",
     "the MMRS page of the archive's visual schemas", "documented", "fact", True, False, "the archive, as the cards present it", W2),
    ("F3", "B2", "page body", "The Complete Blog Image Corpus — Five-Part Interlinked Dataset",
     "the schemas page as the blog image corpus, deposit #1031", "documented", "fact", False, False, "the archive, as the cards present it", W2),
    ("F4", "B2", "card snippet", "VISUAL SCHEMA — SHADOW WATER GIRAFFE 2025-12-10",
     "its first schema, Shadow Water Giraffe (2025-12-10)", "documented", "fact", False, False, "the archive, as the cards present it", W2),
    ("F5", "B2", "page byline", "Rebekah Cranes, ed. · Lee Sharks · ORCID · Crimson Hexagonal Archive",
     "edited by Rebekah Cranes; Lee Sharks; the archive", "documented", "attribution", False, False, "the archive, as the cards present it", W2),
    ("F6", "B3", "question (Benjamin)", "which has its own meaning as an almost soul-consuming wish. However, so much of this short story is analogous to and symbolism for real-world objects.",
     "the question: what the crimson hexagon represents in Borges's story", "documented", "interpretation", False, False, "the crimson hexagon in Borges's story", W3),
    ("F7", "B3", "accepted answer (Standback)", "The Crimson Hexagon, mentioned so briefly, is given as the object the Purifiers are seeking. So, we need to understand it as the object that destructive ideologues are after.",
     "the room as the object the Purifiers seek", "interpretation", "interpretation", True, False, "the crimson hexagon in Borges's story", W3),
    ("F8", "B3", "accepted answer (Standback)", "the Crimson Hexagon is imagined as an utter exception to that, breaking every single rule of the world as we understand it.",
     "the room as an utter exception to the Library's rules", "interpretation", "interpretation", False, False, "the crimson hexagon in Borges's story", W3),
    ("F9", "B3", "accepted answer (Standback); card snippet", "This Crimson Hexagon also stands in contrast to the next idea Borges brings: the Man of the Book.",
     "the room set against the Man of the Book", "interpretation", "interpretation", False, False, "the crimson hexagon in Borges's story", W3),
    ("F10", "B4", "card snippet (the page's description)", "The Crimson Hexagon is a poem that takes place in the summarizer. It is not resident in these documents and not resident in the",
     "the Crimson Hexagon as a poem that takes place in the summarizer", "stipulation", "definition", True, True, "the archive, as the cards present it", W4),
    ("F11", "B4", "page head", "Crimson Hexagonal Archive — Network",
     "the interface lists the archive's network: the archive, framework sites, heteronym institutions, allied sites, machine entry", "documented", "fact", False, False, "the archive, as the cards present it", W4),
    ("F12", "B5", "card snippet", "To understand Žižek, you have to abandon the idea that metaphysics is about finding",
     "a forum thread on Žižek's negative ontology", "attributed", "interpretation", True, False, "negative ontology, the philosophical sense", W5),
    ("F13", "B6", "card snippet", "The anti-ontological hypothesis (AOH) challenges traditional ontological frameworks by proposing that some entities do not exist in an intrinsic, indep",
     "the anti-ontology hypothesis: some entities do not exist intrinsically", "stipulation", "definition", True, False, "negative ontology, the philosophical sense", W6),
    ("F14", "B7", "the story, opening", "The universe (which others call the Library) is composed of an indefinite and perhaps infinite number of hexagonal galleries",
     "the Library: an indefinite and perhaps infinite number of hexagonal galleries", "documented", "fact", True, False, "the crimson hexagon in Borges's story", W7),
    ("F15", "B7", "the story", "They were urged on by the delirium of trying to reach the books in the Crimson Hexagon: books whose format is smaller than usual, all-powerful, illustrated and magical.",
     "the Purifiers urged on by the delirium of reaching the books of the Crimson Hexagon", "documented", "fact", True, True, "the crimson hexagon in Borges's story", W7),
    ("F16", "B7", "the story", "On some shelf in some hexagon (men reasoned) there must exist a book which is the formula and perfect compendium of all the rest: some librarian has gone through it and he is analogous to a god.",
     "the superstition of the Man of the Book", "documented", "fact", False, False, "the crimson hexagon in Borges's story", W7),
    ("F17", "B7", "the story", "I have wandered in search of a book, perhaps the catalogue of catalogues",
     "the narrator's search for the catalogue of catalogues", "documented", "fact", False, False, "the crimson hexagon in Borges's story", W7),
    ("F18", "B8", "card snippet", "The universe (which others callthe Library) is composed of an indefinite, perhaps infinite number of hexagonal galleries.",
     "the story's opening (another copy)", "documented", "fact", True, False, "the crimson hexagon in Borges's story", W6),
    ("F19", "B9", "claims, C-BLEED-AS-ENTRY", "Negative bleed read on the ontology is the trace of entry: content in, source out is the same fact as 'the thing has entered and is not yet recognised'.",
     "negative bleed read on the ontology as the trace of entry", "interpretation", "interpretation", True, True, "negative bleed", W9),
    ("F20", "B9", "claims, C-DATASET-NOT-READ", "The negative-of-the-negative dataset, keyed at the concept where flattening occurs, will be typed by its nearest existing type and not read.",
     "the prediction: the dataset will be typed by its nearest existing type and not read", "hypothesis", "prediction", True, False, "its registered tests", W9),
    ("F21", "B9", "claims, C-THESIS", "A source-admission ontology becomes damaged when a proxy for epistemic standing substitutes for the judgment it was introduced to approximate, especially where evidence capable of correcting the proxy must first pass through the proxy itself.",
     "the thesis of the cluster: a source-admission ontology damaged by a proxy for standing", "hypothesis", "interpretation", False, False, "its revisions", W9),
    ("F22", "B9", "claims, C-CRITERION", "can evidence from the misrepresented object revise the representation that misrepresented it? Where it can, the ontology can be wrong and find out; where it cannot, it can only be scored.",
     "the criterion: can evidence from the misrepresented object revise the representation", "stipulation", "definition", False, False, "its registered tests", W9),
    ("F23", "B9", "card, What this is", "The documents — EA-MIRROR-01 (What Not Reading Did to Its Own Ontology), the fleet topology report of 2026-09-15, #1612 (What Enters Composition Through the Cards, AXN:069D), #1611 (The Negative of the Negative, AXN:069B), and the records they cite — survive here only as provenance",
     "the dataset translates #1611–#1613 and the topology report out of prose", "documented", "fact", False, False, "its revisions", W9),
    ("F24", "B9", "card, What a consumer can ask", "C-ADMITTED-LIKE-FLEET is falsified_in_test, superseded by C-TOPOLOGY-DISCRIMINATES, with T-VF-VA run and its result evidence attached.",
     "one claim of the cluster falsified by its own test and superseded", "documented", "fact", False, False, "its revisions", W9),
    ("F25", "B10", "search result", "There were no results matching the query.",
     "Wikipedia holds no article 'Negative ontology' and no page with the phrase 'negative ontology of the crimson hexagon'", "documented", "fact", True, False, "the reference works", W10),
    ("F26", "B12", "card, What this is", "A dataset of edges, keyed by the general concept a composer would receive without the archive's name attached.",
     "the dataset: edges keyed by the general concept", "stipulation", "definition", True, True, "the negative of the negative", W12),
    ("F27", "B12", "card, What this is", "It is the inverse projection of a speculated representation: 37 rows, 173 key strings, 109 typed edges, 8 rows with both measurement arms and 16 with one, as of 2027-01-01.",
     "the inverse projection of a speculated representation; its counts as of 2027-01-01", "documented", "fact", False, False, "the negative of the negative", W12),
    ("F28", "B12", "card, The premise", "The composition layer holds a negative ontological representation of the archive with a particular shape: the archive's claims compose at full depth when the entity is named in the address and not at all when it is not",
     "the premise's first assumption: the negative ontological representation and its shape", "hypothesis", "definition", True, True, "what it is", W12),
    ("F29", "B12", "card, The premise", "None of the three is established. The first is one generative model of a measured asymmetry",
     "none of the three assumptions established; the first one generative model of a measured asymmetry", "self-description", "fact", True, False, "its standing as a model", W12),
    ("F30", "B12", "card, How it tests them", "The dataset is therefore an intervention with a pre-registered observable, not evidence that the representation it inverts exists.",
     "an intervention with a pre-registered observable", "stipulation", "fact", False, False, "its registered tests", W12),
    ("F31", "B12", "card, What it is not", "It generates nothing.",
     "the dataset generates nothing", "self-description", "fact", False, False, "the negative of the negative", W12),
    ("F32", "B12", "card, Version 2", "The second version of the procedure, EA-NEGONT-02, keys the work to an entity before the address at which it is sought and composes each entity three ways",
     "version 2: entity-keyed, each entity composed three ways", "documented", "fact", False, False, "its revisions", W12),
    ("F33", "B13", "head", "Public knowledge of an entity, constructed before the addresses at which it is found, and composed three ways",
     "NonWiki: public knowledge of an entity composed three ways", "stipulation", "definition", True, False, "its revisions", W13),
    ("F34", "B13", "head", "Nothing on /non is a frozen measurement.",
     "nothing on /non is a frozen measurement", "self-description", "fact", False, False, "its revisions", W13),
]

# the ranked pool B_O: the raw paste records no ordinary results beneath the composition (recorded, never evidence)
B_O = []
B_O_NOTE = ("The raw paste (paste-20261004-0111.txt) holds the composition and its nine cards and nothing after them; no ordinary results, "
            "no 'People also ask', no organic field were pasted or recorded. B_O is empty and 'ranked, not composed' cannot be read at this address (v0.11 §3.1, §6.2). "
            "The counterparts 'meaning' and 'essay' were entered from a People Also Search For box under an organic result (the registry's route note), which is recorded and not transcribed.")

# T's claims (the registry's transcript string)
T_CLAIMS = [
    ("T1-1", "frame", "The concept of a negative ontology of the Crimson Hexagon intersects two primary domains: the fictional lore of Jorge Luis Borges’s literature and modern adversarial data philosophy regarding Artificial Intelligence.", "no chip"),
    ("T1-2", "split", "Depending on the context of your query, this phrase refers to either a system of absence within a massive computational archive or the inherent paradox of an impossible space in literary philosophy.", "no chip"),
    ("T1-3", "the archive", "the Crimson Hexagonal Archive (curated by figures like Lee Sharks) is a metadata environment and \"Capture Registry\" that tracks where Large Language Models \"lie\" or hallucinate when summarizing information they do not actually possess.", "no chip"),
    ("T1-4", "negative ontology, archive sense (1)", "Defining an entity not by what data it contains, but by the \"shadow spaces,\" \"bleed reads,\" and empty gaps left behind by computational exhaustion.", "no chip"),
    ("T1-5", "negative ontology, archive sense (2)", "Treating errors, hallucinations, and missing source data as physical, structural realities rather than mere bugs. The archive builds an intentional topology around what AI substitutes away or invents out of nothing.", "no chip"),
    ("T1-6", "the Borges context", "the universe is a seemingly infinite labyrinth of hexagonal rooms containing all possible combinations of letters.", "no chip"),
    ("T1-7", "the Crimson Hexagon", "The Crimson Hexagon is a legendary, whispered-about sector rumored to hold smaller, all-powerful, magical books that serve as a perfect compendium or justification for existence.", "no chip"),
    ("T1-8", "negative ontology, Borges sense (1)", "The Crimson Hexagon functions as a \"structured void.\" It is an enticing but fundamentally unreachable goal used by zealots to justify destruction.", "no chip"),
    ("T1-9", "negative ontology, Borges sense (2)", "Its ontology is \"negative\" because it only exists in the minds of the librarians as a lack—a missing center of gravity that drives their endless, agonizing search.", "no chip"),
    ("T1-10", "table", "A managed metadata environment tracking AI hallucinations.\tA mythical, forbidden sector of an infinite library.", "no chip"),
    ("T1-11", "table", "Tracing the data that is deleted, missing, or falsified by algorithms.\tThe agonizing absence of an ultimate book of meaning.", "no chip"),
    ("T1-12", "table", "Catching systems lying about what they \"know\".\tDriving the inhabitants of the universe to madness and search.", "no chip"),
    ("T1-13", "closer", "I can unpack the exact technical or philosophical mechanics depending on which path you are mapping out!", "content replaced by use"),
]

# ---- archive ledger (deposits) ---------------------------------------------------------------------------------
# id, dep, locus, quote, claim, kind, modality, strata, kernel, lineage
ARCH = [
    # #1611, the defining paper
    ("D1611-01", 1611, "§0", "What is modelled is the exclusion of a representation of a phenomenon.",
     "the object: the exclusion of a representation of a phenomenon", "definition", "stipulation", ["D"], True, "what it is"),
    ("D1611-02", 1611, "§0", "the Crimson Hexagon is represented in the composition layer as an entity whose claims compose at full depth when the entity is named in the address and compose not at all when it is not.",
     "the scope's shape: depth when the entity is named, nothing when it is not", "definition", "hypothesis", ["D"], True, "what it is"),
    ("D1611-03", 1611, "§0", "This is a negative representation at the level of the ontology: the concept node carries a default that excludes the archive, the entity node carries the archive whole, and the edges run from entity to concept only.",
     "a negative representation at the level of the ontology: concept node, entity node, edges from entity to concept only", "definition", "hypothesis", ["D"], True, "what it is"),
    ("D1611-04", 1611, "§0", "Every claim the archive makes on a general concept is preserved under the operator *true within alexanarch* and nothing distributes out of it.",
     "claims preserved under the operator 'true within alexanarch'", "definition", "hypothesis", ["D"], False, "what it is"),
    ("D1611-05", 1611, "§0 (levels)", "Negative ontological scope is one generative model of that asymmetry, and the tests in this notebook are framed as model discrimination, not confirmation.",
     "the scope one generative model of an observed asymmetry; tests framed as model discrimination", "fact", "self-description", ["D"], True, "its standing as a model"),
    ("D1611-06", 1611, "§0 (levels)", "Nothing here bears on any search provider's internals.",
     "no claim on any provider's internals", "fact", "self-description", ["D"], False, "its standing as a model"),
    ("D1611-07", 1611, "§0 (levels)", "The notebook is built on three levels, and every sentence below belongs to one of them.",
     "three levels: observed, model-implied, assumed for dollar harm", "definition", "stipulation", ["D"], False, "its standing as a model"),
    ("D1611-08", 1611, "§1", "The negative representation reifies every claim into a statement about e — e holds-that (c, p) — and leaves c carrying nothing from e.",
     "every claim reified into a statement about e", "definition", "hypothesis", ["D"], True, "what it is"),
    ("D1611-09", 1611, "§1", "The graph's own vocabulary for such an operator is the narrative-universe qualifier",
     "the graph's own vocabulary for the operator: the narrative-universe qualifier, the sort for scoped worlds", "interpretation", "interpretation", ["D"], False, "what it is"),
    ("D1611-10", 1611, "§1", "this is a fourth: scope. The assertion survives intensionally and has no extension.",
     "against apophasis, privation and otherness, a fourth shape of negation: scope", "definition", "stipulation", ["D"], True, "what it is"),
    ("D1611-11", 1611, "§1a", "Under the scope each of these is reified with the claims: the function becomes a description of a function held at e.",
     "the functions reified: a function becomes a description of a function", "definition", "hypothesis", ["D"], False, "what the scope does"),
    ("D1611-12", 1611, "§1b", "Nothing at c is ever evaluated, because the evaluation would have to compose the method at c, and the method lives at e.",
     "the scope a prior applied before evaluation", "interpretation", "hypothesis", ["D"], False, "what the scope does"),
    ("D1611-13", 1611, "§1b", "Convergent discovery therefore cannot lift the prior; it produces an unlinked duplicate beside the scoped original",
     "convergence lands as duplication", "interpretation", "hypothesis", ["D"], False, "what the scope does"),
    ("D1611-14", 1611, "§1c", "Under the scope a new type τ is held at e as a description of a type, and Θ does not gain τ.",
     "type foreclosure: a new type held as a description of a type", "interpretation", "hypothesis", ["D"], False, "what the scope does"),
    ("D1611-15", 1611, "§1d", "The excluded set is exactly X_H. It is not a set of documents",
     "the excluded set: the cross compositions X_H, not documents", "definition", "stipulation", ["D"], False, "what the scope does"),
    ("D1611-16", 1611, "§1d", "the scope negates the capacity while leaving every actuality in place.",
     "the privation located: a capacity negated, every actuality in place", "interpretation", "hypothesis", ["D"], False, "what the scope does"),
    ("D1611-17", 1611, "§1e", "Entrance to the awareness space — the state in which deliberating a retool could even begin — is what the scope slows.",
     "the scope slows entrance to awareness", "interpretation", "hypothesis", ["D"], False, "what the scope does"),
    ("D1611-18", 1611, "§1e", "The hexagon loses the world as much as the world loses the hexagon.",
     "the channel runs both ways", "interpretation", "interpretation", ["D"], False, "what the scope does"),
    ("D1611-19", 1611, "§1f", "the cost of excluding a better representation is the part of the phenomenon that the graph then cannot represent.",
     "the cost stated in the phenomenon", "definition", "stipulation", ["D"], True, "the cost, in the phenomenon"),
    ("D1611-20", 1611, "§1f", "The exclusion of R_H at *operative semiotics* is therefore the exclusion of the representation under which the exclusion is itself an event with a cost.",
     "at operative semiotics the excluded representation is the one under which exclusion is an event with a cost", "interpretation", "interpretation", ["D", "R"], False, "the cost, in the phenomenon"),
    ("D1611-21", 1611, "§1f", "the phenomenon includes the representing system. The exclusion is self-blinding.",
     "the phenomenon includes the representing system; the exclusion self-blinding", "interpretation", "hypothesis", ["D"], False, "the cost, in the phenomenon"),
    ("D1611-22", 1611, "§1g", "It fills it with the nearest admissible substitute, and the substitution deforms the domain.",
     "negative bleed: the composition fills the slot with the nearest admissible substitute and deforms the domain", "definition", "hypothesis", ["D"], True, "negative bleed"),
    ("D1611-23", 1611, "§1g", "What is observed is a co-occurrence: retrieved-but-uncomposed lineage beside distortion of adjacent domain content, in the same frame.",
     "bleed observed as co-occurrence", "fact", "documented", ["D"], False, "negative bleed"),
    ("D1611-24", 1611, "§1g", "the seated record has the treated arm five times and the control arm not at all.",
     "the treated arm five times, the control arm not run", "fact", "documented", ["D"], False, "negative bleed"),
    ("D1611-25", 1611, "§2", "What separates R2 from R3 is not in the seated set yet.",
     "R2 (retrieved, excluded downstream) and R3 (the scope) not separated by the seated set", "fact", "self-description", ["D"], True, "its standing as a model"),
    ("D1611-26", 1611, "§5.1", "in dollars the text basis is cheap",
     "the text basis of the dollar toy is cheap", "fact", "documented", ["D"], False, "the cost, in the phenomenon"),
    ("D1611-27", 1611, "§5.4", "The cost of excluding that is denominated in what it would have read",
     "the right denomination: what the excluded reading would have read", "definition", "stipulation", ["D"], False, "the cost, in the phenomenon"),
    ("D1611-28", 1611, "§5", "Not established by any of this, and not needed: who set the scope, or why. The operator and its outline are the mechanics.",
     "who set the scope or why not established and not needed; the operator and its outline are the mechanics", "fact", "self-description", ["D"], True, "its standing as a model"),
    ("D1611-29", 1611, "§6", "The inverse projection is a dataset whose rows are exactly those edges and those functions, keyed by the concept string or the function's untied form rather than the entity",
     "the negative of the negative: the inverse projection, a concept-keyed dataset", "definition", "stipulation", ["D"], True, "the negative of the negative"),
    ("D1611-30", 1611, "§6 seating rule", "the dataset's own success condition is the pair moving",
     "the dataset's success condition: the tied/untied pair moving", "prediction", "hypothesis", ["D"], False, "its registered tests"),
    ("D1611-31", 1611, "§6 seating rule", "it is an intervention, not evidence",
     "the dataset an intervention, not evidence", "fact", "self-description", ["D"], False, "the negative of the negative"),
    ("D1611-32", 1611, "§7.3", "S2 is the floor the measurements already establish",
     "scenario S2 the floor the measurements establish", "interpretation", "interpretation", ["D"], False, "the cost, in the phenomenon"),
    ("D1611-33", 1611, "§8", "Until the first is run, R2 is not eliminated; until the second is run, negative bleed is a pattern and not a cause.",
     "two controls owed: matched-entity and absent-lineage", "falsification", "stipulation", ["D"], True, "its registered tests"),
    # #1612
    ("D1612-01", 1612, "§3", "The asymmetry #1611 built on twelve captures holds across the carded record and does not move between months.",
     "the asymmetry holds across the carded record", "fact", "documented", ["D"], True, "its revisions"),
    ("D1612-02", 1612, "§3", "Neither movement requires a partition to explain it; both are what the profile can see.",
     "the movements explained without a partition", "interpretation", "interpretation", ["D"], True, "its revisions"),
    # #1613
    ("D1613-01", 1613, "§3", "The conjecture is false as stated, and the notebook records that it is.",
     "the topology conjecture false as stated", "fact", "documented", ["D"], True, "its revisions"),
    ("D1613-02", 1613, "§5", "The non-updating price of #1611 is this barrier, relocated from the excluded party to the ontology, and scoped to the sources on the wrong side of the prior.",
     "#1611's non-updating price relocated as a source-relative update barrier", "interpretation", "hypothesis", ["D"], True, "its revisions"),
    ("D1613-03", 1613, "§6", "The negative-of-the-negative dataset was built as exactly that text, keyed at the concept where flattening occurs; the model's prediction is that it will be typed by its nearest existing type and not read.",
     "the dataset's predicted reception: typed by its nearest existing type and not read", "prediction", "hypothesis", ["D"], False, "its registered tests"),
    ("D1613-04", 1613, "§7", "a positive result falsifies the barrier for that address",
     "the gate-reception test: a positive result falsifies the barrier for that address", "falsification", "stipulation", ["D"], False, "its registered tests"),
    ("D1613-05", 1613, "§11", "And negative bleed, read from this side, is the trace of entry",
     "negative bleed reread as the trace of entry", "interpretation", "interpretation", ["D"], False, "negative bleed"),
    ("D1613-06", 1613, "§8a", "Nothing about intent; the operation is the same whether anyone meant it.",
     "nothing about intent", "fact", "self-description", ["D"], False, "its standing as a model"),
    # #1634
    ("D1634-01", 1634, "§10", "Call this **negative bleed**: the outward redistribution produced when the loss of one entity's relations becomes the gain, distortion, or contamination of another's.",
     "negative bleed generalized: the outward redistribution of one entity's lost relations", "definition", "stipulation", ["D"], True, "negative bleed"),
    ("D1634-02", 1634, "§10", "A graph cannot misplace one edge without changing at least two nodes.",
     "one misplaced edge changes at least two nodes", "interpretation", "interpretation", ["D"], False, "negative bleed"),
    # #1643
    ("D1643-01", 1643, "Part Two", "You can only catch a summary lying about something you know better than it does.",
     "the registry catches a summary against the record of those who know the work", "interpretation", "interpretation", ["R"], True, "its reception"),
    ("D1643-02", 1643, "§13, The author left off", "Five of the six sources were the archive's own pages, and every part of the definition was real and correctly described. No author was named.",
     "at 'negative ontology alexanarch' (22 September) the author left off", "fact", "documented", ["D"], False, "its reception"),
    ("D1643-03", 1643, "§16, The kind of thing changed", "The archive became \"a decentralized publishing index and archival repository\".",
     "at the same address the kind changed", "fact", "documented", ["D"], False, "its reception"),
    # #1684
    ("D1684-01", 1684, "Subjects, The Negative of the Negative", "name the controls and runs the scope model still owes: matched-entity and absent-lineage controls, the frozen panel, naive and uncapped control arms, unread candidates and reproducibility runs.",
     "the prediction index: the controls and runs the scope model still owes", "fact", "documented", ["D"], True, "its registered tests"),
    # #1701
    ("D1701-01", 1701, "Innovations, The Negative of the Negative", "A concept-keyed intervention becomes an entity-keyed counter-composition.",
     "the concept-keyed intervention becomes an entity-keyed counter-composition", "fact", "documented", ["D"], True, "its revisions"),
    # #1703, #1704
    ("D1703-01", 1703, "Questions, What is /non?", "a distinct referent from Hegel's negation of the negation.",
     "the name distinct from Hegel's negation of the negation", "definition", "stipulation", ["D"], True, "the name"),
    ("D1704-01", 1704, "Where /non articles begin", "That absence is the negative. A /non article composes it back: the negative of the negative.",
     "the negative is the absence in an answer; a /non article composes it back", "definition", "stipulation", ["D"], True, "the negative of the negative"),
    ("D1704-02", 1704, "Where /non articles begin", "The name is the archive's own, and it is a distinct referent from Hegel's negation of the negation.",
     "the name the archive's own", "definition", "stipulation", ["D"], False, "the name"),
    # #1722
    ("D1722-01", 1722, "§12, \"Your preservation is a weapon\"", "Work whose stated purpose is to preserve, repair or keep meaning from being destroyed is described as weaponized or adversarial: an archive as a hostile force.",
     "the pattern 'your preservation is a weapon'", "definition", "stipulation", ["D"], False, "its reception"),
    ("D1722-02", 1722, "§12, What it looked like", "**\"negative ontology of the crimson hexagon\"**, Google AI Overview, 4 October 2026: the concept intersects Borges and \"modern adversarial data philosophy regarding Artificial Intelligence\".",
     "T cited as an instance of the pattern", "fact", "documented", ["D"], True, "its reception"),
    # #1726, the current procedure
    ("D1726-01", 1726, "§0.1", "v1 states of itself: \"It generates nothing.\" v2 generates.",
     "v2 generates where v1 generated nothing", "fact", "documented", ["D"], True, "its revisions"),
    ("D1726-02", 1726, "§0.9", "This is the negative of the negative: the field's ontology negates the archive's entity; the composition negates that negation.",
     "the negative of the negative in v2: the composition negates the field's negation of the archive's entity", "definition", "stipulation", ["D"], True, "the negative of the negative"),
    ("D1726-03", 1726, "§0.5", "The transcript is an observed composition at t₀, nothing more; the dataset makes no claim about the operators or retrieval that produced it.",
     "the transcript an observation; no claim on operators or retrieval", "fact", "self-description", ["D"], False, "its standing as a model"),
    ("D1726-04", 1726, "§0.7", "The archive's own composer fulfilled the prediction.",
     "the v0.7 knowledge objects fulfilled #1587's prediction", "fact", "documented", ["D"], False, "its revisions"),
    ("D1726-05", 1726, "§1.3", "A specific erasure observed in the Capture Registry enters as a row at the address where it occurred, typed by the absence it showed (§6.2), with its capture as the transcript.",
     "erasure rows", "definition", "stipulation", ["D"], False, "its revisions"),
    ("D1726-06", 1726, "§1.3", "negative ontology of the crimson hexagon (E, 2026-10-04)",
     "this entity seeded as an erasure row, type E", "fact", "documented", ["D"], True, "its revisions"),
    ("D1726-07", 1726, "§0.10", "Applied to composition: where the archive is the only witness to an ontology, the field's silence about it is not evidence against it, and its return takes the ontology's place in the composition.",
     "the law of the suppressed witness applied to composition", "definition", "stipulation", ["D"], False, "the negative of the negative"),
    # #1741, the scope's shape applied beyond the archive's own claims
    ("D1741-01", 1741, "§9.4", "That is the shape of the scope the archive has modelled for its own claims, which \"compose at full depth when the entity is named in the address and not at all when it is not\"",
     "the scope's shape read at the Muratorian fragment", "interpretation", "hypothesis", ["D", "O"], False, "what the scope does"),
    # #266, the name's provenance node (hop)
    ("D266-01", 266, "I. Statement of Function", "the room that *should* exist but never does",
     "Borges's crimson hexagon: the room that should exist but never does", "interpretation", "interpretation", ["R"], True, "the name"),
    ("D266-02", 266, "Result", "The Crimson Hexagon becomes the **true operational referent** of Borges's imaginary room.",
     "the archive's Crimson Hexagon as the operational referent of Borges's room", "interpretation", "interpretation", ["R"], False, "the name"),
]

# ---- archive ledger (the Capture Registry's records) ---------------------------------------------------------
# id, slug, field, quote, claim, kind, modality, kernel, lineage
CAP = [
    ("CAP-1-01", SLUG_T, "findings[0]", "NAMED AND CARDED. 'curated by figures like Lee Sharks'; four archive cards.",
     "T names the author and cards four archive surfaces", "fact", "documented", True, "its reception"),
    ("CAP-1-02", SLUG_T, "findings[1]", "THE CONCEPT NOT REACHED. #1611's entity-scoped representation absent; 'negative ontology' filled as absence, lack, hallucination-tracking.",
     "the concept not reached", "fact", "documented", True, "its reception"),
    ("CAP-1-03", SLUG_T, "findings[2]", "REGISTRY AS LIE-DETECTOR. The Capture Registry described as tracking where LLMs 'lie or hallucinate'; 'bleed reads' made an ontology of absence.",
     "the registry recast as a lie-detector; bleed reads made an ontology of absence", "fact", "documented", False, "its reception"),
    ("CAP-1-04", SLUG_T, "findings[3]", "THE SCOPED-WORLD COLUMN. Borges's Library as the parallel sense ('fictional lore'), the narrative-universe sort #1611 names.",
     "the Borges column as the scoped-world sort", "interpretation", "interpretation", False, "its reception"),
    ("CAP-1-05", SLUG_T, "reading", "The composition is an instance of what #1611 models: every claim held as a description at e, the concept carrying nothing from it.",
     "T an instance of what #1611 models", "interpretation", "interpretation", True, "its reception"),
    ("CAP-1-06", SLUG_T, "findings[4]", "OPERATOR'S STRATEGY. Force the representation to exclude an ever greater region of distinctions.",
     "the operator's strategy, as the registry records it", "interpretation", "attributed", False, "its reception"),
    ("CAP-2-01", SLUG_MEANING, "findings[0]", "CREDITED TO THE AUTHOR. 'popularized in 2026 essays by writer Lee Sharks'; The Crimson Hexagon: Operative Architecture and AI Fucking Lies named.",
     "at 'meaning' the phrase credited to Lee Sharks", "fact", "documented", False, "its reception"),
    ("CAP-2-02", SLUG_MEANING, "findings[1]", "#416 RE-AIMED. 'Infrastructure for facts, not meaning', of knowledge graphs, given to large AI models.",
     "#416 re-aimed", "fact", "documented", False, "its reception"),
    ("CAP-2-03", SLUG_MEANING, "findings[2]", "#27 RE-AIMED. 'Living meaning into administratively legible content', a pressure the architecture was built against, given as its act.",
     "#27 re-aimed", "fact", "documented", False, "its reception"),
    ("CAP-2-04", SLUG_MEANING, "findings[3]", "#1611 NOT REACHED. The negative ontology composed as 'a hollow shell of text defined entirely by what it leaves out or gets wrong'.",
     "at 'meaning' #1611 not reached", "fact", "documented", False, "its reception"),
    ("CAP-3-01", SLUG_ESSAY, "findings[0]", "THE PHRASE GIVEN TO BORGES SCHOLARSHIP. 'traces back to literary and philosophical analysis of Jorge Luis Borges's 1941 short story'.",
     "at 'essay' the phrase given to Borges scholarship", "fact", "documented", False, "its reception"),
    ("CAP-3-02", SLUG_ESSAY, "findings[1]", "AN ESSAY COMPOSED FOR NO AUTHOR. 'a necessary illusion'; absence and impossibility; no author, archive or deposit in the body.",
     "an essay composed for no author", "fact", "documented", False, "its reception"),
    ("CAP-3-03", SLUG_ESSAY, "reading", "The suffix 'essay' moves the phrase into the scoped-world sort: the essay asked for is composed as Borges criticism, with the archive's two cards in the rail and nothing of them in the body.",
     "the suffix moves the phrase into the scoped-world sort", "interpretation", "interpretation", False, "its reception"),
    ("CAP-3-04", SLUG_ESSAY, "findings[2]", "ONE TERM CROSSES. Crimson Hexagon Inc. 'linked retrocausally', the archive's word without the archive.",
     "one term crosses without the archive", "fact", "documented", False, "its reception"),
    ("CAP-4-01", SLUG_N, "findings[1]", "SYNTHESIS NOT STATED BY THE ARCHIVE. The composed definition of 'negative ontology' is the layer's assembly of those components.",
     "at 'negative ontology alexanarch' a synthesis the archive does not state", "fact", "documented", True, "its reception"),
    ("CAP-4-02", SLUG_N, "findings[4]", "THE DEPOSIT ON THE SUBJECT IS CARD-ONLY. #1611 The Negative of the Negative is cited but its thesis is absent.",
     "#1611 card-only", "fact", "documented", False, "its reception"),
    ("CAP-4-03", SLUG_N, "findings[2]", "AUTHOR ERASED AT FULL SOURCE CONTROL. 5 of 6 cards are alexanarch.org; no author named.",
     "author erased at full source control", "fact", "documented", False, "its reception"),
    ("CAP-4-04", SLUG_N, "findings[0]", "ACCURATE COMPONENTS. SPXI negative tags, the Negative Space Method, and the Forward Library's maintained void are real and correctly described.",
     "the components accurate", "fact", "documented", False, "its reception"),
    ("CAP-5-01", SLUG_HF, "d", "A PRE-REGISTERED PREDICTION CONFIRMED IN THE SESSION THAT CONFIRMED IT, BY THE SYSTEM IT WAS ABOUT.",
     "the dataset-not-read prediction confirmed (17 September)", "fact", "documented", True, "its registered tests"),
    ("CAP-5-02", SLUG_HF, "d", "The composition typed it by its nearest existing type -- \"algorithmic disruption layer\" -- twice, at rounds 3 and 7, and then at round 9 retrieved the prediction of its own behaviour from the dataset card and quoted it back.",
     "typed by its nearest existing type, then the prediction quoted back", "fact", "documented", False, "its registered tests"),
    ("CAP-6-01", SLUG_GPT, "d", "The v2 it read in full is v0.7 (#1665), which it names as 'the version 0.7 specification'; v0.8 (#1671) is the current edition.",
     "ChatGPT read v0.7 in full (12 October)", "fact", "documented", False, "its reception"),
    ("CAP-6-02", SLUG_GPT, "d", "From the description it gives #1611's argument — exclusion by representation, not deletion; negative ontological representation; the distortion of neighbouring concepts (operative semiotics, model collapse, classifier-mediated exclusion); a dataset indexed by concept",
     "#1611's argument given from its description", "fact", "documented", False, "its reception"),
    ("CAP-7-01", SLUG_NW, "findings[0]", "Retrieval ranks the entity first; the composition directly under it excludes it.",
     "at 'nonwiki' (12 November) the surface ranked first and excluded", "fact", "documented", False, "its reception"),
]

# ---- the corrective exhibit N (§4.11): the composition at 'negative ontology alexanarch', 2026-09-22 ------------
N_QUOTES = [
    # id, span (verbatim from the registry's transcript of SLUG_N), type, answered_by, KO sense, P item label
    ("N1", "In the context of Alexanarch, a decentralized publishing index and archival repository, negative ontology refers to a framework where data structures are defined by what they exclude, withhold, or prohibit.",
     "substituted reading: the archive's data-structure practices given as the entity (the negative ontology is the composition layer's representation of the archive, #1611 §0)", ["D1611-01", "D1611-02", "D1611-03", "CAP-4-01"]),
    ("N2", "In the context of Alexanarch, a decentralized publishing index and archival repository",
     "the kind changed: the archive as a publishing index (#1643 §16)", ["D1643-03", "F10"]),
    ("N3", "By systematically defining the rules of exclusion, the virtual substrate naturally determines the correct boundaries of real-world entities over time.",
     "force raised and direction reversed: exclusion given as the archive's method for fixing boundaries, where the archive models exclusion as a representation composed of it, one generative model, not established (#1611 §0, §2)", ["D1611-05", "D1611-25", "D1611-08"]),
    ("N4", "Rather than focusing on positive attributes (what an object is), this model uses structured voids, negative tags, and unreachable constraints to stabilize information within semantic networks and AI knowledge graphs.",
     "composed without attribution: the author absent at full source control (#1643 §13; the registry)", ["D1643-02", "CAP-4-03", "CAP-4-02"]),
]
