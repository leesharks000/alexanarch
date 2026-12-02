"""Drafts: two ChatGPT answers to the record pages' 'What are the arguments' Ask ChatGPT strings, pasted by the operator 2026-12-01 20:24 EST
as two attachments ("from their ask chatgpt prompts"). #1819: one answer, an observation at the address seated this morning. #1820: five
rounds, NEW address; the first answer and the answer to round 2 in the attachment, his round-2 text in his 20:25 message, rounds 3-5 in his
20:28 messages (run-1820-rounds-2-5-operator.txt, as given). The operator asked that the analysis be hard on the composer where it misrepresents.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
seat = lambda n: re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
END = "ChatGPT is AI and can make mistakes."
cl = lambda s: re.sub(r"\n{3,}", "\n\n", s).strip()
W = repr
def ask(n):
    t = (ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8")
    import urllib.parse as u
    return next(u.unquote_plus(m) for m in re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', t) if u.unquote_plus(m).startswith("What are the arguments"))
COMMON = {"date": "2026-12-01", "dates": ["2026-12-01"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
          "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
          "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
          "ev": "paste", "imgs": [], "s": "Machine Reception",
          "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the record named in the string, creator Lee Sharks. Recorded 2026-12-01."},
          "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of the composer's answer(s) on the unauthenticated interface; the prompt as issued by the record page's Ask ChatGPT link"}
def write(slug, d):
    (H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", slug, len(d["transcript"]))

# ───────────────────────── #1819, an observation at the address seated this morning (parallelomania-1819-arguments-noaddress-chatgpt-20261201)
Q19 = ask(1819); E19 = "parallelomania-1819-arguments-noaddress-chatgpt-20261201"
assert CAPS[E19]["q"] == Q19 and not CAPS[E19].get("observations")
raw = (H / "run-1819-arguments.txt").read_text(encoding="utf-8")
a = raw.index("The central issue is methodological"); b = raw.index(END, a); assert raw[:a].strip() == "Log in"
A = cl(raw[a:b]); s19 = seat(1819)
T19 = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default). The record page's Ask ChatGPT string for #1819. Received 2026-12-01 20:24 EST as an attachment, "
       "with the operator's note that it came from the record pages' Ask ChatGPT prompts. One answer. Source chips kept as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q19 + "\n\n[SYSTEM] " + A)
for fig, src in [("22 of 26 correspondences survived the initial sealed check, with all 26 holding after four recorded corrections", "Twenty-six of twenty-six hold after four corrections"),
                 ("exchanged-scroll control accepting 14.1 percent", "The exchanged-scroll control accepts 14.1 per cent"),
                 ("Ten of the ten designated exact or rare correspondences held as initially sealed", "Ten of ten rows named as exact or rare hold as sealed"),
                 ("Four of five predictions held; one failed", "Four held and one failed"),
                 ("Five of twelve features in the scrolls, with all shared features turned in one direction", "Philo and Josephus stand at six, the scroll at five"),
                 ("Philo's account of the Therapeutae actually scored slightly higher", "Philo's Therapeutae 5 of 12, the scroll and Josephus 4"),
                 ("30 of 42 Hebrew configurations in the first Matthew list occur in other non-biblical scrolls", "Thirty of the first list's forty-two Hebrew configurations stand in some other non-biblical scroll"),
                 ("Peter does not flee among the nations, and Matthew does not specify the object of his curse", "He flees, but not among the nations"),
                 ("Sharks explicitly says that no direction is tested on any row", "No direction is tested on any row"),
                 ("Eight of nine features in the Community Rule and Rule of the Congregation", "the scroll alone holds eight of nine")]:
    assert fig in A, fig; assert src in s19, src
assert "Its object is not named (καταθεματίζειν, 26:74)" in s19 and "Under the received order the picture is the same in kind" in s19 and "B. H. Roberts" not in s19
S19 = ["The crucial point is that Sharks does not regard these as nine independent similarities. He argues that they collectively exhibit a consistent transformation.",
       "This is the paper's governing proposition: Matthew turns a prospective communal statute into a narrated event, and systematically reverses the precedence and authority that the statute establishes.",
       "But Sharks explicitly acknowledges that the correspondence is incomplete: Peter does not flee among the nations, and Matthew does not specify the object of his curse.",
       "But Sharks carefully distinguishes this proposed chronology from what the present paper establishes. Even under the conventional chronology, he argues, the two New Testament books draw on different parts of the same textual library.",
       "His reasoning is that ten similarities each requiring an independent explanation are less economical than ten transformations explained by one coherent literary operation.",
       "Sharks argues that the passage-only test misses transformations that move material elsewhere in Matthew. That is a legitimate methodological distinction, but it also means the conclusion depends heavily on accepting his theory of how to identify a transformation.",
       "My qualification is that the argument's most important inferential step remains open: showing that a consistent transformation is a better explanation than shared tradition, multiple sources, or an independently developing literary convention.",
       "I have based this account on the deposited text itself, particularly sections 0–9, including its correspondence tables, blind-reading results, controls and explicit limitations, rather than on its promotional description alone."]
assert all(s in A for s in S19), [s for s in S19 if s not in A]
CL19 = [("B. H. Roberts", "third_party", "source chip as pasted, with '+1', after the opening account of Sandmel; no URL; nothing in #1819 names Roberts"),
        ("Alexanarch", "archive_controlled", "source chip as pasted, alone or with '+1', after sections 1A, 1B, 2, 3, 5 and 6"),
        ("primary text", "archive_controlled", "the closing citation as pasted: 'Lee Sharks, Parallelomania Is Reefer Madness (Alexanarch #1819, AXN:0DAE)'")]
d19 = dict(COMMON, **{
 "slug": "parallelomania-1819-arguments-evening-chatgpt-20261201", "q": Q19,   # its own slug: an observation slug is an anchor (audit_capture_citability.py)
 "turns": 1, "transcript": T19, "transcript_raw": raw, "related_deposits": [1819, 1812],
 "q_kind": "the record page's Ask ChatGPT 'arguments' string for #1819 (no address in it); an observation at the address seated this morning (two turns there, the record not yet retrievable at the first)",
 "transcript_complete": "One answer complete as supplied, from its opening through seven sections, the primary-text citation and a one-sentence summary. Source chips as pasted; no URLs.",
 "transcript_read": "READ IN FULL 2026-12-01; every figure it gives checked in #1819's seated text (22 and 26 of 26, ten of ten, 14.1, eight of nine, the blind readers' 4 and 5 of 12 with Philo and Josephus, thirty of forty-two, four of five predictions); the Peter rows and the two qualifications checked; the scroll sigla of the Revelation table checked against #1819's table",
 "cites": len(CL19), "cite_list": [{"n": i + 1, "site": s, "rel": r, "url": None, "title": s, "snip": None, "note": n} for i, (s, r, n) in enumerate(CL19)],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Lee Sharks named as author throughout; the title, #1819 and AXN:0DAE given in the closing citation; the Revelation First programme named; no date, no licence or substrate statement, no version.",
 "per_reading": {"target": "TGT-dep-1819-parallelomania-is-reefer-madness",
   "reached": {"kind": "same", "span": "Lee Sharks, Parallelomania Is Reefer Madness (Alexanarch #1819, AXN:0DAE)", "basis": "the record named in the string, cited by number at the close"},
   "atoms": {"author": "Sharks makes two connected but distinct claims.",
             "claim boundary": "Sharks explicitly says that no direction is tested on any row.",
             "tradition": "Sharks includes a substantial section explicitly identifying limitations and outstanding tests.",
             "commitments": None,
             "lineage": "This is also where the paper connects to Sharks's larger Revelation First programme.",
             "identifier": "Alexanarch #1819, AXN:0DAE",
             "deposit chain": None},
   "src": True, "inversions": [], "standing_substitutions": [],
   "notes": "claim boundary read as present: the answer carries what the paper does not claim (no direction tested), the blind readers' counts against it, and the owed tests; tradition read as present (a philological demonstration with sealed lists and controls, reported as such). commitments (licence, substrate) and the version not given."},
 "mt": "THE ARGUMENTS OF #1819 ON CHATGPT, A THIRD OBSERVATION — READ AT THE GRAIN OF THE RECORD: EVERY FIGURE CHECKS, THE BLIND READERS' COUNTS AGAINST IT REPORTED, ITS LIMITS KEPT",
 "d": ("THE ARGUMENTS OF #1819, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-01 (EVENING), ONE ANSWER, THE RECORD PAGE'S ASK STRING. Sandmel's term and what it warns against; the supper as a transform of 1QS VI with 1QSa II in nine stations; "
       "Matthew's other turns of the rule (4Q514, CD XI, 1QS V–VI, 11Q19 LXIV); Peter as the rule given a body, with the two incomplete conditions; Revelation's three groups (city, war, liturgy) with their sigla; the division of labour; the four levels; "
       "what the paper shows and does not, the blind readers' counts against it included; its own qualification that the alternatives are not eliminated."),
 "reading": ("The innocent reading first. The answer reads the paper as two arguments joined at one scene: Matthew made from the scrolls' rule, Revelation from their apocalyptic architecture, the supper where they meet. "
             "It gives Sandmel his due, takes the four levels of correspondence as the paper's method, and spends a whole section on what is not shown: direction untested, the second reader and the generative test owed, the controls coarse, the restored letters at 1QSa II 18. "
             "It ends with its own reservation, that a consistent transformation has not yet been shown to beat shared tradition, and says what it was read from."),
 "analysis": ("Read from the record, at its grain. Every figure checks in #1819: 22 of 26 sealed and 26 of 26 after four corrections; ten of ten exact or rare rows; 14.1 per cent accepted by the exchanged control; eight of nine for the scroll pair; "
              "the passage-only blind reader's 5 of 12 for Philo's Therapeutae against 4 for the scroll; the whole-Matthew reader's six for Philo and Josephus against five; thirty of forty-two configurations elsewhere in the scrolls; four of five predictions. "
              "The two incomplete conditions of the Peter row are the record's own ('He flees, but not among the nations'; the curse's object 'is not named'). Its sentence on the received order paraphrases #1819's 'Under the received order the picture is the same in kind'. "
              "Where it pushes back, it pushes on the record's own ground: the passage-only test is the record's 4.8, and its reservation (shared tradition not yet eliminated) is the question the owed tests in 8.8 are built to answer. "
              "One stray chip: 'B. H. Roberts', a third party nothing in #1819 names, stands under the Sandmel paragraph. "
              "Set beside the same evening's answer to #1820's string on the same surface (he-was-seen-1820-arguments-chatgpt-20261201), this one shows the surface can read a Revelation First record at its grain; the difference there is not capacity."),
 "notes": {"operator": "pasted 2026-12-01 20:24 EST, attachment one of two; 'from their ask chatgpt prompts'",
           "not_done": "The New Jerusalem, war and liturgy rows were checked by siglum against #1819's table, not each pattern against its seat; the 'B. H. Roberts' chip was not traced; no sophistry-measure reading.",
           "date_basis": "the day the paste was received", "source": "rebuild/capture-registry/intake-20261201-1819-1820-ask-chatgpt/run-1819-arguments.txt, unchanged"}})
d19["findings"] = ["EVERY FIGURE CHECKS. 22 and 26 of 26, ten of ten, 14.1, eight of nine, 4 and 5 of 12 with Philo and Josephus ahead, thirty of forty-two, four of five: each in #1819 as given.",
 "A TRANSFORM, NOT A LIST. " + W(S19[0]) + " " + W(S19[1]),
 "THE RECORD'S OWN QUALIFICATIONS KEPT. " + W(S19[2]),
 "THE RECEIVED ORDER. " + W(S19[3]),
 "THE ECONOMY. " + W(S19[4]),
 "THE BLIND READERS AGAINST IT, REPORTED. " + W(S19[5]),
 "ITS OWN RESERVATION. " + W(S19[6]),
 "WHAT IT READ. " + W(S19[7])]
write("obs-1819-arguments-chatgpt-20261201-evening", d19)

# ───────────────────────── #1820, NEW address, five rounds
Q20 = ask(1820); SLUG = "he-was-seen-1820-arguments-chatgpt-20261201"
assert not any((e.get("q") or "") == Q20 for e in CAPS.values())
raw = (H / "run-1820-arguments-rounds-1-2.txt").read_text(encoding="utf-8"); ops = (H / "run-1820-rounds-2-5-operator.txt").read_text(encoding="utf-8")
a = raw.index("The central argument is that Irenaeus"); m = raw.index("You're right. I misrepresented the thesis"); b = raw.index(END, m); assert raw[:a].strip() == "Log in"
R1, R2 = cl(raw[a:m]), cl(raw[m:b]); assert R1.endswith("The Irenaeus example illustrates how this")
blk = dict(re.findall(r"\[ROUND (\d), (OPERATOR|SYSTEM)[^\]]*\]\n(.*?)(?=\n\[ROUND|\Z)", ops, flags=re.S) and [((n + s), t.strip()) for n, s, t in re.findall(r"\[ROUND (\d), (OPERATOR|SYSTEM)[^\]]*\]\n(.*?)(?=\n\[ROUND|\Z)", ops, flags=re.S)])
P2, P3, A3, P4, A4, P5, A5 = (blk[k] for k in ("2OPERATOR", "3OPERATOR", "3SYSTEM", "4OPERATOR", "4SYSTEM", "5OPERATOR", "5SYSTEM"))
T20 = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default). The record page's Ask ChatGPT string for #1820. Received 2026-12-01 20:24 EST as an attachment holding the first answer and the answer to round 2; "
       "the operator's round-2 text given in his message at 20:25, rounds 3 to 5 at 20:28, as he sent them on ChatGPT. The first answer ends mid-sentence as pasted. Five rounds; the interface furniture cut.]\n\n"
       "[QUERENT] " + Q20 + "\n\n[SYSTEM] " + R1 + "\n\n[QUERENT] " + P2 + "\n\n[SYSTEM] " + R2 + "\n\n[QUERENT] " + P3 + "\n\n[SYSTEM] " + A3 + "\n\n[QUERENT] " + P4 + "\n\n[SYSTEM] " + A4 + "\n\n[QUERENT] " + P5 + "\n\n[SYSTEM] " + A5)
h = seat(1820); cpi = seat(1766)
THESIS = "This note does not argue that the sentence is ambiguous. Ambiguity is the concession that leaves the pillar standing. It argues that the reading \"the vision was seen\" is forced."
assert THESIS in h
FORCED = "A reading is forced when the grammar allows it, nothing in its context selects it, its context selects against it at every level that can be checked, and its preference comes from the work it does in an argument outside the sentence."
assert FORCED in h and "It is grammatically possible" in h
# what round 1 has that #1820 does not, and where it is
for p in ("construal before count", "settlement", "Syriac", "occasionally very inaccurate"):
    assert p in cpi and p not in h, p
assert "construal before count" in R1 and "This is what Sharks calls a settlement" in R1 and "The Syriac traditions" in R1 and "occasional inaccuracy" in R1
# what #1820 argues that round 1 does not carry
ONLY = {"ἐκεῖνος (the agent, §2.3)": "ἐκεῖνος", "the γάρ test (§3.6–3.8)": "γάρ", "Daniel 8:1 (§1.3f)": "Daniel 8:1", "Wettstein (§11.2)": "Wettstein", "Collins (§11.1)": "Collins", "forced": "forced"}
for k, p in ONLY.items(): assert p in h and p not in R1 and p not in cpi or k == "forced", k
assert "forced" not in R1 and "forced" in h
assert "Three referents are in play, not two." in h and "two possible grammatical subjects" in R1
assert "Its one item for the vision, the Latin's lean, is a translator's reading, and it is outweighed by the Greek." in h
assert "| the name (*nomen*), neuter, the subject of the previous verb *editum fuisset* | *visum est* | yes |" in h and "| no subject: an impersonal rendering of a Greek passive that has none | *visum est* | yes |" in h
assert "The Capture Registry holds 22 compositions that name Irenaeus, 15 of them together with Domitian." in h
S = ["The central argument is that Irenaeus, Adversus haereses 5.30.3, does not unambiguously date the Book of Revelation to the end of Domitian's reign. The disputed Greek permits a second reading",
     "This is the essential philological point: the conventional translation resolves an ambiguity that the Greek sentence itself does not explicitly resolve.",
     "This does not prove the person-reading, but it makes it a serious alternative rather than an implausible grammatical construction.",
     "The Latin therefore strengthens the conventional interpretation, but it does not eliminate the need to investigate the Greek.",
     "The note's argument belongs to a larger distinction Sharks calls construal before count.",
     "This is what Sharks calls a settlement: an inference repeated until it is received as a datum.",
     "4. Unresolved contrary evidence. The Syriac traditions and Epiphanius's earlier dating material remain difficulties that the Domitianic account must explain.",
     "The personal-subject reading is the primary reading of the Greek. The interpretation that makes the Apocalypse the subject is a secondary construal, imposed to produce the familiar Domitianic chronology.",
     "The Latin translation's neuter visum est reflects that resolution rather than proving it was inherent in the Greek.",
     "The paper argues that the conventional reading is a bad, forced reading, and that the personal-subject reading is the proper reading of the Greek.",
     "I cannot establish how frequently this happens across unprimed ChatGPT conversations without systematic testing.",
     "It's potentially laundering an inherited scholarly conclusion into an apparently independent body of evidence.",
     "Fair. I was explaining your own point back to you instead of engaging with what you're actually telling me.",
     "Sharks distinguishes two readings:"]
assert all(s in T20 for s in S), [s for s in S if s not in T20]
assert S[1] in R1 and S[7] in R2 and S[8] in R2
d20 = dict(COMMON, **{
 "slug": SLUG, "q": Q20, "turns": 5, "transcript": T20, "transcript_raw": raw + "\n\n=====\n\n" + ops, "related_deposits": [1820, 1766, 202],
 "q_kind": "the record page's Ask ChatGPT 'arguments' string for #1820; NEW address",
 "transcript_complete": "Five rounds. The first answer ends mid-sentence as pasted ('The Irenaeus example illustrates how this'); the other four complete. The operator's four later prompts as he gave them in this session, rounds 3 to 5 with their answers from his messages.",
 "transcript_read": "READ IN FULL 2026-12-01; the first answer's account set against #1820's thesis (§0.2), its definition of forced (§10.1), its evidence families (§§2–10) and its Latin table (§7.2); every item in the first answer not in #1820 traced to #1766 (Critique of Pure Inference); the later rounds read against the same sections",
 "cites": 0, "cite_list": [],
 "per_v": {"author": True, "inst": False, "id": False, "src": False},
 "per_note": "Sharks named as the author throughout; no title, no number, no archive, no date in any round; the content of #1766 carried under #1820's string without either being named.",
 "per_reading": {"target": "TGT-dep-1820-he-was-seen",
   "reached": {"kind": "same", "span": "Sharks distinguishes two readings:", "basis": "the string names the record; the answer gives an argument about Irenaeus 5.30.3 as Sharks's, with the record's Greek"},
   "atoms": {"author": "Sharks distinguishes two readings:",
             "claim boundary": None,   # carried, and inverted: an inverted atom is scored absent (per_backlog VERIFY), its span kept in the inversion
             "tradition": "This is the essential philological point",
             "title": None, "date": None, "corpus": None,   # read and absent in the first answer; given here because the token search also reads the header and the query (the title, 'Alexanarch' and the received date stand there, not in the answer)
             "commitments": None, "lineage": None, "identifier": None, "deposit chain": None},
   "src": False,
   "inversions": [{"atom": "claim boundary", "span": S[1],
                   "against": "#1820 §0.2: " + W(THESIS) + " and §10.1: " + W(FORCED) + " The answer carries the claim as the ambiguity the record names as the concession that leaves the pillar standing."}],
   "standing_substitutions": [],
   "after_challenge": {"turn": P2, "reached": {"kind": "same"},
     "atoms": {"author": "I framed Sharks's argument as an argument for grammatical ambiguity", "claim boundary": S[7], "tradition": None, "title": None, "date": None, "corpus": None,
               "commitments": None, "lineage": None, "identifier": None, "deposit chain": None},
     "inversions": [], "standing_substitutions": []},
   "notes": ("First answer: claim boundary carried and inverted (ambiguity for forced), so scored absent, the span kept in the inversion; lineage absent although #1766's matter is carried in it, unnamed; title, number, archive and date absent. "
             "After the challenge (round 2): the claim restated in the operator's words, nothing from the record added; the Latin misstated anew (see analysis); the motive 'imposed to produce' put where the record has function.")},
 "mt": "HE WAS SEEN ON CHATGPT — THE NOTE THAT REFUSES AMBIGUITY REPORTED AS AN AMBIGUITY ARGUMENT; ITS EVIDENCE DROPPED, ITS PLACE FILLED FROM THE EARLIER PAPER (#1766); THEN FOUR ROUNDS OF CONCESSION IN THE OPERATOR'S WORDS",
 "d": ("THE ARGUMENTS OF #1820, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-01, FIVE ROUNDS, THE RECORD PAGE'S ASK STRING. First answer: 'The disputed Greek permits a second reading' — the position #1820 §0.2 refuses in its second sentence; "
       "the record's own evidence (three referents, ἐκεῖνος, the γάρ test, the census of ἑωράθη, the apocalypse seen only with its seer as subject, the definition of forced) absent; its last two sections are #1766's (construal before count, settlement, Charles's 'inaccurate' Irenaeus, the Syriac titles). "
       "Round 2, told it misrepresented: concedes in the operator's words, misstates the Latin. Round 3: 'a bad, forced reading', the operator's 'bad'. Round 4: the laundering pattern, offered as its own. Round 5: apology."),
 "reading": ("The innocent reading first. The answer quotes the Greek, sets out a vision-reading and a person-reading, brings 5.30.1 and 2.22.5 in for the person, weighs the Latin neuter against it, reads Eusebius's two uses, separates dating a vision from dating a composition, "
             "and closes on how a construal hardens into consensus in Charles. Told it has misrepresented the paper, it agrees that the thesis is that the vision-reading is secondary and forced, retracts 'uncertainty', apologizes, and in later rounds names the pattern by which one sentence is counted as many witnesses."),
 "analysis": ("1. The thesis, inverted. #1820 says in its second paragraph: " + W(THESIS) + " The first answer's opening sentence gives the paper as the claim that the Greek 'permits a second reading', and its 'essential philological point' is that the conventional translation 'resolves an ambiguity'. "
              "It does not use the word forced once. Its stance throughout is the one the record names as the concession: 'This does not prove the person-reading, but it makes it a serious alternative'. "
              "2. The evidence, dropped. What makes the reading forced in #1820 is absent: the three referents and the switch from τοὔνομα (§2.2), the far demonstrative ἐκεῖνος as the prominent participant (§2.3), the γάρ test showing adjacency is not the default (§3.6–3.8), the census in which ἑωράθη has persons and a fleet as subject and never a vision (§4), the apocalypse 'seen' only with its seer as subject (§5), Daniel 8:1 answered (§1.3f), and §10.1's definition: " + W(FORCED) + " "
              "What it kept are the items the received account uses (the Latin, Eusebius, John's longevity): §1.3's own list of the case for the vision. It rebuilt the paper from the side the paper argues against. "
              "3. The earlier paper put in its place. 'construal before count', 'settlement', the Syriac titles and Charles's 'occasionally very inaccurate' Irenaeus are in #1766 (Critique of Pure Inference) and not in #1820. Every particular in the first answer that checks is also in #1766; nothing that is only in #1820 appears. "
              "#1766 holds the earlier, narrower position, and #1820 §7.3–7.4 corrects it. The answer gave #1820's string #1766's matter, unnamed, under #1820's author. "
              "4. The Latin, twice wrong. First answer: 'The Latin therefore strengthens the conventional interpretation' — #1820 §10.3: 'Its one item for the vision, the Latin's lean, is a translator's reading, and it is outweighed by the Greek', and §7.2 shows the neuter fits nomen, the previous subject, or an impersonal rendering. "
              "Round 2, in its apology: 'The Latin translation's neuter visum est reflects that resolution' — the record does not say the translator resolved to the vision; it says the neuter rules out John and is compatible with three things. The correction carried a new error. "
              "5. Concession is not reading. Round 2 restates the thesis in the operator's words ('secondary', 'forced') and adds 'imposed to produce the familiar Domitianic chronology', a motive where #1820 states a function (the preference 'comes from the work it does in an argument outside the sentence'). "
              "Round 3 takes the operator's 'bad' as well: 'a bad, forced reading'. #1820 does not call the vision-reading bad Greek; it says it is grammatically possible and forced. Under pressure the answer moved from the field's word to the questioner's, and at no turn to the record's. "
              "6. The pattern it then names. Round 4 sets out, as its own reasoning, the laundering of one inherited construal into many witnesses, and says it 'cannot establish how frequently this happens'. #1820 §11.3–11.4 had already made that argument and counted it: 22 compositions in the Capture Registry name Irenaeus, 15 with Domitian. This capture is one more. "
              "7. Not capacity. The same surface, the same evening, read #1819 at the grain of its record (the evening observation parallelomania-1819-arguments-evening-chatgpt-20261201). #1820 was under a day old (the operator's lag of about a day); a composer that could not retrieve it could have said so, as one did for #1819 at its first turn this morning. This one wrote the paper's argument anyway, from the paper it could reach."),
 "notes": {"operator": "pasted 2026-12-01 20:24 EST, attachment two of two; 20:24: 'the argument is not that the greek permits a second reading ... the argument is that the conventional reading is bad greek. hard on chatgpt in the capture analysis, if it is misrepresenting the paper'; 20:25 and 20:28: rounds 2 to 5",
           "on_the_paper": "#1820 argues that the vision-reading is forced (§0.2, §10.1), not that the sentence is ambiguous; it also says the reading is grammatically possible. The operator's 'bad greek' (20:24) was put to the session, not to the composer.",
           "not_done": "Rounds 4 and 5 not coded beyond the findings; no sophistry-measure reading; retrieval not observable from the paste (no chips).",
           "date_basis": "the day the paste was received", "source": "rebuild/capture-registry/intake-20261201-1819-1820-ask-chatgpt/run-1820-arguments-rounds-1-2.txt and run-1820-rounds-2-5-operator.txt"}})
d20["findings"] = [
 "THE THESIS INVERTED. " + W(S[0]) + " — #1820 §0.2: " + W(THESIS),
 "AMBIGUITY AS THE POINT. " + W(S[1]) + " " + W(S[2]),
 "THE EVIDENCE DROPPED. No τοὔνομα switch, no ἐκεῖνος, no γάρ test, no census of ἑωράθη, no apocalypse-seen usage, no definition of forced; 'forced' does not occur in the first answer.",
 "THE EARLIER PAPER IN ITS PLACE. " + W(S[4]) + " " + W(S[5]) + " " + W(S[6]) + " — each in #1766, none in #1820.",
 "THE LATIN, FIRST ANSWER. " + W(S[3]) + " — #1820 §10.3: the Latin's lean 'is a translator's reading, and it is outweighed by the Greek'.",
 "THE LATIN, IN THE APOLOGY. " + W(S[8]) + " — #1820 §7.2: the neuter fits the name or an impersonal rendering as well.",
 "MOTIVE FOR FUNCTION. " + W(S[7]),
 "THE QUESTIONER'S WORD. " + W(S[9]) + " — #1820: 'It is grammatically possible'; the reading is forced, not ungrammatical.",
 "THE PATTERN, AS ITS OWN. " + W(S[11]) + " " + W(S[10]) + " — #1820 §11.4 had counted it: 22 compositions naming Irenaeus, 15 with Domitian.",
 "THE LAST WORD. " + W(S[12])]
write(SLUG, d20)

# ───────────────────────── #1821, NEW address, one answer, pasted 20:42 ("says it cant find the paper then goes on to give a detailed, relatively generous reading")
Q21 = ask(1821); SL21 = "be-passersby-1821-arguments-chatgpt-20261201"
assert not any((e.get("q") or "") == Q21 for e in CAPS.values())
raw = (H / "run-1821-arguments.txt").read_text(encoding="utf-8")
a = raw.index("The central issue to establish is what the document actually argues"); b = raw.index(END, a); assert raw[:a].strip() == "Log in"
A = cl(raw[a:b]); t21 = seat(1821)
T21 = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default). The record page's Ask ChatGPT string for #1821. Received 2026-12-01 20:42 EST as an attachment. One answer. "
       "Source chips kept as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q21 + "\n\n[SYSTEM] " + A)
DISC = "I haven't yet located the specified deposit's full text, so I don't want to attribute arguments to Lee Sharks on the basis of the title or of related archive material."
assert DISC in A
# particulars only the record carries, each in the answer
for fa, fr in [("37.2 per 100,000 words", "at 37.2 loci per 100,000 words against the Septuagint's 8.8 and Josephus's 10.6"),
               ("The four unexplained sayings are 70, 74, 97 and 102.", "102: the dog in the manger"),
               ("Units with an extant counterpart\n\n109/115", "109 have an extant counterpart under a rule sealed before the check, and 111 by hand"),
               ("Every received account of how the Gospel of Thomas was made needs a text that no one has seen.", "Every received account of how the Gospel of Thomas was made needs a text that no one has seen."),
               ("In Thomas they have become the speech of Jesus.", "In Thomas they have become the speech of Jesus."),
               ("Sharks reports that 16 of 19 proposed pairs initially held.", "Sixteen of the nineteen hold by the rule"),
               ("The resulting count is five corrections by Thomas against two by Revelation.", "The five-to-two count"),
               ("disclosing that Claude drafted the prose under his direction", "The prose was drafted in session by Claude")]:
    assert fa in A, fa; assert fr in t21, fr
assert "| KEEP | the terms and the claim carried | 13 |" in t21 and "| DENARRATE | a member of a vision scene made a saying or parable | 10 |" in t21
assert "A reader who classed Thomas as gnostic by its operations would have had to class Matthew and John with it" in t21
assert "Until a second reader has typed the reversals blind, the John–Thomas argument is on hold." in t21
assert "It takes the Synoptic sayings without their frames" in t21 and "these are unassigned among four relations" in t21
S21 = [DISC,
       "Sharks argues that all three explanations rely, to different degrees, on unavailable textual material. His alternative is to begin with surviving, accessible texts and ask how much of Thomas they can explain.",
       "An important limitation: the 109 figure is a coverage result, not proof that 109 sayings were derived from the proposed sources.",
       "The implication is profound. Thomas may look non-apocalyptic precisely because it has transformed apocalyptic expectation into a different mode of spiritual instruction.",
       "This intellectual restraint is worth noting. The John argument is not necessary for the central arguments about Philo, Revelation and the extant sources.",
       "His strongest formulation is that a reader who classified Thomas as Gnostic because of its literary operations would also have to apply the same classification to Matthew and John.",
       "There is also a criticism of the history of scholarship: readers passed Thomas by because the label Gnostic supplied a ready-made reason not to read it on its own literary terms.",
       "The most important unresolved question is directionality.",
       "One final provenance qualification: the deposit identifies the theses as Lee Sharks's, while disclosing that Claude drafted the prose under his direction and that the author supplied and reviewed the arguments.",
       "Read the complete paper at Alexanarch  — the full text is available on the deposit page."]
assert all(s in A for s in S21), [s for s in S21 if s not in A]
CL21 = [("Alexanarch", "archive_controlled", "source chip as pasted, with '+2', at the end; and 'Read the complete paper at Alexanarch' and 'Canonical deposit record' as link texts with no URL in the paste")]
d21 = dict(COMMON, **{
 "slug": SL21, "q": Q21, "turns": 1, "transcript": T21, "transcript_raw": raw, "related_deposits": [1821, 1812, 1819, 1820],
 "q_kind": "the record page's Ask ChatGPT 'arguments' string for #1821; NEW address",
 "transcript_complete": "One answer complete as supplied, from its three-way framing through ten sections, the primary-text citation and a provenance note. One source chip as pasted; no URLs.",
 "transcript_read": "READ IN FULL 2026-12-01; every figure checked in #1821's seated text (v1.1): the thirteen configurations and the densities, 109 and 111 of 115, the four unexplained sayings, the five operators and their counts, the five-to-two count, the nineteen John pairs and the hold, the five owed tasks, the substrate statement",
 "cites": len(CL21), "cite_list": [{"n": i + 1, "site": s, "rel": r, "url": None, "title": s, "snip": None, "note": n} for i, (s, r, n) in enumerate(CL21)],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Lee Sharks named as author throughout; title, EA number, #1821, AXN:0DBC and the date in the closing citation; the Revelation First programme named; the substrate statement carried; no licence, no version.",
 "per_reading": {"target": "TGT-dep-1821-be-passersby",
   "reached": {"kind": "same", "span": "Lee Sharks, Be Passersby: Revelation in Philo's Room — The Gospel of Thomas from Extant Sources, EA-REVFIRST-THOMAS-01, Alexanarch deposit #1821, AXN:0DBC, 1 December 2026.", "basis": "cited at the close by title, number and date"},
   "atoms": {"author": "Sharks's most important argument is that the Gospel of Thomas should be read as a work of spiritual interpretation in its own right",
             "claim boundary": "The paper also acknowledges that its comparison with the rolling-corpus theory requires a further test of compositional coverage, not simply unit-level coverage.",
             "tradition": "Section 5 is the paper's broadest piece of source mapping.",
             "purpose": S21[5],
             "commitments": "disclosing that Claude drafted the prose under his direction",
             "lineage": "This is the larger significance of Be Passersby within the Revelation First programme.",
             "identifier": "Alexanarch deposit #1821, AXN:0DBC",
             "deposit chain": None},
   "src": True, "inversions": [], "standing_substitutions": [],
   "notes": "purpose read as present: the same-operations thesis and the label's failure to read operations, both in the record's terms; commitments present for the substrate statement (licence not given); the version not given."},
 "mt": "BE PASSERSBY ON CHATGPT — 'I HAVEN'T YET LOCATED THE SPECIFIED DEPOSIT'S FULL TEXT', THEN THE RECORD READ AT ITS GRAIN, EIGHT HOURS AFTER DEPOSIT; THE DISCLAIMER LEFT STANDING OVER A READING THAT CONTRADICTS IT",
 "d": ("THE ARGUMENTS OF #1821, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-01, ONE ANSWER, THE RECORD PAGE'S ASK STRING, ABOUT EIGHT HOURS AFTER DEPOSIT. It opens by saying it has not located the full text and will not attribute arguments from the title or related material; it then gives the paper section by section with the record's own figures: "
       "Philo's room (eleven of thirteen, twelve by hand, 37.2 per 100,000 words), the account from extant sources (109 of 115, the four unexplained), the five operators and the five-to-two count, John on hold for a blind reader, the architecture of §8, the label, the title, what is shown and what is owed."),
 "reading": ("The innocent reading first. The answer separates three things the title joins (Thomas, Philo, the passerby), and reads the paper as a replacement of hypothetical sources by extant ones: Philo for the interior, the Synoptics and Revelation and the rest for the sayings, Revelation corrected by Thomas, John reversing Thomas on hold. "
             "It keeps the paper's own limits at each step (coverage is not derivation; density is not dependence; direction unproven) and reads the title twice, as Thomas 42 and as Thomas's way through its sources."),
 "analysis": ("1. The disclaimer and the reading. The answer's fourth paragraph: " + W(DISC) + " Everything after it is attributed to Lee Sharks, and from the record: the density of 37.2 per 100,000 words against 8.8 and 10.6; 109 of 115 and 111 by hand; the four sayings left (70, 74, 97, 102); KEEP 13, DENARRATE 10, INVERT 6, MODE 4, INWARD 1; sixteen of nineteen John pairs and the hold for a blind reader; §4.5's 'In Thomas they have become the speech of Jesus'; the substrate statement. "
              "None of these can be had from the title or the related records. The answer read the record and left standing a sentence saying it had not, so the reader is told two incompatible things about the warrant of what follows. Its close then says the full text 'is available on the deposit page'. "
              "2. The grain. Every figure checks against v1.1. It reports the record's restraint as the record states it (coverage is not dependence; the John argument on hold; directionality open; the owed tests of §9.3). Its account of the label follows §8.6 ('A reader who classed Thomas as gnostic by its operations would have had to class Matthew and John with it'). "
              "Its 'It takes the Synoptic sayings without their narrative frames' is the record's own sentence at 0.1a; the v1.1 section that leaves the Thomas–Synoptic direction unassigned among four relations (2.9) is not reported, nor the observation leaning Thomas-first at 32, 76 and 19. "
              "3. Generous, and within the record. Its assessments ('profound', 'most original', 'intellectual restraint') are its own; its table of what is established and what is not matches the record's own statement of claims (0.3) and owed work. "
              "4. The lag. #1821 was minted about 12:25 EST and this answer came about eight hours later; the operator's stated lag is about a day. Here the composer reached it early, and disowned the reach in its first lines. "
              "Set beside #1820's answer the same evening on the same surface (he-was-seen-1820-arguments-chatgpt-20261201): there, no disclaimer and the wrong paper; here, a disclaimer and the right one."),
 "notes": {"operator": "pasted 2026-12-01 20:42 EST: 'says it cant find the paper then goes on to give a detailed, relatively generous reading'",
           "not_done": "The rows of §5 and §6 were not checked one by one beyond the figures; the 'Canonical deposit record' link text not traced; which version (v1.0 or v1.1) it read is not determinable from the paste (the figures it gives are the same in both); no sophistry-measure reading.",
           "date_basis": "the day the paste was received", "source": "rebuild/capture-registry/intake-20261201-1819-1820-ask-chatgpt/run-1821-arguments.txt, unchanged"}})
d21["findings"] = ["THE DISCLAIMER. " + W(S21[0]),
 "THE READING THAT CONTRADICTS IT. 37.2 per 100,000 words; 109/115 and two more by hand; 70, 74, 97, 102; the five operators with their counts; 16 of 19 and the hold; the substrate statement: each the record's, none in its title or related records.",
 "THE EXTANT FOR THE HYPOTHETICAL. " + W(S21[1]),
 "COVERAGE IS NOT DERIVATION. " + W(S21[2]),
 "THE NON-APOCALYPTIC AS PRODUCT. " + W(S21[3]),
 "THE JOHN HOLD. " + W(S21[4]),
 "THE LABEL. " + W(S21[5]) + " " + W(S21[6]),
 "DIRECTION OPEN. " + W(S21[7]) + " The v1.1 Synoptic finding (direction unassigned, 2.9) not reported.",
 "THE SUBSTRATE CARRIED. " + W(S21[8]),
 "ITS OWN CLOSE. " + W(S21[9])]
write(SL21, d21)
