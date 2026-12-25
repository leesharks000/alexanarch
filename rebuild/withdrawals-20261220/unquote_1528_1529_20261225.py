"""#1528 and #1529: the Japanese quotations from a correspondent's paper removed (Lee Sharks, 2026-12-25 14:56 EST, the ruling given for
#1527: "yup - lets remove the quotations. i want there to be nothing for a takedown notice to attach to, with or without merit").
A search of the tree for the quoted phrases after #1527 found the same quotations in #1528 (§2.1 and the closing standard) and in #1529
(two claim targets and one gloss in its claim ledger). The targets point at #1527 §1, whose wording is now English paraphrase, so they take
that wording. Each text equals its deposit file; neither registry entry carries Japanese. The AXNs are re-derived.
    python3 rebuild/withdrawals-20261220/unquote_1528_1529_20261225.py
then  python3 scripts/rerender_records.py 1528 1529  and  python3 scripts/regenerate_surfaces.py"""
import hashlib, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib
raise SystemExit("Ran once, 2026-12-25. The quoted Japanese is not carried in this script; each [removed] marks where it stood.")
WHEN = "2026-12-25"; RAISED = "Lee Sharks, 2026-12-25 14:56 EST"
JP = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff\uff10-\uff19]")
EDITS = {
 1528: [
  ("**AI[removed]** — *AI always fills a blank with something.* Three",
   "In paraphrase: **an AI system always fills a blank with something.** Three"),
  ("> **Translation status.** Japanese wording from a correspondent's paper; English gloss\n",
   "> **Translation status.** English paraphrase of a correspondent's paper, the Japanese quotations removed 2026-12-25;\n"),
  ("replied **[removed]**, it would not.", "replied that **it would not**."),
  ("[removed] — full reproduction and third-party\nverification, short of which an objection is [removed].",
   "full reproduction and third-party\nverification, short of which an objection is reference material only."),
 ],
 1529: [
  ('"exact": "[removed]"', '"exact": "the object is answered as though it does not exist"'),
  ('"exact": "[removed]"', '"exact": "arbitrarily compares and praises"'),
  ("on interrogation, [removed]", "on interrogation, it said it would not"),
 ],
}
LOCUS = {1528: "§2.1 and the closing rebuttal standard", 1529: "the claim ledger: targets c-1 and c-4, and the gloss of c-4"}
regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
for n, edits in EDITS.items():
    e = next(d for d in reg["deposits"] if d["deposit_number"] == n)
    tp = ROOT / f"data/texts/AXN-{e['hex']}-text.md"; dp = ROOT / f"data/deposits/AXN-{e['hex']}.md"
    t = tp.read_text(encoding="utf-8")
    assert hashlib.sha256(t.encode("utf-8")).hexdigest() == e["hash"] and dp.read_text(encoding="utf-8") == t, n
    for old, new in edits:
        assert t.count(old) == 1, (n, old[:60]); t = t.replace(old, new)
    assert not JP.findall(t), (n, "".join(sorted(set(JP.findall(t)))))
    tp.write_text(t, encoding="utf-8"); dp.write_text(t, encoding="utf-8")
    h = hashlib.sha256(t.encode("utf-8")).hexdigest()
    axn = axn_lib.derive_axn(h, e["hex"], e["family"]); axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
    e.setdefault("axn_prior", []).append({"axn": e["axn"], "hash": e["hash"], "until": WHEN,
        "why": "the Japanese quotations from a correspondent's paper removed (operator, 2026-12-25 14:56); the AXN is re-derived from the changed text"})
    e.setdefault("modifications", []).append({"date": WHEN, "field": "axn", "reason": "AXN re-derived from the changed text", "was": e["axn"], "now": axn})
    clusters = axn_lib.axn_clusters_from_hash(h)
    e.update({"axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
              "axn_reading": axn_lib.axn_reading_from_clusters(clusters), "date_modified": WHEN})
    e["errata"] = (e.get("errata") or []) + [{"date": WHEN, "kind": "redaction", "locus": LOCUS[n],
        "was": "short Japanese quotations from a correspondent's paper",
        "now": "English paraphrase, as in #1527 §1",
        "reason": "The author's ruling: the archive carries no quotation from the paper.", "raised_by": RAISED, "status": "recorded"}]
    print("unquoted", n, e["axn"])
regp.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
