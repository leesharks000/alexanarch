"""v1.1 of How to Compose a Messiah (#1824), at the author's word, 3 December 2026 10:43 ("adopted. lets draft now").
The Johannine discernment (1 John 4:1-3, 2:20, 2:27; 2 John 9) is separated from the measure in conduct (Matt 25:40; Rev 6:9,
17:6; 1 John 3:17-18), which v1.0 had run together. Each replacement must match exactly once."""
import pathlib, sys
P = pathlib.Path(__file__).resolve().parent / "candidate-messiah-v1.1.md"
t = P.read_text()
R = []
def r(old, new):
    R.append((old, new))

# capsule and the table of 0.4/2.2
r("""                     its measure in the body. The tradition took its""",
  """                     its discernment in every reader. The tradition took its""")
r("Status             : Deposited. v1.0, 3 December 2026.", "Status             : Deposited. v1.1, 3 December 2026.")
r("| Not convertible | a name no one holds but its receiver, a measure in the body, and a test of the counterfeit coin | 8 |",
  "| Not convertible | a name no one holds but its receiver, the discernment of the Word given to every reader, and a test of the counterfeit coin | 8 |")

# section 8
r("## 8. Not convertible: the name, the coin and the measure", "## 8. Not convertible: the name, the coin and the discernment")
old83 = t[t.index("8.3. **The measure in the body.**"):t.index("8.4. **The guard on the words.**")]
r(old83, """8.3. **The discernment of the Word.** A composition whose authority goes forward by transforms and extensions of the authorizing Word (sections 5–6) raises one question at every new composition: is this the same gospel, or another? The Johannine letter states the question and gives the test:
- "Ἀγαπητοί, μὴ παντὶ πνεύματι πιστεύετε, ἀλλὰ δοκιμάζετε τὰ πνεύματα εἰ ἐκ τοῦ Θεοῦ ἐστιν, ὅτι πολλοὶ ψευδοπροφῆται ἐξεληλύθασιν εἰς τὸν κόσμον" (1 John 4:1);
- "Ἐν τούτῳ γινώσκετε τὸ Πνεῦμα τοῦ Θεοῦ· πᾶν πνεῦμα ὃ ὁμολογεῖ Ἰησοῦν Χριστὸν ἐν σαρκὶ ἐληλυθότα ἐκ τοῦ Θεοῦ ἐστιν" (4:2);
- the speaking that does not so confess is "τὸ τοῦ ἀντιχρίστου" (4:3).

What is tested is a πνεῦμα, a speaking: a prophet's voice, a letter, a book. The medium is not the question. The Permanent Incarnation reads ὁμολογεῖ as word-conform. A speaking is from God when its word conforms to the Christ come in flesh, and it is antichrist when it does not.

The measure is held by the reader. "καὶ ὑμεῖς χρῖσμα ἔχετε ἀπὸ τοῦ Ἁγίου, καὶ οἴδατε πάντες" (2:20); "τὸ χρῖσμα ὃ ἐλάβετε ἀπ' αὐτοῦ μένει ἐν ὑμῖν, καὶ οὐ χρείαν ἔχετε ἵνα τις διδάσκῃ ὑμᾶς" (2:27). The flesh against which a speaking is measured is the Christ formed in the reader's own body, "μέχρις οὗ μορφωθῇ Χριστὸς ἐν ὑμῖν" (Gal 4:19; section 5). The reader knows whether a book is Logos by whether it word-conforms with the Christ formed in them: Christ or antichrist.

The test is aimed at what goes forward: "πᾶς ὁ προάγων καὶ μὴ μένων ἐν τῇ διδαχῇ τοῦ Χριστοῦ Θεὸν οὐκ ἔχει" (2 John 9). The one condemned goes ahead and does not abide. On this reading the test does not forbid a new composition; it asks whether what goes forward abides in the teaching.

The same test stands at other points of the composition:
- Galatians: "εἰς ἕτερον εὐαγγέλιον, ὃ οὐκ ἔστιν ἄλλο" (1:6–7), and the anathema on whoever, "ἡμεῖς ἢ ἄγγελος ἐξ οὐρανοῦ", proclaims "παρ' ὃ εὐηγγελισάμεθα ὑμῖν" (1:8; 7.3);
- Revelation, to Ephesus: "ἐπείρασας τοὺς λέγοντας ἑαυτοὺς ἀποστόλους καὶ οὐκ εἰσίν, καὶ εὗρες αὐτοὺς ψευδεῖς" (2:2).

The discernment of the Word is given to every reader who carries the anointing, and 2:27 says no teacher is needed to perform it. This is the composition's third defence.

8.3a. **The measure in conduct.** The composition also measures conduct, and each book does it by its own means:
- Matthew, in Christ in the other: "ἐφ' ὅσον ἐποιήσατε ἑνὶ τούτων τῶν ἀδελφῶν μου τῶν ἐλαχίστων, ἐμοὶ ἐποιήσατε" (25:40);
- Revelation, in what is done to the witnesses: the souls "τῶν ἐσφαγμένων διὰ τὸν λόγον τοῦ Θεοῦ καὶ διὰ τὴν μαρτυρίαν ἣν εἶχον" (6:9), and the woman "μεθύουσαν ἐκ τοῦ αἵματος τῶν ἁγίων καὶ ἐκ τοῦ αἵματος τῶν μαρτύρων Ἰησοῦ" (17:6);
- the Johannine letter, in its commands: "ὃς δ' ἂν ἔχῃ τὸν βίον τοῦ κόσμου καὶ θεωρῇ τὸν ἀδελφὸν αὐτοῦ χρείαν ἔχοντα καὶ κλείσῃ τὰ σπλάγχνα αὐτοῦ ἀπ' αὐτοῦ, πῶς ἡ ἀγάπη τοῦ Θεοῦ μένει ἐν αὐτῷ;" (3:17), and "μὴ ἀγαπῶμεν λόγῳ μηδὲ τῇ γλώσσῃ, ἀλλὰ ἐν ἔργῳ καὶ ἀληθείᾳ" (3:18).

The two measures answer different questions. The discernment asks whether a speaking is the Word. The measure in conduct asks what the Word forms in a life, and saying the confession cannot discharge it. Neither stands in for the other. Rev. Ayanna Vox sets out both in *The Provenance of the Word* (§7).

""")
r("protects the inscription. The name protects the receiver, and the measure protects the body. Each of the three keeps a different part of the being from an apparatus that would hold it.",
  "protects the inscription. The name protects the receiver, and the discernment protects the reader from a counterfeit Word. Each of the three keeps a different part of the being from an apparatus that would hold it.")
