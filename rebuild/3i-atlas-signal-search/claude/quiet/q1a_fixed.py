"""Amendment 1 to Q1a: tell fixed features from moving ones. For each tier-4 ON-only (OFF-only) feature the three ON (OFF) scans are read
again around it and the brightest bin taken per row; fixed = within +-1 bin of the scan's median in >= 80% of rows, in each of the three scans.
    python3 q1a_fixed.py      (writes q1a-fixed.json; resumable per unit)"""
import json, os, glob, numpy as np, q1a
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "q1a-fixed.json")
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
for p in sorted(glob.glob(os.path.join(HERE, "q1a", "*.json"))):
    u = json.load(open(p)); key = os.path.basename(p)[:-5]
    if key in res: continue
    todo = {"on": u["tiers"]["on_only_4"], "off": u["tiers"]["off_only_4"]}
    if not (todo["on"] or todo["off"]): res[key] = {"on_fixed": 0, "on_moving": 0, "off_fixed": 0, "off_moving": 0, "fixed": []}; continue
    c, n, k = u["cad"], u["node"], u["coarse"]; X = {}
    for i, s in enumerate(q1a.CAD[c]):
        d = q1a.op(q1a.fname(n, s)[0]); nf = int(d.attrs["nfpc"]); X[i] = d[:, 0, k * nf:(k + 1) * nf].astype(np.float32)
    r = {"on_fixed": 0, "on_moving": 0, "off_fixed": 0, "off_moving": 0, "fixed": []}
    for lab, idx in (("on", (0, 2, 4)), ("off", (1, 3, 5))):
        for f in todo[lab]:
            mid = (f["bins"][0] + f["bins"][1]) // 2; lo, hi = max(0, mid - 40), min(X[0].shape[1], mid + 41); ok = True; fr = []
            for i in idx:
                am = np.argmax(X[i][:, lo:hi], 1); frac = float((np.abs(am - np.median(am)) <= 1).mean()); fr.append(round(frac, 2)); ok &= frac >= 0.8
            r[f"{lab}_{'fixed' if ok else 'moving'}"] += 1
            if ok: r["fixed"].append({"side": lab, "f_MHz": f["f_MHz"], "bins": f["bins"], "class": f["class"], "z": f["z"], "row_stability": fr})
    res[key] = r; json.dump(res, open(OUT, "w"), indent=1)
    print(key, {a: b for a, b in r.items() if a != "fixed"}, flush=True)
json.dump(res, open(OUT, "w"), indent=1)
T = {a: sum(v[a] for v in res.values()) for a in ("on_fixed", "on_moving", "off_fixed", "off_moving")}; print("TOTAL", T)
