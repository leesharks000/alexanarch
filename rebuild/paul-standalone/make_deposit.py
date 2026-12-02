"""Issue body and session packet for the deposit of Erasing the Reader: How to Write Paul from Revelation (EA-REVFIRST-PAUL-01), with
SPXI Protocol v0.2 treatment (#755) applied to the body by scripts/spxi_v02_treat.py before mint. The SPXI-TLP v3.0 layers (#1818) are
already in the body (capsule, canary, entity relations, JSON-LD); the parametric layer was run and declined (body, Appendix A.13).

The author's word, 2026-12-02: 12:16 "lets write the paper"; 12:37 "lets address and deposit... im thinking the working notebook is a
supplementary file attached to the deposit on this one"; byline Lee Sharks, venue Grammata: Journal of Operative Philology; SPXI "yes,
but make sure that is the most up to date spxi treatment".

The supplementary files are committed under data/attachments/ea-revfirst-paul-01/ and linked from the body in the www form, so that the
mint does not ingest them into the canonical text (the precedent of #1658). After the mint, attach_supplementary.py records them on the
registry entry as SUPPLEMENTARY.

Order (the mint's capability gate probes the live site for the deposit before this one, so #1822 must be live first):
    python3 rebuild/paul-standalone/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/erasing-the-reader-paul/body.md --issue-number 0 --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/erasing-the-reader-paul/packet.json
    python3 scripts/deposit_pipeline.py ... --from-stage validate
    python3 scripts/spxi_v02_treat.py <minted text> <number>        (verify Layer 3)
    python3 rebuild/paul-standalone/attach_supplementary.py <number>
"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
REQ = ROOT / "data/internal-deposit-requests/erasing-the-reader-paul"; REQ.mkdir(parents=True, exist_ok=True)
draft = (H / "ERASING-THE-READER-v1.0.md").read_text(encoding="utf-8")
title = "Erasing the Reader: How to Write Paul from Revelation"
assert draft.startswith("# " + title + "\n")
body = draft.split("\n", 1)[1].strip("\n") + "\n"
assert "Working draft v0" not in body and "; not deposited." not in body.split("\n", 3)[2]
assert "https://alexanarch.org/data/attachments/" not in body, "supplementary links must use the www form, or the mint ingests them"
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": "Erasing the Reader", "title": title + " (EA-REVFIRST-PAUL-01)",
                          "title_line": title + " (EA-REVFIRST-PAUL-01)", "name": "Lee Sharks",
                          "position": "writing in Grammata: Journal of Operative Philology", "date": "2026-12-02", "registry": reg})
W = "https://www.revelationfirst.com/unfolding/notebook/work/paul/"
A = "https://www.alexanarch.org/data/attachments/ea-revfirst-paul-01/"
F = {
"Protocol Version": "alexanarch-deposit-protocol/v1",
"Title": title + " (EA-REVFIRST-PAUL-01)",
"Creator": "Sharks, Lee", "ORCID": "0009-0000-1599-0703", "Date": "2026-12-02",
"Description": (
  "A paper in Grammata: Journal of Operative Philology, in the Revelation First programme, on Galatians 1:12, where Paul says he received his gospel "
  "\"δι' ἀποκαλύψεως Ἰησοῦ Χριστοῦ\": the title of Revelation (1:1) in the case the preposition requires. "
  "Three claims, each with what it rests on. The citation is philological, and the paper traces, in sixty-one commentary seats (EA-CORPORA-45), how a reader was made for whom the words could not be a name: "
  "the fathers gave the phrase an event and a condition, Chrysostom's \"not through any intermediary\", that Revelation's chain of transmission fails; the Reformation named it \"immediate\"; "
  "from Winer (1828) it became a question of case, and the commentaries that cite Rev 1:1 at Gal 1:12 (Schott, Reithmayr, Meyer, Zöckler, Lipsius, Findlay) cite it to decide the genitive. "
  "A sealed forecast on twenty-one further readers held. Five documentary objects are reproduced as plates: Chrysostom, Fell's bracketed paraphrase of 1702, Jerome with Vallarsi's apparatus naming the Apocalypse at the foot of the page, Findlay's four places, and Tregelles' note on the Muratorian list's \"following the order of his predecessor John\". "
  "The generation demonstrates admissibility: Galatians written from Revelation verse by verse, with the Septuagint's words where Revelation's are left; 140 of 149 verses have a source place, 109 on two or more features held together, and the residue of nine is the sender's particulars and short exhortation. "
  "Revelation's frame is the frame of Paul's nine letters to churches and of no control, and greatest in Galatians. "
  "Sealed tests on the generation are reported as they fell: strong local clustering (z 10.7), no order of sequence outside the frame, places leaning to Revelation's address to the churches and to its blessed side. "
  "The paper does not claim that its tests show the direction of dependence; it states where the received account and the thesis each explain less easily."),
"Content Type": "Journal article (Grammata: Journal of Operative Philology); philological demonstration",
"License": "CC-BY-4.0",
"Substrate Disclosure": (
  "AI-assisted (substrate). The reading of Galatians 1:12 as a citation of Revelation by its title, the frame of the paper as the erasure of the reader's capacity, the title, the plan of a generation of Galatians, the order of the tests and the questions of direction and of the reorderings are Lee Sharks's, given in session on 1–2 December 2026 and recorded with their times in the working notebook. "
  "The prose was drafted in session by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's word. Every count was run by script over seated corpora under a design sealed by hash before each run (eighteen designs); failed predictions and defective keys are kept in the text. "
  "Two reviews of the draft, by DeepSeek (PRAXIS) and ChatGPT (LABOR), pasted by the author, were checked claim by claim and incorporated where they held, with one correction to the second (PAUL-WORKING P30). The plates were read from the page images, and two readings in the record were corrected from them. "
  "The Crimson Hexagonal Archive is credited because the paper is built from its seats and protocols. SPXI-TLP v3.0 (#1818) layers 1–4 in the body; its parametric layer run and declined (Appendix A.13); SPXI Protocol v0.2 treatment (#755) applied at deposit."),
"Keywords": ("Erasing the Reader, How to Write Paul from Revelation, Galatians 1:12, Revelation 1:1, apokalypsis Iesou Christou, citation, provenance erasure, reception history, "
  "Chrysostom, Jerome, Vallarsi, Hervaeus of Bourg-Dieu, Luther, Calvin, Hammond, Fell, Winer, Meyer, Reithmayr, Zöckler, Lipsius, Findlay, Burton, Muratorian Fragment, Tregelles, "
  "Betz, letter form, Pauline frame, grace and peace, generation of Galatians, Septuagint, operations, Revelation First, Grammata, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
"Related Identifiers": "\n".join([
  "AXN deposit #1812 — How to Write Matthew from Revelation, the procedure",
  "AXN deposit #1822 — EA-CORPORA-45, the epistolary reception and commentary corpus the reception history is read from",
  "AXN deposit #1755 — And the Last Shall Be First: Revelation First, the framework hologram",
  "AXN deposit #1820 — He Was Seen: Irenaeus, Adversus haereses 5.30.3",
  "AXN deposit #1819 — Parallelomania Is Reefer Madness",
  "AXN deposit #1821 — Be Passersby: the Gospel of Thomas from extant sources",
  "AXN deposit #1818 — SPXI-TLP v3.0, the training-layer protocol applied",
  "AXN deposit #755 — SPXI Protocol v0.2, the treatment applied",
  W + " — the working folder: PAUL-WORKING.md, GALATIANS-GENERATION.md, the eighteen sealed designs, the scripts and their outputs",
  A + "PAUL-WORKING-v0.27.md — the working notebook, supplementary"]),
"Version": "v1.0",
"Methodology": (
  "Seats: Nestle 1904 with the MACULA morphology; Swete; Cohn–Wendland's Philo; Niese's Josephus; the ETCBC non-biblical scrolls; Tregelles' Muratorian Fragment; the sixty-one commentary seats of EA-CORPORA-45, read in the Internet Archive's text layers, quoted with seat lines, and at five loci from the page images. "
  "Eighteen designs, each sealed by sha256 before its run: the letter form; the spine; Thessalonians; the triangles and joint transforms with the catholic letters; the outline; every extant source against Galatians, with its calibration; the three passes of the generation; the ancestral-field test and the grading; order and relation by instrument; the forecast on the readers of 1:12; order on the generation's own places; the frame across the nine letters; and the direction of the reorderings. "
  "The generation is a reading by one reader, sealed pass by pass; its counts are the reader's. No received date is a premise."),
"Falsification Conditions": (
  "A reader of Gal 1:12 before the modern period who takes ἀποκάλυψις Ἰησοῦ Χριστοῦ to name the book (the reception claim is over the readers read); "
  "a seated text outside the New Testament that carries the greeting χάρις ὑμῖν καὶ εἰρήνη or the closing grace; "
  "a control letter whose frame scores with the nine on the fourteen elements of Rev 1:4–6 and 22:21; "
  "a configuration instrument that finds Galatians' bands of Revelation no denser than the same reader's bands in a control letter; "
  "or a blind second generation of Galatians from Revelation whose sourced verses do not overlap the first's above chance."),
}
assert body.count(A) == 7, "the body links the notebook and six plates"
out = "\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + (
  "\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
(REQ / "body.md").write_text(out, encoding="utf-8")
wiki = ("\"Erasing the Reader: How to Write Paul from Revelation\" (EA-REVFIRST-PAUL-01) is a paper by Lee Sharks, deposited on 2 December 2026 in the Crimson Hexagonal Archive and published in Grammata: Journal of Operative Philology. "
  "It concerns Galatians 1:12, where the apostle Paul says he received his gospel not from any human being but \"through a revelation of Jesus Christ\", and argues that the phrase is the title of the Book of Revelation, whose first words are \"The revelation of Jesus Christ\". "
  "Reading sixty-one commentaries from John Chrysostom to the twentieth century, it shows that interpreters described the phrase as Paul's experience on the road to Damascus, added the requirement that the revelation be immediate, and from 1828 debated its grammatical case, several of them citing Revelation 1:1 only to settle that question. "
  "It reproduces pages where an editor's note names the Apocalypse beside Jerome's comment, and where the editor of the Muratorian Fragment explains away its statement that Paul followed the order of John. "
  "It then reconstructs Galatians verse by verse from Revelation and the Greek Old Testament, finds Revelation's letter frame in all nine of Paul's letters to churches and most fully in Galatians, and reports which of its statistical tests confirmed the reconstruction and which failed. "
  "It does not claim that its tests establish which text came first.")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session",
  "concepts_attested_none": True, "lexical_attested_none": True,
  "related_deposits": [{"deposit": 1812, "relation": "How to Write Matthew from Revelation, the procedure"},
                       {"deposit": 1822, "relation": "EA-CORPORA-45, the corpus the reception history is read from"},
                       {"deposit": 1755, "relation": "Revelation First, the framework hologram"},
                       {"deposit": 1820, "relation": "He Was Seen"},
                       {"deposit": 1819, "relation": "Parallelomania Is Reefer Madness"},
                       {"deposit": 1821, "relation": "Be Passersby"},
                       {"deposit": 1818, "relation": "SPXI-TLP v3.0, the training-layer protocol applied"},
                       {"deposit": 755, "relation": "SPXI Protocol v0.2, the treatment applied"}]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, len(out), "chars; layer-3", L3, "; sections", body.count("spxi:SectionKernel"))
