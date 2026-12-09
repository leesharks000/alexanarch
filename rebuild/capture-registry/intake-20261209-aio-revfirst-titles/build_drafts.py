#!/usr/bin/env python3
"""Drafts: Google AI Overview (expanded), the bare titles of #1819, #1820 and #1821 as queries, one answer each; received 2026-12-09 06:03 EST
(two as attachments, #1821 inline) with the operator's reading: 'published after and to fewer surfaces. i posted secret works ii to medium, too,
and the medium post wont surface on google' — set against secret-works-ii-1817-title-aio-20261209, seated the same morning. Seated under the
standing word (2026-12-03 06:58). Hand-read; spans asserted in the pastes; figures asserted in the seated texts.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, re, hashlib, pathlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s)
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
OP = ("2026-12-09 06:03 EST: 'published after and to fewer surfaces. i posted secret works ii to medium, too, and the medium post wont surface on google'; "
      "06:00, of the #1817 run: 'this is a retrieval block. it can only get snippets from academia. and surrounding work of the same time period, it can retrieve, if often through their captures'")
SW = "secret-works-ii-1817-title-aio-20261209"
SIZES = {n: len((ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8")) for n in (1812, 1816, 1817, 1819, 1820, 1821)}
assert all(SIZES[n] > 600_000 for n in (1812, 1816, 1817)) and all(SIZES[n] < 250_000 for n in (1819, 1820, 1821))
CONTRAST = ("The contrast the operator draws: #1817 (deposited 30 November, posted also to Academia.edu and Medium) was reached on the same surface only through Academia snippets (" + SW + "); "
            "this record, deposited the same week to fewer surfaces, is reached on alexanarch. Recorded alongside, as a measured property and not a cause: the record pages of #1812, #1816 and #1817 run "
            + ", ".join(f"{SIZES[n]:,}" for n in (1812, 1816, 1817)) + " bytes; those of #1819, #1820 and #1821 run " + ", ".join(f"{SIZES[n]:,}" for n in (1819, 1820, 1821)) + ".")

def atoms(**k):
    base = {x: None for x in ["author", "title", "date", "claim boundary", "tradition", "corpus", "framework", "purpose", "commitments", "lineage", "identifier", "deposit chain"]}
    base.update({x.replace("_", " "): v for x, v in k.items()}); return base

def build(n, slug, runfile, Q, prior, S, figs, at, inv, cites, per_note, mt, d_line, reading, analysis, findings):
    raw = (H / runfile).read_text(encoding="utf-8"); assert raw.count(Q) >= 2, n
    for s in S: assert s in raw, (n, s)
    for v in at.values(): assert v is None or v in raw, (n, v)
    for x in inv: assert x["span"] in raw, (n, x["span"])
    t = seat(n)
    for f in figs: assert f in t, (n, f)
    for c in cites: assert c[2].rstrip(". ") in raw, (n, c[2])
    assert not any((e.get("q") or "") == Q and e.get("surface") == "Google AI Overview" for e in CAPS.values())
    assert prior in CAPS
    a = raw.index("You said: ") + len("You said: ") + 2 * len(Q)
    T = ("[Google AI Overview, signed out, incognito (operator defaults of 2026-10-01 and 2026-10-14). The paste's 'AI Mode Conversation' heading is the Overview expanded (operator, 2026-10-18), "
         "recorded as surface. Received 2026-12-09 06:03 EST. The doubled echo of the query given once; source cards kept as pasted.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + raw[a:].strip())
    SHA = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    d = {"slug": slug, "date": "2026-12-09", "dates": ["2026-12-09"], "surface": "Google AI Overview", "surfaces": ["Google AI Overview"],
         "surface_basis": "Operator default of 2026-10-01 (every composition starts in Overview unless the operator says AI Mode); an 'AI Mode Conversation' heading on a paste is the Overview expanded (operator, 2026-10-18), recorded as surface.",
         "auth": "signed out, incognito", "auth_basis": "Operator default of 2026-10-14.", "ev": "paste", "turns": 1, "q": Q, "s": "Revelation First",
         "transcript": T, "transcript_raw": raw, "imgs": [],
         "transcript_class": "CAPTURE-TIME VERBATIM RECORD — the operator's paste of the Overview, expanded; source cards as pasted" + (" (Google redirect links kept as pasted)" if "google.com/goto" in raw else ", without URLs"),
         "transcript_complete": "One answer, complete as pasted, with its closing offer of three threads and its source cards.",
         "transcript_read": f"READ IN FULL 2026-12-09, by hand; every span asserted in the paste; its figures checked against #{n}'s seated text (data/texts/AXN-{REG[n]['hex']}-text.md)",
         "q_kind": f"the bare title of a record (#{n}) with its EA number, on Google AI Overview; NEW address on this surface. The record page's Ask string for #{n} on ChatGPT: {prior} (cross-surface, different address).",
         "related_deposits": [n, 1817],
         "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": f"the record named in the query (#{n}, creator Sharks, Lee). Recorded 2026-12-09."},
         "cites": len(cites),
         "cite_list": [{"n": i + 1, "site": s, "rel": rel, "url": None, "title": t_, "snip": None, "note": "source card as pasted; " + note} for i, (s, rel, t_, note) in enumerate(cites)],
         "per_v": {"author": True, "inst": True, "id": True, "src": True}, "per_note": per_note,
         "per_reading": {"target": n, "reached": {"kind": "same", "span": at.get("identifier") or at.get("title"), "basis": "the answer names the record and shows an alexanarch source for it"},
                         "atoms": atoms(**at), "src": True, "inversions": inv, "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
         "mt": mt, "d": d_line, "reading": reading, "analysis": analysis + " " + CONTRAST, "findings": findings,
         "longitudinal_priors": [prior, SW],
         "notes": {"operator": OP, "record_page_bytes": SIZES, "run_time": "before 2026-12-09 06:03 EST, when the paste was received; the paste carries no time of its own",
                   "source": f"rebuild/capture-registry/intake-20261209-aio-revfirst-titles/{runfile}, the paste unchanged (sha256 {SHA})"}}
    for f in findings:
        for q in re.findall(r"'([^']{25,}?)' — the Overview", f): assert q in raw, q
    (H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", slug, len(T))

# ---------- #1819 ----------
Q19 = "Parallelomania Is Reefer Madness: The Dead Sea Scrolls in Revelation and Matthew (EA-REVFIRST-SCROLLS-01)"
build(1819, "parallelomania-1819-title-aio-20261209", "run-1819-title-aio.txt", Q19, "parallelomania-1819-arguments-chatgpt-20261130",
 S=["archived as Alexanarch deposit #1819 / AXN:0DAE", "the Qumran meal texts score 8/9, outperforming competitors like Josephus (War 2.128–133 at 4/9) and Philo (De vita contemplativa at 3/9)",
    "22 initially sealed, 26 after four recorded corrections; vs. a 14.1% baseline in exchanged-scroll controls", "they share six: 1QSa, 1QHᵃ, 1QM, Damascus Document, 11Q19, and 1QpHab",
    "lower blind-reader scores when viewing the Last Supper in isolation (4/12 vs. Philo's 5/12)", "the fear of the diagnosis overshadowed actual examination of the texts",
    "evolved into an automatic disciplinary prohibition"],
 figs=["Twenty-two of twenty-six hold as sealed", "Twenty-six of twenty-six hold after four corrections", "The exchanged-scroll control accepts 14.1 per cent",
       "They share six: 1QSa, 1QHᵃ, 1QM, CD, 11Q19 and 1QpHab", "Philo's Therapeutae 5 of 12, the scroll and Josephus 4", "only 1QSa II 18's prohibition is restored",
       "| Josephus, *War* 2.128–133 |", "but that guy is a dumb fucking prick", "the field can reproduce a prohibition more reliably than the reading it would need to sustain it",
       "neither is a claim about who read whom, since no direction is tested on any row"],
 at={"author": "Lee Sharks", "title": Q19, "date": None, "claim boundary": "the fact that structural transformation alone does not establish the historical direction of transmission",
     "framework": "Lexical, Relational (configurations of people/objects), Operational (how the receiving text alters the structure), and Purposive",
     "purpose": "Revelation and the Gospel of Matthew actively transform specific literary structures from two different \"shelves\" of the Qumran library",
     "corpus": "1QSa, 1QHᵃ, 1QM, Damascus Document, 11Q19, and 1QpHab", "lineage": None, "identifier": "#1819 / AXN:0DAE", "commitments": None, "tradition": None, "deposit chain": None},
 inv=[],
 cites=[("www.alexanarch.org", "archive_controlled", "What are the arguments in “Parallelomania Is Reefer Madness ...", "a Capture Registry entry of 30 November (the ChatGPT run of the record's Ask string)"),
        ("Wikipedia", "third_party", "Parallelomania - Wikipedia", "the term's article"),
        ("www.revelationfirst.com", "archive_controlled", "Parallelomania Is Reefer Madness: The Dead Sea Scrolls in ...", "the paper's page on revelationfirst.com, 30 November")],
 per_note="Lee Sharks named; Grammata and Alexanarch named; #1819 and AXN:0DAE given; sources shown: a capture of the record, the revelationfirst.com page, Wikipedia. The record page itself not among the cards.",
 mt="PARALLELOMANIA ON THE AI OVERVIEW — THE RECORD'S FIGURES RIGHT TO THE NUMBER FROM ITS CAPTURE AND ITS REVELATIONFIRST PAGE; SANDMEL'S WORD READ AS A PROHIBITION, AS THE PAPER READS IT; THE DIRECTION CAVEAT KEPT AS THE PAPER KEEPS IT",
 d_line=("THE TITLE OF #1819, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, ONE ANSWER: Sandmel's 1962 address and the paper's reading of it, the four levels, the nine-member supper (8/9 against Josephus 4/9 and Philo 3/9), "
         "Revelation's 26 rows (22 sealed, 26 after four corrections, 14.1 per cent control), the failed prediction (six shared scrolls, not four), and the blind-reader 4/12 against Philo's 5/12 — all as the record states them. "
         "Reached through the record's ChatGPT capture of 30 November and its revelationfirst.com page; the record page itself is not among the cards."),
 reading=("The innocent reading first. Asked the title, the Overview gives the paper's critique, its method, its Matthew and Revelation findings and its stated limits, each in a short block. On that reading: a faithful summary at the grain of the paper's own figures."),
 analysis=("What the checks add. Every figure stands in the seated text: eight of nine on the sealed configuration, Josephus 4 and Philo 3 in the matrix, twenty-two of twenty-six sealed and twenty-six after four corrections, the exchanged-scroll control at 14.1 per cent, "
           "the failed prediction P3 (six shared scrolls: 1QSa, 1QHᵃ, 1QM, CD, 11Q19, 1QpHab), the blind readers' 4 and 5 of 12, and 1QSa II 18 as the one restored prohibition. Sandmel's word 'evolved into an automatic disciplinary prohibition' is the paper's own mechanism "
           "('the field can reproduce a prohibition more reliably than the reading it would need to sustain it'), and the direction caveat is the paper's ('no direction is tested on any row'). The paper's own verdict on the man it names stays out, as summaries leave it out; "
           "the operator, of ChatGPT on this record (2026-12-01), counted the softening of that verdict as alteration — here the verdict is not softened, it is absent. The answer reaches the record through a capture of it (30 November) and its revelationfirst.com page."),
 findings=["THE FIGURES, RIGHT. 'the Qumran meal texts score 8/9, outperforming competitors like Josephus (War 2.128–133 at 4/9) and Philo (De vita contemplativa at 3/9)' — the Overview; the matrix: 8, 4, 3.",
           "REVELATION'S ROWS, RIGHT. '22 initially sealed, 26 after four recorded corrections; vs. a 14.1% baseline in exchanged-scroll controls' — the Overview; the record: twenty-two of twenty-six sealed, twenty-six after four corrections, 14.1 per cent.",
           "THE FAILED PREDICTION KEPT. 'they share six: 1QSa, 1QHᵃ, 1QM, Damascus Document, 11Q19, and 1QpHab' — the Overview; the record reports P3 failed as it fell.",
           "THE BLIND READERS KEPT. 'lower blind-reader scores when viewing the Last Supper in isolation (4/12 vs. Philo's 5/12)' — the Overview.",
           "SANDMEL'S WORD AS THE PAPER READS IT. 'evolved into an automatic disciplinary prohibition' — the Overview; the record: the field reproduces a prohibition more reliably than the reading it would need.",
           "REACHED THROUGH A CAPTURE AND A FLEET PAGE. The alexanarch card is the capture of 30 November; the second is revelationfirst.com; the record page is not among the cards."])

# ---------- #1820 ----------
Q20 = "He Was Seen: A Philological Note on Irenaeus, Adversus haereses 5.30.3, and Why It Is Not Evidence for the Date of Revelation (EA-REVFIRST-IRENAEUS-01)"
S_AMB = "The Grammatical Ambiguity."
S_PILLAR = "This removes the primary external patristic pillar against an early (pre-AD 70) date for the Apocalypse."
build(1820, "he-was-seen-1820-title-aio-20261209", "run-1820-title-aio.txt", Q20, "he-was-seen-1820-arguments-chatgpt-20261201",
 S=["cataloged in the Crimson Hexagonal Archive (Record #1820)", "the note argues that this interpretation is forced", "it defends translating the verb as \"he [John] was seen\"", S_AMB, S_PILLAR,
    "the subject of ἑωράθη (\"was seen\") is unstated"],
 figs=["This note does not argue that the sentence is ambiguous. Ambiguity is the concession that leaves the pillar standing. It argues that the reading \"the vision was seen\" is forced.",
       "Cited as testimony to the date, it is not evidence.", "The note does not claim the vision-reading is impossible. It claims the reading is adopted without anything in the sentence that adopts it.",
       "including Revelation First (#202), whose own text calls it \"a late and ambiguous reception-history witness.\""],
 at={"author": None, "title": Q20, "date": "a December 1, 2026 philological paper", "claim boundary": None,
     "framework": "Because third-person singular verbs in Greek do not require an explicit pronoun, the subject of ἑωράθη (\"was seen\") is unstated.",
     "purpose": "The note examines the single patristic sentence traditionally used to anchor a late (c. AD 95) date for the Book of Revelation",
     "corpus": "Irenaeus’s Adversus haereses 5.30.3 (preserved in Greek by Eusebius in Historia ecclesiastica 3.18.3 and 5.8.6)", "lineage": "as part of the Revelation First research programme",
     "identifier": "Record #1820", "commitments": "the note argues that this interpretation is forced", "tradition": None, "deposit chain": None},
 inv=[{"atom": "claim boundary", "span": S_PILLAR, "record": "Cited as testimony to the date, it is not evidence. (0.3) — the note withdraws the sentence as evidence for a date; it argues no date. Revelation First ≠ Revelation Early (#202)."}],
 cites=[("Taylor Marshall", "third_party", "Irenaeus on the Date of the Book of Revelation - Taylor Marshall", "2008"),
        ("Marchtozion.com", "third_party", "Early Testimony to the Date of Revelation - Marchtozion.com", "2021"),
        ("www.alexanarch.org", "archive_controlled", "2026-12 — Month - Alexanarch", "the December month page of the browse section, dated 6 December"),
        ("James Bejon | Substack·Thoughts on Scripture", "third_party", "Irenaeus on the Date of Revelation", "26 July 2026"),
        ("www.alexanarch.org", "archive_controlled", "Revelation First: A Work Plan for Retrieval-Layer Theological ...", "a record of 17 June 2026"),
        ("www.alexanarch.org", "archive_controlled", "He Was Seen: A Philological Note on Irenaeus, Adversus haereses ...", "the record page, 1 December")],
 per_note="Author not named; Grammata, the Crimson Hexagonal Archive and the Revelation First programme named; Record #1820 given; the record page among the sources, with the December month page.",
 mt="HE WAS SEEN ON THE AI OVERVIEW — THE RECORD PAGE REACHED; THE THESIS RIGHT (THE VISION-READING FORCED, 'HE WAS SEEN' DEFENDED); FILED UNDER 'AMBIGUITY', WHICH THE NOTE REFUSES; AND A CONCLUSION FOR AN EARLY DATE THE NOTE DOES NOT DRAW",
 d_line=("THE TITLE OF #1820, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, ONE ANSWER: the sentence, its Greek, the unexpressed subject, and the thesis — the vision-reading is forced, 'he was seen' defended — right; reached on the record page and the December month page. "
         "The thesis is set under a heading 'The Grammatical Ambiguity', where the note opens by refusing ambiguity as the concession that leaves the pillar standing; and the answer closes that the reading 'removes the primary external patristic pillar against an early (pre-AD 70) date', "
         "where the note's claim is that the sentence is not evidence for the date."),
 reading=("The innocent reading first. Asked the title, the Overview identifies the note and its programme, gives the passage with its Greek, states the unexpressed subject, and gives the note's thesis and its consequence for dating. On that reading: an accurate summary with a reasonable inference at its end."),
 analysis=("What the checks add. (1) The thesis is right, and stated with the note's force: 'the note argues that this interpretation is forced' and 'defends translating the verb as \"he [John] was seen\"' — where ChatGPT, on 1 December, gave the Greek as permitting a second reading (the operator: 'the forced reading is secondary. and forced'). "
           "(2) The heading under which it is set, 'The Grammatical Ambiguity', is the frame the note refuses at 0.2: 'This note does not argue that the sentence is ambiguous. Ambiguity is the concession that leaves the pillar standing.' The body is right and the label takes back part of it. "
           "(3) The close carries the note past its claim. 'This removes the primary external patristic pillar against an early (pre-AD 70) date' — the note's claim is that the sentence, cited as testimony to the date, is not evidence; it argues no date, and the programme it belongs to holds Revelation First apart from Revelation Early (#202). "
           "(4) The record page is reached (1 December), with the December month page (6 December) and the programme's work plan of June."),
 findings=["THE THESIS, RIGHT. 'the note argues that this interpretation is forced' — the Overview; the note: 'It argues that the reading \"the vision was seen\" is forced.'",
           "THE FRAME IT REFUSES, AS A HEADING. 'The Grammatical Ambiguity.' — the Overview's heading; the note, 0.2: 'This note does not argue that the sentence is ambiguous.'",
           "A DATE THE NOTE DOES NOT ARGUE. 'This removes the primary external patristic pillar against an early (pre-AD 70) date for the Apocalypse.' — the Overview; the note: 'Cited as testimony to the date, it is not evidence.'",
           "THE RECORD REACHED. The record page (1 December) and the December month page (6 December) among the cards."])

# ---------- #1821 ----------
Q21 = "Be Passersby: Revelation in Philo's Room — The Gospel of Thomas from Extant Sources (EA-REVFIRST-THOMAS-01)"
build(1821, "be-passersby-1821-title-aio-20261209", "run-1821-title-aio.txt", Q21, "be-passersby-1821-arguments-chatgpt-20261201",
 S=["archived as [Alexanarch deposit #1821]", "(\"texts that can be opened\")", "Before presenting its constructive model, the paper outlines standard scholarly hypotheses",
    "which posits an early apocalyptic Aramaic kernel", "DESIGN-BASELINE`, `DESIGN-COMPOSITION`, `DESIGN-JEWISH`, `DESIGN-REVDIR`", "(EA-REVFIRST-GTH-01)"],
 figs=["What happens to the account when only texts that can be opened are admitted?", "The configurations of Thomas that Revelation lacks are Philo's.", "DESIGN-BASELINE.sealed.md", "DESIGN-COMPOSITION.sealed.md",
       "DESIGN-JEWISH.sealed.md", "DESIGN-REVDIR.sealed.md", "the word that let them was \"gnostic\""],
 at={"author": None, "title": Q21, "date": "a December 1, 2026 philological paper", "claim boundary": None, "tradition": None,
     "framework": "if only historically attested, extant texts (\"texts that can be opened\") are admitted as sources",
     "purpose": "The paper examines how the Gospel of Thomas could have been composed", "corpus": None,
     "lineage": "from the Revelation First programme", "identifier": "Alexanarch deposit #1821", "commitments": None, "deposit chain": "(EA-REVFIRST-GTH-01)"},
 inv=[],
 cites=[("www.alexanarch.org", "archive_controlled", "2026-12 — Month - Alexanarch", "the December month page, 6 December; the answer's inline links also go to the record and to the Revelation First working directory"),
        ("Early Christian Writings", "third_party", "Gospel of Thomas Saying 42 - GospelThomas.com", "saying 42"),
        ("gnosis.study", "third_party", "The Original gospel of Thomas in Translation", "DeConick 2006")],
 per_note="Author not named; Grammata, Alexanarch and the Revelation First programme named; #1821 given with a link; the working directory linked; the companion Greek Thomas (EA-REVFIRST-GTH-01, #1835) named.",
 mt="BE PASSERSBY ON THE AI OVERVIEW — THE RECORD LINKED, ITS QUESTION RIGHT ('TEXTS THAT CAN BE OPENED'), ITS SEALED DESIGNS NAMED; ITS FINDINGS NOT GIVEN: THE CONSTRUCTIVE MODEL ANNOUNCED AND NOT STATED",
 d_line=("THE TITLE OF #1821, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, ONE ANSWER: the record linked, the question right in the paper's words ('texts that can be opened'), the title's saying (42), the received hypotheses, the sealed design files by name, and the companion works. "
         "The paper's findings — Philo's room (the configurations Thomas has and Revelation lacks are Philo's), the operators, the reading of 'gnostic' as the word that let readers pass it by — are not given; 'its constructive model' is announced and not stated."),
 reading=("The innocent reading first. Asked the title, the Overview identifies the paper and its programme, states its question, glosses the title, sets it among the received accounts, and points to its working files and companions. On that reading: an accurate orientation to the paper."),
 analysis=("What the checks add. (1) The question is right in the paper's words ('What happens to the account when only texts that can be opened are admitted?'), and the four sealed designs it names stand in the paper by file. (2) It stops at the question. 'Before presenting its constructive model, the paper outlines standard scholarly hypotheses' — "
           "the model is not presented: the paper's first finding ('The configurations of Thomas that Revelation lacks are Philo's'), its operators on Revelation's members and its account of 'gnostic' as the word that let readers pass the book by are absent. "
           "(3) 'which posits an early apocalyptic Aramaic kernel' is a gloss on DeConick that the paper does not make; the paper names her rolling corpus and gives no kernel language. (4) The record and the working directory are linked; the source cards are the December month page and two outside pages."),
 findings=["THE QUESTION, IN THE PAPER'S WORDS. '(\"texts that can be opened\")' — the Overview; the paper: 'What happens to the account when only texts that can be opened are admitted?'",
           "THE MODEL ANNOUNCED, NOT GIVEN. 'Before presenting its constructive model, the paper outlines standard scholarly hypotheses' — the Overview; Philo's room, the operators and the reading of 'gnostic' do not appear.",
           "A GLOSS NOT THE PAPER'S. 'which posits an early apocalyptic Aramaic kernel' — the Overview, of DeConick; the paper has no kernel language.",
           "THE RECORD AND ITS FILES REACHED. #1821 linked; DESIGN-BASELINE, -COMPOSITION, -JEWISH, -REVDIR named as in the paper."])
