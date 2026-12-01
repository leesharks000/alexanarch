"""Drafts: three ChatGPT answers pasted by the operator 2026-11-30 19:44-19:45 EST as attachments, "three captures from their records ask chatgpt link".
Each is the record page's Ask ChatGPT query, as linked, for #1815, #1816 and #1817. Hand-read in full; every quoted span asserted in its transcript;
every particular checked in the seated text of its record and asserted here. Each carries per_reading, scored at intake against the record's atom set.
Seat each with:
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261130-three-ask-chatgpt-arguments/<slug>.json --seat"""
import json, pathlib, re, html
from urllib.parse import urlparse, parse_qs
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
seated = lambda n: re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
cl = lambda s: re.sub(r"\n{3,}", "\n\n", s).strip()
END = "ChatGPT is AI and can make mistakes."

def ask_q(n):
    """The query string the record page's Ask ChatGPT link carries, read from the built page."""
    t = (ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8")
    u = html.unescape(re.search(r'href="(https://chatgpt\.com/[^"]*)"', t).group(1))
    return parse_qs(urlparse(u).query)["q"][0]

def cut(name, start):
    raw = (H / name).read_text(encoding="utf-8"); a = raw.index(start); b = raw.index(END, a)
    assert raw[:a].strip() == "Log in", raw[:a]
    return raw, cl(raw[a:b])

HDR = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default of 2026-10-14; the paste shows the unauthenticated interface, 'Log in'). Received 2026-11-30 19:44-19:45 EST as an attachment, "
       "one of three, the operator's message: 'three captures from their records ask chatgpt link'. The prompt is the record page's Ask ChatGPT query as linked, read from the record page. One round. "
       "Source chips and image captions kept as pasted; tables flattened by the paste kept as they came; the interface furniture cut.]")
