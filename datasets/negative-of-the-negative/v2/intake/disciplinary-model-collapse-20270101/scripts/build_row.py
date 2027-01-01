"""Build the /non row disciplinary-model-collapse (2027-01-01) from claims.py, compose.py and frame.py: the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Adapted from intake/longinus-on-the-sublime-20261117/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *

ROW = "disciplinary-model-collapse"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INR = IN
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
paste = (ROOT / T_FILE).read_text(encoding="utf-8")
eT = entry(SLUG_T); eE = entry(SLUG_E)
SPEC = "EA-NEGONT-02 v0.10, #1726"
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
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
    if sid == "B2":
        tried.append({"search": ["WebSearch by site and subject (2027-01-01): 'PhilArchive model collapse academic research AI citation epistemic collapse'; 'philarchive.org AI-generated articles humanities epistemic degradation knowledge collapse provenance'", "the paste gives the site label only, twice"],
                      "result": "not located: no title or snippet in the paste, no page identifiable as the card's, PhilArchive's search refused (HTTP 403); no text stands for it (§3.1(a))"})
    if sid in ("B4", "B5"):
        tried.append({"search": ["WebSearch 2027-01-01: " + ("'Toloka model collapse blog'" if sid == "B4" else "'Times Higher Education AI literature review tools favour well-cited papers model collapse'")],
                      "result": "located by " + ("site and subject (the card gives the site label only)" if sid == "B4" else "outlet and the body's claim")})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "snippet_only": snip_only,
           "url": (FR[fids[-1]]["final_url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "card": sid}] if pool == "B_D" else []),
           "names_operator": ("yes" if sid in ("B6", "R1", "R2") else ("no" if files else "unread")),
           "names_archive": ("yes" if sid in ("B6", "R1", "R2") else ("no" if files else "unread"))}
    if sid == "B3": ent["also_pool"] = "B_O (ranked result 2), carried once in B_D"
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    snippet = S[7]
    hay = paste if snippet else "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "offset_normalised": offset(q, hay),
                         "checked_against": (f"the paste (card as pasted), {T_FILE}" if snippet else
                                             f"saved text of {s} under {INR}sources/, whitespace-normalised, line-end hyphenation joined; multi-part quotes joined by ' … ', each part checked")}
    if snippet: field_claims[fid]["snippet_only"] = True
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [f"O{r['n']}: {r['site']} — {r['title']}" for r in (eT.get("organic_results") or [])],
         "rule": "v0.10 §3.1(a) with the v0.11 draft §3.1: B_D, every chip of T's answer and every source its body names; B_R, the entity's own pages (the defining record's page and its identifier page) and the Wikipedia and Wikidata records; B_O, the ranked results beneath the composition, recorded by site, title and snippet (none the archive's or the entity's own, so none fetched)"}
FIELD_LEDGER = {
 "row": ROW, "address": "disciplinary model collapse", "addresses": ["disciplinary model collapse"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits, falsification conditions; quotes verbatim from the saved page texts (whitespace-normalised for the check, PDF line-end hyphenation joined; multi-part quotes joined by ' … ', each part checked); snippet-only cards quoted from the paste",
 "pools": pools,
 "B_note": "B_D: the five chips of T's answer as pasted (B1 Nature, 'Nature +3'; B2 PhilArchive, 'PhilArchive +1' and 'PhilArchive', site label only, not located; B3 IBM, 'IBM +2', also ranked result 2; B4 Toloka, 'Toloka +4') and the two sources its body names (B5 Times Higher Education; B6 the leesharks datasets on Hugging Face). The chips' '+N' sources are not in the paste. B_R: the record page of #1574 (R1), its identifier page (R2), and the Wikipedia and Wikidata records (W). B_O: the ranked results of the paste, recorded in row.field_by_origin.pool_ranked.",
 "lineage_note": "Lineages (§3.6): what it is (B6, R2, #1574 §7); the author and the record (B6, R1); the measurement (B6, R1, #1574); grade and limits (R2, #1574); model collapse, the received term (B1, B3, B4, B5; IBM's and Toloka's restatements one lineage with Nature's kernel); the tails go first (B1, B4, #1574); provenance and remedies (B1, B4, B5); AI-mediated research tools (B3); citation collapse (B5); substrates (B6, #1611); the encyclopedia (W). B6's two files are one source (the author's datasets); R1 and R2 are the defining record's own pages, one lineage with #1574.",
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
body = paste.split("]\n\n", 1)[1]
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
                   "w": "a later composition at 'disciplinary model collapse' that composes or drops the distinction, with or without its author",
                   "resolver": "a later capture at 'disciplinary model collapse' (ADDR-b4b59f988da5) on Google AI Overview, seated in the Capture Registry as an observation of disciplinary-model-collapse-bare-aio-20270101 (§8.3)"})
kernel_T = [
 {"claim": "F19", "note": "citation collapse named by David Joyner (B5); T composes the process under its own heading, the author dropped for the outlet"},
 {"claim": "F21", "note": "Joyner's 'potential result', composed by T as a present effect (force raised)"},
 {"claim": "F22", "note": "Joyner's limit, the author as filter, not composed"},
 {"claim": "F14", "note": "Toloka's limit (replacement against accumulation), not composed"},
 {"claim": "F26", "note": "the dataset row's source, #1574, not composed; T names the datasets and not the paper"},
 {"claim": "F4", "note": "early and late collapse: T composes the early stage only ('early-stage AI model collapse')"}
]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
ledgered = sorted({a[1] for a in ARCH})
in_field = {}
instances = {1803: 1742, 1747: 1746, 1665: 1726, 1671: 1726, 1690: 1726}
reasons = {
 1574: "the defining paper: read whole (the paper §§1–10; the attached objects at their heads and the register of reports); D (definition, gloss, measurement, mechanism, signature, frames, limits, version), R (provenance erasure; machine-mediated reception)",
 1611: "read at the model-collapse case and its exclusion paragraph and the dataset paragraph: D (the disciplinary path; observed in the composition layer), R/O (one regime across substrates)",
 1714: "read at §8 whole (the discovery-layer extension, its condition, the tails, the inverse of provenance from others)",
 1742: "read at §9.11 whole and its neighbours §9.10, §9.12 (the chain; the operator's sentence); v2.0 (#1803) repeats §9.11 verbatim",
 1745: "read at §9.3–§9.4 (the term restated; the developmental description; the limit; the four instruments)",
 1746: "read at §5.1–§5.2 (the term applied to biblical criticism; the captures' limit); #1747 repeats the sentence",
 1726: "the specification: read §0–§11 whole and Appendix A at the loci ledgered (A.5 loops; A.8 defects; A.11 recoding)",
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
    if dep in ledgered:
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
                                 "reason": "read: every candidate sentence is the bibliographic entry of #1574 (its title in a reference list); no claim of a stratum's kind"})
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
 "row": ROW, "address": "disciplinary model collapse", "read": "2027-01-01", "reader": COMPOSER,
 "pass": "2027-01-01: D/R/O string pass over every archive text (aliases 'disciplinary model collapse', 'disciplinary collapse', 'collapse of the discipline', 'reading community … outputs/converg…', 'reception-layer invariance'); one citation hop forward and back from the deposits ledgered by reading",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen), with the v0.11 draft amendments; entity before address (the keying rule, ruled 2026-10-07 and 2026-11-25). No O-class: the field sources the entity's class as a 'political economy of meaning', the framework's own alias, searched as an alias.",
 "rule": "admission by reading (§3.4): the defining papers and the ledgered deposits read whole or at the loci recorded; the remaining candidates read at the candidate sentence by a declared sentence-form rule (recorded as a breach of §3.4 at scale)",
 "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "counts": {"string_pass_deposits": len(byd), "D_sentences": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}),
            "R_sentences": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}), "O_direct_sentences": len(cand["O"]),
            "O_deposits": len({x['dep'] for x in cand['O']}), "O_class_sentences": 0, "verdicts": dict(vcount),
            "hop_candidates": len(cand["H"]), "hop_term_absent_rows": hop_term_absent, "hop_verdicts": dict(hop_vc),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "note": "Fifteen deposits on the string pass; every candidate sentence read; the hop's 144 rows read at title and edge, and the deposits nearest the entity (#1603, #1727, #1754, #1766, #855, #1701) searched for a claim on the reading community or a discipline's reception: none found.",
 "deposits": {"ledgered": sorted(set(ledgered)), "in_field": sorted(in_field), "instances": instances},
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": json.loads((TR / "config.json").read_text())["hop_from"], "candidates": len(cand["H"]), "admitted": [], "rows": hop_rows},
 "lineages": [{"lineage": l, "claims": cl,
               "instances": sorted({AIDS[c]["dep"] for c in cl if c in AIDS and isinstance(AIDS[c]["dep"], int)} ),
               "earliest": earliest(cl)} for l, cl in lin_claims.items()
              if any((c in AIDS and isinstance(AIDS[c]["dep"], int)) for c in cl)],
 "observations": [
   "The defining paper is #1574 (2 September 2026), the term defined at §7 as the author's; every later D candidate cites #1574 §7 for the definition.",
   "The string pass truncates candidate sentences at 900 characters; #1611's case paragraph on model collapse names the disciplinary path beyond that point, and it was read and ledgered as D1611-01 at its paragraph.",
   "Title-only candidates (#1703, #1752, #1766: the bibliographic entry of #1574) and the specification's earlier versions (#1665, #1671, #1690: the recoding paragraph, one lineage with #1726) are not separately ledgered.",
   "Heteronyms in the subset: Nobel Glas and Orin Trace (#1742, #1803), Johannes Sigil with Sen Kuro (#1745) and with Rebekah Cranes (#1746), Rex Fraction (#1747). The KO names them where the record names them."],
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
from frame import frame
row = frame(eT, eE, field_claims, AIDS, READING["counts"], len(field_claims), len(arch))
for L in row["ontology"]["case"]["loci"] + (row["ontology"].get("rho_homonym") or {}).get("loci", []):
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", L["dep"], L["locus"]))
def L_text(sents): return " ".join(s["text"] for s in sents)
T_obj = {"path": T_FILE, "sha256": t_sha, "words": t_words, "cards": 5,
         "words_note": f"{t_words} words in the answer by whitespace, from its first sentence through the closing offer (the chip markers included, the registry's bracketed head excluded); five chips in the answer (Nature +3, PhilArchive +1, IBM +2, PhilArchive, Toloka +4), four sites; two sources named in the body (Times Higher Education; the leesharks datasets on Hugging Face)",
         "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_E},
         "transcripts": [{"witness": "paste", "address": "disciplinary model collapse", "slug": SLUG_T, "entry": SLUG_E, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"],
                          "axn": eT.get("axn"), "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                          "sha256": t_sha, "sha256_of": "the registry's transcript string for the entry (data/EA-WG-CAPTURES-01.json, entries[disciplinary-model-collapse-bare-aio-20270101].transcript), UTF-8, saved byte-identical as T1",
                          "raw": {"path": T_RAW, "sha256": sha((ROOT / T_RAW).read_bytes()), "from": "rebuild/capture-registry/intake-20270101-non-concepts/run-disciplinary-model-collapse.txt (the operator's paste of 2027-01-01 15:03 EST, location line removed; byte-identical to the registry's transcript_raw)"},
                          "words": t_words, "cards": 5, "card_rail": card_rail, "chips": ["Nature +3 (after Technical Model Collapse)", "PhilArchive +1 (after Epistemic and Citation Collapse)", "IBM +2 (after Loss of Long-Tail Ideas)", "PhilArchive (after Provenance Erasure)", "Toloka +4 (after the Mitigation Strategies)"],
                          "ordinary_results": eT.get("organic_results") or [], "ordinary_results_note": "the registry's organic_results (five); the paste also carries a Reddit thread, three videos, a Stack Overflow thread, 'People also ask' and a Google Scholar line, recorded in field_by_origin.pool_ranked",
                          "claims": t_claims, "path": T_FILE}]}
KO_obj = {"title": "Disciplinary model collapse",
          "genre": "knowledge object in the archive's ontology (ρ = revises, §1.2a: 'composed in the archive's ontology by definition'), the received term model collapse and the neighbouring term citation collapse carried whole in their own terms; prose without provenance in its sentences, each sentence's sources beneath it (§4.5); natural sentences under descriptive subheadings (§4.12); the article first on the page (§4.13)",
          "status": "composed 2027-01-01 under v0.10 (#1726) with the v0.11 draft amendments; not frozen; ledger unaudited",
          "sections": sections, "sentences": ko,
          "joins": [
            {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the archive's dependency order (§4.7): what the term is (¶0), the received term it is the homologue of (¶1), the measurement it was drawn from (¶2), mechanism and signature (¶3), the sibling frames (¶4), substrates and extensions (¶5), the neighbouring term (¶6), grade and limits (¶7), compositions at the term (¶8), the encyclopedia (¶9); genealogy within each sense"},
            {"act": "holding together (the counts)", "sentences": [36], "claims": ["D1574-08", "D1574-07", "F32", "D1726-03"], "note": "P_coh within the archive: the abstract's four models against §2 and §3.3's two, with the erratum of 10 November 2026; D1574-08 marked internally_inconsistent"},
            {"act": "revising (the term's statement)", "sentences": [2], "claims": ["D1574-23", "F31"], "note": "ρ = revises: v0.2 defined the term as the author's and marked the frames as interpretations; later records restate the definition unchanged"},
            {"act": "holding apart (the received term)", "sentences": [4, 5, 6, 7, 8], "claims": ["F1", "F3", "D1574-02"], "note": "the received term composed in its own terms with its authors; the archive's gloss beside it, its sourcelessness stated"},
            {"act": "holding apart (citation collapse)", "sentences": [31, 32, 33], "claims": ["F19", "F20"], "note": "a neighbouring term with its own author, composed in its own terms; no relation to the entity asserted (open block)"}],
          "plan": {"order": ko_c, "senses": {h: [s["n"] for s in ko if s["head"] == h] for h in SENSES},
                   "marks": {"D1574-08": "internally_inconsistent: the abstract's 'four commercial language models' against §2 and §3.3's two (D1574-07); the record's erratum (F32) gives two",
                             "D1574-13": "hypothesis: the training claim asserted, not shown (the worked example's coding, #1726 Appendix A)"},
                   "conflicts": [], "cuts": []}}
P_obj = mkP(P, "Disciplinary model collapse", {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the archive's ontology; it faces on the card",
                                    "status": "composed 2027-01-01 from the knowledge object; not frozen"}, "P")
P_obj["lede"]["text"] = P["lede"][0]
P_obj["rail"] = rail; P_obj["body_words"] = pw
P_obj["entity"] = f"Composed under v0.10 with the v0.11 draft amendments, archive composition (ρ = revises): KO_B sentences surviving {sum(1 for p in surv_pos if p)} of {len(kob)}; every field claim carried"
P_B_obj = mkP(P_B, "Disciplinary model collapse", {"arm": "B (the field alone)", "genre": "the compression of L_F(B)", "status": "composed 2027-01-01; not frozen"}, "P_B")
P_B_obj["rail"] = rail_B; P_B_obj["body_words"] = pbw; P_B_obj["entity"] = "the field's own composition, from the field ledger alone"
KOB_obj = {"title": "Disciplinary model collapse", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01; not frozen", "sentences": kob}
row["objects"] = {"T": T_obj, "KO": KO_obj, "P": P_obj, "P_B": P_B_obj, "KO_B": KOB_obj,
                  "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field composed in the field's ontology (KO_B's sentences)"},
                  "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko), "rail": LBA_rail, "note": "the composition in the archive's ontology (KO's sentences); key L_BA kept for the page builder"}}
row["field"] = [{"id": s["id"], "card": s["card"], "origin": s["origin"], "pool": s["pool"],
                 "fetched": "; ".join(f"{k} sha256 {v['sha256'][:16]}" for k, v in s["files"].items()) + " — " +
                            "; ".join(f"{t.get('url', '')} → {t.get('result', '')}" for t in s["fetched"]["tried"])} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = {s[0]: s[3] for s in SOURCES}
ranked = [{"n": r.get("n"), "site": r.get("site"), "title": r.get("title"), "snip": r.get("snip"), "rel": r.get("rel"), "archive_or_entity": False} for r in (eT.get("organic_results") or [])]
ranked_more = ["Reddit r/LocalLLaMA — What's up with model collapse? (thread)", "YouTube · IBM Technology — What Is AI Model Collapse? Why AI Could Forget Reality (video)", "YouTube · Mark Jivko — Model collapse with extra steps (video)", "YouTube — AI Is Eating Itself: … (video; title cut in the paste)", "Stack Overflow — Model collapse when content written by humans becomes contaminated by A.I. (thread)", "People also ask (four questions)", "Scholarly articles for disciplinary model collapse — one unrelated result (Fasani, multi-disciplinary study in Rome)"]
row["field_by_origin"] = {
  "cards": ["B1", "B2", "B3", "B4"], "panel": ["B1", "B2", "B3", "B4"],
  "body_named": ["B5 (Times Higher Education)", "B6 (the leesharks datasets on Hugging Face)"], "own_pages": ["R1", "R2"], "wikipedia": ["W"],
  "census_third_party": [], "unreachable": ["B2 (site label only; PhilArchive search HTTP 403)", "Wikipedia search (HTTP 429)"], "title_only": ["B2"], "snippet_only": [],
  "pools": pools, "wikipedia_state": "no article: 'Disciplinary_model_collapse' raw answered HTTP 404 (2027-01-01); the search API for the quoted phrase answered HTTP 429 and was not retried; Wikidata's entity search answered with an empty result. The parent term has an article (Wikipedia 'Model collapse', ranked result 4), recorded in B_O.",
  "identification": {"B1": "the chip's site and T's first section (recursive training, the tails); the article the other sources name", "B3": "ranked result 2 gives title and date", "B4": "site and subject, by WebSearch", "B5": "outlet and the body's claim, by WebSearch", "B6": "the body's 'datasets from Lee Sharks on Hugging Face'; the author's dataset list; the term found in two datasets' data files, not their cards"},
  "note": "B3 is also ranked result 2 and is carried once, in B_D. R1 and R2 are the defining record's own pages.",
  "sources": field_sources,
  "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": ranked, "further_in_paste": ranked_more,
                  "note": "none of the ranked results is the archive's or the entity's own site; none was fetched, and the absence type 'ranked, not composed' (§6.2, v0.11 draft) finds nothing"}}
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

ver = {"row": ROW, "built": "2027-01-01", "fails": fails, "unknown_ids": unknown, "not_in_ko": not_in_ko, "p_unknown": p_unknown,
       "prose_flags": prose_flags, "translation_missing": tr_missing, "translation_dupes": tr_dupes, "translation_unknown": tr_unknown,
       "T_claim_failures": t_fail, "move_gaps": move_gaps, "move_span_failures": move_span_fail,
       "P_body_words": pw, "P_B_body_words": pbw, "KO_sentences": len(ko), "KO_B_sentences": len(kob),
       "measure": row["measure"]["v0.10"], "ko1_max_sim": round(ko1_max, 3), "blocks": seq,
       "field_claims": len(field_claims), "archive_claims": len(arch), "reading_counts": READING["counts"],
       "row_sha256": sha(out.read_bytes())}
(INTAKE / "verification.json").write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(ver, ensure_ascii=False, indent=1))
