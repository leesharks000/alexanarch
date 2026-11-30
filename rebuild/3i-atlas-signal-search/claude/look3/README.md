# look3 — two searches of 2026-11-25 (plans frozen and hashed before any count)

1. Off the comet (PLAN-look3-1.md, sha256 97b62b17…). MeerKAT hit lists, 157 64-beam scans. Single-beam off-target hits at the comet's drift: 109 against a false-drift median of 114; rank 23 of 41. Null.
2. The Wow's frequency fixed in the Sun's frame, at Parkes (PLAN-look3-2.md, sha256 89f844ca…). Jul 31 and Sep 12 complete, all four readings null (ranks 7, 16, 25, 15 of 41). Oct 5 not reached on 2026-11-25: the process was stopped by the container before that session wrote.
   **Oct 5 rerun, 2026-11-29 (20:20–21:55 EST), same plan and hash.** Three S and three R scans. Revised: peak 3.35 at +56 Hz, R 1.04, rank 32 of 41 (control median 3.53, max 5.40). Ehman: peak 3.98 at −614 Hz, R 0.23, rank 8 of 41 (control median 3.70, max 4.59). Pixels at z ≥ 5: revised S 6, R 9; Ehman S 12, R 25. Null in both. All six readings of search two are null; no session's peak rises above its 40 controls.
   The rerun used run2_oct5.py: run2.py with the session list cut to Oct 5, the earlier sessions' results loaded and kept unchanged, and the session proxy setting (trust_env) passed to the file reader. Nothing in the reading or the statistic differs. Its two lines are in run2_oct5.log and appended to run2.log.

The full MeerKAT hit array (hits.npy, about 1 GB) is not committed; stream.py rebuilds it in about a minute.
