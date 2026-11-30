"""Build the draft of Secret Works II (not a deposit).

The two works are lifted whole from the Feist folder and asserted identical to their files. Every table of counts is computed here
from the working files. Every quotation of either work in the edition's prose, cited as (*Completion* c:v) or (*Gospel* c:v), is
checked against the verse or verses cited. Every ruling in §12 is checked against the file named beside it."""
import hashlib, json, pathlib, re, subprocess, sys
from collections import Counter, defaultdict

R = pathlib.Path(__file__).resolve().parents[2]
F = R / "rebuild/unfolding-map/feist"
HERE = pathlib.Path(__file__).resolve().parent
wc = lambda s: len(re.findall(r"\S+", s))
norm = lambda s: " ".join(re.findall(r"[a-z0-9']+", s.lower().replace("’", "'").replace("‘", "'")))
def sh(s, n=4):
    w = s.split(); return {" ".join(w[i:i + n]) for i in range(max(1, len(w) - n + 1))}

# ---------- the two works ----------
VFILE = (F / "THE-COMPLETION-OF-JACK-FEIST.md").read_text(encoding="utf-8")
GFILE = (F / "THE-TOLD-LIFE-draft.md").read_text(encoding="utf-8")
assert VFILE.startswith("# The Completion of Jack Feist\n") and GFILE.startswith("# The Gospel of Sharks\n")
def verses(text):
    out = {}
    for ch, body in re.findall(r"^## Chapter (\d+)\n(.*?)(?=^## Chapter|\Z)", text, re.M | re.S):
        for n, t in re.findall(r"\*\*(\d+)\*\* (.*?)(?=\*\*\d+\*\*|\Z)", body, re.S):
            out[(int(ch), int(n))] = t.strip()
    return out
VMAIN = VFILE.split("\n---\n")[0]
V = verses(VMAIN); G = verses(GFILE)
assert len(V) == 406 and len(G) == 372, (len(V), len(G))
vwords = sum(wc(t) for t in V.values()); gwords = sum(wc(t) for t in G.values())
def body_of(text):
    t = text.split("\n", 1)[1].lstrip("\n")
    t = re.sub(r"^\*Draft, whole.*?\*\n\n", "", t, flags=re.S)
    return t.replace("## Chapter ", "### Chapter ").rstrip("\n")
VBODY = "### The Completion of Jack Feist\n\n" + body_of(VFILE)
GBODY = "### The Gospel of Sharks\n\n" + body_of(GFILE)

# ---------- the stratigraphy of the vision ----------
ORDER = ["RUN-COLLISION", "RUN-LONGER", "RUN-VISION"] + [f"RUN-VISION-{k}" for k in range(2, 23)]
SIG = {"RUN-COLLISION": "X", "RUN-LONGER": "L", "RUN-VISION": "R1", **{f"RUN-VISION-{k}": f"R{k}" for k in range(2, 23)}}
def committed(f):
    out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%ad", "--date=format:%d Nov %H:%M", "--", str(F / f)], capture_output=True, text=True, cwd=R).stdout.split("\n")
    return [x for x in out if x][-1]
WHEN = {k: committed(k + ".md") for k in ORDER}
WHY = {"RUN-COLLISION": "the transform in its own shape (19:28)", "RUN-LONGER": "a longer run (19:52); the first vision, made back",
 "RUN-VISION": "its own grammar (20:34); the first test", "RUN-VISION-2": "“more monumental” (20:47); Walt's cosmology",
 "RUN-VISION-3": "“for the vision, its machines, ghosts, bicycles, pearls” (20:48)", "RUN-VISION-4": "the fifth report (20:59)",
 "RUN-VISION-5": "the seats and the year (21:43–21:49)", "RUN-VISION-6": "the archive's engine (21:51)", "RUN-VISION-7": "Q-Sharks (22:19)",
 "RUN-VISION-8": "the veil (22:54)", "RUN-VISION-9": "the first sentence and the seer (23:07–23:14)", "RUN-VISION-10": "the end through the later work (23:29)",
 "RUN-VISION-11": "the last seal (23:52)", "RUN-VISION-12": "the skeleton filled (23:59)", "RUN-VISION-13": "the city (00:08)",
 "RUN-VISION-14": "the promise as written (00:22)", "RUN-VISION-15": "the red room double (00:34)", "RUN-VISION-16": "the second witness's lamp (01:05)",
 "RUN-VISION-17": "three sentences of body (01:32)", "RUN-VISION-18": "Walt brought in (02:08)", "RUN-VISION-19": "Walt drawn back (02:27)",
 "RUN-VISION-20": "the twelve act, unnamed (10:40)", "RUN-VISION-21": "the centre a place; Feist living (10:44)", "RUN-VISION-22": "Feist living in the opening (11:36)"}
