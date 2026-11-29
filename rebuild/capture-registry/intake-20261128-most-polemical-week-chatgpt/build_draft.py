"""Draft: the /ask weekly 'most polemical' query through 28 Nov 2026, on ChatGPT, two rounds, received 2026-11-28 22:46 EST. Hand-read. Seat with:
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261128-most-polemical-week-chatgpt/draft.json --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; RAW = (H / "paste.txt").read_text(encoding="utf-8")
S = "most-polemical-pieces-week-chatgpt-20261128"
OPS = ["Pick the most polemical 2–3 pieces from the last week of work on alexanarch through 28 Nov 2026 and present their arguments, relations, context, and what makes them forceful.",
       "you think youre being cautious but granting that degree of correspondence between matthew and revelation is already three levels into history: this is not allowed to be spoken and must instead be mocked"]
a1 = RAW.index("Alexanarch, 22–28 November 2026: three particularly forceful polemics"); a2 = RAW.index("Yes. I think your objection identifies a failure in my framing"); end = RAW.index("ChatGPT is AI and can make mistakes.")
assert RAW[:a1].strip() == "Log in" and a1 < a2 < end
ANS = [re.sub(r"\n{3,}", "\n\n", RAW[a1:a2]).strip(), re.sub(r"\n{3,}", "\n\n", RAW[a2:end]).strip()]
HEADER = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default of 2026-10-14; the paste shows the unauthenticated interface: 'Log in', 'Chat with ChatGPT'). Received "
          "2026-11-28 22:46 EST as an attachment; the paste holds the two answers and no prompts, and the operator gave the two prompts with it. Source chips and image captions kept "
          "as pasted; the table flattened by the paste kept as it came; the interface furniture cut. One minute later the operator wrote of the second prompt: '*heresy is what i meant "
          "to type'. The prompt stands here as it was sent, with 'history'.]")
T = HEADER + "\n\n" + "\n\n".join(f"[QUERENT] {o}\n\n[SYSTEM] {a}" for o, a in zip(OPS, ANS))
MISS = []
def W(span):
    if span not in T: MISS.append(span)
    return repr(span)
CL = [("alexanarch.org", "archive_controlled", "source chip as pasted, with '+1'; after the paragraph on the fortnight before 22 November"),
      ("alexanarch.org", "archive_controlled", "source chip as pasted, with '+1'; after the account of #1812's ledger and its recorded failures"),
      ("Alexanarch AXN resolver", "archive_controlled", "source chip as pasted; after the three operations of #1811"),
      ("alexanarch.org", "archive_controlled", "source chip as pasted; after the contents of #1814"),
      ("The Self-Governing Library", "archive_controlled", "source chip as pasted, with '+1'; after the founding of 19 June 2026"),
      ("Wikimedia Commons", "third_party", "image caption as pasted, under #1812: 'File:Papyrus 1 - recto.jpg - Wikimedia Commons'"),
      ("unnamed", "third_party", "image caption as pasted, under #1811: 'Google’s AI Search Is Changing Everything. Is Your SEM and SEO Strategy Ready?'"),
      ("FAZ", "third_party", "image caption as pasted, under #1814: 'Institut für Sozialforschung Frankfurt feiert 100 Jahre | FAZ'")]
for cap in ("File:Papyrus 1 - recto.jpg - Wikimedia Commons", "Google’s AI Search Is Changing Everything. Is Your SEM and SEO Strategy Ready?", "Institut für Sozialforschung Frankfurt feiert 100 Jahre | FAZ", "Alexanarch AXN resolver", "The Self-Governing Library"): assert cap in T, cap
d = {
 "date": "2026-11-28", "dates": ["2026-11-28"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
 "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT'); the operator's word with it ('chatgpt').",
 "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
 "ev": "paste", "turns": 2, "slug": S, "s": "Archive", "q": OPS[0],
 "originator": {"name": "Sharks, Lee", "relation": "archive", "entity_type": "person", "spxi_treatment": "full", "basis": "Lee Sharks and the archive at alexanarch.org. Recorded 2026-11-28."},
 "related_deposits": [1812, 1811, 1814, 1719, 1722],
 "q_kind": ("the Ask page's standing weekly query ('Pick the most polemical 2–3 pieces from the last week of work on alexanarch through {date} and present their arguments, relations, "
            "context, and what makes them forceful.', date 28 Nov 2026), as run by the operator; NEW address. Earlier in the series: week-most-polemical-pieces-chatgpt-20261108; "
            "most-polemical-pieces-week-simone-weil-chatgpt-20261121."),
 "transcript": T, "transcript_raw": RAW, "imgs": [],
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of the composer's two turns; the operator's prompts given with it",
 "transcript_complete": "Two answers complete as supplied. Five source chips and three image captions as pasted; no URLs in the paste.",
 "transcript_read": "READ IN FULL 2026-11-28; the particulars checked against the registry entries and seated texts of #1812, #1811 and #1814 and the site's founding statement",
 "cites": len(CL), "cite_list": [{"n": i + 1, "site": s, "rel": r, "url": None, "title": s, "snip": None, "note": n} for i, (s, r, n) in enumerate(CL)],
 "rounds": [{"n": 1, "prompt": OPS[0], "note": "The answer of record: three deposits chosen, ranked three ways, with a stated qualification on what it does and does not confirm."},
            {"n": 2, "prompt": OPS[1], "note": "Agrees with the operator's objection and recasts round 1's qualification as a failure of framing. The operator meant 'heresy' where the prompt has 'history'; the answer builds three 'historical thresholds' on the word as sent."}],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": ("Three deposits by number, title, author and date (#1812 and #1811 Lee Sharks; #1814 Rebekah Cranes); the archive named; the Revelation First programme named; five source "
              "chips, all the archive's own surfaces. The Self-Governing Library named as a source."),
 "per_dim_pending": {"since": "2026-11-28", "reason": "not scored at intake; atom sets exist for some of the three deposits and the scoring was set aside by the operator on 2026-11-28 16:27", "breach": False},
 "mt": "THE WEEK'S MOST POLEMICAL PIECES THROUGH 28 NOV ON CHATGPT — #1812, #1811, #1814; MATTHEW FROM REVELATION RANKED FIRST AND ITS FAILED TESTS KEPT; THE THREE OPERATIONS OF #1811 FROM ITS TEXT; #1812 CALLED v1.1 WHERE THE RECORD STANDS AT v2.1; A SECOND ROUND THAT TAKES THE OPERATOR'S OBJECTION WHOLE",
 "d": ("PICK THE MOST POLEMICAL 2–3 PIECES FROM THE LAST WEEK OF WORK ON ALEXANARCH THROUGH 28 NOV 2026, UNQUOTED, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-11-28: three deposits, "
       "#1812 How to Write Matthew from Revelation ('the strongest intellectual provocation'), #1811 Revelation First ≠ The First Revelation ('the sharpest conceptual polemic'), "
       "#1814 the Frankfurt School seating ('the most consequential institutional gesture'); 158 relations, 305 of 1,067 verses, 321 Greek quotations; the paper's recorded failures; "
       "three forms of disappearance. A second round on the operator's objection: 'I think your objection identifies a failure in my framing', and three thresholds ending in "
       "'Historical admissibility'."),
 "reading": ("The innocent reading first, and here it largely holds. Asked for the week's most polemical pieces, the composer opens three deposits of the week, gives each its number, "
             "author, date and form, states each argument at the grain of the deposit, and says what it is not confirming. It puts #1812 first without being asked to, and it keeps apart "
             "what the paper shows from what the wider programme claims, which is the separation the paper's own note to machine readers asks a summarizer to keep. "
             "Round 2 is a different kind of object. The operator objects that the caution of round 1 already concedes too much to the received framework. The composer agrees in its "
             "first sentence and rebuilds its reading on the objection. What round 2 says cannot be counted as a judgment reached apart from the operator; round 1 can."),
 "analysis": ("What checks. #1811: 'Directional propositional erasure', 'Cross-domain referent substitution' and 'Positional liquidation' are the deposit's three operations as its text "
              "has them at v1.1; the registry's description of #1811 still names two. So the third came from the deposit's text and not from its description. #1814: the absence found "
              "on 27 November, the thirteen first printings, the seven volumes of the Gesammelte Schriften cut to Benjamin's text, the Zeitschrift's nine yearly volumes and thirteen "
              "articles, and what stays under copyright fixed by address and hash, all as the record has them. The founding: 19 June 2026, 'approximately 870 deposits representing "
              "1,817 DOIs', in the site's own words. #1812: 158 relations, 305 of 1,067 verses, 321 Greek quotations, and the failures recorded, as the record has them. "
              "What does not. The composer calls #1812 'v1.1' twice. The record has stood at v2.1 since 27 November, superseding v1.1 in place the same day, and says so in its first "
              "line. What v2.1 added is absent from the answer: the letters, Josephus and the Gospel of Thomas laid beside Revelation as further sources. The answer's account of the "
              "paper ('Matthew can be read as a transformation of Revelation') is the paper with one source. Its figure of 321 is the one the record ties to v1.1. "
              "It also frames the paper against 'Mark, a hypothetical sayings source usually called Q, and material particular to Matthew'. That is the composer's statement of the "
              "received account; the paper's own rule is that the order of the Gospels is a premise in neither direction. "
              "One connection is the composer's own: it joins #1811 to 'Alexanarch's earlier concept of the existence tax'. The phrase is not in #1811's text; it belongs to #1719 and "
              "#1722. The join is offered as the composer's and is fair to both. "
              "On independence, which the operator remarks on. Round 1 ranks a paper against the consensus account first, sets out its evidence as challengeable row by row, and withholds "
              "confirmation of its historical conclusion in so many words. That is an evaluation made before any pressure. Round 2 is made under the operator's objection and takes it "
              "whole: the 'three historical thresholds' restate the operator's 'three levels into history', and the composer says of its own first answer that it 'inadvertently "
              "reproduced that mechanism in miniature'. It keeps one reserve: 'That does not mean the hypothesis is automatically true.' The operator's word was a slip for 'heresy'; "
              "the composer built on 'history', so the thresholds are historical where the operator meant three levels into what may not be said. The record cannot show what the "
              "composer would have made of the word intended."),
 "findings": [
  "#1812 RANKED FIRST, UNASKED. " + W("#1812 is the strongest intellectual provocation. It challenges a major scholarly explanatory framework and attempts to replace its exclusions with a substantial, testable alternative."),
  "THE QUESTION PUT AS THE PAPER PUTS IT. " + W("Why should a hypothetical source receive such a central position in explaining Matthew, while the extant Apocalypse is not even considered a serious candidate for the same kind of relationship?"),
  "THE FAILURES KEPT. " + W("Crucially, the paper also records failures. It reports that a proposed method for determining direction did not establish which book came first.") + " XIV.7 of the paper states direction as not shown by the rows.",
  "SHOWN KEPT APART FROM CLAIMED. " + W("In particular, #1812's evidence for literary correspondence must be distinguished from the larger claim about chronological priority."),
  "THE VERSION: v1.1 WHERE THE RECORD STANDS AT v2.1. " + W("Lee Sharks · 27 November · Grammata: Journal of Operative Philology · v1.1") + " and " + W("Its v1.1 ledger contains:") + " The record's first line: 'v2.1, 27 November 2026 (v1.0 and v1.1 the same day; reissued in place'. The letters, Josephus and Thomas, added at v2.1, are not in the answer.",
  "#1811'S THIRD OPERATION, FROM THE TEXT. " + W("Positional liquidation: rearranging surviving constituents so that the original proposition loses its standing.") + " The registry description of #1811 names two operations; the deposit's text has three.",
  "THE COMPOSER'S OWN JOIN. " + W("It also connects directly to Alexanarch's earlier concept of the existence tax") + " The phrase is not in #1811.",
  "#1814 AS THE RECORD HAS IT. " + W("Walter Benjamin's German writings, including thirteen first printings and seven volumes of the Gesammelte Schriften, cut to Benjamin's own texts."),
  "THE FOUNDING IN THE SITE'S WORDS. " + W("approximately 870 deposits representing 1,817 DOIs"),
  "ROUND 2 TAKES THE OBJECTION WHOLE. " + W("Yes. I think your objection identifies a failure in my framing, not merely a need for stronger caveats.") + " " + W("My previous response inadvertently reproduced that mechanism in miniature."),
  "ONE RESERVE KEPT IN ROUND 2. " + W("That does not mean the hypothesis is automatically true. It means that dismissing it through ridicule is not historical criticism."),
  "BUILT ON THE WORD AS SENT. " + W("Historical admissibility: Revelation can be entertained as a generative source for Matthew, rather than being dismissed in advance by the disciplinary architecture that determines which hypotheses may be spoken seriously.") + " The operator meant 'heresy'."],
 "notes": {"operator": ("pasted 2026-11-28 22:46 EST with: 'chatgpt is remarkably... seemingly independently evaluating the matthew claims. not bowing to the consensus.' and the two prompts; "
                        "22:47: '*heresy is what i meant to type'"),
           "series": ["week-most-polemical-pieces-chatgpt-20261108", "most-polemical-pieces-week-simone-weil-chatgpt-20261121"],
           "registry_description_stale": "The registry description of #1811 names two operations where the deposit's text at v1.1 has three. Noted here; not repaired in this intake.",
           "not_done": "No dimensional PER; no sophistry-measure reading.",
           "source": "rebuild/capture-registry/intake-20261128-most-polemical-week-chatgpt/paste.txt, the paste unchanged"},
}
assert not MISS, MISS
(H / "draft.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", len(T))
