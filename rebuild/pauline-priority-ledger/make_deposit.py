"""Issue body and session packet for the deposit of The Pauline Priority Ledger (EA-REVFIRST-PRIORITY-01), by Talos Morrow, with the working
notebook attached and the SPXI Protocol v0.2 (#755) treatment applied before mint, in the form of the #1843 and #1858 scripts.
The author, 2026-12-18 20:43: "talos morrow. both alexanarch and uts own page on revfirst, linked into the relations instrument where relevant,
and built into the revfirst huggifn face, which is way behind". Candidate: candidate-v1.0.md (make_candidate.py, from the working file v0.14).
    python3 rebuild/pauline-priority-ledger/make_deposit.py 1859 0E4A
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/ea-revfirst-priority-01/body.md --issue-number 0 --family PHILOLOGICAL --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number 1859 --packet data/internal-deposit-requests/ea-revfirst-priority-01/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number 1859 --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
SP = load("spxi", ROOT / "scripts/spxi_v02_treat.py")
sys.path.insert(0, str(ROOT / "scripts")); MINT = load("mint_deposit", ROOT / "scripts/mint_deposit.py")
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug = "ea-revfirst-priority-01"
ATT = "https://alexanarch.org/data/attachments/ea-revfirst-priority-01/pauline-priority-ledger-notebook.zip"
WORK = "https://www.revelationfirst.com/unfolding/notebook/work/priority/PAULINE-PRIORITY-LEDGER.md"
PAGE = "https://www.revelationfirst.com/the-pauline-priority-ledger/"
title = "The Pauline Priority Ledger: An Accounting of Every Item Cited for Paul's Letters before Revelation (EA-REVFIRST-PRIORITY-01)"
t0 = title.rsplit(" (", 1)[0]
FV = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": "Morrow, Talos", "ORCID": "0009-0000-1599-0703", "Date": "2026-12-18",
 "Description": ("A ledger in the Revelation First programme, by Talos Morrow: a total accounting of every item cited as evidence that Paul's letters were written before Revelation, from the second-century witnesses to 18 December 2026. "
   "Each of 55 items is a row (groups A–G: Paul's external chronology, Revelation's external date, the internal evidence read as late, literary relations read from Paul to Revelation, reception, material and order, the frame), with its witness and seat, its object, the conventional reading stated first and in full, what the witness says on its own, the steps outside it, the programme's treatment, the same measure applied to Revelation, and a status. Every row was read at its seat; none is left open. "
   "The accounting finds the received order resting on two anchors read through narratives, Acts for Paul and Irenaeus for Revelation, and one conditional relative witness, Polycarp, Philippians 11.3. The year 49 for the Claudian expulsion is Orosius', given as Josephus' and set aside by Orosius himself. Paul's death under Nero is first joined to Paul by Tertullian ('tunc'). The Domitianic exile's named condemner first stands in Victorinus, after Origen's unnamed king 'as tradition teaches'. "
   "Paul's first person, granted as autobiography, dates the letters to the founders' generation and orders nothing against Revelation; the order is decided at Galatians 1:12. "
   "A group R sets out the programme's own arguments for Revelation first, by genre, by the comprehensiveness of mutual touch, and by overall plausibility, each with its comparative argument; R1–R20 are deposited, R21–R25 proposed with tests and falsifiers, and a prediction registered before a reading is recorded as partly falsified. "
   "The ledger does not by itself establish Revelation first. The working notebook (counts, the archive pass of seventeen readers, every quotation check) is attached."),
 "Content Type": "Evidence ledger; a row-by-row accounting of the evidence cited for Pauline priority, each item read at its seat",
 "License": "CC-BY-4.0",
 "Substrate Disclosure": ("AI-assisted (substrate). Written under the heteronym Talos Morrow (legal author Lee Sharks). The question, the scope (\"a total accounting of every item cited as evidence for pauline priority, from then till now\", 14:49), the group R and its terms (16:15, 16:25), the readings he gave in session (on 1 Clement 40–41, 15:34; on Acts after Josephus, 15:50; on Revelation's Smyrna, 16:42) and every instruction to continue are Lee Sharks's, recorded with their times in the text. "
   "Drafted in session by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's direction on 18 December 2026; every quotation checked by script at its seat, and the checks attached. The archive pass of v0.5 used seventeen parallel readers under a written brief, with every quotation verified at its line. "
   "Two pairs of review reports were checked at the text before use; what was taken and what was not is recorded in the version notes. Four witnesses were seated for the ledger (Victorinus, CSEL 49; Origen, PG 13; Orosius, CSEL 5; Cassius Dio, Boissevain II) and one seat repaired (Polycarp's Latin, EA-CORPORA-46/05). The Crimson Hexagonal Archive is credited as contributor. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("The Pauline Priority Ledger, Pauline priority, Revelation First, date of Revelation, Pauline chronology, Acts, Josephus, Gallio, Delphi inscription, Claudian expulsion, Orosius 7.6.15, Suetonius Claudius 25.4, Cassius Dio 60.6.6, "
   "Irenaeus Adversus haereses 5.30.3, Victorinus of Pettau, Origen Commentary on Matthew 16.6, Clement of Alexandria Quis dives 42, Tertullian De praescriptione 36, Scorpiace 15, Eusebius Historia ecclesiastica, 1 Clement, Ignatius, Polycarp Philippians 11.3, Smyrna, "
   "Revelation 1:20, Revelation 2:8–11, Galatians 1:12, Galatians 1:18–19, 4 Ezra, 2 Baruch, Sibylline Oracles 5, Babylon, Domitian, vine edict, dominus et deus, Laodicea, Nicolaitans, synagogue of Satan, 1QHa, same measure, Talos Morrow, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   ATT + " — the working notebook (counts, the archive pass, the quotation checks), attached",
   WORK + " — the living working file", PAGE + " — the ledger's page on revelationfirst.com",
   "AXN deposit #1839 — Does the Way We Read the Epistles Make Sense?", "AXN deposit #1810 — the semantic exposure dossier", "AXN deposit #1735 — Missing Ancestors",
   "AXN deposit #1858 — What the Letter Can Date (1 Clement)", "AXN deposit #1843 — The Unfinished Original: the face from the seat", "AXN deposit #1823 — Erasing the Reader",
   "AXN deposit #1834 — why no lexical instrument identifies direction", "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.alexanarch.org/captures/pauline-priority-untouched-chatgpt-20261218/ — the capture that occasioned the ledger"]),
 "Version": "v1.0",
 "Methodology": ("Each item is a row: one witness, read one way, offered as evidence that Paul's letters preceded Revelation. Every witness is read at its seat in the archive (corpus, file, line), and every quotation is checked by script against the seat; the checks are attached. "
   "Mentions across all deposit texts were counted by script and read at each hit; a mention is not a treatment. An archive pass of seventeen readers read thirty-two Revelation First deposits whole against the rows, with every quoted line verified. "
   "The same measure is applied to Revelation wherever a row's argument comes out differently under its own rule. Statuses are recounted by script from the rows. Copyrighted modern works are declared and not represented."),
 "Falsification Conditions": ("A row fails if its seat does not say what the row reports. The two-anchor finding (R21) fails if a row is shown whose witness is independent of Acts and Irenaeus and dates a letter or the book absolutely. "
   "C6a's counter-claim stands if Revelation's address is shown to date its composition by a standing community (the bridge). A12 fails if Paul's first person is shown to order the letters before Revelation without the experience reading of Galatians 1:12. "
   "The prediction of R23 is falsified by any witness that, read at its seat, returns all it is cited for.")}
body0 = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
assert body0.startswith("# " + t0 + "\n"), body0[:150]
body = body0.split("\n", 1)[1].strip("\n") + "\n"
def issue(b): return "\n\n".join(f"### {k}\n\n{v}" for k, v in FV.items()) + "\n\n### Body\n\n" + b + TERMS
urls = MINT.extract_attachment_urls(issue(body))
assert urls == [ATT], urls
ATT_BLOCK = "\n".join(MINT.render_attachment_section(MINT.fetch_attachment(u)) for u in urls).rstrip("\n")
(H / "mint-attachment-block.txt").write_text(ATT_BLOCK + "\n", encoding="utf-8")
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": "The Pauline Priority Ledger", "title": title, "title_line": title + "\n\n" + ATT_BLOCK,
                           "name": "Talos Morrow", "name_note": "Talos Morrow is a heteronym of Lee Sharks", "position": "in the Revelation First programme", "date": "2026-12-18", "registry": reg})
iss = issue(body); assert MINT.extract_attachment_urls(iss) == urls
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text(iss, encoding="utf-8")
wiki = ("The Pauline Priority Ledger: An Accounting of Every Item Cited for Paul's Letters before Revelation (EA-REVFIRST-PRIORITY-01) is a 2026 ledger by Talos Morrow, a heteronym of Lee Sharks, in the Revelation First programme, deposited in the Crimson Hexagonal Archive on 18 December 2026. "
  "It sets out, row by row, the 55 items cited as evidence that Paul's letters were written before Revelation, from the second-century witnesses to the present, and reads each at its seat in the archive, with the conventional reading stated first and the same measure applied to Revelation. "
  "It finds that the received order rests on two anchors read through narratives, Acts for Paul's dates and Irenaeus for Revelation's, with one conditional relative witness in Polycarp's letter to the Philippians, and that Paul's own first-person account, taken as autobiography, does not order the letters against Revelation. "
  "A second part sets out the programme's own arguments for Revelation's priority, by genre and by the extent of the books' mutual contact. The ledger states that it does not by itself establish Revelation first.")
rel = [(1839, "Does the Way We Read the Epistles Make Sense?, the local economy and the one decision at both ends"), (1810, "the semantic exposure dossier, the price and the least release"),
       (1735, "Missing Ancestors, consensus without foreclosing force"), (1858, "What the Letter Can Date, 1 Clement"), (1843, "The Unfinished Original: the face from the seat, by Talos Morrow"),
       (1823, "Erasing the Reader, Galatians 1:12"), (1834, "why no lexical instrument identifies direction"), (1755, "Revelation First, the framework hologram"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
SNAP = {"surface": "the Pauline Priority Ledger working file", "date": "2026-12-18", "living": [{"label": "revelationfirst.com, the working file", "url": WORK}, {"label": "revelationfirst.com/the-pauline-priority-ledger", "url": PAGE}]}
(H / "snapshot_of.json").write_text(json.dumps(SNAP, ensure_ascii=False, indent=1), encoding="utf-8")  # set on the registry entry after mint
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"), "attachments", len(urls))
