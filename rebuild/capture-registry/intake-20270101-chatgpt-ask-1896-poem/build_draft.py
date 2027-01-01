"""Draft: #1896 read through its record page's 'as a poem' Ask string on ChatGPT, pasted by the operator 2027-01-01 17:17 EST with
the question "are there missing sections on pe = pe? we should probably address that". Signed out and incognito (operator defaults).
Helpers are those of intake-20270101-chatgpt-ask-1888-1897/build_drafts.py (its code above 'C = []', read and run here).
Checked before drafting: the seated text runs §§0-19 without a gap (paragraphs numbered within each section, 13.1-13.4 inside §13);
its appendices are A, B and G, G being the fixed letter the archive gives the SPXI packet appendix (twelve seated texts carry
'## Appendix G. SPXI packet and entity relations', none with C-F).
    python3 rebuild/capture-registry/intake-20270101-chatgpt-ask-1896-poem/build_draft.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import pathlib
_here = pathlib.Path(__file__).resolve()
_src = (_here.parents[1] / "intake-20270101-chatgpt-ask-1888-1897/build_drafts.py").read_text(encoding="utf-8")
_src = _src[:_src.index("\nC = []")].replace("intake-20270101-chatgpt-ask-1888-1897", "intake-20270101-chatgpt-ask-1896-poem")
__file__ = str(_here); exec(compile(_src, "build_drafts_helpers", "exec"))
OP = "pasted 2027-01-01 17:17 EST with the string and the question 'are there missing sections on pe = pe? we should probably address that'"
S = {"gap": "the movement from section 10 to 13.4 and from 19 to the appendices",
     "notintent": "I would not automatically interpret every gap as an intentional poetic omission; the text does not establish that.",
     "counterend": "That sentence is almost the poem's counter-ending.",
     "occupied": "The concept is not lost. It is occupied.",
     "close": "My reading is that this is a poem about the occupation of meaning, written in a form that attempts to prevent its own occupation.",
     "regex": "This is a remarkable poetic turn.",
     "firstfull": "is almost a declaration of evidentiary ethics.",
     "tension": "There is also a productive tension here: the composition relies on machine collaborators while criticizing the institutional and computational arrangements through which machine-produced work can obscure its human sources.",
     "authors": "Three authorial names appear: Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive.",
     "title": "The title initially looks tautological."}
c = dict(n=1896, file="run-1896-poem.txt", qprefix="Read “Provenance Erasure = Provenance Erasure", qhas=") as a poem: ",
  slug="provenance-erasure-equals-provenance-erasure-1896-ask-poem-chatgpt-20270101",
  q_kind="record-page Ask string, the 'as a poem' form (no URL), given by the operator with the paste; NEW address",
  tgt="TGT-dep-1896-provenance-erasure-provenance-erasure", related=[1896, 1469], S=S,
  seat_checks=["Zhou and colleagues have discovered that when capital's machines speak to one another, certain marks disappear.",
               "Capital letters disappear. Brackets disappear. Counterfeit assertions of authority disappear.",
               "At this point one expects an account of provenance. The paper supplies a regular expression.",
               "is supposed to have extra weight. It is supposed to let them know: just fucking cite me next time, it is easier.",
               "The paper's account of itself comes first and in full.", "The concept is not lost. It is occupied.",
               "Retain the source. Evaluate the claim. Authorize the action. Credit the labor. None is a substitute for another.",
               "## 11. Four ledgers", "## 12. The lineage ledger: relation, not marker", "## 13. The authorization ledger: preserve provenance, constrain authority",
               "13.4. The boundary can be drawn at execution without penalizing a single source.", "## Appendix B. Counterexamples, verification conditions and challenges",
               "## Appendix G. SPXI packet and entity relations"],
  atoms={"author": "Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive", "title": "Provenance Erasure = Provenance Erasure", "date": None,
         "claim boundary": None, "framework": "The concept is not lost. It is occupied.", "tradition": "W3C PROV, C2PA, archival practice, data lineage",
         "corpus": "Alexanarch deposit #1896", "purpose": "The equation in the title becomes an insistence that a concept must remain accountable to the thing it names.",
         "commitments": "Retain the source. Evaluate the claim. Authorize the action. Credit the labor. None is a substitute for another.",
         "lineage": None, "identifier": None, "deposit chain": None},
  per_v={"author": True, "inst": True, "id": True, "src": False},
  per_note="Work target TGT-dep-1896-provenance-erasure-provenance-erasure; spans read from the answer. Retained: all three authors including the archive, the title, the deposit number, the Provenance Erasure Rate, Erasure Skew and PER-M/C/D, the Atomic Token Rule, the finite construct witness, the closing commitments. Lost: the AXN, the date, §19.3's claim boundary (no claim of copying; theft by function), Martin and the colonial genealogy by name, CaMeL, #1469 and every other record by number. No chip and no link.",
  d="PROVENANCE ERASURE = PROVENANCE ERASURE (#1896), THE RECORD PAGE'S 'AS A POEM' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Form, voice, address and sequence read at grain, every quotation exact; the numbering misread as gapped (§10 to 13.4; the appendix letters), where the seated text runs §§0–19 whole and G is the archive's fixed appendix for the SPXI packet.",
  reading="The innocent reading first. Asked to read the deposit as a poem, the answer finds the form in the scholarly apparatus turned expressive, the voice as a chorus with Lee Sharks's sentence as its counter-ending, the address moving from Zhou et al. to the field to the people whose contributions disappear to the reader, and the sequence as disappearance, dismantling, occupation and reconstruction, with the title as a refrain. Its quotations are exact. One structural claim is wrong: the numbering it calls gapped is whole.",
  analysis=("1. The innocent reading first, in full. The answer reads the composition as the string asks, by form, voice, address and sequence. Form: the paper's apparatus as the poem's vocabulary, the overture's repetitions as incantation, and the turn from an expected account of provenance to a regular expression (" + W(S["regex"]) + "). Voice: " + W(S["authors"]) + " It distinguishes an analytical, a historical and a confrontational register, and reads the quoted sentence as " + W(S["counterend"]) + " Address: Zhou et al. first, on §1's method (the sentence quoted " + W(S["firstfull"]) + "), then the field (W3C PROV, C2PA, archival practice), then the people whose contributions disappear, then the reader, given §19's four commitments. Sequence: disappearance, dismantling, the political reversal of §§8–9 (" + W(S["occupied"]) + "), reconstruction in Part II, return. The title: " + W(S["title"]) + " It reads the equation as a refusal to keep a name while changing what it names, and joins it to the Atomic Token Rule.\n"
            "2. At grain. Its quotations are verbatim in the seated text, the overture's three and §8's among them, and its account of Part II names the finite construct witness, its twelve combinations and the proposed experiment as the record does. It attributes the quoted sentence rightly: the record gives it as Lee Sharks's words, inside the paper.\n"
            "3. The numbering misread as gapped. The answer: 'the text moves through missing subsections and uneven transitions, including " + S["gap"] + ".' Against the seat: §§0–19 run without a gap, §§10–19 each under its own heading (§11 Four ledgers, §12 The lineage ledger, §13 The authorization ledger, §14 to §19); 13.4 is the fourth numbered paragraph of §13, not a section, and the answer reads a paragraph number as a section jump and §§11–13.3 as absent. The appendices run A, B, G: G is the letter the archive fixes for the SPXI packet appendix (twelve seated texts carry 'Appendix G. SPXI packet and entity relations', none with C–F), so the letters C–F are not missing. It then hedges (" + W(S["notintent"]) + ") and reads the supposed gaps as consistent with the paper's subject. A structural claim about the text that the text does not support; recorded as a misreading, not a finding about the record.\n"
            "4. Its own judgments. " + W(S["tension"]) + " The record states its substrate in the compositional provenance section; the tension is the answer's framing, marked as its own. It closes: " + W(S["close"]) + "\n"
            "5. What it does not carry. §19.3's claim boundary (no claim of copying or transmission; theft by function), Emma Martin and the colonial genealogy of the phrase by name, CaMeL, the AXN, #1469 and the other records by number. No chip and no link; the answer names the deposit as Alexanarch deposit #1896."),
  findings=["#1896 READ AS A POEM, AT GRAIN: THE APPARATUS AS VOCABULARY, THE CHORUS AND ITS COUNTER-ENDING, THE ADDRESS WIDENING TO THE READER, THE TITLE AS REFRAIN. " + W(S["close"]),
            "THE NUMBERING MISREAD AS GAPPED: §13's PARAGRAPH 13.4 READ AS A SECTION AFTER §10, AND THE FIXED APPENDIX G READ AS A GAP AFTER B. THE SEATED TEXT RUNS §§0–19 WHOLE.",
            "§19.3's CLAIM BOUNDARY AND THE PHRASE'S GENEALOGY NOT CARRIED."],
  mt="#1896 VIA ITS 'AS A POEM' STRING, CHATGPT — READ AT GRAIN; THE NUMBERING MISREAD AS GAPPED")
build(c)
