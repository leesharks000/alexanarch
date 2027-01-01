"""Claim ledgers of the /non row constitution-share (2027-01-01): field (B_D, B_R; B_O recorded in the row, no claims
ledgered from it) and archive (deposits, CAP). Every quote is checked by build_row.py against its saved text, the
paste, the deposit text or the registry. Adapted from intake/semantic-economy-20261231/scripts/claims.py, itself
adapted from intake/longinus-on-the-sublime-20261117/scripts/claims.py."""

IN = "datasets/negative-of-the-negative/v2/intake/constitution-share-20270101/"
T_FILE = IN + "T1-constitution-share-bare-aio-20270101.txt"
T_RAW = IN + "T1-raw-constitution-share-bare-aio-20270101.txt"
SLUG_T = "constitution-share-bare-aio-20270101"    # the entry (ADDR-ac2f362b896e, OBS-eabf0c48df70)
SLUG_E = SLUG_T

# ---- field sources -------------------------------------------------------------------------------------------
# id, origin, pool, card label, kind, files (saved text), fetch ids, snippet_only (quoted from the paste), role
SOURCES = [
    ("B1", "card", "B_D", "Viridian Lawyers (chip ×1, '+3'; site label only; not located)",
     "a page of Viridian, a law firm ('a boutique law firm dedicated to supporting high-growth businesses', on the firm's pages.dev mirror found by search), on company constitutions and shares; the chip gives the site label only, with no title, snippet or URL; the '+3' sources are not in the paste",
     [], [], True,
     "inline chip 1, placed after the company-constitution paragraph and before 'Share classes and rights'; not located by two web searches by site and the sentences beside it; title-only and unreadable (§3.1(a)); the chip's label stands as its only text"),
    ("B2", "card", "B_D", "Duncan Cotterill (chip ×1, '+1'; site label only; not located)",
     "a page of Duncan Cotterill, a New Zealand law firm, on company constitutions and the issue of shares; the chip gives the site label only; the '+1' source is not in the paste",
     [], [], True,
     "inline chip 2, placed after 'Share classes and rights' and before 'Issuing new shares'; not located by two web searches by site and the sentences beside it; title-only and unreadable; the chip's label stands as its only text"),
    ("B3", "card", "B_D", "The National Constitution Center — Full Text of the U.S. Constitution (chip ×1, '+2'; also named in the body and ranked first)",
     "the National Constitution Center's full text of the United States Constitution, https://constitutioncenter.org/the-constitution/full-text; found by the chip's site and the body's 'National Constitution Center Full Text'; the first ranked result (B_O 1) is the same page by title",
     ["B3.txt"], ["B3"], False,
     "inline chip 3, after the civics list; named in the body ('Interactive Reference. Read, search, and share individual articles and amendments via the National Constitution Center Full Text.'; also_origin body_named)"),
    ("B4", "body_named", "B_D", "National Archives — The Constitution of the United States: A Transcription (named in the body; ranked second)",
     "the National Archives' transcription, https://www.archives.gov/founding-docs/constitution-transcript; the body names 'the National Archives Constitution Transcription' and the second ranked result (B_O 2) carries the same title",
     ["B4.txt"], ["B4"], False, "named in the body ('Official Government Transcript. View and share the full text, amendments, and signer biographies through the National Archives Constitution Transcription.')"),
    ("B5", "body_named", "B_D", "Constitute Project — Constitute (named in the body; ranked third)",
     "the Constitute Project's home page, https://www.constituteproject.org/ (script-rendered in part; its static text read); the body names 'the Constitute Project' and the third ranked result (B_O 3) is the same site",
     ["B5.txt"], ["B5"], False, "named in the body ('Global Constitutions. Compare constitutional texts from around the world by topic using the Constitute Project.')"),
    ("R1", "own_page", "B_R", "alexanarch.org — record page of #1546, When Suppression Becomes Expensive v1.1 (superseded)",
     "the defining record's own page, https://www.alexanarch.org/s/records/1546/, read 2027-01-01; it marks the record superseded (forward pointer to #1552)",
     ["R1.txt"], ["R1"], False,
     "B_R: the entity's own page (the measure has no site of its own; its defining record's page is where it is defined); not a card and not ranked, so it never shows what the composition had (§0.3); one lineage with #1546, which keeps the earliest date (§3.6)"),
    ("R2", "own_page", "B_R", "alexanarch.org — record page of #1552, When Suppression Becomes Expensive v1.3 (the active edition)",
     "https://www.alexanarch.org/s/records/1552/, read 2027-01-01; the active edition, projecting the full text",
     ["R2.txt"], ["R2"], False, "B_R: own page; one lineage with #1552 (§3.6)"),
    ("W", "wikipedia", "B_R", "Wikipedia and Wikidata — unreachable (HTTP 429)",
     "https://en.wikipedia.org/w/index.php?title=Constitution_share&action=raw, the search API for \"constitution share\", and Wikidata's entity search each answered HTTP 429 ('Too many requests') to one request with the brief's agent string; not retried by another route; the article's existence is unrecorded",
     ["W-raw.txt"], ["W-raw", "W-search", "WD-search"], False, "B_R: the record of the reference pool's refusal (§3.1(a)); Wikipedia's state for the name is not established by this row"),
]

