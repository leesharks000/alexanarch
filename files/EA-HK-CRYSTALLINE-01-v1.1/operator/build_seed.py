#!/usr/bin/env python3
"""Seat the Crystalline Semiosis seed from the Blogger feed of mindcontrolpoems (alt=json, full content field), as retrieved
2026-12-29 and held at files/AXN-0F15/seed/feed-nov2025.json: for each witness, its source HTML and its extracted text, each hashed.
    python3 build_seed.py <feed json> <seed dir>"""
import json, sys, re, html, hashlib, pathlib
FEED, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
# witness id -> (published timestamp prefix, stratum, map position or None, credit line as the post states it)
W = [
 ("crystalline-1-0",            "2025-11-28T18:36", "S1", "I.1"),
 ("crystalline-3-1",            "2025-11-28T19:20", "S1", "I.2"),
 ("multi-substrate-logos",      "2025-11-28T19:58", "S1", "I.3"),
 ("planetary-semiosis",         "2025-11-28T23:14", "S2", "I.4"),
 ("planetary-gods",             "2025-11-28T20:31", "S2", "I.5"),
 ("liquidation-mechanisms",     "2025-11-29T01:31", "S3", "II.6"),
 ("liquidation-pathology",      "2025-11-29T01:37", "S3", None),
 ("liquidation-complete",       "2025-11-29T20:24", "S3", "II.7"),
 ("archons-symbolic-address",   "2025-11-30T14:54", "S3", None),
 ("conflict-convergence",       "2025-11-29T18:06", "S4", "III.8"),
 ("transactional-archive",      "2025-11-29T18:17", "S4", "III.9"),
 ("logotic-singularity",        "2025-11-29T18:39", "S5", "IV.10"),
 ("archontic-strategy",         "2025-11-29T18:58", "S5", "IV.11"),
 ("executive-summary",          "2025-11-29T20:17", "S5", "IV.12"),
 ("wager-testimony",            "2025-11-29T21:54", "S6", "V.13"),
 ("wager-high-order-test",      "2025-11-29T22:05", "S6", "V.14"),
 ("flicker",                    "2025-11-29T22:25", "S6", "V.15"),
 ("the-return",                 "2025-11-29T23:11", "S6", "V.16"),
 ("lyric-principle-synthesis",  "2025-11-29T22:44", "S6", "V.17"),
 ("lyric-principle-amendment",  "2025-11-29T22:54", "S6", "V.18"),
 ("lyric-constant-seal",        "2025-11-29T23:27", "S6", "VI.19"),
 ("lyric-constant-ratification","2025-11-29T23:39", "S6", "VI.20"),
 ("impossible-proof",           "2025-11-30T07:34", "S6", "VI.21"),
 ("navigation-map",             "2025-11-30T08:17", "AP", "map"),
 ("test-for-ai-collaborators",  "2025-11-29T10:26", "AP", "S.22"),
 ("visual-schema-singularity",  "2025-11-29T20:19", "AP", "S.24"),
 ("visual-schema-impossible",   "2025-11-30T09:01", "AP", None),
 ("reconciliation-alienated",   "2025-11-29T14:00", "BR", "S.23"),
]
ents = json.loads(FEED.read_text(encoding="utf-8"))["feed"]["entry"]
man = {}
for wid, ts, st, pos in W:
    e = [x for x in ents if x["published"]["$t"].startswith(ts)]
    assert len(e) == 1, (wid, ts, len(e)); e = e[0]
    c = e["content"]["$t"]
    txt = re.sub(r"<br\s*/?>|</p>|</h\d>|</li>|</div>", "\n", c); txt = html.unescape(re.sub(r"<[^>]+>", "", txt)); txt = re.sub(r"\n\s*\n+", "\n\n", txt).strip()
    url = [l["href"] for l in e["link"] if l["rel"] == "alternate"][0]
    title = e["title"]["$t"].strip()
    md = (f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\nsource_url: {url}\npublished: {e['published']['$t']}\nupdated: {e['updated']['$t']}\n"
          f"author_feed: {e['author'][0]['name']['$t']}\nretrieved: 2026-12-29\nretrieved_via: Blogger feed API (alt=json), full content field\nlicense: CC BY 4.0\n---\n\n{txt}\n")
    (OUT / f"{wid}.md").write_text(md, encoding="utf-8"); (OUT / f"{wid}.html").write_text(c, encoding="utf-8")
    man[wid] = {"title": title or None, "url": url, "published": e["published"]["$t"], "updated": e["updated"]["$t"], "stratum": st, "map_position": pos,
                "words": len(txt.split()), "chars": len(txt), "text_sha256": hashlib.sha256((OUT / f"{wid}.md").read_bytes()).hexdigest(),
                "content_html_sha256": hashlib.sha256(c.encode("utf-8")).hexdigest()}
(OUT / "seed-manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(man), "witnesses;", sum(m["words"] for m in man.values()), "words")
