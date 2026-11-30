# Look 4 — Green Bank's OFF scans read as places (2026-11-30)

Plan: PLAN-look4.md, frozen before any read (FROZEN-look4.sha256). Lee Sharks, 2026-11-29: "yes lets freeze and run them all."

**Result: no unit has more OFF-place features at the comet's drift than at every false drift.** 19 units of the first cadence.

| Node | Coarse | Unit | N at the comet's drift | False median | False max | Rank of 41 |
|---|---|---|---|---|---|---|
| blc21 | 62 | random | 24 | 30 | 36 | 41 |
| blc21 | 8 | random | 8 | 7 | 11 | 15 |
| blc22 | 2 | random | 6 | 5 | 9 | 19 |
| blc22 | 45 | random | 9 | 7 | 10 | 8 |
| blc22 | 54 | random | 26 | 26 | 31 | 23 |
| blc23 | 17 | random | 7 | 7 | 11 | 24 |
| blc23 | 44 | random | 7517 | 9856 | 11103 | 41 |
| blc23 | 48 | random | 10686 | 9480 | 11900 | 8 |
| blc23 | 7 | OH 1667 | 14 | 17 | 26 | 35 |
| blc23 | 8 | OH 1665 | 185 | 180 | 201 | 16 |
| blc24 | 27 | HI | 18 | 17 | 24 | 19 |
| blc24 | 33 | random | 11 | 13 | 20 | 33 |
| blc24 | 7 | random | 788 | 768 | 799 | 5 |
| blc25 | 29 | random | 2916 | 5361 | 7685 | 32 |
| blc25 | 39 | random | 14453 | 8446 | 25012 | 11 |
| blc26 | 10 | random | 7 | 5 | 8 | 9 |
| blc26 | 14 | random | 14 | 13 | 17 | 20 |
| blc26 | 34 | random | 36 | 30 | 40 | 13 |
| blc26 | 48 | random | 344 | 344 | 377 | 23 |

- Summed over the 13 units with fewer than 200 features: 365 at the comet's drift against a false median of 362 (maximum 397); rank 18 of 41. At 0.95 and 1.05 of the comet's drift: 391 and 365.
- The units with hundreds or thousands of features (blc23 coarse 44, blc23 coarse 48, blc24 coarse 7, blc25 coarse 29, blc25 coarse 39, blc26 coarse 48) are crowded with lines in ON and OFF alike; their counts move with the drift factor as a comb's do and none tops its false range.
- The best rank is 5 of 41.
- Every feature at the comet's drift is kept in look4/<node>-<coarse>.json with its OFF scan and frame frequency.
- The run stopped once on a dropped connection (00:33 EST) and was restarted with retries; units are whole or absent.

**Parkes** was deferred by the plan and is not run.

Three places a half to one degree from the comet hold nothing at the comet's drift that false drifts do not hold as often.
