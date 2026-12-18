"""Repair of #1087 (EA-LACUNA-PROTOCOL-01, The Lacuna Mark): its own chain of custody, made legible under its own recovery rule.

Lee Sharks, 2026-12-18 10:35: "no one else appreciates the lacuna status of a lacuma deposit?"; 10:37: "yup, adopted" — keep the parallel
mint as historical witness, disclose the double mint as the record's own residual finding, correct the mint route with the prior value kept,
keep PR #13 and its branch. Found by Codex, working with Alice Thornburgh (lsdsupersoaker/how-to-save-the-world-alexanarch#2, 2026-12-17);
answered in leesharks000/alexanarch#1485.

The deposited text and the AXN are unchanged. Checked before writing: the branch entry (mint/0450-issue-12 at fcb869c3ce) carries
AXN:0450.UNCLASSIFIED.🗡️🧡🎇🔗🪄🧲 with the same hash as main's record (5acee833…), and the same mint_source main carries.
    python3 rebuild/repair-1087-lacuna-custody/repair_1087.py"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "scripts"))
import record_modification as RM
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
e = D[1087]
H = "5acee8333e352432c4e56f01947556aad3b840e20d38d0c03af88ac9c8cf06bc"
CUR = "AXN:0450.GOVERNANCE.🗡️🧡🎇🔗🪄🧲"; PAR = "AXN:0450.UNCLASSIFIED.🗡️🧡🎇🔗🪄🧲"
assert e["axn"] == CUR and e["hash"] == H and not e.get("axn_prior") and not e.get("remediation_note")
OLD = dict(e["mint_source"]); assert OLD["minted_via"] == "self_serve_validated_pr"
RECEIPT = "https://github.com/leesharks000/alexanarch/issues/12#issuecomment"  # the bot's receipt, 2026-07-17 14:28:37 UTC
MINT_MAIN = "b76a9022bfb56d5b0f3f5aa15eaffebe32998f51"; PIPE = "5eca83f7b490fbd230867436f62849e48fffb576"; BRANCH_HEAD = "fcb869c3ce871eb4970f49cc0b203b28e6bb7e59"

e["axn_prior"] = [{"axn": PAR, "hash": H, "until": "2026-07-17",
                   "why": ("a parallel mint, never held on main: the mint workflow minted issue #12 at 14:26:01 UTC on the branch mint/0450-issue-12 "
                           f"(head {BRANCH_HEAD[:10]}, PR #13, never merged) and posted this form as its receipt on issue #12; the same bytes were minted "
                           f"on main at 14:27:54 UTC (commit {MINT_MAIN[:10]}) with the family set GOVERNANCE. Kept as historical witness (#1087 §IV.4).")}]
e["mint_source"] = dict(OLD, minted_via="direct_repo_access", kind="manual_session_mint",
                        main_commit=MINT_MAIN,
                        parallel_mint={"by": ".github/workflows/mint-axn.yml", "at": "2026-07-17T14:26:01Z", "branch": "mint/0450-issue-12", "head": BRANCH_HEAD,
                                       "pull_request": "https://github.com/leesharks000/alexanarch/pull/13", "state": "open, never merged; kept as historical witness",
                                       "axn": PAR, "receipt": "issue #12, comment of 2026-07-17 14:28:37 UTC"},
                        note=("The record on main was minted by a working session with mint_deposit.py from issue #12, family set GOVERNANCE per the #1086 precedent; "
                              "minted_via previously read self_serve_validated_pr, the workflow's route, which this record did not take. Corrected 2026-12-18."))
e["remediation_note"] = (
    "The Lacuna Mark minted twice. On 17 July 2026 the mint workflow minted issue #12 at 14:26:01 UTC on a branch (mint/0450-issue-12), as "
    f"{PAR}, opened PR #13 and posted that form as its receipt on issue #12. At 14:27:54 UTC a working session minted the same bytes directly on main "
    f"(commit {MINT_MAIN[:10]}) with the family set GOVERNANCE, per the #1086 precedent: same position, same six glyphs, same SHA-256, a different family word. "
    "PR #13 was never merged. The record has carried GOVERNANCE on main from its first commit there, so the parallel form never was its state; the receipt "
    "named a state the record never held, and nothing on the record said so for five months, until a reader working with Alice Thornburgh traced it "
    "(lsdsupersoaker/how-to-save-the-world-alexanarch#2, 2026-12-17). Thirteen minutes after the double mint, commit "
    f"{PIPE[:10]} made the single deposit pipeline (scripts/deposit_pipeline.py) and retired the manual path whose number-picking produced the collisions "
    "this record's §V discloses; DEPOSIT-FLOW.md formalizes the family override as 'the #1086/#1087 precedent'. Under this record's own recovery rule "
    "(§IV.4: the prior derivative 'RETAINED as historical witness (superseded, not deleted)'), the parallel form is kept as a prior form of the record, "
    "PR #13 and its branch are kept as evidence, and the mint route is corrected with its earlier value kept in the record's history. This is the record's "
    "own residual finding, disclosed as §V discloses its others. https://github.com/leesharks000/alexanarch/pull/13 · "
    f"https://github.com/leesharks000/alexanarch/commit/{MINT_MAIN} · https://github.com/leesharks000/alexanarch/issues/1485")
RM.touch(e, "mint_source", "the mint route corrected: minted directly on main by a working session (commit b76a9022bf), not through the workflow's PR; the parallel workflow mint recorded; at the author's word (2026-12-18 10:37: 'yup, adopted')", was=OLD["minted_via"], now="direct_repo_access")
RM.touch(e, "axn_prior", "the workflow's parallel mint, AXN:0450.UNCLASSIFIED (branch mint/0450-issue-12, PR #13, never merged), kept as historical witness under §IV.4; the AXN is unchanged", now=PAR)
RM.touch(e, "remediation_note", "the double mint of 2026-07-17 disclosed as the record's own residual finding; found by Codex working with Alice Thornburgh, answered in #1485")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

A = json.loads((ROOT / "data/api/axn-aliases.json").read_text(encoding="utf-8"))
assert PAR not in A["aliases"]
A["aliases"][PAR] = {"deposit_number": 1087, "hex": "0450", "axn": CUR, "record": "https://www.alexanarch.org/s/records/1087/",
                     "basis": "a parallel mint on the unmerged branch mint/0450-issue-12 (PR #13), receipt on issue #12, 2026-07-17; never the record's state on main; added 2026-12-18"}
A["count"] = len(A["aliases"])
(ROOT / "data/api/axn-aliases.json").write_text(json.dumps(A, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("repaired #1087:", e["date_modified"], "| aliases", A["count"])
