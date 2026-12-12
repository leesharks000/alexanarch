#!/usr/bin/env python3
"""#1842 EA-REVFIRST-VISION-01 (The Unfinished Original) reissued in place v1.2 -> v1.4 (2026-12-11). Pattern of reissue-1836-v11,
with the attachment block the mint renders above the body (rebuild/unfinished-original/make_deposit_v12.py), so that the SPXI Layer-3
hash covers it. The canonical text is composed by the mint's own functions (scripts/mint_deposit.py): parse_issue_body,
fetch_all_attachments, build_canonical_text, and the same unwrap at the seam.
Source: revelationfirst-com unfolding/notebook/work/custody/deposit/unfinished-original-v1.4/VISION-v1.4-issue.md (d8bb468), copied here;
its new files copied to data/attachments/ea-revfirst-vision-01-v1.4/.
    python3 rebuild/reissue-1842-v14/reissue_1842_v14.py"""
import json, hashlib, pathlib, sys, importlib.util, re
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
SP = load("spxi", ROOT / "scripts/spxi_v02_treat.py"); MINT = load("mint_deposit", ROOT / "scripts/mint_deposit.py")
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
N = 1842; d = D[N]; assert d["version"] == "v1.2", d["version"]
TODAY = "2026-12-11"
V = "v1.4 (supersedes v1.2 in place, 2026-12-11)"
WORD = ('Lee Sharks, 2026-12-11: 18:42 "lets hold... i want to see the full morrow draft before versioning. im certain they will feed into each other"; '
        '19:15 "i think probably it needs to be two linked records, but with the file for the other attached: the vision as the full text with the grounds file attached, and vice versa"; '
        '19:45 "1.4 is ready. and yes lets incorporate and apply those changes. and lets go ahead and version in place to 1.4 and separately deposit ground afterwards."')
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
         "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
src = (HERE / "VISION-v1.4-issue.md").read_text(encoding="utf-8")
F0 = MINT.parse_issue_body(src)
head = "# The Unfinished Original\n\n## Revelation and the Generative Architecture of the Testament\n\n"
body = F0["body"].strip("\n") + "\n"; assert body.startswith(head), body[:120]; body = body[len(head):]
assert "Version 1.4, 11 December 2026." in body and "draft" not in body.split("\n", 3)[0] and "Working file" not in body
order = ["Protocol Version", "Title", "Creator", "ORCID", "Date", "Description", "Content Type", "License", "Substrate Disclosure", "Keywords",
         "Related Identifiers", "Version", "Methodology", "Falsification Conditions"]
key = {"Protocol Version": "protocol_version", "Title": "title", "Creator": "creator", "ORCID": "orcid", "Date": "date", "Description": "description",
       "Content Type": "content_type", "License": "license", "Substrate Disclosure": "substrate", "Keywords": "keywords", "Related Identifiers": "related_ids",
       "Version": "version", "Methodology": "methodology", "Falsification Conditions": "falsification"}
FV = {k: F0[key[k]] for k in order}
FV["Date"] = d["date"]; FV["Version"] = V          # the deposit's date is kept; the version line says what happened
assert FV["Title"] == d["title"]
def issue(b): return "\n\n".join(f"### {k}\n\n{v}" for k, v in FV.items()) + "\n\n### Body\n\n" + b + TERMS
urls = MINT.extract_attachment_urls(issue(body))
names = [u.rsplit("/", 1)[-1] for u in urls]
assert names == [  # first appearance: the Related Identifiers field names the new files before the body
   "the-face-from-the-seat-v1.0.md", "plate-0-testament-the-book-that-opens-in-the-middle.png", "VISUAL-SCHEMA-TESTAMENT-v0.1.md",
                 "plate-1b-the-ink-through-the-leaf-v1.4.svg", "plate-1-the-first-opening.png", "plate-2-the-lampstand-and-the-olive-trees.svg",
                 "plate-3-the-field-at-the-poles.svg", "plate-4-the-field-at-the-corners.svg", "plate-5-wheels-within-wheels.svg",
                 "plate-6-the-building-read-as-a-row.svg", "plate-7-the-volume-and-the-field.svg"], names
ATT_BLOCK = "\n".join(MINT.render_attachment_section(MINT.fetch_attachment(u)) for u in urls).rstrip("\n")
(HERE / "mint-attachment-block-v1.4.txt").write_text(ATT_BLOCK + "\n", encoding="utf-8")
short = "The Unfinished Original (EA-REVFIRST-VISION-01)"
treated, h3 = SP.treat(body, {"number": N, "hex": d["hex"], "short": short, "title": d["title"], "title_line": d["title"] + "\n\n" + ATT_BLOCK,
                              "name": "Lee Sharks", "position": "in the Revelation First programme", "date": d["date"], "registry": D})
