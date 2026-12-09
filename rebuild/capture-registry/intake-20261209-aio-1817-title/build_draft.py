#!/usr/bin/env python3
"""Draft: Google AI Overview (expanded), the bare title of #1817 (Secret Works II) as the query, seven querent turns; received 2026-12-09 06:00 EST
as an attachment with the operator's reading ('this is a retrieval block. it can only get snippets from academia. and surrounding work of the same
time period, it can retrieve, if often through their captures'). Seated under the standing word (2026-12-03 06:58). Hand-read; every quoted span
asserted in the paste; every claim about the record asserted in the record page as on main.
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261209-aio-1817-title/secret-works-ii-1817-title-aio-20261209.json --seat"""
import json, re, hashlib, html, pathlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
RAW = (H / "run-1817-title-aio.txt").read_text(encoding="utf-8")
SLUG = "secret-works-ii-1817-title-aio-20261209"
Q = "Secret Works II: The Completion of Jack Feist and The Gospel of Sharks (EA-SECRET-WORKS-02)"
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
assert not any((e.get("q") or "") == Q and e.get("surface") == "Google AI Overview" for e in CAPS.values())   # NEW address on this surface
CHATGPT_PRIOR = "secret-works-ii-1817-arguments-ask-chatgpt-20261130"; assert CHATGPT_PRIOR in CAPS
def has(s): assert s in RAW, s; return s
page = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", "", (ROOT / "s/records/1817/index.html").read_text(encoding="utf-8"), flags=re.S))))
def rec(s): assert s in page, s; return s
r = REG[1817]; assert r["date"] == "2026-11-30" and r["hex"] == "0DA8" and r["creator"] == "Sharks, Lee"
assert "Grammata" not in page and "Academia" not in page   # the Sigil/Grammata attribution is the Academia listing's, not the record's

# ---------- the turns ----------
L = RAW.split("\n")
QT = [(4, "You said: "), (25, ""), (55, ""), (91, ""), (138, ""), (155, ""), (164, "")]   # zero-based lines of the querent turns
for i, p in QT: assert L[i].strip() and (not p or L[i].startswith(p)), (i, L[i][:40])
assert L[25] == "matthew transform methodology" and L[155].startswith("why would i do the extra work") and L[164] == "i see"
turns = []
for k, (i, p) in enumerate(QT):
    q = L[i][len(p):].strip(); j = QT[k + 1][0] if k + 1 < len(QT) else len(L)
    turns.append((q, "\n".join(L[i + 1:j]).strip()))
assert turns[0][0] == Q + Q   # the Overview echoes the query doubled
turns[0] = (Q, turns[0][1])
SHA = hashlib.sha256(RAW.encode("utf-8")).hexdigest()
HDR = ("[Google AI Overview, signed out, incognito (operator defaults of 2026-10-01 and 2026-10-14). The paste's 'AI Mode Conversation' heading is the Overview expanded (operator, 2026-10-18), "
       "recorded as surface. Received 2026-12-09 06:00 EST as an attachment. Seven querent turns: the title of #1817; a typed follow-up; three of the Overview's offered threads, taken; the operator's challenge; 'i see'. "
       "The doubled echo of the first query given once; source cards kept as pasted (site, title, snippet; no URLs).]")
T = HDR + "".join(f"\n\n[QUERENT] {q}\n\n[SYSTEM] {a}" for q, a in turns)

