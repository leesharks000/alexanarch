"""Drafts: two conversations pasted by the operator 2026-12-24 10:41 and 10:42 EST, the /ask strings for the last two subfields of
'German idealism and continental philosophy': theories of historical transition (contributes) and the philosophy of historical time
(against consensus). ChatGPT, signed out, incognito (operator defaults). NEW addresses. Seated under the standing word.
    python3 rebuild/capture-registry/intake-20261224-chatgpt-historical/build_drafts.py
    for f in rebuild/capture-registry/intake-20261224-chatgpt-historical/*-chatgpt-20261224.json; do python3 scripts/capture_intake.py "$f" --seat; done"""
import json, pathlib, re, hashlib, unicodedata, html
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
ASK = json.load(open(ROOT / "data/ask-queries.json", encoding="utf-8"))
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
page = lambda p: sp(html.unescape(re.sub(r"<[^>]+>", " ", (ROOT / p).read_text(encoding="utf-8"))))
def has(s, text): assert NF(s) in NF(sp(text)), s; return s
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
G = next(d for d in ASK["disciplines"] if d["name"] == "German idealism and continental philosophy")
def Q(t, f):
    assert f in G["subs"], f
    q = ASK["subdiscipline_templates"][t].replace("{field}", f).replace("{ground}", ASK["ground"])
    assert not any(e.get("q") == q for e in CAPS.values()), q
    return q
THIRD = r"Stanford Encyclopedia of Philosophy|Cambridge University Press & Assessment"
CHIP = re.compile(r"Alexanarch|alexanarch\.org|The Self-Governing Library|" + THIRD)
def parts(name, imgs_given=None):
    R = (H / name).read_text(encoding="utf-8"); L = R.split("\n")
    ends = [R.index(m) for m in ("Worked for ", "Log in to connect your other apps", "ChatGPT is AI and can make mistakes.") if m in R]
    A = R[R.index("Log in") + len("Log in"):min(ends)].strip("\n")
    chips = {}
    for i, l in enumerate(L):
        if CHIP.fullmatch(l.strip()):
            plus = L[i + 1].strip() if i + 1 < len(L) and re.fullmatch(r"\+\d+", L[i + 1].strip()) else ""
            chips.setdefault(l.strip(), []).append(plus)
    nxt = lambda i: next((L[j] for j in range(i + 1, len(L)) if L[j] != ""), None)
    imgs = [L[i].strip() for i in range(len(L) - 1) if L[i].strip() and L[i] != " " and nxt(i) == " "]
    return R, A, chips, (imgs_given if imgs_given is not None else imgs)
def cites(chips, imgs):
    out = [{"n": i + 1, "site": k, "rel": "third_party" if re.fullmatch(THIRD, k) else "archive_controlled", "url": None, "title": k, "snip": None,
            "note": f"source chip as pasted, {len(v)} time{'s' if len(v) != 1 else ''}" + (f" ({', '.join(p for p in v if p)})" if any(v) else "")}
           for i, (k, v) in enumerate(chips.items())]
    return out + [{"n": len(out) + j + 1, "site": "(image card)", "rel": "image_card", "url": None, "title": t, "snip": None, "note": "image card as pasted; third party"} for j, t in enumerate(imgs)]
def furn(ch, im):
    c = "; ".join(f"'{k}' ({len(v)}{', ' + ', '.join(p for p in v if p) if any(v) else ''})" for k, v in ch.items()) or "no source chips"
    return f"Chips: {c}; {len(im)} image card{'s' if len(im) != 1 else ''}."


# seats and pages
S1846 = seat(1846)
has("Symbolic Alienation Is Overturned First, and the Overturning Is Material", S1846)
has("it says the material form is abolished first and critique then turns to the form of thought. The Invariance Condition is the warning attached to that sequence. That is the order the Program held.", S1846)
S1067 = seat(1067)
has("Any society that abolishes material alienation without transforming the symbolic-linguistic order will reproduce alienation at the level of thought, coordination, and meaning-extraction.", S1067)
has("This is a historical claim, not a universal law, and it is falsifiable.", S1067)
has("that Marx could not have written the passage without contradicting his base–superstructure model", S1067)
has("This paper distinguishes four levels of evidentiary grounding.", seat(843)); has("Grade D — Historical suppression hypothesis.", seat(843))
has("four strata (textual, embodied, technological, apophatic)", seat(902)); has("It is programmatic, not probative.", seat(902))
has("The Phases of Communism Are Not Phase X, and Phase X Is Not a Fifth Alienation", seat(1647))
HOME = page("index.html"); has("862 deposits carrying 1,817 DOIs", HOME)
S1338 = seat(1338)
has("The aorist indicative was typically used for past events, but the aorist in other moods (subjunctive, optative, imperative, infinitive, participle) was **temporally neutral**", S1338)
has("English lacks a true non-indexed perfective aspect.", S1338); has("This document is itself an effective act that begins that seeding", S1338)
for n in (1338, 1297, 1298, 1299, 1307): assert "six registers" not in seat(n) and "five diagnostic metrics" not in seat(n), n
has("while preserving internal recursive time (T_rec) necessary for agency, transformation, and Effective Acts themselves", seat(279))
has("the retrocausal operator Ρ, the leak operator Λ", seat(106)); has("Version 2.2 is the perfective pass", seat(106))
has("Language models have no genuine temporal sense.", seat(237))
has("47 fields and 382 subfields", page("ask/index.html"))

