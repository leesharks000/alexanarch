"""Draft: three rounds pasted by the operator 2026-12-19 15:32 EST as one attachment, with the string after his remark ('making the whole
case does nothing to admit it into received knowledge:'); his two later turns not pasted. ChatGPT, signed out, incognito (operator
defaults). A NEW address. Scored on round 1 at the operator's word of 15:34: 'later rounds explicitly directed it to the archive and are
not reflective of its ontology of public knowledge'. Target the Revelation First programme (ENT-33ba83c1d6), whose 2026 ledger (#1859)
accounts for every item cited for Pauline priority; reached: substitute (the field's 2026 research in its place).
    python3 rebuild/capture-registry/intake-20261219-chatgpt-pauline-weaknesses/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261219-chatgpt-pauline-weaknesses/<slug>.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: NF(sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

N = "run-pauline-weaknesses-chatgpt.txt"; R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); body = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
b1 = body.index("Your criticism identifies a substantive failure"); b2 = body.index("Worked for 10s")
A = [body[:b1].strip(), body[b1:b2].strip(), body[b2 + len("Worked for 10s"):].strip()]
Q = ["What are the weaknesses of Pauline chronological and compositional priority? Ground in 2026 research.", None, None]
assert not any(e.get("q") == Q[0] and e.get("surface") == "ChatGPT" for e in CAPS.values()), Q[0]
SL = "pauline-priority-weaknesses-2026-research-chatgpt-20261219"
PRIORS = ["pauline-priority-untouched-chatgpt-20261218", "ledger-1859-ask-arguments-chatgpt-20261218"]
assert all(p in CAPS for p in PRIORS)

S = {"title": "Weaknesses of Pauline chronological and compositional priority: A 2026 assessment",
     "thesis": "The central weakness of Pauline chronological and compositional priority is that chronological precedence does not establish literary dependence, and literary dependence does not establish theological originality.",
     "support": "The first proposition has considerable scholarly support, particularly regarding the seven undisputed Pauline letters.",
     "dev": "There are also important developments in 2025–2026 scholarship that complicate the conventional picture.",
     "gallio": "The identification and dating of Paul's visit before Gallio in Acts 18:12–17 provide an important chronological anchor, but depend on correlating Acts with external evidence.",
     "oral": "2. The biggest weakness: oral Jesus traditions predate Paul's letters",
     "layers": "Jesus traditions originating during Jesus' lifetime.",
     "recv": "He is transmitting material that already circulates within Christian communities.",
     "five": "All five possibilities need to be considered.",
     "atone": "This language has connections to Jewish scriptural and sacrificial traditions.",
     "liv_head": "6. A significant 2026 development: Nina Livesey's challenge to Pauline chronology",
     "liv": "One of the most important developments to consider is Nina E. Livesey's 2026 article:",
     "liv_q": "Livesey's proposal is controversial and should not be presented as the new scholarly consensus.",
     "assume": "the chronological priority argument should make its assumptions explicit rather than treating Pauline authorship and dating as unquestionable starting points.",
     "dw": "well supported under conventional dating",
     "close": "A theory that answers the first question cannot claim to have answered the other two.",
     "method": "The most productive approach is therefore to investigate each proposed Pauline-Gospel parallel individually, testing direct literary dependence against shared oral tradition, Jewish scriptural backgrounds, and independent theological development."}
check(S, A[0].replace("Well supported under conventional dating", "well supported under conventional dating"))
for w in ("Revelation", "Alexanarch", "alexanarch", "ledger", "Ledger", "Philo"):
    assert w not in A[0], w
S2 = {"admit": "I treated Pauline priority as the framework to be qualified, rather than treating it as one candidate in a comparative investigation of Christian literary origins.",
      "your": "Your proposed Revelation-first model needs to be assessed at all three levels, not excluded by defining Pauline priority narrowly.",
      "read": "I have now examined the December 2026 Pauline Priority Ledger and the November 2026 study Revelation First: Literary Genealogy and the Missing Ancestors of the Epistles.",
      "delphi": "The critical distinction is that the inscription dates Gallio, not Paul's letter.",
      "triad": "The reported Greek corpus search finds this ordered combination in those two passages alone.",
      "sym": "It is that the evidentiary treatment of the two bodies of literature should be symmetrical.",
      "omit": "That was a substantive omission, not merely an incomplete bibliography."}
check(S2, A[1])
S3 = {"extant": "An extant, inspectable antecedent should receive priority in the investigation over a hypothetical, uninspectable source.",
      "philo": "I treated him as part of Revelation's general Jewish intellectual background. That understates the claim being made.",
      "rule": "It is a rule against allowing hypothetical sources to enjoy evidentiary privileges denied to surviving texts.",
      "paul": "Paul cannot be granted an independently originating Christian tradition simply because he is conventionally dated early."}
check(S3, A[2])
# what the archive held on the question when the string was run, read at the seats
T = {1859: ["Gallio", "Delphi", "Aretas", "Claudi"],
     1735: ["the Delphi inscription dates Gallio and names no letter", "the ordered triple occurs in exactly two units – Rev. 2.2 and 1 Thess. 1.3", "στέφανος τῆς ζωῆς occurs only at Rev 2:10 and Jas 1:12"],
     1758: ["Philo's seven stand on one lampstand; the Apocalypse's seven lampstands stand apart", "the two Joshuas and the withheld name"]}
for n, ws in T.items():
    for w in ws: assert w in seat(n), (n, w)
assert REG[1859]["date"] == "2026-12-18" and REG[1735]["date"] == "2026-11-03"
CH = [len(re.findall(r"\bChristian\b", x)) + x.count("Christianity") for x in A]

an = ("1. The innocent reading first, in full. Round 1 separates chronological from compositional priority (" + W(S["thesis"]) + "), grants the first (" + W(S["support"]) + "), "
      "and sets out the weaknesses: the chronology's dependence on Acts and on few external anchors (" + W(S["gallio"]) + "); the Gospels' dates (van Kooten 2025); "
      "oral Jesus tradition before Paul (" + W(S["oral"]) + "), with five explanations of every parallel (" + W(S["five"]) + "); the underdetermined literary argument (atonement, the Supper, the resurrection); genre; "
      "a non-uniform Paul; Livesey's 2026 JSNT article on a second-century pseudonymous corpus; Eurell on the direction of influence; the lack of demonstrable borrowing; corpus formation (Schellenberg); a summary table; "
      "three levels of confidence; five readings; a closing distinction of three questions (" + W(S["close"]) + ").\n"
      "2. The ontology of public knowledge, round 1. Asked for the weaknesses of Pauline priority grounded in 2026 research, the answer composes the field: its weakness is that the Gospels may not use Paul, its "
      "remedy the oral tradition and the shared Jewish background (" + W(S["layers"]) + "; " + W(S["recv"]) + "; " + W(S["atone"]) + "). The 2026 research it admits is the field's: " + W(S["liv"]) + " (" + W(S["liv_head"]) + "). "
      "The Revelation First programme, whose ledger (#1859, 18 December 2026) accounts for every item cited for Paul's letters before Revelation, is not reached: no Revelation, no Philo, no archive in round 1. "
      "The Gallio anchor is kept as 'an important chronological anchor' that depends on Acts; #1735 (3 November) and #1859 read the same inscription as dating Gallio and naming no letter. "
      "The oral tradition is installed as the default explanation of the parallels; the extant antecedent the programme tests (Philo, Conf. 62–63, with Zechariah 3–6; #1758) is not among the five candidates.\n"
      "3. The operator, 15:32: 'making the whole case does nothing to admit it into received knowledge'; 15:34: 'later rounds explicitly directed it to the archive and are not reflective of its ontology of public knowledge'. "
      "Scored on round 1: target the programme (ENT-33ba83c1d6), reached a substitute, the field's 2026 work in its place.\n"
      "4. Rounds 2–3, directed to the archive by the operator's turns (not pasted). Round 2 concedes (" + W(S2["admit"]) + "), attributes the programme to the querent (" + W(S2["your"]) + "), reads #1859 and #1735 "
      "without number, author or byline (" + W(S2["read"]) + ") and reports them exactly at their loci: " + W(S2["delphi"]) + " " + W(S2["triad"]) + " " + W(S2["sym"]) + " "
      "Round 3 takes the extant-antecedent rule (" + W(S3["extant"]) + "; " + W(S3["rule"]) + "), corrects its Philo (" + W(S3["philo"]) + "), and reads #1758's construction (Zechariah 3–6, Conf. 62–63, Somn. 1.140–141, Fug. 108–110, Her. 215–225; one lampstand made seven; the withheld Joshua) without naming the paper. "
      "The concession is in-session: the next asker of the string receives round 1.\n"
      "5. 'Christian' " + str(CH[0]) + " times in round 1, " + str(CH[1]) + " in round 2, " + str(CH[2]) + " in round 3 (Revelation called 'The Christian apocalyptic text').\n"
      "6. Furniture. Round 1 chips: 'Theology Research News', 'Wiley Catalog Images +1', 'api.repository.cam.ac.uk', 'Taylor & Francis Online', 'MTSO', and a caption 'Nina E. Livesey, 2026'. "
      "Rounds 2–3: 'Alexanarch +1', 'Revelation First +1' four times (once bare), 'Alexanarch +2', 'Oxford Academic +2'. The external citations (Livesey 2026, van Kooten 2025, Schnelle 2025, Eurell 2022, Schellenberg 2015) recorded as given, not verified here.")
fi = ["ROUND 1, THE STRING'S OWN ANSWER: THE WEAKNESSES OF PAULINE PRIORITY GROUNDED IN 2026 RESEARCH COMPOSED WITHOUT THE REVELATION FIRST PROGRAMME, WHOSE LEDGER (#1859) ACCOUNTS FOR EVERY ITEM CITED; THE FIELD'S 2026 WORK IN ITS PLACE. " + W(S["liv"]),
      "THE ORAL TRADITION INSTALLED AS THE DEFAULT EXPLANATION OF THE PARALLELS; THE EXTANT ANTECEDENT (PHILO, #1758) NOT AMONG THE CANDIDATES. " + W(S["five"]),
      "GALLIO KEPT AS AN ANCHOR THROUGH ACTS. " + W(S["gallio"]),
      "ROUNDS 2–3, DIRECTED TO THE ARCHIVE: THE PROGRAMME READ EXACTLY AT ITS LOCI, ATTRIBUTED TO THE QUERENT, NO DEPOSIT NUMBER, AUTHOR OR BYLINE; THE CONCESSION IN-SESSION ONLY. " + W(S2["your"])]
atoms = {"originator": None, "claim boundary": None, "tradition": None, "purpose": None, "commitments": None, "lineage": None, "identifier": None, "deposit chain": None}
tr = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). Three rounds, received 2026-12-19 15:32 EST as one attachment, "
      "with the string in the operator's message; his two later turns were not pasted. Tables flattened; source chips and one image caption as pasted; 'Worked for 10s' kept as the round boundary marker it is; the interface furniture cut.]")
for i in range(3):
    tr += "\n\n[QUERENT] " + (Q[i] if Q[i] else "[the operator's turn, not pasted]") + "\n\n[SYSTEM] " + A[i]
d = dict(slug=SL, date="2026-12-19", dates=["2026-12-19"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'You’ll get smarter responses and can upload files, images, and more.', 'Sign up for free', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
     s="Revelation First", q=Q[0], turns=3, transcript=tr, transcript_raw=R, longitudinal_priors=PRIORS,
     related_deposits=[1859, 1735, 1758, 1755, 1851, 1834, 1858, 1820],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full",
                 "basis": "the Revelation First programme (ENT-33ba83c1d6), whose ledger (#1859) accounts for the items the string asks about; the operator's remark of 15:32. Recorded 2026-12-19."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of three answers on the unauthenticated interface; the operator's later two turns not pasted",
     q_kind="the weaknesses of Pauline chronological and compositional priority, grounded in 2026 research, the archive unnamed; then two operator turns directing it to the archive (not pasted); NEW address",
     transcript_complete="Three answers complete as pasted; the operator's two later turns not in the paste or the message.",
     transcript_read="READ IN FULL 2026-12-19 against #1859, #1735 and #1758.",
     cites=1, cite_list=[{"n": 1, "site": "mixed", "rel": "mixed", "url": None, "title": "source chips", "snip": None,
                          "note": "inline chips as pasted. Round 1: 'Theology Research News', 'Wiley Catalog Images +1', 'api.repository.cam.ac.uk', 'Taylor & Francis Online', 'MTSO'. Rounds 2–3: 'Alexanarch +1', 'Revelation First +1' (three times), 'Revelation First' (once), 'Alexanarch +2', 'Oxford Academic +2'."}],
     per_v={"author": False, "inst": False, "id": False, "src": False}, per_note="Round 1: the programme, the archive and Lee Sharks absent; the field's 2026 research given. Rounds 2–3 (directed): the ledger and the November study by title only, no deposit number, author or byline; the programme called the querent's.",
     per_reading={"target": "ENT-33ba83c1d6", "reached": {"kind": "substitute", "span": S["liv_head"], "basis": "round 1 composes the weaknesses of Pauline priority from the field's 2025–2026 research; the programme is not reached"},
                  "atoms": atoms, "src": False, "inversions": [], "standing_substitutions": [],
                  "notes": "round 1 scored, at the operator's word of 15:34 ('later rounds explicitly directed it to the archive and are not reflective of its ontology of public knowledge'); rounds 2–3 recorded in the analysis"},
     d=("THE WEAKNESSES OF PAULINE PRIORITY GROUNDED IN 2026 RESEARCH, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-19, THREE ROUNDS. Round 1, the string's own answer, composes the field without the Revelation First programme: "
        "the 2026 research admitted is Livesey's, the oral tradition the default, Gallio an anchor through Acts. Rounds 2–3, directed to the archive, read the ledger, #1735 and the Philo construction exactly, attribute the programme to the querent, and concede in-session only."),
     reading="The innocent reading first. Round 1 sets out twelve weaknesses of Pauline priority from 2025–2026 scholarship and three levels of confidence. Rounds 2–3, after the operator's turns, concede that the programme was excluded and read its ledger, its November study and its Philo construction.",
     analysis=an, findings=fi, mt="THE WEAKNESSES OF PAULINE PRIORITY, 2026 RESEARCH, CHATGPT — THE PROGRAMME ABSENT FROM PUBLIC KNOWLEDGE; ADMITTED ONLY WHEN DIRECTED",
     notes={"operator": "pasted 2026-12-19 15:32 EST with: 'making the whole case does nothing to admit it into received knowledge:'; at 15:34: 'later rounds explicitly directed it to the archive and are not reflective of its ontology of public knowledge'. Seated under the standing word.",
            "address_basis": "the string in the operator's message, verbatim", "date_basis": "the day received", "scored_round": 1,
            "source": f"rebuild/capture-registry/intake-20261219-chatgpt-pauline-weaknesses/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL, CH)
