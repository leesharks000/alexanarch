"""Copy the seated originals' lines for the /non row longinus-peri-hypsous-9-10 (2027-01-01) into sources/, verbatim,
and record each seated file's path, sha256 and the lines copied (sources/seated-records.json).
   /tmp/py312/python3 -I seat_excerpts.py"""
import hashlib, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[6]
OUT = pathlib.Path(__file__).resolve().parents[1] / "sources"
JOBS = [
 ("BR-seated-longinus-9-10", "data/corpora/longinus/text/DeSublimitate.txt", r"^Subl (9|10)\.\d+\t", "EA-CORPORA-01/06, [Longinus], De Sublimitate, W. Rhys Roberts (1899) via Perseus grc2 (tlg0560.tlg001): chapters 9 and 10 whole"),
 ("BR-seated-lxx-genesis-1-3-9", "data/corpora/lxx-swete/text/tlg001-Γένεσις.txt", r"^Γένεσις 1:(3|9)\t", "EA-CORPORA-01/05, the Septuagint (Swete 1887) via First1KGreek tlg0527.tlg001: Genesis 1:3 and 1:9"),
 ("BR-seated-odyssey-11-563", "data/corpora/homer/text/tlg002-Odyssey.txt", r"^Odyssey 11\.(543|56[34])\t", "EA-CORPORA-12/01, Homer, Perseus (tlg0012.tlg002): Odyssey 11.543, 11.563–564 (Ajax's silence in the Nekyia)"),
]
recs = {}
for sid, path, pat, label in JOBS:
    b = (ROOT / path).read_bytes()
    lines = [l for l in b.decode("utf-8").splitlines() if re.match(pat, l)]
    txt = ("\n".join(lines) + "\n").encode("utf-8")
    (OUT / (sid + ".txt")).write_bytes(txt)
    recs[sid] = {"seated_file": path, "seated_sha256": hashlib.sha256(b).hexdigest(), "label": label, "lines": len(lines),
                 "excerpt_sha256": hashlib.sha256(txt).hexdigest(), "copied": "2027-01-01, lines verbatim"}
    print(sid, len(lines))
(OUT / "seated-records.json").write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
