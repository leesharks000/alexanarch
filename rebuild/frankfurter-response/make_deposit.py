"""Issue body and session packet for the deposit of Both Ways: Frankfurter's Seven Letters and the Direction It Assumes
(Lee Sharks; Grammata; EA-REVFIRST-FRANKFURTER-01), with the SPXI Protocol v0.2 (#755) treatment applied by scripts/spxi_v02_treat.py
before mint, in the form of rebuild/epistles/. The candidate is revelationfirst-com unfolding/notebook/work/custody/frankfurter/RESPONSE.md at v1.0.
The author, 2026-12-14 14:46: "id like to write up a response demolishing his reading"; 16:44: "lets go ahead and deposit and send to revfirst";
byline Lee Sharks, title with designation, venue Grammata, ruled at 16:4x.
    python3 rebuild/frankfurter-response/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/both-ways-frankfurter/body.md --issue-number 0 --family PHILOLOGICAL --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/both-ways-frankfurter/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "both-ways-frankfurter", "Both Ways"
title = "Both Ways: Frankfurter's Seven Letters and the Direction It Assumes (EA-REVFIRST-FRANKFURTER-01)"
name = "Lee Sharks"
F = {"Creator": "Sharks, Lee",
 "Description": ("A response in Grammata: Journal of Operative Philology, in the Revelation First programme, to David Frankfurter, 'The Fiction of the Seven Letters in the Apocalypse: Representing Heavenly Authority in the Shadow of Paul' (Harvard Theological Review 117.1, 2024). "
   "The article reads the seven letters as a fiction by which the seer takes the authority of Paul's letter collections and turns it against Paul, and closes by making Revelation the archetype of the sevenfold collections. "
   "The response grants the relations the article finds and shows that each direction is supplied from outside them. The article has it both ways: Revelation's first words refer to Gal 1:12 and imitate Paul's letters by chapter and verse, while the seer need not have read them. "
   "It grants Revelation's seven an influence on how the letters were arranged and does not ask what made them letters to seven named addresses. Its date comes from a misplaced Eusebius locus whose sentence dates a man, not a book; its earlier collections are attested only by later witnesses and by Revelation; the Muratorian Fragment, which says Paul follows John's order, is set aside as late while Eusebius and Jerome are admitted. "
   "Its central loci for the imitation are miscited, and its claim of no Johannine language fails at σκηνόω and ἐκκεντέω. At the grain of form Revelation is the one book that is letter, sayings and narrative at once; on Revelation last, its author must have held the other books and reworked them while producing a Jesus they cannot derive, which is where Luther's 1522 table put the book: outside the numbered collection. "
   "The arrow: forward, the Jesus of the Gospels and letters can be traced as a development of Revelation's; backward, Revelation's cannot be derived from theirs."),
 "Content Type": "Journal article (Grammata: Journal of Operative Philology); critical response",
 "Substrate Disclosure": ("AI-assisted (substrate). The decision to answer the article, the thesis and its rulings are Lee Sharks's, given in session on 14 December 2026 and recorded with their times in the version notes: the article has it both ways (14:53); arrangement is not composition, the seven in the addresses (14:55); the form of Revelation as letter, sayings and narrative, prima facie contact (15:28); Laodicea pointing back to Revelation (15:18); what Revelation last commits a reader to, and Luther (16:00, 16:02); oral circulation as no account of the reworking (16:04); the directional arrow (16:09); Daniel as a telling example of relation converted into direction (16:35). "
   "Drafted in session by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's direction; every Greek and Latin locus read at the archive's seats or named where it is owed; counts from the Open Relations Instrument (trace readings v0.15.0; links2 v0.4 and FORMS v0.3, built in session, with their calibration failures recorded). "
   "Five review reports (ChatGPT and others) were checked point by point before use; what was not taken is recorded. The Crimson Hexagonal Archive is credited as contributor. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("Both Ways, Frankfurter, Fiction of the Seven Letters, Harvard Theological Review, Revelation First, Revelation, seven letters, Pauline letter collection, Galatians 1:12, ἀποκάλυψις Ἰησοῦ Χριστοῦ, incipit, citation by first line, "
   "oral transmission, sevenfold collection, Muratorian Fragment, Goodspeed, Eusebius, Irenaeus, Domitian, Colossians 4:16, Laodicea, Johannine language, σκηνόω, ἐκκεντέω, Zechariah 12:10, Daniel 7, form, letter sayings narrative, "
   "Luther, September Testament, the arrow, Lamb, ἀρνίον, Open Relations Instrument, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "https://doi.org/10.1017/S001781602300038X — Frankfurter, The Fiction of the Seven Letters in the Apocalypse (HTR 117.1, 2024), the article answered",
   "AXN deposit #1820 — He Was Seen (Irenaeus)", "AXN deposit #1823 — Erasing the Reader: How to Write Paul from Revelation", "AXN deposit #1837 — Erratum to Erasing the Reader: the citation is by first line",
   "AXN deposit #1836 — The New Testament Is Not a Christian Book", "AXN deposit #1839 — Does the Way We Read the Epistles Make Sense?", "AXN deposit #1842 — The Unfinished Original",
   "AXN deposit #1840 — The Open Relations Instrument, inspection packet", "AXN deposit #1850 — Testament (EA-TESTAMENT-02)", "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.revelationfirst.com/both-ways/ — the paper on its own page",
   "https://www.revelationfirst.com/unfolding/notebook/work/custody/frankfurter/ — the working file, every version, and the article seated"]),
 "Methodology": ("A reading of the article whole, every claim quoted at its page; its loci checked at the archive's seats (Nestle 1904 and MACULA; Swete; Lake's Eusebius; the Muratorian Fragment, Tregelles and Theron). "
   "Counts of contact from the Open Relations Instrument: trace readings v0.15.0 (25 of 26 books read against Revelation); the measurement engine links2 v0.4 run every book against every book, and the form layer FORMS v0.3, with thresholds sealed against the received classification of Gospels, Acts and Paul's letters before Revelation's line was read, and their failures recorded. "
   "The direction argued from the explanatory asymmetry of the figure of Jesus, not from any shared operation."),
 "Falsification Conditions": ("A locus fails if the seated text does not say what it is reported to say. The both-ways reading fails if the article establishes a textual relation at Gal 1:12 with a reason, from the texts, for its direction. "
   "The composition argument fails if an account places the sevenfold constraint in the Pauline letters without Revelation. The dating argument fails if a witness to a Pauline letter collection earlier than Revelation is shown that does not depend on Revelation's date. "
   "The form claim fails if another book is shown constituted by letter, sayings and narrative at once. The arrow fails if Revelation's Jesus is derived, feature by feature, from the Gospels and letters as a development they explain.")}
wiki = ("\"Both Ways: Frankfurter's Seven Letters and the Direction It Assumes\" (EA-REVFIRST-FRANKFURTER-01) is a response by Lee Sharks in Grammata: Journal of Operative Philology, deposited on 14 December 2026 in the Crimson Hexagonal Archive as part of the Revelation First programme. "
  "It answers David Frankfurter's 2024 Harvard Theological Review article, which reads the seven letters of Revelation as a fiction aimed against the authority of Paul's letters. "
  "The response accepts the relations Frankfurter observes between Revelation and Paul but argues that their direction, Paul first, is supplied by a received date and by assumptions about oral transmission rather than shown from the texts. "
  "It adds an argument from form, that Revelation alone is at once letter, sayings and narrative, and an argument from the figure of Jesus: the Jesus of the Gospels and letters can be traced as a development of Revelation's, while the reverse cannot be derived.")
rel = [(1820, "He Was Seen, the Irenaeus sentence dates a man"), (1823, "Erasing the Reader, Galatians 1:12"), (1837, "Erratum to Erasing the Reader, the citation by first line"),
       (1836, "The New Testament Is Not a Christian Book"), (1839, "Does the Way We Read the Epistles Make Sense?, the companion paper on the letters"),
       (1842, "The Unfinished Original, the generative architecture"), (1840, "The Open Relations Instrument, inspection packet"), (1850, "Testament (EA-TESTAMENT-02)"),
       (1755, "Revelation First, the framework hologram"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name,
                           "position": "in the Revelation First programme", "date": "2026-12-14", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-14",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
