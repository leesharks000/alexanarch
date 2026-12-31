#!/usr/bin/env python3
"""build_venue_catalogues.py — each journal's catalogue, generated from the registry (2026-12-31).

    python3 scripts/build_venue_catalogues.py            # every venue with a catalogue declared
    python3 scripts/build_venue_catalogues.py --venue tse

Why: the journals' charters and proposed inaugural issues say one thing and the journals' actual
publication says another. They publish by serial accretion, each work joining its journal at
deposit, and no page listed what each journal had published. A reader (ChatGPT, 2026-12-31, on
TSE) found the charter and a figure of 67 (the count of related captures on /where/, read as a
count of articles), said it could not enumerate the articles, and composed the journal's scope
from four examples. The catalogue is the enumeration, and it puts the declared scope beside what
the journal has published.

Reads: data/registry.json (membership: the journal field, joined on the venue's venue_string),
datasets/venues/records/<vid>.json (the venue record), datasets/venues/issues/<vid>-1.json (the
proposed issue), datasets/venues/readings/<vid>-scope-*.json (the latest declared-against-published
reading, when there is one). Writes: where/<vid>/index.html, data/api/venues/<vid>.json, and the
venue's plate on /where/ (count and catalogue link only). Nothing here is typed by hand: every count
is computed at build.
"""
import argparse, html, json, pathlib, re, sys, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
REG = ROOT / "data/registry.json"
VEN = ROOT / "datasets/venues"
BASE = "https://www.alexanarch.org"
CATALOGUED = ["grammata", "jcs", "mmrs", "nh2", "pjfs", "tsei", "tse", "cha"]   # pilot TSE (12:50); all (13:20, "lets run it")

e = lambda s: html.escape(str(s or ""), quote=True)


def style():
    s = (ROOT / "where/index.html").read_text()
    m = re.search(r"<style>.*?</style>", s, re.S)
    extra = ("\n<style>.cat-row{display:grid;grid-template-columns:92px 64px minmax(0,1fr);gap:2px 12px;"
             "padding:8px 2px;border-bottom:1px solid var(--umber-pale);align-items:baseline}"
             ".cat-row .d,.cat-row .n{font-family:var(--mono);font-size:11px;color:var(--t2)}"
             ".cat-row .v{grid-column:3;font-family:var(--mono);font-size:11px;color:var(--ash)}"
             ".rel{font-family:var(--mono);font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:var(--crimson)}"
             "table.scope{border-collapse:collapse;width:100%;font-size:14px}"
             "table.scope td,table.scope th{border-bottom:1px solid var(--umber-pale);padding:7px 6px;text-align:left;vertical-align:top}"
             "table.scope th{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--ash);font-weight:400}"
             "</style>")
    return (m.group(0) if m else "") + extra


def latest_reading(vid):
    rs = sorted(VEN.glob(f"readings/{vid}-scope-*.json"))
    return (json.loads(rs[-1].read_text()), rs[-1].relative_to(ROOT).as_posix()) if rs else (None, None)


