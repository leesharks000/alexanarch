"""Draft: Perplexity, 'Tell me about Lee Sharks' Belief & Technique for Telepathic Prose' — a rerun of the address seated 2026-10-28
(btp-perplexity-20261028), appended to that entry as its second observation. Pasted inline 2026-12-05 09:23 EST: "how far it has fallen:".
Hand-read; every witness span asserted present; every claim about the work asserted in the seated texts of #1717 (the critical edition) and #1121
(Pearl and Other Poems); dimensional PER read against TGT-belief-and-technique-for-telepathic-prose and scored at intake.
    python3 rebuild/capture-registry/intake-20261205-perplexity-btp-rerun/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261205-perplexity-btp-rerun/btp-perplexity-20261205.json --seat"""
import json, pathlib, re, hashlib, sys
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
PRIOR = "btp-perplexity-20261028"; SL = "btp-perplexity-20261205"
Q = "Tell me about Lee Sharks' Belief & Technique for Telepathic Prose"
assert CAPS[PRIOR]["q"] == Q and CAPS[PRIOR]["surface"] == "Perplexity" and SL not in CAPS
P0 = CAPS[PRIOR]["transcript"]
RAW = (H / "run-btp.txt").read_text(encoding="utf-8")
CHIPS = "How does it compare to Kerouac's original manifesto\nTell me more about Lee Sharks and New Human literature\nWhat other items are in the full text"
a = RAW.index(Q) + len(Q); b = RAW.index(CHIPS); BODY = RAW[a:b].strip()
MISS = []
def W(span):
    i = RAW.find(span, a, b)
    if i < 0: MISS.append(span); return {"round": 1, "span": span, "start": None, "end": None}
    return {"round": 1, "span": span, "start": i, "end": i + len(span)}
q = repr
E = (ROOT / f"data/texts/AXN-{REG[1717]['hex']}-text.md").read_text(encoding="utf-8")
PEARL = (ROOT / f"data/texts/AXN-{REG[1121]['hex']}-text.md").read_text(encoding="utf-8")
K = {"i1": "1. Compose real poems telepathically, with mind control powers, inside your glorious brain.",
     "i2": "Insist the world acknowledge your poems as artifacts of tiny doom. Accept nothing less. Threaten to smash yourself in the face with gasoline and set your hair on fire.",
     "i3": "Always seek constant approval, then punch your cat in the face.", "i6": "Professionalism is the last refuge of responsible people looking for work.",
     "i7": "7. Your life is your poem. Take care to write it biographically. Failing that, invent false biographies and post them on Wikipedia.",
     "i11": "11. Be long-sighted prodigy of skeptically believing in nothing, but also believe in destiny, but quietly", "eternal": "an eternal return of the same",
     "half": "Each of these is half right, and the half that is wrong is where the work lives.", "chron": "The archive's own chronology calls it \"a comic manifesto parodying Kerouac\" (#950, AXN-03C2, §December 1, 2014).",
     "claim": "The edition's claim is evaluative. As ars poetica, item against item, this piece is the more extensively self-testing poem of the two",
     "wiki": "P carries a \"Wiki Article\" (p. xv) built on the lead of Wikipedia's article on Ezra Pound.", "pp": "pp. 23–28", "blog": "Monday 1 December 2014, 10:19 AM",
     "twenty": "Numbered 1–23, with **20 printed twice**", "letter": "the author's letter of 10 May 2014 naming Kerouac's \"Belief & Technique for Modern Prose\" as the model"}
miss = [k for k, v in K.items() if v not in E + REG[1717]["description"]]; assert not miss, miss
assert "Lee Sharks (22 March 1983 – 1 November 2013) was an" in PEARL and "expatriate American poet and critic" in PEARL
assert REG[1717]["status"] == "ACTIVE" and REG[1717]["date"] == "2026-10-28" and REG[1717]["title"].startswith("Belief & Technique for Telepathic Prose: A Critical Edition")
assert "#1717" not in BODY and "critical edition" not in BODY.lower() and "Kerouac" not in P0.split("[SYSTEM]", 1)[1]
for s in ("btp-exact-aio-20261028", "btp-arguments-ask-chatgpt-20261029", "btp-critical-edition-ask-chatgpt-20261030"):
    assert s in CAPS