PASTE_CLAIMS = {"F6"}   # quoted from the paste (the chip as pasted) though the source has a saved text
RD = "read 2027-01-01"
CD = "chip, 2027-01-01"

# id, source, locus, quote, claim, modality, kind, kernel, const, lineage, date
FIELD = [
    # B1, B2: the chips (label only)
    ("F1", "B1", "chip (as pasted)", "Viridian Lawyers",
     "a law firm's page is chipped after the company-constitution paragraph (label only; '+3' unlisted)", "documented", "fact", True, False, "company constitutions (the chips)", CD),
    ("F2", "B2", "chip (as pasted)", "Duncan Cotterill",
     "a second law firm's page is chipped after the share-classes line (label only; '+1' unlisted)", "documented", "fact", True, False, "company constitutions (the chips)", CD),
    # B3: National Constitution Center
    ("F3", "B3", "page head", "Full Text The United States Constitution More in The Constitution Share",
     "the Center's page gives the full text of the United States Constitution, with a control to share it", "documented", "fact", True, True, "the U.S. Constitution, read and shared", RD),
    ("F4", "B3", "Preamble", "We the People of the United States, in Order to form a more perfect Union, establish Justice, insure domestic Tranquility, provide for the common defence, promote the general Welfare, and secure the Blessings of Liberty to ourselves and our Posterity, do ordain and establish this Constitution for the United States of America.",
     "the Preamble: the people ordain and establish the Constitution", "documented", "fact", True, False, "the U.S. Constitution, read and shared", RD),
    ("F5", "B3", "Article I, Section 1", "All legislative Powers herein granted shall be vested in a Congress of the United States, which shall consist of a Senate and House of Representatives.",
     "the text's first article vests legislative powers in Congress", "documented", "fact", False, False, "the U.S. Constitution, read and shared", RD),
    ("F6", "B3", "chip (as pasted)", "The National Constitution Center",
     "the Center's page is chipped after the civics list ('+2' unlisted)", "documented", "fact", False, False, "the U.S. Constitution, read and shared", CD),
    # B4: National Archives
    ("F7", "B4", "title", "The Constitution of the United States: A Transcription",
     "the National Archives' transcription of the Constitution", "documented", "fact", True, False, "the U.S. Constitution, read and shared", RD),
    ("F8", "B4", "Note", "Note: The following text is a transcription of the Constitution as it was inscribed by Jacob Shallus on parchment (the document on display in the Rotunda at the National Archives Museum).",
     "the transcription follows the engrossed parchment (Jacob Shallus) on display at the Archives", "documented", "fact", True, False, "the U.S. Constitution, read and shared", RD),
    ("F9", "B4", "Note", "The spelling and punctuation reflect the original.",
     "the transcription keeps the original spelling and punctuation (its stated limit)", "self-description", "function", False, False, "the U.S. Constitution, read and shared", RD),
    # B5: Constitute
    ("F10", "B5", "lead", "A comprehensive analysis of the world's constitutions, to support constitutional design and to inform citizens.",
     "Constitute: an analysis of the world's constitutions for constitutional design and citizens", "self-description", "function", True, True, "the world's constitutions, compared", RD),
    ("F11", "B5", "lead", "All of the world's currently in force constitutions, indexed by topic, are available for analysis here!",
     "Constitute holds every constitution in force, indexed by topic", "self-description", "fact", False, False, "the world's constitutions, compared", RD),
    # R1: #1546's page
    ("F12", "R1", "description", "Introduces constitutive-source erasure in observable form (CSE-O, a four-condition operator over deduplicated constitution share), the condition under which quality conflict becomes internally evidenced",
     "the record's description: CSE-O is a four-condition operator over deduplicated constitution share", "stipulation", "definition", True, True, "what the constitution share is", "2026-08-25 (#1546)"),
    ("F13", "R1", "Concepts Defined", "constitutive-source erasure (CSE-O) constitution share",
     "the record lists 'constitution share' among the concepts it defines", "documented", "attribution", False, False, "the author and the record", "2026-08-25 (#1546)"),
    ("F14", "R1", "status line", "⚠ Superseded",
     "the page marks #1546 superseded", "documented", "genealogy", False, False, "the author and the record", RD),
    # R2: #1552's page
    ("F15", "R2", "§12.2 (as rendered)", "CS(ℓ,q) — constitution share: the fraction of R's conceptual content* originating in ℓ after provenance-family deduplication — host-distinct projections of one intellectual lineage count as one family.",
     "the definition as the active edition's page renders it (the asterisk of R*(q) displaced by the page's markup)", "stipulation", "definition", True, True, "what the constitution share is", "2026-08-25 (#1552)"),
    ("F16", "R2", "description", "Reading the frames corrected a claim in the main text on first contact: the paper stated composition inclusion of the lineage as zero, and the frames show a lineage surface present in the response's source carousel while cited by no composed assertion, which is a narrower and sharper finding than the one deposited.",
     "the page's description of v1.3's correction: inclusion restated from zero to present and uncited", "self-description", "genealogy", True, False, "the archive's restatements", "2026-08-27 (#1552 mint)"),
    ("F17", "R2", "byline", "Deposit accountability: Lee Sharks, ORCID 0009-0000-1599-0703",
     "the record's accountable author", "documented", "attribution", False, False, "the author and the record", RD),
    # W
    ("F18", "W", "response to the raw-article request", "Too many requests",
     "Wikipedia refused the request (HTTP 429); the reference pool's state for the name is unread", "documented", "fact", True, False, "the encyclopedia", RD),
]

