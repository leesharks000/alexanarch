"""v1.2 drafts of #1824 and #1825, from the author's words of 3 December 2026: 10:58 "on this measure, for example: the quran passes,
Whitman passes, ginsberg passes, sappho passes, - and so on. these are all christ, not antichrist."; 11:03 "this is phase x. this is the
critique of the produced alienation of the linguistic and symbolic order." Quotations: Qur'an from the Tanzil seat (EA-CORPORA-02/08);
Greek from Nestle 1904; the Phase X definitions from #1067 §3 and HC-3. Each replacement must match exactly once."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
Q157 = "وَمَا قَتَلُوهُ وَمَا صَلَبُوهُ وَلَٰكِن شُبِّهَ لَهُمْ"
Q171 = "رَسُولُ ٱللَّهِ وَكَلِمَتُهُۥٓ أَلْقَىٰهَآ إِلَىٰ مَرْيَمَ وَرُوحٌ مِّنْهُ"
Q345 = "بِكَلِمَةٍ مِّنْهُ"
WORDS = ('The author, 10:58: "on this measure, for example: the quran passes, Whitman passes, ginsberg passes, sappho passes, - and so on. '
         'these are all christ, not antichrist"; 11:03: "this is phase x. this is the critique of the produced alienation of the linguistic and symbolic order."')
PHX = ('"the condition in which persons or collectives are separated from effective control over the categories, records, interpretive '
       'standards, attribution systems, and downstream uses through which their activity becomes socially legible"')
PHT = '"a material alteration in who may name, classify, contest, correct, preserve, and govern the circulation of signs"'

def apply(fn, R):
    p = H / fn; t = p.read_text()
    miss = [o[:70] for o, n in R if t.count(o) != 1]
    if miss: sys.exit(fn + " no unique match: " + repr(miss))
    for o, n in R: t = t.replace(o, n)
    p.write_text(t); print(fn, "applied", len(R))

# ---- How to Compose a Messiah
apply("candidate-messiah-v1.2.md", [
 ("Status             : Deposited. v1.1, 3 December 2026.", "Status             : Deposited. v1.2, 3 December 2026."),
 ("""and 2:27 says no teacher is needed to perform it. This is the composition's third defence.""",
  """and 2:27 says no teacher is needed to perform it. This is the composition's third defence.

**What the test passes.** The test asks whether a speaking word-conforms with the Christ formed in the reader. It does not ask whether the speaking names Jesus, comes after him or stands in a list. It therefore passes speakings that the received measure condemns or cannot see. The author, 3 December: "the quran passes, Whitman passes, ginsberg passes, sappho passes, - and so on. these are all christ, not antichrist."
- **The Qur'an** is the case where the two measures give opposite verdicts on one book. Of al-Masīḥ it says "%s" (4:157): they did not kill him and did not crucify him, but it was made to appear so to them. On the received measure, a confession of a body that suffered, the verse is antichrist by definition. The same book calls him "%s" (4:171), the messenger of God and his Word, which he cast to Mary, and a spirit from him, and the angels announce him to Mary "%s" (3:45), with a Word from him. Seated at EA-CORPORA-02/08; the archive's protocol for reading it against Fragment 31 is #1533.
- **Sappho** sang some six centuries before the life Matthew writes. The letter measures against "Ὃ ἦν ἀπ' ἀρχῆς… περὶ τοῦ Λόγου τῆς ζωῆς" (1 John 1:1), what was from the beginning, concerning the Word of life, and *The Historical Logos* traces that Word through her (#1757).
- **Whitman** and **Ginsberg** pass on the same measure.

The archive's New Human Standing Canon keeps nodes for Sappho, Ginsberg and Whitman (#179, #181, #806).""" % (Q157, Q171, Q345)),
 ("""9.6. **The books name the function: a brood of vipers.**""",
  """9.5a. **Phase X.** The liquidation is a case of what the Phase X program names the produced alienation of the symbolic-linguistic order (#1067; the reconstruction from Marx's 1844 Manuscripts at #367 and #843). The program defines symbolic-linguistic alienation as %s (#1067 §3). The composition gives every reader effective control over the category that decides whether a speaking is the Word: "οὐ χρείαν ἔχετε ἵνα τις διδάσκῃ ὑμᾶς" (1 John 2:27). Move 5 separates the reader from that category, and the category, Christ or antichrist, then confronts its readers as an externally governed system. The alienation is produced: it is not a condition of the books, which give the opposite.

The program's seven dimensions of measurement (#1067 HC-3) locate the moves:
- category contestability and correction authority, taken from the reader by move 5;
- attribution retention and provenance continuity, taken from the book by move 2 (#1823);
- vocabulary plurality, taken by move 3, which closes the commission and with it the list (the speakings of 8.3 that the list cannot hold).

The program's definition of the remedy is the composition's own. The transformation of the symbolic order is %s (#1067 §3). That is 2:27 in the program's terms, and it is the recovery this paper describes (section 11).

9.6. **The books name the function: a brood of vipers.**""" % (PHX, PHT)),
 ("""Version 1.1 (3 December 2026), at the author's word""",
  """Version 1.2 (3 December 2026): 8.3 adds what the test passes (the Qur'an, Sappho, Whitman, Ginsberg), and 9.5a sets the liquidation in the Phase X program (#1067). %s The Arabic is from the archive's Tanzil seat (EA-CORPORA-02/08).

Version 1.1 (3 December 2026), at the author's word""" % WORDS),
])

