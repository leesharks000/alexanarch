# Amendment v4 (2026-11-29, 22:30 EST; written before any spectrum of these sessions was read)

Lee Sharks, 2026-11-29: "yes lets freeze and run them all."

The same 52 units of PLAN.json, the same method, on the ATA sessions that Breakthrough Listen opened on 2026-11-22 (Matt Lebofsky): 2025-07-05 (13 scans on the comet), 2025-07-09 (13) and 2025-07-10 (4).

- Read before this freeze: the scan headers only (scans_v4.py), and the directory listings.
- July 9 also holds five 3-integration scans of other sources (1995 SM55 and a fixed position); they are left out. Only 19-integration scans named JPLH_ATLAS are read.
- 2025-07-30 is published as visibilities (uvh5), not spectra. This search cannot read it; it is not run.
- ontrack.py changes: the July 5 session added to the session table; the session's proxy setting passed to the file reader. The search is unchanged.
- Ephemerides: JPL Horizons, the ATA site as before (238.5267 E, 40.8178 N, 0.986 km), one-minute steps.
- A candidate, as in v3: the comet track above every control track in its unit, and recurring at the same emitted frequency on more than one night. With five nights now, recurrence is checked across all of them from the ledgers.
- July 10 has four scans; its stacks are shallow and it is read as a recurrence check, not on its own.
