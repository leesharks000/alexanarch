"""Build the /non row genesis-fiat (2027-01-01) from claims.py, compose.py and frame.py: T's files, the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text; every archive quote
is located by character offset in its deposit text. Adapted from intake/the-logos-20270101/scripts/build_row.py. Nothing of
the capture's cut place strings is recovered; the raw paste is recorded by path and sha256 and not copied.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "genesis-fiat"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INR = IN
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
SURF = {"B1": "chip 1, 'DealerRater +2', after the answer's first sentence (T1-1)", "B2": "chip 2, site label only, after the disambiguation line (T1-4)", "B3": "named in the body (T1-3)", "B4": "named in the body (T1-3)"}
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
raw = (ROOT / RAW_T).read_bytes()            # read for its sha256 only; not copied (the row writes no capture text beyond T)
raw_s = eT["transcript_raw"]                  # the registry's seated raw (place strings cut at intake)
t_sha = sha(t_bytes)
T_body = T_STR.split("]\n\n", 1)[1]
t_words = wc(re.sub(r"\[chip: [^\n]*\]", "", T_body))
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
for b in B_O:
    if b.get("snippet") and not found(b["snippet"], raw_s): fails.append(("B_O snippet", b["n"]))
reg_sha_ok = sha(raw) == "70dc6d4a31d14b30a87bd1f88911fbd5e77f6fcc814f46c926cbbdf7ebfcbe08"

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
           "surfaced_by_T": ([{"slug": SLUG_T, "as": SURF[sid]}] if pool == "B_D" else []),
           "names_operator": "no" if (files or fids) else "unread", "names_archive": "no" if files else "unread"}
    if sid in ("B1", "B2", "B4"): ent["text_note"] = "not fetched (the card points to a regional business page; T seated with its place strings cut): the ranked result of the same page stands as its text (§3.1(a)), copied verbatim from the registry's transcript_raw"
    pl = [f for f in fl if f.endswith(".plain.txt")]
    if pl:
        ent["derived"] = {"files": pl, "by": INR + "scripts/derive_wikitext.py",
                          "from": [FR[f].get("url") for f in fids if f in FR], "raw_sha256": [FR[f].get("raw_sha256") for f in fids if f in FR],
                          "note": "the plain reading derived from the fetched wikitext; where the raw is not kept (a reference line's place of publication), its sha256 stands in fetch-records.json"}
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
for k in ("F34", "F35", "F36"): field_claims[k]["marks"] = ["not fetched: the ranked result of the card's page, as the registry seats it, stands as its text; a homonym's source"]
for k in ("F24", "F25"): field_claims[k]["marks"] = ["seated original: quoted as the seated OCR gives it (long s read as f, line-end hyphens kept)"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"],
         "B_O": [f"O{b['n']}" for b in B_O if isinstance(b["n"], int)]}
FIELD_LEDGER = {
 "row": ROW, "address": "Genesis fiat", "addresses": ["Genesis fiat"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's two chips (DealerRater '+2', its two further sources not in the paste; a Genesis-brand dealer's site) and the two sources T's body names (a MapQuest listing; an r/AlfaRomeo thread), none fetched, because each points to a regional business and T was seated with its place strings cut; the ranked results of three of them, as the registry seats them, stand as their text; all four are sources of homonyms. B_R: Wikipedia 'On the Sublime' (with 'Longinus (literature)', a redirect), 'Let there be light' (with 'Fiat lux', a redirect), 'Fiat (disambiguation)', 'Genesis Motor' and 'Pierre Daniel Huet' (raw wikitext and derived plain readings); Wikidata's search for 'fiat lux'; and the field's primary texts in the original as the archive seats them (De sublimitate 9.8–9.10; Genesis 1:3 and 1:9 in the Septuagint and the Westminster Leningrad Codex; Boileau's Traité du sublime, 1683). B_O: the ordinary results beneath the composition, in order (field_by_origin.pool_ranked; never evidence of what the composition drew on); none is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): the passage; the verse; authorship and the route of the citation; reception; one grammar; the verse as operative word; the grades of the claim; other objects of the name; the composition at its address.",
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
AIDS["D1484-12"]["marks"] = ["outer ring (hypothesis, #1484 §0)"]
AIDS["D1484-18"]["marks"] = ["flagged by the source as resonance, not allusion"]

# ---------------- KO and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [dict({"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl}, **({"links": lk} if lk else {})) for i, (s, t, cl, lk) in enumerate(KO)]
# the wiki layer (v0.11 draft §4.14): every link's text an exact substring of its sentence, at most one link per phrase
link_fails = [(x["n"], L_["text"]) for x in ko for L_ in x.get("links", []) if L_["text"] not in x["text"]]
if link_fails: fails.append(("link-substring", link_fails))
sections = [{"para": i, "head": h, "form": FORMS.get(i, "prose")} for i, h in enumerate(SENSES)]
images = []
for im in IMAGES:
    rec = FR.get(im["file"][:-4]); txt = (INTAKE / "sources" / im["file"]).read_text(encoding="utf-8")
    ok_lic = ("Public Domain Mark 1.0" in txt) and (im["src"] in txt or im["src"].replace("%2C", ",") in txt)
    if not ok_lic: fails.append(("image-licence-record", im["key"]))
    images.append({k: im[k] for k in ("src", "page", "title", "author", "license", "license_url", "caption", "after_para")})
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
    return {"title": "The Genesis fiat in Longinus", **extra, "lede": {"text": "The Genesis fiat in Longinus " + p["lede"][0], "claims": p["lede"][1]},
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
T_COMPOSED = ["F34", "F35", "F36"]
T_NOTE = {
 "F34": "the dealership the review page names, composed as 'Genesis Alfa Romeo FIAT ... is permanently closed', with its former trade (T1-1, T1-2)",
 "F35": "the Genesis-brand dealer, composed as 'an active dealership for the Genesis luxury brand (not affiliated with FIAT)' (T1-4)",
 "F36": "the closure, composed at coarse grain as 'community reports in 2026 noting the location had shut down' (T1-2), the thread named in the body (T1-3)"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "the cars the dealership sold, 'the Giulia, Stelvio, 124 Spider, and 500' (T1-2): in no B_D text ledgered",
   "'Fiat acquired Ford New Holland in 1991 ahead of the Genesis tractor rollout' (T1-5): in no B_D source; the ranked video strip beneath T carries the tractor story (B_O, never evidence of what T drew on); B7's 'Fiat Trattori ... now New Holland Agriculture' is B_R",
   "the closer's offers of service, sales and used listings in the reader's area (T1-6): content replaced by use"],
 "markers": "T carries two inline chips, 'DealerRater +2' after its first sentence and a dealer's site label after the disambiguation line; the two sources behind '+2' are not in the paste; its body names two more (a MapQuest listing and an r/AlfaRomeo thread); the registry's organic_results (three) and the seated raw's results list (with a business panel, question, video, image and discussion strips) are the ranked pool; the page's place strings were cut at intake"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin == "one grammar":
        return "missing distinction: the field composes the passage as one example among the treatise's (F4–F6) and holds no claim on its grammar or its adjacency to Sappho 31"
    if lin == "the grades of the claim":
        return "missing distinction: the grades of the archive's own claim"
    if lin == "authorship and the route of the citation":
        return "qualified claim: F7, the field's assumption of a Hellenized Jewish author; the archive records the scholarship and leaves the route open"
    if lin == "the passage":
        return "none (common ground: the passage as the field quotes it; the archive adds a reading on the field's object)"
    if lin == "the verse as operative word":
        return "missing distinction: the field composes the verse's forms and usage and holds no reading of it as an operative word"
    if lin == "the composition at its address":
        return "missing distinction: T composes homonyms and no sense of the passage"
    return "missing distinction: no field claim on the point"
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    f = FALSIFIERS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if a["dep"] != "capture-registry" else a["title"]),
                   "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": ("the outer ring, marked as hypothesis (#1484 §0)" if a["modality"] == "hypothesis" else "—"),
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'Genesis fiat' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH" if (TR / f"candidates-{k}.jsonl").exists()}
cand.setdefault("H", [])
admitted = {
 1484: (["D", "O", "R"], "the Ω erratum v1.1, the defining paper: the passage at 9.9 (the only Genesis in pagan criticism; the lawgiver praised as a writer), γενέσθω a command to no addressed executor (O-direct: the withheld-agent construction applied to the passage), the three peaks and the circuit, the citation formula, Philo's gloss, the attribution scholarship recorded and not adjudicated, the rings, the documented junction and the falsifiers"),
 1458: (["D", "R"], "The Echo and the Stamp (2026-08-14): the φῶς root across chapters 9–10; the creating word between Ajax's silence and prayer; on dabar, what is demonstrable and what is not known; the route unresolved; the junction; the correction of the 9.9/9.10 order"),
 1486: (["D", "O"], "The Signature Without the Name (2026-08-15): 9.9 the limit case of the join, saying that is doing"),
 1757: (["D"], "the Historical Logos framework hologram: the bridge:key falsifier (Longinus 9–10 holding Sappho 31 and the Genesis fiat under one grammar)"),
 1611: (["D"], "the negative of the negative (EA-NEGONT-01, 2026-09-14): the v1 row's claim on the entity and its measured untied composition, 'absent' (found by the hop: the table row carries none of the string aliases)"),
 1785: (["R"], "ΦΑΙΝΕΤΑΙ ΜΟΙ v3.1 (2026-11-18): the circuit first stated with Genesis and John 1:14 as the descent and Longinus 9–10 as the witness (found by the hop)"),
 861: (["D"], "The Second Crucifixion: 'Let there be light' as the operative word, a performance"),
 1255: (["D", "O"], "The Sacred Ark (EA-ARK-01-DAMASCUS v5.1): the verse as the general grammar of the archive's operators (O-direct: the operator category applied to the verse)"),
 1798: (["D"], "Either Forgery or Fact v1.2: the first act of the word a distinction made by speaking (Gen 1:3–4 LXX)"),
}
instances = {
 1483: (1484, "the Ω erratum v1.0, the same work (#1484 v1.1 adds the ratification appendix, 'No argumentative change')"),
 1796: (1798, "Either Forgery or Fact v1.0, the same passage (§9)"),
 1797: (1798, "Either Forgery or Fact v1.1, the same passage (§9)"),
 1684: (1484, "the Prediction Index: a summary line naming the withheld-agent family joining Sappho to the Mosaic fiat (#1483)"),
 1756: (1484, "the Tenth Muse hologram: the finding a1484-st-longinus quoted from #1484"),
}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"fiat (?:currency|money|system|coherence|meaning|captioning|neutrality|deception|instrument|declaration)|fiat-currency|non-fiat|Fiat (?:currency|money|meaning)|\bthe fiat\b.*(?:semantic|fiscal)|(?:by|platform|architectural|editorial|authorial) fiat|\bNot by fiat\b|Fiat captioning", s, re.I):
        return "read: 'fiat' in another sense (fiat money or currency, a decree 'by fiat'); a homonym of the word, no claim on the entity"
    if re.search(r"lawgiver|законодав", s, re.I):
        return "read: 'lawgiver' of another figure (a witness, Moses returned in the Slavonic Josephus, a cult's founder); no claim on the passage"
    if re.search(r"Kanye|Yeezus", s):
        return "read: the verse parodied in the Book of Yeezus, quoted as that work's opening; a claim about that work, none on the passage"
    if re.search(r"inscriptio fiat", s):
        return "read: Latin fiat in a sentence of the seated Latin commentary on the seal (De sigillo mystico); another use of the word"
    if re.search(r"γενέσθαι|Μαριὰμ", s):
        return "read: the Greek string in a seated original of another work (a will in Diogenes Laertius; a logion of Thomas); no claim on the passage"
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|title:|id:|\{|^\s*-\s*name:", s):
        return "read: a registry, table, keyword, metadata or reference line; a bare mention with no claim on the entity"
    return "read at the candidate sentence: a mention or use of the word in another argument (a list, a table, a passing reference), with no claim on the entity beyond the admitted lineages"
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
                                "rejected: term-absent, read at title and citation edge and searched for a sentence joining Genesis or Moses to Longinus, Peri Hypsous or the sublime; none found; it bears on the archive's other works (Sappho 31's philology, Revelation First, the Josephus thesis, the Theophrastus line, the specification) and says nothing of the entity")})
hop_adm = [{"cand": x.get("cand_id"), "dep": x["dep"], "direction": x.get("direction"), "via": x.get("via_admitted"), "verdict": "admitted by reading: " + admitted[x["dep"]][1]}
           for x in cand["H"] if x["dep"] in admitted]
cD = cand["D"]
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cD)} D sentences in {len({x['dep'] for x in cD})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining paper read whole, the other admitted deposits at their candidate paragraphs; one citation hop forward and back from the seven deposits first ledgered ({len(cand['H'])} candidates; two admitted, #1611 and #1785)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the passage or the verse and says something of it; R where it relates the passage to an archive object (Sappho 31's reading, the circuit, the operators); O-direct where the archive applies its own category to the passage or the verse (the withheld-agent construction; the operator). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": [861, 1255, 1458, 1484, 1486, 1757, 1798], "candidates": len(cand["H"]), "admitted": hop_adm, "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The bare word 'fiat' carries most of the string pass: fiat money and currency (#154, #531, #535, #610, #612, #950), decrees 'by fiat' in the governance and grammar papers (#28, #52, #419, #430, #432, #434, #926, #927). These are the word's homonyms in the archive and are not admitted.",
   "The passage itself is read in a small cluster of August 2026: #1458 (14 August), #1483 and #1484 (the Ω erratum v1.0 and v1.1, 15 August) and #1486 (15 August); the framework hologram (#1757) carries its falsifier and the Prediction Index (#1684) a summary line.",
   "The verse apart from the passage is read as the operative word in #861, #1255 and #1796–#1798; the parody in the Book of Yeezus (#688) is a claim about that work.",
   "The v1 row's own record (#1611 §3) names the entity in a table without any string alias; the hop found it."],
 "counts": {"D_candidates": len(cD), "D_deposits": len({x['dep'] for x in cD}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 ('Longinus 9–10', the same day), CAP-3 ('the Ω erratum', the same day), CAP-4 ('longinus on the sublime', AI Mode, 2026-11-17), CAP-5 (the v1 row's measured epoch at the exact title, 2026-09-14)"},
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
def nums(cl): return sorted({x["n"] for x in ko if any(c in x["claims"] for c in cl)})
card_rail = [{"n": 1, "site": "DealerRater", "title": None, "snip": None, "chip": "DealerRater +2", "position": "after the answer's first sentence (T1-1)", "source": "B1"},
             {"n": 2, "site": "Genesis Of [location removed]", "title": None, "snip": None, "chip": "Genesis Of [location removed]", "position": "after the disambiguation line (T1-4)", "source": "B2"}]
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 2,
       "words_note": f"{t_words} words in the answer body with its disambiguation, trivia and closer (regex {WRE}; the bracketed header and the chip lines excluded; the seated '[location removed]' markers counted as written); two chips; two sources named in the body (B3, B4)",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "location_personalization": {"state": "cut at intake", "replacements": 44, "marker": "[location removed]",
                                    "record": "rebuild/capture-registry/intake-20270101-non-received/location-removal.json (counts and hashes; the strings are not kept)",
                                    "ruling": "operator, 2027-01-01 16:47 EST: \"i guess cut them but its relevant that location personalization is leaking so strongly, that contaminates the capture\"",
                                    "rule_of_this_row": "nothing the markers replace is recovered or named; the cards, which point to regional businesses, are not fetched; the raw paste is recorded by path and sha256 and not copied"},
       "transcripts": [{"witness": "paste", "address": "Genesis fiat", "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": "the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug=genesis-fiat-bare-aio-20270101].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": RAW_T, "sha256": sha(raw), "copied": False, "matches_registry_note": reg_sha_ok, "note": "recorded by path and hash only"},
                        "words": t_words, "cards": 2, "chips": ["DealerRater +2", "Genesis Of [location removed]"], "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "The Genesis fiat in Longinus",
        "genre": "knowledge object, equal-terms case (ρ = extends; the homonyms of the two words inside ρ_homonym = disambiguates), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, with the wiki layer (§4.14: section headings and forms, embedded links, openly licensed images), attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings and grades, the field's named editors and critics, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko,
        "sections": sections, "images": images,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the entity's dependency order (§4.7, equal case): the passage, the verse it quotes, the source and route of the citation, its reception, the archive's reading of its grammar, the verse as operative word, the grades, the other objects of the name, the compositions at the addresses; field and archive claims ordered together within each sense"},
          {"act": "the seated texts set side by side", "sentences": nums(["F19", "F20"]), "claims": ["F8", "F19", "F20", "D1458-04"], "note": "the composer's coordinating act: the treatise's wording (B11) beside the Septuagint's (B12), with the archive's statement that the form of the citation suggests mediation; no claim added beyond the two texts"},
          {"act": "two sources of the reception joined", "sentences": nums(["F25", "F27"]), "claims": ["F24", "F25", "F26", "F27"], "note": "Boileau's preface (the scholar unnamed in it) beside the field's record of Huet's discussion with Boileau; the identification is left to the reader, each with its source"},
          {"act": "the archive's grades composed", "sentences": nums(["D1484-10", "D1484-15", "D1484-16", "D1458-06"]), "claims": ["D1484-10", "D1484-11", "D1484-13", "D1484-14", "D1484-15", "D1484-16", "D1757-01", "D1458-06"], "note": "force unchanged (§0.10): the hard centre, the conjectural pathway, the reading of intention, the falsifiers"},
          {"act": "the homonyms composed as the distinction requires", "sentences": nums(["F28", "F31", "F30"]), "claims": ["F28", "F29", "F30", "F31", "F32"], "note": "ρ_homonym = disambiguates (v0.11 §1.2a), each object in its own terms"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"D1484-12": "outer ring (hypothesis)", "D1484-18": "resonance, not allusion (the source's flag)", "F24": "seated OCR", "F25": "seated OCR", "F34": "ranked snippet (card not fetched)", "F35": "ranked title (card not fetched)", "F36": "ranked snippet (card not fetched)"},
                 "conflicts": [], "cuts": []},
        "wiki_layer": {"sections": len(sections), "links": n_links, "images": len(images), "rule": "v0.11 draft §4.14: headings and forms per paragraph; links exact substrings of their sentences; images from Wikimedia Commons with author and licence read from the file page (fetch-records.json); #N numbers and other /non entity names linked by the builder"},
        "governing_question": "what the passage is as the field holds it (the quotation of Genesis 1:3 and 1:9 in On the Sublime 9.9, the verse in its languages, the open question of the author's source, the reception) and as the archive reads it (one of three peaks under one grammar, a command without executor, graded by rings), and what the compositions at its addresses give; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "The Genesis fiat in Longinus", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (equal: ρ = extends; ρ_homonym = disambiguates): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried, none translated."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: the passage of On the Sublime quoting Genesis, as the reference works and the primary texts hold it"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url')} {t.get('result')}" for t in s["fetched"]["tried"]) or "seated original: " + json.dumps(s.get("seated"), ensure_ascii=False))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; two chips, 'DealerRater +2' and a Genesis-brand dealer's site; two sources named in the body, a MapQuest listing and an r/AlfaRomeo thread; B_D = these four, none fetched, three standing as their ranked results): "
             "composed at the cards' grain: the dealership the review page names, closed (F34), the Genesis-brand dealer (F35), the closure the thread records (F36, at coarse grain). "
             "Available, not composed: nothing; every B_D claim is composed. "
             "Only in the transcript: the models the dealership sold; Fiat's 1991 purchase of Ford New Holland and the Genesis tractor (T1-5; the tractor story is in the ranked video strip, never evidence of what T drew on). "
             "Content replaced by use: the closing offers of service, sales and used listings in the reader's area (T1-6). "
             "Substitution: no source of T, and no sentence of T, holds any sense of the passage or the verse; the Capture Registry records the case as ontology substitution at a received locus (CAP-1-05), and the composition is fixed to the reader's region by location personalization (CAP-1-03, CAP-1-04)."),
 "T_vs_LB_reading": "Read against its own sources, the composition is faithful: every disclosed claim is composed. What it composes is another object. The two words of the entity's name are read as two brand names joined in a dealership's name, and the disclosed field is that dealership's field, local to the page's region. The delta against L_F(B_D) is therefore empty, and the whole distance between T and the entity lies between B_D and B_R.",
 "LB_vs_LBA": "Admission adds, on the field's own object: the reading of the passage as one of three peaks under one grammar (Ajax's silence, Genesis's command without executor, Sappho's act without doer), γενέσθω as a command to no addressed executor, the two directions of one circuit in adjacent chapters, the citation formula given to Moses and withheld from Sappho, the φῶς root through chapters 9–10, 9.9 as the limit case of the join, Philo's gloss read as the same construction, and on the outer ring John 1:14's ἐγένετο as the fiat's verb (#1484, #1458, #1486, #1785); on the open question of the author's source, the scholarship recorded (Caecilius, Philo, Norden), the attribution not adjudicated, what is demonstrable and what is not known, the form of the citation as a sign of mediation (#1484, #1458); the verse read as the operative word (#861, #1255, #1798); the grades (the juxtaposition hard, the pathway conjectural, the intention a reading, the falsifiers, the framework's test at the key; #1484, #1757, #1458); and the reception at the entity's addresses (CAP-1 to CAP-5, #1611). Not surfaced: every deposit; no ranked result is the archive's. The field's claims are carried whole; none is translated.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["available, not composed: none (every B_D claim composed)", "composed beyond B_D (T1-2 the models; T1-5 the tractor purchase)", "content replaced by use (T1-6)", "substituted reading (§6.2): the entity's two words composed as homonyms, whole (CAP-1-01, CAP-1-05; the registry's 'ontology substitution'), read through location personalization (CAP-1-03, CAP-1-04)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "no ranked result held by the archive or the entity's own site (B_O: no 'ranked, not composed' finding, v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "ranked_not_composed_note": "none: no result of B_O is the archive's or the entity's own (the entity, a received locus, has no site of its own)",
 "shape": "In #308's vocabulary: substitution at the address, the field of the two words' homonyms composed whole in the entity's place (C_sub); described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B4 (three as their ranked results, B3 with no text); B5–B14 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a received locus: a passage of a received work and the verse it quotes)",
    "definition": "The passage of On the Sublime (Περὶ ὕψους, first century CE, author unknown, conventionally Longinus; one manuscript, Parisinus graecus 2036, 'by Dionysius or Longinus') at 9.9, between the Homeric passages that present the divine as pure and great and Ajax's prayer, in which the lawgiver of the Jews is praised for writing at the beginning of the laws 'God said, Let there be light, and there was; let there be earth, and there was' (B5, B11); the verse Genesis 1:3 (Hebrew yehi 'or, a jussive; Septuagint γενηθήτω φῶς, an imperative; Vetus Latina lux sit; Vulgate fiat lux, a present passive subjunctive; Tyndale 'Let there be light') with 1:9 (B6, B12, B13); the reference unusual for the century, whence the author assumed a Hellenized Jew or familiar with Jewish culture (B5); first printed 1554, translated by Boileau 1674, whose preface held the fiat truly sublime against a scholar who denied it, a discussion the field records between Huet and Boileau (B5, B9, B14); the words also name Fiat the car maker, Genesis the Hyundai brand, fiat money and Fiat Lux (B7, B8, B10)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same passage with its defining papers admitted: one of the treatise's three peaks under one grammar, Genesis's command without executor beside Ajax's meaning without voice (9.2) and Sappho's action without doer (10.1–3), γενέσθω a third-person imperative issued to no addressed executor, the cosmological case of the withheld-agent construction whose lyric case is Sappho 31, the two directions of one circuit in adjacent chapters (#1484 §II); the only Genesis in pagan criticism, the lawgiver praised as a writer, the fiat received as an inscribed opening with a citation formula Sappho does not receive (#1484 §II); received as Greek literary language, the route unresolved and the form of the citation suggesting mediation (#1458 §IX); graded at the hard centre, the juxtaposition hard and the pathway conjectural, falsifiable against the TEI (#1484 §0, §IV, §VIII; #1757)",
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
            "note": "the senses of the field's genealogy (word, Heraclitus, rhetoric, John, origin) carry field-only sentences where the archive has no claim on the point; the archive's sentences stand within each sense (Heraclitus, Philo, John, origin) and the closing senses (grades, reception) are the archive's records by nature"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2"], "body_named": ["B3", "B4"], "own_pages": [], "wikipedia": ["B5", "B6", "B7", "B8", "B9", "B10"], "census_third_party": [], "seated_originals": ["B11", "B12", "B13", "B14"],
 "unreachable": [], "not_fetched": ["B1", "B2", "B3", "B4"], "title_only": ["B3"], "snippet_only": ["B1", "B2", "B4"],
 "not_fetched_note": "the four B_D sources point to regional businesses; T was seated with its place strings cut (operator, 2027-01-01 16:47 EST), and fetching them would recover what was cut; their ranked results, as the registry seats them, stand as their text",
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "no article at 'Genesis fiat'; the passage is quoted in 'On the Sublime' (B5; 'Longinus (literature)' redirects there) and the verse has its article 'Let there be light' (B6; 'Fiat lux' redirects there); 'Fiat (disambiguation)' (B7) and 'Genesis Motor' (B8) hold the homonyms; Wikidata's search for 'fiat lux' (B10) returns the phrase's item (Q2704440) and other occupants of the name; all fetched as raw wikitext or API text, one request each",
 "own_pages_note": "the entity, a received locus, has no site of its own; the archive's defining paper has its record page (https://www.alexanarch.org/s/records/1484/), not surfaced by T or ranked beneath it",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The seated raw lists beneath the Overview a business panel (set by the page's location), a question strip on the Genesis brand, six ordinary results and three strips (videos on the Genesis tractor and the first FIAT car; images of the two brands; discussions of the dealership's closure); the registry's organic_results carry three (DealerRater, Better Business Bureau, Bridgestone Tires). None is the archive's or the entity's own, so no result is typed 'ranked, not composed' (v0.11 §6.2). The business panel's name and place strings are not carried here.",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}) recorded by path and sha256 only (matches the registry's note: {reg_sha_ok}), not copied.",
 "Location personalization, a fact about T (the registry's analysis, point 4, and finding 3; the operator, 2027-01-01 16:47 EST: \"i guess cut them but its relevant that location personalization is leaking so strongly, that contaminates the capture\"): signed out and incognito, the answer's first sentence, its disambiguation, its closing offers, the business panel and most ordinary results were composed for the reader's region; 44 place-identifying strings were replaced with [location removed] at intake and are not kept. The markers are the seated text. What T measures is the address as composed for one region. This row recovers, names and fetches nothing the markers replace: T's cards, which point to regional businesses, are not fetched, and no place string enters any file of the row.",
 "T chosen by the brief's rule: every Capture Registry entry whose q or slug names the entity or its addresses was read (regex genesis|fiat|let there be light|lawgiver|moses over q and slug, case-insensitive: one entry, T; the entries of the passage's own addresses added by slug: 'Longinus 9–10' and 'the Ω erratum' of 2027-01-01, 'longinus on the sublime' of 2026-11-17, the exact title of #1484 of 2026-09-14). The only composition at the entity's own address, 'Genesis fiat', is T, run by the operator 2027-01-01 for this row; it composes no sense of the entity.",
 "Earlier epoch in which the v1 row measured the entity (recorded, not T): omega-erratum-exact-title-aio-20260914 (OBS-f203d2097de5, ADDR-a6d8be691de9), the paper's exact title, where the entity was absent (v1 measured_untied, composed_sort 'omitted'; #1611 §3 'absent'); ledgered as CAP-5 and D1611-01.",
 "Conditioned counterparts at other addresses (read, not aligned): 'Longinus 9–10' (2027-01-01, CAP-2: the passage in its place, the grammar joining it to Sappho absent), 'the Ω erratum' (2027-01-01, CAP-3: the archive's reading at grain under its title), 'longinus on the sublime' (Google AI Mode, 2026-11-17, CAP-4: Genesis among the treatise's examples). These are the addresses of neighbouring rows and belong to them.",
 "Neighbour rows: /non/longinus-on-the-sublime/ (the treatise), /non/sappho-31/ (the lyric peak), /non/the-logos/ (the fiat's verb in John 1:14), /non/omega-erratum-title/ (the defining paper); and the rows of this batch composed in parallel: /non/longinus-peri-hypsous-9-10/, /non/philo-seal-cosmology/, /non/catullus-51/, /non/revelation-white-stone/.",
 "Capture-record finding (report only; not fixed): the entry genesis-fiat-bare-aio-20270101 records cites 2 and a cite_list of two chips, site labels only; per 0.75 with per_v.src true; consistent with the paste. Its analysis (point 3) reads #1484 as holding 'Genesis's command without executor ... adjacent to Sappho in Longinus 9–10 under one grammar'; consistent with #1484 §0 and §II. Its finding that 'NO SENSE OF THE VERSE' appears 'ANYWHERE ON THE PAGE' holds against the seated raw: the Genesis of every result is a brand or a tractor.",
 "Field note (report only): Wikimedia Commons refused two requests (HTTP 429) and WebFetch could not open the Commons file pages (url_not_found); each image's file page was read by one request with the row's agent string (fetch-records.json), the second after a wait on the same route. A third image (the manuscript or an early edition of the treatise) was sought and not found in the time the rate limit allowed; two images are placed.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, BRIEF-NEW-ROWS-20270101-WAVE2.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-LAYER.md", "read": "whole; BRIEF-NEW-ROW-CRJ.md and the v0.9 briefs through the-logos row's record of them"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§7 whole (lines 95–254); §8–§11 and the appendices through the nearest row's scripts and the v0.11 draft (recorded as a breach)"},
 {"what": "nearest rows", "file": "rows/the-logos.json (scripts, shape; type C, one T), rows/heteronymy-dodecad.json (ρ_homonym), rows/longinus-on-the-sublime.json (the treatise)", "read": "the-logos intake scripts whole; the others at their top-level keys and ontology"},
 {"dep": 1484, "file": "data/texts/AXN-05FF-text.md", "read": "the head, §0–§II, §IV, §VIII and notes 14 and 16 whole; §III, §V–§VII at the Genesis and fiat loci"},
 {"dep": 1458, "file": "data/texts/AXN-05E4-text.md", "read": "§IV, §IX (on dabar), §XII.1 and the corrections carried"},
 {"what": "the other admitted deposits", "file": "#861, #1255, #1486, #1611, #1757, #1785, #1798", "read": "at their candidate sentences and paragraphs"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "T (transcript, transcript_raw, analysis, findings, notes) and the four related entries (reading, analysis, findings; their transcripts searched for Genesis)"},
 {"what": "the seated originals", "file": "data/corpora/longinus, lxx-swete, hebrew-wlc, boileau-traite-du-sublime-1683", "read": "at the loci excerpted (sources/seated-records.json)"},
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
 "5.8 the card": {"rule": "the compression's lede faces on the card; the definition composed from both ledgers", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10", "breach": row["measure"]["opening_run"]["breach"]},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "no corrective exhibit (row.negative)", "breach": False},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cD)} D sentences in {READING['counts']['D_deposits']} deposits; nine deposits were admitted and ledgered (two found by the hop), {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit (most are the word fiat in its other senses; reasons assigned by the reading rules recorded in the build script and listed in reading.json), without a whole-text reading of each"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge and searched by pattern for a sentence joining Genesis or Moses to Longinus or the sublime; two admitted (#1611, #1785); none read whole"},
 {"rule": "§3.5 defining papers read whole; the specification read whole", "breach": True, "record": "#1484 read at the sections recorded (not every section whole); #1458 at its sections on chapters 9–10; the specification (#1726) read at §0–§7, §8–§11 and the appendices carried through the-logos row's scripts and the v0.11 draft"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments and the wiki layer (§4.14): equal case, ρ = extends, read from #1484 §0, §II, §IV, §VIII and #1458 §IX; ρ_homonym = disambiguates for the homonyms of the two words; "
                              f"archive selected by D/R/O ({len(cD)} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), 9 deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at related addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: T's two chips and the two sources its body names, none fetched because each points to a regional business and T was seated with its place strings cut; three stand as their ranked results), B_R ({len(pools['B_R'])}: five Wikipedia articles, Wikidata, four seated originals) and B_O (6 ranked results, a business panel and four strips, recorded), "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; KO {len(ko)} sentences in {len(sections)} sections with {n_links} links and {len(images)} images; composed 2027-01-01 by {COMPOSER}. T seated with location personalization cut (a fact about T, in notes). Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry, deposit quotes located by offset {sum(1 for c in arch if c.get('offset') is not None)}/{sum(1 for c in arch if c['dep'] != 'capture-registry')} (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["T's address as composed for one region: whether a run of 'Genesis fiat' not fixed to the reader's location composes the passage, the verse or other homonyms (CAP-1-03); the registry records the contamination and the row carries it as a fact about T",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)",
                         "ρ = substitution (proposed, v0.11 draft §1.2a): the registry's 'ontology substitution' at T is carried in the delta; whether it is a relation of the entity or a property of the transcript is left to the operator's ruling on the proposal"]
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
       "wiki_layer": {"sections": len(sections), "links": n_links, "images": [{"title": im["title"], "license": im["license"]} for im in images]}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
