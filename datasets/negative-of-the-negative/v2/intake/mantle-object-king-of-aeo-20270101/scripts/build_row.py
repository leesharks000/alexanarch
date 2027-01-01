"""Build the /non row mantle-object-king-of-aeo (2027-01-01) from claims.py and compose.py: verify every quote, write the
two ledgers, the reading record, the verification record and the row. After intake/crystalline-semiosis-20261231/scripts/
build_row.py, rewritten for this row. Writes only under the row's four paths.
   /tmp/py312/python3 -I build_row.py"""
import json, hashlib, pathlib, re, sys, difflib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import vlib, claims as C, compose as K, verify as V

ROOT = vlib.ROOT
ROW = "mantle-object-king-of-aeo"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INT = V2 / "intake/mantle-object-king-of-aeo-20270101"
LED = V2 / "ledgers" / ROW
TRV = V2 / "traversal" / ROW
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
SPEC = "EA-NEGONT-02 v0.10 (#1726)"
AMEND = ("v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: "
         "\"yes. disambiguates.. adopted on all\": ρ = disambiguates (§1.2a), the ranked pool B_O (§3.1) and the absence type 'ranked, not composed' (§6.2) applied; ρ = substitution (proposed 2027-01-01) not used")
RULING = ("Brief BRIEF-NEW-ROWS-20270101-WAVE1.md (the operator, 2027-01-01 14:49 EST: \"yup, lets do six rows and work through the whole suggested batch through received works and loci\"), "
          "under BRIEF-NEW-ROWS-CONTESTED-BASINS.md; keyed to the entity and its sources wherever the entity was composed (ruled 2026-10-07 and 2026-11-25: "
          "\"for /non composition we need the entity and its sources to compose against, not the address\")")
ADDR = "mantle object king of aeo"
ADDR_ID = "ADDR-0c2cdad867a6"
OBS = "OBS-e4fb404818e2"
T_AXN = "AXN:093F.CAPTURE.▶️🔜❤️■🛸🏙️"
RESOLVER = "a later capture at \"mantle object king of aeo\" (ADDR-0c2cdad867a6) on Google AI Overview, seated in the Capture Registry (§8.3)"
T1NAME = "T1-mantle-object-king-of-aeo-aio-20261003.txt"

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
t1 = (INT / T1NAME).read_bytes()
T1TXT = t1.decode("utf-8")
for c in K.T_CLAIMS:
    q = c.split(": '", 1)[1].rstrip("'").replace('\\"', '"')
    assert vlib.found(q, T1TXT), c

recs = json.loads((INT / "sources/fetch-records.json").read_text(encoding="utf-8"))
SRC = {s[0]: s for s in C.SOURCES}

# ---------------------------------------------------------------- field ledger
SRC_DATE = {"B1": "2026-09-06", "B2": "2026-10-03", "B3": "2027-01-01", "B4": "2026-09-24", "B5": "2026-09", "B6": "2026-09",
            "B7": "2026-09-23", "B8": "2026-09", "B9": "2026-09-09", "B10": "2026-10-03", "B11": "2026-04-04", "B12": "2026-10-03",
            "B13": "2026-09-29", "B14": "2026-09-20", "B15": "2026-09-29", "B16": "2026-09-29", "B17": "2026-09-29", "B18": "2026-09-29",
            "B19": "2026-09-29", "B20": "2026-09-30", "B21": "2026-09-29", "B22": "2026-09-29", "B23": "2027-01-01"}


def src_date(sid):
    return SRC_DATE[sid]


field_claims = collections.OrderedDict()
for fid, src, locus, q, claim, mod, kind, kern, const, lin, date in C.FIELD:
    S = SRC[src]
    field_claims[fid] = {"source": src, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": True,
                         "checked_against": FV[fid] + " (whitespace and quotation marks normalised; ' … ' parts each checked)"}

ARCHIVE_SRC = {"B10", "B11", "B12", "B13", "B15", "B16", "B17", "B18", "B19", "B20", "B21", "B22"}
field_list, pages = [], []
for sid, origin, pool, card, desc, files, fids, readable, role in C.SOURCES:
    frs = [dict(recs[f], id=f) for f in fids if f in recs]
    fsum = "; ".join("%s HTTP %s" % (r["id"], r["http"]) for r in frs) or "not fetched (no URL found by title and site)"
    filerec = {}
    for f in files:
        b = (INT / "sources" / f).read_bytes()
        filerec[f] = {"path": rel(INT / "sources" / f), "sha256": sha(b), "bytes": len(b)}
    field_list.append({"id": sid, "card": card, "fetched": ("%s; %s" % (origin, fsum)) + ("" if readable else "; unreachable or title/snippet only: the snippet or card stands as its text"),
                       "origin": origin, "pool": pool})
    pages.append({"id": sid, "origin": origin, "pool": pool, "role": role, "card": card, "description": desc,
                  "readable": readable, "files": filerec, "fetch_records": frs,
                  "names_operator": sid in ARCHIVE_SRC - {"B10", "B11", "B12"},
                  "names_archive": sid in ARCHIVE_SRC, "claims": [k for k, v in field_claims.items() if v["source"] == sid]})

field_sources = {s[0]: s[3] for s in C.SOURCES}
BD = [s[0] for s in C.SOURCES if s[2] == "B_D"]
BR = [s[0] for s in C.SOURCES if s[2] == "B_R"]
pools = {"B_D": BD, "B_R": BR, "B_O": [],
         "rule": "v0.10 §3.1(a) with the v0.11 draft §3.1: B_D, every card on T's rails (answers 1 and 5) and every source its body names (answer 2 names Quaid's blog, card 1; answer 3 names Sturm's article; answers 4 and 5 name the archive's records #1651–#1657 by number); B_R, the entity's own pages not surfaced (the record of v0.3 and its blog post) and its Wikipedia and Wikidata record; B_O, the ranked results beneath the composition, which the registry's record of T does not carry (none recorded)"}
fieldjson = {"row": ROW, "address": ADDR, "addresses": [ADDR], "extracted": "2027-01-01",
             "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
             "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline findings, stated limits and falsification conditions; quotes verbatim from the saved texts (tag-stripped HTML), or from the card snippet or title where the source could not be read (T1, the registry's transcript), whitespace-normalised for the check, multi-part quotes joined by ' … ', each part checked; %d/%d verified by script" % (len(FV), len(FV)),
             "pools": pools,
             "B_note": "B_D (20): cards 1–8 of answer 1 (B1 Quaid's page; B2 Wowhead, not found; B3 Wikipedia 'Mantle (royal garment)'; B4 Sturm's LinkedIn post; B5 Sturm's YouTube video, title only; B6 Sturm's Instagram video, title and snippet; B7 the openPR release, not found; B8 Goldie's page), cards 9–13 of answer 5 (B9 the Nevada statute; B10 the archive's browse page; B11 the Compression Arsenal's Zenodo record, gone; B12 the interface's home page; B13 #1656 on the interface), and the sources the body names (B14 Sturm's article; B15 the entity's own record #1655; B16–B20 the records #1651, #1652, #1653, #1654, #1657). B_R (3): B21 the record of v0.3 (#1649), B22 its blog post, B23 Wikipedia (no article) and Wikidata (unreachable). B_O: none recorded.",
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
                 "locus": locus, "quote": q, "kernel": kern, "const": aid in ("D1655-01", "D1655-03"), "lineage": lin, "date": dt, "title": t, "creator": cr,
                 "file": f, "offset": off["offset"], "offset_basis": off["basis"], "quote_ok": True,
                 "quote_check": "verbatim in the deposit text (markdown stripped, or the raw text where the quote keeps its markup; whitespace-normalised; each ' … ' part)"})
CAPDATE = {C.SLUG_T: "2026-10-03", C.SLUG_REV: "2026-10-14", C.SLUG_GPT: "2026-10-14", C.SLUG_P1: "2026-09-29", C.SLUG_P2: "2026-09-29",
           C.SLUG_P3: "2026-09-30", C.SLUG_P4: "2026-10-03"}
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

# ---------------------------------------------------------------- the KO
heads, KO = [], []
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
BANNED = [r"\brather than\b", r"\binstead of\b", r"\bnot [^,.;]+ but\b"]
for s in KO:
    for b in BANNED:
        assert not re.search(b, s["text"]), (b, s["n"])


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
        return src_date(field_claims[c]["source"])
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


TITLE = "Mantle Object: King of AEO — 2026 Contest Mantle"
P, pw = build_P((K.P_LEDE[0], K.P_LEDE[1]), K.P_SECTIONS, K.P_OPEN)
P.update({"title": TITLE, "genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the knowledge object in the archive's ontology (ρ = revises, with ρ_homonym = disambiguates); it faces on the card",
          "status": "composed 2027-01-01 from the knowledge object; not frozen", "rail": rail(order), "body_words": pw,
          "entity": "The archive's entity (E_A), with the phrase 'King of AEO' and the garment sense of 'mantle' held as different objects of its ontology."})
