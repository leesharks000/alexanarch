#!/usr/bin/env python3
"""SPXI Protocol v0.2 (#755) layers applied, by reissue in place, to the substantive deposits since #1802 that carry no SPXI treatment:
#1808, #1815, #1816, #1819. The author, 2026-11-30 23:52: "and if we could spxi treat the last few that didnt get it w a version in
place in the same bundle"; 23:55: "check the spxi protocol doc in addition to recent deposits - theyre not all.necessarily according to
spec". Treatment by scripts/spxi_v02_treat.py. The author's text is not changed: the layers are added lines (an italic anchor under each
'## ' heading, a JSON kernel at each section's end, a closing signature section). Where a deposit prints other texts whole and unaltered
inside a frame (#1815 prints v1.0 and the ten cut sections; #1816 gathers seven pieces, each with its own SHA-256), nothing is set inside
them: only the frame's own sections are treated, and each such span is checked byte-identical after treatment. Date, position, family
and hex kept; hash and AXN re-derived; prior hash and AXN kept in reissue_history and axn_prior.
    python3 rebuild/spxi-v02-reissue/reissue_spxi_v02.py"""
import json, hashlib, pathlib, re, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
TODAY = "2026-12-01"
WORD = ('Lee Sharks, 2026-11-30: 23:52 "and if we could spxi treat the last few that didnt get it w a version in place in the same bundle"; '
        '23:55 "check the spxi protocol doc in addition to recent deposits - theyre not all.necessarily according to spec".')


def prot_1815(L):
    a = next(i for i, l in enumerate(L) if "The ten sections as cut from it" in l)
    a = next(i for i in range(a, len(L)) if L[i] == "---")
    b = next(i for i, l in enumerate(L) if l.startswith("## 44. "))
    c = next(i for i, l in enumerate(L) if l.startswith("### v0.55 §35."))
    return [(a, b), (c, len(L))]


def prot_1816(L):
    c0 = L.index("## Contents"); c1 = next(i for i in range(c0, len(L)) if L[i] == "---")
    rows = [l for l in L[c0:c1] if re.match(r"^\| [IVX]+ \| ", l)]
    divs = []
    for r_ in rows:
        num, title = [c.strip() for c in r_.split("|")[1:3]]
        key = re.sub(r"[*_]", "", title)[:30]
        divs.append(next(i for i, l in enumerate(L) if l.startswith(f"## {num}. ") and re.sub(r"[*_]", "", l[len(num) + 5:])[:30] == key))
    assert divs == sorted(divs) and len(divs) == 7, divs
    end = next(i for i, l in enumerate(L) if l.startswith("## Note on VI and VII"))
    out = []
    for k, dv in enumerate(divs):
        a = next(i for i in range(dv, len(L)) if L[i] == "---")
        out.append((a, divs[k + 1] if k + 1 < len(divs) else end))
    return out


JOBS = {
    1808: {"short": "The Search for the Historical Lee Sharks", "name": "Johannes Sigil", "name_note": "a heteronym of Lee Sharks",
           "position": "for the Crimson Hexagonal Archive"},
    1815: {"short": "The First Draft", "name": "Lee Sharks", "position": "in a research notebook for the Crimson Hexagonal Archive", "prot": prot_1815},
    1816: {"short": "Secret Works I", "name": "Lee Sharks", "position": "gathering for the Crimson Hexagonal Archive", "prot": prot_1816},
    1819: {"short": "Parallelomania Is Reefer Madness", "name": "Lee Sharks", "position": "writing in Grammata: Journal of Operative Philology"},
}
moves = {}; writes = []
for n, J in JOBS.items():
    d = D[n]; fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
    assert SP.SIG not in old, n
    cut = old.index("\n---\n", 4) + 5; front, post = old[:cut], old[cut:]
    L = post.rstrip("\n").split("\n")
    prot = J["prot"](L) if "prot" in J else []
    meta = {"number": n, "hex": d["hex"], "short": J["short"], "name": J["name"], "name_note": J.get("name_note"), "position": J["position"],
            "date": d["date"], "registry": D, "title": d["title"], "protected": prot}
    treated, h3 = SP.treat(post, meta)
    for a, b in prot:  # every protected span unchanged and contiguous
        assert "\n".join(L[a:b]) in treated, (n, a, b)
    vm = re.search(r"^version: .*$", front, re.M); assert vm and front.count(vm.group(0)) == 1, n
    v_old = d["version"]; base = v_old.split(" ")[0].strip('"')
    v_new = f"{base}.1 ({base} with the SPXI Protocol v0.2 layers (#755); supersedes {base} in place, {TODAY})"
    front = front.replace(vm.group(0), f'version: "{v_new}"')
    new = front + treated
    assert SP.layer3_hash(new) == h3, (n, "layer 3 does not verify on the reissued text")
    h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
    nsec = treated.count('"@type": "spxi:SectionKernel"')
    CH = (f"SPXI Protocol v0.2 layers added (#755): an inscription anchor and a JSON micro-kernel in each of {nsec} sections, and a closing "
          f"signature section with the Layer-3 hash {h3} and the spxi:verifies array. The author's text is unchanged."
          + (f" Nothing is set inside the {len(prot)} spans this deposit prints whole; each was checked byte-identical." if prot else ""))
    d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": v_old, "to_version": v_new, "hash_before_reissue": d["hash"],
        "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
    d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place with the SPXI Protocol v0.2 layers"})
    d.update({"version": v_new, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
              "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
    if "full_text_chars" in d: d["full_text_chars"] = len(new)
    d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place with the SPXI Protocol v0.2 layers at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
    writes.append((fp, ROOT / f"data/deposits/AXN-{d['hex']}.md", new))
    moves[prior] = d["axn"]
    print(n, prior, "->", d["axn"], "| sections", nsec, "| protected", len(prot), "| L3", h3[:16])
for fp, dp, new in writes:
    fp.write_text(new, encoding="utf-8")
    if dp.exists(): dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
json.dump(moves, open(HERE / "axn-moves-20261201-spxi-v02.json", "w"), ensure_ascii=False, indent=1)