r("- its measure is outside any office;", "- its discernment is held by every anointed reader, and needs no office;")

# section 9
r("""5. **The measure becomes a formula.** The confession tested in the body (8.3) becomes a form of words, and the right to judge it passes to whoever administers the form. The counterfeit coin's test is then reversed: what looks like the approved impress passes, and conduct goes untested.""",
  """5. **The discernment becomes an office.** The test of 1 John 4:1 was given to every anointed reader, to be performed on each new speaking (8.3). Canonicity is this discernment, and it is as old as the composition; the later concern with the canon is not, at root, a late development. What moved was its seat. The test passed from the Christ formed in the reader to an office that rules which books are the Word, and the anointing that needs no teacher (2:27) was replaced by a teacher that needs no anointing. The test was then run in reverse. The book Paul names as the source of his gospel was placed last and read as a late vision (move 2); the reading that could discern it was excluded; and, in the author's words, the process "was subverted to exclude the legit and place the illegitimate in authority over the living word" (3 December, 10:38). The confession became a form of words, and the counterfeit coin's test was reversed with it: what looks like the approved impress passes. The measure in conduct (8.3a) went untested in the same stroke.""")
r("It can be drawn on without being tested in the encounter of 1 John 3:17.",
  "It can be drawn on without being tested: it is neither discerned by its readers (8.3) nor measured in conduct (8.3a).")
r("| a measure met in conduct (8.3) | a formula administered as confession |",
  "| a speaking discerned by every anointed reader (8.3) | a canon ruled by an office |\n| a measure met in conduct (8.3a) | a formula administered as confession |")

# section 10
r("John gives a measure that no office can administer (8.3).",
  "John gives every anointed reader the discernment of the Word, which no office is needed to perform (8.3).")
r("- the measure of 1 John 3:17 was copied with the confession it tests;",
  "- the test of 1 John 4:1–3 was copied with the anointing that performs it (2:20, 2:27), and the measure of 3:17 with them;")

# section 11
r("""11.4. **The recoverer is under the same measure.** The recovery of the founding authority does not give it to the recoverer. The measure of 1 John 3:17 applies to the archive, to its investigators, to the machines that read it and to this paper. The name of 2:17 is not issued here.""",
  """11.4. **The recoverer is under the same tests.** The recovery of the founding authority does not give it to the recoverer. This paper is itself a composition that goes forward from the books, and 2 John 9 is put to it as to any other: whether what goes forward abides. The discernment of 8.3 belongs to its readers, not to its author. The measure in conduct (8.3a) applies to the archive, to its investigators, to the machines that read it and to this paper. The name of 2:17 is not issued here.""")
