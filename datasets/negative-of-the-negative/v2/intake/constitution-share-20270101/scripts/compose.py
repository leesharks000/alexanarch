"""The composed objects of the /non row constitution-share (2027-01-01): KO, KO_B, P, P_B, the translation groups,
the moves of the delta and the kernel choices. Read by build_row.py. Composed from the ledgers (claims.py), never
from the transcript (§4). Adapted from intake/semantic-economy-20261231/scripts/compose.py."""

SENSES = ["What the constitution share is", "Route share and constitution share", "Thresholds",
          "In constitutive-source erasure", "What a high share forces", "The worked case", "The archive's restatements",
          "Extensions", "Falsifiers, repair and scope", "At the bare name", "Compositions elsewhere and the encyclopedia"]

KO = [
 (0, "The constitution share, written CS(ℓ,q), is a measure defined by Lee Sharks in When Suppression Becomes Expensive (25 August 2026): for a query q and a lineage ℓ, the fraction of the conceptual content of the query's high-congruence retrieved basin R*(q) that originates in ℓ after provenance-family deduplication, host-distinct projections of one intellectual lineage counting as one family.",
  ["D1546-01", "F15", "F12", "D1546-28", "F17", "F13"]),
 (0, "The basin R*(q) is the set of retrieved documents whose congruence with the query, C(q,d), a score of how directly a document addresses the query, reaches a threshold θ.",
  ["D1546-02", "D1546-03"]),
 (0, "The share is one coordinate of the state space in which the paper locates its six regimes of suppression, beside the effective independent-route count, the burden surrogate, the quality-conflict vector, the congruence gap and the inversion ratio.",
  ["D1546-15"]),
 (0, "The archive counts it among estimators it describes as retrieval-layer quantities, as distinct from introspective ones.",
  ["D1550-02"]),
 (0, "The paper extends The Suppression Map, whose loss profile holds that a semiotic technology can survive materially and structurally while its provenance and legibility as technology disappear, the signature S,M ≫ A,O, and whose terminal finding is that \"what the tradition lost was never the machine; it was the machine's NAME.\"",
  ["D1546-29", "H1496-01", "H1496-02"]),

 (1, "The share is kept apart from the route share RS(ℓ,q), the fraction of R* that ℓ published or projected, counted per host, which measures routing burden (Stage 4) and nothing else and which a lineage raises merely by mirroring itself.",
  ["D1546-04", "D1547-01"]),
 (1, "The governing principle is that routing independence is no intellectual-source independence: mirrors raise the route share without raising the deduplicated constitution share, and the share distinguishes a lineage that formed a query's conceptual field from a lineage that merely mirrored itself across hosts.",
  ["D1546-05", "D1547-01", "D1550-01"]),
 (1, "The distinction entered the paper in its third round as a repair: a technical reviewer on ChatGPT objected that \"If one lineage deliberately publishes four projections, it can raise its own document-count share merely by mirroring\", and the paper records the RS/CS distinction and the principle as the reviewer's.",
  ["D1546-27", "D1552-04", "D1552-05"]),

 (2, "The share is read at stated thresholds: at the worked address the paper assesses it as moderate at θ₁, generic future-readership or posterity, which Wikipedia and Aurelis engage independently of the lineage; as tending to 1 at θ₂, the κῆνος-deictic mechanism in Fragment 31, which no basin document outside the lineage states; and as 1 at θ₃, the lyric self-archiving frame, whose coinage has the lineage as its only basin source.",
  ["D1546-07", "D1546-08", "D1546-09"]),
 (2, "The claim that the lineage constitutes the basin is made at θ₂ and θ₃ only, the levels whose content appeared in the composition; the θ-sensitivity table is the specification of the paper's fourth reviewer, on Kimi.",
  ["D1546-10", "D1552-07"]),

 (3, "The share is the first condition of the observable form of constitutive-source erasure, CSE-O: a lineage supplies a high-congruence portion of the retrieved basin, has zero credited composition inclusion, is reproduced in the composition by its specific concepts, distinctions or coinages, and is not adequately accounted for by the audited credited sources.",
  ["D1546-11", "F12"]),
 (3, "As an operator, CSE_O(ℓ,q) = [CS_ℓ ≥ θ_c] ∧ [I_ℓ = 0] ∧ [V_ℓ > 0] ∧ [SCA < 1], with I credited inclusion, V the survival of lineage-specific vocabulary or distinction, and SCA source-composition alignment, the share of a composition's conceptual claims that its displayed sources support; poor alignment identifies an alignment anomaly requiring provenance investigation and does not prove hidden sourcing, and the paper records the four-condition operator as the third reviewer's construction.",
  ["D1546-12", "D1546-14", "D1552-06"]),
 (3, "A provenance-demonstrated form, CSE-P, is reserved for cases where actual source use is independently evidenced; the paper claims CSE-O for its case, claims no CSE-P and asserts no hidden internal sourcing.",
  ["D1546-13"]),
 (3, "The archive's metadata packet on the cost of suppressing the Crimson Hexagon (#1547) carries the operator with the share after provenance-family deduplication and claims that, within its enumerated addresses, exclusion with composition triggers CSE-O where the four conditions hold.",
  ["D1547-02"]),

 (4, "A high share constrains a composition that omits the lineage: a composition answering the concept query must draw its apparatus from the span of the basin's high-congruence core, and when CS(ℓ,q) tends to 1 that span is ℓ.",
  ["D1546-19"]),
 (4, "Constitutive-source erasure is then the condition citation-feasible ∖ semantically-independent, in which every composition that satisfies the citation constraint violates semantic independence from ℓ, and under CSE-O the counterfactual becomes partially internal to the artifact.",
  ["D1546-20", "D1546-21"]),
 (4, "The test is a subtraction: at the worked address, subtract the lineage and the κῆνος and lyric self-archiving subspace of the basin collapses while the general future-reader or posterity basin does not; in the paper's words the lineage \"claims the wing it built, not the whole sky.\"",
  ["D1546-17", "D1546-18"]),
 (4, "The Negative of the Negative (EA-NEGONT-01, #1611) makes the share the first of two conditions on the size of negative bleed, the distortion of domain content beside an excluded lineage: where the share is negligible the composer substitutes cleanly, and where the lineage constitutes the basin every substitute fits worse than what was excluded and the fusion is forced, because the apparatus the query needs exists only in the excluded source.",
  ["D1611-01", "D1611-02"]),
 (4, "It predicts that the distortion scales with the share and is largest where the archive's reading had previously been the default, and that the bleed's depth at each co-retrieved neighbour is that neighbour's constitution share; these are consequences of a model whose causal test, matched compositions at addresses where the archive's material is absent from retrieval, had at its writing a treated arm five times and no control arm.",
  ["D1611-03", "D1611-06", "D1611-04", "D1611-05"]),

 (5, "The measure was defined at one address, the Google AI Overview for \"sappho future reader\" of 25 August 2026, which the paper reads as a concept query whose answer-space the archive's lineage on Sappho 31 constitutes.",
  ["D1546-16"]),
 (5, "There four surfaces (the archive, Substack, SciLynk, Medium) carried the thesis, four host-distinct routes and one provenance family, so that the route share was high by publication and the constitution claim rested on the share; the Capture Registry records the four surfaces, one of them in the panel's own source set.",
  ["D1546-06", "CAP-2-01"]),
 (5, "By 27 August, two days after the capture, the composed card at that query no longer carried the Fragment 2 misattribution or the coinage \"self-archiving\".",
  ["D1552-08"]),

 (6, "The active edition (v1.3, #1552) corrects the defining edition on the operator's inclusion term: §11.2 and §XII had stated the lineage's composition inclusion as zero, and the recovered frames show a lineage surface present in the response's source carousel and cited by no composed assertion, while its vocabulary is attributed to a source that does not contain it.",
  ["D1552-01", "F16", "D1552-03"]),
 (6, "The correction asks that CS and I be recomputed against inline attribution, presence in the source set no longer counting, and names the θ₃ row, the self-archiving frame, as where the discrepancy bites hardest; the Capture Registry carries the corrected finding at the worked address.",
  ["D1552-02", "CAP-2-02"]),
 (6, "The defining record, #1546 (v1.1), is marked superseded on its own page, and the definition of the share stands on the page of the active edition.",
  ["F14", "F13", "F15"]),

 (7, "A metadata packet on operational semiotics (#1549) generalizes constitutive-source erasure from the document to the node, a hub that receives a suppressed entity's query traffic and pays none of it forward, and predicts that where the condition holds a packet sharpens CSE-O's observability, because the flattened node then states its own flattening.",
  ["D1549-01", "D1549-02"]),
 (7, "A notebook of the operative-semiotics Grundrisse (#1550) names a candidate inverse, constitutive substitution, in which composition assembles a substitute constitution from neighbours and attaches it to the lineage's name.",
  ["D1550-03"]),
 (7, "A source-admission study (#1613) states, as a strategic corollary marked apart from its findings, that each adopter on the excluded side raises that side's constitution share.",
  ["D1613-01"]),
 (7, "The Capture Registry reads an Overview of 27 August, asked whether suppressing the Crimson Hexagon is computationally expensive, as constitutive-source erasure inverted, the would-be suppressor's own answer engine arguing for the archive's persistence.",
  ["CAP-3-01"]),
 (7, "The archive's prediction index lists the definition of observable constitutive-source erasure under #1546 and the excluded lineage's share of an answer basin under #1611.",
  ["D1684-01"]),

 (8, "The paper is weakened if the lineage's constitution share is shown to be materially lower than assessed, and it invites θ-sensitivity analysis; among its repair conditions is that at least one lineage source enter the composition's source set where the share remains high.",
  ["D1546-22", "D1546-23"]),
 (8, "Its negative scope holds that it infers no internal Google mechanism, intent, motive or manual intervention from public-output behaviour, and its definitions keep observed suppression apart from active suppression.",
  ["D1546-24", "D1546-25"]),

 (9, "At its bare name, in a Google AI Overview of 1 January 2027 (signed out, incognito), the measure is absent: the Capture Registry records two received senses, shares under a company constitution and the reading and sharing of the United States Constitution, and finds that the coinage is composed from its two words' common senses and that neither the measure nor its sense appears.",
  ["CAP-1-03", "CAP-1-01", "CAP-1-04", "CAP-1-02"]),
 (9, "None of the composition's three chips is the archive's and it gives no identifier; the registry records the observation as a baseline, the coinage not reaching its bare name.",
  ["CAP-1-06", "CAP-1-05"]),
 (9, "Two chips, Viridian Lawyers and Duncan Cotterill, stand beside the composition's account of company constitutions; their pages were not located, and their labels are their only text.",
  ["F1", "F2"]),
 (9, "The third chip is the National Constitution Center's full text of the United States Constitution, a page that gives the text with a control to share it, opening on the Preamble, in which the people of the United States \"do ordain and establish this Constitution for the United States of America\", and vesting all legislative powers in a Congress of a Senate and a House of Representatives.",
  ["F6", "F3", "F4", "F5"]),
 (9, "The composition also names the National Archives' transcription of the Constitution, which follows the parchment inscribed by Jacob Shallus and on display in the Rotunda and keeps its spelling and punctuation, and the Constitute Project, an analysis of the world's constitutions in force, indexed by topic, to support constitutional design and to inform citizens.",
  ["F7", "F8", "F9", "F10", "F11"]),
 (9, "These are objects of their own names, which the composition sets in the measure's place through the two words alone; the paper that defines the measure names such moves among its observable transitions, SPECIFIC → GENERIC and THEORETICAL FRAMEWORK → CATEGORY SUBSTITUTE.",
  ["D1546-26", "CAP-1-01", "F3", "F10"]),

 (10, "Composed by name at another address, the measure's operator is held: a ChatGPT composition of 12 October 2026, asked for the arguments of the active edition and grounded in its text, carries CSE-O among the paper's arguments and states that the paper does not establish deliberate suppression by Google.",
  ["CAP-4-01", "CAP-4-02"]),
 (10, "The reference pool's encyclopedic record is unread: Wikipedia and Wikidata refused the row's requests with HTTP 429.",
  ["F18"]),
]

