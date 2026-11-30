# Look 4 — off the comet at Green Bank: the OFF scans read as places (frozen before any read)

Look 3.1 read MeerKAT's off-target beams as the place to look for something released near the comet (Loeb, 2026-04-23) and found 109 hits against a false-drift median of 114. Green Bank's OFF scans are three such places: by the headers, 0014 is 0.51° north of the comet, 0016 about 1.0° east, 0018 about 1.0° south. Every search so far used them only as the test of what is not the comet. A body near the comet shares its line-of-sight acceleration to first order and need not be in its beam.

**Data.** Public rawspec .0000 (2.79 Hz × 6.08 s), first cadence, scans 0013–0018. Units: the 19 first-cadence units of quiet/q1a-units.json (16 random, and the hydrogen and two OH units).

**Reading.** Each scan's rows divided by the scan's own band shape (median over rows, 2001-bin running median). For a drift factor κ, every row of every scan is shifted to the frame moving with κ times the comet's range-rate change since the first row of 0013 (JPL Horizons, Green Bank), and each scan's rows are averaged: z per bin by the scan's median and MAD. κ = 1 is the comet's frame.
- OFF-place feature: z ≥ 5 in an OFF scan and z < 2 at the same frame frequency in all three ON scans. Adjacent bins (gap ≤ 2) one feature. Counted per OFF scan and summed: N(κ).
- Null: N at 40 false factors, 20 evenly spaced over [−1.5, −0.5] and 10 each over [0.5, 0.9] and [1.1, 1.5].
- Lead: N(1) above all 40. Then each κ = 1 feature is listed with its place and frequency, and read.
- Reported beside it: the mirror (z ≥ 5 in one ON scan, < 2 in all three OFF), same factors.

**Parkes.** The reference scans (R) are one place per session. The same reading on them is deferred until this one is in: it needs the R position's offset from the comet, which the headers give, and the Parkes sessions are 2 Hz × 15 s with 20 rows.

**Limit.** A body a degree from the comet is millions of kilometres from it at 1.8 au; its acceleration matches the comet's only to first order. The false factors within 10% of 1 are left out for that reason, and a match to κ = 1 is not required to be exact: features are also counted at κ = 0.95 and 1.05 and reported, outside the test.
