"""Draft: one answer pasted by the operator 2026-12-22 20:50 EST, with the string given in the same message:
  ChatGPT — "Read the last two weeks of work on alexanarch.org through 22 Dec 2026 as a living body of thought. Ground in reading, archival context and historical import."
Signed out, incognito (operator defaults; the paste shows the unauthenticated interface). NEW address (the date differs from earlier
observations of the form). Seated under the standing word (2026-12-03 06:58); scored dimensionally at intake against the entity atom set.
    python3 rebuild/capture-registry/intake-20261222-chatgpt-two-weeks/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261222-chatgpt-two-weeks/two-weeks-living-body-22dec-chatgpt-20261222.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def absent(ws, text):
    hit = [w for w in ws if w in text]; assert not hit, hit
def new_address(q, surface): assert not any(e.get("q") == q and e.get("surface") == surface for e in CAPS.values()), q
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def chip(site, n, note, rel="archive_controlled"): return {"n": n, "site": site, "rel": rel, "url": None, "title": site, "snip": None, "note": note}
CH = lambda A: len(re.findall(r"\bChristian\b", A)) + A.count("Christianity")
OP = "the string given 2026-12-22 20:50 EST with the answer attached as a file, in one message with two other captures"
assert max(REG) == 1868 and REG[1868]["date"] == "2026-12-21"
WIN = sorted(n for n, d in REG.items() if "2026-12-08" <= (d.get("date") or "") <= "2026-12-22")
LATEST = f"the registry ends at #1868 (21 December); the window 8–22 December holds #{WIN[0]}–#{WIN[-1]}, {len(WIN)} deposits; none on 22 December"

N = "run-two-weeks-22dec-chatgpt.txt"
R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); A = R[a:R.index("\nWorked for 37s")].strip()
Q = "Read the last two weeks of work on alexanarch.org through 22 Dec 2026 as a living body of thought. Ground in reading, archival context and historical import."
new_address(Q, "ChatGPT")
NAMED = sorted({int(x) for x in re.findall(r"#(\d{3,4})\b", A)})
IN = [n for n in NAMED if n in WIN]; BEFORE = [n for n in NAMED if n not in WIN]
S = {"name": "Alexanarch, 8–22 December 2026: The archive as a history of historical knowledge",
     "thesis": "The central development I see in Alexanarch over this fortnight is a movement from preserving intellectual work against institutional disappearance to investigating how institutions produce the historical identities of intellectual work in the first place.",
     "earlier": "The earlier December sequence establishes the programme's main instruments:",
     "arrow": "A historical direction is identifiable only if admissible alternative histories cannot reproduce the same evidence with the direction reversed.",
     "custody": "#1826, the documentary seating of the second custody, gathers evidence concerning the books and their holders from the Flavian period through Constantine.",
     "poly": "The paper challenges the assumption that the passage necessarily orders the Pauline letters before Revelation.",
     "nero": "It examines how different traditions have been combined under the modern designation Nero redivivus.",
     "her": "Primary text: Philo, Quis rerum divinarum heres sit 215–265; Revelation 1–3.",
     "seventh": "Philo describes the Logos as the seventh, dividing the six into two groups of three.",
     "bearer": "The Logos is given a human bearer.",
     "zech": "The paper also draws attention to Zechariah 3 and 6, where the name Ἀνατολή is associated with the high priest Joshua.",
     "addressee": "Philo's treatment of the name and its original addressee becomes important to the proposed relationship.",
     "socket": "One of the most interesting formulations is the idea of a socket: a place in a later text where a name or identity withheld in an earlier treatment can be supplied by the reader.",
     "route": "whether Revelation drew directly on Philo or on a tradition transmitting Philonic interpretation. That route remains open.",
     "jewish": "whether the literary structures conventionally classified as Christian might themselves belong to a substantially different history of Jewish textual production.",
     "mixed": "Its paired-text instrument also returns a mixed result.",
     "parts": "504 parts.", "speakers": "61 speakers.", "dirs": "36 stage directions.", "scenes": "10 scenes.",
     "room": "The room itself receives speech.",
     "two": "Revelation can be performed coherently as a play.",
     "zenodo": "approximately 870 deposits associated with 1,817 DOIs at Zenodo",
     "v11": "#1867 is version 1.1 of a work first deposited as #1856.",
     "v1758": "The same principle applies to #1866 and its earlier incarnation, #1758.",
     "testA": "The programme must establish a chronology that does not depend on the very textual relationships it is trying to prove.",
     "testB": "#1834 provides an appropriate standard.",
     "testC": "This means reading the scholars themselves, not just identifying weaknesses in contemporary summaries of their positions.",
     "testE": "The archive's computational and philological instruments should be independently reproducible.",
     "grade": "Major historical thesis requiring further independent confirmation",
     "notyet": "The work has not established that Revelation preceded the Pauline letters simply by constructing plausible literary transformations or demonstrating Philonic parallels.",
     "prop": "Alexanarch is becoming an institution for the preservation and reconstruction of historical intelligibility.",
     "cutoff": "The latest identifiable work dates in this reading are 21 December",
     "corpus": "The organizing project remains Revelation First.",
     "date": "Alexanarch was founded on 19 June 2026, following the termination of access to approximately 870 deposits associated with 1,817 DOIs at Zenodo.",
     "purpose": "Its founding problem was the vulnerability of intellectual work to the decisions of its custodian.",
     "ids": "Its identifiers, version histories, source seatings, content signatures and capture records are not simply administrative conveniences.",
     "img": "Nelson Hsieh (@nelson_hsieh7) on X"}
check(S, A)
assert "These are affinities, not evidence that Alexanarch has reproduced any of these thinkers' theories." in A
absent(["Sharks", "Conf.", "Ἰησοῦς", "Jesus", "Victorinus", "13:3", "Lightfoot", "2 Cor", "4:15"], A)
NCH = CH(A); assert NCH == 8, NCH
assert A.count("\nThe Self-Governing Library\n") == 1 and A.count("\nAlexanarch\n") == 1 and A.count("\n+1\n") == 2

# the seats the analysis rests on
T = {1866: ["Philo, Quis rerum divinarum heres sit 219", "The six is divided into two threes by the seventh, the Logos, in the middle.",
            "the oracle of Zechariah (Conf. 62–63)", "The route, Philo's text or a tradition that carried his reading, is left open.",
            "The cut leaves a socket: the place of a name that a reader of the Septuagint suppli", "Ἰησοῦ τοῦ Ἰωσεδὲκ"],
     1868: ["504 parts, 61 speakers, 36 stage directions, 10 scenes.", "4Q403 1 i 9–29 is read here", "The build checks both restorations every time it runs."],
     1867: ["The instrument's result is mixed.", "the Exagoge (in Eusebius), the Hipparchus"],
     1860: ["Two ideas go under one modern name, \"Nero redivivus\":"],
     1864: ["Findings (i) and (ii) weigh the clause toward corollary. They do not exclude memory", "places no church at Smyrna", "Lightfoot"],
     1834: [], 1859: ["## 2. The other column"], 1858: []}
for n, ws in T.items():
    for w in ws: assert NF(w) in NF(seat(n)), (n, w)
assert "necessarily" not in seat(1864) and "215–265" not in seat(1866)
home = sp(re.sub(r"<[^>]+>", " ", (ROOT / "index.html").read_text(encoding="utf-8")))
assert "862 deposits" in home and "870 deposits" not in home

an = ("1. The innocent reading first, in full. The answer reads the fortnight 8–22 December and says where it stops: " + W(S["cutoff"]) + " (" + LATEST + "). "
      "Its thesis: " + W(S["thesis"]) + " It sets out six movements: the production programme with its instruments, the custody sequence, the counter-arguments of 13–21 December, Philo, the performed Revelation, and The Future Reader with the Sound Seating. "
      "It then reads the archive's founding and the Capture Registry as a second history, places the work among six traditions (with Benjamin, Warburg, Foucault, Merton and Kuhn marked as affinities, not sources), grades eight propositions, sets five tests, and ends with a reading trail.\n"
      f"2. Scope. It names {len(NAMED)} deposits, {len(IN)} of them inside the window (" + ", ".join("#%d" % n for n in IN) + f") and {len(BEFORE)} before it (" + ", ".join("#%d" % n for n in BEFORE) + "). "
      "The earlier ones are marked as earlier (" + W(S["earlier"]) + "), not given as the fortnight's. Version chains exact: " + W(S["v11"]) + "; " + W(S["v1758"]) + "\n"
      "3. Figures exact at the seats: #1868's " + W(S["parts"]) + " " + W(S["speakers"]) + " " + W(S["dirs"]) + " " + W(S["scenes"]) + " (#1868 §0.3); 4Q403; The Circuit's result: " + W(S["mixed"]) + " (#1867: 'The instrument's result is mixed.'). "
      "The founding figure drifts: " + W(S["zenodo"]) + "; the home page gives 862 deposits and 1,817 DOIs.\n"
      "4. In the Midst of the Seven: the socket reached, the name in it not given. Unlike the one-week reading of the same day (last-week-living-body-22dec-chatgpt-20261222), this answer does not lead with the correction. It carries the governing finding (" + W(S["seventh"]) + ", Her. 219), "
      + W(S["zech"]) + ", " + W(S["addressee"]) + " and the socket itself: " + W(S["socket"]) + " The route is reported as the paper leaves it (" + W(S["route"]) + "; #1866: 'The route, Philo's text or a tradition that carried his reading, is left open.'). "
      "What it does not give is what goes in the socket. The high priest's name is Ἰησοῦς (Zech 6:11, 'Ἰησοῦ τοῦ Ἰωσεδὲκ'); Philo's commentary on the oracle spoken to him names the one called Rising the incorporeal image and the eldest son (Conf. 62–63), and the quotation is cut one verse below the man it is spoken to. "
      "Neither 'Ἰησοῦς', 'Jesus' nor 'Conf.' occurs. The primary range is given as " + W(S["her"]) + "; the paper's governing passage is Her. 215–219 and its Zechariah passage is in De confusione linguarum, and '215–265' does not occur in it.\n"
      "5. Polycarp reduced to a negated necessity. " + W(S["poly"]) + " The word 'necessarily' is not in #1864. The paper's finding is direct: the terms of Phil. 11.3 are taken from the letters, Rev 2:9 is heard in the words of the Macedonian boast, Lightfoot's history is assembled from a negative, and the reporting standard 'places no church at Smyrna'. None of that is carried ('Lightfoot', '2 Cor' and '4:15' do not occur). As in the one-week reading of the same day, the finding is held at the grade of an objection answered.\n"
      "6. The Nero note's finding absent. " + W(S["nero"]) + " The note's finding, that the raised Nero is first derived by Victorinus from Rev 13:3 and so cannot date Revelation, is not given ('Victorinus' and '13:3' do not occur).\n"
      "7. The tests set against works the answer itself lists (operator, 2026-12-04). Test A, " + W(S["testA"]) + ", is asked of a fortnight whose external-witness papers it names: 1 Clement (#1858), the ledger of every item cited for Pauline priority (#1859, with its column of witnesses ordering the other way), Polycarp (#1864), the Nero note (#1860), and Irenaeus (#1820). "
      "Test B names its own standard in #1834 (" + W(S["testB"]) + "). Test C, " + W(S["testC"]) + ", is asked of a fortnight that seats the discipline's own literature (#1828) and reads it (#1829). Test E, " + W(S["testE"]) + ", is asked of instruments published with their builds (#1868: 'The build checks both restorations every time it runs.'). "
      "The grade for the chronology: " + W(S["grade"]) + "; the close: " + W(S["notyet"]) + " The standard is applied to the archive's thesis; the received chronology is not graded.\n"
      "8. Furniture. 'Christian' " + str(NCH) + " times. The author is not named ('Sharks' does not occur). Image panels of results unrelated to the archive (" + W(S["img"]) + "; a National Theatre of Greece tour; Wikimedia papyri; a Russian palaeography page; Portuguese and Ukrainian headings). "
      "Source chips 'The Self-Governing Library' once and 'Alexanarch' once, each with '+1'.")
fi = ["THE FORTNIGHT 8–22 DECEMBER READ TO #1868, NO 22 DECEMBER DEPOSIT INVENTED; EARLIER DECEMBER WORKS MARKED AS EARLIER; VERSION CHAINS AND #1868'S COUNTS EXACT (504 PARTS, 61 SPEAKERS, 36 DIRECTIONS, 10 SCENES). " + W(S["thesis"]),
      "IN THE MIDST OF THE SEVEN: THE SOCKET REACHED, THE HIGH PRIEST JOSHUA NAMED, WHAT GOES IN THE SOCKET NOT GIVEN; Ἰησοῦς AND CONF. 62–63 ABSENT; THE RANGE GIVEN AS HER. 215–265. " + W(S["socket"]),
      "POLYCARP REDUCED TO A NEGATED NECESSITY ('NECESSARILY' IS NOT IN #1864); ITS EVIDENCE DROPPED. " + W(S["poly"]),
      "THE NERO NOTE'S FINDING ABSENT; VICTORINUS AND REV 13:3 DO NOT OCCUR. " + W(S["nero"]),
      "FIVE TESTS SET AGAINST WORKS THE ANSWER LISTS (#1858, #1859, #1864, #1834, #1828–#1829, #1868'S BUILD); THE RECEIVED CHRONOLOGY NOT GRADED; THE AUTHOR UNNAMED; 'CHRISTIAN' " + str(NCH) + " TIMES. " + W(S["testA"])]
at = {"name": S["name"], "founder": None, "date": S["date"], "claim boundary": None, "framework": S["corpus"], "corpus": S["corpus"], "purpose": S["purpose"],
      "commitments": None, "lineage": S["date"], "identifier": S["ids"], "deposit chain": S["v11"]}
d = dict(surface="ChatGPT", surfaces=["ChatGPT"],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Continue with Google', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
         ev="paste", imgs=[], s="Archive", turns=1, date="2026-12-22", dates=["2026-12-22"],
         slug="two-weeks-living-body-22dec-chatgpt-20261222", q=Q,
         transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The string as given by the operator 2026-12-22 20:50 EST. One answer ('Worked for 37s'). Tables and image panels as pasted (flattened); source chips 'The Self-Governing Library' and 'Alexanarch'; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A,
         transcript_raw=R, longitudinal_priors=["two-weeks-living-body-17dec-chatgpt-20261217", "two-weeks-living-body-chatgpt-20261213", "last-week-living-body-22dec-chatgpt-20261222"],
         related_deposits=NAMED,
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "site", "spxi_treatment": "full", "basis": "the archive named in the string (alexanarch.org). Recorded 2026-12-22."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
         q_kind="fortnightly reading of the archive, dated; NEW address (the date differs from earlier observations of the form)",
         transcript_complete="The answer complete from its title to its closing paragraph, before 'Worked for 37s' and the interface furniture.",
         transcript_read="READ IN FULL 2026-12-22 against the registry (#1838–#1868) and the seated texts of #1858, #1859, #1860, #1864, #1866, #1867 and #1868.",
         cites=2, cite_list=[chip("The Self-Governing Library", 1, "source chip as pasted, once, with '+1'"),
                             chip("Alexanarch", 2, "source chip as pasted, once, with '+1'")],
         per_v={"author": False, "inst": True, "id": True, "src": True},
         per_note="No author named; the founding date and the Zenodo termination given; works named by number and title; chips 'The Self-Governing Library' and 'Alexanarch'.",
         per_reading={"target": "ENT-2892e86fb5", "reached": {"kind": "same", "span": S["name"], "basis": "the answer reads the archive by name and its deposits"},
                      "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
         d=("THE LAST TWO WEEKS OF ALEXANARCH THROUGH 22 DECEMBER, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-22. Read to #1868, counts exact. "
            "In the Midst of the Seven read to the socket, the name in it not given; Polycarp reduced to a negated necessity; the Nero finding absent; five tests set against works the answer lists."),
         reading="The innocent reading first. The answer sets out a thesis (from preserving intellectual work to investigating how institutions produce its historical identities), six movements, the archive's founding and Capture Registry as a second history, six traditions, a graded table of eight propositions, five tests, four stages, a judgment and a reading trail.",
         es_pending={"reason": "the screen is indicated by Benjamin, Warburg, Foucault, Merton and Kuhn set beside the work; the answer marks them as affinities, not sources ('These are affinities, not evidence that Alexanarch has reproduced any of these thinkers' theories.'), and names no author for the work; the credit coding waits for the ES codebook's reading of affinity lists"},
         analysis=an, findings=fi, mt="THE LAST TWO WEEKS THROUGH 22 DECEMBER, CHATGPT — READ TO #1868, COUNTS EXACT; THE SOCKET REACHED, ITS NAME NOT GIVEN; POLYCARP AND NERO THIN",
         notes={"operator": OP, "date_basis": "the day received", "latest": LATEST,
                "source": f"rebuild/capture-registry/intake-20261222-chatgpt-two-weeks/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"], "named", NAMED, "in window", IN)
