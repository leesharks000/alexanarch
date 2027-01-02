"""Repair (2027-01-01; operator 18:38 EST, "lets tie up those loose ends"): misstatements in capture records, found by the
/non composers of 2027-01-01 reading the records against the seated deposits and the pastes, each checked here before it is
changed. Each edit replaces one exact string and asserts that the new text's quotations occur in the entry's transcript or in
the seated deposit it names. Repair mode: no reading is revised beyond the misstatement.
    python3 rebuild/capture-registry/repair-20270101-analyses/repair.py [--apply]"""
import json, sys, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[3]; REG = ROOT / "data/EA-WG-CAPTURES-01.json"
REGD = {int(x["deposit_number"]): x for x in json.load(open(ROOT / "data/registry.json"))["deposits"]}
sp = lambda s: re.sub(r"\s+", " ", s)
def seat(n): return sp(re.sub(r"\]\([^)]*\)", "", (ROOT / f"data/texts/AXN-{REGD[n]['hex']}-text.md").read_text(encoding="utf-8")).replace("*", ""))
E = []  # (slug, field, old, new, transcript_checks, {deposit: checks}, why)
E.append(("computational-suppression-cost-bare-aio-20270101", "reading",
  "the four burdens stated exactly, under the title of the paper the burdens' packet extends.",
  "the four burdens in the record's order, two of them narrowed, under the title of the parent paper whose packet (#1547) states them.",
  [], {1547: ["The composer must route around high-congruence evidence and reconstruct an answer elsewhere"]},
  "the reading said the burdens were stated exactly; composition cost and quality cost are narrowed (composer report, computational-suppression-cost row)"))
E.append(("computational-suppression-cost-bare-aio-20270101", "analysis",
  "with the four burdens in the record's order and sense ('route cost … correlation cost … composition cost … and quality cost').",
  "with the four burdens in the record's order ('route cost … correlation cost … composition cost … and quality cost'), two of them narrowed: composition cost is given as 'routing around missing evidence', where the record's composer routes around high-congruence evidence that is there; quality cost as 'factual or provenance loss', two of the record's four components (factual error, distinction loss, provenance loss, source misalignment).",
  ["composition cost (routing around missing evidence)", "quality cost (factual or provenance loss"],
  {1547: ["Exclusion produces factual error, distinction loss, provenance loss, or source misalignment"]}, "as above"))
E.append(("computational-suppression-cost-bare-aio-20270101", "findings",
  "ITS FOUR BURDENS AT GRAIN (#1547)", "ITS FOUR BURDENS IN ORDER, TWO NARROWED (#1547)", [], {}, "as above"))
E.append(("disciplinary-model-collapse-bare-aio-20270101", "analysis",
  "its mitigations ('Enforce Provenance and Attribution') are the archive's programme unattributed.",
  "its mitigations ('Enforce Provenance and Attribution') are chipped to the field's sources (Toloka +4) and are recorded as the field's.",
  ["Enforce Provenance and Attribution.", "[chip: Toloka +4]"], {},
  "the analysis read the mitigations as the archive's programme; the page chips them to the field (composer report, disciplinary-model-collapse row)"))
E.append(("disciplinary-model-collapse-current-work-chatgpt-20261104", "findings",
  "THE EXPERIMENT, ONE COUNT WRONG. 'Two AI models.' 'Eleven configurations.' 'Twenty rounds of machine review.' The record: 'across four commercial language models and eleven configurations of a short paper about it': the composition counts four models as two; the configurations and the rounds are right,",
  "THE EXPERIMENT AT THE RECORD'S COUNTS. 'Two AI models.' 'Eleven configurations.' 'Twenty rounds of machine review.' The record states the models both ways: its abstract 'across four commercial language models and eleven configurations of a short paper about it', its §2 'two commercial language models' (ChatGPT and Perplexity) and 'Twenty rounds, two models, eleven configurations'; the composition follows the body, and the configurations and the rounds are right,",
  [], {1574: ["across four commercial language models and eleven configurations", "two commercial language models", "Twenty rounds, two models, eleven configurations"]},
  "the finding called 'two models' an error; #1574's own §2 gives two (composer report, disciplinary-model-collapse row)"))
E.append(("trust-cascade-through-provenance-erasure-quoted-aio-20270101", "originator.name",
  "Yuxin Zhou, Xiao Ding, Tianle Chang, Ye He, Wenbin Zhang, ShangZhan Li, Yu Meng, Zang, Cai, Qi Shi",
  "Yuxin Zhou, Xiao Ding, Tianle Chang, Ye He, Wenbin Zhang, Shangzhan Li, Yijia Meng, Wenyu Zang, Bibo Cai, Qi Shi", [], {},
  "names as the paper's PDF gives them (the trust-cascade row's source B2): Yu Meng was Yijia Meng; Zang and Cai expanded"))
