"""The fixed parts of the /non row speech-act-theory (2027-01-01): identity, status, case, rho, homonyms, negative,
composition. build_row.py fills the computed parts.
Adapted from intake/trust-cascade-through-provenance-erasure-20270101/scripts/frame.py."""

BRIEF = ("rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md (through BRIEF-NEW-ROWS-20270101-WAVE2.md and "
         "BRIEF-NEW-ROWS-CONTESTED-BASINS.md)")
RULING = ("the operator, 2027-01-01 14:49 EST: \"yup, lets do six rows and work through the whole suggested batch through received works and loci\"; "
          "the wiki layer, 15:04 and 15:16 EST: \"the main /non article ... should have more embedded links, like a wiki\" / \"the main /non entry should have images, too, "
          "gathered from a store of openly licensed images like unprimed chatgpt does, and the intake and generation process should cover embedded links, images, and formatting - bullets headings etc\"; "
          "composed against the entity and its sources wherever the entity was composed (the keying rule, ruled 2026-10-07 and 2026-11-25: \"for /non composition we need the entity and its "
          "sources to compose against, not the address\")")
DEFINING = [800, 798, 18, 38, 950, 317, 413, 153, 700, 910, 173]

ENTITY = ("speech-act theory: the account in the philosophy of language and linguistics, founded by J. L. Austin (the William James Lectures, Harvard, 1955; "
          "How to Do Things with Words, 1962) and developed by John Searle (Speech Acts, 1969; the classification of 1976; indirect speech acts, 1979), "
          "of utterances as acts: locutionary, illocutionary and perlocutionary acts, performatives and their felicity conditions, and the classes of illocutionary act")