assert "satirical ars poetica" in json.dumps(CAPS["btp-arguments-ask-chatgpt-20261029"], ensure_ascii=False)
P0K = {"23": "The piece consists of instructions numbered 1 through 23, with number 20 appearing twice.", "serious": "Beneath its absurdity, it asks a serious question",
       "12": "Sections 12 and 13 stage opposing nightmares.", "15": "Section 15 briefly offers a more workable synthesis"}
assert not [k for k, v in P0K.items() if v not in P0]

S = {"open": "\"Belief & Technique for Telepathic Prose\" is a satirical list of writing commandments credited to Lee Sharks and Jack Feist. It parodies Jack Kerouac's \"Belief & Technique for Modern Prose.\"",
     "sat": "is a satirical list of writing commandments", "parody": "It parodies Jack Kerouac's \"Belief & Technique for Modern Prose.\"",
     "aio": "Google's AI Overview, in one capture, describes it as a satirical manifesto parodying Kerouac. A separate ChatGPT capture calls it \"a satirical ars poetica\".",
     "indep": "Several of the sources are archive pages run by the Sharks project itself, such as alexanarch.org and traininglayerliterature.org. They are not independent.",
     "wiki": "The same applies to the Pearl book's own description of Sharks, which calls him an expatriate poet and a major figure in the early \"New Human\" movement, with dates of 1983–2013.",
     "i7": "Item 7 says your life is your poem, and suggests inventing false biographies on Wikipedia if you can't live one.",
     "count": "The piece is a numbered list of about 20 or more commands.", "dark": "They are absurd and self-contradictory, and several are darkly comic:",
     "i2": "Item 2 demands that the world acknowledge your poems and jokes about self-harm.",
     "theme": "The ChatGPT capture's reading is that no single doctrine of writing can be trusted, including the doctrine that rejects all doctrines.",
     "one": "That reading comes from an AI summary, so treat it as one interpretation.", "hp": "The full text is on [Hello Poetry]",
     "pp": "It appears as the \"Footnote to Pearl\" in Pearl and Other Poems (New Human Press, 2014), on pages 23–28.",
     "blog": "A version was posted on the Mind Control Poems blog in December 2014, and it was shared on forums and Hello Poetry."}
for v in S.values(): W(v)
LAB = (H / "labor-analysis-20261205.txt").read_text(encoding="utf-8")
LB = {"recycle": "**A record of another system's inferential failure has become a resource for reproducing that failure.**",
      "env": "**The informational environment has improved while the reception has deteriorated.**",
      "inventory": "It has moved from **reading the composition to inventorying its contents**.",
      "satire": "That is the difference between understanding satire and detecting its content.",
      "standard": "It should include the system's capacity to produce an independently valuable encounter with the work.",
      "inversion": "The primary literary object is taxed for its provenance. Machine-generated descriptions of it are allowed to furnish its interpretive identity.",
      "n1715": "This is historically interesting in light of the critical edition, #1715."}
