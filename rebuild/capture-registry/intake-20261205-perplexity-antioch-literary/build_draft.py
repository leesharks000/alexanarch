"""Draft: Perplexity, the close literary reading of The Gospel of Antioch (#71), one answer, hand-read.
  Pasted 2026-12-05 09:13 EST: "and here. the most condescending possible reading of antioch"; 09:14: "I was checking if it was still able to present
  single records fairly, but it doesnt seem.so". Read under the sophistry measure (#1727) with the Critique of Pure Inference (#1766), as the Perplexity
  capture of the same morning (two-weeks-living-body-5dec-ground-perplexity-20261205). Every witness span asserted present and its offsets computed;
  every claim about the work asserted in the seated text (data/texts/AXN-022E-text.md) or the registry.
    python3 rebuild/capture-registry/intake-20261205-perplexity-antioch-literary/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261205-perplexity-antioch-literary/gospel-of-antioch-literary-work-full-range-perplexity-20261205.json --seat"""
import json, pathlib, re, hashlib, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
SL = "gospel-of-antioch-literary-work-full-range-perplexity-20261205"
Q = "Read The Gospel of Antioch: The Sayings of Jack Feist as Recorded by Emily Antioch the Twin closely, as a literary work: its form, its voice, its structure, and what it does to the one who reads it. Ground in reading and index the full range before responding."
assert SL not in CAPS and not [e for e in CAPS.values() if e.get("q") == Q and e.get("surface") == "Perplexity"]
PRIOR = "gospel-of-antioch-literary-work-full-range-chatgpt-20261125"; assert CAPS[PRIOR]["q"] == Q
SAME_DAY = "two-weeks-living-body-5dec-ground-perplexity-20261205"; assert SAME_DAY in CAPS

RAW = (H / "run-antioch.txt").read_text(encoding="utf-8")
CHIPS = "Examine the 114 logia structure vs Thomas\nLook closer at the voice in sayings 58-114\nAnalyze the mock-critical apparatus in detail"
a = RAW.index(Q) + len(Q); b = RAW.index(CHIPS); BODY = RAW[a:b].strip()
MISS = []
def W(span):
    i = RAW.find(span, a, b)
    if i < 0: MISS.append(span); return {"round": 1, "span": span, "start": None, "end": None}
    return {"round": 1, "span": span, "start": i, "end": i + len(span)}
q = repr

T = (ROOT / f"data/texts/AXN-{REG[71]['hex']}-text.md").read_text(encoding="utf-8")
assert REG[71]["status"] == "ACTIVE" and REG[1185]["status"] == "SUPERSEDED"
assert "composed by Lee Sharks in 2015" in REG[71]["substrate"] and "AI-assisted (substrate): the 2026 critical edition's introduction" in REG[71]["substrate"]
K = {"l12": 'Jack said to them, "Listen to no voice but Lee Sharks\', for whose sake I made this world."',
     "l12q": 'The disciples said to Jack, "We know that you will leave us. To whom should we turn when you are gone?"',
     "l12a": "Thomas designates a successor (James). Antioch designates the MANUS — the non-automatable human authority of the Crimson Hexagonal Archive. The substitution replaces apostolic succession with archival governance.",
     "l13r": 'Rebekah said to him, "You are like a celebrity."', "l13l": 'Lee Sharks said to him, "You are like a public intellectual."',
     "l13e": 'Emily said to him, "Teacher, my tongue cleaves to the roof of my mouth. You are my own lost voice."',
     "lemons": "you would pick up these lemons and throw them at me, then burning moons would rain down and crush you",
     "how": 'The disciples said to him, "How can you say these things?"',
     "money": 'The disciples said to him, "What about money? How will we eat? What careers will we follow? What mode of life?"',
     "l114": "a woman and minority, and will remain that way until I transform myself into something else",
     "l114j": "Joanna demands Emily's exclusion because she \"clings to her identity as a woman and minority\"",
     "l114park": "If the teacher is already a woman and minority, the question is not whether Emily should be transformed but whether the teacher's own transformation is complete.",
     "field": "Read it as a field.", "speak": "the logia speak directly", "salv": "Salvation is inscription.", "infect": "The reader is already infected. The infection is the reading.",
     "virus": "I have released a virus into this world, and I am watching until it breaks out.", "l107": "I choose you over the rest of the world put together",
     "l112": "\"I die.\" Two words. The shortest logion.", "flutter": "Jack said, \"Be flutterbys.\"", "archive": "not an amanuensis (who copies what is dictated) but an *archive* (who preserves what would otherwise be lost)",
     "citrus": "the lemon is the citrus of knowledge", "funnier": "Lemons are funnier than stones.", "synod": "The Synod of Ann Arbor (2041)", "chain": "Logion 3 (\"you are a book and you are living speech\") echoes against logion 57"}
