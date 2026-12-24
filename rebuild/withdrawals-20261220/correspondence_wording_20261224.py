"""Wording repair, #1093, #1409, #1527, #1529 (Lee Sharks, 2026-12-24 11:13 EST: "yes, metadata and texts").

What is broken, and the evidence. The removal notes of 22 and 24 October described what was removed in the vocabulary of the
withdrawal notice's privacy clause (§3 of the approval instrument), quoted that clause as the reason, and called the removed
material "the residue of the private review correspondence" (#1409), "her correspondence" (#1527, #1529), "a characterization of her
writing drawn from that correspondence" (#1093). What was removed was the archive's own editorial attribution: notes on what was
reviewed, returned or confirmed, an announced companion essay, a division-of-authority statement, the author's characterization of a
writing. The operator's words on the October records are only "probably a version in place for both" and "lets just remove it"; the
§3 framing was the drafter's. Read on the record, it says private correspondence was published and then removed. No correspondence
from the reviews was published (#1409 has said so of its review since July: "its correspondence remains private and enters no
publication"; the operator, 2026-12-24). Each removed thing is now named by what it was; the clause is no longer quoted as a reason.

Searched before changing: every registry field and every seated text of the four records carrying "correspondence" near a removal
(the designation "a correspondent", the Sophia case's correspondence and the CERN correspondence are out of scope and untouched).
The v1.2 HTML and PDF editions of #1409 (data/attachments/AXN-0592/) are hashed artefacts of 2026-10-22 and keep their wording.

Texts change, so the four AXNs are re-derived and the replaced AXN joins axn_prior; each record gets an erratum the page renders.
    python3 rebuild/withdrawals-20261220/correspondence_wording_20261224.py
then  python3 scripts/rerender_records.py 1093 1409 1527 1529  and  python3 scripts/regenerate_surfaces.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib

WHEN = "2026-12-24"
RAISED = "Lee Sharks, 2026-12-24 11:13 EST"
NOTPUB = "no correspondence from the review was published"
REASON = ("The note described the archive's own editorial attribution in the vocabulary of private correspondence, and quoted a privacy "
          "clause as its reason, which read as though correspondence had been published and then removed. " + NOTPUB[0].upper() + NOTPUB[1:] +
          "; what was removed is named here by what it was.")

TEXT = {
 1409: [
  ("the v1.2 reissue of the same day removes the residue of the private review correspondence (the announcement of a companion essay that was to record it, the division-of-authority statement entered at her request, and the logged content of reviewer corrections).",
   f"the v1.2 reissue of the same day removes the archive's own notes on the private review (the announcement of a companion essay, the division-of-authority statement entered at her request, and the log of reviewer corrections); {NOTPUB}."),
  ("The correspondent materials of v1.0 (Figures 1–2 and the passages describing her work) and the review-correspondence residue of v1.1 are withdrawn at her request;",
   "Figures 1–2 and the passages describing her work (v1.0), and the archive's notes on the private review (v1.1), are withdrawn at her request;"),
  ("The same day, the residue of the private review is removed from this colophon. The correspondent's notice invokes §3 of the approval instrument: her correspondence remains private and enters no publication, deposit or public record. Removed: the announcement of a companion provenance essay, “The Hand and the Act,” which was to record the dated correspondence and is withdrawn and will not be issued;",
   f"The same day, the archive's own notes on the private review are removed from this colophon; {NOTPUB}. Removed: the announcement of a companion provenance essay, “The Hand and the Act,” which is withdrawn and will not be issued;"),
 ],
 1527: [
  ("**Her correspondence enters no public record.** Her notice of 2026-10-22 invokes §3 of the signed approval instrument: *\"Your correspondence remains private and enters no publication, deposit, or public record.\"* The reviews of v2.0 through v6.0 came by correspondence, so the change log and the correction notes no longer report what was reviewed, returned or confirmed. Each correction stays, as the author's change. One passage of §1 on the record's provenance, whose source could not be fixed as a correspondent's paper or the correspondence, is removed.",
   "**The review history is removed.** The reviews of v2.0 through v6.0 were private, and no correspondence from them was published. The change log and the correction notes no longer attribute what was reviewed, returned or confirmed; each correction stays, as the author's change. One passage of §1 on the record's provenance, whose source could not be fixed, is removed."),
 ],
 1529: [
  ("now name the author's revision, since her correspondence enters no public record (her notice of 2026-10-22, invoking §3 of the approval instrument).",
   "now name the author's revision; the review was private, and no correspondence from it was published."),
 ],
 1093: [
  ("[Withdrawn in v1.1: the comparison with a second correspondent's writing and the ruling drawn from it, at that correspondent's request; see the correction record.]",
   "[Withdrawn in v1.1: the author's comparison with a second correspondent's writing and the ruling drawn from it, at that correspondent's request; see the correction record.]"),
  ("A second correspondent, named in v1.0, withdrew consent on 2026-10-22 and asked that her private correspondence enter no publication, deposit or public record. Removed from the Ear paragraph and the glyph transitions: the characterization of her writing drawn from that correspondence and the ruling drawn from the comparison.",
   "A second correspondent, named in v1.0, withdrew consent on 2026-10-22. Removed from the Ear paragraph and the glyph transitions: the author's characterization of her writing and the ruling drawn from the comparison."),
 ],
}
OCT = ("the review history removed, as with #1409 on 2026-10-22 (her notice invokes §3 of the approval instrument: \"Your correspondence remains private and enters no publication, deposit, or public record\");",
       f"the review history removed, as with #1409 on 2026-10-22 (the change log's notes on what was reviewed, returned or confirmed; {NOTPUB});")
META = {  # (path, old, new)
 1409: [(("wiki_article",), "reissues it without the correspondent material whose consent was withdrawn",
         "reissues it without her name, her research descriptions and the manuscript images"),
        (("reissue_history", 1, "reason"),
         "The correspondent's notice of 2026-10-22 invokes §3 of the signed approval instrument: her correspondence remains private and enters no publication, deposit or public record. v1.1 still carried residue of the private review correspondence.",
         f"v1.1 still carried the archive's own notes on the private review (the announcement of a companion essay, the division-of-authority statement, the log of reviewer corrections); {NOTPUB}.")],
 1527: [(("reissue_history", 0, "reason"),) + OCT, (("modifications", 0, "reason"),) + OCT],
 1529: [(("reissue_history", 0, "reason"),) + OCT, (("modifications", 0, "reason"),) + OCT],
 1093: [(("reissue", "reason"),
         "A correspondent named in v1.0 withdrew consent on 2026-10-22 and invoked the privacy of her correspondence (signed approval instrument, §3): it enters no publication, deposit or public record. v1.0 carried a characterization of her writing drawn from that correspondence.",
         "A correspondent named in v1.0 withdrew consent on 2026-10-22. v1.0 carried the author's characterization of her writing and a ruling drawn from the comparison; both are removed."),
        (("description",), TEXT[1093][0][0], TEXT[1093][0][1])],
}
ERRATA = {
 1409: ("the abstract's edition note, the banner of record and the v1.2 correction note in §P: \"the residue of the private review correspondence\", with §3 of the approval instrument quoted as the reason",
        f"\"the archive's own notes on the private review\", each removed thing named; {NOTPUB}"),
 1527: ("§0.13: a note opening \"Her correspondence enters no public record\" and quoting §3 of the approval instrument",
        "\"The review history is removed. The reviews of v2.0 through v6.0 were private, and no correspondence from them was published.\""),
 1529: ("§0.6: \"since her correspondence enters no public record\", citing §3 of the approval instrument",
        "\"the review was private, and no correspondence from it was published\""),
 1093: ("the correction record: \"asked that her private correspondence enter no publication…\"; \"the characterization of her writing drawn from that correspondence\"",
        "\"the author's characterization of her writing and the ruling drawn from the comparison\""),
}

# #1409's deposit file is its pre-seating form (description, then the v1.2 HTML), not a copy of the text; it carries the wording too
DEP_1409 = [("and the residue of the private review correspondence (v1.2)", f"and the archive's own notes on the private review (v1.2; {NOTPUB})"),
            TEXT[1409][1], TEXT[1409][2],
            ("Her notice invokes §3 of the signed approval instrument: her correspondence remains private and enters no publication, deposit or public record. Removed from §P",
             f"The archive's own notes on the private review are removed; {NOTPUB}. Removed from §P")]

def get(e, path):
    o = e
    for k in path[:-1]: o = o[k]
    return o, path[-1]

regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
by = {d["deposit_number"]: d for d in reg["deposits"]}
for n in (1409, 1527, 1529, 1093):
    e = by[n]
    tp = ROOT / f"data/texts/AXN-{e['hex']}-text.md"; dp = ROOT / f"data/deposits/AXN-{e['hex']}.md"
    t = tp.read_text(encoding="utf-8"); dt = dp.read_text(encoding="utf-8")
    assert dt == t or n == 1409, n
    assert hashlib.sha256(t.encode("utf-8")).hexdigest() == e["hash"], (n, "hash")
    for o, nw in TEXT[n]:
        assert t.count(o) == 1, (n, o[:70]); t = t.replace(o, nw, 1)
    if n == 1409:
        for a, b in DEP_1409:
            assert dt.count(a) == 1, ("dep", a[:60]); dt = dt.replace(a, b, 1)
        for bad in ("residue of the private review", "invokes §3", "review-correspondence residue"): assert bad not in dt, ("dep", bad)
    else:
        dt = t
    tp.write_text(t, encoding="utf-8"); dp.write_text(dt, encoding="utf-8")
    mods = []
    for path, o, nw in META[n]:
        box, k = get(e, path); s = box[k]
        assert s.count(o) == 1, (n, path, o[:70]); box[k] = s.replace(o, nw, 1)
        mods.append({"date": WHEN, "field": ".".join(map(str, path)), "reason": REASON, "was": s, "now": box[k]})
    h = hashlib.sha256(t.encode("utf-8")).hexdigest()
    axn = axn_lib.derive_axn(h, e["hex"], e["family"]); axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
    e.setdefault("axn_prior", []).append({"axn": e["axn"], "hash": e["hash"], "until": WHEN,
        "why": "removal notes reworded: editorial attribution named as such, not as correspondence (operator, 2026-12-24 11:13); the AXN is re-derived from the changed text"})
    mods.append({"date": WHEN, "field": "axn", "reason": "AXN re-derived from the corrected text", "was": e["axn"], "now": axn})
    e.setdefault("modifications", []).extend(mods)
    clusters = axn_lib.axn_clusters_from_hash(h)
    e.update({"axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
              "axn_reading": axn_lib.axn_reading_from_clusters(clusters), "date_modified": WHEN})
    was, now = ERRATA[n]
    e["errata"] = (e.get("errata") or []) + [{"date": WHEN, "kind": "wording correction", "locus": was.split(":")[0], "was": was, "now": now,
                                               "reason": REASON, "raised_by": RAISED, "status": "recorded"}]
    for bad in ("residue of the private review", "invokes §3", "privacy of her correspondence", "drawn from that correspondence", "Her correspondence enters"):
        assert bad not in t, (n, bad)
    print(n, axn)
pp = ROOT / "data/attachments/AXN-0592/PROVENANCE.md"; p = pp.read_text(encoding="utf-8")
o = "The correspondent's notice also invokes §3 of the signed approval instrument: her correspondence remains private and enters no publication, deposit or public record. v1.1 still carried residue of the private review correspondence, and v1.2 removes it."
assert p.count(o) == 1
p = p.replace(o, f"v1.1 still carried the archive's own notes on the private review, and v1.2 removes them; {NOTPUB}.")
o2 = "which was to record the dated correspondence (withdrawn; it will not be issued)"; assert p.count(o2) == 1; p = p.replace(o2, "(withdrawn; it will not be issued)")
p += ("\n\n## 2026-12-24 — wording of the removal notes\n\nThe notes above, the record's text and its registry entry described the archive's own notes on the private review as the "
      f"residue of review correspondence and quoted §3 of the approval instrument as the reason. They are reworded to name what was removed; {NOTPUB}. "
      "The v1.2 HTML and PDF editions keep their 2026-10-22 wording and hashes. Operator, 2026-12-24.\n")
pp.write_text(p, encoding="utf-8")
regp.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# Same day, after the first render: the errata "was" fields quoted the old wording back onto the pages; rewritten to describe it instead
# (locus and was set directly in the registry: see the four 2026-12-24 "wording correction" errata).
