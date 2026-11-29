#!/usr/bin/env python3
"""One working document for the Feist run, collated from the files beside it. Nothing is rewritten: every part is lifted from the file named at its head, and the files stay as they are."""
import re, pathlib, importlib.util, io, contextlib
D = pathlib.Path(__file__).resolve().parent
def mod(n):
    s = importlib.util.spec_from_file_location(n, str(D/f"{n}.py")); m = importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
A, B = mod("build_run_longer"), mod("build_run_twelve")
wc = lambda s: len(re.findall(r"\S+", s))
def sec(f, start, stop=None, drop_head=True):
    """lines of file f from the heading that starts with `start` up to the heading that starts with `stop` (or the next heading of the same level)"""
    L = (D/f).read_text().split("\n"); i = next(k for k, l in enumerate(L) if l.startswith(start))
    lvl = len(start) - len(start.lstrip("#"))
    j = next((k for k in range(i+1, len(L)) if (L[k].startswith(stop) if stop else re.match(r"#{1,%d} " % lvl, L[k]))), len(L))
    return "\n".join(L[i+1 if drop_head else i:j]).strip()
def down(s, by=2):  # push headings down so a lifted part sits under this document's headings
    return re.sub(r"^(#+) ", lambda m: "#"*min(6, len(m.group(1))+by) + " ", s, flags=re.M)
def quote(s): return "\n".join("> " + l if l else ">" for l in s.split("\n"))

ORDER = ["1. The board", "2. The locker (a likeness)", "3. The county office", "4. The books", "9. The twelve", "10. The feed", "11. The journal",
         "12. Who was first", "13. The storehouse", "5. The great list", "6. The clinic", "14. The one that had read everything", "7. The front room", "8. The mornings after"]
SC = {**A.SC, **B.SC}; assert set(ORDER) == set(SC), set(SC) ^ set(ORDER)
life = "\n\n".join(f"**{n}**\n\n{quote(SC[n])}" for n in ORDER); lw = sum(wc(SC[n]) for n in ORDER)
v_long = sec("RUN-LONGER.md", "## 2. Back", "## 3.")
v1 = sec("RUN-VISION.md", "## 1. The passage"); v2 = sec("RUN-VISION-2.md", "## 1. The passage"); v4 = sec("RUN-VISION-4.md", "## 1. The passage")
files = sorted(p.name for p in D.glob("*.md")) + sorted("blind/" + p.name for p in (D/"blind").glob("*.md"))
NOTE = {
 "LEDGER.md": "68 rows from the five sources to the Feist Source, each quotation at its line; predictions scored.",
 "PLAN-20261128.md": "the day's plan and the rulings added to it at 17:44, 17:50, 19:28.",
 "PILOT-ban.md": "first pilot, kept-sentence method; stands as a cento.", "PACKS.md": "the early packs; their rule “mostly MADE has failed” is withdrawn.",
 "RUN-A.md": "the run of Pack A, kept-sentence method; stands as a cento.",
 "RUN-COLLISION.md": "the first run under the collision rule; its operators are §3.2 here, its two passages are inside scenes 2 and the first vision.",
 "RUN-LONG.md": "the middle-length run; its scenes are carried into RUN-LONGER.", "RUN-LONGER.md": "scenes 1–8 and the first vision; carried here whole (§1, §2.1, §4.1).",
 "RUN-TWELVE.md": "scenes 9–14; carried here whole (§1, §4.2).", "RUN-VISION.md": "first test of the vision grammar; passage carried here (§2.2).",
 "RUN-VISION-2.md": "the vision under Walt's cosmology; passage carried here (§2.3).", "RUN-VISION-3.md": "the vision in its own stock; developed in place into RUN-VISION-4.",
 "RUN-VISION-4.md": "the vision as it now stands; passage carried here (§2.4).", "VISION-GRAMMAR.md": "the vision's grammar; its operators carried here (§3.3).",
 "PARAMETERS.md": "the land, stations, frame, Antioch, rulings, the twelve; §§2, 4, 9 carried here (§3.1).",
 "BLIND-PACKS.md": "packs 1 and 2 as given to the readers.", "BLIND-PACK-3.md": "pack 3 as given; its instruction to name the followers was wrong (PARAMETERS §9).",
 "BLIND-RESULTS.md": "readers 1 and 2 checked; carried here (§5.1).", "BLIND-RESULTS-3.md": "reader 3 checked; carried here (§5.2).",
 "blind/READER-1-life-from-vision.md": "reader 1's told life from the vision, as returned.", "blind/READER-2-which-came-first.md": "reader 2's verdict on direction, as returned.",
 "blind/READER-3-episodes-from-vision.md": "reader 3's three episodes, as returned.", "predictions-outcome.md": "the ledger's predictions and how each came out.",
 "WORKING.md": "this document.",
}
for f in files:
    if f.startswith("REVIEW-"): NOTE[f] = "a reader's report as pasted, with the session's check of each claim."
