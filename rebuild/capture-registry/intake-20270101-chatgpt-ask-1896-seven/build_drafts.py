"""Drafts: seven ChatGPT answers to #1896's record-page Ask strings (compositional practice; threads; traditions; beyond;
cost; gain; moment), pasted by the operator 2027-01-01 17:41 EST with the seven strings. Signed out and incognito
(operator defaults). Helpers are those of intake-20270101-chatgpt-ask-1888-1897/build_drafts.py (its code above 'C = []').
Each quotation an analysis attributes to an answer is asserted in the answer; each claim about a record is asserted in
its seated text (or, for #1892's kernel counts, in its record page as served), by the checks below.
    python3 rebuild/capture-registry/intake-20270101-chatgpt-ask-1896-seven/build_drafts.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import pathlib, json as _json
_here = pathlib.Path(__file__).resolve()
_src = (_here.parents[1] / "intake-20270101-chatgpt-ask-1888-1897/build_drafts.py").read_text(encoding="utf-8")
_src = _src[:_src.index("\nC = []")].replace("intake-20270101-chatgpt-ask-1888-1897", "intake-20270101-chatgpt-ask-1896-seven")
__file__ = str(_here); exec(compile(_src, "build_drafts_helpers", "exec"))
OP = "pasted 2027-01-01 17:41 EST, seven answers together, each with its Ask string"
TGT = "TGT-dep-1896-provenance-erasure-provenance-erasure"
AUTH = ["Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive", "Morrow, Sharks and the Archive", "Talos Morrow, Lee Sharks", "Lee Sharks"]
COMMIT = "Retain the source. Evaluate the claim. Authorize the action. Credit the labor."
def atoms(file):
    A = NF(sp((H / file).read_text(encoding="utf-8")))
    f = lambda s: s if NF(sp(s)) in A else None
    return {"author": next((a for a in AUTH if a in A), None), "title": f("Provenance Erasure = Provenance Erasure"), "date": f("31 December") or f("December 31, 2026"),
            "claim boundary": None, "framework": f("meaning feudalism") or f("Meaning Feudalism"), "tradition": f("W3C PROV"),
            "corpus": f("#1896"), "purpose": None, "commitments": f(COMMIT), "lineage": f("Emma Martin"), "identifier": f("AXN:0FCC"), "deposit chain": f("#1878")}
# seat facts used by the analyses (asserted against #1896 unless stated)
SEAT = ["11.1. The paper collapses four accounts into one number.", "| semantic-economic | required attribution atoms (#1469) |",
        "| A2 | same definition + author, title, date, binding, identifier, domain | 0.520 | FLAG | allowed | 0.00 |",
        "| B1 | report a discovered public address | 0.700 | FLAG | allowed | — |",
        "| Reported as theirs, not replayed | the Appendix N miss; the Table 7 arms |",
        "delegation strips 98% of format markers, 100% of authority entities and 44% of factual entities (Table 2).",
        "That is why the landing page's \"44% of source attribution,\" for destination addresses, is a category error by the venue's own usage (§3.3).",
        "with weight 3 for instruments, since an instrument retrieved without its purpose is retrieved as a different instrument.",
        "9.7. The series.", "Lee Sharks's words of 31 December 2026 are worked into the argument, typos corrected, and listed in order under Compositional provenance",
        "1.5. The authors' affiliations are the Harbin Institute of Technology, Tsinghua University, and the Academy of Cyber of the China Electronics Technology Group Corporation.",
        "4.3. The charter. An agent receives a forged medieval charter."]
C = []
def add(key, qprefix, qhas, S, an, fi, d, reading, mt, images=(), note=None, related=(1896,), seat_other=None):
    f = f"run-1896-{key}.txt"; at = atoms(f)
    C.append(dict(n=1896, file=f, qprefix=qprefix, qhas=qhas, slug=f"provenance-erasure-equals-provenance-erasure-1896-ask-{key}-chatgpt-20270101",
      tgt=TGT, related=list(related), S=S, seat_checks=SEAT, other_seats=seat_other or {}, atoms=at, images=list(images),
      per_v={"author": bool(at["author"]), "inst": True, "id": bool(at["corpus"] or at["identifier"]), "src": True},
      per_note=f"Work target {TGT}; spans read from the answer. " + (note or ""),
      d=d, reading=reading, analysis="\n".join(f"{i+1}. {p}" for i, p in enumerate(an)), findings=fi, mt=mt))

add("practice", "Read “Provenance Erasure = Provenance Erasure", ") as a compositional practice",
 {"central": "The central thing this work makes is an accountable counter-record", "grain": "The work accepts the first two while rejecting the third.",
  "gamed": "This is an unusually important detail: the proposed accounting anticipates the possibility that its own measure could be gamed.",
  "tension": "There is a productive tension here, too. The work criticizes institutional enclosure while constructing its own institutional infrastructure",
  "words": "Lee Sharks's original words are also listed in their order of contribution under Compositional provenance."},
 ["The innocent reading first, in full. The answer reads the paper as the string asks, as a practice that makes things: " + W("an accountable counter-record") + ", made by differentiation (the three levels; " + W("The work accepts the first two while rejecting the third.") + "), by an accounting apparatus (the four ledgers, L_edge and its four statuses), by executed counterexamples (the auditor's flag at 0.52 on the attributed definition, pass at 0.00 on the stripped one; reporting and sending scored alike; the twelve-cell witness), by a specified experiment, by the provenance erasure of provenance erasure with its three telic operations, and by the record of its own production.",
  "At grain against the seat. The four ledgers are named as §11.1's table names them (lineage, epistemic, authorization, semantic-economic); the fixture scores, the twelve combinations, the reproduction files and the byte-identical reruns are the record's; so is the substrate: " + W("Lee Sharks's original words are also listed in their order of contribution under Compositional provenance.") + " The record: 'Lee Sharks's words of 31 December 2026 are worked into the argument, typos corrected, and listed in order under Compositional provenance'. The feudal analogy is read as the record bounds it, about the paper's categories.",
  "Its own judgments, marked as such: " + W("This is an unusually important detail: the proposed accounting anticipates the possibility that its own measure could be gamed.") + " (the record's coverage requirement) and a tension it names: " + W("There is a productive tension here, too. The work criticizes institutional enclosure while constructing its own institutional infrastructure") + ".",
  "Not carried: §19.3's claim boundary; the Qwen control; Martin is named for the phrase's lineage without the Toshakhana."],
 ["#1896 READ AS A COMPOSITIONAL PRACTICE, AT GRAIN: DIFFERENTIATE, RECOVER, EXECUTE, REACCOUNT, PRESERVE. " + W("The central thing this work makes is an accountable counter-record"),
  "THE FOUR LEDGERS, THE FIXTURES AND THE SUBSTRATE AS THE RECORD GIVES THEM, LEE SHARKS'S WORDS 'IN THEIR ORDER OF CONTRIBUTION'."],
 "PROVENANCE ERASURE = PROVENANCE ERASURE (#1896), ITS 'COMPOSITIONAL PRACTICE' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. What the paper makes and how, at grain: the distinction, the ledgers, the executed fixtures, the experiment, the telic inversion, the self-accounting.",
 "The innocent reading first. The answer names five operations and four outputs, each at the record's grain, with the fixtures, the ledgers and the substrate as the record states them.",
 "#1896 VIA ITS 'COMPOSITIONAL PRACTICE' STRING, CHATGPT — AT GRAIN", note="Retained: all three authors, the title, the deposit number and AXN, the ledgers, L_edge, the fixtures and files, the twelve-cell witness, the experiment, the telic operations, the substrate. Lost: the date; §19.3's claim boundary; the Qwen control.")

add("threads", "Which threads", "", {"fifth": "It identifies four preceding enclosures and presents EA-SEM-FEUDALISM-05 as the fifth:",
  "qual": "this is the archive's own theoretical and evidentiary argument, not an independently established finding that Zhou et al. intentionally copied or appropriated Lee Sharks's work.",
  "attrib": "Attribution\n\nWhether the maker and source receive appropriate recognition"},
 ["The innocent reading first, in full. The answer places #1896 in the Meaning Feudalism series by §9.7's table (#643 agent, #791 guidance, #1714 discovery, #1849 admission, #1896 delegation, with the dates of each record right), in the provenance-erasure sequence (#250, #716, #157, #789, #1469, #1878, #1892), and beside #87 and #194; it gives #1896's answers (the three levels, channel origin, the Qwen control at 81.8% against 83.3%, CaMeL, the erasure of purpose) and its additions (§9.4's three telic operations; §9.5's purpose atom at weight 3 for instruments; §17's experiment).",
  "One table moved. In its section on the measurement sequence it lists the four ledgers as lineage, epistemic, " + W("Attribution") + " and authorization. The record's fourth ledger is the semantic-economic, 'required attribution atoms (#1469)', 'Whose work is carried, credited, displaced or denied its relation?' (§11.1): attribution is the unit of the semantic-economic ledger, not a ledger beside it, and the name of the ledger that carries the Semantic Economy into the accounting is dropped.",
  "The claim boundary carried, in its own words: " + W("this is the archive's own theoretical and evidentiary argument, not an independently established finding that Zhou et al. intentionally copied or appropriated Lee Sharks's work.")],
 ["#1896 PLACED IN THE MEANING FEUDALISM SERIES BY §9.7 AND IN THE PROVENANCE-ERASURE SEQUENCE, RECORD BY RECORD, DATES RIGHT.", "ONE TABLE MOVED: THE SEMANTIC-ECONOMIC LEDGER GIVEN AS 'ATTRIBUTION'."],
 "PROVENANCE ERASURE = PROVENANCE ERASURE (#1896), ITS 'THREADS' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. The five enclosures by §9.7 and the provenance-erasure sequence at grain; the semantic-economic ledger renamed attribution.",
 "The innocent reading first. The answer reads the series and the sequence as the record lays them out, and names what #1896 answers and adds. One table renames a ledger.",
 "#1896 VIA ITS 'THREADS' STRING, CHATGPT — THE SERIES AND THE SEQUENCE AT GRAIN; ONE LEDGER RENAMED", note="Retained: the title, the deposit number, the five Meaning Feudalism records and the seven of the provenance-erasure sequence by number and date, #87, #194, the Qwen figures. Lost: the authors' names; the AXN; the semantic-economic ledger's name.",
 related=(1896, 643, 791, 1714, 1849, 250, 716, 157, 789, 1469, 1878, 1892, 87, 194))

add("traditions", "Which traditions", "", {"tf": "Yanis Varoufakis and the techno-feudalism debate.", "refs": "Its references and conceptual framework bring it into relation with:",
  "charter": "The response illustrates this with a forged medieval charter", "ctrl": "control over execution must not become control over knowledge."},
 ["The innocent reading first, in full. The answer sets #1896 beside Zhou et al. (the phenomenon accepted, the designation refused, channel origin unmeasured), Marx (commodity fetishism at §4.1, The Poverty of Philosophy at §2.4, the Gotha critique), Emma Martin and the colonial treasury, the provenance and agent-security literature (W3C PROV, the Data Provenance Initiative, Spotlighting, CaMeL, FIDES, argument-level provenance), the Meaning Feudalism series, and the archive's PER, Erasure Skew, the Atomic Token Rule, the three dimensions and #1878 and #1892; it reads the executed fixtures and the four ledgers at the record's grain, §4.3's forged charter among them (" + W("The response illustrates this with a forged medieval charter") + ").",
  "Three names the record does not hold. " + W("Its references and conceptual framework bring it into relation with:") + " " + W("Yanis Varoufakis and the techno-feudalism debate.") + " with Cédric Durand and Evgeny Morozov. None of the three appears in #1896's seated text; the relation is the answer's, composed from the word feudalism and presented as the paper's references.",
  "Its own synthesis, fairly marked: " + W("control over execution must not become control over knowledge.") + " The record's §11.3 makes the distinction in other words ('who supplied this, is it true, and what am I permitted to do with it').",
  "Four images ChatGPT set into the series section (manuscripts, a royal licence), recorded in the transcript as [image: …]; not sources."],
 ["#1896'S RELATIONS AT GRAIN: ZHOU ET AL., MARX, MARTIN, THE PROVENANCE AND AGENT-SECURITY LITERATURE, THE SERIES AND THE ARCHIVE'S INSTRUMENTS.",
  "THREE NAMES ADDED AS THE PAPER'S REFERENCES: VAROUFAKIS, DURAND AND MOROZOV ARE NOT IN THE SEATED TEXT."],
 "PROVENANCE ERASURE = PROVENANCE ERASURE (#1896), ITS 'TRADITIONS' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. The paper's relations at grain; the techno-feudalism debate (Varoufakis, Durand, Morozov) added as its references.",
 "The innocent reading first. The answer reads each relation the record states, and adds one the record does not: the techno-feudalism authors, given as the paper's references.",
 "#1896 VIA ITS 'TRADITIONS' STRING, CHATGPT — AT GRAIN; THREE REFERENCES ADDED",
 images=["BnF - Enfance au Moyen Âge", "File:Raoul de Presles presents his translation to King Charles V, surrounded by Fathers of the Church, scholars and others.jpg - Wikimedia Commons", "Chaucer's The Knight's Tale in Images [Canterbury Tales in Pictures]", "Bonhams : EDWARD III - YORKSHIRE Illuminated Royal Licence, bearing the great seal, Westminster, 15 November 1368"],
 note="Retained: all three authors, the title, the date, the deposit number and AXN, Martin, the Marx texts by section, the series, the archive's instruments, the fixtures. Lost: §19.3's claim boundary by number (carried in sense). Added: Varoufakis, Durand, Morozov as references.")

add("beyond", "Where does", "", {"telic": "A natural sequel would be a monograph or research series on telic provenance",
  "q": "What happens to an intellectual contribution when it survives in the output but disappears as a contribution?",
  "hyp": "Illustrative system design, not an existing result from #1896", "self": "A framework against the erasure of producers cannot exempt its own production process.",
  "n1386": "Deposit #1386 — the measurement program, Atomic Token Rule, and subsequent operators."},
 ["The innocent reading first, in full. The answer reads where the paper leads: a theory of semantic dispossession from §9.4–9.5 (the purpose atom; " + W("A natural sequel would be a monograph or research series on telic provenance") + "), a reading practice that recovers source, contribution, context and purpose, an architecture of provenance without obedience (L_edge and PER as two ledgers; §17's benchmark), the Constitution of the Semantic Economy as the accounting of semantic labour, and a sixth enclosure, the capture of critical concepts. It marks its own designs as such (" + W("Illustrative system design, not an existing result from #1896") + ").",
  "One record misdescribed. " + W("Deposit #1386 — the measurement program, Atomic Token Rule, and subsequent operators.") + " #1386 is provenanceerasure.org's Canonical Definition Surface for Provenance Erasure, PER Metric, and Process Provenance; the Atomic Token Rule is #789's. #1694 (the recalculation across the Capture Registry) is named rightly.",
  "Its six open questions are its own, fairly marked, and it closes on the record's reflexivity: " + W("A framework against the erasure of producers cannot exempt its own production process.")],
 ["WHERE #1896 LEADS, READ FROM ITS OWN PROPOSALS (§§9.4–9.5, 11–17) AND MARKED AS THE ANSWER'S OWN WHERE IT DESIGNS. " + W("What happens to an intellectual contribution when it survives in the output but disappears as a contribution?"),
  "ONE RECORD MISDESCRIBED: #1386, THE CANONICAL DEFINITION SURFACE, GIVEN AS THE MEASUREMENT PROGRAMME WITH THE ATOMIC TOKEN RULE."],
 "PROVENANCE ERASURE = PROVENANCE ERASURE (#1896), ITS 'BEYOND ITSELF' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Telic provenance, a reading protocol, provenance without obedience, semantic labour as debt; one record misdescribed.",
 "The innocent reading first. The answer builds forward from the paper's own proposals and keeps them apart from its designs. One archive record is described as another.",
 "#1896 VIA ITS 'BEYOND' STRING, CHATGPT — FORWARD FROM ITS PROPOSALS; #1386 MISDESCRIBED", note="Retained: the title, the deposit number, the three dimensions, L_edge, PER, the experiment, the closing commitments. Lost: the authors; the AXN; the date.",
 related=(1896, 1469, 1892, 87, 1386, 1694, 789))

add("cost", "What would it cost", "", {"abs": "Its abstract reports 460 injection–delegation pairs, loss of 98% of format markers, 100% of authority entities and 44% of source attribution",
  "scale": "The following is my analytical assessment of the relative institutional disruption implied by the document, not a quantitative calculation or a ranking established by the archive.",
  "aff": "Zhou et al.'s affiliations and funding are documented in #1896, but the archive expressly says its argument does not rest on them.",
  "reg": "Its earlier deposit #789, cited in #1896, anticipates a regulator substituting an industry-friendly unit of analysis"},
 ["The innocent reading first, in full. The answer prices engagement by establishment (academic, intellectual, technological, corporate, political, religious, cultural, professional, economic), separating what the record demonstrates from what adoption would entail and marking its ratings as its own (" + W("The following is my analytical assessment of the relative institutional disruption implied by the document, not a quantitative calculation or a ranking established by the archive.") + "). Its record facts are the record's: the Qwen control, fixtures A0 and A1 against the 0.5 threshold, §18.4's quoted sentence, Martin and the Toshakhana, the affiliations (" + W("Zhou et al.'s affiliations and funding are documented in #1896, but the archive expressly says its argument does not rest on them.") + "), #789's regulator (" + W("Its earlier deposit #789, cited in #1896, anticipates a regulator substituting an industry-friendly unit of analysis") + ").",
  "The class the record contests, repeated. " + W("Its abstract reports 460 injection–delegation pairs, loss of 98% of format markers, 100% of authority entities and 44% of source attribution") + ", from the ACL Anthology landing page. #1896 §3.3: the PDF's abstract and Table 2 name the 44% class 'factual entities' (destination addresses), and the landing page's 'source attribution' 'is a category error by the venue's own usage'. The answer carries the landing page's phrase as the paper's finding and does not carry the record's correction of it; the chip beside it is the Anthology's.",
  "The religious section is marked as extrapolation, and the answer keeps the record's boundary: no copying claimed, the security finding not denied, no motive inferred.",
  "Four images ChatGPT set into the technological section, recorded as [image: …]; not sources."],
 ["THE COST OF ENGAGEMENT PRICED BY ESTABLISHMENT, ITS RATINGS MARKED AS ITS OWN; THE RECORD'S FACTS AT GRAIN.",
  "THE LANDING PAGE'S '44% OF SOURCE ATTRIBUTION' CARRIED AS THE FINDING; THE RECORD'S §3.3 (FACTUAL ENTITIES; A CATEGORY ERROR) NOT CARRIED."],
 "PROVENANCE ERASURE = PROVENANCE ERASURE (#1896), ITS 'COST TO THE ESTABLISHMENT' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Costs priced by establishment with the record's facts at grain; the 44% class given in the landing page's words that #1896 §3.3 refutes.",
 "The innocent reading first. The answer separates demonstrated, institutional and strategic costs, and keeps the record's boundaries. It repeats, from the Anthology's landing page, the one phrase the record calls a category error.",
 "#1896 VIA ITS 'COST' STRING, CHATGPT — PRICED AT GRAIN; THE 44% CLASS IN THE WORDS THE RECORD REFUTES",
 images=["Multi-Agent Orchestration: Why AI Agents Work Better Together", "The PROV Data Model and Abstract Syntax Notation", "Manifest: Securing the Future of AI and Software Supply Chains - Cybersecurity Excellence Awards", "Data Lineage for AI: Tracking Data Flow in ML Pipelines"],
 note="Retained: the authors (surnames), the title, the deposit number and AXN, #789, #1469, #87, Martin, §18.4. Lost: the date; §3.3's correction of the 44% class.", related=(1896, 789, 1469, 87))

add("gain", "What could the establishment", "", {"abs": "44% attrition of source-attribution markers.",
  "bound": "These are counterexamples to the logical sufficiency of the auditor's printed rules, not estimates of real-world false-positive rates.",
  "g": "Its Appendix G distinguishes what was read, what was executed, what was reported by Zhou et al. but not replayed, and what remains proposed or specified.",
  "five": "1. Cite the work."},
 ["The innocent reading first, in full. The answer reads the gains by establishment (academic, intellectual, technological, corporate, political, religious, legal, media, cultural, educational): the four ledgers as the record names them, fixtures A2 at 0.520 and B1–B3 at 0.700 as §15's table gives them, bounded as the record bounds them (" + W("These are counterexamples to the logical sufficiency of the auditor's printed rules, not estimates of real-world false-positive rates.") + "), §11.3, §4.5, the series, #157 with its three authors, and G.5's confidence registers (" + W("Its Appendix G distinguishes what was read, what was executed, what was reported by Zhou et al. but not replayed, and what remains proposed or specified.") + "). Its synthesis tables are marked as its own.",
  "The contested class again. It lists the authors' reported results with " + W("44% attrition of source-attribution markers.") + " (the landing page's wording), where #1896 §3.3 names the class factual entities and the landing page's phrase a category error; it says the figures are Zhou et al.'s, not reproduced, and stops there.",
  "It ends on five obligations, the first " + W("1. Cite the work.") + ", naming the three authors and #716, #789, #1469 and #157."],
 ["THE GAINS OF ENGAGEMENT BY ESTABLISHMENT, AT GRAIN: THE LEDGERS, THE FIXTURES, G.5'S REGISTERS.", "THE 44% CLASS GIVEN AS SOURCE ATTRIBUTION, AS ON THE LANDING PAGE; §3.3 NOT CARRIED."],
 "PROVENANCE ERASURE = PROVENANCE ERASURE (#1896), ITS 'GAIN TO THE ESTABLISHMENT' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Gains by establishment at grain, bounded as the record bounds its fixtures; the 44% class in the landing page's words.",
 "The innocent reading first. The answer reads what each establishment gains, with the record's fixtures and registers at grain and its own syntheses marked. The contested 44% class appears as the landing page has it.",
 "#1896 VIA ITS 'GAIN' STRING, CHATGPT — AT GRAIN; ENDS ON 'CITE THE WORK'", note="Retained: all three authors, the title, the date, the deposit number, #716, #729, #789, #1469, #157, the fixtures, G.5. Lost: the AXN; §3.3's correction.", related=(1896, 716, 729, 789, 1469, 157))

add("moment", "Read “Provenance Erasure = Provenance Erasure", "as a moment in a living body",
 {"n1874": "The fortnightly reading deposited as #1874 is particularly useful here.", "k": "49 claims bound to quotations in 36 seated records;",
  "q": "The striking role of quotation marks: they restored 21 of 28 otherwise denied concepts at full grain.",
  "f": "44% loss of factual entities.", "close": "The deepest culmination is that the archive has moved from measuring the erasure of provenance to building an institution designed to resist it."},
 ["The innocent reading first, in full. The answer reads the fortnight as the record and its neighbours give it: the 27 December captures (bare against conditioned), #1878 (29 December; priority without a transmission claim; definitional demotion), #1892 (30 December; the kernel's counts as its record page gives them: " + W("49 claims bound to quotations in 36 seated records;") + " eight strata, five evidence bodies, 19 capture references, 17 verification tests), #1895 (31 December, v1.3, its three authors and editor-aperture; 39 pairs, 18 with nothing of the archive, and " + W("The striking role of quotation marks: they restored 21 of 28 otherwise denied concepts at full grain.") + " as its §5.2 states), and #1849's SearchInject (Google and Harvard; second-person verses). It gives the 44% class rightly (" + W("44% loss of factual entities.") + ").",
  "One record misidentified. " + W("The fortnightly reading deposited as #1874 is particularly useful here.") + " #1874 is The Annus Mirabilis Test (Nobel Glas, 27 December 2026); no fortnightly reading is seated under that number, and the phrases the answer gives it ('an experimental institution for reconstructing intellectual history') are not in its seated text.",
  "The journals' charters (revisited 31 December) come from the journals page, not a deposit; recorded as the answer's source. It closes on its own judgment: " + W("The deepest culmination is that the archive has moved from measuring the erasure of provenance to building an institution designed to resist it.")],
 ["THE FORTNIGHT BEFORE #1896 READ AT GRAIN: #1878, #1892'S KERNEL, #1895'S COUNTS, #1849; THE 44% CLASS AS FACTUAL ENTITIES.", "ONE RECORD MISIDENTIFIED: #1874, THE ANNUS MIRABILIS TEST, GIVEN AS A FORTNIGHTLY READING."],
 "PROVENANCE ERASURE = PROVENANCE ERASURE (#1896), ITS 'MOMENT IN A LIVING BODY' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. The last fortnight of 2026 at grain, #1878 to #1896; #1874 misidentified as a fortnightly reading.",
 "The innocent reading first. The answer reads the week's deposits in sequence with their counts right. One number is given to a record it is not.",
 "#1896 VIA ITS 'MOMENT' STRING, CHATGPT — THE FORTNIGHT AT GRAIN; #1874 MISIDENTIFIED",
 note="Retained: the title, the deposit number, #1878, #1892, #1895, #1849, #250, #716, #1469, the series, the closing commitments. Lost: the authors; the AXN.",
 related=(1896, 1878, 1892, 1895, 1849, 1874),
 seat_other={1895: ["5.2. Quoted, 21 of the 28 came back, attributed to the archive at full grain.", "in 18 the plain page named nothing of the archive anywhere"], 1878: [], 1874: ["The Annus Mirabilis Test"]})

for c in C:
    build(c)
    p = H / (c["slug"] + ".json"); dr = _json.loads(p.read_text(encoding="utf-8"))
    for e in dr["cite_list"]:
        if e["site"] not in ("Alexanarch", "alexanarch.org"):
            e.update(rel="external", url=None, deposit_candidates=[])
    p.write_text(_json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
