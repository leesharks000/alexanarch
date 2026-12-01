# Is adjacency the default at γάρ? Design v2, sealed before its run (2026-11-30)

Run 1 (DESIGN.sealed.md, f76ff669…) stands as it fell: in its configuration C, ADJ 16, PREV 16, other 33, prediction not held.
Defect found on reading its 65 cases: MACULA gives `subjref` also when the subject is expressed inside the clause (Matt 24:27 ἀστραπή,
Matt 25:14 ἄνθρωπος, Rom 7:11 ἁμαρτία, Jas 1:11 ἥλιος), so "has a subjref" did not select zero subjects.

The one change: a case is admitted only if no word named in its `subjref` lies inside the γάρ-clause itself (from the clause start to
the next punctuation mark after the verb). That is, the subject is not expressed in its own clause. Everything else in DESIGN.sealed.md
is unchanged: data, candidates, entity identity, configuration C, the prediction (in C, PREV more often than ADJ), the δέ and καί controls.
