# EA-ES-PC-01 — held batch (private)

The provenance-condition runs, held out of the public Capture Registry until the operator has gone through them.

## Rulings

- 2026-12-27 03:18 (operator): "im wondering if this as a large batch of captures should be prepared but held. id like to go through it relatively thoroughly, and they could literally patch it once the captures start indexing"
- 2026-12-27 03:26 (operator): "yes, lets build it privately in data-rhizome, so it can be wired to the capture registry quickly. and yes, lets move the live 22 there."
- 2026-12-27 02:49 (operator), on denials: "the ones with no quotes that say theres no such thing - i dont think they should get their own capture pages. they would be cited. i think they should be comparisons within the ones with quotations that return the entity"
- 2026-12-27 02:44 / 02:46 (operator), the reading of the denials: "we're witnessing ontology substitution. wherever it can, it liquidates the world and gives back its own impoverished one" — "the point is that it is its own ontology, in which the institutions and names and concepts in its cards stand in as props."

- 2026-12-27 03:59 (operator): "yes, lets move the 222 to data-rhizome too."
- 2026-12-27 06:20 (operator), on titles: the preregistration keeps "Transactional Erasure Skew: A Preregistered Measurement Program…"; "Erasure Skews to Google" is reserved for the comprehensive write-up with results.
- 2026-12-27 06:21 (operator): "signed off. lets close remaining debts and deposit." Appendix B signed; EA-ES-TES-01 v1.0 deposited as #1873 (AXN:0F03.EMPIRICAL), Trans. SEI, Nobel Glas, Dr. Orin Trace & Rex Fraction, editor-aperture Lee Sharks. Appendix A stays sealed here until release.

## What is here

| Path | What |
|---|---|
| `battery-and-runs/` | The battery (`build_battery.py`, `battery.json`, the frozen register, the runner template with the six conditions incl. the quoted forms), the run intake `build_pc_drafts.py`, and `runs/<day>/`: raw pastes, `readings.json`, intake drafts. Moved out of alexanarch `rebuild/provenance-condition/`. |
| `holographic-kernel-session/` | The five-turn ChatGPT session at "Characterize the concept of the holographic kernel in the terms of the archive that developed it" (seated as v12.1231, now held), with its draft and builder. |
| `seated-then-held/` | The 22 entries seated v12.1231–v12.1252, exported whole at v12.1252: registry entries, AXN ledger rows, semantic-address rows, sealed observations, record pages, address pages, resolver pages. |
| `screenshots/20261227/` | 24 screenshots of AI Overview runs, each matched to its pasted run (`screenshots.json`). |
| `first-battery-from-lagrange/` | ChatGPT's first battery as stashed in lagrange-observatory on 2026-12-27 (runner HTML, the 222-target register, provisional source candidates), moved here at the operator's ruling of 03:59 and removed from lagrange. `SHA256SUMS` gives each file's hash. |
| `preregistrations/` | EA-ES-TES-01 v0.1, Transactional Erasure Skew (committed 2e7e3a2, SHA-256 16d0be0c…), and a draft exposure ledger of the targets already run, awaiting sign-off. |
| `analysis/click-allocation/` | Exploratory coding of the eight off/on pairs (operator, 2026-12-27 05:06, 05:08): panel chips and organic results, archive vs props, with the reading. |
| `MANIFEST.json` | SHA-256 of every raw paste, screenshot and sealed observation, with the time each was received and how that time can be checked. |

## The public side

On alexanarch the 22 entries are out of the registry, gallery, address pages, sitemaps and joins. Their AXN positions (0EED–0F02) stay, as HELD: root, observation AXN, the SHA-256 the glyphs were derived from, date and surface — no query, transcript, analysis or measures. That is the dated commitment. The allocation ledger keeps 0F03 as next, so no position is reused.

## Seating later

1. New runs: paste into `battery-and-runs/runs/<day>/`, add readings, build drafts with `build_pc_drafts.py` (paths point at this folder once copied back).
2. To seat the held 22: put `entries-v12.1252.json` → `entries` back into `data/EA-WG-CAPTURES-01.json` (sections stay alphabetical), move each HELD position in `data/captures/axn.json` back to `addresses` from `axn_ledger_rows`, take their slug hashes out of `_held`, and run `scripts/seat_capture_postflight.py`. Same positions, same AXNs, unless the sealed body changed.
3. New runs seat through `capture_intake.py --seat` as usual and take fresh positions.

## Wiring at release (2026-12-27 13:40)

- The 22 observations seated on 26–27 December come back from `seated-then-held/` with their held AXN positions (0EED–0F02). They are restored, not re-intaken; their `pc01-*` drafts in `runs/20261227/` are the drafts they were seated from.
- Runs filed after the withdrawal have `pc01-*` intake drafts beside their pastes. Each passed `scripts/capture_intake.py` as a dry run (route NEW). Seat with `--seat` at release, then the registry's usual build.
- A run with no search shown is not a capture at a new address (intake contract). PC-068 bare on ChatGPT is held as a comparison inside PC-068 conditioned on ChatGPT.
- The PC-066 session draft's head was hand-corrected: the builder reads a session as one answer.
- Screenshots exist only for the runs in `screenshots/20261227/`. For the runs since 13:14 the transcript is the capture.
- PC-086 conditioned on Google names the former collaborator: it composed #1527 as it stood before the removals of 20 December. Kept verbatim at the operator's ruling (13:40): "it would be really weird to edit her name out, here. it is strong evidence that i was practicing conscientiousness attribution as against a system that dissolves the same." Its draft carries a release note: confirm with the operator before seating whether the public page shows the name.
