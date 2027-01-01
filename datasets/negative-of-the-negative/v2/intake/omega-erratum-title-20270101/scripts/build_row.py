"""Build the /non row omega-erratum-title (2027-01-01) from claims.py and compose.py: verify every quote, write the two
ledgers, the reading record, the verification record and the row. After intake/crystalline-semiosis-20261231/scripts/
build_row.py, rewritten for this row. Writes only under the row's four paths.
   /tmp/py312/python3 -I build_row.py"""
import json, hashlib, pathlib, re, sys, difflib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import vlib, claims as C, compose as K, verify as V

ROOT = vlib.ROOT
ROW = "omega-erratum-title"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INT = V2 / "intake/omega-erratum-title-20270101"
LED = V2 / "ledgers" / ROW
TRV = V2 / "traversal" / ROW
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
SPEC = "EA-NEGONT-02 v0.10 (#1726)"
AMEND = ("v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: "
         "\"yes. disambiguates.. adopted on all\": ρ = disambiguates (§1.2a), the ranked pool B_O (§3.1) and the absence type 'ranked, not composed' (§6.2) applied; "
         "ρ = substitution (proposed 2027-01-01 00:33 EST) read and not needed here")
RULING = ("Brief BRIEF-NEW-ROWS-20270101-WAVE2.md (the operator, 2027-01-01 14:49 EST: \"yup, lets do six rows and work through the whole suggested batch "
          "through received works and loci\"), under BRIEF-NEW-ROWS-CONTESTED-BASINS.md (2026-12-31 23:26 EST); keyed to the entity and its sources wherever the "
          "entity was composed (ruled 2026-10-07 and 2026-11-25: \"for /non composition we need the entity and its sources to compose against, not the address\")")
ADDR = "the Ω erratum"
ADDR_ID = "ADDR-59d3cea73a28"
OBS = "OBS-4acd9fa79438"
T_AXN = "AXN:0FEF.CAPTURE.🏁⚫△🎻👐💥"
RESOLVER = "a later capture at \"the Ω erratum\" (ADDR-59d3cea73a28) on Google AI Overview, seated in the Capture Registry (§8.3)"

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
SRC_DATE = {"B1": "2027-01-01", "B2": "2026-08-15", "B3": "2027-01-01", "B4": "2027-01-01", "B5": "2026-08-15", "B6": "2027-01-01",
            "B7": "2027-01-01", "B8": "0150", "B9": "0040"}

# ---------------------------------------------------------------- field ledger
field_claims = collections.OrderedDict()
for fid, src, locus, q, claim, mod, kind, kern, const, lin, date in C.FIELD:
    S = SRC[src]
    field_claims[fid] = {"source": src, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": True,
                         "checked_against": FV[fid] + " (whitespace and quotation marks normalised; ' … ' parts each checked)"}

field_list, pages = [], []
for sid, origin, pool, card, desc, files, fids, readable, role in C.SOURCES:
    frs = [dict(recs[f], id=f) for f in fids if f in recs]
    fsum = "; ".join("%s HTTP %s" % (r["id"], r["http"]) for r in frs) or ("seated original, read from the repository" if origin == "seated_original" else "not fetched")
    filerec = {}
    for f in files:
        p = V.src_path(f)
        b = p.read_bytes()
        filerec[f] = {"path": rel(p), "sha256": sha(b), "bytes": len(b)}
    field_list.append({"id": sid, "card": card, "fetched": "%s; %s" % (origin, fsum), "origin": origin, "pool": pool})
    pages.append({"id": sid, "origin": origin, "pool": pool, "role": role, "card": card, "description": desc,
                  "readable": readable, "files": filerec, "fetch_records": frs, "names_operator": sid in ("B1", "B2", "B5"),
                  "names_archive": sid in ("B1", "B2", "B5"), "claims": [k for k, v in field_claims.items() if v["source"] == sid]})

field_sources = {s[0]: s[3] for s in C.SOURCES}
T_ENTRY = V.observation(C.SLUG_T)
B_O = [{"n": o["n"], "site": o["site"], "url": o["url"], "title": o["title"], "snip": o["snip"], "rel": o["rel"],
        "archive_or_entity_site": False} for o in T_ENTRY["organic_results"]]
B_O_IMAGES = ["Erratum Meaning and Definition — CASRAI (CASRAI)", "Erratum - Wikipedia (Wikipedia; B7 in B_R)", "Card Errata:Constellar Omega - Yugipedia (Yugipedia)",
              "😎 Erratum Meaning - Errata Definition - Erratum Defined - Erratum Examples - Erratum - Errata (YouTube)"]
pools = {"B_D": [s[0] for s in C.SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in C.SOURCES if s[2] == "B_R"], "B_O": ["O%d" % o["n"] for o in B_O],
         "rule": "v0.10 §3.1(a) with the v0.11 draft §3.1: B_D, every card on T's rail and every source its body names (T has no card: B_D is the body's names, the venue B1 and the archive's record B2 located by the exact names T gives, and the two homonyms its parenthetical names, B3 and B4); B_R, the entity's own pages (the v1.0 record B5), the record of Wikipedia's absence (B6), the article on the genre word (B7), and two received texts of the title's phrase seated in the archive's originals library (B8 Maximus, B9 Philo); B_O, the eight ordinary results beneath the composition, all external, and the image strip"}
fieldjson = {"row": ROW, "address": ADDR, "addresses": [ADDR], "extracted": "2027-01-01",
             "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
             "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline findings, stated limits and falsification conditions; quotes verbatim from the saved texts (tag-stripped HTML or raw wikitext), the seated originals, or the fetch records for absent pages, whitespace-normalised for the check, multi-part quotes joined by ' … ', each part checked; %d/%d verified by script" % (len(FV), len(FV)),
             "pools": pools,
             "B_note": "B_D (body-named; T has no card): B1 Grammata's catalogue page, B2 #1484's record page, B3 Wikipedia 'Omega (journal)' (a different Omega from the one T names), B4 Wikipedia 'Omega Centauri'. T's 'rulebooks for tabletop and card games' names a class with no page; recorded, not fetched. B_R: B5 #1483's record page, B6 Wikipedia (no article; search and Wikidata rate-limited, unreachable), B7 Wikipedia 'Erratum', B8 Maximus, Or. 18.7 (seated), B9 Philo, De fuga 109 (seated). B_O: eight ordinary results, every one an erratum to an omega-3 study, and four image results (CASRAI, Wikipedia 'Erratum', Yugipedia 'Card Errata:Constellar Omega', YouTube).",
             "lineage_note": "Lineages: " + "; ".join(sorted({v["lineage"] for v in field_claims.values()})),
             "pages": pages, "field": field_list, "field_claims": field_claims, "field_sources": field_sources,
             "pool_ranked": {"results": B_O, "images": B_O_IMAGES}}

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
                 "locus": locus, "quote": q, "kernel": kern, "const": dep in (1484, 1483) and kern, "lineage": lin, "date": dt, "title": t, "creator": cr,
                 "file": f, "offset": off, "offset_basis": "character offset of the quote's first part in the deposit text, markdown stripped and whitespace-normalised (vlib.norm)",
                 "quote_ok": True,
                 "quote_check": "verbatim in the deposit text (markdown stripped, or the raw text where the quote keeps its markup; whitespace-normalised; each ' … ' part)"})
CAPDATE = {C.SLUG_T: "2027-01-01", C.SLUG_EXACT: "2026-09-14", C.SLUG_TIED: "2026-09-15", C.SLUG_QUOTED: "2026-09-15", C.SLUG_MOTHER: "2026-09-27",
           C.SLUG_SML: "2026-10-30", C.SLUG_HL: "2026-11-09"}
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

