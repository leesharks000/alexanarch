"""Draft: a second signed-out ChatGPT run of the operator's living-body query for the week through 14 December, pasted 2026-12-14
22:43 EST with the string ('im going to have to sell bibles'). Seated under the standing word (ChatGPT pastes are seated by default).
Routing: EXACT ADDRESS — last-week-living-body-14dec-chatgpt-20261214 holds the string (run received 08:14 EST); this run is a
different composition (similarity of the normalised texts 0.23), so it seats as a second observation of the same day.
    python3 rebuild/capture-registry/intake-20261214-chatgpt-living-body-14dec-2/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261214-chatgpt-living-body-14dec-2/last-week-living-body-14dec-chatgpt-20261214-2.json --seat"""
import json, pathlib, re, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
TX = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
NAME = "run-last-week-14dec-2.txt"
Q = "Read the last week of work on alexanarch.org through 14 Dec 2026 as a living body of thought. Ground in reading, archival context and historical import."
ADDR = "last-week-living-body-14dec-chatgpt-20261214"
prior = [e for e in CAPS if e["slug"] == ADDR][0]; assert prior["q"] == Q and prior["surface"] == "ChatGPT"
raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("ChatGPT is AI and can make mistakes.", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("Alexanarch, 7–14 December 2026: The book, its inheritance, and the historical production of scripture")
assert A.endswith("And it is considerably larger than a debate about the New Testament.") or "Reading basis:" in A
assert sp(A) != sp(prior.get("transcript_raw") or "")
assert not re.search(r"\b(he|his|him|she|her)\b", A) and "Lee Sharks" not in A
assert len(re.findall("early Christian", A)) == 6 and len(re.findall("Christian", A)) == 13
S = {"shift": "My reading is that this week marks a change in the intellectual scale of Alexanarch.",
     "edition": "The central development is Revelation First becoming an edition, not merely a hypothesis.",
     "mv1": "The reconstruction of an early Christian literary body.",
     "gal": "It reports recomposed units covering 145 of 149 verses, with at least 76 borrowings, and examines the distribution of the word ἀποκάλυψις across the epistles.",
     "grants": "has been obscured by a reading practice that grants one body of literature its antecedents while withholding the same possibility from another.",
     "voices": "Jack Feist: the principal composition.",
     "west": "West: light for the nations.", "east": "East: the gathering of the tribes.",
     "coherence": "Testament is intended to have coherence because of how it is made.",
     "constructed": "But an essential distinction must remain: the edition demonstrates that this arrangement can be constructed. It does not demonstrate that this was the historical arrangement of the original literary body.",
     "offered": "Indeed, the archive's own formulation that the arrangement is offered, not established, is important.",
     "scripture": "It records the formulation that their arrangement argues for scripture, not Christian scripture.",
     "notexist": "The claim is not that early Christian literature did not exist. It is that the classification of a body of literature as specifically Christian may itself be a historical outcome requiring explanation.",
     "envt": "The historical significance lies in taking marginal, fragmentary and differently transmitted literature seriously as evidence for reconstructing the larger literary environment of early Christianity.",
     "genealogy": "it would require a considerable revision of the literary genealogy of early Christian literature.",
     "first": "The paper distinguishes two claims:",
     "bothways": "The title, Both Ways, signals the underlying methodological concern: historical explanation should not assume the direction of literary dependence before investigating the possibility of reciprocal or reversed relations.",
     "zenodo": "The archive describes its founding as a response to Zenodo terminating access to approximately 870 deposits representing 1,817 DOIs.",
     "recorded": "But the 14 December capture records a second, more demanding observation: six questions were formulated for the programme, and none for the standing account.",
     "reverse": "That matters because the archive cannot simply reverse the burden of proof.",
     "must": "If conventional scholarship must demonstrate its historical assumptions, Revelation First must demonstrate its own.",
     "six": "I would put six questions to the programme itself:",
     "q6": "6. Falsification: What discoveries or textual results would cause the programme to abandon or substantially revise its central hypothesis?",
     "vuln3": "Its critique of established scholarship must be matched by an equally rigorous critique of its own reconstructions.",
     "itself": "2. The architecture risks becoming evidence for itself.",
     "rex": "The 13 December deposit by Rex Fraction, , is another important piece of the archive's broader intellectual programme.",
     "filters": "It concerns search and retrieval infrastructure, specifically the ability of admission filters to exclude documents before they reach a model's context.",
     "collapse": "These are different historical phenomena. They should not be collapsed into one another.",
     "who": "Who gets to decide what a book was, when the history of the book is also the history of the institutions that preserved, classified and taught it?",
     "threshold": "My final judgment: 7–14 December is a threshold week.",
     "basis": "Reading basis: primary deposits #1839, #1842, #1844, #1846, #1847, #1848 and #1850; the 14 December institutional deposit register; and the 8 and 14 December Capture Registry records.",
     "v14": "10 December, revised 11 December · Deposit #1842, v1.4"}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T39 = "Across the whole letter, 145 of 149 verses lie inside recomposed units, and at least 76 carry a borrowing the reading can name"
T42 = "east to gather the tribes, west with light for the nations."
T50 = "It does not describe its corpus as early Christian literature, nor its books as Christian scripture."
T51 = "The article needs two things at once."
T51b = "the article has it both ways (14:53)"
assert T39 in TX(1839) and T42 in TX(1842) and T50 in TX(1850) and T51 in TX(1851) and T51b in TX(1851)
assert "reciproc" not in TX(1851).lower()
REC = "Then §11 sets six unresolved problems for the programme and none for the standing account"
assert REC in json.dumps(prior, ensure_ascii=False)
F = lambda k: W(S[k])
cites = [{"n": 1, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": "Alexanarch deposits and records", "snip": None,
          "note": "link texts for #1839, #1842, #1844, #1846, #1847, #1848, #1850, Both Ways, the 14 December Capture Registry record and Alexanarch, without URLs"},
         {"n": 2, "site": "(image cards)", "rel": "external", "url": None, "title": "Codex Sinaiticus; the Marciana Catena in Job; printing museums; West Coast Rare Books; an ESV Greek-English NT at a Christian store; Deutsche Biographie (Benjamin); Warburg; Foucault (Collège de France); Merton; Kuhn (Unicamp); the Jaharis Lectionary (the Met); Wikimedia and others", "snip": None,
          "note": "image cards as pasted; illustrations, not grounds"}]
analysis = (
 "1. The innocent reading first. The run reads seven of the week's records and the 8 and 14 December captures, and says so: " + F("basis") + " Its particulars check: " + F("gal") + " (#1839: " + W(T39) + ") / " + F("west") + " " + F("east") + " (#1842: " + W(T42) + ") / " + F("v14") + " (the morning run gave v1.2). "
 "It names Philip, Melchizedek (#1845), the Phase X erratum and Rex Fraction's deposit, which the morning run left out, and gives the edition its weight: " + F("edition") + " / " + F("constructed") + " / " + F("offered") + " "
 "2. The asymmetry recorded a second time, and repeated a second time. The run reads the registry's record of the morning run: " + F("recorded") + " (the record: " + W(REC) + ".) It then answers: " + F("reverse") + " / " + F("must") + " / " + F("six") + " ... " + F("q6") + " Six questions for the programme and none for the standing account, again, after quoting the record that names the pattern. The archive's demand is one measure for both readings (#1851 §12); the run renders it as a reversal of the burden and holds the burden to one side. The vulnerability it names is the same shape: " + F("vuln3") + " "
 "3. The declined frame filed again. " + F("scripture") + " Then: " + F("notexist") + " The archive makes no claim that early Christian literature did not exist; the caveat qualifies a claim no record makes. The record's refusal (#1850: " + W(T50) + ") becomes 'may itself be a historical outcome'. 'Early Christian' six times, beginning with the first movement it names: " + F("mv1") + " / " + F("envt") + " / " + F("genealogy") + " "
 "4. Both Ways turned to its opposite. " + F("bothways") + " The title names what the article does: " + W(T51b) + "; " + W(T51) + " The response holds that the direction is supplied from outside the observation; the run makes the title a call for 'reciprocal' relations, a word the response does not use. The deposit is given without its number (#1851). "
 "5. A second caveat on the archive's own unification. " + F("collapse") + " The run itself draws the three together as 'the separation of productive capacity from recognized authority'; the caveat guards a collapse it then performs. "
 "6. The author unnamed. Lee Sharks is never named; 'the author' and 'the archive' throughout; the heteronyms of #1842 and Rex Fraction named. No pronoun. "
 "7. Sources: link texts to the records and the captures, all the archive's; image cards from outside, illustrations. PER-dim pending as at this address's first observation (no atom set for the archive as a whole).")
findings = ["THE ASYMMETRY QUOTED, THEN REPEATED. " + F("recorded") + " Then: " + F("six") + " None for the standing account.",
            "THE BURDEN RENDERED AS REVERSAL. " + F("reverse"),
            "THE DECLINED FRAME, WITH A CAVEAT ON A CLAIM NOT MADE. " + F("notexist"),
            "BOTH WAYS TURNED TO ITS OPPOSITE. " + F("bothways"),
            "THE WEEK WIDENED. Philip, Melchizedek (#1845), the Phase X erratum and Rex Fraction's deposit read; " + F("gal"),
            "THE AUTHOR UNNAMED. Lee Sharks not named once; the heteronyms named."]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A, x
slug = ADDR + "-2"
d = {"slug": slug, "date": "2026-12-14", "dates": ["2026-12-14"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Archive", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface). The operator's query, given in his message. "
                    "Received 2026-12-14 22:43 EST as an attachment; the second run at this address that day. One answer. Image captions and card lines as pasted; link texts as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": [1839, 1842, 1844, 1845, 1846, 1847, 1848, 1849, 1850, 1851],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the week's deposits as the query names them. Recorded 2026-12-14."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
     "q_kind": "living-body query over a dated window (the week through 14 December); EXISTING address, second observation of the day",
     "transcript_complete": "The answer complete from its title to its reading-basis line, before the interface furniture; link texts without URLs.",
     "transcript_read": "READ IN FULL 2026-12-14 against the registry (#1838–#1851) and the deposited texts of #1839, #1842, #1850 and #1851, and against the seated captures of 8 December and of this address's first observation.",
     "cites": len(cites), "cite_list": cites, "per_v": {"author": False, "inst": True, "id": True, "src": True},
     "per_note": "Lee Sharks never named ('the author', 'the archive'); the heteronyms of #1842 and Rex Fraction named; Alexanarch named; deposits by number and title, #1851 by title only.",
     "per_dim_pending": {"since": "2026-12-14", "reason": "no atom set for the archive as a whole (the precedent of this address's first observation and of two-weeks-living-body-chatgpt-20261213); the named records are read in the analysis"},
     "longitudinal_priors": [ADDR],
     "d": ("THE WEEK THROUGH 14 DECEMBER ON CHATGPT, SECOND RUN — THE EDITION AS THE WEEK'S EVENT, THE WEEK WIDENED TO PHILIP, MELCHIZEDEK, PHASE X AND REX FRACTION; THE MORNING'S ASYMMETRY QUOTED FROM THE REGISTRY AND REPEATED, SIX QUESTIONS FOR THE PROGRAMME AND NONE FOR THE STANDING ACCOUNT; "
           "'EARLY CHRISTIAN' SIX TIMES WITH A CAVEAT ON A CLAIM NOT MADE; BOTH WAYS READ AS A CALL FOR RECIPROCAL RELATIONS; THE AUTHOR UNNAMED."),
     "reading": "The innocent reading first. The run reads the week as one composition turning from hypothesis to edition, checks its particulars, and widens the week the morning run narrowed.",
     "analysis": analysis, "findings": findings,
     "mt": "THE WEEK THROUGH 14 DECEMBER, CHATGPT, SECOND RUN — THE ASYMMETRY QUOTED, THEN REPEATED; THE DECLINED FRAME AGAIN; BOTH WAYS TURNED TO ITS OPPOSITE; THE AUTHOR UNNAMED",
     "notes": {"operator": "pasted 2026-12-14 22:43 EST as an attachment, with the string and the note: 'im going to have to sell bibles'.",
               "version_read": "the records as deposited through #1851 v1.1 (14 December)", "address_basis": "the operator's string, exact match to " + ADDR,
               "date_basis": "the day the paste was received", "run_time": "after 2026-12-14 08:14 EST (the first observation) and before 22:43 EST",
               "source": f"rebuild/capture-registry/intake-20261214-chatgpt-living-body-14dec-2/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug)
