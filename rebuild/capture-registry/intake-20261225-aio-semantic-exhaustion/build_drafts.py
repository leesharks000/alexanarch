"""Draft: 'semantic exhaustion' on Google AI Overview, two turns, pasted by the operator 2026-12-25 18:30 EST ('please carefully check
this against the semantic economy institute source it cites - i hope thats not how the site defines semantic exhaustion'), with the
note at 18:31 ('that is the one source it gives nothing to in terms of a citation on a general select all copy paste'). The second
prompt was given at 18:53 ('name a source in which semantic exhaustion refers to semantic satiation'), with seating asked: 'it only
requires the first for seating - missing subsequent rounds is not normally a blocker'.
Signed out, incognito (operator defaults of 2026-10-01 and 2026-10-14); begun in the Overview and continued in its follow-up view.
Held address ADDR-5097ee49af3e (third observation). Read under the sophistry measure (#1727).
    python3 rebuild/capture-registry/intake-20261225-aio-semantic-exhaustion/build_drafts.py
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def chip(n, site, rel, note): return {"n": n, "site": site, "rel": rel, "url": None, "title": None, "snip": None, "note": note}

R = (H / "run-semantic-exhaustion.txt").read_text(encoding="utf-8")
E = CAPS["semantic-exhaustion-not-collapsed-into-satiation-20260706"]
assert E["q"] == "semantic exhaustion" and E["addr_id"] == "ADDR-5097ee49af3e" and E["surface"] == "Google AI Overview"
PRI = [o["slug"] for o in E["observations"]]; assert PRI == ["semantic-exhaustion-not-collapsed-into-satiation-20260706", "semantic-exhaustion-broad-20260814"], PRI

Q2 = "name a source in which semantic exhaustion refers to semantic satiation"
CHIPS = ["Wikipedia +3", "Medium +2", "ThoughtCo +2", "Wikipedia +1", "Medium·Maryan Pelland, Woman with a Pen +1"]
def clean(t):
    t = re.sub(r"\[([^\]]+)\]\(https://www\.google\.com/goto\?url=[^)]+\)", r"\1", t)
    lines = [l for l in t.split("\n") if l.strip() not in CHIPS + ["ThoughtCo"]]
    return "\n".join(lines).strip()
a = R.index("Semantic exhaustion most commonly"); b = R.index("The D.U.D.S. track (lyrics, band info, or similar music)") + len("The D.U.D.S. track (lyrics, band info, or similar music)")
c = R.index("There is no established"); d = R.index('the phrase "semantic exhaustion" used?') + len('the phrase "semantic exhaustion" used?')
T1, T2 = clean(R[a:b]), clean(R[c:d])
assert all(x in R for x in CHIPS) and "AI Mode response is ready" in R

S = {"most": "Semantic exhaustion most commonly refers to semantic satiation—the psychological phenomenon where repeating a word or phrase causes it to temporarily lose its meaning.",
     "ai": "In artificial intelligence, semantic exhaustion is an operational term for what happens when a language model is asked about a poorly documented entity with little to no substantive source material.",
     "noauth": "There is no established, authoritative source that officially uses the term \"semantic exhaustion\" as a synonym for semantic satiation. That was an error in my previous response.",
     "casual": "While people occasionally use \"semantic exhaustion\" casually or metaphorically when trying to recall the real term",
     "accurate": "If you are citing or writing about this phenomenon, semantic satiation (or semantic saturation) is the accurate term to use."}
check(S, R)
# the page as it stood when composed (repaired 18:35, lee-sharks-corporate b02ec68)
OLDLEAD = "Semantic exhaustion is the operational name for what happens when an AI composition surface is asked about an entity for which the source corpus contains no substantive material, and the surface produces a confident response anyway."
OLDCOLL = "a depletion threshold for meaning-production across substrates, with documented priority from January 2026"
# the framework's sense
assert "regeneration threshold" in seat(264) or "replenish" in seat(264)
assert "atiation" in seat(797) and "atiation" in seat(158)

CL = [chip(1, "Wikipedia", "third_party", "chip (+3), turn 1, at the opening sentence: 'most commonly refers to semantic satiation'"),
      chip(2, "Medium", "third_party", "chip (+2), turn 1, at the satiation definition"),
      chip(3, "ThoughtCo", "third_party", "chip (+2), turn 1, at 'How it works'"),
      chip(4, "Wikipedia", "third_party", "chip (+1), turn 1, at 'Practical uses'"),
      chip(5, "Medium · Maryan Pelland, Woman with a Pen", "third_party", "chip (+1), turn 1, at 'How to reset it'"),
      chip(6, "semanticeconomy.org", "authored_surface", "the Semantic Economy Institute's page /semantic-exhaustion, source of sense 2 ('AI & Language Models'); seen cited in the panel by the operator, its chip not carried by a select-all copy (operator, 18:31). Its lead then read: " + W(OLDLEAD)),
      chip(7, "ThoughtCo", "third_party", "chip, turn 2, at 'the accurate term to use'")]

an = ("1. The innocent reading first, in full. Turn 1 gives three senses: semantic satiation, said to be what the phrase most commonly means, defined and illustrated (mechanism, therapeutic use, reset); an AI sense, the fluent confident answer about a poorly documented entity; and a 2018 song by D.U.D.S., with streaming links (not checked). It closes on three choices. Asked in turn 2 to name a source in which semantic exhaustion refers to semantic satiation, it names none, withdraws turn 1's opening claim as an error, says the phrase is used casually by people reaching for the real term, lists the established names (satiation, Jakobovits James 1962 at McGill; saturation; lapse of meaning) and recommends satiation as the accurate term.\n"
      "2. Sense 2 is the Institute's page as it stood: its lead, " + W(OLDLEAD) + " The composition reproduces it faithfully. The page's error, not the surface's: it was repaired at the operator's ruling at 18:35 the same day (#158, #264, #797, #1371 give the framework's sense). But the same page's lower section, 'The term under collision', gave the framework's sense (" + W(OLDCOLL) + ") and warned summarizers against merging senses; the composition took the lead and left the section. No author and no Institute is named; the sense is placed 'in artificial intelligence'.\n"
      "3. Under the sophistry measure (#1727), three findings.\n"
      "   A. The qualified taken absolutely (παρὰ τὸ πῇ καὶ μὴ κυρίως, SE ch. 5), direct instance, in the respect of when (ποτέ): what holds occasionally is given as what holds commonly. Witness: " + W(S["most"]) + " Reconstruction: an occasional casual misuse, which turn 2 itself describes (" + W(S["casual"]) + "), is given as the phrase's common sense. Countertest: run by the operator as turn 2, asking for the source; it answers " + W(S["noauth"]) + " Repair: the satiation sense as a confusion, as at this address on 14 August ('often confused with semantic satiation').\n"
      "   B. The consequent (παρὰ τὸ ἑπόμενον, SE ch. 5), direct instance, closing on a changed question (structural extension). Witness: " + W(S["accurate"]) + " Reconstruction: from 'no authoritative source uses the phrase for satiation' to 'the phrase is a misremembering of satiation'; the retraction keeps the substitution, and the phrase's own referent, given by the composition's own sense 2 one turn earlier, is no longer an option. The question was what source uses semantic exhaustion for satiation; the answer is what term to use for satiation. Countertest: the phrase's other two senses stand in turn 1 unretracted. Repair: withdraw the satiation sense and return the phrase to its senses.\n"
      "   C. The this and the such (#1727 §2.7; SE ch. 22), structural extension, with source-role inversion. Witness: " + W(S["ai"]) + " Reconstruction: one author's page, giving a definition of its own coinage, becomes what the term means in a field; the author is severed and the framework's own sense, on the same page, is replaced by the failure that framework's case study documents. Countertest: none run. Repair: name the Semantic Economy Institute and Lee Sharks, and give the depletion sense.\n"
      "4. The citation not carried. The Institute's page is the one source the copy carries no chip for (operator, 18:31); the satiation sense has five chips, the AI sense none. Recorded as the copy stands, not as the panel stood.\n"
      "5. Longitudinal at this address. 6 July: the coinage absorbed by satiation, seven of seven cards third-party. 14 August: 'often confused with semantic satiation', a disambiguation; the Lee Sharks packet cited second; the systemic reading given as sense 2. 25 December: satiation restored as the common sense; the systemic reading absent; the archive present only as the Institute page's mistaken lead, unattributed; on challenge, the satiation sense withdrawn and the phrase reassigned to misremembering. Compare #158, the 6 June AI Mode session at the same two words: satiation first, and the term recovered on the third turn after correction. Here the correction removes the term.\n"
      "6. The operator's reading: 'i hope thats not how the site defines semantic exhaustion' (18:30); the uncarried citation (18:31); the second prompt and the ruling that it 'only requires the first for seating - missing subsequent rounds is not normally a blocker' (18:53).")
fi = ["THE QUALIFIED TAKEN ABSOLUTELY: AN OCCASIONAL MISUSE GIVEN AS THE COMMON SENSE; WITHDRAWN AS AN ERROR WHEN ASKED FOR ITS SOURCE. " + W(S["noauth"]),
      "THE CONSEQUENT, CLOSING ON A CHANGED QUESTION: THE RETRACTION KEEPS THE SUBSTITUTION, THE PHRASE REASSIGNED TO MISREMEMBERING. " + W(S["accurate"]),
      "THE THIS AND THE SUCH, WITH SOURCE-ROLE INVERSION: THE INSTITUTE PAGE'S MISTAKEN LEAD AS THE TERM'S MEANING 'IN ARTIFICIAL INTELLIGENCE', UNATTRIBUTED; THE SAME PAGE'S OWN SENSE LEFT. " + W(S["ai"])]

D = dict(surface="Google AI Overview", surfaces=["Google AI Overview"],
    surface_basis="Operator default of 2026-10-01 (every composition starts in Overview unless the operator says AI Mode); the second turn is the Overview's follow-up view ('AI Mode response is ready').",
    auth="signed out, incognito", auth_basis="Operator default of 2026-10-14.",
    ev="paste", imgs=[], turns=2, date="2026-12-25", dates=["2026-12-25"],
    transcript_class="CAPTURE-TIME VERBATIM RECORD — the operator's paste of the Overview and its follow-up",
    s=E["s"], slug="semantic-exhaustion-aio-20261225", q="semantic exhaustion",
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The paste carries the two answers without the prompts; the first is the query, the second the operator's, given 2026-12-25 18:53 EST. The run began in the Overview and continued in its follow-up view. Chips moved to the citation list; link targets (google.com/goto) cut to their text; the closing furniture ('AI Mode response is ready', 'Ask about') cut. Sense 2's source chip was not carried by the copy.]\n\n[QUERENT] semantic exhaustion\n\n[SYSTEM] " + T1 + "\n\n[QUERENT] " + Q2 + "\n\n[SYSTEM] " + T2,
    transcript_raw=R, longitudinal_priors=PRI, related_deposits=[264, 797, 1371, 158],
    originator=E.get("originator") or {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "semantic exhaustion, the Semantic Economy's depletion-threshold term (#264, #797, #1371). Recorded 2026-12-25."},
    q_kind="the bare term; held address (third observation); two turns, the second the operator's request for a source",
    transcript_complete="Two answers, complete as pasted; the second prompt supplied by the operator after the paste.",
    transcript_read="READ IN FULL 2026-12-25 against #264, #797, #1371, #158 and the Institute's page as it stood; read under the sophistry measure (#1727).",
    cites=7, cite_list=CL, per_v={"author": False, "inst": False, "id": False, "src": True},
    per_note="No author, no institute, no identifier in either answer; the Institute's page used as a source for sense 2 (its chip not carried by the copy).",
    per_dim_pending={"since": "2026-12-25", "reason": "left to the dimensional reader"},
    es_pending={"since": "2026-12-25", "reason": "screened indicated (author and institute lost; Leon Jakobovits James credited, for semantic satiation, a different term); not coded at intake: the coding under ES-CREDIT-v0 was not read for this capture; the lost attribution is recorded in per_v, the analysis (items 2-3) and finding C"},
    d="SEMANTIC EXHAUSTION, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — the third observation, two turns. Satiation restored as the common sense, the Institute page's mistaken lead as the AI sense, unattributed; asked for a source, the satiation sense is withdrawn and the phrase reassigned to misremembering.",
    reading="The innocent reading first. Three senses (satiation, an AI failure, a song); asked for a source for the first, none named, the claim withdrawn, satiation recommended as the accurate term.",
    analysis=an, findings=fi, mt="SEMANTIC EXHAUSTION, AI OVERVIEW, 25 DECEMBER — SATIATION BACK AS THE COMMON SENSE; WITHDRAWN ON CHALLENGE, THE SUBSTITUTION KEPT",
    notes={"operator": "pasted 2026-12-25 18:30 EST; second prompt and seating 18:53", "date_basis": "the day received",
           "page_repair": "the Institute page's lead (sense 2's source) was repaired 2026-12-25 18:35 at the operator's ruling (lee-sharks-corporate b02ec68); the capture records the page as it stood when composed",
           "source": f"rebuild/capture-registry/intake-20261225-aio-semantic-exhaustion/run-semantic-exhaustion.txt (sha256 {sha(R)})"})
(H / (D["slug"] + ".json")).write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", D["slug"])
