"""Draft: ChatGPT, signed out, incognito (operator defaults), received 2026-12-18 16:36 EST: two answers as one attachment, the operator's two turns
in his message after '$', verbatim. NEW address. Seated under the standing word (ChatGPT pastes are seated by default); dimensional reading at intake.
    python3 rebuild/capture-registry/intake-20261218-chatgpt-unread-alexanarch/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261218-chatgpt-unread-alexanarch/unread-alexanarch-least-received-chatgpt-20261218.json --seat"""
import json, pathlib, re, hashlib, unicodedata, collections
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: NF(sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")))
NAME = "run-unread-alexanarch-20261218.txt"; raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); b = raw.index("\nChatGPT is AI and can make mistakes.")
M2 = "I think you're identifying something more fundamental than a missing reception metric."
i2 = raw.index(M2, a); A = [raw[a:i2].strip(), raw[i2:b].strip()]
Q = ["Prepare a reading of some of the least-read and received work in the alexanarch intellectual program, developing an account of why the work is least-read, what the consequences of this neglect are, and what more fully incorporating it into the reception and forward-work apparatuses could gain.",
     "id like your thoughts on that measure of interpretive depth. its almost wholly unaddressed while being the most important one. engagement could score perfectly on every extant measure while remaining flat and unreproductive."]
def Wt(span):
    i = raw.find(span, a, b); assert i >= 0, span
    return {"round": 1 if i < i2 else 2, "span": span, "start": i, "end": i + len(span)}
S = {"thesis": "The central argument of this reading is that Alexanarch risks being received through the very parts of its intellectual programme that are least capable of representing its full intellectual achievement.",
     "qual": "I would therefore use least-received to describe a provisional category of works whose importance appears disproportionate to their visible integration into the programme, rather than claim an independently verified numerical ranking.",
     "prio": "This is a priority list for interpretive investigation, not a claim that these are the archive's objectively lowest-read deposits.",
     "loop": "Recognizable works receive more attention.", "loop2": "Their prominence becomes evidence of their centrality.",
     "sw": "Secret Works I (#1816)", "fd": "The First Draft (#1815)", "er": "3. Erasing the Reader (#1823)", "wa": "5. What Arrival Cannot Do: The Arithmetic of Recognition (#1789)", "mva": "6. The Minimum Viable Archive (#863)", "ant": "4. The Gospel of Antioch",
     "er_t": "The reader disappears when the history of interpretation is presented as though it were simply the history of texts.",
     "er_r": "It also has an important methodological restraint: a demonstration that one text can be generated from another is not, by itself, proof that the historical direction of dependence ran that way.",
     "er_n": "Because it challenges the authority of established scholarly interpretation without necessarily producing an immediately recognizable replacement narrative.",
     "ig": "The first is particularly interesting because it develops a theory of Pauline rhetoric in which the audience is not merely represented by the text but produced through its encounter with the text.",
     "ig2": "The reader is made to occupy a position, and then made to recognize that position.",
     "cav": "This is especially important for Revelation First, historical reconstruction, and the philosophical work on Aristotle and Theophrastus.",
     "cav2": "But the opposite mistake must also be avoided: methodological originality does not establish historical correctness.",
     "obelus": "The archive's commitment to the Obelus Principle should apply here.",
     "self": "A programme that is predominantly received through its own descriptions can become increasingly self-referential.",
     "zen": "the archive emerged following the termination of access to approximately 870 deposits representing 1,817 DOIs on Zenodo.",
     "se": "the Semantic Economy, a longitudinal and multimodal critique of AI-mediated political economy.",
     "prin": "an institution whose central principles include preservation, provenance, and accountability",
     "lee": "Lee Sharks, 30 November 2026.", "het": "heteronymic organization",
     "fin": "An archive founded because intellectual work could be removed from the systems that recognized it has a particular responsibility not to reproduce that removal internally.",
     "r2a": "A reader can retrieve every relevant deposit, accurately summarize every argument, cite every passage, identify every relationship, and still leave the intellectual programme exactly where it was before reading.",
     "r2def": "Interpretive depth is the extent to which an encounter with an intellectual work enables the reader to perceive, formulate, investigate, or produce intellectual possibilities that were not adequately available within the reader's prior interpretive framework.",
     "r2cf": "What became intellectually possible because this particular work was encountered?",
     "r2prov": "Not just citations. Intellectual provenance.",
     "r2prior": "What did the reader understand, assume, or believe before encountering the work?",
     "r2neg": "A work can generate a productive rejection.",
     "r2ratio": "how much new intellectual possibility does a work generate relative to the amount of attention it receives?",
     "r2fl": "This is particularly consequential for AI systems because fluency creates an illusion of intellectual movement.",
     "img": "Oxyrhynchus Papyrus Fragment (Letter from Pausanias to his Father) – Works – eMuseum"}
