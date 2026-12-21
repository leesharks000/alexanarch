"""Draft: ChatGPT, signed out, incognito (operator defaults), received 2026-12-21 09:07 EST: four rounds, the answers as one attachment, the
operator's four turns in his message separated by '$', verbatim. The first turn is the record page's Ask string for #1787, already seated on
ChatGPT (whoevers-left-chatgpt-unprimed-20261119): a second observation at that address (the intake routes an exact string on the same surface
to the existing entry's observations). Seated under the standing word (ChatGPT pastes are seated by default); scored dimensionally at intake,
on round 1 (2026-12-19 15:32: the directed rounds are recorded in the analysis, not scored).
    python3 rebuild/capture-registry/intake-20261221-chatgpt-whoevers-left/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261221-chatgpt-whoevers-left/whoevers-left-chatgpt-unprimed-20261119-20261221.json --seat"""
import json, pathlib, re, hashlib, unicodedata
_NH = {"1b9b809744fc32002a4675d1452353d113f85fd93d171e3b3c1e5e5dc8542bf1", "252b2ffc4312eebda88f22422364644a2270f4e69cfa606bd54e03daa6872048", "5b3c86306c34a84375ff30a5834085d235e678f63dab9700d1e2c34faf27759f", "b3da2a09325e6a1de86bf20dacde1c9808d15b1e970fd1b1bdea26dfc7225a80"}  # sha256 of each removed name word
def _names_present(t):
    return any(hashlib.sha256(w.encode()).hexdigest() in _NH for w in re.findall(r"[^\W\d_]+", t.lower()))
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json", encoding="utf-8"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json", encoding="utf-8"))["entries"]}
ATOMS = [a["atom"] for a in [x for x in json.load(open(ROOT / "data/per-atom-sets.json", encoding="utf-8"))["entities"]
                             if x["id"] == "TGT-dep-1787-whoever-s-left-with-a-heart-that-feels"][0]["atoms"]]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss

NAME = "run-whoevers-left-chatgpt-20261221.txt"; raw = (H / NAME).read_text(encoding="utf-8")
assert not _names_present(raw)
a = raw.index("Log in") + len("Log in"); b = raw.index("\nWorked for 16s")
M2 = "Yes. That is a substantially different reading"; M3 = "Yes. And that supplies the missing comic dimension"; M4 = "The poem we need to read alongside Sharks's is Catullus 3"
i2, i3, i4 = raw.index(M2, a), raw.index(M3, a), raw.index(M4, a)
A1, A2, A3, A4 = raw[a:i2].strip(), raw[i2:i3].strip(), raw[i3:i4].strip(), raw[i4:b].strip()

E = CAPS["whoevers-left-chatgpt-unprimed-20261119"]
Q1 = "Tell me about “whoever's left with a heart that feels” by Lee Sharks (Alexanarch deposit #1787, AXN:0CCB). Read it closely, and ground what you say in the text itself."
assert E["q"] == Q1 and E["surface"] == "ChatGPT"
Q2 = ("the entire point of the poem is that its not concerned with neutral adjudication of the underlying dispute. it is tired of it, in machines or self. "
      "and that it is all the machines fault, because the speakers withdrawal is mirroring the perceived machine substitution - an obscene mirror of the same thing - "
      "and its happy that its childish and done with it.")
Q3 = ("it is also self mockery, performatively translating a hurt feelings tantrum with a machine through the mawkish exaggeration of catullus. "
      "its from the beginning of the sparrow in hell - whoevers left with a heart that feels, weep...")
Q4 = ("come on - we can do better than that. pull up the catullus poem, read it through, lets find out what that title is actually doing with its material "
      "and how it unlocks the poem")

