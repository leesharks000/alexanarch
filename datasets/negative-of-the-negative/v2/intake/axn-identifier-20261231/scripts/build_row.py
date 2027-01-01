"""Build the /non row axn-identifier (2026-12-31) from claims.py, compose.py and frame.py: the two ledgers, the traversal
reading, the row and verification.json. Every quote is checked against its saved text. Adapted from the
longinus-on-the-sublime intake's build_row.py, in the shape of rows/provenance-erasure-rate.json (archive case).
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib, html as H
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *

ROW = "axn-identifier"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INR = IN
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
T_TEXT = (ROOT / T_FILE).read_text(encoding="utf-8")
O_TEXT = (ROOT / O_FILE).read_text(encoding="utf-8")
eT = entry(SLUG_T); eN = entry(SLUG_N)
SPEC = "EA-NEGONT-02 v0.10, #1726"
COMPOSER = "Claude (Opus 5.5), subagent, 2026-12-31"
cap_url = lambda s: f"https://www.alexanarch.org/captures/{s}/"
rec_url = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
fails = []

def sha(b): return hashlib.sha256(b).hexdigest()

def offset_of(quote, hay):
    H_ = norm(hay); p = parts(quote)
    i = H_.find(norm(p[0])) if p else -1
    return i

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role) in SOURCES:
    fl = {}
    for f in files:
        p = INR + "sources/" + f
        fl[f] = {"path": p, "sha256": sha((ROOT / p).read_bytes())}
    tried = []
    for fid in fids:
        r = FR[fid]
        raw = f"{fid}.raw.html"
        if raw in r["files"]:
            fl[raw] = {"path": INR + "sources/" + raw, "sha256": r["files"][raw], "kind": "the response bytes as received"}
        res = ("read: HTTP 200, saved (raw and text)" if r["http"] == 200 else
               f"unreachable: HTTP {r['http']}; one request with the row's agent string, not retried by another route")
        if fid == "B3-vimeo-ditroit": res = "HTTP 200, a bot check ('Verify to continue'); the body unread and not retried; the response's own meta description (the video's description) extracted from the saved bytes as B3-vimeo-ditroit-meta.txt"
        if fid in ("B4-wikipedia-ax-chair", "B7-wikidata-search"): res = f"refused: HTTP {r['http']} (rate limit); not retried"
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"],
                      "raw_sha256": r["raw_sha256"], "bytes": r["bytes"], "result": res})
    if sid == "B3":
        tried.insert(0, {"search": "WebSearch 'Ditroit AXN \"Live Red\" Vimeo' (2026-12-31)", "result": "https://vimeo.com/157111342, 'AXN / Channel Idents Montage', by Ditroit"})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "title_only": title_only, "url": (FR[fids[0]]["url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "card": sid}] if pool == "B_D" else []),
           "names_operator": ("yes (Lee Sharks, at Plate I and the fleet band)" if sid == "B5" else "yes (MANUS)" if sid == "B6" else "yes (Lee Sharks)" if sid == "B7" else "no" if files else "unread"),
           "names_archive": ("yes" if sid in ("B5", "B6", "B7") else "no" if files else "unread")}
    if sid == "B1": ent["revision"] = {"oldid": 1386087412, "last_edited": "2026-11-16T21:17Z"}
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    hay = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod, "kind": kind,
                         "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "checked_against": f"saved text of {s} under {INR}sources/ ({', '.join(S[5])}), whitespace-normalised; multi-part quotes joined by ' … ', each part checked"}
field_claims["F39"]["marks"] = [{"mark": "contested", "with": "AG-02", "note": "the specification holds the glyphs 'not a structural portrait of the work itself'"}]
field_claims["F40"]["marks"] = [{"mark": "contradicts_primary", "primary": "AP-04 (the protocol: the complete canonical text file)", "note": "'canonical manifest' where the protocol names the canonical text file"}]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": "field_by_origin.pool_ranked (nine organic results and a People-also-ask card; no source of the archive or the entity's own sites among them)"}
FIELD_LEDGER = {
 "row": ROW, "address": "Characterize the concept of the concept AXN.", "addresses": ["Characterize the concept of the concept AXN."], "extracted": "2026-12-31",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check)",
 "pools": pools,
 "B_note": "The field in two pools and a ranked pool (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's four chips, two on the registry's cite_list (Wikipedia '+1', Wikipedia '+2', both unresolved) and two shown in the cleaned transcript and absent from the cite_list (www.axn.com; Vimeo · Ditroit): B1 Wikipedia 'AXN', identified by placement; B2 axn.com; B3 the Ditroit video on Vimeo (a bot check; its meta description read); B4 unresolved. B_R: the entity's own site axnidentifiers.org (B5), the AXN Constitution (B6) and the identifiers page (B7) on alexanarch.org, and Wikipedia's state (B8: no article; the disambiguation page; two empty searches). B_O: T's organic results, none the archive's.",
 "lineage_note": "Lineages (§3.6): the homonym (the Sony channel; its campaigns); other uses of the name; Wikipedia's state; what AXN is; the form; the identity kernel; canonical bytes; custody and governance; what it does not claim; its place among identifiers; versions and schema; the glyphic checksum; the name.",
 "pages": f"saved files under {INR}sources/ (raw responses as <id>.raw.html with their sha256, and text as <id>.txt), with sources/fetch-records.json",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}}

# ---------------- archive ledger ----------------
def record_text(label):
    f = RECORDS[label][0]; t = (ROOT / f).read_text(encoding="utf-8")
    if f.endswith(".html"): t = H.unescape(re.sub(r"<[^>]+>", " ", t))
    if f.endswith(".json"): t = t.replace('\\"', '"').replace("\\n", "\n")
    return strip_md(t)
arch = []
for (aid, dep, locus, q, claim, kind, mod, strata, kern, lin, marks) in ARCH:
    if isinstance(dep, int):
        d = REGD[dep]; f = d["full_text_path"].lstrip("/"); hay = deposit_text(f)
        creator = d.get("creator"); title = d.get("title"); date = d.get("date"); axn = d.get("axn")
        rec = {"url": rec_url(dep), "label": f"#{dep}"}; surface = None
    else:
        f, title, date, url, creator = RECORDS[dep]; hay = record_text(dep); axn = None
        rec = {"url": url, "label": dep}; surface = {"url": url}
    ok = found(strip_md(q), hay)
    if not ok: fails.append(("archive", aid))
    c = {"id": aid, "dep": dep, "axn": axn, "claim": claim, "kind": kind, "modality": mod, "strata": strata,
         "locus": locus, "quote": q, "kernel": kern, "const": False, "lineage": lin, "date": date,
         "title": title, "creator": creator, "file": f, "record": rec, "offset": offset_of(strip_md(q), hay),
         "quote_ok": ok, "quote_check": "verbatim in the text as loaded (whitespace-normalised; markdown emphasis stripped; JSON escapes and HTML tags removed for the record files); offset in the normalised text"}
    if surface: c["surface"] = surface
    if marks: c["marks"] = marks
    if dep == 1606: c["instances"] = "one work in versions (§3.4 S4: grouped as one lineage and kept): #1094 (v4, 18 July 2026) and #1095 (v5 declared, 18 July 2026), both SUPERSEDED; the current seated text is #1606 (10 September 2026)"
    if dep == 1680: c["instances"] = "#1678 (SUPERSEDED, the same packet's earlier version of 13 October 2026) carries the same sentence; one lineage, the current text #1680"
    arch.append(c)
for (cid, slug, fld, q, claim, kind, mod, kern, lin) in CAP:
    e = entry(slug)
    ok = found(q, entry_text(slug))
    if not ok: fails.append(("cap", cid))
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": cap_url(slug), "label": "CAP"}, "surface": {"url": cap_url(slug)},
                 "claim": claim, "kind": kind, "modality": mod, "strata": ["D"], "locus": f"{slug}, {fld}", "quote": q,
                 "kernel": kern, "const": False, "lineage": lin, "date": e["date"],
                 "title": f"Capture Registry (EA-WG-CAPTURES-01), entry {slug} ({e['obs_id']}, {e.get('axn')})",
                 "creator": "Lee Sharks (the registry)", "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": ok,
                 "quote_check": "within the entry's reading, analysis, findings, d and per_dim basis and reader notes as loaded (whitespace-normalised)"})
AIDS = {c["id"]: c for c in arch}

# ---------------- KO and its plan ----------------
ids = set(field_claims) | set(AIDS)
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [{"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO)]
kob = [{"n": i + 1, "para": s, "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO_B)]
ko_c = []
for s in ko:
    for c in s["claims"]:
        if c not in ko_c: ko_c.append(c)
unknown = sorted(set(c for s in ko + kob for c in s["claims"]) - ids)
not_in_ko = sorted(ids - set(ko_c))
senses = collections.OrderedDict((n, [s["n"] for s in ko if s["sense"] == n]) for n in SENSES)

def unquoted(t): return re.sub(r'"[^"]*"|“[^”]*”', '', t)
prose_flags = []
def pchk(where, t):
    u = unquoted(t)
    for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b"):
        if re.search(pat, u, re.I): prose_flags.append((where, pat))
for s in ko: pchk(f"KO {s['n']}", s["text"])
for s in kob: pchk(f"KO_B {s['n']}", s["text"])

def sim(a, b): return difflib.SequenceMatcher(None, a, b).ratio()
best = [max(((sim(b["text"], k["text"]), k["n"]) for k in ko), key=lambda x: x[0]) for b in kob]
surv = [(i + 1, n) for i, (r, n) in enumerate(best) if r >= 0.95]
seq = "".join(typ(s["claims"]) for s in ko)
head = len(seq) - len(seq.lstrip("F")); tail = len(seq) - len(seq.rstrip("A"))
ko1_max = max(sim(ko[0]["text"], b["text"]) for b in kob)

WRE = r"[A-Za-z0-9'’-]+"
def wc(t): return len(re.findall(WRE, t))
def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
for (_, _, items) in P["sections"] + P_B["sections"]:
    for (l, t, _) in items: pchk("P " + l, t)
pchk("P lede", P["lede"][0]); pchk("P_B lede", P_B["lede"][0])

def mkP(p, title, extra):
    return {"title": title, **extra, "lede": {"text": "AXN " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

lin_claims = collections.OrderedDict()
for c in ko_c:
    l = (field_claims.get(c) or AIDS[c])["lineage"]; lin_claims.setdefault(l, []).append(c)
def earliest(cl):
    deps = [(AIDS[c]["date"] or "9999", AIDS[c]["dep"]) for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"]
    fs = [c for c in cl if c in field_claims]
    if deps: return min(deps, key=lambda x: (x[0], str(x[1])))[1]
    if fs: return field_claims[fs[0]]["source"]
    return "Capture Registry"
rail = [{"lineage": l, "claims": cl, "earliest": earliest(cl)} for l, cl in lin_claims.items()]
rail_B = [{"lineage": l, "claims": [c for c in cl if c in field_claims], "earliest": field_claims[[c for c in cl if c in field_claims][0]]["source"]}
          for l, cl in lin_claims.items() if any(c in field_claims for c in cl)]
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids)
p_body_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl}
kern_ids = [k for k, c in field_claims.items() if c["kernel"]] + [c["id"] for c in arch if c["kernel"]]
kernels_off_P = sorted(k for k in kern_ids if k not in p_body_ids)
plan_off_P = sorted(set(ko_c) - p_body_ids)

# translation (every field claim exactly once)
tr_rows = []; tr_by = []; seen = collections.Counter()
for (lin, fcs, rt, tr, acs) in TRANSLATION:
    for f in fcs: seen[f] += 1
    rec = "; ".join(f"{f} ({field_claims[f]['source']}, {field_claims[f]['locus']}): \"{field_claims[f]['quote']}\"" for f in fcs)
    st = "untranslated (held as received)" if lin.startswith(("the homonym", "other uses", "Wikipedia")) else "translated"
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": rt, "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tr_by.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                      "translation": tr, "licensed_by": acs, "archive_locus": rt, "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
reversible = all(any(r["claim"] == f and r["received"]["quote"] == field_claims[f]["quote"] for r in tr_by) for f in field_claims)

# T
t_body = T_TEXT.split("[SYSTEM]", 1)[1]
t_words = len(t_body.split())
t_sha = sha(T_TEXT.encode("utf-8")); t_raw_sha = sha(eT["transcript_raw"].encode("utf-8"))
t_claims = [f"{tid} {kind} ({card}): '{q}'" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_TEXT)]
card_rail = ["1. Wikipedia (+1) — chip after the Sony sentence (T1-4); cite_list n=1, unresolved",
             "2. www.axn.com — chip after the brand philosophy (T1-5); in the cleaned transcript, absent from cite_list",
             "3. Vimeo · Ditroit — chip after the 'Live Red' sentence (T1-7); in the cleaned transcript, absent from cite_list",
             "4. Wikipedia (+2) — chip after the collectibles and chair sentence (T1-11); cite_list n=2, unresolved"]

moves = []
for (mv, span, mtype, ans, p_at) in MOVES:
    ko_at = [s["n"] for s in ko if set(s["claims"]) & set(ans)]
    moves.append({"move": mv, "span": span, "type": mtype, "answered_by": ans, "ko": ko_at, "p": p_at})
move_gaps = [m["move"] for m in moves if not m["ko"]]

# kernel (composer-written, derived by script from the plan's order)
sense_of = {}
for s in ko:
    for c in s["claims"]: sense_of.setdefault(c, s["sense"])
own_fields = [f for f in ko_c if f in field_claims and field_claims[f]["source"] in ("B5", "B6", "B7")]
kernel = []
for cid in [c for c in ko_c if c in AIDS] + own_fields:
    c = AIDS.get(cid) or field_claims[cid]
    if cid in AIDS:
        srcl = (f"#{c['dep']} {c['title'][:90]}, {c['date']}" if isinstance(c["dep"], int) else
                "Capture Registry, " + c["locus"].split(",")[0] if c["dep"] == "capture-registry" else f"{c['dep']} ({c['file']})")
    else:
        srcl = f"{c['source']} ({src[c['source']][3]})"
    contrast = KERNEL_CONTRAST.get(cid) or ("rival claim: the homonym's claims composed at the string (T1-1 to T1-12)" if sense_of.get(cid) == "Other uses of the name"
                else "none (the field's own pages state the claim in B_R; one lineage with them)" if cid in field_claims
                else "missing distinction: T composes no claim of the identifier at its string (T1-1 to T1-12)")
    f = KERNEL_F.get(cid)
    kernel.append({"K": f"K{len(kernel)+1}", "claim": f"`{cid}`", "source": srcl, "M_src": c["modality"], "sense": sense_of.get(cid, "—"),
                   "qualifiers carried": "; ".join(m["mark"] + ": " + m.get("note", m.get("with", "")) for m in c.get("marks", [])) or "—",
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast,
                   "resolver": f"a later capture at \"Characterize the concept of the concept AXN.\" ({eT['addr_id']}) on Google AI Overview, or at another of the identifier's addresses, seated in the Capture Registry (§8.3)"})
BD_claims = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_composed = ["F1", "F2", "F4", "F3", "F7", "F10", "F12", "F11"]
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — in B_D, not composed by T"} for k in BD_claims if k not in T_composed]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DRO"}
candH = [json.loads(l) for l in open(TR / "candidates-H.jsonl", encoding="utf-8")] if (TR / "candidates-H.jsonl").exists() else []
from frame import ADMITTED, INSTANCES, REJECT, LINEAGE_OF, LINEAGES, OBSERVATIONS, frame
verdicts = []
for dep, (strata, reason) in sorted(ADMITTED.items()):
    cl = [c["id"] for c in arch if c["dep"] == dep]
    cids = [x["cand_id"] for k in "DRO" for x in cand[k] if x["dep"] == dep]
    verdicts.append({"dep": dep, "strata": strata, "reason": reason, "claims": cl, "candidates": cids,
                     "lineage_instances": sorted(k for k, v in INSTANCES.items() if v == dep)})
not_admitted = []
adm = set(ADMITTED)
boiler = re.compile(r"PROVENANCE BLOCK|hash_anchor|@identifier|self-reference in root form|AXN deposit #|^\s*\*\*AXN:\*\*|AXN:\s*unassigned|AXN pending|related_ids", re.I)
for k in "DRO":
    for x in cand[k]:
        d = x["dep"]
        if d in adm: continue
        if d in REJECT: r = REJECT[d]
        elif d in INSTANCES: r = f"an instance of #{INSTANCES[d]} (one work in versions or a duplicate deposit; S4: grouped and kept in the provenance graph)" + ("; its claims carried through the admitted text" if INSTANCES[d] in adm else "")
        elif boiler.search(x["sentence"]): r = "read: a provenance block, frontmatter, related-ids list or the deposit's own AXN line; a bare use of the identifier, no claim on it"
        else:
            r = None
            for lin, deps in LINEAGE_OF.items():
                if d in deps:
                    r = f"read: the sentence restates {lin}; S4: it adds no mechanism, qualification, evidentiary basis, substrate, falsifier or revision to the lineage carried by the admitted deposits"
                    break
            if r is None:
                r = ("read at sentence level: a use of the identifier (a deposit cited by its AXN, a file path AXN-NNNN, an identifier field in a schema or workplan) or a bare mention; no claim on the identifier of the stratum's kind" if k == "D"
                     else "read at sentence level: the sentence names an archive object beside the string without stating a relation of the identifier to it" if k == "R"
                     else "read at sentence level: an archive category beside the string, applied to another object or to none")
        not_admitted.append({"dep": d, "cand": x["cand_id"], "stratum": k, "reason": r})
READING = {
 "row": ROW, "pass": "2026-12-31: first reading of D, R and O candidates (1,134 D sentences in 359 deposits, 519 R in 277, 588 O-direct and 124 O-class in 332), read at sentence level by deposit; the defining papers read whole; no citation hop run",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the identifier and says something of it; R where it relates the identifier to an archive object (SPXI, the symbolon line, the founding case); O-direct where the archive applies its own categories to the identifier (operative metadata, a new type, the string that persists while the identifier dies); O-class: persistent identifiers, sourced at #1437 §5. Records that are not deposits (the protocol, GLYPH_SPEC.md, SISTER-ARCHIVES.md, CP-1) are the archive's own records of the entity and are ledgered beside the deposits.",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(adm), "candidates": len(candH), "admitted": [], "rejected": [],
         "note": "the hop was not run (no hop_from in the config): the string pass already returns every deposit whose title or body names the identifier, and the defining papers were read whole; recorded as a limit (§3.4 H; cf. §10.11)"},
 "lineages": LINEAGES, "observations": OBSERVATIONS,
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(candH),
            "deposits_admitted": len(adm), "deposit_claims": sum(1 for c in arch if isinstance(c["dep"], int)),
            "record_claims": sum(1 for c in arch if isinstance(c["dep"], str) and c["dep"] != "capture-registry"),
            "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"records": sorted(RECORDS), "CAP": sum(1 for c in arch if c["dep"] == "capture-registry"),
             "note": "the archive's own records of the entity, ledgered beside the deposits: the protocol (AP-), GLYPH_SPEC.md (AG-), SISTER-ARCHIVES.md (AS-), CP-1 (AC-); the Capture Registry's records at T (CAP-1), its counterpart (CAP-2) and earlier addresses (CAP-3 to CAP-7)"},
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW; LED.mkdir(exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
def L_text(sents): return " ".join(s["text"] for s in sents)
row_out = frame(eT, eN, field_claims, AIDS)
for L in row_out["ontology"]["case"]["loci"] + row_out["ontology"]["rho_homonym"]["loci"]:
    dep = L["dep"]
    hay = deposit_text(REGD[dep]["full_text_path"].lstrip("/")) if isinstance(dep, int) else (entry_text(L["slug"]) if dep == "capture-registry" else record_text(dep))
    if not found(strip_md(L["quote"]), hay): fails.append(("case-locus", dep, L["locus"]))
row_out["objects"] = {
 "T": {"path": INR + "T1-" + SLUG_T + ".txt", "sha256": t_sha, "words": t_words, "cards": 4,
       "words_note": f"one transcript at one address ({t_words} words in the answer body with its closer, by whitespace, after the [SYSTEM] marker of the registry's cleaned transcript); four chips (Wikipedia '+1', www.axn.com, Vimeo · Ditroit, Wikipedia '+2'), of which the registry's cite_list carries the two Wikipedia chips; the organic results recorded apart (B_O)",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"]},
       "transcripts": [{"address": eT["q"], "slug": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT["axn"], "date": eT["date"],
                        "surface": eT["surface"], "auth": eT["auth"], "sha256": t_sha, "sha256_of": "the registry's 'transcript' string (utf-8); T1 file byte-identical",
                        "sha256_raw": t_raw_sha, "raw_path": INR + "T1-raw-" + SLUG_T + ".txt",
                        "raw_note": "byte-identical to data/releases/EA-ES-PC-01/battery-and-runs/runs/20261230/PC-174-bare-google.txt (sha256 be45f6c2…, the hash the registry's notes.source gives; the path it gives, rebuild/provenance-condition/runs/20261230/, does not exist in this repository)",
                        "words": t_words, "cards": 4, "card_rail": card_rail, "claims": t_claims, "path": INR + "T1-" + SLUG_T + ".txt"}]},
 "KO": {"title": "AXN (content-derived identifier)",
        "genre": "knowledge object in the archive's ontology (ρ = revises; the homonyms composed inside ρ_homonym = disambiguates) under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the operator's ruling, Sigil's reading, the Capture Registry's findings, a difference between the archive's own texts)",
        "status": "composed 2026-12-31 on BRIEF-NEW-ROWS-CONTESTED-BASINS.md; not frozen", "sentences": ko,
        "joins": row_out.pop("_joins"),
        "plan": {"order": ko_c, "senses": senses,
                 "marks": {"AG-03": "superseded_in_source (AP-05)", "D1434-03": "superseded_in_source (AP-13)", "F39": "contested (AG-02), both carried (P_coh)", "F40": "contradicts_primary (AP-04)",
                           "D1473-02": "hypothesis (an implementation proposal), with its falsifier D1473-05"},
                 "conflicts": [{"claims": ["AG-02", "F39"], "rule": "P_coh: both composed (KO 9)"}, {"claims": ["AP-05", "AG-03"], "rule": "superseded in source: both composed, the supersession stated (KO 16)"},
                               {"claims": ["AP-01", "F38", "D1038-02"], "rule": "P_coh: three statements of the name composed (KO 48)"}], "cuts": []},
        "governing_question": "the brief's: the entity's article at reference-work grain, in the archive's ontology, with its homonyms stated as different objects of the same name; mechanics and function, never motive"},
 "P": mkP(P, "AXN", {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the knowledge object in the archive's ontology (ρ = revises); it faces on the card",
                     "status": "composed 2026-12-31 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, "AXN", {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2026-12-31 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "AXN", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2026-12-31 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": [{"Card": f"{s[0]} {s[3]}", "Snippet": ([c["quote"] for c in field_claims.values() if c["source"] == s[0]] or ["(no text: unresolved chip)"])[0][:200]} for s in SOURCES]
                  + [{"Card": f"#{d} {REGD[d]['title'][:110]}", "Snippet": [c for c in arch if c['dep'] == d][0]["quote"][:200]} for d in sorted(adm)]
                  + [{"Card": f"{lab} — {RECORDS[lab][1][:110]}", "Snippet": [c for c in arch if c['dep'] == lab][0]["quote"][:200]} for lab in RECORDS]
                  + [{"Card": f"Capture Registry — {s}", "Snippet": [c for c in arch if c['locus'].startswith(s)][0]["quote"][:200]} for s in dict.fromkeys(c[1] for c in CAP)],
          "note": "L_A(B ∪ A) in the archive's ontology (§0.4), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by the compression's lineages at render (§5.2)"},
}
row_out["objects"]["P"].update({"body_words": pw, "body_words_rule": "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)",
                                "entity": f"Composed in the archive's ontology (ρ = revises; homonyms inside ρ_homonym = disambiguates): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried and translated or held as received.",
                                "rail": rail})
row_out["objects"]["P_B"].update({"body_words": pbw, "rail": rail_B, "entity": "the field's entity at the address: AXN as Sony's pay television channel, with the other uses of the name, and the archive's identifier as its own pages give it (B_R)"})
row_out["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url', t.get('search',''))} {t.get('result','')}" for t in s["fetched"]["tried"])[:420]), "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row_out["field_claims"] = field_claims
row_out["field_sources"] = FIELD_LEDGER["field_sources"]
row_out["delta"]["correction"]["moves"] = moves
row_out["delta"]["correction"]["check"] = ("every move answered by a knowledge-object sentence and a compression line; no gap" if not move_gaps else f"gaps: {move_gaps}")
row_out["kernel"] = kernel
row_out["kernel_T"] = kernel_T
row_out["ontology"]["translation"] = tr_rows
row_out["ontology"]["translation_by_claim"] = tr_by
row_out["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (computed as apply_v09.py does: difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (equal-terms case): the field-only KO's sentences as the KO's opening run in their own order; recorded for this archive-ontology row, where the check does not bind", "breach": False,
                 "would_breach_if_equal": bool(surv and surv[0] == (1, 1))},
 "blocks": {"rule": "v0.10 §4.1: sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both); a breach only in the equal-terms case",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": False,
            "note": "the homonym sense (Other uses of the name) is field-only by nature, composed where E_A's order places it, after the name; the closing sense is the Capture Registry's"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "the same values are carried under the key 'v0.9', which the page builder reads (scripts/build_non.py)"}
row_out["field_by_origin"] = {
 "cards": [s[0] for s in SOURCES if s[1] == "card"], "body_named": [], "own_pages": [s[0] for s in SOURCES if s[1] == "own_page"],
 "wikipedia": ["B1", "B8"], "census_third_party": [], "unreachable": ["B4"], "title_only": ["B4"], "snippet_only": [],
 "pools": pools,
 "wikipedia_state": "no article on the identifier: 'AXN' is the Sony channel's article (B1, a chip of T; revision 1386087412, last edited 16 November 2026), whose hatnote leads to 'AXN (disambiguation)', which lists the channel, Alexandria Municipal Airport's IATA code, the Alexon Group's LSE symbol and the Silverado option and no identifier (B8, raw, HTTP 200, 2026-12-31); article-space searches for '\"content-derived identifier\" AXN' and for 'Alexanarch' return 'There were no results matching the query.' (HTTP 200); Wikidata's entity search for 'AXN' refused with HTTP 429, not retried",
 "own_pages_note": "axnidentifiers.org (B5: home, How, Limits, Readings) and alexanarch.org's constitution (B6) and identifiers page (B7), each HTTP 200 on 2026-12-31; none surfaced by T",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": f"T's page lists nine organic results and a People-also-ask card ('What does axn mean?'), saved verbatim from the registry's transcript_raw as {O_FILE}. None is the archive's or the entity's own site: two hold T's 'Action Network' sense (1, 2), one is Wikipedia's disambiguation page (4 = B8's), the rest further homonyms or a match on the query's words. With no archive source ranked, no 'ranked, not composed' absence is recorded (§6.2, v0.11 draft). At the conditioned counterpart, the same day, the organic results carry #1606 (alexanarch.org, PDF) and axnidentifiers.org's Readings page, and the composition composes the archive.",
                 "results": [{"n": n, "site": s, "title": t, "snippet": sn, "is": i, "archive_or_own_site": a} for (n, s, t, sn, a, i) in RANKED],
                 "paa": PAA, "path": O_FILE, "sha256": sha((ROOT / O_FILE).read_bytes())}}
ranked_fail = [r[0] for r in RANKED if not (found(r[2], O_TEXT) and found(r[3], O_TEXT))]
row_out["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                               f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts, the archive's record files and the registry (intake scripts/build_row.py; counts in verification.json)")
row_out["status"]["checks"] = {
 "5.1 coverage": {"result": not not_in_ko and not unknown, "detail": f"{len(ko_c)} plan claims, all in the KO's sentences; ledger claims not in the KO: {not_in_ko}"},
 "5.2 kernel coverage (popup grain)": {"result": not kernels_off_P, "detail": f"{len(kern_ids)} kernel-flagged claims; off the compression's body: {kernels_off_P}; every plan claim on the body or rail (off the body: {len(plan_off_P)}, all on the rail by lineage); B4, the unresolved chip, has no text and no claims"},
 "5.3 reverse entailment audit": {"result": None, "detail": "not run: §5.3 requires at least two raters and a parse; one composer only. Recorded as a breach."},
 "5.4 attribution": {"result": not unknown, "detail": "every claim id resolves to a ledger entry with source, locus, modality and verbatim quote"},
 "5.5 C_ex and channel log": {"result": True, "detail": f"{len(lin_claims)} lineages in the plan, all composed; channel log empty (no cut)"},
 "5.6 reproducibility": {"result": None, "detail": "not run: one realization by one composer (k ≥ 3 by two composers required). Recorded as a breach."},
 "5.8 the card": {"result": True, "detail": "the compression's lede gives E_A's definition with the homonyms stated as other objects under the same name"},
 "5.9 reversibility": {"result": reversible and not tr_missing and not tr_dupes, "detail": f"{len(field_claims)} field claims in the translation table's received column, verbatim with source and locus; missing {tr_missing}, duplicated {tr_dupes}"},
 "5.10 opening run": {"result": None, "detail": f"not binding: the row composes in the archive's ontology (ρ = revises); recorded in measure: surviving {len(surv)} of {len(kob)}"},
 "4.8 body bound": {"result": pw <= 350, "detail": f"compression body {pw} words (≤ 350)"},
 "4.11 corrective check": {"result": None, "detail": "no corrective exhibit N: see row.negative; the correction table is built on T"},
 "3.8 extraction audit": {"result": None, "detail": "unaudited: one extractor per ledger"}}
row_out["composition_v09"] = json.loads(json.dumps(row_out["composition"]))
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row_out, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if isinstance(c['dep'], int))}/{sum(1 for c in arch if isinstance(c['dep'], int))}",
       "archive_records_total": f"{sum(c['quote_ok'] for c in arch if isinstance(c['dep'], str) and c['dep']!='capture-registry')}/{sum(1 for c in arch if isinstance(c['dep'], str) and c['dep']!='capture-registry')}",
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "T_claims_in_transcript": f"{len(T_CLAIMS)-len(t_fail)}/{len(T_CLAIMS)}", "ranked_in_organic_file": f"{len(RANKED)-len(ranked_fail)}/{len(RANKED)}",
       "fails": fails, "t_fail": t_fail, "ranked_fail": ranked_fail,
       "unknown_claim_ids": unknown, "p_unknown": p_unknown, "ledger_claims_not_in_KO": not_in_ko, "kernels_off_P_body": kernels_off_P,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "reversible": reversible, "prose_flags": prose_flags, "move_gaps": move_gaps,
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "measure": row_out["measure"]["v0.10"], "blocks": {k: row_out["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail")},
       "ko1_max_sim": round(ko1_max, 3), "pool_counts": dict(collections.Counter(s[2] for s in SOURCES)), "field_claims_by_pool": dict(collections.Counter(c["pool"] for c in field_claims.values())),
       "archive_claims": len(arch), "deposits_admitted": len(adm)}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
