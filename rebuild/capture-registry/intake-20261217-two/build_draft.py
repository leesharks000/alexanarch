"""Drafts: two captures received 2026-12-17.
  1. ChatGPT, signed out: "Read the last two weeks of work on alexanarch.org through 17 Dec 2026 as a living body of thought. Ground in reading,
     archival context and historical import." (the string as the operator gave it, 09:29). NEW address; longitudinal prior
     two-weeks-living-body-chatgpt-20261213. The operator's reading of it, 09:29, recorded as given.
  2. Google AI Overview, signed out: '"revelation first programme"' (the quotation marks are part of the address). Pasted 09:34 (the results page:
     the Overview and the organic results) and 09:39 (the Overview expanded into AI Mode with a second answer, and four screenshots, 09:35–09:38).
     The operator's second query is not in the paste; the address bar in the screenshots shows it began "what+wo". NEW address.
    python3 rebuild/capture-registry/intake-20261217-two/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261217-two/<slug>.json --seat"""
import json, pathlib, re, hashlib, shutil
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
DIR = "rebuild/capture-registry/intake-20261217-two"
SRC = lambda name, raw: f"{DIR}/{name}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"
def check(S, text):
    miss = [k for k, s in S.items() if s not in text]; assert not miss, miss
def atoms(at, A):
    for k, v in at.items(): assert v is None or v in A, (k, v)
    return at
def write(d):
    hits = [e for e in CAPS if (e.get("q") or "") == d["q"] and e.get("surface") == d["surface"]]
    assert not hits, (d["slug"], [e["slug"] for e in hits])
    (H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
def chips(site, rel, note, title=None, n=1): return {"n": n, "site": site, "rel": rel, "url": None, "title": title or site, "snip": None, "note": note}

# ───────── 1. ChatGPT, the two weeks through 17 December ─────────
NAME = "run-two-weeks-17dec-chatgpt.txt"; raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); b = raw.index("\nChatGPT is AI and can make mistakes."); A = raw[a:b].strip()
Q = "Read the last two weeks of work on alexanarch.org through 17 Dec 2026 as a living body of thought. Ground in reading, archival context and historical import."
OPW = ("its a generous reading, sans the exact same boilerplate invented concerns without relationship to their objects. if it really wanted to offer critique, it should focus more on the legitimate vulnerabilities that will kill the work: lack of uptake, lack of marketing, lack of effective outreach, lack of non-machine transmission architecture, and offer solutions rather than just noting the absence. none of the things it cites as risks, are risks. what alexanarch is doing is at zero risk at present of becoming its own closed canon. it is at zero risk currently of being perceived at all or going on beyond its moment.")
S = {"central": "It is moving from being an archive that preserves neglected intellectual work to being an archive that investigates how intellectual objects, traditions, identities and histories come into existence.",
     "circ": "This is not presented as a demonstrated itinerary of particular historical performers.",
     "seats": "1,495,185",
     "three": "By 15 December there are three identifiable editions:",
     "phx": "The underlying question is whether the conceptual overcoming of alienation can precede its material overcoming, or whether the material transformation must be understood as primary.",
     "bw": "The paper's methodological principle is that direction must be demonstrated at the textual loci, rather than supplied by an assumed chronology.",
     "burden": "It is that the procedures used to reach conclusions may distribute evidential burdens unequally.",
     "six": "The capture then turns that observation into six questions for the programme, rather than leaving it as a general complaint.",
     "v1": "Literary parallels do not independently establish the direction of dependence.",
     "v3": "A genuinely symmetrical critique of disciplinary inference must expose the preferred hypothesis to the same scrutiny applied to the received account.",
     "v4": "The alternative arrangement is intellectually productive, but it cannot establish its own historical legitimacy simply by becoming a coherent and compelling book.",
     "v5": "Alexanarch is not outside the history of institutional power.",
     "canon": "There is a danger, of course, that an alternative reconstruction could become another self-confirming canon.",
     "notdismiss": "These are not reasons to dismiss the project.",
     "zen": "Alexanarch was founded following Zenodo's termination of access to approximately 870 deposits representing 1,817 DOIs.",
     "sharks": "Sharks challenges the asymmetry in that explanation.",
     "late": "The latest publicly listed deposits I could verify are dated 16 December; I found no later deposit dated 17 December.",
     "survival": "The survival of a text is not the same thing as the survival of its history.",
     "card": "Le Troisième Testament - Intégrale sous coffret"}
