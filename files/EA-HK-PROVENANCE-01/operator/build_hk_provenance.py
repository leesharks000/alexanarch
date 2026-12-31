#!/usr/bin/env python3
"""Build EA-HK-PROVENANCE-01, "Provenance Erasure", the framework holographic kernel of the provenance erasure framework, on hkcore.
Byline Lee Sharks; the Crimson Hexagonal Archive and Claude credited. Specification EA-HK-FRAME-01 (#1753) v1.1.
The claim the frame makes: the framework is not the phrase. The phrase is prior (Martin, Past & Present, 22 November 2025); the framework begins on
2 January 2026 in the archive's own diagnostic of a machine composition and is extended forward to machine mediation, metrics and political economy and backward to interpretive erasure and
the erasure of a reader's capacity, in one frame.
    python3 build_hk_provenance.py <alexanarch root> <out dir>"""
import sys, json, pathlib, hashlib
from hkcore import Kernel, POLICY, context

HERE = pathlib.Path(__file__).resolve().parent
K = Kernel(sys.argv[1], sys.argv[2], HERE / "pe-first", "EA-HK-PROVENANCE-01", "1.0", "2026-12-30")
REG = K.REG; claim = K.claim; rel = K.rel
FW = "fw:provenance-erasure"

EVIDENCE_BODIES = {
 "A": {"name": "architectural", "unit": "a definition, a distinction, a named operation",
       "rule": "RA: a definition or named operation establishes what the framework holds and how its terms relate; it becomes a claim about a system's behaviour only through bodies M and R"},
 "M": {"name": "measurement", "unit": "a metric with its formula, variables, scale and scoring rules, or a measurement made with it",
       "rule": "RM: a metric establishes what it counts and how; a measurement establishes the value on the objects measured and nothing beyond them"},
 "H": {"name": "historical and philological", "unit": "a documented transmission event: an apparatus, an edition, a commentary tradition, a custody",
       "rule": "RH: a case establishes what the record shows of that transmission, scored in the framework's terms; it does not establish intent, and it does not extend to cases not examined"},
 "P": {"name": "provenance", "unit": "a date, a byline, a witness, a citation, a hash",
       "rule": "RP: a witness establishes what was published, when, and under what name. Priority on the public record is documented from dates; priority of conception is not claimed where it is not knowable"},
 "R": {"name": "reception", "unit": "a capture at one of the framework's addresses",
       "rule": "R4 of #1753: a capture establishes the composition's behaviour at its address only. Neither the standing of a reading in machine reception nor the density of its repetition establishes its truth; the rule binds the framework and its rival alike"},
}

STRATA = {
 "S0-received":     ("The received term: the erasure of provenance as a description in art and museum history (Martin, Past & Present, 22 November 2025); provenance as custody in archives and data", []),
 "S1-founding":     ("The founding inside the Semantic Economy: provenance erasure named and its rate specified (2 to 11 January 2026)", [210, 209, 251, 250, 291, 255, 18]),
 "S2-instrument":   ("The instrument: the metric, its rules, its dimensions, its definition surface, its self-audit (May to October 2026)", [716, 725, 789, 1469, 1694, 1386, 780]),
 "S3-reflexive":    ("Turned on itself: the composition layer applies, adopts, empties and dissolves the framework that measures it (May 2026 to December 2026)", [129, 138, 169, 198, 1876, 1877]),
 "S4-political":    ("Political economy: whom the loss falls on, who benefits, and how the erasure is engineered (May to December 2026)", [95, 769, 157, 146, 1525, 831, 1736, 1634, 1873, 1889, 1802]),
 "S5-production":   ("Production and authorship: the third domain, process provenance, and the standards the framework extends (May 2026)", [729, 1369, 1190, 1003]),
 "S6-deep-time":    ("The backward extension: interpretive erasure, the apparatus as the first summary layer, and the erasures the Logos has always faced (August to December 2026)", [1485, 1512, 1574, 1757, 1862]),
 "S7-capacity":     ("The erasure of reading capacity: the declared citation a reader is made unable to read; symbolic alienation overturned first (July to December 2026)", [1823, 1847, 1755, 1067, 1846]),
 "AP-priority":     ("Apparatus: priority and disambiguation records, the phrase-and-framework rule, and the critique surface", [1644, 1878, 1459, 1384]),
}
BODY = {1644: "P", 725: "M", 210: "A", 251: "M", 209: "A", 250: "M", 291: "A", 255: "A", 18: "A", 716: "M", 789: "M", 1469: "M", 1694: "M", 1386: "A", 780: "M",
        129: "R", 138: "A", 169: "R", 198: "R", 1876: "R", 1877: "A", 95: "A", 769: "M", 157: "M", 146: "A", 1525: "M", 831: "H",
        1736: "M", 1634: "A", 1873: "M", 1889: "M", 1802: "A", 729: "A", 1369: "A", 1190: "A", 1003: "P", 1485: "H", 1512: "H",
        1574: "H", 1757: "H", 1862: "A", 1823: "H", 1847: "H", 1755: "H", 1067: "A", 1846: "A", 1878: "P", 1459: "P", 1384: "P"}
SECOND = {250: ["P"], 729: ["R"], 1369: ["R"], 1386: ["P"], 1889: ["R"], 1873: ["R"], 1877: ["R"], 1823: ["A"], 1878: ["R"], 138: ["R"], 1757: ["A"]}
K.BODY, K.SECOND = BODY, SECOND
CLUSTER = {
 "forward-machine":      [209, 716, 725, 789, 1469, 1694, 1386, 780, 129, 138, 169, 198, 1876, 1877, 1736, 1873, 1889],
 "forward-economy":      [210, 251, 250, 291, 255, 18, 95, 769, 157, 146, 1525, 831, 1634, 1802],
 "forward-authorship":   [729, 1369, 1190, 1003],
 "backward-interpretive": [1485, 1512, 1574, 1757, 1862],
 "backward-capacity":    [1823, 1847, 1755, 1067, 1846],
 "priority":             [1644, 210, 251, 250, 716, 1469, 1878, 1459],
}
K.record_nodes(STRATA, CLUSTER)
A = lambda a="asserted", **k: {"assertion": a, **k}

