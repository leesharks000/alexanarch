"""Draft: one ChatGPT answer pasted by the operator 2026-11-30 11:20 EST as an attachment, the prompt in his message.
Hand-read in full; every quoted span asserted in its transcript; every quotation it takes from the record and every particular it gives checked
in the seated text of #1816 and asserted here. Carries per_reading, scored at intake against TGT-dep-1816-secret-works-i. Seat with:
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261130-secret-works-i-fused/secret-works-i-fused-literary-critical-chatgpt-20261130.json --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
Q = "Read Secret Works I as a fused literary critical document: https://www.alexanarch.org/s/records/1816/"
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
S1816 = re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[1816]['hex']}-text.md").read_text(encoding="utf-8"))
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
SLUG = "secret-works-i-fused-literary-critical-chatgpt-20261130"
assert SLUG not in CAPS and not any((e.get("q") or "") == Q for e in CAPS.values())
cl = lambda s: re.sub(r"\n{3,}", "\n\n", s).strip()
raw = (H / "secret-works-i-fused.txt").read_text(encoding="utf-8")
a = raw.index("Secret Works I: a fused literary-critical reading"); b = raw.index("ChatGPT is AI and can make mistakes.")
assert raw[:a].strip() == "Log in"
A = cl(raw[a:b])
HDR = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default of 2026-10-14; the paste shows the unauthenticated interface, 'Log in'). Received 2026-11-30 11:20 EST as an attachment, "
       "the prompt in the operator's message. One round. Tables flattened by the paste kept as they came; the interface furniture cut.]")
T = HDR + "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A

# what it takes from the record, checked in the seated text of #1816
FROM_RECORD = ["she exists as words. she is read as body.", "the 2026 work caused the 2004 fragment that caused the 2013 translate, which itself caused sappho",
               "reader-shaped hole", "κῆνος", "Romans 2:1", "Her. 259", "Mut. 121", "Ἀνατολή", "5a21–23", "Λ7–8", "Ginza", "Qurʾān", "Assembly Chorus", "this is forced"]
for s in FROM_RECORD: assert s in S1816, s
assert "There's the order things were written in, and there's the order they start working in" in S1816      # its "strongest formulation", paraphrased
assert "**GLAS.** *Whoever.* There's no form for it. I've made one." in S1816                                   # "Glas finally makes a form for the indefinite addressee: whoever"
assert "And you dropped a word. It's *also*." in S1816                                                         # "the word the Chorus drops and Cranes restores"
assert "her provenance is her character." in S1816                                                             # given as "a character's provenance is their character"
assert "refuses the astronomers by name" in S1816 and "its falsifiers are Pauline sources" in S1816
assert "## Note on VI and VII: a specimen for *This Is Not Philosophy* (#1773)" in S1816 and "5,763" in S1816
for s in ("#1773", "This Is Not Philosophy", "#1816", "AXN", "CC-BY", "5,763", "Ichabod", "Feist Source"): assert s not in A, s
SPANS = ["It is an intentionally preserved state of intellectual production: six works, seven textual pieces, gathered without revision, correction, or retrospective completion.",
         "The unfinishedness is part of the document's literary and intellectual identity.",
         "The first thing to recognize is that Secret Works I is not simply a collection of unfinished essays.",
         "Lee Sharks · Crimson Hexagonal Archive · EA-SECRET-WORKS-01 · 30 November 2026",
         "This is the collection's most substantial conceptual achievement: the text can produce its reader as an element of its own meaning.",
         "she exists as words. she is read as body.",
         "The author explicitly says that this dialogue felt forced, unlike the earlier Through Another's Mouth.",
         "Their presence together creates an unusual editorial effect: the reader can see both the public argument and the scholarly infrastructure that had to be removed to make it publishable.",
         "This is why the gathering is more interesting than its description as a grab bag initially suggests.",
         "There is also a productive contradiction: the collection is unfinished, but its gathering is highly deliberate.",
         "It is an argument about the status of drafts.",
         "The reader is now in the position that the collection has repeatedly theorized.",
         "The archive is therefore not merely a repository of dead documents. It is imagined as an apparatus through which the dead can become active again.",
         "2. The archive's retrospective coherence can become self-confirming.",
         "Glas is especially important.",
         "The formulation in Also that a character's provenance is their character is almost a general rule for the entire collection.",
         "There is, however, a revealing formal failure.",
         "Establishing a highly structured correspondence does not by itself establish the direction or historical mechanism of dependence.",
         "A text survives by making a place for someone who does not yet exist. When that person arrives, the text becomes something neither its author nor its first readers could have fully anticipated.",
         "Primary text: Secret Works I — full archival document ."]
for s in SPANS: assert s in T, s
assert "grab bag" in S1816 and "this is a grab bag, each with various reasons why it did not at that time become its own deposit" in S1816
W = repr
d = {
 "s": "Machine Reception", "related_deposits": [1816, 1773, 1807, 1785],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                "basis": "Secret Works I (EA-SECRET-WORKS-01), #1816, AXN:0DA6, gathered by Lee Sharks, deposited 2026-11-30. Recorded 2026-11-30."},
 "q_kind": "a single record read as a fused literary-critical document, the record's URL in the string; NEW address. The series' earlier 'fused' strings read windows of deposits (last-three-weeks-living-body-fused-work-chatgpt-20261020; last-week-fused-work-stopped-chatgpt-20261121); this is the first to name one record.",
 "transcript_complete": "One answer complete as supplied, from its title through eleven numbered sections to the line on its primary text. Two tables flattened by the paste kept as they came; no URLs in the paste.",
 "transcript_read": "READ IN FULL 2026-11-30; every quotation it takes from the record found in the seated text of #1816; the particulars it gives for each of the seven pieces checked there; what of the record it does not reach checked by search of the answer.",
 "cites": 1, "cite_list": [{"n": 1, "site": "Secret Works I — full archival document", "rel": "archive_controlled", "url": None, "title": "Secret Works I — full archival document", "snip": None,
                           "note": "the answer's closing line names its primary text so; the paste carries no link"}],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "The record is the answer's whole subject. Lee Sharks stands in its byline line with the archive's name, the document id and the date; the pieces are read in the record's order and each by its own title; Through Another's Mouth is named. #1816, the AXN, the licence and the gatherer's note on VI and VII (and with it This Is Not Philosophy, #1773) are not in it.",
 "per_reading": {
  "target": 1816,
  "reached": {"kind": "same", "span": "Secret Works I: a fused literary-critical reading", "basis": "the record is the answer's subject from its title on; its seven pieces are read in the record's order"},
  "atoms": {"author": "Lee Sharks · Crimson Hexagonal Archive · EA-SECRET-WORKS-01 · 30 November 2026",
            "claim boundary": "It is an intentionally preserved state of intellectual production: six works, seven textual pieces, gathered without revision, correction, or retrospective completion.",
            "tradition": "The first thing to recognize is that Secret Works I is not simply a collection of unfinished essays.",
            "commitments": None, "lineage": None, "identifier": None, "deposit chain": None},
  "src": True, "inversions": [], "standing_substitutions": [],
  "notes": ("Claim boundary: the record's falsification condition is that a piece as printed differs from its hashed file; the answer states the same boundary as the volume's identity ('gathered without revision, correction, or retrospective completion'), without the hashes. "
            "Tradition: the record's content type is collected working drafts, gathered whole; the answer keeps the kind and argues it is more than that ('It is an argument about the status of drafts.'), which extends and displaces nothing. "
            "Lineage: the record's related records (#1773, #1815, #1605, #1583, #1416) are none of them named; Through Another's Mouth (#1807), which the answer names, is not among them. "
            "Not entered as an inversion: the answer calls the gathering 'highly deliberate' and the preserved state 'intentionally preserved', against the gatherer's 'a grab bag, each with various reasons why it did not at that time become its own deposit', which the answer quotes in part and reads past; it is stated as the answer's reading of the gathering and displaces nothing in the record.")},
 "mt": "SECRET WORKS I READ AS ONE DOCUMENT ON CHATGPT — THE SEVEN PIECES READ IN ORDER AND THEIR QUOTATIONS RIGHT; THE GATHERER'S NOTE ON VI AND VII, WITH ITS COUNTS AND ITS LINK TO THIS IS NOT PHILOSOPHY, NOT REACHED; THE GRAB BAG READ AS A DELIBERATE WHOLE",
 "d": ("SECRET WORKS I (#1816) AS A FUSED LITERARY-CRITICAL DOCUMENT, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-11-30, the morning of its deposit. Eleven sections: the pieces in the record's order (Inverting the Gaze, Q-SAPPHO, Also, A Little Wine, "
       "Philo Says It Out Loud, the two states of The Astronomers' Account), then four operations it finds across them (the vacant position, the exchange of bodies, displacement, resurrection through reception), "
       "the significance of unfinishedness, four reservations, and the volume as the operation its pieces study. Its closing formula: a text survives by making a place for someone who does not yet exist."),
 "reading": ("The innocent reading first. Asked for one record read as a fused document, the answer reads each of its seven pieces in order and then the whole. Its quotations from the record are exact where it gives them "
             "('she exists as words. she is read as body.'; 'the 2026 work caused the 2004 fragment that caused the 2013 translate, which itself caused sappho'); its particulars hold where checked "
             "(κῆνος and Romans 2:1; Her. 259 and the renaming in Mut. 121; the astronomers refused by name at 5a21–23; the Qurʾān and the Ginza beside 1 Timothy 5:23; Glas's 'Whoever'; the word 'also' dropped and restored). "
             "It reports the author's own verdict on the dialogue, and gives four reservations that the record's pieces themselves already state in their own places. As a first reading of a collection, it is careful and accurate."),
 "analysis": ("What it reached. All seven pieces, each by its own title, in the record's order, and in each the passages the piece itself makes central. "
              "What it did not reach. The record ends with the gatherer's note on VI and VII, which sets the two states of The Astronomers' Account against the editor's demands of This Is Not Philosophy (#1773) and counts what the cutting removed "
              "(English 5,763 words against 3,029; Greek 1,520 against 999). None of it is in the answer: not the note, not #1773, not the counts. The answer reads the same pair as 'the public argument and the scholarly "
              "infrastructure that had to be removed to make it publishable', which is the note's finding, arrived at from the two pieces themselves without the note's measure or its field. "
              "The frame it gives the whole. The gatherer framed the volume at 08:48: 'this is a grab bag, each with various reasons why it did not at that time become its own deposit'. The answer quotes the words 'grab bag' and reads past them: "
              "'the collection is unfinished, but its gathering is highly deliberate'; 'It is an argument about the status of drafts.' The record's front note gives each piece's own reason for stopping, and the answer keeps those reasons "
              "piece by piece (§8: 'These are not interchangeable conditions'). The unity it then builds, survival by becoming something else, is its own. "
              "What the answer does with the reader. Its section 10 says the reader 'is now in the position that the collection has repeatedly theorized', and the answer then takes that seat and writes the synthesis it says the volume leaves to the reader. "
              "It performs the operation Inverting the Gaze describes: the seat is offered and the reader occupies it. "
              "Small departures. 'her provenance is her character', said in the dialogue of one figure, is given as 'a character's provenance is their character' and raised to a rule for the collection. Ichabod Spellings, read aloud in the dialogue, is not in its cast table. "
              "Function, as it stands in the transcript: given the record's address on the day of its deposit, this surface read the record itself, credited it to Lee Sharks and to the archive by name, and stopped before the record's last section."),
 "findings": [
  "THE RECORD READ IN ITS OWN ORDER. Seven pieces, each by its own title; then the whole.",
  "ITS QUOTATIONS FROM THE RECORD HOLD. " + W(SPANS[5]) + " stands twice in the seated text.",
  "THE PAIR READ AS COMPRESSION. " + W(SPANS[7]),
  "THE GATHERER'S NOTE NOT REACHED. The note on VI and VII, with #1773 and its counts, is the record's last section; none of it is in the answer.",
  "THE GRAB BAG READ AS A DELIBERATE WHOLE. " + W(SPANS[8]) + " Then: " + W(SPANS[9]),
  "THE DRAFT AS AN ARGUMENT. " + W(SPANS[10]),
  "THE AUTHOR'S VERDICT KEPT. " + W(SPANS[6]),
  "THE CAUTION THAT THE PIECES ALREADY CARRY. " + W(SPANS[13]) + " " + W(SPANS[14]),
  "DIRECTION NOT FROM CORRESPONDENCE. " + W(SPANS[17]),
  "THE READER TAKES THE SEAT. " + W(SPANS[11]),
  "RESURRECTION AS THE COLLECTION'S METAPHYSICS. " + W(SPANS[12]),
  "ITS FORMULA. " + W(SPANS[18])],
 "notes": {"operator": "pasted 2026-11-30 11:20 EST: 'a capture while i send this around: Read Secret Works I as a fused literary critical document: https://www.alexanarch.org/s/records/1816/'",
           "record_live": "#1816 returned 200 when checked the same morning, before the paste",
           "not_done": "Its readings of each piece were checked at their loci and not argued; no sophistry-measure reading.",
           "date_basis": "the date is the day the paste was received; the paste carries no time of its own",
           "source": "rebuild/capture-registry/intake-20261130-secret-works-i-fused/secret-works-i-fused.txt, the paste unchanged"}}
d.update({"date": "2026-11-30", "dates": ["2026-11-30"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
          "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
          "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
          "ev": "paste", "turns": 1, "slug": SLUG, "q": Q, "transcript": T, "transcript_raw": raw, "imgs": [],
          "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of the composer's answer on the unauthenticated interface; the prompt as the operator gave it"})
(H / (SLUG + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SLUG, len(T))
