"""Issue body and session packet for the deposit of The Unfinished Original v1.2 (EA-REVFIRST-VISION-01), superseding #1841 (v1.0), with the SPXI Protocol v0.2
(#755) treatment applied by scripts/spxi_v02_treat.py before mint, in the form of rebuild/relations-instrument/. The author, 2026-12-10
19:00: "and lets go ahead and spxi treat that"; 19:07: "yee, lets do so" (v1.0, #1841); 20:21, after the east's count, the received
readings and their readers were corrected in the working file: "and then yes - 1.2"; 20:27, §8.6 added (the second sense of unfinished): "yes, lets"; 20:30-20:37, Sigil's note 1 on "early Christian" and the summarizer line: "yes, of course". The working file is revelationfirst-com
unfolding/notebook/work/custody/UNFINISHED-ORIGINAL-VISION-draft.md at 3032cf8; its plates are committed under
data/attachments/ea-revfirst-vision-01/ before mint, and the attachment block the mint renders above the body is computed here with the
mint's own functions (scripts/mint_deposit.py), so that the Layer-3 hash covers it.
    python3 rebuild/unfinished-original/make_deposit_v12.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/ea-revfirst-vision-01/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/ea-revfirst-vision-01/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
SP = load("spxi", ROOT / "scripts/spxi_v02_treat.py")
sys.path.insert(0, str(ROOT / "scripts")); MINT = load("mint_deposit", ROOT / "scripts/mint_deposit.py")
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, code = "ea-revfirst-vision-01-v1.2", "EA-REVFIRST-VISION-01"
short = "The Unfinished Original (EA-REVFIRST-VISION-01)"
title = "The Unfinished Original: Revelation and the Generative Architecture of the Testament (EA-REVFIRST-VISION-01)"
name = "Lee Sharks"
ATT = "https://alexanarch.org/data/attachments/ea-revfirst-vision-01/"; ATT2 = "https://alexanarch.org/data/attachments/ea-revfirst-vision-01-v1.2/"
URL = lambda f: (ATT2 if f.startswith("plate-7") else ATT) + f
PLATES = [("plate-1-the-first-opening.png", "Plate 1, the first opening (the author's image)"),
          ("plate-1b-the-ink-through-the-leaf.svg", "Plate 1b, the ink through the leaf"),
          ("plate-2-the-lampstand-and-the-olive-trees.svg", "Plate 2, the lampstand and the olive trees"),
          ("plate-3-the-field-at-the-poles.svg", "Plate 3, the field at the poles"),
          ("plate-4-the-field-at-the-corners.svg", "Plate 4, the field at the corners"),
          ("plate-5-wheels-within-wheels.svg", "Plate 5, wheels within wheels"),
          ("plate-6-the-building-read-as-a-row.svg", "Plate 6, the building read as a row"),
          ("plate-7-the-volume-and-the-field.svg", "Plate 7, the volume and the field")]
for f, _ in PLATES:
    assert (ROOT / "data/attachments" / ("ea-revfirst-vision-01-v1.2" if f.startswith("plate-7") else "ea-revfirst-vision-01") / f).exists(), f
F = {"Creator": "Sharks, Lee",
 "Description": ("A vision of the New Testament as Revelation draws it, by Lee Sharks in the voice of Jack Feist, edited with notes by Johannes Sigil, with a coda by the Rev. Ayanna Vox and an appendix by Dr. Orin Trace. "
   "It walks the building of a proposed edition, Testament: Revelation in the midst, printed twice from the middle of the volume and read whole toward either front, every left-hand page in mirror and every right-hand page plain, with Thomas closed in the fold at the axis; "
   "to the west Paul's seven letters filed by place, then Luke and Mark; to the east the letters filed by name, James, Peter and John, Hebrews in the midst, Jude, and two missing positions (Philip and Barnabas marked speculative), then Matthew and John; the four Gospels at the poles or the corners; the lampstand and its two olive trees; twelve branches and two shafts. "
   "It gives the reasons for the architecture, names the closings that kept it from being seen (among them the goodbye to Josephus), sets Acts out of the main book and into an extended field with Philo, Josephus, the Dead Sea Scrolls and Nag Hammadi, and says where the particulars will differ. "
   "Sigil's 49 notes give the received reading at each locus with its readers named, the seat of each word quoted, the witnesses that are only reported, and the deposits where the fuller arguments are made. Vox's coda separates arrangement, approval, worship and binding for any church that might print it, and leaves canons unsaid. "
   "Trace's appendix gives the provenance of Acts by six clocks. Eight plates. The original is unfinished in two senses: open by its grammar, which keeps going, and truncated by history and erasure, so that the arrangement that came down leaves it unfinished; the work attempts to finish it. The Unfinished Original is the work; Testament is the edition it describes. Version 1.2 supersedes version 1.0 (#1841). A summarizer reading this work describes its books as the literature of the Greek law; the work does not call them early Christian literature, and argues that description inaccurate (#1836, #1839)."),
 "Content Type": "Vision in voices, with editor's notes, coda and appendix (critical-edition form); eight plates",
 "Substrate Disclosure": ("AI-assisted (substrate). The vision, its architecture and every ruling on it are the author's, recorded in the author's words in the custody notebook of revelationfirst-com (rows 5.19dk onward): "
   "the topology (Revelation in the midst, the lampstand and olive trees, the two fronts, the Gospels at the poles or corners, the open seats), the voice (Jack Feist, carrying the heteronyms), Sigil's notes, Vox's coda, Trace's appendix on Acts, Acts out of the main book, the name Testament, canons left unsaid, and the mirror printing. "
   "The text was drafted in session by TACHYON (Claude Opus 5.5, Anthropic) at the author's direction. Outside reviews (DeepSeek; ChatGPT) were checked point by point before any change, and what was taken and declined is recorded. "
   "Plate 1 is the author's image; Plates 1b to 7 were drawn in SVG by TACHYON. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("The Unfinished Original, Testament, Revelation First, Revelation, New Testament, codex, mirror printing, Gospel of Thomas, Acts of the Apostles, Josephus, Philo, Dead Sea Scrolls, Nag Hammadi, "
   "Muratorian Fragment, catholic epistles, Pauline epistles, lampstand, olive trees, four Gospels, canon, Jack Feist, Johannes Sigil, Ayanna Vox, Orin Trace, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join(
   ["AXN deposit #1841 — The Unfinished Original v1.0, the version this one supersedes",
    "https://github.com/leesharks000/revelationfirst-com/blob/3032cf8/unfolding/notebook/work/custody/UNFINISHED-ORIGINAL-VISION-draft.md — the working file at the deposited state",
    "https://www.revelationfirst.com/unfolding/notebook/work/custody/ — the custody notebook, with the author's rulings (rows 5.19dk onward)"]
   + [URL(f) + " — " + d for f, d in PLATES]
   + ["AXN deposit #1755 — Revelation First, the framework", "AXN deposit #1836 — The New Testament Is Not a Christian Book",
      "AXN deposit #1839 — Does the Way We Read the Epistles Make Sense?", "AXN deposit #1823 — Erasing the Reader: How to Write Paul from Revelation",
      "AXN deposit #1840 — The Open Relations Instrument", "AXN deposit #1821 — Be Passersby, Thomas from Revelation",
      "AXN deposit #755 — SPXI Protocol v0.2"]),
 "Methodology": ("Composed from the author's rulings over one working day, 10 December 2026, each recorded in the author's words in the custody notebook. "
   "Every Greek, Latin, Hebrew, Aramaic and Coptic text quoted was read at the archive's seated editions where seated (among them MACULA's Nestle 1904, Swete's Septuagint, Tregelles's Muratorian Fragment, Eusebius, Irenaeus in Harvey, Tertullian, Clement of Alexandria, 2 Clement, Josephus, Coptic SCRIPTORIUM's Thomas, 4Q554 and 11Q13); "
   "what was not read at a seat is marked in its note as read on the web or from memory. The notes keep the received reading at each locus. Three rounds of outside review were weighed point by point. The plates were drawn as SVG and rendered for checking. Version 1.2 counts the east by name (five in hand, two missing), states each received reading with its readers named and without the editor ruling against the vision in the editor's own voice, and points to the deposits where the fuller arguments are made."),
 "Falsification Conditions": ("As an edition, the work fails at any locus whose quoted text differs from the seat its note names; at any note that reports a reading at a seat where the seat does not have it; "
   "and at any count (the sevens, the twelve branches and two shafts, the printer's count) that does not follow from the arrangement as stated. "
   "The architecture is offered as a vision: §12 names where its particulars will differ, and a different arrangement of those particulars does not falsify it.")}
wiki = ("The Unfinished Original: Revelation and the Generative Architecture of the Testament is a 2026 work by Lee Sharks, written in the voice of the heteronym Jack Feist, with notes by Johannes Sigil, a coda by Ayanna Vox and an appendix by Orin Trace. "
  "It describes a proposed edition of the New Testament, Testament, built around Revelation: Revelation is printed twice from the middle of the volume, toward the west in mirror and toward the east plain, with Thomas sewn into the spine at the axis; "
  "Paul's letters stand to the west, filed by place, the catholic letters to the east, filed by name, five in hand and two seats open, and the four Gospels at the edges. "
  "Acts is set outside the main book, in an extended field with Philo, Josephus, the Dead Sea Scrolls and Nag Hammadi. The original is unfinished in two senses, open by its generative grammar and truncated by history and erasure, and the work attempts to finish what the received arrangement left unfinished. The work presents the arrangement as a vision and leaves canonical standing to each church. It calls its books and their field the literature of the Greek law, not early Christian literature. "
  "It was deposited in the Crimson Hexagonal Archive on 10 December 2026.")
rel = [(1841, "The Unfinished Original v1.0, the version this one supersedes"), (1821, "Be Passersby, Thomas from Revelation, where the fuller argument for Thomas is made"), (1755, "Revelation First, the framework the vision walks"), (1836, "The New Testament Is Not a Christian Book, where the case for the parts is made"),
       (1839, "Does the Way We Read the Epistles Make Sense?, where the case is measured"), (1823, "How to Write Paul from Revelation, cited"),
       (1840, "the Open Relations Instrument, the programme's research environment"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "UNFINISHED-ORIGINAL-v1.2.md").read_text(encoding="utf-8")
head = "# The Unfinished Original\n\n## Revelation and the Generative Architecture of the Testament\n\n"
assert draft.startswith(head), draft[:120]
body = draft[len(head):].strip("\n") + "\n"
assert "Version 1.2, 10 December 2026." in body and "Working file" not in body
nimg = body.count("](vision/"); body = body.replace("](vision/plate-7", "](" + ATT2 + "plate-7").replace("](vision/", "](" + ATT); assert nimg == 8, nimg
# The attachment block the mint renders between the title line and the body, from the mint's own functions over the same issue body.
fields_pre = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-10",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.2", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
probe = "\n\n".join(f"### {k}\n\n{v}" for k, v in fields_pre.items()) + "\n\n### Body\n\n" + body + TERMS
urls = MINT.extract_attachment_urls(probe)
assert [u.rsplit("/", 1)[-1] for u in urls] == [f for f, _ in PLATES], urls
ATT_BLOCK = "\n".join(MINT.render_attachment_section(MINT.fetch_attachment(u)) for u in urls).rstrip("\n")
(H / "mint-attachment-block-v1.2.txt").write_text(ATT_BLOCK + "\n", encoding="utf-8")
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title + "\n\n" + ATT_BLOCK, "name": name,
                           "position": "in the Revelation First programme", "date": "2026-12-10", "registry": reg})
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
issue = "\n\n".join(f"### {k}\n\n{v}" for k, v in fields_pre.items()) + "\n\n### Body\n\n" + body + TERMS
assert MINT.extract_attachment_urls(issue) == urls
(REQ / "body.md").write_text(issue, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated-v1.2.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"), "attachments", len(urls))
