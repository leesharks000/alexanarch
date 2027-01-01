"""Build the /non row longinus-peri-hypsous-9-10 (2027-01-01) from claims.py, compose.py and frame.py: T's files, the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text; every archive quote
is located by character offset in its deposit text. Adapted from intake/the-logos-20270101/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "longinus-peri-hypsous-9-10"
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
reg_sha_ok = sha(raw) == RAW_T_SHA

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
           "surfaced_by_T": ([{"slug": SLUG_T, "as": {"B1": "chip 'VIVA Open Publishing' three times (+3; bare; +1), on T1-1–T1-3, T1-4–T1-6 and T1-8–T1-10", "B2": "chip 'Limitless Literature +1' on T1-7", "B3": "chip 'Literary Matters +2' on T1-11"}[sid]}] if pool == "B_D" else []),
           "names_operator": "no" if (files or fids) else "unread", "names_archive": "no" if files else "unread"}
    if sid == "B3": ent["text_note"] = "identified by site and subject: the chip's target is not in the paste; the journal's own search for 'Longinus' (saved) lists the Sappho 31 translation whose note quotes the treatise at 10.3"
    if sid == "B2": ent["text_note"] = "no page of the site found by two web searches by its name; unread"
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
field_claims["F3"]["marks"] = ["contested in the pool: F3 (Arieti and Crossett: ch. 10 the second natural source) and F4 (Havell: chs. 9 and 10 both under grandeur of thought) composed side by side (P_coh)"]
field_claims["F4"]["marks"] = ["contested in the pool with F3"]
field_claims["F18"]["marks"] = ["the field's own statement that the passage has been suspected; Russell's reply (F19) beside it"]
field_claims["F48"]["marks"] = ["verbatim including the source's typo 'toa'"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"],
         "B_O": [f"O{b['n']}" for b in B_O if isinstance(b["n"], int)]}
FIELD_LEDGER = {
 "row": ROW, "address": "Longinus 9–10", "addresses": ["Longinus 9–10"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's three chip sites, each a site label with no title or URL in the paste: VIVA Open Publishing (B1, three chips, found by site and by the ranked result that names the book: Arieti and Crossett's open translation and commentary, chapters 9 and 10 read), Limitless Literature (B2, no page found by its name: unread) and Literary Matters (B3, found by site: the journal's Sappho 31 translation and its note on the treatise). The sources behind the '+N' counts are not in the paste. B_R: Wikipedia 'On the Sublime' (rendered; raw refused, HTTP 429), the redirect 'Longinus (literature)', 'Sappho 31'; Wikidata refused (HTTP 429); three seated originals (the chapters, Genesis 1:3 and 1:9 in the Septuagint, Odyssey 11.563); Havell's translation (Project Gutenberg); de Jonge (AJP 2012) recorded title-only behind the publisher's paywall. B_O: the ranked results and strips beneath T (recorded; never evidence).",
 "lineage_note": "Lineages (§3.6): the chapters and their place; the echo and the silence (9.2); the gods and the lawgiver (9.5–9.9); the Genesis citation and its questions; Ajax's prayer and the Odyssey (9.10–9.15); selection and combination (10.1–10.3); Sappho 31 in the chapter; the storm, Aratus and ὑπὲκ θανάτοιο (10.4–10.7); the critic's prose performs its subject; the text transmitted; other bearers of the name.",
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
AIDS["D1785-04"]["marks"] = ["conjecture: the author's own grade"]

# ---------------- KO and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [{"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl,
       **({"links": [{"text": a, "href": h, "title": ti} for (a, h, ti) in lk]} if lk else {})} for i, (s, t, cl, lk) in enumerate(KO)]
link_fail = [(x["n"], L["text"]) for x in ko for L in x.get("links", []) if L["text"] not in x["text"]]
if link_fail: fails.append(("link spans not in sentence", link_fail))
ko_sections = [{"para": i, "head": h, "form": FORMS.get(i, "prose")} for i, h in enumerate(SENSES)]
n_links = sum(len(x.get("links", [])) for x in ko)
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
    return {"title": "Longinus, Peri Hypsous 9–10", **extra, "lede": {"text": "Longinus, Peri Hypsous 9–10 " + p["lede"][0], "claims": p["lede"][1]},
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
T_COMPOSED = ["F2", "F8", "F14", "F16", "F28", "F29", "F31", "F33", "F36", "F37", "F47", "F48", "F51"]
T_NOTE = {
 "F2": "'the first of his five sources of literary greatness: grandeur of thought (nobility of mind)' (T1-1)",
 "F8": "'sublimity is the \"resonance of greatness of mind\"' (T1-2); Ajax's silence 'grander than any speech' (T1-3)",
 "F14": "'Great writers portray gods with true majesty rather than reducing them to petty human squabbles' (T1-4), at coarse grain; the allegory condition (9.7) dropped",
 "F16": "the Genesis opening composed as '\"Let there be light, and there was light\"' (T1-4): the treatise's 'and there was' (F15, F16) given in the wording of the Septuagint and the English Bibles ('and there was light', F21), and 'let there be earth, and there was' dropped",
 "F28": "'asking Zeus only for daylight so that, if he must die, he may die fighting nobly' (T1-5)",
 "F29": "'comparing the Odyssey—written in Homer's old age—to a setting sun' (T1-6)",
 "F31": "'how they select the most essential elements of an experience and fuse them into a single, intense organic whole' (T1-7)",
 "F33": "'she isolates the most acute physical symptoms of passion' (T1-8)",
 "F36": "'unites contradictory sensations … into one overwhelming emotional experience' (T1-8)",
 "F37": "the same (T1-8), at the grain of Roberts's 'combination into a single whole' (B3)",
 "F47": "'Longinus faults Aratus for trivializing danger with a clever conceit (\"a plank wards off Hades\")' (T1-9)",
 "F48": "'forcing prepositions together unnaturally in the Greek (\"out-of-under death\") so the verse itself mirrors their physical distress' (T1-10); the stamping of the idiom into a form dropped",
 "F51": "'stripping away anything bombastic, frigid, or merely decorative, packing only the sharpest details tightly together' (T1-11)"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "'cannot come from writers with petty, servile, or materialistic concerns' (T1-2): at coarse grain from B1's 9.3, unledgered",
   "'Even if nobility of nature is partly inborn, writers must nurture their souls toward lofty thoughts' (T1-2): at coarse grain from B1's 9.1 (the rest of F2's sentence)",
   "T1-1's account of the chapters' place: 9–10 together as the first source, 'grandeur of thought … and the ability to select and combine': Havell's analysis (F4, B_R), against the account of T's own card (F3: chapter 10 the second natural source)",
   "'even though it has lost the fierce, dramatic heat of the Iliad' (T1-6): at coarse grain from B1's 9.13",
   "the closer's offer of 'close textual analysis … essay themes, or exam prep' (T1-12)"],
 "markers": "T carries six inline chips on three sites, each a site label: 'VIVA Open Publishing +3' (after the opening sentence), 'VIVA Open Publishing' (after the silence), 'Limitless Literature +1' (after the chapter 9 paragraphs), 'VIVA Open Publishing +1' (after the chapter 10 heading), 'Literary Matters +2' (after 10.7); the sources behind the '+N' counts are not in the paste; the registry's organic_results (four) and the raw paste's results list (seven results with three strips) are the ranked pool"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin == "three peaks, one grammar":
        return "missing distinction: the field holds the two quotations as separate illustrations (F19: the Genesis citation a parenthesis illustrating Homer by similarity; T1-4, T1-8) and has no claim on a grammar joining them"
    if lin == "the key: one document, two quotations":
        return "missing distinction: the field holds the Genesis citation as 'quite unusual for the 1st century' (F17) and the chapter as Sappho's only manuscript (F39), and says nothing of the two held in one hand"
    if lin == "the joining and the stamp (10.3–10.6)":
        return "qualified claim: F48, F50 and F52 (the stamp as a grammatical pun; the critic's prose imitating its subject) and F41 (the last line corrupt)"
    if lin == "the fiat (9.9)":
        return "qualified claim: F18–F26, the field's open questions of authenticity and source"
    if lin == "the echo and the silence (9.2)":
        return "qualified claim: F7–F12, 9.2 and its translation"
    if lin == "the demonstration of chapters 9–10":
        return "missing distinction: no field claim on a single arc or root across the two chapters"
    if lin in ("selection and combination (10.1–10.3)", "Sappho 31 in the chapter", "other bearers of the name"):
        return "none (common ground with the field's account; the archive adds a reading on the field's object)"
    if lin == "the grades and the falsifiers":
        return "missing distinction: the grades of the archive's own claim"
    if lin == "its reception at its addresses":
        return "missing distinction: T composes the chapters and says nothing of the archive's reading or of its addresses"
    return "missing distinction: no field claim on the point"
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    f = FALSIFIERS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if a["dep"] != "capture-registry" else a["title"]),
                   "M_src": a["modality"], "sense": a["lineage"],
                   "qualifiers carried": ("the author's conjecture (D1785-04)" if a["modality"] == "hypothesis" else ("the intention graded a reading (D1484-22)" if a["lineage"] == "three peaks, one grammar" else "—")),
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'Longinus 9–10' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH" if (TR / f"candidates-{k}.jsonl").exists()}
cand.setdefault("H", [])
admitted = {
 1484: (["D", "O", "R"], "the Ω erratum v1.1, the defining paper (the v1 row's source_deposit, §0 and the hard center): the three peaks as one grammatical family (O-direct: the archive's category, the withheld-agent construction, applied to the locus); 9.2, 9.9 and 10.1–3 read; the key; the hard center, the load-points and the falsifiers"),
 1458: (["D", "O"], "The Echo and the Stamp (14 August 2026): §IV the demonstration of chapters 9–10 (the arc, the root count, Ajax at both ends); §IX On dabar; §XIV what is asserted and not claimed"),
 1476: (["D", "O"], "φωνῆς δίχα, the seventh erratum (15 August 2026): §IV 9.2 (the hapax census; the selection is the argument); §VII the joining operation (one preposition across three materials); §X not claimed"),
 1478: (["D", "O"], "The Socket and the Stamp (15 August 2026): 10.2–3 as the first filling; the sequence 9.2 to 13.4; intention not claimed"),
 1785: (["D", "R", "O"], "ΦΑΙΝΕΤΑΙ ΜΟΙ v3.1 (18 November 2026), the latest version of the article: 9.2 one section before the quotation; the circuit restated with Longinus 9–10 as the witness; the withheld agent filled; the conjecture graded; 10.1's maker"),
 1757: (["D", "R"], "the Historical Logos framework hologram (9 November 2026): bridge:key (hard center, Longinus 9–10) with its breaking condition; bridge:conduit (Philo, conjectural)"),
 1752: (["D"], "Invidens Sappho (8 November 2026): the poem quoted as a maker's work (10.1, 10.3); the maker's reading does not cancel the passion"),
 1532: (["D"], "The Transforming Body of Sappho 31 (22 August 2026), admitted by the hop (term-absent to this pass's aliases; reached from #1476, #1478 and later papers): chapter 10 sui generis"),
 283: (["D"], "Sappho and the Crimson Hexagon (9 January 2026): the earliest statement, 10.1–3 as technical achievement"),
 626: (["D", "R"], "The Word That Became Text (5 April 2026): the poem's preservation through quotation 'Logotically significant'"),
 1791: (["D"], "A Single Sparrow v1.1 (20 November 2026): the pieces and the binding Sappho's (10.1–3)"),
 1862: (["D", "R"], "The Future Reader (19 December 2026): 10.2–3 among its sockets, a filling, argued"),
 1504: (["D"], "EA-CORPORA-01/06, the seating record of the treatise's Greek: 10.2 verified"),
}
instances = {
 1483: (1484, "the Ω erratum v1.0, the same work (#1484 v1.1 adds the ratification appendix, 'No argumentative change')"),
 1270: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v1.0"), 281: (1785, "the Zenodo metadata of ΦΑΙΝΕΤΑΙ ΜΟΙ"),
 1774: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.3"), 1775: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.4"), 1777: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.5"), 1778: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.6"),
 1780: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.7"), 1781: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.8"), 1784: (1785, "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.9"),
 1054: (1785, "the metadata packet Sappho 31 ≠ Jealousy v1.0"), 1779: (1785, "the metadata packet Sappho 31 ≠ Jealousy v1.1"),
 1790: (1791, "A Single Sparrow v1.0, superseded by v1.1"),
 1756: (1757, "the Tenth Muse hologram, carrying #1484's findings as quoted finding records (a1484-family, a1484-genesis)"),
 134: (283, "The Future Beloved: the same sentence as #283 on 10.1–3"),
 1474: (1476, "the sixth erratum (15 August 2026): the stamping vocabulary at 10.6, the lineage #1476 §VII and #1484 §II carry"),
 1475: (1476, "Γλῶσσα Ἔαγε (15 August 2026): ὑπὲκ θανάτοιο and ἐνετύπωσε, the lineage #1476 §VII carries"),
 1176: (626, "The Word That Became Text, later record"), 1761: (626, "The Word That Became Text, a later version"),
 1763: (626, "The Word That Became Text, a later version"), 1764: (626, "The Word That Became Text, a later version"),
 1765: (626, "The Word That Became Text, v2.3"),
 1482: (1476, "the TACHYON tether of 15 August 2026, summarizing the seventh erratum's reading of 9.2"),
 1684: (1484, "the Prediction Index: a summary of the withheld-agent family (#1483)"),
}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|title:|id:|related_ids|\{|^\s*-\s*name:|Constituted by|^\*?\[?\d+\]", s):
        return "read: a registry, table, keyword, metadata, reference or note line; a bare mention with no claim on the locus"
    if re.search(r"preserved|Preserved|survives|Primary|sole material source|quoted whole|transmitted|Subl\. 10\.|De subl\. 10|Voigt|Lobel", s):
        return "read: a citation of the chapter as the witness of Sappho 31 (10.1–3, 10.2); it carries the lineage already held by #1785 §V.1 and #1504, and adds no claim on the chapters"
    if re.search(r"Philo|blind|Signature", s):
        return "read: the locus cited inside another program (the blind reconstruction of Sappho 31 in Philo, #1486); a claim about that test, with no claim on the chapters beyond the lineages carried by #1476 and #1484"
    return "read at the candidate sentence: a mention or use of the locus in another argument (the seam of fr. 31.17, the Catullan and Augustinian transforms, the journal audits), with no claim on the chapters of the stratum's kind beyond the admitted lineages"
verdicts = []
for dep, (strata, reason) in sorted(admitted.items()):
    verdicts.append({"dep": dep, "strata": strata, "reason": reason, "claims": [c["id"] for c in arch if c["dep"] == dep],
                     "candidates": [x["cand_id"] for k in "DROH" for x in cand[k] if x["dep"] == dep],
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
                                "rejected: term-absent, read at title and citation edge; it bears on the archive's other works (Sappho 31's philology and reception, Revelation First, the Josephus thesis, the authorship investigation, the specification) and says nothing of the chapters")})
cD = cand["D"]
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cD)} D sentences in {len({x['dep'] for x in cD})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers read whole or at the sections recorded in composition.defining_material_read; one citation hop forward and back from the twelve deposits first admitted ({len(cand['H'])} hop candidates; #1532 admitted from the hop)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the locus (a chapter reference 9–10, 9.2, 9.9, 9.10, 9.13 or 10.1–10.7 beside a name of the treatise; the Greek incipits; the reading's own terms) and says something of it; R where it relates the locus to an archive object (the chain, the Historical Logos, the Future Reader); O-direct where the archive applies its own category to the locus (the withheld-agent construction, the socket and its filling, transmissional inscription). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(d for d in admitted if d != 1532), "candidates": len(cand["H"]), "admitted": [1532], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "Most string candidates cite chapter 10 as the witness of Sappho 31 ('preserved by Longinus', 'survives in Longinus, On the Sublime 10.2'); they carry one lineage, held here by #1785 §V.1 and the seating record #1504.",
   "The claims on the chapters as a locus begin on 14–15 August 2026: #1458 (the demonstration of chapters 9–10), #1476 and #1478 (9.2, the first filling, the joining at 10.6), #1483/#1484 (three peaks, one grammar); the earliest reading of 10.1–3 is #283 (9 January 2026).",
   "The later papers restate #1484 (#1756, #1757 as finding records; #1785 §VII.5b as the circuit) and add no mechanism; their instances are grouped under S4.",
   "The neighbour row longinus-on-the-sublime (2026-11-17) ledgered the treatise's names; this pass took the chapters' own references, so its candidate set is the locus's, and several of its admitted deposits (#1781, #1783, #1412, #1485) stand here as instances or outside the locus."],
 "counts": {"D_candidates": len(cD), "D_deposits": len({x['dep'] for x in cD}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 (the v1 row's measured epoch at the exact title), CAP-3 (the same day under the archive's short title), CAP-4 (the treatise's address), CAP-5 and CAP-6 (ChatGPT, conditioned)"},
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
def L_text(S_): return " ".join(s["text"] for s in S_)
card_rail = [
 {"n": 1, "site": "VIVA Open Publishing", "title": None, "snip": None, "chip": "VIVA Open Publishing +3", "position": "after the opening sentence (T1-1)", "source": "B1"},
 {"n": 2, "site": "VIVA Open Publishing", "title": None, "snip": None, "chip": "VIVA Open Publishing", "position": "after the silence of Ajax (T1-3)", "source": "B1"},
 {"n": 3, "site": "Limitless Literature", "title": None, "snip": None, "chip": "Limitless Literature +1", "position": "after the chapter 9 paragraphs (T1-4–T1-6)", "source": "B2"},
 {"n": 4, "site": "VIVA Open Publishing", "title": None, "snip": None, "chip": "VIVA Open Publishing +1", "position": "after the chapter 10 heading (T1-7)", "source": "B1"},
 {"n": 5, "site": "Literary Matters", "title": None, "snip": None, "chip": "Literary Matters +2", "position": "after 10.7 (T1-11), before the closer", "source": "B3"}]
IMG_RECS = {k: FR[k] for k in FR if k.startswith("IMG")}
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 3,
       "words_note": f"{t_words} words in the answer body with its closer (regex {WRE}; the bracketed header and the chip lines excluded); five chip lines on three sites (card_rail), each a site label only",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "Longinus 9–10", "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": "the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug=longinus-peri-hypsous-9-10-bare-aio-20270101].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T, "matches_registry_note": reg_sha_ok,
                                      "note": "the location line removed at intake (registry notes.source; location-removal.json records the sha256 before removal, 456ce58b…); no location personalization in the results (this T is not one of the three seated with '[location removed]' markers)"},
                        "ranked_results": {"path": INR + "O-ranked-results-20270101.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste from 'Ask anything' to 'More search results'"},
                        "words": t_words, "cards": 3, "chips": [c["chip"] for c in card_rail], "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Longinus, Peri Hypsous 9–10",
        "genre": "knowledge object, equal case (ρ = extends), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings (sections; list form for the grades, the homonyms and the reception), attribution beneath each sentence by claim id (§4.5), sources named in the prose only where the holder is part of what is said; the wiki layer (§4.14): per-sentence links to the field's own sources and the seated texts, one openly licensed image",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko,
        "sections": ko_sections, "images": IMAGES,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "one claim space (§4.7): the locus, its place in the treatise, the chapters in their order (9.2, 9.5–9.9, the Genesis questions, 9.10–9.15, 10.1–10.3, the quotation, 10.4–10.7) with the archive's readings inside each, then the archive's reading of the whole (three peaks, the first filling), its grades, the text and author, the homonyms and the reception"},
          {"act": "definition composed from both ledgers", "sentences": [1], "claims": ["F53", "F1", "F2", "F31", "D1484-00"], "note": "the field's account of the chapters and the archive's defining statement in one sentence (§5.8)"},
          {"act": "rival readings held (the place of chapter 10)", "sentences": [3, 4], "claims": ["F3", "F4"], "note": "Havell's analysis and Arieti and Crossett's, each with its holder (P_coh)"},
          {"act": "open question held (the Genesis citation)", "sentences": [15, 16, 17, 18, 19], "claims": ["F18", "F19", "F20", "D1458-05", "D1484-19"], "note": "the field's suspicion and Russell's reply, and the archive's statement that the source is unknown and the pathway conjectural"},
          {"act": "the archive's grades composed", "sentences": [42, 43, 44, 45, 46], "claims": ["D1484-22", "D1484-23", "D1757-02", "D1458-07"], "note": "force unchanged: the intention a reading; the conjecture a conjecture"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"D1785-04": "conjecture (the author's grade)", "F3": "contested with F4", "F48": "verbatim with the source's typo", "D1484-22": "the reading graded"},
                 "conflicts": [{"claims": ["F3", "F4"], "rule": "P_coh: both composed, each with its source"}], "cuts": []},
        "governing_question": "what chapters 9 and 10 of On the Sublime contain and how the field reads them (the sources of sublimity, the Genesis citation and its questions, the quotation of Sappho 31, the stamp at 10.6), and what the archive reads in their adjacency (three peaks under one grammar, the key, the first filling), at the archive's grades; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Longinus, Peri Hypsous 9–10", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (equal case, ρ = extends): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried untranslated beside the archive's readings."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: chapters 9 and 10 of On the Sublime as the translations, commentary, reference articles and seated texts hold them"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url')} {t.get('result')}" for t in s["fetched"]["tried"]) or ("seated original: " + json.dumps(s.get("seated"), ensure_ascii=False) if s.get("seated") else "not found: " + s["kind"]))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; five chip lines on three sites, each a site label; B_D = the Arieti–Crossett translation and commentary, B1, the Literary Matters note, B3, and Limitless Literature, B2, unread): composed at the cards' grain: the first source (F2), the echo and Ajax's silence (F8), the divine conceived with majesty (F14, coarse), the Genesis opening (F16), Ajax's prayer (F28), the Odyssey as setting sun (F29), selection and combination (F31), Sappho's selecting and binding (F33, F36, F37), Aratus (F47), ὑπὲκ θανάτοιο (F48), Archilochus and Demosthenes (F51). "
             "Substituted reading: the Genesis quotation given as 'Let there be light, and there was light', the wording of the Septuagint (F21) and the English Bibles, for the treatise's 'and there was' (F15, F16), its second clause ('let there be earth') dropped; and the chapters' place composed as one source (Havell's analysis, F4, in B_R) against the account of T's own card (F3, chapter 10 the second natural source). "
             "Limit dropped: 9.7's condition, impious unless taken as allegory (F14); the stamping of the idiom into a form at 10.6 (F48). "
             "Available, not composed: the chapter as the demonstration's opening (F1); the translations of ἀπήχημα (F9); the scholiast on Ajax's silence (F12); the lacuna in chapter 9 (F13); the Genesis citation almost unique and suspected, Russell's reply, its difference from the Septuagint, Philo's 'lawgiver of the Jews' and the alien author's respect (F18–F20, F22–F24); the critic's prose imitating its subject (F30, F52); the chapter as the poem's only manuscript, written as prose, its last line corrupt (F39–F41); the quotation leaving off one line into the fifth stanza and the dispute over eros or envy (F42, F46); the grammatical pun on form (F50); the translators (F59). "
             "Content replaced by use: the closing offer of close textual analysis, essay themes or exam prep (T1-12)."),
 "T_vs_LB_reading": "Read against its own cards, the composition keeps the chapters' contents in their order and at the cards' grain, and leaves out what the cards say of the text's state and its disputes: that the Genesis citation is almost unique and has been suspected, that the chapter is Sappho 31's only manuscript, written as prose, with a corrupt last line, and that the quotation stops one line into a stanza. It quotes Genesis in the Bible's wording where the treatise's differs, the difference its card records. The two quotations are composed as separate illustrations, as the card's commentary also reads them (a parenthesis illustrating Homer by similarity, F19).",
 "LB_vs_LBA": "Admission adds, in one claim space, on the field's own object: the three peaks as one grammatical family, the withheld-agent construction (9.2 meaning without voice; 9.9 γενέσθω, a command without an addressed executor; 10.1–3 an act with no doer), and the withholding as what the treatise calls ὕψος (#1484 §II, 15 August 2026); the locus as the key, the one document holding the Lesbian lyric and the Mosaic fiat in one hand (#1484 §0; graded hard as a juxtaposition, §IV); the demonstration of chapters 9–10 as one arc on one root, with Ajax at both ends (#1458 §IV, 14 August 2026); the hapax census of 9.2 and the choice of the poem as the argument (#1476 §IV); one preposition across three materials and the stamp at 10.6 before its naming at 13.4 (#1476 §VII; #1484 §II); 10.2–3 as the first filling, ἐπεὶ καὶ πένητα the critic's completion at the author's conjecture (#1478; #1785 §V.1a); the Genesis citation received as Greek literary language, its source unknown and the pathway conjectural (#1458 §IX; #1484 §IV; #1757 bridge:conduit); the grades and the falsifiers (#1484 §VIII and Falsification Conditions; #1757 bridge:key); and the records of the locus's composition at its addresses (CAP-1 to CAP-6). Nothing in the field is contradicted: the two readings of chapter 10's place, the authenticity question and the corrupt line are carried as the field holds them.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["substituted reading (the Genesis wording F15/F16 for F21; the chapters' place F4 for F3)", "limit dropped (F14's allegory condition; F48's stamp)", "available, not composed (F1, F9, F12, F13, F18–F20, F22–F24, F30, F39–F42, F46, F50, F52, F59)", "composed beyond B_D at coarse grain (T1-2, T1-6 from unledgered parts of B1)", "content replaced by use (T1-12)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "no ranked result held by the archive or the entity's own site (B_O: no 'ranked, not composed' finding, v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "shape": "In #308's vocabulary: C_norm at the Genesis quotation (the treatise's wording normalized to the Bible's) and at the textual state (the disputes and the corruption left out of a composition of the contents); described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1 and B3 (B2 unread); B4–B12 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a locus of a public work: chapters 9 and 10 of [Longinus], On the Sublime)",
    "definition": "Chapters 9 and 10 of On the Sublime (Περὶ ὕψους), the first-century Greek treatise of an unknown author conventionally called Longinus, transmitted in Parisinus Graecus 2036 (B4): the opening of the demonstration (B1); the first source, nobility of nature, with the echo of greatness of mind and Ajax's silence (9.2), Homer's gods and the lawgiver of the Jews quoting Genesis (9.9: almost unique in a Greek critic, suspected as inauthentic, defended by Russell as a parenthesis; its wording not the Septuagint's), Ajax's prayer and the Odyssey as a setting sun (9.10–9.13); the selection and combination of details into a kind of body (10.1), with Sappho 31 quoted whole, the poem's only manuscript, written as prose, its last line corrupt (10.2–3), the storm, Aratus and ὑπὲκ θανάτοιο (10.4–6), Archilochus and Demosthenes (10.7); chapter 10's place read two ways, as the second natural source (Arieti and Crossett) or within grandeur of thought (Havell).",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same chapters with the defining papers admitted: the only ancient document holding the Lesbian lyric and the Mosaic fiat in one hand, three peaks under one grammar, Ajax's meaning without voice, Genesis's command without executor, Sappho's action without doer, the withholding what the treatise calls ὕψος (#1484, 15 August 2026, Description, §0, §II); the key to the chain from Sappho 31 to the Apocalypse (#1484 §0; #1757 bridge:key); one arc from 9.6 to 10.3 on one root (#1458 §IV); 10.2–3 the first filling of the poem's open position, at the author's conjecture (#1478; #1785 §V.1a); the stamp at 10.6 before its naming at 13.4 (#1476 §VII; #1484 §II); graded: the forms on the page checkable against the TEI, the intention a reading, the hard center falsifiable at named tests, the attribution not adjudicated (#1484 §VIII, Falsification Conditions).",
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
            "note": "the chapters' own senses carry field-only sentences where the field states the text and the archive's sentences stand within each; the senses of the archive's reading (three peaks, the first filling, the grades) and the reception are the archive's by nature; the text, author and homonyms are field claims placed after them in the entity's dependency order"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3"], "body_named": [], "own_pages": [], "wikipedia": ["B4", "B5", "B6", "B7"], "census_third_party": ["B11", "B12"], "seated_originals": ["B8", "B9", "B10"],
 "unreachable": ["B2", "B7", "B12"], "title_only": ["B2", "B7", "B12"], "snippet_only": [],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "no article for the chapters; the locus is held inside 'On the Sublime' (B4, rendered page read; raw wikitext refused, HTTP 429); 'Longinus (literature)' redirects to it (B5); 'Sappho 31' (B6) on the poem; Wikidata refused (HTTP 429), not retried",
 "own_pages_note": "the entity has no site of its own; the archive's defining paper has its record page (https://www.alexanarch.org/s/records/1484/) and the treatise's Greek its seat (#1504), none surfaced by T or ranked beneath it",
 "sources": field_sources,
 "images": {"rule": "v0.11 draft §4.14: openly licensed or public-domain images from Wikimedia Commons, author and licence read from the file page itself",
            "used": IMAGES, "fetch_records": IMG_RECS,
            "note": "the Commons file page of Louvre F 340 was read (saved as sources/IMG1-commons-odysseus-ajax-louvre-f340.txt): artist Taleides Painter; source/photographer Jastrow (2006); licensing 'Public domain' (released by the copyright holder). Two further candidates (the 1674 Œuvres diverses with Boileau's Traité du sublime; the Brygos Painter's kalathos with Sappho and Alcaeus, Munich 2416) were refused (HTTP 429) and left out, their licences unread"},
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The paste lists seven ordinary results beneath the Overview after 'Ask anything', with a video strip, an image strip and a question strip (saved as O-ranked-results-20270101.txt); the registry's organic_results carry four of them. One result is the treatise (the Arieti–Crossett chapter 10 page, B1); the rest are homonyms (the Spear of Longinus, Persona 2's bosses, Beyblade tops, Gaius Cassius Longinus). None is the archive's or the entity's own, so no result is typed 'ranked, not composed' (v0.11 §6.2).",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}, sha256 as the registry's note records: {reg_sha_ok}) saved beside it.",
 "T chosen by the brief's rule: every Capture Registry entry whose q names the entity or its addresses was read (regex longinus|peri hypsous|hypsous|sublime|ὕψους over q, case-insensitive; five entries: the paper's exact title 2026-09-14, the ChatGPT readings of 2026-10-03 and 2026-10-12, 'longinus on the sublime' 2026-11-17 and T), with the paper's short-title address of 1 January 2027 added by slug. The only composition at the entity's own address, 'Longinus 9–10', is T, run by the operator 2027-01-01 for this row.",
 "Earlier epoch in which the v1 row measured the entity (recorded, not T): omega-erratum-exact-title-aio-20260914 (OBS-f203d2097de5, ADDR-a6d8be691de9), the paper's exact title, where the Overview credited Longinus with binding symptoms into a unified whole inside a fabricated account of the paper (v1 measured_untied, composed_sort 'substituted'); ledgered as CAP-2.",
 "Other addresses read, not aligned: 'the Ω erratum' (2027-01-01, CAP-3, where the reading is composed at grain with no chip); 'longinus on the sublime' (2026-11-17, CAP-4, the neighbour row's T); the ChatGPT readings of 2026-10-03 and 2026-10-12 (CAP-5, CAP-6; conditioned: the archive or the paper named in the prompt).",
 "Location: the registry records the location line removed at intake (notes.source; rebuild/capture-registry/intake-20270101-non-received/location-removal.json). This T is not one of the three seated with location personalization cut ('[location removed]' markers: genesis-fiat, lhc-trigger-foreclosure, howl-and-other-poems); its transcript and results carry no such marker. Nothing cut was recovered.",
 "Neighbour rows: /non/longinus-on-the-sublime/ (the treatise), /non/sappho-31/ (the poem quoted at 10.2), /non/the-logos/ and /non/omega-erratum-title/ (the defining paper's wider claim and its own row), /non/book-of-revelation/; and the rows of this batch composed in parallel: /non/genesis-fiat/ (the fiat quoted at 9.9), /non/catullus-51/, /non/philo-seal-cosmology/, /non/revelation-white-stone/.",
 "Capture-record findings (report only; not fixed): the entry's cite_list records three chip sites and cites 3, consistent with the paste's five chip lines on three sites; its analysis names the sources 'a Pressbooks translation and commentary, Literary Matters' and omits Limitless Literature, the third chip site (the chip on T's chapter 10 heading). The analysis says the chapters 'read accurately'; the field ledger finds one departure of wording: T quotes Genesis as 'Let there be light, and there was light', where the treatise (F15) and T's own card (F16) have 'and there was' and add 'let there be earth, and there was'. Its organic_results n=3 and n=4 snippets carry the next result's site label run on ('… sublime. Reddit · r/Beyblade'; '… 44 BC. YouTube · zankye'), a paste-joining artifact.",
 "Field notes (report only): the Literary Matters chip's target is not in the paste; the journal's Sappho 31 page is identified by site and subject. Limitless Literature was not found by its name. Wikipedia's raw wikitext and Wikidata were refused (HTTP 429) after the rendered page succeeded; de Jonge (AJP 2012), the open literature's study of 9.9, is behind the publisher's paywall and recorded title-only (the commons stance). None was retried.",
 "Images: one used (Louvre F 340, public domain, author and licence read from its Commons page); two candidates refused by Commons (HTTP 429) and left out.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, -WAVE2.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md (Compose)", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§8 whole; §9–§11 and the appendices not read"},
 {"what": "nearest rows", "file": "rows/the-logos.json (scripts, shape), rows/longinus-on-the-sublime.json (the treatise; its archive ledger), rows/heteronymy-dodecad.json (headings)", "read": "top-level keys; KO; the-logos intake scripts whole"},
 {"dep": 1484, "file": "data/texts/AXN-05FF-text.md", "read": "whole (head, §0–§VIII, the appendix of verifications and the notes)"},
 {"dep": 1458, "file": "data/texts/AXN-05E4-text.md", "read": "outline; §IV (the demonstration of chapters 9–10), §IX On dabar, §XIV (the three registers) whole; the rest at its candidate sentences"},
 {"dep": 1476, "file": "data/texts/AXN-05F6-text.md", "read": "outline; §IV, §VII, §X whole; the rest at its candidate sentences"},
 {"what": "the other admitted deposits", "file": "#283, #626, #1478, #1504, #1532, #1752, #1757, #1785, #1791, #1862", "read": "at their candidate sentences and paragraphs (#1532, #1752 and #1504 at the loci the neighbour row longinus-on-the-sublime ledgered, re-verified here)"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "every entry whose q names the entity (five) and the short-title address of 1 January 2027: reading, analysis, findings, d; T's transcript, raw paste and organic results"},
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
 "4.14 wiki layer": {"rule": "sections, link spans exact substrings of their sentences, images with author and licence from the file page", "sections": len(ko_sections), "links": n_links, "images": len(IMAGES), "link_fail": link_fail, "breach": bool(link_fail)},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cD)} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} deposits were admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit (reasons assigned by the reading rules recorded in the build script and listed in reading.json), without a whole-text reading of each; volume was not used as a ground of removal"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only; #1532 admitted at the locus the neighbour row had verified"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#1484 read whole; #1458 and #1476 at the sections recorded; the other admitted deposits at their candidate sentences"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments (B_O; the wiki layer §4.14): equal case, ρ = extends, read from #1484 §0, §II, §VIII and Falsification Conditions, #1458 §XIV, #1476 §X; "
                              f"archive selected by D/R/O ({len(cD)} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at related addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: the three chip sites, one unread), B_R ({len(pools['B_R'])}: three Wikipedia records, Wikidata refused, three seated originals, Havell's translation, de Jonge title-only) and B_O (7 ranked results and three strips, recorded), "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; the KO in {len(ko)} sentences under {len(ko_sections)} headed sections with {n_links} links and {len(IMAGES)} image; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry, deposit quotes located by offset {sum(1 for c in arch if c.get('offset') is not None)}/{sum(1 for c in arch if c['dep'] != 'capture-registry')} (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§0.10's guard at the margin: whether any source outside B reads the adjacency of 9.2, 9.9 and 10.1–3 as one grammatical family (de Jonge 2012 and Porter 2016 named by #1458 §XIV as the likeliest, the one paywalled and the other unread here); a bounded reading would settle whether the extension is also held in the field",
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
       "fails": fails, "t_fail": t_fail, "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing,
       "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "reversibility": revers_ok, "prose_flags": prose_flags,
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "wiki_layer": {"sections": len(ko_sections), "links": n_links, "images": len(IMAGES), "link_fail": link_fail},
       "measure": row["measure"]["v0.10"], "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(pools["B_O"])}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