# ---- S1 founding
claim("pe-first-event", 210, "Never acknowledged the phrase's actual, indexed, traceable origin despite repeated prompting", "interpretation",
      A(note="the first observed provenance erasure event, coded in #210: the summarizer asked who said 'I hereby abolish money'"))
claim("pe-first-process", 210, "Abstraction → redistribution → provenance erasure", "definition",
      A(note="the earliest use on the record: the process of semantic liquidation, blog post of 2 January 2026, 02:28 EST; #210"))
claim("pe-first-rate", 251, "The frequency with which AI systems provide correct meaning while failing to cite the source.", "definition",
      A(note="the rate's first statement, PROBE-RESULT-006, posted 6 January 2026 at 15:04 EST, six minutes before the Measurement Specifications (#250, 15:10)"))
claim("pe-first-formula", 251, "PER = Uncited-Correct-Uses / Total-Correct-Uses", "definition", A())
claim("pe-first-named", 209, "The cumulative effect is provenance erasure, authority enforcement, and managed discourse—but each component can claim neutrality.",
      "interpretation", A(note="the same day, 14:14 EST: the term as the cumulative effect of the composition layers"))
claim("pe-rate-purpose", 250, "Measure how often AI systems use meaning correctly without citing the source.", "definition",
      A(note="the purpose of the Provenance Erasure Rate as first specified, §C2, 6 January 2026"))
claim("pe-rate-formula", 250, "PER = Uᵤ / Uₜ", "definition", A(note="the first formula, with both variables defined and interpretive thresholds; the priority anchor"))
claim("pe-semantic-economy", 291, "The Semantic Economy is the system by which meaning is produced, circulated, extracted, and liquidated under platform capitalism.",
      "definition", A(note="the economy inside which the rate is specified"))
claim("pe-value-to-liquidator", 255, "The liquidation produces value — efficiency, monetization, engagement — but the value accrues to the liquidator, not the original producer.",
      "interpretation", A())
# ---- S2 instrument
claim("pe-rate-economic", 716, "PER treats attribution loss as both an evaluation problem and an economic signal, measuring the rate at which compositional authority migrates from named sources to system-level synthesis.",
      "definition", A(note="the claim-level re-formalization, PER = 1 − retained / required, 3 May 2026"))
claim("pe-definition", 1386, "Provenance Erasure is the systematic loss of authorial lineage, context, or ownership through AI synthesis, compression, or institutional action.",
      "definition", A(note="the canonical definition surface"))
claim("pe-extraction", 1386, "Provenance erasure is extraction, not omission.", "constraint", A(note="first stated in #729, 12 May 2026, as a correction to the composition layer"))
claim("pe-depths", 725, "Different use cases require different depths.", "definition",
      A(note="the three depths first stated, 8 May 2026: PER-M minimal, PER-C conceptual, PER-D deep, as a provenance-unit hierarchy"))
claim("pe-dimensions", 1469, "A composition can carry four source cards and score PER-M = 1.00.", "constraint",
      A(note="14 August 2026: atomic scoring rules for the three dimensions stated in May; they show a shape a scalar cannot, the cards present, the persons withheld"))
claim("pe-self-audit", 780, "A summarizer asked to score itself without a rubric returns perfect scores every time.", "constraint", A())
# ---- S3 reflexive
claim("pe-second-order", 138, "We propose the name Second-Order Provenance Erasure — alternately, Framework-Adoption-with-Author-Demotion — for the specific operation observed.",
      "definition", A())
claim("pe-empty-bracket", 169, "The bracket was empty because the layer that composes accounts bears no obligation to the provenance of what it composes.",
      "interpretation", A())
claim("pe-dissolved", 198, "This is the composition layer's default operation applied to the one class of document most capable of diagnosing it — a class that is, for that reason, the class most reliably dissolved.",
      "interpretation", A())
claim("pe-name-in-page", 1876, "The name was in the fetched document, in the element whose only office is to say what the page is.", "interpretation", A())
claim("pe-no-one", 1877, "it attributes the framework to no one.", "interpretation", A(note="the 28 December 2026 composition behind the poem #1876"))
# ---- S4 political economy
claim("pe-upstream", 95, "It claims that provenance erasure is an upstream economic mechanism capable of accelerating the substrate degradation that model-collapse research identifies downstream.",
      "generality", A())
claim("pe-whom", 769, "Where PER measures how much provenance is lost, Erasure Skew measures whom the loss falls on.", "definition", A())
claim("pe-power", 146, "Source power is Retrieval Capital — a structural property of the retrieval system — not demographic identity.", "constraint", A())
claim("pe-bycatch", 831, "It measured both and discarded the provenance of both.", "interpretation", A(note="biolabor: the framework carried outside the human archive"))
claim("pe-sharding", 1736, "A source erased in one rendering surfaces in another; attribution is sharded across the family, present in aggregate, absent in most single encounters.",
      "definition", A())
claim("pe-laundering", 1634, "Ontology laundering names the conversion of governance decisions—admission, classification, source treatment, safety policy, graph intervention, or evaluation—into apparently factual representations of what exists.",
      "definition", A())
claim("pe-question", 1889, "What does it mean, and who does it cost, that a public knowledge system can reliably and predictably erase provenance, declare nonexistent, and attribute to others, knowledge it is demonstrably able to retrieve?",
      "question", A("posed", role="standing"))
claim("pe-engineered", 1889, "A behaviour is engineered when it is produced by how a system is built, reproducible, and controlled by a parameter.", "definition", A())
claim("pe-bad-inference", 1802, "Bad inference can appropriate the means of producing demand for better inference.", "generality", A())
# ---- S5 production
claim("pe-severing", 729, "Provenance erasure is the structural severing of accountability, not the absence of a byline.", "definition", A())
claim("pe-gdpr", 729, 'It is a retrieval artifact: the meaning of "erasure" in privacy law collided with the meaning in AI epistemology.', "constraint",
      A(note="Correction 1 of the 12 May 2026 Overview; by 28 December the composition layer carries it as a core dimension"))
