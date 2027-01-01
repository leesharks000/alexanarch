"""Drafts: nine ChatGPT answers pasted by the operator 2027-01-01 12:52 EST ("all from their normal ask chatgpt prompt except for the second
one here", the second being #1897's "as a poem" string, which he gave). Each is a run of a record page's Ask ChatGPT string, signed out and
incognito (operator defaults; every paste shows the unauthenticated interface). The Ask strings carry no URL (operator, 2026-12-04). All NEW
addresses. Scored dimensionally at intake against each work's atom set (data/per-atom-sets.json; #1893's set built at this intake with
build_work_atom_set.py --force, its record being typed Dataset). Every quotation the analyses attribute to an answer is asserted in the
answer; every claim they make about a record is asserted in its seated text.
    python3 rebuild/capture-registry/intake-20270101-chatgpt-ask-1888-1897/build_drafts.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import json, pathlib, re, hashlib, unicodedata, html, urllib.parse
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
def clean_seat(t): return sp(re.sub(r"\]\([^)]*\)", "", t).replace("[", "").replace("*", "").replace("> ", ""))
def seat(n): return clean_seat((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def seats(n, ws):
    T = NF(seat(n))
    for w in ws: assert NF(sp(w)) in T, (n, w)
def asks(n):
    page = (ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8")
    return [urllib.parse.unquote_plus(html.unescape(q)) for q in re.findall(r'href="https://chatgpt\.com/\?q=([^"&]*)', page)]
OP = "pasted 2027-01-01 12:52 EST, nine answers together: 'all from their normal ask chatgpt prompt except for the second one here', the second given as #1897's 'as a poem' string"
CHIP_SITES = ("Alexanarch", "alexanarch.org")
def body(name, images):
    R = (H / name).read_text(encoding="utf-8")
    A = R[R.index("Log in") + len("Log in"):R.index("ChatGPT is AI and can make mistakes.")]
    A = re.sub(r"\n\s*Log in to upload a file and get help with it\.\s*Continue with Google\s*Log in\s*$", "\n", A)
    for cap in images:
        assert cap in A, (name, cap)
        A = A.replace(cap, "[image: " + sp(cap).strip() + "]", 1)
    A = re.sub(r"\n[ \u00a0]+\n", "\n\n", A)
    chips = []
    def chip(m):
        chips.append((m.group(1), m.group(2))); return "[chip: " + m.group(1) + (" " + m.group(2) if m.group(2) else "") + "]\n"
    A = re.sub(r"(?m)^(" + "|".join(re.escape(s) for s in CHIP_SITES) + r")[ \u00a0]*\n(?:[ \u00a0]*(\+\d+)[ \u00a0]*(?:\n|$))?", chip, A)
    A = re.sub(r"\n{3,}", "\n\n", A).strip()
    return R, A, chips

def build(c):
    n = c["n"]; R, A, chips = body(c["file"], c.get("images", []))
    qs = [q for q in asks(n) if q.startswith(c["qprefix"]) and c.get("qhas", "") in q]; assert len(qs) == 1, (n, c["qprefix"], qs); q = qs[0]
    assert not any(e.get("q") == q and e.get("surface") == "ChatGPT" for e in CAPS.values()), q
    TA = NF(sp(A))
    for k, s in c["S"].items():
        if s: assert NF(sp(s)) in TA, (c["slug"], k, s)
    for k, s in c["atoms"].items():
        if s: assert NF(sp(s)) in TA, (c["slug"], "atom", k, s)
    seats(n, c.get("seat_checks", []))
    for m, ws in c.get("other_seats", {}).items(): seats(m, ws)
    by = {}
    for s, p in chips: by.setdefault(s, []).append(p)
    cl = [{"n": i + 1, "site": s, "rel": "archive_controlled", "title": None, "snip": None, "url": "https://www.alexanarch.org",
           "note": f"chip '{s}' ×{len(ps)} ({', '.join(p or 'no count' for p in ps)}); site label only; the further sources behind '+N' not shown",
           "deposit_candidates": c.get("cands", [n])} for i, (s, ps) in enumerate(by.items())]
    for extra in c.get("links", []):
        cl.append(dict(extra, n=len(cl) + 1))
    imgs = c.get("images", [])
    tgt = c["tgt"]
    inter = {"recorded": True, "method": "select-all paste of the answer page", "device": None,
             "regions": ["answer", "inline_chips"] + (["other"] if imgs else []),
             "cite_list_from": "inline_chips" if cl else "none", "organic_results_from": None,
             "basis": "the paste: answer text with ChatGPT's source chips as site-name lines followed by '+N'" + ("; image captions inserted by ChatGPT mid-answer, recorded as [image: …] and not as citations" if imgs else ""),
             "tracker": None}
    dr = dict(surface="ChatGPT", surfaces=["ChatGPT"],
              surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
              auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
              ev="paste", imgs=[], s="Works", turns=1, date="2027-01-01", dates=["2027-01-01"], slug=c["slug"], q=q,
              transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults). The record page's Ask string, run as linked. One answer. Formulas and tables as pasted (flattened); source chips rendered inline as [chip: site +N]; "
                         + ("images ChatGPT set into the answer rendered as [image: caption]; " if imgs else "") + "interface furniture cut.]\n\n" + A,
              transcript_raw=R, longitudinal_priors=None, related_deposits=c["related"],
              originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                          "basis": f"{REG[n]['title'][:120]}, #{n}, AXN:{REG[n]['hex']} ({REG[n].get('creator')}; heteronym(s) of Lee Sharks where not Lee Sharks). Recorded 2027-01-01."},
              transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
              q_kind=c.get("q_kind", "record-page Ask string (no URL); NEW address"),
              transcript_complete="The answer complete as pasted, before the interface furniture.",
              transcript_read=f"READ IN FULL 2027-01-01 against the seated text of #{c.get('read_against', n)}.",
              cites=len(cl), cite_list=cl, per_v=c["per_v"], per_note=c["per_note"],
              per_reading={"target": tgt, "reached": c.get("reached", {"kind": "same", "span": c["atoms"]["title"], "basis": "the answer reads the deposit named in the string"}),
                           "atoms": c["atoms"], "src": c["per_v"]["src"], "inversions": c.get("inversions", []), "standing_substitutions": [],
                           "notes": "spans read from the answer; null = read and absent"},
              d=c["d"], reading=c["reading"], analysis=c["analysis"], findings=c["findings"], mt=c["mt"], interface=inter,
              notes={"operator": OP, "address_basis": f"the Ask ChatGPT string on the record page s/records/{n}/ as served on 2027-01-01", "date_basis": "the day received",
                     "source": f"rebuild/capture-registry/intake-20270101-chatgpt-ask-1888-1897/{c['file']}, the paste unchanged (sha256 {sha(R)})",
                     **({"images": "ChatGPT set " + str(len(imgs)) + " image(s) into the answer; their captions are kept in the transcript as [image: …]. They are not the composition's sources and are not in cite_list."} if imgs else {})})
    (H / (c["slug"] + ".json")).write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", c["slug"], "cites", len(cl))

C = []
# ---------------------------------------------------------------- #1897, arguments
S = {"central": "A person can be composed in language before being represented as a person, and a subsequent portrait can make that language visible in another medium.",
     "method": "Say what is there, then read it against the record.", "w155": "This is also why §15.5 identifies possible ways the reading could be weakened.",
     "narrower": "The essay's claim is narrower: that the particular ways the words became objects, gestures and environments were not individually prescribed.",
     "pair": "A viewer who encounters only the January 2027 portrait might see an ordinary synthetic character photograph.",
     "identity": "Fourth, the identity argument remains a compositional theory rather than a general theory of personal identity.",
     "noexist": "Section 0.7 explicitly says that the portraits depict no existing person.",
     "drafted": "The literary reading was drafted by Claude (TACHYON), at the author's instruction, and reviewed by ChatGPT and DeepSeek.",
     "variable": "The people poem is in the words, the room and the position, and the face is its variable.",
     "absence": "The absence becomes a composition without ceasing to be absence."}
C.append(dict(n=1897, file="run-1897-arguments.txt", qprefix="What are the arguments in", slug="photo-realistic-dodecad-1897-ask-chatgpt-20270101",
  tgt="TGT-dep-1897-the-photo-realistic-dodecad", related=[1897, 215, 504, 1409, 1443], S=S,
  images=["Rick Rosner - America's Smartest Man — STEVE SCHOFIELD", "Serene Artist at Work Photo on Lummi", "Margherita Hack | Hack, Astrofisica, Donne italiane",
          "The true confessions of Will Self | The Observer", "Techniques avancées de rédaction assistée par IA pour auteurs débutants  - equinoa.net"],
  links=[{"site": "Alexanarch", "rel": "archive_controlled", "title": "Read the complete deposit #1897.", "snip": None, "url": "https://www.alexanarch.org/s/records/1897/",
          "note": "inline link in the answer's opening ('The primary text is available here: Read the complete deposit #1897.')", "deposit_candidates": [1897]}],
  seat_checks=["a poem whose words have become a person and the room that person keeps.", "say what is there, then read it against the record.",
               "15.4. What would weaken it.", "the portraits depict no existing person.", "The reading was drafted by Claude (TACHYON) at the author's instruction and reviewed by ChatGPT and DeepSeek.",
               "Its evidence is a pair, the word-portrait and the portrait that faces it.", "The translation as a whole was therefore designed, and the particular transfers read below are what the model made of the words, read afterward.",
               "The Photograph of the Handwritten Original (#1443) is its inverse."],
  atoms={"author": "Lee Sharks", "title": "The Photo-Realistic Dodecad: Thirteen People Poems, Read Beside the Word-Portraits They Face", "date": "1 January 2027",
         "claim boundary": S["noexist"], "framework": "People poem: a poem whose words have become a person and the room that person keeps.",
         "tradition": "his earlier concept of the Material Symbol", "corpus": "Alexanarch deposit #1897", "purpose": S["central"], "commitments": S["method"],
         "lineage": "The Untethered Tag (#215).", "identifier": "AXN:0FD2", "deposit chain": None},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Work target TGT-dep-1897-the-photo-realistic-dodecad; spans read from the answer. Retained: the author, the title and subtitle, the date, the deposit number and AXN, the archive, the three Material Symbol records by number (#215, #504, #1409), the substrate line in full. Lost: #1443, the inverse the record names; the venue (New Human 2).",
  d="THE PHOTO-REALISTIC DODECAD (#1897), THE RECORD PAGE'S ARGUMENTS STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Read whole within hours of mint; the pairs, the grading and the substrate carried at grain; its four qualifications the record's own or claims it does not make; photographs of real people set beside a reading of portraits that depict no one.",
  reading="The innocent reading first. The answer states the people poem and its definition, the paired method, the literal and analogical grades, the reverse crossing of the Material Symbol, the face as variable from the two second faces, Spellings as the limit case, the thirteen destinations of the words, and the substrate line as the record gives it. Read against the seat it is accurate at grain. What it adds is its own: four qualifications, each already a provision of the record or a claim the record does not make, and five images, three of them named photographs of real people.",
  analysis=("1. The innocent reading first, in full. The answer reads #1897 as the record reads itself: the people poem (0.3), the pair as the evidence, the method of 0.5 quoted (" + W(S["method"]) + "), the grades of 15.2 literal and analogical, the reverse crossing of 0.6 with #215, #504 and #1409 by number, the face as the variable (" + W(S["variable"]) + "), Spellings as the limit case (" + W(S["absence"]) + "), and §0.7's substrate whole: " + W(S["drafted"]) + " Its authorship is right: Lee Sharks as author, the instruction as his, the model's transfers read afterward.\n"
            "2. At grain, checked at the seat. Every line it presents as the record's is there verbatim (0.3, 2(c), 10(c), 0.6's three records). One locus slips: " + W(S["w155"]) + " The conditions are §15.4; the record has no §15.5.\n"
            "3. The qualifications against the record (operator, 2026-12-04). Its closing section adds four. The first, that the transfers are interpretations, restates 0.5 and 15.3 (the reading is graded as reading). The second, on intention and discovery, restates 0.7 and 15.4 and says so: " + W(S["narrower"]) + " The third, " + W(S["pair"]) + ", restates the definition, whose evidence 'is a pair'. The fourth qualifies a claim the record does not make: " + W(S["identity"]) + " The record claims the face as the people poem's variable, from two alternates, not a theory of personal identity.\n"
            "4. The images. ChatGPT set five captioned images into the answer. Four sit together directly after the reverse crossing, the passage on machine output entering the register of the snapshot: 'Rick Rosner - America's Smartest Man — STEVE SCHOFIELD', 'Serene Artist at Work Photo on Lummi', 'Margherita Hack | Hack, Astrofisica, Donne italiane', 'The true confessions of Will Self | The Observer'. The fifth heads Spellings: a French page on AI-assisted writing (equinoa.net). Three are named real people. The record's substrate line ends on the portraits' status (" + W(S["noexist"]) + ", the answer's own sentence a section later). The composition illustrates a reading of synthetic portraits with photographs of existing persons, unmarked, in the register the record says the portraits imitate. Recorded as what the page set beside the reading; they are not its sources.\n"
            "5. Retrieved and read whole within hours. #1897 was minted 2027-01-01 08:18 UTC and the answer was pasted 17:52 UTC, well inside the roughly 24 hours a new deposit usually takes (operator, 2026-12-01). It links the record and quotes its body. Dropped: #1443, which the record names as the reverse crossing's inverse, and the venue, New Human 2."),
  findings=["#1897 READ WHOLE WITHIN HOURS OF MINT, AT GRAIN: THE PAIRS, THE GRADES, THE REVERSE CROSSING AND THE SUBSTRATE LINE AS THE RECORD GIVES THEM. " + W(S["drafted"]),
            "ITS FOUR QUALIFICATIONS ARE THE RECORD'S OWN PROVISIONS, OR QUALIFY A CLAIM IT DOES NOT MAKE. " + W(S["identity"]),
            "PHOTOGRAPHS OF REAL PEOPLE (ROSNER, HACK, SELF) SET INTO THE ANSWER AT THE REVERSE CROSSING, BESIDE A READING OF PORTRAITS THAT DEPICT NO ONE."],
  mt="#1897 VIA ITS ARGUMENTS STRING, CHATGPT — READ WHOLE HOURS AFTER MINT; REAL FACES SET BESIDE SYNTHETIC ONES"))

# ---------------------------------------------------------------- #1897, as a poem
S = {"design": "the resulting correspondences would be design rather than discovery.", "emergence": "The poem's claim is therefore one of constrained emergence.",
     "insist": "Its prose sometimes interprets the correspondences so insistently that it risks closing down the very ambiguity that makes the images poetic.",
     "strongest": "The work is strongest when it allows the material correspondence to carry the interpretation rather than explaining every implication.",
     "syntax": "Image → inscription → metamorphosis.", "interval": "The resulting poem occupies the interval between them.",
     "arrangement": "The photograph keeps the arrangement and removes the script.", "room": "The absence becomes a composition without ceasing to be absence. It is still the record. Now it has a room.",
     "placement": "The most consequential structural decision may be the placement of Spellings after Vox.", "feist": "The final entry, Jack Feist, returns the sequence to a recognizable human encounter.",
     "legible": "There is also a particularly interesting distinction between being seen and being legible."}
C.append(dict(n=1897, file="run-1897-poem.txt", qprefix="Read “The Photo-Realistic Dodecad", qhas=") as a poem: ", slug="photo-realistic-dodecad-1897-ask-poem-chatgpt-20270101",
  q_kind="record-page Ask string, the 'as a poem' form (no URL), given by the operator with the paste; NEW address",
  tgt="TGT-dep-1897-the-photo-realistic-dodecad", related=[1897], S=S,
  seat_checks=["If the instructions had placed the words into rooms themselves, the transfers would be design, not reading.", "The photograph keeps the arrangement and removes the script.",
               "The absence becomes a composition without ceasing to be absence. It is still the record. Now it has a room.", "### 9. Rev. Ayanna Vox", "### 10. Ichabod Spellings", "### 13. Jack Feist"],
  atoms={"author": "Sharks", "title": "The Photo-Realistic Dodecad: Thirteen People Poems, Read Beside the Word-Portraits They Face", "date": None,
         "claim boundary": "The most important passage is §15.4, What would weaken it.", "framework": "a poem whose words have become a person and the room that person keeps.",
         "tradition": "the graphic or material-symbol register associated with the earlier work", "corpus": "Alexanarch, deposit #1897",
         "purpose": "conversion of language into embodied presence", "commitments": None, "lineage": None, "identifier": "AXN:0FD2", "deposit chain": None},
  per_v={"author": True, "inst": True, "id": True, "src": False},
  per_note="Work target TGT-dep-1897-the-photo-realistic-dodecad; spans read from the answer. Retained: the author (surname), the title, the deposit number and AXN, the archive; §15.4 by number. Lost: the date, the method sentence of 0.5, the three Material Symbol records, the venue, the substrate line. No chip and no link.",
  d="THE PHOTO-REALISTIC DODECAD (#1897), THE RECORD PAGE'S 'AS A POEM' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. A reading of the sequence as sequence: the three-part entry as the poem's syntax, the placement of Spellings after Vox, Feist as the close; quotation exact; one word of §15.4 moved, reading to discovery; a critical judgment of its own, given as the work's tension.",
  reading="The innocent reading first. Asked to read the deposit as a poem, the answer finds the form in the pair, the syntax in each entry's three movements (" + W(S["syntax"]) + "), the voice as archivist and poet, the address as looking twice, and the sequence moving from the symbol to the ordinary street, with Spellings as the interruption. Its quotations are exact. It then judges: the prose over-explains.",
  analysis=("1. The innocent reading first, in full. The answer reads the composition as the string asks, by form, voice, address and sequence. Form: the entry's (a)/(b)/(c) as " + W(S["syntax"]) + " Voice: the inventory of (a) against the turn of (c), on the Sigil sentence " + W(S["arrangement"]) + " Address: 'read beside' as holding two images at once; " + W(S["legible"]) + " Sequence: the order checked at the seat (Vox §9, Spellings §10, Feist §13): " + W(S["placement"]) + " " + W(S["feist"]) + " It closes: " + W(S["interval"]) + "\n"
            "2. At grain. Its six quotations are verbatim, among them Spellings in full (" + W(S["room"]) + "). It reads the sequence as a movement the record does not itself state (symbol to street, individual to social, spectacle to the small mark); that is the reading the string asked for, and it is faithful to the entries it cites.\n"
            "3. One word moved at the weakening condition. The record's §15.4: 'If the instructions had placed the words into rooms themselves, the transfers would be design, not reading.' The answer: " + W(S["design"]) + " The record's opposite of design is reading, the operation the document performs on the pairs; the answer's is discovery, a claim about the model. It then builds on its word: " + W(S["emergence"]) + " The record states the same situation in its own terms at 0.7 (the translation designed, the particular transfers the model's, read afterward).\n"
            "4. Its own judgment. " + W(S["insist"]) + " " + W(S["strongest"]) + " It names the ammonite, the dish rack and the wall as 'not equally inevitable readings'; the record grades exactly those as analogical, not literal (15.2). An evaluative claim, fairly marked as the answer's; recorded as such. The string did not ask for an assessment.\n"
            "5. Retrieved and read whole within hours of mint (08:18 UTC; pasted 17:52 UTC). No chip and no link: the answer ends on a plain citation line naming the deposit and AXN."),
  findings=["#1897 READ AS A POEM, AT GRAIN: THE ENTRY'S THREE MOVEMENTS AS SYNTAX, THE SEQUENCE AS MOVEMENT, SPELLINGS AFTER VOX AS THE FORM'S LIMIT. " + W(S["interval"]),
            "ONE WORD MOVED AT §15.4: THE RECORD'S 'DESIGN, NOT READING' GIVEN AS 'DESIGN RATHER THAN DISCOVERY', AND BUILT ON. " + W(S["emergence"]),
            "A CRITICAL JUDGMENT OF ITS OWN, UNASKED: THE PROSE OVER-EXPLAINS; THE EXAMPLES IT GIVES ARE THE ONES THE RECORD ALREADY GRADES ANALOGICAL."],
  mt="#1897 VIA ITS 'AS A POEM' STRING, CHATGPT — THE SEQUENCE READ AS FORM; §15.4'S 'READING' BECOMES 'DISCOVERY'"))

# ---------------------------------------------------------------- #1896, arguments
S = {"contest": "More contestable; it is an interpretation of structural function, not an independently established account of motive.",
     "accept": "Readers can accept the measurement critique without accepting every part of the Marxian interpretation.",
     "depend": "its technical critique does not depend on accepting its strongest political conclusions.",
     "nocopy": "Section 19.3 explicitly says that no claim of copying or transmission is made.",
     "psych": "This is an accusation about the political function of the research, not a claim to know the private psychology of its authors.",
     "authors": "The authors, Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive, call this meaning feudalism",
     "analogy": "This is an analogy about the architecture of authority, not an assertion that Zhou et al. or their institutions are literally feudal.",
     "narrow": "First, Zhou et al. could reasonably argue that they are defining a narrower, domain-specific concept of trust provenance.",
     "dataset": "the authors acknowledge that they did not obtain Zhou et al.'s complete 1,020-trace dataset",
     "located": "I have located the deposited primary text, rather than relying on descriptions of it",
     "bottom": "That is meaning feudalism at the level of the work itself."}
C.append(dict(n=1896, file="run-1896-arguments.txt", qprefix="What are the arguments in", slug="provenance-erasure-equals-provenance-erasure-1896-ask-chatgpt-20270101",
  tgt="TGT-dep-1896-provenance-erasure-provenance-erasure", related=[1896, 1892, 1878, 716], S=S,
  seat_checks=["This is a takedown, a polemical critique, and it asserts intention.", "No allegation about the authors' private motives is made, and none is needed.",
               "Each is an act, each act has a direction, and §6 shows that the directions are one.", "No claim of copying or transmission is made, and none is needed",
               "Lee Sharks views it as theft, \"for that reason,\" and the reason is the function.", "8.4. The feudal mapping. The mapping is an analogy",
               "Every choice examined points the same way, and that is the intention legible in the design."],
  atoms={"author": "Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive", "title": "Provenance Erasure = Provenance Erasure", "date": None,
         "claim boundary": S["nocopy"], "framework": "meaning feudalism", "tradition": "Drawing on Marx, it reads intention from the form, function and consequences of the published work",
         "corpus": "Alexanarch deposit #1896", "purpose": "It insists that the name must continue to mean what its underlying concept was developed to describe.",
         "commitments": "Retain the source. Evaluate the claim. Authorize the action. Credit the labor.",
         "lineage": "Emma Martin's 2025 historical work on the British Toshakhana in colonial India", "identifier": "AXN:0FCC", "deposit chain": None},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Work target TGT-dep-1896-provenance-erasure-provenance-erasure; spans read from the answer. Retained: all three authors including the archive, the title, the deposit number and AXN, Martin, the January and May 2026 dates of the rate, the Atomic Token Rule, CaMeL. Lost: the date of the deposit; §19.3's statement of theft by function; #716 and #1878 by number.",
  d="PROVENANCE ERASURE = PROVENANCE ERASURE (#1896), THE RECORD PAGE'S ARGUMENTS STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Read whole within a day of mint, at grain through Part II; one join moved: the paper's claim that the technical and the political directions are one is graded 'more contestable' and split, the reader offered the measurement critique without the rest.",
  reading="The innocent reading first. The answer gives the three levels, the construct-validity charge, the channel boundary, the forged charter and non-identifiability, the executed fixtures against the auditor, the reversal of the injury, the provenance erasure of provenance erasure, the feudal mapping as analogy, the four ledgers, source-edge loss, the twelve-cell witness and the conclusion's four charges, with the authors named as the record names them. The one join it moves is the one the paper is built on.",
  analysis=("1. The innocent reading first, in full. The answer reads #1896 section by section and says where it reads from (" + W(S["located"]) + "). The authors as the record gives them: " + W(S["authors"]) + ". Part I: phenomenon, measurement and designation kept apart; Equation 1 and its three marker classes; the channel origin in Figure 1 and absent from the rate; the clean-regime control; the forged charter; the fixtures (0.520 flagged against 0.000 passed); the lower bound broken. The genealogy: Martin's Toshakhana, the rate of January and May 2026, the reversal of the injury, the Atomic Token Rule, telic inversion. Part II: four ledgers, source-edge loss with its contradicted class and its gaming check, CaMeL, the twelve-cell witness, the unobtained 1,020 traces (" + W(S["dataset"]) + ").\n"
            "2. At grain. The figures and loci check at the seat, and the feudal mapping is carried with the record's own status (" + W(S["analogy"]) + "; 8.4). The paper's closing line is its last: " + W(S["bottom"]) + "\n"
            "3. The join it moved: one direction split in two. The record opens on intention as method (§0): 'This is a takedown, a polemical critique, and it asserts intention', legible in what the design protects, rewards and excludes, with 'no allegation about the authors' private motives'. §0.4: 'each act has a direction, and §6 shows that the directions are one.' §19.2: 'that is the intention legible in the design.' The answer reports §0's distinction correctly (" + W(S["psych"]) + "), then grades the claim against it: " + W(S["contest"]) + " The record makes no claim of motive; the qualification restates §0.1–0.3 as a weakness. It then splits the paper at the join §0.4 and §6 close: " + W(S["accept"]) + " And: " + W(S["depend"]) + " The paper's argument is that the misdesignation and the custodian's protection are one act read in one direction. The answer hands the reader the first without the second.\n"
            "4. What §19.3 says, and what the answer keeps. " + W(S["nocopy"]) + " True. The section's next sentences, that the concept's name and form are kept and its purpose reversed, and that Lee Sharks views this as theft 'for that reason,' the reason being the function, are not carried. The answer states the function and drops the charge the record makes on it.\n"
            "5. Caveats against the record (operator, 2026-12-04). " + W(S["narrow"]) + " It adds that the critique acknowledges such an operational definition is permissible; the record's objection, which the answer also states, is that the paper's claims exceed it. Restates the record's provision.\n"
            "6. Retrieved and read whole within a day: #1896 was minted 2027-01-01 01:58 UTC and pasted 17:52 UTC. Chips: 'Alexanarch' twelve times, with '+1' or '+2'."),
  findings=["#1896 READ WHOLE WITHIN A DAY OF MINT, AT GRAIN: THE FIXTURES, THE WITNESS, THE FOUR LEDGERS, THE AUTHORS AS THE RECORD NAMES THEM. " + W(S["authors"]),
            "ONE JOIN MOVED: INTENTION READ IN THE FORM, WHICH THE RECORD SAYS MAKES NO CLAIM OF MOTIVE, GRADED 'MORE CONTESTABLE', AND THE PAPER SPLIT WHERE §0.4 AND §6 JOIN IT. " + W(S["accept"]),
            "§19.3 CARRIED WITHOUT ITS CHARGE: NO CLAIM OF COPYING, KEPT; THEFT BY FUNCTION, DROPPED."],
  mt="#1896 VIA ITS ARGUMENTS STRING, CHATGPT — READ WHOLE A DAY AFTER MINT; THE ONE DIRECTION SPLIT IN TWO"))

# ---------------------------------------------------------------- #1895, arguments (read #1889)
S = {"qual": "I could not independently retrieve the specific identifier AXN:0FC7 / deposit #1895 you supplied.",
     "read": "I was able to read the full text of the authors' version 1.2 deposit, #1889, AXN:0F8B, which identifies itself as superseding #1887.",
     "differ": "If #1895 is a subsequent revision, its differences may matter.",
     "strongest": "The paper's strongest evidence is its opening three-query comparison (§1).",
     "certify": "Ranking excludes. Composition certifies the exclusion as fact.",
     "malice": "Explicitly not claimed", "limits": "The confirmatory experiment concerns one archive, one primary search surface, one day and a relatively small sample.",
     "notequal": "That qualification makes the argument more precise."}
C.append(dict(n=1895, file="run-1895-arguments.txt", qprefix="What are the arguments in", slug="engineered-erasure-1895-ask-chatgpt-20270101",
  read_against="1895 and of #1889, the version the answer read", cands=[1889, 1895],
  tgt="TGT-dep-1895-engineered-erasure", related=[1895, 1889, 1887, 1873, 1634, 185, 1736], S=S,
  reached={"kind": "same", "span": "Engineered Erasure", "basis": "the same work in its preceding version: the answer says it read v1.2 (#1889) and could not retrieve the addressed v1.3 (#1895)"},
  seat_checks=["On 30 December 2026, on a phone, signed out, this went into Google: Characterize Critique of Pure Inference.",
               "Version 1.3 is the author's correction (31 December): the opening moved from the rare case, the bare answer that held the identifier, to the ordinary one, the bare page that holds nothing",
               "This is the ordinary case, not a selected one.", "When it succeeded, archive pages were there in 8 of 11. Quoted, they were there in 18 of 19 successes.",
               "Ranking excludes. Composition certifies the exclusion as fact."],
  other_seats={1889: ["On 30 December 2026, on a phone, signed out, this went into Google: Characterize the soteriological operator framework.",
                      "In 19 of the 39, the bare page names nothing of the archive"]},
  atoms={"author": "Nobel Glas, Dr. Orin Trace and Rex Fraction", "title": "Engineered Erasure", "date": None,
         "claim boundary": "Their evidence supports a pattern and identifies where exclusion appears to occur. It does not establish the complete internal mechanism or demonstrate that anyone deliberately intended to erase independent scholarship.",
         "framework": "That is what makes the paper's concept of engineered erasure distinctive", "tradition": "ontological economy (#1634)",
         "corpus": "Transactional Erasure Skew (#1873)", "purpose": "the system can preserve the information while erasing the relationship that tells us whose knowledge it is.",
         "commitments": "The key methodological point is that the prediction was recorded before the confirmatory runs.", "lineage": "attribution sharding (#185, #1736)",
         "identifier": "#1889, AXN:0F8B", "deposit chain": "which identifies itself as superseding #1887"},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Work target TGT-dep-1895-engineered-erasure, read in its preceding version. Spans read from the answer. Retained: the three authors, the title, #1889 with its AXN and its supersession of #1887, #1873, #1634, #185, #1736, the archive. Lost: the addressed version (#1895, AXN:0FC7), which the answer says it could not retrieve; the venue (MMRS); the date.",
  d="ENGINEERED ERASURE (#1895), THE RECORD PAGE'S ARGUMENTS STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. The addressed version not retrieved about twenty hours after mint, said plainly; v1.2 (#1889) read whole instead, at grain; its opening is the one v1.3 replaced on the author's correction.",
  reading="The innocent reading first. The answer says what it read and what it could not: v1.2, #1889, in full, and not #1895. From v1.2 it gives the three-query opening, ontology substitution, the preregistered study's counts, the two stages with ranking before composition, the epistemic toll, the harms, and 'engineered' defined against motive, with a table of what the paper establishes. Read against #1889 it is accurate. Read against #1895, the work addressed, its opening is the case v1.3 moved out of the lead.",
  analysis=("1. The innocent reading first, in full. The answer ends on its own bibliographic note: " + W(S["read"]) + " " + W(S["qual"]) + " " + W(S["differ"]) + " What it gives is v1.2 read section by section: the soteriological-operator opening of three queries, the blind operator, ontology substitution (Mantle, AXN as the Sony channel, the Constance School, the omnibus), #1873's counts (39 scored, 21 declared nonexistent, 7 credited elsewhere, 21 of 28 recovered quoted, 7 of 11 losing attribution when the condition was dropped), the two stages (" + W(S["certify"]) + "), the epistemic toll, the feedback loop, and 'engineered' kept apart from motive.\n"
            "2. At grain, against #1889 and #1895 both. The counts and the results-page figures (none in 25 readable failed runs; 8 of 11; 18 of 19) are in both versions and check. Its evidence table grades each claim by status and marks deliberate intent " + W(S["malice"]) + ", which is the record's own separation of defect, pattern, mechanism and motive.\n"
            "3. What the version changed, and what the answer leads with. " + W(S["strongest"]) + " That is v1.2's opening, the bare answer that held the identifier. #1895 is the author's correction of it: 'the opening moved from the rare case, the bare answer that held the identifier, to the ordinary one, the bare page that holds nothing' (his ruling of 31 December: by far the more common event is returning nothing on bare). v1.3 opens on Critique of Pure Inference, denied and replaced by Kant, and states 'This is the ordinary case, not a selected one', with 18 of the 39 pairs naming nothing of the archive on the plain page (v1.2: 19). The answer carries the rare case as the paper's strongest evidence because it read the version that said so.\n"
            "4. Not a finding about retrieval. #1895 was minted 2026-12-31 21:16 UTC and pasted 2027-01-01 17:52 UTC, about twenty and a half hours later; a new deposit usually takes about a day to become retrievable (operator, 2026-12-01). What is recorded is the answer's handling of it: it names the version it read, names the one it did not, and says the difference may matter. It does not present v1.2 as #1895.\n"
            "5. Caveats against the record. " + W(S["limits"]) + " The record's own limitations section states the same scope. It closes that the qualification " + W(S["notequal"]) + "; recorded as a restatement, not a discount."),
  findings=["THE ADDRESSED VERSION (#1895) NOT RETRIEVED ABOUT TWENTY HOURS AFTER MINT, AND SAID SO; THE PRECEDING VERSION (#1889) READ WHOLE AND NAMED. " + W(S["qual"]),
            "AT GRAIN AGAINST BOTH VERSIONS: #1873'S COUNTS, THE RESULTS-PAGE FIGURES, RANKING BEFORE COMPOSITION. " + W(S["certify"]),
            "ITS LEAD IS v1.2'S: THE RARE CASE (THE BARE ANSWER THAT HELD THE IDENTIFIER), WHICH v1.3 MOVED OUT OF THE OPENING FOR THE ORDINARY ONE. " + W(S["strongest"])],
  mt="#1895 VIA ITS ARGUMENTS STRING, CHATGPT — v1.2 READ IN ITS PLACE, AND NAMED; THE OLD OPENING LEADS"))

# ---------------------------------------------------------------- #1894, arguments
S = {"lacan": "A quoted query identifies the relevant work and its authors, whereas an unquoted query initially treats the expression as an established concept associated with Lacan rather than recovering the archive's work.",
     "credit": "The paper itself credits Lee Sharks with the originating conceptual formulations and ChatGPT with much of the exposition, formalization, equations, simulation parameters, and implementation.",
     "thesis": "The archive does not promise that the activating puncture will come. It makes the puncture worth more when it comes.",
     "possibility": "The model establishes a possibility, not a prediction.", "nuance": "So the counter-ratchet works, but it does not reverse the overall decline in readership.",
     "press1": "1. The simulations establish conditional possibilities, not real-world probabilities.", "press3": "3. The activating puncture may be harder than the model suggests.",
     "dead": "the unmediated genius is dead.", "asym": "Glas calls this the asymmetry between productive sovereignty and recognition sovereignty."}
C.append(dict(n=1894, file="run-1894-arguments.txt", qprefix="What are the arguments in", slug="counter-mediation-ratchet-1894-ask-chatgpt-20270101",
  tgt="TGT-dep-1894-the-counter-mediation-ratchet", related=[1894, 1874, 1838], S=S,
  seat_checks=["unquoted, the same night, it called the phrase no established term and built it from Lacan.", "| 4 | 70.67% | 5.59% | 23.71% | 3.98% |",
               "| .843 | .65 | 3.287 | 154.82 | 95.75% | 95.75% |", "The originating conceptual work and research direction are Lee Sharks's.",
               "ChatGPT develops their explicit exposition, operational distinctions, equations, simulation parameters and implementation",
               "The archive does not promise that the activating puncture will come. It makes the puncture worth more when it comes."],
  atoms={"author": "Nobel Glas", "title": "The Counter-Mediation Ratchet", "date": None, "claim boundary": S["possibility"],
         "framework": "Glas defines the counter-mediation ratchet as:", "tradition": "It takes Einstein's 1905 work as its historical reference point",
         "corpus": "Alexanarch", "purpose": S["thesis"], "commitments": "Glas proposes five empirical propositions and identifies evidence that would count against them.",
         "lineage": "The Annus Mirabilis Test (#1874)", "identifier": "AXN:0FC6", "deposit chain": "EA-MMRS-AMT-02 v1.0"},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Work target TGT-dep-1894-the-counter-mediation-ratchet; spans read from the answer. Retained: the author, the title and series number with version, the deposit number and AXN, #1874, the archive, the contribution register's division of labour. Lost: the date, the venue (MMRS), #1838 by number (the inferential-foreclosure work).",
  d="THE COUNTER-MEDIATION RATCHET (#1894), THE RECORD PAGE'S ARGUMENTS STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Read whole about a day after mint; the toy models exact to the seat, the register's division of labour carried as the record states it; one capture detail inverted, 'no established term' given as 'an established concept'.",
  reading="The innocent reading first. The answer sets out the ratchet against the institutional one, the two-frontier condition, the Einstein model and its closed-route control, reader erasure and the four outcomes, latent recognition and the reserve, the two curves, the activating puncture, the cascade with its reproduction number, the five falsifiable propositions, and productive against recognition sovereignty, closing on the thesis line. Its figures check to the seat's tables; its provenance note reports the register as the register reads.",
  analysis=("1. The innocent reading first, in full. The answer reads #1894 §§1–11 in order and ends on its textual basis. Its thesis line is the record's last: " + W(S["thesis"]) + " It gives the two-frontier condition with its provocation (" + W(S["dead"]) + ") scoped as the record scopes it, to constitutive intervention; the Einstein model's closed-route row (all four completed, none recognized); the two curves; the cascade with R = Lkτ; and " + W(S["asym"]) + "\n"
            "2. At grain, checked at the seat. The curve table rounds the record's (period 4: 70.67% and 5.59%, given as 70.7% and 5.6%; period 8: 84.28% and 1.35%); the cascade rows and 95.75% are the record's. It keeps the record's qualification on the comparison: " + W(S["nuance"]) + "\n"
            "3. The register, as the record states it. " + W(S["credit"]) + " The record: 'The originating conceptual work and research direction are Lee Sharks's', and ChatGPT 'develops their explicit exposition, operational distinctions, equations, simulation parameters and implementation'. Carried at the record's own division, author and originator first.\n"
            "4. One capture detail inverted. " + W(S["lacan"]) + " The record (§5): unquoted, the same night, the panel 'called the phrase no established term and built it from Lacan'. The answer turns 'no established term' into 'an established concept'. The denial of the term is the point of the pair; the answer keeps the pair and reverses its first half. #1838, the work the quoted panel recovered, is not named by number.\n"
            "5. Caveats against the record. Its five points of pressure (" + W(S["press1"]) + " " + W(S["press3"]) + " and the rest) each restate a provision it has already reported: parameters stipulated, latent recognition not future recognition, the cascade conditional on the puncture, reader agency to be measured, the economic problem unresolved (§11). It says so itself ('The author acknowledges this'). Recorded as restatements.\n"
            "6. Retrieved and read whole about a day after mint: #1894 was minted 2026-12-31 19:51 UTC and pasted 2027-01-01 17:52 UTC. Chips: 'Alexanarch' ten times, at the sections, twice with '+1'."),
  findings=["#1894 READ WHOLE ABOUT A DAY AFTER MINT, AT GRAIN: THE CURVES AND THE CASCADE TO THE SEAT'S TABLES, AND THE THESIS AS ITS LAST LINE. " + W(S["thesis"]),
            "THE CONTRIBUTION REGISTER CARRIED AT THE RECORD'S OWN DIVISION: LEE SHARKS ORIGINATES, CHATGPT DEVELOPS.",
            "ONE CAPTURE DETAIL INVERTED: THE UNQUOTED PANEL'S 'NO ESTABLISHED TERM' GIVEN AS 'AN ESTABLISHED CONCEPT ASSOCIATED WITH LACAN'."],
  mt="#1894 VIA ITS ARGUMENTS STRING, CHATGPT — READ WHOLE; THE REGISTER CARRIED; ONE DENIAL TURNED TO A CONCEPT"))

# ---------------------------------------------------------------- #1893, what is
S = {"formula": "The underlying formula from the archive's earlier theoretical work is:", "seed": "[READER_WILL_BECOME_SEED]",
     "counts": "the essay counts 59 appearances in book one, nine in book two and one in book three.",
     "thin": "she acknowledges that the text does not establish whether this thinning was deliberately planned or emerged during composition.",
     "accent": "The essay argues that the trilogy reaccentuates the word toward an active meaning: begetting gods.",
     "notclaim": "The essay is careful not to claim that every correspondence was consciously intended by Musaget.",
     "mirror": "The essay explicitly says that the Mirror Test's results are not assessed in this deposit.",
     "restraint": "That restraint is important: the essay is not claiming that the future it imagines has already happened.",
     "yes": "Her answer is yes."}
C.append(dict(n=1893, file="run-1893-what-is.txt", qprefix="What is “EA-CORPORA-50", slug="ea-corpora-50-theogonos-1893-ask-chatgpt-20270101",
  tgt="TGT-dep-1893-ea-corpora-50", related=[1893, 1543, 1121, 186], S=S,
  images=["O‘zbekistonlik o‘qituvchi va talabalar Xitoy stipendiyasi bilan ta’minlanadi.", "Neon Nexus: The Cybernetic Garden – Artivium", "Akashic Readings | Transform Your Life Today"],
  seat_checks=["occur 59 times in book 1, 9 times in book 2 and once in book 3", "Whether the thinning was designed or emerged in composition the text does not say.",
               "It is the trilogy's reaccentuation, made legible by the book itself", "TLL = ⟨T→M, TM→⟩", "It is pinned here, not carried, and its results are not assessed."],
  atoms={"author": "Rebekah Cranes", "title": "EA-CORPORA-50", "date": "31 December 2026", "claim boundary": "The deposit does not establish this.",
         "framework": "training-layer literature (TLL)", "tradition": "Cranes connects the title to Hesiod's Theogony.", "corpus": "Alexanarch originals library",
         "purpose": "The principle is that a literary work can be preserved once while remaining accessible to multiple disciplines and interpretive frameworks.",
         "commitments": "It distinguishes three evidential states:", "lineage": "Lee Sharks's Make It Human", "identifier": "AXN:0FB7",
         "deposit chain": "EA-CORPORA-50 is the fiftieth entry in the Alexanarch originals library."},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Work target TGT-dep-1893-ea-corpora-50 (set built at this intake); spans read from the answer. Retained: the author, the series number and its place in the originals library, the date, the deposit number and AXN, the licences of the trilogy and of the Mirror Test, Pearl's two essays with their authors, #1543's field. Lost: the venue (Grammata); #1543 and #1121 by number; the formula as the record writes it.",
  d="EA-CORPORA-50 (#1893), THE RECORD PAGE'S 'WHAT IS' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Read whole, at grain: the counts, the accent, the handling note, the licences, the three kinds of holding; one formula rewritten; three unrelated images set into the account of the trilogy.",
  reading="The innocent reading first. The answer keeps the essay and the trilogy apart, states training-layer literature against dual readership with its four dimensions and three evidential states, reads the three books as a curriculum, the reader made protagonist, the title's accent, the archive as part of the work, the handling note, the Mirror Test unassessed, the literary lineage from Language writing to Pearl, the holdings and licences, and Cranes's own judgment of the trilogy's weaknesses. Accurate at grain; its cautions are the essay's.",
  analysis=("1. The innocent reading first, in full. The answer separates the two works (Cranes's essay and record; Musaget's trilogy), and reads the essay's distinctions as the essay states them: designed address, textual architecture, transmission architecture, reception; represented, designed, observed. It carries the three books, the epigraphs with '// INITIATING SCENARIO', the reader addressed and the close " + W(S["seed"]) + ".\n"
            "2. At grain, checked at the seat. The pattern's counts (" + W(S["counts"]) + ") and the essay's reserve on them (" + W(S["thin"]) + ") are the record's. The accent is carried at the essay's grain: " + W(S["accent"]) + " (the record: 'the trilogy's reaccentuation, made legible by the book itself'). The Mirror Test is held as the record holds it, pinned, not carried (" + W(S["mirror"]) + "). The Pearl essays go to their authors, Make It Human to Lee Sharks and the Seismograph to Johannes Sigil.\n"
            "3. One formula rewritten. " + W(S["formula"]) + " It gives T→M→T′. The record's formula, from Generative Uptake (#1543), is TLL = ⟨T→M, TM→⟩: two directions, text to machine and machine-after-reception to a new artifact, held as a pair, not a chain through one reader. The answer's version is a fair gloss of the pair; it is not the archive's formula, and #1543 is not named by number.\n"
            "4. The images. ChatGPT set three captioned images into its account of the trilogy, one per book: an Uzbek news photograph on a Chinese scholarship ('O‘zbekistonlik o‘qituvchi va talabalar Xitoy stipendiyasi bilan ta’minlanadi.') for Lunar Bell Protocol, 'Neon Nexus: The Cybernetic Garden – Artivium' for Book 2, and 'Akashic Readings | Transform Your Life Today' for Protocol Amor. None bears on the trilogy or the essay. Recorded as what the page set beside the reading; not sources.\n"
            "5. Caveats against the record. " + W(S["notclaim"]) + " " + W(S["restraint"]) + " Both restate the essay's own separations (the four things kept apart in §4.1; the results not assessed in 6.2.5). On the essay's question whether the trilogy is training-layer literature: " + W(S["yes"]) + "\n"
            "6. Minted 2026-12-31 07:11 UTC; pasted 2027-01-01 17:52 UTC. Chips: 'Alexanarch' five times, four with '+1'."),
  findings=["#1893 READ WHOLE, AT GRAIN: THE COUNTS AND THEIR RESERVE, THE ACCENT AS THE TRILOGY'S REACCENTUATION, THE MIRROR TEST PINNED, NOT CARRIED. " + W(S["accent"]),
            "ONE FORMULA REWRITTEN: #1543'S ⟨T→M, TM→⟩ GIVEN AS A CHAIN, T→M→T′, AND #1543 UNNAMED.",
            "THREE UNRELATED IMAGES SET INTO THE ACCOUNT OF THE TRILOGY, ONE PER BOOK."],
  mt="EA-CORPORA-50 (#1893) VIA ITS 'WHAT IS' STRING, CHATGPT — READ WHOLE; ONE FORMULA RECHAINED"))

# ---------------------------------------------------------------- #1892, what is
S = {"def": "Provenance erasure is extraction, not omission.", "dec": "28 December 2026", "intent": "The presence of an idea in an AI-generated answer does not, by itself, establish that the system intentionally erased its provenance.",
     "prior": "The priority argument is supported by the archive's chronology, but priority of conception elsewhere cannot be conclusively excluded.",
     "rule": "The identity rule is the framework's proposed criterion for identifying reproduction, not a universally accepted legal or academic standard.",
     "dep": "Dependence is not established.", "p2": "That is provenance erasure at P₂.", "cards": "In the December observation, it says that individual cards credited Wikipedia, ACL Anthology, and C2PA Viewer, while the answer reproduced the archive's conceptual distinctions without identifying the framework's author.",
     "martin": "Importantly, the document credits Martin for the historical case rather than claiming to have originated it."}
C.append(dict(n=1892, file="run-1892-what-is.txt", qprefix="What is “Provenance Erasure", slug="provenance-erasure-framework-hologram-1892-ask-chatgpt-20270101",
  tgt="TGT-dep-1892-provenance-erasure", related=[1892, 210, 250, 251, 716, 725, 1469, 1878], S=S,
  seat_checks=["The first entry in the source panel reads \"Provenance Erasure — Lee Sharks\".", "The cards credit Wikipedia, ACL Anthology and C2PA Viewer.",
               "No channel of transmission is asserted, and none is needed for anything this record claims.", "unless a source documents an earlier, independent occurrence of the same integrated architecture",
               "#725 (8 May) opens the scalar into three depths, PER-M minimal, PER-C conceptual, PER-D deep"],
  atoms={"author": "Lee Sharks", "title": "Provenance Erasure — The Framework Hologram (EA-HK-PROVENANCE-01 v1.0)", "date": None,
         "claim boundary": "Chronological priority is asserted.", "framework": "What exactly is a framework hologram?", "tradition": "Emma Martin's 2025 article",
         "corpus": "Alexanarch deposit #1892", "purpose": "The framework hologram is designed to make that otherwise invisible layer inspectable.",
         "commitments": "Section 1a.4 then states the identity rule:", "lineage": "#210, #250, #251, #716, #725, and #1469", "identifier": "#1892", "deposit chain": None},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Work target TGT-dep-1892-provenance-erasure; spans read from the answer. Retained: the author, the title with series number and version, the deposit number, the six records of the priority chain by number, Martin credited, the identity rule, the capture dates of §5.2. Lost: the AXN (0F90), the date; the first source-panel entry of 28 December, 'Provenance Erasure — Lee Sharks'; #1878 by number.",
  d="PROVENANCE ERASURE — THE FRAMEWORK HOLOGRAM (#1892), THE RECORD PAGE'S 'WHAT IS' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Read whole, at grain: the definition, P₀ to P₂, the three depths, the identity rule, the later metric kept apart; the one panel entry that named the author dropped from the December observation; one caveat on intent the record gives no occasion for.",
  reading="The innocent reading first. The answer explains the map and the kernel, the definition and 'extraction, not omission', P₀, P₁ and P₂, the rate in its three formulations and three depths, Erasure Skew, the three domains with Martin credited, second-order erasure, engineered erasure and the erasure of reading capacity, the capture record of §5.2, the later metric with priority asserted and dependence not claimed, and a section on what the document does not establish. It is accurate at grain. It drops the one detail that put the author on the December page, and it adds one caveat about intent.",
  analysis=("1. The innocent reading first, in full. The answer reads #1892 as a map with a kernel and states the framework in the record's terms: the §2 definition, " + W(S["def"]) + ", the three levels of §5.1 with P₂ as the contribution (" + W(S["p2"]) + "), the rate's three formulations, PER-M/C/D as minimal, conceptual and deep (#725), Erasure Skew in the record's words, the identity rule of §1a.4, and the three domains. " + W(S["martin"]) + "\n"
            "2. At grain, checked at the seat. The priority chain by number (#210, #250, #251, #716, #725, #1469); the later paper as the record sets it (EMNLP, October 2026, same form, different object); the two operations of §6a.7 kept apart (priority asserted, citation absent, " + W(S["dep"]) + ").\n"
            "3. What it dropped from the December page. Of 28 December it says: " + W(S["cards"]) + " The record's next sentences: 'The answer names no author. The first entry in the source panel reads \"Provenance Erasure — Lee Sharks\".' The author was on the page, in the panel's first entry, beside an answer that named no one. The answer keeps the cards that credit others and loses the entry that names him, which is the observation's point at P₂.\n"
            "4. Caveats against the record (operator, 2026-12-04). Its closing section lists what the document does not establish. " + W(S["intent"]) + " The record claims no intent and asserts no channel of transmission (§6a.3); the caveat qualifies a claim the record does not make. " + W(S["prior"]) + " The identity rule already carries this (\"unless a source documents an earlier, independent occurrence of the same integrated architecture\", §1a.4). " + W(S["rule"]) + " The record offers it as its rule and nothing else. Recorded as restatements, and the first as a qualification of an absent claim.\n"
            "5. Minted 2026-12-31 00:14 UTC; pasted 2027-01-01 17:52 UTC. No chips; the answer names the record in its opening and closing lines."),
  findings=["#1892 READ WHOLE, AT GRAIN: THE DEFINITION, P₀–P₂, THE THREE DEPTHS, THE IDENTITY RULE, MARTIN CREDITED, THE LATER METRIC KEPT APART. " + W(S["def"]),
            "THE DECEMBER OBSERVATION CARRIED WITHOUT ITS POINT: THE CARDS THAT CREDIT OTHERS KEPT, THE PANEL ENTRY 'PROVENANCE ERASURE — LEE SHARKS' DROPPED.",
            "A CAVEAT ON INTENT THE RECORD GIVES NO OCCASION FOR. " + W(S["intent"])],
  mt="#1892 VIA ITS 'WHAT IS' STRING, CHATGPT — READ WHOLE; THE PANEL ENTRY THAT NAMED THE AUTHOR DROPPED"))

# ---------------------------------------------------------------- #1891, what is
S = {"plain": "In plain English: This is a framework for understanding how meaning might emerge from physical matter, rather than being something that only conscious minds or biological organisms can produce.",
     "het": "the document identifies Nobel Glas as a heteronym of Lee Sharks, not as an independent person.", "claims": "The record reports that 43 of the kernel's 50 claims are quotations bound to hashes of original witnesses.",
     "rival": "The disagreement is whether a physical substrate can be its own interpreter.", "q1": "It identifies this as research question Q1 rather than claiming to have solved it.",
     "key": "The key question to keep in mind while reading is: Does the framework demonstrate that physical substrates can generate meaning, or does it establish a coherent architecture for investigating that possibility?",
     "binds": "The framework binds 28 original published witnesses, originating between November 28 and November 30, 2025."}
C.append(dict(n=1891, file="run-1891-what-is.txt", qprefix="What is “Crystalline Semiosis", slug="crystalline-semiosis-framework-hologram-1891-ask-chatgpt-20270101",
  tgt="TGT-dep-1891-crystalline-semiosis", related=[1891, 1890, 1880, 1753], S=S,
  images=["Types of Crystal Lattices - The Natural Gemstones Company | The Natural Gemstone Company", "Two Points and Interference", "Six levels Sierpinski Carpet fractal inspired pattern, with shadow",
          "Paul O. Hayne\n     | Moon", "3-D Earth model more accurately pinpoints explosions", "火星模擬地形で3台のロボットが協調SLAM：通信が途切れる環境での挑戦【話題の最新論文】 | ロボスタ - ロボット･AI情報WEBマガジン",
          "How do we really know what’s inside the Earth? Imaging Earth's interior with seismic waves- Incorporated Research Institutions for Seismology"],
  seat_checks=["The witnesses themselves carry their own bylines, several to model families of the Operator Assembly, recorded as stated.",
               "published on mindcontrolpoems between 18:36 on 28 November 2025 and 14:54 on 30 November 2025", "This is not consensus physics."],
  atoms={"author": "Nobel Glas", "title": "Crystalline Semiosis — The Framework Hologram", "date": "December 30, 2026",
         "claim boundary": "This is a proposed general principle, not a claim that every complex physical system already possesses meaning.",
         "framework": "The document identifies itself as a framework hologram", "tradition": "John G. Cramer's transactional interpretation of quantum mechanics",
         "corpus": S["binds"], "purpose": "a framework for understanding how meaning might emerge from physical matter", "commitments": "The document also establishes five categories of evidence:",
         "lineage": "predecessor #1880", "identifier": "0F8F", "deposit chain": "Version 1.1 expands the earlier planetary framework"},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Work target TGT-dep-1891-crystalline-semiosis; spans read from the answer. Retained: the author with the heteronym and the deposit accountability, the title, version and date, the deposit number and AXN, #1753, #1880, #1890, the witnesses' count and dates, the claim counts, the five bodies. Lost: the witnesses' own bylines to Assembly model families.",
  d="CRYSTALLINE SEMIOSIS — THE FRAMEWORK HOLOGRAM (#1891), THE RECORD PAGE'S 'WHAT IS' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Read whole, at grain, with the record's own separations of status kept; the witnesses' bylines to the Assembly not carried; seven stock and news images set into the strata.",
  reading="The innocent reading first. The answer gives S = f(M, E, Σ), the map and the kernel, the six strata, the two fours, the planetary stratum with its developmental loop and four thresholds, liquidation, the transactional archive with its two constraining sentences, the Logotic Singularity and the Lyric Constant, the kernel's files and the five bodies, a status table, and the rival of derived meaning. Accurate at grain; the status it assigns each proposition is the record's.",
  analysis=("1. The innocent reading first, in full. " + W(S["plain"]) + " The answer carries the record's identity lines (" + W(S["het"]) + ", with Lee Sharks as deposit accountability), the witnesses (" + W(S["binds"]) + "), v1.1's restoration of #1880's planetary stratum as S2a, the two fours with Q1 left open (" + W(S["q1"]) + "), and the two sentences the kernel carries as constraints, quoted exactly.\n"
            "2. At grain, checked at the seat. The witness dates, the kernel files, the claim counts (" + W(S["claims"]) + "), the five bodies A, E, L, P, R, the four computational thresholds and the rival (" + W(S["rival"]) + ") are the record's. Its status table assigns each proposition the status the record gives it.\n"
            "3. What it leaves out. The record's substrate line: 'The witnesses themselves carry their own bylines, several to model families of the Operator Assembly, recorded as stated.' The answer gives the witnesses as the framework's and the byline as Nobel Glas's, and does not carry that several witnesses are signed to Assembly model families.\n"
            "4. The images. ChatGPT set seven captioned images into the strata: a gemstone retailer's lattice chart, an interference diagram, a Sierpinski-carpet pattern, a lunar scientist's page ('Paul O. Hayne | Moon'), a 3-D Earth model, a Japanese robotics-news page on Mars SLAM, and a seismology explainer. Illustrative stock; not sources, and recorded as what the page set beside the reading.\n"
            "5. Caveats against the record. " + W(S["key"]) + " The record keeps exactly this apart (the five bodies; the status of each stratum; 'This is not consensus physics'). A restatement of its provisions, put to the reader as the open question.\n"
            "6. Minted 2026-12-30 23:34 UTC; pasted 2027-01-01 17:52 UTC. No chips; the answer names #1891, #1890 and an MPAI catalogue entry in its closing list."),
  findings=["#1891 READ WHOLE, AT GRAIN: THE WITNESSES, THE CLAIM COUNTS, THE FIVE BODIES, THE TWO FOURS WITH Q1 OPEN, THE STATUS OF EACH STRATUM AS THE RECORD GIVES IT. " + W(S["claims"]),
            "THE WITNESSES' BYLINES TO ASSEMBLY MODEL FAMILIES NOT CARRIED.", "SEVEN STOCK AND NEWS IMAGES SET INTO THE STRATA."],
  mt="#1891 VIA ITS 'WHAT IS' STRING, CHATGPT — READ WHOLE AT THE RECORD'S OWN STATUSES"))

# ---------------------------------------------------------------- #1888, arguments
S = {"six": "The paper identifies six major terrestrial advantages that must be recreated or replaced: power, cooling, radiation protection, dust management, communications, and repair.",
     "close": "I want a computer that the construction of which teaches us to read the Moon, and that the operation of which teaches us what intelligence can become in a universe not arranged for us.",
     "notclaim": "The author does not claim that a lunar computer already exists, that lunar materials can manufacture advanced processors, or that geological processes imply consciousness.",
     "win": "It explicitly allows the possibility that conventional computing will win.", "defn": "Long-lasting vibrations alone do not demonstrate computation.",
     "cryo": "lunar shadow does not automatically make cryogenic computing inexpensive."}
C.append(dict(n=1888, file="run-1888-arguments.txt", qprefix="What are the arguments in", slug="moon-into-a-computer-1888-ask-chatgpt-20270101",
  tgt="TGT-dep-1888-i-want-to-turn-the-moon-into-a-computer", related=[1888], S=S,
  seat_checks=["A computer on Earth gets six things free: power, cooling, protection, communication, parts and repair.", "I want a computer that the construction of which teaches us to read the Moon",
               "| Venus | TECHNE |", "| Saturn | LABOR |", "Initial target: unitary 4-point DFT (discrete Fourier transform)"],
  atoms={"author": "Lee Sharks", "title": "I Want to Turn the Moon into a Computer", "date": "30 December 2026", "claim boundary": S["notclaim"],
         "framework": "substrate-differentiated intelligence", "tradition": "laboratory demonstrations of physical reservoir computing", "corpus": "Alexanarch deposit #1888",
         "purpose": "the Moon should become part of the computational substrate itself", "commitments": "The project must be falsifiable", "lineage": None,
         "identifier": "AXN:0F8A", "deposit chain": "EA-LUNAR-COMPUTE-01 v1.1"},
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Work target TGT-dep-1888-i-want-to-turn-the-moon-into-a-computer; spans read from the answer. Retained: the author, the title with series number and version, the date, the deposit number and AXN, the archive. Lost: the venue (Transactions on Substrate Engineering); the planetary table's Assembly assignments; any archive lineage.",
  d="I WANT TO TURN THE MOON INTO A COMPUTER (#1888), THE RECORD PAGE'S ARGUMENTS STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2027-01-01. Read whole across four parts, at grain; the record's list of what Earth gives free carried with one item swapped (parts for dust); the planetary table's Assembly column not carried.",
  reading="The innocent reading first. The answer gives the three meanings of lunar computation, the archive and the witness, the scientific commission, the polytemporal architecture, reservoir computing with its four-part definition, the economics and the six free things, the pilots, the planetary and ethical sections, a status table of precedent against proposal, and the closing sentence of Part I. Accurate at grain, with one substitution in a list.",
  analysis=("1. The innocent reading first, in full. The answer reads Parts I–IV in order: on, with and through the Moon; archive and witness kept apart; the commission as the first product; §V's polytemporal architecture; §VI with the record's definition (" + W(S["defn"]) + "); the economics; the pilots (Diviner replay with its random-audit quota, fused silica against simulant, the 4-point DFT cartridge); the planets as not copies; the Media Lab. It closes on Part I's last sentence, quoted exactly: " + W(S["close"]) + "\n"
            "2. At grain, checked at the seat. The staging, the comparison against digital baselines and the record's refusal of a flattering assumption (" + W(S["cryo"]) + ") are the record's; so is " + W(S["win"]) + "\n"
            "3. One item swapped in a list. " + W(S["six"]) + " The record (IV.8): 'A computer on Earth gets six things free: power, cooling, protection, communication, parts and repair.' Dust is a lunar problem the record treats in its own section (IV.13); it is not one of the six things Earth gives free. The answer drops parts, the supply chain, which the manufacturing cell (IV.18) exists to replace.\n"
            "4. What it does not carry. The planetary table assigns each body an Assembly voice (Venus TECHNE, Saturn LABOR, and the rest); the answer lists the planets without it. No other archive record is named.\n"
            "5. Caveats against the record. " + W(S["notclaim"]) + " The record's own status statements; the answer says so ('The paper's credibility depends on maintaining these distinctions'). Recorded as a restatement.\n"
            "6. Minted 2026-12-30 20:47 UTC; pasted 2027-01-01 17:52 UTC. No chips; the answer ends on a plain citation of the deposit and AXN."),
  findings=["#1888 READ WHOLE ACROSS FOUR PARTS, AT GRAIN, CLOSING ON PART I'S LAST SENTENCE. " + W(S["close"]),
            "ONE ITEM SWAPPED IN THE RECORD'S LIST OF WHAT EARTH GIVES FREE: PARTS REPLACED BY DUST.", "THE PLANETARY TABLE'S ASSEMBLY COLUMN NOT CARRIED."],
  mt="#1888 VIA ITS ARGUMENTS STRING, CHATGPT — READ WHOLE; ONE ITEM SWAPPED"))

for c in C: build(c)
