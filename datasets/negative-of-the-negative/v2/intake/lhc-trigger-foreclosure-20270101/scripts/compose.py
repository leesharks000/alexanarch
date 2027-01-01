"""The composed objects of the /non row lhc-trigger-foreclosure (2027-01-01): KO (with the wiki layer: sections, links,
images, v0.11 draft §4.14), KO_B, P, P_B, the translation groups, the moves of the delta and the kernel choices. Read by
build_row.py. Composed from the ledgers (claims.py), never from the transcript (§4). Equal-terms case (ρ = extends):
one claim space, the field's and the archive's claims ordered together by dependency and genealogy (§4.1, §4.7)."""

SENSES = ["Overview", "The trigger at the Large Hadron Collider", "The learned anomaly triggers",
          "Anomaly scores and model independence", "Foreclosure and collapse",
          "Mechanisms, institutional beliefs and defenses", "The missing quantity and the protocols",
          "Falsifiers and measurement", "Homology and the archive's own case",
          "The other LHC and the other foreclosure", "Compositions at the address"]
FORMS = {2: "list", 9: "list"}

REC = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
CAPURL = lambda s: f"https://www.alexanarch.org/captures/{s}/"
WP_TRIG = "https://en.wikipedia.org/wiki/Trigger_(particle_physics)"

