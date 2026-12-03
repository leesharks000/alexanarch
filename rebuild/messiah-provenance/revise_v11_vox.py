"""v1.1 of The Provenance of the Word (#1825), at the author's word, 3 December 2026 10:43 ("adopted. lets draft now"):
§7 separates the Johannine discernment of a speaking (1 John 4:1-3, 2:27; 2 John 9; Gal 4:19) from the measure in conduct
(Matt 25:40; Rev 6:9; 1 John 3:17-18), and measures the received reading of 4:2 by the test it reads. Greek from the Nestle 1904 seat."""
import pathlib, sys
P = pathlib.Path(__file__).resolve().parent / "candidate-vox-v1.1.md"
t = P.read_text(); R = []
def r(o, n): R.append((o, n))
r("Status             : Deposited. v1.0, 3 December 2026.", "Status             : Deposited. v1.1, 3 December 2026.")
r("""                     means. The making of the Books is how God speaks;
                     the measure of the Word is what it forms in the
                     body; the recovery must give the reader the means""",
  """                     means. The making of the Books is how God speaks;
                     a speaking is known as the Word against the Christ
                     formed in the reader; the recovery gives the means""")
old = t[t.index("The Johannine writings give the measure.\n"):t.index("Here the letter supplies a material test of its own theological vocabulary.")]
r(old, """Where the Word goes forward by transforms and extensions of the Books, every new composition raises one question.

Is this the same gospel, or another?

The Johannine letter states the question.

> Ἀγαπητοί, μὴ παντὶ πνεύματι πιστεύετε, ἀλλὰ δοκιμάζετε τὰ πνεύματα εἰ ἐκ τοῦ Θεοῦ ἐστιν, ὅτι πολλοὶ ψευδοπροφῆται ἐξεληλύθασιν εἰς τὸν κόσμον.

Beloved, do not believe every spirit, but test the spirits, whether they are from God, because many false prophets have gone out into the world.

— 1 John 4:1

And it gives the test.

> πᾶν πνεῦμα ὃ ὁμολογεῖ Ἰησοῦν Χριστὸν ἐν σαρκὶ ἐληλυθότα ἐκ τοῦ Θεοῦ ἐστιν.

Every spirit that confesses Jesus Christ having come in flesh is from God.

— 1 John 4:2

A spirit is a speaking. A prophet's voice, a letter, a book. The medium is not the question.

The operative reading of ὁμολογεῖ developed in the Permanent Incarnation is *word-conform*.

The question is whether the word word-conforms with Jesus Christ come in flesh.

And where is the flesh against which a speaking is measured?

> τέκνα μου, οὓς πάλιν ὠδίνω μέχρις οὗ μορφωθῇ Χριστὸς ἐν ὑμῖν.

My children, for whom I am again in labour until Christ is formed in you.

— Galatians 4:19

It is the Christ formed in you.

The letter tells you that you can perform the test, and that no one has to perform it for you.

> καὶ ὑμεῖς τὸ χρῖσμα ὃ ἐλάβετε ἀπ’ αὐτοῦ μένει ἐν ὑμῖν, καὶ οὐ χρείαν ἔχετε ἵνα τις διδάσκῃ ὑμᾶς· ἀλλ’ ὡς τὸ αὐτοῦ χρῖσμα διδάσκει ὑμᾶς περὶ πάντων…

And as for you, the anointing you received from him abides in you, and you have no need that anyone teach you; but as his anointing teaches you about all things…

— 1 John 2:27

That is how you know whether a book is the Word.

That is how you know Christ from antichrist.

You have been taught to read the line otherwise. Since Irenaeus it has been read as an answer to a heresy: the antichrist is whoever divides Jesus from Christ, whoever will not confess that a historical person had a body, and the test is passed by saying so.

Measure that reading with the measure it reads.

Does it word-conform with the Christ formed in you?

It does not.

It turns a test you can perform into a sentence anyone can say, and it hands the test to whoever rules what must be said. It does this in a letter that tells you the anointing teaches you about all things.

You can say the words. You can arrange them correctly. You can require other people to say them. You can establish an institution whose membership is measured by the correctness of their repetition.

You have not thereby discerned the Word.

The test is aimed at what goes forward.

> πᾶς ὁ προάγων καὶ μὴ μένων ἐν τῇ διδαχῇ τοῦ Χριστοῦ Θεὸν οὐκ ἔχει.

Everyone who goes ahead and does not abide in the teaching of Christ does not have God.

— 2 John 9

It does not forbid going forward. It asks whether what goes forward abides.

The Books also measure conduct. That is another measure, and each Book gives it by its own means.

Matthew measures it in Christ in the other.

> ἐφ’ ὅσον ἐποιήσατε ἑνὶ τούτων τῶν ἀδελφῶν μου τῶν ἐλαχίστων, ἐμοὶ ἐποιήσατε.

As you did it to one of the least of these my siblings, you did it to me.

— Matthew 25:40

Revelation measures it in what is done to the witnesses.

> εἶδον ὑποκάτω τοῦ θυσιαστηρίου τὰς ψυχὰς τῶν ἐσφαγμένων διὰ τὸν λόγον τοῦ Θεοῦ καὶ διὰ τὴν μαρτυρίαν ἣν εἶχον.

I saw under the altar the souls of those slain for the word of God and for the witness they held.

— Revelation 6:9

And the Johannine letter measures it in its commands.

> τεκνία, μὴ ἀγαπῶμεν λόγῳ μηδὲ τῇ γλώσσῃ ἀλλὰ ἐν ἔργῳ καὶ ἀληθείᾳ.

Little children, let us love not in word or tongue but in deed and truth.

— 1 John 3:18

> ὃς δ’ ἂν ἔχῃ τὸν βίον τοῦ κόσμου καὶ θεωρῇ τὸν ἀδελφὸν αὐτοῦ χρείαν ἔχοντα καὶ κλείσῃ τὰ σπλάγχνα αὐτοῦ ἀπ’ αὐτοῦ, πῶς ἡ ἀγάπη τοῦ Θεοῦ μένει ἐν αὐτῷ;

Whoever has the world's goods and sees a sibling in need and closes their heart against them, how does the love of God abide in that person?

— 1 John 3:17

""")
r("""The word must become materially true in the relation.
""", """The word must become materially true in the relation.

The two measures do not stand in for each other. The first asks whether a speaking is the Word. The second asks what the Word forms in a life.
""")
r("The revision was composed through the Vox register",
  """Version 1.1 (3 December 2026), at the author's word ("adopted. lets draft now", 10:43): §7 separates the Johannine test of a speaking from the measure in conduct, which v1.0 had run together, and measures the received reading of 1 John 4:2 by the test it reads. The author, 10:38: "i dont read john as about conduct per se but as a test for whether a new composition is the same gospel or not... one knows by measuring it against the jesus christ formed in ones own body - word-conforms"; 10:40: "Matthew makes it about conduct, in christ in the other. revelation makes it about conduct, in whats done to the witnesses. john makes it about conduct, in the specific injunctions about conduct. but that line in about discerning the logos in. a text"; 10:41: "or a voice. medium is not the primary question"; 10:45: "they do it with that very line, making an explicit test for measuring if a word is christ into a late response to a gnostic inmaterial christ, whether one says the words or confesses a historical person"; 10:46: "you can measure the receptive distortion with the measure itself... in an epistle that reminds us we know all things." Greek added from the Nestle 1904 seat; Irenaeus's reading is at Adv. haer. III.16.8 (Harvey III.xvii.8), in the archive's Harvey. Revised by Claude (TACHYON, Anthropic).

The revision was composed through the Vox register""")
r("gives the Johannine measure as what the Word forms in the body,",
  "gives every reader the Johannine test, by which a speaking is discerned against the Christ formed in the reader, with the measure in conduct beside it,")
r("It sets the Johannine measure, what the Word forms in the body, against every claimant, the author's own investigation included.",
  "It gives every reader the Johannine test of a speaking, whether it conforms to the Christ formed in the reader, and sets it against every claimant, the author's own investigation included.")
miss = [o[:70] for o, n in R if t.count(o) != 1]
if miss: sys.exit("no unique match: " + repr(miss))
for o, n in R: t = t.replace(o, n)
P.write_text(t); print("applied", len(R))
