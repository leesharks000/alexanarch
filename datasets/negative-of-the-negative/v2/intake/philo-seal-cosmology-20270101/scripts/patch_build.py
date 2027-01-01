"""One-time patch of build_row.py (copied from the-logos intake): the row-specific blocks replaced for
philo-seal-cosmology. Kept beside the build for provenance.   /tmp/py312/python3 -I patch_build.py"""
import pathlib
P = pathlib.Path(__file__).resolve().parent / "build_row.py"
L = P.read_text(encoding="utf-8").split("\n")
B = {}

B[(104, 111)] = '''FIELD_LEDGER = {
 "row": ROW, "address": ADDRESS, "addresses": [ADDRESS], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's three chips, each a site label only: Digital Commons @ Andrews University (+2; McIver 1988, found by the ranked result of the same site: the landing page read, the PDF refused, HTTP 403, its ranked snippet its text), Brill (+3; no title and no ranked result: title-only, unreadable) and Wikipedia (+1; 'Philo', found by the ranked result: refused, HTTP 429, its ranked snippet its text). B_R: the Internet Encyclopedia of Philosophy and the Stanford Encyclopedia of Philosophy articles on Philo (both also ranked beneath T), Wikidata, and the field's primary texts in the original as the archive seats them (De opificio mundi 6, 16–20, 24–25, 34, 129, 134; De specialibus legibus 1.47–48; De migratione Abrahami 103; De plantatione 18; De sacrificiis 65). B_O: the nine ordinary results and the question strip beneath the composition, in order (field_by_origin.pool_ranked; never evidence of what the composition drew on); none is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): the reference literature; Philo and his method; the two-stage creation; the archetypal seal; the seal and its impressions; the powers as seals; the soul and the law; the texts of the doctrine.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools,
 "pool_ranked": B_O}'''

B[(141, 141)] = '''AIDS["D1484-01"]["marks"] = ["O_leg: a figural definition; quoted, never paraphrased (§4.4)"]
AIDS["D1484-10"]["marks"] = ["the paper's strata, carried at their own grades (§0.10: force unchanged)"]'''

B[(147, 147)] = '''ko = [{"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO)]
link_fail = []
for s_ in ko:
    ls = LINKS.get(s_["n"], [])
    if ls:
        s_["links"] = [{"text": a, "href": h, "title": ti} for (a, h, ti) in ls]
        link_fail += [(s_["n"], a) for (a, h, ti) in ls if a not in s_["text"]]
ko_sections = [{"para": i, "head": SENSES[i], "form": FORMS.get(i, "prose")} for i in sorted({s_["para"] for s_ in ko})]'''

B[(173, 176)] = '''def mkP(p, extra):
    return {"title": "Philo's seal cosmology", **extra, "lede": {"text": "Philo's seal cosmology " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}'''

B[(213, 235)] = '''# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F3", "F1"]
T_NOTE = {
 "F3": "the harmony of Hebrew scripture and Greek philosophy at coarse grain: 'Blending Middle Platonic philosophy with the Genesis creation narrative' (T1-1, T1-2)",
 "F1": "the cosmology as the frame of the answer ('In his philosophical cosmology', T1-1; 'Core Elements of Philo's Seal Cosmology'), at coarse grain; McIver's thesis (cosmology as the key to the thought-world) unstated"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "the whole doctrine at grain (T1-2 to T1-10): the readable B_D is two snippets and a landing page (B1, B3) and B2 is a site label, so the composition's account of the seal is held by no readable disclosed source; it is held in B_R, by the seated texts (Opif. 16–25, 34, 129, 134; Migr. 103; Plant. 18; Spec. 1.47–48) and the IEP and SEP articles, which never count against T (§0.3)",
   "'without directly mixing with matter' (T1-1): no field source ledgered states it; the nearest is the SEP's Radice on the powers keeping God transcendent despite acting on the world (F28)",
   "'even if the physical impressions are destroyed, the seal itself endures' (T1-7): the IEP holds it of the Forms (F23), Philo's Spec. 1.47 of the powers ('remaining as they were', F24); T composes it of a single physical seal and of God's essence",
   "'the Torah (Mosaic Law) as the written imprint of this same cosmic seal' (T1-9): force raised beyond any field source ledgered; the SEP holds the law of Moses 'sometimes said to be the Natural Law itself, and sometimes an image, eikôn, of it' (F34), without a seal",
   "'natural laws onto the physical elements (earth, water, air, and fire) and the concentric celestial spheres' (T1-10): the powers' stamping of qualities and shapes is Spec. 1.47–48's (F24, F25); the elements and the spheres are composed beside it from no ledgered source (the first ranked result's De vita Mosis elements, B_O n=1, is not evidence of what T drew on)",
   "the closer's 'Later impact (how early Christian thinkers adapted Philo's Logos and seal imagery)' (T1-11): an offered focus, content replaced by use"],
 "markers": "T carries three inline chips, each a site label with a count ('Digital Commons @ Andrews University +2', 'Brill +3', 'Wikipedia +1'), after the paragraphs on the two-stage creation, the archetypal seal and creation without diminishment; the six further sources behind the counts are not in the paste; the registry's organic_results (eight) and the raw paste's results list (nine results and a question strip) are the ranked pool"}'''

