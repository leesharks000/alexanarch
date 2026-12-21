"""Cut each withdrawn record down to the banner's wording: no description of legal action, no list of what is not conceded.

The operator's ruling, 21 December 2026, 08:24 EST: "on the withdrawn records pages, that this first notice is enough, and each withdrawal
page doesnt need to redescribe legal action or give more detail than this: Withdrawn record — not the work / This deposit was withdrawn on
20 December 2026, under protest. Its title, attribution and content are not kept in public; the position and its identifiers are kept,
because removing them would hide the withdrawal. Not to be cited as the work. / The notice of removal". The account of the removal stays
on /removals/ alone.

The tombstone text changes, so each AXN is re-derived and the AXN being replaced joins axn_prior (the original AXN stays first).
    python3 rebuild/withdrawals-20261220/banner_only.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib

WHEN = "2026-12-21"
BANNER = ("This deposit was withdrawn on 20 December 2026, under protest. Its title, attribution and content are not kept in public; the position "
          "and its identifiers are kept, because removing them would hide the withdrawal. Not to be cited as the work.")
REASON = ("Withdrawn on 20 December 2026, under protest. Title, attribution and content are not kept in public; the position and its "
          "identifiers are kept. See /removals/.")

regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
by = {d["deposit_number"]: d for d in reg["deposits"]}
for n in (1539, 1568):
    e = by[n]
    t = (f"# Withdrawn record #{n}\n\n**WITHDRAWN — under protest. Typed tombstone.**\n\n{BANNER}\n\n"
         "[The notice of removal](/removals/)\n")
    tp = ROOT / f"data/texts/AXN-{e['hex']}-text.md"
    tp.write_text(t, encoding="utf-8")
    (ROOT / f"data/deposits/AXN-{e['hex']}.md").write_text(t, encoding="utf-8")
    h = hashlib.sha256(t.encode("utf-8")).hexdigest()
    axn = axn_lib.derive_axn(h, e["hex"], e["family"])
    axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
    e["axn_prior"].append({"axn": e["axn"], "hash": e["hash"], "until": WHEN,
                           "why": "the tombstone cut down to the banner's wording at the operator's ruling; the AXN is re-derived from the changed text"})
    clusters = axn_lib.axn_clusters_from_hash(h)
    e.update({"axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
              "axn_reading": axn_lib.axn_reading_from_clusters(clusters),
              "description": f"WITHDRAWN (typed tombstone). {REASON}", "withdrawn_reason": REASON})
    e["wiki_article"] = (f"Withdrawn record #{n} is a typed tombstone in the Crimson Hexagonal Archive. The deposit at this position was withdrawn "
                         "on 20 December 2026, under protest. Its title, attribution and content are not kept in public. The position and its "
                         "identifiers are kept, because removing them would hide the withdrawal, and the record is not to be cited as the work. "
                         "The notice of removal is at /removals/.")
    print(n, axn)
regp.write_text(json.dumps(reg, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")

ap = ROOT / "data/captures/axn.json"
a = json.loads(ap.read_text(encoding="utf-8"))
for p in a["withdrawn"]["positions"].values():
    p["withdrawn_reason"] = ("Withdrawn on 20 December 2026, under protest. Query, transcript, analysis and measures are not kept in public; the "
                             "position and its identifiers are kept. See /removals/.")
ap.write_text(json.dumps(a, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("capture positions:", len(a["withdrawn"]["positions"]))
