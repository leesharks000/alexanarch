"""The composition of the /non row axn-identifier (2026-12-31): the knowledge object in the archive's ontology (ρ = revises,
the homonyms inside ρ_homonym = disambiguates), the field-only KO_B, the compressions P and P_B, the translation table,
the kernel's senses and contrasts, T's moves. Every sentence carries the claim ids it states. Adapted from the
longinus-on-the-sublime intake's compose.py."""

SENSES = ["What AXN is", "The form of the identifier", "The identity kernel", "Canonical bytes", "The symbolon",
          "Versions and the work relation", "Schema versions and the glyph table", "Families and the one sequence",
          "Custody and governance", "Surfaces", "What an AXN does not claim", "Its founding and its place among identifiers",
          "The name", "Other uses of the name", "In machine composition"]

KO = [
 # 0 What AXN is
 (0, "AXN is the content-derived identifier of Alexanarch, the self-governing library of the Crimson Hexagonal Archive: an identifier of the form AXN:HEX.FAMILY followed by six glyphs, whose identity kernel is the SHA-256 digest of a work's canonical bytes.",
  ["F14", "F15", "AP-01", "AP-02"]),
 (0, "It was founded on 19 June 2026 by Lee Sharks, and its protocol, data/api/axn-protocol.json, is the canonical specification of its format, derivation, glyph and cluster tables, families, validation rules and legacy resolution.",
  ["AG-06", "AP-01"]),
 (0, "The archive's own characterization of the current identifier is \"a sovereign record address with a content-derived recognition component, backed by a full content hash\".",
  ["D1606-04"]),
 (0, "The archive reads the scheme as operative, each identifier binding provenance, asserting lineage and declaring a type, and it counts AXN among the new types it introduces: an address computed from content that breaks when the content changes, descended from SPXI, as the symbolon and the stamp descend from it.",
  ["D910-01", "D1611-01", "D1611-02"]),
 # 1 The form
 (1, "The identifier has three layers: the hex, a position in the registry; the family, a semantic classification; and six glyphs, a recognition checksum that tells one specific text from every other.",
  ["AG-01", "F21", "F37", "F16"]),
 (1, "The earliest deposited statement of the three layers, of 20 June 2026, sets its own falsifier: the system fails as an identifier if two distinct texts are shown to produce the same six-glyph sequence.",
  ["D863-01"]),
 (1, "The hex is an opaque label, conventionally the deposit number in hexadecimal; the canonical key for lookup is the deposit number.",
  ["AP-03"]),
 (1, "The six glyphs come from the first six bytes of the SHA-256 of the canonical bytes, each byte mapped through a published table of 256 glyphs in sixteen clusters, so that only the hash is derived from the work's bytes and the address comes back from the registry.",
  ["AP-02", "F22"]),
 (1, "The archive states the meaning of the glyphs two ways: its specification holds them a portrait of the work's position in a hash space and no structural portrait of the work, while its identifiers page calls the cluster sequence a structural portrait of where the content hash lives in the address space.",
  ["AG-02", "F39"]),
 # 2 The identity kernel
 (2, "The identity is the full digest: the glyph is a recognition marker, and the cryptographic identity is the SHA-256 held in the registry entry's hash field, which the identifiers page calls the full SHA-256 of the canonical manifest.",
  ["AP-06", "F41", "D1435-02", "F40"]),
 (2, "Position and seal are recognition and mnemonic layers and the kernel alone is the security boundary, so the glyphs' 2⁴⁸ forms may never be represented as carrying the collision resistance of the complete digest.",
  ["D1435-03", "D1437-04", "AG-04"]),
 (2, "Its claim is narrow: a claimed correspondence between canonical bytes and a kernel is independently verifiable, matching or failing without permission from a registrar or custodian, and an AXN is true or false independently of any registry, the archive's own included.",
  ["D1606-02", "F28", "F15"]),
 (2, "Resolvers locate and hashes verify; an AXN verifies the identity and integrity of the content it addresses, where a URL only locates a resource.",
  ["D1435-04", "D1077-01"]),
 (2, "The archive calls it permanent in the sense that the bytes are, re-derivable from the artifact for as long as the artifact exists, so that a DOI severed by its registrar leaves the AXN valid.",
  ["D884-01", "D884-02"]),
 # 3 Canonical bytes
 (3, "For a deposit the canonical bytes are the complete canonical text file as the archive writes it, frontmatter, title line, rendered sections and body, so that the file's SHA-256 equals the registry hash for any deposit minted through the canonical path.",
  ["AP-04"]),
 (3, "An earlier assembly hashed title, creator, description and body joined by newlines; the protocol superseded it because it hashed a reconstruction, which let a file be rewritten without the hash noticing, and the repository's GLYPH_SPEC.md still states the earlier assembly.",
  ["AP-05", "AG-03"]),
 (3, "For files stamped through the instrument the constitution fixes canonical bytes v1 as the exact raw byte sequence of the submitted file, with no normalization, re-encoding or stripping, computed in the depositor's browser; a proposed normalization was refused before the constitution was published.",
  ["F27", "F17", "F35"]),
 (3, "The assigned AXN may not occur inside the bytes from which it is derived, because a hash cannot contain itself.",
  ["D1606-05", "D1432-01"]),
 # 4 The symbolon
 (4, "The symbolon specification of 2 August 2026 answers that paradox by splitting the identifier in two: Seed A carries the kernel of the sealed core, the manifest and the declared stamp geometry, Seed B the payload, and their meeting reconstitutes and verifies the artifact in one act.",
  ["D1432-02"]),
 (4, "The registry records the witnessed tuple of the two kernels, the time and the location of Seed A, and a symbolon is neither more nor less authoritative than an ordinary deposit.",
  ["D1432-06", "D1432-03"]),
 (4, "The archive places the stamp in the line of its anti-severance work, as the cryptographic descendant of the Non-Severability Clause of SYMBOLON-01: what the clause declares juridically, the stamp proves mathematically.",
  ["D1432-05"]),
 # 5 Versions and the work relation
 (5, "An AXN names one edition: a version is minted once, at deposit, and does not move when its record is later updated, so a registry hash that no longer matches its file indicates content drift.",
  ["AP-07"]),
 (5, "The LABOR canonical invariant of 22 June 2026 keeps apart recognition (the glyphic canary), byte identity (the content SHA-256), the stable work relation (the AXN root), the immutable version relation (the AXN version) and the local presentation address (the record number).",
  ["D879-01"]),
 (5, "The protocol records as a known gap that the root is composed from the per-deposit hex and so is not yet stable across the editions of one work.",
  ["AP-08"]),
 (5, "The concept AXN, proposed on 14 August 2026 and reframed before deposit as an implementation of that invariant, would give a work one identifier resolving to its current edition, its glyph derived from the work identifier and from no edition's bytes, under the rule that a concept AXN is never cited as evidence for a claim about content, and with its falsifier: two distinct works producing one work identifier.",
  ["D1473-01", "D1473-02", "D1473-03", "D1473-04", "D1473-05"]),
 (5, "Since 13 October 2026 a record's AXN, the act that established it and the bytes the record has held are recorded as three facts; of the 858 registered records of the batch of 20 June 2026, 841 have no retained input that hashes to the stored value, and where that holds the AXN is not called content-derived.",
  ["AP-09", "AP-11", "AP-10"]),
 (5, "The operator's ruling keeps the identifier's description as content-derived and reads that batch as an emergency function that repaired a loss.",
  ["D1680-01"]),
 (5, "For handwritten artifacts one identifier cannot name the composition, the sheet, one capture and a reading text at once, and analog deposits mint related identities for the work, the artifact and the capture.",
  ["D1409-01", "D1409-02"]),
 # 6 Schema versions and the glyph table
 (6, "Schema v1, of 19 to 22 June 2026, used four glyphs from four bytes; it was deprecated on 22 June, when the drift between four- and six-glyph forms was found, and its forms are kept as legacy identifiers that resolve to the current ones.",
  ["AP-12", "F42", "D912-01", "AP-14"]),
 (6, "The glyph table of v2.0 held two duplicate glyphs, which the product surface of 6 August answered with a colour for each byte cluster, and table v2.1 of 27 October 2026 filled the two slots, so that the 256 glyphs are distinct.",
  ["D1434-03", "AP-13"]),
 # 7 Families and the one sequence
 (7, "Beside the families of deposits, the one AXN sequence holds positions for the entries of the Negative of the Negative (the family NON, never a deposit's), for capture addresses, each sealed with its analysis, and for frozen releases, under the rule to mint where a distinction will matter later, hash where integrity matters and locate where pointing is enough.",
  ["AP-15", "AP-17", "AP-18", "AP-19"]),
 (7, "A sister archive's block can carry its own family: SOUND, for the recordings of the Living Architecture Lab, in positions 8000 to 9FFF.",
  ["AP-16"]),
 (7, "Substrate-chosen glyphs are kept as a glyphic canary and never as the AXN, and the glyphic checksum, a non-deterministic signature of a work's structure, stands beside the identifier: the AXN is the address, the checksum the handshake.",
  ["D912-02", "AG-05", "F43"]),
 # 8 Custody and governance
 (8, "The AXN Constitution, ratified by the archive's editorial authority on 3 August 2026 and amended by Change Proposal 1 on 23 December 2026, makes verification free permanently, keeps the whole registry public in version control, never sells a position, allocating positions by content order, and keeps identifiers valid if any service ends, because they are content-derived.",
  ["F26", "F29", "F18", "F30", "F19"]),
 (8, "Errors are corrected by amendment and tombstone, protocol changes need a numbered public proposal with test vectors, and CP-1, which changes no bytes, derivation, glyph table or schema, added that storage is publication, under an open licence the depositor chooses, with withdrawal a change of publication status.",
  ["F34", "AC-01", "AC-02", "F36"]),
 (8, "The distributed-identifier plan of 6 August 2026 states its governing sentence as \"The name survives. Locations multiply. History accretes. Content verifies.\" and six invariants, among them the LOCKSS test, under which copies sharing one administrator, registrar, host or billing relationship are one custody domain, and the disclosed lacuna, identity and last-verified hash returned where content is unavailable.",
  ["D1435-01", "D1435-05", "D1435-06"]),
 (8, "The plan keeps content authority, claim provenance, registry standing, designation, custody evidence and historical fact apart, because a signature proves that a key made a statement and nothing further, and it rules out optimising the identifier's surfaces for any one composer.",
  ["D1435-07", "D1435-12"]),
 (8, "Its acceptance test sets nine conditions that must hold in one transaction, among them the original domain offline and the bytes verified locally, and its critical path is a second custodian; on the day of the plan the peer list was live and empty, the location layer is normative and undeployed, and the archive states that planned federation must not be described as completed distribution.",
  ["D1435-11", "D1435-10", "D1435-08", "D1606-06", "D1437-03"]),
 (8, "Since 4 December 2026 the identifier system is the one thing sister archives share and may not adapt: each mints in its own block of deposit numbers and positions, the content hash is global, and an archive that uses the infrastructure identifies its works by AXN, a term whose breach the archive records and does not prevent.",
  ["AS-01", "AS-02", "AS-03", "AS-04", "AS-05"]),
 # 9 Surfaces
 (9, "axnidentifiers.org, the product surface, is a derived node that holds no registry state and mints nothing, the archive being \"the authority\" and the site \"the door\", so that it can be lost or replaced without touching an identifier's validity; the plural spelling is canonical, with four spellings held.",
  ["D1434-01", "D1434-02", "D1434-04", "F20"]),
 (9, "Its readings present the identifier's literature as mostly evidence.",
  ["F25"]),
 # 10 What an AXN does not claim
 (10, "An AXN proves one narrow thing, that these canonical bytes are these bytes: identity is not authorship, witnessing is not notarization, a registry entry promises no perpetual hosting, and a stored core is published.",
  ["F23", "F24", "F31", "F32", "F33", "D1432-04"]),
 (10, "No identifier, the AXN included, proves authorship, originality, truth, validity, ownership, licensing authority, permanent availability or accurate metadata, and verification is not discovery: a kernel verifies a document held and cannot locate one lacking.",
  ["D1437-06", "D1606-07"]),
 (10, "AXN does not make disappearance impossible; the archive's claim is that it makes the identity of an object independently testable, the history of its disappearance recordable and its reconstruction by another custodian technically possible.",
  ["D1606-03"]),
 # 11 Founding and place among identifiers
 (11, "The founding case is Zenodo's termination of the archive's account on 19 June 2026, which severed 871 deposits representing 1,817 registered DOIs; the archive reads in it the boundary of an assigned identifier, where the string persists while the identifier dies.",
  ["D1606-01", "D1606-08"]),
 (11, "The archive classes AXN as a hybrid evidentiary identifier, its kernel computed from the file while its position, family, provenance and lifecycle belong to a maintained registry, beside the assigned names (DOI, Handle, ARK, URN:NBN, PURL) and the intrinsic identifiers (SWHID, CID, a digest).",
  ["D1437-01"]),
 (11, "It states the identifier's limits against itself: new and lightly adopted, no ISO or IETF standard, recognised by no external resolver, run from one custody domain; it is complementary to the DOI, whose replacement it does not claim, and its proposed first use is the repair of severed DOIs.",
  ["D1437-02", "D1680-02", "D1437-05", "D1435-09"]),
 # 12 The name
 (12, "The archive writes AXN as the Alexanarch namespace, and the protocol expands it as Alexanarch Identifier; Johannes Sigil's reading of the string finds that, so far as the record shows, AXN officially expands to nothing.",
  ["AG-07", "F38", "AP-01", "D1038-02"]),
 (12, "Sigil reads the identifier as a poem, the shortest text in the corpus and the signature under its deposits, and hears in it the Archival Resource Key with its R crossed, a reading that changes, in its own words, what an AXN weighs and nothing of what it resolves to.",
  ["D1038-01", "D1038-03", "D1038-04"]),
 # 13 Other uses
 (13, "The string AXN also names other objects, each distinct from the identifier.",
  ["F44", "F6"]),
 (13, "AXN is a pay television channel brand of Sony Pictures Television, first launched in September 1997 in Asia, with local versions in Europe, Asia and Latin America, owned by Sony Group Corporation, and airing action genre and reality programming.",
  ["F1", "F4", "F2", "F5", "F3"]),
 (13, "Its official site lists the AXN networks under Sony Pictures Television Networks and gives AXN as a trademark of AXN Network, Inc.",
  ["F7", "F9", "F8"]),
 (13, "Its \"Live Red\" idents, made by the studio Ditroit for AXN UK, set out to embody a redefined concept of action through the keywords anger, speed, power, heat and danger, and to carry the brand's attitude beyond a genre.",
  ["F10", "F13", "F11", "F12"]),
 (13, "AXN is also the IATA code of Alexandria Municipal Airport, the London Stock Exchange symbol of the Alexon Group and an option package of the Chevrolet Silverado; in August 2026 a composition set the identifier beside ID DataWeb's Attribute Exchange Network, four cards to each.",
  ["F45", "F47", "F46", "CAP-3-01"]),
 (13, "The Capture Registry holds these as other objects under the same name, and Wikipedia carries no article on the identifier.",
  ["CAP-3-02", "CAP-1-03", "F48"]),
 # 14 In machine composition
 (14, "At the bare address \"Characterize the concept of the concept AXN.\" on Google AI Overview, signed out and incognito, on 30 December 2026, the composition answered with homonyms, the Sony channel, an Action Network, the airport code, the Silverado package, action figures and a chair, and closed by asking the reader to choose a context; the Capture Registry records the archive as absent without the condition.",
  ["CAP-1-02", "CAP-1-03", "CAP-1-04", "CAP-1-01"]),
 (14, "The battery's target at that address is the concept AXN of #1473; the counterpart run the same day, asking for the concept in the terms of the archive that developed it, found the archive and composed the identifier at a coarse grain, credited to the editorial authority's ratification, without reaching the concept AXN or its failure conditions.",
  ["CAP-1-05", "CAP-2-01", "CAP-2-02"]),
 (14, "Earlier compositions carried the identifier: on 16 July 2026 a card printed an AXN with its glyph truncated to two of its six characters, on 3 August a stamped image led ChatGPT to the identifier system unprompted, and on 11 August the Overview held the acronym's two senses evenly with the archive in the primary slot.",
  ["CAP-4-01", "CAP-4-02", "CAP-7-01", "CAP-3-02"]),
 (14, "Run alone on 11 October 2026, an AXN resolved to its row and was completed from the title beside it, its glyphs read as a gloss on the wrong work; asked on 19 December for the procedure of adoption, ChatGPT gave the stamping route for one file, exact at the instrument, and left out the route between archives.",
  ["CAP-5-01", "CAP-5-02", "CAP-6-01", "CAP-6-02"]),
]

