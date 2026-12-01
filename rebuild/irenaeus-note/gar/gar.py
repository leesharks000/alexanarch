"""Runs DESIGN.sealed.md, or with --v2 DESIGN-v2.sealed.md (hash checked first). Writes gar.json / gar_cases.tsv, or gar_v2.json / gar_v2_cases.tsv."""
import csv, json, hashlib, collections, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
V2 = "--v2" in sys.argv; args = [a for a in sys.argv[1:] if a != "--v2"]
for d in (["DESIGN.sealed"] + (["DESIGN-v2.sealed"] if V2 else [])):
    assert hashlib.sha256((H / (d + ".md")).read_bytes()).hexdigest() == (H / (d + ".sha256")).read_text().split()[0], d + " changed"
TSV = pathlib.Path(args[0] if args else "/tmp/fetch/macula/macula-greek/Nestle1904/tsv/macula-greek-Nestle1904.tsv")
SUF = "_v2" if V2 else ""
R = list(csv.DictReader(open(TSV, encoding="utf-8"), delimiter="\t"))
ID = {r["xml:id"]: i for i, r in enumerate(R)}
# entities: union-find over referent links, and proper nouns by lemma
par = list(range(len(R)))
def f(i):
    while par[i] != i: par[i] = par[par[i]]; i = par[i]
    return i
def u(a, b): par[f(a)] = f(b)
for i, r in enumerate(R):
    for x in r["referent"].split():
        if x in ID: u(i, ID[x])
prop = {}
for i, r in enumerate(R):
    if r["class"] == "noun" and r["type"] == "proper":
        if r["lemma"] in prop: u(i, prop[r["lemma"]])
        else: prop[r["lemma"]] = i
def ent(ids): return {f(ID[x]) for x in ids if x in ID}
FIN = {"indicative", "subjunctive", "optative", "imperative"}
CLAUSE_END = {",", ".", "·", ";"}
SENT_END = {".", "·", ";"}
def book(i): return R[i]["ref"].split()[0]
def agrees(v, n):
    if v["number"] == "singular": return n["number"] == "singular" or (n["number"] == "plural" and n["gender"] == "neuter")
    return n["number"] == "plural"
def clause_start(i):
    j = i
    while j > 0 and book(j - 1) == book(i) and R[j - 1]["after"].strip() not in CLAUSE_END: j -= 1
    return j
def sent_start(j):
    k = j
    while k > 0 and book(k - 1) == book(j) and R[k - 1]["after"].strip() not in SENT_END: k -= 1
    return k
def subject_of(v):
    if R[v]["subjref"]: return ent(R[v]["subjref"].split())
    cs = clause_start(v)
    for k in range(v - 1, cs - 1, -1):
        if R[k]["class"] in ("noun", "pron") and R[k]["case"] == "nominative": return {f(k)}
    for k in range(v + 1, len(R)):
        if R[k - 1]["after"].strip() in CLAUSE_END: break
        if R[k]["class"] in ("noun", "pron") and R[k]["case"] == "nominative": return {f(k)}
    return set()
def run(conj_lemma):
    out = []
    for v, r in enumerate(R):
        if r["class"] != "verb" or r["mood"] not in FIN or r["person"] != "third" or not r["subjref"]: continue
        cs = clause_start(v)
        if not any(R[k]["lemma"] == conj_lemma for k in range(cs, v)): continue
        if V2:
            ce = v
            while ce < len(R) - 1 and R[ce]["after"].strip() not in CLAUSE_END: ce += 1
            if any(x in ID and cs <= ID[x] <= ce for x in r["subjref"].split()): continue
        ss = sent_start(cs) if cs > 0 else 0
        span = range(ss, cs)
        if len(span) == 0 and cs > 0:
            span = range(sent_start(cs - 1), cs)
        adj = next((k for k in reversed(span) if R[k]["class"] in ("noun", "pron") and agrees(r, R[k])), None)
        prevv = next((k for k in reversed(span) if R[k]["class"] == "verb" and R[k]["mood"] in FIN), None)
        S = ent(r["subjref"].split())
        A = {f(adj)} if adj is not None else set()
        P = subject_of(prevv) if prevv is not None else set()
        if not A or not P: continue
        same = bool(A & P)
        out.append(dict(ref=r["ref"], verb=r["text"], adj=R[adj]["text"], adj_case=R[adj]["case"], adj_ref=R[adj]["ref"],
                        prev_verb=R[prevv]["text"], subj_ids=r["subjref"],
                        outcome="both" if (same and S & A) else "ADJ" if S & A else "PREV" if S & P else "other",
                        C=(R[adj]["case"] != "nominative" and not same)))
    return out
res = {}
rows = []
for lem, name in (("γάρ", "gar"), ("δέ", "de"), ("καί", "kai")):
    cases = run(lem)
    allc = collections.Counter(c["outcome"] for c in cases)
    cc = collections.Counter(c["outcome"] for c in cases if c["C"])
    res[name] = {"cases": len(cases), "all": dict(allc), "C": dict(cc), "C_n": sum(cc.values())}
    if name == "gar": rows = [c for c in cases if c["C"]]
res["prediction"] = "in C, the zero subject of a γάρ-clause takes PREV more often than ADJ"
res["prediction_held"] = res["gar"]["C"].get("PREV", 0) > res["gar"]["C"].get("ADJ", 0)
json.dump(res, open(H / f"gar{SUF}.json", "w"), ensure_ascii=False, indent=1)
with open(H / f"gar{SUF}_cases.tsv", "w", encoding="utf-8") as fo:
    fo.write("ref\tverb\toutcome\tadjacent\tadj_case\tprev_verb\n")
    for c in rows: fo.write(f"{c['ref']}\t{c['verb']}\t{c['outcome']}\t{c['adj']}\t{c['adj_case']}\t{c['prev_verb']}\n")
print(json.dumps(res, ensure_ascii=False, indent=1))
