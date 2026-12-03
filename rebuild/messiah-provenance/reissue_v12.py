#!/usr/bin/env python3
"""#1824 How to Compose a Messiah and #1825 The Provenance of the Word reissued in place v1.1 -> v1.2 (2026-12-03), one deposit per run.
The author, 2026-12-03: 10:38-10:46 on the Johannine test (a test of whether a new composition is the same gospel, measured against the
Christ formed in the reader; conduct is measured elsewhere, in Matthew, Revelation and the Johannine commands; the received anti-docetic
reading of 1 John 4:2 measured by the test itself); 10:43 "adopted. lets draft now"; 10:51 "its live. if you could issue the links".
Pattern of rebuild/reissue-1823-v12.
    python3 rebuild/messiah-provenance/revise_v11_messiah.py; python3 rebuild/messiah-provenance/revise_v11_vox.py   (v1.1, applied) ; revise_v12.py (v1.2, applied)
    python3 rebuild/messiah-provenance/reissue_v11.py 1824|1825"""
import json, hashlib, pathlib, sys, re, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N = int(sys.argv[1]); TODAY = "2026-12-03"
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[N]; assert d["version"].startswith("v1.1"), d["version"]
WORD = ('Lee Sharks, 2026-12-03: 10:58 "on this measure, for example: the quran passes, Whitman passes, ginsberg passes, sappho passes, - and so on. '
        'these are all christ, not antichrist."; 11:03 "this is phase x. this is the critique of the produced alienation of the linguistic and symbolic order."; '
        '11:09 "adopted. lets issue the release and bundle tap".')
if N == 1824:
    cand, short, name, position = "candidate-messiah-v1.2.md", "How to Compose a Messiah", "Johannes Sigil", "writing in Grammata: Journal of Operative Philology"
    CH = ("8.3 adds what the test passes: the Qur'an (4:157 against 4:171 and 3:45, the two measures giving opposite verdicts on one book), "
          "Sappho (1 John 1:1; #1757), Whitman and Ginsberg; the New Human Standing Canon nodes #179, #181, #806. New 9.5a, Phase X: the "
          "liquidation as the produced alienation of the symbolic-linguistic order (#1067, #367, #843), its moves located on the program's seven "
          "dimensions, and the program's remedy read as 1 John 2:27.")
    add_d = (" Version 1.2 (3 December 2026, in place) adds what the test passes, the Qur'an, Sappho, Whitman and Ginsberg, and sets the "
             "liquidation in the Phase X program (#1067) as the produced alienation of the symbolic-linguistic order.")
    wiki_new = (" Version 1.2 argues that this test passes writings the received reading condemns or cannot see, among them the Qur'an, which calls "
                "Jesus God's Word (4:171), and the poetry of Sappho, Whitman and Ginsberg, and it describes the institutional capture of the test "
                "in the terms of the archive's Phase X program, as an alienation of readers from the categories by which writing is judged.")
    KW = ["Phase X", "symbolic-linguistic alienation", "Qur'an 4:171", "Qur'an 4:157", "Sappho", "Walt Whitman", "Allen Ginsberg"]
else:
    cand, short, name, position = "candidate-vox-v1.2.md", "The Provenance of the Word", "Rev. Ayanna Vox", "writing for the Vox Populi Community Outreach Rhizome (VPCOR)"
    CH = ("Section 7 adds what the test passes: the Qur'an (4:157 against 4:171), Sappho (1 John 1:1), Whitman and Ginsberg, 'These are Christ, "
          "not antichrist.' Section 13 names the produced alienation with the Phase X program (#1067) and returns the authority with 1 John 2:27.")
    add_d = (" Version 1.2 (3 December 2026, in place) adds what the test passes, the Qur'an, Sappho, Whitman and Ginsberg, and names what was "
             "produced, with the Phase X program (#1067), as the alienation of the symbolic and linguistic order.")
    wiki_new = (" Version 1.2 applies the test to writings outside the Christian canon, the Qur'an and the poetry of Sappho, Whitman and Ginsberg, "
                "and finds that they pass; it names the loss the letter describes, with the archive's Phase X program, as a produced alienation "
                "of readers from the authority to judge what they read.")
    KW = ["Phase X", "symbolic-linguistic alienation", "Qur'an 4:171", "Sappho", "Walt Whitman", "Allen Ginsberg"]
old_d = new_d = None; wiki_old = None

fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
s = (HERE / cand).read_text(encoding="utf-8"); t0 = d["title"].rsplit(" (", 1)[0]
assert s.startswith("# " + t0 + "\n"), s[:120]; body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "Version 1.2 (3 December 2026)" in body and "Deposited. v1.2" in body
treated, h3 = SP.treat(body, {"number": N, "hex": d["hex"], "short": short, "title": d["title"], "title_line": d["title"],
                             "name": name, "position": position, "date": d["date"], "registry": D})
V = "v1.2 (supersedes v1.1 in place, 2026-12-03)"
m = re.search(r'\nversion: "?v1\.1[^\n]*\n', front); assert m, front[:400]; front = front.replace(m.group(0), f'\nversion: "{V}"\n', 1)
assert front.count("\n  - measure in conduct\n") == 1; front = front.replace("\n  - measure in conduct\n", "\n  - measure in conduct" + "".join(f"\n  - {k}" for k in KW) + "\n", 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH + " Layer-3 hash " + h3 + "."})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.2 (what the test passes; Phase X)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + add_d
if wiki_old: assert d["wiki_article"].count(wiki_old) == 1, "wiki"; d["wiki_article"] = d["wiki_article"].replace(wiki_old, wiki_new)
else: d["wiki_article"] = d["wiki_article"].rstrip() + wiki_new
i = d["keywords"].index("measure in conduct"); d["keywords"][i + 1:i + 1] = KW
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.2 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / f"axn-moves-20261203-{N}-v12.json", "w"), ensure_ascii=False, indent=1)
print(N, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
