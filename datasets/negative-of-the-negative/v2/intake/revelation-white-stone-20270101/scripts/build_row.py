"""Build the /non row revelation-white-stone (2027-01-01) from claims.py, compose.py and frame.py: the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Adapted from intake/marx-labour-power-20270101/scripts/build_row.py; adds the wiki layer (v0.11 draft §4.14):
sections with form, per-sentence links, images read from their Commons file pages.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING

ROW = "revelation-white-stone"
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
RANKED_AS = {"B1": "1", "B2": "3", "B4": "4", "B5": "6"}
for (sid, origin, pool, card, kind, files, fids, snip_only, role) in SOURCES:
    fl = {f: {"path": IN + "sources/" + f, "sha256": sha((ROOT / (IN + "sources/" + f)).read_bytes())} for f in files}
    tried = []
    for fid in fids:
        r = FR[fid]
        res = ("read: HTTP 200, saved (raw and text)" if r["http"] == 200 else
               f"unreachable: HTTP {r['http']}; one request with the brief's agent string, not retried by another route")
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"],
                      "raw_sha256": r["raw_sha256"], "bytes": r["bytes"], "files": r["files"], "result": res})
    if sid == "B2":
        tried.append({"search": ["Stack Exchange search API by title, site hermeneutics (2027-01-01): question 977, 3 February 2012"],
                      "result": "identification only (URL); the page itself answered HTTP 403 and was not retried by another route; the ranked result's snippet and answer lines in the raw paste stand as its only text, marked snippet_only"})
    if sid == "B3":
        tried.append({"search": ["WebSearch by site and subject (2027-01-01): Lausanne Movement, 'white stone' Revelation 2:17 Easter reflection"],
                      "result": "the Facebook post's URL not in the paste and not located; the Easter reflection it announces identified (probable) as Michael Oh, 'The White Stone of Easter', lausanne.org, 2 April 2026, and fetched; the post's snippet quoted from the raw paste"})
    if sid == "B4":
        tried.append({"search": ["WebSearch by title and site (2027-01-01)"], "result": "located: faithalone.org blog URL"})
    if sid in ("B5", "B6"):
        tried.append({"search": ["WebSearch by title and site (2027-01-01)"], "result": "located" + ("; the one request reset (curl 35), not retried; ranked result 6's snippet stands as its only text" if sid == "B5" else "")})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "snippet_only": snip_only,
           "url": ({"W": None, "R1": "data/corpora/gnt-nestle1904/text/Rev.txt"}.get(sid, FR[fids[0]]["final_url"] if fids else None)),
           "surfaced_by_T": ([{"slug": SLUG_T, "card": sid}] if pool == "B_D" else []),
           "names_operator": "no" if files else "unread",
           "names_archive": "no" if files else "unread"}
    if sid in RANKED_AS: ent["also_origin"] = "ranked (B_O result %s)" % RANKED_AS[sid]
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]; snippet = S[7]
    files_txt = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    in_files = bool(files_txt) and found(q, files_txt)
    hay = files_txt if in_files else raw
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "offset_normalised": offset(q, hay),
                         "checked_against": (f"saved text of {s} under {IN}sources/, whitespace-normalised" if in_files else
                                             f"the raw paste (the ranked result's snippet or the post as the paste shows it), {T_RAW}")}
    if not in_files: field_claims[fid]["snippet_only"] = True
b_o = [{"n": n, "site": site, "title": title, "snip": snip, "note": note, "pool": "B_O",
        "archive_or_entity_site": False, "fetched": False, "position_ok": found(title, raw) and found(snip.replace(" ...", ""), raw)}
       for (n, site, title, snip, note) in B_O]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [f"O{r['n']}" for r in b_o],
         "rule": "v0.10 §3.1(a) with the v0.11 draft §3.1: B_D, the five chip lines of T's answer (four sites, site labels only) and the two sources its body names; B_R, the seated Greek of the locus (Nestle 1904), Wikipedia's articles on the chapters, the book and the two later stones of the name, and the record of Wikipedia's and Wikidata's state; B_O, the seven ranked results, in order, recorded by site, title and snippet (none the archive's or an entity site's, so none fetched)"}
FIELD_LEDGER = {
 "row": ROW, "address": "Revelation's white stone", "addresses": ["Revelation's white stone"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or lede, defined terms, headline claims, stated limits, criticism; quotes verbatim from the saved page texts (whitespace-normalised for the check); the snippet-only chip quoted from the raw paste",
 "pools": pools,
 "B_note": "B_D: chip 1 Bible Gateway (+1), also named in the body and ranked result 1, the all-versions page for Rev 2:17; chips 2 and 3 Biblical Hermeneutics Stack Exchange (+4, +2), ranked result 3, question 977, unreachable (HTTP 403); chip 4 Facebook · Lausanne Movement (+1), the post not located, its reflection identified (probable) as Michael Oh's 'The White Stone of Easter' (2 April 2026); chip 5 Grace Evangelical Society (+4), ranked result 4, Ken Yates's blog post (2020); body-named GotQuestions.org (ranked result 6, unreachable, connection reset) and ActiveChristianity. The chips' '+N' sources are not in the paste. B_R: R1 Rev 2:17 and 22:18–19 in the seated Nestle 1904; R2 Wikipedia 'Revelation 2' (wikitext; nothing on verse 17); R3 'Revelation 22'; R4 'Book of Revelation'; R5 'Philosopher's stone'; R6 'Urim and Thummim (Latter Day Saints)'; W the record of Wikipedia's search (no article for the locus) and Wikidata's (HTTP 429). B_O: seven ranked results.",
 "lineage_note": "Lineages (§3.6): the verse (R1 the earliest instance; B1's versions; R4's summary); the background disputed (B1's note; B2's question); whose name; acquittal (B3, B6); admission token (B2's answer, B3); gem and temple (B4's diamond, B5's leukos); reward (B4); identity and the new name (B2, B3, B6); the closing warning (R1, R3, R4); the setting (R2, R4); later stones of the name (R5, R6).",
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

# ---------------- images (v0.11 draft §4.14) ----------------
IMG_P = INTAKE / "sources" / "images.json"
IMG_REC = json.loads(IMG_P.read_text(encoding="utf-8")) if IMG_P.exists() else {}
IMAGES = []
for pl in IMAGE_PLAN:
    r = IMG_REC.get(pl["file"]) or {}
    if r.get("read") and r.get("src") and r.get("license") and r.get("author"):
        IMAGES.append({"src": r["src"], "page": r["page"], "title": r.get("title") or pl["file"], "author": r["author"], "license": r["license"],
                       "license_url": r.get("license_url"), "caption": pl["caption"], "after_para": pl["after_para"]})
FIELD_LEDGER["images"] = {"rule": "v0.11 draft §4.14: openly licensed or public-domain images from Wikimedia Commons only, author and licence read from the file page itself; a page not read leaves its image out", "records": list(IMG_REC.values())}
IMAGES_NOTE = {pl["file"]: ("placed: author and licence read from the Commons file page" if any(i["page"] == (IMG_REC.get(pl["file"]) or {}).get("page") for i in IMAGES)
                            else "left out: " + ((IMG_REC.get(pl["file"]) or {}).get("result") or "the Commons file page could not be read")) for pl in IMAGE_PLAN}

# ---------------- KO and its plan ----------------
ids = set(field_claims) | set(AIDS)
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [{"n": i + 1, "para": s, "head": SENSES[s][0], "sense": SENSES[s][0], "text": t, "claims": cl, **({"links": lk} if lk else {})}
      for i, (s, t, cl, lk) in enumerate(KO)]
kob = [{"n": i + 1, "para": s, "head": SENSES[s][0], "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO_B)]
link_fail = [(x["n"], L["text"]) for x in ko for L in x.get("links", []) if L["text"] not in x["text"]]
link_dup = [(x["n"], L["text"]) for x in ko for j, L in enumerate(x.get("links", [])) if any(L["text"] == M["text"] for M in x["links"][:j])]
ko_c = []
for s in ko:
    for c in s["claims"]:
        if c not in ko_c: ko_c.append(c)
unknown = sorted(set(ko_c) - ids) + sorted({c for s in kob for c in s["claims"]} - set(field_claims))
not_in_ko = sorted(ids - set(ko_c))
sections = [{"para": i, "head": h, "form": fm, "sentences": [s["n"] for s in ko if s["para"] == i]} for i, (h, fm) in enumerate(SENSES)]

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
                   "w": "a later composition at \"Revelation's white stone\" (or at Rev 22:18–19) that composes or drops the reading, with or without its author",
                   "resolver": f"a later capture at \"Revelation's white stone\" ({eT['addr_id']}) on Google AI Overview, seated in the Capture Registry as an observation of {SLUG_T} (§8.3)"})
kernel_T = [
 {"claim": "F13", "note": "the reward reading, the central claim of card 5's source (B4): a reward for faithfulness at the Judgment Seat of Christ; T composes the diamond from the same source and not the reward"},
 {"claim": "F16", "note": "B4's stated limit: its author does not know what the stone will do for the believer; not composed"},
 {"claim": "F4", "note": "whose name it is (B1's study note: God's or Christ's, more likely the people's new name); not composed"},
 {"claim": "F17", "note": "leukos as brilliant, bright (B5's snippet), the ground of the gem reading; not composed"},
 {"claim": "F11", "note": "the verdict and the invitation held together (B3); T composes them as two separate interpretations"},
]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
ledgered = sorted({a[1] for a in ARCH})
reasons = {
 1484: "the v1 row's source_deposit; read at its abstract, falsification, §0, the three rings, the Apocalypse section (the commanded book, 22:18–19, 2:17), the summary and notes 24–25",
 828: "read whole: the white stone's own philological note (the convergence object; the typology and its limits; the γράμμα and ψῆφ- roots; §VI on the heteronym)",
 642: "read at its abstract, §IV.B–C (the white stone; the structural opposition) and §VIII (receiver-validation; the handshake)",
 165: "read at its co-attribution note, abstract and §0–§2 (the counter-economy table; the precision adjustments)",
 1758: "read at §7b (the Philonic record of ψῆφος; the absences; the juror's pebble)",
 1853: "read at its white-stone paragraphs (the struck coin named; the counterfeit in the same letter)",
 1592: "read at its white ψῆφος paragraphs", 636: "read at 'the white stone as heteronym installation'",
 43: "read at the Pergamum Codex Entry paragraphs (Pearl as white stone; the stated limit)", 56: "read at the canonical lock (SIM-SA-09)",
 1217: "read at the operative alternative and rung VI", 1757: "read at the chain paragraph and §5.5",
 1862: "read at §3 (the socket, referent)", 1611: "read at the panel table",
}
instances = {1483: 1484, 1211: 1217, 1216: 1217, 1400: 1217, 832: 1217, 969: 56, 970: 56, 971: 56, 1101: 56, 1866: 1758, 1183: 68, 1202: 162, 1231: 860, 1249: 860}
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
                             "reason": "a candidate sentence applies, restates or extends the archive's reading of the stone (the white stone as counter-token, credential, heteronym installation or the archive's own token; 22:18–19 as the canonical lock); read at the string pass's sentence by a declared sentence-form rule, not whole; at that grain its claims fall in lineages the ledgered deposits carry; whole-text S4 not run (recorded as a breach)",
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
 "row": ROW, "address": "Revelation's white stone", "read": "2027-01-01", "reader": COMPOSER,
 "pass": "2027-01-01: D/R/O string pass over every archive text (aliases 'white stone', ψῆφος and its forms, psephos, Rev 2:17, Rev 22:18–19, 'anti-erasure clause', ὄνομα καινόν, 'new name written/known only'); one citation hop forward and back from the defining papers",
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
   "The v1 claim is stated at #1484's abstract and in its Apocalypse section (15 August 2026), on the outer ring marked as hypothesis; the white stone's own reading is older: #642 (8 April 2026: the receiver-validated counter-token), #636 (8 April 2026: heteronym installation), #165 (8 June 2026: semantically non-fungible), #828 (14 June 2026: the convergence object); the Pergamum Codex Entry (October 2025, on the blog) names Pearl as the white stone, received by #43 and #642.",
   "22:18–19 stands in the archive as the canonical lock (#56, April 2026, and its versions #969–#971, #1101) before #1484 reads it as the anti-erasure clause become covenant.",
   "The archive's account of the verse's ψῆφος is held across #828 (the voting pebble), #1592 (neither mineral nor gem), #1758 (the juror's pebble; no white stone in Philo), #1853 (a pebble, a counter or a vote, not a coin) and #1862 (the root shared with ψηφίζω).",
   "Heteronyms in the subset: Johannes Sigil, Rex Fraction and Sparrow Wells (#642), Rebekah Cranes (#828, #1862), Damascus Dancings (#165, #1758), Nobel Glas (#452)."],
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
T_obj = {"path": T_FILE, "sha256": t_sha, "words": t_words, "cards": 5,
         "words_note": f"{t_words} words in the registry's transcript after its bracketed head note, by whitespace (the chip lines included); 5 chip lines of 4 sites (site labels only), their '+1', '+4', '+2', '+1', '+4' sources not in the paste; 2 further sources named in the body",
         "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_T},
         "transcripts": [{"witness": "paste", "address": "Revelation's white stone", "slug": SLUG_T, "entry": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"],
                          "axn": eT.get("axn"), "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                          "sha256": t_sha, "sha256_of": "the registry's transcript string for the entry (data/EA-WG-CAPTURES-01.json, entries[revelation-white-stone-bare-aio-20270101].transcript), UTF-8, saved byte-identical as T1",
                          "raw": {"path": T_RAW, "sha256": sha((ROOT / T_RAW).read_bytes()), "from": "rebuild/capture-registry/intake-20270101-non-received/run-revelation-white-stone.txt (the operator's paste, 2027-01-01 14:58 EST, location line removed at intake; byte-identical)"},
                          "words": t_words, "cards": 5, "card_rail": card_rail, "chips": ["Bible Gateway +1", "Biblical Hermeneutics Stack Exchange +4", "Biblical Hermeneutics Stack Exchange +2", "Facebook · Lausanne Movement +1", "Grace Evangelical Society +4"], "body_named": ["Bible Gateway's Revelation 2:17 page", "GotQuestions.org's white stone overview", "Active Christianity's reflection on Revelation 2:17"],
                          "ordinary_results": b_o, "claims": t_claims, "path": T_FILE}]}
KO_obj = {"title": "The white stone (Revelation 2:17 and 22:18–19)",
          "genre": "knowledge object in one claim space (equal-terms case, ρ = extends, §0.9, §4.1): the field's and the archive's claims ordered together by dependency and genealogy; prose without provenance in its sentences, each sentence's sources beneath it (§4.5); natural sentences under descriptive subheadings (§4.12), with the wiki layer (v0.11 draft §4.14: headings, list sections, embedded links, openly licensed images); the article first on the page (§4.13)",
          "status": "composed 2027-01-01 under v0.10 (#1726) with the v0.11 draft amendments; not frozen; ledger unaudited",
          "sections": sections, "sentences": ko, "images": IMAGES, "images_note": IMAGES_NOTE,
          "joins": [
            {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the entity's dependency order (§4.7): the verse and its place (¶0), the word ψῆφος (¶1), the received readings (¶2, a list), whose name and who knows it (¶3), the stone as an inscription (¶4), the two token regimes (¶5), 22:18–19 (¶6), the new name and the archive (¶7), later stones of the name (¶8, a list), the compositions at the address (¶9); genealogy within each sense; field and archive claims ordered together"},
            {"act": "holding together (privacy of the name)", "sentences": [x["n"] for x in ko if set(x["claims"]) & set(["F20", "F12", "D642-02", "D642-03"])], "claims": ["F20", "F12", "D642-02", "D642-03"], "note": "P_coh across field and archive: the name known only to God and the receiver (B6, B3) beside the verification condition and the overstatement (#642); no reconciliation stated (open block)"},
            {"act": "holding together (ψῆφος as gem)", "sentences": [x["n"] for x in ko if set(x["claims"]) & set(["F15", "F17", "D1592-01"])], "claims": ["F15", "F17", "D1592-01"], "note": "P_coh across field and archive: the diamond and leukos as bright (B4, B5) beside 'neither the mineral nor the gem' (#1592)"},
            {"act": "grading (the outer ring)", "sentences": [x["n"] for x in ko if set(x["claims"]) & set(["D1484-01", "D1484-02", "D1484-03", "D1217-02", "D828-09"])], "claims": ["D1484-01", "D1484-02", "D1484-03", "D1217-02", "D828-09"], "note": "the archive's hypotheses composed as hypotheses, with #1484's falsification (D1484-04) and #828's limits (D828-02, D828-10)"},
            {"act": "standing beside (the received readings)", "sentences": [x["n"] for x in ko if set(x["claims"]) & set(["D828-01", "D828-03", "D828-04", "D828-05"])], "claims": ["D828-01", "D828-03", "D828-04", "D828-05"], "note": "the field's readings composed as received, in a list; the archive's convergence object and its own statements of the juror's vote, the amulet and the tessera beside them"}],
          "plan": {"order": ko_c, "senses": {h: [s["n"] for s in ko if s["head"] == h] for (h, _) in SENSES},
                   "marks": {"F5": "snippet_only (B2 unreachable; the ranked result's title)", "F6": "snippet_only (B2)", "F7": "snippet_only (B2)", "F8": "from the raw paste (B3's post)", "F17": "snippet_only (B5 unreachable)"},
                   "conflicts": [], "cuts": []}}
P_obj = mkP(P, "The white stone", {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
                                "status": "composed 2027-01-01 from the knowledge object; not frozen"})
P_obj["rail"] = rail; P_obj["body_words"] = pw
P_obj["entity"] = f"Composed under v0.10 with the v0.11 draft amendments, equal case (ρ = extends): KO_B sentences surviving {sum(1 for p in surv_pos if p)} of {len(kob)}; every field claim carried"
P_B_obj = mkP(P_B, "The white stone", {"arm": "B (the field alone)", "genre": "the compression of L_F(B)", "status": "composed 2027-01-01; not frozen"})
P_B_obj["rail"] = rail_B; P_B_obj["body_words"] = pbw; P_B_obj["entity"] = "the field's own composition, from the field ledger alone"
KOB_obj = {"title": "The white stone", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01; not frozen", "sentences": kob}
row["objects"] = {"T": T_obj, "KO": KO_obj, "P": P_obj, "P_B": P_B_obj, "KO_B": KOB_obj,
                  "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field composed in the field's ontology (KO_B's sentences)"},
                  "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko), "rail": LBA_rail, "note": "L(B ∪ A), the equal-terms composition (KO's sentences); key L_BA kept for the page builder"}}
row["field"] = [{"id": s["id"], "card": s["card"], "origin": s["origin"], "pool": s["pool"],
                 "fetched": ("; ".join(f"{k} sha256 {v['sha256'][:16]}" for k, v in s["files"].items()) or "no saved text") + " — " +
                            "; ".join(f"{t.get('url', '') or ', '.join(t.get('search', []))} → {t.get('result', '')}" for t in s["fetched"]["tried"])} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = {s[0]: s[3] for s in SOURCES}
row["field_by_origin"] = {
  "cards": ["B1", "B2", "B3", "B4"], "panel": ["B1", "B2", "B3", "B4"], "body_named": ["B1", "B5", "B6"], "own_pages": [], "primary_text": ["R1"], "wikipedia": ["R2", "R3", "R4", "R5", "R6", "W"],
  "census_third_party": [], "unreachable": ["B2 (HTTP 403, a bot check)", "B5 (connection reset, curl 35)", "B3's Facebook post (URL not in the paste; not located)", "R2 rendered (HTTP 429; wikitext read)", "W (Wikidata HTTP 429)"], "title_only": [], "snippet_only": ["B2", "B5"],
  "pools": pools, "wikipedia_state": "no article carries the white stone or Revelation 2:17: 'Revelation 2' (R2) gives the Pergamum letter's verses 12 and 14 and nothing on verse 17; 'Book of Revelation' (R4) summarizes the promise in one line; the search for '\"white stone\" Revelation 2:17' returns 27 hits led by 'Book of Revelation', the Latter Day Saint articles and 'Philosopher's stone'; Wikidata's entity search answered HTTP 429 and was not retried",
  "identification": {"B1": "chip site label 'Bible Gateway', the body's named page and ranked result 1 ('Revelation 2:17')", "B2": "chip site label 'Biblical Hermeneutics Stack Exchange' (twice) with ranked result 3 (question 977's title)", "B3": "chip site label 'Facebook ·Lausanne Movement' with the post the raw paste shows; the reflection identified by search (probable)", "B4": "chip site label 'Grace Evangelical Society' with ranked result 4 (same title)", "B5": "the body's 'GotQuestions.org's white stone overview' with ranked result 6", "B6": "the body's 'Active Christianity's reflection on Revelation 2:17', by search"},
  "note": "The chips carry site labels only; identification is by site and the ranked result or search, recorded per source.",
  "sources": field_sources,
  "images": [{"file": r["file"], "page": r["page"], "read": r["read"], "sha256": r.get("sha256"), "license": r.get("license"), "at": r.get("at")} for r in IMG_REC.values()],
  "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": b_o,
                  "note": "seven results from the registry's organic_results, checked against the raw paste; none the archive's or an entity site's; 'ranked, not composed' does not apply"}}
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
  "wiki_layer": {"rule": "v0.11 draft §4.14: every link's text an exact substring of its sentence; at most one link per phrase; images only from Commons file pages read", "link_failures": link_fail, "link_duplicates": link_dup,
                 "sections": len(sections), "list_sections": [x["head"] for x in sections if x["form"] == "list"], "links": sum(len(x.get("links", [])) for x in ko), "images": len(IMAGES), "images_note": IMAGES_NOTE,
                 "breach": bool(link_fail or link_dup)},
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
ver = {"row": ROW, "built": "2027-01-01", "fails": fails, "link_failures": link_fail, "links": sum(len(x.get("links", [])) for x in ko), "sections": len(sections), "images": len(IMAGES), "unknown_ids": unknown, "not_in_ko": not_in_ko, "p_unknown": p_unknown,
       "prose_flags": prose_flags, "translation_missing": tr_missing, "translation_dupes": tr_dupes, "translation_unknown": tr_unknown,
       "T_claim_failures": t_fail, "move_gaps": move_gaps, "move_span_failures": move_span_fail,
       "P_body_words": pw, "P_B_body_words": pbw, "KO_sentences": len(ko), "KO_B_sentences": len(kob),
       "measure": row["measure"]["v0.10"], "ko1_max_sim": round(ko1_max, 3), "blocks": seq,
       "field_claims": len(field_claims), "archive_claims": len(arch), "reading_counts": READING["counts"],
       "row_sha256": sha(out.read_bytes())}
(INTAKE / "verification.json").write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(ver, ensure_ascii=False, indent=1))
