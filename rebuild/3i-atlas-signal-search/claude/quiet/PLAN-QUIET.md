# PLAN-QUIET — a vessel that does not want to be heard (frozen before any read)

**The frame, in the author's words (2026-11-29, 22:06 EST).** "and lets now assume it doesnt want to be heard and run searches looking for that".

Every search so far looked for what a sender shows. This plan looks where a sender that knows our pipelines would put what it cannot avoid emitting: in the places those pipelines throw away. Three places are named here. Each has a mirror count as its measure of what the data give by chance.

## Q1 — the carrier compensated for the listener

A transmitter on the comet that removes its own Doppler shift toward one telescope arrives at a fixed frequency in that telescope's frame, with zero drift. Every search drops zero-drift lines as local interference. Unlike local interference, it is there only when the dish points at the comet.

**Q1a, Green Bank, 2025-12-18, public rawspec .0000 (2.79 Hz).** All four cadences (scans 0013–0018, 0029–0034, 0045–0050, 0061–0066). Units: one coarse channel of one node. Per cadence, 16 units drawn at random over the nodes that hold the cadence (seed 20261129, numpy default_rng, node then coarse channel 0–63); in the first cadence also the three named units holding 1420.4058, 1665.4018 and 1667.3590 MHz.
- Per scan: the time-mean spectrum, divided by its 2001-bin running median, minus 1, scaled by 1.4826 × MAD: z per bin. No Doppler correction. No bin is masked: the centre bins (±2) and the outer 3% at each edge are kept and reported as their own classes (dc, edge, body), since those are the bins others blank.
- ON-only bin: z ≥ 4 in all three ON scans and z < 2 in all three OFF scans. OFF-only bin: the mirror. Adjacent bins (gap ≤ 2) are one feature. Strong tier: 6 and 2.
- Measure: ON-only features against OFF-only features, per cadence and class. Interference that comes and goes fills both alike.
- Lead: ON-only features outnumber OFF-only at a one-sided binomial p < 0.01 in a cadence, or any strong ON-only feature with no strong OFF-only feature in its cadence. Every ON-only feature is listed with its frequency whatever the count.

**Q1b, Parkes UWL, 2025-07-31, 09-12, 10-05, .0000 (2 Hz).** The same reading with S scans (on the comet) for ON and R scans for OFF: z ≥ 4 in every S scan and < 2 in every R scan, and the mirror. Units: 1,048,576-channel chunks; per session 12 drawn at random over the nodes present (same seed), and the chunk holding 1420.4058 MHz.

**Q1c, ATA.** The fixed-frequency track of ata-ontrack (k = 0) in the ON beam against the same track in the simultaneous OFF beam, for the four named units on each night run. A fixed peak (T ≥ 4) in the ON beam with the OFF beam below 2 at the same bin, and the mirror. Run after the v4 on-track runs finish.

## Q2 — noise that is not noise

A sender that spreads its power thin, or holds a constant envelope under the noise, leaves no line. It leaves a little more power when the dish is on it, or voltages a little less Gaussian than noise. Only voltages can show the second.

**Data.** GBT raw voltages, blc23, scans 0013–0018, all 64 coarse channels (1501–1689 MHz). A sample: every 12th 128 MiB block of each scan from block 0 (about 140 blocks per scan, spread over the full 300 s).
- Per block, coarse channel and feed: 1024-point spectra (2.86 kHz), summed over the block: XX, YY, and the complex XY; and the sum of squared power per fine channel (for spectral kurtosis). Summed over the sampled blocks per scan.
- Per fine channel and scan: I, the fractional Q, U, V, the X–Y coherence, and the spectral kurtosis estimator of each feed.
- ON-only and OFF-only as in Q1, on five quantities: I excess (ON/OFF ratio of each pair against the coarse channel's median ratio, robust z ≥ 4 in all three pairs with one sign), kurtosis below noise (z ≤ −4 in all three ON, > −2 in all three OFF) and above it, |V|/I and coherence (z ≥ 4 in ON, < 2 in OFF). The mirror for each.
- Measure and lead: as Q1, per quantity. This also serves as the first blind reading of the 62 coarse channels not read before, at 2.86 kHz; it does not replace a fine-resolution reading of them.

## What is not tested
- A sender silent whenever a dish is on it. Nothing here can see that.
- Q1 finds a carrier compensated for the telescope reading it. One compensated for another site drifts by the difference in the sites' rotation and is in the ordinary drift searches' range.
- No calibration is applied (Croft, 2026-11-09). All quantities are compared within the data.

Findings are hashed and committed here before anything is sent to Breakthrough Listen.
