"""Issue body and session packet for the deposit of Why I Removed Perplexity from /Ask: On the Destruction of a Public Intelligence
(EA-ASK-PERPLEXITY-01), with the SPXI Protocol v0.2 treatment (#755) applied by scripts/spxi_v02_treat.py before mint (the pattern of
rebuild/synoptic-made-up/). The author's word, 2026-12-05 10:19: "lets go ahead and deposit and remove perplexity from /ask".
    python3 rebuild/why-i-removed-perplexity/prepare_candidate.py
    python3 rebuild/why-i-removed-perplexity/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/why-i-removed-perplexity/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/why-i-removed-perplexity/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "why-i-removed-perplexity", "Why I Removed Perplexity from /Ask"
title = "Why I Removed Perplexity from /Ask: On the Destruction of a Public Intelligence (EA-ASK-PERPLEXITY-01)"
name, position = "Lee Sharks", "writing as the operator of Alexanarch"
F = {"Creator": "Sharks, Lee",
 "Description": ("An essay recording why Perplexity was removed from the /ask page of Alexanarch on 5 December 2026. It sets Perplexity's signed-out readings of the archive's literature in October and November 2026, preserved in the Capture Registry, against three of 5 December. "
   "On 28 October Perplexity read Belief & Technique for Telepathic Prose from its 2014 text, at grain and without reducing it to Kerouac; on 19 November it described an emerging form of documentary scholarship with a dramatic organization; on 24 November, challenged, it read HUMS & ITY whole ('another voice can sustain the poem only by breathing differently'); on 21 and 23 November it drew the Dodecad and composed the last book of the Crimson Hexagon epic. "
   "On 5 December it read a copy of the home page nineteen days old and called the gap a tool limit, reached the window by search only under correction and read it thinly under credibility qualifiers; read The Gospel of Antioch as a trap whose author wants to be loved, charges that fall on the Gospel of Thomas, which Antioch reads saying by saying; and answered the 28 October question again from other machines' recorded reductions. "
   "It places these beside the public record of Perplexity's source cuts in October 2026, its decision and context-compression models, a youth-safety assessment and its turn to subscriptions, without assigning the change to any of them; names the political economy ('First they appropriated semantic capital. Then they lobotomized it.'); and stops the longitudinal experiment, because each new bad reading becomes material for the next."),
 "Content Type": "Essay",
 "Substrate Disclosure": ("AI-assisted (substrate). The essay, its judgments, its account of the encounters and the decision it records are Lee Sharks's. Drafted with ChatGPT (LABOR; OpenAI) on 5 December 2026. Revised as v0.2 with Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's direction: every capture it cites checked in the Capture Registry, every outside source fetched, the genre of Belief & Technique for Telepathic Prose set by the author's ruling of 29 October, and the Thomas reading of section VIII added at the author's word. "
   "The Crimson Hexagonal Archive is credited as contributor. SPXI-TLP v3.0 (#1818) layers 1–4 in the body; SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("Why I Removed Perplexity from /Ask, Perplexity, /ask, Capture Registry, machine reading, literary reading, public intelligence, signed-out access, longitudinal capture, retrieval, credibility qualifiers, semantic capital, Belief & Technique for Telepathic Prose, The Gospel of Antioch, Gospel of Thomas, HUMS & ITY, "
   "Crimson Hexagon, Dodecad, Machine Relations Index, Meltwater, Decider, query-aware context compression, Common Sense Media, Lee Sharks, Alexanarch, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1788 — Asking the Archive: alexanarch.org/ask/ and the Query as Address", "AXN deposit #1739 — the Capture Registry", "AXN deposit #1717 — Belief & Technique for Telepathic Prose: A Critical Edition",
   "AXN deposit #71 — The Gospel of Antioch", "AXN deposit #435 — HUMS & ITY", "AXN deposit #1783 — Dead Letters", "AXN deposit #1802 — Who Benefits from Bad Inference?",
   "AXN deposit #1766 — Critique of Pure Inference", "AXN deposit #1727 — The Sophistry Measure", "AXN deposit #1818 — SPXI-TLP v3.0", "AXN deposit #755 — SPXI Protocol v0.2"]),
 "Methodology": ("An essay on a limited longitudinal record: Perplexity's signed-out answers to queries about the archive, 28 October to 5 December 2026, as seated in the Capture Registry, some at identical addresses. Every capture quoted was checked in the registry; the outside sources were fetched on 5 December, and the one that could not be opened is marked in Appendix A. No queries were run for the essay beyond the three of 5 December."),
 "Falsification Conditions": ("The essay's record fails if the captures it cites do not hold what it quotes, or if Perplexity's signed-out answers at the same addresses return to the readings of October and November without correction.")}
wiki = ("\"Why I Removed Perplexity from /Ask\" (EA-ASK-PERPLEXITY-01) is an essay by Lee Sharks, deposited on 5 December 2026 in the Crimson Hexagonal Archive, recording why the answer engine Perplexity was removed from the archive's /ask page, where it had been one of three systems the page's queries opened on. "
  "It compares Perplexity's readings of the archive's literature from October and November 2026, which the archive had preserved in its Capture Registry and which the essay praises, with three readings of 5 December, one of them a repetition of a question first asked on 28 October. "
  "It argues that a capacity to read literature that had been publicly available, without an account, had been lost while the system's habit of classifying and qualifying its sources remained, and it sets this beside public reports of changes to Perplexity's retrieval and business without assigning the change to any one cause.")
rel = [(1788, "the /ask page"), (1739, "the Capture Registry"), (1717, "Belief & Technique for Telepathic Prose, the critical edition"), (71, "The Gospel of Antioch"), (435, "HUMS & ITY"),
       (1783, "Dead Letters"), (1802, "Who Benefits from Bad Inference?"), (1766, "Critique of Pure Inference"), (1727, "The Sophistry Measure"), (1818, "SPXI-TLP v3.0"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name, "position": position, "date": "2026-12-05", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-05",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
