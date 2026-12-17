#!/usr/bin/env python3
"""#1846 Erratum to the Phase X Program (EA-ERRATUM-PHASEX-ORDER-01) reissued in place v1.0 -> v1.1 (2026-12-17).
The author, 12:34: "the point i was trying to make in the phase x erratum is that restoring revelation *is* emancipation in the symbolic
linguistic order..."; 12:35: "this is what symbolic emancipation preceding material looks like - so long as it proceeds into the material";
12:36: "yes, lets fold it in"; 12:41: "yup" (to the draft), and "correct gasnt to hasnt" (in the quotation of 12:34).
Adds §3.5c (FOLD-DRAFT.md); points §3.5a to it; composition note, minimum answer, G.5 edge, status, designation and version notes.
    python3 rebuild/reissue-1846-v11/reissue_1846_v11.py"""
import json, hashlib, pathlib, re, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
TODAY = "2026-12-17"; N = 1846
FOLD = (HERE / "FOLD-DRAFT.md").read_text(encoding="utf-8").strip()
assert "hasnt gone anywhere" in FOLD and "gasnt" not in FOLD
WORD = ('Lee Sharks, 2026-12-17 12:34: "the point i was trying to make in the phase x erratum is that restoring revelation *is* emancipation in the symbolic linguistic order. '
        'this is what it looks like. it is a foundational erasure. the erasure hasnt gone anywhere - it persists in the material substance of the present."; 12:35: '
        '"this is what symbolic emancipation preceding material looks like - so long as it proceeds into the material"; 12:36: "yes, lets fold it in"; 12:41: "yup".')
EDITS = [
    ("Seating it in that line is owed and is not done here.",
     "Seating this node in that line is owed and is not done here. §3.5c gives the line's founding instance: the custody of Revelation itself."),
    ("When a summarizer composes Phase X after this erratum, it does nine things:",
     "When a summarizer composes Phase X after this erratum, it does ten things:"),
    ("Revelation's counter-principle worth (ἄξιος) against grant (ἐδόθη) (§3.5b).\n",
     "Revelation's counter-principle worth (ἄξιος) against grant (ἐδόθη) (§3.5b).\n"
     "- It gives the founding instance (§3.5c): the custody of Revelation as the beast's operation on the book itself, kept with its authority withheld (Eusebius's εἰ φανείη, Dionysius's grading, Luther's unnumbered 1522 placement, Gal 1:12 read as the source of the incipit it cites), and its restoration, in the author's words, as what symbolic emancipation preceding material looks like, so long as it proceeds into the material.\n"),
    (" The erratum takes its warrant from Marx himself",
     " Its founding instance is the custody of Revelation, kept in the collection with its authority withheld; restoring it is, in Lee Sharks's words, what symbolic emancipation preceding material looks like, so long as it proceeds into the material. The erratum takes its warrant from Marx himself"),
    ("  EA-ERRATUM-PHASEX-ORDER-01 :: reads :: Revelation 13:2-18; 17:13-14; 5:2-12\n",
     "  EA-ERRATUM-PHASEX-ORDER-01 :: reads :: Revelation 13:2-18; 17:13-14; 5:2-12\n"
     "  EA-ERRATUM-PHASEX-ORDER-01 :: reads :: Eusebius HE 3.25.2-4; 7.25.4, 26\n"),
    ("Status             : Deposited. v1.0, 12 December 2026.",
     "Status             : Deposited. v1.1, 17 December 2026 (v1.0, 12 December 2026)."),
    ("**Designation:** EA-ERRATUM-PHASEX-ORDER-01 · v1.0 · 12 December 2026 ·",
     "**Designation:** EA-ERRATUM-PHASEX-ORDER-01 · v1.1 · 17 December 2026 (v1.0, 12 December 2026) ·"),
    ("  - the Revelation node seated in the Revelation First line (§3.5).\n",
     "  - the Revelation node seated in the Revelation First line (§3.5).\n"
     "- v1.1, 17 December 2026, reissued in place at the author's word (12:36: \"yes, lets fold it in\"; 12:41: \"yup\"). The author, 12:34: \"the point i was trying to make in the phase x erratum is that restoring revelation *is* emancipation in the symbolic linguistic order\"; 12:35: \"this is what symbolic emancipation preceding material looks like - so long as it proceeds into the material\". "
     "§3.5c added: the founding instance, the custody of Revelation, with the received reading first; Eusebius HE 3.25.2 and 3.25.4 and Dionysius at 7.25.4 checked in Lake as seated; Luther's 1522 placement, Gal 1:12 and the received order's withdrawal of the book's power to explain the collection from #1851 §§3.8, 3.12, 3.13. "
     "§3.5a now points to §3.5c; the composition note has a tenth item; the minimum answer carries the instance; G.5 records the Eusebius loci. The Kapital node's own seating in the Revelation First line stays owed. Nothing else changes.\n"),
]
d = D[N]; assert d["version"] == "v1.0", d["version"]
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
l3_old = SP.layer3_hash(old); assert old.count(l3_old) >= 1
s = old
ANCHOR = "\n**3.6 Collective power: cooperation and manufacture**"
assert s.count(ANCHOR) == 1; s = s.replace(ANCHOR, "\n" + FOLD + "\n" + ANCHOR, 1)
for a, b in EDITS: assert s.count(a) == 1, a; s = s.replace(a, b, 1)
V = "v1.1 (supersedes v1.0 in place, 2026-12-17)"
m = re.search(r'\nversion: "?v1\.0[^"\n]*"?\n', s); assert m; s = s.replace(m.group(0), f'\nversion: "{V}"\n', 1)
l3 = SP.layer3_hash(s); s = s.replace(l3_old, l3); assert SP.layer3_hash(s) == l3
h = hashlib.sha256(s.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("§3.5c added (the founding instance: restoring Revelation; Eusebius HE 3.25.2-4 and 7.25.4, 26; #1851 §§3.8, 3.12, 3.13); §3.5a points to it; "
      "composition note (ten items), minimum answer, G.5, status, designation and version notes. Layer-3 hash " + l3 + ".")
DESC_ADD = (" Its founding instance (§3.5c) is the custody of Revelation, kept in the collection with its authority withheld; restoring it is, in the author's words, "
            "what symbolic emancipation preceding material looks like, so long as it proceeds into the material.")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (§3.5c, the founding instance: restoring Revelation)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY, "description": d["description"].rstrip() + DESC_ADD})
if "full_text_chars" in d: d["full_text_chars"] = len(s)
d.setdefault("modifications", []).append({"date": TODAY, "field": "text, description", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(s, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(s, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261217-1846-v11.json", "w"), ensure_ascii=False, indent=1)
print(N, prior, "->", d["axn"], h[:16], "L3", l3[:16])
