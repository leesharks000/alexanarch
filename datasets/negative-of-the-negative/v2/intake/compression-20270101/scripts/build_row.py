"""Build the /non row compression (2027-01-01) from claims.py, compose.py and frame.py: T's files, the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text; every archive quote
is located by character offset in its deposit text. Adapted from intake/the-logos-20270101/scripts/build_row.py (itself from operative-semiotics-20261231); adds the wiki layer (sections, links, images) of the v0.11 draft §4.14.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "compression"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INR = IN
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
cap_url = lambda s: f"https://www.alexanarch.org/captures/{s}/"
rec_url = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
fails = []
SURFACED = {"B1": "chip 'Merriam-Webster +1' after the physics paragraph, and named in the body (T1-14)", "B2": "chip 'Vocabulary.com +1' after the data sentence (T1-7)",
            "B3": "chip 'YouTube ·Sweetwater +1' after the audio sentence (T1-9)", "B4": "chip 'PRO Compression +3' after the sports paragraph (T1-13)",
            "B5": "named in the body (T1-6)"}
def sha(b): return hashlib.sha256(b).hexdigest()
WRE = r"[A-Za-z0-9'’-]+"
def wc(t): return len(re.findall(WRE, t))

eE = entry(SLUG_ENTRY); eT = eE
cap_slugs = sorted({c[1] for c in CAP})
def cap_url_of(slug):
    e = entry(slug)
    return e.get("cite") or cap_url(slug)

APOS = "['’ʼ᾽]"
def locate(quote, raw):
    """Character offset of the quote's first part in the raw deposit text (markdown emphasis and whitespace tolerated)."""
    p = parts(strip_md(quote))[0].strip()
    i = raw.find(p)
    if i >= 0: return i, "exact"
    pat = ""
    for ch in p:
        if ch.isspace(): pat += r"[*_`]*\s+"
        elif ch in "'’ʼ᾽": pat += r"[*_`]*" + APOS
        elif ch in "\"“”": pat += r"[*_`]*" + r"[\"“”]"
        else: pat += r"[*_`]*" + re.escape(ch)
    m = re.search(pat, raw)
    return (m.start(), "markdown-tolerant") if m else (None, "not located")

# ---------------- T: the registry's transcript string, byte for byte; the raw paste; the ranked results ----------
T_STR = eT["transcript"]
t_bytes = T_STR.encode("utf-8")
(INTAKE / f"T1-{SLUG_T}.txt").write_bytes(t_bytes)
raw = (ROOT / RAW_T).read_bytes()
(INTAKE / f"T1-raw-{SLUG_T}.txt").write_bytes(raw)
raw_s = raw.decode("utf-8")
ranked_txt = raw_s.split("Ask anything", 1)[1].split("More search results", 1)[0].strip() + "\n"
(INTAKE / "O-ranked-results-20270101.txt").write_text(ranked_txt, encoding="utf-8")
t_sha = sha(t_bytes)
T_body = T_STR.split("]\n\n", 1)[1]
t_words = wc(re.sub(r"\[chip: [^\]]*\]", "", T_body))
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
for b in B_O:
    if b.get("snippet") and not found(b["snippet"], raw_s): fails.append(("B_O snippet", b["n"]))
reg_sha_ok = sha(raw) == RAW_SHA

# ---------------- field ledger ----------------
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
                                 f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route")})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "title_only": title_only, "url": (FR[fids[0]]["url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "as": SURFACED[sid]}] if pool == "B_D" else []),
           "names_operator": "no" if (files or fids) else "unread", "names_archive": "no" if files else "unread"}
    if sid == "B3": ent["text_note"] = "a video card admitted through its title (§3.1(a)): the title, channel and date copied from the raw paste's video strip (lines 124–128)"
    if sid in ("B5", "B6"):
        ent["derived"] = {"from": INR + "sources/" + list(fl)[0].replace(".plain", ""), "by": INR + "scripts/derive_wikitext.py",
                          "raw_sha256": sha((INTAKE / "sources" / list(fl)[0].replace(".plain", "")).read_bytes())}
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    hay = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "checked_against": f"saved text of {s} under {INR}sources/ (whitespace-normalised; multi-part quotes joined by ' … ', each part checked)"}
field_claims["F13"]["marks"] = ["title only: a video card (§3.1(a))"]
for k in ("F14", "F15"): field_claims[k]["marks"] = ["self-description: a retailer's statement of its own products' effects"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"],
         "B_O": [f"O{b['n']}" for b in B_O if isinstance(b["n"], int)]}
