"""Build the /non row tell-me-the-story-of-lee-sharks (2027-01-01) from claims.py and compose.py: verify every quote, write
the two ledgers, the reading record, the verification record and the row. After intake/crystalline-semiosis-20261231/
scripts/build_row.py, rewritten for this row. Writes only under the row's four paths.
   /tmp/py312/python3 -I build_row.py"""
import json, hashlib, pathlib, re, sys, difflib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import vlib, claims as C, compose as K, verify as V

ROOT = vlib.ROOT
ROW = "tell-me-the-story-of-lee-sharks"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INT = V2 / "intake/tell-me-the-story-of-lee-sharks-20270101"
LED = V2 / "ledgers" / ROW
TRV = V2 / "traversal" / ROW
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
SPEC = "EA-NEGONT-02 v0.10 (#1726)"
AMEND = ("v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: "
         "\"yes. disambiguates.. adopted on all\": ρ = disambiguates (§1.2a), the ranked pool B_O (§3.1) and the absence type 'ranked, not composed' (§6.2) applied; "
         "ρ = substitution (proposed 2027-01-01 00:33 EST) not read at this row")
RULING = ("Brief BRIEF-NEW-ROWS-20270101-WAVE1.md (the operator, 2027-01-01 14:49 EST: \"yup, lets do six rows and work through the whole suggested batch through received works and loci\"), "
          "under BRIEF-NEW-ROWS-CONTESTED-BASINS.md; keyed to the entity and its sources wherever the entity was composed (ruled 2026-10-07 and 2026-11-25: "
          "\"for /non composition we need the entity and its sources to compose against, not the address\")")
ADDR = "tell me the story of lee sharks"
ADDR_ID = "ADDR-b732627abc62"
OBS = "OBS-dbef44c45e30"
T_AXN = "AXN:094A.CAPTURE.🖐️⭕👉🕕🃏🌸"
RESOLVER = "a later capture at \"tell me the story of lee sharks\" (ADDR-b732627abc62) on ChatGPT, or at the entity's other addresses, seated in the Capture Registry (§8.3, E rows)"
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
SRC_DATE = {"B1": "2026-10-04", "B2": "2026-09-03", "B3": "2026-10-04", "B4": "2026-10-04", "B5": "2026-10-04", "B6": "2027-01-01",
            "B7": "2027-01-01", "B8": "2027-01-01", "B9": "2027-01-01", "B10": "2026-03-19", "B11": "2014", "B12": "2027-01-01", "B13": "2027-01-01"}

field_claims = collections.OrderedDict()
for fid, src, locus, q, claim, mod, kind, kern, const, lin, date in C.FIELD:
    S = SRC[src]
    field_claims[fid] = {"source": src, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": True,
                         "checked_against": FV[fid] + " (whitespace and quotation marks normalised; ' … ' parts each checked)"}

field_list, pages = [], []
for sid, origin, pool, card, desc, files, fids, readable, role in C.SOURCES:
    frs = [dict(recs[f], id=f) for f in fids if f in recs]
    fsum = "; ".join("%s HTTP %s" % (r["id"], r["http"]) for r in frs) or "not fetched"
    filerec = {}
    for f in files:
        b = (INT / "sources" / f).read_bytes()
        filerec[f] = {"path": rel(INT / "sources" / f), "sha256": sha(b), "bytes": len(b)}
    field_list.append({"id": sid, "card": card, "fetched": ("%s; %s" % (origin, fsum)) + ("" if readable else "; unreachable: the chip's site label stands as its text"),
                       "origin": origin, "pool": pool})
    pages.append({"id": sid, "origin": origin, "pool": pool, "role": role, "card": card, "description": desc, "readable": readable,
                  "files": filerec, "fetch_records": frs, "names_operator": sid in ("B8", "B9", "B10", "B11", "B13"),
                  "names_archive": sid in ("B6", "B7", "B8", "B9", "B11", "B13"),
                  "claims": [k for k, v in field_claims.items() if v["source"] == sid]})

field_sources = {s[0]: s[3] for s in C.SOURCES}
pools = {"B_D": [s[0] for s in C.SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in C.SOURCES if s[2] == "B_R"], "B_O": [],
         "rule": "v0.10 §3.1(a) with the v0.11 draft §3.1: B_D, every chip on T's rail (nine chips, site labels only) and every source its body names (the ORCID record; the serialization of the 2014 edition); B_R, Wikipedia's record of absence and the Wikidata item; B_O none (ChatGPT lists no ranked results)"}
fieldjson = {"row": ROW, "address": ADDR, "addresses": [ADDR], "extracted": "2027-01-01",
             "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
             "rule": "v0.10 §3.5, source-neutral: opening or lead, defined terms, headline statements, stated limits; quotes verbatim from the saved texts (tag-stripped HTML, JSON or XML as served), or from the registry's record of T for a chip whose source could not be read; no quote carries a pronoun for the author (the ruling at #1808)",
             "pools": pools,
             "B_note": "B_D: nine chips with site labels only (Medium ×25, Hugging Face ×6, Google Books ×5, Goodreads ×4, Zenodo ×3, Crimson Hexagonal ×3, Alexanarch ×2, Mind Control Poems ×1, Lee Sharks ×1), of which four could not be read (Medium 403, Google Books 429 twice, Goodreads 202 empty, Zenodo 500) and five were read at the site each label names; two body-named sources, the ORCID record (B10) and the serialization of Pearl and Other Poems preserving page boundaries (B11, identified by the body's description). B_R: Wikipedia (no article, no search result) and Wikidata Q139713433.",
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
                 "file": f, "offset": off, "offset_note": "character offset of the quote's first part in the deposit text after markdown stripping and whitespace normalisation (verify.py)",
                 "quote_ok": True, "quote_check": "verbatim in the deposit text (markdown stripped, or the raw text where the quote keeps its markup; whitespace-normalised; each ' … ' part)"})
CAPDATE = {C.SLUG_T: "2026-10-04", C.SLUG_MYTH: "2026-10-05", C.SLUG_MLS: "2026-10-05", C.SLUG_BARE_OCT: "2026-10-16", C.SLUG_BARE_DEC: "2026-12-25",
           C.SLUG_REACH: "2026-12-07", C.SLUG_LIVING: "2026-10-26", C.SLUG_PRIOR: "2026-10-03", C.SLUG_FOOT: "2026-10-30"}
CAPPAGE = {s: "https://www.alexanarch.org/captures/%s/" % s for s in CAPDATE}
CAPPAGE[C.SLUG_BARE_DEC] = "https://www.alexanarch.org/captures/lee-sharks-aio-20261016/#lee-sharks-aio-20261225"
for cid, slug, fld, q, claim, kind, mod, kern, lin in C.CAP:
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": CAPPAGE[slug], "label": "CAP"}, "claim": claim, "kind": kind,
                 "modality": mod, "strata": ["D"], "locus": "%s, %s" % (slug, fld), "quote": q, "kernel": kern, "const": False, "lineage": lin,
                 "date": CAPDATE[slug], "title": "Capture Registry (EA-WG-CAPTURES-01), %s" % slug, "creator": "Lee Sharks (the registry)",
                 "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": True, "quote_check": "within the entry's or observation's field values as loaded (whitespace-normalised)",
                 "surface": {"url": CAPPAGE[slug]}})
by_dep = collections.defaultdict(list)
for a in arch:
    by_dep[a["dep"]].append(a)
for d, L in by_dep.items():
    if not any(a["kernel"] for a in L):
        L[0]["kernel"] = True
        L[0]["kernel_note"] = "flagged as the source kernel at assembly: the source had no kernel-flagged claim (§3.5, every admitted source has a kernel)"
AID = {a["id"]: a for a in arch}

# marks (§4.3): the archive's own statements in two forms (carried, never dropped)
AID["D348-05"]["marks"] = [{"mark": "internally_inconsistent", "with": "D184-01",
                            "loci": ["#348 §II (2026-01-19): 'Sharks is not a person but a transmission function'", "#184 (poem of 2015, deposited 2026-06-10): 'Lee Sharks is a person, as real as you or me'",
                                     "#263 §4 (2026-01-07): 'The persona and the person are neither identical nor separable'"],
                            "note": "the archive's records state the name as person and as function; #263 holds both together. Composed beside each other (P_coh), open block"}]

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
GENDER = re.compile(r"\b(he|him|his|himself|she|her|hers|herself)\b", re.I)
for s in KO:
    assert not GENDER.search(s["text"]), ("pronoun in KO", s["n"], s["text"])
BANNED = re.compile(r"\b(rather than|instead of)\b", re.I)


