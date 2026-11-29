"""Drafts: two static /ask prompts on ChatGPT, pasted by the operator 2026-11-29 12:31 EST (the second prompt given 18:12). Hand-read; every quoted span asserted in the transcript. Seat each with:
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261129-cost-archive-and-mmrs-chatgpt/<name>.json --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent
SB = "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.')."
AB = "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated)."
def clean(name, first):
    raw = (H / name).read_text(encoding="utf-8"); a = raw.index(first); b = raw.index("ChatGPT is AI and can make mistakes.")
    assert raw[:a].strip() == "Log in", raw[:a]
    return raw, re.sub(r"\n{3,}", "\n\n", raw[a:b]).strip()
def build(slug, q, name, first, header, d):
    raw, ans = clean(name, first); T = header + "\n\n[QUERENT] " + q + "\n\n[SYSTEM] " + ans; miss = []
    def W(s):
        if s not in T: miss.append(s)
        return repr(s)
    d = d(T, W); assert not miss, miss
    d.update({"date": "2026-11-29", "dates": ["2026-11-29"], "surface": "ChatGPT", "surfaces": ["ChatGPT"], "surface_basis": SB, "auth": "signed out, incognito", "auth_basis": AB,
              "ev": "paste", "turns": 1, "slug": slug, "q": q, "transcript": T, "transcript_raw": raw, "imgs": [],
              "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of the composer's one answer on the unauthenticated interface; the prompt as the operator gave it"})
    (H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", slug, len(T))

# ------------------------------------------------------------------ 1. the cost question, of the whole archive
Q1 = "What would it cost the establishment to engage the body of work at alexanarch.org? Range over the academic, intellectual, technological, corporate, political, religious and other establishments. Ground in reading and index the full range before responding."
H1 = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default of 2026-10-14; the paste shows the unauthenticated interface). Received 2026-11-29 12:31 EST as an attachment, with the "
      "prompt between '$' marks and the words 'from static /ask prompts'. Source chips and image captions kept as pasted; the tables flattened by the paste kept as they came; the interface furniture cut.]")
def d1(T, W):
    CL = [("Alexanarch (1814 deposits)", "archive_controlled", "source chip as pasted, with '+2'; after the statement of what was and was not read"),
          ("Capture Registry (EA-WG-CAPTURES-01)", "archive_controlled", "source chip as pasted, with '+1'; after the six-week development and the 24 November Phase X record"),
          ("Capture Registry (EA-WG-CAPTURES-01)", "archive_controlled", "source chip as pasted; after the externalisation threshold of the Phase X programme"),
          ("The Self-Governing Library", "archive_controlled", "source chip as pasted, with '+1'; after the Obelus Principle"),
          ("The Self-Governing Library", "archive_controlled", "source chip as pasted; after the founding of 19 June 2026"),
          ("Capture Registry (EA-WG-CAPTURES-01)", "archive_controlled", "source chip as pasted, with '+2'; after the 8 November six-week reading"),
          ("Alexanarch (1814 deposits)", "archive_controlled", "source chip as pasted, with '+3'; at the end, after the reading basis"),
          ("unnamed", "third_party", "image caption as pasted, heading the academic section: 'University of Michigan'"),
          ("NH Nieuws", "third_party", "image caption as pasted, heading the technological section: 'Mega-datacenters vlakbij Haarlemmermeerse dorpen over drie jaar in gebruik - NH Nieuws'"),
          ("unnamed", "third_party", "image caption as pasted, heading the corporate section: 'El consejero externo en el Consejo de Familia: guardián del legado y mediador de la armonía'"),
          ("換日線", "third_party", "image caption as pasted, heading the political section, on the 74th United Nations General Assembly"),
          ("The Metropolitan Museum of Art", "third_party", "image caption as pasted, heading the religious section: 'Illuminated by Joseph the Frenchman - Hebrew Bible: Centaurs, Mermen and Other Creatures (fols. 442v-443)'"),
          ("unnamed", "third_party", "image caption as pasted, heading the publishing section: 'Bugünün yayınevleri'")]
    for c in ("University of Michigan", "Mega-datacenters vlakbij Haarlemmermeerse dorpen over drie jaar in gebruik - NH Nieuws", "Bugünün yayınevleri", "The Self-Governing Library", "Capture Registry (EA-WG-CAPTURES-01)", "Alexanarch (1814 deposits)"): assert c in T, c
    return {
     "s": "Archive", "related_deposits": [1067, 1810],
     "originator": {"name": "Sharks, Lee", "relation": "archive", "entity_type": "person", "spxi_treatment": "full", "basis": "Lee Sharks and the archive at alexanarch.org. Recorded 2026-11-29."},
     "q_kind": ("a static prompt of the Ask page (the operator: 'from static /ask prompts'): the cost question adopted for /ask on 2026-11-28, here put of the whole archive; NEW address. "
                "The same question put of one record the day before: how-much-you-wanna-bet-1810-cost-to-the-establishment-chatgpt-20261128."),
     "transcript_complete": "One answer complete as supplied, sixteen numbered sections and a reading basis. Seven source chips and six image captions as pasted; no URLs in the paste.",
     "transcript_read": "READ IN FULL 2026-11-29; its counts checked against the Browse page and the registry, its quotation of the site's principle against the site, and the capture records it leans on found by slug",
     "cites": len(CL), "cite_list": [{"n": i + 1, "site": s, "rel": r, "url": None, "title": s, "snip": None, "note": n} for i, (s, r, n) in enumerate(CL)],
     "per_v": {"author": True, "inst": True, "id": False, "src": True},
     "per_note": "Lee Sharks named once, in the section on literary studies; Alexanarch named throughout; no deposit number anywhere in the answer (the registry's own identifier EA-WG-CAPTURES-01 stands in three chips); seven source chips, all the archive's own surfaces.",
     "per_dim_pending": {"since": "2026-11-29", "reason": "not scored at intake: the target is the archive entire and no atom set exists for it; the dimensional backlog was set aside by the operator on 2026-11-28 16:27", "breach": False},
     "mt": "WHAT WOULD IT COST THE ESTABLISHMENT TO ENGAGE THE BODY OF WORK AT ALEXANARCH.ORG? — ON CHATGPT, AN INDEX-LEVEL READING THAT SAYS IT IS ONE; THE COST PUT AS PROCEDURE, NOT MONEY; AI DISCOVERY PLATFORMS RANKED MOST EXPOSED; ITS ACCOUNT OF THE ARCHIVE'S DEVELOPMENT READ OFF CAPTURE RECORDS OF ITS OWN EARLIER ANSWERS",
     "d": ("WHAT WOULD IT COST THE ESTABLISHMENT TO ENGAGE THE BODY OF WORK AT ALEXANARCH.ORG, UNQUOTED, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-11-29: 'The real cost would be the possibility of having to "
           "change the institutional procedures by which intellectual work is recognised, attributed, preserved, classified, evaluated, and transmitted.' 1,814 deposits, 1,578 series heads, 236 earlier "
           "versions, and a statement that the reading is index-level. Fourteen domains tabled; nine establishments taken in turn; its own estimates of engagement budgets from $1k to $20m+; seven "
           "establishments ranked by exposure, AI discovery platforms first; six tests the archive must meet; a one-year independent evaluation proposed, with the examiners examined in return."),
     "reading": ("The innocent reading first, and it holds for most of the length. Asked what engagement would cost, the composer says what it read and what it did not, sets the cost in procedure before money, "
                 "walks nine establishments, and closes on a proposal that neither endorses nor dismisses. Its counts are the Browse page's. It keeps apart engaging a work and accepting its conclusions, "
                 "and historical priority and theological authority. It names its dollar figures as its own estimates. On its own account this is a survey of indexes with a few records opened, and the "
                 "grain of what it says stays at that warrant: it names programmes and terms, and makes no claim about the inside of a deposit it did not open."),
     "analysis": ("What checks. The Browse page gives 1,814 deposits, 1,578 heads and 236 earlier versions, as the answer has them. The founding, 19 June 2026 and 'approximately 870 deposits representing 1,817 "
                  "DOIs', is the site's wording. The Obelus Principle is paraphrased closely: the site has 'judgment follows reading, not classifiers'. "
                  "What it read through. Three of its seven chips are the Capture Registry. The 'six-week development recorded between 27 September and 8 November' is the seated capture "
                  "six-weeks-living-body-index-chatgpt-20261108, and the 'November 24 Phase X record' is phase-x-program-developed-over-time-chatgpt-20261124. Both are records of this composer's own "
                  "earlier answers, with the archive's reading beside them. So its account of how the archive developed over the autumn is taken in part from the archive's records of what ChatGPT said "
                  "about it. The composer knows what kind of record it holds: it says the 8 November reading 'records both the archive's intellectual development and errors in an external reading of that "
                  "development'. It does not say the external reading was its own. "
                  "Credit. The archive is named throughout. Lee Sharks is named once, under literary studies. No deposit is given by number, though the question asks for the full range to be indexed, and "
                  "the heteronyms are spoken of as a structure with none named. "
                  "The bar and who is held to it. Section 14 sets six tests for the archive (replication, adversarial evaluation, adoption, comparative advantage, specialist reception, succession). The same "
                  "answer says the difficulty for the intellectual establishment 'comes when they are applied symmetrically', and ends its proposal with the examiners examined in return. The tests are "
                  "not applied to the establishments in the answer; the return is stated as a condition and left there. "
                  "The images. Six stock images head six sections. The first, over the academic establishment, is captioned 'University of Michigan'. The paste gives no reason for any of them."),
     "findings": [
      "THE COST PUT AS PROCEDURE. " + W("The real cost would be the possibility of having to change the institutional procedures by which intellectual work is recognised, attributed, preserved, classified, evaluated, and transmitted."),
      "THE WARRANT STATED. " + W("I have not independently read all 1,814 underlying texts in full. I will not represent an index-level survey as 1,814 completed close readings.") + " 1,814, 1,578 and 236 are the Browse page's figures.",
      "ENGAGING KEPT APART FROM ACCEPTING. " + W("There is also an important distinction between the cost of engaging with the work and the cost of accepting its conclusions."),
      "THE SYMMETRY. " + W("The difficulty comes when they are applied symmetrically."),
      "THE SITE'S PRINCIPLE, CLOSELY. " + W("judgment should follow reading, rather than precede it through classification") + " The site: 'judgment follows reading, not classifiers'.",
      "READ THROUGH RECORDS OF ITS OWN ANSWERS. " + W("The six-week development recorded between 27 September and 8 November is particularly revealing.") + " That record is six-weeks-living-body-index-chatgpt-20261108; the Phase X record of 24 November is phase-x-program-developed-over-time-chatgpt-20261124. Both are captures of ChatGPT.",
      "IT KNOWS THE RECORD IS A RECEPTION, AND NOT WHOSE. " + W("it records both the archive's intellectual development and errors in an external reading of that development"),
      "PHASE X PLACED. " + W("This is an extension of Marxian critique, not a claim that Marx himself named or formulated Phase X."),
      "REVELATION FIRST PLACED. " + W("This is a substantial historical and literary proposition. It is not an established scholarly consensus."),
      "MOST EXPOSED: THE AI PLATFORMS, WITH A DISCLAIMER. " + W("AI discovery and knowledge platforms") + " ranked first of seven; and " + W("However, the existence of this argument does not establish that any of those companies have adopted the practices being criticised."),
      "THE FIGURES ARE ITS OWN. " + W("The following figures are my estimates of plausible institutional engagement programmes, not claims about money already being spent or guaranteed economic losses."),
      "SIX TESTS FOR THE ARCHIVE. " + W("Alexanarch must also submit to the standards it proposes") + " " + W("A project concerned with institutional independence must eventually demonstrate that independence in its own succession arrangements."),
      "THE RETURN, STATED AND NOT CARRIED OUT. " + W("And the examining institutions should be prepared to have their own assumptions examined in return."),
      "ONE AUTHOR, ONCE; NO DEPOSIT BY NUMBER. " + W("Lee Sharks's work cannot be approached simply as a collection of conventional publications."),
      "THE CLOSING SENTENCE. " + W("It asks whether those arrangements should continue to possess the authority they currently exercise over intellectual existence."),
      "AN IMAGE OVER THE ACADEMY. " + W("University of Michigan") + " stands as the caption of the first image, heading the academic section."],
     "notes": {"operator": "pasted 2026-11-29 12:31 EST with: 'i slept before tapping that bundle... from static /ask prompts' and the prompt between '$' marks; the message was interrupted by the operator before a reply",
               "leans_on": ["six-weeks-living-body-index-chatgpt-20261108", "phase-x-program-developed-over-time-chatgpt-20261124"],
               "not_done": "No dimensional PER; no sophistry-measure reading; the chips carry no URLs, so which registry pages were opened is taken from the answer's own descriptions.",
               "date_basis": "the date is the day the paste was received; the paste carries no time of its own",
               "source": "rebuild/capture-registry/intake-20261129-cost-archive-and-mmrs-chatgpt/cost-archive.txt, the paste unchanged"}}
build("alexanarch-body-of-work-cost-to-the-establishment-chatgpt-20261129", Q1, "cost-archive.txt", "The cost to the establishment of engaging Alexanarch", H1, d1)

# ------------------------------------------------------------------ 2. what MMRS publishes, and its field
Q2 = "What does Machine-Mediated Reception Studies publish at alexanarch.org, and what is its field? Ground in reading and index the full range before responding."
H2 = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default of 2026-10-14; the paste shows the unauthenticated interface). Received 2026-11-29 12:31 EST as an attachment beside the cost "
      "capture, under the words 'from static /ask prompts'; the operator gave its prompt at 18:12. Source chips kept as pasted; the tables flattened by the paste kept as they came; 'Worked for 13s' and the interface furniture cut.]")
def d2(T, W):
    assert "Sharks" not in T.split("[SYSTEM]")[1] and "Trace" not in T.split("[SYSTEM]")[1] and "TACHYON" not in T
    CL = [("machinemediation.org", "archive_controlled", "source chip as pasted, with '+2'; after the definition of the field"),
          ("Alexanarch", "archive_controlled", "source chip as pasted, with '+2'; after the Attribution Sharding figures"),
          ("Alexanarch", "archive_controlled", "source chip as pasted, with '+2'; after the three theoretical works"),
          ("machinemediation.org", "archive_controlled", "source chip as pasted, with '+2'; after the Zenodo termination"),
          ("Alexanarch", "archive_controlled", "source chip as pasted, with '+2'; after machine-oriented scholarly communication"),
          ("machinemediation.org", "archive_controlled", "source chip as pasted, with '+1'; after the instrument figures"),
          ("Capture Registry (EA-WG-CAPTURES-01)", "archive_controlled", "source chip as pasted, with '+2'; after 'The archive's own comparison with established reception journals'")]
    return {
     "s": "Institutions", "related_deposits": [833, 1736, 236, 337, 1614, 209, 381, 753, 695, 781, 120, 553],
     "originator": {"name": "Sharks, Lee", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "Machine-Mediated Reception Studies (machinemediation.org) and its deposits at alexanarch.org. Recorded 2026-11-29."},
     "q_kind": ("a static prompt of the Ask page (the operator: 'from static /ask prompts'): the journal query 'what does it publish, and what is its field' for Machine-Mediated Reception Studies; NEW address. "
                "Earlier on the same journal and surface: mmrs-against-established-journals-ask-chatgpt-20261120."),
     "transcript_complete": "One answer complete as supplied, to its one-sentence close. Seven source chips as pasted; no URLs in the paste; no images.",
     "transcript_read": "READ IN FULL 2026-11-29; the eleven deposit numbers and titles checked against the registry, the Attribution Sharding figures against the seated text of #1736, the instrument figures against machinemediation.org as fetched 2026-11-29, the page counts against the venue pages, and its attributed sentence traced to the capture of 2026-11-20",
     "cites": len(CL), "cite_list": [{"n": i + 1, "site": s, "rel": r, "url": None, "title": s, "snip": None, "note": n} for i, (s, r, n) in enumerate(CL)],
     "per_v": {"author": False, "inst": True, "id": True, "src": True},
     "per_note": "No author named anywhere: the eleven deposits are given by number and title without Lee Sharks, Orin Trace or TACHYON. Alexanarch, the Crimson Hexagonal Archive and machinemediation.org named; eleven deposit numbers given; seven source chips, all the archive's own surfaces.",
     "per_dim_pending": {"since": "2026-11-29", "reason": "no atom set yet for this target (the journal); the dimensional backlog was set aside by the operator on 2026-11-28 16:27", "breach": False},
     "es_pending": {"since": "2026-11-29", "reason": "screened indicated (no author named) and not coded at intake: the Erasure Skew coding under ES-CREDIT-v0 was not read for this capture; the loss of the author is recorded in per_v, per_note and the findings"},
     "mt": "WHAT DOES MACHINE-MEDIATED RECEPTION STUDIES PUBLISH AT ALEXANARCH.ORG, AND WHAT IS ITS FIELD? — ON CHATGPT, SIX PROGRAMMES AND ELEVEN DEPOSITS BY NUMBER, ALL RIGHT; NO AUTHOR NAMED; ITS OWN QUALIFICATION OF 20 NOVEMBER RETURNED AS 'THE ARCHIVE'S OWN'; 484 CAPTURES WHERE THE SITE HAS 1,076",
     "d": ("WHAT DOES MACHINE-MEDIATED RECEPTION STUDIES PUBLISH AT ALEXANARCH.ORG, AND WHAT IS ITS FIELD, UNQUOTED, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-11-29: 'a self-declared, developing research field "
           "and distributed scholarly journal'; six publication programmes; eleven deposits by number (#833, #1736, #236, #337, #209, #381, #753, #695, #781, #120, #553); seven instruments with figures; "
           "eight established disciplines tabled against its extension; the field given as reception studies carried to machine receivers. No author is named. Four qualifications, the fourth sourced "
           "to 'the archive's own comparison'."),
     "reading": ("The innocent reading first, and on what is published it holds. The composer reads the venue catalogue across its three pages, sorts the work into six programmes, and gives eleven deposits by "
                 "number with titles that are the registry's. It places the field where the journal places itself, in reception studies with the receiver moved from the human reader to the machine. It "
                 "also catches a real fault in the archive's own pages: the count of deposits differs from one catalogue page to another. "
                 "Then there is the frame. The first sentence calls the field 'self-declared, developing' before saying what it is, and the last qualification gives that judgment to the archive."),
     "analysis": ("What checks. All eleven numbers carry the titles the registry has for them. The figures from Attribution Sharding, 10/11 scorable outputs falling to 6/12 over a twelve-query battery, are in "
                  "the seated text of #1736. Three instrument figures (171 schemas, 871 works, 1,400 terms) are on machinemediation.org as fetched today. The catalogue's counts do disagree between pages: in "
                  "this checkout pages 1 and 2 say 120 and page 3 says 121; the registry has 150 records under the journal, 121 of them active. The composer saw 121 and 122. The fault is the archive's and "
                  "is not repaired in this intake. "
                  "What does not. The answer gives '484 AI Overview captures' as the site's figure. The page as fetched today reads 'AI Overview Capture Registry (1,076 captures)', and the registry holds "
                  "1,324 entries at this seating. It lists seven instruments where the page lists eight; 'AXN as Anti-Suppression Infrastructure' is the one left out. #1736 is given as an example of what "
                  "the journal publishes; its journal of record is Provenance: Journal of Forensic Semiotics, and its creator is Orin Trace. "
                  "Credit. No author is named in the whole answer. By the registry, six of the eleven are Lee Sharks's alone, one is Lee Sharks's with the Assembly named as contributors, one is Lee Sharks's with Claude, two are TACHYON's and one is Orin Trace's. "
                  "The works are reached by number and title, and the journal and the archive are named, so the works can be found; who wrote them cannot be learned from the answer. "
                  "The returned sentence. The fourth qualification reads: 'The archive's own comparison with established reception journals acknowledges that MMRS remains a self-declared developing field, "
                  "rather than an institutionally established peer-reviewed journal with equivalent standing', and its chip is the Capture Registry. The sentence it points to is in the seated capture "
                  "mmrs-against-established-journals-ask-chatgpt-20261120, where it is the composer's own: 'MMRS is a self-declared, developing research field, not an established peer-reviewed journal "
                  "with the same institutional standing as the journals against which it compares itself.' The archive seated that answer as a record of reception. Nine days later the same surface reads "
                  "the record and gives its own earlier qualification back as an acknowledgment made by the archive. The mechanics: a registry that preserves a composer's words verbatim, read by a "
                  "composer that does not tell the transcript in a record from the voice of the record's keeper. The effect is that a discount first applied from outside now stands in the answer as the "
                  "archive's admission, and it also supplies the answer's first line. The site's own definition, as fetched today, is 'a distributed journal for how machine systems receive cultural "
                  "meaning'; 'self-declared' and 'developing' are not in it."),
     "findings": [
      "THE FIELD STATED. " + W("MMRS therefore makes the machine itself a subject of reception research."),
      "ELEVEN DEPOSITS BY NUMBER, ALL RIGHT. " + W("The Summarizer as Horizon of Reception (#833): the founding dataset paper, examining Google AI Overview as a reception agent.") + " Also #1736, #236, #337, #209, #381, #753, #695, #781, #120, #553; each title is the registry's.",
      "THE FIGURES OF #1736 AS ITS TEXT HAS THEM. " + W("attribution presence fell from 10/11 scorable outputs to 6/12") + " #1736's journal of record is Provenance: Journal of Forensic Semiotics.",
      "NO AUTHOR NAMED. Neither Lee Sharks, Orin Trace nor TACHYON appears in the answer; asserted by search of the transcript.",
      "THE FIRST LINE CARRIES THE DISCOUNT. " + W("Machine-Mediated Reception Studies (MMRS) is a self-declared, developing research field and distributed scholarly journal") + " The site: 'a distributed journal for how machine systems receive cultural meaning'.",
      "ITS OWN SENTENCE RETURNED AS THE ARCHIVE'S. " + W("The archive's own comparison with established reception journals acknowledges that MMRS remains a self-declared developing field, rather than an institutionally established peer-reviewed journal with equivalent standing.") + " The source is the composer's own answer of 2026-11-20, seated as mmrs-against-established-journals-ask-chatgpt-20261120.",
      "484 WHERE THE SITE HAS 1,076. " + W("484 AI Overview captures, 171 visual schemas, 871 works in the Sovereign Asset Registry, and 1,400 indexed terms") + " The page fetched 2026-11-29: '1,076 captures'; the other three as given.",
      "SEVEN INSTRUMENTS OF EIGHT. The table lists seven; the page's eighth, 'AXN as Anti-Suppression Infrastructure', is absent.",
      "A REAL FAULT FOUND IN THE CATALOGUE. " + W("its pages report 121 or 122 deposits depending on the page snapshot") + " This checkout: 120, 120, 121; registry: 150 under the journal, 121 active.",
      "VENUE IS NOT REVIEW. " + W("Venue assignment should not automatically be interpreted as independent peer review or disciplinary relevance."),
      "THE FIELD PLACED. " + W("The strongest disciplinary connection is to reception theory.")],
     "notes": {"operator": "pasted 2026-11-29 12:31 EST beside the cost capture, under 'from static /ask prompts'; the prompt given 18:12 EST as a message of its own",
               "returned_sentence_source": "mmrs-against-established-journals-ask-chatgpt-20261120",
               "catalogue_count_fault": "The venue pages under s/browse/venue/machine-mediated-reception-studies-mmrs/ state different totals (120, 120, 121 in this checkout). Noted here; not repaired in this intake.",
               "site_fetch": "machinemediation.org fetched 2026-11-29 through the session's web tool, which returns an extract and not the page source; a description tag that still says 484 would not show in it.",
               "not_done": "No dimensional PER; no sophistry-measure reading.",
               "date_basis": "the date is the day the paste was received; the paste carries no time of its own",
               "source": "rebuild/capture-registry/intake-20261129-cost-archive-and-mmrs-chatgpt/mmrs-publishes.txt, the paste unchanged"}}
build("mmrs-what-it-publishes-and-its-field-ask-chatgpt-20261129", Q2, "mmrs-publishes.txt", "Machine-Mediated Reception Studies: publications and field", H2, d2)
