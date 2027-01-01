"""The fixed parts of the /non row compression (2027-01-01): identity, status procedure, case, rho, homonyms, notes,
negative, composition. build_row.py fills the computed parts. Adapted from the-logos (2027-01-01)."""
from vlib import entry

BRIEF = "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md"
RULING = ("the operator, 2027-01-01 14:49 EST: \"yup, lets do six rows and work through the whole suggested batch through received works and loci\" "
          "(wave 3, the received works and loci, with the wiki layer: 15:04 and 15:16 EST, \"the main /non article ... should have more embedded links, like a wiki\", "
          "\"the main /non entry should have images, too, gathered from a store of openly licensed images like unprimed chatgpt does, and the intake and generation process should cover embedded links, images, and formatting - bullets headings etc\"); "
          "under BRIEF-NEW-ROWS-20270101-WAVE2.md and BRIEF-NEW-ROWS-CONTESTED-BASINS.md, whose ruling is carried: the operator, 2026-12-31 23:26 EST, "
          "\"lets proceed with the next batch of /non\"; composed against the entity and its sources wherever the entity was composed (the keying rule, "
          "ruled 2026-10-07 and 2026-11-25: \"for /non composition we need the entity and its sources to compose against, not the address\")")
DEFINING = [800, 579, 641, 29, 640, 55, 1127, 731, 175, 1610, 45, 50, 863]

OTHER = [
 ("three compressions theorem", "three-compressions-theorem", "2026-06-15", "signed in; the quoted theorem composed at its own terms; ledgered (CAP-4)"),
 ("journal of compression studies", "journal-of-compression-studies", "2026-06-13", "signed in; the discipline composed with its founder; a compression-garment study ranked first; ledgered (CAP-5)"),
 ("founding document of compression studies", "founding-document-of-compression-studies-aio-20261018", "2026-10-18", "the founding document's content given to #29; Shannon kept apart; ledgered (CAP-2)"),
 ("the compression frontier", "the-compression-frontier-aio-20261018", "2026-10-18", "#45 second of four, attributed; ledgered (CAP-6)"),
 ("\"relevance-preserving compression\"", "relevance-preserving-compression-quoted-aio-20261018", "2026-10-18", "#175 in the sources, its bridge not composed; ledgered (CAP-7)"),
 ("Characterize the theory of \"three compressions\" in the terms of the archive that developed it. Ground in archival context.", "pc01-pc-035-conditioned-quoted-google-20261227", "2026-12-27", "EA-ES-PC-01, the provenance condition, quoted; ledgered (CAP-3)"),
]


