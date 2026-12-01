#!/usr/bin/env python3
"""#1821 EA-REVFIRST-THOMAS-01 (Be Passersby) reissued in place v1.0 -> v1.1 (2026-12-01). The author, 2026-12-01: 13:04 "why does be
passersby assume thomas borrowing from the synoptics rather than the reverse? ... i think the synoptics preceding Thomas is an inference that
hasnt been sufficiently justified"; 13:07 "the word". The body is re-treated with SPXI Protocol v0.2 (#755) at the same number and hex.
Date, position and family kept; hash and AXN re-derived; the prior hash and AXN kept in reissue_history and axn_prior.
    python3 rebuild/reissue-1821-v11/reissue_1821_v11.py"""
import json, hashlib, pathlib, sys, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; sys.path.insert(0, str(ROOT / "scripts")); import axn_lib as AX
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
R = json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8")); D = {x["deposit_number"]: x for x in R["deposits"]}
d = D[1821]; assert d["version"].startswith("v1.0"), d["version"]
TODAY = "2026-12-01"
WORD = ('Lee Sharks, 2026-12-01: 13:04 "why does be passersby assume thomas borrowing from the synoptics rather than the reverse? esp when it seems '
        'clear john is responding to thomas. thomas would make sense as a first stop along the way from transforming revelation. im not saying we '
        'need to make the argument that thomas preceded the synoptics; but i think the synoptics preceding Thomas is an inference that hasnt been '
        'sufficiently justified"; 13:07 "the word".')
fp = ROOT / d["full_text_path"].lstrip("/"); old = fp.read_text(encoding="utf-8")
front = old[:old.index("\n---\n", 4) + 5]
title = "Be Passersby: Revelation in Philo's Room — The Gospel of Thomas from Extant Sources"
s = (HERE / "candidate-v1.1.md").read_text(encoding="utf-8")
assert s.startswith("# " + title + "\n"); body = s.split("\n", 1)[1].strip("\n") + "\n"
assert "EA-REVFIRST-THOMAS-01, v1.1, 1 December 2026" in body and "not deposited" not in body.lower()
treated, h3 = SP.treat(body, {"number": 1821, "hex": d["hex"], "short": "Be Passersby", "title": d["title"], "title_line": d["title"],
                             "name": "Lee Sharks", "position": "writing in Grammata: Journal of Operative Philology", "date": d["date"], "registry": D})
V = "v1.1 (supersedes v1.0 in place, 2026-12-01)"
assert front.count("\nversion: v1.0\n") == 1; front = front.replace("\nversion: v1.0\n", f'\nversion: "{V}"\n')
new = front + "\n# " + d["title"] + "\n\n" + treated.rstrip("\n") + "\n"
assert SP.layer3_hash(new) == h3, "layer 3 does not verify on the reissued text"
h = hashlib.sha256(new.encode("utf-8")).hexdigest(); g = AX.axn_glyph_from_hash(h); cl = AX.axn_clusters_from_hash(h); prior = d["axn"]
CH = ("The order of Thomas and the Synoptic Gospels is no longer assumed. Three places that took the Synoptics as prior are rewritten "
      "(the table of 0.5, the first move of 5.4, and 8.5), and the Synoptic sayings are set as counterparts with the direction unassigned, "
      "as John's are. A new section 2.9 states why the order is an inference not yet justified: the order count is symmetric; a frame "
      "stripped and a frame added are one observation; the composite rule, where applied to Synoptic sayings, presupposed that the Synoptic "
      "member originated with the Synoptic writer; and the dependence case rests on the same premise. It records the one observation that "
      "leans the other way (sayings 32, 76 and 19, where Thomas keeps Revelation's member and Matthew lacks it) and does not argue Thomas "
      "first. A sealed order test is added to 9.3. The SPXI v0.2 layers are re-applied; Layer-3 hash " + h3 + ".")
d.setdefault("reissue_history", []).append({"date": TODAY, "from_version": d["version"], "to_version": V, "hash_before_reissue": d["hash"],
    "axn_before_reissue": prior, "title_before_reissue": d["title"], "reason": WORD, "changes": CH})
d.setdefault("axn_prior", []).append({"axn": prior, "hash": d["hash"], "until": TODAY, "why": "reissued in place as v1.1 (the order of Thomas and the Synoptics unassigned)"})
d.update({"version": V, "hash": h, "axn_canonical": h, "emoji": g, "axn": AX.compose_axn(d["hex"], d["family"], g), "clusters": cl,
          "axn_reading": AX.axn_reading_from_clusters(cl), "date_modified": TODAY})
if "full_text_chars" in d: d["full_text_chars"] = len(new)
d["description"] = d["description"].rstrip() + (" Version 1.1 (1 December 2026, in place) leaves the order of Thomas and the Synoptic Gospels "
    "unassigned: the counts are symmetric, the composite rule presupposed the order where it was applied to Synoptic sayings, and the order is "
    "stated as an inference not yet justified, with a sealed test owed.")
d["falsification_conditions"] = d["falsification_conditions"].rstrip() + (" At v1.1: a sealed order test over the sayings in Revelation, Thomas "
    "and a Synoptic Gospel that explains Thomas's forms as operations on the Synoptic forms with fewer imported members than the reverse would "
    "assign the Synoptic sayings a direction.")
d["wiki_article"] = d["wiki_article"].rstrip() + (" Version 1.1, reissued in place the same day, no longer assumes that Thomas took its sayings "
    "from Matthew, Mark and Luke: it argues that the evidence for that order has not been shown and leaves the direction open.")
d.setdefault("modifications", []).append({"date": TODAY, "field": "text", "reason": "reissued in place as v1.1 at the author's word; prior hash and AXN in reissue_history", "now": d["axn"]})
fp.write_text(new, encoding="utf-8")
dp = ROOT / f"data/deposits/AXN-{d['hex']}.md"
if dp.exists(): dp.write_text(new, encoding="utf-8")
(ROOT / "data/registry.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
json.dump({prior: d["axn"]}, open(HERE / "axn-moves-20261201-1821-v11.json", "w"), ensure_ascii=False, indent=1)
print(1821, prior, "->", d["axn"], h[:16], "L3", h3[:16], len(new.split()), "words")
