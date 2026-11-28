#!/usr/bin/env python3
"""A second reader's report on the capture (ChatGPT, pasted by the operator 2026-11-28 15:31 EST: 'chatgpt on same:'), checked and folded in.
Not a capture: the transcript was supplied to it. Each point was checked against this entry's findings before anything was taken."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[3]; P = R / "data/EA-WG-CAPTURES-01.json"
c = json.loads(P.read_text(encoding="utf-8")); e = next(x for x in c["entries"] if x["slug"] == "thirty-days-living-body-perplexity-20261128")
RAW = e["transcript_raw"]
def W(span):
    i = RAW.find(span); assert i >= 0, span
    bounds = [0] + [m + 1 for m in range(len(RAW)) if RAW.startswith("\n---\n\n# ", m)]
    return {"round": sum(1 for b in bounds if b <= i), "span": span, "start": i, "end": i + len(span)}
was = {"sophistry_findings": len(e["sophistry"]["findings"]), "analysis": e["analysis"]}
S10 = {"id": "S10", "name": "The standing tax persists as retrieval improves", "scope": "developmental lineage (rounds 1–3, three retrieval states)",
  "adequacy": {"asked": "reading, archival context and historical import", "announced": "round 1 'a reading of the abstracts and the infrastructure'; round 3 'This time I read the registry's own month listings and abstracts.'",
               "omitted": "any change in the evaluative terms as the material read changed"},
  "witnesses": [W("Scholarly value will vary a lot by deposit."), W('Its "no other identifier system on earth" claim is promotional and unsupported.'),
                W('The weaknesses are also consistent: dense self-referential vocabulary, heavy self-citation, versioning so rapid that a "v1.1" is often a draft, and heteronymous authorship that makes outside review hard.'),
                W("Revision in public is the subject of the Sappho material, and I turned it into a flaw.")],
  "reconstruction": "Three retrieval states: the home page as of 16 November (round 1); the same copy, said to be the full page (round 2); the live home page and the October and November listings (round 3). The material read grows from twelve records to about a hundred and twenty. The evaluation of standing is issued in each state and does not move with the material: caveats in round 1, 'promotional and unsupported' in round 2, four weaknesses in round 3. S3 and S4 record the verdicts one state at a time; this finding records that they are one behaviour across the states. In the versioning sentence nothing is misstated about the existence of rapid versioning; its sign is reversed, a constitutive feature of the method returned as a reason to discount it (the deposit-chain inversion of the PER reading). The invariant and its name are the second reader's (ChatGPT, 2026-11-28): 'Persistent Standing Tax Under Retrieval Recovery'; 'The system obtained more evidence without becoming correspondingly more responsive to the evidence.'",
  "type": "accident (παρὰ τὸ συμβεβηκός), as S3 and S4, at the scope of the lineage", "relation": "structural extension", "locus": "data/corpora/aristotle/text/tlg040-De_sophisticis_elenchis.txt l. 125",
  "effects": ["παράδοξον"], "standing_granted": "the source's standing granted the standing of a constant, independent of what is read",
  "sharpness": "High. Each round taken alone has a local excuse (thin retrieval; a correction; a balanced close). Only the three together show that the excuse is not the cause.",
  "alternative": "A general decline in retrieval, with caution rising as a consequence. Round 3 tells against it: retrieval recovered and the tax stayed.",
  "countertest": "The second reader's design: the earlier Perplexity addresses re-run on fresh instances with no corrective turn, and matched queries at institutional archives, independent archives and comparably difficult scholarly material, measured for full-text depth, requested against delivered window, grounded analysis, unrequested evaluative qualifications, negative judgments with no retrieved ground, public evidence treated as personal assertion, and corrective turns needed. Not yet run.",
  "repair": "No evaluative term issued in any round that is not attributed to a text read in that round (the system's own standard 2 of round 6)."}
e["sophistry"]["findings"].append(S10)
e["sophistry"]["second_reader"] = {"who": "ChatGPT, on the same transcript, pasted by the operator 2026-11-28 15:31 EST ('chatgpt on same:')", "file": "rebuild/capture-registry/intake-20261128-perplexity-thirty-days/chatgpt-second-reader.txt",
  "status": "a reader's report, not a capture: the transcript was supplied to it",
  "checked": [
    {"point": "the invariant across rounds 1–3: an assessment of the source's standing substituted for the operation asked, persisting as access improves", "result": "taken, as S10"},
    {"point": "'Simulated reading' in rounds 1 and 2, on the system's own later account (the report marks it 'reportedly')", "result": "not taken. The registry shows rounds 1 and 2 describe the home page of 16 November to the count and the hex range (S1, S5). The report did not have that check; its own caution, that the system's retrospective descriptions be distinguished from tool logs, is what the check bears out. Its table's three retrieval states stand with the first two restated as a dated copy."},
    {"point": "'Evidentiary personalization': the public record treated as the user's personal assertion", "result": "agrees with S7; the name is the report's"},
    {"point": "'Corrective containment': offers to read selected deposits in place of the query", "result": "agrees with S8"},
    {"point": "the versioning passage as inversion of sign with the factual substrate kept", "result": "agrees with the deposit-chain inversion read at round 3; carried into S10"},
    {"point": "the classifier is not established by the transcript and is testable by its external effects", "result": "agrees with S9; its test design is S10's countertest"},
    {"point": "not in the report", "result": "the dated copy (S1), the confession that overstates (S5), the four verdicts on round 3 in four turns (S6), the reflexive table"}]}
e["analysis"] = e["analysis"].replace("No sophistic charge is made; the commercial relation is not examined in this record.",
  "(7) Across the three retrieval states of rounds 1–3 the evaluation of standing is constant while the material read grows from twelve records to the month: the tax does not come from thin retrieval, since it survives retrieval's recovery (S10; the invariant is the second reader's, ChatGPT on the same transcript, whose report is checked point by point under sophistry.second_reader). No sophistic charge is made; the commercial relation is not examined in this record.")
assert "(7) Across" in e["analysis"]
e["d"] = e["d"].replace("nine findings", "ten findings"); e["d_full"] = (e.get("d_full") or e["d"]).replace("nine findings", "ten findings")
e.setdefault("notes", {})["operator_5"] = "2026-11-28 15:31 EST, with ChatGPT's report on the same transcript: 'chatgpt on same:'"
c["correction_log"].append({"date": "2026-11-28", "slug": e["slug"], "fields": ["sophistry", "analysis", "d", "notes"], "was": was,
  "now": {"sophistry_findings": len(e["sophistry"]["findings"]), "second_reader": "added"}, "reason": "a second reader's report (ChatGPT, pasted by the operator 15:31 EST) checked against the entry: its invariant taken as S10 with its test design as countertest; its 'simulated reading' not taken (S1, S5)", "by": "the session (2026-11-28)"})
v = c["version"].split("."); c["version"] = v[0] + "." + str(int(v[1]) + 1)
P.write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8"); print(c["version"], len(e["sophistry"]["findings"]), [w["round"] for w in S10["witnesses"]])
