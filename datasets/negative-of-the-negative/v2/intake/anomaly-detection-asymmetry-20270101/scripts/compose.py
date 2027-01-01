"""The composed objects of the /non row anomaly-detection-asymmetry (2027-01-01): the knowledge object (equal case,
rho = extends on the field's direction-dependence; the four received senses under the name inside rho_homonym =
disambiguates), with the wiki layer (v0.11 draft §4.14: sections, links); the compression P, the field-only KO_B and
P_B, the translation table. Written from the ledgers (claims.py); the transcript read only for T's claims, the
alignment and the delta."""

SENSES = [
    "Definition",                                        # 0
    "The Finke reversal (2021)",                         # 1
    "The field's remedies and reception",                # 2
    "Single-direction success and coverage",             # 3
    "The Inversion Asymmetry Index",                     # 4
    "The inversion battery (2026)",                      # 5
    "Cross-family metrology and complexity bias",        # 6
    "Limits and falsifiers",                             # 7
    "Other senses of the phrase",                        # 8
    "Composition at the address",                        # 9
]
# §4.14: one heading and a form per paragraph group (para = sense index)
FORMS = {5: "list", 7: "list", 8: "list"}

WP = "https://en.wikipedia.org/wiki/"
R = "https://www.alexanarch.org/s/records/"
FINKE = "https://arxiv.org/abs/2104.09051"

