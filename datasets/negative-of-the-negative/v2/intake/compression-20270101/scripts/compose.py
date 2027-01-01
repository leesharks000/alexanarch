"""The composed objects of the /non row compression (2027-01-01): the knowledge object (equal case: one claim space,
rho = extends, with compression on the body held inside rho_homonym = disambiguates), its wiki layer (sections, links;
v0.11 draft §4.14), the compression P, the field-only KO_B and P_B, the translation table and the kernel's falsifier
map. The composer wrote these from the ledgers (claims.py), never from T."""

WP = "https://en.wikipedia.org/wiki/"
REC = "https://www.alexanarch.org/s/records/"
CAPU = "https://www.alexanarch.org/captures/"
WD = "https://www.wikidata.org/wiki/"

# (para, head, form): one heading per paragraph group (§4.14)
SECTIONS = [
    (0, "What compression is", "prose"),
    (1, "The word and its senses", "list"),
    (2, "In mechanics and engineering", "prose"),
    (3, "In data and signals", "prose"),
    (4, "Compression as a semiotic operation", "prose"),
    (5, "The three compressions", "list"),
    (6, "Variables, laws and limits", "prose"),
    (7, "The summarizer layer as compression", "prose"),
    (8, "Compression garments and therapy", "prose"),
    (9, "Other things called compression", "list"),
    (10, "Compositions at the entity's addresses", "prose"),
]

def L(text, href, title=None):
    return {"text": text, "href": href, **({"title": title} if title else {})}

