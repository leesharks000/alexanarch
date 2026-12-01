# One writer, several sources: the coding scheme (working file, v0.1, 2026-11-30)

For How to Write Matthew from Revelation v3.0 (#1812). The plan was adopted 2026-11-30 19:29. This file merges the two halves of the existing taxonomy and fixes how a row is coded before any row is coded.

The two halves are:

- Section S of v2.1: five operations Matthew performs on the Septuagint, at places no one disputes, plus the four measures of S.7.
- EPISODES.md §2: thirteen operations, profiled on ten episodes of Revelation from the prophets and ten of Matthew from the prophets.

## 0. The unit

A row is one place in a source set against one place in Matthew. A row is coded only if it is already sealed or already ledgered. No row enters this file without a prior record.

## 1. Operations (each yes or no per row)

| # | Operation | Taken from | Test |
|---|---|---|---|
| O1 | Phrase kept | S.2 | A run of two or more lemmas carried in order, with the person or referent changed. |
| O2 | Saying staged as event | S.3; ep. "oracle → realized event" | Source speech, oracle or figure becomes a narrated act with agents on a day. |
| O3 | Inverse staging | ep. "event → vision or future" | A source event becomes a sign, vision or prediction. |
| O4 | Retold with another bearer | S.4 | The source's roles are kept and the persons in them are exchanged. |
| O5 | Conflation | S.5; ep. "fuses" | Two or more sources are joined in one line, figure or scene. |
| O6 | Spread | ep. | One source place is used at two or more Matthew places. |
| O7 | Compressed | ep. | The Matthew place is shorter than the source place, in words. |
| O8 | Expanded | ep. (the converse) | The Matthew place is longer than the source place, in words. |
| O9 | Numbers or series added | ep. | |
| O10 | Numbers kept | ep. | |
| O11 | Numbers dropped | ep. | |
| O12 | Persons added | ep. | |
| O13 | Proper names added | ep. | |
| O14 | Source's names kept | ep. | |
| O15 | Scope widened | ep. | For example, a nation becomes the earth. |
| O16 | Scope narrowed | ep. | For example, a nation becomes one family or one child. |
| O17 | Open turn | S.6 | The source is invoked and reversed in the open ("you have heard … but I say"). |

O7 and O8 split the single episodes row "target shorter than source". That row counted compression only, and the expanding transforms (ruling 2026-11-26) need their own count.

## 2. Measures (one value per row)

| # | Measure | Values |
|---|---|---|
| M1 | Order kept | Computed per source block: rank correlation of source order against Matthew order (S.7). Not coded per row. |
| M2 | Stems shared | A count of lemmas, on the transform-tolerant lemmas (merciful → giving mercy), not surface stems. S.7's five-letter stems are redone. |
| M3 | Source's judgment | kept / reversed / none |
| M4 | Source named | formula / named without formula / not named |
| M5 | Voice at source | the figure's own voice / a prophet or narrator / another speaker |
| M6 | Voice in Matthew | Jesus's speech / narration / another speaker |

## 3. What the row supplies (one value per row; the function axis)

| # | Function | What it covers |
|---|---|---|
| F1 | Speech of the figure | sayings and discourse |
| F2 | Cast | persons, followers, companions, adversaries as persons |
| F3 | Circumstance | place, ruler, date, institution of state, the land |
| F4 | Practice | rite, meal, order of a community, rule, discipline |
| F5 | Fulfilment and authority | what is said to be fulfilled, the warrant |
| F6 | Offices of the figure | titles and roles: shepherd, judge, priest, Logos, Son of Man |
| F7 | Plot event | something that happens and moves the story |

## 4. Sources

- **Septuagint, named:** Matthew's formula citations.
- **Septuagint, tacit:** coded apart from the named citations, since S.7 shows the two behave differently.
- **Revelation:** the ledger, 158 rows.
- **Philo:** coded only where it comes through a place Revelation holds (ruling 2026-11-27). Coded as a joint row with Revelation, never alone.
- **The letters:** the sealed pairs of section E.
- **Josephus:** the sealed pairs of section J. Josephus is read as a source, never as a control (ruling 2026-11-27).
- **The Dead Sea Scrolls:** the two sealed lists, 37 + 26 rows.
- **Thomas:** coded on the same scheme as a second book written at the same verses (section T). Kept out of the source totals.
- **Calibration, not Matthew:** the ten episodes of Revelation from the prophets (EPISODES.md §2), coded on this scheme, so that Revelation's own handling of a source sits in the same table.

## 5. The prediction, to be sealed before coding

The prediction is a table of source against function: the share of each source's rows expected in each function, with the expected direction of M4–M6. It is written, hashed and timestamped as `PREDICTION.sealed.md` before any row is coded.

The prediction as stated in the plan (2026-11-30), to be put in numbers at sealing:

- Revelation supplies F1 and F6, in the figure's voice, never named.
- The letters supply F2.
- Josephus supplies F3.
- The scrolls supply F4.
- The Septuagint supplies F5 when named, and F7 and F6 when tacit.
- Philo through Revelation supplies F6.

What would count against it is a source whose rows spread evenly across the functions, or two sources with the same profile.

## 6. Coding procedure

1. One coder (this session) codes every row on §1–§3 from the seated texts: Nestle 1904, Swete, Cohn–Wendland, Niese, the ETCBC scrolls through the Septuagint–Hebrew bridge. The output is `rows.coded.json`, one record per row with its ledger or seal id.
2. A blind second reader codes a random 20 per cent, stratified by source. The reader is given the two places and the definitions, but neither the prediction nor the source totals. Agreement is reported per operation (Cohen's κ), and operations below 0.6 are reported as unstable, not dropped.
3. The table is source × (O, M, F), with counts and shares.
4. The table is checked against the sealed prediction. The result is written into this file as a record, whatever it shows.

## 7. Inventory to be filled at coding

| Source | Rows | Record |
|---|---|---|
| Septuagint, named | | S rows plus EPISODES Matthew-from-prophets 1–10 |
| Septuagint, tacit | | S rows; 2BG.4 list |
| Revelation | 158 | map/ledger.md |
| Philo with Revelation | | the places fixed by In the Midst of the Seven (#1758) |
| The letters | | section E sealed pairs |
| Josephus | | section J sealed pairs |
| The scrolls | 63 | dss/rows_sealed.py, dss/rows2_sealed.py |
| Thomas (sibling) | | section T sealed pairs |
| Revelation from the prophets (calibration) | 10 | EPISODES.md §2 |

## 8. Result of the first coding (2026-11-30, recorded under §3 and §6.4)

The test was run by `test.py` on the codes in `codes.py`, after `test.py` checked the seal's hash. Full figures are in `result.json`.

**What was coded.**
- 366 rows: every row that held under its own record's rule.
- 45 rows left out:
  - 38 failed their sealed check: letters 3, Josephus 6, scrolls 10, Septuagint 19 (5 named, 14 tacit).
  - The scrolls' 5 example rows, read before sealing.
  - 1 scrolls row marked "counted apart" in its record.
  - 1 Philo row graded weak.
- One coder, not blind. A coding note, written before the first row was coded, is at the head of `codes.py`.
- This round coded function (F) and the reversal measure (M3) by hand.
- The voice and speech measures (M5, M6) were not hand-coded. They were read from the speaker maps of `speaker/z1.py`, written before the earlier count.
- Owed:
  - M2 (lemmas shared), on one lemma instrument for every source.
  - The operations O1–O17.
  - The blind second reader.

**Function shares, observed (per cent of the source's rows).**

| Source | n | F1 speech | F2 cast | F3 circumstance | F4 practice | F5 fulfilment | F6 offices | F7 event | Modal (predicted) |
|---|---|---|---|---|---|---|---|---|---|
| Septuagint, named | 37 | 0 | 0 | 0 | 24.3 | 67.6 | 8.1 | 0 | F5 (F5) ✓ |
| Septuagint, tacit | 29 | 44.8 | 3.4 | 0 | 10.3 | 0 | 13.8 | 27.6 | F1 (F7) ✗ |
| Revelation | 158 | 61.4 | 3.2 | 1.3 | 2.5 | 1.3 | 7.6 | 22.8 | F1 (F1) ✓ |
| Philo, with Revelation | 9 | 66.7 | 0 | 0 | 0 | 0 | 22.2 | 11.1 | F1 (F6) ✗ |
| The letters | 49 | 69.4 | 2.0 | 0 | 12.2 | 0 | 8.2 | 8.2 | F1 (F1) ✓ |
| Josephus | 32 | 18.8 | 18.8 | 34.4 | 6.2 | 3.1 | 0 | 18.8 | F3 (F3) ✓ |
| The scrolls | 52 | 40.4 | 3.8 | 0 | 32.7 | 5.8 | 13.5 | 3.8 | F1 (F4) ✗ |

**The rule.**
- Modal function matched for 4 of 7 sources (5 needed to hold).
- The table rejects one common profile: chi-square 386.9, permutation p = 0.0001 over 10,000 draws.
- No two sources predicted to differ are within 0.15.

**Verdict: PARTIAL.** It does not hold, because the modal match is 4 and the rule needs 5. It does not fail, because the match is above 3, the profiles differ, and no predicted pair converges.

**The misses, as they stand.**
- *The scrolls.* Speech comes first (40.4) and practice second (32.7). Practice is still higher in the scrolls than in any other source; the next is the named Septuagint at 24.3, which comes from the antitheses.
- *The tacit Septuagint.* Speech (44.8) comes before event (27.6).
- *Philo with Revelation.* Speech (66.7) comes before offices (22.2), on 9 rows.

In all three misses the observed mode is speech. Speech is also the mode for Revelation and the letters. Matthew is about 60 per cent Jesus's speech on the map used, so what any source supplies tends to land in speech. This is recorded as an observation about F1, not as a reason to re-score. Under §3, the rule as sealed is the result.

**The letters' second function.** The letters were predicted to supply cast second (35 per cent). They supply cast in 2.0 per cent of their rows; their second function is practice (12.2). The letters' material is speech. That supports v2.1's finding that it concentrates in the discourses, and goes against section E's heading ("give the teacher a cast").

**Measures against their sealed ranges (§2 of the prediction).**

| Measure | Source | Observed | Sealed range | In range? |
|---|---|---|---|---|
| M4 named | every source | as predicted | as predicted | yes |
| M5 figure's voice at source | Revelation | 27.8 | 20–35 | yes |
| M5 figure's voice at source | all others | 0 | as predicted | yes |
| M6 Jesus's speech in Matthew | Revelation | 71.5 | ≥ 60 | yes |
| M6 | Philo | 66.7 | ≥ 50 | yes |
| M6 | letters | 87.8 | ≥ 60 | yes |
| M6 | Septuagint, named | 67.6 | ≤ 30 | no |
| M6 | Septuagint, tacit | 65.5 | 30–60 | no |
| M6 | Josephus | 40.6 | ≤ 20 | no |
| M6 | scrolls | 75.0 | 30–60 | no |
| M3 reversed | Septuagint, named | 10.8 | ≤ 5 | no |
| M3 reversed | all others | within | as predicted | yes |
| M2 | all sources | not run | — | owed |

Notes on the out-of-range measures:
- *Named Septuagint, M6.* Many of the formula citations are spoken by Jesus ("it is written", "have you not read").
- *Named Septuagint, M3.* The antitheses reverse the law they cite, and they are formula citations.
- *Josephus, M6.* Over a third of its rows land in speech.
