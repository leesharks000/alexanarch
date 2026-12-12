"""Issue body and session packet for the deposit of The Epistle of Philip (TACHYON; EA-REVFIRST-PHILIP-01), with the SPXI Protocol v0.2
(#755) treatment applied by scripts/spxi_v02_treat.py before mint, in the form of rebuild/greek-thomas/make_deposit.py. The author,
2026-12-12 04:24: "lets address and deposit... and to revfirst as well." Parts 4 and 5 (the letter, unit by unit, and the English in the
voice of Antioch) are protected: given whole, no section anchors inside them.
    python3 rebuild/epistle-of-philip/prepare_candidate.py
    python3 rebuild/epistle-of-philip/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/the-epistle-of-philip/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/the-epistle-of-philip/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "the-epistle-of-philip", "The Epistle of Philip"
title = "The Epistle of Philip: The Greek Reconstructed from the Coptic of NHC II,3, with Its Epistolary Frame — A Critical Edition with Facing English (EA-REVFIRST-PHILIP-01)"
F = {"Creator": "TACHYON (Claude/Anthropic)",
 "Description": ("A critical edition of the Greek of the text transmitted in Coptic as the third tractate of Nag Hammadi Codex II (NHC II,3), whose end-title calls it the Gospel according to Philip, read as the Epistle of Philip: the eastern letter that answers Philadelphia (Rev 3:7-13), on the working supposition of The Unfinished Original (#1842) that seven named letters faced east and that Philip's was one. It is a speculative reconstruction, marked as one throughout. "
   "The received reading is stated first and in full: a third-century Valentinian anthology, extant only in Coptic, its units loosely joined, with no sender, addressees or frame. "
   "The Greek of all 97 units is reconstructed from the Coptic in marked layers: the Greek words the Coptic itself carries (971), Greek read off the Coptic (5,740), words chosen by a stated order of sources (rule R, 109, audited), joins made under the epistle reading (rule E, 11, audited), received restorations (224) and fills (320), each choice and fill with its reasoning in the unit's note. "
   "The lost epistolary frame (prescript, a closing with a greeting from Hierapolis, colophon) is reconstructed from the operations the six other eastern letters perform on their churches. A facing English is given, and a second English in the voice of The Gospel of Antioch (#71). "
   "Six sealed tests are reported with their limits and failures. The surviving body does not single out Philadelphia among the seven letters, and the same score recovers no eastern letter's assigned church, though it finds known literary dependence (2 Peter-Jude, Colossians-Ephesians) every time. The frame's closing operations lean to their assigned churches (p about 0.08) and its openings do not. "
   "By measured language and theme the body stands away from Paul, nearest John's Gospel in vocabulary and the Apostolic Fathers and Catholic letters in theme. The letter's voice (a sender's I, an addressee's you, a shared we, exhortation, sayings cited) stands in the units' own Coptic; the joins add continuity, not the voice. Two machine readers' reports are recorded and answered."),
 "Content Type": "Reconstruction; critical edition with facing translation, a second translation and apparatus",
 "Substrate Disclosure": ("Machine-authored (TACHYON mantle; Claude Opus 5.5, Anthropic). Byline as for The Greek Thomas (#1835), where the author ruled on 7 December 2026 that TACHYON go on a reconstruction whose whole stack it executes. "
   "Claude read the Coptic unit by unit, composed the Greek and its fills, built the layer markers, audited rules R and E, reconstructed the frame from the six eastern letters, wrote both Englishes, the notes and the apparatus, and designed, sealed and ran the six tests. "
   "Lee Sharks supplied the hypothesis the edition reads under (seven named letters facing east, Philip's one of them, 8 December 2026), the instruction to reconstruct the Greek with its epistolary frame by the logic of a Revelation transform on the eastern front (10 December), rule E and its aim, the Antioch voice, the question of Catholic or Pauline company, and the edition's name (12 December); he wrote The Gospel of Antioch, the second English's style layer. "
   "Two machine readers' reports on each of two versions (DeepSeek and ChatGPT), pasted by the author, were checked claim by claim and taken in where they held; no Coptologist has reviewed the Greek. "
   "The Coptic is quoted from Konvicka's transcription (seated in EA-CORPORA-02, #1531), which carries GPL-2.0 on its transcription layer; the reconstruction, translations and apparatus are CC BY 4.0. SPXI-TLP v3.0 (#1818) layers 1-4; SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("The Epistle of Philip, Gospel of Philip, NHC II,3, Nag Hammadi Codex II, Coptic, Greek reconstruction, retroversion, critical edition, Philadelphia, Revelation 3:7-13, seven churches, Catholic epistles, eastern letters, "
   "epistolary frame, Hierapolis, Polycrates, Valentinian, bridal chamber, Gospel of Antioch, facing translation, The Unfinished Original, Revelation First, TACHYON, Claude, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1842 — The Unfinished Original, where Philip's place on the eastern front is set out", "AXN deposit #1843 — The Unfinished Original: the face from the seat",
   "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #1835 — The Greek Thomas, the reconstruction this one follows in form",
   "AXN deposit #71 — The Gospel of Antioch, the second English's style layer", "AXN deposit #1834 — The Unwarranted Arrow: relation is not direction",
   "AXN deposit #1839 — Does the Way We Read the Epistles Make Sense?", "AXN deposit #1531 — EA-CORPORA-02, where NHC II,3 is seated",
   "AXN deposit #1818 — SPXI-TLP v3.0", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.alexanarch.org/files/EA-REVFIRST-PHILIP-01/archive/ — the working files and their manifest (revelationfirst-com 5c47ba3e498b)",
   "https://www.revelationfirst.com/the-epistle-of-philip/ — the edition on the programme's site"]),
 "Methodology": ("Witness: NHC II,3 in Konvicka's transcription (seated, GPL-2.0), divided into 97 units by its paragraph signs; the printed editions' saying numbers are not used. "
   "Greek: loanwords kept as the Coptic carries them (matched by letter with vowel-spelling folding); content words read off the Coptic; where the Coptic admits more than one Greek word, rule R takes the first source that uses one admissible word in the unit's sense, in the order Philadelphia, the eastern letters, Revelation (its seven letters first), audited in a table; rule E joins units where the sense runs on, marked and audited; received restorations in brackets; fills in double brackets with grade and reasoning, never counted as evidence. "
   "The frame by eight operations read off the six eastern letters against their churches. Tests sealed by commit before running and calibrated on known relations: PHIL-REL-01, 01b, 01c; OPS-01; CATH-01 to 03; E-AUDIT-01. Paywalled work is not used."),
 "Falsification Conditions": ("A unit's Greek fails where it renders a Coptic word or construction other than the Coptic has it, or where a witnessed Greek word is misreported against the transcription; a rule-R choice fails where the audited order of sources gives another word; a join fails where its note claims a run-on the Coptic does not carry; "
   "the frame fails as a reconstruction where an operation it applies is not performed by the eastern letters it cites. The reading as Philadelphia's letter is weakened by an instrument, calibrated on known letter-church relations, that places the body on another church; the epistolary reading by a Greek witness that sets the units apart as headed excerpts.")}
wiki = ("\"The Epistle of Philip: The Greek Reconstructed from the Coptic of NHC II,3, with Its Epistolary Frame\" (EA-REVFIRST-PHILIP-01) is a speculative critical edition by TACHYON (Claude, Anthropic), at the direction of Lee Sharks, deposited on 12 December 2026 in the Crimson Hexagonal Archive. "
  "It reads the text that Nag Hammadi Codex II calls the Gospel according to Philip, usually taken as a Valentinian anthology, as a letter: the lost eastern letter that, in Lee Sharks's The Unfinished Original, answers the letter to Philadelphia in the Book of Revelation. "
  "It reconstructs a Greek text from the Coptic, marking which words the Coptic itself carries, which are read off it, which were chosen or joined by stated rules and which were filled, and it reconstructs the letter's missing greeting and closing from the other eastern letters of the New Testament. "
  "Two English translations accompany the Greek, one in the voice of The Gospel of Antioch. The edition reports six sealed computational tests, including those that do not support its reading.")
rel = [(1842, "The Unfinished Original, where Philip's place is set out"), (1843, "The Unfinished Original: the face from the seat"), (1755, "Revelation First"),
       (1835, "The Greek Thomas, the reconstruction this one follows in form"), (71, "The Gospel of Antioch, the second English's style layer"), (1834, "The Unwarranted Arrow"),
       (1839, "Does the Way We Read the Epistles Make Sense?"), (1531, "EA-CORPORA-02, NHC II,3 seated"), (1818, "SPXI-TLP v3.0"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
L = body.rstrip("\n").split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## Part 4. ")); b = next(i for i, l in enumerate(L) if l.startswith("## Part 6. "))
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": "TACHYON",
                           "name_note": "Claude, Anthropic; at the direction of Lee Sharks, whose ORCID the archive carries",
                           "position": "in the Revelation First programme", "date": "2026-12-12", "registry": reg, "protected": [(a + 1, b)]})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "Date": "2026-12-12",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
