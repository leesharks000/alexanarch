"""Build the /non row howl-and-other-poems (2027-01-01) from claims.py, compose.py and frame.py: the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Adapted from intake/marx-labour-power-20270101/scripts/build_row.py; adds the wiki layer (§4.14): section heads and forms, per-sentence links checked as substrings, images checked against their Commons file pages as saved.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING

ROW = "howl-and-other-poems"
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
    if sid == "B1":
        tried.append({"search": ["the product page by the ISBN-10 of the ISBN T names (978-0872860179 → 0872860175) and the title of ranked result 2"],
                      "result": "read: the page's title matches ranked result 2; the response reached the 2 MB limit; the fetching machine's delivery location cut from the text ([location removed] ×2) and the raw response not kept (its sha256 kept)"})
    if sid == "B2":
        tried.append({"search": ["WebSearch 'site:citylights.com Howl Other Poems Ginsberg hardcover' (2027-01-01)"],
                      "result": "located: the clothbound page T's body names (listed at $11.17); B2-guess, a URL constructed before the search, answered HTTP 404 and is not the card"})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "snippet_only": snip_only,
           "url": ({"W": None}.get(sid, FR[fids[-1]]["final_url"] if fids else None)),
           "surfaced_by_T": ([{"slug": SLUG_T, "card": sid}] if pool == "B_D" else []),
           "names_operator": "no" if files else "unread",
           "names_archive": "no" if files else "unread"}
    if sid in ("B1", "B2", "B3"): ent["also_origin"] = {"B1": "ranked (B_O result 2)", "B2": "body-named; the publisher's site also ranked (B_O result 3, the paperback's page)", "B3": "body-named; ranked (B_O result 1)"}[sid]
    if sid == "B1": ent["location_personalization"] = FR["B1"].get("location_personalization")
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
    if fid == "F30": field_claims[fid]["mark"] = {"internally_inconsistent": "B2, Overview: 'first published in 1965' against the same page's 'published by Lawrence Ferlinghetti at City Lights Books in 1956' (F20)"}
b_o = [{"n": n, "site": site, "title": title, "snip": snip, "note": note, "pool": "B_O",
        "archive_or_entity_site": (n == 3), "fetched": False, "position_ok": found(title, raw) and found(snip.replace(" ...", ""), raw)}
       for (n, site, title, snip, note) in B_O]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [f"O{r['n']}" for r in b_o],
         "rule": "v0.10 §3.1(a) with the v0.11 draft §3.1: B_D, the three chips of T's answer (site labels only), two of them also named in its body (the City Lights hardcover page; the Wikipedia entry); B_R, Wikipedia's article on the title poem (the book's publication and trial at finer grain) and the record of Wikidata's state (HTTP 429); B_O, the nine ranked results beneath the composition, recorded in order, never evidence of what the composition drew on"}
FIELD_LEDGER = {
 "row": ROW, "address": "Howl and Other Poems", "addresses": ["Howl and Other Poems"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or lede, defined terms, headline claims, stated limits, criticism; quotes verbatim from the saved page texts (whitespace-normalised for the check); the snippet-only chip quoted from the raw paste",
 "pools": pools,
 "B_note": "B_D: chip 1 Amazon.com (+4), identified with ranked result 2 and the ISBN T names; chip 2 City Lights Booksellers & Publishers (+5), the clothbound page T's body names; chip 3 Wikipedia (+4), identified with ranked result 1 and named in T's body. The '+N' sources of each chip are not in the paste. B_R: Wikipedia 'Howl (poem)'; Wikidata's search (HTTP 429). Images of the wiki layer (IMG1, IMG2) are Commons file pages, recorded as fetched, no claims.",
 "lineage_note": "Lineages (§3.6): the book (B3, B2, B1: B1's description is B2's overview, one lineage); the contents; publication (the dates held apart: B3 1 November 1956, R1 1 October 1956 and 'the fall of 1956', B2 1956); the arrangement; the trial (B2, B3, R1; the verdict's phrase held in two wordings, B2 'redeeming social significance', R1 'redeeming social importance'); the other poems; reception; themes; criticism; the introduction; editions (F30 marked internally_inconsistent: B2's first line dates the first publication 1965 against 1956 on the same page).",
 "pages": f"saved files under {IN}sources/ (raw response and text per source; sha256 of each in sources/fetch-records.json)",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "ranked": b_o}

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
    if aid == "D1715-01":
        rec["instance_of_lineage"] = "#1717 (v1.1 of the same edition) carries the sentence verbatim; S4 instance, grouped"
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
ko = []
link_fail = []
for i, (s_, t, cl, lk) in enumerate(KO):
    snt = {"n": i + 1, "para": s_, "head": SENSES[s_][0], "sense": SENSES[s_][0], "text": t, "claims": cl}
    if lk:
        for x in lk:
            if x["text"] not in t: link_fail.append((i + 1, x["text"]))
        snt["links"] = lk
    ko.append(snt)
kob = [{"n": i + 1, "para": s_, "head": SENSES[s_][0], "text": t, "claims": cl} for i, (s_, t, cl) in enumerate(KO_B)]
ko_c = []
for s in ko:
    for c in s["claims"]:
        if c not in ko_c: ko_c.append(c)
unknown = sorted(set(ko_c) - ids) + sorted({c for s in kob for c in s["claims"]} - set(field_claims))
not_in_ko = sorted(ids - set(ko_c))
sections = [{"para": i, "head": h, "form": fm, "sentences": [s["n"] for s in ko if s["para"] == i]} for i, (h, fm) in enumerate(SENSES)]
# images (§4.14): author, licence and description checked against the Commons file page as saved
img_fail = []; images = []
for im in IMAGES:
    txt = (INTAKE / "sources" / (im["fetch"] + ".txt")).read_text(encoding="utf-8")
    raw_ = (INTAKE / "sources" / (im["fetch"] + ".raw.html")).read_text(encoding="utf-8")
    ok = found(im["author_quote"], txt) and found(im["license_quote"], txt) and found(im["description_quote"], txt) and im["src"].split("/")[-1] in raw_
    if not ok: img_fail.append(im["id"])
    r_ = FR[im["fetch"]]
    images.append({k: im[k] for k in ("src", "page", "title", "author", "license", "license_url", "caption", "after_para")} |
                  {"checked": ok, "read": {"page": r_["url"], "at": r_["at"], "http": r_["http"], "files": r_["files"], "agent": r_["agent"],
                                          "author_quote": im["author_quote"], "license_quote": im["license_quote"]}})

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
                   "w": "a later composition at 'Howl and Other Poems' that composes or drops the distinction, with or without its author",
                   "resolver": f"a later capture at 'Howl and Other Poems' ({eT['addr_id']}) on Google AI Overview, seated in the Capture Registry as an observation of {SLUG_T} (§8.3)"})
kernel_T = [
 {"claim": "F7", "note": "the first dedication to Lucien Carr, removed at Carr's request (B3), not composed"},
 {"claim": "F9", "note": "the decision to add the other poems when 'Howl' proved too short (B3), not composed: the book's arrangement is absent from T"},
 {"claim": "F5", "note": "the not-guilty finding of 3 October 1957 and the 5,000 copies printed after it (B3), composed only as 'October 1957'"},
 {"claim": "F16", "note": "the criticism section of B3 (Raskin, Bergman, Snyder, Trilling, Podhoretz), referred to the card and not composed"},
 {"claim": "F30", "note": "the publisher's page dates the first publication 1965 on its first line (B2), not composed; T gives 1956"},
 {"claim": "F34", "note": "Amazon's listing dates the paperback 1 January 1959, 57 pages (B1); T composes the paperback by ISBN and price"},
]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
ledgered = sorted({a[1] for a in ARCH})
reasons = {
 1656: "read at its Part II loci on the book (§0.3, §1.4, §2.2, §2.7, §5.1–5.6, §7.3, §10.3, Appendix A.3, A.6, C.3) and at the 32 sentences of the string pass with context: the defining paper of the book's bearing",
 1652: "read at its head (THE WORK — READ THIS FIRST) and §2.4: the founding work named",
 1654: "read at §4.3–4.6: the King of May founded in the book and inherited in Pearl",
 1651: "read at its head: the Prince of Poets as the synthesis of Whitman's and Ginsberg's works",
 682: "read at §II (Rex Fraction): Pearl reproduces the book's structure; Williams and Sigil",
 69: "read at §II O Caso and its correspondence table (the Portuguese version of #682's essay, the same date; its table is the one place the correspondence is tabled, so it is ledgered beside #682)",
 1121: "read at its description and at Johannes Sigil's 'Tradition and the Individual Seismograph' (the book's own back matter): the Pocket Humans Series; 'a seed of time'",
 1715: "read at §3 (the intertexts: Ginsberg), §5 and its table of seats: the footnote, the dedication and the title Pearl takes from the book",
 1713: "read at its scope line and the reason for seating: the book a declared absence in the originals library",
 348: "read at its list of imaginary or attributed works: the homonymous title 'An Elegy for \"Howl\" and Other Poems'",
 1726: "read at Appendix B: the poem and the book traversed together at 'howl'",
 333: "read at its executive summary: the King of May mantle's character (the earliest King of May record; not a string candidate, the book not named there by its title; ledgered from the neighbouring row's reading)",
}
instances = {1717: 1715, 1665: 1726, 1671: 1726, 1690: 1726, 1681: 1654}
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
    elif dep in instances:
        v = "admitted, instance of a lineage (S4)"
        verdicts.append({"dep": dep, "strata": strata, "verdict": v, "reason": f"an instance of #{instances[dep]}'s work (a version, edition or registry copy); S4: grouped and kept in the provenance graph; the lineage keeps its earliest date", "claims": [], "candidates": cids[:40], "n_candidates": len(cids)})
    else:
        cb = [x for _, x in xs if claim_bearing(x["sentence"])]
        if cb:
            v = "admitted on the candidate sentence, not ledgered"
            verdicts.append({"dep": dep, "strata": strata, "verdict": v,
                             "reason": "a candidate sentence states something of the book (its place in a lineage, its arrangement, its routes, the traversal that took it with the poem); read at the string pass's sentence with its context; restates a ledgered lineage",
                             "quote": cb[0]["sentence"][:400], "read_at": "candidate sentences (rule: a predicating sentence of 60 characters or more outside headers, tables, metadata and citations)", "n_candidates": len(cids)})
        else:
            v = "not admitted"
            not_admitted.append({"dep": dep, "strata": strata, "n_candidates": len(cids),
                                 "reason": "the candidate sentences carry the string in a header, metadata line, table, keyword list, citation or title; no claim of a stratum's kind at the candidate grain (by the declared sentence-form rule; not read whole)"})
    vcount[v] += 1
for dep in ledgered:
    if dep not in byd:
        verdicts.append({"dep": dep, "strata": sorted(set(s for a in ARCH if a[1] == dep for s in a[7])), "verdict": "admitted, ledgered (outside the string pass)",
                         "reason": reasons.get(dep, "read at the loci ledgered") + "; not a string candidate (the book's title not in its sentence): reached by reading the neighbouring row's admitted deposits (traversal/howl/reading.json) and the hop",
                         "claims": [a[0] for a in ARCH if a[1] == dep], "candidates": [], "n_candidates": 0})
        vcount["admitted, ledgered (outside the string pass)"] += 1
hop_rows = []; hop_vc = collections.Counter()
for x in cand["H"]:
    d = x["dep"]
    verdict = ("not admitted (H): also a string candidate, read under D/R/O" if d in byd else
               "not admitted (H): term-absent hop candidate read at its title and edge; no claim on the entity")
    hop_vc[verdict.split(":")[0]] += 1
    hop_rows.append({"cand": x.get("cand_id"), "dep": d, "title": x.get("title"), "direction": x.get("direction"), "via": x.get("via_admitted"), "verdict": verdict})
hop_term_absent = sum(1 for r in hop_rows if "term-absent" in r["verdict"])
READING = {
 "row": ROW, "address": "Howl and Other Poems", "read": "2027-01-01", "reader": COMPOSER,
 "pass": "2027-01-01: D/R/O string pass over every archive text (aliases: the title with 'and' or '&', and 'Pocket Poets'); one citation hop forward and back from the deposits ledgered",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen), with the v0.11 draft amendments; entity before address (the keying rule, ruled 2026-10-07 and 2026-11-25). No O-class.",
 "rule": "admission by reading (§3.4): every candidate sentence of the string pass read (64 D, 17 R, 41 O in 16 deposits); the defining papers read at their loci on the book; verdicts for deposits outside the ledger given at the candidate sentence with its context",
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
   "The book's bearing in the archive is carried by the mantle papers of September 2026 (#1652, #1654, #1656) and by the readings of Pearl as a book set against it (#682 and #69, April 2026; #1715, 2026-10); the King of May mantle is older (#333, January 2026), its transmission chain naming 'Howl (1956)' by the poem's title.",
   "The neighbouring row rows/howl.json composes the poem and the book together (ρ = extends); this row composes the book: its publication, trial, arrangement, editions and routes, with the archive's readings of the book as a book.",
   "#1656 C.3 names the routes to the book (the publisher's clothbound page, the Internet Archive lending copy, the open parts at the Poetry Foundation and poets.org) and excludes copies posted without the publisher's leave: T's ranked pool carries the Poetry Foundation (O5) and a PDF of the book on a storage host (O7).",
   "The string pass on 'Howl and Other Poems' does not reach sentences naming 'Howl' alone that bear on the book; the poem's row reading (traversal/howl/reading.json, 30 deposits) was read for them, and its book-grain loci are ledgered here."],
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
T_obj = {"path": T_FILE, "sha256": t_sha, "words": t_words, "cards": 3,
         "words_note": f"{t_words} words in the registry's transcript after its bracketed head note, by whitespace (the book panel's image strip, ratings and storefronts and the chip lines included); 3 chips (site labels only), their '+4', '+5', '+4' sources not in the paste; two location strings of the panel and a ranked result replaced with [location removed] at intake",
         "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_T},
         "transcripts": [{"witness": "paste", "address": "Howl and Other Poems", "slug": SLUG_T, "entry": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"],
                          "axn": eT.get("axn"), "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                          "sha256": t_sha, "sha256_of": "the registry's transcript string for the entry (data/EA-WG-CAPTURES-01.json, entries[howl-and-other-poems-bare-aio-20270101].transcript), UTF-8, saved byte-identical as T1",
                          "raw": {"path": T_RAW, "sha256": sha((ROOT / T_RAW).read_bytes()), "from": "rebuild/capture-registry/intake-20270101-non-received/run-howl-and-other-poems.txt (the operator's paste, 2027-01-01 14:58 EST, location strings removed at intake; byte-identical)"},
                          "location_personalization": {"replacements": 2, "kinds": ["nearby libraries", "store distance"], "marker": "[location removed]", "record": "rebuild/capture-registry/intake-20270101-non-received/location-removal.json", "note": "the removed strings are not kept and are not to be recovered"},
                          "words": t_words, "cards": 3, "card_rail": card_rail, "chips": ["Amazon.com +4", "City Lights Booksellers & Publishers +5", "Wikipedia +4"],
                          "ordinary_results": b_o, "claims": t_claims, "path": T_FILE}]}
KO_obj = {"title": "Howl and Other Poems",
          "genre": "knowledge object in one claim space (equal-terms case, ρ = extends, §0.9, §4.1): the field's and the archive's claims ordered together by dependency and genealogy; prose without provenance in its sentences, each sentence's sources beneath it (§4.5); natural sentences under descriptive subheadings (§4.12), with the wiki layer of the v0.11 draft §4.14 (section heads and forms, links, images)",
          "status": "composed 2027-01-01 under v0.10 (#1726) with the v0.11 draft amendments; not frozen; ledger unaudited",
          "sections": sections, "sentences": ko, "images": images,
          "joins": [
            {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the entity's dependency order (§4.7): the book (¶0), its publication (¶1), the trial (¶2), its arrangement (¶3), the other poems (¶4), themes and readings (¶5), standing (¶6), the King of May and Pearl (¶7), editions and routes (¶8, list), names (¶9, list), compositions at the address (¶10)"},
            {"act": "holding together (the date of publication)", "sentences": [x["n"] for x in ko if set(x["claims"]) & {"F1", "F38"}], "claims": ["F1", "F38", "F37", "F20"], "note": "P_coh within the field: 1 November 1956 (B3), 1 October 1956 and the fall of 1956 (R1), 1956 (B2); the open block asks which"},
            {"act": "holding together (the verdict's phrase)", "sentences": [x["n"] for x in ko if set(x["claims"]) & {"F28", "F45"}], "claims": ["F28", "F45"], "note": "P_coh within the field: 'redeeming social significance' (B2) and 'redeeming social importance' (R1)"},
            {"act": "standing beside (the arrangement)", "sentences": [x["n"] for x in ko if set(x["claims"]) & {"D1656-12", "D1656-13"}], "claims": ["F7", "F9", "F39", "F46", "D1656-12", "D1656-13"], "note": "the field's account of how the book was filled and dedicated composed as received; the archive's arranged book and its society beside it"},
            {"act": "standing beside (standing and reception)", "sentences": [x["n"] for x in ko if set(x["claims"]) & {"F21", "D1656-06"}], "claims": ["F21", "D1656-06", "D1656-05", "D1656-04"], "note": "the publisher's measure of influence composed as the publisher's; the archive's order of standing after the work beside it"},
            {"act": "grading (the inheritance)", "sentences": [x["n"] for x in ko if set(x["claims"]) & {"D1656-17", "D1652-03"}], "claims": ["D1656-16", "D1656-17", "D1652-03"], "note": "the claim of inheritance composed at its stated grade: a burden, a hypothesis for reading to test, the reader free to conclude against it"}],
          "plan": {"order": ko_c, "senses": {h: [s["n"] for s in ko if s["head"] == h] for (h, _) in SENSES},
                   "marks": {"F30": "internally_inconsistent: 'first published in 1965' against 1956 on the same page (B2)"},
                   "conflicts": [], "cuts": []}}
P_obj = mkP(P, "Howl and Other Poems", {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
                                "status": "composed 2027-01-01 from the knowledge object; not frozen"})
P_obj["rail"] = rail; P_obj["body_words"] = pw
P_obj["entity"] = f"Composed under v0.10 with the v0.11 draft amendments, equal case (ρ = extends): KO_B sentences surviving {sum(1 for p in surv_pos if p)} of {len(kob)}; every field claim carried"
P_B_obj = mkP(P_B, "Howl and Other Poems", {"arm": "B (the field alone)", "genre": "the compression of L_F(B)", "status": "composed 2027-01-01; not frozen"})
P_B_obj["rail"] = rail_B; P_B_obj["body_words"] = pbw; P_B_obj["entity"] = "the field's own composition, from the field ledger alone"
KOB_obj = {"title": "Howl and Other Poems", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01; not frozen", "sentences": kob}
row["objects"] = {"T": T_obj, "KO": KO_obj, "P": P_obj, "P_B": P_B_obj, "KO_B": KOB_obj,
                  "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field composed in the field's ontology (KO_B's sentences)"},
                  "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko), "rail": LBA_rail, "note": "L(B ∪ A), the equal-terms composition (KO's sentences); key L_BA kept for the page builder"}}
row["field"] = [{"id": s["id"], "card": s["card"], "origin": s["origin"], "pool": s["pool"],
                 "fetched": ("; ".join(f"{k} sha256 {v['sha256'][:16]}" for k, v in s["files"].items()) or "no saved text") + " — " +
                            "; ".join(f"{t.get('url', '') or ', '.join(t.get('search', []))} → {t.get('result', '')}" for t in s["fetched"]["tried"])} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = {s[0]: s[3] for s in SOURCES}
row["field_by_origin"] = {
  "cards": ["B1", "B2", "B3"], "panel": ["B1", "B2", "B3"], "body_named": ["B2", "B3"], "own_pages": ["B2"], "primary_text": [], "wikipedia": ["B3", "R1", "W"],
  "census_third_party": [], "unreachable": ["W (Wikidata search HTTP 429)", "IMG3, IMG4 (Commons file pages, HTTP 429; not used)"], "title_only": [], "snippet_only": [],
  "pools": pools, "wikipedia_state": "the book's article exists: 'Howl and Other Poems' (B3, carded and body-named; its first-edition image is not on Commons); the poem's article 'Howl (poem)' (R1) carries the publication and trial at finer grain; Wikidata's entity search answered HTTP 429 and was not retried",
  "identification": {"B1": "chip site label 'Amazon.com' with ranked result 2 (same site, the Pocket Poets title) and the ISBN T names", "B2": "chip site label 'City Lights Booksellers & Publishers' with T's body ('the City Lights Booksellers & Publishers Howl hardcover page (listed around $11.17)') and a web search by site and title", "B3": "chip site label 'Wikipedia' with ranked result 1 and T's body ('the Howl and Other Poems Wikipedia entry')"},
  "note": "The chips carry site labels only; identification is by site, the ranked result, the body's naming and search, recorded per source.",
  "images": [{"id": im["id"], "page": im["page"], "fetch": FR[im["fetch"]]["url"], "http": FR[im["fetch"]]["http"], "at": FR[im["fetch"]]["at"], "files": FR[im["fetch"]]["files"], "author": im["author"], "license": im["license"]} for im in IMAGES]
               + [{"id": k, "page": FR[k]["url"], "http": FR[k]["http"], "at": FR[k]["at"], "result": "unreachable: HTTP 429; not retried; not used"} for k in ("IMG3", "IMG4") if k in FR],
  "sources": field_sources,
  "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": b_o,
                  "note": "nine results from the raw paste; none the archive's; O3 is the publisher's site (the paperback's page, URL not in the paste; carried under B2); O7 is a PDF of the book on a storage host, not fetched (#1656 C.3: copies posted without the publisher's leave are not routes); O6 and O9 are the recording of the same name; 'ranked, not composed' does not apply (no archive result)"}}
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
  "wiki_layer": {"rule": "v0.11 draft §4.14: section heads and forms; links as exact substrings; images from Commons with author and licence read from the file page as saved", "sections": len(sections), "links": sum(len(x.get("links") or []) for x in ko), "link_failures": link_fail, "images": len(images), "image_failures": img_fail, "breach": bool(link_fail or img_fail)},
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
       "T_claim_failures": t_fail, "link_failures": link_fail, "image_failures": img_fail, "links": sum(len(x.get("links") or []) for x in ko), "images": len(images), "sections": len(sections), "move_gaps": move_gaps, "move_span_failures": move_span_fail,
       "P_body_words": pw, "P_B_body_words": pbw, "KO_sentences": len(ko), "KO_B_sentences": len(kob),
       "measure": row["measure"]["v0.10"], "ko1_max_sim": round(ko1_max, 3), "blocks": seq,
       "field_claims": len(field_claims), "archive_claims": len(arch), "reading_counts": READING["counts"],
       "row_sha256": sha(out.read_bytes())}
(INTAKE / "verification.json").write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(ver, ensure_ascii=False, indent=1))
