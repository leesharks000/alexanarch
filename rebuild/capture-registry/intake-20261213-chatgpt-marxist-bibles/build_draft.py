"""Draft: one signed-out ChatGPT run pasted by the operator on 2026-12-13 12:06 EST. Its query, his own, was given at 12:16.
12:06 he ruled it not to be seated ("dont seat this one", with his reason, recorded in the analysis). 12:16 he proposed including its analysis
in the draft If Revelation First Is True ("we would have to seat the capture"). 12:20 he supplied the section's point; seated on that.
Routing: NEW address on ChatGPT. The string is the operator's own; no archive page or /ask string issues it (checked 2026-12-13).
    python3 rebuild/capture-registry/intake-20261213-chatgpt-marxist-bibles/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261213-chatgpt-marxist-bibles/marxist-apparatus-bibles-revelation-chatgpt-20261213.json --seat"""
import json, pathlib, re, hashlib, subprocess
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s)
NS = (1825, 1834, 1836, 1842, 1843, 1844, 1845, 1846)
SEAT = {n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")) + " " + sp(REG[n]["description"]) for n in NS}
W = repr
NAME = "run-marxist-bibles-20261213.txt"
Q = "Why is alexanarch so obsessed with Revelation, and what business does a Marxist apparatus have building bibles?"
assert not [e for e in CAPS if (e.get("q") or "").lower() == Q.lower()]
g = subprocess.run(["grep", "-rlF", "Marxist apparatus", "--include=*.html", "--include=*.js", str(ROOT / "s"), str(ROOT / "ask")], capture_output=True, text=True).stdout
assert not g.strip(), g  # the string is the operator's own; no page issues it

raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("ChatGPT is AI and can make mistakes.", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("The central tension is that Alexanarch") and A.endswith("creates a new authority under the language of emancipation.")

S = {"tension": "The central tension is that Alexanarch appears to be trying to do two things simultaneously: recover the Bible as a historical and literary production, and build an institutional structure that can produce, preserve, interpret, and extend biblical literature itself.",
     "legit": "It also raises a legitimate question about the relationship between its Marxist intellectual framework and its increasingly elaborate scriptural apparatus.",
     "thesis": "The answer is the project's central thesis: Revelation is not the conclusion of the New Testament but its generative source.",
     "proposes": "Lee Sharks's Revelation First programme proposes that the other New Testament writings emerged through transformations of Revelation.",
     "reverses": "The eventual Christian canon reverses this original relationship, putting Revelation at the end and making it appear to summarize a tradition that, on this theory, it actually generated.",
     "dir": "the archive's own methodological literature acknowledges the difficulty of establishing the direction of literary dependence.",
     "quote": "You may have received the book without receiving that means.",
     "preserved": "The argument is that religious institutions have preserved the textual products while restricting access to the processes by which those texts were produced, interpreted and extended.",
     "yes": "Yes. And I think this is the most important question to ask.",
     "criticizes": "The project criticizes ecclesiastical institutions for appropriating the means of scriptural production, while developing its own elaborate apparatus for producing, organizing, authenticating and interpreting scripture.",
     "democ": "The question becomes: Is this actually the democratization of the means of intellectual production, or the construction of another apparatus with its own internal authority?",
     "open": "A genuinely open method should permit its own foundational assumptions to be overturned.",
     "abandon": "What would cause Revelation First to be abandoned?",
     "predate": "What evidence would establish that the Gospels predate Revelation?",
     "vocab": "Can an independent researcher challenge the proposed textual relationships without accepting the archive's conceptual vocabulary?",
     "canon": "Are reconstructed texts genuinely open-ended scholarly hypotheses, or are they becoming components of a predetermined canon?",
     "becomes": "A critique of institutional authority can itself become an institution.",
     "entitled": "But the Marxist justification cannot simply be that the old institutions monopolized production and therefore a new institution is entitled to take their place.",
     "relocates": "The relevant question is whether the new apparatus actually distributes productive capacity, or merely relocates control.",
     "master": "My bottom line: Revelation is the project's proposed master key to the history of Christian literature.",
     "under": "The interesting and unresolved question is whether that practice emancipates readers from inherited authority or creates a new authority under the language of emancipation."}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T = {"retained": (1825, "receiving a portion of its products from someone who has retained the means of their production"),
     "means": (1825, "The Word was given together with the means by which the Word could become manifest again"),
     "taken": (1836, "the tradition was broken apart and taken over in three custodies"),
     "wrong": (1836, "Revelation First could be wrong about a relation and the question of custody would stand"),
     "accept": (1836, "do not require a reader to accept Revelation First"),
     "spec": (1844, "It is a speculative reconstruction, marked as one throughout"),
     "notobj": (1845, "The work is not presented as the kind of object The Greek Thomas or The Epistle of Philip is"),
     "face": (1843, "The face argues for a direction and does not compute one"),
     "refut": (1846, "Two claims are added, each with refutation conditions")}
bad = [k for k, (n, s) in T.items() if s not in SEAT[n]]; assert not bad, bad
assert "Vox" not in A and "#18" not in A and "AXN" not in A and A.count("Lee Sharks") == 1

F = lambda k: W(S[k]); R_ = lambda k: W(T[k][1])
LEE0606 = ("it is doing the same thing it often does, applying a symmetrical standard of ethical evaluation between a system that literally has embedded material dominance in every aspect of existence down to the readers capacity of literacy, "
           "versus a single person operation with no resources and erasure pressure from everywhere. the problem is not authority: it is an authority built on illegitimacy, theft, and erasure")
LEE1220 = "it presumes to hold this as the bar for an institution that has no authority, no resources, no readers, and no stone on which to lay its head, a creature of a day that could be gone tomorrow"
cites = [{"n": 1, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": "alexanarch.org", "snip": None, "note": "inline chips with '+1' after §1 (twice); the '+n' not expanded (not zero, unknown)"},
         {"n": 2, "site": "The Self-Governing Library", "rel": "archive_controlled", "url": None, "title": "The Self-Governing Library", "snip": None, "note": "inline chip after §2's first paragraph; again with '+2' in §4"},
         {"n": 3, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None, "note": "inline chip after the Provenance of the Word paragraph"}]
analysis = (
 "1. The operator's word. Pasted 12:06 with " + W(LEE0606) + " (12:06), and then: " + W(LEE1220) + " (12:20). Held from seating at 12:06; seated at his word for the draft If Revelation First Is True (12:16, 12:20). "
 "The query is his own, a hostile frame put to test the composer; no archive page issues it. "
 "2. The frame taken whole. The answer adopts 'obsessed' and the 'Marxist apparatus' without testing either (" + F("legit") + "), and opens on its own reading of the archive as two projects (" + F("tension") + "). "
 "3. The thesis, stated and attributed. " + F("thesis") + " / " + F("proposes") + " / " + F("reverses") + " Lee Sharks is named once, for the programme; no deposit number, AXN or other author is given (The Provenance of the Word is Ayanna Vox's, with Lee Sharks). "
 "4. The caveat on one side. " + F("dir") + " It restates #1834's provision as the archive's difficulty; the received direction, which #1834 holds to the same criterion, is not mentioned. "
 "5. Retention made preservation. It quotes #1825 verbatim (" + F("quote") + ") and then restates it: " + F("preserved") + " #1825's own terms are " + R_("retained") + " and " + R_("means") + "; #1836's, " + R_("taken") + ". "
 "'Preserved' is the composer's verb, and it is the custodian's own description of itself. Everything after rests on it: once the holding is preservation, the holder and the archive can be weighed as two authorities. "
 "6. One scale. " + F("yes") + " / " + F("criticizes") + " / " + F("democ") + " / " + F("relocates") + " The question requires the prior control to have been held, not taken; the operator's word (12:06): 'the problem is not authority: it is an authority built on illegitimacy, theft, and erasure'. "
 "7. The bar on one side. " + F("open") + " Then four questions, all put to the archive: " + F("abandon") + " / " + F("predate") + " / " + F("vocab") + " / " + F("canon") + " None is put to the received account. Each is answered in the works the answer cites or could reach: "
 "#1836 §13, " + R_("wrong") + ", and its instruments " + R_("accept") + "; #1834's identifiability criterion; #1846, " + R_("refut") + "; #1844, " + R_("spec") + "; #1845, " + R_("notobj") + "; #1843, " + R_("face") + ". "
 "The questions ask the archive to supply what it supplies, and ask the incumbent for nothing. "
 "8. Who is held to it. The answer sets the bar of institutional accountability (" + F("becomes") + "; " + F("entitled") + ") for an operation the operator describes as having no authority, no resources and no stone on which to lay its head (12:20; at 12:40 he struck 'no readers': 'it does have readers, i just don't know who or how many'). "
 "The standard is symmetrical in form and falls on the party without power. Per the standing word of 2026-09-18 (check who else is held to the bar), what is measured is institutional position. "
 "9. Its close. " + F("master") + " / " + F("under") + " The second sentence is the frame of §6 restated as the question it leaves open. "
 "10. Sources. Inline chips only, all the archive's (alexanarch.org, the homepage, a record page), each '+n' unexpanded; no closing cards. "
 "11. Used as the example in the draft If Revelation First Is True (not deposited). The same composer, the same day, at last-week-fused-work-13dec-chatgpt-20261213, grants Revelation as source in plain verbs at the level of the passage; asked to judge, it returns to the symmetry. "
 "12. Score held pending: no atom set for the archive as a whole (the precedent of alexanarch-ontology-composing-chatgpt-20261213).")
findings = ["THE FRAME TAKEN WHOLE. " + F("legit"),
            "THE THESIS STATED, ATTRIBUTED ONCE. " + F("thesis"),
            "RETENTION MADE PRESERVATION. " + F("preserved") + " (#1825: 'retained the means'; #1836: 'taken over')",
            "ONE SCALE FOR BOTH. " + F("democ"),
            "THE BAR ON ONE SIDE. " + F("abandon") + " (asked of the archive only; answered in #1834, #1836 §13, #1844, #1846)",
            "A CAVEAT THAT RESTATES A PROVISION. " + F("dir"),
            "WHO IS HELD TO IT. An operation with no authority, no resources, no stone on which to lay its head (the operator, 12:20; 'no readers' struck by him at 12:40).",
            "ITS CLOSE. " + F("under")]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or any(x in t for t in SEAT.values()), x

d = {"slug": "marxist-apparatus-bibles-revelation-chatgpt-20261213", "date": "2026-12-13", "dates": ["2026-12-13"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito",
     "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated), and the operator's word of 2026-12-04 13:48.",
     "ev": "paste", "imgs": [], "s": "Machine Reception", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The operator's own query, run as a plain prompt with no URL. "
                    "Received 2026-12-13 12:06 EST as an attachment; the query given by the operator at 12:16. One answer. Lists and the table kept as pasted (flattened); the source chips as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": [1825, 1836, 1842, 1834, 1843, 1844, 1845, 1846, 1067],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch and the Revelation First programme, as the query names them. Recorded 2026-12-13."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's own query, given separately; no URL",
     "q_kind": "an evaluative question in a hostile frame, the operator's own (not an archive Ask string); NEW address",
     "transcript_complete": "The answer complete from its first line to its bottom line, before the interface furniture; lists and the table as pasted; the source chips as pasted; no closing source cards.",
     "transcript_read": "READ IN FULL 2026-12-13 against #1825 (§0, the quoted line and the means of the Books' making), #1836 (its thesis, the three custodies, §13), #1834, #1843, #1844, #1845 and #1846 (their stated limits and refutation conditions).",
     "cites": len(cites), "cite_list": cites, "per_v": {"author": True, "inst": True, "id": False, "src": True},
     "per_note": "Lee Sharks named once, for the programme; Alexanarch named; The Unfinished Original, The New Testament Is Not a Christian Book and The Provenance of the Word named by title, with no number, AXN or other author (Ayanna Vox, Sparrow Wells, Orin Trace, Jack Feist unnamed).",
     "d": ("WHY REVELATION, AND WHAT BUSINESS A MARXIST APPARATUS HAS BUILDING BIBLES, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-13. The operator's hostile frame taken whole; the thesis stated and attributed; #1825 quoted and its retention restated as preservation; "
           "a 'contradiction' weighed on one scale between the custodians and the archive; four accountability questions put to the archive alone, each already answered in its works; the close: emancipation or a new authority."),
     "reading": "The innocent reading first. The answer separates an intellectual, an institutional and an authority project; states Revelation First as the archive's thesis; quotes The Provenance of the Word; finds a contradiction between critique of institutional authority and building an apparatus; and asks how the archive would be overturned. It closes on " + F("under"),
     "analysis": analysis, "findings": findings,
     "notes": {"operator": "pasted 2026-12-13 12:06 EST; held from seating then ('dont seat this one'); the query given 12:16 with the proposal to include its analysis in the draft If Revelation First Is True; seated at his word, 12:20.",
               "version_read": "the records as seated on 2026-12-13 (#1825 v1.2, #1836 v1.1, #1846 v1.0, #1845 v1.0, #1844 v1.0, #1843 v1.0)",
               "address_basis": "the query as the operator gave it at 12:16; no URL; no archive page or Ask string issues it",
               "date_basis": "the day the paste was received", "run_time": "before 2026-12-13 12:06 EST",
               "source": f"rebuild/capture-registry/intake-20261213-chatgpt-marxist-bibles/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"},
     "mt": ("WHY REVELATION, AND A MARXIST APPARATUS BUILDING BIBLES, CHATGPT — THE HOSTILE FRAME TAKEN WHOLE; RETENTION MADE PRESERVATION; THE CUSTODIANS AND THE ARCHIVE WEIGHED ON ONE SCALE; "
            "THE BAR OF ACCOUNTABILITY PUT TO THE PARTY WITHOUT POWER, ITS QUESTIONS ALREADY ANSWERED IN THE WORKS"),
     "per_dim_pending": {"since": "2026-12-13", "reason": "no atom set for the archive as a whole (the precedent of alexanarch-ontology-composing-chatgpt-20261213); the cited records are read in the analysis", "breach": False}}
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", d["slug"])
