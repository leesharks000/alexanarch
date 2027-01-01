"""The server of B5 (Times Higher Education) answered with a gzip body the request had not asked for; fetch.py saved
the bytes as received (B5.raw.html) and its text step read them undecoded. This decodes the saved bytes locally (no
second request) into B5.html and writes B5.txt through fetch.py's own text step, recording both hashes.
   /tmp/py312/python3 -I decode_gzip.py B5"""
import gzip, json, sys, hashlib, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fetch import text_of, OUT
sid = sys.argv[1]
raw = (OUT / f"{sid}.raw.html").read_bytes()
html = gzip.decompress(raw)
(OUT / f"{sid}.html").write_bytes(html)
txt = text_of(html, "text/html").encode("utf-8")
(OUT / f"{sid}.txt").write_bytes(txt)
p = OUT / "fetch-records.json"; recs = json.loads(p.read_text())
r = recs[sid]
r["files"][f"{sid}.html"] = hashlib.sha256(html).hexdigest(); r["files"][f"{sid}.txt"] = hashlib.sha256(txt).hexdigest()
r["text_bytes"] = len(txt)
r["decoded"] = "the response body was gzip-compressed without Accept-Encoding; decoded locally from the saved bytes by decode_gzip.py (no second request)"
p.write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
print(sid, len(html), len(txt))
