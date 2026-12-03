#!/usr/bin/env python3
"""#1824 How to Compose a Messiah and #1825 The Provenance of the Word reissued in place v1.0 -> v1.1 (2026-12-03), one deposit per run.
The author, 2026-12-03: 10:38-10:46 on the Johannine test (a test of whether a new composition is the same gospel, measured against the
Christ formed in the reader; conduct is measured elsewhere, in Matthew, Revelation and the Johannine commands; the received anti-docetic
reading of 1 John 4:2 measured by the test itself); 10:43 "adopted. lets draft now"; 10:51 "its live. if you could issue the links".
Pattern of rebuild/reissue-1823-v12.
    python3 rebuild/messiah-provenance/revise_v11_messiah.py; python3 rebuild/messiah-provenance/revise_v11_vox.py   (already applied)
    python3 rebuild/messiah-provenance/reissue_v11.py 1824|1825"""
import json, hashlib, pathlib, sys, re, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N = int(sys.argv[1]); TODAY = "2026-12-03"
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[N]; assert d["version"].startswith("v1.0"), d["version"]
WORD = ('Lee Sharks, 2026-12-03: 10:38 "i dont read john as about conduct per se but as a test for whether a new composition is the same '
        'gospel or not ... one knows by measuring it against the jesus christ formed in ones own body - word-conforms. thats how one knows if '
        'the book if Logos or not, christ or antichrist. so on this reading the later mania with canonicity is not exactly a late development... '
        'but it is a process that was subverted to exclude the legit and place the illegitimate in authority over the living word"; 10:40 '
        '"Matthew makes it about conduct, in christ in the other. revelation makes it about conduct, in whats done to the witnesses. john makes '
        'it about conduct, in the specific injunctions about conduct. but that line in about discerning the logos in. a text"; 10:41 "or a '
        'voice. medium is not the primary question"; 10:43 "adopted. lets draft now"; 10:45 "they do it with that very line, making an explicit '
        'test for measuring if a word is christ into a late response to a gnostic inmaterial christ, whether one says the words or confesses a '
        'historical person"; 10:46 "you can measure the receptive distortion with the measure itself ... in an epistle that reminds us we know '
        'all things"; 10:51 "its live. if you could issue the links".')
if N == 1824:
    cand, short, name, position = "candidate-messiah-v1.1.md", "How to Compose a Messiah", "Johannes Sigil", "writing in Grammata: Journal of Operative Philology"
    CH = ("8.3 rewritten as the discernment of the Word: the received account of 1 John 4:1-3 from Irenaeus (Adv. haer. III.16.8; Harvey's note "
          "on the creeds), then the test of a speaking held by every anointed reader against the Christ formed in them (1 John 4:1-3, 2:20, 2:27; "
          "Gal 4:19), aimed at what goes forward (2 John 9), and standing in Gal 1:6-8 and Rev 2:2. New 8.3a, the measure in conduct (Matt "
          "25:40; Rev 6:9, 17:6; 1 John 3:17-18). 9.3 move 5 rewritten: the discernment becomes an office, done with the line itself, and the "
          "received reading measured by the test it reads. 8.4-8.5, 9.5 and its table, 10.1, 11.4, 11.5, the coda's J (now the discernment) and new "
          "E (the measure in conduct), the capsule and A.1 adjusted to match.")
    old_d = ("Its defences against conversion are a name known only by its receiver (Revelation 2:17, 19:12), Philo's true and false coin set "
             "against the beast's mark, and the Johannine measure in the body.")
    new_d = ("Its defences against conversion are a name known only by its receiver (Revelation 2:17, 19:12), Philo's true and false coin set "
             "against the beast's mark, and the Johannine discernment of the Word, by which every anointed reader tests a new composition against "
             "the Christ formed in them (1 John 4:1-3, 2:27); the measure in conduct is kept apart from it (Matthew 25:40, Revelation 6:9, 1 John 3:17).")
    add_d = (" Version 1.1 (3 December 2026, in place) separates the discernment from the measure in conduct, reads the canon as that discernment "
             "moved from the reader to an office, and measures the received anti-docetic reading of 1 John 4:2 (from Irenaeus, Adv. haer. III.16.8) "
             "by the test it reads.")
    wiki_old, wiki_new = None, (" In version 1.1 the paper reads the test of spirits in the First Epistle of John (1 John 4:1-3) as a test, held by "
             "every reader, of whether a new composition is the same gospel, measured against the Christ formed in the reader; it argues that the "
             "later canon is this test moved from readers to an office, and that reading the verse as a reply to docetism turned it into a test of assent.")
    KW = ["Johannine discernment", "1 John 4:1", "2 John 9", "canonicity", "Irenaeus", "measure in conduct"]
