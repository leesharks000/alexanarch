"""#1443 §5.5 settled as withdrawn (Lee Sharks, 2026-12-25 00:17 EST: "yes, lets settle that").
What is broken, and the evidence. The text of record (v3.7, 9 August) holds §5.5 "withheld pending the collaborator's review" and
says six times that the section, its plates and the proposed dual byline "restore in a v4 on her word". The collaboration ended in
October 2026; nothing is pending and nothing returns, so the record states a status that is no longer true. Worse, the deposit
file data/deposits/AXN-05CC.md was still the v3.6 deposit edition, with §5.5 in full: the collaborator's published paper described
and quoted per scholarly convention, the epigraph taken from it, the reference row for it. The text of record withheld all of that in v3.7; the deposit
file was never brought to it.
Searched before changing: every seated string of the record and its registry entry for §5.5, "withheld", "29 April", "letter",
"her review", "her word", "v4"; the supplementary memo (files/AXN-05CC/, clean); the illustration files (public-domain artefacts).
Historical entries (version_history, record_modifications) record what v3.7 did and are left as history.
The deposit file now carries the settled text of record. The text changes, so the AXN is re-derived and the replaced AXN joins
axn_prior; the record gets an erratum the page renders.
    python3 rebuild/withdrawals-20261220/settle_1443_s55_20261225.py
then  python3 scripts/rerender_records.py 1443  and  python3 scripts/regenerate_surfaces.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib
WHEN = "2026-12-25"; RAISED = "Lee Sharks, 2026-12-25 00:17 EST"; N = 1443
REASON = ("§5.5 was recorded as withheld pending the collaborator's review and restorable in a v4. The collaboration ended in October 2026; "
          "the section, its plates and the proposed dual byline are withdrawn and do not return. The deposit file, which still held the v3.6 "
          "deposit edition with §5.5 in full, now carries the text of record.")
STUB = ("## §5.5 · The amanuensis and the classifier *(withdrawn)*\n\n**Section withdrawn.** The section drew on an external collaborator's work "
        "and was withheld in v3.7 pending her review. The collaboration ended in October 2026; the section, its plates and the proposed dual byline "
        "are withdrawn and do not return. The survey's argument does not depend on it: the field survey is the paper.\n\n")
SUB_OLD = ("all consent-contingent material (facsimile plates, proposed dual byline) is withdrawn from this edition per the paper's own Convention "
           "and withheld material note, restorable in a v4 on the collaborator's explicit decision.")
SUB_NEW = "the facsimile plates and the proposed dual byline are withdrawn with §5.5 and do not return (Convention and withdrawn material)."
REL = [("(Differential Register Prioritization, #1406 — the single-verdict hazard §2.3 and §5.5 develop)",
        "(Differential Register Prioritization, #1406 — the single-verdict hazard §2.3 develops)"),
       ("(Socrates as Orthonym, #123 — the limit case of the amanuensis lineage, §5.5)", "(Socrates as Orthonym, #123 — the limit case of the amanuensis lineage)")]
TEXT = [(SUB_OLD, SUB_NEW)] + REL + [
 ("and, in v3.7, §5.5 withheld in full pending the collaborator's review of the material that features her;",
  "and, in v3.7, §5.5 withheld in full (withdrawn 2026-12-25; it does not return);"),
 ("so the letter plates awaited the author’s scans. v3.5–v3.6: the letter plates were staged from the author’s scan and then **withdrawn for deposit** — facsimile reproduction of a complete unpublished work and the proposed dual byline exceed standard scholarly convention and are held for the author’s explicit decision; a v4 restores both if given.",
  "so further plates awaited scans. v3.5–v3.6: the plates staged for §5.5 were **withdrawn for deposit**, with the proposed dual byline; both are withdrawn with §5.5 and do not return."),
 ("(the author declares her own — instantiated at §5.5)", "(the author declares her own)"),
 (" The origination/composition distinction has a first witness, whose letter names the evidentiary gap from inside (§5.5).", ""),
 ("(§5.5, Part X)", "(Part X)"),
 ("(§5.5 — the hand proves the page;", "(the hand proves the page;"),
 (" And the living author of the enabling condition also has a name, a hand on the record, and a standing question — *who could put this into words for me?* — which this paper exists to answer (§5.5).", ""),
 ("; and the external collaborator's paper of 29 April 2026 — **withheld in v3.7** with the whole of §5.5, pending her review.", "."),
 ("the aura-zero verification, the letter as held document)", "the aura-zero verification, and one item withdrawn with §5.5)"),
 ("The letter plates are withdrawn with §5.5 (see Convention and withheld material)", "The §5.5 plates are withdrawn with that section (see Convention and withdrawn material)"),
 ("External collaborator's paper of 29 April 2026 — **section withheld in v3.7 pending her review** (§5.5); citation and facsimile both restore in v4 on her decision. · ", ""),
]
regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
e = next(d for d in reg["deposits"] if d["deposit_number"] == N)
tp = ROOT / f"data/texts/AXN-{e['hex']}-text.md"; dp = ROOT / f"data/deposits/AXN-{e['hex']}.md"
t = tp.read_text(encoding="utf-8")
assert hashlib.sha256(t.encode("utf-8")).hexdigest() == e["hash"], "hash"
for o, nw in TEXT:
    assert t.count(o) == 1, o[:80]; t = t.replace(o, nw, 1)
i = t.index("## §5.5 · The letter of 29 April"); j = t.index("# PART VI · THE PROVENANCE QUESTION", i)
t = t[:i] + STUB + t[j:]
k = t.index("**Convention and withheld material (§5.5).**"); m = t.index("\n", k)
t = t[:k] + ("**Convention and withdrawn material (§5.5).** Three things are withdrawn from this edition: §5.5 in full, facsimile reproduction "
             "of the collaborator's work, and the proposed dual byline. They were withheld in v3.7 pending her review. The collaboration ended in "
             "October 2026, and none of the three returns.") + t[m:]
for bad in ("29 April", "her review.", "her word", "in a v4", "restore in v4", "letter plates", "letter of", "Convention and withheld", "put this into words", "pending the collaborator"):
    assert bad not in t.replace("pending her review. The collaboration", "").replace("pending her review. The collaboration", ""), bad
tp.write_text(t, encoding="utf-8"); dp.write_text(t, encoding="utf-8")
mods = []
for path, o, nw in (("substrate", SUB_OLD, SUB_NEW),
                    ("wiki_article", "an in-text convention note governing withheld consent-contingent material.", "an in-text note recording the material withdrawn with §5.5."),
                    ("related_identifiers_raw",) + REL[0], ("related_identifiers_raw",) + REL[1]):
    s = e[path]; assert s.count(o) == 1, (path, o[:60]); e[path] = s.replace(o, nw, 1)
    mods.append({"date": WHEN, "field": path, "reason": REASON, "was": s, "now": e[path]})
h = hashlib.sha256(t.encode("utf-8")).hexdigest()
axn = axn_lib.derive_axn(h, e["hex"], e["family"]); axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
e.setdefault("axn_prior", []).append({"axn": e["axn"], "hash": e["hash"], "until": WHEN,
    "why": "§5.5 settled as withdrawn, the deposit file brought to the text of record (operator, 2026-12-25 00:17); the AXN is re-derived from the changed text"})
mods.append({"date": WHEN, "field": "axn", "reason": "AXN re-derived from the settled text", "was": e["axn"], "now": axn})
e.setdefault("modifications", []).extend(mods)
clusters = axn_lib.axn_clusters_from_hash(h)
e.update({"axn": axn, "axn_canonical": h, "hash": h, "emoji": axn.split(".", 2)[2], "clusters": clusters,
          "axn_reading": axn_lib.axn_reading_from_clusters(clusters), "date_modified": WHEN})
e["errata"] = (e.get("errata") or []) + [{"date": WHEN, "kind": "status correction", "locus": "§5.5, the Convention note, the frontmatter, the deposit file",
    "was": "§5.5 withheld pending the collaborator's review, restorable in a v4; the deposit file still the v3.6 deposit edition with §5.5 in full",
    "now": "§5.5, its plates and the proposed dual byline withdrawn and not returning; the deposit file carries the text of record",
    "reason": REASON, "raised_by": RAISED, "status": "recorded"}]
regp.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("settled #1443", e["axn"])