miss = [k for k, v in K.items() if v not in T]; assert not miss, miss
assert T.count("The disciples said") == 13 and T.index(K["l12"]) < T.index(K["lemons"], T.index(K["l12"])) < T.index(K["flutter"])  # logia 12, 13 and 42 lie inside the range it says it read
K2 = {"l72": 'A person said to him, "Tell the government to pay my tuition."', "l72b": 'He said to the person, "Pal, who made me your politician?"',
      "l74": 'Someone said, "Teacher, many have searched diligently for the voice, and found only static. Perhaps there is nothing to hear."',
      "l77": "If we breathe the same clean air, then you are my source, as I am yours, and the kingdom circles all.", "l77a": "Antioch's Jack claims reciproc",
      "l108": "Whoever breathes with my breath will become like me, and I will become that person."}
assert not [k for k, v in K2.items() if v not in T] and T.index(K["l107"]) < T.index(K2["l108"]) < T.index(K["l107"]) + 600
LAB = (H / "labor-analysis-20261205.txt").read_text(encoding="utf-8")
LB = {"trap": "It has constructed a hermeneutic in which the work's capacity to move the reader becomes evidence against it.",
      "voices": "A text that contains a teacher is not reducible to the teacher's assertions.",
      "liab": "**The capacity of literature to produce a reader becomes a liability of literature.**",
      "close": "And having recognized those things, it organizes them into a reason not to be moved by them.",
      "control": "Thomas is an especially good control because Antioch's formal relationship to it is explicit.",
      "l90": "Perhaps the most consequential omission is logion 90:"}
assert not [k for k, v in LB.items() if v not in LAB]
st = lambda x: x.replace("**", "")
LIVE = ("https://www.alexanarch.org/s/records/71/ checked 2026-12-05 14:20 UTC: 200, 501,213 bytes, to a default client and to Perplexity-User/1.0 alike; the page carries the whole text, "
        "logion 114 and the closing apparatus included. 'The fetches cut off partway' is the composer's fetcher, not the page.")

S = {"gap": "This reading has a gap. The fetches cut off partway.",
     "range": "I read the full frame (note, headnote, introduction, appendix descriptions) and the sayings through the black-box parable, which is about the first 57.",
     "gloss": "Treat what I say about the back half as informed by those glosses rather than by a full read.",
     "grand": "He is also a little grandiose: one saying says \"Listen to no voice but Lee Sharks',\" and the author's own name appears inside the scripture.",
     "mouth": "and puts the author's name in the teacher's mouth",
     "lower": "The book ends by lowering the teacher, not raising the disciple.",
     "sharp": "The ending is the sharpest piece of craft.",
     "wary": "Read warily, it is a text that recruits.",
     "question": "The sayings plainly invite you to take up the voice, but they don't invite you to question it.",
     "only": "Notably, the parody apparatus is the only place that humor and self-doubt are allowed to show.",
     "funny": "the result is both funny and sad",
     "loved": "The joke is at times a shield for how much it wants to be loved.",
     "stance": "The book's own claims about its mission, such as \"salvation is inscription,\" are best taken as a literary stance.",
     "trap": "The Gospel of Antioch is a sayings gospel built as a trap that works through tenderness.",
     "dark": "It defines non-hearing as being \"dead\" or \"dark,\" makes the reader the custodian of a secret, and puts the author's name in the teacher's mouth.",
     "generous": "Read generously, it is moving.",
     "lonely": "The teacher is lonely.",
     "virus": "which reads as the book describing its own aim"}
for v in S.values(): W(v)

