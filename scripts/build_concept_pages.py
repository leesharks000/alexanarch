#!/usr/bin/env python3
"""Render the concept and programme surfaces declared by data/concept-map.json.

build_concept_map.py emits concept_url and program_url for every family it finds
but writes no pages, so every one of those declared URLs returned 404. This
renders them: /s/concept/<id>/, /s/program/<id>/, and an index for each.

Pages carry the house ask-link grammar (wire_deposit.chatgpt_prompt_of), scoped
to the family rather than to a single deposit, so a reader can put the family to
a summarizer and the result is seatable in the Capture Registry.

    python3 scripts/build_concept_pages.py
"""
import json, pathlib, html, sys
from urllib.parse import quote_plus, quote

ROOT = pathlib.Path(__file__).resolve().parents[1]
MAP = json.load(open(ROOT / "data/concept-map.json", encoding="utf-8"))
esc = lambda s: html.escape(str(s or ""), quote=True)

CSS = ('@import url("https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap");'
 ':root{--bg:#fafafa;--fg:#1a1a1a;--accent:#1a3a5c;--teal:#0a7c6a;--border:#e0e0e0;--sans:"IBM Plex Sans",sans-serif;--mono:"IBM Plex Mono",monospace}'
 'body{font-family:var(--sans);background:var(--bg);color:var(--fg);margin:0;overflow-wrap:anywhere}'
 '.wrap{max-width:860px;margin:0 auto;padding:24px 16px}'
 'h1{font-size:1.35em;color:var(--accent);margin:12px 0 4px}'
 '.sub{color:#777;font-size:.88em;margin-bottom:18px}'
 '.rec{padding:10px 0;border-bottom:1px solid #eee}'
 '.rec a.t{font-weight:500;color:var(--accent);text-decoration:none;font-size:.95em}'
 '.rec .m{font-family:var(--mono);font-size:.72em;color:var(--teal)}'
 '.rec .d{font-size:.84em;color:#444;margin-top:3px}'
 '.cur{background:#f2f6fa;border-left:3px solid var(--accent);padding:10px 12px;margin:10px 0}'
 '.ask{border:1px solid var(--border);background:#fff;padding:10px 12px;margin:16px 0;font-size:.86em}'
 '.ask a{color:var(--accent);font-weight:500;text-decoration:none}'
 '.idx a{display:block;padding:6px 0;border-bottom:1px solid #f0f0f0;text-decoration:none;color:var(--accent)}'
 '.crumbs{font-size:.8em;color:#777;margin-bottom:8px}.crumbs a{color:var(--teal)}'
 '.badge{font-family:var(--mono);font-size:.7em;color:#777;border:1px solid var(--border);padding:1px 5px;border-radius:3px}')

def shell(title, desc, canonical, body, ld=None):
    j = ('<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False)) if ld else ""
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1.0">'
            f'<title>{esc(title)} — Alexanarch</title>'
            f'<meta name="description" content="{esc(desc)}">'
            f'<link rel="canonical" href="{esc(canonical)}">{j}'
            f'<style>{CSS}</style></head><body><div class="wrap">'
            '<nav class="crumbs"><a href="/">Alexanarch</a> · <a href="/s/browse/">Browse</a> · '
            '<a href="/s/concept/">Concepts</a> · <a href="/s/program/">Programmes</a></nav>'
            f'{body}</div></body></html>')

def ask_block(prompt):
    return ('<div class="ask"><b>Put this family to a summarizer.</b><br>'
            f'<a href="https://chatgpt.com/?q={quote_plus(prompt)}" target="_blank" rel="noopener">Ask ChatGPT ↗</a> · '
            f'<a href="https://www.perplexity.ai/search?q={quote(prompt, safe="")}" target="_blank" rel="noopener">Ask Perplexity ↗</a> · '
            f'<a href="https://duck.ai/?q={quote(prompt, safe="")}" target="_blank" rel="noopener">Ask Duck.ai ↗</a><br>'
            '<span style="color:#777">A composition any of them returns can be seated in the '
            '<a href="/captures/">Capture Registry</a>.</span></div>')

def rec(m, mark=""):
    return ('<div class="rec">'
            f'<a class="t" href="{esc(m["record_url"])}">{esc(m["title"])}</a> {mark}'
            f'<div class="m">#{esc(m["deposit_number"])} · {esc(m.get("axn"))} · {esc(m.get("date"))}'
            + (f' · v{esc(m["version"])}' if m.get("version") else "") + '</div></div>')

