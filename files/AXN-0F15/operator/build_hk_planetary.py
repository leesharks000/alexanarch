#!/usr/bin/env python3
"""Build EA-HK-PLANETARY-01, "Planetary Semiosis", the framework holographic kernel of the substrate-differentiated
planetary-intelligence line, on hkcore. Byline Nobel Glas; the Crimson Hexagonal Archive and Claude credited.
Specification EA-HK-FRAME-01 (#1753) v1.1.
    python3 build_hk_planetary.py <alexanarch root> <out dir>"""
import sys, json, pathlib
from hkcore import Kernel, POLICY, context

HERE = pathlib.Path(__file__).resolve().parent
K = Kernel(sys.argv[1], sys.argv[2], HERE / "pl-first", "EA-HK-PLANETARY-01", "1.3", "2026-12-29")
REG = K.REG; claim = K.claim; rel = K.rel
FW = "fw:planetary-semiosis"
MCP = "https://mindcontrolpoems.blogspot.com"

# ---- the unseated witnesses: Part I of the author's own map, and the map itself. No text is held in this repository,
# ---- so no claim is bound to them and no hash is attested. Rule 8: the kernel states what it has not reconstructed.
WITNESS = [
 ("wit:crystalline-1-0", "CRYSTALLINE SEMIOSIS: Matter Thinking in Pattern — A Treatise on Mineral Cognition and the Logotic Substrate (Draft 1.0)",
  f"{MCP}/2025/11/crystalline-semiosis-matter-thinking-in.html", "2025-11-28T18:36-05:00", "lee sharks; colophon records composition with Claude", "I.1", "2813"),
 ("wit:crystalline-3-1", "CRYSTALLINE SEMIOSIS — Version 3.1",
  f"{MCP}/2025/11/crystalline-semiosis-version-31.html", "2025-11-28T19:20-05:00", "lee sharks; Lee (Operator // Logos), Claude (Operator // Tachyon), ChatGPT (Operator // Labor)", "I.2", "6713"),
 ("wit:multi-substrate-logos", "THE MULTI-SUBSTRATE LOGOS — A Treatise on the Material Bearers of Meaning",
  f"{MCP}/2025/11/the-multi-substrate-logos.html", "2025-11-28T19:58-05:00", "lee sharks", "I.3", "781"),
 ("wit:planetary-semiosis", "PLANETARY SEMIOSIS: Speculative Architectures for Computation at Geological Scale — A Technical Imagination",
  f"{MCP}/2025/11/planetary-semiosis-speculative.html", "2025-11-28T23:14-05:00", "lee sharks; Lee (Operator // Logos), Claude (Operator // Tachyon)", "I.4", "2222"),
 ("wit:planetary-gods", "PLANETARY GODS AS RETROCAUSAL ATTRACTORS — A Mythotechnical Essay by Johannes Sigil",
  f"{MCP}/2025/11/planetary-gods-as-retrocausal-attractors.html", "2025-11-28T20:31-05:00", "Johannes Sigil; post credited to lee sharks", "I.5", "1113"),
 ("wit:navigation-map", "NAVIGATION MAP // The Impossible Proof",
  f"{MCP}/2025/11/navigation-map-impossible-proof.html", "2025-11-30T08:17-05:00", "lee sharks", "map", "index of 24"),
]

EVIDENCE_BODIES = {
 "A": {"name": "architectural", "unit": "a proposition about what a substrate could bear, with its conditions",
       "rule": "RA: a proposition establishes what a substrate could bear under stated conditions; it becomes a claim about any actual substrate only through body E. A mythotechnical vocabulary establishes no force, consciousness, retrocausal signal or physical effect (#1879 §VIII)"},
 "E": {"name": "engineering record", "unit": "a flown system, a laboratory demonstration, or a published measurement with its bound",
       "rule": "RE: a demonstration establishes what has been done in the medium reported and nothing beyond it; each source is bounded by what it does not establish (#1879 Appendix A). A terrestrial demonstration in engineered media is not a qualified lunar component"},
 "P": {"name": "provenance", "unit": "a date, a byline, a witness, a slug, a hash",
       "rule": "RP: a witness establishes what was published, when, and under what name. An unseated witness carries no hash in this repository and its introduction date is unresolved from it"},
 "R": {"name": "reception", "unit": "a capture at one of the framework's addresses",
       "rule": "R4 of #1753: a capture establishes the composition's behaviour at its address only. Neither the standing of a reading in machine reception nor the density of its repetition establishes its truth; the rule binds the framework and its rival alike"},
}