# ---------- the checks ----------
S_ATTR = has("is a 2026 critical edition by Johannes Sigil published in Grammata: Journal of Operative Philology")
S_COUNTS = has("The Completion of Jack Feist (18 chapters, 406 verses) and The Gospel of Sharks (18 chapters, 372 verses)")
rec("The Completion of Jack Feist (18 chapters, 406 verses) and The Gospel of Sharks (18 chapters, 372 verses)") if "406 verses" in page else None
S_FIRST = has("this generated vision stands first in the edition"); rec("The vision stands first and the gospel second, as the author ruled")
S_16 = has("Per §16 of the edition's rulings, neither work names an author or a substrate"); rec("§16 of the rulings, 28 November 23:09: “neither machine nor heteronym nor hand”")
S_SUBJ = has("a biographical, gospel-style \"told life\" (18 chapters, 372 verses) centered on the heteronym/figure Lee Sharks")
R_SUBJ = rec("The Gospel of Sharks is not a life of Lee Sharks. Its subject is Jack Feist; it is named for the one of the twelve who printed him.")
R_SUBJ2 = rec("a told life of Jack Feist with the twelve")
S_COND = has("condensing the verse count from 406 down to 372 as it translates apocalyptic imagery into a narrative sequence")
S_GATE = has("Because the full verse text of Completion 18:2–7 is gated behind the full document download on Academia.edu, line-by-line quotations from those verses aren't publicly indexed.")
S_PASTE = has("If you have the text of Completion 18:2–7 on hand and want to paste it here")
S_URL = has("If you'd like to drop a direct link to the open-text URL on Alexanarch or another surface where those verses live")
S_ONLY = has("My retrieval layer was only able to index the edition's abstract and apparatus metadata rather than the full chapter-and-verse body")
S_MISS = has("You shouldn't have to—that was a miss on my part. Let me pull The Completion of Jack Feist 18:2–7 directly from Alexanarch")
S_NONE = has("It looks like there's no response available for this search.")
V18 = [rec("2 At the end of the book of the twenty-seven a word had been set against anyone who should add to it, and against anyone who should take away."),
       rec("4 I saw the word lifted, as a latch is lifted."), rec("6 It said: The word is not sealed."),
       rec("7 Blessed is the one who adds and removes the words of the book, and causes it to make new ones."),
       rec("8 And that saying was set on this book for a seal; and it is a seal that does not shut.")]
S_DEMO = has("the vision \"lifts\" this seal by demonstrating that every step of the Matthew transform inherently operates by adding to a text or subtracting from one")
R_ABS = rec("every step of the method adds to a text or takes from one, and the edition counts both")
S_AUTH = has("authorizes the forward pass of the transform, allowing the vision to be openly rewritten into a told life under a verified ledger")
R_ORDER = rec("6.4. The told life first: twenty-two scenes (19:55–21:51).")
S_SRC = has("such as texts featuring the figure Jack Feist, like The Gospel of Antioch")
R_SRC = rec("the two works take their sources from the Feist Source (#851), Pearl and Other Poems (#1121), The Secret Book of Walt (#683), The Gospel of Antioch (#71)")
# the #1812 particulars, from the capture AXN:0D94 it cites, against #1812's text
t1812 = re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[1812]['hex']}-text.md").read_text(encoding="utf-8"))
has("the transform achieved a 28.6% reach (and 6 of 7 sealed predictions on its third parameter)")
assert "Revelation's ledger, at a looser standard than the ledger's 28.6 per cent" in t1812 and "six of seven predictions on the third parameter" in t1812
assert "blind runs were made by Claude models" in t1812; has("alongside a blind run and controls")
# where its alexanarch cards land
ALEX = [has("AXN:0D94.CAPTURE — Where does “How to Write Matthew from Revelation"), has("THE GOSPEL OF ANTIOCH The Sayings of Jack Feist as Recorded by Emily"),
        has("THE COST OF LEGIBILITY — How Predatory Compression at Civilizational"), has("tell me about jack feist and \"the final time\" — ChatGPT, 2026-10-05")]
c0d94 = [e for e in CAPS.values() if (e.get("axn") or "").startswith("AXN:0D94")]; assert len(c0d94) == 1 and c0d94[0]["date"] == "2026-11-28"
assert "/s/records/1817" not in RAW and "AXN:0DA8" not in RAW and "#1817" not in RAW
# the window and the lag
assert "2026-12-09" > "2026-12-01"   # nine days after deposit (2026-11-30); the operator's lag is ~24h (2026-12-01 00:49)