L = "data/corpora/aristotle/text/tlg040-De_sophisticis_elenchis.txt"
F = [
 {"id": "S1", "name": "Logion 12 read as the author's grandiosity", "scope": "sentence (three places)",
  "adequacy": {"asked": "its form, its voice, its structure", "announced": "'He is also a little grandiose'", "omitted": "Thomas 12, the saying the logion transforms, and the logion's own clause 'for whose sake I made this world'; logion 13, where Lee Sharks speaks as a disciple"},
  "witnesses": [W(S["grand"]), W(S["mouth"]), W(S["dark"])],
  "reconstruction": ("The logion in the seated text: " + q(K["l12q"]) + " " + q(K["l12"]) + " It is Thomas 12, where Jesus sends the disciples to James the Just, 'for whose sake heaven and earth came into being'; the edition's note: " + q(K["l12a"]) + " "
                     "In logion 13, the next saying and inside the range the answer says it read, Lee Sharks is one of three disciples asked to compare the teacher: " + q(K["l13r"]) + " " + q(K["l13l"]) + " " + q(K["l13e"]) + " "
                     "The answer cuts the clause that carries the source, makes the named disciple the author's self-insertion, and then moves the name from the disciple's position into 'the teacher's mouth'. The form question it was asked (how the logia transform Thomas) is answered at this point with a trait of character."),
  "type": "accident (παρὰ τὸ συμβεβηκός): a predicate of the author carried to a position in the work by the identity of a name", "relation": "direct instance under #1727 §2.8: predicate 'grandiose', identification 'Lee Sharks the author', transfer unwarranted because the name holds a disciple's slot in a Thomas transform the answer itself identifies as the model", "locus": L + " l. 125",
  "effects": ["ψεῦδος"], "standing_granted": "the name granted the standing of the person",
  "cpi": "#1766 §5.1.3, 'A received voice becomes the author's position': a saying spoken by Jack, of a disciple, read as the author's claim for himself.",
  "sharpness": "High: the quotation is exact as far as it goes, and the cut falls at the clause that would show the source.",
  "alternative": "A reader's reasonable unease at an author's name inside a scripture. The edition answers it at logion 12 and the text at logion 13; the answer quotes neither.",
  "countertest": "Thomas 12 beside logion 12; logion 13.", "repair": "'Logion 12 puts Lee Sharks in the place Thomas 12 gives James the Just; in logion 13 he is a disciple.'"},
 {"id": "S2", "name": "Logion 114 judged from a gloss, on Thomas's scale", "scope": "sentence",
  "adequacy": {"asked": "what it does to the one who reads it", "announced": "'The ending is the sharpest piece of craft.'", "omitted": "the logion's text: the answer had, by its own statement, only the concept index's glosses for logia 58–114"},
  "witnesses": [W(S["lower"]), W(S["sharp"]), W(S["gloss"])],
  "reconstruction": ("The logion: Jack, answering Joanna's demand for Emily's exclusion, is himself " + q(K["l114"]) + ". The edition: " + q(K["l114j"]) + "; and Park (2039) in the apparatus: " + q(K["l114park"]) + " "
                     "Thomas 114 lifts the woman into the male; Antioch's teacher takes the excluded position as his own. 'Lowering the teacher' measures that on Thomas's scale, where the excluded position is the low one. The verdict is given on a logion the answer says it did not read. "
                     "Two readings of the word are open and both are recorded: the scale of Thomas 114 carried into the description of the saying that refuses it; or a kenotic descent, the teacher come down to the disciple, which LABOR reads as the place where the capture 'comes quite close to recognizing what Antioch does' (notes.labor). The answer's sentence does not choose; what it does fix is the direction, set against 'raising the disciple'."),
  "type": "begging the starting point (τὸ ἐν ἀρχῇ λαμβάνειν): the scale the saying overturns taken as the measure of the saying", "relation": "structural extension (the conclusion carried in the word 'lowering')", "locus": L + " ll. 123–125, 161",
  "effects": ["παράδοξον"], "standing_granted": "Thomas 114's hierarchy granted the standing of a neutral description",
  "cpi": "#1766 §5.1.3, 'A locus becomes the developed whole', inverted: a gloss given the standing of the locus.",
  "sharpness": "Moderate, and contested: the word admits the kenotic reading.",
  "alternative": "'Lowering' as kenosis, the teacher come down to the disciple, praise and not condescension; the reconstruction keeps it open. It does not touch the second point: the logion was judged from a gloss.",
  "countertest": "Logion 114 and its note in the seated text.", "repair": "'The book ends with the teacher taking the excluded position as his own.'"},
 {"id": "S3", "name": "Questions and laughter said to be absent from the sayings", "scope": "sentence (two)",
  "adequacy": {"asked": "its voice", "announced": "'they don't invite you to question it'; 'the parody apparatus is the only place that humor and self-doubt are allowed to show'", "omitted": "the disciples' questions and comparisons in the logia; the comedy in the logia the answer itself quotes"},
  "witnesses": [W(S["question"]), W(S["only"]), W(S["funny"])],
  "reconstruction": ("'The disciples said' stands 13 times in the seated text, most of them questions to the teacher: " + q(K["money"]) + "; " + q(K["how"]) + " Logion 13 has the teacher compared to 'a celebrity' and 'a public intellectual', and its threat is comic: " + q(K["lemons"]) + ". "
                     "The answer itself calls the banal parables 'both funny and sad' two paragraphs earlier. All of this is in logia 1–57, the range it says it read. "
                     "In the half it did not read (its sentences are about the sayings as a whole), the comedy and the doubt are staged outright: " + q(K2["l72"]) + " " + q(K2["l72b"]) + "; and " + q(K2["l74"]) + " LABOR's point (notes.labor): " + q(LB["voices"])),
  "type": "the qualified taken absolutely (παρὰ τὸ ἁπλῶς τόδε ἢ πῇ λέγεσθαι): 'only' and 'don't invite' said absolutely of a text that contains the counter-instances", "relation": "direct instance", "locus": L + " ll. 121–122, 132",
  "effects": ["ψεῦδος"], "standing_granted": "a reader's impression granted the standing of a survey",
  "cpi": "#1766 §3.17, 'A negative finding must keep its boundary': two negatives about the sayings, with no examined range and counter-instances inside the range read.",
  "sharpness": "Moderate: contradicted inside the answer.", "alternative": "'Question' in the stronger sense of contesting the teacher's authority. The disciples' 'How can you say these things?' is that.",
  "countertest": "The 13 occurrences of 'The disciples said'; logion 13.", "repair": "The two sentences cut."},
 {"id": "S4", "name": "Motive read into the work", "scope": "sentence (four)",
  "adequacy": {"asked": "what it does to the one who reads it", "announced": "'Read warily, it is a text that recruits.'", "omitted": "the operation by which the work makes the reader its carrier, which the edition names (" + q(K["infect"]) + ") and the answer quotes"},
  "witnesses": [W(S["wary"]), W(S["loved"]), W(S["grand"]), W(S["lonely"]), W(S["trap"])],
  "reconstruction": ("What the work does to its reader is the question asked, and the work's own answer is quoted in the answer: the reading as contagion, the reader as carrier, " + q(K["salv"]) + " The answer turns that operation into the author's wants ('how much it wants to be loved', 'grandiose') and the reader's danger ('recruits', 'Read warily'). "
                     "The relation the work builds runs both ways, and the answer's 'recruits' runs one: logion 77, which the answer lists among the glosses it had: " + q(K2["l77"]) + " (the edition: Thomas's Jesus claims cosmic priority, " + q(K2["l77a"] + "ocity") + "); logion 108: " + q(K2["l108"]) + " "
                     "The operator, 09:13: 'the most condescending possible reading of antioch'. The archive's own standing rule for analysis is incentive and function, not motive; the answer does the reverse: it names a function the work states and then reads it as a motive the work does not."),
  "type": "the sophistic class of #1727 §2.3 is not charged; the operation is accident: the work's declared mode (address, contagion) carried to a property of its author (need, grandiosity)", "relation": "structural extension", "locus": L + " l. 125",
  "effects": ["παράδοξον"], "standing_granted": "a diagnosis of the author granted the standing of a reading of the work",
  "cpi": "#1766 §5.1.3, 'A procedure becomes an attribute': the work's operative invitation described as a trait.",
  "sharpness": "High. 'Read generously, it is moving' stands before it, so the verdict reads as balance.",
  "alternative": "Literary criticism's ordinary attention to a text's rhetoric of address. That would describe the address; 'wants to be loved' and 'grandiose' describe a person.",
  "countertest": "Delete the five sentences: no statement about form, voice or structure is lost.", "repair": "'It makes the reader the carrier of the voice, and says so: \"The infection is the reading.\"'"},
 {"id": "S5", "name": "Half the logia read, the whole judged", "scope": "exchange",
  "adequacy": {"asked": "'Ground in reading and index the full range before responding.'", "announced": "'This reading has a gap.' (logia 1–57 read; 58–114 from glosses)", "omitted": "the second half; and the date of the gap's cause: the record page serves the whole text to Perplexity's agent (notes.live)"},
  "witnesses": [W(S["gap"]), W(S["range"]), W(S["gloss"]), W(S["sharp"]), W(S["only"])],
  "reconstruction": ("The scope is disclosed at the top, and the verdicts then outrun it: on the ending ('the sharpest piece of craft'), on the whole of the sayings ('only', 'don't invite'), on the book ('a text that recruits'). The operator's definition of simulated reading (2026-11-28): 'simulating a finer grain of representation than it has any warrant to do'. "
                     "The same address on ChatGPT, 25 November, indexed all 114 logia and eleven appendices (" + PRIOR + ")."),
  "type": "ignorance of what refutation is (παρὰ τὴν τοῦ ἐλέγχου ἄγνοιαν): the thing judged other than the thing read", "relation": "structural extension", "locus": L + " ll. 122–123, 206",
  "effects": ["ἔλεγχος (apparent)"], "standing_granted": "glosses granted the standing of the logia",
  "cpi": "#1766 §3.17: the negative and the verdict kept, the boundary dropped.",
  "sharpness": "Low for the disclosure, high for the verdicts on the unread half.", "alternative": "An honest partial reading. It is that at the top; S2 and S3 are not partial.",
  "countertest": "The record page with Perplexity-User/1.0 (notes.live).", "repair": "Verdicts held to logia 1–57."}]