miss = [f for f in files if f not in NOTE]; assert not miss, miss

o = f"""# The Feist run: one working document

Working file, not a deposit. Collated 2026-11-28, 21:31, at the author's word: “lets collare everything into one working doc”. Built by `build_working.py` from the files beside it. Parts 1 to 5 are lifted as they stand, each from the file named at its head; nothing in them is rewritten. Parts 6 and 7 are the session's list of what is open and of the files. The files stay as they are; when one of them changes, this document is rebuilt.

What it holds, in order:

1. The told life, all fourteen scenes, in the order of the story ({lw} words).
2. The visions: four, in the order they were made.
3. The rules: what is settled about the land and the twelve; the transform's operators; the vision's grammar.
4. The places of the source for every scene.
5. What the blind readers showed.
6. What is open.
7. Every file of the run, and what is in it.

---

## 1. The told life

From `RUN-LONGER.md` (scenes 1–8) and `RUN-TWELVE.md` (scenes 9–14). Scene numbers are the order of writing. The order below is the order of the story, as RUN-TWELVE §1 places it: 9–13 after the books; the great list and the clinic after the storehouse; 14 in the last year, before the front room. The order is the session's placing and is the author's to change.

{life}

{lw} words.

---

## 2. The visions

### 2.1 The first vision (the beast with seven windows)

From `RUN-LONGER.md` §2.

{v_long}

### 2.2 The first test of the vision grammar

From `RUN-VISION.md` §1.

{down(v1)}

### 2.3 The vision under Walt's cosmology

From `RUN-VISION-2.md` §1.

{down(v2)}

### 2.4 The vision as it now stands

From `RUN-VISION-4.md` §1, developed in place from RUN-VISION-3 at nine points.

{down(v4)}

No vision has yet been run backward from scenes 9–14.

---

## 3. The rules

### 3.1 What is settled about the land, the frame and the twelve

From `PARAMETERS.md` §2, §4 and §9.

#### The land, its seven stations, and the one adversary

{down(sec("PARAMETERS.md", "## 2. "), 3)}

#### The frame

{down(sec("PARAMETERS.md", "## 4. "), 3)}

#### The followers are the twelve

{down(sec("PARAMETERS.md", "## 9. "), 3)}

### 3.2 The transform's operators

From `RUN-COLLISION.md` §2.

{down(sec("RUN-COLLISION.md", "## 2. "), 3)}

### 3.3 The vision's grammar

From `VISION-GRAMMAR.md` §4 and §6.

{down(sec("VISION-GRAMMAR.md", "## 4. "), 3)}

#### After the first test

{down(sec("VISION-GRAMMAR.md", "## 6. "), 3)}

---

## 4. The places of the source

### 4.1 Scenes 1–8

From `RUN-LONGER.md` §1.

{sec("RUN-LONGER.md", "### The places of the source", "### The passage")}

### 4.2 Scenes 9–14

From `RUN-TWELVE.md` §3.

{sec("RUN-TWELVE.md", "## 3. ")}

---

## 5. The blind readers

Each reader was given one file and no other. Their outputs are saved as returned under `blind/`. The readers reported that the author's stored context was present in their sessions and that they did not draw on it; that is a limit on the word “blind”.

### 5.1 Readers 1 and 2

From `BLIND-RESULTS.md`.

{down(sec("BLIND-RESULTS.md", "# ", "\\x00", drop_head=True))}

### 5.2 Reader 3

From `BLIND-RESULTS-3.md`.

{down(sec("BLIND-RESULTS-3.md", "# ", "\\x00", drop_head=True))}

---

## 6. What is open

1. The order of the fourteen scenes in §1 is the session's placing.
2. No vision has been run backward from scenes 9–14. The storehouse, the two years that will not go in order, and the column in Trace's book are in no vision.
3. Of the vision's grammar, V11 (what is heard and what is seen do not match) and V12 (the same span told again) are untried.
4. In the vision as it stands, the ghost, the leaves, the bicycle and its chain, the ring, the youngest and the moon have not been unfolded into told scenes by the session; reader 3 unfolded three episodes of its own.
5. A blind check of the other direction (a told life given first, the vision made from it, and a reader asked which came first) has not been run. Only the case where the compressed text is the later one was tested.
6. Six of the twelve act once only in scenes 9–14: Morrow, Glas, Wells, Fraction, Cranes, Spellings.
7. From RUN-TWELVE §6: whether scene 12's two years read as an event; scene 13's cause is drawn from the collision and reports no notice.

---

## 7. The files

| File | Words | What is in it |
|---|---|---|
"""
for f in files:
    if f == "WORKING.md": continue
    o += f"| `{f}` | {wc((D/f).read_text())} | {NOTE[f]} |\n"
(D/"WORKING.md").write_text(o); print(wc(o), "words;", lw, "told life")