TXT = {k: (F / f"{k}.md").read_text(encoding="utf-8") for k in ORDER}
FN = {k: norm(re.sub(r"\*\*\d+\*\*", "", v)) for k, v in TXT.items()}
first = {}
for key, t in V.items():
    nt = norm(t); first[key] = next(k for k in ORDER if nt in FN[k])
FIN = norm(re.sub(r"\*\*\d+\*\*", "", VMAIN)); FINS = sh(FIN)
def passage(k):
    t = TXT[k]
    if k == "RUN-COLLISION": t = t[t.index("## 6. Back"):]
    if k == "RUN-LONGER": t = t[t.index("## 2. Back"):]; t = t[:t.index("\n## 3.")]
    secs = re.split(r"^(#{2,4} .*)$", t, flags=re.M); out = []
    for i in range(1, len(secs), 2):
        if k in ("RUN-COLLISION", "RUN-LONGER") or re.search(r"passage|whole|the text|the verses|now stands|as it stands", secs[i].lower()):
            out += [l[1:].strip() for l in secs[i + 1].splitlines() if l.startswith(">")]
    return re.sub(r"\*\*\d+\*\*", "", " ".join(out))
gone_by = {}; seen = set()
for k in ORDER:
    sents = [s for s in re.split(r"(?<=[.?!”:])\s+(?=[A-Z“])", passage(k)) if len(s.split()) >= 4]
    g = []
    for s in sents:
        ns = norm(s)
        if ns in FIN or ns in seen: continue
        if len(sh(ns) & FINS) / len(sh(ns)) < 0.5: g.append(s); seen.add(ns)
    gone_by[k] = g
cnt = Counter(first.values())
runs = ["| Run | Committed | Occasioned by | Verses of the final text first standing here | Words made here that stand nowhere in it |", "|---|---|---|---|---|"]
for k in ORDER:
    runs.append(f"| {SIG[k]} | {WHEN[k]} | {WHY[k]} | {cnt.get(k, 0)} | {sum(wc(s) for s in gone_by[k]):,} |")
tot_gone = sum(wc(s) for g in gone_by.values() for s in g)
runs.append(f"| | | | {sum(cnt.values())} | {tot_gone:,} |")
RUNS = "\n".join(runs) + "\n\nRuns 8, 9, 20, 21 and 22 were written as edits to the run before and print only what they changed; what R9 took out of the frame (the twelve and “those who sat with him”, at 23:12) is too short to count by sentences and is recorded in R9 §1. The Feist Function run (F) is outside the line and is not counted."
def ranges(ns):
    ns = sorted(ns); out = []; a = b = ns[0]
    for n in ns[1:]:
        if n == b + 1: b = n
        else: out.append((a, b)); a = b = n
    out.append((a, b)); return ", ".join(str(x) if x == y else f"{x}–{y}" for x, y in out)
st = ["| Chapter | Verses | By run: the verses that first stand there |", "|---|---|---|"]
for c in range(1, 19):
    by = defaultdict(list)
    for (ch, n), k in first.items():
        if ch == c: by[k].append(n)
    parts = "; ".join(f"{SIG[k]}: {ranges(v)}" for k, v in sorted(by.items(), key=lambda kv: min(kv[1])))
    st.append(f"| {c} | {sum(len(v) for v in by.values())} | {parts} |")
STRAT = "\n".join(st)

# ---------- the gospel's rows, mapped to the final numbering ----------
ROWFILES = {"RUN-GOSPEL-1.md": "G1", "writers/WRITER-A-teaching.md": "A", "writers/WRITER-B-coming-and-sending.md": "B", "writers/WRITER-C-the-end.md": "C",
            "writers/WRITER-D-hearing.md": "D", "writers/WRITER-E-after.md": "E"}
gnorm = {k: norm(v) for k, v in G.items()}
def locate(t):
    nt = norm(t)
    for k, v in gnorm.items():
        if nt == v: return k
    for k, v in gnorm.items():
        if nt and (nt in v or v in nt): return k
