#!/usr/bin/env python3
"""build_capture_routes.py — where in the fleet each capture could, or already does, stand.

Operator, 2026-12-31: "really for most captures there is somewhere in the fleet where they could or
should be productively linked"; the listing "should be a data operation, or at least a tag on intake
for potential existing capture surfaces." This is that operation. It writes candidates; it changes no
site. A site takes a capture onto a page only at the operator's ruling, as fleet-placements.json does
for deposits.

A capture's routes are joined from what the archive already records, in this order:
  linked        a fleet page already links the capture page (data/api/fleet-record-links.json)
  appeared_in   the site's own page was a source card in the composition (data/capture-joins.json, relation
                appeared_in surface:<domain>, confirmed or candidate as that join holds it)
  domain        a related deposit is the canonical object of a fleet domain (data/fleet-domains.json)
  venue         a related deposit's journal has work hosted on a fleet site (datasets/venues/records,
                hosted_at)
  record_host   a fleet page already links a related deposit (fleet-record-links.json)
A fleet page that links many records or many captures is a listing (a catalogue, a gallery, a mirror),
not a topical home: a page linking more than LISTING records, or more than LISTING captures, is counted
once as `listed` and does not make a route. The threshold is a stated parameter, not a finding.
A capture's related deposits are its `related_deposits` (resolved from its source cards by
capture_deposit_links.py, plus those declared by hand). Each route names its basis and the deposits that
carry it. Nothing is ranked away: a capture with four candidate sites lists four.

This file does not render. The projection path is the one build_capture_joins.py already serves:
data/surface-joins/<domain>.json within the decisions file's render_scope, rendered on a site by a block
like spxi-dev's scripts/surface_join_block.py. A route here is what that path could widen to.

Each route also carries `strength`, the strongest basis it has (linked > domain > appeared_in > venue >
record_host), and routes are listed strongest first. `primary` routes are those with a domain,
appeared_in or venue basis: the site is the work's own surface, was itself the source, or hosts the
work's journal. record_host alone means only that some page of the site links a related work.

Run as part of the seat postflight (ROUTE), so every capture seated is tagged with its candidate
surfaces at intake; or by hand: python3 scripts/build_capture_routes.py
"""
import json, glob, pathlib, datetime, collections

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data/api/capture-fleet-routes.json"
LISTING = 40


def load(p, default=None):
    p = ROOT / p
    return json.loads(p.read_text()) if p.exists() else default