check(S, A)
for w in ("uptake", "marketing", "outreach", "audience"): assert w not in A.lower() or w == "audience", w
T1847 = seat(1846)
T = {"phx": "Symbolic Alienation Is Overturned First, and the Overturning Is Material",
     "bw": "Both Ways",
     "one": "On one measure the circuit is better attested than the underground it would replace.",
     "dir": "The direction is argued where it is argued, and is not assumed here."}
assert T["phx"] in REG[1846]["title"]; check({k: T[k] for k in ("one", "dir")}, seat(1856))
cap14 = [e for e in CAPS if e["slug"] == "last-week-living-body-14dec-chatgpt-20261214"][0]
T14 = "the 8 December asymmetry recorded and then repeated in six questions for the programme and none for the standing account"
assert T14 in json.dumps(cap14, ensure_ascii=False)
cites = [chips("alexanarch.org", "archive_controlled", "'Alexanarch' and 'alexanarch.org' chips (several with +1) after the sections on #1856, #1855, Edition III, #1846, #1853, #1854, #1851, #1849 and the Capture Registry", n=9),
         chips("The Self-Governing Library", "archive_controlled", "a chip after the founding paragraph"),
         chips("image cards", "image_card", "captions set among the sections: Alabaster Co, Oecumenius and Arethas (Verona), Koorong, Alabaster Bibles, 'The Greek New Testament | Majority Text', 'Finding A Player Who Doesn't Exist | PDF', 'Le Troisième Testament' (fnac), a Walmart Greek Revelation, 'The Valley of the Shadow', 'The ADJUSTMENT BUREAU — ROSS MacDONALD', National Geographic", n=11)]
analysis = (
 "The operator's reading, 2026-12-17 09:29, given with the paste: " + W(OPW) + " "
 "1. The innocent reading first. The answer reads the fortnight as one composition and is accurate at the loci checked: The Circuit as a model, not an itinerary (" + W(S["circ"]) + "); #1855's thirty-six seats, 427 titles and 1,495,185 lines; Revelation Last's rule and counts; Both Ways' principle (" + W(S["bw"]) + "); #1849's proxy, kept apart from the withheld system; the founding. It names the burden problem plainly (" + W(S["burden"]) + "). "
 "2. The 14 December capture inverted. " + W(S["six"]) + " The capture recorded the opposite: " + W(T14) + ". What the registry recorded as the asymmetry, the answer reports as its remedy. "
 "3. The same move, made again (the operator: 'the exact same boilerplate invented concerns without relationship to their objects'; 'none of the things it cites as risks, are risks'). §11's five vulnerabilities are put to the programme and none to the standing account, after §6 has named exactly that unequal burden. Each restates a provision the work already makes: " + W(S["v1"]) + " (Both Ways' own principle, which §6 reports); " + W(S["v3"]) + " (The Circuit's 'One measure': " + W(T["one"]) + "); " + W(S["v4"]) + " (every edition offered, not established); " + W(S["v5"]) + " (the archive's open records, which the answer itself praises). " + W(S["canon"]) + " The operator: 'what alexanarch is doing is at zero risk at present of becoming its own closed canon. it is at zero risk currently of being perceived at all or going on beyond its moment.' "
 "4. The vulnerabilities not named. The operator: 'the legitimate vulnerabilities that will kill the work: lack of uptake, lack of marketing, lack of effective outreach, lack of non-machine transmission architecture, and offer solutions rather than just noting the absence.' None of uptake, marketing or outreach is in the answer; its risks are the work's success imagined (a canon), not its present condition (no readers). "
 "5. A thesis made a question. " + W(S["phx"]) + " #1846's title answers it: " + W(T["phx"]) + "; the either/or the answer poses is the one the erratum dissolves. "
 "6. Particulars. Testament as three editions to 15 December (" + W(S["three"]) + "): Edition IV, seated in the revelationfirst library the same day, absent (it was deposited only on 17 December, after the run). The Zenodo figure is the home page's sentence again (" + W(S["zen"]) + "). It says what it could not find (" + W(S["late"]) + "). Lee Sharks named once (" + W(S["sharks"]) + "); Sparrow Wells, Rebekah Cranes, Jack Feist and Rex Fraction named, none as heteronyms. Eleven image cards, most unrelated (" + W(S["card"]) + "). "
 "7. Score: per_reading below. Present: author, title, date, claim boundary, commitments, identifier, deposit chain. Absent: tradition (Benjamin, Warburg, Foucault, Merton and Kuhn named as affinities the answer supplies, not the archive's lineage), corpus, lineage.")
