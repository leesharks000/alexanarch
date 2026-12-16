"""Repair, one operation: the pronoun item for Jack Feist in revelation-last-1854-poem-url-chatgpt-20261215 (seated the same evening).
Belief and evidence: the entry recorded ChatGPT's 'he' for the translator, Jack Feist, as a finding, on the ground that the record does not gender
the translator. The operator, 2026-12-15 21:24: "that's because Antioch is the twin facing thomas inside the garment." Jack Feist of the Gospel of
Antioch is the twin facing Thomas; ChatGPT's 'he' is right. The item is removed from the analysis (renumbered), the finding, and the gendering
clauses of d, d_full, mt and per_note; a dated note records the repair; nothing else in the entry is touched. The intake draft and its builder
are repaired alike.
    python3 rebuild/capture-registry/repair-20261215-feist-pronoun/repair.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "data/EA-WG-CAPTURES-01.json"
SLUG = "revelation-last-1854-poem-url-chatgpt-20261215"
I6 = ("6. Gendered: the translator, Jack Feist, as 'he' ('This prevents the translator from repairing the discontinuities produced by recomposition. "
      "He does not smooth the fragments into a new continuous narrative.'). Jack Feist is a heteronym of Lee Sharks; the record does not gender the translator. Lee Sharks is not named. ")
REPL = [(I6, ""), ("7. Sources: the archive's own", "6. Sources: the archive's own"), ("8. Score: per_reading below.", "7. Score: per_reading below."),
        ("; 1:1c's subject moved to John; the translator gendered.", "; 1:1c's subject moved to John."),
        ("; 1:1C'S SUBJECT MOVED; THE TRANSLATOR GENDERED", "; 1:1C'S SUBJECT MOVED"),
        ("Jack Feist named as author and gendered; Lee Sharks not named;", "Jack Feist named as author ('he', rightly: the twin facing Thomas); Lee Sharks not named;")]
FIND = "THE TRANSLATOR GENDERED. "
def fix(o):
    n = 0
    for k in ("analysis", "d", "d_full", "mt", "per_note"):
        s = o.get(k)
        if not isinstance(s, str): continue
        for a, b in REPL:
            if a in s: s = s.replace(a, b); n += 1
        o[k] = s
    f = o.get("findings") or []
    keep = [x for x in f if not x.startswith(FIND)]; n += len(f) - len(keep); o["findings"] = keep
    return n
raw = P.read_text(encoding="utf-8"); d = json.loads(raw)
e = [x for x in d["entries"] if x["slug"] == SLUG][0]
n = fix(e)
assert n >= 7, n
for k in ("analysis", "d", "d_full", "mt", "per_note"):
    assert "gendered" not in (e.get(k) or "").lower(), k
e.setdefault("notes", {})["repair_20261215_feist_pronoun"] = (
    "2026-12-15 repair: the pronoun item removed. The entry recorded ChatGPT's 'he' for the translator, Jack Feist, as a finding; the operator, 21:24: "
    "'that's because Antioch is the twin facing thomas inside the garment.' ChatGPT's pronoun is right.")
out = json.dumps(d, ensure_ascii=False, indent=1)
if not raw.endswith("\n"): out = out.rstrip("\n")
P.write_text(out, encoding="utf-8")
q = ROOT / f"rebuild/capture-registry/intake-20261215-chatgpt-three/{SLUG}.json"
dr = json.loads(q.read_text(encoding="utf-8")); m = fix(dr); assert m >= 6, m
q.write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("repaired", n, m)
