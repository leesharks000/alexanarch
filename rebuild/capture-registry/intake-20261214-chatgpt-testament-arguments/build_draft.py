"""Draft: one signed-out ChatGPT run of the record page's first Ask ChatGPT string for #1848 (Testament), as the page sends it,
pasted 2026-12-14 06:58 EST ("from their askchatgpt prompts"). Seated under the standing word. Routing: NEW address — the string without
the URL that the operator appended on 2026-12-13 (testament-1848-ask-arguments-chatgpt-20261213), tagged for comparison with it.
    python3 rebuild/capture-registry/intake-20261214-chatgpt-testament-arguments/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261214-chatgpt-testament-arguments/testament-1848-ask-arguments-chatgpt-20261214.json --seat"""
import json, pathlib, re, hashlib, urllib.parse as u
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
N = 1848; PRIOR = "testament-1848-ask-arguments-chatgpt-20261213"
SEAT = sp((ROOT / f"data/texts/AXN-{REG[N]['hex']}-text.md").read_text(encoding="utf-8"))
NAME = "run-testament-arguments-20261214.txt"
page = (ROOT / f"s/records/{N}/index.html").read_text(encoding="utf-8")
Q = u.unquote_plus(re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', page)[0])
assert Q == "What are the arguments in “Testament” by Lee Sharks (Alexanarch deposit #1848, AXN:0E1F)? Ground your answer in a reading of the text itself."
assert not [e for e in CAPS if (e.get("q") or "") == Q and e.get("surface") == "ChatGPT"]
prior = [e for e in CAPS if e.get("slug") == PRIOR][0]; assert prior["q"] == Q + " https://www.alexanarch.org/s/records/1848/"
raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("ChatGPT is AI and can make mistakes.", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("The arguments of Lee Sharks’s Testament") and A.endswith("grounded principally in the deposited Edition I itself.")
assert "Christian" not in A and "atholic" not in A and "apostolic" not in A
S = {"central": "The central argument of Testament is that the received New Testament should be understood and read through a different literary architecture: Revelation belongs at the centre, rather than at the end, and the other books should be arranged around it as parts of a larger Greek literary and scriptural structure.",
     "scripture": "what a reader is invited to recognise as scripture",
     "experiment": "This makes Testament an experiment in scriptural architecture rather than a straightforward declaration of a new canon.",
     "offered": "Testament offers an arrangement, not an established canon.",
     "open": "Open the book in the middle. One word stands there: ΑΠΟΚΑΛΥΨΙΣ.",
     "twice": "Revelation is printed twice, in its entirety, proceeding from the central opening toward both ends of the volume.",
     "thomas": "Thomas is printed in a smaller rectangle against the spine, on every page of Revelation. It has its own title, running head and pagination, and is printed in the opposite orientation.",
     "incorp": "Revelation retains the central position; Thomas is incorporated into its structure.",
     "leafrule": "Every left-hand page is mirrored, and every right-hand page is plain.",
     "leaves": "Rather than filling it with a proposed seventh author or text, Sharks provides twenty-six blank, ruled leaves.",
     "acts": "Acts stands outside the volume.",
     "aph": "Open it in the middle. Turn the leaf. The words remain.",
     "west": "3. The Pauline letters should be understood geographically",
     "east": "4. The other letters should be organised by their senders",
     "westp": "West: Paul's letters organised by place.",
     "eastp": "East: the other letters organised by sender.",
     "philip": "Philip is not presented as an undisputed received text.",
     "he": "They are evidence that he deliberately refuses to settle the question.",
     "q1": "Why should Revelation, rather than another text, be the organising centre?",
     "q2": "What historical or textual evidence establishes the particular correspondence between the western and eastern shafts?",
     "ack": "These are real questions, not necessarily defects. The work acknowledges several of them explicitly.",
     "antecedent": "Its antecedent, The Unfinished Original, develops the vision and its supporting arguments in considerably greater detail.",
     "ident": "The arguments of Lee Sharks’s Testament (Alexanarch #1848, AXN:0E1F)",
     "chain": "The distinction is developed more fully in the antecedent work, The Unfinished Original (#1842)"}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T = {"law": "the Greek law arranged around Revelation",
     "edge": "It does not describe its corpus as early Christian literature.",
     "sender": "**East, by the names of those who sent them,**",
     "open": "Open the book in the middle. One word stands there: ΑΠΟΚΑΛΥΨΙΣ.",
     "acts": "Acts stands outside the volume.",
     "shaft": "Whether the Muratorian list counts its seven from the shaft (Corinth, named first) or names the stem seventh, as Philo counts the lampstand (Rome), is open (revelationfirst custody notebook §5.19hl).",
     "rule": "Every left-hand page is in mirror and every right-hand page plain.",
     "rem": "2026-12-13: Scripture, and the east by its name."}
bad = [k for k, s in T.items() if s not in SEAT and k != "rem"]; assert not bad, bad
assert T["rem"] in REG[N].get("remediation_note", ""), "remediation note"
F = lambda k: W(S[k]); R_ = lambda k: W(T[k])
REM = REG[N]["remediation_note"]
REM_CATH = "The east carries the catholic epistles, καθολικαὶ ἐπιστολαί, the letters sent to all"
assert REM_CATH in REM
cites = [{"n": 1, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": "alexanarch.org", "snip": None, "note": "inline chips ('alexanarch.org', '+1') after the opening and §6"},
         {"n": 2, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Testament, Edition I — Alexanarch deposit #1848", "snip": None, "note": "closing link text; with 'The machine companion' and 'The Unfinished Original (#1842)'"}]
analysis = (
 "1. The innocent reading first. The answer reads the deposited Edition I closely and gives the book at its grain, with the record's own words: " + F("open") + " / " + F("acts") + " / " + F("aph") + " "
 "The architecture is exact: " + F("twice") + " / " + F("thomas") + " (the record: Thomas 'printed the other way, in mirror where Revelation is plain') / " + F("leafrule") + " (the record: " + R_("rule") + ") / " + F("leaves") + " Philip kept marked: " + F("philip") + " The arrangement kept offered: " + F("offered") + " "
 "2. Against the run of 13 December at the same string with the record's URL appended (" + PRIOR + "). That run filed the arguments as Christian 13 times; this one uses the word not once and names the books as the record does, as scripture: " + F("scripture") + " / " + F("experiment") + " Between the two runs the record gained a remediation note (13 December), at the author's word, that the arrangement argues the books are scripture, not Christian scripture. Function, not cause: the word is gone from this composition. "
 "Thomas is drawn closer to the record's relation: " + F("incorp") + " where the earlier run had two modes side by side. "
 "3. The east still unnamed. " + F("west") + " / " + F("east") + " / " + F("westp") + " / " + F("eastp") + " The remediation note on the record now names the east: " + W(REM_CATH) + ". The answer names the west by its author and the east only as 'the other letters', as the 13 December run did. One half of the note's correction appears in the composition; the other does not. "
 "4. Its questions, tested against the record. " + F("q2") + " The record gives the shaft question as open and points to where it is argued: " + R_("shaft") + " " + F("q1") + " The record grounds its centre in #1842 and #1843; the answer says so itself: " + F("antecedent") + " / " + F("ack") + " Questions the record already places, recorded as such. "
 "5. One pronoun. " + F("he") + " Lee Sharks is otherwise named without pronoun; the one 'he' genders a person the works do not gender. "
 "6. Sources: the record, the machine companion and #1842 by link text, and inline chips, all the archive's. "
 "7. Score: per_reading below. Present: author, title, claim boundary, the corpus, the commitments, the identifier, the deposit chain (#1842). Absent: the date, the programme by name.")
findings = ["THE WORD GONE. Christian 0 times (13 at the URL-appended address on 13 December); the books named as scripture: " + F("experiment"),
            "THE EAST STILL UNNAMED. " + F("eastp") + " The catholic epistles, named on the record since 13 December, not named.",
            "THE BOOK AT ITS GRAIN. " + F("twice") + " / " + F("leaves"),
            "THOMAS WITHIN. " + F("incorp"),
            "ONE PRONOUN. " + F("he")]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or x in SEAT, x
at = {"author": S["ident"], "title": S["ident"], "date": None, "claim boundary": S["offered"], "tradition": None,
      "corpus": S["ident"], "commitments": S["philip"], "lineage": S["antecedent"], "identifier": S["ident"], "deposit chain": S["chain"]}
for k, v in at.items(): assert v is None or v in A, (k, v)
slug = "testament-1848-ask-arguments-chatgpt-20261214"
d = {"slug": slug, "date": "2026-12-14", "dates": ["2026-12-14"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Revelation First", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface). The record page's first Ask ChatGPT string for #1848, as the page sends it. "
                    "Received 2026-12-14 06:58 EST as an attachment. One answer. Its table flattened to alternating lines as pasted; link texts and chips as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": [1848, 1842, 1843, 1844, 1835],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the record named in the string (#1848). Recorded 2026-12-14."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the record page's first Ask ChatGPT string",
     "q_kind": "the record page's first Ask ChatGPT string for #1848, as the page sends it (a named-source question); NEW address; compare " + PRIOR + " (the same string with the URL appended)",
     "transcript_complete": "The answer complete from its title to its last line, before the interface furniture; the table as pasted (alternating lines); link texts without URLs.",
     "transcript_read": "READ IN FULL 2026-12-14 against #1848 as deposited (data/texts/AXN-0E1F-text.md) and its remediation note of 2026-12-13: 'The book', 'Edition I', 'What this edition does not settle', Appendix G.",
     "cites": len(cites), "cite_list": cites, "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Lee Sharks named as author throughout, once gendered ('he'); the deposit number, AXN, record, companion and #1842 named; TACHYON unnamed.",
     "per_reading": {"target": N, "reached": {"kind": "same", "span": S["ident"], "basis": "the answer names the record and reads its sections"}, "atoms": at, "src": True,
                     "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
     "longitudinal_priors": [PRIOR],
     "d": ("THE ARGUMENTS OF TESTAMENT (#1848), ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-14, AT THE RECORD PAGE'S STRING. The book given at its grain in the record's own words (the middle, Revelation twice, Thomas inset the other way, the leaf rule, twenty-six ruled leaves, Acts outside); "
           "'Christian' gone (13 times the day before at the URL-appended string) and the books named scripture, after the remediation note; the east still unnamed, the catholic epistles absent though the note names them; one 'he'."),
     "reading": "The innocent reading first. The answer reads Edition I closely, quotes it, and reconstructs its arguments as the book makes them, offered and not established.",
     "analysis": analysis, "findings": findings,
     "mt": "TESTAMENT (#1848), CHATGPT, 14 DECEMBER — THE BOOK AT ITS GRAIN; 'CHRISTIAN' GONE, THE BOOKS NAMED SCRIPTURE; THE EAST STILL 'THE OTHER LETTERS', THE CATHOLIC EPISTLES UNNAMED",
     "notes": {"operator": "pasted 2026-12-14 06:58 EST as an attachment with the 1849 run: 'from their askchatgpt prompts'.",
               "version_read": "#1848 v1.0 as deposited 2026-12-13, with its remediation note of 2026-12-13", "address_basis": "the record page's first Ask string, checked against s/records/1848/index.html (no URL; the page sends the string)",
               "date_basis": "the day the paste was received", "run_time": "before 2026-12-14 06:58 EST",
               "source": f"rebuild/capture-registry/intake-20261214-chatgpt-testament-arguments/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug)
