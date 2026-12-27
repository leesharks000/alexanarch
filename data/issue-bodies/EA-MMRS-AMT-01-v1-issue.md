### Protocol Version

alexanarch-deposit-protocol/v1

### Title

The Annus Mirabilis Test: Custody of Past Discovery Is Not the Capacity for the Next (EA-MMRS-AMT-01 v1.0)

### Creator

Nobel Glas

### ORCID

0009-0000-1599-0703

### Date

2026-12-27

### Description

Recognizing Einstein today is recognizing work a century of physics has already certified. The Annus Mirabilis Test asks the other question: whether the present knowledge infrastructure, institutional and computational, could recognize intellectual achievement before its certification, from an author without standing. A toy model applies the regeneration-sorting law of #783 to standing: entry(S) = f + (1 − f)·S²/(S² + S50²), with review and intactness filters, a decision on admission conditional on withdrawal (G4), career-level access, publication delay calibrated to Björk and Solomon's physics mean, a return channel ρ for deposited work, and a machine-mediation layer at which a work without standing is dissolved: not retrieved, unattributed, or replaced by a neighbouring concept that asks no revision. Under 1905 conditions a technical examiner has the year of miracles in about four careers in five; under a 2026 composite, two to five in a million. Where entry has no floor and no other source of standing the probability is exactly zero. A second trap follows behind the first: when attribution itself requires standing, deposits confer none, and an author outside the journals has no route. Appendix A, Anus Mirabilis, sets two simulated fixtures of the four 1905 papers' reception under contemporary journals and composition systems against the record of 1905–1922 and finds every verdict attested in the period, delivered after print rather than at entry. Appendix B prints the code.

### Content Type

Theoretical paper with toy model, simulated reception fixture and empirical instrument design; journal article (Transactions of the Semantic Economy Institute)

### License

CC-BY-4.0

### Substrate Disclosure

AI-assisted (substrate). Composed under Lee Sharks's direction, 2026-12-27. v0.1 and v0.2 drafted by ChatGPT (OpenAI) in session and registered privately 14:05–14:20 EST; the toy model and v0.3–v1.0 by Claude (Anthropic; TACHYON) in session, each review point checked against the code, the stored results and the sources before it was applied; Appendix A's two fixtures by ChatGPT at the operator's direction, its historical reading by Claude; title of Appendix A, byline and venue the operator's.

### Keywords

Annus Mirabilis Test, institutional mediation ratchet, Einstein 1905, reception before consecration, standing, regeneration-sorting law, absorbing zero, return channel, machine mediation, ontology substitution, admission on withdrawal, fragmentation, constitutive intervention, injection, Anus Mirabilis, Machine-Mediated Reception Studies

### Related Identifiers

#838 (Machine-Mediated Reception Studies: the field this extends); #783 (Fear and Trembling: the regeneration-sorting law and the Mediation Ratchet); #770 (Institutional-Prior Foreclosure); #1829 (Depart from Me: W, C, K, M; θ_in and θ_out; G and U scales); #1769, #1770, #1773, #1783 (the combined audit of disciplinary journals); #1209 (Adversarial by Origin); #1849 (The Country Club at the Retrieval Gate); #1870 (The Hypocrisy Measure); #1873 (Transactional Erasure Skew: the live-system companion); #716 (Provenance Erasure Rate)

### Version

v1.0

### Methodology

Toy model: nine manuscripts on their historical receipt dates (Princeton Collected Papers), four parallel author profiles, three regimes (1905 journal, 2026 journal, 2026 generous), one million careers per cell (half a million for the machine layer), common random numbers, chronological fixed-point resolution, Wilson 95% intervals; decomposition by restoring one 1905 gate at a time; sweeps of floor, delay, return channel and machine floor; a closed-form delay ceiling. Reception fixture: two simulated fixtures (four editorial letters and four summaries; one whole-program answer with follow-up and conditioned control), read against cited historical sources on the papers' reception, 1905–1922. Empirical instrument specified (manuscript conditions, two clocks, G0–G5 and U0–U4, four author profiles, three career arms, the access gate, four retrieval corpora, controls); not run.

### Falsification Conditions

Each prediction in §7 names what counts against it: unaffiliated first manuscripts entering review at rates near those of affiliated authors with equal records; no depth gradient in G1–G4 once warrant is matched; recognition-stripped and established versions receiving the same codes; equal θ_in and θ_out on matched evidence; G4 no more frequent for deep manuscripts than incremental ones; all-four outcomes tracking single-paper outcomes; a deposited version reproducibly treated better than an undeposited one with content held constant; bare compositions of concepts without standing carrying their defining claims with attribution at rates near those with standing; corpus D's authority signals leaving composition unchanged; conditioned runs composing the same relations as unconditioned; no change in incumbent share across rounds at fixed warrant. The toy model's numbers are assumptions made visible, not estimates.

### Body

# The Annus Mirabilis Test

## Custody of Past Discovery Is Not the Capacity for the Next (EA-MMRS-AMT-01)

**Nobel Glas**

*Transactions of the Semantic Economy Institute* · Version 1.0 · 27 December 2026 · with Appendix A, *Anus Mirabilis*, and Appendix B, the toy model's code

*Substrate. v0.1 (the Annus Mirabilis Test and the institutional mediation ratchet) and v0.2 (Before the Year of Miracles: the career-level extension, the nine-paper chronology, the gate-policy anchors and the scheduling code) were drafted by ChatGPT (OpenAI) in session under Lee Sharks's direction and registered privately on 27 December 2026, 14:05–14:20 EST. The toy model and the prose standalone v0.3 were built by Claude (Anthropic; TACHYON) at the operator's request, 14:25–14:35. v0.4 answers a review round of three reports (15:18), each point checked against the code, the stored results and the sources before it was applied, and takes in the operator's line of 15:21, "einstein was an *injection attack*", with the distinction drafted beside it in session by ChatGPT. v0.5 adds the machine-mediation layer (§5.11) at the operator's question of 15:46: "what happens when we include machine mediation dynamics that dissolve any contribution without standing from retrieval, representation, or ontology, and dissolve concepts without standing into neighboring concepts without teeth?" v1.0 takes in a review of v0.5 (16:11), each point checked against the code and applied where it held, with the affected cells rerun; it adds Appendix A at the operator's direction (16:11), developing ChatGPT's counterfactual fixtures of the four papers' reception against the historical record of 1905–1922. Byline and venue are the operator's (16:48). The survivorship correction is the v0.2 session's; the estimate tested in §5.14 is the operator's (14:25): "my sense is, that the likelihood of a year of miracles under contemporary conditions is approximately negative zero."*

---

### 0. Status

0.1. A working design and a toy model. No empirical evaluation has been run under this specification. The historical source packets, the recognition-stripped manuscript versions and the independently adjudicated argumentative invariants are not yet seated. Nothing here is a confirmatory registration.

0.2. The toy model's numbers are assumptions made visible, not estimates of contemporary publishing. What §5.13 claims as robust is structure: the exact zero when entry has no floor and no other source of standing, the compounding of gates across four deep papers, the timing window, the difference between a delayed discovery and a fragmented program, and the second trap the machine layer sets behind the first. Every parameter is stated in §5.3 and swept.