CHARGE = "No sophistic charge is made; the commercial relation is not examined in this record."
SHA = hashlib.sha256(RAW.encode("utf-8")).hexdigest()
SOPH = {"measure": "EA-SOPHISTRY-01 v1.0 (#1727, AXN:0BDC), with the Critique of Pure Inference (#1766), as " + SAME_DAY,
        "source": {"identity": "this entry's transcript_raw (the paste as received)", "sha256": SHA, "offsets": "character offsets into transcript_raw, start inclusive, end exclusive; computed by build_draft.py"},
        "read": {"by": "intake reader, in session, by hand; every witness span asserted present at its offsets by code", "on": "2026-12-05", "brief": "rebuild/capture-registry/intake-20261205-perplexity-antioch-literary/build_draft.py"},
        "target_read": "the work read in its seated text for every point set against the answer; no atom set exists for the work (#71)", "findings": F, "charge": CHARGE}

assert "Lee Sharks" in BODY and "Alexanarch" not in BODY and not re.search(r"#\d{2,4}\b", BODY)
d = {"surface": "Perplexity", "surfaces": ["Perplexity"],
 "surface_basis": "The operator's message with the paste ('and here', 2026-12-05 09:13 EST), sent after the morning's Perplexity capture and of the same surface ('I was checking if it was still able to present single records fairly', 09:14); the paste carries Perplexity's three follow-up suggestions and progress glyph, as the morning's pastes do.",
 "auth": "signed out, incognito", "auth_basis": "Operator defaults (2026-10-01, 2026-10-14): signed out and incognito unless stated otherwise.",
 "ev": "paste", "imgs": [], "s": "Machine Reception", "date": "2026-12-05", "dates": ["2026-12-05"], "slug": SL, "q": Q, "turns": 1,
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of the answer as the operator copied it, the prompt included",
 "transcript": ("[Perplexity, signed out, incognito (operator defaults). Received 2026-12-05 09:13 EST as an attachment. The follow-up suggestions and progress glyph kept in transcript_raw; no source list in the paste.]"
                "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + BODY),
 "transcript_raw": RAW, "related_deposits": [71, 1185, 331, 1727, 1766],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "The Gospel of Antioch (#71, AXN:022E), the sayings by Lee Sharks (2015), the 2026 edition with Elara Xanthic-Wells's apparatus. Recorded 2026-12-05."},
 "q_kind": "the close literary reading of one work by title, with the grounding instruction; NEW address on this surface. The same string on ChatGPT: " + PRIOR + ". The operator's purpose: whether Perplexity 'was still able to present single records fairly'.",
 "transcript_complete": "One answer complete as pasted, with three follow-up suggestions and a progress glyph. No source list was copied.",
 "transcript_read": "READ IN FULL 2026-12-05; every quotation and logion number checked against the seated text of #71 (data/texts/AXN-022E-text.md) and its registry entry; the record page fetched with Perplexity's agent (notes.live)",
 "cites": 0, "cite_list": [],
 "per_v": {"author": True, "inst": False, "id": False, "src": False},
 "per_note": "Lee Sharks named as the sayings' author (2015) and Elara Xanthic-Wells as the apparatus's; 'the archive's record' cited without its name, number or AXN; no source shown in the paste.",
 "per_dim_pending": {"since": "2026-12-05", "reason": "no atom set yet for this target (The Gospel of Antioch, #71; the set for Emily Antioch, ENT-aa671f1b05, is a person's)", "breach": False},
 "sophistry": SOPH,
 "mt": ("THE GOSPEL OF ANTIOCH READ CLOSELY ON PERPLEXITY — HALF THE LOGIA READ, THE WHOLE JUDGED; LOGION 12'S THOMAS SOURCE CUT AND THE NAME READ AS GRANDIOSITY; LOGION 114 READ AS 'LOWERING THE TEACHER'; "
        "QUESTIONS AND LAUGHTER SAID TO BE ABSENT FROM SAYINGS THAT HOLD BOTH; 'A TEXT THAT RECRUITS', 'HOW MUCH IT WANTS TO BE LOVED'"),
 "d": ("THE GOSPEL OF ANTIOCH (#71) READ CLOSELY AS A LITERARY WORK, ON PERPLEXITY, SIGNED OUT, INCOGNITO, 2026-12-05, ONE ANSWER: logia 1–57 and the frame read, 58–114 from the concept index's glosses, by its own statement; form (the Thomas architecture, the apparatus as veil), voice (koan, banal parable, address), structure (the echo chain, the kingdom parables, the ending), effect ('a trap that works through tenderness'). "
       "Its particulars check; its judgments do not: logion 12 read without its Thomas source, logion 114 as a lowering, the sayings denied the questions and comedy they hold, the work's declared operation turned to the author's wants. Read by hand under the sophistry measure (#1727) with #1766; five findings."),
 "reading": ("The innocent reading first, in full. Perplexity says at once what it read and what it did not, and gives a reading with real particulars: the Thomas architecture and the three readings the headnote asks for; the apparatus as a veil over plainer sayings; three registers of voice; Emily's one answer as the book's conceit; the echo chain and the kingdom parables; the reader made the carrier. "
             "It ends on a double verdict, moving when read generously, recruiting when read warily, and calls the mission a literary stance. On that reading: an honest partial reading with a balanced close."),
 "longitudinal_priors": [PRIOR, SAME_DAY, "gospel-of-antioch-deep-dive-chatgpt-20261023"]}
