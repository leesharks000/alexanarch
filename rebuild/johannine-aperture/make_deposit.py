"""Issue body and session packet for the deposit of The Johannine Aperture (Lee Sharks; EA-REVFIRST-JOHN-01), with the SPXI Protocol v0.2 (#755)
treatment applied by scripts/spxi_v02_treat.py before mint. The author's word, 2026-12-06 14:41: "big pass. then lets spxi treat and deposit".
Minted as #1833, after #1832 is live (the capability gate); The Unwarranted Arrow follows as #1834, the sequence capstone (author, 2026-12-06 16:04: "john should go before the arrow with methods as the sequence capstone").
    python3 rebuild/johannine-aperture/prepare_candidate.py
    python3 rebuild/johannine-aperture/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/the-johannine-aperture/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/the-johannine-aperture/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "the-johannine-aperture", "The Johannine Aperture"
title = "The Johannine Aperture: How to Write the Gospel of John from Revelation (EA-REVFIRST-JOHN-01)"
name, position = "Lee Sharks", "in the Revelation First programme"
F = {"Creator": "Sharks, Lee",
 "Description": ("A construction paper on the model of How to Write Matthew from Revelation (#1812): a procedure that writes the Gospel of John from the Book of Revelation, with the Gospel of Thomas open as the position John answers, the Synoptic Gospels (Mark at least) as the narrative source, and the Septuagint, Philo and the Dead Sea Scrolls open as layers at Revelation's places. "
   "Its centre is one transform walked in full: John 1:6-42 against Revelation 1:9-2:17, the lens flicker, in which the voice behind the seer that says 'I am the first' becomes the one behind John who 'was first', and speech, sight and naming pass from John to Jesus at 1:37-38; the flicker is followed through the Gospel (3:22-30, 5:33-36, 10:40-42) to its close in chapter 21. "
   "Eighty-three rows in nine units, chapters 1 to 21, each with Revelation's configuration, the operator (KEEP, EXCHANGE, INVERT, TURN, REALIZE, EMBODY, SIGN, GLOSS, HAPPEN, LIKEN, FORETELL, REVERSE, GENESIS) and a class: 57 generable from Revelation, 5 Synoptic analogues, 18 Synoptic-assisted, 3 Synoptic-required (Mark's healing word at 5:8, the nard and the three hundred denarii, the intercalation of Peter's denials marked by the warming at the fire). The derivation reaches 263 of 879 verses. "
   "The field (Gardner-Smith, Dodd, Borgen, Anderson; Neirynck, North, John's Transformation of Mark; Dionysius of Alexandria, Weiss, Schuessler Fiorenza, Frey, Smalley; Riley, DeConick, Skinner, Dunderberg) is brought into the argument. The paper takes the position that John was written after the Synoptics, with Revelation as the source of its architecture, and argues from the flicker that the Gospel narrates a relation Revelation presents as already constituted. Sealed tests and blind second readings are reported with their failures."),
 "Content Type": "Construction paper; generative grammar",
 "Substrate Disclosure": ("AI-assisted (substrate). The programme, the hypothesis and its revision, the frame of the lens flicker (#1217, in the author's words since June 2026), the correction that the flicker is directional, the position taken and the rulings are Lee Sharks's, given in session on 6 December 2026 and quoted with their times. "
   "Drafted by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's direction, v0.1-v0.5, every Greek locus checked in the archive's seats; blind second readers were fresh model instances given sealed packets. Reviews of v0.2 and v0.4 (LABOR, ChatGPT; PRAXIS, DeepSeek) were checked point by point before use; what was not taken is recorded. "
   "The Crimson Hexagonal Archive is credited as contributor. SPXI-TLP v3.0 (#1818) layers 1-4 for training-layer survival; SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("The Johannine Aperture, Gospel of John, Book of Revelation, Revelation First, lens flicker, John the Baptist, aperture, How to Write John from Revelation, generative grammar, Synoptic problem, John and the Synoptics, John and Mark, Gospel of Thomas, Doubting Thomas, Dionysius of Alexandria, Johannine corpus, realized eschatology, Logos, Philo of Alexandria, "
   "Dead Sea Scrolls, Septuagint, GENESIS operator, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1812 — How to Write Matthew from Revelation, the model", "AXN deposit #1832 — the relations hologram, v2.0", "AXN deposit #1813 — the relations hologram, v1.0 and v1.1",
   "AXN deposit #1217 — the lens flicker, in the Revelation First work plan", "AXN deposit #1216 — the work plan, v1.2", "AXN deposit #1755 — Revelation First, the framework hologram",
   "AXN deposit #1823 — Erasing the Reader: How to Write Paul from Revelation", "AXN deposit #1821 — Be Passersby, the Gospel of Thomas from extant sources", "AXN deposit #1830 — What If the Synoptic Problem Is Completely Made Up?",
   "AXN deposit #1818 — SPXI-TLP v3.0", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.alexanarch.org/files/EA-REVFIRST-JOHN-01/archive/ — the working files and their manifest (revelationfirst-com 4f57b9b2f536)"]),
 "Methodology": ("A generation procedure on the model of #1812: Revelation read as relations with their bearers; parameters, operators and composed operators stated; each member of John classed by what generating it needs, with a strict definition of Synoptic-required. Every Greek locus read in Nestle 1904; layers read in Swete and Philo as repaired. "
   "Blind second readers under sealed rules (SEAL-BLIND-READERS.md); sealed instruments run and kept whether they hold or fail (APERTURE-01, -02). Directional and symmetric findings are sorted before the histories are weighed. Paywalled work is cited by its published thesis."),
 "Falsification Conditions": ("A row fails if its loci, read in the seat, do not carry the members it names; the flicker as directional fails if a sealed reader, not told the hypothesis, finds the Gospel's narrative to presuppose only a genre difference and not Revelation's configuration (V.5); the position fails if a member classed Synoptic-required is generated from Revelation, Thomas or a layer by a stated operator, or if John's marked corrections are shown to hold objects Revelation holds.")}
wiki = ("\"The Johannine Aperture: How to Write the Gospel of John from Revelation\" (EA-REVFIRST-JOHN-01) is a construction paper by Lee Sharks, deposited on 6 December 2026 in the Crimson Hexagonal Archive. "
  "On the model of the author's How to Write Matthew from Revelation, it sets out a procedure that writes the Gospel of John from the Book of Revelation, chapter by chapter, using the Gospel of Thomas, the Greek Old Testament, Philo and the Dead Sea Scrolls as further sources and the Synoptic Gospels for the narrative details. "
  "Its central reading concerns the opening of John: the voice that speaks behind the seer of Revelation and calls itself the first becomes, in the Gospel, the one who comes after John the Baptist and was before him, and speech, sight and naming pass from John to Jesus within a few verses. It argues that John was written after the Synoptic Gospels, Mark at least, and that its architecture comes from Revelation.")
rel = [(1812, "How to Write Matthew from Revelation, the model"), (1832, "the relations hologram, v2.0"), (1813, "the relations hologram, v1.0 and v1.1"), (1217, "the lens flicker"), (1216, "the work plan, v1.2"), (1755, "Revelation First"),
       (1823, "Erasing the Reader"), (1821, "Be Passersby"), (1830, "What If the Synoptic Problem Is Completely Made Up?"), (1818, "SPXI-TLP v3.0"), (755, "SPXI Protocol v0.2")]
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
