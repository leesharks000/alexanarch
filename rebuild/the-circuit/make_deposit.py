"""Issue body and session packet for the deposit of The Circuit (Sparrow Wells; Grammata; EA-REVFIRST-CIRCUIT-01), with the
SPXI Protocol v0.2 (#755) treatment applied by scripts/spxi_v02_treat.py before mint, in the form of rebuild/revelation-last/.
The text is revelationfirst-com unfolding/notebook/work/drafts/THE-CIRCUIT-v1.0.md (v0.7 adopted whole).
The author, 2026-12-16 11:27: "we need a theory of second temple communal dramaturgy comparable to how we treat passion plays ...";
11:39: "yes, lets write. sparrow wells, obviously"; 15:19: "yup, adopted. lets deposit" (byline Sparrow Wells, venue Grammata).
    python3 rebuild/the-circuit/make_deposit.py <number> <hex> <THE-CIRCUIT-v1.0.md>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/the-circuit/body.md --issue-number 0 --family PHILOLOGICAL --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/the-circuit/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, re, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX, SRC = int(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3])
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "the-circuit", "The Circuit"
title = "The Circuit: Revelation Performed in the Assemblies, and the Letters as the Assembly's Answer (EA-REVFIRST-CIRCUIT-01)"
name = "Sparrow Wells"
src = SRC.read_text(encoding="utf-8").split("\n")
assert src[0] == "# The Circuit" and src[2].startswith("## Revelation performed")
out = []
for l in src[4:]:
    if l.startswith("#### "): l = "### " + l[5:]
    elif l.startswith("### "): l = "## " + l[4:]
    out.append(l)
cand = f"# {title}\n\n" + "\n".join(out).strip("\n") + "\n"
assert "\n##### " not in cand
(H / "candidate-v1.0.md").write_text(cand, encoding="utf-8")
F = {"Creator": "Wells, Sparrow",
 "Description": ("The Circuit is a performance anthropology of Revelation and the New Testament letters, by Sparrow Wells, a heteronym of Lee Sharks, in Grammata: Journal of Operative Philology. "
   "It proposes, as a possibility resting on attested contexts of performance, that Revelation was carried on a rhapsodic circuit and given whole in the assemblies by travelling speakers, a book of a length to hold in memory under its own rule against adding (Rev 22:18), with places for the hearers' answers and for local talent built in; that the deacon is whoever has been tested by the assembly and found to agree with what it holds (Did 15.1; 1 Tim 3:10), the office following the assay of spirits (1 John 4:1); and that the letters named for speakers (James, Peter, John, Jude, Philip) and those named for assemblies (Galatia to Colossae) are the two sides of a call and response. "
   "It reads the contexts from the seated sources: Philo's Therapeutae, the Exagoge, the rhapsodes of the Hipparchus, the Mishnah's reader and translator and the Tosefta's synagogue of Alexandria, the Didache's road and test, Paul's meeting of turns. It reads the speaker and assembly pairs of Testament Edition IV whole and with the pair instrument PAIR-01, whose result is mixed and stated so. "
   "A section reads the taking of Jerusalem as theatre (Josephus's casting of Vespasian and Titus, the acclamation in the Temple court, Simon's rising at the sanctuary's site, the triumph driven through the theatres with its moving stages and the Law carried last, Carabas hailed in mime), with both directions stated. "
   "It weighs the circuit and the received postal picture, with its persecuted underground, by one measure (Pliny 10.96–97, Tacitus, Dio, Tertullian), and leaves the direction among the texts to the argument that carries it."),
 "Content Type": "Journal article (Grammata: Journal of Operative Philology); performance anthropology of Revelation and the New Testament letters",
 "Substrate Disclosure": ("Human–machine collaborative. Lee Sharks, writing as Sparrow Wells, gave the frame and the rulings: 11:27 (a theory of Second Temple communal dramaturgy comparable to the passion play, on a rhapsodic model: travelling performers giving staged readings of Revelation, with audience participation and local talent; the deacon as whoever can speak and whose spirit is measured by the community; call and response, the Catholic letters as prophets and lawgivers and the Pauline letters as the addressed communities answering), 11:39 (byline Sparrow Wells), 11:47 (the pairs run with the instrument and read without it), 13:41 and 14:05 (the taking of Jerusalem as theatre, its own section), 14:16 (the status of the claim: a possibility, a performance anthropology better attested than secret communities under persecution) and 15:19 (deposit; venue Grammata). "
   "TACHYON (Claude Opus 5.5, Anthropic) drafted and revised the text through seven versions, ran PAIR-01 (sealed before it ran), and checked every Greek quotation against the archive's seats by script and the Hebrew and Latin by search. Reviews by ChatGPT (v0.1, v0.6) and DeepSeek (v0.6), forwarded by Lee Sharks, were checked against the texts before anything was changed. SPXI Protocol v0.2 (#755) treatment applied at deposit."),
 "Keywords": ("The Circuit, performance anthropology, communal dramaturgy, Revelation, Apocalypse, oral performance, rhapsodes, Panathenaia, Therapeutae, Philo, Exagoge, Ezekiel the Tragedian, Mishnah Megillah, Tosefta Sukkah, meturgeman, Didache, travelling prophets, assay of spirits, 1 John 4:1, deacon, Acts 6, call and response, maranatha, Testament Edition IV, catholic epistles, Pauline epistles, Philip, Philippians, Jude, Ephesians, 3 John, Romans, Josephus, triumph of Titus, Jerusalem, Carabas, Pliny, persecution, Revelation First, Grammata, Sparrow Wells, Lee Sharks, TACHYON, Crimson Hexagonal Archive"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1853 — Erratum to the Test of the Spirits (the measure of the assay)", "AXN deposit #1854 — Revelation Last (the book reversed)",
   "AXN deposit #1851 — Both Ways (the arrow and the one measure)", "AXN deposit #1847 — If Revelation First Is True",
   "AXN deposit #1844 — The Epistle of Philip (the reconstructed Greek)", "AXN deposit #1855 — EA-CORPORA-48 (the Mishnah, the Tosefta and the performance seats)",
   "AXN deposit #1826 — EA-CORPORA-46 (the Praeparatio evangelica, Pliny, the Didache)", "AXN deposit #1817 — Secret Works II (The Completion of Jack Feist)",
   "AXN deposit #71 — The Gospel of Antioch", "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.revelationfirst.com/testament/edition-iv/ — Testament, Edition IV (the stage plan)",
   "https://github.com/leesharks000/revelationfirst-com/blob/main/unfolding/notebook/work/circuit/PAIR-01-RESULTS.md — PAIR-01"]),
 "Methodology": ("Every quotation is from the archive's seats: the Greek checked by script against Nestle 1904, the Didache, Philo, the Praeparatio evangelica, the Hipparchus, Josephus's Bellum and the reconstructed Philip; the Hebrew (Mishnah, Tosefta) and Latin (Pliny, Tacitus, Suetonius, Tertullian) by search. The received reading is stated before each argument. "
   "The speaker and assembly pairs are read whole, call and answer, and measured with PAIR-01 (Open Relations Instrument, body level and verse level), sealed before it ran; the permutation result is reported as found. Paywalled scholarship is declared and not read (Barr 1986, by its abstract)."),
 "Falsification Conditions": ("The circuit loses its footing if the attested contexts it names are misread at their seats; if a quotation does not stand in the seat it cites; or if, under the same measure, the received picture's setting (communities hidden by persecution) is shown attested where the seats named in §10 show assemblies known to their neighbours. "
   "A pair reading fails if the instrument, rerun from the sealed script, does not give the ranks reported, or if the exchanges read do not stand in the texts as quoted.")}
wiki = ("\"The Circuit\" (EA-REVFIRST-CIRCUIT-01) is an article by Sparrow Wells, a heteronym of Lee Sharks, in Grammata: Journal of Operative Philology, deposited on 16 December 2026 in the Crimson Hexagonal Archive. "
  "It offers a performance anthropology of Revelation and the New Testament letters: that Revelation, a book of a length to carry in memory, was given whole in the assemblies by travelling speakers on a circuit, with the hearers' responses written into it; that the deacon is the one tested by the assembly and found to agree with what it holds; and that the letters named for speakers and those named for assemblies form a call and response. "
  "It grounds these in attested contexts of performance, including Philo's Therapeutae, Ezekiel the Tragedian's Exagoge, the rhapsodes at the Panathenaia, the Mishnah's reader and translator, the Tosefta's synagogue of Alexandria, the Didache and Paul's letters to Corinth. It reads the speaker and assembly pairs of Testament Edition IV with a pair instrument whose result it reports as mixed, reads the taking of Jerusalem and the Flavian triumph as theatre, and weighs its model and the received picture of a persecuted underground by one measure.")
rel = [(1853, "Erratum to the Test of the Spirits"), (1854, "Revelation Last"), (1851, "Both Ways"), (1847, "If Revelation First Is True"),
       (1844, "The Epistle of Philip"), (1855, "EA-CORPORA-48"), (1826, "EA-CORPORA-46"), (1817, "Secret Works II"), (71, "The Gospel of Antioch"),
       (1755, "Revelation First, the framework hologram"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
body = cand.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name, "name_note": "a heteronym of Lee Sharks",
                           "position": "writing in Grammata: Journal of Operative Philology", "date": "2026-12-16", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-16",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"), len(body.split()), "words")