# (para, text, claims, links)
KO = [
 (0, "Compression is the act, process or result of compressing, the pressing of something together so that it becomes smaller, from the Latin compressare, \"to press together\"; in mechanics it is the application of balanced inward forces that reduce a material's size, in information theory the encoding of information in fewer bits than the original representation, and in the defining papers of the Crimson Hexagonal Archive every semantic operation is a compression operation, classed by what the compression burns.",
  ["F1", "F9", "F7", "F17", "F28", "D579-01", "D800-01"],
  [L("the act, process or result of compressing", "https://www.merriam-webster.com/dictionary/compression", "Merriam-Webster, compression"),
   L("balanced inward forces", WP + "Compression_(physics)", "Wikipedia, Compression (physics)"),
   L("fewer bits than the original representation", WP + "Data_compression", "Wikipedia, Data compression")]),
 (0, "The word is recorded in English use from the fifteenth century.", ["F6"], []),
 (1, "The act of applying pressure, and the state of being compressed.", ["F8", "F2"],
  [L("The act of applying pressure", "https://www.vocabulary.com/dictionary/compression", "Vocabulary.com, compression")]),
 (1, "An increase in the density of something.", ["F10"], []),
 (1, "In engines, the compressing of the fuel mixture in a cylinder, where fuel and air are compressed and then ignited to make the power that turns the wheels.", ["F3", "F12"], []),
 (1, "In palaeobotany, the compressed remains of a fossil plant.", ["F4"], []),
 (1, "In data and communications, the conversion of data, a file or a signal to reduce the space it occupies or the bandwidth it requires: the encoding of information with fewer bits or less bandwidth.", ["F5", "F11"], []),
 (1, "Among the word's popular explainers are videos such as What is Compression? – The Basics of Compression Explained.", ["F13"], []),
 (2, "In mechanics compression is the application of balanced inward (\"pushing\") forces to different points on a material or structure, forces with no net sum or torque, so as to reduce its size in one or more directions; it is contrasted with tension, the balanced outward pull, and with shearing forces.",
  ["F17", "F18"],
  [L("tension", WP + "Tension_(physics)", "Wikipedia, Tension (physics)"), L("shearing forces", WP + "Shear_stress", "Wikipedia, Shear stress")]),
 (2, "Uniaxial compression acts along one direction and shortens an object, biaxial compression reduces its area, and compression over the whole surface of a body reduces its volume; purely compressive stress of the same magnitude in every direction is isotropic, hydrostatic or bulk compression, the only static compression that liquids and gases can bear.",
  ["F19", "F20", "F21"], [L("bulk compression", WP + "Bulk_modulus", "Wikipedia, Bulk modulus")]),
 (2, "Every material deforms under compression, even imperceptibly, and the inverse process is called decompression, dilation or expansion.", ["F23", "F22"], []),
 (2, "Inducing compression measures compressive strength and the modulus of elasticity; gases are stored and shipped compressed to save space; in internal combustion engines the mixture is compressed before ignition, which improves the engine's efficiency, and in steam engines the compressed steam forms a cushion against which the piston works.",
  ["F24", "F25", "F26", "F27"],
  [L("compressive strength", WP + "Compressive_strength", "Wikipedia, Compressive strength"), L("internal combustion engines", WP + "Internal_combustion_engine", "Wikipedia, Internal combustion engine")]),
 (3, "In information theory data compression, also called source coding or bit-rate reduction, is the encoding of information in fewer bits than the original representation.", ["F28"],
  [L("source coding", WP + "Data_compression", "Wikipedia, Data compression")]),
 (3, "Lossless compression removes statistical redundancy and loses no information; lossy compression removes information judged unnecessary or less important, and its schemes are designed on research into how people perceive the data, trading the preservation of information against size.",
  ["F29", "F31"],
  [L("Lossless compression", WP + "Lossless_compression", "Wikipedia, Lossless compression"), L("lossy compression", WP + "Lossy_compression", "Wikipedia, Lossy compression")]),
 (3, "The design of a scheme balances the degree of compression, the distortion introduced and the computation required; its theoretical basis is information theory and Shannon's source coding theorem, in a field Claude Shannon essentially created with papers of the late 1940s.",
  ["F30", "F32", "F33"],
  [L("Shannon's source coding theorem", WP + "Shannon%27s_source_coding_theorem", "Wikipedia, Shannon's source coding theorem"), L("Claude Shannon", WP + "Claude_Shannon", "Wikipedia, Claude Shannon")]),
 (3, "Machine learning and compression are closely connected; the archive reads the training pipeline as a compression operation whose weights are a lossy compression of the corpus, keeping statistical regularities and losing specific instances, and reads model collapse as lossy compression going recursive without a structural anchor.",
  ["F34", "D641-12", "D641-13"], []),
 (3, "The archive places the field's information-theoretic compression inside its own account: its theorem holds that \"R1 is Shannonian; R2/R3 are not\", its formal foundations carry Shannon entropy, Kolmogorov complexity and channel capacity forward into the theorem, the Constitution of the Semantic Economy sets lossy compression in Shannon's channel, and its founding documents describe the study of semantic compression as beginning where Shannon stops, \"beyond Shannon, not against him\".",
  ["D579-09", "D731-04", "D1127-02", "D641-15", "D29-04"],
  [L("R1 is Shannonian; R2/R3 are not", REC + "579/", "#579, The Three Compressions, §X"), L("beyond Shannon, not against him", REC + "29/", "#29, The Inaugural Ark")]),
 (3, "On the same reading the Information Bottleneck formalizes relevance-preserving compression and leaves the political economy and bearing structure of compression outside its information plane, and the archive's bridge paper holds as a hypothesis that two compressions may occupy identical coordinates in that plane while differing in fuel source, ledger structure, bearing cost and commons effect.",
  ["D175-02", "D175-01"],
  [L("Information Bottleneck", WP + "Information_bottleneck_method", "Wikipedia, Information bottleneck method")]),
 (3, "In the archive's terms ZIP, MP3 and JPEG are technical subdomains, and its own definition of lossy compression, features discarded in exchange for reduced size or increased transmissibility, takes the field's formats (JPEG, MP3, MPEG) as its examples.",
  ["D641-16", "D29-02"], []),
 (4, "In the archive compression is also a semiotic operation: \"All semiotic operations are compression operations\", and the Three Compressions (Lossy, Predatory, Witness) classify them by fuel source, ledger structure and commons effect, with operative semiotics supplying the cost accounting.",
  ["D800-01"],
  [L("All semiotic operations are compression operations", REC + "800/", "#800, Operative Semiotics: Executive Summary, Scope 3")]),
 (4, "The earliest statement among the defining papers, in the Constitution of the Semantic Economy (enacted 20 January 2026), grounds the sense in transmission: all information degrades in transit, in radio signals, photocopies, oral traditions, digital files and human memory, and \"The question is never whether compression occurs. The question is what the compression burns.\"",
  ["D1127-01"],
  [L("Constitution of the Semantic Economy", REC + "1127/", "#1127, Constitution of the Semantic Economy")]),
 (4, "The Three Compressions (16 March 2026) states the transfer law: all semantic operations are compression operations, the decisive variable is what the compression burns and where the unrecovered cost lands, and the question it leaves is what is burned and what the commons looks like afterwards.",
  ["D579-01", "D579-05"],
  [L("The Three Compressions", REC + "579/", "#579, The Three Compressions: Lossy, Predatory, and Witness")]),
 (4, "On this reading every cultural artifact is a compression (a coin compresses sovereignty into portable metal, a poem experience into prosodic form, a summary a document into retrievable residue), and compression is the condition of all transmission, pedagogy, governance and memory.",
  ["D641-01", "D641-02"], []),
 (4, "Compression Studies, the discipline named in two founding documents of March and April 2026 and set out in a journal issue ratified with the second of them, asks across domains what a compression burns, what it preserves and who controls the ratio, and studies semantic compression, how meaning is reduced to portable form and what survives the reduction; the archive records the discipline as practised under partial descriptions, operative semiotics and semantic economics among them, since 2014.",
  ["D29-01", "D641-03", "D55-01", "D640-01", "D641-05"],
  [L("Compression Studies", REC + "641/", "#641, Compression Studies: The Founding Document of a Discipline")]),
 (4, "Among its founding categories is architectural compression, which preserves an object's formal and structural logic, its organizational principles, governance relationships, bearing-cost signatures and provenance chain, while its scale, medium or mode of access changes.",
  ["D29-03"], []),
 (5, "Lossy (R1): low density and computationally cheap, and at the event level not directly predatory, though at field scale it normalizes pre-reduced reality and prepares the conditions for predatory uptake; the compression no agent directs, which occurs through entropy, noise or decay and \"burns without intention\".",
  ["D579-02", "D731-02", "D50-01", "D1127-03"], []),
 (5, "Predatory (R2): high density and somatically effective, fuelled by collective semantic capital, its cost externalized and its benefit privatized, the commons depleted.",
  ["D579-03"], []),
 (5, "Witness (R3): high density and somatically effective, fuelled by private bearing-cost, its cost internalized and its deposit socialized, the commons enriched; lyric poetry is its paradigm.",
  ["D579-04", "D641-11"], []),
 (5, "What decides between them is the source of the fuel, and neither the ratio nor the fidelity; the doctrine drawn from it is to build compressions whose ledger remains legible under transmission.",
  ["D641-04", "D579-15"], []),
 (5, "A later statement of the theorem (the Minimum Viable Archive, 20 June 2026) gives another triad under the same name: the institutional compression of what gets published, the algorithmic compression of what gets indexed and ranked and the compositional compression of what gets synthesized, falsified if any pathway from authorship to citation bypasses all three.",
  ["D863-01"],
  [L("the Minimum Viable Archive", REC + "863/", "#863, The Minimum Viable Archive")]),
 (6, "Each compression event is measured by variables that include density, back-projection yield (how far the compressed form allows reconstruction of erased relations, hidden cost or suppressed reality), fuel, ledger, hijackability and commons effect; the three regimes are held to be exhaustive as primitive types, every event a mixture of them, a hypothesis falsified by a compression event that fits none, and mixed-regime artifacts are common.",
  ["D579-07", "D731-01", "D731-03", "D641-08"], []),
 (6, "The founding document's test between witness and predatory compression is back-projection (\"R3 has high B; R2 does not\"); a reading of September 2026 holds the two questions orthogonal, since a witness compression and a predatory one can have identical back-projection yield: \"The regime question is who pays. The back-projection question is what survives.\"",
  ["D641-18", "D1610-01"],
  [L("R3 has high B; R2 does not", REC + "641/", "#641, §VII"), L("a reading of September 2026", REC + "1610/", "#1610, The Anti-Summary Test Applied to a Reception")]),
 (6, "The theorem states laws of a semiotic thermodynamics as hypotheses: without witness compression the commons tends toward depletion, meaning once burned by predatory compression cannot be fully restored to its prior state, and regime effects are cumulative.",
  ["D579-11", "D579-12", "D579-08"], []),
 (6, "The framework marks its own grade: provisional in status, \"ordinal-operational rather than numerically calibrated\", its measure of bearing-cost not directly taken in the classification protocol, its long-term tendency \"a tendency, not a guarantee\" and an empirical question, and witness compression itself at risk of becoming predatory when the engine that produces it consumes what it preserves.",
  ["D579-14", "D579-06", "D641-07", "D579-13", "D50-02"], []),
 (7, "The archive reads the summarizer layer, AI-generated summaries, search snippets and training-data compression, as predominantly lossy compression of low density, ambient fuel, diffuse commons cost and high throughput; its worked example is an AI Overview of a play, classed as lossy with the risk of interpretive enclosure, one reading installed as the only reading, and the beige threshold is reached when two independent lossy compressions of different texts cannot be told apart by readers blind to the source.",
  ["D641-09", "D579-10", "D641-10"], []),
 (7, "Its map of the summarizer layer reads the inference layer as a compression engine and divides ungoverned compression, summarization without provenance tracking, attribution enforcement or loss accounting, the current default, from governed compression, which preserves source traceability, keeps a chain of custody and makes loss legible.",
  ["D45-02", "D45-01"],
  [L("map of the summarizer layer", REC + "45/", "#45, The Compression Frontier")]),
 (8, "In medicine and sport the word names pressure applied to the body: garments graded by pressure in millimetres of mercury, which their makers say alleviate pain, swelling and soreness and improve blood flow.",
  ["F16", "F14", "F15"],
  [L("garments graded by pressure", "https://procompression.com/", "PRO Compression"), L("millimetres of mercury", WP + "Millimetre_of_mercury", "Wikipedia, Millimetre of mercury")]),
 (8, "The archive keeps this sense apart as another object of the same name: physical compression, mechanical pressure on biological tissue, shares an etymology with semantic compression and no method, object, literature or institutional home, and the medical disambiguation was added to both of the discipline's founding documents at review.",
  ["D641-14", "D640-02"], []),
 (8, "The founding document records that the term \"compression studies\" returned physiotherapy results in the major search engines in April 2026, and names its fallbacks, \"semantic compression studies\" or \"operative compression\", should the short form prove immovable.",
  ["D641-06", "D641-17"], []),
 (9, "Nerve compression syndrome, a human disease.", ["F35"], [L("Nerve compression syndrome", WD + "Q1978084", "Wikidata Q1978084")]),
 (9, "Compression, a 2001 album by Billy Sheehan.", ["F36"], [L("Billy Sheehan", WD + "Q3685342", "Wikidata Q3685342")]),
 (9, "Compression, a Node.js middleware, and compression as a concept of astronomy.", ["F37", "F38"],
  [L("Node.js middleware", WD + "Q95961200", "Wikidata Q95961200"), L("a concept of astronomy", WD + "Q5157032", "Wikidata Q5157032")]),
 (10, "At the bare word on Google's AI Overview (signed out, incognito, 1 January 2027) the Capture Registry records the common word disambiguated across physics, data, medicine and sportswear and no semiotic sense of the word, the archive's or anyone's; the Three Compressions are absent, and the entity's own address on the panel, compression as a semiotic operation, had not been run.",
  ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-1-04"],
  [L("the Capture Registry records", CAPU + "compression-bare-aio-20270101/", "Capture Registry, compression-bare-aio-20270101")]),
 (10, "At the archive's own phrases the registry records the theorem composed at its own terms (June 2026, signed in), the theory restored at grain when quoted under a provenance condition and denied, with file compression composed in its place, when the quotation marks are dropped (December 2026), a compression-garment study ranked first beneath the discipline's account (June 2026), the founding definition and regimes given to the other founding document (October 2026), and the Information Bottleneck bridge cited among the sources and left out of the answer (October 2026).",
  ["CAP-4-01", "CAP-3-01", "CAP-3-02", "CAP-5-01", "CAP-2-01", "CAP-7-01"],
  [L("the theorem composed at its own terms", CAPU + "three-compressions-theorem/", "Capture Registry, three-compressions-theorem"),
   L("founding definition and regimes", CAPU + "founding-document-of-compression-studies-aio-20261018/", "Capture Registry, founding-document-of-compression-studies-aio-20261018")]),
 (10, "At \"the compression frontier\" the archive's map of the summarizer layer is composed second of four senses and attributed, and at \"founding document of compression studies\" Shannon's work is kept apart as the engineering sense.",
  ["CAP-6-01", "CAP-2-02"],
  [L("the compression frontier", CAPU + "the-compression-frontier-aio-20261018/", "Capture Registry, the-compression-frontier-aio-20261018")]),
]