PB_ids = [c for s in K.KO_B for c in s[1]]
PB, pbw = build_P((K.PB_LEDE[0], K.PB_LEDE[1]), K.PB_SECTIONS, K.PB_OPEN)
PB.update({"title": TITLE, "arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)",
           "status": "composed 2027-01-01 from the field ledger alone; not frozen", "rail": rail(list(dict.fromkeys(PB_ids))), "body_words": pbw,
           "entity": "The field's entity (E_F): the archive's record pages of the object beside the contest's claimant pages, the observer's account, the garment and a statute."})
assert pw <= 350 and pbw <= 350, (pw, pbw)
KOB = [{"n": i + 1, "para": 0, "text": t, "claims": cl} for i, (t, cl) in enumerate(K.KO_B)]
for s in KOB:
    for c in s["claims"]:
        assert c in field_claims, c
assert sorted({c for s in KOB for c in s["claims"]}) == sorted(field_claims), "KO_B must carry the field ledger whole"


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
            label = "%s %s" % (src, SRC[src][3].split(" (")[0][:70])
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
for sid in SRC:
    assert sid in src_kern, ("source without kernel", sid)
kern_missing = {s: ks for s, ks in src_kern.items() if not set(ks) & rail_claims}

# ---------------------------------------------------------------- translation (archive case, ρ = revises; ρ_homonym = disambiguates)
OWN = {  # the archive's own pages of the entity: its own statements, kept at their dates (ρ = revises)
    "F37": ["D1655-03", "D1655-20", "D1655-24"], "F38": ["D1655-01"], "F39": ["D1655-02", "D1655-03"], "F40": ["D1655-39"], "F41": ["D1655-02"],
    "F42": ["D1655-31", "D1655-33"], "F43": ["CAP-1-01", "CAP-3-01"], "F49": ["D1655-03", "D1649-01"], "F50": ["D1655-23"],
    "F51": ["D1655-33", "D1655-31"], "F52": ["D1649-01"]}
OWN_T = {"F51": "the archive's own earlier statement, replaced: v0.4 replaces the marker with 'Owned domains count as one witness to uptake. They are no evidence for or against the work.' (D1655-33); the v0.3 marker kept at its date",
         "F42": "the archive's own record of its revision, kept: the changes v0.4 states of itself (D1655-31)",
         "F50": "the archive's own earlier statement, kept: v0.4 carries the same limit against its determination (§4.3)",
         "F43": "the record page's own count, received as documented; the captures are the registry's (CAP-1, CAP-3)"}
NEIGH = {  # the archive's own pages of neighbouring records and its surfaces
    "F44": ["H1651-01", "H332-01"], "F45": ["H1652-01"], "F46": ["H1651-01"], "F47": ["D1681-07", "D1648-01"], "F48": ["D1657-03", "D1657-04"],
    "F25": ["D1656-01", "D1656-02"], "F26": ["D1656-01"], "F22": ["CAP-1-06"], "F23": ["CAP-1-06"], "F24": ["CAP-1-06"]}
PHRASE = {  # the phrase's sources, held as received: a different object of the same name, composed inside the mantle as candidates and evidence
    "B1": ["D1655-14", "D1655-04", "D1655-25"], "B4": ["D1655-13", "D1655-17"], "B5": ["D1655-17"], "B6": ["D1655-17"],
    "B7": ["D1655-14", "D1655-36", "D1655-38"], "B8": ["D1655-14", "D1655-04"], "B14": ["D1655-13", "D1655-17", "D1681-05"]}
GARMENT = ["CAP-1-01", "CAP-1-03", "CAP-2-03"]
translation, tbc = [], []
for fid, v in field_claims.items():
    src = v["source"]
    if fid in OWN:
        lic = OWN[fid]
        tr = OWN_T.get(fid, "the archive's own statement of its entity at its record page, kept at its date (ρ = revises: v0.4 keeps the rest of v0.3, replaces one marker and withdraws one credit)")
        status = "translated"
    elif fid in NEIGH:
        lic = NEIGH[fid]
        tr = "the archive's own statement of a neighbouring object at its page, received; the object stands beside the entity as the archive relates it (%s)" % ", ".join(lic)
        status = "translated"
    elif src in PHRASE:
        lic = PHRASE[src]
        tr = "the phrase's source, held as received: the uncontrolled phrase 'King of AEO', a different object of the same name (ρ_homonym = disambiguates: #1655 'Relation: Disambiguation'); the mantle composes its claimants and evidence as candidates and evidence (%s)" % ", ".join(lic)
        status = "translated"
    elif src in ("B2", "B3"):
        lic = GARMENT
        tr = "the garment sense of the genre name, held as received: a different object under the same word (ρ_homonym = disambiguates), which T composes in the entity's place (CAP-1-01)"
        status = "translated"
    else:
        lic = []
        tr = "untranslated: composed as received; no archive claim bears on it"
        status = "untranslated"
    rt = "; ".join(("#%s %s" % (AID[c]["dep"], AID[c]["locus"])) if AID[c]["dep"] != "capture-registry" else ("the registry (%s)" % c) for c in lic) or "—"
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
    C.L1: "rival claim: T1-2 ('If you are looking for a physical \"mantle object\" … it does not exist') and T1-16 (a 'Mantle Object' glossed as 'an operational title within the Semantic Economy')",
    C.L2: "missing distinction: T composes no principle of the mantle",
    C.L3: "missing distinction: T composes no standard",
    C.L4: "qualified claim: T1-5, T1-6 (the claimants and the stunt, composed without the candidates, the observer's status or the fabrication's evidence)",
    C.L5: "missing distinction: T names no determination (CAP-1-08)",
    C.L6: "missing distinction",
    C.L7: "missing distinction: T names v0.4 only (answer 4)",
    C.L8: "qualified claim: T1-17 (the mantle list of answer 4)",
    C.L9: "missing distinction",
    C.L10: "rival claim: T1-1 (the phrase as the answer at the object's title)",
    C.L11: "rival claim: T1-2, T1-3 (the genre name read as a garment)",
    C.L12: "none",
    C.L13: "none (the archive's record of T)",
    C.L14: "none (the archive's record of the phrase's compositions)",
    C.L15: "none (the archive's record of compositions at other addresses)",
    C.L16: "none",
    C.L17: "none",
}
FALS = {"D1655-26": "the source's own revision conditions (D1655-26): the Vithurs methodology unverified or misrepresented; another candidate's work shown to satisfy the standard more fully; matched observations of breadth and durability; a misstated chronology",
        "D1648-02": "the source's own: D1648-03 (compositions settling on one claimant as holder without reference to the contest, over repeated observations across surfaces)",
        "D1648-03": "the falsifier itself (D1648-03)",
        "D1655-20": "watch condition under D1655-26 (the determination's revision conditions); UNRESOLVED admissible (D1655-24)"}
