#!/usr/bin/env python3
"""scan_fleet_links.py — which fleet pages already link which archive records and captures.

The fleet's sites live in their own repositories, so no build inside alexanarch can see them. This scan
is run in a working session that has the fleet checked out, and writes what it saw, with the date, to
data/api/fleet-record-links.json. build_capture_routes.py reads that file; it never scans.

For each repository given, the site's host is read from the canonical link of its index.html and
checked against data/fleet-domains.json. Every HTML page is read for links to
alexanarch.org/s/records/<n>/ and alexanarch.org/captures/<slug>/, and each link is recorded with the
page that carries it.

    python3 scripts/scan_fleet_links.py /path/to/repo [/path/to/repo ...]
"""
import json, re, sys, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data/api/fleet-record-links.json"
SKIP = {".git", "node_modules", ".vercel", "dist"}
REC = re.compile(r"alexanarch\.org/s/records/(\d+)")
CAP = re.compile(r"alexanarch\.org/captures/([a-z0-9][a-z0-9-]+)/?")
CANON = re.compile(r'<link[^>]+rel="canonical"[^>]+href="https?://(?:www\.)?([^/"]+)', re.I)
CANON2 = re.compile(r'<link[^>]+href="https?://(?:www\.)?([^/"]+)[^"]*"[^>]+rel="canonical"', re.I)


OVERRIDES = json.loads((ROOT / "data/fleet-repos.json").read_text())["repos"] if (ROOT / "data/fleet-repos.json").exists() else {}


def host_of(repo, domains):
    if repo.name in OVERRIDES:      # observed project-to-domain facts, data/fleet-repos.json
        return OVERRIDES[repo.name]["site"]
    idx = repo / "index.html"
    if idx.exists():
        t = idx.read_text(errors="replace")
        m = CANON.search(t) or CANON2.search(t)
        if m and m.group(1) in domains:
            return m.group(1)
    # A repository whose index names another host (or none): match its name to a fleet domain,
    # dots and dashes set aside (metadatapacket-dev -> metadatapacket.dev). A name that matches
    # no domain is reported, not guessed.
    key = repo.name.replace("-", "").replace(".", "").lower()
    hits = [d for d in domains if d.replace(".", "").replace("-", "").lower() in (key, "the" + key)]
    return hits[0] if len(hits) == 1 else None


def page_path(repo, f):
    rel = f.relative_to(repo).as_posix()
    rel = re.sub(r"(^|/)index\.html$", r"\1", rel)
    rel = re.sub(r"\.html$", "", rel)
    return "/" + rel


def main(paths):
    domains = {d["domain"] for d in json.loads((ROOT / "data/fleet-domains.json").read_text())["domains"]}
    sites, unknown = {}, []
    for p in paths:
        repo = pathlib.Path(p).resolve()
        host = host_of(repo, domains)
        if not host:
            if not (repo.name in OVERRIDES and OVERRIDES[repo.name]["site"] is None):
                unknown.append(str(repo.name))
            continue
        rec, cap = {}, {}
        for f in repo.rglob("*.html"):
            if any(x in SKIP for x in f.relative_to(repo).parts):
                continue
            t = f.read_text(errors="replace")
            pg = page_path(repo, f)
            for n in set(REC.findall(t)):
                rec.setdefault(int(n), []).append(pg)
            for s in set(CAP.findall(t)):
                cap.setdefault(s, []).append(pg)
        sites[host] = {
            "repo": repo.name,
            "records": {str(k): sorted(v) for k, v in sorted(rec.items())},
            "captures": {k: sorted(v) for k, v in sorted(cap.items())},
        }
    out = {
        "_what": "Fleet pages that link archive records and capture pages, read from each site's repository. "
                 "Observed, not inferred; rebuilt by scripts/scan_fleet_links.py in a session holding the fleet.",
        "observed": datetime.date.today().isoformat(),
        "sites": dict(sorted(sites.items())),
        "repos_without_a_fleet_host": sorted(unknown),
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"{len(sites)} sites scanned → {OUT.relative_to(ROOT)}"
          + (f"; no fleet host for: {', '.join(unknown)}" if unknown else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