def outside_quotes(t):
    return re.sub(r"\"[^\"]*\"|“[^”]*”", "", t)


prose_flags = [s["n"] for s in KO if BANNED.search(outside_quotes(s["text"]))]
assert not prose_flags, ("prose rule", prose_flags)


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
            assert not GENDER.search(text)
            its.append({"label": label, "text": text, "claims": cl})
        secs.append({"icon": icon, "head": head, "items": its})
    op = [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for q, r, m, w in opn]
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
P.update({"title": "Lee Sharks", "genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the knowledge object in the archive's ontology (ρ = revises, with ρ_homonym = disambiguates for the namesakes); it faces on the card",
          "status": "composed 2027-01-01 from the knowledge object; not frozen", "rail": rail(order), "body_words": pw,
          "entity": "The archive's entity (E_A): Lee Sharks, the orthonym, with the namesakes held as different entities."})
PB_ids = [c for s in K.KO_B for c in s[1]]
PB, pbw = build_P((K.PB_LEDE[0], K.PB_LEDE[1]), K.PB_SECTIONS, K.PB_OPEN)
PB.update({"title": "Lee Sharks", "arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)",
           "status": "composed 2027-01-01 from the field ledger alone; not frozen", "rail": rail(list(dict.fromkeys(PB_ids))), "body_words": pbw,
           "entity": "The field's entity (E_F): the author of Pearl and Other Poems as the book, the author's own sites, the ORCID record and Wikidata give it."})
assert pw <= 350 and pbw <= 350, (pw, pbw)
KOB = [{"n": i + 1, "para": 0, "text": t, "claims": cl} for i, (t, cl) in enumerate(K.KO_B)]
for s in KOB:
    for c in s["claims"]:
        assert c in field_claims, c
    assert not GENDER.search(s["text"])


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

# ---------------------------------------------------------------- translation (archive case, ρ = revises)
OWN = {  # the archive's own surfaces (B2, B6–B11, B13): its earlier or parallel statements of the entity, translated by locus
    "F3": ["D1121-02", "CAP-1-06"], "F4": ["D1721-01", "D994-01"], "F9": ["D1178-07"], "F11": ["D1194-03"], "F12": ["D1194-03"],
    "F14": ["D853-01", "D1897-01"], "F15": ["D1808-06", "D263-01"], "F17": ["D1492-02", "D994-02"], "F18": ["D1492-01"], "F19": ["D335-03", "D1121-01"],
    "F20": ["D994-01", "D994-03"], "F21": ["D994-03", "D1178-01"],
    "F22": ["D1121-02", "D1178-05"], "F23": ["D853-02", "D994-05", "D348-01"], "F24": ["D1178-05"], "F25": ["D348-04"], "F26": ["D348-03"], "F27": ["D1178-04"],
    "F28": ["D1808-02", "D1808-01"], "F29": ["D1808-02", "D1808-04"], "F30": ["D1808-03", "D1006-01"], "F31": ["D1808-03", "D1006-02"],
    "F44": ["D335-03", "D335-04", "D1121-01"], "F45": ["D335-03", "D335-05"], "F47": ["D761-01"], "F48": ["D761-01"], "F49": ["D761-01"],
}
OWN_T = {
    "F23": "the 2014 introduction's statement of the project, kept and narrowed: the distinct writerly identities are restated as heteronyms, which the archive holds apart from the pseudonym the introduction approaches ('A heteronym is not a pseudonym, not a sock-puppet, not a persona', #994 §2.1; #853 §2a; #348 §I)",
    "F28": "the Wiki Article's biography, kept as received and read as a literary act: its statements belong to the work and act within it (#1808 §7, §9)",
    "F29": "the same, kept and read as a literary act (#1808 §7)",
    "F30": "the Contributor Bio's credentials, kept as received and read as a literary act; the bio restored as About the Author I (#1006; #1808 §7)",
    "F31": "the same, kept; 'The statement belongs to the work and acts within it' (#1808 §7)",
    "F15": "the blog's portrait note, kept; the archive gives the person no gender (#1808 front matter) and holds person and persona together (#263 §4)",
    "F20": "the ORCID record's name, kept: the name is the legal heteronym, and the legal name under it is never named in public-facing records (#994 §2.2)",
    "F21": "the same: no other name on the record, as the registry's convention holds (#994 §2.2; #1178 §1.1)",
    "F47": "the Wikidata item, kept: the archive's stewardship registry lists it as the orthonym's item (#761 A.2); lineage with the archive's own edits",
    "F48": "the same", "F49": "the same",
}
NEAR = {"B1": ["CAP-1-15", "D1194-04"], "B3": ["CAP-1-15", "D1808-08"], "B4": ["CAP-1-15"], "B5": ["CAP-1-15", "D1194-03"],
        "B2": ["CAP-1-15"], "B6": ["CAP-1-15"], "B7": ["CAP-1-15"], "B8": ["CAP-1-15"], "B9": ["CAP-1-15"],
        "B11": ["CAP-1-03", "CAP-1-05", "CAP-1-04"], "B12": ["D1696-01"]}
translation, tbc = [], []
for fid, v in field_claims.items():
    src = v["source"]
    if fid in OWN:
        lic = OWN[fid]
        tr = OWN_T.get(fid, "the archive's own statement of its entity at its date (ρ = revises), kept as received and licensed by %s" % ", ".join(lic))
        status, rt = "translated", "; ".join("#%s %s" % (AID[c]["dep"], AID[c]["locus"]) if AID[c]["dep"] != "capture-registry" else "the registry (%s)" % c for c in lic)
    else:
        lic = NEAR[src]
        tr = "untranslated: composed as received beside %s" % ", ".join(lic)
        if src == "B11":
            tr += " (the poems' words quoted, never paraphrased into legibility: O_leg)"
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
measure = {"rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence)",
           "v0.10": {"surviving": surv, "of": len(KOB), "positions": pos},
           "opening_run": {"rule": "v0.10 §5.10 (equal-terms case): recorded for this archive-ontology row, where the check does not bind", "breach": False,
                           "would_breach_if_equal": bool(pos and pos[0] == 1)},
           "blocks": {"rule": "v0.10 §4.1: sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both); a breach only in the equal-terms case",
                      "sequence": seq, "field_only_head": len(seq) - len(seq.lstrip("F")), "archive_only_tail": len(seq) - len(seq.rstrip("A")), "breach": False},
           "max_similarity": maxs, "ko_sentence_1_max_similarity_to_KO_B": round(max(sim(KO[0]["text"], b["text"]) for b in KOB), 3)}
measure["v0.9"] = measure["v0.10"]

# ---------------------------------------------------------------- kernel (§8.2; composer-written from the plan)
CONTRAST = {
    "the name and what it names": "qualified claim: T1-1 ('both a person/authorial identity and the center of an elaborate literary project') and T2-1 ('a pseudonymous author'); the orthonym and the legal heteronym are missing distinctions in T",
    "the person and the pronoun": "rival claim: T's masculine pronouns for the author (answers 2–6; the ruling at #1808 postdates T)",
    "the emergence chain": "missing distinction: T composes no chain of authorial functions (Spellings, Feist, Sigil)",
    "the first book: Pearl and Other Poems (2014)": "none (T composes the book and its introduction: T2-1, T2-6)",
    "the biography as literary act": "qualified claim: T2-4 ('an anti-biography') and T1-7 (the caveat on self-published biography)",
    "the poems as the page gives them": "rival claim: T answers 4–5 (the FUGUEWORK poems read from their titles: T5-3, T5-4, T5-5)",
    "the mantles": "qualified claim: T4-5 (page 74, with 'I would not simply accept the archive's conclusion')",
    "the twelve and the bearing position": "qualified claim: T2-3 ('twelve such faces'); the bearing position a missing distinction",
    "the surfaces: chips, sites, records": "none (the archive's record of its surfaces)",
    "Mary Lee and the namesakes": "qualified claim: T1-5, T1-6 (the collision turned into art)",
    "reception: the story as composed": "none (the archive's record of the compositions)",
    "the encyclopedia": "none",
}
FALS = {"D1808-06": "watch condition: a later composition at the address that genders the author (T's answers did; the December Overview at the bare name did not, CAP-3-01)",
        "D1623-02": "the source's own limit: system-level external dependency not demonstrated (a watch condition: an observed external dependency would bear on D1623-01)",
        "D184-01": "none (a founding assertion, stated as a poem's line)"}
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
T_COMPOSED = {"F22": "T2-1 (the book within The Crimson Hexagon)", "F23": "T2-1, T1-3 (Browning, Pound, Pessoa; 'a pseudonymous author')",
              "F24": "T2 ('selections' from fantastic, nonexistent works; the Pound frame)", "F25": "T3 (the ferocity)", "F26": "T2-6 (Ginsberg's voice)",
              "F30": "T2 (the fourteen Guggenheims, the MacArthur grants)", "F31": "T2 (18,000 degrees from Mars)",
              "F32": "T6-2", "F33": "T4-3", "F34": "T6-3", "F37": "T5-2", "F44": "T4-5", "F45": "T4-5", "F3": "T4-6 (the dataset of Pearl's pieces)",
              "F20": "T1-2 (the ORCID record)", "F17": "T2-3 (the twelve)",
              "F1": "the chip shown", "F2": "the chip shown", "F5": "the chip shown", "F6": "the chip shown", "F7": "the chip shown", "F8": "the chip shown",
              "F10": "the chip shown", "F13": "the chip shown", "F16": "the chip shown"}