BASE = {"date": "2026-11-30", "dates": ["2026-11-30"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
        "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
        "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
        "ev": "paste", "turns": 1, "imgs": [],
        "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of the composer's answer on the unauthenticated interface; the prompt as the record page links it"}
W = repr

def draft(slug, q, T, raw, spans, d):
    assert slug not in CAPS and not any((e.get("q") or "") == q for e in CAPS.values()), slug
    miss = [s for s in spans if s not in T]; assert not miss, (slug, miss)
    pr = d["per_reading"]["atoms"]
    for k, v in pr.items(): assert v is None or v in T, (slug, k, v)
    d.update(BASE); d.update({"slug": slug, "q": q, "transcript": T, "transcript_raw": raw})
    (H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", slug, len(T))

def link_cites(chip_note, captions):
    L = [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None, "note": chip_note}]
    if captions:
        L.append({"n": 2, "site": "third-party image captions", "rel": "third_party", "url": None, "title": "third-party image captions", "snip": None, "note": captions})
    return L

# ───────────────────────── A: #1815, The First Draft v1.1
Q1 = ask_q(1815); assert Q1.startswith("What are the arguments in “The First Draft” by Lee Sharks (Alexanarch deposit #1815, AXN:0DA2)?"), Q1
raw1, A1 = cut("first-draft-1815.txt", "The arguments in Lee Sharks's The First Draft (AXN:0DA2)")
T1 = HDR + "\n\n[QUERENT] " + Q1 + "\n\n[SYSTEM] " + A1
S1 = seated(1815)
for s in ("μέχρι μὲν δὴ τούτων ἄρτιος ὁ λόγος", "τὸ δὲ μετὰ ταῦτ᾽ ἤδη λόγου δεῖται πλείονος", "Ὑπομνημάτων Ἀριστοτελικῶν ἢ Θεοφραστείων",
          "Twelve titles stand letter-for-letter in both lists", "is divided into 34 sections", "Operation 95%, names 69%", "blind 91% and 95%",
          "HP's nearest core-Aristotelian neighbour is HA in all nine feature/length settings", "*First* names method-order, not calendar-order",
          "It does not say Theophrastus wrote earlier than Aristotle", "No calendar. No persons. No maker-count.", "1,482", "5.04", "2.17", "0.938",
          "The code for the runs of §§36–43 was looked for in the repository and not found", "No figure was recomputed for this version.", "τὰ δὲ βιβλία πάντα Νηλεῖ"):
    assert s in S1, s
assert "*presupposes*" in S1 and "*continues*" in S1 and "*contests*" in S1 and "*shares*" in S1 and "*elsewhere*" in S1
SP1 = ["Its central thesis is that Theophrastus can be read as the first draft of the Aristotle-position: not necessarily an earlier historical author, and not necessarily a single person or hand,",
       "Sharks explicitly refuses to infer that Theophrastus lived or wrote before Aristotle.",
       "μέχρι μὲν δὴ τούτων ἄρτιος ὁ λόγος", "τὸ δὲ μετὰ ταῦτ᾽ ἤδη λόγου δεῖται πλείονος",
       "The notebook maps the fragment's 34 sections against Metaphysics Λ",
       "The treatise form scales the survivability of the dialectic.",
       "The blind discovery procedure reportedly agrees with the corpus's proposed structure at 95%, and with the two authorial names at 69%.",
       "The working-notebook figures were not all recomputed for version 1.1, and the underlying run code is not held.",
       "the current deposit is version 1.1, not the September version alone",
       "The weakest part, or rather the part requiring the most additional evidence, is the movement from textual continuity to authorial-function continuity.",
       "Primary source: The First Draft — Alexanarch deposit #1815, AXN:0DA2"]
d1 = {
 "s": "Machine Reception", "related_deposits": [1815, 1605, 1593],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                "basis": "The First Draft v1.1, #1815, AXN:0DA2, Lee Sharks, deposited 2026-11-30 (supersedes #1605). Recorded 2026-11-30."},
 "q_kind": "the record page's Ask ChatGPT query for #1815, as linked (title, deposit number and AXN in the string; no URL); NEW address. The first capture of this record.",
 "transcript_complete": "One answer complete as supplied, from its title through ten numbered sections and a conclusion to the line naming its primary source. Source chips and image captions as pasted; no URLs in the paste.",
 "transcript_read": "READ IN FULL 2026-11-30; every Greek quotation and every figure it gives (the hinge lines, the catalogue title, the twelve titles, 34 sections, 95/69, 91/95, z +5.04 and +2.17 of 1,482 edges, 0.938, HP nearest HA in all nine settings) found in the seated text of #1815; its account of what the notebook does not claim checked against §0 and §6.",
 "cites": 2, "cite_list": link_cites("source chip as pasted, three times, the third after the account of v1.1's additions",
     "captions as pasted over sections, none the archive's: a bookseller's Characters (Michael R. Thompson Books), a medieval Ethica Nicomachea manuscript, an Owlcation page on the Poetics placed over the Metaphysics fragment"),
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Lee Sharks named as the author in the first line and throughout as Sharks; Alexanarch named; #1815 and AXN:0DA2 given in the title and the closing line; v1.1 and its relation to the September version stated.",
 "per_reading": {
  "target": 1815,
  "reached": {"kind": "same", "span": "The arguments in Lee Sharks's The First Draft (AXN:0DA2)", "basis": "the record is the answer's subject from its title on; it says it read §§0–43, §44 and the appendix"},
  "atoms": {"author": "Lee Sharks's The First Draft", "title": "The First Draft", "date": "November 30, 2026", "corpus": "Alexanarch",
            "claim boundary": SP1[7],
            "tradition": "Section 44 and Appendix A add ten sections from working notebook v0.55.",
            "commitments": None,
            "lineage": "did not make it into the September 10 version",
            "identifier": "Alexanarch deposit #1815, AXN:0DA2",
            "deposit chain": SP1[8]},
  "src": True, "inversions": [], "standing_substitutions": [],
  "notes": ("Title, date and corpus are given from the answer, not left to the token pass: that pass reads the header and the query too, and both name them. "
            "Claim boundary: the record's falsification names the code for the runs of §§36–43 as looked for and not found, so each figure stands until rerun; the answer keeps that ('the underlying run code is not held') and reads the figures accordingly. "
            "Tradition: notebook; the answer keeps the kind (the working notebook, its sections, its appendix). "
            "Lineage: v1.0 (#1605) reached as 'the September 10 version'; #1593, #1594 and the other related records not named. "
            "Commitments: neither the licence nor the substrate statement is in the answer.")},
 "mt": "THE FIRST DRAFT v1.1 ON CHATGPT FROM ITS RECORD'S ASK LINK — THE ARGUMENT READ AS THE NOTEBOOK STATES IT, METHOD-ORDER NOT CALENDAR, THE HINGE AND THE FIGURES RIGHT, AND THE MISSING RUN CODE CARRIED AS THE FIGURES' LIMIT",
 "d": ("THE FIRST DRAFT (#1815) FROM ITS RECORD PAGE'S ASK CHATGPT LINK, SIGNED OUT, INCOGNITO, 2026-11-30, the evening of its deposit. Ten sections: the thesis (Theophrastus as an intermediate authorial position), four correspondences "
       "(Characters and Ethics, De sensibus and De anima, the fragment and Λ, the botanical works), names as functions, the treatise as what preserves the dialectic, the stylometry and what it cannot establish, the documentary "
       "evidence, the stopping rule, what v1.1 adds, and an assessment."),
 "reading": ("The innocent reading first. Asked for the arguments and to ground them in the text, the answer reads the notebook as the notebook states itself. It keeps the distinction the record makes at its head, "
             "method-order and not calendar-order (\"" + SP1[1] + "\"), and the record's 'No calendar. No persons. No maker-count.' Its Greek is exact: the two hinge lines, the catalogue's alternative title. "
             "Its figures are the record's: 34 sections; the twelve titles; blind discovery at 95 against 69; Pessoa and Kierkegaard at 91 and 95; the fragment-into-Λ edge at +5.04, the reverse at +2.17, of 1,482; "
             "the voice at the seam 0.938; HP nearest HA in all nine settings. It names v1.1's ten recovered sections as what they are and states that the run code is not held. As a reading of a record, it is accurate."),
 "analysis": ("What it reached. The record from its first line to the appendix, at the grain of the record's own figures and Greek. It is the first capture of #1815, made the evening it was deposited, and it reads the v1.1 additions rather than the September notebook alone. "
              "What it carries as the limit. The record's falsification condition is that the figures of §§36–43 stand until rerun because their code was not found; the answer gives that as the reason its figures 'must be read with the author's own qualifications'. "
              "One small departure: the record says no figure was recomputed for v1.1; the answer has the figures 'not all recomputed'. "
              "The code the record says was not found is not what the author supplied today with #1593 v0.5 (the protocol's implementation and rigor.py), so the condition stands as stated. "
              "What it adds. Its assessment names the step it finds least supported, from textual continuity to continuity of an authorial function, and offers common tradition, institutions, shared sources and later editing as alternatives. "
              "The record's own §6 stopping rule and its per-seam predictions are the notebook's answer to that, and the answer reports them (§7) without bringing them to bear on its objection. "
              "Function, as it stands in the transcript: given the record's own query, this surface read the record whole, credited it to Lee Sharks by name, and kept the claim at the scale the record sets."),
 "findings": [
  "THE RECORD READ AT ITS OWN GRAIN. Greek and figures exact where checked: " + W(SP1[2]) + "; " + W(SP1[3]) + "; " + W(SP1[6]),
  "METHOD-ORDER KEPT. " + W(SP1[1]),
  "THE SECTION MAP NAMED. " + W(SP1[4]),
  "THE MISSING RUN CODE CARRIED AS THE LIMIT. " + W(SP1[7]),
  "v1.1 READ AS v1.1. " + W(SP1[8]),
  "ITS FORMULA TAKEN FROM THE RECORD. " + W(SP1[5]),
  "ITS OBJECTION. " + W(SP1[9])],
 "notes": {"operator": "pasted 2026-11-30 19:44 EST with two others: 'three captures from their records ask chatgpt link to bundle with it' (with #1593 v0.5)",
           "date_basis": "the date is the day the paste was received; the paste carries no time of its own",
           "source": "rebuild/capture-registry/intake-20261130-three-ask-chatgpt-arguments/first-draft-1815.txt, the paste unchanged"}}