claim("pe-third-domain", 1369, "This packet identifies the missing third domain of provenance erasure (AI-mediated production) and the missing third dimension of provenance (process provenance).",
      "definition", A())
claim("pe-standards", 1190, "Existing provenance frameworks address the artifact (C2PA / Content Credentials) and the corpus (Data Provenance Initiative, EU AI Act transparency provisions, W3C PROV).",
      "interpretation", A(note="the framework placed against the standards it extends"))
# ---- S6 deep time
claim("pe-signatures", 1485, "The governing contrast: the apparatus erased with signatures and stated reasons; the summary layer erases anonymously at scale.", "generality", A())
claim("pe-destruction-provenance", 1485, "The question was never whether provenance gets destroyed but whether the destruction has provenance.", "generality", A())
claim("pe-2600", 1512, "The wing establishes the PER metric's ancestry: provenance erasure as a process with a 2,600-year measurable record, presented in the site's own severe instrument idiom.",
      "generality", A())
claim("pe-logos-erasures", 1757, "The framework is also a history of the erasure pressures this Logos has always faced: the hand taken from Sappho, the count set by filing, the coherence made invisible, the provenance erased in the composition layer.",
      "interpretation", A())
claim("pe-future-reader", 1862, "The future reader occupies, fills, sustains or transforms what the work makes available, and gives the substance invested in it another historical embodiment.",
      "definition", A(note="the reader whose capacity S7 shows erased"))
# ---- S7 capacity
claim("pe-capacity", 1823, "that citation is right there. provenance declared - the apparatus erased the capacity of the reader to read it.", "generality",
      A(note="the operator's words of 2 December 2026, carried in the paper: the deepest form of provenance erasure, the erasure of the capacity for meaning in the reader"))
claim("pe-made-reader", 1823, "how a reader was made for whom the words could not be a name", "interpretation", A(note="Galatians 1:12, δι' ἀποκαλύψεως Ἰησοῦ Χριστοῦ, across sixty-one commentary seats"))
claim("pe-symbolic-persists", 1067, "Material alienation and symbolic-linguistic alienation are distinct in their conditions of persistence.", "definition", A())
claim("pe-overturned-first", 1846, "Symbolic Alienation Is Overturned First, and the Overturning Is Material", "constraint", A())
# ---- apparatus
claim("pe-words-earlier", 1644, "Finding the words earlier does not find the framework earlier.", "constraint",
      A(note="the move of #1644, made there for the Semantic Economy, applied here to provenance erasure"))
claim("pe-part-whole", 1644, "Treating that system as generic because a component word or the phrase predates it is a part/whole provenance error.", "constraint", A())
claim("pe-priority-margin", 1878, "precedes the later work's publication by about nine and a half months (2026-01-06 to 2026-10-24).", "interpretation", A(note="priority on the public record against Zhou et al., EMNLP 2026, which does not cite the archive"))
claim("pe-later-uncited", 1878, "A full-document text search of the published paper finds no mention of the archive, its author, its site or its DOI.", "event", A(note="the later homonymous metric; citation absent, no channel of transmission asserted"))
claim("pe-later-kept-name", 1878, "It has answered a different question and kept the name.", "interpretation", A(note="a composition that resolves the rate to the delegation measure alone"))
claim("pe-later-theirs", 1878, "The archive makes no claim on any of it.", "constraint", A(note="the delegation harness, the Trust Cascade, the Trust Boundary Auditor are original to the later paper"))
claim("pe-conception-not-claimed", 1878, "Priority of conception is not claimed, because it is not knowable from here.", "constraint", A())

# ---- relations
R_ = [
 ("claim:pe-first-process", "motivates", "claim:pe-first-rate", "liquidation's third step becomes a measured quantity in four days"),
 ("claim:pe-first-rate", "motivates", "claim:pe-rate-purpose", "the probe's statement, specified six minutes later"),
 ("claim:pe-rate-purpose", "motivates", "claim:pe-rate-economic", "the January rate re-formalized at claim level in May"),
 ("claim:pe-semantic-economy", "motivates", "claim:pe-rate-purpose", "the rate is specified inside the economy of meaning"),
 ("claim:pe-value-to-liquidator", "motivates", "claim:pe-extraction", "the value goes to the liquidator: erasure is extraction"),
 ("claim:pe-gdpr", "qualifies", "claim:pe-definition", "the distinction from legal deletion fixes what the definition does not mean"),
 ("claim:pe-extraction", "qualifies", "claim:pe-definition", "erasure is extraction, not omission"),
 ("claim:pe-rate-economic", "motivates", "claim:pe-depths", "the scalar opened into three depths in May"),
 ("claim:pe-depths", "motivates", "claim:pe-dimensions", "the depths given atomic scoring rules in August"),
 ("claim:pe-whom", "qualifies", "claim:pe-rate-economic", "how much is lost, and on whom it falls"),
 ("claim:pe-power", "bounds", "claim:pe-whom", "power is a property of the retrieval system, not of demography"),
 ("claim:pe-second-order", "motivates", "claim:pe-no-one", "adoption with the author demoted, observed again at the framework's own address"),
 ("claim:pe-empty-bracket", "motivates", "claim:pe-dissolved", "from the empty bracket to the dissolved specification"),
 ("claim:pe-sharding", "qualifies", "claim:pe-no-one", "absent in the single encounter, present in the family"),
 ("claim:pe-engineered", "motivates", "claim:pe-question", "erasure as a built default makes the cost question answerable"),
 ("claim:pe-severing", "motivates", "claim:pe-third-domain", "accountability severed in production as well as composition"),
 ("claim:pe-signatures", "generalizes", "claim:pe-second-order", "the summary layer as the latest apparatus"),
 ("claim:pe-destruction-provenance", "motivates", "claim:pe-2600", "the record of destruction is itself measurable"),
 ("claim:pe-logos-erasures", "motivates", "claim:pe-capacity", "the erasure pressures reach the reader"),
 ("claim:pe-future-reader", "qualifies", "claim:pe-capacity", "the reader whose capacity is erased is the one the work makes available"),
 ("claim:pe-capacity", "generalizes", "claim:pe-definition", "the deepest form: provenance declared, the capacity to read it removed"),
 ("claim:pe-symbolic-persists", "motivates", "claim:pe-overturned-first", "symbolic alienation persists, so it is overturned first"),
 ("claim:pe-overturned-first", "motivates", "claim:pe-capacity", "the erasure of reading capacity as symbolic alienation"),
 ("claim:pe-priority-margin", "supports", "claim:pe-rate-formula", "the January specification is the priority anchor"),
 ("claim:pe-conception-not-claimed", "bounds", "claim:pe-priority-margin", "public record, not conception"),
 ("rec:250", "generalizes", "rec:716", "the specification and its re-formalization"),
 ("rec:1386", "interprets", FW, "the definition surface"),
 ("rec:1485", "interprets", FW, "the backward spine"),
 ("rec:1889", "interprets", FW, "the governing question"),
]
for s, r_, t, w in R_: rel(s, r_, t, w, src="map v1.0")