KO_B = [
 (0, "AXN is a pay television channel brand by Sony Pictures Television, first launched in September 1997 in Asia.", ["F1", "F4"]),
 (0, "Local versions have since been launched in Europe, Asia and Latin America, some operated by others under licence, and the channel is owned by Sony Group Corporation.", ["F2", "F5"]),
 (0, "Funded by advertising or subscription fees, it airs mainly action genre and reality programming.", ["F3"]),
 (0, "Its official site lists the AXN networks under Sony Pictures Television Networks and gives AXN as a trademark of AXN Network, Inc.", ["F7", "F9", "F8"]),
 (0, "The \"Live Red\" idents made by Ditroit for AXN UK set out to embody a redefined concept of action through the keywords anger, speed, power, heat and danger, and the brand's attitude beyond a genre.", ["F10", "F13", "F11", "F12"]),
 (1, "AXN may also refer to the IATA code of Alexandria Municipal Airport, the Alexon Group's London Stock Exchange symbol and an option package of the Chevrolet Silverado.", ["F44", "F6", "F45", "F47", "F46"]),
 (2, "AXN is also a content-derived identifier, whose identity kernel is the SHA-256 of a file's canonical bytes, rendered as six glyphs, derived from the work and verifiable without its issuer; an AXN is true or false independently of any registry.", ["F14", "F15", "F28"]),
 (2, "Every deposit of Alexanarch receives a three-layer identifier, the hex marking position in the registry, the family its classification and the glyphs a display hash of the kernel, only the hash derived from the bytes; AXN names the Alexanarch namespace.", ["F37", "F21", "F16", "F22", "F38"]),
 (2, "The six-glyph form is a display alias, the full SHA-256 the canonical identifier and the content identity of the canonical manifest, and the cluster sequence a portrait of where the hash lives in the address space.", ["F41", "F40", "F39"]),
 (2, "Canonical bytes v1 are the exact raw bytes of the submitted file, computed in the browser without normalization, a normalization having been refused before the constitution was published.", ["F27", "F17", "F35"]),
 (2, "The AXN Constitution, ratified on 3 August 2026 and amended on 23 December 2026, makes verification free, sells no positions, allocating them by content order, specifies the ending and keeps identifiers valid regardless; no node can revoke one, since none grants it.", ["F26", "F29", "F18", "F19", "F30", "F20"]),
 (2, "Errors are corrected by amendment and tombstone, storage is publication and a stored core is published.", ["F34", "F36", "F33"]),
 (2, "An AXN proves that these exact canonical bytes are these bytes, and neither who made them nor when they were made.", ["F23", "F24", "F31", "F32"]),
 (2, "Identifiers of v1 used four glyphs; the glyphic checksum beside the AXN is the handshake, the AXN the address.", ["F42", "F43"]),
 (2, "Its own site presents a literature mostly of evidence; Wikipedia has no article on the identifier.", ["F25", "F48"]),
]

