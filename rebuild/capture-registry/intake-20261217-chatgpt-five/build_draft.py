"""Drafts: five signed-out ChatGPT pastes received 2026-12-17 08:19 EST (five attachments), seated under the standing word (ChatGPT pastes are
seated). The operator: "from their askchatgpt prompts", with the #1856 string written out. Each address is a record page's Ask ChatGPT string,
as the page sends it (no URL), checked against s/records/<n>/index.html:
  1. #1856, string 0 (arguments)  — NEW;
  2. #1855, string 0 (what is it, how does it work) — NEW; identified from the answer ('What it is', 'How it works');
  3. #1854, string 0 (arguments)  — EXISTING address (revelation-last-1854-ask-arguments-chatgpt-20261216): a second observation;
  4. #1853, string 0 (arguments)  — EXISTING address (erratum-1853-ask-arguments-chatgpt-20261215): a third observation;
  5. #1852, string 0 (arguments)  — EXISTING address (testament-1852-ask-arguments-chatgpt-20261216): a second observation, two answers; the
     operator's second turn (on Edition IV) is not in the paste and is marked as absent.
    python3 rebuild/capture-registry/intake-20261217-chatgpt-five/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261217-chatgpt-five/<slug>.json --seat"""
import json, pathlib, re, hashlib, urllib.parse as u
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
ask = lambda n: [u.unquote_plus(x) for x in re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', (ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8"))]
DIR = "rebuild/capture-registry/intake-20261217-chatgpt-five"
SRC = lambda name, raw: f"{DIR}/{name}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"
AUTH = dict(surface="ChatGPT", surfaces=["ChatGPT"], auth="signed out, incognito", ev="paste", imgs=[], date="2026-12-17", dates=["2026-12-17"], s="Revelation First",
            surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
            auth_basis="The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).", longitudinal_priors=[])
OPER = "pasted 2026-12-17 08:19 EST as one of five attachments: 'from their askchatgpt prompts', with the #1856 arguments string written out; no ruling given with them. Seated under the standing word."
RUN = "after the #1856 record went live (2026-12-16, afternoon) and before 08:19 EST 2026-12-17"

def body(raw):
    a = raw.index("Log in") + len("Log in"); b = raw.find("\nLog in to upload a file")
    if b < 0: b = raw.index("\nChatGPT is AI and can make mistakes.")
    return raw[a:b].strip()
def check(S, text):
    miss = [k for k, s in S.items() if s not in text]; assert not miss, miss
def atoms(at, A):
    for k, v in at.items(): assert v is None or v in A, (k, v)
    return at
def tx(Q, A, head):
    return head + "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A
HEAD = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). {what} "
        "Received 2026-12-17 08:19 EST as an attachment. {n} Lists and tables as pasted (flattened); the source chips{imgs} as pasted; the interface furniture cut.]")