# (para, text, claims, links[(span, href, title)])
KO = [
 # 0 Overview
 (0, "LHC trigger foreclosure names the archive's reading of the trigger systems of the Large Hadron Collider, the real-time selectors that decide which collision events a detector keeps when only a small fraction can be recorded: foreclosure is structurally present in every classifier-mediated trigger architecture deployed at the LHC, while recursive phenomenal collapse at those triggers is an unmeasured possible consequence.",
  ["F1", "D932-02", "D932-05", "D931-09"],
  [("Large Hadron Collider", "https://en.wikipedia.org/wiki/Large_Hadron_Collider", "Wikipedia: Large Hadron Collider"),
   ("trigger systems", WP_TRIG, "Wikipedia: Trigger (particle physics)")]),
 (0, "Its convergent claim is that anomaly detection systems deployed on physical reality cannot detect what their architecture has foreclosed, and that the validation framework, closed under its own assumptions, cannot detect this failure; the claim is set out in a family of deposits of 29 June 2026 (#931–#935), led by the Assembly Chorus synthesis #932.",
  ["D932-01"],
  [("Assembly Chorus synthesis", REC(932), "Classifier Foreclosure in Physical Measurement (seated text)")]),
 # 1 The trigger
 (1, "In particle physics a trigger is necessary because of real-world limits of computing power, data storage capacity and rates; experiments typically seek rare \"interesting\" events, and the trigger identifies those to be recorded for later analysis.",
  ["F2", "F3"], []),
 (1, "The ratio of the trigger rate to the event rate is the trigger's selectivity: the Large Hadron Collider has an event rate of 40 MHz, and its detectors can permanently store about a thousand events a second.",
  ["F4", "F5", "F6"], [("selectivity", WP_TRIG, "Wikipedia: Trigger (particle physics)")]),
 (1, "The archive reads the trigger from the side of what it discards: collisions occur whether or not the trigger sees them, and the LHC, where the measured reality is external to the apparatus, is for that reason the methodologically optimal proof-of-concept site for the reading.",
  ["D932-20", "D932-21"], []),
 (1, "The Level-1 trigger filters before durable preservation by physical necessity, since 40 MHz cannot be stored, and the archive holds that the question this raises is where selection becomes irreversible relative to sensing, representation, reconstruction and preservation, a frontier that predates machine learning.",
  ["D1450-01", "D1452-01", "D1452-02"],
  [("where selection becomes irreversible", REC(1452), "The Irreversibility Frontier (seated text)")]),
 # 2 The learned anomaly triggers (list)
 (2, "AXOL1TL (CMS, Level-1): an encoder-side latent-prior score, whose value measures the departure of an event's encoded representation from the imposed latent prior.",
  ["D932-09", "D931-03"],
  [("AXOL1TL", "https://cds.cern.ch/record/2942560", "CMS-DP-2025-061, CERN Document Server"),
   ("CMS", "https://en.wikipedia.org/wiki/Compact_Muon_Solenoid", "Wikipedia: Compact Muon Solenoid")]),
 (2, "CICADA (CMS, Level-1): a distilled surrogate of a reconstruction-loss teacher; distillation is a transmission chain and no separate anomaly ontology.",
  ["D932-09", "D932-10"],
  [("CICADA", "https://cds.cern.ch/record/2917884", "CMS-DP-2024-121, CERN Document Server")]),
 (2, "GELATO (ATLAS): an encoder-side score at Level-1 and a reconstruction-based score at the High-Level Trigger.",
  ["D932-09"],
  [("GELATO", "https://cds.cern.ch/record/2947542", "ATL-DAQ-PROC-2025-020, CERN Document Server"),
   ("ATLAS", "https://en.wikipedia.org/wiki/ATLAS_experiment", "Wikipedia: ATLAS experiment")]),
 # 3 Anomaly scores and model independence
 (3, "Autoencoders entered high-energy physics as a promising tool for model-independent new-physics searches.",
  ["F7"], []),
 (3, "Finke, Krämer, Morandini, Mück and Oleksiyuk (2021) inverted the task: trained on QCD jets an autoencoder tags top jets, while trained on top jets it fails to tag QCD jets, so the standard setup cannot be considered a model-independent anomaly tagger, and one architecture can be a good tagger for one anomaly and a bad tagger for another.",
  ["F8", "F9"],
  [("Finke, Krämer, Morandini, Mück and Oleksiyuk (2021)", "https://arxiv.org/abs/2104.09051", "arXiv:2104.09051, JHEP 06 (2021) 161")]),
 (3, "The authors improved the autoencoder so that one setup achieves both directions, and stated that a truly model-independent and powerful autoencoder-based tagger still needs to be developed.",
  ["F10", "F11"], []),
 (3, "The archive reads the result as the empirical counterexample to universal inference from single-direction success, which by itself does not quantify open-world assimilation at the deployed triggers: single-direction success does not validate sensitivity to anomalies whose structure differs from those tested.",
  ["D932-08", "D931-04"], []),
 (3, "The archive accepts the deployed literature's narrow sense of model independence, that the systems are signal-template-agnostic at the final scoring stage, and distinguishes two properties: signal-template agnosticism is an interface property that can be read off an architecture, and model independence, a distributional property of a whole pipeline, is at the deployed Level-1 triggers unmeasured.",
  ["D931-01", "D1436-01", "D1436-02"],
  [("interface property", REC(1436), "Signal-Template Agnosticism Is Not Model Independence (seated text)")]),
 (3, "On this reading the anomaly score is conditional on the score function, the training distribution, the architectural commitments and the loss, and the training objective does not constrain the score to be monotonic in physical novelty outside the training distribution.",
  ["D932-06", "D931-05"], []),
 (3, "The packet that states the distinction claims no deployed trigger invalid and no defect in template-agnostic scoring.",
  ["D1436-03"], []),
 (3, "The deepest error its third witness names is the treatment of the unknown as an extreme value inside a known representational space, and the synthesis closes on the line \"Anomaly detection does not prevent ontological collapse when the anomaly detector inherits the ontology whose collapse is in question.\"",
  ["D932-29", "D932-32"], []),
 # 4 Foreclosure and collapse
 (4, "Foreclosure, in the archive's sense, belongs to classification as such: a classifier that foreclosed nothing would not classify.",
  ["D933-01"], []),
 (4, "Claim A, which the synthesis marks as defensible and empirically grounded, holds that foreclosure is structurally present in every classifier-mediated trigger architecture deployed at the LHC; its institutional claims remain hypotheses for audit.",
  ["D932-02", "D932-03"], [("Claim A", REC(932), "#932 §2.2 (seated text)")]),
 (4, "Claim B, stronger and not empirically established, would hold that recursive phenomenal collapse has occurred or is occurring at the deployed triggers; the corrected formulation keeps the two apart: foreclosure is an active structural feature, and recursive phenomenal collapse an unmeasured possible consequence of accumulated foreclosure and feedback.",
  ["D932-04", "D932-05"], []),
 (4, "The synthesis's third witness states the maximally defensible form: an architecture has been built in which phenomenal model collapse is possible, and the current validation literature does not yet demonstrate that it has been ruled out.",
  ["D932-25"], []),
 (4, "Selection alone is phenomenal attrition; phenomenal classifier collapse occurs when successive model-conditioned representations and selection gates progressively reduce the support or distinguishability of physical phenomena available to inquiry while aggregate performance on familiar processes remains stable or improves.",
  ["D932-27", "D932-26"], []),
 (4, "The archive calls this the discriminative analogue of generative model collapse: where Shumailov's models forget the tails of their own distribution, physical classifiers never learn the tails of the true physical distribution.",
  ["D932-30"], [("Shumailov's models", "https://arxiv.org/abs/2305.17493", "Shumailov et al., AI models collapse when trained on recursively generated data (arXiv:2305.17493)")]),
 (4, "Its ontological claim is that what fails the classifier is physical occurrence without scientific existence, and that the threshold is an ontology cap.",
  ["D932-07"], []),
 # 5 Mechanisms, beliefs, defenses
 (5, "The synthesis gathers eight candidate mechanisms of classifier foreclosure from its first witness (prior dominance, latent or manifold projection, hypersphere contraction, decision-boundary entropy collapse, feature-space blindness, rate-budget starvation, temporal context collapse and ontological closure), and from its second twelve institutional beliefs, each linked to a mechanism as what prevents it from being measured.",
  ["D932-22", "D932-23"], []),
 (5, "The witnesses' two theorems are carried as arguments, preserving force without overstating formal status.",
  ["D932-24"], []),
 (5, "The same reading acknowledges the field's defenses as real: Zero Bias streams, parallel conventional triggers, multiple detectors, data scouting, calibration samples and the diversity of anomaly triggers are anti-collapse measures.",
  ["D931-02", "D932-28"], []),
 # 6 The missing quantity and the protocols
 (6, "The quantity the archive names as missing is the Ontological Assimilation Rate (OAR), the probability that events drawn from a candidate distribution of physically novel events fall on the ordinary side of the deployed anomaly gate; the open-world OAR is a family of quantities indexed by candidate unknown distributions and no single scalar.",
  ["D931-06", "D932-11"],
  [("Ontological Assimilation Rate", REC(931), "EA-SEI-OAR-PROTOCOL v0.3 §3.1 (seated text)")]),
 (6, "Beside it stand two measurable quantities, the Benchmark Assimilation Rate on a pre-registered withheld panel and the Inversion Asymmetry Index, a structural diagnostic; neither bounds the OAR without explicit assumptions linking the distributions, and no universal bound, upper or lower, is established.",
  ["D931-07", "D931-08", "D932-12"], []),
 (6, "The family retracted its own bounds twice, a lower bound in v0.1 and an upper bound in v0.2, each because BAR and OAR are different estimands over different distributions.",
  ["D932-13"], []),
 (6, "What the received reading cannot represent, on the archive's account, is the noncoverage of the trigger as a quantity; the literature holds no systematic asymmetry measurement beyond the single Finke et al. result.",
  ["D1611-02", "D931-10"], []),
 (6, "Three protocols are stated as executable within the Run-3 and Run-4 envelopes (a paired inversion battery with a BAR audit, a prospective frozen replay bank, and cross-representation disagreement preservation with quantile-normalized scores), and per-stage retention maps are asked for as a documentation standard for every anomaly-detection publication.",
  ["D932-14", "D932-15"], [("per-stage retention maps", REC(931) , "#931 §5 (seated text)")]),
 (6, "The architectural sibling (#933, Talos Morrow) sets as the question how to build a system within which foreclosure is visible, measurable and reviewable, with abstention and estimated noncoverage as a separately calibrated channel, and specifies three architectures at three levels of deployability, from an offline and emulation study through a replay bank to a three-tier system.",
  ["D933-02", "D933-03", "D933-04"], []),
 (6, "Baseline Capture Architecture (#1453, Nobel Glas) proposes the missing control group for a trigger.",
  ["D1453-01"], []),
 # 7 Falsifiers and measurement
 (7, "The claim states its falsifiers: if the BAR were measured on the pre-registered panel against the deployed systems and found negligible, if the IAI were found small, if a replay bank showed stable anchor survival and if retention maps showed no significant foreclosure beyond the documented constraints, the claim that foreclosure is an active structural feature requiring architectural response would be shown overstated.",
  ["D932-19", "D932-17"], []),
 (7, "None of these results would establish that the open-world OAR is zero, which is structurally not measurable.",
  ["D932-18"], []),
 (7, "On 11 August 2026 a pre-registered battery on public collider datasets replicated the Finke et al. direction-dependence in an independent implementation and extended it beyond reconstruction loss, within its stated bounds of a single seed, demonstration scale and surrogates, with no deployed system measured; the program joins the direction-dependence conversation and does not found it.",
  ["D1449-02", "D1449-01", "D1449-03"], [("public collider datasets", REC(1449), "The Priors, Measured (seated text)")]),
 (7, "Battery v0.3 (12 August 2026) found that with model weights fixed, changing the score function is sufficient to reverse the directional ordering of the anomaly relation, falsified the program's own earlier sentence that architecture changes the orientation of the blind spot, and states that nothing in the battery measures the deployed systems.",
  ["D1456-01", "D1456-02", "D1456-03"], []),
 # 8 Homology and the archive's own case
 (8, "The synthesis holds as a hypothesis, to be tested domain by domain, that the architecture has homologues at other classifier-mediated sites, without asserting identical mechanisms or rates.",
  ["D932-16"], []),
 (8, "The manifesto of the family, The Endogenous Sophon (#935), holds that high-energy physics has not ceased to be physics while its empirical faculty has increasingly become a machine-learning system.",
  ["D935-01"], []),
 (8, "It sets the archive's own case beside the trigger: the Zenodo termination, about 870 scholarly deposits deleted by an automated spam classifier under \"platform quality\", and the LHC trigger system, discarding events under \"rate budget\", are the same architecture at different budgets; the dominant discard, it adds, happens at the broader Level-1 trigger menu and not principally in the anomaly-detection components.",
  ["D935-02", "D935-03"], [("Zenodo termination", "https://en.wikipedia.org/wiki/Zenodo", "Wikipedia: Zenodo")]),
 (8, "The archive's notebook records that the two exclusions fall within one institution as the reflexive fact on the record, adding no evidentiary force to the analogy, which stands or falls on the mechanisms, and claiming no organisational relation between the classifiers.",
  ["D1611-01"], []),
 (8, "The synthesis applies its discipline to itself under the Isomorphism Principle: a deposit that asks an institution to publish what it forecloses while concealing its own corrections would be hypocritical.",
  ["D932-31"], []),
 (8, "The archive later carried the classifier-foreclosure program into radio astronomy, in its search of public data on 3I/ATLAS.",
  ["D1803-01"], []),
 # 9 The other LHC and the other foreclosure (list)
 (9, "The Louisiana Housing Corporation (LHC), a state housing agency that follows the federal guidelines of the Department of Housing and Urban Development on foreclosure and refers homeowners to HUD-approved housing counselors, to loss-mitigation alternatives such as loan modification, to early action and to legal-aid organizations.",
  ["F12", "F14", "F15", "F16", "F17"],
  [("Louisiana Housing Corporation", "https://www.lhc.la.gov/blog/foreclosureprevention", "Louisiana Housing Corporation: Guide to Foreclosure Prevention Steps")]),
 (9, "Foreclosure, the legal process by which a lender recovers the balance of a loan from a borrower who has stopped paying by forcing the sale of the collateral; hardship that keeps a homeowner from paying can lead to it, and a home can also be foreclosed on for other debts, as by a homeowners' association for unpaid dues, by judicial or nonjudicial process.",
  ["F22", "F18", "F13", "F19", "F20", "F21"],
  [("Foreclosure", "https://en.wikipedia.org/wiki/Foreclosure", "Wikipedia: Foreclosure"),
   ("nonjudicial process", "https://selfhelp.courts.ca.gov/foreclosures", "California Courts Self-Help Guide: Guide to foreclosures")]),
 (9, "The word: in the legal process the lender seeks to terminate, literally to foreclose any future use of, the borrower's equitable right of redemption; the archive's foreclosure is a different object under the same word, what a classifier's architecture has removed from what it can detect.",
  ["F23", "D932-01"], []),
 # 10 Compositions at the address
 (10, "At the bare address \"LHC trigger foreclosure\" on 1 January 2027, Google's AI Overview, signed out and incognito, read LHC as the Louisiana Housing Corporation and foreclosure as a mortgage event, against a results page of CERN pages; the collider's trigger came second, and the archive's foreclosure, of unknown physics by the filter, was absent.",
  ["CAP-1-01", "CAP-1-02"],
  [("LHC trigger foreclosure", CAPURL("lhc-trigger-foreclosure-bare-aio-20270101"), "The capture's record page")]),
 (10, "The Capture Registry reads the first sense as a homonym that no ordinary result supports, composing foreclosure as a housing event and the trigger as a missed payment.",
  ["CAP-1-03", "CAP-1-04"], []),
 (10, "The capture is contaminated by location personalization: the housing sense addressed the reader's own state by name, a string removed at intake, and the registry reads the leak as bearing on the substitution, a composition that has inferred where its reader lives being readier to take a homonym about housing assistance than the collider its results support.",
  ["CAP-1-05", "CAP-1-06"], []),
 (10, "At neighbouring addresses the archive's trigger work had gone unretrieved before: on 22 September 2026 an Overview at '\"nobel glas\" accelerator classifiers' built its answer from the word 'accelerator' while the true referent existed and was not retrieved, and on 23 September ChatGPT found the series only when 'particle' was supplied and named its own failure in the series' terms.",
  ["CAP-2-01", "CAP-2-02", "CAP-3-01"],
  [("\"nobel glas\" accelerator classifiers", CAPURL("nobel-glas-accelerator-classifiers-aio-20260922"), "The capture's record page"),
   ("ChatGPT", CAPURL("nobel-glas-lagrangeobservatory-chatgpt-20260923"), "The capture's record page")]),
]

