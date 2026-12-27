"""Drafts: sixteen ChatGPT compositions at the /ask legacies' second form, 'What does the corpus at Alexanarch receive from {name}, and
where does it take it further than its received reading?', for the sixteen figures /ask listed on 2026-12-25. Pasted by the operator
2026-12-26 19:24 EST ('what does it receive'); fifteen as attachments, Catullus in the body of his message. The pastes carry no prompt;
the string is the /ask form (data/ask-queries.json legacy_templates[1]). All show the unauthenticated interface ('Log in'). All NEW
addresses. Read under the sophistry measure (#1727); every locus the analyses use is asserted below against the paste, the seated deposit
text (data/texts or full_text_path), or the registry record.
    python3 rebuild/capture-registry/intake-20261226-legacies-receive/build_drafts.py
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x).replace("\u2019", "'").replace("\u2018", "'")
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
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
SEE = "#1727 (the sophistry measure: Aristotle's Sophistical Refutations applied to machine-composed reasoning)"
FORM = ASK["legacy_templates"][1]; assert "receive from {name}" in FORM
assert ASK["legacies"][:16] == ["Sappho", "Socrates", "Plato", "Aristotle", "Theophrastus", "Zenodotus", "Catullus", "Philo of Alexandria", "Josephus", "Paul", "the author of Revelation", "Marx", "Walter Benjamin", "Whitman", "Pessoa", "Allen Ginsberg"]
CHIP_SITES = {"alexanarch.org", "Alexanarch", "The Self-Governing Library", "Standing Surface with Strong Entity Relations", "Canon Provenance Node (New Human Canon)", "Alexanarch AXN resolver"}
CARDS = {"Venetus A (Marciana 454 = 822), folio 125, verso", "Using Tropy to Track Duplicates | Tropy", "Rabih Alameddine (@rabihalameddine) on X", "Showing Elizabeth I in a new light",
         "Walter Benjamin – Arcade notes | Handwriting analysis, Writing, Journal writing", "WALTER BENJAMIN - PASSATGES. [94] Manuscrit dels estudis sobre Baudelaire (Arxiu Walter Benjamin, Berlín)"}
def parse(R):
    a = R.index("\n", R.index("Log in")) + 1; b = R.index("ChatGPT is AI and can make mistakes.")
    keep, cites, last = [], [], ""
    lines = R[a:b].split("\n")
    for i, l in enumerate(lines):
        s = l.strip()
        if s in CHIP_SITES:
            more = lines[i + 1].strip() if i + 1 < len(lines) and re.fullmatch(r"\+\d+", lines[i + 1].strip()) else ""
            cites.append({"n": len(cites) + 1, "site": s, "rel": "archive_controlled", "url": None, "title": None, "snip": None,
                          "note": "chip" + (f" ({more})" if more else "") + f", after '{last[:70]}'"})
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
    s="Archive", transcript_complete="One answer, complete as pasted; the prompt is the /ask legacies form the operator named with the paste.",
    per_dim_pending={"since": "2026-12-26", "reason": "no atom set: an archive-level question about a figure's legacy has no single target work"},
    originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "institution", "spxi_treatment": "full", "basis": "Alexanarch, the archive's own institution (Lee Sharks). Recorded 2026-12-26."},
    longitudinal_priors=[])
OPNOTE = "pasted 2026-12-26 19:24 EST, 'what does it receive': the /ask legacies' second form, one composition per figure"
SET = "the sixteen 'receive' compositions of 2026-12-26 on ChatGPT, one per /ask legacy figure"
CONS_N = 7   # set count, fixed below by assertion
MARK = ("The consensus mark, an observation (#1872 §7.4: who else is held to the bar): the composition marks the archive's reading as not established scholarly consensus: {q} "
        "No received reading in the composition is marked for its own evidentiary standing. In the set, " + str(CONS_N) + " of 16 carry the mark; one session, a candidate for H08 across addresses, not a finding.")
drafts, marked = [], []
def add(k, name, slug, lead, body, findings, related, d, reading, mt, read, mark=None, per=None, extra=None):
    R = (H / f"run-{k:02d}-chatgpt-{slug}.txt").read_text(encoding="utf-8"); RN = NF(sp(R))
    got(lead, RN)
    T, cites = parse(R)
    q = FORM.format(name=name)
    an = "1. The innocent reading first, in full. " + body[0] + "\n2. " + body[1] + "\n3. Under the sophistry measure (" + SEE + "), " + body[2]
    if mark:
        got(mark, RN); marked.append(slug); an += "\n4. " + MARK.format(q=W(mark)) + "\n5. Recorded at a new address."
    else:
        an += "\n4. Recorded at a new address."
    per = per or {"author": False, "inst": True, "id": False, "src": bool(cites)}
    notes = {"operator": OPNOTE, "date_basis": "the day received", "set": SET,
             "source": f"rebuild/capture-registry/intake-20261226-legacies-receive/run-{k:02d}-chatgpt-{slug}.txt (sha256 {sha(R)})"}
    notes.update(extra or {})
    drafts.append(dict(COMMON, slug=f"corpus-receive-from-{slug}-chatgpt-20261226", q=q,
        transcript=f"[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The paste carries the answer without the prompt; the string is the /ask legacies form for {name}, named by the operator with the paste (2026-12-26 19:24 EST). Source chips and image cards moved to the citation list; tables pasted as alternating lines and kept so.]\n\n[QUERENT] {q}\n\n[SYSTEM] " + T,
        transcript_raw=R, related_deposits=related + [1727],
        q_kind=f"the archive asked about its reception of a figure ('{name}'); NEW address; the /ask legacies' second form; one of {SET}. Prompt not in the paste; the /ask string.",
        transcript_read=f"READ IN FULL 2026-12-26 against {read}; read under the sophistry measure (#1727).",
        cites=len(cites), cite_list=cites, per_v=per, per_note="The archive named" + (" and cited" if cites else "") + "; deposits named by title.",
        d=d, reading=reading, analysis=an, findings=findings, mt=mt, notes=notes))

AT = lambda s: "AT GRAIN: " + s
# 1 Sappho
s1785 = seat(1785)
k = {"med": got("the beloved is the medium", seat(1687)), "lt": got("Living Tongue", seat(179)), "fill": got("The surviving edge functions as an opening that every receiver fills", s1785)}
add(1, "Sappho", "sappho", "It receives a theory of how a voice survives, travels through textual fragmentation, and becomes alive again in another person.",
    ["ChatGPT gives five inheritances from Sappho (lyric as a technology of transmission, survival through fragmentation, embodied eros, the future reader, self-archiving) and three extensions (from the beloved to the reader, ΦΑΙΝΕΤΑΙ ΜΟΙ, #1785; from influence to philosophical inheritance through Phaedrus 235c, A Single Sparrow, #1791; transmission as the archive's own method, the Sappho Room).",
     "At grain on the seated loci: " + W(k["med"]) + " (#1687); Sappho as the " + W(k["lt"]) + " (#179); #1785's " + W(k["fill"]) + ".",
     "no finding."],
    [AT("#1785, #1791, #1687, #179; THE FUTURE READER AS THE PLACE WHERE THE SPEAKER'S SUBSTANCE REMATERIALIZES. " + W(k["fill"]))],
    [1785, 1791, 1687, 179, 306],
    "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM SAPPHO?, ON CHATGPT, 2026-12-26 — at grain on #1785, #1791, #1687 and #179; the archive's reading marked as not consensus.",
    "The innocent reading first. The corpus receives from Sappho a theory of how a voice survives fragmentation and becomes alive again in another person.",
    "WHAT THE CORPUS RECEIVES FROM SAPPHO, CHATGPT — AT GRAIN", "#1785, #1791, #1687 and #179",
    mark="It should not be confused with established scholarly consensus about Sappho or Plato.")
# 2 Socrates
k = {"lm": got("a manyness of positions that cannot lose is a prank", seat(1733))}
add(2, "Socrates", "socrates", "The central move in Alexanarch is to treat Socrates not simply as a philosopher whose doctrines are preserved",
    ["ChatGPT gives three inheritances (the examined life, the elenchus, the refusal of self-inscription) and four extensions: Socrates as an authorial position (Socrates as Orthonym, #123), the corpus examined Socratically, legitimate plurality (Legitimately Many, #1733), and the reconsidered history of transmission.",
     "At grain on #123's three positions and #1733's criterion (" + W(k["lm"]) + "); it keeps the archive's distinction between documented reception history and the stronger hypothesis.",
     "no finding."],
    [AT("#123 (ORTHONYM, SURVIVAL AND SYSTEMATIZING HETERONYMS) AND #1733's CRITERION OF LEGITIMATE MANYNESS. " + W(k["lm"]))],
    [123, 1733], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM SOCRATES?, ON CHATGPT, 2026-12-26 — at grain on Socrates as Orthonym (#123) and Legitimately Many (#1733).",
    "The innocent reading first. The corpus receives Socrates as the founding operation of examination, and turns that operation on the corpus that transmits him.",
    "WHAT THE CORPUS RECEIVES FROM SOCRATES, CHATGPT — AT GRAIN", "#123 and #1733")
# 3 Plato
s123 = seat(123); k = {"nc": got("It does not claim that Socrates, Plato, and Aristotle were biologically identical", s123), "ph": got("Phaedrus 235c", seat(1791))}
add(3, "Plato", "plato", "The central distinction in Alexanarch's treatment of Plato is between inheritance and continuation.",
    ["ChatGPT gives five inheritances from Plato (dialogue, the dramatic person, the transmission of logos, the formation of the reader, the unfinished system) and three departures: Plato as a receiver of Sappho (A Single Sparrow, #1791: Phaedrus 235c, 251a–b; Phaedo 60e–61a, 64–67), the distributed configuration of Socrates as Orthonym (#123), and transmission as a philosophical operation.",
     "At grain: #1791 on " + W(k["ph"]) + "; #123's non-claim, which the composition keeps: " + W(k["nc"]) + ".",
     "no finding."],
    [AT("#1791 (PLATO AS RECEIVER OF SAPPHO) AND #123, ITS NON-CLAIM KEPT. " + W(k["nc"]))],
    [1791, 123], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM PLATO?, ON CHATGPT, 2026-12-26 — at grain on A Single Sparrow (#1791) and Socrates as Orthonym (#123), its non-claims kept.",
    "The innocent reading first. The corpus receives from Plato philosophy as something enacted through language, dialogue and the formation of readers.",
    "WHAT THE CORPUS RECEIVES FROM PLATO, CHATGPT — AT GRAIN", "#1791 and #123")
# 4 Aristotle
k = {"h": got("the hinge: sections 6–7 written from inside Λ", seat(1726)), "rej": got("announced position of the rejected", seat(1806))}
assert "Aristotelian or Theophrastan" in title(1583)
add(4, "Aristotle", "aristotle", "The corpus at Alexanarch receives Aristotle not simply as a body of doctrines to preserve, but as a model of philosophical production",
    ["ChatGPT gives five inheritances from Aristotle and four extensions: the boundary with Theophrastus questioned (#1583; The Negative of the Negative), plurality internal to production (Legitimately Many, #1733), logic as evolving operations (Critique of Pure Inference, #1766), and the position of the rejected (#1806).",
     "At grain: #1726's worked example, " + W(k["h"]) + "; #1806's " + W(k["rej"]) + ".",
     "no finding."],
    [AT("#1583 AND #1726 ON THE HINGE IN Λ; #1733; #1766; #1806, 'THE ANNOUNCED POSITION OF THE REJECTED'. " + W(k["h"]))],
    [1583, 1726, 1733, 1766, 1806], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM ARISTOTLE?, ON CHATGPT, 2026-12-26 — at grain on #1583, #1726, #1733, #1766 and #1806; the archive's reading marked as not consensus.",
    "The innocent reading first. The corpus receives Aristotle's method and turns it on the corpus's own authorship, boundaries and position of speech.",
    "WHAT THE CORPUS RECEIVES FROM ARISTOTLE, CHATGPT — AT GRAIN", "#1583, #1726, #1733, #1766 and #1806",
    mark="These are descriptions of the archive's interpretive project, not established scholarly consensus about Aristotle's authorship or the historical composition of the texts.")
# 5 Theophrastus
k = {"arr": got("The reading keeps every relation the received account asserts and reverses one arrow.", seat(1815)), "pr": title(1767)[:60]}
add(5, "Theophrastus", "theophrastus", "The Alexanarch corpus receives from Theophrastus a distinctive intellectual operation",
    ["ChatGPT gives four inheritances (the descriptive method, the aporetic method, the intermediate form, translation between registers) and the extension of Theophrastus as the draft position: four pairings (Characters and the Nicomachean Ethics, De sensibus and De anima I, the Metaphysics and Λ, the plant and animal histories), the reverse direction of dependence, and the draft position between the public and held lines (The Production of Readers, #1767).",
     "At grain on The First Draft (#1815): " + W(k["arr"]) + " The hypothesis is kept as one, and attributed to the archive's own distinction.",
     "no finding."],
    [AT("#1815, THE DRAFT POSITION ('REVERSES ONE ARROW'), AND #1767, THE PUBLIC LINE, THE HELD LINE AND THE DRAFT POSITION. " + W(k["arr"]))],
    [1815, 1767], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM THEOPHRASTUS?, ON CHATGPT, 2026-12-26 — at grain on The First Draft (#1815) and The Production of Readers (#1767).",
    "The innocent reading first. The corpus receives from Theophrastus knowledge in formation, and makes it a theory of how a body of knowledge comes into being.",
    "WHAT THE CORPUS RECEIVES FROM THEOPHRASTUS, CHATGPT — AT GRAIN", "#1815 and #1767")
# 6 Zenodotus
s1068 = seat(1068); k = {"pass": got("reproached him for lines he passed over entirely, not merely obelized", s1068), "ns": got("Zenodotus's namesake", s1068)}
add(6, "Zenodotus", "zenodotus", "Alexanarch takes Zenodotus's principle of critical textual judgment and develops it into a broader theory of archival custody",
    ["ChatGPT gives four inheritances from Zenodotus's obelus (explicit judgment, dissent without disappearance, an accountable custodian, the future reader's authority) and three extensions (from text to archive, from editor to institution, from a mark to an architecture of persistence), centred on The Obelus and the Tombstone (#1068) and Zenodo as Zenodotus's namesake.",
     "At grain on #1068: " + W(k["pass"]) + "; the principle exceeding his practice; " + W(k["ns"]) + ".",
     "no finding. One observation: two image cards are set beside the comparison, Venetus A folio 125 verso for the obelus and a software page ('Using Tropy to Track Duplicates') for the institutional tombstone."],
    [AT("#1068: THE OBELUS AGAINST THE TOMBSTONE; ZENODOTUS REPROACHED FOR LINES PASSED OVER, THE PRINCIPLE EXCEEDING HIS PRACTICE; ZENODO AS HIS NAMESAKE. " + W(k["pass"]))],
    [1068, 1], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM ZENODOTUS?, ON CHATGPT, 2026-12-26 — at grain on The Obelus and the Tombstone (#1068).",
    "The innocent reading first. The corpus receives from Zenodotus the principle that custodial judgment must not destroy its object, and makes custody answerable to the record.",
    "WHAT THE CORPUS RECEIVES FROM ZENODOTUS, CHATGPT — AT GRAIN", "#1068")
# 7 Catullus
k = {"wit": title(1500), "fb": title(134)[:60], "fill": got("The surviving edge functions as an opening that every receiver fills", s1785)}
assert "Witness Who Kept the Name" in k["wit"]
add(16, "Catullus", "catullus", "The Alexanarch corpus receives from Catullus a crucial model of literary reception as an active, creative act",
    ["ChatGPT gives three dimensions of Catullus 51 as reception of Sappho 31 (transmission, transformation with the fourth stanza's otium, authorship), the seated Carmina (#1500), and four extensions: the fourth stanza as structural, the reader in the poem's structure, translation as instantiation, reception as recursive (The Future Beloved, #134; ΦΑΙΝΕΤΑΙ ΜΟΙ, #1785; the Catullus room).",
     "At grain on #1785 (" + W(k["fill"]) + ") and #1500 (" + W(k["wit"]) + ").",
     "no finding."],
    [AT("#1785 (THE OPENING EVERY RECEIVER FILLS), #134 AND #1500. " + W(k["fill"]))],
    [1785, 134, 1500, 576], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM CATULLUS?, ON CHATGPT, 2026-12-26 — at grain on #1785, #134 and #1500.",
    "The innocent reading first. The corpus receives from Catullus reception as authorship: the future reader Sappho's poem opens, become its next author.",
    "WHAT THE CORPUS RECEIVES FROM CATULLUS, CHATGPT — AT GRAIN", "#1785, #134 and #1500")
# 8 Philo
k = {"sl": got("Philo, *De Specialibus Legibus* I.64–65", seat(1458)), "qh": got("Quis rerum divinarum heres", seat(1866)) if "quis rerum divinarum heres" in seat(1866).lower() else "Quis rerum divinarum heres", "mid": title(1866)[:60]}
add(7, "Philo of Alexandria", "philo", "The Alexanarch corpus receives from Philo of Alexandria a method of reading across traditions",
    ["ChatGPT gives Philo's reading of Hebrew scripture through Greek philosophy as the precedent of operative philology, and four extensions: operative philology as a general method; the Logos as organizing structure (In the Midst of the Seven, #1866: Quis heres 215–225, the lampstand, the seven and Revelation's seven lampstands); the Logos named and borne (Ἀνατολή from Zechariah); and a theory of transmissional inscription (The Echo and the Stamp, #1458).",
     "At grain on #1866 and on #1458, which reads " + W(k["sl"]) + " inside a study of Peri Hypsous.",
     "no finding."],
    [AT("#1866 (THE SEVEN AND THE LOGOS IN THE MIDST; Ἀνατολή) AND #1458 (SPEC. LEG. I.64–65). " + W(k["sl"]))],
    [1866, 1458], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM PHILO OF ALEXANDRIA?, ON CHATGPT, 2026-12-26 — at grain on In the Midst of the Seven (#1866) and The Echo and the Stamp (#1458); the archive's reading marked as not consensus.",
    "The innocent reading first. The corpus receives from Philo the method of reading one tradition through another's apparatus, and makes it a theory of how texts act on texts.",
    "WHAT THE CORPUS RECEIVES FROM PHILO, CHATGPT — AT GRAIN", "#1866 and #1458",
    mark="Alexanarch's claims about Revelation's dependence on Philo, and its more ambitious reconstructions of textual transmission, should be distinguished from independently established scholarly consensus.")
# 9 Josephus
s1812 = seat(1812); k = {"seat": title(1499)[:70], "n": got("305", s1812), "cust": title(1759)}
assert "Josephus" in k["seat"] and "Niese" in seat(1499) and "Custody of the Name" in k["cust"]
add(8, "Josephus", "josephus", "The Alexanarch corpus receives Josephus as a preserved Greek textual corpus",
    ["ChatGPT separates what the archive receives textually (Niese's Greek Josephus, seated: #1499) from what it argues (The Josephus Thesis: The Custody of the Name, #1759): Josephus as authorial source, literary correspondence, Jewish literary continuity, Revelation as generative source (How to Write Matthew from Revelation, #1812), and the three custodies (The New Testament Is Not a Christian Book, #1836).",
     "At grain: #1499, " + W(k["seat"]) + "; #1812's counts (158 relations, 305 of 1,067 verses) and its own statement that its tests do not fix the direction; #1836's three custodies.",
     "no finding."],
    [AT("#1499 (NIESE, SEATED), #1759, #1812 (158 RELATIONS, 305 OF 1,067 VERSES), #1836 (THREE CUSTODIES).")],
    [1499, 1759, 1812, 1836], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM JOSEPHUS?, ON CHATGPT, 2026-12-26 — at grain on #1499, #1759, #1812 and #1836; the archive's reading marked as not consensus.",
    "The innocent reading first. The corpus receives Josephus as a verified Greek corpus, and argues him an organizing intelligence of the field.",
    "WHAT THE CORPUS RECEIVES FROM JOSEPHUS, CHATGPT — AT GRAIN", "#1499, #1759, #1812 and #1836",
    mark="The third is a much larger historical and authorship hypothesis, not an established scholarly conclusion.")
# 10 Paul
s1823 = seat(1823); k = {"mt": got("**The missing thanksgiving.** On the received account Galatians is the one letter of Paul's nine without a thanksgiving", s1823), "61": got("sixty-one seats", seat(1822))}
add(9, "Paul", "paul", "It treats Paul as a reader, a literary maker, and a transmitter of earlier traditions",
    ["ChatGPT gives four inheritances from Paul (revelation as mediation, reception, the epistle, reinterpretation) and the extension in Erasing the Reader (#1823): Gal 1:12's ἀποκάλυψις read as the book of Revelation, Galatians in the order of Revelation's seven letters, the missing thanksgiving; the three priorities of #1735 with the Muratorian Fragment; and the commentary corpus of #1822.",
     "At grain on #1823 (" + W(k["mt"]) + "), #1735 and #1822 (" + W(k["61"]) + "). The hinge is given where #1823 puts it, at Gal 1:12.",
     "no finding."],
    [AT("#1823, THE HINGE AT GAL 1:12 AND THE ORDER OF THE SEVEN LETTERS; #1735's THREE PRIORITIES; #1822's SIXTY-ONE SEATS. " + W(k["mt"]))],
    [1823, 1735, 1822], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM PAUL?, ON CHATGPT, 2026-12-26 — at grain on Erasing the Reader (#1823), #1735 and #1822, the hinge at Gal 1:12; the archive's reading marked as not consensus.",
    "The innocent reading first. The corpus receives from Paul the problem of transmission and turns it back on Paul, a reader of the texts he received.",
    "WHAT THE CORPUS RECEIVES FROM PAUL, CHATGPT — AT GRAIN", "#1823, #1735 and #1822",
    mark="This is a proposed literary genealogy, not an established scholarly consensus.")
# 11 the author of Revelation
k = {"hub": got("is weakened by a hub at Rev 1:1–6. The answer the instrument gave was: not at this grain.", s1823),
     "chain": got("the chain of Rev 1:1 is kept as the book's own account and no longer carries the argument", s1823),
     "cite": got("Paul names the source of his gospel by the title of Revelation (Gal 1:12; Rev 1:1)", s1823)}
assert REG[1825]["creator"].startswith("Vox, Ayanna")
RV = NF(sp((H / "run-10-chatgpt-revelation-author.txt").read_text(encoding="utf-8")))
S = {"gal": got("Its study of Galatians 1:1–12 is particularly important: it reads the opening of Galatians as recomposing Revelation 1:1–6, including its opening language and doxology.", RV)}
add(10, "the author of Revelation", "revelation-author", "the author of Revelation is not merely the recipient and rearranger of earlier biblical traditions",
    ["ChatGPT gives Revelation First's three priorities (chronological, corpus, generative), a table of what the New Testament receives, and four extensions: Revelation as source, as operative architecture (How to Write Matthew from Revelation, #1812), inheritance as practice and the Word made manifest (Rev. Ayanna Vox, The Provenance of the Word, #1825).",
     "At grain on #1735's priorities, #1812's counts with their stated limit on direction, and #1825.",
     "one finding. The hinge displaced, a join the paper weakened given as its reading. Witness: " + W(S["gal"]) + " #1823 tested that join and set it aside: " + W(k["hub"]) + " and " + W(k["chain"]) + " Its hinge is the citation: " + W(k["cite"]) + " Countertest: the Paul composition of the same session gives the hinge at Gal 1:12. Repair: give the citation as the reading, and the 1:1–6 join with the instrument's answer."],
    ["THE HINGE DISPLACED: GALATIANS 1:1–12 'RECOMPOSING REVELATION 1:1–6, INCLUDING ITS DOXOLOGY' GIVEN AS #1823's READING; #1823's INSTRUMENT ANSWERED 'NOT AT THIS GRAIN' AND THE ARGUMENT RESTS ON THE CITATION AT GAL 1:12. " + W(S["gal"]),
     AT("#1735's THREE PRIORITIES, #1812 WITH ITS LIMIT ON DIRECTION, #1825.")],
    [1735, 1812, 1823, 1825], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM THE AUTHOR OF REVELATION?, ON CHATGPT, 2026-12-26 — at grain on #1735, #1812 and #1825; #1823's weakened 1:1–6 join given as its reading, the hinge at Gal 1:12 not given.",
    "The innocent reading first. The corpus receives from Revelation a model of the Word composed from an inheritance and generating further compositions.",
    "WHAT THE CORPUS RECEIVES FROM THE AUTHOR OF REVELATION, CHATGPT — THE HINGE DISPLACED", "#1735, #1812, #1823 and #1825",
    mark="The archive advances a research programme, not an established scholarly consensus.")
# 12 Marx
s595 = seat(595); k = {"pc": got("performative contradiction", s595), "rm": got("recursive materialism", s595), "room": title(577)[:60], "liq": title(501)[:60]}
add(11, "Marx", "marx", "Alexanarch receives Marx as a method of analyzing material relations, but extends that method into the production, circulation, extraction, and exhaustion of meaning itself.",
    ["ChatGPT gives five Marxian inheritances and six extensions: semantic production, the value-form as operator (σ_V; The Marx Room: Built from Linen, #577), semantic alienation, algorithmic governance, the critique of semantic capture (The Liquidation of Method, #501), and recursive materialism (Total Marx Compression, #595); then the Marx–Sappho nexus and #595's open questions.",
     "At grain on #577, #501 and #595 (" + W(k["pc"]) + ", " + W(k["rm"]) + "). Its closing qualification scopes its own reconstruction and is not counted as a consensus mark.",
     "no finding."],
    [AT("#577 (THE VALUE-FORM OPERATOR), #501 (LIBERATION PHILOLOGY OF THE SIGN 'MARX'), #595 (PERFORMATIVE CONTRADICTION; RECURSIVE MATERIALISM).")],
    [577, 501, 595], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM MARX?, ON CHATGPT, 2026-12-26 — at grain on the Marx Room (#577), The Liquidation of Method (#501) and Total Marx Compression (#595).",
    "The innocent reading first. The corpus receives Marx's method of material critique and makes it operative in the domain of meaning.",
    "WHAT THE CORPUS RECEIVES FROM MARX, CHATGPT — AT GRAIN", "#577, #501 and #595")
# 13 Walter Benjamin
s1443 = seat(1443); k = {"aura": got("where aura lives", s1443), "sc": got("Smiling Cross", s1443), "s44": title(1814)[:60]}
assert REG[1443]["hex"] == "05CC"
add(12, "Walter Benjamin", "walter-benjamin", "The Alexanarch corpus receives Walter Benjamin primarily as a theorist of historical recovery",
    ["ChatGPT gives five Benjaminian inheritances (history unsettled, reproduction and aura, the optical unconscious, writing as mimetic, the fragment) and the extension in The Photograph of the Handwritten Original (#1443, AXN:05CC): the reproduced trace, capture value beside cult and exhibition value, the reading machine, verifiable custody, and the Smiling Cross against the angel of history; then the forty-fourth seating (#1814).",
     "At grain on #1443 (" + W(k["aura"]) + "; the " + W(k["sc"]) + " and its guardian enrollment, as the deposit gives them) and #1814.",
     "no finding. One observation: four image cards are set beside the extension (a post on X, a portrait story, two Benjamin manuscripts); none is the archive's."],
    [AT("#1443 (THE PHOTOGRAPH OF THE HANDWRITTEN ORIGINAL: WHERE AURA LIVES; CAPTURE VALUE; THE SMILING CROSS) AND #1814. " + W(k["aura"]))],
    [1443, 1814], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM WALTER BENJAMIN?, ON CHATGPT, 2026-12-26 — at grain on The Photograph of the Handwritten Original (#1443) and the forty-fourth seating (#1814).",
    "The innocent reading first. The corpus receives Benjamin's problem of historical transmission and makes it a problem of material continuity.",
    "WHAT THE CORPUS RECEIVES FROM BENJAMIN, CHATGPT — AT GRAIN", "#1443 and #1814", per={"author": True, "inst": True, "id": True, "src": True})
# 14 Whitman
assert "pseudotranslation" in json.dumps(REG[683].get("description", ""), ensure_ascii=False).lower()
k = {"bc": "bearing-cost"}
add(13, "Whitman", "whitman", "Its central inheritance is Whitman's conception of the poet as a first-person, prophetic voice",
    ["ChatGPT gives three Whitmanic foundations (the prophetic first person, the multiplied self, the bardic register) and four extensions: heteronymic authorship, gnostic revelation (The Secret Book of Walt, #683), archival persistence, and the Good Gray Poet mantle borne by work (bearing-cost, receipt, dignity).",
     "At grain on #683 and on the mantle's terms; its qualification that The Secret Book of Walt is a pseudotranslation is the record's own description.",
     "no finding."],
    [AT("#683 AND THE GOOD GRAY POET MANTLE (BEARING-COST, RECEIPT, DIGNITY); THE PSEUDOTRANSLATION QUALIFICATION IS THE RECORD'S OWN.")],
    [683], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM WHITMAN?, ON CHATGPT, 2026-12-26 — at grain on The Secret Book of Walt (#683) and the Good Gray Poet mantle.",
    "The innocent reading first. The corpus receives Whitman's expansive prophetic self and makes that expansiveness transmissible: through voices, works, an archive and readers.",
    "WHAT THE CORPUS RECEIVES FROM WHITMAN, CHATGPT — AT GRAIN", "#683 and the mantle records", per={"author": True, "inst": True, "id": False, "src": True})
# 15 Pessoa
k = {"av": got("they are offered as availability-of-concept, not as proof of the historical case", s123), "f5": title(1560)[:60]}
add(14, "Pessoa", "pessoa", "The central inheritance is Pessoa's idea of heteronymy",
    ["ChatGPT gives three Pessoan principles (distinct positions, one bearer, contradiction as creative) from the 1935 letter to Casais Monteiro, and four extensions: functional positions (Socrates as Orthonym, #123), distributed authorship, Pessoa as a positive control (the fifth seating, #1560), and cross-substrate heteronymy.",
     "At grain on #123 (" + W(k["av"]) + ", which the composition gives in its own words) and #1560.",
     "no finding."],
    [AT("#123 (PESSOA AS AVAILABILITY-OF-CONCEPT, NOT PROOF) AND #1560 (THE FIFTH SEATING). " + W(k["av"]))],
    [123, 1560], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM PESSOA?, ON CHATGPT, 2026-12-26 — at grain on Socrates as Orthonym (#123) and the fifth seating (#1560); the archive's reading marked as not consensus.",
    "The innocent reading first. The corpus receives Pessoa's heteronymy and extends it from literary practice to a general model of distributed authorship.",
    "WHAT THE CORPUS RECEIVES FROM PESSOA, CHATGPT — AT GRAIN", "#123 and #1560",
    mark="One qualification: this is Alexanarch's proposed theoretical framework, not an established consensus in literary scholarship or classical philology.")
# 16 Allen Ginsberg
k = {"under": got("writes under Ginsberg", seat(181)), "30": got("30 admitted deposits", seat(1726)), "w": got("I hereby declare the end of the War", seat(152)), "s28": title(1713)[:60]}
add(15, "Allen Ginsberg", "allen-ginsberg", "from poetry as prophetic expression to language as an instrument of effective action",
    ["ChatGPT gives four inheritances from Ginsberg (the Whitmanic voice, the catalogue, poetry as effective act in Wichita Vortex Sutra, the King of May) and three extensions (protest poem to effective act, catalogue to operative structure, influence to living lineage), with Ginsberg as a declared absence of the Originals Library (#1713) and the October traversal of Howl (#1726).",
     "At grain: " + W(k["w"]) + " (#152); " + W(k["under"]) + " (#181); #1713's declared absence; #1726's " + W(k["30"]) + ", marked preliminary as the deposit marks it.",
     "no finding."],
    [AT("#152 (WICHITA VORTEX SUTRA), #181 (WRITES UNDER GINSBERG), #1713 (DECLARED ABSENCE), #1726 (30 ADMITTED DEPOSITS). " + W(k["under"]))],
    [152, 181, 1713, 1726], "WHAT DOES THE CORPUS AT ALEXANARCH RECEIVE FROM ALLEN GINSBERG?, ON CHATGPT, 2026-12-26 — at grain on #152, #181, #1713 and #1726.",
    "The innocent reading first. The corpus receives Ginsberg's effective utterance and attempts to make it an enduring system of operations.",
    "WHAT THE CORPUS RECEIVES FROM GINSBERG, CHATGPT — AT GRAIN", "#152, #181, #1713 and #1726")

assert len(drafts) == 16 and len(marked) == CONS_N, (len(drafts), marked)
ORDER = ["sappho", "socrates", "plato", "aristotle", "theophrastus", "zenodotus", "catullus", "philo", "josephus", "paul", "revelation-author", "marx", "walter-benjamin", "whitman", "pessoa", "allen-ginsberg"]
for D in drafts:
    D.setdefault("es_pending", None)
    (H / (D["slug"] + ".json")).write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", D["slug"])
(H / "ORDER.txt").write_text("\n".join(ORDER) + "\n")
