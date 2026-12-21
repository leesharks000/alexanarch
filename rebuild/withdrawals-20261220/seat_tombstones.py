"""Seat #1539 and #1568 as typed tombstones (lifecycle status WITHDRAWN), in place of the retired numbers of the removal earlier the same day.

The operator's rulings, 20 December 2026: 20:40 "how do i make the ... withdrawals consistent with alexanarch's withdrawal and tombstone
policies without giving her any ammo?"; 20:45 "she does not have authority over my identifiers"; "my identifiers can remain without
identifying her. the axns stay". The lifecycle protocol's WITHDRAWN status keeps the deposit identifier, a banner on the record page, and
the card in browse for the audit trail. Each tombstone keeps the position, the original AXN and content hash (as axn_prior and
redaction.hash_before_redaction, and in the text), and the mint and deposit dates. It keeps no title, attribution, description, keyword or
content of the withdrawn work. The page is a stub (noindex) and NON-CITABLE. The full records are held privately in data-rhizome.
    python3 rebuild/withdrawals-20261220/seat_tombstones.py"""
import hashlib, json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import axn_lib

OLD = {  # from the registry at b11e40df87, the commit before the removal
    1539: {"hex": "0639", "axn": "AXN:0639.GENERATIVE.📖❄️🧪✊▽🎲", "hash": "411439b4998d96102156720bb21e4748360c24520658706cb3c22d47da03707a",
           "date": "2026-07-30", "family": "GENERATIVE", "version": "v1.0", "minted_at": "2026-08-24T15:00:24Z"},
    1568: {"hex": "0660", "axn": "AXN:0660.EMPIRICAL.🗿🦅⭕🪐🌿🤝", "hash": "fc7fee0d17b5640c8bbf6cb534bf3bdd337c066712b0861001debc28de76316f",
           "date": "2026-08-28", "family": "EMPIRICAL", "version": "v1.2", "minted_at": "2026-08-30T21:35:39Z"},
}
WHEN = "2026-12-20"
REASON = ("Withdrawn under protest, in response to threatened legal action, without admission of liability and with all rights reserved. "
          "Title, attribution and content are not kept in public; the position and its identifiers are kept. See /removals/.")


def text_for(n, o):
    return f"""# Withdrawn record #{n}

**WITHDRAWN — under protest. Typed tombstone.**

This position in the Crimson Hexagonal Archive held a deposit dated {o['date']} and minted {o['minted_at'][:10]}, under the identifier {o['axn']}, whose content hash was {o['hash']}. The deposit was withdrawn on 20 December 2026, under protest, in response to threatened legal action. Its title, attribution and content are not kept in public.

The withdrawal does not concede that removal was legally required, that the original publication was unauthorized, or that a valid Creative Commons licence was revoked. It was made to end the association and the dispute, without admission of liability and with all rights reserved.

The position and its identifiers belong to the archive and are kept, because removing them would hide the withdrawal. This record is not the work and is not to be cited as it. See [/removals/](/removals/).
"""


def wiki_for(n):
    return (f"Withdrawn record #{n} is a typed tombstone in the Crimson Hexagonal Archive. The deposit at this position was withdrawn on "
            "20 December 2026, under protest, in response to threatened legal action, and its title, attribution and content are not kept in "
            "public. The archive keeps the position and its identifiers, including the original AXN and content hash, so that the withdrawal "
            "remains on the record rather than disappearing from it.")


