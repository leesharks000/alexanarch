"""The composed objects of the /non row revelation-white-stone (2027-01-01): KO (with its wiki layer: sections with
form, per-sentence links, images), KO_B, P, P_B, the translation groups, the moves of the delta and the kernel choices.
Read by build_row.py. Composed from the ledgers (claims.py), never from the transcript (§4). Equal-terms case
(ρ = extends): one claim space, the field's and the archive's claims ordered together by dependency and genealogy
(§4.1, §4.7). The wiki layer (v0.11 draft §4.14) is presentation: it adds no claim."""

# (head, form) per paragraph group
SENSES = [
 ("The verse and its place", "prose"),
 ("The word ψῆφος", "prose"),
 ("The received readings", "list"),
 ("Whose name, and who knows it", "prose"),
 ("The stone as an inscription", "prose"),
 ("Two token regimes", "prose"),
 ("Revelation 22:18–19", "prose"),
 ("The new name, the heteronym and the archive", "prose"),
 ("Later stones of the name", "list"),
 ("Compositions at the address", "prose"),
]

W = "https://en.wikipedia.org/wiki/"
BG = "https://www.biblegateway.com/verse/en/Revelation%202:17"
L = lambda text, href, title=None: {"text": text, "href": href, **({"title": title} if title else {})}

