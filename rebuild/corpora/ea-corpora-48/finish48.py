#!/usr/bin/env python3
"""Finish the thirty-six seats of EA-CORPORA-48 in data/corpora/ at the author's word: the seating date, the pending note,
the spine; re-verify every MANIFEST.sha256 against the payload (source.json outside it). Seats 48/35 and 48/36 are the two
research seats of 2026-12-01 (He Was Seen), numbered here at the author's word of 2026-12-02 that they go with the next
EA-CORPORA deposit; their payload and MANIFEST are untouched, and the label they carried is kept as seat_before.
    python3 rebuild/corpora/ea-corpora-48/finish48.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from names48 import SEATS
RESEARCH_SEATS = {"eusebius-historia-ecclesiastica-lake": 35, "macula-greek-nestle1904": 36}
WORD_1202 = ("Lee Sharks, 2026-12-02: \"lets make a note to bundle them with the next ea corpora deposit, whatever it is\"; numbered in "
             "EA-CORPORA-48 at his word of 2026-12-16 14:04 (\"yes lets gather those up\"), the gathering that named these two seats among what was owed.")
bad = 0
for name, _, _ in SEATS:
    d = ROOT / "data/corpora" / name; sj = d / "source.json"; s = json.loads(sj.read_text(encoding="utf-8"))
    for line in (d / "MANIFEST.sha256").read_text().splitlines():
        h, rel = line.split("  ", 1)
        if hashlib.sha256((d / rel).read_bytes()).hexdigest() != h:
            bad += 1; print("MANIFEST MISMATCH", name, rel)
    if name in RESEARCH_SEATS:
        n = RESEARCH_SEATS[name]
        if not s["seat"].startswith("EA-CORPORA-48/"):
            s["seat_before"] = s["seat"]
        s["seat"] = f"EA-CORPORA-48/{n:02d}"
        s.setdefault("scope", s["title"]); s.setdefault("author", "Eusebius" if "eusebius" in name else "Clear-Bible / Biblica")
        s.setdefault("edition", s["title"])
        s["why_seated"] = ("A research seat of 2026-12-01 for He Was Seen (EA-REVFIRST-IRENAEUS-01), held without a number until the next "
                           "EA-CORPORA deposit: " + s.get("research", ""))
        s["ruling"] = WORD_1202
        s["lines_total"] = sum(w.get("lines") or 0 for w in s.get("works", {}).get("list", [])) or sum(1 for p in (d / "original").rglob("*.tsv") for _ in open(p, encoding="utf-8"))
        s.setdefault("verified_loci", []); s.setdefault("loci_not_found", []); s["loci_note"] = s.get("loci_note") or "No locus read in this seat yet."
        s.setdefault("works", {"count": 1, "units": "one file", "list": []}); s["works"].setdefault("units", "one file")
        s["seated"] = s.get("fetched", "2026-12-01")
    else:
        s["seated"] = "2026-12-16"
    s["seating"] = "pending the EA-CORPORA-48 deposit"
    s["spine"] = "EA-CORPORA-48 (seated 2026-12-16, deposit pending)"
    sj.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(SEATS), "seats finished; manifest mismatches:", bad)
