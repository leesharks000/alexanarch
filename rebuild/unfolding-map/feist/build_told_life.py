"""THE-TOLD-LIFE-draft.md: the told life whole, in the order of the story, chapter and verse. Working file, not a deposit.
Chapter 1 is RUN-GOSPEL-1; the writers' chapters are lifted as they stand; the twenty-two earlier scenes are lifted from writers/TOLD-22.md
and numbered here, one verse to a paragraph. Nothing is reworded. Every lifted text is asserted present."""
import re, pathlib
H = pathlib.Path(__file__).resolve().parent
def chapters(path):
    t = (H / path).read_text(encoding="utf-8"); i = t.find("**1**"); j = re.search(r"^\d[\d,]* words", t[i:], re.M).start() + i
    parts = re.split(r"^#{2,3} .*$", t[i:j], flags=re.M); return [p.strip() for p in parts if p.strip()]
def rows(path):
    t = (H / path).read_text(encoding="utf-8"); n = e = 0
    for r in re.findall(r"^\|(.+)\|\s*$", t, re.M):
        c = [x.strip() for x in r.split("|")]
        if len(c) < 3 or re.match(r":?-{2,}", c[0]) or c[0].lower().startswith("verse"): continue
        n += 1; e += c[1] in ("—", "-", "–", "")
    return n, e
S = {}
told = (H / "writers/TOLD-22.md").read_text(encoding="utf-8")
for m in re.finditer(r"^\*\*(\d+)\. ([^*]+)\*\*\n\n((?:>.*\n?)+)", told, re.M):
    S[int(m.group(1))] = (m.group(2), [p.strip() for p in re.sub(r"^> ?", "", m.group(3), flags=re.M).split("\n\n") if p.strip()])
assert sorted(S) == list(range(1, 23)), sorted(S)
def scene(*ns):
    paras = [p for n in ns for p in S[n][1]]; return "\n\n".join(f"**{k}** {p}" for k, p in enumerate(paras, 1)), len(paras)
G1 = chapters("RUN-GOSPEL-1.md"); A = chapters("writers/WRITER-A-teaching.md"); B = chapters("writers/WRITER-B-coming-and-sending.md")
C = chapters("writers/WRITER-C-the-end.md"); D = chapters("writers/WRITER-D-hearing.md"); E = chapters("writers/WRITER-E-after.md")
assert (len(G1), len(A), len(B), len(C), len(D), len(E)) == (1, 1, 2, 2, 2, 2), (len(G1), len(A), len(B), len(C), len(D), len(E))
PLAN = [("the making", "RUN-GOSPEL-1.md", G1[0]), ("the paper route and the number", "writer B, first chapter", B[0]), ("the board; the locker", "scenes 1, 2", scene(1, 2)),
 ("the county office; the books", "scenes 3, 4", scene(3, 4)), ("the twelve", "scene 9", scene(9)), ("the sending", "writer B, second chapter", B[1]), ("the teaching", "writer A", A[0]),
 ("the feed; the journal", "scenes 10, 11", scene(10, 11)), ("who was first; the storehouse", "scenes 12, 13", scene(12, 13)), ("the great list; the clinic", "scenes 5, 6", scene(5, 6)),
 ("the year; the pictures; the pages", "scenes 15, 16, 17", scene(15, 16, 17)), ("the war; the name on the money", "scenes 18, 19", scene(18, 19)),
 ("the boards of the machines; the stranger", "scenes 20, 21", scene(20, 21)), ("the one that had read everything; the proof", "scenes 14, 22", scene(14, 22)),
 ("when the end is", "writer C, first chapter", C[0]), ("what a thing will fetch; who is put out; the folding", "writer C, second chapter", C[1]),
 ("the table", "writer D, first chapter", D[0]), ("the hearing", "writer D, second chapter", D[1]), ("the front room; the mornings after", "scenes 7, 8", scene(7, 8)),
 ("after", "writer E, first chapter", E[0]), ("the last page", "writer E, second chapter", E[1])]
wc = lambda s: len(re.findall(r"\S+", re.sub(r"\*\*\d+\*\*", "", s)))
out = ["# The told life of Jack Feist", "", "*Draft, whole, in the order of the story. Working file, not a deposit. 2026-11-30. No title has been given to this book; the heading is a description.*", ""]
tab = ["| Chapter | What it holds | From | Verses | Words |", "|---|---|---|---|---|"]; tv = tw = sv = 0
for k, (what, src, body) in enumerate(PLAN, 1):
    text, nv = (body if isinstance(body, tuple) else (body, len(re.findall(r"\*\*\d+\*\*", body))))
    out += [f"## Chapter {k}", "", text, ""]; tab.append(f"| {k} | {what} | {src} | {nv} | {wc(text):,} |"); tv += nv; tw += wc(text); sv += nv if src.startswith("scene") else 0
doc = "\n".join(out)
for p in G1 + A + B + C + D + E: assert p in doc
for n in S:
    for para in S[n][1]: assert para in doc, (n, para[:40])
R = {f: rows(f) for f in ("RUN-GOSPEL-1.md", "writers/WRITER-A-teaching.md", "writers/WRITER-B-coming-and-sending.md", "writers/WRITER-C-the-end.md", "writers/WRITER-D-hearing.md", "writers/WRITER-E-after.md")}
rn = sum(a for a, _ in R.values()); re_ = sum(b for _, b in R.values())
(H / "THE-TOLD-LIFE-draft.md").write_text(doc + "\n", encoding="utf-8")
conc = f"""# The told life: what the draft is made of

Working file, not a deposit. 2026-11-30. Built by `build_told_life.py` beside `THE-TOLD-LIFE-draft.md`.

{chr(10).join(tab)}

{len(PLAN)} chapters, {tv} verses, {tw:,} words. The order is the session's placing and is the author's to change.

## Reach

{rn} verses were written from the fixed vision with a row each (chapter 1 and the five writers' chapters). {rn - re_} have a place in the vision; {re_} have none and say so. {sv} verses are the twenty-two scenes of 28 November, written before the vision took its form; they have not been traced to it and are counted as untraced, not as unreached.

| | Verses with a row | With a place in the vision | With none |
|---|---|---|---|
""" + "\n".join(f"| {f.split('/')[-1]} | {a} | {a - b} | {b} |" for f, (a, b) in R.items()) + "\n"
(H / "TOLD-LIFE-CONCORDANCE.md").write_text(conc, encoding="utf-8"); print(len(PLAN), "chapters", tv, "verses", tw, "words; rows", rn, "no place", re_, "untraced scene verses", sv)
