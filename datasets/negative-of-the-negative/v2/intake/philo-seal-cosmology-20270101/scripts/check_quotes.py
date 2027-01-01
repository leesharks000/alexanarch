"""Quick pre-build check of every quote in claims.py (the build repeats it)."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
src = {s[0]: s for s in SOURCES}
bad = []
for f in FIELD:
    hay = "\n".join((INTAKE / "sources" / x).read_text(encoding="utf-8") for x in src[f[1]][5])
    if not found(f[3], hay): bad.append(f[0])
for a in ARCH:
    if not found(strip_md(a[3]), deposit_text(REGD[a[1]]["full_text_path"].lstrip("/"))): bad.append(a[0])
for c in CAP:
    if not found(c[3], entry_text(c[1])): bad.append(c[0])
T = entry(SLUG_T)["transcript"]
for t in T_CLAIMS:
    if not found(t[2], T): bad.append(t[0])
raw = (ROOT / RAW_T).read_text(encoding="utf-8")
for b in B_O:
    if b.get("snippet") and not found(b["snippet"], raw): bad.append(("B_O", b["n"]))
print("bad:", bad)
