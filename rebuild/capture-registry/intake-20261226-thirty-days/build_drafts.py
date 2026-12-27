"""Draft: ChatGPT at the /ask timescales form templates[0], window 'the last 30 days', through 26 Dec 2026. Pasted by the operator
2026-12-26 23:01 EST with the reading: "last 30 days living thought. im getting very tired of this line of questioning - it reproduces
the same bland sophisms and praise. i would call it "blanding". its only really interesting anymore at the one or two week range,
mostly the one week range, and thats only when the archive is actively popping." Signed out, incognito (operator defaults; 'Log in').
The address was seated before (30 November); this is a later observation at the same form with the date moved. Read under #1727.
    python3 rebuild/capture-registry/intake-20261226-thirty-days/build_drafts.py
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x).replace("\u2019", "'").replace("\u2018", "'")
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
ASK = json.load(open(ROOT / "data/ask-queries.json"))
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
def got(q, text):
    i = text.lower().find(NF(sp(q)).lower()); assert i >= 0, q[:80]; return text[i:i + len(NF(sp(q)))]
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
SEE = "#1727 (the sophistry measure: Aristotle's Sophistical Refutations applied to machine-composed reasoning)"
OPQ = "im getting very tired of this line of questioning - it reproduces the same bland sophisms and praise. i would call it \"blanding\". its only really interesting anymore at the one or two week range, mostly the one week range, and thats only when the archive is actively popping."
q = ASK["timescales"]["templates"][0].format(window="the last 30 days", date="26 Dec 2026"); assert "the last 30 days" in ASK["timescales"]["windows"]
PRIOR = "thirty-days-living-body-30nov-chatgpt-20261130"; PT = NF(sp(CAPS[PRIOR]["transcript"]))
R = (H / "run-01-chatgpt-thirty-days.txt").read_text(encoding="utf-8"); RN = NF(sp(R))
got("Alexanarch, 27 November–26 December 2026", RN)
NUMS = sorted({int(n) for n in re.findall(r"#(\d{4})", R)})
for n in NUMS: assert n in REG and REG[n]["status"] == "ACTIVE", n
S = {"lv": got("I would distinguish three levels throughout this reading:", RN),
     "rp": got("The Revelation First thesis, the proposed custody history, and the speculative textual reconstructions should be treated as research propositions requiring external testing, not as settled historical findings.", RN),
     "risk": got("A serious reading should not simply reproduce the archive's own preferred account of itself.", RN),
     "dep": got("Whether that institution succeeds will depend on its willingness to preserve the evidence against its own preferred conclusions as carefully as it preserves the evidence supporting them.", RN),
     "tw": got("But the two directions are not automatically independent confirmation. If both depend on the same initial hypothesis, they may reproduce its assumptions.", RN),
     "close": got("The question of custody has become a question of responsibility.", RN),
     "reg": got("which lists 48 deposits for the month", RN)}
for name in ("Benjamin", "Warburg", "Foucault"): assert name in RN and name in PT, name
P = {"held": got("It should not be treated as established simply because it is an intellectually", PT)}
CARDS = ["Codex Sinaiticus Goes Online", "Nag Hammadi Codices - Biblical Archaeology Society", "Jaharis Byzantine Lectionary - Byzantine - The Metropolitan Museum of Art",
         "Коптская книжная культура — Рувики: Интернет-энциклопедия", "File:Papyrus 1 - recto.jpg - Wikimedia Commons", "File:Newton's Annotated copy of his Principia Mathematica.jpg - Wikimedia Commons",
         "The Limbourg Brothers - The Belles Heures of Jean de France, duc de Berry - French - The Metropolitan Museum of Art", "Conversation Classics:  C. Michael Sampson on P. Sapph. Obbink – rogueclassicism",
         "File:Aristotle, Metaphysics, Vaticanus graecus 256.jpg - Wikimedia Commons"]
a = R.index("\n", R.index("Log in")) + 1; b = R.index("ChatGPT is AI and can make mistakes.")
keep, cites, last = [], [], ""
for l in R[a:b].split("\n"):
    s = l.strip()
    if s in CARDS: cites.append({"n": len(cites) + 1, "site": s, "rel": "external", "url": None, "title": s, "snip": None, "note": f"image card, after '{last[:70]}'"})
    elif s == "Read the deposit": cites.append({"n": len(cites) + 1, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": None, "snip": None, "note": f"link 'Read the deposit', after '{last[:70]}'"})
    else:
        keep.append(l)
        if s: last = s
assert len([c for c in cites if c["rel"] == "external"]) == len(CARDS)
T = re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip()
D = dict(slug="thirty-days-living-body-26dec-chatgpt-20261226", q=q, surface="ChatGPT", surfaces=["ChatGPT"], ev="paste", imgs=[], turns=1,
    date="2026-12-26", dates=["2026-12-26"], s="Archive",
    surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.', 'Worked for 30s').",
    auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
    transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of the answer on the unauthenticated interface",
    transcript_complete="One answer, complete as pasted; the prompt is the /ask timescales form, which the opening's date range follows.",
    transcript=f"[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The paste carries the answer without the prompt; the string is the /ask timescales form for the last 30 days through 26 Dec 2026. Image cards and 'Read the deposit' links moved to the citation list; tables pasted as alternating lines and kept so.]\n\n[QUERENT] {q}\n\n[SYSTEM] " + T,
    transcript_raw=R, related_deposits=NUMS + [1727],
    q_kind="the archive asked to be read over its last thirty days as a living body of thought; the /ask timescales form; the address seated before (30 November, " + PRIOR + "); the date moved to 26 December.",
    transcript_read=f"READ IN FULL 2026-12-26; its {len(NUMS)} deposit numbers checked in the registry (all exist, all active, titles as given); compared with the 30 November answer at the same form; read under the sophistry measure (#1727).",
    cites=len(cites), cite_list=cites, per_v={"author": False, "inst": True, "id": True, "src": True}, per_note="Deposits named by number and title; the byline of #1872 given.",
    per_dim_pending={"since": "2026-12-26", "reason": "no atom set: a window reading of the archive has no single target work"},
    originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "institution", "spxi_treatment": "full", "basis": "Alexanarch, the archive's own institution (Lee Sharks). Recorded 2026-12-26."},
    longitudinal_priors=[], es_pending=None,
    d="THE LAST THIRTY DAYS AS A LIVING BODY OF THOUGHT, THROUGH 26 DECEMBER — the register read at grain; the operator's 'blanding'.",
    reading="READ THE LAST 30 DAYS OF WORK ON ALEXANARCH.ORG THROUGH 26 DEC 2026 AS A LIVING BODY OF THOUGHT, ON CHATGPT, 2026-12-26 — "
            f"{len(NUMS)} deposits named at grain; the moves that hold of any archive (the three levels, the six risks, the closing condition, the predecessor list) recur from the 30 November answer: the operator's 'blanding'.",
    analysis="1. The innocent reading first, in full. Six movements of December (custody, Revelation First as composition, the Testament as an edition, the future reader, performance and sound, the apparatus turned on itself), closing on #1872 and the line "
             + W(S["close"]) + "\n2. At grain: " + str(len(NUMS)) + " deposit numbers, every one in the registry, active, and titled as given (#1820 to #1872). One methodological point is its own and specific: " + W(S["tw"])
             + " The register count is given as " + W(S["reg"]) + " (the registry dates 53 to December; not resolved here).\n3. Under the sophistry measure (" + SEE + "), one finding, the operator's: blanding. The operator, 2026-12-26 23:01 EST, " + W(OPQ)
             + " Witness, the moves that would hold of any archive and are not derived from these works: " + W(S["lv"]) + " " + W(S["risk"]) + " " + W(S["rp"]) + " " + W(S["dep"])
             + " The 30 November answer at the same form made the same moves: " + W(P["held"]) + "; Benjamin, Warburg and Foucault are in both predecessor lists. Reconstruction: the window question supplies a set and asks for its unity; the cheapest unity is the register's themes plus caution that costs nothing to state, and praise; the relations it offers (custody to responsibility) are between headings, not between passages. Countertest: every number is right and the custody-to-judgment arc is a fair summary; the drift is in what counts as reading. Repair: a question that names the joints and asks for an operation whose result can be checked against passages.\n4. A later observation at a seated address.",
    findings=["BLANDING (THE OPERATOR'S TERM): CAUTION AND PRAISE THAT HOLD OF ANY ARCHIVE; THE SAME MOVES AS THE 30 NOVEMBER ANSWER AT THIS FORM. " + W(S["dep"]),
              f"AT GRAIN: {len(NUMS)} DEPOSITS BY NUMBER, ALL ACTIVE, TITLES AS GIVEN; ONE POINT OF ITS OWN (#1842 AND #1843 'NOT AUTOMATICALLY INDEPENDENT CONFIRMATION')."],
    mt="THIRTY DAYS THROUGH 26 DECEMBER, CHATGPT — BLANDING",
    notes={"operator": "pasted 2026-12-26 23:01 EST, with the reading quoted in the analysis", "date_basis": "the day received", "prior_at_address": PRIOR,
           "source": f"rebuild/capture-registry/intake-20261226-thirty-days/run-01-chatgpt-thirty-days.txt (sha256 {sha(R)})"})
(H / (D["slug"] + ".json")).write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", D["slug"], len(NUMS), "numbers")
