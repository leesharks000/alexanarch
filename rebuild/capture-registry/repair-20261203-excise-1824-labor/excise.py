#!/usr/bin/env python3
"""Excise from the capture how-to-compose-a-messiah-1824-arguments-link-chatgpt-20261203 the second turn and its
answer, which came from the operator's signed-in ChatGPT account (LABOR) and are not a capture.

The operator, 2026-12-03 (EST): 13:10 "those aren't captures - those are forwarded from conversation with labor, my
signed in chatgpt accony"; 13:14 "the athens and jerusalem exchange was labor, so well excise it from the registry at
next bundle"; 14:04 "i already ruled that we'll excise it".

The excised text is not kept in the registry. What is kept is the record of the cut: the SHA-256 and length of every
field as it was, the SHA-256 and length as it is, the reason and the ruling (`_excisions`, and a correction_log entry
whose `was` holds hashes, not text). scripts/check_capture_registry.py admits a shortened transcript only where an
`_excisions` record names the slug and both hashes match the base and the current transcript.

    python3 rebuild/capture-registry/repair-20261203-excise-1824-labor/excise.py
"""
import hashlib, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
REG = ROOT / "data/EA-WG-CAPTURES-01.json"
SLUG = "how-to-compose-a-messiah-1824-arguments-link-chatgpt-20261203"
DATE = "2026-12-03"
RULING = ("Lee Sharks, 2026-12-03 13:10 EST: \"those aren't captures - those are forwarded from conversation with labor, "
          "my signed in chatgpt accony\"; 13:14: \"the athens and jerusalem exchange was labor, so well excise it from the "
          "registry at next bundle\"; 14:04: \"i already ruled that we'll excise it\"")
REASON = ("The second turn (the operator's, received 12:40 EST) and the answer after it were forwarded from the operator's "
          "signed-in ChatGPT account (LABOR), not run on the signed-out interface; a signed-in LABOR session is not a "
          "capture. Attached to this capture in error at intake (2026-12-03 12:40), on the assumption that it continued "
          "the signed-out session.")
h = lambda s: hashlib.sha256(json.dumps(s, ensure_ascii=False, sort_keys=True).encode() if not isinstance(s, str) else s.encode()).hexdigest()

P = json.loads(REG.read_text(encoding="utf-8"))
e = next(x for x in P["entries"] if x["slug"] == SLUG)
import copy; before = copy.deepcopy(e)

t = e["transcript"]; k = t.index("\n\n[OPERATOR] it is a fused literary tradition")
e["transcript"] = t[:k].rstrip() + "\n"
HDR = ("The first answer received 12:34 EST as an attachment; the operator's second turn and the second answer received 12:40 EST in his "
       "message, the turn before a '$' and the answer after it, attached to this session by content (it answers in the paper's terms and "
       "continues the search). ")
assert e["transcript"].count(HDR) == 1
e["transcript"] = e["transcript"].replace(HDR, "The answer received 12:34 EST as an attachment. ")
r = e["transcript_raw"]; k = r.index("\n\n=== second answer, received 12:40 EST ===")
e["transcript_raw"] = r[:k].rstrip() + "\n"
e["turns"] = 1
e["related_deposits"] = [x for x in e["related_deposits"] if x not in (1758, 165, 1759, 1798)]  # named only for the second answer
e["cite_list"] = [c for c in e["cite_list"] if "(second answer)" not in (c.get("note") or "")]
for i, c in enumerate(e["cite_list"], 1):
    c["n"] = i
e["cites"] = len(e["cite_list"])
e["transcript_class"] = ("CAPTURE-TIME VERBATIM RECORD — paste of the composer's answer on the unauthenticated interface; "
                         "the prompt the record page's Ask ChatGPT string with the record URL")
e["transcript_complete"] = "The answer complete as supplied. Source chips, image captions and the coda's notation as pasted; no URLs."
tr = e["transcript_read"]; e["transcript_read"] = tr[:tr.index("; the second answer's")]
rd = e["reading"]; e["reading"] = rd[:rd.index(" The second takes")].replace("The first answer reads", "The answer reads")
an = e["analysis"]; e["analysis"] = an[:an.index(" 5. The second answer")]
e["findings"] = [f for f in e["findings"] if not f.startswith(("THE OPERATOR'S TURN", "THE TESTAMENT, TRUE", "THE SPEAKING POSITION",
                                                                "FUSION.", "A SECTION PROPOSED"))]
e["mt"] = ("HOW TO COMPOSE A MESSIAH ON CHATGPT WITH THE LINK — V1.2 READ AT GRAIN AND LABELLED V1.1; THE CITATION'S STANDING "
           "RECAST AS 'SHARED WORDING'")
e["d"] = e["d_full"] = ("THE ARGUMENTS OF #1824, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-03, ONE ANSWER, THE RECORD PAGE'S "
                        "ASK STRING WITH THE RECORD URL, THE DAY OF DEPOSIT: fifteen sections from the five constraints to the "
                        "coda, and an assessment.")
n = e["notes"]
n["operator"] = n["operator"].replace("; the second turn and answer in his message of 12:40 EST, before and after a '$'", "")
for x in ("operator_turn_2", "session_basis"):
    n.pop(x, None)
n["not_done"] = n["not_done"].replace("; the second answer's Sappho and In the Midst of the Seven claims were checked for presence, not read against the records", "")
n["source"] = "rebuild/capture-registry/intake-20261203-chatgpt-1823-1825-three-weeks/run-1824-arguments-link-20261203.txt, unchanged"
n["excised"] = f"{DATE}: the second turn and answer (LABOR, the operator's signed-in account), at the operator's ruling; see _excisions and correction_log"

# every per_dim evidence span must survive in the transcript as cut
miss = [a["evidence"] for a in (e.get("per_dim") or {}).get("atoms", []) if a.get("present") and a.get("evidence") and a["evidence"] not in e["transcript"]]
assert not miss, miss

changed = [k for k in e if e.get(k) != before.get(k)]
P.setdefault("_excisions", {})[SLUG] = {
    "date": DATE, "field": "transcript",
    "prior_sha256": h(before["transcript"]), "prior_len": len(before["transcript"]),
    "sha256": h(e["transcript"]), "len": len(e["transcript"]),
    "reason": REASON, "ruling": RULING,
    "rule": "A transcript may shorten only by an excision recorded here, both hashes matching (check_capture_registry.py). The excised text is not kept.",
}
P["correction_log"].append({"date": DATE, "slug": SLUG, "fields": changed,
                            "was": {k: {"sha256": h(before[k]), "len": len(json.dumps(before[k], ensure_ascii=False))} for k in changed},
                            "now": "the second turn and answer removed from every field; the first answer, its reading and its scores unchanged",
                            "reason": REASON + " " + RULING, "by": "Claude (TACHYON), claude.ai session 01NyzQpk"})
REG.write_text(json.dumps(P, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("excised:", len(before["transcript"]), "→", len(e["transcript"]), "; fields:", changed)