# (para, text, claims, links)
KO = [
 # 0 The verse and its place
 (0, "The white stone (ψῆφος λευκή) of Revelation 2:17 is the second gift promised to the one who overcomes in the letter to the church at Pergamum: hidden manna, and a white stone on which a new name is written that no one knows except the one who receives it, a stone the archive reads as an inscription whose legibility is constituted in reception.",
  ["F1", "F2", "F24", "D1484-01"],
  [L("Revelation 2:17", BG, "Revelation 2:17 in the English versions (Bible Gateway)"), L("Pergamum", W + "Pergamon", "Pergamon (Wikipedia)"),
   L("hidden manna", W + "Manna", "Manna (Wikipedia)")]),
 (0, "The Greek reads: “Τῷ νικῶντι δώσω αὐτῷ τοῦ μάννα τοῦ κεκρυμμένου, καὶ δώσω αὐτῷ ψῆφον λευκήν, καὶ ἐπὶ τὴν ψῆφον ὄνομα καινὸν γεγραμμένον, ὃ οὐδεὶς οἶδεν εἰ μὴ ὁ λαμβάνων.”",
  ["F1"],
  [L("The Greek reads", "/s/records/1502/", "the Greek New Testament, Nestle 1904, as seated in the archive's originals library (EA-CORPORA-01/04)")]),
 (0, "The English versions render it as the hidden manna, a white stone and a new name known only to its receiver, and one study edition glosses the stone as an unknown cultural image that, with the manna, points to salvation in Christ.",
  ["F2", "F3"],
  [L("The English versions", BG, "Revelation 2:17, all English versions (Bible Gateway)")]),
 (0, "The letter's verses 13–15 are preserved in Papyrus 115, of about 275.",
  ["F27"],
  [L("Papyrus 115", W + "Papyrus_115", "Papyrus 115 (Wikipedia)")]),
 (0, "Modern biblical scholarship reads the book as a message to Christians not to assimilate into Roman imperial culture, and the archive reads the Pergamum letter as the place where the book first states the conflict between two token regimes, before chapter 13 universalizes it.",
  ["F26", "D165-03"],
  [L("the book", W + "Book_of_Revelation", "Book of Revelation (Wikipedia)")]),
 # 1 The word ψῆφος
 (1, "The word ψῆφος literally means a pebble or small stone, and in Athenian courts the pebble vote gave way by the fourth century BCE to official bronze ballots that kept the name.",
  ["F30", "F31"],
  [L("ψῆφος", W + "Psephoi", "Psephoi (Wikipedia)")]),
 (1, "At 2:17 the archive reads it as the juror's pebble, whose colour was the verdict, white to acquit and black to condemn, as when Athena casts the white ψῆφος for Orestes in Aeschylus's Eumenides, and the counting-pebble by which a sum is reckoned.",
  ["D828-03", "D1758-03", "D1592-01"],
  [L("Eumenides", W + "Eumenides", "Eumenides (Wikipedia)")]),
 (1, "In the archive's reading it is the stone in a third sense, neither the mineral nor the gem, a pebble, a counter or a vote, and no coin.",
  ["D1592-01", "D1853-02"], []),
 (1, "Revelation uses the root twice, at the white stone and at 13:18, where the one who has understanding is told to calculate (ψηφισάτω) the number of the beast, and ψηφίζω, to count and to vote with pebbles, shares the stone's root.",
  ["D828-08", "D1862-01"],
  [L("the number of the beast", W + "Number_of_the_beast", "Number of the beast (Wikipedia)")]),
 (1, "The word for white, λευκός, can also mean brilliant or bright, the ground of the readings that take the stone as a translucent gem.",
  ["F17"],
  [L("can also mean brilliant or bright", "https://www.gotquestions.org/white-stone-new-name.html", "GotQuestions.org, 'Why is God going to give us a white stone with a new name?'")]),
 (1, "In Philo's thirty-one seated works the archive counts no white stone and no new name, though every other term of Rev 2:17 and 19:12–13 has a Philonic counterpart in the high-priestly and manna exegesis.",
  ["D1758-01", "D1758-02"],
  [L("Philo", W + "Philo", "Philo of Alexandria (Wikipedia)")]),
 # 2 The received readings (list)
 (2, "Acquittal: in ancient courts jurors voted with stones, black for guilt and white for innocence, and the stone is read as a verdict of not guilty, at once a verdict and an invitation.",
  ["F9", "F18", "F11"],
  [L("a verdict and an invitation", "https://lausanne.org/about/blog/the-white-stone-of-easter", "Michael Oh, 'The White Stone of Easter', Lausanne Movement, 2 April 2026")]),
 (2, "Admission: a white stone gained entry to certain events in Roman times, and white stones were associated with honour, victory and admission to a banquet; the tessera, a token broken between host and guest, is a parallel of function, its Greek name σύμβολον.",
  ["F6", "F10", "D828-05"],
  [L("certain events in Roman times", "https://hermeneutics.stackexchange.com/questions/977/what-is-the-hidden-manna-and-the-white-stone", "Biblical Hermeneutics Stack Exchange, question 977 (2012)")]),
 (2, "Credential: an inscribed stone carried on the body as a credential for divine access, the practice of the Greek Magical Papyri, read at 2:17 as an amulet by Aune and Koester.",
  ["D828-04"],
  [L("Greek Magical Papyri", W + "Greek_Magical_Papyri", "Greek Magical Papyri (Wikipedia)")]),
 (2, "Gem: a gemologist's reading takes the stone as a pure diamond.",
  ["F15"],
  [L("a pure diamond", "https://faithalone.org/blog/looking-at-the-white-stone-from-a-different-angle-revelation-217/", "Ken Yates, 'Looking at the White Stone from a Different Angle (Revelation 2:17)', Grace Evangelical Society, 2020")]),
 (2, "Reward: a reward for faithfulness to the overcoming believers at Pergamos, to be given at the Judgment Seat of Christ, though what the stone will do for the believer is left unknown.",
  ["F13", "F14", "F16"],
  []),
 (2, "Identity: the stone represents purity, acceptance and a new identity, a symbol of who the receiver has become through faithfulness, and the promises to the churches turn on intimacy with the Lord.",
  ["F8", "F19", "F7"],
  [L("a symbol of who the receiver has become", "https://activechristianity.org/the-3rd-extraordinary-promise-hidden-manna-a-white-stone-and-a-new-name", "ActiveChristianity, 'The 3rd extraordinary promise: Hidden manna, a white stone, and a new name'")]),
 (2, "The question as a forum of readers posed it in 2012 is what the hidden manna and the white stone are.",
  ["F5"], []),
 # 3 Whose name, and who knows it
 (3, "The name may be God's or Christ's; one study edition holds it more likely a new name given to the people of God.",
  ["F4"], []),
 (3, "Devotional readings take the name as known only to God and the receiver, given by the one who knows the receiver completely, the testimony of the receiver's spirit.",
  ["F20", "F12"], []),
 (3, "The archive reads the clause ὃ οὐδεὶς οἶδεν εἰ μὴ ὁ λαμβάνων as a verification condition and calls the tradition's treatment of the inscription as purely private, a secret known only to God and the individual, an overstatement.",
  ["D642-02", "D642-03"], []),
 (3, "On that reading the stone is a counter-token whose truth is completed by successful receipt, a credential between giver and receiver whose privacy clause makes the name operative, and semantically non-fungible: its meaning is bound to the event of receipt and cannot become public currency.",
  ["D642-01", "D828-06", "D165-01"], []),
 (3, "In the terms of modern cryptography, which the archive offers as a structural parallel without historical continuity, the stone works as a symmetric confirmation handshake, and the same reading names the token's failure mode, ineffability and privatism.",
  ["D642-05", "D642-06"], []),
 # 4 The stone as an inscription
 (4, "The archive's philological note on inscription as threshold technology takes the received readings together: the white stone gathers acquittal, credential, secret name and durable inscription into one apocalyptic object, in a typology that runs through lyric, ritual, magical, theurgic and apocalyptic genres, from Sappho to the Orphic tablets, the Greek Magical Papyri and the Chaldean Oracles.",
  ["D828-01", "D828-13"],
  [L("Chaldean Oracles", W + "Chaldean_Oracles", "Chaldean Oracles (Wikipedia)")]),
 (4, "The note claims formal convergence and no linear transmission from Sappho to Revelation, holds the Chaldean Oracles a later comparandum, and holds that the reading stands on either dating of the book.",
  ["D828-02", "D828-10", "D828-12"], []),
 (4, "It joins the verse's γεγραμμένον, written, to the μολπὰ γράμμασι ζώοι, let the song live in script, of the fifth stanza of Sappho 31 as the archive reconstructs it, by the shared γράμμα root.",
  ["D828-07"], []),
 (4, "The Ω erratum (#1484) places the stone on its outer ring, marked as hypothesis: an inscription whose legibility is constituted in reception, a text with exactly one reader per instance, a name that is a socket filled uniquely by whoever takes the stone.",
  ["D1484-01", "D1484-02"], []),
 (4, "The outer ring falsifies station by station, and for the tablets and the papyri its verb stays convergence; in the same paper the white stone reverses the fate Sappho's fr. 55 names, no Muses, no inscription, no name.",
  ["D1484-04", "D1484-06", "D1484-05"], []),
 (4, "The stone-lists note reads John's white ψῆφος as carrying a knowledge complete only at the point of reception, and the Historical Logos framework has the inscription canonized in the Apocalypse as the white stone.",
  ["D1592-02", "D1757-01"], []),
 (4, "The archive also reads, as hypothesis, the small hand-held stone that saves as the structural inversion of the white catapult stones, massive and destructive, that Josephus records at the siege of Jerusalem (Jewish War 5.6.3).",
  ["D828-09"],
  [L("Jewish War", W + "The_Jewish_War", "The Jewish War (Wikipedia)")]),
 # 5 Two token regimes
 (5, "The Number of the Superscription (#642) reads the white stone and the beast's name and number as rival token regimes: the beast's a public, calculable checksum of sovereignty tied to image, mark and market access, the stone's an inscribed object of belonging.",
  ["D642-08", "D642-01"], []),
 (5, "The manna and the stone are two gifts on that reading, the manna sustaining and the stone authenticating, and the stone foregrounds no sovereign image, the formulation the Pergamon Counter-Archive (#165) adopts in place of the claim that it bears none.",
  ["D642-04", "D165-02"], []),
 (5, "The Erratum to the Test of the Spirits (#1853) calls the white stone the struck coin, named, and finds the counterfeit in the same letter: the stone is promised at Pergamum to a church rebuked for those who hold the teaching of Balaam (2:14).",
  ["D1853-01", "D1853-03"],
  [L("Balaam", W + "Balaam", "Balaam (Wikipedia)")]),
 # 6 Revelation 22:18–19
 (6, "The book closes on a warning: whoever adds to the words of the prophecy of this book, God will add to them the plagues written in it, and whoever takes away from them, God will take away their share in the tree of life and in the holy city.",
  ["F21", "F22"],
  [L("closes on a warning", W + "Revelation_22", "Revelation 22 (Wikipedia)")]),
 (6, "The Greek reads: “ἐάν τις ἐπιθῇ ἐπ’ αὐτά, ἐπιθήσει ὁ Θεὸς ἐπ’ αὐτὸν τὰς πληγὰς τὰς γεγραμμένας ἐν τῷ βιβλίῳ τούτῳ” and “ἐάν τις ἀφέλῃ ἀπὸ τῶν λόγων τοῦ βιβλίου τῆς προφητείας ταύτης, ἀφελεῖ ὁ Θεὸς τὸ μέρος αὐτοῦ ἀπὸ τοῦ ξύλου τῆς ζωῆς”.",
  ["F21", "F22"],
  [L("The Greek reads", "/s/records/1502/", "the Greek New Testament, Nestle 1904, as seated (EA-CORPORA-01/04)")]),
 (6, "The formula is referred to Deuteronomy 4:2 and Proverbs 30:6, and the Latter-day Saints hold that the warning does not refer to the biblical canon as a whole.",
  ["F23", "F25"],
  [L("Deuteronomy 4:2", "https://www.biblegateway.com/passage/?search=Deuteronomy+4%3A2", "Deuteronomy 4:2 (Bible Gateway)")]),
 (6, "On the Ω erratum's outer ring, as hypothesis, 22:18–19 is the anti-erasure clause become covenant: the sublime's property of being hard to erase (δυσεξάλειπτος, in Longinus 7.3) written as covenant law over the canon's terminal text.",
  ["D1484-03", "D1484-01"], []),
 (6, "The Sharks Ark names the verses the canonical lock, which applies to the text and to any system that runs it.",
  ["D56-01"], []),
 # 7 The new name, the heteronym and the archive
 (7, "The archive reads the new name as the heteronym, the name on the stone, the operative identity within the counter-economy, and the stone as a credential for identity's survival across thresholds.",
  ["D828-11", "D636-01", "D1217-01"],
  [L("heteronym", W + "Heteronym_(literature)", "Heteronym (literature) (Wikipedia)")]),
 (7, "On rung VI of the Revelation First work plan, a hypothesis, the Logos “took flesh not once in Galilee but every time a person receives the white stone and speaks in that name.”",
  ["D1217-02"], []),
 (7, "The archive identifies Pearl and Other Poems (2014) as its own white stone and the Epistle to the Human Diaspora (2015) as its hidden manna, identifications made under the Damascus Dancings imprint; Johannes Sigil reads Pearl through 2:17 as written into Revelation, with no claim that the author intended Pearl to fulfil the verse.",
  ["D165-04", "D43-01", "D43-02"], []),
 (7, "The Number of the Superscription reads the archive in which it is deposited as a white-stone economy.",
  ["D642-07"], []),
 # 8 Later stones of the name (list)
 (8, "In alchemy the white stone (calculus albus) was identified with the calculus candidus of Revelation 2:17 and taken as a symbol of the glory of heaven.",
  ["F28"],
  [L("alchemy", W + "Philosopher%27s_stone", "Philosopher's stone (Wikipedia)")]),
 (8, "In Latter Day Saint scripture, from William Clayton's journal of 1843 (Doctrine and Covenants 130), the white stone becomes a Urim and Thummim to each who receives one.",
  ["F29"],
  [L("Urim and Thummim", W + "Urim_and_Thummim_(Latter_Day_Saints)", "Urim and Thummim (Latter Day Saints) (Wikipedia)")]),
 (8, "EA-NEGONT-01 seats the locus as a row of the archive's negative ontology, from #1484's outer ring.",
  ["D1611-01"], []),
 # 9 Compositions at the address
 (9, "Bare, signed out and incognito on Google's AI Overview on 1 January 2027, the address composed Revelation 2:17 and its received interpretations at grain; the Capture Registry records the stone as an inscription legible in reception as absent and 22:18–19 as not reached: the stone is touched as an inscription read only by its receiver, and not as a question of legibility.",
  ["CAP-1-01", "CAP-1-02", "CAP-1-03"],
  [L("Capture Registry", "https://www.alexanarch.org/captures/revelation-white-stone-bare-aio-20270101/", "the capture's record page")]),
 (9, "At the archive's own strings in June 2026 the compositions carried its readings without their author: at “counter-token” “white stone” the argument was credited to Zenodo as modern scholarship, at “non-fungible name” the coinage to a field, and at “white stone” heteronym the compound stood only on the archive's card.",
  ["CAP-2-01", "CAP-2-02", "CAP-3-01", "CAP-3-02", "CAP-4-01"], []),
 (9, "At the exact title of #1484 in September 2026 the composition treated the paper's title as a hypothetical thesis.",
  ["CAP-5-01"], []),
]