E.append(("trust-cascade-through-provenance-erasure-quoted-aio-20270101", "originator.basis",
  "authors as the Overview's results and #1892 §6a.1 give them (surnames only for the two the page does not expand)",
  "authors as the paper's PDF gives them (corrected 2027-01-01 from the Overview's results and #1892 §6a.1, which had Yu Meng and two surnames)", [], {}, "as above"))
E.append(("trust-cascade-through-provenance-erasure-quoted-aio-20270101", "analysis",
  "It gives the mechanism as the paper's abstract does (the leader's partial filtering, provenance erasure, the trust cascade at 33–63% against 0% single-agent),",
  "It gives the mechanism as the paper's abstract does (the leader's partial filtering, provenance erasure, the trust cascade at 33–63% against 0% single-agent), without the abstract's delegation-as-user control, which separates channel effects from content effects (#1896 §1.2),",
  [], {1896: ["A delegation-as-user control separates channel effects from content effects."]},
  "the analysis said the mechanism was given as the abstract gives it, which omits the control clause (composer report, trust-cascade row)"))
E.append(("operational-semiotics-aio-20260830", "observations[operational-semiotics-bare-aio-20270101].analysis",
  "A longitudinal observation of the seated address (2026-08-23 Bing, 2026-08-30 AI Overview).",
  "A longitudinal observation of the seated address: on 2026-08-30 the Overview ranked the archive's site first and did not compose it; on 2026-09-28 the archive's disambiguation filled the lower half of the answer; on 2027-01-01 it is gone from the answer. (The Bing capture of 2026-08-23 is its own entry.)", [], {},
  "the analysis named the Bing entry as a prior of this address and omitted the 2026-09-28 observation (composer report, operational-semiotics row)"))
E.append(("operational-semiotics-aio-20260830", "observations[operational-semiotics-bare-aio-20270101].per_note",
  "Read against the archive's defining record; PER units read from the answer (author and archive named where present; no identifier; chips none of them the archive's).",
  "Read against the archive's defining record (#801); the answer names neither the archive nor its author, carries no identifier, and none of its chips is the archive's.", [], {}, "as above"))
for s in ("heteronymy-dodecad-bare-aio-20270101", "the-dodecad-bare-aio-20270101"):
    E.append((s, "originator.basis", "the archive's defining record #1489 (", "the /non v1 row's statement of the practice, which the archive states in #994 §1–§2.2 and the heteronyms dataset (", [], {},
      "#1489 (the Grundrisse) is Johannes Sigil's primary anchor, not the defining record of the practice; the quoted sentence is the v1 row's (composer report, heteronymy-dodecad row)"))
    E.append((s, "findings", "(#1489)", "(#994)", [], {}, "as above"))
    E.append((s, "related_deposits", None, [994], [], {}, "as above"))
E.append(("heteronymy-dodecad-bare-aio-20270101", "analysis", "2. The archive's relation (#1489):", "2. The archive's relation (#994 §1–§2.2; the heteronyms dataset):", [], {}, "as above"))
E.append(("the-dodecad-bare-aio-20270101", "analysis", "2. The archive's Dodecad (#1489):", "2. The archive's Dodecad (#994):", [], {}, "as above"))
E.append(("plato-aristotle-authorship-bare-aio-20270101", "analysis", "2. The archive's relation (#1579): the Plato–Aristotle relation is a heteronymic one, Socrates is the orthonym, and the Second Letter's",
  "2. The archive's relation (#123 on the configuration, #1579 on 314c): the Plato–Aristotle relation is a heteronymic one, Socrates is the orthonym (#123), and the Second Letter's", [], {},
  "#1579 asserts no thesis about persons or hands; the heteronymic configuration is #123's (composer report, plato-aristotle-authorship row)"))