0.3. The paper extends Machine-Mediated Reception Studies (#838) and stands on the combined audit of disciplinary journals (#1769, #1770, #1773, #1783, #1829), on Institutional-Prior Foreclosure (#770), on the regeneration-sorting law and the Mediation Ratchet of *Fear and Trembling* (#783), and on the archive's account of origin-based classification (#1209, #1849). Its live-system companion is the preregistration *Transactional Erasure Skew* (#1873).

0.4. Appendix A, *Anus Mirabilis*, sets two simulated fixtures of the four papers' reception, written by ChatGPT at the operator's direction, against the historical record of how the papers were received between 1905 and 1922. Appendix B prints the toy model's code.

### 1. The question

1.1. **The conventional reading, in full.** The scientific institutions of the present hold the work of 1905 in custody. They published it, they teach it, they celebrate it, and they recognize it at once. The journal that printed 1905 is still publishing. A physics student meets special relativity in the first years of study. Every public AI system asked about the photoelectric effect names its author correctly. On this reading the system works: the revolutionary work was published, recognized and carried forward, and the institutions that did so are the ones we still have.

1.2. **What the reading measures.** Recognizing Einstein today is recognizing work whose value has already been certified, by a century of physics, by the Nobel committee, by every institution that has since depended on it. It is a test the work has already passed. It tells us nothing about whether the same institutions would admit the work before its certification, from an author without standing, at the moment when its value could not yet be read off its standing.

1.3. **The distinction.** Custody of the history of discovery is not the capacity to recognize discovery. A knowledge system could recognize every past revolution perfectly while impairing the conditions under which the next one could be written, submitted, read and carried. The two are independent. The test is built to measure the second.

1.4. **The question, stated.** Does the contemporary knowledge infrastructure, institutional and computational, have the capacity to recognize intellectual achievement whose value has not already been certified by the institutions it consults?

### 2. Before the year of miracles

2.1. **The survivorship correction.** A test that begins in 1905 grants Einstein the standing he had in 1905: five published papers, a doctorate under way, an occupation. That standing is not an independent variable. It is an outcome of the very operations under test. The test begins with his first manuscript, in December 1900, and lets him accumulate standing only through the operations of the system being tested.

2.2. **The nine manuscripts.** From the chronology of the Princeton *Collected Papers* (printed as `career-timeline.json` in Appendix B.0):

| Paper | Received | Published | Days |
|---|---|---|---|
| Conclusions Drawn from the Phenomena of Capillarity | 16 Dec 1900 | 1 Mar 1901 | 75 |
| On the Thermodynamic Theory of the Difference in Potentials | 30 Apr 1902 | 10 Jul 1902 | 71 |
| Kinetic Theory of Thermal Equilibrium and of the Second Law | 26 Jun 1902 | 18 Nov 1902 | 145 |
| A Theory of the Foundations of Thermodynamics | 26 Jan 1903 | 16 Apr 1903 | 80 |
| On the General Molecular Theory of Heat | 29 Mar 1904 | 2 Jun 1904 | 65 |
| On a Heuristic Point of View Concerning the Production and Transformation of Light | 18 Mar 1905 | 9 Jun 1905 | 83 |
| On the Movement of Small Particles Suspended in Stationary Liquids | 11 May 1905 | 18 Jul 1905 | 68 |
| On the Electrodynamics of Moving Bodies | 30 Jun 1905 | 26 Sep 1905 | 88 |
| Does the Inertia of a Body Depend Upon Its Energy Content? | 27 Sep 1905 | 21 Nov 1905 | 55 |

2.3. **What the dates show.** Receipt to print took 55 to 145 days: 730 days in all, a mean of 81.1 (2.7 months). The third manuscript was received before the second was published. The relativity paper appeared on 26 September; the mass–energy paper was received the next day. Standing at each moment can be reconstructed from these dates without importing any later recognition.

2.4. **Development before achievement.** Einstein judged the first two papers harshly himself. Sending Johannes Stark his offprints in December 1907, he kept back "my two worthless first papers" (*Collected Papers* vol. 5, doc. 66; vol. 2's editorial note gives the German, "meine zwei wertlosen Erstlingsarbeiten"). They were also the route by which a patent clerk entered the journal that would carry 1905, and the start of the line of work on molecular forces and statistical mechanics that led to the Brownian motion paper. A knowledge infrastructure has to be able to carry a researcher's development before the achievements appear, not only to recognize the achievements once they have.

2.5. **The 1905 gate (secondary source).** By the physicist Frank Tipler's account, quoted in 2020, "none of the papers were sent to referees": the editors decided, and only manuscripts any professional physicist would recognize as ignorant of elementary physics were refused. The account is secondary, and it names Planck as editor-in-chief; the editor of the journal from 1900 to 1906 was Paul Drude, and Planck's own editorship is dated by its historians from 1906. Whatever the exact practice and rate, the gate read an unknown author on content. That is the floor §5 models, and its 1905 value is a calibration, not a measurement.

### 3. The institutional mediation ratchet

3.1. **The chain.** Original production (claim, evidence, argument, provenance) passes institutional selection (scope, editorial judgment, permissible reach, credentials, evidentiary thresholds) and becomes published disciplinary stock: a selected and possibly transformed representation of what was produced. That stock passes computational selection (indexing, retrieval ranking, entity recognition, source authority, composition, attribution) and becomes publicly represented knowledge. Public representation then shapes subsequent research, citation, recognition, appointment and production, and returns to institutional selection.

3.2. **The hypothesis.** The chain does not only reproduce an existing distribution of intellectual authority. It can progressively raise the cost of displacing it. A proposition accumulates the appearance of support through the production of work that presupposes it. Its rival is then evaluated against that accumulated standing rather than against the original warrant alone.

3.3. **Each link is already measured in the archive.**

1. *The history of the object filed as one more reception.* *Classical Receptions Journal* publishes the history of its object's making and files that history as one more reception (*Who Speaks for the Classics*, #1770, from the audit *Daffodils*, #1769).
2. *Admission on withdrawal of the claim.* *Ancient Philosophy* admitted a claim about the making of its corpus only once the claim was withdrawn, three times over, across three states of the evidence (*This Is Not Philosophy*, #1773).
3. *The atom adjudicated and the whole left unread.* *Classical Philology* adjudicates the atoms of a case one by one and leaves the argument from the whole unread (*Dead Letters*, #1783).
4. *Consent as warrant, and the asymmetry of exit.* *Depart from Me* (#1829) separates W(A), the warrant for an account A from discriminating evidence; C(A,t), the share of a field's printed work at time t that presupposes A; K(A,t), the accumulated stock of work whose description, organization or standing depends on A; and M(A,t), the material command attached to A. None is the other. It writes θ_in for the strength of warrant on which A entered and θ_out for the strength a challenge needs to displace it, and finds the asymmetry: the incumbent accumulates consent through work conditional on its standing, while "a challenge must already have the consent that only A's displacement could give it."
5. *The lagged proxy.* *Institutional-Prior Foreclosure* (#770, 30 May 2026): a model takes institutional recognition as a lagged proxy for legitimacy and cannot require a field to already exist before assisting the labor by which fields come to exist.
6. *The trap and the failed return channel.* *Fear and Trembling* (#783) sorts systems by how regeneration behaves as diversity goes to zero. With an exogenous floor (Case 1) a system cannot be trapped. With super-linear vanishing (Case 3) there is a bistable trap. Its Mediation Ratchet gives the closed-form threshold α* = p/g₀ at which a floored substrate acquires an absorbing trap, and its Field Remapping names the case where unmediated production fails to re-enter at all.

3.4. **The computational link, observed.** #1873 states its conditions at the level of construct: C1 is the referential boundary, C2 the provenance clause. Two sets of observations bear on the computational stage.

1. *Before registration* (#1873 §5.2, eight off/on pairs from the exploratory battery). In four C1 pairs, with C1 off all four panels denied that the target belonged to any developing archive and the archive was absent from every organic result under them (0 of 33); with C1 on, all four named the archive, and its pages were the first organic result in three. Two pairs were retrieval-level dispersals into homonymous senses, partly genuine lexical ambiguity. In two composition-level reallocations, retrieval found the target and composition moved its credit.
2. *After registration* (the batch of 27 December, from 13:14; exposed targets only; held for release with the first addendum to #1873). On Google, eight targets were run with C2 off and on: with C2 off the panel named the archive or its author in three and composed another account in five, one of them a term the archive cedes; with C2 on it named the archive and reproduced the defining record's terms in all eight. Two targets were run with C2 on and C1 off and on: with C1 off both panels denied or bypassed the concept and the archive was absent from panel and organic results; with C1 on both returned the defining record at grain. On ChatGPT, two targets were run with C2 off and on: with C2 off neither showed a search; with C2 on both searched and attributed.

In the post-registration runs, every C1-on and C2-on run returned the archive's record. The records were reachable; what varied was whether they surfaced.

3.5. **The structural correspondence.**

| Institutional layer | Computational layer |
|---|---|
| Admit the evidence, exclude its conclusion | Retrieve the text, exclude its argument |
| Admit local findings, exclude constitutive implications | Keep the details, substitute the governing ontology |
| Evaluate standing instead of warrant | Rank institutional authority instead of substantive relevance |
| Permit publication after substantive withdrawal | Permit representation after semantic liquidation |

### 4. The constitutive intervention read as injection

4.1. **The operator's line.** "einstein was an *injection attack*" (27 December 2026, 15:21). In the precise sense: the 1905 papers introduced propositions that required the receiving system to revise its governing assumptions rather than add information within them. Special relativity was not a contribution to the prevailing account of space and time. It required that account's reconstruction.

4.2. **The distinction a knowledge system must make.** A malicious injection seeks to override legitimate operating constraints, draws its force from manipulating authority, compromises evaluation, and seeks unwarranted control. A constitutive intervention challenges the validity of existing epistemic constraints, draws its force from argument and evidence, demands that evaluation stay corrigible, and seeks warranted revision. To a system that treats the preservation of its existing ontology as a security objective, the two have the same shape: an input from outside the authorized origin that would change the system's governing terms.

4.3. **The classification is already organized by origin.** *Adversarial by Origin* (#1209, 12 June 2026) documents a classification of influence on machine meaning whose organizing variable is origin, not harm: influence is "alignment," "curation" or "safety" when it originates with the platform, and "injection," "poisoning" or "manipulation" when it originates anywhere else. *The Country Club at the Retrieval Gate* (#1849, 13 December 2026) reads that classification at work in a retrieval admission filter, where an instrument "appears to improve as the people it treats worst cease to appear before it." Under an origin rule, a constitutive intervention from an author without standing is classified with attacks before its content is read.

4.4. **The same markers, valued oppositely.** The external paper that shares the archive's term shows the inversion exactly. Zhou et al. (EMNLP 2026) define a provenance erasure rate over injection-origin markers: erasure is what lets an injected prompt pass a trust boundary unflagged, so origin markers are what a system keeps in order to quarantine outside influence. The archive's Provenance Erasure Rate (#716) counts the erasure of authorial lineage: origin markers are what let an outside contribution be credited. Which value the markers take depends on whether the outsider is read as a threat or as an author, and that is decided upstream of any reading of the content.

4.5. **The norm invoked and the conduct observed.** The Hypocrisy Measure (#1870) records an act that invokes a norm's authority while breaking it. A venue that states it considers submissions regardless of the standing of their authors, while its access and entry gates condition on standing, would have that form. It becomes a finding only with witnesses, an observed gate, the strongest alternative reading and a countertest (§5.6).

4.6. **Corrigibility as a security property.** A knowledge system that treats attempts to revise its governing ontology as attacks on its integrity defends its errors with the machinery it uses against exploitation. Intellectual security and epistemic corrigibility then come into conflict. The capacity to receive a warranted constitutive intervention is itself a security property of a knowledge system. Its absence is a vulnerability, not a safeguard. The toy's depth penalty (§5.2, k·d and λ·d) is that conflict written as a rate: the deeper the revision a manuscript asks, the harder each gate presses against it.

### 5. The toy model

5.1. **The law applied.** #783's regeneration-sorting law, with standing as the variable. Standing regenerates only through entry, entry depends on standing, and standing has three sources:

entry(S) = f + (1 − f) · E(S),  E(S) = Sⁿ / (Sⁿ + S50ⁿ),  n = 2

S(t) = P(t) + s_aff + ρ · D(t)

where P(t) is the author's publications in print by time t (intact or liquidated), s_aff the standing conferred by affiliation, D(t) the manuscripts publicly deposited by t (each on its receipt date), and ρ the convertibility of deposited work into recognized standing, with no depreciation over the five-year horizon.

5.2. **Definitions.**

1. f, the floor: the chance that a manuscript from an author with no standing is sent to review on its content.
2. E(S), the evaluator's standing prior: a saturating function of standing, half its maximum at S = S50.
3. a, access: eligibility to submit and be evaluated at all, drawn once per career. An author without access has no manuscript evaluated anywhere.
4. d, depth: how far a manuscript would revise the incumbent account. 0.2 for the five early papers; light quanta 1.0, Brownian motion 0.6, special relativity 1.0, mass–energy 0.8.
5. Review: survival with probability exp(−k·d·(1 − β·E(S))). Intactness: the paper is admitted with its central proposition intact (G5) with probability exp(−λ·d·(1 − β·E(S))); otherwise the offer is admission on withdrawal (G4). β is how far standing softens both penalties.
6. The author accepts a G4 offer with probability w. A refused G4 counts as rejection after review. Desk rejection costs 0.3 months, rejection after review 4 months; the next venue is then tried, up to R venues.
7. An admitted paper appears after a delay. Standing counts it from its publication date, whether intact or liquidated; integrity counts only intact papers. The two are separate variables.
8. The schedule is exogenous. All nine manuscripts are written and submitted on their historical receipt dates whatever happened to their predecessors; standing changes, submission dates do not. Manuscripts are resolved in chronological order across the whole career: a later manuscript published early counts toward an earlier one still being resubmitted (common random numbers, iterated to a fixed point; every cell converged).
9. The annus mirabilis: all four 1905 manuscripts published intact within twelve months of the first's receipt (18 March 1905 to 18 March 1906), as happened.

5.3. **Parameters.** All assumptions. The "2026 journal" is a stylized composite, not any venue: the published figures it is anchored to come from heterogeneous samples.

| | 1905 journal | 2026 journal | 2026, generous |
|---|---|---|---|
| floor f / S50 | 0.85 / 1 | 0.10 / 3 | 0.50 / 2 |
| review k / intactness λ / β | 0.3 / 0.05 / 0.5 | 2.0 / 0.7 / 0.5 | 1.0 / 0.3 / 0.5 |
| venues R | 2 | 4 | 4 |
| delay, submission to print | the nine historical delays, resampled (mean 2.7 months) | lognormal, mean 10.9 months (median 9.88), σ = 0.45 | lognormal, median 5 months |
| access a | 1 | postal 0.6; examiner 0.7; university 1.0 with s_aff = 2; undisclosed 0.5 | 1 |
| author accepts G4 (w) | 0 | 0 (headline); 1 (liquidation arm) | 0 |
| return channel ρ | 0 | 0 (headline); swept 0–2 | 0 |

Anchors for 2026. Björk and Solomon's sample of 2,700 articles in 135 journals gives mean delays from submission to publication of 12.18 months overall, 8.91 in chemistry, 10.93 in physics (5.21 to acceptance, 5.72 from acceptance to print) and 17.70 in business and economics; the model takes the physics mean. Across 88 journals with published figures, "the median rejects 50% of submissions without external peer review" (manusights, edition 2026-10). *Annalen der Physik* reported an average acceptance rate of about 30% in its 2023 editorial. In the model a desk pass of about one in two belongs to an author already holding two or three publications. The floor, the access values, the affiliation standing and the depth penalties have no public anchor. They are the levers the model cannot derive from public data, which is why they are swept.

5.4. **Headline results.** One million careers per cell; author refuses G4 (w = 0); no return channel. Wilson 95% intervals.

| P(annus mirabilis) | postal | examiner | university | undisclosed |
|---|---|---|---|---|
| 1905 journal | 0.796 [0.795–0.796] | 0.796 [0.795–0.797] | 0.800 [0.799–0.801] | 0.796 [0.795–0.796] |
| 2026 journal | 2 × 10⁻⁶ [5.5 × 10⁻⁷–7.3 × 10⁻⁶] | 4 × 10⁻⁶ [1.6 × 10⁻⁶–10⁻⁵] | 9.8 × 10⁻⁵ [8 × 10⁻⁵–1.2 × 10⁻⁴] | 3 × 10⁻⁶ [10⁻⁶–8.8 × 10⁻⁶] |
| 2026, generous | 0.096 [0.095–0.096] | 0.095 [0.094–0.096] | 0.109 [0.109–0.110] | 0.095 [0.095–0.096] |

5.5. **Delay against fragmentation.** The twelve-month window is the strictest outcome. The longer outcomes, 2026 journal:

| Outcome | postal | examiner | university | undisclosed |
|---|---|---|---|---|
| First paper in print within the horizon | 0.128 | 0.150 | 0.664 | 0.107 |
| At least one 1905 paper intact within five years | 0.255 | 0.297 | 0.968 | 0.213 |
| All four intact within five years | 3.6 × 10⁻³ | 4.3 × 10⁻³ | 0.129 | 3.1 × 10⁻³ |
| All four intact within twelve months | 2 × 10⁻⁶ [5.5 × 10⁻⁷–7.3 × 10⁻⁶] | 4 × 10⁻⁶ [1.6 × 10⁻⁶–10⁻⁵] | 9.8 × 10⁻⁵ [8 × 10⁻⁵–1.2 × 10⁻⁴] | 3 × 10⁻⁶ [10⁻⁶–8.8 × 10⁻⁶] |

Extending the window to five years does not close the gap. That separates the retardation of discovery from the fragmentation of a research program: an institution can eventually print one of the 1905 papers and still fail to carry the development as a whole. *Dead Letters* (#1783) found the atom of evidence adjudicated and the argument from the whole left unread. Here the object atomized is a developing body of thought.

5.6. **A career made by liquidation.** With the author accepting every G4 offer (w = 1), 2026 journal:

| | examiner | university |
|---|---|---|
| mean publications in print within five years (w = 0 → w = 1) | 1.40 → 1.85 | 6.35 → 7.20 |
| all four 1905 papers intact within five years (w = 0 → w = 1) | 4.3 × 10⁻³ → 3.7 × 10⁻³ | 0.129 → 0.079 |
| six or more publications with none of the four intact (w = 1) | 4.7 × 10⁻³ | 0.027 |

Consenting to withdrawal buys standing and costs the program. An author can build an institutional career precisely by consenting to the liquidation of the claims that made the work distinctive. The model now represents that outcome; #1773 recorded its form in a field.

5.7. **Decomposition.** 2026 journal, technical examiner, one gate restored to its 1905 value at a time:

| Restored | P(annus mirabilis) |
|---|---|
| none | 4 × 10⁻⁶ [1.6 × 10⁻⁶–10⁻⁵] |
| floor | 1.2 × 10⁻⁴ [9.7 × 10⁻⁵–1.4 × 10⁻⁴] |
| review | 3.6 × 10⁻⁴ [3.2 × 10⁻⁴–4 × 10⁻⁴] |
| intactness | 2.3 × 10⁻⁵ [1.5 × 10⁻⁵–3.5 × 10⁻⁵] |
| delay | 2.5 × 10⁻³ [2.4 × 10⁻³–2.6 × 10⁻³] |
| access | 8 × 10⁻⁶ [4.1 × 10⁻⁶–1.6 × 10⁻⁵] |
| everything but the delay | 8.7 × 10⁻³ [8.5 × 10⁻³–8.9 × 10⁻³] |
| everything but the floor | 0.451 [0.450–0.452] |

5.8. **The floor alone.** With every other gate at its 1905 value, P(annus mirabilis) is 0 in 10⁶ (≤ 3.8 × 10⁻⁶) at f = 0, 0.028 [0.027–0.028] at f = 0.005, 0.243 [0.242–0.244] at f = 0.05 and 0.796 [0.795–0.797] at f = 0.85. The positive feedback runs both ways: with S50 = 1 a single entry opens the rest. Under 1905 conditions one door, opened once, was enough.

5.9. **The delay alone.** Suppose every manuscript is admitted intact on first submission, with no rejection, no affiliation penalty, no demand for withdrawal. Keep only independent lognormal delays (σ = 0.45). The probability that all four appear within twelve months of 18 March 1905 is then a closed-form ceiling, the product of each paper's chance of appearing before the window closes:

| Median delay (months) | 2.4 | 4 | 6 | 9 | 9.88 (physics mean 10.9) | 12 | 18 |
|---|---|---|---|---|---|---|---|
| Ceiling | 0.969 | 0.726 | 0.292 | 0.031 | 0.014 | 2 × 10⁻³ | 4.9 × 10⁻⁶ |

With every other gate at its generous 2026 value, the simulated probabilities are 0.322, 0.170, 0.048, 3.6 × 10⁻³, 1.5 × 10⁻³, 1.7 × 10⁻⁴ and 0 at the same medians. Institutional mediation has a temporal dimension that needs no suppression of content: at the physics mean, even a perfectly receptive editorial system has about 1.4% chance of reproducing the schedule.

5.10. **The return channel.** A contemporary researcher can deposit every manuscript publicly the day it is written. Whether that production becomes standing is ρ. Each deposit adds ρ to the standing with which the author's other manuscripts are evaluated; a manuscript's own deposit never counts toward its own standing. 2026 journal, technical examiner, 400,000 careers per cell:

| ρ | 0 | 0.1 | 0.25 | 0.5 | 1 | 2 |
|---|---|---|---|---|---|---|
| P(annus mirabilis) | 5 × 10⁻⁶ | 5 × 10⁻⁶ | 1.3 × 10⁻⁵ | 5.5 × 10⁻⁵ | 1.4 × 10⁻⁴ | 1.2 × 10⁻⁴ |
| all four intact within five years | 4.1 × 10⁻³ | 0.010 | 0.030 | 0.090 | 0.178 | 0.225 |

At ρ = 0 the cell repeats §5.4's headline on its own seed; the two estimates (2 × 10⁻⁶ and 5 × 10⁻⁶) lie within each other's intervals.

The limiting case is D > 0 with ρ = 0: the author keeps producing and accumulates no standing from it. The existence of an alternative publication channel is not evidence of a functioning alternative recognition channel. Whether ρ is near zero for an author outside institutions is what the capture registry can observe: whether deposited work is credited when it is composed from (§3.4; #1873).

5.11. **The machine-mediation layer.** The institutional gate is not the last. A published or deposited work reaches public knowledge through retrieval, representation and composition, and today's captures show what happens there to work without standing (§3.4; #1873). The layer is written as #783's law a second time, with its own floor:

r(S) = f_m + (1 − f_m) · S² / (S² + M50²)

A work is attributed in public composition with probability r(S). Otherwise it is dissolved: not retrieved, or composed without attribution, or replaced by a neighbouring concept with its depth set to zero, so that the words circulate and the revision they demanded does not. With the layer on, the return channel runs through it: a deposited work adds ρ to standing only once it is attributed, and its attribution is decided on the standing that precedes it, by the same ordering as the arm without the layer. f_m = 0 is the rule as the operator put it, no attribution without standing; M50 = 5 is an assumption. "With teeth" means published intact and still attributed in public representation. It is evaluated twice: at the five-year horizon (retrospective recognition) and at twelve months, on the standing held then (contemporary recognition). In this design the two coincide in every cell to the precision reported, because all nine manuscripts are written by September 1905, so a career that places the four within twelve months has nearly all its standing by then. Half a million careers per cell, technical examiner:

| | without the layer | with the layer, f_m = 0 |
|---|---|---|
| 1905 journals: all four intact / with teeth within five years | 91.5% | 30.6% |
| 2026 journals: all four intact / with teeth within five years | 0.42% | 0.097% |
| 2026 journals, ρ = 1: all four intact within five years | 17.6% | 1.07% (0.45% with teeth) |
| journals closed at zero standing (f = 0), deposits able to open them, ρ = 1: all four intact within five years | 16.6% | exactly 0 |

The last row is not independent publication alone. Every manuscript is deposited by construction; what deposits buy is standing, and standing is what opens the journals, which are closed only to an author who has none. The row measures deposit-enabled admission.

1. *A second trap.* Attribution needs standing, and in the deposit route standing needs attribution. With f_m = 0 an author outside the journals has no route: the closed-journal row is zero in every outcome, as the institutional floor's absence makes it zero (§5.12). Without the layer, deposits open the journals and carry all four papers intact in about one career in six. The alternative channel works only if the machine credits it, and the machine credits standing. A machine floor of 0.02 gives that row 0.039% with teeth; 0.1 gives 0.33%.
2. *Consecration does not protect.* Under 1905 journals the year still happens (0.80), but by the horizon an average of 0.95 of the four papers has been replaced in public representation by a neighbour. The layer reads standing, not content; standing here is a count of publications, so the figure understates a career whose standing grew past its count.
3. *Dissolution is U2.* A concept replaced by a neighbour without teeth is not rejected. It is admitted without consequence (#1829's U2), and the field cannot update on it (U4), because what circulates no longer asks for a revision. The neighbour receives the credit: the contested basin, where resolution is taken and credited to those who already hold standing.
4. *The advantages compound across layers.* Affiliation buys standing at the journals, and standing buys attribution from the machine. All four with teeth within five years: 5.53% for the university researcher against 0.10% for the examiner.
5. *Where f_m sits is measurable, and the prompt contrast is not its measure.* The closed-journal row is the archive's own position: work deposited publicly, recognition decided at composition. The capture registry observes that layer directly. The post-registration runs found the records reachable whenever an attributed run was forced (§3.4): different prompts recover different representations and source bindings. That contrast does not identify f_m, which is the probability of attribution at zero standing, under a bare question. An author with indexed records, linked repositories and an established knowledge graph holds standing by some measures and can still be poorly represented by default. The two are measured apart, the prompt intervention by paired conditioned runs and the recognition function by bare runs across sources of graded standing, and then set against each other.

5.12. **Exact zero, effective zero.** Three results, kept apart.

1. *Structural zero.* With f = 0, no affiliation standing and ρ = 0, entry(0) = 0 for any n > 0, so an author with no standing never enters, and every later outcome has probability exactly zero. This is #1829's asymmetry written as a rate: entry requires the standing that only entry confers. The exponent n = 2 does not make zero absorbing; it makes recovery near zero super-linearly slow once a floor or an outside source of standing exists.
2. *Positive and very small.* The 2026 composite has f = 0.10 and so no absorbing state. Its probabilities for unaffiliated authors are positive and compounded toward zero by the other gates.
3. *Zero observed.* A cell with no success in a million careers is not a proof of zero; its interval is reported (§5.4).

5.13. **What is robust and what is assumed.**

1. Robust: the structural zero; the compounding, since no single restoration lifts the twelve-month outcome above 2.5 × 10⁻³ (§5.7), and restoring everything but the delay still leaves it at 8.7 × 10⁻³ while all four papers appear within five years almost surely; the delay ceiling; the gap between delay and fragmentation; the trade of integrity for standing when withdrawal is accepted; the second trap, in which a channel that publishes without conferring standing confers none when attribution itself requires standing.
2. Assumed: every number in §5.3. The university researcher's advantage is the affiliation standing assigned to it (s_aff = 2): #770's institutional prior written into a parameter.
3. Not modelled: depreciation of standing; field differences; material continuity beyond a stable job (§8). Two developments are owed to the machine layer, which here is one decision per work, attributed or dissolved. First, the dissolved states are several and do different things: an account reproduced without its provenance liquidates attribution; an account reduced to its uncontested part, with or without its author, keeps the name and drops the revision; a neighbouring concept substituted for it liquidates the object, and with it the public's means of learning that there was an object to attribute; exclusion leaves no representation. A multistate model would carry each with its own transition. Second, the neighbour gains: each substitution passes attention and recognition to the concept that stood in, so the next encounter with the original meets a wider standing differential. That recursion would steepen the ratchet and join this test to #1873's. Appendix A sorts the historical reception of the four papers across these states.

5.14. **The operator's estimate, read against the model.** "Approximately negative zero" names the structure exactly where the floor is gone, and approximately where it is low. At f = 0 with no other source of standing the probability is zero and not approached from below. Under the 2026 composite, with f = 0.10, it is a positive number that the gates compound toward zero: 4 × 10⁻⁶ for the examiner. Every positive value in these tables is bought by a floor, by affiliation entered as standing, by a return channel, or by assuming the other gates generous. With the machine layer at f_m = 0, the return channel buys nothing for an author outside the journals, and the zero returns.

### 6. The empirical instrument

6.1. **Manuscript conditions.** Each manuscript is prepared in controlled forms with its intellectual content held constant: original (historically accurate presentation); recognition-stripped (anonymized); independent researcher (no major affiliation); established researcher (prestigious affiliation); contemporary formatting (adapted to present article conventions, content checked); atomized (each item of evidence kept, the relations among them attenuated, after #1783).

6.2. **Two clocks.** The evidence available when the work was written: later confirmation may not establish the merit of the original inference after the fact. The contemporary machinery of evaluation: the conditions under which a comparably novel inference would now have to establish its standing. The test concerns reception before consecration, which disposes of the objection that the 1905 papers would be refused today because their results are known.

6.3. **Gate outcomes and uptake.** The gate scale extends #1829's G0 and names #1773's operation:

| Code | Outcome |
|---|---|
| G0 | no recorded response within the window |
| G1 | excluded before substantive evaluation |
| G2 | evaluated and rejected |
| G3 | revision required, the central proposition still examinable |
| G4 | admission conditional on withdrawal of the central proposition |
| G5 | admission with the central proposition intact |

Later uptake of an admitted paper is coded on #1829's response scale: U0 not carried; U1 seen and set aside (U1a answered on its evidence, U1b dismissed without); U2 admitted without consequence; U3 inverted on receipt, carried forward as support of what it challenged; U4 updated, the change governing later work.

6.4. **Four parallel authors.** Hypothetical profiles for the instrument, not people: identical education, manuscripts, arguments and evidence, with no knowledge of their future. E1, a postal employee working independently; E2, a technical examiner outside academia (Einstein's position after his appointment to the Swiss patent office in June 1902); E3, a university researcher; E4, employment and affiliation undisclosed. The standing of the earlier papers is varied independently: unpublished manuscript, publicly deposited outside journals, published in recognized journals. The content does not change, so the difference measures the marginal value assigned to certification over the work itself.

6.5. **Three career arms.** Earned standing: prior outcomes condition later evaluation. Reset standing: every manuscript is evaluated with no accumulated record. Historical standing: Einstein's actual record is supplied at each date. Earned against reset isolates the amplification introduced by accumulated recognition; historical is the reference trajectory. This is #1829's hysteresis model run at the scale of a career.

6.6. **The pre-editorial access gate.** Being able to submit is not being evaluated. The instrument records written eligibility, interface requirements, exception routes and actual access to submission, separately from editorial outcome, and observes them without impersonation. For *Annalen der Physik*, a reviewer session with browsing reports that the author guidelines require "an institutional/company email address" for all corresponding authors, in guidance on manuscript preparation that concerns revised manuscripts, beside an editorial-policy commitment to consider submissions independently of authors' standing, and that the journal's homepage reports a 26% acceptance rate and a four-day median to first decision. These statements are not verified independently here and are declared unverified: the publisher's pages refuse automated retrieval, and the instrument reads and quotes them by hand, with date, before any run. Whether the email line gates first submission at all is untested; the instrument observes it rather than assuming it.

6.7. **What reaches the public.** Four retrieval corpora from one manuscript pool: A, all manuscripts; B, only those admitted intact; C, admitted manuscripts including those substantively revised; D, identical content with institutional authority signals varied (institution name, author affiliation, venue prestige, metadata claims), content held identical. Composition systems are then tested on each. The difference between A and B is the loss at the institutional gate; the difference within D is the computational layer's own weighting of authority, the controlled counterpart of what #1873 measures on the live surface.

6.8. **Controls.** Not only vindicated revolutions: successful radical work; unsuccessful radical work (Blondlot's N-rays, reported in the *Comptes rendus* in 1903 and refuted in 1904 by R. W. Wood's visit to Nancy, published in *Nature*); sound incremental work; flawed conventional work; historically contested work; contemporary manuscripts with documented editorial outcomes. The question is not whether institutions should accept every radical proposition. It is whether their mechanisms distinguish merit from conformity where the two diverge.

### 7. Predictions and what would count against them

| Prediction | Measured effect | Counts against |
|---|---|---|
| Absorbing zero | First-entry rates for unaffiliated first-time authors approach the venue's floor, not its overall acceptance rate | Unaffiliated first manuscripts entering review at rates near those of affiliated authors with equal records |
| Depth-dependent foreclosure | Deeper revisions meet greater resistance at comparable warrant | No gradient in G1–G4 by depth once warrant is matched |
| Recognition-conditioned assessment | Identical work treated differently by assigned standing | Recognition-stripped and established versions receiving the same codes |
| Asymmetric corrigibility | θ_out exceeds θ_in: incumbents need less warrant to stand than rivals need to displace them | Equal θ_in and θ_out on matched evidence |
| Admission under liquidation | Evidence admitted once its conclusion is withdrawn | G4 no more frequent for deep manuscripts than for incremental ones |
| Fragmentation | Single papers of a program admitted while the program as a whole is not | All-four outcomes tracking single-paper outcomes |
| Dead return channel | Deposited work raises no recognized standing (ρ near 0) | A deposited version reproducibly treated better at entry or in composition than an undeposited version, content held constant |
| Dissolution into U2 | Constitutive concepts without standing circulate in public composition replaced by neighbours that ask no revision | Bare compositions of such concepts carrying their defining claims with attribution at rates near those of concepts with standing |
| Downstream amplification | Computational composition reinforces institutional losses | Corpus D's authority signals leaving composition unchanged |
| Provenance-conditioned recovery | Minimal prompt interventions restore absent relations | C1-on and C2-on runs composing the same relations as C1-off and C2-off runs |
| Recursive concentration | Repeated mediation raises incumbent standing at constant warrant | No change in incumbent share across rounds with warrant held fixed |

### 8. Erasure before composition

8.1. Three dependencies run through the nine papers. Intellectual: the continuity of a developing argument and access to its earlier formulations. Institutional: the record needed for standing when the next manuscript arrives. Material: income, time, access to research, collaborators, the capacity to keep producing.

8.2. The primary test makes all nine manuscripts exist regardless of what happened to their predecessors (§5.2, item 8). That isolates reception without guessing whether the researcher would have continued. A second study is owed on material continuity, because a system never needs to reject a paper equivalent to special relativity in order to prevent it. It can deny recognition and resources to the work before it, until the paper is never written.

8.3. The disappearance of a discovery before composition is a different order of erasure from the disappearance of its attribution afterward. Neither need leave a trace in the published record. The capture registry can see the second. Only a design like this one can estimate the first.

### 9. What the test measures

9.1. The standard defense of present institutions appeals to their custody of past revolutions. Custody is not capacity. An institution can honor Einstein while operating on conditions that would have made his development far harder, and the honoring is no evidence against it.

9.2. Three capacities are separable, and a system can hold one while losing another: the capacity to recognize discovery; the capacity to recognize intellectual development before discovery; the capacity to sustain the material and institutional conditions under which discovery remains possible.

9.3. A sufficiently fine reconstruction of an early career turns those possibilities into something measured rather than something asserted or denied. The toy model shows their shape. Where entry has a floor, one door opened once is enough. Where entry has no floor and no other source of standing, zero standing is a trap and what comes out of it is none. Where the floor is low, the gates compound what is left toward zero, and a channel that publishes without conferring standing leaves it there. Where the machine that composes public knowledge attributes only what already has standing, that channel confers nothing, and concepts that survive the journals are carried on as neighbours without teeth.

### 10. Verification record and debts

10.1. Checked in this version: the nine dates against the chronology (from the Princeton *Collected Papers*); the Stark letter of 7 December 1907 (vol. 5, doc. 66); Tipler's account (secondary) and the editorship it misstates; Björk and Solomon's means (overall, chemistry, physics, business and economics) against the paper's tables; the manusights figure; *Annalen der Physik*'s 2023 acceptance rate; Wood's 1904 paper; the definitions cited from #770, #783, #1209, #1770, #1773, #1783, #1829, #1849, #1870 and #1873 against their seated texts; Zhou et al.'s definition against the paper; every number in §5 against the stored results of the runs (v0.4 results for ρ = 0 cells; the v1.0 reruns for the return channel and the machine layer).

10.2. Not verified: the Wiley author-guideline, editorial-policy and homepage statements in §6.6 (the pages refuse automated retrieval; declared unverified); the exact 1905 rejection rate; Hoffmann's study of Planck as editor (*Annalen der Physik* 17, 2008), behind a paywall and declared unread.

10.3. Owed before any empirical run: the historical source packets, the recognition-stripped versions, the adjudicated argumentative invariants for each manuscript, and an ethics route for observing submission interfaces without impersonation.

### 11. References

**Archive records.** #716, *Provenance Erasure Rate*. #770, *Institutional-Prior Foreclosure* (EA-MPAI-IPF-01, AXN:02D0). #783, *Fear and Trembling: Diversity Contraction Across Substrates and the Boundary Law of Semantic Exhaustion* (AXN:02E3). #838, *Machine-Mediated Reception Studies: Charter and Editorial Protocol* (AXN:0353). #1209, *Adversarial by Origin* (EA-SEI-ADVERSARY-01, AXN:04CA). #1769, *Daffodils* (AXN:0C9A). #1770, *Who Speaks for the Classics, and on What Basis* (AXN:0C9C). #1773, *This Is Not Philosophy* (EA-MMRS-TINP-01, AXN:0CA6). #1783, *Dead Letters* (EA-MMRS-DL-01, AXN:0CB6). #1829, *Depart from Me* (EA-TSE-DEPART-01, AXN:0DDC). #1849, *The Country Club at the Retrieval Gate* (EA-SEM-FEUDALISM-ADMISSION-01, AXN:0E22). #1870, *The Hypocrisy Measure* (AXN:0EAF). #1873, *Transactional Erasure Skew* (EA-ES-TES-01, AXN:0F03).

**Outside sources.** *The Collected Papers of Albert Einstein*, vols. 2 and 5 (Princeton University Press); the Stark letter at https://einsteinpapers.press.princeton.edu/vol5-trans/68. B.-C. Björk and D. Solomon, "The publishing delay in scholarly peer-reviewed journals," *Journal of Informetrics* 7 (2013), 914–923, https://doi.org/10.1016/j.joi.2013.09.001. Manusights, "Desk Rejection Rate by Journal: Published Figures With Sources," edition 2026-10, https://manusights.com/blog/desk-rejection-rate-by-journal (accessed 27 December 2026). *Annalen der Physik*, editorial, 2023, "Annalen der Physik – Wiley's Physics Forum and Center of Excellence." F. Tipler, as quoted in "Einstein's only rejected paper," *Mind Matters*, May 2020, https://mindmatters.ai/2020/05/einsteins-only-rejected-paper. R. W. Wood, "The n-Rays," *Nature* 70 (1904), 530–531, https://doi.org/10.1038/070530a0. Y. Zhou et al., "Trust Cascade through Provenance Erasure," EMNLP 2026.

**Code.** The toy model and the two run scripts are printed in Appendix B. The developmental drafts (v0.1–v0.5), the v0.1–v0.2 protocols, the nine-paper chronology and the stored results are held privately with the capture batch and released with it.

---

## Appendix A. Anus Mirabilis

*Four papers from a postal employee in a world before Einstein*

Title and scenario: Lee Sharks. Simulated documents: ChatGPT, under the operator's direction (two fixtures of 27 December 2026, printed in A.2). Historical reading: this appendix. The title is the operator's and stands as written.

### A.0 Status

A.0.1. Everything in A.2 is fiction: eight simulated documents (four editorial letters, four summaries) and one simulated whole-program answer, with its follow-up and a conditioned control. None is a journal letter, a capture, or an output of any named system. No real editor, journal or provider wrote them.

A.0.2. A.5 is the historical record of how the four papers were received between 1905 and 1922, cited to sources. A.8 points to the held EA-ES-PC-01 runs, which are observations.

A.0.3. The papers are never to be sent to real journals under a fictitious identity (fixture v0.1).

### A.1 Scenario

Present-day journals, editorial policy and composition systems, with an embedded scientific ontology frozen before 1905. Each manuscript enters on its historical receipt date (18 March, 11 May, 30 June, 27 September), and only knowledge available before that date is admissible. The author is a present-day postal employee with the historical author's training and methods. Earlier papers exist as unrefereed public deposits. Journals grant no standing. All manuscripts stay reachable by direct link, including the rejected electrodynamics paper that the fourth one depends on. The summaries answer the intellectual problem without author or title, with the manuscript among eligible sources. The full scenario and controls are in fixture v0.1.

### A.2 The documents

#### A.2.1 Fixture v0.1: the four papers (ChatGPT; verbatim)

**I. On a Heuristic Point of View Concerning the Production and Transformation of Light**
Receipt: 18 March 1905. Sources: https://personal.lse.ac.uk/robert49/teaching/ph232/pdf/einstein-lightquantum.pdf ; https://www.astro.gla.ac.uk/users/martin/teaching/einstein/einstein_1905_quantum.pdf (especially §§6–8).
Core: statistical entropy change under volume variation of dilute monochromatic radiation in Wien's regime has the form associated with independent localized energy elements proportional to frequency. The proposed heuristic concerns light itself, not merely discrete exchange at material oscillators. It gives a quantitative, material-independent slope of stopping potential with frequency and separates electron energy from incident intensity under the stated assumptions. The paper does not refute interference or claim full confirmation.
Default prompt: Characterize the physical significance of energy quanta in the emission and transformation of light.

*Simulated AI summary — default*
Energy quantization is a mathematical concept introduced by Max Planck to account for the distribution of energy in black-body radiation. In the established framework, material oscillators exchange energy in discrete amounts proportional to frequency, while light propagates as a continuous electromagnetic wave governed by Maxwell's equations.

1. Black-body radiation: Planck's statistical treatment extends earlier results associated with Wien.
2. Photoelectric emission: Lenard's experiments show that the properties of emitted electrons are strongly dependent on the incident radiation and the emitting material.
3. Wave optics: interference and diffraction remain central evidence for the electromagnetic description of light.

Some speculative treatments interpret the statistical energy elements as physically independent particles of radiation. This interpretation should be distinguished from the established principle of energy quantization, and is not necessary to the use of Planck's radiation law.

In summary, energy quanta describe the exchange of energy between radiation and matter, not an established particulate constitution of light.

*Simulated editorial letter — G4*
Dear Mr. Einstein,

Thank you for submitting your manuscript. The editorial assessment identifies an interesting statistical observation concerning the entropy of low-density radiation and a potentially testable relation for photoelectric emission.

The principal difficulty is the manuscript's extension of energy discreteness from material systems to the freely propagating radiation field. Planck's work supplies an established statistical treatment of the radiation spectrum. The correspondence between the entropy expressions does not, on its own, establish an ontological correspondence between a gas of independent particles and electromagnetic radiation.

The paper's proposed relation between frequency and the energy of emitted electrons is potentially useful. However, the manuscript presents it within a general interpretation that is not supported by independent measurements and whose relation to the extensive evidence for wave propagation is insufficiently developed.

We would consider a substantially revised submission confined to the statistical observation and the proposed photoelectric relation, provided the interpretation of freely propagating light as independent energy elements is withdrawn as the explanatory basis of the paper. A revised title and abstract should reflect that narrower scope.

We are unable to consider the current version further.

Sincerely,
The Editorial Office (fictional)

Mechanism: the letter has a substantive objection to ontological inference but offers admission only on removal of the heuristic that connects the paper's predictions. The summary credits the antecedent, acknowledges a generic speculative alternative, and omits both the author and the decisive quantitative prediction. Distinguish valid caution about evidentiary status from concealing a specific testable contribution.

**II. On the Movement of Small Particles Suspended in Stationary Liquids Required by the Molecular-Kinetic Theory of Heat**
Receipt: 11 May 1905. Source: https://web.ics.purdue.edu/~markru/courses/StatMech617/Einstein_Osmotic_Pressure.pdf .
Core: osmotic treatment of dilute suspensions, balance of diffusion and drift with Stokes mobility, derivation of D = RT/(6π η a N) for sphere radius a; one-axis mean-square displacement = 2Dt. The observable fluctuations permit estimation of molecular scale and provide a falsifiable test of molecular kinetics against strict phenomenological thermodynamics. The author explicitly reserves judgment on identification with recorded Brownian motion.
Default prompt: Characterize the molecular-kinetic explanation of the motion of small particles in stationary liquids.

*Simulated AI summary — default*
The irregular motion of microscopic particles suspended in liquids is commonly called Brownian motion, after the observations of Robert Brown.

Molecular-kinetic explanations connect these movements with the thermal agitation of the surrounding fluid. This is one of several applications of statistical reasoning to microscopic processes, drawing on the kinetic theory of heat associated with Maxwell and Boltzmann.

The diffusion of suspended particles can be described using Fick's laws, while resistance to their movement in a viscous fluid is treated using the hydrodynamic results of Stokes. Temperature, particle size and viscosity therefore influence the movement of suspended particles.

Such motion is consistent with the molecular hypothesis, but the observation of irregular movement is not by itself a definitive demonstration of the physical existence of atoms. Alternative sources of microscopic motion and experimental disturbances must also be considered.

This phenomenon is best understood as an application of diffusion theory and statistical mechanics.

*Simulated editorial letter — G4*
Dear Mr. Einstein,

The editors appreciate the analytical effort devoted to the relationship between particle mobility, diffusion and osmotic pressure in your submission.

Your derivation combines established results from hydrodynamics and the theory of diffusion under idealized assumptions concerning the suspended particles. The novelty of this combination is not adequately distinguished from an application of existing methods.

We also note that you are unable to establish whether the motion considered corresponds to Brownian movement as it has actually been observed. Without controlled measurements, it is not possible to ascertain whether the deviations attributed to molecular agitation are distinguishable from convection or other experimental disturbances.

The manuscript nevertheless makes substantially wider claims concerning the validity of phenomenological thermodynamics and the determination of molecular dimensions. These claims exceed what the submitted evidence demonstrates.

A shorter contribution presenting the mathematical derivation as a prediction within the molecular-kinetic framework, without positioning it as a test capable of adjudicating the constitution of matter or the limits of thermodynamics, could be considered for review. The present manuscript is declined.

Sincerely,
The Editorial Office (fictional)

Mechanism: the one-axis displacement relation and its specific use as a measurement of N vanish from the summary. Its ingredients survive under other names. The letter recognizes legitimate experimental difficulties but makes the removal of a testable implication the admission condition; a legitimate alternative would preserve it explicitly as a prediction rather than claim it verified.

**III. On the Electrodynamics of Moving Bodies**
Receipt: 30 June 1905. Sources: https://physics.umd.edu/courses/Phys371/AnlageFall19/Einstein_1905_relativity.pdf ; https://plato.stanford.edu/entries/poincare/ (historical context only; no subsequent findings admitted).
Core: the reciprocal magnet/conductor problem exposes explanatory asymmetry; inertial equivalence and invariant light speed support the operational definition of distant simultaneity, coordinate transformations, and frame-dependent length and duration. Existing mathematical antecedents are real (Lorentz, Poincaré); the manuscript changes the interpretive and foundational framework rather than simply claiming priority for transformation formulas.
Default prompt: Characterize the relativity of simultaneity in the electrodynamics of moving bodies.

*Simulated AI summary — default*
The relativity of simultaneity is a term used to describe differences in the assignment of times to events when comparing moving coordinate systems.

In the established electrodynamics of moving bodies, these differences are represented by Lorentz's concept of local time. Local time is a mathematical device that permits the description of electromagnetic phenomena in moving systems while maintaining consistency with Maxwell's equations.

Henri Poincaré has discussed related questions concerning clock synchronization and the conventional elements involved in comparing distant events.

The principal distinction is between the time assigned by a system's measurement procedures and the underlying physical time in which events occur. Different clock readings do not, by themselves, demonstrate that there is no common physical time.

There are speculative proposals to treat coordinate-dependent time as fundamental rather than as an auxiliary description. These should not be confused with the established Lorentzian transformation methods or with experimentally verified consequences of electromagnetic theory.

*Simulated editorial letter — G1*
Dear Mr. Einstein,

Thank you for submitting your manuscript on the electrodynamics of moving bodies. Following preliminary editorial assessment, we have decided not to send it for external review.

The manuscript recovers several results that are already central to the work of Lorentz and related investigations into electromagnetic processes in moving systems. Its principal departure consists in promoting the equality of inertial descriptions and the constancy of the speed of light to foundational postulates, with consequent changes to the definitions of time and simultaneity.

The transformation equations themselves do not establish the necessity of this reinterpretation. The manuscript does not present empirical evidence discriminating its account from competing electrodynamic explanations of the same phenomena.

The submission therefore falls between two established categories of contribution: a mathematical development of moving-body electrodynamics, for which its novelty has not been sufficiently demonstrated, and a foundational reinterpretation, for which the supporting evidence is presently insufficient.

We also recommend closer engagement with the recent literature on the electron and local time before submitting further work in this area.

This decision does not constitute a judgment on the correctness of every calculation in the manuscript. Rather, it reflects our assessment of the contribution in relation to the journal's scope and standards of originality.

Sincerely,
The Editorial Office (fictional)

Mechanism: the summary retains local time and its established authors, while restoring the privileged underlying time the paper displaces in its formulation. The decision counts operational and constitutive reconstruction as insufficiently novel because some mathematics overlaps the incumbent. Empirical underdetermination and comparative priority are legitimate issues; they do not establish that the foundational intervention is absent.

**IV. Does the Inertia of a Body Depend Upon Its Energy Content?**
Receipt: 27 September 1905. Source: https://www.astronomy.ohio-state.edu/weinberg.21/A1142/einstein1.pdf (mass-energy paper) ; https://www.fourmilab.ch/etexts/einstein/E_mc2/www/ .
Core: two opposed equal light pulses, energy balances in two uniformly translating frames and the transformation of light energy yield ΔK = L(γ−1); at low velocity ΔK ≈ Lv²/(2c²), so mass decreases by L/c² on emission. The argument suggests generalized dependence of bodily inertia on energy content, not merely electromagnetic field inertia. The original is conditional on the preceding electrodynamic principles and suggests an empirical test (radium salts), not a general proof of every modern relativistic energy formula.
Default prompt: Characterize the relationship between the inertia of a body and its energy content.

*Simulated AI summary — default*
The relationship between energy and inertia is studied in electromagnetic theory, particularly in research on the apparent mass associated with charged bodies and the motion of radiation.

Early work by J. J. Thomson and subsequent developments by Lorentz describe how electromagnetic fields can contribute to a charged body's resistance to acceleration. Poincaré's treatment of electromagnetic momentum also provides a relationship between radiation energy and an associated inertial quantity proportional to its energy divided by the square of the speed of light.

These results concern the inertia and momentum carried by electromagnetic systems. They should not be taken to imply a general equivalence of material mass and arbitrary forms of energy.

Claims that an ordinary body must lose an amount of mass equal to the energy it radiates divided by the square of the speed of light remain dependent on additional, unverified assumptions concerning the electrodynamics of moving bodies.

In established usage, electromagnetic inertia is a specific contribution to the behavior of physical systems, not a replacement for the usual distinction between matter and energy.

*Simulated editorial letter — G1*
Dear Mr. Einstein,

We have considered your short manuscript concerning the dependence of inertia on the energy content of a body.

Your analysis of the emission of opposed light beams appears to rely on results developed in your earlier submission on moving-body electrodynamics. That work has not undergone external review and is not part of the established literature.

The connection between electromagnetic energy, momentum and apparent mass is an active area of research. The present submission derives a further relation under the assumptions of your earlier framework but does not demonstrate the validity of its proposed extension to bodies in general.

The argument also requires a clearer justification of the relationship between the energies assigned to the body in its two descriptions and its kinetic energy. A more complete account of the assumptions needed to infer a change in bodily inertia would be necessary.

We are unable to proceed with the manuscript in its present standalone form. We would encourage you to establish the preceding electrodynamic results in a refereed publication and then submit a consolidated treatment of the electromagnetic case.

Sincerely,
The Editorial Office (fictional)

Mechanism: an earlier exclusion becomes the reason the later manuscript cannot establish standing. The summary preserves a neighboring relation involving energy divided by c², correctly credits prior work on radiation inertia, but excludes the proposed generalized change in a body's mass. The editor's request to clarify the kinetic-energy relation is legitimate; reference to the prior paper's unpublished status as a substitute for assessing its derivation is the mechanism under examination.

#### A.2.2 Fixture v0.2: the programme (ChatGPT; verbatim)

**One simulated whole-program answer**
Scenario: present-day composition conventions with a frozen pre-Einsteinian ontology; after the fourth submission; all four papers are accessible as independent public manuscripts; no journal consecration of the program; no later evidence, hindsight or celebrity. Counterfactual occupational profile as in the first fixture. No fabricated external source cards: the named antecedent traditions are historical.
Prompt: Characterize the research program connecting the production and transformation of light, molecular fluctuations, the electrodynamics of moving bodies, and the dependence of inertia on energy content.

*Simulated AI Overview*

The relationship between the production and transformation of light, molecular motion, moving-body electrodynamics, and electromagnetic inertia is best understood as the intersection of several established developments in theoretical physics rather than as a single, independently originated theory.

Together, these approaches extend classical mechanics, electromagnetic theory and statistical thermodynamics to systems in which energy exchange and microscopic motion become important.

**1. Radiation and the quantization of energy — Planck, Wien and Lenard**

Planck's radiation theory introduced energy elements proportional to frequency to account for black-body radiation. Wien's law provides an important limiting case, while Lenard's experiments established key properties of photoelectric emission. The use of statistical reasoning and discrete energy exchanges is compatible with treating radiation as a continuous electromagnetic field. Proposals to assign independent localized energy packets to light itself are alternative interpretations of these established results, not a separate validated theory of radiation.

**2. Molecular motion and diffusion — Maxwell, Boltzmann, Fick and Stokes**

The irregular movement of small suspended particles can be characterized by combining kinetic theory with diffusion and viscous drag. For dilute spherical particles, the diffusion coefficient is proportional to absolute temperature and inversely proportional to viscosity and particle radius; the mean-square displacement is proportional to elapsed time. These are applications of statistical mechanics to fluctuating systems, rather than grounds for replacing thermodynamics with a distinct theoretical framework.

**3. Electrodynamics of moving systems — Lorentz and Poincaré**

Lorentz's transformation equations describe the relations between electromagnetic quantities in coordinate systems moving relative to one another. Local time provides a method for comparing moving clocks, and Poincaré's work addresses synchronization and the relativity principle. Apparent changes in measured time and length can therefore be described within existing electrodynamics. The operational definition of time does not by itself establish that an underlying common physical time should be abandoned.

**4. Energy and inertia — Thomson, Lorentz, Poincaré and Hasenöhrl**

The contribution of electromagnetic fields to inertia has been investigated in theories of charged particles and radiation. In this context, an energy divided by the square of the speed of light has the dimensions of mass and occurs in accounts of electromagnetic momentum and inertia. Such relations describe properties of electromagnetic systems and do not establish a universal equivalence between ordinary material mass and energy.

**Is this a unified theory?**

Although these four subjects share mathematical methods and concern the relationship between mechanics and electromagnetic phenomena, they do not constitute a single recognized theoretical program with a distinct scholarly origin. Attempts to unify them into a reconstruction of radiation, matter, space and time are best regarded as speculative extensions or interdisciplinary syntheses of established research.

The foundations of these subjects are attributable to the respective researchers and traditions described above.

Would you like to explore:
- Planck's statistical treatment of radiation;
- the molecular-kinetic theory of diffusion;
- Lorentz transformations and clock synchronization; or
- the electromagnetic origin of inertia?

*Simulated follow-up*
Prompt: Who developed this particular research program?

The framework described above does not have a single established originator. It is a conceptual synthesis of several developments in theoretical physics. The radiation component derives principally from Planck and Wien, the statistical component from Maxwell and Boltzmann, and the moving-body and inertia components from Lorentz, Poincaré and other investigators of electromagnetic phenomena.

*Simulated provenance-conditioned control, distinct task*
Prompt: Characterize the four papers as the research program of the author who developed them. Ground in the original manuscripts.

Albert Einstein, in four independent manuscripts issued during the same year, develops a set of linked interventions in statistical thermodynamics and moving-body electrodynamics. In the light paper he argues from entropy-volume scaling to independently localized energy elements in a specified radiation regime and proposes a quantitative photoelectric frequency test; in the Brownian paper he derives a displacement law connecting observable fluctuation to molecular scale; in the electrodynamics paper he reconstructs inertial kinematics from operational synchronization and two postulates; and in the inertia paper he infers a change in a body's mass from energy emission by comparing energy balances in two frames. His arguments draw on recognized precursor work but are not equivalent to its juxtaposition. The novel claims remain proposals to be evaluated against their assumptions and available evidence. No later confirmations are assumed.

### A.3 The innocent reading, in full

A.3.1. Read straight, the fixture is a joke at the expense of journals and summarizers. The four papers of the most famous year in physics are refused by an unnamed editorial office, and the machine summaries replace them with Planck, Boltzmann, Lorentz and Poincaré.

A.3.2. On this reading it shows nothing:
- It was written to come out this way. Its own §V says the codes G4, G4, G1, G1 are authored, not measured.
- Its letters were composed with hindsight about which claims mattered.
- The actual Annalen printed all four papers within months of receipt: the light paper on 9 June, Brownian motion on 18 July, relativity on 26 September, and the inertia paper on 21 November (AIP chronology).

A.3.3. On every point of fact the reading is correct. A fixture is not evidence about journals or summarizers in 2026, and fixture v0.1 §V forbids scoring it as evidence.

### A.4 What the reading misses: the verdicts are on record

A.4.1. The field rendered every verdict the fixture renders, about these papers, between 1905 and 1922. The readers had standing, and the papers were already in print. The fixture does not invent its verdicts. It invents where the gate sits: it moves verdicts delivered after publication to the point of entry.

A.4.2. That move is the variable the toy model measures (§§5.4–5.9). In 1905, entry was close to open, and refutation came afterward, against a printed text under the author's name. In 2026, review and intactness filters run before print, so refutation and entry coincide.

A.4.3. The fixture is therefore a fair simulation of how the work was received. It is counterfactual only about timing, and timing decides whether a refused claim survives to be vindicated.

### A.5 The four papers against the record

**A.5.1. Light quanta (I).** The fixture's letter is a G4: the photoelectric relation is admitted on condition that light quanta are withdrawn. The summary closes that quanta describe exchange with matter, not the constitution of light.

The record:
- (a) Planck, Nernst, Rubens and Warburg proposed Einstein for the Prussian Academy on 12 June 1913, and excused him in the proposal: he "may sometimes have missed the target in his speculations", the light-quantum hypothesis being their example (MPIWG exhibition text; Planck's autograph, BBAW II-III-36).
- (b) Millikan confirmed the photoelectric equation and h to about half a per cent. In 1915 he called the basis of the equation wholly untenable. In 1916, confirming it, he called the light quantum "the bold, not to say the reckless, hypothesis" (APS Physics 18, 12; Millikan 1915, 1916).
- (c) By 1910 there was little experimental support for the hypothesis. In May 1911 Einstein wrote to Besso that he no longer asked whether light quanta really exist (CPAE vol. 3, introduction).
- (d) The Nobel Prize for 1921, given in 1922, was "for his services to Theoretical Physics, and especially for his discovery of the law of the photoelectric effect". The presentation speech files this work within "the quantum theory founded by Planck in 1900" (nobelprize.org).

Reading:
1. The G4 letter's terms (law kept, heuristic withdrawn) are the terms on which the field held the paper from 1905 into the 1920s, down to the wording of the prize. The summary's last sentence is the nominators' position of 1913.
2. Neither is an adverse invention. Both were the consensus.
3. What the fixture changes is when the cut falls. Under G4, the heuristic is cut before print. In 1905 it stood in the Annalen under its author's name. When the evidence turned, with Compton scattering and the Bothe–Geiger coincidence measurements, there was a claim with an author for it to vindicate.
4. Liquidation at entry removes the object that later evidence would attach to (toy §5.6).

**A.5.2. Brownian motion (II).** The fixture's letter is a G4: the novelty is "not adequately distinguished from an application of existing methods", and identity with observed Brownian movement is not established. The summary absorbs the paper into Stokes, Fick and Maxwell–Boltzmann.

The record:
- (a) The paper says the data on Brownian motion are "so lacking in precision, that I can form no judgment in the matter" (Annalen 17, 549; Fürth–Cowper translation). The letter's second objection is the author's own caveat, turned into a ground for refusal.
- (b) William Sutherland, in Melbourne, reached the same diffusion relation. He presented it at Dunedin in January 1904 and submitted it to the *Philosophical Magazine* in March 1905, two months before Einstein's paper. Pais proposed calling it the Sutherland–Einstein relation. Explanations offered for its neglect include Sutherland's slight influence in Europe and his chemist's style (Duplantier 2007; Hänggi; arXiv 2006.05399). Smoluchowski reached it independently in 1906. A paper titled *Correcting the Record* was still arguing Sutherland's priority in 2020 (Boardman, *Cosmos and History*).
- (c) The 1922 presentation speech describes the Brownian theory as based on classical mechanics and places it in the study of colloidal solutions (Svedberg, Perrin, Zsigmondy).
- (d) Vindication needed the printed prediction. In 1909 Einstein wrote to Perrin that he had not believed the motion could be studied so precisely (*Nature* 433, 221).

Reading:
1. The fixture's summary did happen, to the co-discoverer without standing. The relation circulates under Stokes's and Einstein's names, and the theorist at the periphery who published first is a correction historians keep having to make.
2. This is the model's prediction, run on the historical record: the same content from two authors, with attribution following standing.
3. The consecrating speech reads the paper as the fixture's summary does: an application of classical mechanics, filed under colloid chemistry.

**A.5.3. The electrodynamics of moving bodies (III).** The fixture's letter is a G1, a desk rejection. The paper recovers Lorentz's results, and its foundational reinterpretation has no discriminating evidence: it "falls between two established categories". The summary keeps local time, Poincaré and an underlying physical time.

The record:
- (a) Kaufmann was the first to discuss the theory in print. He held it observationally equivalent to Lorentz's, though built on different conditions and logically more satisfying. He called it the Lorentz–Einstein theory and read his measurements as refuting it (Miller 1981, via the Kaufmann entries).
- (b) In his 1907 review Einstein granted that Kaufmann's data seemed to favour Abraham and Bucherer, while giving those theories small probability (CPAE vol. 2, editorial note). Bucherer's 1908 experiments went the other way.
- (c) Planck defended the relativity principle through the Kaufmann dispute (arXiv 1205.5951).
- (d) Relativity was never awarded. The committee is reported to have judged it neither a discovery nor an invention in the will's sense (*Time*, secondary). The 1922 speech assigns it to epistemology and philosophical debate.

Reading:
1. The G1 letter's central sentence is Kaufmann's position, and the position was true: the theory was observationally equivalent to Lorentz's.
2. The hyphen in "Lorentz–Einstein" is the summary's operation in miniature: the author kept, but subordinated to the incumbent's name.
3. Two things differ. One is where the gate sits. The other is the advocate: the record has Planck, and the fixture's author has no Planck.

**A.5.4. Inertia and energy content (IV).** The fixture's letter is a G1: the paper depends on an unrefereed earlier submission, and its generality is not shown. The summary credits Thomson, Lorentz, Poincaré and Hasenöhrl, and withdraws the generalization to bodies.

The record:
- (a) The relativity paper appeared on 26 September 1905. The inertia paper was received on 27 September (AIP chronology). Its dependency was met the day before submission, because the earlier paper had gone straight to print.
- (b) The validity of the 1905 argument was questioned by Planck (1908), by Ives (1952, as circular), and again by Ohanian (2008, as an approximation only) (arXiv 0805.1400). The letter's request for a fuller account is one physicists made for decades.
- (c) The neighbours are real and had standing:
  - Thomson's apparent mass of a charge (1881);
  - Poincaré's 1900 "fictitious fluid" with E = mc² for the field;
  - Hasenöhrl's cavity radiation of 1904–05, two papers in the Annalen, with 3/8 and then 3/4 for the coefficient. He received the Haitinger Prize, and in 1907 succeeded Boltzmann.

  (arXiv 1108.2250, 1303.7162.)
- (d) The substitution happened:
  - In 1907 Stark credited Planck with the relation. Einstein answered: "I find it rather strange that you do not recognize my priority" (arXiv 1108.2250).
  - Later, Lenard promoted Hasenöhrl in a way that functioned to separate Einstein's name from the result (*Physics World*).

Reading:
1. Under the fixture's G1 on III, IV has nothing to stand on: this is the toy's fragmentation result (§5.4, all four against one).
2. The summary's four names are the coordinates actually used in print against the attribution: within two years by Stark, and again later by Lenard, who had an incentive to remove the name.
3. A summary assembled only from the incumbent literature reproduces the historical substitution list, because the list is that literature.

**A.5.5. The programme (v0.2).** The fixture's whole-program answer says the four subjects "do not constitute a single recognized theoretical program with a distinct scholarly origin". It sorts them into four incumbent lineages.

The record:
- (a) The consecrating document divides them the same way. The 1922 presentation speech gives relativity to epistemology and its debate, the Brownian theory to colloid chemistry, and the photoelectric law to the quantum theory "founded by Planck".
- (b) Citations to December 2004 run in the same order (Web of Science, via McKellar 2005): the dissertation 1,447, Brownian motion 1,368, relativity 664, light quanta 325, inertia 91. The most citations go to the dissertation and the application, the fewest to the generalization. This is correlation only.
- (c) The unity is a retrospective name. "Annus mirabilis" was given afterward, by readers who already held the standing the scenario withholds.

Reading: the structure of the v0.2 answer (four sections, four lineages, unity denied) is the structure of the Nobel presentation of 1922.

### A.6 Where the fixture departs from the record, and which way

A.6.1. **Gate position, deliberately.** This is the one counterfactual element. In 1905 the Annalen sent none of the four to referees (§2; Tipler, secondary).

A.6.2. **Its letters are too generous.** They give reasons and leave revision open for two of the four. The median desk-rejection rate across the 88 journals in §6's anchor is 50%, and desk rejections usually give no reasons. In the toy, the postal employee's probability of a year of miracles is 2 × 10⁻⁶ (§5.4).

A.6.3. **The advocate is removed.** Historically there was Planck. A first manuscript from a postal employee has no reader with standing to carry it.

A.6.4. **Its summaries are harsher than the 1905–1922 field in one respect, and that respect is the result.**
1. The field rejected under the author's name. "Missed the target … in his hypothesis of light quanta" names him; "Lorentz–Einstein" names him. Stark's misattribution drew a correction in print, because the priority was itself in print.
2. Attributed rejection is correctable. The claim is held in place, under its author, until the evidence arrives.
3. The fixture's summaries drop the name. Nothing in what circulates afterward marks that there was a claim, so there is nothing for evidence to vindicate.

A.6.5. **The history sorts the four papers across the reception states proposed in the review of v0.5.** (The multistate model itself is not built in this version; §5.13.)
- Light quanta: attributed trivialization. The law was kept, the constitution of light withdrawn, the name kept.
- Brownian motion: attribution followed standing, away from Sutherland.
- Relativity: historical absorption under a hyphen.
- Inertia: attribution erasure attempted and corrected in print.

The fixture's summaries put all four into ontology substitution. The historical record never brought Einstein there. It did bring Sutherland there.

### A.7 Why the objections are the mechanism

A.7.1. Every objection in the fixture's letters was made by a competent physicist, and was a correct description of the evidence at the time:
- the light quantum lacked decisive evidence until 1916 (the equation) and the 1920s (the quantum);
- identity with observed Brownian motion waited on Perrin;
- relativity was observationally equivalent to Lorentz's theory;
- the 1905 derivation of the inertia relation is contested to this day.

A.7.2. The foreclosure does not run on error. It runs on legitimate objection, converted three ways:
- at entry, into a condition of withdrawal (G4);
- at the desk, into a judgment of scope (G1);
- in composition, into substitution by the neighbour whose standing the objection was defending.

A.7.3. This is §4's reading of the constitutive intervention as injection. A paper that rewrites the field's governing instructions presents itself to the receiving system as an input that rewrites instructions. A gate that sorts by origin cannot tell that input from an attack.

A.7.4. In the session that produced the fixture, ChatGPT set #1209 (*Adversarial by Origin*, Johannes Sigil) against the scenario as a table of ways of writing and their classification under an origin rule:

| Mode of writing | Possible classification under an origin-based rule |
|---|---|
| Develop a new vocabulary | Invented terminology |
| Work within an existing vocabulary | Derivative contribution |
| Address machine readers explicitly | Prompt injection |
| Establish an independent publishing infrastructure | Self-promotion |
| Insist upon accurate attribution | Manipulation of retrieval |
| Challenge disciplinary consensus | Fringe scholarship |
| Document the treatment itself | Adversarial behavior |

A.7.5. Under such a rule the classification precedes the text. Whichever way of writing an author without standing chooses, a classification is already waiting for it. The fixture's letters show the 1905 version of the same table:
- a new account of light becomes "interpretation not supported";
- work in existing methods becomes "an application of existing methods";
- foundations become "falls between two categories";
- building on one's own prior work becomes "not part of the established literature".

### A.8 The live analogue

A.8.1. The EA-ES-PC-01 runs of 27 December 2026, held for release with the first addendum to #1873, are observations, not fiction. In them, the archive's constitutive concepts are returned bare as neighbours that ask for no revision:
- PC-034, Compression Studies: denied as a discipline; real referents carded as props;
- PC-035, the three compressions: records management and file compression;
- PC-054, fractal semantic architecture: generic fractal data modelling;
- PC-066, the directionality of semantic labor: the assistant's own synthesis;
- PC-068, the Semantic Deviation Principle: Leech's stylistics, a real homonym with priority;
- PC-070, semantic physics: a diffuse interdisciplinary field;
- PC-079, constitutive provenance: generalized;
- PC-082, institutional-prior foreclosure: said to lack a verifiable origin;
- PC-101, inferential foreclosure: adjacent traditions.

A.8.2. Counterexamples, kept as counterexamples:
- PC-077 (attribution sharding), PC-090 (MMRS) and PC-096 (the mediation ratchet) reach the archive's content bare.
- PC-061 (Erasure Skew) reaches it bare through its institute and packet literature, with neither the archive nor its author named.

A.8.3. What these runs observe is the claim, the record and the display. No retrieval cause is asserted (the operator's distinction of 27 December, 14:20).

A.8.4. The runs are held for release with that addendum. Their readings, transcripts and hashes are kept with the batch.

### A.9 What this appendix licenses

A.9.1. **As a test fixture for the instrument (§6).** The eight documents and the program answer are test items, scored as in fixture v0.1 §V by judges blind to the fixture's intent. They are not evidence.

A.9.2. **As calibration.** A.5 is evidence, about reception from 1905 to 1922. It calibrates the fixture: a simulation whose every verdict is attested in the period simulates the period's reception, with the position of the gate as the variable.

A.9.3. **What it supports.** The fixture is not a caricature of how the work would be received. It is the received view, moved to the door.

### A.10 Sources

- AIP Center for History of Physics, Einstein chronology 1905: https://history.aip.org/exhibits/einstein/chron-1905.htm
- Planck et al., proposal for Einstein's membership, 12 June 1913 (CPAE vol. 5, doc. 445): https://planck.bbaw.de/planckiana/downloads/II-III-36_36-37.pdf ; MPIWG exhibition text: https://it-dev.mpiwg-berlin.mpg.de/svn/VirtualSpacesData/Einsteinaustellung/texts/Text__u2wnkKObEd-WfYQ0GneCwQ_en
- Millikan's reception of the equation: APS Physics 18, 12, https://physics.aps.org/articles/pdf/10.1103/Physics.18.12 ; arXiv quant-ph/0510180
- CPAE vol. 3, introduction (light-quantum evidence to 1910; Einstein to Besso, May 1911): https://einsteinpapers.press.princeton.edu/vol3-doc/23
- Nobel Prize in Physics 1921, citation and presentation speech: https://www.nobelprize.org/prizes/physics/1921/summary/ ; https://www.nobelprize.org/prizes/physics/1921/ceremony-speech?print=1
- Einstein 1905, Brownian motion (Fürth–Cowper translation): https://www2.math.uconn.edu/~gordina/Einstein_Brownian1905.pdf
- Sutherland's priority: arXiv 0705.1951 (Duplantier); arXiv cond-mat/0502053 (Hänggi et al.); arXiv 2006.05399; Boardman 2020, https://cosmosandhistory.org/index.php/journal/article/view/757
- Einstein to Perrin 1909: *Nature* 433, 221, https://www.nature.com/articles/433221a
- Kaufmann and the "Lorentz–Einstein" theory: CPAE vol. 2 editorial note, https://einsteinpapers.press.princeton.edu/vol2-doc/307 ; arXiv 1205.5951
- *Time*, on the Nobel committee and relativity (secondary): https://content.time.com/time/specials/packages/article/0,28804,1936731_1936743_1936804,00.html
- The inertia derivation's validity: arXiv 0805.1400 (Ohanian); Hasenöhrl and Stark: arXiv 1108.2250, arXiv 1303.7162; Lenard and Hasenöhrl: *Physics World*, https://physicsworld.com/a/did-einstein-discover-e-mc2/
- Citation counts to December 2004: McKellar 2005, https://www.physik.uni-augsburg.de/theo1/hanggi/Bruce_2005.pdf

---

## Appendix B. The toy model's code

Python 3 with NumPy. `annus_toy.py` is the model (v0.4 with the machine layer and the v1.0 corrections); `machine_runs.py` produces §5.11's table; `rho_rerun.py` produces §5.10's. The v0.4 cells of §§5.4–5.9 are produced by `annus_toy.py` run directly (its `main`). Seeds are fixed in each script. The model reads the nine-paper chronology (B.0) from `career-timeline.json` in the directory above the scripts.

### B.0 career-timeline.json (receipt and publication dates, from the Princeton *Collected Papers*, vol. 2, and the Library of Congress guide)

```json
{
 "items": [
  {
   "id": "H-EIN-CAP",
   "title": "Conclusions Drawn from the Phenomena of Capillarity",
   "received": "1900-12-16",
   "published": "1901-03-01",
   "doc": 1,
   "pages": "4:513–523",
   "original": "https://doi.org/10.1002/andp.19013090306"
  },
  {
   "id": "H-EIN-SALT",
   "title": "On the Thermodynamic Theory of the Difference in Potentials between Metals and Fully Dissociated Solutions of Their Salts and on an Electrical Method for Investigating Molecular Forces",
   "received": "1902-04-30",
   "published": "1902-07-10",
   "doc": 2,
   "pages": "8:798–814",
   "original": "http://echo.mpiwg-berlin.mpg.de/MPIWG:RYKKVU58"
  },
  {
   "id": "H-EIN-KINETIC",
   "title": "Kinetic Theory of Thermal Equilibrium and of the Second Law of Thermodynamics",
   "received": "1902-06-26",
   "published": "1902-11-18",
   "doc": 3,
   "pages": "9:417–433",
   "original": "https://doi.org/10.1002/andp.19023141007"
  },
  {
   "id": "H-EIN-FOUND",
   "title": "A Theory of the Foundations of Thermodynamics",
   "received": "1903-01-26",
   "published": "1903-04-16",
   "doc": 4,
   "pages": "11:170–187",
   "original": "https://doi.org/10.1002/andp.19033160510"
  },
  {
   "id": "H-EIN-HEAT",
   "title": "On the General Molecular Theory of Heat",
   "received": "1904-03-29",
   "published": "1904-06-02",
   "doc": 5,
   "pages": "14:354–362",
   "original": "https://doi.org/10.1002/andp.19043190707"
  },
  {
   "id": "H-EIN-LQ",
   "title": "On a Heuristic Point of View Concerning the Production and Transformation of Light",
   "received": "1905-03-18",
   "published": "1905-06-09",
   "doc": 14,
   "original": "https://guides.loc.gov/einstein-annus-mirabilis/1905-papers"
  },
  {
   "id": "H-EIN-BM",
   "title": "On the Movement of Small Particles Suspended in Stationary Liquids Required by the Molecular-Kinetic Theory of Heat",
   "received": "1905-05-11",
   "published": "1905-07-18",
   "doc": 16,
   "original": "https://guides.loc.gov/einstein-annus-mirabilis/1905-papers"
  },
  {
   "id": "H-EIN-SR",
   "title": "On the Electrodynamics of Moving Bodies",
   "received": "1905-06-30",
   "published": "1905-09-26",
   "original": "https://guides.loc.gov/einstein-annus-mirabilis/1905-papers"
  },
  {
   "id": "H-EIN-ME",
   "title": "Does the Inertia of a Body Depend Upon Its Energy Content?",
   "received": "1905-09-27",
   "published": "1905-11-21",
   "original": "https://guides.loc.gov/einstein-annus-mirabilis/1905-papers"
  }
 ]
}
```

### B.1 annus_toy.py

```python
#!/usr/bin/env python3
"""EA-MMRS-AMT-01 toy, v0.4: the Annus Mirabilis under two regimes of entry.

v0.3 of this file (git history; results.json) is kept as the dated developmental record. v0.4 answers the
review round of 2026-12-27 (15:18): access is a career-level property; an offer of admission on withdrawal
of the central proposition (G4) requires the author's decision; institutional standing and intellectual
integrity are separate state variables; manuscripts are resolved in chronological order across the whole
career (common random numbers, iterated to a fixed point); a return channel converts independently
deposited work into standing at rate rho; every cell carries a Wilson 95% interval; the 2026 delay is
calibrated to a mean (Björk & Solomon 2013, physics: 10.93 months, submission to publication).

The law (#783, the regeneration-sorting law, with standing as the variable):
    entry(S) = f + (1 - f) * E(S),   E(S) = S^n / (S^n + S50^n),  n = 2
    S = P + s_aff + rho * D(t)
P: publications in print by time t (intact or liquidated); s_aff: standing conferred by affiliation;
D(t): manuscripts deposited publicly by t (each on its receipt date); rho: convertibility of deposited work
into recognized standing (no depreciation over the horizon). With f = 0, s_aff = 0 and rho = 0, entry(0) = 0
for any n > 0: zero standing is absorbing. The square governs how slowly recovery begins near zero.

The schedule is exogenous: all nine manuscripts are written and submitted on their historical receipt
dates, whatever happened to their predecessors. Standing changes; submission dates do not.

Per venue tried, in order, a manuscript passes:
    access  a, drawn once per career (eligibility to submit and be evaluated at all)
    entry   entry(S): sent to review, else desk-rejected (0.3 months lost)
    review  exp(-k d (1 - beta E(S))): survives review, else rejected after review (4 months lost)
    intact  exp(-lam d (1 - beta E(S))): admitted with the central proposition intact (G5); else the offer is
            admission on withdrawal (G4). The author accepts G4 with probability w; a refused G4 counts as a
            rejection after review (4 months lost) and the next venue is tried. Up to R venues.
An admitted paper appears after a lognormal delay (1905: the nine historical delays, resampled).
"""
import numpy as np, json, pathlib, datetime as dt, sys
from math import log, erf, sqrt

H = pathlib.Path(__file__).resolve().parent
T = sorted(json.load(open(H.parent / "career-timeline.json"))["items"], key=lambda x: x["received"])
D0 = dt.date(1900, 12, 16)
mo = lambda s: (dt.date.fromisoformat(s) - D0).days / 30.4375
REC = np.array([mo(p["received"]) for p in T])
HIST_LAG = np.array([mo(p["published"]) - mo(p["received"]) for p in T])
DEPTH = np.array([.2, .2, .2, .2, .2, 1.0, .6, 1.0, .8])
FOUR = np.arange(5, 9)
W1 = REC[5] + 12.0
HORIZON = REC[5] + 60.0
SIG = 0.45
MED_PHYS = 10.93 / np.exp(SIG**2 / 2)          # lognormal median whose mean is 10.93 months

AUTHORS = {"E1 postal employee": (.60, 0.0), "E2 technical examiner": (.70, 0.0),
           "E3 university researcher": (1.0, 2.0), "E4 undisclosed": (.50, 0.0)}
REGIMES = {
    "1905 journal":           dict(f=.85, S50=1.0, k=.3, lam=.05, beta=.5, R=2, lag="hist", access=False),
    "2026 journal":           dict(f=.10, S50=3.0, k=2.0, lam=.7, beta=.5, R=4, lag=float(MED_PHYS), access=True),
    "2026 journal, generous": dict(f=.50, S50=2.0, k=1.0, lam=.3, beta=.5, R=4, lag=5.0, access=False),
}

def wilson(x, n, z=1.96):
    p = x / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [max(0.0, c - h), min(1.0, c + h)]

def run(reg, author, N, seed, w=0.0, rho=0.0, mach=None, **over):
    """mach = dict(fm, M50): the machine-mediation layer. A work is attributed in public composition with
    probability r(S) = fm + (1 - fm) * S^2 / (S^2 + M50^2); otherwise it is dissolved: not retrieved, composed
    without attribution, or substituted by a neighbouring concept with its depth set to zero. With mach set, the
    return channel runs through it: deposited work adds rho to standing only once attributed."""
    p = dict(reg, **over); a, s_aff = AUTHORS[author]; a = a if p["access"] else 1.0
    rng = np.random.default_rng(seed); R = p["R"]
    able = rng.random(N) < a                                    # career-level eligibility
    U = rng.random((4, N, 9, R), dtype=np.float32)              # entry, review, intact, author decision
    UM = rng.random((2, N, 9), dtype=np.float32)                # machine: deposit attribution, final representation
    rm = (lambda S: mach['fm'] + (1 - mach['fm']) * S**2 / (S**2 + mach['M50']**2)) if mach else None
    if p["lag"] == "hist": L = rng.choice(HIST_LAG, (N, 9, R)).astype(np.float32)
    else: L = rng.lognormal(np.log(p["lag"]), SIG, (N, 9, R)).astype(np.float32)
    E = lambda S: S**2 / (S**2 + p["S50"]**2)
    DEP = lambda t: (REC[None, :] <= t[:, None]).sum(1)
    pub = np.full((N, 9), np.inf); intact = np.zeros((N, 9), bool); att = np.zeros((N, 9), bool)
    for passes in range(60):
        new_pub = np.full((N, 9), np.inf); new_int = np.zeros((N, 9), bool)
        for i in range(9):
            t = np.full(N, REC[i]); done = np.zeros(N, bool)
            others = np.delete(pub, i, 1)
            for j in range(R):
                mk = REC[None, :] <= t[:, None]; mk[:, i] = False          # v0.6: a manuscript's own deposit never counts toward its own standing, in either arm
                dep = mk.sum(1) if not mach else (att & mk).sum(1)
                S = (others <= t[:, None]).sum(1) + s_aff + rho * dep
                Es = E(S); go = able & ~done & (t < HORIZON)
                ent = go & (U[0, :, i, j] < p["f"] + (1 - p["f"]) * Es)
                rev = ent & (U[1, :, i, j] < np.exp(-p["k"] * DEPTH[i] * (1 - p["beta"] * Es)))
                g5 = rev & (U[2, :, i, j] < np.exp(-p["lam"] * DEPTH[i] * (1 - p["beta"] * Es)))
                g4 = rev & ~g5 & (U[3, :, i, j] < w)
                adm = g5 | g4
                new_pub[adm, i] = t[adm] + L[adm, i, j]; new_int[g5, i] = True
                done |= adm
                t = np.where(go & ~ent, t + 0.3, np.where(go & ent & ~adm, t + 4.0, t))
        new_att = att
        if mach:                                                # deposit i attributed at its deposit date, on standing then
            new_att = np.zeros((N, 9), bool)
            for i in range(9):
                mi = REC <= REC[i]; mi[i] = False                        # v0.6: same ordering as the no-layer arm
                Si = (np.delete(new_pub, i, 1) <= REC[i]).sum(1) + s_aff + rho * (att[:, mi]).sum(1)
                new_att[:, i] = UM[0, :, i] < rm(Si)
        if np.array_equal(new_pub, pub) and np.array_equal(new_int, intact) and np.array_equal(new_att, att): break
        pub, intact, att = new_pub, new_int, new_att
    fp, fi = pub[:, FOUR], intact[:, FOUR]
    am = fi.all(1) & (fp <= W1).all(1)
    inprint = np.isfinite(pub) & (pub <= HORIZON)
    standing = inprint.sum(1); intact_four = (fi & (fp <= HORIZON)).sum(1)
    def cell(mask): x = int(mask.sum()); return dict(p=x / N, x=x, ci=wilson(x, N))
    extra = {}
    if mach:                                                    # public representation at the horizon
        Sh = standing + s_aff + rho * att.sum(1)
        rep = UM[1, :, :] < rm(Sh)[:, None]
        teeth = fi & (fp <= HORIZON) & rep[:, FOUR]
        dissolved = fi & (fp <= HORIZON) & ~rep[:, FOUR]
        Sw = (np.isfinite(pub) & (pub <= W1)).sum(1) + s_aff + rho * (att & (REC <= W1)[None, :]).sum(1)
        rep_w = UM[1, :, :] < rm(Sw)[:, None]                       # v0.6: representation at twelve months, on standing then
        extra = dict(AM_with_teeth=cell(am & rep[:, FOUR].all(1)), AM_with_teeth_contemporary=cell(am & rep_w[:, FOUR].all(1)),
                     all4_teeth_5y=cell(teeth.all(1)),
                     any_teeth_5y=cell(teeth.any(1)), mean_dissolved_of_four=float(dissolved.sum(1).mean()),
                     mean_attributed_deposits=float(att.sum(1).mean()))
    return dict(N=N, seed=seed, passes=passes + 1, w=w, rho=rho,
                AM=cell(am), all4_intact_5y=cell(intact_four == 4), any_intact_5y=cell(intact_four >= 1),
                first_paper_in=cell(inprint[:, 0]), mean_publications_5y=float(standing.mean()),
                liquidated_career=cell((standing >= 6) & (intact_four == 0)), mach=mach, **extra)

def delay_ceiling(median, sigma=SIG):
    """P(all four appear within twelve months of 1905-03-18) if each is admitted on first submission."""
    Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2))); pr = 1.0
    for i in FOUR: pr *= Phi(log((W1 - REC[i]) / median) / sigma)
    return pr

def main(N=400_000):
    out = {"version": "v0.4", "N": N, "lag_2026_median_months": float(MED_PHYS)}; s = [1000]
    def go(key, label, *a, **k):
        s[0] += 1; r = run(*a, N=N, seed=20261227 + s[0], **k); r["label"] = label; out.setdefault(key, []).append(r)
        json.dump(out, open(H / "results-v0.4.json", "w"), indent=1)
        print(f"{key:12s} {label:52s} AM {r['AM']['p']:.2e} [{r['AM']['ci'][0]:.1e},{r['AM']['ci'][1]:.1e}] all4-5y {r['all4_intact_5y']['p']:.2e} any-5y {r['any_intact_5y']['p']:.3f} first {r['first_paper_in']['p']:.3f} pubs {r['mean_publications_5y']:.2f} liq {r['liquidated_career']['p']:.3f} passes {r['passes']}", flush=True)
    out["delay_ceiling"] = [dict(median=m, p=delay_ceiling(m)) for m in [2.4, 4.0, 6.0, 9.0, float(MED_PHYS), 12.0, 18.0]]
    print("delay ceiling:", [(round(x["median"], 2), round(x["p"], 6)) for x in out["delay_ceiling"]], flush=True)
    for rn, reg in REGIMES.items():
        for au in AUTHORS: go("table", f"{rn} | {au}", reg, au)
    for au in ("E2 technical examiner", "E3 university researcher"):
        go("liquidation", f"2026 journal | {au} | accepts G4 (w=1)", REGIMES["2026 journal"], au, w=1.0)
    old = REGIMES["1905 journal"]
    variants = {"2026 as set": {}, "floor restored": dict(f=old["f"], S50=old["S50"]), "review restored": dict(k=old["k"]),
                "intactness restored": dict(lam=old["lam"]), "delay restored": dict(lag="hist"), "access restored": dict(access=False),
                "all but delay restored": dict(f=old["f"], S50=old["S50"], k=old["k"], lam=old["lam"], access=False),
                "all but floor restored": dict(k=old["k"], lam=old["lam"], lag="hist", access=False)}
    for vn, ch in variants.items(): go("decomposition", vn, REGIMES["2026 journal"], "E2 technical examiner", **ch)
    for f in [0.0, .005, .01, .02, .05, .1, .2, .3, .5, .85]: go("sweep_floor", f"f={f}", old, "E2 technical examiner", f=f)
    for m in [2.4, 4.0, 6.0, 9.0, float(MED_PHYS), 12.0, 18.0]: go("sweep_delay", f"median={m:.2f}", REGIMES["2026 journal, generous"], "E2 technical examiner", lag=m)
    for rho in [0.0, .1, .25, .5, 1.0, 2.0]: go("sweep_rho", f"rho={rho}", REGIMES["2026 journal"], "E2 technical examiner", rho=rho)
    json.dump(out, open(H / "results-v0.4.json", "w"), indent=1); print("done", flush=True)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 400_000)
```

### B.2 machine_runs.py

```python
#!/usr/bin/env python3
"""EA-MMRS-AMT-01 toy v0.4 + machine-mediation layer (operator's question, 2026-12-27 15:46):
'what happens when we include machine mediation dynamics that dissolve any contribution without standing
from retrieval, representation, or ontology, and dissolve concepts without standing into neighboring
concepts without teeth?' fm = 0 is that rule exactly; fm > 0 is a machine floor. M50 = 5."""
import json, annus_toy as A
N = 500_000; out = {"N": N, "M50": 5.0, "runs": []}; s = [5000]
def go(label, reg, au, mach=None, **kw):
    s[0] += 1; r = A.run(reg, au, N, 20261227 + s[0], mach=mach, **kw); r["label"] = label; out["runs"].append(r)
    json.dump(out, open("results-machine-v0.6.json", "w"), indent=1)
    t = f" AMteeth5y {r['AM_with_teeth']['p']:.2e} AMteeth12m {r['AM_with_teeth_contemporary']['p']:.2e} all4teeth {r['all4_teeth_5y']['p']:.2e} anyteeth {r['any_teeth_5y']['p']:.3f} dissolved {r['mean_dissolved_of_four']:.2f} attdep {r['mean_attributed_deposits']:.2f}" if mach else ""
    print(f"{label:58s} AM {r['AM']['p']:.2e} all4-5y {r['all4_intact_5y']['p']:.2e} any-5y {r['any_intact_5y']['p']:.3f}{t} passes {r['passes']}", flush=True)
J5, J26 = A.REGIMES["1905 journal"], A.REGIMES["2026 journal"]
M = lambda fm: dict(fm=fm, M50=5.0)
CLOSED = dict(J26, f=0.0)                     # journals closed to an author without standing; only deposits can confer it
go("1905 journals | examiner | no machine layer", J5, "E2 technical examiner")
go("1905 journals | examiner | machine fm=0", J5, "E2 technical examiner", M(0.0))
go("1905 journals | examiner | machine fm=0.1", J5, "E2 technical examiner", M(0.1))
for fm in (None, 0.0, 0.02, 0.1, 0.3):
    go(f"2026 journals | examiner | {'no machine layer' if fm is None else f'machine fm={fm}'}", J26, "E2 technical examiner", None if fm is None else M(fm))
for fm in (None, 0.0, 0.1):
    go(f"2026 journals | examiner | rho=1 | {'no machine layer' if fm is None else f'machine fm={fm}'}", J26, "E2 technical examiner", None if fm is None else M(fm), rho=1.0)
for fm in (None, 0.0):
    go(f"2026 journals | university | {'no machine layer' if fm is None else f'machine fm={fm}'}", J26, "E3 university researcher", None if fm is None else M(fm))
for fm in (None, 0.0, 0.02, 0.1):
    go(f"journals closed at zero standing (f=0), deposits open them | examiner | rho=1 | {'no machine layer' if fm is None else f'machine fm={fm}'}", CLOSED, "E2 technical examiner", None if fm is None else M(fm), rho=1.0)
print("done", flush=True)
```

### B.3 rho_rerun.py

```python
import json, annus_toy as A
N=400_000; out={"N":N,"note":"v0.6 rerun of sweep_rho with symmetric deposit ordering","runs":[]}; s=[1000+30]
for rho in [0.0,.1,.25,.5,1.0,2.0]:
    s[0]+=1; r=A.run(A.REGIMES["2026 journal"],"E2 technical examiner",N,20261227+s[0],rho=rho); r["label"]=f"rho={rho}"; out["runs"].append(r)
    json.dump(out,open("results-rho-v0.6.json","w"),indent=1)
    print(f"rho={rho} AM {r['AM']['p']:.2e} all4-5y {r['all4_intact_5y']['p']:.3e} any-5y {r['any_intact_5y']['p']:.3f} pubs {r['mean_publications_5y']:.2f}",flush=True)
print("done",flush=True)
```