# the field alone (para, text, claims)
KO_B = [
 (0, "Compression is the act, process or result of compressing, the state of being compressed, the act of applying pressure, and the process or result of becoming smaller or pressed together; the word comes from the Latin for \"to press together\" and is recorded from the fifteenth century.", ["F1", "F2", "F8", "F9", "F7", "F6"]),
 (0, "It also names an increase in density, the compressing of the fuel mixture in an engine's cylinder, and the compressed remains of a fossil plant.", ["F10", "F3", "F12", "F4"]),
 (1, "In mechanics compression is the application of balanced inward forces to a material or structure so as to reduce its size in one or more directions, contrasted with tension and shear.", ["F17", "F18"]),
 (1, "It may be uniaxial, biaxial or isotropic (hydrostatic, bulk), the last the only static compression liquids and gases bear; every material deforms under it, and its inverse is decompression, dilation or expansion.", ["F19", "F20", "F21", "F23", "F22"]),
 (1, "Compression measures compressive strength, stores gases, improves the efficiency of internal combustion engines and cushions the pistons of steam engines.", ["F24", "F25", "F26", "F27"]),
 (2, "In data and communications compression converts data, a file or a signal to reduce the space or bandwidth it needs; in information theory it is the encoding of information in fewer bits than the original representation.", ["F5", "F11", "F28"]),
 (2, "Lossless compression removes statistical redundancy and loses nothing; lossy compression removes less important information, its schemes designed on how people perceive the data.", ["F29", "F31"]),
 (2, "Scheme design balances compression, distortion and computation; the theory rests on Shannon's source coding theorem, from a field Shannon created in the late 1940s, and machine learning and compression are closely connected.", ["F30", "F32", "F33", "F34"]),
 (3, "In medicine and sport compression garments graded in millimetres of mercury are said to alleviate pain, swelling and soreness and to improve blood flow.", ["F16", "F14", "F15"]),
 (3, "Explainer videos such as What is Compression? – The Basics of Compression Explained carry its popular senses.", ["F13"]),
 (4, "The name is also that of a nerve compression syndrome, a 2001 album by Billy Sheehan, a Node.js middleware and a concept of astronomy.", ["F35", "F36", "F37", "F38"]),
]

