"""Q1c of PLAN-QUIET: the fixed-frequency track (k = 0) of ata-ontrack in the ON beam against the simultaneous OFF beam, four named units.
    ATA_SESSION=20250705 python3 q1c.py     (appends to q1c.json)"""
import json, os, sys, numpy as np, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../ata-ontrack")); import ontrack as o
o.KS = [0.0]; PLAN = json.load(open(os.path.join(H, "../ata-ontrack/PLAN.json"))); P = os.path.join(H, "q1c.json"); R = json.load(open(P)) if os.path.exists(P) else {}
def stack(sub, c, beam):
    with cf.ThreadPoolExecutor(2) as ex:
        fut = {sc: ex.submit(o.read, sc, sub, beam, c) for sc in o.SCAN_IDS}; raw = {sc: fut[sc].result()[0] for sc in o.SCAN_IDS}
    Z = {sc: o.normalize(x.astype(np.float64))[0] for sc, x in raw.items()}; T = o.search(Z, o.FCH1[sub] + c * 0.5e6)[0.0][0]; return T
def feats(m):
    out = []
    for j in np.flatnonzero(m):
        if out and j - out[-1][1] <= 3: out[-1][1] = int(j)
        else: out.append([int(j), int(j)])
    return out
for u in PLAN["units"][:4]:
    key = f"{o.SESS}:{u['sub']}-{u['chunk']}"
    if key in R: continue
    Ton, Toff = stack(u["sub"], u["chunk"], 0), stack(u["sub"], u["chunk"], 1); f0 = o.FCH1[u["sub"]] + u["chunk"] * 0.5e6
    r = {"why": u["why"], "n_scans": len(o.SCAN_IDS), "max_on": float(Ton.max()), "max_off": float(Toff.max()), "both_ge4": int(((Ton >= 4) & (Toff >= 4)).sum())}
    for lab, A, B in (("on_only", Ton, Toff), ("off_only", Toff, Ton)):
        r[lab] = [{"bins": f, "f_MHz": (f0 + o.FOFF * (f[0] + f[1]) / 2) / 1e6, "T": round(float(A[f[0]:f[1] + 1].max()), 2), "other": round(float(B[f[0]:f[1] + 1].max()), 2)} for f in feats((A >= 4) & (B < 2))]
    R[key] = r; json.dump(R, open(P, "w"), indent=1)
    print(key, u["why"][:10], "| fixed track: ON-only", len(r["on_only"]), "OFF-only", len(r["off_only"]), "| in both", r["both_ge4"], "| max ON %.1f OFF %.1f" % (r["max_on"], r["max_off"]), flush=True)
