#!/usr/bin/env python3
"""Build the v1.4 working draft of #1758 (EA-MIDST-01), In the Midst of the Seven, transformed in place.
Draft only: nothing is deposited. Source: data/deposits/AXN-0C67.md (v1.3). Output: drafts/EA-MIDST-01-v1.4-draft-2026-12-21.md.
Every insertion is made at an anchor that must occur exactly once in the v1.3 body."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "data/deposits/AXN-0C67.md").read_text(encoding="utf-8")
body = src[src.index("\n# In the Midst") + 1:]

def once(anchor):
    n = body.count(anchor)
    assert n == 1, (anchor[:60], n)
def after(anchor, text):
    global body; once(anchor); body = body.replace(anchor, anchor + text, 1)
def before(anchor, text):
    global body; once(anchor); body = body.replace(anchor, text + anchor, 1)
def replace(old, new):
    global body; once(old); body = body.replace(old, new, 1)

# --- version lines -------------------------------------------------------------------------------------------
body = body.replace("(EA-MIDST-01 v1.3)", "(EA-MIDST-01 v1.4, working draft)", 1)
body = body.replace("EA-MIDST-01 v1.3 · ", "EA-MIDST-01 v1.4 (working draft, 2026-12-21; not deposited) · ", 1)

# --- 9.5a: Philo's order, as Philo gives it --------------------------------------------------------------------
after("""below "στίλβοντα, φωσφόρον, τὴν ἀέρος γείτονα σελήνην.\"""", """
9.5a. The order as Philo gives it, whole (Her. 224): "τρεῖς μὲν ὑπὲρ αὐτὸν καὶ μετ’ αὐτὸν τοὺς ἴσους εἶναι λέγοντες, ὑπὲρ αὐτὸν μὲν φαίνοντα, φαέθοντα, πυρόεντα, εἶθ’ ἥλιον, μετ’ αὐτὸν δὲ στίλβοντα, φωσφόρον, τὴν ἀέρος γείτονα σελήνην." By the Greek planet names: Saturn (Φαίνων), Jupiter (Φαέθων), Mars (Πυρόεις), the Sun, Mercury (Στίλβων), Venus (Φωσφόρος), the Moon. Two things in the sentence bear on what follows. Below the Sun, Philo puts Mercury before Venus; the Chaldean order of the astrological handbooks puts Venus before Mercury. The Sun is fourth from either end on both. And one planet is given a place and not only a name: the Moon is "τὴν ἀέρος γείτονα", the neighbour of the air, the last of the heavenly lights before the lower element.""")

# --- 11.5b: corrected on Philo's own order ---------------------------------------------------------------------
after("Read down the fourth column: 6, 7; 3, 5; 1, 2; 4. Each pair descends; the pairs climb; the middle closes.", """

11.5b, corrected in v1.4. This section calls the Chaldean order "the order of Philo's lampstand". It is not quite: Philo's own order, at Her. 224 (9.5a), sets Mercury fifth and Venus sixth, where the Chaldean sets Venus fifth and Mercury sixth. On Philo's order the figure does not hold. Mercury and the Moon (Ephesus, Smyrna) stand at 5 and 7, with Venus between; Mars and Venus (Pergamum, Thyatira) stand at 3 and 6. Of the three pairs only the highest (Saturn, Jupiter) stays adjacent. The figure stands as what it is, the governing mapping (#1101) read against the Chaldean order; it is not a figure of Philo's text. The Sun's place is the same on both orders: fourth, the middle. The governing mapping gives it to the seventh letter. Where the text of the letters itself puts its marks is measured next (11.6).""")