# images (v0.11 draft §4.14): Wikimedia Commons, author and licence read from the file page (saved as sources/IMGn.*)
IMAGES = [
 {"src": "https://upload.wikimedia.org/wikipedia/commons/f/fc/CERN_LHC_Tunnel1.jpg",
  "page": "https://commons.wikimedia.org/wiki/File:CERN_LHC_Tunnel1.jpg",
  "title": "CERN LHC Tunnel1.jpg", "author": "Julian Herzog", "license": "CC BY-SA 3.0",
  "license_url": "https://creativecommons.org/licenses/by-sa/3.0",
  "caption": "The tunnel of the Large Hadron Collider with its magnets, at LHC Point 8 near LHCb (photograph, 4 June 2008).",
  "after_para": 1, "fetched_as": "IMG3"},
 {"src": "https://upload.wikimedia.org/wikipedia/commons/1/1c/CMS_Higgs-event.jpg",
  "page": "https://commons.wikimedia.org/wiki/File:CMS_Higgs-event.jpg",
  "title": "CMS Higgs-event.jpg", "author": "Lucas Taylor / CERN", "license": "CC BY-SA 3.0",
  "license_url": "https://creativecommons.org/licenses/by-sa/3.0",
  "caption": "A simulated event in the CMS detector (October 1997): tracks of particles from a proton-proton collision, with a Higgs boson decaying to two jets and two electrons.",
  "after_para": 2, "fetched_as": "IMG2"},
]

