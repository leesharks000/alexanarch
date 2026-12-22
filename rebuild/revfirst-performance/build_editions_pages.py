#!/usr/bin/env python3
"""Pages on alexanarch for the two editions of the whole Book of Revelation, grouped, each on its own page, rendered from the deposited
texts. Lee Sharks, 2026-12-21 20:26 EST: "put revelation as a play on its own page on alexanarch grouped with revelation last, if its
there already - and it should be if its not". Revelation Last had no page of its own on alexanarch; both are made here.

    /editions/revelation/                         the group
    /editions/revelation/revelation-last/         Revelation Last (#1854), Jack Feist
    /editions/revelation/revelation-as-a-play/    The Score of the Testament (#1868), Sparrow Wells and Jack Feist

Each edition page renders its deposited text (front matter removed) with the Greek and the English unit set side by side; the
record, the AXN, the PDF and the Markdown are linked from the head. Rerun after a version of either.
    python3 rebuild/revfirst-performance/build_editions_pages.py"""
import html, json, pathlib, re
import markdown
ROOT = pathlib.Path(__file__).resolve().parents[2]
REG = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
BASE = "https://www.alexanarch.org"
CSS = """@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');
:root{--bg:#fafafa;--fg:#1a1a1a;--accent:#1a3a5c;--accent2:#c23b22;--dim:#777;--border:#e0e0e0;--sans:'IBM Plex Sans',sans-serif;--serif:'Gentium Plus','Times New Roman',serif}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:var(--sans);background:var(--bg);color:var(--fg);line-height:1.7;font-size:15px}
.wrap{max-width:980px;margin:0 auto;padding:48px 24px}
.site{font-size:1.4em;font-weight:600;color:var(--accent)}
.tagline{font-size:.95em;color:var(--dim);font-weight:300;margin-bottom:28px}
h1{font-size:1.7em;font-weight:600;color:var(--accent);letter-spacing:-0.01em;margin:10px 0 8px;line-height:1.3}
h2{font-size:1.15em;font-weight:500;color:var(--accent);margin:34px 0 14px;padding-bottom:6px;border-bottom:2px solid var(--border)}
h3{font-size:1em;font-weight:600;color:var(--accent);margin:22px 0 10px}
a{color:var(--accent);text-decoration:none}a:hover{color:var(--accent2);text-decoration:underline}
p{margin-bottom:12px;font-size:.95em;color:#333}
ul,ol{margin:0 0 14px 22px;font-size:.95em}
table{border-collapse:collapse;margin:0 0 16px;font-size:.85em}td,th{border:1px solid var(--border);padding:4px 8px;text-align:left}
pre{background:#f1f1f1;border:1px solid var(--border);padding:8px;overflow:auto;font-size:.7em;margin:0 0 14px;color:#666}
.meta{font-size:.85em;color:var(--dim);margin-bottom:6px}.meta code{font-size:.95em}
.links a{display:inline-block;margin:0 12px 6px 0;font-size:.88em}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin:0 0 10px;padding:6px 0;border-bottom:1px solid #f0f0f0}
.pair .gk{font-family:var(--serif);font-size:1.05em;color:#1a1a1a}.pair .en{color:#444}
.pair p{margin:0}
@media(max-width:700px){.pair{grid-template-columns:1fr;gap:4px}}
.card{background:#fff;border:1px solid var(--border);border-radius:6px;padding:20px;margin:0 0 14px}
.card h3{margin-top:0}
.footer{margin-top:60px;padding-top:20px;border-top:1px solid var(--border);font-size:.78em;color:var(--dim)}"""

EDITIONS = [
 dict(n=1854, slug="revelation-last", label="Revelation Last",
      blurb=("Revelation recomposed from end to beginning, nothing added and nothing taken away, by Jack Feist in Grammata: Journal of Operative "
             "Philology. Every word of Nestle 1904's Revelation stands once, in 402 units run in reverse: it begins with the grace and ends with the title. "
             "The English faces each unit.")),
 dict(n=1868, slug="revelation-as-a-play", label="Revelation as a Play",
      blurb=("The Score of the Testament: the same text run forward and set as a play, by Sparrow Wells and Jack Feist in Grammata. Every word of "
             "Nestle 1904 in its own order, divided among its speakers: the reader, the one in the midst, the seven messengers, the living beings, the "
             "elders, the angels and voices, and the room. Revelation Last's English faces it, divided at the same places.")),
]

