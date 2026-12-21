#!/usr/bin/env python3
"""build_relations_search.py — the relations search: one index over every kind of object the archive holds,
with the edges between them, so a single query can return its hits arranged by relation.

WHY (2026-12-21). Lee Sharks: "a single search bar, but linked to every item in the archive - sites, documents,
pages, datasets, captures, semantic addresses.... except when they come back the different kinds of things are
hierarchically arranged in relation to each other - a *relations* search". An experiment: nothing here is a deposit.

The index builds nothing new about the archive. Every node and every edge is read from a file the archive already
keeps, and each edge carries its basis (the file it came from, and the method where the file records one), so the
page can show what a nesting stands on. Hard and soft links are both kept and weighted differently, per the rule
for exploratory mapping (gather all links, weight them differently). Weights: 1 hard or declared; 0.5–0.6 soft (title,
keyword or body match; a derived room seat), drawn dashed; 0.45 authorship and 0.3 the archive holding a record, which are
real relations but never act as a container unless the query names them.

Reads: data/registry.json, data/axn-central-registry.json, data/axn-relations.json, data/citation-graph.json,
data/capture-deposit-links.json, data/EA-WG-CAPTURES-01.json, data/hexagon-seats.json, data/fleet-domains.json,
data/fleet-placements.json, datasets/catalog.json.
Writes: search/relations/data/nodes.json, search/relations/data/edges.json (compact; regenerated whole each run).
"""
import json, re, hashlib, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "search" / "relations" / "data"
SITE = "https://www.alexanarch.org"

def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))

def clip(s, n):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"

# Kinds, in the order that decides placement when the edges leave it open: what holds sits above what it holds,
# and reception (addresses, then the captures and panels observed at them) sits below what is read.
KINDS = ["site", "room", "author", "record", "composition", "page", "dataset", "address", "capture", "panel"]

nodes = {}   # id -> [kind, title, url, text]
edges = {}   # (a, b, verb) -> [a, b, verb, basis, weight]

def node(nid, kind, title, url, text=""):
    if nid not in nodes:
        nodes[nid] = [kind, clip(title, 220), url, clip(text, 420)]
    return nid

def edge(a, b, verb, basis, w=1.0):
    if a not in nodes or b not in nodes or a == b:
        return
    k = (a, b, verb)
    if k not in edges or edges[k][4] < w:
        edges[k] = [a, b, verb, basis, w]

# --- records (deposits) -------------------------------------------------------------------------------------
reg = load("data/registry.json")["deposits"]
hex2rec = {}
for d in reg:
    n = int(d["deposit_number"])
    nid = f"r{n}"
    kw = "; ".join(d.get("keywords") or [])[:300]
    node(nid, "record", f"#{n} {d.get('title','')}", f"{SITE}/s/records/{n}/",
         f"{d.get('creator','')} · {d.get('date','')} · {d.get('content_type','')} · {d.get('description','')} {kw}")
    if d.get("hex"):
        hex2rec[d["hex"].upper()] = nid

# authors (creators, heteronyms included, as the registry names them)
for d in reg:
    for c in re.split(r";\s*", d.get("creator") or ""):
        c = c.strip()
        if not c:
            continue
        m = re.fullmatch(r"([^,]+),\s*([^,]+)", c)   # the registry writes some names "Last, First"
        if m:
            c = f"{m.group(2).strip()} {m.group(1).strip()}"
        aid = "a:" + hashlib.sha1(c.encode()).hexdigest()[:10]
        node(aid, "author", c, f"{SITE}/search/?q=" + re.sub(r"\s+", "+", c), "author")
        # authorship is a relation, not containment: weighted so an author holds records only when the author is searched for
        edge(aid, f"r{int(d['deposit_number'])}", "author of", "data/registry.json (creator)", 0.45)

# record ↔ record: related_deposits (the record's own declared relations)
for d in reg:
    a = f"r{int(d['deposit_number'])}"
    for rd in d.get("related_deposits") or []:
        if not isinstance(rd, dict):
            rd = {"deposit": rd}
        try:
            b = f"r{int(rd.get('deposit'))}"
        except (TypeError, ValueError):
            continue
        edge(a, b, clip(rd.get("relation") or "related", 80), "data/registry.json (related_deposits)", 1.0)

# record → record: the citation graph
for e in load("data/citation-graph.json").get("edges", []):
    try:
        edge(f"r{int(e['source_deposit'])}", f"r{int(e['target_deposit'])}", "cites",
             f"data/citation-graph.json ({e.get('via','')})", 1.0)
    except (KeyError, TypeError, ValueError):
        pass