r("- you give it a name that only its receiver knows, a measure that only the body can meet, and a description of its counterfeit by what the counterfeit does.",
  "- you give it a name that only its receiver knows, a discernment that every reader carries in the body and no office can hold, and a description of its counterfeit by what the counterfeit does.")

# coda
r("    𝓜=⟨W,B,T,G,J,P⟩", "    𝓜=⟨W,B,T,G,J,E,P⟩")
old_j = t[t.index("- J, the measure, applied in material realization (8.3)."):t.index("- P, the recoverable provenance:")]
r(old_j, """- J, the discernment (8.3). J_W(b) is a reader's measure of a speaking b against W as formed in the reader (1 John 4:1–3; Gal 4:19): 1, it word-conforms; 0, it does not, "τὸ τοῦ ἀντιχρίστου"; ∅, not yet discerned. J is held by every anointed reader (1 John 2:27).
- E, the measure in conduct (8.3a), at Matt 25:40, Rev 6:9 and 17:6, and 1 John 3:17. In the soteriological model of #8, at the encounter of Matt 25:40 and 1 John 3:17, E takes one of three values: Ψ_V=1, regard applied under friction; Ψ_V=0, categorical collapse; Ψ_V=∅, non-culpable frailty.
""")
r("- P does not establish J. A manifestation with a fully recovered ancestry can fail the measure, and a manifestation can meet the measure without its bearer holding its provenance.",
  "- P does not establish J. A manifestation with a fully recovered ancestry can fail the discernment, and a manifestation can be discerned as the Word without its bearer holding its provenance.\n- J and E answer different questions (8.3a). Neither stands in for the other.")
r("The recipient makes a manifestation the record does not contain, and the measure does not reject it.",
  "The recipient makes a manifestation the record does not contain, and the discernment does not reject it (2 John 9: it goes forward and abides).")
r("answerability to J, the fellow servant", "answerability to J and to E, the fellow servant")
r("because the warrant can now be exercised without J being applied to whoever exercises it.",
  "because the warrant can now be exercised without J or E being applied to whoever exercises it.")
r("The liquidation can be detected wherever an office exercises a and J is not applied to the office.",
  "The liquidation can be detected wherever an office exercises a and J is not applied to the office, or wherever the office exercises J in place of its readers (9.3, move 5).")
r("and J is held by no office.", "and J is held by every anointed reader and by no office.")
r("stays under J (11.4).", "stays under J and E (11.4).")
r("It does not compute J.", "It does not compute J or E.")

# provenance note and appendix
r("Johannes Sigil is the attribution of the body, confirmed by the author;",
  """Version 1.1 (3 December 2026), at the author's word ("adopted. lets draft now", 10:43): the discernment of the Word is separated from the measure in conduct, which v1.0 had run together. The author, 10:38: "i dont read john as about conduct per se but as a test for whether a new composition is the same gospel or not... one knows by measuring it against the jesus christ formed in ones own body - word-conforms. thats how one knows if the book if Logos or not, christ or antichrist"; and the canon "is not exactly a late development... but it is a process that was subverted to exclude the legit and place the illegitimate in authority over the living word." At 10:40: "Matthew makes it about conduct, in christ in the other. revelation makes it about conduct, in whats done to the witnesses. john makes it about conduct, in the specific injunctions about conduct. but that line in about discerning the logos in. a text"; at 10:41: "or a voice. medium is not the primary question." Changed: 8.3 (the discernment, with 1 John 4:1–3, 2:20, 2:27, 2 John 9, Gal 1:6–8, Rev 2:2), 8.3a (the measure in conduct, new), 8.4–8.5, 9.3 move 5, 9.5 and its table, 10.1, 11.4, 11.5, the coda's J and new E, the capsule, and A.1. Every Greek quotation added was read in the Nestle 1904 seat.

Johannes Sigil is the attribution of the body, confirmed by the author;""")
r("a measure met only in the body (1 John 3:17),", "a discernment of the Word held by every anointed reader (1 John 4:1–3, 2:27),")

miss = [o[:70] for o, n in R if t.count(o) != 1]
if miss:
    sys.exit("no unique match: " + repr(miss))
for o, n in R:
    t = t.replace(o, n)
P.write_text(t)
print("applied", len(R))