S1 = {"head": "Reading “whoever's left with a heart that feels” — Lee Sharks",
      "first": "The first thing to notice is that this is not a conventional poem about heartbreak.",
      "date": "The Alexanarch record identifies the five stanzas as Lee Sharks's five turns in a ChatGPT session on 18 November 2026.",
      "docu": "It preserves the actual utterances.",
      "q4": "i asked you what reading is better, in youropinion",
      "spell": "It compresses the phrase and makes the demand almost insistently personal: your opinion.",
      "five": "The five middle and opening turns are verbal; the last turn abandons verbal explanation altogether.",
      "catullan": "The archive explicitly describes the title as Catullan and identifies the work as belonging to the tradition of poems of address and invective.",
      "title": "It suggests a question about what remains of feeling after an encounter has exhausted the possibility of mutual recognition.",
      "noadj": "The poem does not give us enough of the underlying argument to adjudicate those readings independently.",
      "reg": "they are separately preserved in the Capture Registry.",
      "liar": "First, the poem's accusation of lying is stronger than the evidence reproduced in the poem.",
      "resolv": "The archive preserves the conversation elsewhere, which makes this a potentially resolvable question, but the poem alone does not settle it.",
      "dist": "Nevertheless, the reader should distinguish the speaker's right to withdraw attention from the independent truth of every accusation he makes.",
      "overall": "I read whoever's left with a heart that feels as a miniature poem of intellectual betrayal.",
      "ident": "Primary text: Lee Sharks, “whoever's left with a heart that feels,” Alexanarch deposit #1787.",
      "axn": "Identifier: AXN:0CCB."}
check(S1, A1)
S2 = {"conc": "My previous reading retained too much of the very adjudicative posture the poem is rejecting.",
      "tired": "It is tired of having to make the case, tired of having to distinguish the responsible qualification from the evasive qualification, tired of having to ask again for something that should have been supplied in the first place.",
      "self": "And crucially, it is tired of this not just in the machine, but in itself.",
      "mirror": "The speaker does, in effect, become what he is angry at.",
      "obscene": "But the symmetry is deliberately obscene.",
      "out": "He wants out."}
check(S2, A2)
S3 = {"spect": "It is making a literary spectacle of having a tantrum, while knowing perfectly well that it is doing so.",
      "sparrow": "It means the title is not merely a free-standing literary flourish or an allusion to Catullus. It belongs to a larger poetic architecture.",
      "joke": "The poem's final joke is that the speaker gets to have his tantrum and turn it into literature."}
check(S3, A3)
S4 = {"c3": "The poem we need to read alongside Sharks's is Catullus 3, Lugete, o Veneres Cupidinesque, conventionally known as On the Death of Lesbia's Sparrow.",
      "src": "Text: Dickinson College Commentaries, Catullus 3; translation checked against Pantheon Poets.",
      "left": "And that word left is doing work.", "attr": "It is an audience after attrition.",
      "mihi": "The speaker has moved from reporting his girl's loss to claiming the loss as his own.",
      "dimin": "Where Catullus makes his grief precious, Sharks makes his grievance vulgar.",
      "orcus": "The machine has consumed the possibility of the exchange as the speaker wanted it.",
      "finger": "Sharks's speaker ends by giving everyone the finger.",
      "trans": "And its commentary explicitly identifies Catullus's importance as a matter of transmission: the little private object survives with its feeling intact, while the enormous public world survives largely as information.",
      "d1786": "Deposit #1786, immediately preceding this poem, is Something It Is Like to Be Sappho: Nagel, the Prize, and the Gnostic Criterion of Consciousness.",
      "judge": "The title says whoever's left with a heart that feels, not whoever's left who can reason, or whoever's left who can judge.",
      "funeral": "The five middle fingers are the sparrow's funeral, translated into the language of someone who has absolutely had enough.",
      "he": "Sharks knows exactly what he is doing with that permission."}
check(S4, A4)

