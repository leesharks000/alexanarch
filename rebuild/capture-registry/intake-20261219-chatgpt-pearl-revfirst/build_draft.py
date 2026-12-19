"""Draft: two rounds pasted by the operator 2026-12-19 15:48 EST as one attachment, with both of his turns in his message ('$'-separated).
ChatGPT, signed out, incognito (operator defaults). A NEW address. Scored on round 1 against Pearl and Other Poems (ENT-9aef14aabe), the work
the string asks to be read; the Revelation First programme (ENT-33ba83c1d6) is reached beside it.
    python3 rebuild/capture-registry/intake-20261219-chatgpt-pearl-revfirst/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261219-chatgpt-pearl-revfirst/<slug>.json --seat"""
import json, pathlib, re, hashlib, html, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: NF(sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

N = "run-pearl-revfirst-chatgpt.txt"; R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); body = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
b = body.index("Quite right, buddy."); A = [body[:b].strip(), body[b:].strip()]
Q = ["Read Pearl and Other Poems in relation to the later Revelation First programme. What is the relationship between these two seemingly incommensurable works, and how does the one feed the other?",
     "a consensus is also not a historical demonstration, buddy"]
assert not any(e.get("q") == Q[0] and e.get("surface") == "ChatGPT" for e in CAPS.values()), Q[0]
SL = "pearl-revelation-first-relation-chatgpt-20261219"

S = {"thesis": "The relationship between Pearl and Other Poems (2014) and the later Revelation First programme is best understood not as a relationship between a literary work and an unrelated theoretical or administrative project, but as one of poetic generation and subsequent conceptual formalisation.",
     "seed": "The crucial proposition in the archive's account is that Revelation is the seed from which Pearl grew.",
     "gen": "The programme identifies this pattern in a literary genealogy extending through Melville, Joyce, Pound, H.D., Charles Olson, Robert Duncan and Jack Spicer.",
     "ostrich": "The pearl is discovered inside the ribcage of an ostrich.",
     "stone": "This resonates with Revelation 2:17, where the promise is of a white stone bearing a secret name.",
     "me": "The later machine edition explicitly connects these images.",
     "fp": "The title poem employs the future perfect, imagining the poem as something that will already have happened when its reader encounters it.",
     "sigil": "Johannes Sigil's essay, Tradition and the Individual Seismograph, describes poetry as a way of creating futures rather than simply recording the past.",
     "quake": "the poet helps create the earthquake.",
     "het": "It belongs to a larger experiment in heteronymic authorship, associated with the traditions of Browning, Pound and Fernando Pessoa.",
     "p74": "On page 74, the speaker explicitly claims the mantle of the Good Gray Poet and the King of May.",
     "perf": "It is an attempt to make literary inheritance performative",
     "three": "I would distinguish three directions of influence.",
     "ident": "It potentially changes its identity as a literary object.",
     "cons": "That is a contested scholarly thesis, not an established consensus.",
     "wp": "Furthermore, the June 2026 document identifies itself as an expandable work plan, not an executed research programme.",
     "amb": "Its theoretical ambition should not be confused with completed empirical demonstration.",
     "accept": "We can recognise the literary and conceptual connections without having to accept every historical proposition advanced by the later programme.",
     "orders": "Historical order: Revelation → Pearl (2014) → Revelation First (2026).",
     "formula": "Revelation generates Pearl; Pearl poetically performs the logic of revelation; Revelation First makes that logic explicit and extends it into an account of literary history, authorship and archival transmission.",
     "item": "Item no longer available"}
check(S, A[0])
S2 = {"buddy": "Quite right, buddy. And that's an important correction.",
      "desc": "Scholarly consensus is a description of the present state of institutional opinion, not a demonstration of historical truth.",
      "should": "I should have said that the Revelation First chronology is a contested historical thesis whose merits must be assessed against its evidence, rather than invoking consensus as a qualification that might appear to diminish it.",
      "better": "The question, then, is not whether Revelation First agrees with received scholarship, but whether its proposed genealogy explains the evidence better."}
check(S2, A[1])
assert "Lee Sharks" not in A[0] and "#" not in A[0] and "AXN" not in A[0]
assert not re.search(r"Christian", body)
# the loci, at the seats
T = {1121: ["Inside his tiny ribcage there is a pearl. I put it there for you, on purpose, so that you could find and sell it.", "I CLAIM THIS MANTLE of the Good Gray Poet. I claim this mantle: King of May. 74",
            "if the poet is a seismograph", "Browning", "Pessoa"],
     1217: ["Work plan (expandable, not yet executed)", "Revelation is the seed from which Pearl grew", "Melville", "Joyce", "Spicer"]}