# --- central AXN positions: compositions, releases (datasets), panels; captures are mapped below ---------------
P = load("data/axn-central-registry.json")["positions"]
hex2node = dict(hex2rec)
for h, v in P.items():
    src = v.get("source")
    H = h.upper()
    if src == "non-entry":
        ent = v.get("entity") or H
        nid = node(f"n:{ent}", "composition", f"{ent.replace('-', ' ')} (composition {v.get('axn','')})",
                   SITE + (v.get("record") or ""), f"negative of the negative · {ent}")
        hex2node[H] = nid
    elif src == "release":
        nid = node(f"d:{v.get('object') or H}", "dataset", f"{v.get('name') or v.get('object')} (dataset release)",
                   v.get("record") or "", f"release {v.get('kind','')} {v.get('object','')}")
        hex2node[H] = nid
    elif src == "non-register":
        ent = v.get("entity") or ""
        nid = node(f"p:{H}", "panel", f"panel: {v.get('q','')}", v.get("record") or "", f"panel {v.get('q','')} {ent}")
        hex2node[H] = nid
        if ent and f"n:{ent}" in nodes:
            edge(f"n:{ent}", nid, "observed by panel", "data/axn-central-registry.json (non-register)", 1.0)

# --- datasets from the catalogue ----------------------------------------------------------------------------
for e in load("datasets/catalog.json").get("entries", []):
    slug = e.get("slug")
    if not slug:
        continue
    url = f"https://huggingface.co/datasets/{e['hub_repo']}" if e.get("hub_repo") else f"{SITE}/datasets/{slug}/"
    nid = node(f"d:{slug}", "dataset", slug.replace("-", " "), url,
               f"{e.get('dataset_class','')} · {e.get('source_path','')} · {e.get('status','')}")
    if e.get("parent_body") and f"d:{e['parent_body']}" in nodes:
        edge(f"d:{e['parent_body']}", nid, "contains", "datasets/catalog.json (parent_body)", 1.0)

# --- rooms --------------------------------------------------------------------------------------------------
hs = load("data/hexagon-seats.json")
for rid, r in hs["rooms"].items():
    node(f"room:{rid}", "room", r.get("name") or rid, r.get("url") or "", f"{r.get('hex_address','')} {r.get('desc','')}")
for key, s in hs["seats"].items():
    # the seats file is keyed by deposit number; its "hex" field is the record's position
    rec = f"r{int(key)}" if str(key).isdigit() and f"r{int(key)}" in nodes else hex2rec.get(str(s.get("hex", "")).upper())
    if not rec:
        continue
    for rid in s.get("rooms") or []:
        role = (s.get("roles") or {}).get(rid) or "seated"
        w = 1.0 if s.get("assignment") == "declared" else 0.6
        edge(f"room:{rid}", rec, role, f"data/hexagon-seats.json ({s.get('assignment','')})", w)

# --- sites and the pages placed on them ---------------------------------------------------------------------
for dmn in load("data/fleet-domains.json").get("domains", []):
    sid = node(f"s:{dmn['domain']}", "site", dmn["domain"], "https://" + dmn["domain"], dmn.get("object") or "")
    if dmn.get("canonical_deposit"):
        edge(sid, f"r{int(dmn['canonical_deposit'])}", "canonical object", "data/fleet-domains.json", 1.0)
for pl in load("data/fleet-placements.json").get("placements", []):
    rec = f"r{int(pl['deposit_number'])}"
    for sf in pl.get("surfaces") or []:
        sname = sf.get("surface") or ""
        if not re.fullmatch(r"[a-z0-9.-]+\.[a-z]{2,}", sname):   # "*" and other non-domain markers are not sites
            continue
        sid = node(f"s:{sname}", "site", sname, "https://" + sname, "")
        pid = node(f"pg:{sname}:{pl['deposit_number']}", "page",
                   f"{pl.get('short','')} — on {sname} ({sf.get('form','')})", "https://" + sname, sf.get("note") or "")
        edge(sid, pid, "carries", "data/fleet-placements.json", 1.0)
        edge(pid, rec, "places", "data/fleet-placements.json", 1.0)
# a room lives on the site its page is on
for nid, nd in list(nodes.items()):
    if nd[0] == "room" and nd[2]:
        host = re.sub(r"^https?://(www\.)?", "", nd[2]).split("/")[0]
        if f"s:{host}" in nodes:
            edge(f"s:{host}", nid, "hosts room", "data/hexagon-seats.json (room url)", 1.0)