# the compression (P), in the archive's ontology: lede, sections (icon, head, items (label, text, claims)), open block
P = {
 "lede": ("is the content-derived identifier of Alexanarch, founded by Lee Sharks on 19 June 2026: AXN:HEX.FAMILY and six glyphs from the first six bytes of the SHA-256 of a work's canonical bytes, the full digest its identity kernel. The string also names other things, first among them Sony's pay television channel: other objects under the same name.",
          ["F14", "F15", "AP-02", "AG-06", "D1606-04", "F1", "F44", "CAP-3-02"]),
 "sections": [
  ("🧬", "The identifier", [
    ("Layers:", "hex position, semantic family, a six-glyph recognition checksum.", ["AG-01", "F21", "F37", "F16", "D863-01", "AP-03"]),
    ("Identity:", "the full SHA-256; the glyphs recognise and never secure.", ["AP-06", "F41", "F40", "D1435-02", "D1435-03", "D1437-04", "AG-04", "AG-02", "F39"]),
    ("Canonical bytes:", "the complete canonical file; an earlier assembly superseded; no normalization at the stamp.", ["AP-04", "AP-05", "AG-03", "F27", "F17", "F35", "D1606-05", "D1432-01"]),
    ("Verification:", "without permission, true or false apart from any registry.", ["D1606-02", "F28", "F22", "D1435-04", "D1077-01", "D884-01", "D884-02"])]),
  ("🗂️", "Versions", [
    ("Minted once:", "a version never moves; a mismatch is drift.", ["AP-07", "D879-01"]),
    ("Root and concept:", "a stable work relation, as yet unstable across editions; the concept AXN proposed.", ["AP-08", "D1473-01", "D1473-02", "D1473-03", "D1473-04", "D1473-05"]),
    ("Record dimensions:", "841 of 858 batch records not called content-derived.", ["AP-09", "AP-10", "AP-11", "D1680-01"]),
    ("Schema:", "v1 four glyphs, retired; table v2.1 distinct.", ["AP-12", "F42", "D912-01", "AP-14", "D1434-03", "AP-13"]),
    ("Analog:", "work, artifact and capture identified apart.", ["D1409-01", "D1409-02"])]),
  ("🧩", "Symbolon and sequence", [
    ("Symbolon:", "Seed A meets Seed B; equal authority.", ["D1432-02", "D1432-06", "D1432-03", "D1432-05", "D1611-02"]),
    ("One sequence:", "deposits, /non entries, captures, releases; SOUND in a sister block.", ["AP-15", "AP-16", "AP-17", "AP-18", "AP-19"]),
    ("Beside it:", "the glyphic canary and checksum.", ["D912-02", "AG-05", "F43"])]),
  ("⚖️", "Custody", [
    ("Constitution:", "free verification, no positions sold, amendment and tombstone; storage is publication (CP-1).", ["F26", "F29", "F18", "F30", "F19", "F34", "F36", "AC-01", "AC-02"]),
    ("Distribution:", "the LOCKSS test; one custody domain; peers empty.", ["D1435-01", "D1435-05", "D1435-06", "D1435-07", "D1435-08", "D1435-10", "D1435-11", "D1435-12", "D1606-06", "D1437-03"]),
    ("Sister archives:", "one identifier space, blocks, AXN the term.", ["AS-01", "AS-02", "AS-03", "AS-04", "AS-05"]),
    ("Surface:", "axnidentifiers.org, the door.", ["D1434-01", "D1434-02", "D1434-04", "F20", "F25"])]),
  ("⚠️", "Limits", [
    ("Does not prove:", "authorship, creation date, hosting, discovery.", ["F23", "F24", "F31", "F32", "F33", "D1432-04", "D1437-06", "D1606-07", "D1606-03"]),
    ("Standing:", "young, no standard, no external resolver; beside the DOI.", ["D1437-01", "D1437-02", "D1680-02", "D1437-05", "D1435-09", "D1606-01", "D1606-08", "D910-01", "D1611-01"]),
    ("The name:", "Alexanarch namespace; officially expands to nothing.", ["AG-07", "F38", "AP-01", "D1038-02", "D1038-01", "D1038-03", "D1038-04"])]),
  ("🔀", "Other uses", [
    ("Sony's AXN:", "pay television, launched 1997 in Asia.", ["F1", "F4", "F2", "F5", "F3", "F7", "F9", "F8", "F10", "F13", "F11", "F12"]),
    ("Also:", "an airport code, a stock symbol, a Silverado option, ID DataWeb's network.", ["F6", "F45", "F47", "F46", "CAP-3-01", "CAP-1-03", "F48"])]),
  ("🔍", "In composition", [
    ("Bare (30 Dec 2026):", "homonyms only; the archive absent.", ["CAP-1-01", "CAP-1-02", "CAP-1-04", "CAP-1-05"]),
    ("Conditioned:", "the archive found, at a coarse grain.", ["CAP-2-01", "CAP-2-02"]),
    ("Earlier:", "glyph truncated, image as address, even collision, adjacent title.", ["CAP-4-01", "CAP-4-02", "CAP-7-01", "CAP-5-01", "CAP-5-02", "CAP-6-01", "CAP-6-02"])])],
 "open": [
  ("Do the specification's 'not a structural portrait of the work' and the identifiers page's 'structural portrait of where the work's content hash lives' state one reading?", ["AG-02", "F39"], "stipulation; interpretation", "an amendment of either text, or a note that the portrait is of the hash's position"),
  ("GLYPH_SPEC.md still states the superseded assembly (title, creator, description, body); the protocol states the complete canonical text file.", ["AG-03", "AP-05", "AP-04"], "stipulation (superseded_in_source)", "a revision of GLYPH_SPEC.md to the protocol's step 1"),
  ("The identifiers page names 'the full SHA-256 of the canonical manifest'; the protocol names the SHA-256 of the canonical text file.", ["F40", "AP-04", "AP-06"], "stipulation", "a statement of what manifest is meant"),
  ("The stable work relation: the root is not yet stable across editions, and the concept AXN's hex allocation is left undecided.", ["AP-08", "D1473-02", "D1473-03"], "self-description; hypothesis", "a ruling on the derivation and allocation of concept AXNs, and a first concept AXN minted"),
  ("The distribution test is unmet: one custody domain, the peer list empty on 6 August 2026, the location layer undeployed.", ["D1435-11", "D1435-08", "D1437-03", "D1606-06"], "documented; self-description", "a second, independently administered custodian and a run of the nine-condition test"),
  ("The expansion of the string: 'Alexanarch Identifier' in the protocol, 'Alexanarch namespace' on the identifiers page, and 'AXN officially expands to nothing' in Sigil's reading.", ["AP-01", "F38", "AG-07", "D1038-02"], "stipulation; interpretation", "none required: the readings are carried together (P_coh)")],
}