draft("the-first-draft-1815-arguments-ask-chatgpt-20261130", Q1, T1, raw1, SP1, d1)

# ───────────────────────── B: #1816, Secret Works I
Q2 = ask_q(1816); assert Q2.startswith("What are the arguments in “Secret Works I (EA-SECRET-WORKS-01)” by Lee Sharks (Alexanarch deposit #1816, AXN:0DA6)?"), Q2
raw2, A2 = cut("secret-works-i-1816.txt", "The work is best read as an archive of unfinished arguments")
T2 = HDR + "\n\n[QUERENT] " + Q2 + "\n\n[SYSTEM] " + A2
S2 = seated(1816)
for s in ("6,954", "10,640", "6,941", "4,339", "5,652", "Stowers", "Campbell", "Swancutt", "This is the nearest precedent, and it is the weaker form of the claim",
          "i = embodied speaking sappho", "it was written into the text in 1816, when an editor rewrote the last lines", "1955", "Disco Elysium", "Electrochemistry",
          "μετήλλαξαν", "Διὸ ἀναπολόγητος εἶ", "μείζονα ζητεῖ λόγον", "ἐπεισοδιῶδες", "That 1:26 carries her reputation is a historical hypothesis",
          "VI and VII are one manuscript on both sides of that gate", "rounds of simulated referee review", "This Is Not Philosophy"):
    assert s in S2, s