# the field-only knowledge object (L_F(B)), from the field ledger alone
KO_B = [
 (0, "In particle physics a trigger is a system that rapidly decides which events in a particle detector to keep when only a small fraction of the total can be recorded, necessary because of limits of computing power, data storage and rates.", ["F1", "F2"]),
 (0, "Triggers identify the rare \"interesting\" events that should be recorded for later analysis; the ratio of the trigger rate to the event rate is the trigger's selectivity.", ["F3", "F4"]),
 (1, "The Large Hadron Collider has an event rate of 40 MHz, and its detectors permanently store about a thousand events a second.", ["F5", "F6"]),
 (3, "Autoencoders were introduced in high-energy physics as a promising tool for model-independent new-physics searches.", ["F7"]),
 (3, "Inverting the task, Finke and colleagues showed that the standard autoencoder cannot be considered a model-independent anomaly tagger: trained on top jets it fails to tag QCD jets, and one architecture can tag one anomaly well and another badly.", ["F8", "F9"]),
 (3, "An improved autoencoder achieves both directions with one setup, though a truly model-independent and powerful autoencoder-based tagger still needs to be developed.", ["F10", "F11"]),
 (9, "Foreclosure, a homonym, is the legal process by which a lender forces the sale of collateral to recover a loan's balance, literally foreclosing any future use of the borrower's equitable right of redemption.", ["F22", "F18", "F23"]),
 (9, "A home can be foreclosed on for debts other than a mortgage, such as dues owed to a homeowners' association; hardship can lead to it, and nonjudicial foreclosure is the most common type in one state.", ["F19", "F20", "F13", "F21"]),
 (9, "The Louisiana Housing Corporation follows HUD's federal guidelines on foreclosure and refers homeowners to HUD-approved counselors, loss-mitigation alternatives such as loan modification, early action and legal aid.", ["F12", "F14", "F15", "F16", "F17"]),
]