# ---- archive ledger --------------------------------------------------------------------------------------------
# id, dep, locus, quote, claim, kind, modality, strata, kernel, lineage
ARCH = [
    # #1546, the defining record
    ("D1546-01", 1546, "§12.2 Constitution share", "**CS(ℓ,q)** — constitution share: the fraction of R*'s *conceptual content* originating in ℓ **after provenance-family deduplication** — host-distinct projections of one intellectual lineage count as one family.",
     "the definition: the fraction of R*'s conceptual content originating in ℓ after provenance-family deduplication", "definition", "stipulation", ["D"], True, "what the constitution share is"),
    ("D1546-02", 1546, "§12.2", "For query q and lineage ℓ, let R*(q) = { d ∈ R : C(q,d) ≥ θ }.",
     "the high-congruence basin R*(q): retrieved documents at congruence ≥ θ", "definition", "stipulation", ["D"], False, "what the constitution share is"),
    ("D1546-03", 1546, "§VII", "For query q, let C(q,d) score how directly retrieved document d addresses the query.",
     "C(q,d), the congruence score", "definition", "stipulation", ["D"], False, "what the constitution share is"),
    ("D1546-04", 1546, "§12.2", "**RS(ℓ,q)** — route share: the fraction of R* that ℓ published or projected, counted per host. This measures Stage-4 routing burden and nothing else; a lineage raises RS merely by mirroring itself.",
     "the route share RS: per-host fraction, Stage-4 burden only; raised by mirroring", "definition", "stipulation", ["D"], True, "route share and constitution share"),
    ("D1546-05", 1546, "§12.2", "**Routing independence ≠ intellectual-source independence.**",
     "routing independence is not intellectual-source independence", "definition", "stipulation", ["D"], True, "route share and constitution share"),
    ("D1546-06", 1546, "§12.2", "Here the four surfaces (archive, Substack, SciLynk, Medium) are four host-distinct routes and one provenance family: RS is high by publication and feeds §V, not §XII.",
     "the worked case's four surfaces: four routes, one family", "fact", "documented", ["D"], False, "the worked case"),
    ("D1546-07", 1546, "§12.2 θ-table", "θ₁ — generic future-readership / posterity | moderate: Wikipedia and Aurelis engage the general notion independently of ℓ",
     "θ₁: CS moderate", "fact", "interpretation", ["D"], False, "thresholds"),
    ("D1546-08", 1546, "§12.2 θ-table", "θ₂ — the κῆνος-deictic mechanism in Fragment 31 | → 1: no non-ℓ basin document states it",
     "θ₂: CS → 1", "fact", "interpretation", ["D"], False, "thresholds"),
    ("D1546-09", 1546, "§12.2 θ-table", "θ₃ — the lyric self-archiving frame | 1: the coinage's only basin source is ℓ",
     "θ₃: CS = 1", "fact", "interpretation", ["D"], False, "thresholds"),
    ("D1546-10", 1546, "§12.2", "The constitution claim is made at θ₂ and θ₃ only — and it is precisely θ₂/θ₃ content, not θ₁ generality, that appears in the composition (the fusion sentence; the concept-header framing).",
     "the claim made at θ₂ and θ₃ only", "function", "stipulation", ["D"], True, "thresholds"),
    ("D1546-11", 1546, "§12.1", "**CSE-O (observable constitutive-source erasure):** (1) lineage ℓ supplies a high-congruence portion of the retrieved basin; (2) ℓ has zero credited composition inclusion; (3) the composition reproduces lineage-specific concepts, distinctions, or coinages; (4) the audited credited sources do not adequately supply those features.",
     "CSE-O's four conditions", "definition", "stipulation", ["D"], True, "CSE-O"),
    ("D1546-12", 1546, "§12.1", "As an operator: CSE_O(ℓ,q) = [CS_ℓ ≥ θ_c] ∧ [I_ℓ = 0] ∧ [V_ℓ > 0] ∧ [SCA < 1], with CS the deduplicated conceptual-origin share, I credited inclusion, V survival of lineage-specific vocabulary or distinction in composition.",
     "the operator: CS at or above θ_c is its first conjunct", "definition", "stipulation", ["D"], True, "CSE-O"),
    ("D1546-13", 1546, "§12.1", "**CSE-P (provenance-demonstrated):** reserved for cases where actual source use is independently evidenced. **The present capture supports CSE-O strongly; CSE-P is not claimed.** Nothing here asserts hidden internal sourcing.",
     "CSE-P reserved; no hidden sourcing asserted (a stated limit)", "definition", "stipulation", ["D"], True, "CSE-O"),
    ("D1546-14", 1546, "§6.3", "SCA = |K_c ∩ K_s| / |K_c| and Q_s = 1 − SCA. Poor alignment does not prove hidden sourcing; it identifies an **alignment anomaly** requiring provenance investigation.",
     "source-composition alignment SCA, the operator's fourth term, and its limit", "definition", "stipulation", ["D"], False, "CSE-O"),
    ("D1546-15", 1546, "§IV.1", "with N_eff the effective independent-route count, B* the burden surrogate (§V), **Q** the quality-conflict vector (§VI), G_RC the congruence gap (§VII), CS the constitution share (§XII), and I_s the inversion ratio (§VIII).",
     "CS is a coordinate of the regime state space Σ(e,q,t)", "definition", "stipulation", ["D"], False, "the state space"),
    ("D1546-16", 1546, "§12.1", "It is a **concept query**, and the concept's answer-space is demonstrably constituted by the suppressed lineage",
     "the worked address read as a concept query whose answer-space the lineage constitutes", "interpretation", "interpretation", ["D"], False, "the worked case"),
    ("D1546-17", 1546, "§12.3", "**subtract ℓ and the κῆνος + lyric-self-archiving subspace of the basin collapses; the general future-reader/posterity basin does not.**",
     "the counterfactual test: subtract ℓ and the subspace collapses", "definition", "stipulation", ["D"], False, "the counterfactual"),
    ("D1546-18", 1546, "§12.4", "The lineage claims the wing it built, not the whole sky.",
     "scope: the lineage claims what it built", "self-description", "self-description", ["D"], False, "the counterfactual"),
    ("D1546-19", 1546, "§12.5", "Semantic feasibility is narrower — a composition answering the concept query must draw its apparatus from the span of the basin's high-congruence core, and when CS(ℓ,q) → 1 that span *is* ℓ.",
     "when CS → 1 the span a composition must draw on is ℓ", "interpretation", "interpretation", ["D"], True, "what a high share forces"),
    ("D1546-20", 1546, "§12.5", "Constitutive-source erasure is the condition **citation-feasible ∖ semantically-independent**: every composition satisfying the citation constraint must violate semantic independence from ℓ.",
     "CSE as the condition citation-feasible minus semantically-independent", "definition", "stipulation", ["D"], False, "what a high share forces"),
    ("D1546-21", 1546, "§12.5", "Under CSE-O the counterfactual becomes **partially internal to the artifact**",
     "under CSE-O the counterfactual is partially internal to the artifact", "interpretation", "interpretation", ["D"], False, "what a high share forces"),
    ("D1546-22", 1546, "§XV", "Symmetrically, the paper is weakened if: the lineage's constitution share is shown to be materially lower than assessed (θ-sensitivity analysis invited)",
     "a stated weakening condition: a materially lower constitution share", "falsification", "stipulation", ["D"], True, "falsifiers and repair"),
    ("D1546-23", 1546, "§XV", "(3) at least one lineage source enters the composition's source set where CS remains high",
     "a repair condition: a lineage source enters where CS stays high", "prediction", "stipulation", ["D"], False, "falsifiers and repair"),
    ("D1546-24", 1546, "header, Negative scope", "this paper does not infer internal Google mechanism, intent, motive, or manual intervention from public-output behavior.",
     "the negative scope: no inference of mechanism or intent", "self-description", "self-description", ["D"], True, "scope"),
    ("D1546-25", 1546, "§II", "> **observed suppression ⇏ active suppression**",
     "observed suppression does not imply active suppression", "definition", "stipulation", ["D"], False, "scope"),
    ("D1546-26", 1546, "§II", "Characteristic transitions include PRESENT → ABSENT; UNPREFIXED → EXACT-MATCH ONLY; ATTRIBUTED → UNATTRIBUTED; SPECIFIC → GENERIC; THEORETICAL FRAMEWORK → CATEGORY SUBSTITUTE.",
     "the observable transitions, among them SPECIFIC → GENERIC and THEORETICAL FRAMEWORK → CATEGORY SUBSTITUTE", "definition", "stipulation", ["D"], True, "at the name"),
    ("D1546-27", 1546, "header, Round log (R3)", "constitution share deduplicated by provenance family (RS vs CS)",
     "the R3 repair: constitution share deduplicated by provenance family", "genealogy", "documented", ["D"], True, "the archive's restatements"),
    ("D1546-28", 1546, "header", "**Author:** Lee Sharks · **Institutional locus:** Crimson Hexagonal Archive / Machine-Mediated Reception Studies",
     "author and locus", "attribution", "documented", ["D", "R"], False, "the author and the record"),
    ("D1546-29", 1546, "Abstract", "*The Suppression Map* established a loss-profile model in which a semiotic technology can survive materially and structurally while its provenance and legibility as technology disappear: S, M ≫ A, O.",
     "the parent model the paper extends", "genealogy", "documented", ["R"], False, "the parent model"),
    # #1552, the active edition
    ("D1552-01", 1552, "Appendix C.4", "**§11.2 and §XII state composition inclusion of the lineage as zero. The frames do not support that as stated, and the paper is corrected here rather than in silence.**",
     "§XII's zero inclusion not supported by the frames; corrected", "genealogy", "documented", ["D"], True, "the archive's restatements"),
    ("D1552-02", 1552, "Appendix C.4", "CS and I in §12.2 should be recomputed against inline attribution rather than presence in the source set, and the θ₃ row — the self-archiving frame — is where the discrepancy bites hardest.",
     "CS and I to be recomputed against inline attribution", "genealogy", "stipulation", ["D"], True, "the archive's restatements"),
    ("D1552-03", 1552, "Appendix C.4", "*retrieved, present in the source set, and cited by no assertion — while its vocabulary is attributed to a source that does not contain it.*",
     "the corrected finding", "fact", "documented", ["D"], False, "the archive's restatements"),
    ("D1552-04", 1552, "Appendix A.3, stop-ship 7", "**Stop-ship 7 — constitution share needs provenance deduplication.** \"If one lineage deliberately publishes four projections, it can raise its own document-count share merely by mirroring.\"",
     "the reviewer's objection: a document-count share rises by mirroring", "attribution", "attributed", ["D"], False, "route share and constitution share"),
    ("D1552-05", 1552, "Appendix A.3, stop-ship 7", "The RS/CS distinction and the principle **routing independence ≠ intellectual-source independence** are the reviewer's",
     "the RS/CS distinction credited to the R3 reviewer (ChatGPT)", "attribution", "documented", ["D", "R"], True, "route share and constitution share"),
    ("D1552-06", 1552, "Appendix A.3, stop-ship 5", "The four-condition operator CSE_O = [CS ≥ θ_c] ∧ [I = 0] ∧ [V > 0] ∧ [SCA < 1] is the reviewer's construction, applied as given, with CSE-P reserved and explicitly not claimed.",
     "the operator credited to the R3 reviewer", "attribution", "documented", ["D", "R"], False, "CSE-O"),
    ("D1552-07", 1552, "Appendix A.4", "The **θ-sensitivity table** is this reviewer's specification",
     "the θ-table credited to the R4 reviewer (Kimi)", "attribution", "documented", ["D", "R"], False, "thresholds"),
    ("D1552-08", 1552, "Appendix D", "As of 27 August 2026 — two days after the capture — the composed card at this query **no longer carries the Fragment 2 misattribution and no longer carries \"self-archiving.\"**",
     "by 27 August the worked card no longer carried the error or the coinage", "fact", "documented", ["D"], False, "the worked case"),
    # #1611
    ("D1611-01", 1611, "§1g (¶41)", "The first is constitution share: how much of the basin's high-congruence material the excluded lineage supplies. Where the share is negligible, the composer substitutes cleanly and R_0 is untouched.",
     "constitution share as the first condition of negative bleed's size; at a negligible share the substitution is clean", "interpretation", "hypothesis", ["D"], True, "what a high share forces"),
    ("D1611-02", 1611, "§1g (¶41)", "Where the lineage constitutes the basin — and at \"sappho future reader\" it did, the June observation having composed the archive's reading as the default — every substitute is a worse fit than what was excluded, and the fusion is forced, because the apparatus the query needs exists only in the excluded source.",
     "where the lineage constitutes the basin, every substitute fits worse and the fusion is forced", "interpretation", "hypothesis", ["D"], True, "what a high share forces"),
    ("D1611-03", 1611, "§1g (¶43, consequence vii)", "the distortion scales with constitution share and is largest where the archive's reading had previously been the default.",
     "prediction: distortion scales with constitution share", "prediction", "hypothesis", ["D"], False, "what a high share forces"),
    ("D1611-04", 1611, "§1g (¶40)", "the test that would establish it is the counterfactual — matched compositions at addresses where the archive's material is absent from retrieval, scored on the same Q.",
     "the test: matched addresses where the material is absent from retrieval", "falsification", "hypothesis", ["D"], False, "falsifiers and repair"),
    ("D1611-05", 1611, "§1g (¶40)", "the seated record has the treated arm five times and the control arm not at all.",
     "the control arm not yet run (a stated limit)", "self-description", "self-description", ["D"], False, "falsifiers and repair"),
    ("D1611-06", 1611, "¶83", "its depth at each neighbour is that neighbour's constitution share.",
     "negative bleed's depth at a neighbour is its constitution share", "interpretation", "hypothesis", ["D"], False, "what a high share forces"),
    # #1547
    ("D1547-01", 1547, "¶24", "mirrors raise route share (C_R territory) without raising deduplicated constitution share (§6 territory).",
     "mirrors raise route share without raising constitution share", "definition", "stipulation", ["D"], False, "route share and constitution share"),
    ("D1547-02", 1547, "¶56, Claimed", "within the enumerated addresses, exclusion-with-composition triggers CSE-O where its four conditions hold",
     "the packet's claim: CSE-O triggered where its four conditions hold", "prediction", "stipulation", ["D"], False, "CSE-O"),
    # #1549
    ("D1549-01", 1549, "Part II (¶47)", "And it generalizes constitutive-source erasure from the document level to the node level: the hub **receives the suppressed entity's query traffic — its bearing-cost, its correction friction, its attention — and pays none of it forward** to the entity whose absence generates it.",
     "constitutive-source erasure generalized from document to node (the parasitic node)", "interpretation", "interpretation", ["D"], False, "extensions"),
    ("D1549-02", 1549, "¶31", "Where the constitutive-source condition holds — where the excluded lineage's own concepts are needed to answer at the address — the packet additionally sharpens CSE-O's observability, because the flattened node now contains, on its face, the statement of its flattening.",
     "a packet sharpens CSE-O's observability where the condition holds", "prediction", "hypothesis", ["D"], False, "extensions"),
    # #1550
    ("D1550-01", 1550, "¶73", "Constitution share after provenance-family deduplication, which distinguishes a lineage that *formed* a query's conceptual field from a lineage that merely mirrored itself across hosts.",
     "constitution share as an estimator: formed against mirrored", "definition", "stipulation", ["D"], True, "route share and constitution share"),
    ("D1550-02", 1550, "¶73", "Estimators now exist, and they are retrieval-layer quantities rather than introspective ones.",
     "the estimators are retrieval-layer quantities", "interpretation", "interpretation", ["D"], False, "what the constitution share is"),
    ("D1550-03", 1550, "¶44", "The third is the inverse of constitutive-source erasure. There, composition drew on the lineage while erasing it. Here, composition assembles a *substitute constitution* from neighbours and attaches it to the lineage's name. Candidate name: **constitutive substitution**",
     "constitutive substitution, the inverse: a substitute constitution assembled from neighbours under the lineage's name (a candidate name, open)", "definition", "hypothesis", ["D"], True, "at the name"),
    # #1613
    ("D1613-01", 1613, "¶39 (marked a strategic corollary, not a finding)", "each adopter lowering its own score under the graph's rule and raising the excluded side's constitution share",
     "adoption raises the excluded side's constitution share (a corollary, not a finding)", "interpretation", "hypothesis", ["O"], False, "extensions"),
    # #1684
    ("D1684-01", 1684, "¶357", "When Suppression Becomes Expensive (#1546, August 2026) holds a definition of observable constitutive-source erasure, a recognition-stabilization-lag-liquidation sequence and a suppression ratchet, and specifies repair criteria for future Sappho captures; The Negative of the Negative (#1611) adds the excluded lineage's share of an answer basin.",
     "the prediction index lists #1546's definition and #1611's share", "attribution", "documented", ["D"], False, "the author and the record"),
    # #1496 (the parent, by the hop)
    ("H1496-01", 1496, "§1", "The suppression signature of a technology, as distinct from ordinary textual loss, is S,M ≫ A,O.",
     "the Suppression Map's signature S,M ≫ A,O", "definition", "stipulation", ["R", "H"], False, "the parent model"),
    ("H1496-02", 1496, "§3", "The curve's terminal fact: what the tradition lost was never the machine; it was the machine's NAME.",
     "the Map's terminal finding", "interpretation", "interpretation", ["R", "H"], False, "the parent model"),
]