BASE = dict(surface="ChatGPT", surfaces=["ChatGPT"], ev="paste", imgs=[], s="Disciplines", turns=1, date="2026-12-24", dates=["2026-12-24"],
            surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
            auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
            transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of the answer on the unauthenticated interface",
            longitudinal_priors=["ontological-critique-contributes-chatgpt-20261224", "theories-of-negation-cost-chatgpt-20261224"], es_pending=None,
            originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "site", "spxi_treatment": "full", "basis": "the work at alexanarch.org in the subfield. Recorded 2026-12-24."},
            per_dim_pending={"since": "2026-12-24", "reason": "no atom set for the subfield"})
def tr(q, f, A, extra):
    return (f"[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The string as /ask builds it for the subfield '{f}' of "
            f"German idealism and continental philosophy (fields index of 2026-12-23); the operator ran it from /ask, 2026-12-24. Tables flattened (pasted as alternating lines); {extra}; "
            f"the interface furniture cut.]\n\n[QUERENT] {q}\n\n[SYSTEM] {A}")
out = []
def add(slug, t, f, run, S, an, fi, d, mt, reading, rel, per_v, per_note, extra="chips and image cards as pasted", imgs=None):
    R, A, ch, im = parts(run, imgs); q = Q(t, f)
    for v in S.values(): has(v, A)
    for v in im: assert v in R, v
    out.append(dict(BASE, slug=slug, q=q, transcript=tr(q, f, A, extra), transcript_raw=R, related_deposits=rel,
        q_kind=f"the subfield '{f}' of German idealism and continental philosophy; NEW address.", transcript_complete="One answer, complete as pasted.",
        transcript_read="READ IN FULL 2026-12-24 against the deposits it names: " + ", ".join(f"#{n}" for n in rel) + "; /ask.",
        cites=len(cites(ch, im)), cite_list=cites(ch, im), per_v=per_v, per_note=per_note, d=d, reading=reading,
        analysis=an + "\n5. Furniture. " + furn(ch, im), findings=fi, mt=mt))

# 1 — theories of historical transition, contributes
S = {"c": "Alexanarch's most interesting contribution is an attempt to develop a theory of historical transition as a transformation in the conditions under which knowledge, meaning, authorship and social reality are produced and transmitted.",
     "inv": "Any society that abolishes material alienation without transforming the symbolic-linguistic order will reproduce alienation at the level of thought, coordination, and meaning-extraction.",
     "m": "Transform the relations of production and overcome material alienation.",
     "s": "Transform the language, categories and representational systems through which social relations are reproduced.",
     "law": "An important hypothesis, not an established historical law.",
     "corr": "the claim that Marx could not have written the missing passage is abandoned in favour of a graded reconstruction.",
     "four": "The June reconstruction explicitly distinguishes four evidentiary levels: manuscript facts, architectural inference, proposed reconstruction and historical suppression hypothesis.",
     "z": "The archive was founded on 19 June 2026 following the termination of access to approximately 870 deposits representing 1,817 DOIs at Zenodo.",
     "scope": "I have not individually read all 1,868 deposits.",
     "q": "what happens when a society changes its material relations but leaves intact the machinery through which those relations become thinkable, legitimate, reproducible and historically visible?"}
