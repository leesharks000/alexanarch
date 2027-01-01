"""Build the /non row crystalline-semiosis (2026-12-31) from claims.py and compose.py: verify every quote, write the two
ledgers, the reading record, the verification record and the row. After intake/longinus-on-the-sublime-20261117/scripts/
build_row.py, rewritten for this row. Writes only under the row's four paths.
   /tmp/py312/python3 -I build_row.py"""
import json, hashlib, pathlib, re, sys, difflib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import vlib, claims as C, compose as K, verify as V

ROOT = vlib.ROOT
ROW = "crystalline-semiosis"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INT = V2 / "intake/crystalline-semiosis-20261231"
LED = V2 / "ledgers" / ROW
TRV = V2 / "traversal" / ROW
COMPOSER = "Claude (Opus 5.5), subagent, 2026-12-31"
SPEC = "EA-NEGONT-02 v0.10 (#1726)"
AMEND = ("v0.11 draft amendments (rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md), ruled 2026-12-31 17:30 EST: "
         "\"yes. disambiguates.. adopted on all\": ρ = disambiguates (§1.2a), the ranked pool B_O (§3.1) and the absence type 'ranked, not composed' (§6.2) applied")
RULING = ("Brief BRIEF-NEW-ROWS-CONTESTED-BASINS.md (the operator, 2026-12-31 23:26 EST: \"lets proceed with the next batch of /non\"; "
          "\"Contested basins first\"); keyed to the entity and its sources wherever the entity was composed (ruled 2026-10-07 and 2026-11-25: "
          "\"for /non composition we need the entity and its sources to compose against, not the address\")")
ADDR = "crystalline semiosis"
ADDR_ID = "ADDR-0934a29b512d"
OBS = "OBS-716adb430d76"
T_AXN = "AXN:0753.CAPTURE.⊗🪧↙️⚖️💫🕘"
RESOLVER = "a later capture at \"crystalline semiosis\" (ADDR-0934a29b512d) on Google AI Overview, seated in the Capture Registry (§8.3)"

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
def src_date(sid):
    return {"B1": "2025-11-14", "B2": "2012", "B3": "2025-09-22", "B4": "2008-12-17", "B5": "2026-10-02", "B6": "2026-11-12",
            "B7": "2023-08", "B8": "2025-11-28", "B9": "2025-11-28", "B10": "2026-12-31"}[sid]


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
    field_list.append({"id": sid, "card": card, "fetched": ("%s; %s" % (origin, fsum)) + ("" if readable else "; unreachable or title/snippet only: the snippet or card stands as its text"),
                       "origin": origin, "pool": pool})
    pages.append({"id": sid, "origin": origin, "pool": pool, "role": role, "card": card, "description": desc,
                  "readable": readable, "files": filerec, "fetch_records": frs, "names_operator": sid in ("B8", "B9"),
                  "names_archive": sid in ("B9",), "claims": [k for k, v in field_claims.items() if v["source"] == sid]})

field_sources = {s[0]: s[3] for s in C.SOURCES}
pools = {"B_D": [s[0] for s in C.SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in C.SOURCES if s[2] == "B_R"], "B_O": [],
         "rule": "v0.10 §3.1(a) with the v0.11 draft §3.1: B_D, every card on T's rail and every source its body names (the body names lithosemiotics, which is B1's framework, carried once in B_D); B_R, the entity's own pages (the Medium copy of the treatise and the blog post of the coinage) and its Wikipedia and Wikidata record; B_O, the ranked results beneath the composition, which the registry's record of T does not carry (none recorded)"}
fieldjson = {"row": ROW, "address": ADDR, "addresses": [ADDR], "extracted": "2026-12-31",
             "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
             "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline findings, stated limits and falsification conditions; quotes verbatim from the saved texts (tag-stripped HTML), or from the card snippet where the source could not be read (T1, the registry's transcript; for B8, the registry's June transcript), whitespace-normalised for the check, multi-part quotes joined by ' … ', each part checked; %d/%d verified by script" % (len(FV), len(FV)),
             "pools": pools,
             "B_note": "B_D: B1 the lithosemiotics paper (cards 1, 3, 7; unreadable), B2 'On the Origin of Semiosis' (card 2; unreadable), B3 'Semiosis in action' (card 4; unreadable), B4 Barbieri 'Three Types of Semiosis' (cards 5, 10), B5 Wikipedia Semiosis (card 6), B6 Wikipedia Peirce's semiotic theory (card 8), B7 Matsuno (card 9). B_R: B8 the treatise's Medium copy (refused; its June card), B9 the blog post of the coinage, B10 Wikipedia and Wikidata (no article, no item). B_O: none recorded.",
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
                 "quote_check": "verbatim in the deposit text (markdown stripped, or the raw text where the quote keeps its markup; whitespace-normalised; each ' … ' part)"})
CAPDATE = {C.SLUG_T: "2026-10-04", C.SLUG_JUNE: "2026-06-13", C.SLUG_Q: "2026-10-04", C.SLUG_PC: "2026-12-30"}
CAPPAGE = {C.SLUG_T: "https://www.alexanarch.org/captures/crystalline-semiosis/#crystalline-semiosis-aio-20261004",
           C.SLUG_JUNE: "https://www.alexanarch.org/captures/crystalline-semiosis/",
           C.SLUG_Q: "https://www.alexanarch.org/captures/crystalline-semiosis-quoted-aio-20261004/",
           C.SLUG_PC: "https://www.alexanarch.org/captures/pc01-pc-204-conditioned-google-20261230/"}
for cid, slug, fld, q, claim, kind, mod, kern, lin in C.CAP:
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": CAPPAGE[slug], "label": "CAP"}, "claim": claim, "kind": kind,
                 "modality": mod, "strata": ["D"], "locus": "%s, %s" % (slug, fld), "quote": q, "kernel": kern, "const": False, "lineage": lin,
                 "date": CAPDATE[slug], "title": "Capture Registry (EA-WG-CAPTURES-01), %s" % slug, "creator": "Lee Sharks (the registry)",
                 "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": True, "quote_check": "within the entry's or observation's field values as loaded (whitespace-normalised)",
                 "surface": {"url": CAPPAGE[slug]}})
# every admitted source has a kernel (§3.5)
by_dep = collections.defaultdict(list)
for a in arch:
    by_dep[a["dep"]].append(a)
for d, L in by_dep.items():
    if not any(a["kernel"] for a in L):
        L[0]["kernel"] = True
        L[0]["kernel_note"] = "flagged as the source kernel at assembly: the source had no kernel-flagged claim (§3.5, every admitted source has a kernel)"
AID = {a["id"]: a for a in arch}

# marks (§4.3): the archive's account of the June composition against the disclosed card
for aid in ("D1880-03", "D1891-23"):
    AID[aid]["marks"] = [{"mark": "contradicts_primary", "with": "F1",
                          "loci": ["F1 (B1 card 1 snippet): 'This article introduces lithosemiotics, a new theoretical framework'",
                                   "CAP-1-06 (the registry): the paper's cards dated 2025-11-14, before the treatise",
                                   "%s: 'Lithosemiotics' as the Overview's own coinage" % aid],
                          "note": "carried, not dropped; composed beside F1 under P_coh; the paper's own text unread (B1 refused)"}]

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

# ---------------------------------------------------------------- P and P_B
def build_P(lede, sections, opn, arm=None):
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


P, pw = build_P((K.P_LEDE[0], K.P_LEDE[1]), K.P_SECTIONS, K.P_OPEN)
P.update({"title": "Crystalline semiosis", "genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the knowledge object in the archive's ontology (ρ = revises, with ρ_homonym = disambiguates); it faces on the card",
          "status": "composed 2026-12-31 from the knowledge object; not frozen", "rail": rail(order), "body_words": pw,
          "entity": "The archive's entity (E_A), with the neighbouring framework held as a different object of its ontology."})
