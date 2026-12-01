# Is adjacency the default at γάρ? Design, sealed before the run (2026-11-30)

Question (the author, 23:40): "i question whether adjacency is always the default at gar."
The reviews of He Was Seen v0.1 (DeepSeek, ChatGPT) assume that a zero subject defaults to the nearest preceding noun, and that the
person-reading of Irenaeus 5.30.3 must override that default. This tests the assumption on Greek whose referents were annotated by others.

Data. MACULA Greek, Nestle 1904, TSV (macula-greek commit 8423afe47b9e8f24b7772e808af45c7159a6fe7e). For each word: class, morph,
person, number, case, mood, and `subjref` (for a verb with no expressed subject, the xml:id of the word the annotators take as its
subject) and `referent` (for a pronoun, its antecedent). Annotated without reference to this question.

Population. Every finite verb (mood indicative, subjunctive, optative or imperative), third person, that has a `subjref`, whose clause
contains γάρ before the verb. The clause is the run of words after the last punctuation mark (. , · ; ) before the verb; γάρ must be in
it. The γάρ-clause's own words are excluded from the candidates.

Candidates, read from the words before the γάρ-clause back to the previous full stop, high stop or question mark (. · ;):
- ADJ: the nearest preceding noun or pronoun (class noun or pronoun, any case) whose number agrees with the verb (a singular verb
  takes a singular noun or a neuter plural; a plural verb a plural noun).
- PREV: the subject of the nearest preceding finite verb in that span: its `subjref` if it has one, otherwise the nearest nominative noun
  or pronoun before it in its own clause.
Identity is by entity: a pronoun with a `referent` stands for its referent; two words are the same entity if they are the same word,
one is the other's referent, or they share a referent. A word whose lemma equals another's (proper names) counts as the same entity.

Outcome for each case: the `subjref` entity is ADJ, PREV, both (ADJ is PREV), or other.

The configuration of Irenaeus 5.30.3 (C): ADJ is not in the nominative, and ADJ is not the same entity as PREV.

Prediction (the author's question, put as a falsifiable claim): in C, the zero subject of a γάρ-clause takes PREV more often than ADJ.
Reported alongside, not predicted: the same counts for all cases, and for the same configuration in clauses with δέ and καί instead
of γάρ, as controls.

Limits fixed now: one corpus (the New Testament), one annotation (MACULA), a mechanical clause boundary and a mechanical candidate rule;
the cases in C are listed with references so any reader can check them.
