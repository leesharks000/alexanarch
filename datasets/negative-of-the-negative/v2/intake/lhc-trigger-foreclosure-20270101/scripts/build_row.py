"""Build the /non row lhc-trigger-foreclosure (2027-01-01) from claims.py, compose.py and frame.py: the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Adapted from intake/marx-labour-power-20270101/scripts/build_row.py (itself from the semantic-economy row).
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING

ROW = "lhc-trigger-foreclosure"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
paste = (ROOT / T_FILE).read_text(encoding="utf-8"); raw = (ROOT / T_RAW).read_text(encoding="utf-8")
eT = entry(SLUG_T)
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
cap_url = lambda s: f"https://www.alexanarch.org/captures/{s}/"
rec_url = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
fails = []
def sha(b): return hashlib.sha256(b).hexdigest()

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
field_sources = []
for (sid, origin, pool, card, kind, files, fids, snip_only, role) in SOURCES:
    fl = {f: {"path": IN + "sources/" + f, "sha256": sha((ROOT / (IN + "sources/" + f)).read_bytes())} for f in files}
    tried = []
    for fid in fids:
        r = FR[fid]
        res = ("read: HTTP 200, saved (raw and text)" if r["http"] == 200 else
               f"unreachable: HTTP {r['http']}; one request with the brief's agent string, not retried by another route")
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"],
                      "raw_sha256": r["raw_sha256"], "bytes": r["bytes"], "files": r["files"], "result": res})
    if sid in ("B1", "B2"):
        tried.append({"search": ["WebSearch by site and the title or sentences the chip stands beside (2027-01-01)"],
                      "result": "identified (probable): the chip gives the site label only; " + ("the site's page titled 'Guide to Foreclosure Prevention Steps' (the lede names 'the Louisiana Housing Corporation Foreclosure Prevention Guide')" if sid == "B1" else "the Self-Help Guide's overview 'Guide to foreclosures' (HOA dues and other debts, beside which the chip stands)")})
    if sid in ("R3", "R4"):
        tried[-1]["result"] = "unreachable: HTTP 200 with a proof-of-work bot check (Anubis) in place of the record; one request with the brief's agent string, not retried by another route"
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "snippet_only": snip_only,
           "url": ({"W": None}.get(sid, FR[fids[0]]["url"] if fids else None)),
           "surfaced_by_T": ([{"slug": SLUG_T, "card": sid}] if pool == "B_D" else []),
           "names_operator": "no" if files else "unread",
           "names_archive": "no" if files else "unread"}
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]; snippet = S[7]
    hay = raw if snippet else "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "offset_normalised": offset(q, hay),
                         "checked_against": (f"the raw paste (the ranked result's snippet), {T_RAW}" if snippet else
                                             f"saved text of {s} under {IN}sources/, whitespace-normalised")}
    if snippet: field_claims[fid]["snippet_only"] = True
b_o = [{"n": n, "site": site, "title": title, "snip": snip, "note": note, "pool": "B_O",
        "archive_or_entity_site": False, "fetched": False, "position_ok": found(title, raw) and found(snip.replace(" ...", ""), raw)}
       for (n, site, title, snip, note) in B_O]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [f"O{r['n']}" for r in b_o],
         "rule": "v0.10 §3.1(a) with the v0.11 draft §3.1: B_D, the two chips of T's answer (site labels only, both the homonym's); B_R, Wikipedia's trigger article, Finke et al.'s abstract, the CDS records of AXOL1TL and CICADA (unreachable), Wikipedia's Foreclosure article and the record of Wikipedia's state for the address; B_O, the nine ranked results of the raw paste, in order, recorded by site, title and snippet (none the archive's or an entity site's, so none fetched)"}
FIELD_LEDGER = {
 "row": ROW, "address": "LHC trigger foreclosure", "addresses": ["LHC trigger foreclosure"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or lede, defined terms, headline claims, stated limits, criticism; quotes verbatim from the saved page texts (whitespace-normalised for the check); the snippet-only chip quoted from the raw paste",
 "pools": pools,
 "B_note": "B_D: chip 1 Louisiana Housing Corporation (LHC) (.gov) (+4), identified by search as the agency's 'Guide to Foreclosure Prevention Steps'; chip 2 California Courts Self-Help (.gov) (+1), identified by search as the Self-Help Guide's 'Guide to foreclosures'; both the homonym's. The chips' '+N' sources are not in the paste. B_R: R1 Wikipedia 'Trigger (particle physics)'; R2 Finke et al. (2021), arXiv abstract; R3, R4 the CDS records of AXOL1TL and CICADA (bot check, unreachable); R5 Wikipedia 'Foreclosure' (the homonym); W the record of Wikipedia's search and the agency's title (HTTP 429). B_O: nine ranked results, all the collider's.",
 "lineage_note": "Lineages (§3.6): the trigger (R1); rates at the LHC (R1); autoencoders and model independence (R2); the inversion asymmetry (R2, with the archive's #932, #931, #1449 beside it); the housing agency (B1); mortgage foreclosure (B2, R5: one lineage, the earliest saved instance the agency's page of 2 September 2026); the word (R5).",
 "pages": f"saved files under {IN}sources/ (raw response and text per source; sha256 of each in sources/fetch-records.json)",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "ranked": b_o,
 "images": [{"id": fid, "page": FR[fid]["url"], "at": FR[fid]["at"], "http": FR[fid]["http"], "agent": FR[fid]["agent"], "raw_sha256": FR[fid]["raw_sha256"],
             "files": FR[fid]["files"], "used": any(im.get("fetched_as") == fid for im in IMAGES),
             "read": ("author and licence read from the saved file page" if FR[fid]["http"] == 200 else "unreachable (HTTP %s); the image is left out (§4.14)" % FR[fid]["http"]),
             **({k: im[k] for im in IMAGES if im.get("fetched_as") == fid for k in ("src", "title", "author", "license", "license_url")})}
            for fid in ("IMG1", "IMG2", "IMG3")]}

# ---------------- archive ledger ----------------
arch = []
for (aid, dep, locus, q, claim, kind, mod, strata, kern, lin) in ARCH:
    d = REGD[dep]; f = d["full_text_path"].lstrip("/")
    txt = deposit_text(f)
    ok = found(strip_md(q), txt)
    if not ok: fails.append(("archive", aid))
    creator = d.get("creator") or d.get("creators")
    if isinstance(creator, list): creator = "; ".join(c if isinstance(c, str) else c.get("name", "") for c in creator)
    rec = {"id": aid, "dep": dep, "record": "deposit", "axn": d.get("axn"), "claim": claim, "kind": kind, "modality": mod,
           "strata": strata, "locus": locus, "quote": q, "kernel": kern, "const": False, "lineage": lin, "date": d.get("date"),
           "title": d.get("title"), "creator": creator, "file": f, "offset_normalised": offset(strip_md(q), txt),
           "quote_ok": ok, "quote_check": "verbatim in the deposit text (whitespace-normalised; markdown emphasis stripped)",
           "url": rec_url(dep)}
    if aid == "D950-03":
        rec["mark"] = {"contradicts_primary": "Capital I ch. 6 (R1, F30) is the concept's defining locus; #950 elsewhere: 'The labor/labor-power distinction (Ch. 6).'"}
    arch.append(rec)
for (cid, slug, fld, q, claim, kind, mod, kern, lin) in CAP:
    e = entry(slug)
    ok = found(q, entry_text(slug))
    if not ok: fails.append(("cap", cid))
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": cap_url(slug), "label": "Capture Registry"},
                 "surface": {"url": cap_url(slug)},
                 "claim": claim, "kind": kind, "modality": mod, "strata": ["D"], "locus": f"{slug}, {fld}", "quote": q,
                 "kernel": kern, "const": False, "lineage": lin, "date": e.get("date"),
                 "title": f"Capture Registry (EA-WG-CAPTURES-01), entry {slug} ({e.get('obs_id')})",
                 "creator": "Lee Sharks (the registry)", "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": ok,
                 "quote_check": "within the entry's reading, analysis, findings, d, per_note fields as loaded (whitespace-normalised)"})
AIDS = {c["id"]: c for c in arch}

# ---------------- KO and its plan ----------------
ids = set(field_claims) | set(AIDS)
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [{"n": i + 1, "para": s, "head": SENSES[s], "sense": SENSES[s], "text": t, "claims": cl,
       **({"links": [{"text": a, "href": h, "title": ti} for (a, h, ti) in lk]} if lk else {})} for i, (s, t, cl, lk) in enumerate(KO)]
link_fail = [(s["n"], L["text"]) for s in ko for L in s.get("links", []) if L["text"] not in s["text"]]
if link_fail: fails.append(("link-span", link_fail))
kob = [{"n": i + 1, "para": s, "head": SENSES[s], "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO_B)]
ko_c = []
for s in ko:
    for c in s["claims"]:
        if c not in ko_c: ko_c.append(c)
unknown = sorted(set(ko_c) - ids) + sorted({c for s in kob for c in s["claims"]} - set(field_claims))
not_in_ko = sorted(ids - set(ko_c))
sections = [{"para": i, "head": h, "form": FORMS.get(i, "prose"), "sentences": [s["n"] for s in ko if s["para"] == i]} for i, h in enumerate(SENSES)]

def unquoted(t): return re.sub(r'"[^"]*"|“[^”]*”', '', t)
prose_flags = []
def pcheck(label, t):
    u = unquoted(t)
    for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b"):
        if re.search(pat, u, re.I): prose_flags.append((label, pat, t[:80]))
    if re.search(r"\b(he|she|his|her|him)\b", u, re.I): prose_flags.append((label, "gendered", t[:80]))
for s in ko: pcheck(f"KO {s['n']}", s["text"])
for s in kob: pcheck(f"KO_B {s['n']}", s["text"])
for pp, nm in ((P, "P"), (P_B, "P_B")):
    pcheck(nm + " lede", pp["lede"][0])
    for (_, _, items) in pp["sections"]:
        for (l, t, _) in items: pcheck(nm + " " + l, t)

def sim(a, b): return difflib.SequenceMatcher(None, a, b).ratio()
best = [max(((sim(b["text"], k["text"]), k["n"]) for k in ko), key=lambda x: x[0]) for b in kob]
surv_pos = [(n if r >= 0.95 else None) for (r, n) in best]
seq = "".join(typ(s["claims"]) for s in ko)
head = len(seq) - len(seq.lstrip("F")); tail = len(seq) - len(seq.rstrip("A"))
ko1_max = max(sim(ko[0]["text"], b["text"]) for b in kob)
opening_breach = bool(surv_pos and surv_pos[0] == 1 and all(p is not None for p in surv_pos[:2]))

WRE = r"[A-Za-z0-9'’-]+"
def wc(t): return len(re.findall(WRE, t))
def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)

lin_claims = collections.OrderedDict()
for s in ko:
    for c in s["claims"]:
        L = (field_claims.get(c) or AIDS[c])["lineage"]
        lin_claims.setdefault(L, [])
        if c not in lin_claims[L]: lin_claims[L].append(c)
def earliest(cl):
    best_ = None
    for c in cl:
        if c in field_claims:
            d = field_claims[c]["date"][:10]; who = field_claims[c]["source"]
        else:
            d = (AIDS[c]["date"] or "9999")[:10]; who = AIDS[c]["dep"]
        if best_ is None or d < best_[0]: best_ = (d, who)
    return best_[1]
rail = [{"lineage": l, "claims": cl, "earliest": earliest(cl)} for l, cl in lin_claims.items()]
src_cards = collections.OrderedDict()
for s_ in ko:
    for c in s_["claims"]:
        if c in field_claims:
            k = field_claims[c]["source"]; label = f"{k} — {src[k][3]}"
        else:
            k = AIDS[c]["dep"]
            label = (f"#{k} — {(AIDS[c]['title'] or '')[:110]}" if k != "capture-registry" else "capture-registry — the Capture Registry's records of the compositions (EA-WG-CAPTURES-01)")
        if k not in src_cards:
            src_cards[k] = {"Card": label, "Snippet": "", "claims": []}
        src_cards[k]["claims"].append(c)
for k, v in src_cards.items():
    ker = [c for c in v["claims"] if (field_claims.get(c) or AIDS.get(c))["kernel"]] or v["claims"]
    q = (field_claims.get(ker[0]) or AIDS.get(ker[0]))["quote"]
    v["Snippet"] = (q[:240] + ("…" if len(q) > 240 else ""))
LBA_rail = list(src_cards.values())
rail_B = []
for l, cl in lin_claims.items():
    fc = [c for c in cl if c in field_claims]
    if fc: rail_B.append({"lineage": l, "claims": fc, "earliest": earliest(fc)})

def mkP(p, title, extra):
    return {"title": title, **extra, "lede": {"text": p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
pb_ids = set(P_B["lede"][1]) | {c for (_, _, it) in P_B["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P_B["open"] for c in r}
p_unknown = sorted(p_ids - ids) + sorted(pb_ids - set(field_claims))

# translation
tr_rows = []; seen = collections.Counter(); by_claim = []
for (lin, fcs, rtext, trans, acs, status) in TRANSLATION:
    for f in fcs: seen[f] += 1
    rec = " | ".join(f"{f} ({field_claims[f]['source']}, {field_claims[f]['locus']}): \"{field_claims[f]['quote']}\"" for f in fcs)
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": rtext, "translation": trans,
                    "archive_claims": acs, "status": status})
    for f in fcs:
        by_claim.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                         "translation": trans, "licensed_by": acs, "archive_locus": rtext, "status": status})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
tr_unknown = sorted({a for r in tr_rows for a in r["archive_claims"]} - set(AIDS))
reversible = all(field_claims[r["claim"]]["quote"] in r["received"]["quote"] for r in by_claim) and not tr_missing

# T
t_sha = sha(paste.encode("utf-8"))
body = paste.split("]", 1)[1]
t_words = len(body.split())
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, paste)]
card_rail = [{"n": c["n"], "site": c["site"], "title": c.get("title"), "rel": c.get("rel"), "note": c.get("note")} for c in eT["cite_list"]]

moves = []
for (mv, span, mtype, ans) in MOVES:
    ko_at = [s["n"] for s in ko if set(s["claims"]) & set(ans)]
    moves.append({"move": mv, "span": span, "type": mtype, "answered_by": ans, "ko": ko_at})
move_gaps = [m["move"] for m in moves if m["answered_by"] and not m["ko"]]
move_span_fail = [m["move"] for m in moves if not found(m["span"], paste)]

kernel = []
for c in ko_c:
    if c not in AIDS: continue
    A = AIDS[c]
    contrast, cid = KERNEL_CONTRAST.get(c, ("missing distinction", None))
    kernel.append({"K": f"K{len(kernel)+1}", "claim": f"`{c}`",
                   "source": (f"#{A['dep']} {(A['title'] or '')[:90]}, {A['date']}" if A["dep"] != "capture-registry" else f"Capture Registry, {A['locus']}"),
                   "M_src": A["modality"], "sense": A["lineage"], "qualifiers carried": "—",
                   "f (source's own falsifiers)": (", ".join(FALSIFIERS[c]) if c in FALSIFIERS else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast + (f" ({cid})" if cid else ""),
                   "w": "a later composition at 'LHC trigger foreclosure' that composes or drops the distinction, with or without its author; or a published BAR, IAI or retention-map measurement at the deployed triggers",
                   "resolver": f"a later capture at 'LHC trigger foreclosure' ({eT['addr_id']}) on Google AI Overview, seated in the Capture Registry as an observation of {SLUG_T} (§8.3)"})
kernel_T = [
 {"claim": "F18", "note": "the card's definition of foreclosure as a forced sale to pay a debt (B2), not composed"},
 {"claim": "F21", "note": "the nonjudicial process (B2), not composed"},
 {"claim": "F12", "note": "the agency's HUD guidelines as such (B1), composed only as the services it offers"},
 {"claim": "F16", "note": "early action before proceedings begin (B1), not composed"},
 {"claim": "F13", "note": "hardship as the path to default (B1), composed as 'defaults on a loan' without it"},
]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
ledgered = sorted({a[1] for a in ARCH})
reasons = {
 932: "the v1 row's source_deposit; read whole: the convergent claim (§2), Claim A and Claim B (§2.2), the score (§2.1), the ontological claim (§2.3), the findings (§3) and falsifiers (§3.1), the homology (§5), the Isomorphism Principle (§7.4), the hedges (Appendix A), and the three witnesses",
 931: "the operative paper (Nobel Glas): read at its Abstract and §1–§3 (the narrow claim accepted, the defenses acknowledged, the score families, OAR, BAR, IAI)",
 933: "the architectural sibling (Talos Morrow): read at its Abstract and §1",
 935: "the manifesto v0.3: read at its Abstract, §1 and §3 (the inversion; the double enclosure; the Zenodo termination beside the trigger, with its precision)",
 1436: "the disambiguation packet: read at its description, canonical definitions and scope",
 1449: "battery v0.1: read at its description and bounds", 1456: "battery v0.3: read at its description and the falsified sentence",
 1452: "The Irreversibility Frontier (Nobel Glas): read at its Abstract", 1453: "Baseline Capture Architecture v1.0 (Nobel Glas): read at its Abstract and claim boundary",
 1450: "The Iceberg Document: read at its description and the irreversibility locus (¶39)",
 1611: "EA-NEGONT-01: read at the classifier-foreclosure row (¶35–¶37, ¶79) and the self-inclusion paragraph (¶112)",
 1803: "What the Filters Kept v2.0: read at ¶18 (the program carried into radio astronomy)",
}
READ_NOT = {923: "reflexive foreclosure in language-model systems: the 'trigger criteria' of a refusal gate, another sense of both words; no claim on the LHC trigger",
            938: "names the classifier-foreclosure family as a prior instance of the bearing-cost principle; no claim on the trigger itself",
            939: "classifier foreclosure as a cost of declared AI-mediation in scholarship (another site of the word); names #931 only as a reference"}
instances = {934: 935, 1558: 1453, 1742: 1803, 1451: 1449, 1664: 1726, 1665: 1726, 1671: 1726, 1690: 1726}
META = re.compile(r"^\s*(\*\*)?(Framework|Room|Domain|Status|Keywords?|Affiliation|Series|Institution|Hex|Parent|Related)\b|^\s*[|{#\[]|^\s*- \*\*|\"@|DOI:|zenodo\.org|^\s*\(|deposit_number:", re.I)
def claim_bearing(s):
    if META.search(s) or len(s) < 60: return False
    return bool(re.search(r"\b(is|are|was|were|names|means|describes|defines|extracts?|produces?|holds?|reads?|treats?|becomes?|requires?|includes?|sells?|owns?)\b", s))
byd = collections.defaultdict(list)
for k in "DRO":
    for x in cand[k]: byd[x["dep"]].append((k, x))
verdicts = []; not_admitted = []; vcount = collections.Counter()
for dep in sorted(byd):
    xs = byd[dep]; strata = sorted({k for k, _ in xs}); cids = [x["cand_id"] for _, x in xs]
    if dep in ledgered:
        v = "admitted, ledgered"
        verdicts.append({"dep": dep, "strata": sorted(set(strata) | set(s for a in ARCH if a[1] == dep for s in a[7])), "verdict": v,
                         "reason": reasons.get(dep, "read at the loci ledgered"), "claims": [a[0] for a in ARCH if a[1] == dep],
                         "candidates": cids[:40], "n_candidates": len(cids)})
    elif dep in READ_NOT:
        v = "not admitted"
        not_admitted.append({"dep": dep, "strata": strata, "n_candidates": len(cids), "reason": READ_NOT[dep], "read_at": "the candidate sentences, read"})
    elif dep in instances:
        v = "admitted, instance of a lineage (S4)"
        verdicts.append({"dep": dep, "strata": strata, "verdict": v, "reason": f"an instance of #{instances[dep]}'s work (a version, edition or registry copy); S4: grouped and kept in the provenance graph; the lineage keeps its earliest date", "claims": [], "candidates": cids[:40], "n_candidates": len(cids)})
    else:
        cb = [x for _, x in xs if claim_bearing(x["sentence"])]
        if cb:
            v = "admitted on the candidate sentence, not ledgered"
            verdicts.append({"dep": dep, "strata": strata, "verdict": v,
                             "reason": "a candidate sentence applies, restates or extends the entity's sense (the deployed anomaly triggers described or cited; the OAR protocol's claim restated); read at the string pass's sentence by a declared sentence-form rule, not whole; at that grain its claims fall in lineages the ledgered deposits carry; whole-text S4 not run (recorded as a breach)",
                             "quote": cb[0]["sentence"][:400], "read_at": "candidate sentences (rule: a predicating sentence of 60 characters or more outside headers, tables, metadata and citations)", "n_candidates": len(cids)})
        else:
            v = "not admitted"
            not_admitted.append({"dep": dep, "strata": strata, "n_candidates": len(cids),
                                 "reason": "the candidate sentences carry the string in a header, metadata line, table, keyword list, citation or title; no claim of a stratum's kind at the candidate grain (by the declared sentence-form rule; not read whole)"})
    vcount[v] += 1
hop_rows = []; hop_vc = collections.Counter()
for x in cand["H"]:
    d = x["dep"]
    verdict = ("not admitted (H): also a string candidate, read under D/R/O" if d in byd else
               "not admitted (H): term-absent hop candidate read at its title and edge; no claim on the entity")
    hop_vc[verdict.split(":")[0]] += 1
    hop_rows.append({"cand": x.get("cand_id"), "dep": d, "title": x.get("title"), "direction": x.get("direction"), "via": x.get("via_admitted"), "verdict": verdict})
hop_term_absent = sum(1 for r in hop_rows if "term-absent" in r["verdict"])
READING = {
 "row": ROW, "address": "LHC trigger foreclosure", "read": "2027-01-01", "reader": COMPOSER,
 "pass": "2027-01-01: D/R/O string pass over every archive text (aliases: trigger near foreclos-, classifier foreclosure, auditable foreclosure, Ontological Assimilation Rate, AXOL1TL, CICADA, GELATO, LHC near trigger, Level-1 trigger, anomaly trigger); one citation hop forward and back from the deposits ledgered",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen), with the v0.11 draft amendments; entity before address (the keying rule, ruled 2026-10-07 and 2026-11-25). No O-class.",
 "rule": "admission by reading (§3.4): the defining papers and the ledgered deposits read whole or at the loci recorded; the remaining candidates read at the candidate sentence by a declared sentence-form rule (recorded as a breach of §3.4 at scale)",
 "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "counts": {"string_pass_deposits": len(byd), "D_sentences": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}),
            "R_sentences": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}), "O_direct_sentences": len(cand["O"]),
            "O_deposits": len({x['dep'] for x in cand['O']}), "O_class_sentences": 0, "verdicts": dict(vcount),
            "hop_candidates": len(cand["H"]), "hop_term_absent_rows": hop_term_absent, "hop_verdicts": dict(hop_vc),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "deposits": {"ledgered": ledgered, "instances": instances},
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": json.loads((TR / "config.json").read_text())["hop_from"], "candidates": len(cand["H"]), "admitted": [], "rows": hop_rows},
 "lineages": [{"lineage": l, "claims": cl, "instances": sorted({AIDS[c]["dep"] for c in cl if c in AIDS and isinstance(AIDS[c]["dep"], int)}), "earliest": earliest(cl)}
              for l, cl in lin_claims.items() if any(c in AIDS and isinstance(AIDS[c]["dep"], int) for c in cl)],
 "observations": [
   "The v1 claim is #932's Claim A with its limits (§2.2, §3), stated the same day in #931's Abstract and §1.4; the family of 29 June 2026 (#931–#935) is one combined deposit per its own provenance note (AXN:03AE).",
   "The line runs: #931–#935 (29 June 2026) → #1436 (the disambiguation packet, 7 August) → #1449 (battery v0.1, 11 August) → #1450, #1452, #1453, #1454 (11 August) → #1456 (battery v0.3, 12 August) → #1558 (BCA v2.0, 27 August) → #1611 (the notebook seats the row, 14 September) → #1742, #1803 (the program carried into radio astronomy, November).",
   "The archive retracts its own claims on the record twice in this line: the OAR lower and upper bounds (#932 §7.1–7.2) and the battery's sentence on architecture (#1456).",
   "Candidates not admitted: #923 (reflexive foreclosure; 'trigger criteria' of a language-model gate, another sense), #938 and #939 (classifier foreclosure named as an instance of a principle or of a scholarly cost, no claim on the trigger), #1829 (a reference list). Admitted on the candidate sentence, not ledgered: #1454 (the deployed triggers described), #1684 (the prediction index restating #931's claim), #1726 (the specification's model-collapse example: LHC triggers that \"never learn the tails\", with its limit)."],
}

LED = V2 / "ledgers" / ROW
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT, field_claims, AIDS, READING["counts"], len(field_claims), len(arch), len(b_o))
for L in row["ontology"]["case"]["loci"]:
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", L["dep"], L["locus"]))
def L_text(sents): return " ".join(s["text"] for s in sents)
T_obj = {"path": T_FILE, "sha256": t_sha, "words": t_words, "cards": 2,
         "words_note": f"{t_words} words in the registry's transcript after its bracketed head note, by whitespace (the chip lines and the '[location removed]' marker included); 2 chips (site labels only), their '+4' and '+1' sources not in the paste",
         "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_T},
         "transcripts": [{"witness": "paste", "address": "LHC trigger foreclosure", "slug": SLUG_T, "entry": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"],
                          "axn": eT.get("axn"), "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                          "sha256": t_sha, "sha256_of": "the registry's transcript string for the entry (data/EA-WG-CAPTURES-01.json, entries[lhc-trigger-foreclosure-bare-aio-20270101].transcript), UTF-8, saved byte-identical as T1",
                          "raw": {"path": T_RAW, "sha256": sha((ROOT / T_RAW).read_bytes()), "from": "rebuild/capture-registry/intake-20270101-non-received/run-lhc-trigger-foreclosure.txt (the operator's paste, 2027-01-01 14:58 EST, location personalization cut at intake; byte-identical, and identical to the entry's transcript_raw)"},
                          "words": t_words, "cards": 2, "card_rail": card_rail, "chips": ["Louisiana Housing Corporation (LHC) (.gov) +4", "California Courts Self-Help (.gov) +1"],
                          "ordinary_results": b_o, "claims": t_claims, "path": T_FILE}]}
KO_obj = {"title": "LHC trigger foreclosure",
          "genre": "knowledge object in one claim space (equal-terms case, ρ = extends, §0.9, §4.1): the field's and the archive's claims ordered together by dependency and genealogy; prose without provenance in its sentences, each sentence's sources beneath it (§4.5); natural sentences under descriptive subheadings (§4.12), with the wiki layer (§4.14 draft: sections, per-sentence links, Commons images); the article first on the page (§4.13)",
          "status": "composed 2027-01-01 under v0.10 (#1726) with the v0.11 draft amendments; not frozen; ledger unaudited",
          "sections": sections, "sentences": ko, "images": [{k: v for k, v in im.items() if k != "fetched_as"} for im in IMAGES],
          "joins": [
            {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the entity's dependency order (§4.7): overview (¶0), the trigger at the LHC (¶1), the learned anomaly triggers (¶2, a list), anomaly scores and model independence (¶3), foreclosure and collapse (¶4), mechanisms, beliefs and defenses (¶5), the missing quantity and the protocols (¶6), falsifiers and measurement (¶7), homology and the archive's own case (¶8), the homonyms (¶9, a list), the compositions at the address (¶10); genealogy within each sense; field and archive claims ordered together"},
            {"act": "holding together (model independence)", "sentences": [x["n"] for x in ko if set(x["claims"]) & set(["F7", "F11", "D931-01", "D1436-02"])], "claims": ["F7", "F11", "D931-01", "D1436-02"], "note": "P_coh across field and archive: the field's promising model-independent tool and its own stated limit beside the archive's narrow sense accepted and 'unmeasured' at the deployed triggers"},
            {"act": "holding apart (Claim A and Claim B)", "sentences": [x["n"] for x in ko if set(x["claims"]) & set(["D932-02", "D932-04", "D932-05", "D932-25"])], "claims": ["D932-02", "D932-04", "D932-05", "D932-25"], "note": "each at its own grade: A interpretation (institutional claims hypotheses), B hypothesis not established"},
            {"act": "standing beside (the defenses)", "sentences": [x["n"] for x in ko if set(x["claims"]) & set(["D931-02", "D932-28", "D932-22"])], "claims": ["D931-02", "D932-28", "D932-22"], "note": "the mechanisms and the field's defenses composed together, as the archive composes them"},
            {"act": "revising within the archive (the bounds; the battery sentence)", "sentences": [x["n"] for x in ko if set(x["claims"]) & set(["D932-13", "D1456-02"])], "claims": ["D932-13", "D1456-02"], "note": "the family's retractions composed with their dates"},
            {"act": "disambiguating (the word)", "sentences": [x["n"] for x in ko if set(x["claims"]) & set(["F23", "D932-01"])], "claims": ["F23", "D932-01"], "note": "the legal and the archive's foreclosure stated as different objects under one word"}],
          "plan": {"order": ko_c, "senses": {h: [s["n"] for s in ko if s["head"] == h] for h in SENSES},
                   "marks": {}, "conflicts": [], "cuts": []}}
P_obj = mkP(P, "LHC trigger foreclosure", {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
                                "status": "composed 2027-01-01 from the knowledge object; not frozen"})
P_obj["rail"] = rail; P_obj["body_words"] = pw
P_obj["entity"] = f"Composed under v0.10 with the v0.11 draft amendments, equal case (ρ = extends): KO_B sentences surviving {sum(1 for p in surv_pos if p)} of {len(kob)}; every field claim carried"
P_B_obj = mkP(P_B, "LHC trigger", {"arm": "B (the field alone)", "genre": "the compression of L_F(B)", "status": "composed 2027-01-01; not frozen"})
P_B_obj["rail"] = rail_B; P_B_obj["body_words"] = pbw; P_B_obj["entity"] = "the field's own composition, from the field ledger alone"
KOB_obj = {"title": "LHC trigger", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01; not frozen", "sentences": kob}
row["objects"] = {"T": T_obj, "KO": KO_obj, "P": P_obj, "P_B": P_B_obj, "KO_B": KOB_obj,
                  "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field composed in the field's ontology (KO_B's sentences)"},
                  "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko), "rail": LBA_rail, "note": "L(B ∪ A), the equal-terms composition (KO's sentences); key L_BA kept for the page builder"}}
row["field"] = [{"id": s["id"], "card": s["card"], "origin": s["origin"], "pool": s["pool"],
                 "fetched": ("; ".join(f"{k} sha256 {v['sha256'][:16]}" for k, v in s["files"].items()) or "no saved text") + " — " +
                            "; ".join(f"{t.get('url', '') or ', '.join(t.get('search', []))} → {t.get('result', '')}" for t in s["fetched"]["tried"])} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = {s[0]: s[3] for s in SOURCES}
row["field_by_origin"] = {
  "cards": ["B1", "B2"], "panel": ["B1", "B2"], "body_named": [], "own_pages": [], "primary_text": ["R2", "R3", "R4"], "wikipedia": ["R1", "R5", "W"],
  "census_third_party": [], "unreachable": ["R3 (CDS bot check)", "R4 (CDS bot check)", "W (Wikipedia search HTTP 429; the agency's title HTTP 429)"], "title_only": [], "snippet_only": [],
  "pools": pools, "wikipedia_state": "the trigger's article exists: 'Trigger (particle physics)' (R1, a stub, not carded); the homonym's article 'Foreclosure' exists (R5, not carded); no article carries the address phrase by title so far as the record shows: the search API answered HTTP 429 and was not retried, and the title 'Louisiana_Housing_Corporation' answered HTTP 429",
  "identification": {"B1": "chip site label 'Louisiana Housing Corporation (LHC) (.gov)' with a web search by site and the title the lede names (probable)", "B2": "chip site label 'California Courts Self-Help (.gov)' with a web search by site and the sentences the chip stands beside (probable)"},
  "note": "The chips carry site labels only and both are the homonym's; identification is by site and search, recorded per source. No card stands beside the collider's sense.",
  "sources": field_sources,
  "images": FIELD_LEDGER["images"],
  "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": b_o,
                  "note": "nine results from the raw paste, every one the collider's trigger; none the archive's or an entity site's; 'ranked, not composed' does not apply"}}
row["delta"]["alignment"]["moves"] = moves
row["kernel"] = kernel; row["kernel_T"] = kernel_T
row["ontology"]["translation"] = tr_rows; row["ontology"]["translation_by_claim"] = by_claim
m = {"surviving": sum(1 for p in surv_pos if p), "of": len(kob), "positions": surv_pos}
row["measure"] = {"rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
                  "v0.10": m, "v0.9": m,
                  "opening_run": {"rule": "v0.10 §5.10", "breach": opening_breach},
                  "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
                             "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3},
                  "max_similarity": [round(r, 3) for (r, _) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
                  "key_note": "measure stored under 'v0.10' and again under 'v0.9', which the page builder reads"}
row["derivatives"] = {"kernel": {"status": "composer-written", "derived_from": "the current composition, written by its composer under the brief", "note": "§8.2 derives the kernel mechanically from the frozen plan; this one was written by the composer, mechanical derivation pending."},
                      "delta": {"status": "current", "derived_from": "the current composition"}}
row["status"]["checks"] = {
  "coverage": {"rule": "§5.1: every ledger claim appears in the KO", "missing": not_in_ko, "breach": bool(not_in_ko)},
  "kernel_coverage": {"rule": "§5.2", "missing": sorted(k for k, c in field_claims.items() if c["kernel"] and k not in set(ko_c)) + sorted(c["id"] for c in arch if c["kernel"] and c["id"] not in set(ko_c)), "breach": False},
  "opening_run": {"rule": "§5.10", "breach": opening_breach},
  "reversibility": {"rule": "§5.9", "ok": reversible, "breach": not reversible},
  "translation": {"missing": tr_missing, "duplicates": tr_dupes, "unknown_archive_ids": tr_unknown},
  "length": {"rule": "§4.8: compression body ≤ 350 words", "P_body_words": pw, "P_B_body_words": pbw, "breach": pw > 350},
  "prose": {"rule": "the briefs' prose rules (no 'not X but Y', ', not', 'rather than', 'instead of' outside quotations; no gendered pronouns outside quotations)", "flags": prose_flags, "breach": bool(prose_flags)},
  "reverse_entailment": "§5.3 not run by two raters (one composer); not run",
  "reproducibility": "§5.6 not run (one realization by one composer)",
  "extraction_audit": "§3.8 not run: ledgers unaudited (one extractor)",
  "corrective": {"rule": "§4.11-style correction table built on T's moves (no N)", "gaps": move_gaps, "span_failures": move_span_fail},
  "quotes": {"field": f"{sum(1 for c in field_claims.values() if c['quote_ok'])}/{len(field_claims)} verified by script against the saved texts or the raw paste",
             "archive": f"{sum(1 for c in arch if c['quote_ok'])}/{len(arch)} verified against the deposit texts and the registry",
             "T": f"{len(T_CLAIMS) - len(t_fail)}/{len(T_CLAIMS)} T claims found in the transcript",
             "B_O": f"{sum(1 for r in b_o if r['position_ok'])}/{len(b_o)} ranked results found in the raw paste"}}
row["status"]["ledger"] = f"unaudited (§3.8: one extractor per ledger); field quotes {row['status']['checks']['quotes']['field']}; archive quotes {row['status']['checks']['quotes']['archive']}"
row["composition_v09"] = row["composition"]

out = V2 / "rows" / f"{ROW}.json"
out.write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")
ver = {"row": ROW, "built": "2027-01-01", "fails": fails, "unknown_ids": unknown, "not_in_ko": not_in_ko, "p_unknown": p_unknown,
       "prose_flags": prose_flags, "translation_missing": tr_missing, "translation_dupes": tr_dupes, "translation_unknown": tr_unknown,
       "T_claim_failures": t_fail, "move_gaps": move_gaps, "move_span_failures": move_span_fail,
       "P_body_words": pw, "P_B_body_words": pbw, "KO_sentences": len(ko), "KO_B_sentences": len(kob),
       "measure": row["measure"]["v0.10"], "ko1_max_sim": round(ko1_max, 3), "blocks": seq,
       "field_claims": len(field_claims), "archive_claims": len(arch), "reading_counts": READING["counts"],
       "row_sha256": sha(out.read_bytes())}
(INTAKE / "verification.json").write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(ver, ensure_ascii=False, indent=1))
