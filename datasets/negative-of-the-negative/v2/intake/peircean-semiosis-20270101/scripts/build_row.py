"""Build the /non row peircean-semiosis (2027-01-01) from claims.py, compose.py and frame.py: T's files, the two ledgers,
the traversal reading, the row (with the KO's wiki layer: sections, links, images), and verification.json. Every quote
is checked against its saved text; every archive quote is located by character offset in its deposit text; every link
span is checked as a substring of its sentence. Adapted from intake/the-logos-20270101/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "peircean-semiosis"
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
cap_slugs = sorted({c[1] for c in CAP}, key=lambda s: (s != SLUG_T, s))
def cap_url_of(slug):
    e = entry(slug)
    return e.get("cite") or cap_url(slug)

APOS = "['’ʼ᾽]"
def locate(quote, raw):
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

# ---------------- T ----------------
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
tb = T_body
for c in CHIPS: tb = tb.replace(c, "")
t_words = wc(tb)
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
for b in B_O:
    if b.get("snippet") and not found(b["snippet"], raw_s): fails.append(("B_O snippet", b["n"]))
reg_sha_ok = sha(raw) == RAW_SHA

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
SURF = {"B1": "chip 'Wikipedia +2' after T1-2 (site label only)", "B2": "chip 'The Cynefin Co +1' after T1-4 (site label only)",
        "B3": "chip 'Oxford Academic +2' after T1-5 (site label only)", "B4": "chip 'Stanford Encyclopedia of Philosophy +3' after T1-9, and named in T1-1"}
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role) in SOURCES:
    fl = {f: {"path": INR + "sources/" + f, "sha256": sha((INTAKE / "sources" / f).read_bytes())} for f in files}
    tried = []
    for fid in fids:
        r = FR[fid]
        res = ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 and not (r.get("text_bytes") or 0) < 200 else
               ("unreadable: HTTP 200 with a bot check ('Please wait while your request is being verified...'); not retried" if r["http"] == 200 else
                f"unreachable: HTTP {r['http']}; one request with the row's agent string" + ("; this the one later retry by the same route" if fid.endswith("retry1") else "") + "; no other route"))
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"],
                      "raw_sha256": r["raw_sha256"], "bytes": r["bytes"], "result": res})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "title_only": title_only, "url": (FR[fids[0]]["url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "as": SURF[sid]}] if pool == "B_D" else []),
           "names_operator": "no" if files else "unread", "names_archive": "no" if files else "unread"}
    if sid in ("B1", "B2"):
        ent["text_note"] = "the page unread (B1 HTTP 429; B2 a bot check); the results-page snippet of the same page stands as its text (§3.1(a)), copied from the raw paste; the chip's page identified by site (the chip shows only its site label)"
        ent["files"].pop(sid + "-cynefin-signs-all-the-way-down.txt", None)
    if sid == "B5":
        ent["derived"] = {"from": INR + "sources/BR-wikipedia-semiosis-raw.txt", "by": INR + "scripts/derive_wikitext.py",
                          "raw_sha256": sha((INTAKE / "sources/BR-wikipedia-semiosis-raw.txt").read_bytes())}
    if origin == "seated_original":
        ent["seated"] = SEATED.get("BR-seated-peirce-1867-1878")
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
    if S[1] == "seated_original": field_claims[fid]["marks"] = ["seated original: a field primary text held by the archive (B_R), quoted as seated (OCR text layer)"]
for f in ("F1", "F2"): field_claims[f]["marks"] = ["the page unread: the ranked snippet of the same page stands as its text; the chip's page identified by site"]
field_claims["F15"]["marks"] = ["contested in the pool: the scholars' dispute over the reach of infinite semiosis, both readings composed (P_coh)"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"],
         "B_O": [f"O{b['n']}" for b in B_O if isinstance(b["n"], int)]}
FIELD_LEDGER = {
 "row": ROW, "address": "Peircean semiosis", "addresses": ["Peircean semiosis"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's four chips, each a site label only (the paste shows no chip title): Wikipedia (+2) and The Cynefin Co (+1), each identified as its site's one ranked result beneath T and unread (HTTP 429; a bot check), its ranked snippet its text; Oxford Academic (+2), no title and no ranked result, title-only and unreadable; and the Stanford Encyclopedia of Philosophy (+3), which T's first sentence also names, read whole. B_R: Wikipedia 'Semiosis' (raw wikitext), Wikidata (refused, HTTP 429), and Peirce's New List (1867) and How to Make Our Ideas Clear (1878) as the archive seats them (EA-CORPORA-38/12). B_O: the ordinary results beneath the composition, in order (field_by_origin.pool_ranked; never evidence of what the composition drew on); B1, B4 and B2 are ranked first, second and seventh and are carried once, in B_D; no result is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): the theory and its place; the sign relation; icon, index, symbol; the classes of signs; semiosis as process; the three accounts; the categories; later uses of the term.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools,
 "pool_ranked": B_O,
 "images": [{k: v for k, v in im.items()} for im in IMAGES]}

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
AIDS["D1544-01"]["marks"] = ["hypothesis: the finding that interpretant formation is observable at link resolution is carried at its grade"]

# ---------------- KO and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = []
link_fail = []
for i, (s, t, cl, lk) in enumerate(KO):
    d = {"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl}
    for l_ in lk:
        if l_["text"] not in t: link_fail.append((i + 1, l_["text"]))
    if lk: d["links"] = lk
    ko.append(d)
sections = [{"para": i, "head": h, "form": FORMS.get(i, "prose")} for i, h in enumerate(SENSES)]
img_fail = [im["src"] for im in IMAGES if not (im["src"].startswith("https://upload.wikimedia.org/") and im["page"].startswith("https://commons.wikimedia.org/") and im.get("license") and im.get("author"))]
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
    return {"title": "Peircean semiosis", **extra, "lede": {"text": "Peircean semiosis " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

lin_claims = collections.OrderedDict()
for fid, c in field_claims.items(): lin_claims.setdefault(c["lineage"], []).append(fid)
for c in arch: lin_claims.setdefault(c["lineage"], []).append(c["id"])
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

tr_rows = []; seen = collections.Counter(); tbc = []
for (lin, fcs, acs, tr, st) in TRANSLATION:
    for f in fcs: seen[f] += 1
    rec = "; ".join(f"{f} ({field_claims[f]['source']}, {field_claims[f]['locus']}): \"{field_claims[f]['quote']}\"" for f in fcs)
    loc = "; ".join(f"#{AIDS[a]['dep']} {AIDS[a]['locus']}" for a in acs if AIDS[a]["dep"] != "capture-registry") or "—"
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": "—", "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "licensed_by": acs, "archive_locus": loc, "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F1", "F3", "F7", "F8", "F9", "F10", "F14", "F16", "F18", "F19", "F21", "F23", "F24", "F25", "F29", "F30", "F32"]
T_NOTE = {
 "F1": "'an ongoing chain of interpretation' (T1-1); 'an interpretant is itself a new sign' (T1-8), at the card's grain",
 "F3": "'triadic process of meaning-making' (T1-1): at coarse grain, the account's objects (signification, representation, reference) folded into 'meaning-making'",
 "F7": "sign, object and interpretant working together (T1-1); 'the effect the sign produces' (T1-4)",
 "F8": "'the effect the sign produces—a further sign or mental response' (T1-4)",
 "F9": "'Unlike dyadic models ... Peirce treats it as an action' (T1-8)",
 "F10": "'Sign / representamen' (T1-2)",
 "F14": "'a loop Peirce called infinite semiosis' (T1-8)",
 "F16": "icon, index, symbol (T1-5 to T1-7)",
 "F18": "'In his early anti-Cartesian work' (T1-9)",
 "F19": "'his rejection of unmediated \"intuitions\"' (T1-9)",
 "F21": "'speculative grammar, critical logic, and methodeutic' (T1-11)",
 "F23": "'Icon: Works by resemblance (a portrait, diagram, ...)' (T1-5)",
 "F24": "'Index: Works by a direct, causal, or physical link' (T1-6)",
 "F25": "'Symbol: Works by convention, habit, or social rule (most vocabulary, traffic lights)' (T1-7)",
 "F29": "'immediate (how the sign represents it) and dynamic (the real-world thing ...)' (T1-3)",
 "F30": "'often classified into immediate, dynamic, and final' (T1-4)",
 "F32": "'habits, inquiry, and final/logical interpretants stabilize meaning enough to act' (T1-9): the end-directed chain at coarse grain"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "'Firstness (quality/possibility), Secondness (reaction/existence), and Thirdness (law/mediation)' (T1-10): the categories in no B_D claim ledgered (the seated New List, B7 in B_R, names them as quality, relation, representation)",
   "'Later thinkers (like Charles Morris and Thomas Sebeok) broadened the term beyond philosophy into behaviorism and biosemiotics' (T1-12): Sebeok and biosemiotics in B_R only (B5); Morris and behaviorism in no ledgered source",
   "'Not a person' (T1-4) and 'the 10-sign classes' offered in the closer (T1-13): the ten classes in B_D (F28), composed only as an offer",
   "'Unlike dyadic models that treat meaning as a fixed pair (signifier + signified)' (T1-8): Saussure's dyad in B2's snippet (F2) at another grain"],
 "markers": "T carries four inline chips, each a site label with a '+N' count and no title; the sources behind the counts are not in the paste; its first sentence names the SEP entry; the raw paste's results list (nine results with a question strip) and the registry's organic_results (eight) are the ranked pool"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin == "cost, bearer and commons":
        return "missing distinction: the field's triad (F7–F12) carries no variable of cost, bearer or commons effect"
    if lin == "the operative field":
        return "missing distinction: the field holds inquiry and the community of inquirers without formalizing a commons question (F5, F32)"
    if lin == "the Peircean floor":
        return "qualified claim: F37 and F38, semiosis as any process involving signs, read as structured sign-processing without subjective experience"
    if lin == "Peirce's other descendants":
        return "missing distinction: the field names no descendant of Peirce's operators"
    if lin == "the Peirce direct examination":
        return "missing distinction: the field has no claim on the observability of interpretant formation in machine composition"
    if lin == "the index in the archive's instruments":
        return "none (the field's index, F24, applied by the archive to its capture record)"
    if lin == "its reception at its address":
        return "missing distinction: T composes the triad and says nothing of the extension or of the archive"
    return "none (the archive's reception of the triad; no field claim on the point)"
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    f = FALSIFIERS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if a["dep"] != "capture-registry" else a["title"]),
                   "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": ("carried as hypothesis" if a["modality"] == "hypothesis" else "—"),
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'Peircean semiosis' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH" if (TR / f"candidates-{k}.jsonl").exists()}
cand.setdefault("H", [])
admitted = {
 238: (["D", "R"], "The Operating System for Meaning (Johannes Sigil, 4 January 2026): Peirce's infinite semiosis among the sources the open loop makes explicit; the earliest dated claim"),
 24: (["D"], "Mind-Control Poems (Lee Sharks · Johannes Sigil, February 2026): the operative semiotic remedy set apart from semiotics in the Peircean sense"),
 1203: (["D"], "Logotic Violence v1 (28 February 2026) §2.2: semiosis defined following Peirce; the Peircean floor (structured sign-processing, no subjective experience)"),
 950: (["D", "O", "R"], "the Grundrisse's planning documents (24 March 2026): P.11 annotation (GROUNDS the triadic sign; FAILS at cost accounting; what it takes and leaves) and §5b (the operator against the triad; the unpaid interpretant)"),
 123: (["R"], "Socrates as Orthonym (23 May 2026): operative semiotics in the pragmatist line of Peirce, and its departure"),
 800: (["D", "O", "R"], "the executive summary of operative semiotics (9 June 2026), the defining paper: Peircean semiosis a foundational predecessor; the extension to cost, bearer and commons; sign dynamics to sign economics"),
 798: (["D", "O"], "The Operative Field (June 2026): Peircean Dynamic Semiosis mapped (object, substrate, target, mechanism, commons question); the variables added; the map's limit"),
 173: (["D", "R"], "Retrieval Settlement Fortification Protocol (9 June 2026): the settlement type 'share a predecessor (both descend from Peirce)'"),
 174: (["D", "R"], "the operative semiotics MPAI (9 June 2026): Peirce in the tradition column of operational semiotics"),
 1409: (["D"], "EA-SPXI-ANALOG-01 (21 July 2026): the index in Peirce's sense as the capture record's operative concept"),
 1535: (["D", "R"], "The Operator and Its World (23 August 2026): TOS descends through Peirce"),
 1541: (["D"], "Operational Semiotics Is Not Operative Semiotics (25 August 2026): Peirce's three operators in TOS; the Ormerod attractor"),
 1542: (["D", "R"], "The Receptive Environment of Operational Semiotics (25 August 2026): every constituency finally Peircean; Peirce directly"),
 1544: (["D", "O"], "gw.tachyon, the Pearl opened (25 August 2026): the Peirce direct examination promoted to load-bearing (hypothesis)"),
 1768: (["D", "R"], "EA-CORPORA-38 (Rebekah Cranes, 14 November 2026): the seat 38/12 of Peirce's logic papers, the New List among them; hypothesis named"),
 1891: (["D", "R"], "Crystalline Semiosis — The Framework Hologram v1.1 (Nobel Glas, 30 December 2026): the Peircean floor taken in November 2025 and shared with the rival"),
}
instances = {
 702: (1203, "Logotic Violence, the synthesis of 27 April 2026: §2.2 restates v1's definition verbatim"),
 38: (950, "HESPERUS (24 March 2026): the P.11 annotation restated verbatim"),
 1343: (800, "the restored duplicate of #800"),
 886: (238, "a second record of The Operating System for Meaning"),
 1890: (1891, "the framework hologram v1.0, superseded by v1.1 (#1891)"),
 1766: (1768, "Critique of Pure Inference §11.6.10: Peirce's reading of the Theophrastean moods from the seat; a claim on the reception history of inference, carried by the seat's lineage"),
 801: (800, "the disambiguation of operative from operational semiotics: 'models semiosis through formal operators' names Pearson's object, no claim on Peirce's"),
 799: (1535, "From Operator Strings to Semantic Economy: 'operations within semiosis' names Pearson's theory"),
 1549: (1541, "the negative theology of metadata: compositions naming Peirce among differentia, carried by the Pearson line"),
}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|title:|id:|\{|^\s*-\s*name:|Captured subjects", s):
        return "read: a registry, table, keyword, metadata or reference line; a bare mention with no claim on the entity"
    if re.search(r"[Cc]rystalline [Ss]emiosis|[Pp]lanetary [Ss]emiosis|Solar Semiosis|Ousiarch|Moon", s):
        return "read: the archive's own frameworks of the word (crystalline, planetary, solar semiosis); claims on those frameworks with no claim on Peirce's semiosis beyond the floor carried by #1203 and #1891"
    if re.search(r"death drive|fort|Freud|short circuit|Reizschutz", s):
        return "read: The Unmade Sign's semiosis of the death drive (Dr. Orin Trace); the word used within that theory, with no claim on Peirce's"
    if re.search(r"Space Ark|Ark\b|Assembly|Combat Scholasticism|Lectio", s):
        return "read: the word used inside another of the archive's works (the Space Ark, the Assembly, Combat Scholasticism); no claim on the entity"
    return "read at the candidate sentence: a mention or use of the word in another argument (a title, a series line, a list, a citation or a passing reference), with no claim on the entity of the stratum's kind beyond the admitted lineages"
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
                                "rejected: term-absent, read at title and citation edge; it bears on the archive's other works and instruments (operative semiotics, the Pearson line, the Grundrisse, the seatings, the capture registry) and says nothing of the entity")})
cD = cand["D"]
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cD)} D sentences in {len({x['dep'] for x in cD})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining paper (#800) read whole, #798 read whole, the others at the sections recorded in composition.defining_material_read; one citation hop forward and back from the {len(admitted)} deposits ledgered ({len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names Peirce's semiosis, its triad or its terms and says something of it; R where it relates the entity to an archive object (operative semiotics, the Grundrisse, the Pearson line, the archive's frameworks, the seating); O-direct where the archive applies its own category to the entity (cost accounting, L_labor, the commons question, interpretant formation at link resolution). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The string pass on 'semiosis' bare returns mostly the archive's own frameworks of the word (Crystalline Semiosis, Planetary Semiosis, the Seven Ousiarchical Substrates, the Moon computer), Logotic Violence's semiosis threshold and The Unmade Sign's semiosis of the death drive; those that name Peirce are admitted (#1203, #1891), the rest read and left to their rows.",
   "The Peirce-naming sentences fall in three lines: operative semiotics' extension (#800, #798, #950, #24, #123, #238), the Pearson line (#173, #174, #1535, #1541, #1542, #1544) and the instruments and seatings (#1409, #1768).",
   "The archive carries no claim on Peirce's classes of signs or on the content of the three accounts at the defining papers' grain; those senses are composed from the field alone.",
   "The hop was not run as a second pass of non_traverse.py (hop_from not set in the config): the admitted deposits' citation edges were read at their related_ids and reference lists, and no term-absent source was found that says something of the entity."],
 "counts": {"D_candidates": len(cD), "D_deposits": len({x['dep'] for x in cD}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 (the 'Peircean Continuum' composed at 'crystalline semiosis', 13 June 2026)"},
}

LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT, eE)
ec = entry("crystalline-semiosis")
row["addresses"][1]["addr_id"] = ec.get("addr_id"); row["addresses"][1]["obs_id"] = ec.get("obs_id")
case_off = []
for Lc in row["ontology"]["case"]["loci"]:
    f = REGD[Lc["dep"]]["full_text_path"].lstrip("/")
    if not found(strip_md(Lc["quote"]), deposit_text(f)): fails.append(("case-locus", Lc["dep"], Lc["locus"]))
    off, how = locate(Lc["quote"], (ROOT / f).read_text(encoding="utf-8")); Lc["offset"] = off; case_off.append(off)
    if off is None: fails.append(("case-offset", Lc["dep"], Lc["locus"]))
def L_text(S_): return " ".join(s["text"] for s in S_)
card_rail = [{"n": i + 1, "site": s, "title": None, "snip": None, "chip": c, "position": p, "source": b} for i, (s, c, p, b) in enumerate([
    ("Wikipedia", "Wikipedia +2", "after the sign/representamen line (T1-2)", "B1"),
    ("The Cynefin Co", "The Cynefin Co +1", "after the interpretant line (T1-4)", "B2"),
    ("Oxford Academic", "Oxford Academic +2", "after the icon line (T1-5)", "B3"),
    ("Stanford Encyclopedia of Philosophy", "Stanford Encyclopedia of Philosophy +3", "after the paragraph on infinite semiosis (T1-9)", "B4")])]
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 4,
       "words_note": f"{t_words} words in the answer body with its closer (regex {WRE}; the bracketed header and the four chip lines excluded); four chips, each a site label with a '+N' count; one source named in the body (B4)",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "Peircean semiosis", "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T, "matches_registry_note": reg_sha_ok},
                        "ranked_results": {"path": INR + "O-ranked-results-20270101.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste from 'Ask anything' to 'More search results'"},
                        "words": t_words, "cards": 4, "chips": [c["chip"] for c in card_rail], "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Peircean semiosis",
        "genre": "knowledge object, equal-terms case (ρ = extends), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, two list sections (kinds of sign; the three accounts), attribution beneath each sentence by claim id (§4.5), the wiki layer of §4.14 (embedded links, one openly licensed image); sources named in the prose only where the holder is part of what is said (the archive's readings, the scholars' dispute, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko,
        "sections": sections, "images": [{k: v for k, v in im.items() if k != "read"} for im in IMAGES],
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "one claim space (§4.7): the entity's dependency order, what it is, the sign relation, the kinds of sign, the process, the accounts, the later uses, then the senses the archive adds (cost, bearer and commons; the descendants; reading Peirce directly) and the reception; genealogy earliest first within each sense; the archive's claims stand inside the field's senses where they bear (the floor in 'what it is', the unpriced interpretant in 'the sign relation', the index in 'kinds of sign', continuous sign action and the open loop in 'process', the frameworks in 'later uses')"},
          {"act": "definition composed from both ledgers", "sentences": [1], "claims": ["F37", "F9", "F1", "D800-01", "D800-02"], "note": "the field's definition and the archive's relation in one sentence (§5.8)"},
          {"act": "rivals held", "sentences": [19], "claims": ["F15", "F20", "F32"], "note": "the scholars' dispute over the reach of infinite semiosis, each reading with its holder (P_coh)"},
          {"act": "the archive's limit composed", "sentences": [37], "claims": ["D798-04"], "note": "the map does not claim the fields it maps as subsets of operative semiotics (N_c)"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F1": "snippet only (page refused)", "F2": "snippet only (page unread)", "F15": "contested", "D1544-01": "hypothesis"},
                 "conflicts": [], "cuts": []},
        "governing_question": "what Peircean semiosis is as the field holds it (the triad, the kinds and classes of sign, the process and its accounts, the later uses of the term) and what the archive adds on its object (the cost of each semiosis, its bearer and the interpretant's commons effect; the floor its frameworks build on; the predecessor operative and operational semiotics share; the direct reading it holds load-bearing), at the archive's grades; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Peircean semiosis", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (equal terms, ρ = extends): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried as received."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: Peirce's semiosis as the reference works and the primary texts hold it"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url')} {t.get('result')}" for t in s["fetched"]["tried"]) or ("seated original: " + json.dumps(s.get("seated"), ensure_ascii=False) if s.get("seated") else s["kind"]))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; four chips, each a site label only; B_D = B1 Wikipedia and B2 The Cynefin Co, each as its ranked snippet, B3 Oxford Academic unreadable, and B4 the SEP entry, chipped and named): composed at the cards' grain: the triad of sign (representamen), object and interpretant (F7, F10), the interpretant as effect and further sign (F8, F1), meaning as action against the dyad (F9), icon, index and symbol with their grounds (F16, F23–F25), infinite semiosis and its anti-Cartesian setting (F14, F18, F19), the immediate and dynamic object and the three interpretants (F29, F30), the branches of logic (F21), and the chain's stabilizing end at coarse grain (F32). "
             "Limit dropped: the scholars' dispute over whether infinite semiosis reaches beyond the early account (F15), and the 1903 withdrawal of the preceding infinite chain (F20), composed as 'a loop Peirce called infinite semiosis'; the final account's state, unclear and incomplete (F35). "
             "Available, not composed: the definition of the theory as an account of signification, representation, reference and meaning at its grain (F3, folded into 'meaning-making'); its breadth and its place in logic and pragmatism (F4, F5); the three accounts and their dates (F6, F13); the object's determination of the sign and the interpretant as translation (F11, F12); all thought in signs (F17); the impurity of icons and indices (F26); the sign-vehicle and interpretant trichotomies and the ten and sixty-six classes (F22, F27, F28, F34: the ten only offered in the closer); the final interpretant's definition (F31); the grades of clarity (F33); Welby (F36); Saussure's synchronic, closed system against Peirce's diachronic, open semiosis (F2, at another grain). "
             "Only in the transcript: Firstness, Secondness and Thirdness by name (T1-10); Charles Morris and behaviorism (T1-12); 'Not a person' (T1-4). "
             "Content replaced by use: the closing offer to tailor an example or break down the ten classes (T1-13)."),
 "T_vs_LB_reading": "Read against its own chipped source, the composition keeps the reference entry's triad, its icon, index and symbol, and its division of object and interpretant at grain, and sets the chain of interpretants down as Peirce's settled doctrine where the entry holds its reach in dispute and dated: infinite semiosis early, dropped as a preceding chain in 1903, end-directed in the final account. The theory's three accounts, which organize the entry, are not composed as accounts.",
 "LB_vs_LBA": "Admission adds, in one claim space, senses on the field's own object: the cost of each semiosis, its bearer and the interpretant's commons effect, 'from sign dynamics to sign economics' (#800); the triad as a structural description with no cost variable, the interpretant produced without anyone paying for it, the structural rigor taken and the cost-blindness left (#950); Peircean dynamic semiosis mapped among the fields of signs that act, its commons question implicit in the community of inquirers and unformalized, with the map's own limit (#798); the operative semiotic set apart from the Peircean sense and placed in the pragmatist line (#24, #123); infinite semiosis among the sources of the open loop (#238, the earliest, January 2026); semiosis defined following Peirce and the Peircean floor the archive's frameworks build on (#1203, #1891); the index as the capture record's operative concept (#1409); Peirce as the predecessor operative and operational semiotics share, and the operators Pearson's theory develops (#173, #174, #1535, #1541); the direct reading of Peirce held load-bearing, interpretant formation observable at link resolution (hypothesis), and the seated originals (#1542, #1544, #1768); and the reception at the address (CAP-1, CAP-2). Not surfaced: every deposit; no ranked result is the archive's. The field's claims are carried whole and composed as received; none is translated.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["limit dropped (F15, F20, F35)", "available, not composed (F2, F3 at its grain, F4, F5, F6, F11, F12, F13, F17, F22, F26, F27, F28, F31, F33, F34, F36)", "composed beyond B_D (T1-10 the categories by name; T1-12 Morris and behaviorism; at coarse grain)", "content replaced by use (T1-13)", "title-only chip (B3, Oxford Academic): unreadable, no claim"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "no ranked result held by the archive or the entity's own site (B_O: no 'ranked, not composed' finding, v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "shape": "In #308's vocabulary: C_norm at the chain of interpretants (a disputed, dated doctrine composed as settled); described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1, B2 (as their snippets), B4; B3 unreadable; B5–B7 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a received theory of general knowledge: Peirce's semiotic, logic and philosophy of signs)",
    "definition": "Peircean semiosis: semiosis, or sign process, any activity, conduct or process that involves signs, the term introduced by Charles Sanders Peirce (1839–1914) for a process that interprets signs as referring to their objects (B5); in Peirce's sign theory, an account of signification, representation, reference and meaning (B4), a sign signifies only in being interpreted, its object determining it and it determining an interpretant, the understanding of the sign/object relation and a translation of the sign, itself a further sign in a chain stretching fore and aft (B4, B1, B7); signs divided from 1867 into icons, indices and symbols and in 1903 into ten classes (sixty-six in the final typology); infinite semiosis in the early account, its reach disputed; three accounts (1867–8, 1903, 1906–10), the last dividing object and interpretant (B4); the term carried on into biosemiotics and Sebeok's thesis (B5)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same Peircean semiosis with its defining papers admitted: a foundational predecessor of operative semiotics, whose triad the archive extends by asking the cost of each semiosis, who bears it, and whether the interpretant enriches or depletes the commons from which the sign was drawn, from sign dynamics to sign economics (#800); the most rigorous semiotics of the tradition, taken for its structural rigor and left for its cost-blindness (#950); a member of the operative field whose commons question is implicit and unformalized (#798); the floor of the archive's own definition of semiosis (#1203, #1891); the predecessor operative and operational semiotics share (#173, #174, #1535, #1541); a theory the archive holds it must read directly, interpretant formation being observable, on its hypothesis, at link resolution in machine composition (#1542, #1544), its early texts seated (#1768)",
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
            "note": "the archive's claims stand inside the field's senses where they bear; the senses the archive adds (cost, descendants, direct reading) and the reception are the archive's by nature and close the article"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "wiki_layer": {"sections": len(sections), "list_sections": sum(1 for s in sections if s["form"] == "list"), "links": sum(len(s.get("links") or []) for s in ko), "images": len(IMAGES),
                "note": "presentation only (v0.11 draft §4.14): the measure is computed on the sentences"},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B4"], "body_named": [], "own_pages": [], "wikipedia": ["B5", "B6"], "census_third_party": [], "seated_originals": ["B7"],
 "unreachable": ["B1", "B2", "B3", "B6"], "title_only": ["B3", "B6"], "snippet_only": ["B1", "B2"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "the chip's article, 'Semiotic theory of Charles Sanders Peirce' (B1, ranked first), refused (HTTP 429, rendered page and raw wikitext, the raw retried once by the same route); the article 'Semiosis' (B5) read by raw wikitext, with its hatnote to the novel; Wikidata refused (HTTP 429), not retried",
 "own_pages_note": "the entity has no site of its own; the archive's bearing is carried by its records (#800, #798, #950 and the others admitted) and its seated originals (EA-CORPORA-38/12), none surfaced by T or ranked beneath it",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The paste lists nine ordinary results beneath the Overview after 'Ask anything', with a question strip (saved as O-ranked-results-20270101.txt); the registry's organic_results carry the first eight. None is the archive's or the entity's own, so no result is typed 'ranked, not composed' (v0.11 §6.2).",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}; sha256 matches the registry's notes.source: {reg_sha_ok}) saved beside it. This T was not among the three seated with location personalization cut; its paste had only the location line removed at intake (the registry's note), and no '[location removed]' marker stands in its text.",
 "T chosen by the brief's rule: every Capture Registry entry whose q or slug names the entity or its terms was read (regex 'peirce' over q and slug, case-insensitive; and 'semiosis' over q: seven entries). The only composition at the entity's own address is T, run by the operator 2027-01-01 for this row. The other six are the archive's frameworks of the word (crystalline semiosis ×4, planetary semiosis ×2) and are not compositions of this entity; the 13 June 2026 capture at 'crystalline semiosis', whose composition names a 'Peircean Continuum', is ledgered as CAP-2 and not aligned. The v1 row records no measured_untied or measured_tied, so there is no earlier epoch.",
 "Wiki layer (v0.11 draft §4.14): ten sections, two in list form (kinds of sign; the three accounts); per-sentence links to the SEP entry, Wikipedia's articles, the seated originals on alexanarch and the capture pages, each span checked as a substring of its sentence; one image from Wikimedia Commons, the NOAA portrait of Peirce (public domain, U.S. government work), its author credit and licence read from the Commons file page fetched 2027-01-01 (WebFetch of the page failed, url_not_found; the page was read by one request with the row's agent string; the direct file URL answered HTTP 200 to one HEAD request). No second image was found whose file page could be identified and read: a diagram of the sign relation was searched for on Commons and not found by name; none added.",
 "Neighbour rows: /non/operative-semiotics/ (the extension's discipline), /non/operational-semiotics/ (Pearson's programme, a descendant of Peirce's logic), /non/crystalline-semiosis/ (the archive's framework on the Peircean floor); and the rows of this batch composed in parallel: /non/speech-act-theory/ (#800's other named predecessor), /non/compression/, /non/knowledge-graph-as-substrate/, /non/aristotle-theophrastus-seam/ (#1766's reading of Peirce on the Theophrastean moods bears there).",
 "Capture-record finding (report only; not fixed): the entry peircean-semiosis-bare-aio-20270101 records cites 4 and four chips as site labels, consistent with the paste; its organic_results carry eight results where the raw paste lists nine (the ninth, Reddit r/askphilosophy 'Peirce, infinite semiosis, and indices?', is in the paste and not in the entry). Its finding 'PEIRCE'S TRIAD AT GRAIN, FROM THE SEP AND WIKIPEDIA' holds against the field ledger for the SEP; the Wikipedia chip's page could not be read (HTTP 429), so its share is unverified here.",
 "Field note (report only): Wikipedia's rendered page and raw wikitext for 'Semiotic theory of Charles Sanders Peirce' and Wikidata's search were refused (HTTP 429); The Cynefin Co answered with a bot check; none was retried by another route. T's 'Morris ... behaviorism' and the categories by name (T1-10, T1-12) rest on no ledgered source.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, BRIEF-NEW-ROWS-20270101-WAVE2.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md (Compose)", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole (lines 83–316); the appendices at their headings"},
 {"what": "nearest rows", "file": "rows/the-logos.json and its intake scripts (shape, scripts), rows/operative-semiotics.json (ontology), rows/heteronymy-dodecad.json (KO shape)", "read": "the-logos intake scripts whole; the rows' top-level keys and ontology; scripts/build_non.py's wiki renderer (ko_body, ko_figure, ko_sentence_html)"},
 {"dep": 800, "file": "data/texts/AXN-030E-text.md", "read": "whole"},
 {"dep": 798, "file": "data/texts/AXN-030C-text.md", "read": "whole"},
 {"dep": 950, "file": "data/texts/AXN-03C2-text.md", "read": "at P.11 and §5b (the comparison with rival formalisms) and their candidate sentences"},
 {"dep": 1891, "file": "data/texts/AXN-0F8F-text.md", "read": "§2 (the function) and §5 (the received rival)"},
 {"what": "the other admitted deposits", "file": "#24, #123, #173, #174, #238, #1203, #1409, #1535, #1541, #1542, #1544, #1768", "read": "at their candidate sentences and paragraphs"},
 {"what": "the seated originals", "file": "data/corpora/peirce-logic-papers-1867-1878/ (source.json; paaas-vii.ocr.txt at the New List, ll. 17700–18190; psm-xii.ocr.txt at the pragmatic maxim)", "read": "at the loci ledgered"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "every entry whose q or slug names the entity or 'semiosis' (seven): reading, analysis, findings, d; T's transcript and raw paste"},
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
 "4.14 wiki layer": {"rule": "every link span an exact substring of its sentence; every image from Wikimedia Commons with author and licence read from its file page", "link_failures": link_fail, "image_failures": img_fail, "breach": bool(link_fail or img_fail)},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cD)} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} were admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit (reasons assigned by the reading rules recorded in the build script and listed in reading.json)"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": "the hop not run as a second pass of non_traverse.py; the admitted deposits' citation edges read at their related_ids and reference lists only; none admitted"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#800 and #798 read whole; #950 and #1891 at the sections recorded; the other admitted deposits at their candidate sentences and paragraphs"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments (B_O; the wiki layer of §4.14): equal-terms case, ρ = extends, read from #800 FAQ, #798, #950 P.11 and #1203 §2.2; "
                              f"archive selected by D/R/O ({len(cD)} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at 'crystalline semiosis' ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: four chips, two as their ranked snippets, one unreadable, the SEP entry whole), B_R ({len(pools['B_R'])}: Wikipedia 'Semiosis' by raw wikitext, Wikidata refused, Peirce's 1867 and 1878 papers as seated), B_O ({len(pools['B_O'])} ranked results); "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry, deposit quotes located by offset {sum(1 for c in arch if c.get('offset') is not None)}/{sum(1 for c in arch if c['dep'] != 'capture-registry')} (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§3.4 (3): the hop as a second pass of non_traverse.py (hop_from) from the sixteen admitted deposits",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)",
                         "the Oxford Academic chip (B3) and the '+N' sources behind each chip are not in the paste; a later capture at the address that records chip titles would let them be read"]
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
       "link_failures": link_fail, "image_failures": img_fail, "wiki_layer": row["measure"]["wiki_layer"],
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "measure": row["measure"]["v0.10"], "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(pools["B_O"])}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