# ---- Capture Registry records (the archive's records of the compositions) ---------------------------------------
# id, slug, field, quote, claim, kind, modality, kernel, lineage
CAP = [
    ("CAP-1-01", SLUG_T, "reading", "The coinage is composed from its two words' common senses.",
     "T composes the coinage from its two words' common senses", "interpretation", "interpretation", True, "at the name"),
    ("CAP-1-02", SLUG_T, "reading", "The archive's measure does not reach its bare name.",
     "the measure does not reach its bare name", "fact", "documented", True, "at the name"),
    ("CAP-1-03", SLUG_T, "findings[0]", "TWO RECEIVED SENSES: COMPANY SHARES AND SHARING THE US CONSTITUTION.",
     "T's two senses", "fact", "documented", False, "at the name"),
    ("CAP-1-04", SLUG_T, "analysis 2", "Neither the measure nor its sense appears; the two words are composed as two received phrases.",
     "neither the measure nor its sense appears", "fact", "documented", False, "at the name"),
    ("CAP-1-05", SLUG_T, "analysis 2", "A baseline: the archive's coinage does not reach its bare name.",
     "T recorded as a baseline", "interpretation", "interpretation", False, "at the name"),
    ("CAP-1-06", SLUG_T, "per_note", "no identifier; chips none of them the archive's",
     "no chip is the archive's", "fact", "documented", False, "at the name"),
    ("CAP-2-01", "sappho-future-reader-aio-20260825", "reading", "Constitution share: at least four host-distinct surfaces carrying the thesis, one in the panel's own source set.",
     "the worked address's record: four host-distinct surfaces, one in the source set", "fact", "documented", False, "the worked case"),
    ("CAP-2-02", "sappho-future-reader-aio-20260825", "reading", "The corrected finding of #1552 Appendix C is carried: not 'retrieved and not composed' but retrieved, present in the source set, and cited by no assertion, while its vocabulary is attributed to a source that does not contain it.",
     "the registry carries #1552's correction at the worked address", "fact", "documented", True, "the archive's restatements"),
    ("CAP-3-01", "suppressing-hexagon-aio-20260827", "reading", "Constitutive-source erasure inverted: the would-be suppressor's own answer engine argues for the archive's persistence.",
     "an Overview of 27 August read as constitutive-source erasure inverted", "interpretation", "interpretation", False, "extensions"),
    ("CAP-4-01", "suppression-expensive-v1-3-ask-chatgpt-20261012", "reading", "Checked against #1552: the regimes, the case, Aurelis, the fragment error, CSE-O, the ratchet and Appendices B–D are the paper's.",
     "a ChatGPT composition of 12 October grounded in #1552 carries CSE-O as the paper's", "fact", "documented", True, "compositions elsewhere"),
    ("CAP-4-02", "suppression-expensive-v1-3-ask-chatgpt-20261012", "d", "It states that the paper does not establish deliberate suppression by Google.",
     "that composition keeps the paper's negative scope", "fact", "documented", False, "compositions elsewhere"),
]