P_B = {
 "lede": ("is a pay television channel brand of Sony Pictures Television, first launched in September 1997 in Asia; the name also refers to an airport code, a stock symbol, a Silverado option, and a content-derived identifier whose kernel is the SHA-256 of a file's bytes.",
          ["F1", "F4", "F44", "F45", "F47", "F46", "F14", "F15"]),
 "sections": [
  ("📺", "The channel", [
    ("Brand:", "Sony Pictures Television; local versions in Europe, Asia, Latin America.", ["F2", "F5", "F7", "F9", "F8"]),
    ("Programming:", "action genre and reality.", ["F3"]),
    ("Live Red:", "anger, speed, power, heat, danger (AXN UK).", ["F10", "F11", "F12", "F13"])]),
  ("🔀", "Other uses", [
    ("Also:", "IATA code, Alexon Group symbol, Silverado option.", ["F6", "F45", "F47", "F46"])]),
  ("🧬", "The identifier", [
    ("Layers:", "hex, family, six glyphs of the kernel.", ["F37", "F21", "F16", "F22", "F38", "F41", "F40", "F39", "F42", "F43"]),
    ("Bytes:", "the exact raw bytes, no normalization.", ["F27", "F17", "F35", "F28"]),
    ("Constitution:", "free verification, no positions sold, tombstones.", ["F26", "F29", "F18", "F19", "F30", "F20", "F34", "F36", "F33"]),
    ("Limits:", "identity alone: neither authorship nor creation date.", ["F23", "F24", "F31", "F32", "F25", "F48"])])],
 "open": [],
}