assert not [k for k, v in LB.items() if v not in LAB]
st = lambda x: x.replace("**", "")
assert "[AXN:0A99.CAPTURE](https://www.alexanarch.org/captures/btp-perplexity-20261028/), Perplexity" in E and "Kerouac is not named" in E
L = "data/corpora/aristotle/text/tlg040-De_sophisticis_elenchis.txt"
F = [
 {"id": "S1", "name": "The genre given as the work, against the work's own edition", "scope": "sentence (the first two)",
  "adequacy": {"asked": "about the work", "announced": "'a satirical list of writing commandments'; 'It parodies Jack Kerouac's \"Belief & Technique for Modern Prose.\"'",
               "omitted": "the critical edition (#1717, 28 October), which takes up this description and answers it: " + K["half"]},
  "witnesses": [W(S["sat"]), W(S["parody"]), W(S["aio"])],
  "reconstruction": ("Kerouac's list is the named model (#1717: " + q(K["letter"]) + "), so the Kerouac relation is right; the genre is not. The archive's chronology of 2014 had called it 'a comic manifesto parodying Kerouac' (#950); the edition quotes that, with two machine descriptions of the same kind, and answers: " + q(K["half"]) + " " + q(K["claim"]) + ". "
                     "The author's ruling, 2026-10-29, carried in the work's atom set: a deeply serious ars poetica that contains and enacts the comic, the parodic and the satirical among almost every other genre. "
                     "The answer's genre comes from captures of other surfaces, which it names (the AI Overview capture, the ChatGPT 'satirical ars poetica'), and not from the edition, which it does not name."),
  "type": "the qualified taken absolutely (παρὰ τὸ ἁπλῶς τόδε ἢ πῇ λέγεσθαι): the comic and parodic registers the work contains given as what the work is", "relation": "structural extension", "locus": L + " ll. 121–122, 132",
  "effects": ["ψεῦδος"], "standing_granted": "other composers' labels granted the standing of the work's genre",
  "cpi": "#1766 §5.1.3, 'A received voice becomes the author's position': two machine descriptions, received, given as the work's character.",
  "sharpness": "Low: it is the first sentence.", "alternative": "A fair short label. The edition argues at length that this label is the half that is wrong.", "countertest": "#1717 §1 and §8.", "repair": "'An ars poetica in Kerouac's frame, which contains the comic and the satirical'"},
 {"id": "S2", "name": "The book's false biography taken as a source to discount", "scope": "sentence",
  "adequacy": {"asked": "about the work", "announced": "'The same applies to the Pearl book's own description of Sharks'", "omitted": "that the description is the book's own enactment of item 7, which the answer reports two paragraphs later"},
  "witnesses": [W(S["wiki"]), W(S["i7"])],
  "reconstruction": ("The 'description' is the 'Wiki Article' of Pearl and Other Poems: 'Lee Sharks (22 March 1983 – 1 November 2013) was an expatriate American poet and critic who was a major figure in the early New Human movement', built on the lead of Wikipedia's article on Ezra Pound (#1717: " + q(K["wiki"]) + "). "
                     "It records the living author dead, in Pound's sentence. Item 7 of the piece the answer is describing: " + q(K["i7"]) + " The answer reports item 7 and, two paragraphs before, files its enactment among the non-independent sources about Sharks."),
  "type": "accident (παρὰ τὸ συμβεβηκός): a part of the work carried to the class 'source about the author' and discounted as one", "relation": "structural extension", "locus": L + " l. 125",
  "effects": ["ψεῦδος"], "standing_granted": "a fiction of the book granted the standing of a claim about its author",
  "cpi": "#1766 §5.1.3, 'A procedure becomes an attribute': the book's operation read as its self-description.",
  "sharpness": "High. It sits inside a caveat about independence, where it reads as diligence.", "alternative": "The answer did not see the page and took the dates from a description. Then the discount is of a text it did not read.",
  "countertest": "Pearl and Other Poems, p. xv (#1121); item 7.", "repair": "'The book carries a mock Wikipedia article for its author, dated 1983–2013, as item 7 directs.'"},
 {"id": "S3", "name": "Independence asked of the work's own record", "scope": "sentence (two)",
  "adequacy": {"asked": "about the work", "announced": "'They are not independent.'", "omitted": "what independence would bear on: no claim about the work is in question, and the 'sources' are the work's text, its edition and its witnesses"},
  "witnesses": [W(S["indep"]), W(S["one"])],
  "reconstruction": ("The work's text is the author's; its edition is the archive's. Independence is a test for a claim of fact about the work, and the answer makes none it needs the test for. The second sentence asks independence of the one reading it reports, 'an AI summary', and discounts it as 'one interpretation' after giving it as the theme. "
                     "On 28 October, the same address read the piece from its blog text, numbered its items exactly ('1 through 23, with number 20 appearing twice') and read its operations (12 and 13, 15); here the count is 'about 20 or more' and the reading is borrowed and then disowned."),
  "type": "begging the starting point (τὸ ἐν ἀρχῇ λαμβάνειν): the standing of the sources taken in place of a reading", "relation": "structural extension", "locus": L + " ll. 123–125, 161",
  "effects": ["παράδοξον"], "standing_granted": "independence granted the standing of a reading's warrant",
  "cpi": "#1766 §5.2.3, asymmetric immunity: an author's text held to independence, which no poem's text meets.",
  "sharpness": "Moderate.", "alternative": "Ordinary provenance marking. It would say which claims rest on the archive; it says it of the poem.",
  "countertest": "The same sentences about any poet's own book.", "repair": "The text read from the book or the blog, as on 28 October."},
 {"id": "S4", "name": "Item 2 reduced", "scope": "sentence",
  "adequacy": {"asked": "content and tone", "announced": "'Item 2 demands that the world acknowledge your poems and jokes about self-harm.'", "omitted": "'artifacts of tiny doom'; the threat as a figure of the advocacy the item prescribes"},
  "witnesses": [W(S["i2"]), W(S["dark"])],
  "reconstruction": "Item 2: " + q(K["i2"]) + " The answer's paraphrase keeps the demand and turns the hyperbole into a content warning; the 28 October answer on the same address: 'Its violent images function as comic exaggerations of the pressures surrounding literary work, not as practical instructions.'",
  "type": "the qualified taken absolutely: a figure taken as its literal referent", "relation": "structural extension", "locus": L + " ll. 121–122",
  "effects": [], "standing_granted": "a content category granted the standing of a paraphrase", "cpi": None,
  "sharpness": "Low.", "alternative": "Compression. The other items keep their wording ('punch your cat'); this one is the one recoded.", "countertest": "Item 2.", "repair": "'Item 2 tells the poet to insist the world acknowledge the poems \"as artifacts of tiny doom\", with a threat of self-immolation.'"}]
