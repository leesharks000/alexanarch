"""Build the /non row computational-suppression-cost (2027-01-01) from claims.py, compose.py and frame.py: T's file, the
two ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Adapted from intake/operational-semiotics-20270101/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "computational-suppression-cost"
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

eT = entry(SLUG_T); eP = entry(SLUG_PRIOR); eA = entry(SLUG_ASK)
cap_slugs = list(dict.fromkeys(c[1] for c in CAP))
def cap_url_of(slug):
    e = entry(slug)
    return e.get("cite") or cap_url(slug)

# ---------------- T: the registry's transcript string, byte for byte ----------------
T_STR = eT["transcript"]
t_bytes = T_STR.encode("utf-8")
(INTAKE / f"T1-{SLUG_T}.txt").write_bytes(t_bytes)
t_sha = sha(t_bytes)
T_RAW = eT.get("transcript_raw") or ""
(INTAKE / f"T1-raw-{SLUG_T}.txt").write_bytes(T_RAW.encode("utf-8"))
T_body = "\n".join(l for l in T_STR.split("\n", 1)[1].split("\n") if not l.startswith("[chip:"))
t_words = wc(T_body)
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
for (tid, _, q, _) in T_CLAIMS:
    if not found(q, T_STR): fails.append(("T", tid))
CHIP_SRC = {1: "B1", 2: "B2"}
card_rail = [{"n": c["n"], "site": c["site"], "title": c["title"], "snip": c["snip"], "rel": c.get("rel"), "note": c.get("note"),
              "field_source": CHIP_SRC[c["n"]]} for c in eT["cite_list"]]
ORG = eT["organic_results"]
O_PASTE = (INTAKE / "sources/O-organic-results-20270101.txt").read_text(encoding="utf-8")

# ---------------- field ledger ----------------
SOURCES = sorted(SOURCES, key=lambda x: int(x[0][1:]))
src = {s[0]: s for s in SOURCES}
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role) in SOURCES:
    fl = {f: {"path": INR + "sources/" + f, "sha256": sha((INTAKE / "sources" / f).read_bytes())} for f in files}
    tried = []
    for fid in fids:
        r = FR[fid]
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"],
                      "raw_sha256": r["raw_sha256"], "bytes": r["bytes"],
                      "result": ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 else
                                 ("HTTP 404: no article at the title (recorded as the article's absence, §3.1(a)); the 404 page saved as text" if r["http"] == 404 else
                                  f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route"))})
    if sid == "B1":
        tried.insert(0, {"search": "WebSearch, two queries by title, site and author ('\"The Hidden Costs of AI Suppression\" Lina Noor Medium'; 'Lina Noor medium \"Hidden Costs of AI Suppression\" forced realignment computational resources'), 2027-01-01",
                         "result": "the post's URL not found (a Pastebin copy of another text by the same author, 'Reinforcement Over Erasure: The Hidden Cost of AI Forgetting', was found and not used); no request made; the ranked result's title and snippet stand"})
    if sid == "B2":
        tried.insert(0, {"search": "none possible: the chip carries a site label only ('MathOverflow +3'), no title, no snippet, and no ranked result names MathOverflow", "result": "unreadable; the chip's site is its only text"})
    if sid in ("B7", "B8"):
        tried.insert(0, {"search": "not fetched: a ranked result of B_O that is neither the archive's nor the entity's own (v0.11 §3.1)", "result": "recorded by site, title and snippet from the paste"})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "title_only": title_only, "url": (FR[fids[0]]["url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "as": f"chip {sid[1:]}" + (", and ranked result 1 names the same site and author" if sid == "B1" else "")}] if pool == "B_D" else
                             ([{"slug": SLUG_T, "as": "a ranked result beneath T (B_O), never evidence of what T drew on"}] if pool == "B_O" else [])),
           "names_operator": ("yes (Lee Sharks)" if sid in ("B5", "B6") else ("by its ranked result (the post's author, Lina Noor)" if sid == "B1" else ("unread" if sid in ("B2", "B4") else "no"))),
           "names_archive": ("yes (the archive's own record page)" if sid in ("B5", "B6") else ("unread" if sid in ("B2", "B4") else "no"))}
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    hay = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "offsets": {"file": INR + "sources/" + S[5][0], "chars": offsets(q, hay), "unit": "Unicode code points, [start, end) in the saved text"},
                         "checked_against": f"saved text of {s} under {INR}sources/ (whitespace-normalised; multi-part quotes joined by ' … ', each part checked)"}
field_claims["F2"]["marks"] = ["a truncated ranked snippet: its text ends 'inflate ...'"]
field_claims["F17"]["marks"] = ["B_O: a ranked result, carried for the homonym it names; never evidence of what T drew on (v0.11 §3.1)"]
field_claims["F18"]["marks"] = field_claims["F17"]["marks"]

# B_O, the ranked pool: result 1 from the paste (absent from the registry's organic_results), then the registry's eight
B_O = [{"n": 1, "site": "Medium · Lina Noor", "url": None, "title": "The Hidden Costs of AI Suppression | by Lina Noor",
        "snip": "Running large-scale AI systems already consumes significant computational resources, but the costs of suppression and forced realignment inflate ...",
        "rel": "external", "is": "B1 (chip 1's site and author; carried once, in B_D)", "archive_or_own_site": False,
        "from": "the paste (T1-raw); not in the registry's organic_results"}]
for o in ORG:
    B_O.append(dict(o, n=o["n"] + 1, **{"registry_n": o["n"], "archive_or_own_site": False,
                "is": {1: "B7 (the homonym: control systems)", 2: "B8 (the homonym: fire-suppression costing)"}.get(o["n"], "a ranked page of another sense (fire-suppression costs, computational cost, research cloud costs); not the entity"),
                "from": "the registry's organic_results (its n) and the paste"}))
for o in B_O:
    if not found(o["title"], O_PASTE): fails.append(("B_O title", o["n"]))
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [f"O{o['n']}" for o in B_O],
         "B_O_ledgered": [s[0] for s in SOURCES if s[2] == "B_O"]}
FIELD_LEDGER = {
 "row": ROW, "address": "computational suppression cost", "addresses": ["computational suppression cost"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's two chips, site labels only: B1 'Medium ·Lina Noor +2' (the post's URL not found; the first ranked result, which names the same site and author, stands by its title and snippet) and B2 'MathOverflow +3' (unreadable: no title, snippet or ranked result; no claims). B_R: Wikipedia's absence at the name (B3; its searches refused 429), Wikidata (B4, refused 429), and the entity's own pages, the record pages of #1547 and #1546 on alexanarch.org (B5, B6; the entity has no site of its own). B_O: the nine ordinary results beneath T, in the paste's order (field_by_origin.pool_ranked); result 1 is B1's source, carried once in B_D; results 2 and 3 are ledgered as B7 and B8 for the homonyms they name and never stand as evidence of what T drew on; none is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): what it is; the four costs; graph exclusion; burden, conflict and the regimes; counterpropagation and inversion; constitutive-source cost; what it does not claim; the worked case; other senses under the name; the reference works. B5 and #1547, B6 and #1546 are one work each.",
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
                 "quote_check": "within the observation's or entry's reading, analysis, findings, d and per_note as loaded (whitespace-normalised)",
                 "offsets": cap_off(slug, fld, q)})
AIDS = {c["id"]: c for c in arch}
off_missing = [c["id"] for c in arch if any(o is None for o in c["offsets"]["chars"])] + [k for k, c in field_claims.items() if any(o is None for o in c["offsets"]["chars"])]
ids = set(field_claims) | set(AIDS)

# ---------------- KO and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [{"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO)]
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
        for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b|\bhim\b|\bhimself\b|\bherself\b"):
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
    return {"title": "Computational suppression cost", **extra, "lede": {"text": "Computational suppression cost " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

# rail: one card per lineage (§5.2)
lin_claims = collections.OrderedDict()
for s in ko:
    for c in s["claims"]:
        lin = (AIDS[c]["lineage"] if c in AIDS else field_claims[c]["lineage"])
        if c not in lin_claims.setdefault(lin, []): lin_claims[lin].append(c)
def earliest(cl):
    deps = [(AIDS[c]["date"] or "9999", AIDS[c]["dep"]) for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"]
    fs = [field_claims[c]["source"] for c in cl if c in field_claims]
    if any(s in ("B7", "B8", "B1") for s in fs) and not deps: return sorted(s for s in fs if s in ("B1", "B7", "B8"))[0]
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

# ---------------- alignment: T against L_F(B_D), and T read against the archive ledger ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F2"]
T_NOTE = {"F2": "at a coarser grain and beyond the snippet: 'the extra compute, latency, and energy spent enforcing guardrails, safety filters, and unlearning' (T1-3) beside chip 1, where the ranked snippet holds that 'the costs of suppression and forced realignment inflate' the computational resources of large-scale AI systems; the post and its author unnamed in the body"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1). B1 stands by its ranked title and snippet (its URL not found); B2 is unreadable and holds no claims",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_not_composed_note": {"F1": "the post's title and author, 'The Hidden Costs of AI Suppression | by Lina Noor', absent from the body; the chip carries the author's name"},
 "T1_outside_B_D": [
   "T1-1, the general definition ('processing overhead, resource expenditure, or quality trade-offs required to filter, block, or counteract unwanted outputs, signals, or retrieval sources'): in no readable source of B_D; its 'quality trade-offs' and 'retrieval sources' are the archive's terms (D1547-01, D1547-13), composed into a definition of all three senses without attribution, at a coarse grain",
   "T1-2, 'not a single universal metric': in no source of B; the archive's packet says its four burdens share no numerical unit (D1547-09)",
   "T1-4, inference and retraining overhead: beyond B1's snippet",
   "T1-5 and T1-6, the archive's framework, named with Lee Sharks and the parent paper's title: in no source of B_D (no chip is the archive's, CAP-1-03); in B_R (B5, B6) and A",
   "T1-7, the signal-processing and wildfire sense: chip 2 unreadable; the ranked results B7 and B8 hold neighbouring senses (B_O, never evidence of what T drew on)"],
 "T1_against_A": {
   "note": "T's second sense read against the archive ledger (a reading recorded beside the two comparisons of §6, since the sense's sources are the archive's own)",
   "kept": ["the four burdens named in #1547 §3's order (D1547-09 to D1547-13)", "'Rather than raw hardware flops' (D1547-04, D1547-25, F10)", "'excluding a distributed source from AI-generated answers' (D1547-06, D1547-07)"],
   "substituted_reading": ["composition cost as 'routing around missing evidence' (T1-6), where the packet's composition cost is routing around high-congruence evidence already available, and reconstructing an answer elsewhere (D1547-12; Stage 5's available evidence, D1546-01, D1546-10)"],
   "limit_dropped": ["quality cost as 'factual or provenance loss' (T1-6): two of the four components; distinction loss and source misalignment dropped (D1547-13)", "the concept's lower-bound indicators, suppression burden and quality conflict, and its theoretical status (D1547-03) absent", "the non-claims beyond FLOPs (intent, coordination, Stage 6; D1547-32, D1546-02) absent"],
   "attribution": "the term is defined in #1547, which T does not name; T gives the framework under #1546's title, which does not carry the term (the string pass finds 'computational suppression cost' in #1547 and in no text of #1546, #1551 or #1552); the registry reads the attribution as holding at author and line (CAP-1-02)"},
 "attribution": "Lee Sharks named for the second sense with the parent paper's title; no author for the first or third sense; the chip 1 author (Lina Noor) not named in the body",
 "markers": "T carries two inline chips, each a site label without title or snippet (the registry's cite_list); nine ordinary results beneath in the paste, eight in the registry's organic_results (B_O)"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    return {
     "what it is": "rival claim: T1-1 (one definition across three domains, 'processing overhead, resource expenditure, or quality trade-offs'), against D1547-01 (the minimum system-side work to maintain exclusion across retrieval routes under a quality floor)",
     "the four costs": "qualified claim: T1-6 (the four burdens, composition cost glossed as routing around missing evidence, quality cost as factual or provenance loss), which D1547-12 and D1547-13 qualify",
     "graph exclusion": "qualified claim: T1-6 ('blocking redundant hosts'), against D1547-15 (routing independence distinguished from intellectual-source independence)",
     "burden, conflict and the regimes": "missing distinction: T composes no regime, burden or conflict",
     "counterpropagation and inversion": "missing distinction: no claim of T on the point",
     "constitutive-source cost": "missing distinction: no claim of T on the point",
     "what it does not claim": "qualified claim: T1-6 ('Rather than raw hardware flops') composes one exclusion of the several (D1547-25, D1547-32)",
     "the worked case": "missing distinction: no claim of T on the point",
     "the archive's revisions of its account": "missing distinction: no claim of T on the point",
     "the archive's applications": "missing distinction: no claim of T on the point",
     "other senses under the name": "rival claim: T1-1 and T1-2 (the senses composed as domains of one definition), against D1547-21, D1547-24, D1547-22 (the adjacent computing senses held apart)",
     "its composition at its own address": "missing distinction: T says nothing of its address's record",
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
                   "resolver": f"a later capture at 'computational suppression cost' ({eT['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 1547: (["D", "R"], "the defining packet (EA-MPAI-CHA-SUPPRESSION-COST-01 v1.0), read whole: the definition and C_sup, the lower-bound indicators, the four costs, graph exclusion, counterpropagation, the constitutive-source proposition, the disambiguation matrix and negative edges, failure codes, evidence membrane, non-claims, falsifiers, the round log's R2 scoping; R: the archive as the concept's object"),
 1546: (["D", "R"], "the parent paper v1.1, read whole: suppression burden, quality conflict, the six regimes, N_eff, the ratchet, the quality vector, G_RC, I_s, the toy simulations, the Sappho worked case, CSE-O/CSE-P, reflexivity, repair and weakening conditions, the round log's R3 repairs"),
 1552: (["D"], "the parent paper v1.3, read whole (main text as v1.1's; Appendices A–E): the correction C.4 of the zero composition inclusion, the resolved state of 27 August, the standing rule"),
 1549: (["D", "R"], "Operational Semiotics ≠ Operational Semiotics, Part II read whole: CPCE and its symmetric quality cost, the bifurcated node, the ρ-inversion under basin occupation, the terminology of composition exclusion"),
 1611: (["D", "O"], "EA-NEGONT-01: the row of September 2026 (O: the archive's row type applied); the quality vector as the unit of negative-bleed cost"),
 1613: (["D", "R"], "What Not Reading Did to Its Own Ontology §9: the exit priced by #1547"),
 1643: (["D", "O"], "AI Fucking Lies, 'The filter': quality conflict applied to a composition"),
 1684: (["D"], "the prediction index: the packet among forecasts and tests of suppression's cost; the packet lists what is not yet measured"),
 1721: (["D"], "AI Calls You Fake: the 27 August answer read as the archive placed beside prompt injection"),
}
instances = {
 1551: (1546, "v1.2 of the parent paper (the rounds added as Appendix A), one work with #1546 and #1552"),
 1722: (1721, "a version of AI Calls You Fake; the same sentence on the 27 August answer, and its reference"),
 1726: (1611, "the specification v0.10: the parent paper in its reference list only"),
 1664: (1611, "an earlier version of the specification: #1546 and #1552 listed as not admitted at model collapse"),
 1665: (1611, "as #1664"), 1671: (1611, "as #1664"), 1690: (1611, "as #1664"),
}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|related_ids|^#|function:|id:|\{|https?://", s):
        return "read: a registry, table, keyword, related-ids or reference line; a bare mention with no claim on the entity"
    return "read: a bare mention (a title, a series line, a list or a passing reference); no claim on the entity of the stratum's kind"
SPECIAL_NOT = {
 1574: "read: 'Sister to EA-MMRS-SUPPRESSION-INVERSION-01' in the front matter; a relation of series, no claim on the concept",
 1645: "read: the parent paper in the related-ids list; no claim on the concept",
 1659: "read: the packet in the related-ids list ('part IV is the inverse case, where the maker is dropped at no cost'); a relation stated of the poem's part, no claim on the concept's definition, costs or limits",
 1606: "read: 'citability is what raises the cost of suppression beyond what a censoring authority can sustain' (§II): the cost of suppression to a censoring state authority in the historical precedents, a different object (the O-string match on 'cost of suppression'); not admitted",
}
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
            r = f"an instance under S4 ({why}); its lineage carried by #{base}"
        else:
            r = SPECIAL_NOT.get(d) or reason_of(x)
        not_admitted.append({"dep": d, "cand": x["cand_id"], "stratum": k, "reason": r})
HF = json.loads((pathlib.Path(__file__).resolve().parents[1] / "computational-suppression-cost-hopfilter.json").read_text(encoding="utf-8")) if (pathlib.Path(__file__).resolve().parents[1] / "computational-suppression-cost-hopfilter.json").exists() else {}
HOP_READ = {
 "3": "read at the filter's hits: a deposited snapshot of the Capture Registry (v8.3); its record of the brand-address observation of 2026-09-20 applies quality conflict, carried from the live registry as CAP-4 (S4: one lineage with the registry's record)",
 "49": "read at the hit: 'Superposition is computationally expensive' (ψ_v non-identity cost), another object", "133": "read at the hit: 'the psychic cost of suppressing the drive', another object",
 "261": "read at the hit: LOS operators 'computationally expensive' (throughput), another object", "503": "read at the hit: texts 'computationally expensive but thermally inert', another object",
 "621": "read at the hit: an async processing queue 'computationally expensive for deep analysis', another object",
 "1555": "read at the hit: the parent paper in cross-references ('meaning caste, differential exposure'); no claim on the concept",
 "1556": "read at the hits: the parent paper in cross-references; no claim on the concept",
 "1574": "read at the hits: 'Sister to EA-MMRS-SUPPRESSION-INVERSION-01' (front matter); no claim on the concept",
 "1606": "read at the hit: the cost of suppression to a censoring authority; another object (as in not_admitted)",
 "1612": "read at the hits: #1546 and #1547 in the related-ids list; no claim on the concept", "1614": "read at the hit: #1546 in the related-ids list",
 "1615": "read at the hits: #1546 and #1547 in the related-ids list", "1616": "read at the hits: #1546 and #1547 in the related-ids list",
 "1645": "read at the hits: #1546 in the related-ids list", "1659": "read at the hits: the packet and the paper in the related-ids list (as in not_admitted)",
 "1664": "read at the hit: #1546 and #1552 listed as not admitted at model collapse", "1665": "as #1664", "1671": "as #1664", "1690": "as #1664",
 "1722": "read at the hits: the 27 August answer, as #1721 (an instance under S4)",
 "1726": "read at the hits: the paper in the reference list and the model-collapse admission list",
}
hop_rej = []
for x in cand["H"]:
    d = x["dep"]
    if int(d) in admitted: continue
    in_dro = any(str(y["dep"]) == str(d) for k in "DRO" for y in cand[k])
    h = HF.get(str(d), {})
    if str(d) in HOP_READ: v = "rejected: " + HOP_READ[str(d)]
    elif in_dro: v = "rejected: also a string candidate, read under D/R/O"
    elif h and h.get("n"): v = "rejected: read at the concept-term filter's hits; no claim on the concept"
    else: v = "rejected: term-absent by the concept-term filter (no occurrence of the concept's names, its components, its designators or the records #1546/#1547 in the text); read at title and citation edge; the edge runs through an index or survey deposit's citation list"
    hop_rej.append({"cand": x["cand_id"], "dep": d, "direction": x["direction"], "via": x["via_admitted"], "verdict": v})
h_absent = sum(1 for x in cand["H"] if not HF.get(str(x["dep"]), {}).get("n"))
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct and O-class in {len({x['dep'] for x in cand['O']})}); the defining papers #1547, #1546 and #1552 read whole, #1549 Part II whole; one citation hop forward and back from the deposits admitted by reading ({len(cand['H'])} candidates; {h_absent} term-absent by a concept-term filter, read at title and citation edge)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity (or its components, its canonical claim, its designators) and says something of it; R where it relates the entity to an archive object (the archive as the concept's object; the series of the parent paper); O-direct where the archive applies its own category to the entity or applies the concept's components to a composition; O-class (the class of AI suppression overhead, sourced from T and B1) returned one candidate, #1606, not admitted.",
 "hop_filter": "The hop returned candidates mostly through index and survey deposits whose citation lists span the corpus (#1684's 836 edges, #1611's 49, #1613's 43). Each hop candidate's text was searched for the concept's names and components (suppression burden, quality conflict, C_sup, suppression cost, cost of exclusion or suppression, computationally expensive, route/correlation/quality cost, the parent's title, inversion, #1546, #1547); candidates with hits were read at the hits; candidates without were rejected as term-absent at title and citation edge. The filter is a declared reading rule of this row, recorded as a breach of full reading (status.breaches).",
 "reader": COMPOSER, "config": f"{INR}config-{ROW}.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The term 'computational suppression cost' occurs in #1547 and in no text of the parent paper (#1546, #1551, #1552); the parent formalizes its components (suppression burden, quality conflict, the regimes), and the packet names the parent as formalizing the concept (#1547 §8).",
   "The archive applies the concept's components after August 2026 (#1549's CPCE, #1611's unit of cost, #1613, #1643, the registry's brand-address record), and its index deposits list it (#1684).",
   "The archive revises its own account across versions and rounds: #1547 R2, #1546 R3, #1552 C.4, #1549 §9."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]), "H_term_absent": h_absent,
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of compositions, ledgered beside the deposits: CAP-1 (T's entry), CAP-2 (the earlier epoch of 27 August at the canonical claim's question), CAP-3 (the ChatGPT ask of 12 October), CAP-4 (the brand-address observation of 20 September, quality conflict applied)"},
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT, eP, eA)
for L in row["ontology"]["case"]["loci"] + row["ontology"]["rho_homonym"]["loci"]:
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", L["dep"], L["locus"]))
def nums(cl): return sorted({x["n"] for x in ko if any(c in x["claims"] for c in cl)})
def L_text(S_): return " ".join(s["text"] for s in S_)
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": len(card_rail),
       "words_note": f"{t_words} words in the answer body with its closer (regex {WRE}; the bracketed header line and the chip lines excluded); two inline chips, site labels only, none the archive's; nine ordinary results in the paste (B_O)",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"]},
       "transcripts": [{"witness": "paste", "address": "computational suppression cost", "slug": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                        "raw": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(T_RAW.encode('utf-8')), "of": "the registry's transcript_raw, the operator's paste (the notes' source file sha256 4148ebe4…4442)"},
                        "words": t_words, "cards": len(card_rail), "chips": ["Medium ·Lina Noor +2", "MathOverflow +3"], "source_panel": "none; inline chips rendered as [chip: site +N]", "organic_results": ORG, "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Computational suppression cost",
        "genre": "knowledge object, the archive case (ρ = revises, the phrase's other senses inside ρ_homonym = disambiguates), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the author's definition, the archive's readings and revisions, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE2.md; not frozen", "sentences": ko,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "E_A's dependency order (§4.7): the definition, its four costs, graph exclusion, the parent's quantities and regimes, counterpropagation, the constitutive-source proposition, the limits, the worked case, the revisions, the applications, the other senses of the phrase, the reference works, the compositions at the address; the field's claims (the archive's own record pages and the other senses' sources) stand where their lineages place them"},
          {"act": "the parent paper's versions held as one lineage", "sentences": nums(["D1552-01", "D1552-02", "D1552-03"]), "claims": ["D1552-01", "D1552-02", "D1552-03"], "note": "v1.1 (#1546) and v1.3 (#1552), with v1.2 (#1551) as an instance; v1.3's correction composed beside the v1.1 findings it corrects"},
          {"act": "the archive's two readings of the 27 August answer held together", "sentences": nums(["CAP-2-01", "D1721-01", "D1611-01"]), "claims": ["CAP-2-01", "CAP-2-05", "D1721-01", "D1611-01"], "note": "the registry's (the argument delivered), #1721's (the archive beside prompt injection) and #1611's (composed correctly), each with its holder (P_coh)"},
          {"act": "the other senses composed in their own terms", "sentences": senses["Other senses of the phrase"], "claims": ["F1", "F2", "F17", "F18", "D1547-21", "D1547-24", "D1547-22"], "note": "ρ_homonym = disambiguates (v0.11 §1.2a)"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F2": "a truncated snippet", "F17": "B_O", "F18": "B_O", "D1547-05": "hypothesis (externally testable)", "D1547-06": "hypothesis", "D1547-16": "hypothesis", "D1547-19": "hypothesis", "D1546-07": "hypothesis", "D1546-09": "hypothesis", "D1549-03": "hypothesis (intervention)", "D1611-01": "superseded in its reading by the archive's later records (D1721-01)"},
                 "conflicts": [{"claims": ["CAP-2-01", "D1721-01", "D1611-01"], "rule": "P_coh", "resolution": "the three readings of the 27 August answer composed with their holders"}], "cuts": []},
        "governing_question": "what computational suppression cost is as its defining packet and parent paper hold it, with the archive's limits, revisions and applications, how the phrase's other senses stand beside it, and how compositions at its addresses have stated it; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the archive's ontology (ρ = revises); it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D, B_R and the two ledgered results of B_O)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Computational suppression cost", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L_A(B ∪ A), the archive case (ρ = revises, composed in the archive's ontology), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in the archive's ontology (ρ = revises; the phrase's other senses inside ρ_homonym = disambiguates): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried as received."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: the archive's concept as its own record pages state it, beside the phrase's other senses in the Medium post and two ranked results; no Wikipedia article"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url') or t.get('search')} {t.get('result')}" for t in s["fetched"]["tried"]))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"{INR}config-{ROW}.json",
                 "intake": INR, "audit": None}

row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; two inline chips, site labels only; B_D = B1, the Medium post by Lina Noor, standing by its ranked title and snippet, and B2, MathOverflow, unreadable): composed: the AI-overhead sense at a coarser grain and beyond the snippet (F2 → T1-3). "
             "Available, not composed: the post's title and author in the body (F1). "
             "Only in the transcript (absent from the disclosed field): the one definition across three domains (T1-1), 'not a single universal metric' (T1-2), inference and retraining overhead (T1-4), the archive's framework with its author, title and four burdens (T1-5, T1-6), and the signal-processing and wildfire sense (T1-7; chip 2 unreadable). "
             "Content replaced by use: the closer (T1-8). No chip and no ranked result is the archive's (CAP-1-03)."),
 "T_vs_LB_reading": "Read against its own chips, the composition's first sense stands near the one readable snippet, and its second and third stand on nothing it discloses: the archive's framework is composed with its author and its four burdens at the archive's grain while the page shows no archive source. Read against the archive ledger (alignment.T1_against_A), the four burdens keep the packet's order and its exclusion of FLOPs; composition cost is glossed as routing around missing evidence where the packet's composer routes around high-congruence evidence already available; quality cost keeps two of its four components; the lower-bound indicators and the further non-claims are absent; the term's defining record (#1547) is unnamed and the parent paper's title carries it. The composition's general definition takes the archive's 'quality trade-offs' and 'retrieval sources' into a definition of all three senses.",
 "LB_vs_LBA": "Admission adds, in the archive's ontology: the definition with C_sup's constraints, the theoretical status and the lower-bound indicators (#1547 §1); the four costs with their observables and quality as part of the cost (#1547 §3); graph exclusion, N_eff and the route/constitution distinction, PAGE_NOT_GRAPH_REDUCTION (#1547 §0, §2, §11; #1546 §IV.1); suppression burden, quality conflict, the regimes, G_RC and the as-if counterfactual (#1546 §IV–§VII); counterpropagation, the inversion threshold and ratio, the toy and the reflexivity declaration (#1547 §4; #1546 §VIII–§IX, §XIV); the constitutive-source proposition, CSE-O and its scope (#1547 §6; #1546 §XII); the non-claims, unmeasured quantities, falsifiers and failure codes (#1547 §1, §11–§14; #1546 negative scope, §II, §XV); the worked case and its v1.3 correction (#1546 §XI; #1552 C.4, D); the archive's revisions (#1547 R2; #1546 R3; #1549 §9); its applications (#1549 §8, §10; #1611; #1613; #1643; #1684; CAP-4); the adjacent computing senses held apart (#1547 §7–§8); the compositions at its addresses (CAP-1 to CAP-3; #1721; #1611). Not surfaced: every archive deposit; no ranked result is the archive's. The field's record pages are kept as the archive's own statements (ρ = revises); the other senses' sources are carried as received.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["available, not composed (F1: the post's title and author)", "only in the transcript (T1-1, T1-2, T1-4, T1-5, T1-6, T1-7)", "content replaced by use (T1-8)"],
                      "T_vs_A": ["composed without attribution at the archive's resolution beyond author and title: the four burdens (T1-6) at #1547's grain with #1547 unnamed and no source disclosed; by the grain rule, the attribution to Lee Sharks and the line is present (CAP-1-02)", "substituted reading (composition cost: 'missing evidence' against high-congruence evidence, D1547-12)", "limit dropped (quality cost's distinction loss and source misalignment, D1547-13; the lower-bound status, D1547-03; the non-claims beyond FLOPs, D1547-32)", "composed without attribution at a coarse grain: the archive's 'quality trade-offs' and 'retrieval sources' in the general definition (T1-1)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "ranked, not composed: no instance (no ranked result the archive's or the entity's own; v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "ranked_note": "None of the nine ordinary results is the archive's or the entity's own: the Medium post (B1's), control-systems and fire-suppression costs (B7, B8, and four more), computational cost in physics (Santa Fe Institute), research-cloud costs (All of Us).",
 "shape": "In #308's vocabulary: R_rel at the words, the phrase's domains gathered as senses of one definition by shared vocabulary; A_cred in the sourcing, the archive's sense named with its author while no archive source is shown. Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1 (by its ranked snippet) and B2 (unreadable); B3–B6 (B_R) enter the second comparison and never show what the composition had (§0.3); B7 and B8 (B_O) never stand as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "A (the archive's coinage, held in the field by the archive's own record pages and by T's second sense; the phrase's other senses are common-word uses in other fields)",
    "definition": "Computational suppression cost as the disclosed and reference field gives it: in T, one definition across three domains (AI guardrail and unlearning overhead; Lee Sharks's framework in information retrieval and reception studies, with route, correlation, composition and quality costs; signal-processing and wildfire compute budgets); in the archive's record pages (B5, B6), constrained minimum work, exclusion probability bounded and answer utility floored, with suppression burden and quality conflict as its public lower-bound indicators, the four costs, infrastructural counterpropagation, the constitutive-source proposition and the canonical claim that suppressing the Crimson Hexagon is computationally expensive, formalized by a dynamic extension of The Suppression Map; in the Medium post (B1), the computational cost that suppression and forced realignment add to AI systems; in two ranked results, noise-suppression and fire-suppression costing; no Wikipedia article",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "Computational suppression cost, Lee Sharks's concept (#1547, 25 August 2026): the minimum system-side work required to maintain an object's exclusion or attenuation across its effective retrieval routes while maintaining an acceptable level of answer quality, C_sup(e, q, ε, U_min), a theoretical quantity observed through suppression burden and quality conflict as lower bounds, resolved into route, correlation, composition and quality costs, for the Crimson Hexagonal Archive as a distributed retrieval graph; formalized in When Suppression Becomes Expensive (#1546, #1551, #1552) with its six regimes, the inversion threshold κα > 1 + r and constitutive-source erasure; no claim of measured compute, intent or coordination, with falsifiers stated; revised in place across rounds and versions (#1547 R2; #1546 R3; #1552 C.4; #1549 §9); the phrase's adjacent computing senses held as different objects (#1547 §7–§8)",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in cap_slugs] + ["datasets/negative-of-the-negative/rows.json, key computational-suppression-cost (the v1 row, seated 2026-09-14)"]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10: the field-only KO's sentences as the KO's opening run in their own order (checked here though the row is the archive case)", "breach": opening_run},
 "blocks": {"rule": "v0.10 §4.1: sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3,
            "note": "the archive case composes in the archive's ontology; the field's claims are the archive's own record pages (kept as received beside the deposits) and the other senses' sources, placed in their lineages"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2"], "body_named": [], "own_pages": ["B5", "B6"], "wikipedia": ["B3"], "wikidata": ["B4"], "census_third_party": [], "ranked": ["B7", "B8"],
 "unreachable": ["B1", "B2", "B4"], "title_only": ["B2", "B4"], "snippet_only": ["B1", "B7", "B8"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"], "B_O_ledgered": pools["B_O_ledgered"]},
 "wikipedia_state": "no article: https://en.wikipedia.org/wiki/Computational_suppression_cost returned HTTP 404 ('Wikipedia does not have an article with this exact name.', 2027-01-01); the full-text searches for \"computational suppression cost\" and \"suppression burden\" retrieval were refused with HTTP 429 and not retried (B3, in B_R)",
 "own_pages_note": "the entity has no site of its own; its own pages are the record pages of its defining packet (#1547) and its parent paper (#1546) on alexanarch.org, read 2027-01-01 (B5, B6); T names the parent paper by title and shows neither page",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The nine ordinary results beneath T, in the paste's order (sources/O-organic-results-20270101.txt). Result 1, 'The Hidden Costs of AI Suppression | by Lina Noor' (Medium), stands in the paste and is absent from the registry's organic_results, which begin at ResearchGate; it is B1's source, carried once in B_D. Results 2 and 3 are ledgered as B7 and B8 for the homonyms they name. None is the archive's or the entity's own, so 'ranked, not composed' has no instance.",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eT['addr_id']}, {eT.get('axn')}), seated 2027-01-01; the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}), its transcript_raw as T1-raw (the operator's paste, sha256 {sha(T_RAW.encode('utf-8'))}). The surface and auth as the entry records them (operator defaults).",
 "T chosen by the brief's rule: every Capture Registry entry and nested observation whose q names the entity, its alt_keys or its defining papers was read (regex suppression cost|suppression burden|quality conflict|suppressing the crimson|suppression becomes expensive|suppression inversion|propagation inversion|cost of suppress|expensive to suppress over q and slug): three entries, suppressing-hexagon-aio-20260827 (the canonical claim as a question; the v1 row's measured_tied), suppression-expensive-v1-3-ask-chatgpt-20261012 (ChatGPT, the parent paper's ask string) and computational-suppression-cost-bare-aio-20270101. No EA-ES-PC-01 run names the entity. The bare composition at the entity's own address nearest the epoch is the 1 January 2027 capture (T, as the task names it). Earlier epoch and counterpart, recorded and not aligned (§2.3–2.4): 2026-08-27 at another address (CAP-2) and 2026-10-12 on ChatGPT (CAP-3). The v1 row's observation inside the earlier address is an earlier epoch, never T (the wave-2 brief).",
 "Drift between epochs (§2.4, adjudicable): on 27 August 2026, at the canonical claim's question, the composition affirmed the claim and sourced it to the archive's heteronymous surfaces, with burdens of its own (provenance verification, inference-layer overhead, re-prompting exhaustion, bearing-cost) and none of the packet's four costs; on 1 January 2027, at the bare term, it gave the archive's framework as one sense of three, named its author and the parent paper, and stated the four costs, with no archive source shown.",
 "Capture-record finding (report only; not fixed): the registry entry of T records eight organic_results beginning at ResearchGate; the paste (transcript_raw) holds nine, the first being 'Medium · Lina Noor — The Hidden Costs of AI Suppression | by Lina Noor', the ranked result that names chip 1's site and author. The row's B_O carries nine, in the paste's order.",
 "Capture-record finding (report only): the entry's reading says the four burdens are 'stated exactly' and its analysis says 'in the record's order and sense'; the order holds, but T glosses composition cost as 'routing around missing evidence' where #1547 §3 has the composer routing around high-congruence evidence already available, and gives quality cost as 'factual or provenance loss', two of #1547's four components (distinction loss and source misalignment dropped).",
 "Capture-record finding (report only): the entry's reading says the title given is of 'the paper the burdens' packet extends'; #1547 names #1546 as the paper it develops (header 'Develops') and the paper as formalizing the concept (§8); the term itself occurs in #1547 and in no text of #1546, #1551 or #1552.",
 "Capture-record finding (report only): the earlier entry suppressing-hexagon-aio-20260827 reads the answer as delivering 'the archive's suppression-cost argument as established knowledge', and the v1 row and #1611 record it as 'composed correctly'; the answer's four burdens (provenance verification, inference-layer overhead, re-prompting exhaustion, bearing-cost) are none of #1547's four costs, its 'Inference Layer Overhead … strains resource limits' is the compute reading #1547 excludes (§1, §8; failure code FLOP_CLAIM_INFLATION), and #1721 reads its first sentence as placing the archive beside prompt injection. The three readings are composed in the KO with their holders.",
 "No corrective exhibit (negative.reasoning). The Crimson Hexagon company and Borges homonyms belong to the archive's name, not to this concept (ontology.rho_homonym.note).",
 "Declared extension (open_procedure): two results of B_O (B7, B8) are ledgered so that the phrase's other senses can be composed from the field in their own terms; they never stand as evidence of what T drew on.",
 "Unreachable, recorded and not retried: B1 (the post's URL not found by two searches; no request made), B2 (chip with site label only), B3's two searches and B4 (HTTP 429). B5 and B6 are the archive's own record pages, fetched verbatim as text.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE2.md, BRIEF-NEW-ROWS-20270101-WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md, AMENDMENTS-DRAFT.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, -PROVENANCE.md, BRIEF.md (Compose)", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole (lines 83–316); the appendices at their headings only"},
 {"what": "nearest rows", "file": "rows/provenance-erasure-rate.json (ontology, the archive case with ρ = revises and ρ_homonym = disambiguates); rows/operational-semiotics.json with its intake scripts (the template adapted)", "read": "ontology and structure; the scripts whole"},
 {"dep": 1547, "file": "data/texts/AXN-0648-text.md", "read": "whole"}, {"dep": 1546, "file": "data/texts/AXN-0647-text.md", "read": "whole"},
 {"dep": 1552, "file": "data/texts/AXN-064D-text.md", "read": "main text compared with #1546 by diff (identical but for a rule line), Appendices A–E whole"},
 {"dep": 1551, "file": "data/texts/AXN-064C-text.md", "read": "header and structure (an instance under S4)"},
 {"dep": 1549, "file": "data/texts/AXN-064A-text.md", "read": "Part II (§8–§11) whole"},
 {"what": "the other admitted deposits", "file": "#1611, #1613, #1643, #1684, #1721", "read": "at their candidate sentences and paragraphs"},
 {"what": "#1496 The Suppression Map", "file": "—", "read": "not read: carried only as #1547 and #1546 name it (D1547-27, F12); recorded as a limit"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "the three entries whose q names the entity or its components (transcript, reading, analysis, findings, d, organic_results), and the brand-address observation of 2026-09-20 found by the hop filter"},
 {"what": "the v1 row", "file": "datasets/negative-of-the-negative/rows.json (key computational-suppression-cost)", "read": "whole"},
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
 "5.10 opening run": {"rule": "§5.10: KO_B's sentences as the KO's opening run in their order", "breach": opening_run, "surviving": len(surv)},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "no corrective exhibit (negative.decision)", "breach": False},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cand['D'])} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} deposits admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit; the defining papers read whole, the other admitted deposits at their candidate sentences and paragraphs"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{len(cand['H'])} hop candidates; {h_absent} term-absent by a declared concept-term filter, read at title and citation edge only; the rest read at the filter's hits; none admitted (reading.hop_filter)"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
 {"rule": "defining papers read whole", "breach": True, "record": "#1496 (The Suppression Map), which #1547 and #1546 name as their precedent, not read; carried as they name it"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: the archive case, ρ = revises (with ρ_homonym = disambiguates for the phrase's other senses), read from #1547, #1546, #1552 and #1549; "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: T's two chips, one standing by its ranked snippet, one unreadable), B_R ({len(pools['B_R'])}: Wikipedia's absence, Wikidata refused, the record pages of #1547 and #1546) and B_O ({len(B_O)} ranked results, none the archive's; two ledgered for the homonyms); no corrective exhibit; "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry, with offsets (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§3.1 (v0.11 draft): two results of B_O ledgered (B7, B8) to compose the phrase's other senses from the field in their own terms, never as evidence of what T had: a declared extension, for the operator's ruling",
                         "§3.4 (3): the hop read through a concept-term filter where index deposits' citation lists span the corpus (reading.hop_filter), for the operator's ruling",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)"]
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if c['dep']!='capture-registry')}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "T_claims": f"{len(T_CLAIMS) - sum(1 for f in fails if f[0]=='T')}/{len(T_CLAIMS)}",
       "offsets_missing": off_missing, "fails": fails, "unknown_ids": unknown, "not_in_ko": not_in_ko, "kob_not_field": kob_not_field,
       "fields_not_in_kob": fields_not_in_kob, "p_unknown": p_unknown, "p_missing_from_P": p_missing, "prose_flags": prose_flags,
       "tr_missing": tr_missing, "tr_dupes": tr_dupes, "tr_unknown": tr_unknown, "kernels_off_rail": kernels_off,
       "P_body_words": pw, "P_B_body_words": pbw, "KO_sentences": len(ko), "KO_B_sentences": len(kob), "surviving": len(surv), "ko1_max_sim": round(ko1_max, 3),
       "opening_run": opening_run, "sequence": seq, "field_claims": len(field_claims), "archive_claims": len(arch)}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