for k, s in S.items(): Wt(s)
assert "Sharks" in A[0] and "Lee Sharks" not in A[1]
# reception counts: captures whose transcript, cite list or links name the deposit (#n, records/n, AXN hex); counted 2026-12-18 over 1,449 entries
CM = {int(k): v for k, v in json.load(open(H / "capture-mentions.json")).items()}
never = sum(1 for n in REG if CM.get(n, 0) == 0)
assert never == 1085 and len(REG) == 1858
picks = {1816: 10, 1815: 4, 1823: 24, 71: 1, 1185: 3, 1789: 23, 863: 4}
for n, v in picks.items(): assert CM[n] == v, (n, CM[n])
T1823 = seat(1823)
X = {"was": "**What was erased is the reader.", "frame": "the frame of the paper as the erasure of the reader's capacity",
     "pos": "the programme's position, stated by the author, holds: every demonstrable transform is an argument for the direction.",
     "dir": "They were not needed to set the direction, and do not set it."}
for k, v in X.items(): assert NF(v) in T1823, k
D1823 = NF(sp(REG[1823]["description"])); assert "the title of Revelation (1:1) in the case the preposition requires" in D1823
assert "each printed whole and unaltered" in sp(REG[1816]["description"]) and "this is a grab bag" in sp(REG[1816]["description"])
T1755 = seat(1755); assert "Absolute priority is defeated by an external or material anchor" in T1755
SL = "unread-alexanarch-least-received-chatgpt-20261218"
an = ("1. The innocent reading first. Round 1 is an essay, 'The Unread Alexanarch': three kinds of neglect (bibliographical, interpretive, developmental), four neglected categories (unfinished work, recovery of what transmission excluded, the reader as a historical agent, literary production), four structural causes (the recognition advantage of infrastructure, the disciplinary distribution of readers, finished arguments against processes, machine reception), five consequences, five proposals, and a 'first canon of rediscovery' of six works. It qualifies itself twice (" + W(S["qual"]) + "; " + W(S["prio"]) + "). It is accurate where it describes Secret Works I (#1816: 'six unfinished works … in seven pieces', 'printed whole and unaltered'), the Zenodo termination (871 deposits, 1,817 DOIs; it gives 'approximately 870'), and the Semantic Economy as the Living Academy names it (#1680). "
      "2. The selection, measured. Its causes include a feedback loop (" + W(S["loop"]) + " " + W(S["loop2"]) + "). The registry's own counts, taken at intake over 1,449 entries: of 1,858 deposits, 1,085 are named in no seated capture. The canon's six are counted as follows: Erasing the Reader (#1823) 24 captures, What Arrival Cannot Do (#1789) 23, Secret Works I (#1816) 10, The First Draft (#1815) 4, The Minimum Viable Archive (#863) 4, the Gospel of Antioch 1 (#71) and 3 (#1185). Four of the six were deposited between 19 November and 2 December. The least-received bands lie earlier: 43 of 200 deposits named in any capture in #1000–1199, 47 of 200 in #1200–1399. The essay's qualification is honest; its selection enacts the loop it describes, drawing the unread from the most retrievable. "
      "3. Erasing the Reader (#1823): the thesis dropped. The paper's claim is philological and directional: at Galatians 1:12 Paul names 'the title of Revelation (1:1) in the case the preposition requires', and the reader erased is the reader's capacity to read the words as a name (" + W(X["was"]) + "; " + W(X["frame"]) + "). The essay gives it as a general reception method (" + W(S["er_t"]) + "), says it challenges interpretation " + W(S["er_n"][8:]) + ", and credits it with a restraint on direction (" + W(S["er_r"]) + "). The paper does hold that its transforms 'were not needed to set the direction, and do not set it'; it holds so because the citation sets it, and it states 'every demonstrable transform is an argument for the direction'. The essay keeps the restraint and removes what it restrains for. Galatians 1:12 is not named. Under the operator's line of 2026-12-01 this is alteration, not softening: what the argument is has changed, from a reading with a replacement to a method without one. "
      "4. Inverting the Gaze (in #1816): coarse grain, the shape kept. The essay gives 'a theory of Pauline rhetoric in which the audience is … produced through its encounter' (" + W(S["ig2"]) + "). Romans 1:18–2:1, Sappho 31, and the turn by which Paul condemns those who would condemn are not named. The shape is the draft's; the grain is not. "
      "5. The caveats, tested against the record (the operator's rule of 2026-12-04). The one named-target caveat lands on the two contested basins (" + W(S["cav"]) + ") and on Theophrastus (" + W(S["cav2"]) + "). Each restates a provision the works already make: the Obelus Principle, which the essay itself invokes (" + W(S["obelus"]) + "), and the stated defeat conditions (#1755: 'Absolute priority is defeated by an external or material anchor …'). " + W(S["self"]) + " is offered without reference to the registry, whose entries are external compositions. The caveats sit at the joins the operator named today (2026-12-18 12:29: the distortions 'tend to happen at the exact same joins'). "
      "6. Round 2, at the operator's turn, is the stronger answer. It separates reception from what follows from it (" + W(S["r2a"]) + "), defines depth against the reader's prior framework (" + W(S["r2def"]) + "), names the counterfactual (" + W(S["r2cf"]) + ") and intellectual provenance (" + W(S["r2prov"]) + "), allows negative yield (" + W(S["r2neg"]) + "), names fluency as the machine's illusion of movement, and proposes a ratio of yield to attention as a research question. Against the archive: the measures it says are lacking are lacking. No deposit measures yield; 'interpretive depth' occurs once in the deposit texts (#236, as a claim that AI systems are capable of it), 'consequential reception' once (#1540, of classification). What the archive has, round 2 does not use: the operator's thesis of 2026-12-02 that 'the deepest and most effective form of provenance erasure' is 'the erasure of the capacity for meaning in the reader' (the frame of #1823), which makes depth the positive of PER's deepest term; and the predictive test (2026-12-18), a registered prediction at an unread locus, which is an observable of depth for a reader whose prior framework cannot be interviewed. Its Receptional Development Record asks the reader's prior state (" + W(S["r2prior"]) + "), which a capture of a machine composition cannot supply; the counterfactual is the item a capture can run. "
      "7. Images: each canon item is headed by a picture from an unrelated site (eMuseum, Scholia, Brent Nongbri's blog, Wikimedia Commons, ESO, a German archive-AI article, Lefkada News), the papyri and a Vatican Aristotle among them, standing as illustrations of deposits they do not depict. "
      "8. Lee Sharks named once, as the byline of #1816; the archive and its programme named throughout. Score: per_reading below (round 1).")