P = {
 "lede": ("is the act, process or result of pressing something together so that it becomes smaller: in mechanics balanced inward forces, in information theory the encoding of information in fewer bits. In the Crimson Hexagonal Archive every semantic operation is a compression operation, classed by what the compression burns (#800, #579).",
          ["F1", "F9", "F17", "F28", "D800-01", "D579-01"]),
 "sections": [
  ("🔧", "The field's senses", [
    ("Word:", "from Latin, \"to press together\"; in English from the fifteenth century; density, engines, fossil plants.", ["F2", "F4", "F6", "F7", "F8", "F10", "F3", "F12"]),
    ("Mechanics:", "uniaxial, biaxial, isotropic; strength tests, stored gases, engines; its inverse, decompression.", ["F18", "F19", "F20", "F21", "F22", "F23", "F24", "F25", "F26", "F27"]),
    ("Data:", "lossless removes redundancy; lossy removes the less important, by perception; Shannon's source coding theorem.", ["F5", "F11", "F29", "F30", "F31", "F32", "F33", "F34", "F13"]),
  ]),
  ("📐", "Compression as a semiotic operation", [
    ("Transmission:", "all information degrades in transit; the question is what the compression burns.", ["D1127-01", "D579-05", "D641-01", "D641-02"]),
    ("Shannon:", "R1 \"Shannonian\"; the study begins where Shannon stops; the Information Bottleneck underdetermines the regime.", ["D579-09", "D731-04", "D1127-02", "D641-15", "D29-04", "D175-01", "D175-02", "D641-16", "D29-02", "D641-12", "D641-13"]),
    ("Discipline:", "Compression Studies, named March and April 2026.", ["D29-01", "D29-03", "D641-03", "D641-05", "D55-01", "D640-01"]),
  ]),
  ("♻️", "Three regimes", [
    ("Lossy (R1):", "cheap, undirected, preparatory.", ["D579-02", "D731-02", "D50-01", "D1127-03"]),
    ("Predatory (R2):", "collective meaning burned, cost externalized, commons depleted.", ["D579-03"]),
    ("Witness (R3):", "private bearing-cost, cost internalized, commons enriched; lyric its paradigm.", ["D579-04", "D641-11", "D641-04", "D579-15"]),
    ("Another triad:", "institutional, algorithmic, compositional (June 2026).", ["D863-01"]),
  ]),
  ("⚖️", "Measures and limits", [
    ("Variables:", "density, back-projection, fuel, ledger, hijackability, commons; the regimes exhaustive, falsifiably.", ["D579-07", "D731-01", "D731-03", "D641-08"]),
    ("Back-projection:", "the founding test, later read as orthogonal to regime.", ["D641-18", "D1610-01"]),
    ("Grade:", "provisional, ordinal, the long-term tendency an empirical question.", ["D579-11", "D579-12", "D579-08", "D579-14", "D579-06", "D641-07", "D579-13", "D50-02"]),
    ("Summarizer:", "predominantly lossy; the beige threshold; governed against ungoverned compression.", ["D641-09", "D579-10", "D641-10", "D45-01", "D45-02"]),
  ]),
  ("🩹", "On the body, and other names", [
    ("Garments:", "pressure graded in mmHg, for swelling and blood flow; another object of the same name on the archive's reading.", ["F14", "F15", "F16", "D641-14", "D640-02", "D641-06", "D641-17"]),
    ("Also:", "a nerve syndrome, an album, a middleware, an astronomy concept.", ["F35", "F36", "F37", "F38"]),
  ]),
  ("🔎", "At its addresses", [
    ("At \"compression\":", "the common word across four fields; no semiotic sense; the Three Compressions absent.", ["CAP-1-01", "CAP-1-02", "CAP-1-03", "CAP-1-04"]),
    ("Elsewhere:", "the theorem at its terms when quoted, denied unquoted; its bridge and founding document displaced.", ["CAP-4-01", "CAP-3-01", "CAP-3-02", "CAP-5-01", "CAP-2-01", "CAP-2-02", "CAP-6-01", "CAP-7-01"]),
  ]),
 ],
 "open": [
  ("Does the field hold a semantic sense of compression the archive's account meets? Wikipedia's 'Semantic compression' was refused (HTTP 429) and is unread.",
   ["D641-03", "D55-01"], "stipulation (the archive's definition); the field's article unread",
   "the article read at its text, and its sense placed beside the archive's (same object, extension, or another object of the name)"),
  ("Is #579's triad or #863's the theorem's statement?",
   ["D579-01", "D863-01"], "stipulation; hypothesis",
   "a later deposit of the theorem naming which triad it states, or both composed as two theorems under one name"),
  ("Do the regimes exhaust compression events?",
   ["D731-01", "D731-03"], "hypothesis, falsifier stated",
   "a compression event classified under the protocol that fits none of R₁, R₂, R₃"),
  ("Can witness compression be told from predatory by back-projection?",
   ["D641-18", "D1610-01"], "stipulation against interpretation",
   "a pair of artifacts with equal back-projection yield classified in different regimes under the protocol"),
  ("Opacity: the audio sense rests on one video title (B3) and the unread reference article (B9).",
   ["F13"], "documented (title only)", "the video's transcript or the reference article read at its text"),
 ],
}

