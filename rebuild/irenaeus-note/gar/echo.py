"""Runs ECHO.sealed.md (hash checked). Writes echo.json and echo_cases.tsv."""
import csv, json, hashlib, collections, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((H / "ECHO.sealed.md").read_bytes()).hexdigest() == (H / "ECHO.sealed.sha256").read_text().split()[0]
R = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else "/tmp/fetch/macula/macula-greek/Nestle1904/tsv/macula-greek-Nestle1904.tsv", encoding="utf-8"), delimiter="\t"))
ID = {r["xml:id"]: i for i, r in enumerate(R)}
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
CE, SE = {",", ".", "·", ";"}, {".", "·", ";"}
bk = lambda i: R[i]["ref"].split()[0]
def cstart(i):
    j = i
    while j > 0 and bk(j - 1) == bk(i) and R[j - 1]["after"].strip() not in CE: j -= 1
    return j
def cend(i):
    j = i
    while j < len(R) - 1 and bk(j + 1) == bk(i) and R[j]["after"].strip() not in CE: j += 1
    return j
def sstart(i):
    j = i
    while j > 0 and bk(j - 1) == bk(i) and R[j - 1]["after"].strip() not in SE: j -= 1
    return j
FIN = {"indicative", "subjunctive", "optative", "imperative"}
out = []
for v, r in enumerate(R):
    if r["class"] != "verb" or r["mood"] not in FIN or r["voice"] != "passive" or r["person"] != "third" or not r["subjref"]: continue
    cs, ce = cstart(v), cend(v)
    if any(x in ID and cs <= ID[x] <= ce for x in r["subjref"].split()): continue
    s0 = sstart(cs - 1) if cs > 0 and sstart(cs) == cs else sstart(cs)
    act = next((k for k in range(v - 1, s0 - 1, -1) if R[k]["class"] == "verb" and R[k]["lemma"] == r["lemma"] and R[k]["voice"] == "active"), None)
    if act is None: continue
    if R[act]["subjref"]: B = {f(ID[x]) for x in R[act]["subjref"].split() if x in ID}
    else: B = set()
    ae = cend(act)
    obj = next((k for k in range(act + 1, ae + 1) if R[k]["class"] in ("noun", "pron") and R[k]["case"] == "accusative"), None)
    O = {f(obj)} if obj is not None else set()
    S = {f(ID[x]) for x in r["subjref"].split() if x in ID}
    oc = "BEARER" if S & B else "OBJECT" if S & O else "other"
    out.append({"ref": r["ref"], "passive": r["text"], "active": R[act]["text"], "active_ref": R[act]["ref"], "object": R[obj]["text"] if obj is not None else "", "outcome": oc})
res = {"cases": len(out), "outcomes": dict(collections.Counter(o["outcome"] for o in out))}
json.dump(res, open(H / "echo.json", "w"), ensure_ascii=False, indent=1)
with open(H / "echo_cases.tsv", "w", encoding="utf-8") as fo:
    fo.write("ref\tpassive\tactive\tactive_ref\tobject\toutcome\n")
    for o in out: fo.write("\t".join(o[k] for k in ("ref", "passive", "active", "active_ref", "object", "outcome")) + "\n")
print(json.dumps(res, ensure_ascii=False)); print(open(H / "echo_cases.tsv").read())
