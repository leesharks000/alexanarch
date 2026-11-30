"""Look 4: OFF scans as places. python3 look4.py   (resumable per unit; writes look4/<unit>.json)"""
import json, os, sys, time, numpy as np
from scipy.ndimage import median_filter
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../quiet")); sys.path.insert(0, os.path.join(H, "../voltages/delaymod"))
import q1a, dm
C = 299792.458; E = dm.ephem(); V = lambda t: np.interp(t, E[:, 0], E[:, 1])
K = [1.0] + list(np.linspace(-1.5, -0.5, 20)) + list(np.linspace(0.5, 0.9, 10)) + list(np.linspace(1.1, 1.5, 10)) + [0.95, 1.05]
U = [u for u in json.load(open(os.path.join(H, "../quiet/q1a-units.json")))["units"] if u[0] == "L"]; os.makedirs(os.path.join(H, "look4"), exist_ok=True)
def feats(m):
    out = []
    for j in np.flatnonzero(m):
        if out and j - out[-1][1] <= 3: out[-1][1] = int(j)
        else: out.append([int(j), int(j)])
    return out
for c, n, k, why in U:
    p = os.path.join(H, "look4", f"{n}-{k}.json")
    if os.path.exists(p): continue
    t0 = time.time(); Z = {}; tref = None
    for s in q1a.CAD["L"]:
        d = q1a.op(q1a.fname(n, s)[0]); a = d.attrs; nf = int(a["nfpc"]); x = d[:, 0, k * nf:(k + 1) * nf].astype(np.float32)
        fch, foff = float(a["fch1"]) + float(a["foff"]) * k * nf, float(a["foff"]); t = float(a["tstart"]) + (np.arange(x.shape[0]) + 0.5) * float(a["tsamp"]) / 86400
        if tref is None: tref = t[0]
        x /= median_filter(np.median(x, 0), 2001, mode="nearest")[None, :]; fc = fch + foff * nf / 2; zs = np.empty((len(K), nf), np.float16)
        for i, kap in enumerate(K):
            sh = np.rint(fc * (-kap * (V(t) - V(tref)) / C) / foff).astype(int); m = np.zeros(nf, np.float64)
            for r in range(x.shape[0]): m += np.roll(x[r], -sh[r])
            m /= x.shape[0]; md = np.median(m); zs[i] = np.clip((m - md) / (1.4826 * np.median(np.abs(m - md))), -100, 100)
        Z[s] = zs; del x
    ON, OFF = ["0013", "0015", "0017"], ["0014", "0016", "0018"]; res = {"node": n, "coarse": k, "why": why, "f0_MHz": fch, "foff_MHz": foff, "kappa": [float(v) for v in K], "N_off": [], "N_on": [], "found": []}
    for i, kap in enumerate(K):
        onmax = np.max([Z[s][i] for s in ON], 0); offmax = np.max([Z[s][i] for s in OFF], 0); no = 0; nn = 0
        for s in OFF:
            F = feats((Z[s][i] >= 5) & (onmax < 2)); no += len(F)
            if kap in (1.0, 0.95, 1.05):
                res["found"] += [{"kappa": float(kap), "scan": s, "bins": f, "f_frame_MHz": fch + foff * (f[0] + f[1]) / 2, "z": round(float(Z[s][i][f[0]:f[1] + 1].max()), 2)} for f in F]
        for s in ON: nn += len(feats((Z[s][i] >= 5) & (offmax < 2)))
        res["N_off"].append(no); res["N_on"].append(nn)
    json.dump(res, open(p, "w"))
    print(time.strftime("%H:%M:%S"), n, k, why, "| N_off(1)", res["N_off"][0], "false median %.0f max %d" % (np.median(res["N_off"][1:41]), max(res["N_off"][1:41])), "| N_on(1)", res["N_on"][0], "false median %.0f" % np.median(res["N_on"][1:41]), "| %.0fs" % (time.time() - t0), flush=True)
