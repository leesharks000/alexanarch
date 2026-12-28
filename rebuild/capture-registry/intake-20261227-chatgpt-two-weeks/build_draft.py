"""Draft: one answer pasted by the operator 2026-12-27 23:07 EST ("relatively strong. this one goes to the live registry ... from the /ask prompt").
  ChatGPT — the /ask page's two-week template, date filled on the day: "Read the last two weeks of work on alexanarch.org through 27 Dec 2026 as a living
  body of thought. Ground in reading, archival context and historical import." Signed out, incognito (operator defaults; the paste shows the unauthenticated
  interface). NEW address. Scored dimensionally at intake against the entity atom set.
    python3 rebuild/capture-registry/intake-20261227-chatgpt-two-weeks/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261227-chatgpt-two-weeks/two-weeks-living-body-27dec-chatgpt-20261227.json --seat"""
import json, pathlib, re, hashlib, unicodedata, html
NF = lambda x: unicodedata.normalize("NFC", x).replace("\u2019", "'").replace("\u2018", "'")
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def seats(n, ws):
    for w in ws: assert NF(w) in NF(seat(n)), (n, w)
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def chip(site, n, note): return {"n": n, "site": site, "rel": "archive_controlled", "url": None, "title": site, "snip": None, "note": note}
OP = "pasted 2026-12-27 23:07 EST: 'relatively strong. this one goes to the live registry. it again reads its own caution from a capture as the archive's... if this is a claim to be a participant in and contributor to the archive - fine. in many ways it is. but it should then own that. from the /ask prompt.'"
WIN = sorted(n for n, d in REG.items() if "2026-12-14" <= (d.get("date") or "") <= "2026-12-27")
assert WIN[0] == 1850 and WIN[-1] == 1874
LATEST = f"the window 14–27 December holds #{WIN[0]}–#{WIN[-1]}, {len(WIN)} deposits; #1874 was minted 2026-12-27 22:05 UTC (17:05 EST), six hours before the paste"
N = "run-two-weeks-27dec-chatgpt.txt"
R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); A = R[a:R.index("Log in to connect your other apps")].strip()
Q = "Read the last two weeks of work on alexanarch.org through 27 Dec 2026 as a living body of thought. Ground in reading, archival context and historical import."
ask = html.unescape((ROOT / "ask/index.html").read_text(encoding="utf-8"))
assert "Read the last two weeks of work on alexanarch.org through {date} as a living body of thought. Ground in reading, archival context and historical import." in ask
assert not any(e.get("q") == Q and e.get("surface") == "ChatGPT" for e in CAPS.values()), Q
NAMED = sorted({int(x) for x in re.findall(r"#(\d{4})\b", A)})
IN = [n for n in NAMED if n in WIN]; BEFORE = [n for n in NAMED if n not in WIN]; UNNAMED = [n for n in WIN if n not in NAMED]
S = {"name": "Alexanarch, 14–27 December 2026: The archive turns its own theory of history into a practice of historical reconstruction",
     "thesis": "It is becoming an experimental institution for the reconstruction of intellectual history",
     "dec13": "The archive's own December 13 capture recognized this problem explicitly.",
     "dec13b": "It identified the danger of mistaking the power of reconstruction for proof, and noted that the evidentiary bar had been applied more insistently to Alexanarch's own claims than to the received account.",
     "central": "I regard that observation as central.",
     "noex": "Neither gets an exemption.",
     "chip": "Capture Registry (EA-WG-CAPTURES-01)",
     "ledger": "it attempts to put the received chronology's supporting evidence into an inspectable inventory.",
     "burden": "Establishing that an argument for priority is insufficient does not establish Revelation's priority. The latter requires positive demonstration.",
     "offered": "The archive explicitly describes the arrangement as offered, not established.",
     "count": "It divides the Greek text into 504 parts, 61 speakers, 36 stage directions and 10 scenes.",
     "arrow": "a direction between two texts is identifiable only when no admissible alternative history can produce the same evidence in the opposite direction.",
     "1john": "a confession originally functioning as a test of whether a spirit's utterance conforms to Jesus Christ come in the flesh was subsequently made into a test of assent to a historical proposition.",
     "noone": "It explicitly states that no one, including the instrument itself, stands outside the possibility of hypocrisy.",
     "prereg": "The archive explicitly says there are no results yet.",
     "omega": "c represents the source's propensity to attract subsequent inquiry, measured under equal exposure.",
     "trap": "It also identifies what it calls a second trap: even if work is deposited, attribution may still depend on institutional standing.",
     "model": "These are model outputs, not measurements of actual universal institutional probabilities.",
     "next": "The Annus Mirabilis Test is effectively asking whether the next Einstein could be recognized by a system that has already learned to recognize Einstein.",
     "founding": "Alexanarch was established on 19 June 2026, following Zenodo's termination of access to 862 deposits carrying 1,817 DOIs, according to its founding account.",
     "purpose": "The founding problem was institutional custody: a depositor could have an established scholarly record and still lose access to the material through the action of a single custodian.",
     "axn": "AXN identifiers derived from the content.",
     "rf": "Revelation First: reconstructing a possible literary genealogy of early Christian literature.",
     "third": "A specific Roman institution deliberately took custody of the originating New Testament corpus and its authorial authority in the manner proposed by Alexanarch.",
     "silent": "The third proposition should not be silently treated as established by the first two.",
     "q5": "Can the archive maintain the same evidentiary standards when examining its own preferred conclusions as when examining conventional scholarship?",
     "q2": "Can the chronological reconstruction survive the strongest external witnesses, including those that appear to support Pauline priority?",
     "grade": "A major, potentially revisionary hypothesis whose historical demonstration remains unfinished.",
     "affin": "These are intellectual affinities, not claims of direct descent or equivalence.",
     "qual": "I have not independently verified every underlying manuscript, ancient witness, external scholarly citation, or experimental result.",
     "close": "It is developing a new object of intellectual history—the institutional production of what can be known, remembered, recognized, and inherited.",
     "img": "Codex Sinaiticus Goes Online"}