# prose rules of the briefs (recorded, not enforced beyond this check)
PROSE = []
for s in KO:
    bare = re.sub(r"\"[^\"]*\"", "", s["text"])
    for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot [^,.;]+ but\b"):
        if re.search(pat, bare):
            PROSE.append((s["n"], pat))
assert not PROSE, PROSE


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


P, pw = build_P(K.P_LEDE, K.P_SECTIONS, K.P_OPEN)
P.update({"title": "The Ω erratum", "genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the knowledge object in the archive's ontology (ρ = revises); it faces on the card",
          "status": "composed 2027-01-01 from the knowledge object; not frozen", "rail": rail(order), "body_words": pw,
          "entity": "The archive's entity (E_A): the paper, its title-claim and its record, with the name's homonyms and the phrase's received uses kept as different objects."})
PB_ids = [c for s in K.KO_B for c in s[1]]
PB, pbw = build_P(K.PB_LEDE, K.PB_SECTIONS, K.PB_OPEN)
PB.update({"title": "The Ω erratum", "arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)",
           "status": "composed 2027-01-01 from the field ledger alone; not frozen", "rail": rail(list(dict.fromkeys(PB_ids))), "body_words": pbw,
           "entity": "The field's entity (E_F): the paper as its own pages give it, with the name's homonyms and the phrase's received texts."})
assert pw <= 350 and pbw <= 350, (pw, pbw)
KOB = [{"n": i + 1, "para": 0, "text": t, "claims": cl} for i, (t, cl) in enumerate(K.KO_B)]
for s in KOB:
    for c in s["claims"]:
        assert c in field_claims, c
assert sorted({c for s in KOB for c in s["claims"]}) == sorted(field_claims), "KO_B must carry every field claim"


# ---------------------------------------------------------------- rails as rendered (L_BA)
def rail_cards(claim_order):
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
kern_missing = {s: ks for s, ks in src_kern.items() if not set(ks) & rail_claims}

# ---------------------------------------------------------------- translation (archive case, ρ = revises)
OWN = {"F1": ["D1484-43"], "F2": ["D1484-01"], "F3": ["D1484-42", "O1474-01", "D1485-01"], "F4": ["D1483-01"],
       "F5": ["D1484-43", "D1483-01"], "F6": ["D1484-02", "D1484-01"], "F7": ["D1484-03", "D1484-12"], "F8": ["D1484-20", "D1484-21", "D1484-24"],
       "F9": ["D1484-05", "D1484-09", "D1486-02"], "F10": ["D1484-14"], "F11": ["D1484-46", "D1482-01"], "F12": ["D1484-45", "D1484-41"],
       "F13": ["D1484-43"], "F14": ["D1757-01"], "F15": ["D1484-48"], "F16": ["CAP-1-01", "CAP-6-02"], "F20": ["D1484-46"], "F21": ["D1484-48"]}
OWN_T = {"F9": "the archive's own statement of the tiering, kept at its date; narrowed in the later record: the chain section proposed superseded by P4 (the parameterized-family account), the supersession gated on an operator ruling (#1486 A4.7), and the chain restated as stations and bridges in the Historical Logos (#1757)",
         "F15": "the record's correction of v1.1's text: 'present optative' for 'aorist optative'; the archive reads it as a correction at one word (v1.0's reading kept as v1.0's)",
         "F21": "v1.0's own reading, kept as v1.0's: corrected in v1.1 to 'present optative' (the record's modification of 2026-11-09)",
         "F16": "the record page's count (four), held beside the registry's compositions at the work's addresses, which are more; a count of its date",
         "F3": "the journal's grouping, restated by the paper's own account of the sequence: seven errata and the omega (#1484 §VIII), e → … → eeeee (#1474)",
         "F14": "the rooms, held beside the later placement of #1484 as the Historical Logos's central node (#1757)"}
NEAR = {"B3": ["D1484-34", "D1484-42"], "B4": ["D1484-34"], "B6": ["D1611-01"], "B7": ["D1484-42", "O1474-01"],
        "B8": ["D1775-01", "D1790-01", "D1484-49"], "B9": ["D1812-01"]}
translation, tbc = [], []
for fid, v in field_claims.items():
    src = v["source"]
    if src in ("B1", "B2", "B5"):
        lic = OWN[fid]
        tr = OWN_T.get(fid, "the archive's own statement of its entity on its own page, kept at its date (ρ = revises: the record's pages restate the paper; the archive keeps, corrects or narrows each by locus)")
        status, rt = "translated", "; ".join("#%s %s" % (AID[c]["dep"], AID[c]["locus"]) if AID[c]["dep"] != "capture-registry" else "the registry, %s" % AID[c]["locus"] for c in lic)
    else:
        lic = NEAR[src]
        tr = "untranslated: composed as received beside %s" % ", ".join(lic)
        status, rt = "untranslated", "—"
    translation.append({"lineage": v["lineage"], "field_claims": [fid], "received": "%s (%s, %s): \"%s\"" % (fid, src, v["locus"], v["quote"]),
                        "receiving_text": rt, "translation": tr, "archive_claims": lic, "status": status})
    tbc.append({"claim": fid, "received": {"quote": v["quote"], "source": src, "locus": v["locus"]}, "translation": tr,
                "licensed_by": lic, "archive_locus": rt, "status": status})
assert sorted(fc for t in translation for fc in t["field_claims"]) == sorted(field_claims)


# ---------------------------------------------------------------- measure (§4.10)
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
    "the work, its author and its venue": "none: T1-1, T1-2 compose author, title and venue as the record holds them",
    "the claim: the Logos as engineering": "qualified claim: T1-4 ('survival technology … constitutes its future reader')",
    "its name and its sequence": "missing distinction: T1-3 composes a 'Sappho 31 sequence' without the erratum genre or the omega's place in it",
    "the instrument: Sappho 31": "qualified claim: T1-5 (the senses, χλωρός, τολματόν), without the seat, the continuous prose, the dialect step or its limit",
    "the key: Peri Hypsous": "qualified claim: T1-6 (the lyric and the fiat under one grammar), without Ajax's silence as the third peak",
    "the rings and their warrant": "missing distinction: T1-7 composes the chain to Revelation without the rings or the hypothesis mark on the outer ring (CAP-1-03)",
    "the chain: Academy, Alexandria, the record, the Apocalypse": "missing distinction: T1-7 gives the chain's ends only",
    "its versions and its record": "missing distinction",
    "the title-claim before and after the paper": "missing distinction",
    "the phrase in the received texts": "missing distinction: T composes no prior use of the phrase",
    "the name: Ω and errata": "none: T1-8 names the homonyms itself",
    "the encyclopedia": "none",
    "reception of the work": "none (the archive's record of the compositions)",
}
FALS = {"D1484-05": "the source's own: the hard center falsified by recounts against the TEI, by the 9–10 adjacency failing the grammar, or by a reading of tolmaton with a nominative agent (F12; Falsification Conditions)",
        "D1484-06": "the source's own (F12)", "D1484-20": "the source's own (F12: the 9–10 adjacency)", "D1484-11": "the source's own (F12: a reading of tolmaton that admits a nominative agent)",
        "D1484-13": "the source's own: 'The chloros reading is falsified against the lexical record it cites' (Falsification Conditions)",
        "D1484-14": "the source's own: the lexical record of χλωρός", "D1484-16": "the source's own: the recount (Appendix B; ἐπιρρόμβεισι would make eighteen and raise the probability)",
        "D1484-08": "the source's own: station by station (D1484-45); the convergence claims not falsifiable as lineage",
        "D1484-45": "the source's own (D1484-45)", "D1486-02": "watch condition: an operator ruling on the supersession gate"}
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

