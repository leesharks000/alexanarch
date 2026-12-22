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

# 4.4a: the socket marked as the paper's reading
replace("""A reader who knows Zechariah supplies what the citation removes.""", """A reader who knows Zechariah supplies what the citation removes. That the reader fills the place is the paper's reading; the cut is the text's (4.4).""")

# --- version block: the packet describes the draft and names the deposit of record
replace("""This paper is deposit #1758 in the Crimson Hexagonal Archive, EA-MIDST-01 v1.3,""", """This paper is deposit #1758 in the Crimson Hexagonal Archive, EA-MIDST-01 v1.4 (working draft, 2026-12-21, not deposited; the deposit of record is v1.3),""")
replace('"version": "1.3",\n "datePublished": "2026-11-10",\n "dateModified": "2026-12-19",', '"version": "1.4 (working draft; deposit of record 1.3)",\n "datePublished": "2026-11-10",\n "dateModified": "2026-12-21",')
_h = body.index('  {"version": "1.3", "date": "2026-12-19"'); _e = body.index("\n", _h)
body = body[:_e] + ',\n  {"version": "1.4", "date": "2026-12-21", "note": "working draft, not deposited: the marked middle (11.6) with its control on the book’s own sevens; the Sixth Song’s turn at four on 4Q403 (11.7); Philo’s order run straight (9.5a, 11.8); the cult moved (11.9); 11.5 and 11.5b corrected in place; Mizrahi declared (16.8)"}' + body[_e:]
body = body.replace('"spxi:pillarStatus": "v1.2 (', '"spxi:pillarStatus": "v1.4 working draft on v1.3 (', 1)

# --- 9.5a: Philo's order, as Philo gives it --------------------------------------------------------------------
after("""below "στίλβοντα, φωσφόρον, τὴν ἀέρος γείτονα σελήνην.\"""", """
9.5a. The order as Philo gives it, whole (Her. 224): "τρεῖς μὲν ὑπὲρ αὐτὸν καὶ μετ’ αὐτὸν τοὺς ἴσους εἶναι λέγοντες, ὑπὲρ αὐτὸν μὲν φαίνοντα, φαέθοντα, πυρόεντα, εἶθ’ ἥλιον, μετ’ αὐτὸν δὲ στίλβοντα, φωσφόρον, τὴν ἀέρος γείτονα σελήνην." By the Greek planet names: Saturn (Φαίνων), Jupiter (Φαέθων), Mars (Πυρόεις), the Sun, Mercury (Στίλβων), Venus (Φωσφόρος), the Moon. Two things in the sentence bear on what follows. Below the Sun, Philo puts Mercury before Venus; the Chaldean order of the astrological handbooks puts Venus before Mercury. The Sun is fourth from either end on both. And one planet is given a place and not only a name: the Moon is "τὴν ἀέρος γείτονα", the neighbour of the air, the last of the heavenly lights before the lower element.""")

# --- 11.5b: corrected on Philo's own order ---------------------------------------------------------------------
replace("""Read against the Chaldean order, the order of Philo's lampstand with the sun in the middle (Her. 222–224), the circuit has a shape (11.5b).""",
        """Read against the Chaldean order, the circuit has a shape (11.5b); Philo's own order differs from the Chaldean below the Sun (9.5a), and on it the shape does not hold.""")
replace("""It is Philo's lampstand read in pairs, the six about the middle, closing on the seventh that divides (Her. 216–219).""",
        """It recalls Philo's lampstand, the six about a middle (Her. 216–219), but it is not a figure of Philo's text. Philo's own order (Her. 224; 9.5a) sets Mercury fifth and Venus sixth, where the Chaldean sets Venus fifth and Mercury sixth, and on Philo's order the figure does not hold: Mercury and the Moon (Ephesus, Smyrna) stand at 5 and 7, with Venus between; Mars and Venus (Pergamum, Thyatira) stand at 3 and 6; of the three pairs only the highest (Saturn, Jupiter) stays adjacent. The figure is the governing mapping (#1101) read against the Chaldean order.""")
after("""Read down the fourth column: 6, 7; 3, 5; 1, 2; 4. Each pair descends; the pairs climb; the middle closes.""", """ The Sun's place is the same on both orders: fourth, the middle. The governing mapping gives it to the seventh letter. Where the text of the letters itself puts its marks is measured next (11.6).""")

