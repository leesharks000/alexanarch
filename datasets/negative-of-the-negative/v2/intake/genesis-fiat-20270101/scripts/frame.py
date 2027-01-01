"""The fixed parts of the /non row genesis-fiat (2027-01-01): identity, status procedure, case, rho, homonyms, negative,
composition. build_row.py fills the computed parts. No place string of the capture is written here."""

BRIEF = "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md (through BRIEF-NEW-ROWS-20270101-WAVE2.md and BRIEF-NEW-ROWS-CONTESTED-BASINS.md)"
RULING = ("the operator, 2027-01-01 14:49 EST: \"yup, lets do six rows and work through the whole suggested batch through received works and loci\" "
          "(wave 3, the received works and loci); on the wiki layer, 15:04 and 15:16 EST (v0.11 draft §4.14); on T, 16:47 EST: \"i guess cut them but its relevant that location personalization is leaking so strongly, that contaminates the capture\"; "
          "under BRIEF-NEW-ROWS-CONTESTED-BASINS.md, whose ruling is carried: the operator, 2026-12-31 23:26 EST, \"lets proceed with the next batch of /non\"; composed against the entity and its sources wherever the entity was composed (the keying rule, "
          "ruled 2026-10-07 and 2026-11-25: \"for /non composition we need the entity and its sources to compose against, not the address\")")
DEFINING = [1484, 1458, 1486, 1757, 1611, 1785, 861, 1255, 1798]


