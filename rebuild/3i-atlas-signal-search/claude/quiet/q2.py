"""Q2 of PLAN-QUIET: the GBT raw voltages of blc23, all 64 coarse channels, every 12th 128 MiB block of a scan.
Per block, coarse channel and feed: 1024-point spectra summed (XX, YY, complex XY) and the sum of squared power (for spectral kurtosis).
    python3 q2.py SCAN [STEP=12]      (writes q2/scan-SCAN.npz and q2/ledger-SCAN.jsonl; resumable by block)"""
import sys, json, time, hashlib, re, os, urllib.request, concurrent.futures as cf, numpy as np
BASE = "https://bldata.berkeley.edu/ATLAS/GB_ATLAS_raw/"; HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "q2"); os.makedirs(OUT, exist_ok=True)
SCAN = sys.argv[1]; STEP = int(sys.argv[2]) if len(sys.argv) > 2 else 12; NF = 1024
idx = urllib.request.urlopen(BASE, timeout=60).read().decode()
files = sorted(set(re.findall(r'href="(blc23_guppi_\d+_\d+_DIAG_3I_ATLAS_(?:OFF_)?%s\.\d{4}\.raw)"' % SCAN, idx))); assert files, SCAN
def get(url, a, b, tries=8):
    for k in range(tries):
        try:
            d = urllib.request.urlopen(urllib.request.Request(url, headers={"Range": f"bytes={a}-{b}"}), timeout=300).read()
            if len(d) == b - a + 1: return d
        except Exception as e: err = e
        time.sleep(2 + 3 * k)
    raise RuntimeError(f"range {url} {a}-{b}")
def hdr(url, off):
    b = get(url, off, off + 16383); h = {}; i = 0
    while True:
        c = b[i:i + 80].decode("ascii", "replace"); i += 80
        if c.startswith("END"): break
        h[c[:8].strip()] = c[10:].strip().strip("'").strip()
    if int(h.get("DIRECTIO", "0")): i = (i + 511) // 512 * 512
    return h, i
h0, hl0 = hdr(BASE + files[0], 0); BLOC = int(h0["BLOCSIZE"]); NCH = int(h0["OBSNCHAN"]); NT = BLOC // NCH // 4
blocks = []
for f in files:
    url = BASE + f; size = int(urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=60).headers["Content-Length"])
    for b in range(size // (hl0 + BLOC)): blocks.append((url, b * (hl0 + BLOC)))
pick = list(range(0, len(blocks), STEP)); P = os.path.join(OUT, f"scan-{SCAN}.npz"); L = os.path.join(OUT, f"ledger-{SCAN}.jsonl")
acc = {k: np.zeros((NCH, NF), np.float64) for k in ("xx", "yy", "s2x", "s2y", "xyr", "xyi")}; done = set(); M = 0
if os.path.exists(P):
    z = np.load(P); acc = {k: z[k].copy() for k in acc}; M = int(z["M"]); done = set(int(v) for v in z["done"])
print(SCAN, "blocks", len(blocks), "sampled", len(pick), "already", len(done), "header", {k: h0[k] for k in ("OBSFREQ", "OBSBW", "CHAN_BW", "TBIN", "NPOL", "NBITS")}, flush=True)
def fetch(k):
    url, off = blocks[k]; h, hl = hdr(url, off); assert hl == hl0 and int(h["BLOCSIZE"]) == BLOC, (k, hl)
    return k, get(url, off + hl, off + hl + BLOC - 1), h.get("PKTIDX")
todo = [k for k in pick if k not in done]; t0 = time.time()
with cf.ThreadPoolExecutor(3) as ex:
    futs = [ex.submit(fetch, k) for k in todo[:3]]; nxt = 3
    for n in range(len(todo)):
        k, d, pkt = futs[n].result(); futs[n] = None
        if nxt < len(todo): futs.append(ex.submit(fetch, todo[nxt])); nxt += 1
        a = np.frombuffer(d, np.int8).reshape(NCH, NT, 4)
        for c in range(NCH):
            v = a[c].astype(np.float32); x = (v[:, 0] + 1j * v[:, 1]).reshape(-1, NF); y = (v[:, 2] + 1j * v[:, 3]).reshape(-1, NF)
            X = np.fft.fftshift(np.fft.fft(x, axis=1), axes=1); Y = np.fft.fftshift(np.fft.fft(y, axis=1), axes=1)
            px = (X.real ** 2 + X.imag ** 2).astype(np.float64); py = (Y.real ** 2 + Y.imag ** 2).astype(np.float64); xy = (X * Y.conj()).sum(0)
            acc["xx"][c] += px.sum(0); acc["yy"][c] += py.sum(0); acc["s2x"][c] += (px ** 2).sum(0); acc["s2y"][c] += (py ** 2).sum(0); acc["xyr"][c] += xy.real; acc["xyi"][c] += xy.imag
        M += NT // NF; done.add(k)
        open(L, "a").write(json.dumps({"block": k, "url": blocks[k][0].split("/")[-1], "offset": blocks[k][1], "pktidx": pkt, "sha256": hashlib.sha256(d).hexdigest()}) + "\n")
        del a, d
        if n % 5 == 4 or n == len(todo) - 1:
            np.savez(P, M=M, done=np.array(sorted(done)), **acc)
            print(time.strftime("%H:%M:%S"), SCAN, len(done), "/", len(pick), "blocks; %.0f s/block" % ((time.time() - t0) / (n + 1)), flush=True)
print("done", SCAN, M, flush=True)
