"""Three repairs (Lee Sharks, 2026-12-22 23:16 EST: "yes lets fix the first three"), found by reading a ChatGPT analysis of the dispute against the live pages:

1. #1528 said the correspondent's observation was "named with her standing consent" (the text, twice, and the substrate field): a present state, and wrong
   since 2026-10-22, when the consent was withdrawn, and since 2026-12-20, when the name was removed. #1527 had the same clause dated on 2026-10-24; #1528 did not.
   Now dated the same way, and recorded as an erratum.
2. #1527 said "the attribution stands" where, since 2026-12-20, the text names her only as a correspondent: the phrase referred to a name it no longer carries.
   Now "the observations remain the correspondent's" (the current lines only; the v9.6 note and the erratum of 2026-10-24 are records of their date and stay).
3. The revisions of 2026-12-20 and 2026-12-21 to #1094, #1527, #1528 and #1606 were in the registry (axn_prior) but on no record page. Each now carries a
   dated version notice in its errata, which the record page renders.

The texts of #1527 and #1528 change, so their AXNs are re-derived and the replaced AXN joins axn_prior; #1094 and #1606 change in their registry errata only.
    python3 rebuild/withdrawals-20261220/consent_and_revision_notes_20261222.py
then  render the four record pages, and  python3 scripts/regenerate_surfaces.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib

WHEN = "2026-12-22"
RAISED = "Lee Sharks, 2026-12-22 23:16 EST"
DATED = "named at deposit with her consent, which she withdrew on 2026-10-22"
TEXT_SUBS = {
    1528: [("Contributing observations: a correspondent (Specimen 1,, named with standing consent)",
            f"Contributing observations: a correspondent (Specimen 1, {DATED})"),
           ("published independently, named with her standing consent,.", f"published independently, {DATED}.")],
    1527: [("named at deposit with her consent, which she withdrew on 2026-10-22; the attribution stands,.",
            "named at deposit with her consent, which she withdrew on 2026-10-22; the observations remain the correspondent's."),
           ("Named at deposit with her consent, which she withdrew on 2026-10-22; the attribution stands.",
            "Named at deposit with her consent, which she withdrew on 2026-10-22; the observations remain the correspondent's.")],
}
SUBSTRATE_SUBS = {
    1528: [("Contributing observations: a correspondent (Specimen 1,, named with standing consent)",
            f"Contributing observations: a correspondent (Specimen 1, {DATED})")],
    1527: [("named at deposit with her consent, which she withdrew on 2026-10-22; the attribution stands,.",
            "named at deposit with her consent, which she withdrew on 2026-10-22; the observations remain the correspondent's.")],
}
ERRATA = {
    1528: {"date": WHEN, "kind": "metadata correction", "locus": "§10 and the substrate disclosure: \"named with her standing consent\"",
           "was": "The originating observation is said to be the correspondent's, \"named with her standing consent\", which reads as a present state.",
           "now": f"The originating observation is the correspondent's, {DATED}.",
           "reason": "A statement true at deposit, dated here so that it does not read as current. #1527 carried the same clause and was dated on 2026-10-24; this record was not.",
           "raised_by": RAISED, "status": "recorded"},
    1527: {"date": WHEN, "kind": "metadata correction", "locus": "the substrate disclosure and §9: \"the attribution stands\"",
           "was": "\"the attribution stands\"", "now": "\"the observations remain the correspondent's\"",
           "reason": "Since 2026-12-20 the text names her only as a correspondent; \"the attribution stands\" referred to a name it no longer carries. The observations are hers and the formalization is the author's, as before.",
           "raised_by": RAISED, "status": "recorded"},
}
NOTE_WHY = {"a name removed at the operator's ruling": "a name removed",
            "names removed at the operator's ruling": "names removed",
            "the correspondent's paper title and date removed at the operator's ruling": "the correspondent's paper title and date removed"}

regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
by = {d["deposit_number"]: d for d in reg["deposits"]}

# 3. version notices for the revisions of 20-21 December, from the registry's own prior forms (before any new prior form is added)
for n in (1094, 1527, 1528, 1606):
    e = by[n]
    notes = []
    for p in e.get("axn_prior") or []:
        if p.get("until") in ("2026-12-20", "2026-12-21"):
            what = next((v for k, v in NOTE_WHY.items() if p.get("why", "").startswith(k)), None)
            assert what, (n, p.get("why"))
            notes.append({"date": p["until"], "kind": "version notice", "locus": "the whole work",
                          "was": f"the text before this revision ({p['axn']}, sha256 {p['hash']})",
                          "now": f"{what} at the author's ruling; the AXN re-derived from the changed text, the prior form kept",
                          "reason": "Recorded on 2026-12-22 so that the revision shows on the record page as well as in the registry. See /removals/.",
                          "raised_by": RAISED, "status": "recorded"})
    assert notes, n
    have = {(x.get("date"), x.get("kind"), x.get("was")) for x in e.get("errata") or []}
    e["errata"] = (e.get("errata") or []) + [x for x in notes if (x["date"], x["kind"], x["was"]) not in have]
    print(n, "version notices:", len(notes))

# 1, 2. the texts and substrate fields of #1528 and #1527
for n, subs in TEXT_SUBS.items():
    e = by[n]
    tp = ROOT / f"data/texts/AXN-{e['hex']}-text.md"; dp = ROOT / f"data/deposits/AXN-{e['hex']}.md"
    t = tp.read_text(encoding="utf-8")
    assert dp.read_text(encoding="utf-8") == t, n
    for o, nw in subs:
        assert t.count(o) == 1, (n, o[:60]); t = t.replace(o, nw, 1)
    tp.write_text(t, encoding="utf-8"); dp.write_text(t, encoding="utf-8")
    s = e["substrate"]
    for o, nw in SUBSTRATE_SUBS[n]:
        assert s.count(o) == 1, (n, "substrate", o[:60]); s = s.replace(o, nw, 1)
    h = hashlib.sha256(t.encode("utf-8")).hexdigest()
    axn = axn_lib.derive_axn(h, e["hex"], e["family"])
    axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
    e["axn_prior"].append({"axn": e["axn"], "hash": e["hash"], "until": WHEN, "why": "consent clause dated / attribution wording matched to the text (operator, 2026-12-22 23:16); the AXN is re-derived from the changed text"})
    e.setdefault("modifications", []).extend([
        {"date": WHEN, "field": "substrate", "reason": ERRATA[n]["reason"], "was": e["substrate"], "now": s},
        {"date": WHEN, "field": "axn", "reason": "AXN re-derived from the corrected text", "was": e["axn"], "now": axn}])
    clusters = axn_lib.axn_clusters_from_hash(h)
    e.update({"substrate": s, "axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
              "axn_reading": axn_lib.axn_reading_from_clusters(clusters), "date_modified": WHEN})
    e["errata"] = e["errata"] + [ERRATA[n]]
    assert "standing consent," not in t.replace("*with her standing consent*", "") and "attribution stands,." not in t, n
    print(n, axn)
regp.write_text(json.dumps(reg, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