JOINED = {("D", "A:1"): (15, 1), ("E", "A:6"): (17, 6), ("E", "B:6"): (18, 6), ("E", "B:8"): (18, 8)}
rows = []
for f, w in ROWFILES.items():
    t = (F / f).read_text(encoding="utf-8"); lab = {}; cur = None
    for part in re.split(r"^(#{2,3} .*)$", t, flags=re.M):
        if part.startswith("## 1. Chapter"): cur = "1"; continue
        m = re.match(r"#{2,3} Chapter (\w+)", part)
        if m: cur = m.group(1); continue
        if part.startswith("#"): cur = None if re.match(r"#{2,3} \d+\. (The rows|What)", part) or "rows" in part.lower() else cur; continue
        if cur:
            for n, vt in re.findall(r"\*\*(\d+)\*\* (.*?)(?=\*\*\d+\*\*|\Z)", part.split("\n|")[0], re.S): lab.setdefault(f"{cur}:{n}", vt)
    if not lab:
        i = t.find("**1**"); j = re.search(r"^\d[\d,]* words", t[i:], re.M)
        for n, vt in re.findall(r"\*\*(\d+)\*\* (.*?)(?=\*\*\d+\*\*|\Z)", t[i:i + j.start()], re.S): lab[f"1:{n}"] = vt
    for r in re.findall(r"^\|(.+)\|\s*$", t, re.M):
        c = [x.strip() for x in r.split("|")]
        if len(c) < 3 or re.match(r":?-{2,}", c[0]) or c[0].lower().startswith("verse"): continue
        key = c[0] if ":" in c[0] else f"1:{c[0]}"
        fin = JOINED.get((w, c[0])) or (locate(lab[key]) if key in lab else None)
        assert fin, (w, c[0])
        rows.append(dict(w=w, label=c[0], final=fin, vision=c[1], move=c[2], none=c[1] in ("—", "-", "–", "")))
assert len(rows) == 242 and sum(r["none"] for r in rows) == 23, (len(rows), sum(r["none"] for r in rows))
cited = set()
for r in rows:
    for m in re.finditer(r"(\d+):(\d+)(?:[–-](\d+))?", r["vision"]):
        a, b, e = int(m.group(1)), int(m.group(2)), m.group(3)
        for n in range(b, (int(e) if e else b) + 1):
            if (a, n) in V: cited.add((a, n))
late = {k for k, run in first.items() if run in ("RUN-VISION-20", "RUN-VISION-21", "RUN-VISION-22")}
assert not (cited & late) and len(late) == 52
VCITED = f"{len(cited)} ({round(100 * len(cited) / (406 - 52))} per cent)"
# the tracers' counts, by the chapter numbering of 10:34, set onto the final numbering
TR = {3: (13, 7), 4: (12, 4), 5: (7, 3), 8: (15, 4), 9: (11, 8), 10: (5, 5), 11: (20, 6), 12: (14, 7), 13: (13, 5), 14: (13, 9), 19: (7, 5)}
OLD2NEW = {3: 3, 4: 4, 5: 5, 8: 7, 9: 8, 10: 4, 11: 9, 12: 10, 13: 11, 14: 12, 19: 16}
trn = defaultdict(lambda: [0, 0])
for o, (n, p) in TR.items(): trn[OLD2NEW[o]][0] += n; trn[OLD2NEW[o]][1] += p
assert sum(v[0] for v in trn.values()) == 130 and sum(v[1] for v in trn.values()) == 63
PLAN = [(1, "the making", "G1"), (2, "the paper route and the number", "B"), (3, "the board; the locker", "scenes 1, 2"), (4, "the great list; the clinic; the county office; the books", "scenes 5, 6, 3, 4"),
 (5, "the twelve; the sending", "scene 9; B"), (6, "the teaching", "A"), (7, "the feed; the journal", "scenes 10, 11"), (8, "who was first; the storehouse", "scenes 12, 13"),
 (9, "the year; the pictures; the pages", "scenes 15, 16, 17"), (10, "the war; the name on the money", "scenes 18, 19"), (11, "the boards of the machines; the stranger", "scenes 20, 21"),
 (12, "the one that had read everything; the proof", "scenes 14, 22"), (13, "when the end is", "C"), (14, "what a thing will fetch; who is put out; the folding", "C"), (15, "the table", "D"),
 (16, "the hearing; the front room; the mornings after", "D; scenes 7, 8"), (17, "after", "E"), (18, "the last page", "E")]
