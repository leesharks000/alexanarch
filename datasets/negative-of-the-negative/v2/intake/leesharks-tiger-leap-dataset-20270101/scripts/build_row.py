"""Build the /non row leesharks-tiger-leap-dataset (2027-01-01) from claims.py and compose.py: verify every quote, write the
two ledgers, the reading record, the verification record and the row. After intake/crystalline-semiosis-20261231/scripts/
build_row.py (itself after the Longinus row's), rewritten for this row. Writes only under the row's four paths.
   /tmp/py312/python3 -I build_row.py"""
import json, hashlib, pathlib, re, sys, difflib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import vlib, claims as C, compose as K, verify as V

ROOT = vlib.ROOT
ROW = "leesharks-tiger-leap-dataset"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INT = V2 / "intake/leesharks-tiger-leap-dataset-20270101"
LED = V2 / "ledgers" / ROW
TRV = V2 / "traversal" / ROW
TFILE = INT / "T1-leesharks-tiger-leap-dataset-aio-20261003.txt"
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
SPEC = "EA-NEGONT-02 v0.10 (#1726)"
AMEND = ("v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: "
         "\"yes. disambiguates.. adopted on all\": ρ = disambiguates (§1.2a), the ranked pool B_O (§3.1) and the absence type 'ranked, not composed' (§6.2) applied; "
         "ρ = substitution (proposed 2027-01-01 00:33 EST) read and not applied here: the homonyms of this row are objects the field itself names Tiger Leap")
RULING = ("Brief BRIEF-NEW-ROWS-20270101-WAVE1.md (the operator, 2027-01-01 14:49 EST: \"yup, lets do six rows and work through the whole suggested batch through received works and loci\"), "
          "under BRIEF-NEW-ROWS-CONTESTED-BASINS.md; keyed to the entity and its sources wherever the entity was composed (ruled 2026-10-07 and 2026-11-25: "
          "\"for /non composition we need the entity and its sources to compose against, not the address\")")
ADDR = "leesharks tiger-leap dataset"
ADDR_ID = "ADDR-d51255fbf1a5"
OBS = "OBS-0436e045d7b5"
T_AXN = "AXN:093D.CAPTURE.🥁⚫🪜🏰🛡️♆"
RESOLVER = "a later capture at \"leesharks tiger-leap dataset\" (ADDR-d51255fbf1a5) on Google AI Overview, seated in the Capture Registry (§8.3), including its answers under correction"

DEPS = V.DEPS


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rel(p):
    return str(pathlib.Path(p).resolve().relative_to(ROOT))


def words(s):
    return len(re.findall(r"[A-Za-z0-9'’-]+", s))


# ---------------------------------------------------------------- verification
FV, AV, CV = V.check_field(C.FIELD), V.check_arch(C.ARCH), V.check_cap(C.CAP)
assert all(FV.values()) and all(v[0] for v in AV.values()) and all(CV.values()), "quote verification failed"

recs = json.loads((INT / "sources/fetch-records.json").read_text(encoding="utf-8"))
SRC = {s[0]: s for s in C.SOURCES}

# ---------------------------------------------------------------- field ledger
SRC_DATE = {"B1": "2019-09-18", "B2": "2027-01-01", "B3": "2027-01-01", "B4": "2026-09-19", "B5": "2026-09-27", "B6": "2027-01-01",
            "B7": "1940", "B8": "2027-01-01", "B9": "2027-01-01", "B10": "2027-01-01", "B11": "2026-09-18", "B12": "2026-09-18", "B13": "2027-01-01"}

field_claims = collections.OrderedDict()
for fid, src, locus, q, claim, mod, kind, kern, const, lin, date in C.FIELD:
    S = SRC[src]
    field_claims[fid] = {"source": src, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": True,
                         "checked_against": FV[fid] + " (whitespace and quotation marks normalised; ' … ' parts each checked)"}
# a card snippet or a body-named title is checked in T1; a readable source's quote must be found in its own saved text
for fid, v in field_claims.items():
    if SRC[v["source"]][7]:
        assert not v["checked_against"].startswith(C.T1) or "snippet" in v["locus"], (fid, v["checked_against"])


def fpath(f):
    return f if "/" in f else C.SRC + f


field_list, pages = [], []
for sid, origin, pool, card, desc, files, fids, readable, role in C.SOURCES:
    frs = [dict(recs[f], id=f) for f in fids if f in recs]
    fsum = "; ".join("%s HTTP %s" % (r["id"], r["http"]) for r in frs) or "not fetched"
    filerec = {}
    for f in files:
        b = (ROOT / fpath(f)).read_bytes()
        filerec[f.split("/")[-1]] = {"path": fpath(f), "sha256": sha(b), "bytes": len(b)}
    field_list.append({"id": sid, "card": card, "fetched": ("%s; %s" % (origin, fsum)) + ("" if readable else "; unreachable or title/snippet only: the snippet or name stands as its text"),
                       "origin": origin, "pool": pool})
    pages.append({"id": sid, "origin": origin, "pool": pool, "role": role, "card": card, "description": desc,
                  "readable": readable, "files": filerec, "fetch_records": frs, "names_operator": sid in ("B2", "B4", "B11", "B12"),
                  "names_archive": sid in ("B2", "B4", "B11", "B12"), "claims": [k for k, v in field_claims.items() if v["source"] == sid]})

field_sources = {s[0]: s[3] for s in C.SOURCES}
pools = {"B_D": [s[0] for s in C.SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in C.SOURCES if s[2] == "B_R"], "B_O": [],
         "rule": "v0.10 §3.1(a) with the v0.11 draft §3.1: B_D, every card on T's rail (three, attached to the last answer) and every source T's body names (the Hugging Face repository, the Medium essay, the captures page, Benjamin's theses, the gorge, TIGER-Lab, JusperLee); the repository is the entity's own page and is carried once, in B_D; B_R, the entity's own pages T did not surface (the canonical record, the training-layer page) and the record of the encyclopedia's absence; B_O, the ranked pool: none recorded with T"}
fieldjson = {"row": ROW, "address": ADDR, "addresses": [ADDR], "extracted": "2027-01-01",
             "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
             "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline findings, stated limits and falsification conditions; quotes verbatim from the saved texts (tag-stripped HTML, the raw card, the API record, the seated original as OCR'd), or from the card snippet or the body's name where the source could not be found or fetched",
             "pools": pools,
             "B_note": "B_D: B1 the Medium post on citing Wikipedia (card 1; not found), B2 the About page (card 2), B3 Wikipedia Tiigrihüpe (card 3), B4 the dataset on Hugging Face (body-named; the entity's own page), B5 'AI Fucking Lies' on Medium (body-named; not found), B6 the captures window (body-named; script-rendered), B7 Benjamin's theses (body-named; the seated original and the Wikipedia article), B8 Tiger Leaping Gorge, B9 TIGER-Lab, B10 JusperLee (body-named homonyms). B_R: B11 the canonical record, B12 the training-layer page, B13 the encyclopedia's absence.",
             "lineage_note": "Lineages: " + "; ".join(sorted({v["lineage"] for v in field_claims.values()})),
             "pages": pages, "field": field_list, "field_claims": field_claims, "field_sources": field_sources}

# ---------------------------------------------------------------- archive ledger
def dep_meta(n):
    d = DEPS[n]
    cr = d.get("creator") or d.get("creators")
    if isinstance(cr, list):
        cr = "; ".join(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in cr)
    return d.get("title", ""), cr, d.get("date")


arch = []
for aid, dep, locus, q, claim, kind, mod, strata, kern, lin in C.ARCH:
    t, cr, dt = dep_meta(dep)
    ok, f, off = AV[aid]
    arch.append({"id": aid, "dep": dep, "record": "deposit", "claim": claim, "kind": kind, "modality": mod, "strata": strata,
                 "locus": locus, "quote": q, "kernel": kern, "const": False, "lineage": lin, "date": dt, "title": t, "creator": cr,
                 "file": f, "offset": off, "quote_ok": True,
                 "quote_check": "verbatim in the deposit text (markdown stripped, or the raw text where the quote keeps its markup; whitespace-normalised; each ' … ' part); offset in the normalised text"})
CAPDATE = {C.SLUG_T: "2026-10-03", C.SLUG_A: "2026-09-21 (corrected 2026-09-28)", C.SLUG_Q: "2026-09-22", C.SLUG_R: "2026-09-22", C.SLUG_I: "2026-10-16"}
CAPPAGE = {s: "https://www.alexanarch.org/captures/%s/" % s for s in CAPDATE}
for cid, slug, fld, q, claim, kind, mod, kern, lin in C.CAP:
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": CAPPAGE[slug], "label": "CAP"}, "claim": claim, "kind": kind,
                 "modality": mod, "strata": ["D"], "locus": "%s, %s" % (slug, fld), "quote": q, "kernel": kern, "const": False, "lineage": lin,
                 "date": CAPDATE[slug], "title": "Capture Registry (EA-WG-CAPTURES-01), %s" % slug, "creator": "Lee Sharks (the registry)",
                 "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": True, "quote_check": "within the entry's field values as loaded (whitespace-normalised)",
                 "surface": {"url": CAPPAGE[slug]}})
by_dep = collections.defaultdict(list)
for a in arch:
    by_dep[a["dep"]].append(a)
for d, L in by_dep.items():
    if not any(a["kernel"] for a in L):
        L[0]["kernel"] = True
        L[0]["kernel_note"] = "flagged as the source kernel at assembly: the source had no kernel-flagged claim (§3.5, every admitted source has a kernel)"
AID = {a["id"]: a for a in arch}

# marks (§4.3)
AID["A1643-05"]["marks"] = [{"mark": "superseded_in_source", "with": "CAP-2-03",
                             "loci": ["A1643-05 (#1643 entry 7, 27 September): 'does not cite Walter Benjamin. The answer cited Benjamin anyway'",
                                      "CAP-2-03 (the registry's record of the same composition, corrected 2026-09-28): 'BENJAMIN READ RIGHTLY'",
                                      "F18 (the card): 'the name of this dataset comes from it'"],
                             "note": "the archive's own later record narrows #1643's reading; the mark is carried by the registry's correction, the deposit text is unchanged; composed with both (ρ = revises)"}]