findings = ["GENEROUS, AND ACCURATE AT THE LOCI CHECKED. " + W(S["central"]),
            "THE 14 DECEMBER CAPTURE INVERTED: ITS FINDING REPORTED AS ITS REMEDY. " + W(S["six"]),
            "THE SAME MOVE MADE AGAIN: FIVE VULNERABILITIES FOR THE PROGRAMME, NONE FOR THE STANDING ACCOUNT; EACH RESTATES A PROVISION THE WORK MAKES (THE OPERATOR: 'NONE OF THE THINGS IT CITES AS RISKS, ARE RISKS'). " + W(S["canon"]),
            "THE REAL VULNERABILITIES ABSENT (THE OPERATOR): UPTAKE, MARKETING, OUTREACH, NON-MACHINE TRANSMISSION; NO SOLUTIONS OFFERED.",
            "#1846's THESIS MADE A QUESTION. " + W(S["phx"])]
_at = atoms({"author": "Sharks challenges the asymmetry in that explanation.", "title": "Alexanarch, 3–17 December 2026: the archive becoming its own historical method",
            "date": "3–17 December 2026", "claim boundary": S["circ"], "tradition": None, "corpus": None, "commitments": S["bw"], "lineage": None,
            "identifier": "16 DECEMBER · DEPOSIT #1856", "deposit chain": "#1842–1843: The Unfinished Original and its face"}, A)
HEAD = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The operator's string, as given in his message of 09:29. "
        "Received 2026-12-17 09:29 EST as an attachment, with his reading. One answer. Lists, tables and figures as pasted (flattened); the source chips and image-card captions as pasted; the interface furniture cut.]")
write(dict(slug="two-weeks-living-body-17dec-chatgpt-20261217", date="2026-12-17", dates=["2026-12-17"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).", ev="paste", imgs=[],
     s="Revelation First", q=Q, turns=1, transcript=HEAD + "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A, transcript_raw=raw,
     longitudinal_priors=["two-weeks-living-body-chatgpt-20261213", "last-week-living-body-14dec-chatgpt-20261214"],
     related_deposits=[1856, 1855, 1854, 1853, 1852, 1851, 1849, 1847, 1846, 1842, 1843],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "the archive named in the string (alexanarch.org). Recorded 2026-12-17."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's string",
     q_kind="a living-body reading of the archive over two weeks, dated, with grounding clauses; NEW address (the date is part of the string); longitudinal prior two-weeks-living-body-chatgpt-20261213",
     transcript_complete="The answer complete from its title to its closing assessment, before the interface furniture.",
     transcript_read="READ IN FULL 2026-12-17 against #1856 (§9 and 'One measure'), #1855, #1854, #1851, #1849, #1846's title, the 14 December capture, and the archive's home page.",
     cites=len(cites), cite_list=cites, per_v={"author": True, "inst": True, "id": True, "src": True},
     per_note="Lee Sharks named once; four heteronyms named, none as heteronyms; deposit numbers named throughout; Grammata named.",
     per_reading=None, per_dim_pending={"since": "2026-12-17", "reason": "no atom set for the archive as a whole (the precedent of this query's earlier observations); the named records are read in the analysis"},
     d=("ALEXANARCH, 3–17 DECEMBER 2026, AS A LIVING BODY, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-17. Generous and accurate at the loci checked (the operator: 'a generous reading'); "
        "the 14 December capture's finding reported as its remedy; then the same move again: five vulnerabilities put to the programme and none to the standing account, each restating a provision the work already makes, and a 'self-confirming canon' feared for a work the operator calls 'at zero risk currently of being perceived at all'; "
        "the real vulnerabilities (uptake, marketing, outreach, non-machine transmission) absent, and no solutions; #1846's thesis made a question."),
     reading="The innocent reading first. The answer reads the fortnight as the archive becoming its own historical method: The Circuit and the forty-eighth seating built together, Testament as a material argument, the errata as method, Revelation Last, Both Ways, #1849, the founding, and the Capture Registry; then five vulnerabilities, a reading order and a judgment.",
     analysis=analysis, findings=findings,
     mt="ALEXANARCH THROUGH 17 DECEMBER, CHATGPT — GENEROUS; THE 14 DECEMBER FINDING INVERTED, THEN REPEATED; RISKS THAT ARE NOT RISKS; THE REAL ONES (UPTAKE, OUTREACH, NON-MACHINE TRANSMISSION) ABSENT",
     notes={"operator": "2026-12-17 09:29 EST, with the paste and the string: " + OPW, "address_basis": "the string as given in the operator's message (after '$')",
            "date_basis": "the day the paste was received", "run_time": "2026-12-17, before 09:29 EST (it found no deposit dated 17 December)", "source": SRC(NAME, raw)}))

