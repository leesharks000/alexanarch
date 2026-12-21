"""Finish the December scrub on #1527: take out the correspondent's paper title (Japanese and English) and its date.

The operator's ruling, 21 December 2026, 00:45 EST: "finish the scrub". #1527 was the only revised record still carrying one of her
paper titles (found by a ChatGPT reading of /removals/, 21 December). The observations, the four short quotations and the
formalization stay; the paper is referred to only as "a correspondent's paper". The text changes, so the AXN is re-derived and the
replaced AXN joins axn_prior; redaction.hash_before_redaction keeps the hash from before the first December pass.
    python3 rebuild/withdrawals-20261220/finish_1527.py"""
import hashlib, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib

SUBS = [
    ("a correspondent's paper (2026-08-20)", "a correspondent's paper"),
    ("(the correspondent, 2026-08-20)", "(the correspondent)"),
    ("(a correspondent's paper, 2026-08-20, Japanese)", "(a correspondent's paper, in Japanese)"),
    ('"name": "A correspondent\'s paper, AI検索による出力的欠点",\n   "author": "A correspondent",\n   "datePublished": "2026-08-20"',
     '"name": "A correspondent\'s paper",\n   "author": "A correspondent"'),
    ("On 2026-08-20, a correspondent published **a correspondent's paper** — *Output-side defects of AI search* — in Japanese,",
     "A correspondent published **a correspondent's paper** in Japanese,"),
    ("beside a device reading 2026年8月20日 木曜日, 22:31–22:33", "beside a device showing the date and time"),
    ("beside a device reading 2026年8月20日 22:31–22:33", "beside a device showing the date and time"),
    ("beside a device showing 2026年8月20日 22:31–22:33", "beside a device showing the date and time"),
    ('"origin": "The correspondent, a correspondent\'s paper, 2026-08-20"', '"origin": "The correspondent, a correspondent\'s paper"'),
    ("published independently as a correspondent's paper on 2026-08-20,", "published independently as a correspondent's paper,"),
    ("published as a correspondent's paper on 2026-08-20", "published as a correspondent's paper"),
]
LEFT = re.compile(r"AI検索による出力的欠点|Output-side defects|2026-08-20|8月20日")

def scrub(s):
    for a, b in SUBS:
        s = s.replace(a, b)
    return s

def walk(x):
    if isinstance(x, dict): return {k: walk(v) for k, v in x.items()}
    if isinstance(x, list): return [walk(v) for v in x]
    return scrub(x) if isinstance(x, str) else x

tp = ROOT / "data/texts/AXN-062C-text.md"
t0 = tp.read_text(encoding="utf-8"); t = scrub(t0)
left = LEFT.findall(t)
assert not left, left
tp.write_text(t, encoding="utf-8")
(ROOT / "data/deposits/AXN-062C.md").write_text(t, encoding="utf-8")

regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
i = next(k for k, d in enumerate(reg["deposits"]) if d["deposit_number"] == 1527)
e = reg["deposits"][i]
prior = {"axn": e["axn"], "hash": e["hash"], "until": "2026-12-21",
         "why": "the correspondent's paper title and date removed at the operator's ruling; the AXN is re-derived from the changed text"}
e = walk(e)
assert not LEFT.findall(json.dumps(e, ensure_ascii=False)), LEFT.findall(json.dumps(e, ensure_ascii=False))
h = hashlib.sha256(t.encode("utf-8")).hexdigest()
axn = axn_lib.derive_axn(h, e["hex"], e["family"])
axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
clusters = axn_lib.axn_clusters_from_hash(h)
e["axn_prior"].append(prior)
e.update({"axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
          "axn_reading": axn_lib.axn_reading_from_clusters(clusters)})
reg["deposits"][i] = e
regp.write_text(json.dumps(reg, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
print("1527", axn, len(t0) - len(t), "chars removed")