regp = ROOT / "data/registry.json"
reg = json.loads(regp.read_text(encoding="utf-8"))
have = {d["deposit_number"] for d in reg["deposits"]}
for n, o in OLD.items():
    assert n not in have, n
    t = text_for(n, o)
    tp = ROOT / f"data/texts/AXN-{o['hex']}-text.md"; tp.write_text(t, encoding="utf-8")
    (ROOT / f"data/deposits/AXN-{o['hex']}.md").write_text(t, encoding="utf-8")
    h = hashlib.sha256(t.encode("utf-8")).hexdigest()
    axn = axn_lib.derive_axn(h, o["hex"], o["family"])
    axn = axn if isinstance(axn, str) else axn.get("axn") or axn["full"]
    glyph = axn.split(".", 2)[2]
    clusters = axn_lib.axn_clusters_from_hash(h)
    e = {
        "deposit_number": n, "hex": o["hex"], "axn": axn, "axn_canonical": h, "hash": h, "emoji": glyph, "clusters": clusters,
        "axn_reading": axn_lib.axn_reading_from_clusters(clusters), "axn_schema_version": "v2", "protocol_version": "alexanarch-deposit-protocol/v1",
        "family": o["family"], "title": f"Withdrawn record #{n}", "creator": "Alexanarch", "date": o["date"], "version": o["version"],
        "content_type": "Withdrawn record; typed tombstone", "license": "CC-BY-4.0", "minted_at": o["minted_at"],
        "full_text_path": f"/data/texts/AXN-{o['hex']}-text.md",
        "description": f"WITHDRAWN (typed tombstone). {REASON}",
        "keywords": ["withdrawn record", "typed tombstone", "Alexanarch"],
        "status": "WITHDRAWN", "withdrawn_at": WHEN, "withdrawn_reason": REASON,
        "withdrawal": {"kind": "WITHDRAWN UNDER PROTEST", "date": WHEN, "effect": "Title, attribution, description and content removed from every public surface; the position and its identifiers kept.",
                       "retention_reason": "Retained rather than deleted: removing the position would hide the withdrawal. The identifiers belong to the archive.",
                       "notice": "/removals/"},
        "axn_prior": [{"axn": o["axn"], "hash": o["hash"], "until": WHEN, "why": "the deposit withdrawn; the AXN is re-derived from the tombstone text"}],
        "redaction": {"date": WHEN, "hash_before_redaction": o["hash"]},
        "body_status": {"class": "withdrawn_protest", "lacuna": True, "note": "Tombstone body only.",
                        "retired": {"class": "stub", "resolves_to": None, "declared": WHEN,
                                    "note": "Page carries noindex and a banner before the body. The URL is kept; the record is not deleted, because deletion would hide the withdrawal."}},
        "citation_class": "NON-CITABLE",
        "citation_rule": "The body of this record is not the work. Do not cite it as the work.",
        "substrate": "Tombstone written by TACHYON (Claude, Anthropic) at the operator's ruling of 20 December 2026.",
        "wiki_article": wiki_for(n), "wiki_status": "in-session",
        "concepts_attested_none": True, "lexical_attested_none": True, "related_attested_none": True, "related_deposits": [],
        "mint_source": {"kind": "tombstone", "minted_via": "rebuild/withdrawals-20261220/seat_tombstones.py", "original_minted_at": o["minted_at"]},
    }
    reg["deposits"].append(e)
    print(n, axn)
reg["deposits"].sort(key=lambda d: d["deposit_number"])
reg["total_deposits"] = len(reg["deposits"])
kg = reg.get("known_gaps") or {}
kg["deposit_numbers"] = [x for x in kg.get("deposit_numbers", []) if x not in OLD]
for hst in kg.get("history", []):
    if hst.get("deposit_number") in OLD: hst["healed"] = WHEN; hst["note"] += " Healed the same day: re-seated as a typed tombstone (status WITHDRAWN)."
regp.write_text(json.dumps(reg, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
rp = ROOT / "data/retired-deposit-numbers.json"
rp.write_text(json.dumps({"numbers": [], "note": "Deposit numbers retired from the registry. A retired number is never reissued; the next deposit takes the highest number plus one.",
                          "history": [{"numbers": sorted(OLD), "retired": WHEN, "restored_as_tombstones": WHEN,
                                       "note": "Retired at the removal, then re-seated the same day as typed tombstones (status WITHDRAWN) under the lifecycle protocol."}]},
                         ensure_ascii=False, indent=1), encoding="utf-8")
print("total", reg["total_deposits"])