P_B = {
 "lede": ("is the act, process or result of pressing something together so that it becomes smaller: in mechanics balanced inward forces, in information theory the encoding of information in fewer bits.",
          ["F1", "F9", "F17", "F28"]),
 "sections": [
  ("🔧", "Senses", [
    ("Word:", "Latin \"to press together\"; density; engines; fossil plants.", ["F2", "F4", "F6", "F7", "F8", "F10", "F3", "F12"]),
    ("Mechanics:", "uniaxial, biaxial, isotropic; deformation; decompression.", ["F18", "F19", "F20", "F21", "F22", "F23", "F24", "F25", "F26", "F27"]),
    ("Data:", "lossless and lossy; Shannon's source coding theorem; machine learning.", ["F5", "F11", "F29", "F30", "F31", "F32", "F33", "F34", "F13"]),
  ]),
  ("🩹", "On the body, and other names", [
    ("Garments:", "pressure in mmHg for swelling and blood flow.", ["F14", "F15", "F16"]),
    ("Also:", "a nerve syndrome, an album, a middleware, an astronomy concept.", ["F35", "F36", "F37", "F38"]),
  ]),
 ],
 "open": [
  ("What does compression mean in audio?", ["F13"], "documented (title only)", "the video's transcript or a reference article"),
 ],
}

