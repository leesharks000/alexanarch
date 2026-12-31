#!/usr/bin/env python3
"""seat_capture_postflight.py — a capture is not seated until this exits 0.

THE RULING (MANUS, 2026-08-27). The canonical rendered surface of the Capture
Registry is the captures tab — /captures/ on alexanarch. Writing the entry into
data/EA-WG-CAPTURES-01.json and syncing datasets/capture-registry/ is NOT a
seat: the tab is a baked static page, and until it is rebaked the capture does
not exist where the registry is read.

THE DEFECT THIS CLOSES (2026-08-27, third occurrence of the 2026-08-15 shape).
A capture was authored to the data file, the datasets projection was synced,
the commit pushed, live verification passed on the projection — and the tab
still showed 371 of 372. Three silent gaps, again:

  1. build_capture_gallery.py chained to nothing — the seat path simply did
     not include the bake.
  2. Schema drift crashed the bake invisibly (cite_list as strings where the
     renderer wants {site,title,snip} dicts; missing section field 's';
     stale top-level address_count) — and a crashed bake leaves the previous
     bytes: valid HTML, correctly served, wrong.
  3. The currency gate (check_capture_page_current.py) exists and was not run.

THE SEQUENCE, in order, each step refusing to proceed on failure:

  1. BAKE   build_capture_gallery.py        — registry -> anchored cards
  2. GATE   check_capture_page_current.py   — page count == registry count,
                                              every entry sectioned
  3. SYNC   sync_capture_dataset.py         — data/ -> datasets/ projection
                                              + regenerated manifest
  (2026-09-21) LINK build_capture_links.py runs before BAKE, and CITE
  audit_capture_citability.py runs after SYNC — see the STEPS comment.
  (2026-09-25) ADDR build_semantic_addresses.py and PAGE
  publish_semantic_addresses.py run after GATE and before SYNC, so every
  seated query has its /addresses/{slug}/ page in the same commit and the
  datasets/ copy of the address layer is current.

Run it after EVERY registry write — new capture, edit, or removal:

    python3 scripts/seat_capture_postflight.py

Exit 0 means the tab, the data file, and the projection agree. Anything else
means the seat is incomplete and the commit should not be pushed.
"""
import subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]