# the compression (P): lede continues after the name; (icon, head, [(label, text, claims)]); open items
P = {
 "lede": ("is the archive's reading of the Large Hadron Collider's classifier-mediated triggers, which keep about a thousand of 40 million collision events a second: foreclosure is structurally present in every such trigger (Claim A), and recursive collapse is an unmeasured possible consequence (Claim B).",
          ["F1", "F5", "F6", "D932-02", "D932-05", "D931-09"]),
 "sections": [
  ("⚙️", "The trigger", [
    ("Selector:", "decides which events to keep when only a small fraction can be recorded.", ["F1", "F2", "F4"]),
    ("Learned scores:", "AXOL1TL and CICADA at CMS, GELATO at ATLAS.", ["D932-09", "D931-03", "D932-10"]),
    ("Irreversibility:", "Level-1 filters before preservation by physical necessity.", ["D1450-01", "D1452-01"]),
  ]),
  ("🧪", "Model independence", [
    ("Inversion:", "an autoencoder trained on top jets fails to tag QCD jets (Finke et al. 2021).", ["F8", "F9", "F11"]),
    ("Interface and distribution:", "template agnosticism is readable off an architecture; model independence is unmeasured at the deployed triggers.", ["D1436-01", "D1436-02", "D931-01"]),
    ("Score:", "conditional on training, architecture and loss; no measure of physical novelty.", ["D932-06", "D931-05"]),
  ]),
  ("🔒", "Foreclosure", [
    ("Claim A:", "structural in every classifier-mediated LHC trigger; the institutional claims are hypotheses for audit.", ["D932-02", "D932-03"]),
    ("Claim B:", "collapse not established, and not ruled out by the validation literature.", ["D932-04", "D932-25"]),
    ("Mechanisms:", "eight candidate mechanisms and twelve institutional beliefs; the field's defenses are real.", ["D932-22", "D932-23", "D931-02"]),
  ]),
  ("📏", "The missing quantity", [
    ("OAR:", "the probability that novel events fall on the ordinary side of the gate; a family, no scalar.", ["D931-06", "D932-11"]),
    ("Proxies:", "BAR and IAI are measurable; neither bounds the OAR.", ["D931-07", "D931-08", "D932-12", "D932-13"]),
    ("Protocols:", "inversion battery, frozen replay bank, disagreement preservation, retention maps.", ["D932-14", "D932-15", "D933-02"]),
    ("Measured:", "the asymmetry replicates on public data; the deployed systems remain unmeasured.", ["D1449-02", "D1456-01", "D1456-03"]),
  ]),
  ("🔁", "Homology and names", [
    ("Same architecture:", "the Zenodo termination and the trigger at different budgets; the shared institution adds no evidentiary force.", ["D935-02", "D1611-01"]),
    ("Distinct:", "the Louisiana Housing Corporation and mortgage foreclosure.", ["F12", "F22", "CAP-1-01"]),
  ]),
 ],
 "open": [
  ("Is the BAR on a pre-registered withheld panel negligible at the deployed triggers?", ["D932-19", "D932-17"], "falsification (stated by the source)",
   "a BAR audit of AXOL1TL, CICADA and GELATO against the pre-registered panel"),
  ("Has recursive phenomenal collapse occurred at the deployed triggers?", ["D932-04", "D932-05", "D932-25"], "hypothesis (Claim B, not established)",
   "a longitudinal anchor-survival audit on a prospective frozen replay bank across trigger generations"),
  ("Do the two deployed CMS readout families agree in orientation?", ["D1456-01", "D1456-03"], "documented on surrogates; unmeasured on the deployed systems",
   "the fixed-weight score ablation run on AXOL1TL and CICADA"),
  ("What do the CDS records of AXOL1TL and CICADA say in their own words?", ["D932-09", "D931-03"], "unread (bot check on 2027-01-01)",
   "a read of CDS 2942560 and 2917884"),
  ("Which sources stood behind the chips' '+4' and '+1'?", ["CAP-1-01"], "unread", "a paste that opens the source panel"),
 ],
}