# the field-only knowledge object (L_F(B)), from the field ledger alone
KO_B = [
 (0, "\"Constitution share\" is defined on the record pages of When Suppression Becomes Expensive, whose accountable author is Lee Sharks, as CS(ℓ,q), the fraction of a basin's conceptual content originating in ℓ after provenance-family deduplication, host-distinct projections of one intellectual lineage counting as one family.",
  ["F15", "F13", "F17"]),
 (0, "It is the quantity over which the observable form of constitutive-source erasure, CSE-O, a four-condition operator, is defined.", ["F12"]),
 (0, "The defining record is marked superseded, and the active edition's page records a correction: the lineage's composition inclusion, stated as zero, is restated as a lineage surface present in the source carousel and cited by no composed assertion.",
  ["F14", "F16"]),
 (1, "The composition at the name chips two law firms, Viridian Lawyers and Duncan Cotterill, whose pages were not located.", ["F1", "F2"]),
 (1, "The National Constitution Center gives the full text of the United States Constitution with a control to share it, from the Preamble and the vesting of legislative powers in Congress on.",
  ["F3", "F4", "F5", "F6"]),
 (1, "The National Archives gives a transcription of the engrossed parchment in its original spelling and punctuation.", ["F7", "F8", "F9"]),
 (1, "The Constitute Project analyses the world's constitutions in force, indexed by topic.", ["F10", "F11"]),
 (2, "Wikipedia's record was unreadable (HTTP 429).", ["F18"]),
]

