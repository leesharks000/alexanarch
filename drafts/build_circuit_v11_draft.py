#!/usr/bin/env python3
"""Build the v1.1 working draft of #1856 (EA-REVFIRST-CIRCUIT-01), The Circuit, transformed in place.
Draft only: nothing is deposited. Source: data/deposits/AXN-0E3A.md (v1.0). Output: drafts/EA-REVFIRST-CIRCUIT-01-v1.1-draft-2026-12-21.md.
Every insertion is made at an anchor that must occur exactly once in the v1.0 body."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "data/deposits/AXN-0E3A.md").read_text(encoding="utf-8")
body = src[src.index("\n# The Circuit") + 1:]

def once(a):
    n = body.count(a); assert n == 1, (a[:60], n)
def after(a, t):
    global body; once(a); body = body.replace(a, a + t, 1)
def replace(a, t):
    global body; once(a); body = body.replace(a, t, 1)

replace("v1.0, 16 December 2026 · CC BY 4.0*", "v1.1, working draft, 21 December 2026, not deposited (v1.0, 16 December 2026) · CC BY 4.0*")

# §1: the one place the book is written the other way
after("which is the keeping τηρεῖν names and 22:18 enforces.", """

One place in the book is written the other way. When the seven thunders speak, the seer is about to write and is stopped: "Σφράγισον ἃ ἐλάλησαν αἱ ἑπτὰ βρονταί, καὶ μὴ αὐτὰ γράψῃς" (10:4), seal up what the seven thunders said, and do not write it. That is how the Songs of the Sabbath Sacrifice give the speech of their seven chief princes from end to end. Each prince blesses "בשבעה דברי פלא", with seven words of wonder, and the words are named and counted and never written (4Q403 1 i 10–29). The book withholds words elsewhere too: the new song that no one could learn but the hundred and forty-four thousand (14:3), and the names written that no one knows but the one who has them (2:17; 19:12). What 10:4 alone has is the prohibition, on a sevenfold utterance that is heard, about to be written, and forbidden to be written. In a script that is a direction more than a line. The thunders sound in the room, "ἐλάλησαν αἱ ἑπτὰ βρονταὶ τὰς ἑαυτῶν φωνάς" (10:3), they spoke their own voices, and the reader does not give their words. Sound without words is not silence. The book's silence is the half hour at the seventh seal, "ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον" (8:1).""")

# §2: the end of the Therapeutae's night, and the same hour at Qumran and among the Essenes
after("where Moses led the men and Miriam the women (87).", """

Philo goes on to the end of the night (89). They keep it up "ἄχρι πρωΐας", until morning, more awake than when they came. Then "τάς τε ὄψεις καὶ ὅλον τὸ σῶμα πρὸς τὴν ἕω στάντες, ἐπὰν θεάσωνται τὸν ἥλιον ἀνίσχοντα, τὰς χεῖρας ἀνατείναντες εἰς οὐρανὸν εὐημερίαν καὶ ἀλήθειαν ἐπεύχονται καὶ ὀξυωπίαν λογισμοῦ": standing with their faces and their whole bodies to the east, when they see the sun rising, they lift their hands to heaven and pray for a good day, for truth, and for sharpness of sight in their reasoning. It is their daily prayer made the night's last act. At every dawn they ask "φωτὸς οὐρανίου τὴν διάνοιαν αὐτῶν ἀναπλησθῆναι" (27), that their minds be filled with heavenly light. And the night is counted in sevens: they gather "δι’ ἑπτὰ ἑβδομάδων" (65), after seven weeks, honouring the seven.

The same hour is kept by the Essenes, as Josephus gives them: "πρὶν γὰρ ἀνασχεῖν τὸν ἥλιον οὐδὲν φθέγγονται τῶν βεβήλων, πατρίους δέ τινας εἰς αὐτὸν εὐχὰς ὥσπερ ἱκετεύοντες ἀνατεῖλαι" (War 2.128), before the sun rises they utter nothing profane, but certain ancestral prayers to it, as though begging it to rise. And the rule of the community at Qumran gives a third of every night to the book: "והרבים ישקודו ביחד את שלישית כול לילות השנה לקרוא בספר ולדרוש משפט ולברך ביחד" (1QS VI 7–8), the Many shall keep watch together for a third of all the nights of the year, to read in the book, to seek the ruling, and to bless together; and in the place where ten are, a man is to seek in the law day and night, in turns, one after another (VI 6–7). Reading the book in the night by turns, with exposition and blessing, and meeting the dawn with prayer: a rule and two writers attest it, in three communities.""")