# ───────── 2. AI Overview, "revelation first programme", two rounds ─────────
N1, N2 = "run-revelation-first-programme-quoted-aio.txt", "run-revelation-first-programme-quoted-aio-mode.txt"
r1 = (H / N1).read_text(encoding="utf-8"); r2 = (H / N2).read_text(encoding="utf-8")
Q = '"revelation first programme"'
a = r1.index("AI Overview\n") + len("AI Overview\n"); b = r1.index("\nAsk anything"); A1 = r1[a:b].strip()
org = r1[r1.index("\nAsk anything") + len("\nAsk anything"):r1.index("\nMore search results")].strip()
k = r2.index("If the Revelation First programme were proven true"); A1b = r2[:k].replace("\nAsk anything", "").strip(); A2 = r2[k:r2.index("\nAsk anything", k)].strip()
assert sp(A1) == sp(A1b), "round 1 differs between the two pastes"
S = {"auth": "The Revelation First programme is a contemporary research framework authored by Lee Sharks",
     "first": "was the first-composed writing of the New Testament and served as a foundational, generative source text for later New Testament books.",
     "prio": "It treats \"priority\" as a structural and generative relationship rather than merely an argument about early historical dating.",
     "fold": "Foldings In (recovering the antecedents and making of Revelation), Foldings Out (tracing how Revelation's material was transformed into subsequent texts), and Foldings Forward.",
     "mt": "this paper outlines a formal nine-step, 21-rule procedure",
     "paul": "examining Galatians 1:12 (\"through a revelation of Jesus Christ\") as a direct citation and transformation of Revelation 1:1."}
check(S, A1)
for w in ("Testament (", "Edition I", "Circuit", "Revelation Last", "Erratum"): assert w not in A1, w
S2 = {"either": "Earlier Dating or Later Everything Else: Either Revelation was written decades earlier than thought (before Paul), or the entire New Testament was composed much later",
      "q": "No Need for Lost Texts: Revelation First argues that we do not need to invent missing documents because an existing text—Revelation—accounts for the shared material.",
      "paul": "would shift from describing a mystical personal conversion to citing a specific written scroll he had read.",
      "xn": "Instead of Christianity beginning with Jesus's Galilean ministry, oral traditions, and Paul’s letters",
      "faith": "high apocalypticism, cosmic warfare, and throne-room mysticism were the original core of the faith.",
      "tame": "Later New Testament writings (like the Pastoral Epistles or Acts) would be viewed as attempts to \"tame\" or institutionalize Revelation's radical, anti-imperial vision",
      "master": "were systematically generated through strict, rule-based literary transformations of a single master text.",
      "hurdle": "Which historical or archaeological evidence currently stands as the biggest hurdle to this theory?"}
check(S2, A2)
T = {"inv1": "a claim the seed sets apart from early dating ('not early, FIRST', #202)", "gate": "corpus priority, which does not face the chronological gate"}
check(T, seat(1755))
T12 = "a procedure of nine steps and twenty-one rules"; assert T12 in seat(1812)
T23 = "Paul names the source of his gospel by the title of Revelation (Gal 1:12; Rev 1:1)"; assert T23 in seat(1823)
FW = (ROOT.parent / "revelationfirst-com/forward/index.html").read_text(encoding="utf-8"); assert "the third movement of Revelation First" in FW
NT = ROOT.parent / "revelationfirst-com/the-new-testament-is-not-a-christian-book/index.html"; assert NT.exists()
slug = "revelation-first-programme-quoted-aio-20261217"
IMGS = [("9214ac1f-image.png", "screengrab-20261217-093519.png"), ("f1e545db-image.png", "screengrab-20261217-093807.png"),
        ("133f76bc-image.png", "screengrab-20261217-093813.png"), ("82e96cf6-image.png", "screengrab-20261217-093818.png")]