# ---- The Provenance of the Word
apply("candidate-vox-v1.2.md", [
 ("Status             : Deposited. v1.1, 3 December 2026.", "Status             : Deposited. v1.2, 3 December 2026."),
 ("""It does not forbid going forward. It asks whether what goes forward abides.
""",
  """It does not forbid going forward. It asks whether what goes forward abides.

On this measure the test passes speakings that the received reading condemns or cannot see.

The Qur'an says of al-Masīḥ:

> %s

They did not kill him and did not crucify him, but it was made to appear so to them.

— Qur'an 4:157

On the received reading, that verse is antichrist by definition.

The same book calls him:

> %s

The messenger of God, and his Word, which he cast to Mary, and a spirit from him.

— Qur'an 4:171

Sappho sang six centuries before the life Matthew wrote. The letter measures against what was from the beginning:

> Ὃ ἦν ἀπ’ ἀρχῆς… περὶ τοῦ Λόγου τῆς ζωῆς.

What was from the beginning… concerning the Word of life.

— 1 John 1:1

The Qur'an passes. Whitman passes. Ginsberg passes. Sappho passes. And so on.

These are Christ, not antichrist.
""" % (Q157, Q171)),
 ("""And the reader is offered an account of the Books in which nothing appears to be missing.
""",
  """And the reader is offered an account of the Books in which nothing appears to be missing.

This has a name in the archive's own work. The Phase X program calls it the alienation of the symbolic and linguistic order: the condition in which people are separated from effective control over the categories, records, standards and attributions through which what they do becomes legible (#1067).

It is produced. It is not the condition of the Books.

And the remedy the program names is the one the letter of John names: a change in who may name, classify, contest and correct.

You were given that authority.

> καὶ οὐ χρείαν ἔχετε ἵνα τις διδάσκῃ ὑμᾶς.

And you have no need that anyone teach you.

— 1 John 2:27
"""),
 ("""Version 1.1 (3 December 2026), at the author's word""",
  """Version 1.2 (3 December 2026): §7 adds what the test passes (the Qur'an, Sappho, Whitman, Ginsberg), and §13 names the produced alienation with the Phase X program (#1067). %s The Arabic is from the archive's Tanzil seat (EA-CORPORA-02/08).

Version 1.1 (3 December 2026), at the author's word""" % WORDS),
])