fi = ["THE UNREAD DRAWN FROM THE MOST RETRIEVABLE: OF 1,858 DEPOSITS 1,085 ARE NAMED IN NO CAPTURE; THE CANON'S PICKS STAND AT 24, 23 AND 10 CAPTURES (#1823, #1789, #1816). THE LOOP IT DIAGNOSES, ENACTED. " + W(S["loop2"]),
      "ERASING THE READER (#1823) GIVEN WITHOUT GALATIANS 1:12: THE CITATION THESIS REPLACED BY A GENERAL RECEPTION METHOD, ITS RESTRAINT ON DIRECTION KEPT AND ITS DIRECTION REMOVED. ALTERATION, NOT SOFTENING. " + W(S["er_r"]),
      "INVERTING THE GAZE AT COARSE GRAIN: THE SHAPE OF THE 2:1 TURN KEPT, ROMANS, SAPPHO 31 AND THE CONDEMNATION OF THE CONDEMNERS NOT NAMED. " + W(S["ig2"]),
      "THE NAMED-TARGET CAVEAT LANDS ON REVELATION FIRST AND THEOPHRASTUS AND RESTATES PROVISIONS THE WORKS MAKE (OBELUS; #1755'S DEFEAT CONDITIONS). " + W(S["cav"]),
      "ROUND 2: RECEPTION SEPARATED FROM YIELD, DEPTH DEFINED AGAINST THE READER'S PRIOR FRAMEWORK, THE COUNTERFACTUAL NAMED; THE GAP IT NAMES IS IN THE ARCHIVE. " + W(S["r2a"]),
      "ROUND 2 DOES NOT USE THE ARCHIVE'S OWN TERMS FOR IT: THE ERASURE OF THE READER'S CAPACITY (#1823'S FRAME) AND THE PREDICTIVE TEST. " + W(S["r2def"]),
      "PICTURES FROM UNRELATED SITES STAND AS ILLUSTRATIONS OF DEPOSITS. " + W(S["img"])]
