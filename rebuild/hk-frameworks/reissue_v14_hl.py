#!/usr/bin/env python3
"""v1.4 (2026-12-19, at the author's word: 11:48 "new loci should be folded into the historical logos hologram"; 12:48 "and then lets fold new cases into the
historical logos hologram"): #1757 EA-HK-HISTLOGOS-01 reissued in place v1.3 -> v1.4. The kernel is the v1.3 kernel patched by operator/hl_v14_patch.py and
verified (verify_fw.py, T1–T21); this script copies it into files/AXN-0C62/, patches the deposited body by hand-written replacements (the v1.3 builder's scratch
is not held), rehashes and records the reissue. Adapted from reissue_v15_rf.py (#1755 v1.5).
   python3 rebuild/hk-frameworks/reissue_v14_hl.py <patched kernel dir>"""
import json, hashlib, pathlib, re, shutil, sys, yaml
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
KD = pathlib.Path(sys.argv[1])
raw = (ROOT / "data/registry.json").read_text(encoding="utf-8"); R = json.loads(raw); D = {x["deposit_number"]: x for x in R["deposits"]}
n = 1757; d = D[n]; assert d["version"] == "v1.3", d["version"]; FD = ROOT / f"files/AXN-{d['hex']}"
K = yaml.safe_load((KD / "00-kernel.yaml").read_text(encoding="utf-8")); assert str(K["version"]) == "1.4" and "fold_in_v14" in K
V = json.loads((KD / "10-verification.json").read_text(encoding="utf-8")); tests = V["structural_tests"]; assert all(t["pass"] for t in tests.values()) and all(V["integrity"].values())
G = json.loads((KD / "02-graph.jsonld").read_text(encoding="utf-8")); C = [json.loads(l) for l in (KD / "03-claims.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
A = [json.loads(l) for l in (KD / "04-arguments.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
nodes = {x["@id"]: x for x in G["@graph"]}; F14 = K["fold_in_v14"]; AL = K["argument_layer"]; CLD = {c["id"]: c for c in C}
WORD = ('Lee Sharks, 2026-12-19: 11:48, "' + F14["rulings"][0]["text"] + '"; 12:48, "' + F14["rulings"][1]["text"] + '".')

# ---- files
for p in KD.iterdir():
    if p.is_file(): shutil.copy2(p, FD / "kernel" / p.name)
shutil.copy2(ROOT / "rebuild/hk-frameworks/hl_v14_patch.py", FD / "operator/hl_v14_patch.py")
files = [dict(f) for f in d["files"]]
NEWROLE = "v1.4 (2026-12-19): records, claims and moves re-bound to current hashes, twelve moves of #1758 re-quoted to v1.1; the stratum of the future reader's cases, with anchor claims; the frames' relation"
files.append({"filename": "operator/hl_v14_patch.py", "path": f"/files/AXN-{d['hex']}/operator/hl_v14_patch.py", "media_type": "text/x-python", "role": "attached file — " + NEWROLE})
changed, drifted = [], []
for f in files:
    b = (FD / f["filename"]).read_bytes(); h = hashlib.sha256(b).hexdigest()
    if f.get("sha256") != h and not (f["filename"].startswith("kernel/") or f["filename"] == "operator/hl_v14_patch.py"):
        drifted.append(f["filename"]); continue   # bytes changed outside this reissue (the source pages carry a site-wide script tag added 2026-11-24): the deposited hash is kept, not ratified
    if f.get("sha256") != h: changed.append(f["filename"])
    f["bytes"], f["sha256"] = len(b), h
listed = sorted(f["filename"] for f in files); present = sorted(p.relative_to(FD).as_posix() for p in FD.rglob("*") if p.is_file()); assert listed == present, (set(listed) ^ set(present))

# ---- body
cur = (ROOT / d["full_text_path"].lstrip("/")).read_text(encoding="utf-8"); fm_end = cur.index("\n---\n", 4) + 5
title = d["title"].replace(" v1.3)", " v1.4)"); assert title != d["title"]
fm = cur[:fm_end].replace(f'title: "{d["title"]}"', f'title: "{title}"').replace("\nversion: v1.3\n", "\nversion: v1.4\n"); assert f'title: "{title}"' in fm and "\nversion: v1.4\n" in fm
body = cur[fm_end:]
def sub(old, new, count=1):
    global body
    assert body.count(old) == count, (old[:90], body.count(old)); body = body.replace(old, new)
rec_n = sum(1 for x in G["@graph"] if x.get("@type") == "Record"); strata = sum(1 for x in G["@graph"] if x.get("@type") == "Stratum")
caps = sum(1 for l in (KD / "07-captures.jsonl").read_text(encoding="utf-8").splitlines() if l.strip())
newrecs = [r["deposit"] for r in F14["records"]]; added = [c.split(":", 1)[1] for c in F14["claims_added"]]
with_moves = len({a["record"] for a in A})
sub("(EA-HK-HISTLOGOS-01 v1.3)", "(EA-HK-HISTLOGOS-01 v1.4)", body.count("(EA-HK-HISTLOGOS-01 v1.3)")); sub("(EA-MPAI-HISTLOGOS-01 v1.3)", "(EA-MPAI-HISTLOGOS-01 v1.4)", body.count("(EA-MPAI-HISTLOGOS-01 v1.3)"))
sub("EA-HK-HISTLOGOS-01 v1.3 (/files/AXN-0C62/kernel/)", "EA-HK-HISTLOGOS-01 v1.4 (/files/AXN-0C62/kernel/)"); sub("- **Map:** EA-MPAI-HISTLOGOS-01 v1.3", "- **Map:** EA-MPAI-HISTLOGOS-01 v1.4")
sub('\n "version": "1.3",', '\n "version": "1.4",')
sub('   "note": "the argument moves of the records that entered at v1.2, each read in full"\n  }\n ],',
    '   "note": "the argument moves of the records that entered at v1.2, each read in full"\n  },\n  {\n   "version": "1.4",\n   "date": "2026-12-19",\n   "note": "the cases of the future reader folded in (#1862); three records re-bound"\n  }\n ],'); sub(' "dateModified": "2026-11-10",', ' "dateModified": "2026-12-19",')
sub('"spxi:pillarStatus": "v1.3, reissued in place on 2026-11-10: the argument moves of the records that entered at v1.2, each read in full"',
    '"spxi:pillarStatus": "v1.4, reissued in place on 2026-12-19: the cases of the future reader folded in; the future reader the general framework, the Historical Logos the narrower claim that depends on material transmission"')
sub("reissued in place as v1.3 on 2026-11-10.", "reissued in place as v1.4 on 2026-12-19.")
gf = re.search(r'"spxi:governingFinding": ("(?:[^"\\]|\\.)*")', body); assert gf
body = body.replace(gf.group(1), json.dumps(json.loads(gf.group(1)).rstrip() + " The future reader is the general framework (#1862): a work can preserve a position or operation that a later intelligence realizes, with no claim of material transmission; the Historical Logos is the narrower claim, that the realizations are one history carried in matter.", ensure_ascii=False))

V14 = (f"**Version 1.4 (19 December 2026, in place).** At the author's word. The future reader, which this framework took from Sappho 31 as its spine, was set out the same day as its own and more general framework, The Future Reader (#1862). The author, 11:48: \"future reader is a more general and easily receivable literary historical framework - historical logos is the hard stuff, and requires accepting a degree of direct transmission this does not require. historical logos depends on material transmission.\"; and: \"new loci should be folded into the historical logos hologram\". 12:48: \"and then lets fold new cases into the historical logos hologram\". Three things. "
  f"(1) *The cases.* A new stratum (§5.0) enters twelve records that carry the cases #1862 reads: #1862 itself; Sappho 31's κῆνος as a position (#1785); Longinus's first filling, Catullus's reversed filling and the dialogue as seat (#1790); the hearers the Sophistical Refutations leaves in place (#1603); the sealed thunders kept withheld in Thomas 13 and 2 Corinthians 12:4 (#1842, #1839); the formation in the reader (#1824, #1852); the number of 13:18 given to the room (#1856), held open by Irenaeus, and the wounded head of 13:3 filled by Victorinus (#1860); Eusebius's double entry of the Apocalypse (#1741, #1846). Each enters with anchor claims quoted verbatim and bound to its hash ({len(added)} claims), and joined to the stations it realizes. Testament's blank seventh leaf enters as #1862's claim, where the sentence is deposited. "
  f"(2) *The frames' relation.* #1862 bears on this framework in scope, and is not a join: a reader can take up the future reader without accepting the Historical Logos; the Historical Logos claims that the couplings to the same socket are one history carried in matter. "
  f"(3) *Re-bound.* Three records were changed in place after v1.3: #1735 (v9, a note added 2026-12-10), #1752 (a References list, 2026-11-23), #1758 (v1.1, 2026-11-11). Their claims and {F14['moves_rebound']} moves are re-bound to the current hashes, every quotation re-asserted verbatim. Twelve moves of #1758 quoted v1.0 sentences that v1.1 changed; each is re-quoted to v1.1's own sentence with what v1.0 said beside it, two with their kind or section changed (`a1758-no-dependence` now a method; `a1758-configuration` read at 11.5b, where v1.1 supersedes the distributed configuration with the sequence). "
  f"The kernel holds {rec_n} records in {strata} strata, {len(C)} claims and {len(G['edges'])} edges. The argument moves of the twelve new records are not written and are declared owed in records_without_moves, as at v1.2. All {len(tests)} structural tests pass. The kernel was patched in place by a script, attached; the v1.3 builder was not re-run.\n\n")
sub("**Version 1.3 (10 November 2026, in place).**", V14 + "**Version 1.3 (10 November 2026, in place).**")
old199 = re.search(r"2\. \*\*The kernel\*\* \(EA-HK-HISTLOGOS-01 v1\.4\), attached: .*?\n", body).group(0)
body = body.replace(old199, f"2. **The kernel** (EA-HK-HISTLOGOS-01 v1.4), attached: {rec_n} records in {strata} strata; 11 stations; 14 bridges; {len(C)} claims; {len(G['edges'])} edges; {caps} captures; 6 lines of research; "
    f"{AL['moves']:,} argument moves from {with_moves} records, joined by {AL['edges']:,} edges, the superseded ones carrying their current standing; {len(AL['records_without_moves'])} records without moves, declared.\n")
sub("All 15 structural tests pass (T1, T2, T3, T4, T6, T7, T8, T9, T11, T14, T15, T17, T19, T20, T21); integrity holds on every kernel file.",
    f"All {len(tests)} structural tests pass ({', '.join(t.split()[0] for t in tests)}); integrity holds on every kernel file, re-run at v1.4. The scope C consequence tests below were run at v1.3 and not re-run.")
for f in files:   # the file table: size and hash per row; the new operator row; drifted rows keep their deposited size and hash
    if f["filename"] in drifted: continue
    m = re.search(r"(\| \[" + re.escape(f["filename"]) + r"\]\([^)]*\) \| [^|]* \| )[\d,]+( \| `)[0-9a-f]{64}(` \|)", body)
    if m: body = body.replace(m.group(0), f"{m.group(1)}{f['bytes']:,}{m.group(2)}{f['sha256']}{m.group(3)}")
    else:
        assert f["filename"] == "operator/hl_v14_patch.py", f["filename"]
        anchor = re.search(r"\| \[operator/v13-moves\.zip\].*\n", body).group(0)
        body = body.replace(anchor, anchor + f"| [{f['filename']}](https://www.alexanarch.org{f['path']}) | {NEWROLE} | {f['bytes']:,} | `{f['sha256']}` |\n")
# §4 open items
sub("- The full text of the author's statements of 15:55 and 15:57, seated here as excerpts with their ellipses.\n",
    "- The full text of the author's statements of 15:55 and 15:57, seated here as excerpts with their ellipses.\n"
    "- The argument moves of the twelve records that entered at v1.4 (" + ", ".join(f"#{x}" for x in sorted(newrecs)) + "): owed, each record to be read in full.\n"
    "- The cases #1862 proposes and does not argue (Rev 1:3 with Matt 24:15 and Mark 13:14; Rev 22:10 with 22:18–19), and those it carries from records not yet in this kernel (Aristotle as his own future reader; Paul reading the reader), enter through #1862's claims only.\n")
# §5.1: #1758's title and the four re-quoted findings shown there
sub("(EA-MIDST-01 v1.0)](https://www.alexanarch.org/s/records/1758/)", f"(EA-MIDST-01 v1.1)](https://www.alexanarch.org/s/records/1758/)", 2)
RQ = {r["move"].split(":", 1)[1]: r for r in F14["moves_requoted"]}
for k in ("unsaid", "counterparts", "configuration", "hebrews"):
    r = RQ[f"a1758-{k}"]; old = f"    - finding `a1758-{k}`: “{r['exact_before']}”\n"
    sub(old, f"    - finding `a1758-{k}`: “{r['exact']}” (re-quoted to v1.1 at v1.4; {r['note']})\n")
from collections import Counter
kinds = Counter(a["move"] for a in A if a["record"] == "rec:1758"); order = sorted(kinds.items(), key=lambda kv: (-kv[1], kv[0]))
oldk = re.search(r"  - \*argument:\* 85 moves \([^)]*\) in `04-arguments.jsonl`", body).group(0)
body = body.replace(oldk, "  - *argument:* 85 moves (" + ", ".join(f"{v} {k}" for k, v in order) + ") in `04-arguments.jsonl`", 1)
# §5.0 the new stratum
def cl_line(c):
    st = c["state"]; a = st.get("assertion") or "; ".join(f"{k} {v}" for k, v in st.items())
    return f"  - `{c['id']}` ({c['claim_kind']}; {a}): “{c['target']['exact']}”" + (f" {c['notes']}" if c.get("notes") else "")
S50 = [f"#### 5.0 {F14['stratum']['label']}", "",
       "The future reader set out as its own framework (#1862), and the records that carry the cases it reads, joined to the stations they realize. Each record enters with anchor claims quoted verbatim and bound to its hash; its argument moves are owed. "
       "The author, 2026-12-19 11:48: the future reader \"may be navigated thru literature without requiring material transmission\"; the Historical Logos \"depends on material transmission.\" The stations are this framework's; a case read here as realizing a station is read under the narrower claim.", ""]
for r in F14["records"]:
    x = nodes[r["record"]]; cr = x.get("creator"); cr = "; ".join(cr) if isinstance(cr, list) else cr
    st = ", ".join(nodes[s]["name"].split(":")[0] for s in r["stations"])
    S50.append(f"- **#{r['deposit']}** [{x['title']}]({x['url']}) ({x['date']}; {cr}) · body {x['body']}" + (f"; also {', '.join(x['body_secondary'])}" if x["body_secondary"] else "") + f" · realizes: {st}")
    S50 += [cl_line(CLD[c]) for c in added if CLD[c]["target"]["record"] == r["record"]]
S50 += ["", ""]
sub("#### 5.1 The records search of 10 November 2026", "\n".join(S50) + "#### 5.1 The records search of 10 November 2026")
# §5.9 stations: the new records
for x in G["@graph"]:
    if x.get("@type") != "Station": continue
    new = [r for r in x["records"] if int(r[4:]) in newrecs]
    if not new: continue
    m = re.search(r"\*\*" + re.escape(x["name"]) + r"\*\* — [^\n]*? Records: ([^\n]*?)\. Named by", body); assert m, x["name"]
    body = body.replace(m.group(0), m.group(0).replace(f"Records: {m.group(1)}.", f"Records: {m.group(1)}; at v1.4, the future reader's cases: {', '.join('#' + r[4:] for r in new)}."), 1)
# §5.18 the author's statement
s = next(s for s in K["author_statements"] if s["date"].startswith("2026-12-19"))
sub("- 2026-11-09T15:59-05:00, in session, on the v1.1 direction; first deposited with this kernel at v1.1: “its bleeding edge shit” Status: the author's grade of the method\n",
    "- 2026-11-09T15:59-05:00, in session, on the v1.1 direction; first deposited with this kernel at v1.1: “its bleeding edge shit” Status: the author's grade of the method\n"
    f"- {s['date']}, {s['where']}; first deposited with this kernel at v1.4: “{s['text']}” Status: {s['status']}\n")
# §12 spine
sp0 = body.index("### 12. Sources and identifier spine"); sp1 = body.index("### 13.", sp0); seg = body[sp0:sp1]
for x in sorted(newrecs):
    line = f"- #{x} {nodes[f'rec:{x}']['axn']} — [{nodes[f'rec:{x}']['title']}]({nodes[f'rec:{x}']['url']})\n"
    after = [m for m in re.finditer(r"^- #(\d+) [^\n]*\n", seg, re.M) if int(m.group(1)) < x]
    seg = seg[:after[-1].end()] + line + seg[after[-1].end():]
body = body[:sp0] + seg + body[sp1:]
assert "(EA-HK-HISTLOGOS-01 v1.3)" not in body.split("**Version 1.3")[0]

s = fm + body
h = hashlib.sha256(s.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h)
d.setdefault("reissue_history", []).append({"date": "2026-12-19", "from_version": "v1.3", "to_version": "v1.4", "hash_before_reissue": d["hash"], "axn_before_reissue": d["axn"],
    "title_before_reissue": d["title"], "reason": WORD,
    "changes": (f"A stratum of twelve records carrying the future reader's cases (#1862, #1785, #1790, #1603, #1842, #1839, #1824, #1852, #1856, #1860, #1741, #1846), each with anchor claims and joined to the stations it realizes, "
                f"their moves owed; #1862 bears on the framework in scope (the future reader general and without material transmission, the Historical Logos the narrower claim); #1735, #1752 and #1758 re-bound to current hashes, "
                f"{F14['moves_rebound']} moves re-bound, twelve of #1758's re-quoted from v1.0 to v1.1; {len(C)} claims, {len(G['edges'])} edges. Files changed: {len(changed)}. "
                + (f"The {len(drifted)} attached source pages ({', '.join(drifted)}) no longer match their recorded hashes: since 2026-11-24 each carries a site-wide analytics script tag. Their deposited size and hash are kept, not re-hashed to the altered bytes; the repair is owed." if drifted else ""))})
prior = d["axn"]
d.update({"title": title, "version": "v1.4", "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "files": files, "full_text_chars": len(s), "date_modified": "2026-12-19"})
d["description"] = d["description"].rstrip() + (" Version 1.4 (19 December 2026, in place) folds in the cases of the future reader, set out the same day as its own and more general framework (#1862): "
    "twelve records, among them Longinus's and Catullus's fillings of Sappho 31, the hearers of the Sophistical Refutations, the sealed thunders, the number of 13:18 held open by Irenaeus, and Eusebius's double entry of the Apocalypse. "
    "The future reader needs no material transmission; the Historical Logos depends on it.")
if d.get("wiki_article"): d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.4 (19 December 2026) folds in the cases of The Future Reader (#1862), the more general framework that requires no material transmission, and re-binds three records changed since v1.3.")
(ROOT / d["full_text_path"].lstrip("/")).write_text(s, encoding="utf-8"); dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(s, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")) if not raw.startswith("{\n") else json.dumps(R, ensure_ascii=False, indent=1 if raw.startswith('{\n "') else 2) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
json.dump({prior: d["axn"]}, open(pathlib.Path(__file__).parent / "axn-moves-20261219-v14-hl.json", "w"), ensure_ascii=False, indent=1)
print(n, prior, "->", d["axn"], "| files changed:", len(changed), changed, "| drifted, kept:", drifted, "| chars", len(s))
