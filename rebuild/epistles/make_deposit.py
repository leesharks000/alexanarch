"""Issue body and session packet for the deposit of Does the Way We Read the Epistles Make Sense? (Lee Sharks; Grammata;
EA-REVFIRST-EPISTLES-01), with the SPXI Protocol v0.2 (#755) treatment applied by scripts/spxi_v02_treat.py before mint, in the form of
rebuild/nt-not-christian/. The candidate is revelationfirst-com unfolding/notebook/work/custody/paper/DOES-THE-WAY-WE-READ-THE-EPISTLES-MAKE-SENSE-v1.0.md.
The author, 2026-12-10 12:15: "lets close any remaining gaps and prepare for deposit"; 12:16: "lee sharks for byline"; 12:30: "and deposit."
    python3 rebuild/epistles/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/does-the-way-we-read-the-epistles-make-sense/body.md --issue-number 0 --family PHILOLOGICAL --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/does-the-way-we-read-the-epistles-make-sense/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "does-the-way-we-read-the-epistles-make-sense", "Does the Way We Read the Epistles Make Sense?"
title = "Does the Way We Read the Epistles Make Sense? (EA-REVFIRST-EPISTLES-01)"
name = "Lee Sharks"
F = {"Creator": "Sharks, Lee",
 "Description": ("A paper in Grammata: Journal of Operative Philology, in the Revelation First programme. Revelation last is a reading: produced, and actively maintained, because on the surface of the texts it does not make sense. "
   "The letters are made by reading. Paul's prose is a tissue of rewritten Septuagint, traced here through the whole of Galatians (145 of 149 verses inside recomposed units, at least 76 borrowings), and no reader denies him his books when he treats Abraham or the Psalms. "
   "A census of every revelation in the twenty-one letters (32 loci) finds the allowance withdrawn at the one word that names the book, ἀποκάλυψις, though the sentences set revelation beside writing, scripture and reading, and Galatians names Revelation's first words, Ἀποκάλυψις Ἰησοῦ Χριστοῦ, as the means of its gospel inside an opening that runs Revelation's opening, doxology included. "
   "A sealed comparison measures the separation in one standard reader, Alford's Greek Testament. Acts narrates the letters as the Gospels narrate Revelation, historicizing reverse allegory, and supplies both the experience read back into Galatians and the chronology that fixes the order. "
   "The asymmetry has a second end: Revelation is granted the scriptures and withheld the letters. Removed at both ends, it leaves Revelation first, a book in largely its present form that commands its own realization, as the simplest account: it develops the forms from visible antecedents (Daniel's encyclical, the edicts and oracles, Zechariah, Philo) and the letters adapt them disparately. "
   "The cosmic Christ of 1:13–18 cannot be drawn from the letters and gospels; the chronology, read by class of evidence, does not decide the order; the paper reports what its instruments could and could not measure."),
 "Content Type": "Journal article (Grammata: Journal of Operative Philology); philological argument",
 "Substrate Disclosure": ("AI-assisted (substrate). The thesis (Revelation last as a produced and maintained reading; the asymmetry built at both ends; the removal of visible making as what makes the texts Christian property; Acts as historicizing reverse allegory; the two accounts; two corpora on the late reading and two movements of one on the first; the cosmic Christ; the outline that commands its own realization), the title and the rulings are Lee Sharks's, given in session on 10 December 2026 and recorded with their times in the custody notebook (§§5.19ch–5.19di). "
   "Drafted in session by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's direction; every Greek locus read in the archive's seats; the Alford control sealed by hash before it ran; instruments that could not see what is granted (string-matching strata, a keyword control) are kept as record and given no weight, at the author's ruling. "
   "Reviews by ChatGPT, DeepSeek and Gemini were checked point by point before use; what was not taken is recorded. The Crimson Hexagonal Archive is credited as contributor. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("Does the Way We Read the Epistles Make Sense?, Revelation First, Revelation, Pauline epistles, Galatians 1:12, ἀποκάλυψις Ἰησοῦ Χριστοῦ, citation by first line, incipit, recomposition, Septuagint, reading mediation, "
   "Acts, historicizing reverse allegory, Gallio inscription, Irenaeus, Nero, chronology, Alford, Frankfurter, the seven letters, epistolary genre, Daniel's encyclical, Muratorian Fragment, cosmic Christ, son of man, Ancient of Days, "
   "Jerusalem above, Colossians, Laodicea, Philo, provenance erasure, Toni Morrison, rich ore, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1735 — Revelation First: Literary Genealogy and the Missing Ancestors of the Epistles, the companion paper",
   "AXN deposit #1823 — Erasing the Reader: How to Write Paul from Revelation", "AXN deposit #1837 — Erratum to Erasing the Reader: the citation is by first line",
   "AXN deposit #1820 — He Was Seen (Irenaeus)", "AXN deposit #1812 — How to Write Matthew from Revelation", "AXN deposit #1821 — Be Passersby (Thomas)",
   "AXN deposit #1833 — The Johannine Aperture", "AXN deposit #1758 — In the Midst of the Seven (Philo)", "AXN deposit #1770 — Who Speaks for the Classics (Morrison's rich ore)",
   "AXN deposit #1838 — Wake Up or Go Back to Sleep", "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #755 — SPXI Protocol v0.2",
   "https://www.revelationfirst.com/does-the-way-we-read-the-epistles-make-sense/ — the paper on its own page",
   "https://www.revelationfirst.com/unfolding/notebook/work/custody/ — the custody notebook and every file the paper names"]),
 "Methodology": ("A census of every ἀποκάλυψις locus in the twenty-one letters (MACULA, Nestle 1904); a reading trace of Galatians at the level of recomposed units and of borrowings; an inventory of rare items shared by Revelation and one letter, each read in both verses and checked against the Septuagint (Swete); "
   "a comparison in one reader (Alford) under a design sealed by hash before any note was read; a reading of the Septuagint's letters as the genre the standing account assumes; lemma co-occurrence checks for the features of Revelation 1:13–18 and for the citation formulae. "
   "Every Greek locus is read at its seat. Paywalled work is declared, not pursued."),
 "Falsification Conditions": ("A locus fails if the seated text does not say what it is reported to say. The census fails if an ἀποκάλυψις locus was omitted or miscoded; the Galatians trace fails at any unit whose named source does not supply its organization. "
   "The comparison fails if Alford's notes at the coded loci do not read as coded. The cosmic-Christ argument fails if the features of Revelation 1:13–18 are shown in the letters or gospels as a figure. "
   "The chronological argument fails if a witness independent of the narrative of Acts dates a Pauline letter. The general claim fails if the configurations of §7.5a are better explained, detail by detail, in the late direction.")}
wiki = ("\"Does the Way We Read the Epistles Make Sense?\" (EA-REVFIRST-EPISTLES-01) is a paper by Lee Sharks in Grammata: Journal of Operative Philology, deposited on 10 December 2026 in the Crimson Hexagonal Archive as part of the Revelation First programme. "
  "It argues that the standard account placing the Book of Revelation after the letters of Paul is a reading that has to be maintained, because the texts do not support it on their surface. "
  "Paul's letters are widely read as rewritings of the Greek scriptures, but where Paul uses the word for revelation, apokalypsis, readers take him to mean a private experience rather than a text; the paper argues that at Galatians 1:12 he names Revelation by its first words. "
  "It traces the experience reading to Acts, finds the same separation in Alford's commentary, and argues that once Revelation is allowed to have read the scriptures and to have been read by the letters, the simplest account is that Revelation came first and the letters adapted its forms.")
rel = [(1735, "Revelation First: Literary Genealogy and the Missing Ancestors of the Epistles, companion paper; its §II price restated by remediation note"),
       (1823, "Erasing the Reader, Galatians 1:12"), (1837, "Erratum to Erasing the Reader, the citation by first line"), (1820, "He Was Seen, Irenaeus not evidence for the date"),
       (1812, "How to Write Matthew from Revelation"), (1821, "Be Passersby"), (1833, "The Johannine Aperture"), (1758, "In the Midst of the Seven, Philo's lampstand"),
       (1770, "Who Speaks for the Classics, Morrison's rich ore"), (1838, "Wake Up or Go Back to Sleep"), (1755, "Revelation First, the framework hologram"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name,
                           "position": "in the Revelation First programme", "date": "2026-12-10", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-10",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