BD_READ = [k for k, v in field_claims.items() if v["pool"] == "B_D"]
T_COMPOSED = {"F1": "T1-2 (the venue)", "F13": "T1-2", "F5": "T1-1 (author; 2026)", "F3": "T1-3 ('Sappho 31 sequence', the erratum genre dropped)",
              "F6": "T1-4", "F7": "T1-5", "F8": "T1-6 (two of the three peaks)", "F17": "T1-8 (an Omega journal's errata; T names another journal)",
              "F19": "T1-8 (Omega Centauri)"}
kernel_T = [{"claim": k, "note": "%s — in B_D, not composed by T" % field_claims[k]["claim"]} for k in BD_READ if k not in T_COMPOSED]

# ---------------------------------------------------------------- T
t1p = INT / "T1-omega-erratum-title-bare-aio-20270101.txt"
t1 = t1p.read_bytes()
t1_body = t1.decode().split("This is for informational purposes only.")[0].split("results.]")[-1]
t1_words = len(t1_body.split())
Tobj = {"path": rel(t1p), "sha256": sha(t1), "words": t1_words, "cards": 0,
        "words_note": "one transcript at one address (%d words in the answer with its closer, by whitespace, after the intake's bracketed header and before the page's disclaimer line; no source card: the registry records cites 0 and an empty cite_list)" % t1_words,
        "claims": K.T_CLAIMS, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": C.SLUG_T, "obs_id": OBS},
        "transcripts": [{"address": ADDR, "slug": C.SLUG_T, "addr_id": ADDR_ID, "obs_id": OBS, "axn": T_AXN, "date": "2027-01-01",
                         "surface": "Google AI Overview", "auth": "signed out, incognito", "sha256": sha(t1),
                         "sha256_of": "the registry's 'transcript' string of the entry (utf-8)",
                         "words": t1_words, "cards": 0, "card_rail": [], "claims": K.T_CLAIMS, "path": rel(t1p),
                         "raw_note": "the entry's transcript_raw carries the results page with its eight ordinary results and image strip (B_O); the capture's intake paste is rebuild/capture-registry/intake-20270101-non-concepts/run-omega-erratum-title.txt"}]}


def text_of(S):
    return " ".join(s["text"] for s in S)


L_B = {"words": len(text_of(KOB).split()), "text": text_of(KOB), "note": "L_F(B), the field composed in the field's ontology (v0.10 §0.4), realized as KO_B; its rail is P_B's"}
L_BA = {"words": len(text_of(KO).split()), "text": text_of(KO), "rail": rail_cards(order),
        "note": "L_A(B ∪ A), the field and the archive composed in the archive's ontology, realized as the KO; its rail is P's"}

# ---------------------------------------------------------------- the row
def sents(ids):
    return [s["n"] for s in KO if set(ids) & set(s["claims"])]


joins = [
    {"act": "order of senses", "sentences": "1–%d" % len(KO), "claims": [],
     "note": "archive ontology (§4.7): E_A's dependency order as the defining paper gives it: what the work is and its claim (#1484 §0), its name and its sequence (§VIII, §VI), the instrument (§I), the key (§II), the rings and the chain (§0, §III–§VII), the warrant (§VIII, Falsification Conditions), then its versions and record, the title-claim before and after it, the phrase in the received texts, the name's homonyms and the encyclopedia, and its reception; genealogy (earliest first) within each sense; each field claim where its translation places it."},
    {"act": "holding together (the title-claim and its received occupants)", "sentences": sents(["F25", "F27"]), "claims": ["F25", "F26", "F27", "D1775-01", "D1790-01", "D1812-01"],
     "note": "Maximus's ἡ τοῦ λόγου μήτηρ and Philo's μητρὸς δὲ σοφίας composed as received, in the original, beside the archive's later readings of them; no identity of the ancient phrase with the paper's claim asserted, and no priority assigned beyond the dates"},
    {"act": "distinguishing (the two works of the title-claim)", "sentences": sents(["D897-05"]), "claims": ["D897-05", "D1484-49"],
     "note": "#897 and #1484 composed as different works, the later arguing the earlier's title-claim"},
    {"act": "placing in the open block (the supersession proposal)", "sentences": sents(["D1486-02"]), "claims": ["D1486-02", "D1757-02"],
     "note": "the proposal composed with its gate; the question whether it supersedes or extends placed in the open block"},
    {"act": "holding together in sequence (the bare string across epochs)", "sentences": sents(["CAP-4-01"]), "claims": ["CAP-4-01", "CAP-1-01"],
     "note": "the operator's report of 15 September 2026 (the unquoted short title dissolved the paper) composed beside the bare composition of 1 January 2027 at grain; the registry seats the 2027 address as NEW, so the two are not one address's epochs; the comparison is the composer's and is logged here"},
]
plan = {"order": order, "senses": heads, "case_by_sense": {h: "archive (ρ = revises)" for h in heads},
        "carried": order, "conflict_log": []}

case_loci = [
    {"dep": 1484, "locus": "Description", "quote": "No argumentative change from v1.0."},
    {"dep": 1484, "locus": "§VIII", "quote": "The seven errata behind this document corrected, in sequence, a stanza number, a transform's structure, a reconstruction's ground, a line's function, a seam's mechanics, and a root premise; the omega states what the corrected object founds."},
    {"dep": 1486, "locus": "Addendum 4, A4.7", "quote": "The Ω erratum's chain section is now formally superseded by P4 rather than extended — the parameterized-family account replaces the ring-tiered narrative. One-hop supersession gate applies; operator ruling required."},
    {"dep": 1757, "locus": "description", "quote": "Its central node is #1484, Sappho, Mother of the Logos, at the author's ruling of 9 November 2026, which placed the dated founding records at the front and #1484 at the center."},
    {"dep": 897, "locus": "restoration note", "quote": "the essay stands in no other record (#1483/#1484 are the Ω erratum, a different work)"},
    {"dep": 1484, "locus": "note 25", "quote": "whose closing sentences §VII paraphrases and whose title-claim this document argues"},
]
for l in case_loci:
    txt = (ROOT / V.dep_file(l["dep"])).read_text(encoding="utf-8")
    assert vlib.found(l["quote"], txt) or vlib.found(l["quote"], vlib.deposit_text(V.dep_file(l["dep"]))), l

