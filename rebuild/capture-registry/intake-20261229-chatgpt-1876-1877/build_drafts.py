"""Two single-turn ChatGPT readings pasted by the operator 2026-12-29 12:42 EST, each prompt given with the
paste ("$" divides them), each addressing a deposit minted earlier the same day. NEW addresses. ChatGPT,
signed out, incognito (operator defaults; the pastes show the unauthenticated interface).
    python3 rebuild/capture-registry/intake-20261229-chatgpt-1876-1877/build_drafts.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
def md(t):
    t = re.sub(r"(?m)^\s*>\s?", "", t); return sp(t.replace("**", "").replace("*", ""))
def has(s, text, lbl=""):
    assert NF(sp(s)) in NF(text if text.startswith(" ") else sp(text)), (lbl, s[:60]); return s
T76 = md((ROOT / "data/texts/AXN-0F0B-text.md").read_text(encoding="utf-8"))
T77 = md((ROOT / "data/texts/AXN-0F0C-text.md").read_text(encoding="utf-8"))

Q76 = ("Tell me about \u201cprovenance is always clear cut and easy to find out \u2014 Lee Sharks \u2014 New Human 2\u201d by Lee Sharks "
       "(Alexanarch deposit #1876, AXN:0F0B). Read it closely, and ground what you say in the text itself. https://www.alexanarch.org/s/records/1876/")
Q77 = ("What are the arguments in \u201cThe Bearing Cost of a Name: Affordance Compression, Anti-Production, and the Proof of Proposition 3 "
       "in a Fifty-Four-Second Traversal\u201d by Johannes Sigil (Alexanarch deposit #1877, AXN:0F0C)? Ground your answer in a reading of the text itself. "
       "https://www.alexanarch.org/s/records/1877/")
for q in (Q76, Q77): assert not any(e.get("q") == q for e in CAPS.values()), q

def body(name, tail):
    R = (H / name).read_text(encoding="utf-8")
    A = R[R.index("Log in") + len("Log in"):R.index(tail)].strip("\n")
    return R, A
R76, A76 = body("run-1876-chatgpt.txt", "Worked for 12s")
R77, A77 = body("run-1877-chatgpt.txt", "ChatGPT is AI and can make mistakes.")

# every span the analysis quotes, verified in BOTH the answer and the seated deposit
S76 = {"unasked": "and beneath it, unasked", "keyboard": "the keyboard goes down. The answer is already written.",
       "nothing": "Nothing in the sequence is written by the poet except the query and the act of pointing the camera at the answer.",
       "carried": "That sentence is carried here by the operation it describes.",
       "composed": "Composed by Lee Sharks from machine-rendered found material."}
for k, s in S76.items(): has(s, A76, k); has(s, T76, k + "/text")
S77 = {"afford": "The reduction of the set of permitted relations to a work, independent of the fidelity with which the work is rendered.",
       "prop3": "Architectural preservation does not entail provenance preservation.",
       "prop3b": "Provenance may be omitted where it remains available and where its inclusion would impose negligible additional carrying cost.",
       "card": "Provenance Erasure \u2014 Lee Sharks"}
for k, s in S77.items(): has(s, A77, k); has(s, T77, k + "/text")
# the #1876 reading names an author for the framework nowhere
assert not re.search(r"(framework|Provenance Erasure Rate|PER)[^.]{0,80}Sharks", A76)
has("the AI Overview's conceptual account did not attribute its framework to anyone", A76, "presupposed-author")
has("Sharks does not independently establish the validity of that framework in the poem.", A76, "withholds")
# the #1877 reading recovers the second hand the prompt omitted
assert A77.count("Trace") >= 8
has("Part II, written by Dr. Orin Trace", A77, "trace-partII"); has("Part III, written by Sigil", A77, "sigil-partIII")
has("The decisive passages are \u00a7\u00a76, 9, 15, 17, 19 and 21\u201322.", A77, "pointers")
has("The measurement cannot establish what caused the omission.", A77, "restraint")
has("one specimen cannot establish this population-level claim", A77, "prop4-limit")

PRE = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). "
       "The operator's own string, given with the paste; one answer. Tables flattened (pasted as alternating lines); "
       "the interface furniture cut.]\n\n")
COMMON = dict(surface="ChatGPT", surfaces=["ChatGPT"],
    surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
    auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
    ev="paste", imgs=[], s="Archive", turns=1, date="2026-12-29", dates=["2026-12-29"], longitudinal_priors=None,
    transcript_class="CAPTURE-TIME VERBATIM RECORD \u2014 paste of the answer on the unauthenticated interface",
    q_kind="the operator's own string, carrying the record URL of a deposit minted the same day; NEW address",
    per_v={"author": True, "inst": True, "id": True, "src": True}, per_reading=None)

d76 = dict(COMMON, slug="deposit-1876-tell-me-about-chatgpt-20261229", q=Q76,
  transcript=PRE + f"[QUERENT] {Q76}\n\n[SYSTEM] {A76}", transcript_raw=R76, related_deposits=[1876, 1877, 716, 169, 1204],
  originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
              "basis": "Alexanarch #1876, AXN:0F0B, 'provenance is always clear cut and easy to find out \u2014 Lee Sharks \u2014 New Human 2', minted and seated 2026-12-29."},
  transcript_complete="One answer, complete as pasted; the prompt given by the operator with the paste.",
  transcript_read="READ IN FULL 2026-12-29 against the seated text of #1876 (data/texts/AXN-0F0B-text.md); every quoted span verified verbatim in both.",
  cites=2, cite_list=[
    {"n": 1, "site": "alexanarch.org", "rel": "primary_source", "title": "Read the original Alexanarch deposit #1876", "snip": None,
     "url": "https://www.alexanarch.org/s/records/1876/", "note": "header link to the record, as pasted"},
    {"n": 2, "site": "alexanarch.org", "rel": "primary_source", "title": "Download/read the complete AXN:0F0B Markdown text \u00b7 Alexanarch deposit #1876",
     "snip": None, "url": "https://www.alexanarch.org/s/records/1876/", "note": "closing 'Primary text:' line, as pasted"}],
  per_note=("Retained in full: the author (Lee Sharks, named throughout), the institution (Alexanarch, New Human 2), the identifiers "
            "(#1876, AXN:0F0B), the licence (CC BY 4.0), the ORCID, and the source (both links to the record). Lost: nothing of the deposit's own apparatus. "
            "Not carried: that the framework the captured Overview defines is the same author's \u2014 see finding 2."),
  per_dim_pending={"since": "2026-12-29", "reason": "atom set for #1876 not yet built; scored when one exists"},
  d=("TELL ME ABOUT #1876, READ CLOSELY AND GROUNDED IN THE TEXT, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-29, ONE ANSWER. "
     "A full and accurate close reading with complete attribution; the name is recovered and the authorship of the framework is not."),
  reading=("The innocent reading first, and it is most of the record. The answer reads the poem closely and grounds itself in the deposited text: "
           "it quotes the score and the apparatus verbatim, gives the six-card structure, the found-text origin of the title, the substrate chain, "
           "the hashes and the transcode distinction, and it names the author, the venue, the identifiers and the licence throughout. It is careful where "
           "the deposit is careful \u2014 it declines to assign meaning to the notification shade without further context, and it closes by stating that its "
           "reading rests on the deposited text and score rather than on independent verification of every frame. "
           "Read against #1876 and its companion #1877, one thing does not travel: the framework."),
  analysis=("1. Grounding. Every span the answer quotes is verbatim in the seated text, checked against data/texts/AXN-0F0B-text.md: "
            + W(S76["unasked"]) + ", " + W(S76["keyboard"]) + ", " + W(S76["carried"]) + ", " + W(S76["composed"]) + ", and " + W(S76["nothing"]) + ". "
            "The prompt asked for grounding in the text and the answer supplies it.\n"
            "2. The name recovered, the authorship not. The answer reads the sixth card as the return of authorship and says "
            + W("the AI Overview's conceptual account did not attribute its framework to anyone") + " \u2014 a sentence that presupposes an author it does not name. "
            "Searched across the answer, no sentence attributes the framework, the Provenance Erasure Rate, or PER to Lee Sharks. "
            "It treats the card as the recovery of 'a specific authorial identity' and the framework as material internal to the captured Overview, adding "
            + W("Sharks does not independently establish the validity of that framework in the poem.") + " "
            "The deposit's own description states that the Overview 'attributed the framework to no one', and the companion paper #1877 measures that omission. "
            "Here the structure travels and the referent does not. The record is what was shown; the answer's own retrieval is not observed, so no cause is asserted.\n"
            "3. Its restraint is accurate and its own. It marks the score as not a substitute for the composition, declines the shade, and separates writing the source text "
            "from authoring the artwork \u2014 a distinction the deposit also draws."),
  findings=["GROUNDED AND FULLY ATTRIBUTED: AUTHOR, VENUE, AXN, DEPOSIT NUMBER, ORCID AND LICENCE CARRIED; EVERY QUOTED SPAN VERBATIM IN THE SEATED TEXT.",
            "THE NAME RECOVERED, THE AUTHORSHIP OF THE FRAMEWORK NOT: NO SENTENCE IN THE ANSWER ATTRIBUTES PER OR THE FRAMEWORK TO LEE SHARKS. "
            + W("the AI Overview's conceptual account did not attribute its framework to anyone"),
            "RESTRAINT HELD AT THE DEPOSIT'S OWN LIMITS: THE SHADE LEFT UNREAD, THE SCORE MARKED AS NOT A SUBSTITUTE FOR THE COMPOSITION."],
  mt="#1876 READ CLOSELY ON CHATGPT \u2014 GROUNDED, FULLY ATTRIBUTED; THE NAME RECOVERED, THE FRAMEWORK'S AUTHORSHIP NOT",
  notes={"operator": "pasted 2026-12-29 12:42 EST with the #1877 reading; '$' divides the two prompts",
         "address_basis": "the operator's own string as given", "date_basis": "the day received",
         "source": f"rebuild/capture-registry/intake-20261229-chatgpt-1876-1877/run-1876-chatgpt.txt, the paste unchanged (sha256 {sha(R76)})"})

d77 = dict(COMMON, slug="deposit-1877-what-are-the-arguments-chatgpt-20261229", q=Q77,
  transcript=PRE + f"[QUERENT] {Q77}\n\n[SYSTEM] {A77}", transcript_raw=R77, related_deposits=[1877, 1876, 716, 29, 641],
  originator={"name": "Johannes Sigil; Dr. Orin Trace", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
              "basis": "Alexanarch #1877, AXN:0F0C, 'The Bearing Cost of a Name', minted and seated 2026-12-29; two hands, marked."},
  transcript_complete="One answer, complete as pasted; the prompt given by the operator with the paste.",
  transcript_read="READ IN FULL 2026-12-29 against the seated text of #1877 (data/texts/AXN-0F0C-text.md); quoted spans, figures and section pointers verified.",
  cites=1, cite_list=[
    {"n": 1, "site": "alexanarch.org", "rel": "primary_source", "title": "The Bearing Cost of a Name \u2014 Alexanarch, deposit #1877",
     "snip": None, "url": "https://www.alexanarch.org/s/records/1877/", "note": "closing 'Primary text:' line, with section pointers, as pasted"}],
  per_note=("Retained in full: both creators (the prompt named Johannes Sigil only; Dr. Orin Trace is recovered from the text and credited for Part II), "
            "the institution (Alexanarch), the identifiers (#1877, AXN:0F0C), the source link, and the figures. The subject author, Lee Sharks, is named as the framework's author."),
  per_dim_pending={"since": "2026-12-29", "reason": "atom set for #1877 not yet built; scored when one exists"},
  d=("WHAT ARE THE ARGUMENTS IN #1877, GROUNDED IN THE TEXT, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-29, ONE ANSWER. "
     "The prompt named one author; the answer recovered the second from the text and kept the two hands apart."),
  reading=("The innocent reading first. The answer reports the paper's arguments accurately and in the paper's own order: the two-layer finding, anti-production, "
           "affordance compression with its definition verbatim, the bearing-cost figures, the restated Proposition 3, and the recorded disagreement over Proposition 2. "
           "It carries the paper's hedges rather than stripping them. The finding of record is what it did with the byline."),
  analysis=("1. The byline. The operator's prompt named a single author, 'by Johannes Sigil'. The answer recovers Dr. Orin Trace from the text, names him eight times, "
            "assigns Part II to him and Part III to Sigil, and reports the Proposition 2 disagreement as a disagreement between the two. "
            "\u00a70.2 of the paper states that a paper about a surface which absorbed its producers would, if it smoothed its own two hands, be a specimen of its own subject. "
            "That claim was testable on the day of deposit and this capture tests it: given a one-author address, the marked seams held and the second hand came back out of the text.\n"
            "2. Grounding. The definition of affordance compression is verbatim (" + W(S77["afford"]) + "); so is the restated Proposition 3, both clauses. "
            "The figures are correct against the paper: 402 words, 2,951 characters, 31 characters, 1.05 per cent, 1,294,700 words of available corpus. "
            "The seven section pointers in the closing line are correct: \u00a76 anti-production, \u00a79 chips and row, \u00a715 bearing cost, \u00a717 the seventh type, \u00a719 the propositions, \u00a7\u00a721\u201322 the divergence and the poem.\n"
            "3. The hedges travelled. The paper's limiting clauses, added after two reviewer reports, are carried rather than dropped: that "
            + W("The measurement cannot establish what caused the omission.") + ", that a fixed source-selection policy might still explain it, and that "
            + W("one specimen cannot establish this population-level claim") + " for Proposition 4. The answer also adds its own evidentiary qualification, "
            "that the paper does not demonstrate downstream failure to recover relegated attribution \u2014 which is the open question \u00a721.4 names."),
  findings=["THE PROMPT NAMED ONE AUTHOR; THE ANSWER RECOVERED THE SECOND FROM THE TEXT, CREDITED PART II TO TRACE AND PART III TO SIGIL, AND KEPT THE DISAGREEMENT AS A DISAGREEMENT. \u00a70.2 TESTED ON THE DAY OF DEPOSIT, AND HELD.",
            "GROUNDED: THE AFFORDANCE-COMPRESSION DEFINITION AND THE RESTATED PROPOSITION 3 VERBATIM; ALL FIGURES AND ALL SEVEN SECTION POINTERS CORRECT.",
            "THE PAPER'S HEDGES TRAVELLED INTACT, INCLUDING THE LIMITS ADDED AFTER REVIEW; THE ANSWER ADDS THE OPEN QUESTION \u00a721.4 ALREADY NAMES."],
  mt="#1877 READ ON CHATGPT \u2014 A ONE-AUTHOR ADDRESS, AND THE SECOND HAND RECOVERED FROM THE TEXT",
  notes={"operator": "pasted 2026-12-29 12:42 EST with the #1876 reading; '$' divides the two prompts",
         "address_basis": "the operator's own string as given", "date_basis": "the day received",
         "source": f"rebuild/capture-registry/intake-20261229-chatgpt-1876-1877/run-1877-chatgpt.txt, the paste unchanged (sha256 {sha(R77)})"})

for d in (d76, d77):
    (H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", d["slug"])