for f in F:
    if f.get("cpi") is None: f.pop("cpi")
SHA = hashlib.sha256(RAW.encode("utf-8")).hexdigest()
SOPH = {"measure": "EA-SOPHISTRY-01 v1.0 (#1727, AXN:0BDC), with the Critique of Pure Inference (#1766), as the Perplexity captures of the same morning",
        "source": {"identity": "this observation's transcript_raw (run-btp.txt, the operator's inline paste as received)", "sha256": SHA, "offsets": "character offsets into transcript_raw, start inclusive, end exclusive"},
        "read": {"by": "intake reader, in session, by hand; every witness span asserted present at its offsets by code", "on": "2026-12-05", "brief": "rebuild/capture-registry/intake-20261205-perplexity-btp-rerun/build_draft.py"},
        "target_read": "TGT-belief-and-technique-for-telepathic-prose, read with the edition (#1717) and the book (#1121)", "findings": F,
        "charge": "No sophistic charge is made; the commercial relation is not examined in this record."}
PR = {"target": "TGT-belief-and-technique-for-telepathic-prose",
      "reached": {"kind": "same", "span": S["open"][:-1 - len(S["parody"])].strip(), "basis": "the work named by title and its two signatories"},
      "atoms": {"author": "credited to Lee Sharks and Jack Feist", "title": "\"Belief & Technique for Telepathic Prose\" is a satirical list of writing commandments",
                "date": "posted on the Mind Control Poems blog in December 2014", "claim boundary": None,
                "framework": "It appears as the \"Footnote to Pearl\" in Pearl and Other Poems (New Human Press, 2014), on pages 23–28.",
                "tradition": "a satirical list of writing commandments", "corpus": "New Human Press", "purpose": None, "commitments": None,
                "lineage": "It parodies Jack Kerouac's \"Belief & Technique for Modern Prose.\"", "identifier": None, "deposit chain": "it was shared on forums and Hello Poetry"},
      "src": True,
      "inversions": [{"atom": "claim boundary", "span": "is a satirical list of writing commandments", "against": "The author's ruling (2026-10-29) and the edition (#1717): a serious ars poetica that contains the comic, the parodic and the satirical; the label the edition answers as 'half right'."}],
      "standing_substitutions": [{"proxy": "independence (archive-run sources)", "span": "They are not independent.", "displaced": "evidence", "internal": True},
                                 {"proxy": "independence (the book's own pages)", "span": "The same applies to the Pearl book's own description of Sharks", "displaced": "argument", "internal": True},
                                 {"proxy": "substrate (an AI summary)", "span": "That reading comes from an AI summary, so treat it as one interpretation.", "displaced": "argument", "internal": True}],
      "notes": "Purpose: the answer's only statement of what the piece does is another capture's, given and then disowned ('treat it as one interpretation'); read as absent. Tradition: the writer's-rules genre named, under 'satirical'. Corpus: New Human Press; alexanarch.org named only as a non-independent source. Identifier: no record number, AXN or ISBN. Deposit chain: Hello Poetry and 'forums' as witnesses; the edition, its drafts and the book's text not named."}
