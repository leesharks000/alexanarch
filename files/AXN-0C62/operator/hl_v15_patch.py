#!/usr/bin/env python3
"""v1.5 of EA-HK-HISTLOGOS-01 (2026-12-19), applied to the deposited v1.4 kernel in place. At the author's word: 13:28 "lets revise both of those in place" (#1758
to v1.2, this hologram to v1.5), on his points of 13:01, 13:02 and 13:08 on the dependence of the Apocalypse on Philo.
  (A) #1758 re-bound to v1.2: its record node, and every one of its moves re-asserted verbatim at the new hash.
  (B) The dependence enters as a bridge. Through v1.4 the kernel carried no bridge from Philo to the Apocalypse: its Philo bridges ran from Sappho 31 (the mapping)
      and on to Peri Hypsous (the conduit), and #1758 sat in stratum S0 joined to no station. v1.5 adds bridge:midst, site:philo -> site:cosmic-christ, of a new kind,
      argued_dependence (the later text argued to depend on the earlier, without quotation, on specificity, clustering, transformation and order, its direction given
      by chronology), with five anchor claims quoted verbatim from #1758 v1.2 (16.7, 16.7a) and #1758 joined to the two stations it realizes.
  (C) Scope C's C2 ("the crossing stays conditional") is left as it stands: it concerns Sappho's material presence in Philo (#1486, the erasure row's third
      proposition), which #1758 does not touch. Recorded in fold_in_v15.
  (D) The argument moves of #1758's v1.1 and v1.2 additions (16.7, 16.7a) are owed: its 85 moves were read from v1.0.
Adapted from rebuild/hk-frameworks/hl_v14_patch.py.    python3 hl_v15_patch.py <alexanarch root> <kernel dir>"""
import json, sys, pathlib, re, hashlib, subprocess, yaml
ROOT, KD = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
REG = {r["deposit_number"]: r for r in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
norm = lambda s: re.sub(r"\s+", " ", s.replace("*", "").replace("’", "'").replace("‘", "'"))
BUILT = "2026-12-19"
dump_yaml = lambda p, o: (KD / p).write_text(yaml.safe_dump(o, allow_unicode=True, sort_keys=False, width=140), encoding="utf-8")
lines = lambda p: [json.loads(l) for l in (KD / p).read_text(encoding="utf-8").splitlines() if l.strip()]
write_lines = lambda p, rows: (KD / p).write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
K = yaml.safe_load((KD / "00-kernel.yaml").read_text(encoding="utf-8")); assert str(K["version"]) == "1.4", K["version"]
O = yaml.safe_load((KD / "01-ontology.yaml").read_text(encoding="utf-8"))
G = json.loads((KD / "02-graph.jsonld").read_text(encoding="utf-8")); C = lines("03-claims.jsonl"); E = lines("05-temporal.jsonl"); A = lines("04-arguments.jsonl")
nodes = {x["@id"]: x for x in G["@graph"]}; CL = {c["id"]: c for c in C}
text = lambda n: (ROOT / REG[n]["full_text_path"].lstrip("/")).read_text(encoding="utf-8")
git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout
assert REG[1758]["version"] == "v1.2", REG[1758]["version"]

# ---- (A) #1758 re-bound
x = nodes["rec:1758"]; r = REG[1758]
rebound = {"record": "rec:1758", "version_before": x["version"], "version": r["version"], "axn_before": x["axn"], "axn": r["axn"], "sha256_before": x["sha256"], "sha256": r["hash"]}
x.update({"axn": r["axn"], "sha256": r["hash"], "version": r["version"], "title": r["title"]})
T1758 = text(1758); moves = 0
for a in A:
    if a["record"] != "rec:1758": continue
    assert a["exact"] in T1758, ("move no longer verbatim", a["@id"]); a["axn"], a["record_sha256"] = r["axn"], r["hash"]; moves += 1
for c in C:
    if c["target"]["record"] == "rec:1758": c["target"]["axn"], c["target"]["record_sha256"] = r["axn"], r["hash"]
E.append({"timeline": "historical", "date": BUILT, "event": "reissued_in_place", "object": "rec:1758", "from": "v1.1", "to": "v1.2", "axn_before": rebound["axn_before"]})
E.append({"timeline": "historical", "date": BUILT, "event": "rebound", "object": "rec:1758", "axn_before": rebound["axn_before"], "axn": r["axn"],
          "note": f"v1.2 adds 16.7a (the direction given by every received chronology; the standard; what the refusal does); {moves} moves re-asserted verbatim"})

# ---- claims (as hl_v14_patch.py)
_FIRST = {}
def introduced(n, quote):
    rr = REG[n]; p = rr["full_text_path"].lstrip("/")
    if p not in _FIRST:
        log = git("log", "--diff-filter=A", "--format=%h %ad", "--date=short", "--", p).strip().splitlines()
        _FIRST[p] = (log[-1].split()[:2] + [git("show", f"{log[-1].split()[0]}:{p}")]) if log else None
    log = _FIRST[p]; base = {"record_date": rr["date"]}
    if log:
        h, d, first = log; base.update({"first_seating": d, "first_seating_commit": h})
        if norm(quote) in norm(first):
            return {"date": d, "basis": "present at the record's first seating in this repository", "first_text_sha256": hashlib.sha256(first.encode("utf-8")).hexdigest(), **base}
    hist = {h["to_version"]: h["date"] for h in rr.get("reissue_history") or []}
    return {"date": None, "basis": "present in the current version; introduction date unresolved", **base, "reissues": hist}
NEWC = []
def claim(cid, n, quote, kind, state, body, notes=None, bodies=None):
    assert cid not in CL, cid
    t = norm(text(n)); assert norm(quote) in t, ("quotation not in record", cid, quote[:70])
    c = {"id": cid, "claim_kind": kind, "role": "standing", "target": {"record": f"rec:{n}", "axn": REG[n]["axn"], "record_sha256": REG[n]["hash"], "exact": quote, "located_in": "text"},
         "state": state, "body": body, "introduced": introduced(n, quote), "bodies": bodies or {body: "principal"}}
    if notes: c["notes"] = notes
    C.append(c); CL[cid] = c; NEWC.append(cid)
    G["@graph"].append({"@id": f"claim:{cid}", "@type": "Claim", "target": f"rec:{n}", "bodies": c["bodies"]})
    E.append({"timeline": "epistemic", "date": c["introduced"]["date"], "event": "introduced", "object": f"claim:{cid}", "basis": c["introduced"]["basis"], "role": "standing"})
claim("hl-1758-dependence", 1758, "On these grounds the paper states the dependence: the opening vision of the Apocalypse and its seven letters are built on the Philonic construction of the lampstand, the high priest and the Logos.",
      "interpretation", {"assertion": "asserted", "station": "cosmic-christ"}, "T", bodies={"T": "principal", "P": "secondary"},
      notes="#1758 §16.7 (v1.1, 2026-11-11), on specificity, clustering, transformation and order, the alternatives (Wisdom 18:15–16, Isaiah 49:2, Judges 5:31) inside the test.")
claim("hl-1758-route", 1758, "What stays open is the route, Philo's text or a tradition that carried his reading.", "interpretation", {"assertion": "asserted", "station": "cosmic-christ"}, "T")
claim("hl-1758-arrow", 1758, "No received chronology puts the Apocalypse before them.", "observation", {"assertion": "asserted", "station": "cosmic-christ"}, "T",
      notes="#1758 §16.7a(b) (v1.2): Epiphanius's Claudian date (Pan. 51.12, 51.33) the earliest received; De confusione and Quis heres in the Allegorical Commentary, before the embassy (Legat. 1).")
claim("hl-1758-standard", 1758, "A standard that refuses this dependence refuses the field's conceptual dependences with it, Hebrews and 1 Corinthians among them.", "interpretation", {"assertion": "asserted"}, "R",
      bodies={"R": "principal", "T": "secondary"}, notes="#1758 §16.7a(c); the Synoptic dependences and direct quotation named as of another kind.")
claim("hl-1758-function", 1758, "Withholding the admission keeps that reception model in place.", "interpretation", {"assertion": "asserted", "erasure": "the_settlement_dated"}, "R",
      notes="#1758 §16.7a(d), read as function; 'the paper reads no motive (0.5)'.")

# ---- (B) the bridge
O["bridge_kinds"]["argued_dependence"] = ("the later text argued to depend on the earlier, without quotation, on specificity, clustering, transformation and order, "
                                          "its direction given by chronology; the route (the text itself or a tradition carrying it) may stay open")
O["relation_policy"]["argued_dependence"] = None
BR = {"@id": "bridge:midst", "@type": "Bridge", "from": "site:philo", "to": "site:cosmic-christ", "kind": "argued_dependence",
      "strength": "argued (#1758 §16.7); its direction given by every received chronology (§16.7a); the route open (§17.2)",
      "operation_at_from": ["arg:a1758-three-sevens", "arg:a1758-unsaid", "arg:a1758-minting", "arg:a1758-shared-verbs"],
      "operation_at_to": ["arg:a1758-midst", "arg:a1758-station", "arg:a1758-separate", "arg:a1758-counterparts"],
      "supporting": ["claim:hl-1758-dependence", "claim:hl-1758-arrow", "claim:hl-1758-standard", "claim:hl-1758-route"],
      "breaks_if": "#1758 §16.7's own test: the features shown to come from the common sources without Philo's readings of them. Wisdom 18:15–16, Isaiah 49:2 and Judges 5:31 explain the sword, the solar face and the cosmic robe; what survives them is the organization (the seven lamps as the planets with the sun in the middle and the dividing Logos as that middle; the Logos named ἀρχή and Ἀνατολή; the Logos-name from an oracle spoken to Ἰησοῦς the high priest)",
      "historical_sequence": "Philo's Allegorical Commentary (De confusione, Quis heres) before the embassy to Gaius (38–41 CE); the Apocalypse after it on every received date, the earliest Epiphanius's under Claudius (41–54)",
      "instruments": []}
for f in BR["operation_at_from"] + BR["operation_at_to"]: assert any(a["@id"] == f for a in A), f
K["bridges"].append(BR); G["@graph"].append({k: v for k, v in BR.items()})
MROW = {"bridge": "bridge:midst", "executed": "philology of the seated texts (Philo, Cohn–Wendland, #1505; the Septuagint, Swete, #1503; the New Testament, Nestle 1904, #1502), with the alternatives read inside the test (#1758 §16.7)",
        "result": "the features shared by Philo and the Apocalypse's opening scene and letters are Philo's readings of the common sources, clustered on one figure, transformed, and ordered; their direction given by every received chronology",
        "follows": "the Apocalypse's opening vision and seven letters are built on Philo's construction of the lampstand, the high priest and the Logos (#1758 §16.7)",
        "open": "the route, Philo's text or a tradition carrying it (§17.2); the constraint test of 11.5a, owed; the moves of 16.7 and 16.7a, owed",
        "moves": ["arg:a1758-argument", "arg:a1758-two-locks", "arg:a1758-constraint-test", "arg:a1758-undecided"]}
for mv in MROW["moves"]: assert any(a["@id"] == mv for a in A), mv
K["method"]["by_bridge"].append(MROW)
G["edges"].append({"source": "site:philo", "relation": "argued_dependence", "target": "site:cosmic-christ", "family": "conceptual", "licensed_dimension": None, "warrant": "bridge:midst", "provenance": "bridges, v1.5"})
for s in ("site:philo", "site:cosmic-christ"):
    G["edges"].append({"source": "rec:1758", "relation": "realizes", "target": s, "family": "structural", "licensed_dimension": None,
                       "warrant": "#1758 Parts I–II and §16.7; the author, 2026-12-19 13:01", "provenance": "fold-in v1.5"})
    nodes[s]["records"].append("rec:1758")

# ---- author statements, fold-in block
STMTS = [("2026-12-19T13:01-05:00", "i do explicitly argue dependence in the case of philo and revelation. that is direct and strong enough and gives direction, that if that doesnt count as dependence, nothing does"),
         ("2026-12-19T13:02-05:00", "there is a stronger case for dependence there with a chronological arrow granted by every received model than for almost any asserted dependence in the field. if that doesnt rise to the level of dependence then neither do almost any of their asserted dependencies."),
         ("2026-12-19T13:08-05:00", "the only reason that would not be admitted for dependence is that it would substantially alter the reception model of the entire nt and the figure of jesus.")]
for dt, tx in STMTS:
    K["author_statements"].append({"date": dt, "where": "in session, on a ChatGPT reading of The Future Reader that graded #1758's dependence as structural correspondence", "text": tx,
                                   "status": "the dependence of the Apocalypse on Philo: argued, its direction given; carried into #1758 v1.2 §16.7a and bridge:midst"})
K["version"] = "1.5"; K["built"] = BUILT; K["status"] = K["status"].rstrip() + "; v1.5 reissued in place the same day"
K["compression_survival_summary"] = K["compression_survival_summary"].rstrip() + (
    " The chain's crossing from Philo to the Apocalypse is an argued dependence (#1758, In the Midst of the Seven): the Apocalypse's opening vision and its seven letters are built on Philo's construction of the "
    "lampstand, the high priest and the Logos, on specificity, clustering, transformation and order, with its direction given by every received chronology; the route, Philo's text or a tradition carrying it, stays open.")
AL = K["argument_layer"]; AL["owed_v15"] = ("#1758's moves were read from v1.0 (85); the argument added at v1.1 (16.7, the dependence) and v1.2 (16.7a) has no moves yet and is carried by five anchor claims. "
                                             "Its moves are owed with those of the twelve records of v1.4.")
K["fold_in_v15"] = {"date": BUILT, "rulings": [{"at": dt[11:16], "text": tx} for dt, tx in STMTS] + [{"at": "13:28", "text": "lets revise both of those in place"}],
    "rebound": rebound, "moves_rebound": moves, "bridge": "bridge:midst", "bridge_kind_added": "argued_dependence", "claims_added": [f"claim:{c}" for c in NEWC],
    "stations_joined": {"rec:1758": ["site:philo", "site:cosmic-christ"]},
    "scope_c_c2": "left as it stands: C2 concerns Sappho's material presence in Philo (#1486; the erasure row's third proposition, 'modular'), which #1758 does not touch",
    "method": "applied to the deposited v1.4 kernel by operator/hl_v15_patch.py; the v1.3 builder was not re-run"}

# ---- write, integrity
dump_yaml("00-kernel.yaml", K); dump_yaml("01-ontology.yaml", O)
(KD / "02-graph.jsonld").write_text(json.dumps(G, ensure_ascii=False, indent=1), encoding="utf-8")
write_lines("03-claims.jsonl", C); write_lines("05-temporal.jsonl", E)
(KD / "04-arguments.jsonl").write_text("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in A), encoding="utf-8")
I = yaml.safe_load((KD / "11-integrity.yaml").read_text(encoding="utf-8"))
files = sorted(q.name for q in KD.iterdir() if q.is_file() and q.name not in ("11-integrity.yaml", "10-verification.json"))
I.update({"built": BUILT, "registry_sha256": hashlib.sha256((ROOT / "data/registry.json").read_bytes()).hexdigest(),
          "captures_sha256": hashlib.sha256((ROOT / "data/EA-WG-CAPTURES-01.json").read_bytes()).hexdigest(),
          "files": {f: hashlib.sha256((KD / f).read_bytes()).hexdigest() for f in files}})
dump_yaml("11-integrity.yaml", I)
print(f"v1.5: {len(C)} claims ({len(NEWC)} new), {len(G['edges'])} edges, {len(K['bridges'])} bridges; #1758 re-bound with {moves} moves")
