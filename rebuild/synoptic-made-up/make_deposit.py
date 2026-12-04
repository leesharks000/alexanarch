"""Issue body and session packet for the deposit of What If the Synoptic Problem Is Completely Made Up? A Thought Experiment
(EA-REVFIRST-SYNOPTIC-01), with the SPXI Protocol v0.2 treatment (#755) applied by scripts/spxi_v02_treat.py before mint (the pattern of
rebuild/depart-from-me/). The author's word, 2026-12-04 15:56: "lets build and prepare the deposit package for what if while we wait for
the last one to land. spxi treat. and it should also go to revfirst". Byline and venue as the draft proposed them: Johannes Sigil,
Provenance: Journal of Forensic Semiotics, in the line of #1746. Minted after #1829 is live (the capability gate).
    python3 rebuild/synoptic-made-up/prepare_candidate.py
    python3 rebuild/synoptic-made-up/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/what-if-the-synoptic-problem/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/what-if-the-synoptic-problem/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "what-if-the-synoptic-problem", "What If the Synoptic Problem Is Completely Made Up?"
title = "What If the Synoptic Problem Is Completely Made Up? A Thought Experiment (EA-REVFIRST-SYNOPTIC-01)"
name, position = "Johannes Sigil", "writing in Provenance: Journal of Forensic Semiotics"
F = {"Creator": "Sigil, Johannes",
 "Description": ("A thought experiment in Provenance: Journal of Forensic Semiotics, by Johannes Sigil, in the line of I Know You Are, But What Am I? (#1746) and the companion of Depart from Me (#1829). It removes one premise of the Synoptic problem, that the gospels were separately produced, and asks what is left. "
   "It separates three properties usually run together: textual differentiation (observed), separation of production (inferred) and representation of separation (a property of the composition, which can be made on purpose); and three kinds of unity: compositional (a hypothesis), formal (open to reading) and transmissional (attested). The premise of separate production is not argued as a premise; arguments for separate features (styles, theologies, audiences, dates, uses of scripture) are taken to show separate makers. "
   "It claims that the Synoptic problem, as a problem about separately produced books, is not required by the evidence; that the four can be read as one body of literature without first settling who made them; and that the Septuagint story of separated translators who agree (Philo, Mos. 2.37; Irenaeus, Adv. haer. 3.21.2) supplies one historically grounded reason why agreement among apparently separate witnesses could be composed. Several production histories fit: heteronymy, directed composition across communities, a scribal workshop, coordinated or overlapping production; the paper prefers none. "
   "Irenaeus holds the configuration in one book (one gospel in four forms, four named makers, the test of the separated); criticism kept the four makers, dropped the one gospel and read agreement as copying: the problem is the myth inverted. It names the misplaced unit, the step from a passage's priority to a book's, and specifies a comparative held-out test of five generative models and a constructive run."),
 "Content Type": "Thought experiment; journal article (Provenance: Journal of Forensic Semiotics)",
 "Substrate Disclosure": ("AI-assisted (substrate). The question, the reading of the four as simultaneously produced unfoldings, the Septuagint mytheme as the test the composition reproduces, the claim that the form gives no reason to treat the four as separate productions, the refusal to prefer any one production history, the decisive flip to a body of literature, and the title are Lee Sharks's, given in session on 4 December 2026 and quoted with their times in the paper. "
   "Drafted by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's direction, v0.1–v0.3, with every Greek and Latin quotation read in the archive's seats. Reviews of v0.1 and v0.2 by DeepSeek (PRAXIS) and ChatGPT (LABOR; OpenAI) were checked point by point before use; what was taken and not taken is recorded in the note on sources and reviews. "
   "The Crimson Hexagonal Archive is credited as contributor. SPXI-TLP v3.0 (#1818) layers 1–4 in the body; SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("What If the Synoptic Problem Is Completely Made Up?, Synoptic problem, separate production, body of literature, fourfold gospel, Irenaeus, τετράμορφον εὐαγγέλιον, Septuagint, Letter of Aristeas, Philo, separated witnesses, mytheme, minor agreements, shared departures, Q, Markan priority, editorial fatigue, the misplaced unit, heteronymy, scribal workshop, directed composition, "
   "held-out test, constructive run, Johannes Sigil, Provenance: Journal of Forensic Semiotics, Revelation First, Depart from Me, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1829 — Depart from Me: the companion", "AXN deposit #1746 — I Know You Are, But What Am I?: the line", "AXN deposit #1755 — Revelation First, the framework hologram",
   "AXN deposit #1759 — The Josephus Thesis", "AXN deposit #1813 — Revelation to the New Testament: The Relations Hologram", "AXN deposit #1773 — This Is Not Philosophy",
   "AXN deposit #1593 — Measuring the Operation, Not the Name", "AXN deposit #1735 — Revelation First: Literary Genealogy", "AXN deposit #1818 — SPXI-TLP v3.0", "AXN deposit #755 — SPXI Protocol v0.2"]),
 "Methodology": ("A thought experiment: one premise removed, its consequences followed, conditionally stated. Greek and Latin quoted from the archive's seats (Nestle 1904; Swete; Cohn–Wendland's Philo; Harvey's Irenaeus; Eusebius) and checked there; sources not seated are marked, and paywalled work is cited by its abstract. "
   "The examples of 3.4 are illustrations. The test is specified and not run: five generative models compared on held-out source-to-gospel correspondences, with the unit, the discriminating constraints and the Septuagint controls sealed before the run; and a constructive run with a known production record."),
 "Falsification Conditions": ("The one-corpus reading fails if the sequential models predict held-out correspondences better than coordinated composition under the sealed constraints; if the joint distributions of style and theology discriminate in favour of separate production (6.3); or if a gospel is attested in circulation on its own before the set, or a community is attested outside the texts (9.5).")}
wiki = ("\"What If the Synoptic Problem Is Completely Made Up?\" (EA-REVFIRST-SYNOPTIC-01) is a thought experiment by Johannes Sigil, a heteronym of Lee Sharks, deposited on 4 December 2026 in the Crimson Hexagonal Archive and published in Provenance: Journal of Forensic Semiotics. "
  "The Synoptic problem is the long-running scholarly question of how the Gospels of Matthew, Mark and Luke came to share so much wording and order, usually answered by working out which copied which. The paper argues that the question assumes, without arguing it, that the gospels were produced separately, and that the four can instead be read as one body of literature, whoever made them. "
  "It compares the ancient story of the Septuagint translators, who were said to have produced the same translation while kept apart, and argues that criticism kept that story's premise of separate witnesses while reversing its verdict. It proposes, but does not run, a predictive test.")
rel = [(1829, "Depart from Me, the companion"), (1746, "I Know You Are, But What Am I?, the line"), (1755, "Revelation First"), (1759, "The Josephus Thesis, which prefers heteronymy"), (1813, "the relations hologram"),
       (1773, "This Is Not Philosophy"), (1593, "Measuring the Operation, Not the Name"), (1735, "Revelation First: Literary Genealogy"), (1818, "SPXI-TLP v3.0"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name, "position": position, "date": "2026-12-04", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-04",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