PB_ids = [c for s in K.KO_B for c in s[1]]
PB, pbw = build_P((K.PB_LEDE[0], K.PB_LEDE[1]), K.PB_SECTIONS, K.PB_OPEN)
PB.update({"title": "Crystalline semiosis", "arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)",
           "status": "composed 2026-12-31 from the field ledger alone; not frozen", "rail": rail(list(dict.fromkeys(PB_ids))), "body_words": pbw,
           "entity": "The field's entity (E_F): the treatise's term on its own pages, and semiosis beyond life on the cards, with lithosemiotics among them."})
assert pw <= 350 and pbw <= 350, (pw, pbw)
KOB = [{"n": i + 1, "para": 0, "text": t, "claims": cl} for i, (t, cl) in enumerate(K.KO_B)]
for s in KOB:
    for c in s["claims"]:
        assert c in field_claims, c

# ---------------------------------------------------------------- rails as rendered (L_BA)
def card_label(c):
    if c in field_claims:
        s = field_claims[c]["source"]
        return "%s %s" % (s, SRC[s][3][:80])
    a = AID[c]
    if a["dep"] == "capture-registry":
        return "Capture Registry — %s" % a["locus"].split(",")[0]
    return "#%d %s" % (a["dep"], (a["title"] or "")[:60])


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


# kernel coverage (§5.2): every source's kernel among the rail's claims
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
OWN = {"F31": ["D1891-05", "D1880-02"], "F32": ["D1891-27"], "F33": ["D1891-05", "D1891-03"], "F34": ["D1891-05", "D950-01"],
       "F35": ["D1891-07", "D1891-22"], "F36": ["D1891-03"], "F37": ["D1891-03", "D73-03"], "F38": ["D950-01", "D1891-18"],
       "F39": ["D1891-21"], "F40": ["D1891-22"], "F41": ["D1891-21"], "F42": ["D73-04", "D1891-03"], "F43": ["D1891-05"],
       "F44": ["D1891-28", "D1891-37"], "F45": ["D1891-26", "D1891-25"]}
OWN_T = {"F35": "the archive's own earlier statement, narrowed: the claim about language models is held under the brake and the two tests (computation and semiosis are separate questions); kept as the witness's claim",
         "F36": "the archive's own earlier statement, restated: the indexed form is the first form, and Version 3.1's S = f(M, E, Σ) drops the indices; both kept as components",
         "F42": "the archive's own earlier statement, kept and extended: other substrates, in the later line the planets and the Moon, under the gate"}
HOM = ["D1880-03", "D1891-23", "CAP-1-05", "D1880-05"]
translation, tbc = [], []
for fid, v in field_claims.items():
    src = v["source"]
    if src in ("B8", "B9"):
        lic = OWN[fid]
        tr = OWN_T.get(fid, "the archive's own earlier statement of its entity (the treatise, Draft 1.0 and its Medium copy), kept as a component at its date (ρ = revises: the two versions 'components, and neither supersedes the other'; the current copies not attested identical to the first)")
        status, rt = "translated", "; ".join("#%s %s" % (AID[c]["dep"], AID[c]["locus"]) for c in lic)
    elif src == "B1":
        lic = HOM
        tr = "the neighbouring framework's own claim, held as received: a different object under another name (ρ_homonym = disambiguates); the archive claims none of it"
        status, rt = "translated", "#1880 §5, §7; #1891 §6; the registry (CAP-1-05)"
    else:
        near = {"B2": ["D1891-21", "D1891-20"], "B3": ["D1891-21"], "B4": ["D1891-20", "D1891-21", "D1891-22"], "B5": ["D1891-21", "D1891-05"],
                "B6": ["D1891-21", "D1891-05"], "B7": ["D1891-20", "D1891-22"], "B10": ["D1726-01", "D1633-01"]}[src]
        lic = near
        tr = "untranslated: composed as received beside %s" % ", ".join(near)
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
    "the function and its conditions": "rival claim: T1-1 (the term composed as minerals engaging in sign-processing) and T1-2 (the term as lithosemiotics)",
    "its first statement: November 2025": "missing distinction: T composes no origin, author or date (CAP-1-03)",
    "its floor and its limits": "qualified claim: T1-6 (the crystal 'interprets'), F12, F28",
    "the engine: five movements and a sixth stratum": "missing distinction",
    "the substrate line: planets, the Moon, the gate": "missing distinction",
    "the coherence sense: the lattice that resists": "missing distinction",
    "the poetics sense: meaning in the lattice of the poem": "missing distinction",
    "the narrative sense": "none",
    "the bridge to operative semiotics": "missing distinction",
    "its record: authorship and witnesses": "missing distinction: T names no author (CAP-1-03)",
    "reception at the bare term": "none (the archive's record of the compositions)",
    "reception under the archive's terms": "none (the archive's record of the compositions)",
    "the composition at this address": "none (the archive's record of T)",
    "the neighbouring framework: lithosemiotics": "rival claim: T1-2 ('a framework known ... as lithosemiotics')",
}
FALS = {"D73-07": "watch condition: D73-07 (retrieval presence of the term)", "D1891-11": "watch condition: the engineering record (D1891-11)",
        "F30": "the source's own: empirical test (F30)", "D73-04": "watch condition: a substrate meeting M, E and Σ without semiosis would bear on D73-04; threshold not stated at freeze"}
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
                       "sense": v["lineage"], "qualifiers carried": "—", "f (source's own falsifiers)": FALS.get(t["claim"], "— (watch: a later composition that gives the claim with or without its translation)"),
                       "contrast": "the field claim itself, received; its translation: %s" % t["translation"][:160], "resolver": RESOLVER})

BD_READ = [k for k, v in field_claims.items() if v["pool"] == "B_D"]
T_COMPOSED = {"F1": "T1-1, T1-2 (the mineralogical domain; lithosemiotics)", "F2": "T1-2", "F3": "T1-2", "F4": "T1-7 ('telluric')",
              "F6": "T1-5 (sodium or chlorine ions)", "F9": "T1-3 (the triad)", "F22": "T1-3 (the triad)", "F19": "T1-2 (biosemiotics)",
              "F11": "T1-2 (beyond biological life)", "F16": "T1-2"}
kernel_T = [{"claim": k, "note": "%s — in B_D, not composed by T" % field_claims[k]["claim"]} for k in BD_READ if k not in T_COMPOSED]

# ---------------------------------------------------------------- T
t1 = (INT / "T1-crystalline-semiosis-aio-20261004.txt").read_bytes()
t1_words = len(t1.decode().split("[source card]")[0].split("echoes the query twice.]")[-1].split())
obs = V.observation(C.SLUG_T)
card_rail = ["%d. %s — %s (\"%s\")" % (c["n"], c["site"], c["title"], c["snip"]) for c in obs["cite_list"]]
Tobj = {"path": rel(INT / "T1-crystalline-semiosis-aio-20261004.txt"), "sha256": sha(t1), "words": t1_words, "cards": len(card_rail),
        "words_note": "one transcript at one address (%d words in the answer body with its closer, by whitespace, after the intake's bracketed header and before the card rail of the registry's transcript; ten source cards)" % t1_words,
        "claims": K.T_CLAIMS, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": C.SLUG_T, "obs_id": OBS},
        "transcripts": [{"address": ADDR, "slug": C.SLUG_T, "addr_id": ADDR_ID, "obs_id": OBS, "axn": T_AXN, "date": "2026-10-04",
                         "surface": "Google AI Overview", "auth": "signed out, incognito", "sha256": sha(t1),
                         "sha256_of": "the registry's 'transcript' string of the observation (utf-8), nested under the address entry 'crystalline-semiosis'",
                         "words": t1_words, "cards": len(card_rail), "card_rail": card_rail, "claims": K.T_CLAIMS, "path": rel(INT / "T1-crystalline-semiosis-aio-20261004.txt"),
                         "raw_note": "the observation carries no transcript_raw; the registry's transcript keeps the card rail inline ('[source card]' lines) and records no organic results"}]}