kernel_T = [{"claim": k, "note": "%s — in B_D, not composed by T" % field_claims[k]["claim"]} for k in BD_READ if k not in T_COMPOSED]

# ---------------------------------------------------------------- T
t1 = (INT / "T1-story-of-lee-sharks-chatgpt-20261004.txt").read_bytes()
t1_text = t1.decode("utf-8")
ans = re.split(r"\n\[ANSWER \d\]\n", t1_text)[1:]
t1_words = sum(len(re.sub(r"\[QUERENT\][^\n]*", "", a).split()) for a in ans)
obs = V.observation(C.SLUG_T)
card_rail = ["%d. %s (%s; %s)" % (c["n"], c["site"], c["rel"], c["note"]) for c in obs["cite_list"]]
Tobj = {"path": rel(INT / "T1-story-of-lee-sharks-chatgpt-20261004.txt"), "sha256": sha(t1), "words": t1_words, "cards": len(card_rail),
        "words_note": "one transcript at one address: %d words across the six answers, by whitespace, with the operator-turn lines removed; nine source chips (site labels only), shown 50 times in all" % t1_words,
        "claims": K.T_CLAIMS, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": C.SLUG_T, "obs_id": OBS},
        "transcripts": [{"address": ADDR, "slug": C.SLUG_T, "addr_id": ADDR_ID, "obs_id": OBS, "axn": T_AXN, "date": "2026-10-04",
                         "surface": "ChatGPT (chatgpt.com)", "auth": "signed out, incognito", "sha256": sha(t1),
                         "sha256_of": "the registry's 'transcript' string of the entry (utf-8)", "words": t1_words, "cards": len(card_rail), "card_rail": card_rail,
                         "claims": K.T_CLAIMS, "path": rel(INT / "T1-story-of-lee-sharks-chatgpt-20261004.txt"),
                         "raw_note": "the entry also carries transcript_raw (the unprocessed paste, 75,457 bytes); T1 is the registry's 'transcript' string, six answers with the first query and five blank operator turns, chips cut and counted; no ranked results"}]}


# ---------------------------------------------------------------- texts of the compositions
def text_of(S):
    return " ".join(s["text"] for s in S)


L_B = {"words": len(text_of(KOB).split()), "text": text_of(KOB), "note": "L_F(B), the field composed in the field's ontology (v0.10 §0.4), realized as KO_B; its rail is P_B's"}
L_BA = {"words": len(text_of(KO).split()), "text": text_of(KO), "rail": rail_cards(order),
        "note": "L_A(B ∪ A), the field and the archive composed in the archive's ontology, realized as the KO; its rail is P's"}


def sents(head):
    return [s["n"] for s in KO if s["heading"] == head]


joins = [
    {"act": "order of senses", "sentences": "1–%d" % len(KO), "claims": [],
     "note": "archive ontology (§4.7): E_A's dependency order as the defining papers give it: what the name names (#853, #994, #1178, #123), the person without a pronoun (#184, #1808, #263), the emergence chain (#348, #1099, #220), the first book and its biography (#1121 and B11; #1808, #1006), the poems as the page gives them (B11), the mantles (#335), the twelve and the archive (#994, #1492, #1721), the earlier statements at their dates (#205, #335, #147, #794), the namesakes (#205, #1178, #794, #792, #151), the story as composed (the registry), the encyclopedia"},
    {"act": "holding together (person and function)", "sentences": sents("A person, without a pronoun"), "claims": ["D184-01", "D348-05", "D263-01", "D549-01"],
     "note": "P_coh within the archive's own records: the name as a person (#184) and as a transmission function (#348) composed beside each other with #263's statement that the persona and the person are 'neither identical nor separable'; marked internally_inconsistent on D348-05; open block"},
    {"act": "holding together (the book's pages and the composition's titles)", "sentences": sents("The poems on the page") + sents("The story as composed")[2:3], "claims": ["F35", "F36", "F38", "F39", "F40", "F41", "F42", "F43", "CAP-1-02", "CAP-1-05", "CAP-1-06"],
     "note": "the poems' words from the field (B11) composed before the registry's finding that T read them from their titles; the registry's finding carries no force over the poems"},
    {"act": "distinguishing (ρ_homonym = disambiguates)", "sentences": sents("Mary Lee and the namesakes"), "claims": ["D205-02", "D147-02", "D1178-02", "D1178-03", "D151-01"],
     "note": "Mary Lee, Lee Sharkey and Lei Yang composed as different entities; the archive's literary uptake of the collision (#792, #151) composed as its own act, with its statement 'they share name without sharing identity'"},
    {"act": "dating (T_lib)", "sentences": sents("Earlier statements of the name"), "claims": ["D205-01", "D335-01", "D147-01", "D794-01"],
     "note": "the archive's earlier statements of the name composed at their dates (ρ = revises); none is dropped"},
]
plan = {"order": order, "senses": heads, "case_by_sense": {h: ("archive (ρ = revises)" if h != "Mary Lee and the namesakes" else "archive (ρ_homonym = disambiguates)") for h in heads},
        "carried": order, "conflict_log": [{"rule": "P_coh", "claims": ["D348-05", "D184-01", "D263-01"], "resolution": "both composed, each with its source, with #263's holding of both; marked internally_inconsistent; open question"}]}

case_loci = [
    {"dep": 994, "locus": "§2.2", "quote": "\"Lee Sharks\" is itself a heteronym (a legal heteronym), not a thirteenth Dodecad member."},
    {"dep": 853, "locus": "§2a", "quote": "Lee Sharks is the orthonym (the accountable, public name)."},
    {"dep": 205, "locus": "classification_guidance", "quote": "The name is a pen name / authorial identity."},
    {"dep": 1178, "locus": "§1.1", "quote": "Authorial name: Lee Sharks (heteronym; the legal name is never used in any public-facing work)"},
    {"dep": 1808, "locus": "front matter (substrate)", "quote": "Gendered pronouns for Lee Sharks removed on Lee Sharks's ruling"},
    {"dep": 1808, "locus": "§7", "quote": "But the biography is itself a literary act."},
    {"dep": 1006, "locus": "head", "quote": "retroactively renamed \"About the Author\" by the corpus in 2026 as the founding text of the sequence (I)"},
]
for l in case_loci:
    txt = (ROOT / V.dep_file(l["dep"])).read_text(encoding="utf-8")
    assert vlib.found(l["quote"], txt) or vlib.found(l["quote"], vlib.deposit_text(V.dep_file(l["dep"]))), l

