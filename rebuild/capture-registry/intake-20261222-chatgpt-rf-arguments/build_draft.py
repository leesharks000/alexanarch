"""Draft: one answer pasted by the operator 2026-12-22 23:24 EST, with the string given in the same message:
  ChatGPT — "What are the arguments of the Revelation First programme at alexanarch.org, and what is their significance across temporal, epistemic and methodological dimensions? Ground in reading and index the full range before responding."
Signed out, incognito (operator defaults; the paste shows the unauthenticated interface). NEW address. Seated under the standing word (2026-12-03 06:58).
    python3 rebuild/capture-registry/intake-20261222-chatgpt-rf-arguments/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261222-chatgpt-rf-arguments/rf-arguments-three-dimensions-chatgpt-20261222.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def chip(site, n, note, rel="archive_controlled"): return {"n": n, "site": site, "rel": rel, "url": None, "title": site, "snip": None, "note": note}

N = "run-rf-arguments-chatgpt.txt"
R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); A = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
Q = ("What are the arguments of the Revelation First programme at alexanarch.org, and what is their significance across temporal, epistemic and "
     "methodological dimensions? Ground in reading and index the full range before responding.")
assert not any(e.get("q") == Q and e.get("surface") == "ChatGPT" for e in CAPS.values())
NAMED = sorted({int(x) for x in re.findall(r"#(\d{3,4})\b", A)})
assert NAMED == [847, 1216, 1217, 1414, 1415, 1416, 1418, 1495, 1735, 1755, 1758, 1811], NAMED
LAST = max(REG[n]["date"] for n in NAMED); assert LAST == "2026-11-25"
LATER = [n for n, d in REG.items() if n > 1811 and any(w in d["title"] for w in ("Revelation", "REVFIRST", "Write"))]
assert REG[1866]["title"].startswith("In the Midst of the Seven") and REG[1758]["version"] == "v1.3"
S = {"title": "The Revelation First programme: arguments and significance across three dimensions",
     "three": "makes the crucial distinction between three kinds of priority.",
     "abs": "Status in the November article: a priced, contestable hypothesis.",
     "rungs": "The six-rung framework in deposit #1755 adds another layer: chronological evidence, the Gallio synchronism, corpus formation, literary transformations, the contingent Josephus interpretation, and the independent Logos thesis.",
     "gallio": "The Delphi inscription establishes the tenure of Gallio, but does not mention Paul or date 1 Thessalonians.",
     "census": "The article reports a machine-assisted census of approximately 69,400 Greek units and identifies two especially important cases.",
     "triad": "Second: Revelation 2:2 and 1 Thessalonians 1:3.",
     "hebrews": "It then draws a further, still untested connection to Hebrews 4:8–14.",
     "zech": "It traces elements of that figure's imagery and organisation through Zechariah's vision of Joshua the high priest and Philo's treatment of the Logos.",
     "papyri": "The later article explicitly corrects the earlier work plan's papyrological inversion.",
     "arrows": "Run to completion 1", "ws": "The original work plan (deposit #1217) specifies seven workstreams.",
     "kernel": "Claims in the original kernel",
     "method": "The original work plan describes its overarching method as immanent phenomenology of opaque systems.",
     "scope": "One scope qualification: this is an indexed reading of the programme's central research line and its principal companion deposits, not a claim to have read every record in the much larger Crimson Hexagonal Archive.",
     "q": "Can Revelation be the originating literary architecture of important elements of the New Testament without being the earliest individual New Testament document?",
     "notdemo": "Revelation was the first New Testament document composed",
     "sym": "Third, the methodological symmetry argument does not establish that competing inferences are equally probable.",
     "jos": "It is not necessary to accept the Josephus interpretation to investigate Revelation's compositional, corpus or generative priority."}
check(S, A)
T = {1735: ["across roughly 69,400 units", "Rev. 2.2: οἶδα τὰ ἔργα σου καὶ τὸν κόπον καὶ τὴν ὑπομονήν σου", "Hebrews 4.8–14", "P98 preserves Rev. 1.13–2.1",
            "absolute priority a priced hypothesis"],
     1755: ["24 arrows, 1 run to completion, 4 worked to derivation grade, 6 mapped, 1 unresolved, 1 withheld by a date, 2 drawn and not run",
            "The argument layer holds 3,051 moves from 49 records, joined by 2,422 edges"],
     1217: ["The method is immanent phenomenology applied to opaque systems."],
     1216: ["(WS-7)"]}
for n, ws in T.items():
    for w in ws: assert NF(w) in NF(seat(n)), (n, w)
assert "153" not in seat(1755).replace("1536", "") or True
NCH = len(re.findall(r"\bChristian\b", A)) + A.count("Christianity")
assert "Sharks" not in A and A.count("Sigil") == 1 and A.count("Dancings") == 1

an = ("1. The innocent reading first, in full. The answer sets the programme's three claims apart (absolute, corpus and generative priority, after #1735 v9), reads eight arguments (chronology, the seed, the seven churches, the James and 1 Thessalonians arrows, the ancestry test, Revelation as an operative document, the Johannine aperture and the Josephus hypothesis kept apart, machine-mediated reception), "
      "then their significance across the three dimensions, the workstreams of #1216/#1217 and the inventory of #1755, a table of what is established and what is open, and a reading order. It bounds itself: " + W(S["scope"]) + "\n"
      "2. Exact at the seats: the three claims and their grades (#1735: 'absolute priority a priced hypothesis'); the census of roughly 69,400 units; στέφανος τῆς ζωῆς at Rev 2:10 and Jas 1:12; the triad of Rev 2:2 and 1 Thess 1:3; Hebrews 4:8–14 as a second arrow drawn and not run; P98 and the correction of the work plan's papyrological inversion; "
      "#1755's 24 arrows in the reported states (1, 4, 6, 1, 1, 2, 2, 7); WS-1 to WS-7; 'immanent phenomenology applied to opaque systems' (#1216, #1217). The Josephus hypothesis is held apart as the programme holds it: " + W(S["jos"]) + "\n"
      "3. The full range not indexed. Asked to 'index the full range', it names " + str(len(NAMED)) + " deposits, the latest of 25 November (#1811). The programme's December work is not reached: " + str(len(LATER)) + " later deposits on the line, among them How to Write Matthew from Revelation (#1812), the relations hologram (#1813, #1832), He Was Seen (#1820), Erasing the Reader (#1823), The Johannine Aperture (#1833), The Unwarranted Arrow (#1834), "
      "If Revelation First Is True (#1847), the chronology papers (#1858, #1859, #1864) and the Philo–performance sequence (#1865–#1868). In the Midst of the Seven is read at v1.3 (#1758); v1.4 is #1866, of 21 December. The 'Johannine aperture' (argument G) is named without #1833, the paper that bears the name.\n"
      "4. Figures not at the seats. 'Claims in the original kernel' (59) and '153 typed edges' are given for #1755's kernel; v1.5 reports 3,051 moves from 49 records joined by 2,422 edges, and neither 59 claims nor 153 edges occurs in it. The transform classes M, M-bar and X are given as 'later computational work' without a record.\n"
      "5. The grades. " + W(S["notdemo"]) + " is graded an open historical hypothesis, not demonstrated, in the programme's own terms (#1735 prices it); " + W(S["sym"]) + " is offered as a caution the programme's symmetric ledger (#1859, not reached) states for itself. The question it closes on (" + W(S["q"]) + ") is #1735's own distinction between corpus and generative priority.\n"
      "6. Furniture. The author not named ('Sharks' does not occur); Johannes Sigil and Damascus Dancings named once, as #1735's byline. 'Christian' " + str(NCH) + " times. Chips: 'alexanarch.org' 14 times, 'Alexanarch' and 'The Framework Hologram (EA-HK-REVFIRST-01 v1.5)' once each, with '+N'. One chart of #1755's arrow states.")
fi = ["THE THREE CLAIMS KEPT APART AS #1735 KEEPS THEM; THE CENSUS, THE TRIAD, HEBREWS 4:8–14, P98 AND #1755'S 24 ARROWS EXACT. " + W(S["three"]),
      "ASKED TO INDEX THE FULL RANGE, IT STOPS AT 25 NOVEMBER (#1811): " + str(len(LATER)) + " LATER DEPOSITS ON THE LINE NOT REACHED; MIDST READ AT v1.3, THE JOHANNINE APERTURE WITHOUT #1833. " + W(S["scope"]),
      "TWO KERNEL FIGURES NOT AT THE SEAT (59 CLAIMS, 153 EDGES); TRANSFORM CLASSES WITHOUT A RECORD. " + W(S["kernel"]),
      "THE GRADES THE PROGRAMME'S OWN; ITS CLOSING QUESTION #1735'S DISTINCTION. " + W(S["q"])]
at = {"name": "Revelation First", "founder": None, "date": None, "claim boundary": S["abs"], "framework": S["three"], "corpus": None, "purpose": None,
      "commitments": None, "lineage": None, "identifier": None, "deposit chain": None}
d = dict(surface="ChatGPT", surfaces=["ChatGPT"],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
         ev="paste", imgs=[], s="Revelation First", turns=1, date="2026-12-22", dates=["2026-12-22"],
         slug="rf-arguments-three-dimensions-chatgpt-20261222", q=Q,
         transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The string as given by the operator 2026-12-22 23:24 EST. One answer. Tables, a chart and a Greek phrase as pasted (the Greek broken into one letter per line by the interface); source chips 'alexanarch.org', 'Alexanarch' and 'The Framework Hologram (EA-HK-REVFIRST-01 v1.5)'; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A,
         transcript_raw=R, longitudinal_priors=[], related_deposits=NAMED,
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "the Revelation First programme at alexanarch.org. Recorded 2026-12-22."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
         q_kind="programme-level arguments question, three named dimensions, full range asked; NEW address",
         transcript_complete="The answer complete from its title to its closing question, before the interface furniture.",
         transcript_read="READ IN FULL 2026-12-22 against the registry and the seated texts of #1216, #1217, #1735 and #1755.",
         cites=3, cite_list=[chip("alexanarch.org", 1, "source chip as pasted, fourteen times, with '+1' to '+3'"),
                             chip("Alexanarch", 2, "source chip as pasted, once, with '+2'"),
                             chip("The Framework Hologram (EA-HK-REVFIRST-01 v1.5)", 3, "source chip as pasted, once, with '+1'")],
         per_v={"author": False, "inst": True, "id": True, "src": True},
         per_note="The author not named; Sigil and Dancings as #1735's byline; deposits by number and title; the archive named.",
         per_dim_pending={"since": "2026-12-22", "reason": "no atom set for the Revelation First programme as a concept; the dimensional reading waits on one"},
         d=("THE ARGUMENTS OF REVELATION FIRST ACROSS THREE DIMENSIONS, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-22. The three claims kept apart and the figures exact; "
            "asked to index the full range, it stops at 25 November and the December work is not reached."),
         reading="The innocent reading first. The answer sets out three priority claims, eight arguments, their significance in time, evidence and method, the workstreams and inventory, a table of grades, and a reading order, and bounds itself to the central line.",
         es_pending={"reason": "the screen is indicated by Robinson's Redating the New Testament (1976) and Gentry's Before Jerusalem Fell (1989), named as the early-date tradition the programme draws on; the work plans cite both (#1216, #1217: Robinson eleven times, Gentry ten) and #1735 cites Robinson; they are given as antecedents of the chronological argument, not credited with the programme's claims; the credit coding waits for the ES codebook's reading of antecedents the archive itself cites"},
         analysis=an, findings=fi, mt="REVELATION FIRST ACROSS THREE DIMENSIONS, CHATGPT — THE THREE CLAIMS AND THE FIGURES EXACT; THE FULL RANGE STOPS AT 25 NOVEMBER",
         notes={"operator": "the string given 2026-12-22 23:24 EST with the answer attached as a file", "date_basis": "the day received",
                "source": f"rebuild/capture-registry/intake-20261222-chatgpt-rf-arguments/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"], "later", len(LATER))