# --- 11.6–11.8, before Part II §12 ----------------------------------------------------------------------------
before("## 12. The Ginza", """11.6. The middle, marked. Measured on the Greek New Testament, Nestle 1904 (#1502), letter by letter (2:1–7, 2:8–11, 2:12–17, 2:18–29, 3:1–6, 3:7–13, 3:14–22). The fourth letter, Thyatira, is marked three ways, and no other letter is marked by any of them.

(a) The title. "Τάδε λέγει ὁ Υἱὸς τοῦ Θεοῦ" (2:18). The phrase occurs once in the book. Each sender clause gives one attribute of the one "ἐν μέσῳ τῶν λυχνιῶν" (1:13; 11.1). Thyatira's other two are the vision's: the eyes "ὡς φλόγα πυρός" and the feet "ὅμοιοι χαλκολιβάνῳ" (1:14–15). The vision brings that figure in as "ἐν μέσῳ τῶν λυχνιῶν ὅμοιον υἱὸν ἀνθρώπου" (1:13), in the midst of the lampstands, one like a son of man. The one in the midst is called Son of God once, and it is at the middle station.

(b) The length. In words of the Nestle text: Ephesus 147, Smyrna 98, Pergamum 147, Thyatira 230, Sardis 142, Philadelphia 194, Laodicea 187. The middle letter is the longest, by 36 words over the next. (Counted on the seat by drafts/midst_letters_count.py, which asserts every figure in this paragraph and the closing order below.)

(c) The turn. In the first three letters the call to hear comes before the promise to the one who conquers; from the fourth to the seventh it comes after. By verse: Ephesus 2:7a then 2:7b; Smyrna 2:11a then 2:11b; Pergamum 2:17a then 2:17b; Thyatira the promise 2:26–28, the call 2:29; Sardis 3:5, 3:6; Philadelphia 3:12, 3:13; Laodicea 3:21, 3:22. Smyrna's crown of life, "δώσω σοι τὸν στέφανον τῆς ζωῆς" (2:10), is a promise inside the letter, to the one faithful unto death, before the call; the promise to the one who conquers is 2:11b, after it.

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

11.7. The turn at four, in the Songs of the Sabbath Sacrifice. The cycle of blessings in the Sixth Song, 4Q403 1 i 10–29, in the Abegg–Bowley–Cook transcription seated with the Dead Sea Scrolls (EA-CORPORA-02/01). Seven chief princes bless in turn. Each blessing is given "בשבעה דברי פלא", with seven words of wonder, and the seven words are named and counted, not given. The first three princes close plainly: the first "פל[א וברך לידו]עי עולמ[י]ם" (11), the second "נ[פלאות׳ו לכול ]טהורי עולמים" (13), the third "וברך לכול [נועד]י צדק [בשבעה ד]ברי פלא" (16). From the fourth to the seventh, each closing blessing carries one more element, a ל phrase giving its end: the fourth, "אמ[ת׳ו בשבע]ה דברי צדק לרחמי [כ]ב[וד׳ו ]" (18), for the mercies of his glory; the fifth, "בשבעה [דב]רי הוד" and "[ל]הודי [פלא ]" (20–21); the sixth, "בשבעה דבר[י ]פלא ל[מ]שוב ר[חמי ]חסדי׳ו" (23); the seventh, "בשב[עה דב]רי פלא למגני עוז" (25) and "בשבעה ד[ברי פלא ל]שלום עולמים" (26). Square brackets are the transcription's restorations: the added phrase is partly restored at the fourth and the fifth, clear at the sixth, and clear at the seventh in its first phrase ("למגני עוז"), with the ל of its second restored. Three, then four: a parallel to the closing order of Revelation 2–3 (11.6c). The parallel is the reading's; it is not offered as a derivation.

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
before("# Part V. The result", """16.8. (v1.4) Noam Mizrahi, "The Poetics of Angelic Discourse: Revelation 2–3 and the Songs of the Sabbath Sacrifice," Journal for the Study of the New Testament 41.1 (2018), 107–123. Declared; not read here (not openly available). ChatGPT, in its review of 21 December, reports that it consulted a full-text reproduction on the web, including the argument at pp. 114–115, and not the publisher's page images; that consultation is ChatGPT's, and it is recorded as its report. The check here is on the seated 4Q403 alone. As it was reported to the archive (a ChatGPT search supplied by the author, 2026-12-21), it compares the seven letters with the cycle of blessings of the Sixth Song and finds the turn at the fourth strophe. That turn is checked here on the seated 4Q403 (11.7), and the corresponding turn in Revelation 2–3 is measured on the Nestle text (11.6). Mizrahi does not work with Philo, and the paper's planetary readings owe nothing to him; the convergence at four is reached from a different body of evidence.

""")

# --- 17.1, 17.2 ------------------------------------------------------------------------------------------------
replace("""(s) Wolfson's statement that Philo never called the Logos an angel is not borne out by Conf. 146, Her. 205 and Leg. 3.177 (16.5b).""",
"""(s) Wolfson's statement that Philo never called the Logos an angel is not borne out by Conf. 146, Her. 205 and Leg. 3.177 (16.5b). (t) Philo's own planetary order puts Mercury before Venus, and on it the paired figure of 11.5b does not hold; the figure is the mapping read against the Chaldean order (9.5a, 11.5b). (u) The fourth letter is marked three ways: the book's one "Son of God", the longest letter, and the turn of the closing order (11.6). (v) The cycle of blessings in 4Q403 1 i turns at its fourth prince, three and then four, as the closing order of Revelation 2–3 does (11.7).""")
after("17.2. Not established: ", """which of the two assignments, the governing mapping or Philo's order run straight, governs the stations (11.8a); """)