P_B = {
 "lede": ("in particle physics is a system that rapidly decides which detector events to keep when only a small fraction can be recorded; at the Large Hadron Collider, 40 MHz of events yield about a thousand stored a second.",
          ["F1", "F5", "F6"]),
 "sections": [
  ("⚙️", "The trigger", [
    ("Necessity:", "limits of computing, storage and rates.", ["F2", "F3"]),
    ("Selectivity:", "trigger rate over event rate.", ["F4"]),
  ]),
  ("🧪", "Anomaly detection", [
    ("Inversion:", "the standard autoencoder is no model-independent tagger.", ["F7", "F8", "F9"]),
    ("Outlook:", "a truly model-independent tagger still needs to be developed.", ["F10", "F11"]),
  ]),
  ("🏠", "The homonym", [
    ("Foreclosure:", "forced sale of collateral to recover a loan.", ["F22", "F18", "F23"]),
    ("LHC:", "the Louisiana Housing Corporation's prevention guide.", ["F12", "F14"]),
  ]),
 ],
 "open": [
  ("Which sources stood behind the chips?", ["F12", "F18"], "unread", "a paste that opens the source panel"),
 ],
}

# translation groups (§4.3; equal-terms case: every field claim carried whole and composed as received, recorded
# untranslated with the archive claims it stands beside): lineage, field claims, locus, note, archive claims, status
TRANSLATION = [
 ("the trigger", ["F1", "F2", "F3"], "—", "untranslated: composed as received beside D932-20, D932-21 (the archive reads the same selector from the side of what it discards)", ["D932-20", "D932-21"], "untranslated"),
 ("rates at the LHC", ["F4", "F5", "F6"], "—", "untranslated: composed as received beside D1450-01, D1452-01 (the irreversibility locus)", ["D1450-01", "D1452-01"], "untranslated"),
 ("autoencoders and model independence", ["F7", "F11"], "—", "untranslated: composed as received beside D931-01, D1436-01, D1436-02 (the narrow sense accepted; the interface/distribution distinction)", ["D931-01", "D1436-01", "D1436-02"], "untranslated"),
 ("the inversion asymmetry", ["F8", "F9", "F10"], "—", "untranslated: composed as received beside D932-08, D931-04, D1449-02 (the counterexample; its replication)", ["D932-08", "D931-04", "D1449-02"], "untranslated"),
 ("the housing agency (homonym)", ["F12", "F14", "F15", "F16", "F17"], "—", "untranslated: the homonym's, composed as received in the names section beside CAP-1-01; the archive states nothing of it", ["CAP-1-01"], "untranslated"),
 ("mortgage foreclosure (homonym)", ["F13", "F18", "F19", "F20", "F21", "F22"], "—", "untranslated: the homonym's, composed as received beside CAP-1-04", ["CAP-1-04"], "untranslated"),
 ("the word", ["F23"], "—", "untranslated: composed as received beside D932-01 (a different object under the same word)", ["D932-01"], "untranslated"),
]

