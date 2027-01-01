"""Build the /non row heteronymy-dodecad (2027-01-01) from claims.py, compose.py and frame.py: T1 and T2's files, the two
ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Written on the pattern of intake/operational-semiotics-20270101/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING, BRIEF

ROW = "heteronymy-dodecad"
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

eT = entry(SLUG_T); eT2 = entry(SLUG_T2)

# ---------------- T1, T2: the registry's transcript strings, byte for byte ----------------
TS = []
for i, e in ((1, eT), (2, eT2)):
    b = e["transcript"].encode("utf-8")
    (INTAKE / f"T{i}-{e['slug']}.txt").write_bytes(b)
    body = "\n".join(l for l in e["transcript"].split("\n", 1)[1].split("\n") if not l.startswith("[chip:"))
    TS.append({"i": i, "e": e, "sha": sha(b), "words": wc(body)})
T_ALL = eT["transcript"] + "\n" + eT2["transcript"]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_ALL)]
t_claims = {1: [f"{tid} {k}: '{q}' ({c})" for (tid, k, q, c) in T_CLAIMS if tid.startswith("T1")],
            2: [f"{tid} {k}: '{q}' ({c})" for (tid, k, q, c) in T_CLAIMS if tid.startswith("T2")]}
CHIPS = {1: {1: "B1", 2: "B2", 3: "B3"}, 2: {1: "B4"}}
def rail_of(i, e):
    return [{"n": c["n"], "site": c["site"], "title": c["title"], "snip": c["snip"], "rel": c.get("rel"), "note": c.get("note"),
             "field_source": CHIPS[i][c["n"]]} for c in e["cite_list"]]

# the ranked results as the pages show them (transcript_raw), beside the registry's organic_results
RANKED = {
 1: [("Wiktionary, the free dictionary", "heteronymy", "B3"), ("WordReference Forums", "heteronymy", "B1"), ("Wikipedia", "Heteronym (linguistics)", "B2"),
     ("YouTube · Emma Saying", "How To Say Heteronymy", None), ("The University of Chicago Press: Journals", "Naming: Heteronymy and the Imaginary Artists of George Herms | American Art", None),
     ("WordHippo", "What is the plural of heteronymy?", None), ("John Benjamins Publishing Company", "Heteronymy in International English", None),
     ("IMDb", "Heteronymy (Short 2019)", None), ("Durham Research Online (DRO)", "The Joyous Excess of Eugenio Montejo's Heteronymy", None)],
 2: [("Wiktionary, the free dictionary", "dodecad", "B4"), ("Reddit · r/23andme", "I uploaded my 23andme database to GEDmatch and used the Dodecad which ...", "B6"),
     ("Discover Magazine", "The Dodecad ancestry project", None), ("DNA Genics", "Dodecad World 9 - Admixture Calculator", None),
     ("Eupedia", "K12 - Dodecad project : highest percentage for each admixture | Page 4", None), ("Cosmic Core", "Article 64: Number - The Hexad - Part 4 - The Dodecad (12)", None),
     ("Genoplot", "Dodecad K12b by DODECAD", None), ("Dodecad Ancestry Project", "Introducing the Dodecad ancestry project", "B12")],
}
for i, e in ((1, eT), (2, eT2)):
    for (site, title, _) in RANKED[i]:
        if not found(title, e["transcript_raw"]): fails.append(("ranked", i, title))
B_O = []
for i in (1, 2):
    for k, (site, title, is_) in enumerate(RANKED[i]):
        B_O.append({"id": f"O{i}-{k+1}", "n": f"T{i}·{k+1}", "transcript": f"T{i}", "position": k + 1, "site": site, "title": title,
                    "is": is_ or "a ranked page of the homonyms or of the word; not the entity", "archive_or_own_site": False,
                    "fetched": ({"B1": "URL not found; snippet stands", "B2": "fetched as B2", "B3": "refused (429); snippet stands", "B4": "fetched as B4",
                                 "B6": "URL not found; snippet stands", "B12": "fetched as B12 (the homonym's own page, B_R)"}.get(is_) if is_ else None)})

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
org = {"T1": eT["organic_results"], "T2": eT2["organic_results"]}
def snippet(s):
    sp = src[s][9]
    if not sp: return None
    t, n = sp
    if t == "T2raw":
        raw = eT2["transcript_raw"]; a = raw.find("Reddit · r/23andme"); return raw[a:raw.find("More results from Reddit", a)].strip()
    o = org[t][n - 1]; return o["title"] + "\n" + o["snip"]
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role, sp) in SOURCES:
    fl = {f: {"path": IN + "sources/" + f, "sha256": sha((INTAKE / "sources" / f).read_bytes())} for f in files}
    tried = []
    for fid in fids:
        r = FR[fid]
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"], "raw_sha256": r["raw_sha256"], "bytes": r["bytes"],
                      "result": ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 else
                                 ("HTTP 404: no article at the title (recorded as the article's absence, §3.1(a))" if r["http"] == 404 else
                                  f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route"))})
    if sid in ("B1", "B6"):
        tried.insert(0, {"search": ("WebSearch, two queries (by the snippet's words; 'heteronymy site:forum.wordreference.com'), 2027-01-01" if sid == "B1" else "WebSearch by the thread's title, 2027-01-01"),
                         "result": "the page's URL not found; not fetched"})
    surfaced = []
    if pool == "B_D":
        t = "T2" if sid in ("B4", "B5", "B6") else "T1"
        surfaced = [{"slug": SLUG_T2 if t == "T2" else SLUG_T, "as": {"B1": "chip 1 (and the closing chip), ranked 2", "B2": "chip 2, body-named, ranked 3", "B3": "chip 3, ranked 1",
                                                                       "B4": "chip 1 (twice), body-named, ranked 1", "B5": "body-named", "B6": "body-named, ranked 2"}[sid]}]
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl, "fetched": {"tried": tried},
           "title_only": title_only, "url": (FR[fids[-1]]["url"] if fids else None), "surfaced_by_T": surfaced,
           "names_operator": ("yes (Lee Sharks, as the human bearer)" if sid in ("B10", "B11") else ("yes (Dienekes' Anthropology Blog)" if sid == "B12" else ("no" if (files or sp) else "unread"))),
           "names_archive": ("yes (the archive's own surface)" if sid in ("B10", "B11") else ("no" if (files or sp) else "unread"))}
    if sp: ent["snippet"] = snippet(sid)
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    hay = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5]) if S[5] else snippet(s)
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod, "kind": kind,
                         "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "offsets": {"chars": offsets(q, hay), "unit": "Unicode code points, [start, end) in the saved text (or the snippet)"},
                         "checked_against": (f"saved text of {s} under {IN}sources/ (whitespace-normalised)" if S[5] else "the ranked result's title and snippet as the registry (or, for B6, the pasted page) records them")}
field_claims["F16"]["marks"] = ["'hetronym' as the article spells it (sic)"]
field_claims["F17"]["marks"] = field_claims["F16"]["marks"]
field_claims["F1"]["marks"] = ["a truncated snippet; the forum thread of 2009 unread"]
field_claims["F29"]["marks"] = ["the page's count (twenty-six); the dataset's README counts twenty-eight since 2026-10-20 (HET-01)"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [o["id"] for o in B_O]}
FIELD_LEDGER = {
 "row": ROW, "address": "heteronymy", "addresses": ["heteronymy", "the Dodecad"], "extracted": "2027-01-01", "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T1's three chips (B1 WordReference, URL not found, snippet; B2 Wikipedia 'Heteronym (linguistics)', wikitext read; B3 Wiktionary 'heteronymy', refused 429, snippet) and T2's chip and body-named sources (B4 Wiktionary 'dodecad', wikitext read; B5 DNA Genics 'Dodecad V3', read; B6 the r/23andme thread, URL not found, snippet). B_R: Wikipedia 'Heteronym (literature)' (B7), Wikipedia's absence at 'Dodecad' and its refused searches (B8), Wikidata refused (B9), the entity's own dataset page (B10) and first /who/ surface (B11), and the homonym's own page, the Dodecad Ancestry Project's first post (B12). B_O: the ranked results beneath T1 (nine) and T2 (eight), as the pages show them; none is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): the linguistic heteronym; heteronymy in lexical semantics; the literary heteronym; Pessoa's heteronyms; other heteronymic systems; the word dodecad; the Dodecad Ancestry Project; the Dodecad and its outside; the record of the positions; the orthonymic relation and its markers. B10 and datasets/heteronyms/, B11 and #1446 are one work each.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools, "pool_ranked": B_O,
 "registry_organic_results": {"T1": org["T1"], "T2": org["T2"]}}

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
                 "quote_check": "within the deposit text (or the attached file named) as loaded (whitespace-normalised; markdown emphasis stripped)",
                 "offsets": {"file": f, "chars": offsets(q, raw), "unit": "Unicode code points, [start, end) in the raw file, one pair per quoted part"}})
for (hid, f, locus, q, claim, kind, mod, kern, lin, date, label) in DATA:
    raw = (ROOT / f).read_text(encoding="utf-8")
    ok = found(q, raw)
    if not ok: fails.append(("data", hid))
    url = ("https://www.alexanarch.org/datasets/heteronyms/" if f.startswith("datasets/heteronyms") else "https://www.alexanarch.org/datasets/negative-of-the-negative/rows.json")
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
for tag, S_ in (("KO", ko), ("KO_B", kob)):
    for s in S_:
        u = unquoted(s["text"])
        for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b|\bhim\b|\bhers\b"):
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
pb_ids = set(P_B["lede"][1]) | {c for (_, _, it) in P_B["sections"] for (_, _, cl) in it for c in cl}
pb_nonfield = sorted(pb_ids - set(field_claims))
prose_flags += [("P", l, pat) for (_, _, it) in P["sections"] for (l, t, _) in it for pat in (r"\brather than\b", r"\binstead of\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b") if re.search(pat, unquoted(t), re.I)]
def mkP(p, extra):
    return {"title": "Heteronymy (the archive's practice)", **extra, "lede": {"text": "Heteronymy " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

lin_claims = collections.OrderedDict()
for s in ko:
    for c in s["claims"]:
        lin = (AIDS[c]["lineage"] if c in AIDS else field_claims[c]["lineage"])
        if c not in lin_claims.setdefault(lin, []): lin_claims[lin].append(c)
FIELD_DATE = {"B7": "2002", "B12": "2010-10-24", "B1": "2009-04-16", "B2": "2021", "B5": "2027-01-01", "B10": "2026-07-03", "B11": "2026-08-09"}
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
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T1, T2 against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F1", "F2", "F3", "F4", "F37", "F7", "F8", "F9", "F12", "F13", "F14"]
T_NOTE = {
 "F1": "coarse grain: T1-5 'contrasting terms within a system' and T1-7 '(often heteronomy)' beside the chip whose ranked snippet holds 'incompatibility or heteronomy'",
 "F2": "at grain: T1-1 'words that share the same spelling but have different pronunciations and meanings'",
 "F3": "at grain: T1-3 'heteronyms are homographs that aren't homophones'",
 "F4": "at grain: T1 'Stress shifts (noun vs. verb)' and 'Different vowel/consonant sounds', with its own examples (record, address, desert; close, tear, bow)",
 "F37": "at grain: T1-4 'It shows up in non-alphabetic scripts too' (Chinese 行; unvocalized Arabic)",
 "F7": "coarse grain: T1-1 'the linguistic phenomenon of heteronyms'; the entry's definition of heteronymy as a condition not stated",
 "F8": "at grain: T2-5 'simply a set of 12'", "F9": "at grain: T2-5 'formed from dodec- plus -ad'",
 "F12": "at grain: T2-3 'Uses 13 global modern components', with the components named",
 "F13": "at grain, nearly in the page's words: T2-4 'statistical estimates tied to reference clusters, not literal identity labels'",
 "F14": "coarse grain: T2 'commenters had mixed opinions on which regions GEDmatch's Dodecad models suit best'"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T1 or T2 states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1). Two B_D sources stand by their ranked snippets only (B1, B6) and one by its snippet after refusal (B3)",
 "T_cards_claims": BD, "T_composed": T_COMPOSED, "T_composed_note": T_NOTE, "T_not_composed": T_NOT,
 "T_not_composed_note": {"F5": "available, not composed: 'Most heteronyms are doubles' (B2 Types)", "F6": "limit dropped: B2's own flag, 'more citations needed'",
                         "F10": "available, not composed: the Sethian dodecad of twelve paired powers, in B4's quotations (and the first ranked snippet under T2); the registry records 'THE GNOSTIC TWELVE IN THE RESULTS' (CAP-2-01)",
                         "F11": "available, not composed: the Platonist dodecad of the twelve gods, in B4's quotations"},
 "T_outside_B_D": [
   "T1-2 'dialect relationships' and T1-7, sociolinguistic heteronomy: in no source of B",
   "T1-6, the literary sense 'most famously associated with Fernando Pessoa': in no readable source of B_D (B3, its chip, refused; its snippet does not hold it); in B_R (B7)",
   "T1-1 and T2-1, the ranking 'most commonly refers to': the composition's own",
   "T2-2, 'Originating from the Dodecad Ancestry Project': in B_R (B12) and in the ranked results (B_O), in no readable source of B_D",
   "T1-8 and T2-6: content replaced by use (the closers)"],
 "attribution": "Pessoa is named in T1-6 as the sense's author; no source, person or archive is named for the archive's practice, which neither transcript composes (CAP-1-02, CAP-2-02)",
 "markers": "T1 carries three chips (WordReference ×2, Wikipedia, Wiktionary), T2 one (Wiktionary ×2), each a site label without title or snippet (the registry's cite_list); the ranked results recorded in B_O"}

# ---------------- kernel ----------------
def contrast_of(a):
    return {
     "the Dodecad and its outside": "rival claim: T2-1 (the Dodecad 'most commonly' an ancestry calculator), against D994-01 (the archive's twelve positions)",
     "function and position": "qualified claim: T1-6 (the literary sense, Pessoa's alone), which the archive's definitions qualify for its own practice",
     "Lee Sharks, the bearing position": "missing distinction: T names no bearing position",
     "the record of the positions": "missing distinction: no claim of T on the point",
     "beyond the twelve": "missing distinction: no claim of T on the point",
     "the orthonymic relation and its markers": "missing distinction: T composes no relation and no markers",
     "ethics and disclosure": "missing distinction: no claim of T on the point",
     "emergence": "missing distinction: no claim of T on the point",
     "the Pessoa lineage": "qualified claim: T1-6 ('most famously associated with Fernando Pessoa'), with the archive's extension absent (CAP-1-03)",
     "the archive's revisions of its count": "missing distinction: no claim of T on the point",
     "composition at the addresses": "missing distinction: T says nothing of its address's record",
     "the neighbourhood under the names": "qualified claim: T1-1 and T2-1 (the homonyms as first senses)",
    }.get(AIDS[a]["lineage"], "missing distinction: no field claim on the point")
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    src_s = (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if isinstance(a["dep"], int) else a["title"])
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": src_s, "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": "—",
                   "f (source's own falsifiers)": "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)",
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'heteronymy' ({eT['addr_id']}) or 'the Dodecad' ({eT2['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — in B_D (T's own cards), not composed by T"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 17: (["D", "R"], "Structural Distinction Protocol (February 2026): the registry as a dodecad of personas; Lee Sharks at position 1; Feist as LOGOS outside; three architectures not nested"),
 79: (["D"], "EA-HET-01: the heteronym as structure-function; markers verify deposit and not function; the rule of functional heteronymy"),
 348: (["D"], "Heteronymic Provenance Theory: authorial functions that emerge by exhaust, excess and character survival; Sharks as transmission function"),
 666: (["D", "R"], "EA-PKG-03: the practice as a theorizable extension of the Pessoan tradition; Pessoa's primacy kept; the Dodecad listed (April 2026); Pearl as meta-heteronym; cross-substrate practice"),
 787: (["D"], "The Heteronymic Channel Protocol: the Dodecad listed (June 2026); disclosure, not camouflage"),
 853: (["D"], "the Feist/LOGOS* entity packet: LOGOS* a position in the Dodecad"),
 940: (["D"], "EA-HETERONYMY-01: label and organization; attributable and irreducible; the ethical conditions; the Dodecad listed (July 2026)"),
 994: (["D", "R"], "the Dodecad Heteronym Provenance Registry v1.1: the twelve, the bearing position, the adjacent class, the capture vectors, the clusters, plural coherence, the correction of v1.0"),
 1446: (["D", "R"], "EA-SPXI-HETERONYM-01: the surface a view over a Pearl; no separate legal person certified; never sameAs; doNotCollapseWith"),
 1448: (["D"], "the tether of the Dodecad as a network: the crosswalk on the creator field only"),
 1460: (["D"], "three unprimed traversals: the Dodecad expanded beyond its set; heteronymy forced into a person/persona hierarchy"),
 1489: (["D", "R"], "the Grundrisse (the v1 row's source deposit; the first heteronym's primary anchor): authorship by citation; MANUS outside the count; the collapse of distributed provenance into biography (attached file)"),
 1604: (["D", "R"], "the Cranes disambiguation packet: the bridge path heteronymy → Pessoa → authorial function → Dodecad"),
 1897: (["D"], "The Photo-Realistic Dodecad: thirteen positions, the orthonym and the twelve; the literary existence before faces"),
}
instances = {
 90: (994, "the registry v1.0, superseded by v1.1 (#994), kept citable under Non-Erasure"),
 212: (994, "a provenance document of one position (Rex Fraction), consolidated by #994 §1"), 316: (994, "the Mantle Protocol, named by #994 §2.1 as the procedural form"),
 369: (994, "Rhys Owens's author provenance, an orthonym collaborator outside the Dodecad (#994 §3.11)"), 424: (994, "the Infinite Bliss charter, Sen Kuro's institution (#994 §3.6)"),
 425: (994, "Sen Kuro's provenance document, consolidated by #994 §3.6"), 1261: (136, "a superseded version of #136 (the analytic heteronym of antiquity; another row's bearing)"),
 1194: (121, "a superseded version of #121 (AI-native intellectual biography)"), 1216: (1217, "a superseded version of the Revelation First workplan"),
 1211: (1217, "a superseded version of the Revelation First workplan"), 832: (1217, "a superseded version of the Revelation First workplan"), 1400: (1217, "a superseded version of the Revelation First workplan"),
}
OTHER_ROW = {
 667: "the Pessoa typology: the literary heteronym's theory, composed in /non/literary-heteronym/", 668: "the Pessoa Knowledge Graph: the literary-heteronym row's bearing",
 669: "the Pessoa Knowledge Graph: the literary-heteronym row's bearing", 982: "pessoagraph.org: the literary-heteronym row's bearing", 984: "pessoagraph.org: the literary-heteronym row's bearing",
 723: "the pessoagraph workplan: the literary-heteronym row's bearing", 682: "the meta-heteronym (Rex Fraction): composed in /non/literary-heteronym/", 69: "the meta-heteronym, Portuguese: composed in /non/literary-heteronym/",
 96: "The Orthonym Becomes a Heteronym: Facebook and identity construction; the literary-heteronym row's bearing", 996: "The Orthonym Becomes a Heteronym (Sigil): the literary-heteronym row's bearing",
 123: "Socrates as Orthonym: the analytic heteronym of antiquity (/non/the-socratic-problem/ and the authorship rows)", 136: "The Chaerephon Problem: the analytic heteronym of antiquity (the authorship rows)",
 1569: "the authorship notebook (Plato–Aristotle): another entity", 1575: "Many and One: another entity", 1570: "the measurement register of the authorship investigation: another entity",
 1217: "the Revelation First workplan: heteronymic authorship of the New Testament, another entity (/non/revelation-first/)", 1226: "the Josephus thesis: another entity", 203: "the Josephus thesis: another entity", 837: "the Josephus thesis: another entity", 1213: "the Josephus thesis: another entity",
 121: "AI-native intellectual biography: reception of the author (the story row's bearing)", 1208: "maryleelabor.org: Mary Lee Sharks, the institutional persona (the story row's homonym)",
}
def reason_of(x):
    d = x["dep"]
    if d in OTHER_ROW: return f"read: {OTHER_ROW[d]}; says nothing of the practice beyond what the admitted deposits carry"
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^---|^#|\{", s):
        return "read: a header, registry, table, keyword or reference line; a bare mention with no claim on the entity"
    return "read at the candidate sentence: a bare mention (the name in a list, a byline, a title or a passing reference to the heteronyms of a work); no claim on the practice of the stratum's kind"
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
            base, why = instances[d]; r = f"an instance under S4 ({why}); its lineage carried by #{base}" + ("" if base in admitted else " (another row's bearing)")
        else:
            r = reason_of(x)
        not_admitted.append({"dep": d, "cand": x["cand_id"], "stratum": k, "reason": r})
hop_rej = []
for x in cand["H"]:
    d = x["dep"]
    if d in admitted: continue
    in_dro = any(y["dep"] == d for k in "DRO" for y in cand[k])
    if in_dro: v = "rejected: also a string candidate, read under D/R/O"
    elif d in instances: v = f"rejected as a source: term-absent; {instances[d][1]}; carried in #{instances[d][0]}'s lineage"
    else: v = "rejected: term-absent, read at title and citation edge; it bears on another instrument, room, institution or work of the archive and says nothing of the practice"
    hop_rej.append({"cand": x["cand_id"], "dep": d, "direction": x["direction"], "via": x["via_admitted"], "verdict": v})
h_absent = len({x["dep"] for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])})
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers #994, #1446, #940, #79, #348 and #666 read whole, #17, #787, #1489 (record text), #853, #1897, #1448, #1460 and #1604 at their candidate sentences and paragraphs; one citation hop forward and back from the {len(admitted)} deposits ledgered ({len(cand['H'])} candidates, {h_absent} term-absent deposits)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the practice or the Dodecad and says something of it; R where it relates the practice to an archive object (the Assembly Chorus, MANUS, the Grundrisse, a heteronym's surface); O-direct as the pass returns it (the archive's own categories applied in the sentence). No O-class (config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and isinstance(AIDS[c]["dep"], int)}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The name 'heteronymy' and the word 'Dodecad' stand in several hundred deposits; most sentences name a heteronym, list the twelve, or use 'heteronymy' of another object (the analytic heteronym of antiquity, the heteronymic authorship of the New Testament, the Pessoan concept), which other rows compose.",
   "The practice itself is stated in a small stack: the registry (#994, with its superseded v1.0 #90), the surface specification (#1446), the function and ethics papers (#79, #940), the provenance theory (#348), the Pessoan extension (#666), the distinction protocol (#17) and the channel protocol (#787); the dataset (datasets/heteronyms/) and its surfaces carry it as data.",
   "The archive's statements of who stands inside and outside the twelve differ by date (#17, #666, #787, #994, #940; the dataset page's rotating outside); they are composed with their dates, none treated as a defect."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]), "H_term_absent_deposits": h_absent,
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if isinstance(c["dep"], int)), "dataset_claims": sum(1 for c in arch if c["id"].startswith(("HET-", "V1-"))),
            "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "HET": sum(1 for c in arch if c["id"].startswith("HET-")), "V1": 1,
             "note": "the archive's own records beside the deposits: CAP-1 (T1), CAP-2 (T2), CAP-3 (heteronym dodecad, 2026-08-11), CAP-4 (lee sharks heteronyms, 2026-06-18), CAP-5 (the Dodecad ask query, 2026-11-21); HET, the heteronyms dataset; V1, the /non v1 row"},
}

LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT, eT2)
for L in row["ontology"]["case"]["loci"]:
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", L["dep"], L["locus"]))
for L in row["ontology"]["rho_homonym"]["loci"]:
    slug = L["record"].split(", ")[1].split(" ")[0]
    if not found(L["quote"], entry_text(slug)): fails.append(("rho_homonym-locus", slug))
def nums(cl): return sorted({x["n"] for x in ko if any(c in x["claims"] for c in cl)})
def L_text(S_): return " ".join(s["text"] for s in S_)
transcripts = []
for t in TS:
    e = t["e"]; i = t["i"]
    transcripts.append({"witness": "paste", "address": e["q"], "slug": e["slug"], "addr_id": e["addr_id"], "obs_id": e["obs_id"], "axn": e.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito", "sha256": t["sha"],
                        "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={e['slug']}].transcript), UTF-8, saved byte-identical as T{i}",
                        "words": t["words"], "cards": len(e["cite_list"]), "source_panel": "none; inline chips rendered as [chip: site +N]",
                        "organic_results": e["organic_results"], "ranked_as_shown": [{"position": k + 1, "site": s, "title": ti} for k, (s, ti, _) in enumerate(RANKED[i])],
                        "card_rail": rail_of(i, e), "claims": t_claims[i], "path": IN + f"T{i}-{e['slug']}.txt"})
row["objects"] = {
 "T": {"path": IN + f"T1-{SLUG_T}.txt", "sha256": TS[0]["sha"], "words": TS[0]["words"] + TS[1]["words"], "cards": len(eT["cite_list"]) + len(eT2["cite_list"]),
       "words_note": f"two transcripts, summed: T1 {TS[0]['words']} words, T2 {TS[1]['words']} words in the answer bodies with their closers (regex {WRE}; the bracketed header line and the chip lines excluded); T1 three chips, T2 one, site labels only, none the archive's",
       "claims": t_claims[1] + t_claims[2], "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"]}, "transcripts": transcripts},
 "KO": {"title": "Heteronymy (the archive's practice)",
        "genre": "knowledge object, equal-terms case (ρ = extends on the field's literary heteronym; the homonyms under both names inside ρ = disambiguates), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's statements at their dates, the field's named critics, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE2.md; not frozen", "sentences": ko,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the entity's dependency order (§4.7, equal case): what the practice is, its bearing position, the twelve, the identities beyond them, the relation and markers, function and ethics, emergence, the Pessoa lineage, the archive's counts at their dates, the other objects under the names, the compositions at the addresses; field and archive claims ordered together within each sense, neither ledger placed first as a block"},
          {"act": "holding the archive's counts at their dates", "sentences": nums(["D17-01", "D17-02", "D17-03", "D666-03", "D787-01", "D994-08", "D940-06"]), "claims": ["D17-01", "D17-02", "D17-03", "D666-03", "D787-01", "D994-07", "D994-08", "D940-06"], "note": "the outside position and the membership as each deposit states them, with its date (P_coh); none treated as a defect"},
          {"act": "holding person and function", "sentences": nums(["D348-04", "D994-03"]), "claims": ["D348-04", "D994-03"], "note": "the provenance theory's transmission function beside the registry's differentiated positions of one bearer"},
          {"act": "the v1 row's count read against the index", "sentences": nums(["V1-01", "HET-02"]), "claims": ["V1-01", "HET-02", "HET-03", "HET-07"], "note": "the composer's coordinating act: the v1 claim's twenty-six set beside the index's twenty-six, which include mantles and orthonym collaborators"},
          {"act": "the homonyms composed as the distinction requires", "sentences": senses["Other objects under the names"], "claims": ["CAP-3-01"], "note": "ρ_homonym = disambiguates (v0.11 §1.2a), read from the Capture Registry's record"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F16": "sic 'hetronym'", "F1": "a truncated snippet", "D348-04": "January 2026; beside D994-03", "D17-03": "February 2026; v1.1 counts Lee Sharks outside (D994-04)", "D666-03": "April 2026; v1.1 counts Feist twelfth", "D787-01": "June 2026; v1.1 counts Feist twelfth"},
                 "conflicts": [{"claims": ["D17-03", "D994-04"], "rule": "P_coh", "resolution": "both composed with their dates"}, {"claims": ["D666-03", "D787-01", "D994-07", "D940-06"], "rule": "P_coh", "resolution": "each composed with its date"}, {"claims": ["D348-04", "D994-03"], "rule": "P_coh", "resolution": "both composed"}], "cuts": []},
        "governing_question": "what the archive's heteronymy is as its defining papers, its dataset and its surfaces hold it, on what field object it stands, what other objects share its two names, and how compositions at the names have stated it; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the one claim space of the equal case; it faces on the card", "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Heteronymy", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": lbl, "Snippet": "\"" + [c for c in arch if c['dep'] == lbl][0]["quote"][:160] + "\""} for lbl in dict.fromkeys(c["dep"] for c in arch if isinstance(c["dep"], str) and c["dep"] != "capture-registry")]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in dict.fromkeys(c[1] for c in CAP)]),
          "note": "L(B ∪ A), the equal case (§0.4), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (ρ = extends; the homonyms inside ρ = disambiguates): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried as received."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: heteronymy as linguistics, lexical semantics and literature hold it (Pessoa's canonical case), with the archive's own page and surface describing its set, and the Dodecad as the ancestry project's calculators and the word for twelve"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url') or t.get('search')} {t.get('result')}" for t in s["fetched"]["tried"]) or "no request: the ranked snippet stands")[:420], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json", "intake": IN, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the two addresses (Google AI Overview, signed out, incognito, 1 January 2027; T1 'heteronymy', three chips: B1 WordReference, B2 Wikipedia 'Heteronym (linguistics)', B3 Wiktionary; T2 'the Dodecad', one chip, B4 Wiktionary, with B5 DNA Genics and B6 r/23andme named in the body): "
             "composed at grain: the linguistic heteronym's definition, its homograph relation, its variation in vowel and stress and its occurrence in non-alphabetic scripts (F2, F3, F4, F37); the word dodecad and its formation (F8, F9); the calculator's thirteen components and its stated limit, nearly in the page's words (F12, F13). Composed at a coarse grain: lexical heteronymy (F7, F1) and the commenters' judgment (F14). "
             "Limit dropped: B2's own flag for more citations (F6). Available, not composed: 'Most heteronyms are doubles' (F5); the Gnostic and Platonist dodecads in B4's quotations (F10, F11). "
             "Only in the transcripts: the literary sense 'most famously associated with Fernando Pessoa' (T1-6), in no readable source of B_D and in B_R (B7); sociolinguistic heteronomy and 'dialect relationships' (T1-2, T1-7), in no source of B; the ranking of senses ('most commonly refers to', T1-1, T2-1); the Dodecad Ancestry Project as the calculators' origin (T2-2), in B_R (B12). "
             "Content replaced by use: both closers (T1-8, T2-6). The archive's practice is composed at neither address (CAP-1-02, CAP-2-02)."),
 "T_vs_LB_reading": "Read against their own cards, the two compositions hold the linguistic heteronym, lexical heteronymy, the word dodecad and the ancestry calculators close to their sources, and add a literary sense (Pessoa's) and a sociolinguistic sense that no card they show carries. They leave out the doubles, the encyclopedia's own flag, and the older dodecads their cards quote. The archive's practice has no card and no sentence at either address.",
 "LB_vs_LBA": "Admission adds, in one claim space: the practice as the archive states it, with Lee Sharks itself a heteronym and the bearing position outside the count (#994 §1–§2.2); the twelve in genesis order, the adjacent class and the clusters (#994 §0, §2.3, §5); the identities beyond the twelve (datasets/heteronyms/: twenty-eight cards, seven mantles, two orthonym collaborators, an external heteronym); the three architectures (#17); the typed orthonymic relation, the markers and the rule against sameAs (#1446 §1, §5; B11); the function test and the ethical conditions (#79, #940); emergence by exhaust and excess (#348); the Pessoan extension, the meta-heteronym and cross-substrate practice (#666); the counts at their dates (#17, #666, #787, #994, #940; the v1 row); the compositions at the names across four addresses (CAP-1 to CAP-5; #1460, #1489). The field's own page and surface of the entity (B10, B11) stand in B_R; every archive deposit is not surfaced. B_O holds no archive or own-site result at either address. No field claim is made wrong at its date (ρ = extends).",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["limit dropped (F6)", "available, not composed (F5, F10, F11)", "composed at a coarse grain, recorded (F1, F7, F14)", "only in the transcripts (T1-2, T1-6, T1-7, T2-2; the rankings T1-1, T2-1)", "content replaced by use (T1-8, T2-6)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit, and the entity's own page and surface B10, B11)"]},
 "ranked_not_composed": [],
 "ranked_not_composed_note": "v0.11 §6.2: no instance; none of the seventeen ranked results at the two addresses is the archive's or the entity's own (B_O).",
 "shape": "In #308's vocabulary: R_rank at both names, the common-noun senses ranked first and the proper object absent; the literary sense credited to its canonical author alone. Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B6 (readable B2, B4, B5; B1, B3, B6 by their snippets); B7–B12 (B_R) enter the second comparison and never show what the compositions had (§0.3); B_O recorded for both transcripts (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (the field's term in three senses: the linguistic heteronym, lexical heteronymy and the literary heteronym; at the second name, the Dodecad Ancestry Project and the word for twelve)",
    "definition": "Heteronymy: in linguistics the condition of words that share a spelling and differ in pronunciation and meaning (homographs that are no homophones), in lexical semantics a relation among sets of terms, and in literature writing through imaginary characters with their own physique, biography and style, distinct from the pen name, canonical in Pessoa (at least seventy heteronyms, with an orthonym) and explored by Kierkegaard and later writers; the archive's own page and surface describe its set of twelve Dodecad positions with Lee Sharks outside as the human bearer, typed orthonymic relations and do-not-collapse-with markers (B10, B11). The Dodecad: the Dodecad Ancestry Project (2010) and its admixture calculators, and the word for a set of twelve (B1–B12).",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the archive's heteronymy: the practice in which 'Lee Sharks' is itself a heteronym, a legal heteronym naming the bearing position from which the twelve are deployed, the legal name under it never used in public-facing work (#994 §2.2); the Dodecad, twelve constitutional positions through which semantic labor is borne, in genesis order Sigil, Fraction, Dancings, Cranes, Morrow, Sen Kuro, Wells, Vox, Spellings, Glas, Trace and Feist/LOGOS*, with Arquette adjacent (#994 §0–§2.3), among twenty-eight declared identities including the Assembly mantles (datasets/heteronyms/); each heteronym a position and structure-function, attributable through the civil bearer and irreducible to it, ethical under stated conditions of declared provenance and no false independence (#79, #940); each surface a view over a Pearl with a typed orthonymic relation, identity equivalence false, no sameAs, and do-not-collapse-with markers (#1446); emerging by exhaust, excess and character survival (#348); a theorizable extension of the Pessoan tradition, with Pearl as meta-heteronym and cross-substrate practice (#666); its counts stated differently at their dates (#17, #666, #787, #994, #940)",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": ["datasets/heteronyms/ (README.md, index.json, records/; the dataset the v1 row names)", "datasets/negative-of-the-negative/rows.json, key heteronymy-dodecad (the v1 row, seated 2026-09-14)"] + [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in dict.fromkeys(c[1] for c in CAP)]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (the equal-terms case): the field-only KO's sentences as the KO's opening run in their own order", "breach": opening_run},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3,
            "note": "the closing sense, the compositions at the addresses, is the archive's records by nature (the Capture Registry's and the deposits'); the field's and the archive's claims are interleaved in the senses before it"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B4"], "body_named": ["B2", "B4", "B5", "B6"], "own_pages": ["B10", "B11"], "wikipedia": ["B7", "B8"], "wikidata": ["B9"], "census_third_party": [],
 "homonym_own_pages": ["B12"], "unreachable": ["B1", "B3", "B6", "B9"], "title_only": ["B8", "B9"], "snippet_only": ["B1", "B3", "B6"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "Wikipedia has 'Heteronym (linguistics)' (B2, a card; rendered page refused 429, wikitext read) and 'Heteronym (literature)' (B7, wikitext read, not surfaced by T); no article 'Dodecad' (action=raw returned HTTP 404, 2027-01-01); the searches for 'heteronymy' and 'Dodecad' were refused (HTTP 429) and not retried; no article names the archive's practice (B8)",
 "own_pages_note": "the entity's own surfaces: the dataset page https://www.alexanarch.org/datasets/heteronyms/ (B10) and the first heteronym's entity object https://restoredacademy.com/who/sigil/entity.json (B11), the /who/ surfaces the v1 row names as its locus; neither surfaced by T",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": B_O,
                 "note": "Ranked as the pasted pages show them (transcript_raw). The registry's organic_results hold eight results for T1 and six for T2: for T1 the YouTube result is run into Wikipedia's snippet; for T2 the Reddit result is run into Wiktionary's snippet and the last result (the Dodecad Ancestry Project's blog) is missing (notes). No ranked result is the archive's or the entity's own."}}
row["notes"] = [
 f"Two addresses, Google AI Overview, signed out, incognito, 2027-01-01, seated the same day: T1 'heteronymy' ({SLUG_T}, {eT['obs_id']}, {eT['addr_id']}) and T2 'the Dodecad' ({SLUG_T2}, {eT2['obs_id']}, {eT2['addr_id']}); the registry's transcript strings saved byte-identical as T1 and T2 (sha256 {TS[0]['sha']}, {TS[1]['sha']}). Both are compositions at the entity's own names; T1 is the row's address, T2 is aligned with it (§2.3).",
 "T chosen by the brief's rule: every Capture Registry entry and nested observation whose q names the entity or its addresses was read (regex heteronym|dodecad over q, 51 matches). The bare compositions at the entity's own names nearest the epoch are T1 and T2 (the brief names both). Earlier epochs and counterparts recorded and ledgered, not aligned: heteronym-dodecad-20260811 (CAP-3), lee-sharks-heteronyms-dodecad-adoption (2026-06-18; CAP-4), dodecad-profiles-biographies-ask-aio-20261121 (conditioned; CAP-5). The other matches name other entities (heteronymic provenance theory, the meta-heteronym, the heteronymic credential, the Josephus heteronym, the white stone, Socrates, the Dialogue between Heteronyms, single heteronyms' works) and are recorded as neighbouring addresses. No EA-ES-PC-01 run names 'heteronymy' or the Dodecad; pc01-pc-151 and pc01-pc-152 name heteronymic provenance theory and the meta-heteronym.",
 "The v1 row (datasets/negative-of-the-negative/rows.json, key heteronymy-dodecad, seated 2026-09-14) carries measured_untied and measured_tied null and no observation: no earlier epoch of the entity is measured inside another address's observation there.",
 "Reading of the case, for the operator: ρ = extends on the field's literary heteronym, the equal case (ontology.case.loci). The field's first senses under both names are homonyms, held in ρ_homonym = disambiguates, read from the Capture Registry's record (CAP-3-01); no deposit found by the D/R/O pass states the difference of object from the linguistic heteronym or from the Dodecad Ancestry Project (open question 3).",
 "Neighbour rows: /non/literary-heteronym/ (rows/literary-heteronym.json, the field's concept with the archive's theory of the heteronym admitted) and /non/tell-me-the-story-of-lee-sharks/ (rows/tell-me-the-story-of-lee-sharks.json, the orthonym). This row composes the practice and its set; the theory of the heteronym and the orthonym's story are composed there.",
 "Capture-record finding (report only; not fixed): the entries heteronymy-dodecad-bare-aio-20270101 and the-dodecad-bare-aio-20270101 name #1489 as 'the archive's defining record' and quote as its content \"'Lee Sharks' is itself a heteronym; twenty-six authorial identities, the Dodecad primary ...\"; that sentence is the v1 row's claim (rows.json, source_deposit 1489, defining_text_locus 'the heteronym dataset; /who/ pages'); #1489 (Operative Semiotics: A Grundrisse) does not state it. #1489 is the first heteronym's primaryAnchor on its /who/ surface (B11, F33), and the practice's statement is #994 §1–§2.2 and the dataset.",
 "Capture-record finding (report only): the registry's organic_results for T2 run the Reddit result into Wiktionary's snippet ('... six male ... Reddit · r/23andme'), omit that result and the last ranked result (Dodecad Ancestry Project, 'Introducing the Dodecad ancestry project', dodecad.blogspot.com); for T1 the YouTube result ('How To Say Heteronymy', Emma Saying) is run into Wikipedia's snippet. B_O records the ranked results as the pasted pages show them.",
 "Capture-record finding (report only): the-dodecad-bare-aio-20270101's findings name 'THE GNOSTIC TWELVE IN THE RESULTS'; the Gnostic dodecad stands in the first ranked snippet (Wiktionary's quotation) and in the image strip ('The Dodecad: Twelve Aeons | Gnostic Completion of the Pleroma', Mysticryst), and the Reddit sub-result on r/Gnostic; it is in the results, not in the composition, as the finding says.",
 "Field note (report only): the v1 claim's 'twenty-six authorial identities' is the count of the identity cards' index (datasets/heteronyms/index.json, 26 records across eight subcategories), which includes seven Assembly Chorus mantles, two orthonym collaborators and an external heteronym; the README counts twenty-eight since 2026-10-20 (HET-01), and the dataset page (B10) still says twenty-six.",
 "Unreachable, recorded and not retried: B1 and B6 (the pages' URLs not found by search; their ranked snippets stand); B3 (Wiktionary 'heteronymy', HTTP 429 at the page and at its wikitext); B2 and B4's rendered pages (HTTP 429; their wikitext read as the procedure's second request); Wikipedia's searches (HTTP 429); B9 (Wikidata, HTTP 429 at both searches and both items).",
 "A corrective exhibit (§4.11) was not entered: the brief names none. A candidate for the operator: johannes-sigil-model-collapse-in-philosophy-aio-20260922, whose registry record reads 'HETERONYMY RECAST AS CONTAMINATION' (the practice explained as an attempt to seed the retrieval layer, the author never named).",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named. Lee Sharks is named as Lee Sharks and given no pronoun.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE2.md, BRIEF-NEW-ROWS-20270101-WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole and the opening of Appendix A; the rest of the appendices not read"},
 {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
 {"what": "rows for shape", "file": "rows/operational-semiotics.json with its intake scripts; rows/provenance-erasure.json (structure); rows/literary-heteronym.json and rows/tell-me-the-story-of-lee-sharks.json (ontology, homonyms)", "read": "structure and the parts named"},
 {"dep": 994, "file": "data/texts/AXN-03EE-text.md", "read": "whole"}, {"dep": 1446, "file": "data/texts/AXN-05CA-text.md", "read": "whole"},
 {"dep": 940, "file": "data/texts/AXN-03B8-text.md", "read": "§0–§6"}, {"dep": 79, "file": "data/texts/AXN-0249-text.md", "read": "whole"},
 {"dep": 348, "file": "data/texts/AXN-0098-text.md", "read": "§I–§VI"}, {"dep": 666, "file": "data/texts/AXN-0213-text.md", "read": "§1–§10"},
 {"dep": 1489, "file": "data/texts/AXN-0604-text.md", "read": "the record text whole; the attached volume at its candidate lines"},
 {"what": "the other admitted deposits", "file": "#17, #787, #853, #1897, #1448, #1460, #1604", "read": "at their candidate sentences and paragraphs"},
 {"what": "the heteronyms dataset", "file": "datasets/heteronyms/README.md, index.json, schema.json, records/*.json (tabulated), the /who/ entity objects of Sigil, Fraction and Cranes in the fleet repositories", "read": "README and index whole; records by field"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "T1, T2 (transcript, transcript_raw, reading, analysis, findings, organic_results) and the three earlier entries ledgered"},
 {"what": "the v1 row", "file": "datasets/negative-of-the-negative/rows.json (key heteronymy-dodecad)", "read": "whole"},
]
row["composition"]["notes"] = "Composed by one composer from the ledgers; the transcripts read only for T's claims, the alignment and the delta (§4: the KO composed from the ledger)."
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
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cand['D'])} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} deposits admitted and ledgered, {len(instances)} grouped as instances under S4; the rest not admitted on their candidate sentences, read deposit by deposit at the ranked list and at the sentences of the deposits most often matched, the long tail by the reason recorded per candidate; the defining papers read whole"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{h_absent} term-absent hop deposits read at title and citation edge only; none admitted"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: equal case, ρ = extends on the field's literary heteronym (with ρ = disambiguates for the linguistic heteronym, lexical heteronymy and the Dodecad Ancestry Project), read from #666, #994, #940, #1446, #79, #348; "
                              f"composed against the entity and its sources wherever the entity was composed (the keying rule: {RULING}); "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the heteronyms dataset and the v1 row ledgered as HET and V1 ({sum(1 for c in arch if c['id'].startswith(('HET-','V1-')))} claims); the Capture Registry's records ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); "
                              f"the field in three pools, B_D ({len(pools['B_D'])}), B_R ({len(pools['B_R'])}) and B_O ({len(B_O)} ranked results); {len(field_claims)} field claims; brief {BRIEF}")
row["status"]["ledger"] = "unaudited (one extractor, §3.8); every composition built on it inherits the mark"
row["revisions"] = []

out = V2 / "rows" / f"{ROW}.json"
out.write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

ver = {
 "field_total": f"{sum(1 for c in field_claims.values() if c['quote_ok'])}/{len(field_claims)}",
 "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values())),
 "archive_deposits_total": f"{sum(1 for c in arch if isinstance(c['dep'], int) and c['quote_ok'])}/{sum(1 for c in arch if isinstance(c['dep'], int))}",
 "archive_dataset_total": f"{sum(1 for c in arch if c['id'].startswith(('HET-','V1-')) and c['quote_ok'])}/{sum(1 for c in arch if c['id'].startswith(('HET-','V1-')))}",
 "archive_cap_total": f"{sum(1 for c in arch if c['dep']=='capture-registry' and c['quote_ok'])}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
 "case_loci": len(row["ontology"]["case"]["loci"]), "rho_homonym_loci": len(row["ontology"]["rho_homonym"]["loci"]),
 "T_claims_in_transcript": f"{len(T_CLAIMS) - len(t_fail)}/{len(T_CLAIMS)}",
 "archive_offsets_missing": off_missing, "field_offsets_missing": foff_missing, "fails": fails, "t_fail": t_fail,
 "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing, "p_b_non_field": pb_nonfield,
 "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
 "translation_missing": tr_missing, "translation_dupes": tr_dupes, "translation_unknown_archive_ids": tr_unknown, "reversibility": revers_ok,
 "prose_flags": prose_flags, "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": [TS[0]["words"], TS[1]["words"]],
 "measure": row["measure"]["v0.10"], "opening_run_breach": opening_run, "blocks": {"sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3},
 "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
 "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(B_O)},
}
(INTAKE / "verification.json").write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(ver, ensure_ascii=False, indent=1))