# §6: the book closes where that night ends
after("Turned back to front, the book opens on grace, as the Didache's prayer does.", """

The close of the book falls where that night ends. Its last self-naming before the closing exchange is a star: "ἐγώ εἰμι ἡ ῥίζα καὶ τὸ γένος Δαυείδ, ὁ ἀστὴρ ὁ λαμπρός, ὁ πρωϊνός" (22:16), the bright star of the morning, the one that comes before the sun. Then two voices speak one word, "Καὶ τὸ Πνεῦμα καὶ ἡ νύμφη λέγουσιν Ἔρχου" (22:17), and the hearer is given the same word. Philo's two choirs, of men and of women, become one before their night ends (85), and turn to the rising sun (89). The last of the seven letters counsels what the dawn prayer asks for: "κολλούριον ἐγχρῖσαι τοὺς ὀφθαλμούς σου ἵνα βλέπῃς" (3:18), salve to anoint your eyes that you may see, where the Therapeutae pray for "ὀξυωπίαν λογισμοῦ". The morning star is also what the middle letter promises (2:28). The book takes about an hour and a quarter to read (§1). Given as the last act of a night like Philo's, or before dawn as Pliny's accused met (§10), its closing lines would be spoken at first light, under the star they name. That is a proposal about the setting, on the circuit's model; no source reports it.""")

# §10: the attested list
replace("a Jewish community staging scripture with exposition, answered hymns and antiphonal choirs (Philo, De vita contemplativa 75–88);",
        "a Jewish community staging scripture with exposition, answered hymns and antiphonal choirs through the night, and meeting the dawn with prayer (Philo, De vita contemplativa 75–89, with 27 and 65); the Essenes' prayer before sunrise (Josephus, War 2.128); a third of every night given to reading the book, seeking the ruling and blessing together (1QS VI 6–8); sevenfold speech named and counted but not written (4Q403 1 i 10–29; and once in the book, Rev 10:4);")

# Works cited and version notes
replace("Didache. Text as seated in the Crimson Hexagonal Archive (data/corpora/didache).",
        "The Dead Sea Scrolls. M. G. Abegg, Jr., J. E. Bowley and E. M. Cook, electronic transcriptions (ETCBC Text-Fabric), 1QS and 4Q403. Text as seated (data/corpora/dss, EA-CORPORA-02/01).\n\nDidache. Text as seated in the Crimson Hexagonal Archive (data/corpora/didache).")
after("""The text is v0.7's.""", """

v1.1, working draft, 21 December 2026; not deposited. From an archival dive Lee Sharks asked for on 21 December, after a ChatGPT search on the Dead Sea Scrolls and performance. Added on the seated texts: the end of the Therapeutae's night, the dawn prayer and the seven sevens (De vita contemplativa 89, 27, 65) and the Essenes' hour (War 2.128) in §2, with the Qumran night watch over the book (1QS VI 6–8); the sealed thunders as the one place the book keeps the Sabbath Songs' form of speech counted and not written (Rev 10:4; 4Q403 1 i 10–29) in §1; the book's close at first light under the morning star, offered as a proposal about the setting, in §6; §10's list widened to match. The matching reading of the letters' structure (the turn at the fourth letter, as in the Sixth Song's cycle of blessings) is drafted in In the Midst of the Seven v1.4 (#1758), not here.""")

# --- round 2 (2026-12-21, evening): from ChatGPT's parallel draft, checked on the seated texts ---------------

# §1: the reader and the one who explains (Prob. 81–82), and the elder in the book
after("the circuit proposes that it was done by holding the text whole, to be given again.", """

Philo gives the same cast with one part more, among the Essenes on the seventh day (Prob. 81–82). They come to the places called synagogues and sit by age in ranks, "ὑπὸ πρεσβυτέροις νέοι", the young below the elders, listening. "εἶθ’ εἷς μέν τις τὰς βίβλους ἀναγινώσκει λαβών, ἕτερος δὲ τῶν ἐμπειροτάτων ὅσα μὴ γνώριμα παρελθὼν ἀναδιδάσκει· τὰ γὰρ πλεῖστα διὰ συμβόλων ἀρχαιοτρόπῳ ζηλώσει παρ’ αὐτοῖς φιλοσοφεῖται": then one takes the books and reads, and another of the most experienced comes forward and teaches what is not understood, for most of their philosophy is done through symbols, in the old way. One reader, one who explains, and a room ranked under its elders. Revelation's book of symbols writes that second part into itself. The conventional reading first: the elder who speaks to the seer is the interpreting angel of the apocalypses, as in Zechariah and Daniel, a figure of the vision and not of any room. In the book the part is given to an elder. When no one is found to open the scroll and the seer weeps (5:4), "εἷς ἐκ τῶν πρεσβυτέρων λέγει μοι Μὴ κλαῖε" (5:5), one of the elders says to me, do not weep, and names the Lion who has conquered. At 7:13 "ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων" asks who those in white robes are and where they have come from, and, when the seer gives the question back, answers it (7:14). The speaker glosses his own symbols, "τὸ μυστήριον τῶν ἑπτὰ ἀστέρων" (1:20), and the angel at 17:7 says "ἐγὼ ἐρῶ σοι τὸ μυστήριον τῆς γυναικὸς". In a room of Philo's kind the elder is a part someone plays: the one of the most experienced who comes forward when what has been read is not understood.""")