# (sense index, text, claims, links [(exact substring, href, title)])
KO = [
 (0, "The anomaly-detection asymmetry is the direction-dependence of unsupervised anomaly detection: a detector trained on one class can flag a second class as anomalous while the same architecture trained on the second class fails to flag the first, a reversal shown in high-energy physics for autoencoders trained on QCD jets and on top-quark jets, so that the same model family appears powerful or ineffective depending on which distribution is declared normal.",
  ["F19", "D932-01", "V1-01", "D1454-01"],
  [("unsupervised anomaly detection", WP + "Anomaly_detection", "Anomaly detection (Wikipedia)"), ("autoencoders", WP + "Autoencoder", "Autoencoder (Wikipedia)"),
   ("QCD jets", WP + "Jet_(particle_physics)", "Jet (particle physics) (Wikipedia)"), ("top-quark", WP + "Top_quark", "Top quark (Wikipedia)")]),
 (0, "Anomaly detection itself is generally understood as the identification of rare items, events or observations that deviate significantly from the majority of the data and do not conform to a well defined notion of normal behavior; unsupervised techniques, which assume unlabelled data, are by far the most commonly used, and novelty detection is often formulated as one-class classification.",
  ["F12", "F14", "F15"],
  [("one-class classification", WP + "One-class_classification", "One-class classification (Wikipedia)")]),
 (0, "The method finds application in cybersecurity, medicine, machine vision, statistics and neuroscience, and its supervised form is rarely used because labelled data are generally unavailable and the classes are inherently unbalanced.",
  ["F16", "F13"], []),
 (1, "Autoencoders were introduced in high-energy physics as a promising tool for model-independent searches for new physics, and Thorben Finke, Michael Krämer, Alessandro Morandini, Alexander Mück and Ivan Oleksiyuk tested that use on a benchmark of top jet images in a background of QCD jet images (JHEP 06 (2021) 161).",
  ["F17", "F18", "F23"],
  [("JHEP 06 (2021) 161", "https://doi.org/10.1007/JHEP06(2021)161", "Finke et al., JHEP 06 (2021) 161"), ("QCD", WP + "Quantum_chromodynamics", "Quantum chromodynamics (Wikipedia)")]),
 (1, "Inverting the task, they showed that the standard autoencoder trained on top jets fails to tag QCD jets, even in a semi-supervised setup, owing to the sparsity and the specific structure of the jet images, so that the setup cannot be considered a model-independent anomaly tagger.",
  ["F19"], [("Inverting the task", FINKE, "arXiv:2104.09051")]),
 (1, "Since one architecture can be a good tagger for one example of an anomaly and a bad tagger for another, the paper proposed improved performance measures, improved the autoencoder until a single setup achieved both top tagging and the inverse task, and stressed that a truly model-independent and powerful autoencoder-based unsupervised jet tagger still needs to be developed.",
  ["F20", "F21", "F22"], []),
 (1, "The archive reads the mechanism as asymmetric generalization: the simpler out-of-distribution class could be reconstructed too well, so that extrapolation can lower the anomaly score.",
  ["D1454-02", "D1454-06"], [("asymmetric generalization", R + "1454/", "#1454, ¶82")]),
 (1, "In the archive's terms a system agnostic to both templates is nonetheless not symmetric between them, and with score orientation held fixed an AUC below 0.5 indicates that the score ordering is inverted.",
  ["D1436-01", "D1454-05"], [("AUC", WP + "Receiver_operating_characteristic", "Receiver operating characteristic (Wikipedia)")]),
 (2, "The normalized autoencoder of Barry M. Dillon, Luigi Favaro, Tilman Plehn, Peter Sorrenson and Michael Krämer (2022) combines a standard bottleneck architecture with a well-defined probabilistic description and is presented as the first autoencoder that identifies anomalous jets symmetrically in the directions of higher and lower complexity, working better than all available autoencoders for top against QCD jets.",
  ["F26", "F25", "F27"], [("normalized autoencoder", "https://arxiv.org/abs/2206.14225", "Dillon et al., arXiv:2206.14225")]),
 (2, "Its authors set it against a stated challenge: out-of-distribution searches based on the compressibility of features do not apply to the LHC, while existing density-based searches lack performance.",
  ["F24"], [("LHC", WP + "Large_Hadron_Collider", "Large Hadron Collider (Wikipedia)")]),
 (2, "The CMS Collaboration's Wasserstein normalized autoencoder, published in Machine Learning: Science and Technology in 2026, minimizes the Wasserstein distance between a Boltzmann distribution whose energy is the autoencoder's reconstruction error and the distribution of the training data, and recovers strong classification performance for a wide range of signals where a standard autoencoder fails because of outlier reconstruction, which the collaboration calls a common failure mode of autoencoders in anomaly detection.",
  ["F28", "F29", "F30", "F31"],
  [("Wasserstein normalized autoencoder", "https://arxiv.org/abs/2510.02168", "CMS Collaboration, arXiv:2510.02168"), ("CMS Collaboration", WP + "Compact_Muon_Solenoid", "Compact Muon Solenoid (Wikipedia)")]),
 (2, "On the archive's reading, the collaboration's paper describes outlier reconstruction and complexity bias as failure modes and performs an explicit single-pair inversion check on its own system; the archive credits Finke and colleagues with naming the complexity bias, and reads the normalized autoencoder as the community's own admission that the asymmetry is real.",
  ["D1454-07", "D1449-08", "D1449-06", "D1449-07"], []),
 (2, "The archive holds that direction dependence is already recognized within collider machine learning and that the existence of proposed remedies converts the problem from criticism into metrology, and it states its own programme's place in one sentence: \"The direction-dependence conversation exists, and the program joins it rather than founding it.\"",
  ["D1454-03", "D1454-04", "D1449-05"], [("The direction-dependence conversation exists", R + "1449/", "#1449, §2")]),
 (2, "It locates its contribution in the estimand framework with the no-bounds discipline, the systematic pre-registered multi-pair multi-architecture panel, the deployed-model benchmark audit and per-stage retention maps positioned as model cards for triggers.",
  ["D1449-09"], []),
 (2, "The manifesto of the same family, of June 2026, reads the reception otherwise: the result has been cited, and its implications, that reconstruction-loss autoencoders deployed as anomaly detectors are direction-dependent and cannot be validated as model-independent on a single direction, have not been systematically integrated into the discipline's understanding of what its anomaly detectors do.",
  ["D935-01"], []),
 (3, "The archive reads the reversal as the empirical counterexample to universal inference from single-direction anomaly-detection success: single-direction success does not establish open-world coverage, and noncoverage must be estimated as a first-class output.",
  ["D932-02", "V1-01"], [("empirical counterexample", R + "932/", "#932, §3 Finding 2")]),
 (3, "The counterexample is invoked as such and no further: the result does not by itself quantify open-world assimilation at the deployed LHC triggers, whose score functions differ in structure from the system Finke and colleagues studied.",
  ["D932-02", "D931-01"], [("LHC triggers", WP + "Trigger_(particle_physics)", "Trigger (particle physics) (Wikipedia)")]),
 (3, "On this reading the anomaly score is no measure of physical novelty: it is conditional on the score function, the training distribution, the architectural commitments and the loss function.",
  ["D932-03"], []),
 (3, "The archive accepts the literature's bounded sense of model-independent, that no named Beyond-Standard-Model signal hypothesis is required to deploy the score, acknowledges the collaborations' local defenses as real, and argues that signal-template agnosticism at the final scoring stage is a different property from distribution-independent sensitivity across the open world of physically possible inputs.",
  ["D931-03", "D931-12", "D931-02"], [("Beyond-Standard-Model", WP + "Physics_beyond_the_Standard_Model", "Physics beyond the Standard Model (Wikipedia)"), ("signal-template agnosticism", R + "1436/", "#1436")]),
 (3, "From these it draws its convergent claim, that anomaly detection systems deployed on physical reality cannot detect what their architecture has foreclosed and that the validation framework, closed under its own assumptions, cannot detect the failure; foreclosure is held an active structural feature and recursive phenomenal collapse an unmeasured possible consequence, the physical events being external to the apparatus: collisions occur whether or not the trigger sees them.",
  ["D932-04", "D932-05", "D932-10"], []),
 (3, "The synthesis closes on one line: \"Anomaly detection does not prevent ontological collapse when the anomaly detector inherits the ontology whose collapse is in question.\"",
  ["D932-09"], [("Anomaly detection does not prevent ontological collapse", R + "932/", "#932, §8.3")]),
 (4, "What the literature lacked, on the archive's account of June 2026, was a systematic measurement of the directional asymmetry of autoencoder anomaly detection across pairs of Standard Model processes beyond the single top-against-QCD result.",
  ["D931-04"], [("Standard Model", WP + "Standard_Model", "Standard Model (Wikipedia)")]),
 (4, "The archive's measure is the Inversion Asymmetry Index (IAI): at a fixed accepted-background rate, two systems are trained, one on each class, each threshold calibrated to that rate on the system's own background, and the index measures direction-dependence on the tested pair at the specified operating rate.",
  ["D931-06", "D931-05"], [("Inversion Asymmetry Index", R + "931/", "#931, §3.3")]),
 (4, "A large index shows that single-direction success cannot establish distribution-independent sensitivity, even within the tested Standard Model panel; a small one supplies only limited evidence of within-panel symmetry and says nothing distribution-free about physics outside the panel.",
  ["D931-07"], []),
 (4, "The protocol measures the index across a pre-registered panel of Standard Model process pairs at matched background acceptance, with systems retrained on the inversion partners, and pre-registers the panel because pre-registration prevents post-hoc pair selection that dramatizes asymmetry.",
  ["D931-09", "D931-10"], [("pre-registered", WP + "Preregistration_(science)", "Preregistration (science) (Wikipedia)")]),
 (5, "v0.1 (11 August 2026), on the public top-quark tagging reference dataset and the LHC Olympics 2020 R&D dataset: the direction-dependence replicates in an independent implementation and extends beyond reconstruction loss, and the near-structure control pair stays quiet, so the battery does not manufacture asymmetry; single-seed and demonstration-scale, on surrogates and on no deployed system.",
  ["D1449-04", "D1449-01", "D1449-02", "D1449-03"],
  [("top-quark tagging reference dataset", "https://doi.org/10.5281/zenodo.2603256", "Zenodo 10.5281/zenodo.2603256"), ("LHC Olympics 2020 R&D dataset", "https://doi.org/10.5281/zenodo.6466204", "Zenodo 10.5281/zenodo.6466204"), ("v0.1", R + "1449/", "#1449")]),
 (5, "v0.2 (12 August 2026): the top/QCD inversion reproduces across five independent trainings, at AUC 0.838 forward and 0.243 reversed, the reversed system rating QCD as more ordinary than its own training class; the density family inverts too, so the failure is not a property of reconstruction loss; absolute retention and directional asymmetry are distinct quantities; and v0.2 read the results as showing that architecture changes the orientation of the blind spot.",
  ["D1455-01", "D1455-02", "D1455-03", "D1455-05"], [("v0.2", R + "1455/", "#1455")]),
 (5, "v0.3 (12 August 2026): with model weights fixed, changing the score function is sufficient to reverse the directional ordering of the anomaly relation, which falsifies v0.2's sentence on architecture; the constituent inversion survives with its entire interval below chance; and an architecture's detection behaviour is not transportable across representations of the same events.",
  ["D1456-01", "D1456-02", "D1456-03", "D1456-04"], [("v0.3", R + "1456/", "#1456")]),
 (5, "The normalized-autoencoder remedy, as the battery implemented it, reduces directional asymmetry on the low-dimensional pairs with a converged sampler and does not equilibrate on the high-dimensional constituent representation under any tested chain length or sampler geometry.",
  ["D1456-06"], []),
 (6, "The Accelerator Classifier Retention Battery (August 2026) registers the hypothesis that, for a score family exhibiting directional complexity bias, withheld classes lying below the reference distribution along a preregistered representation-complexity axis will exhibit systematically greater assimilation than comparably separated classes lying above it.",
  ["D1454-08"], [("Accelerator Classifier Retention Battery", R + "1454/", "#1454")]),
 (6, "The Iceberg Document reads one failure mode as independently discovered and independently named in several fields: complexity bias, reference bias, underdiagnosis bias and template dependence.",
  ["D1450-01"], [("The Iceberg Document", R + "1450/", "#1450, ¶72")]),
 (6, "The family's architecture for auditable foreclosure asks how to build a system within which foreclosure is visible, measurable and reviewable, reports audited noncoverage estimation beside the anomaly score as a possible output, and holds that reconstruction-free methods do not avoid representation foreclosure, since density estimation in a learned feature space is still bounded by the feature space.",
  ["D933-01", "D933-02", "D933-03"], [("auditable foreclosure", R + "933/", "#933")]),
 (7, "No universal bound, upper or lower, on an open-world assimilation rate is established by inversion asymmetry on Standard Model pairs; the index is a structural diagnostic and no quantitative bound.",
  ["D932-06", "D931-08"], []),
 (7, "The family retracted both of its earlier bounds, the lower bound of v0.1 and the upper bound of v0.2, as synthesis-overreach.",
  ["D932-07"], []),
 (7, "An index read alone can mislead: \"Low IAI at a severe operating point means symmetric failure, not symmetry.\"",
  ["D1455-04"], []),
 (7, "The stated falsifier: if the index is measured across the pre-registered inversion panel and found small, below 0.01 for all tested architectures and process pairs at the deployed operating rates, the within-Standard-Model direction-dependence concern would be shown to be empirically minor.",
  ["D931-11", "D932-08"], []),
 (7, "Nothing in the battery bounds any open-world assimilation rate or measures a deployed trigger, and any summary asserting that the benchmark rate and the index establish model independence overstates the source.",
  ["D1456-05", "D1436-02"], []),
 (7, "The battery deposits its misses with its confirmations, by its own rule: \"A measurement program that asks institutions to publish what their instruments fail to retain has no standing unless it publishes what its own instruments failed to do.\"",
  ["D1456-07"], []),
 (8, "Asymmetric student-teacher networks, in industrial defect detection: student-teacher detection assumes the distance between the two networks' outputs is larger for anomalies, which are absent in training; similar architectures make that distance undesirably small, so Marco Rudolph and colleagues train a normalizing-flow teacher with a feed-forward student, which outside the training distribution cannot imitate the teacher's divergence, with state-of-the-art results on MVTec AD and MVTec 3D-AD.",
  ["F1", "F2", "F3", "F4", "F5"],
  [("Asymmetric student-teacher networks", "https://arxiv.org/abs/2210.07829", "Rudolph et al., arXiv:2210.07829"), ("normalizing-flow", WP + "Flow-based_generative_model", "Flow-based generative model (Wikipedia)")]),
 (8, "Asymmetric variable roles in multivariate time series: TeamWork decouples variables into dominant and auxiliary roles, the deviations of dominant variables disrupting normal patterns more strongly.",
  ["F6", "F7"], [("TeamWork", "https://proceedings.mlr.press/v306/hu26bf.html", "Hu et al., PMLR 306")]),
 (8, "Asymmetric error costs: a metric framework of 2011, learning from positive examples only, charges each false alarm a unit cost and assumes a high global cost if one or more anomalies are missed.",
  ["F9", "F10", "F11"], [("metric framework of 2011", "https://www.bgu.ac.il/researcher/daniel-hendler/publications/37464034/", "Kontorovich, Hendler and Menahem, 2011")]),
 (8, "Symmetry and asymmetry as general topics of the theory, modeling, interpretation and application of anomaly detection methods, the subject of a journal's special issue.",
  ["F8"], []),
 (8, "These are different objects of the same name; the Capture Registry's reading of the composition at the entity's name is that none of the four senses composed is the directional failure the archive names.",
  ["CAP-1-04", "CAP-1-01"], []),
 (9, "At the bare address anomaly-detection asymmetry on 1 January 2027, Google's AI Overview composed four received senses, student-teacher architectures, class imbalance and unequal error costs, bilateral asymmetry in medical imaging, and broken symmetry as a signal, and the inversion asymmetry and the archive's coverage claim were absent.",
  ["CAP-1-01", "CAP-1-02"], []),
 (9, "The registry reads the archive's asymmetry as a failure of inversion that forbids inferring coverage, and records it as absent from that composition.",
  ["CAP-1-03"], []),
 (9, "Asked in October 2026 about the archive's own papers, ChatGPT returned the battery's correction, the score function sufficient to reverse the ordering, as the central result, and kept the benchmark rate and the index as proxies with no inequality to the open-world rate.",
  ["CAP-2-01", "CAP-3-01"], []),
]