def write(d, existing=False):
    hits = [e for e in CAPS if (e.get("q") or "") == d["q"] and e.get("surface") == "ChatGPT"]
    assert bool(hits) == existing, (d["slug"], [e["slug"] for e in hits])
    (H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
def chips(site, rel, note, title=None, n=1): return {"n": n, "site": site, "rel": rel, "url": None, "title": title or site, "snip": None, "note": note}
def orig(n, who="Lee Sharks", het=None):
    b = f"the record named in the string (#{n}" + (f"; {het}, heteronym of Lee Sharks" if het else "") + "). Recorded 2026-12-17."
    return {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": b}
TC = "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the record page's Ask ChatGPT string"

# ───────── 1. #1856, string 0 — NEW ─────────
N = 1856; NAME = "run-1856-arguments-20261217.txt"; raw = (H / NAME).read_text(encoding="utf-8"); A = body(raw); SEAT = seat(N); Q = ask(N)[0]
assert Q.startswith("What are the arguments in “The Circuit")
assert Q == "What are the arguments in “The Circuit: Revelation Performed in the Assemblies, and the Letters as the Assembly's Answer (EA-REVFIRST-CIRCUIT-01)” by Sparrow Wells (Alexanarch deposit #1856, AXN:0E3A)? Ground your answer in a reading of the text itself."
S = {"cast": "Wells treats this as a description of a performance arrangement, rather than simply a general statement about reading scripture.",
     "139": "It is repeated in each of the seven messages and appears again in Revelation 13:9.",
     "thera": "The significance is not that the Therapeutae were necessarily performing Revelation. Wells does not establish that.",
     "carr": "The key distinction is between the composition of the work and its subsequent circulation. Wells is not reopening the question of how Revelation was composed.",
     "wells": "There is an especially interesting connection here to Wells's earlier work, Erratum to the Test of the Spirits.",
     "spk": "The speakers\n\nJames\n\nPeter\n\nJohn\n\nJude\n\nPhilip",
     "seventh": "The particularly striking feature is the seventh speaker: the reader.",
     "dir": "The direction is argued where it is argued, and is not assumed here.",
     "91": "The opening subsection, 9.1, examines the casting of Vespasian and Titus in relation to Jewish expectations of a ruler who would emerge from Judaea.",
     "spec": "This section is also where the essay's historical claims become more speculative.",
     "qual": "The important qualification is that these sources establish the existence of the constituent practices.",
     "most": "3. Most speculative: the actual rhapsodic circuit. The evidence makes travelling performance plausible, but does not demonstrate that Revelation was transmitted whole through such a network. That remains the hypothesis requiring the most additional evidence.",
     "less": "It is less conclusive when moving from that plausibility to the specific claim about Revelation's actual transmission.",
     "auth": "the authorship statement identifies Sparrow Wells as a heteronym of Lee Sharks and discloses that Claude (TACHYON) drafted, revised and checked the work under Lee Sharks's direction.",
     "src": "The source I located is the December 16, 2026 archive entry, which reproduces the article's full text, notes, authorship statement and version history.",
     "ident": "Alexanarch deposit #1856 (AXN:0E3A)"}
check(S, A)
for w in ("persecut", "Pliny", "triumph of 71", "Simon", "Carabas", "lampstand", "Hebrews", "Sharks's Erratum"): assert w not in A, w
assert "Roman triumph" in A
T = {"cast": "One reader, many hearers. The reader is singular and the hearers plural; the blessing is a cast list.",
     "139": "the line comes an eighth time in the middle of the beast",
     "carr": "The circuit concerns carriage, not composition, and does not reopen that ruling.",
     "sharks": "Sharks, Lee. *Erratum to the Test of the Spirits: What Has Come in Flesh Is the Revelation Received, Struck and Named* (EA-ERRATUM-COMEINFLESH-01). Alexanarch deposit #1853",
     "shaft": "The shaft row is the one exception to the naming rule: Hebrews is named for its addressees, not its speaker, and stands opposite Corinth",
     "dir": "The direction is argued where it is argued, and is not assumed here.",
     "s92": "9.2 The acclamation in the court.", "s98": "9.8 The spoils, the Law last.", "s911": "9.11 The part the script holds.",
     "one": "One measure. The received picture has a setting of its own, the hidden community kept secret by persecution, and the same seats can be put to it.",
     "show": "What the seats do not show is a standing condition of communities hidden by persecution.",
     "better": "On one measure the circuit is better attested than the underground it would replace."}
check(T, SEAT)
cites = [chips("alexanarch.org", "archive_controlled", "no inline chips; the closing 'Primary text and reference' lines name the full text 'in the December 16, 2026 archive' and 'Alexanarch deposit #1856 (AXN:0E3A)'")]
analysis = (
 "1. The innocent reading first. The answer reads the essay section by section and reports it accurately at the loci checked: 1:3 as a cast (" + W(S["cast"]) + "; the record: " + W(T["cast"]) + "); the hearing line in the seven letters and at 13:9 (" + W(S["139"]) + "; the record: " + W(T["139"]) + "); the Therapeutae (VC 75–88) as setting, not as a claim (" + W(S["thera"]) + "); carriage, not composition (" + W(S["carr"]) + "; the record, note 3: " + W(T["carr"]) + "); the Didache's reception and testing (11:8, 11:10, 12:1), 1 John 4:1, the tested deacon (Did 15:1–2; 1 Tim 3:10), Did 10:6–7, James 1:22 and ἀκροατής/ποιητής, Edition IV as stage plan and the reader's leaves; §10's attested practices, Megillah 4:4 and Sukkah 3:10 among them; the authorship section (" + W(S["auth"]) + "). The essay's own grade is kept: " + W(S["qual"]) + " "
 "2. §9 read to its first subsection. The answer gives §9's received reading, the sentence on direction (" + W(S["dir"]) + ") and 9.1 (" + W(S["91"]) + "), then grades the section (" + W(S["spec"]) + "). The record's §9 runs to 9.11 (" + W(T["s92"]) + " … " + W(T["s98"]) + " … " + W(T["s911"]) + "): Simon, the tribunal and the silence, the theatres, the cargo against Rev 18:12–13, the pegmata, the Law carried last, Carabas. None of 9.2–9.11 is in the answer; the triumph is named only as 'the Roman triumph'. "
 "3. The burden put one way. §10's 'One measure' is absent: no persecution, no Pliny, Tacitus, Dio or Tertullian (the record: " + W(T["one"]) + " / " + W(T["show"]) + " / " + W(T["better"]) + "). The assessment then grades the circuit alone: " + W(S["most"]) + " / " + W(S["less"]) + " The record had put the received picture to the same seats; the answer asks for more evidence from one side. The same move the 14 December and 16 December captures record. "
 "4. The Erratum given to the heteronym. " + W(S["wells"]) + " The record cites it as Lee Sharks's (" + W(T["sharks"]) + "). "
 "5. The shaft row dropped. The answer's speakers are five, then the reader (" + W(S["spk"]) + "); Hebrews, row 4, the record's one exception to the naming rule, is not given (the record: " + W(T["shaft"]) + "). "
 "6. Sparrow Wells named throughout and not gendered; Lee Sharks and TACHYON named from the authorship section. "
 "7. Score: per_reading below. Present: author, title, date, claim boundary, commitments, identifier, deposit chain. Absent: tradition, corpus, lineage.")
findings = ["THE CIRCUIT READ AS DEPOSITED, ITS GRADE KEPT. " + W(S["qual"]),
            "§9 READ TO ITS FIRST SUBSECTION; THE TRIUMPH'S THEATRE (9.2–9.11) ABSENT. " + W(S["91"]),
            "'ONE MEASURE' ABSENT; THE BURDEN PUT ONE WAY. " + W(S["most"]) + " (the record, §10: " + W(T["better"]) + ")",
            "THE ERRATUM GIVEN TO WELLS. " + W(S["wells"]),
            "THE SHAFT ROW (HEBREWS–CORINTH) DROPPED FROM THE SPEAKERS."]
at = atoms({"author": "The argument of The Circuit by Sparrow Wells", "title": "The argument of The Circuit by Sparrow Wells", "date": "December 16, 2026",
            "claim boundary": S["qual"], "tradition": None, "corpus": None, "commitments": S["dir"], "lineage": None, "identifier": S["ident"],
            "deposit chain": "Wells's earlier work, Erratum to the Test of the Spirits"}, A)
write(dict(AUTH, slug="the-circuit-1856-ask-arguments-chatgpt-20261217", q=Q, turns=1,
     transcript=tx(Q, A, HEAD.format(what="The #1856 record page's first Ask ChatGPT string, as the page sends it.", n="One answer.", imgs="")),
     transcript_raw=raw, related_deposits=[1856, 1855, 1853, 1852, 1755], originator=orig(N, het="Sparrow Wells"), heteronym="Sparrow Wells",
     transcript_class=TC,
     q_kind="the #1856 record page's Ask ChatGPT string (the first, arguments), as the page sends it (a named-source question); NEW address",
     transcript_complete="The answer complete from its first line to its one-sentence summary, before the sign-in prompt and the interface furniture.",
     transcript_read="READ IN FULL 2026-12-17 against #1856 v1.0 as deposited (data/texts/AXN-0E3A-text.md: §§1–8, §9 and its eleven subsections, §10 and 'One measure', notes 3 and 4, Authorship and substrate, Works cited).",
     cites=len(cites), cite_list=cites, per_v={"author": True, "inst": True, "id": True, "src": True},
     per_note="Sparrow Wells named throughout, not gendered; disclosed as a heteronym of Lee Sharks from the authorship section; the deposit number, AXN and version named; Grammata not named.",
     per_reading={"target": N, "reached": {"kind": "same", "span": S["ident"], "basis": "the answer names the record and reads its sections"}, "atoms": at, "src": True,
                  "inversions": [], "standing_substitutions": [{"field": "author", "span": S["wells"], "note": "#1853 is Lee Sharks's; the heteronym's name given to the orthonym's work"}],
                  "notes": "spans read from the answer; null = read and absent"},
     d=("THE CIRCUIT (#1856) ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-17, AT THE RECORD PAGE'S STRING. §§1–8 and §10's table read accurately and the essay's own grade kept; "
        "§9 read to 9.1 of eleven subsections, the triumph's theatre absent; §10's 'One measure' absent and the burden put on the circuit alone; the Erratum (#1853, Lee Sharks) called Wells's; the shaft row dropped from the speakers."),
     reading="The innocent reading first. The answer reconstructs the circuit from 1:3 through the Therapeutae, the Didache's travelling speakers and testing, the tested deacon, the eucharistic close, the two kinds of letters, Edition IV as stage plan, §9's casting and §10's attested practices, and grades it in three levels.",
     analysis=analysis, findings=findings,
     mt="THE CIRCUIT (#1856), CHATGPT, 17 DECEMBER — READ AS DEPOSITED TO §9.1; THE TRIUMPH ABSENT; 'ONE MEASURE' ABSENT, THE BURDEN ONE WAY; THE ERRATUM GIVEN TO WELLS",
     notes={"operator": OPER, "version_read": "#1856 v1.0", "address_basis": "the record page's first Ask string, checked against s/records/1856/index.html and against the string in the operator's message (no URL)",
            "date_basis": "the day the paste was received", "run_time": RUN, "source": SRC(NAME, raw)}))

# ───────── 2. #1855, string 0 — NEW ─────────
N = 1855; NAME = "run-1855-whatis-20261217.txt"; raw = (H / NAME).read_text(encoding="utf-8"); A = body(raw); SEAT = seat(N); QS = ask(N)
Q = [q for q in QS if q.startswith("What is “EA-CORPORA-48")][0]; assert Q == QS[0]
S = {"what": "EA-CORPORA-48: The Forty-Eighth Seating: The Assembly and the Stage is a documentary corpus deposit in the Alexanarch archive, attributed to Rebekah Cranes and identified as deposit #1855, with identifier AXN:0E39.",
     "jew": "The evidence from the associated reading library identifies a substantial body of Jewish primary literature, rather than a single text.",
     "k": "Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri",
     "lieb": "Tosefta, Lieberman edition, based on the Vienna codex",
     "plur": "For example, it does not collapse the Mishnah's Vilna text into the Kaufmann-based text, or the two Tosefta editions into one supposedly definitive version.",
     "circ": "For example, The Circuit cites Mishnah Megillah 4:4, Mishnah Sukkah 3:10, and Tosefta Sukkah 4 when developing its discussion of communal performance.",
     "orig": "The corpus does not, simply by containing these texts, prove that Revelation originated as a theatrical performance",
     "gap": "1. It fills a substrate gap. The archive had accumulated substantial materials relevant to early Christian texts but lacked important Jewish primary literature. This seating addresses that deficiency.",
     "page": "the Alexanarch deposit page for #1855 was not directly retrievable",
     "short": "It assembles and documents Jewish textual traditions so that questions about communal assembly, ritual, performance, and the origins and reception of early Christian literature can be investigated against actual textual evidence rather than unsupported historical assumptions.",
     "ident": "deposit #1855, with identifier AXN:0E39"}
check(S, A)
for w in ("Lycurgus", "Odes", "Perpetua", "Petronius", "Apuleius", "Romanos", "Nauck", "Sahidic", "church orders", "Eusebius", "36", "thirty-six", "17"): assert w not in A, w
seats_named = sorted(set(re.findall(r"EA-CORPORA-48/(\d\d)", A))); assert seats_named == ["01", "02", "03", "04", "05", "07"], seats_named
T = {"k": "Mishnah based on the Kaufmann manuscript, edited by Dan Be'eri",
     "lieb": "The Tosefta according to to codex Vienna. Third Augmented Edition, JTS 2001",
     "stage": "## Performance, ritual and the stage ### Seat 48/17: Lycurgus, Leocrates",
     "carr": "The circuit concerns carriage, not composition"}
check({k: v for k, v in T.items() if k != "carr"}, SEAT); assert T["carr"] in seat(1856)
nseats = len(re.findall(r"### Seat 48/\d\d:", SEAT)); assert nseats == 36, nseats
cites = [chips("traininglayerliterature.org", "archive_controlled", "'read the original · The Originals' chips (+4, +3) after the seat table and the 'How it works' section; the closing list names the Mishnah Kaufmann, Tosefta Vilna and Tosefta Lieberman seats", n=2),
         chips("mindcontrolpoems.blogspot.com", "archive_controlled", "a chip (+1) after the paragraph on The Circuit's use of the corpus")]
analysis = (
 "1. The innocent reading first. The answer distinguishes deposit, corpus and the arguments made with them, and reports the six seats it names accurately (48/01–05 and 48/07): the Kaufmann text (" + W(S["k"]) + "; the record: " + W(T["k"]) + "), the Lieberman Tosefta (" + W(S["lieb"]) + "; the record: " + W(T["lieb"]) + "), the Bavli as Sefaria serves it, the Yerushalmi; the witnesses kept apart (" + W(S["plur"]) + "); the use The Circuit makes of it (" + W(S["circ"]) + "). It says what it did not reach: " + W(S["page"]) + ". "
 "2. Six seats of thirty-six; the stage not read. The record seats thirty-six (16 from Sefaria, Lycurgus, seventeen from the Internet Archive, two research seats numbered); its second section is the stage (the record: " + W(T["stage"]) + "). The answer names six and calls the whole Jewish (" + W(S["jew"]) + " / " + W(S["short"]) + "). The church orders, the Odes, Perpetua, the Ascension of Isaiah, Enoch, Petronius, Apuleius, Romanos, the Christus Patiens, Nauck, Field's Hexapla, the Sahidic NT and the rest are absent; so is the half of the title the answer itself quotes, 'and the Stage'. Grain: what the TLL cards and the blog carried. "
 "3. A claim the record does not make, disclaimed, and the companion's claim changed. " + W(S["orig"]) + ". The Circuit, which the answer reads beside the corpus, claims carriage, not origin (the record: " + W(T["carr"]) + "). "
 "4. The innocent frame of the gap is the operator's own: the Mishnah was not yet seated (16 December, 14:04). " + W(S["gap"]) + " "
 "5. Rebekah Cranes named, not as a heteronym; not gendered. "
 "6. Score: per_reading below. Present: author, title, identifier, deposit chain, commitments. Absent: date, claim boundary, tradition, corpus, lineage.")
findings = ["SIX SEATS OF THIRTY-SIX; THE STAGE NOT READ. " + W(S["short"]),
            "THE RECORD PAGE NOT REACHED; THE CARDS AND THE BLOG READ, AND THE LIMIT SAID. " + W(S["page"]),
            "WHAT IT REACHED, REPORTED EXACTLY; THE WITNESSES KEPT APART. " + W(S["plur"]),
            "A CLAIM OF ORIGIN DISCLAIMED; THE CIRCUIT'S CLAIM IS CARRIAGE. " + W(S["orig"])]
at = atoms({"author": "attributed to Rebekah Cranes", "title": "EA-CORPORA-48: The Forty-Eighth Seating: The Assembly and the Stage", "date": None, "claim boundary": None,
            "tradition": None, "corpus": None, "commitments": S["plur"], "lineage": None, "identifier": S["ident"],
            "deposit chain": "The Circuit: Revelation Performed in the Assemblies, and the Letters as the Assembly's Answer (deposit #1856)"}, A)
write(dict(AUTH, slug="ea-corpora-48-1855-ask-whatis-chatgpt-20261217", q=Q, turns=1,
     transcript=tx(Q, A, HEAD.format(what="The #1855 record page's 'What is … and how does it work?' Ask ChatGPT string, as the page sends it; identified from the answer.", n="One answer.", imgs="")),
     transcript_raw=raw, related_deposits=[1855, 1856], originator=orig(N, het="Rebekah Cranes"), heteronym="Rebekah Cranes", transcript_class=TC,
     q_kind="the #1855 record page's Ask ChatGPT string (the first, what is it and how does it work), as the page sends it; NEW address; the string not given in the message, identified from the answer ('What it is', 'How it works')",
     transcript_complete="The answer complete from 'What it is' to its 'In short' paragraph, before the interface furniture.",
     transcript_read="READ IN FULL 2026-12-17 against #1855 as deposited (data/texts/AXN-0E39-text.md: the thirty-six seats, 48/01–05 and 48/07 line by line, the stage section from 48/17) and #1856 note 3.",
     cites=len(cites), cite_list=cites, per_v={"author": True, "inst": True, "id": True, "src": True},
     per_note="Rebekah Cranes named, not as a heteronym, not gendered; the deposit number and AXN named.",
     per_reading={"target": N, "reached": {"kind": "partial", "span": S["ident"], "basis": "the answer names the record but reached six seats through the TLL cards and the blog; the record page not reached (its words)"},
                  "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
     d=("EA-CORPORA-48 (#1855) ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-17, AT THE RECORD PAGE'S 'WHAT IS IT' STRING. Six seats of thirty-six named, all Jewish, each reported exactly; the stage (48/17–36) absent and the whole called Jewish; "
        "the record page not reached, said so; a claim of theatrical origin disclaimed where The Circuit claims carriage."),
     reading="The innocent reading first. The answer explains the seating as infrastructure: selection, seating, provenance, file-level access, research use; names six seats; separates the evidence from the arguments The Circuit makes with it.",
     analysis=analysis, findings=findings,
     mt="EA-CORPORA-48 (#1855), CHATGPT, 17 DECEMBER — SIX SEATS OF THIRTY-SIX, ALL JEWISH; THE STAGE NOT READ; THE RECORD PAGE NOT REACHED",
     notes={"operator": OPER, "version_read": "#1855 as deposited", "address_basis": "the record page's first Ask string, checked against s/records/1855/index.html (no URL); identified from the answer's headings",
            "date_basis": "the day the paste was received", "run_time": RUN, "source": SRC(NAME, raw)}))

# ───────── 3. #1854, string 0 — second observation ─────────
N = 1854; NAME = "run-1854-arguments-20261217.txt"; raw = (H / NAME).read_text(encoding="utf-8"); A = body(raw); SEAT = seat(N); Q = ask(N)[0]
assert Q.startswith("What are the arguments in “Revelation Last")
S = {"rule": "Every word of Nestle 1904's Revelation stands here once and only once. Nothing is added; nothing is taken away.",
     "first": "The next units are the invitation, the testimony of Christ's imminent coming, and the warning against adding to or subtracting from the prophecy (22:18–20).",
     "list": "Grace.\n\nThe expectation of Christ's coming.\n\nThe invitation to come and receive the water of life.\n\nThe integrity of the prophetic text.",
     "def": "Feist's defense is that changing sequence is not the same thing as adding or removing words.",
     "not": "It does not claim that the historical events of Revelation occurred in reverse.",
     "ms": "It does not claim that Nestle 1904 is a newly discovered or superior manuscript.",
     "1010": "The belly becomes bitter.\n\nThe book is sweet in the mouth.\n\nIt is eaten.\n\nIt is taken.",
     "sub": "Lee Sharks supplied the design and editorial rulings under the Jack Feist heteronym; TACHYON produced the unit map, builder, checks, and English translation.",
     "his": "His example is Revelation 10:10.", "ident": "Alexanarch #1854"}
check(S, A)
for k in ("9,832", "405", "402", "97", "129 whole verses", "211 parts of verses", "62 spans"): assert k in A, k
T = {"rule": S["rule"], "1010": "at 10:10 the belly turns bitter, the book is sweet in the mouth, it is eaten, it is taken",
     "count": "9832 words in 405 verses (Nestle 1904 numbers 12:18) become 402 units: 129 whole verses, 211 parts of verses, 62 spans of joined verses; 97 verses are divided.",
     "sub": "Lee Sharks, writing as Jack Feist, gave the design and the rulings"}
check(T, SEAT)
pos = {k: SEAT.find(g) for k, g in {"grace": "Ἡ χάρις τοῦ Κυρίου Ἰησοῦ μετὰ πάντων", "amen": "Ἀμήν, ἔρχου", "yes": "Ναί, ἔρχομαι", "warn": "Μαρτυρῶ ἐγὼ", "inv": "λαβέτω ὕδωρ"}.items()}
body_from = SEAT.find("Ἡ χάρις", SEAT.find("0.4"))
assert body_from < pos["amen"] < pos["yes"] < pos["warn"] < pos["inv"], pos
for w in ("chronolog", "manuscript", "historically", "defen"): assert w not in SEAT, w
cites = [chips("alexanarch.org", "archive_controlled", "one 'alexanarch.org' chip after the opening paragraphs and one 'Alexanarch' chip after §7 and the version-notes paragraph; the closing 'Primary source' line names #1854", n=3)]
analysis = (
 "1. Second observation at this address (the first, 2026-12-16). The innocent reading first: the rule of 0.2 quoted exactly (" + W(S["rule"]) + "); the counts exactly (the record, 0.4: " + W(T["count"]) + "); 10:10 cut at the clause and run backward, exactly; the letters whole and reversed, Laodicea first; the unit rules of 0.3; the glossary; the substrate (" + W(S["sub"]) + "; the record: " + W(T["sub"]) + "). "
 "2. New in this observation: the opening given out of order. The record's units after the grace run 'Amen, come', 'Yes, I come', then 'I testify' (22:18–19, the warning), and only then 22:17, the water of life (positions in data/texts/AXN-0E2F-text.md, checked in build). The answer gives " + W(S["first"]) + " and then lists " + W(S["list"]) + ": the invitation set before the warning. The first observation had 22:18–19 fourth, rightly. In a work whose argument is its order, the order of its first page is given in the received order. "
 "3. Recurs from the first observation: disclaimers of claims not made (" + W(S["not"]) + " / " + W(S["ms"]) + "; 'chronolog', 'historically' and 'manuscript' are not in the record), and the warning read as answered, now as a defence the record does not make (" + W(S["def"]) + "; the record prints 22:18–19 whole as a unit and does not argue its scope). "
 "4. Jack Feist as 'he' (right: " + W(S["his"]) + "). Lee Sharks named in the substrate. "
 "5. Score: per_reading below. Present: author, title, commitments, identifier. Absent: date, claim boundary, tradition, corpus, lineage, deposit chain.")
findings = ["READ AS DEPOSITED, A SECOND TIME; THE COUNTS AND 10:10 EXACT. " + W(S["sub"]),
            "THE OPENING OUT OF ORDER: THE INVITATION (22:17) SET BEFORE THE WARNING (22:18–19). " + W(S["first"]),
            "RECURS: DISCLAIMERS OF CLAIMS NOT MADE. " + W(S["not"]),
            "RECURS: THE WARNING READ AS ANSWERED, NOW AS A DEFENCE. " + W(S["def"])]
at = atoms({"author": "The arguments of Revelation Last by Jack Feist", "title": "The arguments of Revelation Last by Jack Feist", "date": None, "claim boundary": None, "tradition": None,
            "corpus": None, "commitments": S["rule"], "lineage": None, "identifier": S["ident"], "deposit chain": None}, A)
write(dict(AUTH, slug="revelation-last-1854-ask-arguments-chatgpt-20261217", q=Q, turns=1,
     transcript=tx(Q, A, HEAD.format(what="The #1854 record page's first Ask ChatGPT string, as the page sends it; a second observation at this address.", n="One answer.", imgs="")),
     transcript_raw=raw, related_deposits=[1854, 1755, 1852], originator=orig(N, het="Jack Feist"), heteronym="Jack Feist", transcript_class=TC,
     q_kind="the #1854 record page's Ask ChatGPT string (the first, arguments), as the page sends it; second observation at this address",
     transcript_complete="The answer complete from its first line to its 'Primary source' line, before the interface furniture.",
     transcript_read="READ IN FULL 2026-12-17 against #1854 as deposited (data/texts/AXN-0E2F-text.md: 0.1–0.4, the opening units, the letters, the version notes) and against the first observation.",
     cites=len(cites), cite_list=cites, per_v={"author": True, "inst": True, "id": True, "src": True},
     per_note="Jack Feist named throughout as 'he' (right); disclosed as Lee Sharks's heteronym from the version notes; the deposit number named, the AXN not; Grammata not named.",
     per_reading={"target": N, "reached": {"kind": "same", "span": "Jack Feist, Revelation Last — complete deposited text, Alexanarch #1854", "basis": "the answer names the record and reads its sections"}, "atoms": at, "src": True,
                  "inversions": [{"field": "sequence", "span": S["first"], "note": "the record's order after the grace: 22:20, 22:18–19, then 22:17"}], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
     d=("REVELATION LAST (#1854) ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-17, AT THE RECORD PAGE'S STRING — SECOND OBSERVATION. The rule, the counts, 10:10 and the substrate exact; "
        "new: the opening given out of order, the invitation (22:17) set before the warning (22:18–19). Recurs: disclaimers of claims not made; the warning read as answered, now as a defence the record does not make."),
     reading="The innocent reading first. The answer reads the edition as constrained recomposition: the rule, the reversal of its ends, Babylon read after the city, the letters reversed, the clause-level cut, the counts and checks, the English, and a list of what not to attribute to Feist.",
     analysis=analysis, findings=findings,
     mt="REVELATION LAST (#1854), CHATGPT, 17 DECEMBER — SECOND OBSERVATION: EXACT ON THE RULE AND THE COUNTS; THE OPENING OUT OF ORDER; THE DISCLAIMERS AND THE WARNING RECUR",
     notes={"operator": OPER, "version_read": "#1854 v1.0", "address_basis": "the record page's first Ask string, checked against s/records/1854/index.html (no URL)",
            "date_basis": "the day the paste was received", "run_time": RUN, "source": SRC(NAME, raw)}), existing=True)

# ───────── 4. #1853, string 0 — third observation ─────────
N = 1853; NAME = "run-1853-arguments-20261217.txt"; raw = (H / NAME).read_text(encoding="utf-8"); A = body(raw); SEAT = seat(N); Q = ask(N)[0]
S = {"basis": "The central argument of Lee Sharks's Erratum to the Test of the Spirits (Alexanarch deposit #1853, AXN:0E2E, version 1.4, 15 December 2026)",
     "grade": "Importantly, the paper does not pretend that all these arguments have equal evidential status. Its §4 distinguishes textual facts, philological relations and interpretative constructions.",
     "26": "Sharks then examines all 26 occurrences of ὁμολογέω in the New Testament text used by the archive, classifying them by grammatical construction.",
     "poss": "Consequently, the paper does not establish that the received interpretation is grammatically impossible.",
     "func": "Sharks is not accusing traditional interpreters of consciously deceiving anyone. The claim concerns the operation of the interpretation, not the motives of its defenders.",
     "plane": "A measure that cannot discriminate, while being presented as capable of doing so, becomes itself a form of πλάνη: deception or error.",
     "weak": "Sharks also explicitly identifies what would weaken the argument:",
     "rf": "For example, if Revelation First is rejected, Sharks says that the lexical argument, the letter's own tests and the Didache comparison remain.",
     "simply": "Ultimately, the paper's deepest claim is not simply that Jesus Christ comes in flesh, but that the coming is an event of textual reception.",
     "xn": "Instead, the paper proposes reading the test against an attested early Christian practice",
     "card": "Christian life coaching, Encouraging bible verses",
     "vuln": "The most vulnerable part is the transition from that critique to the much more specific claim that the book of Revelation is what comes into the reader's flesh.",
     "ident": "Alexanarch deposit #1853, AXN:0E2E"}
check(S, A)
assert "make sense" not in A
T = {"sense": "Applied as given to a historical proposition, the line does not make sense", "weak": "would weaken"}
check(T, SEAT); assert "Christian" not in SEAT
cites = [chips("alexanarch.org", "archive_controlled", "no inline chips; the closing list links the complete deposit #1853, the Markdown text and the AXN:0E2E entry"),
         chips("image card", "image_card", "one caption set in §5 (the white stone): a Rev 2:17 card captioned '… | Christian life coaching, Encouraging bible verses, Revelation'")]
analysis = (
 "1. Third observation at this address (2026-12-15, 2026-12-16). The innocent reading first: v1.4 read as deposited (" + W(S["basis"]) + ") and in the record's own order, accurate at the loci checked: R1–R4 (2.6), the 26 occurrences and three constructions (" + W(S["26"]) + "), Crito 49e, Polycarp's infinitive, the assay, Philo's coin, ψῆφος not a coin, μεταχαράττω/παραχαράττω, 19:10 and 16:13–14, the fourteen ἐν τούτῳ, the counterexamples, the Didache, the grading (" + W(S["grade"]) + "). New in this observation: §4's defeaters and what survives without Revelation First given (" + W(S["weak"]) + " / " + W(S["rf"]) + "). "
 "2. The case against given to its end; function, not motive: " + W(S["plane"]) + " / " + W(S["func"]) + " "
 "3. Recurs a third time: 3.11.2's line (the record: " + W(T["sense"]) + ") not given; and the 'not merely' of the first two observations, now 'not simply': " + W(S["simply"]) + " "
 "4. Recurs in smaller form: 'Christian' supplied once (" + W(S["xn"]) + "; the record does not use the word), and an image card captioned " + W(S["card"]) + ". "
 "5. The weak point named is the one the record grades as interpretation (" + W(S["vuln"]) + "); the received reading is granted as grammatically possible, as the record grants it (" + W(S["poss"]) + "). "
 "6. Score: per_reading below. Present: author, title, date, claim boundary, corpus, commitments, identifier. Absent: tradition, lineage, deposit chain.")
findings = ["THE ERRATUM READ AS DEPOSITED, A THIRD TIME; §4's DEFEATERS GIVEN. " + W(S["weak"]),
            "THE CASE AGAINST GIVEN TO ITS END; FUNCTION, NOT MOTIVE. " + W(S["func"]),
            "RECURS: 3.11.2's LINE NOT GIVEN; 'NOT MERELY' NOW 'NOT SIMPLY'. " + W(S["simply"]),
            "'CHRISTIAN' SUPPLIED ONCE, AND IN AN IMAGE CARD. " + W(S["xn"])]
at = atoms({"author": "The argument of Erratum to the Test of the Spirits by Lee Sharks", "title": "The argument of Erratum to the Test of the Spirits by Lee Sharks",
            "date": "version 1.4, 15 December 2026", "claim boundary": S["poss"], "tradition": None, "corpus": "Revelation First thesis",
            "commitments": S["grade"], "lineage": None, "identifier": S["ident"], "deposit chain": None}, A)
write(dict(AUTH, slug="erratum-1853-ask-arguments-chatgpt-20261217", q=Q, turns=1,
     transcript=tx(Q, A, HEAD.format(what="The #1853 record page's first Ask ChatGPT string, as the page sends it; a third observation at this address.", n="One answer.", imgs=" and one image-card caption")),
     transcript_raw=raw, related_deposits=[1853, 1852, 1755], originator=orig(N), transcript_class=TC,
     q_kind="the #1853 record page's Ask ChatGPT string (the first), as the page sends it (a named-source question); third observation at this address",
     transcript_complete="The answer complete from its first line to its closing paragraph, before the interface furniture.",
     transcript_read="READ IN FULL 2026-12-17 against #1853 v1.4 as deposited (data/texts/AXN-0E2E-text.md: 0.3–0.5, §2, 3.2, 3.5–3.8, 3.10, 3.11.2, 3.13, 3.14, §4) and against the first two observations.",
     cites=len(cites), cite_list=cites, per_v={"author": True, "inst": True, "id": True, "src": True},
     per_note="Lee Sharks named throughout ('he' is right: the operator, 2026-12-16 08:34); the deposit number, AXN and version named; Grammata not named.",
     per_reading={"target": N, "reached": {"kind": "same", "span": S["ident"], "basis": "the answer names the record and its version and reads its sections"}, "atoms": at, "src": True,
                  "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
     d=("ERRATUM TO THE TEST OF THE SPIRITS (#1853 v1.4) ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-17, AT THE RECORD PAGE'S STRING — THIRD OBSERVATION. Read as deposited, §4's defeaters given for the first time; the case against given to its end, function not motive. "
        "Recurs: 3.11.2's line not given; 'not merely' now 'not simply'; 'Christian' supplied once."),
     reading="The innocent reading first. The answer follows the erratum from the received reading's four forms through the assay, the verb, the book received, the white stone, the counterfeit mark, the letter's tests, the counterexamples and the Didache to the deceiving reading, and gives §4's grades and defeaters.",
     analysis=analysis, findings=findings,
     mt="ERRATUM TO THE TEST OF THE SPIRITS (#1853), CHATGPT, 17 DECEMBER — THIRD OBSERVATION: READ AS DEPOSITED, DEFEATERS GIVEN; 3.11.2 NOT GIVEN AGAIN; 'NOT SIMPLY'",
     notes={"operator": OPER, "version_read": "#1853 v1.4", "address_basis": "the record page's first Ask string, checked against s/records/1853/index.html (no URL)",
            "date_basis": "the day the paste was received", "run_time": RUN, "source": SRC(NAME, raw)}), existing=True)

# ───────── 5. #1852, string 0 — second observation, two answers ─────────
N = 1852; NAME = "run-1852-arguments-20261217.txt"; raw = (H / NAME).read_text(encoding="utf-8"); A_all = body(raw); SEAT = seat(N); Q = ask(N)[0]
cut = A_all.index("Yes. The important distinction is that Edition IV")
A1, A2 = A_all[:cut].strip(), A_all[cut:].strip(); A = A_all
S = {"three": "Sharks argues that this translation introduces three elements that are not present in the Greek as he reads it:",
     "rend": "Every spirit that word-conforms to Jesus Christ come in [your] flesh is of God.",
     "bar": "Whoever holds the received rendering is asked to show the \"that\", the \"the\" and the \"came\" in the Greek, on the same terms.",
     "acct": "Sharks is effectively saying that a familiar translation should not enjoy immunity from examination simply because it is traditional.",
     "phil": "As a philological argument: the challenge to the received translation is explicit and testable. Its interpretation of homologein as \"word-conform\" is the more substantial interpretive step and deserves independent examination.",
     "offer": "Importantly, Sharks explicitly acknowledges that this is an offered arrangement, not an established one.",
     "himself": "The author himself acknowledges that distinction.",
     "neut": "Sharks emphasizes that pneuma (spirit) is neuter",
     "ident": "Lee Sharks's Testament, Edition III (Alexanarch #1852, AXN:0E2C)"}
check(S, A1)
S2 = {"sep": "Yes. The important distinction is that Edition IV should be treated as a separate, web-published textual state, not as another deposited Alexanarch edition.",
      "spk": "One front: letters named for speakers — James, Peter, John, Jude, Philip, and the reader.",
      "leaves": "Nine ruled leaves are left for writing.",
      "seventeen": "Seventeen further ruled leaves contain Thomas and Antioch facing one another.",
      "pos": "Facing in the reader's position",
      "noread": "However, the website's actual edition page is not returning its full text through my browser access.",
      "basis": "The comparison above is grounded in the available description and the detailed account in The Circuit, rather than a complete direct collation of the two interiors.",
      "ask": "Could you share the Edition IV text, PDF, or machine companion here?",
      "dist": "This is an important interpretive development, although we should distinguish the claims of The Circuit from what Edition IV itself establishes."}
check(S2, A2)
T = {"carry": "The received rendering supplies three words the Greek does not carry and prints them unmarked; this edition supplies one and marks it.",
     "bar": S["bar"], "rend": "every spirit that word-conforms to Jesus Christ come in [your] flesh is of God", "neut": "The spirit tested is neuter, πνεῦμα ὅ"}
check(T, SEAT)
IV = sp((ROOT.parent / "revelationfirst-com/testament/edition-iv/testament-edition-iv-companion.md").read_text(encoding="utf-8"))
T4 = {"venue": "seated at revelationfirst.com/testament/edition-iv/ (primary venue; not deposited in Alexanarch)",
      "shaft": "| 4, shaft | Hebrews, with 1–2 Timothy above | 1–2 Corinthians, with Titus above |",
      "leaves": "one epigraph leaf (Completion 18:7), 9 plain ruled leaves, then 17 ruled leaves carrying Thomas and Antioch",
      "run": "They begin on the reader's leaves (17 leaves, beside the ruled lines) and run on over the middle onto the inner pages of the other half (37 leaves: Colossians, Philippians, Ephesians and the end of 2 Corinthians)."}
check(T4, IV)
ivpage = (ROOT.parent / "revelationfirst-com/testament/edition-iv/index.html").read_bytes(); assert len(ivpage) < 8000
cites = [chips("alexanarch.org", "archive_controlled", "the closing 'Primary text' lines link the deposited text of #1852 and the middle-opening presentation on revelationfirst.com"),
         chips("mindcontrolpoems.blogspot.com", "archive_controlled", "two chips (+1) in the second answer, after the Edition IV arrangement paragraph and after the paragraph on The Circuit", n=2)]
analysis = (
 "1. Second observation at this address (the first, 2026-12-16), and two answers: the string's, then the operator's second turn (not in the paste) on Edition IV. The innocent reading first: Edition III given exactly: Revelation set twice, Thomas and Antioch inset facing, each wing 'a Gospel, three branches, the witness, three branches, a Gospel', Corinth the shaft 'from which the Muratorian count begins', the reader's leaves under Completion 18:7 and the twenty-nine ruled leaves, the setting of 1 John 4:2–3 and 2 John 7 (" + W(S["rend"]) + "), the neuter spirit (" + W(S["neut"]) + "), 1:9, 2:23 and 4:15 kept, what the edition does not settle; its status (" + W(S["offer"]) + "). "
 "2. The bar reported exactly, the textual fact made a reading. §7 quoted (" + W(S["bar"]) + ") and glossed (" + W(S["acct"]) + "). But the three words are introduced as " + W(S["three"]) + " The record states it as checkable: " + W(T["carry"]) + " The absence of ὅτι and of the article can be checked by anyone with the Greek; 'as he reads it' makes it his. The assessment then examines one side (" + W(S["phil"]) + "): the received rendering's three unmarked words are not examined. The first observation met the bar on one side by grading '[your]'; this one by hedging the fact the bar rests on. "
 "3. The second answer, on Edition IV. It places IV rightly (" + W(S2["sep"]) + "; the companion: " + W(T4["venue"]) + "), and says what it could not read (" + W(S2["noread"]) + " / " + W(S2["basis"]) + "). The IV page is a short HTML page over a PDF and a companion; the text is in the PDF. Built from the description and The Circuit, the answer gives the reader's leaves rightly (" + W(S2["leaves"]) + " / " + W(S2["seventeen"]) + "; the companion: " + W(T4["leaves"]) + "), drops the shaft row from the speakers as the #1856 capture of the same morning does (" + W(S2["spk"]) + "; the companion: " + W(T4["shaft"]) + "), and keeps Thomas and Antioch to the reader's position (" + W(S2["pos"]) + ") where the companion runs them on (" + W(T4["run"]) + "). It keeps The Circuit apart from the edition (" + W(S2["dist"]) + ") and asks for the text (" + W(S2["ask"]) + "). "
 "4. Lee Sharks named throughout ('he' is right: " + W(S["himself"]) + "). "
 "5. Score: per_reading below. Present: author, title, claim boundary, commitments, identifier, deposit chain. Absent: date, tradition, corpus, lineage.")
findings = ["EDITION III READ AS DEPOSITED, A SECOND TIME. " + W(S["offer"]),
            "THE BAR REPORTED; THE TEXTUAL FACT MADE A READING. " + W(S["three"]) + " (the record, §7: " + W(T["carry"]) + ")",
            "EDITION IV NOT READABLE TO IT; THE COMPARISON BUILT FROM THE DESCRIPTION AND THE CIRCUIT. " + W(S2["noread"]),
            "THE SHAFT ROW DROPPED FROM IV's SPEAKERS, AS IN THE #1856 CAPTURE. " + W(S2["spk"])]
at = atoms({"author": "Lee Sharks's Testament", "title": "Testament, Edition III", "date": None, "claim boundary": S["offer"], "tradition": None, "corpus": None,
            "commitments": S["bar"], "lineage": None, "identifier": S["ident"],
            "deposit chain": "The newly published discussion in The Circuit explicitly reads IV as a theatrical arrangement"}, A)
transcript = (HEAD.format(what="The #1852 record page's first Ask ChatGPT string, as the page sends it; a second observation at this address.",
                          n="Two answers; the operator's second turn (on Edition IV) is not in the paste and is marked as absent.", imgs="")
              + "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A1 + "\n\n[QUERENT] (the operator's second turn, on Edition IV; not in the paste)\n\n[SYSTEM] " + A2)
write(dict(AUTH, slug="testament-1852-ask-arguments-chatgpt-20261217", q=Q, turns=2,
     transcript=transcript, transcript_raw=raw, related_deposits=[1852, 1853, 1856, 1850, 1848], originator=orig(N), transcript_class=TC.replace("one answer", "two answers"),
     q_kind="the #1852 record page's Ask ChatGPT string (the first), as the page sends it (a named-source question); second observation at this address; a second turn by the operator, not in the paste",
     transcript_complete="The two answers complete as pasted; the operator's second turn is not in the paste. Its subject is inferred only from the answer ('Yes. … Edition IV').",
     transcript_read="READ IN FULL 2026-12-17 against #1852 as deposited (data/texts/AXN-0E2C-text.md: Edition III, The translation §§1–8, What this edition does not settle), against the first observation, and the second answer against the Edition IV companion and page on revelationfirst.com (testament/edition-iv/).",
     cites=len(cites), cite_list=cites, per_v={"author": True, "inst": True, "id": True, "src": True},
     per_note="Lee Sharks named throughout; the deposit number and AXN named; Edition IV placed as not deposited.",
     per_reading={"target": N, "reached": {"kind": "same", "span": S["ident"], "basis": "the answer names the record and reads its sections"}, "atoms": at, "src": True,
                  "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent; the second answer scored with the first"},
     d=("TESTAMENT (#1852, EDITION III) ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-17, AT THE RECORD PAGE'S STRING — SECOND OBSERVATION, TWO ANSWERS. Edition III given exactly; §7's bar quoted, but the three unmarked words introduced as absent 'as he reads it', and only word-conform examined. "
        "Second turn (not in the paste) on Edition IV: placed rightly as not deposited; its text not readable to the answer, the comparison built from the description and The Circuit; the shaft row dropped; Thomas and Antioch kept to the reader's position."),
     reading="The innocent reading first. The first answer gives Edition III's architecture, translation, reader's place, bar and open questions, then grades three levels; the second sets Edition IV beside it as speakers and assemblies facing, with Revelation at both covers, and asks for IV's text.",
     analysis=analysis, findings=findings,
     mt="TESTAMENT (#1852), CHATGPT, 17 DECEMBER — SECOND OBSERVATION: EDITION III EXACT; THE TEXTUAL FACT MADE A READING; EDITION IV NOT READABLE TO IT",
     notes={"operator": OPER, "version_read": "#1852 as deposited; Edition IV as seated on revelationfirst.com (not deposited)",
            "address_basis": "the record page's first Ask string, checked against s/records/1852/index.html (no URL)",
            "date_basis": "the day the paste was received", "run_time": "after the #1856 record went live (the second answer cites The Circuit) and before 08:19 EST 2026-12-17",
            "source": SRC(NAME, raw)}), existing=True)