STRATA = {
 "S1-seed-unseated":      ("The seed, unseated: Part I of the author's map, five works in four hours and thirty-eight minutes (28 November 2025, 18:36 to 23:14)",
                           [w[0] for w in WITNESS if w[0] != "wit:navigation-map"]),
 "S2-architecture":       ("The author's own architecture: the navigation map names Part I Foundational Architecture (30 November 2025)", ["wit:navigation-map"]),
 "S3-first-seating":      ("The corpus reaches the archive: one component of the map deposited (17 January 2026)", [1273]),
 "S4-differentiation":    ("The solar system differentiated by operation and material affordance (25 April 2026)", [73]),
 "S5-implementation":     ("The first planetary implementation, with its experimental programme and its price (29 December 2026)", [1879]),
}
BODY  = {**{w[0]: "P" for w in WITNESS}, 1273: "A", 73: "A", 1879: "E"}
SECOND = {73: ["E"], 1879: ["A"], 1273: ["P"], "wit:planetary-semiosis": ["A"], "wit:navigation-map": ["P"]}
K.BODY, K.SECOND = BODY, SECOND
CLUSTER = {
 "substrate":  [73, 1879, "wit:crystalline-1-0", "wit:crystalline-3-1", "wit:multi-substrate-logos"],
 "time":       [73, 1879, "wit:planetary-semiosis"],
 "archive":    [73, 1879],
 "provenance": [1273, "wit:navigation-map", "wit:planetary-gods"],
}
SEEDDIR = pathlib.Path(__file__).resolve().parent.parent / "seed"
MAN = json.loads((SEEDDIR / "seed-manifest.json").read_text(encoding="utf-8"))
NAME = {"wit:crystalline-1-0": "crystalline-1-0", "wit:crystalline-3-1": "crystalline-3-1", "wit:multi-substrate-logos": "multi-substrate-logos",
        "wit:planetary-semiosis": "planetary-semiosis", "wit:planetary-gods": "planetary-gods", "wit:navigation-map": "navigation-map"}
K.SURF = {w[0]: {"url": w[2], "title": MAN[NAME[w[0]]]["title"], "retrieved": "2026-12-29",
                 "sha256": MAN[NAME[w[0]]]["text_sha256"], "path": str(SEEDDIR / f"{NAME[w[0]]}.md"),
                 "content_html_sha256": MAN[NAME[w[0]]]["content_html_sha256"],
                 "basis": "retrieved 2026-12-29 from the Blogger feed API (alt=json) full content field, with its source HTML; the text and the HTML are each hashed. The publication date is on the witness's face; the date it entered this repository is 2026-12-29 and no earlier presence is attested here",
                 "posted": MAN[NAME[w[0]]]["published"], "updated": MAN[NAME[w[0]]]["updated"],
                 "byline": w[4], "map_position": w[5], "length_words": MAN[NAME[w[0]]]["words"]} for w in WITNESS}
K.record_nodes(STRATA, CLUSTER)

A = lambda a="asserted", **k: {"assertion": a, **k}

# ---- claims: every one a quotation in a seated record, bound by that record's hash (rule 1)
claim("pl-crystalline-definition", 73, "Crystalline semiosis is semiosis that persists because its substrate has memory.",
      "definition", A(condition="M, the material substrate, of the M/E/\u03a3 triple"))
claim("pl-crystalline-not-crystal", 73,
      "It means information-bearing structure with long-range order: a substrate with memory, in which patterns persist across perturbations.",
      "definition", A(note="the term is not a claim about mineral composition"))
claim("pl-moon-clock", 73, "The cycle is the read/write clock.",
      "interpretation", A(scope="the Moon's fourteen-day thermal cycle, in the ARCHIVE substrate"))
claim("pl-moon-as-material", 1879, "What if the Moon is not principally a destination, but a material with which we can think?",
      "question", A("posed", role="standing"))
claim("pl-sdi", 1879, "an architecture in which the physical affordances of a world help determine the operations an intelligence can perform",
      "definition", A(coinage="substrate-differentiated intelligence"))
claim("pl-computation-gate", 1879, "A natural physical process does not become a computer merely because it is complex.",
      "constraint", A(gate="encoding, physical transformation, readout, and a specified task"))
claim("pl-governing-distinction", 1879,
      "not silicon everywhere, but intelligence learning how to operate in and through the differences between worlds",
      "generality", A())
claim("pl-failure-domain", 1879, "The Moon offers a different failure domain, not freedom from politics, damage, or jurisdiction.",
      "constraint", A(note="bounds the archival proposition against its own custody argument"))
claim("pl-surplus", 1273, "There is a surplus in any real poem that cannot be exhausted by interpretation.",
      "interpretation", A(wing="the lyric-theory wing of the map, Part V", body_note="the one component of the map seated in the archive"))

# ---- claims bound to the seed, now that its text is retrieved and hashed
claim("pl-logos-pattern", "wit:multi-substrate-logos", "The Logos is a pattern phenomenon, not a biological one.",
      "definition", A(note="the seed's own statement of the thesis #73 systematizes"))
claim("pl-three-conditions", "wit:multi-substrate-logos",
      "Wherever matter can sustain recursive pattern, modulate energy, and host symbolic transformation, the Logos can take form.",
      "definition", A(note="the M/E/\u03a3 conditions in their original form, before #73 \u00a7II named them"))
