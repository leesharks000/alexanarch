"""Repair (2027-01-02): a false finding in most-polemical-pieces-week-chatgpt-20270101, seated the same night by TACHYON.
Belief: the capture's analysis says ChatGPT inverted the 21 denials of #1895 by giving them to the conditioned query. It did not.
Evidence: #1895 §5.1 calls the confirmatory question 'the plain question', but that question already carries a clause pointing
the answer to the archive (§4.1, §6.1), and §8.6 names the same member the conditioned one: 'For 21 of the confirmatory concepts
the conditioned member denies the concept exists'. ChatGPT's line ('21 of 39 archive concepts denied under the conditioned-query
experiment') is the record's. The analysis also called the quoted query 'the conditioned (quoted) query'; quoted is the third level.
Repair mode: only the misstatement is revised; each new quotation is asserted against the seated text of #1895 or the transcript.
    python3 rebuild/capture-registry/repair-20270102-polemical-figure/repair.py [--apply]"""
import json, sys, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[3]; REG = ROOT / "data/EA-WG-CAPTURES-01.json"
REGD = {int(x["deposit_number"]): x for x in json.load(open(ROOT / "data/registry.json"))["deposits"]}
sp = lambda s: re.sub(r"\s+", " ", s)
def seat(n): return sp(re.sub(r"\]\([^)]*\)", "", (ROOT / f"data/texts/AXN-{REGD[n]['hex']}-text.md").read_text(encoding="utf-8")).replace("*", ""))
SLUG = "most-polemical-pieces-week-chatgpt-20270101"
WHY = ("the analysis called the figure inverted; #1895 gives the 21 denials to the conditioned member (§8.6), which its §5.1 calls "
       "'the plain question' because it carries the clause pointing to the archive (§4.1, §6.1); TACHYON's misreading of §5.1")
E = [
 ("analysis",
  "2. One figure inverted. Round 1: '21 of 39 archive concepts denied under the conditioned-query experiment.' The record (#1895 §5.1): 'Of 39 concepts scored, the plain question failed on 28. On 21 it denied the concept existed; on 7 it answered with someone else's.' The 21 denials are the plain query's; the conditioned (quoted) query is the one that restored them. The next two lines are right",
  "2. The figures at the record's counts. Round 1: '21 of 39 archive concepts denied under the conditioned-query experiment.' The record (#1895 §8.6): 'For 21 of the confirmatory concepts the conditioned member denies the concept exists'; its §5.1 calls the same question 'the plain question', which 'already carries a clause pointing the answer to \"the archive that developed it\"' (§6.1). (Corrected 2027-01-02: as first seated, this item called the figure inverted.) The next two lines are right too",
  [], {1895: ["For 21 of the confirmatory concepts the conditioned member denies the concept exists", "Its plain question already carries a clause pointing the answer to \"the archive that developed it.\""]}),
 ("d", "with one figure inverted and every byline reduced to 'Sharks'", "with the figures at the record's counts and every byline reduced to 'Sharks'", [], {}),
 ("d_full", "with one figure inverted and every byline reduced to 'Sharks'", "with the figures at the record's counts and every byline reduced to 'Sharks'", [], {}),
 ("findings", "; ONE FIGURE INVERTED: THE 21 DENIALS GIVEN TO THE CONDITIONED QUERY, WHERE THE RECORD HAS THEM AT THE PLAIN ONE.",
  "; ITS FIGURES AT THE RECORD'S COUNTS (21 OF 39 DENIED UNDER THE CONDITIONED QUESTION, #1895 §8.6).", [], {}),
]
def run(apply):
    d = json.loads(REG.read_text(encoding="utf-8")); e = next(x for x in d["entries"] if x["slug"] == SLUG); log = []
    for f, old, new, tchk, dchk in E:
        for c in tchk: assert c in (e.get("transcript") or ""), c
        for n, cs in dchk.items():
            T = seat(n)
            for c in cs: assert sp(c) in T, (n, c)
        v = e.get(f)
        if isinstance(v, list):
            hit = [i for i, x in enumerate(v) if isinstance(x, str) and old in x]
            if not hit and any(isinstance(x, str) and new in x for x in v): continue
            assert len(hit) == 1, (f, old[:40]); v[hit[0]] = v[hit[0]].replace(old, new)
        else:
            if new in v and old not in v: continue
            assert v.count(old) == 1, (f, old[:60]); e[f] = v.replace(old, new)
        log.append({"slug": SLUG, "date": "2027-01-02", "field": f, "was": old, "now": new, "why": WHY})
    print(len(log), "edits")
    if apply:
        (pathlib.Path(__file__).parent / "repairs.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        REG.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
run("--apply" in sys.argv)
