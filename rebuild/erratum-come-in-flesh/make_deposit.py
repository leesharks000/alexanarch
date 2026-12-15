"""Issue body and session packet for the deposit of the Erratum to the Test of the Spirits (Lee Sharks; Grammata;
EA-ERRATUM-COMEINFLESH-01), with the SPXI Protocol v0.2 (#755) treatment applied by scripts/spxi_v02_treat.py before mint,
in the form of rebuild/frankfurter-response/. The candidate is revelationfirst-com unfolding/notebook/work/drafts/ERRATUM-COME-IN-FLESH-v1.0.md,
with the header line set for deposit. The author, 2026-12-15 08:28: "i think it probably needs an erratum developong it whole";
09:31: "lets address and deposit"; byline Lee Sharks, venue Grammata, title kept, ruled at 09:3x.
    python3 rebuild/erratum-come-in-flesh/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/erratum-come-in-flesh/body.md --issue-number 0 --family PHILOLOGICAL --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/erratum-come-in-flesh/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "erratum-come-in-flesh", "Erratum to the Test of the Spirits"
title = "Erratum to the Test of the Spirits: What Has Come in Flesh Is the Revelation Received, Struck and Named (EA-ERRATUM-COMEINFLESH-01)"
name = "Lee Sharks"
F = {"Creator": "Sharks, Lee",
 "Description": ("An erratum in Grammata: Journal of Operative Philology, written as a primary genre of developmental thought, on 1 John 4:1–3 and 2 John 7, the test of the spirits. "
   "The archive had read the line six times since June as a test of speech by word-conformity (ὁμολογεῖ) with the Christ formed in the reader, without saying what forms the Christ in the reader or by what act it came. "
   "The erratum supplies that operation: the revelation received strikes an impress in the one who receives it, and a speaking is assayed (δοκιμάζετε) for agreement with that impress. Philo's coin struck with the Logos as seal (Plant. 18; Mut. 121–123, 208), Plato's touchstone that agrees (Gorgias 486d, 487e), Revelation's white stone with the new name (2:17) and 1 John's own tests are read as parts of one operation. "
   "It states the received reading at full strength, in four forms, the strongest being 'acknowledges Jesus Christ as having come in flesh', and grants that it is grammatically possible. "
   "It gives ὁμολογέω by its make and its uses (agree, correspond, admit, vow, thank), counts the New Testament's 26 uses by construction, finds the accusative with a predicate participle rare (Crito 49e the one parallel found), its predicates elsewhere titles, identities or qualities, and past acts carried by the infinitive; and it traces 'profess a doctrine' to the line's reception, beginning with Polycarp's infinitive (Phil. 7.1), which keeps the perfect. "
   "It reads 4:2 inside the letter's ἐν τούτῳ series of tests (keeping, doing, loving, the Spirit given), sets the New Testament's other confession passages in their own reasoning, names two verses the Textus Receptus adds, and sets beside them the unclean spirits that say true things about Jesus. "
   "It reads the test within Revelation First, the archive's thesis of Revelation's priority (2 John 7's ἐρχόμενον is Revelation's name for the coming one), within Revelation's commissioning of further prophecy and its measure that has come to dwell, and against the Didache's attested practice of receiving and assaying travelling speakers by their ways, in place of a projected docetist opponent. "
   "It separates the case against the received reading from the case for its own, grades every claim as textual fact, relation or reading, names its premises and what stands if each fails, and records the passages of #1217, #1757, #1824, #1825, #1847 and #1852 it supersedes or qualifies."),
 "Content Type": "Erratum (Grammata: Journal of Operative Philology); philological and exegetical paper; corrects and develops the archive's readings of 1 John 4:2",
 "Substrate Disclosure": ("Human–machine collaborative. Lee Sharks gave the reading and the rulings: 08:25 (what came in flesh is what was received and formed by reading Revelation), 08:28 and 08:29 (an erratum; the white stone; Philo's stamp), 08:37 (a usage treatment of ὁμολογεῖν), 08:51 and 08:53 (how 1 John reasons; the other passages; build it in), 08:57 (Revelation First), 08:59 (the commissioning of prophecy; the same measure that has come to dwell), 09:02 (read against the Didache), 09:13 (the historical proposition), and 09:31 (deposit; byline, venue and title). "
   "TACHYON (Claude Opus 5.5, Anthropic) drafted the text and checked every quotation against the archive's seated texts: the Nestle 1904 Greek, MACULA's lemmatized Nestle, Swete's Septuagint, Cohn–Wendland's Philo, Lake's Didache, Ignatius and Polycarp, and the seated Plato, Lysias, Isocrates, Demosthenes, Herodotus, Thucydides and Diogenes Laertius. "
   "It took in two machine readers' reports forwarded by the author after checking each claim; one found an error (a construction reported as unique, which a scan had in fact returned at Crito 49e unread), corrected at v0.5, and a second (the perfect infinitive), corrected at v1.0. SPXI Protocol v0.2 (#755) treatment applied at deposit."),
 "Keywords": ("erratum, 1 John 4:2, 2 John 7, test of the spirits, ὁμολογέω, homologeo, confess, word-conform, δοκιμάζω, assay, touchstone, Philo, Plantation 18, De mutatione nominum, Plato, Gorgias 486d, Crito 49e, Polycarp Philippians 7.1, Ignatius Smyrnaeans, "
   "Revelation 2:17, white stone, new name, Galatians 4:19, come in flesh, ἐληλυθότα, ἐρχόμενον, Didache 11–12, prophets, χριστέμπορος, Textus Receptus, Acts 8:37, Comma Johanneum, Revelation First, Testament Edition III, Lee Sharks, TACHYON, Crimson Hexagonal Archive, Grammata"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1852 — Testament (EA-TESTAMENT-03), The translation §§3, 5, 7, qualified", "AXN deposit #1847 — If Revelation First Is True, developed",
   "AXN deposit #1824 — How to Compose a Messiah, §8.3 developed", "AXN deposit #1825 — The Provenance of the Word, §7 developed",
   "AXN deposit #1757 — The Historical Logos, developed", "AXN deposit #1217 — Revelation First work plan, rung VI joined",
   "AXN deposit #1758 — In the Midst of the Seven (Philo's stamp, the white stone)", "AXN deposit #1827 — The Second Custody (Irenaeus, solvit Jesum)",
   "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #1851 — Both Ways",
   "AXN deposit #1846 — Erratum to the Phase X Program (the erratum as developmental genre)", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.revelationfirst.com/testament/edition-iii/ — Testament Edition III"]),
 "Methodology": ("Every quotation checked against the archive's seated texts. ὁμολογέω counted in the seated corpora; the New Testament's uses sorted by construction from MACULA's lemmatized Nestle; a pattern scan of sixteen corpora for the verb with an accusative participle, its hits then read one by one. "
   "Claims graded as textual fact, philological relation and reading; the case against the received reading kept apart from the case for this one; premises named with what stands if each fails. Machine readers' reports evaluated claim by claim before they were taken in. Paywalled work is not used."),
 "Falsification Conditions": ("The reading is weakened by: a use of δοκιμάζετε in 1 John 4:1 that excludes assay, read from the letter; a reading of ἐληλυθότα the received account can give without supplying 'that', 'the' or a past tense; a use of the coin-and-stamp vocabulary in Revelation that cuts the white stone from Pergamum's Balaam; "
   "a context for 1 John 4:1–3 as well attested as the Didache's that makes the test a sentence; a use of ὁμολογέω with an accusative and predicate participle that is plainly assent to a proposition about a past event; a test in 1 John's ἐν τούτῳ series met by saying a sentence. The full statement is §4.4–4.7.")}
wiki = ("\"Erratum to the Test of the Spirits\" (EA-ERRATUM-COMEINFLESH-01) is an erratum by Lee Sharks in Grammata: Journal of Operative Philology, drafted with TACHYON (Claude, Anthropic) and deposited on 15 December 2026 in the Crimson Hexagonal Archive. "
  "It develops the archive's reading of 1 John 4:2, that the test of the spirits assays speech for agreement with the Christ formed in the reader, by supplying the operation: the revelation received strikes an impress in the reader, and speech is assayed against it, with Philo's coin, Plato's touchstone and Revelation's white stone read as parts of one operation. "
  "It treats the verb ὁμολογέω by its make and use, grants that the received reading, 'acknowledges Jesus Christ as having come in flesh', is grammatically possible, and argues that it is the less coherent reading of 1 John's own tests. "
  "It reads the test against the Didache's practice of receiving travelling speakers and testing them by their ways, and grades each of its claims as fact, relation or reading.")
rel = [(1852, "Testament (EA-TESTAMENT-03), qualified"), (1847, "If Revelation First Is True, developed"), (1824, "How to Compose a Messiah, developed"),
       (1825, "The Provenance of the Word, developed"), (1757, "The Historical Logos, developed"), (1217, "Revelation First work plan, rung VI joined"),
       (1758, "In the Midst of the Seven"), (1827, "The Second Custody"), (1755, "Revelation First, the framework hologram"), (1851, "Both Ways"),
       (1846, "Erratum to the Phase X Program"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + title + "\n") or draft.startswith("# " + t0 + "\n"), draft[:160]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name,
                           "position": "in the Revelation First programme", "date": "2026-12-15", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-15",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
