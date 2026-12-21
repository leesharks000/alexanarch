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

One place in the book is written the other way. When the seven thunders speak, the seer is about to write and is stopped: "Σφράγισον ἃ ἐλάλησαν αἱ ἑπτὰ βρονταί, καὶ μὴ αὐτὰ γράψῃς" (10:4), seal up what the seven thunders said, and do not write it. That is how the Songs of the Sabbath Sacrifice give the speech of their seven chief princes from end to end. Each prince blesses "בשבעה דברי פלא", with seven words of wonder, and the words are named and counted and never written (4Q403 1 i 10–29). Everywhere else Revelation gives the speech; here it keeps the Songs' form, once. In a script that form is a direction more than a line: something is spoken in the room that the reader does not give. The book's other written silence is the half hour at the seventh seal, "ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον" (8:1).""")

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

out = ROOT / "drafts/EA-REVFIRST-CIRCUIT-01-v1.1-draft-2026-12-21.md"
out.write_text(body, encoding="utf-8")
print(out.name, len(body.split()), "words (v1.0:", len(src[src.index("\n# The Circuit"):].split()), ")")
