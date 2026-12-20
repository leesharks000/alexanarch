"""Issue body and session packet for the deposit of We Had Not Yet Known (EA-REVFIRST-POLYCARP-01), with SPXI Protocol v0.2 treatment
applied to the body by scripts/spxi_v02_treat.py before mint. The author's word, 20 December 2026: 15:48 "sounds like its time to address
polycarp"; 16:14 "he also describes the teaching face to face by analogy with a contemporary reading practice. paul taught people face to face
then, and he can teach you face to face now, just go read his letter"; 16:20 "lets do a philological note treating polycarp itself before
working it into the ledger"; 17:01 "lets address, deposit, and seat at revfirst", with an outside review of v0.1 pasted.
    python3 rebuild/polycarp-note/make_deposit.py <number> <hex>"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
REQ = ROOT / "data/internal-deposit-requests/ea-revfirst-polycarp-01"; REQ.mkdir(parents=True, exist_ok=True)
draft = (H / "WE-HAD-NOT-YET-KNOWN-draft.md").read_text(encoding="utf-8")
title = "We Had Not Yet Known: A Philological Note on Polycarp, Philippians 11.3, and Why It Does Not Order Revelation after Paul"
assert draft.startswith("# We Had Not Yet Known: A Philological Note on Polycarp, *Philippians* 11.3, and Why It Does Not Order Revelation after Paul (EA-REVFIRST-POLYCARP-01)\n")
body = draft.split("\n", 1)[1].strip("\n") + "\n"
assert "not deposited" not in body and "working draft v0" not in body
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": "We Had Not Yet Known", "title": title + " (EA-REVFIRST-POLYCARP-01)",
                          "title_line": title + " (EA-REVFIRST-POLYCARP-01)", "name": "Lee Sharks",
                          "position": "writing in Grammata: Journal of Operative Philology", "date": "2026-12-20", "registry": reg})
F = {
"Protocol Version": "alexanarch-deposit-protocol/v1",
"Title": title + " (EA-REVFIRST-POLYCARP-01)",
"Creator": "Sharks, Lee", "ORCID": "0009-0000-1599-0703", "Date": "2026-12-20",
"Description": (
  "A philological note in Grammata: Journal of Operative Philology, in the Revelation First programme, on Polycarp, Philippians 11.3, the one sentence left "
  "that seems to order the Pauline corpus before Revelation on its own once the late date has been reduced to Irenaeus and Paul's dates to Acts: Paul boasts of "
  "the Philippians 'in all the churches, which alone then knew the Lord; but we had not yet known him.' The received reading is stated first and at its strongest, "
  "with 'we' as the church of Smyrna. The note finds that Polycarp's only other 'then' of Paul (3.2, in Greek) is a time reached by reading the letters, set out in "
  "Paul's own figure of presence and absence (κατὰ πρόσωπον … ἀπών, 2 Corinthians 10:1, 10:11) with a reading verb, ἐγκύπτω; that the sentence's map is drawn in "
  "the letters' terms (Philippians 4:15, transformed from giving to knowing; 2 Corinthians 3:2; Ignatius, Ephesians 12.2), and Smyrna is named in the New Testament only "
  "in Revelation; and that Lightfoot grounds the clause in a silence. The step from the sentence to the date of Revelation needs a further premise, that Revelation's "
  "address presupposes a community already standing at Smyrna, which the letter to Smyrna does not supply; its affliction, poverty and riches (2:9) is shared with "
  "Paul's boast of the Macedonian churches (2 Corinthians 8:2). Read at full strength, the sentence is consistent with Revelation First. The ledger row is reclassified as "
  "conditional chronological evidence, not an independent chronological anchor. The central result holds even if Polycarp transmits his church's memory."),
"Content Type": "Journal article (Grammata: Journal of Operative Philology); philological note",
"License": "CC-BY-4.0",
"Substrate Disclosure": (
  "AI-assisted (substrate). The decision to treat Polycarp, the reading of Philippians 3.2 as an analogy between Paul's teaching face to face then and the reading "
  "of his letters now, the account of Revelation's Smyrna as a station of the work (18 December), and the decision to write a standalone note before working it "
  "into the ledger are Lee Sharks's, given in session on 20 December 2026 and recorded with their times. The prose was drafted in session by Claude (TACHYON; "
  "Claude Opus 5.5, Anthropic) at the author's word; every Greek and Latin quotation was checked against the seats by script. An outside review of the working "
  "draft (v0.1) was pasted by the author, checked against the seats and incorporated where it held, with the corrections kept in the text (0.5). The Crimson "
  "Hexagonal Archive is credited because the note is built from its seats and protocols. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
"Keywords": ("Polycarp, Epistle to the Philippians, Philippians 11.3, Philippians 3.2, Smyrna, Revelation 2:8–11, nos autem nondum cognoveramus, solae tunc, "
  "κατὰ πρόσωπον, ἀπών, ἐγκύπτω, 2 Corinthians 10:1, 2 Corinthians 10:11, 2 Corinthians 8:2, Philippians 4:15, 2 Corinthians 3:2, 2 Thessalonians 1:4, "
  "Ignatius Ephesians 12.2, Lightfoot, Funk, Zahn, retroversion, Charles, Pauline priority, date of Revelation, Revelation First, Pauline Priority Ledger, "
  "reporting standard, Grammata, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
"Related Identifiers": "\n".join([
  "AXN deposit #1859 — The Pauline Priority Ledger, row C6a, which this note treats, and rows C9 and R21",
  "AXN deposit #1820 — He Was Seen, the note on Irenaeus whose form this note follows",
  "AXN deposit #1758 — In the Midst of the Seven, on the seven stations and the Haran Gawaita",
  "AXN deposit #1839 — Does the Way We Read the Epistles Make Sense?, on πτωχεία",
  "AXN deposit #1851 — Both Ways",
  "AXN deposit #755 — SPXI Protocol v0.2, the treatment applied",
  "https://www.revelationfirst.com/unfolding/polycarp/ — the note on the programme's site",
  "https://github.com/leesharks000/alexanarch/tree/main/rebuild/polycarp-note — the working draft and the quotation check"]),
"Version": "v1.0",
"Methodology": (
  "The sentence is read in the Latin of the seated text with the variants and the retroversions of Funk (1901) and Lightfoot (1889), and its received reading "
  "stated at its strongest. Polycarp's other use of Paul's 'then' (3.2) is read in the surviving Greek and set beside Paul's own uses of κατὰ πρόσωπον and ἀπών "
  "in the seated Nestle 1904. The terms of the sentence's map are traced to the Pauline letters and to Ignatius. The step from the sentence to Revelation's date "
  "is set out link by link, and the ledger's test of every particular of Revelation 2:8–11 is carried over. Every Greek and Latin quotation was checked against "
  "the seats by script (rebuild/polycarp-note/check_quotes.py)."),
"Falsification Conditions": (
  "A witness independent of Paul's letters that dates the founding of Smyrna's church after a dated Pauline letter; a particular in Revelation 2:8–11 that only a "
  "community already standing at Smyrna could supply, with no source in the book, its paired letters, the Pauline corpus or scripture; or a statement of Polycarp's, "
  "or of his church's, giving its own memory of its founding.")
}
out = "\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + (
  "\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
(REQ / "body.md").write_text(out, encoding="utf-8")
wiki = ("\"We Had Not Yet Known\" (EA-REVFIRST-POLYCARP-01) is a philological note by Lee Sharks, deposited on 20 December 2026 in the Crimson Hexagonal Archive "
  "and published in Grammata: Journal of Operative Philology. It concerns a sentence in Polycarp of Smyrna's letter to the Philippians, 11.3, which survives only "
  "in Latin: Paul boasted of the Philippians in all the churches, 'which alone then knew the Lord; but we had not yet known him.' Because Revelation writes to a "
  "church at Smyrna, the sentence is often taken to show that Revelation was written after Paul's letters. The note accepts the strongest reading, that 'we' means "
  "the church of Smyrna, and argues that the inference needs a further premise: that Revelation's address presupposes a church already existing there. It finds "
  "that Polycarp elsewhere in the same letter describes Paul's time as something reached by reading his letters, using Paul's own language of being present face to "
  "face and absent by letter, and that the terms of the sentence come from the Pauline letters. It concludes that the sentence is conditional evidence rather than "
  "an independent anchor for the order of the books, and proposes a standard for citing it.")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session",
  "concepts_attested_none": True, "lexical_attested_none": True,
  "related_deposits": [{"deposit": 1859, "relation": "The Pauline Priority Ledger, row C6a treated; rows C9 and R21"},
                       {"deposit": 1820, "relation": "He Was Seen, the companion note on Irenaeus"},
                       {"deposit": 1758, "relation": "In the Midst of the Seven, the seven stations and the Haran Gawaita"},
                       {"deposit": 1839, "relation": "Does the Way We Read the Epistles Make Sense?, πτωχεία"},
                       {"deposit": 1851, "relation": "Both Ways"},
                       {"deposit": 755, "relation": "SPXI Protocol v0.2, the treatment applied"}]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, len(out), "chars; layer-3", L3, "; sections", body.count("spxi:SectionKernel"))
