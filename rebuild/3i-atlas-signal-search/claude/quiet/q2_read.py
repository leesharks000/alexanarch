"""Q2 of PLAN-QUIET, the reading (written and hashed before any q2 product was opened). Per scan and fine channel (64 x 1024, 2.86 kHz):
I = XX+YY; SK of each feed = (M+1)/(M-1) (M S2/S1^2 - 1); |V|/I with V = -2 Im XY; coherence |XY|/sqrt(XX YY).
z: the quantity minus its 65-channel running median inside its coarse channel, over 1.4826 MAD of that residual in the coarse channel.
I excess uses the ON/OFF ratio of each pair (0013/0014, 0015/0016, 0017/0018), z'd the same way.
ON-only and its mirror per quantity as in the plan; adjacent fine channels (gap <= 2) are one feature; classes dc (511-513), edge (outer 3%), body."""
import json, os, numpy as np
from scipy.ndimage import median_filter
HERE = os.path.dirname(os.path.abspath(__file__)); S = ["0013", "0014", "0015", "0016", "0017", "0018"]
D = {s: np.load(os.path.join(HERE, "q2", f"scan-{s}.npz")) for s in S}; FC, BW, CBW = 1595.21484375, -187.5, -2.9296875
def z(q):
    r = q - np.stack([median_filter(row, 65, mode="nearest") for row in q]); m = np.median(r, 1, keepdims=True)
    return (r - m) / (1.4826 * np.median(np.abs(r - m), 1, keepdims=True))
Q = {}
for s in S:
    d = D[s]; M = float(d["M"]); xx, yy = d["xx"], d["yy"]; xy = d["xyr"] + 1j * d["xyi"]
    Q[s] = {"I": xx + yy, "skx": (M + 1) / (M - 1) * (M * d["s2x"] / xx ** 2 - 1), "sky": (M + 1) / (M - 1) * (M * d["s2y"] / yy ** 2 - 1),
            "v": np.abs(2 * xy.imag) / (xx + yy), "coh": np.abs(xy) / np.sqrt(xx * yy), "M": M}
ON, OFF = S[0::2], S[1::2]
Z = {k: {s: z(Q[s][k]) for s in S} for k in ("skx", "sky", "v", "coh")}
ZR = [z(Q[a]["I"] / Q[b]["I"]) for a, b in zip(ON, OFF)]
def feats(mask):
    out = []
    for c, j in zip(*np.nonzero(mask)):
        if out and out[-1][0] == c and j - out[-1][2] <= 3: out[-1][2] = int(j)
        else: out.append([int(c), int(j), int(j)])
    return out
def cls(j): return "dc" if 511 <= j <= 513 else ("edge" if j < 31 or j >= 993 else "body")
def freq(c, j): return FC + (c + 0.5 - 32) * CBW + np.sign(CBW) * (j - 512) * abs(CBW) / 1024
def rec(F, vals): return [{"coarse": c, "fine": [a, b], "class": cls((a + b) // 2), "f_MHz": round(float(freq(c, (a + b) / 2)), 4), "z": [round(float(v[c, a:b + 1].max() if hi else v[c, a:b + 1].min()), 2) for v in vals]} for (c, a, b), hi in ((f, True) for f in F)]
R = {"M": {s: Q[s]["M"] for s in S}, "tests": {}}
zr = np.array(ZR)
R["tests"]["I_excess"] = {"on": rec(feats((zr >= 4).all(0)), ZR), "off": rec(feats((zr <= -4).all(0)), [-v for v in ZR])}
for k in ("skx", "sky"):
    on = np.array([Z[k][s] for s in ON]); off = np.array([Z[k][s] for s in OFF]); allv = [Z[k][s] for s in S]
    R["tests"][k + "_low"] = {"on": rec(feats((on <= -4).all(0) & (off > -2).all(0)), [-v for v in allv]), "off": rec(feats((off <= -4).all(0) & (on > -2).all(0)), [-v for v in allv])}
    R["tests"][k + "_high"] = {"on": rec(feats((on >= 4).all(0) & (off < 2).all(0)), allv), "off": rec(feats((off >= 4).all(0) & (on < 2).all(0)), allv)}
for k in ("v", "coh"):
    on = np.array([Z[k][s] for s in ON]); off = np.array([Z[k][s] for s in OFF]); allv = [Z[k][s] for s in S]
    R["tests"][k] = {"on": rec(feats((on >= 4).all(0) & (off < 2).all(0)), allv), "off": rec(feats((off >= 4).all(0) & (on < 2).all(0)), allv)}
    R["tests"][k]["in_all_six"] = int(((on >= 4).all(0) & (off >= 4).all(0)).sum())
from math import comb
def p1(a, b): n = a + b; return sum(comb(n, i) for i in range(a, n + 1)) / 2 ** n if n else 1.0
for k, t in R["tests"].items():
    a, b = len(t["on"]), len(t["off"]); t["n_on"], t["n_off"], t["p_one_sided"] = a, b, p1(a, b)
    print(k, "ON-only", a, "OFF-only", b, "p %.3f" % t["p_one_sided"], "| classes ON", {c: sum(1 for f in t["on"] if f["class"] == c) for c in ("body", "edge", "dc")})
# whole-coarse-channel power and kurtosis, ON against OFF (not a test; reported)
R["coarse"] = {"I_ratio_pairs": [[round(float(v), 5) for v in (Q[a]["I"].sum(1) / Q[b]["I"].sum(1))] for a, b in zip(ON, OFF)],
               "sk_median": {s: [[round(float(np.median(Q[s][k][c])), 5) for c in range(64)] for k in ("skx", "sky")] for s in S}}
json.dump(R, open(os.path.join(HERE, "q2-result.json"), "w"), indent=1)