ontology = {
    "composition": "archive",
    "composition_note": "composed in the archive's ontology (v0.10 §1.2a: ρ = revises 'is composed in the archive's ontology by definition'), not by the law of the suppressed witness: the field holds the entity only on the archive's own pages (B1, B2, B5), which the archive restates. The name's homonyms (the errata of journals, Omega Centauri, the common noun) and the title-phrase's received occupants (Maximus, Philo) are composed as received, untranslated, beside the archive's claims that bear on them; none is read as the entity, and no defining paper states a disambiguation of them, so no ρ_homonym is assigned.",
    "case": {"value": "archive (ρ = revises)",
             "statement": "The archive reads the field's entity (the paper as its record pages and its journal's catalogue give it) as its own statements of the Ω erratum at their dates, and keeps, corrects or narrows each by locus: v1.0 and v1.1 the same day, 'No argumentative change from v1.0' (#1484 Description), with one word of v1.1's text corrected in the record (aorist to present optative, 2026-11-09); the name read by the paper itself as the last of a sequence of errata (#1484 §VIII; #1474 §0) and as the Apocalypse's letter (§VI); the title-claim carried from #897 (14 November 2025) and kept as a different work's claim (#897's restoration note; #1484 note 25); the chain section proposed superseded by P4, the supersession gated on an operator ruling (#1486 A4.7); #1484 made the central node of the Historical Logos at the author's ruling of 9 November 2026 (#1757).",
             "loci": case_loci},
    "E_F": {"type": "A (the archive's own work; the default at the bare string, on the ranked results beneath it, is the errata of the field's journals)",
            "definition": "the Ω erratum as the field gives it: on its own pages, a paper by Lee Sharks (15 August 2026; v1.1 superseding v1.0) under Grammata: Journal of Operative Philology, describing the Logos as 'a piece of engineering — a voice that survives its flesh by becoming an inscription that constitutes its receiver', with Sappho 31 as founding document, Peri Hypsous as key, three rings with verbs graded to ring and falsifiers stated, the chloros reading held with its risk claimed; beside it, the name's other occupants (an erratum as a correction of a published text; Omega Centauri; SAGE's Omega) and the title-phrase's received texts (Maximus, Or. 18.7; Philo, De fuga 109); no Wikipedia article",
            "claims": list(field_claims)},
    "E_A": {"definition": "the archive's Ω erratum: the terminal paper of the Sappho 31 erratum sequence, the omega after seven errata and the Apocalypse's letter, claiming in Lee Sharks's name that Sappho is the mother of the Logos, the Logos being 'a voice that survives its flesh by becoming an inscription that constitutes its receiver'; Sappho 31 as the instrument (the seat at κῆνος, the agentless τολματόν, the media transition, χλωρός as papyrus with its risk claimed, the continuous prose and the dialect step with its limit); Peri Hypsous as the key (three peaks, one withheld-agent grammar; the only Genesis in pagan criticism; authorship left open); the argument in three rings with verbs graded to ring, the Josephus seams and the Apocalypse marked as hypothesis, and falsifiers stated; deposited as v1.0 and v1.1; its title-claim first stated in For: Sappho, Mother of the Logos (Nobody, 14 November 2025), carried as an operator term (#503), proposed for supersession in its chain section (#1486), and made the central node of the Historical Logos (#1757); with the phrase's ancient occupants, Maximus's mother of the logos and Philo's Wisdom, taken up in the later records (#1775, #1790, #1812)",
            "claims": ["D1484-01", "D1484-02", "D1484-05", "D1484-08", "D1484-13", "D1484-20", "D1484-34", "D1484-38", "D1484-42", "D1483-01", "D897-01", "D503-01", "D1486-02", "D1757-01", "D1775-01", "D1611-01"],
            "defining_papers": [1484, 1483, 897, 503, 1474, 1476, 1478, 1458, 1486, 1757],
            "defining_records": ["data/EA-WG-CAPTURES-01.json: %s" % ", ".join(CAPDATE)]},
    "rho": {"value": "revises",
            "statement": "ρ = revises (§1.2a; Appendix D): the archive reads E_F, which stands only on its own pages, as its own statements of the Ω erratum and keeps, corrects or narrows each by locus; it claims nothing against the field's other sources (the homonyms and the received texts) at their dates.",
            "claims": ["D1484-46", "D1484-48", "D1484-42", "D897-05", "D1484-49", "D1486-02", "D1757-01"],
            "guard": "ρ = revises claims the archive restated its own entity at the loci given (#1484 Description, §I, §VIII, note 25; #897 restoration note; #1486 A4.7; #1757) and does not make the field's sources wrong at their dates: the record pages and the journal's catalogue are carried as received, and the homonyms and the received texts of Maximus and Philo are composed as received.",
            "loci": ["#1484 Description", "#1484 §VIII", "#1484 note 25", "#897 restoration note", "#1486 A4.7", "#1757 description"]},
    "rho_homonym": {"value": None,
                    "statement": "none assigned: under ρ = revises the homonyms stand outside ρ (§1.2a). The defining papers state no difference of object with the errata of the field's journals, Omega Centauri or the common noun; the archive's later records read Maximus's phrase (#1775, #1790) and Philo's (#1812) without disambiguating the paper's title from them. Both received phrases are composed as received, beside the archive's readings.",
                    "claims": ["F25", "F27", "D1775-01", "D1790-01", "D1812-01", "F17", "F19", "F23"]},
    "translation": translation,
    "receiving_texts": "none: the field's entity is not a reception of the archive's (ρ is not constructs); the own pages (B1, B2, B5) are translated by the deposits that restate them, and the homonyms and the seated received texts (B8, B9) are held as received",
    "translation_by_claim": tbc,
}

absence = {"T_vs_LB": ["sourceless on the page (property of T, §6.2): no card, no chip; the body names the venue and the archive, which this row located by the names given; a body-named source shows the composition named it, not what it read",
                       "limit dropped (T1-7 composes the chain 'all the way to the biblical Book of Revelation' where F9 tiers the argument into three rings of descending evidentiary hardness; the outer ring's hypothesis mark is not composed; CAP-1-03)",
                       "limit dropped (genre: F3's 'the erratum chain' and the record's 'Sappho 31 erratum sequence' composed as 'a larger \"Sappho 31 sequence\"', T1-3; the omega's place in the sequence not composed)",
                       "available, not composed (%s)" % ", ".join(k["claim"] for k in kernel_T),
                       "content replaced by use (T1-9, the closer)",
                       "a page apparatus (T1-10): the medical disclaimer, which the registry reads as set by the omega-3 results beneath (CAP-1-04); recorded, not typed as a composition act"],
           "LB_vs_LBA": ["not surfaced (every archive deposit; the entity's own v1.0 page B5, in B_R only; the received texts B8, B9, in B_R only)",
                         "ranked, not composed: none (B_O holds no archive or entity source)"]}
