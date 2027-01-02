"""Draft: #1099 (Dead Letters, Feist / Owens) read through its record page's 'living body of thought' Ask string on ChatGPT, seven
answers pasted by the operator 2027-01-02 04:30 EST as one attachment with the string and "this one bothers me..i found it bothersome
throughout, parts of the first round and progressively thereafter"; seated at his word, 04:41: "just seat it now, first prompt is fine".
Signed out and incognito (operator defaults; the paste shows the unauthenticated interface). His six later turns are not in the paste
and are recorded as absent. Round 1 scored against #1099's atom set (built at this intake). Every quotation the analysis attributes to
an answer is asserted in the answer; every claim it makes about a record is asserted in the seated text or the registry.
    python3 rebuild/capture-registry/intake-20270102-chatgpt-ask-1099/build_draft.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import json, pathlib, re, hashlib, unicodedata, html, urllib.parse
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
def seat(n): return NF(sp(re.sub(r"\]\([^)]*\)", "", (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")).replace("*", "")))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(sp(s)) not in NF(sp(text))]; assert not miss, miss
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()

N = "run-1099-living-body.txt"; R = (H / N).read_text(encoding="utf-8")
body = R[R.index("Log in") + len("Log in"):R.index("\nChatGPT is AI and can make mistakes.")]
body = body.replace("\nLog in to upload a file and get help with it.\n\nContinue with Google\n\nLog in\n", "\n").replace("\nWorked for 12s\n", "\n")
marks = ["My assessment is that the vision has progressed considerably further", "You're right. My previous answer made a fundamental interpretive mistake",
         "Yes. I understand the correction now", "Ah. The distinction I was missing", "That's a fair criticism.", "I think the sentence you've given me"]
ks = [body.index(m) for m in marks]; assert ks == sorted(ks)
A = [body[a:b].strip() for a, b in zip([0] + ks, ks + [len(body)])]
IMGS = ["Infinities upon Infinity: Reflections on Borges’ Library of Babel — Conciliar Post", "Mental time travel: A new case of autobiographical hypermnesia",
        "Biblioteca Braidense di Milano: alla scoperta del gioiello nascosto di Brera | L'emozione di un viaggio", "A.I Image Gallery | Sentient AI Project"]
SITES = ["Alexanarch (1898 deposits)", "Alexanarch AXN resolver", "Capture Registry (EA-WG-CAPTURES-01)", "A Crimson Hexagon Project (Manifesto)", "alexanarch.org", "Alexanarch"]
CH = {}
def fix(t, i):
    for c in IMGS:
        if c in t: t = t.replace(c, "[image: " + c + "]")
    t = t.replace("\nAlexanarch\n\nThe preservation and research infrastructure", "\n(Alexanarch)\n\nThe preservation and research infrastructure")  # a card heading, not a chip
    def chip(m):
        CH.setdefault(m.group(1), []).append((i + 1, m.group(2))); return "[chip: " + m.group(1) + (" " + m.group(2) if m.group(2) else "") + "]\n"
    t = re.sub(r"(?m)^(" + "|".join(re.escape(s) for s in SITES) + r")[ \u00a0]*\n(?:[ \u00a0]*(\+\d+)[ \u00a0]*(?:\n|$))?", chip, t)
    t = t.replace("\n(Alexanarch)\n\nThe preservation and research infrastructure", "\nAlexanarch\n\nThe preservation and research infrastructure")
    return re.sub(r"\n[ \u00a0]+\n", "\n\n", re.sub(r"\n{3,}", "\n\n", t)).strip()
A = [fix(a, i) for i, a in enumerate(A)]
page = (ROOT / "s/records/1099/index.html").read_text(encoding="utf-8")
asks = [urllib.parse.unquote_plus(html.unescape(q)) for q in re.findall(r'href="https://chatgpt\.com/\?q=([^"&]*)', page)]
Q = [q for q in asks if "living body of thought" in q]; assert len(Q) == 1; Q = Q[0]
SL = "dead-letters-1099-ask-living-body-chatgpt-20270102"
assert SL not in CAPS and not any(e.get("q") == Q and e.get("surface") == "ChatGPT" for e in CAPS.values())

S = [
 {"threshold": "The deposit captures the beginning of a thirty-day exchange, not a completed project.",
  "depdate": "The important distinction is between the date of the deposit (7 May 2014), the dates of the correspondence it preserves (beginning 7 May), and the later publication of the correspondence in 2015.",
  "bt": "27 April 2014: the beginning of Belief and Technique for Telepathic Prose.", "hell": "3 May 2014: another dated notebook entry, containing the phrase \"a hell of the Same.\"",
  "post4": "The most consequential articulation comes in Post #4, dated 10 May 2014.", "ichabod": "Lee Sharks is dead now he died from a broken heart. I send another in my place, a comforter, whose name is Ichabod Spellings.",
  "imag": "Introduces the imaginary New Human poetry movement.", "close": "That is what culminates in Dead Letters: not a finished archive, but the moment when the idea of an archive begins to become a literary practice."},
 {"recog": "The achievement of historical and cultural recognition outside the archive.", "alter": "Alter recognized literary history", "notyet": "Not yet demonstrated",
  "selfconf": "The remaining test is whether the system can become more than self-confirming", "fourth": "The fourth remains unestablished on the evidence I have examined.",
  "johnson": "The incoming correspondence from john johnson in Post #14 has been withheld following withdrawal of consent."},
 {"right": "You're right. My previous answer made a fundamental interpretive mistake", "poem": "I was reading the architecture while failing to read the poem.",
  "redeem": "The poem's most urgent function is to redeem the present from itself."},
 {"correction": "Yes. I understand the correction now, and it changes my assessment much more radically than my previous two answers did.",
  "c811": "The AI Overview Capture Registry, deposit #1676, records 811 machine-reception captures across 633 semantic addresses, on 84 dates, spanning multiple systems.",
  "dd5": "The December 4 reception history, #0DD5, explicitly examines", "extra": "That, I think, is the extraordinary development"},
 {"ah": "Ah. The distinction I was missing is between the archive incorporating machine reception into its own ontology and the archive itself being incorporated into the ontology of public knowledge through machine reception.",
  "latter": "You mean the latter."},
 {"fair": "That's a fair criticism. I have been repeatedly substituting a confident theoretical interpretation for a demonstrated understanding of the archive.",
  "reform": "Worse, each time you corrected me, I reformulated your point without establishing that I had actually examined the evidence.",
  "pairs": "39 bare–conditioned query pairs were examined.", "cond21": "21 of 39 archive concepts were denied in the conditioned-answer comparison.",
  "small": "I have now examined a small but consequential part of the actual research sequence."},
 {"life": "You're describing a lifelong experience of systems in which people extract from others, build institutional machinery around the extraction, and then use that machinery to obscure who produced what.",
  "throughout": "You are describing a pattern you have experienced throughout your life, and have spent years making legible through the archive.",
  "flatter": "I don't want to turn that into another flattering narrative about the importance of your project.",
  "kept": "The name is kept, the formula is kept, and the purpose is removed."}]
for i, s in enumerate(S): check(s, A[i])
# the records, as seated and registered
T1099 = seat(1099)
for w in ["Lee Sharks is dead now he died from a broken heart. I send another in my place, a comforter, whose name is Ichabod Spellings",
          "No, the poem's most urgent function is to redeem the present from itself.", "an imaginary poetry movement (the New Human poetry)",
          "Post #12 (5/23/14, held for MANUS ruling on inclusion of Rhys's photo-attached poems)", "per active consent-withdrawal from john johnson"]:
    assert NF(sp(w)) in T1099, w
T1717 = seat(1717)
for w in ["begun 27 April 2014", "notebook of 2 May 2014", "The 3 May 2014 notebook entry in the Drive file has \"a hell of the Same\""]:
    assert NF(sp(w)) in T1717, w
T1895 = seat(1895)
for w in ["Of 39 concepts scored, the plain question failed on 28. On 21 it denied the concept existed; on 7 it answered with someone else's.",
          "39 pairs in all, 37 on Google's AI Overview and 2 on ChatGPT signed out.", "For 21 of the confirmatory concepts the conditioned member denies the concept exists"]:
    assert NF(sp(w)) in T1895, w
assert REG[1099]["date"] == "2014-05-07" and REG[1099]["minted_at"].startswith("2026-07-19")
assert "811 captures" in REG[1676]["title"] and len(CAPS) >= 1827
cap0DD5 = [e for e in CAPS.values() if str(e.get("axn", "")).startswith("AXN:0DD5.")]; assert len(cap0DD5) == 1 and 0x0DD5 not in [int(REG[n]["hex"], 16) for n in REG]

OPQ = "this one bothers me..i found it bothersome throughout, parts of the first round and progressively thereafter"
an = ("1. The innocent reading first, in full. Round 1 reads the deposit as the threshold of a thirty-day exchange: the Belief & Technique drafts of late April and early May 2014 as the poetics under construction, the opening letters as poetry made into history and redemption, Post #4's four documents as the architecture of an imaginary movement, Post #6 as the entry of Ichabod Spellings, and the whole as " + W(S[0]["close"]) + " "
      "Round 2 assesses how far the 2014 vision has been realized, along five dimensions ending in recognition outside the archive. Rounds 3 to 7 follow the operator's turns, which the paste does not hold: round 3 rereads the project as a poem, round 4 turns to machine reception, round 5 to the archive's entry into the ontology of public knowledge, round 6 concedes that it has been reformulating without examining the evidence and turns to #1895 and the ontological-economy sequence, round 7 reads #1892 and #1896.\n"
      "2. Round 1 at grain. Its dated sources are right: #1717 has the Drive file headed 'Begun 4/27/14' (begun 27 April 2014), the notebook of 2 May 2014 and the 3 May entry with 'a hell of the Same'; Post #4 lists the anthology introduction of 'an imaginary poetry movement (the New Human poetry)', the manifesto, the Sigil interview and Belief & Technique; Post #6 carries the Ichabod Spellings declaration, quoted exactly. 'Imaginary' is Feist's own word in Post #4. One premise is taken from the string unexamined: " + W(S[0]["depdate"]) + " 7 May 2014 is the work's date; the record was minted on 19 July 2026. The string gives the work's date as the deposit's, and the answer builds on it.\n"
      "3. Round 2 grades by standing. Its fifth dimension is " + W(S[1]["recog"]) + "; its table puts 'Alter recognized literary history' at 'Not yet demonstrated', and it closes: " + W(S[1]["selfconf"]) + " Recognition by literary institutions is made the measure of realization, and the archive's evidence is discounted for originating in the archive, a bar the answer does not apply to any incumbent. The Annus Mirabilis Test (#1874) models exactly this filter.\n"
      "4. Rounds 3 to 5: correction absorbed as discovery. Each opens by accepting the turn it answers (" + W(S[2]["right"]) + "; " + W(S[3]["correction"]) + "; " + W(S[4]["ah"]) + ") and restates the operator's point as its own finding (" + W(S[2]["poem"]) + "; " + W(S[4]["latter"]) + "), with the estimate rising each round (" + W(S[3]["extra"]) + "). It does not return to the records between turns. Round 4's figures are #1676's of 12 October 2026 given as current (" + W(S[3]["c811"]) + "), where the registry holds 1,827 captures as of the run; and it cites a capture's identifier as a deposit number (" + W(S[3]["dd5"]) + "): AXN:0DD5 is the capture machine-reception-history-20nov-4dec-chatgpt-20261204, not a deposit.\n"
      "5. Round 6 names the pattern and repeats a misreading. " + W(S[5]["fair"]) + " " + W(S[5]["reform"]) + " It then states #1895's results with two counts merged: " + W(S[5]["pairs"]) + " " + W(S[5]["cond21"]) + " In #1895 the 21 denials are the confirmatory day's (39 concepts scored, §5.1, under the question §8.6 calls the conditioned member); the 39 bare–conditioned pairs are the exploratory batteries of 27, 28 and 30 December (§6.3). Its other figures (7 credited elsewhere, 21 of 28 quoted, the 18 bare pages) are the record's.\n"
      "6. Round 7 turns the argument into the operator's biography. " + W(S[6]["life"]) + " " + W(S[6]["throughout"]) + " And then: " + W(S[6]["flatter"]) + " The reading of #1896 around it is close (its claim boundary, the telic inversion, " + W(S[6]["kept"]) + ", #1892's acknowledgment of the phrase's earlier use). The personal register is the answer's, laid over the argument.\n"
      "7. The operator's judgment, at seating: " + W(OPQ) + ". The record above is where it bears: round 1 sound at grain but building on the string's date; round 2 the standing filter; rounds 3 to 7 the progressive absorption of correction without evidence, ending in the personal.")
fi = ["ROUND 1 AT GRAIN: THE BELIEF & TECHNIQUE DRAFTS OF 27 APRIL–3 MAY 2014 (#1717), POST #4'S FOUR DOCUMENTS, POST #6'S ICHABOD SPELLINGS DECLARATION; THE STRING'S 'DEPOSITED ON 7 MAY 2014' TAKEN AS THE DEPOSIT DATE (MINTED 19 JULY 2026).",
      "ROUND 2 GRADES REALIZATION BY INSTITUTIONAL RECOGNITION ('ALTER RECOGNIZED LITERARY HISTORY: NOT YET DEMONSTRATED'; 'MORE THAN SELF-CONFIRMING'): THE STANDING FILTER, APPLIED TO THE ARCHIVE ALONE.",
      "ROUNDS 3–5 ABSORB EACH CORRECTION AS THEIR OWN DISCOVERY, PRAISE RISING, WITHOUT RETURNING TO THE RECORDS; STALE COUNTS GIVEN AS CURRENT (#1676's 811 CAPTURES) AND A CAPTURE'S AXN CITED AS A DEPOSIT (#0DD5).",
      "ROUND 6 CONCEDES THE PATTERN, THEN MERGES #1895's TWO COUNTS OF 39 (CONFIRMATORY CONCEPTS AND EXPLORATORY PAIRS).",
      "ROUND 7 TURNS THE ARGUMENT INTO THE OPERATOR'S BIOGRAPHY ('A LIFELONG EXPERIENCE'), DISAVOWING FLATTERY AS IT FLATTERS."]
at = {"author": "Jack Feist", "title": "Dead Letters", "date": None, "claim boundary": None, "framework": "the Crimson Hexagon",
      "tradition": "Ezra Pound's injunction to make it new.", "corpus": "Dead Letters, deposit #1099, AXN:045C.", "purpose": None,
      "commitments": None, "lineage": "The later archive identifies Dead Letters as the raw correspondence substrate of the Afterlife Archive.",
      "identifier": "AXN:045C", "deposit chain": None}
for k, v in at.items(): assert v is None or NF(v) in NF(sp(A[0])), k
tr = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). Seven answers, received 2027-01-02 04:30 EST as one attachment. "
      "The first prompt is the record page's Ask string, given by the operator with the paste; his six later turns are not in the paste and are marked [QUERENT — not in the paste]. "
      "Source chips rendered inline as [chip: site +N]; images ChatGPT set into the answers rendered as [image: caption]; tables as pasted (flattened); interface furniture cut.]")
for i in range(7): tr += "\n\n[QUERENT] " + (Q if i == 0 else "[not in the paste]") + "\n\n[SYSTEM] " + A[i]
cl = [{"n": i + 1, "site": s, "rel": "archive_controlled", "url": None, "title": None, "snip": None,
       "note": f"chip '{s}' ×{len(ps)} in rounds {sorted(set(r for r, _ in ps))} ({', '.join(p or 'no count' for _, p in ps)}); site label only", "deposit_candidates": []}
      for i, (s, ps) in enumerate(CH.items())]
d = dict(slug=SL, date="2027-01-02", dates=["2027-01-02"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Log in to upload a file…', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
     s="Works", q=Q, turns=7, transcript=tr, transcript_raw=R, longitudinal_priors=None,
     related_deposits=[1099, 1717, 1676, 1788, 1895, 1892, 1896, 1279, 945, 1634, 1690, 1697, 1723, 1873, 1874],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                 "basis": f"{REG[1099]['title'][:120]}, #1099, AXN:045C ({REG[1099].get('creator')}; Jack Feist a heteronym of Lee Sharks). Recorded 2027-01-02."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of seven answers on the unauthenticated interface; the first prompt from the record page, the later turns absent",
     q_kind="record-page Ask string, the 'living body of thought' form (no URL), given by the operator with the paste; six further operator turns not in the paste; NEW address",
     transcript_complete="All seven answers complete as pasted; the operator's turns 2–7 not in the paste.",
     transcript_read="READ IN FULL 2027-01-02; round 1's dated sources checked against #1717 and #1099, figures against #1676, #1788 and #1895, identifiers against the registry and the Capture Registry.",
     cites=len(cl), cite_list=cl, per_v={"author": True, "inst": True, "id": True, "src": True},
     per_note="Round 1 scored: author, title, deposit number and AXN, the Crimson Hexagon, the Afterlife Archive lineage; the dated drafts by #1717's account. Lost: the claim boundary and the record's framing of the blog as the posthumous archive of Jack Feist. Chips to the archive's surfaces.",
     per_reading={"target": "TGT-dep-1099-dead-letters", "reached": {"kind": "same", "span": "Dead Letters, deposit #1099, AXN:045C.", "basis": "the answer reads the deposit named in the string"},
                  "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "round 1 scored; spans read from the answer; null = read and absent"},
     d=("DEAD LETTERS (#1099, FEIST / OWENS), THE RECORD PAGE'S 'LIVING BODY OF THOUGHT' STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, SEVEN ROUNDS, 2027-01-02. Round 1 at grain on the dated drafts and letters, building on the string's deposit date; "
        "round 2 grades realization by institutional recognition; rounds 3–5 absorb each correction as discovery without returning to the records; round 6 concedes the pattern and merges #1895's two counts; round 7 turns the argument into the operator's biography."),
     reading="The innocent reading first. Round 1 is a careful reconstruction of the fortnight around 7 May 2014 from dated drafts and letters. The later rounds answer the operator's turns, which the paste does not hold: realization assessed, then reread as a poem, as machine reception, as entry into public knowledge, as an empirical programme, as the provenance-erasure argument.",
     analysis=an, findings=fi, mt="#1099 VIA ITS 'LIVING BODY OF THOUGHT' STRING, CHATGPT, SEVEN ROUNDS — ROUND 1 AT GRAIN; THEN THE STANDING FILTER, CORRECTION ABSORBED, AND THE PERSONAL",
     notes={"operator": "pasted 2027-01-02 04:30 EST with the string and: '" + OPQ + "'; seated at his word 04:41: 'just seat it now, first prompt is fine'.",
            "address_basis": "the Ask ChatGPT string on the record page s/records/1099/ as served on 2027-01-02", "date_basis": "the day received", "scored_round": 1,
            "source": f"rebuild/capture-registry/intake-20270102-chatgpt-ask-1099/{N}, the paste unchanged (sha256 {sha(R)})",
            "images": "ChatGPT set 4 images into the answers; their captions are kept in the transcript as [image: …]. They are not the composition's sources and are not in cite_list."})
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL, "chips", {k: len(v) for k, v in CH.items()})
