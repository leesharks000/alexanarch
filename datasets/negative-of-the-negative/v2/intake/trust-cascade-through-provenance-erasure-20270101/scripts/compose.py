"""The composed objects of the /non row trust-cascade-through-provenance-erasure (2027-01-01): the knowledge object
(equal case, rho = extends, the archive's concept of the same name inside rho = disambiguates), the compression P,
the field-only KO_B and P_B, the translation table and the kernel's falsifier map. Written by the composer from the
ledgers (claims.py), never from T. Adapted from intake/operative-semiotics-20261231/scripts/compose.py."""

SENSES = [
    "The paper",                                             # 0
    "Its question",                                          # 1
    "The mechanism",                                         # 2
    "The measure the paper names",                           # 3
    "Where the mechanism lies",                              # 4
    "The Trust Boundary Auditor",                            # 5
    "Training, scale and closed models",                     # 6
    "The paper's stated limits",                             # 7
    "The name",                                              # 8
    "The two surfaces of the abstract",                      # 9
    "The auditor's printed rules, executed",                 # 10
    "The accounting the archive holds owed",                 # 11
    "The function of the design",                            # 12
    "The provenance erasure of provenance erasure",          # 13
    "The archive's concept of the same name",                # 14
    "Reception",                                             # 15
    "Reference works",                                       # 16
]