# --- 19.14 and sources -----------------------------------------------------------------------------------------
before("## Sources", """19.14. Version 1.4, working draft (2026-12-21; not deposited). The occasion: a ChatGPT search supplied by the author on 2026-12-21, setting Mizrahi's comparison of Revelation 2–3 with the Sabbath Songs beside this paper, with the claim that the fourth position is where the operation changes and that this is the place Philo gives the dividing Logos. Checked before anything was written. Adopted, on the seated texts: the turn at the fourth prince in 4Q403 1 i 10–29 (11.7); the turn of the closing order at the fourth letter, with two further marks the search did not give, the one Son of God and the length (11.6). Corrected: the claim as put, that the fourth is "the position Philo assigns to the dividing Logos"; Philo's Logos is the middle of three, one and three, and the turn is three and four (11.6). Found in the checking, and corrected in place: 11.5 and 11.5b called the Chaldean order Philo's; Philo's own order puts Mercury before Venus (9.5a, 11.5b). The v1.3 text of 11.5 read "Read against the Chaldean order, the order of Philo's lampstand with the sun in the middle (Her. 222–224), the circuit has a shape", and 11.5b "It is Philo's lampstand read in pairs". Added: Philo's order run straight as a second assignment beside the governing mapping, for the author's ruling (11.8, 11.8a). Not adopted: the search's table assigning Venus to Thyatira from Philo; Venus is the governing mapping's, not Philo's.

""")
replace("Seated texts: Philo, Opera, ed. Cohn–Wendland (#1505; First1KGreek);",
        "Seated texts: Philo, Opera, ed. Cohn–Wendland (#1505; First1KGreek); the Dead Sea Scrolls, Abegg–Bowley–Cook electronic transcriptions (ETCBC Text-Fabric; EA-CORPORA-02/01), 4Q403; Hesiod, Works and Days;")
_mz = """Mizrahi, Noam. 2018. "The Poetics of Angelic Discourse: Revelation 2–3 and the Songs of the Sabbath Sacrifice." *Journal for the Study of the New Testament* 41.1: 107–123. https://doi.org/10.1177/0142064X18788982 [declared; not read here]

"""
_tail = body[body.index("## Sources"):]
_nxt = [m for m in re.finditer(r"(?m)^([A-Z][A-Za-zÀ-ž'’\- ]+), ", _tail) if m.group(1) > "Mizrahi"][0]
body = body[:body.index("## Sources")] + _tail[:_nxt.start()] + _mz + _tail[_nxt.start():]

# --- round 2 (2026-12-21, evening): from ChatGPT's parallel draft, checked on the seated texts ---------------