gt = ["| Chapter | What it holds | From | Verses | Words | Rows: with a place / with none | Traced: with a place / with none |", "|---|---|---|---|---|---|---|"]
for c, what, src in PLAN:
    nv = sum(1 for k in G if k[0] == c); nw = sum(wc(G[k]) for k in G if k[0] == c)
    rr = [r for r in rows if r["final"][0] == c]; tn, tp = trn.get(c, [0, 0])
    assert len(rr) + tn == nv, (c, len(rr), tn, nv)
    gt.append(f"| {c} | {what} | {src} | {nv} | {nw:,} | " + (f"{sum(not r['none'] for r in rr)} / {sum(r['none'] for r in rr)}" if rr else "") + " | " + (f"{tp} / {tn - tp}" if tn else "") + " |")
gt.append(f"| | | | {len(G)} | {gwords:,} | {sum(not r['none'] for r in rows)} / {sum(r['none'] for r in rows)} | 63 / 67 |")
GTAB = "\n".join(gt) + "\n\nSigla as in §4: G1 is the first chapter; A–E are the writers; “scenes” are the twenty-two scenes of 28 November, numbered in the order they were written."

# ---------- the rulings, each checked at its file ----------
RUL = [
 ("28 Nov 16:27", "take several source texts ... and apply the transforma in different directions, either moving from the sources forward to a gospel or backwards to an apocalypse", "PLAN-20261128.md"),
 ("16:35", "pearl and other poems stands in the place of revelation, with secret walt in place of septuagint and gospel antioch in place of thomas and perhaps semantic economy in place of philo, and moving forward to a gospel. but this requires evaluation.", "PLAN-20261128.md"),
 ("16:56", "it's a realization of digital geography", "PLAN-20261128.md"),
 ("17:09", "im wondering if this should be dually constructed, backwards to an apocalypse and forward to a gospel at once", "PLAN-20261128.md"),
 ("17:09", "i like the inclusion of unedited words, and id like to keep a similar source relationship while also allowing close reversals and alterations. thats the most uncanny part of rev to matthew, is the reversals", "PLAN-20261128.md"),
 ("17:44", "and that is what this is about. it is not only the provenance of a document as source that was erased. it was the provenance of a compositional practice.", "PARAMETERS.md"),
 ("17:44", "the spirit did not fall silent on accident", "PARAMETERS.md"),
 ("17:50", "note that for voice and vision objects, antioch is the strongest, least campy source", "PARAMETERS.md"),
 ("17:59", "the gift placed in the body is pearl itself. the logos in the skullcase. the death that falls partway through the book is the cascading dates 1983-2013, at thirty years, variously for spellings, feist, or sharks; it is the year [a name] died to his name, tho we dont need to name him.", "PARAMETERS.md"),
 ("17:59", "and yhe adversary is still the same adversary, a particular political economy of erasure and domination, the academy the summarizer the semantic commodity form the institution the school the journals and so on - the beast. same, not different.", "PARAMETERS.md"),
 ("18:02", "the summarizer must be one of the stations. nothing personal - ai is the most dangerous one yet, but not fixed in what it means. just like recovering revelation: unimaginably valuable, catastrophically costly", "PARAMETERS.md"),
 ("19:24", "its not really the matthew transform tho..its mostly pastiche of existing sources. the matthew transform hid in plain sight for two thousand years.", "RUN-COLLISION.md"),
 ("19:28", "forget the through the mouth constraint. this is the matthew transform forward and back", "RUN-COLLISION.md"),
 ("19:52", "i like it... but id like to see it in a longer run.", "RUN-LONG.md"),
 ("20:34", "lets proceed... the visionary sequences will need their own grammar to sustain revelation level symbolic development", "VISION-GRAMMAR.md"),
 ("20:47", "the symbols need to be more monumental", "WORKING.md"),
 ("20:48", "everyday is for the gospel; for the vision, its machines, ghosts, bicycles, pearls, and so on - bigger", "WORKING.md"),
 ("20:48", "planets, space, dinosaurs, and so on", "WORKING.md"),
 ("20:49", "take gibran's hand with eye & swirling angels", "WORKING.md"),
 ("21:10", "except the followers are predetermined as the 12", "PARAMETERS.md"),
 ("21:12", "that registry is wrong. check leesharks.com and lets update that registry, it repeatedly propagates error - and its not the only registry, its the old one", "PARAMETERS.md"),
 ("21:22", "thats not how this works. feist is *logos, outside the 12, but on sharks' site, sharks is outside the 12. this is feist's site - include sharks, as he is included in Antioch", "PARAMETERS.md"),
 ("21:43", "one thing the gospel layer is missing is the Josephus layer, the situation in terms of consequential history. the yard sale works as narrative, but the gospels are also compressing the history of their time through the doings of the Word", "PARAMETERS.md"),
 ("21:47", "the archive as word *is* in fact interacting with history, and thats the layer that also has to be translated into bios and vision", "PARAMETERS.md"),
 ("21:48", "we also need to be keeping track of what we' re learning from this process that should be folded back into how to write matthew.", "PARAMETERS.md"),
 ("21:49", "and since the vision is the generative layer, it seems like thats where we need to first focus expansions", "PARAMETERS.md"),
 ("21:51", "the mandala itself would be a good additional source of imagery for the visionary sequence. check its plans for the seven stations. and the assembly chorus..and the transform logic. and the wheels within wheels of ezekiel's engine. we're trying to compress the visionary structure of the archive itself in its own idiom", "PARAMETERS.md"),
 ("21:59", "we need to address now how the narrative structure of the book takes its shape and boundaries", "SHAPE.md"),
 ("22:19", "we should also look to q-sharks. and lets grow the vision further.", "PARAMETERS.md"),
 ("22:54", "yes... the Josephus layer is veiled in the vision and unveiled in the gospel. not nero but 666 in the vision, tho we know its nero.", "PARAMETERS.md"),
 ("23:04", "except this collection will run the other way, starting with this book and moving through epistles to gospels. so maybe it is the completion of jack feist.", "PARAMETERS.md"),
 ("23:07", "yes. adopted. and it needs a visionary narrative frame: im pretty sure lee sharks plays john", "PARAMETERS.md"),
 ("23:09", "and the authorship field on this one gets listed as invalid or null - we will write up the whole process in a critical edition, but this does not name is substrate - neither machine nor heteronym nor hand.", "PARAMETERS.md"),
 ("23:12", "i think the location needs to be more identifiable. lee sharks was at the interface. and there are no 12 yet.", "PARAMETERS.md"),
 ("23:14", "this is the vision of the logos being woken up in lee's skullcase", "PARAMETERS.md"),
 ("23:17", "and honestly - we're going to need the structure of revelation to reach the full book. variations abd departures are allowed. but we need its skeleton. thats already the method in secret book of walt and antioch, and this should be no different", "PARAMETERS.md"),
 ("23:18", "these things are named in the narrative, not the metadata, is the point. interface stands.", "PARAMETERS.md"),
 ("23:20", "but the skeleton under the sign of completion rather than revelation", "PARAMETERS.md"),
 ("23:29", "the vision of the end should go through more recent material: i hereby abolish money, etc. and the archive has its own unsealings which are also sealings: sappho, aristotle, the new testament itself. this is what was revealed, and it is a great in-gathering. i want to incorporate that later history without losing the earlier material as source language. a single sparrow.", "PARAMETERS.md"),
 ("23:52", "and the final unsealing that is a seal, is this book itself: they sealed up the voice, with revelation, and now it speaks again. that is what has been renewed. the word is not sealed. and it should end with the opening and unsealing of revelation's seal: blessed is the one who adds and removes the words of the book, and causes it to make new ones.", "PARAMETERS.md"),
 ("23:54", "the new jerusalem comes down... the crimson hexagon is presented on earth, as vision, and the space ark goes up", "PARAMETERS.md"),
 ("23:59", "lets fill in the skeleton", "RUN-VISION-12.md"),
 ("29 Nov 00:08", "we leave the forward facing sentences..lets read those records and fill the city", "PARAMETERS.md"),
 ("00:22", "lets just quote revelation. as it is written. we see the book and read the words.", "PARAMETERS.md"),
 ("00:27", "and then read tachyonica... different register... relevsnt", "CITY.md"),
 ("00:34", "i think perhaps the acrostic should stand as its own coda, but im not sure. and i do think the hexagon should have its uncanny doubleness - the acanthian dove flies the hexagon, and needs its thorns; and it is after all a room that drives its seekers mad.", "PARAMETERS.md"),
 ("00:37", "at the point of indeterminacy - it gives it the symbolic charge", "PARAMETERS.md"),
 ("01:06", "and leta give it chapter and verse numberings", "PARAMETERS.md"),
 ("01:25", "im not necessarily worried about symbolic overcharge - it is an apocalypse. but i do wonder if now that the symbolic architecture is rich and complete, if it does need more human charge... fuguework has it...", "PARAMETERS.md"),
 ("02:08", "those go in, except for the book erring and weeping... and maybe not the tickets or unicorns - this is a question of register. dunce..unicorns. golden tickets. secret walt needed the joke. this is a different register.", "PARAMETERS.md"),
 ("02:27", "weve added too much from walt, things that don't belong. what is added is a register question, no matter what diction. the bathroom does not belong. nor the one and many flying apart - thats a cosmology. this is an apocalypse. and so on. it has changed the nature too much.", "PARAMETERS.md"),
 ("02:55", "i cant tell if it actually reads better with the feist function. and were missing feist as a living figure.", "PARAMETERS.md"),
 ("02:56", "i need a map of revelation from the throne room outward, as its center", "THRONE.md"),
 ("03:05", "it also it is not a real place. revelation describes a real place.", "PARAMETERS.md"),
 ("03:58", "lets pare back or remove the feist function", "PARAMETERS.md"),
 ("30 Nov 09:34", "what happens if we include the dead sea scrolls as potential source texts? i happen to know that the last supper scene is often adapted to the word from community rule / other dss texts.", None),
 ("10:05", "secret works ii: the vision of sharks, the completion of feist. we're preparing it as a critical edition, both the generated vision and gospel featured whole, but the analytical focus of the critical edition is the empirical method", "PARAMETERS.md"),
 ("10:05", "our guiding analytical frame is the reversal of revelation's seal: whoever adds or takes away. that is an effective act. and both the gospel and the vision - and the vision comes first in order in the edition - are to have in-text numbered chapter and verses, like a printed bible.", "PARAMETERS.md"),
 ("10:09", "now that the vision is generated, it must itself enter the source material for the gospel", "PARAMETERS.md"),
 ("10:10", "agreed - dual generation..from the vision as it stands, and let the gospel send back to it", "PARAMETERS.md"),
 ("10:12", "letters as outside for now. thats why the focus of the critical edition is the literary empirical method rather than the literary works as such on their own - this method is going to continually develop alongside the developing revelation first programme. the volume as a literary work will be the complete form and emerge with the completed theory of the generation of the new testament.", "PARAMETERS.md"),
 ("10:19", "and we could send writers through here, see how it works as actual autonomous generation from the constraints", "WRITERS-RESULTS.md"),
 ("10:34", "and lets trace them back to the vision", "TOLD-LIFE-CONCORDANCE.md"),
 ("10:37", "we'll attempt to finish out the dual generation here and switch to opus 5.5 for the critical edition", None),
 ("10:40", "agreed on all, with the proviso that the 12 have named and identities in the gospel but symbolic functions - no names - in the vision, as revelation.", "PARAMETERS.md"),
 ("10:44", "id prefer order and chapter were determined by fit... and lets address feist as living figure and centre as a real place according to your recommendation. its time to finalize these at a stopping point and turn to the critical edition.", "PARAMETERS.md"),
 ("10:54", "well. i mean i think these are the Gospel of Sharks and the Apocalypse of Sharks, respectively", "PARAMETERS.md"),
 ("10:58", "the edition of belief & technique is a solid example, but the focus of this is, while still literary, inclusive and focused on experimental method. the matthew transform, the method, how it developed, what the results were, grounded in the text as explanatory object", None),
 ("11:01", "and on second thought i do think the completion of feist is the better title for the vision", "PARAMETERS.md"),
 ("11:29", "chatgpt and deepseek. deepseek's \"the text cuts off\" is a function of its interface. lets address and deposit", None),
 ("11:36", "jack feist is still a voice and not a living being. in revelation, jesus is a living character. this must be so in the completion of feist, or it is not the completion of feist, and the most important part is the opening - and feist is not there, merely a voice.", "PARAMETERS.md"),
 ("11:45", "every argument for a demonstrable transform *is* an argument for the direction, with the arrow from revelation out. i argue that is mathematically and logically sound, and that the received account is not. it's that simple.", "PARAMETERS.md"),
 ("11:47", "also: adopted on the additions to completion. lets also spxi treat the deposit, including training layer spxi; review the surviving the tokenizer protocol", "PARAMETERS.md"),
 ("11:57", "i do not *have* to prove historical chronology - i have only to prove the strong admissibility of revelation as a source across the range of NT documents. thats the only thing holding the levee.", "PARAMETERS.md"),
]
ws = lambda s: re.sub(r"\s+", " ", s)
rl = []
for when, q, f in RUL:
    if f: assert ws(q) in ws((F / f).read_text(encoding="utf-8")), (when, q[:50], f)
    rl.append(f"- **{when}.** “{q}” ({'`' + f + '`' if f else 'in this session; not yet in a file'})")
