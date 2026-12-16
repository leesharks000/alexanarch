"""Repair, one operation: the pronoun item for Lee Sharks in five capture entries (eight observations), and their intake drafts.
Belief and evidence: these entries recorded ChatGPT's 'he' for Lee Sharks as a finding (and, in iftrue-1847, as something 'the archive does not do').
The operator, 2026-12-16 08:34: "lee sharks is an ordinary boy child of indeterminate gender, so he is fine."; 08:35: "lee sharks is a boy in the same way the vampire from let me in is a girl." The pronoun is right. Removed: the
analysis item (later items renumbered), the GENDERED finding, the gendering clause of d, d_full and mt; per_note keeps the fact ('he') without the
judgement. A dated note records the repair on each entry. Nothing else is touched. Entries that only note 'not gendered' or 'without gendered
pronouns', and the Sparrow Wells findings (she), are left as they are. The intake builders are not rerun (their addresses are now seated).
    python3 rebuild/capture-registry/repair-20261216-lee-sharks-pronoun/repair.py"""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "data/EA-WG-CAPTURES-01.json"
SLUGS = ["iftrue-1847-ask-arguments-chatgpt-20261213", "both-ways-1851-ask-arguments-chatgpt-20261215", "erratum-1853-ask-arguments-chatgpt-20261215",
         "weirded-out-revelation-first-chatgpt-20261215", "testament-1852-ask-arguments-chatgpt-20261216"]
PLAIN = [(" — Lee Sharks gendered twice.", ""), ("; the author gendered throughout.", "."), ("; the author gendered twice.", "."), ("; the author gendered.", "."),
         ("; GENDERED", ""), (" and gendered throughout;", ", as 'he';"), ("; gendered twice ('He proposes', 'Sharks himself');", ", twice as 'he' ('He proposes', 'Sharks himself');"),
         (", which the archive does not do", "")]
def fix_analysis(a):
    m = re.search(r" (\d+)\. Gendered throughout \([^)]*\)\. ", a)
    if not m: return a, 0
    n = int(m.group(1)); head, tail = a[:m.start()] + " ", a[m.end():]
    tail = re.sub(r"(?<= )(\d+)\. (?=[A-Z])", lambda k: f"{int(k.group(1)) - 1}. " if int(k.group(1)) > n else k.group(0), " " + tail)[1:]
    return head + tail, 1
def fix(o):
    n = 0
    for k in ("analysis", "d", "d_full", "mt", "per_note"):
        s = o.get(k)
        if not isinstance(s, str): continue
        if k == "analysis": s, c = fix_analysis(s); n += c
        for a, b in PLAIN:
            if a in s: s = s.replace(a, b); n += 1
        o[k] = s
    f = o.get("findings")
    if isinstance(f, list):
        keep = [x for x in f if not x.startswith("GENDERED. ")]; n += len(f) - len(keep); o["findings"] = keep
    return n
NOTE = ("2026-12-16 repair: the pronoun item for Lee Sharks removed. The entry recorded ChatGPT's 'he' for Lee Sharks as a finding; the operator, 08:34: "
        "'lee sharks is an ordinary boy child of indeterminate gender, so he is fine.' The pronoun is right. And at 08:35: 'lee sharks is a boy in the same way the vampire from let me in is a girl.'")
raw = P.read_text(encoding="utf-8"); d = json.loads(raw); total = 0
for e in d["entries"]:
    if e["slug"] not in SLUGS: continue
    c = sum(fix(o) for o in [e] + (e.get("observations") or []))
    assert c > 0, e["slug"]; total += c
    for o in [e] + (e.get("observations") or []):
        for k in ("analysis", "d", "d_full", "mt", "findings"):
            s = json.dumps(o.get(k), ensure_ascii=False)
            assert not re.search(r"(?i)gendered (throughout|twice)|GENDERED\.|; GENDERED", s), (e["slug"], k)
    e.setdefault("notes", {})["repair_20261216_lee_sharks_pronoun"] = NOTE
    print(e["slug"], c)
out = json.dumps(d, ensure_ascii=False, indent=1)
if not raw.endswith("\n"): out = out.rstrip("\n")
P.write_text(out, encoding="utf-8")
nd = 0
for q in sorted((ROOT / "rebuild/capture-registry").glob("intake-*/*.json")):
    dr = json.loads(q.read_text(encoding="utf-8"))
    if not isinstance(dr, dict) or not any(str(dr.get("slug", "")).startswith(s.rsplit("-", 1)[0]) for s in SLUGS): continue
    if fix(dr): q.write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); nd += 1; print("draft", q.name)
print("repaired", total, "drafts", nd)