# images (v0.11 draft §4.14): filled by build_row.py from sources/images.json where the Commons file page was read
IMAGE_PLAN = [
 {"file": "Bamberg Apocalypse - To the Church in Pergamum and Thyatira.jpg", "after_para": 0,
  "caption": "The letters to Pergamum and Thyatira in the Bamberg Apocalypse (eleventh century)."},
 {"file": "AGMA Jetons vote.jpg", "after_para": 1,
  "caption": "Bronze ψῆφοι, jurors' ballots from the Athenian Agora, about 300 BCE (Ancient Agora Museum, Athens): the solid peg acquitted, the hollow peg condemned."},
 {"file": "ErasmusText LastPage Rev22 8 21.jpg", "after_para": 6,
  "caption": "Revelation 22:8–21, with the closing warning, on the last page of Erasmus's Greek New Testament (1516)."},
]

# the field-only knowledge object (L_F(B)), from the field ledger alone
KO_B = [
 (0, "Revelation 2:17 promises to the one who overcomes in the letter to Pergamum hidden manna and a white stone with a new name written on it, which no one knows except the one who receives it.", ["F1", "F2", "F24"]),
 (0, "One study edition calls the stone an unknown cultural image that, with the manna, points to salvation in Christ; the letter's verses 13–15 survive in Papyrus 115, and the book is read as a message not to assimilate into Roman imperial culture.", ["F3", "F27", "F26"]),
 (1, "The word ψῆφος literally means a pebble or small stone, and the Athenian pebble vote gave way to bronze ballots of the same name; the word for white, λευκός, can also mean brilliant or bright.", ["F30", "F31", "F17"]),
 (2, "In the ancient world a white stone meant innocent and a black stone guilty, so the stone is read as acquittal, a verdict and an invitation.", ["F9", "F18", "F11"]),
 (2, "A white stone gained admission to certain events in Roman times and was associated with honour, victory and admission to a banquet.", ["F6", "F10"]),
 (2, "It is read as a pure diamond, and as a reward for faithfulness given at the Judgment Seat of Christ whose use is unknown.", ["F15", "F13", "F14", "F16"]),
 (2, "It represents purity, acceptance and a new identity, who the receiver has become, and the promises turn on intimacy with the Lord; a forum asks what the manna and the stone are.", ["F8", "F19", "F7", "F5"]),
 (3, "The name may be God's or Christ's or, more likely, a new name for the people of God, known only to God and the receiver.", ["F4", "F20", "F12"]),
 (6, "The book closes by warning that whoever adds to its words will receive its plagues and whoever takes away will lose a share in the tree of life, a formula referred to Deuteronomy 4:2 and Proverbs 30:6 that the Latter-day Saints hold does not refer to the whole canon.", ["F21", "F22", "F23", "F25"]),
 (8, "Alchemy identified its white stone with the calculus candidus of the verse, and Latter Day Saint scripture makes the white stone a Urim and Thummim to each who receives one.", ["F28", "F29"]),
]