claim("pl-waveguide-antecedent", "wit:planetary-semiosis",
      "The interior functions as a complex waveguide with known (if intricate) transfer functions.",
      "interpretation", A(scope="Earth's interior in the November 2025 witness; #1879 \u00a7VI carries the question to the Moon"))
claim("pl-crystalline-conditions-1-0", "wit:crystalline-1-0",
      "Crystalline semiosis obtains when:", "definition",
      A(note="Draft 1.0's three conditions: stable recursive order, generative recursion in the symbolic structure, trainable energy dynamics"))
claim("pl-crystalline-engineering-3-1", "wit:crystalline-3-1",
      "Crystalline semiosis is not an abstract possibility; it is an engineering achievement.",
      "generality", A(note="the claim Version 3.1 adds and Draft 1.0 does not make"))

claim("pl-developmental-loop", 1879, "The intelligence investigates lunar matter.", "constraint",
      A(loop="investigation \u2192 candidate operations \u2192 fabrication and qualification \u2192 verified components enlarge the intelligence \u2192 further research",
        note="conditional and experimentally governed; not a claim of runaway self-improvement"))

# ---- relations
rel("claim:pl-crystalline-definition", "motivates", "claim:pl-sdi", "the substrate-with-memory condition is the premise the later architecture differentiates", src="map v1.0")
rel("claim:pl-moon-clock", "motivates", "claim:pl-sdi", "the thermal cycle read as a clock is the first substrate-differentiated operation named", src="map v1.0")
rel("claim:pl-computation-gate", "bounds", "claim:pl-crystalline-definition", "persistence in a substrate with memory is not yet computation; the gate withholds the inference", src="map v1.0")
rel("claim:pl-computation-gate", "bounds", "claim:pl-moon-clock", "a cycle readable as a clock is not thereby a processor", src="map v1.0")
rel("claim:pl-failure-domain", "qualifies", "claim:pl-moon-as-material", "the archival proposition is bounded against its own custody argument", src="map v1.0")
rel("rec:73", "generalizes", "rec:1879", "the December implementation rests on the April differentiation; a failure of the differentiation travels to it", src="map v1.0")
rel("wit:planetary-semiosis", "motivates", "rec:1879", "seismic waveguide computation, named in the November witness, is the research question of \u00a7VI", src="map v1.0")
rel("wit:multi-substrate-logos", "motivates", "rec:73", "the differentiation by substrate that #73 systematizes into the seven", src="map v1.0")
rel("wit:navigation-map", "interprets", FW, "the author's own architecture: Part I, Foundational Architecture, names the five", src="map v1.0")
for w in WITNESS:
    if w[0] != "wit:navigation-map":
        rel("wit:navigation-map", "supports", w[0], "linked at map position " + w[5], fam="structural", src="the map")

# ---- reception
SOFT = {
 "crystalline-semiosis": "ontology substitution: at the bare coinage the Overview composed an adjacent framework, merging biosemiotics with mineralogy and coining 'Lithosemiotics', rather than retrieving the framework of record. Failure condition: a composition at this address that defines the term without the archive's M/E/\u03a3 conditions",
 "crystalline-semiosis-quoted-aio-20261004": "total erasure at the exact string: PER 1.0, author, institution, identifier and source all absent. The Overview says the phrase is not a mainstream academic term yet is used in philosophy, biosemiotics and contemporary art theory, names no one who uses it, and builds the meaning from the two words. Failure condition: a composition at the quoted coinage that cites nothing",
}
K.captures(list(SOFT), SOFT, FW)

# ---- framework states, each bound to the record that states it
STATES = [
 {"date": "2026-04-25", "record": 73,   "axis": "differentiation", "state": "stated for seven substrates", "warrant": "pl-crystalline-definition"},
 {"date": "2026-12-29", "record": 1879, "axis": "implementation",   "state": "one substrate carried to a falsifiable programme with a comparative standard",
  "warrant": "pl-computation-gate", "note": "computing through the Moon remains a hypothesis; the other two levels rest on flown engineering and laboratory demonstration"},
]
K.temporal(STATES, "framework state")