def build(vid, deps):
    rec = json.loads((VEN / f"records/{vid}.json").read_text())
    issue_p = VEN / f"issues/{vid}-1.json"
    issue = json.loads(issue_p.read_text()) if issue_p.exists() else None
    works = [d for d in deps if d.get("journal") == rec["venue_string"]]
    secondary = [d for d in deps if d.get("journal_secondary") == rec["venue_string"] and d.get("status") != "WITHDRAWN"]
    live = [d for d in works if d.get("status") != "WITHDRAWN"]
    withdrawn = [d for d in works if d.get("status") == "WITHDRAWN"]
    by = {d["deposit_number"]: d for d in live}
    # versions of one work go together, under its newest member (version_series_id)
    series = {}
    for d in live:
        series.setdefault(d.get("version_series_id") or f"#{d['deposit_number']}", []).append(d)
    groups = []
    for k, ds in series.items():
        ds.sort(key=lambda d: (d.get("date") or "", d["deposit_number"]))
        head = next((d for d in reversed(ds) if d.get("status") == "ACTIVE"), ds[-1])
        groups.append((head, [d for d in ds if d is not head]))
    groups.sort(key=lambda g: (g[0].get("date") or "", g[0]["deposit_number"]), reverse=True)
    dates = sorted(d.get("date") for d in live if d.get("date"))
    charter = rec.get("charter") or {}
    pre = [d for d in live if charter.get("date") and (d.get("date") or "9") < charter["date"]]
    reading, reading_path = latest_reading(vid)
    today = datetime.date.today().isoformat()

    data = {"venue_id": vid, "venue": rec["canonical"], "venue_string": rec["venue_string"], "generated": today,
            "generated_by": "scripts/build_venue_catalogues.py — from data/registry.json; never typed",
            "catalogue": f"{BASE}/where/{vid}/", "charter": charter,
            "counts": {"works": len(groups), "records": len(live), "active": sum(d.get("status") == "ACTIVE" for d in live),
                       "superseded": sum(d.get("status") == "SUPERSEDED" for d in live), "withdrawn": len(withdrawn),
                       "dated_before_charter": len(pre)},
            "first": dates[0] if dates else None, "latest": dates[-1] if dates else None,
            "publication_model": "serial accretion: each work joins the journal at deposit (its record's journal field); works dated before the charter joined by the reading pass of 2026-08-15",
            "inaugural_issue": {"record": f"datasets/venues/issues/{vid}-1.json", "status": (issue or {}).get("status"),
                                "title": (issue or {}).get("title")} if issue else None,
            "scope_reading": reading_path,
            "hosted_at": rec.get("hosted_at", []),
            "works": [{"deposit": h["deposit_number"], "axn": h.get("axn"), "title": h["title"], "date": h.get("date"),
                       "creator": h.get("creator"), "status": h.get("status"), "record": f"{BASE}/s/records/{h['deposit_number']}/",
                       "earlier_versions": [o["deposit_number"] for o in older]} for h, older in groups],
            "withdrawn": [d["deposit_number"] for d in withdrawn],
            "also_published_here": [{"deposit": d["deposit_number"], "title": d["title"], "journal_of_record": d.get("journal"),
                                     "basis": (d.get("journal_secondary_basis") or {}).get("source")} for d in secondary]}
    out = ROOT / f"data/api/venues/{vid}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")

    ed = rec.get("editorial") or {}
    def rows():
        for h, older in groups:
            v = ("earlier versions: " + ", ".join(f'<a href="/s/records/{o["deposit_number"]}/">#{o["deposit_number"]}</a>' for o in older)) if older else ""
            st = "" if h.get("status") == "ACTIVE" else f' <span class="rel">{e(h.get("status"))}</span>'
            yield (f'<div class="cat-row"><span class="d">{e(h.get("date"))}</span><span class="n">#{h["deposit_number"]}</span>'
                   f'<span><a href="/s/records/{h["deposit_number"]}/">{e(h["title"])}</a>{st}<br>'
                   f'<span class="n">{e(h.get("creator"))} &middot; {e(h.get("axn"))}</span></span>'
                   + (f'<span class="v">{v}</span>' if v else "") + "</div>")
    scope_html = ""
    if reading:
        rk = reading["relation_key"]
        trs = "".join(f'<tr><td>{e(g["name"])}</td><td>{g["count"]}</td><td><span class="rel">{e(g["relation"])}</span><br>{e(rk[g["relation"]])}</td>'
                      f'<td>{", ".join(f"<a href=\"/s/records/{n}/\">#{n}</a>" for n in g["deposits"])}</td></tr>'
                      for g in reading["groups"])
        dec = reading["declared"]
        ch = dec["charter"]
        parts = [f'<h2 id="scope">Declared and published</h2>',
                 f'<p><b>The charter</b> (<a href="/s/records/{ch["deposit"]}/">#{ch["deposit"]}</a>, {e(ch.get("date"))}): {e(str(ch.get("scope") or "").rstrip("."))}. '
                 + (f'It excludes: {"; ".join(e(x) for x in ch["excluded"])}.' if ch.get("excluded") else "") + '</p>']
        for k in ("extension", "extension_2"):
            x = dec.get(k)
            if isinstance(x, dict):
                parts.append(f'<p><b>Extended</b> {e(x.get("date"))} by {e(x.get("by"))}: {e(str(x.get("scope") or "").rstrip("."))}.</p>')
        parts += [f'<p><b>Published</b>, read {e(reading["read"])}: {e(reading["_what"])}</p>',
                  f'<table class="scope"><tr><th>Group</th><th>Records</th><th>Against the declared scope</th><th>The records</th></tr>{trs}</table>']
        parts += [f"<p>{e(n)}</p>" for n in reading.get("notes", [])]
        parts += [f'<p><b>Ruled</b> {e(x["date"])}: {e(x["what"])}</p>' for x in reading.get("rulings", [])]
        parts.append(f'<p>The reading as data: <a href="/{reading_path}">{e(reading_path)}</a>.</p>')
        scope_html = "".join(parts)
    lf = rec.get("linked_from") or {}
    linked = "".join(f'<div class="ecorow"><span class="name"><a href="https://www.{e(x["site"]) if not x["site"].endswith("vercel.app") else e(x["site"])}/">{e(x["site"])}</a></span><span class="what">links {x["works_linked"]} of its works</span></div>'
                     for x in lf.get("sites", []))
    hosted = "".join(f'<div class="ecorow"><span class="name"><a href="{e(h["url"])}">{e(h["site"])}</a></span><span class="what">{e(h["carries"])}</span></div>'
                     for h in rec.get("hosted_at", []))
    if issue and issue.get("status") == "PUBLISHED":
        dep = issue.get("deposit")
        issue_html = (f'<p>Its inaugural issue, <i>{e(issue["title"])}</i>, was published ({e(issue.get("date"))}'
                      + (f', <a href="/s/records/{dep}/">#{dep}</a>' if dep else "") + f'). After it the journal went on by serial accretion. '
                      f'<a href="/datasets/venues/issues/{vid}-1.json">The issue record</a>.</p>')
    elif issue:
        issue_html = (f'<p>An inaugural issue, <i>{e(issue["title"])}</i>, was proposed on {e(issue.get("written"))} as an ordered selection of '
                      f'{len(issue.get("contents", []))} works. Its status: <b>{e(issue.get("status"))}</b>. '
                      f'{e(issue.get("status_note") or "")} <a href="/datasets/venues/issues/{vid}-1.json">The issue record</a>.</p>')
    else:
        issue_html = ""
    page = f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{e(rec['canonical'])} — the catalogue — Alexanarch</title>