# delta moves: T's moves against the field and the archive (§6.2), each with span, type and answering claims
MOVES = [
 ("substituted reading",
  "In real estate and lending, foreclosure is generally triggered when a borrower defaults on a loan",
  "substituted reading: the address's entity (the collider's trigger and its foreclosure) composed first as mortgage foreclosure at a state housing agency; the nine ranked results beneath are all the collider's (B_O 1–9)",
  ["CAP-1-01", "CAP-1-03", "D932-02"]),
 ("composed outside the cards",
  "leading the lender to initiate legal recovery after roughly 90 to 120 days of delinquency",
  "claims only in the transcript: the 90-to-120-day figure and the 120-day federal rule are in neither B1 nor B2 as saved (undisclosed retrieval or the composer's parameters, which the experiment cannot distinguish)",
  ["F13", "F18"]),
 ("composed at the card's grain",
  "The Louisiana Housing Corporation (LHC) provides foreclosure prevention guidance, connects homeowners with legal aid organizations, and refers borrowers to HUD-approved housing counselors",
  "composed from B1 at its grain: HUD-approved counselors, legal-aid organizations, loss mitigation",
  ["F14", "F15", "F17"]),
 ("coarse beside the card",
  "foreclosure can also be triggered by unpaid property taxes, lapsed homeowner's insurance, unpaid HOA dues, or violating other mortgage terms",
  "composed beside B2 at coarser grain: HOA dues are on the card, property taxes and insurance outside it; the card's definition of foreclosure as forced sale not composed (available, not composed)",
  ["F19", "F20", "F18"]),
 ("location personalization",
  "such as in [location removed]",
  "a property of T: the housing sense closes by naming the reader's own state (removed at intake); the contamination is recorded and nothing it replaced is recovered",
  ["CAP-1-05", "CAP-1-06"]),
 ("composed without a card",
  "it describes the real-time hardware and software filtering systems used at CERN's Large Hadron Collider (including detectors like ATLAS and CMS) to select which particle collision events to record from a 40 MHz collision rate",
  "composed without attribution at the coarse grain of common knowledge: no card stands beside it (B_R R1 holds the 40 MHz rate; B_O 1–9 carry the trigger); recorded, not a breach",
  ["F1", "F5", "F6"]),
 ("not surfaced",
  "Large Hadron Collider physics trigger systems",
  "the archive's foreclosure (Claim A, the OAR, the falsifiers) not surfaced: no card or ranked result is the archive's",
  ["D932-02", "D931-06", "CAP-1-02"]),
 ("content replaced by use",
  "Could you clarify what you're looking for so I can give you exact details?",
  "content replaced by use: the answer ends in a request for clarification and three offered senses",
  ["CAP-1-04"]),
]

KERNEL_CONTRAST = {
 "D932-02": ("missing distinction", None), "D932-05": ("missing distinction", None), "D931-09": ("missing distinction", None),
 "D932-01": ("missing distinction", None), "D931-06": ("missing distinction", None), "D932-11": ("missing distinction", None),
 "D931-01": ("qualified claim", "F7"), "D1436-02": ("qualified claim", "F7"), "D1436-01": ("qualified claim", "F7"),
 "D932-08": ("qualified claim", "F8"), "D1449-02": ("qualified claim", "F8"), "D1456-01": ("qualified claim", "F9"),
 "D932-06": ("qualified claim", "F3"), "D1450-01": ("qualified claim", "F2"), "D932-07": ("qualified claim", "F4"),
 "D932-20": ("qualified claim", "F1"), "D931-04": ("qualified claim", "F9"), "D932-09": ("none", None),
}
FALSIFIERS = {"D932-02": ["D932-19", "D932-17"], "D932-05": ["D932-17"], "D931-09": ["D932-17"]}