def frame(eT, eE):
    return {
 "row": "genesis-fiat", "entity": "genesis-fiat", "address": "Genesis fiat",
 "addresses": [
  {"address": "Genesis fiat", "slug": "genesis-fiat-bare-aio-20270101", "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT["axn"],
   "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
   "role": "the row's address and epoch (t₀ 2027-01-01): the entity's short name run bare by the operator to supply its own composition (T); a NEW address, seated the same day with location personalization cut at intake"},
  {"address": "Longinus 9–10", "slug": "longinus-peri-hypsous-9-10-bare-aio-20270101", "addr_id": "ADDR-4639369888b3", "obs_id": "OBS-a187c4304a2c", "date": "2027-01-01",
   "role": "another address, the same day: the chapters that hold the passage, composed at grain with Genesis and Sappho in their places; ledgered (CAP-2); the seat of its own row, longinus-peri-hypsous-9-10"},
  {"address": "the Ω erratum", "slug": "omega-erratum-title-bare-aio-20270101", "addr_id": "ADDR-59d3cea73a28", "obs_id": "OBS-4acd9fa79438", "date": "2027-01-01",
   "role": "the defining paper's title, the same day: the archive's reading of the passage composed at grain; ledgered (CAP-3); the seat of its own row, omega-erratum-title"},
  {"address": "longinus on the sublime", "slug": "longinus-on-the-sublime-ai-mode-20261117", "addr_id": "ADDR-33356aaa6980", "obs_id": "OBS-5fd5782207c9", "date": "2026-11-17",
   "role": "another address (Google AI Mode): the treatise, with Genesis among its examples; ledgered (CAP-4); the seat of the row longinus-on-the-sublime"},
  {"address": "the Ω erratum — Sappho, Mother of the Logos: The Transmission Chain from Fragment 31 to the Apocalypse, with Longinus as the Key (v1.1)", "slug": "omega-erratum-exact-title-aio-20260914",
   "addr_id": "ADDR-a6d8be691de9", "obs_id": "OBS-f203d2097de5", "date": "2026-09-14",
   "role": "an earlier epoch in which the v1 row measured the entity (measured_untied, composed_sort 'omitted'; #1611 §3: 'absent') inside the paper's exact-title observation; recorded, not T, not aligned; ledgered (CAP-5)"},
 ],
 "epoch": "2027-01-01",
 "type": "C (a received locus: the passage On the Sublime 9.9 and the verse it quotes, Genesis 1:3 and 1:9, with their received account; read from the defining paper, #1484 §II and §VIII, which takes the field's passage as its object and reads it at the hard centre of its rings; panel type C, v1 concept_type C)",
 "surface": "Google AI Overview", "auth": "signed out, incognito",
 "status": {"procedure": "", "ledger": "", "frozen": False, "breaches": [], "checks": {},
            "amendments": "v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: \"yes. disambiguates.. adopted on all\": ρ_homonym = disambiguates for the homonyms of the two words (§1.2a); the ranked pool B_O and the absence type 'ranked, not composed' applied (§3.1, §6.2); the wiki layer (§4.14: sections, links, images) applied. ρ = substitution (proposed, not adopted) is not read as ρ: the registry's 'ontology substitution' at T is carried as the delta's typing of the transcript, a property of T and not a relation of the entity",
            "ruling": RULING, "brief": BRIEF},
 "spec": "EA-NEGONT-02 v0.10, #1726",
 "ontology": {
  "composition": "equal",
  "composition_note": "equal (§1.2a, ρ = extends): the archive takes the field's passage as the entity, On the Sublime 9.9 quoting Genesis 1:3 and 1:9, and adds a reading of its grammar and its place in the treatise (the command without executor; three peaks under one grammar; the circuit), graded by rings, with the attribution and the route of the citation left open. Field and archive claims ordered together by the entity's dependency (the passage, the verse, the source, the reception, the reading, its grades, the other objects of the name, the compositions). Force unchanged (§0.10): the rings, the falsifiers and the conjectural pathway are composed at their grade.",
  "case": {"value": "equal",
           "statement": "Read from the defining papers. #1484 takes the field's passage as its object: 'The only quotation of Genesis in all of pagan criticism' (§II), read at the hard centre of its rings (§0), the pathway left conjectural (§IV) and the attribution not adjudicated (§II). #1458 holds what is demonstrable (the creative utterance received as Greek literary language) and what is not known (the Hebrew dābār; the route), and calls the meeting a junction. Nothing in the papers reads the field's passage as another object or as made by reception: the archive extends.",
           "loci": [
             {"dep": 1484, "locus": "§II 9.9 — the fiat", "quote": "The only quotation of Genesis in all of pagan criticism — and the lawgiver is praised precisely as a writer"},
             {"dep": 1484, "locus": "§II 9.9 — the fiat", "quote": "And its verb is a third-person imperative: γενέσθω, *let there be* — a command issued to no addressed executor; the light is ordered into being with nobody to obey."},
             {"dep": 1484, "locus": "§0", "quote": "Longinus 9–10, where Ajax, Genesis and Sappho stand adjacent under one grammar"},
             {"dep": 1484, "locus": "§II", "quote": "I do not adjudicate the attribution."},
             {"dep": 1458, "locus": "§IX On dabar", "quote": "What is demonstrable is that Longinus receives **the Genesis creative utterance as Greek literary language**"}]},
  "rho": {"value": "extends",
          "statement": "ρ = extends (§1.2a; Appendix A): the archive reads E_F as the entity, the passage of On the Sublime that quotes the lawgiver's 'Let there be light', and adds mechanisms and limits on the field's own object: the verb as a command with no addressed executor, the passage as the cosmological case of the treatise's withheld-agent construction beside 9.2 and 10.1–3, the citation formula given to Moses and withheld from Sappho, the root from φῶς to φαίνομαι, Philo's gloss read as the same construction, and the grades (the juxtaposition hard; the pathway conjectural; the intention a reading).",
          "claims": ["D1484-01", "D1484-02", "D1484-03", "D1484-05", "D1484-06", "D1484-10", "D1484-11", "D1458-03"],
          "guard": "ρ = extends claims additions on the field's object and no more; it makes no field source wrong at its date and raises no force (§0.10): the outer-ring reading of John 1:14 is composed as hypothesis, the resonance with Genesis 2:7 as resonance, the route of the citation as unresolved.",
          "loci": ["#1484 §0", "#1484 §II", "#1484 §IV", "#1484 §VIII", "#1458 §IV", "#1458 §IX", "#1458 §XII.1"]},
  "rho_homonym": {"value": "disambiguates",
                  "statement": "ρ_homonym = disambiguates (v0.11 §1.2a): the two words of the name each name other objects, Fiat the Italian automobile manufacturer (and its tractor company, now New Holland Agriculture), Genesis the luxury brand of Hyundai Motor Group, a dealership whose name joins the two brands, fiat money, the religious movement Fiat Lux; same words, different objects, each composed in its own terms in the KO's list of other objects of the name. The guard holds: the distinction claims a difference of object and no more.",
                  "objects": ["Fiat (the automobile manufacturer; Fiat Trattori)", "Genesis (Hyundai Motor Group's luxury brand)", "the dealerships T composes", "fiat money", "Fiat Lux (new religious movement)"],
                  "claims": ["F28", "F29", "F30", "F31", "F32", "F34", "F35", "F36"],
                  "note": "the registry's typing of T, 'ontology substitution' (the operator's term, 2026-12-27), is a property of the transcript: at T the homonyms stand in the entity's place (delta); the relation of the entity to its homonyms is disambiguation",
                  "breach": False},
  "receiving_texts": "none (the equal-terms rule: every field claim composed as received)",
 },
 "homonyms": {
  "names": ["Fiat (the Italian automobile manufacturer; Fiat Trattori, now New Holland Agriculture)", "Genesis (Hyundai Motor Group's luxury vehicle brand)", "a closed Alfa Romeo and FIAT dealership whose name joins the two brands, and a nearby Genesis-brand dealer (composed by T)", "the Genesis tractor of Ford New Holland (named in T)", "fiat money; Fiat Lux (new religious movement); Let There Be Light and Fiat Lux (disambiguations)"],
  "basis": "The two words of the address each name other objects, listed by the reference works (B7 Fiat (disambiguation); B8 Genesis Motor; B10 Wikidata) and composed by T. None is a sense of the passage. On the archive's side the word fiat is used in other senses (fiat money, 'by fiat') in deposits the string pass read and did not admit.",
  "distinct_entities": ["Fiat (F28, F29)", "Genesis Motor (F31)", "fiat money (F30)", "Fiat Lux (F32)", "the dealerships at the address (F34–F36; T1-1, T1-4)"],
  "rail_links": ["/non/longinus-on-the-sublime/", "/non/sappho-31/", "/non/the-logos/", "/non/omega-erratum-title/", "/non/longinus-peri-hypsous-9-10/", "/non/philo-seal-cosmology/", "/non/catullus-51/", "/non/revelation-white-stone/"],
  "rail_links_note": "the first four are seated rows; the last four are rows of this batch composed in parallel (linked by path)",
  "substitutes": {"T": ["a closed Alfa Romeo and FIAT dealership (T1-1, T1-2)", "a Genesis-brand dealer (T1-4)", "Fiat's 1991 purchase of Ford New Holland and the Genesis tractor (T1-5)"]},
  "register": {"address_1": {"slug": "genesis-fiat-bare-aio-20270101", "obs_id": eT["obs_id"]}},
 },
 "negative": {"exhibit": None, "decision": "no corrective exhibit (§4.11)",
              "reasoning": "§4.11 admits as N a seated composition at another address that states the entity in a way the entry exists to correct. None does: at 'Longinus 9–10' (2027-01-01) and 'longinus on the sublime' (2026-11-17) the passage is composed in its place at the field's grain, and at the Ω erratum's title it is composed at the archive's; the v1 row's measured epoch (2026-09-14) composed it absent. T itself composes no sense of the entity. These are carried in the KO's account of the compositions (¶8) and the kernel, with the registry's records (CAP-1 to CAP-5)."},
 "composition": {"source": "this row (intake scripts: fetch.py, claims.py, compose.py, frame.py, build_row.py, vlib.py, check_quotes.py, derive_wikitext.py; adapted from intake/the-logos-20270101/scripts/, itself from operative-semiotics-20261231 and longinus-on-the-sublime-20261117)",
                 "composer": "Claude (Opus 5.5), subagent, 2027-01-01", "spec": "EA-NEGONT-02 v0.10 (#1726)", "cuts": [],
                 "defining_material_read": [], "notes": ""},
 "derivatives": {"kernel": {"status": "composer-written", "derived_from": "the current composition, written by its composer under the brief (entries derived by build_row.py from the KO's archive claims)",
                            "note": "§8.2 derives the kernel mechanically from the frozen plan; this one was written by the composer, mechanical derivation pending."},
                 "delta": {"status": "current", "derived_from": "the current composition"}},
    }