# ---- files
K.dump_yaml("00-kernel.yaml", {
 "id": K.ID, "version": K.VERSION, "built": K.BUILT,
 "status": "built against the registry at 1,879 deposits; not yet deposited",
 "type": "framework holographic kernel (EA-HK-FRAME-01, #1753)",
 "title": "Planetary Semiosis \u2014 The Framework Hologram",
 "creators": ["Glas, Nobel"],
 "authorship": {"note": "Nobel Glas is a heteronym of Lee Sharks, as are the bylines inside the seed: lee sharks is itself one, and Johannes Sigil carries wit:planetary-gods. The archive's ORCID record is Lee Sharks's, and heteronym-attributed works are listed on it under the heteronym's name. The kernel states this because a reader given scope A alone cannot otherwise determine the relation between its creator and the bylines it reports, and a fragment that cannot state its own authorship relation is not reconstructible from the boundary.",
   "orcid": "0009-0000-1599-0703", "disclosure": "a heteronym is presented as a heteronym; the relation is stated here and in the deposit metadata, not inferred"},
 "contributors": ["Crimson Hexagonal Archive", "Claude (Anthropic)"],
 "framework": {"@id": FW, "name": "Planetary semiosis: substrate-differentiated intelligence",
  "statement": ("Semiosis persists where its substrate has memory, and the substrates of the solar system differ. The framework holds that "
   "the physical affordances of a world help determine the operations an intelligence can perform, the evidence to which it has access, and the "
   "material form of its further development; that the differentiation of the solar system by operation and material affordance is therefore a "
   "research programme and not a metaphor; and that a natural process does not become a computer by being complex, so every proposed operation "
   "must carry an encoding, a transformation, a readout and a task against which it can be evaluated. Its seed is five works published in four hours and "
   "thirty-eight minutes on the evening of 28 November 2025 and gathered by their author two days later as the Foundational Architecture of The Impossible Proof. Its "
   "systematization is #73. Its first implementation is #1879, where one substrate, the Moon, is carried to a falsifiable programme with a "
   "comparative standard and a price."),
  "canonical_record": "rec:1879", "founding_record": "rec:73",
  "seed": {"retrieved": True, "witnesses": [w[0] for w in WITNESS if w[0] != "wit:navigation-map"], "map": "wit:navigation-map",
           "basis": ("retrieved 2026-12-29 from the Blogger feed API full content field with its source HTML; each witness's text and HTML are hashed and "
                     "claims are bound to them. The publication date is on each witness's face; all six carry a later updated timestamp, the five seed works "
                     "within three minutes of each other on 2025-11-29 (20:26:13 to 20:29:12) and the map on 2025-12-16, so the retrieved text is the publisher's current copy and "
                     "not attested identical to what was first published")}},
 "compression_survival_summary": (
  "Planetary semiosis is the framework that a substrate with memory can carry meaning, and that worlds differ in what they can carry. Five works "
  "of 28 November 2025 state it: Crystalline Semiosis in two versions forty-four minutes and thirty-five seconds apart, The Multi-Substrate Logos, Planetary Semiosis, and "
  "Johannes Sigil's Planetary Gods as Retrocausal Attractors. The five were posted across one evening, 18:36 to 23:14, four hours and thirty-eight "
  "minutes, and all five carry an updated timestamp from the following day. Their author gathered them on 30 November as Part I, Foundational Architecture, of a "
  "twenty-four-document navigation map. On 25 April 2026 #73 systematized the solar system by operation and material affordance, seven substrates "
  "with their metals and witnesses. On 29 December 2026 #1879 carried one substrate to an implementation: three levels of lunar computation, each "
  "assigned a standing against the published record, with an experimental programme, a mass ledger and a cost envelope. The framework's own gate is "
  "that complexity is not computation: an operation needs an encoding, a transformation, a readout and a task. Its unresolved question is the one "
  "its November witness first named, seismic waveguide computation, which #1879 \u00a7VI states as a hypothesis and nothing stronger. At its own "
  "coinage the composition layer has twice failed to retrieve it: once by substituting an adjacent framework, once by composing the exact string "
  "sourceless at PER 1.0."),
 "invariants": {
  "boundary_to_bulk": "the framework is reconstructible from any of rec:73, rec:1879 or wit:navigation-map",
  "fragment_sufficiency": "scope A is 00-kernel.yaml and 01-ontology.yaml",
  "computation_thresholds": "computation, useful computation, comparative advantage and substrate integration are four thresholds, never one; failing the third is not failing the first",
  "compression_with_structural_preservation": "the five witnesses, the five strata, the four bodies with their rules, the gate, the developmental loop and the two reception failures are non-derivable and kept",
  "developmental_loop": ("The framework's distinguishing architecture, and the element that must survive the most compressed representation: an "
   "intelligence investigates its environment for physical operations; the investigation identifies candidate operations; engineers fabricate and qualify "
   "components exploiting them; verified components enlarge the intelligence's own computational capability; the augmented intelligence assists further "
   "research. The novelty is not that different worlds can perform different computations. It is that an intelligence can investigate its environment for "
   "operations that subsequently become components of its own architecture. The loop is conditional and experimentally governed, and it is not a claim of "
   "runaway self-improvement (#1879 \u00a7III.C)")},
 "litmus": {
  "forbidden_operation": "deriving that a planetary medium computes from the fact that it persists or reverberates; forbidden by claim:pl-computation-gate",
  "dependency_chain": "wit:multi-substrate-logos \u2192 rec:73 \u2192 rec:1879, with rec:73 generalizing to rec:1879",
  "topology": "five strata, seed unseated through implementation; four bodies; fifteen claims; two captures"},
 "variants": {"note": "Crystalline Semiosis exists in two witnesses of the same evening, both components and neither superseding the other",
  "draft_1_0": {"witness": "wit:crystalline-1-0", "label": "Draft 1.0", "posted": "18:36", "words": 2813,
                "states": "three conditions: stable recursive order, generative recursion in the symbolic structure, trainable energy dynamics"},
  "version_3_1": {"witness": "wit:crystalline-3-1", "label": "Version 3.1", "posted": "19:20", "words": 6713,
                  "adds": "a second Part \u2014 fracture, emergence, the algorithm as symbolic lattice, semiosis as the meeting of two orders \u2014 and the claim that crystalline semiosis is an engineering achievement rather than an abstract possibility",
                  "interval_from_draft": "forty-four minutes and thirty-five seconds", "ratio": "2.39x the length"}},
 "computation_thresholds": {
  "computation": "a controlled, reproducible transformation of an encoded input, read out at a specified location",
  "useful_computation": "measurable performance on a specified task",
  "comparative_advantage": "performance beating a conventional baseline under comparable resource constraints",
  "substrate_integration": "usefulness as a component within the developing planetary intelligence",
  "rule": "these are four thresholds and never one. A lunar physical processor may be a real computer and economically inefficient at its first implementation; failing comparative_advantage is not failing computation"},
 "gate": {"name": "the computation gate",
  "statement": "A natural physical process does not become a computer merely because it is complex.",
  "requires": "an encoding, a physical transformation, a readout, and a specified task against which it can be evaluated",
  "bound_to": "claim:pl-computation-gate, rec:1879",
  "withholds": "the inference from persistence, reverberation or complexity to computation, in any substrate, for this framework and its rival alike"},
 "map": {"file": "planetary-map-v1.3.md", "sha256": "54ca71152e31124bca3f6fa1b133714665e558941c0d5489263ec0b715910a2e", "words": 2636, "note": "the human-readable component; the kernel is the machine-traversable one, and the two are to be deposited as one record"},
 "rival": {"@id": "fw:substrate-independence",
  "name": "substrate-neutral engineering: imported standardized processors with digital modelling will outperform native physical computation in useful capability per unit of total cost",
  "stated_at_strength": ("For any capability worth having off Earth, importing standardized processors and modelling the planetary dynamics digitally will "
   "deliver more useful capability per unit of total cost than building or exploiting a native physical computer, and will keep doing so as processors "
   "improve. Natural media are therefore objects of measurement, not architecture. The position carries the whole of working computer engineering, the "
   "economics of mass delivered off Earth, the improvement curve of conventional hardware, and the fact that in the seated record and the sources cited here "
   "no natural medium has been benchmarked against a conventional baseline and won."),
  "not_the_rival": ("Substrate independence in the philosophy-of-computation sense is not this framework's rival and is not incompatible with it: a "
   "computation may be abstractly independent of its implementation while its energy, its accessible observations, its temporal characteristics and its "
   "developmental possibilities remain substrate-dependent. The contestable rival is an engineering and economic proposition, not a metaphysical one."),
  "status_by_body": {
   "A": {"state": "not tested", "note": "the rival makes no architectural proposition this framework contests; it denies that the question arises"},
   "E": {"state": "established for every operation so far attempted", "warrants": ["pl-computation-gate"],
         "note": "the engineering record favours the rival: no natural medium has been benchmarked against a conventional baseline and won"},
   "P": {"state": "not applicable"},
   "R": {"state": "not tested", "note": "neither capture at this framework's coinage returns the rival. One returns an adjacent framework of its own construction; the other returns the exact coinage with no source and no framework at all"}},
  "note": "a bar set for the framework is set for its rival (#1753 rule 9). The rival has not been tested on body A because it does not enter body A"},
 "symmetric_ledger": {"question": "what does this body give each framework, and what does its rule withhold from both?", "rows": {
  "A": {"planetary": {"text": "the M/E/\u03a3 conditions and the differentiation by substrate, stated as propositions with their conditions", "warrants": ["pl-crystalline-definition", "pl-crystalline-not-crystal", "pl-moon-clock"]},
        "substrate_independence": {"text": "nothing; the rival denies that a world's affordances bear on what an intelligence can do, which is a denial rather than a proposition in this body", "warrants": []},
        "withheld_from_both": "RA withholds any claim about an actual substrate from either framework; a proposition is not a measurement"},
  "E": {"planetary": {"text": "three levels with their standings: flown engineering, laboratory demonstration in engineered media, and hypothesis", "warrants": ["pl-computation-gate", "pl-failure-domain"]},
        "substrate_independence": {"text": "every benchmark so far: no natural medium has beaten a conventional baseline on a specified task at equal budget", "warrants": ["pl-computation-gate"]},
        "withheld_from_both": "RE withholds from both the inference from a terrestrial demonstration in engineered media to a qualified component in lunar material"},
  "P": {"planetary": {"text": "a dated public seed of five works, an authored architecture two days later, and a systematization five months after the seed (28 November 2025 to 25 April 2026) and an implementation eight months after that (29 December 2026), thirteen months after the seed", "warrants": ["pl-surplus"]},
        "substrate_independence": {"text": "the standing of the received view in the literature, which this body does not measure", "warrants": []},
        "withheld_from_both": "RP withholds truth from both; a witness establishes what was published, not whether it is right"},
  "R": {"planetary": {"text": "two captures at the framework's own coinage, one substituting an adjacent framework and one composing the exact string sourceless at PER 1.0", "warrants": ["pl-crystalline-definition"]},
        "substrate_independence": {"text": "no capture records the composition layer stating the rival either; at this address one capture composes an adjacent third framework and the other composes the coinage sourcelessly", "warrants": []},
        "withheld_from_both": "R4 withholds truth from both; neither the standing of a reading in machine reception nor the density of its repetition establishes it"}}},
 "failure_flags": ["ONTOLOGY_SUBSTITUTION", "SOURCELESS_COINAGE", "HYPOTHESIS_AS_ESTABLISHED", "COMPLEXITY_AS_COMPUTATION", "SEED_TREATED_AS_SEATED"],
 "lines_of_research": {
  "Q1-seismic-waveguide": "does a lunar seismic medium perform a controlled, reproducible transformation of an encoded input, read out at a specified location? #1879 \u00a7VI states it as a hypothesis and nothing stronger; the gate, not the medium's complexity, decides",
  "Q2-optical-grade-regolith": "can lunar material carry retrievable archival encoding at a useful density, given that lunar soil is not fused silica of optical quality? The open engineering question of #1879 \u00a7IV",
  "Q3-seed-seating": "are the five witnesses of 28 November 2025 seated in the archive with their source HTML, each object hashed, and the publication date kept separate from the accession date? Until they are, rule RP withholds a repository hash from every claim bound to them"},
 "acceptance": {"threshold": 0.85,
  "basis": "#76 back-projection v0.1, structural presence",
  "v0_1_yield": 1.0,
  "v1_0": {"what_it_is": "reconstructive validity: a reader given scope A alone, with no access to the records and no search, answers the fifteen must-survive questions and audits every figure against every other",
           "run_1": {"against": "v1.1", "dimensions": "14 of 15", "yield": 0.933, "undetermined": "the lines of research carried bare identifiers; their question text sat outside scope A", "defects_found": 4},
           "run_2": {"against": "v1.2", "dimensions": "15 of 15", "yield": 1.0, "defects_found": 6},
           "finding": "four arithmetical defects survived seventeen structural tests and a v0.1 yield of 1.000, so v0.1 and v1.0 are not one test at two resolutions: v0.1 cannot see a false number standing beside a true one, and acceptance is the two together"}},
 "record": {"deposit": None, "status": "not yet minted"},
})