# --- 11.6–11.8, before Part II §12 ----------------------------------------------------------------------------
before("## 12. The Ginza", """11.6. The middle, marked. Measured on the Greek New Testament, Nestle 1904 (#1502), letter by letter (2:1–7, 2:8–11, 2:12–17, 2:18–29, 3:1–6, 3:7–13, 3:14–22). The fourth letter, Thyatira, is marked three ways, and no other letter is marked by any of them.

(a) The title. "Τάδε λέγει ὁ Υἱὸς τοῦ Θεοῦ" (2:18). The phrase occurs once in the book. Each sender clause gives one attribute of the one "ἐν μέσῳ τῶν λυχνιῶν" (1:13; 11.1). Thyatira's other two are the vision's: the eyes "ὡς φλόγα πυρός" and the feet "ὅμοιοι χαλκολιβάνῳ" (1:14–15). The vision brings that figure in as "ἐν μέσῳ τῶν λυχνιῶν ὅμοιον υἱὸν ἀνθρώπου" (1:13), in the midst of the lampstands, one like a son of man. The one in the midst is called Son of God once, and it is at the middle station.

(b) The length. In words of the Nestle text: Ephesus 147, Smyrna 98, Pergamum 147, Thyatira 230, Sardis 142, Philadelphia 194, Laodicea 187. The middle letter is the longest, by 36 words over the next.

(c) The turn. In the first three letters the call to hear comes before the promise to the one who conquers; from the fourth to the seventh it comes after.

| Letter | Station | Words | Closing order |
|---|---|---|---|
| 1 | Ephesus | 147 | hear, then the promise |
| 2 | Smyrna | 98 | hear, then the promise |
| 3 | Pergamum | 147 | hear, then the promise |
| 4 | Thyatira | 230 | the promise, then hear |
| 5 | Sardis | 142 | the promise, then hear |
| 6 | Philadelphia | 194 | the promise, then hear |
| 7 | Laodicea | 187 | the promise, then hear |

What the marks do and do not match in Philo. Philo's middle is a member alone between two threes: the dividing Logos "ἕβδομον … μέσον αὐτὸν ἱδρυμένον" (Her. 215), and among the planets "ὁ μέσος τῶν ἑπτά, ἥλιος" (222). The title and the length single the fourth letter out alone, as Philo's middle is single. The turn does not: it groups the fourth with what follows, three and then four. That grouping is the Songs' (11.7). Philo also gives the Logos the name the fourth letter bears: "τὸν ὀρθὸν αὑτοῦ λόγον καὶ πρωτόγονον υἱόν" (Agr. 51). That the book's one Son of God stands where Philo's middle stands is a joining of two seated facts, and the joining is the reading's (0.4).

11.7. The turn at four, in the Songs of the Sabbath Sacrifice. The cycle of blessings in the Sixth Song, 4Q403 1 i 10–29, in the Abegg–Bowley–Cook transcription seated with the Dead Sea Scrolls (EA-CORPORA-02/01). Seven chief princes bless in turn. Each blessing is given "בשבעה דברי פלא", with seven words of wonder, and the seven words are named and counted, not given. The first three princes close plainly: the first "פל[א וברך לידו]עי עולמ[י]ם" (11), the second "נ[פלאות׳ו לכול ]טהורי עולמים" (13), the third "וברך לכול [נועד]י צדק [בשבעה ד]ברי פלא" (16). From the fourth to the seventh, each closing blessing carries one more element, a ל phrase giving its end: the fourth, "אמ[ת׳ו בשבע]ה דברי צדק לרחמי [כ]ב[וד׳ו ]" (18), for the mercies of his glory; the fifth, "בשבעה [דב]רי הוד" and "[ל]הודי [פלא ]" (20–21); the sixth, "בשבעה דבר[י ]פלא ל[מ]שוב ר[חמי ]חסדי׳ו" (23); the seventh, "בשב[עה דב]רי פלא למגני עוז" (25) and "בשבעה ד[ברי פלא ל]שלום עולמים" (26). Square brackets are the transcription's restorations: the added phrase is partly restored at the fourth and the fifth, clear at the sixth, and clear at the seventh in its first phrase ("למגני עוז"), with the ל of its second restored. Three, then four: the same division as the closing order of Revelation 2–3 (11.6c).

The observation is reported in Mizrahi 2018 (16.8), which is declared here and not read; it is checked here on the seated transcription, and the Revelation half is measured on the Nestle text (11.6). Two differences are on the face of the texts. In the Songs seven speakers bless, and the words of their blessings are counted and withheld; in the Apocalypse one speaker, named seven ways from one vision, speaks to seven, and the words are given. The Songs' turn at four adds an end to the blessing; the Apocalypse's turn at four moves the call to hear to the close of each letter, so that from the middle on, each letter ends on the hearer.

11.8. Philo's order, run straight. 11.5a asks for an assignment fixed from outside the archive. Philo's own order (9.5a) is one, and it is the order of the treatise this paper reads. Run through the letters in their order, outermost first, it gives a second assignment beside the governing mapping (#1101). It does not replace it; the two are set side by side for the test. Five fields as in 11.4 are not repeated; what is new is the planet and what the text supplies for it.

- Ephesus, Saturn. The speaker "ὁ κρατῶν τοὺς ἑπτὰ ἀστέρας ἐν τῇ δεξιᾷ αὐτοῦ" (2:1), the outermost sphere that holds the six within it. The promise, to eat "ἐκ τοῦ ξύλου τῆς ζωῆς, ὅ ἐστιν ἐν τῷ Παραδείσῳ τοῦ Θεοῦ" (2:7), and Hesiod's first race, "οἳ μὲν ἐπὶ Κρόνου ἦσαν, ὅτʼ οὐρανῷ ἐμβασίλευεν" (Works and Days 111). The demand, "μνημόνευε οὖν πόθεν πέπτωκες" (2:5). Moderate: the holding of the seven is the text's; Kronos is the planet's lore.
- Smyrna, Jupiter. The crown of life (2:10). Weak: a crown belongs to every victor as well as to the king of the gods.
- Pergamum, Mars. As in 11.4: the sword, the killing, the war. The one station on which both assignments agree; strong.
- Thyatira, the Sun. The middle, marked three ways (11.6). The speaker's eyes and feet are those of the figure whose face is "ὡς ὁ ἥλιος φαίνει ἐν τῇ δυνάμει αὐτοῦ" (1:16). The morning star is given by the speaker (2:28), and the speaker is "ὁ ἀστὴρ ὁ λαμπρός, ὁ πρωϊνός" (22:16). The governing mapping reads the same features (πορνεία, the bed, the morning star) as the station's own Venus; on Philo's order they are the station's fault and the Sun's gift. Strong on the marks; the Venus reading of the features stands as its rival.
- Sardis, Mercury. 11.5a already names the alternative: "ἥξω ὡς κλέπτης" (3:3), Hermes as god of thieves. With it, "ὄνομα ἔχεις ὅτι ζῇς, καὶ νεκρὸς εἶ" (3:1), and the few in white who "περιπατήσουσιν μετ’ ἐμοῦ" (3:4): Hermes who leads the dead. Moderate to strong.
- Philadelphia, Venus. "ἐγὼ ἠγάπησά σε" (3:9), the one use of ἀγαπάω in the seven letters (the next letter has φιλέω, 3:19). Moderate.
- Laodicea, the Moon. "χλιαρὸς" (3:16), a word found nowhere else in the New Testament, between "οὔτε ψυχρὸς … οὔτε ζεστός" (3:15): the neighbour of the air (9.5a), between the fire above and the cold below. "Πλούσιός εἰμι … καὶ οὐκ οἶδας ὅτι σὺ εἶ … πτωχὸς καὶ τυφλὸς καὶ γυμνός" (3:17): a light that claims what is not its own. The counsel is to buy from the speaker "χρυσίον πεπυρωμένον ἐκ πυρὸς", white garments, and salve for the eyes (3:18), and the promise is to sit with him on his throne (3:21). The features the governing mapping reads as the station's own Sun are, on Philo's order, the speaker's: the Sun counsels the Moon. Strong to moderate.

11.8a. What the two assignments do. On the governing mapping read against the Chaldean order, the Sun closes the seven (11.5b). On Philo's own order the Sun stands at the middle, where the text's three marks fall (11.6). The two agree on Pergamum only. On Philo's order the solar features belong to the speaker throughout, and move from station to speaker at Thyatira and Laodicea. The grades, on the present reading: governing mapping, three strong (Pergamum, Thyatira, Laodicea, 11.5); Philo's order, two strong (Pergamum; Thyatira, on the marks), two moderate to strong (Sardis, Laodicea), two moderate (Ephesus, Philadelphia), one weak (Smyrna). Neither is the test. The constraint test of 11.5a now has a third measure: an order fixed by Philo's text, not by the mapping or by the letters, run against the road the cities give. Which order governs is the author's to rule; v1.4 records both.

""")

