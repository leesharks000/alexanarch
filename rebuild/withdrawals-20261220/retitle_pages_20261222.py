"""Carry the returned titles (retitle_20261222.py) onto the two withdrawn record pages, in place.

wire_deposit.py refuses to re-render a page that carries the retirement apparatus (axn:retired), since it would strip the banner and
noindex; the change of 21 December was made on these pages in place, and this undoes it the same way: the title in every heading and
metadata field, the description and banner wording as in the tombstone text, and the AXN and hash re-derived from that text.
    python3 rebuild/withdrawals-20261220/retitle_pages_20261222.py"""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json", encoding="utf-8"))["deposits"]}
for n in (1539, 1568):
    e = reg[n]; title = e["original_title"]; prior = e["axn_prior"][-1]
    assert prior["until"] == "2026-12-22"
    p = ROOT / f"s/records/{n}/index.html"; s = p.read_text(encoding="utf-8")
    assert 'content="noindex' in s and "Withdrawn record — not the work" in s and title not in s, n
    k = {}
    s, k["heads"] = re.subn(rf"Withdrawn record #{n}(?!:)", f"Withdrawn record #{n}: {title}", s)
    s, k["reason"] = re.subn(re.escape("Title, attribution and content are not kept in public; the position and its identifiers are kept. See /removals/."),
                             "Attribution and content are not kept in public; the original title is kept for bibliographic identification, and the position and its identifiers are kept. See /removals/.", s)
    s, k["reason_cut"] = re.subn(re.escape("Title, attribution and content are not kept in public; the position and its…"),
                                 "Attribution and content are not kept in public; the original title is kept…", s)
    s, k["sentence"] = re.subn(re.escape("Its title, attribution and content are not kept in public;"),
                               f"Its original title was \u201c{title}\u201d, kept for bibliographic identification and to document the withdrawal. Its attribution and content are not kept in public;", s)
    old_emoji, new_emoji = prior["axn"].split(".", 2)[2], e["emoji"]
    s, k["axn"] = re.subn(re.escape(prior["axn"]), e["axn"], s)
    s, k["emoji"] = re.subn(re.escape(old_emoji), new_emoji, s)
    s, k["hash"] = re.subn(prior["hash"], e["hash"], s)
    assert k["heads"] >= 8 and k["reason"] == 4 and k["reason_cut"] == 2 and k["sentence"] == 3, (n, k)
    assert "Title, attribution and content" not in s and "Its title, attribution" not in s and prior["hash"] not in s, n
    p.write_text(s, encoding="utf-8"); print(n, k)
