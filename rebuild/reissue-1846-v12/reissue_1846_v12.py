#!/usr/bin/env python3
"""#1846 Erratum to the Phase X Program (EA-ERRATUM-PHASEX-ORDER-01) reissued in place v1.1 -> v1.2 (2026-12-17).
The author, 13:08: "it can go in" (the sentence on Rev 1:1, ἣν ἔδωκεν, offered after v1.1).
Adds one item to §3.5c's "What the instance does": the book's own giving runs from the source. ἐδόθη/ἐδόθησαν counted in Nestle 1904 as seated.
    python3 rebuild/reissue-1846-v12/reissue_1846_v12.py"""
import json, hashlib, pathlib, re, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
TODAY = "2026-12-17"; N = 1846
REV = (ROOT / "data/corpora/gnt-nestle1904/text/Rev.txt").read_text(encoding="utf-8").split("\n")
verses = [l.split("\t")[0] for l in REV if re.search(r"ἐδόθη", l)]
assert len(verses) == 20, len(verses)
for v in ("Rev 6:11", "Rev 11:1", "Rev 19:8", "Rev 20:4", "Rev 13:5", "Rev 13:7", "Rev 13:14", "Rev 13:15"): assert v in verses, v
r11 = [l for l in REV if l.startswith("Rev 1:1\t")][0]; assert "Ἀποκάλυψις Ἰησοῦ Χριστοῦ, ἣν ἔδωκεν αὐτῷ ὁ Θεός" in r11 and "διὰ τοῦ ἀγγέλου αὐτοῦ" in r11
ANCH = "- *§3.5b's operation gets its founding case.* Capacity is separated from authority in the book that names the beast. Eusebius's εἰ φανείη is the grant; Revelation 5's ἄξιος is what it withholds.\n"
ADD = ("- *The book's own giving runs from the source.* Everything in Revelation is given: ἐδόθη or ἐδόθησαν stands in twenty verses (Nestle 1904, as seated), "
       "and it gives the seer his reed (11:1), the souls their white robes (6:11), the bride her linen (19:8) and the enthroned their judgment (20:4), as it gives the beast its mouth and its war (13:5, 13:7). "
       "Grant as such is not the beast's mark. The beast's mark is a grant of what is not its own, from the dragon (13:2), set over what is worthy (§3.5b). "
       "The book itself is given from the source: \"Ἀποκάλυψις Ἰησοῦ Χριστοῦ, ἣν ἔδωκεν αὐτῷ ὁ Θεός\" (1:1), God to Jesus Christ, and on by his angel to his servant John (1:1–2). "
       "Eusebius's εἰ φανείη runs the other way: the receiver grants standing to what it received.\n")
OLD_ST = "Status             : Deposited. v1.1, 17 December 2026 (v1.0, 12 December 2026)."
NEW_ST = "Status             : Deposited. v1.2, 17 December 2026 (v1.0, 12 December 2026)."
OLD_DG = "**Designation:** EA-ERRATUM-PHASEX-ORDER-01 · v1.1 · 17 December 2026 (v1.0, 12 December 2026) ·"
NEW_DG = "**Designation:** EA-ERRATUM-PHASEX-ORDER-01 · v1.2 · 17 December 2026 (v1.0, 12 December 2026) ·"
VN = ("- v1.2, 17 December 2026, reissued in place at the author's word (13:08: \"it can go in\"): §3.5c's account of what the instance does gains one item, on Rev 1:1. "
      "ἔδωκεν there is the book given from the source; ἐδόθη is counted across Revelation (twenty verses, Nestle 1904 as seated) and found to give to the seer, the souls, the bride and the enthroned as well as to the beast, "
      "so the beast's mark is stated as a grant of what is not its own, set over what is worthy, and the custody's εἰ φανείη as standing granted by the receiver. Nothing else changes.\n")
WORD = 'Lee Sharks, 2026-12-17 13:08: "it can go in" (the sentence on Rev 1:1 offered after v1.1).'
d = D[N]; assert d["version"].startswith("v1.1"), d["version"]
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
l3_old = SP.layer3_hash(old); assert old.count(l3_old) >= 1
s = old
for a, b in ((ANCH, ANCH + ADD), (OLD_ST, NEW_ST), (OLD_DG, NEW_DG)): assert s.count(a) == 1, a; s = s.replace(a, b, 1)
vl = [i for i, l in enumerate(s.split("\n")) if l.startswith("- v1.1, 17 December 2026, reissued in place")]; assert len(vl) == 1
L = s.split("\n"); L.insert(vl[0] + 1, VN.rstrip("\n")); s = "\n".join(L)
V = "v1.2 (supersedes v1.1 in place, 2026-12-17)"
m = re.search(r'\nversion: "v1\.1[^"\n]*"\n', s); assert m; s = s.replace(m.group(0), f'\nversion: "{V}"\n', 1)
l3 = SP.layer3_hash(s); s = s.replace(l3_old, l3); assert SP.layer3_hash(s) == l3
h = hashlib.sha256(s.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": "§3.5c gains the item on Rev 1:1 (the book's own giving runs from the source). Layer-3 hash " + l3 + "."})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.2 (§3.5c, Rev 1:1)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(s)
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.2 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(s, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(s, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261217-1846-v12.json", "w"), ensure_ascii=False, indent=1)
(HERE / "ADD.txt").write_text(ADD + "\n" + VN, encoding="utf-8")
print(N, prior, "->", d["axn"], h[:16], "L3", l3[:16])