# translation table (archive ontology): lineage, field claims, receiving text, translation, archive claims
TRANSLATION = [
 ("the homonym: the Sony pay television channel", ["F1", "F2", "F3", "F4", "F5", "F7", "F8", "F9"],
  "the Capture Registry's readings at the identifier's addresses (CAP-1-03, CAP-3-02); the archive's namespace (AG-07)",
  "the homonym's own claims, held as received: a different object under the same name (ρ_homonym = disambiguates); the archive claims nothing of the channel and assigns no priority",
  ["CAP-1-03", "CAP-3-02", "AG-07"]),
 ("the homonym: the channel's brand campaigns", ["F10", "F11", "F12", "F13"],
  "none: the campaign is the homonym's; held as received", "the homonym's own claims, held as received (ρ_homonym = disambiguates)", ["CAP-1-03"]),
 ("other uses of the name", ["F6", "F44", "F45", "F46", "F47"],
  "the Capture Registry's readings (CAP-1-02, CAP-3-01, CAP-3-02)", "other objects under the same name, held as received (ρ_homonym = disambiguates)", ["CAP-1-02", "CAP-3-01", "CAP-3-02"]),
 ("Wikipedia's state", ["F48"], "—", "held as received: no article on the identifier", ["F48"]),
 ("what AXN is", ["F14"], "#1680 (front matter); the protocol (summary)", "the archive's own definition, one lineage with the operator's ruling that an AXN is a content-derived identifier, narrowed by the record dimensions where the input is not retained (ρ = revises)", ["D1680-01", "AP-01", "AP-10"]),
 ("the identity kernel", ["F15", "F22", "F28", "F41"], "the protocol (identity_vs_recognition); #1435 §1 I; #1606 §I.3", "the archive's own statements of the kernel, one lineage with the protocol and the plan; kept", ["AP-06", "D1435-02", "D1606-02", "D1437-04"]),
 ("the identity kernel (the manifest)", ["F40"], "the protocol (generation_algorithm.step_1_assemble_bytes)", "the identifiers page's 'canonical manifest' stands beside the protocol's complete canonical text file; both carried (open block)", ["AP-04", "AP-06"]),
 ("the form of the identifier", ["F16", "F21", "F37"], "GLYPH_SPEC.md (The Three-Layer Address); #863; #1606 §IV.1", "the archive's own statements of the three layers, one lineage with the specification; kept", ["AG-01", "D863-01", "D1606-04"]),
 ("the form of the identifier (the portrait)", ["F39"], "GLYPH_SPEC.md (What the emoji hash is and is not)", "the identifiers page's 'structural portrait' stands against the specification's 'not a structural portrait of the work itself'; both carried (P_coh), the specification's reading the later-argued", ["AG-02"]),
 ("canonical bytes", ["F17", "F27", "F35"], "the protocol (step_1, _superseded_assembly); #1606 §IV.1", "the constitution's canonical bytes v1 for stamped files, beside the protocol's canonical text file for deposits; the earlier assembly superseded (ρ = revises)", ["AP-04", "AP-05", "AG-03", "D1606-05"]),
 ("custody and governance", ["F18", "F19", "F20", "F26", "F29", "F30", "F34", "F36"], "#1435 §§1, 7–9; CP-1; SISTER-ARCHIVES.md", "the constitution's guarantees, one lineage with the plan's invariants and CP-1's amendment; kept, amended in place by CP-1 (ρ = revises)", ["D1435-01", "D1435-05", "AC-01", "AC-02", "AS-01"]),
 ("what it does not claim", ["F23", "F24", "F31", "F32", "F33"], "#1432 §5; #1437 §4; #1606 §V.1", "the constitution's and the site's incisions, one lineage with the symbolon's and the comparison's limits; kept", ["D1432-04", "D1437-06", "D1606-07"]),
 ("its place among identifiers", ["F25"], "#1437", "the site's reading list, one lineage with the comparison packet", ["D1437-01"]),
 ("versions and schema", ["F42"], "the protocol (schema_versions.v1); #912 §7.1", "v1's four glyphs, retired and resolved (ρ = revises)", ["AP-12", "D912-01", "AP-14"]),
 ("the glyphic checksum beside it", ["F43"], "GLYPH_SPEC.md (The Companion); #912", "the checksum beside the AXN; kept", ["AG-05", "D912-02"]),
 ("the name", ["F38"], "GLYPH_SPEC.md (table); the protocol (title); #1038", "the namespace, beside the protocol's expansion and Sigil's reading; carried together (P_coh)", ["AG-07", "AP-01", "D1038-02"]),
]

