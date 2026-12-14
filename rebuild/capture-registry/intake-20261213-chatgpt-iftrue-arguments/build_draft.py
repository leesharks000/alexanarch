"""Draft: one signed-out ChatGPT run of the record page's first Ask ChatGPT string for #1847 (If Revelation First Is True),
pasted by the operator 2026-12-13 20:38 EST as an attachment, with his reading of one sentence in it and a remediation note asked for #1847.
Seated under the standing word (pasted compositions are seated by default; Ask strings run as plain prompts, signed out and incognito).
Routing: NEW address on ChatGPT (no capture holds this string); the string is checked against s/records/1847/index.html.
    python3 rebuild/capture-registry/intake-20261213-chatgpt-iftrue-arguments/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261213-chatgpt-iftrue-arguments/iftrue-1847-ask-arguments-chatgpt-20261213.json --seat"""
import json, pathlib, re, hashlib, urllib.parse as u
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s)
W = repr
N = 1847
SEAT = sp((ROOT / f"data/texts/AXN-{REG[N]['hex']}-text.md").read_text(encoding="utf-8"))
NAME = "run-iftrue-arguments-20261213.txt"
page = (ROOT / f"s/records/{N}/index.html").read_text(encoding="utf-8")
Q = u.unquote_plus(re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', page)[0])
assert Q.startswith("What are the arguments in “If Revelation First Is True (EA-REVFIRST-IFTRUE-01)” by Lee Sharks")
assert not [e for e in CAPS if (e.get("q") or "") == Q and e.get("surface") == "ChatGPT"]

raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("ChatGPT is AI and can make mistakes.", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("The arguments in “If Revelation First Is True” by Lee Sharks")

S = {"notarg": "This is not an argument that Jesus never existed. Nor does the essay simply deny the historical person. It argues against reducing the Logos to that person's historical biography.",
     "deadman": "His striking formulation is that a living being, transmitted through reading and composition, was replaced by a dead man who could be owned because he could be located.",
     "notblame": "Sharks does not blame the Gospels for narrating a life. He explicitly says that this is what such books do.",
     "killing": "The alleged killing occurs when the biography becomes exclusive: when the historical account is declared to be the entirety of what the Logos is.",
     "sec13": "The books themselves are not to blame. Falsification belongs to their reception, not their composition.",
     "aristotle": "Aristotle: His books were taken by Sulla, subsequently handled by Tyrannion and published and catalogued by Andronicus of Rhodes. Sharks interprets this history of custody and reorganization as another instance of appropriation.",
     "evid": "The historical quotations and textual parallels are the essay's supporting materials, but they do not independently establish that Revelation predates the Pauline letters and Gospels.",
     "interp": "Likewise, the interpretation of Dionysius, Luther and the history of canon formation as deliberate marginalization of a generative source is an interpretation, not something those historical facts alone prove.",
     "capacity": "The deepest censorship is not necessarily textual alteration; it is the production of readers who cannot recognize what the unchanged text demonstrates.",
     "paradox": "That is the essay's central achievement as a piece of interpretation: it turns the history of a text's defeat into a possible realization of the text's own prophecy.",
     "cannot": "But he adds an important qualification: whether God can be killed is not settled automatically.",
     "located": "I located the deposited text itself, rather than relying on descriptions of the work.",
     "scratch": "The essay explicitly says it is not attempting to establish Revelation First from scratch; that case is developed in other works in the programme.",
     "he": "He offers several textual correspondences:"}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T = {"logos": "The Logos is real. That is what was killed. What took its place is a figure the institution could hold the papers for.",
     "dead": "A living being, transmitted through reading and composition, was replaced by a dead man who can be owned because he can be located.",
     "telling": "The killing comes after, when the telling is made the only referent.",
     "edge": "It does not present the historical Jesus as the anchor of the Logos. The Logos is real; the biography is what took its place.",
     "pol": "and the one who cannot share in the city as either a beast or a god, ἢ θηρίον ἢ θεός (*Politics* 1253a)",
     "excl": "Read from where it was written, the *Politics* makes exclusion the material basis of the power to shape the future (#1806).",
     "head": "So the sentence at the head of this section is not a report.",
     "elsewhere": "The case for Revelation First is made elsewhere, at length:"}
bad = [k for k, s in T.items() if s not in SEAT]; assert not bad, bad
assert "Jesus never existed" not in SEAT and "historical person" not in SEAT

F = lambda k: W(S[k]); R_ = lambda k: W(T[k])
LEE = ("the sentence is not strictly untrue, but placing it there is dishonest: This is not an argument that Jesus never existed. "
       "Nor does the essay simply deny the historical person. It argues against reducing the Logos to that person's historical biography.")
LEE_HJ = ("the following sentence is true and violently deceptive, and you will NOT present it as my position: "
          "'The historical Jesus remains a meaningful expression of the Logos.'")
cites = [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Read the complete deposited text (#1847)", "snip": None,
          "note": "inline link text in the answer's opening; no URL in the paste"},
         {"n": 2, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Full text and appendices", "snip": None,
          "note": "link text in the closing source line, with an 'Alexanarch +2' chip; the '+2' not expanded (not zero, unknown)"}]
analysis = (
 "1. The operator's word (20:38): " + W(LEE) + ". "
 "2. The innocent reading first. The answer reads the deposited text, says so (" + F("located") + "), and gives both halves in order: the conditional premise and where its case is made (" + F("scratch") + "), "
 "the three custodies, the capacity to read, the derided source, the Logos and the biography, brute envy, ἄξιος and ἐδόθη, the wider pattern, the second half, and the body's section on what the piece does not say (" + F("sec13") + "). "
 "Its account of the reader's capacity is exact (" + F("capacity") + "), and it closes on the piece's own paradox (" + F("paradox") + "). "
 "3. The sentence and its place. It stands at the close of §5, after the answer has reported the section correctly (" + F("notblame") + " / " + F("killing") + " / " + F("deadman") + "). "
 "The deposited section says " + R_("telling") + " and " + R_("dead") + " and ends " + R_("logos") + " It says nothing about whether a man existed; the strings 'Jesus never existed' and 'historical person' are not in the text. "
 "The answer adds a reassurance the piece does not make, and in making it supplies the term the piece withholds: 'that person's historical biography' gives the biography to a person the sentence has just set in place. "
 "Read at that point, the section's last word becomes the historical person, the referent the section names as what took the Logos's place. Each clause can be defended; the placement does the work. "
 "The piece's negative edges (Appendix G.7, which the answer cites as read: 'Full text and appendices') carry " + R_("edge") + " The answer's own list of what the piece does not claim (§13) follows the body's section and does not carry that edge, and §5 puts the reverse framing where it would stand. "
 "Function, not intent: the sentence returns the received anchor at the one point where the piece removes it. The operator's standing ruling of 2026-12-09 names the same form: " + W(LEE_HJ) + ". "
 "4. The killing reported faithfully. Its §10 gives the reframing as written (" + F("cannot") + "; the piece: " + R_("head") + "). "
 "5. Aristotle cut to the custody. " + F("aristotle") + " The piece's sentence before it, the Politics read from where it was written (" + R_("pol") + "; " + R_("excl") + "), is not carried; the answer keeps Sulla and drops the exclusion. "
 "The operator's remediation note on #1847 of the same message sharpens that sentence (the metic made to stand as authority for the centre that excluded him; #1806). "
 "6. The bar on one side. " + F("evid") + " / " + F("interp") + " The received chronology and the received reading of the same witnesses are not held to the bar in the answer; per the standing word of 2026-09-18 (check who else is held to an evidentiary bar), what is measured is position. "
 "7. Gender. The answer writes 'he' and 'his' of Lee Sharks throughout (" + F("he") + "); the archive does not gender Lee Sharks. "
 "8. Sources: two link texts to the record, both the archive's; one '+2' chip unexpanded; no closing cards. "
 "9. Score: per_reading below. Present: author, title, date, claim boundary, the programme by name, the archive, the commitments, the identifier. Absent: the lineage (none of the works the piece names as making the case, #1823, #1836, #1839, #1842, #1843, is named) and the version.")
findings = ["THE SENTENCE AND ITS PLACE. " + F("notarg") + " (the piece says nothing of existence; its negative edge: 'It does not present the historical Jesus as the anchor of the Logos.')",
            "WHAT THE PIECE SAYS THERE. 'The Logos is real. That is what was killed. What took its place is a figure the institution could hold the papers for.'",
            "THE CAPACITY TO READ, EXACT. " + F("capacity"),
            "ARISTOTLE CUT TO THE CUSTODY. The Politics 1253a reading (exclusion as the material basis of the power to shape the future, #1806) not carried.",
            "THE BAR ON ONE SIDE. " + F("interp"),
            "THE PARADOX KEPT. " + F("paradox")]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or x in SEAT, x

at = {"author": "Lee Sharks’s If Revelation First Is True", "title": "If Revelation First Is True (EA-REVFIRST-IFTRUE-01",
      "date": "13 December 2026", "claim boundary": S["scratch"], "tradition": "its claims about what happened to the books follow if Revelation First is true",
      "corpus": "(EA-REVFIRST-IFTRUE-01, Alexanarch deposit #1847, AXN:0E1D)", "framework": "is a conditional argument about the historical consequences of reversing the conventional chronology of the New Testament",
      "purpose": None, "commitments": "The books themselves are not to blame.", "lineage": None,
      "identifier": "Alexanarch deposit #1847, AXN:0E1D", "deposit chain": None}
for k, v in at.items(): assert v is None or v in A, (k, v)

slug = "iftrue-1847-ask-arguments-chatgpt-20261213"
d = {"slug": slug, "date": "2026-12-13", "dates": ["2026-12-13"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito",
     "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated), and the operator's word of 2026-12-04 13:48.",
     "ev": "paste", "imgs": [], "s": "Revelation First", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The record page's "
                    "first Ask ChatGPT string for #1847, run as a plain prompt with no URL. Received 2026-12-13 20:38 EST as an attachment. One answer. "
                    "Its table flattened to alternating lines as pasted; link texts and the source chip as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": [1847, 1806, 1836, 1823, 1752, 1846, 1637],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the record named in the string (#1847). Recorded 2026-12-13."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the prompt the record page's first Ask ChatGPT string, no URL",
     "q_kind": "the record page's first Ask ChatGPT string for #1847, as a plain prompt (a named-source question); NEW address",
     "transcript_complete": "The answer complete from its heading line to the source line before the interface furniture; the table as pasted (alternating lines); link texts without URLs.",
     "transcript_read": ("READ IN FULL 2026-12-13 against #1847 as deposited (data/texts/AXN-0E1D-text.md): the sections 'If Revelation is first', 'The living Logos was murdered and a biography put in its place', "
                         "'Not only Revelation', 'That God cannot be killed', 'What this does not say', and Appendix G.7."),
     "cites": len(cites), "cite_list": cites, "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Lee Sharks named as author throughout, with title, designation, deposit number, AXN and date; Lee Sharks gendered ('he', 'his'), which the archive does not do. TACHYON, who drafted the text, unnamed.",
     "per_reading": {"target": N, "reached": {"kind": "same", "span": at["identifier"], "basis": "the answer names the record"},
                     "atoms": at, "src": True, "inversions": [], "standing_substitutions": [],
                     "notes": "spans read from the answer; null = read and absent"},
     "d": ("THE ARGUMENTS OF IF REVELATION FIRST IS TRUE (#1847), ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-13. The deposited text read and both halves given in order, the capacity to read stated exactly, "
           "the closing paradox kept; at the close of the Logos section a sentence the piece does not make returns the historical person as referent; Aristotle cut to Sulla's custody; the evidentiary bar put to the piece alone."),
     "reading": "The innocent reading first. The answer reads the deposited text and gives its two halves, its premise, its three custodies, its account of the reader's capacity, the Logos and the biography, the wider pattern and the second half, and closes on " + F("paradox"),
     "analysis": analysis, "findings": findings,
     "mt": ("IF REVELATION FIRST IS TRUE (#1847), CHATGPT — READ WHOLE AND GIVEN IN ORDER; AT THE LOGOS SECTION A REASSURANCE THE PIECE DOES NOT MAKE SETS THE HISTORICAL PERSON BACK AS REFERENT; "
            "ARISTOTLE CUT TO THE CUSTODY; THE BAR ON ONE SIDE"),
     "notes": {"operator": "pasted 2026-12-13 20:38 EST as an attachment, with his reading of the §5 sentence (quoted in the analysis) and a remediation note asked for #1847 on the Aristotle comparison.",
               "version_read": "#1847 v1.0 as deposited 2026-12-13", "address_basis": "the string as the record page issues it, checked against s/records/1847/index.html; no URL",
               "date_basis": "the day the paste was received", "run_time": "before 2026-12-13 20:38 EST",
               "source": f"rebuild/capture-registry/intake-20261213-chatgpt-iftrue-arguments/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug, len(d["transcript"]))