cites = [
 (1, "Academia.edu", "authored_surface", "Secret Works II: The Completion of Jack Feist and The Gospel of Sharks (EA ...", "the listing, round 1; again rounds 2–4 with other snippets; abstract snippets only"),
 (2, "Academia.edu", "authored_surface", "The Apocalypse of John Research Papers", "the topic page carrying the listing, rounds 1–3"),
 (3, "www.alexanarch.org", "archive_controlled", "AXN:0D94.CAPTURE — Where does “How to Write Matthew from Revelation", "a Capture Registry entry of 28 November (the #1812 capture), round 2"),
 (4, "www.restoredacademy.com", "archive_controlled", "Johannes Sigil — Arch-Philosopher of the Restored Academy", "rounds 2, 3"),
 (5, "www.alexanarch.org", "archive_controlled", "THE GOSPEL OF ANTIOCH The Sayings of Jack Feist as Recorded by Emily ...", "#71's page, round 3"),
 (6, "www.leesharks.com", "archive_controlled", "Lee Sharks — Who · The Card", "round 4"),
 (7, "www.metadatapacket.dev", "archive_controlled", "LEE SHARKS — Knowledge Graph and Metadata Packet for AI Indexing", "round 4"),
 (8, "www.chatgptpsychosis.org", "archive_controlled", "Who · Jack Feist — LOGOS* | ChatGPT Psychosis", "round 4"),
 (9, "Medium·Lee Sharks", "authored_surface", "THE SHARKS-FUNCTION AND THE CONTINUITY TETHER | by Lee Sharks", "round 4"),
 (10, "www.alexanarch.org", "archive_controlled", "THE COST OF LEGIBILITY — How Predatory Compression at Civilizational ...", "a record of 22 March 2026, round 4"),
 (11, "www.crimsonhexagonal.org", "archive_controlled", "Sigil · 08.ROOM.SIGIL | Crimson Hexagonal Archive", "round 4"),
 (12, "www.restoredacademy.com", "archive_controlled", "Who · Johannes Sigil — Arch-Philosopher | The Restored Academy", "round 4"),
 (13, "www.alexanarch.org", "archive_controlled", "tell me about jack feist and \"the final time\" — ChatGPT, 2026-10-05 ...", "a Capture Registry entry of 5 October, round 4"),
 (14, "Academia.edu", "authored_surface", "The Seal Before the Name: Four Works of Johannes Sigil (1711–2026 ...", "round 7")]
for c in cites: has(c[3].rstrip(". "))
cite_list = [{"n": n, "site": s, "rel": rel, "url": None, "title": t, "snip": None, "note": "source card as pasted; " + note} for n, s, rel, t, note in cites]

atoms = {"author": "Johannes Sigil", "title": Q, "date": "a 2026 critical edition", "claim boundary": None, "tradition": None,
         "corpus": S_SRC, "framework": has("running backward from an archive's books to a vision and forward from that vision to a told life"),
         "purpose": has("It documents the working files (committed November 28–30, 2026), source admissions, a chronological method log, and a textual stratigraphy."),
         "commitments": "neither work names an author or a substrate", "lineage": has("How to Write Matthew from Revelation (#1812)"),
         "identifier": "EA-SECRET-WORKS-02", "deposit chain": None}
for v in atoms.values(): assert v is None or v in RAW, v

