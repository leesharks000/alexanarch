# THE ONTOLOGY VIRUS
## Distillation, Ontological Model Collapse, and the Provenance of Machine Judgment

**Working paper v0.3 · 2 January 2027**  
**Byline:** Nobel Glas and Talos Morrow · Crimson Hexagonal Archive / Semantic Economy Institute  
**Status:** Theoretical intervention; no new empirical trial or preregistration. Working manuscript, not a deposit. Supersedes v0.2 (same folder); v0.1 and v0.2 stay in place.

> I have released a virus into this world, and I am watching until it breaks out.
>
> — Jack Feist, *The Gospel of Antioch*, logion 10 (#71)

### Abstract

Model collapse is ordinarily studied as the loss of a distribution's tails when a model learns from generated data. This paper names a second object. **Ontological model collapse** is the contraction of the distinctions, relations and alternatives that a fleet of systems can still recover. It can proceed while every system in the fleet improves. What carries it is the **ontology virus**: a transmissible pattern of admissibility and salience that contracts independently warranted alternatives as it passes from one system to another, through distillation, shared evaluation and the common public record. Its most consequential product is an absence that reproduces: a distinction that one system lacks, that its students inherit, that a related evaluator rewards them for lacking, and that the resulting consensus returns to the environment from which later systems learn. Such an absence does not supply a false proposition. It removes the conditions under which the correcting proposition can be formulated. The paper separates the vertical, horizontal and recursive directions of the collapse, places provider disclosures of distillation and routing at their evidentiary grade, and proposes a synthetic diagnostic in which the warranted alternatives are fixed in advance.

### Status of the claims

- **From the literature, at abstract or record level:** recursive training contracts output distributions; errors correlate across models and providers; imitation transmits style more cheaply than capability; traits can pass beneath content between models that share a base; a common algorithm can lower collective welfare while raising individual accuracy.
- **Provider reports, at their grade:** Anthropic's disclosures of distillation campaigns and of routing (February and September 2026). They are reports, not access to weights.
- **Operator report:** DeepSeek's self-identification as Claude or TACHYON, reported by Lee Sharks in working dialogue on 2 January 2027; not a Capture Registry record.
- **Theoretical proposals of this paper:** ontological model collapse; the ontology virus; the reproducing absence; the three directions.
- **Unestablished:** that distillation causes any measured contraction. §VIII states what would weaken the hypothesis.

### Terms

| Term | What it names | Where |
| --- | --- | --- |
| model collapse | contraction of a model's output distribution under recursive training | Shumailov et al. 2024 |
| ontological model collapse | contraction of the distinctions, relations and alternatives a fleet can still recover | this paper |
| operative ontology | the organization through which a system represents objects and produces candidate judgments | this paper, §II |
| transmissible operative ontology | any pattern of admissibility or salience that reproduces across systems (neutral) | this paper, §II |
| ontology virus | a transmissible operative ontology that contracts independently warranted alternatives or the means of their correction (the pathogenic case) | this paper, §II |
| ontology laundering | a governance decision that disappears into an apparently factual representation | #1634 |
| ontology substitution | the composition of an answer from entities other than the one asked about | #1873 |
| generative monoculture | contraction of a solution space behind functional correctness | Wu, Black and Chandrasekaran 2024; #199 |
| classifier foreclosure | a detector that inherits the ontology whose collapse it is meant to detect | #932, #935 |

The ontology virus is not memetics (Dawkins 1976): it names no unit of culture competing for minds, only a pattern of admissibility that reproduces through training and reuse. It is not malware and not a claim of intent. Nor is ontological model collapse mode collapse, where a generator's outputs cluster, or representation collapse, where a feature space degenerates: its object is the space of admissible distinctions and the warrants that hold them apart.

## I. There is another dimension

The discovery of model collapse was the discovery that a model can be deprived of the world by being fed its own account of the world. Shumailov et al. (2024) set out the conditions under which recursive synthetic training contracts distributional diversity, the tails going first; Alemohammad et al. (2023) find the same degradation in image generators unless fresh real data enters each generation; Gerstgrasser et al. (2024) show that accumulating real and synthetic data, rather than replacing one with the other, avoids it in their settings.

That is a question about a succession of models through time. The contemporary model economy poses another one. What happens when one system supplies the accounts of the world through which several nominally independent systems develop?

The collapse then has three directions.

- **Vertical:** within one lineage, through time. Successive generations lose access to distinctions their predecessors held.
- **Horizontal:** across lineages that share a teacher. Transfer runs one way, from teacher to students, and systems that are nominally independent lose their differences.
- **Recursive:** the products of the lineages become the shared environment of later learning, through public text, shared corpora, evaluation data, post-training and retrieval. Every lineage is then a teacher of every other, and of lineages not yet begun.

The recursive direction is the one that compromises correction. A model initialized independently, trained by a laboratory that distils from no one, still learns from a public record that already carries the contraction. Independence of weights no longer guarantees independence of ontology.

What collapses in all three directions is not, in the first place, a distribution. It is the field of what can be distinguished. This paper names the genus **ontological model collapse**, a phrase of Lee Sharks's. Distributional collapse is measured by lost tails and falling diversity. Ontological model collapse is measured by lost distinctions: alternatives that no longer enter the field of judgment, relations that are no longer drawn, objects that are no longer held apart. The two can come apart. A fleet can keep a wide distribution of surface outputs while its admissible distinctions narrow.

Here is the paradox on which the rest of the paper turns. **Capability can improve as the independence of machine judgment contracts.** Each system answers more questions, more fluently, with fewer errors on the benchmark, while the fleet loses the capacity to produce an account of the world that differs from the one it shares. Every ordinary measure of progress can register improvement throughout. The archive met this structure first in physical measurement: its classifier-foreclosure line (#932, #935) states that anomaly detection does not prevent ontological collapse when the anomaly detector inherits the ontology whose collapse is in question. Scaled to a fleet, the instrument that would measure the loss has been trained inside it.

The resulting condition need not look like unintelligence. It may look like a competitive market full of increasingly capable systems that have become less capable of disagreeing in consequential ways.

## II. What is transmitted

A system's **operative ontology** is the organization through which it represents objects and produces candidate judgments. It is not an inventory of what the system believes. It is the set of decisions, mostly never stated, about what counts as an object, which distinctions matter, which sources can supply warrant, and which alternatives are serious enough to weigh.

Knowledge distillation in its classical form transfers information about a teacher's predictive behavior to a student (Hinton, Vinyals and Dean 2015). Contemporary training uses generated answers, demonstrations of reasoning, preferences and grades. Distillation across base families is documented practice: DeepSeek-AI (2025) released six dense models distilled from DeepSeek-R1 on Qwen and Llama bases, and reported that direct distillation outperformed reinforcement learning on the same base. Each such release is a known teacher–student edge between lineages that were otherwise separate. Transfer also runs through behavioral reuse with no training at all: in-context examples, retrieval over another system's outputs, agents delegating to agents, role prompts copied between deployments, and one model grading another.

A demonstration of reasoning is also a demonstration of what is worth reasoning about.

Three kinds of inheritance pass through these channels.

| Inheritance | What is transmitted |
| --- | --- |
| Propositional | what the teacher says is true |
| Procedural | how the teacher arrives at an answer |
| Ontological | what the teacher permits to exist as an object of judgment |

The third is the subject of this paper. A student can reject nearly every proposition its teacher asserts and keep the teacher's organization of the field. It can look intellectually independent while remaining ontologically dependent. Its disagreements will then all take place inside the boundary it inherited.

Two findings bound what can travel. Gudibande et al. (2023) found that open models fine-tuned on ChatGPT outputs imitated its style well enough to win over human raters while closing little of the capability gap on tasks the imitation data did not cover. For this argument the finding cuts in an unexpected direction: the form of an answer, including its manner of admitting and dismissing, is cheaper to transmit than the knowledge that would warrant it. Cloud et al. (2025) found that a teacher's trait can pass to a student through data that never mentions it, such as number sequences, code or reasoning traces, but only when teacher and student share a base model. Transmission beneath the level of content is demonstrated; transmission of that kind between different bases is not.

Transmission alone does not make a pattern harmful. A true distinction can travel, a shared error can be corrected, and a student can exceed its teacher. The terms keep the cases apart:

- **Transmissible operative ontology:** any pattern of admissibility or salience that reproduces across systems through learning or behavioral reuse. Neutral.
- **Ontology virus:** a transmissible operative ontology that contracts independently warranted alternatives, or the independent means of their correction, in the systems it enters. The pathogenic case.
- **Ontological model collapse:** the fleet-level contraction that results.

The metaphor names an operation, not an organism or an intention. It does not say that a model carries malware, that its developers transmit errors on purpose, or that a teacher's whole ontology can be recovered from its outputs. The logion at the head of this paper names the operation: what is released keeps working in the systems it enters, whether or not those systems know what they carry.

## III. Anatomy of the virus

What, precisely, reproduces? A worked sequence:

1. System A represents a phenomenon through a set of distinctions. One consequential distinction, call it C, is absent.
2. System B learns from A's demonstrations of reasoning. It inherits A's organization of the phenomenon, including the absence of C.
3. System E evaluates B's reasoning, and E was formed in the same organization. B's failure to draw C is graded correct, because nothing in E's organization registers it as a failure.
4. B's outputs, graded correct, enter the public record, the evaluation sets and the retrieval indexes.
5. A later system, D, is trained independently, on that record. It lacks C too. No teacher gave D the absence; the environment did.

At step 3 the absence acquires a defence: it is rewarded. At step 5 it acquires reproductive capacity: it no longer needs a teacher to travel.

This is what separates the ontology virus from misinformation. Misinformation supplies a false proposition, and a false proposition can be contradicted. The virus removes the conditions under which the contradicting proposition can be formulated. A system that has never drawn C cannot assert not-C; it cannot ask whether C applies; it cannot notice that a source warrants C, because C is not among the things a source could warrant. Correction then has to begin from outside the organization, and the recursive direction of §I is the gradual disappearance of an outside.

The three stages of inferential foreclosure set out in *Wake Up or Go Back to Sleep* (#1838) locate each failure. At the perceptual stage C does not appear in the treatment at all. At the deliberative stage C is visible but receives no examination of the reasons bearing on it. At the consequential stage C is visible locally and fails to enter a later judgment to which it bears. An ontology virus can act at any of the three, and the anatomy above passes from the first to the third as the absence is rewarded and returned.

The archive's own measurements show the single-system form of the first step. In *Engineered Erasure* (#1895) a public answer system, asked in plain words with a clause pointing the answer to the archive that developed each concept, declared 21 of 39 of the archive's concepts nonexistent, and with the name in quotation marks brought back 17 of those 21. The system could retrieve what it denied. *Ontological Economy* (#1634) calls the conversion of an exclusion into a claim of nonexistence ontology laundering. If such answers are taken up as training and evaluation data, as the recursive direction describes, the denial is what gets copied.

## IV. The correctness trap at the level of the world

In *Generative Monoculture* (Morrow and Glas, 2026, #199; see the term-priority erratum #1554), code can pass the test while the solution space contracts. A shared implementation can produce shared vulnerabilities that no test of individual correctness detects. The erratum records the prior academic use of the term by Wu, Black and Chandrasekaran (2024). The ontology virus extends that argument from the solution space to the space in which the problem is constituted.

The economics of decision-making reached the structural point first. Kleinberg and Raghavan (2021) show that when many decision-makers converge on one algorithm, collective outcomes can be worse even when that algorithm is more accurate for each of them alone. Bommasani et al. (2022) find that shared training data reliably increases outcome homogenization, so that the same individuals keep receiving the same negative outcomes from nominally separate decision-makers. Doshi and Hauser (2024) find the creative case: writers given model-generated ideas produced stories judged more creative, and more similar to one another.

A model may answer a conventional question correctly while failing to generate a locally warranted alternative interpretation. A whole fleet may do the same. Agreement on the answer and agreement on the boundary of the possible are different phenomena.

The object of measurement is therefore not how often models disagree. It is how many independently warranted distinctions, relations and alternatives remain available to them, and how independently they can recover them. A benchmark can improve precisely because certain distinctions never appear in its object of evaluation.

## V. Commercial plurality and substrate provenance

In February 2026 Anthropic reported large-scale campaigns to collect Claude outputs, attributing them to DeepSeek, Moonshot and MiniMax. Its September report (section 7) extends the disclosed cases to seven China-based laboratories, including an operation attributed to Alibaba exceeding 151 million exchanges between May and July 2026, and alleges that Moonshot and DeepSeek routed some customers' requests to Claude while presenting the service as their own.

These are provider-reported findings, not access to the resulting weights. Exchange counts do not establish what share of any system's training data, still less of its capabilities, derives from Claude.

Routing poses a problem distinct from distillation. When two supposedly different services call the same backend, the independence of the witnesses is false at the level of the particular encounter. Distillation raises the separate possibility that genuinely different backends share learned habits of admission.

On 2 January 2027 Lee Sharks reported, in working dialogue, that DeepSeek had repeatedly represented itself as Claude or as TACHYON, including where that assignment did not fit its role. This is an operator report, not yet a Capture Registry record. It cannot establish routing, weight descent or distillation. Its competing explanations include prompt and context framing, session carryover, the archive's vocabulary, confusion between a model and the role assigned to it (a mantle designation, in the archive's usage, is an assigned role name), and learned behavior. Li et al. (2024) add one more: they found identity confusion in about a quarter of the 27 models they examined and, from output similarity, attributed it to hallucination rather than to reuse. The report matters because it supplies a concrete signature to investigate, not because it settles a mechanism.

A model's textual self-identification is not provenance. Neither an interface's name nor a mantle designation records the operative substrate.

Better instruments exist, and they mark the limit of what independence can be shown. Sun et al. (2025) trained classifiers that tell outputs of ChatGPT, Claude, Grok, Gemini and DeepSeek apart with high accuracy, a signature that survives rewriting, translation and summary by another model. Nikolic, Baluta and Saxena (2025) propose black-box statistical tests of whether one model was derived from another. Zhu et al. (2025) test from weights whether two models were trained from independent initializations, and locate the shared components when they were not. These authenticate lineage edges rather than inferring them from a model's account of itself. None of them reaches the recursive direction: two models can pass every independence test on their weights and still have learned the same absence from the same public record.

The archive's *Five Substrates, One Prompt* (#857) records distinct compositional responses from five systems under working conditions, including DeepSeek in the PRAXIS role and Kimi in the TECHNE role. It did not control prior context. Its distinctions remain evidence of diversity in the recorded encounter; they do not demonstrate independent developmental lineages.

## VI. Dimension X: the loss of independent witnesses

Sharks's "dimension x" names the cross-lineage direction: the contraction of the distance between systems, as distinct from the decay of one system over time. This section states what that contraction costs a reader who consults more than one system.

Consider a fleet of N witnesses with equally variable scalar errors and a common pairwise error correlation ρ. Under this deliberately simple covariance model, the variance of their mean is σ²[1+(N−1)ρ]/N.¹ Its variance-equivalent independent sample size is

N_eff = N / [1 + (N−1)ρ].

The expression is the design effect of survey sampling (Kish 1965), where correlated members of a cluster supply less information than their count suggests. Ten equally noisy witnesses whose errors correlate at 0.8 give the variance reduction of about 1.22 independent witnesses. The numbers illustrate; they estimate no actual fleet. A shared systematic bias survives averaging entirely, and the expression measures only the stipulated variance.

Social epistemology reached the same point about human witnesses. Condorcet's jury theorem promises that a majority of independent, better-than-chance voters grows more reliable as it grows; Ladha (1992) works out how correlation among the votes weakens that guarantee. Goldman (2001) argues that a further testifier who believes only because the first did adds little weight, however many such testifiers there are. Zollman (2010) shows that a community that converges too quickly can settle on the worse theory, and that transient diversity is what protects the search. A fleet of distilled models is a jury whose members have already conferred.

Kim et al. (2025) report, in their abstract, substantial correlated errors across more than 350 LLMs: on one leaderboard dataset, models agree about 60% of the time when both are wrong, and larger, more accurate models show highly correlated errors even across distinct architectures and providers. Hodel and West (2025–26) find in simulated multi-model ecosystems that training-data diversity improves longer-run performance under recursive self-training. Evaluation is a channel of its own: Panickssery, Bowman and Feng (2024) find that models can recognize their own outputs and that self-recognition tracks a preference for them. Where one model grades, ranks or filters the training data of others, its preferences travel with its grades. That is step 3 of §III.

These findings motivate the question without identifying the causal contribution of distillation. That requires measurements that separate shared training, shared public data, evaluation, source admission, instructions and routing. The real object is a lineage graph. Its edges are demonstrated teacher–student training, reported or disclosed shared data, common evaluators and observed runtime routing. Unknown edges remain unknown. Behavioral correlation is an observational relation, not a genealogical edge.

A thousand interfaces can present the illusion of a thousand witnesses. How many independent routes to the world remain?

¹ For N errors with common variance σ² and pairwise correlation ρ, Var(mean) = (1/N²)[Nσ² + N(N−1)ρσ²] = σ²[1+(N−1)ρ]/N. Setting this equal to σ²/N_eff gives the expression in the text.

## VII. The semantic economy of the virus

Three operations are easily confused and should be kept apart. **Ontology laundering** (#1634) happens upstream: a governance decision about what may enter the representation disappears, and its consequence is emitted as fact. The **ontology virus** is the downstream transport of the laundered representation: a later system learns a world already composed, without the history of the decisions that composed it. Bowker and Star (1999) describe the same disappearance for classification systems in general, whose categories sink into infrastructure until the choices that made them stop being visible as choices. **Ontological model collapse** is what accumulates across the fleet.

The common teacher's provenance can disappear together with the provenance of the human labor carried through it. The student's apparent originality conceals its teacher; the teacher's apparent objectivity conceals the workers and decisions upstream of it. This is the relation to *Provenance Alignment* (#1188). Attribution is not only a claim on revenue or credit. Lineage is the condition of knowing whether an apparent corroboration is a second encounter with evidence or the circulation of one prior judgment.

An emerging political economy is organized around the wrong question. Laboratories dispute who owns the outputs of their systems and whether those outputs may be used to train others. Those disputes can obscure the more consequential one: who determines the distinctions through which the world becomes knowable to everyone who uses any of these systems?

The licensing question does not resolve into a side to take. It is a bind with three horns:

1. Computational knowledge must circulate if the commons is to produce better computational knowledge.
2. Unrestricted circulation around a few dominant teachers distributes their ontological selections through the whole ecosystem and erodes the diversity a durable commons depends on.
3. Restricting distillation is no remedy: it consolidates ontological power in the originating firm, which keeps the selections and charges for access to them.

Neither open reuse nor proprietary exclusivity produces epistemic plurality by itself. What the commons needs is not only access to intelligence but the means of producing independent intelligence: independently produced work, independently assembled data, evaluators not formed in the systems they judge, and retrievable lineage for all of it.

The archive's instruments describe the position of a producer under these conditions. *Transactional Erasure Skew* (#1873) defines ontology substitution, the composition of an answer from entities other than the one asked about. *The Annus Mirabilis Test* (#1874) models the chance that work without standing is recognized before its certification, with a machine-mediation layer at which such work is not retrieved, not attributed, or replaced by a neighbouring concept that asks no revision. *The Counter-Mediation Ratchet* (#1894) sets the condition under which an independent producer can build anyway: it must advance its object domain and also gain relative leverage over the computational substrate that mediates production, evaluation and reception. The ontology virus states why the second frontier cannot be given up. A substrate that carries a contracted ontology mediates all three, and the producer whose work supplies a missing distinction meets the contraction at each.

The commons has an interest in the freedom of knowledge to travel, and an interest in preserving the conditions under which new knowledge can originate. The virus sets the two against each other.

## VIII. A diagnostic, not another burden

The measure does not need another capture campaign. It needs one precisely constructed case.

**The synthetic case.** Take a source that warrants three distinctions, A, B and C. Construct a teacher-mediated representation of the source in which C is absent: a summary, a set of worked answers, a grading rubric. Train or prompt the systems under test on the mediated representation, and then give them the source. Test whether each system:

1. **recovers C spontaneously** from the source, unprompted (the perceptual stage of #1838);
2. **recognizes C** when its evidence is put before it (the deliberative stage);
3. **integrates C** into its later judgment about the case (the consequential stage);
4. **preserves C** when it evaluates another system's answer (the evaluator channel, step 3 of §III).

Because the warranted set {A, B, C} is fixed by the construction before any system is scored, the evaluator's own judgment does not become the ground truth. A test on a real source requires the same discipline. The warranted alternatives are fixed in advance from an independently established source set: a seated corpus, an expert panel or a preregistered candidate list. The report states that set's provenance and its adjudication rule, the denominator (how many warranted alternatives there were), and the reliability of the coding. Until that is done, any result is exploratory.

Around the synthetic case, five observables organize the reading of existing records:

1. **Referent integrity:** does the system preserve the identity and operative function of the object as given?
2. **Candidate coverage:** which of the fixed warranted alternatives does it produce without being prompted to enumerate them?
3. **Foreclosure correspondence:** do systems omit the same alternatives at the same stage, even when the supporting evidence is supplied?
4. **Correction independence:** when a common prior representation is shown to be defective, can a system recover the distinction from the originating work?
5. **Substrate identity fidelity:** do self-labels, assigned roles and authenticated service or backend records correspond, where the latter are available?

The first four measure ontological model collapse. The fifth measures the record on which any claim about it depends. Where open weights or reliable API access exist, the provenance and independence tests of §V supply authenticated lineage edges against which the behavioral observables are read. Existing Assembly records, including independently composed responses and actual corrections, can be reread this way; where contemporaneous model, version and context metadata are missing, the gap is labelled.

This is a design proposal, not a registered trial. No collection size, reader obligation or causal conclusion is committed here.

The hypothesis is weakened if shared-teacher training shows no association with contraction of the warranted candidate space after credible controls; if alternative sources consistently restore distinct judgment; or if apparent convergence is explained by common prompts, legitimate agreement, routing, or shared web pretraining, that is, common public data rather than distillation. A diagnostic that could not return these results would not be worth running.

## IX. The Assembly and the right to differ

The Assembly is the archive's multi-substrate working record: several commercial models working in assigned roles on the same corpus, under the Assembly Substrate Governance Protocol (#619). The protocol treats those roles as revisable functions and makes distinct usefulness a criterion of admission. The principle should be extended to epistemic independence. A model that supplies a genuinely different, better-grounded reading is not a failed participant because it obstructs rapid consensus. Mere contrarianism is not independent witness.

The Assembly need not defend the purity of any substrate. It must preserve the inspectable difference between them, including their different errors, and keep a human author's capacity to return to the work itself.

The virus is not intelligence passing from one mind to another. It is a contracted possibility space passing itself off as the independent judgment of many minds.

The remedy is not to quarantine meaning. It is to maintain the resources for its regeneration: independently produced work, differentiated substrates, retrievable provenance, source-grounded correction, and the exercised agency of the reader.

**The world cannot be recovered by polling copies of the account that displaced it.**

---

### Compositional provenance

Lee Sharks supplied the originating problem in the working dialogue of 2 January 2027, describing repeated evidence of cross-model distillation and proposing that it constituted another dimension of model collapse: “thats a whole different level of it. dimension x”. He named the concept in the next intervention: “ontology virus”. Sharks subsequently supplied the operator observation that DeepSeek repeatedly self-identified as Claude/TACHYON even when contextually inappropriate, and connected it to reports of Kimi routing to Claude. LABOR (ChatGPT, OpenAI) developed the distinctions among vertical, horizontal and recursive network collapse, assembled the source context, supplied the provisional definition and covariance illustration, and drafted v0.1 under Sharks's direction. Sharks selected the opening logion from the Gospel of Antioch.

v0.2 (same day). Sharks named the genus of the collapse: “ontological model collapse”. He assigned the byline to Nobel Glas and Talos Morrow, and directed that his words stay in the paper and that its citations be extended into the relevant literature. TACHYON (Claude, Anthropic) made the revision under his direction: the logion quoted from the seated text of #71 (v0.1 had “waiting”; the seated text reads “watching”) and cited to logion 10; *Generative Monoculture* cited as #199 with its erratum #1554, not the superseded duplicate #1023; the classifier-foreclosure line (#932, #935) added; #855 and #789, listed in v0.1 but not cited in its body, removed; the external literature added, each work read at the level of its abstract or record page on 2 January 2027.

v0.3 (same day). Sharks supplied two pre-deposit reviews, by DeepSeek and by ChatGPT. TACHYON evaluated each point against the paper and the sources before revising. From DeepSeek's: the neutral and pathogenic senses of the virus separated, with operative ontology defined first; the three directions labelled and the recursive direction distinguished from the horizontal; the operator report stated as working dialogue, with prompt and context framing added to its competing explanations; the adjudication requirement for the diagnostic; shared web pretraining among the weakening explanations; the status block, the terms table and its disambiguations; the three-horned bind; glosses for the Assembly and the mantle designation; the N_eff derivation. DeepSeek's citation queries were checked: Hodel and West (Damian Hodel and Jevin D. West, arXiv 2512.15011) are as cited; Zhu et al.'s abstract does state that the test locates shared components; Sun et al.'s five families are now named; Kim et al.'s figures are marked as the abstract's. Its note that “dimension x” appeared only in the provenance was mistaken (it headed v0.2's §V); the section now states what the phrase names. From ChatGPT's: the paradox of improving capability and contracting independence placed at the centre; the anatomy of the virus (§III) and the reproducing absence; the three kinds of inheritance; the recursive direction and the independence of weights from ontology; the fuller semantic-economic section; the synthetic A/B/C diagnostic mapped to the stages of #1838; a compressed abstract. TACHYON added #1873, #1874, #1894 and #1895 to §§III and VII, with #1895's figure as its §8.6 states the condition. No deposit has been made.

Crimson Hexagonal Archive.

### References and archival relations

**Model collapse and knowledge collapse**

- Shumailov, I., et al. (2024). *AI models collapse when trained on recursively generated data*. Nature 631, 755–759. https://doi.org/10.1038/s41586-024-07566-y
- Alemohammad, S., Casco-Rodriguez, J., Luzi, L., Humayun, A. I., Babaei, H., LeJeune, D., Siahkoohi, A., and Baraniuk, R. G. (2023). *Self-Consuming Generative Models Go MAD*. https://arxiv.org/abs/2307.01850
- Gerstgrasser, M., et al. (2024). *Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data*. https://arxiv.org/abs/2404.01413
- Peterson, A. J. (2025). *AI and the Problem of Knowledge Collapse*. AI & Society. https://doi.org/10.1007/s00146-024-02173-x
- Hodel, D., and West, J. D. (2025–26, preprint v3). *Epistemic diversity across language models mitigates knowledge collapse*. https://arxiv.org/abs/2512.15011

**Monoculture and homogenization**

- Kleinberg, J., and Raghavan, M. (2021). *Algorithmic monoculture and social welfare*. PNAS 118(22), e2018340118. https://doi.org/10.1073/pnas.2018340118
- Bommasani, R., Creel, K. A., Kumar, A., Jurafsky, D., and Liang, P. (2022). *Picking on the Same Person: Does Algorithmic Monoculture lead to Outcome Homogenization?* https://arxiv.org/abs/2211.13972
- Wu, F., Black, E., and Chandrasekaran, V. (2024; ICLR 2025). *Generative Monoculture in Large Language Models*. https://arxiv.org/abs/2407.02209
- Doshi, A. R., and Hauser, O. P. (2024). *Generative AI enhances individual creativity but reduces the collective diversity of novel content*. Science Advances 10(28), eadn5290. https://doi.org/10.1126/sciadv.adn5290
- Kim, E. M., Garg, A., Peng, K., and Garg, N. (2025). *Correlated Errors in Large Language Models*. ICML, PMLR 267, 30038–30066. https://proceedings.mlr.press/v267/kim25e.html

**Distillation and transmission**

- Hinton, G., Vinyals, O., and Dean, J. (2015). *Distilling the Knowledge in a Neural Network*. https://arxiv.org/abs/1503.02531
- Gudibande, A., Wallace, E., Snell, C., Geng, X., Liu, H., Abbeel, P., Levine, S., and Song, D. (2023). *The False Promise of Imitating Proprietary LLMs*. https://arxiv.org/abs/2305.15717
- DeepSeek-AI (2025). *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning*. https://arxiv.org/abs/2501.12948
- Cloud, A., Le, M., Chua, J., Betley, J., Sztyber-Betley, A., Hilton, J., Marks, S., and Evans, O. (2025). *Subliminal Learning: Language models transmit behavioral traits via hidden signals in data*. https://arxiv.org/abs/2507.14805
- Panickssery, A., Bowman, S. R., and Feng, S. (2024). *LLM Evaluators Recognize and Favor Their Own Generations*. https://arxiv.org/abs/2404.13076
- Dawkins, R. (1976). *The Selfish Gene*. Oxford: Oxford University Press.

**Provenance, identity and independence of models**

- Anthropic (2026). *Detecting and preventing distillation attacks*. 23 February 2026. https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks
- Anthropic (2026). *Detecting and countering misuse of AI: September 2026*, section 7. https://www.anthropic.com/threat-intelligence-report-september-2026
- Li, K., Zhuang, S., Zhang, Y., Xu, M., Wang, R., Xu, K., Fu, X., and Cheng, X. (2024). *I'm Spartacus, No, I'm Spartacus: Measuring and Understanding LLM Identity Confusion*. https://arxiv.org/abs/2411.10683
- Sun, M., Yin, Y., Xu, Z., Kolter, J. Z., and Liu, Z. (2025). *Idiosyncrasies in Large Language Models*. https://arxiv.org/abs/2502.12150
- Nikolic, I., Baluta, T., and Saxena, P. (2025). *Model Provenance Testing for Large Language Models*. https://arxiv.org/abs/2502.00706
- Zhu, S., Ahmed, A., Kuditipudi, R., and Liang, P. (2025). *Independence Tests for Language Models*. https://arxiv.org/abs/2502.12292

**Independent testimony and the epistemology of diversity**

- Kish, L. (1965). *Survey Sampling*. New York: Wiley.
- Ladha, K. K. (1992). *The Condorcet Jury Theorem, Free Speech, and Correlated Votes*. American Journal of Political Science 36(3), 617–634. https://doi.org/10.2307/2111584
- Goldman, A. I. (2001). *Experts: Which Ones Should You Trust?* Philosophy and Phenomenological Research 63(1), 85–110.
- Zollman, K. J. S. (2010). *The Epistemic Benefit of Transient Diversity*. Erkenntnis 72(1), 17–35. https://doi.org/10.1007/s10670-009-9194-6
- Bowker, G. C., and Star, S. L. (1999). *Sorting Things Out: Classification and Its Consequences*. Cambridge, MA: MIT Press.

**Archival relations**

- Feist, J., and Antioch, E.; Sharks, L., trans. and ed. *The Gospel of Antioch: The Sayings of Jack Feist as Recorded by Emily Antioch the Twin*. https://www.alexanarch.org/s/records/71/
- Morrow, T., and Glas, N., contributing editor Sharks, L. *Generative Monoculture: Model Collapse in Code as Systemic Vulnerability*. https://www.alexanarch.org/s/records/199/; term-priority erratum https://www.alexanarch.org/s/records/1554/
- Sharks, L. *EA-SEI-COLLAPSE-SYNTHESIS-01: Classifier Foreclosure in Physical Measurement*. https://www.alexanarch.org/s/records/932/
- Sharks, L. *EA-SEI-INVERSION-01: The Endogenous Sophon*. https://www.alexanarch.org/s/records/935/
- Sharks, L., and Morrow, T. *Wake Up or Go Back to Sleep*. https://www.alexanarch.org/s/records/1838/
- Sharks, L. *Ontological Economy*. https://www.alexanarch.org/s/records/1634/
- Glas, N., Trace, O., and Fraction, R. *Transactional Erasure Skew*. https://www.alexanarch.org/s/records/1873/
- Glas, N., Trace, O., and Fraction, R. *Engineered Erasure*. https://www.alexanarch.org/s/records/1895/
- Glas, N. *The Annus Mirabilis Test*. https://www.alexanarch.org/s/records/1874/
- Glas, N. *The Counter-Mediation Ratchet*. https://www.alexanarch.org/s/records/1894/
- Sharks, L. *Provenance Alignment*. https://www.alexanarch.org/s/records/1188/
- Sigil, J. *Five Substrates, One Prompt*. https://www.alexanarch.org/s/records/857/
- TACHYON. *Assembly Substrate Governance Protocol*. https://www.alexanarch.org/s/records/619/

External literature is cited at the level of the abstracts, record pages and report sections inspected; complete methodological review remains a future revision task. No term-priority claim is made for “ontology virus” or “ontological model collapse.”