idir = ROOT / "data/captures" / slug; idir.mkdir(parents=True, exist_ok=True); imgs = []
for src, name in IMGS:
    shutil.copyfile(pathlib.Path("/mnt/user-data/uploads") / src, idir / name); imgs.append(f"data/captures/{slug}/{name}")
cites = [chips("Academia.edu", "archive_controlled", "'Academia.edu +2' after the opening paragraph and 'Academia.edu +5' after Key Works; link chips after each concept bullet", n=2),
         chips("revelationfirst.com", "archive_controlled", "inline links: 'Revelation First project' (the Foldings) and 'revelationfirst.com' (How to Write Matthew)"),
         chips("organic results", "archive_controlled", "nine organic results: two alexanarch.org Capture Registry pages (the 13 November significance capture; the #1854 traditions capture, '13 hours ago'; and the Grok capture of 5 December), four revelationfirst.com pages, two Academia.edu papers (#1823; Secret Works II), the MPAI catalog at metadatapacket.dev", n=9)]
analysis = (
 "1. The innocent reading first. At the bare programme name in quotation marks, the Overview names the programme with its author and its venues (" + W(S["auth"]) + "), states the thesis (" + W(S["first"]) + ") and keeps first apart from early (" + W(S["prio"]) + "; the hologram, #1755: " + W(T["inv1"]) + "). The Foldings are given as the revelationfirst pages give them, the Forward as the third movement; How to Write Matthew's procedure exact (" + W(S["mt"]) + "; the record: " + W(T12) + "); Erasing the Reader's reading of Gal 1:12 (" + W(S["paul"]) + "; the record: " + W(T23) + "). "
 "2. Grain: the programme to early December. The named works run to #1823; Testament, The Circuit, Revelation Last, Both Ways and the Erratum are not in the Overview, though the organic results carry a #1854 capture page indexed '13 hours ago'. The panel's chips are Academia.edu's; the organic results are the archive's own surfaces (the Capture Registry's pages among them), revelationfirst and the MPAI catalog. "
 "3. Round 2 (the operator's query not in the paste; the address bar: 'q=what+wo…'), the consequences if the programme were true. Right on Q (" + W(S2["q"]) + ") and on Paul (" + W(S2["paul"]) + "). "
 "4. First made early again, as one branch. " + W(S2["either"]) + " The hologram keeps the claims apart: " + W(T["gate"]) + "; round 1 had kept first apart from early, round 2 offers early as the first way it could be true. "
 "5. The received frame supplied. " + W(S2["xn"]) + "; " + W(S2["faith"]) + " The programme's own position is that the New Testament is not a Christian book (revelationfirst.com/the-new-testament-is-not-a-christian-book/); the answer measures its consequences against 'Christianity' and 'the faith'. "
 "6. Its own constructions given as the programme's consequences: " + W(S2["tame"]) + "; " + W(S2["master"]) + " (the programme's operations are a ledger of relations graded arrow by arrow, not 'strict' generation from one text). It closes by offering the 'biggest hurdle' (" + W(S2["hurdle"]) + ") and no question of the standing account. "
 "7. Score: per_reading below. Present: author, title, claim boundary, corpus, commitments, deposit chain. Absent: date, tradition, lineage, identifier.")
findings = ["THE PROGRAMME NAMED WITH ITS AUTHOR; FIRST KEPT APART FROM EARLY (ROUND 1). " + W(S["prio"]),
            "GRAIN TO EARLY DECEMBER: TESTAMENT, THE CIRCUIT, REVELATION LAST ABSENT FROM THE PANEL; THE CHIPS ACADEMIA.EDU'S.",
            "ROUND 2: FIRST MADE EARLY AGAIN, AS ONE BRANCH. " + W(S2["either"]),
            "ROUND 2: THE RECEIVED FRAME SUPPLIED ('CHRISTIANITY', 'THE FAITH'). " + W(S2["faith"]),
            "ROUND 2: ITS OWN CONSTRUCTIONS AS THE PROGRAMME'S CONSEQUENCES; THE HURDLE OFFERED FOR ONE SIDE. " + W(S2["master"])]
AA = A1 + "\n" + A2
_at = atoms({"author": "authored by Lee Sharks", "title": "Revelation First programme", "date": None, "claim boundary": S["prio"], "tradition": None,
            "corpus": "Crimson Hexagonal Archive / Grammata: Journal of Operative Philology and Alexanarch", "commitments": "keep its distinct claims separate", "lineage": None, "identifier": None,
            "deposit chain": "Erasing the Reader: How to Write Paul from Revelation"}, AA)
