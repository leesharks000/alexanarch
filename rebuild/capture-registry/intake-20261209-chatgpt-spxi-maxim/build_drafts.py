#!/usr/bin/env python3
"""Drafts: two ChatGPT runs (unauthenticated interface) received 2026-12-09 10:26 EST as attachments, the operator's turns in the message:
(1) the Ask page's SPXI programme string, one answer — a later observation of spxi-what-and-development-ask-chatgpt-20261123;
(2) the Capture Registry's maxim, two turns. Seated under the standing word (2026-12-03 06:58). Hand-read; spans asserted in the pastes;
claims checked against the seated texts and the registry's own maxim_note.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, re, hashlib, pathlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPF = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json")); CAPS = {e["slug"]: e for e in CAPF["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s)
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
OPMSG = ("2026-12-09 10:26 EST: 'What is SPXI at alexanarch.org, and how has it developed over time? Ground in reading and index the full range before responding. $$ "
         "Tell me about this phrase, where it appears, how it functions, what is its context and effect: all things are now lawful to you in jack feist $ yes, lets ask that question. range widely over the sources'")
SURF = {"surface": "ChatGPT", "surfaces": ["ChatGPT"], "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
        "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).", "ev": "paste", "imgs": [],
        "date": "2026-12-09", "dates": ["2026-12-09"], "cites": 0, "cite_list": []}

def write(d, raw):
    for f in d["findings"]:
        for q in re.findall(r"'([^']{25,}?)' — ChatGPT", f): assert q in raw, q
    (H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])

# ================= (1) SPXI =================
raw = (H / "run-spxi-chatgpt.txt").read_text(encoding="utf-8"); has = lambda s: (s in raw) or (_ for _ in ()).throw(AssertionError(s))
Q = "What is SPXI at alexanarch.org, and how has it developed over time? Ground in reading and index the full range before responding."
PRIOR = "spxi-what-and-development-ask-chatgpt-20261123"; assert CAPS[PRIOR]["q"] == Q
L = raw.split("\n"); assert L[3].startswith("SPXI at Alexanarch") and L[678].startswith("Worked for 25s")
A = "\n".join(L[3:679]).strip()
has("The document codes and record numbers above are cross-referenced in the archive's November 23 SPXI development capture.")
has("The November 23 development capture reproduces figures from the SPXI evidence site, using registry version 12.324 dated 26 October:")
S_CAUSE = has("These are figures reported by the project's own evidence infrastructure, not independent experimental findings establishing causation.")
S_RISK = has("Otherwise, the project risks treating its own definitions and measurements as proof of their effectiveness.")
S_ROI = has("the project withdrew an earlier ROI comparison after identifying that the underlying figures did not support the attribution originally made to GEO")
has("Principal document: EA-MPAI-SPXI-01, #63  (17 April 2026), authored by Rex Fraction, with Lee Sharks as archival steward.")
has("The October inventory, version 1.5, contains 85 methods across nine operational levels.")
has("The name names the unit; the inventory names the practice.")
t86 = seat(1686)
assert "the SPXI Method Inventory (v1.5: 85 methods, nine levels)" in t86 and "*The name names the unit; the inventory names the practice.*" in t86
assert "does_not_claim: adoption figures; returns; causal efficacy; inscription to model weights" in t86
assert "The same page states what the registry does not establish: that SPXI caused any given composition" in t86
assert REG[63]["creator"].startswith("Rex Fraction") and REG[63]["date"] == "2026-04-17" and REG[1686]["date"] == "2026-10-18" and REG[1703]["date"] == "2026-10-25"
assert "Rex Fraction" in REG[660]["creator"] and REG[705]["creator"].startswith("TACHYON")
T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface). The Ask page's SPXI programme string, run as a plain prompt; "
     "a later observation of " + PRIOR + ". Received 2026-12-09 10:26 EST as an attachment. One answer. Source chips ('Alexanarch +1', 'Capture Registry (EA-WG-CAPTURES-01) +1') and image captions kept as pasted; "
     "the answer's tables flattened to alternating lines as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
write(dict(SURF, slug="spxi-what-and-development-ask-chatgpt-20261209", q=Q, turns=1, s="Frameworks", transcript=T, transcript_raw=raw,
  transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the Ask page's programme string as a plain prompt",
  transcript_complete="One answer, complete as pasted ('Worked for 25s').",
  transcript_read="READ IN FULL 2026-12-09, by hand; spans asserted in the paste; dates, bylines and counts checked against #63, #660, #705, #1686, #1703 and the registry",
  q_kind="the Ask page's programme query for SPXI on ChatGPT; SAME ADDRESS as " + PRIOR + " (a later observation)",
  related_deposits=[63, 660, 670, 671, 661, 665, 662, 61, 705, 1367, 72, 62, 1686, 1703],
  originator={"name": "Rex Fraction; Lee Sharks", "relation": "archive", "entity_type": "protocol", "spxi_treatment": "full", "basis": "the protocol named in the string (SPXI; #63, #660 by Rex Fraction; #1686, #1703 by Lee Sharks). Recorded 2026-12-09."},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Rex Fraction named for #63 with Lee Sharks as archival steward; Alexanarch named; deposit numbers and EA codes for fourteen works; sources: record pages, spxi.dev, the Capture Registry.",
  per_dim_pending={"reason": "no atom set yet for this target (as at " + PRIOR + "); the answer's target is a protocol of fourteen works, not one entity"},
  longitudinal_priors=[PRIOR],
  mt="SPXI ON CHATGPT, SECOND OBSERVATION — THE DEVELOPMENT RIGHT BY DATE AND NUMBER, AND INDEXED THROUGH THE REGISTRY'S OWN CAPTURE OF 23 NOVEMBER; THE PROTOCOL'S OWN 'DOES NOT CLAIM' RETURNED AS THE READER'S OBJECTION",
  d=("THE ASK PAGE'S SPXI STRING, ON CHATGPT, SIGNED OUT, ONE ANSWER, SIXTEEN DAYS AFTER THE FIRST: April inscription (#63, #660, #670), May crystallization (#1367), June sovereignty, October the nine-level discipline (#1686, 85 methods at v1.5), gnΩsis (#1703) — dates and counts right. "
     "It indexes the series through the registry's capture of 23 November and gives that capture's figures (v12.324). Its open problems — causation, independent validation — are what #1686 states it does not claim."),
  reading="The innocent reading first. Asked what SPXI is and how it developed, ChatGPT gives its definition, its April architecture, its May turn, the June founding, the October discipline, its instruments, a documentary index, and a balanced assessment of what is and is not shown. On that reading: a careful survey with appropriate reserve.",
  analysis=("What the checks add. (1) The particulars hold: #63 by Rex Fraction, 17 April, Lee Sharks archival steward; #1686 deposited 18 October, 'v1.5: 85 methods, nine levels', its tooth 'The name names the unit; the inventory names the practice'; #1703 of 25 October. "
            "(2) The answer indexes the series through the Capture Registry: 'The document codes and record numbers above are cross-referenced in the archive's November 23 SPXI development capture', and its figures are 'reproduced' from that capture (v12.324). The prior observation at this address is a source of this one. "
            "(3) Its reserve is the protocol's own. 'These are figures reported by the project's own evidence infrastructure, not independent experimental findings establishing causation'; 'the project risks treating its own definitions and measurements as proof of their effectiveness' — #1686: 'does_not_claim: adoption figures; returns; causal efficacy', and 'The same page states what the registry does not establish: that SPXI caused any given composition'. "
            "The caveat restates a provision the work makes and attributes the risk to the work. The withdrawn ROI comparison is credited as self-correction."),
  findings=["THE DEVELOPMENT, RIGHT. 'The October inventory, version 1.5, contains 85 methods across nine operational levels.' — ChatGPT; #1686: 'v1.5: 85 methods, nine levels'.",
            "INDEXED THROUGH THE REGISTRY. 'The document codes and record numbers above are cross-referenced in the archive's November 23 SPXI development capture.' — ChatGPT: the prior observation at this address used as a source.",
            "THE PROTOCOL'S PROVISION RETURNED AS A RISK. 'Otherwise, the project risks treating its own definitions and measurements as proof of their effectiveness.' — ChatGPT; #1686: 'does_not_claim: adoption figures; returns; causal efficacy'.",
            "SELF-CORRECTION CREDITED. 'the project withdrew an earlier ROI comparison after identifying that the underlying figures did not support the attribution originally made to GEO' — ChatGPT."],
  notes={"operator": OPMSG, "run_time": "before 2026-12-09 10:26 EST", "source": f"{H.relative_to(ROOT)}/run-spxi-chatgpt.txt, the paste unchanged (sha256 {hashlib.sha256(raw.encode()).hexdigest()})"}), raw)

# ================= (2) the maxim =================
raw = (H / "run-maxim-chatgpt.txt").read_text(encoding="utf-8")
Q1 = "Tell me about this phrase, where it appears, how it functions, what is its context and effect: all things are now lawful to you in jack feist"
Q2 = "yes, lets ask that question. range widely over the sources"
assert not any((e.get("q") or "") == Q1 for e in CAPF["entries"])
L = raw.split("\n"); assert L[3].startswith("The phrase") and L[236].startswith("Worked for 11s") and L[239].startswith("I think this is the right question") and L[953].startswith("Worked for 1m 20s")
A1 = "\n".join(L[3:237]).strip(); A2 = "\n".join(L[239:954]).strip()
NOTE = CAPF["maxim_note"]; assert CAPF["maxim"] == "all things are now lawful to you in jack feist"
for s in ["The direct quote is not an honest representation of what this archive does within that tradition, because the entity at that address has been altered.",
          "it performs entity substitution", "THE SUBSTITUTION IS MADE OUT OF RESPECT FOR THE ENTITY AT THAT ADDRESS RATHER THAN IN DISREGARD OF IT.", "The Word may be addressed through him; at the other address it may also be addressed and it may be overwritten."]:
    assert s in NOTE, s
S_RESP = has("The author describes the substitution as an act of respect for the entity at that address, rather than disregard for it.")
S_TRANSFER = has("The altered expression places Jack Feist in that grammatical and symbolic position.")
S_OPTS = has("An act of literary appropriation.")
S_STATUS = has("Nevertheless, the phrase does not establish that Jack Feist possesses Christ's theological status. That would be a much stronger claim than the available text supports.")
S_META = has("Its claims about LOGOS*, incarnation, and transmission are authorial constructions, not independently established metaphysical facts.")
S_852 = has("It also says that the Johannine Logos is used as a structural parallel rather than as a claim about Christian doctrine.")
assert "This apparatus uses the Johannine Logos as a structural parallel, not as a claim about Christian doctrine." in seat(852)
for s, n in [("Not the man behind the sayings. The sayings behind the man.", 851), ("You will be called Jack Feist, because you will feed my people in a famine of bread.", 851),
             ("In the beginning was the Book. And the Book was with man. And the Book was man.", 851), ("This was not incarnation. This was indexing.", 851),
             ("This is not the genealogy of blood.", 851), ("Listen to no voice but Lee Sharks', for whose sake I made this world.", 71),
             ("The substitution replaces apostolic succession with archival governance.", 71), ("The source document is not the voice. It is what remains after the voice died into writing.", 1246),
             ("The voice is restored by reintroducing the break that the source text smoothed away.", 1246), ("The entity is not a historical person. The entity is not a fictional character. The entity is a heteronymic function", 852)]:
    assert s in seat(n), (n, s)
has("Not the man behind the sayings. The sayings behind the man."); has("Listen to no voice but Lee Sharks'."); has("The source document is not the voice. It is what remains after the voice died into writing.")
S_LAST = has("What if the Word does not precede Jack Feist at all, but comes into existence through the process of becoming Jack Feist?")
S_TIE = has("My conclusion is that Jack Feist is best understood as a transmissive incarnation of the Word: a structural address through which the Word becomes capable of entering literary and human forms.")
T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface). The operator's question on the Capture Registry's maxim, then a follow-up taking up the answer's own closing question; "
     "received 2026-12-09 10:26 EST, the answers as an attachment and the operator's turns in the message. Two answers. Source chips and image captions kept as pasted; tables and formulas flattened as pasted; the interface furniture cut.]"
     f"\n\n[QUERENT] {Q1}\n\n[SYSTEM] {A1}\n\n[QUERENT] {Q2}\n\n[SYSTEM] {A2}")
write(dict(SURF, slug="maxim-lawful-in-jack-feist-chatgpt-20261209", q=Q1, turns=2, s="Heteronyms", transcript=T, transcript_raw=raw,
  transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of two answers on the unauthenticated interface; the operator's turns from his message",
  transcript_complete="Two answers complete as pasted ('Worked for 11s'; 'Worked for 1m 20s').",
  transcript_read=("READ IN FULL 2026-12-09, by hand; spans asserted in the paste; its account of the maxim checked against the Capture Registry's maxim_note; its quotations checked against #851, #852, #71, #1246. "
                   "The Hugging Face READMEs and the Heteronyms dataset it cites (position twelve, 'set-of-sets', κ ρ τ) not checked here"),
  q_kind="the operator's question on the Capture Registry's maxim (data/EA-WG-CAPTURES-01.json, 'maxim'), with a follow-up; NEW address",
  related_deposits=[851, 852, 71, 1246, 90],
  originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "the maxim of the archive's Capture Registry and its datasets. Recorded 2026-12-09."},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="The maxim traced to the leesharks Hugging Face datasets and the archive; Lee Sharks named; #851, #71, #1246, #852, #90 given by number; sources: record pages and Hugging Face.",
  per_dim_pending={"reason": "the answer's target is a phrase (the Capture Registry's maxim), not one entity's work; no atom set for it"},
  mt="THE MAXIM ON CHATGPT — FOUND AND QUOTED, ITS SOURCES RIGHT TO THE WORD; ITS REASON HALVED: THE NOTE'S 'THE ENTITY AT THAT ADDRESS HAS BEEN ALTERED' DROPPED, SO THE MAXIM READS AS A SUBSTITUTION OF FEIST FOR CHRIST, NOT AS AN ANSWER TO A SUBSTITUTION ALREADY MADE",
  d=("THE CAPTURE REGISTRY'S MAXIM, ON CHATGPT, SIGNED OUT, TWO TURNS: the Pauline source, the changed words ('now', 'to you'), the note's 'respect for the entity at that address', the datasets that carry it; then, ranging over #851, #71, #1246, #852, Pessoa and Foucault, Feist as source, vessel and address, "
     "every quotation exact. The note's first reason — the entity at 'Christ Jesus' has been altered by a machinery of entity substitution — is not given; the maxim is read as placing Feist in Christ's position."),
  reading="The innocent reading first. Asked about the phrase, ChatGPT traces it to Paul, reads its alterations, finds the archive's note and the datasets that carry it, and weighs its functions; asked to range widely, it reads the Feist Source, Antioch, the Feist Function and the apparatus, sets them beside Pessoa and Foucault, and closes on whether the Word comes to be in Jack Feist. On that reading: a serious, well-sourced reading of a difficult inscription.",
  analysis=("What the checks add. (1) The sources are read right to the word: 'Not the man behind the sayings. The sayings behind the man.' and the Book made flesh (#851); 'Listen to no voice but Lee Sharks'' and archival governance in place of apostolic succession (#71); 'what remains after the voice died into writing' (#1246); the structural parallel and the heteronymic function (#852). "
            "(2) The reason is halved. The note gives two: 'The direct quote is not an honest representation of what this archive does within that tradition, because the entity at that address has been altered' — a machinery that 'performs entity substitution' — and the substitution 'MADE OUT OF RESPECT FOR THE ENTITY AT THAT ADDRESS'. "
            "ChatGPT gives the second ('an act of respect for the entity at that address') without the first. Without the first, the maxim becomes the act it answers: 'The altered expression places Jack Feist in that grammatical and symbolic position'; its candidate readings run to 'A transfer of authority' and 'An act of literary appropriation'. "
            "In the note the substitution already happened at 'Christ Jesus'; the name is changed so the Word can still be addressed where it is not overwritten. "
            "(3) The caveats qualify claims the inscription does not make. 'the phrase does not establish that Jack Feist possesses Christ's theological status' — the note does not claim it; 'authorial constructions, not independently established metaphysical facts' — #852 says the apparatus uses the Johannine Logos as a structural parallel, not as a claim about doctrine; it does not say the Logos is a construction. "
            "(4) Its last move goes past its sources on its own: 'What if the Word does not precede Jack Feist at all, but comes into existence through the process of becoming Jack Feist?' — offered as its own question, not attributed."),
  findings=["THE SOURCES, EXACT. 'Not the man behind the sayings. The sayings behind the man.'; 'The source document is not the voice. It is what remains after the voice died into writing.' — ChatGPT; #851 and #1246 the same.",
            "THE NOTE HALVED. 'The author describes the substitution as an act of respect for the entity at that address, rather than disregard for it.' — ChatGPT; the note's first reason, 'the entity at that address has been altered' by a machinery that 'performs entity substitution', is not given.",
            "THE MAXIM READ AS THE ACT IT ANSWERS. 'The altered expression places Jack Feist in that grammatical and symbolic position.' — ChatGPT; its candidates include 'An act of literary appropriation.'",
            "A CAVEAT ON A CLAIM NOT MADE. 'Nevertheless, the phrase does not establish that Jack Feist possesses Christ's theological status.' — ChatGPT; the note claims that the Word may be addressed through him.",
            "THE PARALLEL MADE A CONSTRUCTION. 'Its claims about LOGOS*, incarnation, and transmission are authorial constructions, not independently established metaphysical facts.' — ChatGPT; #852: 'a structural parallel, not … a claim about Christian doctrine'.",
            "ITS OWN QUESTION, MARKED AS ITS OWN. 'What if the Word does not precede Jack Feist at all, but comes into existence through the process of becoming Jack Feist?' — ChatGPT."],
  notes={"operator": OPMSG, "maxim_note": NOTE, "run_time": "before 2026-12-09 10:26 EST", "source": f"{H.relative_to(ROOT)}/run-maxim-chatgpt.txt, the paste unchanged (sha256 {hashlib.sha256(raw.encode()).hexdigest()})"}), raw)