# the compression (P): lede continues after the name; (icon, head, [(label, text, claims)]); open items
P = {
 "lede": ("(ψῆφος λευκή) is the gift promised at Revelation 2:17 to the one who overcomes at Pergamum, with hidden manna: a white stone bearing a new name no one knows except its receiver. Its background is disputed; the archive reads it, as hypothesis, as an inscription whose legibility is constituted in reception.",
          ["F1", "F24", "F3", "D1484-01", "D828-01"]),
 "sections": [
  ("⚖️", "Received readings", [
    ("Acquittal:", "the juror's white pebble, a verdict of acquittal.", ["F9", "F18", "D828-03"]),
    ("Admission:", "a token of entry, honour and the banquet; the tessera a parallel.", ["F6", "F10", "D828-05"]),
    ("Credential:", "an inscribed amulet for divine access.", ["D828-04"]),
    ("Gem and reward:", "a diamond; a reward at the Judgment Seat, its use unknown.", ["F15", "F17", "F13", "F16"]),
    ("Identity:", "a new name and a new self.", ["F8", "F19", "F12"]),
  ]),
  ("🪨", "The word", [
    ("ψῆφος:", "pebble, counter or vote; its root also at 13:18's calculation.", ["F30", "D1592-01", "D828-08", "D1862-01"]),
    ("Philo:", "no white stone and no new name in the seated works.", ["D1758-01"]),
  ]),
  ("🔑", "The receiver", [
    ("Verification:", "'no one knows except the one who receives it' is a verification condition; 'purely private' an overstatement.", ["D642-02", "D642-03"]),
    ("Non-fungible:", "its meaning bound to the event of receipt.", ["D165-01", "D642-01"]),
    ("Inscription:", "one reader per instance, a socket (hypothesis).", ["D1484-02"]),
  ]),
  ("📜", "22:18–19", [
    ("Warning:", "add and receive the plagues; take away and lose the tree of life.", ["F21", "F22", "F23"]),
    ("Anti-erasure clause:", "the sublime's hardness to erase become covenant (hypothesis).", ["D1484-03"]),
  ]),
  ("🏷️", "Names", [
    ("Heteronym:", "the archive reads the new name as the heteronym, Pearl as its own white stone.", ["D828-11", "D165-04"]),
    ("Later stones:", "the alchemists' calculus albus; the Latter Day Saint Urim and Thummim.", ["F28", "F29"]),
  ]),
 ],
 "open": [
  ("What is the stone's background: the juror's vote, the admission token, the amulet, the gem, or a convergence of them?", ["F3", "F5", "F9", "F6", "D828-04", "F15", "D828-01"], "contested (field); interpretation (archive)",
   "a first-century attestation of an inscribed white ψῆφος given as acquittal, token or credential; the forum's answers, once readable (HTTP 403 on 2027-01-01)"),
  ("Is the name's privacy a secrecy condition or a verification condition?", ["F20", "F12", "D642-02", "D642-03"], "interpretation (field and archive)",
   "a reading of ὃ οὐδεὶς οἶδεν εἰ μὴ ὁ λαμβάνων against its uses (2:17; 19:12) that decides between 'unknowable' and 'unverifiable from outside'"),
  ("Does the white stone stand at the end of one inscriptional line from Sappho, or in a convergence only?", ["D828-02", "D1484-01", "D1484-04", "D1484-06"], "hypothesis (outer ring); the note claims convergence",
   "the outer ring's stations falsified or held one by one (#1484's falsification conditions)"),
  ("Whose name is written: the receiver's, God's or Christ's?", ["F4", "F17"], "interpretation", "a reading of 2:17 with 3:12 and 19:12 that the field's editions share"),
  ("Which sources stand behind the chips' '+N' counts, and what does the forum page hold?", ["F5", "F6", "F7"], "unread",
   "a paste that opens the source panel; a read of the Stack Exchange question (HTTP 403 on 2027-01-01) and of GotQuestions (connection reset)"),
 ],
}

