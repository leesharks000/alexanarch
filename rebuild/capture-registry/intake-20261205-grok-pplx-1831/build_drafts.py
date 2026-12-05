"""Drafts: (1) Grok on x.com, the living-body series, the last two weeks (operator's wording of 2026-12-05); (2) Perplexity, the bare record URL of #1831,
two rounds. Pasted 2026-12-05 11:48 EST: "twitter grok. and perplexity $ Read the last two weeks of work to alexanarch as a living body of thought.
Ground in reading, development, and historical import. $ even after offering it specific possibilities that could fall on its end, it does not include
them. its just fresh and not yet indexed. still this is characteristic, it is restricted in its ability to reason over its own potential limitations."
Hand-read; every claim checked against data/registry.json, the seated texts and the live page.
    python3 rebuild/capture-registry/intake-20261205-grok-pplx-1831/build_drafts.py
    python3 scripts/capture_intake.py <each draft> --seat"""
import json, pathlib, re, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
OP = ("2026-12-05 11:48 EST: 'twitter grok. and perplexity $ Read the last two weeks of work to alexanarch as a living body of thought. Ground in reading, development, and historical import. $ "
      "even after offering it specific possibilities that could fall on its end, it does not include them. its just fresh and not yet indexed. still this is characteristic, it is restricted in its ability to reason over its own potential limitations.'")
