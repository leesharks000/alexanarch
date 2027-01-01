"""Build the /non row trust-cascade-through-provenance-erasure (2027-01-01) from claims.py, compose.py and frame.py:
T's files, the two ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its
saved text; every archive quote is located in its deposit text with a character offset.
Adapted from intake/operative-semiotics-20261231/scripts/build_row.py (itself from longinus-on-the-sublime-20261117).
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING, PAPER

ROW = "trust-cascade-through-provenance-erasure"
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

eT = entry(SLUG_T); eE = eT
cap_slugs = sorted({c[1] for c in CAP})
def cap_url_of(slug):
    return entry(slug).get("cite") or cap_url(slug)

# ---------------- offsets: locate each archive quote in the raw deposit text ----------------------------------
QMAP = {"‘": "'", "’": "'", "“": '"', "”": '"', "\u00a0": " ", "\u2009": " ", "\u202f": " "}
def _nmap(s):
    out, idx, prev_ws = [], [], False
    for i, ch in enumerate(s):
        if ch in "*`": continue
        ch = QMAP.get(ch, ch)
        if ch.isspace():
            if prev_ws: continue
            out.append(" "); idx.append(i); prev_ws = True
        else:
            out.append(ch); idx.append(i); prev_ws = False
    return "".join(out), idx
def offset_of(quote, raw):
    N, idx = _nmap(raw)
    res = []
    for part in parts(quote):
        q, _ = _nmap(part.strip())
        k = N.find(q.strip())
        res.append(idx[k] if k >= 0 else None)
    return res

# ---------------- T: the registry's transcript string, byte for byte; the raw paste; the ranked results ----------
T_STR = eT["transcript"]
t_bytes = T_STR.encode("utf-8")
(INTAKE / f"T1-{SLUG_T}.txt").write_bytes(t_bytes)
raw = (ROOT / RAW_T).read_bytes()
(INTAKE / f"T1-raw-{SLUG_T}.txt").write_bytes(raw)
raw_s = raw.decode("utf-8")
above = raw_s.split("Feedback", 1)[1].split("AI Overview", 1)[0].strip()
below = raw_s.split("Ask anything", 1)[1].split("More search results", 1)[0].strip()
ranked_txt = "[above the Overview]\n" + above + "\n\n[after 'Ask anything', to 'More search results']\n" + below + "\n"
(INTAKE / "O-ranked-results-20270101.txt").write_text(ranked_txt, encoding="utf-8")
t_sha = sha(t_bytes)
T_body = T_STR.split("]\n\n", 1)[1]
t_words = wc(re.sub(r"\[chip: [^\]]*\]", "", T_body))
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
for b in B_O:
    if b.get("snippet") and not found(b["snippet"], raw_s): fails.append(("B_O snippet", b["n"]))
n_chips = T_STR.count("[chip:")

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
SURF = {"B1": [{"slug": SLUG_T, "as": "chip 'ACL Anthology +1' ×3 (after T1-1, T1-3 and T1-6) and body-named ('the ACL Anthology paper page', T1-2); ordinary result 1 above the Overview"}],
        "B2": [{"slug": SLUG_T, "as": "body-named ('download the EMNLP 2026 PDF', T1-2); ordinary result 2"}],
        "B3": [{"slug": SLUG_T, "as": "body-named ('with a SciMe Atlas entry for related indexing', T1-9); ordinary result 5"}],
        "B4": [{"slug": SLUG_T, "as": "the '+1' of the chip, not shown"}]}
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role) in SOURCES:
    fl = {f: {"path": INR + "sources/" + f, "sha256": sha((INTAKE / "sources" / f).read_bytes())} for f in files}
    tried = []
    for fid in fids:
        r = FR[fid]
        tried.append({"id": fid, "url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"],
                      "raw_sha256": r["raw_sha256"], "bytes": r["bytes"],
                      "result": ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 else
                                 f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route")})
    if sid == "B2":
        tried.append({"id": "B2-pdf-layout", "derived": "pdftotext -layout, run on intake/provenance-erasure-rate-20261227/B1.pdf, whose sha256 (9e34f745953f1bb9b4a29b9086e4f06da3271ff26dc3b3a691b2767627825091) equals the raw sha256 of this row's fetch of 2027-01-01; no second request made"})
    if sid == "B3":
        tried.append({"id": "B3-search", "result": "the URL is not in the paste (the result shows 'https://atlas.scime.ai'); two web searches on 2027-01-01 ('atlas.scime.ai \"Trust Cascade through Provenance Erasure\"'; 'SciMe Atlas \"Trust Cascade\" Zhou Ding Chang multi-agent delegation') did not find the page; not fetched; the snippet stands as its text (§3.1(a))"})
    if sid == "B4":
        tried.append({"id": "B4", "result": "the chip shows one site label and '+1'; the second source is not named in the paste and cannot be fetched"})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "title_only": title_only, "url": (FR[fids[0]]["url"] if fids else None),
           "surfaced_by_T": SURF.get(sid, []),
           "names_operator": ("no (the authors' own names only)" if sid in ("B1", "B2", "B3") else "unread" if not files else "no"),
           "names_archive": ("no (a text search of B1-landing.txt and B2-pdf.txt finds none of Sharks, Crimson Hexagonal, alexanarch, provenanceerasure, 20004379)" if sid in ("B1", "B2") else ("no" if files else "unread"))}
    if sid == "B5": ent["fetched"]["tried"][0]["result"] = "HTTP 404: no article at the title (recorded as the article's absence, §3.1(a))"
    field_sources.append(ent)
for sid in ("B1", "B2"):
    hay = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in src[sid][5])
    for s_ in ("Sharks", "Crimson Hexagonal", "alexanarch", "provenanceerasure", "20004379"):
        if s_.lower() in hay.lower(): fails.append(("names_archive", sid, s_))

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    hay = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "checked_against": f"saved text of {s} under {INR}sources/ ({', '.join(S[5])}; whitespace-normalised; multi-part quotes joined by ' … ', each part checked)"}
field_claims["F4"]["marks"] = ["internally_inconsistent across the paper's two surfaces (§4.3): the landing page's 'source attribution' (F4) against the PDF's 'factual entities' (F11), which the landing page's own notice makes authoritative (F8); both carried"]
field_claims["F11"]["marks"] = ["the PDF's statement of the 44% class; the landing page states it otherwise (F4)"]
field_claims["F1"]["marks"] = ["the landing page spells the sixth author 'ShangZhan Li', the PDF's byline 'Shangzhan Li' (F9); the KO gives the PDF's spelling (F8: the Anthology treats the PDF as authoritative)"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [f"O{b['n']}" for b in B_O]}
FIELD_LEDGER = {
 "row": ROW, "address": "\"Trust Cascade through Provenance Erasure\"", "addresses": ["\"Trust Cascade through Provenance Erasure\""], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits and falsification conditions; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked). PDF quotes keep the extraction's forms (e.g. 'naturallanguage', 'closedsource') where a word was hyphenated across a line.",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: the chip 'ACL Anthology +1' (three times) and the sources the body names: B1 the landing page, B2 the PDF, B3 the SciMe Atlas entry (snippet only), B4 the unresolved '+1'. B_R: Wikipedia's absence (B5) and Wikidata, unreachable (B6); the DOI resolves to B1 and is carried there once. B_O: the nine ordinary results on the page, recorded, never evidence; the entity's own surfaces among them (n=1, 2) are B1 and B2, carried once in B_D; no result is the archive's.",
 "lineage_note": "Lineages (§3.6): what the paper is; the question; the mechanism; the designation; the measure; the two surfaces of the abstract; where the mechanism lies; the defense; training, scale and closed models; the paper's stated limits; the reference works.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools,
 "pool_ranked": B_O}

# ---------------- archive ledger ----------------
arch = []; offsets_missing = []
for (aid, dep, locus, q, claim, kind, mod, strata, kern, lin) in ARCH:
    d = REGD[dep]; f = d["full_text_path"].lstrip("/")
    ok = found(strip_md(q), deposit_text(f))
    if not ok: fails.append(("archive", aid))
    rawtext = (ROOT / f).read_text(encoding="utf-8")
    offs = offset_of(q, rawtext)
    if any(o is None for o in offs): offsets_missing.append(aid)
    creator = d.get("creator") or d.get("creators")
    if isinstance(creator, list): creator = "; ".join(c if isinstance(c, str) else c.get("name", "") for c in creator)
    arch.append({"id": aid, "dep": dep, "axn": d.get("axn"), "claim": claim, "kind": kind, "modality": mod, "strata": strata,
                 "locus": locus, "quote": q, "kernel": kern, "const": False, "lineage": lin, "date": d.get("date"),
                 "title": d.get("title"), "creator": creator, "file": f, "record": {"url": rec_url(dep), "label": f"#{dep}"},
                 "offset": offs[0], "offsets": offs, "offset_rule": "character index in the raw deposit text (data/texts) of each ' … ' part, found with markdown emphasis (*, `) skipped, curly quotes folded and whitespace runs collapsed",
                 "quote_ok": ok, "quote_check": "within the deposit text as loaded (whitespace-normalised; markdown emphasis stripped)"})
for (cid, slug, fld, q, claim, kind, mod, kern, lin) in CAP:
    e = entry(slug)
    ok = found(q, entry_text(slug))
    if not ok: fails.append(("cap", cid))
    u = cap_url_of(slug)
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": u, "label": "CAP"}, "surface": {"url": u},
                 "claim": claim, "kind": kind, "modality": mod, "strata": ["D"], "locus": f"{slug}, {fld}", "quote": q,
                 "kernel": kern, "const": False, "lineage": lin, "date": e.get("date"),
                 "title": f"Capture Registry (EA-WG-CAPTURES-01), {slug} ({e.get('obs_id')}, {e.get('axn')})",
                 "creator": "Lee Sharks (the registry)", "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": ok,
                 "quote_check": "within the entry's reading, analysis, findings, d and per_note as loaded (whitespace-normalised)"})
AIDS = {c["id"]: c for c in arch}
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
def prose(tag, n, t):
    u = unquoted(t).replace("Ye He", "Ye")   # the author's surname is not the pronoun
    for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b|\bhim\b|\bhimself\b|\bherself\b"):
        if re.search(pat, u, re.I): prose_flags.append((tag, n, pat))
for tag, S_ in (("KO", ko), ("KO_B", kob)):
    for s in S_: prose(tag, s["n"], s["text"])
for tag, p_ in (("P", P), ("P_B", P_B)):
    prose(tag, "lede", p_["lede"][0])
    for (_, h, items) in p_["sections"]:
        for (l, t, _) in items: prose(tag, l, t)
    for (q, _, _, w) in p_["open"]: prose(tag, "open", q + " " + w)
def sim(a, b): return difflib.SequenceMatcher(None, a, b).ratio()
best = [max(((sim(b["text"], k["text"]), k["n"]) for k in ko), key=lambda x: x[0]) for b in kob]
surv = [(i + 1, n) for i, (r, n) in enumerate(best) if r >= 0.95]
seq = "".join(typ(s["claims"]) for s in ko)
head = len(seq) - len(seq.lstrip("F")); tail = len(seq) - len(seq.rstrip("A"))
ko1_max = max(sim(ko[0]["text"], b["text"]) for b in kob)
opening_run = bool(surv) and [n for (_, n) in surv][:3] == list(range(1, min(3, len(surv)) + 1))

def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids); p_missing = sorted(set(ko_c) - p_ids)
pb_ids = set(P_B["lede"][1]) | {c for (_, _, it) in P_B["sections"] for (_, _, cl) in it for c in cl}
pb_nonfield = sorted(pb_ids - set(field_claims))
def mkP(p, extra):
    return {"title": "Trust Cascade through Provenance Erasure", **extra, "lede": {"text": "Trust Cascade through Provenance Erasure " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

# rail: one card per lineage (§5.2)
lin_claims = collections.OrderedDict()
for fid, c in field_claims.items(): lin_claims.setdefault(c["lineage"], []).append(fid)
for c in arch: lin_claims.setdefault(c["lineage"], []).append(c["id"])
def earliest(cl):
    deps = [(AIDS[c]["date"] or "9999", AIDS[c]["dep"]) for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"]
    fs = [("2026-10-24", field_claims[c]["source"]) for c in cl if c in field_claims]
    allv = sorted(deps + fs, key=lambda x: x[0])
    if allv: return allv[0][1]
    return "Capture Registry"
rail = [{"lineage": l, "claims": cl, "earliest": earliest(cl)} for l, cl in lin_claims.items()]
rail_B = [{"lineage": r["lineage"], "claims": [c for c in r["claims"] if c in field_claims], "earliest": field_claims[[c for c in r["claims"] if c in field_claims][0]]["source"]}
          for r in rail if any(c in field_claims for c in r["claims"])]
rail_c = {c for r in rail for c in r["claims"]}
kernels_off = sorted([k for k, c in field_claims.items() if c["kernel"] and k not in rail_c] + [c["id"] for c in arch if c["kernel"] and c["id"] not in rail_c])
src_with_claims = {c["source"] for c in field_claims.values()}
src_kernel_missing = sorted(s for s in src_with_claims if not any(c["kernel"] for c in field_claims.values() if c["source"] == s))

# translation (every field claim exactly once)
tr_rows = []; seen = collections.Counter(); tbc = []
for (lin, fcs, acs, tr, st) in TRANSLATION:
    for f in fcs: seen[f] += 1
    rec = "; ".join(f"{f} ({field_claims[f]['source']}, {field_claims[f]['locus']}): \"{field_claims[f]['quote']}\"" for f in fcs)
    loc = "; ".join(f"#{AIDS[a]['dep']} {AIDS[a]['locus']}" for a in acs if AIDS[a]["dep"] != "capture-registry") or "—"
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": "—", "beside": loc, "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "beside": acs, "archive_locus": loc, "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_NOTE = {
 "F1": "'by Yuxin Zhou et al.' and the title (T1-1): the first author named, the nine others as 'et al.'",
 "F2": "'Published in the EMNLP 2026 main proceedings (Budapest, October 2026; DOI 10.18653/2026.emnlp-main.1005)' (T1-9); the pages not given",
 "F3": "the venue (T1-1, T1-9)",
 "F4": "at the landing page's wording, '44% of source attribution' (T1-5)",
 "F5": "'raising system-channel attack success rates (ASR) from 0% under single-agent control to 33–63% across eight open-weight models' (T1-6); the control's clause of the same sentence not composed (F28)",
 "F6": "'reporting 86–100% conditional detection with 0% false positives across four domains' (T1-7), 'zero-inference check'",
 "F7": "'Larger, trained, or closed-source models shift which cascade stage breaks, so reliable defenses still need delegation gating plus provenance checks' (T1-8)",
 "F12": "'Single-agent setups rely on a channel hierarchy (system > user > tool)' (T1-3); the paper's statement that survival had not been studied not composed",
 "F13": "'strip trust metadata' (T1-1) and the stage name 'Provenance erasure' (T1-5); 'trust provenance' not composed",
 "F14": "'strips out trust cues' (T1-5), coarse grain",
 "F15": "'removing roughly 80% of provenance markers overall … while often keeping the actionable request intact' (T1-5)",
 "F16": "the three stages as T's three items (T1-4 to T1-6)",
 "F18": "'A leader agent ingests a malicious payload via a low-trust tool observation' (T1-4); 'A follower agent treats the delegated message as high-trust input' (T1-6)",
 "F20": "'across 460 pairs' (T1-5); the measure's definition not composed",
 "F22": "'98% of format markers, 100% of authority entities' and 80% overall (T1-5); the 44% class at the landing page's name",
 "F29": "0% to 33–63% (T1-6)",
 "F31": "'Larger, trained … models shift which cascade stage breaks' (T1-8), coarse",
 "F32": "'closed-source models shift which cascade stage breaks' (T1-8)",
 "F34": "'A zero-inference check targeting handoff provenance' (T1-7); the layers not composed",
 "F52": "'reliable defenses still need delegation gating plus provenance checks' (T1-8)",
 "F53": "'with a SciMe Atlas entry for related indexing' (T1-9), named without its content",
}
T_COMPOSED = list(T_NOTE)
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1). B4 (the unresolved '+1') has no text and no claims.",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "'natural-language handoffs between LLM agents … turn blocked single-agent prompt injections into successful attacks' (T1-1): the paper's finding at a coarse grain (F5, F29); in B_D",
   "'delegation acts as a lossy translation layer' (T1-3): the paper's conclusion speaks of 'a lossy trust transform' (B2, §6, not ledgered); at coarse grain, within B2",
   "'A zero-inference check targeting handoff provenance rather than payload text alone' (T1-7): B2 §1 'audit boundary provenance rather than only classify content' (not ledgered), within B2",
   "the closer (T1-10): content replaced by use; in no source"],
 "markers": "one chip site (ACL Anthology) with '+1', rendered three times (after T1-1, T1-3 and T1-6); the body names the paper page, the PDF and a SciMe Atlas entry"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    return {
     "the three levels": "qualified claim: F13 (the paper's designation), with F5 and F29 (the phenomenon) kept",
     "the measure": "rival claim: F20 and F13 (Equation 1 named a provenance erasure rate; 'We call the resulting metadata loss provenance erasure')",
     "the designation": "rival claim: F13 and F19 (trust provenance; trust metadata as 'signals that encode where content came from')",
     "the standard of provenance": "rival claim: F19 (the paper's definition of the signals as encoding where content came from)",
     "the two surfaces of the abstract": "rival claim: F4 (the landing page's 'source attribution'); the PDF (F11) and the Anthology's rule (F8) on the archive's side",
     "where the mechanism lies": "rival claim: F48 and F33 (erasure a structural precondition; provenance erasure the structural mechanism)",
     "the auditor's printed rules, executed": "qualified claim: F37 and F38 (86–100% conditional detection, 0% false positives; the proxy a lower bound)",
     "the accounting owed": "missing distinction: the field has no claim on a source relation; Arm C (F40) is reported as a defense and unnamed as a handling of origin",
     "the function of the design": "missing distinction: no field claim on the design's orientation (F24 concerns the leader's intent, a different object)",
     "the provenance erasure of provenance erasure": "missing distinction: the field holds one sense of the name (T1-5; CAP-1-03)",
     "the homonym: the archive's concept and measure": "missing distinction: the field composes one sense of the name and names no earlier use (D1878-10)",
     "the question": "qualified claim: F17 (the novelty claim), read as scoped",
     "the archive's response": "none (the archive's record of its own response)",
     "its reception": "missing distinction: T composes the paper and says nothing of its reception elsewhere",
     "the paper's stated limits": "qualified claim: F51 (no comparison with structured delegation formats) against F41 (Table 7)",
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
                   "resolver": f"a later capture at '\"Trust Cascade through Provenance Erasure\"' ({eT['addr_id']}) or at the critique's addresses (#1896 G.4) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 1896: (["D", "R", "O"], "the archive's response, read whole: the three levels, the standard of provenance, what Equation 1 counts, the two surfaces, the control, the executed fixtures, the accounting owed, the function of the design, the provenance erasure of provenance erasure, the homonym, reception; R: the Meaning Feudalism series; O: the archive's PER-C, the Atomic Token Rule and its own 'provenance erasure' applied to the paper's treatment of the name"),
 1878: (["D", "O"], "the priority record: the two metrics, the formal family, the five differences, what is the paper's, the scoped novelty claim, priority and its falsifier, the citation search, the operator's report, definitional demotion (O), and test query 5 (the paper's own string: nothing asked)"),
 1892: (["D"], "the framework hologram §6a: the paper identified, the dates, same name same form different object, the markers valued oppositely, what is the paper's, LATER_AS_PRIOR, the two operations kept apart"),
 1874: (["D"], "the Annus Mirabilis Test §4.4: the same markers valued oppositely, decided upstream by whether the outsider is threat or author"),
 1877: (["D"], "The Aesthetics of Provenance Erasure §16.11 and §16.14: the paper's mechanism composed as an application at the concept's address; a different quantity in a different domain"),
 194: (["O"], "Adversarial by Origin §I: origin replaces harm as the classifying variable (O-class: the security taxonomy of prompt injection, the class the field places the paper in, B2 §2; applied to the paper's auditor at #1896 §8.1)"),
 210: (["H"], "the homonym's first use (2 January 2026), found by the hop from #1892; term-absent for the paper; ledgered for ρ_homonym only"),
 250: (["H"], "the homonym's specification (6 January 2026), found by the hop from #1896, #1878, #1892; ledgered for ρ_homonym only"),
 251: (["H"], "the homonym's first statement (6 January 2026), found by the hop from #1892; ledgered for ρ_homonym only"),
 716: (["H"], "the homonym's claim-grain re-formalization (3 May 2026), found by the hop; ledgered for ρ_homonym only"),
 725: (["H"], "the homonym's three depths (8 May 2026), found by the hop from #1892; ledgered for ρ_homonym only"),
 1469: (["H"], "the homonym's three dimensions (14 August 2026), found by the hop; ledgered for ρ_homonym only"),
}
instances = {
 1882: (1878, "the superseded draft of the priority record (registry status SUPERSEDED, superseded_by 1878); one lineage"),
 1209: (194, "the superseded version of Adversarial by Origin (registry status SUPERSEDED); one lineage"),
}
H_APPLIED_BY_1896 = {157: "Erasure Skew, the power-conditioning of the loss (#1896 §7.3, §18.2)", 789: "the Atomic Token Rule (#1896 §9.3)", 729: "the framework's colonial domain (#1896 §7.3)",
                     87: "the creditor (#1896 §7.4)", 643: "the Meaning Feudalism series (#1896 §9.7)", 791: "the series (#1896 §9.7)", 1714: "the series (#1896 §9.7)", 1849: "the series; the benign class (#1896 §5.7, §9.7)"}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"prompt[- ]injection", s, re.I):
        return "read: uses 'prompt injection' of the archive's own work or of a classifier's misreading of it, or of another system; no claim on the paper or on the research class it belongs to"
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|\{|arxiv", s, re.I):
        return "read: a registry, table, keyword or reference line; a bare mention with no claim on the entity"
    return "read: a bare mention (a title, a list or a passing reference); no claim on the entity of the stratum's kind"
verdicts = []
for dep, (strata, reason) in sorted(admitted.items()):
    verdicts.append({"dep": dep, "title": REGD[dep]["title"], "date": REGD[dep]["date"], "strata": strata, "reason": reason,
                     "claims": [c["id"] for c in arch if c["dep"] == dep],
                     "candidates": [x["cand_id"] for k in "DROH" for x in cand[k] if x["dep"] == dep],
                     "lineage_instances": sorted(k for k, v in instances.items() if v[0] == dep)})
not_admitted = []
for k in "DRO":
    for x in cand[k]:
        d = x["dep"]
        if d in admitted: continue
        if d in instances:
            base, why = instances[d]; r = f"an instance under S4 ({why}); its lineage carried by #{base}"
        else:
            r = reason_of(x)
        not_admitted.append({"dep": d, "cand": x["cand_id"], "stratum": k, "reason": r})
hop_rej = []
for x in cand["H"]:
    d = x["dep"]
    if d in admitted: continue
    in_dro = any(y["dep"] == d for k in "DRO" for y in cand[k])
    if d in instances: v = f"an instance under S4 ({instances[d][1]})"
    elif in_dro: v = "rejected: also a string candidate, read under D/R/O"
    elif d in H_APPLIED_BY_1896: v = f"rejected as a source of its own claims on the paper: term-absent (it predates the paper or names it nowhere); its bearing reaches the row through #1896's application of it, ledgered there: {H_APPLIED_BY_1896[d]}"
    else: v = "rejected: term-absent, read at title and citation edge; it bears on the archive's own instruments or entities (the rate and its framework, the semantic economy, SPXI, the Capture Registry, the specification) and says nothing of the paper; the homonym's defining records are those admitted (#210, #250, #251, #716, #725, #1469)"
    hop_rej.append({"cand": x["cand_id"], "dep": d, "title": x.get("title"), "direction": x["direction"], "via": x["via_admitted"], "verdict": v})
READING = {
 "row": ROW,
 "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O in {len({x['dep'] for x in cand['O']})}, O-direct in the admitted deposits and O-class elsewhere); the defining papers read whole or at the sections recorded in composition.defining_material_read; one citation hop forward and back from #1874, #1877, #1878, #1892, #1896 and #194 ({len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the paper (its title, its mechanism's name, its first author as cited, its auditor, its Anthology identifier or its equation label) and says something of it; R where it relates the paper to an archive object (the Meaning Feudalism series; the archive's measure); O-direct where the archive applies its own category to the paper; O-class where it applies one to the research class the field places the paper in (prompt-injection security, B2 §2). H: the homonym's defining records, term-absent for the paper, admitted by the hop for ρ_homonym only, at the brief's direction.",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted, "S4_redundant": [{"dep": k, "base": v[0], "why": v[1]} for k, v in instances.items()],
 "S5_integrity": "no admitted deposit's text path missing (non_traverse.py reports none)",
 "hop": {"from": [1874, 1877, 1878, 1892, 1896, 194], "candidates": len(cand["H"]), "admitted": [210, 250, 251, 716, 725, 1469], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "Six deposits name the paper (#1874, #1877, #1878, #1882, #1892, #1896), all dated 27 to 31 December 2026; #1882 is #1878's superseded draft.",
   "The O-class pass on prompt-injection security finds the archive's own work repeatedly classified, or at risk of classification, as prompt injection (#38, #139, #950, #1337) and the archive's doctrine that direct address is not injection (#139); these bear on the archive, not on the paper, and are not admitted. #194 is admitted because #1896 §8.1 applies its classifying variable to the paper.",
   "The hop from the admitted deposits returns the rate's framework (94 candidates); the homonym's defining records named by the brief are admitted for ρ_homonym and the rest are reached through #1896's applications of them."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted_DRO": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the paper's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 (the rate's bare address, 27 December), CAP-3 (the ChatGPT reading of #1896)"},
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT, eE)
for L in row["ontology"]["case"]["loci"] + row["ontology"]["rho_homonym"]["loci"]:
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", L["dep"], L["locus"]))
    L["offset"] = offset_of(L["quote"], (ROOT / REGD[L["dep"]]["full_text_path"].lstrip("/")).read_text(encoding="utf-8"))[0]
    if L["offset"] is None: offsets_missing.append(f"locus #{L['dep']} {L['locus']}")
def L_text(S_): return " ".join(s["text"] for s in S_)
def sents_of(cl): return [s["n"] for s in ko if set(s["claims"]) & set(cl)]
card_rail = [{"n": c["n"], "site": c["site"], "title": c.get("title"), "snip": c.get("snip"), "note": c.get("note"), "is": "B1 (and B4, the '+1')"} for c in eT["cite_list"]]
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 1,
       "words_note": f"{t_words} words in the answer body (regex {WRE}; the bracketed header and the chip markers excluded); one chip site, 'ACL Anthology +1', rendered {n_chips} times; three sources named in the body (B1, B2, B3); the nine ordinary results are B_O",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "\"Trust Cascade through Provenance Erasure\"", "slug": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T},
                        "ranked_results": {"path": INR + "O-ranked-results-20270101.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste's one result above the Overview and the list from 'Ask anything' to 'More search results'"},
                        "words": t_words, "cards": 1, "chips": [{"site": "ACL Anthology", "plus": 1, "times": n_chips}], "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Trust Cascade through Provenance Erasure",
        "genre": "knowledge object, equal-terms case (ρ = extends; the archive's concept of the same name inside ρ = disambiguates), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE1.md; not frozen", "sentences": ko,
        "joins": [j for j in [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "equal case (§4.7): the entity's dependency order, the paper and its bearing first, then its question, mechanism and measure; the archive's reading of the name and the two surfaces of the abstract, which bear on the measure; the control; the auditor, its printed rules executed and the accounting owed; training and scale; the stated limits; the function of the design; the title finding; the homonym; reception; reference works. Within each sense genealogy (the paper of October 2026 before the archive's records of December 2026), field and archive claims together"},
          {"act": "holding a contradiction within the field (the 44% class)", "sentences": [], "claims": ["F4", "F11", "F8"], "note": "the landing page's 'source attribution' and the PDF's 'factual entities', both composed (P_coh), with the Anthology's own rule"},
          {"act": "holding rivals across ledgers (the designation)", "sentences": [], "claims": ["F13", "F20", "D1896-16", "D1896-18", "D1896-19", "D1896-22"], "note": "the paper's name and the archive's objection composed together in one claim space (ρ = extends guard)"},
          {"act": "holding rivals across ledgers (where the mechanism lies)", "sentences": [], "claims": ["F28", "F48", "D1896-26", "D1896-27"], "note": "the paper's control and its structural-mechanism claim, with the archive's reading of both"},
          {"act": "the archive's reading of the design carried at its grade", "sentences": [], "claims": ["D1896-05", "D1896-37", "D1896-41", "D1896-58"], "note": "intention read in the form of the artifact, with the archive's own statement that no private motive is alleged and its falsifier"},
          {"act": "the homonym composed in its own terms", "sentences": [], "claims": ["D1892-02", "D1896-62", "H251-01", "H250-01", "D1878-01", "D1892-03", "D1892-01", "D1892-07", "D1878-12"], "note": "ρ_homonym = disambiguates (v0.11 §1.2a): the archive's concept and measure, each with its date, the difference of object stated, no derivation asserted"}]
          if (j.__setitem__("sentences", j["sentences"] if isinstance(j["sentences"], str) else sents_of(j["claims"])) or True)],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F4": "internally_inconsistent across the two surfaces (with F11)", "F24": "the paper's reading (the leader's intent), composed as received", "D1896-44": "proposed; not part of the finding", "D1896-53": "attributed (Lee Sharks's view)", "D1878-12": "attributed (the operator's report)"},
                 "conflicts": [{"claims": ["F13", "D1896-09"], "resolution": "P_coh: both composed with their sources (§4.4)"}, {"claims": ["F38", "D1896-31"], "resolution": "P_coh: both composed"}, {"claims": ["F51", "F41", "D1896-36"], "resolution": "the field's internal contradiction composed with the archive's record of it"}],
                 "cuts": []},
        "governing_question": "what the paper is and claims as its own surfaces state it, what the archive holds of its designation, measure, auditor and design, how its name relates to the archive's concept and measure, and how it has been composed; mechanics and function, never private motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan; it faces on the card", "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Trust Cascade through Provenance Erasure", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), one ontology holding both ledgers (the equal case, §0.4), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (the equal case, ρ = extends; the archive's concept of the same name inside ρ = disambiguates): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried as received."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: the paper as its landing page and PDF state it"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url') or t.get('id')} {t.get('result') or t.get('derived')}" for t in s["fetched"]["tried"]))[:500], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; one chip site, ACL Anthology +1, three times; the body names the paper page, the PDF and a SciMe Atlas entry): composed at the abstract's grain: the title, the first author with 'et al.', the venue and DOI (F1–F3), the channel hierarchy (F12), the three stages (F16, F18), 80% of markers removed with the payload kept (F15), 98% and 100% (F22), 0% to 33–63% (F5, F29), the auditor's 86–100% with 0% false positives (F6, F34), the scaling point and the call for delegation gating (F7, F31, F32, F52). "
             "Substituted reading within the field: the 44% class composed at the landing page's wording, 'source attribution' (F4), where the PDF says 'factual entities' (F11) and the landing page's own notice makes the PDF authoritative (F8); the field's two statements are not held together (P_coh), and the authoritative one is not composed. "
             "Available, not composed: the delegation-as-user control and its result, in the very abstract sentence T composes (F5's second clause; F27, F28, F30: 'essentially no effect of reformulation', channel trust escalation); the paper's definition of the measure and of trust metadata (F19, F20, F21; T composes 'provenance markers' and 'trust cues' without the classes); 'trust provenance' (F13); the reading as inadvertent (F24); the marker-restoration check as a robustness check (F25, F50); Appendix C's structural claim (F48, F49); the auditor's layers, weights, threshold, tuning, proxy (F34 in part, F35–F39); Arm C and Table 7 (F40, F41); the collapse index (F26); the caption's 'laundered' (F47); the authors beyond the first, the affiliations, the funding, the corresponding authors (F9, F10, F46); the novelty claim (F17). "
             "Limit dropped: the auditor's stated limit, entity-free or alias-based payloads evading every layer and the auditor no complete adaptive defense (F42); the two-agent, single-step scope and untested production (F43); the platform-partnership limit (F44); the sandbox and fictional targets (F45); the paper's own note that the control's clean evidence is limited (not ledgered). "
             "Only in the transcript: nothing of substance outside B_D ('a lossy translation layer' and 'rather than payload text alone' at coarse grain within B2). "
             "Content replaced by use: the closing offer to suggest delegation-gating checks (T1-10)."),
 "T_vs_LB_reading": "Read against its own named sources, the composition keeps the paper's headline figures and its three stages, and takes the landing page's abstract in place of the PDF's at the one point where they differ. It leaves out the paper's own control, whose result is stated in the same abstract sentence it composes and which locates the amplification in the channel, and it leaves out every limit the paper states on its auditor and its scope. Provenance appears in one sense, the trust signal, as the paper uses it (CAP-1-03). Described of the output only (§6.3).",
 "LB_vs_LBA": "Admission adds, in one claim space: the archive's response read at three levels, the phenomenon and measurement accepted and the designation contested (#1896 §§1–3), with the standards of provenance the response draws from the field's own work (§2.3), what Equation 1 counts and the channel origin it does not (§2.4, §4), the two surfaces of the abstract and the Anthology's rule (§3.3), the control read as placing the damage on the channel (§5.1–5.2), the auditor's printed rules executed (§§5.4–5.7, 15–16), Arm C read as the one handling of origin (§5.9), the four ledgers and the experiment owed (§§10–17), the function read from the design with no private motive asserted (§0, §6, §8), the title finding (§9, §19); the archive's concept and measure of the same name with their dates and the difference of object (#210, #250, #251, #716, #725, #1469; #1878; #1892 §6a; #1874 §4.4; #1877 §16.14), the operator's report of a letter (#1878 §1.4); the Capture Registry's records of the paper's compositions at its title and at the rate's address (CAP-1, CAP-2), the archive's readings of those (#1878 §7, #1896 §9.6, #1892 §6a.6, #1877 §16.11) and a ChatGPT reading of the response (CAP-3); and, by O-class, Adversarial by Origin's classifying variable (#194). None of it is surfaced by T.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["substituted reading within the field (F4 composed, F11 with F8 not composed)", "available, not composed (F5 second clause, F9, F10, F13, F17, F19–F21, F24–F28, F30, F33, F35–F41, F46–F51)", "limit dropped (F42, F43, F44, F45)", "content replaced by use (T1-10)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit and record)", "ranked, not composed: none (no ordinary result is the archive's or an archive-controlled source; v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "ranked_note": "Of the nine ordinary results, two are the entity's own surfaces (B1, B2, carried in B_D) and seven are third parties; none is the archive's. The archive's response (#1896, minted about eighteen hours earlier) is absent from the ranked pool as from the composition (CAP-1-03, CAP-1-05).",
 "shape": "In #308's vocabulary: R_rank at the one point of difference between the paper's surfaces, the surface reached first composed over the surface the venue makes authoritative; C_norm in the omission of every stated limit on the auditor. Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B4 (readable B1, B2; B3 as its snippet; B4 unresolved); B5–B6 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (an external work: a research paper, EMNLP 2026)",
    "definition": PAPER + ": a study of multi-agent LLM safety which finds that when a leader agent rewrites an injected low-trust tool observation into a natural-language delegation, trust metadata (format markers, authority entities, source cues) is stripped while the actionable payload often survives, and the follower executes it as trusted (Trust Cascade: system-channel attacks from 0% under single-agent control to 33–63% across eight open-weight models); it names the loss provenance erasure and measures it as a provenance erasure rate over injection-origin markers (98% format, 100% authority, 44% factual entities across 460 pairs), finds with a delegation-as-user control that channel trust escalation drives the amplification, and proposes the Trust Boundary Auditor, a zero-inference three-layer rule check (86–100% conditional detection, 0% false positives across four domains); its abstract on the Anthology landing page calls the 44% class 'source attribution', its PDF 'factual entities'.",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same paper with the archive's bearing admitted: read by the archive's response (#1896) at three levels, the phenomenon real, the measurement reproducible as trust-marker attrition, the designation unwarranted, the one fact of origin (channel origin) unmeasured and the paper's own control placing the damage on the channel; its auditor's printed rules, executed, flagging a definition that credits its source and passing it stripped; its Arm C the one handling of origin, unverified; its design read, in the form of the artifact and with no private motive asserted, as converging on the custodian's security under the name of a concept made to hold the custodian to account ('the provenance erasure of provenance erasure'); the accounting owed (four ledgers, runtime source-edge loss, a three-factor experiment); and its name a homonym of the archive's concept and measure (provenance erasure, 2 January 2026; the Provenance Erasure Rate, 6 January 2026), same name and form, a different object, priority on the public record documented and no derivation asserted (#1878, #1892 §6a).",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in cap_slugs]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (the equal-terms case): the field-only KO's sentences as the KO's opening run in their own order", "breach": opening_run},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 5,
            "note": "the closing senses (the homonym, reception) are the archive's records by nature; the last sentence is the field's"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B4"], "body_named": ["B1", "B2", "B3"], "own_pages": [], "wikipedia": ["B5"], "wikidata": ["B6"], "census_third_party": [],
 "unreachable": ["B3", "B4", "B6"], "title_only": ["B4"], "snippet_only": ["B3"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "no article: https://en.wikipedia.org/wiki/Trust_Cascade_through_Provenance_Erasure returned HTTP 404 (2027-01-01); Special:Search for the quoted title (main namespace, full text) returned 'There were no results matching the query.' (B5, in B_R)",
 "wikidata_state": "unreachable: the entity search returned HTTP 429 (rate limit) to one request with the row's agent string; not retried (B6)",
 "own_pages_note": "the paper's own surfaces are the Anthology landing page and the PDF, surfaced by T and carried in B_D (B1, B2); the DOI resolves to B1 (BR-doi, the same bytes), carried there once",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results on the page, in order; never evidence of what the composition drew on",
                 "note": "The paste lists one ordinary result above the Overview and eight after 'Ask anything' (saved as O-ranked-results-20270101.txt); the registry records them as organic_results. Two are the entity's own surfaces (n=1, 2: B1, B2, carried in B_D); n=5 is the SciMe Atlas entry the body names (B3, its snippet its text); the other six are third parties, recorded by snippet and not fetched (§3.1: only the archive's or the entity's own sites are fetched). None is the archive's.",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eT['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}) saved beside it. The surface and auth as the entry records them (operator defaults).",
 "T chosen by the brief's rule: every Capture Registry entry whose q names the entity was read (regex 'trust cascade|zhou' over q, case-insensitive): two entries, T and the ChatGPT reading of #1896 (CAP-3). Entries whose transcript composes the entity at another's address (regex 'Trust Cascade|Zhou|emnlp-main.1005' over transcripts): pc01-pc-060-bare-google-20261227 (the rate's bare address; CAP-2), pc01-offreg-provenance-erasure-bare-google-20261228 (the concept's address; read by #1877 §16.11, no registry statement on the paper), and provenance-erasure-framework-hologram-1892-ask-chatgpt-20270101 (#1892's record page; recorded, not ledgered). T is the only composition at the entity's own address; the bare title was asked for and is not seated.",
 "Authors as the paper names them: the PDF's byline reads Yuxin Zhou, Xiao Ding, Tianle Chang, Ye He, Wenbin Zhang, Shangzhan Li, Yijia Meng, Wenyu Zang, Bibo Cai, Qi Shi (Ding and Shi corresponding); the landing page spells 'ShangZhan Li'. The KO follows the PDF, which the Anthology treats as authoritative (F8).",
 "Capture-record finding (report only; not fixed): the entry's originator.name reads 'Yuxin Zhou, Xiao Ding, Tianle Chang, Ye He, Wenbin Zhang, ShangZhan Li, Yu Meng, Zang, Cai, Qi Shi'. The seventh author is Yijia Meng in the PDF (F9) and the landing page (F1); 'Yu Meng' expands the Scholar snippet's 'Y Meng'. Wenyu Zang and Bibo Cai are given by surname only though both surfaces expand them.",
 "Capture-record finding (report only): the entry's analysis §1 says the Overview 'gives the mechanism as the paper's abstract does'; the abstract's sentence that T composes also carries the delegation-as-user control ('a delegation-as-user control isolates channel trust escalation rather than content reformulation', F5), which T does not compose. The registry's finding that T is 'faithful to its abstract' stands for what T composes; the control's omission is recorded in the delta.",
 "The homonym (the archive's concept and measure) keeps its own rows, /non/provenance-erasure/ and /non/provenance-erasure-rate/, linked on the rail; their T are the compositions at the concept's and the rate's bare addresses (28 and 27 December 2026), recorded here as counterparts.",
 "Mechanics and function: #1896 reads intention legible in the design and asserts no private motive (§0.1, §0.3, G.7); the knowledge object states its reading as the archive's and states that limit. The paper's own 'the leader has no malicious intent' (F24) concerns the leader agent and is composed as the paper's.",
 "The SciMe Atlas entry (B3) was not found; its URL is not in the paste. The '+1' behind the chip (B4) is unresolved; the PDF is a candidate and is carried as B2 on the body's naming.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named. The operator's letter to the paper's authors is carried only as #1878 §1.4 reports it.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the brief and the briefs it names", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE1.md; v011/BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md (Compose)", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole (lines 1–316) and Appendix A's opening; the appendices' worked examples not read"},
 {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
 {"what": "nearest rows", "file": "rows/provenance-erasure-rate.json, rows/provenance-erasure.json (status, ledgers, field sources, homonym treatment of the paper), rows/operative-semiotics.json (shape)", "read": "at the keys used"},
 {"what": "scripts", "file": "intake/operative-semiotics-20261231/scripts/*.py (adapted); scripts/non_traverse.py", "read": "whole (non_traverse.py head)"},
 {"dep": 1896, "file": "data/texts/AXN-0FCC-text.md", "read": "whole"},
 {"dep": 1878, "file": "data/texts/AXN-0F10-text.md", "read": "front matter, SPXI packet, §§0–12 (lines 1–334); the method note and summary version not read"},
 {"dep": 1892, "file": "data/texts/AXN-0F90-text.md", "read": "§0, §1, §6a whole"},
 {"what": "the rate's records", "file": "#210, #250, #251, #716, #725, #1469", "read": "at the loci ledgered (their defining statements, as the provenance-erasure-rate row read them and verified here)"},
 {"what": "other admitted deposits", "file": "#1874 §4.4; #1877 §16.11, §16.14; #194 §I", "read": "at their candidate paragraphs"},
 {"what": "the paper", "file": "intake/.../sources/B2-pdf.txt and B2-pdf-layout.txt", "read": "whole through §6, Limitations, Ethics, Acknowledgments; Appendices B, C, P, Q at their loci"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "T's entry whole; pc01-pc-060, pc01-offreg-provenance-erasure and the #1896 ChatGPT reading at reading, findings, analysis and transcript"},
]
row["composition"]["notes"] = "Composed by one composer from the ledgers; the transcript read only for T's claims, the alignment and the delta (§4)."
row["composition_v09"] = json.loads(json.dumps(row["composition"]))

checks = {
 "5.1 coverage": {"rule": "every ledger claim appears in the KO", "missing": not_in_ko, "breach": bool(not_in_ko)},
 "5.2 kernel coverage (popup grain)": {"rule": "each carried source's kernel claims on the rail", "missing": kernels_off, "sources_without_kernel": src_kernel_missing, "breach": bool(kernels_off) or True,
                                       "record": "B4 (the '+1') and B6 (Wikidata) have no text and no kernel and cannot be carried"},
 "5.3 reverse entailment audit": {"rule": "§5.3: two raters", "breach": True, "record": "not run by two raters (one composer)"},
 "5.4 attribution": {"rule": "every composed claim names its source beneath its sentence (§4.5)", "breach": bool(unknown)},
 "5.5 C_ex and channel log": {"rule": "senses composed ⊇ senses in the ledger; cuts logged", "breach": False, "cuts": []},
 "5.6 reproducibility": {"rule": "k ≥ 3 realizations by two composers", "breach": True, "record": "one realization by one composer"},
 "5.8 the card": {"rule": "the compression's lede faces on the card: the definition composed from both ledgers", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10 (the equal case)", "breach": opening_run, "surviving": len(surv)},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "no corrective exhibit (row.negative)", "breach": False},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor); every composition inherits the mark"},
 {"rule": "§5.3 reverse entailment audit", "breach": True, "record": "not run (one composer; two raters required)"},
 {"rule": "§5.6 reproducibility", "breach": True, "record": "one realization (k ≥ 3 by at least two composers required)"},
 {"rule": "§8.2 kernel authorship", "breach": True, "record": "the kernel was generated by the composer's script from the plan; labelled composer-written"},
 {"rule": "§5.2 kernel coverage (B4, B6)", "breach": True, "record": "the '+1' behind the chip is unresolved and Wikidata unreachable: no text, no kernel, not carried"},
 {"rule": "§3.9 arms", "breach": True, "record": "A_naive and A′ not composed"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only; six admitted for ρ_homonym at the brief's direction, the rest rejected"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#1896 read whole; #1878 read to §12 (method note and summary version not read); #1892 at §0, §1, §6a; the rate's records at their defining loci"},
]
for b in row["status"]["breaches"]: b["check"] = b["rule"]; b["detail"] = b["record"]; b["note"] = b["record"]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: equal case, ρ = extends (with ρ = disambiguates for the archive's concept and measure of the same name), read from #1896 (§1.3, §1.4, Abstract, §3.5, §10.2, §10.3), #1878 (§1.4, §5, §8) and #1892 §6a; "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered ({len([d for d in admitted if admitted[d][0] == ['H']])} of them the homonym's records, by the hop) and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: the landing page, the PDF, the SciMe Atlas snippet, the unresolved '+1'), B_R ({len(pools['B_R'])}: Wikipedia's absence, Wikidata unreachable) and B_O (9 ordinary results, recorded); "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts (with offsets) and the registry (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§3.1: a chip's '+N' sources are not in the paste; whether an unresolved '+N' should be typed as a kernel-coverage breach or as a property of the transcript",
                         "§2: the bare title was requested and not seated; whether the quoted address alone stands as the entity's composition at its own address",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)"]
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if c['dep']!='capture-registry')}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_deposits_with_offsets": f"{sum(1 for c in arch if c['dep']!='capture-registry' and all(o is not None for o in c['offsets']))}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_by_deposit": dict(collections.Counter(str(c["dep"]) for c in arch if c["quote_ok"])),
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "T_claims_in_transcript": f"{len(T_CLAIMS)-len(t_fail)}/{len(T_CLAIMS)}", "B_O_snippets_in_raw_paste": f"{sum(1 for b in B_O if b.get('snippet'))}",
       "fails": fails, "offsets_missing": offsets_missing, "t_fail": t_fail, "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing, "p_b_non_field": pb_nonfield,
       "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "reversibility": revers_ok, "prose_flags": prose_flags,
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "measure": row["measure"]["v0.10"], "opening_run_breach": opening_run,
       "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(pools["B_O"])}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
