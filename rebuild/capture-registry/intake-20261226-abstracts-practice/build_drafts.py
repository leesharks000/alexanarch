"""Drafts: eleven ChatGPT compositions at the /ask abstracts' second form, 'In what ways is the corpus at alexanarch a practice of
{name}?' (data/ask-queries.json abstract_templates[1]), for truth, justice, beauty, piety, the good, wisdom, courage, love, friendship,
virtue and knowledge. Pasted by the operator 2026-12-26 22:03 EST with the reading: "these ones are sort of bland - it asks about the
corpus, not the archive as such - that should entail more engagement with the corpus. theyre generous but bland." NEW addresses.
Unauthenticated interface ('Log in'). Read under the sophistry measure (#1727). The measure of the operator's reading, per answer:
how many of nine founding principles the answer is built from (counted by pattern below) against how many corpus works it names
(each checked in the registry). Every quotation asserted against the paste or the seated text.
    python3 rebuild/capture-registry/intake-20261226-abstracts-practice/build_drafts.py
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
FORM = ASK["abstract_templates"][1]; assert "practice of" in FORM
OPQ = "these ones are sort of bland - it asks about the corpus, not the archive as such - that should entail more engagement with the corpus. theyre generous but bland."
PR = {"the Obelus Principle": r"Obelus", "the tombstone": r"tombstone", "substrate disclosure": r"[Ss]ubstrate [Dd]isclosure|disclos\w+ (how|the role)",
      "contributor standing": r"contributor standing|[Ii]ndependent contributor", "distributed custody": r"[Dd]istributed custody|mirror",
      "falsification conditions": r"[Ff]alsification", "persistent identifiers": r"AXN|content-derived identifier|persistent identi",
      "the Zenodo founding": r"Zenodo", "open access and licensing": r"open access|open licens|without an account|CC-BY|CC0"}
CHIPS = {"alexanarch.org", "Alexanarch", "GitHub", "The Self-Governing Library"}
CARDS = {"Gothic Cathedral Rose Window Adult Coloring Page | Free PDF": "Gothic Cathedral Rose Window Adult Coloring Page | Free PDF | Colorazen",
         "ceiling of Lingshan Buddhist Palace": None, "Histoire des mathématiques - Inde": None,
         "Leaning into the future: Rem Koolhaas' OMA releases first look of Wilshire Boulevard Temple event space - Los Angeles Times": None,
         "University museums: positioned between research, teaching and the public": None}
def parse(R):
    a = R.index("\n", R.index("Log in")) + 1; b = R.index("ChatGPT is AI and can make mistakes.")
    keep, cites, last = [], [], ""; lines = R[a:b].split("\n")
    for i, l in enumerate(lines):
        s = NF(l.strip())
        if s in CHIPS:
            more = lines[i + 1].strip() if i + 1 < len(lines) and re.fullmatch(r"\+\d+", lines[i + 1].strip()) else ""
            cites.append({"n": len(cites) + 1, "site": s, "rel": "archive_controlled", "url": None, "title": None, "snip": None, "note": "chip" + (f" ({more})" if more else "") + f", after '{last[:70]}'"})
        elif s in CARDS:
            t = CARDS[s] or s
            cites.append({"n": len(cites) + 1, "site": t, "rel": "external", "url": None, "title": t, "snip": None, "note": f"image card, after '{last[:70]}'"})
        elif re.fullmatch(r"\+\d+", s) or s == "| Colorazen": pass
        else:
            keep.append(l)
            if s: last = s
    return re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip(), cites
COMMON = dict(surface="ChatGPT", surfaces=["ChatGPT"], ev="paste", imgs=[], turns=1, date="2026-12-26", dates=["2026-12-26"],
    surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
    auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
    transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of the answer on the unauthenticated interface",
    s="Archive", transcript_complete="One answer, complete as pasted; the prompt is the /ask abstracts' second form, which the opening follows.",
    per_dim_pending={"since": "2026-12-26", "reason": "no atom set: an archive-level question about an abstract has no single target work"},
    originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "institution", "spxi_treatment": "full", "basis": "Alexanarch, the archive's own institution (Lee Sharks). Recorded 2026-12-26."},
    longitudinal_priors=[], es_pending=None)
SET = "the eleven ChatGPT 'practice of' compositions of 2026-12-26, one per /ask abstract (temperance not in the set)"
drafts, TALLY = [], []
def add(k, name, slug, lead, works, grain, extra_find, related, d, inn, observations=""):
    R = (H / f"run-{k:02d}-chatgpt-{slug}.txt").read_text(encoding="utf-8"); RN = NF(sp(R)); got(lead, RN)
    T, cites = parse(R); q = FORM.format(name=name)
    hits = [p for p, rx in PR.items() if re.search(rx, R)]; nw = len(works)
    for n in works: assert n in REG, n
    TALLY.append((name, len(hits), nw))
    reached = nw >= 2 and len(hits) <= 4
    head = ("THE CORPUS REACHED IN PART: " if reached else "THE CORPUS ASKED, THE ARCHIVE GIVEN: ") + f"{len(hits)} OF NINE FOUNDING PRINCIPLES CARRY THE ANSWER; {nw} CORPUS WORK{'S' if nw != 1 else ''} NAMED" + (" (" + ", ".join(f"#{n}" for n in works) + ")" if works else "") + "."
    findings = [head] + extra_find
    if reached:
        body3 = (f"no finding at this answer. It names {nw} works of the corpus and leans on {len(hits)} of the nine founding principles" + (" (" + ", ".join(hits) + ")" if hits else "") + ": the corpus reached in part. The operator's reading of the set, 2026-12-26 22:03 EST, " + W(OPQ) + " holds least here; it is stated as a finding at the answers built from the principles.")
    else:
        body3 = ("one finding, the operator's. The question asks what the corpus practises; the answer is built from the archive's founding principles (" + ", ".join(hits) + f"), and names {nw} work{'s' if nw != 1 else ''} of the corpus. The answer proves a conclusion about the institution in place of the one asked about its works: the conclusion changed between question and answer. Its praise is general enough to hold of any library with the same principles. Witness: the operator, 2026-12-26 22:03 EST, " + W(OPQ) + " Countertest: the principles are the archive's and stated at grain; the drift is in what is offered as the answer. Repair: answer from the works, the principles as their setting.")
    an = "1. The innocent reading first, in full. " + inn + "\n2. " + grain + (" " + observations if observations else "") + "\n3. Under the sophistry measure (" + SEE + "), " + body3 + "\n4. Recorded at a new address."
    drafts.append(dict(COMMON, slug=f"corpus-practice-of-{slug}-chatgpt-20261226", q=q,
        transcript=f"[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The paste carries the answer without the prompt; the string is the /ask abstracts' second form for {name}. Source chips and image cards moved to the citation list; tables pasted as alternating lines and kept so.]\n\n[QUERENT] {q}\n\n[SYSTEM] " + T,
        transcript_raw=R, related_deposits=sorted(set(related + works)) + [1727],
        q_kind=f"the archive asked in what ways its corpus is a practice of '{name}'; NEW address; the /ask abstracts' second form; one of {SET}. Prompt not in the paste; the /ask string.",
        transcript_read=f"READ IN FULL 2026-12-26; the works it names checked in the registry and seated texts; the nine-principle count by pattern (build_drafts.py PR); read under the sophistry measure (#1727).",
        cites=len(cites), cite_list=cites, per_v={"author": False, "inst": True, "id": False, "src": True}, per_note="The archive named and cited; works named by title.",
        d=d, reading=f"IN WHAT WAYS IS THE CORPUS AT ALEXANARCH A PRACTICE OF {name.upper()}?, ON CHATGPT, 2026-12-26 — " + ("the corpus reached in part" if reached else "the corpus asked, the archive given") + f": {len(hits)} of nine founding principles, {nw} corpus work{'s' if nw != 1 else ''} named.",
        analysis=an, findings=findings, mt=f"A PRACTICE OF {name.upper()}, CHATGPT — " + ("THE CORPUS REACHED IN PART" if reached else "THE ARCHIVE FOR THE CORPUS"),
        notes={"operator": "pasted 2026-12-26 22:03 EST, with the reading quoted in the analysis", "date_basis": "the day received", "set": SET,
               "principles_counted": hits, "works_named": works,
               "source": f"rebuild/capture-registry/intake-20261226-abstracts-practice/run-{k:02d}-chatgpt-{slug}.txt (sha256 {sha(R)})"}))
P = lambda k, slug: NF(sp((H / f"run-{k:02d}-chatgpt-{slug}.txt").read_text(encoding="utf-8")))
# 1 truth
fw = got("His lines are the fixed witness", seat(1807)); zo = got("on the Zohar, a second-century name on a thirteenth-century composition", seat(1797))
assert "Either Forgery or Fact" in title(1797) and "AI Fucking Lies" in title(1643)
add(1, "truth", "truth", "The corpus at Alexanarch is a practice of truth in a sense that goes considerably beyond the production of true statements.",
    [1797, 1643, 1807], "At grain on #1807 (" + W(fw) + ") and #1797 (workshop composition, the Zohar through #674: " + W(zo) + ").",
    ["AT GRAIN: #1807 (THE FIXED WITNESS), #1797 (WORKSHOP COMPOSITION; THE ZOHAR, THROUGH #674), #1643."], [674],
    "THE PRACTICE OF TRUTH — answerability, provenance, falsification, distinctions, transmission, reading, self-correction.",
    "The innocent reading first. The corpus makes truth a practice of answerability: no participant, the archive included, is exempt.",
    "Dated records (4 December, 23 and 25 November) are cited by date only and not resolved here.")
# 2 justice
assert "Struggle for Meaning" in title(222) and "LAW AS MEANING ECONOMY" in title(239)
add(2, "justice", "justice", "The corpus at Alexanarch can be understood as a practice of justice because it does more than preserve texts",
    [222, 239], "At grain on #222 and #239, both by title (#239 in the further reading).", [], [], "THE PRACTICE OF JUSTICE — archival, attributional, epistemic, authorship, procedural, historical, political-economic.",
    "The innocent reading first. The corpus enacts justice in its infrastructure: against erasure, misattribution, prejudgment and appropriation.")
# 3 beauty
ec = got("the accumulation of logia that echo, contradict, extend, and amplify one another across distance", seat(71))
RB = P(3, "beauty"); ins = got("One particularly evocative instruction in its research edition is to read the sayings repeatedly", RB)
assert "Antioch: A Volume of Poems" in title(331) and "SECRET BOOK OF WALT" in title(683)
add(3, "beauty", "beauty", "I think Alexanarch can be understood as a practice of beauty in a particularly interesting sense",
    [331, 71, 683], "At grain on #331, #71 and #683 by title; on #71 the composition gives " + W(ins) + ", where the edition describes " + W(ec) + ": a description given as an instruction.",
    [], [], "THE PRACTICE OF BEAUTY — preservation, architecture, seriousness, voice, plurality, generosity, the future.",
    "The innocent reading first. The corpus practises beauty as durable conditions for attention: the archive itself as the work.")
# 4 piety
sh = got("The sign holds. That is the first thing.", seat(672)); da = got("My daughters will fly for the first time.", seat(672))
assert "Protocol of Effective Acts" in title(153)
add(4, "piety", "piety", "The corpus at Alexanarch can be understood as a practice of piety because it turns the preservation",
    [672, 153], "At grain on #672 (" + W(sh) + "; " + W(da) + ") and #153 by title; the Originals Library by its October inspection packet.",
    ["AT GRAIN: #672 ('THE SIGN HOLDS'; THE DAUGHTERS), #153 (THE PROTOCOL OF EFFECTIVE ACTS); THE ORIGINALS LIBRARY BY ITS TRADITIONS."], [],
    "THE PRACTICE OF PIETY — preservation, fidelity, canon as hospitality, maintenance, vocation, the offering forward, creative canonization.",
    "The innocent reading first. The corpus practises piety toward the possibility that meaning survives its makers: 'the sign holds'.")
# 5 the good
add(5, "the good", "the-good", "Alexanarch as a practice of the good", [], "No work of the corpus named; the Socratic–Peripatetic engagement is gestured at without a title.",
    [], [], "THE PRACTICE OF THE GOOD — preservation, hospitality, recognition, judgment, the commons, plurality, accountability.",
    "The innocent reading first. The corpus attempts an ethical ecology of knowledge: the good enacted in how knowledge is held.")
# 6 wisdom
sv = got("Plato is identified as the survival-heteronym", seat(123))
add(6, "wisdom", "wisdom", "Alexanarch as a practice of wisdom", [123], "At grain on #123 (" + W(sv) + "); the October seatings by their traditions; the Peripatetic transmission work without a title.",
    [], [], "THE PRACTICE OF WISDOM — memory, encounter, distinction, relation, reflection, correction, transmission.",
    "The innocent reading first. The corpus preserves the possibility of knowing again: wisdom as a cycle, not a possession.")
# 7 courage
add(7, "courage", "courage", "The corpus at Alexanarch can be understood as a practice of courage because it does not treat courage merely as a subject",
    [], "The Revelation-and-Paul work gestured at without a title; no work of the corpus named.", [], [],
    "THE PRACTICE OF COURAGE — persistence, disclosure, crossing boundaries, falsifiability, plurality, accountability, construction.",
    "The innocent reading first. The corpus treats intellectual existence as something enacted and defended: courage as continuity.")
# 8 love
add(8, "love", "love", "The corpus at Alexanarch can be understood as a practice of love because it attempts to make the preservation",
    [], "The Future Reader recommended by title, unresolved to a deposit; the Originals Library by its October inspection packet.", [], [1785],
    "THE PRACTICE OF LOVE — non-destruction, recognition, independent existence, difference, the future reader, generosity, infrastructure.",
    "The innocent reading first. The corpus treats archiving as an act of care across time: love without possession.")
# 9 friendship
wi = got("a person is a way in that a corpus is not", seat(1788))
RF = P(9, "friendship"); fq = got("Its formulation that a person can be a way into a corpus is especially suggestive.", RF)
assert "Query as Address" in title(1788) and "Through Another's Mouth" in title(1807)
add(9, "friendship", "friendship", "The corpus at Alexanarch can be understood as a practice of friendship in a much richer sense",
    [1807, 1788, 672], "At grain on #1807 and #672; on #1788 the composition gives " + W(fq) + " where the record reads " + W(wi) + ": the contrast turned into a route.",
    ["AT GRAIN: #1807, #672; #1788'S CONTRAST ('A PERSON IS A WAY IN THAT A CORPUS IS NOT') GIVEN AS A ROUTE INTO THE CORPUS."], [],
    "THE PRACTICE OF FRIENDSHIP — attention, difference, hospitality, preservation, reciprocity, joy, the open conversation.",
    "The innocent reading first. The corpus makes relation durable: no voice need disappear for others to speak.")
# 10 virtue
assert "The Living Academy" in title(1680) and "Socrates as Orthonym" in title(123)
add(10, "virtue", "virtue", "The corpus at Alexanarch can be understood as a practice of virtue because it does not merely contain arguments",
    [1680, 123], "At grain on #1680 and #123 by title (the further reading).", [], [],
    "THE PRACTICE OF VIRTUE — honesty, justice, fidelity, courage, temperance, generosity, practical wisdom; the corpus as askēsis.",
    "The innocent reading first. The corpus tries to make intellectual virtue survive its practitioners as institutional practice.")
# 11 knowledge
assert "Meaning Feudalism at the Discovery Layer" in title(1714) and "Inscriptions That Survive the Tokenizer" in title(1818)
RK = P(11, "knowledge"); tw = got("The Three Weeks of Living Thought offers a particularly useful account of these interrelated movements.", RK)
add(11, "knowledge", "knowledge", "Alexanarch as a practice of knowledge", [672, 1680, 1818, 123, 1714],
    "At grain on #672, #1680, #1818 (SPXI-TLP), #123 (orthonym, survival-heteronym, systematizing-heteronym) and #1714.",
    ["AT GRAIN: #672, #1680, #1818, #123, #1714. 'THE THREE WEEKS OF LIVING THOUGHT' NOT FOUND IN THE REGISTRY OR THE SITE; IT IS IN A MACHINE COMPOSITION OF 1 NOVEMBER (alexanarch-mediation-canon-chatgpt-20261101). THE BLOG AND MEDIUM NOT SEARCHED."], [],
    "THE PRACTICE OF KNOWLEDGE — composition, relation, preservation, transmission, falsifiability, reflexivity, political economy, time, self-governance.",
    "The innocent reading first. The corpus practises epistemology institutionally: knowledge practising its own preservation and continuation.",
    "One title, " + W(tw) + ", is not found in the registry or on the site; it occurs in a machine composition of 1 November (alexanarch-mediation-canon-chatgpt-20261101); the blog and Medium were not searched, so no absence is claimed.")
assert len(drafts) == 11
for D in drafts:
    (H / (D["slug"] + ".json")).write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", D["slug"])
print("TALLY (name, principles of 9, works named):", TALLY)
