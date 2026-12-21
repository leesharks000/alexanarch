"""Give the two tombstones (#1539, #1568) their original titles, for bibliographic identification.

The operator's ruling, 20 December 2026, 23:34 EST: "i think the withdrawals and tombstones should cite the titles: that surface is indexed,
not live... as of a couple days from now the indexed records it cites to reconstruct the chain may no longer be available for
reconstruction, and id prefer they were". Titles are not copyrightable (37 CFR 202.1(a)), and a title is not among the attribution
elements CC BY 4.0 s3(a)(1)(A) lets a licensor ask to have removed. Attribution and content stay withdrawn.

The tombstone text changes, so each AXN is re-derived from it, and the AXN being replaced joins axn_prior (the original AXN stays first).
    python3 rebuild/withdrawals-20261220/title_tombstones.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib

TITLES = {  # from the registry at b11e40df87, the commit before the removal
    1539: "論文197. 多層切替による中心秘匿構造",
    1568: ("係争文書の保証転用 — Rebuttal-as-Warrant (RAW-O): The Condition in Which a Displayed Source Is Presented as Warrant for a "
           "Claim Running Opposite to Its Own Evidential Function (EA-MMRS-RAW-01 v1.2)"),
}
WHEN = "2026-12-20"
REASON = ("Withdrawn under protest, in response to threatened legal action, without admission of liability and with all rights reserved. "
          "Attribution and content are not kept in public; the original title is kept for bibliographic identification, and the position "
          "and its identifiers are kept. See /removals/.")

regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
by = {d["deposit_number"]: d for d in reg["deposits"]}
for n, title in TITLES.items():
    e = by[n]
    o = e["axn_prior"][0]
    tp = ROOT / f"data/texts/AXN-{e['hex']}-text.md"
    t = tp.read_text(encoding="utf-8")
    old_sent = "Its title, attribution and content are not kept in public."
    assert old_sent in t, n
    t = t.replace(f"# Withdrawn record #{n}\n", f"# Withdrawn record #{n}: {title}\n", 1)
    t = t.replace(old_sent, f"Its original title was \u201c{title}\u201d. The title is kept for bibliographic identification and to document the "
                            "withdrawal; attribution and content are not kept in public, and the work is no longer served by the archive.", 1)
    tp.write_text(t, encoding="utf-8")
    (ROOT / f"data/deposits/AXN-{e['hex']}.md").write_text(t, encoding="utf-8")
    h = hashlib.sha256(t.encode("utf-8")).hexdigest()
    axn = axn_lib.derive_axn(h, e["hex"], e["family"])
    axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
    e["axn_prior"].append({"axn": e["axn"], "hash": e["hash"], "until": WHEN, "why": "the tombstone text given the original title; the AXN is re-derived from it"})
    clusters = axn_lib.axn_clusters_from_hash(h)
    e.update({"axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
              "axn_reading": axn_lib.axn_reading_from_clusters(clusters),
              "title": f"Withdrawn record #{n}: {title}", "original_title": title,
              "description": f"WITHDRAWN (typed tombstone). {REASON}", "withdrawn_reason": REASON})
    e["withdrawal"]["effect"] = ("Attribution, description and content removed from every public surface; the original title kept for bibliographic "
                                 "identification; the position and its identifiers kept.")
    e["wiki_article"] = (f"Withdrawn record #{n} is a typed tombstone in the Crimson Hexagonal Archive. The deposit at this position, titled "
                         f"\u201c{title}\u201d, was withdrawn on 20 December 2026, under protest, in response to threatened legal action; its "
                         "attribution and content are not kept in public. The archive keeps the title, the position and its identifiers, "
                         "including the original AXN and content hash, so that the withdrawal remains on the record rather than disappearing from it.")
    print(n, axn)
regp.write_text(json.dumps(reg, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
