"""Counts quoted in NOTE-VI-VII.md, and a check that every quotation in the note is in its source."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]; D = R / "rebuild/secret-works-1"
A = (D / "received/ASTRONOMERS-ACCOUNT-article.md").read_text(encoding="utf-8")
B = (D / "received/ASTRONOMERS-ACCOUNT-PAPER-COMBINED.md").read_text(encoding="utf-8")
T = (R / "data/texts/AXN-0CA6-text.md").read_text(encoding="utf-8")   # 1773
N = (R / "data/texts/AXN-0695-text.md").read_text(encoding="utf-8")   # 1605
def body(t):
    k = max(t.find("**Works cited**"), t.find("## Works cited")); return t[:k] if k > 0 else t
a, b = body(A), body(B)
eng = lambda t: len(re.findall(r"\b[A-Za-z][A-Za-z'’-]*\b", t)); grk = lambda t: len(re.findall(r"[Ͱ-Ͽἀ-῿]+", t))
c = lambda p, t, f=re.I: len(re.findall(p, t, f))
rows = {"english": (eng(b), eng(a)), "greek": (grk(b), grk(a)), "dependenc-": (c(r"(?<![Ii]n)\bdependen", b, 0), c(r"(?<![Ii]n)\bdependen", a, 0)),
 "direction": (c(r"\bdirection", b), c(r"\bdirection", a)), "production": (c(r"\bproduction", b), c(r"\bproduction", a)), "biograph-": (c("biograph", b), c("biograph", a)),
 "failure words": (c(r"rebut|defeat|withdrawn|not performed|\bowed\b", b), c(r"rebut|defeat|withdrawn|not performed|\bowed\b", a)), "verif-": (c("verif", b), c("verif", a)),
 "first person": (c(r"\b(I|my)\b", b, 0), c(r"\b(I|my)\b", a, 0)),
 "added names": tuple(sum(t.count(n) for n in ["Beere", "Simplicius", "Judson", "Gutas"]) for t in (b, a)),
 "removed names": tuple(sum(t.count(n) for n in ["Lefkowitz", "Düring", "Jaeger", "Bartholomew", "Albert", "Siger", "Hermippus"]) for t in (b, a))}
for k, v in rows.items(): print(f"{k:16s} VII {v[0]:5d}   VI {v[1]:5d}")
print("greek share", round(100 * rows["greek"][0] / sum(x[0] for x in (rows["english"], rows["greek"]))), round(100 * rows["greek"][1] / sum(x[1] for x in (rows["english"], rows["greek"]))))
S = lambda t: [s.strip() for s in re.split(r"(?<=[.;:?])\s+", re.sub(r"\s+", " ", t)) if len(s.split()) >= 8]
k = lambda s: re.sub(r"[^a-zα-ω]+", "", s.lower()); nb = k(b); sa = S(a)
print("VI sentences", len(sa), "opening as a VII sentence does", sum(k(s)[:60] in nb for s in sa))
note = (D / "NOTE-VI-VII.md").read_text(encoding="utf-8")
flat = lambda t: re.sub(r"\s+", " ", t.replace("**", "").replace("*", "")); src = {"A": flat(A), "B": flat(B), "T": flat(T), "N": flat(N)}
bad = [q for q in re.findall(r"\"([^\"]{12,})\"", note) if not any(flat(q) in s or flat(q).replace("'", "\"") in s for s in src.values())]
print("quotations not found in VI, VII, #1773 or #1605:", len(bad)); [print("  ", q[:110]) for q in bad]
