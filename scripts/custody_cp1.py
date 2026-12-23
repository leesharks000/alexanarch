"""Constitution §VI (CP-1, ratified 2026-12-23): give registry entries registered from the ratification the CP-1 custody block.

The registration service still writes the earlier custody wording; this runs after it (workflow custody-cp1.yml) and
rewrites the custody block of entries registered on or after CP1_FROM. The licence comes from the depositor's recorded
assent (seed_a.custody_assent). A stored core without that assent is recorded as a breach in the entry, not refused:
laws record. Entries registered earlier keep the terms they were registered under (§VI.8). Idempotent."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
CP1_FROM = "2026-12-23T16:30:00Z"   # the ratification commit's landing, UTC
TERMS_URI = "https://www.alexanarch.org/axn/constitution/cp-1/section-vi.txt"
TERMS_SHA = "afbedfa154efd78a002acb25672d15282c6d2ae0034aeadda271962d310ac8cc"
TERMS = ("Stored cores are published in this archive's public version-controlled repository and served without account, login, or expiry. "
         "A stored core is public: anyone may copy it and mirrors may hold it. The repository's history is kept as an append-only record and is "
         "not rewritten in the ordinary course of withdrawal or correction; where the law requires an exception, the intervention is documented (Constitution §VI).")
WITHDRAWAL = ("On request from the depositor or another rights holder, the archive stops serving the stored core in the current record and records the "
              "removal as a dated commit. The tombstone remains: identifier, position, witnessed tuple, title, dates, lineage and hashes. "
              "Copies in history or held by others are not recalled, and a licence already granted is not retracted (Constitution §VI.3–4).")
changed = []
for f in sorted((ROOT / "data/symbolon-registry/entries").glob("*.json")):
    e = json.loads(f.read_text(encoding="utf-8"))
    if (e.get("registered") or "") < CP1_FROM or (e.get("custody") or {}).get("terms_version") == "CP-1":
        continue
    c = dict(e.get("custody") or {})
    a = (e.get("seed_a") or {}).get("custody_assent")
    c.update(terms_version="CP-1", terms_uri=TERMS_URI, terms_sha256=TERMS_SHA, terms=TERMS, withdrawal=WITHDRAWAL)
    if a:
        c["licence"] = f"The stored copy is published under {a.get('licence_spdx')} ({a.get('licence_uri')}), chosen by the depositor, with the declaration recorded in seed_a.custody_assent at {a.get('accepted_at')}."
        if a.get("core_sha256") and a["core_sha256"] != ((e.get("seed_a") or {}).get("axn0") or {}).get("sha256"):
            c["breach"] = "the recorded assent names a kernel other than this entry's sealed core (Constitution §VI.2)"
    elif e.get("core_stored"):
        c["breach"] = "a core stored without the recorded assent Constitution §VI.2 requires (licence and rights declaration)"
    e["custody"] = c
    f.write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")   # the registry's own format
    changed.append(f.name)
print(f"custody CP-1: {len(changed)} entr{'y' if len(changed)==1 else 'ies'} updated", *changed, sep="\n  ")
