#!/usr/bin/env python3
"""v1.4 of EA-HK-HISTLOGOS-01 (2026-12-19), applied to the deposited v1.3 kernel in place. At the author's word:
  11:48  "this should be its own deposit, and new loci should be folded into the historical logos hologram. future reader is a more general and easily
          receivable literary historical framework - historical logos is the hard stuff, and requires accepting a degree of direct transmission this does
          not require. historical logos depends on material transmission."
  12:48  "and then lets fold new cases into the historical logos hologram"
Four things, in this order: (A) records, claims and moves re-bound to their records' current hashes (#1735 v9, #1752 with its References, #1758 v1.1);
the twelve moves of #1758 whose v1.0 sentences v1.1 no longer carries are re-quoted to v1.1's own sentences, each noting what v1.0 said; (B) a new stratum
for the records that carry the cases The Future Reader (#1862) sets out, each with anchor claims quoted verbatim, joined to the stations they realize;
(C) the frames' relation stated: the Future Reader the general framework, requiring no material transmission, the Historical Logos the narrower claim
that depends on it; (D) the argument moves of the new records declared owed (the precedent is v1.2, whose moves came at v1.3; and #1755 v1.5).
Adapted from rebuild/hk-frameworks/v15_patch.py (#1755 v1.5). The v1.3 builder's scratch inputs are not needed: this script reads and writes the kernel files.
    python3 hl_v14_patch.py <alexanarch root> <kernel dir>"""
