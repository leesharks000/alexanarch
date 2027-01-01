#!/usr/bin/env python3
"""alexanarch.org/who — the authorial positions, with the January 2027 portraits, in the manner of spxi.dev/who.
Operator, 2027-01-01 02:37 EST: "alexanarch needs a /who page with their photos and titles and bios in the style of fraction".
The text of each entry is the position's own published /who card (its title, function line and lede, verbatim); Rex Fraction's is
his professional summary as supplied by the operator (spxi.dev/who). The portraits come from datasets/heteronyms/portraits/2027-01/.
Nothing here is newly written about any position. Order: Lee Sharks (the aperture), then the Dodecad positions as the heteronym
records number them.   python3 rebuild/who/build_who.py"""
import html, json, pathlib, re, shutil, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT))
from scripts.render_navbar import render_navbar
H = ROOT / "datasets/heteronyms"
SRC = json.loads((ROOT / "rebuild/who/who-sources.json").read_text(encoding="utf-8"))
out_assets = ROOT / "assets/who"; out_assets.mkdir(parents=True, exist_ok=True)
rows = []
for pid, s in SRC.items():
    r = json.loads((H / f"records/{pid}.json").read_text(encoding="utf-8"))
    shutil.copy(H / r["portraits_2027_01"]["480"], out_assets / f"{pid}.webp")
    rows.append((r.get("dodecad_v1_1_position") or 0, pid, r, s))
rows.sort()
e = html.escape
def card(pos, pid, r, s):
    bio = "".join(f"<p>{e(p)}</p>" for p in s["bio"])
    return (f'<section class="who-card" id="{pid}"><img src="/assets/who/{pid}.webp" alt="{e(s["name"])}" width="200" height="200" loading="lazy">'
            f'<div><div class="who-fn">{e(s["function"])}</div><h2 class="who-name">{e(s["name"])}</h2>'
            f'<p class="who-lede">{e(s["lede"])}</p>{bio}'
            f'<p class="who-links"><a href="{e(s["card"])}">{e(s["card_label"])}</a> · <a href="/datasets/heteronyms/records/{pid}.json">record</a></p>'
            f'<p class="who-src">Text: {e(s["source_note"])}</p></div></section>')
ld = {"@context": "https://schema.org", "@type": "CollectionPage", "url": "https://www.alexanarch.org/who/", "name": "Who — the authorial positions of the Crimson Hexagonal Archive",
      "hasPart": [{"@type": "Person", "name": s["name"], "description": s["lede"], "image": f"https://www.alexanarch.org/assets/who/{pid}.webp", "url": s["card"],
                   "additionalType": "heteronym (a distinct, disclosed authorial position within Lee Sharks's heteronymic practice)" if pid != "lee-sharks" else "orthonym"} for _, pid, r, s in rows]}
page = f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Who — the authorial positions — Alexanarch</title>
<link rel="canonical" href="https://www.alexanarch.org/who/">
<meta name="description" content="The authorial positions of the Crimson Hexagonal Archive: Lee Sharks and the Dodecad, each with a portrait, a title and the account of the position given on its own card.">
<style>
:root{{--mono:ui-monospace,'IBM Plex Mono',monospace;--serif:Georgia,'Times New Roman',serif;--umber-pale:#e2ded2;--vellum-hi:#fdfcf8;--crimson:#7a2018;--t1:#1a1a14;--t2:#55524a;--ash:#8d8a80}}
body{{background:#faf9f4;color:var(--t1);font:16px/1.6 var(--serif);max-width:56rem;margin:0 auto;padding:0 1.2rem 4rem}}
a{{color:var(--crimson)}}
h1{{font-size:2rem;font-weight:600;margin:2rem 0 .4rem}}
.intro{{font-size:18px;max-width:60ch;color:var(--t1);margin:0 0 1.6rem}}
.who-card{{display:grid;grid-template-columns:200px minmax(0,1fr);gap:26px;align-items:start;padding:26px 22px;margin:22px 0;border:1px solid var(--umber-pale);background:var(--vellum-hi)}}
.who-card img{{width:200px;height:200px;object-fit:cover;border:1px solid var(--umber-pale);display:block}}
.who-fn{{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--crimson)}}
.who-name{{font-size:24px;font-weight:700;margin:.2rem 0 .5rem}}
.who-lede{{font-size:18px;line-height:1.45;margin:0 0 .8rem}}
.who-card p{{margin:0 0 .7rem}}
.who-links{{font-family:var(--mono);font-size:12px}}
.who-src{{font-family:var(--mono);font-size:11px;color:var(--ash)}}
.footer{{margin-top:3rem;font-family:var(--mono);font-size:12px;color:var(--t2)}}
@media (max-width:640px){{.who-card{{grid-template-columns:1fr}}.who-card img{{width:100%;height:auto}}}}
</style>
</head><body><div class="wrap">
{render_navbar()}
<h1>Who</h1>
<p class="intro">The authorial positions of the Crimson Hexagonal Archive: Lee Sharks, and the Dodecad he writes through. Each is a distinct, disclosed position within one heteronymic practice. The account of each is the one given on its own card, linked below it; the portraits are the January 2027 series, held in <a href="/datasets/heteronyms/portraits/2027-01/README.md">the heteronyms dataset</a>.</p>
{"".join(card(*x) for x in rows)}
<p>Elsewhere: <a href="/datasets/heteronyms/">the heteronyms dataset</a> · <a href="/where/">where they publish</a> · <a href="https://www.spxi.dev/who">Rex Fraction at spxi.dev</a>.</p>
<div class="footer"><strong>Alexanarch</strong> · Self-governing static archive<div style="color:var(--crimson)">∮ = 1</div></div>
</div>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script src="https://www.themandalaoracle.com/embed/sigil.js" defer></script>
<script data-goatcounter="https://alexanarch.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body></html>
'''
(ROOT / "who").mkdir(exist_ok=True); (ROOT / "who/index.html").write_text(page, encoding="utf-8")
print(f"who/index.html: {len(rows)} positions, {len(page):,} bytes")