# alexanarch itself holds every record
if "s:alexanarch.org" in nodes:
    for nid, nd in list(nodes.items()):
        if nd[0] == "record":
            edge("s:alexanarch.org", nid, "holds", "data/registry.json", 0.3)

# --- captures and their semantic addresses ------------------------------------------------------------------
caps = load("data/EA-WG-CAPTURES-01.json")["entries"]
# The registry's entries are addresses (a query as issued, on a surface); each holds its observations, the captures.
for c in caps:
    slug = c.get("slug")
    if not slug:
        continue
    aid = node(f"ad:{c.get('addr_id') or slug}", "address", f"«{c.get('q','')}» on {c.get('surface','')}",
               f"{SITE}/captures/{slug}/", f"semantic address {c.get('addr_id','')} · {c.get('series','')}")
    obs = c.get("observations") or [c]
    for o in obs:
        os_ = o.get("slug") or slug
        page = os_ if (ROOT / "captures" / os_ / "index.html").exists() else slug
        cid = node(f"c:{os_}", "capture", f"«{c.get('q','')}» — {o.get('surface') or c.get('surface','')} {o.get('date','')}",
                   f"{SITE}/captures/{page}/", o.get("d") or c.get("d") or "")
        edge(aid, cid, "observed at", "data/EA-WG-CAPTURES-01.json (observations)", 1.0)
        for ci in o.get("cite_list") or []:
            m = re.search(r"/s/records/(\d+)/", ci.get("url") or "")
            if m:
                edge(f"r{int(m.group(1))}", cid, "cited in", "data/EA-WG-CAPTURES-01.json (cite_list)", 1.0)
# capture → record links with their method (hard/soft)
for slug, L in load("data/capture-deposit-links.json").get("links", {}).items():
    for dd in L.get("deposits") or []:
        meth = dd.get("method") or ""
        w = 1.0 if meth.startswith("hard") else 0.5
        edge(f"r{int(dd['deposit_number'])}", f"c:{slug}", "read in", f"data/capture-deposit-links.json ({meth})", w)
# capture AXNs, so the typed relations can reach them
for h, v in P.items():
    if v.get("source") == "capture":
        m = re.search(r"/captures/([^/]+)/", v.get("record") or "")
        if m and f"c:{m.group(1)}" in nodes:
            hex2node[h.upper()] = f"c:{m.group(1)}"

# --- typed relations in the AXN space -----------------------------------------------------------------------
def by_axn(s):
    m = re.match(r"AXN:([0-9A-Fa-f]{4})", s or "")
    return hex2node.get(m.group(1).upper()) if m else None
for rel in load("data/axn-relations.json").get("relations", []):
    a, b = by_axn(rel.get("subject")), by_axn(rel.get("object"))
    if a and b:
        edge(a, b, rel.get("verb", "relates"), clip(rel.get("source", "data/axn-relations.json"), 90), 1.0)

# --- names withdrawn under notice stay out of this surface too ----------------------------------------------
_NH = {"1b9b809744fc32002a4675d1452353d113f85fd93d171e3b3c1e5e5dc8542bf1", "252b2ffc4312eebda88f22422364644a2270f4e69cfa606bd54e03daa6872048",
       "5b3c86306c34a84375ff30a5834085d235e678f63dab9700d1e2c34faf27759f", "b3da2a09325e6a1de86bf20dacde1c9808d15b1e970fd1b1bdea26dfc7225a80"}
def _named(t):
    return any(hashlib.sha256(w.encode()).hexdigest() in _NH for w in re.findall(r"[^\W\d_]+", t.lower()))
drop = {nid for nid, nd in nodes.items() if _named(" ".join(nd[1:]))}
for nid in drop:
    nodes.pop(nid)
edges = {k: v for k, v in edges.items() if v[0] in nodes and v[1] in nodes}

# --- emit (compact: ids become integers) --------------------------------------------------------------------
ids = sorted(nodes, key=lambda i: (KINDS.index(nodes[i][0]), i))
ix = {i: n for n, i in enumerate(ids)}
bases = sorted({e[3] for e in edges.values()})
bx = {b: n for n, b in enumerate(bases)}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "nodes.json").write_text(json.dumps({"kinds": KINDS, "nodes": [[KINDS.index(nodes[i][0])] + nodes[i][1:] for i in ids]},
                                           ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
(OUT / "edges.json").write_text(json.dumps({"bases": bases, "edges": [[ix[a], ix[b], v, bx[s], w] for a, b, v, s, w in edges.values()]},
                                           ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
cnt = collections.Counter(nodes[i][0] for i in ids)
print("nodes", len(ids), dict(cnt), "| edges", len(edges), "| bases", len(bases), "| withheld", len(drop))