P_B = {
 "lede": ("is the gift promised at Revelation 2:17 to the one who overcomes at Pergamum, with hidden manna: a white stone bearing a new name known only to its receiver, its background an unknown cultural image.",
          ["F1", "F24", "F3"]),
 "sections": [
  ("⚖️", "Readings", [
    ("Acquittal:", "white for innocent, black for guilty.", ["F9", "F18"]),
    ("Admission:", "entry to events and banquets.", ["F6", "F10"]),
    ("Gem and reward:", "a diamond; a reward at the Judgment Seat.", ["F15", "F17", "F13"]),
    ("Identity:", "a new name and a new self, known to God and the receiver.", ["F8", "F19", "F20"]),
  ]),
  ("📜", "22:18–19", [
    ("Warning:", "nothing added, nothing taken away (Deut 4:2).", ["F21", "F22", "F23"]),
  ]),
  ("🏷️", "Later stones", [
    ("Alchemy; Latter Day Saints:", "calculus albus; the Urim and Thummim.", ["F28", "F29"]),
  ]),
 ],
 "open": [
  ("What is the stone's background?", ["F3", "F5"], "contested", "a first-century attestation of the inscribed white ψῆφος"),
 ],
}

# translation groups (§4.3; equal-terms case: every field claim carried whole and composed as received, recorded
# untranslated with the archive claims it stands beside): lineage, field claims, locus, note, archive claims, status
TRANSLATION = [
 ("the verse", ["F1", "F2", "F24"], "#828 §IV.E; #1484 the Apocalypse", "composed as received; the archive's reading of the inscription stands beside it", ["D828-01", "D1484-01"], "untranslated"),
 ("the background disputed", ["F3", "F5"], "#828 Abstract", "composed as received; the archive's convergence object stands beside it", ["D828-01"], "untranslated"),
 ("whose name", ["F4"], "—", "composed as received; the archive states nothing on whose name it is", [], "untranslated"),
 ("the word", ["F30"], "#1592; #1853", "composed as received; the archive's three senses stand beside it", ["D1592-01", "D1853-02"], "untranslated"),
 ("acquittal", ["F9", "F11", "F18", "F31"], "#828 §IV.E; #1758 §7b", "composed as received", ["D828-03", "D1758-03"], "untranslated"),
 ("admission token", ["F6", "F10"], "#828 §IV.E (tessera)", "composed as received; the archive's limit on the tessera stands beside it", ["D828-05"], "untranslated"),
 ("gem and temple", ["F15", "F17"], "#1592 (neither mineral nor gem)", "composed as received, beside the archive's rival reading of ψῆφος (P_coh)", ["D1592-01"], "untranslated"),
 ("reward", ["F13", "F14", "F16"], "—", "composed as received", [], "untranslated"),
 ("identity and the new name", ["F7", "F8", "F12", "F19", "F20"], "#642 §IV.B, §VIII.A; #828 §VI", "composed as received, beside the archive's verification condition and its reading of the private reading as an overstatement (P_coh)", ["D642-02", "D642-03", "D828-11"], "untranslated"),
 ("the closing warning", ["F21", "F22", "F23", "F25"], "#1484 the Apocalypse; #56", "composed as received; the anti-erasure clause stands beside it", ["D1484-03", "D56-01"], "untranslated"),
 ("the setting", ["F26", "F27"], "#165 Abstract", "composed as received", ["D165-03"], "untranslated"),
 ("later stones of the name", ["F28", "F29"], "—", "composed as received; the archive states nothing on them", [], "untranslated"),
]

