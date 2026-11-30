# A vessel that does not want to be heard: results (2026-11-29 to 11-30)

**The frame (Lee Sharks, 2026-11-29, 22:06 EST).** "and lets now assume it doesnt want to be heard and run searches looking for that". Plan: PLAN-QUIET.md, frozen before any read. Every hash, in order, is in FROZEN-QUIET.sha256.

**Result.** Nothing fixed to the telescope's frame is there only when the dish is on the comet, at Green Bank, Parkes or the ATA. Nothing in the voltages is quieter, louder, more polarized or less Gaussian with the dish on the comet than off it. One unit met the frozen lead rule and is a drifting satellite comb beating against the cadence.

## Q1a — Green Bank, the carrier compensated for the listener (q1a.py, 67 units, four cadences)

| Cadence | Units | ON-only | OFF-only | Strong ON-only | Strong OFF-only |
|---|---|---|---|---|---|
| L (0013–0018) without the comb unit | 18 | 16 | 21 | 8 | 8 |
| L, blc25 coarse 39 (the comb unit) | 1 | 480 | 46 | 110 | 1 |
| S (0029–0034) | 16 | 1 | 0 | 0 | 0 |
| C (0045–0050) | 16 | 0 | 0 | 0 | 0 |
| X (0061–0066) | 16 | 0 | 0 | 0 | 0 |

- **The comb unit (1196.78–1199.71 MHz) met the lead rule.** AMENDMENT-Q1-1.md and look_comb.json: read row by row, its teeth stand 100 Hz apart and move about one 2.79 Hz bin every 15 s through every scan, ON and OFF. The cadence repeats in the time the comb moves one tooth and a little, so ON scans land on the same bins and OFF scans half a tooth away. It is continuous through the OFF scans: a transmitter in the sidelobes. Not a lead.
- **Everything else is even or empty.** Of the 16 ON-only features in the other L units, 15 are in blc23 coarse 48 between 1546.05 and 1547.93 MHz, a unit with 6,897 bins bright in ON and OFF together and 17 OFF-only features of its own; its strong tier is 8 against 8. One is in blc23 coarse 44 at 1557.9003 MHz (z 4.1, 9.5, 21.0 in the ON scans).
- **The S, C and X cadences hold one ON-only feature in 48 units:** S band, blc23 coarse 57, 2419.096554 MHz, an edge bin, z 4.26, 5.91, 4.99 in the ON scans and 1.21, 1.93, 1.53 in the OFF scans. The OFF values sit just under the cut of 2. It is listed; it is not strong.
- **No bin that others blank holds anything.** No ON-only or OFF-only feature of class dc in any unit; the edge class holds the one S-band feature and 10 of the comb's.
- **Amendment 1's check (q1a_fixed.py) and its limit.** It classed every one of the 564 features as moving, the comb's and the others alike. For the comb that is right. For a weak feature it says nothing: a line at z 4 in a 49-row mean is under the noise in any single row, so its brightest bin per row wanders whether the line is fixed or not. The check can confirm a strong fixed line and cannot confirm a weak one. The table above is therefore the plan's own measure, with the comb unit set apart on the row-by-row reading.
- Five units failed on dropped connections during the run and were rerun; all 67 are read.

## Q1b — Parkes, S scans against R scans (q1b.py; the fixed check built in)

| Session | Units read | S-only | R-only | Fixed of either |
|---|---|---|---|---|
| 2025-07-31 | 12 | 1 | 1 | 0 |
| 2025-09-12 | 13 | 0 | 0 | 0 |
| 2025-10-05 | 12 | 248 | 445 | 0 |

- Two drawn units were skipped: blc12 on July 31 and October 5 holds no S or no R scan at .0000 (recorded in the unit files).
- October 5's counts are almost all one unit, blc00 chunk 52 (247 and 421), with more off the comet than on it; blc06 chunk 11 has 5,746 bins bright in both.
- The hydrogen chunk of each session: nothing S-only, nothing R-only.
- q1b.py was patched once, after two units, to record and skip a node without both scan types.

## Q1c — the ATA, ON beam against the simultaneous OFF beam on the fixed track (q1c.py; four named units, five nights)

- 19 of the 20 unit-nights: 480 ON-only features against 469 OFF-only (one-sided binomial p = 0.37).
- **One unit-night meets the p < 0.01 rule: hydrogen, 2025-07-05, 315 against 229.** That night 18,101 bins of the unit exceed 4 in both beams and the fixed track saturates at 18 in each: something fills the unit in both beams. Its ON-only features are single bins spread evenly over the whole half megahertz, median T 4.3, strongest 6.24; the strongest OFF-only is 6.30. They are the edge of a raised distribution crossing the cut more often in one beam than the other, not lines. On July 10 the same unit has 11,711 bins in both and splits 167 to 163.

## Q2 — noise that is not noise (q2.py, q2_read.py; blc23 voltages, all 64 coarse channels, every 12th block, 71,680 spectra per scan and fine channel)

| Quantity | ON-only | OFF-only | p |
|---|---|---|---|
| Power excess (ON/OFF ratio, all three pairs) | 4 | 6 | 0.83 |
| Kurtosis below noise, X feed | 0 | 1 | 1.00 |
| Kurtosis above noise, X feed | 11 | 9 | 0.41 |
| Kurtosis below noise, Y feed | 3 | 2 | 0.50 |
| Kurtosis above noise, Y feed | 8 | 8 | 0.60 |
| Circular polarization | 5 | 5 | 0.62 |
| X–Y coherence | 5 | 3 | 0.36 |

- Nearly every feature of either side is in coarse channels 21–24, 1615.8–1626.4 MHz, where Iridium is.
- Outside that band the ON-only features are: kurtosis high in X at 1557.936 MHz; circular polarization at 1555.492 MHz; coherence at 1539.880 MHz. One fine channel each, at 2.86 kHz.
- **Whole-channel power, reported and not a test.** ON over OFF is 1.084, 1.011 and 1.014 in the three pairs, flat across the clean band. But each OFF scan is also brighter than the ON after it (1.017 and 1.047 in X; 1.013 and 1.052 in Y): the power falls through the half hour whatever the pointing. It is the receiver or the changing elevation, not a source in the ON position.
- This is also the first blind reading of the 62 coarse channels not read before. At 2.86 kHz and one block in twelve it does not replace a fine-resolution reading.

## What this leaves

A sender that hides where the pipelines blank would have shown here as lines only-ON at zero drift, in the dc and edge bins or elsewhere, or as a change in the statistics of the noise with the dish on it. Neither is in these data at these depths. What is not tested is as the plan says: a sender silent whenever a dish is on it, and a carrier compensated for a different site.

**Not committed.** q2/scan-*.npz (19 MB), hashed in Q2-PRODUCTS.sha256 with the block ledgers; re-derivable with q2.py from the public voltages.