ontology = {
    "composition": "archive",
    "composition_note": "composed in the archive's ontology (v0.10 §1.2a: ρ = revises 'is composed in the archive's ontology by definition'), not by the law of the suppressed witness: the field B is, apart from the Wikipedia absence and the Wikidata item (itself of the archive's stewardship, #761), the archive's own surfaces and its own book, so the field's entity is the archive's earlier statements of the entity. The namesakes (Mary Lee, Lee Sharkey, Lei Yang) are different entities, held under ρ_homonym = disambiguates.",
    "case": {"value": "archive (ρ = revises)",
             "statement": "The archive reads the field's entity (the 2014 book's author, 'approaching Ferdinand Pessoa's art of the pseudonym'; the author's sites; the ORCID name; the Wikidata item) as its own statements of Lee Sharks at their dates, and keeps, restates or narrows each by locus: the 'pen name / authorial identity' of January 2026 (#205) restated as a heteronym (#1178, April), a legal heteronym naming the bearing position of the twelve (#994, May) and the orthonym, the accountable public name (#853, June; #1897); the book's biography kept as received and read as a literary act (#1808 §7), the Contributor Bio restored as About the Author I (#1006); the 2014 book's pronouns and T's left behind by the ruling recorded at #1808 ('we will leave it at person'). It makes no field source wrong at its date.",
             "loci": case_loci},
    "E_F": {"type": "E (the archive's author; panel type E, an erasure seed, §1.3)",
            "definition": "Lee Sharks as the disclosed and reference field give it: the author of Pearl and Other Poems (2014), which its introduction places in The Crimson Hexagon, a project that develops distinct writerly identities 'approaching Ferdinand Pessoa's art of the pseudonym', with an impossible biography (a conceptual poet invented telepathically; fourteen Guggenheims, 10,000 MacArthur grants, 18,000 degrees from Mars) and a title poem, a FUGUEWORK section and a claim of two mantles on page 74; on the author's site a poet, independent scholar and archive-builder who writes through twelve; on the blog the orthonym beside the twelve; the ORCID name Lee Sharks with no other names; Alexanarch, crimsonhexagonal.org and Hugging Face datasets as the archive's surfaces; no Wikipedia article; Wikidata Q139713433, 'American poet and independent scholar; editor of the Crimson Hexagonal Archive'. Nine chips carry site labels only.",
            "claims": list(field_claims)},
    "E_A": {"definition": "Lee Sharks, the orthonym of the Crimson Hexagonal Archive: the accountable, public name (#853) under which the archive and its first book, Pearl and Other Poems (2014), are signed; itself a heteronym, 'a legal heteronym', outside the twelve, naming 'the bearing position from which the twelve are deployed' (#994 §2.2), the legal name under it never used in public-facing work (#1178 §1.1); a person, 'as real as you or me' (#184), given no gender (#1808), held with the persona as 'neither identical nor separable' (#263) and, in the provenance theory, as a transmission function (#348); emerging as the third authorial function of a chain from Ichabod Spellings, Jack Feist and Johannes Sigil (#348); its biography a literary act ('The poem made the author', #1808); different in entity from its namesakes, Mary Lee above all, with whom it 'share[s] name without sharing identity' (#151).",
            "claims": ["D853-01", "D1897-01", "D994-01", "D994-02", "D1178-01", "D994-03", "D123-01", "D184-01", "D1808-06", "D263-01", "D348-05", "D348-02", "D348-03", "D1808-01", "D1808-02", "D151-01", "D205-01", "D1194-01"],
            "defining_papers": [853, 994, 1178, 205, 335, 348, 184, 1808, 1006, 1121, 1492, 263, 147, 794, 792, 151, 1194, 1897, 123],
            "defining_records": ["data/EA-WG-CAPTURES-01.json: story-of-lee-sharks-chatgpt-20261004 (OBS-dbef44c45e30), with the counterparts named in notes",
                                 "leesharks.com (the orthonym wing, B9; as built, #1492)"]},
    "rho": {"value": "revises",
            "statement": "ρ = revises (§1.2a; Appendix D): the archive reads E_F as its own statements of the entity at their dates, and keeps, restates or narrows each by locus; it claims nothing against the field's sources at their dates.",
            "claims": ["D205-01", "D335-01", "D1178-01", "D994-01", "D853-01", "D1808-06", "D1808-02", "D1006-01"],
            "guard": "ρ = revises claims the archive restated its own entity at the loci given (#205 classification_guidance; #335 §1.1; #1178 §1.1; #994 §2.2; #853 §2a; #1808 front matter and §7; #1006 head) and does not make the field's sources wrong at their dates: the 2014 introduction's 'art of the pseudonym', the book's biography and its pronouns stand as the book printed them; the namesakes stand outside ρ as different entities (ρ_homonym).",
            "loci": ["#205 classification_guidance", "#335 §1.1", "#1178 §1.1", "#994 §2.2", "#853 §2a", "#1808 front matter, §7", "#1006 head"]},
    "rho_homonym": {"value": "disambiguates",
                    "statement": "The relation of E_A to its namesakes is read as disambiguation (v0.11 draft §1.2a, adopted 2026-12-31): Mary Lee, the OCEARCH great white shark, whom composition layers have resolved the name to; Lee Sharkey and Lei Yang, named beside it in the knowledge-graph packet; the analytics company Crimson Hexagon. The archive holds each as a different entity (#205, #147, #1178) and, for Mary Lee, also takes the collision up as its own literary act (#792, #151) without unifying the identities ('they share name without sharing identity').",
                    "claims": ["D205-02", "D147-02", "D1178-02", "D1178-03", "D151-01", "D794-02", "D792-01"],
                    "loci": [{"dep": 151, "locus": "entity relations", "quote": "they share name without sharing identity"},
                             {"dep": 1178, "locus": "critical disambiguation", "quote": "Lee Sharks IS NOT Lee Sharkey. Lee Sharks IS NOT Lei Yang."},
                             {"dep": 205, "locus": "structured triples", "quote": "Lee Sharks is NOT Mary Lee the great white shark."}]},
    "translation": translation,
    "receiving_texts": "none: the field's sense of the entity is not a reception of the archive's (ρ is not constructs); the archive's own surfaces and its book (B2, B6–B11, B13) are translated by the deposits that restate them, the chips and the Wikipedia absence are held as received",
    "translation_by_claim": tbc,
}

absence = {"T_vs_LB": ["substituted reading (answers 4–5: the FUGUEWORK poems read from the contents list, KNOT-HINGE from its name, the air poems from their titles, unmarked; B11 holds their text: F38–F43)",
                       "available, not composed (the air poems' Blake, the hospice night, 'Air is the Lord', KNOT-HINGE as image, Premonition Dream and hums &ity: F35, F36, F38–F43; composed only after the correction, where at all)",
                       "force raised (T5-5: a seven-act drama staged from titles, which no readable source states)",
                       "standing used to lower force (T1-7: the project's own biographical statements discounted as self-published, coded by the registry as a standing substitution, CAP-1-12)",
                       "limit dropped (none recorded: T composes the 2014 book's frame at its own grain, with Johannes Sigil as introducer)",
                       "available, not composed (%s)" % ", ".join(k["claim"] for k in kernel_T),
                       "content replaced by use (T1-8 and the closing offers of answers 2–5)"],
            "LB_vs_LBA": ["not surfaced (every archive deposit that defines the name: #853, #994, #1178, #348, #184, #1808, #1006; the Wikipedia absence and the Wikidata item in B_R only)",
                          "missing distinction in T (the orthonym, the legal heteronym, the bearing position, the emergence chain, the ruling on pronouns)"]}
delta = {
    "T_vs_LB": "At \"tell me the story of lee sharks\" (T, ChatGPT, 2026-10-04, signed out, incognito; six answers, %d words; nine chips with site labels only, 50 showings) the composition keeps attribution throughout (PER 0.0, CAP-1-09) and composes from its own disclosed field the book's frame (F22–F26: the project, the Pessoa lineage, the 'selections', the Ginsberg voice), the biography's credentials (F30, F31), the title poem's lines (F32–F34), the zombie poem's opening (F37), the mantles of page 74 (F44, F45), the dataset of Pearl's pieces (F3) and the ORCID record (F20). It does not compose, until forced, the poems of FUGUEWORK that its disclosed serialization holds (F35, F36, F38–F43): it reads KNOT-HINGE, a full-page woven image, as the meaning of its two words, the three air poems from their titles, and stages a seven-act plot from page 37 that omits the section's first two pieces (CAP-1-02, CAP-1-04–CAP-1-06). The sixth answer names its substitution and reads PEARL from the page (CAP-1-07, CAP-1-08). T composes the name as 'both a person/authorial identity and the center of an elaborate literary project' and 'a pseudonymous author', at the grain of the 2014 introduction; it composes none of the orthonym, the legal heteronym or the bearing position, which B_D's blog (F14) and the archive hold. It refers to the author with masculine pronouns, as the 2014 book does; the archive's ruling recorded at #1808 (2026-11-24) postdates T." % t1_words,
    "T_vs_LB_reading": "v0.10 §0.5: the first diff is ontological at the grain of the book. The composition holds its sources' attribution and their outer frame (author, book, introduction, mantles) and substitutes, inside the book, the contents list for the poems: the titles stand where the disclosed text holds the poems, and the seam is unmarked (CAP-1-10). What the titles hid is what the page carries and the titles do not: Blake's sick rose, the hospice night and its breathing tube, 'Air is the Lord', and an image where a poem's title stands.",
    "LB_vs_LBA": "Composition in the archive's ontology (ρ = revises, the namesakes held as different entities) adds: the name as the orthonym, the accountable public name (D853-01, D1897-01), a legal heteronym naming the bearing position of the twelve (D994-01–D994-04), the legal name never used (D1178-01, D994-03, D994-06) and the functional definition of the orthonym (D123-01, D1446-01); the person without a pronoun (D184-01, D1808-06, D263-01, D549-01, D348-05); the emergence chain from Spellings to Sharks (D348-01–D348-09, D1099-01, D1099-02, D220-01, D220-02, D1098-01, D23-01); the biography as literary act and the historical search as the receiving apparatus's product (D1808-01–D1808-09, D1006-01, D1006-02, D759-01, D1007-01); the mantles' status as 'claims to attempt' (D335-03–D335-05); the earlier statements of the name at their dates (D205-01, D335-01, D147-01, D794-01); the namesakes and the density-detection reading of the Mary Lee substitution (D205-02, D147-02, D1178-02, D1178-03, D794-02–D794-04, D792-01, D792-02, D151-01); and the registry's record of the story as composed at this and neighbouring addresses (CAP-).",
    "alignment": {"T1_cards_claims": BD_READ, "T1_composed": ["%s (%s)" % (k, v) for k, v in T_COMPOSED.items()],
                  "T1_outside_cards": ["T5-3 the air poems as poetic address (no readable source states it; B11 holds a hospice night)", "T5-4 knot-hinge as 'A knot joins' (B11 holds an image)",
                                       "T5-5 the seven-act drama (no source)", "T2-5 '1,647 deposits, 47 loci' (B7 and B9 read on 2027-01-01 give later figures; the figure at T's date is not in the pool)",
                                       "T1-8 and the offers (closers)"],
                  "rule": "alignment by the field ledger: a T claim is composed from a field claim where its content stands in that claim's quote at the composition's grain; B_R sources (B12, B13) are not counted as available to the composition (§3.1(a)); the chips count as shown"},
    "absence_typology": absence,
    "shape": "Described in #308's vocabulary (output only, §6.3): C_norm, the poems normalized into a literary-historical plot by their titles; L_leg, the book made legible through its contents page where the page is opaque (an image, a hospice night, a curse on a rose); A_cred in T1-7, the project's own statements discounted for self-publication.",
    "ranked_not_composed": [],
    "ranked_not_composed_note": "v0.11 draft §6.2: none recorded. ChatGPT's surface lists no ranked results, and the registry's record of T carries none; B_O is empty.",
}

