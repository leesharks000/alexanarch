"""Build the /non row anomaly-detection-asymmetry (2027-01-01) from claims.py, compose.py and frame.py: T's file, the two
ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its saved text, and every
KO link's text against its sentence. Written on the pattern of intake/heteronymy-dodecad-20270101/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING, BRIEF

ROW = "anomaly-detection-asymmetry"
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
IMAGES = json.loads((INTAKE / "images.json").read_text(encoding="utf-8")) if (INTAKE / "images.json").exists() else {"images": [], "attempts": []}

# ---------------- T: the registry's transcript string, byte for byte ----------------
b = eT["transcript"].encode("utf-8")
(INTAKE / f"T1-{SLUG_T}.txt").write_bytes(b)
T_SHA = sha(b)
body = "\n".join(l for l in eT["transcript"].split("\n", 1)[1].split("\n") if not l.startswith("[chip:"))
T_WORDS = wc(body)
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, eT["transcript"])]
t_claims = [f"{tid} {k}: '{q}' ({c})" for (tid, k, q, c) in T_CLAIMS]
CHIPS = {1: "B1", 2: "B2", 3: "B3", 4: "B4", 5: "B5", 6: "B6"}
rail_T = [{"n": c["n"], "site": c["site"], "title": c["title"], "snip": c["snip"], "rel": c.get("rel"), "note": c.get("note"), "field_source": CHIPS[c["n"]]} for c in eT["cite_list"]]

# the ranked results as the page shows them (transcript_raw), the registry's organic_results in order
IS = {3: "B3", 4: "B5", 5: "B2"}
B_O = []
for o in eT["organic_results"]:
    if not found(o["title"], eT["transcript_raw"]): fails.append(("ranked", o["n"]))
    k = IS.get(o["n"])
    B_O.append({"id": f"O{o['n']}", "n": f"T·{o['n']}", "transcript": "T", "position": o["n"], "site": o["site"], "title": o["title"], "snippet": o["snip"],
                "is": (f"the page of {k}'s chip site (identified)" if k else "a ranked page on an asymmetric architecture, error cost or medical method, or on anomaly detection in general; not the entity"),
                "archive_or_own_site": False,
                "fetched": ({"B3": "URL not found; snippet stands", "B5": "fetched as B5", "B2": "the paper fetched at its proceedings page as B2"}.get(k) if k else
                            ("fetched to test the PMC chip's identification (not confirmed; see B6)" if o["n"] == 2 else None))})
RANKED_EXTRA = {"image_strip": ["Symmetry and Asymmetry in Anomaly Detection: Topics and ... (MDPI)", "Enhancing Multimodal Anomaly Detection via Asymmetric Dual ... (Springer Nature, three)"],
                "scholarly_strip": ["… -teacher networks for industrial anomaly detection · Rudolph · Cited by 500", "… pyramid matching for industrial anomaly detection · Zhu · Cited by 36"],
                "people_also_ask": ["What are the three types of anomaly detection?", "Why would there be an anomalous result?", "What does it mean when something is \"anomaly detected\"?", "What are the three types of anomalies?"]}
for grp in ("Enhancing Multimodal Anomaly Detection via Asymmetric Dual", "-teacher networks for industrial anomaly detection", "pyramid matching for industrial anomaly detection", "What are the three types of anomaly detection?"):
    if grp not in eT["transcript_raw"]: fails.append(("ranked-extra", grp))

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
org = eT["organic_results"]
def snippet(s):
    sp = src[s][9]
    if not sp: return None
    o = org[sp[1] - 1]; return o["title"] + "\n" + o["snip"]
field_sources = []
SURF = {"B1": "arXiv chips (three), body-named", "B2": "OpenReview chip, ranked 5", "B3": "MDPI chips (two), ranked 3", "B4": "Stack Exchange chip", "B5": "Ben-Gurion University chip, ranked 4", "B6": "PMC chip"}
for (sid, origin, pool, card, kind, files, fids, title_only, role, sp) in SOURCES:
    fl = {f: {"path": IN + "sources/" + f, "sha256": sha((INTAKE / "sources" / f).read_bytes())} for f in files}
    tried = []
    for fid in fids:
        r = FR[fid]
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"], "raw_sha256": r["raw_sha256"], "bytes": r["bytes"],
                      "saved": (IN + "sources/" + fid + ".txt") if r["http"] == 200 else None,
                      "result": ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 else
                                 ("HTTP 404: no article at the title (recorded as the article's absence, §3.1(a))" if r["http"] == 404 else
                                  f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route"))})
    if sid == "B2":
        tried.insert(0, {"search": "WebSearch by the ranked title with 'openreview', 2027-01-01", "result": "the OpenReview page's URL not found; the paper's PMLR and ICML pages found; PMLR fetched"})
    if sid == "B3":
        tried.insert(0, {"search": "WebSearch, two queries (the title with 'MDPI Symmetry special issue'; the quoted title with 'mdpi.com'), 2027-01-01", "result": "the special issue's URL not found (other MDPI special issues on symmetry returned); not fetched"})
    if sid == "B5":
        tried.insert(0, {"search": "WebSearch by the ranked title with 'bgu.ac.il', 2027-01-01", "result": "the researcher page and the CRIS record found; the researcher page fetched"})
    if sid == "B1":
        tried.insert(0, {"search": "the body's name 'Asymmetric Student-Teacher Networks' and the scholarly strip's 'Rudolph'", "result": "arXiv:2210.07829 (Rudolph, Wehrbein, Rosenhahn, Wandt, WACV 2023)"})
    surfaced = [{"slug": SLUG_T, "as": SURF[sid]}] if pool == "B_D" else []
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl, "fetched": {"tried": tried},
           "title_only": title_only, "url": (FR[fids[-1]]["url"] if fids and FR[fids[-1]]["http"] == 200 else None), "surfaced_by_T": surfaced,
           "names_operator": ("no" if (files or sp) else "unread"), "names_archive": ("no" if (files or sp) else "unread")}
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
                         "checked_against": (f"saved text of {s} under {IN}sources/ (whitespace-normalised)" if S[5] else "the ranked result's title and snippet as the registry records them")}
field_claims["F8"]["marks"] = ["a truncated snippet; the special issue's page unread"]
field_claims["F2"]["marks"] = ["the failure T composes at grain (T-4)"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [o["id"] for o in B_O]}
FIELD_LEDGER = {
 "row": ROW, "address": "anomaly-detection asymmetry", "addresses": ["anomaly-detection asymmetry"], "extracted": "2027-01-01", "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's six chip sites, each a label without title or snippet, identified where the page allows: B1 arXiv (three chips) with the body-named Asymmetric Student-Teacher Networks, read; B2 OpenReview with ranked result 5 (TeamWork), read at its proceedings page; B3 MDPI (two chips) with ranked result 3 (the special issue), URL not found, snippet; B4 Stack Exchange, title-only; B5 Ben-Gurion University with ranked result 4, read; B6 PMC, title-only (the ranked PMC page does not hold the chip's sentences). B_R: Wikipedia 'Anomaly detection' (B7), Wikipedia's absence at the entity's name and its refused search (B8), Wikidata refused (B9), and the entity's own papers: Finke et al. 2021 (B10), the normalized autoencoder (B11), the CMS Wasserstein normalized autoencoder (B12). B_O: the eight ranked results beneath T, with the image and scholarly strips recorded; none is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): anomaly detection as the field defines it; the Finke reversal; the normalized autoencoder; the Wasserstein normalized autoencoder; asymmetric student-teacher networks; asymmetric architectures elsewhere; asymmetric error costs; symmetry and asymmetry as topics of anomaly detection.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools, "pool_ranked": B_O,
 "ranked_extra": RANKED_EXTRA, "registry_organic_results": org}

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
                 "quote_check": "within the deposit text as loaded (whitespace-normalised; markdown emphasis stripped)",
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

# ---------------- KO, its wiki layer and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
link_fail = []
ko = []
for i, (s, t, cl, lk) in enumerate(KO):
    links = []
    for (txt, href, title) in lk:
        if txt not in t: link_fail.append((i + 1, txt))
        links.append({"text": txt, "href": href, "title": title})
    ko.append({"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl, "links": links})
sections = [{"para": p, "head": h, "form": FORMS.get(p, "prose")} for p, h in enumerate(SENSES)]
images = IMAGES.get("images") or []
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
best = [max(((sim(b_["text"], k["text"]), k["n"]) for k in ko), key=lambda x: x[0]) for b_ in kob]
surv = [(i + 1, n) for i, (r, n) in enumerate(best) if r >= 0.95]
seq = "".join(typ(s["claims"]) for s in ko)
head = len(seq) - len(seq.lstrip("F")); tail = len(seq) - len(seq.rstrip("A"))
ko1_max = max(sim(ko[0]["text"], b_["text"]) for b_ in kob)
opening_run = bool(surv) and surv[0] == (1, 1) and all(n == i for (i, n) in surv[:2])

def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids); p_missing = sorted(set(ko_c) - p_ids)
pb_ids = set(P_B["lede"][1]) | {c for (_, _, it) in P_B["sections"] for (_, _, cl) in it for c in cl}
pb_nonfield = sorted(pb_ids - set(field_claims))
prose_flags += [("P", l, pat) for (_, _, it) in P["sections"] for (l, t, _) in it for pat in (r"\brather than\b", r"\binstead of\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b") if re.search(pat, unquoted(t), re.I)]
def mkP(p, extra, title):
    return {"title": title, **extra, "lede": {"text": "The anomaly-detection asymmetry " + p["lede"][0] if title.startswith("The anomaly") else "Anomaly-detection asymmetry " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

lin_claims = collections.OrderedDict()
for s in ko:
    for c in s["claims"]:
        lin = (AIDS[c]["lineage"] if c in AIDS else field_claims[c]["lineage"])
        if c not in lin_claims.setdefault(lin, []): lin_claims[lin].append(c)
FIELD_DATE = {"B10": "2021-04-19", "B11": "2022-06-28", "B12": "2025-10-02", "B1": "2022-10-14", "B2": "2026", "B5": "2011-10-05", "B3": "9997", "B7": "2002"}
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

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F1", "F2", "F3", "F4", "F6", "F8", "F9", "F10"]
T_NOTE = {
 "F1": "coarse grain: T-3 'models often compare a \"teacher\" network against a \"student\" network trained only on normal, defect-free data'; the distance assumption not stated",
 "F2": "at grain: T-4 'When the teacher and student share identical network architectures ... shrinking the gap needed to spot an anomaly'",
 "F3": "at grain: T-5 'a normalizing flow teacher with a standard feed-forward student'",
 "F4": "coarse grain: T-5 'so their outputs diverge sharply on out-of-distribution defects'",
 "F6": "at grain: T-6 'separate dominant and auxiliary variables in multivariate time series'",
 "F8": "coarse grain: T-1 'both a core signal used to spot irregularities and a fundamental design challenge', and sense 4",
 "F9": "force raised: T-9 states as a general fact ('typically carries a much higher real-world cost') what B5 stipulates as its model's assumption ('our model assumes that a high global cost is incurred')",
 "F10": "force raised, with F9 (T-9)"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1). One B_D source stands by its ranked snippet (B3) and two are title-only (B4, B6)",
 "T_cards_claims": BD, "T_composed": T_COMPOSED, "T_composed_note": T_NOTE, "T_not_composed": T_NOT,
 "T_not_composed_note": {"F5": "available, not composed: the state-of-the-art results on MVTec AD and MVTec 3D-AD (B1)",
                         "F7": "available, not composed: the reason for the roles, the stronger disruption by dominant variables' deviations (B2)",
                         "F11": "available, not composed: learning from positive examples only (B5)"},
 "T_outside_B_D": [
   "T-7, class imbalance ('anomalies are rare, diverse, and often unlabeled'): in no readable source of B_D (its MDPI chip's page unread; the snippet does not hold it); in B_R (B7, F13)",
   "T-8, one-class modeling: beside the unreadable Stack Exchange chip; in B_R (B7, F15)",
   "T-10 to T-12, bilateral asymmetry as a biomarker, mammographic asymmetry, MRI and ultrasound: in no source of B (the PMC chip title-only; the ranked PMC page does not hold them)",
   "T-13, broken symmetry as a signal in cybersecurity, finance and sensors: in no readable source of B",
   "T-6, the decoupling of 2D textures from 3D geometry: in no readable source of B (the image strip's 'Asymmetric Dual ...' titles unread)",
   "T-1 and T-2, the phrase as 'both a core signal ... and a fundamental design challenge' in 'four main ways': the composition's own",
   "T-14: content replaced by use (the closer)"],
 "attribution": "One source is named in T's body, by the framework's name only ('Asymmetric Student-Teacher Networks'); no author, person or archive is named; the entity and its sources (B10–B12) are absent (CAP-1-02)",
 "markers": "six chip sites (arXiv ×3, OpenReview, MDPI ×2, Stack Exchange, Ben-Gurion University, PMC), each a site label without title or snippet (the registry's cite_list); the ranked results recorded in B_O"}

# ---------------- kernel ----------------
def contrast_of(a):
    return {
     "single-direction success and coverage": "missing distinction: T composes no inference from detection success to coverage (its sense 2 composes class imbalance and one-class modeling, T-7, T-8)",
     "the Finke reversal": "missing distinction: T composes no reversal; its nearest claim is the student-teacher failure (T-4), another object",
     "the Inversion Asymmetry Index": "missing distinction: no claim of T on the point",
     "the inversion battery": "missing distinction: no claim of T on the point",
     "the limits the archive states": "missing distinction: no claim of T on the point",
     "cross-family metrology": "missing distinction: no claim of T on the point",
     "noncoverage as output": "missing distinction: no claim of T on the point",
     "the normalized autoencoder": "missing distinction: no claim of T on the point",
     "the field's reception of the reversal": "missing distinction: no claim of T on the point",
     "composition at the address": "missing distinction: T says nothing of its address's record",
     "other senses of the phrase": "qualified claim: T-2 (the phrase 'generally applies in four main ways')",
    }.get(AIDS[a]["lineage"], "missing distinction: no field claim on the point")
FALS = {"D932-06": "D932-08", "D931-05": "D931-11", "D931-08": "D931-11", "D1449-01": "D1449-03", "D1455-01": "D1455-04", "D1456-01": "D1456-05"}
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    src_s = (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if isinstance(a["dep"], int) else a["title"])
    f_ = FALS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": src_s, "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": "—",
                   "f (source's own falsifiers)": (f"`{f_}` (the source's own falsifier or limit, by claim id)" if f_ else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'anomaly-detection asymmetry' ({eT['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3); for the battery's claims, a collaboration's measurement of the index or of the benchmark rate"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — in B_D (T's own cards), not composed by T"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DRO"}
cand["H"] = [json.loads(l) for l in open(TR / "candidates-H.jsonl", encoding="utf-8")] if (TR / "candidates-H.jsonl").exists() else []
admitted = {
 931: (["D", "O"], "EA-SEI-OAR-PROTOCOL v0.3 (Nobel Glas): the Finke result invoked as counterexample and no proof; signal-template agnosticism distinct from distribution-independent sensitivity; the literature's bounded sense; the gap (no systematic measurement beyond Finke); the IAI defined, its reading and limit; the inversion battery's objective and pre-registration; the falsifier with its threshold"),
 932: (["D", "O"], "EA-SEI-COLLAPSE-SYNTHESIS-01 v0.3, the v1 row's source deposit: the Finke result as empirical foundation (§1.3); the counterexample to universal inference (§3 Finding 2); the anomaly score conditional (§2.1); the convergent claim; Claim A / Claim B; no universal bound; the retracted bounds; the falsifier; the closing line"),
 933: (["D", "O"], "06.UMB.ARCH.01 v0.2 (Talos Morrow): auditable foreclosure; noncoverage as output; reconstruction-free methods still bounded by the feature space"),
 935: (["D", "R"], "The Endogenous Sophon v0.3: the result cited and its implications not integrated (§3)"),
 1436: (["D"], "EA-MPAI-SIGAGNOSTIC-01: the foundational counterexample stated; the rule against summaries that make BAR and IAI establish model independence"),
 1449: (["D", "R"], "Inversion-Battery v0.1: the replication beyond reconstruction loss; the control pair; the stated limit; the datasets; the literature position (the conversation joined, Finke naming the complexity bias, the NAE as admission, the WNAE check) and the contribution located"),
 1450: (["D"], "The Iceberg Document: one failure mode independently named across fields (the convergence finding)"),
 1454: (["D"], "EA-SEI-ACRB-01 (Nobel Glas): the reversal as the field's instructive experiment; the simpler class reconstructed too well; direction dependence recognized in the field; remedies into metrology; AUC below 0.5 as inversion; asymmetric generalization; the WNAE's failure modes; the registered hypothesis"),
 1455: (["D"], "Inversion Battery v0.2: five seeds, 0.838 / 0.243; the density family inverts; retention and asymmetry distinct; D7 (low IAI at severe rates is symmetric failure); the orientation reading later withdrawn"),
 1456: (["D"], "Inversion Battery v0.3: the score-function result; v0.2's sentence falsified; the constituent inversion survives; non-transportability; the NAE unconverged; the limits; the rule for misses"),
}
instances = {
 934: (935, "The Endogenous Sophon v0.2, superseded by v0.3 (#935)"),
 1451: (1449, "the continuity tether restating the battery v0.1 results"),
 1452: (1454, "the Irreversibility Frontier, citing the battery and the ACRB as its sources"),
 1453: (1449, "the Baseline Capture Architecture v1.0, citing the battery as its source (superseded by #1558)"),
 1611: (932, "EA-NEGONT-01, the v1 row's notebook, restating #932's Claim A"),
 1684: (1456, "the Prediction Index, restating the battery's and the ACRB's claims by record link"),
}
OTHER = {
 27: "'directional asymmetry' of mutual depletion in a relation: another object", 558: "'directional asymmetry' of mutual depletion (the Space Ark): another object",
 1570: "a 'measured directional asymmetry' in the authorship investigation's critical relation: another object",
 1726: "the specification's reference list (the OAR protocol's title)", 1802: "a citation line and a quoted blind-spot sentence on observability, the trigger row's bearing",
 1803: "reference lines (the OAR protocol's and the ACRB's titles) in the 3I/ATLAS notebook",
}
def reason_of(x):
    d = x["dep"]
    if d in OTHER: return f"read: {OTHER[d]}; says nothing of the entity"
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^---|^#|\{|related_ids|Transport D", s):
        return "read: a header, registry, table, keyword or reference line; a bare mention with no claim on the entity"
    return "read at the candidate sentence and its paragraph: a restatement of a claim ledgered from the same deposit, a title, or a passing reference; no further claim on the entity of the stratum's kind"
verdicts = []
for dep, (strata, reason) in sorted(admitted.items()):
    verdicts.append({"dep": dep, "strata": strata, "reason": reason, "claims": [c["id"] for c in arch if c["dep"] == dep],
                     "candidates": [x["cand_id"] for k in "DRO" for x in cand[k] if x["dep"] == dep],
                     "lineage_instances": sorted(k for k, v in instances.items() if v[0] == dep)})
not_admitted = []
for k in "DRO":
    for x in cand[k]:
        d = x["dep"]
        if d in admitted and k != "O": continue
        if d in admitted and k == "O":
            continue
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
    if in_dro: v = "rejected: also a string candidate, read under D/R/O"
    elif d in instances: v = f"rejected as a source: term-absent; {instances[d][1]}; carried in #{instances[d][0]}'s lineage"
    else: v = "rejected: term-absent, read at title and citation edge; it bears on another instrument, room, institution or work of the archive (the triggers, foreclosure, the seismograph, the Zenodo termination) and says nothing of the direction-dependence"
    hop_rej.append({"cand": x["cand_id"], "dep": d, "direction": x.get("direction"), "via": x.get("via_admitted"), "verdict": v})
h_absent = len({x["dep"] for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])})
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers #932 (main text §0–§8 and Appendices A and H) and #931 (Abstract, §1, §3, §4.1, §8, §9) read whole at those parts, #1449, #1455 and #1456 at their descriptions, findings and licensing sections, #1454 at ¶1–¶95 and ¶154, #1450, #1436, #933 and #935 at their candidate paragraphs; one citation hop forward and back from the {len(admitted)} deposits ledgered ({len(cand['H'])} candidates, {h_absent} term-absent deposits)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity (the Finke result, the inversion asymmetry, the index, the battery, direction-dependence, complexity bias) and says something of it; R where it relates it to an archive object (the family, the Chorus, the trigger row's foreclosure); O-direct as the pass returns it (the archive's categories, foreclosure, assimilation, applied in the sentence). No O-class (config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and isinstance(AIDS[c]["dep"], int)}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The entity is stated in a small family: the OAR protocol (#931), the synthesis (#932), the architecture (#933), the manifesto (#935, superseding #934), the packet (#1436), the battery (#1449, #1455, #1456), the ACRB (#1454) and the Iceberg Document (#1450); every other candidate restates these or uses 'directional asymmetry' of another object.",
   "The archive names the field's papers as the field's (Finke et al. 2021; Dillon et al.; the CMS WNAE) and places its own work as joining their conversation (#1449 §2, #1454 ¶35–¶37).",
   "The battery withdraws its own v0.2 reading (architecture changes the orientation) in v0.3 (score function sufficient); both are composed with their dates."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]), "H_term_absent_deposits": h_absent,
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if isinstance(c["dep"], int)), "v1_claims": sum(1 for c in arch if c["id"].startswith("V1-")),
            "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "V1": 1,
             "note": "the archive's own records beside the deposits: CAP-1 (T), CAP-2 (the battery v0.3 ask query, ChatGPT, 2026-10-12), CAP-3 (the SIGAGNOSTIC packet ask query, ChatGPT, 2026-10-12); V1, the /non v1 row"},
}
LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT)
for L in row["ontology"]["case"]["loci"]:
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", L["dep"], L["locus"]))
for L in row["ontology"]["rho_homonym"]["loci"]:
    slug = L["record"].split(", ")[1].split(" ")[0]
    if not found(L["quote"], entry_text(slug)): fails.append(("rho_homonym-locus", slug))
def nums(cl): return sorted({x["n"] for x in ko if any(c in x["claims"] for c in cl)})
def L_text(S_): return " ".join(s["text"] for s in S_)
transcripts = [{"witness": "paste", "address": eT["q"], "slug": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito", "sha256": T_SHA,
                "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                "words": T_WORDS, "cards": len(eT["cite_list"]), "source_panel": "none; inline chips rendered as [chip: site +N]",
                "organic_results": org, "ranked_as_shown": [{"position": o["n"], "site": o["site"], "title": o["title"]} for o in org],
                "card_rail": rail_T, "claims": t_claims, "path": IN + f"T1-{SLUG_T}.txt"}]
row["objects"] = {
 "T": {"path": IN + f"T1-{SLUG_T}.txt", "sha256": T_SHA, "words": T_WORDS, "cards": len(eT["cite_list"]),
       "words_note": f"T {T_WORDS} words in the answer body with its closer (regex {WRE}; the bracketed header line and the chip lines excluded); six chip sites, site labels only, none the archive's",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"]}, "transcripts": transcripts},
 "KO": {"title": "The anomaly-detection asymmetry",
        "genre": "knowledge object, equal-terms case (ρ = extends on the field's direction-dependence; the four received senses under the name inside ρ = disambiguates), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings with the wiki layer (§4.14: sections, links), attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the field's named authors, the archive's readings and its statements at their dates, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko, "sections": sections, "images": images,
        "images_note": IMAGES.get("note") or "",
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the entity's dependency order (§4.7, equal case): what it is, the field's finding, the field's remedies and reception, the archive's reading of coverage, its index, its battery, its metrology, its limits, the other senses of the phrase, the compositions at the address; field and archive claims ordered together within each sense, neither ledger placed first as a block"},
          {"act": "holding the reception two ways", "sentences": nums(["D1454-03", "D935-01"]), "claims": ["D1454-03", "D935-01", "D1449-05"], "note": "recognized within the field (#1454, August 2026) beside cited and not integrated (#935, June 2026), each with its date (P_coh)"},
          {"act": "holding the orientation reading and its withdrawal", "sentences": nums(["D1455-05", "D1456-02"]), "claims": ["D1455-05", "D1456-01", "D1456-02"], "note": "v0.2's architecture reading composed as v0.2's, and v0.3's falsification of it as v0.3's"},
          {"act": "the density family beside reconstruction-free methods", "sentences": nums(["D1455-02", "D933-03"]), "claims": ["D1455-02", "D933-03"], "note": "the composer's coordinating act: the battery's density family inverting (August 2026) and the architecture's statement that reconstruction-free methods do not avoid representation foreclosure (June 2026) composed in their senses; compatible, neither qualifying the other"},
          {"act": "the homonyms composed as the distinction requires", "sentences": senses["Other senses of the phrase"], "claims": ["CAP-1-04"], "note": "ρ_homonym = disambiguates (v0.11 §1.2a), read from the Capture Registry's record"},
          {"act": "links and headings (§4.14)", "sentences": f"1–{len(ko)}", "claims": [], "note": "presentation only: each link's text is an exact substring of its sentence; headings are the senses; list form for the battery, the limits and the other senses; no claim added"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F8": "a truncated snippet", "D1455-05": "v0.2; withdrawn by v0.3 (D1456-02)", "D935-01": "June 2026; beside D1454-03", "F9": "T raises force (T-9)"},
                 "conflicts": [{"claims": ["D1455-05", "D1456-02"], "rule": "P_coh", "resolution": "both composed with their dates; v0.3's self-correction composed as the archive states it"},
                               {"claims": ["D1454-03", "D935-01"], "rule": "P_coh", "resolution": "both composed with their dates"}], "cuts": []},
        "governing_question": "what the anomaly-detection asymmetry is as the field's own papers state it and remedy it, what the archive reads in it and measures of it, what limits the archive states, what other objects share its name, and how compositions at the name have stated it; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the one claim space of the equal case; it faces on the card", "status": "composed 2027-01-01 from the knowledge object; not frozen"}, "The anomaly-detection asymmetry"),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}, "Anomaly-detection asymmetry"),
 "KO_B": {"title": "Anomaly-detection asymmetry", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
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
row["objects"]["P_B"]["entity"] = "the field's entity: the direction-dependence of autoencoder anomaly detection as Finke et al. state it and the normalized autoencoders answer it, beside the phrase's other asymmetries (student-teacher networks, variable roles, error costs)"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url') or t.get('search')} {t.get('result')}" for t in s["fetched"]["tried"]) or "no request: the chip's target is not in the paste")[:420], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json", "intake": IN, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (Google AI Overview, signed out, incognito, 1 January 2027; 'anomaly-detection asymmetry'; six chip sites, labels only: B1 arXiv with the body-named Asymmetric Student-Teacher Networks, B2 OpenReview (TeamWork), B3 MDPI (the special issue, snippet), B4 Stack Exchange (title-only), B5 Ben-Gurion University (asymmetric risk), B6 PMC (title-only)): "
             "composed at grain: the student-teacher failure of similar architectures (F2), the normalizing-flow teacher with a feed-forward student (F3), the dominant and auxiliary variable roles (F6). Composed at a coarse grain: the student-teacher comparison (F1), the divergence outside the training distribution (F4), symmetry and asymmetry as topics (F8). "
             "Force raised: B5's stipulated model assumption (a high global cost for any missed anomaly, a unit cost per false alarm; F9, F10) composed as a general fact ('typically carries a much higher real-world cost', T-9). Available, not composed: the state-of-the-art results (F5), the reason for the variable roles (F7), learning from positive examples only (F11). "
             "Only in the transcript: class imbalance and one-class modeling (T-7, T-8), in B_R (B7) and in no readable source of B_D; bilateral asymmetry as a biomarker, mammographic asymmetry and MRI (T-10 to T-12), and broken symmetry as a signal (T-13), in no source of B; the phrase's four-way division (T-1, T-2). Content replaced by use: the closer (T-14). "
             "None of the composed senses is the entity: the direction-dependence and its sources (B10–B12) appear nowhere in T or in its ranked results."),
 "T_vs_LB_reading": "In the field's own ontology the composition takes the phrase as a general descriptor of asymmetries in anomaly detection and composes four of them, each at its sources' grain where a source is readable; the one claim whose force it raises is an error-cost asymmetry, which it states as a general fact. The field's entity, the reversal and its remedies, is in the field (B_R) and in no card.",
 "LB_vs_LBA": ("With the archive admitted (equal case), the entity gains the inference it forbids (single-direction success does not establish open-world coverage), the archive's mechanism (asymmetric generalization), a measure with its construction and limits (the Inversion Asymmetry Index), three battery versions with the score-function result and the self-correction of v0.2, the registered low-complexity hypothesis and the four names of one failure mode, stated falsifiers, and the reception held two ways. "
              "Not surfaced: every archive deposit, and the entity's own papers (B10–B12)."),
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["force raised (F9, F10; T-9)", "available, not composed (F5, F7, F11)", "composed at a coarse grain, recorded (F1, F4, F8)", "only in the transcript (T-1, T-2, T-6 in part, T-7, T-8, T-10 to T-13)", "content replaced by use (T-14)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit, and the entity's own papers B10–B12)"]},
 "ranked_not_composed": [],
 "ranked_not_composed_note": "v0.11 §6.2: no instance; none of the eight ranked results (nor the image and scholarly strips) at the address is the archive's or the entity's own (B_O).",
 "shape": "In #308's vocabulary: R_rank, the descriptive senses of the phrase ranked as its senses and the field's own finding absent; C_norm, the error-cost stipulation of one paper composed as the norm of the method. Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B6 (readable B1, B2, B5; B3 by its snippet; B4 and B6 title-only); B7–B12 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O recorded (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (the field's finding, with its remedies; under the phrase, the field also holds asymmetric student-teacher networks, variable roles, error costs and symmetry as a topic of the method)",
    "definition": "The direction-dependence of unsupervised anomaly detection as the field states it: autoencoders, introduced in high-energy physics for model-independent searches, detect top jets against a QCD background, and trained on top jets fail to tag QCD jets, owing to the sparsity and structure of the jet images, so the standard setup is no model-independent tagger (Finke et al., JHEP 06 (2021) 161); the normalized autoencoder identifies anomalous jets symmetrically in the directions of higher and lower complexity (Dillon et al., 2022), and the CMS Collaboration's Wasserstein normalized autoencoder answers outlier reconstruction, a common failure mode of autoencoders (2026). Anomaly detection itself is the identification of rare observations that deviate from a notion of normal behavior, mostly unsupervised (Wikipedia, which holds no account of the direction-dependence).",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "The anomaly-detection asymmetry as the archive holds it: the Finke reversal as the empirical counterexample to universal inference from single-direction anomaly-detection success, invoked as such and as no proof of assimilation at the deployed triggers (#932 §3 Finding 2; #931 Abstract); its mechanism read as asymmetric generalization, in which extrapolation can lower the anomaly score (#1454 ¶82); measured by the Inversion Asymmetry Index, a structural diagnostic and no bound (#931 §3.3), which must be read with the mean assimilation burden (#1455 D7); replicated beyond reconstruction loss and across seeds, with a change of score function on fixed weights sufficient to reverse the ordering (#1449, #1455, #1456); generalized in a registered hypothesis of a low-complexity blind spot (#1454 ¶154) and in the reading of one failure mode under four names (#1450 ¶72); with noncoverage to be estimated as a first-class output (the v1 row; #933 §1.1).",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": ["datasets/negative-of-the-negative/rows.json, key anomaly-detection-asymmetry (the v1 row, seated 2026-09-14)"] + [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in dict.fromkeys(c[1] for c in CAP)]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (the equal-terms case): the field-only KO's sentences as the KO's opening run in their own order", "breach": opening_run},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3,
            "note": "the senses from the archive's reading on (3–7) are the archive's by nature, and the closing sense, the compositions at the address, is the archive's records; field and archive claims are interleaved in the opening senses (0–2), and the field's homonyms stand in sense 8 after the archive's limits"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B4", "B5", "B6"], "body_named": ["B1"], "own_pages": [], "field_works": ["B10", "B11", "B12"], "wikipedia": ["B7", "B8"], "wikidata": ["B9"], "census_third_party": [],
 "unreachable": ["B3", "B4", "B6", "B8", "B9"], "title_only": ["B4", "B6", "B8", "B9"], "snippet_only": ["B3"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "Wikipedia has 'Anomaly detection' (B7, wikitext read, not surfaced by T), which holds no account of the direction-dependence and no mention of autoencoders in anomaly detection for particle physics; no article 'Anomaly detection asymmetry' (action=raw returned HTTP 404, 2027-01-01); the full-text search refused (HTTP 429) and not retried",
 "own_pages_note": "a received finding has no site of its own: its own sources are its papers, the arXiv abstract pages of Finke et al. 2021 (B10), the normalized autoencoder (B11) and the CMS Wasserstein normalized autoencoder (B12), held in B_R as 'field_work' (a declared extension of §3.1(a)'s 'own pages'); none surfaced by T",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": B_O, "extra": RANKED_EXTRA,
                 "note": "Ranked as the pasted page shows them; the registry's organic_results hold the eight in the page's order (its last snippet runs into the scholarly strip's heading, 'Scholarly articles for anomaly-detection asymmetry'). No ranked result is the archive's or the entity's own; none concerns the direction-dependence."}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01, seated the same day: 'anomaly-detection asymmetry' ({SLUG_T}, {eT['obs_id']}, {eT['addr_id']}); the registry's transcript string saved byte-identical as T1 (sha256 {T_SHA}).",
 "T chosen by the brief's rule: every Capture Registry entry and nested observation whose q names the entity or its addresses was read (regex anomal|asymmetr|finke|invers over q: 9 matches, of which only T is at the entity's name; 'papyrological inversion', 'debt/creditor inversion' and two ask queries on other deposits name other entities); a second pass over transcripts for 'Finke' found the entity composed inside ChatGPT ask queries on the archive's own papers (inversion-battery-v03-ask-chatgpt-20261012, sigagnostic-packet-ask-chatgpt-20261012, acrb-accelerator-ask-chatgpt-20261012), which are conditioned counterparts: recorded, two ledgered (CAP-2, CAP-3), not aligned. T is the one bare composition at the entity's own name; the panel's address 'anomaly detection at scale' has no capture.",
 "The v1 row (datasets/negative-of-the-negative/rows.json, key anomaly-detection-asymmetry, seated 2026-09-14) carries measured_untied and measured_tied null and no observation: no earlier epoch of the entity is measured inside another address's observation.",
 "Location: the registry's source note records the paste's location line removed at intake ('location line removed'); the seated transcript and transcript_raw carry no [location removed] marker, and the composition carries no location personalization. Recorded as a fact about T; nothing cut was sought.",
 "Reading of the case, for the operator: ρ = extends on the field's direction-dependence, the equal case (ontology.case.loci). The four senses T composes under the name are homonyms, held in ρ_homonym = disambiguates, read from the Capture Registry's record (CAP-1-04); no deposit found by the D/R/O pass states the difference of object from the student-teacher or error-cost senses (the P open block).",
 "Neighbour rows: /non/lhc-trigger-foreclosure/ (being composed in the same wave: the triggers and their foreclosure), /non/ml-classifiers-particle-accelerators/ (the wider field), /non/model-collapse/ (the family's placement of its closing line). This row composes the direction-dependence and the archive's measurement of it.",
 "Capture-record finding (report only; not fixed): the entry's cite_list places the Ben-Gurion University chip beside 'Unequal error costs' and the PMC chip beside medical imaging as the page shows, and its organic_results give BGU's paper and MedicalCLIP; MedicalCLIP (PMC11117918) holds no claim of sense 3 (bilateral symmetry, mammography, MRI), so the PMC chip's target is not the ranked PMC page. The entry's analysis ('arXiv, OpenReview, MDPI, PMC') and findings stand as written.",
 "Capture-record finding (report only): the entry's per_note calls the entity 'a received work, locus or term', and originator.entity_type 'work'; the entity is a received finding (a result of one paper with its literature), which the /non type C covers. No defect: recorded for the operator.",
 "Field note (report only): the archive credits Finke et al. with naming 'the complexity bias' (#1449 §2); the phrase stands in neither the Finke abstract (B10) nor the WNAE abstract (B12) as fetched; #1454 ¶36 says the WNAE paper describes complexity bias as a failure mode. The attribution is composed as the archive's (D1449-06, D1454-07), and the abstracts' own terms (the inverted task; outlier reconstruction) as the field's.",
 "Unreachable, recorded and not retried: B3 (the MDPI special issue; URL not found by two searches; its ranked snippet stands); B4 (the Stack Exchange chip; no target in the paste); B6 (the PMC chip; the ranked PMC page does not hold its sentences); B8's search and B9 (Wikidata), HTTP 429. B2 read at the paper's proceedings page (PMLR), its OpenReview URL not found.",
 "Images (v0.11 §4.14): " + (IMAGES.get("note") or "none attempted"),
 "A corrective exhibit (§4.11) was not entered: the brief names none. A candidate for the operator: acrb-accelerator-ask-chatgpt-20261012, whose registry record reads 'A WITHDRAWN READING CARRIED' (the architecture reading #1456 overturned, composed without the supersession).",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named. Lee Sharks is named as Lee Sharks and given no pronoun; heteronyms (Nobel Glas, Talos Morrow) stand as the records give them.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, -WAVE2.md, -WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md", "read": "whole; the v0.9 briefs they name read through the build script of the finished rows"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole; the appendices not read"},
 {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
 {"what": "rows for shape", "file": "rows/heteronymy-dodecad.json with its intake scripts (structure); scripts/build_non.py (the wiki layer's renderer)", "read": "structure and the parts named"},
 {"dep": 932, "file": "data/texts/AXN-03AF-text.md", "read": "§0–§8, Appendix A, the bibliography and Appendix H whole; the appended witnesses at their candidate sentences"},
 {"dep": 931, "file": "data/texts/AXN-03AE-text.md", "read": "Abstract, §1, §3, §4.1, §8, §9"},
 {"dep": 1456, "file": "data/texts/AXN-05E1-text.md", "read": "front matter, Description to §2, §10 (in part), §11"},
 {"dep": 1449, "file": "data/texts/AXN-05DA-text.md", "read": "front matter, Description, Methodology, Falsification, §0–§2"},
 {"dep": 1454, "file": "data/texts/AXN-05DF-text.md", "read": "¶6, ¶35–¶37, ¶62, ¶82–¶83, ¶154 and the candidate sentences"},
 {"what": "the other admitted deposits", "file": "#1455, #1450, #1436, #933, #935", "read": "at their candidate sentences and paragraphs (#933 §1.1 and §3.4 whole)"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "T (transcript, transcript_raw, reading, analysis, findings, organic_results, notes) and the ask entries ledgered"},
 {"what": "the v1 row", "file": "datasets/negative-of-the-negative/rows.json (keys anomaly-detection-asymmetry, lhc-trigger-foreclosure)", "read": "whole"},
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
 "4.14 wiki layer": {"rule": "each link's text an exact substring of its sentence; images from Wikimedia Commons with author and licence read from the file page", "link_failures": link_fail, "breach": bool(link_fail),
                     "sections": len(sections), "links": sum(len(s["links"]) for s in ko), "images": len(images)},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cand['D'])} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} deposits admitted and ledgered, {len(instances)} grouped as instances under S4; the rest not admitted on their candidate sentences, read deposit by deposit; the defining papers read at the parts named in composition.defining_material_read (#932 and #931 not read whole in their appended witnesses and protocols II–III)"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": ("no hop run: the second pass of non_traverse.py (hop_from) was not run; the family's citation graph is closed (#931–#935, #1436, #1449–#1456 cite one another), and the admitted set covers it" if not cand["H"] else f"{h_absent} term-absent hop deposits read at title and citation edge only; none admitted")},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments (and §4.14, the wiki layer): equal case, ρ = extends on the field's direction-dependence (with ρ = disambiguates for the four received senses under the name), read from #1449, #1454, #932, #931; "
                              f"composed against the entity and its sources wherever the entity was composed (the keying rule: {RULING}); "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the v1 row ledgered as V1; the Capture Registry's records ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); "
                              f"the field in three pools, B_D ({len(pools['B_D'])}), B_R ({len(pools['B_R'])}) and B_O ({len(B_O)} ranked results); {len(field_claims)} field claims; brief {BRIEF}")
row["status"]["ledger"] = "unaudited (one extractor, §3.8); every composition built on it inherits the mark"
row["revisions"] = []

out = V2 / "rows" / f"{ROW}.json"
out.write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

ver = {
 "field_total": f"{sum(1 for c in field_claims.values() if c['quote_ok'])}/{len(field_claims)}",
 "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values())),
 "archive_deposits_total": f"{sum(1 for c in arch if isinstance(c['dep'], int) and c['quote_ok'])}/{sum(1 for c in arch if isinstance(c['dep'], int))}",
 "archive_v1_total": f"{sum(1 for c in arch if c['id'].startswith('V1-') and c['quote_ok'])}/{sum(1 for c in arch if c['id'].startswith('V1-'))}",
 "archive_cap_total": f"{sum(1 for c in arch if c['dep']=='capture-registry' and c['quote_ok'])}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
 "case_loci": len(row["ontology"]["case"]["loci"]), "rho_homonym_loci": len(row["ontology"]["rho_homonym"]["loci"]),
 "T_claims_in_transcript": f"{len(T_CLAIMS) - len(t_fail)}/{len(T_CLAIMS)}",
 "archive_offsets_missing": off_missing, "field_offsets_missing": foff_missing, "fails": fails, "t_fail": t_fail, "link_fail": link_fail,
 "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing, "p_b_non_field": pb_nonfield,
 "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
 "translation_missing": tr_missing, "translation_dupes": tr_dupes, "translation_unknown_archive_ids": tr_unknown, "reversibility": revers_ok,
 "prose_flags": prose_flags, "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": T_WORDS,
 "measure": row["measure"]["v0.10"], "opening_run_breach": opening_run, "blocks": {"sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3},
 "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
 "wiki_layer": {"sections": len(sections), "list_sections": sum(1 for s in sections if s["form"] == "list"), "links": sum(len(s["links"]) for s in ko), "images": len(images)},
 "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(B_O)},
}
(INTAKE / "verification.json").write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(ver, ensure_ascii=False, indent=1))
