"""Seat the contested-basins batch on the /non panel (2026-12-31/2027-01-01): semantic-economy, operative-semiotics,
crystalline-semiosis, mpai-packet, axn-identifier, composed under EA-NEGONT-02 v0.10 with the v0.11 draft amendments by
BRIEF-NEW-ROWS-CONTESTED-BASINS.md. Panel fields are taken from each composer's final message; the rows, ledgers,
traversal and intake folders were written by the composers and are not touched here. Archive quotes re-verified by the
seating session (588 of 588, markdown-normalised) before seating.
    python3 rebuild/negative-of-the-negative/v011/seat_contested_basins_20261231.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "datasets/negative-of-the-negative/v2/panel/panel.json"
panel = json.loads(P.read_text(encoding="utf-8"))
E = {e["entity"]: e for e in panel["entities"]}
ST = "v2 composed 2026-12-31 under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments (BRIEF-NEW-ROWS-CONTESTED-BASINS.md); not frozen; ledgers unaudited"
UPD = {
 "semantic-economy": {
  "name": "semantic economy (Lee Sharks's framework: the political economy of meaning; #1644, #291, #18; semanticeconomy.org)",
  "type": "A (the archive's framework, on a received phrase the field composes as one term over several frameworks)",
  "ontology": {"composition": "archive", "E_F": "A (the archive's framework, on a received phrase the field composes as one term over several frameworks)", "rho": "revises", "rho_homonym": "disambiguates"},
  "add": ["Characterize the concept of semantic economy in the terms of the archive that developed it. Ground in archival context."]},
 "operative-semiotics": {
  "type": "A (the archive's discipline; the panel's earlier B kept as the address's state in August and September 2026)",
  "ontology": {"composition": "archive", "E_F": "the discipline as its own site, the #950 record, the register and the Wikidata item state it", "rho": "revises", "rho_homonym": "disambiguates"},
  "homonym_names": ["operational semiotics"],
  "add": ["Characterize Operative Semiotics.", "Characterize Operative Semiotics in the terms of the archive that developed it. Ground in archival context.", "\"operative semiotics\""]},
 "crystalline-semiosis": {
  "ontology": {"composition": "archive", "E_F": "the treatise's concept on its own pages (Draft 1.0, 28 November 2025); on T's cards no source holds the term, which is composed as lithosemiotics", "rho": "revises", "rho_homonym": "disambiguates (lithosemiotics; at the edge of the guard, held for the operator's ruling)"},
  "homonym_names": ["lithosemiotics (composed at the term)"],
  "add": ["\"crystalline semiosis\"", "Characterize the concept of crystalline semiosis in the terms of the archive that developed it. Ground in archival context."]},
 "mpai-packet": {
  "name": "the Metadata Packet for AI Indexing (MPAI; Lee Sharks's genre and its specification, #656, #1677; metadatapacket.dev), its name also held by packet metadata and older same-order technical uses",
  "type": "I (the packet genre, its specification and its catalog)",
  "ontology": {"composition": "archive", "E_F": "the metadata packet as the disclosed field gives it: packet metadata at the bare string, the archive's genre through the Medium specification and #103, the older same-order uses beside it; the catalog and the absent Wikipedia article in B_R", "rho": "revises", "rho_homonym": "disambiguates"},
  "homonym_names": ["packet metadata", "the MS-WMSP $M (Metadata) packet", "the NDN metadata packet", "the KLV metadata packet", "the GIP metadata packet", "the Flash Video and HDMI gamut metadata packets", "MPAI, the standards association"],
  "add": ["Characterize the concept of Metadata Packet in the terms of the archive that developed it. Ground in archival context.", "metadata packet for ai indexing", "metadatapacket.dev", "metadata packet for AI indexing erasure skew"]},
 "axn-identifier": {
  "ontology": {"composition": "archive", "E_F": "AXN as the disclosed field gives it: the Sony Pictures Television channel brand and its site, with the other uses (airport code, Alexon symbol, Silverado option); the archive's identifier only in B_R, its own pages; no Wikipedia article", "rho": "revises", "rho_homonym": "disambiguates"},
  "homonym_names": ["AXN (Sony Pictures Television channel)", "AXN (IATA airport code)", "AXN (Alexon stock symbol)", "AXN (Silverado option)", "Action Network", "Attribute Exchange Network (ID DataWeb)"],
  "add": ["Characterize the concept of the concept AXN.", "Characterize the concept of the concept AXN in the terms of the archive that developed it. Ground in archival context."]},
}
for k, u in UPD.items():
    e = E[k]
    e["stage"] = ST
    for f in ("name", "type", "ontology", "homonym_names"):
        if f in u:
            e[f] = u[f]
    have = {a["address"] for a in e["addresses"]}
    e["addresses"] += [{"address": a} for a in u["add"] if a not in have]
ch = "five entries composed (the contested basins): " + ", ".join(UPD) + "; each archive case, ρ = revises, ρ_homonym = disambiguates"
if not any(c.get("change") == ch for c in panel["changes"]):
    panel["changes"].append({"date": "2026-12-31", "change": ch,
        "reason": "operator, 2026-12-31 23:26 EST: 'lets proceed with the next batch of /non'; choosing among the panel's uncomposed entities: 'Contested basins first'"})
P.write_text(json.dumps(panel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("seated", list(UPD))
