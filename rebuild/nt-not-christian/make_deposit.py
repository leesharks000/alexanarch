"""Issue body and session packet for the deposit of The New Testament Is Not a Christian Book (Lee Sharks, with Sparrow Wells and
Dr. Orin Trace; EA-REVFIRST-NTNC-01), with the SPXI Protocol v0.2 (#755) treatment applied by scripts/spxi_v02_treat.py before mint.
The author, 2026-12-07 18:12: "lets go ahead and deposit the nt is not."
    python3 rebuild/nt-not-christian/prepare_candidate.py
    python3 rebuild/nt-not-christian/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/the-new-testament-is-not-a-christian-book/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/the-new-testament-is-not-a-christian-book/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "the-new-testament-is-not-a-christian-book", "The New Testament Is Not a Christian Book"
title = "The New Testament Is Not a Christian Book: Fragmenting a Tradition (EA-REVFIRST-NTNC-01)"
name = "Lee Sharks, with Sparrow Wells and Dr. Orin Trace"
F = {"Creator": "Sharks, Lee; Wells, Sparrow; Trace, Orin",
 "Description": ("A history of the books later gathered as the New Testament, arguing that they are Jewish literature: that their messiah is composed by the literary operations of the tradition that made them, and that the tradition was broken apart and taken over in three custodies. "
   "The first is Roman: Josephus taken and commissioned, the Temple's vessels and tax taken, sacred books given at the conqueror's leave. The second is ecclesiastical: office, succession and canon, which can keep every word of a book and take from it the means of being read as a source. The third is disciplinary: a distribution of source powers that lets the Jewish library supply every material except the act of composition. "
   "The work proceeds under a stated working chronology, held by the author as a strong inference from Rome's pattern: Revelation written before the destruction as a book of resistance, Paul receiving it (Galatians 1:12), the Gospels written in captivity after 70. Secret Works II (#1817) is cited as a run where the order is known. "
   "Its sections are carried by three heteronyms: Lee Sharks holds the thesis; Sparrow Wells narrates the making of the books and their takings (Philo's lampstand and the naming of Jesus, Carabas in the Alexandrian gymnasium, Yavneh, the late Roman laws on synagogues); Dr. Orin Trace reads the operations of capture and provenance erasure (the commentators who printed the relation and removed its maker, the death of a mode of existence, the wager of the Gospel, the source-powers audit and Morrison's rich ore). "
   "\"The New Testament is not a Christian book. It became Christian scripture.\""),
 "Content Type": "History; essay in voices",
 "Substrate Disclosure": ("AI-assisted (substrate). The thesis, the working chronology and its ground in Rome's pattern, the assignment of voices (Trace for provenance erasure and schizoanalysis, Wells for embodied narrative), the rulings on each version and the passage of section 13 on the redistribution of authority (from the author's draft Why Revelation First Matters) are Lee Sharks's; Sparrow Wells and Dr. Orin Trace are heteronyms of Lee Sharks. "
   "The constructive studies it rests on are the archive's own deposits, cited by number. Versions to v0.17 were drafted by LABOR (ChatGPT, OpenAI) at the author's direction; v0.18, the voice, prose and argument pass, by TACHYON (Claude Opus 5.5, Anthropic), with repairs from outside reviews by ChatGPT and DeepSeek evaluated before they were applied. "
   "SPXI-TLP v3.0 (#1818) layers 1-4 in the body; SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("The New Testament Is Not a Christian Book, Fragmenting a Tradition, Revelation First, New Testament, Revelation, Jewish literature, custody, provenance erasure, Philo of Alexandria, Logos, Josephus, Slavonic Josephus, Gospel of Thomas, logion 108, In Flaccum, Carabas, Yavneh, Yohanan ben Zakkai, birkat ha-minim, "
   "Eusebius, Cyprian, Muratorian Fragment, Theodosian Code, Novella Theodosii 3, synagogue law, particularism, Toni Morrison, rich ore, source powers, schizoanalysis, contingent dialectic, Lee Sharks, Sparrow Wells, Dr. Orin Trace, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #1758 — In the Midst of the Seven", "AXN deposit #1823 — Erasing the Reader",
   "AXN deposit #1835 — The Greek Thomas", "AXN deposit #1827 — The Second Custody", "AXN deposit #1759 — The Josephus Thesis",
   "AXN deposit #1765 — The Word That Became Text", "AXN deposit #1757 — The Historical Logos", "AXN deposit #1637 — The Final Time",
   "AXN deposit #1829 — Depart from Me", "AXN deposit #1834 — The Unwarranted Arrow", "AXN deposit #1817 — Secret Works II",
   "AXN deposit #1818 — SPXI-TLP v3.0", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.revelationfirst.com/unfolding/notebook/work/drafts/THE-NEW-TESTAMENT-IS-NOT-A-CHRISTIAN-BOOK-v0.15-APPARATUS.md — the companion research apparatus and revision record"]),
 "Methodology": ("Synthesis of the archive's constructive studies (composition: #1758, #1823, #1812, #1833, #1835), its custody narratives (#1759, #1827) and its disciplinary audits (#1770, #1773, #1783, #1829), read against the ancient documents cited at the locus. "
   "Three registers are kept apart: what is established about a text, what a document attests about its custody, and what the proposed history makes intelligible. The working chronology is stated at the head with the sections written inside it named. Paywalled work is not used."),
 "Falsification Conditions": ("A locus fails if the cited text does not say what it is reported to say. The composition argument fails where the constructive studies it rests on fail at the relation cited. "
   "The chronology fails if Revelation is shown to depend on a Gospel, or Galatians 1:12 is shown unable to name a book. The custody argument fails at a link where the documents show the contrary of the reported act; the legal history fails if CTh 16.8.25 or Nov. Theod. 3 do not distinguish repair from new construction as reported.")}
wiki = ("\"The New Testament Is Not a Christian Book: Fragmenting a Tradition\" (EA-REVFIRST-NTNC-01) is a history by Lee Sharks, carried in the voices of Sparrow Wells and Dr. Orin Trace (heteronyms of Lee Sharks), deposited on 7 December 2026 in the Crimson Hexagonal Archive as part of the Revelation First programme. "
  "It argues that the books later gathered as the New Testament are Jewish literature, that their messiah is composed by that tradition's own literary operations, and that the tradition was broken apart and taken over in three custodies: Roman, ecclesiastical and disciplinary. "
  "It works under a stated chronology, held by the author from Rome's pattern of conquest: Revelation before the destruction of the Temple, Paul receiving it, the Gospels written in captivity after 70. Its closing claim is that the recovery of provenance is a redistribution of authority.")
rel = [(1755, "Revelation First"), (1758, "In the Midst of the Seven, the Philonic composition"), (1823, "Erasing the Reader, Galatians 1:12"),
       (1835, "The Greek Thomas, logion 108"), (1827, "The Second Custody, Sparrow Wells"), (1759, "The Josephus Thesis"),
       (1765, "The Word That Became Text, the Slavonic passages"), (1757, "The Historical Logos"), (1637, "The Final Time, the contingent dialectic"),
       (1829, "Depart from Me, the New Testament audit"), (1834, "The Unwarranted Arrow"), (1817, "Secret Works II, the known-order run"),
       (1818, "SPXI-TLP v3.0"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name,
                           "name_note": "Sparrow Wells and Dr. Orin Trace are heteronyms of Lee Sharks",
                           "position": "in the Revelation First programme", "date": "2026-12-07", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "Date": "2026-12-07",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
