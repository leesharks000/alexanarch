#!/usr/bin/env python3
"""#1833 EA-REVFIRST-JOHN-01 (The Johannine Aperture) reissued in place v1.0 -> v1.1 (2026-12-07). Same pattern as reissue-1823-v12.
    python3 rebuild/reissue-1833-v11/prepare_candidate_v11.py && python3 rebuild/reissue-1833-v11/reissue_1833_v11.py"""
import json, hashlib, pathlib, sys, importlib.util, re
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1833]; assert d["version"].startswith("v1.0"), d["version"]
TODAY = "2026-12-07"
WORD = ('Lee Sharks, 2026-12-07: 06:23, on a ChatGPT reading of #1833 from its record page\'s Ask string, which answered first from the Revelation First '
        'work plan: "even tho it is fibbing and not actually reading the deposit at fisst, i substantially prefer its treatment of the flicker from rev first '
        'work plan"; 06:57 "and yes to versioning 1833 in place"; 07:00 "we also violated our own principle in reading the necessity as chronology. we have elsewhere argued the four, or the synoptics, could have been a coordinated composition. so the synoptics necessary row doesnt necessarily show direction".')
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
t0 = "The Johannine Aperture: How to Write the Gospel of John from Revelation"
s = (HERE / "candidate-v1.1.md").read_text(encoding="utf-8")
assert s.startswith("# " + t0 + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "v1.1, 7 December 2026, reissued in place" in body and "(IV; 53 of 78 rows)" not in body and "of the 78 rows" not in body
assert "https://alexanarch.org/data/attachments/" not in body
treated, h3 = SP.treat(body, {"number": 1833, "hex": d["hex"], "short": "The Johannine Aperture", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks", "position": "in the Revelation First programme", "date": d["date"], "registry": D})
V = "v1.1 (supersedes v1.0 in place, 2026-12-07)"
m = re.search(r'\nversion: "?v1\.0[^"\n]*"?\n', front); assert m, front[:600]; front = front.replace(m.group(0), f'\nversion: "{V}"\n', 1)
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("The position that John was written after the Synoptics withdrawn at the author's correction (07:00, \"we also violated our own principle in reading the necessity as chronology\"): H5 added (a coordinated composition, #1830); the three Synoptic-required members moved to the symmetric findings; 0.4, II.4, V.4 and the summary rewritten; Revelation before John (the flicker, GENESIS) stands as the directional claim. I.2 now leads with the aperture as the Revelation First work plan gives it (#1216, #1217): the chain God -> Logos -> John -> world, John not the light "
      "in the grammar that says the Logos is (1:8-9), the camera of 1:6-38, 3:30 as the passage's law, the namings at recognition (1:41-48, Rev 2:17), and "
      "the one John-position in two modes (orthonym-as-heteronym in Revelation, heteronym-as-heteronym in the Gospel). The former I.2 is I.2.1. Corrected: "
      "section 0 and V.3 said '53 of 78 rows', left from v0.4, against 57 of 83 in the ledger, IV and VI (found by the ChatGPT reading, confirmed). The "
      "Unwarranted Arrow cited as #1834. The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (the order among the Gospels held open; the work plan's aperture leads I.2; 53/78 corrected to 57/83)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].replace(" The paper takes the position that John was written after the Synoptics, with Revelation as the source of its architecture, and argues from the flicker that the Gospel narrates a relation Revelation presents as already constituted.", " The paper takes Revelation as the source of John's architecture and argues from the flicker that the Gospel narrates a relation Revelation presents as already constituted; at v1.1 it holds the order among the Gospels open.")
assert "written after the Synoptics" not in d["description"]
d["description"] = d["description"].rstrip() + (" Version 1.1 (7 December 2026, in place) opens the aperture as the Revelation First work plan gave it: "
    "the chain God, Logos, John, world; John not the light, the opening through which it enters; the camera that starts on John and passes to Jesus; "
    "3:30 as the law of the passage; and one John-position writing in two modes. It withdraws v1.0's position that John was written after the Synoptics: the members John needs from the Synoptics show a shared stock, not an order, and the Gospels may be one coordinated composition (#1830).")
d["wiki_article"] = d["wiki_article"].replace(" It argues that John was written after the Synoptic Gospels, Mark at least, and that its architecture comes from Revelation.", " It argues that John's architecture comes from Revelation and that Revelation came before John; John shares a narrative stock with the Synoptic Gospels, Mark above all, and at version 1.1 the paper leaves their order open.")
assert "written after the Synoptic" not in d["wiki_article"]
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.1 leads its reading of John 1 with the aperture as the author's earlier work plan described it: "
    "the Prologue sets a chain from God to the Logos to John to the world, John is the opening through which the light enters the narrative and "
    "steps back, \"He must increase, but I must decrease\" (3:30), and the first act of the one who enters is to name.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists() and dp != fp: dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261207-1833-v11.json", "w"), ensure_ascii=False, indent=1)
print(1833, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