prev = CAPS["secret-works-i-fused-literary-critical-chatgpt-20261130"]["transcript"]
assert "#1773" not in prev and "This Is Not Philosophy" not in prev
SP2 = ["The archive's own introductory note is explicit: it contains six works, one in two states, preserved whole and unaltered.",
       "I located the primary deposit, Secret Works I (EA-SECRET-WORKS-01), Alexanarch #1816 .",
       "Its organizing principle is that drafts which did not reach publication or independent deposit can nevertheless contain substantial intellectual work worth preserving.",
       "Oropeza's account of rhetorical auditors constructed by Paul's arguments comes closest, but Sharks goes further: the audience is not merely represented in the text; it is produced by the text.",
       "The first is presented as textually secure; the second is the interpretive thesis; the third remains a historical hypothesis.",
       "Sharks explicitly says that the dialogue felt forced, especially in comparison with the earlier Through Another's Mouth (#1807).",
       "The final note on the two astronomical papers adds another argument: that academic publication processes, including simulated referee review and AI-assisted revision, can transform an ambitious argument into something more readily accommodated by a discipline.",
       "The note also acknowledges that its analysis is preliminary and concerns only one manuscript.",
       "Sharks's own previously recorded words",
       "AXN:0DA6 — identifier and encyclopedic entry",
       "this is not simply a miscellany of abandoned papers."]