def page(title, canonical, desc, body, jsonld):
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
            f'<title>{html.escape(title)} — Alexanarch</title>\n<link rel="canonical" href="{canonical}">\n'
            f'<meta name="description" content="{html.escape(desc)}">\n<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>\n'
            f'<style>\n{CSS}\n</style>\n</head>\n<body>\n<div class="wrap">\n<div class="site"><a href="/">Alexanarch</a></div>\n'
            f'<div class="tagline">The self-governing library.</div>\n{body}\n<div class="footer">Rendered from the deposited texts by '
            f'<a href="https://github.com/leesharks000/alexanarch/blob/main/rebuild/revfirst-performance/build_editions_pages.py">build_editions_pages.py</a>. '
            f'CC BY 4.0.</div>\n</div>\n</body>\n</html>\n')

def head_links(d):
    hx = d["hex"]; n = d["deposit_number"]
    return (f'<div class="links"><a href="/s/records/{n}/">Record #{n}</a><a href="/s/axn/{hx}/">AXN</a>'
            f'<a href="/papers/AXN-{hx}.pdf">PDF</a><a href="/data/texts/AXN-{hx}-text.md">Markdown</a>'
            f'<a href="/editions/revelation/">Both editions</a></div>')

def render_text(d):
    t = (ROOT / d["full_text_path"].lstrip("/")).read_text(encoding="utf-8")
    if t.startswith("---\n"):
        t = t[t.index("\n---\n", 4) + 5:]
    t = re.sub(r"^# [^\n]*\n", "", t.lstrip("\n"), count=1)          # the title is the page's h1
    h = markdown.markdown(t, extensions=["tables", "fenced_code"])
    # the Greek unit and the English that faces it, side by side
    h = re.sub(r"<p>((?:<strong>\d+\.</strong> )?⟨[^⟩]*⟩.*?)</p>\s*<p>(.*?)</p>",
               lambda m: f'<div class="pair"><div class="gk"><p>{m.group(1)}</p></div><div class="en"><p>{m.group(2)}</p></div></div>', h, flags=re.S)
    return h

out_dir = ROOT / "editions/revelation"
cards = []
for e in EDITIONS:
    d = REG[e["n"]]; assert d.get("status", "ACTIVE") != "SUPERSEDED", e
    title = re.sub(r"\s*\((EA-[A-Z0-9-]+)[^)]*\)\s*$", "", d["title"])
    url = f"{BASE}/editions/revelation/{e['slug']}/"
    body = (f'<p class="meta"><a href="/editions/revelation/">Revelation, two editions</a> · {html.escape(e["label"])}</p>\n<h1>{html.escape(title)}</h1>\n'
            f'<p class="meta">{html.escape(d["creator"])} · {html.escape(d.get("version", ""))} · {html.escape(d["date"])} · <code>{html.escape(d["axn"])}</code></p>\n'
            f'{head_links(d)}\n<p>{html.escape(e["blurb"])}</p>\n{render_text(d)}')
    ld = {"@context": "https://schema.org", "@type": "CreativeWork", "name": title, "url": url, "identifier": d["axn"], "license": "https://creativecommons.org/licenses/by/4.0/",
          "isBasedOn": "Nestle 1904 Greek New Testament, Revelation", "sameAs": f"{BASE}/s/records/{e['n']}/", "datePublished": d["date"],
          "isPartOf": {"@type": "CollectionPage", "name": "Revelation, two editions", "url": f"{BASE}/editions/revelation/"}}
    p = out_dir / e["slug"] / "index.html"; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(page(title, url, e["blurb"], body, ld), encoding="utf-8")
    cards.append(f'<div class="card"><h3><a href="/editions/revelation/{e["slug"]}/">{html.escape(e["label"])}</a></h3>'
                 f'<p class="meta">{html.escape(title)} · {html.escape(d["creator"])} · <a href="/s/records/{e["n"]}/">#{e["n"]}</a> · <code>{html.escape(d["axn"])}</code></p>'
                 f'<p>{html.escape(e["blurb"])}</p></div>')
    print(p.relative_to(ROOT), len(p.read_text(encoding="utf-8")) // 1024, "KB")
intro = ("<p>Two editions of the whole Book of Revelation in the Greek of Nestle 1904, each keeping every word of the text and adding nothing to it. "
         "One runs the book backwards, unit by unit; the other runs it forward and gives each part to the one who speaks it. "
         "Both carry Jack Feist's facing English, and both are checked by their builds against the seated text.</p>")
body = f'<h1>Revelation, two editions</h1>\n{intro}\n' + "\n".join(cards)
ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Revelation, two editions", "url": f"{BASE}/editions/revelation/",
      "hasPart": [{"@type": "CreativeWork", "name": e["label"], "url": f"{BASE}/editions/revelation/{e['slug']}/", "identifier": REG[e['n']]["axn"]} for e in EDITIONS]}
(out_dir / "index.html").write_text(page("Revelation, two editions", f"{BASE}/editions/revelation/",
        "Two editions of the whole Book of Revelation in Nestle 1904's Greek with facing English: Revelation Last and Revelation as a Play.", body, ld), encoding="utf-8")
print((out_dir / "index.html").relative_to(ROOT))