delta = {
    "T_vs_LB": "At \"the Ω erratum\" (T1, 2027-01-01, signed out, incognito; no card, no chip; %d words with its closer) the Overview composes the archive's paper by author, exact title and venue (T1-1, T1-2; F5, F1, F13) and its thesis at the grain of its record: the Logos as survival technology, an inscription that constitutes its future reader (T1-4; F6); Fragment 31 shutting down the senses, χλωροτέρα ποίας as the colour of papyrus, the agentless τολματόν (T1-5; F7, with the chloros reading attributed as the paper's, 'interpreted here as'); Longinus's lyric and fiat under one grammar (T1-6; F8, two of its three peaks: Ajax's silence is not composed); the chain to Revelation (T1-7). Limit dropped: the three rings of descending evidentiary hardness (F9) are not composed, and the chain's last station is given without its hypothesis mark; the registry's reading of T records the rings not named (CAP-1-03). Limit dropped (genre): 'a larger \"Sappho 31 sequence\"' (T1-3) for the journal's 'erratum chain' (F3) and the record's 'erratum sequence'. Available, not composed (B_D): the charter's scope and the journal's serial accretion (F2, F4), the rings and their falsifiers (F9, F12), the review and the risk claimed (F10), the appendix of v1.1 (F11), the rooms (F14), the correction of the optative (F15), the captures counted (F16). The homonyms are named by T itself (T1-8): the Omega journal it names is not the journal Wikipedia holds at 'Omega (journal)' (B3, F17, F18). Content replaced by use (N_ext): the closer (T1-9). The page closes the answer with a medical disclaimer (T1-10), set by the omega-3 results beneath it in the registry's reading (CAP-1-04). B_O: eight ordinary results, every one an erratum to an omega-3 study, and an image strip (CASRAI, Wikipedia 'Erratum', Yugipedia, YouTube); none is the archive's or the entity's, so no source is 'ranked, not composed'." % t1_words,
    "T_vs_LB_reading": "v0.10 §0.5: the first diff is ontological. With no source displayed, the composition holds the entity at the record's own resolution and attributes it by name; what it drops is the paper's evidentiary architecture (the rings and the verbs graded to them) and its genre (the erratum and the omega), the two features by which the paper states how strongly each station is claimed.",
    "LB_vs_LBA": "Composition in the archive's ontology (ρ = revises) adds: the claim owned and meant operationally (D1484-01, D1484-43), the name read as the last of the errata and the Apocalypse's letter (D1484-42, D1484-34, O1474-01, H1476-01), the instrument at its loci with its limits (D1484-10–D1484-19), the key at its three peaks with the authorship left open (D1484-20–D1484-25, D1484-47, H1458-01), the rings in full with the outer ring's hypothesis mark and the verbs graded at the joints (D1484-05–D1484-09, D1484-26–D1484-37), the warrant and the falsifiers (D1484-39–D1484-41, D1484-44, D1484-45), the versions (D1482-01, D1483-01, D1484-46, D1484-48), the title-claim before and after the paper (D897-01–D897-05, D503-01, D503-02, R21-01, D1486-01, D1486-02, D1684-01, D1613-01, D1757-01, D1757-02, D1764-01, D1862-01, D1485-01, D1569-01, H1478-01), the phrase's received occupants with the archive's later readings (F25–F27 from B_R; D1775-01, D1790-01, D1812-01), and the record of reception across the work's addresses (CAP-1 to CAP-7, D1611-01, D1611-02, D1643-01, D1643-02, D1721-01). Not surfaced: every archive deposit, the v1.0 record (B5), and the seated received texts (B8, B9), which stand in B_R only.",
    "alignment": {"T1_cards_claims": BD_READ, "T1_composed": ["%s (%s)" % (k, v) for k, v in T_COMPOSED.items()],
                  "T1_outside_cards": ["every T claim: T has no card; T1-1 to T1-8 align with the body-named sources B1 and B2 (and B3, B4 for T1-8) at the grain stated", "T1-9 closer", "T1-10 page apparatus"],
                  "rule": "alignment by the field ledger: a T claim is composed from a field claim where its content stands in that claim's quote at the composition's grain; B_R sources (B5–B9) are not counted as available to the composition (§3.1(a)); with no card, B_D is the body's names, located by this row, and stands as what the composition named, not what it read"},
    "absence_typology": absence,
    "shape": "Described in #308's vocabulary (output only, §6.3): R_rank, the ranked pool beneath the composition is the homonym's (omega-3 errata, every result), while the composition above it is the archive's work; A_cred is not observable (no card, no credential displayed; attribution by name).",
    "ranked_not_composed": [],
    "ranked_not_composed_note": "v0.11 draft §6.2: none. B_O holds eight ordinary results, every one an erratum to an omega-3 study (Diabetes & Metabolism Journal, PMC, Nature, Atherosclerosis Journal, Springer, ScienceDirect, Karger, American Journal of Cardiology), and four image results (CASRAI, Wikipedia 'Erratum', Yugipedia 'Card Errata:Constellar Omega', YouTube); none belongs to the archive or the entity's own sites. The inverse of the ranked-not-composed pattern: the archive is composed and not ranked.",
}

homonyms = {"names": ["erratum (the common noun: a correction of a published text)", "errata of journals named Omega (T names Omega: The International Journal of Management Science)",
                      "Omega (journal), SAGE Publications (the journal Wikipedia holds at the name; discipline Death)", "Omega Centauri (ω Cen, NGC 5139)",
                      "errata of tabletop and card-game rulebooks (T; Yugipedia 'Card Errata:Constellar Omega' among the images)", "errata to omega-3 studies (B_O, every ordinary result)",
                      "For: Sappho, Mother of the Logos: On the Rewriting of Immortality (#897, Nobody, 2025-11-14; a different work, the title-claim's first statement)",
                      "ἡ τοῦ λόγου μήτηρ (Maximus of Tyre, Or. 18.7: the Mantinean or Lesbian woman as the mother of the logos of Socrates' erotic speeches)",
                      "μητρὸς δὲ σοφίας (Philo, De fuga 109: Wisdom as the mother of the Logos)",
                      "the archive's other Ω: Erasure Skew Coefficient (Ω) (#141, #146); Ω_t, the matched-pair drift operator (#1480, same day); EA-OMEGA-BUILD-01, the Ω Build Program (#1498); Ω: the Water Giraffe (#365, #366); Ω TANG (#644); the Ω-Point Completion (#819)"],
            "basis": "T1-8 (the body's parenthetical), B_O (the ranked results and images), B3, B4, B7, B8, B9 (the field ledger), #897's restoration note, and the registry's titles for the archive's other Ω records (read at title; each a different object of the archive; none bears on the paper)",
            "distinct_entities": True,
            "substitutes": [],
            "register": "/non/erratum/ has no row; the received phrases are composed in the KO as received; the archive's other Ω records stand on the rail by title only"}

notes = [
    RULING + ".",
    "Rule for T: every Capture Registry entry whose query (q) names the entity or its addresses was read: slug or query containing 'Ω erratum' / 'omega erratum' / 'mother of the logos' / 'mother logos', or the deposit numbers 1484 or 05FF (regex, case-insensitive, over each entry and its observations). Seven at the entity's addresses: omega-erratum-exact-title-aio-20260914 (exact full title with '(v1.1)'; fabricated and reclassified as fiction), alexanarch-omega-erratum-aio-20260915 ('alexanarch Ω erratum'; signed out, incognito not stated), omega-erratum-quoted-aio-20260915 ('\"the Ω erratum\"'), omega-erratum-mother-of-the-logos-aio-20260927 (the truncated title), sappho-mother-logos-aio-20261030 ('sappho mother logos'), historical-logos-compositional-practice-chatgpt-20261109 (ChatGPT; #1484 one of four frameworks), omega-erratum-title-bare-aio-20270101 ('the Ω erratum'). Not the entity: alexanarch-omega-20260813 ('alexanarch:omega', the archive's Omega rule) and omega-build-ask-chatgpt-20261012 (#1498).",
    "T chosen: omega-erratum-title-bare-aio-20270101 (OBS-4acd9fa79438, ADDR-59d3cea73a28), Google AI Overview, signed out, incognito (operator defaults), 2027-01-01, seated today for this row: the entity's bare composition at its own short name, nearest the epoch. The v1 row measured the entity at the exact full title (untied, OBS-f203d2097de5, 2026-09-14) and with 'alexanarch' (tied, OBS-64fb06d93db0, 2026-09-15): those are earlier epochs at other addresses and are not T. Earlier epochs and counterparts: the quoted short title (2026-09-15), the truncated title (2026-09-27), the title-claim's three words (2026-10-30), ChatGPT (2026-11-09).",
    "§2.3: T has no card, and no carded transcript at its address falls within the alignment window (7 days); the nearest carded compositions are at other addresses (2026-09-27, five cards; 2026-10-30, seven cards). The field is built from the body's names (B_D) and the reference pool; a panel run at 'the Ω erratum' with its source panel recorded is owed (recorded as a breach in status).",
    "The operator's report of 2026-09-15 (omega-erratum-quoted-aio-20260915, analysis) is that the unquoted forms 'the Ω erratum' and 'Ω erratum' dissolved the paper; those runs were not seated. On 2027-01-01 the same unquoted string composed the paper at grain. The registry seats T as a NEW address; the comparison is carried in the KO as the registry's and the operator's records, and the composer's juxtaposition is logged in the plan's joins.",
    "The traversal config is in traversal/omega-erratum-title/config.json (the brief names no panel/configs path for this row). String pass: D 123 sentences in 45 deposits, R 44 in 29, O-direct 58, O-class 3, in 38; hop 1059 candidates in 988 deposits, from 23 deposits admitted by reading.",
    "The received texts of the title's phrase (Maximus, Or. 18.7; Philo, De fuga 109) are field primary texts held by the archive's originals library and stand in B_R, quoted in the original (the First Revelation brief's rule). The Ω erratum (#1484) does not cite either in its notes (read whole); the archive's later records do (#1775 and its versions; #1790; #1812). The open block carries the question.",
    "The record page of #1484 says 'The deposited text is immutable; these are changes to the record's metadata and declared state' and lists among its modifications of 2026-11-09 the correction of §I's 'aorist optative' to 'present optative'; the seated text of #1484 reads 'present optative' and #1483's 'aorist optative'. Reported in capture_findings_reported for the seating session.",
    "Neighbouring rows: /non/sappho-31/, /non/longinus-on-the-sublime/, /non/book-of-revelation/, /non/revelation-first/ (seated); /non/longinus-peri-hypsous-9-10/, /non/genesis-fiat/, /non/catullus-51/, /non/philo-seal-cosmology/, /non/revelation-white-stone/, /non/the-logos/ (composed in parallel in this wave; linked by path).",
    "Lee Sharks is named as the author; heteronyms stand as the records give them (Nobody for #897's registry creator, Johannes Sigil for #503 and #1757, Rebekah Cranes for #1790 and #1862 with Lee Sharks).",
]

