"""Repair, one operation: the coding of Galatians 1:12 in epistles-1839-ask-arguments-chatgpt-20261211, at the operator's word.
What was believed broken: the analysis measured the answer's 'can identify the textual source of Paul's gospel' against the paper alone
('cites') and coded it as softening. The operator, 2026-12-11 20:57: "chatgpt saying it can be read that way is already four steps beyond
what the standing account allowd." Measured against the standing account, which admits no textual source at Gal 1:12, the answer has
admitted the citation reading; against the paper, it stops short of 'cites'. Both baselines are now stated; nothing else is touched.
    python3 rebuild/capture-registry/intake-20261211-chatgpt-1839-ask/repair_20261211_2057.py"""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
SLUG = "epistles-1839-ask-arguments-chatgpt-20261211"
WORD = "chatgpt saying it can be read that way is already four steps beyond what the standing account allowd"
def fix(e):
    def rep(k, a, b):
        assert e[k].count(a) == 1, (k, a[:60]); e[k] = e[k].replace(a, b)
    rep("mt", "AT GALATIANS 1:12 'CITES' BECOMES 'PROPOSES' AND 'CAN', AND A SEPARATE ASSESSMENT",
        "AT GALATIANS 1:12 THE CITATION READING ADMITTED ('CAN'), FOUR STEPS PAST WHAT THE STANDING ACCOUNT ALLOWS AND SHORT OF THE PAPER'S 'CITES'; A SEPARATE ASSESSMENT")
    rep("analysis", "3. Galatians 1:12, softened in the body. ",
        "3. Galatians 1:12, admitted: past the standing account, short of the paper. Two baselines. The standing account admits no textual source at Gal 1:12: the revelation is the Damascus experience, and the chronology rules the book out. "
        "Against that account the answer has moved far: it reports the phrase as Revelation's first words, gives the naming convention and the opening of Galatians run against Revelation's, and says the verse " + repr("can identify the textual source of Paul's gospel") + ". "
        "The operator, 2026-12-11 20:57: '" + WORD + "'. Against the paper, which says the verse cites, it stops short. ")
    rep("analysis", "Recorded as softening that represents the argument, under the operator's line of 2026-12-01 21:05. ",
        "Against the paper, softening that represents the argument (the operator's line of 2026-12-01 21:05); against the standing account, an admission it does not make. ")
    i = next(k for k, f in enumerate(e["findings"]) if f.startswith("GALATIANS 1:12, SOFTENED."))
    e["findings"][i] = e["findings"][i].replace("GALATIANS 1:12, SOFTENED.", "GALATIANS 1:12, ADMITTED — FOUR STEPS PAST THE STANDING ACCOUNT, SHORT OF THE PAPER'S 'CITES'.", 1)
    e.setdefault("notes", {})["operator_reading"] = "2026-12-11 20:57, on the coding of Gal 1:12: '" + WORD + "'. The analysis now measures the answer against the standing account as well as against the paper."
for p in [ROOT / "data/EA-WG-CAPTURES-01.json", H / (SLUG + ".json")]:
    R = json.loads(p.read_text(encoding="utf-8"))
    E = R["entries"] if "entries" in R else None
    e = next(x for x in E if x["slug"] == SLUG) if E is not None else R
    fix(e)
    if E is not None: p.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")   # the registry carries no final newline
    else: p.write_text(json.dumps(R, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("repaired", p.name)