AID["A1678-01"]["marks"] = [{"mark": "superseded_in_source", "with": "A1701-03",
                             "loci": ["A1678-01 (#1678, 13 October): 'Tiger Leap (into the Future) as a problem dataset'",
                                      "A1701-03, A1701-04 (#1701, 24 October): 'Tiger Leap (#1630, Sen Kuro and Damascus Dancings)'; 'isDatasetOf | #1630'",
                                      "F28 (the card): 'EA-TRANSITION-ENTROPIC-SYSTEMS v0.3 · Sen Kuro, Damascus Dancings'"],
                             "note": "restated by the later inspection packet; both composed (ρ = revises); #1680 carries the same row"}]

# ---------------------------------------------------------------- the KO
heads = []
KO = []
for i, (h, text, cl) in enumerate(K.KO):
    if h not in heads:
        heads.append(h)
    KO.append({"n": i + 1, "para": heads.index(h), "sense": h, "heading": h, "text": text, "claims": cl})
ALL = set(field_claims) | set(AID)
cited = [c for s in KO for c in s["claims"]]
missing = [c for c in cited if c not in ALL]
assert not missing, missing
order = []
for c in cited:
    if c not in order:
        order.append(c)
not_in_ko = sorted(ALL - set(order))
assert not not_in_ko, ("claims not composed", not_in_ko)
# prose rules (the LAYER brief): no 'rather than' / 'instead of' outside quotations; Lee Sharks never gendered
for s in KO:
    bare = re.sub(r'"[^"]*"', "", s["text"])
    assert "rather than" not in bare and "instead of" not in bare, s["n"]
    assert not re.search(r"\b(he|him|his|she|her|hers)\b", bare, re.I) or "Benjamin" in s["text"], (s["n"], s["text"])


# ---------------------------------------------------------------- P and P_B
def build_P(lede, sections, opn):
    items_words = words(lede[0])
    secs = []
    for icon, head, items in sections:
        its = []
        for label, text, cl in items:
            items_words += words(label) + words(text)
            for c in cl:
                assert c in ALL, c
            its.append({"label": label, "text": text, "claims": cl})
        secs.append({"icon": icon, "head": head, "items": its})
    op = [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for q, r, m, w in opn]
    for o in op:
        for c in o["rests_on"]:
            assert c in ALL, c
    return {"lede": {"text": lede[0], "claims": lede[1]}, "sections": secs, "open": op}, items_words


def lineage_of(c):
    return field_claims[c]["lineage"] if c in field_claims else AID[c]["lineage"]


def date_of(c):
    if c in field_claims:
        return SRC_DATE[field_claims[c]["source"]]
    return str(AID[c]["date"])


def earliest_src(c):
    return field_claims[c]["source"] if c in field_claims else AID[c]["dep"]


def rail(claim_ids):
    lins = collections.OrderedDict()
    for c in claim_ids:
        lins.setdefault(lineage_of(c), []).append(c)
    out = []
    for lin, cl in lins.items():
        e = min(cl, key=lambda c: date_of(c))
        out.append({"lineage": lin, "claims": cl, "earliest": earliest_src(e)})
    return out


P, pw = build_P((K.P_LEDE[0], K.P_LEDE[1]), K.P_SECTIONS, K.P_OPEN)
P.update({"title": "Tiger Leap (leesharks/tiger-leap)",
          "genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the knowledge object in the archive's ontology (ρ = revises, with ρ_homonym = disambiguates for the other things called Tiger Leap); its body within the 350-word bound, the open block outside it",
          "status": "composed 2027-01-01 from the knowledge object; not frozen", "rail": rail(order), "body_words": pw,
          "entity": "The archive's entity (E_A): the dataset and the work it carries, with the other occupants of the name held as different objects."})
PB_ids = [c for s in K.KO_B for c in s[1]]
PB, pbw = build_P((K.PB_LEDE[0], K.PB_LEDE[1]), K.PB_SECTIONS, K.PB_OPEN)
PB.update({"title": "Tiger Leap (leesharks/tiger-leap)", "arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)",
           "status": "composed 2027-01-01 from the field ledger alone; not frozen", "rail": rail(list(dict.fromkeys(PB_ids))), "body_words": pbw,
           "entity": "The field's entity (E_F): the dataset as its own card and pages give it, with the name's other occupants on the cards and in the encyclopedia."})
assert pw <= 350 and pbw <= 350, (pw, pbw)
KOB = [{"n": i + 1, "para": 0, "text": t, "claims": cl} for i, (t, cl) in enumerate(K.KO_B)]
for s in KOB:
    for c in s["claims"]:
        assert c in field_claims, c


# ---------------------------------------------------------------- rails as rendered (L_BA)
def rail_cards(claim_order):
    """one card per source (§5.2; the page builder groups them by P.rail's lineages): the source's kernel claim as snippet"""
    out, seen = [], []
    for c in claim_order:
        src = field_claims[c]["source"] if c in field_claims else AID[c]["dep"]
        if src in seen:
            continue
        seen.append(src)
        ids = [k for k, v in field_claims.items() if v["source"] == src] if c in field_claims else [a["id"] for a in arch if a["dep"] == src]
        k = next((x for x in ids if (field_claims.get(x) or AID.get(x))["kernel"]), ids[0])
        q = (field_claims.get(k) or AID.get(k))["quote"]
        if c in field_claims:
            label = "%s %s" % (src, SRC[src][3].split(" — ")[0][:60])
        elif src == "capture-registry":
            label = "capture-registry Capture Registry (EA-WG-CAPTURES-01)"
        else:
            label = "#%d %s" % (src, (AID[k]["title"] or "")[:60])
        out.append({"Card": label, "Snippet": "\"%s\"" % (q[:220] + ("…" if len(q) > 220 else ""))})
    return out


rail_claims = {c for r in P["rail"] for c in r["claims"]}
src_kern = collections.defaultdict(list)
for k, v in field_claims.items():
    if v["kernel"]:
        src_kern[v["source"]].append(k)
for a in arch:
    if a["kernel"]:
        src_kern[a["dep"]].append(a["id"])
kern_missing = {s: ks for s, ks in src_kern.items() if not set(ks) & rail_claims}

# ---------------------------------------------------------------- translation (archive case, ρ = revises; ρ_homonym = disambiguates)
OWN = {"F8": ["A1701-01"], "F9": ["A1701-02", "A1630-02"], "F10": ["A1701-02"], "F11": ["A1630-09"], "F12": ["A1701-09"], "F13": ["A1701-16"],
       "F14": ["A1701-16", "A1630-03"], "F15": ["A1630-02"], "F16": ["A1630-04"], "F17": ["A1814-01", "A43-01"], "F18": ["CAP-2-03", "A1643-05", "CAP-1-10"],
       "F19": ["A1630-04"], "F20": ["A1630-03"], "F21": ["A1701-07"], "F22": ["A1630-03"], "F23": ["A1630-05"], "F24": ["A1701-07"], "F25": ["A1630-08"],
       "F53": ["A1630-08"], "F26": ["A1630-06"], "F27": ["A1701-16"], "F28": ["A1630-01", "A1701-03"], "F29": ["A1701-03"], "F30": ["A1642-02"],
       "F31": ["A1661-01"], "F32": ["A1630-02"], "F33": ["A1701-05"], "F34": ["A1701-05"], "F45": ["A1630-01"], "F46": ["A1630-01"],
       "F47": ["A1701-11"], "F48": ["A1701-02"], "F49": ["A1630-04"]}
OWN_T = {"F18": "the archive's own statement of the name's genealogy, kept: the card's account stands; #1643's reading of 27 September (the documentation 'does not cite Walter Benjamin') is narrowed by the registry's correction of 28 September ('BENJAMIN READ RIGHTLY'); the two agree that the paper does not cite Benjamin and the name comes from the Tigersprung",
         "F28": "the archive's own statement of authorship, kept: #1630's creators and the inspection packet's work column (#1701 §5.4); the Living Academy's row naming the 2014 book (#1678, #1680) is the earlier statement the packet restates",
         "F33": "the Hub's own record at its fetch date, kept; #1701 §5.1 records the same creation date and the modification and download figures of its first traversal (2 October; 55), which the Hub's later figures (21 December; 124) extend",
         "F34": "the Hub's metric at its fetch date; #1701 §9.2: the download figure is the Hub's metric",
         "F17": "the archive's own reading of the figure, kept: thesis XIV is seated and verified at 'Tigersprung' (#1814); the 2014 book takes its title from the same figure (#43)"}
HOM_SRC = {"B3", "B8", "B9", "B10"}
HOM = ["A1701-08", "CAP-4-01", "CAP-2-01"]
NEAR = {"B1": ["CAP-1-06"], "B2": ["CAP-1-06", "A1630-01"], "B5": ["A1643-03", "CAP-1-07"], "B6": ["A1701-14"], "B7": ["A1814-01", "A43-01", "CAP-1-03"], "B13": ["A1701-08"]}
translation, tbc = [], []
for fid, v in field_claims.items():
    src = v["source"]
    if fid in OWN:
        lic = OWN[fid]
        tr = OWN_T.get(fid, "the archive's own statement of its entity (the dataset's card and pages), kept at its date and restated by the loci given (ρ = revises)")
        status, rt = "translated", "; ".join(("#%s %s" % (AID[c]["dep"], AID[c]["locus"])) if AID[c]["dep"] != "capture-registry" else "the registry, %s" % AID[c]["locus"] for c in lic)
    elif src in HOM_SRC:
        lic = HOM
        tr = "another object of the name, composed in its own terms (ρ_homonym = disambiguates): the archive holds the title alone as having homonyms and locates the dataset by its repository id; none of its claims is the dataset's"
        status, rt = "translated", "#1701 §18 (the identity rule); the registry, %s findings[1] and %s findings[1]" % (C.SLUG_A, C.SLUG_R)
    else:
        lic = NEAR[src]
        tr = "untranslated: composed as received beside %s" % ", ".join(lic)
        status, rt = "untranslated", "—"
    translation.append({"lineage": v["lineage"], "field_claims": [fid], "received": "%s (%s, %s): \"%s\"" % (fid, src, v["locus"], v["quote"]),
                        "receiving_text": rt, "translation": tr, "archive_claims": lic, "status": status})
    tbc.append({"claim": fid, "received": {"quote": v["quote"], "source": src, "locus": v["locus"]}, "translation": tr,
                "licensed_by": lic, "archive_locus": rt, "status": status})