<link rel="canonical" href="{BASE}/where/{vid}/">
<meta name="description" content="Every work published in {e(rec['canonical'])}: {len(groups)} works ({len(live)} records), {e(data['first'])} to {e(data['latest'])}, with the charter's declared scope set against what the journal has published.">
<link rel="alternate" type="application/json" href="/data/api/venues/{vid}.json">
{style()}
</head><body>
<p><a href="/where/#{vid}">&larr; Where: the journals</a></p>
<h1>{e(rec['canonical'])}</h1>
<div class="plate-sub">{e(rec.get('abbrev'))} &middot; {e(rec.get('imprint'))} &middot; the catalogue</div>
<p class="overview"><b>{len(groups)} works</b> ({len(live)} records, counting each version), published {e(data['first'])} to {e(data['latest'])}. Generated from the registry on {today}.</p>
<p>Duoviri: {", ".join(e(x) for x in ed.get("duoviri", []))}. Board: {"; ".join(e(x) for x in ed.get("board", [])) or "none"}. Emeritus: {"; ".join(e(x) for x in ed.get("emeritus", [])) or "none"}.</p>
<h2 id="model">How this journal publishes</h2>
<p>{"The province holds" if rec.get("class") == "province" else "The journal publishes"} by serial accretion. Each work joins at deposit, recorded in the work's own record. This is the model the archive declared for its journals before any issue was proposed: the distributed journal has "no issue boundary", and a record carrying the journal's name is an item of the journal (<a href="/s/records/57/">#57</a>, the call for papers of 11 April 2026, and <a href="/s/records/189/">#189</a>, the press layer of 11 June 2026, which adds that "the metadata operation is the publication event" and that a press "may assemble its back-catalog from work already on the public record"). {len(pre)} of its records are dated before its charter of {e(charter.get('date'))}; they joined by the reading pass of 15 August 2026.</p>
{issue_html}
<p>The charter (<a href="/s/records/{e(charter.get('deposit'))}/">#{e(charter.get('deposit'))}</a>) stands as deposited; how it stands against this practice is noted below its text.</p>
{scope_html}
<h2 id="hosted">Where the work is also held</h2>
<div class="eco">{hosted or '<div class="ecorow"><span class="what">Held at Alexanarch; no site of the fleet is recorded as carrying its works.</span></div>'}</div>
{f'<h2 id="linked">Where it is linked</h2><p>Sites of the fleet whose pages link its works (observed {e(lf.get("observed"))}).</p><div class="eco">{linked}</div>' if linked else ""}
{("<h2 id=\"secondary\">Also published here</h2><p>Works this journal published that now have another journal of record.</p>" + "".join(f'<div class="cat-row"><span class="d">{e(d.get("date"))}</span><span class="n">#{d["deposit_number"]}</span><span><a href="/s/records/{d["deposit_number"]}/">{e(d["title"])}</a><br><span class="n">journal of record: {e(d.get("journal"))} &middot; {e((d.get("journal_secondary_basis") or {}).get("source"))}</span></span></div>' for d in secondary)) if secondary else ""}
<h2 id="catalogue">The catalogue</h2>
<p>Newest first. Versions of one work are listed under the current one.{f" {len(withdrawn)} withdrawn position(s) are counted and not listed." if withdrawn else ""}</p>
{''.join(rows())}
<h2>Elsewhere</h2>
<p><a href="/data/api/venues/{vid}.json">This catalogue as data</a> &middot; <a href="/s/browse/venue/{re.sub(r'[^a-z0-9]+', '-', rec['venue_string'].lower()).strip('-')}/">the same works in the browse, by venue, with abstracts</a> &middot; <a href="/datasets/venues/records/{vid}.json">the venue record</a> &middot; <a href="/where/#{vid}">the journal on /where/</a></p>
</body></html>
"""
    pg = ROOT / f"where/{vid}/index.html"
    pg.parent.mkdir(parents=True, exist_ok=True)
    pg.write_text(page)

    # /where/: the plate's count, computed; and a catalogue link beside the charter row
    w = ROOT / "where/index.html"; s = w.read_text()
    i = s.find(f'<section class="plate" id="{vid}">'); j = s.find("</section>", i)
    if i >= 0:
        sec = s[i:j]
        sec = re.sub(r'<span class="plate-state">\d+ deposits</span>', f'<span class="plate-state">{len(groups)} works</span>', sec, count=1)
        link = (f'<div class="ecorow" data-catalogue="{vid}"><span class="name"><a href="/where/{vid}/">The catalogue</a></span>'
                f'<span class="what"><b>{len(groups)} works, {e(data["first"])} to {e(data["latest"])}</b><br>Every work the journal has published, and its charter set against them.</span></div>')
        sec = re.sub(r'<div class="ecorow" data-catalogue="[^"]+">.*?</span></div>', '', sec, flags=re.S)
        sec = sec.replace('<div class="eco">', '<div class="eco">' + link, 1)
        s = s[:i] + sec + s[j:]
        w.write_text(s)
    print(f"  {vid}: {len(groups)} works ({len(live)} records, {len(withdrawn)} withdrawn) → where/{vid}/, data/api/venues/{vid}.json")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--venue", action="append")
    a = ap.parse_args()
    deps = json.loads(REG.read_text())["deposits"]
    for vid in (a.venue or CATALOGUED):
        build(vid, deps)
    return 0


if __name__ == "__main__":
    sys.exit(main())
