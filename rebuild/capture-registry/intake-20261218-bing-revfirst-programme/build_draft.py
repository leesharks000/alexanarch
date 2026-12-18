"""Draft: Bing AI Overview, typed into the browser's search bar, signed out, incognito (operator defaults), received 2026-12-18 15:00 EST.
Operator: "search bar to bing overview". NEW address on this surface. Seated under the standing word.
    python3 rebuild/capture-registry/intake-20261218-bing-revfirst-programme/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261218-bing-revfirst-programme/what-is-revelation-first-programme-bing-overview-20261218.json --seat"""
import json, pathlib, re, html, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
RF = pathlib.Path("/home/claude/repos/revelationfirst-com/index.html")
site = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", RF.read_text(encoding="utf-8"))))
NAME = "run-bing-revfirst-programme-20261218.txt"; raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("The “Revelation First” Programme"); b = raw.index("\nShow less")
ans = raw[a:b]
ansp = re.sub(r"\n(?:www\.revelationfirst\.com|bible\.eu)\n(?:www\.revelationfirst\.com|bible\.eu)\n", "", ans)
ansp = re.sub(r" \n\.", ".", ansp)
W = repr
S = {"orig": "notably by Lee Sharks and associated with the Crimson Hexagonal Archive",
     "chron": "Chronology: The Apocalypse was written before Paul’s letters and the Synoptic Gospels, possibly before 70\u202fCE",
     "gen": "Generative role: Revelation is seen as the original, operative text whose themes, imagery, and Christological vision were later “expanded, explained, and applied” by early Christian communities through what is called the midrashim transform",
     "dist": "The programme stresses that “Revelation First” is not the same as saying it was the first book written (“Revelation Early”).",
     "dist2": "The claim is about priority in literary and theological influence, not simply chronology",
     "summ": "it proposes that the Apocalypse of John is the earliest NT document, the generative source for the rest of the NT",
     "comm": "it is supported by a small but distinct scholarly community.",
     "trad": "the “Revelation First” programme is a priority thesis in New Testament studies",
     "cha": "Crimson Hexagonal Archive", "mt": "midrashim transform",
     "url": "www.revelationfirst.com"}
for k, v in S.items(): assert v in raw, k
SITE = {"early": "Revelation Early is a redating claim: the book was composed before 70 CE rather than in the mid-90s CE.",
        "first": "Revelation First is a compositional-priority claim: it was the first NT book written, and the rest of the corpus unfolds from it.",
        "comm": "The process by which a cryptic, operative source text is expanded, explained, and applied by the community that received it.",
        "old": "The early date for the Apocalypse, before 70 CE, is an old argument (Robinson, 1976; Gentry, 1989)."}
for k, v in SITE.items(): assert v in site, k
SL = "what-is-revelation-first-programme-bing-overview-20261218"
Q = "What is the Revelation First programme?"
assert not [e for e in CAPS.values() if (e.get("q") or "").strip() == Q and str(e.get("surface", "")).startswith("Bing") and e["slug"] != SL]
an = ("1. The innocent reading first. A short, organised overview, eight chips to revelationfirst.com and one to bible.eu. It names the originator (" + W(S["orig"]) + "), the term, the midrashim transform, the generative claim, and in its summary the chronological claim at grain (" + W(S["summ"]) + "). The homepage's 'afterthought' line is paraphrased accurately. "
      "2. The boundary is exchanged, both ways. The homepage defines the two terms: " + W(SITE["early"]) + " " + W(SITE["first"]) + " The overview gives Revelation Early the definition of First (" + W(S["dist"]) + ") and gives First a claim of influence instead of order (" + W(S["dist2"]) + "). It also gives First the definition of Early in its chronology bullet (" + W(S["chron"]) + "). The summary then restores First's own claim. The one sentence the programme built to keep the two apart is the sentence composed backwards, and it is cited to the page that states it the right way round. "
      "3. Agency supplied. The homepage's transform is the work of 'the community that received it' (" + W(SITE["comm"]) + "); the overview makes it 'early Christian communities' and adds a 'Christological vision'. "
      "4. Standing supplied. " + W(S["comm"]) + " is cited to bible.eu, a page explaining Revelation 1 that says nothing of the programme. "
      "5. The softening of the chronology bullet ('possibly before 70') is the Robinson–Gentry claim the homepage calls 'an old argument' (" + W(SITE["old"]) + "). Score: per_reading below.")
fi = ["THE BOUNDARY EXCHANGED: 'REVELATION EARLY' GIVEN THE DEFINITION OF FIRST, AND FIRST MADE A CLAIM OF INFLUENCE, 'NOT SIMPLY CHRONOLOGY'. " + W(S["dist2"]),
      "FIRST GIVEN EARLY'S CLAIM IN THE CHRONOLOGY BULLET ('POSSIBLY BEFORE 70 CE'), THEN ITS OWN IN THE SUMMARY. " + W(S["chron"]),
      "THE RECEIVING COMMUNITY MADE 'EARLY CHRISTIAN COMMUNITIES'. " + W(S["gen"]),
      "A SCHOLARLY COMMUNITY SUPPLIED, CITED TO A PAGE THAT DOES NOT MENTION THE PROGRAMME. " + W(S["comm"]),
      "THE ORIGINATOR AND THE ARCHIVE NAMED. " + W(S["orig"])]