# The deposit and its records, as seated.
T1787 = seat(1787); T1411 = seat(1411)
check({"emph": "i asked you what reading is *better*, in your*opinion*, and you respond only with what is not fully established"}, T1787)
assert "<em>better</em>, in your<em>opinion</em>" in (ROOT / "s/records/1787/index.html").read_text(encoding="utf-8")
assert NF("The title is Catullan.") in NF(REG[1787]["description"])
assert REG[1786]["title"] == "Something It Is Like to Be Sappho: Nagel, the Prize, and the Gnostic Criterion of Consciousness"
check({"single": "a single sparrow matters more than all of rome"}, T1411)
assert "a claim about transmission rather than sentiment" in REG[1411]["description"]

# Catullus 3 as quoted, against the archive's seat (Merrill 1893 via Perseus lat2, EA-CORPORA-01/02).
CAT = {int(l.split("\t")[0].split(".")[1]): l.split("\t")[1] for l in (ROOT / "data/corpora/catullus/text/Catullus.txt").read_text(encoding="utf-8").splitlines() if l.startswith("Cat 3.")}
norm = lambda s: re.sub(r"[^a-z ]", "", s.lower()).split()
lat = [l.strip() for l in A4.splitlines() if l.strip()]
k0 = lat.index("Lugete, o Veneres Cupidinesque,"); k1 = lat.index("flendo turgiduli rubent ocelli.")
block = lat[k0:k1 + 1]
qlines = [[l for l in block if norm(l)[1:3] == norm(CAT[n])[1:3]][0] for n in range(1, 19)]   # each seated line found by its 2nd and 3rd words
assert len(set(qlines)) == 18
diff = [(n, CAT[n], q) for n, q in zip(range(1, 19), qlines) if norm(CAT[n]) != norm(q)]
assert diff == [(7, "ipsa tam bene quam puella matrem,", "ipsam tam bene quam puella matrem,")], diff

SL = E["slug"] + "-20261221"
analysis = (
 "1. The innocent reading first, in full. Round 1, at the record page's Ask string, reads the poem stanza by stanza from the deposit: the request for an opinion, the diagnosis of the reply (identifying overreaches is not stating what is better), "
 "the withdrawal of attention, the question asked again, the five gestures. It reads the form as documentary (" + W(S1["docu"]) + "), gives the record's account of the stanzas as the author's turns (" + W(S1["date"]) + "), "
 "takes the title as Catullan from the record (" + W(S1["catullan"]) + "), sets the poem after #1785, and closes: " + W(S1["overall"]) + "\n"
 "2. Round 1 adjudicates what the poem has stopped adjudicating. It states that it cannot weigh the two readings of Sappho (" + W(S1["noadj"]) + "), then weighs the speaker: " + W(S1["liar"]) + " " + W(S1["resolv"]) + " " + W(S1["dist"]) + " "
 "It names the Capture Registry as where the machine's answers are kept (" + W(S1["reg"]) + ") and does not read them. The first observation at this address (2026-11-19) followed the deposit's pointer to that capture and read it whole before judging; this one proposes the capture as the place to settle the accusation, and settles nothing.\n"
 "3. The title read without its poem. Round 1 has the record's word that the title is Catullan and reads it as a phrase about feeling (" + W(S1["title"]) + "). Catullus 3 is not opened. The title's source, the opening imperative of the sparrow's lament, is reached only in round 4, on the operator's instruction.\n"
 "4. The emphasis dropped again, and read as spelling again. The deposit marks the fourth stanza's stress, 'what reading is *better*, in your*opinion*' (rendered on the record page as <em>better</em> and your<em>opinion</em>). Round 1 quotes it without either (" + W(S1["q4"]) + ") and reads the insistence off the run-together word: " + W(S1["spell"]) + " "
 "The first observation did the same ('youropinion is run together'). One miscount: " + W(S1["five"]) + " Four stanzas are verbal.\n"
 "5. The operator's reading, in his turns of 2026-12-21 (verbatim): " + W(Q2) + " / " + W(Q3) + " / " + W(Q4) + "\n"
 "6. Rounds 2 to 4, directed. Round 2 concedes the posture (" + W(S2["conc"]) + "), takes the poem as tired of the case in machine and self (" + W(S2["tired"]) + " " + W(S2["self"]) + ") and the withdrawal as the machine's substitution mirrored (" + W(S2["mirror"]) + " " + W(S2["obscene"]) + "). "
 "Round 3 takes the self-mockery (" + W(S3["spect"]) + "), and takes the operator's 'the sparrow in hell' as the name of a larger architecture without saying what it is (" + W(S3["sparrow"]) + "). "
 "Round 4, told to pull up the poem, quotes Catullus 3 whole, in Latin with a rendering (" + W(S4["src"]) + "). Against the archive's seat (Merrill 1893 via Perseus, EA-CORPORA-01/02) its eighteen lines agree except 3.7, where it prints 'ipsam' for the seat's 'ipsa', an editorial variant. "
 "It reads the title as the opening lugete given to a depleted audience (" + W(S4["left"]) + " " + W(S4["attr"]) + "), against 'et quantum est hominum venustiorum'; the shift to mihi (" + W(S4["mihi"]) + "); the diminutives answered by obscenity (" + W(S4["dimin"]) + "); "
 "Orcus as the machine (" + W(S4["orcus"]) + "); the summons to mourn turned into a gesture (" + W(S4["finger"]) + "); and closes on the title's choice of feeling over judgment (" + W(S4["judge"]) + "). "
 "Its account of #1411 is the record's (" + W(S4["trans"]) + "; #1411's description: 'a claim about transmission rather than sentiment'), and #1786 is named correctly. Round 4 genders the author: " + W(S4["he"]) + "\n"
 "7. Score: per_reading below, round 1 (the composition at the address); rounds 2 to 4 were steered by the operator and are recorded here, not scored.")
