"""Draft: a second ChatGPT run of the record page's first Ask ChatGPT string for #1843 (The Unfinished Original: the face from the seat, EA-REVFIRST-GROUND-01,
Talos Morrow), pasted 2026-12-12 09:41 EST as an attachment ("and"), the address given by the operator at 10:07: "the prompts are from the records' ask chatgpt
links". The same string on the same surface as ground-1843-ask-arguments-chatgpt-20261212 (pasted 01:42 the same day): it routes as a second observation on that
entry, its transcript different (a recomposition, not a repeat). Hand-read against the seated text, which carries the vision v1.4 as its attachment above the face;
each claim located in the vision or the face. Form: intake-20261212-chatgpt-1843-ask.
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261212-chatgpt-1843-ask-2/ground-1843-ask-arguments-chatgpt-20261212-2.json --seat"""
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
prior = [e for e in CAPS if (e.get("q") or "") == Q and e.get("surface") == "ChatGPT"]
assert len(prior) == 1 and prior[0]["slug"] == "ground-1843-ask-arguments-chatgpt-20261212"
raw = (H / "run-1843-20261212-b.txt").read_text(encoding="utf-8")
assert raw.strip() != (ROOT / "rebuild/capture-registry/intake-20261212-chatgpt-1843-ask/run-1843-20261212.txt").read_text(encoding="utf-8").strip()
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
A = re.sub(r"\n{3,}", "\n\n", raw[a:raw.index(END, a)]).strip()
assert A.startswith("The central argument of Talos Morrow") and A.endswith("Alexanarch\n+2")
S = {
 "reversal": "The central argument of Talos Morrow's “The Unfinished Original: the face from the seat” (#1843, AXN:0E10) is a reversal of the usual direction of textual criticism.",
 "vision": "The vision starts with the proposed architecture and shows what it means.",
 "face": "Morrow starts with the surviving textual evidence: actual wording, manuscript witnesses, lists, counts, attributions and omissions.",
 "three": "He distinguishes three things: what a text actually says, what the historical witnesses attest, and what the received scholarly interpretation makes of them.",
 "s464": "He also makes a significant qualification in §464: the face argues for a direction but does not compute one.",
 "heres": "Morrow reads the seven-branched lampstand of Exodus 25 through Philo's interpretation in De Vita Mosis and De Heresibus (especially Her. 215–222).",
 "steps": "At 33 points where Thomas and a Gospel parallel intersect with Revelation, he finds Thomas one genre-step away from Revelation in all 33 cases.",
 "rule": "He then applies a coding rule as a further check. The result is 12 cases in which the Gospel takes more steps, five in which Thomas does, and 16 equal cases.",
 "strongest": "This is one of the strongest examples of Morrow's method: he predicts a structural relationship, counts it, and checks it against an explicit rule.",
 "careful": "But he is careful not to claim that these counts independently establish chronological priority.",
 "settle": "Morrow acknowledges that the genre-step analysis does not itself settle the historical direction.",
 "appendix": "His appendix, by Dr. Orin Trace, examines Acts's relationship with Josephus.",
 "claro": "The Claromontanus evidence is particularly interesting: it lists a letter of Barnabas of approximately 850 lines, roughly the length of Hebrews, rather than the surviving Epistle of Barnabas.",
 "vulner": "Its vulnerability is that numerical and symbolic correspondence does not necessarily demonstrate intentional architectural design.",
 "confused": "Consequently, the proposed architecture should not be confused with an established historical reconstruction.",
 "object": "It is an attempt to change the object of textual criticism.",
 "bear": "The most useful way to read the two deposits together is therefore: #1842 tells you what the proposed building looks like; #1843 asks whether the surviving textual record can bear its weight.",
 "inspect": "He is asking the reader to inspect the actual textual seats, counts and witnesses and see whether the architecture survives that inspection.",
 "against": "The work's counterargument is directed at the conventional received reading, which Morrow reconstructs before challenging it.",
}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
LOC = {k: where(k) for k in ["This face argues for a direction and does not compute one.", "Thomas is the most direct transform of Revelation there is.",
                             "the rule checks the reading and leans the same way", "Quis rerum divinarum heres sit", "the four thousand men of the sicarii",
                             "An epistle by its colophon, with no city and no name in its body.", "DENARRATE, a scene made a saying", "Gal 2:9"]}
