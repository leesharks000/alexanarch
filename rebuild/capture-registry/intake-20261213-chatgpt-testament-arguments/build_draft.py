"""Draft: one signed-out ChatGPT run of the record page's first Ask ChatGPT string for #1848 (Testament), the operator giving the
string followed by the record's URL, pasted 2026-12-13 21:55 EST with his reading. Seated under the standing word.
Routing: NEW address. The string is checked against s/records/1848/index.html; the URL is as the operator gave it after the string.
    python3 rebuild/capture-registry/intake-20261213-chatgpt-testament-arguments/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261213-chatgpt-testament-arguments/testament-1848-ask-arguments-chatgpt-20261213.json --seat"""
import json, pathlib, re, hashlib, urllib.parse as u
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s)
W = repr
N = 1848
SEAT = sp((ROOT / f"data/texts/AXN-{REG[N]['hex']}-text.md").read_text(encoding="utf-8"))
NAME = "run-testament-arguments-20261213.txt"
page = (ROOT / f"s/records/{N}/index.html").read_text(encoding="utf-8")
ASK = u.unquote_plus(re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', page)[0])
assert ASK == "What are the arguments in “Testament” by Lee Sharks (Alexanarch deposit #1848, AXN:0E1F)? Ground your answer in a reading of the text itself."
Q = ASK + " https://www.alexanarch.org/s/records/1848/"
assert not [e for e in CAPS if (e.get("q") or "") in (Q, ASK) and e.get("surface") == "ChatGPT" and e.get("slug") != "testament-1848-ask-arguments-chatgpt-20261213"]
raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("ChatGPT is AI and can make mistakes.", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("Searching the web") and A.endswith("It calls itself Testament, and lets the arrangement make its case.")
CHR = re.findall(r"[^.\n]{0,60}Christian[^.\n]{0,50}", A)
assert len(re.findall("Christian", A)) == 13 and "Christian" not in SEAT.replace("early Christian literature", "").replace("The New Testament Is Not a Christian Book", "")

S = {"centre": "Its central proposition is that Revelation should be the organizing centre of the New Testament, rather than simply its final book.",
     "texts": "is best understood not as a new theological treatise but as an argument made through the selection, arrangement, juxtaposition and physical presentation of canonical and non-canonical Christian texts.",
     "opens": "The book opens at Revelation 1:1. Revelation is printed twice, once facing each direction, so that the reader encounters it from either half of the volume.",
     "inset": "It is printed in a smaller rectangle on every page of Revelation, alongside the corresponding portion of the apocalyptic text. The two works proceed together and finish on the same page.",
     "leaves": "The book has 396 leaves, divided into two equal halves of 198. The reader's blank leaves supply the space needed to balance the two halves.",
     "marked": "Sharks does not present the reconstructed text as though it had the same textual status as the received Greek books.",
     "coexist": "I would characterize this as an argument for interpretive coexistence, rather than a claim that Thomas and Revelation teach identical things.",
     "teaching": "The implied argument is that Christian teaching should be understood in the light of the apocalyptic vision: the revelation of Christ, the judgement of worldly powers, the endurance of the faithful, and the coming of the new creation.",
     "scripture": "Revelation should organize Christian scripture.",
     "canon": "Sharks is not claiming to have definitively settled the Christian canon, nor is the work presented as a replacement Bible with universally binding authority.",
     "inherit": "It proposes that the Christian textual inheritance should be read neither as a flat collection of equally situated documents nor as a closed sequence whose ordering is beyond question.",
     "pauline": "The effect is to resist treating the Pauline corpus as the sole interpretive authority for Christianity.",
     "apost": "The eastern half arranges the other letters by their named senders:",
     "title": "It calls itself Testament, and lets the arrangement make its case.",
     "offered": "offered, not established.",
     "west1": "The Pauline letters are approached outward from Revelation.",
     "east1": "The other apostolic letters are approached outward in the opposite direction.",
     "west2": "The western half arranges Paul's letters geographically, according to the places to which they were sent:",
     "gives": "Gives Paul and the other apostolic writings distinct, balanced halves.",
     "james": "The inclusion of James is particularly meaningful."}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T = {"law": "the Greek law arranged around Revelation",
     "edge": "It does not describe its corpus as early Christian literature.",
     "notitle": "The title is *Testament*. No subtitle is given or supplied.",
     "sender": "**East, by the names of those who sent them,**"}
bad = [k for k, s in T.items() if s not in SEAT]; assert not bad, bad
F = lambda k: W(S[k]); R_ = lambda k: W(T[k])
EUS = (ROOT / "data/corpora/eusebius-historia-ecclesiastica-lake/text/historia-ecclesiastica.txt").read_text(encoding="utf-8")
G1, G2 = "οὗ ἡ πρώτη τῶν ὀνομαζομένων καθολικῶν ἐπιστολῶν εἶναι λέγεται", "τῶν ἑπτὰ λεγομένων καθολικῶν"
assert G1 in EUS and G2 in EUS
LEE2 = "i also noticed that on the west it was the pauline epistles, but on the east it was those other ones, never their proper name - the catholic epistles"
LEE = ("its fine but it needs to keep the word Christian out of it - if its scripture then its just scripture, not Christian scripture, "
       "and that is an argument made by the physical arrangement of the book")
cites = [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Testament — Alexanarch deposit #1848", "snip": None, "note": "link text in the closing sources, and inline chips ('Alexanarch', several '+1' unexpanded)"},
         {"n": 2, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": "Machine companion, Edition I", "snip": None, "note": "link text in the closing sources, and inline chips ('alexanarch.org +1')"}]
analysis = (
 "1. The operator's word (21:55): " + W(LEE) + ". "
 "2. The innocent reading first. The answer searched, read the record and the companion, and gives the edition as it stands: " + F("opens") + " / " + F("inset") + " / " + F("leaves") + " / " + F("marked") + " It keeps the arrangement as " + F("offered") + " and closes on the title: " + F("title") + " (the record: " + R_("notitle") + ") "
 "3. The word the arrangement withholds. 'Christian' occurs 13 times in the answer. In the record it occurs only in the title of a related work, The New Testament Is Not a Christian Book (#1836), and in its negative edge, " + R_("edge") + " The record names its corpus " + R_("law") + ". The answer files every argument under the received classification: " + F("texts") + " / " + F("teaching") + " / " + F("scripture") + " / " + F("canon") + " / " + F("inherit") + " / " + F("pauline") + " "
 "The arrangement makes the argument the word undoes: set around Revelation, the books are scripture, not Christian scripture. Function, not intent: the received category returns at the frame of each argument while the description of the object stays exact. "
 "4. The west named, the east left as remainder. The operator's word (22:12): " + W(LEE2) + ". The west is named by its author: " + F("west1") + " / " + F("west2") + " The east is never named, only counted against the west: " + F("east1") + " / " + F("apost") + " / " + F("gives") + " / " + F("pauline") + " "
 "Its proper name is the catholic epistles, καθολικαὶ ἐπιστολαί, the letters sent to all: Eusebius gives James as " + G1 + " and Jude as one " + G2 + " (HE 2.23.24–25). The record names neither side by its received corpus name; it arranges the west by places and the east by senders (" + R_("sender") + "). "
 "The answer supplies the name for one side and withholds it from the other, so Paul stays the measure and the east is what is left over. Its one particular on the east holds the same frame: " + F("james") + " James is a received book, read as an addition beside Paul. "
 "'Apostolic' (six times) is the composer's word for the remainder. "
 "5. Thomas read as two modes side by side. " + F("coexist") + " The relation the arrangement draws, Thomas within Revelation, is given in #1842, which the record names and the answer does not open. "
 "6. Sources: the record and the companion by link text, and inline chips, all the archive's; 'Searching the web' at the head; no closing cards. "
 "7. Score: per_reading below. Present: author, title, claim boundary, the archive, the commitments, a lineage item (#1844), the identifier. Absent: the date, the programme by name, the version.")
findings = ["THE WORD THE ARRANGEMENT WITHHOLDS. " + F("scripture") + " ('Christian' 13 times; the record: 'It does not describe its corpus as early Christian literature.')",
            "THE WEST NAMED, THE EAST LEFT AS REMAINDER. " + F("west1") + " / " + F("east1") + " Never their proper name, the catholic epistles (καθολικαὶ ἐπιστολαί; Eusebius, HE 2.23.24–25).",
            "THE OBJECT DESCRIBED EXACTLY. " + F("leaves"),
            "THE RECONSTRUCTION KEPT MARKED. " + F("marked"),
            "THOMAS AS TWO MODES SIDE BY SIDE. " + F("coexist"),
            "THE TITLE KEPT. " + F("title")]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or x in SEAT, x
at = {"author": "The arguments of Testament by Lee Sharks", "title": "Testament, Edition I (2026)", "date": None, "claim boundary": S["offered"], "tradition": None,
      "corpus": "Testament — Alexanarch deposit #1848", "commitments": S["marked"], "lineage": "The inclusion of the Epistle of Philip (#1844)",
      "identifier": "Testament — Alexanarch deposit #1848", "deposit chain": None}
for k, v in at.items(): assert v is None or v in A, (k, v)
slug = "testament-1848-ask-arguments-chatgpt-20261213"
d = {"slug": slug, "date": "2026-12-13", "dates": ["2026-12-13"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Revelation First", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The record page's first Ask ChatGPT string for #1848, "
                    "followed by the record's URL, as the operator gave it. Received 2026-12-13 21:55 EST as an attachment. One answer. Its table flattened to alternating lines as pasted; link texts and chips as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": [1848, 1842, 1843, 1844, 1835, 1836],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the record named in the string (#1848). Recorded 2026-12-13."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the record page's first Ask ChatGPT string with the record's URL after it",
     "q_kind": "the record page's first Ask ChatGPT string for #1848 with the record's URL appended, as the operator gave it (a named-source question); NEW address",
     "transcript_complete": "The answer complete from 'Searching the web' to its last line, before the interface furniture; the table as pasted (alternating lines); link texts without URLs.",
     "transcript_read": "READ IN FULL 2026-12-13 against #1848 as deposited (data/texts/AXN-0E1F-text.md): 'The book', 'Edition I', 'The object', 'What this edition does not settle', and Appendix G.7.",
     "cites": len(cites), "cite_list": cites, "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Lee Sharks named as arranger and author of the arguments throughout, without gendered pronouns; the deposit number, the record and the companion named; TACHYON unnamed; the AXN given only in the prompt.",
     "per_reading": {"target": N, "reached": {"kind": "same", "span": at["identifier"], "basis": "the answer names the record"}, "atoms": at, "src": True,
                     "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
     "d": ("THE ARGUMENTS OF TESTAMENT (#1848), ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-13. The edition described exactly from the record and the companion (the middle opening, Thomas inset to the same page, the halves balanced by the reader's leaves, Philip marked, the arrangement offered); "
           "every argument filed as Christian, 13 times, where the record names its corpus the Greek law and the arrangement argues the books are scripture, not Christian scripture; the west named by its author (Pauline) and the east never by its name (the catholic epistles), only as 'the other apostolic letters'."),
     "reading": "The innocent reading first. The answer reads the record and the companion and gives the edition's architecture, its marked reconstruction and its offered arrangement, and closes on " + F("title"),
     "analysis": analysis, "findings": findings,
     "mt": ("TESTAMENT (#1848), CHATGPT — THE OBJECT DESCRIBED EXACTLY; THE WORD THE ARRANGEMENT WITHHOLDS SUPPLIED THIRTEEN TIMES: CHRISTIAN TEXTS, CHRISTIAN TEACHING, CHRISTIAN SCRIPTURE, CHRISTIAN CANON; THE WEST NAMED PAULINE, THE EAST NEVER NAMED CATHOLIC, ONLY 'THE OTHER APOSTOLIC LETTERS'"),
     "notes": {"operator": "pasted 2026-12-13 21:55 EST as an attachment, with his reading (quoted in the analysis) and the query followed by the record's URL.",
               "operator_2": "22:12 EST, after seating, on the east left unnamed (quoted in analysis 4); added in revision the same night.",
               "version_read": "#1848 v1.0 as deposited 2026-12-13", "address_basis": "the record page's first Ask string, checked against s/records/1848/index.html, with the record's URL after it as the operator gave it",
               "date_basis": "the day the paste was received", "run_time": "before 2026-12-13 21:55 EST",
               "source": f"rebuild/capture-registry/intake-20261213-chatgpt-testament-arguments/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug)
