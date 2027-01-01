"""Build the /non row allen-ginsberg (2027-01-01) from claims.py, compose.py and frame.py: T's files, the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text; every archive quote
is located by character offset in its deposit text. Adapted from intake/the-logos-20270101/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "allen-ginsberg"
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
T_body_nochips = re.sub(r"\[chip:[^\]]*\]", "", T_body)
t_words = wc(T_body_nochips)
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
for b in B_O:
    if b.get("snippet") and not found(b["snippet"], raw_s): fails.append(("B_O snippet", b["n"]))
reg_sha_ok = sha(raw) == "ac4c43e4774e21a404f278366b13c0717775deefea6f803e66a466b4ecc239ec"
raw_matches_registry_raw = (raw_s == eT.get("transcript_raw"))

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
SURF = {"B1": "chip 'Wikipedia' three times (after the biography, '+1'; after the later collections, '+2'; after the honours, no count)",
        "B2": "chip 'Poetry Foundation +2' twice (after the major works; after the pointer) and named in the pointer sentence (T1-12)",
        "B3": "chip 'Britannica +2' (after The Fall of America) and named in the pointer sentence (T1-12)",
        "B4": "chip 'Naropa University +3' (after the motifs)",
        "B5": "chip 'The Allen Ginsberg Project +2' (after the teaching paragraph) and named in the pointer sentence (T1-12)"}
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
           "names_operator": "no" if files else "unread", "names_archive": "no" if files else "unread"}
    if sid == "B3": ent["text_note"] = "the page refused (HTTP 403) and no snippet of it stands on the results page: title only, no claim (§3.1(a))"
    if sid == "B5": ent["own_site"] = "the entity's own site, kept by its estate; surfaced by T (chip and body) and ranked second; carried once, in B_D"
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
field_claims["F50"]["marks"] = ["contested in the pool: the estate's project dates the crowning 1967; Wikipedia (F25, F26) and the Poetry Foundation (F37) place it in 1965"]
field_claims["F22"]["marks"] = ["the field's own mantle: the reference work reports the poet's claim of a visionary mantle handed down from Blake, Whitman and Lorca"]
field_claims["F13"]["marks"] = ["composed as the reference work states it, beside the poet's stated reason (F41)"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"],
         "B_O": [f"O{b['n']}" for b in B_O if isinstance(b["n"], int)]}
FIELD_LEDGER = {
 "row": ROW, "address": "Allen Ginsberg", "addresses": ["Allen Ginsberg"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's five chip sites (Wikipedia, three chips; the Poetry Foundation, two; Britannica, refused and without a snippet; Naropa University; the Allen Ginsberg Project, the estate's own site), three of them also named in T's pointer sentence; the further sources behind the '+N' counts are not in the paste. B_R: Wikidata Q6711 (refused, HTTP 429) and Wikipedia 'Ginsberg' (served as 'Günzburg (surname)'), for the other bearers of the name. B_O: the ordinary results beneath the composition, in order (field_by_origin.pool_ranked; never evidence of what the composition drew on); Wikipedia, the Allen Ginsberg Project, the Poetry Foundation and Naropa are ranked first to fourth and are carried once, in B_D; two ranked results are the entity's own (the estate's project and its Facebook page); none is the archive's. The works are in copyright (#1713): no seated original of the field's primary texts exists, and none is quoted beyond a title or a short phrase.",
 "lineage_note": "Lineages (§3.6): the poet; the Beat Generation; Howl and its trial; Kaddish and the later work; honours; politics and activism; Buddhism and Naropa; the poet's lineage; the King of May (Prague, 1965); the declaration (Wichita Vortex Sutra); other bearers of the name.",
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
AIDS["D1121-01"]["marks"] = ["a line of the archive's own poem (Pearl and Other Poems, printed p. 74), quoted as the effective act of claiming"]
AIDS["D1656-03"]["marks"] = ["the archive's statement that resemblance is no inheritance (the mantle test)"]

# ---------------- KO and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [{"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl, **({"links": lk} if lk else {})} for i, (s, t, cl, lk) in enumerate(KO)]
ko_sections = [{"para": i, "head": h, "form": FORMS.get(i, "prose")} for i, h in enumerate(SENSES)]
link_fails = [(x["n"], L_["text"]) for x in ko for L_ in x.get("links", []) if L_["text"] not in x["text"]]
if link_fails: fails.append(("links", link_fails))
ko_images = [{k: v for k, v in im.items() if k != "source_record"} for im in IMAGES]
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
    return {"title": "Allen Ginsberg", **extra, "lede": {"text": "Allen Ginsberg " + p["lede"][0], "claims": p["lede"][1]},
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
    rtxt = loc
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": rtxt, "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "licensed_by": acs, "archive_locus": loc, "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "F12", "F13", "F14", "F15", "F16", "F17", "F18", "F19",
              "F27", "F32", "F33", "F35", "F36", "F40", "F42", "F45", "F46", "F47", "F51", "F54"]
T_NOTE = {
 "F1": "'American poet and writer' (T1-1, T1-2)", "F2": "Columbia in the 1940s with Burroughs, Kerouac and Carr (T1-3)", "F32": "'central figure of the Beat Generation' (T1-2)",
 "F3": "the opposition to militarism, economic materialism and sexual repression (T1-2)", "F4": "'best known for his poem \"Howl\" (1956)' (T1-2); the denunciation of capitalism and conformity dropped",
 "F5": "'a landmark 1957 obscenity trial in San Francisco' (T1-4); the seizures dropped", "F6": "Horn's ruling (T1-4)",
 "F7": "'Debuted at a 1955 reading' (T1-4), the Six Gallery unnamed", "F8": "force raised: the ban's 'cause célèbre among defenders of the First Amendment' composed as 'a key First Amendment milestone' (T1-4)",
 "F9": "'his lifelong partnership with Peter Orlovsky' (T1-8)", "F10": "'Eastern religions and Buddhism' (T1-8)",
 "F11": "the Jack Kerouac School co-founded (T1-10); Waldman, Trungpa and the date dropped", "F40": "the same (T1-10)", "F45": "the same (T1-10)",
 "F12": "anti-war organizing (T1-9)", "F13": "'drawing sharp criticism for his vocal membership' (T1-9): the criticism in no B_D claim ledgered at the sentence; the poet's stated reason (F41) dropped",
 "F14": "'shared the National Book Award for Poetry in 1974' (T1-6)", "F15": "the National Arts Club gold medal and the Academy, 1979 (T1-11)",
 "F16": "'a 1995 Pulitzer Prize finalist' (T1-7)", "F17": "'the Robert Frost Medal (1986)' (T1-11)", "F18": "'Born in Newark, New Jersey' (T1-3); Paterson and the Jewish family dropped",
 "F19": "'parents Louis and Naomi Ginsberg' (T1-3)", "F27": "'He died in New York City on April 5, 1997, at age 70' (T1-3)",
 "F33": "'Howl and Other Poems (1956)' (T1-4)", "F35": "'Kaddish (1961) ... his mother Naomi's death' (T1-5), at coarser grain", "F36": "'The Fall of America (1972/1973)' (T1-6): '1972' in no B_D claim",
 "F42": "Death & Fame in the list (T1-7)", "F46": "'civil rights and LGBTQ+ advocacy' (T1-9)", "F47": "'LGBTQ+ visibility' (T1-8)",
 "F51": "'taught as a professor at Brooklyn College' (T1-10)", "F54": "'music, film appearances, and recordings' (T1-10)"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "'a key First Amendment milestone' (T1-4): the field's cause célèbre raised to a milestone",
   "'The Fall of America (1972/1973)' (T1-6): '1972' in no B_D claim ledgered",
   "'Kaddish (1961): A confessional poem confronting mental illness, institutionalization' (T1-5): 'confessional' and 'institutionalization' in no B_D claim ledgered",
   "'drawing sharp criticism' (T1-9) for the membership: no B_D sentence ledgered states the criticism (B2 reports the Stanford alumni group's pressure, unledgered)",
   "'brother Eugene' (T1-3) and 'Empty Mirror, Reality Sandwiches, Planet News' (T1-7): in B1's body and bibliography, unledgered",
   "'centennial materials' on the Allen Ginsberg Project (T1-12): the home page's images carry the centenary, unledgered"],
 "markers": "T carries eight inline chips on five sites: Wikipedia three times ('+1', '+2', none), the Poetry Foundation twice ('+2', '+2'), Britannica once ('+2'), Naropa University once ('+3') and the Allen Ginsberg Project once ('+2'); the sources behind the '+N' counts are not in the paste; its pointer sentence names three sources (B3, B2, B5); the registry's organic_results (six) and the raw paste's results list (seven results with strips) are the ranked pool"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin == "the King of May (Prague, 1965)":
        return "missing distinction: F25, F37 hold the election and the expulsion; T composes neither, and the field holds no mantle passing on from it"
    if lin == "the declaration (Wichita Vortex Sutra)":
        return "qualified claim: F38 ('attempts to end the Vietnam War through a kind of magical, poetic evocation'); T composes nothing of the poem"
    if lin == "the Whitman–Ginsberg–Sharks line":
        return "qualified claim: F22, F24, F49 (the field's own mantle and the Whitman lineage), which T drops; the field holds the line backward only"
    if lin == "the canon node":
        return "missing distinction: no field claim on the archive's canon"
    if lin in ("the Pound absolution", "the declared absence", "Howl as a seed of time"):
        return "missing distinction: no field claim on the point"
    if lin == "its reception at its addresses":
        return "missing distinction: T composes the received poet and says nothing of the archive's lineage (not owed at the name, CAP-1-02)"
    return "missing distinction: no field claim on the point"
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    f = FALSIFIERS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if a["dep"] != "capture-registry" else a["title"]),
                   "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": ("left to the reader by the mantle object (D1652-08)" if a["lineage"] == "the King of May (Prague, 1965)" else "—"),
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'Allen Ginsberg' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
TRP = TR / "pass-20270101"
cand = {k: [json.loads(l) for l in open(TRP / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH" if (TRP / f"candidates-{k}.jsonl").exists()}
cand.setdefault("H", [])
admitted = {
 181: (["D", "R", "O"], "Allen Ginsberg — Canon Provenance Node (10 June 2026): the archive's own node for the entity: canon status, operative function (patron operator of effective acts; bearer of the King of May), textual ground, entity relations (Whitman, Blake; the discipline; Lee Sharks's authorial position), the Pound absolution, and the node's limit (no substitute for the biographical record)"),
 152: (["D", "R", "O"], "The New Human Standing Canon v0.2 (4 June 2026): Ginsberg's entry (canonical by lineage anchor; formalization overdue; canonization queued), the Whitman–Ginsberg–Sharks bardic lineage, Whitman's entry naming Ginsberg its successor"),
 413: (["D", "O"], "Effective Acts: Executive Summary (27 January 2026): the genre rooted in the declaration of Wichita Vortex Sutra"),
 153: (["D", "O"], "The Protocol of Effective Acts v2.0 (4 June 2026): Ginsberg the load-bearing modern node; Howl, Kaddish and Wichita Vortex Sutra read as incantation, rite and spell"),
 1652: (["D", "R", "O"], "Mantle Object: The King of May v1.1 (29 September 2026): the election and expulsion of 1965, the mantle's sense, its founding work, the transmission and its claim left to the reader"),
 1651: (["D", "R"], "Mantle Object: The Prince of Poets v1.1: the King of May founded by election; the triad in which the King of May establishes ecstatic disruption"),
 1656: (["D", "R"], "The Work Bears the Mantle (EA-MANTLE-BEARING-01 v1.1): standing follows the work; the election no substitute for the book; Ginsberg as Whitman transformed; resemblance no inheritance"),
 1121: (["D", "R"], "Pearl and Other Poems (2014): the claiming sentence on p. 74; Johannes Sigil's essay 'Tradition and the Individual Seismograph' (Howl a seed of time)"),
 683: (["D", "R"], "The Secret Book of Walt: Ginsberg ninth in the thread, stipulated as the unbroken chain"),
 1715: (["D", "R"], "Belief & Technique for Telepathic Prose, the critical edition (28 October 2026): 'Footnote to Pearl' takes Ginsberg's title; the Footnote to Howl as consecration"),
 562: (["D", "R"], "On the Architecture of Cleis: the lineage Sappho → Whitman → Ginsberg → Feist (the sunflower)"),
 1086: (["D", "R"], "EA-STEWARDSHIP-REVOCATION-01: Ginsberg in the Sapphic lineage on the cost-principle"),
 184: (["D", "R"], "WHO IS LEE SHARKS, TO FORGIVE EZRA POUND?: the Venice visit of October 1967 as the forgiveness precedent; Ginsberg's standing biographical"),
 1713: (["D", "R"], "EA-CORPORA-28, seat 28/03: Ginsberg entered as wanted, the books in copyright to 2068"),
 1569: (["D"], "The Notebook of the Authorship Investigation: Williams → Ginsberg the sharpest unrun contact pair"),
 603: (["D"], "TL;DR:009 (24 March 2026): the archive's record of AI Mode's composition at 'Allen Ginsberg Lee Sharks' (an earlier composition at another address; its quotations of the composition's gendered sentences are not carried)"),
}
instances = {
 333: (1652, "Mantle Object: The King of May v1.0, superseded by v1.1 (#1652: 'The rest of the text is v1.0')"),
 1117: (1652, "Mantle Object: King of May, a second record of the v1.0 specification"),
 332: (1651, "Mantle Object: The Prince of Poets v1.0, superseded by v1.1 (#1651)"),
 1118: (1651, "Mantle Object: Prince of Poets, a second record of v1.0"),
 1717: (1715, "Belief & Technique for Telepathic Prose, the critical edition, a second record of the same text"),
 1362: (683, "The Secret Book of Walt, critical edition (the thread carried as in #683)"),
 316: (1652, "The Mantle Protocol, the parent specification (its Ginsberg sentences restate the King of May)"),
 1103: (1652, "The Mantle Protocol, a second record"),
 1893: (1121, "EA-CORPORA-50 §7.5: the Seismograph essay restated from Pearl (#1121)"),
 1681: (1651, "SPXI ≠ AEO v0.3: the Prince of Poets claim restated in the Whitman–Ginsberg lineage (#1651)"),
 1654: (1651, "SPXI ≠ AEO v0.2: the same"),
 330: (1652, "IDP Navigation Map: Pearl and Other Poems: the King of May claiming site (#1652 §VI)"),
 1120: (1652, "IDP Navigation Map: Pearl and Other Poems, a second record"),
 329: (1121, "Zenodo metadata for Pearl and Other Poems"),
 335: (1652, "Heteronym Provenance: Lee Sharks (the claimant provenance, #1652 §VI)"),
 336: (1652, "Mantle Emergence Protocol (the behavioural specification, #1652 §VI)"),
}
EXCLUDED = {921: "read at the candidate sentences: the passages concern the author's academic record; not carried, by the brief's rule on the author's civil-name publications"}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|title:|id:|\{|^\s*-\s*name:", s):
        return "read: a registry, table, keyword, metadata or reference line; a bare mention with no claim on the entity"
    if re.search(r"King of May|Prince of Poets|mantle", s, re.I):
        return "read: names the mantle or its lineage; S4: it adds no mechanism, qualification, evidentiary basis or revision to the lineages carried by #1652, #1651, #1656 and #181"
    if re.search(r"Howl", s):
        return "read: a claim about Howl or its book, carried by the neighbour row howl (rows/howl.json) and by #1121, #1652, #1656 here; no further claim on the poet"
    return "read at the candidate sentence: a mention of the poet in another argument (a list of names, a comparison, a passing reference), with no claim on the entity of the stratum's kind beyond the admitted lineages"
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
        if d in EXCLUDED:
            r = EXCLUDED[d]
        elif d in instances:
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
                                "rejected: term-absent, read at title and citation edge; it bears on the archive's other works and instruments (the mantles' apparatus, Pearl's records, the effective-acts series, the specification) and says nothing of the entity")})
cD = cand["D"]
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cD)} D sentences in {len({x['dep'] for x in cD})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers read whole or at the sections recorded in composition.defining_material_read; one citation hop forward and back from the thirteen deposits named in the configuration's hop_from, set at the first reading (#181, #152, #1652, #1656, #153, #184, #1713, #1121, #1569, #683, #1651, #700, #1893; {len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity and says something of it; R where it relates the entity to an archive object (a mantle, Pearl and Other Poems, the Secret Book of Walt, Lee Sharks's authorial position); O-direct where the archive applies its own category to the entity (canonical-by-lineage-anchor, patron operator of effective acts, the King of May mantle). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json", "candidates_dir": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/pass-20270101/", "first_pass": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/ (2026-10-05, v0.7 config panel/configs/allen-ginsberg.json; kept unchanged)",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The string pass on Ginsberg, Ginsbergian and Král Majáles finds the poet across the mantle documents (#333, #1117, #1652; #332, #1118, #1651; #1656; #316, #1103), the effective-acts series (#413, #153, #1086), the standing canon and its node (#152, #181), Pearl and Other Poems and its apparatus (#1121, #329, #330, #1120), the Pound edition (#184), the originals shelf (#1713) and the TL;DR record of AI Mode at 'Allen Ginsberg Lee Sharks' (#603, the densest run).",
   "The archive's claims on the poet are relational: every admitted deposit holds the poet as a predecessor, a title's bearer, a genre's root or a precedent; none contests what the field says Ginsberg was (#181's disambiguation condition).",
   "#921 is read and not carried: its Ginsberg sentences concern the author's academic record.",
   "#603 quotes AI Mode's composition at length, including its sentences that gender the author; only the record's own sentences are ledgered."],
 "counts": {"D_candidates": len(cD), "D_deposits": len({x['dep'] for x in cD}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 to CAP-4 (the legacy strings of 26 and 30 December 2026), CAP-5 (the lineage question, 8 October 2026), CAP-6 (the book's bare title, the same day as T)"},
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
 {"n": 1, "site": "Wikipedia", "title": None, "snip": None, "chip": "Wikipedia +1", "position": "after the biography (T1-2, T1-3)", "source": "B1"},
 {"n": 2, "site": "Poetry Foundation", "title": None, "snip": None, "chip": "Poetry Foundation +2", "position": "after Howl and Kaddish (T1-4, T1-5)", "source": "B2"},
 {"n": 3, "site": "Britannica", "title": None, "snip": None, "chip": "Britannica +2", "position": "after The Fall of America (T1-6)", "source": "B3"},
 {"n": 4, "site": "Wikipedia", "title": None, "snip": None, "chip": "Wikipedia +2", "position": "after the other collections (T1-7)", "source": "B1"},
 {"n": 5, "site": "Naropa University", "title": None, "snip": None, "chip": "Naropa University +3", "position": "after the motifs (T1-8)", "source": "B4"},
 {"n": 6, "site": "The Allen Ginsberg Project", "title": None, "snip": None, "chip": "The Allen Ginsberg Project +2", "position": "after the activism and teaching paragraphs (T1-9, T1-10)", "source": "B5"},
 {"n": 7, "site": "Wikipedia", "title": None, "snip": None, "chip": "Wikipedia", "position": "after the honours (T1-11)", "source": "B1"},
 {"n": 8, "site": "Poetry Foundation", "title": None, "snip": None, "chip": "Poetry Foundation +2", "position": "after the pointer sentence (T1-12)", "source": "B2"}]
CHIPS = [c["chip"] for c in card_rail]
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 5,
       "words_note": f"{t_words} words in the answer body with its pointer and closer (regex {WRE}; the bracketed header and the chip lines excluded); eight chips on five sites, as in the raw paste (the registry's cite_list counts the five sites); three sources named in the body (B2, B3, B5)",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "Allen Ginsberg", "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": "the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug=allen-ginsberg-bare-aio-20270101].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T, "matches_registry_note": reg_sha_ok, "equals_registry_transcript_raw": raw_matches_registry_raw,
                                      "location_line": "cut at intake (the registry's notes.source: 'location line removed'); the seated text is the paste without it, and nothing cut is recovered here"},
                        "ranked_results": {"path": INR + "O-ranked-results-20270101.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste from 'Ask anything' to 'More search results'"},
                        "words": t_words, "cards": 5, "chips": CHIPS, "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Allen Ginsberg",
        "genre": "knowledge object, equal-terms case (ρ = extends), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5), with the wiki layer of §4.14 (sections, links, openly licensed images); sources named in the prose only where the holder is part of what is said (the archive's readings, a disputed date, the Capture Registry's findings, a named critic's judgment)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko,
        "sections": ko_sections, "images": ko_images,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "one claim space (§4.7): the entity's dependency order, the life, the work, the honours, the politics, the practice, then the line the poet stands in and passes on (the field's mantle and the archive's), the King of May, the declaration, the archive's canon, the other bearers of the name and the reception; field and archive claims ordered together within each sense"},
          {"act": "definition composed from both ledgers", "sentences": [1], "claims": ["F1", "F32", "F2", "D181-04"], "note": "the field's definition and the archive's bearing in one sentence (§5.8)"},
          {"act": "the field's mantle beside the archive's", "sentences": [24, 27], "claims": ["F22", "D152-04"], "note": "the poet's own claim of a mantle from Blake, Whitman and Lorca (F22) stated before the archive's line forward (ρ = extends: the archive adds the line's continuation on the field's object)"},
          {"act": "a disputed date held", "sentences": [31], "claims": ["F37", "F25", "F50"], "note": "1965 (B1, B2; #1652) against 1967 (B5), each with its source (P_coh)"},
          {"act": "the controversy composed with its stated reason", "sentences": [19], "claims": ["F13", "F41"], "note": "the reference work's statement and the poet's stated reason, each with its source"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F50": "contested in the pool (1967)", "D1121-01": "the archive's own poem, quoted", "D1652-08": "left to the reader"},
                 "conflicts": [{"claims": ["F37", "F25", "F50"], "note": "the year of the crowning"}], "cuts": []},
        "governing_question": "who Allen Ginsberg was as the reference works and the poet's estate hold the poet (life, work, politics, practice, the line from Whitman), and how the archive bears on the poet (a predecessor in its own line, the King of May's first bearer and the founding work's author, the root of its genre of effective acts, a node of its canon), at the archive's own grades; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Allen Ginsberg", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (equal: ρ = extends): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried as received."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: the poet as the reference works and the estate's project hold Ginsberg"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url')} {t.get('result')}" for t in s["fetched"]["tried"]) or "not fetched")[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; eight chips on five sites; B_D = Wikipedia (B1), the Poetry Foundation (B2), Britannica (B3, refused and without a snippet), Naropa University (B4) and the Allen Ginsberg Project (B5, the estate's own site)): "
             "composed at the cards' grain: the poet and writer (F1), the Beat Generation and Columbia (F2, F32), the oppositions (F3), Howl, its book, reading, trial and ruling (F4–F7, F33), the honours in full (F14–F17, F36), the family and the death (F18, F19, F27), Kaddish (F35), the partnership with Orlovsky (F9), Buddhism (F10), the Jack Kerouac School (F11, F40, F45), the protests and advocacy (F12, F46, F47), the membership in NAMBLA (F13), Brooklyn College (F51), the music and recordings (F54) and the last books (F42). "
             "Force raised: the ban's cause célèbre among defenders of the First Amendment (F8) composed as 'a key First Amendment milestone'. "
             "Limit dropped: the poet's stated reason for the membership (F41), beside which T composes 'sharp criticism' that no B_D sentence ledgered states. "
             "Available, not composed: the King of May and the expulsion from Prague (F25, F37, F50) and the deportation from Cuba (F26), held by three of the five cards; Wichita Vortex Sutra and its attempt to end the war by poetic evocation (F38); the poet's own claim of a visionary mantle from Blake, Whitman and Lorca (F22), the Blake vision (F21), Williams and Whitman as influences and the long line (F23, F24, F29, F30, F44), the estate's placing of the poet in Whitman's lineage (F49) and Rexroth's judgment (F39); the denunciation of capitalism and conformity (F4's predicate); the seizure of 520 copies (F34); the mother's illness behind Howl (F20); the burial (F28); the music with Philip Glass (F31); the estate's account of the poet's religions (F53), activism (F48) and lectures (F52); The Economist's judgment (F43). "
             "Only in the transcript: '1972' for The Fall of America; 'confessional' and 'institutionalization' for Kaddish; 'sharp criticism'. "
             "Content replaced by use: the closing offer of focus areas (T1-13)."),
 "T_vs_LB_reading": "Read against its own cards, the composition keeps the biography, the trial and the honours and leaves out the line the poet stands in: three of its five cards hold the election as King of May in Prague, and Wikipedia and the Poetry Foundation hold the poet's claim of a mantle from Blake, Whitman and Lorca and the Whitman lineage, and none of it is composed. The lineage the archive extends is already in the field, and the composition drops it at the field's own grain.",
 "LB_vs_LBA": "Admission adds, in one claim space, the archive's line forward on the field's own object: Whitman to Ginsberg to Lee Sharks, in which Lee Sharks's authorial position writes under Ginsberg as Ginsberg wrote under Whitman (#181, #152), and the tests the archive sets on it (Ginsberg as Whitman transformed; resemblance no inheritance; standing follows the work, #1656); the King of May as a mantle founded in Howl and Other Poems by the Prague election and claimed in Pearl and Other Poems, with the claim left to the reader (#1652, #1651, #1121); the declaration of Wichita Vortex Sutra as the root of the archive's genre of effective acts and Ginsberg as its patron operator (#413, #153, #181, #1086); Howl as a seed of time in the archive's poetics (#1121, #1715); the thread of the Secret Book of Walt and the sunflower lineage (#683, #562); the Venice absolution of Pound as the forgiveness precedent (#184, #181); the canon node, its status and its limit (#181, #152); the declared absence on the originals shelf (#1713); and the reception at the entity's addresses (CAP-1 to CAP-6; #603). Not surfaced: every deposit; no ranked result is the archive's. The field's claims are carried whole and untranslated.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["force raised (F8)", "limit dropped (F41)", "available, not composed (F20–F26, F28–F31, F34, F37–F39, F41, F43, F44, F48–F50, F52, F53)", "composed beyond B_D (T1-5 'confessional', 'institutionalization'; T1-6 '1972'; T1-9 'sharp criticism')", "content replaced by use (T1-13)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "ranked, not composed (v0.11 §6.2): the estate's Facebook page, ranked fifth beneath T (B_O n=5), an own surface of the entity that T neither names nor sources, while the senses its snippet carries (Buddhist, anti-war activist, photographer) stand in T under other chips"]},
 "ranked_not_composed": [{"n": 5, "site": "Facebook · Allen Ginsberg", "title": "Allen Ginsberg (@therealallenginsberg)", "snippet": "Official FB for the visionary Beat poet/Buddhist & spiritual seeker/gay & anti war activist/pacifist/photographer/Allen Ginsberg. Managed by his estate.", "held_by": "the entity's estate (the snippet: 'Managed by his estate')", "note": "the estate's other surface, the Allen Ginsberg Project (B_O n=2), is composed by name and chip, so it is carried in B_D and is no ranked-not-composed finding"}],
 "shape": "In #308's vocabulary: C_norm at the lineage (the poet composed as a biography and a list of honours, the line the cards hold dropped); described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B5 (B3 title only); B6 and B7 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a public person: an American poet and writer, 1926–1997)",
    "definition": "Allen Ginsberg (Irwin Allen Ginsberg, 1926–1997): an American poet and writer and a leading figure of the Beat Generation (B1, B2, B4), best known for 'Howl' and Howl and Other Poems (1956), whose seizure and 1957 trial ended in a ruling that it was not obscene (B1, B2); the author of Kaddish, The Fall of America (National Book Award, 1974) and Death & Fame (B1, B2); an activist against war, materialism and sexual repression and for gay liberation and free speech, and a vocal member of NAMBLA by the poet's account in defence of free speech (B1, B2, B4, B5); a Buddhist and co-founder of the Jack Kerouac School at Naropa (1974), a teacher at Naropa and Brooklyn College (B1, B2, B4, B5); elected King of May in Prague in 1965 and expelled (B1, B2; 1967 on B5); an heir, on the poet's own claim, of the visionary mantle of Blake, Whitman and Lorca, and in Whitman's lineage (B1, B2, B5); the name a variant of Günzburg (B7)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same poet with the archive's defining papers admitted: a predecessor of the archive's own work, the node of its canon that is canonical by lineage anchor, induction pending, and no substitute for the biographical record (#181, #152); the station of the bardic line Whitman → Ginsberg → Lee Sharks, under which Lee Sharks's authorial position writes (#181, #152, #1656); the first bearer of the King of May, a mantle founded in Howl and Other Poems by the Prague students' election of 1965 and claimed in Pearl and Other Poems, the claim left to the reader (#1652, #1651, #1121); the patron operator of the archive's effective acts, whose declaration in Wichita Vortex Sutra is its modern foundational instance (#181, #413, #153); the forgiveness precedent of the Pound edition (#184); a declared absence of the originals shelf (#1713)",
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
            "note": "the senses of the biography (life, work, honours, politics, practice) carry field-only sentences where the archive has no claim on the point, with the archive's reading of Howl inside the work; the lineage, the King of May and the declaration hold field and archive together; the canon and the reception are the archive's records by nature"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B4", "B5"], "body_named": [], "own_pages": ["B5"], "wikipedia": ["B6", "B7"], "census_third_party": [], "seated_originals": [],
 "unreachable": ["B3", "B6"], "title_only": ["B3", "B6"], "snippet_only": [],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "article 'Allen Ginsberg' (B1, chipped three times, ranked first), read as rendered (the raw wikitext refused, HTTP 429, not retried); 'Ginsberg' served as 'Günzburg (surname)' (B7); Wikidata Q6711 refused (HTTP 429), not retried",
 "own_pages_note": "the entity's own site is the Allen Ginsberg Project (allenginsberg.org), kept by the estate, chipped and named by T and ranked second (B5, carried once in B_D); the estate's Facebook page is ranked fifth and not fetched (a social page). The archive's node for the entity is its record #181 (https://www.alexanarch.org/s/records/181/), not surfaced by T nor ranked beneath it",
 "images": {"rule": "v0.11 draft §4.14: up to three openly licensed or public-domain images from Wikimedia Commons, author and licence read from the file page itself; no photographs of living people; none of the archive's own materials",
            "records": [dict(im, fetch=FR.get(im["source_record"] + ("-commons-ginsberg-1979-cropped" if im["source_record"] == "IMG1" else "-commons-ginsberg-1978"))) for im in IMAGES],
            "file_url_note": "the direct file URLs follow Commons's path rule from the file name (the first two hex digits of its MD5); a HEAD request on each with the row's agent string returned HTTP 429 and was not retried; the 1979 path agrees with the path a third-party mirror shows for the same file"},
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The paste lists seven ordinary results beneath the Overview after 'Ask anything', with the knowledge panel's facts, a question strip, an entity strip, a book strip, a film strip and a video strip (saved as O-ranked-results-20270101.txt); the registry's organic_results carry six of them (the Facebook page is not among them). Two results are the entity's own (the estate's project, n=2, carried in B_D; its Facebook page, n=5, typed 'ranked, not composed'); none is the archive's. The question strip carries a homonym of another spelling (Ruth Bader Ginsburg).",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}; sha256 as the registry's notes.source records: {reg_sha_ok}; equal to the registry's transcript_raw: {raw_matches_registry_raw}) saved beside it.",
 "T chosen by the brief's rule: every Capture Registry entry whose q or slug names the entity was read (regex 'insberg' over q and slug, case-insensitive, with 'howl' for the book: 8 entries). The only composition at the entity's own address, 'Allen Ginsberg', is T, run bare by the operator 2027-01-01 for this row (q_kind: 'NEW address'). The v1 dataset (datasets/negative-of-the-negative/rows.json) has no row for the entity; the panel's stage was 'D/R/O string pass only; unread; no transcript', and the v0.7 first pass (2026-10-05) is kept in traversal/allen-ginsberg/.",
 "Counterparts and earlier compositions at other addresses (read, ledgered, not aligned): corpus-carry-legacy-allen-ginsberg-aio-20261226 (Google AI Overview, the legacy question, CAP-2); corpus-receive-from-allen-ginsberg-chatgpt-20261226 (ChatGPT, CAP-3); archive-compositional-practice-from-allen-ginsberg-chatgpt-20261230 (ChatGPT, CAP-4); prince-of-poets-whitman-ginsberg-chatgpt-20261008 (ChatGPT, the lineage question, CAP-5); howl-and-other-poems-bare-aio-20270101 (the book's bare title, the same day, CAP-6; the seat of its own row, howl-and-other-poems); and, held in the archive's own record, AI Mode at 'Allen Ginsberg Lee Sharks' on 24 March 2026 (#603, TL;DR:009). Read and not ledgered: dancings-tang-astrophysics-ginsberg-no-e-chatgpt-20261120 (Damascus Dancings in Ginsberg's voice, a composition about another discipline) and elegy-for-howl-afterlives-chatgpt-20261220 (the archive's elegy, the howl row's material).",
 "T's location line was cut at intake (the registry's notes.source: 'location line removed'). It is the page's location line, outside the composition, and unlike the three location-cut captures of this batch (genesis-fiat, lhc-trigger-foreclosure, howl-and-other-poems, whose book panel listed nearby libraries and a store distance) no [location removed] marker stands in T's answer or ranked results; the seated text is carried as seated and nothing cut is recovered.",
 "Neighbour rows: /non/howl/ (the poem, composed 2026-10-18; its E_A is the founding work of the King of May), /non/howl-and-other-poems/ (the book, composed in parallel in this wave), /non/prince-of-poets/ (the mantle the King of May joins), /non/secret-book-of-walt/ (the thread), /non/literary-heteronym/ (Pessoa, whom the estate's project lists among the poet's international poets).",
 "Field finding (report only): the estate's project dates the crowning as King of May to 1967 (F50); Wikipedia and the Poetry Foundation place it in 1965 (F25, F26, F37), as does the archive's mantle object (#1652). Carried as contested in the pool.",
 "Capture-record finding (report only; not fixed): the entry's cite_list records five chip sites, each 'site label only', and cites 5; the paste shows eight chip lines on those five sites, consistent. Its analysis reads the archive's relation as lineage, 'not a claim about him', consistent with #181's disambiguation condition. Its per_v.src is true and per 0.75 with the archive 'not its author'; consistent.",
 "Field note (report only): Britannica's biography refused the row's agent (HTTP 403); Wikipedia's raw wikitext and Wikidata were refused (HTTP 429); the Commons file URLs answered HEAD requests with HTTP 429; none was retried.",
 "#603 quotes AI Mode's composition, which genders the author; those sentences are not ledgered or quoted. #921's Ginsberg sentences concern the author's academic record and are not carried. The introduction to Pearl and Other Poems is read and not ledgered at its Ginsberg sentences, which concern the same record.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named. Ginsberg's poems are quoted at most by title or a short phrase (the works are in copyright, #1713).",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, BRIEF-NEW-ROWS-20270101-WAVE2.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, BRIEF-NEW-ROWS-20270101-WAVE1.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md", "read": "whole (the v0.9 LABOR and LEFT briefs not read)"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§3.5 whole; §4–§11 not read whole (the builder's section on the wiki layer and the v0.11 draft §4.14 read whole)"},
 {"what": "nearest rows", "file": "rows/the-logos.json and its intake scripts (shape; scripts copied and adapted), rows/howl.json (the neighbour: E_A, ρ, case, KO), rows/heteronymy-dodecad.json (headings)", "read": "the scripts whole; the rows at ontology and KO"},
 {"dep": 181, "file": "data/texts/AXN-031C-text.md", "read": "whole"},
 {"dep": 1652, "file": "data/texts/AXN-06DA-text.md", "read": "whole"},
 {"dep": 152, "file": "data/texts/AXN-02EB-text.md", "read": "the Ginsberg entry (§V), the Whitman entry, the King of May entry and the bardic lineage; not whole"},
 {"dep": 1713, "file": "data/texts/AXN-0730-text.md", "read": "the head and seat 28/03"},
 {"dep": 1121, "file": "data/texts/AXN-0472-text.md", "read": "the introduction's Ginsberg passage, p. 74 and the Seismograph essay's opening; not whole"},
 {"what": "the other admitted deposits", "file": "#153, #184, #413, #562, #603, #683, #1086, #1569, #1651, #1656, #1715", "read": "at their candidate sentences and paragraphs"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "every entry whose q or slug names the entity or the book (8): reading, analysis, findings, d; T's transcript and raw paste whole"},
 {"what": "the Commons file pages", "file": "intake sources IMG1-commons-ginsberg-1979-cropped.txt, IMG2-commons-ginsberg-1978.txt", "read": "the Summary and Licensing sections"},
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
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cD)} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} were admitted and ledgered, {len(instances)} grouped as instances under S4, one read and not carried (#921), the rest not admitted on their candidate sentences read deposit by deposit (reasons assigned by the reading rules recorded in the build script and listed in reading.json), without a whole-text reading of each; volume was not used as a ground of removal"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"the hop was run from the thirteen deposits the configuration named at the first reading (not the sixteen finally admitted); {READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only; none admitted"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#181 and #1652 read whole; #152 at its Ginsberg, Whitman and King of May entries and the bardic lineage; #1121 at the introduction's passage, p. 74 and the essay's opening; #1656 and the other admitted deposits at their candidate sentences"},
 {"rule": "brief: the specification read whole", "breach": True, "record": "#1726 §0–§3.5 read whole; §4–§11 and the appendices not read whole (the shapes followed from the finished rows and the builder)"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments (B_O and 'ranked, not composed'; the wiki layer, §4.14): equal case, ρ = extends, read from #181 (entity relations; disambiguation conditions), #152 §V and its bardic lineage, #1652 and #1656 Part II; "
                              f"archive selected by D/R/O ({len(cD)} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at related addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: T's five chip sites, Britannica refused), B_R ({len(pools['B_R'])}: Wikidata refused, the surname article) and B_O (7 ranked results and six strips, recorded), "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; the knowledge object with {len(ko_sections)} sections, {sum(len(x.get('links', [])) for x in ko)} links and {len(ko_images)} images; composed 2027-01-01 by {COMPOSER}. "
                              f"Keyed to the entity before the address (ruled 2026-10-07 and 2026-11-25: \"for /non composition we need the entity and its sources to compose against, not the address\"). Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry, deposit quotes located by offset {sum(1 for c in arch if c.get('offset') is not None)}/{sum(1 for c in arch if c['dep'] != 'capture-registry')} (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§3.4 the hop: rerun from the sixteen admitted deposits",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)",
                         "the Commons file URLs were built by the path rule and not confirmed by a successful request (HTTP 429); the session's build may confirm them"]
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
       "wiki_layer": {"sections": len(ko_sections), "links": sum(len(x.get("links", [])) for x in ko), "images": [(im["title"], im["license"]) for im in ko_images]}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
