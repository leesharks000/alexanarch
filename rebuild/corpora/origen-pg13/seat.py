"""Seat Origen, Opera omnia III, in J.-P. Migne, Patrologiae cursus completus, Series graeca 13 (Paris, 1862 printing), from the Internet
Archive item migne-patrologiae-cursus-completus-series-graeca-t.-13-1862 (djvu text, fetched 2026-12-18), at the operator's word of
2026-12-18 17:25 ("yes, and lets proceed"), for the Pauline Priority Ledger (revelationfirst.com, unfolding/notebook/work/priority/),
row B4. Seated, not deposited: the card number comes with the next EA-CORPORA deposit, at the operator's word. Original language
(Greek, with Migne's facing Latin), as the standing rule requires.
    python3 rebuild/corpora/origen-pg13/seat.py /home/claude/stage-origen-pg13"""
import sys, json, hashlib, pathlib, shutil, datetime
ROOT = pathlib.Path(__file__).resolve().parents[3]; ST = pathlib.Path(sys.argv[1])
NAME = "origen-migne-pg13"; IDENT = "migne-patrologiae-cursus-completus-series-graeca-t.-13-1862"; FN = "Migne Patrologiae cursus completus Series graeca, t.13, 1862_djvu.txt"; STF = "pg13_djvu.txt"
D = ROOT / "data/corpora" / NAME
if D.exists(): shutil.rmtree(D)
(D / "text").mkdir(parents=True); (D / f"original/{IDENT}").mkdir(parents=True)
shutil.copyfile(ST / STF, D / f"original/{IDENT}/{FN}")
txt = (D / f"original/{IDENT}/{FN}").read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
TX = "pg13"; (D / f"text/{TX}.ocr.txt").write_text(txt, encoding="utf-8")
L = txt.split("\n")
def locus(needle, label):
    i = next(k for k, l in enumerate(L) if needle in l); return f"{label} — '{needle}' (text/{TX}.ocr.txt l. {i + 1})"
loci = [locus("δὲ Ῥωμαίων βασιλεὺς, ὡς ἡ παράδοσις (OF) διδά-", "Comm. in Matt. 16.6 (on Matt 20:22-23), col. 1385 (column head OCR'd '1585'): 'the king of the Romans, as tradition teaches, condemned John'"),
        locus("ἧς ἀληθείας λόγον εἰς Πάτμον τὴν νῆσον. Διδάσχει", "Comm. in Matt. 16.6: '... to Patmos the island'"),
        locus("δὲ τὰ περὶ τοῦ μαρτυρίου ἑαυτοῦ Ἰωάννης, μὴ λέγων", "Comm. in Matt. 16.6: 'John ... not saying who condemned him'"),
        locus("τὴν Ἀποχάλυψιν ἐν τῇ νήσῳ τεθεωρηχέναι.", "Comm. in Matt. 16.6: 'ἔοικε τὴν Ἀποκάλυψιν ἐν τῇ νήσῳ τεθεωρηκέναι' (he seems to have seen the Apocalypse on the island)"),
        locus("suo comprobantem in Patmon insulam relegavit.", "Migne's facing Latin: 'in Patmon insulam relegavit'"),
        locus("(61) Ὃ δὲ Ῥωμαίων βασιλεὺς, ὡς ἡ παράδο-", "editor's note (61): the emperor variously given (Domitian: Irenaeus, Eusebius, Jerome; Nero: Arethas; Claudius: Epiphanius)")]
