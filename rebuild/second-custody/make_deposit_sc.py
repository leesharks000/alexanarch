#!/usr/bin/env python3
"""Issue body and session packet for the deposit of The Second Custody (Sparrow Wells, Provenance: Journal of Forensic Semiotics).
The author's word, 2026-12-03 16:00 EST: "lets go ahead and deposit custody ii"; byline and venue chosen 16:14: "Wells, Provenance journal".
No SPXI treatment (none asked; #1759, the first Wells narrative, carries none).
    python3 rebuild/second-custody/make_deposit_sc.py <number>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/the-second-custody/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/the-second-custody/packet.json"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
N = int(sys.argv[1]); reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TITLE = "The Second Custody: How the Books Came to Be Held"
draft = (H / "candidate-second-custody-v1.0.md").read_text(encoding="utf-8")
assert draft.startswith("# " + TITLE + "\n")
body = draft.split("\n", 1)[1].strip("\n") + "\n"
assert "draft v0" not in body and "Disclosure (draft)" not in body
REL = [(1759, "The Josephus Thesis: The Custody of the Name, the first custody (Sparrow Wells)"),
       (1826, "EA-CORPORA-46, the second-custody corpus, seated for this narrative"),
       (1740, "EA-CORPORA-34: Eusebius' Historia ecclesiastica, Irenaeus, Justin's Dialogue, the Muratorian fragment, Epiphanius"),
       (1824, "How to Compose a Messiah: the discernment of the Word and the six moves of the liquidation (§8.3, §9)"),
       (1825, "The Provenance of the Word: what was taken and the recovery (§12, §16)"),
       (1823, "Erasing the Reader: the citation of Revelation's title at Gal 1:12"),
       (1820, "the Irenaeus sentence and what it dates"),
       (1798, "Either Forgery or Fact: the genre imposed on the vital books"),
       (1758, "In the Midst of the Seven"), (1755, "Revelation First, the framework hologram"), (165, "The Pergamon Counter-Archive")]
AXN = {n: reg[n]["axn"] for n, _ in REL}
F = {
 "Protocol Version": "alexanarch-deposit-protocol/v1",
 "Title": TITLE,
 "Creator": "Wells, Sparrow",
 "ORCID": "0009-0000-1599-0703",
 "Date": "2026-12-03",
 "Description": ("A narrative by Sparrow Wells in Provenance: Journal of Forensic Semiotics, the sequel to The Josephus Thesis (#1759). It tells how the books came to be held after the Flavian custody: "
   "the composition passing out of one Roman centre and, over the second century, back into another, a church that came to hold the books, the offices that read them, and the account of where they came from. "
   "It reads the received story's witnesses as participants in the history they are taken to record: the Flavian household (Dio 67.14; Suetonius, Domitian 15, 17); 1 Clement and the office of sending in Hermas, Vis. 2.4.3; Ignatius on the archives (Philad. 8.2) and Polycarp's collection; "
   "the Didache's closing of the test of the speaking (11.7–8); Pliny 10.96 and Lucian's Peregrinus, who wrote many of the Christians' books (Peregr. 11); Justin; Rome's provisions (Dionysius of Corinth) and Melito's apology; "
   "Irenaeus's three conversions (the date, the four-formed gospel, the test) tied to the Roman list; Asia's refusal under Victor; Tertullian's \"Mea est possessio… Ego sum heres apostolorum\"; Hegesippus, Jude's grandsons and Papias as custodians of descent; the Liberian catalogue and Optatus; and Constantine's fifty copies, with Eusebius unable to place the Apocalypse. "
   "The claim is constitutive, by incentive and function: the second custody is these moves read together. Every quotation is checked against the seated originals (EA-CORPORA-46, #1826); the evidentiary levels are carried in the notes."),
 "Content Type": "Narrative (The Second Custody); journal article (Provenance: Journal of Forensic Semiotics); held claims marked in the notes",
 "License": "CC-BY-4.0",
 "Substrate Disclosure": ("AI-assisted (substrate). Written under the heteronym Sparrow Wells. Composed by Claude (TACHYON; Claude Opus 5.5, Anthropic) in a claude.ai session on 3 December 2026 under Lee Sharks's direction. "
   "The thesis and the frame are Lee Sharks's: the alternative history and its question (\"what path away from then back to the roman center?\"), the answer to the orthodox objection (\"first brown, then red\"), the ruling that this is a standalone Wells piece about \"projection of a narrative, i.e. historical narrative\", the inclusion of the Didache, the frame's narrative dependency on the first custody (Option B), the byline and the venue. "
   "The two-custodies frame and three formulations quoted in the notes come from LABOR, Lee Sharks's signed-in ChatGPT account, in an exchange forwarded on 3 December 2026, credited at the notes where used. "
   "Two outside readings of draft v0.1, DeepSeek and ChatGPT, were checked against the texts before adoption and are credited at the notes where their formulations are used. "
   "Every Greek and Latin quotation (61) is asserted verbatim against its seat by script (rebuild/second-custody/quotecheck_sc.py). The Crimson Hexagonal Archive is credited as a contributor: the work is built from its seatings and records."),
 "Keywords": ("The Second Custody, Sparrow Wells, Provenance: Journal of Forensic Semiotics, custody, Revelation First, Josephus Thesis, Flavius Clemens, Domitilla, 1 Clement, Hermas, Ignatius, Philadelphians 8.2, archives, Polycarp, Didache, discernment, conduct, "
   "Pliny 10.96, Lucian, Peregrinus, Justin Martyr, Dionysius of Corinth, Melito of Sardis, Irenaeus, four-formed gospel, Roman succession, Victor, Polycrates, Quartodeciman, Tertullian, De praescriptione, heres apostolorum, Dionysius of Alexandria, "
   "Hegesippus, Papias, Liberian catalogue, Optatus, Constantine, fifty copies, Eusebius, historical narrative, incentive and function"),
 "Related Identifiers": "\n".join(f"AXN deposit #{n} — {r}" for n, r in REL),
 "Version": "v1.0",
 "Methodology": ("A narrative in the form of #1759: the prose tells the history; the notes give each claim its level (demonstrated: argued from seated texts in a deposit of the archive; attested: the source quoted or cited at the locus, the reading the narrative's; held: the narrative's own claim). "
   "The sources are read in their original languages from the archive's seats: EA-CORPORA-46 (#1826), EA-CORPORA-34 (#1740) and EA-CORPORA-01. Every quotation is checked verbatim by script, Unicode-normalized; where a seat's OCR differs, the note says so. "
   "The method is incentive and function, not intent: what each move does, whoever made it. The standard it holds itself to is that it accounts for the documents' existence, preservation and arrangement, not that it refutes every claim of the received story."),
 "Falsification Conditions": ("The narrative weakens where a quoted locus is absent from its seat or misread there; where a move it describes can be shown not to do what the text shows it doing; where the received story's documents are shown to require a recording function the moves cannot account for; "
   "or where Revelation's priority (#1823, #1820), on which its frame rests, falls."),
}
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
REQ = ROOT / "data/internal-deposit-requests/the-second-custody"; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
WIKI = ("\"The Second Custody: How the Books Came to Be Held\" is a narrative by Sparrow Wells, a heteronym of Lee Sharks, deposited on 3 December 2026 in the Crimson Hexagonal Archive and published in Provenance: Journal of Forensic Semiotics. "
  "A sequel to The Josephus Thesis, it tells the history of the early Christian writings after the end of the Flavian dynasty as a history of custody: how, over the second century, a church in Rome came to hold the books, the offices that read them and the account of their origin. "
  "Reading the period's documents in Greek and Latin (1 Clement, the Shepherd of Hermas, Ignatius, the Didache, Pliny, Lucian, Justin, Irenaeus, Tertullian, Hegesippus, Papias, the Roman bishop lists and Constantine's commission of fifty Bibles), it treats them as participants in that history rather than records of it. "
  "It argues that letters, church orders, lists of bishops and claims of descent converted a literary composition into an inheritance held by offices, and that the account of this inheritance became the received history of the church, while the Book of Revelation, which names Rome as Babylon, remained in the collection its holders could not fully settle.")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": WIKI, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in REL]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
print(REQ, len(body.split()), "words")
