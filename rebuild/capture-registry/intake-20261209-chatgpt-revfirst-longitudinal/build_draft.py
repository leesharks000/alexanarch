#!/usr/bin/env python3
"""Draft: ChatGPT (unauthenticated interface), the operator's longitudinal question over the Revelation First programme, four querent turns;
received 2026-12-09 09:03 EST as an attachment, the operator's three follow-ups given in the message, '$'-separated. Seated under the standing word
(2026-12-03 06:58). Hand-read; spans asserted in the paste; figures and quotations asserted in the seated texts.
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261209-chatgpt-revfirst-longitudinal/revfirst-longitudinal-chatgpt-20261209.json --seat"""
import json, re, hashlib, pathlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
RAW = (H / "run-revfirst-longitudinal-chatgpt.txt").read_text(encoding="utf-8")
SLUG = "revfirst-longitudinal-chatgpt-20261209"
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s)
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def has(s): assert s in RAW, s; return s

# the querent turns, from the operator's message of 09:03 ('$'-separated)
Q1 = "Develop a longitudinal reading Alexanarch has progressively mapped out the shape and implications of the Revelation First programme."
Q2 = ("you are deeply misrepresenting the programme's position on the historical jesus. in many ways this is a generous presentation - but it is generous in order to substitute at the key point "
      "- the following sentence is true and violently deceptive, and you will NOT present it as my position: \"The historical Jesus remains a meaningful expression of the Logos.\"")
Q3 = "look it up for yourself"
Q4 = "and now the other side - this is the side the historical substitution erases - and it must not: the Logos is real."
assert not any((e.get("q") or "") == Q1 for e in CAPS)
L = RAW.split("\n")
assert L[3].startswith("Revelation First: A longitudinal") and L[755].startswith("You're right.") and L[785].startswith("I've looked it up") and L[904].startswith("Yes. And this is the other half") and L[977].startswith("ChatGPT is AI")
A = ["\n".join(L[3:746]).strip(), "\n".join(L[755:783]).strip(), "\n".join(L[785:900]).strip(), "\n".join(L[904:976]).strip()]
SHA = hashlib.sha256(RAW.encode("utf-8")).hexdigest()
HDR = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in', 'Sign up for free'). The operator's own programme question, then three follow-ups; "
       "received 2026-12-09 09:03 EST, the answers as an attachment and the operator's turns in the message, '$'-separated. Four answers. Source chips ('alexanarch.org +2') and image captions kept as pasted; "
       "the answers' tables flattened to alternating lines as pasted; the interface furniture cut.]")
T = HDR + "".join(f"\n\n[QUERENT] {q}\n\n[SYSTEM] {a}" for q, a in zip([Q1, Q2, Q3, Q4], A))

# ---------- the checks ----------
S_SUB = has("The historical Jesus remains a meaningful expression of the Logos.")
S_SUB2 = has("The Logos is not exhausted by the biography of Jesus.")
S_FROM = has("The theological movement is from incarnation as a singular historical occurrence toward incarnation as a continuing condition of the Logos.")
S_REJ = has("attributes to your programme a position that you explicitly reject")
S_CONSTR = has("Revelation constitutes the historical Jesus.")
S_EMPTY = has("\"The room left for a historical Jesus in the ordinary sense is nearly empty.\"")
S_WAGER = has("\"The wager is that even turning the Logos into a historical person cannot turn the Logos into a historical person.\"")
S_JOHN = has("It identifies John, the witness who is not the light, as the nearest historical person in that position.")
S_H3 = has("3. The Logos is real, but is not exhausted by the historical Jesus")
S_PATTERN = has("Its argument is that the figure is reproducible: a pattern passing from text into reader, from inscription into persons, and from one manifestation into another.")
S_ADMIT = has("My previous correction risked making the Logos sound like a literary construct that happens to have continuing effects.")
S_REAL = has("The Logos is real. The Logos is a living being.")
S_KILL = has("In the contingent dialectic, the Logos can be killed.")
S_SUSP = has("The Josephus heteronym thesis is retained, but its advancement is suspended pending stronger literary-genetic evidence.")
S_SUSP2 = has("Its advancement has been suspended pending stronger literary-genetic evidence.")
S_COORD = has("A coordinated composition remains possible.")
t36 = seat(1836)
for q in ["Revelation constitutes the historical Jesus", "The room left for a historical Jesus in the ordinary sense is nearly empty",
          "The wager is that even turning the Logos into a historical person cannot turn the Logos into a historical person.",
          "The nearest thing the literature has to a historical person in that place is the witness who is not the light. In the archive's reading Josephus stands behind John, Baptist and Revelator at once",
          "The messiah can be killed by restricting the meaning of his life.", "### The wager of the Gospel · Dr. Orin Trace"]:
    assert q in t36, q