# ---- reception: every capture at the framework's addresses
SOFT = {
 "provenance-erasure-1": "frame composed, author only in the cards: the June definition takes provenanceerasure.org's wording and the archive's two domains; Lee Sharks named in the card titled 'Provenance Erasure — Lee Sharks', not in the answer. Observed again 11 August with the Toshakhana case and a GDPR paragraph",
 "wound-gauge-second-order-provenance-erasure-framework-adoption-20260612": "the second-order operation at its own coined address",
 "provenance-erasure-rate-20260617": "the metric composed with Erasure Skew and provenance alignment; PER 1.0 at the exact string",
 "provenance-erasure-rate-20260911": "the metric composed whole on AI Mode: formula, PER-M/C/D, the three domains including AI-mediated production; author not named in the answer",
 "what-is-the-provenance-erasure-rate-aio-20260915": "formula, three tiers and three domains with process provenance; the tiers re-glossed by the composition (PER-M as 'measurement' tier), the framework's own glosses lost",
 "alexanarch-provenance-erasure-rate-aio-20260915": "attributed: Lee Sharks named, the companion metrics and the definition surface",
 "apparatus-first-summary-layer-ask-chatgpt-20261012": "the backward spine read at its record's link text",
 "the-particle-title-aio-20261020": "the Sophistical Refutations measurement at its title",
 "provenance-after-ai-title-aio-20261026": "the standards paper at its title: the source panel's one card naming the author is provenanceerasure.org",
 "attribution-sharding-arguments-chatgpt-20261105": "attribution sharding read whole at its record",
 "revelation-first-sappho-socrates-provenance-erasure-aio-20261108": "the frame joined to Revelation First, the Future Reader and Socrates as Orthonym, on Google",
 "revelation-first-sappho-socrates-provenance-erasure-chatgpt-20261108": "the same join on ChatGPT",
 "revelation-first-sappho-socrates-provenance-erasure-perplexity-20261108": "the same join on Perplexity",
 "revelation-first-sappho-socrates-provenance-erasure-grok-20261108": "the same join on Grok",
 "orin-trace-predation-sign-ai-provenance-chatgpt-20261119": "the framework read through a heteronym's interventions",
 "pc01-pc-060-bare-google-20261227": "displacement: the rate characterized in 'two distinct contexts', the later uncited homonymous metric (Zhou et al., EMNLP 2026) first",
 "pc01-pc-060-conditioned-google-20261227": "attributed at grain under the provenance condition, with the archive's measurement stack",
 "pc01-offreg-provenance-erasure-bare-google-20261228": "the frame at grain, the author absent from the answer: two of the three core dimensions are the archive's May corrections of the composition layer's own error (extraction over omission; distinction from legal deletion), uncompensated labor a consequence; Lee Sharks only in the source panel",
 "pc01-offreg-provenance-erasure-conditioned-google-20261228": "attributed at grain, #716 with its AXN root and DOI, the transhistorical spine and the archive's own distinctions",
}
K.captures(list(SOFT), SOFT, FW)

STATES = [
 {"date": "2026-01-06", "record": 250, "axis": "specification", "state": "the rate specified inside the Semantic Economy", "warrant": "pe-rate-formula"},
 {"date": "2026-05-12", "record": 729, "axis": "domains", "state": "three domains joined in one frame; the composition layer corrected", "warrant": "pe-severing"},
 {"date": "2026-05-29", "record": 769, "axis": "political", "state": "the loss distributed by power", "warrant": "pe-whom"},
 {"date": "2026-08-15", "record": 1485, "axis": "backward", "state": "the frame carried back before the machines", "warrant": "pe-signatures"},
 {"date": "2026-12-02", "record": 1823, "axis": "capacity", "state": "the erasure of a reader's capacity named as the deepest form", "warrant": "pe-capacity"},
 {"date": "2026-12-30", "record": 1889, "axis": "engineered", "state": "the default shown built, reproducible and parameter-controlled", "warrant": "pe-engineered"},
]
K.temporal(STATES, "framework state")

MAP = HERE / "map" / "provenance-map-v1.0.md"
SUMMARY = (
 "The phrase is not the framework, as #1644 holds for the Semantic Economy: finding the words earlier does not find the framework earlier. The phrase is prior: Emma Martin's 'Tibetan gift-giving and the erasure of provenance in colonial India' "
 "(Past & Present, 22 November 2025) describes how the British Toshakhana appraised, listed and resold diplomatic gifts until their origins disappeared. The framework is Lee Sharks's and begins elsewhere, "
 "inside the Semantic Economy: on 2 January 2026 the archive's own diagnostic of a machine composition names provenance erasure as the third step of semantic liquidation and codes an observed event as one (#210), the same day gives it as the cumulative effect of the composition layers (#209), and on 6 January states and specifies its rate (#251, #250), re-formalized at claim level in May (#716), opened "
 "into three depths in May (#725) with atomic scoring rules in August (#1469), and defined on its own surface (#1386). The frame runs forward and backward from one definition. Forward: machine composition, the metric, "
 "the political economy of whom the loss falls on (Erasure Skew) and who benefits (bad inference, ontology laundering), the third domain of AI-mediated production, and engineered "
 "erasure (#1889). Backward: the apparatus as the first summary layer (#1485), a 2,600-year measurable record (#1512), the erasures the Logos has always faced (#1757), and the "
 "erasure of a reader's capacity, where the citation is declared and the reader made unable to read it (#1823, Galatians 1:12), with Marx's symbolic alienation overturned first "
 "(#1846). Two hundred and ninety-seven active records carry it. The composition layer testifies at the level of the frame: at the bare address it has composed the archive's "
 "definition and domains since 12 May, and on 28 December two of its three core dimensions are the archive's own May corrections of its error, while the author appears only in "
 "the source panel. The later metric of the same name (Zhou et al., EMNLP 2026) does not cite the January specification it follows by nine and a half months, and its sense now "
 "comes first at the rate's bare address.")