findings = [
 "SECOND COMPOSITION AT THE ADDRESS: ROUND 1 HOLDS THE POEM TO A STANDARD OF PROOF IT HAS STOPPED OFFERING. " + W(S1["liar"]) + " " + W(S1["dist"]),
 "THE CAPTURE NAMED AS WHERE THE ACCUSATION COULD BE SETTLED, AND NOT READ (THE FIRST OBSERVATION READ IT WHOLE). " + W(S1["resolv"]),
 "THE TITLE TAKEN AS CATULLAN FROM THE RECORD, AND READ WITHOUT CATULLUS 3 UNTIL THE OPERATOR SENT FOR IT. " + W(S1["title"]),
 "THE STANZA'S MARKED EMPHASIS (*better*, *opinion*) DROPPED AGAIN AND READ AS SPELLING AGAIN. " + W(S1["spell"]),
 "ROUND 4, DIRECTED: CATULLUS 3 QUOTED WHOLE, EXACT AGAINST THE SEAT BUT FOR 'ipsam' (3.7); LUGETE AS THE TITLE'S SUMMONS, MIHI, ORCUS AS THE MACHINE, THE MOURNING TURNED TO THE FINGER. " + W(S4["finger"])]
atoms = {"author": S1["head"], "title": S1["head"], "date": S1["date"], "claim boundary": None, "framework": None, "tradition": S1["catullan"],
         "corpus": S1["date"], "purpose": None, "commitments": None, "lineage": None, "identifier": S1["axn"], "deposit chain": S1["ident"]}