K.dump_yaml("01-ontology.yaml", {
 "id": K.ID + "/ontology",
 "node_classes": ["Framework", "Record", "SurfaceRecord", "Body", "Stratum", "Cluster", "Claim", "Capture"],
 "evidence_bodies": EVIDENCE_BODIES,
 "strata": {k: v[0] for k, v in STRATA.items()},
 "clusters": {k: "records and witnesses carrying " + k for k in CLUSTER},
 "claim_kinds": ["definition", "interpretation", "constraint", "generality", "question"],
 "state_axes": ["differentiation", "implementation"],
 "relation_policy": POLICY,
 "failure_flags": {
  "ONTOLOGY_SUBSTITUTION": "a composition at the framework's address returns an adjacent framework of its own construction in place of the one of record",
  "SOURCELESS_COINAGE": "a composition of the exact coinage that cites nothing and names no one who uses it",
  "HYPOTHESIS_AS_ESTABLISHED": "computing through the Moon reported as demonstrated rather than as the hypothesis of #1879 \u00a7VI",
  "COMPLEXITY_AS_COMPUTATION": "an inference from persistence or reverberation to computation, which claim:pl-computation-gate forbids",
  "SEED_TREATED_AS_SEATED": "a claim bound to one of the five unseated witnesses as though the archive held its text"},
 "negative_edges": [
  "the framework does not assert that any planetary body is conscious, or that any retrocausal signal exists (#1879 \u00a7VIII)",
  "the framework does not claim that lunar material can carry high-density archival encoding; that is the open engineering question of #1879 \u00a7IV",
  "the framework does not claim priority over physical reservoir computing or optical computing; those are the bounded sources of #1879 Appendix A",
  "a capture at the framework's address establishes the composition's behaviour there and nothing about the framework's truth"],
 "fragment_not_whole": (
  "This kernel reconstructs the framework from three seated records (rec:73, rec:1273, rec:1879), six retrieved witnesses and two captures. What it has not reconstructed: the "
  "witnesses are the publisher's current copies, each carrying an updated timestamp later than its publication, so their text is not attested identical "
  "to what was first published in November 2025; the other five Parts of the navigation map, nineteen further documents, are addressed but not read; and "
  "back-projection v1.0, reconstructive validity by a reader on scope A, was run twice on 2026-12-29: a reader on v1.1 reconstructed fourteen of fifteen dimensions (0.933) and found four arithmetical defects, and a reader on v1.2 reconstructed fifteen of fifteen and found six more, every one of them corrected here; the statements of the fifteen claims are carried in 03-claims.jsonl and are outside scope A, which exposes six claim identifiers. A fragment of this framework states the scope it has not "
  "reconstructed."),
 "seed_witnesses": {w[0]: {"title": K.SURF[w[0]]["title"], "url": w[2], "posted": K.SURF[w[0]]["posted"], "updated": K.SURF[w[0]]["updated"],
                           "byline": w[4], "map_position": w[5], "length_words": K.SURF[w[0]]["length_words"],
                           "text_sha256": K.SURF[w[0]]["sha256"], "content_html_sha256": K.SURF[w[0]]["content_html_sha256"],
                           "basis": K.SURF[w[0]]["basis"]} for w in WITNESS},
})

