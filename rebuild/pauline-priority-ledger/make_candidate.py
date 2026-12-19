"""Make the v1.0 deposit candidate of the Pauline Priority Ledger from the working file v0.14 (revelationfirst-com
unfolding/notebook/work/priority/PAULINE-PRIORITY-LEDGER.md), at the author's word of 2026-12-18 20:43:
"talos morrow. both alexanarch and uts own page on revfirst, linked into the relations instrument where relevant, and built into the revfirst huggifn face".
    python3 rebuild/pauline-priority-ledger/make_candidate.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
s = (H / "working-v0.14.md").read_text(encoding="utf-8")
ATT = "https://alexanarch.org/data/attachments/ea-revfirst-priority-01/pauline-priority-ledger-notebook.zip"
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
TITLE = "The Pauline Priority Ledger: An Accounting of Every Item Cited for Paul's Letters before Revelation"
rep("# The Pauline Priority Ledger — working file v0.14\n\n**Status:** working file, not deposited. Opened 18 December 2026 at Lee Sharks's word. His words, verbatim, spelling kept:",
    "# " + TITLE + "\n\n**Designation:** EA-REVFIRST-PRIORITY-01 · v1.0 · 18 December 2026\n\n**Byline:** Talos Morrow\n\n"
    "**Status.** Deposited 18 December 2026 at Lee Sharks's word, 20:43: \"talos morrow. both alexanarch and uts own page on revfirst\". The working file continues at revelationfirst.com (unfolding/notebook/work/priority/PAULINE-PRIORITY-LEDGER.md); this deposit is its v1.0. "
    "The ledger was opened that day at his word. His words, verbatim, spelling kept:")
rep("The script, the patterns and the output are in `counts/` beside this file (`coverage.py`, `rows.json`, `coverage.json`).",
    "The script, the patterns and the output are in `counts/` (`coverage.py`, `rows.json`, `coverage.json`), in the working notebook attached to this deposit: " + ATT + " (the `counts/` folder, the readers' pass and every quotation check, with the working file at v0.14).")
rep("and listed in `counts/deposits-cited.txt` beside this file.", "and listed in `counts/deposits-cited.txt` in the attached notebook.")
rep("The file remains a working file, not deposited. A deposit waits for Lee's word, with byline and venue asked first.",
    "Deposited as v1.0 under the byline Talos Morrow, 18 December 2026; the working file continues on revelationfirst.com.")
rep("## Version\n", "## Version\n\n- **v1.0** (18 December 2026, deposited). At Lee's word, 20:43: byline Talos Morrow; deposited on alexanarch, with its own page on revelationfirst.com, linked into the Open Relations Instrument where relevant. The text is v0.14 with the head, the status lines and this note changed; the working notebook is attached.\n")
assert "working file v0" not in s.split("\n", 1)[0]
(H / "candidate-v1.0.md").write_text(s, encoding="utf-8"); print("ok", len(s))
