"""Q1a of PLAN-QUIET: fixed-frequency, ON-only lines in the public Green Bank rawspec .0000, four cadences.
    python3 q1a.py            (resumable: a unit with a result file is skipped)"""
import json, os, re, sys, time, hashlib, urllib.request, numpy as np, h5py, hdf5plugin, fsspec
from scipy.ndimage import median_filter
HERE = os.path.dirname(os.path.abspath(__file__)); B = "https://bldata.berkeley.edu/ATLAS/GB_ATLAS/"
idx = urllib.request.urlopen(B, timeout=60).read().decode()
FILES = sorted(set(re.findall(r'href="(blc\d\d_guppi_61027_\d+_DIAG_3I_ATLAS(?:_OFF)?_\d{4}\.rawspec\.0000\.h5)"', idx)))
CAD = {"L": ["0013", "0014", "0015", "0016", "0017", "0018"], "S": ["0029", "0030", "0031", "0032", "0033", "0034"],
       "C": ["0045", "0046", "0047", "0048", "0049", "0050"], "X": ["0061", "0062", "0063", "0064", "0065", "0066"]}
def fname(node, scan): return [f for f in FILES if f.startswith(node) and f.endswith(f"_{scan}.rawspec.0000.h5")]
NODES = {c: sorted({f[:5] for f in FILES if all(fname(f[:5], s) for s in sc)}) for c, sc in CAD.items()}
def op(name): return h5py.File(fsspec.open(B + name, "rb", block_size=8 << 20, client_kwargs={"trust_env": True}).open(), "r")["data"]
def units():
    rng = np.random.default_rng(20261129); U = []
    for c in "LSCX":
        seen = set()
        while len(seen) < 16:
            n = NODES[c][rng.integers(len(NODES[c]))]; k = int(rng.integers(64))
            if (n, k) not in seen: seen.add((n, k)); U.append((c, n, k, "random"))
    # named: found from the headers of the first cadence
    for f0, why in ((1420.4058, "HI"), (1665.4018, "OH 1665"), (1667.3590, "OH 1667")):
        for n in NODES["L"]:
            a = op(fname(n, "0013")[0]).attrs; fch1, foff, nfpc = float(a["fch1"]), float(a["foff"]), int(a["nfpc"])
            k = int((f0 - fch1) / foff) // nfpc
            if 0 <= k < 64 and (("L", n, k, "random") not in U): U.append(("L", n, k, why)); break
    return U
def zspec(node, scan, k):
    name = fname(node, scan)[0]; d = op(name); a = d.attrs; nfpc = int(a["nfpc"])
    x = d[:, 0, k * nfpc:(k + 1) * nfpc].astype(np.float64)
    s = x.mean(0); r = s / median_filter(s, 2001, mode="nearest") - 1
    z = (r - np.median(r)) / (1.4826 * np.median(np.abs(r - np.median(r))))
    return z.astype(np.float32), float(a["fch1"]) + float(a["foff"]) * k * nfpc, float(a["foff"]), {"file": name, "rows": int(x.shape[0]), "sha256": hashlib.sha256(x.astype(np.float32).tobytes()).hexdigest()}
def feats(mask):
    i = np.flatnonzero(mask); out = []
    for j in i:
        if out and j - out[-1][1] <= 3: out[-1][1] = int(j)
        else: out.append([int(j), int(j)])
    return out
def cls(j, n): return "dc" if abs(j - n // 2) <= 2 else ("edge" if j < 0.03 * n or j >= 0.97 * n else "body")
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "q1a"), exist_ok=True); U = units()
    json.dump({"nodes": NODES, "units": U}, open(os.path.join(HERE, "q1a-units.json"), "w"), indent=1)
    for c, n, k, why in U:
        p = os.path.join(HERE, "q1a", f"{c}-{n}-{k}.json")
        if os.path.exists(p): continue
        t0 = time.time(); Z = []; led = []
        try:
            for s in CAD[c]:
                z, f0, foff, rec = zspec(n, s, k); Z.append(z); led.append(rec)
        except Exception as e:
            print("ERROR", c, n, k, repr(e)[:200], flush=True); continue
        Z = np.array(Z); ON, OFF = Z[0::2], Z[1::2]; N = Z.shape[1]; res = {"cad": c, "node": n, "coarse": k, "why": why, "f0_MHz": f0, "foff_MHz": foff, "nbin": N, "reads": led, "tiers": {}}
        for tier, hi in (("4", 4.0), ("6", 6.0)):
            for lab, A, Bm in (("on_only", ON, OFF), ("off_only", OFF, ON)):
                F = feats((A.min(0) >= hi) & (Bm.max(0) < 2))
                res["tiers"][f"{lab}_{tier}"] = [{"bins": f, "class": cls((f[0] + f[1]) // 2, N), "f_MHz": f0 + foff * (f[0] + f[1]) / 2,
                                                  "z": [round(float(v), 2) for v in Z[:, f[0]:f[1] + 1].max(1)]} for f in F]
        res["both_ge4"] = int(((ON.min(0) >= 4) & (OFF.min(0) >= 4)).sum())
        json.dump(res, open(p, "w"))
        print(time.strftime("%H:%M:%S"), c, n, k, why, "| ON-only", len(res["tiers"]["on_only_4"]), "OFF-only", len(res["tiers"]["off_only_4"]),
              "| strong", len(res["tiers"]["on_only_6"]), len(res["tiers"]["off_only_6"]), "| in both", res["both_ge4"], "| %.0fs" % (time.time() - t0), flush=True)