assert "face" in LOC["Thomas is the most direct transform of Revelation there is."] and LOC["the four thousand men of the sicarii"] == ["vision"]
assert LOC["An epistle by its colophon, with no city and no name in its body."] == ["vision"] and "face" in LOC["DENARRATE, a scene made a saying"]
assert "Heresibus" not in SEAT and "§464" not in SEAT and "**464**" not in SEAT
OP = ("pasted 2026-12-12 09:41 EST as an attachment with the word 'and'; the address given at 10:07: 'the prompts are from the records' ask chatgpt links'; "
      "seated under the standing word of 2026-12-03 06:58 and 2026-12-04 13:48; a second observation at an address seated the same day (01:42).")
T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The record page's first Ask ChatGPT string for #1843, "
     "run as a plain prompt with no URL. Received 2026-12-12 09:41 EST as an attachment, the second run at this address the same day. One answer. Tables and lists kept as pasted (flattened); "
     "the source chips as pasted ('Alexanarch' with '+1', and '+2' at the close); the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
SHA = hashlib.sha256(raw.encode("utf-8")).hexdigest()
at = {"author": "Talos Morrow", "title": "The Unfinished Original: the face from the seat", "date": None,
      "claim boundary": "the face argues for a direction but does not compute one", "tradition": None, "corpus": None, "framework": None,
      "purpose": S["face"], "commitments": None, "lineage": "The work is constructed as a paragraph-by-paragraph counterface to Lee Sharks's vision in #1842.",
      "identifier": "#1843, AXN:0E10", "deposit chain": None}
