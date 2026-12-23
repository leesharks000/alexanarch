"""Record which version each playback reads (`version_read`), so the record page can note a playback of a previous version
(Lee Sharks, 2026-12-23 00:13: "where a previous embedded playback exists, it should be carried forward, with a note it
refers to a previous version, and which").

Versions read were fixed from each record's modification log: a text reissue logged after the playback's attachment means
the playback reads the version before it. Records with no later reissue read their current version. Three Zenodo-copy
playbacks (#1765, #1767, #1794) are left without `version_read`: Zenodo's own version numbers do not say which archive
version the copy holds."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
rp = ROOT / "data/registry.json"; reg = json.loads(rp.read_text(encoding="utf-8"))
by = {d["deposit_number"]: d for d in reg["deposits"]}
PRIOR = {1758: "v1.1 (the Zenodo copy)", 1808: "v1.0", 1810: "v1.0", 1811: "v1.0", 1812: "v2.1", 1823: "v1.2",
         1842: "v1.2", 1846: "v1.0", 1850: "v1.0"}
UNSAID = {1765, 1767, 1794}
base = lambda v: (re.match(r"v\d+(?:\.\d+)*", str(v or "")) or [""])[0]
n_cur = n_prior = 0
for d in reg["deposits"]:
    for p in d.get("playback") or []:
        n = d["deposit_number"]
        if n in UNSAID or "version_read" in p: continue
        if n in PRIOR: p["version_read"] = PRIOR[n]; n_prior += 1
        else: p["version_read"] = base(d["version"]); n_cur += 1
for n, v in PRIOR.items():
    assert base(v) != base(by[n]["version"]), n
rp.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"version_read: {n_prior} previous, {n_cur} current; {len(UNSAID)} records left unsaid")