check(S, A)
assert "Sharks" not in A
NCH = len(re.findall(r"\bChristian\b", A)) + A.count("Christianity"); assert NCH == 8, NCH
assert A.count("\nAlexanarch\n") == 4 and A.count("\n+1\n") == 2 and A.count("Capture Registry (EA-WG-CAPTURES-01)\n+1") == 1
# the 13 December capture it cites, and what it holds
C13 = CAPS["two-weeks-living-body-chatgpt-20261213"]
assert "Its greatest danger is to mistake the power of its own reconstructions for proof." in C13["transcript"]
assert any(f.startswith("THE BAR ON ONE SIDE.") for f in C13["findings"])
assert "Per the standing word of 2026-09-18 (check who else is held to an evidentiary bar), what is measured is position." in C13["analysis"]
assert "None of these is put to the received account" in C13["analysis"]
PRIOR = ["corpus-say-about-truth-chatgpt-20261225", "krr-radical-arguments-chatgpt-20261225", "corpus-carry-legacy-whitman-aio-20261226", "radical-philological-ask-chatgpt-20261214"]
for p in PRIOR: assert p in CAPS, p
# the seats
seats(1868, ["504 parts, 61 speakers, 36 stage directions, 10 scenes."])
seats(1848, ["the arrangement is offered, not established."])
seats(1834, ["A direction is identified only if no admissible history realizes the same evidence the other way."])
seats(1872, ["A confession that tested whether a spirit's word conforms to Jesus Christ come in the flesh was made a test of assent to a historical claim.", "And no one stands outside the operation."])
seats(1836, ["do not establish it by themselves"])
seats(1827, ["held claims marked in the notes"])
for n in (1826, 1827, 1836): assert "deliberate" not in seat(n).lower(), n
home = sp(re.sub(r"<[^>]+>", " ", (ROOT / "index.html").read_text(encoding="utf-8"))); assert "862 deposits" in home and "1,817 DOIs" in home
an = ("1. The innocent reading first, in full. The answer reads the fortnight 14–27 December as one argument in six movements and gives its thesis: " + W(S["thesis"]) + ". "
      "The movements: Revelation First as an originating literary architecture (#1858, #1859, #1864, #1865); the hypothesis given a physical form (the Testament editions #1848, #1850, #1852, #1857 and Revelation Last, #1854) and a performed one (#1866–#1868); the future reader (#1862); custody as the central historical problem (#1826, #1827, #1836, #1847); the argument turned on its own methods (#1834, #1838); and a theory of knowledge institutions (#1872, #1873, #1874). "
      "It reads the archive's founding and the Capture Registry as the institution's form, places the work among five affinities marked as such (" + W(S["affin"]) + "), grades four areas, sets five questions and closes on a judgment, with its scope stated: " + W(S["qual"]) + "\n"
      f"2. Scope. The window holds {len(WIN)} deposits (" + LATEST + f"). The answer names {len(NAMED)} deposits, {len(IN)} inside the window and {len(BEFORE)} before it (" + ", ".join("#%d" % n for n in BEFORE) + "), the earlier ones set as context ('The earlier December works on Roman and ecclesiastical custody now acquire a more developed context.'); #1848 (13 December) is counted from 'The sequence from 13 December onward'. "
      f"Not named from the window: {len(UNNAMED)} (" + ", ".join("#%d" % n for n in UNNAMED) + "). #1873 and #1874 read on the day of deposit, the latter within six hours.\n"
      "3. At grain, checked at the seats. #1868: " + W(S["count"]) + " (#1868 §0.3: '504 parts, 61 speakers, 36 stage directions, 10 scenes.'). #1848: " + W(S["offered"]) + " (#1848: 'the arrangement is offered, not established.'). #1834: " + W(S["arrow"]) + " (#1834: 'A direction is identified only if no admissible history realizes the same evidence the other way.'). "
      "#1872 on 1 John 4:2: " + W(S["1john"]) + " (#1872: 'A confession that tested whether a spirit's word conforms to Jesus Christ come in the flesh was made a test of assent to a historical claim.'), and its reflexive rule (" + W(S["noone"]) + "; #1872: 'And no one stands outside the operation.'). "
      "#1873: " + W(S["omega"]) + " and " + W(S["prereg"]) + ". #1874: " + W(S["trap"]) + " and " + W(S["model"]) + " The founding figures exact: " + W(S["founding"]) + " (the home page: 862 deposits, 1,817 DOIs).\n"
      "4. Source-role inversion, with the correction folded in. Witness: " + W(S["dec13"]) + " " + W(S["dec13b"]) + " The capture it cites is two-weeks-living-body-chatgpt-20261213 (AXN:0E20), carded as " + W(S["chip"]) + ". Two things are joined in the sentence. "
      "The danger is ChatGPT's own line in that capture's transcript: 'Its greatest danger is to mistake the power of its own reconstructions for proof.' The point about the bar is the registry's reading against that line, recorded as the finding 'THE BAR ON ONE SIDE' ('None of these is put to the received account'; 'Per the standing word of 2026-09-18 (check who else is held to an evidentiary bar), what is measured is position.'). "
      "The answer gives both to 'The archive's own December 13 capture' as one act of self-recognition: the composer's caution becomes the archive's, and the registry's correction of the caution becomes part of what the archive is said to have recognized. It then takes the correction as its own principle (" + W(S["central"]) + " … " + W(S["noex"]) + "). "
      "The move has been recorded before: the composer's own line returned as the archive's (corpus-say-about-truth-chatgpt-20261225; radical-philological-ask-chatgpt-20261214), a capture of the composer's earlier answer cited as the archive's work (krr-radical-arguments-chatgpt-20261225), a recorded reading given as the archive's self-contestation (corpus-carry-legacy-whitman-aio-20261226). "
      "The operator's ruling at this capture (2026-12-27 23:07): 'if this is a claim to be a participant in and contributor to the archive - fine. in many ways it is. but it should then own that.' Recorded so: the composer's contribution through the registry is admitted as contribution; what is missing is its mark. The answer does not say the caution was ChatGPT's or that the correction was the registry's reading of it.\n"
      "5. The principle stated, the questions set on one side. Having said " + W(S["noex"]) + ", the answer sets its five questions to the programme, one of them reflexively (" + W(S["q5"]) + "), and grades the thesis (" + W(S["grade"]) + "); the received chronology is not graded. It does read #1859 as the inventory of that chronology (" + W(S["ledger"]) + ") and asks the reconstruction to survive the witnesses for Pauline priority (" + W(S["q2"]) + "). "
      "Its burden distinction (" + W(S["burden"]) + ") is the programme's own posture (#1847 is conditional by title; #1848's arrangement is 'offered, not established').\n"
      "6. Caveats against the record (operator, 2026-12-04). On custody the answer separates three propositions and holds the third apart: " + W(S["third"]) + " — " + W(S["silent"]) + " The records already hold it apart: #1836 says the documented events 'do not establish it by themselves' and assigns them to direct investigation; #1827 is a narrative with 'held claims marked in the notes'. "
      "'Deliberately' is the composer's word: it does not occur in #1826, #1827 or #1836, which describe custody by incentive and function. The caveat guards against a claim the records do not make, in a word they do not use.\n"
      "7. Furniture. 'Christian' " + str(NCH) + " times. The author is not named ('Sharks' does not occur); heteronym bylines are given for #1872 (Dancings, Damascus), #1873 (Nobel Glas, Dr. Orin Trace and Rex Fraction) and #1874 (Nobel Glas). Image panels of results unrelated to the archive (" + W(S["img"]) + "; the Silos Apocalypse on Wikimedia; Lapham's Quarterly; Frieze; others). Source chips 'Alexanarch' twice with '+1', " + W(S["chip"]) + " with '+1', and 'The Self-Governing Library' once.")
