"""PLAN-W5: ON-only features of the Q2 voltage pass in the Wow's six channels and their mirror, against 1,000 random six-sets."""
import json, numpy as np, os
H = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(H, "../quiet/q2-result.json")))
on = np.zeros(64, int); off = np.zeros(64, int)
for t in R["tests"].values():
    for f in t["on"]: on[f["coarse"]] += 1
    for f in t["off"]: off[f["coarse"]] += 1
W5 = [5, 6, 14, 19, 26, 30]; MIR = [59, 58, 50, 45, 38, 34]; rng = np.random.default_rng(5)
ctrl = np.array([on[rng.choice(64, 6, replace=False)].sum() for _ in range(1000)])
out = {"on_per_coarse": on.tolist(), "off_per_coarse": off.tolist()}
for n, s in (("W5", W5), ("mirror", MIR)):
    c = int(on[s].sum()); out[n] = {"channels": s, "on_only": c, "off_only": int(off[s].sum()), "share_of_controls_below": float((ctrl < c).mean()), "share_at_or_above": float((ctrl >= c).mean()),
                                     "found": [dict(f, test=k) for k, t in R["tests"].items() for f in t["on"] if f["coarse"] in s]}
    print(n, s, "ON-only", c, "OFF-only", out[n]["off_only"], "| controls median", float(np.median(ctrl)), "| share of controls at or above %.2f" % out[n]["share_at_or_above"])
json.dump(out, open(os.path.join(H, "w5.json"), "w"), indent=1)