def main():
    caps = load("data/EA-WG-CAPTURES-01.json")["entries"]
    reg = {d["deposit_number"]: d for d in load("data/registry.json")["deposits"]}
    domains = load("data/fleet-domains.json")["domains"]
    by_object = collections.defaultdict(list)
    for d in domains:
        if d.get("canonical_deposit"):
            by_object[int(d["canonical_deposit"])].append(d["domain"])
    venue_hosts = collections.defaultdict(list)
    for f in glob.glob(str(ROOT / "datasets/venues/records/*.json")):
        v = json.loads(open(f).read())
        for h in v.get("hosted_at") or []:
            venue_hosts[v["venue_string"]].append({"site": h["site"], "url": h.get("url")})
    links = load("data/api/fleet-record-links.json", {"sites": {}, "observed": None})
    rec_sites = collections.defaultdict(dict)   # deposit -> site -> topical pages
    cap_sites = collections.defaultdict(dict)   # slug -> site -> topical pages
    listed = collections.defaultdict(set)       # slug -> sites whose listing pages carry it
    listing_pages = {}
    for site, s in links["sites"].items():
        rc, cc = collections.Counter(), collections.Counter()
        for pages in s["records"].values():
            rc.update(pages)
        for pages in s["captures"].values():
            cc.update(pages)
        big = {pg for pg, k in rc.items() if k > LISTING} | {pg for pg, k in cc.items() if k > LISTING}
        listing_pages[site] = sorted(big)
        for n, pages in s["records"].items():
            keep = [pg for pg in pages if pg not in big]
            if keep:
                rec_sites[int(n)][site] = keep
        for slug, pages in s["captures"].items():
            keep = [pg for pg in pages if pg not in big]
            if keep:
                cap_sites[slug][site] = keep
            if len(keep) < len(pages):
                listed[slug].add(site)

    appeared = collections.defaultdict(dict)   # slug -> domain -> state
    J = load("data/capture-joins.json", {"relations": []})
    for r in J["relations"]:
        o = r.get("object", "")
        if r.get("verb") == "appeared_in" and o.startswith("surface:") and r.get("state") in ("confirmed", "candidate"):
            dom = o.split(":", 1)[1]
            if dom == "alexanarch.org":
                continue
            prev = appeared[r["entry"]].get(dom)
            if prev != "confirmed":
                appeared[r["entry"]][dom] = r["state"]
    rows, per_site = [], collections.defaultdict(lambda: collections.Counter())
    for e in caps:
        slug = e["slug"]
        deps = sorted({int(x) for x in (e.get("related_deposits") or []) if str(x).isdigit()})
        routes = {}

        def add(site, basis, deposit=None, page=None):
            r = routes.setdefault(site, {"site": site, "status": "candidate", "bases": {}, "pages": set()})
            b = r["bases"].setdefault(basis, set())
            if deposit is not None:
                b.add(deposit)
            if page:
                r["pages"].add(page)

        for site, pages in cap_sites.get(slug, {}).items():
            add(site, "linked")
            routes[site]["status"] = "linked"
            for pg in pages:
                routes[site]["pages"].add(pg)
        for site, state in appeared.get(slug, {}).items():
            add(site, "appeared_in" if state == "confirmed" else "appeared_in_candidate")
        for n in deps:
            for site in by_object.get(n, []):
                add(site, "domain", n)
            j = (reg.get(n) or {}).get("journal")
            for h in venue_hosts.get(j, []):
                add(h["site"], "venue", n, h.get("url"))
            for site, pages in rec_sites.get(n, {}).items():
                add(site, "record_host", n, pages[0] if len(pages) == 1 else None)
        ORDER = ["linked", "domain", "appeared_in", "appeared_in_candidate", "venue", "record_host"]
        out = []
        for site, r in sorted(routes.items(), key=lambda kv: (min(ORDER.index(b) for b in kv[1]["bases"]) if kv[1]["bases"] else 0, kv[0])):
            st = "linked" if r["status"] == "linked" else min(r["bases"], key=ORDER.index)
            out.append({"site": site, "status": r["status"], "strength": st,
                        "primary": bool(set(r["bases"]) & {"domain", "appeared_in", "venue"}),
                        "bases": {k: sorted(v) for k, v in r["bases"].items()},
                        "pages": sorted(r["pages"])})
            for k in r["bases"]:
                per_site[site][k] += 1
            per_site[site][r["status"]] += 1
        rows.append({"slug": slug, "q": e.get("q"), "related_deposits": deps,
                     "listed_on": sorted(listed.get(slug, ())), "routes": out})

    routed = sum(1 for r in rows if r["routes"])
    data = {
        "_what": "Candidate fleet surfaces for every capture in the registry, joined from recorded relations; "
                 "a candidate is not a placement. Bases: linked, domain, venue, record_host (see the script).",
        "built": datetime.date.today().isoformat(),
        "fleet_links_observed": links.get("observed"),
        "listing_threshold": LISTING,
        "listing_pages": {k: v for k, v in sorted(listing_pages.items()) if v},
        "counts": {"captures": len(rows), "with_a_candidate_site": routed,
                   "with_a_primary_site": sum(1 for r in rows if any(x["primary"] for x in r["routes"])),
                   "linked_on_a_topical_page": sum(1 for r in rows if any(x["status"] == "linked" for x in r["routes"])),
                   "listed_only": sum(1 for r in rows if r["listed_on"] and not any(x["status"] == "linked" for x in r["routes"]))},
        "per_site": {s: dict(c) for s, c in sorted(per_site.items(), key=lambda x: -x[1]["candidate"] - x[1]["linked"])},
        "captures": rows,
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(f"routes: {routed} of {len(rows)} captures have a candidate fleet site → {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