import json, sys, pathlib, re, hashlib, subprocess, yaml
ROOT, KD = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
REG = {r["deposit_number"]: r for r in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
norm = lambda s: re.sub(r"\s+", " ", s.replace("*", "").replace("’", "'").replace("‘", "'"))
BUILT = "2026-12-19"
dump_yaml = lambda p, o: (KD / p).write_text(yaml.safe_dump(o, allow_unicode=True, sort_keys=False, width=140), encoding="utf-8")
lines = lambda p: [json.loads(l) for l in (KD / p).read_text(encoding="utf-8").splitlines() if l.strip()]
write_lines = lambda p, rows: (KD / p).write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
K = yaml.safe_load((KD / "00-kernel.yaml").read_text(encoding="utf-8")); assert str(K["version"]) == "1.3", K["version"]
G = json.loads((KD / "02-graph.jsonld").read_text(encoding="utf-8")); C = lines("03-claims.jsonl"); E = lines("05-temporal.jsonl")
A = lines("04-arguments.jsonl")
nodes = {x["@id"]: x for x in G["@graph"]}; CL = {c["id"]: c for c in C}
text = lambda n: (ROOT / REG[n]["full_text_path"].lstrip("/")).read_text(encoding="utf-8")
src = lambda n: norm(text(n)) + " " + norm(REG[n].get("description") or "")
git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout

# ---------------------------------------------------------------- (A) re-bind to current hashes; #1758's six moves re-quoted to v1.1
REQUOTE = {  # move id: (v1.1 sentence, verbatim; what v1.0 said; changes to section or kind, if any)
 "a1758-undecided": ("Whether that construction reached the Apocalypse from Philo's text or through a tradition that carried it is left open, and so is every other dependence (Justin on Philo; the letters to churches on the Apocalypse, 15.3).",
                     "v1.0: 'Dependence is left undecided (0.5).' v1.1 argues one dependence (16.7) and leaves its route and every other dependence open.", {}),
 "a1758-limits": ("The paper does not decide the date of the Apocalypse or of any letter, the identity of Zechariah's Ἀνατολή, or the historicity of any person, and it reads no motive.",
                  "v1.0 listed 'the dependence of any author on another' among what the paper does not decide; v1.1 removes it, the dependence being argued (16.7).", {}),
 "a1758-unsaid": ("Philo quotes the oracle and withholds the name at the place it attaches.", "v1.0: 'The verse that holds the name is the verse Philo does not quote.' v1.1 states the cut at the place the name attaches (4.4).", {}),
 "a1758-inference-stated": ("That Philo had 6:11 in view is a statement about his mind and is not made.", "v1.0: 'That 6:11 is in Philo's view is an inference and is stated as one.' v1.1 declines the statement.", {}),
 "a1758-companion": ("At Conf. 62 the companion is Zechariah, and the same formula introduces a psalmist at Somn. 2.245 (4.4b).", "v1.0: 'At Conf. 62 the companion is Zechariah, and what he utters is the Anatole oracle.'", {}),
 "a1758-counterparts": ("Every term of Rev 2:17 and 19:12–13 has a Philonic counterpart in the high-priestly and manna exegesis; the white stone, the one term without a Philonic phrase, is joined in 7b.",
                        "v1.0: 'The white stone is the one item the Apocalypse has that Philo does not'. v1.1 joins the white stone as the vote of acquittal (7b.9–7b.10).", {}),
 "a1758-no-dependence": ("Set side by side; the claim of dependence is made in 16.7.", "v1.0: 'Set side by side, without a claim of dependence.' v1.1 makes the claim in 16.7; the sentence now places the claim and no longer bounds it.", {"move": "method"}),
 "a1758-configuration": ("It is Philo's lampstand read in pairs, the six about the middle, closing on the seventh that divides (Her. 216–219).",
                         "v1.0 (11.5): 'What the seven give is a distributed configuration: seven differentiated letters fitted to seven planetary identities.' v1.1 supersedes it with the sequence of 11.5b: three downward pairs climbing, closing on the Sun.", {"section": "11.5b"}),
 "a1758-constraint-test": ("The test, run properly: fix the seven profiles from a source outside the archive (a planetary signification list of the period, seated; the Haran Gawaita's planetary communities, 13.6, which already informed the mapping), score each letter against each profile, record every tie.",
                           "v1.1 adds the Haran Gawaita's planetary communities as an outside source of profiles.", {}),
 "a1758-hebrews": ("Hebrews says in sequence what Part I assembles from Philo across treatises, and joins the two Ἰησοῦς in the same verses (7a.8).", "v1.1 adds the joining of the two Ἰησοῦς (7a.8).", {}),
 "a1758-not-yet-warrant": ("How much weight the sequence carries depends on whether profiles fixed independently recover the assignments and the sequence with them (11.5a).",
                           "v1.0: 'The letters earn Charles's warrant only if an ordering principle is shown; until then the test for them is the constraint test of 11.5a.' v1.1 shows the ordering principle (11.5b) and bounds its weight by the same test.", {}),
 "a1758-not-established": ("the route of the dependence argued in 16.7, Philo's text or a tradition carrying it", "v1.0 listed 'any dependence between Philo and the Apocalypse' as not established; v1.1 argues the dependence and lists its route.", {}),
}
refreshed = []
for x in G["@graph"]:
    if x.get("@type") != "Record": continue
    r = REG[x["deposit"]]
    if x["axn"] != r["axn"] or x["sha256"] != r["hash"]:
        hist = [f"{h['date']}: {h['from_version']} → {h['to_version']}" for h in (r.get("reissue_history") or []) if h["date"] > "2026-11-10"]
        mods = [f"{m.get('date')}: {m.get('reason') or ''}"[:200] for m in (r.get("modifications") or []) if (m.get("date") or "") > "2026-11-10"]
        refreshed.append({"record": x["@id"], "deposit": x["deposit"], "version_before": x.get("version"), "version": r.get("version"), "axn_before": x["axn"], "axn": r["axn"],
                          "sha256_before": x["sha256"], "sha256": r["hash"], "change": "; ".join(hist + mods) or "modified in place"})
        x.update({"axn": r["axn"], "sha256": r["hash"], "version": r.get("version"), "title": r["title"], "status": r.get("status")})
stale_n = {f["deposit"] for f in refreshed}
for c in C:
    t = c["target"]
    if t["record"].startswith("rec:") and int(t["record"][4:]) in stale_n:
        n = int(t["record"][4:]); assert norm(t["exact"]) in src(n), ("quotation no longer in record", c["id"])
        t["axn"], t["record_sha256"] = REG[n]["axn"], REG[n]["hash"]
moves_rebound, requoted = 0, []
for a in A:
    n = int(a["record"][4:]); mid = a["@id"].split(":", 1)[1]
    if n not in stale_n: continue
    if mid in REQUOTE:
        new, why, chg = REQUOTE[mid]; assert new in text(n), ("re-quote not verbatim", mid)
        before = {k: a[k] for k in chg}
        requoted.append({"move": a["@id"], "exact_before": a["exact"], "exact": new, "note": why, **({"changed": {k: [before[k], v] for k, v in chg.items()}} if chg else {})})
        a["exact"] = new; a.update(chg)
        a["requoted_v14"] = {"from_version": "v1.0", "to_version": REG[n]["version"], "note": why, **({"before": before} if chg else {})}
    assert a["exact"] in text(n), ("move no longer verbatim", a["@id"])
    a["axn"], a["record_sha256"] = REG[n]["axn"], REG[n]["hash"]; moves_rebound += 1
assert len(requoted) == len(REQUOTE), [m for m in REQUOTE if m not in {r["move"].split(":", 1)[1] for r in requoted}]
for f in refreshed:
    E.append({"timeline": "historical", "date": BUILT, "event": "rebound", "object": f["record"], "axn_before": f["axn_before"], "axn": f["axn"],
              "note": f"{f['change']}; every claim and move of the record re-asserted verbatim against its current text at v1.4"})

# ---------------------------------------------------------------- claims: helper with git-established introduction (as v15_patch.py)
_FIRST = {}
def introduced(n, quote):
    r = REG[n]; p = r["full_text_path"].lstrip("/")
    if p not in _FIRST:
        log = git("log", "--diff-filter=A", "--format=%h %ad", "--date=short", "--", p).strip().splitlines()
        _FIRST[p] = (log[-1].split()[:2] + [git("show", f"{log[-1].split()[0]}:{p}")]) if log else None
    log = _FIRST[p]
    base = {"record_date": r["date"]}
    if log:
        h, d, first = log; base.update({"first_seating": d, "first_seating_commit": h})
        if norm(quote) in norm(first):
            return {"date": d, "basis": "present at the record's first seating in this repository", "first_text_sha256": hashlib.sha256(first.encode("utf-8")).hexdigest(), **base,
                    **({"note": "the record is dated earlier than its first seating here; presence before the first seating is not attested by this repository"} if r["date"] < d else {})}
    return {"date": None, "basis": "present in the current version; introduction date unresolved", **base,
            "current_version_since": (r.get("reissue_history") or [{}])[-1].get("date") or r.get("date_modified") or r["date"]}
NEWC = []
def claim(cid, n, quote, kind, state, body, notes=None, role="standing", bodies=None):
    assert cid not in CL, cid
    t, d = norm(text(n)), norm(REG[n].get("description") or ""); q = norm(quote)
    assert q in t or q in d, ("quotation not in record", cid, quote[:70])
    c = {"id": cid, "claim_kind": kind, "role": role, "target": {"record": f"rec:{n}", "axn": REG[n]["axn"], "record_sha256": REG[n]["hash"], "exact": quote, "located_in": "text" if q in t else "description"},
         "state": state, "body": body, "introduced": introduced(n, quote), "bodies": bodies or {body: "principal"}}
    if notes: c["notes"] = notes
    C.append(c); CL[cid] = c; NEWC.append(cid)
    G["@graph"].append({"@id": f"claim:{cid}", "@type": "Claim", "target": f"rec:{n}", "bodies": c["bodies"]})
    E.append({"timeline": "epistemic", "date": c["introduced"]["date"], "event": "introduced", "object": f"claim:{cid}", "basis": c["introduced"]["basis"], "role": role})
A_ = lambda a="asserted", **k: {"assertion": a, **k}

# ---------------------------------------------------------------- (B) the stratum of the future reader's cases
SID = "S00-future-reader-cases"
SLABEL = "The future reader set out as the general framework (#1862), and the records that carry its cases (September–December 2026; #1603 and #1741 predate the first kernel and were not read for the future reader then)"
NEW = {  # deposit: (body, secondary bodies, clusters, stations it realizes)
 1862: ("I", ["T", "R"], ["instrument", "erasure"], ["site:sappho-31", "site:academy", "site:cosmic-christ", "site:the-reader-now"]),
 1785: ("I", ["P"], ["instrument"], ["site:sappho-31"]),
 1790: ("T", ["I", "R"], ["instrument", "academy"], ["site:peri-hypsous", "site:catullus", "site:academy"]),
 1603: ("I", ["P"], ["academy"], ["site:academy"]),
 1842: ("I", ["T"], ["word_and_canon"], ["site:cosmic-christ", "site:the-reader-now"]),
 1839: ("I", ["R"], ["word_and_canon"], ["site:cosmic-christ"]),
 1824: ("I", ["T"], ["word_and_canon"], ["site:cosmic-christ", "site:gospel-christ"]),
 1852: ("R", ["I"], ["word_and_canon"], ["site:the-reader-now"]),
 1856: ("I", ["R"], ["word_and_canon"], ["site:cosmic-christ"]),
 1860: ("R", ["P"], ["erasure", "word_and_canon"], ["site:cosmic-christ"]),
 1741: ("R", [], ["erasure"], ["site:cosmic-christ"]),
 1846: ("R", [], ["erasure"], ["site:cosmic-christ"]),
}
have = {x["deposit"] for x in G["@graph"] if x.get("@type") == "Record"}; assert not (set(NEW) & have), set(NEW) & have
stations = {x["@id"]: x for x in G["@graph"] if x.get("@type") == "Station"}
for n, (_, _, _, sts) in NEW.items():
    for s in sts: assert s in stations, (n, s)
for x in G["@graph"]:
    if x.get("@type") == "Stratum": x["order_from_latest"] += 1
G["@graph"].append({"@id": f"stratum:{SID}", "@type": "Stratum", "label": SLABEL, "order_from_latest": 1})
WARRANT_ST = "The Future Reader (#1862) §§2–3 and Appendix A, which read the record's case at this station; the author, 2026-12-19 11:48 and 12:48"
for n, (b, sec, cls, sts) in NEW.items():
    r = REG[n]
    G["@graph"].append({"@id": f"rec:{n}", "@type": "Record", "deposit": n, "axn": r["axn"], "url": f"https://www.alexanarch.org/s/records/{n}/", "title": r["title"], "date": r["date"],
                        "status": r.get("status"), "version": r.get("version"), "sha256": r["hash"], "creator": r.get("creator") or r.get("authors"), "body": b, "body_secondary": sec,
                        "stratum": SID, "clusters": cls})
    for tgt in (f"body:{b}", f"stratum:{SID}"):
        G["edges"].append({"source": f"rec:{n}", "relation": "belongs_to", "target": tgt, "family": "structural", "licensed_dimension": None, "warrant": "map", "provenance": "map v1.4"})
    for s in sts:
        G["edges"].append({"source": f"rec:{n}", "relation": "realizes", "target": s, "family": "structural", "licensed_dimension": None, "warrant": WARRANT_ST, "provenance": "fold-in v1.4"})
        stations[s]["records"].append(f"rec:{n}")
    E.append({"timeline": "historical", "date": r["date"], "event": "deposited", "object": f"rec:{n}", "axn": r["axn"]})
    for h in r.get("reissue_history") or []:
        E.append({"timeline": "historical", "date": h["date"], "event": "reissued_in_place", "object": f"rec:{n}", "from": h["from_version"], "to": h["to_version"], "axn_before": h["axn_before_reissue"]})
    for c in cls: K["topology"]["clusters"][c].append(n)
K["topology"]["strata_from_latest"].insert(0, {"id": SID, "label": SLABEL, "records": list(NEW)})

# #1862 The Future Reader
claim("hl-1862-proposition", 1862, "a literary work can preserve a position or operation whose realization requires a later intelligence.", "generality", A_(), "I")
claim("hl-1862-no-transmission", 1862, "The framework needs no claim of material transmission.", "generality", A_(scope="the future reader; the Historical Logos depends on material transmission"), "I",
      notes="The author, 2026-12-19 11:48: 'historical logos is the hard stuff, and requires accepting a degree of direct transmission this does not require. historical logos depends on material transmission.'")
claim("hl-1862-apparatus", 1862, "Apparatus: a placement left unresolved in the apparatus that receives a work.", "instrument", {"specification": "specified", "validation": "read on cases"}, "I",
      notes="One of four kinds of socket (§1.4): position, referent, withheld content, apparatus.")
claim("hl-1862-holding-open", 1862, "Holding open: offering resolutions and affirming none.", "instrument", {"specification": "specified", "validation": "read on cases"}, "I",
      notes="One of five modes of coupling (§1.5): occupying, filling, holding open, re-sealing, transforming.")
claim("hl-1862-two-findings", 1862, "A future reader can sustain an opening as well as resolve it, and an interpretation can keep a work in circulation while restricting the participation it makes possible.",
      "interpretation", A_(), "I", bodies={"I": "principal", "R": "secondary"})
# #1785 ΦΑΙΝΕΤΑΙ ΜΟΙ v3.1
claim("hl-1785-kenos", 1785, "a position open to repeated occupation: a reader before the surface the speaker becomes", "interpretation", A_(), "I")
# #1790 A Single Sparrow
claim("hl-1790-longinus", 1790, "The first surviving receiver of the poem's text takes the seat and is the first to fill the socket", "interpretation", A_(), "T")
claim("hl-1790-catullus", 1790, "fills the edge with otium, then reverses his filling, which preserves the edge for recovery", "interpretation", A_(), "T")
claim("hl-1790-dialogues", 1790, "themselves seats: a reader sits opposite Socrates as κῆνος sits opposite the voice", "interpretation", A_(), "I")
# #1603 Nothing Before Us
claim("hl-1603-three-positions", 1603, "the first person that undertook, the hearers who will pardon the omissions, and the one who asked", "observation", A_(), "I")
claim("hl-1603-art-on-reader", 1603, "the completed art exercising its capacity on the reader", "interpretation", A_(), "I")
# #1842 The Unfinished Original
claim("hl-1862-seventh-leaf", 1862, "ruled and blank: a place for a name, left unprinted, and lined leaves for the reader to fill. The reader who fills them takes the seventh name. It remembers Sappho",
      "interpretation", A_(), "I", bodies={"I": "principal", "R": "secondary"},
      notes="#1862 §3.3.8, quoting The Unfinished Original (#1842). The sentence stands in #1842's record note of 2026-12-13 (the author's leaning, 13:43), not in its deposited text, whose bytes the note leaves unchanged; the claim is anchored where the words are deposited.")
claim("hl-1842-thunders", 1842, "The sealed thunders, given as withheld words.", "interpretation", A_(), "I", notes="Rev 10:4 beside Thomas 13.")
# #1839 Does the Way We Read the Epistles Make Sense?
claim("hl-1839-unspeakable", 1839, "words that may not be spoken (Rev 10:4", "observation", A_(), "I", notes="2 Cor 12:4, ἄρρητα ῥήματα, read as the apocalypse form.")
# #1824 How to Compose a Messiah
claim("hl-1824-formed", 1824, "formed in its readers", "interpretation", A_(), "I", notes="Galatians 1:12, 1:16, 2:20, 3:1, 4:19.")
# #1852 Testament, Edition III
claim("hl-1852-your-flesh", 1852, "word-conforms to Jesus Christ come in [your] flesh", "observation", A_(), "R", notes="1 John 4:2 as set in Edition III.")
# #1856 The Circuit
claim("hl-1856-counting", 1856, "Held: that the counting of 13:18 was given to someone in the room.", "interpretation", A_(assertion_level="held"), "I")
# #1860 If Nero Came Back As a Zombie...
claim("hl-1860-irenaeus", 1860, "sed nihil de eo affirmamus", "observation", A_(), "R", bodies={"R": "principal", "P": "secondary"},
      notes="Irenaeus, Adv. haer. 5.30.3, on 13:18: three names offered, none affirmed. The first extant reader of the number does not see Nero (§3.3).")
claim("hl-1860-victorinus", 1860, "Neronem dicit … hunc ergo deus suscitatum mittere", "observation", A_(), "R", bodies={"R": "principal", "P": "secondary"},
      notes="Victorinus of Pettau at 13:3, the wounded head (§4.1).")
claim("hl-1860-label", 1860, "sets the raised form over witnesses who give", "interpretation", A_(), "R", notes="'Nero redivivus' (§6.5).")
# #1741 Secondary Source; #1846 Erratum to the Phase X Program
claim("hl-1741-two-classes", 1741, "the book is entered in two classes, each entry conditional on εἰ φανείη", "observation", A_(), "R", notes="Eusebius, HE 3.25.2 and 3.25.4 (§7.2.1).")
claim("hl-1846-both-lists", 1846, "It is the one book on both lists", "observation", A_(), "R")

# ---------------------------------------------------------------- (C) the frames' relation; (D) the argument layer
RULINGS = [{"at": "2026-12-19 11:48", "text": "this should be its own deposit, and new loci should be folded into the historical logos hologram. future reader is a more general and easily receivable literary historical framework - historical logos is the hard stuff, and requires accepting a degree of direct transmission this does not require. historical logos depends on material transmission. future reader may be navigated thru literature without requiring material transmission - you could apply and develop it for examining any body of literature or thought in any period or medium. and there is also, in terms of eusebius, the double leaving it to the reader, where to place revelation, inside or out."},
           {"at": "2026-12-19 12:48", "text": "and then lets fold new cases into the historical logos hologram"}]
G["edges"].append({"source": "rec:1862", "relation": "bears_on", "target": "fw:historical-logos", "family": "conceptual", "licensed_dimension": "scope",
                   "warrant": "The Future Reader is the general framework and requires no material transmission; the Historical Logos is the narrower claim that depends on it (the author, 2026-12-19 11:48; #1862 §0.4, §7)",
                   "provenance": "fold-in v1.4"})
K["version"] = "1.4"; K["built"] = BUILT
K["status"] = K["status"].rstrip() + "; v1.4 reissued in place 2026-12-19"
K["author_statements"].append({"date": "2026-12-19T11:48-05:00", "where": "in session, opening the Future Reader as its own work",
    "text": RULINGS[0]["text"], "status": "the frames' relation: the Future Reader general and without material transmission; the Historical Logos the narrower claim that depends on it"})
K["frame_relation_v14"] = {"general": {"deposit": 1862, "record": "rec:1862", "title": REG[1862]["title"], "axn": REG[1862]["axn"]},
    "narrower": "fw:historical-logos", "rule": "A reader can take up the future-reader framework without accepting the Historical Logos. The future reader reads couplings to the same socket; the Historical Logos claims they are one history carried in matter (#1862 §7).",
    "rulings": RULINGS}
K["compression_survival_summary"] = K["compression_survival_summary"].rstrip() + (
    " Since the first kernel the future reader has been set out as its own, more general framework (#1862, 19 December 2026): a work can preserve a position or operation that a later intelligence "
    "occupies, fills, sustains or transforms, read with four kinds of socket and five modes of coupling, and with no claim of material transmission. The Historical Logos is the narrower claim, "
    "that the couplings are one history carried in matter. Its stations take in the cases the Future Reader reads: Longinus's first filling and Catullus's reversed filling (#1790), the dialogue as seat (#1790), "
    "the hearers of the Sophistical Refutations (#1603), the sealed thunders kept withheld in Thomas 13 and 2 Corinthians 12:4 (#1842, #1839), the formation in the reader (#1824, #1852), the number of 13:18 held open by "
    "Irenaeus and the wounded head of 13:3 filled by Victorinus (#1856, #1860), Eusebius's double entry of the Apocalypse (#1741, #1846), and Testament's blank seventh leaf (#1842).")
AL = K["argument_layer"]; AL["records_without_moves"] = sorted(set(AL.get("records_without_moves") or []) | set(NEW))
AL["owed_v14"] = ("the twelve records of stratum " + SID + " enter with anchor claims and without argument moves; their moves are owed, each record to be read in full and compressed into verbatim moves "
                  "as at v1.3. The earlier moves stand, " + str(moves_rebound) + " of them re-bound to their records' current hashes, " + str(len(requoted)) + " of those re-quoted from #1758 v1.0 to v1.1.")
K["fold_in_v14"] = {
 "date": BUILT, "rulings": RULINGS,
 "rebound": refreshed, "moves_rebound": moves_rebound, "moves_requoted": requoted,
 "stratum": {"id": SID, "label": SLABEL},
 "records": [{"record": f"rec:{n}", "deposit": n, "version": REG[n].get("version"), "axn": REG[n]["axn"], "sha256": REG[n]["hash"], "body": NEW[n][0], "body_secondary": NEW[n][1],
              "stations": NEW[n][3]} for n in NEW],
 "claims_added": [f"claim:{c}" for c in NEWC],
 "not_joined": "#1862 bears on the framework (scope) and is not a join: the Historical Logos's joins are the three framework holograms (#1754, #1755, #1756)",
 "not_folded": "the proposed cases of #1862 (Rev 1:3 with Matt 24:15 and Mark 13:14; Rev 22:10 with 22:18–19) and the stated ones it carries (Aristotle as his own future reader; Paul reading the reader) enter only through #1862's own claims, not as stations",
 "moves": "none written at v1.4; owed for " + ", ".join(f"#{n}" for n in sorted(NEW)),
 "method": "applied to the deposited v1.3 kernel by operator/hl_v14_patch.py; the v1.3 builder was not re-run"}

# ---------------------------------------------------------------- write, integrity
dump_yaml("00-kernel.yaml", K)
(KD / "02-graph.jsonld").write_text(json.dumps(G, ensure_ascii=False, indent=1), encoding="utf-8")
write_lines("03-claims.jsonl", C); write_lines("05-temporal.jsonl", E)
(KD / "04-arguments.jsonl").write_text("".join(json.dumps(a, ensure_ascii=False) + "\n" for a in A), encoding="utf-8")
I = yaml.safe_load((KD / "11-integrity.yaml").read_text(encoding="utf-8"))
files = sorted(q.name for q in KD.iterdir() if q.is_file() and q.name not in ("11-integrity.yaml", "10-verification.json"))
I.update({"built": BUILT, "registry_sha256": hashlib.sha256((ROOT / "data/registry.json").read_bytes()).hexdigest(),
          "captures_sha256": hashlib.sha256((ROOT / "data/EA-WG-CAPTURES-01.json").read_bytes()).hexdigest(),
          "files": {f: hashlib.sha256((KD / f).read_bytes()).hexdigest() for f in files}})
dump_yaml("11-integrity.yaml", I)
print(f"v1.4: {sum(1 for x in G['@graph'] if x.get('@type')=='Record')} records, {len(C)} claims ({len(NEWC)} new), {len(G['edges'])} edges, {len(E)} events; "
      f"rebound {len(refreshed)} records and {moves_rebound} moves ({len(requoted)} re-quoted); unresolved introductions among new: {[c for c in NEWC if CL[c]['introduced']['date'] is None]}")