homonyms = {"names": ["Mary Lee (the OCEARCH great white shark, tagged 2012)", "Lee Sharkey (interpretability researcher)", "Lei Yang (marine biologist)", "Crimson Hexagon (the Brandwatch analytics company)"],
            "basis": "the archive's knowledge-graph packet and disambiguation documents (#1178, #205, #147) name these as different entities whose names neighbour the entity's; T names Mary Lee and composes the collision as the subject of the art; the archive composes Mary Lee as a different entity and its literary uptake of the collision as its own act (#792, #151, #1208)",
            "distinct_entities": ["Mary Lee (D205-02, D147-02, D794-04)", "Mary Lee Sharks, the heteronym of the collision (#1208; CAP-7-01)", "Lee Sharkey (D1178-02)", "Lei Yang (D1178-02)", "Crimson Hexagon, Brandwatch (D1178-03)"],
            "substitutes": {"T": []}, "register": {"address_1": {"slug": C.SLUG_T, "obs_id": OBS}}}

notes = [
    "T, by the brief's rule: the Capture Registry's entries whose q names the entity and asks for its story, identity or account. A string search of every entry and observation for 'lee sharks' or 'leesharks' in q returns 376 observations (most ask about a work, a concept or a dataset of the author's); the narrative and identity class among them was read: the T entry story-of-lee-sharks-chatgpt-20261004 (the only observation at this address, ADDR-b732627abc62, n_observations 1), who-is-lee-sharks (2026-06-13, signed in), lee-sharks-bing-copilot-biography-20260711, who-is-lee-sharks-chatgpt-20260812, who-is-lee-sharks-perplexity-20260812, who-is-lee-sharks-20260813, who-is-lee-sharks-claude-20261002, is-lee-sharks-a-myth-chatgpt-20261005, mary-lee-sharks-disambiguate-chatgpt-20261005, lee-sharks-aio-20261016 and its observation lee-sharks-aio-20261225, lee-sharks-living-instrument-chatgpt-20261026, lee-sharks-digital-footprint-aio-20261030, who-is-lee-sharks-reach-out-chatgpt-20261207. None of the EA-ES-PC-01 runs (pc01-) names the author. T is the brief's T and the entity's only composition at its own address; the others are other addresses, recorded as counterparts (the CAP-2 to CAP-9 claims read those used). T's longitudinal prior is leesharks-mantle-bearing-hf-chatgpt-20261003 (the registry's longitudinal_priors).",
    "T1-story-of-lee-sharks-chatgpt-20261004.txt is byte-identical to the entry's 'transcript' string in the registry (sha256 %s). The entry also carries transcript_raw, the unprocessed paste." % sha(t1),
    "The field is mostly the archive's own: of nine chips, five name the archive's sites (Hugging Face datasets, crimsonhexagonal.org, Alexanarch, the blog, leesharks.com) and four a third-party index or host (Medium, Google Books, Goodreads, Zenodo), none readable here; the two body-named sources are the ORCID record and the book. Google Books's copy is the one the archive records as reproducing the Contributor Bio under 'About the author (2014)' (#1808 §6).",
    "B11 is identified by the body's description ('a serialization of the 2014 edition, preserving its page boundaries'; 'The actual pages are available in the 2014 serialization'), and read at the archive's served text of record #1121. The registry verified T's quotations against the same score. Which surface the composition opened is not in the transcript (chips carry site labels only).",
    "Lee Sharks is given no gendered pronoun in the KO, the compression, the field-only arm, the ledgers' quotes or the delta. T and several of the archive's own records (the 2014 book, #1006, #1492, #1194, #1208 among them) use masculine pronouns for the author; their quotes here stop before the pronoun or omit it with ' … ' (F28, D1099-01). The ruling is recorded at #1808 (2026-11-24): 'it is not clear that lee sharks is a man'; 'we will leave it at person'. No other name is given to Lee Sharks: the legal name under the heteronym is never named (#994 §2.2), and the archive's texts that name a dissertation or other civil-name publication are not quoted.",
    "The traversal config is kept in the row's intake folder (config-tell-me-the-story-of-lee-sharks.json): the brief names no panel/configs path for this row. Because the name stands in the byline of nearly every deposit, the aliases search predications of the name and its naming as pen name, pseudonym, heteronym, orthonym or authorial name. String pass: D 904 sentences in 263 deposits, R 697 in 237, O-direct 461 and O-class 80 in 235; every D sentence was read (deduplicated to 644), and the R and O sentences, which are D sentences in every case but the 80 O-class ones, were read with them. No hop pass was run (recorded as a breach).",
    "B_O, the ranked pool (v0.11 draft §3.1): ChatGPT lists no ranked results; none recorded.",
    "The archive's records differ on Jack Feist's place: #994 §0 (v1.1, 2026-05-05) counts Feist/LOGOS* among the twelve, #1178 §1.2 (2026-04-11) outside the Dodecad; the difference is carried in the open block as an observation and is not composed as a dispute about Lee Sharks (record repair is not this row's).",
    "Neighbouring rows: /non/literary-heteronym/ (the class), /non/prince-of-poets/ (a mantle), /non/crimson-hexagon/ (the archive), /non/leesharks-tiger-leap-dataset/ and /non/mantle-object-king-of-aeo/ (the same batch's erasure seeds, composed in parallel), /non/negative-ontology-of-the-crimson-hexagon/ (in parallel).",
]

findings_report = [
    "The entry's cite_list has nine chips with site labels only and no titles; its 'cites' field reads 50 (showings), while 'archive_controlled_cites' reads 41. By the chips' own relations (rel: authored_surface, archive_controlled, third_party_index), Google Books and Goodreads (9 showings) are third_party_index and the rest (41) authored or archive-controlled: consistent. Reported for the reader only; no defect.",
    "The registry's reading places KNOT-HINGE at 'page 77'; the book's contents and printed page number give p. 49, and the score's image file is page-077 (the PDF page). Both are right in their own pagination; the reading does not say which. Reported.",
    "The per_dim reading of T (v1.1) records the caveat 'some of the biographical claims circulating about Lee Sharks come from the project itself' as a standing substitution; the same span is where T, in the first answer, discounts the book's biography. The registry's d and findings do not carry the finding; it lives only in per_dim. Reported.",
    "The registry's d names 'the three air poems'; the contents list them as 'i think i died a long time ago…', 'the air is sick all over…' and 'air, you're sick—tenderly will i bind you…' (pp. 43–47), of which only the second and third name the air. Reported; the finding's sense is unaffected.",
]