n = 0
for c in MAP["concepts"]:
    cid, base, cur = c["concept_id"], c["title_base"], c.get("current") or {}
    ids = ", ".join(c.get("ea_identifiers") or []) or c.get("version_series_id") or cid
    prompt = (f'What is the version history of \u201c{cur.get("title", base)}\u201d in the Crimson Hexagonal Archive '
              f'({ids}; {c["member_count"]} versions; current deposit #{cur.get("deposit_number")}, {cur.get("axn")})? '
              'Ground your answer in the deposited texts themselves.')
    body = (f'<h1>{esc(cur.get("title") or base)}</h1>'
            f'<div class="sub">Version family · {esc(c["member_count"])} members · basis <span class="badge">{esc(c["basis"])}</span>'
            + (f' · <span class="badge">{esc(c["version_series_id"])}</span>' if c.get("version_series_id") else "")
            + (' · <span class="badge">needs review</span>' if c.get("needs_review") else "") + '</div>'
            + (f'<div class="cur"><b>Current</b>{rec(cur)}</div>' if cur else "")
            + ask_block(prompt)
            + '<h2 style="font-size:1em;color:var(--accent)">All versions</h2>'
            + "".join(rec(v, '<span class="badge">current</span>' if v.get("is_current") else
                              ('<span class="badge">superseded</span>' if v.get("superseded_marker") else ""))
                      for v in c.get("versions") or []))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": cur.get("title") or base,
          "url": c["concept_url"], "numberOfItems": c["member_count"],
          "isPartOf": {"@type": "WebSite", "name": "Alexanarch", "url": "https://www.alexanarch.org/"}}
    p = ROOT / "s/concept" / cid / "index.html"; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(shell(cur.get("title") or base, f'Version family of {c["member_count"]} deposits in the Crimson Hexagonal Archive.',
                       c["concept_url"], body, ld), encoding="utf-8"); n += 1

m_ = 0
for g in MAP["program_families"]:
    pid = g["program_id"]
    prompt = (f'What is the programme {pid} in the Crimson Hexagonal Archive, and what do its {g["member_count"]} deposits '
              'establish together? Ground your answer in a reading of the deposited texts themselves.')
    body = (f'<h1>{esc(pid)}</h1>'
            f'<div class="sub">Programme family · {esc(g["member_count"])} members</div>'
            f'<div class="sub" style="color:#444">{esc(g.get("note"))}</div>'
            + ask_block(prompt) + "".join(rec(x) for x in g.get("members") or []))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": pid, "url": g["program_url"],
          "numberOfItems": g["member_count"],
          "isPartOf": {"@type": "WebSite", "name": "Alexanarch", "url": "https://www.alexanarch.org/"}}
    p = ROOT / "s/program" / pid.lower() / "index.html"; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(shell(pid, g.get("note") or f"Programme family of {g['member_count']} deposits.",
                       g["program_url"], body, ld), encoding="utf-8"); m_ += 1

T = MAP["totals"]
ci = "".join(f'<a href="{esc(c["concept_url"])}">{esc((c.get("current") or {}).get("title") or c["title_base"])} '
             f'<span class="badge">{esc(c["member_count"])}</span></a>'
             for c in sorted(MAP["concepts"], key=lambda x: ((x.get("current") or {}).get("title") or x["title_base"]).lower()))
pi = "".join(f'<a href="{esc(g["program_url"])}">{esc(g["program_id"])} <span class="badge">{esc(g["member_count"])}</span></a>'
             for g in sorted(MAP["program_families"], key=lambda x: x["program_id"]))
(ROOT / "s/concept/index.html").write_text(shell(
    "Concepts", f'{T["concepts"]} version families across {T["deposits_in_concepts"]} deposits in the Crimson Hexagonal Archive.',
    "https://www.alexanarch.org/s/concept/",
    f'<h1>Concepts</h1><div class="sub">{T["concepts"]} version families · {T["deposits_in_concepts"]} deposits · '
    f'{T["singletons"]} singletons · {T["needs_review"]} needing review · of {T["deposits"]} deposits in all</div>'
    f'<div class="idx">{ci}</div>'), encoding="utf-8")
(ROOT / "s/program/index.html").write_text(shell(
    "Programmes", f'{T["program_families"]} programme families in the Crimson Hexagonal Archive.',
    "https://www.alexanarch.org/s/program/",
    f'<h1>Programmes</h1><div class="sub">{T["program_families"]} programme families. A programme is a collection, not a '
    f'version family: no current-version pointer is asserted.</div><div class="idx">{pi}</div>'), encoding="utf-8")
print(f"[ok] {n} concept pages + {m_} programme pages + 2 indexes")

# sitemap-concept.xml: additive, declared in robots.txt beside the other six.
# sitemap.xml is written by build_cross_indexes.py and is not touched here.
urls = (["https://www.alexanarch.org/s/concept/", "https://www.alexanarch.org/s/program/"]
        + [c["concept_url"] for c in MAP["concepts"]] + [g["program_url"] for g in MAP["program_families"]])
sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f'  <url><loc>{esc(u)}</loc><priority>0.6</priority></url>\n' for u in urls) + '</urlset>\n')
(ROOT / "sitemap-concept.xml").write_text(sm, encoding="utf-8")
print(f"[ok] sitemap-concept.xml: {len(urls)} URLs")

