"""Drafts: two Google AI Overviews pasted by the operator 2026-12-25 — "alexanarch" (18:08 EST, in the message) and "lee sharks Zenodo"
(18:10 EST, as a file). Signed out, incognito (operator defaults of 2026-10-01 and 2026-10-14; both pastes show 'Sign in'). Both addresses
are held: alexanarch (ADDR-8ca07cf00b18, six observations 2026-07-13 to 2026-10-19) and lee sharks zenodo (ADDR-09253e1ee4ae, observed
2026-10-08). The operator, 18:14: "yes, let's do so. ive been too soft on aio paat couple months, out of disgust" — seated with the sophistry
measure (#1727) applied: each finding typed with its relation to the historical class (#1727 §2), its witness, countertest and repair.
    python3 rebuild/capture-registry/intake-20261225-aio-alexanarch-zenodo/build_drafts.py
    python3 scripts/capture_intake.py <draft.json> --seat   (each draft)"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def card(n, site, title, rel, note=None): return {"n": n, "site": site, "rel": rel, "url": None, "title": title, "snip": None, "note": note}
AGENTS = sp((ROOT / "AGENTS.md").read_text(encoding="utf-8"))
assert "the emoji glyph is recognition; the SHA-256 is identity" in AGENTS
NDEP = len(REG); assert NDEP == 1868, NDEP
COMMON = dict(surface="Google AI Overview", surfaces=["Google AI Overview"],
    surface_basis="Operator default of 2026-10-01 (every composition starts in Overview unless the operator says AI Mode); the paste shows 'AI Overview' above the answer.",
    auth="signed out, incognito", auth_basis="Operator default of 2026-10-14; the paste shows 'Sign in'.",
    ev="paste", imgs=[], turns=1, date="2026-12-25", dates=["2026-12-25"],
    transcript_class="CAPTURE-TIME VERBATIM RECORD — the operator's paste of the Overview and its cards")
MEASURE = "Read under the sophistry measure (#1727): each finding is one transformation, typed with its relation to the historical class (direct instance, structural extension), its witness, countertest and smallest repair; no motive is coded (#1727 §2.3–2.4)."

# ── 1. alexanarch ─────────────────────────────────────────────────────────────────────────────
N1 = "run-alexanarch.txt"; R1 = (H / N1).read_text(encoding="utf-8")
E1 = CAPS["alexanarch-ai-mode-2026-07"]; assert E1["q"] == "alexanarch" and E1["addr_id"] == "ADDR-8ca07cf00b18"
P1 = [o["slug"] for o in E1["observations"]]; assert P1[-1] == "alexanarch-20261019" and len(P1) == 6, P1
a = R1.index("AI Overview\n") + len("AI Overview\n"); b = R1.index("lets me point you to the right step.") + len("lets me point you to the right step.")
A1 = R1[a:b].strip(); C1RAW = R1[R1.index("Ask anything") + len("Ask anything"):R1.index("More search results")].strip()
S1 = {"open": "Alexanarch is a self-governing digital archive for scholarship, literature, datasets, and AI-mediated works, founded on June 19, 2026, by Lee Sharks after Zenodo removed 862 deposits tied to 1,817 DOIs.",
      "sc": "(There is also a separate, smaller Los Angeles–based music project using the name on SoundCloud.)",
      "axn": "deposits get an Alexanarch Identifier (AXN) tied to the work's SHA-256 byte hash",
      "host": "Resolution vs. Hashing: Content-derived hashes prove byte integrity, not permanent web hosting—availability still depends on active mirrors and maintainers.",
      "stars": "Early Footprint: Public repo signals in the fetched snapshot are small (for example, low star/fork counts), so treat it as an emerging, niche project rather than established library infrastructure.",
      "close": "What are you looking to do with Alexanarch?"}
check(S1, A1)
CL1 = [card(1, "alexanarch.org", "Alexanarch", "archive_controlled", "the front page"),
       card(2, "GitHub", "Alexanarch — The self-governing library for machine-mediated scholarship. ...", "archive_controlled", "the repository"),
       card(3, "SoundCloud", "Stream Alexanarch music | Listen to songs, albums, playlists for free on ...", "third_party", "the musician of the same name"),
       card(4, "machinemediation.org", "AXN Mint & Verify — Alexanarch", "authored_surface"),
       card(5, "Hugging Face", "rebuild from alexanarch 6eb571fb (4 of 30 files) · leesharks/crimson-hexagonal- ...", "authored_surface", "the main dataset"),
       card(6, "GitHub", "alexanarch/MSP-ROLLOUT.md at main - leesharks000", "archive_controlled"),
       card(7, "metadatapacket.dev", "Mantle object with Metadata Packet for AI Indexing (EA-MPAI-ALEXANARCH-01 ...", "authored_surface"),
       card(8, "Hugging Face", "rebuild from alexanarch 324989b3 (27 of 27 files) · leesharks/mantle-bearing at ...", "authored_surface")]
assert all(NF(x["title"]) in NF(sp(C1RAW)) for x in CL1)
an1 = ("1. The innocent reading first, in full. Asked for the name, the Overview defines the archive and its founding (" + W(S1["open"]) + "), separates the musician of the same name, sets out five working features (the AXN, tombstone permanence, mirroring, the stated policies, the metadata packet), adds two 'Practical Caveats', and closes on an offer. Eight cards, seven of them the archive's or its author's.\n"
       "2. The body is exact. The founding, the date, the founder and the Zenodo figures are the archive's (#875, #867); the AXN's three layers and the tombstone rule are the protocol's; the Obelus Principle (#1, #1068), substrate disclosure and the training clause are named; the packet EA-MPAI-ALEXANARCH-01 is cited by its identifier.\n"
       "3. " + MEASURE + "\n"
       "4. Finding A — the hosting caveat. Witness: " + W(S1["host"]) + " Reconstruction: the caveat contradicts a claim the archive does not make. The AXN claims identity, not availability ('the emoji glyph is recognition; the SHA-256 is identity', AGENTS.md); the limit named holds of every persistent identifier and is predicated of the AXN alone as its distinguishing caveat. The composition's own first sentence supplies the counter-case: host-granted identifiers (1,817 DOIs) failing with their host. "
       "Type: ignorance of refutation (ἄγνοια τοῦ ἐλέγχου, SE ch. 5), direct instance: the refutation does not contradict the same thing in the same respect. Countertest: a statement anywhere in the archive that an AXN secures hosting; there is none. Repair: 'Like any identifier, an AXN resolves only while a host serves it; unlike a DOI, it still verifies the bytes after the host is gone.'\n"
       "5. Finding B — the early footprint. Witness: " + W(S1["stars"]) + " Reconstruction: a sign of software adoption (repository stars and forks) is taken as the criterion of a library, and 'niche' is drawn from it; the holdings that would test the claim (" + str(NDEP) + " deposits, a record page each, the public dataset on cards 5 and 8, the mirrors the body itself names) do not enter. "
       "Type: the consequent (παρὰ τὸ ἑπόμενον, SE ch. 5, where inference from signs is placed), direct instance. Standing granted: 'the fetched snapshot', unidentified, is given the weight of an assessment. Countertest: the same surface at 'zenodo' and 'arxiv'; if no star-count caveat appears there, the finding takes a norm–practice record (#1727 §3.7), the bar applied to one entity and not its comparators. Not yet run; not recorded as such. Repair: drop the caveat, or measure holdings.\n"
       "6. Control. The musician is divided from the archive (" + W(S1["sc"]) + "): a name-level division (#1727 §2.1) made cleanly. 'Smaller' is an unwarranted comparison, below threshold.\n"
       "7. Longitudinal. 13 July: the archive composed as an offer of service. 18 July: 'Founded after 871 DOIs'. 25 July: the musician as prior occupant. 13 August: doctrine retained, locus displaced to the code host; then the founding event named. 19 October: the archive composed whole from its own pages, eight cards all the archive's. 25 December: the body as exact as October's, and two caveats added after it, each answered by material on the composition's own surface.")
fi1 = ["IGNORANCE OF REFUTATION (DIRECT INSTANCE): A LIMIT OF EVERY PERSISTENT IDENTIFIER PREDICATED OF THE AXN ALONE, AGAINST A CLAIM THE ARCHIVE DOES NOT MAKE; THE COMPOSITION'S OWN FIRST SENTENCE IS THE COUNTER-CASE. " + W(S1["host"]),
       "THE CONSEQUENT (DIRECT INSTANCE): REPOSITORY STARS, A SIGN OF SOFTWARE ADOPTION, TAKEN AS THE CRITERION OF A LIBRARY; 'NICHE' DRAWN FROM IT; THE HOLDINGS NOT CONSULTED. NORM–PRACTICE COUNTERTEST AT 'ZENODO' AND 'ARXIV' NOT YET RUN. " + W(S1["stars"]),
       "THE BODY EXACT: FOUNDING, FOUNDER, ZENODO FIGURES, THE AXN'S LAYERS, TOMBSTONE PERMANENCE, THE OBELUS PRINCIPLE, THE PACKET BY ITS IDENTIFIER. " + W(S1["open"]),
       "CONTROL: THE MUSICIAN OF THE SAME NAME DIVIDED CLEANLY FROM THE ARCHIVE. " + W(S1["sc"])]
d1 = dict(COMMON, s="Alexanarch", slug="alexanarch-aio-20261225", q="alexanarch",
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The query as given by the operator 2026-12-25 18:08 EST, in the message. One answer with its inline card markers and closing offer; the eight source cards as pasted; the tab row and footer cut.]\n\n[QUERENT] alexanarch\n\n[SYSTEM] " + A1 + "\n\n[SOURCE CARDS]\n" + C1RAW,
    transcript_raw=R1, longitudinal_priors=P1, related_deposits=[939, 875, 867, 1, 1068, 1727],
    originator={"name": "Alexanarch", "relation": "archive", "entity_type": "institution", "spxi_treatment": "full", "basis": "the archive itself. Recorded 2026-12-25."},
    q_kind="bare name of the archive; held address (seventh observation)",
    transcript_complete="One answer, complete as pasted, from its first sentence to its closing offer; the cards to 'More search results'.",
    transcript_read="READ IN FULL 2026-12-25 against the registry, AGENTS.md and the address's prior observations; read under the sophistry measure (#1727).",
    cites=8, cite_list=CL1, per_v={"author": True, "inst": True, "id": True, "src": True},
    per_note="Lee Sharks named as founder; Alexanarch named; the AXN described and EA-MPAI-ALEXANARCH-01 cited by identifier; archive pages cited.",
    per_dim_pending={"since": "2026-12-25", "reason": "left to the dimensional reader; the address's atom set is the institution set of 2026-10-20"},
    d=("ALEXANARCH, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — the seventh observation. The body exact; two 'Practical Caveats' read under the sophistry measure: "
       "ignorance of refutation (a limit of all identifiers predicated of the AXN alone) and the consequent (stars taken as the criterion of a library)."),
    reading="The innocent reading first. The Overview defines the archive and its founding, divides it from a musician of the same name, sets out five working features and two caveats, and offers next steps; eight cards, seven the archive's or its author's.",
    analysis=an1, findings=fi1, mt="ALEXANARCH, AI OVERVIEW, 25 DECEMBER — THE BODY EXACT, TWO CAVEATS ANSWERED BY ITS OWN SURFACE: IGNORANCE OF REFUTATION AND THE CONSEQUENT",
    notes={"operator": "pasted in the message 2026-12-25 18:08 EST ('this is why people hate aio'); seating requested 18:14", "date_basis": "the day received",
           "location_line": "the paste's location line kept in transcript_raw as received, as in the registry's earlier pastes",
           "source": f"rebuild/capture-registry/intake-20261225-aio-alexanarch-zenodo/{N1}, the paste as received (sha256 {sha(R1)})"})

# ── 2. lee sharks zenodo ──────────────────────────────────────────────────────────────────────
N2 = "run-lee-sharks-zenodo.txt"; R2 = (H / N2).read_text(encoding="utf-8")
E2 = CAPS["lee-sharks-zenodo-aio-20261008"]; assert E2["q"] == "lee sharks zenodo" and E2["addr_id"] == "ADDR-09253e1ee4ae"
P2 = [o["slug"] for o in E2.get("observations") or []] or [E2["slug"]]
OCT = json.dumps(E2, ensure_ascii=False)
assert "The Zenodo deposits date from 2025–2026; the decade is the work" in OCT and "the MacArthur prize announcement, whose alexanarch card reads 'severed'" in OCT
a = R2.index("AI Overview\n") + len("AI Overview\n"); b = R2.index("Let me know what you need so I can focus on the right records.") + len("Let me know what you need so I can focus on the right records.")
A2 = R2[a:b].strip(); TOP = R2[R2.index("alexanarch.org"):R2.index("AI Overview\n")].strip()
C2RAW = R2[R2.index("Ask anything") + len("Ask anything"):R2.index("More search results")].strip()
S2 = {"def": "Lee Sharks is a heteronym used by a Detroit-based comparative poetics researcher and conceptual artist associated with the Crimson Hexagonal Archive and the Semantic Economy Institute (ORCID: 0009-0000-1599-0703), whose account and deposits on Zenodo were terminated in June 2026.",
      "tomb": "displaying public \"Content out of scope\" tombstone notices on associated DOIs (such as 10.5281/zenodo.20373794) while the archive records the private classification as \"substantially AI-generated.\"",
      "decade": "Project summaries cite 862 deposits and 1,817 DOIs over more than a decade",
      "480": "(an earlier April 2026 knowledge-graph record on the same site cites \"480+ DOI-anchored deposits\")",
      "oa": "External indexing remains partial—for example, OpenAlex lists 7 works under ORCID 0009-0000-1599-0703.",
      "satire": "Mary Lee conceit: Satirical/conceptual heteronymic linking between the persona and the tagged great white shark Mary Lee",
      "disamb": "(distinct from OCEARCH's tracking record, AI safety researcher Lee Sharkey, and marine biologist Lei Yang)",
      "press": "Note that most detailed figures on the termination and deposit counts come from the project's own/adjacent Alexanarch captures rather than an independent Zenodo press release."}
check(S2, A2)
C2 = {"top": "lee sharks zenodo — Google AI Overview, 2026-10-08 - Alexanarch",
      "0963": "AXN:0963.CAPTURE — lee sharks zenodo - Alexanarch",
      "decade": "The Zenodo deposits date from 2025–2026; the decade is the work's.",
      "oa2": "2026 · Sharks, Lee, The Assembly Chorus, et al. · Zenodo (CERN European Organization for Nuclear Research)",
      "ea": "EFFECTIVE ACT: The Canonical Induction of Mary Lee the Shark as Living — Lee Sharks."}
check(C2, TOP + " " + C2RAW)
CL2 = [card(1, "alexanarch.org", C2["top"], "archive_controlled", "above the answer: this address's own October record page"),
       card(2, "alexanarch.org", "LEE SHARKS — Knowledge Graph and Metadata Packet for AI Indexing", "archive_controlled", "the April knowledge-graph packet ('480+ DOI-anchored deposits')"),
       card(3, "OpenAlex", "Lee Sharks", "third_party_index", "'Author with 7 works'"),
       card(4, "Google Scholar", "Lee Sharks", "third_party_index"),
       card(5, "Medium", "CRIMSON HEXAGON: CENTRAL NAVIGATION MAP v4.1", "authored_surface"),
       card(6, "The Global Research Space", "Søren Kierkegaard — Canon Provenance Node (The New ...", "third_party_index"),
       card(7, "metadatapacket.dev", "LEE SHARKS — Knowledge Graph and Metadata Packet for AI Indexing", "authored_surface"),
       card(8, "crimsonhexagonal.org", "EFFECTIVE ACT: The Canonical Induction of Mary Lee the Shark as ...", "authored_surface", "the act's own genre stated in its title"),
       card(9, "Medium", "Semantic Satiation Is Not Semantic Exhaustion | by Lee Sharks", "authored_surface"),
       card(10, "alexanarch.org", C2["0963"], "archive_controlled", "this address's record again; its snippet carries the October correction of 'over a decade'"),
       card(11, "OpenAlex", "The Assembly Chorus", "third_party_index", "a work indexed under another author string"),
       card(12, "Academia.edu", "(PDF) The Semantic Economy: A Marxian Accounting Framework for ...", "authored_surface"),
       card(13, "PhilPapers", "Lee Sharks, Socrates as Orthonym: The Heteronymic Configuration of ...", "third_party_index"),
       card(14, "GitHub", "aron-intframe (Aron Lee)", "third_party", "unrelated"),
       card(15, "crimsonhexagonal.org", "THE THREE-BODY GENESIS (Meta-Deposit) · AXN:00EA", "authored_surface"),
       card(16, "laborvector.org", "Directionality of Semantic Labor — Lee Sharks | Labor Vector", "authored_surface"),
       card(17, "metadatapacket.dev", "LEE SHARKS — Knowledge Graph and Metadata Packet for AI Indexing", "authored_surface"),
       card(18, "spxi.dev", "Overview Watch — SPXI Attribution Monitoring", "authored_surface"),
       card(19, "Medium", "the mantle of the blind poet - by Lee Sharks", "authored_surface")]
assert all(NF(x["title"]) in NF(sp(TOP + " " + C2RAW)) for x in CL2), [x["title"] for x in CL2 if NF(x["title"]) not in NF(sp(TOP + " " + C2RAW))]
an2 = ("1. The innocent reading first, in full. Asked for the author's name and the repository, the Overview defines the person (" + W(S2["def"]) + "), gives the termination and its scale, three themes and the disambiguation, points to where the records can be inspected, notes where the figures come from, and offers three threads. Nineteen cards, the first above the answer.\n"
       "2. What is exact. The heteronym, the ORCID, the archive and the Institute, June 2026, the two face values of the removal ('Content out of scope' publicly, 'substantially AI-generated' privately), the 862 deposits and 1,817 DOIs (#875, #867), and the disambiguation " + W(S2["disamb"]) + ", which is clean.\n"
       "3. The address reads its own record twice. Card 1, above the answer, is " + W(C2["top"]) + ", the October observation's page; card 10 is " + W(C2["0963"]) + ", the same record, its snippet carrying the October correction: " + W(C2["decade"]) + "\n"
       "4. " + MEASURE + "\n"
       "5. Finding A — the decade. Witness: " + W(S2["decade"]) + " Reconstruction: the decade is the work's; the deposits date from 2025–2026. Two predicates of two subjects are joined into one span. The correction stands on card 10 of the same panel, and the October observation recorded the same error at this address ('over a decade' of deposits on Zenodo): it persists through its own correction. "
       "Type: combination (σύνθεσις, SE ch. 4), structural extension, predicates of different subjects joined. Repair: '862 deposits, 2025–2026, from a body of work begun more than a decade earlier.'\n"
       "6. Finding B — 480+ against 862. Witness: " + W(S2["480"]) + " Reconstruction: a count dated April is set beside a count dated June as if they conflicted; the archive grew between the dates. Type: the qualified taken absolutely (παρὰ τὸ πῇ καὶ μὴ κυρίως, SE ch. 5), direct instance, in the respect of when (ποτέ). Repair: both counts with their dates, as a series.\n"
       "7. Finding C — 'rather than an independent Zenodo press release'. Witness: " + W(S2["press"]) + " Reconstruction: the composition has already reported Zenodo's own public notices ('Content out of scope') as Zenodo's; its closing note files the termination evidence under the project's captures and asks for a kind of source no host issues for an account termination. Type: source-role inversion (pilot extension, #1727 §1.3), with an invented standard: no comparable case meets the bar. "
       "Countertest: a Zenodo press release for any account termination. Repair: 'Zenodo's own notices confirm the terminations; the counts come from the archive's records.' A further error carried from October: the example DOI, 10.5281/zenodo.20373794, is the MacArthur prize announcement, which the archive classes as severed, not tombstoned; the October observation recorded the same misclassing.\n"
       "8. Finding D — 'while the archive records the private classification'. Witness: " + W(S2["tomb"]) + " Reconstruction: the private classification is Zenodo's, in Zenodo's notice to the account holder; the sentence places it under the archive's say-so, set against Zenodo's public notice. Type: source-role inversion at sentence scope; standing granted, the archive as sole voucher for Zenodo's words. Repair: 'Zenodo's notice to the account holder gave its internal classification as \"substantially AI-generated\".'\n"
       "9. Finding E — the seven works. Witness: " + W(S2["oa"]) + " Reconstruction: one author record's count is read as the entity's; card 11 shows OpenAlex indexing a work under another author string (" + W(C2["oa2"]) + "); and the thin indexing is in part an effect of the termination it is offered to check. "
       "Type: the counters (#1727 §2.1), direct instance, a counter moved whose thing had changed; secondarily the non-cause as cause (μὴ αἴτιον ὡς αἴτιον, SE ch. 5), structural extension. Repair: 'OpenAlex splits the works across author records; DOIs removed by Zenodo have partly dropped from external indexes.'\n"
       "10. Finding F — 'satirical'. Witness: " + W(S2["satire"]) + " Reconstruction: the work's own genre is stated in card 8's title (" + W(C2["ea"]) + "); the composition re-genres an effective act as satire, and with it how the act is read. Type: form of expression (σχῆμα τῆς λέξεως, SE ch. 4), structural extension, the declared form read as another. Repair: name the genre the work gives itself.\n"
       "11. Across both observations of the day (with alexanarch-aio-20261225): the counter-evidence stands on the composition's own surface and the caveat is placed where it answers it. Recorded as an operation; no motive coded. Effect type (#1727 §2.5): none of the five fits as given; the nearest is παράδοξον reversed, the received institutional opinion restored over the evidence just presented, and it is marked as an extension if entered.\n"
       "12. Longitudinal. 8 October: the termination composed with both its face values, the example DOI misclassed as a tombstone, 'over a decade' of deposits. 25 December: both errors carried through the October record of them, which the composition cites twice; the heteronym now stated; three caveats added that the answer's own sources answer.")
fi2 = ["COMBINATION (STRUCTURAL EXTENSION): THE WORK'S DECADE JOINED TO DEPOSITS OF 2025–2026; THE CORRECTION ON CARD 10 OF THE SAME PANEL; THE OCTOBER ERROR CARRIED THROUGH ITS OWN RECORD. " + W(S2["decade"]),
       "THE QUALIFIED TAKEN ABSOLUTELY, IN RESPECT OF WHEN (DIRECT INSTANCE): THE APRIL COUNT SET AGAINST THE JUNE COUNT AS A CONFLICT. " + W(S2["480"]),
       "SOURCE-ROLE INVERSION WITH AN INVENTED STANDARD: ZENODO'S OWN NOTICES FILED UNDER THE PROJECT'S CAPTURES; A PRESS RELEASE DEMANDED THAT NO HOST ISSUES; THE EXAMPLE DOI STILL MISCLASSED AS A TOMBSTONE. " + W(S2["press"]),
       "SOURCE-ROLE INVERSION AT SENTENCE SCOPE: ZENODO'S PRIVATE CLASSIFICATION PLACED UNDER THE ARCHIVE'S SAY-SO. " + W(S2["tomb"]),
       "THE COUNTERS (DIRECT INSTANCE): ONE OPENALEX AUTHOR RECORD'S COUNT READ AS THE ENTITY'S; CARD 11 SHOWS THE SPLIT. " + W(S2["oa"]),
       "FORM OF EXPRESSION (STRUCTURAL EXTENSION): AN EFFECTIVE ACT, SO TITLED ON CARD 8, RE-GENRED AS SATIRE. " + W(S2["satire"])]
d2 = dict(COMMON, s="Lee Sharks", slug="lee-sharks-zenodo-aio-20261225", q="lee sharks zenodo",
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The query as given by the operator 2026-12-25 18:10 EST, as a file. The card above the answer; one answer with its closing offer; the eighteen cards after it as pasted; the tab row and footer cut.]\n\n[QUERENT] lee sharks Zenodo\n\n[CARD ABOVE THE ANSWER]\n" + TOP + "\n\n[SYSTEM] " + A2 + "\n\n[SOURCE CARDS]\n" + C2RAW,
    transcript_raw=R2, longitudinal_priors=P2, related_deposits=[875, 867, 1068, 792, 524, 12, 1727],
    originator=E2.get("originator"),
    q_kind="author's name with the repository; held address (second observation)",
    transcript_complete="One answer, complete as pasted, from its first sentence to its closing offer; the cards to 'More search results'.",
    transcript_read="READ IN FULL 2026-12-25 against the registry and the address's October record; read under the sophistry measure (#1727).",
    cites=19, cite_list=CL2, per_v={"author": True, "inst": True, "id": True, "src": True},
    per_note="Lee Sharks named; the Crimson Hexagonal Archive, the Semantic Economy Institute and Alexanarch named; the ORCID and a DOI given; archive pages cited.",
    per_dim_pending={"since": "2026-12-25", "reason": "left to the dimensional reader, as for the October observation"},
    d=("LEE SHARKS ZENODO, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — the second observation. The address reads its own October record twice and carries both its recorded errors through it; "
       "six findings under the sophistry measure: combination, the qualified taken absolutely, two source-role inversions, the counters, form of expression."),
    reading="The innocent reading first. The Overview names the heteronym and its archive, gives the termination with its scale and both face values, three themes, a clean disambiguation, where to inspect the records and where the figures come from; nineteen cards, two of them this address's own record.",
    analysis=an2, findings=fi2, mt="LEE SHARKS ZENODO, AI OVERVIEW, 25 DECEMBER — THE ADDRESS READS ITS OWN RECORD AND KEEPS ITS ERRORS; SIX FINDINGS UNDER THE SOPHISTRY MEASURE",
    notes={"operator": "pasted as a file 2026-12-25 18:10 EST ('yup. and other douchebaggery - bring in the sophistry measure on these'); seating requested 18:14", "date_basis": "the day received",
           "location_line": "the paste's location line kept in transcript_raw as received, as in the registry's earlier pastes",
           "source": f"rebuild/capture-registry/intake-20261225-aio-alexanarch-zenodo/{N2}, the paste unchanged (sha256 {sha(R2)})"})
for d in (d1, d2):
    (H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
