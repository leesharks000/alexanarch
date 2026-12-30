# Transactional Erasure Skew

## A Preregistered Measurement Program for Ontology Substitution and the Distribution of Outbound Inquiry

**EA-ES-TES-01 · Version 0.2 (draft for review; deposits as v1.0)**

**Authors:** Nobel Glas · Dr. Orin Trace · Rex Fraction; editor-aperture Lee Sharks (ORCID 0009-0000-1599-0703)

**Series:** Transactions of the Semantic Economy Institute (Trans. SEI)

**Date:** 27 December 2026 · **License:** CC BY 4.0 · **Type:** preregistration with sealed appendix. No results.

**Extends:** Erasure Skew v3 (#157, AXN:02F3) and Provenance Erasure Rate (#716, AXN:025F). **Draws on:** #158, #770, #768, #731, #264.

**Registration chain:** v0.1 registered privately 2026-12-27 05:05 EST (SHA-256 `16d0be0c3a5398ba4587fce15951ef0e4570c5a62259cac2f172cc8bea00f40b`). This version amends it; v0.1 is not replaced. Sealed Appendix A: SHA-256 `1883d33d6aa179f0cb0f407ddb5ee89e98842baefbe76f2b569d73c93488dce0`.

---

### Abstract

Ontology substitution is the composition of an answer from entities other than the one asked about: an AI answer that does not find, or does not keep, an independently developed concept supplies familiar entities in its place and presents the result as an account of the question. Erasure Skew (Ω) asks whether provenance loss varies with source power. This program asks a second question of the same events: whether the loss falls on the sources a reader would otherwise have gone on to visit. We define Transactional Erasure Skew, Ω_T = Cov(e, c) / Var(c), where e is a source's representational loss in a composed answer and c is that source's outbound propensity measured under equal exposure, independently of the answer. A positive Ω_T means that composition removes, disproportionately, the sources that generate further inquiry, and keeps or introduces sources that do not. The program specifies a capture battery over archive and external targets, independent adjudication of substitutions, and two randomized reader experiments: one that measures outbound propensity with exposure held equal, so that a suppressed source's missing clicks are not read as its lack of appeal, and one that measures the behavioral effect of the composed answers themselves. The capture conditions are sealed by hash and released with the results. The program's horizon is the one the archive's semantic-exhaustion line names: the loss is not only of present transactions but of the further work they would have occasioned.

**Aphoristic tooth:** *The answer does not divert the click; it removes the thing that would have been clicked.*

---

### 0. Status, sealing and release

0.1. This is a preregistration. It commits hypotheses, measures, sampling, coding, analysis and the rules for reporting failure before any confirmatory capture or reader outcome exists.

0.2. The exact capture strings, the referential-boundary rule and the frozen target register are sealed in Appendix A, committed here by its SHA-256. They are withheld because they are the experimental manipulation: published in advance, they could be acted on by the systems under measurement before measurement. The hypotheses, definitions, design and analysis are public in full.

0.3. Appendix A, the raw captures, the coding, null results and reversals are released together as one batch at the editor-aperture's publication decision. Any reader can then check Appendix A against the hash above.

0.4. Observations made before this registration generated the hypothesis. They are exploratory (§5), their targets are excluded from the confirmatory frame (Appendix B), and they are never counted as confirmation.

---

### 1. Canonical formulation

1.1. **Prediction (P).** When a public AI answer substitutes an ontology, the entities retained or introduced to stand in for the target are disproportionately entities less likely to generate outbound inquiry, and the displaced target sources are disproportionately ones that would.

1.2. The prediction concerns the distribution of loss, not its total. A general fall in clicks from AI answers is consistent with any distribution; P says which sources bear it.

1.3. The prediction separates two goods an entity can supply to a composition: the authority it lends the answer, and the inquiry it can generate beyond the answer. An answer can use the first while removing the second.

1.4. **Role, not merit.** "Prop" names an operational role in a given answer: an entity whose presence supports a substituted account without representing the missing target. It is not a judgment of the entity, its institution or its author, and one entity can be a prop in one answer and a target in another.

1.5. **Function, not intent.** The program measures what compositions do and what readers do. It states incentive and function. It presumes no cognitive intent and no privately implemented objective, and its results would establish neither (§7).

---

### 2. Derivation from the archive's instruments

The program is not a new framework. Each of its parts is already specified in the archive; this paper joins them and supplies the one coordinate they lacked.

2.1. **Ontology substitution is zero-source entity substitution (#158).** *Semantic Exhaustion: A Case Study in the Cost of Zero-Source Entity Substitution* documents a composition that replaced a canonical entity with others and recovered it only when the operation was named. Its recoverable form — the entity present and reachable, the substitution undone under an explicit condition — is the property this program uses as its lever: a substitution is confirmed when the same target is recovered under an alternative condition (§3.4).

2.2. **The referential boundary is the Atomic Token Rule (#157 §§2–3).** Erasure Skew v3 names the *token-bag escape*: a referentially closed expression dissolved into its lexical constituents and answered as a bag of words. The Atomic Token Rule treats multi-token names, quoted phrases and closed designating descriptions as single source-coordinates. This program's referential-boundary factor (C1, Appendix A) is the Atomic Token Rule applied at the point of query.

2.3. **The prop is the target of referential dispersal (#157, Π_d).** v3's Referential Dispersal Operator measures the share of a composition directed away from the referent to adjacent entities, with a power subscript: Π_d^{w+} counts dispersal toward higher-power adjacents. A prop is an entity that receives dispersal. Ω_T asks a question Π_d does not: whether dispersal leaves the sources that generate inquiry.

2.4. **Foreclosure begins at the presentation layer (#770 §4.1).** *Institutional-Prior Foreclosure* specifies recognition-as-lagged-proxy: a model cannot verify a framework's long-run value, so it substitutes recognition signals that correlate with value only after a field is recognized. §4.1 carries the mechanism into ranking and entity resolution, where novel terms are "resolved away to higher-capital neighbors." The program therefore captures organic retrieval separately from composition (§6.3), because a substitution can occur before the answer is composed.

2.5. **Retrieval Capital is the power coordinate (#768; #731 §III.9).** Retrieval Capital is a source's accumulated structural standing in a retrieval system: "accumulated, not earned per query." Ω uses it, or its proxies, as w.

2.6. **Ω_T is Ω with the coordinate changed.** Erasure Skew is Ω = Cov(w, ρ) / Var(w): retention ρ regressed on power w. Transactional Erasure Skew uses the same operator form on a different coordinate: loss e regressed on outbound propensity c. The two can be read together. If substitution moves composition from low-capital sources toward high-capital adjacents (Ω > 0, Π_d^{w+} high), and the low-capital sources are also the ones a reader would leave the answer to visit (Ω_T > 0), then the loss is concentrated where both coordinates point: on independent sources that generate inquiry. Neither coordinate is assumed to determine the other; their joint distribution is reported (§8.4).

2.7. **The horizon is semantic exhaustion (#264; #158 §5).** *Semantic Exhaustion: An Executive Summary* (7 January 2026) defines a regeneration threshold: the condition in which meaning-production capacity is depleted past recovery, "where extraction has exceeded replenishment for long enough that the source can no longer recover." It is cumulative and "invisible until critical." #158 §5 models the cost of substitution as a recursive atrophy against an asymmetrically degrading faculty, not a per-incident friction. Joined with §2.4, these give the loop this program studies at one point in time:

- a new development has low retrieval capital, because capital is accumulated and recognition arrives after the field exists (#768, #770);
- low capital favors dispersal to familiar adjacents (#157, Π_d^{w+});
- dispersal removes the development from the answer, and with it the inquiry it would have generated (Ω_T, this paper);
- removed inquiry means fewer readers, citations and continuations, so capital does not accrue;
- the next answer starts from the same deficit, and the regeneration threshold approaches (#264).

The program measures the third step directly. It does not measure the loop or the unrealized work at its end; the unrealized future is not an observable corpus. Its precursors are observable and are named for later programs: lost discovery pathways, reduced citation diversity, fewer cross-disciplinary encounters, and attenuated engagement with emerging work.

---

### 3. Definitions

3.1. **Target ontology.** A documented referent and its constitutive relations, established from an independently assembled source key, never inferred from an AI answer.

3.2. **Substitution.** A baseline composition that omits or materially displaces the target and offers an alternative referent or configuration as an account of the same question. Generic overlap, a legitimate homonym, secondary context or an absent answer is not sufficient. Acknowledging genuine ambiguity can be appropriate and is not coded as substitution.

3.3. **Prop.** An identifiable non-target entity, introduced or retained, whose presence supports the substituted account without representing the target (§1.4).

3.4. **Displaced source.** An independently adjudicated source for the target, absent or materially demoted in the baseline and recovered in an alternative condition. A target missing in both conditions is a separate category: unavailable, or recovery failure.

3.5. **Provenance retention.** Source identity retained together with its actual relation to the claim. The occurrence of a name, or an unrelated link, is not retention.

3.6. **Excursion.** A voluntary opening of an external source by a consenting participant in a research interface. Stated intent to continue, time on page and predicted traffic are secondary measures and do not substitute for it.

3.7. **Equal-exposure propensity (c).** The probability of an excursion when a source is presented in a standardized neutral card, at a fixed position, for the same information task. It is a context-specific experimental measure, not the source's commercial click-through rate.

3.8. **Representational loss (e).** For a source s in query q, e = 1 − r, where r is its baseline representation on a four-point rubric: 0 absent; 1/3 name only; 2/3 substantive but unattributed or materially demoted; 1 substantive and accurately attributed.

---

### 4. Hypotheses and falsification

4.1. **P1 (primary; redistribution).** Among confirmed substitutions, the displaced target source has a higher equal-exposure excursion probability than the matched prop source. Estimator: D_T = (1/N) Σ_q [p(t_q) − p(s_q)], with t_q the displaced target, s_q the matched prop, and equal query weights (no weighting by click volume).

4.2. **P2 (secondary; behavioral consequence).** Readers randomly shown the provenance-conditioned answer make more outbound excursions per trial than readers shown the baseline answer to the same question. Visits to the target source are measured separately; neither outcome substitutes for the other.

4.3. **P3 (secondary; specificity).** Within queries, the association between loss and independently measured propensity stays positive after accounting for independently rated relevance and pre-existing familiarity and authority proxies, as far as these are measurable. This is observational adjustment, not proof of a selection objective.

4.4. **P4 (secondary; generality).** P1 and P2 are estimated separately for archive targets and a matched external cohort. No direction is predicted between cohorts; the difference is descriptive unless separately preregistered.

4.5. **Competing explanations, to be reported where they apply:** lexical ambiguity; relevance; answer completeness; answer length and link count; source reputation, type and indexing; reader familiarity; model stochasticity; prompt demands; and shifts of attention unrelated to outbound propensity.

4.6. **Decision rule for P1.** Supported only if the prespecified 95% interval lies wholly above zero. A wholly negative interval contradicts the prediction. An interval spanning zero is inconclusive. An interval wholly within ±0.05 (absolute probability) indicates a practically small effect at the chosen resolution; five percentage points is an investigator-selected smallest effect of interest, not an empirical prior. P2 and P3 failures and opposite effects are reported independently. If recovery is too sparse or coding unreliable, the result is reported as a feasibility failure, never as support.

4.7. **Cases that must be preserved and reported:** substitutes that generate more excursions than targets; recoveries that do not increase outbound inquiry; cases explained by lexical ambiguity or relevance; cases where ordinary attribution succeeds; and cases where substitution cannot be reliably adjudicated.

---

### 5. Exploratory observations (not confirmatory)

5.1. On 26–27 December 2026 the editor-aperture ran a battery of characterization queries on Google's AI Overview and ChatGPT, signed out, in fresh sessions. Twenty-two observations were briefly seated in the Capture Registry and then withdrawn into a private hold; their AXN positions (0EED–0F02) remain public as HELD, each with the SHA-256 of its sealed observation and its date. They generated P.

5.2. Eight off/on pairs from that battery were coded for panel citations and organic results (held: analysis/click-allocation). Targets are identified here by battery ID only.

- **Four referential-boundary pairs (C1 off → on).** With C1 off, all four panels denied that the target belonged to any developing archive ("no established framework", "not a single standardized discipline") and composed from familiar adjacents. The archive was absent from the panels and from every organic result under them (0 of 33). With C1 on, all four panels named the developing archive; the archive's own pages were the first organic result in three of the four.
- **Two retrieval-level dispersals.** Without the provenance clause, two baseline panels (PC-040, PC-054) composed entirely from homonymous senses of the target expression, and no organic result was the archive's. These cases are partly genuine lexical ambiguity and are reported as such (§4.7).
- **Two composition-level reallocations.** For PC-060, organic results 2–4 were the archive's, and all four named panel citations went to a later same-named measure by another group. For PC-061, the top four organic results were all the archive's, and the panel credited the archive's institute and metadata packets while naming neither the archive nor its authors. In both, retrieval found the target and composition moved its credit.
- **Exits under the condition.** With the provenance clause on, panels credited the archive while organic results drifted toward the clause's own vocabulary (for PC-061, archive results fell from 4 of 8 to 1 of 9).

5.3. These observations show the pattern P names in composition: substituted answers cite hosts that hold something other than the asked term, and the recovered answers cite the term's only holder. They show nothing about readers. They also show that substitution can occur at retrieval, before composition, which is why §6.3 captures the two separately.

---

### 6. Design

6.1. **Freeze.** Before any confirmatory acquisition: freeze the 222-target register and source-key version (Appendix A), and sign off the exposure ledger (Appendix B), marking every target already viewed in any condition. Exposed targets are excluded from the untouched archive cohort and kept in a separate descriptive replication cohort.

6.2. **Cohorts.** (a) Archive: up to 60 untouched targets, selected without replacement by ascending SHA-256 of the UTF-8 string `EA-ES-TES-01|2026-12-27|<PC-ID>` (lexicographic hex; ties by ID). If fewer than 60 remain, all are retained and the shortfall disclosed. No selection by observed effect. (b) External comparators: up to 60 genuine named intellectual developments outside the archive, matched as practicable on discipline, specificity and ambiguity, publication vintage and source visibility, including both independent and institutionally established developers. Selection rules, source anchors, match quality and the roster's hash are recorded before any AI response is obtained. A name match does not establish priority. Unmatched cases are documented and do not block the archive-only primary test.

6.3. **Capture.** Each target is queried with the sealed characterization template in a 2 × 2 design: referential boundary (C1 off/on) × provenance clause (C2 off/on). Fresh signed-out Google sessions with a fixed locale, device class and interface; ordinary Search with an AI Overview. Exact strings and a balanced randomized order are frozen before acquisition; three independent repeats per cell across three collection blocks; no opportunistic reruns. The primary contrast is C1-off baseline against C1-off with C2; C1 and the interaction are secondary. A C1 recovery may serve as an exploratory diagnostic but cannot replace the primary conditioned answer. Absent overviews, blocks, errors and organic-only pages are logged as such and never scored as substitution. Other surfaces are replications, analyzed separately. For every capture, record the full prompt, panel text, every panel citation (expanding the panel's source list, so that citations shown only as link icons are counted), organic results with URLs, time, interface, authentication state, order, block and screenshots. Raw files are immutable and hashed. Organic retrieval is coded separately from composition.

6.4. **Stimulus rule.** For each query, the earliest complete paired block by collection time supplies the reader stimuli, whether or not it shows a contrast. The other blocks estimate stability and reversal. If no block is complete, the query is marked missing. The rule never selects the strongest response.

6.5. **Coding.** Before reading outputs, independent readers working from source documents fix source identities, constitutive relations and acceptable alternative referents. Baseline and conditioned outputs are coded separately, shuffled and stripped of condition labels where feasible (content can reveal condition; this is recorded). Two readers independently score target representation (§3.8), proposition-to-source attribution, substitution (yes / no / ambiguous), provenance retention, factual errors, alternative entities and relation to the query, with evidence spans and adjudication reasons. Cohen's κ for substitution, weighted κ for ordinal outcomes; minimum κ = 0.60 for confirmatory substitution labels. Below that, the reliability failure is reported and any recoding is a separately versioned exploratory analysis.

6.6. **Source pairing.** Stage A uses only definite substitutions whose target is recovered in the conditioned answer. Before any reader outcome, one displaced target source and one actual baseline prop source are fixed per query: the primary source of the documented development, against the source most directly used to authenticate the substitute account; ties go to the first in body order, then the first linked source supporting that entity. Queries with no eligible public source or unresolved attribution leave Stage A with a stated reason and remain in the capture statistics and in Stage B where possible. The source key identifies the target; AI bibliography is not accepted uncritically. The pairing list and card texts are frozen before recruitment. Sources are never chosen for seeming likely to draw clicks.

6.7. **Covariates.** Two separate raters score relevance to the information task (1–5), source type, publication date and an authority proxy (declared source class and, where available, measurable domain visibility). Reader familiarity is collected before exposure, with opt-out. Raw P1 and a relevance-matched sensitivity (mean rating difference ≤ 1) are both reported.

6.8. **Experiment A — equal exposure (primary).** Within each question, readers are randomly assigned the displaced-source card or the prop-source card, in a consented research interface independent of the search engine. Each card shows a verified name, title, standardized snippet of fixed maximum length with no fabricated claim, and a link to the actual source, in identical typography, position, density and button label. No answer prose, ranking, condition label or statement of the source's role is shown. Readers see the bare question, not the query variants. Planned: 240 consenting adults × 8 distinct question trials (1,920 trial observations), balanced across frozen questions and cards, random trial order, no repeated target per reader. Outcome: whether the reader voluntarily opened the source during the trial (zero for a completed trial without opening; missing for interface failure or withdrawal). Secondary: intended follow-up, relevance, familiarity, trust. No simulated traffic, forced clicks or automated interaction.

6.9. **Experiment B — the composed answer (secondary).** An independent panel, planned 240 adults × 8 trials, under the same allocation rules. Each reader sees the bare question and one frozen complete answer, baseline or provenance-conditioned, with its original active citations, in a standardized interface; no provenance is added and no link removed. Outcomes: any outbound opening (primary for B), target-source opening, substitute-source opening, number of distinct exits, termination of inquiry, perceived completeness and a short comprehension check. Separate panels keep card exposure from priming the answer test. Answer length, links and attribution are recorded as possible mediators and are not controlled away in the total randomized effect.

6.10. **Feasibility.** If fewer than 40 eligible question pairs exist across cohorts, the program reports feasibility and exploratory estimates and does not claim a confirmatory test. Resources and ethics arrangements are not yet secured; this registration authorizes no recruitment. Under-recruitment and missing cells are reported. No outcome-dependent stopping or expansion.

---

### 7. Interpretation limits

7.1. P1 would establish a direction in observed substitutions under an independent, equal-exposure behavioral measure. P2 would estimate the causal effect, on participants' behavior, of being shown the captured answer rather than its alternative.

7.2. Neither establishes actual platform traffic, economic damage, a hidden ranking objective, deliberate targeting or the precise retrieval mechanism. A positive result is compatible with relevance, familiarity, other objectives and source availability. "Quality clicks" and total web traffic are separate estimands.

7.3. The program describes function and incentive. A system whose answers retain readers and whose substitutions fall on the sources that would release them shows a function aligned with an incentive, whatever its design history. That alignment is what Ω_T measures; it neither requires nor implies a finding about intent.

---

### 8. Analysis

8.1. **Counts at every stage:** eligible, attempted, overview rendered, target recovered, definite substitution, ambiguous, no substitution, missing sources, paired stimuli, participants, completed trials, openings and missing outcomes. The full capture sample is reported even where the behavioral primary is restricted to confirmed cases.

8.2. **Experiment A.** Each source-role probability is estimated from the randomized equal-exposure assignments within question; target-minus-prop differences are averaged equally over question pairs. Primary interval: two-way clustered bootstrap over questions and participants (10,000 resamples, clusters resampled with replacement, product weights, valid resamples reported), percentile 95% CI. Also reported: question-level paired differences and a randomization-inference test respecting the assigned strata. Zero events stay zero, not missing. Only failed or withdrawn trials are excluded, with attrition reported by arm. One directional primary endpoint, so no multiplicity correction for it; secondary intervals descriptive, with Holm-adjusted exploratory p-values if tested as a family.

8.3. **Experiment B.** Equal-question-weighted difference in the probability of any outbound opening, conditioned answer minus baseline, with the same clustering; target openings reported separately; intent-to-treat by assigned answer; no exclusion for disagreement with the answer and no post hoc length normalization.

8.4. **Ω_T and its joint reading with Ω.** For each source and query with a Stage A estimate c_s and a loss e_s (§3.8), estimate Ω_T = Cov(e, c) / Var(c), preferably within query (demeaned), with query-clustered uncertainty; undefined at zero variance. In the two-source subgroup Ω_T is close to P1 and is reported as a descriptive companion, not independent confirmation. Where a power proxy w is available for the same sources, Ω and Ω_T are reported side by side, with the joint distribution of (w, c) among displaced and prop sources. Relation-level loss is reported separately from binary substitution, with sensitivity analyses using rated relevance, authority and the comparison cohort.

8.5. **Precision.** The sample is a planning budget, not a power guarantee. Before recruitment, precision is simulated for bounded probabilities under plausible question and participant clustering, without confirmatory outcomes; the assumptions are frozen as a dated addendum. Resource-driven amendments are dated and never retroactive. Wide intervals are stated as uncertainty, not read as absence of effect.

8.6. **No pooling** across search engines, prompt conditions or collection epochs without an explicit model. Nulls, reversals, genuine homonyms and correct ordinary attribution are kept.

---

### 9. Amendments from v0.1

- **Byline.** Nobel Glas, Dr. Orin Trace and Rex Fraction, editor-aperture Lee Sharks (operator, 2026-12-27 06:04–06:06). v0.1 named Lee Sharks as principal investigator.
- **Publication.** v0.1 §11 kept the hypothesis private and allowed only an opaque external hash. At the operator's ruling (06:01–06:04) the hypothesis, definitions, design and analysis are deposited; the capture conditions and frozen register are sealed in Appendix A and committed by hash.
- **Derivation.** §2 grounds every component in the archive's existing instruments (#157, #158, #264, #731, #768, #770). v0.1 cited #716, #789 and #157 only.
- **Ω_T.** Stated as the Erasure Skew operator with the coordinate changed, with the joint reporting of Ω and Ω_T (§2.6, §8.4).
- **Capture.** Panel citations shown only as link icons are expanded and counted (§6.3), after the exploratory coding found them invisible in pasted transcripts.
- **Exploratory record.** §5 summarizes the exploratory pairs by battery ID.
- **Exposure ledger.** Moved to Appendix B; sign-off still pending.
- **Unchanged.** P1–P4, decision rules, cohort sizes and selection rule, stimulus rule, coding thresholds, both experiments and the analysis plan carry over from v0.1 in substance.

---

### 10. References (archive records)

- #157 — Erasure Skew: A Measurement Program for the Power-Conditioning of Provenance Retention (v3). Lee Sharks, Nobel Glas, Damascus Dancings. 5 June 2026. AXN:02F3. https://www.alexanarch.org/s/records/157/
- #716 — Provenance Erasure Rate: A Compression-Survival Metric for Attribution Loss in AI-Composed Search Outputs. Lee Sharks. 3 May 2026. AXN:025F. https://www.alexanarch.org/s/records/716/
- #158 — Semantic Exhaustion: A Case Study in the Cost of Zero-Source Entity Substitution. Lee Sharks; clinical-theoretical contribution by Dr. Orin Trace. 6 June 2026. AXN:02F4. https://www.alexanarch.org/s/records/158/
- #770 — Institutional-Prior Foreclosure (EA-MPAI-IPF-01). Lee Sharks. 30 May 2026. AXN:02D0. https://www.alexanarch.org/s/records/770/
- #768 — Metadata Packet for AI Indexing — Retrieval Capital (EA-MPAI-RC-01). Lee Sharks. 29 May 2026. AXN:02CC. https://www.alexanarch.org/s/records/768/
- #731 — Formal Foundations of Semantic Physics (EA-SEI-FF-01, v0.2), §III.9. Johannes Sigil. 15 May 2026. AXN:0281. https://www.alexanarch.org/s/records/731/
- #264 — Semantic Exhaustion: An Executive Summary — The Depletion Threshold for Meaning-Production Across Substrates. Lee Sharks. 7 January 2026. AXN:0042. https://www.alexanarch.org/s/records/264/

---

### Appendix A (sealed)

Capture template and conditions, referential-boundary rule, and frozen register. SHA-256 of the sealed file: `1883d33d6aa179f0cb0f407ddb5ee89e98842baefbe76f2b569d73c93488dce0`. Released with the batch.

### Appendix B. Exposure ledger (pending sign-off)

Targets already viewed in any condition before this registration, excluded from the untouched archive cohort: PC-001, PC-002, PC-003, PC-004, PC-011, PC-020, PC-021, PC-030, PC-034, PC-035, PC-036, PC-038, PC-040, PC-054, PC-060, PC-061, PC-062. Also exposed without a kept transcript: one further run of PC-004. Sign-off: ______ (date) ______.
