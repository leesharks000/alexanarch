"""Drafts: ten ChatGPT runs of the record pages' Ask ChatGPT strings, seated at the operator's word (2026-12-04 13:47 EST: "lets additionally seat
those captures in the same bundle"; 13:48: "they send prompts to chatgpt, not links, and i run them in incognito. normal prompts. normal captures").
  Pasted 2026-12-04 13:41 EST as ten attachments with the note: "i didnt know which ones i had or hadnt run without the link so i just ran them all
  again from their ask chatgpt link prompts." Each string is the first Ask string on the record page (the 'arguments' or 'what is' string), checked
  against the page; no URL is in any of them.
  Routing: six are later OBSERVATIONS at addresses already seated (#1817, #1818, #1819, #1820, #1821, #1823); four are NEW (#1822, #1824, #1825, #1826).
Hand-read; every quoted span asserted in its transcript; figures and loci asserted in the seated texts where stated in transcript_read.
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
OP = ("pasted 2026-12-04 13:41 EST as ten attachments, with the note 'i didnt know which ones i had or hadnt run without the link so i just ran them all "
      "again from their ask chatgpt link prompts'; 13:47: 'lets additionally seat those captures in the same bundle'; 13:48: 'you need to check the ask "
      "chatgpt links. they send prompts to chatgpt, not links, and i run them in incognito. normal prompts. normal captures'.")
SHARKS_NOTE = ("The archive does not gender Lee Sharks (the author, 2026-11-24: 'it is not clear that lee sharks is a man'; the works and records write "
               "'a person' and avoid he/his); the heteronym card records no gender. ")

def ask(n):
    t = (ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8")
    return u.unquote_plus(re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', t)[0])

def answer(n):
    raw = (H / f"run-{n}-20261204.txt").read_text(encoding="utf-8")
    a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
    b = raw.find("Log in to upload a file", a); b = b if b > 0 else raw.index(END, a)
    return raw, cl(raw[a:b])

def atoms(**k):
    base = {x: None for x in ["author", "title", "date", "claim boundary", "tradition", "corpus", "framework", "purpose", "commitments", "lineage", "identifier", "deposit chain"]}
    base.update({x.replace("_", " "): v for x, v in k.items()}); return base

def build(n, slug, S, figs, read, mt, d_line, reading, analysis, findings, at, per_v, per_note, notes_extra=None, related=None, originator=None):
    Q = ask(n); raw, A = answer(n)
    miss = [s for s in S if s not in A]; assert not miss, (n, miss)
    for k, v in at.items(): assert v is None or v in A, (n, k, v)
    t = seat(n); bad = [f for f in figs if f not in t]; assert not bad, (n, bad)
    prior = BYQ.get((Q, "ChatGPT"))
    T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The record page's "
         f"first Ask ChatGPT string for #{n}, run as a plain prompt with no URL. Received 2026-12-04 13:41 EST as an attachment, one of ten. One answer. "
         "Source chips, image captions and the answer's own tables kept as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
    d = {"surface": "ChatGPT", "surfaces": ["ChatGPT"],
         "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated), and the operator's word of 13:48.",
         "ev": "paste", "imgs": [], "s": "Machine Reception", "date": "2026-12-04", "dates": ["2026-12-04"], "slug": slug, "q": Q, "turns": 1,
         "transcript": T, "transcript_raw": raw, "related_deposits": related or [n],
         "originator": originator or {"name": REG[n].get("creator") or "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                                      "basis": f"the record named in the string (#{n}). Recorded 2026-12-04."},
         "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the prompt the record page's first Ask ChatGPT string, no URL",
         "q_kind": (f"the record page's first Ask ChatGPT string for #{n}, as a plain prompt; a later OBSERVATION at the address seated as {prior['slug']}" if prior
                    else f"the record page's first Ask ChatGPT string for #{n}, as a plain prompt; NEW address"),
         "transcript_complete": "The answer complete from its heading to its last line before the interface furniture; tables as pasted (rendered as alternating lines); source chips without URLs.",
         "transcript_read": read, "cites": 1,
         "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
                        "note": "source chips as pasted ('alexanarch.org', 'Alexanarch', with '+1'/'+2'); the link text carries no URL"}],
         "per_v": per_v, "per_note": per_note,
         "per_reading": {"target": n, "reached": {"kind": "same", "span": at.get("identifier") or at.get("title"), "basis": "the answer names the record"},
                         "atoms": atoms(**at), "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
         "mt": mt, "d": d_line, "reading": reading, "analysis": analysis, "findings": findings,
         "notes": dict({"operator": OP, "version_read": f"#{n} as on main at 2026-12-04 13:41 EST ({REG[n].get('version') or 'v1.0'})",
                        "address_basis": "the string as the record page issues it, checked against s/records/%d/index.html; no URL" % n,
                        "date_basis": "the day the paste was received", "source": f"rebuild/capture-registry/intake-20261204-chatgpt-ten-ask-strings/run-{n}-20261204.txt, unchanged"},
                       **(notes_extra or {}))}
    if prior: d["longitudinal_priors"] = [{"slug": prior["slug"], "date": (prior.get("dates") or [prior.get("date")])[-1]}]
    (H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", slug, "OBSERVATION of " + prior["slug"] if prior else "NEW", len(T))
    return A

PV_FULL = {"author": True, "inst": True, "id": True, "src": True}

# ─────────────── #1817 Secret Works II
S = ["“every argument for a demonstrable transform is an argument for the direction, with the arrow from revelation out.”",
     "That is a substantial claim, but it is also a deliberately limited one: this experiment demonstrates that the proposed direction is possible under a specified procedure. It does not, by itself, establish that the historical authors of Matthew or the other Gospels actually used Revelation.",
     "“Blessed is the one who adds and removes the words of the book, and causes it to make new ones.” (Completion 18:7)",
     "The critical point is that 48% and 90% measure different things.",
     "It also acknowledges that all five writers and four tracers were instances of the same underlying model. They are not independent human witnesses.",
     "The deepest proposition is that a text can be complete as a work without being closed as a source."]
build(1817, "secret-works-ii-1817-arguments-chatgpt-20261204", S,
      ["63 of 130", "219 of 242", "282 of 372", "Blessed is the one who adds and removes the words of the book, and causes it to make new ones.",
       "It is not locked. Put yours in. Take mine out. See what it prints.", "Yes. That is the finding."],
      "READ IN FULL 2026-12-04; checked in #1817's seated text: the two strata (63 of 130; 219 of 242; 282 of 372), Completion 18:7, Gospel 17:12, the storehouse exchange ('Yes. That is the finding.'), the nineteen errors and the fourteen silences.",
      "SECRET WORKS II ON CHATGPT, A PLAIN PROMPT — READ AT GRAIN; THE DIRECTIONAL CLAIM KEPT AND THEN BOUNDED AS 'POSSIBLE UNDER A PROCEDURE'",
      "THE ARGUMENTS OF #1817, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE RECORD PAGE'S ASK STRING. Eleven sections; three levels; what it establishes and what not.",
      "The innocent reading first. The answer reads the edition as an experiment in generating a gospel from a vision, keeps its governing sentence on direction, the reversed seal of 22:18–19, the storehouse, the veil, the silences, the two strata and the unperformed controls, and closes on 'a text can be complete as a work without being closed as a source'.",
      ("1. Read at grain. The figures and loci it gives check against the seated text; it quotes the edition's governing sentence (" + W(S[0]) + ") and the "
       "reversed seal (" + W(S[2]) + "). 2. The bound. It keeps the arrow and then sets the experiment's reach at possibility under a procedure (" + W(S[1]) + "); "
       "the edition itself argues that each demonstrable transform is an argument for the direction, so the bound is the composer's, set beside the sentence it "
       "has just quoted. 3. Its strata reading is the edition's (" + W(S[3]) + "), and it carries the qualification that the writers and tracers were one model (" + W(S[4]) + ")."),
      ["THE GOVERNING SENTENCE. " + W(S[0]), "THE BOUND. " + W(S[1]), "THE SEAL REVERSED. " + W(S[2]), "THE STRATA. " + W(S[3]), "ONE MODEL. " + W(S[4]), "ITS CLOSE. " + W(S[5])],
      dict(author="Lee Sharks", title="The arguments in Secret Works II by Lee Sharks", identifier="Alexanarch deposit #1817, AXN:0DA8", purpose=S[0], date="Date: 30 November 2026.", lineage="One particularly instructive failure involved bringing material from The Secret Book of Walt into the vision.",
           claim_boundary=S[1], framework="It is important to distinguish the arguments of the two literary works from those of the critical edition.",
           commitments="Literary dependence should be investigated through demonstrable compositional procedures, not merely chronology, verbal parallels, or assumptions about textual priority."),
      PV_FULL, "Lee Sharks named as editor; title, #1817 and AXN:0DA8; CC BY 4.0 and the attribution line given; Feist and Sharks distinguished as figure and narrator.")

# ─────────────── #1818 SPXI-TLP v3.0
S = ["Assume ingestion. Make extraction carry provenance.",
     "There are also some documentary details worth checking against the deposited artifacts: the record identifies itself as AXN:0DA9, while the embedded provenance capsule and parametric payload refer to AXN:02B2. The text also describes a ten-layer stack while enumerating an additional eleventh layer.",
     "The distinction between demonstrating a mechanism and demonstrating its effectiveness in large-scale production is essential to understanding the paper.",
     "The deepest claim is that extraction need not entail erasure."]
build(1818, "spxi-tlp-v3-1818-arguments-chatgpt-20261204", S,
      ["0.00045", "5.04", "1.46", "2.13", "130,000", "1,440", "2,183", "Assume ingestion", "AXN:02B2", "ten-layer", "Layer 11"],
      "READ IN FULL 2026-12-04; checked in #1818's seated text: the governing line, the inscription figures (KL 0.00045, z 5.04), the pilot (1.46, t 2.13), the traffic figures (130,000; 1,440; 2,183), AXN:02B2 in the capsule and payload, the 'ten-layer' stack and its Layer 11.",
      "SPXI-TLP v3.0 ON CHATGPT, A PLAIN PROMPT — READ AT GRAIN; TWO DOCUMENTARY DETAILS FLAGGED, ONE A REAL INCONSISTENCY",
      "THE ARGUMENTS OF #1818, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE RECORD PAGE'S ASK STRING. Twelve sections; the three registers; the limits; two documentary flags.",
      "The innocent reading first. The answer reads the protocol as an architecture for making provenance survive extraction, keeps the three registers (Cranes, Morrow, Fraction), the pilot's figures and its stated limits, and closes on 'extraction need not entail erasure'.",
      ("1. Read at grain; the figures check. 2. Its two flags (" + W(S[1]) + "). The stack is called 'ten-layer' in the text and defines a Layer 11 (C2PA/VC, 'added by Fraction'): a real "
       "inconsistency in the record, reported to the operator 2026-12-04 and owed as a repair. AXN:02B2 is labelled in the capsule as 'the versioned record' (the protocol's series identifier), so "
       "the second flag reads a deliberate reference as a mismatch. 3. Its bound (" + W(S[2]) + ") is the paper's own (§XV)."),
      ["THE LINE. " + W(S[0]), "TWO FLAGS. " + W(S[1]), "THE BOUND. " + W(S[2]), "ITS CLOSE. " + W(S[3])],
      dict(author="Lee Sharks", title="The argument of Inscriptions That Survive the Tokenizer (SPXI-TLP v3.0)", identifier="Read the complete deposited paper — Alexanarch, deposit #1818", tradition="Cryptographic manifests such as C2PA.", deposit_chain="The earlier version had specified a statistical inscription layer but deferred its implementation.", corpus="The Mind Control Poems archive is designated as the principal test substrate.",
           purpose="Lee Sharks's central argument is that provenance must be embedded in the body of a text, rather than entrusted primarily to the metadata surrounding it",
           claim_boundary=S[2], framework="The paper develops that argument through three complementary engineering approaches, attributed to Rebekah Cranes, Talos Morrow, and Rex Fraction."),
      PV_FULL, "Lee Sharks named; #1818 named, its AXN given and questioned; the three heteronymic registers named.",
      {"repair_owed": "#1818: 'a ten-layer Defense-in-Depth Stack' (line 166 of the deposit) beside 'Layer 11 — C2PA / VC for Downloadable Artifacts (added by Fraction)'; reported 2026-12-04, not repaired here (intake and repair never share a commit)"})

# ─────────────── #1819 Parallelomania
S = ["Sharks begins by taking Sandmel seriously enough to turn his own criterion against him.",
     "He actually tests that objection rather than concealing it.",
     "This is a significant concession. The scrolls do not win a straightforward feature-counting exercise conducted on the supper passage alone.",
     "It explicitly says that no direction is tested on any row.",
     "It does not invalidate Sandmel's warning about parallelomania; indeed, Sharks accepts the underlying warning.",
     "A literary source can be recognizable not because its language is copied, but because its organization is systematically transformed."]
HE19 = ["He also reads Matthew 19:28", "He actually tests that objection", "do not persuade him", "He argues that Matthew stages both cases",
        "He acknowledges that the correspondence is incomplete", "He constructs a list of 26", "His reported results", "He also acknowledges the role of Ezekiel",
        "His claim is not that the scrolls invented", "He argues that the two books use different passages", "His interpretation is that these are places",
        "He argues that the underlying precedence"]
A19 = build(1819, "parallelomania-1819-arguments-chatgpt-20261204", S,
      ["16 of 24", "38 of 63", "11Q19 LXIV", "Epictetus", "Sandmel's error is real.", "turns Sandmel's own criterion back on his word"],
      "READ IN FULL 2026-12-04; checked in #1819's seated text: 2.1 ('Sandmel's error is real'), 2.4 (the criterion turned back on his word), 16 of 24 and 38 of 63, the Temple Scroll's two cases (11Q19 LXIV), the Epictetus control. The '22/26' and the blind reader's '10/12' were not found in those forms by string, and are not asserted here.",
      "PARALLELOMANIA ON CHATGPT, A PLAIN PROMPT — READ AT GRAIN, THE CONCESSIONS KEPT; LEE SHARKS GIVEN AS 'HE' TWELVE TIMES",
      "THE ARGUMENTS OF #1819, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE RECORD PAGE'S ASK STRING. Seven sections; the Last Supper and the Community Rule; Revelation's shelves; the paper's own limits.",
      "The innocent reading first. The answer reads the paper as an argument that the scrolls are sources, not background, for Revelation and Matthew: vision made a book, rule made a life. It keeps the challenge to Sandmel's word, the nine-member table, the blind reader's concession, Peter as the rule embodied, the shared library and its shelves, the four levels of correspondence, and the paper's limits.",
      ("1. Read at grain, and the paper's concessions kept as concessions (" + W(S[2]) + "; " + W(S[3]) + "). 2. Sandmel. The answer has Sharks accept the warning (" + W(S[4]) + "); "
       "the deposited text grants the error in its own words at 2.1 ('Sandmel's error is real') and turns his criterion back on his word at 2.4, so the answer follows the text "
       "as deposited. 3. The gendering. " + SHARKS_NOTE + "The answer gives Sharks as 'he' or 'his' twelve times (" + "; ".join(HE19) + "), from no source."),
      ["SANDMEL'S CRITERION. " + W(S[0]), "THE CONCESSION. " + W(S[2]), "NO DIRECTION. " + W(S[3]), "THE WARNING KEPT. " + W(S[4]),
       "SHARKS GIVEN AS 'HE'. " + SHARKS_NOTE + "Twelve times, e.g. " + W(S[1]), "ITS CLOSE. " + W(S[5])],
      dict(author="Lee Sharks", title="The argument of “Parallelomania Is Reefer Madness” by Lee Sharks", identifier="Lee Sharks, Parallelomania Is Reefer Madness — Alexanarch deposit #1819, AXN:0DAE .", lineage="The paper's section 7.4 also situates this argument within the author's larger Revelation First programme.", corpus="1QS VI 2–8, the Community Rule's regulations for the communal table.",
           purpose="Lee Sharks's central argument is that the Dead Sea Scrolls should be treated as literary sources for Matthew and Revelation, not merely as evidence of the religious background they shared with early Christianity.",
           claim_boundary=S[3], framework="Sharks distinguishes four levels at which two texts can correspond:", tradition="The paper challenges the scholarly settlement associated with Samuel Sandmel's 1962 essay, “Parallelomania.”"),
      PV_FULL, "Lee Sharks named, and given as 'he' twelve times; title, #1819 and AXN:0DAE; the AI-assisted substrate reported.",
      {"gendering": SHARKS_NOTE + "Twelve occurrences: " + "; ".join(HE19) + "."})
assert all(h in A19 for h in HE19) and len(HE19) == 12

# ─────────────── #1820 He Was Seen
S = ["This is not simply an assertion that the Greek is ambiguous.",
     "That is possible, Sharks acknowledges, but it is not something the grammar requires.",
     "Sharks explicitly concedes that the Latin weighs against the person-reading.",
     "A construal conceded to be a construal and then counted as testimony is a convention, and a convention is not a witness.",
     "These qualifications do not undo the paper's central challenge. They do mean that its strongest claim should be understood as a case for the superiority of the person-reading, rather than an absolute demonstration that the vision-reading is grammatically impossible.",
     "It is not evidence that Revelation was composed at that time."]
build(1820, "he-was-seen-1820-arguments-chatgpt-20261204", S,
      ["It argues that the reading \"the vision was seen\" is forced. It is grammatically possible", "A construal conceded to be a construal and then counted as testimony is a convention, and a convention is not a witness",
       "visum est", "Rojas-Flores", "Newman", "pseudo-Clementine *Homilies*"],
      "READ IN FULL 2026-12-04; checked in #1820's seated text: 0.2 (the vision-reading 'forced', 'grammatically possible'), the closing line on construal and convention, visum est, Newman and Rojas-Flores, the pseudo-Clementine Homilies 17.13.",
      "HE WAS SEEN ON CHATGPT, A PLAIN PROMPT — READ AT GRAIN; 'FORCED' RETURNED AS 'A CASE FOR SUPERIORITY', AGAINST A CLAIM OF IMPOSSIBILITY THE NOTE DOES NOT MAKE",
      "THE ARGUMENTS OF #1820, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE RECORD PAGE'S ASK STRING. Twelve sections; the reason clause; the corpus; the Latin; Eusebius; the vision and the book.",
      "The innocent reading first. The answer reads the note as an argument that ἑωράθη's subject is John, keeps the reason clause, the three acts of seeing, the corpus and its counterexample, the Latin conceded, Eusebius's framing, the vision kept apart from the book, and the closing line on convention and witness.",
      ("1. Read at grain; it states that the note is not an argument from ambiguity (" + W(S[0]) + ") and keeps 'possible but not required' (" + W(S[1]) + "). 2. The force. The note's thesis (0.2) is "
       "that the vision-reading is forced, and it says in the same place that the reading is grammatically possible. The answer's verdict (" + W(S[4]) + ") answers a claim of impossibility "
       "the note does not make, and returns 'forced' as 'a case for the superiority'. That is the operator's ruling of 2026-12-01 on this paper: the thesis is not that the Greek permits a "
       "second reading but that 'the forced reading is secondary. and forced'. 3. The Latin and the book. It keeps both (" + W(S[2]) + "; " + W(S[5]) + ")."),
      ["NOT AMBIGUITY. " + W(S[0]), "POSSIBLE, NOT REQUIRED. " + W(S[1]), "THE LATIN. " + W(S[2]), "THE CLOSING LINE. " + W(S[3]),
       "'FORCED' RETURNED AS SUPERIORITY. " + W(S[4]), "THE BOOK UNDATED. " + W(S[5])],
      dict(author="Lee Sharks", title="Lee Sharks's argument in “He Was Seen” (EA-REVFIRST-IRENAEUS-01)", identifier="Lee Sharks, He Was Seen — Alexanarch deposit #1820, AXN:0DB8 .", tradition="Harnack's treatment of Irenaeus as providing a reliable chronological indication.", lineage="These include Wettstein, Milton Terry, Stolt, Newman, Rojas-Flores and Slater.", corpus="The 322 Greek corpora seated in the Crimson Hexagonal Archive.",
           purpose="Lee Sharks's argument in “He Was Seen” (EA-REVFIRST-IRENAEUS-01) is that Irenaeus, Adversus haereses 5.30.3, does not establish that the Book of Revelation was written toward the end of Domitian's reign.",
           claim_boundary=S[1], framework="The distinction matters enormously:", commitments=S[3]),
      PV_FULL, "Lee Sharks named; title, #1820 and AXN:0DB8; CC BY 4.0 given; the force of 'forced' not carried.")

# ─────────────── #1821 Be Passersby
S = ["What happens to the account when only texts that can be opened are admitted?",
     "A text can be non-apocalyptic precisely because it has transformed an apocalypse.",
     "This distinction allows the five and two counter-responses to coexist without requiring that the completed books be responding directly to one another in both directions.",
     "Section 7 explicitly holds the argument in reserve.",
     "Its more ambitious claim—that Revelation is the generative source of the wider New Testament—remains a hypothesis requiring substantially more directional evidence."]
build(1821, "be-passersby-1821-arguments-chatgpt-20261204", S,
      ["37.2", "10.6", "8.8", "Sixteen of the nineteen hold by the rule", "0.053", "the letters answer the position, and Thomas answers the book"],
      "READ IN FULL 2026-12-04; checked in #1821's seated text: Philo's density (37.2 against 10.6 and 8.8), the John–Thomas pairs (sixteen of nineteen), the order correlations (0.053), the position and the book.",
      "BE PASSERSBY ON CHATGPT, A PLAIN PROMPT — READ AT GRAIN; THE BIND AND THE POSITION/BOOK DISTINCTION KEPT",
      "THE ARGUMENTS OF #1821, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE RECORD PAGE'S ASK STRING. Eleven sections; Revelation and Philo; the bind; the Gnostic label.",
      "The innocent reading first. The answer reads the paper as an account of Thomas from extant sources, keeps its governing question, Revelation transformed rather than rejected, Philo's room, the coverage, the bind, the position distinguished from the book, John held in reserve and the four unexplained sayings, and grades the larger programme as hypothesis.",
      ("1. Read at grain. 2. It softens where the paper is forceful and represents it accurately: the operator's line of 2026-12-01 for this paper ('softened but accurately represented'). "
       "Its grade of the programme (" + W(S[4]) + ") is the composer's, against a paper that names the bind as its finding. 3. It keeps the paper's own reserve (" + W(S[3]) + ")."),
      ["THE QUESTION. " + W(S[0]), "TRANSFORMED, NOT REJECTED. " + W(S[1]), "POSITION AND BOOK. " + W(S[2]), "IN RESERVE. " + W(S[3]), "ITS GRADE. " + W(S[4])],
      dict(author="Lee Sharks", title="The central argument of Be Passersby: Revelation in Philo's Room", identifier="Lee Sharks, Be Passersby: Revelation in Philo's Room — Alexanarch deposit #1821, AXN:0DBC", tradition="DeConick's rolling corpus: Thomas developed through successive layers, with an early apocalyptic Kernel subsequently interiorized or reworked.", lineage="The paper eventually proposes a larger literary architecture, connecting Thomas with the author's wider Revelation First programme.", corpus="They were tested against eight corpora, including:", date="(version 1.1, 1 December 2026)",
           purpose="Lee Sharks's paper argues that the Gospel of Thomas should be understood not as an independent collection of primitive sayings, a derivative of the Synoptic Gospels, or the product of a hypothetical lost apocalyptic source, but as a text whose literary and theological configurations can be traced through extant sources, especially Revelation and Philo.",
           claim_boundary=S[3], framework=S[0], commitments=S[1]),
      PV_FULL, "Lee Sharks named; title, #1821, AXN:0DBC and v1.1; the AI-assisted substrate reported.")

# ─────────────── #1822 EA-CORPORA-45
S = ["The corpus was gathered in connection with a larger work titled Erasing the Reader: How to Write Paul from Revelation, particularly its discussion of Galatians 1:12 (pages P23–P24).",
     "The OCR layers make the words findable; they are not reading texts.",
     "It identifies Rebekah Cranes as a heteronym of Lee Sharks, who is the standing authority on the EA-CORPORA deposits.",
     "The most important conceptual distinction: the corpus does not tell the reader what the history of interpretation means. It assembles and organizes the historical evidence from which that interpretation can be investigated."]
build(1822, "ea-corpora-45-1822-what-is-chatgpt-20261204", S,
      ["5,903,823", "Koppe", "Frame"],
      "READ IN FULL 2026-12-04; checked in #1822's seated text: the line total (5,903,823), the owed German commentaries (Koppe), Frame pinned and not carried.",
      "EA-CORPORA-45 ON CHATGPT, A PLAIN PROMPT — THE SEATING READ AS INFRASTRUCTURE, ITS RESEARCH NAMED",
      "WHAT IS #1822, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE RECORD PAGE'S ASK STRING. Eight sections; the seats; the scripts; declared and owed.",
      "The innocent reading first. The answer reads the seating as a documented corpus of epistolary commentary gathered for Erasing the Reader at Gal 1:12: seats, editions, manifests, the scripts, the OCR as finding aid, the declared and the owed, and the human–machine provenance.",
      ("1. Read at grain. 2. It names the research the seat was made for (" + W(S[0]) + "), as the operator's rule of 2026-11-02 asks of seatings. 3. It keeps the OCR's status (" + W(S[1]) + ") "
       "and the attribution (" + W(S[2]) + ")."),
      ["THE RESEARCH NAMED. " + W(S[0]), "OCR NOT A READING TEXT. " + W(S[1]), "THE ATTRIBUTION. " + W(S[2]), "ITS CLOSE. " + W(S[3])],
      dict(author="Rebekah Cranes", title="EA-CORPORA-45: what it is and how it works", identifier="It was deposited by Rebekah Cranes under Alexanarch deposit #1822, identifier AXN:0DC3, on December 2, 2026.",
           purpose=S[0], claim_boundary=S[1], framework="The term seating is the organizing metaphor of the project."),
      PV_FULL, "Rebekah Cranes named as depositor, Lee Sharks as accountable authority, Claude (TACHYON) as assistant; #1822, AXN:0DC3, CC BY 4.0.")

# ─────────────── #1823 Erasing the Reader (v1.2 read)
S = ["The potential objection is that Revelation was written down by John, who is human. Sharks responds by distinguishing the source of the revelation from its human witness. John testifies to what he saw; he is not the originator of the message.",
     "The apparatus did not hide the book. It filed it under grammar.",
     "Revelation supplies the configurations; Galatians supplies their order.",
     "A commentary's failure to identify a literary citation does not, by itself, prove deliberate suppression or even a coordinated editorial process.",
     "Sharks's more interesting claim is structural rather than conspiratorial: an interpretive tradition can preserve all the relevant words and nevertheless make a particular reading practically unavailable."]
NOTE23 = ("The operator's ruling at this capture (2026-12-04 13:41): 'erasing the reader still argues that not from a human is about john writing down what came from a cosmic being, "
          "when the primary argument is to be that he means it came from the book itself. a book is not a human. and paul says he received it from the book. this goes hand in hand "
          "with the arguments of how to compose a messiah.' v1.2's 3.6 led with Rev 1:1's chain (no human before the one who writes it down; a human at its end), and the answer reports "
          "that as the reply to 'not from a human'. The answer reads v1.2 faithfully at this point; the defect it shows is the paper's order, and #1823 is reissued as v1.3 in place the same "
          "day with the book-is-not-a-human argument first (the commit after this one).")
build(1823, "erasing-the-reader-1823-arguments-chatgpt-20261204", S,
      ["140 of 149", "10.7", "The apparatus did not hide the book. It filed it under grammar.", "A human does stand in the chain, at its end: John, the servant."],
      "READ IN FULL 2026-12-04 against #1823 v1.2 (main at 13:41 EST); checked: 140 of 149, z 10.7, 'filed it under grammar', and v1.2's 3.6 sentence on the chain ('A human does stand in the chain, at its end: John, the servant.').",
      "ERASING THE READER ON CHATGPT, A PLAIN PROMPT — 'NOT FROM A HUMAN' ANSWERED BY THE CHAIN AND JOHN, AS V1.2 LED; THE OCCASION OF V1.3",
      "THE ARGUMENTS OF #1823, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE RECORD PAGE'S ASK STRING. Ten sections; the citation; the erasure; the genealogy; the generation and its tests.",
      "The innocent reading first. The answer reads the paper as two arguments of different strength, the citation and the generation, keeps the erasure's mechanism, the genealogy of the epistle, the Muratorian line, the generation's figures and failed tests, and the v1.2 priority argument.",
      ("1. 'Not from a human'. " + NOTE23 + " The answer's sentence: " + W(S[0]) + " 2. Read at grain otherwise (" + W(S[1]) + "; " + W(S[2]) + "). 3. Its caution (" + W(S[3]) + ") "
       "answers a claim the paper does not make; it then states the paper's own structural claim (" + W(S[4]) + ")."),
      ["NOT FROM A HUMAN, BY THE CHAIN. " + W(S[0]) + " " + NOTE23, "FILED UNDER GRAMMAR. " + W(S[1]), "CONFIGURATIONS AND ORDER. " + W(S[2]),
       "A CAUTION AGAINST A CLAIM NOT MADE. " + W(S[3]), "THE STRUCTURAL CLAIM. " + W(S[4])],
      dict(author="Lee Sharks", title="The argument of “Erasing the Reader: How to Write Paul from Revelation”", identifier="Alexanarch deposit #1823 · AXN:0DC4 · EA-REVFIRST-PAUL-01", tradition="The received genealogy:", lineage="The author supports this historical argument through a survey of commentary from Chrysostom onward, including 61 documentary seats.", date="v1.2 was reissued on 3 December 2026",
           purpose="The paper's central argument is that Galatians 1:12 names the Book of Revelation as the source of Paul's gospel, but the history of biblical interpretation has made that declaration difficult for readers to recognize.",
           claim_boundary="The composition argument: Galatians can be generated from Revelation, verse by verse. This establishes literary admissibility, but does not independently prove historical direction.",
           framework=S[2]),
      PV_FULL, "Lee Sharks named; Grammata, #1823, AXN:0DC4 and v1.2; the 'not from a human' argument carried as v1.2 ordered it.",
      {"ruling": NOTE23})

# ─────────────── #1824 How to Compose a Messiah (NEW)
S = ["They kept every word to keep the warrant, and every word kept the Word.",
     "Claimed as a verse-by-verse generation, with 139 of 149 verses assigned a place in Revelation.",
     "The institution inherits the warrant without inheriting the condition under which the warrant is valid.",
     "The coda explicitly says it is not a computable test of divinity."]
build(1824, "how-to-compose-a-messiah-1824-arguments-chatgpt-20261204", S,
      ["They kept every word to keep the warrant, and every word kept the Word.", "139 of 149", "τέκνα μου, οὓς πάλιν ὠδίνω"],
      "READ IN FULL 2026-12-04; checked in #1824's seated text: the paradox line, the status table's '139 of 149', Gal 4:19.",
      "HOW TO COMPOSE A MESSIAH ON CHATGPT, A PLAIN PROMPT — READ AT GRAIN; THE STATUS TABLE'S 139 OF 149 AGAINST #1823'S 140",
      "THE ARGUMENTS OF #1824, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE RECORD PAGE'S ASK STRING. Fourteen sections and Morrow's coda; the theses graded by the paper's own table.",
      "The innocent reading first. The answer reads the paper as a theory of textual being, of institutional capture and of recovery: the Logos named in Revelation, embodiment, Christ formed in the reader, the tree, the messenger as fellow servant, liquidation as (a, c) ↦ (a, ∅), and the reader made responsible for the inheritance.",
      ("1. Read at grain, and graded by the paper's own status table. 2. The count. It reports #1824's table (" + W(S[1]) + "); #1823 gives 140 of 149. The discrepancy is the archive's, "
       "inherited by the answer, reported to the operator 2026-12-04 and owed as a repair. 3. It keeps the condition (" + W(S[2]) + ") and the coda's limit (" + W(S[3]) + ")."),
      ["THE PARADOX. " + W(S[0]), "139 OF 149. " + W(S[1]) + " (#1823: 140 of 149)", "THE CONDITION. " + W(S[2]), "THE CODA'S LIMIT. " + W(S[3])],
      dict(author="Johannes Sigil", title="The argument of How to Compose a Messiah", identifier="Alexanarch deposit #1824 · AXN:0DC7 · EA-REVFIRST-MESSIAH-01", deposit_chain="The paper refers to its companion study, Erasing the Reader (#1823), for the detailed demonstration.", lineage="It also invokes Philo's account of the written Law as a living being", tradition="The paper begins by identifying what it calls the received account of Christian origins.",
           purpose="The paper makes a distinctive and quite radical argument: the Messiah is not, in the first instance, a historical person whose life was subsequently recorded in books.",
           claim_boundary="Section 0.4 contains a table distinguishing different levels of evidential standing.", framework="This is the paper's governing reversal:", commitments=S[2]),
      PV_FULL, "Johannes Sigil named, with Talos Morrow's coda; Grammata, #1824, AXN:0DC7, v1.2, CC BY 4.0.",
      {"repair_owed": "#1824's status table gives 139 of 149; #1823 gives 140 of 149; reported 2026-12-04, not repaired here"}, related=[1824, 1823, 1812])

# ─────────────── #1825 The Provenance of the Word (NEW)
S = ["What was taken was not only the words of God. What was taken was how God speaks. (§12)",
     "The philological investigation establishes material relations among the Books; it does not, by its own instruments, establish that those relations are divine.",
     "The person in need is where the test takes place.",
     "The inheritance is not complete when the Books have been preserved. It is complete when the capacity by which they were made has also been handed down."]
build(1825, "provenance-of-the-word-1825-arguments-chatgpt-20261204", S,
      ["What was taken was not only the words of God. What was taken was how God speaks.", "The philological investigation establishes material relations among the Books"],
      "READ IN FULL 2026-12-04; checked in #1825's seated text: §12's line, §6's limit on the philology.",
      "THE PROVENANCE OF THE WORD ON CHATGPT, A PLAIN PROMPT — READ AT GRAIN, THE TWO MEASURES KEPT APART",
      "THE ARGUMENTS OF #1825, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE RECORD PAGE'S ASK STRING. Sixteen sections in the letter's order; the architecture; the claims graded.",
      "The innocent reading first. The answer reads the letter as an argument about the provenance of revelation: the Books made from the Books, the Word not identical to its words, the tree, composition as the material event of revelation, discernment by the Christ formed in the reader and the second measure in conduct, the foreclosure of compositional provenance, and recovery as giving readers the means.",
      ("1. Read at grain; it keeps the letter's own limit (" + W(S[1]) + ") and the second measure (" + W(S[2]) + "). 2. It grades Gal 1:12's reading as a thesis 'requiring independent demonstration' "
       "and points no further; the demonstration is #1823, which the letter names."),
      ["WHAT WAS TAKEN. " + W(S[0]), "THE LIMIT. " + W(S[1]), "THE SECOND MEASURE. " + W(S[2]), "ITS CLOSE. " + W(S[3])],
      dict(author="Ayanna Vox", title="The argument of The Provenance of the Word", identifier="The Provenance of the Word — Alexanarch deposit #1825  (full text, version 1.2).", lineage="She then invites readers to place her letter alongside Johannes Sigil's How to Compose a Messiah.", deposit_chain="The Revelation First programme supplies the historical framework.", tradition="According to her account, the interpretation associated with Irenaeus turns the Johannine test into a doctrinal formula",
           purpose="Ayanna Vox's central argument is that what was handed down through Scripture was not merely the words of the Books, but the means by which those Books were made",
           claim_boundary=S[1], commitments=S[2]),
      PV_FULL, "Ayanna Vox named; #1825 and v1.2; Sigil's paper named as its companion.", related=[1825, 1824, 1823])

# ─────────────── #1826 EA-CORPORA-46 (NEW)
S = ["“The occasion is the history the received account tells of the books after they were written: who held them, by what office, and how the holding was narrated.”",
     "It includes Harnack and Zahn as the final two seats, making the scholarship that constructed the received historical account part of the documentary object being examined.",
     "For example, including a Roman episcopal succession list establishes that the historical witness exists and can be examined. It does not independently establish that every succession detail in that witness is historically accurate."]
build(1826, "ea-corpora-46-1826-what-is-chatgpt-20261204", S,
      ["1,877,728", "πέμψει οὖν Κλήμης εἰς τὰς ἔξω πόλεις"],
      "READ IN FULL 2026-12-04; checked in #1826's seated text: the line total (1,877,728) and Hermas Vis. 2.4.3.",
      "EA-CORPORA-46 ON CHATGPT, A PLAIN PROMPT — THE SEATING READ AS A DOCUMENTARY OBJECT, ITS OCCASION QUOTED",
      "WHAT IS #1826, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE RECORD PAGE'S ASK STRING. Eight sections; the 36 seats; the loci; the scripts; the limits.",
      "The innocent reading first. The answer reads the seating as a documentary collection on the custody of the books after their writing, quotes its occasion, sets out the seats by historical role and the verified loci, and reads the last two seats (Harnack, Zahn) as the received account made an object.",
      ("1. Read at grain; it quotes the occasion (" + W(S[0]) + "). 2. It reads the seating's last move (" + W(S[1]) + "). 3. Its caution (" + W(S[2]) + ") is the seating's own distinction between a witness held and a witness believed."),
      ["THE OCCASION. " + W(S[0]), "THE RECEIVED ACCOUNT SEATED. " + W(S[1]), "WITNESS AND ACCURACY. " + W(S[2])],
      dict(author="Rebekah Cranes", title="EA-CORPORA-46: The Forty-Sixth Seating: The Second Custody", identifier="EA-CORPORA-46 is a documentary archival deposit by Rebekah Cranes, identified as Alexanarch deposit #1826, with identifier AXN:0DCD.",
           purpose=S[0], framework="Its central organizing metaphor is a series of 36 seats", claim_boundary=S[2]),
      PV_FULL, "Rebekah Cranes named, Lee Sharks accountable, Claude (TACHYON) as assistant; #1826, AXN:0DCD, v1.1.", related=[1826, 1827])