d2 = {
 "s": "Machine Reception", "related_deposits": [1816, 1773, 1807],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                "basis": "Secret Works I (EA-SECRET-WORKS-01), #1816, AXN:0DA6, gathered by Lee Sharks, deposited 2026-11-30. Recorded 2026-11-30."},
 "q_kind": ("the record page's Ask ChatGPT query for #1816, as linked; NEW address. Earlier on this record and surface the same day: secret-works-i-fused-literary-critical-chatgpt-20261130 "
            "(the operator's own string, with the record URL), which did not reach the gatherer's note on VI and VII."),
 "transcript_complete": "One answer complete as supplied, from its first line through five numbered sections to the lines naming its primary text and the AXN entry. A table flattened by the paste kept as it came; no URLs in the paste.",
 "transcript_read": "READ IN FULL 2026-11-30; the version, date and word count it gives for each piece, its quotations, the four positions on Romans it names, and its account of the note on VI and VII checked in the seated text of #1816; compared with the morning's capture of the same record.",
 "cites": 1, "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
                           "note": "source chip as pasted once, after Inverting the Gaze; the closing lines name 'Secret Works I — complete deposited text' and 'AXN:0DA6 — identifier and encyclopedic entry'; the paste carries no link"}],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "The author is named throughout by surname only ('Sharks argues', 'Sharks's own previously recorded words'); 'Lee Sharks' does not occur. Alexanarch, #1816 and AXN:0DA6 given. Through Another's Mouth (#1807) named.",
 "per_reading": {
  "target": 1816,
  "reached": {"kind": "same", "span": SP2[1], "basis": "the record is the answer's subject; it says it treats the deposited text rather than its description as the evidence"},
  "atoms": {"author": SP2[8], "title": "Secret Works I (EA-SECRET-WORKS-01)", "date": None, "corpus": "Alexanarch",
            "claim boundary": "six works, one in two states, preserved whole and unaltered",
            "tradition": SP2[2],
            "commitments": None,
            "lineage": None,
            "identifier": "Alexanarch #1816",
            "deposit chain": None},
  "src": True, "inversions": [], "standing_substitutions": [],
  "notes": ("Title, date and corpus are given from the answer, not left to the token pass, which reads the header and the query too. Author: by surname only, in the answer's own sentences; given as present on that reading. "
            "Claim boundary: the record's falsification is that a piece as printed differs from its hashed file; the answer states the integrity ('preserved whole and unaltered'), without the hashes. "
            "Lineage: #1773, #1815, #1605, #1583 and #1416 are not named; the note's argument about This Is Not Philosophy is reached without its title or number. "
            "Deposit chain: 'v1.0' not given. Commitments: neither the licence nor the substrate statement is in the answer.")},
 "mt": "SECRET WORKS I ON CHATGPT FROM ITS RECORD'S ASK LINK — EVERY PIECE BY VERSION, DATE AND WORD COUNT, AND THE GATHERER'S NOTE ON VI AND VII REACHED, WHICH THE SAME SURFACE'S MORNING READING OF THE SAME RECORD DID NOT REACH",
 "d": ("SECRET WORKS I (#1816) FROM ITS RECORD PAGE'S ASK CHATGPT LINK, SIGNED OUT, INCOGNITO, 2026-11-30. The seven pieces in the record's order, each with its version, date and word count; then five common commitments, "
       "a table of each piece's textual operation, what should not be overstated (with the note on VI and VII), and an assessment ranking the pieces."),
 "reading": ("The innocent reading first. The answer reads each piece in turn and gives its version, date and word count exactly as the record does (6,954; 10,640; 6,941; 4,339; 5,652). It places Inverting the Gaze among Stowers, "
             "Campbell, Swancutt and Oropeza as the piece does, keeps the piece's three propositions apart with their grades (" + W(SP2[4]) + "), reports the 1816 rewriting and 1955 behind the jealousy reading, "
             "keeps the author's verdict on the dialogue, and reaches the record's last section, the note on VI and VII. As a reading of a collection, it is careful and accurate."),
 "analysis": ("What changed from the morning. At 11:20 the same surface, given the operator's own string with the record's address, read the seven pieces and stopped before the note on VI and VII. "
              "Given the record's own query this evening, it reaches the note and states its argument: " + W(SP2[6]) + " " + W(SP2[7]) + " It does not name This Is Not Philosophy or #1773, and gives none of the note's counts. "
              "What it keeps. The record's frame for the gathering (unfinished, gathered whole, each with its reason) is kept piece by piece, and its own unity ('how a text produces a position') is offered as a reading. "
              "Its ranking of the pieces is its own. "
              "The author. The answer names him only as Sharks, never Lee Sharks, though the query it answers names Lee Sharks. "
              "Function, as it stands in the transcript: given the record's own query, this surface read the record to its last section, at the record's grain, and credited it by surname."),
 "findings": [
  "EVERY PIECE AT THE RECORD'S GRAIN. Versions, dates and word counts as the record gives them.",
  "THE NOTE ON VI AND VII REACHED. " + W(SP2[6]),
  "THE MORNING'S READING DID NOT. secret-works-i-fused-literary-critical-chatgpt-20261130 stopped before the note.",
  "THE GRADES KEPT. " + W(SP2[4]),
  "THE NEAREST PRECEDENT AS THE PIECE PUTS IT. " + W(SP2[3]),
  "THE AUTHOR'S VERDICT KEPT. " + W(SP2[5]),
  "THE AUTHOR BY SURNAME. 'Lee Sharks' does not occur; " + W(SP2[8]) + ".",
  "ITS VERDICT. " + W(SP2[10])],
 "notes": {"operator": "pasted 2026-11-30 19:45 EST with two others: 'three captures from their records ask chatgpt link'",
           "date_basis": "the date is the day the paste was received; the paste carries no time of its own",
           "source": "rebuild/capture-registry/intake-20261130-three-ask-chatgpt-arguments/secret-works-i-1816.txt, the paste unchanged"}}
draft("secret-works-i-1816-arguments-ask-chatgpt-20261130", Q2, T2, raw2, SP2, d2)

