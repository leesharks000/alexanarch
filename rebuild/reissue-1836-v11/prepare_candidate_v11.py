"""Reissue candidate v1.1 (#1836, in place) from revelationfirst-com drafts/THE-NEW-TESTAMENT-IS-NOT-A-CHRISTIAN-BOOK-v1.1.md (8543869):
the draft's status lines become the deposit's. The author, 2026-12-07 20:56: "yes - lets revise. its all over the place"; 21:55 "lets version".
    python3 rebuild/reissue-1836-v11/prepare_candidate_v11.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
s = (H / "THE-NEW-TESTAMENT-IS-NOT-A-CHRISTIAN-BOOK-v1.1.md").read_text(encoding="utf-8")
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
rep("Draft of version 1.1 · 7 December 2026 · ", "Version 1.1 · 7 December 2026 · ")
rep("v1.0 deposited at the author's word as #1836; this revision at the author's word of 20:56 (\"lets revise. its all over the place\"), not yet deposited.",
    "v1.0 deposited at the author's word as #1836; v1.1 reissued in place at the author's word (20:56, \"lets revise. its all over the place\"; 21:55, \"lets version\").")
rep("Kind               : history (EA-REVFIRST-NTNC-01 v1.1, draft;\n                     v1.0 is #1836)", "Kind               : history (EA-REVFIRST-NTNC-01 v1.1, in place;\n                     v1.0 deposited 2026-12-07)")
rep("Canonical source   : alexanarch.org (AXN at deposit); drafts at\n                     revelationfirst.com", "Canonical source   : alexanarch.org, #1836; drafts at\n                     revelationfirst.com")
rep("Status             : Draft of v1.1. Not yet deposited.", "Status             : Deposited; v1.1 in place.")
rep(' "creativeWorkStatus": "Draft",', ' "creativeWorkStatus": "Published",')
rep("(EA-REVFIRST-NTNC-01 v1.1, draft; v1.0 is Alexanarch #1836).", "(EA-REVFIRST-NTNC-01 v1.1, Alexanarch #1836).")
assert "Draft" not in s.split("## Notes")[0][:4000] and "not yet deposited" not in s
(H / "candidate-v1.1.md").write_text(s, encoding="utf-8")
print("candidate-v1.1.md", len(s.split()), "words")