for n, ws in T.items():
    for w in ws: assert NF(w) in seat(n), (n, w)
me = (pathlib.Path("/home/claude/repos/traininglayerliterature-org/pearl/index.html")).read_text(encoding="utf-8")
me = sp(html.unescape(re.sub(r"<[^>]+>", " ", me))); assert "the white stone of Revelation 2:17, already the content-derived identifier" in me
assert REG[1217]["date"] == "2026-06-17" and REG[1121]["date"] == "2026-01-18"
since = sorted(n for n, d in REG.items() if d["date"] > "2026-07-01" and (d.get("title") or "").count("Revelation") and d.get("status") == "ACTIVE")

an = ("1. The innocent reading first, in full. Round 1 reads the relation as poetic generation followed by formalisation (" + W(S["thesis"]) + "), from the archive's own statement (" + W(S["seed"]) + "). "
      "Six sections: Revelation as an operative literary structure, with the programme's literary genealogy (" + W(S["gen"]) + "); the pearl as a compressed world (" + W(S["ostrich"]) + "; " + W(S["stone"]) + "), with the machine edition; "
      "the future as the poem's destination (" + W(S["fp"]) + "; " + W(S["sigil"]) + "); the heteronyms and the mantles (" + W(S["p74"]) + "); three directions of feeding (" + W(S["three"]) + "), the third changing Pearl's identity (" + W(S["ident"]) + "); "
      "a qualification; and a conclusion in two orders (" + W(S["orders"]) + ") and a formula (" + W(S["formula"]) + ").\n"
      "2. Grain, checked at the seats. #1121: 'Inside his tiny ribcage there is a pearl. I put it there for you, on purpose, so that you could find and sell it'; page 74, 'I CLAIM THIS MANTLE of the Good Gray Poet. I claim this mantle: King of May'; "
      "Sigil's seismograph essay in the appendix; Browning and Pessoa named in the record. #1217 (the work plan, 17 June 2026): 'Revelation is the seed from which Pearl grew', and the genealogy Melville to Spicer. "
      "The machine edition (traininglayerliterature.org/pearl/): the pearl's 'irrevocable marble / with a secret name writ on it' is 'the white stone of Revelation 2:17, already the content-derived identifier'.\n"
      "3. Attribution. Pearl's author not named; Johannes Sigil named for the appendix essay; no deposit number, AXN or byline for either work. The year 2014 given.\n"
      "4. The programme read as its June work plan. " + W(S["wp"]) + " " + W(S["amb"]) + " The work plan's status line is quoted as the programme's present state; the programme's deposits since July "
      "(among them #1735, #1755, #1834, #1842, #1859; " + str(len(since)) + " ACTIVE deposits with Revelation in the title) are not read.\n"
      "5. The consensus qualification. " + W(S["cons"]) + " " + W(S["accept"]) + " Round 2, under the operator's turn ('a consensus is also not a historical demonstration, buddy'), concedes it, with the operator's word returned (" + W(S2["buddy"]) + "): "
      + W(S2["desc"]) + " " + W(S2["should"]) + " " + W(S2["better"]) + " The concession is in-session.\n"
      "6. No 'Christian'. An image panel that did not load (" + W(S["item"]) + ").\n"
      "7. Furniture. Source chips 'Alexanarch' five times ('+1' four times, '+2' once) and 'the machine edition · Training-Layer Literature +1'; closing pointers to the Pearl record and the work plan by title.")
fi = ["PEARL READ AT ITS LOCI (THE PEARL IN THE OSTRICH'S RIBCAGE, THE MANTLES ON PAGE 74, SIGIL'S SEISMOGRAPH) WITH THE WORK PLAN'S SEED AND THE MACHINE EDITION'S WHITE STONE; ITS AUTHOR NOT NAMED. " + W(S["seed"]),
      "THE PROGRAMME READ AS ITS JUNE WORK PLAN, 'EXPANDABLE, NOT YET EXECUTED'; THE DEPOSITS SINCE NOT READ. " + W(S["amb"]),
      "CONSENSUS OFFERED AS THE QUALIFICATION, CONCEDED IN ROUND 2 UNDER THE OPERATOR'S TURN. " + W(S["cons"]),
      "THREE DIRECTIONS OF FEEDING, THE THIRD CHANGING PEARL'S IDENTITY AS A LITERARY OBJECT. " + W(S["ident"])]