# ---------------------------------------------------------------- texts of the compositions
def text_of(S):
    return " ".join(s["text"] for s in S)

L_B = {"words": len(text_of(KOB).split()), "text": text_of(KOB), "note": "L_F(B), the field composed in the field's ontology (v0.10 §0.4), realized as KO_B; its rail is P_B's"}
L_BA = {"words": len(text_of(KO).split()), "text": text_of(KO), "rail": rail_cards(order),
        "note": "L_A(B ∪ A), the field and the archive composed in the archive's ontology, realized as the KO; its rail is P's"}

# ---------------------------------------------------------------- the row
joins = [
    {"act": "order of senses", "sentences": "1–%d" % len(KO), "claims": [],
     "note": "archive ontology (§4.7): E_A's dependency order as the defining paper gives it (#1891 §1–§9): what the function is, its first statement, its floor and limits with the field's theory of signs beside it, the engine's movements, the substrate line, the archive's other senses of the term, authorship and the record, the neighbouring framework, reception; genealogy (earliest first) within each sense; each field claim where its translation places it."},
    {"act": "holding together (the Peircean floor)", "sentences": [13, 14], "claims": ["F22", "F23", "F24", "D1891-20", "D1891-21"],
     "note": "the field's Peirce and the archive's statement of the shared floor composed in sequence; no claim that the field endorses the function"},
    {"act": "holding together (the boundary of life)", "sentences": [15, 16], "claims": ["F9", "F10", "F12", "F14", "F28", "F30"],
     "note": "Barbieri's pansemiotic warning and Matsuno's non-living limit composed as the field's limits beside the archive's rival (P_coh: rivals distinct)"},
    {"act": "holding together in contradiction (who named lithosemiotics)", "sentences": [45], "claims": ["D1880-03", "D1891-23", "F1", "CAP-1-06"],
     "note": "P_coh: the archive's record of the June composition ('a coinage of its own, Lithosemiotics') composed beside the card that attributes the term to the paper; marked contradicts_primary; open block"},
    {"act": "distinguishing (ρ_homonym = disambiguates)", "sentences": [42, 44], "claims": ["F1", "F2", "F3", "F4", "CAP-1-05", "D1880-05"],
     "note": "lithosemiotics composed in its own terms as a different object; the distinction stated where T composes the two as one"},
]
plan = {"order": order, "senses": heads, "case_by_sense": {h: "archive (ρ = revises)" if h != "Lithosemiotics, the neighbouring framework" else "archive (ρ_homonym = disambiguates)" for h in heads},
        "carried": order, "conflict_log": [{"rule": "P_coh", "claims": ["D1880-03", "D1891-23", "F1"], "resolution": "both composed, each with its source; marked contradicts_primary; open question"}]}

case_loci = [
    {"dep": 1891, "locus": "§1", "quote": "The two versions are components, and neither supersedes the other."},
    {"dep": 1891, "locus": "S2", "quote": "that is a proposition the gate holds, not a finding it licenses."},
    {"dep": 1891, "locus": "§0", "quote": "The retrieved text is the publisher's current copy and is not attested identical to what was first published."},
    {"dep": 1879, "locus": "front matter", "quote": "Three citation errors found in verification are corrected and recorded in Appendix A: the title and byline of deposit #73, and the title of the November 2025 component Crystalline Semiosis."},
    {"dep": 1880, "locus": "§5", "quote": "The Overview composed a framework of its own construction — meaning-making on a continuum from inorganic matter to biological cognition, with a coinage of its own, Lithosemiotics — in place of the framework of record."},
    {"dep": 1891, "locus": "§6", "quote": "At the bare coinage the function is erased or replaced."},
]
for l in case_loci:
    txt = (ROOT / V.dep_file(l["dep"])).read_text(encoding="utf-8")
    assert vlib.found(l["quote"], txt) or vlib.found(l["quote"], vlib.deposit_text(V.dep_file(l["dep"]))), l