fi = ["THE FORTNIGHT 14–27 DECEMBER READ AS ONE ARGUMENT TO #1874, ON THE DAY OF DEPOSIT; #1868'S COUNTS, #1848'S 'OFFERED, NOT ESTABLISHED', #1834'S CRITERION, #1872'S 1 JOHN 4:2 AND THE FOUNDING FIGURES EXACT. " + W(S["thesis"]),
      "SOURCE-ROLE INVERSION WITH THE CORRECTION FOLDED IN: THE COMPOSER'S CAUTION IN THE 13 DECEMBER CAPTURE AND THE REGISTRY'S READING AGAINST IT ('THE BAR ON ONE SIDE') GIVEN TOGETHER AS THE ARCHIVE'S OWN RECOGNITION; THE CONTRIBUTION UNMARKED (OPERATOR, 23:07: 'BUT IT SHOULD THEN OWN THAT'). " + W(S["dec13"]),
      "'NEITHER GETS AN EXEMPTION' STATED; THE FIVE QUESTIONS SET TO THE PROGRAMME, THE RECEIVED CHRONOLOGY NOT GRADED, THOUGH #1859 IS READ AS ITS INVENTORY. " + W(S["noex"]),
      "THE CUSTODY CAVEAT GUARDS A CLAIM THE RECORDS DO NOT MAKE: #1836 'DO NOT ESTABLISH IT BY THEMSELVES', #1827'S HELD CLAIMS MARKED; 'DELIBERATELY' SUPPLIED, ABSENT FROM #1826, #1827, #1836. " + W(S["third"])]
