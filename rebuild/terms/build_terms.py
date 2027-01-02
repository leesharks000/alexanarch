#!/usr/bin/env python3
"""alexanarch.org/terms/ — the terms every contribution is received under, one page linked from every intake.
Operator, 2027-01-01 22:42 EST: "given the situation w enli i think wed best inspect the various intake and deposit pipelines for
liability. i dont want anyone to tell me what to do with my own publications in the future"; 23:00: "yes, lets address all eight".
The page restates, for a contributor, what the AXN Constitution §VI (Change Proposal 1, ratified 2026-12-23) already provides,
and states what no contribution reaches. The text is held in terms/contributors.txt, whose sha256 the intakes record with the
contributor's assent.  python3 rebuild/terms/build_terms.py"""
import hashlib, html, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT))
from scripts.render_navbar import render_navbar
VERSION = "T-1 (2027-01-01)"
SECTIONS = [
 ("1. Storage is publication",
  ["Anything contributed through any of the archive's intakes — the deposit form, the stamp's storage, the transcript inbox on /ask, the Mandala Oracle — is published. It is public, it may be copied by mirrors and crawlers, and it enters a public history that the archive does not rewrite except where the law requires."]),
 ("2. Licence",
  ["A deposit or a stored file carries an open licence chosen by the contributor: CC BY 4.0, CC BY-SA 4.0 or CC0 1.0. A transcript sent to the inbox is machine text the sender does not own; anything the sender adds to it (notes, a name or handle) is licensed CC BY 4.0. The Mandala Oracle's Book is published under CC BY-NC-SA 4.0, as its own terms say.",
   "A Creative Commons licence, once granted, cannot ordinarily be withdrawn from people who comply with it. Withdrawing a contribution from the archive's service (§4) does not revoke its licence."]),
 ("3. What the contributor declares",
  ["The contributor holds the rights necessary to publish the contribution and to grant its licence; third-party material in it is licensed, authorised, in the public domain or used under an applicable legal exception, and anything excluded from the licence is identified.",
   "Any claim in it of collaboration, formal participation or endorsement rests on an appropriate basis. Where such a claim depends on a person's authorisation, the contributor holds that authorisation (it need not be published)."]),
 ("4. Withdrawal",
  ["A contributor may ask for their contribution to be withdrawn. A withdrawal ends the archive's current serving of it. A tombstone keeps its identifiers, title, dates, lineage and hashes; the history is not rewritten (AXN Constitution §VI). A withdrawal applies to the contribution withdrawn and to nothing else."]),
 ("5. What no contribution governs",
  ["The archive's own works, and the works of others it publishes, are governed by their authors and their own licences, not by anyone they cite, quote, attribute, criticise or describe. Ordinary citation, acknowledgment, attribution, quotation within the law, criticism and accurate description of documented events need no one's consent, because they identify a person.",
   "Identifiers, deposit records, tombstones, version histories, and the Capture Registry's records of what machine systems compose are the archive's own records. A contribution gives its contributor no authority over them, and a withdrawal does not remove them.",
   "Attributing a work to its author is not a claim about that author's endorsement, and removing an attribution is not something a withdrawal requires."]),
 ("6. No individual agreements",
  ["The archive does not make individual consent, approval or review agreements governing its publications. Feedback on a draft is feedback: it creates no collaboration, no co-ownership and no right over the work. Correspondence with the archive or its authors is not a condition on anything the archive publishes. Where the archive has made an agreement about specific materials, it governs those materials and nothing else."]),
 ("7. The law",
  ["Rights the law gives — over personal data, or by a valid legal notice — are honoured as the law requires. An erasure is recorded without the erased data. Nothing here waives a right the law does not allow to be waived, and nothing here is legal advice."]),
]
def text():
    out = [f"Alexanarch — Terms for contributions, {VERSION}", "https://www.alexanarch.org/terms/", ""]
    for h, ps in SECTIONS: out += [h, ""] + [p + "\n" for p in ps]
    return "\n".join(out).rstrip() + "\n"
def main():
    t = text().encode("utf-8"); d = ROOT / "terms"; d.mkdir(exist_ok=True)
    (d / "contributors.txt").write_bytes(t); sha = hashlib.sha256(t).hexdigest()
    e = html.escape
    body = "".join(f'<h2>{e(h)}</h2>' + "".join(f"<p>{e(p)}</p>" for p in ps) for h, ps in SECTIONS)
    page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Terms for contributions — Alexanarch</title><link rel="canonical" href="https://www.alexanarch.org/terms/">
<meta name="description" content="The terms every contribution to the Crimson Hexagonal Archive is received under: storage is publication, an open licence, the contributor's declarations, withdrawal, and what no contribution governs.">
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');
:root{{--bg:#fafafa;--fg:#1a1a1a;--accent:#1a3a5c;--accent2:#c23b22;--dim:#777;--border:#e0e0e0;--mono:'IBM Plex Mono',monospace;--sans:'IBM Plex Sans',sans-serif}}
body{{font-family:var(--sans);background:var(--bg);color:var(--fg);line-height:1.65;font-size:15px;margin:0}}.wrap{{max-width:760px;margin:0 auto;padding:60px 24px}}
.nav{{display:flex;gap:20px;margin-bottom:30px;font-size:0.85em;overflow-x:auto;white-space:nowrap;padding-bottom:6px}}.nav a{{color:var(--dim);text-decoration:none;font-weight:500}}
a{{color:var(--accent)}}h1{{font-size:2em;font-weight:600;color:var(--accent);margin:0 0 4px}}h2{{font-size:1.05em;font-weight:600;color:var(--accent);margin:1.6em 0 .4em}}
.meta{{font-family:var(--mono);font-size:12px;color:var(--dim)}}.footer{{margin-top:60px;padding-top:20px;border-top:1px solid var(--border);font-size:0.78em;color:var(--dim)}}
</style></head><body><div class="wrap">
<h1>Terms for contributions</h1>
<!-- NAV-START -->
{render_navbar(active="/terms/")}
<!-- NAV-END -->
<p>Every way into the archive — <a href="/deposit/">the deposit form</a>, the stamp's storage (<a href="/mint/stamp/">here</a> and at <a href="https://www.axnidentifiers.org/stamp/">axnidentifiers.org</a>), the transcript inbox on <a href="/ask/">/ask</a>, and <a href="https://www.themandalaoracle.com/terms/">the Mandala Oracle</a> — receives contributions under these terms. They restate, for a contributor, what <a href="/axn/constitution/#vi">AXN Constitution §VI</a> (<a href="/axn/constitution/cp-1/">Change Proposal 1</a>, ratified 2026-12-23) provides, and say what no contribution reaches.</p>
{body}
<p class="meta">Version {e(VERSION)} · text <a href="/terms/contributors.txt">contributors.txt</a> · sha256 {sha}. An intake records this hash with the contributor's assent; a later version does not change the terms a contribution was received under.</p>
<div class="footer"><strong>Alexanarch</strong> · Self-governing static archive<div style="color:var(--accent)">∮ = 1</div></div>
</div></body></html>
'''
    (d / "index.html").write_text(page, encoding="utf-8"); print("terms", sha)
if __name__ == "__main__": main()
