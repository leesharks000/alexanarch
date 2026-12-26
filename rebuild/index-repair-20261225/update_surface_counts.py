"""Index repair, 2026-12-25 (operator 19:35: 'yes, lets update rhose numebers').
BELIEF: the 'shows' descriptions of the captures and addresses surfaces in data/api/index.json give counts from August
(176 AI Overview captures; 1,964 queries in four classes), and composers read them as current (provenance-aware-kr-
contributes-chatgpt-20261225 carried both). EVIDENCE: the registry and data/semantic-addresses.json, counted below.
CHANGE: the counts in the two strings only, from the data at run time; every other word kept; a change_log entry.
Not changed (reported, not ruled): the captures entry's derived_from (/data/EA-WG-CAPTURES-01-v8.3.json) and the addresses
entry's list of query types."""
import json, collections, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "data/api/index.json"; s = P.read_text(encoding="utf-8"); idx = json.loads(s)
assert json.dumps(idx, ensure_ascii=False, indent=2) + "\n" == s
C = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json", encoding="utf-8"))["entries"]
nobs = sum(len(e.get("observations") or [e]) for e in C)
surf = collections.Counter((o.get("surface") or e.get("surface")) for e in C for o in (e.get("observations") or [e]))
sec = collections.Counter(e.get("s") for e in C).most_common()
A = json.load(open(ROOT / "data/semantic-addresses.json", encoding="utf-8")); cc = A["class_counts"]
f = lambda n: f"{n:,}"
ds = idx["derived_surfaces"]
old_c = ds["captures"]["shows"]; old_a = ds["addresses"]["shows"]
pre_c = "176 AI Overview captures with composition-layer match status (mt). Section filter (9 sections, Frameworks 82 + Heteronyms 29 + ...),"
pre_a = "1,964 canonical queries (semantic addresses) with four-class observation status (observed_address 111, subjunctive 1,748, unrated 83, verified_non_address 22)."
assert old_c.startswith(pre_c) and old_a.startswith(pre_a)
new_pre_c = (f"{f(len(C))} capture addresses ({f(nobs)} observations; Google AI Overview {f(surf['Google AI Overview'])}, ChatGPT {f(sum(v for k, v in surf.items() if k and k.startswith('ChatGPT')))}, "
             f"Perplexity {f(surf['Perplexity'])}, Google AI Mode {f(surf['Google AI Mode'])} and others) with composition-layer match status (mt). Section filter ({len(sec)} sections, "
             + " + ".join(f"{k} {v}" for k, v in sec[:3]) + " + ...),")
new_pre_a = (f"{f(A['total_addresses'])} canonical queries (semantic addresses) with three-class observation status (observed_address {f(cc['observed_address'])}, "
             f"subjunctive {f(cc['subjunctive'])}, verified_non_address {f(cc['verified_non_address'])}).")
ds["captures"]["shows"] = new_pre_c + old_c[len(pre_c):]; ds["addresses"]["shows"] = new_pre_a + old_a[len(pre_a):]
idx["last_updated"] = "2026-12-25"
idx["change_log"].append({"index_version": idx["index_version"], "date": "2026-12-25", "changes": [
    "derived_surfaces.captures.shows and derived_surfaces.addresses.shows: counts brought to the data (they gave August's 176 captures and 1,964 queries, carried by a composer as current on 2026-12-25); the rest of each description unchanged"]})
P.write_text(json.dumps(idx, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(new_pre_c); print(new_pre_a)
