"""Seat the 2027-01-01 rows on the /non panel: the six of wave 1 (mantle-object-king-of-aeo, leesharks-tiger-leap-dataset,
negative-ontology-of-the-crimson-hexagon, tell-me-the-story-of-lee-sharks, operational-semiotics,
trust-cascade-through-provenance-erasure) and the seven of wave 2 composed so far (constitution-share, marx-labour-power,
disciplinary-model-collapse, omega-erratum-title, the-logos, computational-suppression-cost, heteronymy-dodecad), composed
under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments by BRIEF-NEW-ROWS-20270101-WAVE1.md and -WAVE2.md.
Operator, 2027-01-01: "yup, lets do six rows and work through the whole suggested batch through received works and loci";
16:57 EST: "lets proceed".
Panel fields are read from each row as its composer wrote it (type, case, E_F's type, ρ, ρ_homonym, homonyms); the addresses
added are the row's own T addresses (role T, T1, T2), in the registry's query string. Rows, ledgers, traversal and intake
folders are not touched. One new entity: trust-cascade-through-provenance-erasure (the Zhou et al. paper, EMNLP 2026).
    python3 rebuild/negative-of-the-negative/v011/seat_wave1_20270101.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
V2 = ROOT / "datasets/negative-of-the-negative/v2"; P = V2 / "panel/panel.json"
panel = json.loads(P.read_text(encoding="utf-8"))
E = {e["entity"]: e for e in panel["entities"]}
_reg = json.loads((ROOT / "data/EA-WG-CAPTURES-01.json").read_text(encoding="utf-8"))
CAPS = {e["slug"]: e for e in _reg["entries"]} if isinstance(_reg["entries"], list) else dict(_reg["entries"])
ST = "v2 composed 2027-01-01 under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments (BRIEF-NEW-ROWS-20270101-WAVE{w}.md); not frozen; ledgers unaudited"
W1 = ["mantle-object-king-of-aeo", "leesharks-tiger-leap-dataset", "negative-ontology-of-the-crimson-hexagon",
      "tell-me-the-story-of-lee-sharks", "operational-semiotics", "trust-cascade-through-provenance-erasure"]
W2 = ["constitution-share", "marx-labour-power", "disciplinary-model-collapse", "omega-erratum-title", "the-logos",
      "computational-suppression-cost", "heteronymy-dodecad"]
NAMES = {"trust-cascade-through-provenance-erasure": "Trust Cascade through Provenance Erasure (Zhou et al., EMNLP 2026; DOI 10.18653/2026.emnlp-main.1005)"}
val = lambda v: v.get("value") if isinstance(v, dict) else v
seated = []
for w, keys in ((1, W1), (2, W2)):
    for k in keys:
        r = json.loads((V2 / f"rows/{k}.json").read_text(encoding="utf-8")); o = r["ontology"]
        if k not in E:
            e = {"entity": k, "name": NAMES.get(k) or r.get("name") or k,
                 "type": None, "source": "added 2027-01-01 (wave 1 brief)", "addresses": []}
            panel["entities"].append(e); E[k] = e
        e = E[k]
        e["stage"] = ST.format(w=w)
        e["type"] = r["type"] if isinstance(r["type"], str) else val(r["type"])
        ef = o.get("E_F"); ef = ef.get("type") if isinstance(ef, dict) else ef
        e["ontology"] = {"composition": o.get("composition"), "E_F": ef, "rho": val(o.get("rho")), "rho_homonym": val(o.get("rho_homonym"))}
        hom = r.get("homonyms")
        if isinstance(hom, list) and hom:
            e["homonym_names"] = [h.get("name") if isinstance(h, dict) else h for h in hom]
        have = {a["address"] for a in e["addresses"]}
        for a in r.get("addresses", []):
            role = str(a.get("role", ""))
            if not isinstance(a, dict) or not (role.startswith("T") or role.startswith("the row's address")): continue
            q = CAPS.get(a.get("slug"), {}).get("q") or a["address"]
            if q not in have: e["addresses"].append({"address": q}); have.add(q)
        seated.append(k)
ch = "thirteen entries composed 2027-01-01 (wave 1: six; wave 2: seven of its concepts): " + ", ".join(seated) + "; one new entity, trust-cascade-through-provenance-erasure"
if not any(c.get("change") == ch for c in panel["changes"]):
    panel["changes"].append({"date": "2027-01-01", "change": ch,
        "reason": "operator, 2027-01-01: 'yup, lets do six rows and work through the whole suggested batch through received works and loci'; 16:57 EST: 'lets proceed'"})
P.write_text(json.dumps(panel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("seated", len(seated), "entities now", len(panel["entities"]))