KO_B = [
 (0, "In data analysis, anomaly detection is the identification of rare items, events or observations that deviate significantly from the majority of the data and do not conform to a well defined notion of normal behavior; unsupervised techniques are the most commonly used, and novelty detection is often formulated as one-class classification.", ["F12", "F14", "F15"]),
 (0, "It is applied in cybersecurity, medicine, machine vision, statistics and neuroscience; supervised detection is rarely used, since labelled data are unavailable and the classes unbalanced.", ["F16", "F13"]),
 (1, "In high-energy physics autoencoders were introduced for model-independent searches; Finke and colleagues (JHEP 2021), on top jet images against a QCD background, showed that an autoencoder trained on top jets fails to tag QCD jets, so the standard setup is no model-independent tagger.", ["F17", "F18", "F19", "F23"]),
 (1, "Because one architecture can tag one anomaly well and another badly, they proposed better performance measures and an improved autoencoder that works in both directions, and wrote that a truly model-independent tagger still needs to be developed.", ["F20", "F21", "F22"]),
 (1, "The normalized autoencoder (Dillon and colleagues) adds a probabilistic description to the bottleneck and identifies anomalous jets symmetrically in both complexity directions, since compressibility-based searches do not apply at the LHC and density searches lack performance.", ["F26", "F25", "F27", "F24"]),
 (1, "The CMS Collaboration's Wasserstein normalized autoencoder (2026) recovers performance where a standard autoencoder fails by outlier reconstruction, a common failure mode of autoencoders.", ["F28", "F29", "F30", "F31"]),
 (2, "Asymmetric student-teacher networks pair a normalizing-flow teacher with a feed-forward student, because similar architectures make the student-teacher distance too small for anomalies; they report state-of-the-art results on MVTec AD.", ["F1", "F2", "F3", "F4", "F5"]),
 (2, "TeamWork models multivariate time series with dominant and auxiliary variable roles.", ["F6", "F7"]),
 (2, "A metric framework of 2011 makes missed anomalies costlier than false alarms, learning from positive examples only.", ["F9", "F10", "F11"]),
 (2, "Symmetry and asymmetry in anomaly detection are the subject of a journal's special issue.", ["F8"]),
]

