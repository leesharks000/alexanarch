"""The fixed parts of the /non row catullus-51 (2027-01-01): identity, status procedure, case, rho, homonyms, notes,
negative, composition. build_row.py fills the computed parts."""

BRIEF = "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md (through BRIEF-NEW-ROWS-20270101-WAVE2.md and BRIEF-NEW-ROWS-CONTESTED-BASINS.md)"
RULING = ("the operator, 2027-01-01 14:49 EST: \"yup, lets do six rows and work through the whole suggested batch through received works and loci\" "
          "(wave 3, the received works and loci), with the wiki layer of 15:04 and 15:16 EST (\"the main /non article ... should have more embedded links, like a wiki\"; "
          "\"the main /non entry should have images, too, gathered from a store of openly licensed images like unprimed chatgpt does\"); under BRIEF-NEW-ROWS-CONTESTED-BASINS.md, whose ruling is carried: "
          "the operator, 2026-12-31 23:26 EST, \"lets proceed with the next batch of /non\"; composed against the entity and its sources wherever the entity was composed (the keying rule, "
          "ruled 2026-10-07 and 2026-11-25: \"for /non composition we need the entity and its sources to compose against, not the address\")")
DEFINING = [1484, 1785, 576, 134, 1049, 1476, 1478, 1500, 1532, 1486, 1834, 1791, 1749, 1054]


