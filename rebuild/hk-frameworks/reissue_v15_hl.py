#!/usr/bin/env python3
"""v1.5 (2026-12-19, at the author's word: 13:28 "lets revise both of those in place"): #1757 EA-HK-HISTLOGOS-01 reissued in place v1.4 -> v1.5, after #1758 v1.2.
The kernel is the v1.4 kernel patched by operator/hl_v15_patch.py and verified (verify_fw.py T1–T21; hl_checks.py C1–C8, M1, R1, re-run); this script copies it into
files/AXN-0C62/, patches the deposited body by hand-written replacements, rehashes and records the reissue. Adapted from reissue_v14_hl.py.
   python3 rebuild/hk-frameworks/reissue_v15_hl.py <patched kernel dir>"""
import json, hashlib, pathlib, re, shutil, sys, yaml
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
KD = pathlib.Path(sys.argv[1])
raw = (ROOT / "data/registry.json").read_text(encoding="utf-8"); R = json.loads(raw); D = {x["deposit_number"]: x for x in R["deposits"]}
n = 1757; d = D[n]; assert d["version"] == "v1.4", d["version"]; FD = ROOT / f"files/AXN-{d['hex']}"
K = yaml.safe_load((KD / "00-kernel.yaml").read_text(encoding="utf-8")); assert str(K["version"]) == "1.5" and "fold_in_v15" in K
V = json.loads((KD / "10-verification.json").read_text(encoding="utf-8")); tests = V["structural_tests"]; assert all(t["pass"] for t in tests.values()) and all(V["integrity"].values())
G = json.loads((KD / "02-graph.jsonld").read_text(encoding="utf-8")); C = [json.loads(l) for l in (KD / "03-claims.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
A = [json.loads(l) for l in (KD / "04-arguments.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
nodes = {x["@id"]: x for x in G["@graph"]}; F15 = K["fold_in_v15"]; F14 = K["fold_in_v14"]; AL = K["argument_layer"]; CLD = {c["id"]: c for c in C}
WORD = 'Lee Sharks, 2026-12-19: ' + '; '.join(f'{r["at"]}, "{r["text"]}"' for r in F15["rulings"]) + '.'

# ---- files
for p in KD.iterdir():
    if p.is_file(): shutil.copy2(p, FD / "kernel" / p.name)
shutil.copy2(ROOT / "rebuild/hk-frameworks/hl_v15_patch.py", FD / "operator/hl_v15_patch.py")
files = [dict(f) for f in d["files"]]
NEWROLE = "v1.5 (2026-12-19): #1758 re-bound at v1.2; bridge:midst (Philo to the Apocalypse, argued_dependence) with five anchor claims and its method row; #1758 joined to its two stations"
files.append({"filename": "operator/hl_v15_patch.py", "path": f"/files/AXN-{d['hex']}/operator/hl_v15_patch.py", "media_type": "text/x-python", "role": "attached file — " + NEWROLE})
changed, drifted = [], []
for f in files:
    b = (FD / f["filename"]).read_bytes(); h = hashlib.sha256(b).hexdigest()
    if f.get("sha256") != h and not (f["filename"].startswith("kernel/") or f["filename"] == "operator/hl_v15_patch.py"):
        drifted.append(f["filename"]); continue   # bytes changed outside this reissue (the source pages carry a site-wide script tag added 2026-11-24): the deposited hash is kept, not ratified
    if f.get("sha256") != h: changed.append(f["filename"])
    f["bytes"], f["sha256"] = len(b), h
listed = sorted(f["filename"] for f in files); present = sorted(p.relative_to(FD).as_posix() for p in FD.rglob("*") if p.is_file()); assert listed == present, (set(listed) ^ set(present))

# ---- body
cur = (ROOT / d["full_text_path"].lstrip("/")).read_text(encoding="utf-8"); fm_end = cur.index("\n---\n", 4) + 5
title = d["title"].replace(" v1.4)", " v1.5)"); assert title != d["title"]
fm = cur[:fm_end].replace(f'title: "{d["title"]}"', f'title: "{title}"').replace("\nversion: v1.4\n", "\nversion: v1.5\n"); assert f'title: "{title}"' in fm and "\nversion: v1.5\n" in fm
body = cur[fm_end:]
def sub(old, new, count=1):
    global body
    assert body.count(old) == count, (old[:90], body.count(old)); body = body.replace(old, new)
rec_n = sum(1 for x in G["@graph"] if x.get("@type") == "Record"); strata = sum(1 for x in G["@graph"] if x.get("@type") == "Stratum")
caps = sum(1 for l in (KD / "07-captures.jsonl").read_text(encoding="utf-8").splitlines() if l.strip())
with_moves = len({a["record"] for a in A}); SC = V.get("scope_C_mechanical") or {}
assert SC and all(t["pass"] for t in SC.values()), "scope C"
sub("(EA-HK-HISTLOGOS-01 v1.4)", "(EA-HK-HISTLOGOS-01 v1.5)", body.count("(EA-HK-HISTLOGOS-01 v1.4)")); sub("(EA-MPAI-HISTLOGOS-01 v1.4)", "(EA-MPAI-HISTLOGOS-01 v1.5)", body.count("(EA-MPAI-HISTLOGOS-01 v1.4)"))
sub("EA-HK-HISTLOGOS-01 v1.4 (/files/AXN-0C62/kernel/)", "EA-HK-HISTLOGOS-01 v1.5 (/files/AXN-0C62/kernel/)"); sub("- **Map:** EA-MPAI-HISTLOGOS-01 v1.4", "- **Map:** EA-MPAI-HISTLOGOS-01 v1.5")
sub('\n "version": "1.4",', '\n "version": "1.5",')
sub('   "note": "the cases of the future reader folded in (#1862); three records re-bound"\n  }\n ],',
    '   "note": "the cases of the future reader folded in (#1862); three records re-bound"\n  },\n  {\n   "version": "1.5",\n   "date": "2026-12-19",\n   "note": "the dependence of the Apocalypse on Philo entered as a bridge (#1758 v1.2)"\n  }\n ],')
sub('"spxi:pillarStatus": "v1.4, reissued in place on 2026-12-19: the cases of the future reader folded in; the future reader the general framework, the Historical Logos the narrower claim that depends on material transmission"',
    '"spxi:pillarStatus": "v1.5, reissued in place on 2026-12-19: the dependence of the Apocalypse on Philo entered as a bridge, argued and directed (#1758 v1.2); v1.4 the same day folded in the cases of the future reader"')
sub("reissued in place as v1.4 on 2026-12-19.", "reissued in place as v1.5 on 2026-12-19.")
gf = re.search(r'"spxi:governingFinding": ("(?:[^"\\]|\\.)*")', body); assert gf
body = body.replace(gf.group(1), json.dumps(json.loads(gf.group(1)).rstrip() + " Philo to the Apocalypse is an argued dependence, its direction given by every received chronology, its route open (#1758).", ensure_ascii=False))
V15 = ("**Version 1.5 (19 December 2026, in place).** At the author's word (13:28: \"lets revise both of those in place\"), the same day as v1.4 and after In the Midst of the Seven (#1758) was reissued as v1.2. "
  "The author, 13:01: \"i do explicitly argue dependence in the case of philo and revelation. that is direct and strong enough and gives direction, that if that doesnt count as dependence, nothing does\"; 13:02: \"there is a stronger case for dependence there with a chronological arrow granted by every received model than for almost any asserted dependence in the field\". "
  "Through v1.4 this kernel carried no bridge from Philo to the Apocalypse: its Philo bridges ran from Sappho 31 (the mapping) and on to Peri Hypsous (the conduit, unsettled), and #1758 sat in stratum S0 joined to no station, though it argues the dependence (§16.7, since v1.1). "
  "v1.5 enters it as `bridge:midst`, of a new kind, argued_dependence: the later text argued to depend on the earlier, without quotation, on specificity, clustering, transformation and order, its direction given by chronology. "
  "Five claims are quoted from #1758 v1.2 (16.7, 16.7a): the dependence stated, the route left open, the direction (\"No received chronology puts the Apocalypse before them.\"), the standard, and what the refusal does. #1758 is joined to the stations of Philo and the Apocalypse, and re-bound at v1.2 with its "
  f"{F15['moves_rebound']} moves re-asserted verbatim. Scope C's C2 is unchanged: it concerns Sappho's material presence in Philo, which #1758 does not touch. The moves of #1758's argument at 16.7 and 16.7a are owed. "
  f"The kernel holds {rec_n} records, {len(C)} claims, {len(G['edges'])} edges and {len(K['bridges'])} bridges. All {len(tests)} structural tests pass, and scope C's mechanical tests were re-run, {sum(1 for t in SC.values() if t['pass'])} of {len(SC)}.\n\n")
sub("**Version 1.4 (19 December 2026, in place).**", V15 + "**Version 1.4 (19 December 2026, in place).**")
old199 = re.search(r"2\. \*\*The kernel\*\* \(EA-HK-HISTLOGOS-01 v1\.5\), attached: .*?\n", body).group(0)
body = body.replace(old199, f"2. **The kernel** (EA-HK-HISTLOGOS-01 v1.5), attached: {rec_n} records in {strata} strata; 11 stations; {len(K['bridges'])} bridges; {len(C)} claims; {len(G['edges'])} edges; {caps} captures; 6 lines of research; "
    f"{AL['moves']:,} argument moves from {with_moves} records, joined by {AL['edges']:,} edges, the superseded ones carrying their current standing; {len(AL['records_without_moves'])} records without moves, declared.\n")
sub("integrity holds on every kernel file, re-run at v1.4. The scope C consequence tests below were run at v1.3 and not re-run.",
    f"integrity holds on every kernel file, re-run at v1.5. The scope C mechanical tests below were re-run at v1.5, {sum(1 for t in SC.values() if t['pass'])} of {len(SC)} passing.")
for f in files:
    if f["filename"] in drifted: continue
    m = re.search(r"(\| \[" + re.escape(f["filename"]) + r"\]\([^)]*\) \| [^|]* \| )[\d,]+( \| `)[0-9a-f]{64}(` \|)", body)
    if m: body = body.replace(m.group(0), f"{m.group(1)}{f['bytes']:,}{m.group(2)}{f['sha256']}{m.group(3)}")
    else:
        assert f["filename"] == "operator/hl_v15_patch.py", f["filename"]
        anchor = re.search(r"\| \[operator/hl_v14_patch\.py\].*\n", body).group(0)
        body = body.replace(anchor, anchor + f"| [{f['filename']}](https://www.alexanarch.org{f['path']}) | {NEWROLE} | {f['bytes']:,} | `{f['sha256']}` |\n")
# §4
sub("- The argument moves of the twelve records that entered at v1.4 (",
    "- The argument moves of #1758's argument at 16.7 and 16.7a (the dependence, its direction, the standard), added at its v1.1 and v1.2; its 85 moves were read from v1.0.\n- The argument moves of the twelve records that entered at v1.4 (")
# §5.1 #1758 entry: title, and its claims
sub("(EA-MIDST-01 v1.1)](https://www.alexanarch.org/s/records/1758/)", "(EA-MIDST-01 v1.2)](https://www.alexanarch.org/s/records/1758/)", 2)
CLD = {c["id"]: c for c in C}
cls = "".join(f"  - `{cid.split(':',1)[1]}` ({CLD[cid.split(':',1)[1]]['claim_kind']}; asserted; at v1.5): “{CLD[cid.split(':',1)[1]]['target']['exact']}”\n" for cid in F15["claims_added"])
m = re.search(r"- \*\*#1758\*\* \[[^\n]*\n", body); assert m
body = body.replace(m.group(0), m.group(0).rstrip("\n") + " · realizes, at v1.5: Philo, The Apocalypse\n" + cls, 1)
sub("the tablets → the canon and the canon → the Johannine test carry the rest.", "the tablets → the canon and the canon → the Johannine test carry the rest; Philo → the Apocalypse, an argued dependence, entered at v1.5.")
# §5.9 stations
for sid in ("site:philo", "site:cosmic-christ"):
    x = nodes[sid]; mm = re.search(r"\*\*" + re.escape(x["name"]) + r"\*\* — [^\n]*? Records: ([^\n]*?)\. Named by", body); assert mm, x["name"]
    body = body.replace(mm.group(0), mm.group(0).replace(f"Records: {mm.group(1)}.", f"Records: {mm.group(1)}; at v1.5, #1758."), 1)
# §5.10 the bridge; §5.11 its method row
B = next(b for b in K["bridges"] if b["@id"] == "bridge:midst"); AA = {a["@id"]: a for a in A}
mv = lambda ids: "; ".join(f"`{i.split(':',1)[1]}` “{AA[i]['exact']}”" for i in ids)
sup = "; ".join(f"`{i}` “{CLD[i.split(':',1)[1]]['target']['exact']}”" for i in B["supporting"])
line = (f"- **{B['@id']}** {B['from']} → {B['to']} · {B['kind']} · {B['strength']}. At {B['from']}: {mv(B['operation_at_from'])}. At {B['to']}: {mv(B['operation_at_to'])}. "
        f"Supporting: {sup}. Sequence: {B['historical_sequence']}. Breaks if: {B['breaks_if']}. Added at v1.5.\n")
anchor = re.search(r"- \*\*bridge:reader-now\*\* [^\n]*\n", body).group(0); body = body.replace(anchor, anchor + line, 1)
R0 = next(r for r in K["method"]["by_bridge"] if r["bridge"] == "bridge:midst")
row = f"| `bridge:midst` | {R0['executed']} | {R0['result']} | {R0['follows']} | {R0['open']} | {', '.join('`' + m.split(':',1)[1] + '`' for m in R0['moves'])} |\n"
anchor = re.search(r"\| `bridge:reader-now` \|[^\n]*\n", body).group(0); body = body.replace(anchor, anchor + row, 1)
# §5.18 statements
for st in [s for s in K["author_statements"] if s["date"].startswith("2026-12-19T13")]:
    a = re.search(r"- 2026-12-19T11:48-05:00, [^\n]*\n", body).group(0) if "\n- 2026-12-19T13" not in body else re.findall(r"- 2026-12-19T13:0\d-05:00, [^\n]*\n", body)[-1]
    body = body.replace(a, a + f"- {st['date']}, {st['where']}; first deposited with this kernel at v1.5: “{st['text']}” Status: {st['status']}\n", 1)
assert body.count("\n- 2026-12-19T13:0") == 3

s = fm + body
h = hashlib.sha256(s.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h)
d.setdefault("reissue_history", []).append({"date": "2026-12-19", "from_version": "v1.4", "to_version": "v1.5", "hash_before_reissue": d["hash"], "axn_before_reissue": d["axn"],
    "title_before_reissue": d["title"], "reason": WORD,
    "changes": (f"bridge:midst added, site:philo to site:cosmic-christ, of a new bridge kind argued_dependence, with its method row and five anchor claims from #1758 v1.2 (16.7, 16.7a); #1758 re-bound at v1.2 "
                f"({F15['moves_rebound']} moves re-asserted) and joined to the stations of Philo and the Apocalypse; the author's statements of 13:01, 13:02 and 13:08; scope C re-run, C2 unchanged. "
                f"{len(C)} claims, {len(G['edges'])} edges, {len(K['bridges'])} bridges. Files changed: {len(changed)}. The six drifted source pages keep their deposited hashes, as at v1.4.")})
prior = d["axn"]
d.update({"title": title, "version": "v1.5", "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "files": files, "full_text_chars": len(s), "date_modified": "2026-12-19"})
d["description"] = d["description"].rstrip() + (" Version 1.5 (the same day) enters the dependence of the Apocalypse on Philo, argued in In the Midst of the Seven (#1758), as a bridge of the chain, its direction given by every received chronology and its route left open.")
if d.get("wiki_article"): d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.5 adds the bridge from Philo to the Apocalypse, an argued dependence (#1758).")
(ROOT / d["full_text_path"].lstrip("/")).write_text(s, encoding="utf-8"); dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(s, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")) if not raw.startswith("{\n") else json.dumps(R, ensure_ascii=False, indent=1 if raw.startswith('{\n "') else 2) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
json.dump({prior: d["axn"]}, open(pathlib.Path(__file__).parent / "axn-moves-20261219-v15-hl.json", "w"), ensure_ascii=False, indent=1)
print(n, prior, "->", d["axn"], "| files changed:", len(changed), changed, "| drifted, kept:", drifted, "| chars", len(s))
