"""Build the /non row aristotle-theophrastus-seam (2027-01-01) from claims.py, compose.py and frame.py: T's file, the two
ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its saved text or seated
original. Written on the pattern of intake/heteronymy-dodecad-20270101/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING, BRIEF

ROW = "aristotle-theophrastus-seam"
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
T_PATH = INTAKE / f"T1-{SLUG_T}.txt"
T_PATH.write_bytes(bT)
T_SHA = sha(bT)
T_BODY = "\n".join(l for l in eT["transcript"].split("\n", 1)[1].split("\n") if not l.startswith("[chip:"))
T_WORDS = wc(T_BODY)
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, eT["transcript"])]
t_claims = [f"{tid} {k}: '{q}' ({c})" for (tid, k, q, c) in T_CLAIMS]
CHIPS = {1: "B1", 2: "B2", 3: "B3"}
rail_T = [{"n": c["n"], "site": c["site"], "title": c["title"], "snip": c["snip"], "rel": c.get("rel"), "note": c.get("note"), "field_source": CHIPS[c["n"]]} for c in eT["cite_list"]]

# ---------------- B_O: the ranked results as the registry records them ----------------
IS = {1: "B3 (the Wikipedia article the chip is read as)", 3: "B2 (the SEP entry, in its Summer 2016 edition)",
      5: "the archive's own: the Medium copy of #1588 (Aristotle and Theophrastus ≠ Two Distinct Authors), 6 September 2026",
      7: "the archive's own: the record page of #1586 (The First Axis), 6 September 2026"}
FETCH_O = {5: "URL not found (WebSearch by the title and author, 2027-01-01); the ranked snippet stands; the text is one work with #1588 (data/texts/AXN-067D-text.md)",
           7: "fetched as BO7-alexanarch-record-1586.txt (https://www.alexanarch.org/s/records/1586/), 2027-01-01"}
B_O = []
for o in eT["organic_results"]:
    n = o["n"]
    if not found(o["title"], eT["transcript_raw"]): fails.append(("ranked", n))
    B_O.append({"id": f"O{n}", "n": n, "position": n, "site": o["site"], "title": o["title"], "snippet": o["snip"], "rel": o.get("rel"),
                "is": IS.get(n, "a ranked page of the field on Theophrastus or on the two names; not the entity"),
                "archive_or_own_site": o.get("rel") == "archive_controlled", "fetched": FETCH_O.get(n)})
BO7_TXT = (INTAKE / "sources/BO7-alexanarch-record-1586.txt").read_text(encoding="utf-8")
if not found("At the one seam where the texts themselves are continuous", BO7_TXT): fails.append(("BO7", "snippet"))

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
def hay_of(s):
    out = []
    for f in src[s][5]:
        p = (ROOT / f) if f.startswith("data/") else (INTAKE / "sources" / f)
        t = p.read_text(encoding="utf-8")
        if f.endswith(".xml"): t = re.sub(r"<[^>]+>", " ", t)
        out.append(t)
    return "\n".join(out)
SURF = {"B1": "chip 1 ('Herbal Academy +2')", "B2": "chip 2 ('Stanford Encyclopedia of Philosophy +1'); ranked 3", "B3": "chip 3 ('Wikipedia'); ranked 1",
        "B4": "body-named (title, month, author, site)", "B5": "body-named ('Strabo')", "B6": "body-named ('Plutarch')", "B7": "body-named ('Diogenes Laertius's catalog entry')",
        "B8": "body-named and quoted ('sections 6 and 7 of Theophrastus's Metaphysics')", "B9": "body-named ('Metaphysics Book Λ', 'Λ 8 and Λ 10')", "B14": "the chips' counts"}
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role) in SOURCES:
    fl = {}
    for f in files:
        p = (ROOT / f) if f.startswith("data/") else (INTAKE / "sources" / f)
        fl[f] = {"path": (f if f.startswith("data/") else IN + "sources/" + f), "sha256": sha(p.read_bytes())}
    tried = []
    for fid in fids:
        r = FR[fid]
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"], "raw_sha256": r["raw_sha256"], "bytes": r["bytes"],
                      "result": ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 else
                                 ("HTTP 404: no article at the title (recorded as the article's absence, §3.1(a))" if r["http"] == 404 else
                                  f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route"))})
    if any(f.startswith("data/corpora") for f in files):
        tried.append({"seated": files[0], "result": "read in the archive's originals (the field's primary text held by the archive); markup stripped for the check"})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl, "fetched": {"tried": tried},
           "title_only": title_only, "url": (FR[fids[-1]]["url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "as": SURF[sid]}] if pool == "B_D" else []),
           "names_operator": ("yes (Lee Sharks, the paper's author)" if sid == "B4" else ("no" if files else "unread")),
           "names_archive": ("yes (the archive's own record page)" if sid == "B4" else ("no" if files else "unread"))}
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    hay = hay_of(s); ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": src[s][1], "pool": src[s][2], "locus": locus, "quote": q, "claim": claim, "modality": mod, "kind": kind,
                         "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "offsets": {"chars": offsets(q, hay), "unit": "Unicode code points, [start, end) in the saved text (for a seated .xml, in its text with markup stripped)"},
                         "checked_against": (f"the seated original {src[s][5][0]} (whitespace-normalised)" if src[s][5][0].startswith("data/") else f"saved text of {s} under {IN}sources/ (whitespace-normalised)")}
field_claims["F1"]["marks"] = ["the page's attribution to later naming ('would become known as'); a popular life"]
field_claims["F21"]["marks"] = ["the entry dates the translation 1278–1266 (sic)"]
field_claims["F36"]["marks"] = ["one lineage with D1583-13 (the record page of the archive's own paper)"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [o["id"] for o in B_O]}
FIELD_LEDGER = {
 "row": ROW, "address": "the Aristotle–Theophrastus seam", "extracted": "2027-01-01", "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts and the seated originals (whitespace-normalised for the check)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's three chips (B1 Herbal Academy, B2 the SEP's 'Theophrastus', B3 Wikipedia's 'Theophrastus'; each chip a site label only, the pages identified by site and subject and, for B2 and B3, by the ranked results), the archive's paper the body names (B4, #1583's record page), and the ancient texts the body names, read in the archive's seated originals (B5 Strabo, B6 Plutarch, B7 Diogenes Laertius, B8 Theophrastus's Metaphysics, B9 Metaphysics Λ); B14 the chips' counts, unresolved. B_R: Wikipedia's 'Works of Aristotle' (the redirect of 'Corpus Aristotelicum', B10), 'Neleus of Scepsis' (B11), the absence of an article and of search results for the phrase (B12), and the Wikidata item #1588 names for Theophrastus (B13, a plant). B_O: the nine ranked results, two of them the archive's.",
 "lineage_note": "Lineages (§3.6): the received person; the received relation; the received reading of the Metaphysics; the hinge; the division by name; the seam named; the catalogues; the transmission; the names crossing; the ascription of the Metaphysics. B4 and #1583 are one work (the record page of the deposit); B5–B9 are the receiving and received texts themselves.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools, "pool_ranked": B_O,
 "registry_organic_results": eT["organic_results"]}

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
    raw = (ROOT / f).read_text(encoding="utf-8"); ok = found(q, raw)
    if not ok: fails.append(("data", hid))
    url = "https://www.alexanarch.org/datasets/negative-of-the-negative/rows.json"
    arch.append({"id": hid, "dep": label, "claim": claim, "kind": kind, "modality": mod, "strata": ["D"], "locus": f"{f}, {locus}", "quote": q, "kernel": kern,
                 "const": False, "lineage": lin, "date": date, "title": label, "creator": "Lee Sharks (the /non dataset)", "file": f,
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
ko = []
link_fail = []
for i, (s, t, cl, lk) in enumerate(KO):
    for l in lk:
        if l["text"] not in t: link_fail.append((i + 1, l["text"]))
    x = {"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl}
    if lk: x["links"] = lk
    ko.append(x)
sections = [{"para": p, "head": HEADS[p], "form": FORMS.get(p, "prose")} for p in sorted({s["para"] for s in ko})]
kob = [{"n": i + 1, "para": s, "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO_B)]
ko_c = [c for s in ko for c in s["claims"]]
unknown = sorted((set(ko_c) | {c for s in kob for c in s["claims"]}) - ids)
not_in_ko = sorted(ids - set(ko_c))
kob_not_field = sorted({c for s in kob for c in s["claims"]} - set(field_claims))
fields_not_in_kob = sorted(set(field_claims) - {c for s in kob for c in s["claims"]})
senses = collections.OrderedDict((n, [s["n"] for s in ko if s["sense"] == n]) for n in SENSES)
def unquoted(t): return re.sub(r'"[^"]*"|“[^”]*”|\'[^\']*\'', '', t)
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
opening_run = bool(surv) and surv[0] == (1, 1)

def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids); p_missing = sorted(set(ko_c) - p_ids)
pb_ids = set(P_B["lede"][1]) | {c for (_, _, it) in P_B["sections"] for (_, _, cl) in it for c in cl}
pb_nonfield = sorted(pb_ids - set(field_claims))
prose_flags += [("P", l, pat) for (_, _, it) in P["sections"] for (l, t, _) in it for pat in (r"\brather than\b", r"\binstead of\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b") if re.search(pat, unquoted(t), re.I)]
def mkP(p, extra, title):
    return {"title": title, **extra, "lede": {"text": "The Aristotle–Theophrastus seam " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

lin_claims = collections.OrderedDict()
for s in ko:
    for c in s["claims"]:
        lin = (AIDS[c]["lineage"] if c in AIDS else field_claims[c]["lineage"])
        if c not in lin_claims.setdefault(lin, []): lin_claims[lin].append(c)
FIELD_DATE = {"B1": "2020-07-21", "B2": "2016-05-31", "B3": "2001", "B4": "2026-09-06", "B5": "0018", "B6": "0100", "B7": "0230", "B8": "-0330", "B9": "-0340",
              "B10": "2001", "B11": "2001", "B12": "2027-01-01"}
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
for (lin, fcs, rtext, tr, acs, st) in TRANSLATION:
    for f in fcs: seen[f] += 1
    rec = "; ".join(f"{f} ({field_claims[f]['source']}, {field_claims[f]['locus']}): \"{field_claims[f]['quote']}\"" for f in fcs)
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": rtext, "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "receiving_text": rtext, "translation": tr, "licensed_by": acs,
                    "archive_locus": "; ".join(f"{AIDS[a]['record']['label']} {AIDS[a]['locus']}" for a in acs) or "—", "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
tr_unknown = sorted({a for (_, _, _, _, acs, _) in TRANSLATION for a in acs} - set(AIDS))
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F4", "F6", "F7", "F10", "F18", "F28", "F29", "F3", "F22", "F25", "F32", "F33", "F36", "F37", "F38", "F40", "F41", "F42", "F45", "F47", "F48", "F50", "F51", "F1"]
T_NOTE = {
 "F1": "coarse grain: T1-6 'applying Aristotle's biological framework to botany'",
 "F3": "coarse grain: T1-7 'probes the limits of Aristotle's teleology' (the page's 'separation of science from teleology')",
 "F4": "coarse grain: T1-6 'systematized and expanded Aristotle's empirical research'",
 "F6": "at grain: T1-1 'Aristotle and his successor at the Lyceum, Theophrastus'", "F22": "at grain, as F6",
 "F7": "at grain: T1-6 'systematized and expanded'", "F10": "at grain: T1-4 'passed down through Neleus of Scepsis'",
 "F18": "at grain: T1-7 'questions how the Unmoved Mover causes motion in the heavens'", "F28": "at grain: T1-7 'the limits of Aristotle's teleology'",
 "F29": "coarse grain: T1-7 'probes'", "F25": "at grain: T1-5 'parts of the Problems'",
 "F32": "at grain, attributed: T1-8, the exact title, month and author", "F33": "at grain, attributed: T1-9 'an editorial cut across a single continuous inquiry'",
 "F36": "at grain, attributed: T1-8 'uses the exact phrase'", "F37": "at grain: T1-4 (Strabo named)", "F38": "at grain: T1-4 'passed down through Neleus'",
 "F40": "coarse grain: T1-4 'stored together'", "F41": "coarse grain: T1-4 (Plutarch named)", "F42": "at grain: T1-4 'edited and cataloged in Rome by Andronicus of Rhodes'",
 "F45": "at grain: T1-12 'Diogenes Laertius's catalog entry Notes, Aristotelian or Theophrastan'", "F47": "at grain, in Greek: T1-10 'ἄρτιος ὁ λόγος'",
 "F48": "at grain, in Greek: T1-10 'τὸ δὲ μετὰ ταῦτ᾽ ἤδη λόγου δεῖται πλείονος'", "F50": "coarse grain: T1-11 'the unresolved astronomical … questions of Metaphysics Λ 8'",
 "F51": "coarse grain: T1-11 '… Λ 10'"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
T_NOT_NOTE = {
 "F34": "available, not composed: the paper's discrimination between its readings ('discriminates against the librarian and for the author'); T1-12 gives the division to 'ancient editors (or the authorial tradition itself …)', setting first the reading the paper discriminates against",
 "F35": "limit dropped: the paper's own limit, 'asserts nothing about dates or hands'",
 "F15": "available, not composed: the entry's dating and its 'integral and independent work'", "F16": "available, not composed: 'especially on book Lambda'",
 "F17": "available, not composed: the comparison with Metaphysics B", "F19": "limit dropped: the reading reported beside the abandonment ('to supplement this postulate')",
 "F13": "available, not composed: 'neither … footnotes … nor … innovator'", "F12": "available, not composed: the relation as the scholarship's central question",
 "F30": "limit dropped: 'can only be partially determined'", "F31": "limit dropped: the article's own primary-sources flag",
 "F49": "available, not composed: the fragment's contest of the astronomers (§8), which T1-11 gives at coarse grain only",
 "F44": "available, not composed: the renaming", "F43": "available, not composed: the succession in Diogenes", "F46": "available, not composed: the will's 'all the books to Neleus'",
 "F39": "available, not composed: the books hidden at Scepsis", "F2": "available, not composed", "F5": "available, not composed", "F8": "available, not composed: Diogenes as the main source",
 "F9": "available, not composed: 'colleagues or associates'", "F11": "available, not composed", "F14": "available, not composed", "F20": "available, not composed: 'identical titles'",
 "F21": "available, not composed: the Latin Metaphysics first thought Aristotle's", "F23": "available, not composed: the biography four centuries later", "F24": "available, not composed",
 "F26": "available, not composed: the scholion's evidence and Nicolaus's ascription", "F27": "available, not composed"}
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1). The chips are site labels: the sentence each stands beside is recorded, and a claim beside a chip whose page does not hold it is recorded as such",
 "T_cards_claims": BD, "T_composed": T_COMPOSED, "T_composed_note": T_NOTE, "T_not_composed": T_NOT, "T_not_composed_note": {k: T_NOT_NOTE.get(k, "available, not composed") for k in T_NOT},
 "T_outside_B_D": [
   "T1-1, the definition 'the textual, historical, and philosophical boundary separating the surviving corpora': the composition's own; no field source names a seam, and the archive's paper reads the seam as a name-boundary across a continuous text (D1583-04)",
   "T1-2 'transmitted together as a single library lot': the chip beside it is B1, whose page holds nothing of the transmission; 'one lot' is the archive's wording (#1583 §5, #1588), the fact at coarse grain the receiving texts' (B5, B6) — composed without attribution, at the archive's wording (grain rule, §6.2: recorded)",
   "T1-3 'to trace how Peripatetic doctrine evolved after Aristotle's death in 322 BCE': in no source of B at that grain",
   "T1-5, On Melissus, Xenophanes, and Gorgias and On Things Heard 'attributed to one or the other across ancient catalogs': in no source of B; On Colors in B_R only (B10, F52); the Problems in B3 (F25)",
   "T1-12 '(or the authorial tradition itself, reflected in Diogenes Laertius's catalog entry …)': the paper weighs the author's own division and reads the catalogue's ἤ as the record of the drawing (#1583 §5); T's 'ancient editors' sets the librarian's partition first",
   "T1-14: content replaced by use (the closer)"],
 "attribution": "The archive is named at grain in T's second part: Lee Sharks, the paper's exact title, its month and its site (T1-8), the claim and the hinge in Greek (T1-9, T1-10). No chip carries the archive; the chips beside the archive's part are the Wikipedia chip of the paragraph before and none after (CAP-1-02). The received part names Strabo and Plutarch and no modern source.",
 "markers": "T carries three chips (Herbal Academy +2, Stanford Encyclopedia of Philosophy +1, Wikipedia), each a site label without title or snippet (the registry's cite_list); nine ranked results recorded in B_O, two the archive's (O5 Medium, O7 alexanarch.org)"}

# ---------------- kernel ----------------
def contrast_of(a):
    return {
     "the two names": "rival claim: T1-1 ('the boundary separating the surviving corpora of Aristotle and his successor'), the field's two authors (F6, F22), against D1588-01",
     "the hinge": "qualified claim: F15–F18 (the Metaphysics as a pupil's aporiai from outside), which the hinge reading translates",
     "the division by name": "qualified claim: T1-12 ('ancient editors (or the authorial tradition itself …)')",
     "the catalogues": "qualified claim: F11, F20 (shared topics and identical titles, read within the two-author model)",
     "the transmission": "qualified claim: T1-4 and F10, F24 (the library bequeathed), against D1581-03 (no text states a mechanism)",
     "where the second name enters": "rival claim: F26 (no reason to assign the work to another author, since Nicolaus mentioned it)",
     "the received person": "qualified claim: F6, F22, F23 (the person from Diogenes), translated as a person the receiving texts compose",
     "the received relation": "rival claim: F13, F14 (neither footnoter nor innovator; began where Aristotle left off)",
     "the received reading of the Metaphysics": "qualified claim: F15–F19",
     "the instruments": "missing distinction: no claim of the field on the point",
     "bounds and falsifiers": "missing distinction: no claim of the field on the point",
     "the seam named": "missing distinction: the field holds no term (F57)",
     "composition at the seam": "missing distinction: T says nothing of its address's record",
    }.get(AIDS[a]["lineage"], "missing distinction: no field claim on the point")
FALS = {"D1583-11": "D1583-11 (a marker of a second voice at the hinge: observation type, a grammatical sign that §6 reports; locus, §§6–7)",
        "D1583-12": "D1583-12 (an extant Theophrastan work answering the fragment's aporiai)"}
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    src_s = (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if isinstance(a["dep"], int) else a["title"])
    f = ("; ".join(FALS.values()) if a["lineage"] in ("the hinge", "bounds and falsifiers") and a["dep"] == 1583 else
         "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)")
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": src_s, "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": ("D1583-09, D1588-01 (no dates, no hands, no maker-count)" if a["dep"] in (1583, 1588) else "—"),
                   "f (source's own falsifiers)": f, "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'the Aristotle–Theophrastus seam' ({eT['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — in B_D (T's own cards or named sources), not composed by T"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 1580: (["D"], "EA-CORPORA-12: the transmission texts seated; the wills as texts Diogenes preserves"),
 1581: (["D"], "Catalogues and Wills: the twelve shared titles, the entry ἢ, the wills' dispositions, the handing of the library asserted by Strabo and absent from the will"),
 1583: (["D"], "Aristotelian or Theophrastan: the hinge, the three readings, the placement argument, the falsifiers, the phrase (n. 11); read whole"),
 1585: (["D"], "The First Draft (notebook, v0.1): the received reading as relations supplied by receiving texts"),
 1586: (["D"], "The First Axis: the names sort at the seam and not in the biology; the first axis operation"),
 1588: (["D"], "the packet (v0.2, source deposit of the v1 row): the canonical claim, the seam continuous on the page, the cushions, maker-count open because uncounted, the prediction; read whole"),
 1593: (["D"], "Measuring the Operation, Not the Name: the names recovered supervised at 0.798, the operation at 0.860"),
 1594: (["D"], "The First Draft (v0.3): §33 D, the names-at-chance claim withdrawn"),
 1602: (["D"], "Locating the Dependencies: the fragment names Λ 8's object and refuses its method"),
 1605: (["D"], "The First Draft v1.0 FINAL: the edge fragment → Λ first of 1,482; the acceptance test unmet at close"),
 1658: (["D", "R"], "What Syllogizing Can Divide: the corpus divides by name at the hinge; the guard on persons; one self-dividing maker, going past #1588, a hypothesis"),
 1730: (["D"], "EA-CORPORA-31: Porphyry's Andronicus redividing the works of both by subject"),
 1733: (["D"], "Legitimately Many §3: the seam followed through its reception, the scholion, Nicolaus's ascription, the editions 1497–1866, the correction to #1583"),
 1754: (["D", "R"], "Socrates as Orthonym, the framework hologram §7.3: the name boundary crossed four ways; the withdrawal recorded"),
 1773: (["D"], "This Is Not Philosophy 0A–0B: a journal editor's condition on the topic, as the notebook records it; the author's finding of 16 November"),
 1815: (["D"], "The First Draft v1.1, §43–§44 and Appendix A: not one maker; no separation figure for two; distinct voice and continuous argument at the seam; the names at 69%, the operation at 95%; the measurement of uptake, not priority"),
 1834: (["D"], "The Unwarranted Arrow §9.3: what frequency cannot see at the seam; an order of inquiry; the directed uptake both ways; reading tests turned"),
 1590: (["H"], "admitted by the hop (reverse, from #1580, #1581, #1583, #1586): The Ghost Catalogues, the five lost dialogues with Theophrastan twins; term-absent"),
 1597: (["H"], "admitted by the hop (forward, from #1605, #1754, #1815, #1834): The Metaphysics of Sigil II, the facing edition of the fragment and Λ; its commentary reads the fragment's demands as a specification; term-absent"),
}
instances = {
 1587: (1588, "the packet v0.1, superseded by v0.2 (#1588)"), 1589: (1585, "a version of the notebook The First Draft"),
 1595: (1597, "EA-CORPORA-14, the facing corpus the splice editions are built on"), 1596: (1597, "The Metaphysics of Sigil I, the first splice edition"),
}
OTHER_ROW = {
 1569: "the authorship notebook (Plato–Aristotle): the doxographic descent through both names; another entity's line", 1575: "Many and One, reading copy: the Plato–Aristotle seam (another row's entity)",
 1576: "Many and One: the Plato–Aristotle seam, named by #1583 n. 11 as the general claim; another row's entity", 1582: "The Stone for a List: the Delphic decree; ἤ against καί, a relation to the catalogue carried by #1581",
 1584: "The Registry Has One Column: the Characters, another seam (#1583 §5 keeps it apart)", 1611: "EA-NEGONT-01: the /non notebook (procedure)", 1671: "EA-NEGONT-02 v0.8 (procedure; Appendix C composes the person)",
 1690: "EA-NEGONT-02 v0.9 (procedure)", 1726: "EA-NEGONT-02 v0.10 (procedure; Appendix C composes the person, /non/theophrastus/)", 1648: "SPXI ≠ AEO: a conformance-test case named in passing", 1654: "SPXI ≠ AEO (version)", 1681: "SPXI ≠ AEO (version)",
 1680: "The Living Academy: a list of entry loci", 1684: "the Prediction Index: a list naming the line's records", 1731: "EA-CORPORA-32: Wimmer's Metaphysics seated (the seat; #1733 reads it)", 1732: "EA-CORPORA-32 v1.1 (the seat)",
 1734: "Legitimately Many MPAI: one lineage with #1733", 1750: "the Vox letter: a reference line", 1753: "the holographic kernel specification: reference lines", 1757: "The Historical Logos: reference lines",
 1759: "The Josephus Thesis: the library's custody, another entity", 1762: "The Crossing of Names: the instruments named, another entity", 1766: "Critique of Pure Inference: the count of makers in general (another row's entity)",
 1767: "The Production of Readers: Porphyry's Andronicus (the same locus as #1730)", 1769: "Daffodils: the programme listed", 1771: "EA-CORPORA-39: the editor's letter seated (the same words as #1773)",
 1772: "This Is Not Philosophy (version)", 1792: "EA-CORPORA-41: Alexander and Athens seated; bare mentions", 1793: "The Thinkery and the Lyceum: another relation", 1794: "The Thinkery and the Lyceum (version)",
 1795: "Why I Believe in Hell: a passing mention", 1796: "Either Forgery or Fact: the persons stated as the conventional reading", 1797: "Either Forgery or Fact (version): Plutarch's Sulla 26 (carried by #1733)", 1798: "Either Forgery or Fact (version)",
 1799: "EA-CORPORA-42: Contra Geocentrism's seat", 1800: "Contra Geocentrism: the corpus under both names, another entity", 1802: "Who Benefits from Bad Inference?: the received reading stated", 1806: "From the Position of the Rejected: Tyrannion and the split (the author's marginal words); another entity",
 1810: "the valuation note: a passing mention", 1816: "Secret Works I: the editor's words and the note that the claim is #1583's (carried by #1773 and #1583)", 1829: "Depart from Me: the editor's words quoted (as #1773)",
 1832: "the Relations Hologram: a file list", 1836: "The New Testament Is Not a Christian Book: a footnote", 1847: "If Revelation First Is True: the custody named", 1862: "The Future Reader: a passing mention",
}
def reason_of(x):
    d = x["dep"]
    if d in OTHER_ROW: return f"read: {OTHER_ROW[d]}; says nothing of the seam beyond what the admitted deposits carry"
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^---|^#|\{", s):
        return "read: a header, registry, table, keyword or reference line; a bare mention with no claim on the entity"
    return "read at the candidate sentence: a bare mention (the names in a list, a title or a passing reference); no claim on the seam of the stratum's kind"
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
hop_rej = []
for x in cand["H"]:
    d = x["dep"]
    if d in admitted: continue
    in_dro = any(y["dep"] == d for k in "DRO" for y in cand[k])
    if in_dro: v = "rejected: also a string candidate, read under D/R/O"
    elif d in instances: v = f"rejected as a source: {instances[d][1]}; carried in #{instances[d][0]}'s lineage"
    else: v = "rejected: term-absent, read at title and citation edge; it bears on another instrument, seating, room or work of the archive and says nothing of the seam"
    hop_rej.append({"cand": x["cand_id"], "dep": d, "direction": x["direction"], "via": x["via_admitted"], "verdict": v})
h_absent = len({x["dep"] for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])})
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers #1588 and #1583 read whole, #1733 §3 whole, #1815 §43–§44 and Appendix A §§36–38, §44 whole, the others at their candidate sentences and paragraphs and at the loci the Theophrastus row ledgered; one citation hop forward and back from the {len(admitted) - 2} deposits admitted by reading ({len(cand['H'])} candidates, {h_absent} term-absent deposits, read at title and citation edge; #1590 and #1597 admitted)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the seam, the two names as a pair, the catalogue's ἤ or the packet's claim and says something of it; R where it relates the seam to an archive object; O-direct as the pass returns it. No O-class (config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(d for d, v in admitted.items() if "H" not in v[0]), "candidates": len(cand["H"]), "admitted": [1590, 1597], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and isinstance(AIDS[c]["dep"], int)}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The pair of names stands in some sixty deposits; most sentences list the line's records or use the pair for the corpus as a whole (Contra Geocentrism, the Politics, the Josephus custody), which other rows compose.",
   "The seam itself is stated in a small stack: #1583 (the hinge), #1588 (the packet), #1581 and #1580 (the catalogues and wills), #1586, #1593 and the notebook (#1585 to #1815) for the instruments, #1733 §3 for the reception, #1658 for the production model.",
   "The archive's statements of its instruments differ by date (the names at chance, September 2026; withdrawn the same week in the notebook and recorded in #1593, #1754 and #1815): composed with their dates, the withdrawal at its word."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "deposits_admitted_ledgered": len(admitted), "H_term_absent_deposits": h_absent, "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if isinstance(c["dep"], int)), "v1_claims": 1,
            "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "V1": 1,
             "note": "the archive's own records beside the deposits: CAP-1 (T), CAP-2 (aristotle theophrastus one author, 2026-09-28), CAP-3 (aristotle and theophrastus are not two distinct authors, 2026-09-30), CAP-4 (crimson hexagonal archive on theophrastus, ChatGPT, 2026-09-07), CAP-5 (the self-dividing maker framework, 2026-10-17); V1, the /non v1 row"},
}
LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT)
for Lc in row["ontology"]["case"]["loci"]:
    if not found(strip_md(Lc["quote"]), deposit_text(REGD[Lc["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", Lc["dep"], Lc["locus"]))
def nums(cl): return sorted({x["n"] for x in ko if any(c in x["claims"] for c in cl)})
def L_text(S_): return " ".join(s["text"] for s in S_)
transcript = {"witness": "paste", "address": eT["q"], "slug": eT["slug"], "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
              "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito", "sha256": T_SHA,
              "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={eT['slug']}].transcript), UTF-8, saved byte-identical as T1",
              "words": T_WORDS, "cards": len(eT["cite_list"]), "source_panel": "none; inline chips rendered as [chip: site +N]",
              "organic_results": eT["organic_results"], "card_rail": rail_T, "claims": t_claims, "path": IN + f"T1-{SLUG_T}.txt"}
KO_OBJ = {"title": "The Aristotle–Theophrastus seam",
          "genre": "knowledge object, witness case (ρ = constructs, as at Theophrastus), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings with the wiki layer (§4.14: sections, links, images), attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings, the receiving texts, the Capture Registry's findings)",
          "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko, "sections": sections, "images": IMAGES,
          "joins": [
            {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "E_A's dependency order (§4.7, witness case): the seam defined, the hinge at the seated Greek, the received reading of the same pages, the division and its three readings, the catalogues and the transmission, where the second name enters, the persons the receiving texts describe, the instruments, the bounds, the compositions at the addresses; each field claim stands where its translation places it"},
            {"act": "holding the archive's instruments at their dates", "sentences": nums(["D1588-06", "D1594-01"]), "claims": ["D1588-06", "D1594-01", "D1754-02", "D1593-01", "D1815-07"], "note": "the names-at-chance statement of September 2026 composed with its withdrawal (§4.4 N_c: evidence lowers force)"},
            {"act": "the correction within the archive", "sentences": nums(["D1583-08", "D1733-04"]), "claims": ["D1583-08", "D1733-04"], "note": "#1583's editor's table beside #1733's two acts (P_coh)"},
            {"act": "the field's reading of the scholion beside the archive's", "sentences": nums(["F26", "D1733-03"]), "claims": ["F26", "F27", "D1733-02", "D1733-03"], "note": "the same note read as settling the author and as giving the name without ground (translation)"},
            {"act": "the field's dating beside the archive's order of inquiry", "sentences": nums(["F15", "D1834-01"]), "claims": ["F15", "F16", "D1834-01", "D1815-10"], "note": "an order of time and an order of inquiry kept apart (open question 3)"}],
          "plan": {"order": ko_c, "senses": senses,
                   "marks": {"D1588-06": "September 2026; withdrawn (D1594-01, D1754-02, D1815 §44)", "D1583-08": "narrowed by D1733-04", "D1658-04": "hypothesis; goes past #1588 (D1658-03)", "F21": "the entry's date 1278–1266 (sic)"},
                   "conflicts": [{"claims": ["D1588-06", "D1594-01"], "rule": "N_c", "resolution": "the withdrawal composed; the September statement carried with its date"},
                                 {"claims": ["D1583-08", "D1733-04"], "rule": "P_coh", "resolution": "both composed; the later narrows the earlier for this book"},
                                 {"claims": ["F26", "D1733-03"], "rule": "translation", "resolution": "the field claim carried whole and translated"}], "cuts": []},
          "governing_question": "what the Aristotle–Theophrastus seam is as the archive's defining papers hold it, what the field holds of the same pages, texts and persons, what receiving texts make the boundary between the two corpora, and how compositions at the names have stated it; mechanics, never motive"}
row["objects"] = {
 "T": {"path": IN + f"T1-{SLUG_T}.txt", "sha256": T_SHA, "words": T_WORDS, "cards": len(eT["cite_list"]),
       "words_note": f"one transcript: {T_WORDS} words in the answer body with its closer (regex {WRE}; the bracketed header line and the chip lines excluded); three chips, site labels only, none the archive's",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"]}, "transcripts": [transcript]},
 "KO": KO_OBJ,
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in E_A's ontology; it faces on the card (§4.8, §5.8)", "status": "composed 2027-01-01 from the knowledge object; not frozen"}, "The Aristotle–Theophrastus seam"),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}, "The Aristotle–Theophrastus seam (the field alone)"),
 "KO_B": {"title": "Aristotle and Theophrastus", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": "/non v1 row aristotle-theophrastus-seam", "Snippet": "\"" + DATA[0][3][:160] + "\""}]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in dict.fromkeys(c[1] for c in CAP)]),
          "note": "L_A(B ∪ A), the witness case (§0.4), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in the archive's ontology (ρ = constructs): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried whole and translated or carried as received (the translation table)."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: two authors, Theophrastus Aristotle's colleague and successor, whose short Metaphysics is an early work of aporiai on Lambda, the two libraries transmitted together to Andronicus; a recent paper names the seam"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url') or t.get('seated')} {t.get('result')}" for t in s["fetched"]["tried"]) or "no request: the counts carry no title")[:420], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json", "intake": IN, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (Google AI Overview, signed out, incognito, 1 January 2027; three chips, B1 Herbal Academy, B2 the SEP's 'Theophrastus', B3 Wikipedia's 'Theophrastus'; body-named B4 #1583 and the ancient texts B5–B9): "
             "composed at grain: the received person as Aristotle's successor at the Lyceum (F6, F22), the transmission through Neleus to Andronicus with Strabo and Plutarch named (F10, F37, F38, F42), the doubt of teleology and the question of the mover (F18, F28), the Problems (F25), the catalogue's 'Notes, Aristotelian or Theophrastan' (F45), and, attributed, #1583 by exact title, month, author and site, its claim and the hinge in Greek (F32, F33, F36, F47, F48). "
             "Limit dropped: #1583's own 'asserts nothing about dates or hands' (F35); the reading the SEP reports beside the abandoned mover (F19); Wikipedia's 'can only be partially determined' (F30) and its primary-sources flag (F31). "
             "Available, not composed: the SEP's dating and its comparison with Metaphysics B (F15–F17); the renaming, the succession and the will (F43, F44, F46); the scholion's evidence as Wikipedia gives it (F26); the paper's discrimination between its readings (F34), where T gives the division to 'ancient editors (or the authorial tradition itself …)'. "
             "Only in the transcript: the definition of the seam as a boundary 'separating the surviving corpora' (T1-1); 'a single library lot' beside a chip whose page holds no transmission (T1-2), at the archive's wording without attribution; On Melissus, Xenophanes, and Gorgias and On Things Heard among the works 'attributed to one or the other across ancient catalogs' (T1-5), in no source of B. "
             "Content replaced by use: the closer (T1-14)."),
 "T_vs_LB_reading": "T composes the received account and then the archive's, set apart as 'Traditional Classical Scholarship' and 'Recent Textual Theory' (CAP-1-03). The archive's part is at grain and attributed, with no archive chip; the attribution rests on the ranked results (CAP-1-02). The received part carries its chips on sentences their pages do not hold at that grain (T1-2 beside B1).",
 "LB_vs_LBA": ("Against L_F(B), the archive's ontology reorders the entity: the seam is defined first, as a name-boundary across one continuous inquiry (D1583-04, D1588-02); the field's person and relation are translated as what the receiving texts compose (D1585-01, D1580-01) under the guard that no person is denied (D1658-02); the transmission is carried whole, with Aristotle's will's silence and no stated mechanism (D1581-02, D1581-03); the scholion the field reads as settling the author (F26) is read as the point where the second name enters, on Nicolaus's word with no ground stated (D1733-02–04), and the editions as enacting the division by their form (D1733-06, D1733-07). "
               "Added on the archive's side and not surfaced: the instruments and their withdrawals (D1586, D1593, D1594, D1815, D1834), the bounds and falsifiers (D1583-11, D1583-12, D1815-01, D1605-02), the predicted restatements (D1588-08) and the compositions at the addresses (CAP-1 to CAP-5)."),
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["limit dropped (F19, F30, F31, F35)", "available, not composed (F2, F5, F8, F9, F11–F17, F20, F21, F23, F24, F26, F27, F34, F39, F43, F44, F46, F49)",
                                  "composed without attribution, by grain: 'a single library lot' (T1-2) at the archive's wording (#1583 §5, #1588), the fact coarse-grain the receiving texts' — recorded",
                                  "only in the transcript (T1-1, T1-3, T1-5 in part, T1-12's 'ancient editors')", "content replaced by use (T1-14)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit but #1583, which the body names)"]},
 "ranked_not_composed": [
   {"n": 7, "site": "alexanarch.org", "title": eT["organic_results"][6]["title"], "snippet": eT["organic_results"][6]["snip"],
    "finding": "ranked beneath the composition; neither used by name nor sourced in it; the claims it carries (the names sort at the seam and not in the biology; the first axis operation) are absent from T"},
   {"n": 5, "site": "Medium", "title": eT["organic_results"][4]["title"], "snippet": eT["organic_results"][4]["snip"],
    "finding": "ranked beneath the composition and not used by name; its canonical claim is composed in T's second part through #1583, attributed to the author, and its separations, its maker-count restraint and its snippet's sentence (the biographical relation no answer to the problem) are absent: ranked, not composed, in part"}],
 "ranked_not_composed_note": "v0.11 §6.2: two of the nine ranked results are the archive's (O5, O7); the composition names the archive through a third record (#1583), which is neither a chip nor a ranked result, and the registry reads the attribution as resting on the ranked results (CAP-1-02).",
 "shape": "In #308's vocabulary: A_cred in the split of the field into 'Traditional Classical Scholarship' and 'Recent Textual Theory', the archive's reading placed second and named by its author; at the earlier addresses R_rank and polarity inversion (CAP-2-01, CAP-3-01). Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B9 and B14 (readable B1–B9; B14 unresolved); B10–B13 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O recorded (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (the field's entity: the relation of two authors' corpora, Aristotle's and his colleague and successor Theophrastus's, with no term for the seam)",
    "definition": "Aristotle and Theophrastus: two philosophers of the Lyceum, Theophrastus (c. 371–287 BCE) of Eresos Aristotle's close colleague and successor, writing to support, improve, expand and develop the Aristotelian system, neither a footnoter nor a radical innovator, the relation between them the scholarship's central question and determinable only in part (B2, B3); the short Metaphysics an early, independent work of aporiai on Lambda, doubtful of universal teleology and abandoning the Prime Unmoved Mover (B2, B3); the two libraries passing through Theophrastus to Neleus, hidden at Scepsis, sold to Apellicon, taken by Sulla and edited by Andronicus (B5, B6, B10, B11); the catalogue listing Notes, Aristotelian or Theophrastan (B7), some works crossing between the names (B3, B10), and the Metaphysics kept for Theophrastus on Nicolaus's mention (B3). No article or term names a seam (B12); a recent paper on Alexanarch does (B4).",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the Aristotle–Theophrastus seam: the one place where the texts transmitted under the two names are continuous on the page, the short Metaphysics under Theophrastus's name whose sixth and seventh sections write the hinge of Metaphysics Λ from inside (ἄρτιος ὁ λόγος … λόγου δεῖται πλείονος), naming Λ 8's question next, contesting Λ 8's method in its terms and landing on Λ 10's aporiai; there the name at the head of the roll changes while the inquiry continues (#1583, #1588). The corpora under the two names do not support two distinct author-variables; the inherited distinction describes a naming and transmission structure, made by receiving texts: the catalogues' ἤ and doublets (#1581), the editor's tables (#1583, #1730), the scholion that gives the book to Theophrastus on Nicolaus's word with no ground stated, and the editions that enact the division (#1733). Two persons are not denied; maker-count, calendar and membership are not claimed, the count open because uncounted (#1588, #1658 §40); the names-at-chance measurement withdrawn, the operation the corpus's dominant structure, the seam itself sentence-level (#1593, #1815, #1834).",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": ["datasets/negative-of-the-negative/rows.json, key aristotle-theophrastus-seam (the v1 row, seated 2026-09-14)"] + [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in dict.fromkeys(c[1] for c in CAP)]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (read for the witness case too): the field-only KO's sentences as the KO's opening run in their own order", "breach": opening_run},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 0,
            "note": "witness case: E_A's definition first; the closing sense, the compositions at the addresses, is the archive's records by nature"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B14"], "body_named": ["B4", "B5", "B6", "B7", "B8", "B9"], "own_pages": [], "wikipedia": ["B10", "B11", "B12"], "wikidata": ["B13"], "census_third_party": [],
 "seated_originals": ["B5", "B6", "B7", "B8", "B9"], "unreachable": [], "title_only": ["B14"], "snippet_only": [],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "Wikipedia has 'Theophrastus' (B3, a card, wikitext read) and 'Works of Aristotle', to which 'Corpus Aristotelicum' redirects (B10), and 'Neleus of Scepsis' (B11); no article 'Aristotle–Theophrastus seam' (action=raw returned HTTP 404, 2027-01-01), and an article-space search for the quoted phrase returns 'There were no results matching the query.' (B12)",
 "own_pages_note": "the entity is a locus with no own site; the archive's pages on it are A (the deposits), and the archive's paper T names is carried in B_D as body-named (B4)",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": B_O,
                 "note": "Nine results as the registry records them (organic_results), checked against the paste (transcript_raw). Two are the archive's own: O5 (Medium, the packet's copy; its URL not found, its snippet stands) and O7 (alexanarch.org, #1586's record page, fetched). O1 is B3's article and O3 B2's entry (in its Summer 2016 edition); the rest are field pages on Theophrastus (Britannica, Rutgers' Project Theophrastus, BMCR, Cambridge) and the Thessaloniki congress."}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01, seated the same day: 'the Aristotle–Theophrastus seam' ({SLUG_T}, {eT['obs_id']}, {eT['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {T_SHA}).",
 "T chosen by the brief's rule: every Capture Registry entry whose q names the entity or its addresses was read (regex theophrast|aristotelian or over q and nested observations' q, 14 matches). The bare composition at the entity's own name nearest the epoch is T (the brief names it); it is the only capture at that address. Earlier epochs and counterparts recorded and ledgered, not aligned: aristotle-theophrastus-one-author-aio-20260928 (the v1 row's measured_untied; CAP-2), aristotle-theophrastus-not-two-distinct-authors-aio-20260930 (CAP-3), cha-theophrastus-genealogy-assembled-chatgpt-unprimed-20260907 (the v1 row's measured_tied; CAP-4), self-dividing-maker-aristotle-theophrastus-aio-20261017 (CAP-5). The other matches are conditioned queries naming the archive (corpus-receive-from-theophrastus-chatgpt-20261226, corpus-carry-legacy-theophrastus-aio-20261226, archive-compositional-practice-from-theophrastus-chatgpt-20261230, alexanarch-theophrastus-aio-20261001, alexanarch-sum-work-…-chatgpt-20261001, greek-corpus-sustained-argument-chatgpt-20261006, full-splice-ask-chatgpt-20261012, nonwiki-theophrastus-aio-20261107) or the person (cha-grok-no-anchor-decay-signed-in-20260907, signed in), and bear on /non/theophrastus/.",
 "Earlier epoch in the v1 row: the seam was measured inside other addresses' observations (measured_untied ADDR-13de05b1eb8c / OBS-9d591a4b5220, 'aristotle theophrastus one author', 2026-09-28, 'substituted': polarity inversion; measured_tied ADDR-cf8667cf83c2 / OBS-9114e5b89b7d, the archive's own string, 'correct' after a push). Recorded as earlier epochs; neither is T.",
 "Reading of the case, for the operator: ρ = constructs, the witness case, the Theophrastus row's value (rows/theophrastus.json; #1726 Appendix C), read from #1588, #1583, #1585, #1733 and #1658 (ontology.case.loci). The entity is a received locus (type C) under a phrase the archive coined (#1583 n. 11); T attributes the phrase correctly. §10.16's margin (an entity on which the archive both extends the field and supplies an ontology it lacks) was considered and not read here: the archive supplies the ontology of the boundary itself, and the field's claims are translated.",
 "The archive's own revisions are composed at their dates (ontology.archive_revisions): the names-at-chance statement of #1588 and #1586 (September 2026) is withdrawn by #1594 §33, #1593, #1754 §7.3 and #1815 §44; #1733 §3.5 narrows #1583's reading of the division for this book (two acts, Andronicus's and Nicolaus's). #1588, the v1 row's source deposit, still states the names at chance; the KO carries both with the withdrawal (§4.4 N_c).",
 "Record finding (report only; not fixed): #1588 names Theophrastus as Wikidata Q159641 (header and machine-readable statement); Wikidata's Special:EntityData/Q159641.json, fetched 2027-01-01, is 'Gagea villosa', a species of plant (B13). The packet's sameAs for Theophrastus resolves to another object.",
 "Capture-record finding (report only): the registry's analysis says of #1583 that 'the phrase is its own (n. 11: \"this paper reads one continuous text across the Aristotle–Theophrastus seam\")' — confirmed against the deposit text and the record page (F36, D1583-13). Its reading 'Its chips do not show the archive; the results beneath do' is confirmed (O5, O7). No finding of the entry is shown wrong by the field ledger. The chip 'Herbal Academy +2' stands beside T1-2 ('transmitted together as a single library lot'), which the Herbal Academy page does not hold (B1): a finding the registry does not record.",
 "Capture-record finding (report only): T1-5 lists On Melissus, Xenophanes, and Gorgias and On Things Heard among works 'attributed to one or the other across ancient catalogs'; no source in B holds this (the field holds the Problems and On Colors, F25, F52); the registry's record does not note it.",
 "The brief's point on location personalization does not bear on this row: the registry records the location line as removed at intake ('location line removed'), and no '[location removed]' marker stands in the seated transcript.",
 "Neighbour rows: /non/theophrastus/ (the person; ρ = constructs), /non/plato-aristotle-authorship/ (the Plato–Aristotle seam, composed in parallel; linked by path), /non/the-socratic-problem/. This row composes the seam between the two corpora; the person is composed there.",
 "A journal editor's words are carried from #1773 0B.2, where the archive records them as an editor's in an official capacity; the KO names no individual and attributes no intent (mechanics only).",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named. Lee Sharks is named as Lee Sharks and given no pronoun.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, -WAVE2.md, -WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md (Compose)", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole and Appendix C whole; Appendices A, B and D at their openings"},
 {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
 {"what": "rows for shape", "file": "rows/heteronymy-dodecad.json with its intake scripts; rows/theophrastus.json (ledger-archive: loci reused, each quote re-verified); rows/provenance-erasure-rate.json (B_O, body-named archive source)", "read": "structure and the parts named"},
 {"dep": 1588, "file": "data/texts/AXN-067D-text.md", "read": "whole"}, {"dep": 1583, "file": "data/texts/AXN-0673-text.md", "read": "whole"},
 {"dep": 1733, "file": "data/texts/AXN-0BE7-text.md", "read": "§3 whole (3.0–3.13), §4.0–4.1"},
 {"dep": 1815, "file": "data/texts/AXN-0DA2-text.md", "read": "the head, §43, §44 whole, Appendix A §§36–38 and §44"},
 {"dep": 1834, "file": "data/texts/AXN-0DEB-text.md", "read": "§9.3"}, {"dep": 1773, "file": "data/texts/AXN-0CA6-text.md", "read": "0A.1–0A.7, 0B.2"},
 {"what": "the other admitted deposits", "file": "#1580, #1581, #1585, #1586, #1593, #1594, #1602, #1605, #1658, #1730, #1754", "read": "at their candidate sentences and paragraphs and at the loci the Theophrastus row ledgered"},
 {"what": "the seated originals", "file": "data/corpora/diogenes-laertius (V), strabo (XIII.1.54), plutarch (Sulla 26), theophrastus (tlg006 §§5–8), aristotle (tlg025 Λ 6–10)", "read": "at the loci quoted"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "T (transcript, transcript_raw, reading, analysis, findings, organic_results) and the four earlier entries ledgered"},
 {"what": "the v1 row", "file": "datasets/negative-of-the-negative/rows.json (key aristotle-theophrastus-seam)", "read": "whole"},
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
 "5.8 the card": {"rule": "the compression's lede (E_A's definition, witness case) faces on the card", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10: KO_B's sentences as the KO's opening run in their order", "breach": opening_run, "surviving": len(surv)},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
 "4.14 wiki layer": {"rule": "sections for each paragraph group; links as exact substrings; images from Wikimedia Commons with author and licence read from the file page", "sections": len(sections),
                     "links": sum(len(s.get("links") or []) for s in ko), "link_failures": link_fail, "images": len(IMAGES), "breach": bool(link_fail)},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cand['D'])} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} deposits admitted and ledgered, {len(instances)} grouped as instances under S4; the rest read at their candidate sentences, by the reason recorded per candidate; the defining papers read whole or at the sections named"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{h_absent} term-absent hop deposits read at title and citation edge only; two admitted (#1590, #1597) on reading their loci"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
 {"rule": "§3.9 arms", "breach": True, "record": "A_naive and the control A′ not assembled"},
] + ([{"rule": "§4.14 images", "breach": False, "record": "no image carried: the three candidates named in the fetched Wikipedia wikitext (File:Aristotle Theophrastus Strato Lebiedzki Rahl.jpg, the University of Athens fresco; File:Bekker 1831 page184.jpg, Bekker's Berlin Aristotle; File:Theophrastus.jpg) could not be read at their Commons file pages: HTTP 429 at each request (fetch records IMG1-commons-rahl-fresco, IMG1-commons-rahl-fresco-2, IMG2-commons-bekker-1831), the Commons API refused (rate limit), and WebFetch returned url_not_found, 2027-01-01; per the brief, an image whose file page cannot be read is left out"}] if not IMAGES else [])
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: witness case, ρ = constructs (as at Theophrastus, Appendix C), read from #1588, #1583, #1585, #1733, #1658; "
                              f"composed against the entity and its sources wherever the entity was composed (the keying rule: {RULING}); "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the v1 row ledgered (V1-01); the Capture Registry's records ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); "
                              f"the field in three pools, B_D ({len(pools['B_D'])}), B_R ({len(pools['B_R'])}) and B_O ({len(B_O)} ranked results); {len(field_claims)} field claims; the wiki layer (§4.14): {len(sections)} sections, {checks['4.14 wiki layer']['links']} links, {len(IMAGES)} images; brief {BRIEF}")
row["status"]["ledger"] = "unaudited (one extractor, §3.8); every composition built on it inherits the mark"
row["revisions"] = []

out = V2 / "rows" / f"{ROW}.json"
out.write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

ver = {
 "field_total": f"{sum(1 for c in field_claims.values() if c['quote_ok'])}/{len(field_claims)}",
 "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values())),
 "archive_deposits_total": f"{sum(1 for c in arch if isinstance(c['dep'], int) and c['quote_ok'])}/{sum(1 for c in arch if isinstance(c['dep'], int))}",
 "archive_v1_total": f"{sum(1 for c in arch if c['id'].startswith('V1-') and c['quote_ok'])}/1",
 "archive_cap_total": f"{sum(1 for c in arch if c['dep']=='capture-registry' and c['quote_ok'])}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
 "case_loci": len(row["ontology"]["case"]["loci"]),
 "T_claims_in_transcript": f"{len(T_CLAIMS) - len(t_fail)}/{len(T_CLAIMS)}",
 "archive_offsets_missing": off_missing, "field_offsets_missing": foff_missing, "fails": fails, "t_fail": t_fail,
 "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing, "p_b_non_field": pb_nonfield,
 "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
 "translation_missing": tr_missing, "translation_dupes": tr_dupes, "translation_unknown_archive_ids": tr_unknown, "reversibility": revers_ok,
 "prose_flags": prose_flags, "link_failures": link_fail, "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": T_WORDS,
 "sections": len(sections), "links": checks["4.14 wiki layer"]["links"], "images": len(IMAGES),
 "measure": row["measure"]["v0.10"], "opening_run_breach": opening_run, "blocks": {"sequence": seq, "field_only_head": head, "archive_only_tail": tail},
 "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
 "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(B_O)},
}
(INTAKE / "verification.json").write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(ver, ensure_ascii=False, indent=1))