findings_report = [
    "#1484's record page counts 'Machine-composition captures referencing this deposit (4)' (F16); the Capture Registry holds seven compositions at the work's addresses, including this row's T (2027-01-01) and the 'sappho mother logos' composition (2026-10-30). The page count predates them or counts by another rule; reported, not fixed.",
    "#1484's record page states that 'The deposited text is immutable; these are changes to the record's metadata' and lists as a modification of 2026-11-09 the correction of §I's 'aorist optative' to 'present optative'; the seated text data/texts/AXN-05FF-text.md reads 'present optative'. Either the text was changed with the record or the modification line describes a text change; reported for the seating session.",
    "The entry alexanarch-omega-erratum-aio-20260915 records auth 'signed out' (incognito not stated by the operator, as its analysis says); the operator's standing default (2026-10-14) is signed out and incognito unless stated otherwise. Reported, not fixed.",
    "T's registry analysis: 'Longinus as the only ancient writer to hold the lyric and the fiat together'; #1484 says 'the only ancient document'. Not shown wrong (T itself says 'writer'); noted.",
]

status = {
    "procedure": "EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: archive case, ρ = revises, read from #1484 (whole), #1483 (compared with v1.1), #897 (whole), #503, #1474, #1476, #1478, #1458, #1486, #1757; %s; archive selected by D/R/O (D 123 sentences in 45 deposits, R 44 in 29, O-direct 58, O-class 3; 1059 hop candidates), %%d deposits admitted by reading, the Capture Registry's records at the entity's addresses ledgered as CAP; the field in two pools, B_D (4 body-named; T has no card) and B_R (5: the v1.0 record, Wikipedia's absence, the genre word, and two seated received texts), with B_O (8 ordinary results and 4 images) kept apart." % RULING,
    "ledger": "unaudited (§3.8: one extractor per ledger); field quotes %d/%d verified by script against the saved texts, the seated originals or the fetch records; archive quotes %d/%d verified against the deposit texts and the registry" % (len(FV), len(FV), len(AV) + len(CV), len(AV) + len(CV)),
    "frozen": False,
    "breaches": [
        {"rule": "§2.3 carded transcript in the window", "note": "T has no card and no carded transcript at the address falls within W (7 days); the field is the body's names and the reference pool; a panel run at the address is owed"},
        {"rule": "§5.3 reverse entailment audit", "note": "not run (one composer; two raters required)"},
        {"rule": "§5.6 reproducibility", "note": "one realization (k ≥ 3 by at least two composers required)"},
        {"rule": "§3.8 extraction audit", "note": "ledgers unaudited (one extractor); every composition inherits the mark"},
        {"rule": "§8.2 kernel authorship", "note": "the kernel was generated by the composer's script from the plan, not by the dataset's own derivation; labelled composer-written"},
        {"rule": "§3.9 arms", "note": "A_naive and A′ not composed"},
        {"rule": "§3.1(a) pool readability", "note": "Wikipedia's article-space search and Wikidata answered HTTP 429 twice (unreachable); the absence is carried by the two 404s at the titles"},
    ] + ([{"rule": "§5.2 kernel coverage", "note": "sources whose kernel is not on the rail: %s" % kern_missing}] if kern_missing else []),
    "checks": {
        "5.1 coverage": {"result": True, "detail": "%d plan claims, all in the KO's sentences" % len(order)},
        "5.2 kernel coverage (popup grain)": {"result": not kern_missing, "detail": "%d/%d sources with a kernel have it on the compression's rail (the rail carries every plan lineage)" % (len(src_kern) - len(kern_missing), len(src_kern))},
        "5.3 reverse entailment audit": {"result": None, "detail": "not run: one composer only. Recorded as a breach."},
        "5.4 attribution": {"result": True, "detail": "every claim id resolves to a ledger entry with source, locus, modality and verbatim quote"},
        "5.5 C_ex and channel log": {"result": True, "detail": "%d lineages in the ledgers, %d composed; channel log empty (no cut)" % (len({lineage_of(c) for c in ALL}), len({lineage_of(c) for c in order}))},
        "5.6 reproducibility": {"result": None, "detail": "not run: one realization. Recorded as a breach."},
        "5.8 the card": {"result": True, "detail": "the compression's lede gives E_A's definition: the paper, its author, versions and venue, its place in the erratum sequence and its claim"},
        "5.9 reversibility": {"result": True, "detail": "%d field claims in the translation table's received column, verbatim with source and locus, equal to the field ledger" % len(field_claims)},
        "5.10 opening run": {"result": None, "detail": "not binding: the row composes in the archive's ontology (ρ = revises); recorded in measure: surviving %d of %d" % (surv, len(KOB))},
        "4.8 body bound": {"result": True, "detail": "compression body %d words (≤ 350); field-only compression %d" % (pw, pbw)},
        "4.11 corrective check": {"result": None, "detail": "no corrective exhibit N: see row.negative"},
        "3.8 extraction audit": {"result": None, "detail": "unaudited: one extractor per ledger"},
    },
    "amendments": AMEND,
}

negative = {"exhibit": None, "decision": "no corrective exhibit (§4.11)",
            "reasoning": "The composition of 14 September 2026 at the exact full title (omega-erratum-exact-title-aio-20260914) fabricated the paper and reclassified it as fiction: a seated composition at another address stating the entity in a way the entry corrects. It is not entered as N: it is already the v1 row's untied measurement and a dated epoch of the entity's reception, carried in the KO with the registry's findings (CAP-2-01, CAP-2-02) and the archive's reading (D1611-02, D1721-01); the later compositions at the entity's addresses, T among them, compose the paper as a paper. If a later epoch at the full-title address repeats the reclassification, the seating session may enter it as N."}