STEPS = [
    # 2026-10-20: PER first. The historical scalar is derived from its four-unit vector (scripts/per_scalar.py); a seating
    # that wrote a disagreeing figure is corrected here, with per_corrected recorded, before anything renders it.
    ("PER", [sys.executable, "scripts/per_scalar.py"]),
    # 2026-10-27: AXN after PER. One position per address, one AXN per observation sealed with its analysis and measures
    # (scripts/capture_axn.py; MANUS, 2026-10-27). A new address takes the next position; a changed observation is re-derived.
    ("AXN", [sys.executable, "scripts/capture_axn.py", "--apply"]),
    # 2026-09-21: LINK before BAKE. build_capture_links.py writes each observation's `cite`; without it a
    # newly seated observation has no citation, audit_capture_citability fails, and nothing here said so.
    # Five seatings on 2026-09-21 hit it. Links first, so the bake and the projection carry them.
    ("LINK", [sys.executable, "scripts/build_capture_links.py"]),
    ("BAKE", [sys.executable, "scripts/build_capture_gallery.py"]),
    ("GATE", [sys.executable, "scripts/check_capture_page_current.py"]),
    # 2026-09-25: ADDR and PAGE after GATE, before SYNC (SYNC copies semantic-addresses.json into datasets/). The semantic address layer (/addresses/{slug}/) is the registry's
    # per-query, machine-fetchable surface, and it regenerated only on deposit mint, so a capture seated
    # between mints had no address page: 23 on 2026-09-25, and 232 addresses had data but no page.
    # Both scripts are deterministic; unchanged addresses produce no diff.
    ("ADDR", [sys.executable, "scripts/build_semantic_addresses.py"]),
    ("PAGE", [sys.executable, "scripts/publish_semantic_addresses.py"]),
    # 2026-10-01: RECS after PAGE (it reads the address layer's record_url to link each record to its address
    # page). One page and one JSON file per capture, a table of contents and a sitemap: the record page is the
    # citation (ruling, Lee Sharks, 2026-10-01), and every output stays far under the ~4 MiB fetch ceiling.
    # 2026-10-14: JOIN before RECS. build_capture_joins.py derives each observation's relations to deposits, /non entities,
    # surfaces and instruments (data/capture-joins.json, data/surface-joins/<domain>.json); RECS, the deposit pages and /non
    # render its confirmed relations within render_scope. Derived and deterministic; the seated records are not touched.
    ("JOIN", [sys.executable, "scripts/build_capture_joins.py"]),
    # 2026-12-31: ROUTE after JOIN (it reads JOIN's appeared_in relations). The intake tag the operator asked for:
    # every capture's candidate fleet surfaces, joined from recorded relations into data/api/capture-fleet-routes.json.
    # A candidate is not a placement; nothing on any site changes.
    ("ROUTE", [sys.executable, "scripts/build_capture_routes.py"]),
    ("RECS", [sys.executable, "scripts/build_capture_records.py"]),
    ("SYNC", [sys.executable, "scripts/sync_capture_dataset.py"]),
    # COUNTS (2026-11-10): data/api/counts.json, which every fleet page's data-count spans read through
    # assets/counts.js, was rebuilt only by the deposit pipeline; after a capture intake the fleet's
    # captures.total stayed one behind until the next deposit (1,075 against 1,076 on 2026-11-10).
    ("COUNTS", [sys.executable, "scripts/build_counts.py"]),
    # 2026-10-27: RELEASE after SYNC. The Capture Registry's release (its version, frozen as a manifest of the dataset), and
    # its intake instrument and PER-dim rubric where they moved (scripts/release_axn.py); then the relations and the
    # resolver pages, so the new position, observation and release resolve in the same commit.
    ("RELEASE", [sys.executable, "scripts/release_axn.py", "--apply", "--only", "capture-registry", "capture-intake", "per-dim-rubric"]),
    ("RELATE", [sys.executable, "scripts/build_axn_relations.py"]),
    ("RESOLVE", [sys.executable, "scripts/generate_axn_resolver.py"]),
    ("CENTRAL", [sys.executable, "scripts/build_central_registry.py"]),
    ("KERNELS", [sys.executable, "scripts/build_kernel_index.py"]),
    # 2026-10-27: the lookup indexes, whose capture comparison carries every scored observation
    ("LOOKUP", [sys.executable, "scripts/build_lookup_indexes.py"]),
    # 2026-10-06: SIGIL after every page-writing step: Speak with Sigil on every page, once (scripts/sync_sigil.py).
    # The gallery, record and address generators write no common footer, so the panel is restored here.
    ("SIGIL", [sys.executable, "scripts/sync_sigil.py"]),
    # 2026-11-23: GOAT beside SIGIL: the GoatCounter tag on every page, once (scripts/sync_goatcounter.py). The capture, address
    # and record generators write no counter, so new capture pages took none until now (Lee, 20:36: "add it to new capture
    # and /non pages and such at intake as a step").
    ("GOAT", [sys.executable, "scripts/sync_goatcounter.py"]),
    ("CITE", [sys.executable, "scripts/audit_capture_citability.py"]),
]


def main():
    # 2026-09-05: the registry gate — schema (fixed shape), no-loss (transcripts/images never discarded), order (sections grouped)
    import subprocess as _sp
    _r = _sp.run([sys.executable, str(ROOT / "scripts/check_capture_registry.py"), "--base", "origin/main"], cwd=ROOT)
    if _r.returncode: print("[postflight] REGISTRY GATE FAILED — the capture is NOT seated."); return 1
    # 2026-09-15: the transcript gate. Intake refuses thin drafts, but nothing checked the units seated
    # before the contract, so 34 citable units carried no machine text and were invisible without a hand
    # audit. The transcript IS the capture; this makes the count monotone.
    _t = _sp.run([sys.executable, str(ROOT / "scripts/audit_transcript_coverage.py"), "--check"], cwd=ROOT)
    if _t.returncode: print("[postflight] TRANSCRIPT GATE FAILED — a citable unit has no machine text. NOT seated."); return 1
    for name, cmd in STEPS:
        print(f"[postflight] {name}: {' '.join(cmd[1:])}")
        r = subprocess.run(cmd, cwd=ROOT)
        if r.returncode != 0:
            print(f"[postflight] {name} FAILED (exit {r.returncode}) — "
                  f"the capture is NOT seated. Fix and re-run; do not push.")
            return r.returncode
    print("[postflight] SEATED — tab, data file, and projection agree.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
