# EA-ES-TES-01 — Addendum 2: the confirmatory load

Dated 30 December 2026 · DRAFT · held with the batch, released with Appendix A and Addendum 1

### 0. Status

0.1. This addendum is dated after the registration of #1873 and before any confirmatory capture. It changes the capture schedule of §6.3. It does not change the confirmatory cohort, the targets, the sealed strings of Appendix A, P1, D_T, Ω_T, the coding rules or the reader experiments.

0.2. Why. §6.3 as registered (a 2 × 2 design, three independent repeats per cell across three collection blocks) commits 480 hand-run searches across the 40 targets. That total was never stated to the operator at registration. It is about a quarter of everything the Capture Registry has seated in six months, and it is out of proportion to what the study needs to show.

### 1. The schedule that replaces §6.3's repeats and full crossing

1.1. One run per cell. No repeats, no collection blocks.

1.2. A depth ladder. Step 1 runs every target in the primary conditioned cell (C1 off, C2 on). Step 2 is decided by the step-1 result: where the conditioned answer attributes the target, the bare cell (C1 off, C2 off) is run; where it denies or substitutes, the conditioned-quoted cell (C1 on, C2 on) is run. The cells not run are coded by the ladder: a target denied or substituted under the condition is coded as not recovered bare, and a target recovered bare is coded as recovered under the condition.

1.3. The ladder rests on the nesting check of 28–30 December (preregistrations/nesting-check-20261228.json): five targets outside the confirmatory 40, all three conditions each, order fixed by hash. The inclusion bare ⊂ conditioned ⊂ conditioned-quoted held on four of the five. PC-171 broke the first inclusion: its bare answer reached the archive's DOI without author or archive while its conditioned answer substituted another author. Such cases are accepted as a known, rare loss under the ladder and are not chased (operator, 2026-12-30 01:36).

1.4. Order. Step 1 runs in the order frozen in preregistrations/confirmatory-runsheet-20261230.json before the first confirmatory run. Step-2 runs follow in the same order, as their step-1 results arrive.

### 2. What is lost

2.1. No estimate of variance across repeats. A single run per cell is a single draw; the program reports it as such.

2.2. The bare cell is observed only where the condition attributes. Elsewhere it is inferred under §1.2, and every inferred cell is marked as inferred in the data.

2.3. The interaction of C1 and C2 is no longer estimable; C1 remains the diagnostic §6.3 already called it.

2.4. Load: 40 step-1 runs and 40 step-2 runs, 80 in all.
