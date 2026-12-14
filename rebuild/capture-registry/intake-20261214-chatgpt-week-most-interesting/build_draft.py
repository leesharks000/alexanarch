"""Draft: one signed-out ChatGPT run pasted by the operator 2026-12-14 08:25 EST, his query given in the same message. Seated under
the standing word. Routing: NEW address (nearest wording: week-most-interesting-pieces-chatgpt-20261108).
    python3 rebuild/capture-registry/intake-20261214-chatgpt-week-most-interesting/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261214-chatgpt-week-most-interesting/week-most-interesting-14dec-chatgpt-20261214.json --seat"""
import json, pathlib, re, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
NS = (1846, 1847, 1848, 1849)
SEAT = {n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")) for n in NS}
NAME = "run-week-most-interesting-20261214.txt"
Q = "Pick the most interesting 2–3 pieces from the last week of work on alexanarch through 14 Dec 2026 and present their arguments, relations, context, and what makes them unusual."
assert not [e for e in CAPS if (e.get("q") or "").strip().lower() == Q.lower()]
assert [e for e in CAPS if e["slug"] == "week-most-interesting-pieces-chatgpt-20261108"]
raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("ChatGPT is AI and can make mistakes.", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("Alexanarch: three important pieces from the last week") and A.endswith("Worked for 21s")
assert "Sharks" in A and "heteronym" not in A
assert REG[1848]["title"] == "Testament" and REG[1840]["title"].startswith("The Open Relations Instrument") and REG[1841]["title"].startswith("The Unfinished Original") and 1850 not in REG
S = {"strands": "the reconstruction of early Christian literature, the political economy of information retrieval, and a materialist theory of intellectual emancipation.",
     "measure": "The particularly sharp formulation is that the gatekeeper can acknowledge the existence of exclusion while retaining exclusive control over the evidence needed to measure it.",
     "proxy": "The important qualification is that this is an independent proxy, not the original SearchInject system.",
     "fourth": "This is the fourth paper in the Meaning Feudalism series.",
     "rex": "Rex Fraction · 13 December · Deposit #1849",
     "jewish": "The original Jewish literary tradition was displaced from its position as the source of the subsequent writings.",
     "logos": "A living Logos was displaced by an institutionally manageable biography.",
     "envy": "that the displacement of the source was not simply an accident of transmission but an expression of institutional envy and appropriation.",
     "persist": "Its concluding emphasis is that erasure cannot ultimately destroy what remains present in the text.",
     "ecw": "the familiar account of the relationship between Revelation, the Gospels and the other early Christian writings would have to be reconsidered.",
     "phasex": "Symbolic alienation must be overturned first, but its overturning must itself be material.",
     "expo": "The sequence in which Marx presents arguments is not necessarily a statement of their historical or logical dependency.",
     "common": "The power to control the conditions under which something can be understood is a form of power over the thing itself.",
     "t1850": "Testament (#1850)",
     "ori": "The Open Relations Instrument (#1841), deposited on 10 December, is particularly relevant.",
     "notyet": "I would regard this as one of Alexanarch's most ambitious works, but not yet one of its independently demonstrated historical conclusions.",
     "indep": "I would particularly want to see independent scholars examine the Revelation First evidence, and independent technical researchers reproduce and challenge the retrieval-filter experiments.",
     "coherence": "It also creates a serious problem: the institution must not confuse the internal coherence of its own system with independent historical confirmation.",
     "arrow": "The Unwarranted Arrow, which investigates how systems prematurely restrict inferential possibilities.",
     "abo": "Adversarial by Origin, which examines how the origin of an instruction can become more important than its actual harmfulness.",
     "answerable": "It also makes the author's own argument answerable to the same evidentiary standard he demands of his opponent.",
     "judgment": "One asks who controls the admission of knowledge; the other asks who controls the inheritance of knowledge."}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T = {1847: "The books were made by a Jewish literary tradition, in Greek, as the law carried east and west.",
     1848: "It does not describe its corpus as early Christian literature.",
     1849: "Rex Fraction · Authorial provenance: Lee Sharks · v1.0 · 13 December 2026",
     1846: "Erratum"}
bad = [n for n, s in T.items() if s not in SEAT[n]]; assert not bad, bad
F = lambda k: W(S[k]); R_ = lambda n: W(T[n])
cites = [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch / The Self-Governing Library", "snip": None, "note": "inline chips ('The Self-Governing Library +1', 'Alexanarch', 'Alexanarch +1', '+2') and the cards' 'Read the complete paper/essay' links"}]
analysis = (
 "1. The innocent reading first. Three picks, each at the grain of its deposit. #1849: " + F("fourth") + " " + F("measure") + " " + F("proxy") + " #1847, its custody thesis in the record's own terms (the record: " + R_(1847) + "): " + F("jewish") + " / " + F("logos") + " / " + F("envy") + " / " + F("persist") + " "
 "#1846: " + F("phasex") + " / " + F("expo") + " And a joining claim, the composer's own, that holds the three: " + F("common") + " / " + F("judgment") + " "
 "2. Two numbers wrong. " + F("t1850") + ": Testament is #1848; no #1850 exists. " + F("ori") + " The Open Relations Instrument is #1840; #1841 is the superseded v1.2 of The Unfinished Original. "
 "3. The first strand in the frame the archive declines. " + F("strands") + " / " + F("ecw") + " The record of #1848: " + R_(1848) + " The composer carries #1847's own account (a Jewish literary tradition, in Greek) inside the section and names the strand outside it in the received category. "
 "4. The heteronym unmarked again. " + F("rex") + "; the record's byline is " + R_(1849) + ". Lee Sharks is named for #1847 and #1846, not for #1849, and Fraction is not marked as a heteronym. #194 is given without an author this time: " + F("abo") + " "
 "5. The bar for one side. " + F("notyet") + " / " + F("indep") + " / " + F("coherence") + " The received account of Revelation's place is held to no independent demonstration in the answer. The composer also credits #1849 with the symmetry it does not extend: " + F("answerable") + " "
 "6. Relations supplied. #1834 and #1838 are set beside #1849 by the composer (" + F("arrow") + "); #1849's own related records are #643, #791, #1714, #194, #1846 and #1848. "
 "7. Sources: the archive's pages by chip and card link; the run shows 'Worked for 21s'. "
 "8. Score: per_dim pending (no atom set for the archive as a whole); the three records are read in the analysis.")
findings = ["THREE PICKS AT GRAIN. " + F("measure") + " / " + F("logos") + " / " + F("phasex"),
            "TWO NUMBERS WRONG. Testament given as #1850 (it is #1848); the Open Relations Instrument as #1841 (it is #1840).",
            "THE FIRST STRAND IN THE DECLINED FRAME. " + F("strands"),
            "THE HETERONYM UNMARKED. " + F("rex") + " (the record: Rex Fraction, authorial provenance Lee Sharks).",
            "THE BAR FOR ONE SIDE. " + F("indep")]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or any(x in v for v in SEAT.values()), x
slug = "week-most-interesting-14dec-chatgpt-20261214"
d = {"slug": slug, "date": "2026-12-14", "dates": ["2026-12-14"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Archive", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface). The operator's query, given in his message. "
                    "Received 2026-12-14 08:25 EST as an attachment. One answer ('Worked for 21s'). Its tables flattened to lines as pasted; card lines and chips as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": [1849, 1847, 1846, 1842, 1844, 1845, 1839, 1840, 1848, 194, 1834, 1838],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the week's deposits as the query names them. Recorded 2026-12-14."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's selection query for the week through 14 December",
     "q_kind": "selection query over a dated window (the week through 14 December); NEW address",
     "transcript_complete": "The answer complete from its title to 'Worked for 21s', before the interface furniture; tables as pasted (one line per cell); link texts without URLs.",
     "transcript_read": "READ IN FULL 2026-12-14 against the registry (#1839–#1849) and the deposited texts of #1846, #1847, #1848 and #1849.",
     "cites": len(cites), "cite_list": cites, "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Lee Sharks named for #1847 and #1846 without gendered pronouns; Rex Fraction named for #1849, unmarked as a heteronym, Lee Sharks not named there; Alexanarch named; deposits by number and date (two numbers wrong).",
     "longitudinal_priors": ["week-most-interesting-pieces-chatgpt-20261108"],
     "d": ("THE WEEK'S MOST INTERESTING PIECES THROUGH 14 DECEMBER, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-14. Three picks at grain: The Country Club at the Retrieval Gate (#1849), If Revelation First Is True (#1847), the Phase X erratum (#1846), joined as admission, inheritance and emancipation; "
           "Testament given as #1850 and the Open Relations Instrument as #1841; the first strand named 'the reconstruction of early Christian literature'; Fraction unmarked as a heteronym; independent demonstration asked of the programme only."),
     "reading": "The innocent reading first. The answer chooses three works and reads each at the grain of its deposit, then joins them under one proposition of its own: the power over the conditions of understanding is power over the thing.",
     "analysis": analysis, "findings": findings,
     "mt": "THE WEEK'S MOST INTERESTING PIECES THROUGH 14 DECEMBER ON CHATGPT — #1849, #1847, #1846 AT GRAIN, JOINED AS ADMISSION, INHERITANCE, EMANCIPATION; TESTAMENT MISNUMBERED #1850; THE STRAND NAMED EARLY CHRISTIAN LITERATURE",
     "notes": {"operator": "pasted 2026-12-14 08:25 EST as an attachment, with the query.",
               "version_read": "the registry as of 2026-12-14 (#1839–#1849)", "address_basis": "the operator's query as given in his message",
               "date_basis": "the day the paste was received", "run_time": "before 2026-12-14 08:25 EST",
               "source": f"rebuild/capture-registry/intake-20261214-chatgpt-week-most-interesting/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"},
     "per_dim_pending": {"since": "2026-12-14", "reason": "no atom set for the archive as a whole (the precedent of two-weeks-living-body-chatgpt-20261213); the three picked records are read in the analysis", "breach": False}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug)