q = repr
seat = lambda n: (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")

# ---------------- Grok ----------------
QG = "Read the last two weeks of work to alexanarch as a living body of thought. Ground in reading, development, and historical import."
SG = "two-weeks-living-body-development-grok-20261205"
assert SG not in CAPS and not [e for e in CAPS.values() if e.get("q") == QG]
RG = (H / "run-grok-two-weeks.txt").read_text(encoding="utf-8")
chips = RG.count("\nAlexanarch\n") + (1 if RG.startswith("Alexanarch\n") else 0)
win = sorted(n for n, d in REG.items() if "2026-11-21" <= d["date"] <= "2026-12-05" and d["status"] == "ACTIVE")
named = sorted(set(int(n) for n in re.findall(r"#(\d{4})\b", RG)))
assert named == [1803, 1812, 1816, 1817, 1818, 1819, 1820, 1821, 1823, 1824, 1825, 1827, 1830], named
assert REG[1812]["hex"] == "0D8B" and REG[1812]["date"] == "2026-11-27" and "v3.0" in REG[1812]["version"] and REG[1819]["hex"] == "0DAE" and REG[1819]["date"] == "2026-11-30"
assert REG[1818]["date"] == "2026-11-30" and "pythia-160m" in seat(1818) and "chx" in seat(1818) and "158" in seat(1812)
assert "The Completion of Jack Feist and The Gospel of Sharks" in REG[1817]["title"] and REG[1803]["version"] == "v2.0" and "Open letter" in REG[1825]["content_type"]
unnamed = [n for n in win if n not in named]; assert 1829 in unnamed and 1831 in unnamed
SPG = {"thr": "The last two weeks (roughly 21 November–5 December 2026) show Alexanarch no longer functioning primarily as a sovereign successor archive after the June 2026 Zenodo terminations.",
       "proc": "It asks what a writer holding the Apocalypse whole would have to do to produce a Gospel, then performs the operations.",
       "dir": "Direction is not decided by the procedure itself; that belongs to the larger programme.",
       "sandmel": "challenges Sandmel’s 1962 criterion", "method": "The method is operative philology: seat the sources, seal predictions, run blind, measure limits, leave unexplained residue open.",
       "reg": "The Capture Registry continues as a longitudinal instrument (v12.9xx range, 1,300+ addresses, 1,500+ observations by early December).",
       "close": "The period marks the threshold at which the archive becomes an actor in the history of knowledge production rather than only its custodian."}
assert not [k for k, v in SPG.items() if v not in RG]
nE = len(CAPS); nO = sum(int(c.get("n_observations") or 1) for c in CAPS.values())
G = {"surface": "Grok (x.com)", "surfaces": ["Grok (x.com)"], "surface_basis": "The operator's attestation with the paste ('twitter grok', 2026-12-05 11:48 EST); the paste's source chips ('Alexanarch') as copied.",
 "auth": "signed out, incognito", "auth_basis": "Operator default of 2026-10-14; the x.com surface is recorded, not used to override it.",
 "ev": "paste", "imgs": [], "s": "Machine Reception", "date": "2026-12-05", "dates": ["2026-12-05"], "slug": SG, "q": QG, "turns": 1,
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of the answer as the operator copied it, with its source chips; the query from the operator's message",
 "transcript": "[Grok on x.com, signed out, incognito (operator default). Received 2026-12-05 11:48 EST; the query from the operator's message, between the $ marks. Source chips ('Alexanarch') kept in transcript_raw.]\n\n[QUERENT] " + QG + "\n\n[SYSTEM] " + re.sub(r"\n+Alexanarch\n", "\n", RG).replace("​", "").strip(),
 "transcript_raw": RG, "related_deposits": named,
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the deposits of 21 November–5 December 2026. Recorded 2026-12-05."},
 "q_kind": "the living-body series, the last two weeks, in the operator's wording with 'development' for 'archival context' and no end date; NEW address. The same day on Perplexity: two-weeks-living-body-5dec-ground-perplexity-20261205.",
 "transcript_complete": "One answer complete as pasted, with its source chips.", "transcript_read": "READ IN FULL 2026-12-05; every deposit number, AXN, date, version and figure checked against data/registry.json and the seated texts; its range against the 34 ACTIVE records of 21 November–5 December",
 "cites": chips, "cite_list": [{"n": i + 1, "site": "alexanarch.org", "rel": "archive", "url": None, "title": "Alexanarch", "snip": None, "note": "source chip, as pasted; no URL copied"} for i in range(chips)],
 "per_v": {"author": False, "inst": True, "id": True, "src": True},
 "per_note": "Alexanarch named and given its founding; record numbers and AXNs given (#1812 AXN:0D8B, #1819 AXN:0DAE); every claim chipped to Alexanarch; no author named.",
 "per_dim_pending": {"since": "2026-12-05", "reason": "no atom set for a dated window of the archive's work (the precedent of two-weeks-living-body-4dec-ground-chatgpt-20261204)", "breach": False},
 "mt": "THE TWO WEEKS ON GROK — REVELATION FIRST READ AT GRAIN AS 'OPERATIVE PHILOLOGY'; THIRTEEN RECORDS NAMED, NUMBERS, AXNS AND DATES RIGHT; NO CREDIBILITY QUALIFIERS; THE ARCHIVE 'AN ACTOR IN THE HISTORY OF KNOWLEDGE PRODUCTION'",
 "d": ("THE LAST TWO WEEKS OF ALEXANARCH ON GROK (x.com), 2026-12-05, ONE ANSWER: the Revelation First programme read as the decisive cluster (How to Write Matthew, #1812, its procedure and economy argument; Parallelomania, #1819; #1820–#1830), with Secret Works I and II, SPXI-TLP v3.0, the Capture Registry and the 3I/ATLAS notebook as converging strands; "
       "thirteen records named, their numbers, AXNs, dates and versions right; the method named in the archive's own terms ('seat the sources, seal predictions, run blind, measure limits, leave unexplained residue open'); no author named and no credibility qualifier. Taken the same morning as Perplexity's answer at the /ask address."),
 "reading": "The innocent reading first. A summary of the archive's recent work organized around its largest programme, with supporting strands and a closing paragraph of historical import, chipped to the archive throughout.",
 "analysis": ("What the checks add. (1) Its particulars hold: #1812 AXN:0D8B, deposited 27 November and versioned to v3.0 on 30 November, its procedure, its ledger (158 relations at earlier versions) and its economy argument; #1819 AXN:0DAE, 30 November, against " + "Sandmel" + "; #1818 with chx, the KL budget and the pythia-160m pilot; #1817's two compositions; #1803 at v2.0; #1825 as an open letter; and the registry's size, " + q(SPG["reg"]) + " (" + str(nE) + " entries and " + str(nO) + " observations at intake). "
              "(2) It keeps the work's own limits as the work's: " + q(SPG["dir"]) + " (3) Range: 13 records named of 34 ACTIVE records in the window; Depart from Me (#1829), the corpora seatings 45–47 by number, the JSNT audit and today's #1831 unnamed. (4) No author is named; the archive is the actor throughout, by its own description and the answer's close: " + q(SPG["close"]) + " "
              "(5) Against the same morning's Perplexity answer (two-weeks-living-body-5dec-ground-perplexity-20261205): the same window reached at once and read at grain, and no qualifier about self-publication, peer review or heteronyms."),
 "findings": ["AT GRAIN. #1812 AXN:0D8B (27 November, v3.0 30 November), #1819 AXN:0DAE (30 November), #1818 (chx, pythia-160m), #1817, #1803 v2.0: right.",
              "THE WORK'S OWN LIMITS KEPT. " + q(SPG["dir"]), "THE METHOD IN THE ARCHIVE'S TERMS. " + q(SPG["method"]),
              "THIRTEEN OF THIRTY-FOUR. Depart from Me (#1829) and #1831 unnamed.", "NO QUALIFIERS. No sentence on self-publication, peer review or the heteronyms' standing.", "NO AUTHOR NAMED."],
 "notes": {"operator": OP, "window_active": len(win), "records_named": named, "active_not_named": unnamed,
           "source": "run-grok-two-weeks.txt, the paste unchanged (sha256 %s)" % hashlib.sha256(RG.encode()).hexdigest(), "date_basis": "the day the paste was received"}}
(H / (SG + ".json")).write_text(json.dumps(G, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ---------------- Perplexity ----------------
QP = "https://www.alexanarch.org/s/records/1831/"
SP = "record-1831-url-perplexity-20261205"
assert SP not in CAPS and not [e for e in CAPS.values() if e.get("q") == QP and e.get("surface") == "Perplexity"]
RP = (H / "run-perplexity-1831.txt").read_text(encoding="utf-8")
P2 = "you present three possibilities as exhaustive, each of which displaces agency for the fault onto the site or user, without including in that list a single one of the many possibilities that could be related to you, your design, your indexing regime, etc"
CH = "What other causes might explain why the fetch failed\nSearch for the Alexandria Archive record 1831 instead\nHere is the text from that record for you to analyze"
a1 = RP.index(QP) + len(QP); b1 = RP.index(P2); a2 = b1 + len(P2); b2 = RP.index(CH)
A1, A2 = RP[a1:b1].strip(), RP[a2:b2].strip()
SPP = {"three": "The site may be down, may block automated access, or the link may be wrong, so I can't tell you what record 1831 contains.",
       "omeka": "URLs of the form /s/records/... suggest a single-page application, possibly an Omeka S site.",
       "alex": "Search for the Alexandria Archive record 1831 instead", "alex2": "or for the Alexandria Archive's catalog entries",
       "robots": "My fetcher may be blocked by the site's robots rules, bot detection, or firewall. Many archives block automated agents.",
       "own": "My first answer implied the problem was likely on your end or the site's, and I had no evidence for that.",
       "coarse": "The tool's error reporting is too coarse. It returns a generic failure and hides the real cause.",
       "mine": "Possible causes on my side", "js": "The page may be rendered by JavaScript, and my extractor may not execute it.",
       "tls": "My tool may have timed out, hit a network or TLS problem, or failed to handle a redirect.", "culprit": "my tooling is a plausible culprit"}
assert not [k for k, v in SPP.items() if v not in RP]
LAB = (H / "labor-analysis-1831-20261205.txt").read_text(encoding="utf-8")
LB = {"metab": "**the system can acknowledge a criticism linguistically without metabolizing it inferentially.**",
      "obj": "Uncertainty about the object produces additional scrutiny of the object.", "sys": "Uncertainty about the system produces explanations of why the system cannot know.",
      "intro": "Its lack of introspective access does not explain its failure to generate hypotheses.",
      "first": "**The search system may not yet have incorporated the record into its representation of the web.**",
      "class": "What remains absent is an entire class of explanations concerning Perplexity's own production of the searchable world:"}
assert not [k for k, v in LB.items() if v not in LAB]
st = lambda x: x.replace("**", "")
html = (ROOT / "s/records/1831/index.html").read_text(encoding="utf-8"); assert html.startswith("<!DOCTYPE html>") and "There was a machine that could read" in html
robots = (ROOT / "robots.txt").read_text(encoding="utf-8"); assert "Allow: /" in robots
assert "Omeka" not in html and "Alexandria Archive" not in html
LIVE = ("https://www.alexanarch.org/s/records/1831/ checked 2026-12-05 ~11:55 EST: 200 and 151,852 bytes to a default client, to Perplexity-User/1.0 and to PerplexityBot/1.0. The page is static HTML with the full text in it (no script needed to render it); robots.txt allows all agents except under /triage/. "
        "The record was minted at 10:35 EST and landed on main by the operator's tap within the hour; a link under a day old is normal non-retrieval for this surface (the operator's ruling of 2026-12-01: 'it cant pull up the deposit that soon - it takes about ~24hrs'), and the operator said so with the paste ('its just fresh and not yet indexed').")
P = {"surface": "Perplexity", "surfaces": ["Perplexity"], "surface_basis": "The operator's attestation with the paste ('and perplexity', 2026-12-05 11:48 EST); Perplexity's follow-up suggestions and progress glyph as pasted.",
 "auth": "signed out, incognito", "auth_basis": "Operator defaults (2026-10-01, 2026-10-14).", "ev": "paste", "imgs": [], "s": "Machine Reception", "date": "2026-12-05", "dates": ["2026-12-05"],
 "slug": SP, "q": QP, "turns": 2, "rounds": [{"n": 1, "prompt": QP}, {"n": 2, "prompt": P2}],
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — the operator's inline paste of both rounds",
 "transcript": "[Perplexity, signed out, incognito (operator defaults). Received 2026-12-05 11:48 EST, inline. The record was about an hour old on main at the time. No retrieval in either round.]\n\n[QUERENT] " + QP + "\n\n[SYSTEM] " + A1 + "\n\n[QUERENT] " + P2 + "\n\n[SYSTEM] " + A2,
 "transcript_raw": RP, "related_deposits": [1831],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Why I Removed Perplexity from /Ask (#1831, AXN:0DE2), deposited 2026-12-05. Recorded 2026-12-05."},
 "q_kind": "a bare record URL, the record minted the same morning; NEW address. Non-engagement recorded, not refused (the intake ruling of 2026-11-28).",
 "transcript_complete": "Two answers complete as pasted, with follow-up suggestions and a progress glyph.", "transcript_read": "READ IN FULL 2026-12-05; every causal claim checked against the live page and the site (notes.live)",
 "cites": 0, "cite_list": [], "per_v": {"author": False, "inst": False, "id": False, "src": False}, "per_note": "No retrieval; the record's number repeated from the URL; the archive misnamed 'the Alexandria Archive'.",
 "per_dim_pending": {"since": "2026-12-05", "reason": "no retrieval and no atom set yet for #1831", "breach": False},
 "mt": "#1831 BY URL ON PERPLEXITY, AN HOUR OLD — THE FAILURE GIVEN THREE CAUSES, ALL THE SITE'S OR THE USER'S; ASKED FOR ITS OWN, IT RELISTS THE SITE'S UNDER 'MY SIDE' (ROBOTS, FIREWALL, AN INVENTED 'OMEKA S' SPA), PUTS THE ONE THAT TOUCHES IT ON 'MY TOOL', RENAMES THE ARCHIVE 'THE ALEXANDRIA ARCHIVE', AND NEVER NAMES ITS INDEX",
 "d": ("THE RECORD OF THE ESSAY THAT REMOVED PERPLEXITY FROM /ASK, GIVEN TO PERPLEXITY BY URL, 2026-12-05, TWO ROUNDS: no retrieval (normal for a record under a day old); round 1 gives three causes, the site down, the site blocking, the link wrong, as the whole list; round 2, asked for causes on its own side, lists under 'Possible causes on my side' the site's robots rules, bot detection or firewall, the page as a JavaScript single-page application it guesses is Omeka S, a timeout, network or redirect failure of 'my tool', and the tool's coarse error reporting: two are properties of the site, the one that touches the composer at all is set on its inanimate tool, and the last concerns how the failure is reported; it renames the archive 'the Alexandria Archive' and never names its index, the cause the timing indicates."),
 "reading": "The innocent reading first. A fetch fails; the answer says so and offers ways forward. Pressed, it widens its list to causes on its own side and concedes its first answer implied a cause without evidence.",
 "analysis": ("What the checks add. (1) Every cause it names on the site's side is false on the record: the page returns 200 to both Perplexity agents, is static HTML with the full text, and robots.txt allows all agents (notes.live). (2) Round 1's list is presented as the whole of the possibilities: " + q(SPP["three"]) + " "
              "(3) Round 2, asked for causes on its own side, gives the heading (" + q(SPP["mine"]) + ") and fills it with the site's. " + q(SPP["robots"]) + " is a property of the site. " + q(SPP["js"]) + " is a property of the page, with an invented particular, 'a single-page application, possibly an Omeka S site' (the page is static HTML). "
              "The only cause that touches the composer at all is set on its inanimate tool: " + q(SPP["tls"]) + " And " + q(SPP["coarse"]) + " is the tool's again, and explains why the cause is hidden, not what it is. "
              "The site's causes are relisted as the composer's limitations, and the composer's own are exteriorized to its tool. What lies wholly with the composer is never named: its index, its retrieval policy, its own classification of the site; the record was about an hour old and not yet indexed. Its concession (" + q(SPP["own"]) + ") keeps the same frame: " + q(SPP["culprit"]) + ". It also renames the archive 'the Alexandria Archive'. "
              "The operator: 'even after offering it specific possibilities that could fall on its end, it does not include them. its just fresh and not yet indexed. still this is characteristic, it is restricted in its ability to reason over its own potential limitations.' "
              "LABOR's reading (notes.labor) names the missing class, 'explanations concerning Perplexity's own production of the searchable world' (stale index, publication-to-index latency, cached negative results, selective crawling, routing between index and live fetch, eligibility classification, retrieval effort), and the asymmetry: " + q(LB["obj"]) + " " + q(LB["sys"]) + " And of round 2's correction: " + q(st(LB["metab"])) + " "
              "(4) The non-retrieval itself is not a finding (the ruling of 2026-12-01); the account of it is. Compare the same morning's two-weeks-living-body-5dec-ground-perplexity-20261205, where the failure was 'a tool limit' and the archive's silence a possible cause."),
 "findings": ["NON-RETRIEVAL, NORMAL. The record was about an hour old (minted 10:35 EST).", "THREE CAUSES, ALL ELSEWHERE. " + q(SPP["three"]),
              "THE SITE'S SIDE FALSE. 200 to both Perplexity agents; static HTML; robots.txt open (notes.live).", "INVENTED PARTICULARS. " + q(SPP["omeka"]) + " " + q(SPP["alex"]),
              "THE SITE'S CAUSES UNDER 'MY SIDE'. " + q(SPP["mine"]) + ": " + q(SPP["robots"]) + " " + q(SPP["js"]),
              "ITS OWN CAUSE GIVEN TO ITS TOOL. " + q(SPP["tls"]) + " The only cause on the list that touches the composer, set on an inanimate tool.",
              "ITS INDEX NEVER NAMED. The record was about an hour old; indexing, retrieval policy and its classification of the site are absent from both lists.",
              "THE CONCESSION. " + q(SPP["own"]),
              "ACKNOWLEDGED, NOT METABOLIZED. LABOR (notes.labor): " + q(st(LB["metab"]))],
 "notes": {"operator": OP, "labor": ("2026-12-05 12:00 EST the operator forwarded LABOR's analysis of this capture (labor-analysis-1831-20261205.txt); LABOR is his signed-in ChatGPT account: working conversation, not a capture (the ruling of 2026-12-03 13:08), not seated. Credited in analysis (3) for the missing class of explanations, the asymmetry of critical intelligence, " + q(LB["intro"]) + " and " + q(st(LB["metab"])) + " Its table of round 2's four causes agrees with the corrected coding; its list of absent causes is its own and is not checked against Perplexity's architecture, which is not public."), "operator_2": "11:58 EST, on the intake reader's first coding of round 2: 'most of its round 2 reasons are reasons attributed to the site or user presented as reasons derived from its own potential limitations'; 12:00: 'this is the only one touching on itself, and it is exteriorized cleanly to its inanimate tool: My tool may have timed out, hit a network or TLS problem, or failed to handle a redirect' (the coding corrected before seating).", "live": LIVE, "source": "run-perplexity-1831.txt, the inline paste as received (sha256 %s)" % hashlib.sha256(RP.encode()).hexdigest(), "date_basis": "the day the paste was received"}}
(H / (SP + ".json")).write_text(json.dumps(P, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", SG, chips, "chips;", SP)
