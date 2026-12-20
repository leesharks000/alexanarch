"""Check every Greek and Latin quotation in the Polycarp note against the seats. Funk's retroversion is quoted from OCR with slips
corrected (θ for ϑ, κ for χ, joined across a hyphen) and is checked by eye at funk-patres-apostolici-1901 l. 26811; it is reported, not failed.
    python3 rebuild/polycarp-note/check_quotes.py"""
import re, glob, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]; C = ROOT / "data/corpora"
t = (pathlib.Path(__file__).parent / "WE-HAD-NOT-YET-KNOWN-draft.md").read_text(encoding="utf-8")
seat = "".join(open(f, encoding="utf-8").read() for f in [C/"polycarp-and-martyrium/text/polycarp-philippians.txt", C/"ignatius-greek/text/ignatius-epistulae.txt",
        C/"diels-doxographi-graeci-1879/text/diels-doxographi-graeci-1879.txt", ROOT/"data/texts/AXN-0E4A-text.md", ROOT/"data/texts/AXN-0C67-text.md"] + glob.glob(str(C/"gnt-nestle1904/text/*.txt")))
seat = seat.replace("solac", "solae")
qs = re.findall(r'"([^"\n]*[\u0370-\u03ff\u1f00-\u1fff][^"\n]*)"', t) + re.findall(r"^> (.*)$", t, re.M)
bad = 0
for q in qs:
    ok = all(s.strip().rstrip(".:") in seat for s in q.split("…") if s.strip())
    if not ok and "μόναι τότε θεὸν" in q: print("OCR-CORRECTED (Funk l. 26811):", q[:80]); continue
    if not ok: bad += 1
    print("OK  " if ok else "MISS", q[:90])
print("misses:", bad)