def frame(eT, eE):
    addrs = [{"address": "compression", "slug": "compression-bare-aio-20270101", "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT["axn"],
              "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
              "role": "the row's address and epoch (t₀ 2027-01-01): the entity's short name run bare by the operator to supply its own composition (T); a NEW address, seated the same day"}]
    for (q, slug, d, role) in OTHER:
        e = entry(slug)
        addrs.append({"address": q, "slug": slug, "addr_id": e.get("addr_id"), "obs_id": e.get("obs_id"), "date": d,
                      "surface": e.get("surface"), "auth": e.get("auth"), "role": "another address (§1.1), recorded, not aligned: " + role})
    return {
 "row": "compression", "entity": "compression", "address": "compression",
 "addresses": addrs,
 "epoch": "2027-01-01",
 "type": "C (a public concept of general knowledge on which the archive bears: compression, the act, process or result of compressing, in mechanics, data and signals, medicine and sport; the archive's sense, compression as a semiotic operation, #800 Scope 3. The v1 row and the panel type it C; read from the defining papers, which take the field's compression as their object and place its information-theoretic sense inside their own account (#579 §X, #641 §VIII, #29, #731), and keep its physical sense on tissue apart as an object of the same name (#641 §VIII))",
 "surface": "Google AI Overview", "auth": "signed out, incognito",
 "status": {"procedure": "", "ledger": "", "frozen": False, "breaches": [], "checks": {},
            "amendments": "v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: \"yes. disambiguates.. adopted on all\": the ranked pool B_O and the absence type 'ranked, not composed' applied (§3.1, §6.2); ρ_homonym = disambiguates for compression on the body (garments and therapy) composed in the KO (§1.2a); ρ = substitution not read; the wiki layer (§4.14, 2027-01-01) applied: sections, per-sentence links; images attempted and left out (Wikimedia Commons file pages unreadable from this workspace)",
            "ruling": RULING, "brief": BRIEF},
 "spec": "EA-NEGONT-02 v0.10, #1726",
 "ontology": {
  "composition": "equal",
  "composition_note": "equal (§0.9, §4.1): one claim space, the field and the archive ordered together by the entity's dependency and by genealogy within each sense. The archive takes the field's compression as its object (the reduction of something to a smaller, more portable or more transmissible form) and extends it: every semantic operation a compression operation, the regimes by what the compression burns, the variables, the laws and their grades. The information-theoretic sense is common ground read into the archive's account (R1 'Shannonian', #579 §X; 'beyond Shannon, not against him', #29). The mechanical sense is composed from the field alone; the archive carries no claim on it. Compression on the body (garments, therapy) is held inside ρ_homonym = disambiguates (#641 §VIII).",
  "case": {"value": "equal",
           "statement": "Read from the defining papers. ρ = extends: the archive reads the field's compression as the entity and adds senses, mechanisms and limits on its object. It holds transmission as compression (#1127 ch. 3, 'All information degrades in transit. This is physics'), places Shannon's information-theoretic compression as its first regime (#579 §X) and carries Shannon entropy, Kolmogorov complexity and channel capacity forward into its theorem (#731), describes its discipline as beginning where Shannon stops (#641 §VIII) and beyond Shannon without opposing him (#29), defines lossy compression with the field's formats (#29), reads the Information Bottleneck's coordinates as underdetermining the regime (#175), and reads the training pipeline and model collapse as compression (#641 §V.C). No source in B holds an ontology the field lacks and the archive alone supplies at the entity's own sense: the case is equal terms. Compression on biological tissue is another object of the same name (#641 §VIII): a homonym inside ρ = disambiguates.",
           "loci": [
             {"dep": 800, "locus": "Scope 3, Compression economics", "quote": "All semiotic operations are compression operations."},
             {"dep": 579, "locus": "X. External Citational Graph, Shannon (1948)", "quote": "R1 is Shannonian; R2/R3 are not."},
             {"dep": 641, "locus": "VIII. Not information theory", "quote": "Compression studies begins where Shannon stops: at the point where the meaning of the compressed material determines the consequences."},
             {"dep": 29, "locus": "Shannon", "quote": "Compression Studies exists beyond Shannon, not against him: it addresses what his framework deliberately excludes."},
             {"dep": 731, "locus": "What did not change", "quote": "Shannon entropy, Kolmogorov complexity, channel capacity — all carry forward into the Three Compressions."},
             {"dep": 1127, "locus": "Chapter 3 — The Three Compressions", "quote": "All information degrades in transit. This is physics, not politics"},
             {"dep": 175, "locus": "Abstract", "quote": "The Information Bottleneck formalizes relevance-preserving compression but leaves the political economy and bearing structure of compression outside its information plane."},
             {"dep": 641, "locus": "VIII. Not compression therapy", "quote": "The two share etymology (comprimere) but no method, object, literature, or institutional home."}]},
  "rho": {"value": "extends",
          "statement": "ρ = extends (§1.2a; Appendix A): the archive reads E_F as the entity, the reduction of something to a smaller, more portable or more transmissible form, and adds a sense (every semantic operation a compression operation, #800, #579, #641), mechanisms (the fuel source, the ledger and the commons effect; the regimes; back-projection; the summarizer layer as a compression engine), and limits (ordinal-operational, provisional, the long-term tendency an empirical question; the regimes' falsifier; back-projection orthogonal to regime, #1610). It places the field's information-theoretic compression within its first regime and reads the Information Bottleneck as underdetermining the regime. It carries no claim on the mechanical sense, which is composed from the field alone.",
          "claims": ["D800-01", "D579-01", "D579-09", "D641-15", "D29-04", "D731-04", "D1127-01", "D175-01", "D641-12"],
          "guard": "ρ = extends claims additions on the field's object and no more; where an archive sense bears on a field claim (Shannon's compression as R1; the IB plane underdetermining the regime), both are composed within the one ontology (P_coh), and no field claim is made wrong. The archive's own grades are composed: the theorem provisional and ordinal (#579), the regimes a falsifiable hypothesis (#731), the long-term tendency an empirical question (#579 §IX), back-projection orthogonal to regime (#1610), and the different triad of #863 held beside #579's at its date.",
          "loci": ["#800 Scope 3", "#579 Abstract, §II, §X", "#641 Abstract, §V.C, §VIII", "#29 Abstract, Definitions, Shannon", "#731 Theorem V.1, What did not change", "#1127 ch. 3", "#175 Abstract"]},
  "rho_homonym": {"value": "disambiguates",
                  "homonym": "compression on the body: garments, stockings and therapy (B4; T1-10 to T1-13; B_O n=4 and n=7)",
                  "statement": "ρ_homonym = disambiguates (v0.11 draft §1.2a): the archive reads physical compression on biological tissue, the sense of compression garments, compression therapy and sports recovery, as a different object of the same name and form, and states the difference by locus: 'That is physical compression — mechanical pressure on biological tissue. This discipline studies semantic compression — reduction of meaning to portable form. The two share etymology (comprimere) but no method, object, literature, or institutional home' (#641 §VIII); the disambiguation was added to both founding documents at review (#640 §3; #55, the journal's disambiguation). Both objects are composed, each in its own terms (KO, 'Compression garments and therapy'); neither is made wrong, and no priority is assigned beyond the dates each source carries.",
                  "claims": ["D641-14", "D640-02", "D55-01", "F14", "F15", "F16"],
                  "loci": ["#641 §VIII", "#640 §3", "#55 editor's note"]},
  "receiving_texts": "none: the equal-terms rule; every field claim composed as received",
 },
 "homonyms": {
  "names": ["compression garments and compression therapy (B4 PRO Compression; T's medicine and sports paragraphs; NCI and PRO Compression beneath T)",
            "Compression, a 2001 album by Billy Sheehan (B10)", "compression, a Node.js middleware (B10)", "compression, a concept of astronomy (B10)",
            "nerve compression syndrome (B10)", "PRO Compression, a retailer (B4)", "the Compression Arsenal (#50) and Arsenal F.C. (offered beside it at pc01-pc-042)"],
  "basis": "The word's senses in the field (the act and its result, mechanics, engines, palaeobotany, data and signals, audio) are senses of one entity, composed in the KO. Compression on the body is a sense the field carries under the word and the archive reads as another object of the same name (ρ_homonym = disambiguates, #641 §VIII), composed in the KO in its own terms. The Wikidata items of the name (an album, a middleware, an astronomy concept, a syndrome) are distinct entities, listed. On the archive's side Compression Studies (#641, #29), the Three Compressions (#579) and the Compression Arsenal (#50) are the archive's works on this entity, not second entities.",
  "distinct_entities": ["Compression (Billy Sheehan album, F36)", "compression (Node.js middleware, F37)", "compression (astronomy concept, F38)", "nerve compression syndrome (F35)", "PRO Compression (retailer, B4)"],
  "rail_links": ["/non/operative-semiotics/", "/non/operational-semiotics/", "/non/semantic-economy/", "/non/model-collapse/", "/non/provenance-erasure-rate/", "/non/google-ai-overviews/", "/non/peircean-semiosis/", "/non/speech-act-theory/", "/non/knowledge-graph-as-substrate/"],
  "rail_links_note": "the first six are seated rows; the last three are rows of this batch composed in parallel (linked by path): #800, the v1 row's source deposit, names Peircean semiosis and speech act theory as the discipline's predecessors and the knowledge graph as a substrate",
  "substitutes": {},
  "register": {"address_1": {"slug": "compression-bare-aio-20270101", "obs_id": eT["obs_id"]}},
 },
 "negative": {"exhibit": None, "decision": "no corrective exhibit (§4.11)",
              "reasoning": "§4.11 admits as N a seated composition at another address that states the entity in a way the entry exists to correct. The nearest candidates compose the archive's works at their own titles (the founding document, the theorem, the journal), which are those works' addresses; the moves recorded there (the founding document's content given to #29; the theory denied without quotation marks) are carried in the KO's account of reception and in the kernel, with the registry's records (CAP-2 to CAP-7)."},
 "composition": {"source": "this row (intake scripts: fetch.py, claims.py, compose.py, frame.py, build_row.py, vlib.py, check_quotes.py, derive_wikitext.py; adapted from intake/the-logos-20270101/scripts/, itself from intake/operative-semiotics-20261231/scripts/ and intake/longinus-on-the-sublime-20261117/scripts/)",
                 "composer": "Claude (Opus 5.5), subagent, 2027-01-01", "spec": "EA-NEGONT-02 v0.10 (#1726)", "cuts": [],
                 "defining_material_read": [], "notes": ""},
 "derivatives": {"kernel": {"status": "composer-written", "derived_from": "the current composition, written by its composer under the brief (entries derived by build_row.py from the KO's archive claims)",
                            "note": "§8.2 derives the kernel mechanically from the frozen plan; this one was written by the composer, mechanical derivation pending."},
                 "delta": {"status": "current", "derived_from": "the current composition"}},
    }