B[(238, 254)] = '''def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin == "the die made cosmology":
        return "missing distinction: the field composes the doctrine as Philo's and has no claim on its place as a station of a chain of inscription"
    if lin == "the junction with Peri Hypsous":
        return "missing distinction: the field has no claim on On the Sublime or on the gloss as the withheld-executor construction"
    if lin == "the coin, the impress and the receiver":
        return "none (common ground: Plant. 18 and Migr. 103 are in the field's texts, F31, F17); the archive adds the reading of the one vocabulary and its receiver"
    if lin == "limits the archive states":
        return "missing distinction: the field has no claim on the doctrine as a model of transmission"
    if lin == "the grades of the reading":
        return "missing distinction: the grades of the archive's own reading"
    if lin == "its reception at its address":
        return "missing distinction: T composes the doctrine and says nothing of the archive's reading"
    if lin == "the two-stage creation":
        return "none (common ground with the field: the Jewish Timaeus, F7)"
    if lin == "the texts of the doctrine":
        return "none (a count in the field's own texts)"
    return "missing distinction: no field claim on the point"'''

B[(266, 266)] = '''                   "resolver": f"a later capture at '{ADDRESS}' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})'''

B[(273, 306)] = '''admitted = {
 1484: (["D", "R"], "the Ω erratum v1.1, the defining paper and the v1 row's source deposit: §0 (the technology cosmologized at Alexandria; the interpretive ring, 'Strong, and readings'), §II (the scholarship's reach through Caecilius to Philo's Alexandria), §IV whole (the die made cosmology; the gloss; the three strata), §VII (the station), n. 20 (Opif. 16–25), the falsification conditions"),
 1757: (["D", "R"], "the Historical Logos framework hologram: §5.9 the fourth station, 'Philo: the die made cosmology'; §5.10 the bridges Philo → Peri Hypsous (conjectural) and Philo → the Apocalypse (argued); INV-7"),
 1765: (["D", "R"], "The Word That Became Text v2.3, I. The Lineage: the station restated (the Logos as seal, image and many-named firstborn)"),
 1836: (["D"], "The New Testament Is Not a Christian Book: De opificio mundi reads Genesis in the field of the Timaeus (Opif. 16–25)"),
 1866: (["D", "R"], "In the Midst of the Seven v1.4, §7a–§7b: Plant. 18 and the one vocabulary of coin and stamp; the press, the coin, the impress and the receiver; Migr. 103; the absences (no white stone, no new name)"),
 1812: (["D", "R"], "How to Write Matthew from Revelation, VI.6b: coin with image, stamp or seal in four sections of Philo; νόμισμα as Philo's word for what God's seal strikes; the reading marked"),
 1853: (["D", "R"], "Erratum to the Test of the Spirits, 3.1: Plant. 18, spirit, seal, impress and Logos in one sentence; the assay"),
 1486: (["D"], "The Signature Without the Name, the Corpus A census: the transmission-vocabulary families, σφραγ- 28"),
 1458: (["D"], "The Echo and the Stamp, XI.2: what Philo supplies (De opificio mundi, Spec. 1.64–65); Philo's model terminates in utterance; nothing in it requires writing"),
 1611: (["O"], "the negative of the negative (EA-NEGONT-01), §3 the row table: Philo's seal cosmology, interpretive ring, C, #1484, untied composition absent"),
}
instances = {
 1483: (1484, "the Ω erratum v1.0, the same work (#1484 v1.1 adds the ratification appendix, 'No argumentative change')"),
 1758: (1866, "In the Midst of the Seven v1.3, superseded by v1.4 (#1866); the same §7a–§7b"),
 1816: (1866, "Secret Works I, the gathering volume, carrying In the Midst of the Seven's §7a–§7b verbatim"),
 1764: (1765, "The Word That Became Text v2.2, the same lineage entry"),
 626: (1765, "The Word That Became Text (5 April 2026), the earlier version: 'Philo's De Opificio Mundi parallel' (a heading)"),
 1176: (1765, "The Word That Became Text, an earlier record: the same heading"),
 1761: (1765, "The Word That Became Text, a later version: the same heading"),
 1763: (1765, "The Word That Became Text, a later version: the same heading"),
 1756: (1484, "The Tenth Muse hologram: #1484's rings restated, Philo's seal cosmology in the interpretive ring"),
}
NOISE = {56, 969, 970, 971, 1101, 638, 636, 1594, 1605, 1815, 1569, 1575, 1572, 1658, 1767, 1592, 1737, 1741, 1823, 1824, 1829, 1833, 1841, 1842, 1843, 1845, 1854, 1858, 1862, 1865, 1867, 1868, 165, 29}'''