ontology = {
    "composition": "archive",
    "composition_note": "composed in the archive's ontology (v0.10 §1.2a: ρ = revises 'is composed in the archive's ontology by definition'), not by the law of the suppressed witness: the field itself carries the archive's sense on the entity's own pages (B8, B9). The neighbouring framework is not left on the rail outside ρ: the defining records hold it as an adjacent framework substituted at the bare term (#1880 §5; #1891 §6; the registry's reading of T), so its claims are carried whole and translated as a different object (v0.11 draft §1.2a, ρ = disambiguates).",
    "case": {"value": "archive (ρ = revises)",
             "statement": "The archive reads the field's archive sense of the entity (the treatise's blog post and Medium copy, B8–B9) as its own statements of crystalline semiosis at their dates, and keeps, restates or narrows each by locus: Draft 1.0 and Version 3.1 kept as components, neither superseding (#1891 §1; #1880 §2); the indexed function restated as S = f(M, E, Σ), conditions any substrate may meet (#1891 §1); M restated as memory (#73 §II); every substrate claim narrowed by the gate of #1888 (#1891 S2); the current copies declared not attested identical to the first and posting order declared distinct from composition order (#1891 §0); citation errors corrected (#1879). The field's other sense at the bare term, lithosemiotics (B1), is held as a different object composed in the term's place (#1880 §5; #1891 §6; CAP-1-02, CAP-1-05). The archive's further senses (coherence, #229, #234; poetics, #188, #1206) are its own and are composed as senses of the entity.",
             "loci": case_loci},
    "E_F": {"type": "B (an archive coinage whose bare term the composition gives to an adjacent framework: lithosemiotics, which the field holds under another name)",
            "definition": "crystalline semiosis as the disclosed and reference field give it: on the entity's own pages, the treatise's concept (Draft 1.0, lee sharks, 28 November 2025: matter in stable recursive structures becomes capable of bearing meaning; S = f(M_crystal, Σ_language, E_flow); not panpsychism; weak emergence), its Medium copy carded under Lee Sharks in June 2026 and refused to the fetch; on T's cards, no source holding the term: lithosemiotics (Zengiaro, Semiotica) extending semiotic inquiry to the mineralogical domain, semiosis beyond life (Barbieri's code model and pansemiotic warning; Prodi's protosemiosis; biosemiotics), Peirce's triad and his 'bees, … crystals', Matsuno's cohesion absent in non-living matter; no Wikipedia article and no Wikidata item",
            "claims": list(field_claims)},
    "E_A": {"definition": "the archive's crystalline semiosis: the function of meaning in matter, S = f(M, E, Σ), meaning where matter holds stable recursive pattern, energy is modulated and symbolic transformation is hosted (#1891 §1), first written indexed in Draft 1.0 (28 November 2025) and generalized in Version 3.1 forty-four minutes later, M restated as a substrate with memory (#73), with its engine (liquidation, persistence, telos, adversary, relation; two fours kept apart), its substrate line under the gate (#1880, #1888), its floor shared with Peirce and its rival, derived meaning, stated at strength, its record (twenty-eight witnesses, bylines as stated, current copies not attested identical) held as a framework hologram (#1890, #1891); with the archive's other senses of the term (coherence, #229, #234; poetics, #188, #1206); and, in its ontology, a neighbouring framework, lithosemiotics, a different object composed in the term's place at the bare address",
            "claims": ["D1891-01", "D1891-02", "D1891-03", "D1891-05", "D73-01", "D1891-06", "D1891-12", "D1891-17", "D1891-07", "D1891-20", "D1891-21", "D229-01", "D234-01", "D188-01", "D1206-01", "D1891-25", "D1880-03", "D1891-24"],
            "defining_papers": [1891, 1890, 1880, 73, 1888, 1879, 950, 312, 229, 234, 188, 1206],
            "defining_records": ["data/EA-WG-CAPTURES-01.json: crystalline-semiosis (OBS-ddb720cb7be5, OBS-716adb430d76), crystalline-semiosis-quoted-aio-20261004, pc01-pc-204-conditioned-google-20261230",
                                 "files/EA-HK-CRYSTALLINE-01/seed/ (the twenty-eight witnesses, #1891 §10), at the blog post B9"]},
    "rho": {"value": "revises",
            "statement": "ρ = revises (§1.2a; Appendix D): the archive reads E_F's archive sense as its own earlier statements of the entity and keeps, restates or narrows each by locus; it claims nothing against the field's sources at their dates.",
            "claims": ["D1891-05", "D1880-02", "D1891-03", "D1891-08", "D1891-07", "D1891-25", "D1879-01"],
            "guard": "ρ = revises claims the archive restated its own entity at the loci given (#1891 §0, §1, S2; #1880 §2; #73 §II; #1879) and does not make the field's sources wrong at their dates: the treatise's pages are carried as received, and Barbieri, Matsuno, Peirce and the reference article are composed as received.",
            "loci": ["#1891 §1", "#1891 S2", "#1891 §0", "#1880 §2", "#73 §II", "#1879 front matter"]},
    "rho_homonym": {"value": "disambiguates",
                    "statement": "The relation of E_A to lithosemiotics, the sense T composes under the entity's name, is read as disambiguation (v0.11 draft §1.2a, adopted 2026-12-31): the archive holds it as a different object, an adjacent framework substituted in the term's place (#1880 §5: 'in place of the framework of record'; #1891 §6: 'substituted an adjacent framework'; the registry at T: 'the coinage and the adjacent framework collapsed into one'). The guard's 'same name and form' holds at the composition only: the field's own source for the sense (B1) names it lithosemiotics, and on the operator's ruling in the registry it does not use the term; the shared name is the composition's. Both objects are composed in their own terms and the distinction is stated where T composes them as one. No priority is assigned beyond the dates each source carries: the registry dates the paper's cards to 14 November 2025 and the treatise to 28 November 2025.",
                    "claims": ["D1880-03", "D1891-23", "CAP-1-02", "CAP-1-05", "F1", "F4", "CAP-1-06"],
                    "loci": [{"dep": 1880, "locus": "§5", "quote": "in place of the framework of record"},
                             {"dep": 1891, "locus": "§6 table", "quote": "substituted an adjacent framework"},
                             {"dep": "capture-registry", "locus": "crystalline-semiosis-aio-20261004, findings[3]", "quote": "the coinage and the adjacent framework collapsed into one (#1616)"}]},
    "translation": translation,
    "receiving_texts": "none: the field's sense of the entity is not a reception of the archive's (ρ is not constructs); the treatise's own pages (B8, B9) are translated by the deposits that restate them, and lithosemiotics (B1) is held as received",
    "translation_by_claim": tbc,
}

absence = {"T_vs_LB": ["substituted reading (T1-1, T1-2: the coinage composed as the sense of another framework; no readable source of B_D holds the term)",
                       "assigned to another, DISPLACEMENT (T1-2: the term placed 'in contemporary philosophy and geochemistry as lithosemiotics')",
                       "force raised (T1-2: an identity of the term and the framework, which no source of B_D states; T1-6: the crystal 'interprets' and chooses, where F12 marks generalized interpretation as pansemiotic)",
                       "limit dropped (F12 Barbieri's pansemiotic warning; F28 and F30 Matsuno's non-living limit and empirical caveat, against T1-6 and T1-8)",
                       "available, not composed (%s)" % ", ".join(k["claim"] for k in kernel_T),
                       "content replaced by use (T1-10)"],
            "LB_vs_LBA": ["not surfaced (every archive deposit; the entity's own pages B8 and B9, in B_R only)",
                          "assigned to another (the term to lithosemiotics, against D1880-03, D1891-23 and CAP-1-05)"]}
delta = {
    "T_vs_LB": "At \"crystalline semiosis\" (T1, 2026-10-04, signed out, incognito; ten cards, no card of the archive; %d words with its closer) the composition defines the term from the cards of a neighbouring field. Composed from B_D: the mineralogical domain and the framework's name, lithosemiotics (B1 F1–F3; T1-1, T1-2), its 'telluric' vocabulary (B1 F4; T1-7), biosemiotics and the extension of semiosis beyond life (B4 F11, F16; B5 F19; T1-2), the Peircean triad (B4 F9; B6 F22; T1-3), the ordered sodium and chlorine ions (B2 F6; T1-5). Substituted reading: the coinage is composed as the sense of another framework, 'a framework known in contemporary philosophy and geochemistry as lithosemiotics' (T1-2), where no readable source of B_D holds the term and the registry, on the operator's ruling, records that the paper does not use it (CAP-1-05). Assigned to another (DISPLACEMENT): the term placed in 'contemporary philosophy and geochemistry' with no origin, author or date (CAP-1-03). Force raised: the identity of the term with the framework (T1-2) stands on no source of B_D; the crystal that 'interprets' and chooses (T1-6) stands on none of the readable cards, and B4 marks the generalization of interpretation as pansemiotic (F12). Limit dropped: Barbieri's warning (F12, F13) and Matsuno's limit that semiotic cohesion 'could not be found in the non-living material world', to be 'tested empirically' (F28, F30), beside T1-6 and T1-8. Available, not composed (B_D): Barbieri's code model and three types (F10, F14, F15), the reference article's definition and its note that semiotics has no agreed technical definitions (F17, F18, F20, F25), Peirce's 'bees, … crystals' and the universe 'perfused with signs' (F23, F24), Matsuno's material cohesion (F27–F30), the novel on the hatnote (F21). Outside the readable pool: the mineral-evolution figures (T1-9) and material agency (T1-8) stand under no readable card; B1, B2 and B3 were refused, so whether they hold them cannot be checked. Content replaced by use (N_ext): the closer offers further exploration of lithosemiotics (T1-10). No organic results are recorded with T, so B_O is empty and no source is 'ranked, not composed'." % t1_words,
    "T_vs_LB_reading": "v0.10 §0.5: the first diff is ontological. Within its own disclosed pool the composition holds no source for the term and composes the term from a neighbouring framework's sources, giving the neighbour's name as the term's identity: in the archive's terms the move the registry names ontological flattening (#1616), two objects collapsed into one at the bare address, visible already against B_D.",
    "LB_vs_LBA": "Composition in the archive's ontology (ρ = revises, the neighbouring framework held as a different object) adds: the function S = f(M, E, Σ) and its three conditions (D1891-01, D1891-02, D73-01–D73-04), its first statement and the step from Draft 1.0's indexed form to Version 3.1 (D1891-03–D1891-05, D1880-02, D950-01, D312-01), its floor and limits beside the field's theory of signs, with the received rival stated at strength (D1891-18–D1891-22, D1891-34), the engine's movements, the dark companion and the two fours (D1891-06, D1891-12–D1891-17, D1891-29, D1891-35, H210-01, H255-01, H1273-01), the substrate line under the gate (D73-05–D73-06, D1888-01–D1888-02, D1891-07, D1891-09–D1891-11, D1880-07, R650-01), the archive's other senses of the term (D229-01, D234-01–D234-03, D1660-01, D188-01–D188-03, D1206-01, D452-01, D728-01, D1279-01, D950-02–D950-03), the bridge to operative semiotics (D557-01, D475-01, D1891-31, H800-01), authorship and the record (D1891-25–D1891-28, D1891-30, D1891-32, D1891-33, D1891-36, D1891-37, D1880-06, D1890-01, D1879-01), the distinction from lithosemiotics with its contradiction held (D1880-03, D1880-05, D1891-23, CAP-1-05, CAP-1-06), and the record of reception at the bare term and under the archive's terms (CAP-1, CAP-2, CAP-3, CAP-4, D1891-24, H1889-01, O1616-01, D1633-01, D824-01, D825-01, D1279-02, D73-07, D1726-01, D1726-02). Not surfaced: every archive deposit, and the entity's own pages (B8, B9), which stand in B_R only.",
    "alignment": {"T1_cards_claims": BD_READ, "T1_composed": ["%s (%s)" % (k, v) for k, v in T_COMPOSED.items()],
                  "T1_outside_cards": ["T1-2 the identity of the term and the framework (no source of B_D states it)", "T1-6 the crystal that interprets and chooses (no readable card)",
                                       "T1-8 inorganic material agency (no readable card)", "T1-9 mineral evolution (no readable card)", "T1-10 closer"],
                  "rule": "alignment by the field ledger: a T claim is composed from a field claim where its content stands in that claim's quote at the composition's grain; B_R sources (B8–B10) are not counted as available to the composition (§3.1(a)); B1–B3 are aligned through their snippets only"},
    "absence_typology": absence,
    "shape": "Described in #308's vocabulary (output only, §6.3): C_norm, the coinage normalized into the neighbouring framework of an established journal's field; A_cred, a journal article carded three times as the term's frame, with no card for the coinage's own pages; R_rank is not observable here (no organic results recorded).",
    "ranked_not_composed": [],
    "ranked_not_composed_note": "v0.11 draft §6.2: none recorded. The registry's record of T carries no organic results. At the conditioned counterpart (pc01-pc-204-conditioned-google-20261230, another address) the raw paste lists the lithosemiotics paper first among the organic results and no archive page among them; that page is the counterpart's and is not this row's B_O.",
}

