"""Build the /non row socrates-inside-the-inquiry (2027-01-01) from claims.py, compose.py and frame.py: T's file, the two
ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Written on the pattern of intake/heteronymy-dodecad-20270101/scripts/build_row.py (one transcript; the wiki layer added).
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING, BRIEF

ROW = "socrates-inside-the-inquiry"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
cap_url = lambda s: f"https://www.alexanarch.org/captures/{s}/"
rec_url = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
fails = []
def sha(b): return hashlib.sha256(b).hexdigest()
WRE = r"[A-Za-z0-9'’-]+"
def wc(t): return len(re.findall(WRE, t))

eT = entry(SLUG_T)

# ---------------- T: the registry's transcript string, byte for byte ----------------
bT = eT["transcript"].encode("utf-8")
T_PATH = f"T1-{SLUG_T}.txt"
(INTAKE / T_PATH).write_bytes(bT)
body = "\n".join(l for l in eT["transcript"].split("\n", 1)[1].split("\n") if not l.startswith("[chip:"))
T_WORDS = wc(body)
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, eT["transcript"])]
fails += [("T", t) for t in t_fail]
t_claims = [f"{tid} {k}: '{q}' ({c})" for (tid, k, q, c) in T_CLAIMS]
CHIPS = {1: "B1", 2: "B2", 3: "B3", 4: "B4", 5: "B5"}
rail_T = [{"n": c["n"], "site": c["site"], "title": c["title"], "snip": c["snip"], "rel": c.get("rel"), "note": c.get("note"), "field_source": CHIPS[c["n"]]} for c in eT["cite_list"]]

# ---------------- B_O: the ranked results as the registry records them ----------------
org = eT["organic_results"]
B_O_IS = {3: "B1 (same site and page family: IEP 'Socratic Method'; fetched as B1)", 6: "B5 (the BMCR review the chip's site names; fetched as B5)"}
B_O = [{"id": f"O{k+1}", "n": f"T·{k+1}", "transcript": "T", "position": k + 1, "site": o["site"], "title": o["title"], "snip": o["snip"], "url": o["url"],
        "is": B_O_IS.get(k + 1, "a ranked page on the Socratic method or Socratic inquiry; neither the archive's nor the entity's own"), "archive_or_own_site": False,
        "fetched": ("fetched as " + B_O_IS[k + 1][:2] if k + 1 in B_O_IS else None)} for k, o in enumerate(org)]
for o in org:
    if not found(o["title"], eT["transcript_raw"]): fails.append(("ranked", o["title"]))

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
def src_text(s):
    S = src[s]
    if not S[5]: return None
    return "\n".join(((ROOT / f) if "/" in f else (INTAKE / "sources" / f)).read_text(encoding="utf-8") for f in S[5])
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role, sp) in SOURCES:
    fl = {f: {"path": (f if "/" in f else IN + "sources/" + f), "sha256": sha(((ROOT / f) if "/" in f else (INTAKE / "sources" / f)).read_bytes())} for f in files}
    tried = []
    for fid in fids:
        r = FR[fid]
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"], "raw_sha256": r["raw_sha256"], "bytes": r["bytes"],
                      "result": ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 else
                                 f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route")})
    search = {"B1": "WebSearch 'iep.utm.edu Socratic Method disavowal of knowledge \"stance of inquiry\"', 2027-01-01",
              "B3": "WebSearch 'Veritas Press Socrates midwife mother questions' and 'veritaspress.com Socrates Socratic method midwife', 2027-01-01",
              "B4": "WebSearch 'Conversational Leadership Socratic method elenchus aporia', 2027-01-01",
              "B5": "WebSearch 'bmcr.brynmawr.edu The Possibility of Inquiry: Meno's Paradox from Socrates to Sextus review', 2027-01-01"}.get(sid)
    if search: tried.insert(0, {"search": search, "result": "the page found by site and by the sentence beside the chip (or the ranked result of the same site)"})
    if sid == "B9": tried.append({"read": "in the repository", "files": files, "result": "read; the seating's source.json records the edition and its licence"})
    surfaced = [{"slug": SLUG_T, "as": f"chip {sid[1:]} (site label only)" + ({"B1": "; ranked 3 (same site)", "B5": "; ranked 6"}.get(sid, ""))}] if pool == "B_D" else []
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl, "fetched": {"tried": tried},
           "title_only": title_only, "url": (FR[fids[-1]]["url"] if fids else None), "surfaced_by_T": surfaced,
           "names_operator": ("no" if files else "unread"), "names_archive": ("no (the file is the archive's seating of the public-domain text)" if sid == "B9" else ("no" if files else "unread"))}
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date, fo) in FIELD:
    S = src[s]
    hay = (ROOT / fo).read_text(encoding="utf-8") if fo else src_text(s)
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod, "kind": kind,
                         "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "offsets": ({"file": (fo or (IN + "sources/" + S[5][0])), "chars": offsets(q, hay), "unit": "Unicode code points, [start, end) in the saved text"}
                                     if all(o is not None for o in offsets(q, hay)) else
                                     {"file": fo, "chars": offsets(q, unicodedata.normalize("NFC", hay)), "unit": "Unicode code points, [start, end) in the NFC-normalised text of the seated file (the file is not stored in NFC)"}),
                         "checked_against": (f"the seated file {fo}" if fo else f"saved text of {s} under {IN}sources/ (whitespace-normalised)")}
field_claims["F15"]["marks"] = ["the reference names the Internet Encyclopedia of Philosophy for a Stanford Encyclopedia of Philosophy URL (sic in the article)"]
field_claims["F24"]["marks"] = ["the article's gloss on 183b34 ('the first work to treat the subject of deductive reasoning'); the sentence's own words are F31 and F35"]
field_claims["F17"]["marks"] = ["contested: composed beside the archive's contrary reading under P_coh (D1603-20, D1574-11)"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [o["id"] for o in B_O]}
FIELD_LEDGER = {
 "row": ROW, "address": "Socrates inside the inquiry", "addresses": ["Socrates inside the inquiry"], "extracted": "2027-01-01", "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts and the seated original (whitespace-normalised for the check)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's five chips, each a site label without title or snippet, each found by its site and by the sentence it stands beside: B1 the IEP's 'The Socratic Method' (read), B2 Wikipedia 'Socratic method' (wikitext read), B3 Veritas Press (read), B4 Conversational Leadership (refused, HTTP 403; no snippet, so no text), B5 BMCR 2015.10.03 (read). B_R: B6 Wikipedia 'Sophistical Refutations' (wikitext read); B7 Wikipedia 'Socrates' and the phrase search (HTTP 429); B8 Pickard-Cambridge's translation at the Internet Classics Archive (read; the translation B6 cites); B9 the seated Greek of SE 34 and Metaphysics Μ 4 in the archive's originals library (read; the field's primary text held by the archive); B10 Wikidata (HTTP 429). B_O: the eight ordinary results the registry records beneath T, none the archive's.",
 "lineage_note": "Lineages (§3.6): the sentence naming Socrates; the denial; the chapter; the treatise; the claim of SE 34; the Platonic Socrates; the Socratic method; the professed ignorance; the midwife; the elenchus; aporia; Meno's paradox; the sources for Socrates; Aristotle's testimony on Socrates; the received placement. The seated Greek (B9) and Pickard-Cambridge (B8) are instances of one work and share lineages.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools, "pool_ranked": B_O,
 "registry_organic_results": org}

# ---------------- archive ledger ----------------
arch = []
for (aid, dep, locus, q, claim, kind, mod, strata, kern, lin, fover) in ARCH:
    d = REGD[dep]; f = fover or d["full_text_path"].lstrip("/")
    raw = (ROOT / f).read_text(encoding="utf-8")
    ok = found(strip_md(q), strip_md(raw))
    if not ok: fails.append(("archive", aid))
    arch.append({"id": aid, "dep": dep, "axn": d.get("axn"), "claim": claim, "kind": kind, "modality": mod, "strata": strata, "locus": locus, "quote": q,
                 "kernel": kern, "const": False, "lineage": lin, "date": d.get("date"), "title": d.get("title"), "creator": d.get("creator"), "file": f,
                 "record": {"url": rec_url(dep), "label": f"#{dep}"}, "quote_ok": ok,
                 "quote_check": "within the deposit text as loaded (whitespace-normalised; markdown emphasis stripped; ' … ' joins quoted parts)",
                 "offsets": {"file": f, "chars": offsets(q, raw), "unit": "Unicode code points, [start, end) in the raw file, one pair per quoted part"}})
for (hid, f, locus, q, claim, kind, mod, kern, lin, date, label) in DATA:
    raw = (ROOT / f).read_text(encoding="utf-8")
    ok = found(q, raw)
    if not ok: fails.append(("data", hid))
    url = "https://www.alexanarch.org/datasets/negative-of-the-negative/rows.json"
    arch.append({"id": hid, "dep": label, "claim": claim, "kind": kind, "modality": mod, "strata": ["D"], "locus": f"{f}, {locus}", "quote": q, "kernel": kern,
                 "const": False, "lineage": lin, "date": date, "title": label, "creator": "Lee Sharks (the archive's dataset)", "file": f,
                 "surface": {"url": url}, "record": {"url": url, "label": label}, "quote_ok": ok, "quote_check": "within the file as loaded (whitespace-normalised)",
                 "offsets": {"file": f, "chars": offsets(q, raw), "unit": "Unicode code points, [start, end) in the raw file"}})
def cap_off(slug, fld, q):
    e = entry(slug); m = re.match(r"(\w+)(?:\[(\d+)\])?", fld); v = e.get(m.group(1))
    if m.group(2) is not None: v = v[int(m.group(2))]
    return {"file": "data/EA-WG-CAPTURES-01.json", "field": f"{slug}.{fld}", "chars": offsets(q, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)),
            "unit": "Unicode code points, [start, end) within the field's string"}
for (cid, slug, fld, q, claim, kind, mod, kern, lin) in CAP:
    e = entry(slug); ok = found(q, entry_text(slug))
    if not ok: fails.append(("cap", cid))
    u = e.get("cite") or cap_url(slug)
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": u, "label": "CAP"}, "surface": {"url": u}, "claim": claim, "kind": kind, "modality": mod,
                 "strata": ["D"], "locus": f"{slug}, {fld}", "quote": q, "kernel": kern, "const": False, "lineage": lin, "date": e.get("date"),
                 "title": f"Capture Registry (EA-WG-CAPTURES-01), {slug} ({e.get('obs_id')}{', ' + e['axn'] if e.get('axn') else ''})",
                 "creator": "Lee Sharks (the registry)", "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": ok,
                 "quote_check": "within the entry's reading, analysis, findings, d, mt and per_note as loaded (whitespace-normalised)", "offsets": cap_off(slug, fld, q)})
AIDS = {c["id"]: c for c in arch}
off_missing = [c["id"] for c in arch if any(o is None for o in c["offsets"]["chars"])]
foff_missing = [k for k, c in field_claims.items() if any(o is None for o in c["offsets"]["chars"])]
ids = set(field_claims) | set(AIDS)

# ---------------- KO, its wiki layer, and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = []
for i, (s, t, cl, links) in enumerate(KO):
    snt = {"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl}
    if links: snt["links"] = links
    ko.append(snt)
link_fail = [(s["n"], L["text"]) for s in ko for L in s.get("links", []) if L["text"] not in s["text"]]
fails += [("link", x) for x in link_fail]
sections = [{"para": i, "head": h, "form": FORMS.get(i, "prose")} for i, h in enumerate(SENSES)]
n_links = sum(len(s.get("links", [])) for s in ko)
kob = [{"n": i + 1, "para": s, "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO_B)]
ko_c = [c for s in ko for c in s["claims"]]
unknown = sorted((set(ko_c) | {c for s in kob for c in s["claims"]}) - ids)
fails += [("unknown", u) for u in unknown]
not_in_ko = sorted(ids - set(ko_c))
kob_not_field = sorted({c for s in kob for c in s["claims"]} - set(field_claims))
fields_not_in_kob = sorted(set(field_claims) - {c for s in kob for c in s["claims"]})
senses = collections.OrderedDict((n, [s["n"] for s in ko if s["sense"] == n]) for n in SENSES)
def unquoted(t): return re.sub(r'"[^"]*"|“[^”]*”', '', t)
prose_flags = []
PATS = (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b|\bhim\b|\bhers\b")
for tag, S_ in (("KO", ko), ("KO_B", kob)):
    for s in S_:
        u = unquoted(s["text"])
        for pat in PATS:
            if re.search(pat, u, re.I): prose_flags.append((tag, s["n"], pat))
def sim(a, b): return difflib.SequenceMatcher(None, a, b).ratio()
best = [max(((sim(b["text"], k["text"]), k["n"]) for k in ko), key=lambda x: x[0]) for b in kob]
surv = [(i + 1, n) for i, (r, n) in enumerate(best) if r >= 0.95]
seq = "".join(typ(s["claims"]) for s in ko)
head = len(seq) - len(seq.lstrip("F")); tail = len(seq) - len(seq.rstrip("A"))
ko1_max = max(sim(ko[0]["text"], b["text"]) for b in kob)
opening_run = bool(surv) and surv[0] == (1, 1) and all(n == i for (i, n) in surv[:2])

def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids); p_missing = sorted(set(ko_c) - p_ids)
fails += [("P-unknown", u) for u in p_unknown]
pb_ids = set(P_B["lede"][1]) | {c for (_, _, it) in P_B["sections"] for (_, _, cl) in it for c in cl}
pb_nonfield = sorted(pb_ids - set(field_claims))
prose_flags += [("P", l, pat) for (_, _, it) in P["sections"] for (l, t, _) in it for pat in PATS if re.search(pat, unquoted(t), re.I)]
prose_flags += [("P lede", 0, pat) for pat in PATS if re.search(pat, unquoted(P["lede"][0]), re.I)]
TITLE = "Socrates inside the inquiry (Sophistical Refutations 34, 183b6–8)"
def mkP(p, extra, lead):
    return {"title": TITLE, **extra, "lede": {"text": lead + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

lin_claims = collections.OrderedDict()
for s in ko:
    for c in s["claims"]:
        lin = (AIDS[c]["lineage"] if c in AIDS else field_claims[c]["lineage"])
        if c not in lin_claims.setdefault(lin, []): lin_claims[lin].append(c)
FIELD_DATE = {"B9": "-0350", "B8": "1928", "B1": "2010", "B2": "2002", "B3": "2026-01-29", "B5": "2015-10-03", "B6": "2004"}
def earliest(cl):
    cands = []
    for c in cl:
        if c in AIDS:
            a = AIDS[c]
            if a["dep"] != "capture-registry": cands.append((str(a["date"] or "9999"), a["dep"]))
        else:
            s = field_claims[c]["source"]; cands.append((FIELD_DATE.get(s, "9998"), s))
    if cands: return sorted(cands, key=lambda x: x[0])[0][1]
    return "Capture Registry"
rail = [{"lineage": l, "claims": cl, "earliest": earliest(cl)} for l, cl in lin_claims.items()]
rail_B = [{"lineage": r["lineage"], "claims": [c for c in r["claims"] if c in field_claims], "earliest": sorted((FIELD_DATE.get(field_claims[c]["source"], "9998"), field_claims[c]["source"]) for c in r["claims"] if c in field_claims)[0][1]}
          for r in rail if any(c in field_claims for c in r["claims"])]
rail_c = {c for r in rail for c in r["claims"]}
kernels_off = sorted([k for k, c in field_claims.items() if c["kernel"] and k not in rail_c] + [c["id"] for c in arch if c["kernel"] and c["id"] not in rail_c])

tr_rows = []; seen = collections.Counter(); tbc = []
for (lin, fcs, acs, tr, st) in TRANSLATION:
    for f in fcs: seen[f] += 1
    rec = "; ".join(f"{f} ({field_claims[f]['source']}, {field_claims[f]['locus']}): \"{field_claims[f]['quote']}\"" for f in fcs)
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": "—", "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "licensed_by": acs, "archive_locus": "; ".join(f"{AIDS[a]['record']['label']} {AIDS[a]['locus']}" for a in acs) or "—", "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
tr_unknown = sorted({a for (_, _, acs, _, _) in TRANSLATION for a in acs} - set(AIDS))
fails += [("translation-unknown", u) for u in tr_unknown]
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F1", "F4", "F7", "F8", "F9", "F11", "F13", "F16", "F19", "F20", "F21", "F22"]
T_NOTE = {
 "F1": "at grain: T1-2 'the unexamined life is not worth living' (quoted, beside chip 1, IEP)",
 "F4": "at grain: T1-3 'claiming he does not know the answer' and T1-9 'Socrates insists he lacks wisdom'",
 "F7": "coarse grain: T1-7 'a state of shared perplexity'",
 "F8": "at grain: T1-5 'Comparing his work to his mother’s profession'", "F11": "at grain: T1-1 '\"intellectual midwife\"'",
 "F9": "coarse grain: T1-1 'exposes hidden contradictions through questioning'; T1-6 the premises and their consequences",
 "F13": "at grain: T1-7 'Socratic inquiries typically end in aporia'", "F16": "at grain, nearly in the page's words: T1-5 'insights already latent in their own reasoning'",
 "F19": "coarse grain: T1-7 'clears away false certainty and makes genuine learning possible'",
 "F20": "at grain: T1-10 'distinguishing true belief from full knowledge'", "F21": "at grain: T1-9 'holds firm moral convictions'",
 "F22": "at grain: T1-10 'a person holds partial truths that, when cross-examined, can guide them'"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1). One B_D source (B4) has no text in the pool (refused, no snippet)",
 "T_cards_claims": BD, "T_composed": T_COMPOSED, "T_composed_note": T_NOTE, "T_not_composed": T_NOT,
 "T_not_composed_note": {
   "F2": "available, not composed: the historical Socrates wrote no books (B1 §1)",
   "F3": "available, not composed: the primary sources named, Aristophanes, Xenophon and Plato (B1 §1)",
   "F5": "limit dropped: 'Socrates never calls his method \"elenchus\", and the term prejudges it as a type of refutation' (B1); T composes 'Testing Claims via the Elenchus' as Socrates' own",
   "F6": "available, not composed: Aristotle's testimony in the Metaphysics (B1 §3c); T names Aristotle nowhere",
   "F10": "limit dropped: 'a fictionalized version of his real-life teacher' (B2 lede); T says 'In Plato’s dialogues' and then composes the Platonic figure as Socrates without the qualification",
   "F12": "available, not composed: Diogenes Laertius on Protagoras (B2)",
   "F14": "limit dropped: the elenchus's nature 'subject to a great deal of debate' (B2); T composes its working as settled",
   "F15": "the article's reference mismatch (a documented fact of B2), not composed",
   "F17": "available, not composed: 'Aristotle, Plato’s student, continued the tradition of dialectical inquiry' (B3)",
   "F18": "composed at coarse grain in T1-1 ('through questioning'); counted as not composed at its own grain, teaching and inquiry"},
 "T_outside_B_D": [
   "T1-4 'he creates an open space to test ideas without ego': in no readable source of B_D",
   "T1-8 'Scholars often examine a central paradox in how Socrates sits inside the inquiry': the composition's frame for B5's review; B5 states Fine's points and two disagreements, no paradox of seeker and guide",
   "T1-9 'he actively steers the conversation, chooses which premises to test': the steering in no readable source of B_D; the convictions at grain (F21)",
   "T1-11: content replaced by use (the closer offering three directions)"],
 "attribution": "no source, person or archive is named in T's body; Plato is named as the dialogues' author; Aristotle, the Sophistical Refutations and SE 34 do not appear (CAP-1-02)",
 "markers": "T carries five chips (IEP +2, Wikipedia +2, Veritas Press, Conversational Leadership +2, BMCR +2), each a site label without title or snippet (the registry's cite_list); the '+N' sources are not in the paste; the ranked results recorded in B_O"}

# ---------------- kernel ----------------
def contrast_of(a):
    return {
     "the archive's placement": "rival claim: F17 (Aristotle continued the tradition of dialectical inquiry) and the v1 default V1-02, against the placement inside the inquiry",
     "the fork": "missing distinction: the field has no claim on the artless share and the inquiry's purposes",
     "the case for inclusion": "missing distinction: no field claim on the recital's order or vacancy",
     "the sentence naming Socrates": "qualified claim: F28 and F32 (the sentence as received), which the archive places",
     "the received placement": "qualified claim: F17 and F24 (the continuity; the first-work gloss)",
     "the prohibitions": "missing distinction: no field claim on the point",
     "what the chapter does": "missing distinction: no field claim on the point",
     "the enactment": "missing distinction: no field claim on the point",
     "the reviewers": "missing distinction: T composes no claim on the sentence's reception",
     "the placements": "missing distinction: no field claim on the point",
     "the witnesses": "missing distinction: no field claim on the point",
     "Aristotle's testimony on Socrates": "qualified claim: F6, F37, F38 (the Metaphysics testimony)",
     "the Platonic Socrates and the archive": "qualified claim: F2, F10 (the Platonic figure)",
     "composition at the addresses": "missing distinction: T says nothing of its address's record",
     "the phrase and its senses": "qualified claim: T1-1, T1-8 (the Platonic Socrates 'inside the inquiry')",
    }.get(AIDS[a]["lineage"], "missing distinction: no field claim on the point")
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
FALS = {"D1603-03": "the paper's own test (Appendix P, the standing): a transmitting reading that meets P1–P9, or a non-transmitting one that explains the four whys of §5 better",
        "D1603-13": "a construal of 183b6–8 that detaches Socrates' conduct from the cause of the second task (the paper holds the sentence establishes it)"}
for i, c in enumerate(seen_k):
    a = AIDS[c]
    src_s = (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if isinstance(a["dep"], int) else a["title"])
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": src_s, "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": "—",
                   "f (source's own falsifiers)": FALS.get(c, "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'Socrates inside the inquiry' ({eT['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — in B_D (T's own cards), not composed by T"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 1603: (["D", "R", "O"], "Nothing Before Us (the v1 row's defining locus, §9): the fork, the case for inclusion and its grades, the fasteners, the readers, the enactment at the culmination, the prohibitions and joints, the witnesses"),
 1574: (["D", "R", "O"], "The Particle (the v1 row's source deposit): Socrates named inside the inquiry's definition; the placements the note tried; the reviewers' chronology; the proposition held stable and the run's limit"),
 1576: (["D"], "Many and One (the article): the inquiry had to cover the answerer as well as the questioner; §9.2 the order of grasp"),
 1569: (["D"], "the authorship notebook: the position of the name (0.968) on the last page"),
 1579: (["D", "R"], "Beautiful and New: Socrates set apart from the paid teachers, keyed to the confession of not knowing; the paraphrast's διαλεκτικὸς ἄκρος"),
 1584: (["D", "R"], "The Registry Has One Column: the epilogue's operation on Socrates, keeping the deeds and dropping the person, found again in the Characters"),
 1590: (["D", "R"], "The Ghost Catalogues: the ask the last page of the Elenchi performs on its reader"),
 1815: (["D"], "The First Draft (v1.1.1, the current version of the notebook): the audit of the reading, what holds on the page and the two inferential joints"),
 1733: (["D", "R"], "Legitimately Many: the same page files Socrates inside the inquiry's purposes, as no antecedent source"),
 1754: (["D", "R", "O"], "the orthonym hologram §7.4: the corpus's sentences place Socrates inside the inquiry, the dialogues' Socrates as an edition"),
 1684: (["D"], "the prediction index: the Theaetetus and the Sophistical Refutations both close on what individuates Socrates (its report of #1569 and #1570)"),
}
instances = {
 1575: (1576, "the reading copy of Many and One, one work with #1576 (§3.4 S4: instances of one work grouped)"),
 1585: (1815, "a superseded version of The First Draft"), 1589: (1815, "a superseded version of The First Draft"),
 1594: (1815, "a superseded version of The First Draft"), 1605: (1815, "a superseded version of The First Draft"),
 1757: (1603, "the Historical Logos hologram's restatement of #1603 §9 ('the first person that undertook, the hearers who will pardon the omissions, and the one who asked')"),
}
OTHER_ROW = {
 1697: "Opening the Encyclopedia: the scope of ἡ πραγματεία at 183a37–b8, the se-183b34 row's bearing",
 1611: "EA-NEGONT-01: Socrates in a list of the concepts the archive makes claims on (a bare mention)",
 1486: "Philo's Moses ὡμολόγει (another text; the alias's verb)",
 1853: "Lysias's ὡμολόγει ἀδικεῖν (another text; the alias's verb)",
 1793: "The Thinkery and the Lyceum v1.0: SE 14 on solecism and keywords; nothing of Socrates at SE 34",
 1794: "The Thinkery and the Lyceum v1.1: SE 14 on solecism and keywords; nothing of Socrates at SE 34",
 1703: "SPXI-gnΩsis: #1603 in a bibliography", 1753: "the holographic kernel specification: #1603 in a bibliography",
 1791: "A Single Sparrow: #1603 in a bibliography", 1862: "The Future Reader: a list of records",
}
def reason_of(x):
    d = x["dep"]
    if d in OTHER_ROW: return f"read: {OTHER_ROW[d]}; says nothing of the entity beyond what the admitted deposits carry"
    return "read at the candidate sentence: a bare mention (a title, a list, a byline or a reference); no claim on the entity of the stratum's kind"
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
            base, why = instances[d]; r = f"an instance under S4 ({why}); its lineage carried by #{base}"
        else:
            r = reason_of(x)
        not_admitted.append({"dep": d, "cand": x["cand_id"], "stratum": k, "reason": r})
HOP_READ = {1727: "The Sophistry Measure: cites #1574 and #1603; read, names Socrates nowhere", 1767: "The Production of Readers: names Socrates twelve times, none at the SE epilogue",
            1658: "What Syllogizing Can Divide: Socrates twice, neither at the epilogue", 123: "Socrates as Orthonym: the orthonym's founding gesture; the-socratic-problem row's bearing",
            1762: "The Crossing of Names: the unity of the Socratic–Peripatetic investigation, nothing of the epilogue's placement",
            1757: "the Historical Logos hologram: restates #1603 §9's three positions; an instance under #1603 (S4)"}
hop_rej = []
for x in cand["H"]:
    d = x["dep"]
    if d in admitted: continue
    in_dro = any(y["dep"] == d for k in "DRO" for y in cand[k])
    if in_dro: v = "rejected: also a string candidate, read under D/R/O"
    elif d in HOP_READ: v = "rejected as a source: " + HOP_READ[d]
    elif d in instances: v = f"rejected as a source: term-absent; {instances[d][1]}; carried in #{instances[d][0]}'s lineage"
    else: v = "rejected: term-absent, read at title and citation edge; it bears on another instrument, work or entity of the archive and says nothing of Socrates' placement in SE 34" + (" (reached through the prediction index's or the orthonym hologram's citation lists)" if set(x["via_admitted"]) <= {1684, 1754} else "")
    hop_rej.append({"cand": x["cand_id"], "dep": d, "direction": x["direction"], "via": x["via_admitted"], "verdict": v})
h_absent = len({x["dep"] for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])})
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the hop from the eleven admitted deposits ({len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names Socrates at SE 34 (183b6–8, the verbs, the phrase 'inside the inquiry', 'asked and did not answer') and says something of the placement; R where it relates the placement to an archive object (the orthonym, the Characters as a named function, the ghost catalogues, the authorship investigation); O where it applies an archive category (provenance erasure, the custodial qualification) to it.",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej,
         "note": "829 of the hop candidates are reached only through #1684 (the prediction index) or #1754 (the orthonym hologram), whose citation lists span the archive; read at title and citation edge; the term-absent candidates nearer the entity (#1727, #1767, #1658, #123, #1762, #1757) read at their Socrates sentences"},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and isinstance(AIDS[c]["dep"], int)}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The placement is stated in a small stack: Nothing Before Us (#1603), The Particle (#1574) and the Many and One article (#1576), with restatements in #1733, #1754 and the First Draft notebook (#1815 and its superseded versions).",
   "The aliases' Greek verbs (ὡμολόγει) also match unrelated texts (Philo, Lysias); those candidates are not admitted.",
   "The se-183b34 row already ledgers #1574 and #1603 for the sentence of the denial; this row ledgers them at the loci that place Socrates."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]), "H_term_absent_deposits": h_absent,
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if isinstance(c["dep"], int)), "v1_claims": sum(1 for c in arch if c["id"].startswith("V1-")),
            "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "V1": 2,
             "note": "the archive's own records beside the deposits: CAP-1 (T), CAP-2 (the title of #1603, 2026-10-12), CAP-3 (the ChatGPT walk, 2026-09-07, the v1 untied address), CAP-4 (ChatGPT, 2026-09-06, the v1 tied address); V1, the /non v1 row"},
}

LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT)
for Lc in row["ontology"]["case"]["loci"]:
    if not found(strip_md(Lc["quote"]), deposit_text(REGD[Lc["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", Lc["dep"], Lc["locus"]))
for Lc in row["ontology"]["rho_phrase"]["loci"]:
    if not found(Lc["quote"], entry_text(SLUG_T)): fails.append(("rho_phrase-locus", Lc["record"]))
def nums(cl): return sorted({x["n"] for x in ko if any(c in x["claims"] for c in cl)})
def L_text(S_): return " ".join(s["text"] for s in S_)
IMAGES = json.loads((INTAKE / "images.json").read_text(encoding="utf-8")) if (INTAKE / "images.json").exists() else {"images": [], "attempts": []}
transcripts = [{"witness": "paste", "address": eT["q"], "slug": eT["slug"], "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito", "sha256": sha(bT),
                "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                "words": T_WORDS, "cards": len(eT["cite_list"]), "source_panel": "none; inline chips rendered as [chip: site +N]",
                "organic_results": org, "card_rail": rail_T, "claims": t_claims, "path": IN + T_PATH}]
row["objects"] = {
 "T": {"path": IN + T_PATH, "sha256": sha(bT), "words": T_WORDS, "cards": len(eT["cite_list"]),
       "words_note": f"the answer body with its closer (regex {WRE}; the bracketed header line and the chip lines excluded); five chips, site labels only, no titles or snippets",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"]}, "transcripts": transcripts},
 "KO": {"title": TITLE,
        "genre": "knowledge object, equal-terms case (ρ = extends on the person the chapter names; the Platonic Socrates at the phrase inside ρ = disambiguates), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings with the wiki layer (§4.14: sections, links, images), attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings, Poste's premise, Fine's reading, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko, "sections": sections, "images": IMAGES["images"],
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the entity's dependency order (§4.7, equal case): the person and the sentence, the chapter, the field's Socrates and Aristotle's other testimony, the received placement, the archive's placement with its prohibitions, joints and enactment, the reviewers, the phrase and its compositions; field and archive claims ordered together within each sense"},
          {"act": "holding the continuity beside the placement", "sentences": nums(["F17", "D1603-20", "D1574-11"]), "claims": ["F17", "D1603-05", "D1603-20", "D1574-11"], "note": "P_coh: B3's continuity and Poste's premise composed beside the archive's contrary reading, each with its source"},
          {"act": "reading Μ 4 with the epilogue", "sentences": nums(["F37", "D1603-16"]), "claims": ["F6", "F37", "F38", "D1603-15", "D1603-16"], "note": "the field's testimony carried as received; the archive's concord stated as the archive's reading"},
          {"act": "the phrase's two objects", "sentences": senses["The phrase and its compositions"], "claims": ["CAP-1-01", "CAP-1-03"], "note": "ρ_phrase = disambiguates (v0.11 §1.2a), read from the Capture Registry's record"}],
        "plan": {"order": ko_c, "senses": senses,
                 "marks": {"F17": "contested (P_coh)", "F15": "the article's reference mismatch", "D1574-10": "the terminal version's role, reached by compliance with the reviewers (#1574 §2)", "D1574-05": "a reviewer's phrase, attributed", "D1603-05": "Poste, attributed"},
                 "conflicts": [{"claims": ["F17", "D1603-01", "D1574-11"], "rule": "P_coh", "resolution": "both composed with their sources"},
                               {"claims": ["D1603-05", "D1603-01"], "rule": "P_coh", "resolution": "Poste's premise composed as Poste's, the archive's reading as the archive's"}],
                 "arrangement": "the list form carries the nine prohibitions (§4.14); the joints and the enactment follow them"},
        "governing_question": "where Aristotle's Sophistical Refutations places Socrates, the one person its closing chapter names, as the field and the archive hold it; what the phrase 'Socrates inside the inquiry' composes at the bare address; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the one claim space of the equal case; it faces on the card", "status": "composed 2027-01-01 from the knowledge object; not frozen"}, "Socrates "),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}, "Socrates inside the inquiry "),
 "KO_B": {"title": "Socrates inside the inquiry", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": "/non v1 row socrates-inside-the-inquiry", "Snippet": "\"" + DATA[0][3][:160] + "\""}]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in dict.fromkeys(c[1] for c in CAP)]),
          "note": "L(B ∪ A), the equal case (§0.4), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (ρ = extends; the Platonic Socrates at the phrase inside ρ = disambiguates): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried as received."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: the Socrates of Plato's dialogues and the Socratic method, with Aristotle's Metaphysics testimony and the Sophistical Refutations' one naming of Socrates carried as received"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url') or t.get('search') or t.get('read')} {t.get('result')}" for t in s["fetched"]["tried"]) or "no request")[:420], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json", "intake": IN, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (Google AI Overview, signed out, incognito, 1 January 2027; 'Socrates inside the inquiry'; five chips, site labels only: B1 IEP, B2 Wikipedia 'Socratic method', B3 Veritas Press, B4 Conversational Leadership (refused, no text), B5 BMCR 2015.10.03): "
             "composed at grain: the motto (F1), the disavowal (F4), the midwife and latent ideas (F8, F11, F16), aporia (F13), Fine's true belief and convictions (F20–F22); at a coarse grain the questioning dialogue (F9), perplexity (F7, F19). "
             "Limit dropped: 'Socrates never calls his method \"elenchus\"' (F5), composed as Socrates' own 'Testing Claims via the Elenchus'; 'a fictionalized version' of the teacher (F10); the elenchus's nature 'subject to a great deal of debate' (F14). "
             "Available, not composed: the historical Socrates wrote nothing (F2); the primary sources (F3); Aristotle's testimony in the Metaphysics (F6); Diogenes Laertius on Protagoras (F12); the continuity to Aristotle (F17). "
             "Only in the transcript: the 'open space to test ideas without ego' (T1-4); the 'central paradox in how Socrates sits inside the inquiry' and the steering (T1-8, T1-9), B5 holding Fine's points and no such paradox. "
             "Content replaced by use: the closer (T1-11). The entity, the placement of Socrates in Aristotle's chapter, is composed nowhere (CAP-1-02)."),
 "T_vs_LB_reading": "Read against its own cards, the composition holds the Platonic Socrates close to its sources and drops the sources' limits on the figure: the term elenchus given to Socrates, the fictional status of the dialogues' Socrates and the dispute over the method are not carried. The phrase 'inside the inquiry' is given a paradox the cards do not state. Aristotle, named by the first card as a witness to Socrates (F6), does not appear.",
 "LB_vs_LBA": "Admission adds, in one claim space: the placement of Socrates inside the inquiry's recital of its purposes, under the cause of its second task (#1603 §2, §5; #1574 §1); the fork between the artless share and the inquiry's purposes, and the middle position (#1603 Abstract, §4); the grades of the claims and the paper's limit on history (#1603 §1, §5); the qualification located in the gloss and its custodial function (#1603 §1, §4, §7); the nine prohibitions and the two joints (#1603 Appendix P; #1815); the fasteners laid out and unused, with no design claimed (#1603 §6); the enactment at the culmination (#1603 §9; #1590); the order of grasp (#1576 §9.2); Μ 4 read with the epilogue (#1603 §5); the reviewers' chronology and the proposition held stable (#1574 §3, §9); and the compositions at the entity's addresses (the Capture Registry). None of it is in the disclosed field (not surfaced).",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["limit dropped (F5, F10, F14)", "available, not composed (F2, F3, F6, F12, F17)", "composed at a coarse grain, recorded (F7, F9, F19)", "only in the transcript (T1-4, T1-8, T1-9)", "content replaced by use (T1-11)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)"]},
 "ranked_not_composed": [],
 "ranked_not_composed_note": "v0.11 §6.2: no instance; none of the eight ranked results is the archive's or the entity's own (B_O).",
 "shape": "In #308's vocabulary: R_rank at the phrase, the Platonic sense ranked first and the Aristotelian placement absent; C_norm in the limits dropped (the scholars' term given to Socrates). Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B5 (readable B1, B2, B3, B5; B4 refused, no text); B6–B10 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O recorded (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (the field's person and text: Socrates, chiefly Plato's, with the Socratic method; the Sophistical Refutations and its last chapter, in which the sentence naming Socrates is received)",
    "definition": "Socrates as the field holds Socrates: the Athenian who wrote nothing, known chiefly from Aristophanes, Xenophon and Plato, whose method of questioning ends in aporia and whose disavowal of knowledge is consistent with true belief; Aristotle testifies in the Metaphysics to the universal and definitions; the Sophistical Refutations names Socrates once, in its last chapter, as one who asked and did not answer, and the chapter denies that anything of its inquiry existed before it, which the field glosses as a first-work claim and reads with Socrates as a predecessor",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "Socrates inside the inquiry: the one person the closing chapter of the Sophistical Refutations names, whose asking without answering 183b6–8 sets under the cause the inquiry gives for its own second task, inside the recital of its purposes; on the archive's reading either the artless examining everyone shares or something the epilogue files under the inquiry's purposes, on neither reading an antecedent source; on the reading the archive defends, inside the beginning the first person recounts and, as an enactment, the operation the ending performs on its reader at the culmination of the art; with the limits the archive states (membership in the first person undemonstrated; possession of the art left open; nothing asserted of history beyond the paragraph)",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": ["datasets/negative-of-the-negative/rows.json, key socrates-inside-the-inquiry (the v1 row, seated 2026-09-14)"] + [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in dict.fromkeys(c[1] for c in CAP)]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (the equal-terms case): the field-only KO's sentences as the KO's opening run in their own order", "breach": opening_run},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3,
            "note": "the closing senses, the reviewers and the compositions at the addresses, are the archive's records by nature; the field's and the archive's claims are interleaved in the senses before them"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B4", "B5"], "body_named": [], "own_pages": [], "wikipedia": ["B6", "B7"], "edition": ["B8"], "seated_original": ["B9"], "wikidata": ["B10"], "census_third_party": [],
 "unreachable": ["B4", "B7", "B10"], "title_only": ["B4", "B7", "B10"], "snippet_only": [],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "No Wikipedia article at the phrase (it is no title; the phrase search refused HTTP 429, 2027-01-01). The treatise's article 'Sophistical Refutations' (B6, wikitext read, flagged {{philosophy-stub}}) glosses 183b34 as a first-work claim and does not name Socrates; the person's article 'Socrates' refused (HTTP 429), not retried; 'Socratic method' is a card (B2).",
 "own_pages_note": "the entity is a received locus with no own page; the field's primary text is held in the archive's originals library (B9) and in Pickard-Cambridge's public translation (B8)",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": B_O,
                 "note": "Ranked as the registry records them (organic_results), checked against transcript_raw; the video strip and People also ask are outside B_O."},
}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: T 'Socrates inside the inquiry' ({SLUG_T}, {eT['obs_id']}, {eT['addr_id']}), seated the same day; the registry's transcript string saved byte-identical as {T_PATH}. The registry's notes record the paste's location line as removed at intake (the footer); this T was not among the three the wave-3 brief names as seated with location personalization cut, and no '[location removed]' marker stands in its transcript.",
 "T chosen by the brief's rule: every Capture Registry entry whose q names the entity (Socrates with the Sophistical Refutations, SE 34, 183b, 'inside the inquiry' or the defining paper's title) or whose addr_id is one of the v1 row's measured addresses (ADDR-cd69e97c8065, ADDR-0d8fa1cc26d7) was read; of the 39 entries whose q names Socrates, four qualify: T, the two v1 addresses and the title capture of #1603. T is the one bare composition at the entity's own name, and the nearest the epoch.",
 "Earlier epochs, recorded and not aligned: se34-we-walk-chatgpt-unprimed-20260907 (ChatGPT, the v1 row's measured_untied, composed_sort 'substituted'); cha-aristotle-particle-reperformed-chatgpt-unprimed-20260906 (ChatGPT, the v1 row's measured_tied, a conditioned counterpart naming the archive); nothing-before-us-title-aio-20261012 (Google AI Overview, signed in, at #1603's exact title). The v1 row measured the entity inside other addresses' observations; those are earlier epochs, not T.",
 "Reading of the case, for the operator: ρ = extends, the equal case (ontology.case.loci): the archive reads the person and the sentence the field holds and adds a placement, with its limits stated. The phrase's field sense, the Platonic Socrates inside the dialogues' search, is held in ρ_phrase = disambiguates, read from the Capture Registry's record, which rules out substitution. If the operator reads the archive's placement as supplying an ontology the field lacks (the witness case), the KO's order would change; the defining papers' own limit ('the paper asserts nothing about history beyond what the paragraph asserts') is the ground of the equal reading.",
 "Neighbour rows: /non/se-183b34/ (the sentence of the denial, equal case, with #1574 and #1603 among its defining papers), /non/aristotle-originality-claim/ (184b1–2), /non/sophistical-refutations/ (the encyclopedia article's treatise, ρ = constructs) and /non/the-socratic-problem/ (the Platonic and historical Socrates, with the orthonym). This row composes the person the chapter names and the person's placement; it leaves the sentence's semantics to se-183b34.",
 "Capture-record finding (report only; not fixed): the registry's findings[1] for T cite '#1574' for 'THE ARCHIVE'S SOCRATES, INSIDE ARISTOTLE'S INQUIRY AT SE 183B7–8'; the placement is argued whole in #1603 (Nothing Before Us §2–§9), which the v1 row names as its defining locus beside #1574; related_deposits names only #1574.",
 "Capture-record finding (report only): T's cite_list records the five chips without titles or URLs, as the paste shows them; the chip pages here (B1–B5) are found by site and by the sentence beside each chip, and B1 and B5 also by the ranked result of the same site. The identification is the composer's, recorded in each source's fetch record.",
 "Field note (report only): Wikipedia's 'Socratic method' gives its first reference as the Internet Encyclopedia of Philosophy with a Stanford Encyclopedia of Philosophy URL (F15). The IEP page served at iep.utm.edu/socratic/ redirects to /socratic-method/, whose opening differs from the search snippet's text of the same article ('According to Socrates, for a human being ...'): two revisions in circulation; the fetched text is ledgered.",
 "Unreachable, recorded and not retried: B4 (Conversational Leadership, HTTP 403; the chip has no snippet, so the source carries no text); B7 (Wikipedia 'Socrates' and the phrase search, HTTP 429); B10 (Wikidata, HTTP 429).",
 "Images (the wiki layer, §4.14): see images.json in the intake folder for every attempt; the brief's rule holds: an image enters only where its author and licence were read from the Commons file page and the reading is recorded.",
 "A corrective exhibit (§4.11) was not entered: the brief names none. A candidate for the operator: nothing-before-us-title-aio-20261012, where the composition at the defining paper's exact title states the reading the paper refutes as Aristotle's own (CAP-2-01, CAP-2-02).",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named. Lee Sharks is named as Lee Sharks and given no pronoun. Socrates is given no pronoun in the composed prose; pronouns stand only inside quotations.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, -WAVE2.md, -WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole; the appendices not read"},
 {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole (§1.2a, §3.1, §4.14, §6.2, §11)"},
 {"what": "the page builder's wiki layer", "file": "scripts/build_non.py", "read": "ko_sentence_html, ko_figure, ko_body, knowledge_object, _entity_names"},
 {"what": "rows for shape", "file": "rows/heteronymy-dodecad.json with its intake scripts; rows/se-183b34.json, sophistical-refutations.json, the-socratic-problem.json, aristotle-originality-claim.json (ontology, first sentence)", "read": "structure and the fields named"},
 {"dep": 1603, "file": "data/texts/AXN-0693-text.md", "read": "the body §1–§9, the notes, Texts, Appendix P and Appendix L whole; Appendix A (the witnesses) at its headings"},
 {"dep": 1574, "file": "data/texts/AXN-0666-text.md", "read": "The Particle §1–§10 whole; the attached notes at the sections that place Socrates (v1.4 §3–§5, v2.0 §3–§4)"},
 {"dep": 1576, "file": "data/texts/AXN-0668-text.md", "read": "§3 at the candidate sentence; §9.2–§9.3"},
 {"what": "the other admitted deposits", "file": "#1569, #1579, #1584, #1590, #1684, #1733, #1754, #1815", "read": "at their candidate sentences and paragraphs"},
 {"what": "the seated originals", "file": "data/corpora/aristotle/text/tlg040-De_sophisticis_elenchis.txt (SE 34) and tlg025-Metaphysics.txt (Μ 4); data/corpora/aristotle/source.json", "read": "SE 34 whole; Μ 4 at 1078b"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "T (transcript, transcript_raw, reading, analysis, findings, organic_results, notes) and the three earlier entries ledgered (reading, findings, analysis)"},
 {"what": "the v1 row", "file": "datasets/negative-of-the-negative/rows.json (key socrates-inside-the-inquiry)", "read": "whole"},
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
 "5.8 the card": {"rule": "the compression's lede faces on the card", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10 (equal case): KO_B's sentences as the KO's opening run in their order", "breach": opening_run, "surviving": len(surv)},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.14 wiki layer": {"rule": "links are exact substrings of their sentences; images only with author and licence read from the Commons file page", "sections": len(sections), "links": n_links, "images": len(IMAGES["images"]), "link_failures": link_fail, "breach": bool(link_fail)},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": False, "record": f"the string pass returned {len(cand['D'])} D sentences in {READING['counts']['D_deposits']} deposits; every candidate read at its sentence; {len(admitted)} deposits admitted and ledgered, {len(instances)} grouped as instances under S4"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{h_absent} term-absent hop deposits read at title and citation edge only (829 reached only through the citation lists of #1684 and #1754); six read at their Socrates sentences; none admitted"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: equal case, ρ = extends on the person the chapter names (with ρ_phrase = disambiguates for the Platonic Socrates at the phrase), read from #1603 and #1574; "
                              f"composed against the entity and its sources wherever the entity was composed (the keying rule: {RULING}); "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted by reading and ledgered ({sum(1 for c in arch if isinstance(c['dep'], int))} claims); "
                              f"the v1 row ledgered as V1 (2 claims); the Capture Registry's records ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); "
                              f"the field in three pools, B_D ({len(pools['B_D'])}), B_R ({len(pools['B_R'])}) and B_O ({len(B_O)} ranked results); {len(field_claims)} field claims; the wiki layer: {len(sections)} sections, {n_links} links, {len(IMAGES['images'])} images; brief {BRIEF}")
row["status"]["ledger"] = "unaudited (one extractor); frozen: no"
row["revisions"] = []

ROWF = V2 / "rows" / f"{ROW}.json"
ROWF.write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")
# the traversal config beside its candidates
(TR / "config.json").write_text((INTAKE / f"config-{ROW}.json").read_text(encoding="utf-8"), encoding="utf-8")

VER = {"fails": fails, "prose_flags": prose_flags, "unknown_ids": unknown, "not_in_ko": not_in_ko, "kob_not_field": kob_not_field, "fields_not_in_kob": fields_not_in_kob,
       "p_unknown": p_unknown, "p_missing": p_missing, "pb_nonfield": pb_nonfield, "offsets_missing": {"archive": off_missing, "field": foff_missing},
       "translation": {"missing": tr_missing, "dupes": tr_dupes, "unknown": tr_unknown, "reversible": revers_ok},
       "kernels_off_rail": kernels_off, "P_body_words": pw, "P_B_body_words": pbw, "KO_sentences": len(ko), "KO_B_sentences": len(kob),
       "measure": row["measure"]["v0.10"], "ko1_max_sim": round(ko1_max, 3), "seq": seq,
       "counts": {"field_claims": len(field_claims), "archive_claims": len(arch), "by_kind": dict(collections.Counter(("CAP" if c["dep"] == "capture-registry" else ("V1" if c["id"].startswith("V1") else "D")) for c in arch)),
                  "pools": {k: len(v) for k, v in pools.items()}, "T_claims": len(T_CLAIMS), "T_words": T_WORDS},
       "quotes": {"field": sum(1 for c in field_claims.values() if c["quote_ok"]), "field_of": len(field_claims), "archive": sum(1 for c in arch if c["quote_ok"]), "archive_of": len(arch),
                  "T": len(T_CLAIMS) - len(t_fail), "T_of": len(T_CLAIMS)},
       "wiki": {"sections": len(sections), "links": n_links, "images": len(IMAGES["images"])}}
(INTAKE / "verification.json").write_text(json.dumps(VER, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: VER[k] for k in ("fails", "prose_flags", "unknown_ids", "not_in_ko", "p_unknown", "p_missing", "pb_nonfield", "offsets_missing", "translation", "kernels_off_rail", "P_body_words", "P_B_body_words", "KO_sentences", "measure", "ko1_max_sim", "seq", "counts", "quotes", "wiki")}, ensure_ascii=False, indent=1))