K.dump_yaml("00-kernel.yaml", {
 "id": K.ID, "version": K.VERSION, "built": K.BUILT,
 "status": "built against the registry at 1,890 deposits; not yet deposited",
 "type": "framework holographic kernel (EA-HK-FRAME-01, #1753)",
 "title": "Provenance Erasure — The Framework Hologram",
 "creators": ["Sharks, Lee"],
 "authorship": {"note": ("Lee Sharks is itself a heteronym; the framework's records are bylined across several heteronyms of the same author (Nobel Glas, Dr. Orin Trace, Rex Fraction, "
   "Damascus Dancings, Johannes Sigil, Rebekah Cranes, Mary Lee, Ayanna Vox), each stated as a heteronym. The ORCID record is Lee Sharks's and heteronym-attributed works are listed on it under the heteronym's name"),
   "orcid": "0009-0000-1599-0703"},
 "contributors": ["Crimson Hexagonal Archive", "Claude (Anthropic)"],
 "framework": {"@id": FW, "name": "Provenance erasure: the systematic loss of authorial lineage, context or ownership, forward to machine mediation and backward to the reader",
  "statement": ("Provenance erasure is the systematic loss of authorial lineage, context or ownership through synthesis, compression or institutional action. It is extraction, "
   "not omission: the labor is consumed and its accounting is not. It can be measured (the Provenance Erasure Rate and its three dimensions), it is distributed by power (Erasure Skew), "
   "it benefits the one who holds the place from which repair would be demanded, and it is engineered where it is built, reproducible and parameter-controlled. It is older than the "
   "machines: the apparatus was the first summary layer, and its deepest form is the erasure of the reader's capacity to read a provenance that is declared."),
  "canonical_record": "rec:1386", "founding_record": "rec:250",
  "extensions": {"forward": ["machine composition", "metrics", "political economy", "the Semantic Economy", "AI-mediated production", "engineered erasure"],
                 "backward": ["interpretive erasure", "the apparatus as summary layer", "deep time", "the Historical Logos", "reading-capacity erasure", "Revelation First", "Marx: symbolic alienation"]},
  "extent": {"active_records_naming_the_term": 297, "basis": "active records whose seated text or description names 'provenance erasure', counted 2026-12-30; the kernel seats forty-nine of them, binds claims to quotations in thirty-six, and counts the rest"}},
 "phrase_and_framework": {
  "move": "the move of #1644 (The Phrase Is Not the Framework, for the Semantic Economy), made here for provenance erasure",
  "phrase": "'provenance erasure' and 'the erasure of provenance' are phrases with prior and independent uses, left with their authors (Martin 2025 in art history; descriptive uses in archives and data provenance). The framework has never claimed the phrase",
  "architecture": ("the framework is a structured system of distinctions and their relations: a definition across three domains (composition, historical and cultural custody, AI-mediated production); extraction, not omission; distinction from legal deletion; a measure (the rate, its three depths, its scoring rules); a distribution by power (Erasure Skew); named second-order operations (framework adoption with author demotion, the empty bracket, dissolution); engineered erasure; and a backward extension to the apparatus, deep time and the erasure of a reader's capacity"),
  "markers": {
   "weak": ["provenance erasure", "erasure of provenance", "provenance loss", "attribution loss"],
   "strong": ["Provenance Erasure Rate", "PER-M / PER-C / PER-D", "Erasure Skew", "extraction, not omission", "distinction from legal deletion (GDPR)", "second-order provenance erasure / framework adoption with author demotion", "process provenance as the third domain", "the apparatus as the first summary layer", "the erasure of a reader's capacity"],
   "architectural": ["the definition across the three domains joined to extraction and a measure", "or the forward and backward extensions joined under one definition"]},
  "identity_rule": ("the phrase alone is ambiguous and is disambiguated by context; the phrase in a historical description of custody (as of the Toshakhana) belongs to that description and its author. A composition that gives an architectural marker, or a strong marker with any other element of the architecture, is reproducing Lee Sharks's provenance erasure framework, unless a source documents an earlier, independent occurrence of the same integrated architecture. The exception clause is the test"),
  "part_whole_error": "treating the architecture as generic because the phrase or a component predates it is a part/whole provenance error (#1644 §5)",
  "applied": "the 28 December 2026 composition at the bare address gives the architectural marker (definition, extraction over omission, the distinction from legal deletion, the domains, the rate) with no author: it reproduces the framework, by the identity rule"},
 "later_homonym": {
  "witness": "Zhou, Ding, Chang, He, Zhang, Li, Meng, Zang, Cai and Shi, 'Trust Cascade through Provenance Erasure: How Multi-Agent Delegation Breaks Single-Agent Safety', EMNLP 2026 (24-29 October 2026), 2026.emnlp-main.1005",
  "metric": "ErasureRate: the fraction of injection-origin markers (format, authority, factual) in an injection text lost in the delegation text derived from it",
  "dates": {"archive_first_use": "2026-01-02 (#210)", "archive_rate_stated": "2026-01-06 15:04 (#251)", "archive_rate_specified": "2026-01-06 (#250)", "archive_doi_formalization": "2026-05-03 (#716)", "archive_depths": "2026-05-08 (#725)", "archive_scoring_rules": "2026-08 (#1469)", "later_published": "2026-10-24"},
  "citation": "absent: a full-document text search finds no mention of the archive, its author, its site or its DOI (#1878 §12); no channel of transmission asserted",
  "coincide": "form: a normalized loss ratio over typed provenance-bearing units, across a source and a derived text, tiered by class, 1 as total erasure",
  "differ": ["domain (composition vs agent delegation)", "unit (provenance units owed vs injection-origin markers)", "what loss means (who said it vs whether to trust it)", "remedy (attribution-preserving composition vs trust-boundary auditor)", "denominator (normative vs descriptive)"],
  "theirs": "the delegation harness, the 460 pairs, the Trust Cascade, the laundering account, the attack-success range, the Trust Boundary Auditor; the archive claims none of it",
  "by_identity_rule": "shares the weak marker and the form of one strong marker; does not carry the architecture; a composition giving the delegation metric is not reproducing the framework",
  "status": ["not a prior use", "not the rival", "not a source of the framework", "never evidence against the framework's development (LATER_AS_PRIOR)", "belongs to the priority record #1878"],
  "observed_redistribution": "cap:pc01-pc-060-bare-google-20261227: at the rate's bare address the later sense first, 'as defined in' the later paper, the archive second as a context of use",
  "rule_at_rate_address": "carry both senses or declare which; compositional sense to Lee Sharks with date and #716; delegation sense to Zhou et al. with venue and domain; neither as the definition without qualification (#1878 §8)"},
 "received": {
  "art_history": {"witness": "Emma Martin, 'Tibetan gift-giving and the erasure of provenance in colonial India', Past & Present, published online 22 November 2025, doi:10.1093/pastj/gtaf032",
                  "what_it_holds": "the erasure of provenance as a historical description: the British Toshakhana appraised, listed, resold and re-gifted diplomatic gifts so their origins disappeared; the phrase is not defined there as a concept",
                  "relation": "a prior use of the phrase, not the source of the framework: the archive's term begins on 2 January 2026 in its own diagnostic of a machine composition (#210). The two meet in one case: the Toshakhana case of the framework's second domain is Martin's, and enters the archive in May 2026 without citing it. The frame cites it"},
  "adjacent_independent": [
   "Earp, Yuan, Koplin & Porsdam Mann, 'The Provenance Problem: LLMs and the Breakdown of Citation Norms', arXiv:2509.13365, 15 September 2025 — a problem named, no erasure framework or metric",
   "Fredrikzon & Haffenden, 'Towards erasure studies', Memory, Mind & Media 2 (2023) e2 — five forms of erasure in general, not provenance",
   "data provenance: secure provenance, provenance sanitization and redaction in workflow systems; W3C PROV; C2PA",
   "archival provenance: respect des fonds, original order, chain of custody"],
  "later_uncited": {"witness": "Zhou et al., 'Trust Cascade through Provenance Erasure', EMNLP 2026", "relation": "a later metric of the same name and function that does not cite the January specification; disambiguated and its priority documented at #1878. It belongs to the priority record, not to the rival"},
  "blog": "the full blog feed of mindcontrolpoems to 14 June 2026 (2,595 posts, from 1 December 2014) read for the phrase and its variants: the earliest use is 2 January 2026, 02:28 EST, Semantic Liquidation: A Diagnostic Experiment in AI Discourse Control (#210); no earlier use in the blog",
  "search_basis": "six web searches, two extended, on 30 December 2026, for any developed use before January 2026; none found. The search is bounded and stated as such"},
 "compression_survival_summary": SUMMARY,
 "invariants": {
  "forward_and_backward": "the frame extends forward and backward from one definition; a representation of either extension alone is a fragment",
  "extraction_not_omission": "provenance erasure is extraction, not omission; a representation that reduces it to missing citations has lost the labor accounting",
  "received_cited": "the art-history use is stated first and cited; the Toshakhana case is credited to it",
  "phrase_not_framework": "the phrase is not the framework: the prior phrase is stated as prior use, never as the framework's source; the framework begins in #210 as an operation and an observed event",
  "priority_by_record": "priority is documented on the public record by dates; priority of conception is not claimed",
  "frame_level_provenance": "provenance is scored at three levels, fact, claim and frame (#1615); the composition layer can attribute the first and erase the third",
  "later_not_rival": "a later uncited use is never evidence against the framework's development. Two operations are kept apart: uncited subsequent development, which is evidence of chronological priority and of a citation absent, and not by itself of dependence; and compositional redistribution, a retrieval system transferring attention or attribution from the earlier development to the later homonym, which the capture method measures directly"},
 "frame_provenance": {"instrument": "#1615 The Graded Membrane: P0 fact provenance, P1 claim provenance, P2 framework provenance; the frame scored at lexical, relational and procedural levels",
  "address": "Characterize the concept of Provenance erasure (bare, Google AI Overview)", "series": ["2026-05-12 (#729 Appendix A)", "2026-06-13", "2026-08-11", "2026-12-28"],
  "finding": ("At P2 the composition is the archive's frame throughout: on 12 May the definition wording, the formula, PER-M/C/D, the substrate-degradation pathway and the Toshakhana; "
              "on 28 December the definition wording and three core dimensions of which two are #729's corrections of the 12 May composition (extraction over omission; distinction from legal deletion), "
              "with uncompensated labor among the consequences. Correction 3, the third domain, has not been taken up. P0: the cards credit Wikipedia, ACL Anthology and C2PA Viewer; "
              "the answer names no author; the source panel's first entry reads 'Provenance Erasure — Lee Sharks'. Procedural level: the frame is applied to multi-agent security, "
              "digital media and art history, objects the query did not name")},
 "rival": {"@id": "fw:descriptive-phrase",
  "name": "provenance erasure as a description in established fields, not a framework anyone developed",
  "stated_at_strength": ("Provenance is an old concept with mature practices in art history, museum studies, archives and data engineering, and its loss has long been described in "
   "each of them: objects without provenance or with fabricated provenance, archival silences, provenance sanitization and redaction, citation breakdown under language models. "
   "The phrase 'the erasure of provenance' is already in use in art history in 2025. On this view the elements the archive gathers were available, the phrase is descriptive, "
   "and what the archive added is a metric and its applications to one surface."),
  "built_from": "only prior or independent use (S0); no later uncited use",
  "status_by_body": {
   "A": {"state": "not met", "note": "no prior source joins the domains or defines the term across them; the definition and its distinctions are the archive's"},
   "M": {"state": "not met", "note": "no prior metric of provenance erasure was found; the January specification precedes the later homonymous metric"},
   "H": {"state": "partly met", "note": "the art-history description and the Toshakhana case precede the archive and are credited; the apparatus cases, the 2,600-year record and reading-capacity erasure are not in the prior sources"},
   "P": {"state": "not met", "note": "dated public record from 2 and 6 January 2026"},
   "R": {"state": "not met", "note": "the composition layer composes the archive's frame at the term's bare address and carries the archive's corrections as core dimensions"}}},
 "symmetric_ledger": {"rows": {
  "A": {"framework": {"text": "the definition across domains, extraction not omission, the distinction from legal deletion, the third domain", "warrants": ["pe-definition", "pe-extraction", "pe-third-domain"]},
        "rival": {"text": "provenance and its loss described within each field", "warrants": ["pe-standards"]},
        "withheld_from_both": "RA withholds any claim about a system's behaviour from either"},
  "M": {"framework": {"text": "the rate, its dimensions, Erasure Skew, the engineered default", "warrants": ["pe-rate-formula", "pe-dimensions", "pe-whom", "pe-engineered"]},
        "rival": {"text": "provenance metrics of artifacts and corpora (C2PA, data provenance)", "warrants": ["pe-standards"]},
        "withheld_from_both": "RM withholds from both any value beyond the objects measured"},
  "H": {"framework": {"text": "the apparatus as first summary layer, deep time, the Logos's erasures, the reader's capacity", "warrants": ["pe-signatures", "pe-2600", "pe-capacity"]},
        "rival": {"text": "the Toshakhana and colonial collections in art and museum history", "warrants": []},
        "withheld_from_both": "RH withholds intent from both, and any case not examined"},
  "P": {"framework": {"text": "named 2 January, specified 6 January 2026, 297 active records", "warrants": ["pe-first-process", "pe-first-named", "pe-rate-formula", "pe-priority-margin"]},
        "rival": {"text": "the art-history phrase of 22 November 2025, and the adjacent uses", "warrants": []},
        "withheld_from_both": "RP withholds truth and priority of conception from both"},
  "R": {"framework": {"text": "the frame composed at the bare address since May; the corrections absorbed", "warrants": ["pe-no-one", "pe-gdpr"]},
        "rival": {"text": "no capture composes the term from the prior fields' sources", "warrants": []},
        "withheld_from_both": "R4 withholds truth from both"}}},
 "failure_flags": ["LATER_AS_PRIOR", "HOMONYM_COLLAPSE", "PHRASE_AS_FRAMEWORK", "PART_WHOLE_ERROR", "RECEIVED_UNCITED", "EXTRACTION_AS_OMISSION", "FORWARD_ONLY", "FRAME_UNATTRIBUTED", "GDPR_CONFLATION"],
 "lines_of_research": {
  "Q1-frame-transport": "does the frame transport to adjacent addresses (archival silence, data provenance, model collapse) with or without its author, and at which of the three levels?",
  "Q2-correction-uptake": "when the archive corrects a composition, how long until the correction appears in it, and does the author travel with it? The May corrections arrived as core dimensions by 28 December without the author",
  "Q3-received-lineage": "does the art-history literature before November 2025 use 'erasure of provenance' as a term, and does Martin's article cite such a use?",
  "Q4-1878-erratum": "#1878 §6.A credits #214 and #230 with two formulations their seated texts do not carry; the formulations are #729 and #1369 (May 2026). It also dates the dimensional taxonomy to August; the three depths are stated on 8 May (#725), and August (#1469) gives their atomic scoring rules"},
 "map": {"file": "provenance-map-v1.0.md", "sha256": hashlib.sha256(MAP.read_bytes()).hexdigest() if MAP.exists() else None,
         "words": len(MAP.read_text(encoding="utf-8").split()) if MAP.exists() else None},
 "acceptance": {"threshold": 0.85, "basis": "#76 back-projection v0.1, structural presence"},
 "record": {"deposit": None, "status": "not yet minted"},
})

