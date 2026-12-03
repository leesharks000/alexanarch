#!/usr/bin/env python3
"""Finish the thirty-six seats of EA-CORPORA-46 in data/corpora/ at the author's word: the seating date, the pending
note, the ruling with the word to seat; re-verify every locus; check each MANIFEST.sha256 against the payload
(source.json outside it, as in the earlier seatings).
    python3 rebuild/corpora/ea-corpora-46/finish46.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from names46 import SEATS
SEAT_WORD = ' 14:04: "lets prepare everything we need for the searing, ea-corpora deposit, and tll spine and card - and include the didache if its not seated yet. wrong time period but essential. then the release and bundle taps".'
bad = 0
for name, _, _ in SEATS:
    d = ROOT / "data/corpora" / name; sj = d / "source.json"; s = json.loads(sj.read_text(encoding="utf-8"))
    for line in (d / "MANIFEST.sha256").read_text().splitlines():
        h, rel = line.split("  ", 1)
        if hashlib.sha256((d / rel).read_bytes()).hexdigest() != h:
            bad += 1; print("MANIFEST MISMATCH", name, rel)
    if SEAT_WORD.strip() not in s["ruling"]:
        s["ruling"] = s["ruling"].replace('; the standing rule', ';' + SEAT_WORD.rstrip('.') + '; the standing rule', 1)
    s["seated"] = "2026-12-03"
    s["seating"] = "pending the EA-CORPORA-46 deposit"
    s["spine"] = "EA-CORPORA-46 (seated 2026-12-03, deposit pending)"
    sj.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(SEATS), "seats finished; manifest mismatches:", bad)
