"""Take the titles off the two tombstones (#1539, #1568), and bring the withdrawal wording into line with the notice of 21 December 2026 (JST).

The operator's rulings, 21 December 2026, 06:04-06:05 EST:
  "i think we better remove titles from the tombstones, for the moment at least I don't want anyone to be able to say i was trying to identify her"
  "now that i have disclosed the legal threat and characterized the dispute, there should be nothing that says the records intend to identify her"
  and, on reading /removals/ against the notice: "make sure we have in no way misrepresented her position there. for example 'legal threat' -
  is that unquestionably accurate?"

Read against the notice:
  - The notice says that if the requested actions are not confirmed by the deadline, its sender "will consider" consulting counsel, takedown
    notices, formal complaints, and "pursuing legal measures including a claim for damages". "Threatened legal action" characterizes that;
    "a notice that raised the prospect of legal action" states it.
  - For the four works of the operator's (#1094, #1409, #1527, #1528), the notice disputes their "continued association" and asks for their
    deletion from his ORCID record. "Asserted authority to have removed four works of mine" went further than the notice's words.
  - The notice also asks, generally, for removal of "the disputed identifying names and identifiers" from every site under his control. So
    "The complainant did not demand all of these revisions" is open to dispute, and is dropped.

The tombstone text changes, so each AXN is re-derived from it and the AXN being replaced joins axn_prior (the original AXN stays first).
    python3 rebuild/withdrawals-20261220/untitle_and_wording.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib

WHEN = "2026-12-21"
OLD = "in response to threatened legal action"
NEW = "in response to a notice that raised the prospect of legal action"
REASON = (f"Withdrawn under protest, {NEW}, without admission of liability and with all rights reserved. Title, attribution and content "
          "are not kept in public; the position and its identifiers are kept. See /removals/.")

# 1. The two deposit tombstones.
regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
by = {d["deposit_number"]: d for d in reg["deposits"]}
for n in (1539, 1568):
    e = by[n]
    title = e.pop("original_title")
    tp = ROOT / f"data/texts/AXN-{e['hex']}-text.md"
    t = tp.read_text(encoding="utf-8")
    old_head = f"# Withdrawn record #{n}: {title}\n"
    old_sent = (f"{OLD}. Its original title was \u201c{title}\u201d. The title is kept for bibliographic identification and to document the "
                "withdrawal; attribution and content are not kept in public, and the work is no longer served by the archive.")
    assert t.count(old_head) == 1 and t.count(old_sent) == 1, n
    t = t.replace(old_head, f"# Withdrawn record #{n}\n", 1)
    t = t.replace(old_sent, f"{NEW}. Its title, attribution and content are not kept in public, and the work is no longer served by the archive.", 1)
    assert title not in t and OLD not in t, n
    tp.write_text(t, encoding="utf-8")
    (ROOT / f"data/deposits/AXN-{e['hex']}.md").write_text(t, encoding="utf-8")
    h = hashlib.sha256(t.encode("utf-8")).hexdigest()
    axn = axn_lib.derive_axn(h, e["hex"], e["family"])
    axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
    e["axn_prior"].append({"axn": e["axn"], "hash": e["hash"], "until": WHEN,
                           "why": "the title taken off the tombstone, and the withdrawal wording matched to the notice; the AXN is re-derived from the changed text"})
    clusters = axn_lib.axn_clusters_from_hash(h)
    e.update({"axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
              "axn_reading": axn_lib.axn_reading_from_clusters(clusters),
              "title": f"Withdrawn record #{n}",
              "description": f"WITHDRAWN (typed tombstone). {REASON}", "withdrawn_reason": REASON})
    e["withdrawal"]["effect"] = "Title, attribution, description and content removed from every public surface; the position and its identifiers kept."
    e["wiki_article"] = (f"Withdrawn record #{n} is a typed tombstone in the Crimson Hexagonal Archive. The deposit at this position was withdrawn "
                         f"on 20 December 2026, under protest, {NEW}; its title, attribution and content are not kept in public. The archive keeps "
                         "the position and its identifiers, including the original AXN and content hash, so that the withdrawal remains on the "
                         "record rather than disappearing from it.")
    print(n, axn)
s = json.dumps(reg, separators=(",", ":"), ensure_ascii=False)
assert OLD not in s and "bibliographic identification" not in s
regp.write_text(s, encoding="utf-8")

# 2. The withdrawn capture positions.
ap = ROOT / "data/captures/axn.json"
a = json.loads(ap.read_text(encoding="utf-8"))
k = 0
for p in a["withdrawn"]["positions"].values():
    if OLD in p.get("withdrawn_reason", ""):
        p["withdrawn_reason"] = p["withdrawn_reason"].replace(OLD, NEW); k += 1
print("capture positions reworded:", k)
ap.write_text(json.dumps(a, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# 3. /removals/.
rp = ROOT / "removals/index.html"
r = rp.read_text(encoding="utf-8")
subs = [
    ("These materials were removed under protest, in response to threatened legal action.",
     "These materials were removed under protest, in response to a notice that raised the prospect of legal action."),
    ("The removals went beyond contributed materials. Under the same threat of legal action, the complainant asserted authority to have removed "
     "four works of mine that do no more than attribute her work: #1094, #1409, #1527 and #1528. I do not concede that authority, and I did not "
     "remove those works.",
     "The removals went beyond contributed materials. The notice disputed the continued association of four works of mine with the complainant, "
     "#1094, #1409, #1527 and #1528, and asked that they be deleted from my ORCID record. These works do no more than attribute her work. I do "
     "not concede that the complainant has authority over them, and I did not remove them."),
    (" The complainant did not demand all of these revisions. I carried the scrub through to every mention so that the contact would end.",
     " I carried the scrub through to every mention so that the contact would end."  # 2026-12-21 07:33: "scrub was a better word"),
    ("its record keeps the earlier AXN and content hash as prior forms, so the version before the revision can still be identified.",
     "its record keeps the earlier AXN and content hash as prior forms."),
    ("Kept as tombstones with their identifiers (the original AXN shown); attribution and content are not kept in public.",
     "Kept as tombstones with their identifiers (the original AXN shown); title, attribution and content are not kept in public."),
    ("Works of mine named in the assertion", "Works of mine named in the notice"),
    ("The four works named in the assertion are listed below.", "The four works named in the notice are listed below."),
    ("at the complainant\u2019s earlier withdrawal of consent", "after the complainant\u2019s withdrawal of consent on that date"),
    ("Other works of mine were revised as well, without being named in the assertion.", "Other works of mine were revised as well, without being named in the notice."),
]
for o, nw in subs:
    c = r.count(o)
    assert c >= 1, o[:60]
    r = r.replace(o, nw)
for gone in ("threat", "assertion", "identified", "did not demand"):
    assert gone not in r, gone
rp.write_text(r, encoding="utf-8")
print("removals: ok")
