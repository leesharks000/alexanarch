"""Stipulated countermodels: what an aggregate exclusion rate cannot identify. Every parameter is stipulated except the 0.6% rate,
which is SearchInject's own reported test false-quarantine rate (0.59-0.65%, Table III), applied here to populations it did not test.
    python3 -I countermodels.py --out results
"""
import argparse, json, math, pathlib
ap = argparse.ArgumentParser(); ap.add_argument("--out", default="results"); A = ap.parse_args(); O = pathlib.Path(A.out); O.mkdir(exist_ok=True)
R = {}
# Table 1: identical aggregate, unequal distribution
N, G, E = 100_000, 1_000, 600
R["table1"] = [{"allocation": "uniform", "other": 594, "group": 6}, {"allocation": "concentrated", "other": 100, "group": 500}]
for r in R["table1"]:
    assert r["other"] + r["group"] == E; r["overall"] = E / N; r["group_rate"] = r["group"] / G; r["other_rate"] = r["other"] / (N - G)
# placements against people
q = E / N; R["people"] = {"authors": 10_000, "placements_each": 10, "expected_all_excluded_independent": 10_000 * q ** 10,
                          "authors_all_excluded_concentrated": E // 10, "minority_size": 100, "minority_share_lost": (E // 10) / 100}
# repetition: three mechanisms over n = 50
n = 50; R["repetition"] = {"n": n, "independent_never_admitted": q ** n, "serial_gates_survive": (1 - q) ** n, "persistent_block_excluded": q}
# recurrence: exposure inheritance with renewal m
x0, sB = 0.01, 0.5; qA = (q - x0 * (1 - sB)) / (1 - x0); sA = 1 - qA
def run(m, T=20):
    x = [x0]
    for _ in range(T): x.append(m * x0 + (1 - m) * x[-1] * sB / (x[-1] * sB + (1 - x[-1]) * sA))
    return x
R["recurrence"] = {"x0": x0, "sB": sB, "sA": sA, "rows": {str(m): run(m)[-1] for m in (0, 0.1, 0.5, 1)}}
# closed form for m = 0: odds multiply by sB/sA each round
odds = lambda x: x / (1 - x); xT = run(0)[-1]
assert abs(odds(xT) - odds(x0) * (sB / sA) ** 20) / (odds(x0) * (sB / sA) ** 20) < 1e-9
# the measured rate on the reused pool after 20 rounds with no renewal
R["recurrence"]["measured_rate_after_20_no_renewal"] = xT * (1 - sB) + (1 - xT) * qA
R["recurrence"]["limit_rate"] = qA
json.dump(R, open(O / "countermodels-results.json", "w"), indent=1)
print(json.dumps(R, indent=1))