# the compression: (lede text, claims), sections [(icon, head, [(label, text, claims)])], open [(question, rests_on, modality, would_resolve)]
P = {
 "lede": ("is the direction-dependence of unsupervised anomaly detection: an autoencoder trained on QCD jets flags top jets as anomalous, while the same architecture trained on top jets fails to flag QCD jets (Finke et al., 2021). The archive reads it as the counterexample to inferring open-world coverage from single-direction success, and measures it.",
          ["F19", "D932-01", "D932-02", "V1-01", "D1454-01", "F12", "F13", "F14", "F15", "F16"]),
 "sections": [
  ("●", "The finding", [
    ("The reversal", "trained on top jets, the standard autoencoder fails on QCD jets (JHEP 2021); the simpler class is reconstructed too well.", ["F17", "F18", "F19", "F20", "F21", "F22", "F23", "D1454-02", "D1454-06", "D1436-01", "D1454-05"]),
    ("Remedies", "the normalized autoencoder, symmetric in both complexity directions (2022); CMS's Wasserstein NAE against outlier reconstruction (2026).", ["F24", "F25", "F26", "F27", "F28", "F29", "F30", "F31", "D1454-07", "D1449-06", "D1449-07", "D1449-08"]),
    ("Reception", "recognized within the field (the archive joins the conversation); cited but not integrated, on the manifesto's reading.", ["D1454-03", "D1454-04", "D1449-05", "D1449-09", "D935-01"])]),
  ("●", "The archive's reading", [
    ("Coverage", "single-direction success does not establish open-world coverage; noncoverage a first-class output; no claim about the deployed triggers.", ["D932-02", "D931-01", "V1-01", "D932-03", "D931-02", "D931-03", "D931-12", "D932-04", "D932-05", "D932-09", "D932-10"]),
    ("The index", "IAI: two systems, one per class, at one background rate; a diagnostic, no bound.", ["D931-04", "D931-05", "D931-06", "D931-07", "D931-09", "D931-10"]),
    ("The battery", "replicated beyond reconstruction loss (v0.1); five seeds, 0.838 and 0.243 (v0.2); a change of score function alone reverses the ordering (v0.3).", ["D1449-01", "D1449-02", "D1449-03", "D1449-04", "D1455-01", "D1455-02", "D1455-03", "D1455-05", "D1456-01", "D1456-02", "D1456-03", "D1456-04", "D1456-06"]),
    ("Metrology", "a registered low-complexity blind-spot hypothesis; one failure mode under four names; auditable noncoverage.", ["D1454-08", "D1450-01", "D933-01", "D933-02", "D933-03"])]),
  ("●", "Limits", [
    ("No bounds", "no open-world rate bounded; both earlier bounds retracted; low IAI at severe rates is symmetric failure; falsifier IAI below 0.01.", ["D932-06", "D931-08", "D932-07", "D1455-04", "D931-11", "D932-08", "D1456-05", "D1436-02", "D1456-07"])]),
  ("●", "Other senses of the phrase", [
    ("Homonyms", "asymmetric student-teacher networks; asymmetric variable roles; asymmetric error costs; symmetry as a topic of the method.", ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "CAP-1-04"])]),
  ("●", "At the address", [
    ("1 January 2027", "four received senses composed; the inversion asymmetry and the coverage claim absent.", ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-2-01", "CAP-3-01"])]),
 ],
 "open": [
  ("Is the student-teacher failure that the composition at the address describes (the student generalizing too well to unseen defects; T-4, F2) the same mechanism as the reversal, in which the simpler out-of-distribution class is reconstructed too well (F19, D1454-02, D1454-06)? No source in the field or in the archive states that the two are one mechanism.",
   ["F2", "F4", "F19", "D1454-02", "D1454-06"], "documented (the field's papers); interpretation (#1454)", "a source that relates student-teacher similarity failure to complexity bias, or a run of the index on a student-teacher detector"),
  ("Reception: the archive holds both that direction dependence is already recognized within the field (#1454 ¶37) and that its implications have not been integrated into the discipline's understanding (#935 §3).",
   ["D1454-03", "D935-01", "D1449-05"], "interpretation, each at its date", "a census of the field's citing literature of Finke et al. (2021) and its validation practice"),
  ("Orientation: v0.2 read the battery as showing that architecture changes the orientation of the blind spot; v0.3 holds that a change of score function alone suffices and falsifies architecture alone as the explanation, without showing that architecture and training can never affect orientation.",
   ["D1455-05", "D1456-01", "D1456-02"], "documented", "the registered distance-matched panel (not run in v0.3) and multiple readouts on other pairs"),
  ("Whether the normalized autoencoder prevents the inversion on high-dimensional constituents is open in the battery: the implementation did not equilibrate.",
   ["D1456-06", "F25"], "documented (#1456); self-description (B11)", "a converged normalized autoencoder on the constituent pair (the battery's handoff)"),
  ("Wikidata was unreachable on 2027-01-01 (HTTP 429) and Wikipedia's search refused; Wikipedia's article on anomaly detection holds no account of the direction-dependence, and no article bears the entity's name (HTTP 404).",
   ["F12"], "documented (the fetch records)", "a later fetch of the search and of Wikidata, recorded"),
 ],
}

P_B = {
 "lede": ("in the field's sources names several things: the failure of an autoencoder trained on top jets to flag QCD jets, which a normalized autoencoder answers symmetrically; asymmetric student-teacher networks; asymmetric variable roles; and costlier missed anomalies than false alarms.",
          ["F19", "F25", "F1", "F6", "F9", "F12"]),
 "sections": [
  ("●", "Anomaly detection", [
    ("The method", "identifying rare observations that deviate from normal behavior; mostly unsupervised; one-class.", ["F12", "F13", "F14", "F15", "F16"])]),
  ("●", "High-energy physics", [
    ("The reversal", "top-trained autoencoders fail on QCD jets (Finke et al., 2021).", ["F17", "F18", "F19", "F20", "F21", "F22", "F23"]),
    ("Remedies", "the normalized autoencoder (2022); the Wasserstein NAE (CMS, 2026).", ["F24", "F25", "F26", "F27", "F28", "F29", "F30", "F31"])]),
  ("●", "Other asymmetries", [
    ("Architectures and costs", "student-teacher networks; variable roles; error costs; a special issue.", ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11"])]),
 ],
 "open": [],
}

# translation table (equal case): (lineage, field claims, archive claims beside, translation, status)
TRANSLATION = [
 ("anomaly detection as the field defines it", ["F12", "F13", "F14", "F15", "F16"], ["D932-03", "D931-03"],
  "untranslated: carried as received; the archive's reading of the anomaly score as conditional on score, data, architecture and loss stands beside it in the one claim space", "untranslated (equal case)"),
 ("the Finke reversal", ["F17", "F18", "F19", "F20", "F21", "F22", "F23"], ["D932-01", "D1454-01", "D1454-02", "D1454-06", "D932-02"],
  "untranslated: the entity as the field states it; the archive's mechanism (asymmetric generalization) and the inference it forbids stand beside it", "untranslated (equal case)"),
 ("the normalized autoencoder", ["F24", "F25", "F26", "F27"], ["D1449-07", "D1456-06"],
  "untranslated: the field's remedy; the archive's reading of it as the community's admission and the battery's unconverged test stand beside it", "untranslated (equal case)"),
 ("the Wasserstein normalized autoencoder", ["F28", "F29", "F30", "F31"], ["D1454-07", "D1449-08"],
  "untranslated: the collaboration's remedy; the archive's account of its complexity-bias description and inversion check stands beside it", "untranslated (equal case)"),
 ("asymmetric student-teacher networks", ["F1", "F2", "F3", "F4", "F5"], ["CAP-1-04"],
  "untranslated: a different object of the same name (ρ_homonym = disambiguates), composed in its own terms", "untranslated (homonym)"),
 ("asymmetric architectures elsewhere", ["F6", "F7"], ["CAP-1-04"],
  "untranslated: a different object of the same name, composed in its own terms", "untranslated (homonym)"),
 ("asymmetric error costs", ["F9", "F10", "F11"], ["CAP-1-04"],
  "untranslated: a different object of the same name, composed in its own terms", "untranslated (homonym)"),
 ("symmetry and asymmetry as topics of anomaly detection", ["F8"], ["CAP-1-04"],
  "untranslated: the phrase's general topic, a different object, composed in its own terms", "untranslated (homonym)"),
]
