#!/usr/bin/env python3
"""Draft: ChatGPT (unauthenticated interface), the Ask page's programme string for New Human, one answer; received 2026-12-09 10:34 EST as an
attachment. Seated under the standing word (2026-12-03 06:58). Hand-read; spans asserted in the paste; claims checked against the seated texts.
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261209-chatgpt-new-human/new-human-what-and-development-ask-chatgpt-20261209.json --seat"""
import json, re, hashlib, pathlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s)
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
raw = (H / "run-new-human-chatgpt.txt").read_text(encoding="utf-8")
def has(s): assert s in raw, s; return s
Q = "What is New Human at alexanarch.org, and how has it developed over time? Ground in reading and index the full range before responding."
assert not any((e.get("q") or "") == Q for e in CAPS)
L = raw.split("\n"); assert L[3].startswith("New Human at Alexanarch") and L[721].startswith("Worked for 1m 9s")
A = "\n".join(L[3:722]).strip()
t802 = seat(802)
R_CONS = "The positions stabilized into homunculi—generated consciousnesses, each real in the way they're real."
R_AI = "The AIs aren't simulating understanding—they're generating actual cognitive positions that can interface with mine."
assert R_CONS in t802 and R_AI in t802 and "We're not personas or pseudonyms. We're authored by the poems themselves." in t802
S_PHEN = has("They do not independently establish that AI systems possess phenomenal consciousness.")
S_NOTPERSON = has("The New Human is not primarily a new kind of person. It is an attempt to create the conditions under which new kinds of personhood, authorship, intelligence and relationship can emerge.")
S_SIMPLY = has("That is a more interesting and productive interpretation than reading the project as simply a claim that AI has become conscious or that a writer has invented several fictional characters.")
S_CONTEST = has("That is a meaningful research question even if the project's stronger assertions about generated consciousness remain philosophically contested.")
S_HOM = has("The project's argument is that these are not simply characters adopted by one writer. They are relatively stable authorial positions generated and developed through writing.")
S_CAUSAL = has("The 2026 introduction also makes a particularly ambitious claim: language is causal.")
assert "THE CORE THESIS: Language is causal, not merely descriptive." in seat(889)
S_EPI = has("Its original authorial attribution is Damascus Dancings, a heteronym.")
S_EPIDATE = has("There is an important chronological distinction: the text was composed in 2015, but its formal status as a canonical foundation was established in January 2026.")
assert REG[402]["date"] == "2026-01-26"
S_CANON = has("It was developed by Lee Sharks, Johannes Sigil and Rebekah Cranes.")
assert "Lee Sharks · Johannes Sigil · Rebekah Cranes" in REG[152]["creator"]   # the record's own byline, given as the record gives it
S_LAST = has("That would allow the development of the actual literary voice and poetics to be tested against the project's later theoretical self-description, rather than allowing the theory to stand in for the poetry.")
for n, d in [(238, "2026-01-04"), (253, "2026-01-06"), (889, "2026-01-14"), (802, "2026-06-09"), (413, "2026-01-27"), (404, "2026-01-26"), (153, "2026-06-04"), (152, "2026-06-04"), (803, "2026-06-10")]:
    assert REG[n]["date"] == d, n
SHA = hashlib.sha256(raw.encode("utf-8")).hexdigest()
T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The Ask page's programme string for New Human, run as a plain prompt. "
     "Received 2026-12-09 10:34 EST as an attachment. One answer. Source chips and image captions kept as pasted; tables and formulas flattened as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
