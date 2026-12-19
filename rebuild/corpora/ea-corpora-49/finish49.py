#!/usr/bin/env python3
"""Finish the thirty-seven seats of EA-CORPORA-49 in data/corpora/ at the author's word (2026-12-19 14:09, "yes, lets deposit the ea corpora"): the seating date,
the pending note, the spine; re-verify every MANIFEST.sha256 against the payload (source.json outside it).
    python3 rebuild/corpora/ea-corpora-49/finish49.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from names49 import SEATS
bad = 0
for name, _, _ in SEATS:
    d = ROOT / "data/corpora" / name; sj = d / "source.json"; s = json.loads(sj.read_text(encoding="utf-8"))
    for line in (d / "MANIFEST.sha256").read_text().splitlines():
        h, rel = line.split("  ", 1)
        if hashlib.sha256((d / rel).read_bytes()).hexdigest() != h:
            bad += 1; print("MANIFEST MISMATCH", name, rel)
    s["seated"] = "2026-12-19"; s["seating"] = "pending the EA-CORPORA-49 deposit"; s["spine"] = "EA-CORPORA-49 (seated 2026-12-19, deposit pending)"
    s["ruling"] = s["ruling"] + " Seated and deposited at his word of 14:09: \"yes, lets deposit the ea corpora and make sure it gets its spined in the tll library\"."
    sj.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(SEATS), "seats finished; manifest mismatches:", bad)
