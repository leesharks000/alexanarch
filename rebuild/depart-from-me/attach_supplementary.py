"""After the mint of Depart from Me (EA-TSE-DEPART-01): record the census notebook v0.48 as a SUPPLEMENTARY file on the registry entry,
in the form of rebuild/paul-standalone/attach_supplementary.py, then bring the derived surfaces into agreement. The body links it in the
www form; the mint did not ingest it. Run once, in its own commit.
    python3 rebuild/depart-from-me/attach_supplementary.py <number>"""
import json, hashlib, pathlib, sys, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[2]; N = int(sys.argv[1])
D = ROOT / "data/attachments/ea-tse-depart-01"; A = "https://www.alexanarch.org/data/attachments/ea-tse-depart-01/"
NOTES = {"DEPART-CENSUS-NOTEBOOK-v0.48.md": "SUPPLEMENTARY. The working notebook of the paper, Depart from Me: The New Testament Census, v0.48 (3–4 December 2026): the line, page or record for every count and quotation, the census codes, the desks' items, and the reviews checked. Not part of the full text."}
R = ROOT / "data/registry.json"; raw = R.read_text(encoding="utf-8"); reg = json.loads(raw)
e = next(d for d in reg["deposits"] if d["deposit_number"] == N)
assert e["title"].startswith("Depart from Me"), e["title"]
assert not e.get("attachments"), "attachments already recorded"
e["attachments"] = [{"filename": f, "url": A + f, "size": (D / f).stat().st_size, "sha256": hashlib.sha256((D / f).read_bytes()).hexdigest(),
                     "ingested_inline": False, "ingestion_error": None, "note": n} for f, n in NOTES.items()]
indent = 1 if raw.startswith("{\n \"") else None
R.write_text(json.dumps(reg, ensure_ascii=False, indent=indent, separators=None if indent else (",", ":")) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
subprocess.run([sys.executable, str(ROOT / "scripts/regenerate_surfaces.py")], check=True)
print(N, len(e["attachments"]), "supplementary files recorded")