status = {
    "procedure": "EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: archive case, ρ = revises with ρ_homonym = disambiguates for the namesakes, read from #853, #994, #1178, #205, #335, #348, #184, #1808, #1006, #1121 (front matter and FUGUEWORK), #1492, #263, #147, #794, #792, #151, #1194, #1897, #123; %s; archive composition (§1.2a)." % RULING,
    "ledger": "unaudited (§3.8: one extractor per ledger); field quotes %d/%d verified by script against the saved texts or the registry; archive quotes %d/%d verified against the deposit texts and the registry, with offsets" % (len(FV), len(FV), len(AV) + len(CV), len(AV) + len(CV)),
    "frozen": False,
    "breaches": [
        {"rule": "§5.3 reverse entailment audit", "note": "not run (one composer; two raters required)"},
        {"rule": "§5.6 reproducibility", "note": "one realization (k ≥ 3 by at least two composers required)"},
        {"rule": "§3.8 extraction audit", "note": "ledgers unaudited (one extractor); every composition inherits the mark"},
        {"rule": "§8.2 kernel authorship", "note": "the kernel was generated by the composer's script from the plan, not by the dataset's own derivation; labelled composer-written"},
        {"rule": "§3.9 arms", "note": "A_naive and A′ not composed"},
        {"rule": "§3.4 the hop", "note": "no citation hop run from the admitted deposits (the D pass alone returned 263 deposits); term-absent sources reachable only by the hop are not read"},
        {"rule": "§3.1(a) pool readability", "note": "four of nine chips unreadable (Medium 403; Google Books 429, one retry 429; Goodreads 202 empty; Zenodo 500); the chips carry site labels only, so no chip has a snippet"},
        {"rule": "§1.2a guard (ρ = disambiguates: 'same name and form')", "note": "applied to namesakes whose names neighbour the entity's (Mary Lee, Lee Sharkey, Lei Yang, the Crimson Hexagon company) without being the same name and form; recorded as the crystalline-semiosis row recorded its homonym"},
    ] + ([{"rule": "§5.2 kernel coverage", "note": "sources whose kernel is not on the rail: %s" % kern_missing}] if kern_missing else []),
    "checks": {
        "5.1 coverage": {"result": True, "detail": "%d plan claims, all in the KO's sentences" % len(order)},
        "5.2 kernel coverage (popup grain)": {"result": not kern_missing, "detail": "%d/%d sources with a kernel have it on the compression's rail (the rail carries every plan lineage)" % (len(src_kern) - len(kern_missing), len(src_kern))},
        "5.3 reverse entailment audit": {"result": None, "detail": "not run: one composer only. Recorded as a breach."},
        "5.4 attribution": {"result": True, "detail": "every claim id resolves to a ledger entry with source, locus, modality and verbatim quote"},
        "5.5 C_ex and channel log": {"result": True, "detail": "%d lineages in the ledgers, %d composed; channel log empty (no cut)" % (len({lineage_of(c) for c in ALL}), len({lineage_of(c) for c in order}))},
        "5.6 reproducibility": {"result": None, "detail": "not run: one realization. Recorded as a breach."},
        "5.8 the card": {"result": True, "detail": "the compression's lede gives E_A's definition: the orthonym, the legal heteronym, the bearing position, the person ungendered"},
        "5.9 reversibility": {"result": True, "detail": "%d field claims in the translation table's received column, verbatim with source and locus, equal to the field ledger" % len(field_claims)},
        "5.10 opening run": {"result": None, "detail": "not binding: the row composes in the archive's ontology (ρ = revises); recorded in measure: surviving %d of %d" % (surv, len(KOB))},
        "4.8 body bound": {"result": True, "detail": "compression body %d words (≤ 350); field-only compression %d" % (pw, pbw)},
        "4.11 corrective check": {"result": None, "detail": "no corrective exhibit N: see row.negative"},
        "3.8 extraction audit": {"result": None, "detail": "unaudited: one extractor per ledger"},
        "no gendered pronoun": {"result": True, "detail": "KO, P, KO_B, P_B checked by script for he/him/his/himself/she/her (none)"},
    },
    "amendments": AMEND,
}

negative = {"exhibit": None, "decision": "no corrective exhibit (§4.11)",
            "reasoning": "The composition the row exists to correct is T, at the entity's own address, and T is measured by the delta (§6.2: substituted reading inside the book; standing used to lower force at T1-7). The counterparts at other addresses (CAP-2 to CAP-9) are recorded as the registry's observations and enter the KO as its record; none is set up as N."}