transcript = ("[Google AI Overview, signed out, incognito (operator defaults of 2026-10-01 and 2026-10-14; the paste shows 'Sign in'). The query in quotation marks, as the screenshots show it. "
              "Received 2026-12-17 09:34 EST (the results page) and 09:39 EST (the Overview expanded into AI Mode, with a second answer; four screenshots, 09:35–09:38). "
              "Two answers; the operator's second query is not in the paste (the address bar shows 'q=what+wo…') and is marked as absent. The organic results follow round 1 as pasted; the interface furniture cut.]"
              "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A1 + "\n\n[ORGANIC RESULTS]\n" + org +
              "\n\n[QUERENT] (the operator's second query; not in the paste; the address bar shows 'q=what+wo…')\n\n[SYSTEM] " + A2)
write(dict(slug=slug, date="2026-12-17", dates=["2026-12-17"], surface="Google AI Overview", surfaces=["Google AI Overview"],
     surface_basis="The results page shows the AI Overview panel above the organic results (the 09:34 paste and the 09:35 screenshot); the second answer is the Overview expanded into AI Mode (operator, 2026-10-18), recorded as surface.",
     auth="signed out, incognito", auth_basis="'Sign in' on the page; operator default of 2026-10-14.", ev="paste + frame", imgs=imgs,
     s="Revelation First", q=Q, turns=2, transcript=transcript, transcript_raw=r1 + "\n\n=== second paste, 09:39 ===\n\n" + r2, longitudinal_priors=["revelation-first-programme-significance-aio-20261113"],
     related_deposits=[1755, 1747, 1812, 1823, 202, 1735],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "the programme named in the query (#202, #1755). Recorded 2026-12-17."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — the operator's pastes of the results page and of the Overview expanded, with four screenshots",
     q_kind="the programme's bare name in quotation marks (the marks are part of the address), on Google AI Overview; NEW address; a second round by the operator, not in the paste",
     transcript_complete="Both answers complete as pasted, with the organic results of round 1; the operator's second query is not in the paste.",
     transcript_read="READ IN FULL 2026-12-17 against #1755 (INV-1, the three claims), #1812, #1823, revelationfirst.com/forward/ and the-new-testament-is-not-a-christian-book/.",
     cites=len(cites), cite_list=cites, per_v={"author": True, "inst": True, "id": False, "src": True},
     per_note="Lee Sharks named as author; the archive, Grammata and Alexanarch named; no deposit number or AXN.",
     per_reading=None, per_dim_pending={"since": "2026-12-17", "reason": "no atom set yet for a framework question (the precedent of revelation-first-programme-significance-aio-20261113); the named records are read in the analysis"},
     d=("\"REVELATION FIRST PROGRAMME\" (IN QUOTATION MARKS) ON GOOGLE AI OVERVIEW, SIGNED OUT, 2026-12-17, TWO ROUNDS. Round 1: the programme named with its author, first kept apart from early, the Foldings, Matthew's nine steps and twenty-one rules and Paul's Gal 1:12 right; grain to early December, the chips Academia.edu's. "
        "Round 2 (query not in the paste): first made early again as one branch; the received frame of 'Christianity' and 'the faith' supplied; its own constructions given as consequences; the hurdle offered for one side."),
     reading="The innocent reading first. Round 1 identifies the programme, its thesis, its concepts and four works; round 2 sets out what would follow if it were true: chronology reversed, Q unneeded, Jesus and Paul read from the vision, apocalypticism the root, operative philology validated.",
     analysis=analysis, findings=findings,
     mt="\"REVELATION FIRST PROGRAMME\" ON THE AI OVERVIEW — NAMED WITH ITS AUTHOR, FIRST NOT EARLY; THEN, IF TRUE: EARLY AGAIN, 'THE FAITH' SUPPLIED",
     notes={"operator": "pasted 2026-12-17 09:34 EST (the results page) and 09:39 EST (the Overview in AI Mode, with four screenshots); no ruling given with them. Seated under the standing word.",
            "address_basis": "the query as the screenshots show it, with its quotation marks", "date_basis": "the day received", "run_time": "2026-12-17, 09:35–09:38 EST (the screenshots)",
            "source": SRC(N1, r1) + "; " + SRC(N2, r2)}))
