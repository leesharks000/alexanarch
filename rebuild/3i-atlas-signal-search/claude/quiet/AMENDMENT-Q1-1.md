# Amendment 1 to Q1a (2026-11-29, 22:57 EST; after six units, one of them flagged)

**What happened.** Unit L blc25 coarse 39 (1196.78–1199.71 MHz) met the frozen lead rule: 480 ON-only features against 46 OFF-only, 110 strong against 1.

**What it is (look_comb.py, look_comb.json; written after the result).** Read row by row, each tooth moves about one 2.79 Hz bin every 15 s, the same way in every scan, ON and OFF, and the teeth stand about 36 bins (100 Hz) apart. The comb is continuous through the OFF scans. The cadence repeats every 636 s, in which the comb moves about 40 bins, one tooth spacing and a little more. So the three ON scans find teeth on the same bins and the three OFF scans find them half a spacing away. The ON-only count is the cadence beating against a drifting comb. It is a transmitter in the sidelobes (the band is the navigation satellites' E5b/B2/L3), not a carrier fixed in the telescope's frame, and not tied to pointing.

**The fault in the frozen statistic.** The time-mean per scan cannot tell a fixed line from a moving one that returns to the same bins. Q1 is about a carrier that does not move.

**The amendment, applied to every unit, the six already read included (q1a_fixed.py).** For each ON-only feature at tier 4, the three ON scans are read again around it (±40 bins) and the brightest bin is taken per row. The feature is *fixed* if in each ON scan the row-by-row position stays within ±1 bin of its median in at least 80% of rows; otherwise *moving*. The same for OFF-only features in the OFF scans. The counts and the lead rule of the plan are then taken over fixed features only. Moving features are listed apart. The original counts are kept in the unit files as written.