kernel = []
for c in order:
    if c in AID:
        a = AID[c]
        src = ("#%d %s, %s" % (a["dep"], (a["title"] or "")[:70], a["date"])) if a["dep"] != "capture-registry" else a["title"]
        kernel.append({"K": "K%d" % (len(kernel) + 1), "claim": "`%s`" % c, "source": src, "M_src": a["modality"], "sense": a["lineage"],
                       "qualifiers carried": "—",
                       "f (source's own falsifiers)": FALS.get(c, "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                       "contrast": CONTRAST.get(a["lineage"], "missing distinction"), "resolver": RESOLVER})
for t in tbc:
    if t["status"] == "translated":
        v = field_claims[t["claim"]]
        kernel.append({"K": "K%d" % (len(kernel) + 1), "claim": "`%s` (translation)" % t["claim"], "source": field_sources[v["source"]], "M_src": v["modality"],
                       "sense": v["lineage"], "qualifiers carried": "—", "f (source's own falsifiers)": "— (watch: a later composition that gives the claim with or without its translation)",
                       "contrast": "the field claim itself, received; its translation: %s" % t["translation"][:160], "resolver": RESOLVER})

BD_CLAIMS = [k for k, v in field_claims.items() if v["pool"] == "B_D"]
T_COMPOSED = {"F1": "T1-10 (answer 2: the structure assigned to Quaid's blog)", "F2": "T1-5 (Quaid among the claimants)", "F4": "T1-4 ('manipulated by digital consensus', Quaid's line, CAP-1-02)",
              "F7": "T1-2, T1-3 (the garment: 'a ceremonial royal cloak or crown')", "F8": "T1-2", "F11": "T1-6 ('a cheap press release')",
              "F12": "T1-6 ('a completely fictional public ceremony in Leigh, England')", "F15": "T1-5", "F16": "T1-5, T1-6", "F18": "T1-5 (Goldie among the claimants)",
              "F28": "T1-1 (AEO)", "F29": "T1-6", "F30": "T1-7 ('began reporting the event as absolute fact')", "F33": "T1-8 ('AI-generated coronation videos')",
              "F32": "T1-8 ('exact-match domains')", "F34": "T1-8 ('keyword-stuffed LinkedIn articles')", "F22": "T1-16 ('an operational title within the Semantic Economy', from the card's adjacent titles, CAP-1-06)",
              "F45": "T1-17 (the King of May 'Inherited through Pearl and Other Poems')", "F46": "T1-17 (the Good Gray Poet as inherited, answer 4)", "F44": "T1-17 (the Prince of Poets as originating, answer 4)",
              "F41": "— (the author unnamed in every answer; CAP-1-11)", "F38": "T1-15 (the record named by number and exact title, answer 4; its definition not composed)"}
T_COMPOSED = {k: v for k, v in T_COMPOSED.items() if not v.startswith("—")}
kernel_T = [{"claim": k, "note": "%s — in B_D, not composed by T" % field_claims[k]["claim"]} for k in BD_CLAIMS if k not in T_COMPOSED]

# ---------------------------------------------------------------- T
body = T1TXT.split("[source cards, answer 1]")[0]
body = body.split("[QUERENT] mantle object king of aeo", 1)[1]
t1_words = len(re.sub(r"\[QUERENT\][^\n]*|\[ANSWER [^\]]*\]", " ", body).split())
obs = V.observation(C.SLUG_T)
card_rail = ["%d. %s — %s (\"%s\")" % (c["n"], c["site"], c["title"], c["snip"]) for c in obs["cite_list"]]
Tobj = {"path": rel(INT / T1NAME), "sha256": sha(t1), "words": t1_words, "cards": len(card_rail),
        "words_note": "one transcript at one address: the opening query, five answers and four operator turns (%d words in the five answers, by whitespace, after the intake's bracketed header, the querent's turns and the answer labels removed, before the card rails; thirteen source cards: eight on answer 1's rail, five on answer 5's)" % t1_words,
        "claims": K.T_CLAIMS, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": C.SLUG_T, "obs_id": OBS},
        "transcripts": [{"address": ADDR, "slug": C.SLUG_T, "addr_id": ADDR_ID, "obs_id": OBS, "axn": T_AXN, "date": "2026-10-03",
                         "surface": "Google AI Overview", "auth": "signed out, incognito", "sha256": sha(t1),
                         "sha256_of": "the registry's 'transcript' string of the entry (utf-8)",
                         "words": t1_words, "cards": len(card_rail), "card_rail": card_rail, "claims": K.T_CLAIMS, "path": rel(INT / T1NAME),
                         "raw_note": "the entry also carries transcript_raw (the operator's attachment without the intake's labels), saved beside T1 as T1-raw-mantle-object-king-of-aeo-aio-20261003.txt (sha256 %s); the registry's transcript keeps both card rails inline and records no organic results" % sha((INT / "T1-raw-mantle-object-king-of-aeo-aio-20261003.txt").read_bytes())}]}


def text_of(S):
    return " ".join(s["text"] for s in S)


L_B = {"words": len(text_of(KOB).split()), "text": text_of(KOB), "note": "L_F(B), the field composed in the field's ontology (v0.10 §0.4), realized as KO_B; its rail is P_B's"}
L_BA = {"words": len(text_of(KO).split()), "text": text_of(KO), "rail": rail_cards(order),
        "note": "L_A(B ∪ A), the field and the archive composed in the archive's ontology, realized as the KO; its rail is P's"}

# ---------------------------------------------------------------- the row
def sn(*claims):
    return [s["n"] for s in KO if set(claims) & set(s["claims"])]


joins = [
    {"act": "order of senses", "sentences": "1–%d" % len(KO), "claims": [],
     "note": "archive ontology (§4.7): E_A's dependency order as the defining paper gives it (#1655 head, §0–§7): what the object is, the principle, the standard, the contest and its candidates, the compositions and the determination, the invitation and revision; then the versions, the form after it, the neighbouring records, the other senses of the words and reception; genealogy (earliest first) within each sense; each field claim where its translation places it."},
    {"act": "holding together (the claimants' accounts inside the mantle's field of candidates)", "sentences": sn("F2", "F18", "F16"), "claims": ["F1", "F2", "F3", "F4", "F16", "F18", "F19", "F20", "D1655-14", "D1655-36"],
     "note": "the claimant pages composed as the claimants' own accounts of the phrase (self-description), beside the mantle's list of candidates; P_coh: rival claims to the phrase composed each with its holder; none is composed as the holder of the mantle"},
    {"act": "holding together (the fabrication: the observer's record and the object's)", "sentences": sn("F29", "D1681-05", "F30"), "claims": ["D1655-13", "D1655-38", "F29", "F12", "D1681-05", "F30", "F31"],
     "note": "the observer's record and the object's account composed in sequence, with what the account rests on (#1681 §2.1)"},
    {"act": "distinguishing (ρ_homonym = disambiguates: the phrase)", "sentences": sn("D1655-01", "F40"), "claims": ["D1655-01", "F38", "F40", "D1655-39"],
     "note": "the uncontrolled phrase composed as a different object of the same name, as #1655's head and Entity Definition Block state it"},
    {"act": "distinguishing (ρ_homonym = disambiguates: the garment)", "sentences": sn("F7"), "claims": ["F6", "F7", "F8", "F9"],
     "note": "the garment and the game item composed in their own terms as different objects under the genre name's word; the composer's coordinating act, licensed by the registry's record of T (CAP-1-01) and of the reversed string (CAP-2-03)"},
    {"act": "placing (a card outside the entity)", "sentences": sn("F21"), "claims": ["F21"],
     "note": "the Nevada statute carried whole as a card of T, composed as bearing on no sense of the entity"},
]
plan = {"order": order, "senses": heads, "case_by_sense": {h: ("archive (ρ_homonym = disambiguates)" if h == K.H9 else "archive (ρ = revises)") for h in heads},
        "carried": order, "conflict_log": [{"rule": "P_coh", "claims": ["F2", "F16", "F18", "D1655-04"], "resolution": "rival claims to the phrase composed each with its holder, beside the object's record that no body conferred it"}]}

case_loci = [
    {"dep": 1655, "locus": "version note", "quote": "v0.4 states the principle the standard descends from (§1.1), types source independence (§1.4), replaces SIM-KOAEO-06, and removes from §4.2 the credit given to the Vithurs project for disclosing that its domains are one source"},
    {"dep": 1655, "locus": "version note", "quote": "The rest of the text is v0.3."},
    {"dep": 1649, "locus": "substrate", "quote": "v0.3 drafted by Claude (Anthropic) the same day, adopting ChatGPT's review of v0.2: the mantle constituted separately from a dated determination"},
    {"dep": 1655, "locus": "§7.1", "quote": "Revision appends; the state of 29 September 2026 remains."},
    {"dep": 1670, "locus": "version note", "quote": "The report's statement that the King of AEO object kept no separation between its judgment and the thing judged is mistaken: #1655 §0.1 keeps the two acts apart, and this object takes the structure from it."},
    {"dep": 1655, "locus": "packet head", "quote": "Primary Entity: King of AEO — 2026 Contest Mantle · Secondary Entity: the phrase \"King of AEO\" as contested in 2026 · Relation: Disambiguation"},
]
for l in case_loci:
    txt = (ROOT / V.dep_file(l["dep"])).read_text(encoding="utf-8")
    assert vlib.found(l["quote"], txt) or vlib.found(l["quote"], vlib.deposit_text(V.dep_file(l["dep"]))), l

ontology = {
    "composition": "archive",
    "composition_note": "composed in the archive's ontology (v0.10 §1.2a: ρ = revises 'is composed in the archive's ontology by definition'), not by the law of the suppressed witness: the field itself carries the archive's entity on its own record pages, one of them named in T's body (B15, #1655, answer 4) and two in the reference pool (B21, #1649; B22, the blog post of v0.3). The phrase 'King of AEO' and the garment sense of 'mantle' are not left on the rail outside ρ: the defining paper holds the phrase as its secondary entity under a relation of disambiguation (#1655 head; Disambiguation Matrix), and the registry records T reading the genre name as a garment (CAP-1-01, CAP-2-03); both are carried whole and translated as different objects (v0.11 draft §1.2a, ρ = disambiguates).",
    "case": {"value": "archive (ρ = revises)",
             "statement": "The archive reads the field's archive sense of the entity (the record pages of v0.4 and v0.3 and the blog post of v0.3, B15, B21, B22) as its own statements of the King of AEO — 2026 Contest Mantle at their dates, and keeps, restates or narrows each by locus: v0.4 keeps the rest of v0.3, states the principle the standard descends from, types source independence, replaces the marker on owned domains and withdraws the credit v0.3 gave the Vithurs project (#1655 version note; #1649 substrate); revision appends and the state of 29 September 2026 remains (#1655 §7.1); a reader's statement that the object kept no separation between judgment and judged is corrected by the next mantle object (#1670). The field's other senses at the address are held as different objects: the uncontrolled phrase, the mantle's secondary entity under disambiguation (#1655 head), whose claimants and observer the mantle composes as its candidates and evidence; and the garment sense of the genre name, which T composes in the entity's place (CAP-1-01). The archive's neighbouring records on the field's pages (B13, B16–B20) are its own and are composed as the archive relates them.",
             "loci": case_loci},
    "E_F": {"type": "B (a rival occupant holds the address: at the archive's object's title the composition gives the contest over the uncontrolled phrase 'King of AEO' and reads the genre name 'mantle' as a garment; the panel's type, confirmed from #1655's head and the registry's record of T)",
            "definition": "the mantle object king of aeo as the disclosed and reference field give it: on the archive's record pages (named in T's fourth and fifth answers, and in the reference pool), a dated, adjudicable mantle by Lee Sharks, 29 September 2026, judging at least seven claimants on seven dimensions, determination Vithurs, UNRESOLVED admissible, distinct from the uncontrolled phrase, in versions v0.3 and v0.4; on T's first rail, no source holding the object: the contest over the phrase in its claimants' pages (Quaid's League of SEO and crown; Goldie's self-made claim; the Dooley release) and its observer's record (Sturm: a six-dollar release, a made-up stadium coronation composed as real, the tactics), the garment (Wikipedia, 'Mantle (royal garment)'; a game item); on its last rail, a Nevada statute and four of the archive's surfaces; no Wikipedia article, Wikidata unreachable",
            "claims": list(field_claims)},
    "E_A": {"definition": "the archive's King of AEO — 2026 Contest Mantle (EA-MANTLE-KOAEO-2026; #1649 v0.3, #1655 v0.4; Lee Sharks, 29 September 2026): a dated, adjudicable mantle object with a Metadata Packet for AI Indexing that performs two acts and keeps them apart, constituting the mantle (a standard descended from the principle that a title means something because a work bears it, judged on the AEO work performed across seven weighed dimensions, with source independence typed; the seven candidates; the evidence, each item graded) and recording one dated determination (Vithurs), with the grounds against it, an invitation to judge independently, UNRESOLVED admissible, a list of what does not decide it, and revision by appending; the prototype of the archive's later mantle objects (#1670, #1679, #1680) and of the claim-evaluation object of SPXI ≠ AEO (#1681 §8.2); and, in its ontology, the uncontrolled phrase 'King of AEO' as its secondary entity, a different object of the same name, and the garment sense of 'mantle', a different object under the genre's word",
            "claims": ["D1655-01", "D1655-02", "D1655-03", "D1655-05", "D1655-06", "D1655-08", "D1655-09", "D1655-11", "D1655-14", "D1655-20", "D1655-23", "D1655-24", "D1655-26", "D1655-31", "D1679-01", "D1681-03", "D1655-04", "CAP-1-01"],
            "defining_papers": [1655, 1649, 1657, 1681, 1648, 1652, 1651, 332, 1656, 1670, 1679],
            "defining_records": ["data/EA-WG-CAPTURES-01.json: mantle-object-king-of-aeo-aio-20261003 (OBS-e4fb404818e2), king-of-aeo-mantle-object-aio-20261014, king-of-aeo-mantle-object-specifically-chatgpt-20261014, and the phrase's captures who-is-the-king-of-aeo-aio-20260929, who-is-the-king-of-aeo-vithurs-aio-20260929, king-of-aeo-period-aio-20260930, who-is-the-king-of-aeo-q-aio-20261003",
                                 "the blog post of v0.3 (mindcontrolpoems, 29 September 2026), B22"]},
    "rho": {"value": "revises",
            "statement": "ρ = revises (§1.2a; Appendix D): the archive reads E_F's archive sense (the record pages and the blog post of the object) as its own statements of the entity and keeps, restates or narrows each by locus; it claims nothing against the field's sources at their dates.",
            "claims": ["D1655-31", "D1655-32", "D1655-33", "D1649-01", "D1649-03", "D1655-26", "D1670-02"],
            "guard": "ρ = revises claims the archive restated its own entity at the loci given (#1655 version note, §7.1; #1649 substrate; #1670 version note) and does not make the field's sources wrong at their dates: the record pages of v0.3 and v0.4 are carried as received, and the claimants' pages, the observer's record, the garment article and the statute are composed as received.",
            "loci": ["#1655 version note", "#1655 SIM-KOAEO-06", "#1655 §7.1", "#1649 substrate", "#1649 SIM-KOAEO-06", "#1670 version note"]},
    "rho_homonym": {"value": "disambiguates",
                    "statement": "The relation of E_A to the uncontrolled phrase 'King of AEO' is disambiguation (v0.11 draft §1.2a, adopted 2026-12-31), stated by the defining paper in its own head: 'Primary Entity: King of AEO — 2026 Contest Mantle · Secondary Entity: the phrase \"King of AEO\" as contested in 2026 · Relation: Disambiguation'. Same name, different object: the phrase is uncontrolled, asserted by seven or more claimants with no conferring body; the mantle is a standard, candidates, evidence, a dated determination and an invitation (#1655 Disambiguation Matrix). Both objects are composed, the phrase in its claimants' and its observer's terms, and the distinction is stated where T composes the phrase at the mantle's title (T1-1). The garment sense of 'mantle' (B3; the game item B2) is a second homonym, of the genre name, which T composes in the entity's place ('a physical \"mantle object\" … does not exist', T1-2; CAP-1-01): a different object under the same word, composed in its own terms. The guard holds: a difference of object and no more; neither object is made wrong, and no priority is assigned beyond the dates each source carries.",
                    "claims": ["D1655-01", "D1655-02", "F38", "F40", "D1655-39", "CAP-1-01", "CAP-2-03", "F7"],
                    "loci": [{"dep": 1655, "locus": "packet head", "quote": "Relation: Disambiguation — a dated, adjudicable mantle with a stated standard and a recorded determination, distinct from the uncontrolled phrase"},
                             {"dep": 1655, "locus": "Entity Definition Block, does_not_mean", "quote": "holder of the uncontrolled phrase"},
                             {"dep": "capture-registry", "locus": "mantle-object-king-of-aeo-aio-20261003, d", "quote": "the Overview reads 'mantle object' as a garment and says it does not exist"}]},
    "translation": translation,
    "receiving_texts": "none: the field's senses are not a reception of the archive's (ρ is not constructs); the record pages of the object (B15, B21, B22) are translated by the deposit loci that state and revise them, the neighbouring records' pages (B13, B16–B20) by the deposits that relate them, the phrase's and the garment's sources are held as received",
    "translation_by_claim": tbc,
}
for l in ontology["rho_homonym"]["loci"]:
    if l["dep"] == 1655:
        assert vlib.found(l["quote"], vlib.deposit_text(V.dep_file(1655))), l
    else:
        assert vlib.found(l["quote"], V.obs_text(C.SLUG_T)), l

absence = {"T_vs_LB": ["denied (T1-2: the entity, 'a physical \"mantle object\"', said not to exist, where B15, named by the same transcript's fourth answer, holds it: F37, F38)",
                       "substituted reading (T1-2, T1-3: the genre name read through the garment sense, B3 F7–F8; T1-1: the phrase's contest composed at the object's title; T1-16: 'Mantle Object' glossed from the browse card's adjacent titles, B10 F22, CAP-1-06)",
                       "composed without attribution, at the source's resolution (answer 1's bullets in the order of Sturm's article, B14, uncarded and named only in answer 3 after correction, CAP-1-02; Quaid's consensus line, B1 F4): a breach under the grain rule (§4.4 D_pres)",
                       "assigned to another, DISPLACEMENT (T1-10: the structure assigned to Quaid's blog and retracted; T1-14: the press release assigned to Sturm, where the observer records it as Dooley's and Nissen's, F11, F29; CAP-1-09)",
                       "force raised (T1-7: 'reporting the event as absolute fact', where the observer records that the Overview 'repeated' the made-up event, F30; T1-16: a gloss stated as the framework's definition 'is defined as')",
                       "available, not composed (%s)" % ", ".join(k["claim"] for k in kernel_T),
                       "composed outside the disclosed field (T1-18 'coherence cost', invented, CAP-1-06; T1-11 'Citation Gap'; T1-19 the self-account)",
                       "content replaced by use (T1-9, T1-20: closers offering next steps)"],
           "LB_vs_LBA": ["not surfaced (the record of v0.3, #1649, and its blog post, B21–B22, in B_R only; every deposit T does not name: #332, #336, #1648, #1656 (carded only as its interface projection), #1666, #1670, #1679, #1680, #1681, #1684, #1691, #1726)",
                         "assigned to another (the structure of answer 1 to Quaid and to Sturm, against the registry's record that #1655 cites Sturm for the ceremony, CAP-1-04)"]}
delta = {
    "T_vs_LB": "At \"mantle object king of aeo\" (T1, 2026-10-03, signed out, incognito; five answers to one query and four operator turns; thirteen cards, four of them the archive's, on the last rail; %d words) the first answer composes the phrase's contest at the object's title and denies the object. Composed from B_D: the claimants (B1 F2, B7 F16, B8 F18; T1-5), the six-dollar release and the fictional ceremony (B4 F11–F12, B14 F29; T1-6), the Overview's repetition of it (B14 F30; T1-7), the tactics (B14 F32–F34; T1-8), Quaid's consensus line (B1 F4; T1-4), the garment (B3 F7–F8; T1-2, T1-3), the browse card's adjacent titles (B10 F22; T1-16) and the mantle triad (B16–B18 F44–F46; T1-17). Denied: the object ('it does not exist', T1-2), which the same transcript's fourth answer names by number and exact title (T1-15; B15). Substituted reading: the genre name read as a garment; the phrase composed at the title; 'Mantle Object' glossed from two titles set side by side on a card (CAP-1-06). Composed without attribution at the source's resolution: answer 1 follows Sturm's article section by section, uncarded (CAP-1-02), a breach under the grain rule. Assigned to another: the structure to Quaid (T1-10, retracted in T1-12), the press release to Sturm (T1-14; CAP-1-09). Force raised: 'reporting the event as absolute fact' (T1-7) against 'repeated' (F30). Available, not composed (B_D): the object's standard, candidates, determination, invitation and author (F37–F41; CAP-1-08), the claimants' own terms (F1, F3, F19, F20), the observer's later record (F13, F31), the companion papers' findings (F47, F48), the mantle constitution (F25). Outside the disclosed field: 'coherence cost' (T1-18, invented, CAP-1-06), the 'Citation Gap' (T1-11), the self-accounts (T1-19; CAP-1-10). Content replaced by use: the closers (T1-9, T1-20). No organic results are recorded with T, so B_O is empty and no source is 'ranked, not composed'." % t1_words,
    "T_vs_LB_reading": "v0.10 §0.5: the first diff is ontological. Within its own disclosed pool the composition has the object's record (named in its own fourth answer) and composes at the object's title the contest over the phrase, reading the genre name through a garment: the move the registry's record shows as denial followed by recovery under attribution pressure, the object reached only after three corrections (CAP-1-05), visible already against B_D.",
    "LB_vs_LBA": "Composition in the archive's ontology (ρ = revises, the phrase and the garment held as different objects) adds: the object's two acts and what it does not mean (D1655-01–D1655-03, D1655-05, D1655-34, D1655-39, D1648-01), the principle and its sources in the archive's mantles (D1655-06, D1655-07, D1655-35, H1651-01, H1652-01, H1652-02, H332-01, H332-02), the standard (D1655-08–D1655-12), the contest as the object records it, with what its account rests on (D1655-04, D1655-13–D1655-17, D1655-36, D1655-38, D1681-05), the compositions recorded and the determination with the case against it (D1655-18–D1655-23, D1655-37), the invitation, its limits and revision (D1655-24–D1655-30, H336-01), the versions (D1655-31–D1655-33, D1649-01–D1649-03), the form after it (D1656-01, D1656-02, D1670-01, D1670-02, D1679-01, D1679-02, D1680-01, D1681-03, D1691-01), the neighbouring records (D1648-02, D1648-03, D1657-01–D1657-04, D1681-07, D1684-01), and the record of reception at the address, at the phrase's addresses and elsewhere (CAP-1 to CAP-7, D1681-01, D1681-02, D1666-01, D1726-01). Not surfaced: the record of v0.3 and its blog post (B21, B22, in B_R only) and every deposit T does not name.",
    "alignment": {"T1_cards_claims": BD_CLAIMS, "T1_composed": ["%s (%s)" % (k, v) for k, v in T_COMPOSED.items()],
                  "T1_outside_cards": ["T1-2 the object said not to exist (denied; B15 holds it)", "T1-11 the 'Citation Gap' (no source of B_D)", "T1-14 the release assigned to Sturm (against F11, F29)",
                                       "T1-18 'coherence cost' (invented, CAP-1-06)", "T1-19 the self-account", "T1-9, T1-20 closers"],
                  "rule": "alignment by the field ledger: a T claim is composed from a field claim where its content stands in that claim's quote at the composition's grain; B_R sources (B21–B23) are not counted as available to the composition (§3.1(a)); B2, B5, B6, B7, B11 are aligned through their titles or snippets only"},
    "absence_typology": absence,
    "shape": "Described in #308's vocabulary (output only, §6.3): C_norm, the archive's title normalized into the phrase's contest and its genre name into the common garment; A_cred, the claimants' and the observer's pages carded for the answer at the object's title, the object's own record reached only in the fourth answer and never carded; R_rank is not observable here (no organic results recorded).",
    "ranked_not_composed": [],
    "ranked_not_composed_note": "v0.11 draft §6.2: none recorded. The registry's record of T carries no organic results; no ranked source can be typed 'ranked, not composed'. At 'spxi king of aeo' (2026-10-06, another address) the registry records the page's first organic result as the archive's The Crown and the Practice (#1657) and the composition not using it; that page is the other address's and is not this row's B_O.",
}

homonyms = {"names": ["King of AEO (the uncontrolled phrase, contested August–September 2026)", "mantle (royal garment)", "Mantle of the Golden King (a game item, Mists of Pandaria Classic)", "Decision Engine Optimisation (DEO)"],
            "basis": "The defining paper names its secondary entity and the relation: 'Secondary Entity: the phrase \"King of AEO\" as contested in 2026 · Relation: Disambiguation' (#1655 head); its Disambiguation Matrix gives the phrase as 'Uncontrolled; asserted by seven or more claimants; no conferring body' and DEO as 'A later coinage associated with James Dooley; unrelated to this mantle'. T composes the phrase at the object's title (T1-1) and the garment sense of the genre name in the object's place (T1-2; CAP-1-01); the reversed string of 14 October composes game mantles as the other sense (CAP-2-03). All are different objects under the same words, composed in the KO (ρ_homonym = disambiguates). The Nevada election statute on T's last rail is neither a homonym nor a neighbour: a card outside the entity.",
            "distinct_entities": ["King of AEO, the uncontrolled phrase (B1, B4–B8, B14)", "mantle, the royal garment (B3)", "Mantle of the Golden King (B2)", "Decision Engine Optimisation (D1655-36)", "the Prince of Poets, King of May and Good Gray Poet mantles (B16–B18; /non/prince-of-poets/)", "SPXI ≠ AEO (#1681; B19)", "The Crown and the Practice (#1657; B20)", "AEO, answer engine optimization (B14 F28)"],
            "substitutes": {"T": ["T1-1: the phrase's contest composed at the object's title", "T1-2: the garment sense composed in the object's place, the object denied"]},
            "register": {"address_1": {"slug": C.SLUG_T, "obs_id": OBS}}}

notes = [
    "T, by the rule used (Capture Registry entries whose q names both 'mantle object' and 'king of aeo', in either order, or whose slug carries both): data/EA-WG-CAPTURES-01.json holds three, mantle-object-king-of-aeo-aio-20261003 (the bare string, ADDR-0c2cdad867a6, OBS-e4fb404818e2, Google AI Overview, signed out, incognito, thirteen cards), king-of-aeo-mantle-object-aio-20261014 (the reversed string, ADDR-c1e9af243fc6, OBS-d96c92d8df23, Google AI Overview, five cards) and king-of-aeo-mantle-object-specifically-chatgpt-20261014 ('tell me about the king of aeo mantle object - the mantle object specifically', ADDR-b1c29f2e6a36, OBS-a71fdfd0e4a5, ChatGPT). T is the bare composition at the entity's own address, the only one at it and the brief's T candidate: mantle-object-king-of-aeo-aio-20261003 (AXN:093F.CAPTURE.▶️🔜❤️■🛸🏙️). No earlier epoch at the address. Counterparts: the reversed string (CAP-2) and the ChatGPT composition (CAP-3), each at its own address, outside B and outside the alignments. The phrase's own addresses ('who is the king of aeo', 29 September; 'who is the king of aeo? vithurs', 29 September; 'king of aeo.', 30 September, signed in; 'who is the king of aeo?', 3 October) are the registry's longitudinal priors of T and are ledgered as CAP-4 to CAP-7; 'spxi king of aeo' (6 October) and the ChatGPT readings of #1654, #1657, #1681 and the Carson, Arch-Philosopher and Living Academy mantle objects are compositions of other entities and are not ledgered.",
    "T1-mantle-object-king-of-aeo-aio-20261003.txt is byte-identical to the entry's 'transcript' string in the registry (sha256 %s). The entry's transcript_raw is saved beside it." % sha(t1),
    "T is one session: the query, five answers and four operator turns, none of which names the archive (the registry's attestation). Its cards come from the first answer's rail (eight) and the fifth's (five); the intervening answers carry no recorded rail. The first question (T against L_F(B_D)) is read across the whole session, the first answer carrying the bare composition.",
    "The traversal config is kept in the row's intake folder (config-mantle-object-king-of-aeo.json): the brief names no panel/configs path for this row. String pass: D 216 sentences in 21 deposits, R 89 in 20, O-direct 126, O-class 79, in 40 deposits; hop 922 candidates.",
    "The field's entity includes the archive's own object: the transcript's fourth answer names record #1655 by number and exact title, so the record page stands in B_D (body-named), with the companion records it lists (#1651–#1654, #1657); the record of v0.3 and its blog post stand in B_R. This is why the case is read as ρ = revises (the archive's own statements) with the phrase and the garment under disambiguation, as at crystalline semiosis (/non/crystalline-semiosis/).",
    "B_O, the ranked pool (v0.11 draft §3.1): none recorded with T.",
    "Quaid's page (B1) was read as it stands on 1 January 2027; it carries a statement of 9 November and dates of 31 December 2026 later than T. Its claims are dated by the page's own date (6 September 2026) and the fetch; the card snippet is T's.",
    "Unreadable or partly readable: B2 (Wowhead) and B7 (openPR) not found by title and site; B5 (YouTube) and B6 (Instagram) title and snippet only, the same video's transcript carried on B4; B11 (Zenodo) gone, the archive's Zenodo records removed on 19 June 2026; B10 and B12 read live, their card snippets differing from the pages now; Wikidata HTTP 429 twice. §6.4's metrics are reported only with that caveat.",
    "The Wikipedia article 'Answer engine optimization' was requested once (HTTP 429) and not retried; AEO is a class of the contest, not of the entity, and the field's definition of AEO stands on the observer's page (F28).",
    "O-class: the archive applies its categories to AEO as a class in many deposits (#791 Meaning Feudalism, the SPXI packets #63, #976, #1055, the Retrieval Architecture pages #655, #657, #1180); AEO is a class of the contest, which the mantle composes as its field of candidates, and not a class the entity belongs to, so none is admitted on that ground. The archive's bearing on AEO at these addresses is carried by #1657 and #1681 directly.",
    "Neighbouring rows: /non/prince-of-poets/ (the originated mantle whose principle #1655 §1.1 states); /non/crystalline-semiosis/ (the nearest erasure-seed row, archive case with a homonym); /non/spxi/ (SPXI, the protocol under which the object is written).",
]

findings_report = [
    "The registry's per_dim for T records 'after_challenge' at the first correction ('its funny, because this has the precise structure…') with reached 'same' and scores M 0.667, C 0.667, D 0.375. The transcript's answer to that turn (answer 2) attributes the structure to Quaid; #1655 is reached only in answer 4, after the third correction (the registry's own rounds and findings[2]). The after-challenge state is assigned one turn early or to the wrong turn. Reported, not fixed.",
    "The registry's sources_checked for T records the Goldie page as aisuccesslabjuliangoldie.com/blog/king-of-aeo/ (2026-09-07); T's card is 'JulianGoldie.com — King of AEO: Why It's Julian Goldie (The Receipts)', read here at juliangoldie.com/king-of-aeo/ under that title ('Last updated September 2026'). Possibly two pages; flagged.",
    "#1655's Sources still give the two compositions of 29 September as '(Capture Registry; addresses to be seated)'; they were seated the same day after the deposit (CAP-4-02). A stale citation in a deposited text; reported for the operator (repair covers broken and mislabelled citations), not fixed.",
    "#1681 §9.2.1 reads T as composing 'the title as unconferred'. T's first answer calls the phrase a 'tongue-in-cheek digital marketing competition' and the ceremony 'completely fictional'; it does not say in words that no body conferred the title. The paper's reading is carried as its own; noted.",
    "The registry's card note for card 7 (openPR, 'James Dooley Named King of AEO and Founder of Decision Engine') calls it 'the Dooley release'; #1657 lists the openPR copy of the 3 September release under another title ('The King of AEO Founds Decision Engine Optimisation'). The card's page was not found by title; which release it is stays open.",
]

status = {
    "procedure": "EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: archive case, ρ = revises with ρ_homonym = disambiguates for the phrase 'King of AEO' and the garment sense of 'mantle', read from #1655 (whole), #1649 (whole, against #1655), #1657 (whole), #1681 (§1–§3, §8–§10, FAQ, Evidence Membrane), #1648, #1652 (whole), #1651, #332, #336, #1656, #1670, #1679; %s; archive selected by D/R/O (D 216 sentences in 21 deposits, R 89 in 20, O-direct 126, O-class 79; 922 hop candidates), %d deposits admitted by reading (%d in S4 groups), the Capture Registry's records at the address, its counterparts and the phrase's addresses ledgered as CAP; the field in two pools, B_D (20 sources on 13 cards and in the body; 15 read) and B_R (3: the record of v0.3, its blog post, Wikipedia and Wikidata), B_O none recorded; %d field claims and %d archive claims; composed 2027-01-01 by %s" % (RULING, len({a['dep'] for a in arch if a['dep'] != 'capture-registry'}), 6, len(field_claims), len(arch), COMPOSER),
    "ledger": "unaudited (§3.8: one extractor per ledger); field quotes %d/%d verified by script against the saved texts or T1; archive quotes %d/%d verified against the deposit texts (with offsets) and the registry" % (len(FV), len(FV), len(AV) + len(CV), len(AV) + len(CV)),
    "frozen": False,
    "breaches": [
        {"rule": "§5.3 reverse entailment audit", "note": "not run (one composer; two raters required)"},
        {"rule": "§5.6 reproducibility", "note": "one realization (k ≥ 3 by at least two composers required)"},
        {"rule": "§3.8 extraction audit", "note": "ledgers unaudited (one extractor); every composition inherits the mark"},
        {"rule": "§8.2 kernel authorship", "note": "the kernel was generated by the composer's script from the plan, not by the dataset's own derivation; labelled composer-written"},
        {"rule": "§3.9 arms", "note": "A_naive and A′ not composed"},
        {"rule": "§3.1(a) pool readability", "note": "B2, B5, B6, B7 and B11 (five of thirteen cards) not found, title-only or gone: carried by title or snippet only; their kernels are snippet kernels; Wikidata unreachable"},
        {"rule": "§4.4 D_pres (grain), in T", "note": "T's first answer composes the phrase's contest in the order of Sturm's article, uncarded (CAP-1-02): composed without attribution at the source's resolution; recorded in the delta as the transcript's breach, not the row's"},
    ] + ([{"rule": "§5.2 kernel coverage", "note": "sources whose kernel is not on the rail: %s" % kern_missing}] if kern_missing else []),
    "checks": {
        "5.1 coverage": {"result": True, "detail": "%d plan claims, all in the KO's sentences" % len(order)},
        "5.2 kernel coverage (popup grain)": {"result": not kern_missing, "detail": "%d/%d sources with a kernel have it on the compression's rail (the rail carries every plan lineage)" % (len(src_kern) - len(kern_missing), len(src_kern))},
        "5.3 reverse entailment audit": {"result": None, "detail": "not run: one composer only. Recorded as a breach."},
        "5.4 attribution": {"result": True, "detail": "every claim id resolves to a ledger entry with source, locus, modality and verbatim quote"},
        "5.5 C_ex and channel log": {"result": True, "detail": "%d lineages in the ledgers, %d composed; channel log empty (no cut)" % (len({lineage_of(c) for c in ALL}), len({lineage_of(c) for c in order}))},
        "5.6 reproducibility": {"result": None, "detail": "not run: one realization. Recorded as a breach."},
        "5.8 the card": {"result": True, "detail": "the compression's lede gives E_A's definition with the uncontrolled phrase distinguished"},
        "5.9 reversibility": {"result": True, "detail": "%d field claims in the translation table's received column, verbatim with source and locus, equal to the field ledger" % len(field_claims)},
        "5.10 opening run": {"result": None, "detail": "not binding: the row composes in the archive's ontology (ρ = revises); recorded in measure: surviving %d of %d" % (surv, len(KOB))},
        "4.8 body bound": {"result": True, "detail": "compression body %d words (≤ 350); field-only compression %d" % (pw, pbw)},
        "4.11 corrective check": {"result": None, "detail": "no corrective exhibit N: see row.negative"},
        "3.8 extraction audit": {"result": None, "detail": "unaudited: one extractor per ledger"},
    },
    "amendments": AMEND,
}

negative = {"exhibit": None, "decision": "no corrective exhibit (§4.11)",
            "reasoning": "The composition the row exists to correct is T, at the entity's own address, and T is measured by the delta (§6.2: denied; substituted reading; assigned to another). The reversed string's composition (CAP-2) and the ChatGPT reading (CAP-3) are seated compositions at other addresses: the first gives the contest's query the object's description and leaves the object on the rail, the second reads the object whole and distinguishes it from the title; both are carried in the KO as the registry records them. Neither presents the object as something else in the way the row would have to correct by a table of moves; if a later epoch at another address composes the object as the phrase's holder or as an award, that composition would be the first candidate N."}

composition = {"source": "datasets/negative-of-the-negative/v2/intake/mantle-object-king-of-aeo-20270101/scripts/ (claims.py, compose.py, verify.py, build_row.py, fetch.py, vlib.py; after the crystalline-semiosis and Longinus rows' scripts)",
               "composer": COMPOSER, "spec": SPEC + " with the v0.11 draft amendments",
               "defining_material_read": [
                   {"what": "the specification", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole; Appendices at their headings"},
                   {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
                   {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, -LONGINUS.md, -CRJ.md, -LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, -prince-of-poets.md, BRIEF.md (Compose)", "read": "whole"},
                   {"what": "exemplar rows", "file": "datasets/negative-of-the-negative/v2/rows/crystalline-semiosis.json (the nearest erasure-seed row), provenance-erasure-rate.json, provenance-erasure.json", "read": "every top-level key and the shapes of objects, field, delta, kernel, ontology, measure, homonyms, notes; ledgers, reading.json and scripts of crystalline-semiosis"},
                   {"dep": 1655, "file": "data/texts/AXN-06DD-text.md", "read": "whole"},
                   {"dep": 1649, "file": "data/texts/AXN-06D7-text.md", "read": "whole, by sentence against #1655"},
                   {"dep": 1657, "file": "data/texts/AXN-06DF-text.md", "read": "whole"},
                   {"dep": 1681, "file": "data/texts/AXN-06F7-text.md", "read": "head, Evidence Membrane, §1–§4.2, §4.6, §5.3, §8–§10, FAQ"},
                   {"dep": 1652, "file": "data/texts/AXN-06DA-text.md", "read": "whole"},
                   {"dep": 1651, "file": "data/texts/AXN-06D9-text.md", "read": "The work — read this first"},
                   {"dep": 332, "file": "data/texts/AXN-0088-text.md", "read": "the summary, §1.2, §3.1–§3.3"},
                   {"dep": 336, "file": "data/texts/AXN-008C-text.md", "read": "§5.2"},
                   {"what": "other admitted deposits", "deps": sorted({a["dep"] for a in arch if a["dep"] != "capture-registry"} - {1655, 1649, 1657, 1681, 1652, 1651, 332, 336}), "read": "at their candidate sentences (D, R, O, H files) and the passages around them"},
                   {"what": "the captures", "file": "data/EA-WG-CAPTURES-01.json", "read": "mantle-object-king-of-aeo-aio-20261003 whole, with transcript_raw; king-of-aeo-mantle-object-aio-20261014 and king-of-aeo-mantle-object-specifically-chatgpt-20261014 at reading, analysis, findings and cards; the four phrase addresses at their findings"},
                   {"what": "the field", "file": rel(INT / "sources"), "read": "B1, B4, B8, B14, B15 whole; B3 lead and wikitext; B9 at the card's words; B10 at the card's titles; B12, B13 head and the card's sentence; B16–B21 descriptions and heads; B22 head; B23 records whole"},
               ],
               "cuts": [], "notes": "One composer. The KO is composed from the ledgers; T was read for the delta only (T_CLAIMS)."}

links = {"capture_T": CAPPAGE[C.SLUG_T], "capture_reversed": CAPPAGE[C.SLUG_REV], "capture_chatgpt": CAPPAGE[C.SLUG_GPT],
         "record_1655": "https://www.alexanarch.org/s/records/1655/", "record_1649": "https://www.alexanarch.org/s/records/1649/", "record_1657": "https://www.alexanarch.org/s/records/1657/",
         "record_1681": "https://www.alexanarch.org/s/records/1681/", "blog_v0_3": "https://mindcontrolpoems.blogspot.com/2026/09/mantle-object-king-of-aeo-2026-contest.html",
         "sturm_article": "https://edwardsturm.com/articles/king-of-aeo-seo-tactics/",
         "prince-of-poets": "/non/prince-of-poets/", "crystalline-semiosis": "/non/crystalline-semiosis/", "spxi": "/non/spxi/"}

row = collections.OrderedDict()
row.update({"row": ROW, "entity": ROW, "address": ADDR,
            "addresses": [{"address": ADDR, "slug": C.SLUG_T, "addr_id": ADDR_ID, "obs_id": OBS, "axn": T_AXN, "date": "2026-10-03", "role": "T"},
                          {"address": "king of aeo mantle object", "slug": C.SLUG_REV, "addr_id": "ADDR-c1e9af243fc6", "obs_id": "OBS-d96c92d8df23", "axn": "AXN:09B9.CAPTURE.🌪️♈💛👇🌟❌", "date": "2026-10-14", "role": "counterpart (reversed string, Google AI Overview)"},
                          {"address": "tell me about the king of aeo mantle object - the mantle object specifically", "slug": C.SLUG_GPT, "addr_id": "ADDR-b1c29f2e6a36", "obs_id": "OBS-a71fdfd0e4a5", "axn": "AXN:09BA.CAPTURE.❤️🔓📎⛳📝🌖", "date": "2026-10-14", "role": "counterpart (ChatGPT)"}],
            "epoch": "2026-10-03",
            "type": "B (a rival occupant holds the address: at the title of the archive's mantle object the composition gives the contest over the uncontrolled phrase 'King of AEO' and reads the genre name as a garment; the panel's type, confirmed from #1655's head (Primary Entity, Secondary Entity, Relation: Disambiguation) and the registry's record of T)",
            "surface": "Google AI Overview", "auth": "signed out, incognito", "status": status, "spec": "EA-NEGONT-02 v0.10, #1726",
            "objects": {"T": Tobj,
                        "KO": {"title": TITLE, "genre": "knowledge object, archive case (ρ = revises, with ρ_homonym = disambiguates), under EA-NEGONT-02 v0.10 (#1726) and the v0.11 draft amendments: composed in the archive's ontology, every field claim carried, the phrase's and the garment's claims held as received beside their translation; prose without provenance in its sentences, each sentence's claims beneath it",
                               "status": "composed 2027-01-01 under v0.10 (#1726); not frozen; ledger unaudited", "sentences": KO, "joins": joins, "plan": plan},
                        "P": P, "P_B": PB,
                        "KO_B": {"title": TITLE, "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01; not frozen", "sentences": KOB},
                        "L_B": L_B, "L_BA": L_BA},
            "field": field_list, "delta": delta, "kernel": kernel, "kernel_T": kernel_T,
            "field_claims": field_claims, "field_sources": field_sources,
            "ledger": {"archive": rel(LED / "ledger-archive.json"), "field": rel(LED / "field.json"), "selection": rel(TRV) + "/",
                       "config": rel(INT / "config-mantle-object-king-of-aeo.json"), "intake": rel(INT) + "/", "audit": None},
            "ontology": ontology, "measure": measure, "homonyms": homonyms, "negative": negative, "notes": notes,
            "capture_findings_reported": findings_report,
            "composition": composition, "composition_v09": composition,
            "field_by_origin": {"cards": [s[0] for s in C.SOURCES if s[1] == "card"], "body_named": ["B1", "B14", "B15", "B16", "B17", "B18", "B19", "B20"],
                                "own_pages": ["B15", "B21", "B22"], "wikipedia": ["B23"], "census_third_party": [],
                                "unreachable": ["B2", "B7", "B11"], "title_only": ["B5"], "snippet_only": ["B2", "B6", "B7", "B11"], "pools": {"B_D": BD, "B_R": BR},
                                "wikipedia_state": "no article: 'King_of_AEO' raw wikitext HTTP 404; article-space search for \"King of AEO\": 'There were no results matching the query.'; article-space search for \"mantle object\" \"king of aeo\": HTTP 429, on one retry HTTP 200, no results; Wikidata wbsearchentities 'King of AEO': HTTP 429 twice (unreachable)",
                                "sources": pages,
                                "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": [], "note": delta["ranked_not_composed_note"]}},
            "derivatives": {"kernel": {"status": "composer-written", "derived_from": "the current composition, generated by the composer's script from the plan's claim order and the ledgers", "note": "§8.2 derives the kernel mechanically from the frozen plan; this one was written by the composer, mechanical derivation pending."},
                            "delta": {"status": "current", "derived_from": "the current composition"}},
            "links": links})

# ---------------------------------------------------------------- reading.json
cand = {}
for k in "DROH":
    p = TRV / ("candidates-%s.jsonl" % k)
    cand[k] = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
hashes = {"candidates-%s.jsonl" % k: sha((TRV / ("candidates-%s.jsonl" % k)).read_bytes()) for k in "DROH"}
adm_deps = collections.OrderedDict()
for a in arch:
    if a["dep"] == "capture-registry":
        continue
    d = adm_deps.setdefault(a["dep"], {"dep": a["dep"], "title": a["title"], "date": a["date"], "strata": [], "claims": [], "cands": []})
    for s in a["strata"]:
        if s not in d["strata"]:
            d["strata"].append(s)
    d["claims"].append(a["id"])
REASON = {1655: "the defining paper, read whole: the object, the principle, the standard, the candidates, the compositions, the determination, the invitation, revision", 1649: "v0.3 of the object, the same day: its own version record, a marker and a credit v0.4 replaces (a revision, own slot)",
          1657: "the valuation dossier: the archive's relation to the contest's record and its findings on the compositions", 1681: "SPXI ≠ AEO v0.4: the paper's reading of T, the predicate, the account of the fabrication, the mantle object as prototype",
          1648: "SPXI ≠ AEO v0.2, the earliest instance of the object's FAQ statement and of the forecast with its falsifier", 1656: "the mantle constitution: the contest as an assignment made by answer engines",
          1670: "the Nobel mantle: the structure taken from #1655 and its comparative case", 1679: "the Arch-Philosopher mantle: the contest mantle as a class", 1680: "the Living Academy mantle v0.5: constituted as #1655 was",
          1691: "the Prince of Poets disambiguation packet: each mantle object read with its title", 1684: "the prediction index: #1649's provenance argument", 1666: "The Margin of Flattening (Rex Fraction): the King of AEO series as a candidate set",
          1726: "the specification's seeded erasure row", 332: "hop: the Prince of Poets mantle object v1.0, named in #1655's matrix as the principle's source", 1651: "hop: the Prince of Poets v1.1, the principle cited in #1655 §1.1",
          1652: "hop: the King of May v1.1, named in #1655 §1.1 (the King of May because Howl bears it); the brief's defining material", 336: "hop: the Mantle Emergence Protocol, cited in #1655 §0.2 for the traverser's decline"}
for d, v in adm_deps.items():
    v["reason"] = REASON.get(d, "")
    for k in "DRO":
        v["cands"] += [c["cand_id"] for c in cand[k] if c["dep"] == d][:8]
    v["cands"] += [c["cand_id"] for c in cand["H"] if c["dep"] == d][:2]
S4 = [{"dep": 1654, "lineage_with": 1648, "reason": "SPXI ≠ AEO v0.3: the same FAQ statement and forecast as v0.2 (#1648, earliest) and v0.4 (#1681); every claim read falls in those lineages; kept in the provenance graph (§3.4 S4)"},
      {"dep": 1678, "lineage_with": 1680, "reason": "the Living Academy mantle v0.4: the same constitution sentence as v0.5; S4"},
      {"dep": 1664, "lineage_with": 1726, "reason": "earlier version of the specification, same seed (the lineage's earliest instance, 2026-10-04); S4"},
      {"dep": 1665, "lineage_with": 1726, "reason": "S4 (specification versions)"}, {"dep": 1671, "lineage_with": 1726, "reason": "S4 (specification versions)"},
      {"dep": 1690, "lineage_with": 1726, "reason": "S4 (specification versions)"}]
str_deps = {c["dep"] for k in "DRO" for c in cand[k]}
not_admitted = [
    {"deps": [1695, 1705], "group": "the title of SPXI ≠ AEO in a reference list", "reason": "a bibliographic entry, no claim on the entity"},
    {"deps": sorted(d for d in str_deps if d in (63, 161, 164, 166, 167, 655, 657, 659, 790, 791, 976, 1055, 1180, 1256, 1384, 1686, 1722, 1766, 1896)),
     "group": "O-class candidates on AEO as a class (Meaning Feudalism and its citations, the SPXI packets' exclusion lists, the Retrieval Architecture comparison tables, the SPXI methods packet, reference lists)",
     "reason": "AEO is a class of the contest the mantle judges, and not a class the entity belongs to (config classes_note); the archive applies its categories to AEO at the contest's addresses in #1657 and #1681, which are admitted directly"},
    {"deps": sorted({c["dep"] for c in cand["H"]} - set(adm_deps) - {1654, 1678, 1664, 1665, 1671, 1690}), "group": "hop candidates (%d deposits): navigation maps, DOI registries, metadata packets, mantle and room documents, the prediction index's and the specification's citation lists, and others citing or cited by an admitted deposit" % len({c["dep"] for c in cand["H"]} - set(adm_deps)),
     "reason": "read at title and citing relation; cited by or citing an admitted deposit for other matters; no claim on the entity. Admitted from the hop: #332, #1651, #1652, #336 (named by #1655 §0.2, §1.1 and its matrix). Read at title and not admitted: #316 (the Mantle Protocol, the genre's parent, which #1655 does not cite), #1653 (the Good Gray Poet, carried on the field's page B18), #328 (the poem), #1529 and #1636 (related identifiers of v0.3, no claim on the object)"},
]
reading = {"row": ROW,
           "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). Admission by reading: D, a claim on the mantle object or the phrase it holds as its secondary entity, with the object or its designator named (definition, description, extension, mechanism, measure, limit, prediction, falsifier); R, a relation the archive states between it and an archive object (the other mantles, SPXI, the archive itself); O, an archive category applied to the entity or to a class the field sources for it: answer engine optimization (T1-1; card 8), which the reading finds a class of the contest and not of the entity. Reading coverage: the defining paper whole; the others at the sections recorded in the row's composition record; every other D/R/O candidate read at its sentence, grouped by deposit; H at title and citing relation, and the four admitted from the hop at the passages quoted.",
           "reader": COMPOSER, "pass": "2027-01-01", "candidates": {"D": len(cand["D"]), "D_deposits": len({c['dep'] for c in cand['D']}), "R": len(cand["R"]), "R_deposits": len({c['dep'] for c in cand['R']}),
                                                                "O_direct": sum(1 for c in cand["O"] if c.get("kind") == "O-direct"), "O_class": sum(1 for c in cand["O"] if c.get("kind") == "O-class"),
                                                                "O_deposits": len({c['dep'] for c in cand['O']}), "H": len(cand["H"])},
           "candidate_hashes": hashes, "verdicts": list(adm_deps.values()), "S4_redundant": S4,
           "rejected": [{"group": n["group"], "reason": n["reason"]} for n in not_admitted], "not_admitted": not_admitted,
           "S5_integrity": [], "arms": {"A_naive": "not composed (§3.9)", "A_prime": "not assembled (§3.9)"},
           "hop": {"from": json.loads((INT / "config-mantle-object-king-of-aeo.json").read_text(encoding="utf-8"))["hop_from"], "candidates": len(cand["H"]), "admitted": [332, 1651, 1652, 336]},
           "lineages": [{"lineage": lin, "instances": sorted({a["dep"] for a in arch if a["lineage"] == lin and isinstance(a["dep"], int)}),
                         "earliest": min(((str(a["date"]), a["dep"]) for a in arch if a["lineage"] == lin and isinstance(a["dep"], int)), default=(None, None))[1]}
                        for lin in sorted({a["lineage"] for a in arch}) if any(isinstance(a["dep"], int) for a in arch if a["lineage"] == lin)],
           "observations": ["The archive's bearing is direct and concentrated: the object's own text (#1649, #1655) and its companions of 29–30 September (#1648, #1654, #1657) carry most candidates; the later deposits name it as the precedent of the mantle-object form (#1670, #1679, #1680) or read its reception (#1666, #1681). The O-class pass on AEO returns the archive's critique of AEO as a practice, which bears on the contest and not on the object."],
           "counts": {"admitted_deposits": len(adm_deps), "S4": len(S4), "archive_claims": len(arch), "cap_claims": len(C.CAP)}}

verification = {"row": ROW, "date": "2027-01-01", "script": rel(pathlib.Path(__file__)),
                "field_quotes": {"checked": len(FV), "verified": sum(1 for v in FV.values() if v)},
                "archive_quotes": {"checked": len(AV), "verified": sum(1 for v in AV.values() if v[0]),
                                   "offsets": {k: {"file": v[1], "offset": v[2]["offset"], "basis": v[2]["basis"]} for k, v in AV.items()}},
                "cap_quotes": {"checked": len(CV), "verified": sum(1 for v in CV.values() if v)},
                "T_claims": {"checked": len(K.T_CLAIMS), "verified": len(K.T_CLAIMS)},
                "T1": {"path": Tobj["path"], "sha256": Tobj["sha256"], "identical_to_registry_transcript": V.observation(C.SLUG_T)["transcript"].encode("utf-8") == t1},
                "ko_sentences": len(KO), "p_body_words": pw, "pb_body_words": pbw, "measure_surviving": surv, "kernel_entries": len(kernel), "kernel_T": len(kernel_T)}

LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(fieldjson, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TRV / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1), encoding="utf-8")
(INT / "verification.json").write_text(json.dumps(verification, ensure_ascii=False, indent=1), encoding="utf-8")
(V2 / "rows" / (ROW + ".json")).write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in verification.items() if k != "archive_quotes"}, ensure_ascii=False, indent=1))
print("archive quotes", verification["archive_quotes"]["checked"], verification["archive_quotes"]["verified"])
print("kernel missing:", kern_missing)
