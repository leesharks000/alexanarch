"""Seat Orosius, Historiarum adversum paganos libri VII, ed. C. Zangemeister, CSEL 5 (Vienna, 1882), from the Internet Archive item
PauliOrosiiHistoriarumAdversumPagano (djvu text, fetched 2026-12-18), for the Pauline Priority Ledger row A2 (Orosius 7.6.15-16).
Seated, not deposited. Original language (Latin).
    python3 rebuild/corpora/orosius-csel-5/seat.py /home/claude/stage-a2/oros"""
import sys, json, hashlib, pathlib, shutil, datetime
ROOT = pathlib.Path(__file__).resolve().parents[3]; ST = pathlib.Path(sys.argv[1])
NAME = "orosius-csel-5"; IDENT = "PauliOrosiiHistoriarumAdversumPagano"; FN = "Pauli_Orosii_Historiarum_adversum_pagano_djvu.txt"; STF = "Pauli_Orosii_Historiarum_adversum_pagano_djvu.txt"
D = ROOT / "data/corpora" / NAME
if D.exists(): shutil.rmtree(D)
(D / "text").mkdir(parents=True); (D / f"original/{IDENT}").mkdir(parents=True)
shutil.copyfile(ST / STF, D / f"original/{IDENT}/{FN}")
txt = (D / f"original/{IDENT}/{FN}").read_bytes().decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
TX = "orosius"; (D / f"text/{TX}.ocr.txt").write_text(txt, encoding="utf-8")
L = txt.split("\n")
def locus(needle, label):
    i = next(k for k, l in enumerate(L) if needle in l); return f"{label} — '{needle}' (text/{TX}.ocr.txt l. {i + 1})"
loci = [locus('Anno eiusdem nono expulsos per Claudium Vrbe Iudaeos', "Hist. 7.6.15: the year, 'Anno eiusdem nono', given as what 'Iosephus refert'"),
        locus('losephus refert, sed me magis Suetonius mouet', "Hist. 7.6.15: 'sed me magis Suetonius mouet' (OCR 'losephus')"),
        locus('modo: Claudius Iudaeos inpulsore Christo adsidue', "Hist. 7.6.15: Suetonius quoted as 'inpulsore Christo'"),
        locus('uoluerit expelli, nequaquam discernitur.', "Hist. 7.6.16: 'nequaquam discernitur'")]
files = [f"original/{IDENT}/{FN}", f"text/{TX}.ocr.txt"]
sha = lambda p: hashlib.sha256((D / p).read_bytes()).hexdigest()
(D / "MANIFEST.sha256").write_text("".join(f"{sha(r)}  {r}\n" for r in sorted(files)))
s = {"corpus": NAME, "seat": "EA-CORPORA (next seating; card number pending deposit)",
     "title": "Orosius, Historiarum adversum paganos libri VII, ed. C. Zangemeister, CSEL 5 (1882)",
     "author": "Paulus Orosius (fl. 414-418)", "language": "lat",
     "edition": "Pauli Orosii Historiarum adversum paganos libri VII, accedit eiusdem Liber apologeticus, rec. Carolus Zangemeister, Corpus Scriptorum Ecclesiasticorum Latinorum 5 (Vienna: Gerold, 1882)",
     "license": {"payload": "Zangemeister's edition (1882) is public domain; the Internet Archive item carries the Public Domain Mark 1.0. The archive asserts no licence over the payload.",
                 "record": "CC-BY-4.0 applies to this seat record only."},
     "origin": {"items": [{"source": "Internet Archive", "identifier": IDENT, "url": f"https://archive.org/details/{IDENT}", "files": [FN],
                           "catalogue": {"title": "Pauli Orosii Historiarum adversum paganos libri VII accedit eiusdem Liber apologeticus", "date": "1882", "sha1_as_listed": "715d564fea5cbfd9ca6f30bb57b6d8ce6f81f4d8"}}],
                "transport": "in-session fetch from archive.org/download, 2026-12-18; sha256 of the file as fetched in MANIFEST.sha256"},
     "works": {"count": 1, "units": "one text file per Archive volume", "list": [{"slug": TX, "work": "Orosius, Historiae adversum paganos (CSEL 5)", "volume": "5", "date": "1882", "text": f"text/{TX}.ocr.txt", "originals": [f"original/{IDENT}/{FN}"], "lines": txt.count("\n")}]},
     "normalization": f"Originals as fetched under original/<identifier>/. text/<text>.ocr.txt is the djvu text with line ends normalized to \\n. The OCR is the Internet Archive's; no text was corrected by hand.",
     "scope": "Orosius in Latin: the seven books of the Historiae against the pagans, with the Liber apologeticus and Zangemeister's apparatus",
     "why_seated": "The Pauline Priority Ledger (revelationfirst.com, unfolding/notebook/work/priority/PAULINE-PRIORITY-LEDGER.md), row A2: the year 49 for the Claudian expulsion, Hist. 7.6.15, which Orosius gives as what Josephus reports and sets beside Suetonius.",
     "fetched": "2026-12-18", "verified_loci": loci, "loci_not_found": [], "loci_note": None, "lines_total": txt.count("\n"),
     "ruling": "Lee Sharks, 2026-12-18 18:01 EST: \"lets continue through\" (the Pauline Priority Ledger's open rows; A2 needs Orosius' year and Dio's notice at seat); the standing rule for originals-library seatings, 2026-10-18: \"original language where available always\".",
     "research": {"study": "The Pauline Priority Ledger (working file, not deposited)", "for": "row A2 (the year of the Claudian expulsion)"},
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
