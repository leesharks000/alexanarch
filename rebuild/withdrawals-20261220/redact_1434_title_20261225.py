"""#1434: the Japanese title of the correspondent's handwritten paper 198 redacted (Lee Sharks, 2026-12-25 01:02 EST: "yes, redact").
What is broken, and the evidence. The October scrub replaced her name with "a correspondent" but left the title of her paper in two
places of #1434's text (the change-log line for 4fdab25 and the hero-plate credit). The standing rule is that her name and her works
do not enter public surfaces. Searched: the text and deposit file (identical), the registry entry (clean), and the tree; two rows of
the negative-of-the-negative traversal (orcid candidates-D and -R) carry the same credit line and are redacted here too.
The text changes, so the AXN is re-derived and the replaced AXN joins axn_prior; the record gets an erratum the page renders.
    python3 rebuild/withdrawals-20261220/redact_1434_title_20261225.py
then  python3 scripts/rerender_records.py 1434  and  python3 scripts/regenerate_surfaces.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib
WHEN = "2026-12-25"; RAISED = "Lee Sharks, 2026-12-25 01:02 EST"; N = 1434
TITLE = None  # the title is not carried here; sha256 f24c1378e70465eee404ac0fed1eb07eb2d4dfdffd3fa00ae8ec899c95b3731f. Ran once, 2026-12-25.
MARK = "[title redacted 2026-12-25]"
REASON = "The title of one of the correspondent's works remained after her name was replaced; her works' titles do not enter public surfaces."
regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
e = next(d for d in reg["deposits"] if d["deposit_number"] == N)
tp = ROOT / f"data/texts/AXN-{e['hex']}-text.md"; dp = ROOT / f"data/deposits/AXN-{e['hex']}.md"
t = tp.read_text(encoding="utf-8")
assert hashlib.sha256(t.encode("utf-8")).hexdigest() == e["hash"] and dp.read_text(encoding="utf-8") == t
assert TITLE is not None, "ran once; not re-runnable"
assert t.count(TITLE) == 2 and TITLE not in json.dumps(e, ensure_ascii=False)
t = t.replace(TITLE, MARK)
tp.write_text(t, encoding="utf-8"); dp.write_text(t, encoding="utf-8")
for rel in ("datasets/negative-of-the-negative/v2/traversal/orcid/candidates-D.jsonl", "datasets/negative-of-the-negative/v2/traversal/orcid/candidates-R.jsonl"):
    p = ROOT / rel; s = p.read_text(encoding="utf-8"); assert s.count(TITLE) == 1, rel; p.write_text(s.replace(TITLE, MARK), encoding="utf-8")
h = hashlib.sha256(t.encode("utf-8")).hexdigest()
axn = axn_lib.derive_axn(h, e["hex"], e["family"]); axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
e.setdefault("axn_prior", []).append({"axn": e["axn"], "hash": e["hash"], "until": WHEN,
    "why": "the title of a work of the correspondent's redacted (operator, 2026-12-25 01:02); the AXN is re-derived from the changed text"})
e.setdefault("modifications", []).append({"date": WHEN, "field": "axn", "reason": "AXN re-derived from the redacted text", "was": e["axn"], "now": axn})
clusters = axn_lib.axn_clusters_from_hash(h)
e.update({"axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
          "axn_reading": axn_lib.axn_reading_from_clusters(clusters), "date_modified": WHEN})
e["errata"] = (e.get("errata") or []) + [{"date": WHEN, "kind": "redaction", "locus": "the change-log line for 4fdab25 and the hero-plate credit",
    "was": "the Japanese title of the correspondent's handwritten paper", "now": MARK, "reason": REASON, "raised_by": RAISED, "status": "recorded"}]
regp.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("redacted #1434", e["axn"])