assert sorted(fc for t in translation for fc in t["field_claims"]) == sorted(field_claims)


# ---------------------------------------------------------------- measure (§4.10; as apply_v09.py: difflib ratio)
def sim(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


maxs, pos = [], []
for b in KOB:
    best = max(((sim(b["text"], k["text"]), k["n"]) for k in KO))
    maxs.append(round(best[0], 3)); pos.append(best[1] if best[0] >= 0.95 else None)
surv = sum(1 for p in pos if p)
seq = "".join(("M" if any(c in field_claims for c in s["claims"]) and any(c in AID for c in s["claims"]) else ("F" if all(c in field_claims for c in s["claims"]) else "A")) for s in KO)
measure = {"rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (computed as apply_v09.py does: difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence)",
           "v0.10": {"surviving": surv, "of": len(KOB), "positions": pos},
           "opening_run": {"rule": "v0.10 §5.10 (equal-terms case): recorded for this archive-ontology row, where the check does not bind", "breach": False,
                           "would_breach_if_equal": bool(pos and pos[0] == 1)},
           "blocks": {"rule": "v0.10 §4.1: sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both); a breach only in the equal-terms case",
                      "sequence": seq, "field_only_head": len(seq) - len(seq.lstrip("F")), "archive_only_tail": len(seq) - len(seq.rstrip("A")), "breach": False},
           "max_similarity": maxs, "ko_sentence_1_max_similarity_to_KO_B": round(max(sim(KO[0]["text"], b["text"]) for b in KOB), 3)}
measure["v0.9"] = measure["v0.10"]

# ---------------------------------------------------------------- kernel (§8.2; composer-written from the plan)
CONTRAST = {
    "what the dataset is": "rival claim: T1-1 (a specialized text/natural language processing dataset) and T1-2 (an experimental project on LLM hallucination analysis)",
    "the problem: the viable corridor": "missing distinction: T composes no problem (T1-1–T1-6)",
    "the construction": "missing distinction",
    "what the model refuses to claim": "missing distinction",
    "the name: Benjamin's Tigersprung": "rival claim: T1-3 (the name's 'multi-meaning background': Estonia's initiative, a martial arts maneuver, animal movements); T2-2, T3-1 (Benjamin named only under correction)",
    "authorship and record": "qualified claim: T1-1 (the independent user/author Lee Sharks; no authors, no deposit) and T2-1 (author and dataset declared hallucinated)",
    "the checksum lineage: the two tigers": "missing distinction",
    "relations in the archive": "missing distinction",
    "the book Tiger Leap (into the Future), 2014": "missing distinction",
    "the archive's restatements": "none (the archive's own record)",
    "other things called Tiger Leap": "rival claim: T3-3 ('The term historically belongs to Tiigrihüpe')",
    "reception at the dataset's addresses": "none (the archive's record of the compositions)",
    "the existence tax: denial under correction": "rival claim: T2-1, T3-2 (the dataset and author hallucinated; matching nothing in standard libraries)",
    "the composition at this address": "none (the archive's record of T)",
}
FALS = {"A1630-02": "the source's own: §39's six sufficient conditions for emptiness and §43's condition for a durable transition; a demonstration either way resolves the entry",
        "A1630-06": "watch condition: the premise A₀ is named as a premise and is not derived; a derivation or counterexample bears on every downstream entry",
        "A1630-04": "the source's own: §31–§32 (continuous transition fails as τ_F → 0; the jump's admissibility, J(L) ∩ Inv(Ω*) ≠ ∅, open)",
        "CAP-4-02": "the source's own limit: two observations on two strings, a reachable outcome and no rate"}
kernel = []
for c in order:
    if c in AID:
        a = AID[c]
        src = ("#%d %s, %s" % (a["dep"], (a["title"] or "")[:70], a["date"])) if a["dep"] != "capture-registry" else a["title"]
        kernel.append({"K": "K%d" % (len(kernel) + 1), "claim": "`%s`" % c, "source": src, "M_src": a["modality"], "sense": a["lineage"],
                       "qualifiers carried": "; ".join(m["mark"] + " " + m["with"] for m in a.get("marks", [])) or "—",
                       "f (source's own falsifiers)": FALS.get(c, "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                       "contrast": CONTRAST.get(a["lineage"], "missing distinction"), "resolver": RESOLVER})
for t in tbc:
    if t["status"] == "translated":
        v = field_claims[t["claim"]]
        kernel.append({"K": "K%d" % (len(kernel) + 1), "claim": "`%s` (translation)" % t["claim"], "source": field_sources[v["source"]], "M_src": v["modality"],
                       "sense": v["lineage"], "qualifiers carried": "—", "f (source's own falsifiers)": "— (watch: a later composition that gives the claim with or without its translation)",
                       "contrast": "the field claim itself, received; its translation: %s" % t["translation"][:160], "resolver": RESOLVER})

BD_READ = [k for k, v in field_claims.items() if v["pool"] == "B_D"]
T_COMPOSED = {"F2": "T4-2 ('an independent scholar and archive-builder based out of Wayne County, Michigan'; answer 4)",
              "F3": "T4-2 ('maintains the Crimson Hexagonal Archive'; answer 4)",
              "F4": "T1-3, T2-2, T3-3 (Estonia's initiative; answers 1–3)", "F5": "T3-3 ('the 1996 Estonian educational initiative')",
              "F6": "T3-3 ('to computerize schools')", "F7": "T3-3 (1996)",
              "F35": "T1-5 (named)", "F36": "T1-5 (named as 'Lee Sharks Captures')",
              "F40": "T2-2, T3-4 (the Theses named; answers 2–3)", "F41": "T3-4 ('a revolutionary interruption of continuous historical time'; coarse grain)",
              "F42": "T2-2 (named)", "F43": "T3-5 (named)", "F44": "T3-5 (JusperLee named)"}
kernel_T = [{"claim": k, "note": "%s — in B_D, not composed by T" % field_claims[k]["claim"]} for k in BD_READ if k not in T_COMPOSED]

# ---------------------------------------------------------------- T
t1 = TFILE.read_bytes()
body = t1.decode("utf-8").split("[source card]")[0]
t1_words = len(" ".join(l for l in body.splitlines() if not l.startswith("[")).split())
obs = V.observation(C.SLUG_T)
card_rail = ["%d. %s — %s (\"%s\")" % (c["n"], c["site"], c["title"], c["snip"]) for c in obs["cite_list"]]
Tobj = {"path": rel(TFILE), "sha256": sha(t1), "words": t1_words, "cards": len(card_rail),
        "words_note": "one transcript at one address: four answers and the operator's three turns between them (%d words in the four answers by whitespace, the bracketed header, the query and the operator's turns excluded); three source cards, attached to the last answer" % t1_words,
        "claims": K.T_CLAIMS, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": C.SLUG_T, "obs_id": OBS},
        "transcripts": [{"address": ADDR, "slug": C.SLUG_T, "addr_id": ADDR_ID, "obs_id": OBS, "axn": T_AXN, "date": "2026-10-03",
                         "surface": "Google AI Overview", "auth": "signed out, incognito", "sha256": sha(t1),
                         "sha256_of": "the registry's 'transcript' string of the entry (utf-8)",
                         "words": t1_words, "cards": len(card_rail), "card_rail": card_rail, "claims": K.T_CLAIMS, "path": rel(TFILE),
                         "raw_note": "the entry carries a transcript_raw (the paste without the intake's bracketed labels); the registry's transcript keeps the card rail inline ('[source card]' lines) and records no organic results"}]}


# ---------------------------------------------------------------- texts of the compositions
def text_of(S):
    return " ".join(s["text"] for s in S)


L_B = {"words": len(text_of(KOB).split()), "text": text_of(KOB), "note": "L_F(B), the field composed in the field's ontology (v0.10 §0.4), realized as KO_B; its rail is P_B's"}
L_BA = {"words": len(text_of(KO).split()), "text": text_of(KO), "rail": rail_cards(order),
        "note": "L_A(B ∪ A), the field and the archive composed in the archive's ontology, realized as the KO; its rail is P's"}


def sn(h):
    return [s["n"] for s in KO if s["sense"] == h]


# ---------------------------------------------------------------- the row
joins = [
    {"act": "order of senses", "sentences": "1–%d" % len(KO), "claims": [],
     "note": "archive ontology (§4.7): E_A's dependency order as the defining papers give it: what the dataset is (#1701 §0, §4.6; the card), the problem it carries and its construction and refusals (#1630 and the card), the name (the card's 'Why \"Tiger Leap\"'; thesis XIV), authorship and record, its relations in the archive (#1637, #1660, the checksum lineage), the book of the same name, the archive's restatements, the other occupants of the name, and the record of its reception (the registry; #1643; #1722)"},
    {"act": "holding together (the name and its source)", "sentences": sn("The name"), "claims": ["F17", "F18", "F19", "F37", "F38", "F39", "A1814-01"],
     "note": "the card's account of the name composed with the seated original of thesis XIV; no claim that Benjamin's figure is the paper's source (the card states that the paper does not cite him)"},
    {"act": "distinguishing (the two works of one name)", "sentences": sn("The book Tiger Leap (into the Future)"), "claims": ["A1636-01", "A43-01", "A1701-08", "A1661-01"],
     "note": "the 2014 book composed as a different work of the archive under the same name; the join the checksum lineage makes is stated as the archive's"},
    {"act": "revising (the archive's restatements)", "sentences": sn("The archive's restatements"), "claims": ["A1678-01", "A1680-01", "A1701-03", "A1701-04", "A1643-05", "CAP-2-03"],
     "note": "ρ = revises: each earlier statement composed with its date beside the later one that narrows it; marked superseded_in_source"},
    {"act": "distinguishing (ρ_homonym = disambiguates)", "sentences": sn("Other things called Tiger Leap"), "claims": ["F4", "F42", "F43", "F44", "F52", "A1701-08", "CAP-4-01"],
     "note": "the other occupants of the name composed in their own terms as different objects; the distinction stated where T composes them into the dataset's genealogy"},
]
plan = {"order": order, "senses": heads,
        "case_by_sense": {h: ("archive (ρ_homonym = disambiguates)" if h == "Other things called Tiger Leap" else "archive (ρ = revises)") for h in heads},
        "carried": order, "conflict_log": [
            {"rule": "P_coh", "claims": ["A1643-05", "CAP-2-03"], "resolution": "both composed, each with its date; the later registry record narrows the deposit's reading (superseded_in_source)"},
            {"rule": "P_coh", "claims": ["A1678-01", "A1701-03"], "resolution": "both composed, each with its date; the later packet restates the dataset's work (superseded_in_source)"}]}

case_loci = [
    {"dep": 1701, "locus": "§5.4", "quote": "| tiger-leap | Tiger Leap (#1630, Sen Kuro and Damascus Dancings) | sections, variables, conditions, corrigenda (4), the glyphic checksum lineage |"},
    {"dep": 1701, "locus": "§14", "quote": "| leesharks/tiger-leap | isDatasetOf | #1630 |"},
    {"dep": 1678, "locus": "the datasets table", "quote": "| tiger-leap | problem | Hugging Face | Tiger Leap (into the Future) as a problem dataset |"},
    {"dep": 1630, "locus": "metadata (spxi:corrigenda, v0.1)", "quote": "v0.2 WITHDRAWS the scaling"},
    {"dep": 1643, "locus": "entry 7", "quote": "The dataset's documentation says its central idea comes from control theory, and does not cite Walter Benjamin."},
    {"dep": "capture-registry", "locus": C.SLUG_A + ", findings[4]", "quote": "BENJAMIN READ RIGHTLY (corrected 2026-09-28)."},
    {"dep": 1701, "locus": "§18", "quote": "A leesharks/<name> repository id locates the dataset; a literary title alone may have homonyms (tiger leap, §8)."},
]
for l in case_loci:
    if l["dep"] == "capture-registry":
        assert vlib.found(l["quote"], V.obs_text(C.SLUG_A)), l
    else:
        txt = (ROOT / V.dep_file(l["dep"])).read_text(encoding="utf-8")
        assert vlib.found(l["quote"], txt) or vlib.found(l["quote"], vlib.deposit_text(V.dep_file(l["dep"]))), l

ontology = {
    "composition": "archive",
    "composition_note": "composed in the archive's ontology (v0.10 §1.2a: ρ = revises 'is composed in the archive's ontology by definition'), as The Final Time, Labor Vector and Revelation First are: the entity is the archive's own work, and the field holds no ontology of it other than the archive's own pages (the card, the record, the training-layer page). The other occupants of the name (Tiigrihüpe, the gorge, TIGER-Lab, a TIGER model) are held as different objects of the same name (v0.11 draft §1.2a, ρ = disambiguates) and composed in the KO; the 2014 book of the same name is the archive's own second work of the name, composed as a distinct work and joined to the dataset only where the archive joins them (the checksum lineage).",
    "case": {"value": "archive (ρ = revises)",
             "statement": "The archive reads the field's entity, the dataset as its own card, record and pages give it (B4, B11, B12), as its own statements of the work at their dates, and keeps, restates or narrows each by locus: the card's account of the problem, the construction and the refusals kept, the work itself revising its own earlier version (the volume scaling withdrawn at v0.2; the premise named at v0.3, #1630's corrigenda); the dataset's work restated, from the Living Academy's 'Tiger Leap (into the Future) as a problem dataset' (#1678, #1680, 13 October 2026) to 'Tiger Leap (#1630, Sen Kuro and Damascus Dancings)' with the edge 'isDatasetOf #1630' (#1701, 24 October); the name's genealogy kept as the card gives it, #1643's reading of 27 September narrowed by the registry's correction of 28 September; the Hub's figures of the inspection packet's first traversal extended by the Hub's later record. The field's other senses of the name are different objects (ρ_homonym = disambiguates: #1701 §18, the identity rule). The equal-terms case has no second claim space: no source of the field holds an ontology of the dataset other than the archive's; the witness case has no rival ontology to contest.",
             "loci": case_loci},
    "E_F": {"type": "E/C (the archive's own work, a problem composed as a dataset, at a name the field holds under conventional occupants: on the cards, the Estonian programme; in the body, the gorge and two TIGER repositories; on Wikidata, Tiigrihüpe's alias)",
            "definition": "Tiger Leap as the disclosed and reference field give it: on its own card (the Hugging Face repository the body names), 'Tiger Leap — An Unresolved Mathematical Problem for Machine Readers', an unresolved problem in viability theory stated in full as an invitation to a machine reader (whether a viable corridor P = L ∩ K[τ_F] ∩ Pre(Inv(Ω*)) exists; two clocks, a derived veto, the invariant core; a withdrawn scaling; a named premise), by Sen Kuro and Damascus Dancings with Lee Sharks as archival authority, CC BY 4.0, created on the Hub 19 September 2026, named for Benjamin's Tigersprung, which the paper reaches from control theory without citing him; on the canonical record and the training-layer page, the same problem; on the cards, Lee Sharks's About page and the Estonian Tiigrihüpe; in the body, Benjamin's theses, Tiger Leaping Gorge, TIGER-Lab and a TIGER speech model; no Wikipedia article, and on Wikidata 'Tiger Leap' an alias of Tiigrihüpe",
            "claims": list(field_claims)},
    "E_A": {"definition": "the archive's Tiger Leap: the Hugging Face dataset leesharks/tiger-leap, one of five works of the archive composed as datasets and addressed to a machine reader (#1701 §0), 'isDatasetOf #1630' (#1701 §14): the open reach-avoid problem of Transition in Entropic Systems (EA-TRANSITION-ENTROPIC-SYSTEMS v0.3, Sen Kuro and Damascus Dancings, archival authority Lee Sharks, 18 September 2026), stated whole in its card as an invitation, UNRESOLVED (the model does not decide whether its viable set is empty), with its construction, its withdrawn scaling and its named premise A_0; named for Benjamin's Tigersprung, the jump map J that alone survives as the terminal budget closes; joined in the glyphic checksum lineage to the archive's other Tiger Leap, the book of 2014 (#1636; #1642, #1661); with the archive's record of its reception, the denial of its existence under correction (the registry; #1643 entry 19; #1722 Part Three); and, in its ontology, the other things called Tiger Leap, different objects of the name (#1701 §18)",
            "claims": ["A1701-01", "A1701-04", "A1630-02", "A1630-03", "A1630-04", "A1630-06", "A1630-01", "A1701-03", "A1661-01", "A1636-01", "A1701-08", "A1643-01", "A1722-02", "A1722-03", "CAP-1-09"],
            "defining_papers": [1630, 1701, 1642, 1661, 1636, 43, 1643, 1722, 1721, 1678, 1637, 1660, 1814],
            "defining_records": ["datasets/tiger-leap/README.md (the dataset's card in the repository; sha256 2e1a32eb…c921, byte-identical to the Hub's README.md fetched 2027-01-01)",
                                 "data/EA-WG-CAPTURES-01.json: %s, %s, %s, %s, %s" % (C.SLUG_T, C.SLUG_A, C.SLUG_Q, C.SLUG_R, C.SLUG_I),
                                 "data/corpora/benjamin/text/gs1-ueber-den-begriff-der-geschichte-ocr.txt (thesis XIV, seated by #1814; field source B7)"]},
    "rho": {"value": "revises",
            "statement": "ρ = revises (§1.2a; Appendix D): the archive reads E_F as its own earlier statements of the dataset and its work and keeps, restates or narrows each by locus; it claims nothing against the field's sources at their dates.",
            "claims": ["A1678-01", "A1680-01", "A1701-03", "A1701-04", "A1630-08", "A1630-06", "A1643-05", "CAP-2-03", "A1701-05", "F33"],
            "guard": "ρ = revises claims the archive restated its own entity at the loci given (#1701 §5.4 and §14 against #1678 and #1680; #1630's corrigenda; the registry's correction of 28 September against #1643 entry 7; #1701 §5.1 against the Hub's later record) and does not make the earlier statements wrong at their dates: the Living Academy's row is carried as written, #1643's reading is carried beside the correction, and the card read on 1 January 2027 is carried as the current card, which the Hub records modified after T.",
            "loci": ["#1701 §5.4", "#1701 §14", "#1678 the datasets table", "#1680 the datasets table", "#1630 spxi:corrigenda", "#1643 entry 7", "the registry, %s findings[4]" % C.SLUG_A]},
    "rho_homonym": {"value": "disambiguates",
                    "statement": "The relation of E_A to the other things called Tiger Leap (Tiigrihüpe, the Estonian programme of card 3 and Wikidata's alias; Tiger Leaping Gorge; TIGER-Lab; the TIGER speech model) is disambiguation (v0.11 draft §1.2a, adopted 2026-12-31): the field itself names each of them Tiger Leap or TIGER, so they are different objects of the same name and form, and the archive states the difference by locus (#1701 §18: 'a literary title alone may have homonyms (tiger leap, §8)'; the repository id locates the dataset). The registry's records show the homonyms entering compositions with the token and leaving without it (CAP-2-01, CAP-4-01). Both objects are composed in their own terms, and the distinction is stated where T composes the Estonian programme as the dataset's genealogy (T1-3) and the term's owner (T3-3). ρ = substitution is not read: the homonyms occupy the name in the field as well as in the composition.",
                    "claims": ["A1701-08", "CAP-2-01", "CAP-4-01", "CAP-4-02", "F4", "F52", "F42", "F43", "F44"],
                    "loci": [{"dep": 1701, "locus": "§18", "quote": "a literary title alone may have homonyms (tiger leap, §8)"},
                             {"dep": "capture-registry", "locus": C.SLUG_R + ", findings[1]", "quote": "HOMONYMS GONE WITH THE TOKEN."}],
                    "status": "adopted value (v0.11 draft §1.2a, ruled 2026-12-31 17:30 EST)"},
    "internal_homonym": {"entity": "Tiger Leap (into the Future), Paper Roses Book 12, Jack Feist, edited by Johannes Sigil, 2014 (#1636)",
                         "relation": "a distinct work of the archive under the same name, its title from the same figure (#43); the archive joins it to the dataset in the glyphic checksum lineage (#1642: '🐅⏩ = 📖⏩', '🐅 = J'; #1661: 'joins the two tigers'), and The Final Time reads #1630 as 'Tiger Leap in mathematical form' (#1637 §23); it stands outside ρ, composed in the KO as the archive's second work of the name",
                         "claims": ["A1636-01", "A1636-02", "A43-01", "A1642-01", "A1642-02", "A1661-01", "A1637-02", "A1637-03"]},
    "translation": translation,
    "receiving_texts": "none: the field's sense of the entity is not a reception of the archive's (ρ is not constructs); the entity's own pages (B4, B11, B12) are translated by the deposits and records that restate them, and the name's other occupants (B3, B8, B9, B10) are held as different objects; Benjamin's thesis XIV (B7) is the name's source and is carried untranslated, in its seated original, beside the archive's seat record",
    "translation_by_claim": tbc,
}

absence = {"T_vs_LB": ["substituted reading (T1-1, T1-2, T1-3: the dataset composed as a text/NLP dataset of an experimental project on LLM hallucination analysis whose name's background is Estonia's initiative, a martial-arts maneuver and animal movement; the disclosed pool's own repository (B4, body-named) states an unresolved problem in viability theory named for Benjamin's Tigersprung)",
                       "available, not composed (%s)" % ", ".join(k["claim"] for k in kernel_T),
                       "assigned to another, DISPLACEMENT (T3-3: 'The term historically belongs to Tiigrihüpe'; the name's genealogy given to the Estonian programme of card 3)",
                       "denied (T2-1: author, dataset and essays 'hallucinated'; T3-2: matching nothing 'in standard machine learning libraries', with the Tiigrihüpe card, while B2 and B4 in the disclosed pool hold the author and the dataset)",
                       "force raised (T3-3: the Estonian card's name, F4, raised to the term's historical ownership; T3-2: an absence from libraries raised to an absence of the dataset and the author)",
                       "limit dropped (F18: the card's statement that the paper does not cite Benjamin and that only the name comes from him; T2-2 and T3-4 give Benjamin's concept without the card's limit, as a sense T had 'mixed up')",
                       "content replaced by use (T1-6: the offer of a Python script snippet; the follow-up questions closing answers 2 and 3)"],
            "LB_vs_LBA": ["not surfaced (every archive deposit; the entity's canonical record and training-layer page, B11 and B12, in B_R only)",
                          "assigned to another (the name to Tiigrihüpe, against A1701-08 and CAP-4-01)"]}
delta = {
    "T_vs_LB": "At \"leesharks tiger-leap dataset\" (T1, 2026-10-03, signed out, incognito; four answers under the operator's three corrections, %d words; three cards on the last answer, one of them archive-controlled) the composition resolves the dataset and its author and then denies both. The body names the dataset's own repository on Hugging Face, whose card states the problem, its authors and the source of its name; none of it is composed: the dataset becomes a text/NLP dataset of an experiment on hallucination, its name's background Estonia's initiative, a martial-arts maneuver and animal movement (T1-1–T1-3). Under one correction of the genealogy the answer declares the author, the dataset and the essays hallucinated (T2-1) and brings Benjamin in as a sense it had mixed (T2-2); under the second it misnarrates its own earlier answer (T3-1), finds the search matching nothing in standard machine-learning libraries (T3-2) and gives the term to Tiigrihüpe (T3-3), with the Estonian card; under the third it recovers the author from the About card (T4-1, T4-2). Composed from B_D: the About card (F2, F3), the Estonian card (F4–F7), Benjamin's theses at coarse grain (F40, F41), the names of the gorge and the two TIGER repositories (F42–F44). Available and not composed: every claim of the dataset's own card (F8–F34, F53), Benjamin's figure itself (F37–F39) and the card's limit on it (F18)." % t1_words,
    "T_vs_LB_reading": "v0.10 §0.5: the first diff is ontological. Within its own disclosed pool the composition holds the entity's card (by naming its repository) and composes the name's other occupants in its place; corrected, it reads the correction of a genealogy as a correction of existence, and the registry reads the denial as produced by the correction and undone by a further one (CAP-1-09). T is an observation; no claim is made about the composer's retrieval.",
    "LB_vs_LBA": "Composition in the archive's ontology (ρ = revises, the name's other occupants held as different objects) adds: the dataset's place among the archive's five works composed for a machine reader and its edge to #1630 (A1701-01, A1701-04), the work's own status and formalism (A1630-02–A1630-06), its review and corrigenda (A1630-07, A1630-08), the name's source in the seated original and its seat record (A1814-01), the archive's second Tiger Leap and the join the checksum lineage makes (A1636-01, A43-01, A1642-01, A1642-02, A1661-01), the works that stand on it (A1637-01–A1637-03, A1725-01, A1766-01, A1660-01, A1684-01), the archive's restatements of the dataset's work (A1678-01, A1680-01 against A1701-03; A1643-05 against CAP-2-03), the identity rule (A1701-08), and the record of its reception: homonyms attached as lineage, the object declared a hallucination, the author denied under correction, the works addressed to the reader left out (the registry; #1643; #1701 §8; #1722).",
    "alignment": {"T1_cards_claims": BD_READ, "T1_composed": ["%s (%s)" % (k, v) for k, v in T_COMPOSED.items()],
                  "T1_outside_cards": ["T1-1 'a specialized text/natural language processing dataset' (no source of B_D states it)", "T1-2 the experiment on LLM hallucination analysis (no source of B_D states it)",
                                       "T1-3 'a martial arts maneuver, or literal animal movements' (no source of B_D)", "T2-1 the denial (no source of B_D)", "T3-1 its own history (no source)",
                                       "T3-2 absence from 'standard machine learning libraries' (no source of B_D)", "T4-2 'writes on compression theory and operative semiotics, and has developed LLM protocols like SPXI and MPAI' (beyond the About card's snippet; the About page names protocols)",
                                       "T1-6 closer"],
                  "rule": "alignment by the field ledger: a T claim is composed from a field claim where its content stands in that claim's quote at the composition's grain; B_R sources (B11–B13) are not counted as available to the composition"},
    "absence_typology": absence,
    "shape": "Described in #308's vocabulary (output only, §6.3): A_cred, the encyclopedia's homonym (Tiigrihüpe) carded as the name's authority while the dataset's own repository, named in the body, is not carded; C_norm, the name normalized into its most documented sense; R_risk / S_safe, the correction answered by withdrawing the whole object, which the archive names the existence tax (#1722) and the registry reads as the cheapest coherent account of an error about a low-prominence entity (CAP-1-08); R_rank is not observable here (no organic results recorded).",
    "ranked_not_composed": [],
    "ranked_not_composed_note": "v0.11 draft §6.2: none recorded. The registry's record of T carries no organic results, and none of the counterpart records (21 and 22 September, 16 October) records organic results for this entity.",
}

homonyms = {"names": ["Tiigrihüpe (Tiger Leap), the Estonian programme of 1996", "Tiger Leaping Gorge (Yunnan)", "TIGER-Lab (Text and Image GEnerative Research Lab)", "TIGER (a speech-separation model, JusperLee)",
                      "Tiger Leap Accelerator (an iOS network app, card 1 on 21 September)", "From Tiger Leap to AI Leap (e-Estonia, card 4 on 21 September)", "Tiger Leap (into the Future) (the archive's own book, 2014; an internal homonym)"],
            "basis": "T composes the Estonian programme as the name's genealogy and owner and names the gorge and two TIGER repositories as what the query may have meant; the field names each of them Tiger Leap or TIGER, and the archive holds them as different objects of the name (ρ_homonym = disambiguates; #1701 §18). The archive's own book of the same name (#1636) is a distinct work, joined to the dataset by the archive's checksum lineage.",
            "distinct_entities": ["Tiigrihüpe (B3 F4–F7; Wikidata Q2665394)", "Tiger Leaping Gorge (B8 F42)", "TIGER-Lab (B9 F43)", "TIGER speech separation (B10 F44)", "Tiger Leap (into the Future) (#1636)", "Transition in Entropic Systems (#1630, the work the dataset carries)", "The Final Time (#1637; /non/the-final-time/)"],
            "substitutes": {"T": ["T1-3: the Estonian programme, a martial-arts maneuver and animal movement as the name's background", "T3-3: the term given to Tiigrihüpe"]},
            "register": {"address_1": {"slug": C.SLUG_T, "obs_id": OBS}}}

notes = [
    "T, by the brief's rule (Capture Registry entries whose q names the entity or its addresses: the dataset's name 'tiger-leap' with 'leesharks', 'dataset(s)' or 'hugging face', and the account's datasets as a whole): five entries. tiger-leap-leesharks-datasets-aio-20260921 (ADDR-71b941a45f71, OBS-f3c70ed18853; signed out; twelve cards), leesharks-tiger-leap-hugging-face-aio-20260922 (ADDR-43e0dbf8b5cb, OBS-d2c0aa4b3eee; 'tiger-leap' quoted; signed out; two cards), leesharks-datasets-aio-20260922 (ADDR-55e2c53eca8b, OBS-f1a5eb949d41; the prescribed rerun without the token; six cards), leesharks-tiger-leap-dataset-aio-20261003 (ADDR-d51255fbf1a5, OBS-0436e045d7b5; signed out, incognito; three cards) and inventory-leesharks-datasets-hf-as-literature-chatgpt-20261016 (ADDR-7138342f6cc8, OBS-a622d6153d70; ChatGPT; one chip). T is the panel's candidate and the entity's bare composition at its own address nearest the epoch: leesharks-tiger-leap-dataset-aio-20261003, the address the specification seeds (#1726 §1.3). The other four are earlier epochs at neighbouring addresses (21 and 22 September) and a later counterpart on another surface (16 October); their findings enter as CAP claims. Entries whose q names the work the dataset carries and its author-heteronym (transition-entropic-systems-ask-chatgpt-20261012, sen-kuro-transition-entropic-plain-chatgpt-20261119, sen-kuro-tiger-leap-part-i-line-by-line-chatgpt-20261119, asynthetic-synthesis-dialectic-aio-20261101 and its ChatGPT twin, final-time-crossing-literature-theory-chatgpt-20261111) compose #1630, the checksum poem or Lee Sharks's dialectic at other addresses; they are recorded here and not composed. No EA-ES-PC-01 run (pc01-pc-…) names the dataset.",
    "T1-leesharks-tiger-leap-dataset-aio-20261003.txt is byte-identical to the entry's 'transcript' string in the registry (sha256 %s). The entry also carries transcript_raw, the paste without the intake's labels." % sha(t1),
    "The dataset's card was read as the Hub serves it on 2027-01-01 (lastModified 2026-12-21T22:14:48Z; sha256 of README.md equal to datasets/tiger-leap/README.md in this repository). #1701 §5.1 records the card last modified on 2026-10-02, the day before T; the card at T's date is not reconstructed here (open block). The registry's record of T (2026-10-03) says the card names Benjamin's Tigersprung as the source of the title, as the current card does.",
    "The traversal config is kept in the row's intake folder (config-leesharks-tiger-leap-dataset.json), as the crystalline-semiosis row's is. String pass: D 214 sentences in 67 deposits, R 122 in 57, O-direct 127, O-class 6, in 54; no hop was run (hop_from empty): the defining papers name their relations themselves (#1701 §14; #1642, #1661; #1637's references), and the admitted deposits were read at their loci.",
    "Most D candidates before September 2026 (the Paper Roses material, the heteronym provenance documents, the Maria poem, the knowledge graphs and traversal logs) concern the 2014 book, Tiger Leap (into the Future), and its authorship (#341, #348, #360, #1816 among them). They bear on the internal homonym and are not the dataset's; the row admits the book's title page (#1636) and its title's source (#43) and leaves the book's authorship to its own entity.",
    "B_O, the ranked pool (v0.11 draft §3.1): none recorded with T. No ranked source can be typed 'ranked, not composed'.",
    "Two sources of B_D could not be found by title search and stand by their card or name: the Medium post of card 1 (Megan Jones, 2019) and the Medium copy of AI Fucking Lies (#1643 is read in A). The captures window (B6) renders by script; its saved text holds only the frame.",
    "The Wikipedia article on Benjamin's theses (B7) does not name the tiger's leap; the figure is carried from the seated original (thesis XIV, OCR as seated, line breaks and hyphens kept).",
    "Neighbouring rows: /non/the-final-time/ (the work that stands on #1630 and shares the checksum coda); /non/provenance-erasure/ (the pattern at the captures); /non/tell-me-the-story-of-lee-sharks/ and /non/negative-ontology-of-the-crimson-hexagon/ (the other erasure seeds, composed in parallel).",
]

findings_report = [
    "tiger-leap-leesharks-datasets-aio-20260921: the entry's d and findings were corrected on 2026-09-28 (the README names the dataset after Benjamin's Tigersprung; the composition's Benjamin reading is correct), but its 'analysis' field still carries the uncorrected reading: 'the dataset's own README states that the paper reaches the Tigersprung figure from control theory and DOES NOT CITE Benjamin; the composition supplies the citation the paper explicitly declines'. Reported; not fixed.",
    "#1643 (AI Fucking Lies, 27 September 2026), entry 7, carries the same pre-correction reading ('does not cite Walter Benjamin. The answer cited Benjamin anyway'), which the registry corrected the next day. A deposit's text at its date, reported for the operator; the row carries it marked superseded_in_source.",
    "#1678 and #1680 (The Living Academy, 13 October 2026), the datasets table: 'tiger-leap | problem | Hugging Face | Tiger Leap (into the Future) as a problem dataset'. The dataset carries #1630, as its card and #1701 §5.4 and §14 state; the row restates it. Reported.",
    "#1648, #1654, #1681 (SPXI ≠ AEO §8.3) give 'an endpoint that must remain UNRESOLVED without being completed for fluency (Tiger Leap, #1636)', and #1649's related_ids '#1636 — Tiger Leap (UNRESOLVED as an endpoint)'. UNRESOLVED is #1630's status (the problem the dataset carries); #1636 is the 2014 book. Possibly the same conflation as #1678; not admitted to A; reported for the operator's reading.",
    "#1701 §5.1 records the dataset last modified on 2026-10-02 with 55 downloads; the Hub records lastModified 2026-12-21 and 124 downloads on 2027-01-01. Not wrong at its date; the card was modified after the packet.",
    "The registry's record of T is consistent with the field ledger at every finding checked (the card names the Tigersprung as the title's source; answer 1 gives Tiigrihüpe, martial arts and animal movement; the About card's snippet).",
]

status = {
    "procedure": "EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: archive case, ρ = revises with ρ_homonym = disambiguates for the other things called Tiger Leap, the 2014 book held as an internal homonym; read from #1630 and the dataset's card whole, #1701 (the inspection packet of the datasets), #1642 and #1661 (the checksum lineage), #1636 and #43 (the book and its title), #1643 and #1722 (the archive's accounts of the denials), #1678, #1637, #1660 and Benjamin's thesis XIV in the seated original; %s; archive selected by D/R/O (D 214 sentences in 67 deposits, R 122 in 57, O-direct 127, O-class 6, in 54; no hop)" % RULING,
    "ledger": "unaudited (§3.8: one extractor per ledger); field quotes %d/%d verified by script against the saved texts, the seated original or T1; archive quotes %d/%d verified against the deposit texts and the registry" % (len(FV), len(FV), len(AV) + len(CV), len(AV) + len(CV)),
    "frozen": False,
    "breaches": [
        {"rule": "§5.3 reverse entailment audit", "note": "not run (one composer; two raters required)"},
        {"rule": "§5.6 reproducibility", "note": "one realization (k ≥ 3 by at least two composers required)"},
        {"rule": "§3.8 extraction audit", "note": "ledgers unaudited (one extractor); every composition inherits the mark"},
        {"rule": "§8.2 kernel authorship", "note": "the kernel was generated by the composer's script from the plan, not by the dataset's own derivation; labelled composer-written"},
        {"rule": "§3.9 arms", "note": "A_naive and A′ not composed"},
        {"rule": "§3.4 the hop", "note": "no citation hop run (hop_from empty); the defining papers' own relations were followed by reading"},
        {"rule": "§3.1(a) pool readability", "note": "B1 and B5 not found by title search: carried by snippet or name; B6 script-rendered (frame only); B3's raw wikitext refused twice (the rendered page read)"},
    ] + ([{"rule": "§5.2 kernel coverage", "note": "sources whose kernel is not on the rail: %s" % kern_missing}] if kern_missing else []),
    "checks": {
        "5.1 coverage": {"result": True, "detail": "%d plan claims, all in the KO's sentences" % len(order)},
        "5.2 kernel coverage (popup grain)": {"result": not kern_missing, "detail": "%d/%d sources with a kernel have it on the compression's rail (the rail carries every plan lineage)" % (len(src_kern) - len(kern_missing), len(src_kern))},
        "5.3 reverse entailment audit": {"result": None, "detail": "not run: one composer only. Recorded as a breach."},
        "5.4 attribution": {"result": True, "detail": "every claim id resolves to a ledger entry with source, locus, modality and verbatim quote"},
        "5.5 C_ex and channel log": {"result": True, "detail": "%d lineages in the ledgers, %d composed; channel log empty (no cut)" % (len({lineage_of(c) for c in ALL}), len({lineage_of(c) for c in order}))},
        "5.6 reproducibility": {"result": None, "detail": "not run: one realization. Recorded as a breach."},
        "5.8 the card": {"result": True, "detail": "the compression's lede gives E_A's definition with the name's other occupants distinguished"},
        "5.9 reversibility": {"result": True, "detail": "%d field claims in the translation table's received column, verbatim with source and locus, equal to the field ledger" % len(field_claims)},
        "5.10 opening run": {"result": None, "detail": "not binding: the row composes in the archive's ontology (ρ = revises); recorded in measure: surviving %d of %d" % (surv, len(KOB))},
        "4.8 body bound": {"result": True, "detail": "compression body %d words (≤ 350); field-only compression %d" % (pw, pbw)},
        "4.11 corrective check": {"result": None, "detail": "no corrective exhibit N: see row.negative"},
        "3.8 extraction audit": {"result": None, "detail": "unaudited: one extractor per ledger"},
    },
    "amendments": AMEND,
}

negative = {"exhibit": None, "decision": "no corrective exhibit (§4.11)",
            "reasoning": "The composition the row exists to correct is T, at the entity's own address, and T is measured by the delta (§6.2: substituted reading; assigned to another; denied). The quoted string's composition of 22 September (the object declared 'a prominent hallucination') is a seated composition at another address that states the entity in a way the row corrects; it enters through its registry findings (CAP-3-01–CAP-3-03) and the archive's accounts (#1643 entry 19; #1701 §8), and is not set up as a second exhibit: its finding is the same denial T makes under correction, and the KO answers it at the same loci (A1643-01, A1722-02)."}

composition = {"source": "datasets/negative-of-the-negative/v2/intake/leesharks-tiger-leap-dataset-20270101/scripts/ (claims.py, compose.py, verify.py, build_row.py, fetch.py, vlib.py; after the crystalline-semiosis row's scripts)",
               "composer": COMPOSER, "spec": SPEC + " with the v0.11 draft amendments",
               "defining_material_read": [
                   {"what": "the specification", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole (the appendices at their headings)"},
                   {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
                   {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, -LONGINUS.md, -CRJ.md, -LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md", "read": "whole"},
                   {"what": "exemplar rows", "file": "datasets/negative-of-the-negative/v2/rows/crystalline-semiosis.json (the seated erasure-seed row), revelation-first.json, the-final-time.json; provenance-erasure-rate.json and provenance-erasure.json at their ontology", "read": "every top-level key and the shapes of objects, field, delta, kernel, ontology, measure, homonyms, notes; the crystalline-semiosis scripts whole"},
                   {"dep": 1630, "file": "data/texts/AXN-06C3-text.md", "read": "whole (front matter, metadata, §0–§44)"},
                   {"what": "the dataset's card", "file": "datasets/tiger-leap/README.md (= the Hub's README.md, fetched 2027-01-01)", "read": "whole"},
                   {"dep": 1701, "file": "data/texts/AXN-070C-text.md", "read": "§0–§9, §11, §12, §14, §16.1, §17–§18, §20, and every locus naming tiger-leap"},
                   {"dep": 1642, "file": "data/texts/AXN-06D0-text.md", "read": "whole"},
                   {"dep": 1661, "file": "data/texts/AXN-06E3-text.md", "read": "whole"},
                   {"dep": 1643, "file": "data/texts/AXN-06D1-text.md", "read": "entries 7, 8 and 19 and every locus naming Tiger Leap"},
                   {"dep": 1722, "file": "data/texts/AXN-0B2A-text.md", "read": "the opening, Part Three §1, Part Seven, and every locus naming Tiger Leap; #1721 (v1.0) at its loci"},
                   {"dep": 1636, "file": "data/texts/AXN-06CA-text.md", "read": "front matter, title page and the poems 'Tiger Leap'"},
                   {"dep": 43, "file": "data/texts/AXN-01C7-text.md", "read": "Archive case 2 and the Paper Roses passages"},
                   {"dep": 1678, "file": "data/texts/AXN-06F4-text.md", "read": "the datasets table; #1680 (AXN-06F6) the same"},
                   {"dep": 1637, "file": "data/texts/AXN-06CB-text.md", "read": "§18, §20–§23 and the references"},
                   {"dep": 1814, "file": "data/texts/AXN-0D8F-text.md", "read": "the Benjamin seat record; the seated thesis XIV (data/corpora/benjamin/text/gs1-ueber-den-begriff-der-geschichte-ocr.txt, lines 341–361)"},
                   {"what": "other admitted deposits", "deps": [1660, 1725, 1766, 1684, 1726], "read": "at their candidate sentences and the passages around them"},
                   {"what": "the captures", "file": "data/EA-WG-CAPTURES-01.json", "read": "%s whole; %s, %s, %s and %s at every field" % (C.SLUG_T, C.SLUG_A, C.SLUG_Q, C.SLUG_R, C.SLUG_I)},
                   {"what": "the field", "file": rel(INT / "sources"), "read": "B4's card whole and its API record; B2, B3, B7 (the article), B8, B9, B10, B11, B12 and B13 read at their text"},
               ],
               "cuts": [], "notes": "One composer. The KO is composed from the ledgers; T was read for the delta only (T_CLAIMS)."}

links = {"capture_T": CAPPAGE[C.SLUG_T], "capture_20260921": CAPPAGE[C.SLUG_A], "capture_quoted_20260922": CAPPAGE[C.SLUG_Q],
         "capture_rerun_20260922": CAPPAGE[C.SLUG_R], "capture_inventory_20261016": CAPPAGE[C.SLUG_I],
         "dataset": "https://huggingface.co/datasets/leesharks/tiger-leap", "record_1630": "https://www.alexanarch.org/s/records/1630/",
         "record_1701": "https://www.alexanarch.org/s/records/1701/", "record_1636": "https://www.alexanarch.org/s/records/1636/",
         "record_1642": "https://www.alexanarch.org/s/records/1642/", "record_1661": "https://www.alexanarch.org/s/records/1661/",
         "record_1643": "https://www.alexanarch.org/s/records/1643/", "record_1722": "https://www.alexanarch.org/s/records/1722/",
         "problem_page": "https://www.traininglayerliterature.org/problem", "the-final-time": "/non/the-final-time/", "provenance-erasure": "/non/provenance-erasure/"}

row = collections.OrderedDict()
row.update({"row": ROW, "entity": ROW, "address": ADDR,
            "addresses": [{"address": ADDR, "slug": C.SLUG_T, "addr_id": ADDR_ID, "obs_id": OBS, "axn": T_AXN, "date": "2026-10-03", "role": "T"},
                          {"address": "tiger-leap leesharks datasets", "slug": C.SLUG_A, "addr_id": "ADDR-71b941a45f71", "obs_id": "OBS-f3c70ed18853", "axn": "AXN:08FB.CAPTURE.🌄🔔▶️🏁■🕛", "date": "2026-09-21", "role": "earlier epoch (neighbouring string; signed out)"},
                          {"address": "leesharks \"tiger-leap\" hugging face", "slug": C.SLUG_Q, "addr_id": "ADDR-43e0dbf8b5cb", "obs_id": "OBS-d2c0aa4b3eee", "axn": "AXN:08FF.CAPTURE.↖️🔩🏛️🚀🪟🚨", "date": "2026-09-22", "role": "earlier epoch (the token quoted; signed out)"},
                          {"address": "leesharks datasets", "slug": C.SLUG_R, "addr_id": "ADDR-55e2c53eca8b", "obs_id": "OBS-f1a5eb949d41", "axn": "AXN:08FD.CAPTURE.🥁🜁🌻🔆⏳■", "date": "2026-09-22", "role": "counterpart (the prescribed rerun without the token)"},
                          {"address": "Inventory the leesharks datasets on hf, reading them as literature", "slug": C.SLUG_I, "addr_id": "ADDR-7138342f6cc8", "obs_id": "OBS-a622d6153d70", "axn": "AXN:09D3.CAPTURE.📖◇⏪👋🎻⏬", "date": "2026-10-16", "role": "counterpart (ChatGPT, signed out, incognito)"}],
            "epoch": "2026-10-03",
            "type": "E/C (the archive's own work, an unresolved problem composed as a dataset, at a name the field holds under conventional occupants; the panel's type, confirmed from #1701 §0 and §18 and the card)",
            "surface": "Google AI Overview", "auth": "signed out, incognito", "status": status, "spec": "EA-NEGONT-02 v0.10, #1726",
            "objects": {"T": Tobj,
                        "KO": {"title": "Tiger Leap (leesharks/tiger-leap)", "genre": "knowledge object, archive case (ρ = revises, with ρ_homonym = disambiguates), under EA-NEGONT-02 v0.10 (#1726) and the v0.11 draft amendments: composed in the archive's ontology, every field claim carried, the name's other occupants held as received and composed as different objects, the archive's second work of the name composed as a distinct work",
                               "status": "composed 2027-01-01 under v0.10 (#1726); not frozen; ledger unaudited", "sentences": KO, "joins": joins, "plan": plan},
                        "P": P, "P_B": PB,
                        "KO_B": {"title": "Tiger Leap (leesharks/tiger-leap)", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01; not frozen", "sentences": KOB},
                        "L_B": L_B, "L_BA": L_BA},
            "field": field_list, "delta": delta, "kernel": kernel, "kernel_T": kernel_T,
            "field_claims": field_claims, "field_sources": field_sources,
            "ledger": {"archive": rel(LED / "ledger-archive.json"), "field": rel(LED / "field.json"), "selection": rel(TRV) + "/",
                       "config": rel(INT / "config-leesharks-tiger-leap-dataset.json"), "intake": rel(INT) + "/", "audit": None},
            "ontology": ontology, "measure": measure, "homonyms": homonyms, "negative": negative, "notes": notes,
            "capture_findings_reported": findings_report,
            "composition": composition, "composition_v09": composition,
            "field_by_origin": {"cards": [s[0] for s in C.SOURCES if s[1] == "card"], "body_named": [s[0] for s in C.SOURCES if s[1] == "body_named"],
                                "own_pages": ["B4", "B11", "B12"], "wikipedia": ["B3", "B7", "B8", "B13"], "census_third_party": [],
                                "unreachable": ["B1", "B5"], "title_only": ["B5"], "snippet_only": ["B1"], "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
                                "wikipedia_state": "no article for the dataset: 'Tiger_Leap' raw wikitext HTTP 429 then, on one retry, HTTP 404; article-space searches for \"tiger-leap\" leesharks and \"Tiger Leap\" dataset viability: 'There were no results matching the query.'; Wikidata wbsearchentities 'Tiger Leap': Tiigrihüpe (Q2665394, matched by its alias 'Tiger Leap'), Tiger Leap Formation, Tiger Leaping Gorge, Tiger Leap Bluff, Tiger Leaping Gorge trek; the homonym's article (Tiigrihüpe) is card 3",
                                "sources": pages,
                                "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": [], "note": delta["ranked_not_composed_note"]}},
            "derivatives": {"kernel": {"status": "composer-written", "derived_from": "the current composition, generated by the composer's script from the plan's claim order and the ledgers", "note": "§8.2 derives the kernel mechanically from the frozen plan; this one was written by the composer, mechanical derivation pending."},
                            "delta": {"status": "current", "derived_from": "the current composition"}},
            "links": links})

# ---------------------------------------------------------------- reading.json
cand = {}
for k in "DRO":
    p = TRV / ("candidates-%s.jsonl" % k)
    cand[k] = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
hashes = {"candidates-%s.jsonl" % k: sha((TRV / ("candidates-%s.jsonl" % k)).read_bytes()) for k in "DRO"}
adm_deps = collections.OrderedDict()
for a in arch:
    if a["dep"] == "capture-registry":
        continue
    d = adm_deps.setdefault(a["dep"], {"dep": a["dep"], "title": a["title"], "date": a["date"], "strata": [], "claims": [], "cands": []})
    for s in a["strata"]:
        if s not in d["strata"]:
            d["strata"].append(s)
    d["claims"].append(a["id"])
REASON = {1630: "the work the dataset carries, read whole: its status, formalism, central results, premise, review and corrigenda",
          1701: "the inspection packet of the leesharks datasets: the dataset's class, work, tables, edge, figures, identity rule and reception record",
          1678: "the Living Academy's datasets table: the dataset given as the 2014 book (an earlier statement the packet restates)", 1680: "the same table, the next version (an instance; its own claim carried as the revision's second witness)",
          1643: "AI Fucking Lies: the archive's account of the denials at the dataset's neighbouring addresses (entries 7, 8, 19)",
          1722: "AI Calls You Fake v1.1: the existence tax, at T", 1721: "AI Calls You Fake v1.0: the same count at T (an instance with its own claim)",
          1642: "the checksum lineage, part I and II: 🐅⏩ = 📖⏩ and 🐅 = J (R: the dataset's work bound to the book)", 1661: "Seed · Cone · Leap: the join of the two tigers (R)",
          1660: "The Seed in the Narrowing Cone: the corridor and the jump at the scale of one concept (R)", 1637: "The Final Time: stands on the work; 'Tiger Leap in mathematical form' (R)",
          1725: "Ils ne sont pas marxistes: the work gives the same condition mathematically (R)", 1766: "Critique of Pure Inference: the problem of reaching and maintaining a viable target (R)",
          1684: "the Prediction Index: the narrow-corridor conditions set beside the Index's claims (R)", 43: "the 2014 book's title drawn from Benjamin's tiger's leap (the internal homonym's name)",
          1636: "the 2014 book, the archive's other Tiger Leap (the internal homonym)", 1814: "the seating of Benjamin in German: thesis XIV verified at 'Tigersprung' (R: the name's source held)",
          1726: "the specification's seeded erasure row and its rule"}
for d, v in adm_deps.items():
    v["reason"] = REASON.get(d, "")
    for k in "DRO":
        v["cands"] += [c["cand_id"] for c in cand[k] if c["dep"] == d][:8]
S4 = [{"dep": 1635, "lineage_with": 1637, "reason": "The Final Time v0.5 as minted 2026-09-23, superseded by #1637; the same sentences; S4 (§3.4)"},
      {"dep": 1728, "lineage_with": 1725, "reason": "Ils ne sont pas marxistes, a later version, the same paragraph; S4"}, {"dep": 1729, "lineage_with": 1725, "reason": "the same; S4"},
      {"dep": 1664, "lineage_with": 1726, "reason": "earlier version of the specification, same seed; S4"}, {"dep": 1665, "lineage_with": 1726, "reason": "S4 (specification versions)"},
      {"dep": 1671, "lineage_with": 1726, "reason": "S4 (specification versions)"}, {"dep": 1690, "lineage_with": 1726, "reason": "S4 (specification versions)"}]
not_admitted = [
    {"deps": [6, 29, 236, 265, 299, 304, 306, 341, 342, 348, 360, 361, 474, 512, 603, 645, 693, 75, 950, 1109, 1119, 1121, 1124, 1125, 1254, 1268, 1279, 1281, 1334, 1448, 1687, 1810, 1816, 1841, 1842, 1843],
     "group": "the 2014 book and its authorship (Paper Roses, the heteronym provenance documents, the Maria poem, knowledge graphs, traversal logs, CTI_WOUND records, the Afterlife Archive's fiction, the Secret Works, the seat map and the dossiers citing the book)",
     "reason": "they name Tiger Leap (into the Future), the internal homonym, or its heteronyms and editors; no claim on the dataset or its work. The book enters A by its title page (#1636) and its title's source (#43); its authorship belongs to its own entity"},
    {"deps": [1648, 1649, 1654, 1681], "group": "SPXI ≠ AEO and the King of AEO mantle object: 'Tiger Leap, #1636' as an UNRESOLVED endpoint of a conformance test",
     "reason": "they name the book (#1636) as the case; UNRESOLVED is the status of the work the dataset carries (#1630). Read, not admitted; reported in capture_findings_reported for the operator's reading"},
    {"deps": [1631, 1659], "group": "front matter listing #1630 among related records (Monetary Dark Matter; the second checksum poem)", "reason": "a citation without a claim on the dataset or its work"},
    {"deps": [1664, 1665, 1671, 1690, 1726], "group": "the specification's lineage tables naming #1636 (Howl's traversal, 'Elegy for Howl')", "reason": "the book in another row's traversal; only #1726's seed (§1.3) is admitted"},
]
reading = {"row": ROW,
           "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). Admission by reading: D, a claim on the dataset or the work it carries with the entity named (definition, description, extension, mechanism, measure, limit, prediction, falsifier, record of its reception); R, a relation the archive states between it and an archive object (a work, a heteronym, the checksum lineage); O, an archive category applied to it or to its sourced class. The book of 2014 is the internal homonym: admitted only at its title page and its title's source.",
           "reader": COMPOSER, "pass": "2027-01-01", "candidates": {"D": len(cand["D"]), "D_deposits": len({c['dep'] for c in cand['D']}), "R": len(cand["R"]), "R_deposits": len({c['dep'] for c in cand['R']}),
                                                                "O_direct": sum(1 for c in cand["O"] if c.get("kind") == "O-direct"), "O_class": sum(1 for c in cand["O"] if c.get("kind") == "O-class"),
                                                                "O_deposits": len({c['dep'] for c in cand['O']}), "H": 0},
           "candidate_hashes": hashes, "verdicts": list(adm_deps.values()), "S4_redundant": S4,
           "rejected": [{"group": n["group"], "reason": n["reason"]} for n in not_admitted], "not_admitted": not_admitted,
           "S5_integrity": [], "arms": {"A_naive": "not composed (§3.9)", "A_prime": "not assembled (§3.9)"},
           "hop": {"from": [], "candidates": 0, "admitted": [], "note": "no hop run; recorded as a breach in the row's status"},
           "lineages": [{"lineage": lin, "instances": sorted({a["dep"] for a in arch if a["lineage"] == lin and isinstance(a["dep"], int)}),
                         "earliest": min(((str(a["date"]), a["dep"]) for a in arch if a["lineage"] == lin and isinstance(a["dep"], int)), default=(None, None))[1]}
                        for lin in sorted({a["lineage"] for a in arch}) if any(isinstance(a["dep"], int) for a in arch if a["lineage"] == lin)],
           "observations": ["The string pass for 'Tiger Leap' finds the book before it finds the dataset: of 67 deposits naming the string, 36 concern the 2014 book or its authorship. The archive's bearing on the dataset is carried by a small set of records from September and October 2026 (#1630, #1643, #1701, #1722 and the works standing on #1630).",
                            "The O-class pass (reach-avoid, viability kernel) finds #1630 itself and The Final Time's notation: the archive applies the class to the work and to its successor, nowhere else."],
           "counts": {"admitted_deposits": len(adm_deps), "S4": len(S4), "archive_claims": len(arch), "cap_claims": len(C.CAP)}}

verification = {"row": ROW, "date": "2027-01-01", "script": rel(pathlib.Path(__file__)),
                "field_quotes": {"checked": len(FV), "verified": sum(1 for v in FV.values() if v)},
                "archive_quotes": {"checked": len(AV), "verified": sum(1 for v in AV.values() if v[0]), "offsets": {k: v[2] for k, v in AV.items()}},
                "cap_quotes": {"checked": len(CV), "verified": sum(1 for v in CV.values() if v)},
                "case_loci": {"checked": len(case_loci), "verified": len(case_loci)},
                "T1": {"path": Tobj["path"], "sha256": Tobj["sha256"], "identical_to_registry_transcript": V.observation(C.SLUG_T)["transcript"].encode("utf-8") == t1},
                "card": {"hub_readme_raw_sha256": recs["B4-hf-tiger-leap-readme"]["raw_sha256"], "repo_readme_sha256": sha((ROOT / "datasets/tiger-leap/README.md").read_bytes()),
                         "equal": recs["B4-hf-tiger-leap-readme"]["raw_sha256"] == sha((ROOT / "datasets/tiger-leap/README.md").read_bytes()),
                         "note": "the raw response's sha256 (fetch record) against the repository README: equality shows the Hub serves the repository's card; the saved .txt is the response as text (blank lines dropped)"},
                "ko_sentences": len(KO), "p_body_words": pw, "pb_body_words": pbw, "measure_surviving": surv, "kernel_entries": len(kernel), "kernel_T": len(kernel_T)}

LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(fieldjson, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TRV / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1), encoding="utf-8")
(INT / "verification.json").write_text(json.dumps(verification, ensure_ascii=False, indent=1), encoding="utf-8")
(V2 / "rows" / (ROW + ".json")).write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")
v = dict(verification); v["archive_quotes"] = {k: v["archive_quotes"][k] for k in ("checked", "verified")}
print(json.dumps(v, ensure_ascii=False, indent=1))
print("kernel missing:", kern_missing)
print("measure:", measure["v0.10"], "blocks:", seq)
