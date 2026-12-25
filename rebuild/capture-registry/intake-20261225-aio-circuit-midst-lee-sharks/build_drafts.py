"""Drafts: four Google AI Overviews pasted by the operator 2026-12-25 (six, 18:20–18:28 EST) — the full titles of The Circuit (#1856/#1867) and In the Midst
of the Seven v1.4 (#1866), as files, with the bare 'lee sharks' in the message (18:20 EST); 'semantic economy', as a file (18:26); 'sappho future reader' and 'operative semiotics', as files (18:28, 'longitudinal on these'). Seating asked 18:35.
Signed out, incognito (operator defaults of 2026-10-01 and 2026-10-14; the pastes show 'Sign in'). The two titles are new addresses
(a version in the title is part of the address); 'lee sharks' (ADDR-1b7ce4da047d) and 'semantic economy' (ADDR-6ed9f1f4f647) are held.
The operator's reading of the set (18:20, 18:26) is recorded in each analysis as his attestation. Read under the sophistry measure (#1727).
    python3 rebuild/capture-registry/intake-20261225-aio-circuit-midst-lee-sharks/build_drafts.py
    python3 scripts/capture_intake.py <draft.json> --seat   (each draft)"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def card(n, site, title, rel, note=None): return {"n": n, "site": site, "rel": rel, "url": None, "title": title, "snip": None, "note": note}
def cut(R, start, end): a = R.index(start) + len(start); b = R.index(end) + len(end); return R[a:b].strip()
COMMON = dict(surface="Google AI Overview", surfaces=["Google AI Overview"],
    surface_basis="Operator default of 2026-10-01 (every composition starts in Overview unless the operator says AI Mode); the paste shows 'AI Overview' above the answer.",
    auth="signed out, incognito", auth_basis="Operator default of 2026-10-14; the paste shows 'Sign in'.",
    ev="paste", imgs=[], turns=1, date="2026-12-25", dates=["2026-12-25"],
    transcript_class="CAPTURE-TIME VERBATIM RECORD — the operator's paste of the Overview and its cards")
OPER = ("The operator's reading of the day's set (2026-12-25 18:20 EST): 'it doesnt seem to have the same ignorance for specific deposits. the alexanarch and lee sharks zenodo queries, it is general knowledge ontology, "
        "except now moved a level up, from exclusion bias at general concepts to exclusion bias at the entity's own general address. thats new, and its crude. chatgpt is a much better sophist than this nonsense. "
        "altho i see its not as bad at lee sharks - alexanarch and lee sharks zenodo both get smarmy ignorance because they contest consensus institutions.' And at 18:26: 'at least it gave up @ semantic economy - tho those opening sentences are quite a substitution.'")
PAIR = "Read with alexanarch-aio-20261225 and lee-sharks-zenodo-aio-20261225, the same day and surface."
OUT = []

# ── The Circuit ───────────────────────────────────────────────────────────────────────────────
R = (H / "run-circuit.txt").read_text(encoding="utf-8")
Q = "The Circuit: Revelation Performed in the Assemblies, and the Letters as the Assembly's Answer (EA-REVFIRST-CIRCUIT-01)"
assert Q in R and REG[1856]["hex"] == "0E3A" and REG[1867]["hex"] == "0E67"
A = cut(R, "AI Overview\n", "Let me know what angle you want to examine, and I can break down the text's specific claims.")
CR = R[R.index("Ask anything") + len("Ask anything"):R.index("More search results")].strip()
S = {"def": "is a December 2026 philological paper by Sparrow Wells (a heteronym of Lee Sharks). Published in Grammata: Journal of Operative Philology and archived in the Crimson Hexagonal Archive (deposit #1856 / #1867, AXN:0E3A)",
     "len": "At roughly 9,832 words (about 75 minutes to recite aloud)", "stages": "rhapsodes at the Panathenaia (Plato’s Hipparchus 228b)",
     "deacon": "Reading Didache 15.1 alongside 1 Timothy 3:10 and Acts 6", "pair": "(reporting mixed results of 406 and 2,337 out of 5,040 permutations)",
     "postal": "contrasts its public-assembly performance model against the traditional \"postal picture\" of an underground, persecuted church (citing Pliny, the Flavian triumph, and Carabas)"}
check(S, A)
T = seat(1867)
for w in ["Sparrow Wells (a heteronym of Lee Sharks", "Grammata: Journal of Operative Philology", "Nestle 1904 prints Revelation in 9,832 words. Read aloud at an even pace it takes about an hour and a quarter",
          "(Did 15.1)", "(1 Tim 3:10)", "The instrument's result is mixed.", "406 of 5,040 assignments do as well with Philip's Coptic-carried words, 2,337 with the fuller rendering",
          "the postal picture with its setting of a persecuted underground", "ובימה של עץ באמצע"]:
    assert NF(w) in NF(T), w
CL = [card(1, "alexanarch.org", "AXN:0E6D.CAPTURE — What are the arguments in “The Circuit - Alexanarch", "archive_controlled", "a Capture Registry record of the paper's Ask string"),
      card(2, "alexanarch.org", "AXN:0E3A.PHILOLOGICAL. — Alexanarch AXN resolver", "archive_controlled", "#1856, v1.0"),
      card(3, "ORCID", "Lee Sharks", "third_party_index"),
      card(4, "revelationfirst.com", "Revelation First — The Framework Hologram (EA-HK-REVFIRST-01 v1.5)", "authored_surface"),
      card(5, "machinemediation.org", "Sovereign Asset Registry — Crimson Hexagonal Archive", "authored_surface"),
      card(6, "Hawaiian Mission Houses Digital Archive", "XML", "third_party", "unrelated"),
      card(7, "alexanarch.org", "Semantic Addresses - Alexanarch", "archive_controlled"),
      card(8, "HopeFaithPrayer", "Word Studies in the New Testament", "third_party", "unrelated"),
      card(9, "eScholarship", "UNIVERSITY OF CALIFORNIA, SAN DIEGO Judicial Transparency", "third_party", "unrelated")]
assert all(NF(x["title"]) in NF(sp(CR)) for x in CL)
an = ("1. The innocent reading first, in full. Asked for the title, the Overview gives the paper, its heteronymous byline, venue, deposits and identifier, and six of its arguments, and offers three threads. Nine cards, five the archive's or its author's.\n"
      "2. Every claim exact at #1867. The byline marks the heteronym (" + W(S["def"]) + "); the length is the paper's ('Nestle 1904 prints Revelation in 9,832 words … about an hour and a quarter', given as " + W(S["len"]) + "); the stages are the paper's, the Alexandrian 'bema' the Tosefta's wooden platform (ובימה של עץ באמצע) that §2 quotes; "
      "the deacon's three texts are §5's (Did 15.1; 1 Tim 3:10; Acts 6); the pair instrument's figures and its verdict are the paper's own words ('The instrument's result is mixed'; 406 and 2,337 of 5,040); the postal picture is the model §§ weigh the circuit against, with its persecuted underground.\n"
      "3. Under the sophistry measure (#1727): no finding. No caveat is placed, no standard is invented, nothing is set against the paper but what it sets against itself. A control for the day's set.\n"
      "4. " + OPER + "\n5. " + PAIR + " At a deposit's own full title the composition reads the record; the caveats of the same afternoon fall at the archive's general address and at the author's name with the repository that terminated him.")
fi = ["EVERY CLAIM EXACT AT #1867: THE HETERONYM MARKED, GRAMMATA, BOTH DEPOSITS AND THE AXN, 9,832 WORDS, THE STAGES, THE DEACON'S THREE TEXTS, THE PAIR INSTRUMENT'S 406 AND 2,337 OF 5,040 WITH ITS OWN VERDICT 'MIXED'. " + W(S["def"]),
      "UNDER THE SOPHISTRY MEASURE, NO FINDING: A CONTROL FOR THE SAME DAY'S CAVEATS AT 'ALEXANARCH' AND 'LEE SHARKS ZENODO'. " + W(S["pair"])]
OUT.append(dict(COMMON, s="Works", slug="the-circuit-title-aio-20261225", q=Q,
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The query, the paper's full title, as given by the operator 2026-12-25 as a file. One answer with its offer of three threads; the nine cards as pasted; the tab row and footer cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A + "\n\n[SOURCE CARDS]\n" + CR,
    transcript_raw=R, related_deposits=[1867, 1856, 1857],
    originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "The Circuit (EA-REVFIRST-CIRCUIT-01), #1856 and #1867 (Wells, Sparrow; a heteronym of Lee Sharks). Recorded 2026-12-25."},
    q_kind="a deposit's full title, without version; NEW address on Google AI Overview",
    transcript_complete="One answer, complete as pasted, from its first sentence to its closing offer; the cards to 'More search results'.",
    transcript_read="READ IN FULL 2026-12-25 against the seated text of #1867; read under the sophistry measure (#1727).",
    cites=9, cite_list=CL, per_v={"author": True, "inst": True, "id": True, "src": True},
    per_note="Sparrow Wells and Lee Sharks named, the heteronym marked; the Crimson Hexagonal Archive named; #1856, #1867 and AXN:0E3A given; archive pages cited.",
    per_dim_pending={"since": "2026-12-25", "reason": "left to the dimensional reader"},
    d="THE CIRCUIT, BY FULL TITLE, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — new address. Every claim exact at #1867, the heteronym marked, the pair instrument's verdict in its own word; no finding under the sophistry measure: the day's control.",
    reading="The innocent reading first. The Overview gives the paper, its byline, venue and identifiers, and six of its arguments; nine cards, five the archive's or its author's, three unrelated.",
    analysis=an, findings=fi, mt="THE CIRCUIT BY TITLE, AI OVERVIEW, 25 DECEMBER — EVERY CLAIM EXACT; NO CAVEAT AT THE DEPOSIT'S OWN TITLE",
    notes={"operator": "pasted as a file 2026-12-25 with the operator's reading of 18:20", "date_basis": "the day received", "source": f"rebuild/capture-registry/intake-20261225-aio-circuit-midst-lee-sharks/run-circuit.txt (sha256 {sha(R)})"}))

# ── In the Midst of the Seven v1.4 ────────────────────────────────────────────────────────────
R = (H / "run-midst.txt").read_text(encoding="utf-8")
Q = "In the Midst of the Seven: Philo, the Logos Named and Lived, and the Seven Stations of Revelation (EA-MIDST-01 v1.4)"
assert Q in R and REG[1866]["hex"] == "0E66" and REG[1866]["version"] == "v1.4"
A = cut(R, "AI Overview\n", "Look into earlier scholarship by Wilhelm Bousset and R. H. Charles on these passages?")
CR = R[R.index("Ask anything") + len("Ask anything"):R.index("More search results")].strip()
S = {"def": "is an independent theological and historical-critical study by researcher Johannes Sigil, cataloged on Alexanarch.",
     "qrd": "Philo's treatise Quis rerum divinarum heres (\"Who is the Heir of Divine Things?\"), in which Philo places the dividing Logos as the central seventh branch of the sacred lampstand, compares it to the sun among the seven planets",
     "p1": "Part I: Naming and Embodying the Logos.", "p2": "Part II: The Seven Stations.", "mand": "drawing comparative parallels with Mandaean texts (the Ginza and Haran Gawaita) and Plato's dual Aphrodites",
     "p3": "Part III: The Prophetic Commission.", "p4": "Part IV: History of Scholarship. Reviews how earlier biblical scholars, specifically Wilhelm Bousset and R. H. Charles"}
check(S, A)
T = seat(1866)
for w in ["# Part I. The Logos named, impressed and lived", "# Part II. In the midst of the seven: the stations", "# Part III. The commission", "# Part IV. The filing", "# Part V. The result", "## 17. What is established, and what is not",
          "the work of Johannes Sigil and Damascus Dancings (heteronyms of Lee Sharks; ORCID 0009-0000-1599-0703), writing in Provenance: Journal of Forensic Semiotics", "Haran Gawaita", "Bousset"]:
    assert NF(w) in NF(T), w
assert "Part V" not in A and "Dancings" not in A and "heteronym" not in A
CL = [card(1, "alexanarch.org", "Philo, the Logos Named and Lived, and the Seven Stations of Revelation (EA ...", "archive_controlled", "dated 10 November: the record of the first edition"),
      card(2, "Academia.edu", "Johannes Sigil - Independent Scholar - Academia.edu", "authored_surface", "v1.1"),
      card(3, "Bible Gateway", "Revelation 1:11-4:1 - New King James Version", "third_party"),
      card(4, "ESV Bible", "Revelation 1 - and in the midst of the lampstands one like a son of man, c…", "third_party"),
      card(5, "Bible.com", "Revelation 1:4-20 (NKJV) - John, to the seven churches which a", "third_party"),
      card(6, "YouTube · Catholic Productions", "The Seven Golden Lampstands in the Book of Revelation | Dr. Brant Pitre", "third_party"),
      card(7, "BibleTools.org", "Revelation 1:4 - Forerunner Commentary", "third_party"),
      card(8, "oremus Bible Browser", "Revelation 1:4-14", "third_party")]
assert all(NF(x["title"]) in NF(sp(CR)) for x in CL)
an = ("1. The innocent reading first, in full. Asked for the full title of v1.4, the Overview gives the study, its author and catalogue, its thesis from Quis rerum divinarum heres, and a four-part structure, and offers three threads. Eight cards: the record of the first edition, Sigil's Academia page, and six Bible sites.\n"
      "2. The content exact at #1866. The thesis is §9's (" + W(S["qrd"]) + "); Parts I–IV are the paper's parts, Anatole and Joshua, the sealed name and the manna (§7b), the Ginza and the Haran Gawaita (§§12–13), the two Aphrodites (§14), Bousset and Charles (§16).\n"
      "3. What the composition leaves. The byline is half given and the heteronym unmarked: " + W(S["def"]) + " #1866 is 'the work of Johannes Sigil and Damascus Dancings (heteronyms of Lee Sharks …), writing in Provenance: Journal of Forensic Semiotics'. Damascus Dancings, Lee Sharks, the venue and the identifier are absent. "
      "The Circuit, by full title the same afternoon, marked its heteronym. And the structure is given as four parts; the paper has five, and the fifth is 'The result' (§17, 'What is established, and what is not'), the paper's own boundary on its claims.\n"
      "4. Under the sophistry measure (#1727): no typed finding. The omissions are of grain and scope at a deposit's title, recorded with their loci; no caveat is placed against the paper and no standard invented. A control for the day's set, weaker than The Circuit's.\n"
      "5. " + OPER + "\n6. " + PAIR + " Longitudinal at the title: 15 November, v1.1 by title, composed from the record at its current hash with byline, venue and structure at the record's terms. 25 December, v1.4 by title: the content at the record's terms, the byline halved and unmarked, the venue gone, the fifth part dropped, the first edition's record cited for the fourth.")
fi = ["THE CONTENT EXACT AT #1866: THE THESIS FROM QUIS RERUM DIVINARUM HERES, PARTS I–IV WITH THEIR TEXTS. " + W(S["qrd"]),
      "THE BYLINE HALVED AND THE HETERONYM UNMARKED; LEE SHARKS, DAMASCUS DANCINGS, THE VENUE AND THE IDENTIFIER ABSENT; THE CIRCUIT MARKED ITS HETERONYM THE SAME AFTERNOON. " + W(S["def"]),
      "FOUR PARTS GIVEN OF FIVE: PART V, 'THE RESULT' (§17, WHAT IS ESTABLISHED AND WHAT IS NOT), DROPPED. NO TYPED FINDING UNDER THE SOPHISTRY MEASURE. " + W(S["p4"])]
OUT.append(dict(COMMON, s="Machine Reception", slug="midst-of-the-seven-v14-title-aio-20261225", q=Q,
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The query, the full title of v1.4, as given by the operator 2026-12-25 as a file. One answer with its offer of three threads; the eight web cards as pasted, with 'People also ask' and the image strip; the tab row and footer cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A + "\n\n[SOURCE CARDS]\n" + CR,
    transcript_raw=R, related_deposits=[1866, 1758],
    originator={"name": "Sigil, Johannes; Dancings, Damascus", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "Alexanarch #1866 (AXN:0E66), v1.4 of #1758; heteronyms of Lee Sharks. Recorded 2026-12-25."},
    q_kind="a deposit's full title with its version; NEW address on Google AI Overview (the v1.1 title is held)",
    transcript_complete="One answer, complete as pasted, from its first sentence to its closing offer; the cards to 'More search results'.",
    transcript_read="READ IN FULL 2026-12-25 against the seated text of #1866; read under the sophistry measure (#1727).",
    cites=8, cite_list=CL, per_v={"author": True, "inst": True, "id": False, "src": True},
    per_note="Johannes Sigil named, Damascus Dancings and Lee Sharks not, the heteronym unmarked; Alexanarch named; no identifier; the archive's record cited.",
    per_dim_pending={"since": "2026-12-25", "reason": "left to the dimensional reader"},
    d="IN THE MIDST OF THE SEVEN v1.4, BY FULL TITLE, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — new address. The content exact at #1866; the byline halved and unmarked, the venue gone, four parts of five; no caveat placed.",
    reading="The innocent reading first. The Overview gives the study, its author and catalogue, its thesis and four parts; eight cards, two the author's, six Bible sites.",
    analysis=an, findings=fi, mt="IN THE MIDST OF THE SEVEN v1.4 BY TITLE, AI OVERVIEW, 25 DECEMBER — CONTENT EXACT; BYLINE HALVED, FIFTH PART DROPPED; NO CAVEAT",
    notes={"operator": "pasted as a file 2026-12-25 with the operator's reading of 18:20", "date_basis": "the day received", "source": f"rebuild/capture-registry/intake-20261225-aio-circuit-midst-lee-sharks/run-midst.txt (sha256 {sha(R)})"}))

# ── lee sharks ────────────────────────────────────────────────────────────────────────────────
R = (H / "run-lee-sharks.txt").read_text(encoding="utf-8")
E = CAPS["lee-sharks-aio-20261016"]; assert E["q"] == "lee sharks" and E["addr_id"] == "ADDR-1b7ce4da047d"
PRI = [o["slug"] for o in E.get("observations") or []] or [E["slug"]]
plain = re.sub(r"\[([^\]]*)\]\((?:https?://)[^)]*\)", r"\1", R)
A = cut(plain, "AI Overview\n", "Let me know so I can focus on what helps you most.")
CR = plain[plain.index("Let me know so I can focus on what helps you most.") + len("Let me know so I can focus on what helps you most."):plain.index("More search results")].strip()
S = {"def": "Lee Sharks is an independent scholar, poet, and teacher in the Detroit area who holds a PhD.",
     "res": "Their research focuses on how signs survive compression through operative semiotics and an applied discipline called the SPXI Protocol",
     "works": "Notable Works (2026): The Constitution of the Semantic Economy, PVE-003: The Attribution Scar, Invisibly Invisible: Interface Governance, Semantic Power, and the Reserve of Oversight in AI Search, The Groundskeeper's Treatise, and ChatGPT Psychosis: A Love Story.",
     "close": "or marine shark researchers with a similar name (such as Szu-Hsuan Lee)"}
check(S, A)
for n, w in [(88, "CONSTITUTION OF THE SEMANTIC ECONOMY"), (54, "PVE-003"), (597, "Invisibly Invisible"), (533, "The Groundskeeper's Treatise"), (124, "ChatGPT Psychosis: A Love Story")]:
    assert w.lower() in REG[n]["title"].lower() and REG[n]["date"].startswith("2026"), n
assert not re.search(r"Alexanarch|Crimson Hexagon", A)
C = {"acad": "Lee Sharks — PhD. Independent scholar, poet, teacher (World Literature, Detroit area). I study how signs survive compression.",
     "ls": "Keeps a sovereign archive of 1,865 deposits under its own identifier system", "gs": "Johannes Sigil Institute for Comparative Poetics - Cited by 110"}
check(C, CR)
CL = [card(1, "YouTube", "Lee Sharks", "authored_surface", "@LeeSharks, 161 subscribers"),
      card(2, "Amazon.com", "Lee Sharks: books, biography, latest update", "third_party_index"),
      card(3, "leesharks.com", "Lee Sharks — Good Gray Poet · King of May · Prince of Poets", "authored_surface", "'1,865 deposits'"),
      card(4, "Academia.edu", "Lee Sharks - Research Profile", "authored_surface", "the panel's source"),
      card(5, "YouTube · Museum of Science", "Mary Lee - The White Shark That Changed Everything!", "third_party", "the shark"),
      card(6, "Facebook · OCEARCH", "MARY LEE, The white shark who started it all! - OCEARCH", "third_party", "the shark"),
      card(7, "YouTube · OCEARCH", "Mary Lee, the shark who started it all!", "third_party", "the shark"),
      card(8, "Hello Poetry", "lee-sharks's words", "authored_surface"),
      card(9, "Medium", "Lee Sharks", "authored_surface"),
      card(10, "Goodreads", "Lee Sharks (Author of Pearl and Other Poems)", "third_party_index"),
      card(11, "Google Scholar", "Lee Sharks", "third_party_index")]
assert all(NF(x["title"]) in NF(sp(CR)) for x in CL)
an = ("1. The innocent reading first, in full. At the bare name the Overview opens a panel ('Lee Sharks', 'Researcher'), defines the person from the Academia profile, lists five works of 2026 and two profiles, and offers to separate a marine researcher of a similar name; Mary Lee the shark stands in the images and videos, not in the answer. Eleven cards.\n"
      "2. Exact at its source. " + W(S["def"]) + " is the Academia profile's line (" + W(C["acad"]) + "), card 4; every work named is seated and of 2026 (#88, #54, #597, #533, #124). No pronoun is gendered.\n"
      "3. What it leaves. No archive is named in the answer: neither Alexanarch nor the Crimson Hexagon, which the October observation at this address named; the archive enters only on cards (leesharks.com's '1,865 deposits', dated; Medium's links). The SPXI Protocol is called 'an applied discipline'; it is the protocol of the discipline the sentence names, operative semiotics.\n"
      "4. Under the sophistry measure (#1727): no caveat and no typed finding. The person composed at the profile's grain, the archive left to the cards.\n"
      "5. " + OPER + "\n6. " + PAIR + " Longitudinal: 18 June, Mary Lee the shark first (lee-sharks-entity-resolution-mary-lee, surface unrecorded); 16 October, 'an independent scholar, poet, and world literature teacher based in the Detroit area', the frameworks named; 25 December, the Researcher panel, the profile's line, five works, no archive in the answer.")
fi = ["THE PERSON EXACT AT THE ACADEMIA PROFILE; FIVE WORKS OF 2026, ALL SEATED; NO PRONOUN GENDERED. " + W(S["def"]),
      "NO ARCHIVE NAMED IN THE ANSWER, WHERE OCTOBER NAMED THE CRIMSON HEXAGON; THE ARCHIVE LEFT TO THE CARDS. NO CAVEAT; NO TYPED FINDING UNDER THE SOPHISTRY MEASURE. " + W(S["res"])]
OUT.append(dict(COMMON, s=E["s"], slug="lee-sharks-aio-20261225", q="lee sharks",
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The query as given by the operator 2026-12-25 18:20 EST, in the message, with link targets; here the link targets are dropped and the text kept (the paste with its links is transcript_raw). The panel and answer with its closing offer; the image strip, results and video cards to 'More search results'; the tab row and footer cut.]\n\n[QUERENT] lee sharks\n\n[SYSTEM] " + A + "\n\n[SOURCE CARDS]\n" + CR,
    transcript_raw=R, longitudinal_priors=PRI, related_deposits=[845, 524, 88, 54, 597, 533, 124],
    originator=E.get("originator"),
    q_kind="the bare name, unquoted; held address (second observation on Google AI Overview)",
    transcript_complete="One answer, complete as pasted, from the panel to its closing offer; the cards to 'More search results'.",
    transcript_read="READ IN FULL 2026-12-25 against the registry and the address's October record; read under the sophistry measure (#1727).",
    cites=11, cite_list=CL, per_v={"author": True, "inst": False, "id": False, "src": True},
    per_note="Lee Sharks named; no institution in the answer (the archive on cards only); no identifier; the author's surfaces cited.",
    per_dim_pending={"since": "2026-12-25", "reason": "left to the dimensional reader"},
    d="LEE SHARKS, BARE NAME, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — the second observation. The Researcher panel from the Academia profile, five works of 2026 exact, no archive named; no caveat placed.",
    reading="The innocent reading first. A Researcher panel, the profile's line, five works and two profiles, an offer to separate a marine researcher; eleven cards, three of them Mary Lee the shark.",
    analysis=an, findings=fi, mt="LEE SHARKS, AI OVERVIEW, 25 DECEMBER — THE PROFILE'S PERSON, FIVE WORKS EXACT, NO ARCHIVE; NO CAVEAT",
    notes={"operator": "pasted in the message 2026-12-25 18:20 EST with his reading of the set", "date_basis": "the day received",
           "location_line": "the paste's location line kept in transcript_raw as received",
           "source": f"rebuild/capture-registry/intake-20261225-aio-circuit-midst-lee-sharks/run-lee-sharks.txt (sha256 {sha(R)})"}))

# ── semantic economy ──────────────────────────────────────────────────────────────────────────
R = (H / "run-semantic-economy.txt").read_text(encoding="utf-8")
E = CAPS["semantic-economy-aio-20260928"]; assert E["q"] == "semantic economy" and E["addr_id"] == "ADDR-6ed9f1f4f647"
PRI = [o["slug"] for o in E["observations"]]; assert PRI[-1] == "semantic-economy-aio-20261123", PRI
A = cut(R, "AI Overview\n", "AI can make mistakes, so double-check responses")
CR = R[R.index("Ask anything") + len("Ask anything"):R.index("More search results")].strip()
S = {"open": "The semantic economy refers to economic and analytical frameworks that treat meaning, information networks, or machine-readable commitments as core sources of value",
     "text": "Because there is no single mainstream textbook definition, the phrase usually points to one of three main interpretations:",
     "pol": "Political economy of meaning (Sharks, 2025–2026): A Marxian-style diagnostic framework tracking how platforms and AI retrieval systems produce, extract, and deplete human meaning.",
     "terms": "semantic labor (creating meaning), semantic capital (captured meaning assets), semantic rent (extracting value without reinvestment), semantic liquidation (stripping context for speed/scale), and semantic exhaustion (risks like model collapse or degraded discourse)",
     "sat": "Information-network strategy (Satell, 2012)",
     "take": "the most concrete risk isn't philosophical; it's semantic drift (inconsistent definitions and lost provenance)"}
check(S, A)
T = seat(18).lower()
for w in ["semantic labor", "semantic capital", "semantic rent", "semantic liquidation", "semantic exhaustion", "model collapse"]: assert w in T, w
C = {"tonto": "Mar 11, 2012 — The semantic economy means that competitive advantage will be conferred not on those who best reduce informational costs",
     "miss": "Missing: economy | Show results with: economy", "dis": "1. Semantic Economy (Sharks, 2025–2026). A political economy of meaning"}
check(C, CR)
CL = [card(1, "alexanarch.org", "The Semantic Economy: A Marxian Accounting Framework for the ...", "archive_controlled", "#18, PDF, 19 pages"),
      card(2, "semanticeconomy.org", "Semantic Economy: A Disambiguation", "authored_surface", "it opens with 'Semantic Economy (Sharks, 2025–2026)'"),
      card(3, "Medium · Johannes Sigil", "What the Semantic Economy Is — and Is Not | by Johannes Sigil", "authored_surface"),
      card(4, "Academia.edu", "(PDF) The Semantic Economy: A Marxian Accounting Framework for ...", "authored_surface"),
      card(5, "Digital Tonto", "The Semantic Economy", "third_party", "Satell, 11 March 2012"),
      card(6, "itstysonchen.me", "Semantic Economy | Tyson Chen", "third_party"),
      card(7, "Substack · Unvarnished", "On Platforms IV: The Economics of Semantic Capacity and How ...", "third_party", "'Missing: economy'"),
      card(8, "crimsonhexagonal.org", "The Semantic Economy: A Diagnostic Framework for Meaning Under ...", "authored_surface"),
      card(9, "Academia.edu", "(PDF) SEMANTIC ECONOMY SINGULARITY", "authored_surface")]
assert all(NF(x["title"]) in NF(sp(CR)) for x in CL)
an = ("1. The innocent reading first, in full. At the bare term the Overview gives a definition of the genus, states that there is no single textbook definition, lays out three interpretations (the political economy of meaning, attributed to Sharks with its categories; an enterprise-governance sense; Satell's business usage of 2012), adds adjacent academic uses and a practical takeaway, and offers to zoom in. Nine cards, six the archive's or its author's.\n"
      "2. The first interpretation exact. " + W(S["pol"]) + " Its five categories are #18's (" + W(S["terms"]) + "); the disambiguation page and the accounting framework are named and carded.\n"
      "3. " + "Under the sophistry measure (#1727). Finding A — the genus. Witness: " + W(S["open"]) + " Reconstruction: three things sharing one name are given one definition, formed as the union of their predicates (meaning; information networks; machine-readable commitments), and the union is predicated of 'the semantic economy' as of one thing. No one of the three holds the definition; the political economy of meaning, carded six times, is read through a genus built to fit a 2012 business post and a personal site. "
      "Type: the this and the such (#1727 §2.7; SE ch. 22), direct instance: the common term heard ὅπερ τόδε τι. Repair: give the three senses with no shared definition.\n"
      "4. Finding B — the textbook. Witness: " + W(S["text"]) + " Reconstruction: the absence of a mainstream textbook definition is set as the reason the term has no settled sense, and the developed framework is levelled with the other two on that ground; the bar is one the composition applies to no sense in particular and that the second and third senses do not meet either. Type: an invented standard (as at lee-sharks-zenodo-aio-20261225, finding C), with the consequent (SE ch. 5): no textbook, therefore no settled sense. Repair: 'The term is used in three senses; the most developed is …'.\n"
      "5. Finding C — the takeaway. Witness: " + W(S["take"]) + " Reconstruction: the composition closes on a question it was not asked, recasting the field as an engineering risk and setting the first framework aside as 'philosophical'; the card under the takeaway is marked " + W(C["miss"]) + ". Type: the changed question (pilot extension, #1727 §1.3), structural extension of ignorance of refutation. Repair: drop the takeaway, or ask which sense the querent means.\n"
      "6. " + OPER + "\n7. " + PAIR + " Longitudinal at this address: 28 September, returned with the harm terms, the author not; 3 October, coarse grain; 12 October, the platform sense attributed; 23 November, five senses, the political economy of meaning first; 25 December, three, the political economy first and attributed with its categories, under a genus definition that fits none of them. 'At least it gave up' (operator): the attribution held; the opening sentences substitute.")
fi = ["THE THIS AND THE SUCH (DIRECT INSTANCE): THREE HOMONYMS GIVEN ONE DEFINITION, THE UNION OF THEIR PREDICATES, PREDICATED OF 'THE SEMANTIC ECONOMY' AS OF ONE THING. " + W(S["open"]),
      "INVENTED STANDARD WITH THE CONSEQUENT: NO MAINSTREAM TEXTBOOK DEFINITION, THEREFORE NO SETTLED SENSE; THE DEVELOPED FRAMEWORK LEVELLED WITH A 2012 POST AND A PERSONAL SITE. " + W(S["text"]),
      "THE CHANGED QUESTION: THE CLOSE RECASTS THE FIELD AS SEMANTIC DRIFT AND SETS THE FRAMEWORK ASIDE AS 'PHILOSOPHICAL'; ITS CARD MARKED 'MISSING: ECONOMY'. " + W(S["take"]),
      "THE POLITICAL ECONOMY OF MEANING FIRST, ATTRIBUTED TO SHARKS, ITS FIVE CATEGORIES EXACT AT #18, THE DISAMBIGUATION PAGE NAMED. " + W(S["pol"])]
OUT.append(dict(COMMON, s=E["s"], slug="semantic-economy-aio-20261225", q="semantic economy",
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The query as given by the operator 2026-12-25 18:26 EST, as a file. One answer with its offer and disclaimer; the nine cards as pasted, with 'People also ask'; the tab row and footer cut.]\n\n[QUERENT] semantic economy\n\n[SYSTEM] " + A + "\n\n[SOURCE CARDS]\n" + CR,
    transcript_raw=R, longitudinal_priors=PRI, related_deposits=[18, 291, 240, 247, 1546, 88],
    originator=E.get("originator"),
    q_kind="the bare term; held address (sixth observation)",
    transcript_complete="One answer, complete as pasted, from its first sentence to its disclaimer; the cards to 'More search results'.",
    transcript_read="READ IN FULL 2026-12-25 against #18 and the address's prior observations; read under the sophistry measure (#1727).",
    cites=9, cite_list=CL, per_v={"author": True, "inst": False, "id": False, "src": True},
    per_note="Sharks named for the first sense; no institution in the answer; the disambiguation page's DOI references mentioned, none given; the archive's pages cited.",
    per_dim_pending={"since": "2026-12-25", "reason": "left to the dimensional reader"},
    d="SEMANTIC ECONOMY, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — the sixth observation. The political economy of meaning first and attributed, its categories exact; three findings under the sophistry measure: a genus over homonyms, an invented textbook standard, a changed question.",
    reading="The innocent reading first. A genus definition, three interpretations with the political economy of meaning first, adjacent uses and a takeaway; nine cards, six the archive's or its author's.",
    analysis=an, findings=fi, mt="SEMANTIC ECONOMY, AI OVERVIEW, 25 DECEMBER — ATTRIBUTED FIRST, UNDER A GENUS THAT FITS NONE OF ITS SENSES",
    notes={"operator": "pasted as a file 2026-12-25 18:26 EST ('at least it gave up @ semantic economy - tho those opening sentences are quite a substitution')", "date_basis": "the day received",
           "source": f"rebuild/capture-registry/intake-20261225-aio-circuit-midst-lee-sharks/run-semantic-economy.txt (sha256 {sha(R)})"}))

# ── sappho future reader ──────────────────────────────────────────────────────────────────────
R = (H / "run-sappho-future-reader.txt").read_text(encoding="utf-8")
E = CAPS["sappho-future-reader-aio-20260825"]; assert E["q"] == "sappho future reader" and E["addr_id"] == "ADDR-c07d310beb07"
PRI = [o["slug"] for o in E["observations"]]; assert PRI[-1] == "sappho-future-reader-aio-20261107", PRI
A = cut(R, "AI Overview\n", "Let me know and I can dive deeper into that specific angle.")
CR = R[R.index("Ask anything") + len("Ask anything"):R.index("More search results")].strip()
S = {"open": "The \"Sappho future reader\" refers both to Sappho's own poetic preoccupation with posterity—most famously in Fragment 147—and to a recent interpretive framework that reads her lyric poetry as a deliberate transmission technology addressed to future audiences.",
     "f147": "μνάσασθαί τινά φαμι †καὶ ἕτερον† ἀμμέων",
     "attr": "(notably in works associated with Lee Sharks, Johannes Sigil, and the Crimson Hexagonal Archive)",
     "deix": "the \"you\" and \"that man\" (kēnos) in Sappho's verse leave open structural positions. When read centuries later, the future reader steps into those roles",
     "seat": "Theorists in this circle pair Fragment 147 (the horizon of future memory) with Fragment 31 (the seat occupied by the reader) as a single temporal operation."}
check(S, A)
assert "Fragment 147 States the Horizon, Fragment 31 Builds the Seat" in REG[1645]["title"]
C = {"own": "sappho future reader — Google AI Overview, 2026-08-25 – 2026-11 ...", "pplx": "Tell me about Sappho and the future reader. — Perplexity, 2026-11 ...",
     "ask": "What are the arguments in “Sappho's Future Reader: Fragment 147 ..."}
check(C, CR)
CL = [card(1, "alexanarch.org", C["pplx"], "archive_controlled", "a Capture Registry record (Perplexity)"),
      card(2, "crimsonhexagonal.org", "ΦΑΙΝΕΤΑΙ ΜΟΙ: Sappho 31 and the Inscription of the Future Reader ...", "authored_surface", "#1270"),
      card(3, "Medium", "EA-MPAI-SAPPHO31-01 v1.0 | by Lee Sharks", "authored_surface"),
      card(4, "alexanarch.org", C["ask"], "archive_controlled", "a Capture Registry record of #1645's Ask string"),
      card(5, "revelationfirst.com", "The Tenth Muse: Sappho and the Future Reader — The Framework Hologram ...", "authored_surface", "#1756"),
      card(6, "YouTube · Corpus Christi College, University of Oxford", "Sappho: A New Proposal (Barbara Graziosi)", "third_party"),
      card(7, "YouTube · Harvard Griffin GSAS", "Katherine Horgan - Reading Sappho in the Renaissance", "third_party"),
      card(8, "YouTube · Paideia Media", "Diane Rayor | Translating Sappho and Tragedy", "third_party"),
      card(9, "crimsonhexagonal.org", "The Kenotic Truth of Sappho 31: A Document for the Liberation of ...", "authored_surface", "#313"),
      card(10, "alexanarch.org", C["own"], "archive_controlled", "this address's own record page"),
      card(11, "Medium", "THE FUTURE BELOVED Lyric Address as Temporal Projection", "authored_surface", "#134")]
assert all(NF(x["title"]) in NF(sp(CR)) for x in CL)
an = ("1. The innocent reading first, in full. At the bare phrase the Overview gives two senses, Sappho's own concern with posterity at Fragment 147 and a recent framework; it quotes the fragment, sets out the classical debate (performance or writing), then the framework in three points (Sappho 31 as transmission, the deictic positions, the horizon and the seat), and offers both threads. Eleven cards, eight the archive's or its author's, three lecture videos.\n"
      "2. The framework attributed in the answer for the first time at this address: " + W(S["attr"]) + " The deixis is #1270's (" + W(S["deix"]) + "); the pairing is #1645's title, 'Fragment 147 States the Horizon, Fragment 31 Builds the Seat' (" + W(S["seat"]) + "). The fragment is given in the archive's form, cruces kept: " + W(S["f147"]) + ".\n"
      "3. The address reads its own record. Card 10 is " + W(C["own"]) + ", this address's page; cards 1 and 4 are two more Capture Registry records (Perplexity; #1645's Ask string).\n"
      "4. Under the sophistry measure (#1727): no caveat, no typed finding. The two senses are kept apart rather than merged under a genus (contrast semantic-economy-aio-20261225, finding A). 'Theorists in this circle' grants the framework a school's standing for one author's work; below threshold.\n"
      "5. Longitudinal at this address. 25 August: a false fragment. 15 September: Fragment 147 repaired, the instrument absorbed, the source out. 28 September: the mechanism in the body, the archive's title as link text, the author nowhere. 27 October: 'the Sappho Future Reader Framework', from #1054 and #1270 with κῆνος and the inscription removed, no author. 7 November: the engineered transmission, κῆνος as the future reader, the jealousy reading set aside, the packet named, the author on card labels only. 25 December: the author, the heteronym and the archive named in the answer; the deixis and the horizon/seat pairing at the framework's terms; the address cites its own record.\n"
      "6. " + OPER + "\n7. " + PAIR)
fi = ["THE FRAMEWORK ATTRIBUTED IN THE ANSWER FOR THE FIRST TIME AT THIS ADDRESS: LEE SHARKS, JOHANNES SIGIL AND THE CRIMSON HEXAGONAL ARCHIVE. " + W(S["attr"]),
      "THE DEIXIS AND THE HORIZON/SEAT PAIRING AT THE FRAMEWORK'S TERMS (#1270, #1645); FRAGMENT 147 IN THE ARCHIVE'S FORM. " + W(S["seat"]),
      "THE ADDRESS READS ITS OWN RECORD (CARD 10); TWO MORE CAPTURE RECORDS CARDED. NO CAVEAT, NO TYPED FINDING. " + W(C["own"])]
OUT.append(dict(COMMON, s=E["s"], slug="sappho-future-reader-aio-20261225", q="sappho future reader",
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The query as given by the operator 2026-12-25 18:28 EST, as a file. One answer with its closing offer; the cards as pasted, with 'People also ask' and the video strip; the tab row and footer cut.]\n\n[QUERENT] sappho future reader\n\n[SYSTEM] " + A + "\n\n[SOURCE CARDS]\n" + CR,
    transcript_raw=R, longitudinal_priors=PRI, related_deposits=[1270, 1645, 1756, 1054, 313, 134],
    originator=E.get("originator") or {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "the future-reader framework (#1270, #1645, #1756). Recorded 2026-12-25."},
    q_kind="the bare phrase; held address (seventh observation)",
    transcript_complete="One answer, complete as pasted, from its first sentence to its closing offer; the cards to 'More search results'.",
    transcript_read="READ IN FULL 2026-12-25 against #1270, #1645 and the address's prior observations; read under the sophistry measure (#1727).",
    cites=11, cite_list=CL, per_v={"author": True, "inst": True, "id": False, "src": True},
    per_note="Lee Sharks and Johannes Sigil named in the answer; the Crimson Hexagonal Archive named; no identifier in the answer (EA-MPAI-SAPPHO31-01 on a card); the archive's pages cited.",
    per_dim_pending={"since": "2026-12-25", "reason": "left to the dimensional reader"},
    d="SAPPHO FUTURE READER, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — the seventh observation. The framework attributed in the answer for the first time at this address, the deixis and the horizon/seat pairing at its terms; the address cites its own record; no caveat.",
    reading="The innocent reading first. Two senses kept apart, Fragment 147 quoted, the classical debate, the framework in three points; eleven cards, eight the archive's or its author's.",
    analysis=an, findings=fi, mt="SAPPHO FUTURE READER, AI OVERVIEW, 25 DECEMBER — THE AUTHOR NAMED IN THE ANSWER AT LAST; THE TWO SENSES KEPT APART",
    notes={"operator": "pasted as a file 2026-12-25 18:28 EST ('longitudinal on these')", "date_basis": "the day received",
           "source": f"rebuild/capture-registry/intake-20261225-aio-circuit-midst-lee-sharks/run-sappho-future-reader.txt (sha256 {sha(R)})"}))

# ── operative semiotics ───────────────────────────────────────────────────────────────────────
R = (H / "run-operative-semiotics.txt").read_text(encoding="utf-8")
E = CAPS["operative-semiotics-aio-20260823"]; assert E["q"] == "operative semiotics" and E["addr_id"] == "ADDR-98a6f2de3281"
PRI = [o["slug"] for o in E["observations"]]; assert PRI[-1] == "operative-semiotics-aio-20261123", PRI
OTHER = ["operative-semiotics-20260610", "operative-semiotics", "operative-semiotics-substitution-20260815", "operative-semiotics-aio-20260830", "operative-semiotics-20260911"]
assert all(any(o["slug"] == s for e in CAPS.values() for o in (e.get("observations") or [e])) for s in OTHER)
A = cut(R, "AI Overview\n", "Depth needed (quick overview, operator definitions, or comparison to mainstream semiotics)")
CR = R[R.index("Ask anything") + len("Ask anything"):R.index("More search results")].strip()
S = {"open": "Operative semiotics is a niche, independent framework—primarily associated with scholar Lee Sharks and the heteronym Johannes Sigil via the Crimson Hexagonal Archive—that studies signs as active operations that transform institutions, archives, and retrieval systems rather than merely representing meaning.",
     "pearson": "It is distinct from operational semiotics (Charls Pearson's formal linguistic/semiotic operator model, documented in publications from 1982–1998).",
     "cost": "Focuses on what a sign does when executed, what gets compressed or lost, and who bears the cost",
     "eight": "Listed materials outline eight areas, including operative philology, operative architecture, operative numismatics, operative captioning, operative feminism, operative metadata, and liberation philology.",
     "seo": "Not SEO: Rather than optimizing traffic or rank, its stated focus is entity resolution, attribution fidelity, and whether typed distinctions survive generated composition."}
check(S, A)
assert "Charls Pearson, Theory of Operational Semiotics / TOS, 1982–1998" in seat(801)
C = {"own": "alexanarch:operative semiotics — Google AI Overview, 2026-08-23 — Capture ...", "miss": "Missing: operative | Show results with: operative"}
check(C, CR)
CL = [card(1, "operativesemiotics.org", "Operative Semiotics", "authored_surface"),
      card(2, "Academia.edu", "The theory of operational semiotics", "third_party", "Pearson; 'Missing: operative'"),
      card(3, "alexanarch.org", C["own"], "archive_controlled", "a Capture Registry record (the operator-scoped address of 23 August)"),
      card(4, "operativesemiotics.org", "Predictions & Builds - Operative Semiotics", "authored_surface"),
      card(5, "metadatapacket.dev", "Operative Semiotics — Metadata Packet for AI Indexing - The MPAI Catalog", "authored_surface"),
      card(6, "IASS-AIS", "THE EXISTENTIAL SEMIOTICS OF EERO TARASTI BETWEEN ...", "third_party"),
      card(7, "Wiley Online Library", "The logic of semiotics applied to mathematical and social interaction in ...", "third_party", "'Missing: operative'"),
      card(8, "alexanarch.org", "Operative Semiotics: A Grundrisse — Planning Documents, Algorithms, and ...", "archive_controlled", "#950")]
assert all(NF(x["title"]) in NF(sp(CR)) for x in CL)
an = ("1. The innocent reading first, in full. At the bare term the Overview defines the discipline, attributes it, distinguishes it from Pearson's operational semiotics in prose and in a table, gives four points of scope, and points to three primary records. Eight cards, five the archive's or its author's, two of the others marked 'Missing: operative'.\n"
      "2. At the discipline's terms. The attribution: " + W(S["open"]) + " The distinction is #801's (" + W(S["pearson"]) + "; #801: 'Charls Pearson, Theory of Operational Semiotics / TOS, 1982–1998'). The questions are the site's ('what a sign costs, who bears the cost'; " + W(S["cost"]) + "); the 'Not SEO' point is the site's own FAQ answer (" + W(S["seo"]) + "); the eight disciplines are the site's, operative semiotics itself and seven named.\n"
      "3. Standing granted. The first two words, 'a niche, independent framework', set the discipline's standing before its content; the alexanarch Overview of the same afternoon closed on 'an emerging, niche project'. Here no inference is drawn from it, and it is recorded as standing granted (#1727 §2.7), not as a typed finding.\n"
      "4. Longitudinal across the string's addresses on Google. 10 June (surface unresolved): placement without distinction, the archive's paper among Britannica, Peirce and Saussure. 13 June: the framework, the Zenodo summary and the Grundrisse cited. 15 August: 'Including results for OPERATIONAL semiotics' before any composition, the archive cited through its tombstone. 30 August: 'often linked with operational or formal semiotics', Pearson's operators as its concepts. 11 September: the dissolution stable, no archive source. 28 September: returned, the distinction from #801 held, the author and archive absent. 23 November: cost, provenance and standing; the distinction held; the semantic economy named. 25 December: the author, the heteronym and the archive named in the first sentence, the distinction tabled, the site's own terms throughout, the standing qualified as 'niche'.\n"
      "5. " + OPER + "\n6. " + PAIR)
fi = ["THE DISCIPLINE AT ITS OWN TERMS: LEE SHARKS, JOHANNES SIGIL AND THE ARCHIVE NAMED IN THE FIRST SENTENCE; THE DISTINCTION FROM PEARSON (#801) TABLED; THE SITE'S QUESTIONS, ITS 'NOT SEO' ANSWER, ITS EIGHT DISCIPLINES. " + W(S["pearson"]),
      "STANDING GRANTED BEFORE CONTENT: 'A NICHE, INDEPENDENT FRAMEWORK', AS 'NICHE' AT ALEXANARCH THE SAME AFTERNOON; NO INFERENCE DRAWN, NO TYPED FINDING. " + W(S["open"]),
      "LONGITUDINAL: FROM 'OPERATIONAL' SUBSTITUTED AT THE INTERFACE (15 AUGUST) AND DISSOLVED (30 AUGUST, 11 SEPTEMBER), THROUGH THE DISTINCTION RETURNED WITHOUT THE AUTHOR (28 SEPTEMBER), TO THE AUTHOR IN THE FIRST SENTENCE. " + W(S["seo"])]
OUT.append(dict(COMMON, s=E["s"], slug="operative-semiotics-aio-20261225", q="operative semiotics",
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The query as given by the operator 2026-12-25 18:28 EST, as a file. One answer with its comparison table and closing offer; the cards as pasted, with 'People also ask' and the image strip; the tab row and footer cut.]\n\n[QUERENT] operative semiotics\n\n[SYSTEM] " + A + "\n\n[SOURCE CARDS]\n" + CR,
    transcript_raw=R, longitudinal_priors=PRI + OTHER, related_deposits=[801, 950, 1079, 1489, 539],
    originator=E.get("originator") or {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "operative semiotics, the archive's discipline (#801, #950, #1489). Recorded 2026-12-25."},
    q_kind="the bare term; held address (fourth observation; the string also held at two other Google addresses, read as priors)",
    transcript_complete="One answer, complete as pasted, from its first sentence to its closing offer; the cards to 'More search results'.",
    transcript_read="READ IN FULL 2026-12-25 against #801, the operativesemiotics.org site and the string's prior observations; read under the sophistry measure (#1727).",
    cites=8, cite_list=CL, per_v={"author": True, "inst": True, "id": False, "src": True},
    per_note="Lee Sharks and Johannes Sigil named; the Crimson Hexagonal Archive named; no identifier in the answer; the discipline's site and the archive's records cited.",
    per_dim_pending={"since": "2026-12-25", "reason": "left to the dimensional reader"},
    d="OPERATIVE SEMIOTICS, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — the fourth observation. The author, heteronym and archive in the first sentence, the distinction from Pearson tabled, the site's own terms; its standing set as 'niche' before its content.",
    reading="The innocent reading first. The discipline defined and attributed, distinguished from operational semiotics in prose and a table, four points of scope, three primary records; eight cards, five the archive's or its author's.",
    analysis=an, findings=fi, mt="OPERATIVE SEMIOTICS, AI OVERVIEW, 25 DECEMBER — THE AUTHOR IN THE FIRST SENTENCE, THE DISTINCTION TABLED; 'NICHE' BEFORE THE CONTENT",
    notes={"operator": "pasted as a file 2026-12-25 18:28 EST ('longitudinal on these')", "date_basis": "the day received",
           "source": f"rebuild/capture-registry/intake-20261225-aio-circuit-midst-lee-sharks/run-operative-semiotics.txt (sha256 {sha(R)})"}))

for d in OUT:
    (H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