# 11.6a: the conventional reading of the title first, in full (Psalm 2)
replace("""(a) The title. "Τάδε λέγει ὁ Υἱὸς τοῦ Θεοῦ" (2:18). The phrase occurs once in the book. Each sender clause""",
"""(a) The title. "Τάδε λέγει ὁ Υἱὸς τοῦ Θεοῦ" (2:18). The phrase occurs once in the book. The conventional reading first, in full: the letter accounts for its own title, because its promise is Psalm 2. "καὶ ποιμανεῖ αὐτοὺς ἐν ῥάβδῳ σιδηρᾷ" (2:27) is the Psalm's "ποιμανεῖς αὐτοὺς ἐν ῥάβδῳ σιδηρᾷ" (Ps 2:9, Septuagint, Swete), with the potter's vessels broken in both; "δώσω αὐτῷ ἐξουσίαν ἐπὶ τῶν ἐθνῶν" (2:26) answers "δώσω σοι ἔθνη τὴν κληρονομίαν σου" (Ps 2:8); and the speaker gives it "ὡς κἀγὼ εἴληφα παρὰ τοῦ Πατρός μου" (2:28), as the Psalm's king receives the nations from the one who says to him, two verses before, "Υἱός μου εἶ σύ" (Ps 2:7; the seated Swete line reads "⁷ἰός" for Υἱός, a break in the seating). A letter whose promise is the Psalm's rod has the Psalm's Son for its sender. On this reading the title comes with the promise, and its place is wherever the promise was given. What the Psalm does not give is why the promise, and the title with it, stands at the fourth letter; and the length and the turn (b, c) are not the Psalm's. Each sender clause""")

# 11.6: Conf. 146 beside Agr. 51
replace("""Philo also gives the Logos the name the fourth letter bears: "τὸν ὀρθὸν αὑτοῦ λόγον καὶ πρωτόγονον υἱόν" (Agr. 51).""",
"""Philo also gives the Logos the name the fourth letter bears: "τὸν ὀρθὸν αὑτοῦ λόγον καὶ πρωτόγονον υἱόν" (Agr. 51). And in the passage that lists the Logos's names, the one not yet worthy "υἱὸς θεοῦ προσαγορεύεσθαι", to be called son of God, is to be ordered by the firstborn Logos, who is "πολυώνυμον" and is called "ἀρχὴ καὶ ὄνομα θεοῦ καὶ λόγος" (Conf. 146). Two speakers of the letters stand in that passage: the seventh, who is "ἡ ἀρχή" (3:14; 11.5), and the fourth, who has the sonship the passage says is not yet the hearer's, and gives the conqueror what he has received (2:28).""")

# 11.6: control on the book's own sevens
after("""| 7 | Laodicea | 187 | the promise, then hear |""", """

Control, on the book's other sevens. The seals, the trumpets and the bowls were measured on the same text for a division at four. Each divides there, the other way: four, then three. The first four seals are called out by the four living creatures in turn, "ἑνὸς ἐκ τῶν τεσσάρων ζῴων λέγοντος ὡς φωνῇ βροντῆς Ἔρχου" (6:1; 6:3, 5, 7), and the fifth opens on the souls under the altar (6:9). After the fourth trumpet an eagle in mid-heaven sets the remaining three apart as woes, "ἐκ τῶν λοιπῶν φωνῶν τῆς σάλπιγγος τῶν τριῶν ἀγγέλων" (8:13). The first four bowls go where the first four trumpets went, to the earth, the sea, the rivers and springs of waters, and the lights (16:2–8; 8:7–12); the last three go to the beast's throne, the Euphrates and the air (16:10–17). So a division at four is the book's habit, not a mark of the letters alone. What is the letters' alone is its direction, three and then four, which is the Songs' (11.7). One more thing the control turns up: in both sevens that strike the regions of the world, the fourth strikes the sun, "τὸ τρίτον τοῦ ἡλίου καὶ τὸ τρίτον τῆς σελήνης καὶ τὸ τρίτον τῶν ἀστέρων" (8:12), "ἐπὶ τὸν ἥλιον" (16:8). Philo's order puts the Sun fourth (9.5a); the governing mapping puts it seventh (11.5b).""")

# 11.8: the premise stated
replace("""11.8. Philo's order, run straight. 11.5a asks""",
"""11.8. Philo's order, run straight. The premise first. The order in which the letters are addressed and the arrangement of lamps on a lampstand are two objects; the book gives the one and names no lamp's place. The bridge is two keys: the book's, "αἱ λυχνίαι αἱ ἑπτὰ ἑπτὰ ἐκκλησίαι εἰσίν" (1:20), and Philo's, that the lampstand and its seven lamps are a copy of the dance of the seven planets in heaven (Her. 221; 16.2). On the two keys together the address is read as a passage through the lamps, outermost first. Without them it is an order of address and nothing more. A second principle: what is given to a station is the giver's, not the station's. The morning star promised at Thyatira (2:28) is the speaker's, who calls himself that star (22:16); the gift does not by itself make the station Venus, as the salve and the gold counselled at Laodicea (3:18) do not make that station the Sun. 11.5a asks""")