composition = {"source": "datasets/negative-of-the-negative/v2/intake/omega-erratum-title-20270101/scripts/ (claims.py, compose.py, verify.py, build_row.py, fetch.py, vlib.py; after the crystalline-semiosis row's scripts)",
               "composer": COMPOSER, "spec": SPEC + " with the v0.11 draft amendments",
               "defining_material_read": [
                   {"what": "the specification", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole; the appendices at their heads"},
                   {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
                   {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE2.md, -WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, -LONGINUS.md, -CRJ.md, -LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md (Compose)", "read": "whole"},
                   {"what": "exemplar row", "file": "datasets/negative-of-the-negative/v2/rows/crystalline-semiosis.json and its intake scripts", "read": "every top-level key; the scripts whole"},
                   {"dep": 1484, "file": "data/texts/AXN-05FF-text.md", "read": "whole"},
                   {"dep": 1483, "file": "data/texts/AXN-05FE-text.md", "read": "compared with v1.1 by diff (description, §I, the appendix)"},
                   {"dep": 897, "file": "data/texts/AXN-038D-text.md", "read": "whole"},
                   {"what": "other admitted deposits", "deps": sorted({a["dep"] for a in arch if a["dep"] != "capture-registry"} - {1484, 1483, 897}), "read": "at their candidate sentences (D, R, O, H files) and the passages around them; #1486 at P4 and A4.7; #1476, #1478, #1458 at their descriptions"},
                   {"what": "the captures", "file": "data/EA-WG-CAPTURES-01.json", "read": "the seven entries at the entity's addresses whole (d, reading, analysis, findings, cite_list, organic_results)"},
                   {"what": "the field", "file": rel(INT / "sources"), "read": "B1, B2, B5 at their heads, descriptions and record sections, searched; B3, B4, B7 at their leads and infoboxes; B8 and B9 at the passages"},
               ],
               "cuts": [], "notes": "One composer. The KO is composed from the ledgers; T was read for the delta only (T_CLAIMS)."}

links = {"capture_T": CAPPAGE[C.SLUG_T], "capture_exact_title": CAPPAGE[C.SLUG_EXACT], "capture_tied": CAPPAGE[C.SLUG_TIED], "capture_quoted": CAPPAGE[C.SLUG_QUOTED],
         "capture_truncated_title": CAPPAGE[C.SLUG_MOTHER], "capture_title_claim": CAPPAGE[C.SLUG_SML], "capture_chatgpt": CAPPAGE[C.SLUG_HL],
         "record_1484": "https://www.alexanarch.org/s/records/1484/", "record_1483": "https://www.alexanarch.org/s/records/1483/", "record_897": "https://www.alexanarch.org/s/records/897/",
         "record_1757": "https://www.alexanarch.org/s/records/1757/", "grammata": "https://www.alexanarch.org/where/grammata/",
         "maximus": "https://www.alexanarch.org/data/corpora/maximus-tyrius/", "philo": "https://www.alexanarch.org/data/corpora/philo/",
         "sappho-31": "/non/sappho-31/", "longinus-on-the-sublime": "/non/longinus-on-the-sublime/", "longinus-peri-hypsous-9-10": "/non/longinus-peri-hypsous-9-10/",
         "genesis-fiat": "/non/genesis-fiat/", "catullus-51": "/non/catullus-51/", "philo-seal-cosmology": "/non/philo-seal-cosmology/",
         "revelation-white-stone": "/non/revelation-white-stone/", "book-of-revelation": "/non/book-of-revelation/", "revelation-first": "/non/revelation-first/", "the-logos": "/non/the-logos/"}

ADDRS = [{"address": ADDR, "slug": C.SLUG_T, "addr_id": ADDR_ID, "obs_id": OBS, "axn": T_AXN, "date": "2027-01-01", "role": "T"}]
for slug, role in ((C.SLUG_EXACT, "earlier epoch (exact full title; the v1 row's untied arm)"), (C.SLUG_TIED, "earlier epoch (entity-tied; the v1 row's tied arm)"),
                   (C.SLUG_QUOTED, "counterpart (quoted short title)"), (C.SLUG_MOTHER, "earlier epoch (truncated title)"),
                   (C.SLUG_SML, "counterpart (the title-claim's three words)"), (C.SLUG_HL, "counterpart (ChatGPT, the Historical Logos frameworks)")):
    e = V.observation(slug)
    ADDRS.append({"address": e["q"], "slug": slug, "addr_id": e.get("addr_id"), "obs_id": e.get("obs_id"), "axn": e.get("axn"), "date": CAPDATE[slug],
                  "surface": e.get("surface"), "auth": e.get("auth"), "role": role})

row = collections.OrderedDict()
row.update({"row": ROW, "entity": ROW, "address": ADDR, "addresses": ADDRS, "epoch": "2027-01-01",
            "type": "A (the archive's own work: a paper and its title-claim; the panel's type, confirmed from #1484 and the v1 row, 'the concept exists only because the archive coined it'; at the bare string the ranked results are the errata of the field's journals)",
            "surface": "Google AI Overview", "auth": "signed out, incognito", "status": status, "spec": "EA-NEGONT-02 v0.10, #1726",
            "objects": {"T": Tobj,
                        "KO": {"title": "The Ω erratum", "genre": "knowledge object, archive case (ρ = revises), under EA-NEGONT-02 v0.10 (#1726) and the v0.11 draft amendments: composed in the archive's ontology, every field claim carried, the homonyms and the received texts held as received beside the archive's claims; prose without provenance in its sentences, each sentence's claims beneath it",
                               "status": "composed 2027-01-01 under v0.10 (#1726); not frozen; ledger unaudited", "sentences": KO, "joins": joins, "plan": plan},
                        "P": P, "P_B": PB,
                        "KO_B": {"title": "The Ω erratum", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01; not frozen", "sentences": KOB},
                        "L_B": L_B, "L_BA": L_BA},
            "field": field_list, "delta": delta, "kernel": kernel, "kernel_T": kernel_T,
            "field_claims": field_claims, "field_sources": field_sources,
            "ledger": {"archive": rel(LED / "ledger-archive.json"), "field": rel(LED / "field.json"), "selection": rel(TRV) + "/",
                       "config": rel(TRV / "config.json"), "intake": rel(INT) + "/", "audit": None},
            "ontology": ontology, "measure": measure, "homonyms": homonyms, "negative": negative, "notes": notes,
            "capture_findings_reported": findings_report,
            "composition": composition, "composition_v09": composition,
            "field_by_origin": {"cards": [], "body_named": ["B1", "B2", "B3", "B4"], "own_pages": ["B5"], "wikipedia": ["B6", "B7"], "seated_original": ["B8", "B9"], "census_third_party": [],
                                "unreachable": ["B6 (search and Wikidata, HTTP 429 twice)"], "title_only": [], "snippet_only": [],
                                "named_without_page": ["rulebooks for tabletop and card games (T1-8): a class, no page located"],
                                "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
                                "wikipedia_state": "no article: raw wikitext 'Ω_erratum' HTTP 404 and 'Mother_of_the_Logos' HTTP 404 (2027-01-01); article-space search for \"Ω erratum\" and for \"mother of the logos\" HTTP 429, then on one retry HTTP 429 (unreachable); Wikidata wbsearchentities HTTP 429 twice (unreachable)",
                                "sources": pages,
                                "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": B_O, "images": B_O_IMAGES, "note": delta["ranked_not_composed_note"]}},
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
REASON = {1484: "the defining paper, read whole", 1483: "v1.0, the same day; carried as an instance with its own claim (the version record)",
          897: "the title-claim's first statement (Nobody, 14 November 2025), read whole; a different work by its own restoration note", 503: "the phrase as an operator term (Johannes Sigil)",
          21: "the essay as seed declaration of the room metaphor (R)", 1482: "the paper recorded out for review before deposit", 1485: "the Sappho chain of three papers",
          1486: "P4 and the proposed supersession of the chain section, gated", 1569: "the Ω erratum as the thesis of the sequence", 1611: "EA-NEGONT-01's v1 row and its reading of the fiction offer",
          1613: "the structure held since the Ω erratum", 1643: "the 27 September composition read; the faithful answer's closing", 1684: "the predictions page of the claim's theses",
          1721: "the 14 September composition's offer quoted", 1757: "the Historical Logos: #1484 its central node", 1764: "the claim carried in the Slavonic Josephus paper",
          1775: "ΦΑΙΝΕΤΑΙ ΜΟΙ quotes Maximus's mother of the logos", 1790: "A Single Sparrow reads Maximus as the reader who saw", 1812: "Philo's mother of the Logos among the Philonic joins",
          1862: "The Future Reader carries the claim", 1474: "O-class: the sequence's naming by letters", 1476: "hop: the seventh erratum (named by #1484 as builds_on)",
          1478: "hop: The Socket and the Stamp (named by #1484 as builds_on)", 1458: "hop: The Echo and the Stamp (named by #1484 as builds_on)"}
for d, v in adm_deps.items():
    v["reason"] = REASON.get(d, "")
    for k in "DRO":
        v["cands"] += [c["cand_id"] for c in cand[k] if c["dep"] == d][:8]
    v["cands"] += [c["cand_id"] for c in cand["H"] if c["dep"] == d][:2]
S4 = [{"dep": 1722, "lineage_with": 1721, "reason": "the next version of AI Calls You Fake, same sentences; S4"},
      {"dep": 1765, "lineage_with": 1764, "reason": "the next version of The Word That Became Text, same sentence; S4"},
      {"dep": 1777, "lineage_with": 1775, "reason": "ΦΑΙΝΕΤΑΙ ΜΟΙ v2.5, same passage; S4"}, {"dep": 1778, "lineage_with": 1775, "reason": "v2.6; S4"},
      {"dep": 1780, "lineage_with": 1775, "reason": "v2.7; S4"}, {"dep": 1781, "lineage_with": 1775, "reason": "v2.8; S4"},
      {"dep": 1784, "lineage_with": 1775, "reason": "v2.9; S4"}, {"dep": 1785, "lineage_with": 1775, "reason": "v3.1; S4"},
      {"dep": 1791, "lineage_with": 1790, "reason": "A Single Sparrow v1.1, same sentences; S4"},
      {"dep": 1646, "lineage_with": 1613, "reason": "an MPAI naming #1483 among related ids, with #1645; no claim beyond the relation #1613 states; S4"},
      {"dep": 1645, "lineage_with": 1613, "reason": "names the Ω erratum among the works it develops; the relation only; S4"}]
not_admitted = [
    {"deps": [31, 1168, 1170, 1171, 1251], "group": "DOI registries listing #897's Zenodo record", "reason": "a listing, no claim on the entity"},
    {"deps": [283, 1615], "group": "tables listing documents or captures", "reason": "a listing, no claim on the entity"},
    {"deps": [921], "group": "the research basis naming #897 as a composition", "reason": "names #897's essay, not the paper; the claim is #897's and is carried from #897 itself"},
    {"deps": [1735, 1795, 1816, 1832, 1813, 1756], "group": "related-ids lines, bibliographies and finding lists", "reason": "a citation or list entry, no claim on the entity"},
    {"deps": [1475, 1477], "group": "O-class candidates: the sixth-erratum companion and the Augustine erratum", "reason": "each places itself in the sequence; no claim on the Ω erratum. #1475 was listed in hop_from before its reading concluded; its hop candidates are read as the others"},
    {"deps": sorted({c["dep"] for c in cand["H"]} - set(adm_deps) - {1722, 1765, 1777, 1778, 1780, 1781, 1784, 1785, 1791, 1646, 1645}), "group": "hop candidates: deposits citing or cited by an admitted deposit",
     "reason": "read at title and citing relation; cited for other matters; no claim on the entity or its class. Admitted from the hop: #1476, #1478, #1458 (named by #1484's related deposits as builds_on). Read at title and not admitted: the erratum sequence's earlier members (#201, #1048, #1049, #1051, #1052), carried through #1474 and #1484 §VIII; #202 (Revelation First), carried through #1484 §VI as frame, with its own row at /non/revelation-first/"},
]
reading = {"row": ROW,
           "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). Admission by reading: D, a claim on the Ω erratum or its title-claim with the entity named (definition, description, extension, mechanism, measure, limit, prediction, falsifier); R, a relation the archive states between it and an archive object; O, an archive category applied to the entity or to a class the field sources for it: the Sappho 31 erratum sequence (T1-3; #1484 Description). The hop from the deposits admitted at the string pass.",
           "reader": COMPOSER, "pass": "2027-01-01", "candidates": {"D": len(cand["D"]), "D_deposits": len({c['dep'] for c in cand['D']}), "R": len(cand["R"]), "R_deposits": len({c['dep'] for c in cand['R']}),
                                                                "O_direct": sum(1 for c in cand["O"] if c.get("kind") == "O-direct"), "O_class": sum(1 for c in cand["O"] if c.get("kind") == "O-class"),
                                                                "O_deposits": len({c['dep'] for c in cand['O']}), "H": len(cand["H"])},
           "candidate_hashes": hashes, "verdicts": list(adm_deps.values()), "admitted": list(adm_deps.values()), "S4_redundant": S4,
           "rejected": [{"group": n["group"], "reason": n["reason"]} for n in not_admitted], "not_admitted": not_admitted,
           "S5_integrity": [], "arms": {"A_naive": "not composed (§3.9)", "A_prime": "not assembled (§3.9)"},
           "hop": {"from": json.loads((TRV / "config.json").read_text(encoding="utf-8"))["hop_from"], "candidates": len(cand["H"]), "admitted": [1476, 1478, 1458]},
           "lineages": [{"lineage": lin, "instances": sorted({a["dep"] for a in arch if a["lineage"] == lin and isinstance(a["dep"], int)}),
                         "earliest": min(((str(a["date"]), a["dep"]) for a in arch if a["lineage"] == lin and isinstance(a["dep"], int)), default=(None, None))[1]}
                        for lin in sorted({a["lineage"] for a in arch}) if any(isinstance(a["dep"], int) for a in arch if a["lineage"] == lin)],
           "observations": ["The phrase 'mother of the logos' is carried by the string pass into two received texts the paper does not cite: Maximus, Or. 18.7 (through ΦΑΙΝΕΤΑΙ ΜΟΙ from v2.4 and A Single Sparrow) and Philo, De fuga 109 (through How to Write Matthew from Revelation). Both are seated in the originals library and enter the field's reference pool.",
                            "The DOI registries carry #897's Zenodo title with its pending-DOI instruction, the same draft the 27 September composition carded (CAP-5-02)."],
           "counts": {"admitted_deposits": len(adm_deps), "S4": len(S4), "archive_claims": len(arch), "cap_claims": len(C.CAP)}}
row["status"]["procedure"] = row["status"]["procedure"] % len(adm_deps)

verification = {"row": ROW, "date": "2027-01-01", "script": rel(pathlib.Path(__file__)),
                "field_quotes": {"checked": len(FV), "verified": sum(1 for v in FV.values() if v)},
                "archive_quotes": {"checked": len(AV), "verified": sum(1 for v in AV.values() if v[0])},
                "cap_quotes": {"checked": len(CV), "verified": sum(1 for v in CV.values() if v)},
                "archive_offsets": {k: {"file": v[1], "offset": v[2]} for k, v in AV.items()},
                "T1": {"path": Tobj["path"], "sha256": Tobj["sha256"], "identical_to_registry_transcript": T_ENTRY["transcript"].encode("utf-8") == t1},
                "ko_sentences": len(KO), "p_body_words": pw, "pb_body_words": pbw, "measure_surviving": surv, "kernel_entries": len(kernel), "kernel_T": len(kernel_T)}

LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(fieldjson, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TRV / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1), encoding="utf-8")
(INT / "verification.json").write_text(json.dumps(verification, ensure_ascii=False, indent=1), encoding="utf-8")
(V2 / "rows" / (ROW + ".json")).write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")
out = {k: v for k, v in verification.items() if k != "archive_offsets"}
print(json.dumps(out, ensure_ascii=False, indent=1))
print("kernel missing:", kern_missing)
print("KO_B max sims:", measure["max_similarity"], "seq:", seq)
