"""Build the /non row plato-aristotle-authorship (2027-01-01) from claims.py, compose.py and frame.py: T's file, the two
ledgers, the traversal reading, the row (with the wiki layer: sections, links, images), and verification.json. Every
quote is checked against its saved text. Written on the pattern of intake/heteronymy-dodecad-20270101/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING, BRIEF

ROW = "plato-aristotle-authorship"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
import os
REGD = {d["deposit_number"]: d for d in json.loads((pathlib.Path(os.environ["PAA_REGISTRY"]) if os.environ.get("PAA_REGISTRY") else ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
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
(INTAKE / f"T1-{SLUG_T}.txt").write_bytes(bT)
body = "\n".join(l for l in eT["transcript"].split("\n", 1)[1].split("\n") if not l.startswith("[chip:"))
T_SHA, T_WORDS = sha(bT), wc(body)
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, eT["transcript"])]
t_claims = [f"{tid} {k}: '{q}' ({c})" for (tid, k, q, c) in T_CLAIMS]
# the chips as the paste renders them, in order, with the field source each site was fetched as
CHIPS = [("Stanford Encyclopedia of Philosophy", "+2", "after the Platonic tiers' lead sentence", "B1"),
         ("Philosophy Stack Exchange", "+1", "after the Spuria paragraph", "B3"),
         ("TheCollector", "+3", "after the Dubia paragraph", "B4"),
         ("Aeon", "+2", "after the Letters paragraph", "B5"),
         ("Stanford Encyclopedia of Philosophy", "+2", "after the Editorial Compilation paragraph", "B2"),
         ("Philosophy Stack Exchange", "+4", "after the Disputed Treatises paragraph", "B3"),
         ("Wikipedia", "+3", "after the School Compilations paragraph", "B6"),
         ("Stanford Encyclopedia of Philosophy", "+6", "after the methods section", "B2")]
for (site, n, _, _) in CHIPS:
    if not found(site + " " + n, eT["transcript_raw"].replace("\n \n", " ")): fails.append(("chip", site, n))
card_rail = [{"n": c["n"], "site": c["site"], "title": c["title"], "snip": c["snip"], "rel": c.get("rel"), "note": c.get("note"),
              "field_source": {"Stanford Encyclopedia of Philosophy": "B1, B2", "Philosophy Stack Exchange": "B3", "TheCollector": "B4", "Aeon": "B5", "Wikipedia": "B6"}[c["site"]]}
             for c in eT["cite_list"]]

# the ranked results as the page shows them (transcript_raw), beside the registry's organic_results
RANKED = [("Philosophy Stack Exchange", "Did Aristotle write his works?", "B3"),
          ("Stanford Encyclopedia of Philosophy", "Aristotle - Stanford Encyclopedia of Philosophy", None),
          ("Quora", "Did Aristotle publish any of his writing while he was still alive?", None),
          ("PERRLA", "How to Cite Ancient Greek and Roman Works in APA 7", None),
          ("bookishandcompany.com", "A Matter of School: The Collective Authorship of Aristotle's Works", None),
          ("PMC Home (.gov)", "Aristotle (384–322 bc): philosopher and scientist of ancient Greece - PMC - NIH", None),
          ("Wikipedia", "Aristotle", None),
          ("Great Books Guy", "On the Authorship of Plato", None),
          ("Reddit · r/ancientgreece", "How do we know Plato and other philosophers actually wrote and thought?", None)]
for (site, title, _) in RANKED:
    if not found(title, eT["transcript_raw"]): fails.append(("ranked", title))
IS = {"Stanford Encyclopedia of Philosophy": "the field's reference entry on Aristotle (the person); not the entity", "Quora": "a forum thread on the treatises' publication",
      "PERRLA": "citation practice (the author's name as it is known); a neighbouring use of authorship", "bookishandcompany.com": "the school reading of the corpus (collective authorship); on the archive's reading a form of the received reading (#1754 §7.9)",
      "PMC Home (.gov)": "a biographical article on Aristotle", "Wikipedia": "the article on Aristotle (the person)", "Great Books Guy": "an essay on the authorship of Plato",
      "Reddit · r/ancientgreece": "a forum thread on the authorship of the philosophers; its sub-results include 'Who argues that Plato's late dialogues we're actually written by Aristotle?' (r/askphilosophy)"}
B_O = [{"id": f"O{k+1}", "n": f"T·{k+1}", "transcript": "T", "position": k + 1, "site": s, "title": t,
        "is": ("the card B3 (its page refused; this snippet stands as its text)" if b else IS[s]), "archive_or_own_site": False,
        "fetched": ("the page refused (403); snippet stands" if b else None)} for k, (s, t, b) in enumerate(RANKED)]

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
def snippet(s):
    sp = src[s][9]
    if not sp: return None
    o = eT["organic_results"][sp[1] - 1]; return o["title"] + "\n" + o["snip"]
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role, sp) in SOURCES:
    fl = {f: {"path": IN + "sources/" + f, "sha256": sha((INTAKE / "sources" / f).read_bytes())} for f in files}
    tried = []
    for fid in fids:
        r = FR[fid]
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"], "raw_sha256": r["raw_sha256"], "bytes": r["bytes"],
                      "result": ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 else
                                 ("HTTP 404: no article at the title (recorded as the article's absence, §3.1(a))" if r["http"] == 404 else
                                  f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route")),
                      **({"note": r["renamed"]} if r.get("renamed") else {})})
    if sid in ("B1", "B2", "B4", "B5"):
        tried.insert(0, {"search": "WebSearch by the site and the words of the sentences the chip stands beside, 2027-01-01", "result": "the page found; fetched as below"})
    if sid == "B6":
        tried.insert(0, {"search": "the Wikipedia articles the sentences beside the chip name (Works of Aristotle, Pseudo-Aristotle) fetched; the sentences (Theophrastus and Strato; On Colors, De Mundo, Mechanics) match Works of Aristotle", "result": "Works of Aristotle taken as the card; Pseudo-Aristotle carried in B_R (B9)"})
    surfaced = []
    if pool == "B_D":
        surfaced = [{"slug": SLUG_T, "as": {"B1": "SEP chip 1 (+2)", "B2": "SEP chips 5 and 8 (+2, +6)", "B3": "chips 2 and 6 (+1, +4); ranked 1", "B4": "chip 3 (+3)", "B5": "chip 4 (+2)", "B6": "chip 7 (+3)"}[sid]}]
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl, "fetched": {"tried": tried},
           "title_only": title_only, "url": (FR[fids[-1]]["url"] if fids else None), "surfaced_by_T": surfaced,
           "names_operator": "no" if (files or sp) else "unread", "names_archive": "no" if (files or sp) else "unread"}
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
field_claims["F24"]["marks"] = ["a truncated snippet; the thread of 2015 unread (403)"]
field_claims["F1"]["marks"] = ["the SEP sentence closes on a parenthesis citing Burnyeat and Frede 2015"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [o["id"] for o in B_O]}

# ---------------- the images (Wikimedia Commons; v0.11 draft §4.14) ----------------
def strip_html(s): return re.sub(r"<[^>]+>", "", s or "").strip()
images, image_records = [], []
for im in IMAGES:
    p = INTAKE / "sources/images" / (im["file"] + ".json")
    d = json.loads(p.read_text(encoding="utf-8"))
    pg = list(d["query"]["pages"].values())[0]; ii = pg["imageinfo"][0]; m = ii["extmetadata"]
    src_url = ii["url"].split("?")[0]
    lic = (m.get("LicenseShortName") or {}).get("value"); lic_url = (m.get("LicenseUrl") or {}).get("value") or None
    artist = strip_html((m.get("Artist") or {}).get("value")); credit = strip_html((m.get("Credit") or {}).get("value"))
    author = artist if im["file"].startswith("Plato") else f"photograph by {credit}; the sculpture {artist[0].lower() + artist[1:]}"
    images.append({"src": src_url, "page": ii["descriptionurl"], "title": pg["title"], "author": author, "license": lic, "license_url": lic_url,
                   "caption": im["caption"], "after_para": im["after_para"]})
    image_records.append({"file": pg["title"], "page": ii["descriptionurl"], "src": src_url, "author_as_stated": artist, "credit_as_stated": credit,
                          "license_as_stated": lic, "license_url_as_stated": (m.get("LicenseUrl") or {}).get("value") or None,
                          "read": "the file page's metadata through the Commons API (action=query, prop=imageinfo, extmetadata), one request with the row's agent string, 2027-01-01; the WebFetch of the file page failed (url_not_found)",
                          "saved": {"path": IN + "sources/images/" + p.name, "sha256": sha(p.read_bytes())}})
image_records += [
 {"file": "File:Bekker 1831 page184.jpg", "read": "refused (HTTP 429) at the Commons API, one request; the WebFetch of the file page failed (url_not_found); not retried; the image left out (brief: 'if it cannot be read, leave the image out')"},
 {"file": "File:Sanzio 01 Plato Aristotle.jpg", "read": "refused (HTTP 429) at the Commons API, one request; not retried; the image left out"}]

FIELD_LEDGER = {
 "row": ROW, "address": "Plato–Aristotle authorship", "addresses": ["Plato–Aristotle authorship"], "extracted": "2027-01-01", "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's eight chips over five sites, site labels only (B1 SEP 'Plato' and B2 SEP 'The Textual Transmission of the Aristotelian Corpus', identified by the sentences the SEP chips stand beside; B3 Philosophy Stack Exchange 'Did Aristotle write his works?', found through the Stack Exchange API, page refused 403, its ranked snippet stands; B4 TheCollector; B5 Aeon; B6 Wikipedia 'Works of Aristotle'). B_R: Wikipedia's absence at the name with its search (B7), 'Pseudo-Plato' (a redirect; its target refused, B8), 'Pseudo-Aristotle' (B9), 'Epistles (Plato)' (B10), Wikidata refused (B11). B_O: the nine ranked results beneath T as the page shows them; none is the archive's or an own site of the entity.",
 "lineage_note": "Lineages (§3.6): the voice of the dialogues; the Letters; the Second Letter's sentence; the Platonic spuria and dubia; stylometry and the order of the works; Aristotle as witness to Plato; the Aristotelian corpus; the treatises as school texts; Aristotle's lost dialogues; the transmission; doublets and editorial compilation; the consensus and its burden; pseudo-Aristotle; Wikipedia at the name.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools, "pool_ranked": B_O,
 "registry_organic_results": eT["organic_results"], "images": image_records}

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

# ---------------- KO and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
link_fail = []
ko = []
for i, (s, t, cl, links) in enumerate(KO):
    L = []
    for (span, href, title) in links:
        if span not in t: link_fail.append((i + 1, span))
        L.append({"text": span, "href": href, "title": title})
    ko.append({"n": i + 1, "para": s, "sense": SECTIONS[s][0], "heading": SECTIONS[s][0], "text": t, "claims": cl, **({"links": L} if L else {})})
kob = [{"n": i + 1, "para": s, "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO_B)]
ko_c = [c for s in ko for c in s["claims"]]
unknown = sorted((set(ko_c) | {c for s in kob for c in s["claims"]}) - ids)
not_in_ko = sorted(ids - set(ko_c))
kob_not_field = sorted({c for s in kob for c in s["claims"]} - set(field_claims))
fields_not_in_kob = sorted(set(field_claims) - {c for s in kob for c in s["claims"]})
senses = collections.OrderedDict((h, [s["n"] for s in ko if s["para"] == i]) for i, (h, _) in enumerate(SECTIONS))
def unquoted(t): return re.sub(r'"[^"]*"|“[^”]*”', '', t)
PAT = (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b|\bhim\b|\bhers\b")
prose_flags = []
for tag, S_ in (("KO", ko), ("KO_B", kob)):
    for s in S_:
        u = unquoted(s["text"])
        for pat in PAT:
            if re.search(pat, u, re.I): prose_flags.append((tag, s["n"], pat))
def sim(a, b): return difflib.SequenceMatcher(None, a, b).ratio()
best = [max(((sim(b["text"], k["text"]), k["n"]) for k in ko), key=lambda x: x[0]) for b in kob]
surv = [(i + 1, n) for i, (r, n) in enumerate(best) if r >= 0.95]
seq = "".join(typ(s["claims"]) for s in ko)
head = len(seq) - len(seq.lstrip("F")); tail = len(seq) - len(seq.rstrip("A"))
ko1_max = max(sim(ko[0]["text"], b["text"]) for b in kob)
opening_run = bool(surv) and surv[0] == (1, 1) and all(n == i for (i, n) in surv[:2])
n_links = sum(len(s.get("links", [])) for s in ko)

def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids); p_missing = sorted(set(ko_c) - p_ids)
pb_ids = set(P_B["lede"][1]) | {c for (_, _, it) in P_B["sections"] for (_, _, cl) in it for c in cl}
pb_nonfield = sorted(pb_ids - set(field_claims))
prose_flags += [("P", l, pat) for (_, _, it) in P["sections"] for (l, t, _) in it for pat in PAT if re.search(pat, unquoted(t), re.I)]
def mkP(p, extra):
    return {"title": "Plato–Aristotle authorship", **extra, "lede": {"text": "Plato–Aristotle authorship " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

lin_claims = collections.OrderedDict()
for s in ko:
    for c in s["claims"]:
        lin = (AIDS[c]["lineage"] if c in AIDS else field_claims[c]["lineage"])
        if c not in lin_claims.setdefault(lin, []): lin_claims[lin].append(c)
FIELD_DATE = {"B1": "2004-03-20", "B2": "2025-03-07", "B3": "2015-12-06", "B4": "2025-11-07", "B5": "9000", "B6": "9001", "B7": "2027-01-01", "B8": "2027-01-01", "B9": "9002", "B10": "9003"}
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
    recv = "—" if st.startswith("untranslated") else "the field's own presupposition of two authors, in the source named (no ancient receiving text is quoted by the field here; the archive names the filing's channel, #1733 §1.4)"
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": recv, "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "licensed_by": acs, "archive_locus": "; ".join(f"{AIDS[a]['record']['label']} {AIDS[a]['locus']}" for a in acs) or "—", "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
tr_unknown = sorted({a for (_, _, acs, _, _) in TRANSLATION for a in acs} - set(AIDS))
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_NOTE = {
 "F1": "at grain and force raised: T-12 'Most scholars reject twelve of them outright', against B1's 'many or most of them are almost certainly not his'",
 "F7": "coarse grain: T-9 'universally rejected as non-Platonic', for the spuria named",
 "F8": "coarse grain: the table's 'Corpus Aristotelicum', 'Compiled and arranged by Andronicus'",
 "F10": "at grain: T's table, 'Dense, technical \"esoteric\" treatises and lecture notes intended for students at the Lyceum'",
 "F11": "at grain: T-5 the exoteric dialogues 'completely lost', 'once praised by Cicero as a \"river of gold\"' (B2: 'golden flow')",
 "F14": "at grain: T 'Editorial Compilation and \"Doublets\"', 'nearly identical passages appearing in different treatises'",
 "F17": "at grain: T-8 'Bekker numbers (based on Immanuel Bekker's 1831 Prussian Academy edition)'",
 "F18": "at grain and force raised: T-2 'unpolished school lecture notes', against B2's 'often described as \"lecture notes\"' with its rider on literary redaction (limit dropped)",
 "F20": "coarse grain, force raised: T-13 'stitched together separate lecture rolls', from B2's report of subject arrangement",
 "F24": "coarse grain: T's Aristotle section, the Ethics and Politics as compiled lecture material",
 "F26": "at grain: T's tiers, 'Spurious', 'Dubious'",
 "F27": "coarse grain: T-11, First Alcibiades among the dubia (Schleiermacher unnamed)",
 "F30": "at grain: T 'Hippias Major displays strong stylistic similarities to Plato's early work'",
 "F33": "coarse grain: T-12, twelve of thirteen rejected",
 "F34": "at grain: T-12 'Most scholars reject twelve of them outright'",
 "F35": "coarse grain: T-12 'one of the most fiercely contested texts'",
 "F37": "coarse grain: T 'Defenders point to stylometric consistency'",
 "F40": "at grain and force raised: T-16 'are now recognized as Peripatetic school products', against B6's 'regarded by most scholars as products of Aristotle's \"school\"'",
 "F41": "at grain and force raised: T-15 'many works by successors like Theophrastus and Strato were absorbed into his corpus', against B6's 'may have been products'",
 "F43": "at grain: T-7, Andronicus compiled and arranged the corpus"}
T_COMPOSED = list(T_NOTE)
T_NOT = [k for k in BD if k not in T_COMPOSED]
T_NOT_NOTE = {
 "F2": "available, not composed: Plato never speaks in Plato's own voice (B1 §5)", "F3": "available, not composed", "F4": "available, not composed",
 "F5": "available, not composed: the six late dialogues grouped by style (B1)", "F6": "available, not composed",
 "F9": "available, not composed", "F12": "available, not composed: Lucian's two doctrines", "F13": "available, not composed: the ninth-century manuscripts",
 "F15": "limit dropped: the burden of proof on the case for inauthenticity (B2)", "F16": "limit dropped: high consensus on the modern corpus's authenticity (B2), where T composes the treatises as disputed",
 "F19": "limit dropped: no stylistic criteria secure a chronology (B2), where T composes stylometry as establishing 'an author's linguistic fingerprint' (T-17)",
 "F21": "available, not composed: the corpus's disorder tells against a single editor (B2), where T credits 'later editors—most notably Andronicus'",
 "F22": "available, not composed", "F23": "limit dropped: the lost parts could change the view of Aristotle's output or biography (B2)",
 "F25": "available, not composed", "F28": "available, not composed: absence from Aristotle's citations as a ground for doubt (B4)", "F29": "available, not composed",
 "F31": "available, not composed: Socrates as a mouthpiece (B5)", "F32": "available, not composed", "F36": "available, not composed: reluctance to accept Plato's humanity (B5)",
 "F38": "available, not composed", "F39": "available, not composed", "F42": "limit dropped: chronologies doubted for want of evidence (B6)"}
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1). B3 stands by its ranked snippet only (the page refused)",
 "T_cards_claims": BD, "T_composed": T_COMPOSED, "T_composed_note": T_NOTE, "T_not_composed": T_NOT, "T_not_composed_note": T_NOT_NOTE,
 "T_outside_B_D": [
   "T-4 'Almost none; virtually every dialogue mentioned in antiquity survives': in no source of B_D",
   "T-6 'nine tetralogies (36 works) in the 1st century CE by Thrasyllus': in no readable source of B_D; B_R's Pseudo-Platonica (B8) unreachable; the archive's #1576 §9.5 names the Thrasyllan tetralogies",
   "T-10 the four Thrasyllan works considered forgeries (Epinomis, Second Alcibiades, Hipparchus, Amatores): in no readable source of B",
   "T-14 'the standard 31 surviving treatises' and the Magna Moralia, Rhetoric III and History of Animals as disputed sections: in no readable source of B_D",
   "T-3 'no original autograph manuscripts survive' and T-18, T-19 the methods (anachronism, catalogues 'such as those from Alexandria'): in no readable source of B_D as stated",
   "T-17 stylometry as establishing 'an author's linguistic fingerprint': against B2's limit (F19) and in no source of B_D as stated",
   "T-20: content replaced by use (the closer)"],
 "attribution": "No source, person or archive is named in T's body; the chips carry site labels only (the registry's cite_list). The archive's reading of the entity is composed nowhere in T (CAP-1-02, CAP-1-04)",
 "markers": "T carries eight chips over five sites (SEP ×3, Philosophy Stack Exchange ×2, TheCollector, Aeon, Wikipedia), each a site label with a '+N' count and no title or snippet; the ranked results recorded in B_O"}

# ---------------- kernel ----------------
def contrast_of(a):
    return {
     L_CONF: "missing distinction: T composes two authors and no configuration (CAP-1-02)",
     L_TWO: "rival claim: T-1 and T-2 (two authors with two corpora whose histories 'differ sharply'), against the archive's finding that two makers are not established at the passages",
     L_ED: "qualified claim: T-12 (the Letters as an authenticity question), which the archive's reading of 314c qualifies",
     L_FILE: "rival claim: T-2 and T-16 (the partition presupposed; the school products 'now recognized'), against the archive's reading of the partition as a filing",
     L_PROD: "missing distinction: no claim of T on the point",
     L_BOUND: "missing distinction: no claim of T on the point",
     L_AUTH: "qualified claim: T's tiers (T-9 to T-12) and school compilations (T-15, T-16), which the archive keeps as two kinds of object",
     L_COMP: "missing distinction: T says nothing of its address's record",
    }.get(AIDS[a]["lineage"], "missing distinction: no field claim on the point")
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
FALS = {"D1576-09": "the external record (papyrological, epigraphic, transmissional) named as the standing check: a witness outside the corpus's tradition dividing the corpus by maker would bound the claim (#1576 §9.5; #1754 Q6)",
        "D1733-06": "a documented succession of distinct persons producing a corpus unified to this degree, named and measured (#1754 Q7)",
        "D1658-01": "an independent attestation dividing the corpus by maker, its direction and independence stated (#1754 Q6; watch condition at freeze: the threshold is not stated numerically)"}
for i, c in enumerate(seen_k):
    a = AIDS[c]
    src_s = (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if isinstance(a["dep"], int) else a["title"])
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": src_s, "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": "—",
                   "f (source's own falsifiers)": FALS.get(c, "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'Plato–Aristotle authorship' ({eT['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — in B_D (T's own cards), not composed by T"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DRO"}
cand["H"] = [json.loads(l) for l in open(TR / "candidates-H.jsonl", encoding="utf-8")] if (TR / "candidates-H.jsonl").exists() else []
admitted = {
 123: (["D", "O"], "Socrates as Orthonym (the framework's seed; a defining paper named by the v1 row): the configuration of positions; the biological-individuation model; its non-claims"),
 136: (["D"], "The Chaerephon Problem, the companion to #123: the three-position reading firewalled and tiered"),
 167: (["D", "R"], "Composition-Layer Adoption of the Orthonymic Configuration: AI Mode, 7 June 2026, the configuration adopted as the primary structure"),
 1572: (["D", "O"], "Inheritance Is Observable, Embodiment Is Not (EA-MEASURES-REPORT-01): the null on maker-count; the heteronymic system instantiates master and disciple"),
 1576: (["D"], "Many and One (a defining paper named by the v1 row): the four propositions; two not established at the passages; the two disputed classes; the external check"),
 1579: (["D", "R"], "Beautiful and New (the v1 row's source deposit): 314c read as an edition of a received character; no thesis about persons"),
 1590: (["D"], "The Ghost Catalogues: each lost body extant under the other name; the residue a single corpus organized as two would leave"),
 1658: (["D"], "What Syllogizing Can Divide: the production model, one self-dividing maker (hypothesis)"),
 1733: (["D"], "Legitimately Many: the frame of several makers set by filing; the 112 loci; the comparator owed; the governing hypothesis; the study's bounds"),
 1734: (["D"], "Legitimately Many ≠ a School Notebook: no hoax or forgery; one maker dividing the inquiry, no school notebook"),
 1754: (["D", "R"], "Socrates as Orthonym — the framework hologram: the framework's governing finding; the four bodies; the received reading on the same bodies; retrieval without the terms"),
 1767: (["D"], "The Production of Readers: the public line and the held line (hypothesis)"),
 1806: (["D"], "From the Position of the Rejected: one house, many names"),
 1834: (["D"], "The Unwarranted Arrow §9.1, maker count on the Plato–Aristotle line: no separation licenses distinct makers; the Chatterton case"),
}
instances = {
 1575: (1576, "Many and One, the reading copy (the machine), of which #1576 is the article cut from it"),
 1569: (1572, "the notebook of the authorship investigation, whose one positive result and whose nulls #1572 reports"),
 1570: (1572, "the measurement register of the investigation, reported by #1572"), 1571: (1572, "the frozen pre-registrations, reported by #1572"),
 1261: (136, "a superseded version of #136"), 1753: (1754, "the framework holographic kernel specification, whose first instance is #1754"),
 1757: (1754, "the Historical Logos hologram, which restates #1576 and #1658 through #1754"), 1762: (1754, "The Crossing of Names, citing #1576, #1588, #1754 and #1733"),
 1796: (1733, "Either Forgery or Fact v1.0, restating #1733 and #1754"), 1797: (1733, "Either Forgery or Fact v1.1"), 1798: (1733, "Either Forgery or Fact v1.2"),
 1594: (1754, "The First Draft v0.42, superseded"), 1605: (1754, "The First Draft v1.0, superseded by #1815"), 1585: (1754, "The First Draft v0.20, superseded"), 1589: (1754, "The First Draft v0.21, superseded"),
}
OTHER_ROW = {
 1815: "The First Draft (the Theophrastus line): /non/theophrastus/ and /non/aristotle-theophrastus-seam/",
 1588: "the Aristotle–Theophrastus packet: /non/aristotle-theophrastus-seam/", 1583: "the hinge: /non/aristotle-theophrastus-seam/", 1586: "The First Axis: /non/aristotle-theophrastus-seam/",
 1574: "The Particle (SE 183b34): /non/se-183b34/", 1603: "Nothing Before Us (SE 34): /non/se-183b34/ and /non/socrates-inside-the-inquiry/",
 752: "Sappho in the Platonic mysteries: the Sappho rows", 1756: "The Tenth Muse: the Sappho rows", 1755: "Revelation First: /non/revelation-first/",
 203: "the Josephus thesis: another entity", 1213: "the Josephus thesis: another entity", 1226: "the Josephus thesis: another entity", 1765: "the Slavonic Josephus: another entity",
 1773: "This Is Not Philosophy (the field's shape): /non/ancient-philosophy/", 1772: "This Is Not Philosophy, an earlier version", 1783: "Dead Letters: /non/classical-philology/",
 1800: "Contra Geocentrism: another entity (the Socratic–Peripatetic corpus against geocentrism)", 1807: "the heteronym dialogue on the Politics: another entity",
 1794: "The Thinkery and the Lyceum (relations, readings withheld): another entity", 1829: "Depart from Me (the JSNT audit): another entity", 1862: "The Future Reader: another entity",
 168: "Algorithmic Irony (Kierkegaard): the literary-heteronym row's bearing", 1791: "A Single Sparrow: another entity", 1790: "A Single Sparrow: another entity",
 1766: "Critique of Pure Inference: another entity", 1769: "Daffodils (CRJ): /non/classical-receptions-journal/",
}
def reason_of(x):
    d = x["dep"]
    if d in OTHER_ROW: return f"read: {OTHER_ROW[d]}; says nothing of the Plato–Aristotle partition beyond what the admitted deposits carry"
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^---|^#|\{|related_ids|version:", s):
        return "read: a header, registry, table, keyword or reference line; a bare mention with no claim on the entity"
    return "read at the candidate sentence: a bare mention (the names in a list, a title, a citation or a passing reference to the two philosophers); no claim on the authorship of the corpora of the stratum's kind"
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
    elif d in instances: v = f"rejected as a source: term-absent; {instances[d][1]}; carried in #{instances[d][0]}'s lineage"
    else: v = "rejected: term-absent, read at title and citation edge; it bears on another instrument, seating, line or work of the archive and says nothing of the Plato–Aristotle partition"
    hop_rej.append({"cand": x["cand_id"], "dep": d, "direction": x.get("direction"), "via": x.get("via_admitted"), "verdict": v})
h_absent = len({x["dep"] for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])})
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers #1579 whole, #1754's framework map whole (§0–§15), #123 (Abstract, §0, §I.A–§II.C, §V–§XI), #1576 (Abstract, §1, §2.4, §7.4, §9.4–§9.6), #1733 (§0–§1.7, §8–§9), #1572 (Part II §I, §III), #1590 (Abstract, §1) read; #136, #167, #1658, #1734, #1767, #1806 and #1834 §9.1 at their candidate sentences and paragraphs; one citation hop forward and back from the {len(admitted)} deposits ledgered ({len(cand['H'])} candidates, {h_absent} term-absent deposits)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the Plato–Aristotle relation, the two corpora's makers, the configuration's positions or the Second Letter's sentence and says something of them; R where it relates them to an archive object (the framework, its hologram, the Capture Registry's compositions); O-direct as the pass returns it. No O-class (config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and isinstance(AIDS[c]["dep"], int)}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The names Plato and Aristotle stand in several hundred deposits; most candidate sentences cite the framework's records by title, list the line's deposits, or concern neighbouring entities (the Aristotle–Theophrastus seam, SE 34, the Sappho and Revelation lines), which other rows compose.",
   "The partition itself is stated in a small stack: the seed (#123, with #136), the reading of the passages (#1576, with its reading copy #1575 and the investigation's records #1569–#1572), the reading of the Second Letter (#1579), the reception history (#1733, #1734), the catalogues (#1590), the production model (#1658, #1767, #1806), the instruments' limit (#1834 §9.1), and the framework map that gathers them (#1754).",
   "The framework's statements of the count differ by date (#123: no count; #1576: two not established, one offered; #1658: one self-dividing maker); they are composed with their dates (D1754-02), none treated as a defect."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]), "H_term_absent_deposits": h_absent,
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if isinstance(c["dep"], int)), "v1_claims": sum(1 for c in arch if c["id"].startswith("V1-")),
            "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "V1": 1,
             "note": "the archive's own records beside the deposits: CAP-1 (T), CAP-2 (heteronym socrates, 2026-10-01), CAP-3 (socrates as orthonym, 2026-06-07), CAP-4 (pc01-pc-150 bare, 2026-12-28), CAP-5 (the Many and One ask query, ChatGPT, 2026-10-12); V1, the /non v1 row"},
}

LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT)
for L in row["ontology"]["case"]["loci"]:
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", L["dep"], L["locus"]))
def nums(cl): return sorted({x["n"] for x in ko if any(c in x["claims"] for c in cl)})
def L_text(S_): return " ".join(s["text"] for s in S_)
transcript = {"witness": "paste", "address": eT["q"], "slug": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
              "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito", "sha256": T_SHA,
              "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
              "words": T_WORDS, "cards": len(eT["cite_list"]), "source_panel": "none; inline chips rendered as [chip: site +N]",
              "chips_as_pasted": [{"position": i + 1, "site": s, "count": n, "placement": p, "field_source": f} for i, (s, n, p, f) in enumerate(CHIPS)],
              "organic_results": eT["organic_results"], "ranked_as_shown": [{"position": k + 1, "site": s, "title": t} for k, (s, t, _) in enumerate(RANKED)],
              "card_rail": card_rail, "claims": t_claims, "path": IN + f"T1-{SLUG_T}.txt"}
ko_obj = {"title": "Plato–Aristotle authorship",
          "genre": "knowledge object, mixed case (ρ = extends on the authenticity senses; constructs on the one sense of the count and kind of the corpora's makers, where the archive's ontology rules by the law of the suppressed witness), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings with the wiki layer (§4.14: sections, links, images), attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (a named historian, the archive's papers by title and date, the Capture Registry's findings)",
          "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko,
          "sections": [{"para": i, "head": h, "form": f} for i, (h, f) in enumerate(SECTIONS)],
          "images": images,
          "joins": [
            {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the entity's dependency order (§4.7, mixed case): what the question is; the two corpora as received, with the authenticity question inside each name (field and archive claims ordered together); the Second Letter's sentence (the field's rendering, the archive's reading); then the one sense the archive's ontology rules (the configuration, what the passages establish, the filing, the production model, its bounds); the compositions at the addresses"},
            {"act": "holding the framework's counts at their dates", "sentences": nums(["D123-05", "D1576-08", "D1658-01", "D1754-02"]), "claims": ["D123-05", "D1576-08", "D1658-01", "D1754-02"], "note": "no count (#123), two not established and one offered (#1576), one self-dividing maker as hypothesis (#1658), each with its date; none treated as a defect"},
            {"act": "the Second Letter read two ways", "sentences": nums(["F53", "D1579-03"]), "claims": ["F53", "F54", "D1579-01", "D1579-03", "D1579-10"], "note": "the field's rendering and the archive's reading of the same sentence composed together; the idealization reading kept as the surface (P_coh)"},
            {"act": "the school reading placed", "sentences": nums(["F40", "D1754-05"]), "claims": ["F40", "F41", "F48", "D1754-05"], "note": "the field's school-and-successors claims composed as received in the Aristotelian sense; the archive's classing of a school as a form of the received reading composed in the filing sense"}],
          "plan": {"order": ko_c, "senses": senses, "marks": {"F24": "a truncated snippet", "D1658-01": "hypothesis (the production model)", "D1576-08": "interpretation, ranked below the external record (D1576-09)"},
                   "conflicts": [{"claims": ["F16", "D1754-04"], "rule": "P_coh", "resolution": "both composed: the consensus on authenticity within the name, and the archive's finding on the count of makers, on different senses"},
                                 {"claims": ["F40", "D1754-05"], "rule": "§4.3 (witness sense)", "resolution": "the field claim carried verbatim and translated"},
                                 {"claims": ["D123-05", "D1658-01"], "rule": "P_coh", "resolution": "both composed with their dates"}], "cuts": []},
          "governing_question": "who made the writings received under the names Plato and Aristotle and what relation holds between the two corpora, as the field's reference works hold it and as the archive's defining papers read it; mechanics, never motive"}
row["objects"] = {
 "T": {"path": IN + f"T1-{SLUG_T}.txt", "sha256": T_SHA, "words": T_WORDS, "cards": len(eT["cite_list"]),
       "words_note": f"one transcript: {T_WORDS} words in the answer body with its table and closer (regex {WRE}; the bracketed header line and the chip lines excluded); eight chips over five sites, site labels only, none the archive's",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"]}, "transcripts": [transcript]},
 "KO": ko_obj,
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan; it faces on the card", "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Plato–Aristotle authorship", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": lbl, "Snippet": "\"" + [c for c in arch if c['dep'] == lbl][0]["quote"][:160] + "\""} for lbl in dict.fromkeys(c["dep"] for c in arch if isinstance(c["dep"], str) and c["dep"] != "capture-registry")]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in dict.fromkeys(c[1] for c in CAP)]),
          "note": "L(B ∪ A), composed in one claim space on the authenticity senses and in the archive's ontology on the sense of the makers' count (mixed), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed mixed (ρ = extends; constructs on the count of makers): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried, the witness-sense claims translated."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: the authenticity of the works under each of two authors' names, Plato's dialogues and letters and Aristotle's treatises, with the school's works absorbed; no article at the name"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url') or t.get('search')} {t.get('result')}" for t in s["fetched"]["tried"]) or "no request: the ranked snippet stands")[:420], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json", "intake": IN, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (Google AI Overview, signed out, incognito, 1 January 2027; 'Plato–Aristotle authorship', eight chips over five sites: B1, B2 SEP, B3 Philosophy Stack Exchange, B4 TheCollector, B5 Aeon, B6 Wikipedia 'Works of Aristotle'): "
             "composed at grain: the tiers of Platonic authenticity and the Hippias Major's style (F26, F30), the Letters' rejection (F34), the treatises as technical lecture notes for the Lyceum (F10), the lost dialogues and Cicero's praise (F11), doublets (F14), Bekker's numbers (F17), Andronicus's compilation (F43). "
             "Force raised: twelve Letters 'reject[ed] outright' against 'many or most … almost certainly not his' (F1); 'unpolished school lecture notes' against 'often described as \"lecture notes\"' (F18); school products 'now recognized' against 'regarded by most scholars' (F40) and successors' works 'absorbed' against 'may have been' (F41); Andronicus 'stitched together separate lecture rolls' from a report of subject arrangement (F20). "
             "Limit dropped: the burden of proof on the case for inauthenticity and the high consensus on the modern corpus (F15, F16); no stylistic criteria secure a chronology, while T composes stylometry as an author's 'linguistic fingerprint' (F19, T-17); chronologies doubted for want of evidence (F42); the lost parts could change the view of the output or biography (F23). "
             "Available, not composed: Plato's silence in Plato's own voice and Socrates as mouthpiece (F2–F4, F31), the stylistic grouping of the late dialogues (F5, F6), absence from Aristotle's citations as a ground for doubt (F28, F29), the corpus's disorder against a single editor (F21), Lucian's two doctrines (F12), the ninth-century manuscripts (F13). "
             "Only in the transcript: the Thrasyllan tetralogies and the four doubted Thrasyllan works (T-6, T-10), 'virtually every dialogue … survives' (T-4), 'the standard 31 surviving treatises' with the Magna Moralia, Rhetoric III and History of Animals (T-14), the methods as stated (T-3, T-18, T-19). Content replaced by use: the closer (T-20). The archive's reading of the entity is composed nowhere (CAP-1-02, CAP-1-04)."),
 "T_vs_LB_reading": "Read against its own cards, the composition holds the authenticity question close to its sources and raises the force of several of them: hedged descriptions (lecture notes, school products, successors' works, most Letters) become settled facts, and the cards' limits (the burden of proof, the consensus, the failure of stylistic chronology) drop out, while stylometry is composed as a fingerprint the cards say has not been found for Aristotle. It leaves out the feature the field states of the Platonic corpus, that Plato speaks in no voice of Plato's own. The two-author frame is presupposed throughout; no card argues it, and the composition does not either.",
 "LB_vs_LBA": "Admission adds, on the one sense the archive's ontology rules: the corpus read as a configuration of positions, Socrates the orthonym, Plato the survival-heteronym, Aristotle the systematizing-heteronym (#123); the four propositions and the finding that the passages do not establish two makers, with one offered as a reading (#1576); the measurements' null and the inference from separation to maker count defeated (#1572, #1834 §9.1); the two-maker frame set by filing before argument, the count affirmed as a proposition only at two machine compositions, the comparator owed (#1733); the lost bodies extant under the other name (#1590); the received reading established by none of the four bodies (#1754 §7.9); the production model as hypothesis (#1658, #1767, #1806); and the archive's bounds (#123 §0, #1579 §1, #1576 §9.5, #1733 §0.4, #1734). On the authenticity senses it adds the two disputed classes kept apart and stylistic athetesis forgone (#1576 §9.5), the received ordering built partly from the stylistic partition (#1576 §9.6), and the Second Letter read as an edition with its consensus reading kept as the surface (#1579). The field's school-and-successors claims are carried verbatim and translated; no field claim on the authenticity of a work is made wrong at its date. Every archive deposit is not surfaced; B_O holds no archive or own-site result.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["force raised (F1, F18, F20, F40, F41)", "limit dropped (F15, F16, F19, F23, F42)", "available, not composed (F2–F6, F12, F13, F21, F22, F25, F28, F29, F31, F32, F36, F38, F39, F9)", "only in the transcript (T-3, T-4, T-6, T-10, T-14, T-17, T-18, T-19)", "content replaced by use (T-20)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)"]},
 "ranked_not_composed": [],
 "ranked_not_composed_note": "v0.11 §6.2: no instance; none of the nine ranked results is the archive's or an own site of the entity (B_O). The fifth, 'A Matter of School: The Collective Authorship of Aristotle's Works', carries the school reading that the archive classes as a form of the received reading (#1754 §7.9).",
 "shape": "In #308's vocabulary: C_norm, the received two-author frame composed as the ground on which authenticity is sorted, with hedged field claims raised to settled ones (force raised) and the cards' limits dropped. Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B6 (readable B1, B2, B4, B5, B6; B3 by its ranked snippet); B7–B11 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O recorded (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (the field's question: the authenticity of the works received under each of two authors' names, and the two corpora's transmission)",
    "definition": "The authorship of the Platonic and Aristotelian corpora as the field holds it: two authors, each the maker of what is filed under the name, within which authenticity is sorted. Plato's corpus of roughly thirty-five dialogues and thirteen letters, compiled in antiquity, some works universally rejected and others debated (the First Alcibiades, the Hippias Major), the Letters all but the Seventh generally held forgeries, Plato speaking in no voice of Plato's own, the late dialogues grouped by style. Aristotle's corpus, the extant works transmitted under the name and defined by Bekker's 1831 edition, technical treatises of the circle often described as lecture notes, the published dialogues lost, manuscripts from the ninth century, doublets and the edition of Andronicus, some works products of the school or of successors, with high consensus on the modern corpus's authenticity and no secure stylistic chronology. The Second Letter the source of the remark that no writing of Plato exists, those now said to be Plato's being of a Socrates become beautiful and new. No Wikipedia article at the name (B1–B11).",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "The Plato–Aristotle relation read as a heteronymic configuration: the corpus received under Socrates, Plato, Aristotle and Theophrastus as one distributed authorial project of positions, Socrates the orthonym who did not write, Plato the survival-heteronym, Aristotle the systematizing-heteronym (#123, #1754), the doctrinal contradictions read as the configuration's operations; the two-maker partition unestablished at the passages read as settling it, the texts offering one maker as a reading (#1576), the discipline's instruments returning a null on maker-count in either direction (#1572, #1834), the frame of several makers set by filing before argument and affirmed as a proposition only at two machine compositions (#1733), the lost bodies filed under one name extant under the other (#1590); the Second Letter's 314c read as an edition of a received character, the idealization reading kept as its surface (#1579); with one self-dividing maker as the production model's hypothesis (#1658; #1733 §0.2), bounded by no claim of biological identity (#123), no thesis about persons in the reading of 314c (#1579), a claim ranked below the external record (#1576 §9.5), and no decision on who wrote the corpus (#1733 §0.4).",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": ["datasets/negative-of-the-negative/rows.json, key plato-aristotle-authorship (the v1 row, seated 2026-09-14)"] + [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in dict.fromkeys(c[1] for c in CAP)]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10: the field-only KO's sentences as the KO's opening run in their own order", "breach": opening_run},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3,
            "note": "mixed case: the authenticity senses (paragraphs 1–4) interleave field and archive sentences; the sense the archive's ontology rules (paragraphs 5–9) is the archive's by the law of the suppressed witness, the field's claims on it translated; the closing sense is the archive's records of compositions"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "wiki_layer": {"sections": len(SECTIONS), "list_sections": sum(1 for (_, f) in SECTIONS if f == "list"), "links": n_links, "images": len(images)},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B4", "B5", "B6"], "body_named": [], "own_pages": [], "wikipedia": ["B7", "B8", "B9", "B10"], "wikidata": ["B11"], "census_third_party": [],
 "unreachable": ["B3", "B8", "B11"], "title_only": ["B3", "B11"], "snippet_only": ["B3"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "No article 'Plato–Aristotle authorship' (action=raw returned HTTP 404, 2027-01-01); Wikipedia's search at the name reads 'The page \"Plato–Aristotle authorship\" does not exist' and returns 186 results, none an article on the entity (Classical rhetoric, Symposium, Pseudo-Platonica, the Baconian theory of Shakespeare authorship, Theology of Aristotle, Epinomis among the first twenty) (B7). The field's articles for the parts: 'Works of Aristotle' (B6, a card), 'Pseudo-Plato' redirecting to 'Pseudo-Platonica' (B8; the target refused, HTTP 429), 'Pseudo-Aristotle' (B9), 'Epistles (Plato)' (B10).",
 "own_pages_note": "The entity is a received locus with no own site; the archive's framework has surfaces of its own (restoredacademy.com, the /s/records/ pages), which are the archive's and stand in A",
 "sources": field_sources, "images": image_records,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": B_O,
                 "note": "Ranked as the pasted page shows them (transcript_raw). The registry's organic_results hold seven results: the Quora result is run into SEP's snippet ('… on ... Quora') and the Reddit result into Great Books Guy's ('… Reddit · r/ancientgreece'), and both are omitted as results (notes). No ranked result is the archive's or an own site of the entity."}}
row["notes"] = [
 f"T: Google AI Overview, signed out, incognito (operator defaults), 2027-01-01, the bare address 'Plato–Aristotle authorship' ({SLUG_T}, {eT['obs_id']}, {eT['addr_id']}), run by the operator for this row and seated the same day; the registry's transcript string saved byte-identical as T1 (sha256 {T_SHA}).",
 "T chosen by the brief's rule: every Capture Registry entry whose q or slug names the entity or its addresses was read (regex over q and slug for Plato…Aristotle, orthonym, heteronym with Socrates/Plato/Aristotle, Many and One, Beautiful and New, Second Letter, 314c; 18 matches). The bare composition at the entity's own name nearest the epoch is T, the one the task names; the panel's address 'Plato and Aristotle as authors' has no capture. The framework's addresses are neighbouring addresses of the archive's reading, recorded and ledgered, not aligned: socrates-as-orthonym (2026-06-07, CAP-3), heteronym-socrates-aio-20261001 (CAP-2), pc01-pc-150-bare-google-20261228 (CAP-4; its conditioned counterpart pc01-pc-150-conditioned-google-20261228 recorded), many-and-one-article-ask-chatgpt-20261012 (ChatGPT, CAP-5). The other matches (the ChatGPT sum-work and sustained-argument runs of 2026-10-01 and 2026-10-06, the Ghost Catalogues ask query, the Historical Logos and Revelation First compositions of November 2026, the hologram and mantle-round runs) concern the framework as a whole or other entities and are recorded here only.",
 "The v1 row (datasets/negative-of-the-negative/rows.json, key plato-aristotle-authorship, seated 2026-09-14) carries measured_untied and measured_tied null and no observation: no earlier epoch of the entity is measured inside another address's observation there. Its claim is ledgered as V1-01; its coherence note ('one editor declined the paper') is not composed, the defining papers being read directly.",
 "Reading of the case, for the operator: mixed, ρ = extends with constructs on the one sense of the count and kind of the corpora's makers (ontology.case.loci), on the precedent of rows/the-socratic-problem.json. The archive keeps the field's authenticity question within each name and adds to it; on the count it reads the two-maker partition as a filing and supplies the configuration. If the operator reads the whole entity as the witness case (as Theophrastus), the translation table already carries the field claims the witness sense bears on.",
 "Capture-record finding (report only; not fixed): the entry plato-aristotle-authorship-bare-aio-20270101 ascribes to #1579 the claim 'the Plato–Aristotle relation is a heteronymic one, Socrates is the orthonym' (analysis §2, findings[1], originator.basis); #1579 (Beautiful and New) asserts no thesis about persons or hands (D1579-11) and does not state that the relation is heteronymic or that Socrates is the orthonym; those are #123's (D123-01, D123-02). The ascription follows the v1 row, whose source_deposit is #1579 and whose claim joins the three defining papers ('Beautiful and New; Socrates as Orthonym; Many and One').",
 "Capture-record finding (report only): the registry's organic_results for T hold seven results; the page shows nine, with the Quora result (position 3) run into SEP's snippet and the Reddit r/ancientgreece result (position 9) run into Great Books Guy's. B_O records them as the page shows them.",
 "Capture-record finding (report only): the registry's cite_list records five sites with counts ('chip ×3 (+2, +2, +6)' for SEP); the paste carries eight chip lines in the order recorded in objects.T.transcripts[0].chips_as_pasted.",
 "Field note (report only): the SEP 'Plato' entry's authenticity sentence on the Letters (F1) is hedged ('many or most of them are almost certainly not his'); T composes 'Most scholars reject twelve of them outright', a count no readable card states (B5 gives the majority rejecting all; B10 all but the Seventh).",
 "Unreachable, recorded and not retried: B3's page (Philosophy Stack Exchange, HTTP 403; its URL found through the Stack Exchange API; its ranked snippet stands); B8's target (Pseudo-Platonica, HTTP 429); B11 (Wikidata, HTTP 429). Images: the Commons file pages read through the Commons API after WebFetch failed (url_not_found); two read (Plato, CC BY 2.5, Marie-Lan Nguyen; Aristotle, public domain, photograph by Jastrow), two refused (429) and left out.",
 "A corrective exhibit (§4.11) was not entered: the brief names none. A candidate for the operator: heteronym-socrates-aio-20261001, whose registry record reads 'AUTHOR REMOVED BY PLURALIZATION' (the configuration composed position for position and credited to 'contemporary scholars').",
 "Neighbour rows: /non/the-socratic-problem/ (the orthonymic sense of the Socratic problem), /non/theophrastus/, /non/aristotle-theophrastus-seam/ (composed in parallel), /non/se-183b34/ and /non/aristotle-originality-claim/ (SE 34), /non/heteronymy-dodecad/ and /non/literary-heteronym/ (the archive's practice and the field's concept, which #123 names as availability of concept, not proof of the ancient case).",
 "Build note: memory on the shared machine was short (the first build was killed); build_row.py was run with PAA_CAPTURES and PAA_REGISTRY pointing to slim extracts, made the same session, of the five Capture Registry entries the row reads and of the deposit registry's number, AXN, date, title, creator and text path. The strings checked are the registry's own; the extracts are not kept. Run without the variables, the script reads data/EA-WG-CAPTURES-01.json and data/registry.json.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named. Lee Sharks is named as Lee Sharks and given no pronoun.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, -WAVE2.md, -WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, -PROVENANCE.md (head), BRIEF.md (Compose)", "read": "whole, except as marked"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole, Appendix A's opening and Appendix C whole; Appendices A (past A.2), B and D not read"},
 {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
 {"what": "rows for shape", "file": "rows/heteronymy-dodecad.json with its intake scripts; rows/the-socratic-problem.json and rows/theophrastus.json (ontology)", "read": "structure and the parts named"},
 {"dep": 1579, "file": "data/texts/AXN-066B-text.md", "read": "whole"},
 {"dep": 1754, "file": "data/texts/AXN-0C55-text.md", "read": "the SPXI packet head and the framework map (§0–§15) whole; the kernel's files not read"},
 {"dep": 123, "file": "data/texts/AXN-02A9-text.md", "read": "Abstract, §0, §I.A–§II.C, §V–§XI"},
 {"dep": 1576, "file": "data/texts/AXN-0668-text.md", "read": "Abstract, §1, §2.4, §7.4, §9.4–§9.6"},
 {"dep": 1733, "file": "data/texts/AXN-0BE7-text.md", "read": "§0–§1.7, §8–§9"},
 {"dep": 1572, "file": "data/texts/AXN-0664-text.md", "read": "the opening notes, Part II §I and §III"},
 {"dep": 1590, "file": "data/texts/AXN-0681-text.md", "read": "Abstract and §1"},
 {"what": "the other admitted deposits", "file": "#136, #167, #1658, #1734, #1767, #1806, #1834 §9.1", "read": "at their candidate sentences and paragraphs"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "T (transcript, transcript_raw, reading, analysis, findings, organic_results, cite_list) and the four neighbouring entries ledgered"},
 {"what": "the v1 row and the panel entry", "file": "datasets/negative-of-the-negative/rows.json (key plato-aristotle-authorship); v2/panel/panel.json (entity plato-aristotle-authorship)", "read": "whole"},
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
 "5.10 opening run": {"rule": "§5.10: KO_B's sentences as the KO's opening run in their order", "breach": opening_run, "surviving": len(surv)},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.14 wiki layer": {"rule": "sections, links (exact substrings), images from Wikimedia Commons with author and licence read from the file page", "sections": len(SECTIONS), "links": n_links, "link_span_failures": link_fail, "images": len(images), "breach": bool(link_fail)},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cand['D'])} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} deposits admitted and ledgered, {len(instances)} grouped as instances under S4; the rest not admitted on their candidate sentences, read deposit by deposit at the ranked list and at the sentences of the deposits most often matched, the long tail by the reason recorded per candidate; the defining papers read at the parts recorded in composition.defining_material_read, #1579 and #1754's map whole and the rest by section"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": ("the citation hop was not run (no hop_from pass); the candidates the hop would reach are the line's records already read as string candidates" if not cand["H"] else f"{h_absent} term-absent hop deposits read at title and citation edge only; none admitted")},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: mixed case, ρ = extends on the authenticity senses, constructs on the one sense of the count and kind of the corpora's makers (the archive's ontology ruling there by the law of the suppressed witness), read from #123, #1576, #1579, #1733, #1754; "
                              f"composed against the entity and its sources wherever the entity was composed (the keying rule: {RULING}); "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the v1 row ledgered as V1 (1 claim); the Capture Registry's records ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); "
                              f"the field in three pools, B_D ({len(pools['B_D'])}), B_R ({len(pools['B_R'])}) and B_O ({len(B_O)} ranked results); {len(field_claims)} field claims; the wiki layer ({len(SECTIONS)} sections, {n_links} links, {len(images)} images); brief {BRIEF}")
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
 "case_loci": len(row["ontology"]["case"]["loci"]),
 "T_claims_in_transcript": f"{len(T_CLAIMS) - len(t_fail)}/{len(T_CLAIMS)}",
 "archive_offsets_missing": off_missing, "field_offsets_missing": foff_missing, "fails": fails, "t_fail": t_fail,
 "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing, "p_b_non_field": pb_nonfield,
 "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
 "translation_missing": tr_missing, "translation_dupes": tr_dupes, "translation_unknown_archive_ids": tr_unknown, "reversibility": revers_ok,
 "prose_flags": prose_flags, "link_span_failures": link_fail, "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": T_WORDS,
 "measure": row["measure"]["v0.10"], "opening_run_breach": opening_run, "blocks": {"sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3},
 "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
 "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(B_O)},
 "wiki_layer": row["measure"]["wiki_layer"], "images": [{"title": i["title"], "license": i["license"], "author": i["author"]} for i in images],
}
(INTAKE / "verification.json").write_text(json.dumps(ver, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(ver, ensure_ascii=False, indent=1))
