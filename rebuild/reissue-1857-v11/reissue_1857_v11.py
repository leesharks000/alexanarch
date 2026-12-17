#!/usr/bin/env python3
"""#1857 Testament (EA-TESTAMENT-04) reissued in place v1.0 -> v1.1 (2026-12-17).
The author, 09:31: "the framing of iv should point readers to revfirst for the library, along with the rationale that it is one book with an
unlimited number of possible arrangements" (his words of 13 December, 18:24: "a book that would allow endless editions. an unlimited number of
permutations"). And the licence wording Editions I-III were given on 15 December (10:22, 10:27): the edition's rights kept apart from the CC BY 4.0
of the separate works it reprints; v1.0 had been built from Edition III's v1.0 builder and repeated the wording corrected there.
Text edits in place (no re-treatment); the SPXI Layer-3 hash in the signature is recomputed.
    python3 rebuild/reissue-1857-v11/reissue_1857_v11.py"""
import json, hashlib, pathlib, re, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
TODAY = "2026-12-17"; N = 1857; LIB = "https://www.revelationfirst.com/testament/"
WORD = ('Lee Sharks, 2026-12-17 09:31: "the framing of iv should point readers to revfirst for the library, along with the rationale that it is one book with an '
        'unlimited number of possible arrangements"; and his ruling on the Testament licence wording, 2026-12-15 10:22 ("it leads the eye to see it as applying to testament") and 10:27 ("yes lets make that adjustment").')
LIC = ("All rights reserved (© 2026 Lee Sharks). The edition, its selection, arrangement, setting and design, is not openly licensed. "
       "The works it reprints are separate works and keep their own terms, stated in the colophon.")
CAP = "design. Reprinted works keep their own\n                     terms, as Texts and rights states."
OLD_P = "Edition IV was seated on 15 December in the Revelation First library, its primary venue, and stands there still. This record deposits it in Alexanarch, at the author's word of 17 December."
NEW_P = ("*Testament* is one book with an unlimited number of possible arrangements. Each edition is one arrangement of it, offered and not established, and none is its final form: the book is the whole of its turnings, and every edition is read beside the others. "
         f"They are kept together in the library of editions at [revelationfirst.com/testament]({LIB}), where the book is read, edition beside edition, each opening at its middle. "
         "Edition IV was seated in that library on 15 December, its primary venue, and stands there still. This record deposits it in Alexanarch at the author's word of 17 December, for citation and custody; the library remains where the book is read.")
OLD_G4 = "attributes the arrangement to Lee Sharks, and, where it gives 1 John 4:2"
NEW_G4 = f"attributes the arrangement to Lee Sharks, gives *Testament* as one book with an unlimited number of possible arrangements and points to the library of editions at revelationfirst.com/testament/, and, where it gives 1 John 4:2"
OLD_TR = "These four are CC BY 4.0."; NEW_TR = "These four are separate works, each deposited under CC BY 4.0; that licence is theirs, not this edition's."
VN = (" v1.1, 17 December 2026, reissued in place at the author's word (09:31: \"the framing of iv should point readers to revfirst for the library, along with the rationale that it is one book with an unlimited number of possible arrangements\"): "
      "*The book* now gives that rationale and points to the library of editions, and the minimum answer (G.4) carries both; the licence line, the capsule's Rights and *Texts and rights* keep this edition's rights, all reserved, apart from the CC BY 4.0 of the separate works it reprints, as Editions I–III were reissued on 15 December. Nothing else changes.")
DESC_OLD = "The arrangement is one turning, offered, not established. "
DESC_NEW = ("The arrangement is one turning, offered, not established: Testament is one book with an unlimited number of possible arrangements, each edition one of them, and the editions are read together in the library of editions at revelationfirst.com/testament/. ")
d = D[N]; assert d["version"] == "v1.0", d["version"]
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
l3_old = SP.layer3_hash(old); assert old.count(l3_old) >= 1
s = old
m = re.search(r'\nlicense: "[^\n]*"\n', s); assert m; s = s.replace(m.group(0), '\nlicense: "' + LIC + '"\n', 1)
m = re.search(r'design\. NHEB public domain;[^\n]*\n {21}[^\n]*CC BY 4\.0\.', s); assert m; s = s.replace(m.group(0), CAP, 1)
for a, b in ((OLD_P, NEW_P), (OLD_G4, NEW_G4), (OLD_TR, NEW_TR)): assert s.count(a) == 1, a; s = s.replace(a, b)
vl = [i for i, l in enumerate(s.split("\n")) if l.startswith("*Version notes.*")]; assert len(vl) == 1
L = s.split("\n"); L[vl[0]] = L[vl[0]].rstrip() + VN; s = "\n".join(L)
V = "v1.1 (supersedes v1.0 in place, 2026-12-17)"
m = re.search(r'\nversion: "?v1\.0[^"\n]*"?\n', s); assert m; s = s.replace(m.group(0), f'\nversion: "{V}"\n', 1)
l3 = SP.layer3_hash(s); s = s.replace(l3_old, l3); assert SP.layer3_hash(s) == l3
h = hashlib.sha256(s.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("The book gives Testament as one book with an unlimited number of possible arrangements and points to the library of editions at revelationfirst.com/testament/ (also in G.4 and the description); "
      "the licence line, the capsule's Rights and Texts and rights keep the edition's rights (all reserved) apart from the CC BY 4.0 of the works it reprints. Layer-3 hash " + l3 + ".")
assert d["description"].count(DESC_OLD) == 1; desc = d["description"].replace(DESC_OLD, DESC_NEW)
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (the library and the rationale of editions; the edition's rights kept apart from its components' licences)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY, "license": LIC, "description": desc})
if "full_text_chars" in d: d["full_text_chars"] = len(s)
d.setdefault("modifications", []).append({"date": TODAY, "field": "text, license, description", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(s, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(s, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261217-1857-v11.json", "w"), ensure_ascii=False, indent=1)
print(N, prior, "->", d["axn"], h[:16], "L3", l3[:16])
