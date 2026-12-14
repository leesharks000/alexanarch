"""Remediation note on #1847, If Revelation First Is True: the comparison with Aristotle, made specific.
The author, 2026-12-13 20:38: "and remediation note on if rev first is true - the comparison with aristotle is more specific. aristotle wrote
as a metic of the political economy of athens, then for thousands of years has been made to stand as authority for a center from which he was
excluded - review from the position of the excluded".
First remediation note on the record; one modification row; canonical bytes and AXN unchanged.
    python3 rebuild/remediation-1847-aristotle-metic/remediate.py && python3 scripts/build_record_api.py && python3 scripts/rerender_records.py 1847 && python3 scripts/generate_node_declaration.py"""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "data/registry.json"
raw = P.read_text(encoding="utf-8")
reg = json.loads(raw)
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
assert dump(reg) == raw.rstrip("\n"), "registry format not reproduced; stop"
D = {int(x["deposit_number"]): x for x in reg["deposits"]}
d = D[1847]; assert not d.get("remediation_note")
sp = lambda s: re.sub(r"\s+", " ", s)
t1806 = sp((ROOT / f"data/texts/AXN-{D[1806]['hex']}-text.md").read_text(encoding="utf-8"))
pol = sp((ROOT / "data/corpora/aristotle/text/tlg035-Politics.txt").read_text(encoding="utf-8"))
t1847 = sp((ROOT / f"data/texts/AXN-{D[1847]['hex']}-text.md").read_text(encoding="utf-8"))
G = "ὁ δὲ πολίτης οὐ τῷ οἰκεῖν που πολίτης ἐστίν (καὶ γὰρ μέτοικοι καὶ δοῦλοι κοινωνοῦσι τῆς οἰκήσεως)"
assert G in pol and G in t1806 and "Aristotle's standing in Athens, 367–347 and 335–323." in t1806
assert "He describes the situation of Athens." in t1847 and "His books were taken by Sulla and reorganized at Rome." in t1847
NOTE = ("2026-12-13: Aristotle, made specific. The section \"Not only Revelation\" sets Aristotle beside Revelation through Politics 1253a and through the taking of his books to Rome. "
  "The author, 2026-12-13 20:38: \"the comparison with aristotle is more specific. aristotle wrote as a metic of the political economy of athens, "
  "then for thousands of years has been made to stand as authority for a center from which he was excluded - review from the position of the excluded\". "
  "Aristotle wrote in Athens as a metic (μέτοικος), a free resident without citizenship, under a citizen patron and taxed for the privilege, 367–347 and 335–323. "
  "The Politics defines the citizen from that position: " + G + ", \"the citizen is not a citizen by dwelling somewhere, for metics and slaves share the dwelling\" (III.1, 1275a5). "
  "For thousands of years he has been made to stand as the authority of the centre from which he was excluded. "
  "The book is read from the position of the excluded in From the Position of the Rejected (#1806, v1.1 of #1805), with its dialogue Through Another's Mouth (#1807). "
  "Canonical bytes and AXN unchanged.")
for n in (1805, 1806, 1807): assert n in D, n
d["remediation_note"] = NOTE
d.setdefault("modifications", []).append({"date": "2026-12-13", "field": "remediation_note",
  "reason": "at the author's word, 2026-12-13 20:38 ('remediation note on if rev first is true - the comparison with aristotle is more specific'); Aristotle as metic, made to stand as authority for the centre that excluded him; #1806; canonical bytes and AXN unchanged",
  "now": "set"})
P.write_text(dump(reg) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
print("set; note", len(NOTE), "chars")
