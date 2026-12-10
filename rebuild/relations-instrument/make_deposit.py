"""Issue body and session packet for the deposit of EA-MPAI-RELATIONS-01 v1.0, the inspection packet of the Open Relations Instrument
(revelationfirst.com/relations/), with the SPXI Protocol v0.2 (#755) treatment applied by scripts/spxi_v02_treat.py before mint, in the
form of rebuild/epistles/. The author, 2026-12-10 15:29: "lets make it an inspectable capability inventory after the fashion of the living
academy, datasets, or fleet deposits, and add to mantle bearing dataset on hf"; 17:08: "lets address and go ahead and deposit and add to
mantle-bearing". Attachments are committed under data/attachments/ea-mpai-relations-01/ before mint (make_sidecars.py).
    python3 rebuild/relations-instrument/make_deposit.py <number> <hex>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/ea-mpai-relations-01/body.md --issue-number 0 --family MPAI --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/ea-mpai-relations-01/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "ea-mpai-relations-01", "The Open Relations Instrument (EA-MPAI-RELATIONS-01)"
title = ("The Open Relations Instrument — Passages, Relations, Texts, Methods and Measurement: Method, Locations, Organization and Contents "
         "(EA-MPAI-RELATIONS-01 v1.0)")
name = "Lee Sharks"
ATT = "https://alexanarch.org/data/attachments/ea-mpai-relations-01/"
for f in ("EA-MPAI-RELATIONS-01-v1.0.jsonld", "ea-mpai-relations-01-receipts.zip"):
    assert (ROOT / "data/attachments/ea-mpai-relations-01" / f).exists(), f
F = {"Creator": "Sharks, Lee",
 "Description": ("The inspection packet of the Open Relations Instrument, the public research environment at revelationfirst.com/relations/ for reading the New Testament and its surrounding traditions "
   "(Revelation, the Septuagint, Philo, Josephus, the Dead Sea Scrolls, Thomas and further literature) through recorded relations, each record carrying its source and standing. "
   "In the form of the Living Academy (#1680), the datasets (#1701) and the fleet (#1702) packets: what the instrument is, where each function is served, how the packet was made, the routes as served with status, bytes and SHA-256, "
   "the populations kept apart with their reading rules (11,348 passage records across 198 works; 5,410 methods records in 70 projections; 517 scholarship entries; 1,176 work nodes; a measurement reader that replays LINKS v0.3.1 over 7,943 New Testament verses against all 405 of Revelation), "
   "the standing of records and of the graph (an explicit organizational hypothesis whose placements are not passage evidence), what inspection shows (publication checks performed at the v0.13.0 and v0.14.0 releases; failures kept; data retrievable over plain HTTP, interface and score decoding in JavaScript), "
   "its predecessors (#1813, #1832), and what remains. Two traversals of 2026-12-10; three discovery gaps found by the first were closed at revelationfirst-com 811115a before the second."),
 "Content Type": "Metadata packet; the inspection packet of the Open Relations Instrument, with its method, locations, organization and contents",
 "Substrate Disclosure": ("AI-assisted. The instrument was built in the revelationfirst-com repository by LABOR (ChatGPT, OpenAI) at the author's direction. The packet was drafted in session by TACHYON (Claude Opus 5.5, Anthropic) "
   "from two traversals of 2026-12-10 and the instrument's own files, on Lee Sharks's direction (R1, R3); reviewed by LABOR (ChatGPT), whose five corrections and confirmation of three discovery gaps were each checked before use (R2). "
   "The gaps were closed in the instrument's repository before the packet was frozen. SPXI Protocol v0.2 treatment (#755) applied at deposit."),
 "Keywords": ("Open Relations Instrument, Relations, Total Relations Inventory, revelationfirst.com, Revelation First, relations graph, passage evidence, standing, LINKS v0.3.1, measurement reader, "
   "Revelation, New Testament, Septuagint, Philo, Josephus, Dead Sea Scrolls, Thomas, UBS Parallel Passage Database, static API, catalog.json, inspection packet, Metadata Packet for AI Indexing, MPAI, "
   "capability inventory, LABOR, Lee Sharks, Crimson Hexagonal Archive, SPXI"),
 "Related Identifiers": "\n".join([
   "https://www.revelationfirst.com/relations/introduction/ — the instrument's entrance",
   "https://www.revelationfirst.com/relations/api/v1/catalog.json — the instrument's machine catalog",
   "https://github.com/leesharks000/revelationfirst-com/tree/811115a/relations — the source, at the state described",
   ATT + "EA-MPAI-RELATIONS-01-v1.0.jsonld — the packet's JSON-LD graph",
   ATT + "ea-mpai-relations-01-receipts.zip — the traversal receipts and the sidecar generator",
   "AXN deposit #1832 — The New Testament and Its Extended Literature: The Relations Hologram (v2.0), predecessor",
   "AXN deposit #1813 — Revelation to the New Testament: The Relations Hologram, predecessor",
   "AXN deposit #1755 — Revelation First, the framework", "AXN deposit #1839 — Does the Way We Read the Epistles Make Sense?",
   "AXN deposit #1677 — MPAI Formal Specification v2.0", "AXN deposit #1680 — the Living Academy, inspection packet",
   "AXN deposit #1701 — the leesharks datasets, inspection packet", "AXN deposit #1702 — the fleet, inspection packet",
   "AXN deposit #755 — SPXI Protocol v0.2"]),
 "Methodology": ("Two traversals of the instrument's public routes and machine files over HTTPS with no account (2026-12-10 20:39 UTC at revelationfirst-com 92a67d2; 22:12 UTC at 811115a), recording status, bytes, SHA-256 and title; "
   "the catalog, workplan, review, deployment-check and acceptance records read at the same commit; the counts taken from the catalog as served; the archive's registry and Capture Registry searched. "
   "The instrument's own acceptance checks are cited, not re-run. The packet's JSON-LD graph is generated from the receipts by make_sidecars.py."),
 "Falsification Conditions": ("The packet fails at any route whose served status, bytes or hash at 2026-12-10 22:12 UTC differ from its §4 table; at any population whose count or reading rule differs from the catalog at revelationfirst-com 811115a; "
   "if any record of the instrument requires an account to retrieve; if the publication-check records do not show the file counts given; or if a quoted reading rule is absent from the instrument's files at that commit.")}
wiki = ("The Open Relations Instrument is a public, static research environment at revelationfirst.com/relations/, built in the Revelation First programme of Lee Sharks, for reading the New Testament and its surrounding traditions through recorded relations. "
  "Each record carries its source and standing, and its populations (passage records, methods records, scholarship entries, work nodes and a measurement reader over the Greek New Testament against Revelation) are kept apart and are not counts of findings. "
  "Its graph is an explicit organizational hypothesis, the programme's thesis that Revelation is the organizing book, whose placements are not evidence; a relation in it does not establish direction. "
  "The inspection packet EA-MPAI-RELATIONS-01, deposited in the Crimson Hexagonal Archive on 10 December 2026, sets out where each of its functions is served and what each shows.")
rel = [(1832, "The Relations Hologram v2.0, predecessor; its title kept as the catalog subtitle"), (1813, "The Relations Hologram v1.1, predecessor"),
       (1755, "Revelation First, the framework the instrument serves"), (1839, "Does the Way We Read the Epistles Make Sense?, draws on it"),
       (1677, "MPAI v2.0, the governing specification"), (1753, "the framework holographic kernel"), (1680, "the Living Academy, companion packet"),
       (1701, "the leesharks datasets, companion packet"), (1702, "the fleet, companion packet"), (1419, "the fleet's binding doctrine"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
draft = (H / "EA-MPAI-RELATIONS-01-v1.0.md").read_text(encoding="utf-8")
assert draft.startswith("# " + title + "\n"), draft[:160]
body = draft.split("\n", 1)[1].strip("\n") + "\n"
# The mint renders the attachment sections between the title and the body, inside the hashed text (scripts/mint_deposit.py,
# render_attachment_section); the Layer-3 hash must cover them, so they ride with the title line. The block is the mint's own
# rendering of these two files, taken from the first mint of this deposit (redone before landing, as #1820 was).
ATT_BLOCK = (H / "mint-attachment-block.txt").read_text(encoding="utf-8").rstrip("\n")
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title + "\n\n" + ATT_BLOCK, "name": name,
                           "position": "in the Revelation First programme", "date": "2026-12-10", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-10",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"))
