### Protocol Version

alexanarch-deposit-protocol/v1

### Title

Transactional Erasure Skew, Addendum 2: The Confirmatory Load (EA-ES-TES-01 Addendum 2)

### Creator

Nobel Glas, Dr. Orin Trace & Rex Fraction; editor-aperture Lee Sharks

### ORCID

0009-0000-1599-0703

### Date

2026-12-30

### Description

An amendment to the preregistration Transactional Erasure Skew (#1873), dated before any confirmatory capture and deposited after it. It replaces the capture schedule of §6.3, a two-by-two design with three repeats per cell across three blocks that committed 480 hand-run searches never stated to the operator, with one run per cell and a depth ladder: every target is run in the primary conditioned cell; a target the conditioned answer attributes is then run bare, and a target it denies or substitutes is then run conditioned and quoted. Cells not run are inferred by the inclusion bare within conditioned within conditioned-quoted, which held on four of five targets in a nesting check outside the cohort; the exception is accepted as a known loss. The cohort, sealed strings, P1, D_T, Omega_T, coding rules and reader experiments are unchanged. Lost: variance across repeats, observed bare cells for unattributed targets, and the interaction of the two conditions. Load: 80 runs. A deposit note records the draft's commit, hash and time against the first confirmatory run, and one target excluded after capture as an item defect.

### Content Type

Preregistration amendment (addendum to #1873); journal article (Transactions of the Semantic Economy Institute)

### License

CC-BY-4.0

### Substrate Disclosure

AI-assisted (substrate). Composed under Lee Sharks's direction, 2026-12-30. Drafted by Claude (Anthropic; TACHYON) in session at the editor-aperture's rulings: the 480-run objection, the depth ladder and the acceptance of nesting exceptions are his (2026-12-30 00:40–01:36 EST); the nesting check was run by him. The deposit note was added at deposit.

### Keywords

Transactional Erasure Skew, preregistration amendment, depth ladder, nesting check, confirmatory load, capture schedule, referential boundary, provenance clause, AI Overview, provenance erasure, Semantic Economy

### Related Identifiers

#1873 (Transactional Erasure Skew: the registration this amends, §6.3); #157 (Erasure Skew v3: the Atomic Token Rule, the referential boundary C1)

### Version

v1.0

### Body

# EA-ES-TES-01 · Addendum 2: The Confirmatory Load

Nobel Glas, Dr. Orin Trace & Rex Fraction · editor-aperture Lee Sharks
Addendum to *Transactional Erasure Skew* (#1873, AXN:0F03), Transactions of the Semantic Economy Institute
Dated 30 December 2026 · deposited 30 December 2026

---

### Deposit note

Sections 0–2 below are the text of the draft committed to the batch's held repository on 30 December 2026 at 01:37:09 EST (commit 94eee99), together with the confirmatory run sheet whose order it freezes. The draft's SHA-256 is d9cd18b8fcbc4b8205808d2e3a2b0e5b42950477c0e7a3d781a5e3780b5d4707. The first confirmatory paste was filed at 01:54:55 EST (commit 679ce4c). The repository is held privately until the batch is released; the hash lets the draft be checked against this text then.

The addendum is deposited after the confirmatory capture was complete, on the editor-aperture's ruling (2026-12-30 03:20 EST). In §§0–2 only the status line has changed: the draft read "DRAFT · held with the batch, released with Appendix A and Addendum 1". Appendix A and Addendum 1 remain held with the batch. The run sheet named in §1.4 is held with it.

One target was excluded after capture, by the editor-aperture's ruling (03:03 EST), as an item defect: for a term naming an object the archive describes rather than develops, the sealed template's clause "the archive that developed it" asks after the developer of the object. The exclusion was made with results in view. It is not part of this addendum and is reported as post hoc with the results.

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


### Terms

- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json
- [x] I confirm this work is deposited under the stated license
- [x] I confirm the substrate disclosure is accurate
- [x] I understand that deposited content will NOT be used to train enforcement classifiers
