"""Issue body and session packet for the deposit of He Was Seen (EA-REVFIRST-IRENAEUS-01), with SPXI Protocol v0.2 treatment applied to
the body by scripts/spxi_v02_treat.py before mint. The author's word: 2026-11-30 22:37 "after this we'll need an extended philological
note on iranaeus' grammar"; 23:12 "i would like it definitively established"; 23:52 "lets close those remaining gaps, spxi treat, and
deposit. this one goes to revfirst, too". The number and hex are those the mint will assign (checked again after mint).
    python3 rebuild/irenaeus-note/make_deposit.py <number> <hex>"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
REQ = ROOT / "data/internal-deposit-requests/he-was-seen-irenaeus"; REQ.mkdir(parents=True, exist_ok=True)
draft = (H / "HE-WAS-SEEN-draft.md").read_text(encoding="utf-8")
title = "He Was Seen: A Philological Note on Irenaeus, Adversus haereses 5.30.3, and Why It Is Not Evidence for the Date of Revelation"
assert draft.startswith("# He Was Seen: A Philological Note on Irenaeus, *Adversus haereses* 5.30.3, and Why It Is Not Evidence for the Date of Revelation\n")
body = draft.split("\n", 1)[1].strip("\n") + "\n"
assert "not deposited" not in body and "working draft v0" not in body
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": "He Was Seen", "title": title + " (EA-REVFIRST-IRENAEUS-01)", "title_line": title + " (EA-REVFIRST-IRENAEUS-01)", "name": "Lee Sharks",
                          "position": "writing in Grammata: Journal of Operative Philology", "date": "2026-12-01", "registry": reg})
F = {
"Protocol Version": "alexanarch-deposit-protocol/v1",
"Title": title + " (EA-REVFIRST-IRENAEUS-01)",
"Creator": "Sharks, Lee", "ORCID": "0009-0000-1599-0703", "Date": "2026-12-01",
"Description": (
  "A philological note in Grammata: Journal of Operative Philology, in the Revelation First programme, on the one sentence that carries the late date of Revelation: Irenaeus, Adversus haereses 5.30.3, preserved in Greek by Eusebius (HE 3.18.3; 5.8.6). "
  "The received reading, that the vision 'was seen' toward the end of Domitian's reign, is stated first and at its strongest. The note argues that it is forced: the verb ἑωράθη has no expressed subject, the last finite verb before it has the name as subject, and every check the sentence allows selects the person, John, who 'was seen' nearly in Irenaeus's generation. "
  "The reason clause must explain why the name would have been spoken through that man, and only the person-reading does; the seer of the epithet is the seen of the reason clause, the reciprocity on which Irenaeus's argument from witnesses turns. "
  "A census of ἑωράθη over the archive's 322 seated corpora and the Perseus and First1KGreek corpora finds it of persons, a fleet and a fire seen by a crowd, never of a revelation; an apocalypse is 'seen' in Greek only with the seer as subject; Irenaeus never makes the Apocalypse the subject of a verb. "
  "Asked whether adjacency is the default at γάρ, the note tests it on MACULA's annotated New Testament under sealed designs: the adjacent noun takes an unexpressed subject in 16 of 43 cases, and the author's own sharper prediction also failed. The Latin's neuter visum est and Eusebius's framing 'about John' are placed exactly. "
  "Even granted, the vision-reading dates a seeing, not a writing. The note sets a reporting standard for any citation of the sentence, states what would answer it, and reports where the scholarship has conceded the ambiguity and kept the pillar."),
"Content Type": "Journal article (Grammata: Journal of Operative Philology); philological note",
"License": "CC-BY-4.0",
"Substrate Disclosure": (
  "AI-assisted (substrate). The thesis that reading ἑωράθη as the vision is forced, the demand that the note be definitive, and the question whether adjacency is the default at γάρ are Lee Sharks's, given in session on 30 November 2026 and recorded with their times. "
  "The prose was drafted in session by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's word; every count was run by script over seated and open corpora, every Greek and Latin quotation checked against the seats by script (rebuild/irenaeus-note/check_quotes.py); the γάρ and root-echo tests ran on MACULA's annotations, made by others without reference to this question, under designs sealed by hash before each run. "
  "Reviews of the working drafts by DeepSeek and ChatGPT were pasted by the author, checked against the seats and incorporated where they held, with the corrections kept in the text. The Crimson Hexagonal Archive is credited because the note is built from its seats and protocols. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
"Keywords": ("Irenaeus, Adversus haereses 5.30.3, ἑωράθη, Eusebius, Historia ecclesiastica 3.18, Historia ecclesiastica 5.8, date of Revelation, Domitian, John of Patmos, Apocalypse, "
  "unexpressed subject, γάρ, discourse prominence, MACULA Greek, Latin Irenaeus, visum est, Dio Chrysostom, Clement of Alexandria, pseudo-Clementine Homilies, R. H. Charles, Adela Yarbro Collins, Wettstein, "
  "reporting standard, reception history, Revelation First, Revelation Early, Grammata, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
"Related Identifiers": "\n".join([
  "AXN deposit #202 — Revelation First ≠ Revelation Early, whose falsifier (d) this note answers",
  "AXN deposit #1766 — Critique of Pure Inference, §11.1, the audit this note extends and corrects at one row",
  "AXN deposit #1735 — Revelation First: Literary Genealogy and the Missing Ancestors of the Epistles, §II.1",
  "AXN deposit #1812 — How to Write Matthew from Revelation, section O",
  "AXN deposit #1819 — Parallelomania Is Reefer Madness",
  "AXN deposit #755 — SPXI Protocol v0.2, the treatment applied",
  "https://www.revelationfirst.com/unfolding/irenaeus/ — the note on the programme's site",
  "https://github.com/leesharks000/alexanarch/tree/main/rebuild/irenaeus-note — the census, the tests, their seals and the quotation check"]),
"Version": "v1.0",
"Methodology": (
  "The sentence is parsed unit by unit and its received reading stated at its strongest. Every form of ἑωράθη in the seated corpora and in every Greek file of PerseusDL canonical-greekLit (commit 6d7829c) and OpenGreekAndLatin First1KGreek (commit ed91552) is listed with its subject; passives of ὁράω near vision nouns are listed likewise. "
  "Irenaeus's ten Latin uses of Apocalypsis are read in Harvey. Two editions of Eusebius are read at 3.18 and 5.8. Three tests ran on MACULA Greek's referent annotations (Nestle 1904, commit 8423afe), each under a design sealed by hash: where the unexpressed subject of a γάρ-clause goes (adjacent noun, previous subject, neither), with δέ and καί as controls, and where the subject of a passive goes after an active form of the same verb. Failed predictions and a defective first run are reported as they fell."),
"Falsification Conditions": (
  "In Greek before about 250: ἀποκάλυψις, a book of that name or a vision as the subject of ἑωράθη, or of a passive of ὁράω without seer or place, in a frame of public time; an author's usage showing a switch to an object embedded in an identifying epithet as the unexpressed subject of a following passive across γάρ; "
  "a reading of 5.30.3 before Eusebius or in Eusebius that names the vision as the subject; or a test on annotated Greek outside the New Testament in which adjacency decides the subject of γάρ-clauses in most cases."),
}
out = "\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + (
  "\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
(REQ / "body.md").write_text(out, encoding="utf-8")
wiki = ("\"He Was Seen\" (EA-REVFIRST-IRENAEUS-01) is a philological note by Lee Sharks, deposited on 1 December 2026 in the Crimson Hexagonal Archive and published in Grammata: Journal of Operative Philology. "
  "It concerns a sentence of Irenaeus of Lyon, Against Heresies 5.30.3, preserved in Greek by Eusebius, which is commonly cited as the earliest evidence that the Book of Revelation was written near the end of the emperor Domitian's reign, about 95. "
  "The sentence's verb, 'was seen', has no stated subject, and translators supply 'the vision'. The note argues that the sentence instead says that John himself was seen, that is, was alive and known to people, not long before Irenaeus's own generation, and that the vision reading, though grammatically possible, is not supported by the sentence's argument, its chapter, Irenaeus's usage or attested Greek. "
  "It supports this with a search of the form across large open corpora of ancient Greek and with tests on an annotated Greek New Testament, and it reports results that went against its own predictions. "
  "It concludes that even on the conventional reading the sentence dates a vision rather than the writing of a book, and it proposes a standard for how the sentence should be cited.")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session",
  "concepts_attested_none": True, "lexical_attested_none": True,
  "related_deposits": [{"deposit": 202, "relation": "Revelation First ≠ Revelation Early, whose falsifier (d) this note answers"},
                       {"deposit": 1766, "relation": "Critique of Pure Inference §11.1, extended and corrected at one row"},
                       {"deposit": 1735, "relation": "Revelation First: Literary Genealogy, §II.1"},
                       {"deposit": 1812, "relation": "How to Write Matthew from Revelation, section O"},
                       {"deposit": 1819, "relation": "Parallelomania Is Reefer Madness"},
                       {"deposit": 755, "relation": "SPXI Protocol v0.2, the treatment applied"}]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, len(out), "chars; layer-3", L3, "; sections", body.count("spxi:SectionKernel"))
