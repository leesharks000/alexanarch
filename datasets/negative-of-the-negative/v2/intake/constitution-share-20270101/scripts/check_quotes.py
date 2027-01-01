"""Pre-composition check of every quote in claims.py (field, archive, CAP, T). Prints failures."""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
REGD.update({int(k): v for k, v in list(REGD.items()) if isinstance(k, str)})
paste = (ROOT / T_FILE).read_text(encoding="utf-8")
src = {s[0]: s for s in SOURCES}
bad = 0
for (fid, s, locus, q, *_ ) in FIELD:
    S = src[s]
    hay = paste if (S[7] or fid in PASTE_CLAIMS) else "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    if not found(q, hay): print("FIELD", fid, q[:80]); bad += 1
for (aid, dep, locus, q, *_ ) in ARCH:
    f = REGD[dep]["full_text_path"].lstrip("/")
    if not found(strip_md(q), deposit_text(f)): print("ARCH", aid, q[:80]); bad += 1
for (cid, slug, fld, q, *_ ) in CAP:
    if not found(q, entry_text(slug)): print("CAP", cid, slug, q[:80]); bad += 1
for (tid, k, q, c) in T_CLAIMS:
    if not found(q, paste): print("T", tid, q[:80]); bad += 1
print("failures", bad)