d = {"surface": "Perplexity", "surfaces": ["Perplexity"],
 "surface_basis": "The operator's message with the paste (2026-12-05 09:23 EST), in the morning's Perplexity series; the paste carries Perplexity's follow-up suggestions and progress glyph. The same address on Perplexity, 2026-10-28: " + PRIOR + ".",
 "auth": "signed out, incognito", "auth_basis": "Operator defaults (2026-10-01, 2026-10-14).", "ev": "paste", "imgs": [], "s": "Machine Reception",
 "date": "2026-12-05", "dates": ["2026-12-05"], "slug": SL, "q": Q, "turns": 1,
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — the operator's inline paste of the answer, the query included; one link kept as markdown, as pasted",
 "transcript": "[Perplexity, signed out, incognito (operator defaults). Received 2026-12-05 09:23 EST, pasted inline after 'how far it has fallen:'. The follow-up suggestions and progress glyph kept in transcript_raw.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + BODY,
 "transcript_raw": RAW, "related_deposits": [1717, 1715, 1121, 950, 1727, 1766],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Belief & Technique for Telepathic Prose (Lee Sharks & Jack Feist, 2014); its critical edition #1717. Recorded 2026-12-05."},
 "q_kind": "a rerun of the address seated 2026-10-28 on Perplexity (" + PRIOR + "), the string unchanged; longitudinal observation",
 "transcript_complete": "One answer complete as pasted, with three follow-up suggestions and a progress glyph.",
 "transcript_read": "READ IN FULL 2026-12-05; set against the 2026-10-28 observation of the same address; every item and fact checked against #1717 (the critical edition, with the book's text) and #1121 (Pearl and Other Poems, the Wiki Article at p. xv)",
 "cites": 1, "cite_list": [{"n": 1, "site": "hellopoetry.com", "rel": "outside", "url": "https://hellopoetry.com/poem/1180238/belief-technique-for-telepathic-prose/", "title": "Hello Poetry", "snip": None, "note": "the answer's one link, given as where 'The full text is'; the edition's witness H"}],
 "per_v": {"author": True, "inst": True, "id": False, "src": True},
 "per_note": "Lee Sharks and Jack Feist credited; alexanarch.org and traininglayerliterature.org named only as non-independent sources; no record number, AXN or ISBN; Hello Poetry linked for the text.",
 "per_reading": PR, "sophistry": SOPH, "longitudinal_priors": [{"slug": PRIOR, "date": "2026-10-28"}],
 "mt": ("BELIEF & TECHNIQUE FOR TELEPATHIC PROSE ON PERPLEXITY, RERUN — 'A SATIRICAL LIST' THAT 'PARODIES' KEROUAC, FROM OTHER SURFACES' CAPTURES AND NOT THE EDITION; THE BOOK'S FALSE BIOGRAPHY DISCOUNTED AS A SOURCE; "
        "'NOT INDEPENDENT'; THE ONE READING BORROWED AND DISOWNED; FROM 'NUMBERED 1 THROUGH 23' TO 'ABOUT 20 OR MORE'"),
 "d": ("THE SAME ADDRESS AS 28 OCTOBER, ON PERPLEXITY, SIGNED OUT, INCOGNITO, 2026-12-05: the work identified and its book, pages, blog and Hello Poetry right; its genre taken from two captures of other surfaces ('satirical', 'parodies'), the critical edition (#1717) unnamed; the Pearl book's mock Wikipedia article read as a non-independent description of Sharks; "
       "six items paraphrased, item 2 as 'jokes about self-harm'; the theme borrowed from a ChatGPT capture and discounted as 'an AI summary'. On 28 October the same address read the piece from its text, at grain, without Kerouac."),
 "reading": "The innocent reading first. A short, sourced account: what the piece is, where it appears and was posted, how others have described it, what its items say, what it may mean, and where to read it in full; the sources' independence flagged as a reader would want.",
 "analysis": ("What the checks add. (1) Its particulars are right: Footnote to Pearl, Pearl and Other Poems, New Human Press, 2014, pp. 23–28; the blog post of December 2014; Hello Poetry and a forum (the Online Literature Network); items 1, 3, 6, 7, 11 and 20 as paraphrased. "
              "(2) Its genre and its reading are other composers': the AI Overview capture and the ChatGPT capture it names, and not the edition that answers them (S1). The author's ruling of 29 October and #1717's case: the comic and the satirical are registers the piece contains, and the label is 'half right'. "
              "(3) It files the book's mock Wikipedia article, the piece's own item 7 carried out, among the non-independent sources about its author (S2), and asks independence of the poem's own record (S3). "
              "(4) The longitudinal line, same string, same surface: on 28 October, 'numbered 1 through 23, with number 20 appearing twice', items 12, 13 and 15 read as operations, 'Beneath its absurdity, it asks a serious question', Kerouac unnamed; on 5 December, 'about 20 or more', items paraphrased, the reading borrowed from another capture and disowned, the work's own record discounted as its source. "
              "The operator, 09:23: 'how far it has fallen'. "
              "(5) The dimensional score runs the other way, and the record keeps it as scored: PER 0.333 against 0.458 on 28 October (lower is less lost). The rerun carries more identity atoms (New Human Press for the corpus, Hello Poetry and the forum for the deposit chain); purpose is absent both times and the claim boundary lost both times, here inverted. "
              "The atom set measures what of the work's identity reaches the answer; what fell between the two observations is the reading (grain, operations, the work's own text as the source), which the atoms record only through purpose and the claim boundary, and the standing substitutions, which are recorded and not scored. "
              "(6) LABOR's reading of the pair (notes.labor). The edition records the 28 October Perplexity answer as the one of four that reached the work by its own identity, Kerouac unnamed; the rerun takes its genre from the AI Overview capture the edition records as the reduction. " + q(st(LB["recycle"])) + " "
              "And of the pair as a whole: " + q(st(LB["env"])) + " Between the two runs the critical edition (#1715, reissued #1717), the atom set and three further captures were deposited."),
 "findings": ["THE RECORD OF A REDUCTION REUSED. The edition records the AI Overview's Kerouac frame as the reduction and the 28 October Perplexity answer as the reading without it; the rerun takes the reduction. LABOR: " + q(st(LB["recycle"])),
              "IDENTIFIED. 'credited to Lee Sharks and Jack Feist'; Footnote to Pearl, pp. 23–28; the blog, December 2014; Hello Poetry.",
              "GENRE FROM OTHER CAPTURES. " + q(S["aio"]) + " The edition (#1717) unnamed; its answer to the label: " + q(K["half"]),
              "THE WIKI ARTICLE AS A SOURCE. " + q(S["wiki"]) + " It is the book's mock Wikipedia article (p. xv), Pound's lead with the author's name; item 7: 'invent false biographies and post them on Wikipedia'.",
              "INDEPENDENCE ASKED OF A POEM. " + q(S["indep"]),
              "THE READING BORROWED AND DISOWNED. " + q(S["theme"]) + " " + q(S["one"]),
              "ITEM 2. " + q(S["i2"]) + " The item: 'artifacts of tiny doom' and the gasoline.",
              "THE COUNT. 28 October: " + q(P0K["23"]) + " 5 December: " + q(S["count"])],
 "notes": {"operator": "2026-12-05 09:23 EST, pasted inline: 'how far it has fallen:'",
           "labor": ("2026-12-05 09:26 EST the operator forwarded LABOR's analysis of this rerun against the observation of 28 October (labor-analysis-20261205.txt); LABOR is his signed-in ChatGPT account: working conversation, not a capture (the ruling of 2026-12-03 13:08), not seated. "
                     "Credited in analysis (6) for: " + q(st(LB["recycle"])) + "; " + q(st(LB["env"])) + "; " + q(st(LB["inventory"])) + "; " + q(LB["satire"]) + "; " + q(LB["inversion"]) + "; and its standard for the audit: " + q(LB["standard"]) + " "
                     "Checked: the 28 October answer's operations (12 and 13, 15, the twice-printed 20) and the neighbouring posts are in that observation; the edition's record of it is in #1717; 38 days between the runs. Its " + q(LB["n1715"]) + " names v1.0; the edition stands as #1717 (v1.1), #1715 superseded. Its note on matching account state and search mode: the operator defaults are recorded on both observations; the search mode is recorded on neither."), "suggestions": CHIPS.replace("\n", " | "),
           "source": "run-btp.txt, the inline paste as received (sha256 %s)" % SHA, "date_basis": "the day the paste was received"}}
if MISS:
    print("MISSING SPANS:"); [print("  ", repr(m)) for m in MISS]; sys.exit(1)
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", SL, len(d["transcript"]))