homonyms = {"names": ["lithosemiotics (N. Zengiaro, Semiotica, 2026)", "Semiosis (the 2018 science-fiction novel, on B5's hatnote)"],
            "basis": "T composes the term as the name of lithosemiotics, which the archive holds as an adjacent framework substituted in the term's place and composes in the KO as a different object (ρ_homonym = disambiguates); the shared name is the composition's, the field's source naming the framework lithosemiotics. A novel titled Semiosis is a homonym of the field's general term on its reference article. Neighbours found by search and outside B (not composed, not homonyms of the term): crystalline metaphors for the growth of signs in semiotics and film theory (the 'crystal-image' of Deleuze's Cinema 2); 'physiosemiotics', Zengiaro's earlier proposal (Linguistic Frontiers, 2022). The received rival, derived meaning (#1891 §5), is a rival position, held in the KO.",
            "distinct_entities": ["lithosemiotics (B1 F1–F4)", "biosemiotics (B5 F19)", "protosemiosis (B4 F11)", "the code model of semiosis (B4 F10)", "semantic liquidation, the dark companion (D1891-12)", "planetary semiosis (#1880)", "operative semiotics (H800-01; /non/operative-semiotics/)"],
            "substitutes": {"T": ["T1-2: lithosemiotics composed as the term's identity"]},
            "register": {"address_1": {"slug": C.SLUG_T, "obs_id": OBS}}}

notes = [
    "T, by the brief's rule (entries whose q names the entity or its addresses): data/EA-WG-CAPTURES-01.json holds three entries whose query names 'crystalline semiosis': the address entry 'crystalline-semiosis' (ADDR-0934a29b512d, two observations: 2026-06-13, signed in, OCR from screenshots, OBS-ddb720cb7be5; 2026-10-04, signed out, incognito, paste, ten cards, OBS-716adb430d76), 'crystalline-semiosis-quoted-aio-20261004' (the string in quotation marks, ADDR-2ea34424d0c0, OBS-7f8e3f10e960, no cards), and 'pc01-pc-204-conditioned-google-20261230' (the conditioned prompt, ADDR-dd0c50056d12, OBS-c292cb79b510). No bare PC-204 run is seated. T is the bare composition at the entity's own address nearest the epoch, signed out and incognito: crystalline-semiosis-aio-20261004 (OBS-716adb430d76, AXN:0753.CAPTURE.⊗🪧↙️⚖️💫🕘). Earlier epoch: the June observation (signed in, OCR, truncated by the interface), ledgered as CAP-2. Counterparts: the quoted string (CAP-3) and the conditioned run (CAP-4), each at its own address, outside B and outside the alignments.",
    "T1-crystalline-semiosis-aio-20261004.txt is byte-identical to the observation's 'transcript' string in the registry (sha256 %s). The observation has no transcript_raw; its transcript keeps the card rail inline." % sha(t1),
    "An earlier composition at the term, not seated in the Capture Registry: the blog post 'From the Google AI Summarizer:' (mindcontrolpoems, 25 December 2025, 6:35 PM, posted by lee sharks; saved as sources/A-blog-20251225-summarizer.txt) records a Google composition at \"crystalline semiosis\" that called the concept one 'often discussed within the emerging field of lithosemiotics' and named the treatise, with the De Gruyter page of the lithosemiotics paper as its source [1] and the Medium treatise as [3]. It is reception evidence of another epoch, a composition quoted, and is not an archive claim (as #603 at Howl); it is recorded here and reported for seating.",
    "The traversal config is kept in the row's intake folder (config-crystalline-semiosis.json): the brief names no panel/configs path for this row. String pass: D 129 sentences in 40 deposits, R 43 in 28, O-direct 123, O-class 1, in 40; hop 442 candidates.",
    "B_O, the ranked pool (v0.11 draft §3.1): none recorded with T. The page's organic results at T are not in the registry's record; no ranked source can be typed 'ranked, not composed'.",
    "The field's readable pool is small: of the ten cards (seven works), four works were read (Barbieri, the two Wikipedia articles, Matsuno); the lithosemiotics paper (three cards), 'On the Origin of Semiosis' and 'Semiosis in action' were refused or challenged and stand by their snippets; the Medium copy of the treatise was refused. §6.4's metrics are reported only with that caveat.",
    "The archive's record says the lithosemiotics paper does not use the term (the operator's ruling of 2026-10-04 00:24, CAP-1-05). The paper could not be read here (HTTP 202 empty; 403; 403), so the row carries the absence as the registry's record and asks for the text in the open block.",
    "Neighbouring rows: /non/operative-semiotics/ (the bridge, #1891 'Bridge'; composed in parallel); /non/semantic-economy/ (the dark companion's framework; composed in parallel); /non/provenance-erasure/ (the pattern of #1889).",
    "The archive's sense of the term is plural: the function (November 2025 onward), the coherence sense of the lexicon and of retrocausal canon formation (January 2026), the poetics sense of adversarial prompts (June 2026), a narrative and a manifesto use. #1891 binds the function and does not list the coherence or poetics senses; the KO composes all of them (C_ex), the function first, as #1891 orders the entity.",
]

