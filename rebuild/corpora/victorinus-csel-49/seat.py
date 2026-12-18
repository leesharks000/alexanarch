"""Seat Victorinus of Pettau, Opera, ed. J. Haussleiter, CSEL 49 (Vienna: Tempsky, 1916), from the Internet Archive item
victoriniepiscop49victuoft (djvu text, fetched 2026-12-18), at the operator's word of 2026-12-18 15:55 ("yes"), for the
Pauline Priority Ledger (revelationfirst.com, unfolding/notebook/work/priority/), row B4. Seated, not deposited: the card number
comes with the next EA-CORPORA deposit, at the operator's word. Original language (Latin), as the standing rule requires.
    python3 rebuild/corpora/victorinus-csel-49/seat.py /home/claude/stage-victorinus"""
import sys, json, hashlib, pathlib, shutil, datetime
ROOT = pathlib.Path(__file__).resolve().parents[3]; ST = pathlib.Path(sys.argv[1])
NAME = "victorinus-pettau-csel-49"; IDENT = "victoriniepiscop49victuoft"; FN = IDENT + "_djvu.txt"
D = ROOT / "data/corpora" / NAME
if D.exists(): shutil.rmtree(D)
(D / "text").mkdir(parents=True); (D / f"original/{IDENT}").mkdir(parents=True)
shutil.copyfile(ST / "ia" / IDENT / FN, D / f"original/{IDENT}/{FN}")
txt = (D / f"original/{IDENT}/{FN}").read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
(D / f"text/{IDENT}.ocr.txt").write_text(txt, encoding="utf-8")
L = txt.split("\n")
def locus(needle, label):
    i = next(k for k, l in enumerate(L) if needle in l); return f"{label} — '{needle}' (text/{IDENT}.ocr.txt l. {i + 1})"
loci = [locus("Pathmos,  in  metallo  damnatus  a  Caesare  Domitiano.", "In Apoc. 10.11, editio Victorini: the exile under Domitian"),
        locus("uidetur  lohannes  apocalypsim", "In Apoc. 10.11, editio Victorini: 'uidetur … conscripsisse'"),
        locus("16  Pathmos", "apparatus to 10.11: 'Pathmos scripsi, Partha A'"),
        locus("a  Domitiano  Caesare.  ibi  ergo  uidit  apocalypsin", "In Apoc. 10.11, recensio Hieronymi"),
        locus("apocalypsis,  quoniam  tunc  erat  Caesar  Domitianus.  ante  illum", "In Apoc. 17.10, editio Victorini: the count of kings"),
        locus("Otho,  Vitellius  et  Galba.  hi  sunt", "In Apoc. 17.10, editio Victorini: the five fallen from Galba to Titus"),
        locus("reges  Nero  regnauit.", "In Apoc. 17.11: Nero the eighth, 'ante istos reges'")]
files = [f"original/{IDENT}/{FN}", f"text/{IDENT}.ocr.txt"]
sha = lambda p: hashlib.sha256((D / p).read_bytes()).hexdigest()
(D / "MANIFEST.sha256").write_text("".join(f"{sha(r)}  {r}\n" for r in sorted(files)))
s = {"corpus": NAME, "seat": "EA-CORPORA (next seating; card number pending deposit)",
     "title": "Victorinus of Pettau, Opera, ed. J. Haussleiter, CSEL 49 (1916): the Commentary on the Apocalypse in Victorinus' own edition and Jerome's recension, with De fabrica mundi",
     "author": "Victorinus of Pettau (d. 303/304)", "language": "lat",
     "edition": "Victorini episcopi Petavionensis Opera, ed. Johannes Haussleiter, Corpus Scriptorum Ecclesiasticorum Latinorum 49 (Vienna and Leipzig: F. Tempsky and G. Freytag, 1916)",
     "license": {"payload": "Haussleiter's edition (1916) is public domain; the Internet Archive item is marked NOT_IN_COPYRIGHT. The archive asserts no licence over the payload.",
                 "record": "CC-BY-4.0 applies to this seat record only."},
     "origin": {"items": [{"source": "Internet Archive", "identifier": IDENT, "url": f"https://archive.org/details/{IDENT}", "files": [FN],
                           "catalogue": {"title": "Victorini episcopi Petavionensis Opera", "date": "1916", "creator": ["Victorinus, Saint, Bishop of Pettau, d. 303 or 4", "Haussleiter, Johannes, 1851-"]}}],
                "transport": "in-session fetch from archive.org/download, 2026-12-18; sha256 of the file as fetched in MANIFEST.sha256"},
     "works": {"count": 1, "units": "one text file per Archive volume", "list": [{"slug": IDENT, "work": "Victorinus of Pettau, Opera (CSEL 49)", "volume": "49", "date": "1916", "text": f"text/{IDENT}.ocr.txt", "originals": [f"original/{IDENT}/{FN}"], "lines": txt.count("\n")}]},
     "normalization": f"Originals as fetched under original/<identifier>/. text/<identifier>.ocr.txt is the djvu text with line ends normalized to \\n. The OCR is the Internet Archive's; no text was corrected by hand.",
     "scope": "Victorinus of Pettau in Latin: the Commentarius in Apocalypsin in its two recensions as Haussleiter prints them (Victorinus' own, and Jerome's), with his apparatus",
     "why_seated": "The Pauline Priority Ledger (revelationfirst.com, unfolding/notebook/work/priority/PAULINE-PRIORITY-LEDGER.md), row B4: the first explicit naming of Domitian as the emperor of the exile after Irenaeus, In Apoc. 10.11, and his count of the seven kings at 17.10.",
     "fetched": "2026-12-18", "verified_loci": loci, "loci_not_found": [], "loci_note": None, "lines_total": txt.count("\n"),
     "ruling": "Lee Sharks, 2026-12-18 15:55 EST: \"yes, and i think we need to do another pass rhry the archive's existing arguments\" (answering: seat Victorinus from Haussleiter, CSEL 49, and start the next pass); the standing rule for originals-library seatings, 2026-10-18: \"original language where available always\".",
     "research": {"study": "The Pauline Priority Ledger (working file, not deposited)", "for": "row B4 (Victorinus, In Apoc. 10.11) and C3 (17.10)"},
     "axn": None, "axn_note": "assigned at deposit, derived from MANIFEST.sha256 as for every seat", "seated": "2026-12-18", "status": "seated, not deposited"}
(D / "source.json").write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
# index rows, in the shapes index46.py writes
PI = ROOT / "data/api/corpora.json"; PM = ROOT / "datasets/corpora/corpora.json"
I = json.loads(PI.read_text(encoding="utf-8")); M = json.loads(PM.read_text(encoding="utf-8"))
allf = [p for p in D.rglob("*") if p.is_file()]
row_i = {"seat": s["seat"], "corpus": NAME, "edition": s["edition"], "license": s["license"], "origin": s["origin"], "language": "lat", "lines": s["lines_total"],
         "verified_loci": loci, "why_seated": s["why_seated"], "scope": s["scope"], "data": f"https://www.alexanarch.org/data/corpora/{NAME}/", "axn": None}
row_m = {"corpus": NAME, "seat": s["seat"], "title": s["title"], "edition": s["edition"], "origin": json.dumps(s["origin"], ensure_ascii=False), "language": "lat",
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
