"""Build the /non row operational-semiotics (2027-01-01) from claims.py, compose.py and frame.py: T's file, the two
ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its saved text.
Adapted from intake/operative-semiotics-20261231/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "operational-semiotics"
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

eE = entry(SLUG_ENTRY); eT = entry(SLUG_T)
cap_slugs = list(dict.fromkeys(c[1] for c in CAP))
def cap_url_of(slug):
    e = entry(slug)
    return e.get("cite") or cap_url(slug)

# ---------------- T: the registry's transcript string, byte for byte ----------------
T_STR = eT["transcript"]
t_bytes = T_STR.encode("utf-8")
(INTAKE / f"T1-{SLUG_T}.txt").write_bytes(t_bytes)
t_sha = sha(t_bytes)
T_body = "\n".join(l for l in T_STR.split("\n", 1)[1].split("\n") if not l.startswith("[chip:"))
t_words = wc(T_body)
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
CHIP_SRC = {1: "B1", 2: "B2", 3: "B3", 4: "B4"}
card_rail = [{"n": c["n"], "site": c["site"], "title": c["title"], "snip": c["snip"], "rel": c.get("rel"), "note": c.get("note"),
              "field_source": CHIP_SRC[c["n"]]} for c in eT["cite_list"]]
eP = entry(SLUG_PRIOR)
ORG = eT["organic_results"]
SNIPS = {"B1": ORG[3]["title"] + "\n" + ORG[3]["snip"], "B2": eP["cite_list"][0]["snip"] + "\n" + ORG[2]["snip"],
         "B3": ORG[1]["snip"], "B4": ORG[0]["title"] + "\n" + ORG[0]["snip"]}

# ---------------- field ledger ----------------
SOURCES = sorted(SOURCES, key=lambda x: int(x[0][1:]))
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
                                 (f"HTTP 404: no article at the title (recorded as the article's absence, §3.1(a))" if r["http"] == 404 else
                                  f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route"))})
    if sid == "B2":
        tried.insert(0, {"search": "WebSearch, two queries by title and site ('\"The theory of operational semiotics\" academia.edu Pearson'; 'academia.edu \"theory of operational semiotics\" mood operators semantic operators natural language sentences'), 2027-01-01",
                         "result": "the document's own URL not found; the uploader's profile found (avillager.academia.edu/CharlsPearson)"})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "title_only": title_only, "url": (FR[fids[0]]["url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "as": f"chip {sid[1:]}, body-named, ranked {[4, 3, 2, 1][int(sid[1:]) - 1]}"}] if pool == "B_D" else
                             ([{"slug": SLUG_PRIOR, "as": "a card of the earlier epoch (2026-09-28)"}] if origin == "earlier_epoch_card" else [])),
           "names_operator": ("yes (Charls Pearson)" if sid in ("B10", "B11", "B12", "B8", "B9") else ("by its card: Pearson's paper" if sid == "B2" else ("by its snippet (the work's author)" if sid in ("B1", "B3") else ("no" if files else "unread")))),
           "names_archive": ("yes (the archive's own surface)" if sid in ("B10", "B11", "B12") else ("no" if (files or sid in SNIPS) else "unread"))}
    if sid in SNIPS: ent["snippet"] = SNIPS[sid]
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    hay = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5]) if S[5] else SNIPS[s]
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "offsets": {"chars": offsets(q, hay), "unit": "Unicode code points, [start, end) in the saved text (or the snippet)"},
                         "checked_against": (f"saved text of {s} under {INR}sources/ (whitespace-normalised; multi-part quotes joined by ' … ', each part checked)" if S[5]
                                             else "the ranked result's title and snippet, and for B2 also the earlier epoch's card snippet, as the registry records them (organic_results; cite_list)")}
field_claims["F3"]["marks"] = ["the dates 1982–1998 as the archive's own surface gives them; #1541 §1 corrects the closing date (D1541-07) and #1542 §1 holds 1998 not terminal (D1542-02)"]
field_claims["F24"]["marks"] = field_claims["F3"]["marks"]
field_claims["F26"]["marks"] = ["June 2026; 'internal versus external' withdrawn by #1535 §1 C4 (D1535-07)"]
field_claims["F29"]["marks"] = ["June 2026; the 2008 and 2015 statements added by #1542 §1 (D1542-02)"]
field_claims["F40"]["marks"] = ["the chapter gives Peter Lang as the 1998 volume's publisher; #1541 §1 gives the Philosophy Documentation Center (D1541-03); both carried with their sources (P_coh)"]
field_claims["F1"]["marks"] = ["a truncated card snippet: its text ends '…semantic o...'"]
B_O = [dict(o, **{"is": CHIP_SRC[o["n"]] if o["n"] <= 4 else None, "archive_or_own_site": False, "fetched": (CHIP_SRC[o["n"]] + " (refused; snippet stands)") if o["n"] <= 4 else None}) for o in ORG]
for o in B_O:
    if o["n"] > 4: o["is"] = "a ranked page of general semiotics; not the entity"
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [f"O{o['n']}" for o in B_O]}
FIELD_LEDGER = {
 "row": ROW, "address": "operational semiotics", "addresses": ["operational semiotics"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's four chips, each a site label, each with its source named in T's body or ranked beneath it: B1 Ormerod 2023 (Wiley, refused 403), B2 Pearson's upload (Academia.edu, refused 403; the document's URL not found), B3 Bouissac 1980 (ResearchGate, refused 403), B4 Wikipedia (the chip's article unnamed; the first ranked result, 'Semiotics', refused 429); each stands by its ranked title and snippet (B2 also by the earlier epoch's card snippet). B_R: Wikipedia's absence at the name (B5), Wikidata (B6, refused 429), the publisher's page of the 1998 paper (B7, refused 403), two third-party sources the archive's reception map read (B8 the SSA obituary, B9 the 2015 Handbook chapter page), and the three archive cards of the earlier epoch of 2026-09-28 (B10 the reconstruction's page, B11 the site of operative semiotics, B12 the record of #801), carried in B_R as earlier-epoch cards (a declared extension of §3.1(a)'s origins, recorded in open_procedure) and never as evidence of what T had. B_O: the eight ordinary results beneath T, in order (field_by_origin.pool_ranked); results 1–4 are the chips' sources and are carried once, in B_D; results 5–8 are general semiotics pages; none is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): what it is; the Semiotic Paradigm; the apparatus; its stated limits; its author and institutions; its reception; its texts; two programmes; the projection and the Pearson limit; the archive's earlier characterizations; the reference works. B2 and #1535, B4 and #801 are one work each.",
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
                 "quote_ok": ok, "quote_check": "within the deposit text as loaded (whitespace-normalised; markdown emphasis stripped)",
                 "offsets": {"file": f, "chars": offsets(q, (ROOT / f).read_text(encoding="utf-8")), "unit": "Unicode code points, [start, end) in the raw file, one pair per quoted part"}})
def cap_off(slug, fld, q):
    e = entry(slug); m = re.match(r"(\w+)(?:\[(\d+)\])?", fld); v = e.get(m.group(1))
    if m.group(2) is not None: v = v[int(m.group(2))]
    return {"file": "data/EA-WG-CAPTURES-01.json", "field": f"{slug}.{fld}", "chars": offsets(q, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)),
            "unit": "Unicode code points, [start, end) within the field's string"}
for (cid, slug, fld, q, claim, kind, mod, kern, lin) in CAP:
    e = entry(slug)
    ok = found(q, entry_text(slug))
    if not ok: fails.append(("cap", cid))
    u = cap_url_of(slug)
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": u, "label": "CAP"}, "surface": {"url": u},
                 "claim": claim, "kind": kind, "modality": mod, "strata": ["D"], "locus": f"{slug}, {fld}", "quote": q,
                 "kernel": kern, "const": False, "lineage": lin, "date": e.get("date"),
                 "title": f"Capture Registry (EA-WG-CAPTURES-01), {slug} ({e.get('obs_id')}{', ' + e['axn'] if e.get('axn') else ''})",
                 "creator": "Lee Sharks (the registry)", "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": ok,
                 "quote_check": "within the observation's or entry's reading, analysis, findings, d and per_note as loaded (whitespace-normalised)",
                 "offsets": cap_off(slug, fld, q)})
AIDS = {c["id"]: c for c in arch}
off_missing = [c["id"] for c in arch if any(o is None for o in c["offsets"]["chars"])]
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
opening_run = bool(surv) and surv[0] == (1, 1) and all(n == i for (i, n) in surv[:2])

def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids); p_missing = sorted(set(ko_c) - p_ids)
def mkP(p, extra):
    return {"title": "Operational semiotics", **extra, "lede": {"text": "Operational semiotics " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

# rail: one card per lineage (§5.2)
lin_claims = collections.OrderedDict()
for s in ko:
    for c in s["claims"]:
        lin = (AIDS[c]["lineage"] if c in AIDS else field_claims[c]["lineage"])
        if c not in lin_claims.setdefault(lin, []): lin_claims[lin].append(c)
def earliest(cl):
    deps = [(AIDS[c]["date"] or "9999", AIDS[c]["dep"]) for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"]
    fs = [(field_claims[c]["source"]) for c in cl if c in field_claims]
    # a field source dated before every deposit in the lineage keeps the lineage's earliest (B8 2021, B9 2015, B1 Pearson)
    if any(s in ("B1", "B2", "B3", "B8", "B9") for s in fs): return sorted(s for s in fs if s in ("B1", "B2", "B3", "B8", "B9"))[0]
    if deps: return min(deps)[1]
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
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": "—", "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "licensed_by": acs, "archive_locus": "; ".join(f"#{AIDS[a]['dep']} {AIDS[a]['locus']}" for a in acs) or "—", "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
tr_unknown = sorted({a for (_, _, acs, _, _) in TRANSLATION for a in acs} - set(AIDS))
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- the corrective exhibit (§4.11) ----------------
eN = entry("operational-semiotics-bing-copilot-20260823")
corrections = []
for (nid, span, ty, acs, _) in N_MOVES:
    if not found(span, eN["transcript"]): fails.append(("N span", nid))
    kos = [s["n"] for s in ko if any(a in s["claims"] for a in acs)]
    pis = [f"{sec[1]} · {l}" for sec in P["sections"] for (l, t, cl) in sec[2] if any(a in cl for a in acs)]
    if any(a in P["lede"][1] for a in acs): pis.insert(0, "lede")
    corrections.append({"id": nid, "span": span, "type": ty, "answered_by": acs, "KO_sentences": kos, "P_items": pis,
                        "check": "answered" if (kos and pis) else "breach: unanswered"})
n_breach = [c["id"] for c in corrections if c["check"] != "answered"]

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F43", "F45"]
T_NOTE = {
 "F43": "the paper by title and author, 'Paul Bouissac explores this critique in The concept of semiotic operation on ResearchGate' (T1-6); its date (1980) not composed",
 "F45": "the article by its full title and author, 'Richard John Ormerod covers that territory in …' (T1-8)"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1). Every B_D source is unreachable and stands by its ranked title and snippet, so T's sentences about the works' contents can be checked only against those snippets",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_not_composed_note": {"F1": "the upload's own description, the factoring of natural-language sentences into mood and semantic operators, absent: the thread is composed as the Dynamic Principle (T1-3), which the readable B_D does not hold (B_R holds it: B9's keyword, B10 §2)",
                          "F42": "Ormerod's definition of semiotics absent; the thread composed as Peirce-style analysis bridging hard and soft modelling (T1-7)",
                          "F44": "Wikipedia's definition of semiotics absent; the chip's article unnamed"},
 "T1_outside_B_D": [
   "T1-1, the definition of operational semiotics as signs treated as active operations or transformations: in no readable source of B_D",
   "T1-2, 'there isn't one single textbook definition' and 'three overlapping threads': in no source of B; the works of B1 and B3 carry other titles ('The logic of semiotics applied to …', 'The Concept of Semiotic Operation'), so the name is the composition's for two of its three threads",
   "T1-3, the Dynamic Principle and 'complementing structural sign models': beyond B2's snippet; in B_R (B9 keyword, B10 §2, B8 USST)",
   "T1-5 and T1-7, the contents of Bouissac's and Ormerod's works: beyond their snippets",
   "T1-9, UX, human–computer interaction, industrial workflows, computational semiotics and cybersemiotics: in no source of B"],
 "attribution": "Bouissac and Ormerod are named with their works (T1-6, T1-8); the theory that bears the name is given as 'the Theory of Operational Semiotics document on Academia.edu' (T1-4), its author unnamed",
 "markers": "T carries four inline chips, each a site label without title or snippet (the registry's cite_list); eight ordinary results recorded beneath (organic_results)"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    return {
     "what it is": "rival claim: T1-1 and T1-2 (the name as a general treatment of signs as operations, with no single definition), against D1541-01 (the name is Pearson's theory)",
     "the Semiotic Paradigm": "missing distinction: T composes no USST and no paradigm",
     "the apparatus": "qualified claim: T1-3 (the Dynamic Principle alone)",
     "its stated limits": "missing distinction: T composes no limit of the theory",
     "its author and institutions": "missing distinction: T names no author for the theory",
     "its texts": "qualified claim: T1-4 (the theory given by its Academia.edu document), which D1541-04 qualifies (a mirror of a formally published paper)",
     "its reception": "missing distinction: no claim of T on the point",
     "two programmes": "missing distinction: T composes neither operative semiotics nor the distinction (held by omission, CAP-6-02)",
     "the projection and the Pearson limit": "missing distinction: no claim of T on the point",
     "the archive's earlier characterizations": "missing distinction: no claim of T on the point (the earlier epoch's T1-4, 'internal', composed the June form)",
     "the archive's revisions of its account": "missing distinction: no claim of T on the point",
     "its descent": "missing distinction: no claim of T on the point",
     "the neighbourhood under the label": "rival claim: T1-2 ('three overlapping threads'), the neighbourhood's works composed under the name",
     "its composition at its own address": "missing distinction: T says nothing of its address's record",
    }.get(lin, "missing distinction: no field claim on the point")
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]; f = FALSIFIERS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if a["dep"] != "capture-registry" else a["title"]),
                   "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": "—",
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'operational semiotics' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
for cN in corrections:
    kernel.append({"K": f"K{len(kernel)+1}", "claim": cN["id"], "source": "the corrective exhibit (§4.11 (4)): Bing Copilot, operational-semiotics-bing-copilot-20260823",
                   "M_src": "documented (N's move)", "sense": "its composition at its own address", "qualifiers carried": "signed in (the exhibit's auth)",
                   "f (source's own falsifiers)": "—", "contrast": f"N's claim: '{cN['span']}'",
                   "resolver": "a later observation at 'operational semiotics' on Bing Copilot (ADDR-7f911bb695dd), seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 172: (["D", "R"], "The War Over the Summarizer Layer (June 2026): the June characterization of TOS as a 1990s formal linguistics of sentence-factoring operators (narrowed by #1535 C1); R: the archive's term reorganized around it"),
 174: (["D"], "the MPAI of 9 June 2026: distinct from Pearson's TOS; the matrix's temporal frame (corrected); the challenge condition on 'distinct'"),
 798: (["D", "R"], "The Operative Field: Pearson's TOS an adjacent predecessor, no member"),
 799: (["D"], "the June critique of Pearson (superseded in series by #1535, retained unaltered): coherent on its own terms; the neutral container (corrected by C3); the two-sentence relation"),
 801: (["D"], "the June disambiguation: the distinction, the June characterization 'within semiosis' (withdrawn by C4), the decisive test, why the confusion occurs"),
 1535: (["D"], "The Operator and Its World v2.2: non-claims, correction ledger C1–C4, Pearson at full strength, ancestries, projection and failure, claim typing, boundary conditions, the debt, asymmetry, falsifiers, the Pearson limit"),
 1541: (["D", "R"], "the reverse disambiguation: Pearson's entity as subject, defined at full strength; citation; the programme; corrections; non-equivalence; projection; the collision graph; prohibited substitutions; T2"),
 1542: (["D", "R"], "the receptive environment of TOS: Pearson's doctorate, the 2015 restatement, self-elaboration, the reported typology, application zones, the negative finding, the joint provenance defense"),
 1549: (["D", "R"], "the negative theology of metadata: the label serving several entities; CPCE; Appendix E.C at 'operational semiotics'; the bifurcated node; the sincerity condition"),
 1611: (["D", "O"], "EA-NEGONT-01: the row of September 2026 (O: the archive's row type applied); the Bing answer as bleed onto a third party's representation"),
 1617: (["D"], "Substrate Sovereignty: the capture of 30 August with the archive's material in the organic field and absent from the sources"),
 1633: (["D"], "gw.tachyon: the Bing Copilot capture's title rendered without OPERATIVE"),
}
instances = {
 800: (174, "the executive summary's FAQ restates the June distinction and dating (#174, #801)"),
 1343: (174, "a restored duplicate of #800 (mistitled)"),
 1536: (1535, "Registering an Operator, the companion of #1535: its non-claims and canonical distinction restated"),
 173: (172, "the Retrieval Settlement Fortification Protocol: the June instance 'Pearson TOS, single Academia.edu PDF'"),
 1613: (1611, "the mirror: the Bing answer as one term holding another programme's definition, restating #1611 §bleed"),
 1643: (1633, "AI Fucking Lies: the Bing answer of 23 August and the 'operative' address's history, restated"),
 1684: (174, "the prediction index: the claims distinguishing the programmes (#174)"),
 170: ("CAP", "the June battery: compositions at the 'operative' address (the operative-semiotics row's)"),
 1609: ("CAP", "a composition at the 'operative' address"), 1660: ("CAP", "the 'operative' address's pattern restated"),
 1676: ("CAP", "a version of the Capture Registry (its count of the Bing entry's cards: see notes)"), 1895: ("CAP", "a composition at another address ('Characterize Operative Semiotics')"),
 1079: (801, "the Grundrisse's list of the disambiguation stack (#801 by title)"), 1488: (801, "the index package's list of the stack"),
}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|function:|id:|\{", s):
        return "read: a registry, table, keyword or reference line; a bare mention with no claim on the entity"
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
            r = f"an instance under S4 ({why})" + (f"; its lineage carried by #{base}" if isinstance(base, int) else "; the reception carried by the Capture Registry's records (CAP) and the operative-semiotics row")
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
                                "rejected: term-absent, read at title and citation edge; it bears on the archive's other instruments or entities (operative semiotics, SPXI, the semantic economy, model collapse, the Capture Registry) and says nothing of the entity")})
h_absent = sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k]))
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers #801, #799, #1535, #1541, #1542 and #1549 read whole; one citation hop forward and back from the {len(admitted)} deposits ledgered ({len(cand['H'])} candidates, {h_absent} term-absent)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity and says something of it; R where it relates the entity to an archive object (operative semiotics, the archive's reverse packet and its series); O-direct where the archive applies its own category to the entity (#1611's row type). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The name appears in 26 deposits. The archive composes Pearson's theory in a small stack: the June disambiguation and critique (#174, #799, #800, #801), the August reconstruction and reverse packet (#1535, #1541), the reception map (#1542) and the reflexive packet (#1549).",
   "Most other sentences name the theory at compositions of the 'operative semiotics' address (#170, #172, #1609, #1660, #1895), the operative-semiotics row's reception; they are carried there.",
   "The archive revises itself on the theory: #799 (June) is superseded in series by #1535 (August), whose correction ledger (C1–C5) and #1541 §1 correct the June characterizations; the site's page and #801's record keep the June dating."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]), "H_term_absent": h_absent,
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the address's compositions, ledgered beside the deposits: CAP-6 (T's observation), CAP-1 and CAP-2 (the earlier epochs of 28 September and 30 August), CAP-3 and CAP-4 (the misspelled addresses of the same session), CAP-5 (Bing Copilot, the corrective exhibit)"},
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
def nums(cl): return sorted({x["n"] for x in ko if any(c in x["claims"] for c in cl)})
def L_text(S_): return " ".join(s["text"] for s in S_)
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": len(card_rail),
       "words_note": f"{t_words} words in the answer body with its closer (regex {WRE}; the bracketed header line and the chip lines excluded); four inline chips, site labels only, none the archive's; eight ordinary results recorded (B_O)",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "operational semiotics", "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_ENTRY}].observations[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                        "words": t_words, "cards": len(card_rail), "chips": ["Wiley Online Library +2", "Academia.edu", "ResearchGate", "Wiley Online Library", "Wikipedia +1"], "source_panel": "none; inline chips rendered as [chip: site +N]", "organic_results": ORG, "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Operational semiotics",
        "genre": "knowledge object, equal-terms case (ρ = extends, the near-homograph inside ρ = disambiguates), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings and revisions, the obituary's judgment, the Capture Registry's findings)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE1.md; not frozen", "sentences": ko,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the entity's dependency order (§4.7, equal case): what it is, its author, its texts, its apparatus, its stated limits, its reception, the different programme, the projection, the archive's revisions, the neighbourhood, the reference works, its composition at the address; field and archive claims ordered together within each sense by genealogy, neither ledger placed first as a block"},
          {"act": "holding two publishers of the 1998 volume", "sentences": nums(["D1541-03", "F40"]), "claims": ["D1541-03", "F40"], "note": "the Philosophy Documentation Center (#1541 §1) and Peter Lang (the 2015 chapter's reference), each with its source (P_coh)"},
          {"act": "holding the archive's dates across its revisions", "sentences": nums(["D174-02", "F29", "D1535-04", "D1541-07", "F3", "F24"]), "claims": ["D174-02", "F29", "D1535-04", "D1541-07", "F3", "F24"], "note": "the June dating and characterizations, their August corrections, and the surfaces that keep the June dating, each with its date"},
          {"act": "the registry's reading carried at its grade", "sentences": nums(["CAP-1-02", "CAP-1-04"]), "claims": ["CAP-1-02", "CAP-1-04"], "note": "the other programme without an author, recorded as the registry records it"},
          {"act": "the near-homograph composed as the distinction requires", "sentences": senses["Operative semiotics, a different programme"], "claims": ["D1541-17", "D801-01", "D1541-09"], "note": "ρ_homonym = disambiguates (v0.11 §1.2a): operative semiotics named and held apart; its own row composes it"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F1": "a truncated snippet", "F26": "June 2026, withdrawn by D1535-07", "D801-02": "withdrawn by D1535-07", "D799-02": "corrected by D1535-06", "D174-02": "corrected by D1541-07", "D172-01": "narrowed by D1535-04", "D801-04": "hypothesis", "D1549-05": "hypothesis (a model)", "D1542-08": "hypothesis", "D1542-06": "reported status"},
                 "conflicts": [{"claims": ["D1541-03", "F40"], "rule": "P_coh", "resolution": "both composed with their sources"}], "cuts": []},
        "governing_question": "what operational semiotics is as its own texts, its author's record and the archive's defining papers hold it, what it is to operative semiotics and to the neighbours its name draws in, and how compositions at the name have stated it; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the one claim space of the equal case; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Operational semiotics", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), the equal case (§0.4), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (ρ = extends; the near-homograph inside ρ = disambiguates): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried as received."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: Pearson's Theory of Operational Semiotics as Pearson's upload, the obituary, the 2015 chapter page and the archive's earlier-epoch cards state it, beside the two neighbouring works T's chips lead to"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url') or t.get('search')} {t.get('result')}" for t in s["fetched"]["tried"]))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["negative"]["corrections"] = corrections
row["negative"]["corrective_check"] = {"rule": "§4.11 (3): every move answered by a KO sentence and a compression line; a gap a breach", "breach": bool(n_breach), "unanswered": n_breach}
row["negative"]["check"] = {"rule": "§4.11 (3): every move of N answered by at least one knowledge-object sentence and one compression line that carry the archive claims answering it; a gap is a breach, recorded", "answered": len(corrections) - len(n_breach), "of": len(corrections)}
row["negative"]["exhibit"].update({"address": "operational semiotics", "record": row["negative"]["exhibit"]["url"],
    "role": "N, the corrective exhibit: the composition the entry is composed to correct (§4.11). The same string on another surface, signed in, an earlier epoch (2026-08-23); outside B; not aligned in §6."})
row["negative"]["transcript"] = {"sha256": sha(eN["transcript"].encode("utf-8")), "of": "the registry's transcript string of operational-semiotics-bing-copilot-20260823", "words": wc(eN["transcript"])}

row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; four inline chips, site labels only; B_D = the chips' sources, each named in the body or ranked beneath: B1 Ormerod 2023, B2 Pearson's upload, B3 Bouissac 1980, B4 Wikipedia; every one refused, each standing by its ranked title and snippet): composed: Bouissac's paper by title and author (F43, T1-6) and Ormerod's article by title and author (F45, T1-8). "
             "Available, not composed: the upload's own description, the factoring of natural-language sentences into mood and semantic operators (F1); Ormerod's and Wikipedia's definitions of semiotics (F42, F44). "
             "Substituted reading: the name given to three 'threads', two of them works whose own titles carry other names (T1-2 against F43, F45); the one work that bears the name is given as 'the Theory of Operational Semiotics document on Academia.edu' (T1-4), its author unnamed, where the other two authors are named. "
             "Only in the transcript: the definition (T1-1); 'there isn't one single textbook definition' (T1-2); the contents of the threads beyond the snippets (T1-3, T1-5, T1-7), of which the Dynamic Principle stands in B_R (B9, B10); the adjacent fields, UX, computational semiotics and cybersemiotics (T1-9). "
             "Content replaced by use: the closer (T1-10). Operative semiotics and the archive do not appear (CAP-6-02); no ranked result is the archive's."),
 "T_vs_LB_reading": "Read against its own chips, the composition gathers three works under the name and names two of their authors; the theory the name belongs to enters as an Academia.edu document with its Dynamic Principle and no author. Its sources are readable only by their snippets, which hold less than the composition says of them. Against the earlier epoch of 28 September, whose three archive cards gave Pearson's theory by name with its dates and the distinction from operative semiotics, the distinction and the author are gone; the neighbourhood of the 30 August epoch (Bouissac's semiotic operation, Ormerod's operational research) returns as threads.",
 "LB_vs_LBA": "Admission adds, in one claim space: the entity defined at full strength, the theory the name belongs to, with its programme (semiotic combinators, USST-2000's adoption) and its limits of scope (#1541 §1); the claim typing of its universal assertion and the reading of its boundary conditions (#1535 §6, §6a); its author's doctorate, its 2015 restatement, its self-elaboration, its constituency and application zones, the negative finding (no uptake in operational research, organizational semiotics or AI) and the reported typology (#1542); the two programmes held apart with the test and the challenge condition (#801, #174, #1541 §2); the projection, its failure condition, the Pearson limit, the non-claims, the debt and the falsifiers (#1535 §0, §4–§5, §7, §10); the archive's revisions of its June account (#799, #801, #174, #172 against #1535 §1, #1541 §1); the neighbourhood of nine objects, no umbrella theory, and the label's several entities (#1541 §4–§5, #1549 §1, §5); the address's compositions across four epochs, two misspellings and a second surface (CAP-1 to CAP-6; #1549 §8, E.C; #1611; #1617; #1633). Not surfaced: every archive deposit; B_O holds no archive result. No field claim is made wrong at its date (ρ = extends).",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["available, not composed (F1, F42, F44)", "substituted reading: the name assigned to works whose titles carry other names (T1-2 against F43, F45)", "attribution dropped for the one work bearing the name (T1-4: no author; B2's card is Pearson's paper)", "only in the transcript (T1-1, T1-2, T1-9; the threads' contents beyond the snippets)", "content replaced by use (T1-10)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "ranked, not composed: no instance (no ranked result the archive's or the entity's own; v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "ranked_note": "None of the eight ordinary results is the archive's or the entity's own; on 30 August the site of operative semiotics had ranked first at this string (CAP-2-02), and on 26 August four archive surfaces were ranked here (D1549-04).",
 "shape": "In #308's vocabulary: R_rel at the name, the neighbourhood's works gathered as 'threads' by shared vocabulary; A_cred in the attribution, the two authors of the neighbouring works named and the theory's own author left to its upload's host. Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B4, by their ranked titles and snippets; B5–B12 (B_R, including the earlier epoch's cards) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a public entity: a named theory of the field, with its author, texts and institutions; Wikipedia holds no article)",
    "definition": "Operational semiotics: Charls Pearson's Theory of Operational Semiotics (TOS), the dynamic half, with the Universal Sign Structure Theory, of Pearson's Semiotic Paradigm, which models semiosis through formal operators acting on sign structures, factoring natural-language sentences into mood and semantic operators (M : S; ph = X : P : S), with the Dynamic Principle and the doleme stack, extended to speech acts, intentionality and affect, its weakest part by Pearson's account its boundary conditions; Pearson (1932–2021) held the first American Ph.D. in semiotics (Georgia Tech, 1977) and was a founding member of the Semiotic Society of America; the 1998 paper in Semiotics (pp. 140–155), restated in the 2015 International Handbook chapter; the archive's cards describe it as Pearson's of 1982–1998, distinct from operative semiotics and related to it as a projection up to the Pearson limit (B1–B4, B8, B9)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same theory with the archive's defining papers admitted: defined at full strength as Pearson's formal theory of semiotic dynamics, the dynamic complement to USST, sentence factoring its route of entry and general semiotic scope its ambition, embedded in a programme of semiotic combinators and USST-2000, with AI among its resources and machine-mediated retrieval outside it (#1541 §1); its universal assertion typed and its boundary conditions read as representability constraints (#1535 §6, §6a); its reception a small, institutionally real constituency with no uptake in the neighbourhoods compositions merge it with (#1542); a different programme from operative semiotics, related to it from the operative side by projection with a stated failure condition, the Pearson limit, with no priority claimed and a debt recorded (#801, #1541 §2–§3, #1535 §0, §4–§7); the archive's June account of it revised in place (#1535 §1, #1541 §1); its name reaching a neighbourhood of distinct objects (#1541 §4, #1549 §1)",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in cap_slugs] + ["rows/operative-semiotics.json (the near-homograph's row, composed 2026-12-31; named in the brief among the defining material)"]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (the equal-terms case): the field-only KO's sentences as the KO's opening run in their own order", "breach": opening_run},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 3,
            "note": "the closing sense, the composition at the address, is the archive's records by nature (the Capture Registry's and the deposits'); the field's and the archive's claims are interleaved in every sense before it"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B4"], "body_named": ["B1", "B2", "B3"], "own_pages": ["B7"], "wikipedia": ["B5"], "wikidata": ["B6"], "census_third_party": ["B8", "B9"],
 "earlier_epoch_cards": ["B10", "B11", "B12"],
 "unreachable": ["B1", "B2", "B3", "B4", "B6", "B7"], "title_only": ["B6", "B7"], "snippet_only": ["B1", "B2", "B3", "B4"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "no article: https://en.wikipedia.org/wiki/Operational_semiotics and https://en.wikipedia.org/wiki/Charls_Pearson returned HTTP 404 (2027-01-01); Special:Search for \"operational semiotics\" (main namespace, full text) returned 'There were no results matching the query.' (B5, in B_R)",
 "own_pages_note": "the entity has no site of its own; its primary text's publisher page (B7, pdcnet.org via the DOI) refused the request (HTTP 403); Pearson's Academia.edu upload (B2) is a chip's source and its host refused the request (HTTP 403)",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The eight ordinary results beneath T, from the observation's organic_results (the paste from 'Ask anything' to 'More search results'). Results 1–4 are the sources of T's four chips (Wikipedia 'Semiotics', Bouissac on ResearchGate, Pearson's upload on Academia.edu, Ormerod on Wiley) and are carried once, in B_D. Results 5–8 are general semiotics pages (IASS-AIS, the Encyclopedia of Catholic Theology, Politics East Asia, Princeton). None is the archive's or the entity's own, so 'ranked, not composed' has no instance.",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}), the third observation of the entry {SLUG_ENTRY}, seated 2027-01-01 as a longitudinal observation; the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}). The surface and auth as the observation records them.",
 "T chosen by the brief's rule, on the coordinator's update of 2027-01-01 (the new observation seated during composition): every Capture Registry entry and nested observation whose q names the entity or its addresses was read (regex operational semio|Theory of Operational|charls pearson|operational semiptica over q, entries and observations): six observations in four entries (operational-semiotics-aio-20260830 with its observations of 2026-09-28 and 2027-01-01; operational-semiotica-aio-20260830; operational-semiptica-aio-20260830; operational-semiotics-bing-copilot-20260823). No EA-ES-PC-01 run names the entity. The bare composition at the entity's own address nearest the epoch is the 1 January 2027 observation. Earlier epochs, recorded and not aligned (§2.3–2.4): 2026-09-28 (CAP-1; four cards, three the archive's, carried in B_R as earlier-epoch cards B10–B12), 2026-08-30 (CAP-2), and 2026-08-23 on Bing Copilot, signed in (CAP-5; the corrective exhibit). The misspelled addresses of 30 August are other addresses (CAP-3, CAP-4).",
 "Drift between epochs (§2.4, adjudicable): on 28 September the composition gave Pearson's theory by name, with dates, and the archive's distinction in the archive's words, from three archive cards; on 1 January 2027 it gives three threads from four external chips, Pearson unnamed, the distinction and the archive absent. The 28 September state is the earlier row-epoch's, recorded in CAP-1 and kept in the KO's account of the address.",
 "The near-homograph operative semiotics keeps its own row (rows/operative-semiotics.json, composed 2026-12-31), whose KO composes this entity inside its ρ_homonym = disambiguates from #1541 §1 and #1535 §2; the rail links /non/operative-semiotics/. This row composes the near-homograph only as the distinction requires.",
 "Reading of the case, for the operator: the brief names the archive's relation to the field's term as disambiguation. The defining papers disambiguate operative semiotics and the name's neighbourhood from Pearson's theory (recorded as ρ_homonym = disambiguates) and, toward Pearson's theory itself, take it as their subject and add to it on its own object (the projection, the claim typing, the reception map, the corrections of the archive's own account): ρ = extends, the equal case (ontology.case.loci, ontology.rho).",
 "T gathers two neighbouring works under the name as threads; that relation reads near the proposed ρ = substitution (v0.11 draft, not adopted), recorded in ontology.rho_homonym.note and set as no ρ of this row. The archive's collision graph (#1541 §4) types Ormerod by name; Bouissac's paper is not typed there by name, and the KO composes it by its own source (F43).",
 "Capture-record finding (report only; not fixed): the new observation's analysis calls itself 'a longitudinal observation of the seated address (2026-08-23 Bing, 2026-08-30 AI Overview)' and omits the entry's observation of 2026-09-28 (OBS-5cc99fc165dd), which is the latest prior state at the address and the one with which T diverges most (the distinction and Pearson's name composed then, absent now).",
 "Capture-record finding (report only): the new observation's per_note reads 'author and archive named where present'; T names no author for the theory the name belongs to (Pearson's upload given as 'the Theory of Operational Semiotics document on Academia.edu'), while naming Bouissac and Ormerod.",
 "Capture-record finding (report only): the entry operational-semiotics-aio-20260830 reads the composition as 'assembled from Toronto, Wiley, De Gruyter, Academia.edu and PhilArchive'; its transcript's cards are De Gruyter Brill, Academia.edu, Wiley Online Library, University of Toronto, ScienceDirect.com and a YouTube video, with no PhilArchive card (PhilArchive stands among the cards of operational-semiotica-aio-20260830 and operational-semiptica-aio-20260830, the same session), and ScienceDirect, a card, is not named in the reading.",
 "Capture-record finding (report only): the entry operational-semiotics-bing-copilot-20260823 records cites 2 and cite_list null; its transcript holds one source card (medium.com) and one organic result, and its d names two cited sources (the Medium post and alexanarch.org/papers/AXN-030E.pdf) that the paste does not show as cards; #1676 records the same entry as declaring 2 and holding 1.",
 "Field note (report only): the archive's own surfaces that the 28 September epoch cited still give the theory as Pearson's of 1982–1998 (B10 §0.1, the site's page of #1535; B12, the record of #801), after #1541 §1 withdrew the closing date and #1542 §1 recorded the 2008 and 2015 statements; that epoch composed the dating. The 1998 volume's publisher is given as the Philosophy Documentation Center by #1541 §1 and as Peter Lang by Pearson's 2015 chapter (B9); #1535's JSON-LD gives 'Peter Lang, 140-58'.",
 "Unreachable, recorded and not retried: B1 (Wiley, HTTP 403 at the DOI), B2 (Academia.edu, HTTP 403 at the uploader's profile; the document's URL not found), B3 (ResearchGate, HTTP 403 at its publication search), B4 (Wikipedia 'Semiotics', HTTP 429), B6 (Wikidata, HTTP 429 for both searches), B7 (the DOI at pdcnet.org, HTTP 403). The Springer chapter body (B9) is paywalled and outside the commons; its landing page was read. The fetch record keys B10-wiley-ormerod-2023, B11-wikipedia-semiotics and B12-researchgate-bouissac-search belong to sources B1, B4 and B3 (the keys were named before the pools were renumbered).",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole (lines 83–316) and the opening of Appendix A; the rest of the appendices not read"},
 {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
 {"what": "nearest row", "file": "rows/operative-semiotics.json with its intake scripts (claims.py, compose.py, frame.py, build_row.py, vlib.py, fetch.py)", "read": "the row's structure, status, ontology, homonyms, negative; the scripts whole"},
 {"what": "rows for shape", "file": "rows/spxi.json (negative exhibit)", "read": "negative"},
 {"dep": 801, "file": "data/texts/AXN-030F-text.md", "read": "whole"}, {"dep": 1541, "file": "data/texts/AXN-063E-text.md", "read": "whole"},
 {"dep": 1535, "file": "data/texts/AXN-0635-text.md", "read": "whole"}, {"dep": 1542, "file": "data/texts/AXN-0640-text.md", "read": "whole (record and attached map)"},
 {"dep": 799, "file": "data/texts/AXN-030D-text.md", "read": "whole"}, {"dep": 1549, "file": "data/texts/AXN-064A-text.md", "read": "whole"},
 {"what": "the other admitted deposits", "file": "#172, #174, #798, #1611, #1617, #1633", "read": "at their candidate sentences and paragraphs"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "the six observations whose q names the entity: transcript, reading, analysis, findings, d, per_note"},
 {"what": "the v1 rows", "file": "datasets/negative-of-the-negative/rows.json (keys operational-semiotics, operative-semiotics)", "read": "whole"},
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
 "5.10 opening run": {"rule": "§5.10 (equal case): KO_B's sentences as the KO's opening run in their order", "breach": opening_run, "surviving": len(surv)},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "every move of N answered by a KO sentence and a compression line", "breach": bool(n_breach), "unanswered": n_breach},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cand['D'])} D sentences in {READING['counts']['D_deposits']} deposits; {len(admitted)} deposits admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit; the defining papers read whole, the other admitted deposits at their candidate sentences and paragraphs"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{h_absent} term-absent hop candidates read at title and citation edge only; none admitted"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: equal case, ρ = extends (with ρ = disambiguates for the near-homograph, operative semiotics, and the name's neighbourhood), read from #1541, #1535, #1542, #801, #1549; "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at related addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: T's chips' sources, all refused, standing by their ranked snippets), B_R ({len(pools['B_R'])}: Wikipedia's absence, Wikidata refused, the publisher refused, the SSA obituary, the 2015 chapter page, and the earlier epoch's three archive cards) and B_O ({len(B_O)} ranked results, none the archive's); a corrective exhibit (Bing Copilot, 2026-08-23); "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts and the card snippet; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§3.1(a): B_R's origins do not name the cards of an earlier epoch at the address; carried here in B_R as 'earlier_epoch_card' (B10–B12), never as evidence of what T had: a declared extension, for the operator's ruling",
                         "§1.2a (v0.11 draft): ρ = substitution, proposed, read at this address's earlier epoch (ontology.rho_homonym.note)",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)"]
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if c['dep']!='capture-registry')}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "case_loci": len(row["ontology"]["case"]["loci"]) + len(row["ontology"]["rho_homonym"]["loci"]),
       "T_claims_in_transcript": f"{len(T_CLAIMS)-len(t_fail)}/{len(T_CLAIMS)}", "N_spans_in_transcript": f"{len(N_MOVES) - sum(1 for f in fails if f[0]=='N span')}/{len(N_MOVES)}",
       "archive_offsets_missing": off_missing, "field_offsets_missing": [k for k, c in field_claims.items() if any(o is None for o in c["offsets"]["chars"])],
       "fails": fails, "t_fail": t_fail, "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing,
       "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "translation_unknown_archive_ids": tr_unknown, "reversibility": revers_ok, "prose_flags": prose_flags,
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "measure": row["measure"]["v0.10"], "opening_run_breach": opening_run, "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T), "corrective_unanswered": n_breach,
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(B_O)}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
