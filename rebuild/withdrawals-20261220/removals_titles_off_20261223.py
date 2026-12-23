"""/removals/ lists the two withdrawn records without their titles; the titles stay on the tombstones (record pages, wiki, registry). Lee Sharks, 2026-12-23."""
import pathlib
rp = pathlib.Path(__file__).resolve().parents[2] / "removals/index.html"
r = rp.read_text(encoding="utf-8")
old = ("Kept as tombstones with their identifiers (the original AXN shown) and their original titles, for bibliographic "
       "identification; attribution and content are not kept in public.")
assert r.count(old) == 1
r = r.replace(old, "Kept as tombstones with their identifiers (the original AXN shown); each tombstone carries the original title, "
                   "for bibliographic identification. Attribution and content are not kept in public.")
for n, title in {1539: "論文197. 多層切替による中心秘匿構造",
                 1568: "係争文書の保証転用 — Rebuttal-as-Warrant (RAW-O): The Condition in Which a Displayed Source Is Presented as Warrant for a Claim Running Opposite to Its Own Evidential Function (EA-MMRS-RAW-01 v1.2)"}.items():
    li = f'<li><a href="/s/records/{n}/">#{n}</a> — {title} — '
    assert r.count(li) == 1, n
    r = r.replace(li, f'<li><a href="/s/records/{n}/">#{n}</a> — ', 1)
assert "多層切替" not in r and "Rebuttal-as-Warrant" not in r
rp.write_text(r, encoding="utf-8")
print("removals: titles off")
