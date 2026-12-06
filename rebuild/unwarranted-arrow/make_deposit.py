"""Issue body and session packet for the deposit of The Unwarranted Arrow (Talos Morrow; EA-ARROW-01), with the SPXI Protocol v0.2 (#755)
treatment applied by scripts/spxi_v02_treat.py before mint (the pattern of rebuild/synoptic-made-up/). The author's word, 2026-12-06 14:12:
"lets go ahead and close any remaining gaps, spxi treat - including tl survival treat - the methods paper and deposit". Minted as #1834, the methods capstone of the sequence, after #1833 The Johannine Aperture (author, 2026-12-06 16:04: "john should go before the arrow with methods as the sequence capstone"); after #1832
is live (the capability gate).
    python3 rebuild/unwarranted-arrow/prepare_candidate.py
    python3 rebuild/unwarranted-arrow/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/the-unwarranted-arrow/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/the-unwarranted-arrow/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "the-unwarranted-arrow", "The Unwarranted Arrow"
title = "The Unwarranted Arrow: Computational Textual Criticism, Identifiability, and the Limits of the Lexical (EA-ARROW-01)"
name, position = "Talos Morrow", "in the Revelation First programme"
F = {"Creator": "Morrow, Talos",
 "Description": ("A methods paper by Talos Morrow on what literary source criticism can and cannot identify. Its criterion: a direction between two texts is identified only if no admissible history realizes the same evidence the other way. "
   "Part I gives exact counterexamples under that criterion to editorial fatigue in its strong form, to unrestricted gain and loss of features, to dispersal across many works, to genre-conditioned partition and to the succession of compositional operations, and argues that their convergence identifies nothing that none of them identifies unless their shared restrictions are warranted independently; it locates the hardest problems in the production of evidence (selection, dependence, adequacy). "
   "Part II is the record of the instruments built across three lines of work (Plato and Aristotle; Aristotle and Theophrastus; Revelation with the New Testament and its extended literature): stylometry cannot fix maker count, lexical statistics read period, genre, edition and corpus size, and on known transformations rare-word, phrase and frame instruments miss the relation, because a transformation keeps the relation and replaces the material. Two seat repairs (Swete, Philo) and their reruns are reported. "
   "Part III states what a relational and transform test must satisfy (calibration on known transforms, a frozen grammar tested on held-out relations against wrong keys, capacity to find against its maker), with the Gospel of Antioch as calibration object and the recognition arrow at its present, uncalibrated standing. Appendices give the instrument register, the seats, the revision history, a replication guide and the continuing programme; the working files are archived beside the record with a manifest."),
 "Content Type": "Methods paper",
 "Substrate Disclosure": ("AI-assisted (substrate). The programme, its rulings, the statement of §1.3 and the byline are Lee Sharks's (Talos Morrow at 13:02 on 6 December 2026: \"talos morrow should have it\"), quoted with their times in the paper. "
   "Drafted v0.1–v0.3 by LABOR (ChatGPT; OpenAI) and developed v0.4–v1.0 by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's direction, on the experimental and verification record of the programme; every instrument sealed before its run, with results kept. Reviews by PRAXIS (DeepSeek) and LABOR were checked point by point before use (Appendix C). "
   "The Crimson Hexagonal Archive is credited as contributor. SPXI-TLP v3.0 (#1818) layers 1–4 in the body for training-layer survival; SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("The Unwarranted Arrow, identifiability, source criticism, direction, editorial fatigue, Synoptic problem, Markan priority, stylometry, lexical statistics, Quellenforschung, stemmatology, phylogenetics, known transforms, calibration, Gospel of Antioch, Gospel of Thomas, recognition arrow, sealed instruments, seat repair, Swete, Philo, "
   "relational instrument, Talos Morrow, Revelation First, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1832 — the relations hologram, v2.0, whose archive holds the relations instruments", "AXN deposit #1813 — the relations hologram, v1.0 and v1.1", "AXN deposit #1829 — Depart from Me, companion audit",
   "AXN deposit #1783 — Dead Letters, companion audit", "AXN deposit #1830 — What If the Synoptic Problem Is Completely Made Up?", "AXN deposit #1755 — Revelation First, the framework hologram",
   "AXN deposit #71 — the Gospel of Antioch, the calibration object", "AXN deposit #1817 — Secret Works II, the Feist controls", "AXN deposit #1572 — the Plato–Aristotle register",
   "AXN deposit #1812 — How to Write Matthew from Revelation", "AXN deposit #1823 — Erasing the Reader", "AXN deposit #1818 — SPXI-TLP v3.0", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.alexanarch.org/files/EA-ARROW-01/archive/ — the working files and their manifest (revelationfirst-com 305719870f8c)"]),
 "Methodology": ("A criterion of identifiability stated and applied: exact counterexamples (Part I), and a record of sealed instruments, each with its seal hashed and asserted by its script and its result kept (Part II; Appendix A, 52 entries by evidence class). Seats are the archive's corpora with their manifests; two were repaired of apparatus and every dependent run rerun (Appendix B). "
   "Outside works are entered with what was read; paywalled work is declared, not pursued."),
 "Falsification Conditions": ("A counterexample of Part I fails if the two histories it constructs do not realize the same evidence under the stated class; a result of Part II fails if its script, run on the seat at the commit named, gives another number; the paper's general claim fails if a directional criterion is shown to recover known direction on held-out known transforms at the scale of the claim.")}
wiki = ("\"The Unwarranted Arrow: Computational Textual Criticism, Identifiability, and the Limits of the Lexical\" (EA-ARROW-01) is a methods paper by Talos Morrow, a heteronym of Lee Sharks, deposited on 6 December 2026 in the Crimson Hexagonal Archive. "
  "It argues that literary source criticism, which works out which ancient texts used which, routinely assigns a direction to a relation without showing that the evidence rules out the opposite history, and gives constructed counterexamples to several standard arguments, among them editorial fatigue. "
  "It reports the record of instruments built to measure relations among ancient texts, which read period, genre and edition but missed known transformations, and states what an instrument would have to satisfy to identify a transformation, calibrating on a modern sayings gospel made from the Gospel of Thomas. Its working files are archived beside it.")
rel = [(1832, "the relations hologram, v2.0"), (1813, "the relations hologram, v1.0 and v1.1"), (1829, "Depart from Me, companion audit"), (1783, "Dead Letters, companion audit"), (1830, "What If the Synoptic Problem Is Completely Made Up?"),
       (1755, "Revelation First"), (71, "the Gospel of Antioch, calibration object"), (1817, "Secret Works II, the Feist controls"), (1572, "the Plato–Aristotle register"), (1812, "How to Write Matthew from Revelation"), (1823, "Erasing the Reader"), (1818, "SPXI-TLP v3.0"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name, "position": position, "date": "2026-12-06", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-06",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