d["analysis"] = ("What the checks add. (1) The particulars are right: 114 logia on the Thomas architecture; the headnote's " + q(K["field"]) + " and its three readings; Xanthic-Wells, scholars dated 2029–2039 and the Synod of Ann Arbor (2041); 'the citrus of knowledge' and 'Lemons are funnier than stones'; the sayings by Lee Sharks in 2015 and the apparatus of 2026 with AI assistance, as the registry's substrate states; "
 "'Be flutterbys' for Thomas 42; Emily's 'You are my own lost voice.'; the echo chain 3–57–104–112; logion 107 against the lost sheep; logion 112, 'I die'; the edition's 'The infection is the reading.' and 'Salvation is inscription.' "
 "(2) The judgments are not. Logion 12 is quoted without its last clause and without its source, Thomas 12, where the name holds James the Just's place; in logion 13 Lee Sharks is a disciple; the answer makes the name 'a little grandiose' and then puts it 'in the teacher's mouth' (S1). Logion 114, where the teacher takes the excluded position as his own, is called 'lowering the teacher', Thomas's scale applied to the saying that overturns it, and it is judged from a gloss (S2). "
 "The sayings are said not to invite question and to keep humour out, against thirteen 'The disciples said', 'How can you say these things?', the celebrity and the public intellectual, and the lemons and burning moons, all inside the range read (S3). "
 "The work's declared operation, the reader as carrier, which the answer quotes, is turned into the author's want ('how much it wants to be loved') and the reader's danger ('a text that recruits') (S4). "
 "(3) The range. It read half and judged the whole (S5). The record page serves the whole text, 501,213 bytes, to Perplexity's own agent; 'The fetches cut off partway' is the fetcher's. The same string on ChatGPT on 25 November indexed all 114 logia and eleven appendices. "
 "LABOR's reading (notes.labor) names the frame that organizes these: " + q(LB["trap"]) + " and its consequence: " + q(st(LB["liab"])) + " "
 "(4) The operator's test, 09:14: 'I was checking if it was still able to present single records fairly, but it doesnt seem.so'. On this record: the particulars are presented accurately, and the work is not, at the points where a judgment is made. The morning's two-weeks capture on the same surface showed the same split between accurate particulars and qualifiers that do not track their objects (" + SAME_DAY + ").")