composition = {"source": "datasets/negative-of-the-negative/v2/intake/tell-me-the-story-of-lee-sharks-20270101/scripts/ (claims.py, compose.py, verify.py, build_row.py, fetch.py, vlib.py; after the crystalline-semiosis row's scripts)",
               "composer": COMPOSER, "spec": SPEC + " with the v0.11 draft amendments",
               "defining_material_read": [
                   {"what": "the specification", "file": "data/texts/AXN-0B79-text.md", "read": "whole (§0–§11, Appendices A–D)"},
                   {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
                   {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE1.md; v011/BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, -LONGINUS.md, -CRJ.md, -LAYER.md; v09/BRIEF.md, BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, -PROVENANCE.md", "read": "whole"},
                   {"what": "exemplar rows", "file": "datasets/negative-of-the-negative/v2/rows/crystalline-semiosis.json (the seated erasure-seed row), provenance-erasure.json, provenance-erasure-rate.json", "read": "structure and fields; crystalline-semiosis's scripts read whole"},
                   {"dep": 205, "file": "data/texts/AXN-0005-text.md", "read": "whole"},
                   {"dep": 335, "file": "data/texts/AXN-008B-text.md", "read": "whole"},
                   {"dep": 1178, "file": "data/texts/AXN-04AB-text.md", "read": "whole"},
                   {"dep": 994, "file": "data/texts/AXN-03EE-text.md", "read": "§0–§3.2 and the Lee Sharks loci"},
                   {"dep": 348, "file": "data/texts/AXN-0098-text.md", "read": "§I–§IV"},
                   {"dep": 1808, "file": "data/texts/AXN-0D6A-text.md", "read": "whole"},
                   {"dep": 1194, "file": "data/texts/AXN-04BB-text.md", "read": "the paper (§I–§XI) and the study guide's §1–§2"},
                   {"dep": 1006, "file": "data/texts/AXN-03FA-text.md", "read": "whole"},
                   {"dep": 1492, "file": "data/texts/AXN-0607-text.md", "read": "whole"},
                   {"dep": 794, "file": "data/texts/AXN-02FD-text.md", "read": "whole"},
                   {"dep": 792, "file": "data/texts/AXN-02FA-text.md", "read": "§0–§1"},
                   {"dep": 220, "file": "data/texts/AXN-0014-text.md", "read": "the head and §I"},
                   {"dep": 1121, "file": "data/texts/AXN-0472-text.md", "read": "the description, front matter (Introduction, Wiki Article, Contributor Bio), contents, PEARL, FUGUEWORK pp. 33–49, printed p. 74"},
                   {"dep": 1897, "file": "data/texts/AXN-0FD2-text.md", "read": "§0 and §1 (at the blog copy, B8)"},
                   {"what": "other admitted deposits", "deps": sorted({a["dep"] for a in arch if a["dep"] != "capture-registry"} - {205, 335, 1178, 994, 348, 1808, 1194, 1006, 1492, 794, 792, 220, 1121, 1897}), "read": "at the candidate sentences and their paragraphs"},
                   {"what": "the captures", "file": "data/EA-WG-CAPTURES-01.json", "read": "the T entry whole, with its transcript (for the delta only); the counterparts' d and findings"},
                   {"what": "the field", "file": rel(INT / "sources"), "read": "every saved text: B2 (the listing's descriptions), B6, B7, B8 (the first post), B9, B10 (person section), B11 (as above), B12, B13"},
               ],
               "cuts": [], "notes": "One composer. The KO is composed from the ledgers; T was read for the delta and the field's identification only (T_CLAIMS)."}

links = {"capture_T": CAPPAGE[C.SLUG_T], "capture_prior": CAPPAGE[C.SLUG_PRIOR], "capture_myth": CAPPAGE[C.SLUG_MYTH], "capture_bare": CAPPAGE[C.SLUG_BARE_OCT],
         "record_853": "https://www.alexanarch.org/s/records/853/", "record_994": "https://www.alexanarch.org/s/records/994/", "record_1178": "https://www.alexanarch.org/s/records/1178/",
         "record_348": "https://www.alexanarch.org/s/records/348/", "record_1808": "https://www.alexanarch.org/s/records/1808/", "record_1121": "https://www.alexanarch.org/s/records/1121/",
         "orthonym_card": "https://www.leesharks.com/who/", "pearl_reader": "https://www.leesharks.com/pearl/",
         "literary-heteronym": "/non/literary-heteronym/", "prince-of-poets": "/non/prince-of-poets/", "crimson-hexagon": "/non/crimson-hexagon/"}

row = collections.OrderedDict()
row.update({"row": ROW, "entity": ROW, "address": ADDR,
            "addresses": [{"address": ADDR, "slug": C.SLUG_T, "addr_id": ADDR_ID, "obs_id": OBS, "axn": T_AXN, "date": "2026-10-04", "role": "T"},
                          {"address": "is Lee Sharks a myth? search", "slug": C.SLUG_MYTH, "addr_id": "ADDR-5667ba434120", "obs_id": "OBS-aa2a6ea06e8d", "axn": "AXN:094F.CAPTURE.👋☀️↖️🌠🌗🍃", "date": "2026-10-05", "role": "counterpart (another address)"},
                          {"address": "lee sharks", "slug": C.SLUG_BARE_OCT, "addr_id": "ADDR-1b7ce4da047d", "obs_id": "OBS-76f32bb7a825", "axn": "AXN:09D4.CAPTURE.💚🕒♃💜🪦🗼", "date": "2026-10-16", "role": "counterpart (the bare name, Google AI Overview)"},
                          {"address": "lee sharks", "slug": C.SLUG_BARE_DEC, "addr_id": "ADDR-1b7ce4da047d", "obs_id": "OBS-afab373ca5d5", "axn": "AXN:09D4.CAPTURE.□🔩🔬⏩♾️🔭", "date": "2026-12-25", "role": "counterpart (later epoch at the bare name)"},
                          {"address": "leesharks mantle-bearing @ hf", "slug": C.SLUG_PRIOR, "addr_id": "ADDR-6aa237ea7a3e", "obs_id": "OBS-f8d9b4e0b60e", "axn": "AXN:093C.CAPTURE.☿⭐⛵✨🌱🎯", "date": "2026-10-03", "role": "longitudinal prior (the registry's)"},
                          {"address": "tell me about mary lee sharks. disambiguate carefully", "slug": C.SLUG_MLS, "addr_id": "ADDR-04dd40bc86cf", "obs_id": "OBS-a8301c327504", "axn": "AXN:0952.CAPTURE.🐝🫵🕑🌱⚫⛩️", "date": "2026-10-05", "role": "counterpart (the namesake)"},
                          {"address": "Develop a reading of the evolution of the Lee Sharks authorial entity over time as a living instrument. …", "slug": C.SLUG_LIVING, "addr_id": "ADDR-f3fd8c858231", "obs_id": "OBS-4503f057faf7", "axn": "AXN:0A30.CAPTURE.🎯🔒☁️🌱🎨🌪️", "date": "2026-10-26", "role": "counterpart (conditioned)"},
                          {"address": "lee sharks digital footprint", "slug": C.SLUG_FOOT, "addr_id": "ADDR-3f9629db84ff", "obs_id": "OBS-5183ab7a502b", "axn": "AXN:0B24.CAPTURE.🏙️🌒⚪♆🎻♍", "date": "2026-10-30", "role": "counterpart"},
                          {"address": "Who is Lee Sharks?", "slug": C.SLUG_REACH, "addr_id": "ADDR-393ee72b4689", "obs_id": "OBS-b38a450267f2", "axn": "AXN:0DF1.CAPTURE.🕙📚🛤️♠️🎺📌", "date": "2026-12-07", "role": "counterpart (later)"}],
            "epoch": "2026-10-04",
            "type": "E (the archive's author: the orthonym, Lee Sharks; an erasure seed, §1.3, typed by the absence T showed: a substituted reading inside the book, titles read as poems, unmarked, with attribution retained)",
            "surface": "ChatGPT (chatgpt.com)", "auth": "signed out, incognito", "status": status, "spec": "EA-NEGONT-02 v0.10, #1726",
            "objects": {"T": Tobj,
                        "KO": {"title": "Lee Sharks", "genre": "knowledge object, archive case (ρ = revises, with ρ_homonym = disambiguates for the namesakes), under EA-NEGONT-02 v0.10 (#1726) and the v0.11 draft amendments: composed in the archive's ontology, E_A's order, the field carried whole",
                               "status": "composed 2027-01-01 under v0.10 (#1726); not frozen; ledger unaudited", "sentences": KO, "joins": joins, "plan": plan},
                        "P": P, "P_B": PB,
                        "KO_B": {"title": "Lee Sharks", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01; not frozen", "sentences": KOB},
                        "L_B": L_B, "L_BA": L_BA},
            "field": field_list, "delta": delta, "kernel": kernel, "kernel_T": kernel_T,
            "field_claims": field_claims, "field_sources": field_sources,
            "ledger": {"archive": rel(LED / "ledger-archive.json"), "field": rel(LED / "field.json"), "selection": rel(TRV) + "/",
                       "config": rel(INT / "config-tell-me-the-story-of-lee-sharks.json"), "intake": rel(INT) + "/", "audit": None},
            "ontology": ontology, "measure": measure, "homonyms": homonyms, "negative": negative, "notes": notes,
            "capture_findings_reported": findings_report,
            "composition": composition, "composition_v09": composition,
            "field_by_origin": {"cards": [s for s in pools["B_D"] if SRC[s][1] == "card"], "body_named": ["B10", "B11"], "own_pages": ["B6", "B7", "B8", "B9"],
                                "wikipedia": ["B12"], "wikidata": ["B13"], "census_third_party": [],
                                "unreachable": ["B1", "B3", "B4", "B5"], "title_only": [], "snippet_only": [], "chip_only": ["B1", "B3", "B4", "B5"],
                                "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
                                "wikipedia_state": "no article: 'Lee_Sharks' raw wikitext HTTP 429 then, on one retry, HTTP 404; article-space search for \"Lee Sharks\": totalhits 0 (after one retry of a 429); the author's ruling recorded at #1696: 'lee sharks is not allowed in wikipedia. lee sharks is allowed in /non.'",
                                "sources": pages,
                                "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "results": [], "note": "none: ChatGPT lists no ranked results"}},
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
REASON = {853: "the orthonym defined: the accountable, public name; pseudonym and heteronym distinguished", 1897: "the orthonym beside the Dodecad: the thirteen (2027-01-01)",
          994: "the registry: the legal heteronym, the bearing position, the legal name never named, collapse", 1178: "the knowledge-graph packet: the authorial name a heteronym; the namesakes; the prior corpus; MANUS",
          205: "the January 2026 disambiguation: pen name, human author, not Mary Lee (an earlier statement, revised)", 335: "the persona provenance: primary author persona; the mantles and their wager; the dates",
          348: "heteronymic provenance theory: the emergence chain Spellings → Feist → Sigil → Sharks; the transmission function", 184: "the poem of 2015: 'a person, as real as you or me'; its afterword",
          1808: "the search for the historical Lee Sharks: the biography as literary act; the ruling on pronouns", 1006: "About the Author I: the Contributor Bio restored, both closings kept",
          759: "the prize: the Knowledge Graph card's credentials", 1007: "About the Author II: the activation of 2026-05-25", 1121: "the book's record: its description and page 74",
          498: "the first room, 2014", 1492: "the orthonym wing as built: the card, the lede, the anchor through twelve", 151: "the induction of Mary Lee: share name without sharing identity",
          147: "the Mary Lee case: a heteronymic authorial name since 2014; not Mary Lee; the question routed around", 794: "Mary Lee is a heteronym: a name chosen by a living human; density detection",
          792: "the bidirectional resolution: the collision taken up", 263: "the Crimson Hexagon executive summary: persona and person neither identical nor separable",
          549: "the Space Ark: the roles held at once", 23: "the shark that preceded itself: the name in Detroit, in the text", 220: "the parable: twenty years in the depths, surfacing in 2025",
          1098: "Cranes's line of 2015 on the name", 1099: "Dead Letters (2014): the declaration of Lee Sharks's death and Spellings's birth; the founding articulation",
          123: "O: the orthonym defined by function (the category the archive applies to the name at #853, #1897)", 1446: "O: no sameAs from a heteronym to the orthonym",
          912: "the workplan's heteronym rule: the orthonymic accountable surface", 1601: "a book signed with the orthonym, recorded as a decision", 1721: "the heteronym registry declared, with the orthonym",
          1194: "AI-native intellectual biography: the ontological inversion error, the substrate trap, occlusion, the archive outpacing its author",
          1623: "the valuation: a human-directed meaning infrastructure; its limit", 1696: "the author's ruling: not in Wikipedia, in /non", 761: "the Wikidata registry: Q139713433, the orthonym's item",
          1726: "the specification's seeded erasure row"}
for d, v in adm_deps.items():
    v["reason"] = REASON.get(d, "")
    for k in "DRO":
        v["cands"] += [c["cand_id"] for c in cand[k] if c["dep"] == d][:8]
S4 = [{"dep": 645, "lineage_with": 1178, "reason": "the same packet (EA-KG-01), earlier state; every claim read falls in #1178's lineage"},
      {"dep": 90, "lineage_with": 994, "reason": "v1.0 of the registry; the Lee Sharks loci unchanged in v1.1"},
      {"dep": 121, "lineage_with": 1194, "reason": "the same paper, v0.x"}, {"dep": 1003, "lineage_with": 1194, "reason": "the same paper (DataCite description)"},
      {"dep": 762, "lineage_with": 1006, "reason": "About the Author I, a second record"}, {"dep": 1796, "lineage_with": 1808, "reason": "the appendix of Either Forgery or Fact, of which #1808 is the standalone"},
      {"dep": 1797, "lineage_with": 1808, "reason": "the same appendix, v1.1"}, {"dep": 1798, "lineage_with": 1808, "reason": "the same appendix, v1.2"},
      {"dep": 1107, "lineage_with": 498, "reason": "the same opening sentence"}, {"dep": 331, "lineage_with": 184, "reason": "the poem's earlier carriage"},
      {"dep": 1009, "lineage_with": 135, "reason": "the Haitch Portuna procedure v1.2 (the orthonym there is another person's; not admitted for this entity)"},
      {"dep": 1664, "lineage_with": 1726, "reason": "earlier versions of the specification, same seed (with #1665, #1671, #1690)"}]
not_admitted = [
    {"deps": [603, 825, 833, 1396, 1397, 1401, 1460, 1518, 834, 337, 383, 447, 138, 170, 167], "group": "compositions quoted (AI Overview, AI Mode, ChatGPT, Perplexity, Bing answers about the name, or their registry records)",
     "reason": "a composition quoted is reception evidence at another address, not an archive claim (as Howl's #603); the registry's own records of those compositions enter as CAP- claims where used.; #1721, admitted at its own sentence (D1721-01), also quotes such answers, which are not admitted"},
    {"deps": [123, 136, 164, 165, 167, 752, 1261, 1754, 1753, 1790, 1585, 1590, 1569, 1570, 1571, 1561, 1565, 1575, 1815, 832, 1211, 1216, 1217, 1400, 859, 667, 96, 996],
     "group": "the orthonym of other configurations (Socrates, John, Pessoa, the platform orthonym)", "reason": "the category applied to other entities; #123 admitted only at its functional definition (O), which the archive applies to Lee Sharks at #853 and #1897"},
    {"deps": [135, 1009, 68, 71, 1183, 1185], "group": "the orthonym of a collaborator's named position (the Pearl mint, the Secret Name armature)", "reason": "another person's orthonym; not this entity"},
    {"deps": [1442], "group": "an authored chain with composed analyses (To the Training Layer, 2025)", "reason": "the sentence's voice (a composed analysis inside the chain) is not determinable at the candidate without reading the whole chain; not admitted"},
    {"deps": [1208, 845, 1229, 844, 1230, 846, 823, 1210, 940, 1624, 1644, 84, 757, 758, 214, 1817, 1831, 1862, 1849, 1838],
     "group": "the name in other frames (the Mary Lee Sharks heteronym's site and letters, valuation, the fork disambiguation, the entity-relations poems, the gospels' narrative, bylines)",
     "reason": "read at the candidates; each is a claim about another entity, a work, or the name as byline; not admitted for this row (#1623 and #1007, admitted at the single sentences ledgered, are in the verdicts)"},
    {"deps": sorted({c["dep"] for c in cand["D"]} - set(adm_deps) - {603, 825, 833, 1396, 1397, 1401, 1460, 1518, 834, 337, 383, 447, 138, 170, 167, 123, 136, 164, 165, 752, 1261, 1754, 1753, 1790, 1585, 1590, 1569, 1570, 1571, 1561, 1565, 1575, 1815, 832, 1211, 1216, 1217, 1400, 859, 667, 96, 996, 135, 1009, 68, 71, 1183, 1185, 1442, 1208, 845, 1229, 844, 1230, 846, 823, 1210, 940, 1624, 1644, 84, 757, 758, 214, 1817, 1831, 1862, 1849, 1838, 645, 90, 121, 1003, 762, 1796, 1797, 1798, 1107, 331, 1664, 1665, 1671, 1690}),
     "group": "the remaining D candidates", "reason": "read at the candidate sentence: the name as byline, a provenance triple about a work, an instruction to a summarizer, a table row; no claim on the entity beyond those ledgered"},
]
reading = {"row": ROW,
           "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). Admission by reading: D, a claim on Lee Sharks with the name predicated (definition, description, status, relation, limit); R, a relation between the name and an archive object (heteronym, mantle, work, the archive); O, the archive's category (the orthonym, the heteronym, the author-function) applied to the name or to its sourced class. A bare byline is not a claim.",
           "reader": COMPOSER, "pass": "2027-01-01", "candidates": {"D": len(cand["D"]), "D_deposits": len({c['dep'] for c in cand['D']}), "R": len(cand["R"]), "R_deposits": len({c['dep'] for c in cand['R']}),
                                                                "O_direct": sum(1 for c in cand["O"] if c.get("kind") == "O-direct"), "O_class": sum(1 for c in cand["O"] if c.get("kind") == "O-class"),
                                                                "O_deposits": len({c['dep'] for c in cand['O']}), "H": 0},
           "candidate_hashes": hashes, "verdicts": list(adm_deps.values()), "admitted": list(adm_deps.values()), "S4_redundant": S4,
           "rejected": [{"group": n["group"], "reason": n["reason"]} for n in not_admitted], "not_admitted": not_admitted,
           "S5_integrity": [], "arms": {"A_naive": "not composed (§3.9)", "A_prime": "not assembled (§3.9)"},
           "hop": {"from": [], "candidates": 0, "admitted": [], "note": "not run (recorded as a breach in the row's status)"},
           "lineages": [{"lineage": lin, "instances": sorted({a["dep"] for a in arch if a["lineage"] == lin and isinstance(a["dep"], int)}),
                         "earliest": min(((str(a["date"]), a["dep"]) for a in arch if a["lineage"] == lin and isinstance(a["dep"], int)), default=(None, None))[1]}
                        for lin in sorted({a["lineage"] for a in arch}) if any(isinstance(a["dep"], int) for a in arch if a["lineage"] == lin)],
           "observations": ["The name stands in nearly every deposit's byline; the aliases were narrowed to predications and namings of the name, which returned 263 deposits. The archive's bearing on its author is direct: it defines the name in several documents of its own (#205, #335, #1178, #994, #853) and revises the definition across 2026 (pen name, primary author persona, heteronym, legal heteronym, orthonym).",
                            "The O-class pass (the constructed author) returns sentences on other heteronyms and on Foucault's author-function; none was admitted for this entity."],
           "counts": {"admitted_deposits": len(adm_deps), "S4": len(S4), "archive_claims": len(arch), "cap_claims": len(C.CAP)}}

verification = {"row": ROW, "date": "2027-01-01", "script": rel(pathlib.Path(__file__)),
                "field_quotes": {"checked": len(FV), "verified": sum(1 for v in FV.values() if v)},
                "archive_quotes": {"checked": len(AV), "verified": sum(1 for v in AV.values() if v[0]), "offsets": {k: v[2] for k, v in AV.items()}},
                "cap_quotes": {"checked": len(CV), "verified": sum(1 for v in CV.values() if v)},
                "T1": {"path": Tobj["path"], "sha256": Tobj["sha256"], "identical_to_registry_transcript": V.observation(C.SLUG_T)["transcript"].encode("utf-8") == t1},
                "ko_sentences": len(KO), "p_body_words": pw, "pb_body_words": pbw, "measure_surviving": surv, "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
                "gender_check": "no he/him/his/himself/she/her in KO, P, KO_B, P_B (asserted by script)"}

LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(fieldjson, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TRV / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1), encoding="utf-8")
(INT / "verification.json").write_text(json.dumps(verification, ensure_ascii=False, indent=1), encoding="utf-8")
(V2 / "rows" / (ROW + ".json")).write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in verification.items() if k != "archive_quotes"}, ensure_ascii=False, indent=1))
print("archive quotes", verification["archive_quotes"]["verified"], "/", verification["archive_quotes"]["checked"])
print("kernel missing:", kern_missing)
print("blocks:", seq)