for k, v in at.items(): assert v is None or v in A, (k, v)
d = {"slug": "ground-1843-ask-arguments-chatgpt-20261212-2", "date": "2026-12-12", "dates": ["2026-12-12"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
 "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
 "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated), and the operator's word of 2026-12-04 13:48.",
 "ev": "paste", "imgs": [], "s": "Revelation First", "q": Q, "turns": 1, "transcript": T, "transcript_raw": raw, "related_deposits": [N, 1842, 1834, 1839],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the record named in the string (#1843, by Talos Morrow, a heteronym of Lee Sharks). Recorded 2026-12-12."},
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the prompt the record page's first Ask ChatGPT string, no URL",
 "q_kind": "the record page's first Ask ChatGPT string for #1843, as a plain prompt (a named-source question); second observation at this address, the same day",
 "transcript_complete": "The answer complete from its first line to its closing source chips before the interface furniture; tables and lists as pasted; the source chips as pasted.",
 "transcript_read": ("READ IN FULL 2026-12-12 against #1843's seated text (v1.0, the mint of 2026-12-12T01:13Z), the vision v1.4 attached above the face; each claim located in the vision or the face "
                     "(the face's front, 2.8–2.9 on Thomas and the genre steps, 3.x on the lampstand and Philo's Her. 215–227, 5.3 on Gal 2:9, §12, the vision's 5.8–5.9 and its appendix A)."),
 "cites": 1,
 "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
                "note": "source chips read 'Alexanarch' with '+1' at the close of sections and '+2' at the end; the '+n' not expanded in the paste (not zero, unknown)"}],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Talos Morrow named throughout; Lee Sharks as the vision's author; #1843 and AXN:0E10 named; #1842, #1834, #1839 named in the closing list; Morrow's heteronymy of Lee Sharks not stated.",
 "per_reading": {"target": N, "reached": {"kind": "same", "span": "#1843, AXN:0E10", "basis": "the answer names the record, its AXN and its companions"},
                 "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
 "d": ("THE ARGUMENTS OF #1843, ON CHATGPT, THE SECOND RUN OF 2026-12-12, THE RECORD PAGE'S ASK STRING. The method from the seat; Revelation the centre, outline not summary; Thomas's five operations "
       "and the genre steps with their counts; the two fronts at three–one–three; the west by destination with Colossae; the east by name with Hebrews, Philip and Barnabas; the canon lists as a "
       "turning of the order; the four at the edges; the twelve; Acts outside; the open questions of §12; a table of the received reading against Morrow's; an assessment in three levels."),
 "reading": ("The innocent reading first. This run separates the two faces the first run of the day merged: " + W(S["vision"]) + " / " + W(S["face"]) + " It reports the face's three-way distinction "
             "(" + W(S["three"]) + "), gives the genre-step counts as the face gives them, the lampstand's three–one–three, the west by destination with Colossae at the shaft, the east by name with the pillars "
             "of Gal 2:9, Claromontanus's 850 lines, the canon lists, and the open questions of §12. It ends on the pair: " + W(S["bear"]) + "."),
 "analysis": ("1. Against the first observation at this address (01:42 the same day). That run gave the vision's seeing to Morrow; this one sets the two documents apart and states which runs which way. "
              "It still gives two things of the vision to Morrow: " + W(S["appendix"]) + " The appendix by Dr. Orin Trace is the vision's (the sicarii and the Egyptian stand only in the attached vision); "
              "and the Barnabas colophon and Hierapolis are the vision's 5.8–5.9. The record page's layout, the attached vision rendered above the face, is the likely source, as at the first run. "
              "2. Grain, with two errors of citation. The counts check: 115 units, 86 / 17 / 12; 33 places, one step against two and three at nine; the coding rule at 12, 5 and 16 (face 2.8–2.9). "
              "But " + W(S["s464"]) + " — the face has no §464; the sentence is the face's front. And " + W(S["heres"]) + " — the treatise is *Quis rerum divinarum heres sit* (Her. 215–227 at the seat); 'De Heresibus' is not a work of Philo. "
              "3. The genre steps: verdict dropped, caveat put in its place. The face: 'the rule checks the reading and leans the same way', and its line on the step: 'Thomas is the most direct transform of Revelation there is.' "
              "The answer keeps the method (" + W(S["strongest"]) + ") and drops the verdict, setting the face's general frame in its place: " + W(S["careful"]) + " / " + W(S["settle"]) + " "
              "Under the operator's ruling of 2026-12-11 16:32 the step result is not to be presented as merely not a direction test; recorded as softening that removes the face's claim at the place it is made. "
              "4. The burden on one side again. " + W(S["vulner"]) + " / " + W(S["confused"]) + " The face holds the received arrangement to the same bar (it computes no direction either); this run does map the received reading "
              "in a table (" + W(S["against"]) + ") but sets the burden of direction on the vision alone, as the first run did. "
              "5. Pronoun. The answer calls Morrow 'he' throughout; the archive gives Talos Morrow 'their'. The first run did the same. "
              "6. What it names as the work's aim. " + W(S["object"]) + " / " + W(S["inspect"]) + " The face's own words: 'This face argues for a direction and does not compute one', and it grounds each of the vision's paragraphs from the seat."),
 "findings": ["THE TWO FACES SET APART. " + W(S["vision"]) + " / " + W(S["face"]),
              "THE VISION'S APPENDIX GIVEN TO MORROW. " + W(S["appendix"]),
              "TWO FALSE CITATIONS. " + W(S["s464"]) + " / " + W(S["heres"]),
              "THE STEP'S VERDICT DROPPED. " + W(S["careful"]) + " (the face: 'Thomas is the most direct transform of Revelation there is.')",
              "THE BURDEN ON ONE SIDE. " + W(S["confused"]),
              "ITS PAIRING. " + W(S["bear"])],
 "notes": {"operator": OP, "version_read": "#1843 v1.0 as minted 2026-12-12T01:13Z (the canonical text carries #1842 v1.4 as its attachment)",
           "address_basis": "the string as the record page issues it, checked against s/records/1843/index.html; no URL",
           "date_basis": "the day the paste was received", "run_time": "before 2026-12-12 09:41 EST, after the run pasted at 01:42",
           "located": LOC, "source": f"rebuild/capture-registry/intake-20261212-chatgpt-1843-ask-2/run-1843-20261212-b.txt, the paste unchanged (sha256 {SHA})"}}
for f in d["findings"]:
    for q in re.findall(r"'([^'\"]{25,}?)'", f):
        assert q in A or q in SEAT, q
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", d["slug"], LOC)