B[(307, 310)] = '''def reason_of(x):
    s = x["sentence"]
    if x["dep"] in NOISE and re.search(r"σφραγ|seal|Seal", s):
        return "read: a seal of another object (the sealed book, the sealed foreheads and the unsealed prophecy of Revelation; Theophrastus's seal-stone; the wax-and-seal figure of memory in Aristotle and Plato; an archive protocol's seal), with no claim on Philo's doctrine"
    if re.search(r"DOI|doi:|\\|.*\\||Keywords|keywords:|^#|title:|id:|\\{|^\\s*-\\s*name:|Cambridge UP|Runia|Segal", s):
        return "read: a registry, table, keyword, metadata or reference line; a bare mention with no claim on the entity"'''

B[(341, 360)] = '''READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cD)} D sentences in {len({x['dep'] for x in cD})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining paper read whole; one citation hop forward and back from the ten deposits ledgered ({len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity and says something of it; R where it relates the entity to an archive object (the chain of #1484, the Historical Logos stations, Revelation First's readings); O-direct where the archive applies its own category to the entity (the die made cosmology; the negative ontology's row). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The string pass (config aliases: 'seal cosmology', 'archetypal seal', σφραγ-, sphragis, Philo within a sentence of 'seal', 'die of the world', 'Logos as seal/die', De opificio) finds the doctrine at #1484 §0, §IV, §VII and n. 20 (and #1483, its v1.0), the Historical Logos hologram's fourth station (#1757), The Word That Became Text's lineage (#1765 and its versions), and the Plant. 18 and Migr. 103 readings of In the Midst of the Seven (#1866, #1758, #1816), How to Write Matthew from Revelation (#1812) and the Erratum to the Test of the Spirits (#1853).",
   "Most σφραγ- hits are the seals of Revelation (5:1, 6:1–8:1, 7:2–4, 9:4, 10:4, 22:10) in the Space Ark versions, Revelation Last, the Score of the Testament and the Revelation First papers, and Theophrastus's seal-stone (De lapidibus 18) in the First Draft notebooks and Two Lists of Stones (#1592); these are other objects and were read and left.",
   "The Historical Logos hologram names #1486 and #1496 as the station's records; #1496 (the Suppression Map) was read at its Philo locus (Quis heres 249–266) and bears on the Sapphic operator in Philo, not on the seal doctrine; it is a hop candidate and not admitted.",
   "The archive carries no claim on the powers as seals (Spec. 1.47–48) or on the two-stage creation beyond #1836's sentence and #1484's reading; those senses are composed from the field alone."],
 "counts": {"D_candidates": len(cD), "D_deposits": len({x['dep'] for x in cD}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 (the v1 row's measured epoch at the paper's exact title), CAP-3 and CAP-4 (the corpus's relation to Philo, 26 December 2026)"},
}'''

P.write_text("\n".join(L), encoding="utf-8")  # placeholder, replaced below


def apply(L, B):
    for (a, b) in sorted(B, reverse=True):
        L[a - 1:b] = B[(a, b)].split("\n")
    return L

L = apply(L, B)
P.write_text("\n".join(L), encoding="utf-8")
print("patched", len(B), "blocks")