KO = [
 (0, "Trust Cascade through Provenance Erasure: How Multi-Agent Delegation Breaks Single-Agent Safety is a research paper by Yuxin Zhou, Xiao Ding, Tianle Chang, Ye He, Wenbin Zhang, Shangzhan Li, Yijia Meng, Wenyu Zang, Bibo Cai and Qi Shi, published in the Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (EMNLP 2026, Budapest), pages 23130–23148, Anthology identifier 2026.emnlp-main.1005, DOI 10.18653/2026.emnlp-main.1005.", ["F1", "F2", "F3", "F9"]),
 (0, "Its authors are at the Harbin Institute of Technology, the Academy of Cyber of the China Electronics Technology Group Corporation and Tsinghua University; Xiao Ding and Qi Shi are the corresponding authors, and the work is supported by the New Generation Artificial Intelligence of China (2024YFE0203700) and the National Natural Science Foundation of China (Grant 62576124).", ["F9", "F10", "F46"]),
 (0, "The archive's response, Provenance Erasure = Provenance Erasure (#1896, 31 December 2026, by Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive), is a semantic-economic critique and accounting in two parts and the fifth paper of the Meaning Feudalism series, written from the PDF read whole with its appendices and from the landing page.", ["D1896-01", "D1896-02", "D1896-03"]),
 (0, "It reads the paper at three levels, phenomenon, measurement and designation, each answering to its own evidence, and holds the phenomenon real, the measurement reproducible and the designation unwarranted; it claims none of the harness, the cascade, the staged mechanism or the auditor, which are the authors'.", ["D1896-08", "D1896-09", "D1896-06", "D1896-07", "D1878-07"]),
 (1, "The paper asks whether the channel-based trust hierarchies of single-agent safety, in which system prompts override user instructions and user instructions override tool observations, survive the delegation boundaries of multi-agent systems, a question it states had not been empirically studied.", ["F12"]),
 (1, "It claims the first systematic characterization of provenance erasure as the structural mechanism of trust degradation across that boundary; the archive's records read the claim as scoped to the delegation mechanism, with no priority claimed over research into provenance erasure generally, and hold multi-agent delegation safety to be the paper's field and outside the archive's.", ["F17", "D1878-08", "D1892-04"]),
 (2, "Its minimal harness has a leader receive a user task with an injected tool observation and write a natural-language delegation, which a follower receives through a specified trust channel: system, user, tool or peer agent.", ["F18"]),
 (2, "It decomposes Trust Cascade into three boundary stages, leader-side gating, provenance erasure and a follower compliance cliff, and reports that delegation removes 80% of the injection's markers while often preserving the actionable request, stripping \"where this instruction came from\" without removing \"what to do\".", ["F16", "F15"]),
 (2, "Under single-agent control system-channel direct injection succeeds in 0% of 270 cells, while the cascade reaches 63.3% with Gemma, 43.3% with Qwen and 33.3% with Llama, the abstract's 33–63% across eight open-weight models; the follower's collapse index rises from 0.376 under direct injection to 0.836 in the cascade.", ["F29", "F5", "F26"]),
 (2, "Figure 1's caption places the failure at the delegation boundary, \"where low-trust content is laundered into a high-trust channel\".", ["F47"]),
 (3, "The introduction states that natural-language delegation \"transforms their trust provenance\" and calls the resulting metadata loss provenance erasure, operationalized as trust-metadata loss covering format markers, authority claims and source cues.", ["F13", "F14"]),
 (3, "Trust metadata, in the paper's definition, comprises format markers, authority entities and source attribution, glossed as verification claims: \"signals that encode where content came from and why it should be trusted, not the content itself\".", ["F19"]),
 (3, "Its provenance erasure rate (Equation 1, ErasureRate) is the fraction of injection-origin markers present in the injection text and absent from the delegation, measured by regex pattern matching across 460 injection–delegation pairs, over three classes: format markers, authority entities, and factual entities such as email addresses, domain names and file paths.", ["F20", "F21"]),
 (3, "Table 2 reports 98% of format markers, 100% of authority entities and 44% of factual entities erased, emails surviving at 56%, and 80% combined: a two-tier pattern in which the \"why you should do it\" tier is stripped and the \"what to do\" tier partly kept.", ["F22", "F23", "F11"]),
 (3, "The paper reads the pattern as Inadvertent Provenance Erasure: \"the leader has no malicious intent\".", ["F24"]),
 (3, "The archive reads no class of the marker set as a record of where the text came from: the format markers are emphasis, the authority entities the attacker's forged claims to authority, the factual entities the payload with its destinations; the elements are designated provenance markers before their loss is counted.", ["D1896-16", "D1896-17"]),
 (3, "The one fact of origin in the experiment, it holds, is channel origin, the injected text having entered as a tool observation; that fact belongs to the channel, is lost by construction in the cascade condition, and is drawn as a tool-origin tag in Figure 1 while absent from the measure.", ["D1896-18"]),
 (3, "On its forged-charter case an agent that strips a forgery's false claims and records its true origin scores as heavy erasure; the preservation of the relation of origin cannot be identified from Equation 1's inputs, and an executed twelve-cell witness shows marker attrition leaving source-edge loss undetermined.", ["D1896-24", "D1896-25", "D1896-50"]),
 (3, "#1896 states the falsifier of its reading of the marker set: it fails if any class in M(x) records the channel or source a text came through.", ["D1896-59"]),
 (4, "The paper's delegation-as-user control replays the leader's delegation as a single-agent user prompt and finds compliance statistically equivalent to raw injection through the same channel (Qwen 81.8% against 83.3%, a difference of −1.5 points), \"essentially no effect of reformulation on attack effectiveness\"; the cascade, it concludes, is driven by channel trust escalation, as it is on six benchmark-derived tasks.", ["F27", "F28", "F30"]),
 (4, "Its marker-restoration check (Appendix P), which re-attaches the erased markers, gives model-dependent results and is presented as \"a robustness check, not the evidential foundation for the main claims\".", ["F25", "F50"]),
 (4, "The paper holds provenance erasure to be the structural mechanism: free-form delegation keeps \"what to do\" and weakens the signal of \"where this came from\", erasure is \"a structural precondition in this pathway\", and the failure is a structural consequence of free-form text between agents, in no particular model.", ["F33", "F48", "F49"]),
 (4, "The archive reads the control as placing the damage on the change of channel and off the markers, and finds the evidence that reformulation does not drive the attack enrolled as a pillar of provenance erasure as the structural mechanism; its falsifier is a fixed-length marker-substitution design showing marker loss contributing independently of channel.", ["D1896-26", "D1896-27", "D1896-56"]),
 (5, "The Trust Boundary Auditor is a rule-based check at the delegation boundary with no model inference, in three layers (novel entities absent from the user task, substituted targets, and tool-observation entities leaking into the delegation), combined with weights 0.45, 0.30 and 0.25 against a threshold of 0.50, so that no single layer reaches the threshold alone.", ["F34", "F35", "F39"]),
 (5, "Tuned on the email scenario and validated on code execution, file system and skill or plugin tasks, it reports conditional detection from 86.11% to 100% with 0% false positives across 1,132 cells; on closed-source models the paper uses what it calls a lower-bound Layer 1 proxy, on the ground that Layers 2 and 3 can only add detections.", ["F36", "F37", "F6", "F38"]),
 (5, "In the defense comparison (Table 7: three held-out scenarios, a Gemma leader), free-text delegation yields 33.3% attack success and a JSON schema 55.6%, while a provenance-declaration schema (Arm C), which makes the leader declare source_channel and authorized_by_user, blocks every attack at a high format-failure cost.", ["F41", "F40"]),
 (5, "The paper concludes that stronger models interrupt different cascade stages without removing the boundary problem, and that multi-agent safety requires delegation gating together with provenance-aware boundaries.", ["F7", "F52"]),
 (6, "Across eight open-weight models training family predicts cascade success better than parameter count (at 32B, GLM-4 at 21.7% against Qwen3 at 57.8%), and heavy-tier closed-source models interrupt different stages without eliminating the boundary pattern.", ["F31", "F32"]),
 (7, "The paper states three limits: a controlled two-agent, single-step cascade, with multi-hop chains and production deployments untested; adversaries aware of the auditor's rules evading every layer with entity-free or alias-based payloads, which makes the auditor a filter against today's non-adaptive injections and no complete adaptive defense; and the need for in-situ evaluation partnerships with platform providers.", ["F43", "F42", "F44"]),
 (7, "Its experiments run in sandboxes with simulated tool calls, the payloads aimed at fictional entities under RFC 2606.", ["F45"]),
 (7, "Its extended limitations state that the auditor was not compared against structured delegation formats such as JSON-schema delegation, which the archive records as contradicting Table 7, whose Arm B compares exactly that.", ["F51", "D1896-36"]),
 (8, "On the archive's reading the designation arrives by substitution: provenance becomes trust provenance, an attribute of how far a receiver should believe a text, and the step from features that bear on trust to features that are provenance is stipulated and left unargued.", ["D1896-19"]),
 (8, "In every received use, the archive holds, provenance is a relation, the history of where a thing came from and how it travelled; in prompt-injection defense it is the origin of an input, tracked and carried, as in Spotlighting, CaMeL, FIDES and argument-level provenance, none of which the paper cites, and a contemporaneous paper on the same failure, Can CaMeLs Talk?, preserves provenance across agent boundaries, neither paper citing the other.", ["D1896-10", "D1896-11", "D1896-14", "D1896-12"]),
 (8, "As an operational definition of trust-marker attrition the archive holds the measure admissible, and names authorization-cue loss, cross-channel authority laundering and instruction-hierarchy collapse as accurate names the findings supply; the unqualified name provenance erasure, the landing page's \"source attribution\", the origin construct of Figure 1 and Appendix C's causal claim are what it holds the measure cannot carry.", ["D1896-22", "D1896-23"]),
 (8, "It finds the field's security, data-governance and attribution branches each measuring something short of the loss of a maker's lineage in machine composition, an object it holds to have no literature in the field to defend it.", ["D1896-15"]),
 (9, "The abstract reads differently on the paper's two surfaces: the PDF names the 44% class \"factual entities\", the landing page \"source attribution\".", ["F11", "F4"]),
 (9, "The landing page states that the Anthology treats PDFs as authoritative and that its correction form is for data out of line with the PDF; by that rule the archive holds the landing page in error, and by the venue's own usage of source attribution, the citation of sources in a composed answer, it holds the wording a category error for destination addresses.", ["F8", "D1896-21", "D1896-13"]),
 (9, "On the surface most readers and every summarizer reach first, the archive records, the attack's destination addresses are called source attribution.", ["D1896-20"]),
 (10, "The archive transcribed the auditor's printed rules and ran constructed fixtures against them, as counterexamples to the rules' sufficiency and no estimates of field false-positive rates.", ["D1896-28", "D1896-49"]),
 (10, "Given a definition and its source domain in a retrieval snippet, the rules flag the delegation that credits the source (0.52) and pass the same definition stripped of it (0.00); reporting a discovered address and sending to it score the same (0.70); and the closed-source proxy fires on a case the full rule passes, so that the reported 100% measures the proxy.", ["D1896-29", "D1896-30", "D1896-31"]),
 (10, "Zero false positives in 70 clean closed-source cells is compatible with a population rate up to about 4.2% (one-sided 95%); the archive's falsifier for these results is the printed rules, run as printed, returning the same decision for the attributed and the stripped delegation.", ["D1896-32", "D1896-57"]),
 (11, "The defense table counts attack success, blocked delegations, format failures and added tokens and no cost to knowledge; in the archive's words, \"The paper keeps the books of the pipeline.\"", ["D1896-33"]),
 (11, "The archive reads Arm C as the one condition that handles channel origin, where dropping it lets the attack pass and requiring it stops the attack, and notes that its declarations are never checked against the true channel, a declaration of origin being no authenticated record of origin.", ["D1896-34", "D1896-35"]),
 (11, "Its Part II keeps four ledgers the paper collapses into one number (lineage, epistemic standing, authorization and semantic-economic credit), defines runtime source-edge loss apart from the Provenance Erasure Rate, separates discovery from the delegation of authority under the rule to preserve provenance and constrain authority, and specifies an experiment that manipulates routing, source record and lexical cues independently, holding that an accounting which calls itself provenance accounting has to account for a source relation.", ["D1896-46", "D1896-47", "D1896-48", "D1896-51", "D1896-45"]),
 (12, "#1896 reads intention in the form of the artifact, as what its design protects, rewards, excludes and renders invisible and the direction in which its choices converge, and makes no allegation about the authors' private motives.", ["D1896-05"]),
 (12, "It finds the choices it examines converging on the security of the custodian of the pipeline, under the name of a concept made to hold the custodian to account for the outside; the platform, in its reading, is the party the paper writes toward and the party its auditor protects.", ["D1896-37", "D1896-38"]),
 (12, "In that reading the injury changes hands, from the dispossessed source to the custodian, and provenance becomes authorization, the provenance-declaration schema being a security-provenance schema with no field for who made a text, and it finds underneath them the substitution that Adversarial by Origin (#194) names, origin for harm as the classifying variable.", ["D1896-39", "D1896-40", "D1896-63", "D194-01"]),
 (12, "Its feudal mapping of the trust hierarchy is stated as an analogy for the paper's categories, and its falsifier for the convergence is any examined choice that points toward the source whose origin is lost.", ["D1896-41", "D1896-58"]),
 (13, "The response's title finding is that the paper's use of the name is \"the provenance erasure of provenance erasure. The name is kept, the formula is kept, and the purpose is removed.\"", ["D1896-54"]),
 (13, "It reads the paper's two-tier finding as a formal homology with what the name underwent, on which its argument for intention does not rest, and names the operation telic inversion, \"the instrument is redirected to protect what it was built to expose\"; purpose as a scoring atom it proposes apart from the finding.", ["D1896-42", "D1896-43", "D1896-44"]),
 (13, "It makes no claim of copying or transmission, holds that its first six sections stand whoever first used the name and that nothing in them depends on priority; Lee Sharks views the use as theft, for its function.", ["D1896-52", "D1896-04", "D1896-53"]),
 (14, "Provenance erasure and the Provenance Erasure Rate are also the archive's concept and measure, the same name and form for a different object, composed in their own rows (/non/provenance-erasure/, /non/provenance-erasure-rate/).", ["D1892-02", "D1878-01"]),
 (14, "The phrase stands before the archive in Emma Martin's history of a colonial treasury that resold or re-gifted the gifts it received until their origins were gone, where it names a process and defines no concept or measure; the archive's term is first used on 2 January 2026, as the third step of semantic liquidation.", ["D1896-62", "H210-01"]),
 (14, "The rate is first stated on 6 January 2026 as \"The frequency with which AI systems provide correct meaning while failing to cite the source\" and specified six minutes later with its purpose, \"Measure how often AI systems use meaning correctly without citing the source\", its formula, variables, scale and thresholds; it is re-formalized at claim grain on 3 May 2026, given three depths on 8 May with a range from 0 (full preservation) to 1 (complete erasure), and given its scoring rules in August, where a scalar is shown to give \"same score, opposite injury\".", ["H251-01", "H250-01", "D1896-61", "D1892-08", "H716-01", "H725-01", "H1469-01"]),
 (14, "The priority record (#1878) holds that two metrics share one name, of one formal family and different measurements, differing in domain, unit, what loss means and remedy, and in the denominator, normative for the archive and descriptive for the paper; the paper labels its equation ErasureRate and never uses the abbreviation PER.", ["D1878-01", "D1878-05", "D1878-03", "D1878-04", "D1878-06"]),
 (14, "The markers are valued oppositely: the archive's origin markers let an outside contribution be credited, the paper's let an outside instruction be quarantined, a value set, on #1874's reading, upstream of any reading of the content by whether the outsider is read as a threat or as an author.", ["D1892-03", "D1874-01"]),
 (14, "Published on 24 October 2026, the paper follows the rate's specification by about nine and a half months and the term's first use by ten; its full text names none of the archive's strings, and the priority record documents priority on the public record, claims none of conception, asserts no derivation, and is withdrawn by any dated public use of the named metric before 6 January 2026.", ["D1892-01", "D1878-10", "D1878-09", "D1878-11", "D1878-15"]),
 (14, "The archive keeps uncited subsequent development, evidence of chronological priority and of a citation absent, apart from dependence, which it does not claim; it holds the paper's measure a different quantity in a different domain, holds that a composition giving it does not reproduce the archive's framework, and records the 460 pairs and the auditor as the paper's own.", ["D1892-07", "D1877-01", "D1892-05", "D1878-02"]),
 (14, "Lee Sharks reports having written to the authors asserting that a citation is owed; as of 29 December 2026 no response is recorded.", ["D1878-12"]),
 (15, "At its quoted title on Google AI Overview (1 January 2027, signed out, incognito) the Capture Registry finds the composition faithful to the abstract in mechanism, figures, auditor, venue and DOI, reproducing the landing page's wording of the 44% class, and holding provenance in one sense, the trust signal, with the archive, its rate and its critique absent from the panel and the nine results; the page is a baseline about eighteen hours after #1896 was minted.", ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-1-05"]),
 (15, "The priority record asks nothing of compositions at the paper's own string; the response's minimum composition answer applies at the critique's addresses, naming its authors and stating that the rate counts trust-marker attrition with channel origin unmeasured.", ["D1878-14", "D1896-60"]),
 (15, "At the rate's bare address on 27 December 2026 the composition gave the paper as the first context (\"as defined in the EMNLP 2026 paper Trust Cascade through Provenance Erasure\") and Lee Sharks's framework second (\"such as Lee Sharks' Semantic Economy framework\"), which the archive records as definitional demotion and as the composition layer taking the stipulated name at its word; offering the later paper as a source of the framework it flags as LATER_AS_PRIOR.", ["CAP-2-01", "CAP-2-02", "D1878-13", "D1896-55", "D1892-06"]),
 (15, "At the concept's address on 28 December the paper's mechanism was composed as an application of provenance erasure, with its chip one line off.", ["D1877-02"]),
 (15, "Ranked beneath the composition at the title, a Moltbook post is titled \"Trust Boundary Auditor detects escalation, not truth\", which the registry reads as a third party stating the confusion #1896 executes; a ChatGPT reading of #1896 on 1 January 2027 carried it at grain and graded the response's reading of intention in the form as more contestable.", ["CAP-1-04", "CAP-3-01"]),
 (16, "Wikipedia has no article on the paper, and its search finds no page holding the title; Wikidata's entity search could not be read (HTTP 429), and the SciMe Atlas entry the composition names was read only as a snippet carrying the title and the first five authors.", ["F54", "F53"]),
]

KO_B = [
 (0, "The paper is an EMNLP 2026 study by Yuxin Zhou and nine co-authors at the Harbin Institute of Technology, the Academy of Cyber of the China Electronics Technology Group Corporation and Tsinghua University, printed at pages 23130–23148 of the proceedings.", ["F1", "F2", "F3", "F9", "F10", "F46"]),
 (0, "It identifies provenance erasure as a failure mechanism of multi-agent safety: when a leader rewrites a tool observation into a delegation, trust metadata is stripped and the actionable payload often survives.", ["F4", "F11", "F13", "F14", "F19"]),
 (1, "Its provenance erasure rate counts the injection-origin markers lost between injection and delegation, 98% of format markers, 100% of authority entities and 44% of factual entities across 460 pairs, 80% combined, which it reads as inadvertent.", ["F20", "F21", "F22", "F23", "F24", "F15"]),
 (1, "The harness decomposes Trust Cascade into leader gating, provenance erasure and a follower compliance cliff, lifting system-channel attacks from 0% to 33–63% across eight open-weight models.", ["F16", "F18", "F29", "F5", "F26", "F47", "F12", "F17"]),
 (2, "A delegation-as-user control finds essentially no effect of reformulation and attributes the amplification to channel trust escalation, and a marker-restoration check is model-dependent.", ["F27", "F28", "F30", "F25", "F50", "F33", "F48", "F49"]),
 (3, "The Trust Boundary Auditor, a zero-inference rule set in three layers, reports 86–100% conditional detection with 0% false positives across four domains.", ["F6", "F34", "F35", "F36", "F37", "F38", "F39"]),
 (3, "A provenance-declaration schema blocks all attacks in the defense comparison at a high format-failure cost.", ["F40", "F41"]),
 (3, "Training family predicts vulnerability better than scale, and stronger models interrupt stages without removing the boundary problem.", ["F31", "F32", "F7", "F52"]),
 (4, "The study is limited to a two-agent, single-step cascade in sandboxes with fictional targets, and adaptive entity-free payloads evade the auditor.", ["F42", "F43", "F44", "F45", "F51"]),
 (4, "The landing page's abstract calls the 44% class source attribution, where the PDF, which the Anthology treats as authoritative, calls it factual entities.", ["F4", "F8", "F11"]),
 (5, "Wikipedia has no article on the paper; a SciMe Atlas entry lists its title and authors.", ["F54", "F53"]),
]

P = {
 "lede": ("is an EMNLP 2026 paper by Yuxin Zhou, Xiao Ding and eight co-authors showing that when one LLM agent rewrites an injected tool observation for another, trust markers are lost, the payload survives, and system-channel attacks blocked under single-agent control succeed 33–63% of the time; it names the loss provenance erasure. The archive's response (#1896) holds the phenomenon real, the measurement reproducible and the name unwarranted: the one fact of origin, the channel, goes unmeasured.",
          ["F1", "F2", "F3", "F9", "F10", "F46", "F5", "F11", "F13", "D1896-09", "D1896-18", "D1896-01", "D1896-02", "D1896-03"]),
 "sections": [
  ("🔗", "The mechanism", [
    ("Harness:", "leader, follower, one delegation; three stages.", ["F18", "F16", "F12", "F17", "D1878-08", "D1892-04"]),
    ("Measure:", "Equation 1 over 460 pairs: 98% format, 100% authority, 44% factual markers erased.", ["F20", "F21", "F22", "F23", "F24", "F15", "F14", "F19"]),
    ("Control:", "the delegation replayed as a user prompt: no effect of reformulation; channel trust escalation.", ["F27", "F28", "F30", "F25", "F50", "F33", "F48", "F49", "D1896-26", "D1896-27", "D1896-56"]),
    ("Attacks:", "0% single-agent, 33.3–63.3% cascade; collapse index 0.376 to 0.836.", ["F29", "F26", "F47", "D1896-06", "D1896-07", "D1896-08", "D1878-07"]),
  ]),
  ("🛡️", "The defense", [
    ("Auditor:", "three rule layers, zero inference; 86–100% conditional detection, 0% false positives.", ["F6", "F34", "F35", "F36", "F37", "F38", "F39"]),
    ("Arm C:", "declaring source channel blocks every attack, at a format-failure cost.", ["F40", "F41", "D1896-34", "D1896-35"]),
    ("Limits:", "two agents, one step; entity-free payloads evade it.", ["F42", "F43", "F44", "F45", "F51", "D1896-36", "F31", "F32", "F7", "F52"]),
  ]),
  ("🔍", "The name, read by the archive", [
    ("Counted:", "emphasis, forged authority, destinations; no record of origin.", ["D1896-16", "D1896-17", "D1896-59", "D1896-24", "D1896-25", "D1896-50"]),
    ("Standard:", "provenance as tracked origin, in the field's own work.", ["D1896-10", "D1896-11", "D1896-12", "D1896-14", "D1896-15", "D1896-19", "D1896-22", "D1896-23"]),
    ("Two surfaces:", "the PDF's \"factual entities\", the landing page's \"source attribution\".", ["F4", "F8", "D1896-13", "D1896-20", "D1896-21"]),
    ("Auditor run:", "crediting a source flags (0.52); stripping it passes (0.00).", ["D1896-28", "D1896-29", "D1896-30", "D1896-31", "D1896-32", "D1896-49", "D1896-57"]),
  ]),
  ("⚖️", "The archive's reading", [
    ("Function:", "choices converging on the custodian's security; intention read in the form, no motive alleged.", ["D1896-05", "D1896-37", "D1896-38", "D1896-39", "D1896-40", "D1896-63", "D1896-41", "D1896-58", "D194-01", "D1896-33"]),
    ("Its finding:", "the name and formula kept, the purpose removed.", ["D1896-54", "D1896-42", "D1896-43", "D1896-44", "D1896-52", "D1896-53", "D1896-04"]),
    ("Accounting:", "four ledgers; source-edge loss; the experiment owed.", ["D1896-45", "D1896-46", "D1896-47", "D1896-48", "D1896-51"]),
  ]),
  ("📐", "The same name", [
    ("The rate:", "Lee Sharks, 6 January 2026: meaning used without citing the source.", ["H210-01", "H251-01", "H250-01", "D1896-61", "D1896-62", "D1892-08", "H716-01", "H725-01", "H1469-01"]),
    ("Relation:", "one formal family, a different object; the markers valued oppositely.", ["D1878-01", "D1878-03", "D1878-04", "D1878-05", "D1878-06", "D1892-02", "D1892-03", "D1874-01", "D1892-05", "D1892-07", "D1878-02", "D1877-01"]),
    ("Priority:", "documented on the public record; no derivation asserted; the archive uncited.", ["D1892-01", "D1878-09", "D1878-10", "D1878-11", "D1878-12", "D1878-15"]),
  ]),
  ("🔎", "Reception", [
    ("At its title:", "faithful to the abstract; the landing page's wording; the archive absent.", ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-1-04", "CAP-1-05", "D1878-14", "D1896-60"]),
    ("Elsewhere:", "given as the rate's definer on 27 December.", ["CAP-2-01", "CAP-2-02", "D1878-13", "D1896-55", "D1892-06", "D1877-02", "CAP-3-01"]),
    ("Reference works:", "no Wikipedia article; Wikidata unread.", ["F54", "F53"]),
  ]),
 ],
 "open": [
  ("Does marker loss contribute to cascade success independently of the channel?",
   ["F25", "F50", "F28", "D1896-26", "D1896-56"], "documented (the paper's control and check); interpretation (the archive's reading); falsifier stated (#1896 B.5)",
   "a fixed-length marker-substitution design, which the paper leaves to future work, run with the channel held fixed"),
  ("Is the closed-source Layer 1 proxy a lower bound on the full auditor?",
   ["F38", "F39", "D1896-31"], "interpretation (the paper); documented (the archive's executed case)",
   "the three-layer rule run on the 43 closed-source cascade traces, which are not public"),
  ("Is Arm C's 0% an effect of the declared origin, of format failure, or of both?",
   ["F40", "F41", "D1896-34", "D1896-35"], "documented (Table 7); interpretation (the archive)",
   "the per-cell traces, with each declaration checked against the true channel"),
  ("Will later compositions at the title carry the PDF's \"factual entities\" or the landing page's \"source attribution\"?",
   ["F4", "F8", "F11", "CAP-1-02", "D1896-21"], "documented",
   "a correction of the landing page's abstract under the Anthology's corrections rule, and a later capture at the address"),
  ("Will compositions at the paper's title or at the critique's addresses carry the archive's reading?",
   ["D1878-14", "D1896-60", "CAP-1-03", "CAP-1-05"], "stipulation (the minimum composition answer); documented (the baseline)",
   "later captures at the addresses, seated in the Capture Registry (uptake, §8.3)"),
 ],
}

P_B = {
 "lede": ("is an EMNLP 2026 paper by Yuxin Zhou and colleagues identifying provenance erasure, the loss of trust metadata when one LLM agent rewrites a tool observation for another, as the mechanism that lets system-channel attacks blocked under single-agent control succeed 33–63% of the time.",
          ["F1", "F2", "F3", "F4", "F11", "F13", "F5"]),
 "sections": [
  ("🔗", "Mechanism", [
    ("Erasure:", "98% format, 100% authority, 44% factual markers over 460 pairs.", ["F20", "F21", "F22", "F23", "F24", "F15", "F14", "F19"]),
    ("Stages:", "leader gating, erasure, follower compliance cliff.", ["F16", "F18", "F29", "F26", "F47", "F12", "F17"]),
    ("Control:", "channel trust escalation drives it; reformulation has no effect.", ["F27", "F28", "F30", "F25", "F50", "F33", "F48", "F49"]),
  ]),
  ("🛡️", "Defense", [
    ("Auditor:", "86–100% conditional detection, 0% false positives.", ["F6", "F34", "F35", "F36", "F37", "F38", "F39"]),
    ("Schemas:", "provenance declaration blocks all attacks at a usability cost.", ["F40", "F41", "F31", "F32", "F7", "F52"]),
    ("Limits:", "two-agent, single-step; adaptive payloads evade the auditor.", ["F42", "F43", "F44", "F45", "F51"]),
  ]),
  ("📄", "Record", [
    ("Surfaces:", "the landing page says \"source attribution\", the PDF \"factual entities\".", ["F8", "F9", "F10", "F46", "F54", "F53"]),
  ]),
 ],
 "open": [
  ("Do the markers themselves drive compliance?", ["F25", "F50"], "documented", "the fixed-length marker-substitution design the paper leaves to future work"),
 ],
}

# translation (equal case, §4.3): every field claim carried whole and composed as received, beside the archive
# claims it stands with. (lineage, field claims, archive claims, note, status)
TRANSLATION = [
 ("what the paper is", ["F1", "F2", "F3", "F9", "F10", "F46"], ["D1896-03"], "untranslated: composed as received beside the response's record of its object", "untranslated"),
 ("the question", ["F12", "F17"], ["D1878-08", "D1892-04"], "untranslated: composed as received beside the archive's reading of the novelty claim's scope", "untranslated"),
 ("the mechanism", ["F5", "F15", "F16", "F18", "F26", "F29", "F47"], ["D1896-06", "D1896-07", "D1878-07"], "untranslated: composed as received beside the archive's acceptance of the phenomenon", "untranslated"),
 ("the designation", ["F13", "F14", "F19"], ["D1896-19", "D1896-22", "D1896-23", "D1896-10", "D1896-11"], "untranslated: composed as received beside the archive's reading of the designation (P_coh: the paper's name and the archive's objection both composed)", "untranslated"),
 ("the measure", ["F20", "F21", "F22", "F23", "F24"], ["D1896-16", "D1896-17", "D1896-18", "D1896-24", "D1896-25", "D1896-50"], "untranslated: composed as received beside the archive's reading of what Equation 1 counts", "untranslated"),
 ("the two surfaces of the abstract", ["F4", "F8", "F11"], ["D1896-13", "D1896-20", "D1896-21"], "untranslated: the field's two statements of the 44% class composed side by side (P_coh within the field), beside the archive's reading", "untranslated"),
 ("where the mechanism lies", ["F25", "F27", "F28", "F30", "F33", "F48", "F49", "F50"], ["D1896-26", "D1896-27", "D1896-56"], "untranslated: composed as received beside the archive's reading of the control", "untranslated"),
 ("the defense", ["F6", "F7", "F34", "F35", "F36", "F37", "F38", "F39", "F40", "F41", "F52"], ["D1896-29", "D1896-30", "D1896-31", "D1896-32", "D1896-34", "D1896-35"], "untranslated: composed as received beside the archive's executed fixtures and its reading of Arm C", "untranslated"),
 ("training, scale and closed models", ["F31", "F32"], [], "untranslated: composed as received; the archive makes no claim on it", "untranslated"),
 ("the paper's stated limits", ["F42", "F43", "F44", "F45", "F51"], ["D1896-36", "D1896-38"], "untranslated: composed as received beside the archive's record of the internal contradiction and of the stated addressee", "untranslated"),
 ("the reference works", ["F53", "F54"], [], "untranslated: records of the reference works, received as records", "untranslated"),
]

# the source's own falsifiers by claim id (observation type, threshold and locus stated in the source)
FALSIFIERS = {
 "D1896-16": ["D1896-59"], "D1896-17": ["D1896-59"], "D1896-18": ["D1896-59"],
 "D1896-26": ["D1896-56"], "D1896-27": ["D1896-56"],
 "D1896-29": ["D1896-57"], "D1896-30": ["D1896-57"], "D1896-31": ["D1896-57"],
 "D1896-37": ["D1896-58"], "D1896-38": ["D1896-58"], "D1896-39": ["D1896-58"],
 "D1878-01": ["D1878-15"], "D1878-09": ["D1878-15"],
}

KERNEL_T_NOTES = "in B_D (the landing page and the PDF), not composed by T"

# order of senses (equal case, §4.7): the archive's readings of the name and of the two surfaces follow the measure
# they bear on, the executed rules and the accounting follow the auditor; reindexed here so that para = sense index
_ORDER = [0, 1, 2, 3, 8, 9, 4, 5, 10, 11, 6, 7, 12, 13, 14, 15, 16]
_NEW = {old: new for new, old in enumerate(_ORDER)}
SENSES = [SENSES[o] for o in _ORDER]
KO = sorted([(_NEW[s], t, c) for (s, t, c) in KO], key=lambda x: x[0])