# 11.8a: the book's own fourths
replace("""Which order governs is the author's to rule; v1.4 records both.""",
"""The book's own fourths bear on it: twice the fourth of a seven strikes the sun (11.6, control), where Philo's order puts the Sun. Which order governs is the author's to rule. v1.4 records both and does not rank them equal: the test that would decide between them is owed (11.5a; 17.2).

11.9. The cult moved, not left. Mizrahi, as reported (16.8), sets the Songs' tie to the temple service against the Apocalypse's turn to the struggle of its single hearers. The conventional reading of that difference, in full: the Songs are a liturgy of the heavenly sanctuary for a priestly community, and the Apocalypse is a book of letters to assemblies under pressure, whose conquerors are individuals. The Apocalypse also makes priests, and makes them a people. "ἐποίησεν ἡμᾶς βασιλείαν, ἱερεῖς τῷ Θεῷ καὶ Πατρὶ αὐτοῦ" (1:6); in the new song, "ἐποίησας αὐτοὺς τῷ Θεῷ ἡμῶν βασιλείαν καὶ ἱερεῖς, καὶ βασιλεύσουσιν ἐπὶ τῆς γῆς" (5:10); those of the first resurrection "ἔσονται ἱερεῖς τοῦ Θεοῦ καὶ τοῦ Χριστοῦ" (20:6). The conqueror of the sixth letter is made "στῦλον ἐν τῷ ναῷ τοῦ Θεοῦ μου" and has the name of God and of the city written on him (3:12). At the end there is no temple to see, "ναὸν οὐκ εἶδον ἐν αὐτῇ", because its temple is God and the Lamb (21:22). The one in the midst wears the high priest's robe (1:13; 7a). Philo has two temples, "δύο γάρ, ὡς ἔοικεν, ἱερὰ θεοῦ": the cosmos, whose high priest is the firstborn Logos, and the rational soul, "ἧς ἱερεὺς ὁ πρὸς ἀλήθειαν ἄνθρωπος"; and the robe is given to the high priest "ἵνα συνιερουργῇ καὶ ὁ κόσμος ἀνθρώπῳ καὶ τῷ παντὶ ἄνθρωπος" (Somn. 1.215; the seated line doubles two articles, "ὅδε ὁ ὁ κόσμος" and "ὁ ὁ πρωτόγονος", a defect of the seating). Both of Philo's temples are in the book: the robed one in the midst of the lamps, and the priests made of the hearers. And the last city has none, because its temple is the God who is worshipped there. What Philo keeps in the single soul, the book gives to a people, who reign on the earth.

On the Songs' side: Fletcher-Louis 2017 (read in the accepted version, University of Gloucestershire repository) restates the case of *All the Glory of Adam* (2002; not read here) against Newsom: a human community is in view in Songs I, VI, VIII and XIII, and the references to "priests" are to humans. He reports that Alexander, who rejects much of the case, agrees that human beings receive the angelic blessings of Songs VI and VIII. The Sixth Song's blessings are the cycle of 11.7. On that reading the seven princes bless a human community, as the seven letters go through seven messengers to seven assemblies. He reports too that Newsom read the thirteen Songs as a chiasm whose centre is the seventh, where he holds an ascent to the thirteenth. The Songs' own middle is contested there, and this paper does not use it.""")

# 17.1, 17.2
replace("""(v) The cycle of blessings in 4Q403 1 i turns at its fourth prince, three and then four, as the closing order of Revelation 2–3 does (11.7).""",
"""(v) The cycle of blessings in 4Q403 1 i turns at its fourth prince, three and then four, as the closing order of Revelation 2–3 does (11.7). (w) The book's other three sevens divide at four the other way, four and then three; the fourth trumpet and the fourth bowl strike the sun (11.6, control). (x) The promise at Thyatira is Psalm 2, and the Psalm accounts for the title but not for its place (11.6a). (y) The book makes priests of its hearers and ends without a temple; Philo's two temples, cosmos and soul, are both in it (11.9).""")
after("17.2. Not established: ", """the dedicated test of Philo's order against the governing mapping, sealed before it runs, with the gifts of each letter scored apart from its faults (11.8); that the marks of 11.6 are more than chance: the controls outside the book are owed, the prophetic and apocalyptic sevens of other works and other turns of three and four, and no chance figure is given for the middle until there is a body to compare it with; """)