# kernel: sense and contrast per claim id (others default); f: the source's own falsifiers
KERNEL_CONTRAST = {
 "D1038-02": "rival claim: T1-3 ('Action eXtreme Network'), an expansion of the homonym's name that no field source holds",
 "AG-07": "rival claim: T1-1 ('an acronym most prominently associated with global television broadcasting')",
 "CAP-3-02": "rival claim: T1-1 (the ranking of senses), against the August composition's primary slot",
 "D1606-04": "missing distinction: T composes no sense of the identifier (T1-1 to T1-12)",
}
KERNEL_F = {
 "D863-01": ["D863-01 (its own falsifier: two distinct texts producing the same six-glyph sequence; observation type: a glyph collision between two registry kernels; threshold: one; locus: the glyph layer)"],
 "D1473-02": ["D1473-05"], "D1473-03": ["D1473-05"], "D1473-04": ["D1473-05 (the honesty requirement fails if a concept AXN is cited as evidence for a textual claim)"],
 "D1435-11": ["D1435-11 (the acceptance test is its own condition: nine booleans in one transaction)"],
}

# T's moves against the composition (the correction table, built on T: no N, §4.11)
MOVES = [
 ("the identifier not composed at its string: T answers with homonyms only", "T1-1 to T1-12", "substituted reading",
  ["F14", "D1606-04", "AP-01", "CAP-1-02", "CAP-1-03"], ["lede", "In composition: Bare"]),
 ("an expansion given to the name", "'1. Television & Entertainment (Action eXtreme Network)' (T1-3)", "claim only in the transcript (no field source holds it)",
  ["D1038-02", "AG-07", "F38"], ["Limits: The name"]),
 ("the ranking of senses", "'most prominently associated with global television broadcasting' (T1-1)", "force raised (no disclosed source ranks the senses)",
  ["CAP-3-02", "CAP-3-01"], ["Other uses: Also", "In composition: Earlier"]),
 ("the closer", "'could you specify which context you are exploring' (T1-12)", "content replaced by use",
  ["CAP-1-04"], ["In composition: Bare"]),
 ("the campaign's keywords", "'speed, power, danger, and intensity' (T1-7)", "limit dropped and substituted reading (anger and heat dropped, intensity added; AXN UK's campaign composed as the channel's)",
  ["F11", "F13"], ["Other uses: Sony's AXN"]),
 ("the brand's attitude placed at the official site's chip", "'the AXN official network characterizes its identity around an \"attitude\" that redefines action' (T1-5, chip www.axn.com)", "assigned to another (the attitude and the redefined action are B3's, the Vimeo card's; B2 holds a region selector)",
  ["F10", "F12", "F7"], ["Other uses: Sony's AXN"]),
]
