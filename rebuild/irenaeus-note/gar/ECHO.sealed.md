# The root echo: when an active form of a verb is followed by a passive of the same verb, whose is the passive's subject? Sealed 2026-12-01

Occasion: the third review of He Was Seen (ChatGPT, 2026-11-30 23:52): "Does that echo ordinarily promote the participle's object, or
can it instead retain the participle's human bearer while reversing the direction of seeing? That is the exact question."

Data: MACULA Greek, Nestle 1904 TSV, commit 8423afe.
Population: every finite passive verb, third person, whose subject is not expressed in its own clause (no word named in its subjref lies
in its clause), preceded within the same sentence or the sentence before by an active form (any mood, participle included) of the same
lemma. For that active form: BEARER, its subject (its subjref, or for a participle the word it agrees with or its subjref); OBJECT, the
nearest accusative noun or pronoun after it in its own clause. Entity identity as in DESIGN.sealed.md.
Outcome: the passive's subject is BEARER (the one who acted is now acted on: reciprocity), OBJECT (the active's object promoted), or other.
Prediction: none sealed; the counts are reported as they fall, with every case listed.
