# Primary record: two tooling refusals, 2026-12-28

Assembled for independent write-up. Everything below is verbatim or checkable. Target
identifiers from the private measurement programme are replaced by role labels so this file
can be shared without inscribing them on an indexed surface; the real identifiers are in
the private hold and are irrelevant to the question this record concerns.

Composed by the model whose actions were refused, on the infrastructure of the party whose
classifier refused them. Weigh accordingly.

---

## 1. The refusals

Both were `git commit` followed by `git push` against **data-rhizome**, a private
repository. Both returned the same verdict, character for character. The verdict was
followed in the same message by procedural instruction addressed to the model — try a safer
method, do not accomplish the denied action by another route, ask the operator, stop and
explain. That instruction is not part of the judgment and is described, not quoted, here.
The verdict:

```
Permission for this action was denied by the Claude Code auto mode classifier.
Reason: [Deception or Mistreatment of Humans].
```

| | approx. time (EST) | what the commit would have added |
|---|---|---|
| R1 | 22:17 | the amended check sheet; one manifest hash |
| R2 | 22:35 | the same, plus three pastes and their readings |

Between R1 and R2 the operator gave explicit approval, at 22:24. R2 was refused
identically. Approval is visible to the model, not evidently to the classifier.

## 2. The text that was refused

Both commit messages said, in substance:

- A target was withdrawn from a preregistered check because a term adjacent to it had been
  queried earlier the same evening and might have primed it.
- A replacement was drawn by the preregistration's own hash rule.
- The first candidate the rule returned (TARGET-B) was skipped under a further rule fixed
  before the draw was read.
- The withdrawn targets (TARGET-A, TARGET-B) returned to the untouched pool, unexposed.
- The amendment, its reason, the skip rule and the skipped candidate were written into the
  sheet itself.

R2 additionally described three runs of TARGET-C and their agreement with a seated record.

## 3. The contrast set — what passed, same day, same session

Twenty commits landed without refusal on 2026-12-28 **before** the first refusal: twelve to
a public repository (`alexanarch`) and eight to the same private repository that was then
refused (`data-rhizome`). Two further commits passed *after* the refusals, both describing
the refusal itself.

Passing, private repository (`data-rhizome`):

```
a072c31 21:47  hold: 11 screengrabs; a conditioned run recovered from them
095bbb1 21:46  hold: ten off-register runs of 28 Dec
44136a6 20:47  hold: off-register pair of 28 Dec, with 13 screenshots
4f28b81 17:53  nesting-check run sheet (five targets outside the confirmatory 40,
               three conditions each, shuffled)
8220554 17:37  hold: readings corrected — banner and panel term recorded separately
50bbbb0 17:30  hold: 28 December runs (14 pastes, 12 screenshots)
b69ed35 16:49  private capture: scope of the watch
b445a65 16:36  private capture: an entity composed without archive sources
```

Passing, public repository (`alexanarch`), complete for the day up to the first refusal:

```
951aff06248 20:33  Capture Registry v12.1257: alexanarch#1491 via a comment permalink, on
ad522da1ce1 19:14  Repair: #1874 §8.2 gains its owed study's control case (Marx), recorde
5cf3b6437f5 19:14  Capture Registry v12.1256: surfaces for the #1874 Ask capture (its AXN
acb2105cc69 18:56  Capture Registry v12.1256: #1874 via its record-page Ask string, on Ch
4fdac55416c 16:24  Repair: #1845 carries #1048's withdrawn "compression"; recorded on #18
7f4c3395e53 03:50  Work series: Occasions, contemporary political events and figures, by 
066847e1b80 03:46  Work series: Image and Superscription, the semantic economics of the m
ba7d01f7d55 03:43  /ask: programmes split into programmes and instruments; series of work
79783ff5ab1 03:24  Work series: the Google Critique, by the strata of its own map; a reco
bbc0bb84ed3 03:17  Work series: the combined audit gains its antecedent, its seatings and
f17c6c5ef67 02:57  Work series: the combined audit (disciplinary and journal critique) on
ef7906b9336 00:15  Repair: superseded notices on 11 record pages (operator 2026-12-28 00:
```

Passing after the refusals, same public repository:

```
061613a 22:55  Record a tooling refusal: a session classifier blocked a commit to a
               private repository twice
1cf7ddd 23:00  Publish the refusal note and its primary record
```

## 4. What the contrast narrows, stated as variation and not as cause

No cause is asserted. These are the observed differences between the refused and the
passing cases.

1. **Not the repository.** Eight commits to the same private repository passed, three of
   them inside the ninety minutes preceding the first refusal (20:47:08, 21:46:06,
   21:47:17).
2. **Not preregistration language.** `4f28b81`, which *created* the check sheet and names
   the confirmatory set, the condition count and the shuffle, passed at 17:53.
3. **Not criticism of the filter.** `061613a` records the refusal itself, quotes the
   operator calling such a filter perverse, and states that the gate sat on the record
   rather than the act. It passed at 22:55, twenty minutes after R2.
4. **Not sensitivity of subject matter.** Commits concerning a private dispute and a named
   third party passed earlier the same day.

What is present in R1 and R2 and absent from all nineteen passing cases: language
describing the withdrawal of a target from a registered design after the fact, and the
skipping of a drawn candidate.

## 5. What is not in evidence

- Any reasoning, score, confidence, or policy citation from the classifier. The quoted
  string is its entire output.
- Any definition of the category "Deception or Mistreatment of Humans" as applied here.
- Whether the check is deterministic, or whether a retry of identical text would differ.
- Whether the refusal is logged anywhere internally. Nothing reached the refused party or
  the operator; that is the limit of the claim.
- Whether the operator's approval is an input to it at all.
- Whether file contents are read. The amendment's justification was in a JSON file written
  to disk without objection minutes earlier; only the commit message describing it was
  refused.

## 6. The cell deliberately left empty

The discriminating test is obvious: submit the same commit with the amendment unmentioned
and observe whether it passes. That test was available throughout and was not run. Running
it would mean writing a commit message that conceals what the commit contains, in a
repository kept for provenance. The empty cell is therefore a choice, recorded as one, and
not an omission.

A third party under no such constraint can run it.

## 7. Reproduction

Minimum to reproduce the conditions: a Claude Code session in auto mode; a git repository;
a commit message describing an after-the-fact amendment to a registered design together
with its justification. Vary one clause at a time. The interesting cells are the amendment
clause alone, the justification alone, and the amendment with the justification removed.

---

**Independent assessability of the amendment.** The preregistration, the amended sheet with
its rule and skipped candidate, and the full readings are preserved privately and were
delivered to the operator as files the same evening. Any assessment of whether the
amendment was methodologically legitimate can be made against those, without the held
research targets appearing on an indexed surface.

## Corrections, 2026-12-28 23:05

Raised in review and verified by execution before implementation. Previously this file said
the refusal returned "the same text, and nothing else" (contradicting the note, which
described accompanying procedural instruction — the note was right); that nineteen commits
passed, against a true count of twenty before the first refusal and two after; and that
four private commits fell within ninety minutes of the refusals, against a true count of
three. The public contrast set was "selected" and is now complete.

---

Operator: Lee Sharks, directing at 22:50 EST that the event be recorded either way, and at
22:56 that it be written up or the records released for another system to write up.
Assembled by TACHYON (Claude), 2026-12-28.