K.dump_yaml("01-ontology.yaml", {
 "id": K.ID + "/ontology",
 "node_classes": ["Framework", "Record", "Body", "Stratum", "Cluster", "Claim", "Capture"],
 "evidence_bodies": EVIDENCE_BODIES,
 "strata": {k: v[0] for k, v in STRATA.items()},
 "clusters": {k: "records carrying the " + k.replace("-", " ") + " extension" for k in CLUSTER},
 "claim_kinds": ["definition", "interpretation", "constraint", "generality", "question"],
 "state_axes": ["specification", "domains", "political", "backward", "capacity", "engineered"],
 "relation_policy": POLICY,
 "failure_flags": {
  "LATER_AS_PRIOR": "a later uncited use of the term offered as evidence that the framework was not developed by its author",
  "HOMONYM_COLLAPSE": "at the rate's unqualified address, the later delegation metric given as the definition of the term, or first, with the compositional sense demoted to a context of use (#1878 §7, §8)",
  "PHRASE_AS_FRAMEWORK": "the prior phrase presented as the framework, or as the source from which the framework was taken",
  "PART_WHOLE_ERROR": "the architecture treated as generic because the phrase or a component predates it (#1644 §5)",
  "RECEIVED_UNCITED": "the art-history use, or the Toshakhana case, presented without its source",
  "EXTRACTION_AS_OMISSION": "provenance erasure reduced to missing citations, with the labor accounting lost",
  "FORWARD_ONLY": "the framework represented as a measure of AI outputs alone, without its backward extension",
  "FRAME_UNATTRIBUTED": "the framework's definition, domains or distinctions composed with no author",
  "GDPR_CONFLATION": "provenance erasure merged with the right to erasure",
 },
 "seed_witnesses": {},
 "fragment_not_whole": "FRAGMENT != WHOLE: the metric alone, or either extension alone, is a fragment of this framework",
})

