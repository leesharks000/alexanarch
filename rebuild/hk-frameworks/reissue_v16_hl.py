#!/usr/bin/env python3
"""v1.6 (2026-12-19, at the author's word: 14:09 "yes adopted on 1758 and the hologram"): #1757 EA-HK-HISTLOGOS-01 reissued in place v1.5 -> v1.6, after #1758 v1.3.
The kernel is the v1.5 kernel patched by operator/hl_v16_patch.py and verified (verify_fw.py T1–T21; hl_checks.py C1–C8, M1, R1, re-run); this script copies it into
files/AXN-0C62/, patches the deposited body by hand-written replacements, rehashes and records the reissue. Adapted from reissue_v15_hl.py.
   python3 rebuild/hk-frameworks/reissue_v16_hl.py <patched kernel dir>"""
import json, hashlib, pathlib, re, shutil, sys, yaml
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
KD = pathlib.Path(sys.argv[1])
raw = (ROOT / "data/registry.json").read_text(encoding="utf-8"); R = json.loads(raw); D = {x["deposit_number"]: x for x in R["deposits"]}
n = 1757; d = D[n]; assert d["version"] == "v1.5", d["version"]; FD = ROOT / f"files/AXN-{d['hex']}"
K = yaml.safe_load((KD / "00-kernel.yaml").read_text(encoding="utf-8")); assert str(K["version"]) == "1.6" and "fold_in_v16" in K
V = json.loads((KD / "10-verification.json").read_text(encoding="utf-8")); tests = V["structural_tests"]; assert all(t["pass"] for t in tests.values()) and all(V["integrity"].values())
G = json.loads((KD / "02-graph.jsonld").read_text(encoding="utf-8")); C = [json.loads(l) for l in (KD / "03-claims.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
A = [json.loads(l) for l in (KD / "04-arguments.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
nodes = {x["@id"]: x for x in G["@graph"]}; F16 = K["fold_in_v16"]; F15 = K["fold_in_v15"]; AL = K["argument_layer"]; CLD = {c["id"]: c for c in C}
WORD = 'Lee Sharks, 2026-12-19: ' + '; '.join(f'{r["at"]}, "{r["text"]}"' for r in F16["rulings"]) + '.'

# ---- files
for p in KD.iterdir():
    if p.is_file(): shutil.copy2(p, FD / "kernel" / p.name)
shutil.copy2(ROOT / "rebuild/hk-frameworks/hl_v16_patch.py", FD / "operator/hl_v16_patch.py")
files = [dict(f) for f in d["files"]]
NEWROLE = "v1.6 (2026-12-19): #1758 re-bound at v1.3; the claim of 16.7a(e), Revelation Last as a maintained reapportionment, added to bridge:midst's support; the author's statements of 13:44 and 13:56"
files.append({"filename": "operator/hl_v16_patch.py", "path": f"/files/AXN-{d['hex']}/operator/hl_v16_patch.py", "media_type": "text/x-python", "role": "attached file — " + NEWROLE})
changed, drifted = [], []
for f in files:
    b = (FD / f["filename"]).read_bytes(); h = hashlib.sha256(b).hexdigest()
    if f.get("sha256") != h and not (f["filename"].startswith("kernel/") or f["filename"] == "operator/hl_v16_patch.py"):
        drifted.append(f["filename"]); continue   # bytes changed outside this reissue (the source pages carry a site-wide script tag added 2026-11-24): the deposited hash is kept, not ratified
    if f.get("sha256") != h: changed.append(f["filename"])
    f["bytes"], f["sha256"] = len(b), h
listed = sorted(f["filename"] for f in files); present = sorted(p.relative_to(FD).as_posix() for p in FD.rglob("*") if p.is_file()); assert listed == present, (set(listed) ^ set(present))

# ---- body
cur = (ROOT / d["full_text_path"].lstrip("/")).read_text(encoding="utf-8"); fm_end = cur.index("\n---\n", 4) + 5
title = d["title"].replace(" v1.5)", " v1.6)"); assert title != d["title"]
fm = cur[:fm_end].replace(f'title: "{d["title"]}"', f'title: "{title}"').replace("\nversion: v1.5\n", "\nversion: v1.6\n"); assert f'title: "{title}"' in fm and "\nversion: v1.6\n" in fm
body = cur[fm_end:]
def sub(old, new, count=1):
    global body
    assert body.count(old) == count, (old[:90], body.count(old)); body = body.replace(old, new)
rec_n = sum(1 for x in G["@graph"] if x.get("@type") == "Record"); strata = sum(1 for x in G["@graph"] if x.get("@type") == "Stratum")
caps = sum(1 for l in (KD / "07-captures.jsonl").read_text(encoding="utf-8").splitlines() if l.strip())
with_moves = len({a["record"] for a in A}); SC = V.get("scope_C_mechanical") or {}
assert SC and all(t["pass"] for t in SC.values()), "scope C"
sub("(EA-HK-HISTLOGOS-01 v1.5)", "(EA-HK-HISTLOGOS-01 v1.6)", body.count("(EA-HK-HISTLOGOS-01 v1.5)")); sub("(EA-MPAI-HISTLOGOS-01 v1.5)", "(EA-MPAI-HISTLOGOS-01 v1.6)", body.count("(EA-MPAI-HISTLOGOS-01 v1.5)"))
sub("EA-HK-HISTLOGOS-01 v1.5 (/files/AXN-0C62/kernel/)", "EA-HK-HISTLOGOS-01 v1.6 (/files/AXN-0C62/kernel/)"); sub("- **Map:** EA-MPAI-HISTLOGOS-01 v1.5", "- **Map:** EA-MPAI-HISTLOGOS-01 v1.6")
sub('\n "version": "1.5",', '\n "version": "1.6",')
sub('   "note": "the dependence of the Apocalypse on Philo entered as a bridge (#1758 v1.2)"\n  }\n ],',
    '   "note": "the dependence of the Apocalypse on Philo entered as a bridge (#1758 v1.2)"\n  },\n  {\n   "version": "1.6",\n   "date": "2026-12-19",\n   "note": "Revelation Last as a maintained reapportionment (#1758 v1.3)"\n  }\n ],')
sub('"spxi:pillarStatus": "v1.5, reissued in place on 2026-12-19:', '"spxi:pillarStatus": "v1.6, reissued in place on 2026-12-19: #1758 at v1.3, Revelation Last as a maintained reapportionment; v1.5:')
sub("reissued in place as v1.5 on 2026-12-19.", "reissued in place as v1.6 on 2026-12-19.")
gf = re.search(r'"spxi:governingFinding": ("(?:[^"\\]|\\.)*")', body); assert gf
body = body.replace(gf.group(1), json.dumps(json.loads(gf.group(1)).rstrip() + " The late placement it argues against is maintained at each evidentiary join, not inherited by accident (#1758 §16.7a(e)).", ensure_ascii=False))
V16 = ("**Version 1.6 (19 December 2026, in place).** At the author's word (14:09: \"yes adopted on 1758 and the hologram\"), after In the Midst of the Seven (#1758) was reissued as v1.3. "
  "The author, 13:44: \"the evidentiary standard for revelation first is already more rigorous, symmetrically applied, and comprehensive than the field's standards\"; 13:56: \"revelation last is an actively maintained reapportionment of evidence and reading, not an accident of reception, and that is visible at every evidentiary join\"; \"a reapportionment of evidence, standing, reading, and inference\". "
  f"#1758 v1.3 states it (§16.7a(e)) and shows the act at its own joins. Its claim enters this kernel as `hl-1758-maintained`, in the support of `bridge:midst`; #1758 is re-bound at v1.3 with its {F16['moves_rebound']} moves re-asserted verbatim. "
  f"The kernel holds {rec_n} records, {len(C)} claims, {len(G['edges'])} edges and {len(K['bridges'])} bridges. All {len(tests)} structural tests pass, and scope C's mechanical tests were re-run, {sum(1 for t in SC.values() if t['pass'])} of {len(SC)}.\n\n")
sub("**Version 1.5 (19 December 2026, in place).**", V16 + "**Version 1.5 (19 December 2026, in place).**")
old199 = re.search(r"2\. \*\*The kernel\*\* \(EA-HK-HISTLOGOS-01 v1\.6\), attached: .*?\n", body).group(0)
body = body.replace(old199, f"2. **The kernel** (EA-HK-HISTLOGOS-01 v1.6), attached: {rec_n} records in {strata} strata; 11 stations; {len(K['bridges'])} bridges; {len(C)} claims; {len(G['edges'])} edges; {caps} captures; 6 lines of research; "
    f"{AL['moves']:,} argument moves from {with_moves} records, joined by {AL['edges']:,} edges, the superseded ones carrying their current standing; {len(AL['records_without_moves'])} records without moves, declared.\n")
sub("integrity holds on every kernel file, re-run at v1.5. The scope C mechanical tests below were re-run at v1.5,", "integrity holds on every kernel file, re-run at v1.6. The scope C mechanical tests below were re-run at v1.6,")
for f in files:
    if f["filename"] in drifted: continue
    m = re.search(r"(\| \[" + re.escape(f["filename"]) + r"\]\([^)]*\) \| [^|]* \| )[\d,]+( \| `)[0-9a-f]{64}(` \|)", body)
    if m: body = body.replace(m.group(0), f"{m.group(1)}{f['bytes']:,}{m.group(2)}{f['sha256']}{m.group(3)}")
    else:
        assert f["filename"] == "operator/hl_v16_patch.py", f["filename"]
        anchor = re.search(r"\| \[operator/hl_v15_patch\.py\].*\n", body).group(0)
        body = body.replace(anchor, anchor + f"| [{f['filename']}](https://www.alexanarch.org{f['path']}) | {NEWROLE} | {f['bytes']:,} | `{f['sha256']}` |\n")
sub("(EA-MIDST-01 v1.2)](https://www.alexanarch.org/s/records/1758/)", "(EA-MIDST-01 v1.3)](https://www.alexanarch.org/s/records/1758/)", 2)
CLD = {c["id"]: c for c in C}; cm = CLD["hl-1758-maintained"]
anchor = re.search(r"  - `hl-1758-function` [^\n]*\n", body).group(0)
body = body.replace(anchor, anchor + f"  - `hl-1758-maintained` ({cm['claim_kind']}; asserted; at v1.6): “{cm['target']['exact']}”\n", 1)
B = next(b for b in K["bridges"] if b["@id"] == "bridge:midst")
old = re.search(r"(- \*\*bridge:midst\*\* [^\n]*?Supporting: )([^\n]*?)(\. Sequence: )", body); assert old
body = body.replace(old.group(0), old.group(1) + old.group(2) + f"; `claim:hl-1758-maintained` “{cm['target']['exact']}” (v1.6)" + old.group(3), 1)
for st in [s for s in K["author_statements"] if s["date"] in ("2026-12-19T13:44-05:00", "2026-12-19T13:56-05:00")]:
    a = re.findall(r"- 2026-12-19T1[34]:[0-9]{2}-05:00, [^\n]*\n", body)[-1]
    body = body.replace(a, a + f"- {st['date']}, {st['where']}; first deposited with this kernel at v1.6: “{st['text']}” Status: {st['status']}\n", 1)
assert body.count("first deposited with this kernel at v1.6") == 3

s = fm + body
h = hashlib.sha256(s.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h)
d.setdefault("reissue_history", []).append({"date": "2026-12-19", "from_version": "v1.5", "to_version": "v1.6", "hash_before_reissue": d["hash"], "axn_before_reissue": d["axn"],
    "title_before_reissue": d["title"], "reason": WORD,
    "changes": (f"#1758 re-bound at v1.3 ({F16['moves_rebound']} moves re-asserted); claim hl-1758-maintained (16.7a(e)) added to bridge:midst's support; the author's statements of 13:44 and 13:56 entered; "
                f"scope C re-run. {len(C)} claims, {len(G['edges'])} edges. Files changed: {len(changed)}. The six drifted source pages keep their deposited hashes, as at v1.4.")})
prior = d["axn"]
d.update({"title": title, "version": "v1.6", "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "files": files, "full_text_chars": len(s), "date_modified": "2026-12-19"})
d["description"] = d["description"].rstrip() + (" Version 1.6 (the same day) adds that the late placement of the Apocalypse is maintained at each evidentiary join, a reapportionment of evidence, standing, reading and inference (#1758 v1.3).")
(ROOT / d["full_text_path"].lstrip("/")).write_text(s, encoding="utf-8"); dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(s, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")) if not raw.startswith("{\n") else json.dumps(R, ensure_ascii=False, indent=1 if raw.startswith('{\n "') else 2) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
json.dump({prior: d["axn"]}, open(pathlib.Path(__file__).parent / "axn-moves-20261219-v16-hl.json", "w"), ensure_ascii=False, indent=1)
print(n, prior, "->", d["axn"], "| files changed:", len(changed), "| chars", len(s))
