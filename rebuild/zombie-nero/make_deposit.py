"""Candidate v1.0, issue body and session packet for the deposit of "If Nero Came Back As a Zombie..." (EA-REVFIRST-NERO-01), by Lee Sharks,
with the working notebook attached and the SPXI Protocol v0.2 (#755) treatment applied before mint, in the form of the #1858 and #1859 scripts.
The author, 2026-12-18 22:47: "lets go ahead an deposit zombie nero"; byline Lee Sharks, venue alexanarch and its own page on revelationfirst.com.
    python3 rebuild/zombie-nero/make_deposit.py 1860 0E4C
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/ea-revfirst-nero-01/body.md --issue-number 0 --family PHILOLOGICAL --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number 1860 --packet data/internal-deposit-requests/ea-revfirst-nero-01/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number 1860 --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
SP = load("spxi", ROOT / "scripts/spxi_v02_treat.py")
sys.path.insert(0, str(ROOT / "scripts")); MINT = load("mint_deposit", ROOT / "scripts/mint_deposit.py")
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
slug = "ea-revfirst-nero-01"
ATT = "https://alexanarch.org/data/attachments/ea-revfirst-nero-01/raised-nero-notebook.zip"
WORK = "https://www.revelationfirst.com/unfolding/notebook/work/nero/THE-RAISED-NERO.md"
PAGE = "https://www.revelationfirst.com/if-nero-came-back-as-a-zombie/"
t0 = "If Nero Came Back As a Zombie...: A Philological Note on Where the Dead Emperor's Return Comes From"
title = t0 + " (EA-REVFIRST-NERO-01)"
# ---- candidate v1.0 from the working file v0.3
s = (H / "working-v0.3.md").read_text(encoding="utf-8")
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
rep("*Working file v0.3, 18 December 2026 (title at Lee's word, 22:31). Not deposited. Byline and venue to be settled at deposit.*",
    "**Designation:** EA-REVFIRST-NERO-01 · v1.0 · 18 December 2026\n\n**Byline:** Lee Sharks\n\n"
    "**Status.** Deposited 18 December 2026 at Lee Sharks's word, 22:47: \"lets go ahead an deposit zombie nero\". Title at his word, 22:31. "
    "The working file continues at revelationfirst.com (unfolding/notebook/work/nero/THE-RAISED-NERO.md); this deposit is its v1.0. "
    "The working notebook, with the quotation check and its three runs, is attached: " + ATT)
rep("Every quotation is checked against its seat in `counts/v01-quotes-check.txt` (v0.1) and `counts/v02-quotes-check.txt` (v0.2).",
    "Every quotation is checked by script against its seat (`counts/check_quotes.py`); the runs for v0.1, v0.2 and v0.3 (`counts/v01-` to `v03-quotes-check.txt`, 58 checks at v0.3, 0 misses) are in the attached notebook.")
rep("## Versions\n", "## Versions\n\n- **v1.0** (18 December 2026, deposited). At Lee Sharks's word, 22:47; byline Lee Sharks; deposited on alexanarch, with its own page on revelationfirst.com. The text is v0.3 with the head, the check line and this note changed; the working notebook is attached.\n")
assert s.startswith("# " + t0 + "\n"), s[:150]
(H / "candidate-v1.0.md").write_text(s, encoding="utf-8")
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
FV = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": "Sharks, Lee", "ORCID": "0009-0000-1599-0703", "Date": "2026-12-18",
 "Description": ("A philological note in the Revelation First programme, by Lee Sharks, on where the idea of Nero returning from the dead comes from. "
   "Two ideas go under the one modern name 'Nero redivivus': a living Nero, hidden in the East and coming back, and a raised Nero, dead and brought back from death. "
   "The living Nero is Roman and attested from 68–69: Suetonius, Nero 57; Tacitus, Histories 1.2 and 2.8; Dio Chrysostom, Oration 21.10; the Sibylline Oracles 4, 5 and 8; Lactantius, On the Deaths of the Persecutors 2.7–8. In every one he is alive. "
   "The raised Nero is attested only as exegesis of Scripture. Its first datable and explicit derivation is Victorinus of Pettau at Revelation 13:3: 'Neronem dicit … ipsum sibi gulam succidisse. hunc ergo deus suscitatum mittere'. "
   "Sulpicius Severus derives a healed and kept Nero from Revelation 13:3 quoted; Augustine's 'nonnulli' reach a risen Nero from 2 Thessalonians 2:7; Commodian has a Nero from the underworld inside a Revelation-shaped eschatology. "
   "The received late date of Revelation (Swete 1906, Bousset 1906, Charles 1900, read at their seats) dates the book by a 'later form' of the legend, Nero raised, which is first found as Revelation read as it or read out of it. "
   "A resurrection inferred from Revelation cannot serve as independent evidence for dating Revelation. The note also sets out the Ascension of Isaiah's contacts with Revelation 13 as Charles records them, and the Sibyl's. Every quotation is checked at its seat; the notebook is attached."),
 "Content Type": "Philological note; the witnesses to Nero's return, living or raised, each read at its seat",
 "License": "CC-BY-4.0",
 "Substrate Disclosure": ("AI-assisted (substrate). The questions and the claim are Lee Sharks's, given in session on 18 December 2026 and recorded with their times in the text: whether the Nero legend has external sources or is circular (21:28, 21:31); whether Revelation is itself the source (21:54); the note and its claim (21:58); "
   "whether the Sibyl's and the Ascension's Neros come from Revelation (22:39); the title (22:31) and the deposit (22:47). "
   "Drafted in session by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's direction; every quotation checked by script at its seat, with the runs attached. A review report was checked at the text before use and its two points taken (v0.2). "
   "Four witnesses were seated for the note (Sulpicius Severus, CSEL 1; Commodian, CSEL 15; Augustine, De civitate Dei, Dombart 1892; Dio Chrysostom, von Arnim 1896), seated, not deposited. Modern works behind paywalls are named and not read. The Crimson Hexagonal Archive is credited as contributor. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("If Nero Came Back As a Zombie, Nero redivivus, Nero redux, raised Nero, living Nero, date of Revelation, Revelation 13:3, Revelation 17:8, Revelation 17:11, Revelation 5:6, Victorinus of Pettau, In Apocalypsin, Sulpicius Severus Chronica 2.29, Commodian Instructiones 1.41, Carmen apologeticum, "
   "Augustine De civitate Dei 20.19, 2 Thessalonians 2:7, Lactantius De mortibus persecutorum 2.8, Suetonius Nero 57, Tacitus Histories 2.8, Dio Chrysostom Oration 21, Sibylline Oracles, Ascension of Isaiah 4.2, Beliar, Irenaeus Adversus haereses 5.30.3, 666, "
   "Swete, Bousset, Charles, Revelation First, Pauline Priority Ledger, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   ATT + " — the working notebook (the note at v0.3, the quotation check and its runs), attached",
   WORK + " — the living working file", PAGE + " — the note's page on revelationfirst.com",
   "AXN deposit #1859 — The Pauline Priority Ledger, row C2", "AXN deposit #1735 — Missing Ancestors", "AXN deposit #1755 — Revelation First, the framework hologram",
   "AXN deposit #755 — SPXI Protocol v0.2"]),
 "Version": "v1.0",
 "Methodology": ("Each witness to Nero's return is read at its seat in the archive (corpus, file, line), and classed by the form it gives (living, raised, healed and kept), the text it starts from, and whether it shows its derivation. "
   "The received reading is stated first and in full from the seated commentaries. Every quotation is checked by script against the seat; the runs are attached. Modern works behind paywalls are named and not represented."),
 "Falsification Conditions": ("The claim fails on a witness to Nero dead and raised that is independent of Revelation and earlier than Victorinus. An earlier reading of 2 Thessalonians 2:7 as a raised Nero would bear on it. "
   "If Commodian is shown to be earlier than Victorinus, the first witness to the form is Commodian, inside a Revelation-shaped eschatology, and Victorinus remains the first explicit derivation. Each reading fails if its seat does not say what the note reports.")}
body = s.split("\n", 1)[1].strip("\n") + "\n"
def issue(b): return "\n\n".join(f"### {k}\n\n{v}" for k, v in FV.items()) + "\n\n### Body\n\n" + b + TERMS
urls = MINT.extract_attachment_urls(issue(body)); assert urls == [ATT], urls
ATT_BLOCK = "\n".join(MINT.render_attachment_section(MINT.fetch_attachment(u)) for u in urls).rstrip("\n")
(H / "mint-attachment-block.txt").write_text(ATT_BLOCK + "\n", encoding="utf-8")
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": "If Nero Came Back As a Zombie...", "title": title, "title_line": title + "\n\n" + ATT_BLOCK,
                           "name": "Lee Sharks", "position": "in the Revelation First programme", "date": "2026-12-18", "registry": reg})
iss = issue(body); assert MINT.extract_attachment_urls(iss) == urls
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text(iss, encoding="utf-8")
wiki = ("If Nero Came Back As a Zombie...: A Philological Note on Where the Dead Emperor's Return Comes From (EA-REVFIRST-NERO-01) is a 2026 note by Lee Sharks in the Revelation First programme, deposited in the Crimson Hexagonal Archive on 18 December 2026. "
  "It separates two ideas held together under the modern name 'Nero redivivus': a living Nero expected back from the East, which Roman and Sibylline sources attest from 68–69, and a Nero raised from the dead. "
  "Reading each witness at its seat, it finds the raised Nero attested only as exegesis of Scripture, first and explicitly in Victorinus of Pettau's comment on Revelation 13:3, and argues that the late date of Revelation, which dates the book by that later form of the legend, uses a reading of Revelation as evidence for its own date.")
rel = [(1859, "The Pauline Priority Ledger, row C2, which this note extends"), (1735, "Missing Ancestors, the bound on the Nero identification"),
       (1755, "Revelation First, the framework hologram"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
SNAP = {"surface": "the raised-Nero note working file", "date": "2026-12-18", "living": [{"label": "revelationfirst.com, the working file", "url": WORK}, {"label": "revelationfirst.com/if-nero-came-back-as-a-zombie", "url": PAGE}]}
(H / "snapshot_of.json").write_text(json.dumps(SNAP, ensure_ascii=False, indent=1), encoding="utf-8")  # set on the registry entry after mint
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"), "attachments", len(urls))