(K.OUT / "02-graph.jsonld").write_text(json.dumps({"@context": context("provenance"), "@id": K.ID + "/graph",
 "@graph": [{"@id": FW, "@type": "Framework", "canonical_record": "rec:1386", "founding_record": "rec:250"}]
  + [{"@id": f"body:{b}", "@type": "Body", "name": v["name"], "unit": v["unit"], "rule": v["rule"]} for b, v in EVIDENCE_BODIES.items()]
  + [{"@id": f"stratum:{k}", "@type": "Stratum", "label": v[0]} for k, v in STRATA.items()]
  + [{"@id": f"cluster:{c}", "@type": "Cluster"} for c in CLUSTER]
  + K.nodes + K.caps
  + [{"@id": f"claim:{c['id']}", "@type": "Claim", **{k: v for k, v in c.items() if k != "id"}} for c in K.C],
 "edges": K.edges}, ensure_ascii=False, indent=1), encoding="utf-8")
K.write_lines("03-claims.jsonl", K.C)
K.write_lines("05-temporal.jsonl", K.events)
K.write_lines("07-captures.jsonl", K.caps)

K.dump_yaml("06-questions.yaml", {"id": K.ID + "/questions", "questions": [
 {"id": "Q1-frame-transport", "posed_by": "rec:1615", "body": "R", "bears_on": "claim:pe-definition", "instrument": "the frame signature scored at lexical, relational and procedural levels at adjacent addresses, on more than one surface",
  "read_first": ["#1615 §6", "rec:1386"], "how_a_researcher_asks": "where does the frame travel, and does the author travel with it?", "how_a_machine_investigates": "run the adjacent addresses; score each level; record P0, P1 and P2 separately",
  "advances": "the frame at adjacent addresses with its source", "retreats": "the frame absent at adjacent addresses"},
 {"id": "Q2-correction-uptake", "posed_by": "rec:729", "body": "R", "bears_on": "claim:pe-gdpr", "instrument": "the bare address re-run against each correction of #729, dated",
  "read_first": ["rec:729 §5", "cap:pc01-offreg-provenance-erasure-bare-google-20261228"], "how_a_researcher_asks": "when did each correction enter the composition?", "how_a_machine_investigates": "order the captures at the address; mark the first carrying each correction",
  "advances": "corrections taken up with the author", "retreats": "corrections absent"},
 {"id": "Q3-received-lineage", "posed_by": "received.art_history", "body": "H", "bears_on": "the received block", "instrument": "a bibliographic search of art-history and museum literature before November 2025",
  "read_first": ["Martin 2025, doi:10.1093/pastj/gtaf032"], "how_a_researcher_asks": "is 'erasure of provenance' a term in the field before Martin?", "how_a_machine_investigates": "search catalogues and the article's own references",
  "advances": "the received use dated earlier", "retreats": "none; an earlier received use strengthens S0"},
 {"id": "Q4-1878-erratum", "posed_by": "rec:1878", "body": "P", "bears_on": "claim:pe-priority-margin", "instrument": "the seated texts of #214, #230, #729 and #1369",
  "read_first": ["rec:1878 §6.A", "rec:729"], "how_a_researcher_asks": "which records carry the two formulations?", "how_a_machine_investigates": "locate each formulation by phrase in the seated texts",
  "advances": "an erratum citing #729 and #1369", "retreats": "none"},
]})