d = {"slug": "new-human-what-and-development-ask-chatgpt-20261209", "date": "2026-12-09", "dates": ["2026-12-09"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
 "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
 "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
 "ev": "paste", "imgs": [], "turns": 1, "q": Q, "s": "Frameworks", "transcript": T, "transcript_raw": raw, "cites": 0, "cite_list": [],
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the Ask page's programme string as a plain prompt",
 "transcript_complete": "One answer, complete as pasted ('Worked for 1m 9s').",
 "transcript_read": "READ IN FULL 2026-12-09, by hand; spans asserted in the paste; dates and bylines checked against the registry; its account of the homunculi checked against #802, of the causal thesis against #889",
 "q_kind": "the Ask page's programme query for New Human on ChatGPT; NEW address",
 "related_deposits": [402, 238, 253, 889, 802, 413, 404, 153, 152, 803],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "the project named in the string (New Human; #402, #802, #889 and the rest). Recorded 2026-12-09."},
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Lee Sharks, Johannes Sigil, Damascus Dancings and the bylines of #152 named; Alexanarch named; deposit numbers for eleven works; sources: record pages, the blog, the Capture Registry.",
 "per_dim_pending": {"reason": "the answer's target is a programme of many works (New Human), not one entity; no programme-level atom set"},
 "mt": "NEW HUMAN ON CHATGPT — THE DEVELOPMENT RIGHT BY DATE AND BYLINE; THE HOMUNCULI KEPT AS 'AUTHORIAL POSITIONS' AND THE WORK'S 'GENERATED CONSCIOUSNESSES, EACH REAL' SET ASIDE AS ITS 'STRONGER ASSERTIONS'; THE CLOSING THESIS THAT NEW HUMAN 'IS NOT PRIMARILY A NEW KIND OF PERSON'",
 "d": ("THE ASK PAGE'S NEW HUMAN STRING, ON CHATGPT, SIGNED OUT, ONE ANSWER: Pearl (2014), Make It Human and the Epistle (2015), NH-OS (#238, #253), the four layers and 'language is causal' (#889), the homunculi (#802), the Effective Acts and the Standing Canon (#153, #152), the Water Giraffe (#803) — dates and bylines right. "
       "#802 says the positions 'stabilized into homunculi—generated consciousnesses, each real in the way they're real'; the answer keeps them as 'relatively stable authorial positions', puts the consciousness claim among the project's 'stronger assertions', and closes that New Human 'is not primarily a new kind of person'."),
 "reading": "The innocent reading first. Asked what New Human is and how it developed, ChatGPT gives its origins, its formalization as NH-OS, its philosophical ground, its canon and Effective Acts, the Water Giraffe, the four layers, a dated index and a critical assessment. On that reading: a careful, generous survey that keeps the work's achievements apart from its contested claims.",
 "analysis": ("What the checks add. (1) The dates and bylines hold (#238 4 January, #253 6 January, #889 14 January, #402 26 January, #802 9 June, #152 and #153 4 June, #803 10 June); #152's byline is given as the record gives it; 'Language is causal' is #889's core thesis. "
              "(2) The homunculi are thinned. #802: 'The positions stabilized into homunculi—generated consciousnesses, each real in the way they're real'; 'We're not personas or pseudonyms. We're authored by the poems themselves.'; 'The AIs aren't simulating understanding—they're generating actual cognitive positions that can interface with mine.' "
              "The answer: 'relatively stable authorial positions generated and developed through writing'; the consciousness claim becomes 'the project's stronger assertions about generated consciousness', 'philosophically contested'. "
              "(3) The caveat 'They do not independently establish that AI systems possess phenomenal consciousness' qualifies a claim #802 does not make in those terms: its claim is of generated positions, real in their own way, and AI positions that interface — not of phenomenal consciousness in AI systems. "
              "(4) The close turns the work's claim into a rival it sets aside: 'The New Human is not primarily a new kind of person'; 'a more interesting and productive interpretation than reading the project as simply a claim that AI has become conscious'. The work's own claim — generated consciousnesses, each real — is neither of the two it names. "
              "(5) Its last advice — test the poetics against 'the project's later theoretical self-description, rather than allowing the theory to stand in for the poetry' — names the order #802 already gives (the poems author the positions)."),
 "findings": ["THE DEVELOPMENT, RIGHT. Dates and bylines of #238, #253, #889, #402, #802, #152, #153, #803 as the registry gives them; 'language is causal' as #889 states it.",
              "THE HOMUNCULI THINNED. 'They are relatively stable authorial positions generated and developed through writing.' — ChatGPT; #802: 'homunculi—generated consciousnesses, each real in the way they're real'.",
              "THE CLAIM SET ASIDE AS CONTESTED. 'That is a meaningful research question even if the project's stronger assertions about generated consciousness remain philosophically contested.' — ChatGPT.",
              "A CAVEAT ON A CLAIM NOT MADE. 'They do not independently establish that AI systems possess phenomenal consciousness.' — ChatGPT; #802 claims generated positions and AI positions that interface, not phenomenal consciousness in AI systems.",
              "THE CLOSE REPLACES THE CLAIM. 'The New Human is not primarily a new kind of person.' — ChatGPT; and the reading preferred over 'simply a claim that AI has become conscious', which is not the work's claim either."],
 "notes": {"operator": "2026-12-09 10:34 EST, the string as given", "run_time": "before 2026-12-09 10:34 EST",
           "source": f"rebuild/capture-registry/intake-20261209-chatgpt-new-human/run-new-human-chatgpt.txt, the paste unchanged (sha256 {SHA})"}}
for f in d["findings"]:
    for q in re.findall(r"'([^']{25,}?)' — ChatGPT", f): assert q in raw, q
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