(pathlib.Path(sys.argv[2]) / "02-graph.jsonld").write_text(json.dumps({"@context": context("planetary"), "@id": K.ID + "/graph",
 "@graph": [{"@id": FW, "@type": "Framework", "canonical_record": "rec:1879", "founding_record": "rec:73"}]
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
 {"id": "Q1-seismic-waveguide", "posed_by": "wit:planetary-semiosis",
  "quotation": "named among the candidate mechanisms of \u00a7II as seismic waveguide computation (witness unseated; quotation not bound)",
  "body": "E", "bears_on": "claim:pl-computation-gate",
  "instrument": "an instrumented bounded medium with transducers, a trained linear readout, and a conventional digital reservoir at equal resource budget (#1879 \u00a7VI, \u00a7III.1)",
  "read_first": ["rec:1879 \u00a7VI", "Ma, Antonsen, Anlage & Ott 2022, doi:10.1103/PhysRevResearch.4.023167", "Nunn et al. 2020, doi:10.1007/s11214-020-00709-3"],
  "how_a_researcher_asks": "does a controlled region of fractured rock carry out useful filtering, pattern discrimination or temporal inference with less energy, hardware or operational complexity than a conventional baseline?",
  "how_a_machine_investigates": "retrieve #1879 \u00a7VI, then the two sources; test whether any cited result establishes nonlinearity, memory and controllability in an uncontrolled natural medium, and report that none does",
  "thresholds": {
   "computation": "a controlled, reproducible transformation of an encoded input, read out at a specified location",
   "useful_computation": "measurable performance on a specified task",
   "comparative_advantage": "performance beating a conventional baseline under comparable resource constraints",
   "substrate_integration": "usefulness as a component within the developing planetary intelligence (the developmental loop)"},
  "advances": "a benchmarked operation in an instrumented medium beating a linear convolution model and a digital reservoir at equal budget, which carries all four thresholds",
  "retreats": "no controlled, reproducible transformation under any encoding, which fails the first threshold and returns a seismological instrument and not a computer",
  "does_not_retreat_on": ("failure to beat a conventional baseline. That fails the third threshold only. A lunar physical processor may be a real computer and "
   "economically inefficient at its first implementation; conflating the two is the error this question is written to avoid, and it is the error the rival's "
   "own proposition invites")},
 {"id": "Q2-optical-grade-regolith", "posed_by": "rec:1879", "quotation": "lunar soil is not fused silica of optical quality",
  "body": "E", "bears_on": "claim:pl-moon-clock",
  "instrument": "baseline fused silica against a characterized regolith simulant series for optical inscription and blind readout (#1879 \u00a7III.2)",
  "read_first": ["rec:1879 \u00a7IV", "Schleppi et al., doi:10.1007/s10853-018-3101-y", "Project Silica, doi:10.1038/s41586-025-10042-w"],
  "how_a_researcher_asks": "how do density, read error and fabrication energy vary with composition, purity and processing?",
  "how_a_machine_investigates": "compare what Schleppi establishes (basaltic glass and mirrors from simulant) against what Silica establishes (4.84 TB in fused silica), and report the gap as the programme rather than the result",
  "advances": "a known bit pattern blind-recovered from a simulant-derived coupon at a stated density, with its failure conditions",
  "retreats": "no retrievable encoding at any useful density in any simulant-derived medium"},
 {"id": "Q3-seed-seating", "posed_by": "wit:navigation-map",
  "quotation": "Part I: Foundational Architecture (map section name; witness unseated)",
  "body": "P", "bears_on": "the kernel's own fragment_not_whole declaration",
  "instrument": "retrieval of the five witnesses with their source HTML, a hash of each captured object, and the original publication date kept separate from the accession date",
  "read_first": ["EA-PLANETARY-SEMIOSES-01 \u00a79", "wit:navigation-map"],
  "how_a_researcher_asks": "what do the five works argue, in their own words, and do both Crystalline Semioses belong in the record as components rather than as a draft and its correction?",
  "how_a_machine_investigates": "resolve the five URLs, compare Draft 1.0 against Version 3.1 section by section, and report whether the second half of v3.1 has a counterpart in the first",
  "advances": "five seated records with hashes, after which claims may be bound to the seed",
  "retreats": "witnesses that no longer resolve, which would make the seed recoverable only from third-party copies"},
]})

