#!/usr/bin/env python3
"""alexanarch.org/who — the authorial positions, with the January 2027 portraits, in the manner of spxi.dev/who.
Operator, 2027-01-01 02:37 EST: "alexanarch needs a /who page with their photos and titles and bios in the style of fraction".
The text of each entry is the position's own published /who card (its title, function line and lede, verbatim); Rex Fraction's is
his professional summary as supplied by the operator (spxi.dev/who). The portraits come from datasets/heteronyms/portraits/2027-01/.
Nothing here is newly written about any position. Order: Lee Sharks (the aperture), then the Dodecad positions as the heteronym
records number them.
2027-01-01 16:00-16:01 EST: "we also need to add the photorealistic /who page to alexanarch under the governance tab" / "declared
heteronyms. but with roles and linkedin style descriptions". Each card now carries, beside its own text, a Roles list and a Known for
list, both read from the position's heteronym record (institution, journal seat, office, mantle, rooms; book, major work, works) —
the titles are the records', linked to their deposits; nothing is added that a record does not state. Styled in alexanarch's own
palette (data/navigation.json's 2026-08-17 note: pages in the nav keep the site's sans/#fafafa/#1a3a5c, not the heteronym-site serif).
Operator, 2027-01-01 17:53 EST: the calligram beside the photo-realistic face belongs on each position's own /who card across
the fleet; "just the photorealistic on alexanarch's cumulative /who". The two-face stack of 17:06 is withdrawn here.
Operator, 2027-01-01 20:44 EST: "lets modernize the alexanarch who descriptions and update references and things ... fraction's bio is
a good model. and a lot of the known for has abvanced substantially since the last checkpoint - lets put some of their most polished
work there". Each position's lede and bio are now written on the model of Rex Fraction's summary (first person: the problem, the work,
what the position developed, its seats, and the disclosure line), from its record, card and deposits; the earlier lede is kept as
lede_prior. Known for is curated in who-sources.json (title, deposit, note), the latest version of each line; a position without that
list falls back to its record. Ichabod Spellings keeps the card's own text (the dead do not write a summary).
2027-01-02, second pass: an editorial review and draft the operator supplied (rebuild/who/review-20270102/) — voice over directory;
the bibliography and seats left to Roles and Known for; the disclosure moved from the close of each speech to a label and the intro.
Applied by review-20270102/apply.py with every fact checked against the deposits; Rex Fraction joined at 02:40.
02:12, after an unprimed ChatGPT reading: Lee Sharks rewritten from Pearl; each card's provenance note folded. 02:40, after a second reading: the intro's list of kinds withdrawn (the entries show the difference), Pearl's article named as fiction, Rex Fraction in his own voice.
   python3 rebuild/who/build_who.py"""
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

def _docs(v):
    """(title, deposit) pairs from a record work field, in the record's order."""
    out = []
    if isinstance(v, list):
        for x in v: out += _docs(x)
    elif isinstance(v, dict):
        if v.get("deposit") and v.get("title"): out.append((v["title"], v["deposit"]))
        for k in ("documents", "document", "records", "creative", "scripts", "meme_studies"):
            if k in v: out += _docs(v[k])
    return out
def _page_title(n):
    f = ROOT / f"s/records/{n}/index.html"
    if not f.exists(): return None
    m = re.search(r"<title>(.*?)</title>", f.read_text(encoding="utf-8", errors="ignore"), re.S)
    return html.unescape(m.group(1)).rsplit(" — Alexanarch", 1)[0].split(" — Pocket Humans")[0] if m else None
def _clean(title):
    title = re.split(r"\s+(?:Dr\.|Document \d|\(Recovered|— Complete|Critical Edition)", title)[0]
    return title.strip(" —:")
def known_for(r, s=None):
    if s and s.get("known_for"):
        return [(t, n, note) for t, n, note in s["known_for"]]
    seen, out = set(), []
    for k in ("major_work", "book", "major_paper", "primary_work", "main_paper", "creative_work", "main_sequence", "works"):
        v = r.get(k)
        if not v: continue
        name = v.get("name") if isinstance(v, dict) else None
        docs = _docs(v)
        if name and docs: item = (name, docs[0][1])
        elif docs: item = (_clean(_page_title(docs[0][1]) or docs[0][0]), docs[0][1])
        else: continue
        if item[0].lower() in seen: continue
        seen.add(item[0].lower()); out.append(item + (None,))
        if len(out) == 3: break
    return out