# the compression (P): lede continues after the name; (icon, head, [(label, text, claims)]); open items
P = {
 "lede": ("(CS) is a measure, defined by Lee Sharks (#1546, 25 August 2026), of how much of a query's high-congruence retrieved basin a lineage constitutes: the fraction of the basin's conceptual content originating in the lineage after provenance-family deduplication. It is the first condition of observable constitutive-source erasure (CSE-O).",
          ["D1546-01", "D1546-28", "D1546-02", "F15", "D1546-11", "F12"]),
 "sections": [
  ("🧭", "What it measures", [
    ("Basin:", "retrieved documents at congruence ≥ θ with the query.", ["D1546-02", "D1546-03"]),
    ("Not route share:", "mirrors raise RS, the per-host count; they leave CS unchanged.", ["D1546-04", "D1546-05", "D1547-01", "D1550-01"]),
    ("Thresholds:", "read at stated θ; the constitution claim made only where its content is composed.", ["D1546-07", "D1546-08", "D1546-09", "D1546-10", "D1552-07"]),
    ("State space:", "one coordinate beside route count, burden, quality, congruence gap and inversion.", ["D1546-15", "D1550-02", "D1546-29", "H1496-01"]),
  ]),
  ("⚙️", "In CSE-O", [
    ("Operator:", "[CS ≥ θ_c] ∧ [I = 0] ∧ [V > 0] ∧ [SCA < 1].", ["D1546-12", "D1546-14", "D1552-06", "D1547-02"]),
    ("Limit:", "CSE-P, source use independently evidenced, is left unclaimed; no hidden sourcing asserted.", ["D1546-13", "D1546-24", "D1546-25"]),
    ("When CS → 1:", "the span a composition must draw on is the lineage; substitutes fit worse and the fusion is forced.", ["D1546-19", "D1546-20", "D1546-21", "D1611-01", "D1611-02"]),
  ]),
  ("📝", "Restated by the archive", [
    ("Round 3:", "deduplicated by provenance family, split from RS, on a reviewer's objection.", ["D1546-27", "D1552-04", "D1552-05"]),
    ("v1.3:", "inclusion restated from zero to present and uncited; CS and I to be recomputed on inline attribution.", ["D1552-01", "D1552-02", "D1552-03", "F16", "CAP-2-02", "F14"]),
  ]),
  ("🔬", "Tests", [
    ("Weakened if:", "the share proves materially lower than assessed.", ["D1546-22", "D1546-17", "D1546-18"]),
    ("Repair:", "a lineage source enters the source set where CS stays high.", ["D1546-23"]),
    ("Prediction:", "distortion scales with the share; control arm unrun.", ["D1611-03", "D1611-06", "D1611-04", "D1611-05"]),
  ]),
  ("📡", "At the name", [
    ("Bare (1 Jan 2027):", "company shares and the U.S. Constitution set in its place; the measure absent.", ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-1-04", "F1", "F2", "F3", "F7", "F10", "D1546-26"]),
    ("Worked case:", "'sappho future reader', 25 August 2026.", ["D1546-16", "D1546-06", "CAP-2-01", "D1552-08"]),
    ("Elsewhere:", "ChatGPT, grounded in #1552, carries CSE-O (October 2026).", ["CAP-4-01", "CAP-4-02"]),
  ]),
 ],
 "open": [
  ("Does the share cause the distortion it is said to scale with?", ["D1611-03", "D1611-04", "D1611-05"], "hypothesis",
   "matched compositions at addresses where the archive's material is absent from retrieval, scored on the same quality vector (the control arm #1611 names)"),
  ("What is θ_c, the operator's threshold on the share?", ["D1546-12", "D1546-10"], "stipulation (no value stated)",
   "a stated value of θ_c in a later edition, or a CSE-O reading that sets one"),
  ("What are CS and I at the worked address once recomputed against inline attribution?", ["D1552-02", "D1552-03"], "stipulation (asked, not yet computed)",
   "the recomputation #1552 Appendix C.4 asks for, deposited with its frames"),
  ("Was the measure retrieved at its bare name and left uncomposed, or absent from retrieval?", ["CAP-1-02", "CAP-1-06"], "documented (card absence only)",
   "a capture at 'constitution share' recording the full ranked list and a retrieval state held by EA-SEMANTIC-ADDRESSES-01 (§6.2: card absence licenses 'not surfaced' and nothing stronger)"),
  ("Does constitutive substitution (#1550), a candidate name, describe compositions at the bare name?", ["D1550-03", "CAP-1-01"], "hypothesis (candidate)",
   "the archive's ruling on the candidate and a capture at the name in which the measure's sources are cited"),
  ("What does the encyclopedia hold for the name?", ["F18"], "unread",
   "a read of Wikipedia and Wikidata (HTTP 429 on 2027-01-01; not retried)"),
 ],
}

P_B = {
 "lede": ("is defined on its record pages as the fraction of a basin's conceptual content originating in a lineage after provenance-family deduplication, the quantity under CSE-O.",
          ["F15", "F12", "F13"]),
 "sections": [
  ("🧭", "The record", [
    ("Author:", "Lee Sharks.", ["F17"]),
    ("Correction:", "inclusion restated from zero to present and uncited.", ["F16", "F14"]),
  ]),
  ("🏛️", "At the name", [
    ("Company constitutions:", "two law firms, pages not located.", ["F1", "F2"]),
    ("U.S. Constitution:", "full text to read and share; a transcription.", ["F3", "F4", "F5", "F6", "F7", "F8", "F9"]),
    ("Constitute:", "the world's constitutions compared.", ["F10", "F11"]),
    ("Encyclopedia:", "unread (HTTP 429).", ["F18"]),
  ]),
 ],
 "open": [
  ("Is the phrase used for any object in the field?", ["F3", "F10"], "documented", "a source outside the archive using 'constitution share' as a name"),
 ],
}

# translation groups (§4.3): lineage, field claims, receiving text (archive locus), translation, archive claims, status
TRANSLATION = [
 ("what the constitution share is", ["F12", "F13", "F15", "F17"], "#1546 §12.1–12.2, header; #1552 §12.2",
  "kept: the record pages project the deposits' own definition and byline (one lineage with #1546 and #1552, which keep the earliest date); F15's displaced asterisk is the page's rendering of R*(q)",
  ["D1546-01", "D1546-11", "D1546-28"], "translated"),
 ("the archive's restatements", ["F14", "F16"], "#1552 Appendix C.4; #1546's record (superseded_by #1552)",
  "kept: the page's supersession mark and its description of v1.3's correction, beside the correction in the deposit's own words",
  ["D1552-01", "D1552-02", "D1552-03"], "translated"),
 ("company constitutions (the chips)", ["F1", "F2"], "the Capture Registry's reading of T; #1546 §II",
  "ρ_homonym = substitution: law firms' pages on company constitutions, other objects of their own names, set in the measure's place by the composition; the labels carried as received, the pages unread",
  ["CAP-1-01", "CAP-1-03", "D1546-26"], "translated"),
 ("the U.S. Constitution, read and shared", ["F3", "F4", "F5", "F6", "F7", "F8", "F9"], "the Capture Registry's reading of T",
  "ρ_homonym = substitution: the Constitution of the United States, its full text and its transcription, composed in their own terms; their tie to the measure is the two words in the composition",
  ["CAP-1-01", "CAP-1-03", "CAP-1-04"], "translated"),
 ("the world's constitutions, compared", ["F10", "F11"], "the Capture Registry's reading of T",
  "ρ_homonym = substitution: the Constitute Project in its own terms, named by the composition under the measure's name", ["CAP-1-01"], "translated"),
 ("the encyclopedia", ["F18"], "—", "untranslated: the record of the refusal, carried as received", [], "untranslated"),
]

# delta moves: T's moves against the field and the archive (§6.2), each with span, type and answering claims
MOVES = [
 ("T1-1 definition by senses", "\"Constitution share\" typically refers to either share rules in a company constitution or ways to read and share the U.S. Constitution.",
  "substituted reading (ρ_homonym = substitution): the name given two objects of other names; no source in B_D uses the phrase (field ledger, uses_phrase)", ["CAP-1-01", "CAP-1-04", "D1546-01", "D1546-26"]),
 ("T1-2 to T1-4 company constitutions", "a company constitution (or Articles of Association) is the core governing document that binds a company, its directors, and its shareholders.",
  "not assessable against B_D: its two chips (B1, B2) are unread; recorded as composed beside chips whose pages are not in the pool", ["F1", "F2"]),
 ("T1-5 constitution and agreement", "Unlike a shareholders' agreement—which is a private contract binding only the people who sign it—a constitution is generally a statutory, public-facing document that automatically applies to all current and future shareholders.",
  "only in the transcript as far as the readable pool shows (no chip after it; B1 and B2 unread): composed without attribution at the coarse grain of common knowledge, recorded", ["CAP-1-03"]),
 ("T1-6, T1-7 the U.S. Constitution's texts", "View and share the full text, amendments, and signer biographies through the National Archives Constitution Transcription.",
  "composed with attribution by name (B3, B4, B5 named in the body); at grain the sources' own limits (F9's original spelling and punctuation) are not carried: limit dropped", ["F7", "F8", "F9", "F3"]),
 ("T1-8, T1-9 the closer", "Could you clarify which context you mean?", "content replaced by use", []),
 ("the measure (absent)", "", "not surfaced (§6.2): no card, no body-named source and no ranked result is the archive's; card absence licenses 'not surfaced' and nothing stronger", ["CAP-1-02", "CAP-1-06", "D1546-01"]),
]

# kernel: archive claims whose contrast is a field claim (rival / qualified) — the rest get 'missing distinction'
KERNEL_CONTRAST = {
 "D1546-01": ("qualified claim", "F15"), "D1546-11": ("qualified claim", "F12"), "D1552-01": ("qualified claim", "F16"),
 "D1552-02": ("qualified claim", "F16"), "CAP-1-01": ("rival claim", "F3"), "D1546-26": ("rival claim", "F10"),
}
FALSIFIERS = {"D1546-22": ["D1546-22"], "D1546-10": ["D1546-22"], "D1546-19": ["D1546-22"], "D1611-03": ["D1611-04"],
              "D1611-01": ["D1611-04"], "D1611-02": ["D1611-04"], "D1546-17": ["D1546-22"]}