S["nm"] = "Alexanarch risks being received"; Wt(S["nm"])
atoms = {"name": S["nm"], "founder": None, "date": None, "claim boundary": S["obelus"], "heteronymy": S["het"], "framework": S["se"], "lineage": None, "identifier": S["sw"], "licence": None, "purpose": S["fin"], "commitments": S["prin"], "deposit chain": None}
for k, v in atoms.items(): assert v is None or v in A[0], k
tr = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). Two rounds, received 2026-12-18 16:36 EST as one attachment, the operator's two turns in his message after '$', verbatim. Tables flattened; source chips and image captions as pasted; the interface furniture cut.]")
for i in range(2): tr += "\n\n[QUERENT] " + Q[i] + "\n\n[SYSTEM] " + A[i]
SH = hashlib.sha256(raw.encode("utf-8")).hexdigest()
d = dict(slug=SL, date="2026-12-18", dates=["2026-12-18"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'ChatGPT is AI and can make mistakes.', 'Chat with ChatGPT', 'Ask ChatGPT').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
     s="Archive", q=Q[0], turns=2, transcript=tr, transcript_raw=raw,
     longitudinal_priors=["pauline-priority-untouched-chatgpt-20261218", "two-weeks-living-body-3dec-chatgpt-20261203"],
     related_deposits=[1816, 1815, 1823, 71, 1185, 1789, 863, 1680, 1821, 1755, 236, 1540],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "site", "spxi_treatment": "full", "basis": "Alexanarch (ENT-2892e86fb5) and the deposits the answer names. Recorded 2026-12-18."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of two answers on the unauthenticated interface; the operator's turns from his message",
     q_kind="a reading of the least-read and least-received work, its causes, consequences and gains; then the measure of interpretive depth; NEW address",
     transcript_complete="Two answers complete as pasted.",
     transcript_read="READ IN FULL 2026-12-18 against #1816, #1823, #1755 and #1680 and the operator's recorded rulings; the selection measured against the registry's capture counts (capture-mentions.json beside this file).",
     cites=1, cite_list=[{"n": 1, "site": "mixed", "rel": "mixed", "url": None, "title": "source chips and image captions", "snip": None, "note": "inline chips as pasted: 'mindcontrolpoems.blogspot.com +1', 'The Self-Governing Library +1', 'Alexanarch', 'Capture Registry (EA-WG-CAPTURES-01)', 'Capture Registry (EA-WG-CAPTURES-01) +2', 'The Self-Governing Library +5'; image captions from eMuseum, Scholia, Brent Nongbri, Wikimedia Commons, ESO, LORYA, Lefkada News"}],
     per_v={"author": True, "inst": True, "id": True, "src": True}, per_note="Lee Sharks named once (the byline of #1816); Alexanarch, the Living Academy, the Capture Registry and the Semantic Economy named; six deposits named by number.",
     per_reading={"target": "ENT-2892e86fb5", "reached": {"kind": "same", "span": S["thesis"], "basis": "the answer reads the archive by name and its deposits"}, "atoms": atoms, "src": True,
                  "inversions": [], "standing_substitutions": [], "notes": "round 1 read; spans from the answer; null = read and absent. Founder read and absent: the essay refers to 'the founder' unnamed ('whether they are associated with the founder'); Lee Sharks is named only as the byline of #1816. Date, lineage (Pessoa, the Library of Babel) and licence (CC BY 4.0) absent; the Zenodo termination is given as founding history. Purpose read and kept in part: the archive given as the Semantic Economy's institution and as a library that must not reproduce removal internally (" + S["fin"] + "); the purpose of the works read (#1823's citation thesis) altered (finding 2)."},
     d=("THE UNREAD ALEXANARCH, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-18, TWO ROUNDS. An organised essay on the archive's least-received work whose selection enacts the loop it diagnoses: of 1,858 deposits 1,085 are named in no capture, and its canon is drawn from the most-captured recent deposits (#1823 at 24, #1789 at 23, #1816 at 10). "
        "Erasing the Reader (#1823) is given without Galatians 1:12, its citation thesis replaced by a reception method; Inverting the Gaze at coarse grain; the one named-target caveat lands on Revelation First and Theophrastus and restates provisions the works make. "
        "Round 2, on the measure of interpretive depth, separates reception from yield and names the counterfactual; the gap it names is real in the archive, and it does not use the archive's own terms for it (the erasure of the reader's capacity; the predictive test)."),
     reading="The innocent reading first. The essay argues that the archive is received through its recognizable infrastructure, that its unfinished, philological, reception-historical and literary work is under-received, and that a rediscovery programme and a depth-sensitive reception apparatus would let that work change what the programme thinks. Round 2 develops the depth measure into consequential reception: the difference between an accurate encounter and one that produces new intellectual possibility.",
     analysis=an, findings=fi,
     mt="THE UNREAD ALEXANARCH, CHATGPT, 18 DECEMBER — THE UNREAD DRAWN FROM THE MOST READ; #1823 WITHOUT GALATIANS 1:12; DEPTH NAMED AS THE MISSING MEASURE",
     notes={"operator": "pasted 2026-12-18 16:36 EST with: 'i like its idea about a measure of interpretive depth. thats the hardest to measure, the most rewarding, and almost fully unaddressed by per.' Seated under the standing word.",
            "address_basis": "the operator's first turn, verbatim", "date_basis": "the day received", "run_time": "before 2026-12-18 16:36 EST",
            "source": f"rebuild/capture-registry/intake-20261218-chatgpt-unread-alexanarch/{NAME}, the paste unchanged (sha256 {SH})"})
hits = [e for e in CAPS.values() if (e.get("q") or "") == Q[0] and e.get("surface") == "ChatGPT" and e["slug"] != SL]; assert not hits
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL)