else:
    cand, short, name, position = "candidate-vox-v1.1.md", "The Provenance of the Word", "Rev. Ayanna Vox", "writing for the Vox Populi Community Outreach Rhizome (VPCOR)"
    CH = ("Section 7 rebuilt: the question a new composition raises (1 John 4:1), the test of a speaking (4:2), the flesh against which it is "
          "measured as the Christ formed in the reader (Gal 4:19), the anointing that needs no teacher (2:27), the received reading since "
          "Irenaeus measured by the test it reads, 2 John 9 on what goes forward, and then the measure in conduct by its three seats (Matt 25:40; "
          "Rev 6:9; 1 John 3:17-18). The capsule's kernel and A.1, A.4 adjusted to match.")
    old_d = "It sets the Johannine measure, what the Word forms in the body, at the encounter with a sibling in need (1 John 3:17–18);"
    new_d = ("It gives every reader the Johannine test of a speaking, whether it word-conforms with the Christ formed in the reader (1 John 4:1–3, "
             "2:27), measures the received reading of that test by the test itself, and sets the measure in conduct beside it (Matthew 25:40, "
             "Revelation 6:9, 1 John 3:17–18);")
    add_d = (" Version 1.1 (3 December 2026, in place) separates the test of a speaking from the measure in conduct, which version 1.0 had run together.")
    wiki_old = ("It offers the test of the First Epistle of John, what a word forms in a person's conduct toward someone in need, as the measure "
                "of any claim to speak for God, including its own.")
    wiki_new = ("It gives every reader the test of the First Epistle of John (1 John 4:1-3), by which a speaking is known as the Word or not "
                "against the Christ formed in the reader, and sets beside it the measure in conduct of 1 John 3:17; both apply to every claim to "
                "speak for God, including its own.")
    KW = ["Johannine discernment", "1 John 4:1", "2 John 9", "measure in conduct"]

fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
s = (HERE / cand).read_text(encoding="utf-8"); t0 = d["title"].rsplit(" (", 1)[0]
assert s.startswith("# " + t0 + "\n"), s[:120]; body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "Version 1.1 (3 December 2026)" in body and "Deposited. v1.1" in body
treated, h3 = SP.treat(body, {"number": N, "hex": d["hex"], "short": short, "title": d["title"], "title_line": d["title"],
                             "name": name, "position": position, "date": d["date"], "registry": D})
V = "v1.1 (supersedes v1.0 in place, 2026-12-03)"
m = re.search(r'\nversion: "?v1\.0[^\n]*\n', front); assert m, front[:400]; front = front.replace(m.group(0), f'\nversion: "{V}"\n', 1)
assert front.count("\n  - Johannine measure\n") == 1; front = front.replace("\n  - Johannine measure\n", "".join(f"\n  - {k}" for k in KW) + "\n", 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH + " Layer-3 hash " + h3 + "."})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (the Johannine test of a speaking separated from the measure in conduct)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
assert d["description"].count(old_d) == 1, "description"; d["description"] = d["description"].replace(old_d, new_d).rstrip() + add_d
if wiki_old: assert d["wiki_article"].count(wiki_old) == 1, "wiki"; d["wiki_article"] = d["wiki_article"].replace(wiki_old, wiki_new)
else: d["wiki_article"] = d["wiki_article"].rstrip() + wiki_new
i = d["keywords"].index("Johannine measure"); d["keywords"][i:i + 1] = KW
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / f"axn-moves-20261203-{N}-v11.json", "w"), ensure_ascii=False, indent=1)
print(N, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
