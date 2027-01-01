"""Copy, verbatim, the sections of the seated Philo (EA-CORPORA-01/07, #1505: data/corpora/philo/text/, Cohn-Wendland via
First1KGreek) that the row quotes, each with its file, section label, character offset in the file and the file's sha256.
Writes sources/BR-seated-philo-seal-passages.txt and sources/seated-records.json. Deterministic.
   /tmp/py312/python3 -I seat_excerpts.py"""
import pathlib, hashlib, json, re
ROOT = pathlib.Path(__file__).resolve().parents[6]
SRC = ROOT / "data/corpora/philo/text"
OUT = pathlib.Path(__file__).resolve().parents[1] / "sources"
WANT = [("tlg001-De_opificio_mundi.txt", "De_opificio_mundi", [6, 16, 17, 18, 19, 20, 24, 25, 34, 129, 134]),
        ("tlg024-De_specialibus_legibus_lib_i_iv_.txt", "De_specialibus_legibus_lib_i_iv_", [47, 48]),
        ("tlg014-De_migratione_Abrahami.txt", "De_migratione_Abrahami", [103]),
        ("tlg010-De_plantatione.txt", "De_plantatione", [18]),
        ("tlg004-De_sacrificiis_Abelis_et_Caini.txt", "De_sacrificiis_Abelis_et_Caini", [65])]
out, recs = [], {}
for fn, lab, secs in WANT:
    t = (SRC / fn).read_text(encoding="utf-8")
    recs[fn] = {"path": f"data/corpora/philo/text/{fn}", "sha256": hashlib.sha256(t.encode("utf-8")).hexdigest(), "sections": {}}
    # sections are labelled "<lab> <n>\t"; the first occurrence of a number is the first book's (Spec. 1)
    marks = [(m.start(), int(m.group(1))) for m in re.finditer(re.escape(lab) + r" (\d+)\t", t)]
    for n in secs:
        i = next(k for k, (p, s) in enumerate(marks) if s == n)
        a = marks[i][0]; b = marks[i + 1][0] if i + 1 < len(marks) else len(t)
        seg = t[a:b].strip()
        recs[fn]["sections"][str(n)] = {"offset": a, "chars": len(seg)}
        out.append(f"[{fn} · §{n} · offset {a}]\n{seg}\n")
(OUT / "BR-seated-philo-seal-passages.txt").write_text("\n".join(out), encoding="utf-8")
(OUT / "seated-records.json").write_text(json.dumps(recs, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "sections")