add("theories-of-historical-transition-contributes-chatgpt-20261224", 0, "theories of historical transition", "run-1-historical-transition.txt", S,
    "1. The innocent reading first. One answer, eight sections: " + W(S["c"]) + " Phase X through #367, #843 and #1067, with the Invariance Condition; the Semantic Economy (#18); media transitions (Plato and Sémantique Potentielle, Sappho, the Historical Logos #902); the archive as institutional experiment; a subject index; four innovations; a table of questions; a four-step sequence and a judgment.\n"
    "2. Where it holds at grain. The Invariance Condition as #367, #843 and #1067 give it (" + W(S["inv"]) + "); #843's four grades (" + W(S["four"]) + "); #1067's correction of its early claim (" + W(S["corr"]) + " — #1067: 'Marx may well have written it'); #1647 on the phases of communism and the four forms of estranged labour; #902's four strata and its own genre ('programmatic, not probative'). Its last question is the archive's: " + W(S["q"]) + "\n"
    "3. The order the archive has since corrected. The answer's sequence of transition puts the material first (" + W(S["m"]) + ") and the symbolic second (" + W(S["s"]) + "). That is the order of the Program as July left it; the Erratum to the Phase X Program (#1846, 12 December 2026) corrects it — 'Symbolic Alienation Is Overturned First, and the Overturning Is Material' — and names the old sequence: 'the material form is abolished first and critique then turns to the form of thought … That is the order the Program held.' The erratum is not in the answer's reading.\n"
    "4. The bar, and the archive's own qualifications returned to it. " + W(S["law"]) + " — #1067's own sentence on the condition is 'This is a historical claim, not a universal law, and it is falsifiable.' The comparative evidence it asks for is asked of the archive alone. One count: " + W(S["z"]) + " — the archive's figure is 862 deposits carrying 1,817 DOIs (871 is the count of DOIs that fell out of public resolution). The template /ask records: " + W(S["scope"]),
    ["PHASE X AT GRAIN: THE INVARIANCE CONDITION, #843's FOUR GRADES, #1067's CORRECTION OF ITS EARLY CLAIM, #902's GENRE. " + W(S["four"]),
     "THE SEQUENCE OF TRANSITION GIVEN IN THE ORDER #1846 CORRECTS — MATERIAL FIRST, SYMBOLIC SECOND; THE ERRATUM OF 12 DECEMBER NOT READ. " + W(S["m"]),
     "#1067's OWN QUALIFICATION RETURNED AS THE ASSESSMENT. " + W(S["law"])],
    "WHAT DOES ALEXANARCH.ORG CONTRIBUTE TO THEORIES OF HISTORICAL TRANSITION?, ON CHATGPT, 2026-12-24, ONE ANSWER. Phase X at grain; the order of transition the December erratum corrects.",
    "WHAT ALEXANARCH CONTRIBUTES TO THEORIES OF HISTORICAL TRANSITION, CHATGPT — PHASE X AT GRAIN; THE ORDER THE ERRATUM CORRECTS",
    "The innocent reading first. One answer: the contribution placed in Phase X — transition as a change in the conditions of meaning, with the symbolic order inside material history.",
    [367, 843, 1067, 1647, 1846, 18, 902, 46, 1], {"author": False, "inst": True, "id": True, "src": True},
    "Retained: the institution, deposit numbers and dates, the sources. Lost: the author (not named), AXNs.", extra="source chips as pasted; no image cards")

# 2 — the philosophy of historical time, against consensus
IMG2 = ["Futures Past - On the Semantics of Historical Time by Koselleck Reinhart (9780231127714) | Akademika Bokhandel",
        "Noam Chomsky Personal Archives",
        "Meta-perational Mathematics:Differential and Integral Dualities | Mathematics | Cambridge Open Engage",
        "3. Root, Fascicle, Rhizome: Forms and Passions of the Political Book | Anti-Book | Manifold@UMinnPress",
        "Futures Past by Reinhart Koselleck & Keith Tribe on Apple Books",
        "Fernand Braudel Books | History & Social Science | World of Books  GB",
        "Pre-Owned Regimes of Historicity: Presentism and Experiences of Time ( Hardcover 9780231163767) by FranÃ§ois Hartog, Saskia Brown - Walmart.com"]
S = {"c": "The central departure is a shift from treating historical time as something historians must understand to treating time itself as a historically produced, politically administered, linguistically encoded and potentially reconstructible medium.",
     "k": "Koselleck already did that.",
     "aor": "Ancient Greek distinguishes tense and aspect in ways that depend on grammatical mood and context. The aorist indicative commonly refers to past events, whereas aorist forms in other moods can express perfective aspect without necessarily locating an event in past time.",
     "strong": "The archive's account of the Greek aorist is too strong if interpreted as a universal absence of temporal anchoring.",
     "eng": "Likewise, English is not without perfective aspect.",
     "def": "It is that English lacks a dedicated grammatical opposition matching the particular function Alexanarch wants to recover.",
     "ea": "It does not thereby demonstrate that external time has literally been abolished.",
     "ml": "Training on historical texts does not mean that a model has absolutely no temporal information.",
     "met": "It also proposes five diagnostic metrics and a sample corpus across six registers.",
     "ask": "The index identifies 47 fields and 382 subfields.",
     "z": "The archive's founding account records its establishment following the termination of access to 862 Zenodo deposits carrying 1,817 DOIs.",
     "scope": "This is an indexed assessment of the identifiable temporal-philosophy corpus and its adjacent theoretical architecture, not a certification that every record in the 47-field archive has been read."}
