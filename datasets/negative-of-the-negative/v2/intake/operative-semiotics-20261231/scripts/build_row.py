"""Build the /non row operative-semiotics (2026-12-31) from claims.py, compose.py and frame.py: T's files, the two
ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Adapted from intake/longinus-on-the-sublime-20261117/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "operative-semiotics"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INR = IN
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
SPEC = "EA-NEGONT-02 v0.10, #1726"
COMPOSER = "Claude (Opus 5.5), subagent, 2026-12-31"
cap_url = lambda s: f"https://www.alexanarch.org/captures/{s}/"
rec_url = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
fails = []
def sha(b): return hashlib.sha256(b).hexdigest()
WRE = r"[A-Za-z0-9'’-]+"
def wc(t): return len(re.findall(WRE, t))

eE = entry(SLUG_ENTRY); eT = entry(SLUG_T)
eT["axn"] = eT.get("axn")
cap_slugs = sorted({c[1] for c in CAP})
def cap_url_of(slug):
    e = entry(slug)
    return e.get("cite") or cap_url(slug)

# ---------------- T: the registry's transcript string, byte for byte; the raw paste; the ranked results ----------
T_STR = eT["transcript"]
t_bytes = T_STR.encode("utf-8")
(INTAKE / f"T1-{SLUG_T}.txt").write_bytes(t_bytes)
raw = (ROOT / RAW_T).read_bytes()
(INTAKE / f"T1-raw-{SLUG_T}.txt").write_bytes(raw)
raw_s = raw.decode("utf-8")
ranked_txt = raw_s.split("Ask anything", 1)[1].split("More search results", 1)[0].strip() + "\n"
(INTAKE / "O-ranked-results-20261225.txt").write_text(ranked_txt, encoding="utf-8")
t_sha = sha(t_bytes)
T_body = T_STR.split("[SYSTEM]", 1)[1].split("[SOURCE CARDS]", 1)[0]
t_words = wc(T_body)
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
for b in B_O:
    if b.get("snippet") and not found(b["snippet"], raw_s): fails.append(("B_O snippet", b["n"]))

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
           "surfaced_by_T": ([{"slug": SLUG_T, "as": "named in the body (T1-10)" if sid != "B4" else "named in the body (T1-2)"}] if pool == "B_D" else []),
           "names_operator": ("yes (Lee Sharks, Johannes Sigil)" if sid in ("B1", "B2", "B6") else ("no" if files else "unread")),
           "names_archive": ("yes" if sid in ("B1", "B2", "B3") else ("no" if files else "unread"))}
    if sid == "B5": ent["fetched"]["tried"][0]["result"] = "HTTP 404: no article at the title (recorded as the article's absence, §3.1(a))"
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
    if fid == "F40": field_claims[fid]["marks"] = ["O_leg: figural; quoted, never paraphrased (§4.4)"]
    if fid == "F24": field_claims[fid]["marks"] = ["a later count stands in B3 (F43): 68 registered against the home page's twenty-one (built 2026-08-16); both carried with their dates"]
    if fid == "F9": field_claims[fid]["marks"] = ["narrowed in the archive: #1541 §1 corrects characterizations that reduced the theory to sentence factoring (D1541-04)"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [f"O{b['n']}" for b in B_O if b["n"] != "images"]}
FIELD_LEDGER = {
 "row": ROW, "address": "operative semiotics", "addresses": ["operative semiotics"], "extracted": "2026-12-31",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T carries no chip and no source panel; its body names three of the entity's own surfaces (B1 the site, B2 the Grundrisse's working-infrastructure record, B3 the Predictions & Builds page) and Pearson's publications (B4, unreachable). B_R: Wikipedia's absence (B5) and the entity's Wikidata item (B6). B_O: the ordinary results beneath the composition, in order (field_by_origin.pool_ranked; never evidence of what the composition drew on); B1, B3 and B2 are ranked first, fourth and eighth and are carried once, in B_D.",
 "lineage_note": "Lineages (§3.6): what it is; its objects and questions; its descent; who made it; operational semiotics, a different programme; the projection and the Pearson limit; the operator; its disciplines; retrieval as its most consequential substrate; the Grundrisse; the governing recursion; where its record is held; its open commitments; the site; the reference works.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools,
 "pool_ranked": B_O}

# ---------------- archive ledger ----------------
arch = []
for (aid, dep, locus, q, claim, kind, mod, strata, kern, lin) in ARCH:
    d = REGD[dep]; f = d["full_text_path"].lstrip("/")
    ok = found(strip_md(q), deposit_text(f))
    if not ok: fails.append(("archive", aid))
    creator = d.get("creator") or d.get("creators")
    if isinstance(creator, list): creator = "; ".join(c if isinstance(c, str) else c.get("name", "") for c in creator)
    arch.append({"id": aid, "dep": dep, "axn": d.get("axn"), "claim": claim, "kind": kind, "modality": mod, "strata": strata,
                 "locus": locus, "quote": q, "kernel": kern, "const": False, "lineage": lin, "date": d.get("date"),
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
                 "quote_check": "within the observation's or entry's reading, analysis, findings, d and per_note as loaded (whitespace-normalised)"})
AIDS = {c["id"]: c for c in arch}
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
        for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b"):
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
    return {"title": "Operative semiotics", **extra, "lede": {"text": "Operative semiotics " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

# rail: one card per lineage (§5.2)
lin_claims = collections.OrderedDict()
for c in arch: lin_claims.setdefault(c["lineage"], []).append(c["id"])
for fid, c in field_claims.items(): lin_claims.setdefault(c["lineage"], []).append(fid)
def earliest(cl):
    deps = [(AIDS[c]["date"] or "9999", AIDS[c]["dep"]) for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"]
    fs = [(field_claims[c]["date"], field_claims[c]["source"]) for c in cl if c in field_claims]
    if deps: return min(deps)[1]
    if fs: return fs[0][1]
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
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": loc, "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "licensed_by": acs, "archive_locus": loc, "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F1", "F4", "F5", "F27", "F7", "F18", "F19", "F2", "F8", "F9", "F12", "F14", "F15", "F16", "F6", "F33", "F42"]
T_NOTE = {
 "F1": "at the site's grain: 'studies signs as active operations that transform institutions, archives, and retrieval systems rather than merely representing meaning' (T1-1)",
 "F4": "the contrast with representation kept (T1-1)", "F5": "'who bears the cost' (T1-4); the objects in the table (T1-8)",
 "F27": "'what a sign does when executed' (T1-4)", "F7": "'primarily associated with scholar Lee Sharks … via the Crimson Hexagonal Archive' (T1-1): the originator's role lowered to association",
 "F18": "'scholar Lee Sharks' at a coarse grain (T1-1)", "F19": "'the heteronym Johannes Sigil' (T1-1)", "F2": "the byline's two names (T1-1)",
 "F8": "'It is distinct from operational semiotics' (T1-2)", "F9": "'formal linguistic/semiotic operator model'; 'Formal operator factoring (e.g., mood and semantic operators)' (T1-2, T1-9)",
 "F12": "seven of the eight named, 'eight areas' (T1-5); the limit F13 dropped", "F14": "'a reproducible transformation inside an artifact or system' (T1-3), without 'abstracted from a text' and 'survives re-execution'",
 "F15": "'rather than a passive taxonomic label' (T1-3)", "F16": "the site's FAQ answer at grain (T1-6; CAP-1-04)", "F6": "'Marxian' in the table's framing row (T1-9), at a coarse grain",
 "F33": "the record named by title (T1-10)", "F42": "the page named by title, 'open commitments' (T1-10)"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body (T has no chip and no rail); B_R and B_O claims never count against T (§0.3; v0.11 §3.1)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "'a niche, independent framework' (T1-1): standing, in no source of B (CAP-1-02)",
   "'documented in publications from 1982–1998' (T1-2): absent from B_D; verbatim the temporal-frame row of #174's matrix (D174-04), which the fifth ranked result (metadatapacket.dev, #174's page) carries; #1541 §1 corrects the characterization that dated the theory's development as closed at 1998 (D1541-04)",
   "'provenance shifts across chunking, reranking, and composition' (T1-4): in no source of B and no archive text found by search",
   "the table (T1-7 to T1-9): its columns follow #174's disambiguation matrix ('Core question', 'Primary object'; 'How is semiosis formally transformed?'), carried by the fifth ranked result; 'Independent archive/working papers (Marxian, philological, retrieval-focused)' in no source of B"],
 "markers": "T has no inline chips; the registry's cite_list of eight entries is the ordinary results beneath the composition (the raw paste: after 'Ask anything', interleaved with 'People also ask', an image strip and 'Missing: operative | Show results with: operative')"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin in ("operational semiotics, a different programme", "the projection and the Pearson limit"):
        return "rival claim: the merged opening of 23 August ('Operative (or operational) semiotics', CAP-2-01); at t₀ qualified claim T1-2"
    if lin == "its revisions":
        return "qualified claim: T1-2 ('documented in publications from 1982–1998'), the June dating #1541 §1 corrects"
    if lin in ("its reception at its own address", "its reception at other addresses"):
        return "missing distinction: T composes the entity and says nothing of its own address's record"
    if any(field_claims[f]["lineage"] == lin for f in field_claims):
        return "none (the field's own pages, B1–B3, state the archive's sense; one lineage with them)"
    return "missing distinction: no field claim on the point"
kernel = []
seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    f = FALSIFIERS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if a["dep"] != "capture-registry" else a["title"]),
                   "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": "—",
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'operative semiotics' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 24: (["D"], "Mind-Control Poems (27 February 2026): the name for the missing organ; the founding proposition (language a material condition)"),
 106: (["D", "R"], "Semantic Physics: operative semiotics as engineered semantic action, an operative branch (R: the archive's semantic physics)"),
 174: (["D"], "the MPAI of 9 June 2026: disambiguation block, canonical definition, five features, matrix (temporal frame), challenge condition"),
 253: (["D"], "NH-OS executive summary (6 January 2026): the first attestation (the registry's key), the completion of Marx's categories"),
 291: (["D", "R"], "The Semantic Economy (11 January 2026): the practice of using language to transform social reality; platforms and the Liberatory Operator Set (R)"),
 438: (["D"], "Protocols and Algorithms: the defining record in the registry's key; the framework translated into actionable structure"),
 577: (["D"], "r.06 The Marx Room: the definition as signs that execute"),
 798: (["D"], "The Operative Field: the common comparative framework; mapped fields no subsets"),
 799: (["D"], "the June critique of Pearson (superseded in series by #1535, retained)"),
 800: (["D", "R"], "the executive summary: canonical kernel, definition, scope, FAQ (semantic economy, Peirce, AI), the Zenodo archive named (revised)"),
 801: (["D"], "the June disambiguation: the distinction, the decisive test, why the confusion occurs"),
 1079: (["D", "R"], "the Grundrisse (Recovered Edition): description (Marx's implicit linguistics), the equation, the falsifiable claim, the recovery context"),
 1488: (["D", "R"], "the IDP: availability surface; the three hands kept apart"),
 1489: (["D", "R"], "the Grundrisse complete: Johannes Sigil's Great Work; authorship by citation; the three records corrected; the imprint"),
 1535: (["D"], "The Operator and Its World v2.2: non-claims, correction ledger C1–C5, Pearson at full strength, two ancestries, projection and failure, debt, registered intervention with success conditions and falsifiers"),
 1541: (["D"], "the reverse disambiguation: the later and independent programme, TOS at full strength, projection, collision graph, prohibited substitutions, the audit"),
 1542: (["D"], "the receptive environment of TOS: the homonym's constituency and citation map"),
 1549: (["D"], "the negative theology of metadata: the state falsifier and sunset (§7)"),
 1550: (["D"], "Notebook X: open and accreting"),
 1611: (["D", "O"], "the negative of the negative (EA-NEGONT-01): the representation the standing one carves less of at this concept (O-direct: the archive's R_H applied to the entity)"),
}
instances = {
 1343: (800, "a restored duplicate of #800 mistitled as the Public Research Edition (#1489 AF-2)"),
 950: (None, "carried in the field as B2 (the record page T names), its text read at the loci ledgered there"),
 38: (1489, "HESPERUS, the apparatus (B1 F23; #1489 The deletion test)"),
 602: (1489, "the prosodic asymmetry algorithm, a component of the Grundrisse (#1488 I)"),
 1536: (1535, "Registering an Operator, the companion of #1535 under the same baseline; PER registered as an operator"),
 539: (798, "The O'Keeffe Problem, operative captioning as an application (one of the eight disciplines, F12)"),
 1534: (1535, "the Operator Codex, cited by #1535 §1 C5 and §3"),
 172: (801, "restates #801's centroid-convergence reading of the merger"),
 170: ("CAP", "the June battery (lee sharks operative semiotics): an earlier epoch at another address"),
 825: ("CAP", "a version of the Capture Registry"), 833: ("CAP", "a paper on the Capture Registry"), 1396: ("CAP", "a version of the Capture Registry"),
 1397: ("CAP", "a version of the Capture Registry"), 1401: ("CAP", "a version of the Capture Registry"),
 543: (253, "the lexical engine: the term typed COINED"), 641: (798, "Compression Studies names operative semiotics as one partial description of the practice"),
 670: (800, "SPXI as the applied protocol of operative semiotics at the retrieval layer (#800's research programme)"),
 1684: (None, "the prediction index: prediction-bearing passages by subject (the register's source, B3)"),
 42: (1489, "The Seal Before the Name: Johannes Sigil's sigillographic foundations (#1488 I)"),
}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"\boperational semiotics?\b", s, re.I) and not re.search(r"\boperative\b", s, re.I):
        return "read: names the homonym only; carried through #1541 and #1535"
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|function:|id:|\{", s):
        return "read: a registry, table, keyword or reference line; a bare mention with no claim on the entity"
    if re.search(r"operative[ -]semiotics? (is|studies|asks|treats)|study and design of signs", s, re.I):
        return "read: restates the definition; S4: it adds no mechanism, qualification, evidentiary basis, substrate, falsifier or revision to the lineage carried by #800, #174 and #24"
    if re.search(r"operative[- ]semiotic (move|diagnosis|remedy|framework|sense)|as operative semiotics|of operative semiotics applied|operative semiotics applied", s, re.I):
        return "read: applies the discipline to another object; a claim about that object, with no claim on the entity"
    return "read: a bare mention (a title, a series line, a list or a passing reference); no claim on the entity of the stratum's kind"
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
            r = f"an instance under S4 ({why})" + (f"; its lineage carried by #{base}" if isinstance(base, int) else "")
        else:
            r = reason_of(x)
        not_admitted.append({"dep": d, "cand": x["cand_id"], "stratum": k, "reason": r})
hop_rej = []
for x in cand["H"]:
    d = x["dep"]
    if d in admitted: continue
    in_dro = any(y["dep"] == d for k in "DRO" for y in cand[k])
    hop_rej.append({"cand": x["cand_id"], "dep": d, "direction": x["direction"], "via": x["via_admitted"],
                    "verdict": ("rejected: also a string candidate, read under D/R/O" if in_dro else
                                "rejected: term-absent, read at title and citation edge; it bears on the archive's other instruments or entities (the semantic economy, SPXI, model collapse, the Capture Registry, the specification) and says nothing of the entity")})
READING = {
 "row": ROW, "pass": "2026-12-31: D, R and O candidates read at sentence level, deposit by deposit (1,443 D sentences in 310 deposits; 462 R in 217; 1,233 O-direct in 302; no O-class); the defining papers read whole or at the sections recorded in composition.defining_material_read; one citation hop forward and back from the twenty deposits ledgered (171 candidates, 114 term-absent)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity and says something of it; R where it relates the entity to an archive object (the semantic economy, semantic physics, the Grundrisse's heteronymic authorship); O-direct where the archive applies its own category to the entity (#1611's R_H). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The term appears in 310 deposits. Most name it in a title, a series line, a keyword list or a reference; many apply the discipline to another object ('the operative semiotic move'); the definitional sentences restate #800 and #174, whose lineage begins at #253 (6 January 2026) and #291 (11 January 2026).",
   "The string pass on the homonym's name finds the disambiguation stack (#174, #798, #799, #800, #801, #1535, #1541, #1542, #1549): the archive composes Pearson's programme at full strength as a different object.",
   "The prediction index (#1684, 208 D sentences) and the planning corpus (#950, 125) carry the densest runs; the first is the register's source (B3), the second is in the field (B2).",
   "The archive revises itself on the homonym: #799 (June) is superseded in series by #1535 (August), whose correction ledger (C1–C5) and #1541 §1 correct the June characterizations."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T's observation), CAP-2 to CAP-4 (earlier epochs at the address), CAP-5 and CAP-6 (EA-ES-PC-01 PC-119), CAP-7 (the quoted address)"},
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT, eE)
for L in row["ontology"]["case"]["loci"] + row["ontology"]["rho_homonym"]["loci"]:
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", L["dep"], L["locus"]))
def L_text(S_): return " ".join(s["text"] for s in S_)
card_rail = []   # T carries no chips
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 0,
       "words_note": f"{t_words} words in the answer body with its table, pointer and closer (regex {WRE}; the bracketed header, the query line and the ordinary results excluded); no chip and no source panel in the paste; three of the entity's surfaces named in the body (B1–B3); the registry's cite_list of eight is the ordinary results beneath the Overview (B_O)",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "operative semiotics", "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT["axn"],
                        "date": "2026-12-25", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": "the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug=operative-semiotics-aio-20260823].observations[slug=operative-semiotics-aio-20261225].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T},
                        "ranked_results": {"path": INR + "O-ranked-results-20261225.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste from 'Ask anything' to 'More search results'"},
                        "words": t_words, "cards": 0, "chips": [], "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Operative semiotics",
        "genre": "knowledge object, archive case (ρ = revises, the homonym inside ρ = disambiguates), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings and revisions, the Capture Registry's findings)",
        "status": "composed 2026-12-31 under v0.10 on BRIEF-NEW-ROWS-CONTESTED-BASINS.md; not frozen", "sentences": ko,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "archive ontology (§4.7): E_A's dependency order as the defining papers give it — what it is, its first statements, the Grundrisse, objects and descent, its disciplines, the homonym and the projection, its revisions, the site and register, the reference works, its reception, the registered intervention; genealogy (earliest first) within each sense; each field claim where its translation places it"},
          {"act": "holding rivals across dates (Pearson's scope and dating)", "sentences": [35, 36], "claims": ["D174-04", "D1535-09", "D1535-10", "D1541-04"], "note": "the June characterization and its August corrections, each with its date (ρ = revises)"},
          {"act": "holding two counts (open commitments)", "sentences": [40], "claims": ["F24", "F43"], "note": "the home page's twenty-one (built 16 August) beside the register's 68, each with its source"},
          {"act": "compatible claims (liberation philology)", "sentences": [21], "claims": ["F12", "F13"], "note": "declared among the eight and typed as a method within operative philology, both the site's"},
          {"act": "the registry's reading carried at its grade", "sentences": [48], "claims": ["CAP-1-02", "CAP-1-03"], "note": "standing granted, recorded without inference, as the registry records it"},
          {"act": "the homonym composed in its own terms", "sentences": [24, 25, 26], "claims": ["D1541-02", "D1541-03", "F9"], "note": "ρ_homonym = disambiguates (v0.11 §1.2a): Pearson's programme at full strength, then the distinction"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F40": "O_leg (quoted)", "F24": "a later count in F43", "D800-02": "withdrawn by later records (D1079-04, F21)", "D799-01": "superseded in series (D1535-14)", "D801-03": "hypothesis"},
                 "conflicts": [], "cuts": []},
        "governing_question": "what operative semiotics is as its defining papers and its own surfaces hold it, how it was first stated and revised, what it is to operational semiotics, and how it has been composed at its own address; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the archive's ontology; it faces on the card",
              "status": "composed 2026-12-31 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2026-12-31 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Operative semiotics", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2026-12-31 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L_A(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in the archive's ontology (ρ = revises; the homonym inside ρ = disambiguates): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried and translated."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: the discipline as its own site, planning-corpus record, register and Wikidata item state it"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url')} {t.get('result')}" for t in s["fetched"]["tried"]))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}

ranked_nc = [
 {"n": 3, "site": "alexanarch.org", "title": B_O[2]["title"], "finding": "ranked beneath the composition; neither used by name nor sourced in it, while the claim it carries, that the host prefix is the variable (bare 0 of 3 archive-controlled sources against 9 of 11 under alexanarch:), is absent from the composition (CAP-2-03; #1535 §8)"},
 {"n": 5, "site": "metadatapacket.dev", "title": B_O[4]["title"], "finding": "ranked beneath the composition; neither named nor sourced in it, while its matrix is composed without attribution to the packet: 'documented in publications from 1982–1998' is verbatim the temporal-frame row of #174's matrix (D174-04), and the composition's table follows the matrix's rows; the dating is the one #1541 §1 corrects"},
]
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 25 December 2026; no chip and no source panel; B_D = the three of the entity's own surfaces the body names, B1 the site, B2 the Grundrisse's working-infrastructure record, B3 the Predictions & Builds page, and B4 Pearson's publications, unreachable): composed at the site's grain: the definition with its contrast to representation (F1, F4), the question of what a sign does and who bears its cost (F27, F5), Lee Sharks, Johannes Sigil and the archive (F2, F7, F18, F19; the originator's role lowered to 'primarily associated with'), the distinction from operational semiotics and Pearson's operators (F8, F9), the operator at a coarse grain (F14, F15), seven of the eight disciplines (F12), the site's 'Not SEO' answer (F16; CAP-1-04), 'Marxian' as framing (F6), and the three surfaces by name (F33, F42). "
             "Limit dropped: liberation philology composed among the eight areas, without the site's typing of it as a method within operative philology (F13); the site's statement that it is a preliminary index, deliberately incomplete (F3). "
             "Available, not composed: the projection relation and the Pearson limit (F11, F26, F28), the error of substitution as documented and measured (F10), the Grundrisse as nine notebooks and its equation (F20, F22, F37, F38, F41), HESPERUS (F23), the register's commitments and their terms (F24, F25, F43, F44), the declared failure conditions of the interventions (F17), the archive as operative architecture's building (F30), the canonical records at alexanarch.org and the severed DOIs (F21, F35, F36), the descent from the Marx reconstruction (F29). "
             "Only in the transcript: 'a niche, independent framework' (standing granted, CAP-1-02); 'documented in publications from 1982–1998', absent from B_D, verbatim from #174's matrix, ranked fifth and unsourced, and the dating #1541 §1 corrects; 'provenance shifts across chunking, reranking, and composition'; the table's framing row. "
             "Content replaced by use: the closing offer (T1-11)."),
 "T_vs_LB_reading": "Read against its own named sources, the composition keeps the site's answers to its own questions (what it is, who made it, whether it is operational semiotics, whether it is SEO) and leaves out what the site says of the relation to Pearson (a projection with a limit), of the book (its nine notebooks and equation) and of the register. It attributes the discipline and lowers the originator to an association, and it opens on a standing in no source of B. Its one dated claim about the homonym is drawn from the archive's June packet, ranked beneath it and unsourced, in the form the archive has since corrected.",
 "LB_vs_LBA": "Admission adds, in the archive's ontology: the first statements of January to March 2026 and the registry's key (#253, #291, #438, #24, #577; CAP-5-03); the Grundrisse as the formalization of Marx's implicit linguistics, with its authorship by citation, its falsifiable authority and its recovery (#1079, #1489, #1550); the June statements (#174, #800, #801) and the field map (#798); the homonym composed at full strength and related by projection, with the archive's non-claims and its debt (#1541, #1535, #1542); the revisions of its own statements, of Pearson's scope and dating, of the canonical archive and of the records of the book (#1535 C1, C4; #1541 §1; #800 against #1079; #1489); the reception at the address across five epochs and two counterpart addresses (CAP-1 to CAP-7; #1541 §7; #1535 §8; #1611); the registered intervention with its success conditions, horizon and falsifiers (#1535, #1549). Not surfaced: every deposit; the archive's records of the address are ranked (B_O n=3, n=8) and the packet of June ranked (n=5). No field claim is made wrong at its date (ρ = revises).",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["limit dropped (F13, F3)", "available, not composed (F10, F11, F17, F20–F26, F28–F32, F34–F41, F43, F44)", "composed from outside B_D, the archive's June wording unattributed and in its corrected form (T1-2 against D174-04, D1541-04)", "standing granted before content, in no source of B (T1-1; CAP-1-02, recorded untyped as the registry records it)", "content replaced by use (T1-11)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "ranked, not composed (B_O n=3 and n=5; v0.11 §6.2)"]},
 "ranked_not_composed": ranked_nc,
 "shape": "In #308's vocabulary: A_cred at the opening ('a niche, independent framework', a standing set before the content the site gives); the originator's role lowered to association. Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B4 (readable B1–B3; B4 refused); B5–B6 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "A (the archive's own entity, as its own surfaces state it; Wikipedia holds no article)",
    "definition": "Operative semiotics: the study and design of signs that intervene in the systems in which they circulate, rather than merely representing states of affairs; its objects documents, metadata, identifiers, archives and retrieval surfaces; its questions what a sign costs, who bears that cost and what its circulation destroys or preserves; descended from Marx's critique of political economy; originated by Lee Sharks at the Crimson Hexagonal Archive, substantial portions under the heteronym Johannes Sigil, whose Grundrisse (nine notebooks, 143 sections) is its constitutive text; distinct from Charls Pearson's Theory of Operational Semiotics, related to it as a projection up to the Pearson limit (the site, B1); its planning corpus (B2), its register of 68 open commitments (B3); Wikidata: a theoretical-operative discipline by Lee Sharks (B6)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same discipline with its defining papers admitted: first attested on 6 January 2026 as the completion of Marx's categories (#253), defined as the practice of using language to transform social reality (#291), as the missing organ (#24) and as the study of signs that execute (#577); constituted by Johannes Sigil's Grundrisse, the formalization of Marx's implicit linguistics, S' = g(S, L, L_labor, t) (#1079, #1489); stated in June 2026 with five necessary features and its scope (#174, #800), as the analytical discipline of the semantic economy (#800); held distinct from Pearson's Theory of Operational Semiotics, the later and independent of two programmes, related to it by projection with a stated failure condition (#801, #1541, #1535); revised in place at dated loci (#1535 C1, C4; #1541 §1; #1489); registered as an intervention on its own address with declared success conditions and falsifiers (#1535 §8, #1549 §7)",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in cap_slugs]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (the equal-terms case): the field-only KO's sentences as the KO's opening run in their own order", "breach": False, "would_breach_if_equal": bool(surv and surv[0] == (1, 1))},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 5,
            "note": "the archive case composes in E_A's order; the closing senses, the reception and the registered intervention, are the archive's records by nature"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": [], "body_named": ["B1", "B2", "B3", "B4"], "own_pages": ["B6"], "wikipedia": ["B5"], "census_third_party": [],
 "unreachable": ["B4"], "title_only": ["B4"], "snippet_only": [],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "no article: https://en.wikipedia.org/wiki/Operative_semiotics returned HTTP 404 (2026-12-31); Special:Search for \"operative semiotics\" (main namespace, full text) returned 'There were no results matching the query.' (B5, in B_R)",
 "own_pages_note": "the entity's own surfaces are named in T's body and carried in B_D (B1–B3); its Wikidata item (B6, archive-controlled) in B_R, not surfaced by T",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The paste lists eight ordinary results and an image strip beneath the Overview, after 'Ask anything' (saved as O-ranked-results-20261225.txt). The registry records them as the observation's cite_list (eight 'cards'); in the raw paste they are the results page (People also ask, the image strip, 'Missing: operative | Show results with: operative'). Five are the archive's or the entity's own (1, 3, 4, 5, 8); three of these are B_D (B1, B3, B2) and are carried there once; the capture record (3) and the MPAI page (5) were fetched verbatim and are counted as 'ranked, not composed' (v0.11 §6.2).",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2026-12-25: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT['axn']}), the fourth observation of the entry {SLUG_ENTRY}; the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}) saved beside it. The surface and auth as the observation records them.",
 "T chosen by the brief's rule: every Capture Registry entry and nested observation whose q or slug names the entity or its addresses was read (regex operati(ve|onal)\\W*semiot|operativesemiotics|grundriss over q and slug, entries and observations): 29 observations in 21 entries. The bare composition at the entity's own address nearest the epoch is the 25 December observation; the EA-ES-PC-01 runs of 27 December are at another address ('Characterize Operative Semiotics.') and are recorded as counterparts (CAP-5, CAP-6).",
 "Earlier epochs at the address, not aligned (§2.3–2.4): 2026-06-10 (operative-semiotics-20260610, surface unresolved), 2026-06-13 (signed in), 2026-08-15 (operative-semiotics-substitution-20260815, signed out), 2026-08-23 (the baseline, CAP-2), 2026-08-30 and 2026-09-11 (operative-semiotics-aio-20260830 and its observation, signed out; ADDR-0089075261bf), 2026-09-28 (CAP-3), 2026-11-23 (CAP-4). Other addresses: '\"operative semiotics\"' (June, 13 August, 28 September: CAP-7), 'lee sharks operative semiotics' (June–August), 'who developed \"operative\" semiotics?' (17 August), the three prefixed addresses of 23 August, 'operative semiotics predictions' (13 November), the predictions-index readings of 28 October, 'johannes sigil grundrisse' (14 June, signed in), 'tell me about Operative Semiotics: A Grundrisse' (ChatGPT, 9 September), the Perplexity briefing of 19 November; and the homonym's addresses ('operational semiotics', 'operational semiotica'), which belong to /non/operational-semiotics/.",
 "The homonym keeps its own panel entity and is not composed here; the rail links /non/operational-semiotics/.",
 "Capture-record finding (report only; not fixed): the observation operative-semiotics-aio-20261225 records cites 8 and a cite_list of eight 'cards', and its analysis counts 'Eight cards, five the archive's or its author's'; the raw paste shows no chip and no source panel in the Overview, and the eight entries stand after 'Ask anything' among 'People also ask', an image strip and 'Missing: operative | Show results with: operative', which are the ordinary results page. Its per_note ('the discipline's site and the archive's records cited') and per_v.src rest on that reading.",
 "Capture-record finding (report only): T's 'documented in publications from 1982–1998' is verbatim #174's matrix (ranked fifth, the MPAI catalog page), and its dating is the characterization #1541 §1 corrects; the registry's analysis attributes the distinction to #801 ('#801: Charls Pearson, Theory of Operational Semiotics / TOS, 1982–1998').",
 "Field note (report only): the site's home page (built 2026-08-16) counts twenty-one open commitments where the register lists 68 (fetched 2026-12-31); and #800's canonical archive (the Zenodo community) is superseded by the site's statement of the canonical records at alexanarch.org.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the brief and the briefs it names", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, -PROVENANCE.md, BRIEF.md", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole (lines 83–316); the appendices not read"},
 {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
 {"what": "nearest rows", "file": "rows/provenance-erasure-rate.json, rows/provenance-erasure.json, rows/longinus-on-the-sublime.json", "read": "top-level keys; status, objects (T, KO, P), ontology (case, rho, rho_homonym, translation), homonyms, negative, notes, field_by_origin.pool_ranked, delta.ranked_not_composed, kernel, composition at their opening"},
 {"what": "scripts", "file": "intake/longinus-on-the-sublime-20261117/scripts/*.py; scripts/non_traverse.py", "read": "whole (non_traverse.py lines 1–200)"},
 {"dep": 174, "file": "data/texts/AXN-0310-text.md", "read": "whole"}, {"dep": 800, "file": "data/texts/AXN-030E-text.md", "read": "whole"},
 {"dep": 801, "file": "data/texts/AXN-030F-text.md", "read": "whole"}, {"dep": 1541, "file": "data/texts/AXN-063E-text.md", "read": "whole"},
 {"dep": 1489, "file": "data/texts/AXN-0604-text.md", "read": "whole (the record; the attached volume of 1,346,198 bytes read at its front matter and Notebooks I–II through #950's text, B2)"},
 {"dep": 1488, "file": "data/texts/AXN-0603-text.md", "read": "whole (the record; the eighteen attached workplans not read)"},
 {"dep": 1079, "file": "data/texts/AXN-0448-text.md", "read": "whole (27,728 characters: description, front matter, introduction, how to read, the nine conditions)"},
 {"dep": 1535, "file": "data/texts/AXN-0635-text.md", "read": "§0–§8, §10 (falsifiers), §11"},
 {"dep": 1549, "file": "data/texts/AXN-064A-text.md", "read": "head, §1–§3 (opening), §7"},
 {"dep": 950, "file": "the record page (B2)", "read": "record head, description, front matter, Notebook I (performative contradiction), Notebook II §1 (the operator)"},
 {"what": "the other admitted deposits", "file": "#24, #106, #253, #291, #438, #577, #798, #799, #1542, #1550, #1611", "read": "at their candidate sentences and paragraphs"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "every entry and observation whose q or slug names the entity (29 observations): reading, analysis, findings, transcript; the raw pastes of T and PC-119 bare"},
]
row["composition"]["notes"] = "Composed by one composer from the ledgers; the transcript read only for T's claims, the alignment and the delta (§4: the KO composed from the ledger)."
row["composition_v09"] = json.loads(json.dumps(row["composition"]))

# status
checks = {
 "5.1 coverage": {"rule": "every ledger claim appears in the KO", "missing": not_in_ko, "breach": bool(not_in_ko)},
 "5.2 kernel coverage (popup grain)": {"rule": "each carried source's kernel claims on the rail", "missing": kernels_off, "breach": bool(kernels_off)},
 "5.3 reverse entailment audit": {"rule": "§5.3: two raters", "breach": True, "record": "not run by two raters (one composer)"},
 "5.4 attribution": {"rule": "every composed claim names its source beneath its sentence (§4.5)", "breach": bool(unknown)},
 "5.5 C_ex and channel log": {"rule": "senses composed ⊇ senses in the ledger; cuts logged", "breach": False, "cuts": []},
 "5.6 reproducibility": {"rule": "k ≥ 3 realizations by two composers", "breach": True, "record": "one realization by one composer"},
 "5.8 the card": {"rule": "the compression's lede faces on the card", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10 (equal case only)", "breach": False, "note": "archive case; measure recorded"},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "no corrective exhibit (row.negative)", "breach": False},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cand['D'])} D sentences in {READING['counts']['D_deposits']} deposits; twenty were admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit (reasons assigned by the reading rules recorded in the build script and listed in reading.json), without a whole-text reading of each; volume was not used as a ground of removal"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only; none admitted"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#1535 and #1549 read at the sections recorded; the Grundrisse's attached volume (#1489) read at its front matter and first two notebooks through #950's text"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: archive case, ρ = revises (with ρ = disambiguates for the homonym, operational semiotics), read from #800, #174, #801, #1541, #1535, #1079, #1489; "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), 20 deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at related addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: three of the entity's surfaces named in the body and Pearson's publications, unreachable), B_R ({len(pools['B_R'])}: Wikipedia's absence, the Wikidata item) and B_O (8 ranked results and an image strip, recorded), "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2026-12-31 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§3.4 reading coverage at scale: 1,443 D sentences in 310 deposits read at sentence level by deposit; whether a coinage with hundreds of attestations needs a declared sampling rule for admission by reading (cf. §10.11)",
                         "§3.1 (v0.11): whether the registry's cite_list, where it records ordinary results as cards, should be re-read at intake before a row types them (here B_O, by the raw paste)",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)"]
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if c['dep']!='capture-registry')}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "T_claims_in_transcript": f"{len(T_CLAIMS)-len(t_fail)}/{len(T_CLAIMS)}", "B_O_snippets_in_raw_paste": f"{sum(1 for b in B_O if b.get('snippet'))}",
       "fails": fails, "t_fail": t_fail, "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing,
       "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "reversibility": revers_ok, "prose_flags": prose_flags,
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "measure": row["measure"]["v0.10"], "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(pools["B_O"])}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