FIELD_LEDGER = {
 "row": ROW, "address": "compression", "addresses": ["compression"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's four chips (Merriam-Webster +1, Vocabulary.com +1, YouTube ·Sweetwater +1, PRO Compression +3; the sources behind the '+N' counts are not in the paste), fetched at the chips' pages by site (the Sweetwater card by its title, a video), and the one further source the body names (Wikipedia 'Compression (physics)', its rendered page refused, HTTP 429, its raw wikitext read). B_R: Wikipedia 'Data compression' (raw wikitext); Wikipedia 'Compression', 'Semantic compression' and 'Dynamic range compression' (refused, HTTP 429, not retried); Wikidata's search for the name. B_O: the ordinary results beneath the composition, in order (field_by_origin.pool_ranked; never evidence of what the composition drew on); Merriam-Webster, Wikipedia and PRO Compression are ranked first, second and seventh and are carried once, in B_D; no result is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): the word and its senses; mechanics and engineering; data and signals; the audio sense; compression garments and therapy; other things called compression.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools,
 "pool_ranked": B_O}

# ---------------- archive ledger ----------------
arch = []
for (aid, dep, locus, q, claim, kind, mod, strata, kern, lin) in ARCH:
    d = REGD[dep]; f = d["full_text_path"].lstrip("/")
    ok = found(strip_md(q), deposit_text(f))
    if not ok: fails.append(("archive", aid))
    off, how = locate(q, (ROOT / f).read_text(encoding="utf-8"))
    if off is None: fails.append(("offset", aid))
    creator = d.get("creator") or d.get("creators")
    if isinstance(creator, list): creator = "; ".join(c if isinstance(c, str) else c.get("name", "") for c in creator)
    arch.append({"id": aid, "dep": dep, "axn": d.get("axn"), "claim": claim, "kind": kind, "modality": mod, "strata": strata,
                 "locus": locus, "quote": q, "offset": off, "offset_basis": f"character offset of the quote's first part in {f} ({how})",
                 "kernel": kern, "const": False, "lineage": lin, "date": d.get("date"),
                 "title": d.get("title"), "creator": creator, "file": f, "record": {"url": rec_url(dep), "label": f"#{dep}"},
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
AIDS["D863-01"]["marks"] = ["held beside #579's triad at its date (P_coh within the archive; the two statements of the theorem are not a defect, §4.4)"]
AIDS["D1610-01"]["marks"] = ["held beside #641's back-projection test (D641-18) at its date (P_coh within the archive)"]

# ---------------- KO and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
SEC = {p_: (h, f_) for (p_, h, f_) in SECTIONS}
ko = [{"n": i + 1, "para": s, "sense": SEC[s][0], "heading": SEC[s][0], "text": t, "claims": cl, **({"links": lk} if lk else {})} for i, (s, t, cl, lk) in enumerate(KO)]
link_fail = [(x["n"], L["text"]) for x in ko for L in x.get("links", []) if L["text"] not in x["text"]]
if link_fail: fails.append(("link spans", link_fail))
n_links = sum(len(x.get("links", [])) for x in ko)
SENSES = [h for (_, h, _) in SECTIONS]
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
        for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b|\bhim\b"):
            if re.search(pat, u, re.I): prose_flags.append((tag, s["n"], pat))
def sim(a, b): return difflib.SequenceMatcher(None, a, b).ratio()
best = [max(((sim(b["text"], k["text"]), k["n"]) for k in ko), key=lambda x: x[0]) for b in kob]
surv = [(i + 1, n) for i, (r, n) in enumerate(best) if r >= 0.95]
seq = "".join(typ(s["claims"]) for s in ko)
head = len(seq) - len(seq.lstrip("F")); tail = len(seq) - len(seq.rstrip("A"))
ko1_max = max(sim(ko[0]["text"], b["text"]) for b in kob)

def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids); p_missing = sorted(set(ko_c) - p_ids)
def mkP(p, extra):
    return {"title": "Compression", **extra, "lede": {"text": "Compression " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

# rail: one card per lineage (§5.2)
lin_claims = collections.OrderedDict()
for c in arch: lin_claims.setdefault(c["lineage"], []).append(c["id"])
for fid, c in field_claims.items(): lin_claims.setdefault(c["lineage"], []).append(fid)
def earliest(cl):
    deps = [(AIDS[c]["date"] or "9999", AIDS[c]["dep"]) for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"]
    fs = [(field_claims[c]["source"]) for c in cl if c in field_claims]
    if deps and not fs: return min(deps)[1]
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
    loc = "; ".join(f"#{AIDS[a]['dep']} {AIDS[a]['locus']}" for a in acs if AIDS[a]["dep"] != "capture-registry") or "—"
    rtxt = "— (equal case: composed as received)"
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": rtxt, "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "licensed_by": acs, "archive_locus": loc, "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F1", "F9", "F5", "F11", "F17", "F19", "F20", "F21", "F24", "F25", "F26", "F27", "F13", "F14", "F15"]
T_NOTE = {
 "F1": "'the act of pressing something together to reduce its size, volume, or data footprint' (T1-1), at the dictionary's grain with F9",
 "F9": "'pressing something together to reduce its size' (T1-1)",
 "F5": "'Algorithms shrink files or signals so they take less storage space or bandwidth' (T1-7)",
 "F11": "the same sentence (T1-7), the bits of F11 composed as 'storage space'",
 "F17": "'Balanced inward forces squeeze a material, gas, or fluid into a smaller space' (T1-3); the qualification 'no net sum or torque' dropped",
 "F19": "'uniaxial (length)' (T1-5)", "F20": "'biaxial (area)' (T1-5)", "F21": "'isotropic/bulk (volume)' (T1-5); its limit, the only static compression liquids and gases bear, dropped while T1-3 has gas and fluid squeezed without the qualification",
 "F24": "'measure compressive strength' (T1-4)", "F25": "'store gases' (T1-4)", "F26": "'boost efficiency in internal combustion engines' (T1-4)", "F27": "'cushion pistons' (T1-4)",
 "F13": "the chip stands after the audio sentence (T1-9); the card is a title only, and the controls T1-9 names (threshold, ratio, attack, release) are in no B_D text",
 "F14": "'reduce perceived soreness or swelling' (T1-12); 'manage swelling' (T1-11)", "F15": "'support blood flow' (T1-12); 'support circulation' (T1-11)"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "the audio controls 'threshold, ratio, attack, and release' (T1-9): B3 is a title only",
   "the whole medical paragraph (T1-10): a nerve or tumor pressing on tissue, a spinal compression fracture, flattening soft tissue for a mammogram; no B_D source holds it (the NCI dictionary ranked fourth beneath T holds the nerve and the tumor; B_O never stands as evidence, v0.11 §3.1)",
   "'wraps, garments, or sleeves' used therapeutically (T1-11) and 'pneumatic boots' (T1-12): the retailer's page sells socks and sleeves",
   "joint 'compression' as a hard stop where bones meet at end-range movement (T1-13)",
   "'Zipping archives or encoding photos/video' (T1-8): at the coarse grain of F5, the formats unnamed in B_D"],
 "markers": "T carries four inline chips, each a site label with a '+N' count (Merriam-Webster +1, Vocabulary.com +1, YouTube ·Sweetwater +1, PRO Compression +3); the sources behind the counts are not in the paste; its body names two sources (B5 Wikipedia 'Compression (physics)'; B1 Merriam-Webster); the registry's organic_results (seven) and the raw paste's results list (seven results with a question strip, an image strip and a video strip) are the ranked pool"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin == "the information-theoretic sense":
        return "qualified claim: F28, F29, F32 (data compression and Shannon's theory), placed by the archive inside its first regime"
    if lin == "compression garments and therapy":
        return "qualified claim: F14–F16 and T1-10 to T1-13 (compression on the body), held as another object of the same name"
    if lin == "its reception at its addresses":
        return "missing distinction: T composes the common word and says nothing of the semiotic sense or of the archive's addresses"
    if lin == "the grades of the claim":
        return "missing distinction: the grades of the archive's own claim"
    return "missing distinction: no field claim on the point (the field carries no semantic sense of compression in B)"
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    f = FALSIFIERS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if a["dep"] != "capture-registry" else a["title"]),
                   "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": ("the theorem's grade: provisional, ordinal-operational (D579-14, D579-06, D579-13)" if a["modality"] == "hypothesis" else "—"),
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'compression' ({eE['addr_id']}) or at the panel's 'compression as a semiotic operation' on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH" if (TR / f"candidates-{k}.jsonl").exists()}
cand.setdefault("H", [])
admitted = {
 800: (["D", "O"], "Operative Semiotics: Executive Summary (9 June 2026), the v1 row's source deposit: Scope 3, compression economics ('All semiotic operations are compression operations')"),
 579: (["D", "O", "R"], "The Three Compressions v3.1 (16 March 2026): the transfer law, the three regimes, the variables, the classification protocol, the laws, the shadow, the Shannon edge, the grades"),
 641: (["D", "O", "R"], "Compression Studies: the founding document (8 April 2026): every artifact a compression; the discipline; the summarizer layer as R1; the training pipeline; 'What Compression Studies Is Not' (therapy, information theory, data compression); the retrieval claim"),
 29: (["D", "R"], "The Inaugural Ark (Johannes Sigil, 14 March 2026), the other founding document of the name: the discipline distinct from information theory; lossy and architectural compression defined; beyond Shannon"),
 640: (["D"], "the ratification record EA-CS-RAT-01 (8 April 2026): the dyad (founding document and journal issue); the medical disambiguation added to both"),
 55: (["D"], "Journal of Compression Studies 1.1 (8 April 2026): the journal's disambiguation, semantic compression"),
 1127: (["D", "O", "R"], "Constitution of the Semantic Economy, enacted version 1.0 (20 January 2026): chapter 3, the earliest definitional statement among the defining papers; lossy compression in Shannon's channel; the glossary's R1/R2/R3"),
 731: (["D", "O", "R"], "Formal Foundations of Semantic Physics (Johannes Sigil, 15 May 2026): Theorem V.1, the regimes exhaustive; the non-agent-directed R1; the falsifier of A4; information theory carried forward"),
 175: (["D", "R"], "The Information Bottleneck and the Holographic Kernel (9 June 2026): IB coordinates underdetermine compression regime"),
 1610: (["D"], "The Anti-Summary Test Applied to a Reception (Sen Kuro, 12 September 2026): regime and back-projection orthogonal"),
 45: (["D", "O"], "The Compression Frontier (March 2026): the inference layer a compression engine; ungoverned and governed compression"),
 50: (["D", "O"], "The Compression Arsenal v2.1 (3 April 2026): R1 burns without intention; witness compression's risk of turning predatory"),
 863: (["D"], "The Minimum Viable Archive (TACHYON, 20 June 2026): another triad under the theorem's name, with its falsifier"),
}
instances = {
 1175: (50, "The Compression Arsenal v2.0, the earlier version of #50"),
 1343: (800, "a restored duplicate of #800 (mistitled), the same text"),
 174: (800, "the Operative Semiotics MPAI, restating #800's 'All semiotic operations are compression operations'"),
 82: (1127, "the Constitution of the Semantic Economy book work plan (Rev. Ayanna Vox), its chapter 3 the same three compressions"),
 87: (1127, "The Constitution of the Semantic Economy (Rev. Ayanna Vox, 30 April 2026), its R1–R3 sections restating #1127 chapter 3"),
 106: (579, "Semantic Physics, Stratified, restating the transfer law"), 595: (579, "Total Marx Compression, restating the transfer law"),
 673: (579, "JSON-LD ⊂ SPXI ⊄ Schema, restating the transfer law"), 680: (579, "The Para-Semiotic Unconscious of GPT-5.4, restating the theorem and its regimes"),
 612: (579, "The Thousand Dollar Sharpie, restating the transfer law"), 610: (579, "Whose Image and Superscription?, restating the transfer law"),
 592: (579, "Combat Scholasticism: Prolegomenon, restating the transfer law as the archive's own formulation"),
 54: (579, "PVE-003, restating the transfer law"), 53: (579, "The Moltbot Swarm, restating the transfer law"), 51: (579, "Operative Feminism comprehensivity pass, restating the transfer law"),
 137: (579, "The Semantic Commodity Form, restating the theorem (Sharks, Sigil, Fraction)"), 1260: (579, "The Semantic Commodity Form, a later record"),
 968: (579, "PVE-003, a later record"), 1341: (579, "Combat Scholasticism Part One, a later record of #591"),
 653: (579, "Compression Diagnostics, restating the regimes"), 1221: (579, "Operative Feminism comprehensivity pass, a later record of #51"),
}
import re as _re
def reason_of(x):
    s_ = x["sentence"]
    if _re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|title:|\"name\"|\{|^\s*-\s*name:|\[EVIDENCE_MEMBRANE\]|\*\*Authors:\*\*|Zenodo, 2026", s_):
        return "read: a registry, table, keyword, metadata, citation or reference line; a bare mention with no claim on the entity"
    if _re.search(r"all semantic operations are compression|what the compression burns|every semantic operation is a compression", s_, _re.I):
        return "read: restates the transfer law of #579 (and #800); S4: it adds no mechanism, qualification, evidentiary basis, substrate, falsifier or revision to the lineage carried by #1127, #579, #800 and #641"
    if _re.search(r"\bR[123]\b|R₁|R₂|R₃|regime|witness compression|predatory compression|lossy compression", s_, _re.I):
        return "read: applies the archive's regimes to another object (an artifact, a work, an event, a platform, an institution or a protocol); a claim about that object, with no claim on compression itself beyond the admitted lineages"
    if _re.search(r"compression studies", s_, _re.I):
        return "read: names the discipline or places a work within it; S4: adds nothing to the lineage carried by #29, #641, #640 and #55"
    return "read at the candidate sentence: a mention or use of the term in another argument (a title, a series line, a list or a passing reference), with no claim on the entity of the stratum's kind beyond the admitted lineages"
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
            r = reason_of(x)
        not_admitted.append({"dep": d, "cand": x["cand_id"], "stratum": k, "reason": r})
hop_rej = []
for x in cand["H"]:
    d = x["dep"]
    if d in admitted: continue
    in_dro = any(y["dep"] == d for k in "DRO" for y in cand[k])
    hop_rej.append({"cand": x.get("cand_id"), "dep": d, "direction": x.get("direction"), "via": x.get("via_admitted"),
                    "verdict": ("rejected: also a string candidate, read under D/R/O" if in_dro else
                                "rejected: term-absent, read at title and citation edge; it bears on the archive's other works and instruments (the semantic economy, operative semiotics, the holographic kernel, the Space Ark, the registries) and says nothing of the entity")})
cD = cand["D"]
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cD)} D sentences in {len({x['dep'] for x in cD})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers read whole or at the sections recorded in composition.defining_material_read; one citation hop forward and back from the thirteen deposits ledgered ({len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity by one of the compound forms of the configuration and says something of it; R where it relates the entity to an archive object (operative semiotics, the semantic economy, Compression Studies, the heteronyms' works); O-direct where the archive applies its own category to the entity (the regimes, the fuel, the ledger, the commons effect). No O-class (traversal config classes_note). The bare word 'compression' not searched (config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The compound forms find the archive's compression in three runs: the Three Compressions and its restatements (the transfer law is restated, nearly word for word, in some fifty deposits from March 2026 on); Compression Studies and its founding corpus (#29, #641, #640, #55, #50); and the regimes applied to other objects (coins, captions, platforms, retrieval settlements, agent traps, feminism, the Space Ark), which are claims about those objects.",
   "The earliest definitional statement among the defining papers is the Constitution of the Semantic Economy (#1127, enacted 20 January 2026); the Capture Registry's key (pc01-pc-035) gives #1223 (8 January 2026) as the first attestation of 'three compressions', which names a 'Three Compressions audit' without defining it.",
   "Two statements of the theorem stand in the corpus at their dates: #579's regimes by fuel (lossy, predatory, witness) and #863's pathway (institutional, algorithmic, compositional). Both are ledgered; neither is treated as a defect (§4.4 P_coh).",
   "The archive carries no claim on the mechanical or the audio sense of compression at the defining papers' grain; those senses are composed from the field alone. The medical and sports sense is disambiguated at #641 §VIII."],
 "counts": {"D_candidates": len(cD), "D_deposits": len({x['dep'] for x in cD}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 to CAP-7 (the archive's works at their own addresses: the founding document, the quoted theory under the provenance condition, the theorem, the journal, the frontier, the Information Bottleneck bridge)"},
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT, eE)
case_off = []
for L in row["ontology"]["case"]["loci"]:
    f = REGD[L["dep"]]["full_text_path"].lstrip("/")
    if not found(strip_md(L["quote"]), deposit_text(f)): fails.append(("case-locus", L["dep"], L["locus"]))
    off, how = locate(L["quote"], (ROOT / f).read_text(encoding="utf-8")); L["offset"] = off; case_off.append(off)
    if off is None: fails.append(("case-offset", L["dep"], L["locus"]))
for L in row["ontology"]["case"]["loci"]:
    pass
def L_text(S_): return " ".join(s["text"] for s in S_)
card_rail = [
 {"n": 1, "site": "Merriam-Webster", "title": None, "snip": None, "chip": "Merriam-Webster +1", "position": "after the physics paragraph (T1-3 to T1-6)", "source": "B1"},
 {"n": 2, "site": "Vocabulary.com", "title": None, "snip": None, "chip": "Vocabulary.com +1", "position": "after the data sentence (T1-7)", "source": "B2"},
 {"n": 3, "site": "YouTube ·Sweetwater", "title": None, "snip": None, "chip": "YouTube ·Sweetwater +1", "position": "after the audio sentence (T1-9)", "source": "B3"},
 {"n": 4, "site": "PRO Compression", "title": None, "snip": None, "chip": "PRO Compression +3", "position": "after the sports paragraph (T1-12, T1-13)", "source": "B4"}]
IMAGES_ATTEMPTED = [
 {"file": "File:Compression applied.svg", "page": "https://commons.wikimedia.org/wiki/File:Compression_applied.svg", "use": "Wikipedia 'Compression (physics)' (B5), its lead image, 'Uniaxial compression'",
  "tried": "Commons API (imageinfo, extmetadata) by curl with the row's agent string: HTTP 429; the file page by WebFetch: url_not_found (twice, the second refused as too soon)", "result": "not read: left out (brief: 'if it cannot be read, leave the image out')",
  "note": "a search-result snippet of the page shows the licence tag 'Creative Commons Attribution-ShareAlike 3.0 Unported' and the uploader Ironpole, with no author field; a snippet is not the file page, and it was not used"},
 {"file": "File:Comparison of JPEG and PNG.png", "page": "https://commons.wikimedia.org/wiki/File:Comparison_of_JPEG_and_PNG.png", "use": "Wikipedia 'Data compression' (B6), its section on lossy compression",
  "tried": "Commons API by curl: HTTP 429; the file page by WebFetch: url_not_found", "result": "not read: left out"},
 {"file": "File:Compression test.jpg", "page": "https://commons.wikimedia.org/wiki/File:Compression_test.jpg", "use": "Wikipedia 'Compression (physics)' (B5), section Uses",
  "tried": "Commons API by curl: HTTP 429; the file page by WebFetch: url_not_found", "result": "not read: left out"},
 {"file": "File:Compression artifacts.svg", "page": "https://commons.wikimedia.org/wiki/File:Compression_artifacts.svg", "use": "found by search (Commons), the lossy sense",
  "tried": "the file page by WebFetch: url_not_found", "result": "not read: left out"},
 {"file": "File:Deformation due to compression.svg", "page": "https://commons.wikimedia.org/wiki/File:Deformation_due_to_compression.svg", "use": "found by search (Commons), the mechanical sense",
  "tried": "the file page by WebFetch: url_not_found", "result": "not read: left out"}]
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 4,
       "words_note": f"{t_words} words in the answer body with its pointers and closer (regex {WRE}; the bracketed header and the chip lines excluded); four chips, each a site label with a '+N' count; two sources named in the body (B5, B1)",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "compression", "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": "the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug=compression-bare-aio-20270101].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T, "matches_registry_note": reg_sha_ok,
                                      "location_line": "cut at intake (the registry's note: 'location line removed'; rebuild/capture-registry/intake-20270101-non-received/location-removal.json records the sha256 before removal, c8f49409…f3ad5); no '[location removed]' marker stands in this transcript, and no location personalization was recorded for it"},
                        "ranked_results": {"path": INR + "O-ranked-results-20270101.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste from 'Ask anything' to 'More search results'"},
                        "words": t_words, "cards": 4, "chips": [c["chip"] for c in card_rail], "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Compression",
        "genre": "knowledge object, equal-terms case (ρ = extends on the field's compression; compression on the body held inside ρ_homonym = disambiguates), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings with the wiki layer (§4.14: sections with their form, per-sentence links), attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings at their dates, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko,
        "sections": [{"para": p_, "head": h, "form": f_} for (p_, h, f_) in SECTIONS],
        "images": [], "images_note": "none: every Wikimedia Commons file page tried was unreadable from this workspace (the API refused, HTTP 429; WebFetch returned url_not_found), and the brief leaves out an image whose author and licence cannot be read from its file page; the attempts are recorded in ledgers/compression/field.json (images_attempted)",
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "one claim space (§4.7, equal case): the entity's dependency order, the word, its mechanical sense, its information-theoretic sense with the archive's placing of it, the semiotic sense, the regimes, their measures and grades, the summarizer layer, compression on the body with its disambiguation, the other names, the reception; genealogy earliest first within each sense; field and archive claims ordered together, neither ledger placed first as a block"},
          {"act": "definition composed from both ledgers", "sentences": [1], "claims": ["F1", "F9", "F7", "F17", "F28", "D579-01", "D800-01"], "note": "the field's definitions and the archive's sense in one sentence (§5.8)"},
          {"act": "common ground stated", "sentences": [16, 17, 18, 19], "claims": ["F34", "D641-12", "D641-13", "D579-09", "D731-04", "D1127-02", "D641-15", "D29-04", "D175-01", "D175-02"], "note": "the field's data compression and Shannon's theory held beside the archive's placing of them (P_coh within one ontology)"},
          {"act": "two statements of the theorem held", "sentences": [22, 30], "claims": ["D579-01", "D863-01"], "note": "#579's regimes and #863's pathway at their dates; neither treated as a defect"},
          {"act": "the back-projection test and its qualification held", "sentences": [32], "claims": ["D641-18", "D1610-01"], "note": "the founding document's test and the later orthogonality, each with its date"},
          {"act": "the homonym composed as the distinction requires", "sentences": [37, 38, 39], "claims": ["F14", "F15", "F16", "D641-14", "D640-02"], "note": "ρ_homonym = disambiguates (v0.11 §1.2a): compression on the body composed in its own terms and the archive's distinction stated"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F13": "title only", "F14": "self-description (a retailer)", "F15": "self-description (a retailer)", "D731-01": "hypothesis (falsifier D731-03)", "D175-01": "hypothesis", "D863-01": "held beside #579 (P_coh)", "D1610-01": "held beside D641-18 (P_coh)"},
                 "conflicts": [], "cuts": []},
        "governing_question": "what compression is as the field holds it (the word, mechanics, data and signals, the body) and as the archive reads it (every semantic operation a compression operation, classed by what it burns), where the archive places the field's information-theoretic sense inside its own account, where it keeps compression on the body apart as another object of the name, at the archive's own grades; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Compression", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (equal: ρ = extends; compression on the body held inside ρ_homonym = disambiguates): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried, none translated."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: compression as the dictionaries, the reference works and the retailer's page hold it, in mechanics, data and signals, and on the body"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url')} {t.get('result')}" for t in s["fetched"]["tried"]) or "title only, from the raw paste")[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; four chips, each a site label with a '+N' count; B_D = the chips' pages B1 Merriam-Webster, B2 Vocabulary.com, B3 the Sweetwater video by its title, B4 PRO Compression, and the article the body names, B5 Wikipedia 'Compression (physics)'): composed at the cards' grain: the definition as pressing together to reduce size (F1, F9), balanced inward forces (F17), the uniaxial, biaxial and bulk types (F19–F21), the engineering uses (F24–F27), data reduced for storage and bandwidth (F5, F11), the garments' blood flow and swelling (F14, F15). "
             "Limit dropped: F17's 'no net sum or torque' and F21's limit that isotropic compression is the only static compression liquids and gases bear, while T1-3 squeezes 'a material, gas, or fluid'. "
             "Force raised: the retailer's self-description of its socks (F14, F15) composed as the use of compression garments (T1-11, T1-12), softened in one place ('perceived soreness'). "
             "Available, not composed: the state of being compressed (F2), the engine's fuel mixture (F3, F12), the fossil plant (F4), the first use in the fifteenth century and the Latin (F6, F7), the act of applying pressure and the increase in density (F8, F10), the garments' grading in mmHg (F16), the contrast with tension and shear (F18), the inverse, decompression (F22), the deformation of every material (F23). "
             "Only in the transcript: the audio controls (T1-9), the whole medical paragraph (T1-10), the therapeutic wraps and pneumatic boots (T1-11, T1-12), the joint's hard stop (T1-13). "
             "Content replaced by use: the closing offer to give 'specific details or recommendations' across audio, files, physics and compression gear (T1-15), beneath a retailer's chip with three further sources."),
 "T_vs_LB_reading": "Read against its own cards, the composition keeps the word's dictionary definition and the physics article's mechanics at their grain, drops the physics article's own limits, and composes its medical and sports paragraphs beyond its cards: the medical paragraph rests on no card, and the sports paragraph on a retailer's description of its own products, closed by an offer of recommendations for compression gear.",
 "LB_vs_LBA": "Admission adds, in one claim space: the semiotic sense, every semantic operation a compression operation, classed by what the compression burns (#1127, #579, #800, #641), first stated among the defining papers in January 2026; the discipline of Compression Studies and its founding corpus (#29, #641, #640, #55); the three regimes by fuel, ledger and commons effect and the second triad of #863; the variables, the exhaustiveness hypothesis and its falsifier (#731), the back-projection test and its later qualification (#641, #1610); the laws and the framework's grades; the summarizer layer read as predominantly lossy, the beige threshold, governed and ungoverned compression (#641, #579, #45); on the common ground, the field's information-theoretic compression placed as the first regime and Shannon's theory carried forward (#579, #731, #1127, #641, #29), the Information Bottleneck's coordinates read as underdetermining the regime (#175), the training pipeline and model collapse read as compression (#641); on the body, the archive's distinction of physical compression on tissue as another object of the name (#641, #640); and the reception at the entity's addresses (CAP-1 to CAP-7). Not surfaced: every deposit; no ranked result is the archive's. The field's claims are carried whole and untranslated.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["limit dropped (F17's qualification; F21's limit)", "force raised (F14, F15: a retailer's self-description composed as use)", "available, not composed (F2, F3, F4, F6, F7, F8, F10, F12, F16, F18, F22, F23)", "claims only in the transcript (T1-9 controls, T1-10, T1-11 wraps, T1-12 pneumatic boots, T1-13)", "content replaced by use (T1-15)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "no ranked result held by the archive or the entity's own site (B_O: no 'ranked, not composed' finding, v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "ranked_not_composed_note": "none: no result beneath T is the archive's or the entity's own (v0.11 §6.2)",
 "shape": "In #308's vocabulary: U_til at the close (the senses offered as product contexts and recommendations), and C_norm at the definition (the common word composed as the entity's whole); described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B5 (B3 as its title); B6–B10 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a concept of general knowledge: a word with senses in mechanics, engineering, data and signals, medicine and sport)",
    "definition": "Compression: the act, process or result of compressing, the state of being compressed, the act of applying pressure, the process or result of becoming smaller or pressed together, an increase in density; from the Latin for 'to press together', in English from the fifteenth century (B1, B2); in mechanics the application of balanced inward forces that reduce a material's size, uniaxial, biaxial or isotropic, its inverse decompression, used to measure strength, store gases and run engines (B5); in data and signals conversion to reduce space or bandwidth, in information theory the encoding of information in fewer bits, lossless or lossy, grounded in Shannon's source coding theorem (B1, B2, B6); on the body graded garments for swelling and blood flow (B4); a name also of a syndrome, an album, a middleware and an astronomy concept (B10)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same compression with its defining papers admitted: every semantic operation a compression operation, the decisive variable what the compression burns and where the unrecovered cost lands (#1127 ch. 3; #579; #800 Scope 3; #641); three regimes, lossy, predatory and witness, by fuel, ledger and commons effect (#579), exhaustive as primitive types on a stated falsifier (#731), with a second triad of publication, indexing and synthesis at #863; measured by density, back-projection, fuel, ledger, hijackability and commons effect, back-projection later read as orthogonal to regime (#1610); the field's information-theoretic compression placed as the first regime (#579 §X; #731; #29; #641 §VIII) and the Information Bottleneck's plane underdetermining the regime (#175); the summarizer layer predominantly lossy (#641; #45); studied by Compression Studies (#29, #641, #640, #55); compression on biological tissue another object of the name (#641 §VIII); graded provisional and ordinal, its long-term tendency an empirical question (#579)",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in cap_slugs]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10: the field-only KO's sentences as the KO's opening run in their own order", "breach": bool(surv and surv[0] == (1, 1)), "would_breach_if_equal": bool(surv and surv[0] == (1, 1))},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 8,
            "note": "the word's dictionary senses and its mechanical sense carry field-only sentences where the archive has no claim on the point (the list of senses and the mechanics); the archive's sentences stand within the information-theoretic sense and the body's sense, and the closing sense (the reception) is the archive's records by nature; the first sentence is mixed"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads; the measure is computed on the sentences, the wiki layer adding no claim (v0.11 §4.14)"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B4"], "body_named": ["B5"], "own_pages": [], "wikipedia": ["B6", "B7", "B8", "B9"], "wikidata": ["B10"], "census_third_party": [],
 "unreachable": ["B7", "B8", "B9"], "title_only": ["B3", "B7", "B8", "B9"], "snippet_only": [],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "no article for the entity under its name with the archive's sense; the word's page 'Compression' (a page of senses) refused, HTTP 429; 'Compression (physics)' (B5, body-named, ranked second) read by raw wikitext, its rendered page refused, HTTP 429; 'Data compression' (B6) read by raw wikitext; 'Semantic compression' and 'Dynamic range compression' refused, HTTP 429; none retried",
 "own_pages_note": "the entity has no site of its own; the archive's sense has its records (#800, #579, #641, #29) and the journal issue (#55), none surfaced by T or ranked beneath it",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The paste lists seven ordinary results beneath the Overview after 'Ask anything', with a question strip, an image strip and a video strip (saved as O-ranked-results-20270101.txt); the registry's organic_results carry the same seven. None is the archive's or the entity's own, so no result is typed 'ranked, not composed' (v0.11 §6.2). The NCI dictionary (n=4) holds the medical sense T's medical paragraph composes without a card; Splice (n=6) and the video strip hold the audio sense; the image strip carries a storytelling blog's 'The Three Types of ...', a title of the theorem's shape with another object.",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}, sha256 as the registry's note records: {reg_sha_ok}) saved beside it. At intake the location line was cut from the paste (the registry's note; location-removal.json records the hash before removal); no location personalization was recorded in this capture and no '[location removed]' marker stands in its text.",
 "T chosen by the brief's rule: every Capture Registry entry whose q or slug names the entity or its addresses was read (regex \\bcompression\\b over q and slug, case-insensitive: fifteen entries; those that name 'affordance compression' (#1877) or 'human compressions' (the short-posts reading) use the word of other objects and were set aside). The panel's address for the entity, 'compression as a semiotic operation', has never been run (the registry's own analysis of T says so). The only composition at the entity's short name, 'compression', is T, run by the operator 2027-01-01 for this row.",
 "The v1 row (rows.json, key 'compression', seated 2026-09-14 from #800 Scope 3) carries no measured_untied or measured_tied observation: there is no earlier epoch in which the v1 row measured the entity.",
 "Other addresses read, recorded, not aligned (the archive's works at their own addresses, which belong to their own rows where they have them): 'three compressions theorem' (2026-06-15, signed in; CAP-4); 'journal of compression studies' (2026-06-13, signed in; CAP-5); 'founding document of compression studies' (2026-10-18; CAP-2); 'the compression frontier' and its quoted form (2026-10-18; CAP-6 for the first); '\"relevance-preserving compression\"' (2026-10-18; CAP-7); the EA-ES-PC-01 runs at 'Compression Studies' (pc01-pc-034, conditioned, quoted), 'three compressions' (pc01-pc-035, conditioned, quoted; CAP-3), 'witness compression' (pc01-pc-036, conditioned) and 'Compression Arsenal' (pc01-pc-042, bare and conditioned).",
 "Neighbour rows: /non/operative-semiotics/ (the discipline whose Scope 3 is this entity's archive sense, #800), /non/operational-semiotics/, /non/semantic-economy/, /non/model-collapse/ (the archive's reading of model collapse as recursive lossy compression, #641 §V.C), /non/provenance-erasure-rate/, /non/google-ai-overviews/; and the rows of this batch composed in parallel: /non/peircean-semiosis/, /non/speech-act-theory/, /non/knowledge-graph-as-substrate/.",
 "Capture-record finding (report only; not fixed): the entry founding-document-of-compression-studies-aio-20261018 reads 'The archive has two founding documents, ratified as a dyad (#640, EA-CS-RAT-01): #29 (Johannes Sigil, 2026-03-14) and #641' and finds 'THE DYAD FOLDED. #29 and #641 composed as one; #640 ratifies two.' The ratification record #640 §1 ratifies #641 and the Journal issue (#55): 'These two documents constitute a retrocausal dyad: the Founding Document names the discipline; the Journal Issue demonstrates it.' #29 is titled a founding document of Compression Studies in its own right, and is not among the documents #640 ratifies.",
 "Capture-record finding (report only; not fixed): the entry pc01-pc-035-conditioned-quoted-google-20261227 reads '#579 is Sigil's'. The registry of deposits gives #579's creator as Johannes Sigil; its text's byline reads 'Lee Sharks (MANUS) · Rex Fraction · Johannes Sigil · Assembly Chorus', #55 lists its authors as 'Lee Sharks', and #137 cites it as (Sharks, Sigil, Fraction). The attribution the finding gives is the registry's and narrower than the deposit's byline.",
 "Capture-record finding (report only): the entry compression-bare-aio-20270101 records cites 4 and a cite_list of four chips, each 'site label only', and seven organic results; consistent with the paste. Its analysis reads the archive's relation from #800 Scope 3; consistent with the deposit.",
 "Field note (report only): Wikipedia's rendered page for 'Compression (physics)' and the raw wikitext of 'Compression', 'Semantic compression' and 'Dynamic range compression' were refused (HTTP 429) after two raw requests succeeded; Wikimedia Commons refused the image API (HTTP 429) and its file pages were unreadable by WebFetch; none was retried.",
 "The wiki layer (v0.11 draft §4.14): eleven sections (three in list form), per-sentence links to the field's sources, the reference works and the seated texts on alexanarch; no images (see objects.KO.images_note). #N deposit numbers and /non entity names are linked by the builder.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, BRIEF-NEW-ROWS-20270101-WAVE2.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, BRIEF-NEW-ROWS-20270101-WAVE1.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 and Appendices A, C and D whole; Appendix B and the references skimmed"},
 {"what": "nearest rows", "file": "rows/the-logos.json (scripts and shape; a received concept of this batch), rows/heteronymy-dodecad.json (ρ_homonym = disambiguates inside ρ = extends)", "read": "top-level keys; ontology; the-logos intake scripts whole"},
 {"what": "the page builder's wiki layer", "file": "scripts/build_non.py, ko_sentence_html, ko_figure, ko_body", "read": "whole"},
 {"dep": 800, "file": "data/texts/AXN-030E-text.md", "read": "whole"},
 {"dep": 579, "file": "data/texts/AXN-019D-text.md", "read": "whole"},
 {"dep": 641, "file": "data/texts/AXN-01F3-text.md", "read": "whole"},
 {"dep": 640, "file": "data/texts/AXN-01F1-text.md", "read": "whole"},
 {"dep": 29, "file": "data/texts/AXN-0191-text.md", "read": "abstract, definitions, the Shannon section and the candidate sentences; not whole"},
 {"dep": 45, "file": "data/texts/AXN-01CD-text.md", "read": "governing claim and §I"},
 {"what": "the other admitted deposits", "file": "#55, #50, #1127, #731, #175, #1610, #863", "read": "at their candidate sentences and paragraphs"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "every entry whose q or slug names the entity (fifteen): reading, analysis, findings, d; T's transcript and raw paste; the location-removal record"},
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
 "5.8 the card": {"rule": "the compression's lede faces on the card; in the equal case the definition composed from both ledgers", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10", "breach": row["measure"]["opening_run"]["breach"]},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "no corrective exhibit (row.negative)", "breach": False},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass on the compound forms returned {len(cD)} D sentences in {READING['counts']['D_deposits']} deposits; thirteen were admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit (reasons assigned by the reading rules recorded in the build script and listed in reading.json), without a whole-text reading of each; volume was not used as a ground of removal"},
 {"rule": "§3.4 the string pass", "breach": True, "record": "the bare word 'compression' not searched (config classes_note): a sentence using the bare word to say something of compression itself, with none of the compound forms, is not a candidate"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only; none admitted"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#29 read at its abstract, definitions, Shannon section and candidate sentences; #45 at its governing claim and §I; #55, #50, #1127, #731, #175, #1610 and #863 at their candidate sentences and paragraphs"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
 {"rule": "§4.14 images", "breach": False, "record": "no image: every Commons file page tried was unreadable (HTTP 429 at the API; url_not_found by WebFetch); left out under the brief's rule; recorded in ledgers/compression/field.json images_attempted"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: equal-terms case, ρ = extends, read from #800 Scope 3, #579 Abstract and §X, #641 Abstract, §V.C and §VIII, #29, #731 and #1127 ch. 3, with compression on the body held inside ρ_homonym = disambiguates (#641 §VIII, #640 §3); "
                              f"archive selected by D/R/O ({len(cD)} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), 13 deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at the archive's works' addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: the four chips' pages, one a video by its title, and the physics article the body names), B_R ({len(pools['B_R'])}: Wikipedia 'Data compression' by raw wikitext, three further articles refused, Wikidata's search) and B_O (7 ranked results and three strips, recorded), "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; the wiki layer: {len(SECTIONS)} sections, {n_links} links, no images; composed by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry, deposit quotes located by offset {sum(1 for c in arch if c.get('offset') is not None)}/{sum(1 for c in arch if c['dep'] != 'capture-registry')} (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§0.9's test between the cases at the margin: whether the field holds a semantic sense of compression (Wikipedia 'Semantic compression', refused HTTP 429, unread); if it does, the relation of that sense to the archive's (the same object extended, or another object of the name) is read before the row is recomposed",
                         "§3.4 reading coverage at scale: 1,696 D sentences in 311 deposits on the compound forms, the bare word not searched; whether an entity with hundreds of attestations needs a declared sampling rule for admission by reading (cf. §10.11)",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)",
                         "§4.14: images; the Commons file pages to be read by a route that reaches them, and the images placed (the physics article's 'Uniaxial compression' diagram; the data article's JPEG and PNG comparison)"]
FIELD_LEDGER["images_attempted"] = IMAGES_ATTEMPTED
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if c['dep']!='capture-registry')}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_deposit_offsets": f"{sum(1 for c in arch if c.get('offset') is not None)}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "case_loci_offsets": case_off,
       "T_claims_in_transcript": f"{len(T_CLAIMS)-len(t_fail)}/{len(T_CLAIMS)}", "B_O_snippets_in_raw_paste": f"{sum(1 for b in B_O if b.get('snippet'))}",
       "raw_paste_sha_matches_registry_note": reg_sha_ok,
       "fails": fails, "t_fail": t_fail, "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing,
       "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "reversibility": revers_ok, "prose_flags": prose_flags,
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "measure": row["measure"]["v0.10"], "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(pools["B_O"])},
       "wiki_layer": {"sections": len(SECTIONS), "list_sections": sum(1 for x in SECTIONS if x[2] == "list"), "links": n_links, "images": 0}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
