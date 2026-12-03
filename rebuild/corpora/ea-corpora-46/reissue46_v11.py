#!/usr/bin/env python3
"""#1826 EA-CORPORA-46 reissued in place v1.0 -> v1.1 (2026-12-03): Oehler's tom. II is among the copies carried.

The deposit said tom. II was not among the Archive copies identified in session. It is: quaesupersuntom00oehlgoog, carried in
46/26, holds tom. II (De praescriptione, Adversus Marcionem, Adversus Valentinianos, Adversus Praxean), found while checking
The Second Custody's quotation of De praescriptione 37 (the text reads there "Mea est possessio, olim possideo").
The author, 2026-12-03 16:00 EST: "yes" (to the correction in place).

Changes: the seat record of 46/26 (title, scope, a verified locus; source.json is outside MANIFEST.sha256, so the seat's AXN
stands); its rows in data/api/corpora.json and datasets/corpora/corpora.json; the deposit text (seat 46/26's heading line,
the declared item and the owed item), re-hashed with a new AXN and the prior hash and AXN in reissue_history.
    python3 rebuild/corpora/ea-corpora-46/reissue46_v11.py
"""
import hashlib, json, pathlib, sys, unicodedata
ROOT = pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
TODAY = "2026-12-03"; N = 1826; C = "tertullian-oehler-1853-1854"
WORD = 'Lee Sharks, 2026-12-03 16:00 EST: "yes" (the correction of #1826 in place, offered 15:58).'
OLD_SCOPE = ("Oehler, Tertulliani quae supersunt omnia (Leipzig, 1853–54), the Archive's copies as catalogued: tom. I, tom. III (two copies) "
             "and two copies the catalogue does not number; tom. II not among them")
NEW_SCOPE = ("Oehler, Tertulliani quae supersunt omnia (Leipzig, 1853–54): tom. I (quintiseptimiifl0001fanc); tom. II "
             "(quaesupersuntom00oehlgoog, with De praescriptione, Adversus Marcionem, Adversus Valentinianos and Adversus Praxean, "
             "identified by content at v1.1); tom. III (quintiseptimiifl0003fran and quaesupersuntom01oehlgoog); and one copy the "
             "catalogue does not number (quintiseptimiif04tertgoog)")
LOCUS = ("De praescriptione 37.5, in tom. II — 'Mea est possessio, olim possideo' (text/quaesupersuntom00oehlgoog.ocr.txt; the layer "
         "reads 'Mea est possessio. Qnid bic' at the first occurrence)")
OLD_DECL = ("- Oehler's tom. II (1854), with the Prescription and Against Marcion: not among the Archive copies identified in session; the "
            "Prescription is carried in the edition of 1893 (46/25), Against Marcion in CSEL (46/24).")
NEW_DECL = ("- Oehler's tom. II (1854), with the Prescription and Against Marcion: carried in 46/26 as quaesupersuntom00oehlgoog, "
            "identified by content at v1.1 (v1.0 said it was not among the copies). The Prescription is also carried in the edition of "
            "1893 (46/25), Against Marcion in CSEL (46/24).")
OLD_OWED = "- Oehler's copies identified volume by volume, and tom. II found; the copies the catalogue does not number named."
NEW_OWED = "- The one Oehler copy the catalogue does not number (quintiseptimiif04tertgoog) identified by volume."

# the seat
sj = ROOT / "data/corpora" / C / "source.json"; s = json.loads(sj.read_text(encoding="utf-8"))
assert s["title"] == OLD_SCOPE and s["scope"] == OLD_SCOPE
t = " ".join(unicodedata.normalize("NFC", (ROOT / "data/corpora" / C / "text/quaesupersuntom00oehlgoog.ocr.txt").read_text(encoding="utf-8")).split())
assert "Mea est possessio, olim possideo" in t
s["title"] = s["scope"] = NEW_SCOPE
s["verified_loci"] = s["verified_loci"] + [LOCUS]; s["loci_note"] = None
s.setdefault("modifications", []).append({"date": TODAY, "fields": ["title", "scope", "verified_loci"], "reason": "tom. II identified by content among the copies carried; " + WORD})
sj.write_text(json.dumps(s, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
# the two indexes
PI, PM = ROOT / "data/api/corpora.json", ROOT / "datasets/corpora/corpora.json"
I = json.loads(PI.read_text(encoding="utf-8")); M = json.loads(PM.read_text(encoding="utf-8"))
r = next(x for x in I["corpora"] if x["corpus"] == C); r["scope"] = NEW_SCOPE; r["verified_loci"] = s["verified_loci"]
r = next(x for x in M["seats"] if x["corpus"] == C); r["title"] = r["scope"] = NEW_SCOPE
was_empty = r["verified_loci"] == "[]"; r["verified_loci"] = json.dumps(s["verified_loci"], ensure_ascii=False)
if was_empty: M["counts"]["with_verified_loci"] += 1
PI.write_text(json.dumps(I, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); PM.write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
# the deposit text and record
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); d = next(x for x in R["deposits"] if x["deposit_number"] == N)
assert d["version"] == "v1.0"
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8"); new = old
for a, b in ((OLD_SCOPE, NEW_SCOPE), (OLD_DECL, NEW_DECL), (OLD_OWED, NEW_OWED)):
    assert new.count(a) == 1, a[:60]; new = new.replace(a, b)
LOC_LINE = "- Loci: none read in this seat yet."
i = new.index("### Seat 46/26"); j = new.index("### Seat 46/27")
assert new[i:j].count(LOC_LINE) == 1; new = new[:i] + new[i:j].replace(LOC_LINE, "- Verified locus: " + LOCUS) + new[j:]
V = "v1.1 (supersedes v1.0 in place, 2026-12-03)"
fm_end = new.index("\n---\n", 4)
assert new[:fm_end].count("\nversion: v1.0\n") + new[:fm_end].count('\nversion: "v1.0"\n') == 1
new = new[:fm_end].replace("\nversion: v1.0\n", f'\nversion: "{V}"\n').replace('\nversion: "v1.0"\n', f'\nversion: "{V}"\n') + new[fm_end:]
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD,
    "changes": "Seat 46/26: Oehler's tom. II identified by content among the copies carried (quaesupersuntom00oehlgoog), with a verified locus at De praescriptione 37.5; the declared and owed items corrected."})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (Oehler's tom. II identified)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + " Version 1.1 (3 December 2026, in place) identifies Oehler's second volume among the copies carried in seat 46/26."
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
json.dump({prior: d["axn"]}, open(pathlib.Path(__file__).parent / "axn-moves-20261203-1826-v11.json", "w"), ensure_ascii=False, indent=1)
print(N, prior, "->", d["axn"], h[:16])