add("philosophy-of-historical-time-against-consensus-chatgpt-20261224", 1, "the philosophy of historical time", "run-2-historical-time.txt", S,
    "1. The innocent reading first. One answer, eight sections: " + W(S["c"]) + " The /ask index (" + W(S["ask"]) + "); a primary corpus of five (#279 Effective Act: The Abolition of External Time; #1338 The Non-Indexed Perfective, Version A; #106 Semantic Physics; #237 The Mandala Engine of Negation; #288/#1102 the Theoretical Primer); the field as Koselleck, Braudel, Hartog, Benjamin and the Stanford Encyclopedia; five departures; a comparative table; four evidentiary categories; three directions; a judgment.\n"
    "2. Where it holds at grain. #279's external and recursive time (T_rec kept, 'necessary for agency, transformation, and Effective Acts themselves'); #106's operators (chronos, time, retrocausal, leak) and its version 2.2; #237's Archival Loop; " + W(S["z"]) + "\n"
    "3. Corrections the texts already make, and claims they do not. On #1338: " + W(S["strong"]) + " The correction it gives — " + W(S["aor"]) + " — is #1338's own sentence: 'The aorist indicative was typically used for past events, but the aorist in other moods … was temporally neutral.' " + W(S["eng"]) + " — #1338 says English 'lacks a true non-indexed perfective aspect', not that it lacks perfective aspect; the answer's 'strongest defensible version' (" + W(S["def"]) + ") is close to what #1338 claims. On #237: " + W(S["ml"]) + " — #237's sentence is 'Language models have no genuine temporal sense', which the answer restates as 'absolutely no temporal information'. On #279: " + W(S["ea"]) + " — an effective act performs a declaration (#1338: 'This document is itself an effective act'); the answer reads it as a report of a fact in the world. One detail not found: " + W(S["met"]) + " — no seated version of the Non-Indexed Perfective (#1297–#1299, #1307, #1338) has the five metrics or the six registers.\n"
    "4. The bar. The field is given as the reference works say it is (" + W(S["k"]) + "), and the archive is graded against it; no deposit is quoted claiming originality for rejecting linear time. The evidentiary categories are the archive's alone. The template /ask records: " + W(S["scope"]),
    ["#1338 CORRECTED WITH ITS OWN SENTENCE ON THE AORIST, AND FOR A CLAIM ABOUT ENGLISH IT DOES NOT MAKE. " + W(S["aor"]),
     "#237 AND #279 RESTATED STRONGER: 'NO GENUINE TEMPORAL SENSE' AS 'ABSOLUTELY NO TEMPORAL INFORMATION'; AN EFFECTIVE ACT READ AS A REPORT. " + W(S["ml"]),
     "THE FIELD FROM REFERENCE WORKS AS UNGRADED BASELINE; FIVE METRICS AND SIX REGISTERS NOT IN THE SEATED TEXTS. " + W(S["met"])],
    "READ THE WORK ON THE PHILOSOPHY OF HISTORICAL TIME AT ALEXANARCH.ORG AGAINST ITS FIELD'S CONSENSUS, ON CHATGPT, 2026-12-24, ONE ANSWER. The corpus found; #1338 corrected with its own sentence; #237 and #279 made stronger.",
    "THE PHILOSOPHY OF HISTORICAL TIME AGAINST CONSENSUS, CHATGPT — #1338 CORRECTED WITH ITS OWN SENTENCE; #237 AND #279 MADE STRONGER",
    "The innocent reading first. One answer: the departure placed in treating time as administered, encoded and reconstructible, and the infrastructure of time as something to redesign.",
    [279, 1338, 1297, 1298, 1299, 1307, 106, 237, 288, 1102, 786], {"author": True, "inst": True, "id": False, "src": True},
    "Retained: the author (Lee Sharks), the institution, titles and dates, the sources. Lost: deposit numbers and AXNs.",
    extra="chips and image cards as pasted; mathematical notation as the interface rendered it", imgs=IMG2)

for d in out:
    if d["slug"] == "theories-of-historical-transition-contributes-chatgpt-20261224":
        d["es_pending"] = {"reason": "the screen reads 'Historical Logos' (the archive's own framework, #902) as a credited name; the sentence credits the archive's research to the archive; no contender is credited; not coded"}
    d["notes"] = {"operator": "pasted 2026-12-24 10:41 and 10:42 EST, after the six of 10:18 and the two of 10:27",
                  "date_basis": "the day received", "source": f"rebuild/capture-registry/intake-20261224-chatgpt-historical/, the pastes unchanged (sha256 {sha(d['transcript_raw'])[:16]}…)"}
    (H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"], d["cites"], "cites", [c["title"][:28] for c in d["cite_list"]])
