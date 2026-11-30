# PLAN-W5 — the six values as channel numbers, read on the voltage pass (frozen 2026-11-29, before any q2 product was opened)

PLAN-WOW left W5 open: the Wow's six values 6, 14, 26, 30, 19, 5 as indices of blc23 coarse channels (5, 6, 14, 19, 26, 30), and PLAN-SYMBOLON its mirror (64 − n: 59, 58, 50, 45, 38, 34). The cost named then was the voltages of twelve coarse channels. quiet/q2.py now reads all 64 at 2.86 kHz, sampled.

**Reading.** From quiet/q2-result.json: the number of ON-only features of every Q2 test that fall in the six W5 channels, and in the six mirror channels. Also the number of OFF-only features there.

**Measure.** The same count for 1,000 random sets of six of the 64 coarse channels (numpy default_rng, seed 5), W5's and the mirror's rank among them. A reading counts as more than chance only above 95% of its controls; what is found in the twelve channels is listed either way.

**Limit.** 2.86 kHz and a one-in-twelve sample of the blocks. A narrow line in these channels is not read here.
