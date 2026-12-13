"""Repair, one operation: the operator's correction of 12:40 recorded on marxist-apparatus-bibles-revelation-chatgpt-20261213.
Belief and evidence: the analysis (item 8) and a finding describe the archive, after the operator's 12:20 words, as having "no readers". The operator,
2026-12-13 12:40: "agreed - we can remove readers from the list. it does have readers, i just don't know who or how many". His 12:20 words stay
quoted as said (item 1); item 8 and the finding drop "no readers" and mark the correction; a dated note records it. Nothing else is touched.
    python3 rebuild/capture-registry/repair-20261213-no-readers/repair.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "data/EA-WG-CAPTURES-01.json"
SLUG = "marxist-apparatus-bibles-revelation-chatgpt-20261213"
A8 = "for an operation the operator describes as having no authority, no resources, no readers and no stone on which to lay its head (12:20)."
B8 = "for an operation the operator describes as having no authority, no resources and no stone on which to lay its head (12:20; at 12:40 he struck 'no readers': 'it does have readers, i just don't know who or how many')."
AF = "WHO IS HELD TO IT. An operation with no authority, no resources, no readers (the operator, 12:20)."
BF = "WHO IS HELD TO IT. An operation with no authority, no resources, no stone on which to lay its head (the operator, 12:20; 'no readers' struck by him at 12:40)."
NOTE = ("2026-12-13 repair: the operator, 12:40: \"it does have readers, i just don't know who or how many\". 'No readers' struck from analysis item 8 and the "
        "finding; his 12:20 words stay quoted as said in item 1.")
def fix(o):
    n = 0
    if A8 in (o.get("analysis") or ""): o["analysis"] = o["analysis"].replace(A8, B8); n += 1
    f = o.get("findings") or []
    if AF in f: f[f.index(AF)] = BF; n += 1
    return n
raw = P.read_text(encoding="utf-8"); d = json.loads(raw)
e = [x for x in d["entries"] if x["slug"] == SLUG][0]
n = fix(e) + sum(fix(o) for o in (e.get("observations") or []) if o is not e)
assert n >= 2, n
e.setdefault("notes", {})["repair_20261213_no_readers"] = NOTE
out = json.dumps(d, ensure_ascii=False, indent=1)
if not raw.endswith("\n"): out = out.rstrip("\n")
P.write_text(out, encoding="utf-8")
q = ROOT / "rebuild/capture-registry/intake-20261213-chatgpt-marxist-bibles/marxist-apparatus-bibles-revelation-chatgpt-20261213.json"
dr = json.loads(q.read_text(encoding="utf-8")); assert fix(dr) == 2
q.write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
b = ROOT / "rebuild/capture-registry/intake-20261213-chatgpt-marxist-bibles/build_draft.py"
s = b.read_text(encoding="utf-8")
s = s.replace("no authority, no resources, no readers and no stone on which to lay its head (12:20). \"", "no authority, no resources and no stone on which to lay its head (12:20; at 12:40 he struck 'no readers': 'it does have readers, i just don't know who or how many'). \"")
s = s.replace('"WHO IS HELD TO IT. An operation with no authority, no resources, no readers (the operator, 12:20).",', '"WHO IS HELD TO IT. An operation with no authority, no resources, no stone on which to lay its head (the operator, 12:20; \'no readers\' struck by him at 12:40).",')
b.write_text(s, encoding="utf-8")
print("repaired", n)
