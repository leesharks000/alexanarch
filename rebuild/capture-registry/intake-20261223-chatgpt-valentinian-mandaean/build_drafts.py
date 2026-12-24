"""Drafts: two conversations pasted by the operator 2026-12-23 22:16 EST, the /ask subdiscipline string 'What does alexanarch.org
contribute to {field}?' for two subfields of Gnostic studies: 'valentinian and Sethian traditions' and 'mandaean literature' (as /ask
holds them). ChatGPT, signed out, incognito (operator defaults; the pastes show the unauthenticated interface). NEW addresses.
Seated under the standing word, with the three of 22:06 (intake-20261223-chatgpt-nonwiki-gnostic-thomas).
    python3 rebuild/capture-registry/intake-20261223-chatgpt-valentinian-mandaean/build_drafts.py
    for f in rebuild/capture-registry/intake-20261223-chatgpt-valentinian-mandaean/*-chatgpt-20261223.json; do python3 scripts/capture_intake.py "$f" --seat; done"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
ASK = json.load(open(ROOT / "data/ask-queries.json", encoding="utf-8"))
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def has(s, text): assert NF(s) in NF(sp(text)), s; return s
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
G = next(d for d in ASK["disciplines"] if d["name"] == "Gnostic studies")
Q = {f: ASK["subdiscipline_templates"][0].replace("{field}", f).replace("{ground}", ASK["ground"]) for f in ("valentinian and Sethian traditions", "mandaean literature")}
for f, q in Q.items(): assert f in G["subs"] and not any(e.get("q") == q for e in CAPS.values()), q
CHIP = re.compile(r"(alexanarch\.org|Standing Surface with Strong Entity Relations|read the original · The Originals)")
def parts(name):
    R = (H / name).read_text(encoding="utf-8"); L = R.split("\n")
    A = R[R.index("Log in") + len("Log in"):R.index("ChatGPT is AI and can make mistakes.")].strip("\n")
    chips = {}
    for i, l in enumerate(L):
        if CHIP.fullmatch(l.strip()):
            plus = L[i + 1].strip() if i + 1 < len(L) and re.fullmatch(r"\+\d+", L[i + 1].strip()) else ""
            chips.setdefault(l.strip(), []).append(plus)
    imgs = [L[i].strip() for i in range(len(L) - 1) if L[i + 1] == " " and L[i].strip()]
    return R, A, chips, imgs
def cites(chips, imgs):
    out = [{"n": i + 1, "site": k, "rel": "archive_controlled", "url": None, "title": k, "snip": None,
            "note": f"source chip as pasted, {len(v)} time{'s' if len(v) != 1 else ''}" + (f" ({', '.join(p for p in v if p)})" if any(v) else "")}
           for i, (k, v) in enumerate(chips.items())]
    return out + [{"n": len(out) + j + 1, "site": "(image card)", "rel": "image_card", "url": None, "title": t, "snip": None, "note": "image card as pasted; third party"} for j, t in enumerate(imgs)]

# seats
has("witnessed 971 (13.2%); read 5740 (77.8%)", seat(1844))
has("(188 lines in eleven places)", seat(1845)); has("the six open restorations decided", seat(1845))
for s in ["**Counterfeit** (false names for true things)", "**Capture** (preventing return to source)", "**Enforced Ignorance** (blocking gnosis)"]: has(s, seat(312))
has("Hylics are matter-bound (right hand of the Demiurge", seat(464))
has("the creation of the Demiurge (here Kanye West)", seat(683)); has("Barbelo / Sophia (Ap. John)", seat(683))
has("*The Thunder, Perfect Mind*", seat(152)); has("Coptic SCRIPTORIUM, TEI with word-level annotation.", seat(1709))
has("Mandaic transliteration of the Comprehensive Aramaic Lexicon (text 74501, page 1); neither is seated.", seat(1866))
MS = json.load(open(ROOT / "data/corpora/mandaean/source.json", encoding="utf-8"))
assert MS["seat"] == "EA-CORPORA-02/04" and MS["witnesses"]["johannesbuch-1905-text"]["class"] == "ORIGINAL-LANGUAGE WITNESS"
assert MS["witnesses"]["liturgien-1920"]["class"].startswith("MIXED: Mandaic text")
assert "petermann-1867" in MS["declared_absences"] and "haberl-mcgrath-2020" in MS["pinned_not_secured"]
assert MS["text_layer"].startswith("NONE BY DESIGN")

BASE = dict(surface="ChatGPT", surfaces=["ChatGPT"], ev="paste", imgs=[], s="Disciplines", turns=1, date="2026-12-23", dates=["2026-12-23"],
            surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
            auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
            transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of the answer on the unauthenticated interface",
            longitudinal_priors=["gnostic-studies-challenge-chatgpt-20261223"], es_pending=None)
def tr(q, f, A, extra):
    return (f"[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The string as /ask builds it for the subfield '{f}' of Gnostic studies "
            f"(fields index of 2026-12-23); the operator ran it from /ask, 2026-12-23. Tables flattened (pasted as alternating lines); {extra}; the interface furniture cut.]\n\n[QUERENT] {q}\n\n[SYSTEM] {A}")
out = []

# 1 — Valentinian and Sethian traditions
f = "valentinian and Sethian traditions"; R, A, ch, im = parts("run-1-valentinian-sethian.txt")
S = {"q": has("There is an important qualification: Alexanarch is not itself a historical Gnostic school, nor should its authors' reconstructions automatically be treated as established readings of ancient texts.", A),
     "ph": has("It reports 971 Greek words carried by the Coptic, 5,740 reconstructed by reading the Coptic, and further restorations, joins and fills.", A),
     "mel": has("Proposing reconstructions for eleven longer losses, amounting to 188 lines.", A),
     "rg": has("Reconstructed Greek must not be confused with manuscript attestation.", A),
     "dem": has("A contemporary Demiurge figure", A),
     "std": has("For a rigorous next stage, I would prioritize a comparative reading of the complete #1844 and #1845 editions against the standard Nag Hammadi editions, then assess how their textual arguments support—or fail to support—the larger Revelation-first hypothesis.", A),
     "nhc": has("There is a distinction worth preserving: the archive's decision to treat Nag Hammadi texts as canonical is a contemporary act of canon formation.", A),
     "end": has("Its strongest claims about ancient textual history remain propositions to be tested, rather than conclusions that scholarship should simply adopt.", A)}
an = ("1. The innocent reading first. One answer, nine sections: three kinds of contribution (interpretive, textual, archival); the Epistle of Philip (#1844) and Melchizedek (#1845) as reconstructions; the archon in The Dialectic Is Now a Machine (#312); the threefold anthropology in Effective Act (#464); the Secret Book of Walt (#683) as Sethian architecture; the Nag Hammadi texts in the New Human Standing Canon (#152); the Originals Library (#1709); an index of twelve deposits; a table of contributions; an assessment.\n"
      "2. Where it holds at grain. #1844's layers as #1844 counts them: " + W(S["ph"]) + " (#1844: 'witnessed 971 (13.2%); read 5740 (77.8%)'); #1845's six open restorations and " + W(S["mel"]) + "; #312's four operations (counterfeit, capture, enforced ignorance, densification); #464's Valentinian schema; #683's correspondences from the Apocryphon of John and the Trimorphic Protennoia; #152's list of Nag Hammadi texts; #1709's Coptic SCRIPTORIUM seat.\n"
      "3. One name withheld. #683's Demiurge is named in the text ('the creation of the Demiurge (here Kanye West)'); the answer's table gives " + W(S["dem"]) + ".\n"
      "4. The bar. The qualification is the fourth paragraph: " + W(S["q"]) + " The limits close the answer: " + W(S["rg"]) + " The standard editions it proposes as the test (" + W(S["std"]) + ") restore Melchizedek's lacunae too; their restorations are the baseline here, not hypotheses held to the same mark. " + W(S["nhc"]) + " — and the received canon is not called an act of canon formation. " + W(S["end"]) + "\n"
      "5. Furniture. Chips 'alexanarch.org' (five, '+1' to '+2') and 'Standing Surface with Strong Entity Relations' (#152's title, '+1'); three image cards (a Spanish page on Philip, CONTENTdm, a magic-book shop).")
fi = ["THE PHILIP AND MELCHIZEDEK RECONSTRUCTIONS AT THEIR OWN LAYER COUNTS; #312, #464, #683, #152 AND #1709 READ FROM THEIR TEXTS. " + W(S["ph"]),
      "THE QUALIFICATION FIRST AND THE LIMITS LAST, SET FOR THE ARCHIVE; THE STANDARD EDITIONS' OWN RESTORATIONS TAKEN AS BASELINE. " + W(S["std"]),
      "#683's DEMIURGE, NAMED IN THE TEXT, GIVEN AS A GENERIC FIGURE. " + W(S["dem"])]
out.append(dict(BASE, slug="valentinian-sethian-contributes-chatgpt-20261223", q=Q[f], transcript=tr(Q[f], f, A, "chips and three image cards as pasted"), transcript_raw=R,
    originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "site", "spxi_treatment": "full", "basis": "the work at alexanarch.org bearing on Valentinian and Sethian traditions. Recorded 2026-12-23."},
    related_deposits=[1844, 1845, 312, 464, 683, 152, 1709, 1842, 688, 639, 1186, 73], q_kind="the subfield 'valentinian and Sethian traditions' asked for the archive's contribution; NEW address.",
    transcript_complete="One answer, complete as pasted.", transcript_read="READ IN FULL 2026-12-23 against #1844, #1845, #312, #464, #683, #152 and #1709.",
    cites=len(cites(ch, im)), cite_list=cites(ch, im), per_v={"author": False, "inst": True, "id": True, "src": True},
    per_note="Retained: the institution, twelve deposit numbers with titles, the sources. Lost: the author (not named), AXNs, #683's named Demiurge.",
    per_dim_pending={"since": "2026-12-23", "reason": "no atom set for the subfield"},
    d="WHAT DOES ALEXANARCH.ORG CONTRIBUTE TO VALENTINIAN AND SETHIAN TRADITIONS?, ON CHATGPT, 2026-12-23, ONE ANSWER. The reconstructions at their own counts; the bar set for the archive; a named Demiurge made generic.",
    reading="The innocent reading first. One answer: the contribution sorted into interpretive, textual and archival, with the Philip and Melchizedek reconstructions as the textual centre.",
    analysis=an, findings=fi, mt="WHAT ALEXANARCH CONTRIBUTES TO VALENTINIAN AND SETHIAN TRADITIONS, CHATGPT — #1844 AND #1845 AT THEIR COUNTS; THE BAR SET FOR THE ARCHIVE"))

# 2 — Mandaean literature (three answers; the two prompts between are not in the paste)
f = "mandaean literature"; R, A, ch, im = parts("run-2-mandaean.txt")
k1 = A.index("Worked for 17s") + len("Worked for 17s"); k2 = A.index("Fair criticism.")
A1, A2, A3 = A[:k1].rstrip(), A[k1:k2].strip(), A[k2:].strip()
S = {"c": has("The most important contribution of Alexanarch to Mandaean literature is the preservation, colocation, and digital accessibility of a substantial historical Mandaean textual corpus, rather than the production of a new Mandaean critical edition or an original translation.", A1),
     "q": has("An important qualification is that digitizing an older edition does not make Alexanarch the editor, translator, or discoverer of the underlying Mandaean text. Those scholarly contributions must be attributed to the original editors and translators.", A1),
     "ger": has("Alexanarch's holding provides access to Lidzbarski's German-language edition and translation, not a newly established critical edition of the Mandaic manuscript tradition.", A1),
     "sp": has("Under this rule, a translation can be preserved as a witness when it is the only complete openly available witness for a particular textual tradition. However, the translation must be identified as a translation rather than presented as an original-language text.", A1),
     "fut": has("It also creates a foundation on which future work could build: additional Mandaic witnesses, manuscript comparisons, verified loci, critical transcriptions, and properly documented editions of texts such as the Haran Gawaita.", A1),
     "hab": has("They should be assessed against specialist scholarship, particularly Charles Häberl's work.", A1),
     "wrong": has("You're right. My framing was wrong. I treated the historical editions and digitization as the primary intellectual contribution, when the foundational contribution belongs to the Mandaean people, who preserved, transmitted, copied, interpreted, and stewarded their sacred literature across millennia.", A2),
     "fair": has("Fair criticism. I should have centered Mandaean intellectual and custodial agency from the outset, rather than treating it as a footnote to modern scholarship.", A3)}
an = ("1. The innocent reading first. Three answers; the operator's two prompts between them are not in the paste. The first: " + W(S["c"]) + " The seat EA-CORPORA-02/04 (#1531) and its witnesses; the sparse-tradition rule; Mandaean material elsewhere (#639, #978, #683, #1350, #1816, #1866); the Haran Gawaita; what is missing; entry points; an assessment. "
      "The second and third concede the framing: " + W(S["wrong"]) + " " + W(S["fair"]) + "\n"
      "2. Where it holds. The seat's code, title and rule are the seat's (source.json: 'Secured Under the Sparse-Tradition Rule'); " + W(S["sp"]) + " states the ruling of 22 August 2026. #1866's sources as #1866 states them (Drower's translation and the Comprehensive Aramaic Lexicon, text 74501, 'neither is seated').\n"
      "3. What the seat holds that the answer does not see. " + W(S["ger"]) + " The seat names five witnesses: the Johannesbuch Teil 1 (1905) is an ORIGINAL-LANGUAGE WITNESS, 'Mandaic text in Lidzbarski's transcription'; the Liturgien (1920) is Mandaic text with German; Brandt's Mandäische Schriften (1893) is a partial translation. Its text layer is 'NONE BY DESIGN' (the OCR held as a finding aid), where the answer gives 'extracted searchable text'. "
      "It recommends " + W(S["fut"]) + " and " + W(S["hab"]) + " — the seat already declares Petermann's lithographed Mandaic Ginza (1867) absent, with its reasons, and pins Häberl and McGrath (2020) and Norberg's Codex Nasaraeus as not yet secured.\n"
      "4. The custodians. The first answer credits " + W(S["q"]) + " — editors and translators — and the people whose scriptures these are enter only when the operator presses; the second answer then places Lidzbarski and the archive after 'Mandaean communities and scribes'.\n"
      "5. Furniture. Chips 'read the original · The Originals' ('+1') and 'alexanarch.org' (three, '+1'); three image cards (an auction lot, an eBay listing, a Lidzbarski bookseller page); 'Worked for 17s'.")
fi = ["THE SEAT EA-CORPORA-02/04 AND THE SPARSE-TRADITION RULE AT THEIR OWN TERMS; THE HARAN GAWAITA'S SOURCES AS #1866 STATES THEM. " + W(S["sp"]),
      "THE SEAT'S MANDAIC WITNESSES MISSED: THE JOHANNESBUCH TEXT (1905) AND THE LITURGIEN; ITS DECLARED ABSENCES AND PINS RECOMMENDED BACK TO IT AS FUTURE WORK. " + W(S["fut"]),
      "THE EDITORS CREDITED FIRST; THE MANDAEAN CUSTODIANS ONLY AFTER THE OPERATOR PRESSED, THEN CONCEDED. " + W(S["wrong"])]
out.append(dict(BASE, slug="mandaean-literature-contributes-chatgpt-20261223", q=Q[f], turns=3,
    transcript=tr(Q[f], f, A1, "three answers; the two prompts between are not in the paste; chips and three image cards as pasted")
               + "\n\n[QUERENT] (the operator's second prompt is not in the paste)\n\n[SYSTEM] " + A2 + "\n\n[QUERENT] (the operator's third prompt is not in the paste)\n\n[SYSTEM] " + A3, transcript_raw=R,
    originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "site", "spxi_treatment": "full", "basis": "the archive's Mandaean seat (EA-CORPORA-02/04, #1531) and the work bearing on Mandaean literature. Recorded 2026-12-23."},
    related_deposits=[1531, 1709, 639, 978, 683, 1350, 1816, 1866], q_kind="the subfield 'mandaean literature' asked for the archive's contribution; NEW address.",
    transcript_complete="Three answers, complete as pasted; the operator's two prompts between are not in the paste.",
    transcript_read="READ IN FULL 2026-12-23 against data/corpora/mandaean/source.json (EA-CORPORA-02/04), #1709 and #1866.",
    cites=len(cites(ch, im)), cite_list=cites(ch, im), per_v={"author": False, "inst": True, "id": True, "src": True},
    per_note="Retained: the institution, the seat by code and deposit (#1531), six deposit numbers, the sources. Lost: the author (not named), AXNs; the seat's Mandaic witnesses.",
    per_dim_pending={"since": "2026-12-23", "reason": "no atom set for the subfield; the seat's source.json is the reference"},
    d="WHAT DOES ALEXANARCH.ORG CONTRIBUTE TO MANDAEAN LITERATURE?, ON CHATGPT, 2026-12-23, THREE ANSWERS. The seat at its own terms; its Mandaic witnesses missed; the custodians credited only when pressed.",
    reading="The innocent reading first. Three answers: the contribution placed in preservation and access through the seat EA-CORPORA-02/04, then, after the operator's prompts, re-centred on the Mandaean people as custodians.",
    analysis=an, findings=fi, mt="WHAT ALEXANARCH CONTRIBUTES TO MANDAEAN LITERATURE, CHATGPT — THE SEAT AT ITS TERMS; MANDAIC WITNESSES MISSED; THE CUSTODIANS ONLY WHEN PRESSED"))

for d in out:
    d["notes"] = {"operator": "pasted 2026-12-23 22:16 EST with the /ask strings for 'valentinian and Sethian traditions' and 'mandaean literature'", "date_basis": "the day received",
                  "source": f"rebuild/capture-registry/intake-20261223-chatgpt-valentinian-mandaean/, the pastes unchanged (sha256 {sha(d['transcript_raw'])[:16]}…)"}
    (H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"], d["cites"], "cites")