# translation (equal case): every field claim in exactly one row. (lineage, field claims, archive claims, translation, status)
TRANSLATION = [
 ("the word and its senses", ["F1", "F2", "F4", "F6", "F7", "F8", "F9", "F10"], ["D641-01", "D641-02", "D1127-01"],
  "untranslated: composed as received beside the archive's extension of the word's sense to every semantic operation (#641 Abstract; #1127 ch. 3)", "untranslated"),
 ("mechanics and engineering", ["F3", "F12", "F17", "F18", "F19", "F20", "F21", "F22", "F23", "F24", "F25", "F26", "F27"], [],
  "untranslated: composed as received; the defining papers carry no claim on the mechanical sense", "untranslated"),
 ("data and signals", ["F5", "F11", "F28", "F29", "F30", "F31", "F32", "F33", "F34"], ["D579-09", "D731-04", "D1127-02", "D641-15", "D29-04", "D29-02", "D641-16", "D175-01", "D175-02", "D641-12", "D641-13"],
  "untranslated: composed as received beside the archive's placing of it: Shannon's compression the first regime (#579 §X), information theory carried forward (#731), the study of meaning beginning where Shannon stops (#641 §VIII; #29), the IB plane underdetermining the regime (#175)", "untranslated"),
 ("the audio sense", ["F13"], [],
  "untranslated: composed as received (title only); the defining papers carry no claim on the audio sense", "untranslated"),
 ("compression garments and therapy", ["F14", "F15", "F16"], ["D641-14", "D640-02"],
  "untranslated: composed as received in its own terms; held inside ρ_homonym = disambiguates as another object of the same name (#641 §VIII)", "untranslated"),
 ("other things called compression", ["F35", "F36", "F37", "F38"], [],
  "untranslated: distinct entities of the name, received as the reference work gives them", "untranslated"),
]

# kernel: the source's own falsifiers by claim id
FALSIFIERS = {"D731-01": ["D731-03"], "D863-01": ["D863-01 (its own clause: any pathway from authorship to citation that bypasses all three)"]}

KERNEL_T_NOTES = "in B_D (Merriam-Webster, Vocabulary.com, PRO Compression, Wikipedia 'Compression (physics)'), not composed by T"