def roles(pid, r):
    out = []  # (title, where)
    if pid == "lee-sharks":
        out.append(("MANUS — Tier 0 editorial authority", "Crimson Hexagonal Archive"))
    inst = r.get("institution") or {}
    if inst.get("name"):
        nm = inst["name"] + (f" ({inst['abbrev']})" if inst.get("abbrev") else "")
        out.append((inst["role"][:1].upper() + inst["role"][1:], nm) if inst.get("role") else (nm, "Institution"))
    j = r.get("journal") or r.get("journal_seat") or {}
    if isinstance(j, dict) and j.get("name"):
        out.append((j["role"], j["name"]) if j.get("role") else (j["name"], "Journal"))
    if pid == "lee-sharks":
        out.append(("Editor (duoviri, with Rex Fraction)", "Transactions of the Semantic Economy Institute"))
    off = r.get("office") or {}
    if isinstance(off, dict) and off.get("title"):
        t_, _, w_ = off["title"].partition(", ")
        out.append((t_, w_ or "Crimson Hexagonal Archive"))
    m = r.get("mantle") or {}
    if isinstance(m, dict) and m.get("name") and m["name"] != inst.get("role"):
        out.append((m["name"], "Mantle"))
    listed = " ".join(b for _, b in out) + " " + " ".join(a for a, _ in out)
    for seat in r.get("editorial_seats") or []:
        if seat.get("canonical") and seat["canonical"].split(":")[0].lower() not in listed.lower():
            out.append(("Editorial seat", seat["canonical"]))
    rooms = r.get("rooms") or []
    if isinstance(rooms, list):
        names = [x["name"] + (f" ({x['role'].capitalize()})" if x.get("role") else "") for x in rooms if isinstance(x, dict) and x.get("name") and x.get("name") != inst.get("name")]
        if names: out.append(("Rooms", ", ".join(names)))
    return out
def card(pos, pid, r, s):
    # 2027-01-02 03:51: **bold** in a bio renders as <strong> (titles, awards, publications, phrases)
    bold = lambda x: re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(x))
    bio = "".join(f"<p>{bold(p)}</p>" for p in s["bio"])
    # 2027-01-02 (second pass): the disclosure is a small label on each heteronym's card and in the intro, not the close of its speech.
    disc = ' <span class="who-disc">· disclosed heteronym</span>' if pid != "lee-sharks" else ''
    return (f'<section class="who-card" id="{pid}"><div class="who-faces"><figure><img src="/assets/who/{pid}.webp" alt="{e(s["name"])} — photo-realistic portrait (January 2027)" width="160" height="160" loading="lazy"></figure></div>'
            f'<div><div class="who-fn">{e(s["function"])}{disc}</div><h2 class="who-name">{e(s["name"])}</h2>'
            f'<p class="who-lede">{e(s["lede"])}</p>{bio}'
            + (('<h3 class="who-h">Roles</h3><ul class="who-roles">' + "".join(f'<li><strong>{e(a)}</strong><span>{e(b)}</span></li>' for a, b in roles(pid, r)) + '</ul>') if roles(pid, r) else '')
            + (('<h3 class="who-h">Known for</h3><ul class="who-works">' + "".join(f'<li><a href="/s/records/{n}/">{e(w)}</a>' + (f' <span class="who-note">{e(note)}</span>' if note else '') + f' <span class="who-dep">#{n}</span></li>' for w, n, note in known_for(r, s)) + '</ul>') if known_for(r, s) else '')
            + f'<p class="who-links"><a href="{e(s["card"])}">{e(s["card_label"])}</a> · <a href="/datasets/heteronyms/records/{pid}.json">record</a></p>'
            f'<details class="who-prov"><summary>How this text was made</summary><p class="who-src">Text: {e(s["source_note"])}. Roles: <a href="/datasets/heteronyms/records/{pid}.json">its heteronym record</a>.</p></details></div></section>')
ld = {"@context": "https://schema.org", "@type": "CollectionPage", "url": "https://www.alexanarch.org/who/", "name": "Who — the authorial positions of the Crimson Hexagonal Archive",
      "hasPart": [{"@type": "Person", "name": s["name"], "description": s["lede"], "image": f"https://www.alexanarch.org/assets/who/{pid}.webp", "url": s["card"],
                   "additionalType": "heteronym (a distinct, disclosed authorial position within Lee Sharks's heteronymic practice)" if pid != "lee-sharks" else "orthonym"} for _, pid, r, s in rows]}
