"""Issue body and session packet for the deposit of Depart from Me: New Testament Criticism and the Account It Cannot Leave
(EA-TSE-DEPART-01), with the SPXI Protocol v0.2 treatment (#755) applied by scripts/spxi_v02_treat.py before mint (the pattern of
rebuild/messiah-provenance/). The author's word, 2026-12-04 15:12: "lets close remaining gaps on depart. decent, careful pass through.
then spxi treat and deposit". Venue, 14:09: "to be prepared for transactions on substrate engineering in partnership with university
moon base media lab". Byline as the v1.0 draft carries it: Lee Sharks and Talos Morrow (University Moon Base Media Lab).
    python3 rebuild/depart-from-me/prepare_candidate.py
    python3 rebuild/depart-from-me/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/depart-from-me/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/depart-from-me/packet.json
    python3 rebuild/depart-from-me/attach_supplementary.py <number>   (its own commit)"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "depart-from-me", "Depart from Me"
title = "Depart from Me: New Testament Criticism and the Account It Cannot Leave (EA-TSE-DEPART-01)"
name, position = "Lee Sharks and Talos Morrow", "prepared for Transactions on Substrate Engineering with the University Moon Base Media Lab"
NB = "https://www.alexanarch.org/data/attachments/ea-tse-depart-01/DEPART-CENSUS-NOTEBOOK-v0.48.md"
F = {"Creator": "Sharks, Lee; Morrow, Talos",
 "Description": ("The fourth station of the combined audit, after Classical Receptions Journal (#1770), Ancient Philosophy (#1773) and Classical Philology (#1783), and the cumulative one; prepared for Transactions on Substrate Engineering in partnership with the University Moon Base Media Lab. Lee Sharks, with Talos Morrow's threshold specification at section 5. "
   "It begins from two letters to the editor of the Journal for the Study of the New Testament (24 July and 27 August 2026), which asked whether the journal would consider Revelation First and asked for access on account of illness, and which had no reply; it reads the absence of a record and makes no claim about the editor's reasons. "
   "It reads the founding of the account of how the New Testament's books were made (1835–1924, Lachmann to Holtzmann) in the founders' own texts, as conversion: statements that entered on assertion and on the agreement of researchers. It measures five desks (JSNT, New Testament Studies, Novum Testamentum, ZNW, JBL) and the field's response to the Nag Hammadi library, the Dead Sea Scrolls and computation: the desks update where an update costs the account nothing, and in 191 years no challenge recorded at the desks has displaced it. "
   "Talos Morrow's section states the hysteresis formally: consent counts as warrant for the account that holds it and as a bar for a rival, so the same instrument lowers the threshold for entry and raises the threshold for exit; it gives five exit conditions that ask the field to accept no rival account. "
   "Section 6 follows, by public instruments, how the settled inference comes to command salaries, offices and desks, after Who Benefits from Bad Inference? (#1802), with no dollar value claimed and no individual's career traced, and with the book's own line between the worker's wage (Luke 10.7) and the purchased authority to confer (Acts 8.19–20). Section 7 reads the field's operations against Revelation's account of the beast and of the counter-architecture, and closes on the author's ruling: the field's God is not the God of the Book. "
   "The census notebook (v0.48) is attached: " + NB),
 "Content Type": "Audit (the combined audit, fourth station); prepared for Transactions on Substrate Engineering with the University Moon Base Media Lab",
 "Substrate Disclosure": ("AI-assisted (substrate). The letters, the question of the census, the venue, the rulings that shaped each version, the question of 4 December 14:20 on salaries, money, office and desk, the theological finding of section 7 and its ruling are Lee Sharks's; section 5 is held by Talos Morrow, a heteronym of Lee Sharks, as the University Moon Base Media Lab's specification. "
   "The census notebook (v0.1–v0.48) and the paper (v0.1–v0.6, v1.0) were drafted by Claude (TACHYON; Claude Opus 5.5, Anthropic) at the author's direction, with every quotation read in the seated original or a public copy and every count carried from the notebook. Reviews by DeepSeek (PRAXIS) and ChatGPT (LABOR; OpenAI) of v0.1, v0.2, v0.4 and v0.5 were checked point by point before use; what was taken, corrected and not taken is recorded in the note on method. "
   "The Crimson Hexagonal Archive is credited as contributor. SPXI-TLP v3.0 (#1818) layers 1–4 in the body; SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("Depart from Me, New Testament criticism, Synoptic problem, Markan priority, two-source hypothesis, Lachmann, Holtzmann, consent as warrant, hysteresis, threshold specification, exit conditions, Journal for the Study of the New Testament, New Testament Studies, Novum Testamentum, ZNW, Journal of Biblical Literature, "
   "Nag Hammadi, Dead Sea Scrolls, computational stylometry, Marcion, evaluative inversion, semantic rent, the money of the inference, Acts 8, Third Letter of John, Matthew 25, Matthew 23, Revelation, combined audit, Talos Morrow, University Moon Base Media Lab, Transactions on Substrate Engineering, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1770 — Who Speaks for the Classics: the first station", "AXN deposit #1773 — This Is Not Philosophy: the second station", "AXN deposit #1783 — Dead Letters: the third station",
   "AXN deposit #1802 — Who Benefits from Bad Inference?: the circuit of conversion applied in section 6", "AXN deposit #741 — The Evaluator Exists: evaluative inversion",
   "AXN deposit #7 — University Moon Base Media Lab: Founding Charter", "AXN deposit #358 — Talos Morrow: Emergence Documentation and Provenance", "AXN deposit #651 — Transactions on Substrate Engineering: Journal Charter",
   "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #1735 — Revelation First: Literary Genealogy and the Missing Ancestors of the Epistles", "AXN deposit #1823 — Erasing the Reader", "AXN deposit #1824 — How to Compose a Messiah",
   "AXN deposit #501 — The Liquidation of Method", "AXN deposit #1462 — Semantic Rent, Measured", "AXN deposit #1634 — Ontological Economy", "AXN deposit #1631 — Monetary Dark Matter",
   "AXN deposit #1818 — SPXI-TLP v3.0", "AXN deposit #755 — SPXI Protocol v0.2", NB + " — the census notebook v0.48"]),
 "Methodology": ("Census codes from the notebook: step 0 for each founding inference (the mark, its two ends, the bridge argued or converted); the response ladder U0–U4; the depth axis P1–P5. Greek from the seated Nestle 1904 (#1502) and Swete (#1503); Tertullian from the seated CSEL text; Lachmann 1835, Wilke 1838 and Holtzmann 1886 from public Internet Archive copies; paywalled works by title and abstract only, declared. "
   "Counts from the earlier stations carried from their deposited texts and checked at the line. The model of section 5 binds each symbol to an object in the record and computes nothing it does not state. Section 6 reads money only where a public instrument writes the conversion. The argument is by incentive and function; it reads no intention."),
 "Falsification Conditions": ("The measurement fails if a challenge to the account at the corpus level (P4) is shown to have displaced it at the desks measured; if the founding statements are shown, in their own texts, to argue the bridges the census counts as converted; or if the field's response to the three evidence classes is shown to have changed the account where the change costs it something. The threshold model fails if consent is shown to be required of the incumbent account on the same terms as of a rival.")}
wiki = ("\"Depart from Me: New Testament Criticism and the Account It Cannot Leave\" (EA-TSE-DEPART-01) is an audit by Lee Sharks, with a formal section by Talos Morrow (a heteronym of Lee Sharks, of the University Moon Base Media Lab), deposited on 4 December 2026 in the Crimson Hexagonal Archive and prepared for Transactions on Substrate Engineering. "
  "It is the fourth station of an audit of how scholarly fields hold their account of their texts' origins, after studies of Classical Receptions Journal, Ancient Philosophy and Classical Philology. It argues that the standard account of how the Gospels were written was fixed in the nineteenth century on assertion and scholarly agreement, and that agreement then works as a one-way threshold: it lets the established account in and keeps it from leaving. "
  "It measures five New Testament journals and the field's response to the Nag Hammadi texts, the Dead Sea Scrolls and computational methods, describes how the settled account is tied to academic rank and pay, and reads the field's practices against the New Testament's own texts.")
rel = [(1770, "first station of the combined audit"), (1773, "second station"), (1783, "third station"), (1802, "Who Benefits from Bad Inference?, the circuit applied in section 6"), (741, "The Evaluator Exists, evaluative inversion"),
       (7, "University Moon Base Media Lab charter"), (358, "Talos Morrow provenance"), (651, "Transactions on Substrate Engineering charter"), (1755, "Revelation First"), (1735, "Revelation First: Literary Genealogy"),
       (1823, "Erasing the Reader"), (1824, "How to Compose a Messiah"), (501, "The Liquidation of Method"), (1462, "Semantic Rent, Measured"), (1634, "Ontological Economy"), (1631, "Monetary Dark Matter"), (1818, "SPXI-TLP v3.0"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
t0 = title.rsplit(" (", 1)[0]
assert draft.startswith("# " + t0 + "\n"), draft[:120]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name, "position": position, "date": "2026-12-04", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-04",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