# --- 16.8: Mizrahi ---------------------------------------------------------------------------------------------
before("# Part V. The result", """16.8. (v1.4) Noam Mizrahi, "The Poetics of Angelic Discourse: Revelation 2–3 and the Songs of the Sabbath Sacrifice," Journal for the Study of the New Testament 41.1 (2018), 107–123. Declared; not read here (not openly available). As it was reported to the archive (a ChatGPT search supplied by the author, 2026-12-21), it compares the seven letters with the cycle of blessings of the Sixth Song and finds the turn at the fourth strophe. That turn is checked here on the seated 4Q403 (11.7), and the corresponding turn in Revelation 2–3 is measured on the Nestle text (11.6). Mizrahi does not work with Philo, and the paper's planetary readings owe nothing to him; the convergence at four is reached from a different body of evidence.

""")

# --- 17.1, 17.2 ------------------------------------------------------------------------------------------------
replace("""(s) Wolfson's statement that Philo never called the Logos an angel is not borne out by Conf. 146, Her. 205 and Leg. 3.177 (16.5b).""",
"""(s) Wolfson's statement that Philo never called the Logos an angel is not borne out by Conf. 146, Her. 205 and Leg. 3.177 (16.5b). (t) Philo's own planetary order puts Mercury before Venus, and on it the paired figure of 11.5b does not hold; the figure is the mapping read against the Chaldean order (9.5a, 11.5b). (u) The fourth letter is marked three ways: the book's one "Son of God", the longest letter, and the turn of the closing order (11.6). (v) The cycle of blessings in 4Q403 1 i turns at its fourth prince, three and then four, as the closing order of Revelation 2–3 does (11.7).""")
after("17.2. Not established: ", """which of the two assignments, the governing mapping or Philo's order run straight, governs the stations (11.8a); """)