# §3: the book sealed, eaten, unsealed
after("Prophets and keepers of the book are one company. The keepers are those who hold it to give again.", """

The book tells how a seer comes to hold a book. What the thunders say is sealed (10:4). Then the seer is given a little scroll and told "Λάβε καὶ κατάφαγε αὐτό" (10:9), take it and eat it; it is honey in the mouth and bitter in the belly (10:10); and only then, "Δεῖ σε πάλιν προφητεῦσαι" (10:11). What is eaten is held inside, and what is held is given again. At the end the order of 10:4 is reversed: "Μὴ σφραγίσῃς τοὺς λόγους τῆς προφητείας τοῦ βιβλίου τούτου· ὁ καιρὸς γὰρ ἐγγύς ἐστιν" (22:10), do not seal the words of the prophecy of this book, for the time is near. The rule that follows binds the words of this book, "τῶν λόγων τοῦ βιβλίου τῆς προφητείας ταύτης" (22:19), and no other. It does not forbid further books: the letters, on the circuit's reading, and the generative reading of the Testament (#1842).""")

# §2: the covenant's Amen and the Essenes' road
after("a rule and two writers attest it, in three communities.", """

The same rule gives the room its answer. When the community enters the covenant, the priests and Levites bless and curse, and those who pass into the covenant answer after them: "העוברים בברית אומרים אחרי׳הם אמן אמן" (1QS I 20), those who pass into the covenant say after them, Amen, Amen; again after the blessings and the curses (II 10), and again at the close, "וכול באי הברית יענו ואמרו אחרי׳הם אמן אמן" (II 18). A liturgy with the assembly's line written in, as Revelation writes its Amens (5:14; 19:4). Josephus gives the Essenes a road as well. "Μία δʼ οὐκ ἔστιν αὐτῶν πόλις ἀλλʼ ἐν ἑκάστῃ μετοικοῦσιν πολλοί" (War 2.124): they have no one city, but many settle in each; members arriving from elsewhere find everything open to them as their own, and go in to people they have never seen as to old friends. So they travel carrying nothing, armed against bandits, and in each city one of the order is appointed "κηδεμὼν … τῶν ξένων" (2.125), the carer of strangers, who keeps clothing and provisions for them. A network of rooms in many cities, with a keeper for the travellers in each: the Didache's road (§3) in a Jewish order.""")

# §10: the list, and the score
replace("sevenfold speech named and counted but not written (4Q403 1 i 10–29; and once in the book, Rev 10:4);",
        "sevenfold speech named and counted but not written (4Q403 1 i 10–29; and once in the book, Rev 10:4); one who reads and another who explains, before a room ranked under its elders (Philo, Quod omnis probus 81–82); the assembly's Amen written into the covenant liturgy (1QS I 20; II 10, 18); a network of houses in every city, with a keeper for travelling members (Josephus, War 2.124–125);")
replace("a script given on the road, and the assemblies' answers written down.",
        "a script given on the road, and the assemblies' answers written down. A score, more than a text: written for the voices that give it and for the room that answers.")

# version note
replace("""The matching reading of the letters' structure""",
"""Second round, the same day: a parallel draft by ChatGPT, "The Score of the Testament" (v0.1), supplied by Lee Sharks, checked on the seated texts before use. Adopted: Philo's reader and interpreter among the Essenes (Prob. 81–82) in §1, with the elder who explains in the book (5:5; 7:13–14) and the book's glosses of its own symbols (1:20; 17:7), the elder being a reading the draft did not give; the sequence of the book sealed, eaten and unsealed (10:4, 10:9–11, 22:10), with 22:19 binding this book and no other, in §3; the covenant's Amen (1QS I 20; II 10, 18) and the Essenes' network of houses and travellers (War 2.124–125) in §2; the score, as an image, in §10. Not adopted: the draft as a third paper; its argument is held in this paper and in #1758. Third round, the same day: ChatGPT's review of the three drafts, checked on the seated text. Adopted: §1's claim that the book everywhere else gives the speech is narrowed; the new song (14:3) and the unknown names (2:17; 19:12) are withheld too, and what is the thunders' alone is the prohibition on writing; the thunders are sound without words, kept apart from the silence of 8:1. The matching reading of the letters' structure""")

out = ROOT / "drafts/EA-REVFIRST-CIRCUIT-01-v1.1-draft-2026-12-21.md"
out.write_text(body, encoding="utf-8")
print(out.name, len(body.split()), "words (v1.0:", len(src[src.index("\n# The Circuit"):].split()), ")")