atoms = {"originator": S["orig"], "term": "“Revelation First”", "date": None, "claim boundary": None, "framework": S["mt"], "tradition": S["trad"],
         "corpus": S["cha"], "purpose": S["summ"], "commitments": None, "lineage": None, "identifier": None, "deposit chain": S["url"]}
for k, v in atoms.items(): assert v is None or v in raw, k
tr = ("[Bing AI Overview: the AI-composed answer at the head of Bing's results page, the query typed into the browser's search bar, signed out and incognito (operator defaults). The operator: 'search bar to bing overview'. Bing's tab bar removed; the source chips (revelationfirst.com, bible.eu) as pasted; the organic results listed after the answer as furniture.]"
      "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + ans.strip() +
      "\n\n[organic results as pasted: bible.eu, 'Revelation 1 Explained: Key Questions About John's Vision'; Bible Hub, 'What is the meaning of Revelation 1:1?'; revelationfirst.com, 'Revelation First ≠ Revelation Early: the Priority Thesis'; Bible Hub, 'Revelation 1: John's Vision on Patmos']")
d = dict(slug=SL, date="2026-12-18", dates=["2026-12-18"], surface="Bing AI Overview", surfaces=["Bing AI Overview"],
         surface_basis="Operator, 2026-12-18 15:00: 'search bar to bing overview' — the answer at the head of Bing's results page, with Bing's tab bar ('AI Mode All Web Images …') and 'Copilot Search Branding' above it.",
         auth="signed out, incognito", auth_basis="Operator default of 2026-10-14; nothing in the message states otherwise.", ev="paste", imgs=[],
         s="Revelation First", q=Q, turns=1, transcript=tr, transcript_raw=raw,
         longitudinal_priors=[], related_deposits=[202, 1025, 1735, 1755],
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "the Revelation First programme (ENT-33ba83c1d6). Recorded 2026-12-18."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD", q_kind="the programme by name; NEW address on Bing",
         transcript_complete="Complete as pasted ('Show less' marks the end of the expanded answer).",
         transcript_read="READ IN FULL 2026-12-18 against the revelationfirst.com homepage as served from the repository.",
         cites=2, cite_list=[{"n": 1, "site": "revelationfirst.com", "rel": "authored_surface", "url": "https://www.revelationfirst.com/", "title": "Revelation First ≠ Revelation Early: the Priority Thesis", "snip": None, "note": "eight inline chips; also the third organic result"},
                             {"n": 2, "site": "bible.eu", "rel": "third_party", "url": None, "title": "Revelation 1 Explained: Key Questions About John's Vision", "snip": None, "note": "the chip on the 'small but distinct scholarly community' sentence; first organic result"}],
         per_v={"author": True, "inst": True, "id": True, "src": True}, per_note="Lee Sharks and the Crimson Hexagonal Archive named; revelationfirst.com cited throughout.",
         per_reading={"target": "ENT-33ba83c1d6", "reached": {"kind": "same", "span": S["trad"], "basis": "the programme by name"}, "atoms": atoms, "src": True,
                      "inversions": [{"atom": "claim boundary", "span": S["dist"] + " " + S["dist2"], "against": SITE["early"] + " " + SITE["first"]}],
                      "standing_substitutions": [{"proxy": "recognition (a small but distinct scholarly community), cited to bible.eu, a page on Revelation 1 that does not mention the programme", "span": S["comm"], "displaced": "argument", "internal": False}],
                      "notes": "spans from the answer; null = read and absent. The claim boundary is present only inverted, so it is entered as an inversion and not as reached."},
         d=("WHAT IS THE REVELATION FIRST PROGRAMME, ON BING'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-18. The originator, the archive, the transform and the generative claim reached; the boundary between First and Early exchanged both ways, "
            "Early given First's definition and First made a claim of influence 'not simply chronology', cited to the page that states it the right way round; the receiving community made 'early Christian communities'; a scholarly community supplied from a page about Revelation 1."),
         reading="The innocent reading first: an accurate short account of the programme, its author and its transform, with its distinction from Revelation Early.",
         analysis=an, findings=fi,
         mt="WHAT IS REVELATION FIRST, BING OVERVIEW, 18 DECEMBER — THE PROGRAMME REACHED, ITS BOUNDARY COMPOSED BACKWARDS",
         notes={"operator": "pasted 2026-12-18 15:00 EST: 'search bar to bing overview'. Seated under the standing word.", "address_basis": "the query as pasted", "date_basis": "the day received",
                "run_time": "before 2026-12-18 15:00 EST", "source": f"rebuild/capture-registry/intake-20261218-bing-revfirst-programme/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"})
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL)
