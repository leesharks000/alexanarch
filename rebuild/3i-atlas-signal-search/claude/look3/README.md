# look3 — two searches of 2026-11-25 (plans frozen and hashed before any count)

1. Off the comet (PLAN-look3-1.md, sha256 97b62b17…). MeerKAT hit lists, 157 64-beam scans. Single-beam off-target hits at the comet's drift: 109 against a false-drift median of 114; rank 23 of 41. Null.
2. The Wow's frequency fixed in the Sun's frame, at Parkes (PLAN-look3-2.md, sha256 89f844ca…). Jul 31 and Sep 12 complete, all four readings null (ranks 7, 16, 25, 15 of 41). Oct 5 not reached on 2026-11-25: the process was stopped by the container before that session wrote.
   **Oct 5 rerun, 2026-11-29 (20:20–21:55 EST), same plan and hash.** Three S and three R scans. Revised: peak 3.35 at +56 Hz, R 1.04, rank 32 of 41 (control median 3.53, max 5.40). Ehman: peak 3.98 at −614 Hz, R 0.23, rank 8 of 41 (control median 3.70, max 4.59). Pixels at z ≥ 5: revised S 6, R 9; Ehman S 12, R 25. Null in both. All six readings of search two are null; no session's peak rises above its 40 controls.
   The rerun used run2_oct5.py: run2.py with the session list cut to Oct 5, the earlier sessions' results loaded and kept unchanged, and the session proxy setting (trust_env) passed to the file reader. Nothing in the reading or the statistic differs. Its two lines are in run2_oct5.log and appended to run2.log.

3. The same frequency at Green Bank and in the MeerKAT hit lists (PLAN-look3-3.md, hashes in FROZEN-look3-3.sha256; 2026-11-30).
   - Green Bank, blc24, first cadence: revised peak 3.59 at +478 Hz, OFF -0.92, rank 36 of 41; Ehman peak 3.77 at +196 Hz, OFF -0.58, rank 33 of 41. Null.
   - MeerKAT: 8 scans hold hits between 1419.5 and 1421.5 MHz. No target-beam hit lies within 1 kHz of either predicted frequency in any of them; the nearest is 2.0 kHz away, a tooth of the 1 kHz comb of 2025-11-27, whose control windows hold up to 2. Null.
   - run3_gbt.py was changed once before it produced any output (one read per scan in place of one per window); the statistic is the plan's.

With Parkes (search two), the Wow's frequency held in the Sun's frame is absent at all three telescopes that reach it.

The full MeerKAT hit array (hits.npy, about 1 GB) is not committed; stream.py rebuilds it in about a minute.
