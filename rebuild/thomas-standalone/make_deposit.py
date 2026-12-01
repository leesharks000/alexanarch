"""Issue body and session packet for the deposit of Be Passersby (EA-REVFIRST-THOMAS-01), with SPXI Protocol v0.2 treatment applied to
the body by scripts/spxi_v02_treat.py before mint. The author's word: 2026-12-01 09:49 "lets run more, in preparation for a standalone
Thomas"; 11:44 "lets build out the standalone. same method"; 12:02 "what about be passersby as a title?"; 12:07 "lets address, close any
remaining gaps, spxi treat, and deposit..this one will also need to go to revfirst, and maybe an unfolding there". The number and hex
are those the mint will assign (checked again after mint).
    python3 rebuild/thomas-standalone/make_deposit.py <number> <hex>"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
REQ = ROOT / "data/internal-deposit-requests/be-passersby-thomas"; REQ.mkdir(parents=True, exist_ok=True)
draft = (H / "BE-PASSERSBY-v1.0.md").read_text(encoding="utf-8")
title = "Be Passersby: Revelation in Philo's Room — The Gospel of Thomas from Extant Sources"
assert draft.startswith("# " + title + "\n")
body = draft.split("\n", 1)[1].strip("\n") + "\n"
assert "not deposited" not in body.lower() and "draft v0" not in body
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": "Be Passersby", "title": title + " (EA-REVFIRST-THOMAS-01)", "title_line": title + " (EA-REVFIRST-THOMAS-01)",
                          "name": "Lee Sharks", "position": "writing in Grammata: Journal of Operative Philology", "date": "2026-12-01", "registry": reg})
W = "https://www.revelationfirst.com/unfolding/notebook/work/thomas/"
F = {
"Protocol Version": "alexanarch-deposit-protocol/v1",
"Title": title + " (EA-REVFIRST-THOMAS-01)",
"Creator": "Sharks, Lee", "ORCID": "0009-0000-1599-0703", "Date": "2026-12-01",
"Description": (
  "A paper in Grammata: Journal of Operative Philology, in the Revelation First programme, on how the Gospel of Thomas was made when only texts that can be opened are admitted. "
  "The received accounts (dependence on the Synoptics, an independent sayings tradition, DeConick's rolling corpus with an apocalyptic Kernel) are stated first and in full, with the received dates, the catchword account of order and the default that Revelation had no effect; each assigns the part of Thomas the Synoptics do not reach to something that cannot be read. "
  "Three findings, in order of strength. Philo's room: of thirteen configurations chosen in advance as Thomas's and not Revelation's, Philo carries eleven (twelve by hand) at 37.2 loci per 100,000 words against the Septuagint's 8.8 and Josephus's 10.6. "
  "The account from extant sources: of the 115 units of Thomas, 109 have an extant counterpart under a rule sealed with its whole ledger before the check, 111 by hand, with four sayings left unexplained and no hypothetical layer supposed; no Synoptic order survives in Thomas, and the one weak order is Revelation's. "
  "The bind: Thomas corrects a Revelation-shaped expectation, put as a question, five times, and Revelation's letters rebuke a Thomas-shaped position twice; widened to the Jewish books, every single member has a home, and what survives is configurational (the appearing with the garments and the shame at saying 37, a reversed beatitude of Revelation 16:15; the rest of the dead with the new world at 51). "
  "The lead locus is the rich who reign: 1 Corinthians 4:8, Revelation 3:17–21 and Thomas 81 and 110 at one position, resolved by irony, reassignment and renunciation. "
  "The paper argues that what Thomas does to its sources is the same kind of operation the approved books perform, that the label 'gnostic' was attached by findspot and report before the book was read, and that a text which corrects an apocalypse will look non-apocalyptic. John's doubting Thomas as a reversal of the Gospel named Thomas is set out and held on hold for one test. Failed predictions, defective keys and revised composites are reported as they fell."),
"Content Type": "Journal article (Grammata: Journal of Operative Philology); philological demonstration",
"License": "CC-BY-4.0",
"Substrate Disclosure": (
  "AI-assisted (substrate). The theses that John's doubting Thomas is a reversal transform of Thomas, that Thomas responds to a tradition without miracles or the turning of teaching to flesh, that Thomas puts the received account in a bind, that the standalone rehearse the received dating and practice and the Revelation First programme, that Thomas's teaching is the same kind of operation as the approved books' and its 'gnostic' label was supplied after the fact, and the title, are Lee Sharks's, given in session on 1 December 2026 and recorded with their times. "
  "The prose was drafted in session by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's word. Every count was run by script over seated corpora under a design sealed by hash before each run (seven designs); the whole source ledger of 170 rows was written into its sealed design before any row was checked; failed predictions and defective keys are kept in the text. "
  "Reviews of the working file and of the drafts, pasted by the author, were checked claim by claim and incorporated where they held, with the corrections recorded (THOMAS-WORKING T4, T8, T10). The Crimson Hexagonal Archive is credited because the paper is built from its seats and protocols. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
"Keywords": ("Gospel of Thomas, Be Passersby, Thomas 42, Nag Hammadi Codex II, Oxyrhynchus papyri, Revelation, Philo of Alexandria, Gospel of John, doubting Thomas, John 20, "
  "1 Corinthians 4:8, Laodicea, Sardis, Revelation 16:15, Thomas 37, Thomas 51, Thomas 81, Sirach, Wisdom of Solomon, 4 Ezra, Genesis Apocryphon, Community Rule, Plato Republic, "
  "rolling corpus, DeConick, Gathercole, Goodacre, Patterson, Skinner, Miroshnikov, gnostic label, extant sources, source map, Synoptic problem, catchwords, Revelation First, Grammata, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
"Related Identifiers": "\n".join([
  "AXN deposit #1812 — How to Write Matthew from Revelation, sections O, P, S and T",
  "AXN deposit #1819 — Parallelomania Is Reefer Madness: the scrolls in Revelation and Matthew",
  "AXN deposit #1820 — He Was Seen: Irenaeus, Adversus haereses 5.30.3",
  "AXN deposit #1758 — In the Midst of the Seven: Philo and Revelation",
  "AXN deposit #1735 — Revelation First: Literary Genealogy and the Missing Ancestors of the Epistles",
  "AXN deposit #1746 — I Know You Are, But What Am I? (the Q paper)",
  "AXN deposit #1741 — Secondary Source",
  "AXN deposit #202 — Revelation First ≠ Revelation Early",
  "AXN deposit #755 — SPXI Protocol v0.2, the treatment applied",
  "https://www.revelationfirst.com/unfolding/thomas/ — the paper on the programme's site",
  W + " — the working folder: THOMAS-WORKING.md, the seven sealed designs, the scripts and their outputs"]),
"Version": "v1.0",
"Methodology": (
  "Seats: Coptic SCRIPTORIUM NHC II,2 and the Oxyrhynchus Greek; Nestle 1904; Swete, with the WLC for Ecclesiastes; Cohn–Wendland's Philo; Niese's Josephus; the ETCBC non-biblical scrolls; Burnet's Plato; Charles 1908 and Geffcken 1902 as Greek OCR; Violet 1910. "
  "Seven designs, each sealed by sha256 before its run: John against Thomas (19 pairs, 7 controls); a random baseline of 30 John speeches; Thomas against Revelation (a taxonomy of operators and four direction tests); Thomas against Philo, the scrolls, the Septuagint and the rest (6 Revelation members, 13 Thomasine configurations, 8 corpora); the account from extant sources (a 170-row ledger over 115 units, with the 34 Revelation rows of the Unfolding Map); and the reseal of three John rows. "
  "A row holds when its keys stand in its named places; the Thomas side of the ledger is the saying as numbered in the editions, since the seat is not numbered by saying. Counts are of mapped candidates, not of demonstrated dependencies; no received date is a premise."),
"Falsification Conditions": (
  "A seated Jewish or Greek text before Revelation that joins the appearing with garments and shame (as Revelation 16:15 and Thomas 37), or the rest of the dead with the new world (as Revelation 14:13, 21:1 and Thomas 51); "
  "a corpus of the same period, outside the hypothesized system, that carries Thomas's thirteen configurations at Philo's density or above; "
  "a blind second reader who types the John–Thomas pairs as kept rather than turned; compositional coverage, once measured, that leaves most of the non-Synoptic sayings' configurations unaccounted for; "
  "or a sealed order test in which Thomas follows a Synoptic Gospel's order more closely than Revelation's."),
}
out = "\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + (
  "\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
(REQ / "body.md").write_text(out, encoding="utf-8")
wiki = ("\"Be Passersby: Revelation in Philo's Room — The Gospel of Thomas from Extant Sources\" (EA-REVFIRST-THOMAS-01) is a paper by Lee Sharks, deposited on 1 December 2026 in the Crimson Hexagonal Archive and published in Grammata: Journal of Operative Philology. "
  "It concerns the Gospel of Thomas, the collection of 114 sayings of Jesus found complete in Coptic at Nag Hammadi, and asks how the book was made if only surviving texts are admitted as its sources. "
  "Scholarly accounts of Thomas explain the sayings that the Gospels of Matthew, Mark and Luke do not share by an independent oral tradition or by an earlier, lost version of Thomas; the paper argues that for all but four sayings a surviving text stands at the same place: the Synoptic Gospels, the Book of Revelation, the Gospel of John, the letters of Paul, the Greek Old Testament and wisdom books, and above all the Jewish philosopher Philo of Alexandria, whose ideas of the standing soul, the solitary and the body as a corpse supply much of Thomas's distinctive teaching. "
  "It finds that Thomas repeatedly answers expectations that, in the combinations it answers, appear only in Revelation, and that Revelation's letters rebuke positions that resemble Thomas's sayings. "
  "It holds that Thomas's methods are those of the books later accepted into the New Testament, and that the description of it as 'gnostic' came from where the manuscript was found and from ancient reports of who used it. The paper reports which of its own predictions failed and what remains to be tested.")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session",
  "concepts_attested_none": True, "lexical_attested_none": True,
  "related_deposits": [{"deposit": 1812, "relation": "How to Write Matthew from Revelation, sections O, P, S and T"},
                       {"deposit": 1819, "relation": "Parallelomania Is Reefer Madness"},
                       {"deposit": 1820, "relation": "He Was Seen"},
                       {"deposit": 1758, "relation": "In the Midst of the Seven"},
                       {"deposit": 1735, "relation": "Revelation First: Literary Genealogy"},
                       {"deposit": 1746, "relation": "I Know You Are, But What Am I?"},
                       {"deposit": 202, "relation": "Revelation First ≠ Revelation Early"},
                       {"deposit": 755, "relation": "SPXI Protocol v0.2, the treatment applied"}]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, len(out), "chars; layer-3", L3, "; sections", body.count("spxi:SectionKernel"))
