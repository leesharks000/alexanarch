"""Seat wave 3 of the 2027-01-01 rows on the /non panel: the sixteen received works and loci, composed under EA-NEGONT-02
v0.10 (#1726) with the v0.11 draft amendments and the wiki layer (§4.14), by BRIEF-NEW-ROWS-20270101-WAVE3.md.
Operator, 2027-01-01: "work through the whole suggested batch through received works and loci"; 16:57 EST "lets proceed".
Fields read from each row as its composer wrote it, as in seat_wave1_20270101.py.
    python3 rebuild/negative-of-the-negative/v011/seat_wave3_20270101.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
V2 = ROOT / "datasets/negative-of-the-negative/v2"; P = V2 / "panel/panel.json"
panel = json.loads(P.read_text(encoding="utf-8"))
E = {e["entity"]: e for e in panel["entities"]}
_reg = json.loads((ROOT / "data/EA-WG-CAPTURES-01.json").read_text(encoding="utf-8"))
CAPS = {e["slug"]: e for e in _reg["entries"]} if isinstance(_reg["entries"], list) else dict(_reg["entries"])
ST = "v2 composed 2027-01-01 under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments (BRIEF-NEW-ROWS-20270101-WAVE{w}.md); not frozen; ledgers unaudited"
W3 = ["peircean-semiosis", "speech-act-theory", "compression", "knowledge-graph-as-substrate", "longinus-peri-hypsous-9-10",
      "genesis-fiat", "catullus-51", "philo-seal-cosmology", "revelation-white-stone", "socrates-inside-the-inquiry",
      "aristotle-theophrastus-seam", "plato-aristotle-authorship", "lhc-trigger-foreclosure", "anomaly-detection-asymmetry",
      "allen-ginsberg", "howl-and-other-poems"]
NAMES = {}
val = lambda v: v.get("value") if isinstance(v, dict) else v
seated = []
for w, keys in ((3, W3),):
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
ch = "sixteen entries composed 2027-01-01 (wave 3, the received works and loci, with the wiki layer): " + ", ".join(seated)
if not any(c.get("change") == ch for c in panel["changes"]):
    panel["changes"].append({"date": "2027-01-01", "change": ch,
        "reason": "operator, 2027-01-01: 'work through the whole suggested batch through received works and loci'; 16:57 EST: 'lets proceed'"})
P.write_text(json.dumps(panel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("seated", len(seated), "entities now", len(panel["entities"]))
