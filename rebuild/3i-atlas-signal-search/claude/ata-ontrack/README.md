# ATA, on-beam comet tracking below the published thresholds (2026-11-17)

Lee Sharks, 2026-11-17: "lets look for items in the on band, comet tracking, below their thresholds."

**Data.** Public ATA 3I/ATLAS high-resolution Stokes-I spectra (bldata.berkeley.edu/ATLAS/ATA_ATLAS/), sessions of 2025-07-03 (16 scans) and 2025-07-08 (41 scans), ON beam. The OFF beam is read only for a candidate.

**Plan.** `PLAN.json`, frozen before the sample was read (hashes in `FREEZE.sha256`, `FREEZE-v2.sha256`, `FREEZE-v3.sha256`). It searches 52 half-MHz units: four named units (HI, OH 1665, OH 1667, 2×HI, each in the comet frame) and 48 drawn at random (seed 20261117).

**Statistics.** T is the comet-track stack clipped at 5 per scan. Tres is the maximum over residual emitted-frequency drift of ±0.01 Hz/s. Thalf is an intermittency stack: the top half of the scans. Each is compared with eight scaled-Doppler control tracks searched identically. The fixed-receiver-frequency track is reported apart as the interference track.

**Amendments.**
- v2: Tres and Thalf were added after eight units, which were all rerun. The v1 runs are kept in `v1/`.
- v3: the same 52 units were run on July 8. A candidate counts only if it recurs at the same emitted frequency, g/(1 − rv0/c), on more than one night, beating its controls on each.

## Results

**2025-07-03** (`run.log`, `results/`, `ledger.jsonl`, `RESULTS-20250703.sha256`, injection test `inject-LoC.C1120-42.json`): in each of the four named units the comet track's best stack falls below the controls' best.

| Unit | Comet T | Control T |
|---|---|---|
| HI | 5.06 | 7.39 |
| OH 1665 | 5.05 | 8.26 |
| OH 1667 | 5.86 | 8.95 |
| 2×HI | 4.73 | 5.38 |

The 48 random units give the null range. No unit passes.

**2025-07-08** (`run-20250708.log`, `results-20250708/`, `ledger-20250708.jsonl`, `RESULTS-20250708.sha256`): completed 2026-11-18 02:19 UTC after three resumes (logged in the run log), each picking up at the unit where it stopped. Again the comet track falls below the controls in every named unit.

| Unit | Comet T | Control T |
|---|---|---|
| HI | 4.83 | 5.22 |
| OH 1665 | 4.33 | 4.89 |
| OH 1667 | 5.13 | 5.24 |
| 2×HI | 4.69 | 4.80 |

Random units run from about 4.2 to 5.2 on the comet track. One random unit, LoC.C0352 chunk 107, is high on every track (comet 13.1, controls 21.5, fixed 23.4): interference, not comet-following.

**Next.** The cross-night recurrence check (July 3 against July 8) is to be computed from the two ledgers. Then July 9 and 10 under the same plan.

**Not committed.** The per-unit stacks (`stacks/`, `stacks-20250708/`, `v1/stacks/`) are hashed in `STACKS-not-committed.sha256` and re-derivable with the code here.

## Amendment v4: 2025-07-05, 07-09 and 07-10 (run 2026-11-29 to 11-30)

Lee Sharks, 2026-11-29: "yes lets freeze and run them all." Breakthrough Listen opened these sessions on 2026-11-22. The plan is unchanged: `AMENDMENT-v4.md`, hashes in `FREEZE-v4.sha256`. (The amendment's own text gives its time as 22:30 EST; by the container clock it was written at about 22:07, before the first read at 22:08.)

**Sessions.** July 5: 13 scans. July 9: 13 scans on the comet (five short scans of other sources left out). July 10: 4 scans. July 30 is published as visibilities (uvh5) and cannot be read by this search.

**Named units, comet track T against the best control track.**

| Unit | 07-05 | 07-09 | 07-10 |
|---|---|---|---|
| HI | 6.96 / 7.60 | 5.90 / 13.53 | 8.19 / 10.00 |
| OH 1665 | 4.42 / 4.91 | 5.46 / 10.40 | 4.68 / 5.79 |
| OH 1667 | 4.71 / 5.18 | 5.72 / 10.44 | 4.38 / 5.31 |
| 2×HI | 4.43 / 4.92 | 4.35 / 5.29 | 4.57 / 4.88 |

In every named unit on every night the comet track is below its controls.

**Random units.** The comet track tops its eight controls on at least one of the three statistics in 17, 7 and 14 of 52 units on the three nights, by hundredths to tenths. One track of nine is the top one a ninth of the time per statistic. High comet-track values (T ≥ 8) occur only in units where the fixed track or the controls are as high or higher: LoC.C0352 chunk 107 again (interference on every track, as on July 8), LoA.C0544 chunks 155 and 161, LoD.C0544 chunk 49, LoA.C0928 chunk 177, LoA.C1312 chunk 17.

**Cross-night recurrence, all five nights (`recurrence-v4.json`).** Comet-track peaks (from the T, Tres and Thalf lists) within two bins of the same emitted frequency on two different nights: 4 pairs. The same count with one night's frequencies offset by ±97k Hz (k = 1..20): median 7, range 2 to 15. The observed count ranks 37 of 41. None of the four pairs tops its controls on both nights. One is in the OH 1665 unit (1665.426845 MHz emitted, July 5 and July 8); on July 8 the comet track there is 4.33 against 4.89.

**No unit passes, and nothing recurs.** Five nights of the ATA's ON beam hold no comet-following line below the published thresholds in these 52 units.

**Run notes.** The July 5 and July 9 runs were killed twice by the container for memory while other searches ran beside them (about 23:20 and 23:46 EST); each resumed at the unit where it stopped (logged in the run logs). The stacks are hashed in `STACKS-not-committed.sha256` and not committed.