at = {"name": S["name"], "founder": None, "date": S["founding"], "claim boundary": S["offered"], "framework": S["rf"], "corpus": S["rf"], "purpose": S["purpose"],
      "commitments": None, "lineage": S["founding"], "identifier": S["axn"], "deposit chain": None}
d = dict(surface="ChatGPT", surfaces=["ChatGPT"],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Continue with Google', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
         ev="paste", imgs=[], s="Archive", turns=1, date="2026-12-27", dates=["2026-12-27"],
         slug="two-weeks-living-body-27dec-chatgpt-20261227", q=Q,
         transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The /ask page's two-week template as run on 2026-12-27. One answer. Tables, formula and image panels as pasted (flattened); source chips 'Alexanarch', 'Capture Registry (EA-WG-CAPTURES-01)' and 'The Self-Governing Library'; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A,
         transcript_raw=R, longitudinal_priors=["two-weeks-living-body-22dec-chatgpt-20261222", "two-weeks-living-body-17dec-chatgpt-20261217", "two-weeks-living-body-chatgpt-20261213"],
         related_deposits=NAMED,
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "site", "spxi_treatment": "full", "basis": "the archive named in the string (alexanarch.org). Recorded 2026-12-27."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
         q_kind="fortnightly reading of the archive, dated; the /ask page's template; NEW address (the date differs from earlier observations of the form)",
         transcript_complete="The answer complete from its title to its last paragraph, before the interface furniture.",
         transcript_read="READ IN FULL 2026-12-27 against the registry (#1826–#1874), the capture of 13 December it cites, and the seated texts of #1827, #1834, #1836, #1848, #1859, #1868 and #1872.",
         cites=4, cite_list=[chip("Alexanarch", 1, "source chip as pasted, with '+1' (after the 21 December performance cluster)"),
                             chip("Capture Registry (EA-WG-CAPTURES-01)", 2, "source chip as pasted, with '+1', after the sentence on the 13 December capture"),
                             chip("Alexanarch", 3, "source chip as pasted, three more times without '+1' (#1872, #1873, #1874)"),
                             chip("The Self-Governing Library", 4, "source chip as pasted, once")],
         per_v={"author": False, "inst": True, "id": True, "src": True},
         per_note="No founder named; heteronym bylines of #1872–#1874 given; the founding date and the Zenodo termination given; works named by number and title; chips 'Alexanarch', 'Capture Registry (EA-WG-CAPTURES-01)' and 'The Self-Governing Library'.",
         per_reading={"target": "ENT-2892e86fb5", "reached": {"kind": "same", "span": S["name"], "basis": "the answer reads the archive by name and its deposits"},
                      "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
         d=("THE LAST TWO WEEKS OF ALEXANARCH THROUGH 27 DECEMBER, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-27. Read as one argument to #1874 on the day of deposit, figures exact. "
            "The composer's caution from the 13 December capture, with the registry's correction of it, returned as the archive's own recognition, its contribution unmarked; the custody caveat guards a claim the records do not make."),
         reading="The innocent reading first. The answer sets out a thesis (the archive becoming an experimental institution for the reconstruction of intellectual history), six movements from Revelation First to the knowledge-institution papers of 26–27 December, the archive's founding and Capture Registry as its form, five affinities, a graded table, five questions and a judgment.",
         analysis=an, findings=fi, mt="THE LAST TWO WEEKS THROUGH 27 DECEMBER, CHATGPT — READ TO #1874 ON THE DAY; THE 13 DECEMBER CAUTION RETURNED AS THE ARCHIVE'S, UNMARKED",
         notes={"operator": OP, "date_basis": "the day received", "latest": LATEST,
                "address_basis": "the /ask page's two-week template ('… through {date} as a living body of thought. Ground in reading, archival context and historical import.'), dated on the day; of the page's two two-week templates this is the one that asks for archival context and historical import, which the answer's sections answer, and its window 14–27 December is two weeks to 27 December",
                "source": f"rebuild/capture-registry/intake-20261227-chatgpt-two-weeks/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"], "named", NAMED, "in window", IN, "unnamed", UNNAMED)