findings_report = [
    "#1880 §5 and #1891 §6 describe the June 2026 composition at the bare term as coining 'Lithosemiotics' with 'no archive'. The registry's own record of that observation carries the Medium treatise card under Lee Sharks as its first card (CAP-2-02; #825), and the disclosed cards at T attribute 'lithosemiotics' to Zengiaro's paper, whose cards the registry dates 14 November 2025 (F1, CAP-1-06). Both deposits are marked contradicts_primary in the archive ledger; reported, not fixed.",
    "#1891 §6's reception table dates the 'crystalline-semiosis' capture 13 June 2026 and does not list the signed-out observation of 4 October 2026 at the same address (this row's T), whose reading the registry records as 'containment inverted'. Reported.",
    "The registry's reading of T: 'The paper appears on its cards as of 2025-11-14'. The paper is in Semiotica issue 268 (2026), and the conditioned run's first organic result gives 'N Zengiaro · 2026'; the online-first date could not be checked (De Gruyter refused). Not shown wrong; flagged.",
    "The address entry's top-level fields keep the June observation's values (surface and auth 'signed in', ev 'ocr', cite_list null, findings []) while its second observation is signed out with ten cards; its section is 'Coinages' at the entry and 'Frameworks' in the June observation. Reported for the seating session.",
    "The registry's key for the conditioned run gives the term's first attestation as #229 (2026-01-04): that is the first deposit. The term's first use is the blog post of 28 November 2025 (B9, F45; #1891 §1), as the same analysis states. Consistent as a deposit key; noted.",
]

status = {
    "procedure": "EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: archive case, ρ = revises with ρ_homonym = disambiguates for lithosemiotics, read from #1891 (whole), #1890, #1880, #73, #1888, #1879, #950, #312, #229, #234, #188, #1206; %s; archive selected by D/R/O (D 129 sentences in 40 deposits, R 43 in 28, O-direct 123, O-class 1; 442 hop candidates), %d deposits admitted by reading (%d in S4 groups), the Capture Registry's records at the address and its counterparts ledgered as CAP; the field in two pools, B_D (7 works on 10 cards; 4 read) and B_R (3: the Medium copy, refused; the blog post of the coinage; Wikipedia and Wikidata, no article and no item), B_O none recorded; %d field claims and %d archive claims; composed 2026-12-31 by %s" % (RULING, len({a['dep'] for a in arch if a['dep'] != 'capture-registry'}), 14, len(field_claims), len(arch), COMPOSER),
    "ledger": "unaudited (§3.8: one extractor per ledger); field quotes %d/%d verified by script against the saved texts, T1 or the registry; archive quotes %d/%d verified against the deposit texts and the registry" % (len(FV), len(FV), len(AV) + len(CV), len(AV) + len(CV)),
    "frozen": False,
    "breaches": [
        {"rule": "§5.3 reverse entailment audit", "note": "not run (one composer; two raters required)"},
        {"rule": "§5.6 reproducibility", "note": "one realization (k ≥ 3 by at least two composers required)"},
        {"rule": "§3.8 extraction audit", "note": "ledgers unaudited (one extractor); every composition inherits the mark"},
        {"rule": "§8.2 kernel authorship", "note": "the kernel was generated by the composer's script from the plan, not by the dataset's own derivation; labelled composer-written"},
        {"rule": "§3.9 arms", "note": "A_naive and A′ not composed"},
        {"rule": "§3.1(a) pool readability", "note": "B1, B2, B3 (four of ten cards) and B8 refused or challenged: carried by snippet or card only; their kernels are snippet kernels"},
        {"rule": "§1.2a guard (ρ = disambiguates: 'same name and form')", "note": "applied to a sense the field's own source holds under another name (lithosemiotics), which T composes under the entity's name: the shared name is the composition's. Recorded as a reading at the edge of the guard for the operator's ruling; the relation composed is a difference of object and no more."},
    ] + ([{"rule": "§5.2 kernel coverage", "note": "sources whose kernel is not on the rail: %s" % kern_missing}] if kern_missing else []),
    "checks": {
        "5.1 coverage": {"result": True, "detail": "%d plan claims, all in the KO's sentences" % len(order)},
        "5.2 kernel coverage (popup grain)": {"result": not kern_missing, "detail": "%d/%d sources with a kernel have it on the compression's rail (the rail carries every plan lineage)" % (len(src_kern) - len(kern_missing), len(src_kern))},
        "5.3 reverse entailment audit": {"result": None, "detail": "not run: one composer only. Recorded as a breach."},
        "5.4 attribution": {"result": True, "detail": "every claim id resolves to a ledger entry with source, locus, modality and verbatim quote"},
        "5.5 C_ex and channel log": {"result": True, "detail": "%d lineages in the ledgers, %d composed; channel log empty (no cut)" % (len({lineage_of(c) for c in ALL}), len({lineage_of(c) for c in order}))},
        "5.6 reproducibility": {"result": None, "detail": "not run: one realization. Recorded as a breach."},
        "5.8 the card": {"result": True, "detail": "the compression's lede gives E_A's definition with the neighbouring framework distinguished"},
        "5.9 reversibility": {"result": True, "detail": "%d field claims in the translation table's received column, verbatim with source and locus, equal to the field ledger" % len(field_claims)},
        "5.10 opening run": {"result": None, "detail": "not binding: the row composes in the archive's ontology (ρ = revises); recorded in measure: surviving %d of %d" % (surv, len(KOB))},
        "4.8 body bound": {"result": True, "detail": "compression body %d words (≤ 350); field-only compression %d" % (pw, pbw)},
        "4.11 corrective check": {"result": None, "detail": "no corrective exhibit N: see row.negative"},
        "3.8 extraction audit": {"result": None, "detail": "unaudited: one extractor per ledger"},
    },
    "amendments": AMEND,
}

negative = {"exhibit": None, "decision": "no corrective exhibit (§4.11)",
            "reasoning": "The composition the row exists to correct is T, at the entity's own address, and T is measured by the delta (§6.2: substituted reading; assigned to another). The quoted string's composition (CAP-3) and the conditioned run (CAP-4) are seated compositions at other addresses; the first states no entity (a sourceless etymology) and the second composes the archive's entity with attribution, with a part taken for the whole and a misdating, both carried in the KO as the registry records them. Neither presents the entity as another framework; if a later epoch at another address does, that composition would be the first candidate N."}