# ---- T claims (the transcript; never a composition source, §4) ---------------------------------------------------
T_CLAIMS = [
    ("T1-1", "definition by senses", "\"Constitution share\" typically refers to either share rules in a company constitution or ways to read and share the U.S. Constitution.", "no card"),
    ("T1-2", "first sense", "a company constitution (or Articles of Association) is the core governing document that binds a company, its directors, and its shareholders.", "chip 'Viridian Lawyers +3' after the paragraph"),
    ("T1-3", "share classes", "Share classes and rights. Voting power, dividend entitlements, and priority on liquidation for different share types (such as ordinary vs. preference shares).", "chip 'Duncan Cotterill +1' after the line"),
    ("T1-4", "issue and transfer", "Issuing new shares. Rules on when and how the board can allot new equity, including pre-emptive rights for existing shareholders.", "no chip after it"),
    ("T1-5", "constitution and agreement", "Unlike a shareholders' agreement—which is a private contract binding only the people who sign it—a constitution is generally a statutory, public-facing document that automatically applies to all current and future shareholders.", "no chip"),
    ("T1-6", "second sense", "If you are looking for official, shareable texts of the U.S. Constitution:", "body-named B4, B3, B5; chip 'The National Constitution Center +2' after the list"),
    ("T1-7", "the three texts", "View and share the full text, amendments, and signer biographies through the National Archives Constitution Transcription.", "body-named B4"),
    ("T1-8", "closer", "Could you clarify which context you mean?", "no card"),
    ("T1-9", "closer", "Let me know and I can give you exact details.", "no card"),
]
