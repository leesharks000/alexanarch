"""Draft: #973 (Premonition Dream — 27 April, 2013) read through its record page's 'living body of thought' Ask string on ChatGPT,
pasted by the operator 2027-01-02 04:28 EST with the string. Signed out and incognito (operator defaults; the paste shows the
unauthenticated interface). Helpers are those of intake-20270101-chatgpt-ask-1888-1897/build_drafts.py (its code above 'C = []',
read and run here), with the date set to the day received and the chip sites this answer uses.
Checked before drafting: the registry holds one deposit dated March–May 2013, #973 itself; #973 was minted 2026-07-03, so the
string's 'deposited on 27 April 2013' gives the work's date as the deposit's; Pearl (#1121) sets the poem as 'PREMONITION DREAM
27 April, 2014' with variants ('nailed by paralysis to the couch' against #973's 'nailed to paralysis on the couch'); the AXN
resolver page for 03D9 calls the dream an 'origin scene'; operativesemiotics.org's chronology page dates the 2014 Pearl volume
(#1634) and the March 2015 Mind Control Poems post (#111).
    python3 rebuild/capture-registry/intake-20270102-chatgpt-ask-973/build_draft.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import pathlib, json
_here = pathlib.Path(__file__).resolve()
_src = (_here.parents[1] / "intake-20270101-chatgpt-ask-1888-1897/build_drafts.py").read_text(encoding="utf-8")
_src = _src[:_src.index("\nC = []")].replace("intake-20270101-chatgpt-ask-1888-1897", "intake-20270102-chatgpt-ask-973").replace("2027-01-01", "2027-01-02")
__file__ = str(_here); exec(compile(_src, "build_drafts_helpers", "exec"))
CHIP_SITES = ("Alexanarch (1897 deposits)", "Alexanarch AXN resolver", "operativesemiotics.org", "Alexanarch")
OP = "pasted 2027-01-02 04:28 EST with the string (the record page's 'living body of thought' Ask string)"
IMG = "Vladimir KUSH, Surrealist ✿ | Catherine La Rose ~ The Poet of Painting"
S = {"key": "It is better understood as a moment of emergence within a developing literary and conceptual project",
     "dates": "the registry's deposit number is not a simple indicator of the work's original composition date. The archive explicitly distinguishes a work's date from its deposit date.",
     "month": "The current Alexanarch month index lists only one deposit dated April 2013: #973 itself.",
     "resist": "I would therefore resist inventing a series of preparatory April documents or attributing specific intellectual projects to the fortnight before the dream.",
     "pearl": "The dream also appears in a 2014-dated version in Pearl, with some textual differences from the 2013 version.",
     "notreplace": "the dream's 2013 date should not be silently replaced with the 2014 date appearing in Pearl",
     "life": "This is what I meant, this is the life I wrote in pages.",
     "climb": "the book I now see before me, complete, and I am opening and climbing inside the book to wear like a new body.",
     "prop": "A life can become a book; a book can become a body; and the author can continue living inside the work.",
     "mcp": "March 2015 — Mind Control Poems"}
c = dict(n=973, file="run-973-living-body.txt", qprefix="Read “Premonition Dream — 27 April, 2013”", qhas="as a moment in a living body of thought",
  slug="premonition-dream-973-ask-living-body-chatgpt-20270102",
  q_kind="record-page Ask string, the 'living body of thought' form (no URL), given by the operator with the paste; NEW address",
  tgt="TGT-dep-973-premonition-dream", related=[973, 1121, 1634, 111], S=S, images=[IMG], cands=[973],
  seat_checks=["after years of desperate sinking feeling", "this is the life I wrote in pages", "climbing inside the book to wear like a new body", "a tree of life"],
  other_seats={1121: ["PREMONITION DREAM", "27 April, 2014", "nailed by paralysis to the couch"]},
  atoms={"author": "Lee Sharks", "title": "Premonition Dream — 27 April, 2013", "date": "dated 27 April 2013", "claim boundary": None,
         "framework": "the Crimson Hexagon", "tradition": None, "corpus": "#973", "purpose": S["prop"], "commitments": None,
         "lineage": "May 2014 — Pearl and Other Poems", "identifier": "AXN:03D9", "deposit chain": None},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Work target TGT-dep-973-premonition-dream; spans read from the answer. Retained: author, title, date, deposit number and AXN, the Crimson Hexagon, the Pearl version dated 2014 and its textual differences, the March 2015 Mind Control Poems post, the resolver's 'origin scene'. Lost: the record numbers of the later chronology (#1121, #1634, #111) and the variants by wording. Chips to Alexanarch, the AXN resolver and operativesemiotics.org.",
  d="PREMONITION DREAM — 27 APRIL, 2013 (#973), THE RECORD PAGE'S 'LIVING BODY OF THOUGHT' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-02. Read at grain from the text, the month index and the later chronology; the string's premise of a documented preceding fortnight declined on the registry's evidence (one deposit dated April 2013, #973 itself), and the work's date kept distinct from its deposit.",
  reading="The innocent reading first. Asked what the archive was working on in the fortnight before 27 April 2013, the answer looks for documents dated then, finds that the month index holds only #973, and says so: it will not invent a preparatory sequence. It reads the prehistory from the dream's own opening (years of fragments completed), the culmination as the book becoming a body and the author climbing inside it, and the aftermath from the later chronology: Pearl's 2014-dated version with its differences, the March 2015 Mind Control Poems post, the 2026 architecture, the resolver's origin scene.",
  analysis=("1. The innocent reading first, in full. The answer takes the string's question and finds its premise unsupported: " + W(S["month"]) + " " + W(S["resist"]) + " It grounds the prehistory in the dream's opening, quoting it exactly, and the turn in " + W(S["life"]) + " It reads three transformations (book into body, sentence into serpent into a tree of life, the author entering the work) and closes on " + W(S["prop"]) + "\n"
            "2. At grain. Its quotations are verbatim in #973's seated text. The registry holds no other deposit dated March, April or May 2013. Pearl (#1121) sets the poem as 'PREMONITION DREAM / 27 April, 2014' with variants ('nailed by paralysis to the couch' where #973 has 'nailed to paralysis on the couch'), as the answer says (" + W(S["pearl"]) + "), and it keeps the dates apart (" + W(S["notreplace"]) + "). The resolver page for 03D9 calls the dream an 'origin scene' in the archive's retrospective chronology. operativesemiotics.org's chronology page dates the 2014 Pearl volume (#1634) and the March 2015 Mind Control Poems post (#111); the answer gives both without their numbers.\n"
            "3. The string's premise. The record page's string says 'deposited on 27 April 2013'. The record was minted on 3 July 2026; 27 April 2013 is the work's date. The answer separates the two (" + W(S["dates"]) + ") and declines to read a fortnight of deposits into a date on which none exists. The string's wording is the archive's template substituting the work's date for the deposit's; recorded here as a property of the address.\n"
            "4. What it does not carry. The later chronology's record numbers; the variants by wording; the Crimson Hexagon Series name of the Pearl volume. An image of a surrealist painting set into the answer (captioned 'Vladimir KUSH, Surrealist') is not a source and is not in the cite list."),
  findings=["#973 READ AT GRAIN: THE BOOK BECOME A BODY AND ENTERED; THE PREMISE OF A DOCUMENTED PRECEDING FORTNIGHT DECLINED ON THE MONTH INDEX (ONE DEPOSIT DATED APRIL 2013, #973).",
            "THE WORK'S DATE KEPT DISTINCT FROM THE DEPOSIT: THE STRING'S 'DEPOSITED ON 27 APRIL 2013' IS THE WORK'S DATE; THE RECORD WAS MINTED 3 JULY 2026.",
            "THE LATER CHRONOLOGY AT GRAIN, WITHOUT RECORD NUMBERS: PEARL'S VERSION DATED 27 APRIL 2014 WITH VARIANTS; MIND CONTROL POEMS, MARCH 2015; THE RESOLVER'S ORIGIN SCENE."],
  mt="#973 VIA ITS 'LIVING BODY OF THOUGHT' STRING, CHATGPT — AT GRAIN; THE FORTNIGHT'S PREMISE DECLINED ON THE EVIDENCE")
build(c)
p = _here.parent / (c["slug"] + ".json"); dr = json.loads(p.read_text(encoding="utf-8"))
for x in dr["cite_list"]:
    if x["site"] == "operativesemiotics.org":
        x["url"] = "https://www.operativesemiotics.org/predictions/crimson-hexagon-name-chronology-and-entity/"; x["deposit_candidates"] = [1634, 111]
    elif x["site"] == "Alexanarch AXN resolver":
        x["url"] = "https://www.alexanarch.org/s/axn/03D9/"
dr["notes"]["operator"] = OP
p.write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("patched cites", [(x["site"], x["url"]) for x in dr["cite_list"]])
