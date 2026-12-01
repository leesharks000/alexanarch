"""Check every Greek run of three or more words, and every italic Latin run of three or more words, in the note against the seats.
Matching ignores accents, breathings, case, punctuation and the scan's ae/œ/long-s misreadings. Prints each quotation with HELD or MISSING."""
import re, unicodedata as U, pathlib, glob, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
C = ROOT / "data/corpora"
def norm(s):
    s = "".join(c for c in U.normalize("NFD", s) if not U.combining(c)).lower().replace("ς", "σ")
    s = s.replace("æ", "ae").replace("œ", "oe")
    s = re.sub(r"[^\w]+", " ", s); return re.sub(r"\s+", " ", s).strip()
def latin(s): return norm(s).replace("ae", "e").replace("j", "i").replace("v", "u")
seats = ["eusebius-historia-ecclesiastica/text/historia-ecclesiastica.txt", "eusebius-historia-ecclesiastica-lake/text/historia-ecclesiastica.txt", "irenaeus-adversus-haereses/text/harvey-ii.ocr.txt",
         "justin-dialogus/text/*.txt", "lxx-swete/text/*.txt", "gnt-nestle1904/text/*.txt", "josephus/text/CA.txt",
         "diodorus-bibliotheca/text/*.txt", "athenaeus/original/perseus/*.xml", "remembrance-dossier/text/dio-orationes.txt"]
EXTRA = ["/tmp/greek/First1KGreek/data/tlg1271/tlg006/*grc*.xml", "/tmp/greek/First1KGreek/data/tlg1419/tlg001/*grc*.xml", "/tmp/greek/canonical-greekLit/data/tlg0555/tlg004/*grc*.xml"]  # open corpora, read in place
G = ""
for x in EXTRA:
    for f in glob.glob(x): G += " " + re.sub(r"<[^>]+>", " ", open(f, encoding="utf-8", errors="ignore").read())
for pat in seats:
    for f in glob.glob(str(C / pat)): G += " " + open(f, encoding="utf-8", errors="ignore").read()
G = re.sub(r"-\s*\n\s*", "", G)  # rejoin hyphenated line breaks
NG = norm(G); NL = latin(G)
note = (ROOT / "rebuild/irenaeus-note/HE-WAS-SEEN-draft.md").read_text(encoding="utf-8")
greek = re.findall(r"[Ͱ-Ͽἀ-῿’'][Ͱ-Ͽἀ-῿’'\s,·.…]{12,}", note)
bad = 0
for g in sorted(set(x.strip(" ,·.…") for x in greek)):
    parts = [p for p in re.split(r"…", g) if len(norm(p).split()) >= 2]
    if len(norm(g).split()) < 3: continue
    ok = all(norm(p) in NG for p in parts)
    bad += not ok; print("HELD   " if ok else "MISSING", g[:110])
for l in sorted(set(re.findall(r"\*([A-Za-z][A-Za-z ,…\[\]]{14,})\*", note))):
    if len(l.split()) < 3 or not re.search(r"\b(est|fuisset|ait|vidit|viderat|Johannes|enim|autem|qui|in Apocalypsi)\b", l): continue
    parts = [re.sub(r"\[|\]", "", p) for p in l.split("…") if len(p.split()) >= 2]
    ok = all(latin(p) in NL for p in parts)
    bad += not ok; print("HELD   " if ok else "MISSING", "LAT", l[:110])
print("missing:", bad)
