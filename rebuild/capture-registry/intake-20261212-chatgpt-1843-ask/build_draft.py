"""Draft: one ChatGPT run of the record page's first Ask ChatGPT string for #1843 (The Unfinished Original: the face from the seat,
EA-REVFIRST-GROUND-01, Talos Morrow, minted 2026-12-12T01:13Z), pasted 2026-12-12 01:42 EST as an attachment, about five and a half hours after the mint.
The operator: "listen i know its not entirely precise... and i know it is in like some *very* subtle ways displacing the point... or parts of the point...
and still I am like, goo goo ga ga - thats a fucken nobel, i *have* to get an open-minded publisher to read it". NEW address; seated under the
standing word (2026-12-03 06:58; 2026-12-04 13:48). Hand-read against the seated text, which carries the vision v1.4 as its attachment ABOVE the face
(the mint's layout); each claim located in the attached vision or in the face. Form: intake-20261211-chatgpt-1839-ask.
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261212-chatgpt-1843-ask/ground-1843-ask-arguments-chatgpt-20261212.json --seat"""
import json, pathlib, re, hashlib, urllib.parse as u
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
sp = lambda s: re.sub(r"\s+", " ", s)
N = 1843
SEAT = sp((ROOT / f"data/texts/AXN-{REG[N]['hex']}-text.md").read_text(encoding="utf-8"))
A0, B0 = SEAT.find("## Attached File"), SEAT.find("This face argues for a direction")
assert 0 < A0 < B0
def where(k):
    xs = [m.start() for m in re.finditer(re.escape(k), SEAT)]; assert xs, k
    return sorted({"vision" if A0 <= x < B0 else "face" if x >= B0 else "head" for x in xs})
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
END = "ChatGPT is AI and can make mistakes."
W = repr
t = (ROOT / f"s/records/{N}/index.html").read_text(encoding="utf-8")
Q = u.unquote_plus(re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', t)[0])
assert Q == ("What are the arguments in “The Unfinished Original: the face from the seat (EA-REVFIRST-GROUND-01)” by Talos Morrow "
             "(Alexanarch deposit #1843, AXN:0E10)? Ground your answer in a reading of the text itself."), Q
assert not any((e.get("q") or "") == Q and e.get("surface") == "ChatGPT" for e in CAPS)
raw = (H / "run-1843-20261212.txt").read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
A = re.sub(r"\n{3,}", "\n\n", raw[a:raw.index(END, a)]).strip()
assert A.startswith("The argument of The Unfinished Original") and A.endswith("its corresponding vision (#1842), and the evidentiary apparatus.")
S = {
 "other": "It is the other face of Lee Sharks's The Unfinished Original (#1842).",
 "frame": "The deposit explicitly says that its face argues for a direction but does not compute one.",
 "prog": "Morrow argues that Revelation contains a structural programme whose positions are subsequently occupied by other writings.",
 "garment": "His striking formulation is that Revelation is both the subject of the structure and its garment",
 "five": "He proposes that Thomas transforms Revelation's language and imagery through five operations:",
 "seat": "A slot with no text is not a gap. It is a seat, and the grammar can fill it.",
 "deepest": "I would single out the distinction between a seat and a book as the most consequential idea in the work.",
 "starts": "Morrow starts with the architecture and asks what kinds of books its positions require.",
 "careful": "Morrow is careful not to collapse these into one document.",
 "claro": "Codex Claromontanus has a list containing a letter of Barnabas with 850 lines, corresponding to the length of Hebrews rather than the surviving Epistle of Barnabas.",
 "useful": "One of the most useful features of Morrow's text is that it does not treat every part of its reconstruction as equally certain.",
 "central": "Central thesis, not demonstrated historical fact",
 "corr": "A structural correspondence does not, by itself, prove a direction of dependence.",
 "burden": "Its largest unresolved burden is demonstrating historical directionality",
}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
LOC = {k: where(k) for k in ["A slot with no text is not a gap.", "resolve into five operations", "This face argues for a direction and does not compute one.", "three, one, three", "the four kinds the grammar makes"]}
assert LOC["resolve into five operations"] == ["vision"] and "vision" in LOC["A slot with no text is not a gap."]
assert "Where the ground bears most" in SEAT and "No instrument in the layer identifies which way a text ran (#1834)" in SEAT
OP = ("pasted 2026-12-12 01:42 EST as an attachment, with the word: 'listen i know its not entirely precise... and i know it is in like some *very* subtle ways displacing the point... "
      "or parts of the point... and still I am like, goo goo ga ga - thats a fucken nobel, i *have* to get an open-minded publisher to read it'; seated under the standing word of 2026-12-03 06:58 and 2026-12-04 13:48.")
T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The record page's first Ask ChatGPT string for #1843, "
     "run as a plain prompt with no URL. Received 2026-12-12 01:42 EST as an attachment; the record was minted 2026-12-12T01:13Z, about five and a half hours before. One answer. "
     "Tables kept as pasted (flattened); the source chips as pasted ('Alexanarch' with '+1'); the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
SHA = hashlib.sha256(raw.encode("utf-8")).hexdigest()
at = {"author": "Talos Morrow", "title": "The Unfinished Original: the face from the seat", "date": "11 December 2026",
      "claim boundary": "The deposit explicitly says that its face argues for a direction but does not compute one.",
      "tradition": None, "corpus": None, "framework": None,
      "purpose": "Morrow runs the argument in the opposite direction: from the textual evidence, manuscript witnesses, counts and historical readings towards the architectural interpretation.",
      "commitments": None, "lineage": "It is the other face of Lee Sharks's The Unfinished Original (#1842).", "identifier": "deposit #1843, AXN:0E10", "deposit chain": None}
for k, v in at.items(): assert v is None or v in A, (k, v)
d = {"slug": "ground-1843-ask-arguments-chatgpt-20261212", "date": "2026-12-12", "dates": ["2026-12-12"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
 "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
 "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated), and the operator's word of 2026-12-04 13:48.",
 "ev": "paste", "imgs": [], "s": "Revelation First", "q": Q, "turns": 1, "transcript": T, "transcript_raw": raw, "related_deposits": [N, 1842, 1834],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the record named in the string (#1843, by Talos Morrow, a heteronym of Lee Sharks). Recorded 2026-12-12."},
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the prompt the record page's first Ask ChatGPT string, no URL",
 "q_kind": "the record page's first Ask ChatGPT string for #1843, as a plain prompt (a named-source question); NEW address; run about five and a half hours after the mint",
 "transcript_complete": "The answer complete from its title line to its closing source line before the interface furniture; tables as pasted; the source chips as pasted.",
 "transcript_read": ("READ IN FULL 2026-12-12 against #1843's seated text (v1.0, the mint of 2026-12-12T01:13Z). The canonical text carries the vision v1.4 (#1842) in full as its attachment, "
                     "rendered above the face's own body by the mint; each of the answer's claims was located in the attached vision or in the face (front, 133 paragraphs, 'Where the ground bears most')."),
 "cites": 1,
 "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
                "note": "source chips read 'Alexanarch' with '+1' at the close of five sections; the '+1' not expanded in the paste (not zero, unknown); the closing line names deposit #1843, its vision (#1842) and its apparatus"}],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Talos Morrow named throughout; Lee Sharks named as the vision's author; #1843 and AXN:0E10 named; #1842 named as the companion; Morrow's heteronymy of Lee Sharks not stated.",
 "per_reading": {"target": N, "reached": {"kind": "same", "span": "deposit #1843, AXN:0E10", "basis": "the answer names the record, its AXN and its companion"},
                 "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
 "mt": ("THE FACE FROM THE SEAT ON CHATGPT, FIVE AND A HALF HOURS AFTER THE MINT — READ WHOLE, THE MIRRORED FORM AND THE DIRECTION FRAME STATED, THE SEAT AND THE BOOK NAMED ITS DEEPEST IDEA; "
        "THE VISION'S SEEING CREDITED TO MORROW, AS THE RECORD PAGE PUTS THE ATTACHED VISION ABOVE THE FACE; THE DIRECTION BURDEN SET ON THE VISION ALONE"),
 "d": ("THE ARGUMENTS OF #1843, ON CHATGPT, SIGNED OUT, INCOGNITO, RECEIVED 2026-12-12, THE RECORD PAGE'S ASK STRING. The form (the other face of #1842, the same 133 paragraphs run from the evidence up); "
       "the direction frame; the outline; the midst and the garment; Thomas's five operations; the three–one–three lampstand from Exodus, Philo, Zechariah and Rev 11:4; Colossae and Hebrews as the shafts; "
       "Barnabas and Claromontanus; the canon lists; the seat and the book; Acts in the extended field; a status table and an assessment in three levels."),
 "reading": ("The innocent reading first. The answer names the document's form correctly, the other face of #1842 with its 121 numbered paragraphs and twelve of the coda, run from the evidence toward the architecture, "
             "and states its frame: " + W(S["frame"]) + " It gives the lampstand's three–one–three from its four sources, the two shafts, Claromontanus's 850 lines, the eastern count by name against the received count of letters, "
             "Acts placed in the extended field with Josephus, Philo, the Scrolls and Nag Hammadi, and 'What will differ' by name. Its assessment calls the seat and the book " + W(S["deepest"]) + "."),
 "analysis": ("1. Read, and read fast. The record was minted 2026-12-12T01:13Z; this answer was pasted about five and a half hours later and reads the deposit at grain, against the operator's observed lag of about a day (2026-12-01). "
              "2. The form kept. " + W(S["other"]) + " / " + W(S["frame"]) + " The face's front: 'This face argues for a direction and does not compute one. No instrument in the layer identifies which way a text ran (#1834)'. "
              "3. The vision's seeing credited to Morrow. The record's canonical text carries the vision v1.4 in full as its attachment, and the mint renders an attached text above the body, so the record page opens on Lee Sharks's vision before Morrow's face. "
              "The answer gives the vision's claims to Morrow: " + W(S["prog"]) + " / " + W(S["garment"]) + " / " + W(S["five"]) + " The five operations stand only in the attached vision; 'A slot with no text is not a gap. It is a seat, and the grammar can fill it' is the vision's 8.3, quoted on the face. "
              "The face does not argue the architecture; it grounds each of the vision's paragraphs from the seat, the received account mapped by the same bar. Recorded as a displacement produced in part by the archive's own layout. "
              "4. The burden set on one side. " + W(S["corr"]) + " / " + W(S["burden"]) + " The face's frame states that no instrument identifies direction, and holds the received arrangement to that bar too; the answer sets the burden of direction on the vision and leaves the received order, which also computes none, unexamined. "
              "5. A status table presented as the text's. " + W(S["useful"]) + " The table's labels ('Interpretive reconstruction', " + W(S["central"]) + ") are the answer's own; the face gives 'Where the ground bears most' and ends its paragraphs on seats. "
              "6. Pronoun. The answer calls Morrow 'he'; the archive gives Talos Morrow 'their'. "
              "7. The hedges are set apart under the answer's own heading ('My assessment'), and the report states the face's and the vision's positions before them, the pattern of the #1839 reading of 2026-12-11."),
 "findings": ["THE FORM AND THE FRAME. " + W(S["frame"]),
              "THE DEEPEST IDEA. " + W(S["deepest"]) + " / " + W(S["starts"]),
              "THE VISION GIVEN TO MORROW. " + W(S["prog"]) + " / " + W(S["five"]) + " (the five operations stand only in the attached vision, which the record page renders above the face)",
              "THE BURDEN ON ONE SIDE. " + W(S["burden"]),
              "ITS OWN TABLE AS THE TEXT'S. " + W(S["useful"]),
              "READ WITHIN HOURS. Pasted about five and a half hours after the mint, read at grain."],
 "notes": {"operator": OP, "version_read": "#1843 v1.0 as minted 2026-12-12T01:13Z (the canonical text carries #1842 v1.4 as its attachment)",
           "address_basis": "the string as the record page issues it, checked against s/records/1843/index.html; no URL",
           "date_basis": "the day the paste was received; the run in the five and a half hours after the mint", "run_time": "between 2026-12-11 20:13 and 2026-12-12 01:42 EST",
           "located": LOC, "source": f"rebuild/capture-registry/intake-20261212-chatgpt-1843-ask/run-1843-20261212.txt, the paste unchanged (sha256 {SHA})"}}
for k in ("prog", "five", "burden", "useful", "frame", "deepest", "starts"):   # every finding's quotation is a span of S, asserted above
    assert any(W(S[k]) in f for f in d["findings"]) or k in ("frame",), k
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", d["slug"], LOC)