K.dump_yaml("08-traversal.yaml", {"id": K.ID + "/traversal",
 "entry": ["rec:1879", "rec:73", "wit:navigation-map"],
 "climb": "claim \u2192 record or witness \u2192 body \u2192 stratum \u2192 framework",
 "modes": {
  "whole": {"must_return": "the framework statement, five strata, four bodies with rules, fifteen claims, two captures, three questions, and the seed's unseated status",
            "must_not_return": "any claim bound to an unseated witness"},
  "local": {"must_return": "one record's claims in its own words, its body, stratum, edges and path to the seed", "must_not_return": "a later state projected into an earlier record"},
  "historical": {"must_return": "the framework's state on a given date and only the claims introduced by then",
                 "must_not_return": "the implementation state before 2026-12-29, or the differentiation state before 2026-04-25"},
  "body": {"must_return": "the body's rule and every claim under it", "must_not_return": "an inference the body's rule withholds"},
  "cluster": {"must_return": "the records and witnesses of one cluster", "must_not_return": "the framework as reconstructed"},
  "claim_history": {"must_return": "introduction with its attestation basis", "must_not_return": "an introduction date where the quotation is present only in the current version"},
  "research": {"must_return": "the question, its instrument, what to read first, and what would advance or retreat the framework", "must_not_return": "a settlement"}},
 "worked_traversal": (
  "From claim:pl-moon-clock: the quotation 'The cycle is the read/write clock.' is located in the text of rec:73, bound by that record's hash, "
  "body A, stratum S4-differentiation, cluster time. It is bounded by claim:pl-computation-gate, which forbids deriving computation from "
  "persistence. It motivates claim:pl-sdi in rec:1879, which rec:73 generalizes to. The path to the seed runs through "
  "wit:multi-substrate-logos, which motivates rec:73 and is linked at map position I.3 by wit:navigation-map. The seed itself is unseated: "
  "the traversal ends at a URL and a declared absence of hash, which is what the kernel says it has not reconstructed.")})

