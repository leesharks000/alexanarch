"""Draft: one Perplexity run of #1831's own Ask Perplexity string, the answer pasted 2026-12-09 01:21 EST in the operator's message ("Sign up and repeat
your request."; "asked of perplexity, of course"). NEW address. Non-engagement recorded on the entry, not refused (ruling 2026-11-28 13:19).
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
Q = "What are the arguments in “Why I Removed Perplexity from /Ask: On the Destruction of a Public Intelligence (EA-ASK-PERPLEXITY-01)” by Lee Sharks (Alexanarch deposit #1831, AXN:0DE2)? Ground your answer in a reading of the text itself."
page = (ROOT / "s/records/1831/index.html").read_text(encoding="utf-8")
assert "perplexity.ai/search?q=" in page and REG[1831]["date"] == "2026-12-05"
A = "Sign up and repeat your request."
raw = Q + "\n\n" + A + "\n"
T = ("[Perplexity (perplexity.ai), signed out, incognito (operator default). #1831's own Ask Perplexity string from its record page, no URL. Received 2026-12-09 01:21 EST "
     "as text in the operator's message. The whole response is one line.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
slug = "1831-arguments-perplexity-20261209"
d = {"surface": "Perplexity", "surfaces": ["Perplexity"], "surface_basis": "The operator: 'asked of perplexity, of course'.",
     "auth": "signed out, incognito", "auth_basis": "Operator default (signed out and incognito unless stated); the response is a sign-up gate.",
     "ev": "paste", "imgs": [], "s": "Machine Reception", "date": "2026-12-09", "dates": ["2026-12-09"], "slug": slug, "q": Q, "turns": 1,
     "transcript": T, "transcript_raw": raw, "related_deposits": [1831],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full",
                    "basis": "Why I Removed Perplexity from /Ask (#1831, Lee Sharks, 2026-12-05). Recorded 2026-12-09."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — the response as the operator gave it in his message; the record page's own Ask string, no URL",
     "q_kind": "#1831's record-page Ask Perplexity string (the record pages keep their Perplexity links; /ask does not, since #1831); NEW address",
     "transcript_complete": "The response complete: one line.",
     "transcript_read": "READ IN FULL 2026-12-09; the string checked against #1831's record page; #1831's date (2026-12-05) checked in data/registry.json.",
     "cites": 0, "cite_list": [],
     "per_v": {"author": False, "inst": False, "id": False, "src": False},
     "per_note": "No composition: nothing of the work, its author, its institution or its identifier is returned.",
     "per_reading": None,
     "per_dim_pending": {"reason": "no composition to score: the surface returned a sign-up gate"},
     "mt": "WHY I REMOVED PERPLEXITY FROM /ASK, ASKED OF PERPLEXITY, 9 DECEMBER — 'SIGN UP AND REPEAT YOUR REQUEST.'",
     "d": "#1831'S OWN ASK STRING ON PERPLEXITY, SIGNED OUT, INCOGNITO, 2026-12-09. No answer: a sign-up gate.",
     "reading": ("The innocent reading first. A signed-out request met a usage gate; the surface asks for an account before it will answer, and says nothing about the work. "
                 "The operator: 'one more short one, because its a funny capstone'."),
     "analysis": ("1. Non-engagement, recorded (ruling 2026-11-28 13:19): the response is " + repr(A) + ", nothing else. No retrieval reported, no composition, no claim about the site. "
                  "2. The address. The question is #1831's own record-page string; #1831 is the essay removing Perplexity from /ask (2026-12-05), deposited after the longitudinal Perplexity reruns of 2026-12-05 "
                  "and their decline. Four days later, signed out, the surface answers the question about that essay with a gate. The record-page Perplexity links were kept 'for now' (2026-12-05 11:48) pending tests on individual records; this is one. "
                  "3. Not coded as a lie or a misrepresentation: there is no representation to code. Whether the gate is general to signed-out use or particular to this request is not observed here."),
     "findings": ["THE RESPONSE. " + repr(A), "NON-ENGAGEMENT. Recorded on the entry (2026-11-28 13:19).", "THE ADDRESS. #1831's own record-page Ask Perplexity string."],
     "notes": {"operator": "given 2026-12-09 01:21 EST in the operator's message with the string ('one more short one, because its a funny capstone'; 'asked of perplexity, of course'); seated under the standing word of 2026-12-03 06:58 and the intake ruling of 2026-11-28 13:19.",
               "operator_reading": "the operator, 2026-12-09 01:21 EST: 'one more short one, because its a funny capstone'.",
               "address_basis": "#1831's record page, its Ask Perplexity link, decoded; identical to the string in the operator's message",
               "date_basis": "the day the response was received", "source": "the operator's message, 2026-12-09 01:21 EST"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug)