# 19.14: the second round
replace("""Not adopted: the search's table assigning Venus to Thyatira from Philo; Venus is the governing mapping's, not Philo's.""",
"""Not adopted: the search's table assigning Venus to Thyatira from Philo; Venus is the governing mapping's, not Philo's. Second round, the same day: a parallel draft by ChatGPT, "The Score of the Testament" (v0.1), supplied by the author, checked on the seated texts before use. Adopted: the conventional reading of the title from Psalm 2, stated first (11.6a); Conf. 146 beside Agr. 51 (11.6); the premise of 11.8, that the order of address and the order of the lamps are two objects (11.8); the priesthood of the hearers and the city without a temple, with Somn. 1.215 (11.9); Fletcher-Louis 2017, read before it was cited (11.9); the controls, run on the book's own sevens, and owed outside it (11.6, 17.2). Found in the running of the controls, not given by the draft: the other sevens divide four and three, and twice the fourth strikes the sun (11.6). Recorded as the draft's report and not checked here: that it read Mizrahi's article. Third round, the same day: ChatGPT's review of the three drafts. Adopted: the principle that a gift to a station is the giver's and not the station's (11.8), and the dedicated test of Philo's order, owed (17.2). Recorded as ChatGPT's report: its consultation of a reproduction of Mizrahi's article (16.8). Fourth round, the same day: DeepSeek on the v1.4 draft (its copy was cut off at 13.3, so 13.4–19 were not reviewed). Each point checked. Adopted: the version block made to describe the draft and name the deposit of record; the v1.3 sentences of 11.5 and 11.5b that called the Chaldean order Philo's, corrected in place, with the correction folded into 11.5b and recorded here; the counts of 11.6(b) and the closing order of 11.6(c) asserted by script (drafts/midst_letters_count.py), with the verses given and Smyrna's crown of 2:10 placed; the Songs' turn stated as a parallel (11.7); the two orders recorded and not ranked equal (11.8a); the socket marked as the reading (4.4a).""")

# 11.6: Philo counts the place (Mos. II.103)
after("""and among the planets "ὁ μέσος τῶν ἑπτά, ἥλιος" (222).""", """ In the other treatise that reads the lampstand, Philo counts the place: "ὁ γὰρ ἥλιος, ὥσπερ ἡ λυχνία, μέσος τῶν ἓξ τεταγμένος ἐν τετάρτῃ χώρᾳ φωσφορεῖ τοῖς ὑπεράνω τρισὶ καὶ τοῖς ὑπ’ αὐτὸν ἴσοις, ἁρμοζόμενος τὸ μουσικὸν καὶ θεῖον ὡς ἀληθῶς ὄργανον" (Vit. Mos. II.103): the sun, like the lampstand, set in the middle of the six in the fourth place, gives light to the three above it and the three below, tuning the musical and truly divine instrument. The fourth place is Philo's own word for the middle.""")
replace("""are both in it (11.9).""", """are both in it (11.9). (z) Philo names the sun's place in the lampstand "ἐν τετάρτῃ χώρᾳ", in the fourth place (Vit. Mos. II.103; 11.6).""")
replace("""Found in the running of the controls, not given by the draft:""", """Found in checking the draft's loci: Vit. Mos. II.103, which the draft cites for the harmony, names the sun's place as the fourth (11.6). Found in the running of the controls, not given by the draft:""")

# sources: Fletcher-Louis 2017
after("""WUNT 135. Tübingen: Mohr Siebeck. [reported secondhand; not read]""", """

Fletcher-Louis, Crispin. 2017. "On Angels, Men and Priests (Ben Sira, the Qumran Sabbath Songs and the Yom Kippur Avodah)." In *Gottesdienst und Engel im antiken Judentum und frühen Christentum*. WUNT II. Tübingen: Mohr Siebeck, 141–166. Accepted version: https://eprints.glos.ac.uk/8598/ [read in the accepted version]""")

out = ROOT / "drafts/EA-MIDST-01-v1.4-draft-2026-12-21.md"
out.write_text(body, encoding="utf-8")
print(out.name, len(body.split()), "words (v1.3:", len(src[src.index("\n# In the Midst"):].split()), ")")