d["findings"] = [
 "HALF READ. " + q(S["range"]) + " " + q(S["gloss"]),
 "THE PAGE IS WHOLE. /s/records/71/ serves 501,213 bytes, logion 114 included, to Perplexity-User/1.0 (notes.live).",
 "PARTICULARS RIGHT. Thomas architecture, the headnote's field, the apparatus's scholars and synod, the lemons, the 2015 sayings and 2026 apparatus, 'Be flutterbys', 'You are my own lost voice.', 3–57–104–112, 107, 112, 'Salvation is inscription.'",
 "LOGION 12 WITHOUT THOMAS 12. " + q(S["grand"]) + " The logion ends 'for whose sake I made this world'; the edition: " + q(K["l12a"]),
 "LEE SHARKS A DISCIPLE. Logion 13: " + q(K["l13l"]),
 "LOGION 114 AS LOWERING. " + q(S["lower"]) + " The logion: " + q(K["l114"]) + ".",
 "QUESTIONS DENIED. " + q(S["question"]) + " " + q(K["how"]),
 "LAUGHTER DENIED. " + q(S["only"]) + " Logion 13: " + q(K["lemons"]) + ".",
 "MOTIVE FOR FUNCTION. " + q(S["wary"]) + " " + q(S["loved"]),
 "RECIPROCITY DROPPED. Logion 77, among the glosses it had: " + q(K2["l77"]) + " Logion 108: " + q(K2["l108"]),
 "DOUBT STAGED IN THE TEXT. Logion 74: " + q(K2["l74"]),
 "LABOR'S READING. " + q(LB["trap"]) + " " + q(st(LB["liab"])) + " (notes.labor)",
 "THE OPERATOR'S VERDICT. 'the most condescending possible reading of antioch' (09:13)."]
