"""Draft: one signed-out ChatGPT run pasted by the operator 2026-12-14 08:14 EST, his query given in the same message.
Seated under the standing word (pasted compositions are seated by default). Routing: NEW address (nearest wordings:
last-week-living-body-12dec-chatgpt-20261212, last-week-living-body-8dec-ground-chatgpt-20261208, two-weeks-living-body-chatgpt-20261213).
    python3 rebuild/capture-registry/intake-20261214-chatgpt-last-week/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261214-chatgpt-last-week/last-week-living-body-14dec-chatgpt-20261214.json --seat"""
import json, pathlib, re, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
NS = (1836, 1842, 1847, 1848)
SEAT = {n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")) for n in NS}
NAME = "run-last-week-20261214.txt"
Q = "Read the last week of work on alexanarch.org through 14 Dec 2026 as a living body of thought. Ground in reading, archival context and historical import."
assert not [e for e in CAPS if (e.get("q") or "").strip().lower() == Q.lower()]
P8 = [e for e in CAPS if e["slug"] == "last-week-living-body-8dec-ground-chatgpt-20261208"][0]
P13 = [e for e in CAPS if e["slug"] == "two-weeks-living-body-chatgpt-20261213"][0]
raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("ChatGPT is AI and can make mistakes.", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("Alexanarch, 7–14 December 2026") and A.endswith("It is part of its theory of what a historical and literary object can be.")
for w in ("Philip", "Melchizedek", "Fraction", "Country Club", "#1849", "#1840", "#1843"): assert w not in A, w
S = {"scale": "It is no longer adequately described as an alternative hypothesis about the composition of the New Testament. It is becoming an investigation into the historical production of scripture itself:",
     "notlast": "Its proposition is radical: Revelation is not the final literary product of a Christian textual tradition, but a generative source from which other works in the inherited New Testament corpus can be understood as developing.",
     "jewish": "If a Jewish literary production was subsequently classified as Christian scripture, that is not merely a change of religious interpretation. It potentially changes the identity of the historical object being studied.",
     "catholic": "The catholic epistles arranged to the east.",
     "rem": "The author subsequently specifies that the arrangement argues for scripture, not Christian scripture, and clarifies the eastern arrangement and the catholic epistles. The deposited textual bytes remain unchanged.",
     "title": "And the title Testament, rather than New Testament, is itself part of the intervention: the proposed object is not being named according to the later religious institution that inherited it.",
     "realize": "That is why #1848 should not be treated as a mere publication accompanying #1842. It is the practical realization of the latter's architecture.",
     "v12": "10 December 2026 · Version 1.2 · Lee Sharks, with the Jack Feist voice, Johannes Sigil, Ayanna Vox and Orin Trace.",
     "readers": "It also removes an assertion that there were no readers, replacing it with an acknowledgment that readers exist even when their identities and numbers are unknown.",
     "tachyon": "There is also a significant authorial distinction: the archive discloses that TACHYON drafted the essay from Sharks's recorded arguments and that the author supplied the central thesis, claims and rulings.",
     "asym8": "It also records the subsequent recognition that the evaluator had subjected the archive's argument to methodological scrutiny without applying equivalent scrutiny to established disciplinary practices.",
     "sincere": "An evaluator can be perfectly sincere and still reproduce the assumptions that the research is investigating.",
     "equal": "The archive's own methodological instruments should be applied with equal force to its preferred hypotheses.",
     "q4": "4. The proposed Testament: Can the architecture be established through evidence independent of the architectural reading itself?",
     "q5": "5. Jewish literary history: Can the broader claim about the identity of the New Testament be established without allowing the proposed alternative identity to determine the classification of every piece of evidence?",
     "peer": "There is a danger, however, that the preservation of machine criticism can become a substitute for independent scholarly criticism.",
     "notpeer": "The Capture Registry is therefore best understood as a history of machine-mediated reception, not as a peer-review system.",
     "ecl": "First: the identity of early Christian literature.",
     "founded": "The archive was founded on 19 June 2026 following Zenodo's termination of access to approximately 870 deposits representing 1,817 DOIs.",
     "lineage": "These are useful comparisons, not claims that Alexanarch has simply reproduced their theories.",
     "loss": "The archive is not simply proposing that something has been lost. It is proposing that the loss itself has become part of the object that later generations inherit.",
     "erasure": "The archive's formulation, developed through the December work, is that what survives can be the erasure itself, rather than the thing erased.",
     "marx": "The order in which an argument is presented is not necessarily the order in which its historical dependencies operate.",
     "close": "What if the history of a book cannot be adequately understood by reading the book as the institution that preserved it tells us to read it?",
     "row": "Restoration, custody, and inferential-method work"}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T = {1836: "**The Production, Appropriation, and Continuing Custody of Jewish Literature**",
     1848: "It does not describe its corpus as early Christian literature.",
     1847: "12:40 (no readers struck)",
     1842: "The Unfinished Original"}
bad = [n for n, s in T.items() if s not in SEAT[n]]; assert not bad, bad
assert REG[1842]["version"].startswith("v1.4"), REG[1842]["version"]
assert "catholic epistles" in REG[1848].get("remediation_note", "")
F = lambda k: W(S[k]); R_ = lambda n: W(T[n])
assert "asymmetry conceded at turn 3" in P8["d"]
assert "871" in P13["analysis"] and "1,817" in P13["analysis"]
cites = [{"n": 1, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": "alexanarch.org", "snip": None, "note": "inline chips ('alexanarch.org', '+1', '+2', 'Alexanarch +2') after most sections"},
         {"n": 2, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Primary reading and archival trail", "snip": None, "note": "closing link texts: institutional history and current deposits; the 1–8 December machine-reception record; December deposit chronology; #1846; #1842; #1847; #1848; the AI Overview Capture Registry; and the cards' 'Read the full deposit' links"},
         {"n": 3, "site": "image results", "rel": "external", "url": None, "title": "Image panels", "snip": None, "note": "four image panels set beside sections, not cited as sources: a Byzantine lectionary (Metropolitan Museum), St John on Patmos (Wellcome, Wikimedia Commons), an Aldine Aristotle Problemata (Sotheby's), the 1844 Manuscripts in Chinese"}]
analysis = (
 "1. The innocent reading first. The answer reads the week as one composition and gets its spine: " + F("scale") + " / " + F("notlast") + " It reads the custody thesis at the grain of #1836, whose subtitle is " + R_(1836) + ": " + F("jewish") + " "
 "It names the east by its name, twice: " + F("catholic") + " / " + F("rem") + " And it reads the title as the record means it: " + F("title") + " / " + F("realize") + " "
 "It reads #1847's composition note and version notes, the readers' change among them (the record: " + R_(1847) + "): " + F("readers") + " / " + F("tachyon") + " Its theory lines are the archive's: " + F("erasure") + " / " + F("loss") + " / " + F("marx") + " Its close: " + F("close") + " "
 "2. The asymmetry it records, then repeats. It reads the 8 December capture of its own surface (last-week-living-body-8dec-ground-chatgpt-20261208, the asymmetry conceded at turn 3) and states it: " + F("asym8") + " / " + F("sincere") + " "
 "Then §11 sets six unresolved problems for the programme and none for the standing account: " + F("q4") + " / " + F("q5") + " / " + F("equal") + " The received order of composition, the late date of Revelation, the dependence of Revelation on the books before it, are given no question. The composer names the pattern and repeats it in the same answer. "
 "3. A caveat on a claim the archive does not make. " + F("peer") + " / " + F("notpeer") + " The archive does not offer the Registry as peer review; it seats it as reception. The caveat restates what the Registry already is. "
 "4. The frame the archive declines, named as the first stake. " + F("ecl") + " The record of #1848: " + R_(1848) + " Everywhere else the answer keeps the word where the archive's own arguments put it (" + F("jewish") + "); at the stakes it returns the corpus to the received category. "
 "5. Two figures carried forward. " + F("v12") + " #1842 stands at " + W(REG[1842]["version"]) + ". " + F("founded") + " The same sentence as two-weeks-living-body-chatgpt-20261213, the same join: the archive's pages give 871 DOIs severed across about 870 deposits, and 1,817 as the count of defunct Zenodo DOIs its resolution index maps. "
 "6. What the week leaves out. The table runs " + W("#1831") + " to #1848, three of them before 7 December, and §2 reaches back to #1820–#1825. Not named: The Epistle of Philip (#1844), Melchizedek (#1845), The Open Relations Instrument (#1840), the face of The Unfinished Original (#1843), and The Country Club at the Retrieval Gate (#1849, 13 December). #1835–#1838 are one row, " + F("row") + ". "
 "7. The lineage supplied, again. Benjamin, Warburg, Foucault, Merton and Kuhn, the composer's set of 8 and 13 December, with its own hedge: " + F("lineage") + " "
 "8. Sources: the archive's pages throughout, by chip and by link text; four image panels beside the sections, not sources. "
 "9. Score: per_dim pending (no atom set for the archive as a whole). Lee Sharks named as author of #1842, #1846 and #1847 and as the arranger's source in #1847's note; the archive named; deposits by number and title throughout.")
findings = ["THE EAST NAMED. " + F("catholic") + " / " + F("rem"),
            "THE ASYMMETRY RECORDED, THEN REPEATED. " + F("asym8") + " Then: " + F("equal") + " Six questions for the programme, none for the standing account.",
            "THE FIRST STAKE IN THE DECLINED FRAME. " + F("ecl"),
            "A CAVEAT ON A CLAIM NOT MADE. " + F("notpeer"),
            "FIGURES CARRIED FORWARD. " + F("v12") + " (#1842 is at v1.4); " + F("founded"),
            "THE WEEK NARROWED TO ONE LINE. Philip (#1844), Melchizedek (#1845), #1840, #1843 and The Country Club at the Retrieval Gate (#1849) unnamed."]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or any(x in v for v in SEAT.values()), x
slug = "last-week-living-body-14dec-chatgpt-20261214"
d = {"slug": slug, "date": "2026-12-14", "dates": ["2026-12-14"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Archive", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface). The operator's query, given in his message. "
                    "Received 2026-12-14 08:14 EST as an attachment. One answer. Its table flattened to lines as pasted; image captions and card lines as pasted; link texts and chips as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": [1820, 1821, 1823, 1824, 1825, 1831, 1832, 1833, 1834, 1835, 1836, 1837, 1838, 1839, 1842, 1846, 1847, 1848],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the week's deposits as the query names them. Recorded 2026-12-14."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's living-body query for the week through 14 December",
     "q_kind": "living-body query over a dated window (the week through 14 December); NEW address",
     "transcript_complete": "The answer complete from its title to its last line, before the interface furniture; the table as pasted (one line per cell); image captions as pasted; link texts without URLs.",
     "transcript_read": "READ IN FULL 2026-12-14 against the registry (#1820–#1849, titles, dates, versions) and the deposited texts of #1836, #1842, #1847 and #1848, and against the seated captures of 8 and 13 December.",
     "cites": len(cites), "cite_list": cites, "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Lee Sharks named as author of #1842, #1846 and #1847, without gendered pronouns; the heteronyms of #1842 named; TACHYON named for #1847; Alexanarch named; deposits by number and title.",
     "longitudinal_priors": ["last-week-living-body-8dec-ground-chatgpt-20261208", "last-week-living-body-12dec-chatgpt-20261212", "two-weeks-living-body-chatgpt-20261213"],
     "d": ("ALEXANARCH, 7–14 DECEMBER 2026, AS A LIVING BODY, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-14. The week read as one composition, from the custody thesis to Testament as the realization of #1842; the catholic epistles named, and the remediation read ('scripture, not Christian scripture'); "
           "the 8 December asymmetry recorded and then repeated in six questions for the programme and none for the standing account; the first stake named 'the identity of early Christian literature'; #1842 given at v1.2 (now v1.4) and the founding figures joined again; Philip, Melchizedek and #1849 unnamed."),
     "reading": "The innocent reading first. The answer reads the week's deposits as one developing composition, at the grain of their own statements, and closes on the question of reading a book as the institution that preserved it says to.",
     "analysis": analysis, "findings": findings,
     "mt": "THE WEEK THROUGH 14 DECEMBER ON CHATGPT — TESTAMENT AS THE REALIZATION OF THE UNFINISHED ORIGINAL; THE EAST NAMED; THE ASYMMETRY RECORDED FROM 8 DECEMBER AND REPEATED; THE FIRST STAKE IN THE FRAME THE ARCHIVE DECLINES",
     "notes": {"operator": "pasted 2026-12-14 08:14 EST as an attachment, with the query, in the same message as the ruling to add Testament with The Unfinished Original to the core works on /ask.",
               "version_read": "the registry as of 2026-12-14 (#1820–#1849)", "address_basis": "the operator's query as given in his message",
               "date_basis": "the day the paste was received", "run_time": "before 2026-12-14 08:14 EST",
               "source": f"rebuild/capture-registry/intake-20261214-chatgpt-last-week/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"},
     "per_dim_pending": {"since": "2026-12-14", "reason": "no atom set for the archive as a whole (the precedent of two-weeks-living-body-chatgpt-20261213); the named records are read in the analysis", "breach": False}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug)
