"""After the reissue of #1823 as v1.1: record the working notebook v0.28 (PF and P0-P32) as a SUPPLEMENTARY file beside v0.27, in the form
of attach_supplementary.py, and mark v0.27 as the notebook as at v1.0. The v1.1 body links v0.28 in the www form. Run once, in its own commit.
    python3 rebuild/reissue-1823-v11/attach_notebook_v028.py"""
import json, hashlib, pathlib, sys, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / "data/attachments/ea-revfirst-paul-01"; A = "https://www.alexanarch.org/data/attachments/ea-revfirst-paul-01/"; F = "PAUL-WORKING-v0.28.md"
R = ROOT / "data/registry.json"; raw = R.read_text(encoding="utf-8"); reg = json.loads(raw)
e = next(d for d in reg["deposits"] if d["deposit_number"] == 1823)
assert e["version"].startswith("v1.1") and all(a["filename"] != F for a in e["attachments"])
old = next(a for a in e["attachments"] if a["filename"] == "PAUL-WORKING-v0.27.md")
old["note"] = old["note"].replace("The working notebook of the paper, v0.27", "The working notebook of the paper as at v1.0, v0.27")
e["attachments"].insert(0, {"filename": F, "url": A + F, "size": (D / F).stat().st_size, "sha256": hashlib.sha256((D / F).read_bytes()).hexdigest(),
    "ingested_inline": False, "ingestion_error": None,
    "note": "SUPPLEMENTARY. The working notebook of the paper as at v1.1, v0.28 (sections PF and P0–P32): P31, the author's ruling that the citation is the priority; P32, the collation of citing by first words. Not part of the full text."})
indent = 1 if raw.startswith("{\n \"") else None
R.write_text(json.dumps(reg, ensure_ascii=False, indent=indent, separators=None if indent else (",", ":")) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
subprocess.run([sys.executable, str(ROOT / "scripts/regenerate_surfaces.py")], check=True)
print(1823, len(e["attachments"]), "supplementary files recorded")