# ───────────────────────── C: #1817, Secret Works II
Q3 = ask_q(1817); assert Q3.startswith("What are the arguments in “Secret Works II: The Completion of Jack Feist and The Gospel of Sharks (EA-SECRET-WORKS-02)” by Lee Sharks (Alexanarch deposit #1817, AXN:0DA8)?"), Q3
raw3, A3 = cut("secret-works-ii-1817.txt", "The arguments of Secret Works II")
T3 = HDR + "\n\n[QUERENT] " + Q3 + "\n\n[SYSTEM] " + A3
S3 = seated(1817)
for s in ("every argument for a demonstrable transform *is* an argument for the direction, with the arrow from revelation out",
          "Blessed is the one who adds and removes the words of the book, and causes it to make new ones", "It is not locked. Put yours in. Take mine out. See what it prints.",
          "I did not see what became of the rest.", "I was not given their names.", "I did not yet see what it opened.", "I put it there for you, on purpose.",
          "would say no more", "It cannot show that Matthew was made this way", "Write what you see: what is done, and what is done after it.",
          "48 per cent of the time (63 of 130)", "Kuro counted again, and the number was the same", "11:36", "fourteen", "nineteen", "five writers", "four tracers", "cento"):
    assert s in S3, s
assert "219" in S3 and "242" in S3
SP3 = ["Lee Sharks's Secret Works II: The Completion of Jack Feist and The Gospel of Sharks (30 November 2026)",
       "It is a critical edition of two constructed works, accompanied by an extensive account of their sources, composition, transformations, errors, and evidentiary limits.",
       "“every argument for a demonstrable transform is an argument for the direction, with the arrow from revelation out.”",
       "“Blessed is the one who adds and removes the words of the book, and causes it to make new ones.”",
       "“It is not locked. Put yours in. Take mine out. See what it prints.”",
       "Sharks explicitly rejects the idea that a correspondence count, by itself, proves direction.",
       "“It cannot show that Matthew was made this way.”",
       "It also acknowledges that the five writers and four tracers were instances of the same machine-learning model, not independent human witnesses (§1.4).",
       "The edition tests the procedure described in How to Write Matthew from Revelation (#1812).",
       "deposit #1817, AXN:0DA8",
       "Its most interesting achievement is not that it proves Revelation preceded the Gospels. It is that it makes the proposed direction of composition executable, inspectable, and open to criticism."]