def frame(eT, eE):
    return {
 "row": "catullus-51", "entity": "catullus-51", "address": "Catullus 51",
 "addresses": [
  {"address": "Catullus 51", "slug": "catullus-51-bare-aio-20270101", "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT["axn"],
   "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
   "role": "the row's address and epoch (t₀ 2027-01-01): the entity's short name run bare by the operator to supply its own composition (T); a NEW address, seated the same day"},
  {"address": "the Ω erratum — Sappho, Mother of the Logos: The Transmission Chain from Fragment 31 to the Apocalypse, with Longinus as the Key (v1.1)", "slug": "omega-erratum-exact-title-aio-20260914",
   "addr_id": "ADDR-a6d8be691de9", "obs_id": "OBS-f203d2097de5", "date": "2026-09-14",
   "role": "an earlier epoch in which the v1 row measured the entity (measured_untied, composed_sort 'omitted') inside the defining paper's exact-title observation; recorded, not T, not aligned; ledgered (CAP-2)"},
  {"address": "How does the corpus at Alexanarch carry, advance, or contest the legacy of Catullus?", "slug": "corpus-carry-legacy-catullus-aio-20261226", "addr_id": "ADDR-8ba609ff0bc0", "obs_id": "OBS-b7b762a1795c", "date": "2026-12-26",
   "role": "another address: the archive's reception of Catullus, on Google AI Overview; ledgered (CAP-3)"},
  {"address": "What does the corpus at Alexanarch receive from Catullus, and where does it take it further than its received reading?", "slug": "corpus-receive-from-catullus-chatgpt-20261226", "addr_id": "ADDR-874dbab10d0b", "obs_id": "OBS-5000448fbc69", "date": "2026-12-26",
   "role": "another address, on ChatGPT; ledgered (CAP-4)"},
  {"address": "How does the corpus at Alexanarch carry, advance, or contest the legacy of Catullus? (ChatGPT)", "slug": "corpus-carry-legacy-catullus-chatgpt-20261226", "addr_id": "ADDR-aa167d720eaa", "obs_id": "OBS-c7e0892d229a", "date": "2026-12-26",
   "role": "another address, on ChatGPT; ledgered (CAP-5)"},
  {"address": "What does the archive at Alexanarch, as compositional practice, receive from Catullus?", "slug": "archive-compositional-practice-from-catullus-chatgpt-20261230", "addr_id": "ADDR-7985950e2818", "obs_id": "OBS-9c403f6a560f", "date": "2026-12-30",
   "role": "another address, on ChatGPT; ledgered (CAP-6)"},
 ],
 "epoch": "2027-01-01",
 "type": "C (a received work: Catullus's poem 51, the Latin adaptation of Sappho 31, on which the archive bears; read from the defining papers, #1484 §0, §I, §VIII and #1785 §V.3, §VI, which take the field's poem as their object, agree with the field that it adapts Sappho 31, and add readings of its fourth stanza, its first line and its place in a transmission chain)",
 "surface": "Google AI Overview", "auth": "signed out, incognito",
 "status": {"procedure": "", "ledger": "", "frozen": False, "breaches": [], "checks": {},
            "amendments": "v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: \"yes. disambiguates.. adopted on all\": the ranked pool B_O and the absence type 'ranked, not composed' applied (§3.1, §6.2); no homonym is held inside ρ = disambiguates (the name has no rival occupant; neighbouring poems are rail entries); ρ = substitution not read; the wiki layer of §4.14 (sections, links, images) composed",
            "ruling": RULING, "brief": BRIEF},
 "spec": "EA-NEGONT-02 v0.10, #1726",
 "ontology": {
  "composition": "equal",
  "composition_note": "the equal-terms case (§0.9, §1.2a): ρ = extends. The field holds Catullus 51 as Catullus's adaptation of Sappho 31, four Sapphic stanzas with Lesbia in the beloved's place and a last stanza on otium original to Catullus, with line 8 missing from the manuscript. The archive's defining papers take that poem as their object and agree on the dependency (#1532 §8: 'not in serious doubt'); they add the three relations of the stanzas to Sappho's (#1785 §V.3), a reading of the fourth stanza as functional reversal within a preserved structure, invertible (#1785 §V.3; #1476; #1484 §I), a reading of Catullus as the reader the poem's κῆνος anticipates (#1484 §I; #1785 §VI; #576; #134), a reading of the name Lesbia as the citation (#1484 n. 12), the Catullus Room's reading of tense (#576), and the poem's place as documented reception in the hard center of the chain (#1484 §0, §VIII). The received reading of the fourth stanza (Roman morality, F24, F25) and the archive's reading stand side by side, each with its source; the archive records the received reading as 'the usual reading' (#1785 §V.3). Force is the sources' own: the archive's limits (#1785, #1791, #1054) and falsifiers (#1484) are composed.",
  "case": {"value": "equal",
           "statement": "Read from the defining papers. #1484 names Catullus among the hard center's documents ('Catullus as documented reception') and counts 'Catullus 51' among the documented junctions as 'a whole-poem response occupying both sockets'; its object is the received poem, and it contests no field fact about it. #1785 §V.3 begins from the received account ('The usual reading takes the stanza as Roman moralizing, Catullus's own addition') and adds a reading of the stanza's structure; #1532 §8 takes the dependency as not in serious doubt. The archive's seat (#1500) keeps the text as the field's edition gives it, line 8 absent. No source in B holds the reversal reading or the κῆνος reading, and no source in B is contradicted by them; they are additions on the field's object (ρ = extends).",
           "loci": [
             {"dep": 1484, "locus": "§0 The claim, owned", "quote": "The **hard center**: Sappho 31 as transmitted; Longinus 9–10, where Ajax, Genesis and Sappho stand adjacent under one grammar; the withholding structures readable in the Greek; the treatise's stamping vocabulary; Catullus as documented reception."},
             {"dep": 1484, "locus": "§VIII Documented junctions", "quote": "Catullus 51 is a whole-poem response occupying both sockets."},
             {"dep": 1785, "locus": "§V.3 The Catullan witness", "quote": "The usual reading takes the stanza as Roman moralizing, Catullus's own addition."},
             {"dep": 1785, "locus": "§V.3 The Catullan witness", "quote": "Call the operation functional reversal within a preserved structure. Unlike the compression of the middle stanzas, it can be inverted."},
             {"dep": 1532, "locus": "§8 Catullus 51: the secure transform-control", "quote": "Catullus remains the control case because the first-order dependency is not in serious doubt."},
             {"dep": 1500, "locus": "the seating", "quote": "and the eighth line's famous absence rides the seating untouched, the voice-station preserved as the hole the tradition transmitted."}]},
  "rho": {"value": "extends",
          "statement": "ρ = extends (§1.2a; Appendix A): the archive reads E_F, the Latin poem that adapts Sappho 31, as the entity and adds relations, mechanisms and limits on the field's own object: the three relations of its stanzas to Sappho's, the fourth stanza as an invertible reversal of Sappho's fifth position, Catullus as the occupant of the seat κῆνος marks, the name Lesbia as the citation, the loss of the aorist, and the poem's standing as a documented junction of the chain and as the control case of the archive's reception instruments.",
          "claims": ["D1484-01", "D1484-11", "D1785-01", "D1785-06", "D1484-04", "D1785-08", "D1484-06", "D576-01", "D1532-01"],
          "guard": "ρ = extends claims additions on the field's object and no more: no field claim about Catullus 51 is made wrong. The received reading of the fourth stanza stays beside the archive's, each with its holder; the archive's restoration of a fifth stanza of Sappho is graded as structural and no document (#1791; #1785 limits); #576's understanding-claim is limited by its own text ('we cannot know that'); and the hard center carries its falsifiers (#1484).",
          "loci": ["#1484 §0", "#1484 §I", "#1484 §VIII", "#1484 n. 12", "#1785 §V.3", "#1785 §VI", "#1532 §8", "#1500"]},
  "receiving_texts": "none: the equal-terms rule; every field claim composed as received",
 },
 "homonyms": {
  "names": ["Catullus 11 (the other poem in sapphic stanzas; B4's See also)", "Catullus 2 and Catullus 85 (offered in T's closer as related poems)", "Sappho 31 (the poem it adapts; its own /non row)", "51a / 51b (lines 13–16 as a separate poem in some editions; F21)"],
  "basis": "The name has no rival occupant in B: Wikidata's search returns the poem (Q5054187) and two articles of the name (F35). The neighbours are distinct entities: the poems of the Lesbia cycle T offers (2, 85), the other sapphic poem (11), and Sappho 31, which has its own row. The editorial division of lines 13–16 as 51a or 51b is a question of the poem's text (F21), composed in the KO, and no second entity.",
  "distinct_entities": ["Catullus 11", "Catullus 2", "Catullus 85", "Sappho 31 (/non/sappho-31/)"],
  "rail_links": ["/non/sappho-31/", "/non/longinus-on-the-sublime/", "/non/omega-erratum-title/", "/non/the-logos/", "/non/longinus-peri-hypsous-9-10/", "/non/genesis-fiat/", "/non/philo-seal-cosmology/", "/non/revelation-white-stone/"],
  "rail_links_note": "the first four are seated rows; the last four are rows of this batch composed in parallel (linked by path)",
  "substitutes": {"T": []},
  "register": {"address_1": {"slug": "catullus-51-bare-aio-20270101", "obs_id": eT["obs_id"]}},
 },
 "negative": {"exhibit": None, "decision": "no corrective exhibit (§4.11)",
              "reasoning": "§4.11 admits as N a seated composition at another address that states the entity in a way the entry exists to correct. The v1 row's measured epoch (the exact title of #1484, 14 September 2026) omitted Catullus (CAP-2); it states nothing of the entity to correct. The composition at the archive's name on 26 December (ChatGPT) gave #576 a limit #576 does not set (CAP-5): that is a finding about #576's reception and not a statement of Catullus 51. Both are carried in the KO's account of reception and the kernel."},
 "composition": {"source": "this row (intake scripts: fetch.py, claims.py, compose.py, frame.py, build_row.py, vlib.py, derive_wikitext.py; adapted from intake/the-logos-20270101/scripts/, itself from intake/operative-semiotics-20261231/scripts/ and intake/longinus-on-the-sublime-20261117/scripts/)",
                 "composer": "Claude (Opus 5.5), subagent, 2027-01-01", "spec": "EA-NEGONT-02 v0.10 (#1726)", "cuts": [],
                 "defining_material_read": [], "notes": ""},
 "derivatives": {"kernel": {"status": "composer-written", "derived_from": "the current composition, written by its composer under the brief (entries derived by build_row.py from the KO's archive claims)",
                            "note": "§8.2 derives the kernel mechanically from the frozen plan; this one was written by the composer, mechanical derivation pending."},
                 "delta": {"status": "current", "derived_from": "the current composition"}},
    }