def frame(eT, eE):
    return {
 "row": "speech-act-theory", "entity": "speech-act-theory", "name": "speech-act theory",
 "address": "speech-act theory",
 "addresses": [
  {"address": "speech-act theory", "slug": eT["slug"], "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
   "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
   "role": "the row's address and epoch (t₀ 2027-01-01): the entity's short name run bare by the operator to supply the entity's own composition (T) for this row (the registry's q_kind); the only Capture Registry entry whose q names the entity; a NEW address"},
 ],
 "epoch": "2027-01-01",
 "type": "C", "type_label": "C (a conventional reading holds it: a received theory of the philosophy of language on which the archive bears; #800 reads operative semiotics as its extension)",
 "surface": "Google AI Overview", "auth": "signed out, incognito",
 "status": {"procedure": "", "ledger": "", "frozen": False, "breaches": [], "checks": {},
            "amendments": "v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: \"yes. disambiguates.. adopted on all\": the ranked pool B_O and the absence type 'ranked, not composed' applied (§3.1, §6.2); ρ = disambiguates not needed (no homonym composed under ρ); ρ = substitution (proposed) not used; the wiki layer of §4.14 (2027-01-01) applied: sections, per-sentence links, Commons images",
            "ruling": RULING, "brief": BRIEF},
 "spec": "EA-NEGONT-02 v0.10, #1726",
 "ontology": {
  "composition": "equal",
  "composition_note": "The equal-terms case (§0.9, §4.1): the archive reads the field's entity as the entity, Austin's and Searle's theory as the reference works give it, and extends it: the performative carried from utterances to documents, metadata, schemas and machine-readable structures, the economic question of cost added (#800), the commons question added to the theory's field map (#798), institutional facts read as semantic capital (#18), and a genre of performatives that works without the institutional authority the theory's felicity conditions require (#413, #38, #950, #317). Every field claim is carried whole and composed as received, the archive's claims beside them in one claim space, ordered by dependency and by genealogy within each sense. The law of the suppressed witness does not apply: the field holds the ontology, however marginally (§0.10): the reference works already carry the performative beyond utterances, to laws, to economic and financial models and to agents' messages (B2), and the archive names Derrida and Butler as the field's own extensions (#38, #700).",
  "case": {"value": "equal",
           "statement": "The archive reads speech-act theory as the theory: Austin and Searle established that utterances can be performative, and operative semiotics extends the insight (#800); its settlement protocol gives the relation as its example of 'extends', which requires a genealogy (#173). What the archive adds is an extension of the performative's domain (documents, metadata, machine-readable structures), a cost question and a commons question, and a reading of its authority condition. Where an archive claim contradicts a field claim (the felicity conditions' requirement of an appropriate authority, F10 and F11, against the Grundrisse's operators, which 'do not' require institutional backing, #38, and the effective act, which works 'not through felicity conditions', #413), both are composed under P_coh within the one ontology (§1.2a guard), each with its source.",
           "loci": [
             {"dep": 800, "locus": "FAQ: How does operative semiotics relate to speech act theory?", "quote": "Operative semiotics extends this insight from utterances to documents, metadata, schemas, and machine-readable structures, and adds the economic question: what does the performance cost, and who pays?"},
             {"dep": 173, "locus": "Classify the relation", "quote": "X extends Y (operative semiotics extends speech act theory)"},
             {"dep": 798, "locus": "Performative Utterance and Speech Act Theory", "quote": "Operative object: the illocutionary act. Substrate: social convention. Target: institutional reality. Mechanism: conventional force. Commons question: not generally formalized in these terms."},
             {"dep": 38, "locus": "P.9 AUSTIN", "quote": "What the Grundrisse takes: Language does things. What the Grundrisse leaves: The institutional requirement."},
             {"dep": 413, "locus": "Abstract", "quote": "Effective Acts work not through felicity conditions but through witness accumulation, structural positioning, and the prophetic grammar that speaks what-should-be as what-is."}]},
  "rho": {"value": "extends",
          "statement": "ρ = extends (§1.2a; Appendix A): the archive reads E_F as the entity and adds senses and limits on the field's own object: the performative's domain extended from utterances to documents, metadata, schemas and machine-readable structures (#800, #910, #911, #317), the cost and commons questions (#800, #798), institutional facts as semantic capital (#18), performatives without institutional authority with the discipline's own falsifier (#413, #153, #38, #950, #700), and the unit carried into the classification of machine instructions and interfaces (#194, #1537, #796). Where the archive's genre contradicts the field's authority condition, both are composed with their sources.",
          "claims": ["D800-01", "D173-01", "D798-01", "D18-01", "D38-01", "D413-01", "D910-01", "D317-01", "D796-01"],
          "guard": "ρ = extends claims an addition and no more: the field's sources are carried whole at their dates and modality; the archive's extensions stand at their own grade (interpretation and stipulation; the interface reading a model proposition; its prediction and the effective act's falsifier stated, #796, #153).",
          "loci": ["#800 FAQ", "#173 Classify the relation", "#798 Performative Utterance and Speech Act Theory", "#38 P.9", "#413 Abstract"]},
  "receiving_texts": "none: ρ is not constructs; the field is the reference works and course pages as received",
 },
 "homonyms": {
  "names": [],
  "basis": "No homonym of the name is composed in the field at this address: every card and every ordinary result concerns the theory. Neighbours the archive and the field name, none a sense of the name: Saussure's parole, sometimes rendered 'speech act' (#288, #1102: 'Saussure's distinction between language system and speech act'); Searle's Chinese Room argument in the philosophy of mind (#106, #267 cite it), the same author and a different object; the theological 'speech-act' of the divine Word the archive reads in the Memra (#65, #978); Derrida's iterability and Butler's performativity, the field's own extensions of the performative (#38, #700). Neighbouring /non rows: operative semiotics (the archive's discipline that extends the theory), operational semiotics (Pearson's, which integrates speech acts into its operator strings, #1535), Peircean semiosis (the other predecessor #800 names).",
  "distinct_entities": ["Saussure's parole", "Searle's Chinese Room argument", "the Memra as divine speech-act (the archive's theological reading)", "performativity (Butler)", "iterability (Derrida)"],
  "rail_links": ["/non/operative-semiotics/", "/non/operational-semiotics/", "/non/peircean-semiosis/"],
  "substitutes": {"T": []},
  "register": {"address_1": {"slug": eT["slug"], "obs_id": eT["obs_id"]}},
 },
 "negative": {"exhibit": None, "decision": "no corrective exhibit (§4.11)",
              "reasoning": "§4.11 admits as N a seated composition at another address or surface that states the entity in a way the entry exists to correct. No such composition is seated: T is the only Capture Registry entry whose q names the entity, and no other entry's transcript was found composing the theory at another address (the rule in notes). T composes the theory at grain and is aligned as T; its one slip (the lectures called posthumous) is recorded in the delta."},
 "composition": {"source": "this row (intake scripts: fetch.py, claims.py, compose.py, frame.py, build_row.py, vlib.py, adapted from intake/trust-cascade-through-provenance-erasure-20270101/scripts/, themselves from operative-semiotics-20261231 and longinus-on-the-sublime-20261117)",
                 "composer": "Claude (Opus 5.5), subagent, 2027-01-01", "spec": "EA-NEGONT-02 v0.10 (#1726)", "cuts": [],
                 "defining_material_read": [], "notes": ""},
 "derivatives": {"kernel": {"status": "composer-written", "derived_from": "the current composition, written by its composer under the brief (entries derived by build_row.py from the KO's archive claims)",
                            "note": "§8.2 derives the kernel mechanically from the frozen plan; this one was written by the composer, mechanical derivation pending."},
                 "delta": {"status": "current", "derived_from": "the current composition"}},
    }
