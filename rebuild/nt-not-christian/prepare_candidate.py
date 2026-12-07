"""Prepare the deposit candidate of The New Testament Is Not a Christian Book (Lee Sharks, with Sparrow Wells and Dr. Orin Trace;
EA-REVFIRST-NTNC-01) from revelationfirst-com 85ce5b7 (drafts/THE-NEW-TESTAMENT-IS-NOT-A-CHRISTIAN-BOOK-v0.18.md).
The author, 2026-12-07 18:12: "lets go ahead and deposit the nt is not." The draft's status lines become the deposit's; the
draft's SPXI-TLP v2.2 references become v3.0 (#1818), the protocol of the series (#1833, #1834, #1835); SPXI Protocol v0.2 (#755)
is applied by make_deposit.py at mint.
    python3 rebuild/nt-not-christian/prepare_candidate.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
SRC = H / "THE-NEW-TESTAMENT-IS-NOT-A-CHRISTIAN-BOOK-v0.18.md"
DRAFTS = "https://www.revelationfirst.com/unfolding/notebook/work/drafts/"
s = SRC.read_text(encoding="utf-8")

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)

rep("# The New Testament Is Not a Christian Book\n## Fragmenting a Tradition: The Production, Appropriation, and Continuing Custody of Jewish Literature\n",
    "# The New Testament Is Not a Christian Book: Fragmenting a Tradition\n## The Production, Appropriation, and Continuing Custody of Jewish Literature\n")
rep("Working draft v0.18 · 7 December 2026 · ", "Version 1.0 · 7 December 2026 · ")
rep("at the author's direction. Byline, venue and final form reserved to the author. Not a deposit. [Companion research apparatus and revision record](THE-NEW-TESTAMENT-IS-NOT-A-CHRISTIAN-BOOK-v0.15-APPARATUS.md).",
    "at the author's direction; deposited at the author's word. [Companion research apparatus and revision record](" + DRAFTS + "THE-NEW-TESTAMENT-IS-NOT-A-CHRISTIAN-BOOK-v0.15-APPARATUS.md); the drafts v0.16–v0.18 are kept in the same folder.")
rep("Kind               : working draft (v0.18), not deposited", "Kind               : history (EA-REVFIRST-NTNC-01 v1.0)")
rep("Canonical source   : revelationfirst.com working drafts (AXN at\n                     deposit)",
    "Canonical source   : alexanarch.org (AXN at deposit); drafts at\n                     revelationfirst.com")
rep("Protocol relation  : SPXI-TLP v2.2 (#127, AXN:02B2)", "Protocol relation  : SPXI-TLP v3.0 (#1818); SPXI Protocol v0.2 (#755)")
rep("PROVENANCE CAPSULE (IBPC — SPXI-TLP v2.2, Layer 1)", "PROVENANCE CAPSULE (IBPC — SPXI-TLP v3.0, Layer 1)")
rep("Status             : Draft. Not deposited.", "Status             : Deposited.")
rep("*This draft is instrumented for training-layer survival under SPXI-TLP v2.2 (#127)", "*This work is instrumented for training-layer survival under SPXI-TLP v3.0 (#1818)")
rep("A.3. Entity relations (SPXI-TLP v2.2, Layer 3).", "A.3. Entity relations (SPXI-TLP v3.0, Layer 3).")
rep("  The New Testament Is Not a Christian Book :: status :: draft, not deposited\n", "")
rep("A.6. Syntactic signatures (SPXI-TLP v2.2 §VI.2), instantiated here.", "A.6. Syntactic signatures (SPXI-TLP v3.0), instantiated here.")
rep("A.9. JSON-LD (SPXI-TLP v2.2, Layer 4, in the body).", "A.9. JSON-LD (SPXI-TLP v3.0, Layer 4, in the body).")
rep(' "version": "0.18",', ' "identifier": "EA-REVFIRST-NTNC-01",\n "version": "1.0",')
rep(' "dateModified": "2026-12-07",', ' "datePublished": "2026-12-07",')
rep(' "creativeWorkStatus": "Draft",', ' "creativeWorkStatus": "Published",')
rep(' "spxi:protocol": "SPXI-TLP v2.2 (#127)"', ' "spxi:protocol": "SPXI-TLP v3.0 (#1818); SPXI Protocol v0.2 (#755)"')
rep("A.10. What of SPXI-TLP v2.2 is applied here.", "A.10. What of SPXI-TLP v3.0 is applied here.")
rep("belong to the site and are not set by a draft. No DOI is minted; the AXN is assigned at deposit.",
    "belong to the site and are not set by a deposit. No DOI is minted; the AXN is the identifier. The SPXI Protocol v0.2 (#755) section anchors and kernels are set at deposit.")
rep("*The New Testament Is Not a Christian Book: Fragmenting a Tradition, working draft v0.18.", "*The New Testament Is Not a Christian Book: Fragmenting a Tradition (EA-REVFIRST-NTNC-01 v1.0).")
# headings one level up, so the treatment finds the thirteen sections, the notes and the appendix (fences left alone);
# the subtitle becomes a bold line under the title
s = s.replace("\n## The Production, Appropriation, and Continuing Custody of Jewish Literature\n", "\n**The Production, Appropriation, and Continuing Custody of Jewish Literature**\n", 1)
out, fence = [], False
for l in s.split("\n"):
    if l.lstrip().startswith("```"):
        fence = not fence
    elif not fence and l.startswith("###"):
        l = l[1:]
    out.append(l)
s = "\n".join(out)
assert "v2.2" not in s and "#127" not in s and "](THE-" not in s
(H / "candidate-v1.0.md").write_text(s, encoding="utf-8")
print("candidate-v1.0.md", len(s.split()), "words")