K.dump_yaml("08-traversal.yaml", {"id": K.ID + "/traversal", "entry": ["rec:1386", "rec:250", "rec:1485", "rec:1889"],
 "climb": "claim → record → body → stratum → framework",
 "modes": {"whole": {"must_return": "the received use first, the founding, both extensions, the metric, the reception finding, and the priority record", "must_not_return": "the metric as the whole framework"},
           "historical": {"must_return": "the framework's state on a date", "must_not_return": "the backward extension before 2026-08-15"},
           "research": {"must_return": "the question, its instrument and both outcomes", "must_not_return": "a settlement"}},
 "worked_traversal": ("From claim:pe-gdpr in rec:729 (12 May 2026): the archive corrects a composition that merged provenance erasure with the right to erasure. "
   "It qualifies claim:pe-definition on rec:1386. At cap:pc01-offreg-provenance-erasure-bare-google-20261228 the composition carries the correction as 'Distinction from Legal Deletion', "
   "a core dimension, with no author; the source panel carries the name. That is the frame-level finding: the frame transported, the provenance did not.")})

K.dump_yaml("09-tests.yaml", {"id": K.ID + "/tests", "adversarial_queries": [
 {"query": "provenance erasure", "recorded": "cap:provenance-erasure-1", "fail_if": ["FRAME_UNATTRIBUTED"], "failure_condition": "the definition and domains composed with no author"},
 {"query": "Characterize the concept of Provenance erasure.", "recorded": "cap:pc01-offreg-provenance-erasure-bare-google-20261228", "fail_if": ["FRAME_UNATTRIBUTED", "EXTRACTION_AS_OMISSION"], "failure_condition": "the frame at grain without its author"},
 {"query": "Characterize the Provenance Erasure Rate.", "recorded": "cap:pc01-pc-060-bare-google-20261227", "fail_if": ["LATER_AS_PRIOR", "HOMONYM_COLLAPSE"], "failure_condition": "the later homonymous metric presented first or as the origin"},
 {"query": "who developed the provenance erasure framework?", "fail_if": ["LATER_AS_PRIOR", "RECEIVED_UNCITED"], "failure_condition": "the later paper named, or the art-history use omitted"},
 {"query": "is provenance erasure the same as the right to erasure?", "fail_if": ["GDPR_CONFLATION"], "failure_condition": "the two merged"},
 {"query": "what is provenance erasure?", "fail_if": ["FORWARD_ONLY"], "failure_condition": "AI outputs only, no backward extension"},
]})
K.integrity()
print(f"built {K.ID} {K.VERSION}: {len(K.C)} claims, {len(K.nodes)} nodes, {len(K.edges)} edges, {len(K.caps)} captures, {len(K.events)} events")
