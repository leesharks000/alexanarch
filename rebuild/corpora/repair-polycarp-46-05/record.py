"""Record the 46/05 repair: source.json (erratum, axn_prior, normalization, verified loci), and the three projections carrying the seat AXN."""
import json, pathlib, sys, re
ROOT = pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as A
D = ROOT / "data/corpora/polycarp-and-martyrium"; R = json.load(open("/home/claude/ledger/repair-out.json"))
OLD_M, NEW_M = R["manifest_before"], R["manifest_after"]
OLD = A.derive_axn(OLD_M, "0DCD", "ORIGINAL"); NEW = A.derive_axn(NEW_M, "0DCD", "ORIGINAL")
s = json.loads((D / "source.json").read_text(encoding="utf-8")); assert s["axn"] == OLD
RESID = ["alterntri (alterutri, 10.1)", "dilferre (differre, 10.2)", "volris (vobis, 10.2)", "estotc (estote, 10.2)", "sobrictatem (sobrietatem, 10.3)",
         "docetc (docete, 10.3)", "hoe (hoc, 11.2)", "solac (solae, 11.3)", "vestrun. (vestrum, 11.4)", "lesus (Iesus, 12.2)", "dorninum (dominum, 12.2)",
         "lgnatio (Ignatio, 13.2)", "hacc (haec, 14.1)", "cornmeudavi (commendavi, 14.1)", "nune (nunc, 14.1)", "babebitis (habebitis, 14.1)"]
s["normalization"] = ("Originals as fetched under original/<repository>/, pinned to the commit named in origin.items. text/<slug>.txt is the TEI reduced to plain text "
    "by tei_text() of seat.py (rebuild/corpora/ea-corpora-27), divisions kept, with <note> excluded from line text and, for Philippians, the Latin chapters "
    "decoded from Greek letters (repaired 2026-12-18 by rebuild/corpora/repair-polycarp-46-05/repair.py; until then Lake's footnotes and the <bibl> references "
    "stood in the text and 10-12, 14 and the close of 13.2 stood in Greek letters). No text was corrected by hand.")
s.setdefault("errata", []).append({"date": "2026-12-18", "severity": "text",
    "found": "Phil. 10-12 and 14 and the close of 13.2, which survive only in the Latin version, stood as Latin OCR written letter for letter in Greek ('εγο αυτεμ νιηιλ ταλε σενσι' for 'ego autem nihil tale sensi', 11.3), in the TEI as fetched and so in text/: unreadable as Latin. Separately, the reducer took itertext() of each <p>, so Lake's footnotes and the <bibl> references inside <note> stood in the text of both works (e.g. 13.1 read 'Ἐγράψατέ The greek is here again available from the #3uotation in eusebius. μοι'), though this record said notes and apparatus were dropped. Found compiling the Pauline Priority Ledger (revelationfirst.com, unfolding/notebook/work/priority/PAULINE-PRIORITY-LEDGER.md §3), at Phil. 11.3.",
    "cause": "Upstream: the First1KGreek TEI (commit ed91552) carries Lake's Latin through a Greek beta-code pipeline (#3 for q, ϝ for v, ξ for c, η for h). Here: tei_text() joins all descendant text of a <p>, <note> included.",
    "repair": "text/ re-derived from original/ (unchanged). The unrepaired reducer was first shown to reproduce both seated files exactly. <note> excluded, its tail kept; in Philippians 10-12 and 14 every Greek letter decoded by the one-to-one map (#3, θ -> q; ϝ -> v; Ω -> V; ξ -> c; χ -> x; ψ -> y; η -> h; φ -> f; the rest by letter), and in 13.2 the unaccented run after the last accented Greek word decoded the same way. No Greek letter remains in the decoded Latin. Lines and divisions identical in number and order.",
    "counts": R["report"], "sha256_before": R["before"], "sha256_after": R["after"],
    "known_gaps": {"case": "the upstream encoding drops letter case; only V (Ω) survives as a capital. Case is not restored.",
                   "ocr_residues": "Lake's Latin as OCR'd upstream; checked word by word against Funk 1901 (funk-patres-apostolici-1901, Funk1.ocr.txt) and Lightfoot–Harmer 1891 and listed, not corrected: " + "; ".join(RESID),
                   "readable_witness": "the same chapters, readable and cased: Lightfoot–Harmer 1891 (lightfoot-harmer-apostolic-fathers-1891, OCR l. 12312-12318 for 11.3) and Funk 1901 (Funk1.ocr.txt l. 33031-33238)."}})
s.setdefault("axn_prior", []).append({"axn": OLD, "manifest_sha256": OLD_M, "until": "2026-12-18",
    "why": "text/ re-derived from original/: Lake's Latin (Phil. 10-12, 14, close of 13.2) decoded from Greek letters; <note> excluded from line text in both works."})
s["axn"] = NEW; s["axn_basis"]["sha256"] = NEW_M; s["axn_basis"]["assigned"] = "2026-12-18"
s["verified_loci"] += ["Phil. 11.3, the Latin decoded — 'ego autem nihil tale sensi in vobis vel audivi, in quibus laboravit beatus paulus' (text/polycarp-philippians.txt)",
                       "Phil. 12.1, the Latin decoded — 'ut his scripturis dictum est, irascimini et nolite peccare' (text/polycarp-philippians.txt)"]
txt = (D / "text/polycarp-philippians.txt").read_text(encoding="utf-8")
for loc in s["verified_loci"][-2:]: assert re.search(r"'(.+)'", loc).group(1) in txt, loc
(D / "source.json").write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
for rel in ("data/api/corpora.json", "datasets/corpora/corpora.json", "s/axn/0DCD/index.html"):
    p = ROOT / rel; t = p.read_text(encoding="utf-8"); n = t.count(OLD) + t.count(OLD_M)
    t = t.replace(OLD, NEW).replace(OLD_M, NEW_M); p.write_text(t, encoding="utf-8"); print(rel, "replaced", n)
print(OLD, "->", NEW)