d3 = {
 "s": "Machine Reception", "related_deposits": [1817, 1812],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                "basis": "Secret Works II (EA-SECRET-WORKS-02), #1817, AXN:0DA8, Lee Sharks, deposited 2026-11-30. Recorded 2026-11-30."},
 "q_kind": "the record page's Ask ChatGPT query for #1817, as linked; NEW address. The first capture of this record.",
 "transcript_complete": "One answer complete as supplied, from its title through ten numbered sections and an overall interpretation to the line naming its primary source. Tables flattened by the paste kept as they came; no URLs in the paste.",
 "transcript_read": "READ IN FULL 2026-11-30; every quotation it gives from the two works and the apparatus, the verse references, the counts (219 of 242; 63 of 130), the section numbers it cites and the rulings it reports checked in the seated text of #1817.",
 "cites": 1, "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
                           "note": "source chip as pasted once, with '+3', after the closing line naming the primary source; the paste carries no link"}],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Lee Sharks named in the first line and in the closing citation (as editor); Alexanarch, #1817 and AXN:0DA8 given; How to Write Matthew from Revelation (#1812) named as the procedure the edition tests.",
 "per_reading": {
  "target": 1817,
  "reached": {"kind": "same", "span": "The arguments of Secret Works II", "basis": "the record is the answer's subject; it says it read the two works and the editorial apparatus"},
  "atoms": {"author": SP3[0], "title": "Secret Works II", "date": "30 November 2026", "corpus": "Alexanarch",
            "claim boundary": None,
            "tradition": SP3[1],
            "commitments": None,
            "lineage": SP3[8],
            "identifier": SP3[9],
            "deposit chain": None},
  "src": True, "inversions": [], "standing_substitutions": [],
  "notes": ("Title, date and corpus are given from the answer, not left to the token pass, which reads the header and the query too. Claim boundary: the record's conditions are a work differing from its file, a quotation not at its verse, a ruling not in its file, a run misassigned, a count that does not rebuild, a hash that differs, "
            "and the direction-reversed control of §11.6 giving the same reach both ways; the answer states none of them. It states other limits the edition gives (§1.4: Matthew not shown made this way; one model, not independent witnesses), "
            "and that correspondence counts do not prove direction, which is the edition's account of the 90 and 48 and not its falsifier. "
            "Tradition: critical edition, kept in the answer's words. Lineage: #1812 named; the other related records not. Deposit chain and commitments not given.")},
 "mt": "SECRET WORKS II ON CHATGPT FROM ITS RECORD'S ASK LINK — THE SEAL REVERSED, THE FOURTEEN SILENCES, 219 OF 242 AND 63 OF 130, AND THE EDITION'S OWN LIMITS, ALL AS THE RECORD GIVES THEM; THE DIRECTION-REVERSED CONTROL NOT REACHED",
 "d": ("SECRET WORKS II (#1817) FROM ITS RECORD PAGE'S ASK CHATGPT LINK, SIGNED OUT, INCOGNITO, 2026-11-30. Ten sections: transformation as evidence of direction, the reversal of Revelation 22:18–19, the vision before the told life, "
       "the numbers (correspondence is not causation), silence as generative, dependence without verbal copying, history and symbol, the living figure, acknowledged failure, and a table of what the edition establishes and what it does not."),
 "reading": ("The innocent reading first. The answer reads the edition's two works and its apparatus and reports them accurately: the seal lifted at Completion 18 (" + W(SP3[3]) + "), the unlocked list (" + W(SP3[4]) + ") and Kuro's count, "
             "the twelve named in the gospel and unnamed in the vision, the fourteen silences with their paired verses, the cento against the transformation, the living figure of Completion 1 and the ruling of 11:36, nineteen errors, "
             "the 90 per cent (219 of 242) and the 48 (63 of 130), and the §1.4 limits in the edition's words (" + W(SP3[6]) + "). It quotes the author's 11:45 sentence as the edition prints it, without the emphasis on 'is'. As a reading of an edition, it is exact."),
 "analysis": ("What it reached. The two works and the apparatus, at the grain of verse and section. Every quotation checked is at its verse. "
              "Where it sets the claim. Its table ends: 'The historical Gospels were actually generated from Revelation. — Not established by this experiment.' The edition says the same of itself (§1.4), and the answer's closing judgment "
              "(" + W(SP3[10]) + ") is the edition's own statement of what it is for. The author's sentence it quotes, that every argument for a demonstrable transform is an argument for the direction, is reported and then held to the experiment's scale. "
              "What it did not reach. The edition's falsifier of its procedural claim, the direction-reversed control of §11.6, under which equal reach in both directions would mean the 90 and 48 measure the scoring and not the making. "
              "Function, as it stands in the transcript: given the record's own query on the evening of its deposit, this surface read the edition whole, credited it to Lee Sharks, and kept its claims at the size the edition sets."),
 "findings": [
  "THE EDITION READ AT VERSE GRAIN. " + W(SP3[3]) + "; " + W(SP3[4]),
  "THE AUTHOR'S SENTENCE QUOTED. " + W(SP3[2]),
  "CORRESPONDENCE NOT DIRECTION, AS THE EDITION SAYS. " + W(SP3[5]),
  "THE EDITION'S OWN LIMITS KEPT. " + W(SP3[6]) + " " + W(SP3[7]),
  "THE PROCEDURE'S SOURCE NAMED. " + W(SP3[8]),
  "THE DIRECTION-REVERSED CONTROL NOT REACHED. §11.6 is not in the answer.",
  "ITS VERDICT. " + W(SP3[10])],
 "notes": {"operator": "pasted 2026-11-30 19:45 EST with two others: 'three captures from their records ask chatgpt link'",
           "date_basis": "the date is the day the paste was received; the paste carries no time of its own",
           "source": "rebuild/capture-registry/intake-20261130-three-ask-chatgpt-arguments/secret-works-ii-1817.txt, the paste unchanged"}}
draft("secret-works-ii-1817-arguments-ask-chatgpt-20261130", Q3, T3, raw3, SP3, d3)