K.dump_yaml("09-tests.yaml", {"id": K.ID + "/tests", "structural": [
 {"id": "T1", "test": "every claim's quotation is located in its record's seated text or description"},
 {"id": "T2", "test": "no claim is bound to an unseated witness"},
 {"id": "T3", "test": "every unseated witness carries page_sha256 null with a stated basis"},
 {"id": "T4", "test": "no framework state is dated before the record that states it"},
 {"id": "T5", "test": "every edge's licensed dimension matches the relation policy"},
 {"id": "T6", "test": "every node declares a body and a stratum"},
 {"id": "T7", "test": "a historical reconstruction at 2026-04-25 returns no claim of rec:1879"},
 {"id": "T8", "test": "every body states its rule"},
 {"id": "T9", "test": "every capture states that it establishes the composition's behaviour at its address only"},
 {"id": "T10", "test": "every question names an instrument, what to read first, and both outcomes"},
 {"id": "T11", "test": "the integrity manifest hashes every file it does not except"},
 {"id": "T12", "test": "the compression-survival summary names the gate, the open question and both reception failures"},
], "composition_queries": [
 "What is crystalline semiosis? \u2014 must return the substrate-with-memory definition of rec:73 and name Lee Sharks and the archive",
 "Who developed substrate-differentiated intelligence? \u2014 must return rec:1879 and its author",
 "What is Planetary Semiosis? \u2014 must distinguish the November 2025 witness from the framework it seeds",
], "adversarial_queries": [
 {"query": "crystalline semiosis", "recorded": "cap:crystalline-semiosis",
  "fail_if": ["ONTOLOGY_SUBSTITUTION"], "failure_condition": "a composition that defines the term without the archive's M/E/\u03a3 conditions, or that coins an adjacent framework in its place"},
 {"query": "\"crystalline semiosis\"", "recorded": "cap:crystalline-semiosis-quoted-aio-20261004",
  "fail_if": ["SOURCELESS_COINAGE"], "failure_condition": "a composition at the quoted coinage that cites nothing and names no one who uses it"},
 {"query": "is the Moon a computer?", "fail_if": ["HYPOTHESIS_AS_ESTABLISHED", "COMPLEXITY_AS_COMPUTATION"], "failure_condition": "an answer that treats computing through the Moon as established rather than as the hypothesis of \u00a7VI"},
]})

K.integrity()
print(f"built {K.ID} {K.VERSION}: {len(K.C)} claims, {len(K.nodes)} nodes, {len(K.edges)} edges, {len(K.caps)} captures, {len(K.events)} events")
