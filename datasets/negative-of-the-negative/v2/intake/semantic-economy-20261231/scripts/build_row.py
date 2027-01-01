"""Build the /non row semantic-economy (2026-12-31) from claims.py, compose.py and frame.py: the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Adapted from intake/longinus-on-the-sublime-20261117/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *

ROW = "semantic-economy"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INR = IN
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
paste = (ROOT / T_FILE).read_text(encoding="utf-8")
eT = entry(SLUG_T); eE = entry(SLUG_E)
SPEC = "EA-NEGONT-02 v0.10, #1726"
COMPOSER = "Claude (Opus 5.5), subagent, 2026-12-31"
cap_url = lambda s: f"https://www.alexanarch.org/captures/{s}/"
rec_url = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
fails = []
def sha(b): return hashlib.sha256(b).hexdigest()

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
field_sources = []
for (sid, origin, pool, card, kind, files, fids, snip_only, role) in SOURCES:
    fl = {}
    for f in files:
        p = INR + "sources/" + f
        fl[f] = {"path": p, "sha256": sha((ROOT / p).read_bytes())}
    tried = []
    for fid in fids:
        r = FR[fid]
        res = ("read: HTTP 200, saved (raw and text)" if r["http"] == 200 else
               f"unreachable: HTTP {r['http']}; one request with the brief's agent string, not retried by another route")
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"],
                      "raw_sha256": r["raw_sha256"], "bytes": r["bytes"], "files": r["files"], "result": res})
    if sid in ("B3", "B4", "B9"):
        tried.append({"search": ["WebSearch by title and site (2026-12-31), twice for B3", "the paste gives the host only"],
                      "result": "not located: the target URL is not in the paste and was not found; the card's snippet stands as its only text (§3.1(a))"})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "snippet_only": snip_only,
           "url": (FR[fids[-1]]["final_url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "card": sid}] if pool == "B_D" else []),
           "names_operator": ("yes" if sid in ("B1", "B2", "B8", "B4", "R1", "R2", "R4", "R5", "R6") else ("no" if files else "unread")),
           "names_archive": ("yes" if sid in ("B1", "B2", "B8", "R1", "R2", "R6") else ("no" if files else "unread"))}
    if sid in ("B1", "B2"): ent["also_origin"] = "body_named"
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    snippet = S[7] or fid == "F33"
    hay = paste if snippet else "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "offset_normalised": offset(q, hay),
                         "checked_against": (f"the paste (card as pasted), {T_FILE}" if snippet else
                                             f"saved text of {s} under {INR}sources/, whitespace-normalised, line-end hyphenation joined; multi-part quotes joined by ' … ', each part checked")}
    if snippet: field_claims[fid]["snippet_only"] = True
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [],
         "rule": "v0.10 §3.1(a) with the v0.11 draft §3.1: B_D, every card of T's source panel and every source its body names; B_R, the entity's own pages (semanticeconomy.org, the archive interface, the author's blog) and the Wikipedia record; B_O, the ranked results beneath the composition, none recorded (the paste ends on the source panel's 'More search results' and the footer)"}
FIELD_LEDGER = {
 "row": ROW, "address": "semantic economy", "addresses": ["semantic economy"], "extracted": "2026-12-31",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits, falsification conditions; quotes verbatim from the saved page texts (whitespace-normalised for the check, PDF line-end hyphenation joined; multi-part quotes joined by ' … ', each part checked); snippet-only cards quoted from the paste",
 "pools": pools,
 "B_note": "B_D: the nine cards of T's source panel as pasted (B1 #18 PDF at alexanarch.org, also named in the body; B2 the Institute's disambiguation page, also named in the body; B3 Sigil on Medium, not located; B4 #18 at Academia.edu, not located; B5 Satell, Digital Tonto, also the chip 'Digital Tonto +1'; B6 Tyson Chen; B7 Grady, Unvarnished, also the chip 'Unvarnished | Patrick Grady +1'; B8 #291 on crimsonhexagonal.org; B9 #291 at Academia.edu, not located). The chips' '+1' sources are not in the paste. B_R: semanticeconomy.org's home, framework, library and position pages (R1–R4), the author's blog post of card 3's title (R5), the archive interface's room (R6), and Wikipedia's record (W). B_O: none recorded.",
 "lineage_note": "Lineages (§3.6): what it is (B8, B9, B2); not a metaphor; the accounting cycle; the categories; inside and across; Gamma and the operator sets; the phrase and the framework; the phrase's uses; success and attribution; predictions and falsifiers; the Institute; the Constitution; the business homonym (B5); the executable-semantics homonym (B6, B2); semantic capacity (B7); compositions at the term; the author and the dates; the encyclopedia. B1 and B4 are one work (#18); B8 and B9 one work (#291); R2 is one lineage with #1644.",
 "pages": f"saved files under {INR}sources/ (raw response and text per source; sha256 of each in sources/fetch-records.json)",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}}

# ---------------- archive ledger ----------------
arch = []
for (aid, dep, locus, q, claim, kind, mod, strata, kern, lin) in ARCH:
    d = REGD[dep]; f = d["full_text_path"].lstrip("/")
    txt = deposit_text(f)
    ok = found(strip_md(q), txt)
    if not ok: fails.append(("archive", aid))
    creator = d.get("creator") or d.get("creators")
    if isinstance(creator, list): creator = "; ".join(c if isinstance(c, str) else c.get("name", "") for c in creator)
    arch.append({"id": aid, "dep": dep, "record": "deposit", "axn": d.get("axn"), "claim": claim, "kind": kind, "modality": mod,
                 "strata": strata, "locus": locus, "quote": q, "kernel": kern, "const": False, "lineage": lin, "date": d.get("date"),
                 "title": d.get("title"), "creator": creator, "file": f, "offset_normalised": offset(strip_md(q), txt),
                 "quote_ok": ok, "quote_check": "verbatim in the deposit text (whitespace-normalised; markdown emphasis stripped)",
                 "url": rec_url(dep)})
for (cid, slug, fld, q, claim, kind, mod, kern, lin) in CAP:
    e = entry(slug)
    ok = found(q, entry_text(slug))
    if not ok: fails.append(("cap", cid))
    parent = e.get("_parent")
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": cap_url(parent or slug) + (f"#{slug}" if parent else ""), "label": "Capture Registry"},
                 "surface": {"url": cap_url(parent or slug) + (f"#{slug}" if parent else "")},
                 "claim": claim, "kind": kind, "modality": mod, "strata": ["D"], "locus": f"{slug}, {fld}", "quote": q,
                 "kernel": kern, "const": False, "lineage": lin, "date": e.get("date"),
                 "title": f"Capture Registry (EA-WG-CAPTURES-01), {'observation' if parent else 'entry'} {slug} ({e.get('obs_id')})" + (f" of entry {parent}" if parent else ""),
                 "creator": "Lee Sharks (the registry)", "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": ok,
                 "quote_check": "within the entry's or observation's reading, analysis, findings, d, per_note fields as loaded (whitespace-normalised)"})
AIDS = {c["id"]: c for c in arch}

# ---------------- KO and its plan ----------------
ids = set(field_claims) | set(AIDS)
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [{"n": i + 1, "para": s, "head": SENSES[s], "sense": SENSES[s], "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO)]
kob = [{"n": i + 1, "para": s, "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO_B)]
ko_c = []
for s in ko:
    for c in s["claims"]:
        if c not in ko_c: ko_c.append(c)
unknown = sorted(set(ko_c) - ids) + sorted({c for s in kob for c in s["claims"]} - set(field_claims))
not_in_ko = sorted(ids - set(ko_c))
sections = [{"para": i, "head": h, "sentences": [s["n"] for s in ko if s["para"] == i]} for i, h in enumerate(SENSES)]

def unquoted(t): return re.sub(r'"[^"]*"|“[^”]*”', '', t)
prose_flags = []
def pcheck(label, t):
    u = unquoted(t)
    for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b"):
        if re.search(pat, u, re.I): prose_flags.append((label, pat, t[:80]))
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
# L_BA's per-source cards (build_non.lineage_rail): one per source, keyed '#N' for a deposit, the field id otherwise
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

def mkP(p, title, extra, name_prefix):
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
body = paste.split("[SYSTEM]", 1)[1].split("[SOURCE CARDS]", 1)[0]
t_words = len(body.split())
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, paste)]
card_rail = [{"n": c["n"], "site": c["site"], "title": c.get("title"), "rel": c.get("rel"), "note": c.get("note")} for c in eT["cite_list"]]

# moves
moves = []
for (mv, span, mtype, ans) in MOVES:
    ko_at = [s["n"] for s in ko if set(s["claims"]) & set(ans)]
    moves.append({"move": mv, "span": span, "type": mtype, "answered_by": ans, "ko": ko_at})
move_gaps = [m["move"] for m in moves if m["answered_by"] and not m["ko"]]
move_span_fail = [m["move"] for m in moves if not found(m["span"], paste)]

# kernel (composer-written, §8.2 pending): every archive claim composed in the KO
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
                   "w": "a later composition at 'semantic economy' that composes or drops the distinction, with or without its author",
                   "resolver": "a later capture at 'semantic economy' (ADDR-6ed9f1f4f647) on Google AI Overview, seated in the Capture Registry as an observation of semantic-economy-aio-20260928 (§8.3; #1644's return spine)"})
kernel_T = [
 {"claim": "F4", "note": "the framework's claim of the accounting system and not the phrase, on card 1 (B1), not composed; T composes the phrase as a genus over three frameworks"},
 {"claim": "F10", "note": "'They are not the same object', the first line of card 2 (B2), which T names; T gives one definition over the three"},
 {"claim": "F14", "note": "the disambiguation page's limit (it challenges no framework in its domain), not composed"},
 {"claim": "F22", "note": "Satell's advantage 'not on those who best reduce informational costs', composed by T as networks that 'lower transaction costs' (force raised / substituted reading)"},
 {"claim": "F33", "note": "card 7 marked 'Missing: economy'; T's takeaway stands beside it"},
 {"claim": "F37", "note": "the Capital Operator Stack on card 8 (B8), not composed"},
 {"claim": "F38", "note": "Gamma on card 8 (B8) and card 1 (B1), not composed"},
]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
ledgered = sorted({a[1] for a in ARCH})
in_field = {18: "B1 and B4 (#18, the accounting paper: cards 1 and 4)", 291: "B8 and B9 (#291, the diagnostic framework: cards 8 and 9)"}
instances = {968: 54, 350: 87, 1127: 87, 88: 87, 715: 87, 82: 87, 1430: None}
instances = {k: v for k, v in instances.items() if v}
reasons = {
 18: "carried in the field (§3.1(a): a source in B_D is carried once, in B_D)", 291: "carried in the field",
 1644: "the defining packet: read whole; D (definition, relation, identity rule, part/whole, attribution discipline, the audit of 28 September), R (Johannes Sigil; the Institute)",
 113: "read whole: the boundary with Gebendorfer's Semantic Economics; the founding claim; the date 'since January 2025'",
 84: "read whole: the fork audit (no private detail carried; the downstream author is not named in the row)",
 205: "read whole: the author page of 1 January 2026, the early term set and date",
 704: "read whole: the disambiguation deposit (April 2026), earlier version of B2, its dating and its subdomain reading",
 1430: "read whole: the SignalRupture disambiguation", 727: "read at its header and §0 (the political-economy bridge)",
 247: "read at §V and §XI and the captured replacement (PROBE-RESULT-004)", 240: "read at its core finding (PROBE-RESULT-005)",
 213: "read at its registry table (terms 'owned')", 260: "read at the disambiguation table and §1.1 (the Institute)",
 87: "read at the front matter, Part I, ch. 18 and ch. 24 (the Constitution's book, by Rev. Ayanna Vox); not whole",
 54: "read at its claim block (the attribution scar)", 232: "read at §1.1 (the probes' falsifier)", 623: "read at its abstract",
 1371: "read at its disambiguation table", 533: "read at its abstract (Johannes Sigil's reading of Grady)",
}
META = re.compile(r"^\s*(\*\*)?(Framework|Room|Domain|Status|Keywords?|Affiliation|Series|Institution|Hex|Parent|Related)\b|^\s*[|{#\[]|^\s*- \*\*|\"@|DOI:|zenodo\.org|^\s*\(", re.I)
def claim_bearing(s):
    if META.search(s): return False
    if len(s) < 60: return False
    return bool(re.search(r"\b(is|are|was|were|names|means|describes|defines|develop\w*|extracts?|produces?|tracks?|claims?|holds?|reads?|treats?|operates?|becomes?|provides?)\b", s))
byd = collections.defaultdict(list)
for k in "DRO":
    for x in cand[k]: byd[x["dep"]].append((k, x))
verdicts = []; not_admitted = []
vcount = collections.Counter()
for dep in sorted(byd):
    xs = byd[dep]; strata = sorted({k for k, _ in xs})
    cids = [x["cand_id"] for _, x in xs]
    if dep in ledgered or dep == 533:
        v = "admitted, ledgered"; r = reasons.get(dep, "read at the loci ledgered")
        verdicts.append({"dep": dep, "strata": sorted(set(strata) | set(s for a in ARCH if a[1] == dep for s in a[7])), "verdict": v, "reason": r,
                         "claims": [a[0] for a in ARCH if a[1] == dep], "candidates": cids[:40], "n_candidates": len(cids)})
    elif dep in in_field:
        v = "admitted, carried in the field"
        verdicts.append({"dep": dep, "strata": strata, "verdict": v, "reason": reasons[dep] + "; " + in_field[dep], "claims": [], "candidates": cids[:40], "n_candidates": len(cids)})
    elif dep in instances:
        v = "admitted, instance of a ledgered lineage (S4)"
        verdicts.append({"dep": dep, "strata": strata, "verdict": v, "reason": f"an instance of #{instances[dep]}'s work or lineage (a version, edition or restatement); S4: grouped and kept in the provenance graph; the lineage keeps its earliest date", "claims": [], "candidates": cids[:40], "n_candidates": len(cids)})
    else:
        cb = [x for _, x in xs if claim_bearing(x["sentence"])]
        if cb:
            v = "admitted on the candidate sentence, not ledgered"
            verdicts.append({"dep": dep, "strata": strata, "verdict": v,
                             "reason": "a candidate sentence applies, restates or extends the framework (an application of its categories to a case, a restatement of its definition, or the term in an argument); read at the string pass's sentences by a declared sentence-form rule, not whole; at that grain its claims fall in lineages the ledgered deposits carry; whole-text S4 not run (recorded as a breach)",
                             "quote": cb[0]["sentence"][:400], "read_at": "candidate sentences (rule: a predicating sentence of 60 characters or more outside headers, tables, metadata and citations)", "n_candidates": len(cids)})
        else:
            v = "not admitted"
            not_admitted.append({"dep": dep, "strata": strata, "n_candidates": len(cids),
                                 "reason": "the candidate sentences carry the term in a header, metadata line, table, keyword list, citation or link; no claim of a stratum's kind at the candidate grain (by the declared sentence-form rule; not read whole)"})
    vcount[v] += 1
hop_rows = []; hop_vc = collections.Counter()
dro_deps = set(byd)
for x in cand["H"]:
    d = x["dep"]
    if d in dro_deps:
        verdict = "not admitted (H): also a string candidate, read under D/R/O"
    else:
        verdict = "not admitted (H): term-absent hop candidate read at its title and edge; no claim on the entity"
    hop_vc[verdict.split(":")[0]] += 1
    hop_rows.append({"cand": x.get("cand_id"), "dep": d, "title": x.get("title"), "direction": x.get("direction"), "via": x.get("via_admitted"), "verdict": verdict})
hop_term_absent = sum(1 for r in hop_rows if "term-absent" in r["verdict"])
READING = {
 "row": ROW, "address": "semantic economy", "read": "2026-12-31", "reader": COMPOSER,
 "pass": "2026-12-31: D/R/O string pass over every archive text (aliases 'semantic economy', 'semanticeconomy.org', 'political economy of meaning'); one citation hop forward and back from the deposits ledgered or carried in the field",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen), with the v0.11 draft amendments; entity before address (the keying rule, ruled 2026-10-07 and 2026-11-25). No O-class: the field sources the entity's class as a 'political economy of meaning', the framework's own alias, searched as an alias.",
 "rule": "admission by reading (§3.4): the defining papers and the ledgered deposits read whole or at the loci recorded; the remaining candidates read at the candidate sentence by a declared sentence-form rule (recorded as a breach of §3.4 at scale)",
 "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "counts": {"string_pass_deposits": len(byd), "D_sentences": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}),
            "R_sentences": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}), "O_direct_sentences": len(cand["O"]),
            "O_deposits": len({x['dep'] for x in cand['O']}), "O_class_sentences": 0, "verdicts": dict(vcount),
            "hop_candidates": len(cand["H"]), "hop_term_absent_rows": hop_term_absent, "hop_verdicts": dict(hop_vc),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "note": "The framework is the archive's central one and its string stands in 896 deposits; only the defining papers and the ledgered deposits were read whole or at their loci.",
 "deposits": {"ledgered": sorted(set(ledgered) | {533}), "in_field": sorted(in_field), "instances": instances},
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": json.loads((TR / "config.json").read_text())["hop_from"], "candidates": len(cand["H"]), "admitted": [], "rows": hop_rows},
 "lineages": [{"lineage": l, "claims": cl,
               "instances": sorted({AIDS[c]["dep"] for c in cl if c in AIDS and isinstance(AIDS[c]["dep"], int)} | ({18} if any(field_claims.get(c, {}).get("source") in ("B1", "B4") for c in cl) else set()) | ({291} if any(field_claims.get(c, {}).get("source") in ("B8", "B9") for c in cl) else set())),
               "earliest": earliest(cl)} for l, cl in lin_claims.items()
              if any((c in AIDS and isinstance(AIDS[c]["dep"], int)) or field_claims.get(c, {}).get("source") in ("B1", "B4", "B8", "B9") for c in cl)],
 "observations": [
   "The defining packet is #1644 (28 September 2026); the earlier defining statements are #291 (11 January 2026) and #18 (20 February 2026), both carried in the field because T's panel cards them.",
   "The archive dates the framework in five ways across its records (2025; January 2025; 2024–2025 for the term; December 2025; 1 January 2026 in the registry's key); all are carried (§4.4 P_coh) and the question is open.",
   "The archive restates its own relation to the phrase: 'coined' and terms 'owned' (January 2026) against 'has never claimed the phrase' (September 2026); five uses 'not in competition' (February 2026) against 'several independent histories' (September 2026); success as 'invisible incorporation' against 'reincorporation, not treatment success'. These loci ground ρ = revises.",
   "Heteronyms in the subset: Johannes Sigil (co-author of #18; #533), Rev. Ayanna Vox (#87; the public register of #1430), Rex Fraction (the Institute's commercial voice). The KO names them where the record names them."],
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
from frame import frame
row = frame(eT, eE, field_claims, AIDS, READING["counts"], len(field_claims), len(arch))
for L in row["ontology"]["case"]["loci"] + row["ontology"]["rho_homonym"]["loci"]:
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", L["dep"], L["locus"]))
def L_text(sents): return " ".join(s["text"] for s in sents)
T_obj = {"path": T_FILE, "sha256": t_sha, "words": t_words, "cards": 9,
         "words_note": f"{t_words} words in the answer body by whitespace, from its first sentence through the disclaimer (the chips' lines included, the [SOURCE CARDS] block excluded); 9 cards in the source panel as pasted, with 'People also ask'; two chips in the body ('Digital Tonto +1', 'Unvarnished | Patrick Grady +1')",
         "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_E},
         "transcripts": [{"witness": "paste", "address": "semantic economy", "slug": SLUG_T, "entry": SLUG_E, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"],
                          "axn": eT.get("axn"), "date": "2026-12-25", "surface": "Google AI Overview", "auth": "signed out, incognito",
                          "sha256": t_sha, "sha256_of": "the registry's transcript string for the observation (data/EA-WG-CAPTURES-01.json, entries[semantic-economy-aio-20260928].observations[OBS-4ccaaa0fa6ac].transcript), UTF-8, saved byte-identical as T1",
                          "raw": {"path": T_RAW, "sha256": sha((ROOT / T_RAW).read_bytes()), "from": "rebuild/capture-registry/intake-20261225-aio-circuit-midst-lee-sharks/run-semantic-economy.txt (the operator's paste as given, 2026-12-25 18:26 EST)"},
                          "words": t_words, "cards": 9, "card_rail": card_rail, "chips": ["Digital Tonto +1 (after the Main Frameworks)", "Unvarnished | Patrick Grady +1 (after the Practical Takeaway)"],
                          "ordinary_results": [], "ordinary_results_note": "the raw paste records none: it runs from the tab row to the source panel's 'More search results' and the footer",
                          "claims": t_claims, "path": T_FILE}]}
KO_obj = {"title": "Semantic Economy",
          "genre": "knowledge object in the archive's ontology (ρ = revises, §1.2a: 'composed in the archive's ontology by definition'), with the phrase's other occupants composed inside ρ_homonym = disambiguates (v0.11 draft §1.2a); prose without provenance in its sentences, each sentence's sources beneath it (§4.5); natural sentences under descriptive subheadings (§4.12); the article first on the page (§4.13)",
          "status": "composed 2026-12-31 under v0.10 (#1726) with the v0.11 draft amendments; not frozen; ledger unaudited",
          "sections": sections, "sentences": ko,
          "joins": [
            {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the archive's dependency order (§4.7): what it is (¶0), the cycle and its categories (¶1), Gamma and the operator sets (¶2), the phrase's other uses, each composed in its own terms (¶3), how the archive tells them apart (¶4), the archive's restatements of its own entity (¶5, the loci of ρ = revises), the Constitution and the Institute (¶6), a fork (¶7), predictions and falsifiers (¶8), the compositions at the term (¶9), the encyclopedia (¶10); genealogy within each sense"},
            {"act": "holding together (the dates)", "sentences": [28], "claims": ["D205-01", "D247-02", "D704-01", "D113-04", "D1644-24", "CAP-6-01"], "note": "P_coh within the archive: five datings of the framework or its term, each with its record; no reconciliation stated (open block)"},
            {"act": "holding together (the Constitution's date)", "sentences": [35], "claims": ["F52", "D87-04", "D84-04"], "note": "three dates of the enacted version, each with its record; open block"},
            {"act": "revising (the relation to the phrase)", "sentences": [29, 30], "claims": ["D247-01", "D213-01", "D260-01", "D1644-04", "F46", "F5", "D1644-03", "D1644-15"], "note": "ρ = revises: the archive's earlier statements composed with their dates beside the later ones; neither marked wrong at its date"},
            {"act": "revising (success and attribution)", "sentences": [31, 32], "claims": ["F8", "F49", "D1644-23", "CAP-3-01"], "note": "ρ = revises: success by incorporation without attribution beside the later attribution discipline and the grain rule"},
            {"act": "disambiguating (the homonyms)", "sentences": [13, 14, 15, 16, 17, 18, 19, 20, 21], "claims": ["F22", "F27", "D704-02", "D1644-20", "D1644-18", "D113-01", "D1430-01", "F31"], "note": "ρ_homonym = disambiguates: each other occupant composed in its own terms, with its author and date, and the archive's distinction stated beside it (§4.4 P_coh: rivals stay distinct objects)"},
            {"act": "holding together (Chen)", "sentences": [16, 27], "claims": ["D704-02", "F15"], "note": "#704's 'could be integrated as a subdomain' beside the page's 'adjacent application' and #1644's 'prior uses remain prior uses'; open block"}],
          "plan": {"order": ko_c, "senses": {h: [s["n"] for s in ko if s["head"] == h] for h in SENSES},
                   "marks": {"D704-02": "superseded_in_source? — not marked: the page (B2) restates the relation as 'adjacent application' without withdrawing #704 (open block)",
                             "F5": "restated by the archive (D1644-03, D1644-15); carried with its date (ρ = revises)"},
                   "conflicts": [], "cuts": []}}
P_obj = mkP(P, "Semantic Economy", {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the archive's ontology; it faces on the card",
                                    "status": "composed 2026-12-31 from the knowledge object; not frozen"}, "P")
P_obj["lede"]["text"] = P["lede"][0]
P_obj["rail"] = rail; P_obj["body_words"] = pw
P_obj["entity"] = f"Composed under v0.10 with the v0.11 draft amendments, archive composition (ρ = revises; ρ_homonym = disambiguates): KO_B sentences surviving {sum(1 for p in surv_pos if p)} of {len(kob)}; every field claim carried"
P_B_obj = mkP(P_B, "Semantic economy", {"arm": "B (the field alone)", "genre": "the compression of L_F(B)", "status": "composed 2026-12-31; not frozen"}, "P_B")
P_B_obj["rail"] = rail_B; P_B_obj["body_words"] = pbw; P_B_obj["entity"] = "the field's own composition, from the field ledger alone"
KOB_obj = {"title": "Semantic economy", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2026-12-31; not frozen", "sentences": kob}
row["objects"] = {"T": T_obj, "KO": KO_obj, "P": P_obj, "P_B": P_B_obj, "KO_B": KOB_obj,
                  "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field composed in the field's ontology (KO_B's sentences)"},
                  "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko), "rail": LBA_rail, "note": "the composition in the archive's ontology (KO's sentences); key L_BA kept for the page builder"}}
row["field"] = [{"id": s["id"], "card": s["card"], "origin": s["origin"], "pool": s["pool"],
                 "fetched": "; ".join(f"{k} sha256 {v['sha256'][:16]}" for k, v in s["files"].items()) + " — " +
                            "; ".join(f"{t.get('url', '')} → {t.get('result', '')}" for t in s["fetched"]["tried"])} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = {s[0]: s[3] for s in SOURCES}
row["field_by_origin"] = {
  "cards": [s["id"] for s in field_sources if s["origin"] == "card"], "panel": [s["id"] for s in field_sources if s["origin"] == "card"],
  "body_named": ["B1", "B2", "B5 (Satell named)", "B7 (chip)"], "own_pages": ["R1", "R2", "R3", "R4", "R5", "R6"], "wikipedia": ["W"],
  "census_third_party": [], "unreachable": ["B3", "B4", "B9", "Wikidata (HTTP 429)"], "title_only": [], "snippet_only": ["B3", "B4", "B9"],
  "pools": pools, "wikipedia_state": "no article: 'Semantic_economy' raw answered HTTP 404 (2026-12-31); the search API for the quoted phrase returned totalhits 0; Wikidata's entity search answered HTTP 429 and was not retried",
  "identification": {"B2": "the card's title, date (Apr 26, 2026) and opening line identify /disambiguation; the site root is R1", "B6": "found through the site's sitemap", "B7": "found through the publication's archive page", "B8": "the work page of #291 (/works/005e)", "B1": "the archive's papers path for AXN:013F"},
  "note": "B1 and B4 are one work (#18), B8 and B9 one work (#291); each pair is one lineage with one card on the rail (§5.2).",
  "sources": field_sources,
  "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": [],
                  "note": "none recorded: the raw paste (T1-raw) runs from the tab row through the Overview and its source panel to 'More search results' and the footer; no ranked results were pasted"}}
row["delta"]["alignment"]["moves"] = moves
row["kernel"] = kernel; row["kernel_T"] = kernel_T
row["ontology"]["translation"] = tr_rows; row["ontology"]["translation_by_claim"] = by_claim
m = {"surviving": sum(1 for p in surv_pos if p), "of": len(kob), "positions": surv_pos}
row["measure"] = {"rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
                  "v0.10": m, "v0.9": m,
                  "opening_run": {"rule": "v0.10 §5.10: the field-only KO's sentences as the KO's opening run in their own order", "breach": opening_breach},
                  "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
                             "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3},
                  "max_similarity": [round(r, 3) for (r, _) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
                  "key_note": "measure stored under 'v0.10' and again under 'v0.9', which the page builder reads"}
row["status"]["checks"] = {
  "coverage": {"rule": "§5.1: every ledger claim appears in the KO", "missing": not_in_ko, "breach": bool(not_in_ko)},
  "kernel_coverage": {"rule": "§5.2: each carried source's kernel claims appear in the KO body or on the rail", "missing": sorted(k for k, c in field_claims.items() if c["kernel"] and k not in set(ko_c)) + sorted(c["id"] for c in arch if c["kernel"] and c["id"] not in set(ko_c)), "breach": False},
  "opening_run": {"rule": "§5.10", "breach": opening_breach},
  "reversibility": {"rule": "§5.9: the received column recovers every field claim verbatim with source and locus", "ok": reversible, "breach": not reversible},
  "translation": {"missing": tr_missing, "duplicates": tr_dupes, "unknown_archive_ids": tr_unknown},
  "length": {"rule": "§4.8: compression body ≤ 350 words", "P_body_words": pw, "P_B_body_words": pbw, "breach": pw > 350},
  "prose": {"rule": "the briefs' prose rules (no 'not X but Y', ', not', 'rather than', 'instead of' outside quotations)", "flags": prose_flags, "breach": bool(prose_flags)},
  "reverse_entailment": "§5.3 not run by two raters (one composer); not run",
  "reproducibility": "§5.6 not run (one realization by one composer)",
  "extraction_audit": "§3.8 not run: ledgers unaudited (one extractor)",
  "corrective": {"rule": "§4.11-style correction table built on T's moves (no N)", "gaps": move_gaps, "span_failures": move_span_fail},
  "quotes": {"field": f"{sum(1 for c in field_claims.values() if c['quote_ok'])}/{len(field_claims)} verified by script against the saved texts or the paste",
             "archive": f"{sum(1 for c in arch if c['quote_ok'])}/{len(arch)} verified against the deposit texts and the registry",
             "T": f"{len(T_CLAIMS) - len(t_fail)}/{len(T_CLAIMS)} T claims found in the transcript"}}
row["status"]["ledger"] = f"unaudited (§3.8: one extractor per ledger); field quotes {row['status']['checks']['quotes']['field']}; archive quotes {row['status']['checks']['quotes']['archive']}"
row["composition_v09"] = row["composition"]

out = V2 / "rows" / f"{ROW}.json"
out.write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

ver = {"row": ROW, "built": "2026-12-31", "fails": fails, "unknown_ids": unknown, "not_in_ko": not_in_ko, "p_unknown": p_unknown,
       "prose_flags": prose_flags, "translation_missing": tr_missing, "translation_dupes": tr_dupes, "translation_unknown": tr_unknown,
       "T_claim_failures": t_fail, "move_gaps": move_gaps, "move_span_failures": move_span_fail,
       "P_body_words": pw, "P_B_body_words": pbw, "KO_sentences": len(ko), "KO_B_sentences": len(kob),
       "measure": row["measure"]["v0.10"], "ko1_max_sim": round(ko1_max, 3), "blocks": seq,
       "field_claims": len(field_claims), "archive_claims": len(arch), "reading_counts": READING["counts"],
       "row_sha256": sha(out.read_bytes())}
(INTAKE / "verification.json").write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(ver, ensure_ascii=False, indent=1))
