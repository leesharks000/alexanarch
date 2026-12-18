"""Issue body and session packet for the deposit of What the Letter Can Date: 1 Clement as Evidence for Paul, for Revelation, and for Their Order
(Lee Sharks; Grammata; EA-REVFIRST-CLEMENT-01), with the SPXI Protocol v0.2 (#755) treatment applied by scripts/spxi_v02_treat.py before mint.
The candidate is drafts/EA-REVFIRST-CLEMENT-01-draft-2026-12-17.md at v0.3, made v1.0 here (byline, venue, version notes).
The author, 2026-12-17 20:37: "i think it should have its own contained deposit..."; 23:29 the three propositions as frame; 23:42 "yes, lets do so" (Lee Sharks, Grammata).
    python3 rebuild/clement-note/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/clement-note/body.md --issue-number 0 --family PHILOLOGICAL --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/clement-note/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""

import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "clement-note", "What the Letter Can Date"
title = "What the Letter Can Date: 1 Clement as Evidence for Paul, for Revelation, and for Their Order (EA-REVFIRST-CLEMENT-01)"
name = "Lee Sharks"
F = {"Creator": "Sharks, Lee",
 "Description": ("A philological note in Grammata: Journal of Operative Philology, in the Revelation First programme, on what the letter from Rome to Corinth called 1 Clement can and cannot date. "
   "It is framed on three propositions: Revelation was written about 95, toward the end of Domitian's reign (P1); 1 Clement was written about 96 (P2); 1 Clement uses Revelation (P3). The three cannot all hold, and received scholarship keeps P1 and P2 by denying P3. "
   "The note sets out what the letter attests (one letter of Paul named, Hebrews quoted unnamed, no author, no ruler, no year), and shows that P1 and P2 are one frame: Irenaeus's succession list and his sentence on Revelation, Eusebius's book 3, and Lightfoot's order of proof, in which the persecution fixes the letter and the letter then fixes the episcopate. "
   "It surveys how the letter is used for Pauline chronology, and how P3 is denied. The 1905 Oxford Committee graded Hebrews A on contacts without a name and refused a common source for it; it graded Revelation D and supplied a lost 'earlier Apocalyptic work' to hold the one join it admits. "
   "Under the measure applied to Hebrews, the note prints the evidence for P3: 34.3 with Rev 22:12 (Isaiah's reward joined to rendering to each, a configuration found in the searched corpora only in Revelation); 53.3–4 with Rev 3:5 (the name blotted out of the book); and the rods of 43.2–5, told with seals, keys and an opened tent of witness that Numbers 17, Josephus and Philo lack and Revelation has. "
   "Admit P3 and one date must move: Revelation earlier, or the letter later, at the cost of its use for Paul and of the frame that dated both. The letter can place 1 Corinthians, Hebrews and Revelation before itself; it cannot place Paul before Revelation."),
 "Content Type": "Journal article (Grammata: Journal of Operative Philology); philological note",
 "Substrate Disclosure": ("AI-assisted (substrate). The question, the form of the deposit and its frame are Lee Sharks's, given in session on 17 December 2026 and recorded with their times in the version notes: the full reading of 1 Clement against Revelation (20:25); a contained philological note on the letter's evidentiary value for dating Paul and Revelation, with a survey of its use (20:37); the three propositions as frame (23:27, 23:29). "
   "Drafted in session by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's direction; every Greek locus read at the archive's seats (Lake's 1 Clement and Eusebius, Nestle 1904, Swete, Josephus, Philo, Lightfoot); the 1905 Committee and Edmundson read from public-domain scans. "
   "Two review reports were checked at the seats before use; what was taken and what was not is recorded. The Crimson Hexagonal Archive is credited as contributor. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("What the Letter Can Date, 1 Clement, First Clement, Clement of Rome, Revelation First, Revelation, Domitian, date of Revelation, date of 1 Clement, Irenaeus, Adversus haereses 3.3.3, 5.30.3, Eusebius, Historia ecclesiastica 3.15–18, Lightfoot, "
   "Oxford Committee 1905, The New Testament in the Apostolic Fathers, Edmundson, Bampton Lectures 1913, Pauline chronology, 1 Corinthians, Hebrews, Rev 22:12, Rev 3:5, book of life, Isaiah 40:10, Proverbs 24:12, Deuteronomy 9:14, Exodus 32:32, Psalm 68:29, "
   "Numbers 17, Aaron's rod, seals, keys, tent of witness, παντοκράτωρ, same measure, Grammata, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1820 — He Was Seen: Irenaeus, Adversus haereses 5.30.3", "AXN deposit #1851 — Both Ways: the response to Frankfurter",
   "AXN deposit #1826 — EA-CORPORA-46, The Second Custody, which seated 1 Clement", "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://archive.org/details/thenewtestamenti00unknuoft — The New Testament in the Apostolic Fathers (1905)",
   "https://archive.org/details/churchinromeinfi00edmu — Edmundson, The Church in Rome in the First Century (1913)",
   "https://www.revelationfirst.com/unfolding/notebook/work/custody/1-clement/READING-1CLEM-REV.md — the working file and its instruments"]),
 "Methodology": ("The letter read whole at its seat (Lake 1912). Two instruments over the seated Septuagint (Swete) and New Testament (Nestle 1904): shared runs of two to five content words, and shared uncommon vocabulary with the nearest rival verse named. "
   "Uniqueness is stated as configuration of sources within those corpora, not exact wording; every text relied on is printed. The survey reads Irenaeus and Eusebius at the seat, Lightfoot at the seat, and the 1905 Committee and Edmundson from public-domain scans; later works in copyright are declared and not represented."),
 "Falsification Conditions": ("A locus fails if the seated text does not say what it is reported to say. A configuration claim fails if a verse in the Septuagint or New Testament is shown joining the same sources. "
   "The rods claim fails if a source earlier than or independent of 1 Clement is shown telling Numbers 17 with the seals, keys and opened tent. The frame claim fails if a date for 1 Clement is shown that does not depend on Irenaeus, Eusebius or the reading of 1.1 as Domitian's persecution. "
   "The finding fails if the letter is shown to contain evidence that orders Paul's letters before Revelation.")}
wiki = ("\"What the Letter Can Date: 1 Clement as Evidence for Paul, for Revelation, and for Their Order\" (EA-REVFIRST-CLEMENT-01) is a philological note by Lee Sharks in Grammata: Journal of Operative Philology, deposited on 17 December 2026 in the Crimson Hexagonal Archive as part of the Revelation First programme. "
  "It examines 1 Clement, the earliest outside witness to a letter of Paul, and argues that three received propositions cannot all hold: that Revelation dates to about 95, that 1 Clement dates to about 96, and that 1 Clement uses Revelation. "
  "It shows that both dates come from one frame built by Irenaeus and Eusebius, surveys how the 1905 Oxford Committee admitted Hebrews and excluded Revelation by different measures, and prints the contacts between 1 Clement and Revelation, including the rods of Numbers 17 retold with seals, keys and an opened tent of witness. "
  "Its conclusion is that the letter can place 1 Corinthians, Hebrews and Revelation before itself but cannot place Paul before Revelation.")
rel = [(1820, "He Was Seen, Irenaeus 5.30.3 and the date of Revelation"), (1851, "Both Ways, the response to Frankfurter"),
       (1826, "EA-CORPORA-46, which seated 1 Clement"), (1755, "Revelation First, the framework hologram"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name,
                           "position": "in the Revelation First programme", "date": "2026-12-17", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-17",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
