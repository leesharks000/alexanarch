"""After the result (not frozen): the blc25 coarse-39 unit of Q1a, where ON-only lines outnumber OFF-only. Time-resolved windows around three teeth, per scan and row; header frequencies per file."""
import json, numpy as np, q1a
out = {}
for s in q1a.CAD["L"]:
    name = q1a.fname("blc25", s)[0]; d = q1a.op(name); a = d.attrs; nf = int(a["nfpc"])
    hdr = {k: (float(a[k]) if k in ("fch1", "foff", "tsamp", "tstart") else str(a[k])) for k in a.keys() if k in ("fch1", "foff", "tsamp", "tstart", "source_name", "src_raj", "src_dej")}
    x = d[:, 0, 39 * nf:40 * nf].astype(np.float64); out[s] = {"hdr": hdr, "rows": int(x.shape[0])}
    print(s, hdr, x.shape, flush=True)
    for lo, hi in ((12770, 12850), (48210, 48280), (24950, 25010)):
        w = x[:, lo:hi]; w = w / np.median(x[:, lo - 2000:hi + 2000], 1, keepdims=True)
        am = [int(lo + np.argmax(r)) for r in w]; pk = [round(float(r.max()), 2) for r in w]
        out[s][f"{lo}"] = {"argmax_bin_per_row": am, "peak_over_median": pk}
        print("  ", lo, am, pk[:6], flush=True)
    np.save(f"/tmp/comb_{s}.npy", x[:, :120000].astype(np.float32))
json.dump(out, open("look_comb.json", "w"), indent=1)