iss = issue(treated); (HERE / "issue-body-treated-v1.4.md").write_text(iss, encoding="utf-8")
# the mint's own composition
f = MINT.parse_issue_body(iss)
for k in ["title", "creator", "orcid", "date", "description", "content_type", "license", "substrate", "version", "related_ids", "methodology", "falsification", "files", "protocol_version"]:
    lim = {"title": MINT.MAX_TITLE_CHARS, "creator": MINT.MAX_CREATOR_CHARS, "description": MINT.MAX_DESCRIPTION_CHARS}.get(k)
    f[k] = MINT.sanitize_field(f[k], lim, name=k) if lim else MINT.sanitize_field(f[k], name=k)
f["keywords_list"] = MINT.sanitize_keywords(f.get("keywords", ""))
atts = MINT.fetch_all_attachments(iss)
text = MINT.build_canonical_text(f, N, d["hex"], attachments=atts)
uw = load("_unwrap", ROOT / "scripts/unwrap_deposit.py"); flowed, joined = uw.unwrap(text)
W = lambda t: re.findall(r"[0-9A-Za-zÀ-ɏ']+", t)
if joined and W(flowed) == W(text): text = flowed
assert SP.layer3_hash(text) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(text.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
# attachments: carry the notes already written for the plates that stay; new ones described here
old = {a["filename"]: a for a in d["attachments"]}
NOTES = {"the-face-from-the-seat-v1.0.md": "PART OF THE WORK. Its other face: Talos Morrow's The Unfinished Original: the face from the seat v1.0, the same 133 paragraphs by the same numbers, from the seat up; deposited as its own record, which carries this text in turn.",
         "plate-0-testament-the-book-that-opens-in-the-middle.png": "PART OF THE WORK. Plate 0, Testament: the book that opens in the middle, the frontispiece, set after the vision's opening paragraph; rendered from the author's visual schema; its own Greek is flagged in its caption.",
         "VISUAL-SCHEMA-TESTAMENT-v0.1.md": "PART OF THE WORK. The author's visual schema for Plate 0, v0.1, verbatim.",
         "plate-1b-the-ink-through-the-leaf-v1.4.svg": "PART OF THE WORK. Plate 1b, The ink through the leaf, version 1.4, set in §0: the middle opening of Revelation with Thomas in the fold, with an inset showing Thomas opened (mirror left, plain right) and a section from the head (the smaller gathering on the one thread)."}
A = []
for a in atts:
    fn = a["filename"]; p = MINT.resolve_repo_attachment(a["url"]); assert p is not None, fn
    e = {"filename": fn, "url": a["url"], "size": a["size"], "ingested_inline": bool(a.get("is_text")), "ingestion_error": a.get("error"),
         "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "note": NOTES.get(fn) or old[fn]["note"]}
    if fn in old: assert old[fn]["sha256"] == e["sha256"], fn
    A.append(e)
CH = ("Version 1.4. A frontispiece, Plate 0, Testament: the book that opens in the middle, with the author's visual schema; Plate 1b redrawn with Thomas opened and sewn. "
      "Its other face, Talos Morrow's The Unfinished Original: the face from the seat, is attached and named after the byline; the two are one work in two documents. "
      "From a reader's report and two rounds of seat readings (revelationfirst-com custody/SEAT-READINGS-1211): 2.8 grounds Thomas's one genre step against the Gospels' two or three in the Thomas generation, "
      "predicted before it was counted; 5.9 makes its either/or explicit; A.7 and n. 49 stand on Augustine, Bellarmine, the 1758 Index, Calvin and Riedemann read at their seats; "
      "1.5 and 7.4 take the Cheltenham list (the old law's books counted by the twenty-four elders); 5.9 and 10.8 the Claromontanus list (a letter of Hebrews' length under Barnabas's name with the eastern letters; the same codex's text files Hebrews with Paul); "
      "10.9 Athanasius and Nicephorus; notes 17, 33, 35 and 40 now cite the seats where they cited memory or catalogues. "
      "13.5 rewritten: the better book, the middle at Rev 12:9 (verse 203 of 405), the brothers overcoming the accuser in heaven (12:11) and the war on the earth (12:17; 13:2, 7): "
      "the book did not overcome the dragon; the dragon overcame the book. The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.4 (the frontispiece; its other face attached; the seat readings; 13.5)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY,
          "description": f["description"], "content_type": f["content_type"], "substrate": f["substrate"], "keywords": f["keywords_list"],
          "related_identifiers_raw": f["related_ids"], "methodology": f["methodology"], "falsification_conditions": f["falsification"], "attachments": A})
if "full_text_chars" in d: d["full_text_chars"] = len(text)
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.4, reissued in place on 11 December 2026, adds a frontispiece, takes the ancient canon lists read at their pages into its argument, "
    "and is deposited with its other face, Talos Morrow's The Unfinished Original: the face from the seat, which runs the same paragraphs from the seated texts up; each record carries the other's text.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.4 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp = ROOT / d["full_text_path"].lstrip("/"); fp.write_text(text, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(text, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261211-1842-v14.json", "w"), ensure_ascii=False, indent=1)
print(N, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(text.split()), "words", len(A), "attachments")
