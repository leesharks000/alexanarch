"""The fixed parts of the /non row mpai-packet (2026-12-31): identity, status, case, ρ and ρ_homonym, delta prose,
homonyms, notes, composition. build_row.py fills the computed parts. Adapted from the longinus-on-the-sublime
intake's frame.py, in the shape of rows/provenance-erasure-rate.json."""

from claims import SLUG_T, SLUG_X, SLUG_C, SLUG_G, SLUG_D, SLUG_F, SLUG_S

PROCEDURE_RULING = ("Keyed to the entity and its sources wherever the entity was composed (the keying rule, ruled 2026-10-07 and 2026-11-25: "
                    "'for /non composition we need the entity and its sources to compose against, not the address'); composed under "
                    "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-CONTESTED-BASINS.md, on the operator's words of 2026-12-31 23:26 EST "
                    "('lets proceed with the next batch of /non'; 'Contested basins first'), the archive's concepts where erasure or displacement "
                    "of its provenance is active")
AMEND = ("v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: "
         "\"yes. disambiguates.. adopted on all\": ρ = disambiguates an adopted value (§1.2a); the ranked pool B_O (§3.1) and the absence type "
         "'ranked, not composed' (§6.2) applied")
DEFINING = [205, 206, 656, 103, 1677, 703, 726, 711, 1541, 1545, 1644]


