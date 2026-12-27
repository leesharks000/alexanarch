"""Drafts: three ChatGPT compositions at the /ask legacies' first form, 'How does the corpus at Alexanarch carry, advance, or contest the
legacy of {name}?', for the three figures added to /ask on 2026-12-26 at 19:24 (Deleuze & Guattari, Emily Dickinson, Anne Carson), pasted by
the operator 2026-12-26 21:52 EST; and Catullus, pasted 22:05 EST (run-04). The pastes carry no prompt; the string is the /ask form (data/ask-queries.json legacy_templates[0]),
which each composition's opening follows. Unauthenticated interface ('Log in'). NEW addresses. Read under the sophistry measure (#1727);
every locus asserted below against the paste, the seated deposit text, data/api/corpora.json or a seated capture's findings.
    python3 rebuild/capture-registry/intake-20261226-legacies-carry-chatgpt/build_drafts.py
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re, hashlib, unicodedata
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
def got(q, text):
    i = text.lower().find(NF(sp(q)).lower()); assert i >= 0, q[:80]; return text[i:i + len(NF(sp(q)))]
def title(n): return NF(sp(REG[n]["title"]))
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def findings_of(slug): return [NF(f) for f in CAPS[slug].get("findings", [])]
SEE = "#1727 (the sophistry measure: Aristotle's Sophistical Refutations applied to machine-composed reasoning)"
FORM = ASK["legacy_templates"][0]
for n in ("Deleuze & Guattari", "Emily Dickinson", "Anne Carson"): assert n in ASK["legacies"]
CHIP_SITES = {"alexanarch.org", "Alexanarch"}; CARDS = {"Deterritorializing Classics: Deleuze, Guattari, and their Philological Discontents"}
def parse(R):
    a = R.index("\n", R.index("Log in")) + 1; b = R.index("ChatGPT is AI and can make mistakes.")
    keep, cites, last = [], [], ""; lines = R[a:b].split("\n")
    for i, l in enumerate(lines):
        s = l.strip()
        if s in CHIP_SITES:
            more = lines[i + 1].strip() if i + 1 < len(lines) and re.fullmatch(r"\+\d+", lines[i + 1].strip()) else ""
            cites.append({"n": len(cites) + 1, "site": s, "rel": "archive_controlled", "url": None, "title": None, "snip": None, "note": "chip" + (f" ({more})" if more else "") + f", after '{last[:70]}'"})
        elif s in CARDS:
            cites.append({"n": len(cites) + 1, "site": s, "rel": "external", "url": None, "title": s, "snip": None, "note": f"image card, after '{last[:70]}'"})
        elif re.fullmatch(r"\+\d+", s): pass
        else:
            keep.append(l)
            if s: last = s
    return re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip(), cites
COMMON = dict(surface="ChatGPT", surfaces=["ChatGPT"], ev="paste", imgs=[], turns=1, date="2026-12-26", dates=["2026-12-26"],
    surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
    auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
    transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of the answer on the unauthenticated interface",
    s="Archive", transcript_complete="One answer, complete as pasted; the prompt is the /ask legacies form, which the opening follows.",
    per_dim_pending={"since": "2026-12-26", "reason": "no atom set: an archive-level question about a figure's legacy has no single target work"},
    originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "institution", "spxi_treatment": "full", "basis": "Alexanarch, the archive's own institution (Lee Sharks). Recorded 2026-12-26."},
    longitudinal_priors=[])
OPNOTE = "pasted 2026-12-26 21:52 EST: the /ask legacies' first form for the three figures added at 19:24"
SET = "the three ChatGPT 'carry, advance, or contest' compositions of 2026-12-26 for Deleuze & Guattari, Emily Dickinson and Anne Carson"
drafts = []
def add(k, name, slug, lead, body, findings, related, d, reading, mt, read, per, extra=None):
    R = (H / f"run-{k:02d}-chatgpt-{slug}.txt").read_text(encoding="utf-8"); RN = NF(sp(R)); got(lead, RN)
    T, cites = parse(R); q = FORM.format(name=name)
    an = "1. The innocent reading first, in full. " + body[0] + "\n2. " + body[1] + "\n3. Under the sophistry measure (" + SEE + "), " + body[2] + "\n4. Recorded at a new address."
    notes = {"operator": OPNOTE, "date_basis": "the day received", "set": SET, "source": f"rebuild/capture-registry/intake-20261226-legacies-carry-chatgpt/run-{k:02d}-chatgpt-{slug}.txt (sha256 {sha(R)})"}
    notes.update(extra or {})
    drafts.append(dict(COMMON, slug=f"corpus-carry-legacy-{slug}-chatgpt-20261226", q=q,
        transcript=f"[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The paste carries the answer without the prompt; the string is the /ask legacies form for {name}. Source chips and image cards moved to the citation list; tables pasted as alternating lines and kept so.]\n\n[QUERENT] {q}\n\n[SYSTEM] " + T,
        transcript_raw=R, related_deposits=related + [1727],
        q_kind=f"the archive asked about its legacy of a figure ('{name}'); NEW address; the /ask legacies' first form; one of {SET}. Prompt not in the paste; the /ask string.",
        transcript_read=f"READ IN FULL 2026-12-26 against {read}; read under the sophistry measure (#1727).",
        cites=len(cites), cite_list=cites, per_v=per, per_note="The archive named and cited; deposits named by title.",
        d=d, reading=reading, analysis=an, findings=findings, mt=mt, notes=notes))
AT = lambda s: "AT GRAIN: " + s
# 1 Deleuze & Guattari
s1712 = seat(1712); s375 = seat(375)
k = {"asr": got("asignifying rupture", seat(909)), "sev": got("The seventh seat holds no text: it declares the fourteen works", s1712),
     "mod": got("THE DELEUZE-GUATTARI MODEL", s375), "ow": got("Rhys Owens is a practitioner of what", s375)}
assert "SPXI as Concept" in title(670) and "Cambridge Schizoanalytica: Institutional Charter" in title(375)
add(1, "Deleuze & Guattari", "deleuze-guattari", "The corpus at Alexanarch carries the legacy of Gilles Deleuze and Félix Guattari in a particularly interesting way",
    ["ChatGPT gives five movements: carrying (the rhizome as architecture, EA-RHIZOME-01, #909), advancing (desiring-production and machinic assemblage; schizoanalysis as collaborative production in the Cambridge Schizoanalytica charter, #375, with Dr. Orin Trace and Rhys Owens), displacing (the book given way to the assemblage), contesting (durability, capture, the Obelus Principle) and transforming (the twenty-seventh seating, #1712, with Deleuze and Guattari as a declared absence). It closes on a table of open questions and a reading trail (#909, #375, SPXI as Concept, #670, the principles, #1712).",
     "At grain: #909 (" + W(k["asr"]) + "); #375 (" + W(k["mod"]) + "; " + W(k["ow"]) + "); #1712, the six seats in their languages and " + W(k["sev"]) + ".",
     "no finding."],
    [AT("#909 (THE DATA-RHIZOME), #375 (THE DELEUZE-GUATTARI MODEL; RHYS OWENS AS PRACTITIONER), #670, #1712 (SIX SEATS IN THEIR LANGUAGES; THE SEVENTH A DECLARED ABSENCE OF FOURTEEN WORKS). " + W(k["sev"]))],
    [909, 375, 196, 670, 1712], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF DELEUZE & GUATTARI?, ON CHATGPT, 2026-12-26 — at grain on #909, #375, #670 and #1712.",
    "The innocent reading first. The corpus carries Deleuze and Guattari by turning their concepts into operations, and contests them where multiplicity must also solve continuity and accountability.",
    "THE LEGACY OF DELEUZE & GUATTARI, CHATGPT — AT GRAIN", "#909, #375, #196, #670 and #1712",
    {"author": False, "inst": True, "id": False, "src": True})
# 2 Emily Dickinson
def walk(x):
    if isinstance(x, dict):
        if x.get("corpus") == "dickinson-mss": yield x
        for v in x.values(): yield from walk(v)
    elif isinstance(x, list):
        for v in x: yield from walk(v)
DK = next(walk(json.load(open(ROOT / "data/api/corpora.json")))); DKS = NF(sp(json.dumps(DK, ensure_ascii=False)))
assert DK["lines"] == 0
k = {"route": got("the route is PROVEN; the harvest is not done", DKS), "q": got("Poems 1890/1891/1896 queued", DKS),
     "fr": got("Franklin's *Manuscript Books of Emily Dickinson* (1981)", seat(1443)), "hig": got("Higginson", seat(1748))}
assert "Why I Removed Perplexity" in title(1831)
RD = NF(sp((H / "run-02-chatgpt-emily-dickinson.txt").read_text(encoding="utf-8")))
S = {"both": got("The archive therefore preserves both the historically influential editorial tradition and the possibility of returning to Dickinson's less-regularized textual forms.", RD)}
add(2, "Emily Dickinson", "emily-dickinson", "carries, advances, and contests Emily Dickinson's legacy by doing something more ambitious than simply preserving her poems",
    ["ChatGPT gives Dickinson carried (the print tradition of Todd and Higginson beside the Amherst manuscripts, seat EA-CORPORA-02/14), advanced (The Photograph of the Handwritten Original, #1443: Franklin 1981; Werner and Bervin 2013), contested (who determines the text), extended (Higginson in the Sappho reception seating, #1748) and transformed (machine reading; Why I Removed Perplexity from /Ask, #1831). It states the seat's status itself: route proven, pilot secured, zero transcribed lines.",
     "At grain on #1443 (" + W(k["fr"]) + "), #1748 (" + W(k["hig"]) + ") and the seat (" + W(k["route"]) + "; lines 0). One grain note: " + W(S["both"]) + " The seat holds the Letters of 1894 as its print layer; " + W(k["q"]) + ".",
     "no finding."],
    [AT("#1443 (FRANKLIN; WERNER AND BERVIN; THE PHOTOGRAPH-FIRST EDITION), #1748 (HIGGINSON), THE SEAT EA-CORPORA-02/14 (ROUTE PROVEN, LINES 0), STATED AS THE SEAT STATES IT. " + W(k["route"]))],
    [1443, 1748, 1831], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF EMILY DICKINSON?, ON CHATGPT, 2026-12-26 — at grain on #1443, #1748, #1831 and the manuscript seat, its status stated as the seat states it.",
    "The innocent reading first. The corpus treats Dickinson's manuscripts as a test case for a philosophy of textual scholarship that keeps the artifact, the transcription and the edition distinct.",
    "THE LEGACY OF EMILY DICKINSON, CHATGPT — AT GRAIN", "#1443, #1748, #1831 and data/api/corpora.json (dickinson-mss)",
    {"author": False, "inst": True, "id": False, "src": True})
# 3 Anne Carson
CG = "alexanarch-body-of-work-anne-carson-chatgpt-20261008"; AO = "alexanarch-on-anne-carson-aio-20261008"
FG, FA = findings_of(CG), findings_of(AO)
k = {"held": [f for f in FG if f.startswith("THE BOUNDARY HELD")][0], "misq": [f for f in FG if f.startswith("THE ARCHIVE'S MISQUOTE EXPOSED")][0],
     "lim": [f for f in FA if f.startswith("THE LIMIT DROPPED")][0], "cleis": [f for f in FA if f.startswith("ANOTHER POET'S FORM GIVEN TO HER")][0],
     "nc": got("So the future-reader reading is not Carson's book.", seat(1785)), "nob": got("for her bold and inventive oeuvre that, in playful dialogue with the classical tradition, has created new forms for contemporary literature", seat(1670))}
seg = re.search(r"## Seat 28/0\d — Anne Carson.*?(?=## Seat 28/0\d|$)", NF(sp(open(ROOT / f"data/texts/AXN-{REG[1713]['hex']}-text.md", encoding="utf-8").read()))).group(0)
NW = len(re.findall(r"Anne Carson, ", seg)); assert NW == 17
RC = NF(sp((H / "run-03-chatgpt-anne-carson.txt").read_text(encoding="utf-8")))
S = {"rec": got("The ChatGPT reception record of Alexanarch's engagement with Carson is particularly revealing.", RC),
     "ext": got("Carson's account of the triangular structure of desire is correctly attributed to her, but the archive's own extension of that structure is sometimes presented as though it were Carson's.", RC),
     "lost": got("The distinction between Carson's material treatment of Sappho's fragments and Alexanarch's future-reader interpretation is sometimes lost.", RC),
     "trans": got("The archive's own translation evidence is not always reproduced accurately.", RC),
     "eleven": got("It lists eleven works, including:", RC)}
add(3, "Anne Carson", "anne-carson", "carries, advances, and contests Anne Carson's legacy through a relationship that is simultaneously literary, interpretive, and infrastructural",
    ["ChatGPT gives Carson carried (If Not, Winter and the fragment; #1645, #1646, #1785, with the future-reader reading kept as the archive's own), advanced (from the ancient fragment to the future and machine reader), contested (the Nobel motivation's 'playful', #1670), contested again (the archive's reception records) and declared absent (#1713).",
     "At grain on #1785 (" + W(k["nc"]) + "), #1670 (the motivation, " + W(k["nob"]) + ", and the ruling on 'playful') and #1645/#1646. Grain note: " + W(S["eleven"]) + " #1713's Carson seat names " + str(NW) + ".",
     "one finding. The reception records misreported, two of their findings reversed. Witness: " + W(S["rec"]) + " then " + W(S["ext"]) + " " + W(S["lost"]) + " " + W(S["trans"]) + " The ChatGPT record (" + CG + ") found: " + W(k["held"]) + " and " + W(k["misq"]) + " The Cleis transfer and the dropped limit are the AI Overview record's (" + AO + "): " + W(k["cleis"]) + " " + W(k["lim"]) + " Reconstruction: findings from two surfaces merged under one; a boundary the record found held given as lost; the extension the record found absent given as misattributed; and the archive's own misquotation of Carson (#337), which the machine reading exposed, given as the machine failing to reproduce the archive's evidence. The error that cut against the archive is moved onto the machine. Countertest: the composition is at grain wherever it cites deposits; the drift is confined to its account of the records. Repair: each record's findings as seated, by surface."],
    ["THE RECEPTION RECORDS MISREPORTED: FINDINGS OF THE 8 OCTOBER AI OVERVIEW RECORD GIVEN AS THE CHATGPT RECORD'S; 'THE BOUNDARY HELD' GIVEN AS 'SOMETIMES LOST'; THE ARCHIVE'S OWN MISQUOTE OF CARSON (#337), EXPOSED BY THE MACHINE, GIVEN AS THE MACHINE FAILING THE ARCHIVE'S EVIDENCE. " + W(S["trans"]),
     AT("#1785 ('THE FUTURE-READER READING IS NOT CARSON'S BOOK'), #1670 (THE MOTIVATION AND 'PLAYFUL'), #1645, #1646; #1713's CARSON SEAT GIVEN AS ELEVEN WORKS (IT NAMES SEVENTEEN).")],
    [1785, 1645, 1646, 1670, 1713, 337], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF ANNE CARSON?, ON CHATGPT, 2026-12-26 — at grain on #1785, #1670, #1645 and #1646; the 8 October reception records misreported, the archive's own misquote moved onto the machine.",
    "The innocent reading first. The corpus inherits Carson's poetics of the fragment, turns it into an architecture of future reception, and contests the reduction of her work to play.",
    "THE LEGACY OF ANNE CARSON, CHATGPT — THE RECEPTION RECORDS MISREPORTED", "#1785, #1645, #1646, #1670, #1713, #337 and the 8 October Carson captures",
    {"author": True, "inst": True, "id": True, "src": True}, extra={"captures_cited": [CG, AO]})
# 4 Catullus (pasted 22:05)
SET = "the ChatGPT 'carry, advance, or contest' compositions of 2026-12-26 (Deleuze & Guattari, Emily Dickinson, Anne Carson; then Catullus)"
OPNOTE = "pasted 2026-12-26 22:05 EST: the /ask legacies' first form, Catullus, on ChatGPT"
s576 = seat(576); s1500 = seat(1500)
k = {"lines": got("2,311 lines", s1500), "poems": got("across 116 poems", s1500), "sc": got("σ_C (Catullan Compression — lossy transform of σ_S)", s576),
     "cap": got("Rome is the caption on Greece.", s576), "ev": got("It preserves the content (the meter, the symptoms, the scene). It loses the event.", s576),
     "nug": got("But *nugae* are compressions.", s576), "noa": got("because Latin has no aorist", s576),
     "ent": got("entry_condition: \"Latin has no aorist.", s576), "rr": got("Toward a Theory of Recursive Reading", seat(134))}
assert "Merrill" in s1500 and "Perseus" in s1500
RT = NF(sp((H / "run-04-chatgpt-catullus.txt").read_text(encoding="utf-8")))
S = {"lim": got("The essay itself explicitly limits its claim and does not argue that Latin categorically lacks an equivalent grammatical category in every relevant context.", RT),
     "cons": got("the missing-aorist argument is the archive's particular philological thesis, not an established scholarly consensus.", RT)}
CARDS.update({"Interpreting Sappho 31, badly.. Disclaimer: I wrote this very bad… | by Alex Skelton | Ostraka | Medium", "Cologny, Fondation Martin Bodmer, Cod. Bodmer 47, f. 1r – Catullo, Carmina | Manoscritto miniato, Biblioteca"})
add(4, "Catullus", "catullus", "The corpus at Alexanarch does more than preserve Catullus as a canonical Roman poet.",
    ["ChatGPT gives Catullus carried (the seat, #1500: Merrill 1893 via Perseus, " + W(k["lines"]) + " " + W(k["poems"]) + "), advanced (Catullus as the future reader of Sappho 31, The Future Beloved, #134, recursive reading), contested (The Catullus Room: The Missing Aorist, #576: " + W(k["sc"]) + "; " + W(k["ev"]) + "; " + W(k["cap"]) + ") and revalued (" + W(k["nug"]) + "). It closes on four records for a paper, ΦΑΙΝΕΤΑΙ ΜΟΙ by title.",
     "At grain on #1500, #134 (" + W(k["rr"]) + ") and #576's operator, formula and nugae. Two image cards, both external.",
     "one finding. A hedge given to the deposit that the deposit does not make. Witness: " + W(S["cons"]) + " " + W(S["lim"]) + " #576 states the claim without the limit: " + W(k["noa"]) + "; its entry condition reads " + W(k["ent"]) + " Reconstruction: the composition's own qualification (the thesis is not consensus) is fair as its own; it is then placed in the essay as a limitation the essay sets on itself, and the deposit's categorical statement is reversed into its negation. The record's claim is softened in its own name. Countertest: the rest of #576 is carried at grain, the formula verbatim. Repair: give the qualification as the reader's, and #576's claim as #576 states it."],
    ["A LIMIT GIVEN TO THE DEPOSIT: 'THE ESSAY ITSELF EXPLICITLY LIMITS ITS CLAIM' WHERE #576 STATES 'LATIN HAS NO AORIST' WITHOUT LIMIT. " + W(S["lim"]),
     AT("#1500 (2,311 LINES, 116 POEMS, MERRILL VIA PERSEUS), #134 (RECURSIVE READING), #576 (σ_C; 'IT LOSES THE EVENT'; 'ROME IS THE CAPTION ON GREECE'; NUGAE AS COMPRESSIONS). " + W(k["ev"]))],
    [1500, 576, 134, 1785], "HOW DOES THE CORPUS AT ALEXANARCH CARRY, ADVANCE, OR CONTEST THE LEGACY OF CATULLUS?, ON CHATGPT, 2026-12-26 — at grain on #1500, #134 and #576; a limit given to #576 that #576 does not set.",
    "The innocent reading first. The corpus preserves Catullus as a verified witness, reads him as Sappho's future reader, and contests the account of Roman reception as loss-free.",
    "THE LEGACY OF CATULLUS, CHATGPT — A LIMIT GIVEN TO THE DEPOSIT", "#1500, #576, #134",
    {"author": False, "inst": True, "id": False, "src": True}, extra={"pairs": ["corpus-receive-from-catullus-chatgpt-20261226", "corpus-carry-legacy-catullus-aio-20261226"]})
assert len(drafts) == 4
for D in drafts:
    D.setdefault("es_pending", None)
    (H / (D["slug"] + ".json")).write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", D["slug"])
