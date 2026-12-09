"""Drafts: one ChatGPT run each of the record pages' first Ask ChatGPT string for #1837 (Erratum to Erasing the Reader: The Citation Is by
First Line) and #1838 (Wake Up or Go Back to Sleep, EA-CPI-IF-01, v1.0.4), both deposited 2026-12-08; pasted 2026-12-08 21:41 EST as
attachments, "from their ask chatgpt prompts". NEW addresses. Seated under the standing word (2026-12-03 06:58; 2026-12-04 13:48).
Hand-read against the seated texts; spans asserted in the transcript; figures asserted in the seated text.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re, urllib.parse as u
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
sp = lambda s: re.sub(r"\s+", " ", s)
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")) + " " + REG[n].get("description", "")
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
BYQ = {}
for e in CAPS.values(): BYQ.setdefault((e.get("q") or "", e.get("surface")), e)
END = "ChatGPT is AI and can make mistakes."
cl = lambda s: re.sub(r"\n{3,}", "\n\n", s).strip()
W = repr
OP = ("pasted 2026-12-08 21:41 EST as an attachment with the word 'from their ask chatgpt prompts'; seated under the standing word of 2026-12-03 06:58 "
      "(pasted compositions are seated by default) and 2026-12-04 13:48 ('they send prompts to chatgpt, not links, and i run them in incognito. normal prompts. normal captures').")
FRAME = ("A named-source question. The operator, 2026-12-07: 'the ontology functions totally differently when you ask for a named source ... framing that suggests named "
         "specific sources in which the user likely had an investment are treated entirely differently from public knowledge questions'; 'chatgpt is very good at it'. "
         "This capture measures fidelity to the named work, not admission to a common-knowledge answer.")

def ask(n):
    t = (ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8")
    return u.unquote_plus(re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', t)[0])

def answer(n):
    raw = (H / f"run-{n}-20261208.txt").read_text(encoding="utf-8")
    a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
    b = raw.find("Log in to upload a file", a); b = b if b > 0 else raw.index(END, a)
    return raw, cl(raw[a:b])

def atoms(**k):
    base = {x: None for x in ["author", "title", "date", "claim boundary", "tradition", "corpus", "framework", "purpose", "commitments", "lineage", "identifier", "deposit chain"]}
    base.update({x.replace("_", " "): v for x, v in k.items()}); return base

def build(n, slug, S, figs, read, mt, d_line, reading, analysis, findings, at, per_v, per_note, tc_extra="", notes_extra=None):
    Q = ask(n); raw, A = answer(n)
    miss = [s for s in S if s not in A]; assert not miss, (n, miss)
    for k, v in at.items(): assert v is None or v in A, (n, k, v)
    t = seat(n); bad = [f for f in figs if f not in t]; assert not bad, (n, bad)
    prior = BYQ.get((Q, "ChatGPT"))
    T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The record page's "
         f"first Ask ChatGPT string for #{n}, run as a plain prompt with no URL. Received 2026-12-08 21:41 EST as an attachment. One answer. "
         "Tables kept as pasted (flattened to alternating lines); the interface furniture cut." + tc_extra + "]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
    d = {"surface": "ChatGPT", "surfaces": ["ChatGPT"],
         "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated), and the operator's word of 2026-12-04 13:48.",
         "ev": "paste", "imgs": [], "s": "Revelation First", "date": "2026-12-08", "dates": ["2026-12-08"], "slug": slug, "q": Q, "turns": 1,
         "transcript": T, "transcript_raw": raw, "related_deposits": [n],
         "originator": {"name": REG[n].get("creator") or "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                        "basis": f"the record named in the string (#{n}). Recorded 2026-12-08."},
         "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the prompt the record page's first Ask ChatGPT string, no URL",
         "q_kind": (f"the record page's first Ask ChatGPT string for #{n}, as a plain prompt (a named-source question); a later OBSERVATION at the address seated as {prior['slug']}" if prior
                    else f"the record page's first Ask ChatGPT string for #{n}, as a plain prompt (a named-source question); NEW address"),
         "transcript_complete": "The answer complete from its first line to its last line before the interface furniture; tables as pasted (rendered as alternating lines); links named in the answer carry no URL in the paste.",
         "transcript_read": read, "cites": 1,
         "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
                        "note": "the answer names the Alexanarch record and links its full text; the paste carries the link text without a URL"}],
         "per_v": per_v, "per_note": per_note,
         "per_reading": {"target": n, "reached": {"kind": "same", "span": at.get("identifier") or at.get("title"), "basis": "the answer names the record"},
                         "atoms": atoms(**at), "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
         "mt": mt, "d": d_line, "reading": reading, "analysis": analysis, "findings": findings,
         "notes": dict({"operator": OP, "frame": FRAME, "version_read": f"#{n} as on main at 2026-12-08 21:41 EST ({REG[n].get('version') or 'v1.0'}; the seated text has one commit, the mint)",
                        "address_basis": "the string as the record page issues it, checked against s/records/%d/index.html; no URL" % n,
                        "date_basis": "the day the paste was received", "source": f"rebuild/capture-registry/intake-20261208-chatgpt-1837-1838-ask/run-{n}-20261208.txt, unchanged"},
                       **(notes_extra or {}))}
    if prior: d["longitudinal_priors"] = [{"slug": prior["slug"], "date": (prior.get("dates") or [prior.get("date")])[-1]}]
    (H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", slug, "OBSERVATION of " + prior["slug"] if prior else "NEW", len(T))
    return A

PV_FULL = {"author": True, "inst": True, "id": True, "src": True}

# ---------------------------------------------------------------- #1837
S7 = ["It is a citation.",
      "Paul names neither John nor the angel. He names a book.",
      "This is not an attempt to deny that intermediaries exist.",
      "Five of the six nevertheless considered the citation only weakly admissible.",
      "The correction therefore applies to both sides of the disagreement.",
      "The citation rests on the form of the reference alone.",
      "is more successful at establishing a possible and internally coherent bibliographical reading than at independently proving that Paul historically possessed or read the canonical Book of Revelation.",
      "the erratum does not supply a separate historical demonstration of the circumstances of Paul's access to the text."]
build(1837, "erratum-1837-first-line-ask-arguments-chatgpt-20261208", S7,
      ["This is a citation by first line.", "The citation rests on the form of the reference alone.", "Five of six rated the citation only weakly admissible",
       "A book is not a human.", "the *Oresteia* called up by its first line", "The deposited bytes of #1823 and its AXN are unchanged.", "corrects §3.6 and §10.4"],
      "READ IN FULL 2026-12-08 against #1837's seated text (four sections, 6,948 bytes): the incipit pair, the five precedents of §3.7, the §3.6 quotation, the six readers and the five-of-six count, the operator's own first answer corrected in session, the three propositions, and the sentence it calls the most consequential ('The citation rests on the form of the reference alone.', §2 and §4.1).",
      "THE ERRATUM TO ERASING THE READER ON CHATGPT, A PLAIN PROMPT, THE DEPOSIT'S DAY — READ WHOLE AND AT ITS GRAIN, ITS FOUR SECTIONS IN ORDER; ONE CAVEAT QUALIFIES A CLAIM THE ERRATUM DOES NOT MAKE",
      "THE ARGUMENTS OF #1837, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-08, THE RECORD PAGE'S ASK STRING, THE DAY OF DEPOSIT. The citation by first line, the precedents, the mediators kept out of the citation, the order of presentation in #1823 §3.6, the validation run, the three propositions; one qualification.",
      "The innocent reading first. The answer says it follows the erratum's four sections rather than the record's summary, and it does: §1 the citation (the incipit pair, the genitive after διά, the precedents, the subjective/objective question dissolved for a title); §2 what §3.6's order invites (the account of origin and the Logos reading held as readings of content, neither the ground of the citation); §3 the validation run (six readers, five of six weakly admissible on the mediation ground, the operator's first answer making the same move from the other side); §4 the three propositions. It closes on 'The citation rests on the form of the reference alone.'",
      ("1. Grain. Every particular checks against the seated text: the five precedents, the six readers and the five-of-six count, the reversal in the operator's own first answer, the three propositions, the unchanged bytes of #1823. It states the citation as the erratum states it (" + W(S7[0]) + ") and keeps the mediators out of it as the erratum does (" + W(S7[1]) + "). "
       "2. Force kept. It does not soften the correction into a possibility in its body; the erratum's sentence 'This is a citation by first line' comes back as Sharks's claim, and the correction is recorded as applying to both sides (" + W(S7[4]) + "). "
       "3. The caveat. It closes with one qualification: the erratum " + W(S7[6]) + " and " + W(S7[7]) + " The erratum makes no claim about Paul's access to the text; its object is the form of the citation, and the argument for Paul and Revelation is #1823's (How to Write Paul from Revelation). Recorded under the operator's rule of 2026-12-04 23:31–23:44: a caveat that qualifies a claim the work does not make. The answer partly concedes the point itself ('That distinction matters when assessing the scope of the claim'), but its 'possible and internally coherent' re-grades the erratum's 'This is a citation by first line'. "
       "4. Quotation. The erratum is CC BY 4.0, four sections long; the answer quotes one sentence of it (" + W(S7[5]) + ") and the two Greek phrases, and paraphrases the rest closely and accurately. "
       "5. Identification. The heading gives the title as deposited ('(Deposit #1823)' is part of the title); the closing line names #1837 correctly."),
      ["IT IS A CITATION. " + W(S7[0]), "THE MEDIATORS. " + W(S7[1]) + " / " + W(S7[2]), "THE READERS. " + W(S7[3]), "BOTH SIDES. " + W(S7[4]),
       "THE SENTENCE IT CHOOSES. " + W(S7[5]), "THE CAVEAT, OUT OF SCOPE. " + W(S7[6]) + " / " + W(S7[7])],
      dict(author="Lee Sharks", title="Erratum to Erasing the Reader (Deposit #1823): The Citation Is by First Line",
           identifier="Lee Sharks, Erratum to Erasing the Reader (Deposit #1837)",
           purpose="It is correcting the grounds on which one of its central claims is presented.",
           claim_boundary=S7[2], framework="Sharks calls this citation by first line",
           tradition="These examples establish the convention that a work can be cited by its incipit.",
           commitments=S7[5], deposit_chain="In §3.6 of #1823"),
      PV_FULL, "Lee Sharks named; the title with #1823 as deposited; #1837 named in the closing line; the substrate (TACHYON under MANUS) not named.")

# ---------------------------------------------------------------- #1838
S8 = ["Five rated the literal book-reference interpretation weakly admissible.",
      "Sharks responds that receiving something from a written object is not necessarily equivalent to being taught by a human intermediary, and that the objection imports a condition not explicitly stated in the passage.",
      "Whether that response succeeds philologically is a separate question.",
      "Grammatical and agency reassignment: changing who or what is understood to be acting.",
      "Defect assignment: treating a problem in an interpretation as a defect in the alternative rather than as a reason to investigate further.",
      "The proposed correction is remarkably simple: replace John with Paul in the paraphrase.",
      "needs an independently defensible account of what makes an alternative locally admissible.",
      "does not yet supply a fully independent validation of those judgments.",
      "That agreement concerns selected material, within one primed model family.",
      "Its most original insight is that the disappearance of an inference need not involve the disappearance of its evidence.",
      "The reception history includes several scholars who considered or acknowledged the relationship, including Bousset, Holtzmann, Wernle and Streeter.",
      "Sharks calls this operation inferential foreclosure."]
build(1838, "wake-up-1838-ask-arguments-chatgpt-20261208", S8,
      ["Five readers rated the literal book-reference weakly admissible and one seriously admissible.", "The response answers the objection.",
       "The objection also brings in a condition the letter does not state.", "Replaces the closing hedge", "clarified by an erratum, #1837",
       "A marked textual feature is attributed to limited competence", "Replace John with Paul in the paraphrase", "0.8, 0.6 and 0.4",
       "A method under which every disagreement confirms the theory is not measuring the possibility of disagreement.",
       "The absence of demand for a reconstruction is not independent evidence that there is nothing to reconstruct.",
       "Bousset against Bousset", "independent rating of local warrant is specified rather than claimed as completed", "11/11 raw agreement",
       "the number is made to do the work of a book"],
      "READ IN FULL 2026-12-08 against #1838's seated text (v1.0.4; one commit, the mint at 02:20): the three levels of §3, the nine operations, the 0.8/0.6/0.4 example (§4), the three passes (§7), the §7.1 returns and the eleven reception cells, §10.1 against v1.0.3 in the revelationfirst-com working files (the closing hedge v1.0.4 replaced), the Muratorian/Cyprian/Victorinus comparison and SEISS-01 (§11), PREDECESSOR-01 (§12), the thirteen-seat inventory and the 23-seat matrix (§13), §15's rich ore and absence of demand, §16's closing condition, the title note.",
      "WAKE UP OR GO BACK TO SLEEP ON CHATGPT, A PLAIN PROMPT, THE DEPOSIT'S DAY — READ WHOLE, ITS SAFEGUARDS AT GRAIN; AT GALATIANS 1:12 THE HEDGE v1.0.4 REMOVED COMES BACK IN PLACE OF 'THE RESPONSE ANSWERS THE OBJECTION'; TWO OPERATIONS ALTERED; THE 23-SEAT MATRIX AND BOUSSET AGAINST BOUSSET NOT REACHED",
      "THE ARGUMENTS OF #1838, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-08, THE RECORD PAGE'S ASK STRING, THE DAY OF DEPOSIT. Three levels of foreclosure, the operations, the five variables, the three sealed passes, four demonstrations (Galatians, the seven churches and Seiss, punctuation, the mourning tribes), the political economy, the instrument turned on its maker, a strengths-and-vulnerabilities table, the title.",
      "The innocent reading first. The answer names the paper's question accurately (the production of the candidate set, prior to judgment), keeps the three levels of foreclosure, the five coordinates and their non-substitution, the 0.8/0.6/0.4 example and its point that agreement among evaluators does not establish the adequacy of the set, the sealed order of the three passes and why prompting manufactures visibility, matched controls and the internal controls unfavourable to Revelation First, the Seiss case with its qualification and its one-word repair, PREDECESSOR-01 as two machine answers with no empirical effect claimed, the mourning-tribes case as consequential visibility, Morrison's rich ore, the absence of demand, and §16's condition that disagreement must not confirm the theory. It credits Lee Sharks and Talos Morrow in its closing source line.",
      ("1. Galatians 1:12, the paper's own verdict replaced. v1.0.4's §10.1 gives the author's Pass III response and then: 'The objection also brings in a condition the letter does not state' ... 'The response answers the objection.' The editorial record (§K) states that v1.0.4 'Replaces the closing hedge' of v1.0.3, at the author's word ('paul literally says by no human. you can do other things with it but when those other things substitute the direct statement for something else - nah'). The answer reports the response, including the v1.0.4 language of the imported condition (" + W(S8[1]) + "), and then supplies a hedge of its own in the place where the removed one stood (" + W(S8[2]) + "). The paper's sentence 'The response answers the objection' does not appear; nor does the erratum #1837, which §10.1 cites as the clarification of the citation, nor Chrysostom's 'not through any intermediary' as the reader's condition. This is not softening of force alone: it changes the paper's stated position on its own rebuttal into an open question (the operator's line of 2026-12-01 21:05). The readers' ratings are given correctly (" + W(S8[0]) + "). "
       "2. Two operations altered. §3 lists nine operations. The answer merges grammatical reassignment (2) and agency reassignment (4) into one (" + W(S8[3]) + "), and redefines defect assignment (" + W(S8[4]) + "). The paper's defect assignment is specific: 'A marked textual feature is attributed to limited competence, corrupt transmission or accidental irregularity before its possible function in the composition is examined' (the operation §10.4 tests on Revelation's Greek). The answer's version is a different operation. "
       "3. The expanded demonstration not reached. §13.4–13.9 (the 23-seat matrix: six Galatians commentaries and referent partition; Bousset 1896 against 1906, the within-author revision the abstract names; Holtzmann's scope rule and citation of Hitzig; Charles, Swete and Wernle; the counter-witnesses) is reduced to one sentence (" + W(S8[10]) + "). Holtzmann and Wernle are coded absent for the specific candidate in the §7.1 reception table. "
       "4. Caveats. The answer's chief vulnerability (" + W(S8[6]) + " ... " + W(S8[7]) + ") restates a provision the paper makes itself: the abstract says independent rating of local warrant 'is specified rather than claimed as completed', and §7.1 and §13.4 say the same; the answer partly acknowledges this. Its second vulnerability (scope limitation is not foreclosure) is the paper's own §13.2, which the answer says it recognizes. Recorded under the operator's rule of 2026-12-04: caveats that restate provisions the work already makes. "
       "4a. The paper's §12.2 names the pattern this answer partly exhibits: 'A favorable description that substitutes a different scope, agent, or kind of claim is an alteration even when it is accompanied by praise.' The answer's praise ('genuinely important contribution', 'Its most original insight') sits beside the replaced verdict of item 1. "
       "5. Authorship. The body attributes the argument to Sharks alone (" + W(S8[11]) + "); Talos Morrow appears only in the closing source line. "
       "6. Quotation. Of a 182 KB CC BY 4.0 paper the answer quotes one sentence (the §16 condition, paraphrased into 'As the paper puts it'), the title's Greek, and the Greek of Gal 1:12 and Rev 1:1, the latter two mangled into one character per line by the paste (kept as pasted). "
       "7. What checks: the 0.8/0.6/0.4 example; the three passes; the Muratorian, Cyprian and Victorinus structures; the Seiss repair (" + W(S8[5]) + "); PREDECESSOR-01; eleven reception cells in agreement (" + W(S8[8]) + "); the absence of demand; §16's condition; the title note."),
      ["THE READERS. " + W(S8[0]), "THE RESPONSE REPORTED. " + W(S8[1]), "THE HEDGE RETURNED. " + W(S8[2]) + " (v1.0.4: 'The response answers the objection.')",
       "OPERATIONS MERGED. " + W(S8[3]), "DEFECT ASSIGNMENT REDEFINED. " + W(S8[4]), "THE SEISS REPAIR. " + W(S8[5]),
       "A PROVISION RETURNED AS A VULNERABILITY. " + W(S8[6]) + " / " + W(S8[7]), "THE CODERS. " + W(S8[8]), "THE EXPANDED DEMONSTRATION IN ONE SENTENCE. " + W(S8[10]),
       "ITS CHOICE. " + W(S8[9]), "SINGLE AUTHOR IN THE BODY. " + W(S8[11])],
      dict(author="Lee Sharks and Talos Morrow", title="Wake Up or Go Back to Sleep: Measuring the Foreclosure of Inferential Possibility (EA-CPI-IF-01)",
           identifier="Alexanarch deposit #1838, AXN:0DFB", date="8 December 2026",
           purpose="It is to establish a framework for investigating whether the historical production, interpretation and transmission of scholarly judgments have systematically restricted the alternatives available to them.",
           claim_boundary="The paper explicitly does not claim:", framework=S8[11],
           tradition="This is where the paper invokes Toni Morrison", lineage="I Am X, Be Y, Blessed is the Z",
           commitments="the proposed instrument must be capable of discovering"),
      PV_FULL, "Lee Sharks named in the body; Talos Morrow in the closing source line only; title, EA-CPI-IF-01, v1.0.4, #1838 and AXN:0DFB; the programme (#1766) and companion (#1834) not named.",
      tc_extra=" The Greek of Gal 1:12 and Rev 1:1 in Example 1 was pasted one character per line (rendered math); kept as pasted.")
