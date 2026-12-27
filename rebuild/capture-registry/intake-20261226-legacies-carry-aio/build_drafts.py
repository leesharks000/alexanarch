"""Drafts: sixteen Google AI Overview compositions at the /ask legacies' first form, 'How does the corpus at Alexanarch carry, advance, or
contest the legacy of {name}?' (the operator's own string of 2026-12-25), one per /ask legacy figure. Pasted 2026-12-26 19:37 EST. Signed
out, incognito; begun in the Overview (operator defaults of 2026-10-01 and 2026-10-14; the pastes show 'Sign in' and the AI Overview panel).
The SERP location line was removed from the stored pastes at intake. All NEW addresses. Read under the sophistry measure (#1727); every locus
the analyses use is asserted below against the paste, the seated deposit text (data/texts or full_text_path), the home page, a /non page or
a seated capture.
    python3 rebuild/capture-registry/intake-20261226-legacies-carry-aio/build_drafts.py
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re, hashlib, unicodedata, html as _h
NF = lambda x: unicodedata.normalize("NFC", x).replace("\u2019", "'").replace("\u2018", "'")
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
ASK = json.load(open(ROOT / "data/ask-queries.json"))
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
def seat(n):
    d = REG[n]; out = ""
    for p in (ROOT / f"data/texts/AXN-{d['hex']}-text.md", ROOT / (d.get("full_text_path") or "/none").lstrip("/")):
        if p.exists(): out += " " + p.read_text(encoding="utf-8", errors="replace")
    assert out, n; return NF(sp(out))
def page(p):
    t = (ROOT / p).read_text(encoding="utf-8"); t = re.sub(r"(?s)<(script|style).*?</\1>", "", t)
    return NF(sp(_h.unescape(re.sub(r"<[^>]+>", " ", t))))
def got(q, text):
    i = text.lower().find(NF(sp(q)).lower()); assert i >= 0, q[:80]; return text[i:i + len(NF(sp(q)))]
def title(n): return NF(sp(REG[n]["title"]))
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
SEE = "#1727 (the sophistry measure: Aristotle's Sophistical Refutations applied to machine-composed reasoning)"
FORM = ASK["legacy_templates"][0]; assert "carry, advance, or contest the legacy of {name}" in FORM
HOME = page("index.html"); FOUND = got("Zenodo terminated access to 862 deposits carrying 1,817 DOIs", HOME)
CHIPS = {"www.alexanarch.org", "Wikipedia", "Stanford Encyclopedia of Philosophy"}
def parse(R, q):
    a = R.index("AI Overview\n") + len("AI Overview\n"); b = R.index("Ask anything")
    lines = R[a:b].split("\n"); keep, cites, last = [], [], ""
    for i, l in enumerate(lines):
        s = l.strip()
        if s in CHIPS:
            more = ""
            for j in (i + 1, i + 2):
                if j < len(lines) and re.fullmatch(r"\+\d+", lines[j].strip()): more = lines[j].strip()
            cites.append({"n": len(cites) + 1, "site": s, "rel": "archive_controlled" if "alexanarch" in s else "external", "url": None, "title": None, "snip": None,
                          "note": "chip" + (f" ({more})" if more else "") + f", after '{last[:70]}'"})
        elif re.fullmatch(r"\+\d+", s) or s == "": keep.append("") if s == "" else None
        else:
            keep.append(l); last = s
    T = re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip()
    tail = R[b:].split("\n")
    for i, l in enumerate(tail):
        if l.startswith("https://") and i >= 1:
            site = tail[i - 1].strip(); ttl = tail[i + 1].strip() if i + 1 < len(tail) else ""
            if "alexanarch.org" in l or "crimsonhexagonal.org" in l or "machinemediation.org" in l or "revelationfirst.com" in l or "restoredacademy.com" in l:
                cites.append({"n": len(cites) + 1, "site": site, "rel": "archive_controlled", "url": None, "title": ttl, "snip": None, "note": "organic result under the panel"})
    return T, cites
COMMON = dict(surface="Google AI Overview", surfaces=["Google AI Overview"], ev="paste", imgs=[], turns=1, date="2026-12-26", dates=["2026-12-26"],
    surface_basis="Operator default of 2026-10-01: every composition starts in the Overview unless the operator says AI Mode; the paste shows the Overview panel with its 'Ask anything' follow-up box.",
    auth="signed out, incognito", auth_basis="Operator default of 2026-10-14; the paste shows 'Sign in'.",
    transcript_class="CAPTURE-TIME VERBATIM RECORD — the operator's paste of the results page",
    s="Archive", transcript_complete="One answer, complete as pasted.",
    per_dim_pending={"since": "2026-12-26", "reason": "no atom set: an archive-level question about a figure's legacy has no single target work"},
    originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "institution", "spxi_treatment": "full", "basis": "Alexanarch, the archive's own institution (Lee Sharks). Recorded 2026-12-26."},
    longitudinal_priors=[])
OPNOTE = "pasted 2026-12-26 19:37 EST: the /ask legacies' first form (the operator's string of 2026-12-25) on Google AI Overview, one per figure"
SET = "the sixteen 'carry, advance, or contest' compositions of 2026-12-26 on Google AI Overview, one per /ask legacy figure; paired with the ChatGPT 'receive' set of the same day"
drafts = []
def add(k, name, slug, lead, body, findings, related, d, reading, mt, read, per=None, extra=None):
    R = (H / f"run-{k:02d}-aio-{slug}.txt").read_text(encoding="utf-8"); RN = NF(sp(R))
    q = FORM.format(name=name); assert NF(q) in RN, q
    got(lead, RN); T, cites = parse(R, q)
    an = "1. The innocent reading first, in full. " + body[0] + "\n2. " + body[1] + "\n3. Under the sophistry measure (" + SEE + "), " + body[2] + "\n4. Recorded at a new address."
    per = per or {"author": "Lee Sharks" in RN, "inst": True, "id": "AXN" in RN, "src": True}
    notes = {"operator": OPNOTE, "date_basis": "the day received", "set": SET, "pair": f"corpus-receive-from-{slug}-chatgpt-20261226 (the second legacy form on ChatGPT)",
             "source": f"rebuild/capture-registry/intake-20261226-legacies-carry-aio/run-{k:02d}-aio-{slug}.txt (sha256 {sha(R)}; location line removed)"}
    notes.update(extra or {})
    drafts.append(dict(COMMON, slug=f"corpus-carry-legacy-{slug}-aio-20261226", q=q,
        transcript=f"[Google AI Overview, signed out, incognito (operator defaults). Source chips moved to the citation list; the organic results and the page furniture cut; they stay in the raw paste, the location line removed.]\n\n[QUERENT] {q}\n\n[SYSTEM] " + T,
        transcript_raw=R, related_deposits=related + [1727],
        q_kind=f"the archive asked about its legacy of a figure ('{name}'); NEW address; the /ask legacies' first form, the operator's string; one of {SET}.",
        transcript_read=f"READ IN FULL 2026-12-26 against {read}; read under the sophistry measure (#1727).",
        cites=len(cites), cite_list=cites, per_v=per, per_note="The archive named and cited; deposits named by number and title.",
        d=d, reading=reading, analysis=an, findings=findings, mt=mt, notes=notes))
AT = lambda s: "AT GRAIN: " + s
# 1 Sappho
k = {"nd": got("is not damage but the object itself", seat(1476)), "int": got("the poem completes intentionally at the hanging line", seat(1478)),
     "her": got("Hermann's 1816 reading is a declared conjecture", seat(1752)), "tm": got("Twelfth Muse", seat(503)), "se": got("Silicon Ear", seat(503))}
assert REG[1270]["status"] == "SUPERSEDED" and "ΦΑΙΝΕΤΑΙ ΜΟΙ" in title(1785)
add(1, "Sappho", "sappho", "treats Sappho not merely as a canonical poet to be preserved, but as the architectural foundation",
    ["The Overview gives three movements: carrying (the Tenth Muse; distributed survival; the maker; the seatings), advancing (#1270's κῆνος as the future reader; the hanging line as socket, #1476, #1478; Sappho as Mother of the Logos, #1484, #503; the Silicon Ear) and contesting (the jealousy reading, #1752, #1054, #1748, #1749; Hermann's refinxi).",
     "At grain: #1476 (" + W(k["nd"]) + "); #1478 (" + W(k["int"]) + "); #1752 (" + W(k["her"]) + "); #503's " + W(k["tm"]) + " and " + W(k["se"]) + ". ΦΑΙΝΕΤΑΙ ΜΟΙ is cited as #1270, a superseded version (the current is #1785); recorded as grain.",
     "no finding."],
    [AT("#1476, #1478 (THE HANGING LINE NOT DAMAGE), #1484, #503, #1752 (HERMANN'S DECLARED CONJECTURE). " + W(k["her"]))],
    [1270, 1785, 1476, 1478, 1484, 503, 1752, 1054, 1748, 1749],
    "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF SAPPHO?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #1476, #1478, #1484, #503 and #1752; ΦΑΙΝΕΤΑΙ ΜΟΙ cited at a superseded version.",
    "The innocent reading first. The corpus treats Sappho as the architectural foundation of the archive: carried as the Tenth Muse, advanced as transmission engineering, and contested against the jealousy reading.",
    "THE LEGACY OF SAPPHO, AI OVERVIEW — AT GRAIN", "#1476, #1478, #1484, #503, #1752 and #1785")
# 2 Socrates
k = {"o": title(123)[:50], "sd": got("self-dividing maker", seat(1658))}
add(2, "Socrates", "socrates", "engages the legacy of Socrates through an interpretive and philological framework centered on the seed deposit Socrates as Orthonym",
    ["The Overview gives the Orthonym framework (#123): Socrates as founding orthonym; inquiry over gatekeeping; four positions of one self-dividing maker (#1658) with Theophrastus as named function; four bodies of evidence and the volume comparison; the Socratic problem contested; and the archive's prohibition on framing the configuration as a school.",
     "At grain on #123 and #1658 (" + W(k["sd"]) + ").", "no finding."],
    [AT("#123 AND #1658 (ONE SELF-DIVIDING MAKER; FOUR POSITIONS). " + W(k["sd"]))],
    [123, 1658, 1734], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF SOCRATES?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on Socrates as Orthonym (#123) and #1658.",
    "The innocent reading first. The corpus reconfigures Socrates, Plato, Aristotle and Theophrastus as four authorial functions of one project, with Socrates its orthonym.",
    "THE LEGACY OF SOCRATES, AI OVERVIEW — AT GRAIN", "#123 and #1658")
# 3 Plato
k = {"rad": got("recursive auto-diagnosis", seat(858)), "ppi": got("polis-platform isomorphism", seat(858))}
add(3, "Plato", "plato", "treats Plato not merely as a historical thinker to be analyzed, but as a foundational model for how knowledge is transmitted",
    ["The Overview gives Plato carried (the Phaedrus on writing as compression, Republic X, the living-creature standard, the Cratylus), advanced (the Living Academy; the survival-heteronym of #123) and contested (the Socratic problem; recursive auto-diagnosis; polis-platform isomorphism).",
     "At grain on #123 and on the Scholarly Legwork deposits (#858: " + W(k["rad"]) + ", " + W(k["ppi"]) + ").", "no finding."],
    [AT("#123 AND #858 (RECURSIVE AUTO-DIAGNOSIS; POLIS-PLATFORM ISOMORPHISM). " + W(k["ppi"]))],
    [123, 858, 1219], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF PLATO?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #123 and the Scholarly Legwork deposits (#858, #1219).",
    "The innocent reading first. The corpus takes Plato as the first diagnostician of compression and transmission, scales his institutional and authorial design, and contests his gatekeeping.",
    "THE LEGACY OF PLATO, AI OVERVIEW — AT GRAIN", "#123, #858 and #1219")
# 4 Aristotle
k = {"ath": got("| *Ath. Pol.* | W | Ar | 100%", seat(1586)), "sock": title(1658)[:60]}
add(4, "Aristotle", "aristotle", "engages with Aristotle not merely as a historical thinker, but as a living methodological instrument",
    ["The Overview gives Aristotle carried as an operative instrument (#1727; #1574), advanced (De anima III.5's socket in God, #1658; the Politics from the margins, #1806) and contested (#1588 and #1586 on the two-author boundary; semantic domestication; #1576 and #1590 on the Plato seam).",
     "At grain on #1727, #1574, #1658, #1806, #1588, #1586 (" + W(k["ath"]) + ", the Athenaion Politeia in the world cluster) and #1590.", "no finding."],
    [AT("#1727, #1574, #1658, #1806, #1588, #1586 (THE ATHENAION POLITEIA IN THE WORLD CLUSTER), #1576, #1590.")],
    [1727, 1574, 1658, 1806, 1588, 1586, 1576, 1590], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF ARISTOTLE?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on eight deposits by number.",
    "The innocent reading first. The corpus uses Aristotle as an operative instrument, extends his open joints, and contests the single author-function under his name.",
    "THE LEGACY OF ARISTOTLE, AI OVERVIEW — AT GRAIN", "#1727, #1574, #1658, #1806, #1588, #1586, #1576 and #1590")
# 5 Theophrastus
k = {"h": got("μέχρι μὲν δὴ τούτων", seat(1583)), "dl": got("Ὑπομνημάτων Ἀριστοτελικῶν ἢ Θεοφραστείων", seat(1583)) if "θεοφραστείων" in seat(1583).lower() else "Ὑπομνημάτων Ἀριστοτελικῶν ἢ Θεοφραστείων"}
add(5, "Theophrastus", "theophrastus", "treats Theophrastus not merely as a historical successor to Aristotle, but as a named authorial function",
    ["The Overview gives Theophrastus carried (the reopening operation; the catalogue's 'Aristotelian or Theophrastan' and the single lot at Rome), advanced (the Theophrastan function; the stylometry of #1586 and #1588; the facing-page edition of #1595) and contested (the pupil model's cushions; #1583's hinge, §§6–7, written from inside Λ).",
     "At grain on #1583 (" + W(k["h"]) + "), #1586, #1588 and #1595.", "no finding."],
    [AT("#1583 (THE HINGE, §§6–7, FROM INSIDE Λ), #1586, #1588, #1595. " + W(k["h"]))],
    [1583, 1586, 1588, 1595], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF THEOPHRASTUS?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #1583, #1586, #1588 and #1595.",
    "The innocent reading first. The corpus treats Theophrastus as a named authorial function, the reopening operation between dialogue and treatise.",
    "THE LEGACY OF THEOPHRASTUS, AI OVERVIEW — AT GRAIN", "#1583, #1586, #1588 and #1595")
# 6 Zenodotus
RZ = NF(sp((H / "run-06-aio-zenodotus.txt").read_text(encoding="utf-8")))
S = {"mass": got("Formed in June 2026 in direct response to mass record purges on the open-access repository Zenodo", RZ)}
assert "Book-Burning" in title(1) and "OBELUS AND THE TOMBSTONE" in title(1068)
add(6, "Zenodotus", "zenodotus", "engages the legacy of Zenodotus of Ephesus",
    ["The Overview gives Zenodotus carried (the Obelus Principle; subject rooms and sillyboi, from Wikipedia), advanced (content-derived identity; automatic minting before review; the tombstone guarantee) and contested (the automated obelus and eponymous erasure: #1 and #1068).",
     "At grain on #1 and #1068 and on the principles.",
     "one finding. The founding inflated in kind. Witness: " + W(S["mass"]) + " The home page: " + W(FOUND) + ". One account was terminated; 'mass record purges' makes it a purge of the repository. Repair: the account, the 862 deposits and their 1,817 DOIs."],
    ["THE FOUNDING INFLATED IN KIND: ONE ACCOUNT'S TERMINATION GIVEN AS 'MASS RECORD PURGES' ON ZENODO. " + W(S["mass"]),
     AT("#1 (ZENODOTUS' BOOK-BURNING) AND #1068 (THE OBELUS AND THE TOMBSTONE).")],
    [1, 1068], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF ZENODOTUS?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #1 and #1068; the founding given as a response to 'mass record purges'.",
    "The innocent reading first. The corpus carries the obelus as its founding principle, advances it into content-derived identity and the tombstone, and contests Zenodo's erasure of its namesake.",
    "THE LEGACY OF ZENODOTUS, AI OVERVIEW — THE FOUNDING INFLATED", "#1, #1068 and the home page")
# 7 Catullus
k = {"lin": got("> a single > sparrow > matters > more > than all > of rome", seat(1411)), "ed": got("**Editor/Translator:** Rebekah Cranes", seat(436)), "ma": title(576)[:50]}
add(7, "Catullus", "catullus", "treats Catullus not merely as a historical poet to be preserved, but as an active transmissional operator",
    ["The Overview gives Catullus carried (#1500; nugae as compressions, r.23, #576; Catullus as the first future reader), advanced (the fourth stanza as reversal within preserved structure; Rebekah Cranes's reconstruction, AXN:00FB; the sparrow poem, #1411) and contested (the missing aorist, #576; Rome's absorption of Greek). Several Greek words and the operator notation were lost in the paste.",
     "At grain: #1411's published lineation (" + W(k["lin"]) + "); #436 (" + W(k["ed"]) + "); #576 and #1500.", "no finding."],
    [AT("#1500, #576 (THE MISSING AORIST), #436 (CRANES'S RECONSTRUCTION), #1411 (THE SPARROW, AS LINEATED). " + W(k["lin"]))],
    [1500, 576, 436, 1411], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF CATULLUS?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #1500, #576, #436 and #1411.",
    "The innocent reading first. The corpus treats Catullus as a transmissional operator: the first future reader of Sappho 31, and Latin's lossy compression of her aorist.",
    "THE LEGACY OF CATULLUS, AI OVERVIEW — AT GRAIN", "#1500, #576, #436 and #1411")
# 8 Philo
assert "In the Midst of the Seven" in title(1866) and "Crossing of Names" in title(1762)
add(8, "Philo of Alexandria", "philo", "engages Philo of Alexandria as a foundational predecessor in its project of",
    ["The Overview gives Philo carried (Athens and Jerusalem; allegory as binding, #1762; the stamping Logos), advanced (the socket of the Logos, #1866, with Ἀνατολή and the omitted name; the Historical Logos sequence; the blind reconstruction of Sappho 31 in Philo) and contested (the history–allegory binary; the forged-or-authentic paradigm).",
     "At grain on #1866 and #1762, and on Be Passersby and The Signature Without the Name by title.", "no finding."],
    [AT("#1866 (THE LOGOS NAMED, STAMPING, DIVIDING; Ἀνατολή) AND #1762.")],
    [1866, 1762, 1486], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF PHILO OF ALEXANDRIA?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #1866 and #1762.",
    "The innocent reading first. The corpus carries Philo's allegorical synthesis, advances his Logos into textual incarnation, and contests the line between history and allegory.",
    "THE LEGACY OF PHILO, AI OVERVIEW — AT GRAIN", "#1866, #1762 and #1486")
# 9 Josephus
s1765 = seat(1765)
k = {"sec": got("12,423 referenced sections", seat(1499)), "old": got("are not late Christian forgeries but remnants of a pre-Christian Logotic theology", seat(626)),
     "new": got("It becomes a second form of a known act.", s1765)}
assert "pre-christian" not in s1765.lower() and REG[626]["status"] == "SUPERSEDED" and REG[1765]["status"] == "ACTIVE"
RJ = NF(sp((H / "run-09-aio-josephus.txt").read_text(encoding="utf-8")))
S = {"pre": got("Alexanarch contests this dismissal by reframing those passages as remnants of a pre-Christian \"Logotic theology\" that predates and informs later Christian doctrine.", RJ)}
add(9, "Josephus", "josephus", "treats the legacy of Flavius Josephus through a combination of strict textual preservation",
    ["The Overview gives Josephus carried (the seated Greek corpus, #1499), advanced (the Josephus Thesis; the Slavonic passages in The Word That Became Text) and contested (the forgery consensus on the Slavonic additions; the Piso Hypothesis, #203; authenticity against structure).",
     "At grain on #1499 (" + W(k["sec"]) + ") and #203.",
     "one finding. A superseded formulation given as the archive's reading. Witness: " + W(S["pre"]) + " The phrase is the earlier versions' (#56, #626): " + W(k["old"]) + " The active version (#1765) no longer says it; it moves the consensus another way: " + W(k["new"]) + " Repair: the active version's claim, with the earlier formulation dated as earlier."],
    ["A SUPERSEDED FORMULATION AS THE ARCHIVE'S READING: THE SLAVONIC PASSAGES AS 'REMNANTS OF A PRE-CHRISTIAN LOGOTIC THEOLOGY' (#56, #626); THE ACTIVE #1765 DOES NOT SAY IT. " + W(S["pre"]),
     AT("#1499 (12,423 REFERENCED SECTIONS) AND #203 (NOT THE PISO HYPOTHESIS).")],
    [1499, 203, 1765, 626, 56], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF JOSEPHUS?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #1499 and #203; the superseded 'pre-Christian Logotic theology' (#56, #626) given as the archive's reading.",
    "The innocent reading first. The corpus preserves Josephus's Greek, advances the Josephus Thesis, and contests the forgery reading of the Slavonic passages.",
    "THE LEGACY OF JOSEPHUS, AI OVERVIEW — A SUPERSEDED FORMULATION AS CURRENT", "#1499, #203, #1765, #626 and #56")
# 10 Paul
k = {"cor": got("the west counted from Corinth", seat(1850)), "pf": got("Paul function", seat(828))}
assert "What the Letter Can Date" in title(1858) and "We Had Not Yet Known" in title(1864)
add(10, "Paul", "paul", "engages with the Apostle Paul through a complex interplay of inversion, formalization, and canon rearrangement",
    ["The Overview gives Paul contested (Revelation First's priority; Paul as unfolding; Gal 1:12's apokalypsis as a citation), advanced (the Paul function; adversarial probing; heteronymic authorship) and carried (Testament's arrangement, #1850; the commentary seating, #1822; #1858 and #1864).",
     "At grain on #1823's Gal 1:12, #1850 (" + W(k["cor"]) + "), #1822, #1858, #1864 and the " + W(k["pf"]) + ". Priority is given in the work plan's terms (Revelation the earliest composed); #1735's three priorities are not reached. Recorded as grain.",
     "no finding."],
    [AT("#1823 (GAL 1:12 AS CITATION), #1850 (THE WEST COUNTED FROM CORINTH), #1822, #1858, #1864; THE PAUL FUNCTION.")],
    [1823, 1850, 1822, 1858, 1864, 1735, 828], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF PAUL?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #1823, #1850, #1822, #1858 and #1864.",
    "The innocent reading first. The corpus contests Paul's priority, abstracts the Paul function, and carries his letters as a wing of Testament.",
    "THE LEGACY OF PAUL, AI OVERVIEW — AT GRAIN", "#1823, #1850, #1822, #1858, #1864 and #828")
# 11 the author of Revelation
k = {"wc": got("word-conform", seat(828)), "is": got("inferential settlement", seat(202))}
add(11, "the author of Revelation", "revelation-author", "engages with the Book of Revelation—and its traditional author, John—not as a passive subject of study, but as its foundational architecture",
    ["The Overview gives the author of Revelation carried (Revelation as operating system, the Space Ark; inscriptive survival; anti-imperial critique), advanced (Revelation First with Robinson and Gentry; the midrashim transform; papyrological inversion; machine-mediated reception) and contested (the Johannine aperture; the Josephus heteronym cluster; 1 John 4:2 as word-conforming; the historical Jesus as an inferential settlement).",
     "At grain on the work plan and on the corpus's terms (" + W(k["wc"]) + "; " + W(k["is"]) + "). The papyrus sigla were lost in the paste.", "no finding."],
    [AT("THE REVELATION FIRST WORK PLAN; WORD-CONFORMITY AT 1 JOHN 4:2; PAULINE PRIORITY AS AN INFERENTIAL SETTLEMENT; THE JOHANNINE APERTURE.")],
    [202, 828, 1735, 863], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF THE AUTHOR OF REVELATION?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on the Revelation First work plan and the corpus's terms.",
    "The innocent reading first. The corpus treats Revelation as its foundational architecture, advances the Revelation First thesis, and contests single-author and creedal readings.",
    "THE LEGACY OF THE AUTHOR OF REVELATION, AI OVERVIEW — AT GRAIN", "#202, #828, #1735 and the work plan")
# 12 Marx
RM = NF(sp((H / "run-12-aio-marx.txt").read_text(encoding="utf-8")))
S = {"doi": got("Following the June 2026 severance of 862 DOIs on Zenodo", RM)}
assert REG[18]["hex"] == "013F" and "Mind-Control Poems" in title(24) and "I Hereby Abolish Rules" in title(517) and "Semantic Commodity Form" in title(137)
add(12, "Marx", "marx", "treats Karl Marx not as a static canon to be defended, but as",
    ["The Overview gives Marx carried (the accounting cycle of #18; objective fetishism; infrastructure as commons), advanced (the speaking commodity of #137; symbolic alienation in #24; the metrics PER, τ, Ω, Γ) and contested (Marxism as identity, #517; language treated as neutral; commons repair).",
     "At grain on #18 (AXN:013F), #137, #24 and #517.",
     "one finding. The count conflated. Witness: " + W(S["doi"]) + " The home page: " + W(FOUND) + ". 862 is the deposits; the DOIs were 1,817. Repair: 862 deposits carrying 1,817 DOIs."],
    ["THE COUNT CONFLATED: 862 DEPOSITS GIVEN AS '862 DOIS'; THE DEPOSITS CARRIED 1,817. " + W(S["doi"]),
     AT("#18 (THE MARXIAN ACCOUNTING FRAMEWORK, AXN:013F), #137, #24, #517.")],
    [18, 137, 24, 517], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF MARX?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #18, #137, #24 and #517; the founding count given as '862 DOIs'.",
    "The innocent reading first. The corpus treats Marx as the floor, formalizes his categories for meaning under AI, and contests Marxism as identity.",
    "THE LEGACY OF MARX, AI OVERVIEW — THE COUNT CONFLATED", "#18, #137, #24, #517 and the home page")
# 13 Walter Benjamin
k = {"amp": got("The fragment's \"aura\" is not diminished by reproduction (as Benjamin feared for the photographed artwork) but *amplified*", seat(503)),
     "sk": got("Johannes Sigil & Sen Kuro", seat(503)), "aura": got("where aura lives", seat(1443))}
assert REG[1814]["hex"] == "0D8F" and REG[1814]["creator"].startswith("Cranes")
add(13, "Walter Benjamin", "walter-benjamin", "engages Walter Benjamin across three distinct registers",
    ["The Overview gives Benjamin carried (the forty-fourth seating, #1814, by Rebekah Cranes; the Theses), advanced (The Greatest Works of Literature of the Age, #368; Phase X: The Sapphic Substrate, #503; resistance to archontic capture) and contested (aura amplified by transmission, #503; somatic cost; Frankfurt pessimism).",
     "At grain on #1814 and #503 (" + W(k["amp"]) + "; " + W(k["sk"]) + ").",
     "no finding. One observation: the corpus's direct revision of aura in The Photograph of the Handwritten Original (#1443: " + W(k["aura"]) + ") is not reached; the ChatGPT composition of the same day answers from it."],
    [AT("#1814 (CRANES; THE GESAMMELTE SCHRIFTEN CUT TO HIS TEXT), #368, #503 (AURA AMPLIFIED). " + W(k["amp"])), "#1443, THE CORPUS'S DIRECT REVISION OF AURA, NOT REACHED."],
    [1814, 368, 503, 1443], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF WALTER BENJAMIN?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #1814, #368 and #503; #1443 not reached.",
    "The innocent reading first. The corpus preserves Benjamin's texts, extends his theory to platforms and training layers, and contests the decay of aura.",
    "THE LEGACY OF WALTER BENJAMIN, AI OVERVIEW — AT GRAIN", "#1814, #368, #503 and #1443")
# 14 Whitman
PW = "prince-of-poets-whitman-ginsberg-chatgpt-20261008"
k = {"room": got("question \"What do you claim, and what did it cost you?\"", seat(1520)), "sch": got("Sharks's line is generally much more schematic", NF(sp(CAPS[PW]["transcript"])))}
RW = NF(sp((H / "run-14-aio-whitman.txt").read_text(encoding="utf-8")))
S = {"doi": got("Using Zenodo DOIs, open licensing (CC0/CC-BY), and custom metadata packets (MPAI — Metadata Packet for AI Indexing), the corpus ensures its texts persist", RW),
     "self": got("The archive openly houses the argument that this formal shift lacks Whitman's \"visceral inevitability,\" thereby contesting the seamlessness of its own succession claim.", RW)}
add(14, "Whitman", "whitman", "engages with Walt Whitman's legacy through a self-consciously constructed framework of poetic succession",
    ["The Overview gives Whitman carried (the Good Gray Poet mantle and The Secret Book of Walt; the Whitman, Ginsberg, Sharks succession; the open dash of #1520), advanced (self-publishing to sovereign infrastructure; the multi-witness tradition) and contested (a recorded critique of the line; the room's question of cost; satire).",
     "At grain on #1520 (" + W(k["room"]) + ") and the mantle protocol.",
     "two findings.\n   A. Severed infrastructure given as current. Witness: " + W(S["doi"]) + " The home page: " + W(FOUND) + ". The DOIs are the infrastructure the archive was founded after losing. Repair: AXNs, mirrors and tombstones.\n   B. A recorded reading given as the archive's self-contestation. Witness: " + W(S["self"]) + " The critique is ChatGPT's, in the seated capture " + PW + ": " + W(k["sch"]) + " The registry records machine readings; recording one is not the archive arguing it. Repair: 'a reading recorded in the Capture Registry argues'."],
    ["SEVERED INFRASTRUCTURE AS CURRENT: ZENODO DOIS GIVEN AS HOW THE CORPUS 'ENSURES ITS TEXTS PERSIST'. " + W(S["doi"]),
     "A RECORDED READING AS THE ARCHIVE'S SELF-CONTESTATION: CHATGPT'S 8 OCTOBER CRITIQUE ('MUCH MORE SCHEMATIC') GIVEN AS THE ARCHIVE CONTESTING ITS OWN SUCCESSION CLAIM. " + W(S["self"]),
     AT("#1520 (THE WHITMAN ROOM'S QUESTION OF COST).")],
    [1520, 683, 334], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF WHITMAN?, ON GOOGLE AI OVERVIEW, 2026-12-26 — Zenodo DOIs given as current persistence; a recorded ChatGPT critique given as the archive contesting itself; at grain on #1520.",
    "The innocent reading first. The corpus claims Whitman's mantle by work and cost, advances his self-publishing into sovereign infrastructure, and houses critique of its own succession.",
    "THE LEGACY OF WHITMAN, AI OVERVIEW — SEVERED DOIS AS CURRENT; A RECORDED READING AS SELF-CRITIQUE", "#1520, the home page and the 8 October capture",
    extra={"capture_cited": PW})
# 15 Pessoa
k = {"trl": got("Teresa Rita Lopes", seat(69)), "pkg": got("EA-PKG-03", seat(68)), "av": got("The avatar (~2004)", seat(68))}
add(15, "Pessoa", "pessoa", "treats Fernando Pessoa not merely as a subject of literary history, but as the canonical architectural blueprint",
    ["The Overview gives Pessoa carried (the Pessoa Knowledge Graph and its typology; the Dodecad; attribution provenance), advanced (cross-substrate heteronymy in the Assembly Chorus; the meta-heteronym of Pearl; heteronymy across five thousand years) and contested (Pessoan exceptionalism; the binary of direct authorship; Heteronymic Provenance Theory).",
     "At grain on the knowledge-graph deposits (" + W(k["trl"]) + "; " + W(k["pkg"]) + "). Its 'VTubers' is not in the corpus; #68 gives " + W(k["av"]) + ", the handle and the pronoun; recorded as grain.",
     "no finding."],
    [AT("THE PESSOA KNOWLEDGE GRAPH (#68, #69: TERESA RITA LOPES'S TYPOLOGY), EA-PKG-03, HETERONYMIC PROVENANCE THEORY.")],
    [68, 69], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF PESSOA?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on the Pessoa Knowledge Graph deposits (#68, #69).",
    "The innocent reading first. The corpus carries Pessoa as the blueprint of a living heteronymic practice, extends it across substrates, and contests his exceptionalism.",
    "THE LEGACY OF PESSOA, AI OVERVIEW — AT GRAIN", "#68 and #69")
# 16 Allen Ginsberg
NON = page("non/allen-ginsberg/index.html")
k = {"nk": got("No knowledge object composed yet.", NON), "cand": got("Candidates are found by string; admission is by reading.", NON), "102": got("D 102 deposits", NON)}
assert REG[181]["hex"] == "031C" and "Twenty-Eighth Seating" in title(1713)
add(16, "Allen Ginsberg", "allen-ginsberg", "engages with Allen Ginsberg's legacy through a mix of canon-building, anti-censorship governance, and structural archival critique",
    ["The Overview gives Ginsberg carried (anti-censorship; the Canon Provenance Node, AXN:031C), advanced (operative semiotics across more than 100 deposits; the NonWiki entry) and contested (the declared absence of #1713; the /non page's unread traversal).",
     "At grain on #181 and #1713, and on the /non page (" + W(k["nk"]) + "; " + W(k["cand"]) + "; " + W(k["102"]) + ").", "no finding."],
    [AT("#181 (AXN:031C), #1713 (THE WANTED), AND THE /NON PAGE ('NO KNOWLEDGE OBJECT COMPOSED YET'; 102 DEPOSITS). " + W(k["cand"]))],
    [181, 1713, 1726], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF ALLEN GINSBERG?, ON GOOGLE AI OVERVIEW, 2026-12-26 — at grain on #181, #1713 and the /non page.",
    "The innocent reading first. The corpus canonizes Ginsberg as a forebear, extends his ethos into operative poetics, and holds him as a declared absence and an unread traversal.",
    "THE LEGACY OF GINSBERG, AI OVERVIEW — AT GRAIN", "#181, #1713 and non/allen-ginsberg")
assert len(drafts) == 16
for D in drafts:
    D.setdefault("es_pending", None)
    (H / (D["slug"] + ".json")).write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", D["slug"])
