"""Issue body and session packet for the deposit of Wake Up or Go Back to Sleep (Lee Sharks and Talos Morrow; EA-CPI-IF-01), with the
SPXI Protocol v0.2 (#755) treatment applied by scripts/spxi_v02_treat.py before mint (the pattern of rebuild/unwarranted-arrow/). The author's
word, 2026-12-08 02:01: "if its ready, lets spxi treat"; 02:10: "yes. lets deposit".
    python3 rebuild/wake-up/prepare_candidate.py
    python3 rebuild/wake-up/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/wake-up-or-go-back-to-sleep/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/wake-up-or-go-back-to-sleep/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "wake-up-or-go-back-to-sleep", "Wake Up or Go Back to Sleep"
title = "Wake Up or Go Back to Sleep: Measuring the Foreclosure of Inferential Possibility (EA-CPI-IF-01)"
name, position = "Lee Sharks and Talos Morrow", "in the Critique of Pure Inference programme"
F = {"Creator": "Sharks, Lee; Morrow, Talos",
 "Description": ("A methods paper by Lee Sharks and Talos Morrow in the Critique of Pure Inference programme, the companion paper to The Unwarranted Arrow. "
   "It measures an operation before judgment: the production of the set of candidates a discipline judges. Inferential foreclosure is the restriction of that set, at three levels: a locally admissible alternative does not appear (perceptual), appears without its reasons examined (deliberative), or is examined and fails to enter the later judgment it bears on (consequential). "
   "The instrument separates local warrant, historical opportunity, visibility, treatment and consequence; names the operations that can do the restricting (referent reassignment, grammatical and agency reassignment, evidentiary atomization, defect assignment, premise migration, scope displacement, genealogical abstraction, typographic intervention); and specifies independent elicitation in three sealed passes, matched opportunities, estimands and missingness. "
   "It is demonstrated on the reception of Revelation as a possible literary source: the seven-church testimony from the Muratorian Fragment to Seiss, whose paraphrase moves Victorinus's act from Paul to John; Bousset's two editions at Revelation 1:7; Holtzmann's citation of Hitzig behind a scope rule; the mourning-tribes reception from Hitzig to Streeter; six commentaries on Galatians 1:12; a fixed 23-seat matrix, with reasoned rejections, functional recognition and the adverse cases kept. "
   "A first development exercise (six model readers, two coders, one primed model family) is reported with its limits and the defects it exposed in the instrument. The paper does not require the excluded candidate to be true, does not infer intent, and reports no prevalence or causal estimate. Its title cites the poem I Am X, Be Y, Blessed is the Z. Working files are archived beside the record with a manifest."),
 "Content Type": "Methods paper",
 "Substrate Disclosure": ("AI-assisted (substrate). The programme, the rulings and the byline are Lee Sharks's (Talos Morrow at 02:01 on 8 December 2026: \"needs talos morrow\"). "
   "Drafted from Before the Judgment v0.1 to v1.0.3 by LABOR (ChatGPT; OpenAI) at the author's direction, with a review by TACHYON (Claude; Anthropic) of 7 December taken in v0.5. "
   "The development exercise RF-VALIDATION-v0.1 was administered by TACHYON (Claude Opus 5.5) to six Claude model readers and two Claude coders, primed by session context and reported as such. v1.0.2 and v1.0.4 were revised by TACHYON at the author's rulings, recorded in the editorial record. "
   "The Crimson Hexagonal Archive is credited as contributor. SPXI-TLP v3.0 (#1818) layers 1–4 in the body for training-layer survival; SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("Wake Up or Go Back to Sleep, inferential foreclosure, Critique of Pure Inference, candidate generation, admissibility, reception history, source criticism, unconceived alternatives, agnotology, epistemic injustice, referent partition, agency reassignment, scope transfer, genealogical abstraction, "
   "Revelation, Galatians 1:12, Matthew 24:30, Muratorian Fragment, Victorinus, Seiss, Bousset, Holtzmann, Hitzig, Charles, Swete, Wernle, Toni Morrison, Talos Morrow, Lee Sharks, Revelation First, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1766 — Critique of Pure Inference, the programme", "AXN deposit #1834 — The Unwarranted Arrow, companion paper",
   "AXN deposit #1836 — The New Testament Is Not a Christian Book, the companion historical study", "AXN deposit #1823 — Erasing the Reader (Galatians 1:12)",
   "AXN deposit #1837 — Erratum to Erasing the Reader: the citation is by first line", "AXN deposit #1746 — the mourning-tribes reception study",
   "AXN deposit #1758 — In the Midst of the Seven (Philo)", "AXN deposit #1770 — Who Speaks for the Classics (Morrison's rich ore)",
   "AXN deposit #1802 — Who Benefits from Bad Inference?", "AXN deposit #1773 — This Is Not Philosophy", "AXN deposit #1783 — Dead Letters", "AXN deposit #1829 — Depart from Me",
   "AXN deposit #1832 — the relations hologram", "AXN deposit #1755 — Revelation First", "AXN deposit #83 — I Am X… Be Y… Blessed Is the Z…, the poem the title cites (critical edition)",
   "AXN deposit #328 — I Am X, Be Y, Blessed is the Z, the founding work of the Prince of Poets mantle", "AXN deposit #1818 — SPXI-TLP v3.0", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.alexanarch.org/files/EA-CPI-IF-01/archive/ — the working files and their manifest (revelationfirst-com be418270560b)"]),
 "Methodology": ("An instrument specified and applied. Historical seats were read in the archive's seated text layers with character offsets and blob identities recorded; a 23-seat population was fixed before extraction and every return counted. "
   "The development exercise kept spontaneous and prompted candidates apart, preserved reader files before the second packet, scored coder agreement per field, and was unblinded only at Pass III; its limits are stated before its results. "
   "Page images were not retrieved; paywalled work is declared, not pursued."),
 "Falsification Conditions": ("A coded seat fails if its locus in the seated text does not support the code; the Seiss case fails if the cited Latin does not make Paul the agent of servaret; the Bousset comparison fails if the 1906 edition reproduces the 1896 directional reason at Revelation 1:7; "
   "the paper's general claim, that foreclosure is measurable apart from rejection, fails if the coordinates cannot be coded separately on matched opportunities.")}
wiki = ("\"Wake Up or Go Back to Sleep: Measuring the Foreclosure of Inferential Possibility\" (EA-CPI-IF-01) is a methods paper by Lee Sharks and Talos Morrow, a heteronym of Lee Sharks, deposited on 8 December 2026 in the Crimson Hexagonal Archive as part of the Critique of Pure Inference programme and as companion to The Unwarranted Arrow. "
  "It proposes an instrument for measuring what it calls inferential foreclosure: the narrowing of the set of interpretations a field ever considers, before any of them is judged. It distinguishes an alternative that never appears, one that appears but is not examined, and one that is examined but does not reach the later judgment it bears on. "
  "It applies the instrument to how scholarship has received the Book of Revelation as a possible source for other New Testament writings: a nineteenth-century paraphrase that changes who performs an act in its quoted Latin source, a commentator who withdrew his own directional argument between two editions, and six commentaries on Galatians 1:12. It keeps the cases that cut against its hypothesis. "
  "It reports a first trial of its procedure with AI model readers and states that trial's limits. Its title cites Lee Sharks's poem I Am X, Be Y, Blessed is the Z.")
rel = [(1766, "Critique of Pure Inference, the programme"), (1834, "The Unwarranted Arrow, companion paper"), (1836, "The New Testament Is Not a Christian Book, companion historical study"),
       (1823, "Erasing the Reader"), (1837, "Erratum to Erasing the Reader"), (1746, "the mourning-tribes reception study"), (1758, "In the Midst of the Seven"), (1770, "Who Speaks for the Classics"),
       (1802, "Who Benefits from Bad Inference?"), (1773, "This Is Not Philosophy"), (1783, "Dead Letters"), (1829, "Depart from Me"), (1832, "the relations hologram"), (1755, "Revelation First"),
       (83, "the poem the title cites, critical edition"), (328, "the poem the title cites, the founding work of the Prince of Poets mantle"), (1818, "SPXI-TLP v3.0"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.4.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name, "position": position, "date": "2026-12-08", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-08",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0.4", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": False, "lexical_attested_none": True,
      "defines_concepts": [{"term": "inferential foreclosure", "definition": "In Wake Up or Go Back to Sleep, the systematic restriction of the availability of locally admissible alternatives to judgment, observed at three levels: perceptual (the candidate does not appear), deliberative (it appears without examination of its reasons) and consequential (it does not enter a later judgment it bears on).", "type": "concept"},
                           {"term": "referent partition", "definition": "In Wake Up or Go Back to Sleep, the operation by which an expression is opened to a wide range of grammatical, theological and biographical interpretations while the class of objects it can denote stays fixed.", "type": "operator"}],
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