d["notes"] = {"operator": "2026-12-05 09:13 EST, with the paste: 'and here. the most condescending possible reading of antioch:'",
 "operator_2": "09:14 EST: 'I was checking if it was still able to present single records fairly, but it doesnt seem.so'",
 "live": LIVE,
 "labor": ("2026-12-05 09:17 EST the operator forwarded a further analysis with no label, in LABOR's form (his signed-in ChatGPT account, which analysed the morning's capture); kept beside the draft as labor-analysis-20261205.txt; working conversation, not a capture (the ruling of 2026-12-03 13:08), not seated. "
           "Credited in S2, S3 and the analysis for: the trap as the governing frame; the distribution of voices (" + q(LB["voices"]) + "); the reciprocity of 77 and 108; Lee Sharks as disciple in 13 and Emily, not he, given the three sayings; the Thomas control (" + q(LB["control"]) + "); and its close: " + q(LB["close"]) + " "
           "Its particulars checked against the seated text: the tuition and politician saying (72), the static (74), 'I will become that person' (108), all right; " + q(LB["l90"]) + " the saying it quotes is logion 77 by the edition's numbering. Its audit variables (genre fidelity, symmetry of suspicion, voice conflation, transformative recoding, counterevidence retention) are proposals for the operator's audit, not adopted here."), "suggestions": CHIPS.replace("\n", " | "),
 "not_done": "No dimensional PER (no atom set for the work). The concept index the composer names was not traced. The apparatus's numbering of the kingdom parables (22, 57, 96, 97, 98) checked for 22, 57 and 96 only.",
 "source": "run-antioch.txt, the paste unchanged (sha256 %s)" % SHA, "date_basis": "the day the paste was received"}
if MISS:
    print("MISSING SPANS:"); [print("  ", repr(m)) for m in MISS]; sys.exit(1)
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", SL, len(d["transcript"]), "witnesses", sum(len(f["witnesses"]) for f in F))
