"""Return the original titles to the two withdrawn records (#1539, #1568) and to /removals/.

The operator's ruling, 22 December 2026, 22:16 EST: "ive decided i want to return titles to the withdrawn records pages. there is
no basis on which she can come at me for that." This reverses the ruling of 21 December 06:04 (untitle_and_wording.py). Titles are
not copyrightable (37 CFR 202.1(a)). Attribution and content stay withdrawn; no name is added.

The tombstone text changes, so each AXN is re-derived from it, and the AXN being replaced joins axn_prior (the original AXN stays first).
    python3 rebuild/withdrawals-20261220/retitle_20261222.py
then  python3 scripts/regenerate_surfaces.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib

TITLES = {  # as title_tombstones.py held them: from the registry at b11e40df87, the commit before the removal
    1539: "論文197. 多層切替による中心秘匿構造",
    1568: ("係争文書の保証転用 — Rebuttal-as-Warrant (RAW-O): The Condition in Which a Displayed Source Is Presented as Warrant for a "
           "Claim Running Opposite to Its Own Evidential Function (EA-MMRS-RAW-01 v1.2)"),
}
WHEN = "2026-12-22"
REASON = ("Withdrawn on 20 December 2026, under protest. Attribution and content are not kept in public; the original title is kept "
          "for bibliographic identification, and the position and its identifiers are kept. See /removals/.")

regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
by = {d["deposit_number"]: d for d in reg["deposits"]}
for n, title in TITLES.items():
    e = by[n]
    tp = ROOT / f"data/texts/AXN-{e['hex']}-text.md"
    t = tp.read_text(encoding="utf-8")
    head, sent = f"# Withdrawn record #{n}\n", "Its title, attribution and content are not kept in public;"
    assert t.count(head) == 1 and t.count(sent) == 1 and title not in t, n
    t = t.replace(head, f"# Withdrawn record #{n}: {title}\n", 1)
    t = t.replace(sent, f"Its original title was \u201c{title}\u201d, kept for bibliographic identification and to document the withdrawal. "
                        "Its attribution and content are not kept in public;", 1)
    tp.write_text(t, encoding="utf-8")
    (ROOT / f"data/deposits/AXN-{e['hex']}.md").write_text(t, encoding="utf-8")
    h = hashlib.sha256(t.encode("utf-8")).hexdigest()
    axn = axn_lib.derive_axn(h, e["hex"], e["family"])
    axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
    e["axn_prior"].append({"axn": e["axn"], "hash": e["hash"], "until": WHEN,
                           "why": "the original title returned to the tombstone (operator, 2026-12-22 22:16); the AXN is re-derived from the changed text"})
    clusters = axn_lib.axn_clusters_from_hash(h)
    e.update({"axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
              "axn_reading": axn_lib.axn_reading_from_clusters(clusters),
              "title": f"Withdrawn record #{n}: {title}", "original_title": title,
              "description": f"WITHDRAWN (typed tombstone). {REASON}", "withdrawn_reason": REASON})
    e["withdrawal"]["effect"] = ("Attribution, description and content removed from every public surface; the original title kept for "
                                 "bibliographic identification; the position and its identifiers kept.")
    old_w = "Its title, attribution and content are not kept in public."
    assert e["wiki_article"].count(old_w) == 1, n
    e["wiki_article"] = e["wiki_article"].replace(
        "The deposit at this position was withdrawn", f"The deposit at this position, titled \u201c{title}\u201d, was withdrawn", 1).replace(
        old_w, "Its attribution and content are not kept in public; the title is kept for bibliographic identification.", 1)
    print(n, axn)
regp.write_text(json.dumps(reg, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")

rp = ROOT / "removals/index.html"
r = rp.read_text(encoding="utf-8")
old = "Kept as tombstones with their identifiers (the original AXN shown); title, attribution and content are not kept in public."
assert r.count(old) == 1
r = r.replace(old, "Kept as tombstones with their identifiers (the original AXN shown) and their original titles, for bibliographic "
                   "identification; attribution and content are not kept in public.")
for n, title in TITLES.items():
    li = f'<li><a href="/s/records/{n}/">#{n}</a> — '
    assert r.count(li) == 1, n
    r = r.replace(li, f'<li><a href="/s/records/{n}/">#{n}</a> — {title} — ', 1)
rp.write_text(r, encoding="utf-8")
print("removals: ok")
