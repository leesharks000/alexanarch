"""Q1b of PLAN-QUIET: fixed-frequency lines present in every S scan (on the comet) and absent from every R scan, Parkes UWL .0000 (2 Hz), and the mirror.
With amendment 1 built in: a feature is fixed if, in each scan of its side, the brightest bin within +-40 stays within +-1 of the median in >= 80% of rows.
    python3 q1b.py      (resumable per unit; writes q1b/<session>-<node>-<chunk>.json)"""
import json, os, re, time, urllib.request, numpy as np, h5py, hdf5plugin, fsspec, sys
from scipy.ndimage import median_filter
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../look3")); import look2_parkes_lib as L
B = "https://bldata.berkeley.edu/ATLAS/"; SESS = ["PKS_Jul_31_2025", "PKS_Sep_12_2025", "PKS_Oct_05_2025"]; NC = 1048576; os.makedirs(os.path.join(H, "q1b"), exist_ok=True)
def ls(u): return urllib.request.urlopen(u, timeout=60).read().decode()
def scans(s, node):
    names = sorted(set(re.findall(r'href="([^"]*\.0000\.(?:fil|h5))"', ls(B + s + "/" + node + "/")))); return [(n, B + s + "/" + node + "/" + n) for n in names if "_S_" in n or "_R_" in n]
def read(u, c):
    if u.endswith(".fil"):
        h = L.filhdr(u); size = int(urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=60).headers["Content-Length"]); nt = (size - h["hdr_len"]) // (4 * h["nchans"])
        x = np.stack([np.frombuffer(L.get(u, h["hdr_len"] + (k * h["nchans"] + c * NC) * 4, h["hdr_len"] + (k * h["nchans"] + (c + 1) * NC) * 4 - 1), "<f4") for k in range(nt)]); return x.astype(np.float32), h["fch1"] + h["foff"] * c * NC, h["foff"], h["nchans"]
    d = h5py.File(fsspec.open(u, "rb", block_size=4 << 20, client_kwargs={"trust_env": True}).open(), "r")["data"]; a = d.attrs
    return d[:, 0, c * NC:(c + 1) * NC].astype(np.float32), float(a["fch1"]) + float(a["foff"]) * c * NC, float(a["foff"]), d.shape[2]
def units():
    rng = np.random.default_rng(20261129); U = []
    for s in SESS:
        nodes = sorted(set(re.findall(r'href="(blc\d\d)/"', ls(B + s + "/")))); seen = set()
        while len(seen) < 12:
            n = nodes[rng.integers(len(nodes))]; c = int(rng.integers(61))
            if (n, c) not in seen: seen.add((n, c)); U.append((s, n, c, "random"))
        sc = scans(s, "blc05"); x0 = read(sc[0][1], 0) if False else None
        U.append((s, "blc05", None, "HI"))
    return U
def z(x): s = x.mean(0); r = s / median_filter(s, 2001, mode="nearest") - 1; m = np.median(r); return (r - m) / (1.4826 * np.median(np.abs(r - m)))
def feats(m):
    out = []
    for j in np.flatnonzero(m):
        if out and j - out[-1][1] <= 3: out[-1][1] = int(j)
        else: out.append([int(j), int(j)])
    return out
if __name__ == "__main__":
    U = units(); json.dump(U, open(os.path.join(H, "q1b-units.json"), "w"), indent=1)
    for s, n, c, why in U:
        sc = scans(s, n)
        if c is None:   # the chunk holding 1420.4058 MHz, from the header
            if sc[0][1].endswith(".fil"): h = L.filhdr(sc[0][1]); f1, fo = h["fch1"], h["foff"]
            else: a = h5py.File(fsspec.open(sc[0][1], "rb", block_size=1 << 20, client_kwargs={"trust_env": True}).open(), "r")["data"].attrs; f1, fo = float(a["fch1"]), float(a["foff"])
            c = int((1420.4058 - f1) / fo) // NC
        p = os.path.join(H, "q1b", f"{s}-{n}-{c}.json")
        if os.path.exists(p): continue
        t0 = time.time()
        try: X = {nm: read(u, c) for nm, u in sc}
        except Exception as e: print("ERROR", s, n, c, repr(e)[:160], flush=True); continue
        S = [k for k in X if "_S_" in k]; R = [k for k in X if "_R_" in k]
        if not S or not R: json.dump({"session": s, "node": n, "chunk": c, "why": why, "skipped": "node holds no S or no R scan", "nS": len(S), "nR": len(R)}, open(p, "w")); print("SKIP", s, n, c, len(S), len(R), flush=True); continue
        Z = {k: z(v[0]) for k, v in X.items()}; f0, fo = X[S[0]][1], X[S[0]][2]
        res = {"session": s, "node": n, "chunk": c, "why": why, "f0_MHz": f0, "foff_MHz": fo, "nS": len(S), "nR": len(R)}
        for lab, A, Bn in (("s_only", S, R), ("r_only", R, S)):
            F = feats((np.min([Z[k] for k in A], 0) >= 4) & (np.max([Z[k] for k in Bn], 0) < 2)); out = []
            for f in F:
                mid = (f[0] + f[1]) // 2; lo, hi = max(0, mid - 40), min(NC, mid + 41); fr = []
                for k in A: am = np.argmax(X[k][0][:, lo:hi], 1); fr.append(float((np.abs(am - np.median(am)) <= 1).mean()))
                out.append({"bins": f, "f_MHz": f0 + fo * mid, "z": [round(float(Z[k][f[0]:f[1] + 1].max()), 2) for k in S + R], "fixed": bool(min(fr) >= 0.8), "row_stability": [round(v, 2) for v in fr]})
            res[lab] = out
        res["both_ge4"] = int(((np.min([Z[k] for k in S], 0) >= 4) & (np.min([Z[k] for k in R], 0) >= 4)).sum())
        json.dump(res, open(p, "w")); del X, Z
        g = lambda l: (len(res[l]), sum(1 for f in res[l] if f["fixed"]))
        print(time.strftime("%H:%M:%S"), s[4:10], n, c, why, "| S-only (all, fixed)", g("s_only"), "R-only", g("r_only"), "| in both", res["both_ge4"], "| %.0fs" % (time.time() - t0), flush=True)