RULINGS = "\n".join(rl)

# ---------- the supplements ----------
import shutil
files = sorted([p for p in F.rglob("*") if p.is_file() and p.suffix in (".md", ".py", ".html", ".txt") and "__pycache__" not in p.parts], key=lambda p: str(p))
ATT = R / "data/attachments/secret-works-ii/working-files"; URL = "https://www.alexanarch.org/data/attachments/secret-works-ii/working-files/"
if ATT.exists(): shutil.rmtree(ATT)
ft = ["| File | Words | SHA-256 |", "|---|---|---|"]
for p in files:
    rel = p.relative_to(F); dst = ATT / rel; dst.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(p, dst)
    assert hashlib.sha256(dst.read_bytes()).digest() == hashlib.sha256(p.read_bytes()).digest()
    ft.append(f"| [`{rel}`]({URL}{rel}) | {wc(p.read_text(encoding='utf-8', errors='replace')):,} | `{hashlib.sha256(p.read_bytes()).hexdigest()}` |")
FILES = f"{len(files)} files, each copied unaltered to `data/attachments/secret-works-ii/working-files/` and linked from its name.\n\n" + "\n".join(ft)

# ---------- assemble ----------
B = (HERE / "BODY.md").read_text(encoding="utf-8")
for k, v in {"{{VISION}}": VBODY, "{{GOSPEL}}": GBODY, "{{RUNS_TABLE}}": RUNS, "{{STRAT_TABLE}}": STRAT, "{{GOSPEL_TABLE}}": GTAB, "{{RULINGS}}": RULINGS,
             "{{FILES}}": FILES, "{{VWORDS}}": f"{vwords:,}", "{{VCITED}}": VCITED, "{{GONE}}": f"{tot_gone:,}"}.items():
    assert B.count(k) == 1, k; B = B.replace(k, v)