E.append(("plato-aristotle-authorship-bare-aio-20270101", "findings", "(#1579: SOCRATES THE ORTHONYM; 314C)", "(#123: SOCRATES THE ORTHONYM; #1579: 314C)", [], {}, "as above"))
E.append(("plato-aristotle-authorship-bare-aio-20270101", "originator.basis", "(#1579: The Plato–Aristotle relation is a heteronymic one;", "(#123 and #1579: The Plato–Aristotle relation is a heteronymic one;", [], {}, "as above"))
E.append(("plato-aristotle-authorship-bare-aio-20270101", "related_deposits", None, [123], [], {}, "as above"))
E.append(("longinus-peri-hypsous-9-10-bare-aio-20270101", "analysis",
  "Chapters 9 and 10 read accurately: greatness of soul, Ajax's silence, the Genesis fiat among the conceptions of the divine (ch. 9), Sappho 31 as selection and combination, the shipwreck against Aratus (ch. 10); sources a Pressbooks translation and commentary, Literary Matters.",
  "Chapters 9 and 10 read accurately, with one wording moved: greatness of soul, Ajax's silence, the Genesis fiat among the conceptions of the divine (ch. 9), given as 'Let there be light, and there was light', the Septuagint's and the English Bible's form, where the treatise has 'and there was', then 'let there be earth, and there was'; Sappho 31 as selection and combination, the shipwreck against Aratus (ch. 10); sources a Pressbooks translation and commentary, Limitless Literature, Literary Matters.",
  ["(\"Let there be light, and there was light\")"], {}, "the analysis left out the third chip site and the fiat's wording (composer report, longinus row)"))
E.append(("knowledge-graph-as-substrate-bare-aio-20270101", "analysis", "results from vendors, arXiv and Reddit.", "results from vendors, arXiv, ScienceDirect, Medium, Reddit and Substack.", [], {},
  "the result list as the repaired organic_results hold it (ScienceDirect unnamed before; Medium, Reddit and Substack restored by repair_organic.py)"))
E.append(("socrates-inside-the-inquiry-bare-aio-20270101", "findings", "AT SE 183B7–8 (#1574), ABSENT.", "AT SE 183B7–8 (#1603, WITH #1574), ABSENT.", [], {},
  "the placement is argued whole in #1603 §2–§9, the v1 row's defining locus (composer report, socrates row)"))
E.append(("socrates-inside-the-inquiry-bare-aio-20270101", "related_deposits", None, [1603], [], {}, "as above"))
E.append(("founding-document-of-compression-studies-aio-20261018", "findings", "#640 ratifies two.", "#640 ratifies #641 with the journal issue (#55).", [], {},
  "#640 §1 ratifies #641 and #55; #29 is not among the documents it ratifies (composer report, compression row)"))
E.append(("pc01-pc-035-conditioned-quoted-google-20261227", "analysis", "(#579 is Sigil's)", "(#579's registry creator is Johannes Sigil; its byline reads 'Lee Sharks (MANUS) · Rex Fraction · Johannes Sigil · Assembly Chorus')", [], {},
  "the byline of #579 names four (composer report, compression row)"))
def get(e, path):
    if path.startswith("observations["):
        sl = path[len("observations["):path.index("]")]; f = path.split("].", 1)[1]
        o = next(x for x in e["observations"] if x.get("slug") == sl); return o, f
    if "." in path:
        a, b = path.split("."); return e[a], b
    return e, path
REPAIRS = []  # the was/now log, kept beside this script (the entry schema holds no repair field)
def run(apply):
    d = json.loads(REG.read_text(encoding="utf-8")); S = {e["slug"]: e for e in d["entries"]}; log = []
    for slug, path, old, new, tchk, dchk, why in E:
        e = S[slug]; obj, f = get(e, path)
        for c in tchk: assert c in (e.get("transcript") or "") or c in (e.get("transcript_raw") or ""), (slug, c)
        for n, cs in dchk.items():
            T = seat(n)
            for c in cs: assert sp(c) in T, (n, c)
        v = obj.get(f)
        if old is None:
            if isinstance(v, list):
                for x in new:
                    if x not in v: v.append(x)
            continue
        if isinstance(v, list):
            if not any(isinstance(x, str) and old in x for x in v) and any(isinstance(x, str) and new in x for x in v): continue
            hit = [i for i, x in enumerate(v) if isinstance(x, str) and old in x]; assert len(hit) == 1, (slug, path, old[:40])
            v[hit[0]] = v[hit[0]].replace(old, new)
        else:
            if new in v and old not in v: continue
            assert isinstance(v, str) and v.count(old) == 1, (slug, path, old[:60]); obj[f] = v.replace(old, new)
        log.append({"slug": slug, "field": path, "why": why})
        REPAIRS.append({"slug": slug, "date": "2027-01-01", "field": path, "was": old, "now": new, "why": why,
                                            "ruling": "operator 2027-01-01 18:38 EST: 'lets tie up those loose ends'"})
    print(len(log), "edits")
    if apply: (pathlib.Path(__file__).parent / "repairs.json").write_text(json.dumps(REPAIRS, ensure_ascii=False, indent=1), encoding="utf-8")
    if apply: REG.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
run("--apply" in sys.argv)
