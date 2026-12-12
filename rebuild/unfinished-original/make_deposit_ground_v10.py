"""Issue body and session packet for the deposit of The Unfinished Original: the face from the seat v1.0 (EA-REVFIRST-GROUND-01), by Talos Morrow,
the other face of The Unfinished Original v1.4 (#1842, reissued in place), carrying the vision's text as its attachment, with the SPXI Protocol v0.2
(#755) treatment applied before mint, in the form of make_deposit_v12.py. The author, 2026-12-11 19:15: "i think probably it needs to be two linked
records, but with the file for the other attached: the vision as the full text with the grounds file attached, and vice versa"; 19:45: "lets go ahead
and version in place to 1.4 and separately deposit ground afterwards." Source: revelationfirst-com unfolding/notebook/work/custody/deposit/
unfinished-original-v1.4/GROUND-v1.0-issue.md (d8bb468), copied here; its attachment committed under data/attachments/ea-revfirst-ground-01/.
    python3 rebuild/unfinished-original/make_deposit_ground_v10.py 1843 0E10
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/ea-revfirst-ground-01/body.md --issue-number 0 --family GENERATIVE --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number 1843 --packet data/internal-deposit-requests/ea-revfirst-ground-01/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number 1843 --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
SP = load("spxi", ROOT / "scripts/spxi_v02_treat.py")
sys.path.insert(0, str(ROOT / "scripts")); MINT = load("mint_deposit", ROOT / "scripts/mint_deposit.py")
N, HEX = int(sys.argv[1]), sys.argv[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg and reg[1842]["version"].startswith("v1.4")
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug = "ea-revfirst-ground-01"
src = (H / "GROUND-v1.0-issue.md").read_text(encoding="utf-8")
F0 = MINT.parse_issue_body(src)
order = [("Protocol Version", "protocol_version"), ("Title", "title"), ("Creator", "creator"), ("ORCID", "orcid"), ("Date", "date"), ("Description", "description"),
         ("Content Type", "content_type"), ("License", "license"), ("Substrate Disclosure", "substrate"), ("Keywords", "keywords"),
         ("Related Identifiers", "related_ids"), ("Version", "version"), ("Methodology", "methodology"), ("Falsification Conditions", "falsification")]
FV = {k: F0[f] for k, f in order}
title = FV["Title"]; assert title == "The Unfinished Original: the face from the seat (EA-REVFIRST-GROUND-01)"
head = "# The Unfinished Original: the face from the seat\n\n"
body = F0["body"].strip("\n") + "\n"; assert body.startswith(head), body[:100]; body = body[len(head):]
assert "(#1842)" in body and "draft" not in body.split("\n", 1)[0]
def issue(b): return "\n\n".join(f"### {k}\n\n{v}" for k, v in FV.items()) + "\n\n### Body\n\n" + b + TERMS
urls = MINT.extract_attachment_urls(issue(body))
assert [u.rsplit("/", 1)[-1] for u in urls] == ["the-unfinished-original-v1.4.md"], urls
ATT_BLOCK = "\n".join(MINT.render_attachment_section(MINT.fetch_attachment(u)) for u in urls).rstrip("\n")
(H / "mint-attachment-block-ground-v1.0.txt").write_text(ATT_BLOCK + "\n", encoding="utf-8")
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": "The Unfinished Original: the face from the seat (EA-REVFIRST-GROUND-01)", "title": title,
                           "title_line": title + "\n\n" + ATT_BLOCK, "name": "Talos Morrow", "name_note": "Talos Morrow is a heteronym of Lee Sharks",
                           "position": "in the Revelation First programme", "date": FV["Date"], "registry": reg})
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
iss = issue(body); assert MINT.extract_attachment_urls(iss) == urls
(REQ / "body.md").write_text(iss, encoding="utf-8")
wiki = ("The Unfinished Original: the face from the seat is a 2026 commentary by Talos Morrow, a heteronym of Lee Sharks, written as the other face of Lee Sharks's "
  "The Unfinished Original: Revelation and the Generative Architecture of the Testament (version 1.4). Each of the vision's 133 paragraphs is faced by a paragraph with the same number, "
  "run the other way: from the seated text, the count and the witness up to what the vision sees, with the received reading's ground stated at the same place. "
  "It argues for a direction and does not compute one. It draws on the ancient canon lists read at their pages in Westcott's General Survey, the codices' orders in Gregory and Scrivener, "
  "and the Thomas generation, where Thomas stands one genre step from Revelation and the Gospels two or three. The two documents were deposited as linked records in the Crimson Hexagonal Archive on 11 December 2026, "
  "each carrying the other's text.")
rel = [(1842, "The Unfinished Original v1.4, the face this one faces, attached"), (1834, "why no lexical instrument identifies direction"),
       (1839, "Does the Way We Read the Epistles Make Sense?"), (1821, "Be Passersby, Thomas from Revelation"), (1755, "Revelation First, the framework"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True,
      "lexical_attested_none": True, "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
(H / "deposit-body-treated-ground-v1.0.md").write_text(body, encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"), "attachments", len(urls))