files = [f"original/{IDENT}/{FN}", f"text/{TX}.ocr.txt"]
sha = lambda p: hashlib.sha256((D / p).read_bytes()).hexdigest()
(D / "MANIFEST.sha256").write_text("".join(f"{sha(r)}  {r}\n" for r in sorted(files)))
s = {"corpus": NAME, "seat": "EA-CORPORA (next seating; card number pending deposit)",
     "title": "Origen, Opera omnia III, in Migne, Patrologia Graeca 13 (1862 printing): the Commentary on Matthew in Greek with Migne's facing Latin, with the other works the volume carries",
     "author": "Origen (c. 185-c. 253)", "language": "grc",
     "edition": "Ὠριγένους τὰ εὑρισκόμενα πάντα = Origenis opera omnia, t. 3, ed. J.-P. Migne, Patrologiae cursus completus, Series graeca 13 (Paris: Migne, 1862 printing), the De la Rue text",
     "license": {"payload": "Migne's Patrologia Graeca 13 (1862) is public domain. The archive asserts no licence over the payload.",
                 "record": "CC-BY-4.0 applies to this seat record only."},
     "origin": {"items": [{"source": "Internet Archive", "identifier": IDENT, "url": f"https://archive.org/details/{IDENT}", "files": [FN],
                           "catalogue": {"title": "Ὠριγενους τα εὑρισκομενα παντα = Origenis opera omnia. T. 3 [Migne, 13]", "date": "1862", "sha1_as_listed": "4a43659fa4d269192c05f6d2902dc548f6bfa393"}}],
                "transport": "in-session fetch from archive.org/download, 2026-12-18; sha256 of the file as fetched in MANIFEST.sha256"},
     "works": {"count": 1, "units": "one text file per Archive volume", "list": [{"slug": TX, "work": "Origen, Opera omnia III (PG 13)", "volume": "13", "date": "1862", "text": f"text/{TX}.ocr.txt", "originals": [f"original/{IDENT}/{FN}"], "lines": txt.count("\n")}]},
     "normalization": f"Originals as fetched under original/<identifier>/. text/pg13.ocr.txt is the djvu text with line ends normalized to \\n. The OCR is the Internet Archive's; no text was corrected by hand.",
     "scope": "Origen in Greek with Migne's facing Latin: the Commentary on Matthew and the other works of PG 13, with the De la Rue notes",
     "why_seated": "The Pauline Priority Ledger (revelationfirst.com, unfolding/notebook/work/priority/PAULINE-PRIORITY-LEDGER.md), row B4: the witness before Victorinus to John's condemnation to Patmos, Comm. in Matt. 16.6, which names no emperor.",
     "fetched": "2026-12-18", "verified_loci": loci, "loci_not_found": [], "loci_note": None, "lines_total": txt.count("\n"),
     "ruling": "Lee Sharks, 2026-12-18 17:25 EST: \"yes, and lets proceed\" (answering: seat Origen's Commentary on Matthew from Migne PG 13); the standing rule for originals-library seatings, 2026-10-18: \"original language where available always\".",
     "research": {"study": "The Pauline Priority Ledger (working file, not deposited)", "for": "row B4 (the source of Victorinus' Domitian)"},
     "axn": None, "axn_note": "assigned at deposit, derived from MANIFEST.sha256 as for every seat", "seated": "2026-12-18", "status": "seated, not deposited"}
(D / "source.json").write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
# index rows, in the shapes index46.py writes
PI = ROOT / "data/api/corpora.json"; PM = ROOT / "datasets/corpora/corpora.json"
I = json.loads(PI.read_text(encoding="utf-8")); M = json.loads(PM.read_text(encoding="utf-8"))
allf = [p for p in D.rglob("*") if p.is_file()]
row_i = {"seat": s["seat"], "corpus": NAME, "edition": s["edition"], "license": s["license"], "origin": s["origin"], "language": "grc", "lines": s["lines_total"],
         "verified_loci": loci, "why_seated": s["why_seated"], "scope": s["scope"], "data": f"https://www.alexanarch.org/data/corpora/{NAME}/", "axn": None}
row_m = {"corpus": NAME, "seat": s["seat"], "title": s["title"], "edition": s["edition"], "origin": json.dumps(s["origin"], ensure_ascii=False), "language": "grc",
         "license_verbatim": s["license"]["payload"], "license_class": "public-domain", "fetched": s["fetched"], "normalization": s["normalization"], "scope": s["scope"],
         "status": "seated, not deposited", "verified_loci": json.dumps(loci, ensure_ascii=False), "works": json.dumps({"count": 1, "units": s["works"]["units"]}, ensure_ascii=False),
         "why_seated": s["why_seated"], "manifest_sha256": hashlib.sha256((D / "MANIFEST.sha256").read_bytes()).hexdigest(), "file_count": len(allf),
         "bytes": sum(p.stat().st_size for p in allf), "axn": None}
new = not any(c["corpus"] == NAME for c in M["seats"])
I["corpora"] = [c for c in I["corpora"] if c["corpus"] != NAME] + [row_i]; I["seats"] = I["count"] = len(I["corpora"])
I["lines_total"] = sum(c.get("lines") or 0 for c in I["corpora"]); I["_generated"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
M["seats"] = [c for c in M["seats"] if c["corpus"] != NAME] + [row_m]
if new:
    M["counts"]["seats"] += 1; M["counts"]["with_manifest_sha"] += 1; M["counts"]["files"] += row_m["file_count"]; M["counts"]["bytes"] += row_m["bytes"]; M["counts"]["with_verified_loci"] += 1
    M["by_license_class"]["public-domain"] = M["by_license_class"].get("public-domain", 0) + 1
M["generated"] = datetime.date.today().isoformat()
PI.write_text(json.dumps(I, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); PM.write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
print("\n".join(loci))