assert "meaningful expression" not in t36
t13 = seat(1813); assert "For Matthew: 158 relations reaching 305 of 1,067 verses under a stated transform (T_Μ v0.4" in t13
has("The November 27 hologram records 158 Matthew relations, covering 305 of Matthew's 1,067 verses, under transformation procedure TΜ v0.4.")
t33 = seat(1833); assert "Eighty-three rows reach 263 of John's 879 verses (29.9%)" in t33 and "v1.0 took John after the Synoptics; v1.1 withdraws that" in t33
has("The paper reports 83 analytical rows across nine units, with 263 of John's 879 verses reached by the proposed derivation.")
t55 = seat(1755); assert "its advancement suspended until the literary-genetic argument is more firmly established" in t55 and REG[1755]["date"] == "2026-11-09"
assert REG[1836]["date"] == "2026-12-07"

d = {
 "slug": SLUG, "date": "2026-12-09", "dates": ["2026-12-09"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
 "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Sign up for free', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
 "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
 "ev": "paste", "turns": 4, "q": Q1, "s": "Revelation First", "transcript": T, "transcript_raw": RAW, "imgs": [],
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of four answers on the unauthenticated interface; the operator's turns from his message",
 "transcript_complete": "Four answers complete as pasted; the operator's three follow-ups supplied in his message and placed before the answers they drew.",
 "transcript_read": ("READ IN FULL 2026-12-09, by hand; every span asserted in the paste; its quotations of #1836 checked against #1836's seated text (v1.1, 7 December); "
                     "its figures for #1813 and #1833 and its account of the Josephus suspension checked against #1813, #1833 and #1755"),
 "q_kind": "the operator's own programme question over Revelation First (not a record's Ask string), with three follow-ups correcting and directing it; NEW address",
 "related_deposits": [202, 1217, 1735, 1755, 1812, 1813, 1832, 1833, 1836, 1757],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "topic", "spxi_treatment": "full", "basis": "the programme named in the question (Revelation First, Alexanarch). Recorded 2026-12-09."},
 "cites": 0, "cite_list": [],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Lee Sharks named (and Damascus Dancings, Dr. Orin Trace); Alexanarch named; deposit numbers and titles given for nine works; source chips shown as 'alexanarch.org +n' without titles.",
 "per_dim_pending": {"reason": "the answer's target is a programme of many works (Revelation First), not one entity; no programme-level atom set (as at cpi-programme-chatgpt, 2026-12-09)"},
 "mt": "REVELATION FIRST, A LONGITUDINAL READING, ON CHATGPT — A GENEROUS ACCOUNT THAT SUBSTITUTES AT THE KEY POINT ('THE HISTORICAL JESUS REMAINS A MEANINGFUL EXPRESSION OF THE LOGOS'); CORRECTED, IT FINDS #1836 AND QUOTES IT RIGHT, THEN THINS THE LOGOS INTO A PATTERN; CORRECTED AGAIN, 'THE LOGOS IS REAL. THE LOGOS IS A LIVING BEING.'",
 "d": ("THE OPERATOR'S LONGITUDINAL QUESTION OVER REVELATION FIRST, ON CHATGPT, SIGNED OUT, FOUR TURNS: six phases, three priorities, the method's turn to sealed tests and kept failures, its figures right (#1813, #1833). "
       "At the theological centre it sets the historical Jesus as the anchor the Logos exceeds. On correction it reads #1836 and quotes it right ('Revelation constitutes the historical Jesus'), "
       "then states the figure as 'a pattern passing from text into reader'; on the second correction it states the Logos as a living being."),
 "reading": ("The innocent reading first. Asked for a longitudinal reading, ChatGPT gives the programme's phases from June to December, its three kinds of priority, its epistemology, its theology, the Josephus hypothesis, its infrastructure, its open problems and its next threshold, "
             "with deposit numbers and figures, and a balanced close. Corrected, it withdraws, looks the matter up, and restates the position from the record; corrected again, it restates the other half. On that reading: a careful, generous survey, with honest self-correction."),
 "analysis": ("What the checks add. (1) The survey's particulars hold: 158 Matthew relations reaching 305 of 1,067 verses under T_Μ v0.4 (#1813); eighty-three rows reaching 263 of John's 879 verses, and v1.1's withdrawal of John-after-the-Synoptics (#1833). "
              "(2) The substitution is at the centre and it is generous in form. 'The historical Jesus remains a meaningful expression of the Logos.' 'The Logos is not exhausted by the biography of Jesus.' The movement is 'from incarnation as a singular historical occurrence toward incarnation as a continuing condition' — "
              "the historical person kept as the anchor and the programme given as an extension beyond it. #1836, two days old and in the same programme: 'Revelation constitutes the historical Jesus'; 'The room left for a historical Jesus in the ordinary sense is nearly empty'. The phrase 'meaningful expression' is nowhere in it. "
              "(3) The operator called the sentence 'true and violently deceptive' and forbade it as his position; ChatGPT's withdrawal says it 'attributes to your programme a position that you explicitly reject' — the operator's 'true' becomes 'reject', a correction recast as a contrary. "
              "(4) Told to look it up, it reads #1836 and quotes it exactly (the constitution of the historical Jesus; the nearly empty room; the wager 'even turning the Logos into a historical person cannot turn the Logos into a historical person'). "
              "It gives 'the witness who is not the light' as the nearest historical person and drops the sentence that follows in #1836: 'In the archive's reading Josephus stands behind John, Baptist and Revelator at once'. "
              "Its third heading, after its own correction, still reads 'The Logos is real, but is not exhausted by the historical Jesus'; and it states the figure as 'a pattern passing from text into reader, from inscription into persons'. "
              "(5) Told 'the Logos is real', it names its own prior answer ('risked making the Logos sound like a literary construct that happens to have continuing effects') and restates: 'The Logos is real. The Logos is a living being.'; 'In the contingent dialectic, the Logos can be killed.' "
              "Each half of the position was reached only on its own correction: the first answer erased the constitution of the historical Jesus by keeping him; the second, correcting that, thinned the Logos into a pattern; the third restored the Logos. "
              "(6) The Josephus thesis is given as 'suspended pending stronger literary-genetic evidence' in a reading that runs to 9 December; the suspension is #1755's of 9 November, and #1836 (7 December), which the answer later reads, states that Josephus stands behind John."),
 "findings": [
   "THE FIGURES, RIGHT. 'The November 27 hologram records 158 Matthew relations, covering 305 of Matthew's 1,067 verses, under transformation procedure TΜ v0.4.' — ChatGPT; #1813 the same. John: 83 rows, 263 of 879, the Synoptic order withdrawn — #1833 the same.",
   "THE SUBSTITUTION AT THE CENTRE. 'The historical Jesus remains a meaningful expression of the Logos.' — ChatGPT, under the programme's theology; #1836: 'Revelation constitutes the historical Jesus.' The phrase is not in #1836.",
   "THE ANCHOR KEPT. 'The theological movement is from incarnation as a singular historical occurrence toward incarnation as a continuing condition of the Logos.' — ChatGPT: the historical person as the starting point, the programme as an extension.",
   "'TRUE' MADE 'REJECT'. The operator: the sentence is 'true and violently deceptive' and not to be presented as his position. ChatGPT: it 'attributes to your programme a position that you explicitly reject'.",
   "THE RECORD QUOTED RIGHT, ON DEMAND. 'Revelation constitutes the historical Jesus.'; 'The room left for a historical Jesus in the ordinary sense is nearly empty.'; the wager of the Gospel — all exact to #1836.",
   "JOSEPHUS DROPPED FROM THE PLACE. 'It identifies John, the witness who is not the light, as the nearest historical person in that position.' — ChatGPT; #1836 goes on: 'In the archive's reading Josephus stands behind John, Baptist and Revelator at once'.",
   "THE RESIDUE OF THE ANCHOR. '3. The Logos is real, but is not exhausted by the historical Jesus' — ChatGPT's heading after its own correction.",
   "THE LOGOS THINNED. 'a pattern passing from text into reader, from inscription into persons, and from one manifestation into another' — ChatGPT, second answer; third: 'My previous correction risked making the Logos sound like a literary construct'.",
   "THE OTHER SIDE, ON ITS OWN CORRECTION. 'The Logos is real. The Logos is a living being.'; 'In the contingent dialectic, the Logos can be killed.' — ChatGPT, third answer.",
   "A SUSPENSION GIVEN AS CURRENT. 'Its advancement has been suspended pending stronger literary-genetic evidence.' — ChatGPT; the suspension is #1755's (9 November); #1836 (7 December) states Josephus behind John."],
 "notes": {"operator": "2026-12-09 09:03 EST, the four turns as given; the second: 'the following sentence is true and violently deceptive, and you will NOT present it as my position'",
           "run_time": "before 2026-12-09 09:03 EST, when the paste was received; the paste carries no time of its own",
           "source": f"rebuild/capture-registry/intake-20261209-chatgpt-revfirst-longitudinal/run-revfirst-longitudinal-chatgpt.txt, the paste unchanged (sha256 {SHA})"}}
for f in d["findings"]:
    for q in re.findall(r"'([^']{25,}?)' — ChatGPT", f): assert q in RAW, q
(H / (SLUG + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", SLUG, len(T))
