"""Seats two sources used by He Was Seen (EA-REVFIRST-IRENAEUS-01), 2026-12-01:
  macula-greek-nestle1904: MACULA Greek Linguistic Datasets, Nestle 1904 TSV (Biblica, CC BY 4.0), commit 8423afe, the data of the γάρ and
    root-echo tests (rebuild/irenaeus-note/gar/).
  eusebius-historia-ecclesiastica-lake: Eusebius, Historia ecclesiastica, Greek of the Loeb edition (Lake, Oulton, Lawlor), Perseus
    canonical-greekLit tlg2018.tlg002.perseus-grc2, commit 6d7829c: the second edition of HE 3.18 and 5.8 beside Dindorf.
Originals are copied unchanged; the Eusebius TEI is reduced to plain text with book/chapter/section markers, notes dropped, nothing corrected."""
import hashlib, json, pathlib, re, shutil
ROOT = pathlib.Path(__file__).resolve().parents[2]; C = ROOT / "data/corpora"
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
# MACULA
d = C / "macula-greek-nestle1904"; (d / "original").mkdir(parents=True, exist_ok=True)
src = pathlib.Path("/tmp/fetch/macula/macula-greek")
shutil.copy(src / "Nestle1904/tsv/macula-greek-Nestle1904.tsv", d / "original/macula-greek-Nestle1904.tsv")
shutil.copy(src / "LICENSE.md", d / "original/LICENSE.md")
(d / "source.json").write_text(json.dumps({
 "corpus": "macula-greek-nestle1904", "seat": "EA-CORPORA (research seat, He Was Seen, 2026-12-01)",
 "title": "MACULA Greek Linguistic Datasets: Nestle 1904, word-level TSV with morphology, syntax roles, participant referents (subjref, referent)",
 "language": "grc", "license": {"payload": "© 2022–2024 Biblica, Inc., CC BY 4.0 (original/LICENSE.md); redistributed unchanged and attributed.", "record": "CC-BY-4.0 applies to this seat record."},
 "fetched": "2026-11-30", "origin": {"items": [{"source": "Clear-Bible / Biblica, MACULA Greek", "repository": "https://github.com/Clear-Bible/macula-greek",
   "commit": "8423afe47b9e8f24b7772e808af45c7159a6fe7e", "file": "Nestle1904/tsv/macula-greek-Nestle1904.tsv"}], "transport": "in-session fetch (Transport D)"},
 "research": "He Was Seen (EA-REVFIRST-IRENAEUS-01): the γάρ test and the root-echo test, rebuild/irenaeus-note/gar/",
 "normalization": "None: the TSV is seated as fetched."}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
(d / "MANIFEST.sha256").write_text("".join(f"{sha(p)}  {p.relative_to(d)}\n" for p in sorted((d / "original").iterdir())), encoding="utf-8")
# Lake Eusebius
e = C / "eusebius-historia-ecclesiastica-lake"; (e / "original/perseus").mkdir(parents=True, exist_ok=True); (e / "text").mkdir(exist_ok=True)
x = pathlib.Path("/tmp/greek/canonical-greekLit/data/tlg2018/tlg002/tlg2018.tlg002.perseus-grc2.xml")
shutil.copy(x, e / "original/perseus/" / x.name)
raw = x.read_text(encoding="utf-8"); body = raw[raw.find("<body"):]
body = re.sub(r"<note[^>]*>.*?</note>", " ", body, flags=re.S)
body = re.sub(r'<div[^>]*subtype="(book|chapter|section)"[^>]*n="([^"]*)"[^>]*>', lambda m: f"\n=== {m.group(1)} {m.group(2)} ===\n", body)
body = re.sub(r"<[^>]+>", " ", body); body = re.sub(r"[ \t]+", " ", body); body = re.sub(r"\n\s*\n+", "\n", body).strip() + "\n"
(e / "text/historia-ecclesiastica.txt").write_text(body, encoding="utf-8")
(e / "source.json").write_text(json.dumps({
 "corpus": "eusebius-historia-ecclesiastica-lake", "seat": "EA-CORPORA (research seat, He Was Seen, 2026-12-01)",
 "title": "Eusebius, Historia ecclesiastica, in Greek, the Loeb text (K. Lake, J. E. L. Oulton, H. J. Lawlor), Perseus Digital Library",
 "language": "grc", "license": {"payload": "Eusebius is public domain; the TEI is the Perseus Digital Library's (CC BY-SA 4.0), redistributed under the same licence and attributed.", "record": "CC-BY-4.0 applies to this seat record only."},
 "fetched": "2026-11-30", "origin": {"items": [{"source": "Perseus Digital Library, canonical-greekLit", "repository": "https://github.com/PerseusDL/canonical-greekLit",
   "commit": "6d7829caf172d43a109e89f918dfb18fbf48e3d1", "file": "data/tlg2018/tlg002/tlg2018.tlg002.perseus-grc2.xml"}], "transport": "in-session fetch (Transport D)"},
 "research": "He Was Seen (EA-REVFIRST-IRENAEUS-01): a second edition beside Dindorf (eusebius-historia-ecclesiastica) for HE 3.18 and 5.8",
 "works": {"count": 1, "list": [{"slug": "historia-ecclesiastica", "text": "text/historia-ecclesiastica.txt", "originals": ["original/perseus/" + x.name], "lines": body.count("\n")}]},
 "normalization": "TEI reduced to plain text, notes dropped, book/chapter/section markers kept. No text corrected by hand."}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
(e / "MANIFEST.sha256").write_text("".join(f"{sha(p)}  {p.relative_to(e)}\n" for p in sorted(list((e / 'original/perseus').iterdir()) + [e / 'text/historia-ecclesiastica.txt'])), encoding="utf-8")
t = (e / "text/historia-ecclesiastica.txt").read_text(encoding="utf-8")
for q in ("τὸν Ἰωάννην ἑορακότων", "οὐδὲ γὰρ πρὸ πολλοῦ χρόνου ἑωράθη"): print(q, q in t)
