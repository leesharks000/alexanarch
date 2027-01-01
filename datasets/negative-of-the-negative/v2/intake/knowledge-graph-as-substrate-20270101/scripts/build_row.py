"""Build the /non row knowledge-graph-as-substrate (2027-01-01) from claims.py, compose.py and frame.py: T's file, the
two ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Adapted from intake/operational-semiotics-20270101/scripts/build_row.py (no corrective exhibit at this row).
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "knowledge-graph-as-substrate"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INR = IN
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
cap_url = lambda s: f"https://www.alexanarch.org/captures/{s}/"
rec_url = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
fails = []
def sha(b): return hashlib.sha256(b).hexdigest()
WRE = r"[A-Za-z0-9'’-]+"
def wc(t): return len(re.findall(WRE, t))

eT = entry(SLUG_T)
cap_slugs = list(dict.fromkeys(c[1] for c in CAP))
def cap_url_of(slug):
    e = entry(slug)
    return e.get("cite") or cap_url(slug)

# ---------------- T: the registry's transcript string, byte for byte ----------------
T_STR = eT["transcript"]
t_bytes = T_STR.encode("utf-8")
(INTAKE / f"T1-{SLUG_T}.txt").write_bytes(t_bytes)
t_sha = sha(t_bytes)
T_body = "\n".join(l for l in T_STR.split("\n", 1)[1].split("\n") if not l.startswith("[chip:"))
t_words = wc(T_body)
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
CHIP_SRC = {1: "B1", 2: "B2", 3: "B3", 4: "B4"}
card_rail = [{"n": c["n"], "site": c["site"], "title": c["title"], "snip": c["snip"], "rel": c.get("rel"), "note": c.get("note"),
              "field_source": CHIP_SRC[c["n"]]} for c in eT["cite_list"]]
ORG = eT["organic_results"]
RANKED = {"B1": 2, "B4": 3}

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role) in SOURCES:
    fl = {f: {"path": INR + "sources/" + f, "sha256": sha((INTAKE / "sources" / f).read_bytes())} for f in files}
    tried = []
    if sid in ("B2", "B3"):
        tried.append({"search": "WebSearch by the chip's site and sentence, 2027-01-01 (query in the source's kind)", "result": "the page found; taken as the chip's source, marked so"})
    for fid in fids:
        r = FR[fid]
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"],
                      "raw_sha256": r["raw_sha256"], "bytes": r["bytes"],
                      "result": ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 else
                                 f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route")})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "title_only": title_only, "url": (FR[fids[-1]]["url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "as": f"chip {sid[1:]}" + (f", ranked {RANKED[sid]}" if sid in RANKED else "")}] if pool == "B_D" else []),
           "names_operator": ("yes (the vendor's own page)" if pool == "B_D" else ("yes (Google, the operator of the instance)" if sid == "B6" else ("no" if files else "unread"))),
           "names_archive": ("no" if files else "unread")}
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    hay = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "offsets": {"chars": offsets(q, hay), "unit": "Unicode code points, [start, end) in the saved text"},
                         "checked_against": f"saved text of {s} under {INR}sources/ (whitespace-normalised; multi-part quotes joined by ' … ', each part checked)"}
field_claims["F39"]["marks"] = ["the quote ends at the wiki link '[[citation]]s' of the saved wikitext; the claim reads 'citations'"]
field_claims["F42"]["marks"] = ["the quote ends at the wiki link '[[search engine optimization]]' of the saved wikitext"]
field_claims["F20"]["marks"] = ["self-description: the vendor's own recommendation of its product"]
field_claims["F24"]["marks"] = ["contested in its source: the page reports two voices against its own superset claim"]
B_O = []
for o in ORG:
    isb = {2: "B1", 3: "B4"}.get(o["n"])
    B_O.append(dict(o, **{"id": f"O{o['n']}", "is": isb or "a ranked page of the field (a paper, a vendor or a product page); not the archive's or the entity's own",
                          "archive_or_own_site": False, "fetched": (f"{isb} (read in full, carried once, in B_D)" if isb else "not fetched (B_O: recorded; v0.11 §3.1 fetches only the archive's or the entity's own)")}))
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [o["id"] for o in B_O]}
IMGS = []
for im in IMAGES:
    fid = im["file_page_read"].rsplit(".", 1)[0]
    r = FR[fid]
    IMGS.append({k: v for k, v in im.items() if k != "file_page_read"})
    IMGS[-1]["ledger"] = {"file_page": im["page"], "read": r["at"], "http": r["http"], "agent": r["agent"], "raw_sha256": r["raw_sha256"],
                          "text": INR + "sources/" + im["file_page_read"], "text_sha256": r["files"][im["file_page_read"]],
                          "author_ok": found(im["author"], (INTAKE / "sources" / im["file_page_read"]).read_text(encoding="utf-8")),
                          "license_ok": found("CC0 1.0 Universal Public Domain Dedication", (INTAKE / "sources" / im["file_page_read"]).read_text(encoding="utf-8"))}
    if not (IMGS[-1]["ledger"]["author_ok"] and IMGS[-1]["ledger"]["license_ok"]): fails.append(("image", im["title"]))
img_refused = [{"page": FR[k]["url"], "http": FR[k]["http"], "result": FR[k]["kind"]} for k in FR if k.startswith("IMG") and FR[k]["http"] != 200]
FIELD_LEDGER = {
 "row": ROW, "address": "knowledge graph as substrate", "addresses": ["knowledge graph as substrate"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's four chips, each a site label without title or snippet; each chip's source found by its site and the sentence it stands beside: B1 DataWalk (the site's page ranked second beneath T), B2 Neo4j (found by search), B3 Sentra (found by search), B4 Atlan (the site's page ranked third beneath T); all four read in full. The '+N' sources behind the chips are not in the paste. B_R: Wikipedia's 'Knowledge graph' (B5, rendered; the wikitext request refused 429), Wikipedia's 'Knowledge Graph (Google)' (B6, wikitext), Wikidata Q33002955 (B7, refused 429). B_O: the six ordinary results beneath T, in order (field_by_origin.pool_ranked); results 2 and 3 are the sources of chips 1 and 4 and are carried once, in B_D; results 1, 4, 5 and 6 are a paper (arXiv), two vendors' product pages using the word 'substrate' (ContextOS, Synapt) and a paper (ScienceDirect); none is the archive's or the entity's own; People also ask, a Medium post and a Reddit thread interleaved in the paste are recorded in the registry's transcript_raw.",
 "lineage_note": "Lineages (§3.6): what it is; its lineage; the substrate for AI systems; governance; entity resolution and its limits; provenance; Google's Knowledge Graph. DataWalk's and Wikipedia's figures for Google's Knowledge Graph (F8, F37: 500 billion facts, 5 billion entities, May 2020) are one lineage, Wikipedia's the earlier source (Google's blog of 2020-05-20, cited there).",
 "images": IMGS, "images_refused": img_refused,
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools,
 "pool_ranked": B_O}

# ---------------- archive ledger ----------------
arch = []
for (aid, dep, locus, q, claim, kind, mod, strata, kern, lin) in ARCH:
    d = REGD[dep]; f = d["full_text_path"].lstrip("/")
    ok = found(strip_md(q), deposit_text(f))
    if not ok: fails.append(("archive", aid))
    creator = d.get("creator") or d.get("creators")
    if isinstance(creator, list): creator = "; ".join(c if isinstance(c, str) else c.get("name", "") for c in creator)
    arch.append({"id": aid, "dep": dep, "axn": d.get("axn"), "claim": claim, "kind": kind, "modality": mod, "strata": strata,
                 "locus": locus, "quote": q, "kernel": kern, "const": False, "lineage": lin, "date": d.get("date"),
                 "title": d.get("title"), "creator": creator, "file": f, "record": {"url": rec_url(dep), "label": f"#{dep}"},
                 "quote_ok": ok, "quote_check": "within the deposit text as loaded (whitespace-normalised; markdown emphasis stripped)",
                 "offsets": {"file": f, "chars": offsets(q, (ROOT / f).read_text(encoding="utf-8")), "unit": "Unicode code points, [start, end) in the raw file, one pair per quoted part"}})
def cap_off(slug, fld, q):
    e = entry(slug); m = re.match(r"(\w+)(?:\[(\d+)\])?", fld); v = e.get(m.group(1))
    if m.group(2) is not None: v = v[int(m.group(2))]
    return {"file": "data/EA-WG-CAPTURES-01.json", "field": f"{slug}.{fld}", "chars": offsets(q, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)),
            "unit": "Unicode code points, [start, end) within the field's string"}
for (cid, slug, fld, q, claim, kind, mod, kern, lin) in CAP:
    e = entry(slug)
    ok = found(q, entry_text(slug))
    if not ok: fails.append(("cap", cid))
    u = cap_url_of(slug)
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": u, "label": "CAP"}, "surface": {"url": u},
                 "claim": claim, "kind": kind, "modality": mod, "strata": ["D"], "locus": f"{slug}, {fld}", "quote": q,
                 "kernel": kern, "const": False, "lineage": lin, "date": e.get("date"),
                 "title": f"Capture Registry (EA-WG-CAPTURES-01), {slug} ({e.get('obs_id')}{', ' + e['axn'] if e.get('axn') else ''})",
                 "creator": "Lee Sharks (the registry)", "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": ok,
                 "quote_check": "within the entry's reading, analysis, findings, d and per_note as loaded (whitespace-normalised)",
                 "offsets": cap_off(slug, fld, q)})
AIDS = {c["id"]: c for c in arch}
off_missing = [c["id"] for c in arch if any(o is None for o in c["offsets"]["chars"])]
ids = set(field_claims) | set(AIDS)

# ---------------- KO and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = []
for i, (s, t, cl, links) in enumerate(KO):
    snt = {"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl}
    if links: snt["links"] = links
    ko.append(snt)
link_fail = [(s["n"], L["text"]) for s in ko for L in s.get("links", []) if L["text"] not in s["text"]]
fails += [("link span", x) for x in link_fail]
sections = [{"para": p, "head": SENSES[p], "form": FORMS.get(p, "prose")} for p in sorted({s["para"] for s in ko})]
kob = [{"n": i + 1, "para": s, "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO_B)]
ko_c = [c for s in ko for c in s["claims"]]
unknown = sorted((set(ko_c) | {c for s in kob for c in s["claims"]}) - ids)
not_in_ko = sorted(ids - set(ko_c))
kob_not_field = sorted({c for s in kob for c in s["claims"]} - set(field_claims))
fields_not_in_kob = sorted(set(field_claims) - {c for s in kob for c in s["claims"]})
senses = collections.OrderedDict((n, [s["n"] for s in ko if s["sense"] == n]) for n in SENSES)
def unquoted(t): return re.sub(r'"[^"]*"|“[^”]*”', '', t)
prose_flags = []
for tag, S_ in (("KO", ko), ("KO_B", kob)):
    for s in S_:
        u = unquoted(s["text"])
        for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b"):
            if re.search(pat, u, re.I): prose_flags.append((tag, s["n"], pat))
def sim(a, b): return difflib.SequenceMatcher(None, a, b).ratio()
best = [max(((sim(b["text"], k["text"]), k["n"]) for k in ko), key=lambda x: x[0]) for b in kob]
surv = [(i + 1, n) for i, (r, n) in enumerate(best) if r >= 0.95]
seq = "".join(typ(s["claims"]) for s in ko)
head = len(seq) - len(seq.lstrip("F")); tail = len(seq) - len(seq.rstrip("A"))
ko1_max = max(sim(ko[0]["text"], b["text"]) for b in kob)
opening_run = bool(surv) and surv[0] == (1, 1) and all(n == i for (i, n) in surv[:2])

def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids); p_missing = sorted(set(ko_c) - p_ids)
def mkP(p, extra):
    return {"title": "Knowledge graph as substrate", **extra, "lede": {"text": "A knowledge graph " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

# rail: one card per lineage (§5.2)
lin_claims = collections.OrderedDict()
for s in ko:
    for c in s["claims"]:
        lin = (AIDS[c]["lineage"] if c in AIDS else field_claims[c]["lineage"])
        if c not in lin_claims.setdefault(lin, []): lin_claims[lin].append(c)
FIELD_DATE = {"B1": "2026-06-01", "B2": "9999", "B3": "2026-07", "B4": "2026-07-24", "B5": "9999", "B6": "9999"}
def earliest(cl):
    deps = [(AIDS[c]["date"] or "9999", AIDS[c]["dep"]) for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"]
    fs = [field_claims[c]["source"] for c in cl if c in field_claims]
    if any(s in ("B5", "B6") for s in fs):  # the reference account carries the lineage's oldest dates (1972, 2012)
        return sorted(s for s in fs if s in ("B5", "B6"))[0]
    if deps and fs:
        d0 = min(deps)
        f0 = min(fs, key=lambda s: FIELD_DATE.get(s, "9999"))
        return f0 if FIELD_DATE.get(f0, "9999") < d0[0] else d0[1]
    if deps: return min(deps)[1]
    if fs: return fs[0]
    return "Capture Registry"
rail = [{"lineage": l, "claims": cl, "earliest": earliest(cl)} for l, cl in lin_claims.items()]
rail_B = [{"lineage": r["lineage"], "claims": [c for c in r["claims"] if c in field_claims], "earliest": field_claims[[c for c in r["claims"] if c in field_claims][0]]["source"]}
          for r in rail if any(c in field_claims for c in r["claims"])]
rail_c = {c for r in rail for c in r["claims"]}
kernels_off = sorted([k for k, c in field_claims.items() if c["kernel"] and k not in rail_c] + [c["id"] for c in arch if c["kernel"] and c["id"] not in rail_c])

# translation (every field claim exactly once)
tr_rows = []; seen = collections.Counter(); tbc = []
for (lin, fcs, acs, tr, st) in TRANSLATION:
    for f in fcs: seen[f] += 1
    rec = "; ".join(f"{f} ({field_claims[f]['source']}, {field_claims[f]['locus']}): \"{field_claims[f]['quote']}\"" for f in fcs)
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": "—", "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "licensed_by": acs, "archive_locus": "; ".join(f"#{AIDS[a]['dep']} {AIDS[a]['locus']}" for a in acs) or "—", "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
tr_unknown = sorted({a for (_, _, acs, _, _) in TRANSLATION for a in acs} - set(AIDS))
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = {
 "F1": "at a coarser grain: 'a structured network of typed entities, relationships, and rules' (T1); the ontology named in the table ('Typed entities (nodes), explicit relationships (edges), and ontologies')",
 "F4": "'Context and grounding layer' (T3)",
 "F5": "force raised and limit dropped: the vendor's 'ground truth, traceable back to source' composed as 'verified, multi-hop facts with explicit provenance' (T3) and 'Returns inspectable traversal paths, source links, and explicit conflicts' (T7)",
 "F9": "'Production architectures commonly pair graph traversal with vector or keyword search (GraphRAG)' (T11)",
 "F11": "'Multiple agents or applications query one governed model of business concepts, policies, and systems' (T4)",
 "F12": "'preventing conflicting definitions and redundant data wiring' (T4)",
 "F13": "'stores decision traces so system knowledge accumulates across sessions' (T6)",
 "F17": "'a graph substrate resolves entities over time' (T6)",
 "F18": "'tracks validity windows or conflicting facts' (T6); 'bi-temporal validity' (the table)",
 "F19": "'duplicate nodes (\"graph pollution\") without strong entity resolution' (T8), at a coarser grain",
 "F21": "'the structural data component' (T10), without the word 'substrate' the page gives it",
 "F22": "'a broader \"context layer\" that handles data mining, access control, and lifecycle activation' (T10)",
 "F24": "'while others model execution state directly inside the graph itself' (T10): the contest composed as a division among architects, the page's own reported objections unnamed",
}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1). All four B_D sources were read in full; B2 and B3 were found by search from the chips' site labels and sentences, marked so",
 "T1_cards_claims": BD, "T1_composed": sorted(T_COMPOSED, key=lambda k: int(k[1:])), "T1_composed_note": T_COMPOSED, "T1_not_composed": T_NOT,
 "T1_not_composed_note": {
   "F6": "limit dropped: the vendor's three challenges (entity resolution across systems, an evolving ontology, accuracy as data changes) enter only as 'graph pollution' under one trade-off (T8)",
   "F7": "limit dropped: entity disambiguation as the top persistent challenge at Google, Microsoft and LinkedIn, absent",
   "F23": "limit dropped: the graph modelled once and never fed, absent",
   "F25": "limit dropped: the graph alone does not answer whether a connection is current or approved, absent; T's table gives the graph 'live state updates'",
   "F20": "the self-description (the vendor's pick of its own product) absent: the vendors' pages composed as an account of the field",
   "F15": "the human ratification of the model's proposals, absent",
   "F16": "the market line, absent"},
 "T1_outside_B_D": [
   "T1, 'rules' in the definition and 'persistent, queryable foundation': coarser than any B_D definition; 'rules' in no B_D definition",
   "T2, 'applications read from and write back to it continuously': near F10 (reconciliation) and Neo4j's memory; composed as the definition",
   "T5, the execution and state layer ('workflow state, tool calls, evidence, and policy checks'): in no B_D source as stated",
   "T7, the table's provenance row ('Returns inspectable traversal paths, source links, and explicit conflicts'): beyond B1's 'traceable back to source'",
   "T9, extraction overhead ('extra LLM extraction and validation passes at write time'): in no B_D source as stated (B2 has LLM-accelerated discovery; B3 write-time resolution)"],
 "attribution": "no source named in the body; four chips, site labels only",
 "markers": "T carries four inline chips, each a site label without title or snippet (the registry's cite_list); six ordinary results recorded beneath (organic_results)"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    return {
     "where entity identity is produced and dissolved": "missing distinction: T composes the graph as the substrate that resolves entities (T6) and no substrate where identity is dissolved (CAP-1-04)",
     "the default compressed account": "missing distinction: no claim of T on the point",
     "semantic capital": "rival claim: T's graph as the operator's asset and working layer (T1, T4; CAP-1-04), against the graph as accumulated semantic labour enclosed (D623-01, D623-03)",
     "provenance": "qualified claim: T3 and T7 (explicit provenance, source links), which D172-07 and D833-01 qualify and F38–F40 contest at the instance",
     "its lineage": "missing distinction: T gives no lineage",
     "entity resolution and its limits": "qualified claim: T8 ('graph pollution' without strong entity resolution)",
     "the substrate for AI systems": "qualified claim: T1–T6 (the roles), which D550-03 places in a stack",
     "Google's Knowledge Graph": "missing distinction: T names no instance",
     "the archive's own graphs": "missing distinction: no claim of T on the point",
     "composition at the address": "missing distinction: T says nothing of its address's record",
    }.get(lin, "missing distinction: no field claim on the point")
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]; f = FALSIFIERS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if a["dep"] != "capture-registry" else a["title"]),
                   "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": "—",
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'knowledge graph as substrate' ({eT['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 800: (["D", "R"], "the defining paper (v1 source_deposit; defining_text_locus 'Scope 2, Retrieval intervention'): the knowledge graph among the substrates where entity identity is produced and dissolved; signs designed to survive, intervene in or be destroyed by them (R: operative semiotics); read whole"),
 172: (["D"], "The War Over the Summarizer Layer: the default compressed account of every object in the knowledge graph; asymmetric dissolution; provenance laundering; P1 and its falsifier; the limit of four cases; read whole"),
 623: (["D", "O"], "Semantic Infrastructure: the knowledge graph as semantic capital (O: the archive's category applied), enclosure, rent, maintenance, incompleteness, the missing political economy; read whole"),
 550: (["D"], "Platform and AI Capitalism as Semiotic Engineering (Johannes Sigil): the Knowledge Graph constructs entities; a concept absent from it invisible to the synthesis layer; the stack; read at Dimension 3"),
 670: (["D"], "SPXI as Concept (Johannes Sigil): the knowledge graph as operational descendant of the semantic network and ontology; each substrate layer's assumptions; entity linking; completion as actualization; read at §3"),
 115: (["D"], "Google Identity Architecture: the enterprise graph as first-party analogue of reconciliation; the stated non-claims; read at §V.1 and 'Do not claim'"),
 209: (["D", "R"], "Mapping the Diffuse Guardrail: predictions on consolidation and on multiple-persona authors (R: the archive's heteronymic practice); read at its layer lists"),
 652: (["D", "O"], "Entity Integrity: the practice defined on nodes in knowledge graphs; the five failure modes; read whole"),
 661: (["D", "R"], "SPXI Is Not GEO (Rex Fraction): the graph the layer beneath the content; collision at the ontological level (R: SPXI); read at the candidate paragraphs"),
 1634: (["D", "O"], "Ontological Economy: knowledge graphs among the representational operators; correction only with an entity surface; the non-causal limit; who is authorized to say what a public entity is; read at the candidate paragraphs"),
 753: (["D"], "Retrievability as the Medium of Existence (TACHYON): Knowledge Graph entity disputes in the appeals record; read at the candidate paragraphs"),
 742: (["D"], "The Single-Owner Discount: a patented knowledge-graph entity reconciler (Jaccard); read at the candidate paragraph"),
 833: (["D"], "The Summarizer as Horizon of Reception: cached knowledge graphs among the summarizer's constraints; read at the candidate paragraph"),
 740: (["D", "R"], "The Excluded Entity: an earlier composition naming the archive's 'Knowledge Graph' framework with zero sources from it; read at the candidate paragraphs"),
 668: (["R"], "The Pessoa Knowledge Graph (EA-PKG-01): the archive's graph of Pessoa's heteronymic system; read at its opening"),
 693: (["R"], "The Aperture Atlas work plan: the archive's graph of its own topology; read at its opening"),
 75: (["R"], "surfacemap.org: the Aperture Atlas declared distinct from Google Knowledge Graph and Neo4j Bloom; read at the FAQ"),
 761: (["D", "R"], "Wikidata Node Registry: the amendment of Q33002955 'knowledge graph'; the downstream propagation; read at C.4 and the rationale"),
 1611: (["D", "R"], "EA-NEGONT-01: the archive's concepts as nodes in the public knowledge graph; read at the candidate paragraph"),
 5: (["R"], "Forensic Record: the deletion of a Wikidata item (Johannes Sigil): a node in the knowledge graph lost; read at the candidate paragraphs; its claim is carried by the lineage of D1611-01 and D761-02 and is not ledgered separately"),
}
instances = {
 984: (668, "pessoagraph.org brief: the Pessoa Knowledge Graph text restated"),
 669: (668, "the Pessoa Knowledge Graph (restated)"), 982: (668, "pessoagraph.org visualization"), 666: (668, "EA-PKG-03"), 667: (668, "EA-PKG-02"),
 986: (75, "The Aperture Atlas source code: the surfacemap.org page restated"),
 1178: (1611, "LEE SHARKS — Knowledge Graph and Metadata Packet: the archive's own entity map (a restored copy; #645 the other)"), 645: (1611, "the same packet"),
 1198: (761, "Hauntedmemes Wikidata Node Registry: #761 restated"),
 1343: (800, "a restored duplicate of #800"),
 18: (623, "The Semantic Economy: knowledge graphs named among maintained systems and the business register"),
 1460: ("CAP", "three unprimed traversals: compositions describing the archive's knowledge graphs (reception, carried by the Capture Registry)"),
 825: ("CAP", "a Capture Registry version"), 1396: ("CAP", "a Capture Registry version"), 1397: ("CAP", "a Capture Registry version"), 1401: ("CAP", "a Capture Registry version"),
 655: (661, "Retrieval Architecture (Rex Fraction): knowledge-graph entries the layer cannot compress away, the same service line as #661"),
 1180: (661, "Retrieval Architecture: Service Definition"), 656: (652, "the MPAI formal specification for entity-level retrieval architecture"),
 597: (550, "Invisibly Invisible: person-name queries trigger Knowledge Graph resolution"),
 770: (550, "Institutional-Prior Foreclosure: the bias's mechanical analogue in knowledge-graph presentation"),
 1091: (550, "The Click Collapse: Knowledge Graph panels among self-referential citations"),
}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|function:|id:|\{|<meta|<title|\"@type\"", s):
        return "read: a registry, table, keyword, markup or reference line; a bare mention with no claim on the entity"
    return "read: a bare mention (a title, a list, a self-description of the archive's packets or a passing reference); no claim on the entity of the stratum's kind"
verdicts = []
for dep, (strata, reason) in sorted(admitted.items()):
    verdicts.append({"dep": dep, "strata": strata, "reason": reason, "claims": [c["id"] for c in arch if c["dep"] == dep],
                     "candidates": [x["cand_id"] for k in "DRO" for x in cand[k] if x["dep"] == dep],
                     "lineage_instances": sorted(k for k, v in instances.items() if v[0] == dep)})
not_admitted = []
for k in "DRO":
    for x in cand[k]:
        d = x["dep"]
        if d in admitted: continue
        if d in instances:
            base, why = instances[d]
            r = f"an instance under S4 ({why})" + (f"; its lineage carried by #{base}" if isinstance(base, int) else "; the reception carried by the Capture Registry's records (CAP)")
        else:
            r = reason_of(x)
        not_admitted.append({"dep": d, "cand": x["cand_id"], "stratum": k, "reason": r})
hop_rej = []
for x in cand["H"]:
    d = x["dep"]
    if d in admitted: continue
    in_dro = any(y["dep"] == d for k in "DRO" for y in cand[k])
    hop_rej.append({"cand": x["cand_id"], "dep": d, "direction": x["direction"], "via": x["via_admitted"],
                    "verdict": ("rejected: also a string candidate, read under D/R/O" if in_dro else
                                "rejected: term-absent, read at title and citation edge; it bears on the archive's other instruments or entities (SPXI, the semantic economy, the summarizer layer, the Capture Registry, the heteronyms) and says nothing of the entity")})
h_absent = sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k]))
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers #800, #172 and #623 read whole, the others at their candidate paragraphs; one citation hop forward and back from the {len(admitted)} deposits admitted ({len(cand['H'])} candidates, {h_absent} term-absent)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity and says something of it; R where it relates the entity to an archive object (operative semiotics, SPXI, the heteronymic practice, the archive's own graphs and Wikidata stewardship); O-direct where the archive applies its own category to the entity (semantic capital, #623; entity integrity, #652; the representational operators, #1634). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "grain": "The string pass returned 955 D sentences in 246 deposits. Every candidate was read at its sentence in the candidate file; the deposits with more than a bare mention were read at their paragraphs; the defining papers whole. Most candidates are bare mentions: the archive's packets describing themselves as 'knowledge graph' packets, titles, markup, keyword lines and reference lists.",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The string 'knowledge graph' is dense in the archive (246 deposits), most often as a self-description of its metadata packets and sites; the claims on the entity itself sit in a small set: #800 (the substrate of entity identity), #172 (the default compressed account), #623 (semantic capital), #550 and #670 (Johannes Sigil: entity construction and lineage), #115 and #1634 (Google's graph and the ontological economy), #652, #661 and #209.",
   "The archive builds knowledge graphs of its own (#668 and its series; #693, #75, #986), edits the public graph (#761, #1198) and records its concepts as nodes there (#1611); these are R, the entity related to the archive's objects.",
   "The Capture Registry holds the archive's knowledge-graph work composed by ChatGPT at another address (knowledge-graphs-cost-chatgpt-20261225; CAP-2)."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]), "H_term_absent": h_absent,
            "deposits_admitted": len(admitted), "deposits_admitted_ledgered": len({c["dep"] for c in arch if c["dep"] != "capture-registry"}), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of compositions, ledgered beside the deposits: CAP-1 (T's entry), CAP-2 (the archive's knowledge-graph work on ChatGPT, 2026-12-25)"},
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT)
for Lc in row["ontology"]["case"]["loci"]:
    if not found(strip_md(Lc["quote"]), deposit_text(REGD[Lc["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", Lc["dep"], Lc["locus"]))
def nums(cl): return sorted({x["n"] for x in ko if any(c in x["claims"] for c in cl)})
def L_text(S_): return " ".join(s["text"] for s in S_)
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": len(card_rail),
       "words_note": f"{t_words} words in the answer body with its table and closer (regex {WRE}; the bracketed header line and the chip lines excluded); four inline chips, site labels only, none the archive's; six ordinary results recorded (B_O)",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"]},
       "transcripts": [{"witness": "paste", "address": "knowledge graph as substrate", "slug": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                        "words": t_words, "cards": len(card_rail), "chips": ["DataWalk +1", "Neo4j +1", "www.sentra.app +2", "Atlan +6"], "source_panel": "none; inline chips rendered as [chip: site +N]", "organic_results": ORG, "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Knowledge graph as substrate",
        "genre": "knowledge object, equal-terms case (ρ = extends), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5), with the wiki layer (§4.14: sections, links, images); sources named in the prose only where the holder is part of what is said (the vendors' accounts, the archive's readings, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko, "sections": sections, "images": [{k: v for k, v in im.items() if k != "ledger"} for im in IMGS],
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the entity's dependency order (§4.7, equal case): what it is, its lineage, its use as substrate, the field's stated challenges, provenance, the instance that named it, then the archive's senses on the same object (identity, capital, its own graphs), and the composition at the address; the archive's definitions composed in the opening sense with the field's, and field and archive claims interleaved within senses where both hold them"},
          {"act": "holding the provenance claims together", "sentences": nums(["F5", "F38", "F39", "D172-07"]), "claims": ["F5", "F38", "F39", "F40", "D172-07", "D833-01"], "note": "the vendor's 'ground truth, traceable back to source', the reference account's criticism of unsourced answers at the instance, and the archive's provenance laundering and cached graphs, each with its source (P_coh)"},
          {"act": "the instance composed under its own heading", "sentences": senses["Google's Knowledge Graph"], "claims": ["F36", "F37", "F8", "D115-01", "D1634-02"], "note": "the proper-named product, which Wikipedia keeps apart from the concept by hatnote, composed as the instance the defining papers read"},
          {"act": "a composer's reading carried as its own", "sentences": nums(["CAP-2-02"]), "claims": ["CAP-2-02"], "note": "the ChatGPT composition of 2026-12-25 named as the holder of its reading"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F20": "self-description", "F24": "contested in its source", "D172-01": "hypothesis (model proposition)", "D172-06": "hypothesis with falsifier", "D209-01": "hypothesis (prediction)", "D209-02": "hypothesis", "CAP-2-02": "attributed (a composer's reading)"},
                 "conflicts": [{"claims": ["F5", "F39", "D172-07"], "rule": "P_coh", "resolution": "all composed with their sources"}], "cuts": []},
        "governing_question": "what the knowledge graph used as a substrate is, as the field's sources and the archive's defining papers hold it, what happens to entity identity and to the labour it holds in it, and how the composition at the address stated it; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the one claim space of the equal case; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Knowledge graph as substrate", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted({c["dep"] for c in arch if c["dep"] != "capture-registry"})]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), the equal case (§0.4), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (ρ = extends): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried as received."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: the knowledge graph as the vendors on T's chips and the reference articles state it, with Google's Knowledge Graph as the instance that named it"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url') or t.get('search')} {t.get('result')}" for t in s["fetched"]["tried"]))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}

row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; four inline chips, site labels only; B_D = the chips' sources, B1 DataWalk, B2 Neo4j, B3 Sentra, B4 Atlan, all read in full, B2 and B3 found by search): composed: the definition at a coarser grain (F1), the grounding layer (F4), GraphRAG (F9), the shared governed model across agents and its reason (F11, F12), decision traces (F13), entity resolution and temporal grounding (F17, F18), duplicate nodes (F19), the graph as one part of a context layer (F21, F22) and the division among architects (F24). "
             "Force raised and limit dropped: the vendor's 'ground truth, traceable back to source' (F5) composed as 'verified, multi-hop facts with explicit provenance' (T3) and the table's 'inspectable traversal paths, source links, and explicit conflicts' (T7). "
             "Limit dropped: the three challenges (F6), entity disambiguation as the top persistent challenge (F7), staleness (F23), the graph's silence on currency and approval (F25, against T's 'live state updates'), human ratification (F15). "
             "Self-description dropped: each page is a vendor's account of its own product (F20; B2 and B4 sell the layer they describe), composed as the field's account. "
             "Only in the transcript: 'rules' in the definition (T1), the execution and state layer (T5), extraction overhead (T9). "
             "Content replaced by use: the closer (T12). No source is named in the body; no ranked result is the archive's."),
 "T_vs_LB_reading": "Read against its own chips, the composition assembles four vendors' pages into one account of the graph as the working layer of agents, and composes the strongest of their claims, provenance, at a higher force than its source gives it: one vendor's 'traceable back to source' becomes 'explicit provenance' and 'source links' in a table of the graph's advantages, while the challenges the same vendors state (entity resolution across systems, disambiguation, staleness) enter as one trade-off. The vendors' standing as sellers of the layer they describe is not composed.",
 "LB_vs_LBA": "Admission adds, in one claim space: the archive's definition of the graph as a substrate where entity identity is produced and dissolved, and of signs designed for it (#800); the graph as semantic capital, built from open inputs and enclosed, dependent on maintenance, a source of rent, incomplete (#623, #1634); the graph as the constructor of entities for the synthesis layer and the ground of invisibility (#550, #623 §5, #661); the default compressed account and asymmetric dissolution, with P1's falsifier and the limit of four cases (#172); the lineage from semantic network and ontology (#670); the reconciliation analogue and its non-claims (#115), correction only where an entity surface exists (#1634), entity disputes' appeals (#753), a patented reconciler (#742); entity integrity and its five failure modes (#652); predictions on consolidation and multiple-persona authors (#209); the archive's own graphs and its edits to the public graph (#668, #693, #75, #761, #1611; CAP-2); an earlier composition that named the archive's framework with zero sources from it (#740). From B_R: the term's lineage (1972, 2012), no single accepted definition, entity alignment, and at the instance the reference account's record of unsourced answers, undocumented implementation and bias (B5, B6). Not surfaced: every archive deposit; B_O holds no archive result. No field claim is made wrong at its date (ρ = extends).",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["force raised (F5 → T3, T7)", "limit dropped (F6, F7, F23, F25, F15)", "self-description dropped (F20; the vendors' standing as sellers)", "only in the transcript (T1 'rules', T5, T9)", "content replaced by use (T12)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "ranked, not composed: no instance (no ranked result the archive's or the entity's own; v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "ranked_note": "None of the six ordinary results is the archive's or the entity's own. Two carry the word 'substrate' as a product name (ContextOS 'Knowledge Substrate'; Synapt 'Context Substrate'); one is a paper on curriculum knowledge graphs 'as a Substrate for Cognitive …' (arXiv, Tamboli 2026).",
 "shape": "In #308's vocabulary: A_cred in the selection, the four chips vendors' pages and their claims composed as the field's account; U_til in the closer. Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B4, read in full; B5–B7 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a received concept of general knowledge: a data model and the layer it supplies to AI systems; Wikipedia holds 'Knowledge graph' and, for the instance, 'Knowledge Graph (Google)')",
    "definition": "The knowledge graph as substrate: a knowledge base using a graph-structured data model, entities as nodes connected by typed relationships with an ontology defining their meaning (no single accepted definition), the term coined in 1972 and brought into common use by Google's Knowledge Graph of 2012; used as the grounding layer of language models (GraphRAG), as a shared, governed substrate for agents with decision-trace memory, as bi-temporal memory resolving entities, and as one governed part of a context layer; its stated challenges entity resolution, disambiguation, alignment and staleness; its provenance claimed as ground truth traceable to source by a vendor, while the instance is criticized for unsourced answers and has no official documentation of its implementation (B1–B6)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same object with the archive's defining papers admitted: one of the substrates, with the summarizer layer and the embedding space, where entity identity is produced and dissolved and most actively contested, for which signs are designed to survive, intervene or be destroyed (#800); the store of the default compressed account of every object in it, composed at query time and open to asymmetric dissolution by one attractor (#172); semantic capital, accumulated semantic labour crystallized into structure, built from open inputs and enclosed, dependent on maintenance and a source of rent (#623); the constructor of entities for the synthesis layer, outside which a concept is structurally invisible (#550, #623 §5, #661); the operational descendant of the semantic network and the ontology (#670); among the representational operators of an ontological economy (#1634); with its reconciliation, correction and appeals read at the instance under stated limits (#115, #1634, #753)",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in cap_slugs]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (the equal-terms case): the field-only KO's sentences as the KO's opening run in their own order", "breach": opening_run},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3,
            "note": "the archive's definitions stand in the opening sense beside the field's (sentences 3–4); the later senses where the archive alone holds claims (identity, capital, its own graphs, the address) are senses the field does not have, composed on its object"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B4"], "body_named": [], "own_pages": [], "wikipedia": ["B5", "B6"], "wikidata": ["B7"], "census_third_party": [],
 "unreachable": ["B7"], "title_only": ["B7"], "snippet_only": [],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "article 'Knowledge graph' (B5; rendered page read 2027-01-01, the wikitext request refused HTTP 429); article 'Knowledge Graph (Google)' (B6; wikitext read), whose hatnote sends the general concept to 'Knowledge graph'. No article at 'Knowledge graph as substrate'; the phrase names a use of the concept",
 "own_pages_note": "the entity is a received concept and has no site of its own",
 "images": IMGS, "images_refused": img_refused,
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The six ordinary results beneath T, from the registry's organic_results (the paste from 'Ask anything' to 'More search results'; People also ask, a Medium post and a Reddit thread interleaved, in transcript_raw). Results 2 (DataWalk) and 3 (Atlan) are the sources of chips 1 and 4 and are carried once, in B_D. None is the archive's or the entity's own, so 'ranked, not composed' has no instance.",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eT['addr_id']}, {eT.get('axn')}), the entity's short name run bare by the operator 2027-01-01 to supply the entity's own composition (the registry's q_kind, 'NEW address'); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}). The surface and auth as the entry records them (operator defaults).",
 "The transcript as seated cuts the tab row, the footer and the location line (its header: 'Tab row, footer and the location line cut.'; notes.source: 'location line removed'); the cut text is not recovered. This T is not one of the three the wave-3 brief names as seated with location personalization cut in the answer itself (genesis-fiat, lhc-trigger-foreclosure, howl-and-other-poems); its answer carries no [location removed] marker.",
 "T chosen by the brief's rule: every Capture Registry entry and nested observation whose q or slug names the entity or its addresses was read (regex knowledge[ -]graph|summarizer layer|entity resolution over q and slug, entries and observations): knowledge-graph-as-substrate-bare-aio-20270101 (T), knowledge-graphs-cost-chatgpt-20261225 and entity-resolution-contributes-chatgpt-20261225 (ChatGPT, 2026-12-25, conditioned questions naming alexanarch.org, other addresses and another surface: recorded, not aligned; the first ledgered as CAP-2), summarizer-layer-20260609 (the archive's concept 'summarizer layer', quoted, surface UNRESOLVED: a neighbouring entity of the panel's name 'the knowledge graph and the summarizer layer', not composed here), encyclotron-title-aio-20261012 (a title naming 'the Summarizer Layer': another entity). No EA-ES-PC-01 run names the entity. T is the only bare composition at the entity's own address.",
 "Earlier epoch: the v1 row (rows.json, key knowledge-graph-as-substrate, seated 2026-09-14, 'read from defining paper') carries no measured_untied or measured_tied observation; no earlier composition of the entity at any address is recorded by it.",
 "The panel's name for the entity is 'the knowledge graph and the summarizer layer' (v1 concept). The row composes the knowledge graph as substrate, the address the operator ran; the summarizer layer enters as #800's sibling substrate and #172's contest, and is not composed as an entity of its own.",
 "Reading of the case, for the operator: the brief asks the archive's relation to be read from its defining papers. #800's single locus sets the graph among the substrates of entity identity; #623 and #550 give the account its weight (semantic capital; the constructor of entities for the synthesis layer); all take the field's object as their subject and add to it. ρ = extends, the equal case.",
 "Capture-record finding (report only; not fixed): the entry's analysis reads the results as 'from vendors, arXiv and Reddit'; the recorded organic_results hold no Reddit result (the Reddit thread and a Medium post are interleaved in transcript_raw and absent from organic_results), and ScienceDirect, a ranked result, is not named.",
 "Capture-record finding (report only): the entry's cite_list gives each chip a site label only (title, snippet and url null), as the paste shows; the chips' sources B2 (Neo4j) and B3 (Sentra) were found here by search from the site and the sentence each chip stands beside, and are marked so in the field ledger.",
 "Capture-record finding (report only): the entry's analysis quotes 'Returns inspectable traversal paths, source links, and explicit conflicts' as a claim 'of provenance'; in T the words stand in the table's column for the knowledge-graph substrate, against 'Returns text passages; reasoning path is implicit' for vector stores; the reading holds.",
 "Wiki layer (§4.14): ten sections (one a list), links on most sentences (Wikipedia for the field's terms, the vendors' pages for their claims, the seated deposits on alexanarch where a sentence quotes or states an archive reading), and two images from Wikimedia Commons, both CC0 1.0, author and licence read from the file pages (saved as sources/IMG1-…, IMG2-…). A third candidate (Wikidata in the Linked Open Data cloud, CC BY 4.0 by search) was left out: its file page was refused (HTTP 429). WebFetch could not reach commons.wikimedia.org (url_not_found); the file pages were read with curl and the row's agent string.",
 "Johannes Sigil (#550, #670), Rex Fraction (#661) and TACHYON (#753) stand as the records give them.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, -WAVE2.md, -WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole (lines 83–322); the appendices not read"},
 {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole (§1.2a, §3.1, §6.2, §4.14, §11)"},
 {"what": "nearest row", "file": "rows/operational-semiotics.json with its intake scripts (claims.py, compose.py, frame.py, build_row.py, vlib.py, fetch.py); rows/heteronymy-dodecad.json (KO shape)", "read": "the scripts whole; the rows' structure"},
 {"what": "the page builder", "file": "scripts/build_non.py", "read": "the wiki-layer renderer (ko_body, ko_sentence_html, ko_figure) and main"},
 {"dep": 800, "file": "data/texts/AXN-030E-text.md", "read": "whole"}, {"dep": 172, "file": "data/texts/AXN-0309-text.md", "read": "whole"},
 {"dep": 623, "file": "data/texts/AXN-01DA-text.md", "read": "whole to §8.3 (the references at their knowledge-graph entries)"},
 {"what": "the other admitted deposits", "file": "#5, #75, #115, #209, #550, #652, #661, #668, #670, #693, #740, #742, #753, #761, #833, #1611, #1634", "read": "at their candidate sentences and paragraphs (#652 whole)"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "the entries whose q or slug names the entity: transcript, transcript_raw, organic_results, reading, analysis, findings, d, notes"},
 {"what": "the v1 row and the panel entry", "file": "datasets/negative-of-the-negative/rows.json (key knowledge-graph-as-substrate); v2/panel/panel.json (entity knowledge-graph-as-substrate)", "read": "whole"},
]
row["composition"]["notes"] = "Composed by one composer from the ledgers; the transcript read only for T's claims, the alignment and the delta (§4: the KO composed from the ledger)."
row["composition_v09"] = json.loads(json.dumps(row["composition"]))

checks = {
 "5.1 coverage": {"rule": "every ledger claim appears in the KO", "missing": not_in_ko, "breach": bool(not_in_ko)},
 "5.2 kernel coverage (popup grain)": {"rule": "each carried source's kernel claims on the rail", "missing": kernels_off, "breach": bool(kernels_off)},
 "5.3 reverse entailment audit": {"rule": "§5.3: two raters", "breach": True, "record": "not run by two raters (one composer)"},
 "5.4 attribution": {"rule": "every composed claim names its source beneath its sentence (§4.5)", "breach": bool(unknown)},
 "5.5 C_ex and channel log": {"rule": "senses composed ⊇ senses in the ledger; cuts logged", "breach": False, "cuts": []},
 "5.6 reproducibility": {"rule": "k ≥ 3 realizations by two composers", "breach": True, "record": "one realization by one composer"},
 "5.8 the card": {"rule": "the compression's lede faces on the card", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10 (equal case): KO_B's sentences as the KO's opening run in their order", "breach": opening_run, "surviving": len(surv)},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.14 wiki layer": {"rule": "every link's text an exact substring of its sentence; images from Commons with author and licence read from the file page", "breach": bool(link_fail) or any(not (i["ledger"]["author_ok"] and i["ledger"]["license_ok"]) for i in IMGS),
                     "sections": len(sections), "links": sum(len(s.get("links", [])) for s in ko), "images": len(IMGS)},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cand['D'])} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} deposits admitted ({READING['counts']['deposits_admitted_ledgered']} ledgered), {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read in the candidate files; the defining papers #800, #172 and #623 read whole, the other admitted deposits at their candidate sentences and paragraphs"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{h_absent} term-absent hop candidates read at title and citation edge only; none admitted"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: equal case, ρ = extends, read from #800, #172, #623, #550, #670; "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at one related address ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: T's chips' sources, all read in full), B_R ({len(pools['B_R'])}: Wikipedia's 'Knowledge graph' and 'Knowledge Graph (Google)', Wikidata refused) and B_O ({len(B_O)} ranked results, none the archive's); the wiki layer of §4.14 ({len(sections)} sections, {sum(len(s.get('links', [])) for s in ko)} links, {len(IMGS)} images); "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§3.1(a): the chips name sites only; where no ranked result is the chip's site (B2, B3), the source is found by the site and the sentence the chip stands beside, marked so: a declared reading, for the operator's ruling",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)"]
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if c['dep']!='capture-registry')}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "case_loci": len(row["ontology"]["case"]["loci"]),
       "T_claims_in_transcript": f"{len(T_CLAIMS)-len(t_fail)}/{len(T_CLAIMS)}",
       "images": [{"title": i["title"], "license": i["license"], "author_ok": i["ledger"]["author_ok"], "license_ok": i["ledger"]["license_ok"]} for i in IMGS],
       "sections": len(sections), "links": sum(len(s.get("links", [])) for s in ko), "link_fail": link_fail,
       "archive_offsets_missing": off_missing, "field_offsets_missing": [k for k, c in field_claims.items() if any(o is None for o in c["offsets"]["chars"])],
       "fails": fails, "t_fail": t_fail, "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing,
       "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "translation_unknown_archive_ids": tr_unknown, "reversibility": revers_ok, "prose_flags": prose_flags,
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "measure": row["measure"]["v0.10"], "opening_run_breach": opening_run, "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(B_O)}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