# --- 19.14 and sources -----------------------------------------------------------------------------------------
before("## Sources", """19.14. Version 1.4, working draft (2026-12-21; not deposited). The occasion: a ChatGPT search supplied by the author on 2026-12-21, setting Mizrahi's comparison of Revelation 2–3 with the Sabbath Songs beside this paper, with the claim that the fourth position is where the operation changes and that this is the place Philo gives the dividing Logos. Checked before anything was written. Adopted, on the seated texts: the turn at the fourth prince in 4Q403 1 i 10–29 (11.7); the turn of the closing order at the fourth letter, with two further marks the search did not give, the one Son of God and the length (11.6). Corrected: the claim as put, that the fourth is "the position Philo assigns to the dividing Logos"; Philo's Logos is the middle of three, one and three, and the turn is three and four (11.6). Found in the checking, and raised in place: 11.5b called the Chaldean order Philo's; Philo's own order puts Mercury before Venus (9.5a, 11.5b). Added: Philo's order run straight as a second assignment beside the governing mapping, for the author's ruling (11.8, 11.8a). Not adopted: the search's table assigning Venus to Thyatira from Philo; Venus is the governing mapping's, not Philo's.

""")
replace("Seated texts: Philo, Opera, ed. Cohn–Wendland (#1505; First1KGreek);",
        "Seated texts: Philo, Opera, ed. Cohn–Wendland (#1505; First1KGreek); the Dead Sea Scrolls, Abegg–Bowley–Cook electronic transcriptions (ETCBC Text-Fabric; EA-CORPORA-02/01), 4Q403; Hesiod, Works and Days;")
_mz = """Mizrahi, Noam. 2018. "The Poetics of Angelic Discourse: Revelation 2–3 and the Songs of the Sabbath Sacrifice." *Journal for the Study of the New Testament* 41.1: 107–123. https://doi.org/10.1177/0142064X18788982 [declared; not read here]

"""
_tail = body[body.index("## Sources"):]
_nxt = [m for m in re.finditer(r"(?m)^([A-Z][A-Za-zÀ-ž'’\- ]+), ", _tail) if m.group(1) > "Mizrahi"][0]
body = body[:body.index("## Sources")] + _tail[:_nxt.start()] + _mz + _tail[_nxt.start():]

out = ROOT / "drafts/EA-MIDST-01-v1.4-draft-2026-12-21.md"
out.write_text(body, encoding="utf-8")
print(out.name, len(body.split()), "words (v1.3:", len(src[src.index("\n# In the Midst"):].split()), ")")