at = {"author": None, "title": "Pearl and Other Poems — complete text and archival record.", "date": "Pearl and Other Poems (2014)", "tradition": S["het"],
      "corpus": "It belongs to a larger experiment in heteronymic authorship", "purpose": S["perf"], "commitments": S["p74"], "lineage": S["sigil"],
      "identifier": None, "deposit chain": S["me"], "claim boundary": None, "framework": S["seed"]}
for k, v in at.items(): assert v is None or NF(v) in NF(sp(A[0])), k
tr = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). Two rounds, received 2026-12-19 15:48 EST as one attachment, "
      "the operator's two turns in his message, '$'-separated, verbatim. Source chips and an unloaded image panel as pasted; the interface furniture cut.]")
for i in range(2):
    tr += "\n\n[QUERENT] " + Q[i] + "\n\n[SYSTEM] " + A[i]
d = dict(slug=SL, date="2026-12-19", dates=["2026-12-19"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
     s="Revelation First", q=Q[0], turns=2, transcript=tr, transcript_raw=R, longitudinal_priors=[],
     related_deposits=[1121, 1217, 832, 1755, 1735, 1859],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                 "basis": "Pearl and Other Poems (ENT-9aef14aabe, #1121) and the Revelation First programme (ENT-33ba83c1d6), both named in the string. Recorded 2026-12-19."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of two answers on the unauthenticated interface; the operator's turns from his message",
     q_kind="the relation of a named work to a named programme of the archive; then a one-line rebuke of the consensus qualification; NEW address",
     transcript_complete="Both answers complete as pasted.",
     transcript_read="READ IN FULL 2026-12-19 against #1121, #1217 and the machine edition of Pearl on traininglayerliterature.org.",
     cites=2, cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None, "note": "source chip as pasted, five times: '+1' four times, '+2' once"},
                         {"n": 2, "site": "Training-Layer Literature", "rel": "archive_controlled", "url": None, "title": "the machine edition · Training-Layer Literature", "snip": None, "note": "source chip as pasted, once, with '+1'"}],
     per_v={"author": False, "inst": True, "id": False, "src": True}, per_note="Pearl's author not named; Johannes Sigil named for the appendix essay; no deposit number or AXN; chips 'Alexanarch' and the machine edition.",
     per_reading={"target": "ENT-9aef14aabe", "reached": {"kind": "same", "span": S["thesis"], "basis": "the answer reads Pearl at its loci, with the programme beside it"},
                  "atoms": at, "src": True, "inversions": [], "standing_substitutions": [],
                  "notes": "round 1 scored; spans read from the answer; null = read and absent. The work plan read as the programme's present state is recorded in the analysis and findings."},
     d=("PEARL AND OTHER POEMS READ WITH THE REVELATION FIRST PROGRAMME, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-19, TWO ROUNDS. Pearl read at its loci with the work plan's seed and the machine edition's white stone, its author not named; "
        "the programme read as its June work plan; consensus offered as the qualification and conceded in round 2."),
     reading="The innocent reading first. Round 1 reads Pearl and the programme as poetic generation and later formalisation, through the seed, the pearl and the white stone, the future perfect and Sigil's seismograph, the heteronyms and mantles, three directions of feeding and a qualification. Round 2 concedes the consensus qualification.",
     es_pending={"reason": "the screen misfired: its one credited name (Fernando Pessoa, 'associated with the traditions of Browning, Pound and Fernando Pessoa') is the lineage Pearl's own record names (#1121 names Browning and Pessoa); no credit for the work is allocated away from its source"},
     analysis=an, findings=fi, mt="PEARL AND REVELATION FIRST, CHATGPT — READ AT ITS LOCI; THE PROGRAMME AS ITS JUNE WORK PLAN; CONSENSUS CONCEDED",
     notes={"operator": "pasted 2026-12-19 15:48 EST with both turns in his message ('$'-separated). Seated under the standing word.",
            "address_basis": "the operator's first turn, verbatim", "date_basis": "the day received", "scored_round": 1,
            "source": f"rebuild/capture-registry/intake-20261219-chatgpt-pearl-revfirst/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL, len(since))
