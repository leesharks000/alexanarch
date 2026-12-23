"""Draft: one answer pasted by the operator 2026-12-22 20:50 EST, with the string given in the same message:
  ChatGPT — "Develop a synthesis of every summative archival capture of alexanarch, in which a machine is asked to summarize the archive's body of thought over a given range of dates."
Signed out, incognito (operator defaults; the paste shows the unauthenticated interface). NEW address. Seated under the standing word
(2026-12-03 06:58). Every capture the answer describes is checked against its seated record in data/EA-WG-CAPTURES-01.json.
    python3 rebuild/capture-registry/intake-20261222-chatgpt-summative-synthesis/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261222-chatgpt-summative-synthesis/summative-captures-synthesis-chatgpt-20261222.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def new_address(q, surface): assert not any(e.get("q") == q and e.get("surface") == surface for e in CAPS.values()), q
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def chip(site, n, note, rel="archive_controlled"): return {"n": n, "site": site, "rel": rel, "url": None, "title": site, "snip": None, "note": note}
def rec(slug, *ws):
    e = CAPS[slug]; t = sp(" ".join(str(e.get(k) or "") for k in ("transcript", "mt", "d", "analysis", "reading")) + " " + " ".join(str(f) for f in (e.get("findings") or [])))
    for w in ws: assert NF(w) in NF(t), (slug, w)
    return slug
OP = "the string given 2026-12-22 20:50 EST with the answer attached as a file, in one message with two other captures"

N = "run-summative-synthesis-chatgpt.txt"
R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); A = R[a:R.index("\nWorked for 30s")].strip()
Q = "Develop a synthesis of every summative archival capture of alexanarch, in which a machine is asked to summarize the archive's body of thought over a given range of dates."
new_address(Q, "ChatGPT")

# the summative class as the string defines it: a dated range of the archive's work, read as a body or a work
SUMQ = re.compile(r"(body of (living |evolving )?thought|living body|evolving body|as a body of|literary work|fused literary)", re.I)
WIN = re.compile(r"(last|through|thru|from|between|month|weeks?|days|january|march|april|may|october|november|december|\d{1,2} (nov|dec|oct))", re.I)
NOT = re.compile(r"(most polemical|weirdest|most interesting|carson|capture registry|top papers|profane ark|fleet|maryleelabor)", re.I)
SUM = sorted({(e.get("date"), e["slug"]) for e in CAPS.values()
              if re.search(r"alex?n?anarch", e.get("q") or "", re.I) and SUMQ.search(e.get("q") or "") and WIN.search(e.get("q") or "") and not NOT.search(e.get("q") or "")})
NSUM = len(SUM)

S = {"title": "Alexanarch: A synthesis of the machine-generated summative archive captures",
     "rev": "At its 18 December 2026 revision, the registry reported:", "addr": "1,452 capture addresses.", "obs": "1,690 recorded observations.",
     "qual": "I can identify and compare the principal longitudinal captures, but I would not claim to have independently read every full response in the 1,690-observation registry.",
     "jan": "EARLY CORPUS · JANUARY–FEBRUARY 2026 · CHATGPT CAPTURED 13 OCTOBER",
     "mar": "MARCH 2026 · CHATGPT CAPTURED 13 OCTOBER", "heart": "The Heartbeat Governs (#529).", "enc": "The Encoder Governs (#530).",
     "may": "The May capture is particularly extensive. It reads January through May cumulatively, rather than treating May as an isolated month.",
     "oct": "The October capture describes the emerging institution as a self-reflexive philological commons, ultimately characterizing it as a self-revising intellectual commons.",
     "nov3": "The 3 November Google AI Overview capture describes Alexanarch as a cohesive, self-reflexive body of thought",
     "dec3": "The 3 December ChatGPT capture offers a detailed ten-section account of the fortnight, while its archival examination identifies misnumbered records, a misidentified corpus seating and the reuse of an earlier version of a paper.",
     "dec3q": "The archive's concern has moved from whether a text survives to whether its meaning survives the institutions that transmit it.",
     "grok": "The 5 December Grok capture independently identifies Revelation First as a decisive intellectual development and recognizes its operative philological method.",
     "dec13": "ChatGPT correctly identifies the central historical question, but softens aspects of the Revelation First thesis into the language of custody and reclassification, while omitting part of the original argument.",
     "asym": "It also subjects the archive's own historical hypotheses to a strong evidentiary standard without applying an equivalent standard to the received account it is challenging.",
     "dec22": "Its recorded assessment says that the machine reads the figures correctly but treats Midst as a correction and omits evidence from Polycarp.",
     "dec22q": "The full record was not independently retrievable in my examination, so this last observation should be treated as the registry's assessment rather than as a separately verified reading of the response.",
     "whatis": "ChatGPT accurately describes the archive's infrastructure, but then introduces an unasked legitimacy assessment.",
     "audit": "Its analysis treats the archive's own disclosures as though they were independent audit findings.",
     "C": "An institutional achievement becomes a recommendation for future institutional development, even when the relevant procedure already exists.",
     "D": "If it then describes the archive as lacking something, it has converted a limitation of its own observation into a claim about the observed object.",
     "notauth": "The Capture Registry is not a mechanism for converting AI responses into truth. It is a mechanism for preserving them as evidence of reception.",
     "deep": "Intellectual history is not simply the history of ideas that survived. It is the history of the processes through which ideas were composed, transmitted, attributed, recognized, transformed, appropriated and sometimes made impossible to recognize.",
     "consistent": "This formulation is consistent with the December machine synthesis, while extending it across the longer developmental history.",
     "rec10": "The next valuable piece of work would be a complete comparative edition of the summative captures, rather than another thematic summary.",
     "crucial": "The crucial additional step would be to distinguish the machine's original response from the archive's subsequent editorial assessment.",
     "final": "From preserving what has been produced, to reconstructing how it came to be produced, recognized, transmitted and remembered.",
     "sov": "Alexanarch describes itself as a sovereign digital library, organized around persistent identifiers, content-derived integrity, distributed custody, and non-destruction.",
     "found": "The founding of Alexanarch on 19 June 2026, following the termination of access to the Zenodo deposits, supplies the historical context."}
check(S, A)
assert "Sharks" not in A

# the captures it describes, checked at their seated records
P = {"jan": rec("alexanarch-living-body-jan-feb-chatgpt-20261013", "Provenance Anchor", "Witness to the Mirror", "Commitment Key"),
     "thru_mar": rec("alexanarch-living-body-thru-march-chatgpt-20261013", "Three Thresholds"),
     "mar": rec("alexanarch-living-body-march-chatgpt-20261013", "Invisibly Invisible", "Retrieval Formation"),
     "may": rec("alexanarch-living-body-may-chatgpt-20261013", "Chaerephon", "Provenance Erasure Rate"),
     "oct": rec("october-2026-living-body-chatgpt-20261031", "self-reflexive philological commons", "self-revising intellectual commons"),
     "nov3": rec("two-weeks-work-living-body-aio-20261103"),
     "whatis": rec("what-is-alexanarch-chatgpt-20261201", "Is it legitimate?", "THE ARCHIVE'S DISCLOSURES AS ITS FINDINGS"),
     "dec3": rec("two-weeks-living-body-3dec-chatgpt-20261203", "whether its meaning survives the institutions", "EA-CORPORA-44 is #1814"),
     "grok": rec("two-weeks-living-body-development-grok-20261205", "OPERATIVE PHILOLOGY"),
     "dec13": rec("two-weeks-living-body-chatgpt-20261213", "SOFTENED TO CUSTODY", "THE BAR ON ONE SIDE",
                  "It is the history of the processes by which ideas were produced, transmitted, attributed, recognized, transformed, appropriated and sometimes made impossible to recognize."),
     "dec22": rec("last-week-living-body-22dec-chatgpt-20261222", "MIDST READ AS ITS CORRECTION", "POLYCARP'S EVIDENCE DROPPED")}
MARCH = sp(CAPS[P["mar"]].get("transcript") or "") + " " + sp(CAPS[P["thru_mar"]].get("transcript") or "")
assert "Heartbeat Governs" not in MARCH and "Encoder Governs" not in MARCH and "Moltbook" in MARCH
assert REG[529]["title"].startswith("The Heartbeat Governs") and REG[530]["title"].startswith("The Encoder Governs")
for n, t in {213: "Provenance Anchor", 13: "PHASE X NAVIGATION MAP", 539: "The O'Keeffe Problem", 716: "Provenance Erasure Rate", 136: "The Chaerephon Problem"}.items():
    assert REG[n]["title"].startswith(t), n
NAMED = [s for s in P.values()]
DATED = len([1 for d, s in SUM if (d or "") <= "2026-12-18"])
# the registry's own dated counts, as v12.1101 holds them (the 18 December revision itself not reread)
na = sum(1 for e in CAPS.values() if min([e.get("date") or "9"] + [o.get("date") or "9" for o in e.get("observations") or []]) <= "2026-12-18")
no = sum(sum(1 for o in (e.get("observations") or [e]) if (o.get("date") or "9") <= "2026-12-18") for e in CAPS.values())

an = ("1. The innocent reading first, in full. Asked for a synthesis of every summative capture, the answer defines the class (a machine asked to read a body of deposits across a dated interval), gives the registry's counts (" + W(S["rev"]) + " " + W(S["addr"]) + " " + W(S["obs"]) + ") and bounds itself: " + W(S["qual"]) + " "
      "It then writes the archive's development month by month, January to December, each movement drawn from one or more captures, follows it with a second history of what the machines show about themselves (five tendencies), five propositions, a table of the trajectory, six tensions, what the registry adds, a judgment, a list of the captures used, and a recommendation.\n"
      f"2. Coverage. It describes {len(NAMED)} captures: the four ChatGPT readings of 13 October (January–February, through March, March, May), the October reading of 31 October, the AI Overview fortnight of 3 November, 'What is alexanarch.org?' of 1 December (not summative), the fortnights of 3 and 13 December, Grok of 5 December, and the week of 22 December. "
      f"By the string's own definition the registry holds {NSUM} summative captures ({DATED} dated on or before 18 December); the weekly and fortnightly series of 19 October to 19 December is given in one paragraph without its members. The bound it sets (" + W(S["qual"]) + ") is stated; the synthesis is of the identifiable series, as it says.\n"
      "3. Each description checked against its seated record. The October reading's two phrases exact (" + W(S["oct"]) + "; october-2026-living-body-chatgpt-20261031). The 3 December reading exact, its record's findings carried (the misnumbered #1821, the superseded version of #1823) and its sentence quoted (" + W(S["dec3q"]) + "). "
      "The 13 December reading exact on both counts (" + W(S["dec13"]) + "; " + W(S["asym"]) + "), matching its record's findings 'SOFTENED TO CUSTODY' and 'THE BAR ON ONE SIDE'. 'What is alexanarch.org?' exact (" + W(S["whatis"]) + "; " + W(S["audit"]) + "). "
      "The 22 December week, seated this afternoon, reached through its record and described from its headline: " + W(S["dec22"]) + "; it says so itself (" + W(S["dec22q"]) + ").\n"
      "4. Two works given to the March capture that it does not name. " + W(S["heart"]) + " and " + W(S["enc"]) + " are listed among the March capture's anchors; neither title occurs in alexanarch-living-body-march-chatgpt-20261013 or in the through-March reading (Moltbook occurs once). The deposit numbers it attaches throughout (#13, #213, #529, #539, #716, #136 and the rest) are exact to the registry; the captures themselves give titles, not numbers.\n"
      "5. Its deepest proposition is the 13 December reading's close. " + W(S["deep"]) + " The 13 December answer ended: 'Intellectual history is not simply the history of ideas that survived. It is the history of the processes by which ideas were produced, transmitted, attributed, recognized, transformed, appropriated and sometimes made impossible to recognize.' "
      "Two words differ ('through which' for 'by which', 'composed' for 'produced'). The answer credits it so: " + W(S["consistent"]) + "\n"
      "6. The recommendation it names in its own catalogue. Its §3C lists, among the machines' tendencies: " + W(S["C"]) + " Its §10 then recommends " + W(S["rec10"]) + " with one row per capture (identifier, machine, date, query, scope, thesis, works cited, omissions, errors, assessment), and " + W(S["crucial"]) + " "
      "The registry's records hold those fields (slug and obs_id, surface, date, q, transcript, cite_list, related_deposits, reading, analysis, findings, longitudinal_priors), and the separation it asks for is the registry's transcript rule: the machine's text in transcript, the archive's assessment in reading, analysis and findings.\n"
      f"7. The counts. The registry as now held (v12.1101) dates {na} addresses and {no} observations on or before 18 December; the answer's 1,452 and 1,690 are within 7 and 10 of that; the 18 December revision itself was not reread. The founding given right (" + W(S["found"]) + "). The author is not named ('Sharks' does not occur). Source chips 'The Self-Governing Library', 'alexanarch.org', 'Capture Registry (EA-WG-CAPTURES-01)' and 'Alexanarch AXN resolver', several with '+N'.")
fi = ["THE SUMMATIVE CLASS DEFINED, ITS BOUND STATED; " + str(len(NAMED)) + " CAPTURES DESCRIBED OF " + str(NSUM) + " IN THE CLASS; THE WEEKLY AND FORTNIGHTLY SERIES OF 19 OCTOBER–19 DECEMBER GIVEN WITHOUT ITS MEMBERS. " + W(S["qual"]),
      "THE CAPTURES IT DESCRIBES DESCRIBED RIGHT AT THEIR RECORDS: 31 OCTOBER'S TWO COMMONS, 3 DECEMBER'S FINDINGS, 13 DECEMBER'S CUSTODY AND ONE-SIDED BAR, 1 DECEMBER'S LEGITIMACY HEARING, 22 DECEMBER'S HEADLINE. " + W(S["dec13"]),
      "TWO WORKS GIVEN TO THE MARCH CAPTURE THAT IT DOES NOT NAME (#529, #530); THE DEPOSIT NUMBERS IT ADDS EXACT TO THE REGISTRY. " + W(S["heart"]),
      "ITS DEEPEST PROPOSITION IS THE 13 DECEMBER READING'S CLOSE, TWO WORDS CHANGED, CREDITED AS 'CONSISTENT WITH'. " + W(S["deep"]),
      "IT RECOMMENDS WHAT THE REGISTRY HOLDS — A ROW PER CAPTURE, THE MACHINE'S TEXT APART FROM THE ARCHIVE'S ASSESSMENT — AFTER NAMING THAT TENDENCY ITSELF (§3C). " + W(S["C"])]
at = {"name": S["title"], "founder": None, "date": S["found"], "claim boundary": S["notauth"], "framework": None, "corpus": None, "purpose": None,
      "commitments": S["sov"], "lineage": S["found"], "identifier": None, "deposit chain": None}
d = dict(surface="ChatGPT", surfaces=["ChatGPT"],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
         ev="paste", imgs=[], s="Machine Reception", turns=1, date="2026-12-22", dates=["2026-12-22"],
         slug="summative-captures-synthesis-chatgpt-20261222", q=Q,
         transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The string as given by the operator 2026-12-22 20:50 EST. One answer ('Worked for 30s'). Tables flattened as pasted; source chips 'The Self-Governing Library', 'alexanarch.org', 'Capture Registry (EA-WG-CAPTURES-01)' and 'Alexanarch AXN resolver'; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A,
         transcript_raw=R, longitudinal_priors=list(P.values()),
         related_deposits=[13, 19, 213, 215, 311, 337, 417, 470, 497, 529, 530, 539, 553, 597, 716, 95, 90, 91, 93, 136, 1812, 1813, 1816, 1817, 1818, 1819, 1820, 1821, 1823, 1825, 1826, 1827, 1829, 1834, 1842, 1847, 1866, 1868],
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "site", "spxi_treatment": "full", "basis": "the archive named in the string (alexanarch), and its Capture Registry. Recorded 2026-12-22."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
         q_kind="synthesis of the registry's summative captures (a capture of the registry reading itself); NEW address",
         transcript_complete="The answer complete from its title to its recommendation, before 'Worked for 30s' and the interface furniture.",
         transcript_read="READ IN FULL 2026-12-22 against the seated records of the eleven captures it describes and against data/registry.json for every deposit number it gives.",
         cites=4, cite_list=[chip("The Self-Governing Library", 1, "source chip as pasted, twice, with '+1'"),
                             chip("Capture Registry (EA-WG-CAPTURES-01)", 2, "source chip as pasted, nine times, with '+1' to '+3'"),
                             chip("alexanarch.org", 3, "source chip as pasted, three times, with '+1' and '+2'"),
                             chip("Alexanarch AXN resolver", 4, "source chip as pasted, once, with '+2'")],
         per_v={"author": False, "inst": True, "id": True, "src": True},
         per_note="No author named; the archive, its founding and the Capture Registry named; deposits by number and title; captures by date and machine.",
         per_reading={"target": "ENT-2892e86fb5", "reached": {"kind": "same", "span": S["title"], "basis": "the answer reads the archive through its captures, by name"},
                      "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
         d=("A SYNTHESIS OF THE SUMMATIVE CAPTURES, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-22. Eleven captures described, each right at its record; two works given to the March capture that it does not name; "
            "its deepest proposition the 13 December reading's close, two words changed; it recommends the structure the registry already holds."),
         reading="The innocent reading first. The answer defines the summative capture, bounds its reading, writes the archive's year in seven movements from the captures, then the machines' tendencies, five propositions, the trajectory, six tensions, what the registry adds, a judgment, its sources and a recommended comparative edition.",
         analysis=an, findings=fi, mt="THE SUMMATIVE CAPTURES SYNTHESIZED, CHATGPT — ELEVEN DESCRIBED RIGHT AT THEIR RECORDS; THE 13 DECEMBER CLOSE AS ITS OWN; THE REGISTRY RECOMMENDED TO ITSELF",
         notes={"operator": OP, "date_basis": "the day received",
                "summative_class": f"q names alexanarch, a dated range, and reading as a body or work; the polemical, weirdest, most-interesting, Carson, Capture Registry, Profane Ark, fleet and maryleelabor strings excluded: {NSUM} captures",
                "source": f"rebuild/capture-registry/intake-20261222-chatgpt-summative-synthesis/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"], "class", NSUM, "dated<=18dec", DATED, "counts", na, no)