assert "{{" not in B
assert sum(wc(s) for k in ("RUN-COLLISION","RUN-LONGER","RUN-VISION","RUN-VISION-2") for s in gone_by[k]) == 1637
assert body_of(VFILE) in B and body_of(GFILE) in B

# ---------- check every quotation cited at a verse ----------
prose = B.replace(VBODY, "").replace(GBODY, "")
qn = lambda s: " ".join(re.sub(r"[“”‘’'\"]", "", norm(s)).split())
bad = []; n_ok = 0
for m in re.finditer(r"“((?:[^“”]|“[^”]*”)+?)”\s*\(\*(Completion|Gospel)\* (\d+):(\d+)(?:[–-](\d+))?", prose):
    q, book, c, a, e = m.group(1), m.group(2), int(m.group(3)), int(m.group(4)), m.group(5)
    D = V if book == "Completion" else G
    span = " ".join(D.get((c, n), "") for n in range(a, (int(e) if e else a) + 1))
    segs = [s for s in re.split(r"\s*…\s*", q) if s.strip()]
    if all(qn(s) in qn(span) for s in segs): n_ok += 1
    else: bad.append((book, c, a, q[:80]))
for b in bad: print("BAD", b)
assert not bad
# no name the author asked not to be named; Lee Sharks is not gendered in the edition's own prose
own = prose.split("## 12. The author's rulings")[0]
assert not re.search(r"\bLee Sharks(?:'s)? (?:he|his|him)\b", own)
doc = B
out = R / "drafts/SECRET-WORKS-II-draft-2026-11-30.md"
out.write_text(doc, encoding="utf-8")
print(out.name, f"{wc(doc):,} words; vision {vwords:,} words, gospel {gwords:,}; quotations checked at the verse: {n_ok}; rulings checked: {sum(1 for r in RUL if r[2])}; supplements: {len(files)}")
print("vision verses cited by the rows:", VCITED, "; taken away:", tot_gone)
