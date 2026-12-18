"""Seat Cassius Dio, Historiae Romanae, ed. U. P. Boissevain, vol. II (books 41-60; Berlin, 1895), from the Internet Archive item
cassiidionishist02cassuoft (djvu text, fetched 2026-12-18), for the Pauline Priority Ledger row A2 (Dio 60.6.6). Seated, not deposited.
Original language (Greek); the Greek OCR of this item is a Latin-letter garble, kept as the Archive gives it.
    python3 rebuild/corpora/cassius-dio-boissevain-ii/seat.py /home/claude/stage-a2/dio"""
import sys, json, hashlib, pathlib, shutil, datetime
ROOT = pathlib.Path(__file__).resolve().parents[3]; ST = pathlib.Path(sys.argv[1])
NAME = "cassius-dio-boissevain-ii"; IDENT = "cassiidionishist02cassuoft"; FN = "cassiidionishist02cassuoft_djvu.txt"; STF = "cassiidionishist02cassuoft_djvu.txt"
D = ROOT / "data/corpora" / NAME
if D.exists(): shutil.rmtree(D)
(D / "text").mkdir(parents=True); (D / f"original/{IDENT}").mkdir(parents=True)
shutil.copyfile(ST / STF, D / f"original/{IDENT}/{FN}")
txt = (D / f"original/{IDENT}/{FN}").read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
TX = "cassiidionishist02cassuoft"; (D / f"text/{TX}.ocr.txt").write_text(txt, encoding="utf-8")
L = txt.split("\n")
def locus(needle, label):
    i = next(k for k, l in enumerate(L) if needle in l); return f"{label} — '{needle}' (text/{TX}.ocr.txt l. {i + 1})"
loci = [locus("rovg  re  'lovdaiovg  ni.eovdaavrag  aSO-ig", 'Dio 60.6.6: τούς τε Ἰουδαίους πλεονάσαντας αὖθις (Greek OCR as Latin letters)'),
        locus("xO^fjVut,  ovy  t^i']/.uae  iiiv", 'Dio 60.6.6: οὐκ ἐξήλασε μέν (OCR garble)'),
        locus('ae  fii]    avvaO-Qoi^eaO^ai.', 'Dio 60.6.6: μὴ συναθροίζεσθαι (OCR garble)')]
files = [f"original/{IDENT}/{FN}", f"text/{TX}.ocr.txt"]
sha = lambda p: hashlib.sha256((D / p).read_bytes()).hexdigest()
(D / "MANIFEST.sha256").write_text("".join(f"{sha(r)}  {r}\n" for r in sorted(files)))
s = {"corpus": NAME, "seat": "EA-CORPORA (next seating; card number pending deposit)",
     "title": "Cassius Dio, Historiae Romanae, ed. U. P. Boissevain, vol. II, books 41-60 (1895)",
     "author": "Cassius Dio (c. 164-after 229)", "language": "grc",
     "edition": "Cassii Dionis Cocceiani Historiarum Romanarum quae supersunt, ed. Ursulus Philippus Boissevain, vol. II (Berlin: Weidmann, 1895)",
     "license": {"payload": "Boissevain's edition (1895) is public domain; the Internet Archive item is marked NOT_IN_COPYRIGHT. The archive asserts no licence over the payload.",
                 "record": "CC-BY-4.0 applies to this seat record only."},
     "origin": {"items": [{"source": "Internet Archive", "identifier": IDENT, "url": f"https://archive.org/details/{IDENT}", "files": [FN],
                           "catalogue": {"title": "Cassii Dionis Cocceiani Historiarvm romanarvm qvae svpersvnt, vol. 2", "date": "1895", "sha1_as_listed": "90d46320c05feddb4d6ed31f02d3349d27ef76bf"}}],
                "transport": "in-session fetch from archive.org/download, 2026-12-18; sha256 of the file as fetched in MANIFEST.sha256"},
     "works": {"count": 1, "units": "one text file per Archive volume", "list": [{"slug": TX, "work": "Cassius Dio, Historiae Romanae II (Boissevain)", "volume": "2", "date": "1895", "text": f"text/{TX}.ocr.txt", "originals": [f"original/{IDENT}/{FN}"], "lines": txt.count("\n")}]},
     "normalization": f"Originals as fetched under original/<identifier>/. text/<text>.ocr.txt is the djvu text with line ends normalized to \\n. The OCR is the Internet Archive's; no text was corrected by hand.",
     "scope": "Cassius Dio in Greek, books 41-60, with Boissevain's apparatus and the excerptors; the Greek OCR is a Latin-letter garble and is kept as given",
     "why_seated": "The Pauline Priority Ledger (revelationfirst.com, unfolding/notebook/work/priority/PAULINE-PRIORITY-LEDGER.md), row A2: Dio 60.6.6, the Jews not expelled but forbidden to meet, in his account of the start of Claudius' reign.",
     "fetched": "2026-12-18", "verified_loci": loci, "loci_not_found": [], "loci_note": None, "lines_total": txt.count("\n"),
     "ruling": "Lee Sharks, 2026-12-18 18:01 EST: \"lets continue through\" (the Pauline Priority Ledger's open rows; A2 needs Orosius' year and Dio's notice at seat); the standing rule for originals-library seatings, 2026-10-18: \"original language where available always\".",
     "research": {"study": "The Pauline Priority Ledger (working file, not deposited)", "for": "row A2 (Dio on Claudius and the Jews)"},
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
