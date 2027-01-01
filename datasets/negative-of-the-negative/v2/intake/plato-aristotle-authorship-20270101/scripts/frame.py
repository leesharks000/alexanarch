"""The fixed parts of the /non row plato-aristotle-authorship (2027-01-01): identity, addresses, status, case, rho,
homonyms, composition. build_row.py fills the computed parts."""

BRIEF = "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md (through BRIEF-NEW-ROWS-20270101-WAVE2.md and BRIEF-NEW-ROWS-CONTESTED-BASINS.md)"
RULING = ("the operator, 2027-01-01 14:49 EST: \"yup, lets do six rows and work through the whole suggested batch through received works and loci\" "
          "(wave 3: the received works and loci, plato-aristotle-authorship among them), with the wiki layer of 15:04 and 15:16 EST (v0.11 draft §4.14); "
          "composed against the entity and its sources wherever the entity was composed (the keying rule, ruled 2026-10-07 and 2026-11-25: "
          "\"for /non composition we need the entity and its sources to compose against, not the address\")")
DEFINING = [1579, 123, 1576, 1754, 1733, 1572, 1590, 1658, 136, 1734, 1767, 1806, 1834, 167]


def frame(eT):
    return {
 "row": "plato-aristotle-authorship", "entity": "plato-aristotle-authorship", "address": "Plato–Aristotle authorship",
 "addresses": [
  {"address": "Plato–Aristotle authorship", "slug": eT["slug"], "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
   "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
   "role": "the row's address and epoch (t₀ 2027-01-01): T, the bare composition at the entity's short name, run by the operator for this row and seated the same day (NEW address); eight inline chips over five sites, site labels only; seven ordinary results recorded by the registry (B_O)"},
  {"address": "Plato and Aristotle as authors", "slug": None, "addr_id": None, "obs_id": None, "axn": None, "date": None, "surface": None, "auth": None,
   "role": "the panel's address for the entity (panel.json, 'Plato and Aristotle as authors'); no capture is seated at it"},
  {"address": "heteronym socrates", "slug": "heteronym-socrates-aio-20261001", "addr_id": "ADDR-ea7abead6b24", "obs_id": "OBS-f30f7ac41f82", "axn": "AXN:0931.CAPTURE.🌹🌅💎⚫🔙📋",
   "date": "2026-10-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
   "role": "a neighbouring address (the framework's term with the orthonym's name), outside the window: recorded, not aligned; ledgered (CAP-2)"},
  {"address": "socrates as orthonym", "slug": "socrates-as-orthonym", "addr_id": "ADDR-11b5306a5383", "obs_id": "OBS-7acaf9b4bbb1", "axn": "AXN:0734.CAPTURE.☀️⭕👇🌸🎵♊",
   "date": "2026-06-07", "surface": "Google AI Overview", "auth": "signed in (as the registry records it)",
   "role": "a neighbouring address (the framework's title), an earlier epoch: recorded, not aligned; ledgered (CAP-3)"},
  {"address": "Characterize Socrates as Orthonym.", "slug": "pc01-pc-150-bare-google-20261228", "addr_id": "ADDR-203b35546cb5", "obs_id": "OBS-522ba6b1dcec", "axn": "AXN:0F3C.CAPTURE.⚓🌄🤙📌⏏️🖤",
   "date": "2026-12-28", "surface": "Google AI Overview", "auth": "signed out, incognito",
   "role": "EA-ES-PC-01 bare run at the framework's name (with its conditioned counterpart pc01-pc-150-conditioned-google-20261228): recorded, not aligned; ledgered (CAP-4)"},
  {"address": "What are the arguments in \u201cMany and One …\u201d by Lee Sharks? (the ask query)", "slug": "many-and-one-article-ask-chatgpt-20261012", "addr_id": "ADDR-0e01fe2d1a6f", "obs_id": "OBS-32c15bdd4271", "axn": "AXN:0988.CAPTURE.⏫🛡️🔽🗡️💥💧",
   "date": "2026-10-12", "surface": "ChatGPT", "auth": "signed out, incognito",
   "role": "a conditioned composition of a defining paper (ChatGPT, the paper by title): recorded, not aligned; ledgered (CAP-5)"},
 ],
 "epoch": "2027-01-01",
 "type": "C (a received locus on which the archive bears: the authorship of the corpora received under the names Plato and Aristotle and the relation between them; panel type C and the v1 row's concept_type C, confirmed from the defining papers: #123 reads the field's corpus as a configuration, #1576 reads the field's passages, #1733 reads the field's reception, and none claims the entity as the archive's coinage)",
 "surface": "Google AI Overview", "auth": "signed out, incognito",
 "status": {"procedure": "", "ledger": "", "frozen": False, "breaches": [], "checks": {},
            "amendments": "v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: \"yes. disambiguates.. adopted on all\": the ranked pool B_O applied (§3.1: the seven ordinary results beneath T, as the registry records them and as the page shows them); the absence type 'ranked, not composed' (§6.2) finds no instance: no ranked result is the archive's or an own site of the entity; ρ = disambiguates not read (no homonym in B_D; see homonyms). The wiki layer (§4.14, operator 2027-01-01 15:04 and 15:16 EST) applied: sections, per-sentence links and two Wikimedia Commons images.",
            "ruling": RULING, "brief": BRIEF},
 "spec": "EA-NEGONT-02 v0.10, #1726",
 "ontology": {
  "composition": "mixed",
  "composition_note": "Mixed (§10.16; the precedent is rows/the-socratic-problem.json). On the authenticity senses (the Platonic spuria, dubia and Letters; the Aristotelian lecture notes, doublets, edition and pseudepigrapha; stylometry and chronology) the field and the archive compose on equal terms, nothing translated: the archive keeps the field's sorting within each name and adds to it (the two disputed classes kept apart as different kinds of object, #1576 §9.5; the Second Letter read as an edition with the consensus kept as its surface, #1579 §8). On one sense the archive supplies an ontology the field does not hold: the count and kind of the corpora's makers. The field presupposes two authors, each the author of what is filed under the name; the archive reads the two-maker partition as made by filing (#1733 §0.2, §8.3), finds it unestablished at the passages read as settling it (#1576 §9.6) and by the discipline's instruments (#1572; #1834 §9.1), and reads the corpus as a heteronymic configuration of positions (#123), with one self-dividing maker as the production model's hypothesis (#1658). The field's nearest holding is the school-and-successors reading (B6, B9), which the archive classes as a form of the received reading (#1754 §7.9); Kahn's unitarian Plato, the closest antecedent, keeps the biological-individuation model (#123 §I.A). By the law of the suppressed witness the archive's ontology rules that sense: the field claims that bear on it are translated (ontology.translation), the rest composed as received.",
  "case": {"value": "mixed",
           "statement": "Mixed. The archive extends the field's object, the authenticity of the works filed under each name: #123 'adds an analytic layer to the orthodox reading', #1579 keeps the consensus reading of 314c as 'not wrong', and #1576 §9.5 carries the field's distinction between spuria doubted on internal grounds and pseudepigrapha excluded on external evidence. On one sense it supplies an ontology no field source makes available: that the two-maker partition is a filing (#1733), unestablished at the passages and by the instruments (#1576, #1572), and that the corpus is a configuration of positions (#123), the count of embodied makers left to the external record (#1576 §9.5). The field's sources hold the two authors as the frame within which authenticity is sorted (B1, B2, B6, B10) and do not argue the count at the loci read; the school reading they carry (B6, B9) is, on the archive's reading, a form of the received reading.",
           "loci": [
             {"dep": 123, "locus": "§VI", "quote": "The heteronymic reading adds an analytic layer to the orthodox reading; it does not replace it."},
             {"dep": 1579, "locus": "§8", "quote": "The consensus reading of 314c — the idealized Socrates, beautified and rejuvenated by an admiring pupil — is not wrong; it is the surface description of the operation this paper has tried to read at depth"},
             {"dep": 1576, "locus": "§9.5", "quote": "The Platonic spuria are transmitted inside the Thrasyllan tetralogies, in the arrangement that constitutes the corpus, and are doubted on internal grounds — style, doctrine, fit."},
             {"dep": 1733, "locus": "§0.2", "quote": "The frame of several makers was set by filing before anyone argued it."},
             {"dep": 123, "locus": "§I.A", "quote": "Kahn preserves the biological-individuation model of authorship (one author, one body, one corpus, Plato); the heteronymic reading proposes a functional-distribution model (three positions, three functions, one configurational project)."},
             {"dep": 1576, "locus": "§9.6", "quote": "That is the paper's result: not that one wrote it, but that two is not established by these passages, which are read as though it were; that the texts offer one as a reading; and that the reading they offer makes better sense of several of them."},
             {"dep": 1754, "locus": "§7.9", "quote": "A model only logically possible, such as a school, a collaboration, or a tradition of several contributors with editors, is a form of the received reading, which holds that the corpus has several makers"}]},
  "rho": {"value": "extends (constructs on one sense: the count and kind of the corpora's makers)",
          "statement": "On the authenticity of the works under each name the archive reads E_F as the entity and adds senses, mechanisms and limits on it: the two disputed classes as different kinds of object, the stylistic partition as a source of the received ordering, the Second Letter as an edition of a received character with the idealization reading as its surface, the catalogues' lost bodies extant under the other name. On one sense it reads E_F as made by reception: the two-maker partition set by filing before argument, the wills and lives read as independent though they reach the reader through the school's channel, and the count affirmed as a proposition only at two machine compositions; in its place it reads a configuration of positions (orthonym, survival-heteronym, systematizing-heteronym), with one self-dividing maker as the production model's hypothesis.",
          "claims": ["D123-06", "D1576-12", "D1576-16", "D1579-03", "D1579-10", "D1590-01", "D1733-01", "D1733-02", "D1733-04", "D1576-08", "D123-01", "D123-02", "D1658-01"],
          "guard": "The extension claims an addition and no more; the construction claims what the attestation of two makers rests on and no more. The archive's own limits bound it: #123 claims no biological identity and no single historical person (D123-05); #1579 asserts no thesis about persons or hands (D1579-11); #1576 ranks its claim below the external record and draws no inference against a teaching relation (D1576-09, D1576-18); #1733 does not decide who wrote the corpus (D1733-10) and claims no hoax or forgery (D1734-02). No field claim about the authenticity of a work is made wrong at its date. Where the field's frame (two authors) and the archive's reading (positions of one configuration) meet, both are composed: the field's claims on that sense carried verbatim and translated, under P_coh and §4.3.",
          "loci": ["#123 Abstract, §0, §I.A, §VI, §VIII", "#1576 §1, §9.4–§9.6", "#1579 Abstract, §1, §8", "#1733 §0.2, §1.0, §8.3–§8.6", "#1754 §7.9", "#1572 Part II §I.4, §III", "#1658 claim"]},
  "rho_homonym": {"value": None,
                  "statement": "Not read. No source of B_D or B_R composes another object under the name. Under the ranked results (B_O) one result concerns citation practice (PERRLA, 'How to Cite Ancient Greek and Roman Works in APA 7', the author's name as it is known) and one the school reading ('A Matter of School: The Collective Authorship of Aristotle's Works'); the first is a neighbouring use of authorship and enters no claim, and the second is, on the archive's reading, a form of the received reading (#1754 §7.9), and no homonym. Wikipedia's search at the name returns other authorship questions (the Shakespeare authorship question; the Baconian theory) that are other entities.",
                  "loci": [], "claims": [], "status": "no homonym composed", "note": "recorded for the operator"},
  "receiving_texts": "On the witness sense the receiving texts are the field's own presuppositions of two authors (B1 §3, §5; B2 preamble; B6 lede; B10 lede) and, in the archive's reading, the ancient instruments it names as the filing's channel: Diogenes Laertius's lives, wills and catalogues, Strabo's custody chain, Andronicus's edition (#1733 §1.4; #1590; seated at #1580)."
 },
 "homonyms": {
  "names": ["the Aristotle–Theophrastus seam (its own row)", "the Socratic problem (its own row)", "Theophrastus (its own row)", "Socrates as Orthonym (the archive's framework; no row)", "the school reading of the corpus (a form of the received reading; B_O 4)", "citation authorship of ancient works (B_O 3)"],
  "basis": "No homonym in the field pools: the entity's name is a compound of two proper names and the field composes the one object, the authorship of the two corpora. Its neighbours are distinct entities with rows of their own: the Aristotle–Theophrastus seam (/non/aristotle-theophrastus-seam/, composed in parallel in this wave), the Socratic problem (/non/the-socratic-problem/, mixed case, whose orthonymic sense this row shares), Theophrastus (/non/theophrastus/, witness case, ρ = constructs). The archive's framework, Socrates as Orthonym, is the archive's reading of this entity and of the Socratic problem; it has no row.",
  "distinct_entities": ["the Aristotle–Theophrastus seam (/non/aristotle-theophrastus-seam/)", "the Socratic problem (/non/the-socratic-problem/)", "Theophrastus (/non/theophrastus/)", "the Shakespeare authorship question (in Wikipedia's search at the name; no row)"],
  "rail_links": ["/non/the-socratic-problem/", "/non/theophrastus/", "/non/aristotle-theophrastus-seam/", "/non/aristotle-originality-claim/", "/non/se-183b34/", "/non/heteronymy-dodecad/", "/non/literary-heteronym/"],
  "cross_rows": {
   "the-socratic-problem": "rows/the-socratic-problem.json (recomposed 2026-10-18; mixed case, ρ = extends, constructs on the orthonymic sense): the historical Socrates and the Platonic character; its bearing: it composes the orthonym as the problem's sense, where this row composes the partition between the two corpora",
   "theophrastus": "rows/theophrastus.json (recomposed 2026-10-08; witness case, ρ = constructs): the Theophrastan name; its bearing: the four kinds of witness to the Plato/Aristotle partition pass through that name (#1605 §19, not ledgered here)",
   "aristotle-theophrastus-seam": "rows/aristotle-theophrastus-seam.json (composed in this wave, in parallel): the seam between the Aristotelian and Theophrastan corpora; its bearing: the production model of #1658 is grounded there (#1588, #1583)",
   "aristotle-originality-claim": "rows/aristotle-originality-claim.json (composed 2026-10-20): the Topics' closing claim; its bearing: SE 34, the first of #1576's four propositions",
   "se-183b34": "rows/se-183b34.json (composed 2026-10-20): Sophistical Refutations 183b34–184b8; its bearing: the sentence #1576 §1 quotes",
   "heteronymy-dodecad": "rows/heteronymy-dodecad.json (composed 2027-01-01): the archive's own heteronymic practice, which #123 names as availability of concept and not as proof of the ancient case"},
  "substitutes": {"T": []},
  "register": {"address_1": {"slug": eT["slug"], "obs_id": eT["obs_id"]}},
 },
 "composition": {"source": "this row (intake scripts: fetch.py, claims.py, compose.py, frame.py, build_row.py, vlib.py; vlib.py and fetch.py copied from intake/heteronymy-dodecad-20270101/scripts/, the rest written on its pattern, itself from operational-semiotics and longinus-on-the-sublime)",
                 "composer": "Claude (Opus 5.5), subagent, 2027-01-01", "spec": "EA-NEGONT-02 v0.10 (#1726)", "cuts": [],
                 "defining_material_read": [], "notes": ""},
 "derivatives": {"kernel": {"status": "composer-written", "derived_from": "the current composition, written by its composer under the brief (entries derived by build_row.py from the KO's archive claims)",
                            "note": "§8.2 derives the kernel mechanically from the frozen plan; this one was written by the composer, mechanical derivation pending."},
                 "delta": {"status": "current", "derived_from": "the current composition"}},
    }