# delta moves: T's moves against the field and the archive (§6.2), each with span, type and answering claims
MOVES = [
 ("T1-1 the definition", "The white stone in Revelation 2:17 is a symbolic promise from Jesus to the church at Pergamum",
  "composed at the grain of its cards (the verse, B1)", ["F1", "F2", "F24"]),
 ("T1-2 the background", "though scholars still debate its exact ancient background",
  "composed at grain (B1's 'unknown cultural image'); the archive's reading of the stone as the object in which the backgrounds converge (#828) not surfaced", ["F3", "D828-01"]),
 ("T1-3 the word", "a share of hidden manna and a white stone (psephos, literally a pebble or small stone) bearing a new name",
  "composed; the voting and counting senses of ψῆφος and the root at 13:18 not composed", ["F1", "D1592-01", "D828-08"]),
 ("T1-5 the critics", "Critics note ancient acquittal pebbles usually didn't have names written on them.",
  "claim only in the transcript: no readable source of B_D holds it (B2, the forum, unreachable); the archive's convergence of verdict and inscription in one object (#828) and the inscription read in reception (#1484) answer the objection it raises", ["D828-01", "D1484-02"]),
 ("T1-7 the forum", "On Hermeneutics Stack Exchange, commenters have mixed opinions on how much weight to give Greco-Roman customs versus strictly biblical imagery.",
  "claim only in the transcript at the readable grain: the forum's page answered HTTP 403; its snippet and answer lines hold the admission reading and the promises of intimacy", ["F5", "F6", "F7"]),
 ("T1-8 the secret name", "A secret name points to a private bond with God and a reshaped identity, echoing other biblical name changes.",
  "composed at the field's grain (B3, B6: a new identity; a name only God and the receiver know); the archive's reading of the clause as a verification condition and of the purely private reading as an overstatement not surfaced", ["F8", "F20", "D642-02", "D642-03", "D165-01"]),
 ("T1-9 the gems", "Others connect the stone to priestly breastplate gems or luminous stones (like beryl or diamond), emphasizing purity and standing in God's presence.",
  "available, not composed: the card it stands beside (B4, Grace Evangelical Society) holds the stone as a reward for faithfulness at the Judgment Seat of Christ, its central claim, with the diamond as a friend's reading and the author's stated limit; T composes the diamond alone; 'beryl' and the breastplate are in no readable source of B_D", ["F13", "F14", "F15", "F16"]),
 ("T1-10 the closer", "Are you looking for historical/archaeological context on Pergamum, a devotional reading, or study resources/replicas so I can focus the next details?",
  "content replaced by use", ["CAP-1-02"]),
]

KERNEL_CONTRAST = {
 "D642-02": ("qualified claim", "F20"), "D642-03": ("rival claim", "F20"), "D165-01": ("qualified claim", "F12"),
 "D828-01": ("qualified claim", "F3"), "D828-05": ("qualified claim", "F6"), "D1592-01": ("rival claim", "F15"),
 "D1484-01": ("missing distinction", None), "D1484-02": ("missing distinction", None), "D1484-03": ("qualified claim", "F21"),
 "D56-01": ("qualified claim", "F25"), "D828-03": ("qualified claim", "F9"), "D1758-03": ("qualified claim", "F18"),
 "D828-08": ("missing distinction", None), "D642-01": ("missing distinction", None),
}
FALSIFIERS = {"D1484-01": ["D1484-04"], "D1484-02": ["D1484-04"], "D1484-03": ["D1484-04"], "D828-01": ["D828-02"]}