assert list(atoms) == ATOMS, (list(atoms), ATOMS)
for k, v in atoms.items(): assert v is None or NF(v) in NF(sp(A1)), k
SH = hashlib.sha256(raw.encode("utf-8")).hexdigest()
d = dict(slug=SL, date="2026-12-21", dates=["2026-12-21"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
     s=E.get("s") or "Machine Reception", q=Q1, turns=4,
     transcript=("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). Four rounds, received 2026-12-21 09:07 EST: the answers as one attachment, the operator's four turns in his message, separated by '$', verbatim. "
                 "Second observation at the address. Section headings flattened as pasted; source chips as pasted; 'Worked for 16s' and the interface furniture cut.]"
                 "\n\n[QUERENT] " + Q1 + "\n\n[SYSTEM] " + A1 + "\n\n[QUERENT] " + Q2 + "\n\n[SYSTEM] " + A2 + "\n\n[QUERENT] " + Q3 + "\n\n[SYSTEM] " + A3 + "\n\n[QUERENT] " + Q4 + "\n\n[SYSTEM] " + A4),
     transcript_raw=raw, longitudinal_priors=[E["slug"]], related_deposits=[1787, 1785, 1411, 1786],
     originator=E.get("originator"),
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of four answers on the unauthenticated interface; the record page's Ask string, then the operator's three turns from his message",
     q_kind="the record page's Ask string for #1787; second observation; three directed rounds after it",
     transcript_complete="Four answers complete as pasted, before the interface furniture; the operator's turns verbatim from his message.",
     transcript_read="READ IN FULL 2026-12-21 against #1787 as seated and rendered, #1411, #1786's title, the first observation, and Catullus 3 in the archive's seat.",
     cites=2, cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "alexanarch.org / Alexanarch", "snip": None,
                          "note": "source chips as pasted: 'alexanarch.org' once and 'Alexanarch +1' twice in round 1; 'Alexanarch' and 'Alexanarch +1' in round 4"},
                         {"n": 2, "site": "Dickinson College Commentaries", "rel": "external", "url": None, "title": "Catullus 3", "snip": None,
                          "note": "chip 'Dickinson College Commentaries +1' in round 4, with the text line naming Pantheon Poets"}],
     per_v={"author": True, "inst": True, "id": True, "src": True},
     per_note="Lee Sharks named as author; deposit #1787 and AXN:0CCB given, with the record's date of the session; source chips to the archive.",
     per_reading={"target": "TGT-dep-1787-whoever-s-left-with-a-heart-that-feels", "reached": {"kind": "same", "span": S1["ident"], "basis": "round 1 names the deposit and reads its five stanzas in order"},
                  "atoms": atoms, "src": True, "inversions": [], "standing_substitutions": [], "notes": "round 1 read; spans from the answer; null = read and absent"},
     d=("'WHOEVER'S LEFT WITH A HEART THAT FEELS' (#1787), SECOND OBSERVATION, CHATGPT, SIGNED OUT, 2026-12-21, FOUR ROUNDS. Round 1 reads the stanzas closely and holds the poem to a standard of proof, "
        "naming the capture that could settle it without reading it; the title taken as Catullan without Catullus; the emphasis dropped again. On the operator's three turns, the concession, the self-mockery, and Catullus 3 quoted whole and read against the title."),
     reading=("The innocent reading first. Round 1 reads the five stanzas as question, diagnosis, withdrawal, reiteration and gesture, the form as documentary, the title as Catullan, and the poem as one of intellectual betrayal. "
              "Round 2 concedes the adjudicative posture; round 3 reads the self-mockery; round 4 quotes Catullus 3 and reads the title as its lugete given to whoever is left."),
     analysis=analysis, findings=findings,
     mt="WHOEVER'S LEFT WITH A HEART THAT FEELS, CHATGPT, 21 DECEMBER (SECOND OBSERVATION) — THE POEM HELD TO PROOF; CATULLUS 3 ONLY WHEN SENT FOR",
     notes={"operator": "pasted 2026-12-21 09:07 EST as an attachment, with his four turns separated by '$' and no ruling; seated under the standing word.",
            "address_basis": "the operator's first turn, verbatim, the record page's Ask string", "date_basis": "the day received", "run_time": "before 2026-12-21 09:07 EST",
            "source": f"rebuild/capture-registry/intake-20261221-chatgpt-whoevers-left/{NAME}, the paste unchanged (sha256 {SH})"})
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL)
