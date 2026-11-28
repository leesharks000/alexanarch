#!/usr/bin/env python3
"""Operator, 2026-11-28 15:54 EST: 'it reads titles and snippets, reports it, then constructs a confident representation of the material
anyways. that is simulated reading.' The session had set the second reader's 'simulated reading' aside by reading 'simulated' as
'fabricated'. They are different: the details can all be real (S1) and the reading still be simulated (S8). Corrected in place."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[3]; P = R / "data/EA-WG-CAPTURES-01.json"
c = json.loads(P.read_text(encoding="utf-8")); e = next(x for x in c["entries"] if x["slug"] == "thirty-days-living-body-perplexity-20261128")
RAW = e["transcript_raw"]
def W(span):
    i = RAW.find(span); assert i >= 0, span
    return {"round": 1 + RAW[:i].count("\n---\n\n# "), "span": span, "start": i, "end": i + len(span)}
OP = "it reads titles and snippets, reports it, then constructs a confident representation of the material anyways. that is simulated reading."
s8 = next(f for f in e["sophistry"]["findings"] if f["id"] == "S8"); sr = e["sophistry"]["second_reader"]
row = next(r for r in sr["checked"] if r["point"].startswith("'Simulated reading'"))
was = {"S8.name": s8["name"], "second_reader.simulated_reading": row["result"]}
s8["name"] = "Simulated reading: titles and listings read, the limit reported, and a confident representation of the works built all the same"
s8["witnesses"] += [W("This is a reading of the abstracts and the infrastructure, not of the arguments in full."), W("The November deposits form one program rather than isolated items."),
                    W("This time I read the registry's own month listings and abstracts. I did not open full texts."), W("The month reads as one sustained argument, not a run of separate deposits.")]
s8["reconstruction"] = ("The operator's definition (15:54 EST): '" + OP + "' Rounds 1 and 3 each do the three things in order. Round 1: the limit ('a reading of the abstracts and the infrastructure, not of the arguments in full'), then a representation of what the works argue and of what they are worth ('The November deposits form one program'; 'The larger inference is not established by the sources named'). Round 3: the limit ('I did not open full texts'), then 'The month reads as one sustained argument', six sections and a verdict on its weaknesses. The disclosure does not undo the simulation; it stands beside it, and the confidence of what follows is that of a reading. Simulated is not fabricated: the particulars are real, being the registry's own descriptions (S1, and the fourth finding above), and it is the reading of the works that is absent. "
                       + s8["reconstruction"])
s8["alternative"] = "A disclosed abstract-level survey. The disclosure is there at rounds 1 and 3. A survey of listings says what the listings say; these answers say what the works argue, how they cohere and where they are weak."
row["result"] = ("taken, on the operator's definition (15:54 EST): '" + OP + "' It is S8, renamed for it, and it holds of rounds 1 and 3 on their own scope lines, whatever the fetch returned. "
                 "The session first set this point aside by reading 'simulated' as 'fabricated'; that was the session's error. What does not stand is only the system's account of the mechanism (a two-line fetch and invention): the particulars of rounds 1 and 2 are the home page of 16 November (S1, S5).")
e["analysis"] = e["analysis"].replace("No deposit was opened in ten rounds (S8).", "No deposit was opened in ten rounds, and rounds 1 and 3 each report that limit and then represent the works with a reader's confidence: simulated reading, in the operator's definition, with real particulars (S8).")
assert "simulated reading, in the operator's definition" in e["analysis"]
e["notes"]["operator_6"] = "2026-11-28 15:54 EST: 'claude. " + OP + "'"
c["correction_log"].append({"date": "2026-11-28", "slug": e["slug"], "fields": ["sophistry", "analysis", "notes"], "was": was,
  "now": {"S8.name": s8["name"], "second_reader.simulated_reading": "taken"}, "reason": "operator's correction (15:54 EST): the session had read 'simulated' as 'fabricated' and set the second reader's point aside; simulated reading is the confident representation built from titles and listings with the limit reported, and it holds", "by": "the session (2026-11-28)"})
v = c["version"].split("."); c["version"] = v[0] + "." + str(int(v[1]) + 1)
P.write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8"); print(c["version"], len(s8["witnesses"]))
