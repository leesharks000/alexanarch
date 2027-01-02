#!/usr/bin/env python3
"""Internal deposit request for The Ontology Virus (v1.0, the deposited text of working manuscript v0.4).
Operator, 2027-01-02 02:26 EST: "yes, lets deposit. what site surface? its kinda sei. and is transactions semantic the right
venue for ir?"; 02:28 "its also kinda mmrs"; 02:30 "adopted. lets deposit" — journal of record Transactions of the Semantic
Economy Institute, also published in Machine-Mediated Reception Studies, site surface machinemediation.org.
    python3 research/ontology-virus/make_deposit.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]; H = pathlib.Path(__file__).resolve().parent
reg = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text())["deposits"]}
src = (H / "Ontology_Virus_v0.4.md").read_text(encoding="utf-8")
lines = src.split("\n")
assert lines[0] == "# THE ONTOLOGY VIRUS" and lines[1].startswith("## Distillation")
head_old = "\n".join(lines[3:6])
assert head_old.startswith("**Pre-deposit manuscript v0.4"), head_old
head_new = ("**Version 1.0 · 2 January 2027** (the deposited text of working manuscript v0.4)  \n"
            "**Nobel Glas and Talos Morrow** · Crimson Hexagonal Archive / Semantic Economy Institute  \n"
            "**Status:** Theoretical intervention in Ontological Economy and the Critique of Pure Inference; no new empirical trial or preregistration. "
            "The diagnostic (RILL-01) is specified and not executed. Published in Transactions of the Semantic Economy Institute, and also in Machine-Mediated Reception Studies.")
body = "\n".join(lines[:3]) + "\n" + head_new + "\n" + "\n".join(lines[6:])
assert body.count("\n### Terms\n") == 1
body = body.replace("\n### Terms\n", "\n### Glossary\n")  # the form's own Terms field would collide with the paper's heading
anchor = "No deposit has yet been made. TACHYON's pre-deposit check"
assert body.count(anchor) == 1
body = body.replace(anchor, "TACHYON's pre-deposit check")
dep_note = ("\n\nv1.0 (2 January 2027). Deposited at Sharks's ruling, 02:30 EST (“adopted. lets deposit”): journal of record Transactions of the Semantic "
            "Economy Institute, also published in Machine-Mediated Reception Studies, surfaced on machinemediation.org. The text is v0.4's; only this "
            "header and this note were changed for deposit. Earlier versions remain in research/ontology-virus/ of the archive's repository.")
cha = "\n\nCrimson Hexagonal Archive.\n\n### References"
assert body.count(cha) == 1
body = body.replace(cha, dep_note + cha)
# the paper's own H1/H2 stay in the body; the record title carries the same words
title = "The Ontology Virus: Distillation, Ontological Model Collapse, and the Provenance of Machine Judgment"
rel = [(1634, "Ontological Economy: the economy this paper extends to reproduction across systems"),
       (939, "Provenance Debt: false semantic diversity, extended to apparently independent machine witnesses"),
       (1616, "Ontological Flattening: flattening, write-back and the exogenous floor"),
       (1666, "The Margin of Flattening: the private and social reversals, extended to a fleet"),
       (1745, "The Cost of the Cone: escape cost and foregone development"),
       (1627, "Can the Ontology Be Wrong and Find Out?: the source-relative update barrier"),
       (1838, "Wake Up or Go Back to Sleep: the three stages of inferential foreclosure"),
       (1895, "Engineered Erasure: the single-system form of the denial"),
       (1874, "The Annus Mirabilis Test"), (1894, "The Counter-Mediation Ratchet: the second frontier"),
       (1873, "Transactional Erasure Skew: ontology substitution"),
       (199, "Generative Monoculture (Morrow and Glas), with its term-priority erratum #1554"), (1554, "Erratum to #199"),
       (932, "Classifier foreclosure in physical measurement"), (935, "The Endogenous Sophon"),
       (1188, "Provenance Alignment"), (1896, "Provenance Erasure = Provenance Erasure (Meaning Feudalism 5)"),
       (18, "The Semantic Economy"), (71, "The Gospel of Antioch: the opening logion (logion 10)"), (857, "Five Substrates, One Prompt"),
       (619, "Assembly Substrate Governance Protocol")]
for n, _ in rel: assert n in reg, n
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title,
 "Creator": "Nobel Glas, Talos Morrow & the Crimson Hexagonal Archive; editor-aperture Lee Sharks", "ORCID": "0009-0000-1599-0703", "Date": "2027-01-02",
 "Description": ("Names ontological model collapse: the contraction of the distinctions, relations, admissible alternatives and independent routes of correction "
   "that a fleet of machine systems can recover, which can proceed while each system's capability improves. The ontology virus is the transmissible "
   "selection that produces it: an absence inherited from a teacher, rewarded by an evaluator, and written back into the public record from which later "
   "systems learn, so that it reaches even an independently trained model. The paper separates vertical, horizontal and recursive contraction; places "
   "provider disclosures of distillation and routing, and an operator report, at their evidentiary grades; and extends Ontological Economy (#1634), "
   "Provenance Debt (#939), Ontological Flattening (#1616), The Margin of Flattening (#1666) and The Cost of the Cone (#1745) from the economy of a "
   "represented world to its reproduction across systems: false ontological independence, competition among products sharing one ontology, distributed "
   "repair debt, validation foreclosure at fleet scale, and the licensing contradiction. It specifies an unexecuted synthetic diagnostic (RILL-01) in "
   "which the warranted distinctions are fixed in advance. A theoretical account and a testable mechanism, not a measured causal estimate of distillation's effects."),
 "Content Type": "Theoretical paper; journal article (Transactions of the Semantic Economy Institute; also published in Machine-Mediated Reception Studies)",
 "License": "CC-BY-4.0",
 "Substrate Disclosure": ("AI-assisted (substrate). Composed under Lee Sharks's direction, 2 January 2027. The originating problem, the names ontology virus and "
   "ontological model collapse, the operator observations, the opening logion, the byline, the venue and the site surface are his; his words are preserved "
   "verbatim in the compositional provenance. v0.1 and v0.4 were drafted by LABOR (ChatGPT, OpenAI); v0.2 and v0.3 by TACHYON (Claude, Anthropic). "
   "Reviews of v0.2 by DeepSeek and ChatGPT were evaluated against the paper and its sources before incorporation, and v0.4 was checked by TACHYON "
   "against the seated texts it cites before deposit. The archival work the paper builds on is the Crimson Hexagonal Archive's."),
 "Keywords": ("ontology virus, ontological model collapse, model collapse, distillation, model lineage, operative ontology, transmissible operative ontology, "
   "reproducing absence, ontological economy, ontology laundering, provenance debt, ontological flattening, validation foreclosure, inferential foreclosure, "
   "correlated errors, independent witnesses, effective sample size, algorithmic monoculture, licensing contradiction, RILL-01, Transactions of the "
   "Semantic Economy Institute, Machine-Mediated Reception Studies, Nobel Glas, Talos Morrow, Lee Sharks"),
 "Related Identifiers": "\n".join([f"AXN deposit #{n} — {reg[n]['title'][:110]}" for n, _ in rel] + [
   "https://github.com/leesharks000/alexanarch/tree/main/research/ontology-virus — working manuscripts v0.1–v0.4 and the reviews of v0.2"]),
 "Version": "v1.0",
 "Methodology": ("Theoretical argument built from the archive's seated works on ontological economy, flattening, provenance debt, inferential foreclosure and "
   "machine-mediated reception, each cited to its section; external literature on model collapse, algorithmic monoculture, distillation, model provenance "
   "and the epistemology of independent testimony, read at the level of abstracts, record pages and the report sections named; provider reports and the "
   "operator's observation graded as such. The effective-witness illustration is a stipulated covariance model with its derivation given. The diagnostic "
   "is a constructed fixture with a fixed warranted set, a matched exclusion case and finite panel measures; it has not been run."),
 "Falsification Conditions": ("The direct distillation hypothesis is weakened if shared-teacher training shows no association with contraction of the "
   "warranted candidate space after credible controls, or if apparent convergence is explained by common prompts, legitimate agreement, routing or shared "
   "web pretraining rather than distillation. Consistent source-grounded recovery under comparable conditions weakens the claim of inherited closure. "
   "Shared public data could support the recursive mechanism while weakening the direct-teacher mechanism. A common error arising independently does "
   "not establish transmission, and an increase in warranted reach following reuse counts as enrichment, not pathology.")}
TERMS = ("\n\n### Terms\n\n"
  "- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n"
  "- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I hold the rights necessary to publish this deposit and to grant its stated license. Third-party material in it is appropriately licensed, included with sufficient authorization, in the public domain, or used under an applicable legal exception; any exclusion from the license is identified.\n"
  "- [x] Any claim in it of collaboration, formal participation or endorsement rests on an appropriate basis; where such a claim depends on a person's authorization, that authorization is held (it need not be published).\n"
  "- [x] I have read the withdrawal terms (AXN Constitution §VI, https://www.alexanarch.org/axn/constitution/#vi): a withdrawal ends current serving; the tombstone keeps the identifiers and title; the history is not rewritten.\n"
  "- [x] I have read the terms for contributions (https://www.alexanarch.org/terms/): a deposit is published, and no contribution governs the archive's own works, identifiers or records.\n"
  "- [x] I confirm the substrate disclosure is accurate\n"
  "- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
REQ = ROOT / "data/internal-deposit-requests/ontology-virus"; REQ.mkdir(parents=True, exist_ok=True)
order = ["Protocol Version", "Title", "Creator", "ORCID", "Date", "Description", "Content Type", "License", "Substrate Disclosure", "Keywords",
         "Related Identifiers", "Version", "Methodology", "Falsification Conditions"]
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{F[k]}" for k in order) + "\n\n### Body\n\n" + body.strip() + "\n" + TERMS, encoding="utf-8")
short = "The Ontology Virus"
wiki = ("The Ontology Virus: Distillation, Ontological Model Collapse, and the Provenance of Machine Judgment is a theoretical paper by Nobel Glas and "
  "Talos Morrow, with Lee Sharks as editor-aperture, deposited in the Crimson Hexagonal Archive on 2 January 2027 and published in Transactions of the "
  "Semantic Economy Institute and Machine-Mediated Reception Studies. It names ontological model collapse, the contraction of the distinctions and "
  "independent routes of correction that a fleet of machine systems can recover, and argues that it can proceed while every system in the fleet grows "
  "more capable. Its mechanism, the ontology virus, is an absence that reproduces: a distinction a teacher lacks, which its students inherit, a related "
  "evaluator rewards them for lacking, and the public record returns to later systems, so that independence of weights no longer guarantees "
  "independence of ontology. The paper extends the archive's ontological economy to the reproduction of a represented world across systems, including "
  "the distribution of repair debt and the licensing contradiction, and specifies an unexecuted diagnostic, RILL-01. The originating problem and both "
  "names are Lee Sharks's; the drafts were written with ChatGPT and Claude.")
ents = [{"subject": short, "predicate": "created_by", "object": n, "type": "work", "evidence_status": "observed"} for n in ("Nobel Glas", "Talos Morrow")] + [
        {"subject": short, "predicate": "edited_by", "object": "Lee Sharks", "type": "work", "evidence_status": "observed"},
        {"subject": short, "predicate": "published_in", "object": "Transactions of the Semantic Economy Institute", "type": "work", "evidence_status": "observed"},
        {"subject": short, "predicate": "published_in", "object": "Machine-Mediated Reception Studies", "type": "work", "evidence_status": "observed"},
        {"subject": short, "predicate": "extends", "object": "Ontological Economy", "type": "work", "evidence_status": "observed"}]
concepts = [
 {"term": "ontological model collapse", "definition": "The contraction of the distinctions, relations, admissible alternatives and independent paths of correction that a fleet of machine systems can recover, assessed within and across lineages; distinct from the distributional contraction studied as model collapse, and able to proceed while each system's capability improves. The phrase is Lee Sharks's (2 January 2027)."},
 {"term": "ontology virus", "definition": "A transmissible operative ontology that contracts independently warranted alternatives, or the independent means of their correction, in the systems it enters, through distillation, shared evaluation or the common public record. The term is Lee Sharks's (2 January 2027); no priority claim is made for it."},
 {"term": "transmissible operative ontology", "definition": "Any pattern of admissibility or salience that reproduces across systems through learning or behavioral reuse; the neutral case, of which the ontology virus is the pathogenic one."},
 {"term": "reproducing absence", "definition": "A distinction lacking in a teacher system, inherited by its students, rewarded as correct by an evaluator formed in the same organization, and written back into the public record, so that later systems lack it without any teacher."}]
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "defines_concepts": concepts,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel], "entities": ents, "entity_status": "in-session", "lexical_attested_none": True}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
print(REQ, len(body.split()), "words")
