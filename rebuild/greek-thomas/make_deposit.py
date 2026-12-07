"""Issue body and session packet for the deposit of The Greek Thomas (TACHYON; EA-REVFIRST-GTH-01), with the SPXI Protocol v0.2 (#755)
treatment applied by scripts/spxi_v02_treat.py before mint. The author, 2026-12-07: "yes standalone works" (13:54); "ready to deposit
thomas?" (14:15). The 116 units of the facing text are protected (given whole, no section anchors inside them); the anchors and kernels
go on the frame sections only.
    python3 rebuild/greek-thomas/prepare_candidate.py
    python3 rebuild/greek-thomas/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/the-greek-thomas/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/the-greek-thomas/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "the-greek-thomas", "The Greek Thomas"
title = "The Greek Thomas: A Reconstruction of the Greek Version of the Gospel of Thomas, with Facing English (EA-REVFIRST-GTH-01)"
F = {"Creator": "TACHYON (Claude/Anthropic)",
 "Description": ("A readable Greek text of the Gospel of Thomas, reconstructed as the Greek version known from three papyri of about 200-250 (P.Oxy. 654, 1 and 655), with a facing English translation and an apparatus. "
   "Where the papyri survive the text is theirs: every editorial restoration in DCLP's edition was enumerated and checked against the Coptic copy (NHC II,2, Coptic SCRIPTORIUM): of 166 bracket groups, 81 restorations carry content, 71 are supported by the Coptic, 7 complete clauses the Coptic lacks, 2 meet Coptic silence and 1 is overruled (logion 7). "
   "Where the papyri break off or are lost (93 logia, and the lost parts of 26, 28, 29, 33 and 37), the Greek is composed from the Coptic by stated rules: pairs attested in the papyri first, Greek loans kept, content words from a sealed root layer, particles and syntax by Greek grammar, the Coptic's wording over canonical parallels, and Coptic asyndeton given kai as the papyri give it. Every logion is marked P, P+C or C. "
   "The root layer was built by sealed runs that are reported with their failures (GTH-01 failed its recall and loan tests; GTH-02 held recall at 0.421), and no root rests on the copyrighted Sahidic New Testament used as a check. "
   "The English translates the reconstructed Greek, not the Coptic, in the register of the Gospel of Antioch, and borrows no other translation's wording. "
   "The reconstruction makes no claim about the language in which Thomas was first composed; the apparatus keeps a direction log and reads it: one feature leans, on arrangement only (the Coptic-only catchword that places 77b), and the asymmetry of the search is stated."),
 "Content Type": "Reconstruction; critical text with facing translation and apparatus",
 "Substrate Disclosure": ("Machine-authored (TACHYON mantle; Claude Opus 5.5, Anthropic). Byline at the author's ruling, 7 December 2026: TACHYON executed the whole stack from conceptualization and methods to composition. "
   "Claude designed the pipeline, sealed and ran the instruments, re-derived the NT-backoff roots, checked every restoration against the Coptic, composed the Greek no papyrus carries, did both read-throughs, and wrote the English and the apparatus. "
   "Lee Sharks identified the need within the Revelation First and alexanarch research programme, supplied the method notes (the papyri's restored letters count; the algorithm is built from the existing Greek fragments), made the rulings (sources, licence, framing, byline, logion 61), and wrote the Gospel of Antioch, the English's style layer; his part is recorded as a method note, not a byline. "
   "One review: ChatGPT read the English and found an error at logion 35, corrected; no Coptologist or papyrologist has reviewed the Greek. SPXI-TLP v3.0 (#1818) layers 1-4; SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("The Greek Thomas, Gospel of Thomas, Greek Gospel of Thomas, Gospel of Thomas reconstruction, retroversion, P.Oxy. 654, P.Oxy. 1, P.Oxy. 655, Oxyrhynchus logia, Nag Hammadi Codex II, NHC II,2, Coptic Thomas, sayings of Jesus, logia, "
   "papyrus restorations, DCLP, Coptic SCRIPTORIUM, facing translation, Gospel of Antioch, language of composition, Revelation First, TACHYON, Claude, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #1821 — Be Passersby, the Gospel of Thomas from extant sources",
   "AXN deposit #71 — The Gospel of Antioch, the English's style layer", "AXN deposit #1834 — The Unwarranted Arrow: relation is not direction",
   "AXN deposit #1522 — EA-CORPORA-01, where NHC II,2 is seated", "AXN deposit #1531 — EA-CORPORA-02, where P.Oxy. 654, 1 and 655 are seated",
   "AXN deposit #1818 — SPXI-TLP v3.0", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.alexanarch.org/files/EA-REVFIRST-GTH-01/archive/ — the working files and their manifest (revelationfirst-com b7c8736cd0d7)"]),
 "Methodology": ("Restorations: every bracket group in DCLP's P.Oxy. 654, 1 and 655 enumerated and classed against NHC II,2 as supported, space-filled or overruled; divergences recorded, not harmonized. "
   "Root layer: tiers sealed before each run (papyrus; Thomas's own correspondences learned by competitive linking over aligned papyrus spans; loans; Dice backoff over the Sahidic OT aligned with Swete), measured by leave-one-saying-out recall, loan fidelity and placement controls; the NT backoff re-derived from the Coptic and corrected by sense (GTH-03 steps 1-2). "
   "Composition by seven stated rules and an order of authority; two read-throughs, against the Coptic and as Greek. Paywalled work is not used."),
 "Falsification Conditions": ("A P unit fails if its letters or restorations are misreported against DCLP; a restoration's class fails if the Coptic, read at the place, gives other than the class says; "
   "a composed logion fails where its Greek renders a Coptic word or construction other than the Coptic has it, or where an attested pair is not followed; the direction reading fails if a Greek-only feature is found in the papyrus units, or a new Greek witness contradicts the composed text.")}
wiki = ("\"The Greek Thomas: A Reconstruction of the Greek Version of the Gospel of Thomas, with Facing English\" (EA-REVFIRST-GTH-01) is a reconstruction by TACHYON (Claude, Anthropic), with a method note by Lee Sharks, deposited on 7 December 2026 in the Crimson Hexagonal Archive. "
  "It gives a readable Greek text of the Gospel of Thomas: where the three Greek papyri from Oxyrhynchus survive, their text, with each editorial restoration checked against the Coptic; elsewhere, Greek composed from the Coptic copy of Nag Hammadi Codex II by stated rules, with every saying marked by its source. "
  "A facing English translation is made from the Greek, and an apparatus records the sealed computational runs that built the word layer, the rules, the author's rulings and the working files. The work makes no claim about the language in which Thomas was first composed.")
rel = [(1755, "Revelation First"), (1821, "Be Passersby, the Gospel of Thomas from extant sources"), (71, "The Gospel of Antioch, the English's style layer"),
       (1834, "The Unwarranted Arrow"), (1522, "EA-CORPORA-01, NHC II,2 seated"), (1531, "EA-CORPORA-02, the Greek papyri seated"), (1818, "SPXI-TLP v3.0"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
L = body.rstrip("\n").split("\n")
a = L.index("## Prologue"); b = L.index("## Apparatus: how the reconstruction was made") - 2   # the 116 units, given whole
assert L[b] == "---", L[b]
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": "TACHYON",
                           "name_note": "Claude, Anthropic; method note by Lee Sharks, whose ORCID the archive carries",
                           "position": "in the Revelation First programme", "date": "2026-12-07", "registry": reg, "protected": [(a, b)]})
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