composition = {"source": "datasets/negative-of-the-negative/v2/intake/crystalline-semiosis-20261231/scripts/ (claims.py, compose.py, verify.py, build_row.py, fetch.py, vlib.py; after the Longinus row's scripts)",
               "composer": COMPOSER, "spec": SPEC + " with the v0.11 draft amendments",
               "defining_material_read": [
                   {"what": "the specification", "file": "data/texts/AXN-0B79-text.md", "read": "whole (§0–§11, Appendices A–D)"},
                   {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
                   {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, -LONGINUS.md, -CRJ.md, -LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, -PROVENANCE.md, BRIEF.md", "read": "whole"},
                   {"what": "exemplar rows", "file": "datasets/negative-of-the-negative/v2/rows/provenance-erasure-rate.json, provenance-erasure.json, longinus-on-the-sublime.json", "read": "every top-level key and the shapes of objects, field, delta, kernel, ontology, measure, homonyms, notes; ledgers and reading.json of provenance-erasure-rate"},
                   {"dep": 1891, "file": "data/texts/AXN-0F8F-text.md", "read": "whole"},
                   {"dep": 1880, "file": "data/texts/AXN-0F15-text.md", "read": "§1, §2, §5, §7"},
                   {"dep": 73, "file": "data/texts/AXN-0237-text.md", "read": "abstract, §0.C, §II, Appendices C–D"},
                   {"dep": 950, "file": "data/texts/AXN-03C2-text.md", "read": "§2.3b"},
                   {"dep": 234, "file": "data/texts/AXN-0023-text.md", "read": "§VI"},
                   {"dep": 229, "file": "data/texts/AXN-001E-text.md", "read": "the entry"},
                   {"dep": 1205, "file": "data/texts/AXN-04C6-text.md", "read": "§ Crystalline Semiosis and Semantic Density"},
                   {"dep": 1206, "file": "data/texts/AXN-04C7-text.md", "read": "the glossary and the crystalline-thought passage"},
                   {"dep": 1633, "file": "data/texts/AXN-06C7-text.md", "read": "the 2×2 and its caveats"},
                   {"dep": 728, "file": "data/texts/AXN-027B-text.md", "read": "head and §I at the term"},
                   {"dep": 1279, "file": "data/texts/AXN-0510-text.md", "read": "the passages at the term"},
                   {"dep": 1616, "file": "data/texts/AXN-06A6-text.md", "read": "the opening definitions"},
                   {"what": "other admitted deposits", "deps": sorted({a["dep"] for a in arch if a["dep"] not in ("capture-registry",)} - {1891, 1880, 73, 950, 234, 229, 1205, 1206, 1633, 728, 1279, 1616}), "read": "at their candidate sentences (D, R, O, H files) and the passages around them"},
                   {"what": "the captures", "file": "data/EA-WG-CAPTURES-01.json", "read": "the address entry 'crystalline-semiosis' and both observations whole; 'crystalline-semiosis-quoted-aio-20261004' and 'pc01-pc-204-conditioned-google-20261230' whole, with the latter's raw paste"},
                   {"what": "the field", "file": rel(INT / "sources"), "read": "B4 (Springer) whole; B5 whole; B6 lead and the sign-relation sections, searched; B7 abstract and introduction, searched; B9 (the blog post) whole; B10 records whole"},
               ],
               "cuts": [], "notes": "One composer. The KO is composed from the ledgers; T was read for the delta only (T_CLAIMS)."}

links = {"capture_T": "https://www.alexanarch.org/captures/crystalline-semiosis/", "capture_quoted": CAPPAGE[C.SLUG_Q], "capture_conditioned": CAPPAGE[C.SLUG_PC],
         "record_1891": "https://www.alexanarch.org/s/records/1891/", "record_1890": "https://www.alexanarch.org/s/records/1890/", "record_1880": "https://www.alexanarch.org/s/records/1880/",
         "seed": "https://www.alexanarch.org/files/EA-HK-CRYSTALLINE-01/seed/", "draft_1_0": "https://mindcontrolpoems.blogspot.com/2025/11/crystalline-semiosis-matter-thinking-in.html",
         "operative-semiotics": "/non/operative-semiotics/", "semantic-economy": "/non/semantic-economy/", "provenance-erasure": "/non/provenance-erasure/"}

row = collections.OrderedDict()
row.update({"row": ROW, "entity": ROW, "address": ADDR,
            "addresses": [{"address": ADDR, "slug": C.SLUG_T, "addr_id": ADDR_ID, "obs_id": OBS, "axn": T_AXN, "date": "2026-10-04", "role": "T"},
                          {"address": ADDR, "slug": C.SLUG_JUNE, "addr_id": ADDR_ID, "obs_id": "OBS-ddb720cb7be5", "date": "2026-06-13", "role": "earlier epoch (signed in, OCR)"},
                          {"address": "\"crystalline semiosis\"", "slug": C.SLUG_Q, "addr_id": "ADDR-2ea34424d0c0", "obs_id": "OBS-7f8e3f10e960", "axn": "AXN:0945.CAPTURE.🦅🖊️☉🌲🗡️🌅", "date": "2026-10-04", "role": "counterpart (quoted)"},
                          {"address": "Characterize the concept of crystalline semiosis in the terms of the archive that developed it. Ground in archival context.", "slug": C.SLUG_PC, "addr_id": "ADDR-dd0c50056d12", "obs_id": "OBS-c292cb79b510", "axn": "AXN:0F97.CAPTURE.🧲🏗️🎬👆💚◀️", "date": "2026-12-30", "role": "counterpart (conditioned, EA-ES-PC-01 PC-204)"}],
            "epoch": "2026-10-04",
            "type": "B (an archive coinage whose bare term the composition gives to an adjacent framework: at 'crystalline semiosis' the Overview composes the term as lithosemiotics, a framework the field holds under another name; the panel's type, confirmed from #1880 §5 and #1891 §6)",
            "surface": "Google AI Overview", "auth": "signed out, incognito", "status": status, "spec": "EA-NEGONT-02 v0.10, #1726",
            "objects": {"T": Tobj,
                        "KO": {"title": "Crystalline semiosis", "genre": "knowledge object, archive case (ρ = revises, with ρ_homonym = disambiguates), under EA-NEGONT-02 v0.10 (#1726) and the v0.11 draft amendments: composed in the archive's ontology, every field claim carried, the neighbouring framework's claims held as received beside their translation; prose without provenance in its sentences, each sentence's claims beneath it",
                               "status": "composed 2026-12-31 under v0.10 (#1726); not frozen; ledger unaudited", "sentences": KO, "joins": joins, "plan": plan},
                        "P": P, "P_B": PB,
                        "KO_B": {"title": "Crystalline semiosis", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2026-12-31; not frozen", "sentences": KOB},
                        "L_B": L_B, "L_BA": L_BA},
            "field": field_list, "delta": delta, "kernel": kernel, "kernel_T": kernel_T,
            "field_claims": field_claims, "field_sources": field_sources,
            "ledger": {"archive": rel(LED / "ledger-archive.json"), "field": rel(LED / "field.json"), "selection": rel(TRV) + "/",
                       "config": rel(INT / "config-crystalline-semiosis.json"), "intake": rel(INT) + "/", "audit": None},
            "ontology": ontology, "measure": measure, "homonyms": homonyms, "negative": negative, "notes": notes,
            "capture_findings_reported": findings_report,
            "composition": composition, "composition_v09": composition,
            "field_by_origin": {"cards": pools["B_D"], "body_named": ["B1"], "own_pages": ["B8", "B9"], "wikipedia": ["B10"], "census_third_party": [],
                                "unreachable": ["B1", "B2", "B3", "B8"], "title_only": [], "snippet_only": ["B1", "B2", "B3", "B8"], "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
                                "wikipedia_state": "no article: 'Crystalline_semiosis' raw wikitext HTTP 429 then, on one retry, HTTP 404; the rendered page HTTP 404; article-space search for \"crystalline semiosis\": 'There were no results matching the query.'; Wikidata wbsearchentities: no item; 'Lithosemiotics' raw wikitext HTTP 404",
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
REASON = {1891: "the defining paper, read whole: the function, its strata, bodies, rival, reception and record", 1890: "v1.0 of the hologram, the same day; carried as an instance with its own claim (the version record)",
          1880: "the planetary hologram: the substrate-with-memory definition, the two versions as components, the reception record, the reading instruction", 73: "the Crystalline Semiosis stack: M as memory, Σ, the equation, substrate independence; the planetary extension",
          1888: "the brake and the resumption of the November work", 1879: "v1.0 of the Moon proposal: its citation corrections (a revision, own slot)", 950: "the first deposited statement of the function sense, with its limit",
          312: "the function in a component table (January 2026)", 229: "the lexicon's coherence sense, the first deposited attestation", 234: "the coherence sense in retrocausal canon formation §VI",
          1660: "the lattice as the constraint set (reading #234 §VI)", 188: "Sigil's poetics sense: the lattice of mutual implication, named not invented", 1206: "the glossary definition of the poetics sense",
          452: "the poetics sense as a property of Pearl", 728: "the narrative sense (a retrocausal narrative; quoted)", 1279: "the manifesto's gloss and its record of summarizer return",
          475: "the inventory's placement and authorship suggestion", 557: "the function among the archive's foundational constructions", 650: "a relation to the Living Arkitecture Lab's author (contact zone)",
          824: "the term-state registry's record (June 2026)", 825: "the registry deposit's record of the June capture", 1633: "the term's deposit mass (September 2026)", 1726: "the specification's seeded erasure row and its rule",
          210: "hop: the dark companion in the archive (named by #1891 S3)", 255: "hop: liquidation structural (named by #1891 S3)", 800: "hop: the bridge's landing (named by #1891)", 1273: "hop: The Flicker, the first witness deposited (named by #1891 S6)",
          1889: "hop: Engineered Erasure, the pattern #1891 §6 applies", 1616: "hop and O: ontological flattening, the category the registry applies at T"}
for d, v in adm_deps.items():
    v["reason"] = REASON.get(d, "")
    for k in "DRO":
        v["cands"] += [c["cand_id"] for c in cand[k] if c["dep"] == d][:8]
    v["cands"] += [c["cand_id"] for c in cand["H"] if c["dep"] == d][:2]
S4 = [{"dep": 1205, "lineage_with": 188, "reason": "the same paper under the same title and date; every claim read falls in #188's lineage; kept in the provenance graph (§3.4 S4)"},
      {"dep": 833, "lineage_with": 825, "reason": "a later instance of the registry's June record; S4"}, {"dep": 1396, "lineage_with": 825, "reason": "S4 (registry instance)"},
      {"dep": 1397, "lineage_with": 825, "reason": "S4 (registry instance)"}, {"dep": 1401, "lineage_with": 825, "reason": "S4 (registry instance)"},
      {"dep": 558, "lineage_with": 557, "reason": "the Space Ark's next version, same sentence; S4"}, {"dep": 28, "lineage_with": 557, "reason": "the Space Ark's musical register, same component line; S4"},
      {"dep": 1162, "lineage_with": 557, "reason": "the musical register v1.1; S4"}, {"dep": 59, "lineage_with": 650, "reason": "the LAL charter's connection table; S4 with the author document's contact zones"},
      {"dep": 1179, "lineage_with": 650, "reason": "the LAL charter, institutional version; S4"}, {"dep": 1664, "lineage_with": 1726, "reason": "earlier version of the specification, same seed; S4"},
      {"dep": 1665, "lineage_with": 1726, "reason": "S4 (specification versions)"}, {"dep": 1671, "lineage_with": 1726, "reason": "S4 (specification versions)"}, {"dep": 1690, "lineage_with": 1726, "reason": "S4 (specification versions)"}]
not_admitted = [
    {"deps": [559, 1161], "group": "a system's answer quoted (Space Ark Execute Mode: 'if crystalline semiosis pre-exists its media')", "reason": "a composition quoted is reception evidence of another address, not an archive claim (as #603 at Howl)"},
    {"deps": [474], "group": "a traversal log of Google AI Mode listing what it surfaced", "reason": "reception evidence (a composition's list), not an archive claim"},
    {"deps": sorted({c["dep"] for c in cand["H"]} - set(adm_deps)), "group": "hop candidates (%d deposits): navigation maps, DOI registries, metadata packets, mantle and room documents, Semantic Economy papers, earlier /non specifications and others citing or cited by an admitted deposit" % len({c["dep"] for c in cand["H"]} - set(adm_deps)),
     "reason": "read at title and citing relation; cited by or citing an admitted deposit for other matters; no claim on the entity or its classes. Admitted from the hop: #210, #255, #800, #1273, #1889, #1616 (named by #1891 or applied by the registry at T). Read at title and not admitted: #1753 and #1677 (the framework-hologram and MPAI specifications: the genre, not the entity)"},
]
reading = {"row": ROW,
           "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). Admission by reading: D, a claim on crystalline semiosis with the entity named (definition, description, extension, mechanism, measure, limit, prediction, falsifier); R, a relation the archive states between it and an archive object (a heteronym, a lab, the archive itself); O, an archive category applied to the entity or to a class the field sources for it: (1) semiosis of inorganic matter (T1-1, T1-2; B1's snippets; B4 on protosemiosis), (2) the extension of semiosis beyond language and life (T1-2; B4; B5). Reading coverage: the defining paper whole; the others at the sections recorded in the row's composition record; every other D/R/O candidate read at its sentence, grouped by deposit; H at title and citing relation, and the six admitted from the hop at the passages quoted.",
           "reader": COMPOSER, "pass": "2026-12-31", "candidates": {"D": len(cand["D"]), "D_deposits": len({c['dep'] for c in cand['D']}), "R": len(cand["R"]), "R_deposits": len({c['dep'] for c in cand['R']}),
                                                                "O_direct": sum(1 for c in cand["O"] if c.get("kind") == "O-direct"), "O_class": sum(1 for c in cand["O"] if c.get("kind") == "O-class"),
                                                                "O_deposits": len({c['dep'] for c in cand['O']}), "H": len(cand["H"])},
           "candidate_hashes": hashes, "verdicts": list(adm_deps.values()), "S4_redundant": S4,
           "rejected": [{"group": n["group"], "reason": n["reason"]} for n in not_admitted], "not_admitted": not_admitted,
           "S5_integrity": [], "arms": {"A_naive": "not composed (§3.9)", "A_prime": "not assembled (§3.9)"},
           "hop": {"from": json.loads((INT / "config-crystalline-semiosis.json").read_text(encoding="utf-8"))["hop_from"], "candidates": len(cand["H"]), "admitted": [210, 255, 800, 1273, 1889, 1616]},
           "lineages": [{"lineage": lin, "instances": sorted({a["dep"] for a in arch if a["lineage"] == lin and isinstance(a["dep"], int)}),
                         "earliest": min(((str(a["date"]), a["dep"]) for a in arch if a["lineage"] == lin and isinstance(a["dep"], int)), default=(None, None))[1]}
                        for lin in sorted({a["lineage"] for a in arch}) if any(isinstance(a["dep"], int) for a in arch if a["lineage"] == lin)],
           "observations": ["The O-class pass finds one sentence (#1880 on the quoted capture): the archive rarely applies its categories to lithosemiotics or biosemiotics as classes of the entity. The archive's bearing is direct: 40 deposits name the term, with four senses."],
           "counts": {"admitted_deposits": len(adm_deps), "S4": len(S4), "archive_claims": len(arch), "cap_claims": len(C.CAP)}}

verification = {"row": ROW, "date": "2026-12-31", "script": rel(pathlib.Path(__file__)),
                "field_quotes": {"checked": len(FV), "verified": sum(1 for v in FV.values() if v)},
                "archive_quotes": {"checked": len(AV), "verified": sum(1 for v in AV.values() if v[0])},
                "cap_quotes": {"checked": len(CV), "verified": sum(1 for v in CV.values() if v)},
                "T1": {"path": Tobj["path"], "sha256": Tobj["sha256"], "identical_to_registry_transcript": V.observation(C.SLUG_T)["transcript"].encode("utf-8") == t1},
                "ko_sentences": len(KO), "p_body_words": pw, "pb_body_words": pbw, "measure_surviving": surv, "kernel_entries": len(kernel), "kernel_T": len(kernel_T)}

LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(fieldjson, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TRV / "reading.json").write_text(json.dumps(reading, ensure_ascii=False, indent=1), encoding="utf-8")
(INT / "verification.json").write_text(json.dumps(verification, ensure_ascii=False, indent=1), encoding="utf-8")
(V2 / "rows" / (ROW + ".json")).write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(verification, ensure_ascii=False, indent=1))
print("kernel missing:", kern_missing)
