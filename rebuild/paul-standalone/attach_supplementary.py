"""After the mint of Erasing the Reader (EA-REVFIRST-PAUL-01): record its supplementary files on the registry entry, in the form of the
SUPPLEMENTARY entries of #1658 (filename, www URL, size, sha256, not ingested, a note), then bring the derived surfaces into agreement.
The files are linked from the body in the www form and were not ingested by the mint. Run once, in its own commit.
    python3 rebuild/paul-standalone/attach_supplementary.py <number>"""
import json, hashlib, pathlib, sys, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[2]; N = int(sys.argv[1])
D = ROOT / "data/attachments/ea-revfirst-paul-01"; A = "https://www.alexanarch.org/data/attachments/ea-revfirst-paul-01/"
NOTES = {
 "PAUL-WORKING-v0.27.md": "SUPPLEMENTARY. The working notebook of the paper, v0.27 (sections PF and P0–P30): every sealed design, count, failed forecast and correction, with the reviews checked at P20 and P30. Not part of the full text.",
 "plate-1-chrysostom-pg61-614.jpg": "SUPPLEMENTARY. Plate 1: Chrysostom, In epistulam ad Galatas, PG 61:614 (Internet Archive patrologiae_cursus_completus_gr_vol_061, leaf 630). Not part of the full text.",
 "plate-2-fell-1702-p175.jpg": "SUPPLEMENTARY. Plate 2: Fell, A Paraphrase and Annotations upon all St. Paul's Epistles, 3rd ed., 1702, p. 175 (bim_eighteenth-century_a-paraphrase-and-annotat_1702, leaf 188). Not part of the full text.",
 "plate-3-jerome-vallarsi-pl26-387-388.jpg": "SUPPLEMENTARY. Plate 3: Jerome, In Gal., with Vallarsi's apparatus, PL 26:387–388 (sanctieusebiihie07jero, leaf 177). Not part of the full text.",
 "plate-4-findlay-1893-p57.jpg": "SUPPLEMENTARY. Plate 4: Findlay, The Epistle to the Galatians, 1893, p. 57 (epistletogalatia48find, leaf 68). Not part of the full text.",
 "plate-5-tregelles-1867-p43.jpg": "SUPPLEMENTARY. Plate 5: Tregelles, Canon Muratorianus, 1867, p. 43 (canonmuratorianu00treg, leaf 58). Not part of the full text.",
 "plate-6-tregelles-1867-p44.jpg": "SUPPLEMENTARY. Plate 6: Tregelles, Canon Muratorianus, 1867, p. 44 (canonmuratorianu00treg, leaf 59). Not part of the full text."}
R = ROOT / "data/registry.json"; reg = json.load(open(R, encoding="utf-8"))
e = next(d for d in reg["deposits"] if d["deposit_number"] == N)
assert e["title"].startswith("Erasing the Reader"), e["title"]
assert not e.get("attachments"), "attachments already recorded"
e["attachments"] = [{"filename": f, "url": A + f, "size": (D / f).stat().st_size, "sha256": hashlib.sha256((D / f).read_bytes()).hexdigest(),
                     "ingested_inline": False, "ingestion_error": None, "note": n} for f, n in NOTES.items()]
raw = R.read_bytes(); R.write_text(json.dumps(reg, ensure_ascii=False, separators=(",", ":")) + ("\n" if raw.endswith(b"\n") else ""), encoding="utf-8")
subprocess.run([sys.executable, str(ROOT / "scripts/regenerate_surfaces.py")], check=True)
print(N, len(e["attachments"]), "supplementary files recorded")