page = f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Who — declared heteronyms — Alexanarch</title>
<link rel="canonical" href="https://www.alexanarch.org/who/">
<meta name="description" content="The authorial positions of the Crimson Hexagonal Archive: Lee Sharks and the Dodecad, each with a portrait, a title and the account of the position given on its own card.">
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');
:root{{--bg:#fafafa;--fg:#1a1a1a;--accent:#1a3a5c;--accent2:#c23b22;--dim:#777;--border:#e0e0e0;--surface:#fff;--mono:'IBM Plex Mono',monospace;--sans:'IBM Plex Sans',sans-serif}}
*{{box-sizing:border-box}}
body{{font-family:var(--sans);background:var(--bg);color:var(--fg);line-height:1.65;font-size:15px;margin:0}}
.wrap{{max-width:880px;margin:0 auto;padding:60px 24px}}
.nav{{display:flex;gap:20px;margin-bottom:30px;font-size:0.85em;overflow-x:auto;white-space:nowrap;-webkit-overflow-scrolling:touch;padding-bottom:6px}}
.nav a{{color:var(--dim);text-decoration:none;font-weight:500}}.nav a:hover{{color:var(--accent)}}
a{{color:var(--accent);text-decoration:none}}a:hover{{color:var(--accent2);text-decoration:underline}}
h1{{font-size:2.2em;font-weight:600;color:var(--accent);letter-spacing:-0.02em;margin:0 0 4px}}
.tagline{{font-size:1.05em;color:var(--dim);font-weight:300;margin:0 0 22px}}
.intro{{max-width:66ch;color:#444;margin:0 0 20px}}
.who-card{{display:grid;grid-template-columns:160px minmax(0,1fr);gap:24px;align-items:start;padding:24px;margin:18px 0;border:1px solid var(--border);background:var(--surface)}}
.who-card img{{width:160px;height:160px;object-fit:cover;border-radius:50%;border:1px solid var(--border);display:block}}
.who-faces{{display:flex;flex-direction:column;gap:12px}}.who-faces figure{{margin:0;text-align:center}}.who-faces figcaption{{font-family:var(--mono);font-size:10px;color:var(--dim);margin-top:4px}}
.who-noportrait{{width:160px;height:160px;border-radius:50%;border:1px dashed var(--border);display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:var(--mono);font-size:10px;letter-spacing:.06em;color:var(--dim);text-align:center}}.who-noportrait span{{font-size:9px;text-transform:none;letter-spacing:0}}
.who-fn{{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--accent2)}}
.who-name{{font-size:1.45em;font-weight:600;color:var(--accent);margin:.15rem 0 .4rem}}
.who-lede{{font-size:1.05em;font-weight:500;line-height:1.45;margin:0 0 .7rem}}
.who-card p{{margin:0 0 .65rem;color:#333}}
.who-h{{font-size:.78em;font-family:var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--dim);font-weight:500;margin:1rem 0 .35rem;padding-bottom:4px;border-bottom:1px solid var(--border)}}
.who-roles,.who-works{{list-style:none;padding:0;margin:0 0 .6rem}}
.who-roles li{{padding:5px 0;border-bottom:1px dotted var(--border)}}
.who-roles li strong{{display:block;font-weight:500}}.who-roles li span{{color:var(--dim);font-size:.92em}}
.who-works li{{padding:3px 0}}.who-note{{color:var(--dim);font-size:.9em}}.who-dep{{font-family:var(--mono);font-size:11px;color:var(--dim)}}
.who-links{{font-family:var(--mono);font-size:12px}}
.who-disc{{color:var(--dim);letter-spacing:.04em;text-transform:none}}
.who-src{{font-family:var(--mono);font-size:11px;color:var(--dim)}}
.who-prov{{margin-top:.4rem}}.who-prov summary{{font-family:var(--mono);font-size:11px;color:var(--dim);cursor:pointer}}
.footer{{margin-top:60px;padding-top:20px;border-top:1px solid var(--border);font-size:0.78em;color:var(--dim)}}
@media (max-width:640px){{.who-card{{grid-template-columns:1fr}}.who-faces{{flex-direction:row}}.who-card img,.who-noportrait{{width:130px;height:130px}}}}
</style>
</head><body><div class="wrap">
<h1>Who</h1>
<div class="tagline">Declared heteronyms of the Crimson Hexagonal Archive.</div>
<!-- NAV-START -->
{render_navbar(active="/who/")}
<!-- NAV-END -->
<p class="intro">The declared authorial positions of the Crimson Hexagonal Archive: Lee Sharks, and the Dodecad written through that name. Each is a distinct, disclosed position within one heteronymic practice, with a body of work, a history, and relations to the others. The names open onto the work. The account of each is the one given on its own card, linked below it; the portraits are the January 2027 photo-realistic series, held in <a href="/datasets/heteronyms/portraits/2027-01/README.md">the heteronyms dataset</a>.</p>
{"".join(card(*x) for x in rows)}
<p>Elsewhere: <a href="/datasets/heteronyms/">the heteronyms dataset</a> · <a href="/where/">where they publish</a> · <a href="https://www.spxi.dev/who">Rex Fraction at spxi.dev</a>.</p>
<div class="footer"><strong>Alexanarch</strong> · Self-governing static archive<div style="color:var(--accent)">∮ = 1</div></div>
</div>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script src="https://www.themandalaoracle.com/embed/sigil.js" defer></script>
<script data-goatcounter="https://alexanarch.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body></html>
'''
(ROOT / "who").mkdir(exist_ok=True); (ROOT / "who/index.html").write_text(page, encoding="utf-8")
print(f"who/index.html: {len(rows)} positions, {len(page):,} bytes")