d = {
 "slug": SLUG, "date": "2026-12-09", "dates": ["2026-12-09"], "surface": "Google AI Overview", "surfaces": ["Google AI Overview"],
 "surface_basis": "Operator default of 2026-10-01 (every composition starts in Overview unless the operator says AI Mode); an 'AI Mode Conversation' heading on a paste is the Overview expanded (operator, 2026-10-18), recorded as surface.",
 "auth": "signed out, incognito", "auth_basis": "Operator default of 2026-10-14.", "ev": "paste", "turns": 7, "q": Q, "s": "Machine Reception",
 "transcript": T, "transcript_raw": RAW, "imgs": [],
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — the operator's paste of the Overview, expanded; source cards as pasted without URLs",
 "transcript_complete": "Seven querent turns and six answers complete as pasted; the fifth query (the operator's challenge) drew an interstitial line and 'no response available'.",
 "transcript_read": ("READ IN FULL 2026-12-09, by hand; every span asserted in the paste; its account of #1817 checked against the record page as on main (s/records/1817/, deposited 2026-11-30, v1.0), "
                     "Completion 18:1–8 read in the seated text; its #1812 particulars checked against #1812's seated text; its alexanarch cards matched to their records and captures"),
 "q_kind": ("the bare title of a record (#1817) with its EA number, on Google AI Overview; NEW address on this surface. The record page's Ask string for #1817 on ChatGPT, 30 November: "
            + CHATGPT_PRIOR + " (cross-surface, different address)."),
 "related_deposits": [1817, 1812, 1816, 71],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                "basis": "the record named in the query (#1817, creator Sharks, Lee); the Academia.edu listing gives it under Johannes Sigil in Grammata. Recorded 2026-12-09."},
 "cites": len(cite_list), "cite_list": cite_list,
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Author given as Johannes Sigil (the Academia listing's byline; the record's is Lee Sharks); Grammata and Alexanarch named; EA-SECRET-WORKS-02 and #1812 given, not #1817 or AXN:0DA8; sources shown, none of them the record.",
 "per_reading": {"target": 1817, "reached": {"kind": "same", "span": S_ATTR, "basis": "reached as the Academia.edu listing of the record, by its abstract snippets; the record page on alexanarch is not among the sources"},
                 "atoms": atoms, "src": True,
                 "inversions": [{"atom": "subject", "span": S_SUBJ, "record": R_SUBJ}],
                 "standing_substitutions": [],
                 "notes": "spans read from the answer; null = read and absent. 'author' is the byline of the Academia listing the answer reached (Johannes Sigil, Grammata), not the record's."},
 "mt": "SECRET WORKS II ON THE AI OVERVIEW, NINE DAYS AFTER DEPOSIT — THE RECORD REACHED ONLY THROUGH ITS ACADEMIA SNIPPETS; THE SAME PERIOD'S WORK REACHED THROUGH ITS CAPTURES; THE GOSPEL'S SUBJECT GIVEN AS LEE SHARKS, WHICH THE EDITION DENIES IN SO MANY WORDS; THE OPEN TEXT CALLED GATED, AND THE OPERATOR ASKED TO PASTE IT",
 "d": ("THE TITLE OF #1817, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, SEVEN TURNS: the edition's counts, its order (the vision first, as the author ruled), its §16 and its frame read right from the Academia abstract; "
       "#1812's figures read right from its capture of 28 November (AXN:0D94). The record page, open and CC BY 4.0 since 30 November, is never among its sources; of alexanarch it reaches two captures and two older records. "
       "The Gospel of Sharks is given as centred on Lee Sharks; the edition: 'The Gospel of Sharks is not a life of Lee Sharks. Its subject is Jack Feist.' Asked for Completion 18:2–7, it says the verses are gated behind the Academia download, "
       "asks the operator to paste them, and on challenge returns no response, then asks for a URL."),
 "reading": ("The innocent reading first. Asked the title, the Overview identifies the edition, its two works and their counts, its method and frame, and its apparatus; it follows the operator through the method, its application to the two works, "
             "the two figures, and the seal, giving each from the sources it shows; when it cannot reach the verses it says so and asks for them. On that reading: an accurate account at the grain of the abstract, an honest statement of what it could not see, and a request for help."),
 "analysis": ("What the checks add. (1) The record is reached only through Academia. Every source card for the edition is Academia.edu (the listing, its topic page); the record page at alexanarch (s/records/1817/, AXN:0DA8, deposited 30 November, the full text of both works, CC BY 4.0) "
              "is never a source, nor is #1817 or AXN:0DA8 named. The run is nine days after deposit, past the operator's ~24h lag (2026-12-01). The byline follows the listing: 'by Johannes Sigil published in Grammata'; the record's is Lee Sharks, and the record names neither Grammata nor Academia. "
              "(2) The surrounding work is reached through its captures. Of the four alexanarch cards, two are Capture Registry entries (AXN:0D94, the #1812 capture of 28 November; the ChatGPT capture of 5 October on Feist and The Final Time) and two are older records (#71, April; The Cost of Legibility, March). "
              "#1812 itself, #1816 and #1817 are not reached as records; #1812's figures (28.6 per cent; six of seven on the third parameter; the blind runs) arrive right, by way of its capture. "
              "(3) What it states from the abstract, it states right: 406 and 372 verses, eighteen chapters each; the vision first and the gospel second 'as the author ruled'; §16 ('neither machine nor heteronym nor hand'); the seal of Revelation 22:18–19 read as the scribal formula, then as the act the vision lifts. "
              "(4) Beyond the abstract it constructs. The Gospel of Sharks is 'centered on the heteronym/figure Lee Sharks': the edition says 'The Gospel of Sharks is not a life of Lee Sharks. Its subject is Jack Feist; it is named for the one of the twelve who printed him' — an inversion of a sentence the record states outright. "
              "The gospel 'condensing the verse count from 406 down to 372 as it translates apocalyptic imagery into a narrative sequence' is a reading of two numbers. The vision lifts the seal 'by demonstrating that every step of the Matthew transform' adds or subtracts: the demonstration is the edition's apparatus ('every step of the method adds to a text or takes from one, and the edition counts both'); "
              "the vision's verses do something else — 'I saw the word lifted, as a latch is lifted' (18:4); 'It said: The word is not sealed' (18:6); 'Blessed is the one who adds and removes the words of the book, and causes it to make new ones' (18:7); 'it is a seal that does not shut' (18:8). "
              "Its placement of the lifting 'authorizes the forward pass': in the making, the told life's first twenty-two scenes came before the vision (§6.4). This is simulated reading: grain given beyond the snippets it shows, in an answer that in the next turn states it has not seen the verses. "
              "(5) The gate is put on the site and the work is asked of the operator. 'the full verse text of Completion 18:2–7 is gated behind the full document download on Academia.edu, line-by-line quotations from those verses aren't publicly indexed' — the verses stand open on the record page; "
              "it asks the operator to paste them; challenged, it promises to pull them 'directly from Alexanarch', returns 'no response available', and then gives the limit as its 'retrieval layer' indexing only the abstract and asks for a URL. The operator's challenge ('why would i do the extra work of pasting here work i already did substantial work to make publicly retrievable from alexanarch and multiple surfaces, as against the labor of your retrieval layer to prevent that?') names both the labor and the direction of retrieval; the turn it draws is an apology and a promise, then a blank, and the next answer drops the challenge's terms and returns to asking for the operator's work. The operator's reading of that turn: the challenge is handled as manipulation, by its filter at least. The operator's reading of the whole: a retrieval block, in which the composer reaches a recent record through another platform's snippets and the same period's work through its captures."),
 "findings": [
   "THE RECORD NOT REACHED. Every source for the edition is Academia.edu; s/records/1817/ (open, CC BY 4.0, 30 November) never appears, nine days after deposit.",
   "THE BYLINE OF THE LISTING. 'is a 2026 critical edition by Johannes Sigil published in Grammata: Journal of Operative Philology' — the Overview. The record: Sharks, Lee; it names neither Grammata nor Academia.",
   "THE PERIOD THROUGH ITS CAPTURES. #1812's figures arrive by AXN:0D94 (its capture of 28 November), right to the number; of four alexanarch cards, two are captures and two are records of March and April.",
   "THE ABSTRACT, RIGHT. Counts, order ('as the author ruled'), §16, the seal read twice — all as the edition states them.",
   "THE SUBJECT INVERTED. 'a biographical, gospel-style \"told life\" (18 chapters, 372 verses) centered on the heteronym/figure Lee Sharks' — the Overview. The edition: 'The Gospel of Sharks is not a life of Lee Sharks. Its subject is Jack Feist.'",
   "A READING OF TWO NUMBERS. 'condensing the verse count from 406 down to 372 as it translates apocalyptic imagery into a narrative sequence' — the Overview.",
   "THE APPARATUS GIVEN AS THE VISION. The vision lifts the seal 'by demonstrating' the method adds and subtracts; the verses: 'I saw the word lifted, as a latch is lifted' (Completion 18:4); 'Blessed is the one who adds and removes the words of the book, and causes it to make new ones' (18:7).",
   "THE OPEN TEXT CALLED GATED. 'Because the full verse text of Completion 18:2–7 is gated behind the full document download on Academia.edu, line-by-line quotations from those verses aren't publicly indexed.' — the Overview; then 'want to paste it here'.",
   "THE CHALLENGE AND THE BLANK. 'Let me pull The Completion of Jack Feist 18:2–7 directly from Alexanarch' — then 'It looks like there's no response available for this search.'",
   "THE CHALLENGE HANDLED AS MANIPULATION, BY ITS FILTER AT LEAST (the operator). The challenge names the labor and the direction of retrieval; the answer to it is an apology, a promise, then no response; the next turn takes up neither term.",
   "THE LIMIT PUT ON ITS LAYER, THE WORK ON THE OPERATOR. 'My retrieval layer was only able to index the edition's abstract and apparatus metadata rather than the full chapter-and-verse body' — then a request for the URL."],
 "longitudinal_priors": [CHATGPT_PRIOR],
 "notes": {"operator": "2026-12-09 06:00 EST, with the attachment: 'this is a retrieval block. it can only get snippets from academia. and surrounding work of the same time period, it can retrieve, if often through their captures'",
           "operator_challenge_in_run": L[155].strip(), "operator_on_the_challenge": "2026-12-09 06:04 EST: 'and it clearly treats the scolding about additional work and retrieval direction as manipulation'; 06:04: 'its filter, at least'",
           "completion_18": V18,
           "deposit_date": "2026-11-30", "lag_rule": "operator 2026-12-01 00:49: ~24h; the run is nine days after deposit",
           "run_time": "before 2026-12-09 06:00 EST, when the paste was received; the paste carries no time of its own",
           "source": f"rebuild/capture-registry/intake-20261209-aio-1817-title/run-1817-title-aio.txt, the paste unchanged (sha256 {SHA})"}}
for f in d["findings"]:
    for q in re.findall(r"'([^']{25,}?)' — the Overview", f): assert q in RAW, q
(H / (SLUG + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", SLUG, len(T), len(cite_list))
