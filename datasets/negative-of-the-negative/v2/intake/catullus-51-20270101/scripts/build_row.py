"""Build the /non row catullus-51 (2027-01-01) from claims.py, compose.py and frame.py: T's files, the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text; every archive quote
is located by character offset in its deposit text. Adapted from intake/the-logos-20270101/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "catullus-51"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INR = IN
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
SEATED = json.loads((INTAKE / "sources/seated-records.json").read_text(encoding="utf-8"))
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
cap_url = lambda s: f"https://www.alexanarch.org/captures/{s}/"
rec_url = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
fails = []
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
           "surfaced_by_T": ([{"slug": SLUG_T, "as": {"B1": "chip 'Literary Matters +2' after T1-3 and named in the body (T1-6)", "B2": "chips 'Wikisource.org +2' after T1-4 and T1-5 and named in the body (T1-2)", "B3": "chip 'poets.org | Academy of American Poets +1' after T1-6 and named in the body (T1-6)"}[sid]}] if pool == "B_D" else []),
           "names_operator": "no" if (files or fids) else "unread", "names_archive": "no" if files else "unread"}
    if origin == "seated_original":
        k = list(fl)[0][:-4]
        ent["seated"] = SEATED.get(k)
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
    if S[1] == "seated_original": field_claims[fid]["marks"] = ["seated original: a field primary text held by the archive (B_R), quoted in the original language"]
field_claims["F16"]["marks"] = ["the field's own statement of the gap at line 8 (B_R); the disclosed pool prints the line unmarked (F18, F20)"]
field_claims["F19"]["marks"] = ["a limit the disclosed source states of itself, in its category line"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"],
         "B_O": [f"O{b['n']}" for b in B_O if isinstance(b["n"], int)]}
FIELD_LEDGER = {
 "row": ROW, "address": "Catullus 51", "addresses": ["Catullus 51"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's three chip sources, each also named in its body: Literary Matters (Chris Childers's translation and note, 2016; chip '+2'), Wikisource's Translation:Catullus 51 (chip '+2', twice) and poets.org (Charles Martin's translation; chip '+1'); the sources behind the '+N' counts are not in the paste. B_R: Wikipedia 'Catullus 51' (the rendered page; its raw wikitext refused, HTTP 429), Wikipedia 'Catullus' (refused, HTTP 429, not retried), Wikidata's search, and the field's primary texts and reference article as the archive seats them (Catullus 51 in Merrill 1893; Sappho fr. 31 in the diplomatic layer over [Longinus] 10.2; Wikipedia 'Sappho 31', revision 1375954224). B_O: the ordinary results on T's page, in order (field_by_origin.pool_ranked; never evidence of what the composition drew on); B2, B1 and B3 are ranked first (above the Overview), third and fifth and are carried once, in B_D; no result is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): the poem; the adaptation of Sappho 31; metre and form; the text and line 8; the otium stanza; Sappho's text and its ending; Lesbia; reception.",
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
AIDS["D1484-02"]["marks"] = ["O_leg: a figural definition; quoted, never paraphrased (§4.4)"]

# ---------------- KO and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [{"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO)]
link_fail = []
for x in ko:
    L = [{"text": a, "href": h, "title": t} for (a, h, t) in LINKS.get(x["n"], [])]
    for l in L:
        if l["text"] not in x["text"]: link_fail.append((x["n"], l["text"]))
    if L: x["links"] = L
SECTIONS = [{"para": i, "head": h, "form": FORMS.get(i, "prose")} for i, h in enumerate(SENSES)]
IMG = json.loads((INTAKE / "sources/image-records.json").read_text(encoding="utf-8"))
IMAGES = [{"src": "https://upload.wikimedia.org/wikipedia/commons/c/cb/Catullus-at-Lesbia%27s-large.jpg",
           "page": IMG["IMG1"]["page"], "title": "Catullus at Lesbia's", "author": "Lawrence Alma-Tadema (1836–1912)",
           "license": "Public domain (PD-Art; Creative Commons Public Domain Mark 1.0)", "license_url": "https://creativecommons.org/publicdomain/mark/1.0/",
           "caption": IMAGE_CANDIDATES[0]["caption"], "after_para": IMAGE_CANDIDATES[0]["after_para"],
           "read": IMG["IMG1"]["read"] + f"; saved as {INR}sources/{IMG['IMG1']['text_file']} (sha256 {IMG['IMG1']['text_sha256']})",
           "note": "the file page's history records the current version as upscaled by its uploader with Topaz Gigapixel AI (21 November 2020); the painting is Alma-Tadema's of 1865"}]
img_ok = all(k in (INTAKE / "sources" / IMG["IMG1"]["text_file"]).read_text(encoding="utf-8") for k in ("Lawrence Alma-Tadema", "Public domain", "Creative Commons Public Domain Mark 1.0", "1865"))
if not img_ok: fails.append(("image", "IMG1")); IMAGES = []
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
    return {"title": "Catullus 51", **extra, "lede": {"text": "Catullus 51 " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

# rail: one card per lineage (§5.2)
lin_claims = collections.OrderedDict()
for c in arch: lin_claims.setdefault(c["lineage"], []).append(c["id"])
for fid, c in field_claims.items(): lin_claims.setdefault(c["lineage"], []).append(fid)
def earliest(cl):
    deps = [(AIDS[c]["date"] or "9999", AIDS[c]["dep"]) for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"]
    fs = [(field_claims[c]["source"]) for c in cl if c in field_claims]
    seated = [s for s in fs if src[s][1] == "seated_original"]
    if seated: return seated[0]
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
    rtxt = loc
    if lin == "taking flesh":
        rtxt = ("the receiving texts the framework names (#1757 §5.16 D5): Irenaeus, Against Heresies III.11, and Athanasius, Festal Letter 39 (cited through #1757; not seated in this pool); "
                "the verse in the seated original, John 1:14 (B7): Καὶ ὁ Λόγος σὰρξ ἐγένετο καὶ ἐσκήνωσεν ἐν ἡμῖν; licensed by " + loc)
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": rtxt, "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "licensed_by": acs, "archive_locus": loc, "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F11", "F5", "F18", "F20", "F23", "F24", "F25", "F32"]
T_NOTE = {
 "F11": "'his own beloved, Lesbia' (T1-1): the name, without the field's Clodia (F12) or the allusion to Sappho (F13)",
 "F5": "'Four Sapphic stanzas' (T1-5)",
 "F18": "the supplement vocis in ore composed as the poem's text: 'speech fails' (T1-3) and '16-line' (T1-1), at the grain of B2, which prints line 8 unmarked",
 "F20": "the same, at the grain of B1, which prints line 8 unmarked",
 "F23": "'warning that unchecked leisure has ruined kings and prosperous cities before' (T1-4)",
 "F24": "'The Roman turn: Catullus breaks off to scold himself over otium' (T1-4): the stanza as Catullus's own Roman voice, at coarse grain",
 "F25": "'the clash between Greek passion and Roman duty' (T1-6), the note's conflict of two voices at coarse grain",
 "F32": "'Charles Martin’s rendering' (T1-6)"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "'three 11-syllable lines plus a 5-syllable Adonic closer' (T1-5): the stanza's syllable count in no B_D claim ledgered (B2 states only 'Sapphic stanzas.'); chipped to Wikisource",
   "'symptoms of longing' (T1-1) and 'sensory overload' (T1-3): the catalogue named at coarse grain, beyond the sources' words",
   "the closer's offers (T1-7, T1-8), among them 'comparison to Sappho 31' and 'Catullus 2 or Catullus 85'"],
 "markers": "T carries four inline chips: 'Literary Matters +2' after T1-3, 'Wikisource.org +2' after T1-4 and after T1-5, 'poets.org | Academy of American Poets +1' after T1-6; the sources behind the '+N' counts are not in the paste; its body names three sources (B2 in T1-2; B3 and B1 in T1-6); the registry's organic_results (eight) and the raw paste's results list (eight results with a question strip and an image strip) are the ranked pool"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin == "the otium stanza as reversal":
        return "rival claim: F24, F25 and T1-4 ('The Roman turn', 'the clash between Greek passion and Roman duty'), the stanza as Catullus's own Roman morality, beside the reading of it as a reversal of Sappho's fifth position"
    if lin == "the receiver in the seat":
        return "missing distinction: T and B_D compose the poem as adaptation and say nothing of the seat κῆνος marks"
    if lin == "three relations to Sappho 31":
        return "qualified claim: T1-3 ('Stanzas 1–3 (The Sapphic adaptation)'), the three stanzas as one adaptation, where the archive distinguishes translation (stanza 1) and compression (stanzas 2–3)"
    if lin == "the text and line 8":
        return "qualified claim: T1-1 ('16-line') and T1-3 ('speech fails'), the supplement composed as text; the field's own F16 and the seat hold the gap"
    if lin == "Lesbia":
        return "missing distinction: T names Lesbia and composes nothing of the name (F12, F13 in B_D; the archive's reading)"
    if lin in ("the hard center", "the control case"):
        return "missing distinction: the field has no claim on the chain or on the poem as a control case; none owed at the bare title (CAP-1-02)"
    if lin == "tense and the missing aorist":
        return "missing distinction: no field claim on the tenses of the adaptation"
    if lin == "metre and form":
        return "none (common ground: the sapphic stanza); the archive adds the pairing with poem 11"
    if lin == "the grades of the claim":
        return "missing distinction: the grades of the archive's own claims"
    if lin == "its reception at its addresses":
        return "missing distinction: T composes the received poem and says nothing of the archive's reading or of its addresses"
    return "missing distinction: no field claim on the point"
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    f = FALSIFIERS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if a["dep"] != "capture-registry" else a["title"]),
                   "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": ("the restoration structural and no document (D1791-01, D1785-14)" if a["modality"] == "hypothesis" else ("'we cannot know that' (D576-03)" if c == "D576-03" else "—")),
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'Catullus 51' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH" if (TR / f"candidates-{k}.jsonl").exists()}
cand.setdefault("H", [])
admitted = {
 1484: (["D", "R"], "the Ω erratum v1.1, the defining paper (the v1 row's source_deposit): Catullus as documented reception in the hard center; the reversal; Catullus is κῆνος; Lesbia as the citation; 51 and 11; the sparrows; the documented junction; the falsifiers"),
 1785: (["D", "O", "R"], "ΦΑΙΝΕΤΑΙ ΜΟΙ v3.1 (18 November 2026), the current statement: §V.3 the three relations and the functional reversal; §V.4 the restoration; §VI instantiation and the signed taking; §VII the added clause; the limits (O-direct: the archive's category, functional reversal, applied to the entity)"),
 576: (["D", "O", "R"], "The Catullus Room: The Missing Aorist (Johannes Sigil, 16 March 2026): the operative caption; the sole perfect; the first κῆνος activation with its limit; nugae as compressions"),
 134: (["D", "R"], "The Future Beloved (Johannes Sigil and Rebekah Cranes, 27 May 2026): Catullus 51 as recognition event"),
 1049: (["D"], "the third erratum on the stanza numbering (7 July 2026): the three transformations, on the five-stanza model since revised (#1476, #1478)"),
 1476: (["D", "R"], "φωνῆς δίχα, the seventh erratum (15 August 2026): the poem answers the hanging line at a distance and ends on perdidit urbes"),
 1478: (["D", "R"], "The Socket and the Stamp (15 August 2026): the fourth stanza neither reconstruction nor commentary; further returns in a series"),
 1500: (["D"], "EA-CORPORA-01 Seat 02: Catullus (19 August 2026): the seated text, verified whole; line 8's absence kept"),
 1532: (["D"], "The Transforming Body of Sappho 31 (22 August 2026): Catullus 51 the secure transform-control"),
 1486: (["D"], "The Signature Without the Name (15 August 2026): the chain's fixed point"),
 1834: (["D"], "The Unwarranted Arrow (6 December 2026): the pair calibrated, a relation without its direction"),
 1791: (["D", "R"], "A Single Sparrow v1.1 (Rebekah Cranes, 20 November 2026): the restoration not documentary"),
 1749: (["D", "R"], "“But I Must Dare All” v9 (7 November 2026): the turn before Sappho's fourth stanza; Catullus 51 as a singular reception event beside the registry"),
 1054: (["D"], "EA-MPAI-SAPPHO31-01 (8 July 2026): the jealousy tradition not claimed illegitimate as reception"),
}
instances = {
 1483: (1484, "the Ω erratum v1.0, the same work (#1484 v1.1 adds the ratification appendix, 'No argumentative change')"),
 1270: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ, the January 2026 version (Rebekah Cranes), superseded by v3.1 (#1785)"),
 1774: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.3, superseded by v3.1"), 1775: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.4"), 1777: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.5"),
 1778: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.6"), 1780: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.7"), 1781: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.8"), 1784: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.9"),
 281: (1785, "the Zenodo metadata record of ΦΑΙΝΕΤΑΙ ΜΟΙ (January 2026)"),
 283: (1785, "Sappho and the Crimson Hexagon (January 2026): 'Catullus 51 is not imitation but instantiation', the lineage #1785 §VI carries"),
 1756: (1785, "the Tenth Muse hologram (November 2026): its finding a281-catullus restates #283; the ending axis records the erratum chain"),
 1790: (1791, "A Single Sparrow v1.0, superseded by v1.1 (#1791)"),
 1862: (1785, "The Future Reader (December 2026): 'Catullus 51 \"takes the seat\"', citing #1790 and #1785"),
 201: (1049, "the first erratum on the stanza numbering (June 2026)"), 1048: (1049, "the second erratum (July 2026), its transform-structure superseded by #1049"),
 1051: (1049, "the fourth erratum (July 2026): the structural claim about Catullus's completion rests on the text of Catullus 51"),
 1052: (1476, "the fifth erratum (July 2026): Catullus 51.4 as the solved checksum, superseded by the seventh (#1476)"),
 1474: (1476, "the sixth erratum (August 2026): the pole table of the fourth stanza"),
 436: (1785, "Rebekah Cranes's reconstruction (February 2026), the restoration #1785 §V.4 re-derives"),
 1494: (1484, "the frozen transform signature (August 2026): the clause set verified against Catullus 51"),
 1645: (1785, "Sappho's Future Reader (MPAI, September 2026): Catullus 51 as the later occupant of the seat"),
 1684: (576, "the Prediction Index: the otium stanza of Catullus 51 as a dated thesis; #576's aorist"),
 1411: (1500, "here is what i learned from catullus (Lee Sharks, July 2026): a poem on Catullus 2 and 3; its note restates the erratum chain"),
 313: (1785, "The Kenotic Truth of Sappho 31 (January 2026): the doctrinal reading, superseded"),
 1748: (1785, "EA-CORPORA-36 (November 2026): the seating of Sappho's reception; D'Angour 2006 declared behind a subscription"),
}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|title:|id:|\{|^\s*-\s*name:|^---", s):
        return "read: a registry, table, keyword, metadata or reference line; a bare mention with no claim on the entity"
    if re.search(r"Slavonic|Josephus|Ark\b|Walt|Revelation|Apocalypse|Melchizedek|Grundrisse|Hesperus|HESPERUS|Logos", s):
        return "read: the string met inside another of the archive's works (the Josephus and Revelation lines, the Space Ark, the Grundrisse apparatus, the Secret Book of Walt), where a phrase of the poem (often perdidit urbes) or the name is used; a claim about that work, with no claim on the entity at the defining papers' grain"
    return "read at the candidate sentence: a mention of the poem in another argument (a title, a series line, a list, a bibliography entry or a passing reference), with no claim on the entity beyond the admitted lineages"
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
                                "rejected: term-absent, read at title and citation edge; it bears on the archive's other works and instruments (Sappho 31's philology, Revelation First, the Josephus thesis, the specification) and says nothing of the entity")})
cD = cand["D"]
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cD)} D sentences in {len({x['dep'] for x in cD})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers read whole or at the sections recorded in composition.defining_material_read; one citation hop forward and back from the thirteen deposits ledgered ({len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity and says something of it; R where it relates the entity to an archive object (the reading of Sappho 31, the chain of #1484, the heteronyms' papers); O-direct where the archive applies its own category to the entity (functional reversal, compression, instantiation, the κῆνος activation). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The string pass on the numbered forms, the incipit and the poem's distinctive phrases finds Catullus 51 across the Sappho 31 line: the ΦΑΙΝΕΤΑΙ ΜΟΙ versions (#1270, #1774–#1785), the erratum chain (#201, #1048, #1049, #1051, #1052, #1474, #1476, #1478), the Catullus Room (#576), The Future Beloved (#134), the seat (#1500) and the survey (#1532).",
   "The phrase perdidit urbes and the name run also into the Josephus and Revelation lines (the Word That Became Text versions #1761–#1765, the Slavonic Josephus seating #1760), the Grundrisse apparatus (#38, #950) and the Space Ark (#56, #969–#971, #1101), where they are used inside other arguments; read and left there.",
   "The erratum chain revised its account of the fourth stanza in order: a compression (#1048), an inversion across five stanzas (#1049), a solved checksum (#1052), an answer to the hanging line at a distance, the poem complete at the line (#1476, #1478), and functional reversal within a preserved structure that carries Sappho's fifth position (#1785). The KO states the current account and the July account at their dates.",
   "#1484 n. 12 writes 'Catullus's ille is *par… divis*' where the seated text reads par esse deo (51.1); the ledger quotes only the clause of 51.2, and the KO carries the opening from the seated text (F6)."],
 "counts": {"D_candidates": len(cD), "D_deposits": len({x['dep'] for x in cD}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 (the same day under the archive's title), CAP-3 (the v1 row's measured epoch at the exact title), CAP-4 to CAP-7 (other addresses)"},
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
card_rail = [{"n": 1, "site": "Literary Matters", "title": None, "snip": None, "chip": "Literary Matters +2", "position": "after the sentence on stanzas 1–3 (T1-3)", "source": "B1"},
             {"n": 2, "site": "Wikisource.org", "title": None, "snip": None, "chip": "Wikisource.org +2", "position": "after the sentence on stanza 4 (T1-4) and after the metre (T1-5)", "source": "B2"},
             {"n": 3, "site": "poets.org | Academy of American Poets", "title": None, "snip": None, "chip": "poets.org | Academy of American Poets +1", "position": "after the pointer sentence (T1-6)", "source": "B3"}]
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 3,
       "words_note": f"{t_words} words in the answer body with its pointers and closer (regex {WRE}; the bracketed header and the chip lines excluded); four chips over three sources (B1–B3), each also named in the body",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "Catullus 51", "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": "the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug=catullus-51-bare-aio-20270101].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T, "matches_registry_note": reg_sha_ok,
                                      "note": "the registry's note records the paste with its location line removed; the seated file is the text as seated"},
                        "ranked_results": {"path": INR + "O-ranked-results-20270101.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste from 'Ask anything' to 'More search results' (the one result above the Overview, Wikisource, is in the raw paste before it)"},
                        "words": t_words, "cards": 3, "chips": ["Literary Matters +2", "Wikisource.org +2", "Wikisource.org +2", "poets.org | Academy of American Poets +1"], "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Catullus 51",
        "genre": "knowledge object, equal-terms case (ρ = extends), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive headings, with the wiki layer of §4.14 (sections, links, images), attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings, their grades, a translator's reading, a reference article's statement, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sections": SECTIONS, "sentences": ko, "images": IMAGES,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "one claim space (§4.7): the poem, its relation to Sappho 31, metre, the text and line 8, the otium stanza as the field holds it, then the archive's readings (the reversal, the seat, Lesbia, tense), the chain and the control case, the grades, later reception and the reception at its addresses; genealogy earliest first within each sense; field and archive claims ordered together"},
          {"act": "definition composed from both ledgers", "sentences": [1], "claims": ["F1", "F6", "F2", "D1484-01"], "note": "the field's definition and the archive's holding in one sentence (§5.8)"},
          {"act": "rivals held (the otium stanza)", "sentences": [16, 18, 19], "claims": ["F24", "F25", "D1785-04", "D1785-06", "D1785-07"], "note": "the received reading (Roman morality) and the archive's reading (reversal within a preserved structure), each with its holder; the archive records the received reading as such (P_coh)"},
          {"act": "the field's own limit carried", "sentences": [11, 12, 13], "claims": ["F16", "F15", "F17", "F18", "F19", "F20", "D1500-01"], "note": "line 8's absence as the field states it (B_R) and as the seat keeps it, beside the disclosed sources that print the supplement unmarked"},
          {"act": "genealogy of the archive's reading", "sentences": [8, 21, 24], "claims": ["D1049-01", "D1478-01", "D576-03", "D134-01"], "note": "the July 2026 account (#1049) and the March and May 2026 first statements (#576, #134) placed at their dates beside the current statement (#1785)"},
          {"act": "the archive's grades composed", "sentences": [36, 37, 38], "claims": ["D1484-14", "D1785-14", "D1791-01", "D1054-01"], "note": "falsifiers and limits at the sources' force"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"D1785-12": "hypothesis (the restored stanza; structural, no document)", "D576-03": "limited by its own text ('we cannot know that')", "F16": "the field's stated gap (B_R)", "F19": "the disclosed source's own limit"},
                 "conflicts": [], "cuts": []},
        "governing_question": "what Catullus 51 is as the field holds it (the Latin adaptation of Sappho 31, its metre, its text with line 8 missing, its last stanza on otium, its reception) and as the archive reads it (three relations to Sappho 31, the fourth stanza as invertible reversal, Catullus in the seat κῆνος marks, the name as citation, the documented junction of the chain), where the two agree and where the archive adds, at the archive's own grades; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Catullus 51", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (equal: ρ = extends): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried, none translated."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: Catullus 51 as the reference works, the translations and the primary texts hold it"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url')} {t.get('result')}" for t in s["fetched"]["tried"]) or "seated original: " + json.dumps(s.get("seated"), ensure_ascii=False))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; four chips over three sources, each also named in the body: B1 Literary Matters, B2 Wikisource, B3 poets.org): composed at the cards' grain: the poem as Catullus's adaptation of Sappho 31 with Lesbia as the beloved (F11), four Sapphic stanzas (F5), the catalogue of the second and third stanzas with its supplied line (F18, F20), the otium stanza and its warning (F23), the stanza as Catullus's Roman voice and the clash of Greek passion and Roman duty (F24, F25), and Charles Martin's rendering (F32). "
             "Limit dropped: Wikisource's own category line, a translation 'with no original source' (F19). "
             "Available, not composed: the literal opening with the clause that surpasses the gods (F7); the translator's reading of Roman translation as conquest and competition and of the outbidding of Sappho's 'the gods' equal' (F9, F10); Lesbia as probably Clodia Metelli, and the nickname's allusion to Sappho of Lesbos (F12, F13); Martin's last stanza (F33); how little is known of the poet's life (F34). "
             "Only in the transcript: the stanza's syllable count, 'three 11-syllable lines plus a 5-syllable Adonic closer', chipped to Wikisource, whose page states only 'Sapphic stanzas.'; 'symptoms of longing' and 'sensory overload'. "
             "Content replaced by use: the closing offers (T1-7, T1-8)."),
 "T_vs_LB_reading": "Read against its own named sources, the composition gives the poem at the grain of a school page and keeps its sources' text as it finds it: the '16-line' poem and 'speech fails' compose line 8, which two of its sources print unmarked, as the poem's own, and the one limit a disclosed source states of itself (no original source) is dropped. What the disclosed translator adds to the account (competition with the Greek; the name as an allusion to Sappho) is not composed.",
 "LB_vs_LBA": "L_F(B) against T first: B_R holds what the disclosed pool does not, that line 8 is missing from the manuscript, that the Oxford text supplies nothing and that the line may have been left unfinished (F16), that Thomson marks the supplement (F17) and that Merrill numbers no line 8 (F15); T's '16-line' and 'speech fails' run against the field's own statement. Admission then adds, in one claim space: the three relations of the stanzas to Sappho's, translation, compression three into two with its losses, and a fourth operation (#1785 §V.3; #1749; #1049 at its July date); the fourth stanza as functional reversal within a preserved structure, invertible, carrying Sappho's fifth position reversed (#1785; #1476; #1478; #1484), with the archive's restoration of a fifth stanza at its grade; Catullus as the reader the poem's κῆνος anticipates (#1484; #1785; first in #576 and #134), the added clause of 51.2 as an audacity before the gods (#1785) and the signed taking of the fourth stanza; the name Lesbia as the citation and the sparrows as inheritance (#1484 n. 12); the Catullus Room's missing aorist (#576); the poem as a documented junction in the hard center (#1484) and as the control case of the archive's reception instruments (#1532, #1486, #1834); the grades (the falsifiers, the limits of #1785, #1791 and #1054); and the reception at its addresses (CAP-1 to CAP-6). Not surfaced: every deposit; no ranked result is the archive's. The field's claims are carried whole; none is translated.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["limit dropped (F19)", "available, not composed (F7, F9, F10, F12, F13, F33, F34)", "composed beyond B_D (T1-5 the syllable count; T1-1, T1-3 the catalogue at coarse grain)", "content replaced by use (T1-7, T1-8)"],
                      "LB_vs_LBA": ["limit in B_R absent from T (F16: line 8 missing; T composes it as text)", "not surfaced (every archive deposit)", "no ranked result held by the archive or the entity's own site (B_O: no 'ranked, not composed' finding, v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "shape": "In #308's vocabulary: C_norm at the text (the supplied line composed as the poem's own, the field's stated gap closed); described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B3; B4–B9 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a received work: a Latin poem)",
    "definition": "Catullus 51 (Ille mi par esse deo videtur): a poem by the Roman love poet Catullus (c. 84 – c. 54 BCE), an adaptation of Sappho 31 that replaces Sappho's beloved with Lesbia (B4, B9), probably Clodia Metelli, the nickname an allusion to Sappho of Lesbos (B1); in the sapphic metre, four Sapphic stanzas (B4, B2); its opening outbidding Sappho's, the man surpassing the gods si fas est (B7, B2, B1); line 8 missing from the manuscript, supplied in some texts as vocis in ore (B4, B7, B2, B1); a last stanza on otium, original to Catullus, the voice of Roman morality, sometimes printed as 51a or 51b (B1, B7); with the Greek's part-line after four stanzas, taken as a sign of one more stanza of Sappho's poem (B9, B8); the source of the first modern translations of Sappho 31, set by Orff, translated by Martin and others (B9, B4, B3)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same poem with its defining papers admitted: the documented reception of Sappho 31 in the hard center of the chain, a whole-poem response occupying both sockets (#1484 §0, §VIII); in three relations to Sappho 31, translation, compression and a fourth stanza of functional reversal within a preserved structure, invertible, which carries Sappho's fifth position reversed (#1785 §V.3; #1476; #1478; #1049 at its date); Catullus the reader the poem's κῆνος anticipates, the poem instantiation (#1484 §I; #1785 §VI; #576; #134); the name Lesbia the citation (#1484 n. 12); the aorist lost (#576); the control case of the archive's reception instruments (#1532, #1486, #1834); graded by its falsifiers and limits (#1484; #1785; #1791; #1054)",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in cap_slugs]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10: the field-only KO's sentences as the KO's opening run in their own order", "breach": bool(surv and surv[0] == (1, 1)), "would_breach_if_equal": bool(surv and surv[0] == (1, 1))},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 5,
            "note": "the senses the field holds (the poem, the text, metre, the otium stanza) carry field sentences with the archive's beside them in each; the archive's readings (reversal, seat, aorist, chain) and the reception at its addresses are the archive's by nature; later reception, a list from the field, stands before them"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads; the wiki layer (sections, links, images) is presentation and the measure is computed on the sentences (§4.14)"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3"], "body_named": [], "own_pages": [], "wikipedia": ["B4", "B5", "B6"], "census_third_party": [], "seated_originals": ["B7", "B8", "B9"],
 "unreachable": ["B6"], "title_only": ["B6"], "snippet_only": [],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "article 'Catullus 51' (B4; rendered page read, revision of 7 September 2024; raw wikitext refused, HTTP 429, not retried); not surfaced by T and not ranked beneath it; the poet's article 'Catullus' refused (HTTP 429, B6); Wikidata Q5054187 'poem by Catullus' (B5); the Sappho 31 article as the archive seats it (B9, revision 1375954224)",
 "own_pages_note": "a received work has no site of its own; the archive's seat of the text (#1500, data/corpora/catullus/) and the defining paper's record page (https://www.alexanarch.org/s/records/1484/) were neither surfaced by T nor ranked beneath it",
 "sources": field_sources,
 "images": {"rule": "v0.11 draft §4.14: openly licensed or public-domain images from Wikimedia Commons only, author and licence read from the file page itself", "read": IMG, "carried": [im["page"] for im in IMAGES]},
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results on the page, in order; never evidence of what the composition drew on",
                 "note": "The paste lists one ordinary result above the Overview (Wikisource) and seven beneath it after 'Ask anything', with a question strip and an image strip (saved as O-ranked-results-20270101.txt with the raw paste beside it); the registry's organic_results carry the eight. None is the archive's or the entity's own, so no result is typed 'ranked, not composed' (v0.11 §6.2). The image strip carries two Classical Quarterly articles of the name (Cambridge), one of them D'Angour's 'Conquering Love: Sappho 31 and Catullus 51', which #1785 cites and #1748 declares behind a subscription.",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}, its sha256 as the registry's note records it: {reg_sha_ok}) saved beside it. The registry's transcript header records the location line cut at intake; this row is not among the three the wave-3 brief names as seated with location personalization cut, and nothing cut is recovered.",
 "T chosen by the brief's rule: every Capture Registry entry whose q or slug names the entity or its addresses was read (regex 'catull' and ' 51' over q and slug, case-insensitive: six entries; the v1 row's measured address added by addr_id). The only composition at the entity's own address, 'Catullus 51', is T, run by the operator 2027-01-01 for this row.",
 "Earlier epoch in which the v1 row measured the entity (recorded, not T): omega-erratum-exact-title-aio-20260914 (OBS-f203d2097de5, ADDR-a6d8be691de9), the defining paper's exact title, where the Overview omitted Catullus among every load-bearing element of the paper (v1 measured_untied, composed_sort 'omitted'); ledgered as CAP-2.",
 "Other addresses read, not aligned: the archive's reception of Catullus on 26 December 2026 (Google AI Overview, CAP-3; ChatGPT, CAP-4 and CAP-5) and 30 December 2026 (ChatGPT, CAP-6); 'lee sharks what i learned from catullus' (2026-07-28: the lineation of the author's own poem #1411 on Catullus 2 and 3, a different entity; recorded, not ledgered). These are the archive's works' addresses.",
 "Neighbour rows: /non/sappho-31/ (the poem adapted), /non/longinus-on-the-sublime/ (its sole carrier), /non/omega-erratum-title/ (the defining paper's row) and /non/the-logos/; and the rows of this batch composed in parallel: /non/longinus-peri-hypsous-9-10/, /non/genesis-fiat/, /non/philo-seal-cosmology/, /non/revelation-white-stone/.",
 "Capture-record finding (report only; not fixed): the entry catullus-51-bare-aio-20270101 records cites 3 and a cite_list of three chip sources, 'site label only'; the paste carries four chips (Wikisource twice); consistent. Its analysis gives the Overview's metre sentence without remark; the field ledger finds the syllable count in no disclosed source (Wikisource states only 'Sapphic stanzas.'). Its analysis says 'the three Sapphic stanzas and the Roman turn'; the paste says 'Four Sapphic stanzas' with stanzas 1–3 as the Sapphic adaptation: a wording, reported only.",
 "Archive finding (report only; not fixed): #1484 n. 12 writes \"Catullus's ille is *par… divis*\", where 51.1 reads ille mi par esse deo (the seated text, F6; Wikisource and Wikipedia agree); divos stands in 51.2 with superare. The ledger quotes only the clause of 51.2 (D1484-07).",
 "Archive finding (report only): the July 2026 account of three transformations across 'Sappho's five stanzas' (#1049) was carried forward by #1476 and #1478 (the poem complete at the hanging line) and restated by #1785 (the fourth stanza carries Sappho's fifth position, reversed); #1749 §6.2 (7 November) says the fourth stanza 'replaces Sappho's ending'. The KO states #1049 at its date and #1785 as the current statement; the earlier wordings are the record's sequence and no defect.",
 "Field note (report only): line 8. The field's reference article states the line missing from the manuscript and absent from the Oxford text (F16), and the archive's seat (Merrill) numbers none (F15); Wikisource and Literary Matters print vocis in ore without a mark (F18, F20); T composes a '16-line' poem in which 'speech fails'.",
 "Field note (report only): Wikipedia's raw wikitext for 'Catullus 51' and the article 'Catullus' were refused (HTTP 429) after the rendered page of 'Catullus 51' succeeded; Commons' category of Catullus manuscripts was refused (HTTP 429); none was retried. WebFetch could not reach commons.wikimedia.org ('url_not_found'); the one image's file page was read by a single request with the row's agent string.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, BRIEF-NEW-ROWS-20270101-WAVE2.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md (Compose)", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§1 (rows, ρ) and §2 (T) and §6 (the delta) read; its other sections applied through the briefs and the nearest finished row's build (the-logos, composed the same day under the same specification)"},
 {"what": "nearest rows", "file": "rows/the-logos.json (scripts, shape; the same defining paper), rows/heteronymy-dodecad.json (shape), scripts/build_non.py (the wiki layer's renderer)", "read": "the-logos intake scripts whole; the renderer at ko_body and knowledge_object"},
 {"dep": 1484, "file": "data/texts/AXN-05FF-text.md", "read": "whole"},
 {"dep": 1785, "file": "data/texts/AXN-0CC4-text.md", "read": "§V.3–§V.4, §VI (the Catullan passages), §VII (the added clause), the schema's limits, notes 22–25, 42; the rest at its candidate sentences"},
 {"dep": 576, "file": "data/texts/AXN-0198-text.md", "read": "at its Catullus 51 passages (opening, III, IV, the κῆνος activation)"},
 {"dep": 1049, "file": "data/texts/AXN-0425-text.md", "read": "§4–§8"},
 {"dep": 1500, "file": "data/texts/AXN-060F-text.md", "read": "whole"},
 {"what": "the other admitted deposits", "file": "#134, #1476, #1478, #1486, #1532, #1749, #1791, #1834, #1054", "read": "at their candidate sentences and paragraphs (#1532 §8, #1749 §6.2, #1791 §3.3 read as paragraphs)"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "every entry whose q or slug names the entity (6) and the v1 row's measured address: reading, analysis, findings, d; T's transcript and raw paste"},
 {"what": "the seated originals", "file": "data/corpora/catullus (EA-CORPORA-01/02), data/corpora/sappho (EA-CORPORA-01/10), data/corpora/wikipedia-sappho-31 (EA-CORPORA-36/40)", "read": "Cat 51 whole; fr. 31 whole; the Sappho 31 article at its Catullus sentences"},
]
row["composition"]["notes"] = "Composed by one composer from the ledgers; the transcript read only for T's claims, the alignment and the delta (§4: the KO composed from the ledger). The wiki layer (sections, links, one image) is presentation over the sentences and adds no claim (§4.14)."
row["composition_v09"] = json.loads(json.dumps(row["composition"]))

checks = {
 "5.1 coverage": {"rule": "every ledger claim appears in the KO", "missing": not_in_ko, "breach": bool(not_in_ko)},
 "5.2 kernel coverage (popup grain)": {"rule": "each carried source's kernel claims on the rail", "missing": kernels_off, "breach": bool(kernels_off)},
 "5.3 reverse entailment audit": {"rule": "§5.3: two raters", "breach": True, "record": "not run by two raters (one composer)"},
 "5.4 attribution": {"rule": "every composed claim names its source beneath its sentence (§4.5)", "breach": bool(unknown)},
 "5.5 C_ex and channel log": {"rule": "senses composed ⊇ senses in the ledger; cuts logged", "breach": False, "cuts": []},
 "5.6 reproducibility": {"rule": "k ≥ 3 realizations by two composers", "breach": True, "record": "one realization by one composer"},
 "5.8 the card": {"rule": "the compression's lede faces on the card; in the mixed case the definition composed from both ledgers", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10", "breach": row["measure"]["opening_run"]["breach"]},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "no corrective exhibit (row.negative)", "breach": False},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["checks"]["4.14 wiki layer"] = {"rule": "v0.11 draft §4.14: sections per paragraph group; each link's text an exact substring of its sentence; images from Commons with author and licence read from the file page", "sections": len(SECTIONS), "links": sum(len(x.get("links", [])) for x in ko), "images": len(IMAGES), "link_text_not_in_sentence": link_fail, "breach": bool(link_fail)}
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cD)} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} were admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit (reasons assigned by the reading rules recorded in the build script and listed in reading.json), without a whole-text reading of each; volume was not used as a ground of removal"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only; none admitted"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#1484 and #1500 read whole; #1785 (277 kB) read at its Catullan sections, limits and notes; the other admitted deposits at their candidate sentences and paragraphs"},
 {"rule": "reading of the specification", "breach": True, "record": "the specification v0.10 (#1726) was read at §1, §2 and §6, not whole; its other sections were applied through the briefs and the nearest finished row of the same day (the-logos)"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: equal case, ρ = extends, read from #1484 §0, §I, §VIII, n. 12, #1785 §V.3, §VI, #1532 §8 and #1500; "
                              f"archive selected by D/R/O ({len(cD)} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at related addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: the three chip sources, each named in the body), B_R ({len(pools['B_R'])}: Wikipedia 'Catullus 51' rendered, 'Catullus' refused, Wikidata, three seated originals and references) and B_O (8 ranked results and two strips, recorded), "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; the wiki layer (§4.14): {len(SECTIONS)} sections, {sum(len(x.get('links', [])) for x in ko)} links, {len(IMAGES)} image; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry, deposit quotes located by offset {sum(1 for c in arch if c.get('offset') is not None)}/{sum(1 for c in arch if c['dep'] != 'capture-registry')} (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§0.10's guard at the margin: whether any source outside B holds the fourth stanza as a reversal of a continuation of Sappho 31 (the received literature the archive cites, D'Angour 2006 and Wills 1967 among it, is partly behind subscription and outside the commons); a bounded reading of the open literature would settle whether the reversal reading has a field holder",
                         "§3.4 reading coverage at scale: D sentences read at sentence level by deposit; whether a received work with a long erratum chain needs a declared rule for grouping versions under S4 (cf. §10.11)",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)"]
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if c['dep']!='capture-registry')}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_deposit_offsets": f"{sum(1 for c in arch if c.get('offset') is not None)}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "case_loci_offsets": case_off,
       "T_claims_in_transcript": f"{len(T_CLAIMS)-len(t_fail)}/{len(T_CLAIMS)}", "B_O_snippets_in_raw_paste": f"{sum(1 for b in B_O if b.get('snippet'))}",
       "raw_paste_sha_matches_registry_note": reg_sha_ok,
       "fails": fails, "t_fail": t_fail, "link_fail": link_fail, "wiki_layer": {"sections": len(SECTIONS), "links": sum(len(x.get("links", [])) for x in ko), "images": len(IMAGES), "image_licences": [im["license"] for im in IMAGES]}, "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing,
       "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "reversibility": revers_ok, "prose_flags": prose_flags,
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "measure": row["measure"]["v0.10"], "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(pools["B_O"])}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