def frame(eT, eX, eC):
    capT = f"Capture Registry {SLUG_T} ({eT['obs_id']}, {eT['addr_id']}, {eT['axn']}; address 'metadata packet', Google AI Overview expanded into AI Mode, signed out, incognito, 2026-10-27)"
    return {
 "row": "mpai-packet", "entity": "mpai-packet", "address": "metadata packet",
 "addresses": [
   {"address": "metadata packet", "slug": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT["axn"],
    "surface": "Google AI Overview (expanded into AI Mode)", "date": "2026-10-27", "role": "T (the entity's bare composition at its own address nearest the epoch)"},
   {"address": "\"metadata packet\"", "slug": SLUG_X, "addr_id": eX["addr_id"], "obs_id": eX["obs_id"], "axn": eX["axn"],
    "surface": "Google AI Overview (expanded into AI Mode)", "date": "2026-10-27", "role": "same-day counterpart under the exact-match operator (record; not T)"},
   {"address": "Characterize the concept of Metadata Packet in the terms of the archive that developed it. Ground in archival context.", "slug": SLUG_C,
    "addr_id": eC["addr_id"], "obs_id": eC["obs_id"], "axn": eC["axn"], "surface": "Google AI Overview", "date": "2026-12-30",
    "role": "conditioned counterpart, EA-ES-PC-01 PC-0226 (record; not T); its page's organic results are the row's recorded ranked pool B_O"}],
 "epoch": "2026-10-27",
 "type": "I (a function of the archive's infrastructure: the Metadata Packet for AI Indexing, the archive's genre of retrieval-architecture document, its specification (v1.0 #656; v2.0 #1677) and its catalog, metadatapacket.dev; its name held in the field also by packet metadata, the reverse compound, and by older exact-order technical uses)",
 "surface": "Google AI Overview (expanded into AI Mode)", "auth": "signed out, incognito",
 "status": {"procedure": "", "ledger": "", "frozen": False, "breaches": [], "checks": {}, "amendments": AMEND},
 "spec": "EA-NEGONT-02 v0.10, #1726 (with the v0.11 draft amendments)",
 "objects": {},
 "delta": {},
 "kernel": [], "kernel_T": [],
 "ledger": {"archive": "datasets/negative-of-the-negative/v2/ledgers/mpai-packet/ledger-archive.json",
            "field": "datasets/negative-of-the-negative/v2/ledgers/mpai-packet/field.json",
            "selection": "datasets/negative-of-the-negative/v2/traversal/mpai-packet/",
            "config": "datasets/negative-of-the-negative/v2/traversal/mpai-packet/config.json",
            "intake": "datasets/negative-of-the-negative/v2/intake/mpai-packet-20261231/", "audit": None},
 "ontology": {
  "composition": "archive",
  "composition_note": "composed in the archive's ontology (v0.10 §1.2a: ρ = revises 'is composed in the archive's ontology by definition'), not by the law of the suppressed witness: the field itself carries the archive's sense (B3, B4 on T's rail; B10–B12 in B_R). The name's homonyms, packet metadata and the exact-order technical uses, are not left on the rail outside ρ: the defining paper for the name (#103) holds them as objects of the archive's ontology, different objects in different domains, so they are composed in the KO under ρ = disambiguates and their claims carried whole and translated as received (§4.3, §5.9).",
  "case": {"value": "archive (ρ = revises)",
           "statement": "The archive reads the field's archive sense of the entity (the Medium specification and #103's record page on T's rail; the catalog, its specification page and its data in B_R) as its own statements of the genre at several dates, and keeps, narrows or withdraws each by locus: v1.0's definition and seven components kept as v2.0's component layer, the sixth re-anchored from DOIs to AXN identifiers since 19 June 2026 (#1677 §0, §3, §9); the page form deposited, its pointer to #987 recorded as wrong (#1677 §0); #103's 'DOI-anchored' and 'deposited on Zenodo with a DOI' (May 2026) superseded by the deposit rule of §9; metadatapacket.org's primacy (May) succeeded by the catalog at metadatapacket.dev. The field's other senses under the name, packet metadata and the engineering exact-order uses, are held as different objects of the same name (#103 §1, §2.3, §3.2), each original to its own domain and older than the discipline, none claimed (ρ = disambiguates).",
           "loci": [
             {"dep": 1677, "locus": "head", "quote": "Supersedes: Metadata Packet for AI Indexing: A Formal Specification for Entity-Level Retrieval Architecture v1.0 (#656, AXN:0206, 2026-04-14; DOI 10.5281/zenodo.19578086, severed 2026-06-19)"},
             {"dep": 1677, "locus": "§0", "quote": "That pointer was wrong, and packets citing \"the specification (#987)\" inherited it."},
             {"dep": 1677, "locus": "§0", "quote": "keeps the seven components of v1.0 as the component layer every packet holds"},
             {"dep": 1677, "locus": "§3, component 6", "quote": "Since 2026-06-19 these are AXN identifiers with their record URLs; a work's former DOI is listed as a former identifier (§9)."},
             {"dep": 1677, "locus": "§10", "quote": "A packet's deposited bytes are not changed after deposit."},
             {"dep": 103, "locus": "§1.1", "quote": "This packet is a metadata packet. It is deposited on Zenodo with a DOI."},
             {"dep": 103, "locus": "§1, Canonical Claim", "quote": "They are different objects in different domains."}]},
  "E_F": {"type": "I (the archive's genre, met in the field under a name that other objects also hold)",
          "definition": "the metadata packet as the disclosed field gives it: at the bare string, packet metadata, the header information of a network packet (HAProxy), composed for the requested name; the archive's Metadata Packet for AI Indexing, a structured, machine-readable document for AI retrieval systems and knowledge graphs specified by Lee Sharks (Medium, 14 April 2026), defined on #103's record page as a DOI-anchored scholarly document and distinguished there from packet metadata, founded by Lee Sharks (2025) in the Semantic Economy Institute, with four types; and, in the packet's own order, older technical objects: MS-WMSP's $M (Metadata) packet, NDN's metadata packet, KLV metadata packets in video, GIP metadata packets; in B_R the catalog's AXN-anchored disambiguation deposit (92 packets on its home page, 119 entries in its data), the specification page of v2.0, no Wikipedia article (Flash Video and HDMI use the phrase in their own senses), Wikidata unreachable",
          "claims": []},
  "E_A": {"definition": "the archive's Metadata Packet for AI Indexing: a structured document, readable by human reviewers and AI retrieval and synthesis systems, that anchors an entity in the substrate of AI knowledge graphs so that compositions keep its identity, attribution and difference from its neighbours (#1677 §1); first attested on 1 January 2026 (#205, #206), founded by Lee Sharks in 2025 within the Semantic Economy Institute (#103 §2.1), specified as seven components at v1.0 (#656, 14 April 2026), disambiguated from packet metadata and the exact-order technical uses at #103 (14 May 2026), carried on the page form (14 July) and deposited as v2.0 (#1677, 13 October 2026) with four types, the component layer, fourteen required and ten established sections, the tooth, confidence registers, structural authority, LFB measurement, AXN deposit and errata; indexed by the catalog metadatapacket.dev; in its ontology the reverse compound and the exact-order uses are different objects of the same name (ρ = disambiguates)",
          "claims": ["A1677-01", "A1677-02", "A205-01", "A103-04", "A656-01", "A656-02", "A103-01", "A1677-05", "A1677-11", "A1677-16", "A1677-24", "A1677-26", "A1677-28"],
          "defining_papers": DEFINING,
          "defining_records": [capT, f"Capture Registry {SLUG_X} ({eX['obs_id']}, {eX['addr_id']})", f"Capture Registry {SLUG_C} ({eC['obs_id']}, {eC['addr_id']})"]},
  "rho": {"value": "revises",
          "statement": "ρ = revises (§1.2a; Appendix D): the archive reads E_F's archive sense as its own earlier statements of the genre and keeps, narrows or withdraws each by locus (#1677 head, §0, §3 component 6, §9, §10, §11; #103 §1.1, §2.1); it claims nothing against the field's other sources at their dates.",
          "claims": ["A1677-30", "A1677-04", "A1677-05", "A1677-13", "A1677-27", "A1677-29", "A103-13", "A103-14", "A103-15"],
          "guard": "ρ = revises claims the archive restated its own entity at the loci given and does not make the field's sources wrong at their dates: the Medium specification (B3) and #103's page (B4) are the archive's own statements of April and May 2026, carried as received and translated by the deposits that keep or narrow them.",
          "loci": ["#1677 head", "#1677 §0", "#1677 §3 component 6", "#1677 §9", "#1677 §10", "#103 §1.1"]},
  "rho_homonym": {"value": "disambiguates",
          "statement": "The relation of E_A to the other objects the field holds under the name is neither constructs, revises nor extends: #103 reads packet metadata, the reverse compound, as a different object in a different domain, and the exact-order technical uses as older adjacent uses of the same phrase, acknowledged and not claimed (#103 §1, §2.2, §2.3, §3.1, §3.2). The value is adopted (v0.11 draft §1.2a). It claims a difference of object and no more: it makes neither the network-forensics concept nor NDN's, Microsoft's, SMPTE's or HDMI's packets wrong, and it assigns no priority beyond the dates each source carries; the engineering uses are older than the discipline (#103 §2.3: 'a preexisting phrase-space'). The field's further exact-order uses read in this row (NDN, KLV/SMPTE, GIP, Flash Video, HDMI) are not among those #103 §2.3 lists; the packet does not claim to exhaust them (CAP-1-06), and they are composed under the same value. The acronym's other holders (the catalog's note: a standards association and two associations in India) are held the same way.",
          "loci": [
            {"dep": 103, "locus": "§1, Canonical Claim", "quote": "\"Metadata packet\" and \"packet metadata\" are not the same concept in different order. They are different objects in different domains."},
            {"dep": 103, "locus": "§2.3", "quote": "These are not collisions to be resolved by the MPAI discipline; they are adjacent uses to be acknowledged."},
            {"dep": 103, "locus": "§3.2", "quote": "Outside the MPAI retrieval basin, \"metadata packet\" may also refer to older technical packet formats (see §2.3); those are separate legacy uses, not MPAI and not packet metadata."},
            {"dep": 103, "locus": "§1, Canonical Claim", "quote": "This packet does not claim universal ownership of the phrase in every domain."}],
          "claims": ["A103-01", "A103-05", "A103-06", "A103-07", "A103-08", "A103-09", "A103-02"],
          "status": "adopted (§1.2a, " + AMEND + ")"},
  "translation": [], "receiving_texts": "none: the field's senses are not receptions of the archive's (ρ is not constructs); the archive's own pages (B3, B4, B10–B12) are translated by the deposits that state, keep or narrow the same claims; the homonyms' claims are carried from their own published texts as received"},
 "homonyms": {"names": ["packet metadata (network engineering and forensics; the reverse compound)", "$M (Metadata) packet (Microsoft MS-WMSP)", "metadata packet (Named Data Networking, Metadata Retrieval Protocol)", "KLV metadata packet (SMPTE video engineering)", "metadata packet (Microsoft Gaming Input Protocol, MS-GIPUSB)", "metadata packet (Flash Video stream; HDMI gamut metadata packet)", "MPAI (Moving Picture, Audio and Data Coding by Artificial Intelligence, a standards association)"],
              "basis": "The phrase is held in the field by the reverse compound at the bare string (T turns 1 and 2; B8) and by older exact-order technical uses on T's rail (B2, B5, B6, B7) and in Wikipedia's search (B13: Flash Video, HDMI). #103 holds the reverse compound as the central disambiguation target and the exact-order uses as adjacent uses, not claimed (§2.3, §3.2); they are composed in the KO under ρ = disambiguates, not left on the rail. The acronym's other holders are named by the catalog (B10). Neighbours in the archive, not homonyms: SPXI (/non/spxi/), the Holographic Kernel packets, OCTANG (superseded for provenance-collision work, #1878).",
              "distinct_entities": ["packet metadata (B8 F26; #103 §2.2)", "MS-WMSP $M (Metadata) packet (B2)", "NDN metadata packet (B5)", "KLV metadata packet (B6)", "GIP metadata packet (B7)", "Flash Video metadata packet; HDMI gamut metadata packet (B13)", "MPAI, the standards association (B10)", "SPXI, the archive's protocol (/non/spxi/)"],
              "substitutes": {"T": ["T1-1: packet metadata for the requested 'metadata packet'", "T1-5: 'A metadata packet (or packet metadata)', the two orders as one object"]},
              "register": {"address_1": {"slug": SLUG_T, "obs_id": eT["obs_id"]}}},
 "negative": {"exhibit": None, "decision": "no corrective exhibit (§4.11)",
              "reasoning": "§4.11 admits as N a seated composition at another address or surface that states the entity in a way the entry exists to correct, outside B and outside the alignments of §6. The compositions the row answers are T's own turns at its own address, measured by the delta; the same-day run under the exact-match operator (metadata-packet-exact-aio-20261027) composes the same opening copy and is recorded as a counterpart (CAP-2), its moves in the KO's reception analysis. Entering it again as N would count one composition's copy twice. If a later epoch at another address composes the two orders as one object, or the severed identifier as current, that composition is the first candidate N."},
 "composition": {"source": "this row (composed directly under rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-CONTESTED-BASINS.md)",
                 "composer": "Claude (Opus 5.5), subagent, 2026-12-31", "spec": "EA-NEGONT-02 v0.10 (#1726)",
                 "defining_material_read": [
                   {"what": "the brief and its chain", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md; v09/BRIEF.md (Decide the case, Compose)", "read": "whole"},
                   {"what": "specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§§0–11 whole; the appendices at their heads"},
                   {"what": "v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
                   {"what": "exemplar rows", "file": "datasets/negative-of-the-negative/v2/rows/provenance-erasure-rate.json, provenance-erasure.json, longinus-on-the-sublime.json (and its intake scripts)", "read": "structure field by field; provenance-erasure-rate.json at status, objects.T, ontology, delta, field_by_origin.pool_ranked, homonyms, negative, kernel"},
                   {"what": "#1677, MPAI Formal Specification v2.0", "file": "data/texts/AXN-06F3-text.md", "read": "whole"},
                   {"what": "#656, MPAI Formal Specification v1.0 (EA-META-01)", "file": "data/texts/AXN-0206-text.md", "read": "whole"},
                   {"what": "#103, EA-MPAI-META-01 v1.1 (and #1372, its recovered copy)", "file": "data/texts/AXN-027D-text.md; AXN-056D-text.md", "read": "whole; #1372 compared with #103 (same text under recovered front matter)"},
                   {"what": "#205, #206 (the first packets, 1 January 2026)", "file": "data/texts/AXN-0005-text.md, AXN-0006-text.md", "read": "#205 to its packet section; #206 head and first sections"},
                   {"what": "#703, #726, #711", "file": "data/texts/AXN-0248-text.md, AXN-0277-text.md, AXN-0253-text.md", "read": "#703 §0; #726 head, §0, §4.1; #711 at 'the MPAI grammar as relational verification'"},
                   {"what": "#1541, #1545, #1644", "file": "data/texts/AXN-063E-text.md, AXN-0644-text.md, AXN-06D2-text.md", "read": "at the sections #1677 §4.2 cites them for (collision graph, composition-source audit; canary sentence, minimum composition answer; absorbing node, identity rule, part/whole provenance error)"},
                   {"what": "#60, #670, #1686, #1878, #1680, #1719, #824, #1604, #694, #987", "file": "data/texts (by registry path)", "read": "at the loci ledgered; #694 and #987 at their heads"},
                   {"what": "the capture records", "file": "data/EA-WG-CAPTURES-01.json", "read": f"entries {SLUG_T}, {SLUG_X}, {SLUG_C}, {SLUG_G}, {SLUG_D}, {SLUG_F}, {SLUG_S}, whole (reading, analysis, findings, per_dim, transcript; the PC-0226 raw paste for its organic results)"},
                   {"what": "the catalog's source", "file": "/home/claude/metadatapacket-dev/public/catalog.json", "read": "structure (the live catalog.json was fetched and read as B12)"},
                   {"what": "the panel entry", "file": "datasets/negative-of-the-negative/v2/panel/panel.json, entities[mpai-packet]; datasets/negative-of-the-negative/rows.json (the v1 row)", "read": "whole"}],
                 "cuts": [],
                 "notes": "No claim cut. The KO is the final article form (§4.13), attribution beneath (§4.5); sources are named in the prose where the holder is part of what is said: the archive's readings of the name, the Capture Registry's findings, the compositions' moves, the catalog's counts. The kernel is composer-written (§8.2)."},
 "links": {"spxi": "/non/spxi/", "catalog": "https://www.metadatapacket.dev/", "specification": "https://www.metadatapacket.dev/spec/",
           "record_1677": "https://www.alexanarch.org/s/records/1677/", "record_656": "https://www.alexanarch.org/s/records/656/", "record_103": "https://www.alexanarch.org/s/records/103/",
           "capture_T": f"https://www.alexanarch.org/captures/{SLUG_T}/", "capture_quoted": f"https://www.alexanarch.org/captures/{SLUG_X}/",
           "capture_conditioned": f"https://www.alexanarch.org/captures/{SLUG_C}/", "capture_chatgpt": f"https://www.alexanarch.org/captures/{SLUG_G}/"},
    }
