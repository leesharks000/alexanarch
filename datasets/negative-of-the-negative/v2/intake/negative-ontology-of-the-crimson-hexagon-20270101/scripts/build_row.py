"""Build the /non row negative-ontology-of-the-crimson-hexagon (2027-01-01) from claims.py, compose.py and frame.py:
T's files, the two ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its
saved text. Adapted from intake/operative-semiotics-20261231/scripts/build_row.py (itself from longinus-on-the-sublime).
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "negative-ontology-of-the-crimson-hexagon"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INR = IN
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
SPEC = "EA-NEGONT-02 v0.10, #1726"
COMPOSER = "Claude (Opus 5.5), subagent, 2027-01-01"
cap_url = lambda s: f"https://www.alexanarch.org/captures/{s}/"
rec_url = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
fails = []
def sha(b): return hashlib.sha256(b).hexdigest()
WRE = r"[A-Za-z0-9'’-]+"
def wc(t): return len(re.findall(WRE, t))

eE = entry(SLUG_ENTRY); eT = entry(SLUG_T)
cap_slugs = sorted({c[1] for c in CAP})
def cap_url_of(slug):
    e = entry(slug)
    return e.get("cite") or cap_url(slug)

# ---------------- T: the registry's transcript string, byte for byte; the raw paste ----------
T_STR = eT["transcript"]
t_bytes = T_STR.encode("utf-8")
(INTAKE / f"T1-{SLUG_T}.txt").write_bytes(t_bytes)
raw = (ROOT / RAW_T).read_bytes()
(INTAKE / f"T1-raw-{SLUG_T}.txt").write_bytes(raw)
raw_s = raw.decode("utf-8")
t_sha = sha(t_bytes)
T_body = T_STR.split("]\n\n", 1)[1].split("[source card]", 1)[0]
t_words = wc(T_body)
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
card_rail = [{"n": c["n"], "site": c["site"], "title": c["title"], "snip": c["snip"], "rel": c.get("rel"), "B": f"B{c['n']}"} for c in eT["cite_list"]]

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
    if not fids and origin == "card":
        tried.append({"url": None, "result": NOT_FOUND})
    n = int(sid[1:])
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "title_only": title_only, "url": (FR[fids[0]]["url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "as": f"card {n} of 9"}] if pool == "B_D" else []),
           "names_operator": ("yes (Lee Sharks)" if sid in ("B1", "B2", "B9", "B12") else ("no" if sid in ("B3", "B4", "B7", "B10", "B13") else "unread (snippet only)")),
           "names_archive": ("yes" if sid in ("B1", "B2", "B4", "B9", "B12", "B13") else ("no" if sid in ("B3", "B7", "B10") else "unread (snippet only)"))}
    if sid == "B10":
        ent["fetched"]["tried"][0]["result"] = "HTTP 404: no article 'Negative ontology' (recorded as the article's absence, §3.1(a))"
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
    if S[5] and S[5][-1].endswith("-card-paste.txt") and len(S[5]) == 1:
        field_claims[fid]["marks"] = ["snippet only: the card as pasted stands as the source's only text (§3.1(a))"]
field_claims["F16"]["marks"] = ["the Man of the Book's compendium: a book the story sets apart from the Crimson Hexagon (F9); T gives it to the Crimson Hexagon (T1-7)"]
field_claims["F13"]["marks"] = ["snippet only; truncated by the card ('indep...'); composed at the snippet's grain"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": []}
FIELD_LEDGER = {
 "row": ROW, "address": "negative ontology of the crimson hexagon", "addresses": ["negative ontology of the crimson hexagon"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts or, where a card's page was not found, from the card as pasted (whitespace-normalised for the check)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's nine cards (B1–B9; T's body names no other source). Five were read at their pages (B2, B3, B4, B7, B9); four were not found by title and site (B1, B5, B6, B8) and stand by their snippets as pasted. B_R: Wikipedia's absence and its search (B10), Wikidata unreachable (B11), and the entity's own pages, the dataset card of leesharks/negative-of-the-negative (B12) and NonWiki's status page (B13). B_O: empty, the raw paste recording no ordinary results. " + B_O_NOTE,
 "lineage_note": "Lineages (§3.6): what it is; its standing as a model; the negative of the negative; negative bleed; its revisions; its registered tests; negative ontology, the philosophical sense; the crimson hexagon in Borges's story (B7 and B8 one lineage, the story; B3 a reading of it); the archive, as the cards present it; the reference works.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools,
 "pool_ranked": B_O, "pool_ranked_note": B_O_NOTE}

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
                 "quote_check": "within the entry's reading, analysis, findings, d and per_note as loaded (whitespace-normalised)"})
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
pb_ids = set(P_B["lede"][1]) | {c for (_, _, it) in P_B["sections"] for (_, _, cl) in it for c in cl}
pb_missing = sorted(set(field_claims) - pb_ids)
TITLE = "Negative ontology of the Crimson Hexagon"
def mkP(p, extra):
    return {"title": TITLE, **extra, "lede": {"text": "The negative ontology of the Crimson Hexagon " + p["lede"][0], "claims": p["lede"][1]},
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
T_COMPOSED = ["F14", "F15", "F7", "F16", "F1", "F19", "F12", "F13"]
T_NOTE = {
 "F14": "'a seemingly infinite labyrinth of hexagonal rooms containing all possible combinations of letters' (T1-6), at the story's grain",
 "F15": "'rumored to hold smaller, all-powerful, magical books' (T1-7); 'used by zealots to justify destruction' (T1-8): the Purifiers' quest at a coarse grain; 'illustrated' dropped",
 "F7": "the room as the zealots' goal (T1-8), at the reading's grain",
 "F16": "merged: 'a perfect compendium or justification for existence' (T1-7) gives the Crimson Hexagon the book of the Man of the Book and the Vindications, which the story and its reading set apart from the room (F16, F9)",
 "F1": "the byline composed at a coarse grain, 'curated by figures like Lee Sharks' (T1-3), the essay's title unnamed; its title's word 'Lies' composed as the registry's purpose (T1-3, T1-12), which the essay does not state of the registry (#1643 Part Two: the registry records answers)",
 "F19": "substituted reading: the card's 'bleed read' composed as 'shadow spaces,' 'bleed reads,' and empty gaps left behind by computational exhaustion (T1-4), an ontology of absence in place of the trace of entry (CAP-1-03)",
 "F12": "the general sense of negative ontology composed without its source at the coarse grain of common knowledge ('a lack', T1-9); Žižek unnamed",
 "F13": "the general sense composed at the coarse grain ('An Impossible Object', 'structured void', T1-8); the hypothesis unnamed"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; a merged or inverted statement is composed and typed (§6.2); B_R claims never count against T (§0.3)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "'modern adversarial data philosophy regarding Artificial Intelligence' (T1-1): in no source of B; the archive files it under 'Your preservation is a weapon' (#1722 §12, D1722-01, D1722-02)",
   "'a metadata environment and \"Capture Registry\" that tracks where Large Language Models \"lie\" or hallucinate' (T1-3): no card states it; B1's title carries the word; the registry's own account is the record of answers against those who know the works (#1643 Part Two)",
   "'The Crimson Hexagon functions as a \"structured void.\"' and the negative ontology of the room (T1-8, T1-9): no card holds a negative ontology of Borges's room (ρ_homonym_2 = substitution)",
   "'The \"Not-Yet\" or \"Non-Becoming\"' and 'physical, structural realities' (T1-5): in no source of B",
   "the table (T1-10 to T1-12): a two-column comparison in no source of B"],
 "markers": "T has nine cards on its rail (the registry's cite_list; the raw paste after the answer) and no inline chips; the body names no source"}

# ---------------- the corrective exhibit N (§4.11) ----------------
eN = entry(SLUG_N)
N_STR = eN["transcript"]
n_bytes = N_STR.encode("utf-8")
(INTAKE / f"N-{SLUG_N}.txt").write_bytes(n_bytes)
n_fail = [nid for (nid, span, _, _) in N_QUOTES if not found(span, N_STR)]
def ko_of(cl): return sorted({s["n"] for s in ko if set(s["claims"]) & set(cl)})
def p_of(cl):
    out = []
    if set(P["lede"][1]) & set(cl): out.append("lede")
    for (_, h, items) in P["sections"]:
        for (l, t, c) in items:
            if set(c) & set(cl): out.append(f"{h} · {l}")
    return out
corrections = []
for (nid, span, ty, ans) in N_QUOTES:
    ks, ps = ko_of(ans), p_of(ans)
    corrections.append({"id": nid, "span": span, "type": ty, "answered_by": ans, "KO_sentences": ks, "P_items": ps,
                        "check": "answered" if ks and ps else "breach: unanswered"})
negative = {"exhibit": {"slug": SLUG_N, "surface": "Google AI Overview", "address": "negative ontology alexanarch", "date": "2026-09-22", "auth": "signed out (incognito not recorded)",
                        "obs_id": eN.get("obs_id"), "addr_id": eN.get("addr_id"), "axn": eN.get("axn"), "record": cap_url_of(SLUG_N),
                        "transcript": {"path": INR + f"N-{SLUG_N}.txt", "sha256": sha(n_bytes), "sha256_of": "the registry's transcript string, UTF-8"},
                        "role": "N, the corrective exhibit (§4.11): a seated composition at another address (the entity named) that states the entity in a way the entry exists to correct. Outside B; not aligned in §6.",
                        "basis": "§4.11 as written ('Where a seated composition at another address or surface states the entity in a way the entry exists to correct, it enters as a second exhibit beside T'); no operator ruling was sought for this row, and the entry is the composer's reading of the section"},
            "decision": "corrective exhibit entered (§4.11)",
            "corrections": corrections,
            "corrective_check": {"rule": "§4.11 (3): every move answered by a KO sentence and a compression line; a gap is a breach", "ok": all(c["check"] == "answered" for c in corrections),
                                 "note": "the archive's claims answer at their own grade (§4.4); the correction raises no force"},
            "check": {"rule": "corrective check (§4.11 (3)): every move of N is answered by at least one knowledge-object sentence and one compression line that carry the archive claims that answer it; a gap is a breach, recorded (laws record and do not prevent)",
                      "answered": sum(1 for c in corrections if c["check"] == "answered"), "of": len(corrections)}}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin in ("what it is", "what the scope does"):
        return "rival claim: T's 'architecture of absence' (T1-4, T1-5) and N's data structures 'defined by what they exclude' (N1): the negative ontology composed as the archive's practice"
    if lin == "negative bleed":
        return "qualified claim: F19 (B9, the trace of entry) and T1-4 ('bleed reads' as empty gaps)"
    if lin == "the name":
        return "qualified claim: F12, F13 (negative ontology in the philosophical sense) and the Borges column of T (T1-8, T1-9)"
    if lin in ("its reception",):
        return "missing distinction: T composes the entity and records nothing of its own address"
    if lin == "its standing as a model":
        return "qualified claim: F29 (the card's 'None of the three is established')"
    if any(field_claims[f]["lineage"] == lin for f in field_claims):
        return "none (the field's own pages, B9, B12, B13, state the archive's sense; one lineage with them)"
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
                   "resolver": f"a later capture at 'negative ontology of the crimson hexagon' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
for cr in corrections:
    kernel.append({"K": f"K-{cr['id']}", "claim": ", ".join(f"`{x}`" for x in cr["answered_by"]), "source": "the corrective exhibit (§4.11 (4))", "M_src": "as ledgered",
                   "sense": "the correction", "qualifiers carried": "—", "f (source's own falsifiers)": "— (watch condition)",
                   "contrast": f"N's claim: '{cr['span'][:160]}'",
                   "resolver": f"a later observation at 'negative ontology alexanarch' ({eN.get('addr_id')}) in the Capture Registry (§8.3, E rows)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 266: (["R"], "PROVENANCE NODE: BORGES & THE CRIMSON HEXAGON (hop, term-absent): the name's provenance, Borges's room as 'the room that should exist but never does' and the archive's Crimson Hexagon as its operational referent (R: the namesake related to the archive)"),
 1611: (["D", "R", "O"], "EA-NEGONT-01 v0.13, the defining paper, read whole: the object, the scope's shape, the three levels, reification, functions, prior, type foreclosure, possibility space and privation, awareness, the cost in the phenomenon, negative bleed, R1–R4, the dollar toys, the inverse projection, the scenarios, the owed controls"),
 1612: (["D"], "What Enters Composition Through the Cards (hop, #1611 named in its text): the asymmetry held across the carded record; the movements explained without a partition (revises)"),
 1613: (["D", "R"], "What Not Reading Did to Its Own Ontology (the Mirror): the topology conjecture false; the non-updating price relocated; the dataset's predicted reception; the gate-reception test; negative bleed as the trace of entry; nothing about intent"),
 1634: (["D"], "Ontological Economy §10: negative bleed generalized as the outward redistribution of one entity's lost relations"),
 1643: (["D", "R"], "AI Fucking Lies (card 1's work): the registry's account of itself (R); the capture at 'negative ontology alexanarch' under 'The author left off' and 'The kind of thing changed' (D)"),
 1684: (["D"], "the Prediction Index: the controls and runs the scope model still owes"),
 1701: (["D"], "the leesharks datasets on Hugging Face: 'A concept-keyed intervention becomes an entity-keyed counter-composition' (revises)"),
 1703: (["D"], "SPXI-gnΩsis MPAI: the name distinct from Hegel's negation of the negation"),
 1704: (["D"], "What Is a /non Article?: the negative as the answer's absence; the name the archive's own, distinct from Hegel's"),
 1722: (["D"], "AI Calls You Fake v1.1 §12: T cited under 'Your preservation is a weapon'"),
 1726: (["D", "R", "O"], "EA-NEGONT-02 v0.10, the current procedure, read whole at §0–§11 and its appendices: v2 generates; the negative of the negative as the composition's act; the transcript an observation; the v0.7 measure; erasure rows, this entity seeded; the law of the suppressed witness"),
 1741: (["D", "O"], "Secondary Source §9.4: the scope's shape read at the Muratorian fragment (O-direct: the archive's category applied beyond its own claims)"),
}
instances = {
 1664: (1726, "EA-NEGONT-02 v0.6, superseded in series by #1726"), 1665: (1726, "v0.7, superseded in series"),
 1671: (1726, "v0.8, superseded in series"), 1690: (1726, "v0.9, superseded in series"),
 1627: (1613, "Can the Ontology Be Wrong and Find Out?, the transport object of #1613; cites #1611 as the deeper technical source"),
 1745: (1611, "The Cost of the Cone §1.2 restates #1611 §§1c–1e, 4b–4d"),
 1721: (1722, "AI Calls You Fake v1.0, superseded by #1722"),
 1887: (1634, "Engineered Erasure restates #1634 §10"), 1889: (1634, "Engineered Erasure, a version"), 1895: (1634, "Engineered Erasure, a version"),
 1680: (1701, "The Living Academy v0.2: the negative of the negative listed as a function"), 1678: (1701, "The Living Academy v0.1"),
 1719: (1704, "Meta-Aggregators: a /non article investigates the difference (restates #1704)"),
 1705: (1726, "From Ranking to Individuation cites #1690 §0"), 1727: (1726, "the Sophistry Measure joins the procedure"),
 1723: (1704, "The Layer Is a Party v1.0 names NonWiki"), 1724: (1704, "The Layer Is a Party v1.1 names NonWiki"),
 1696: (1703, "Opening the Encyclopedia v1.0: every opening's /non row"), 1697: (1703, "Opening the Encyclopedia v1.1"),
 1666: (1726, "The Margin of Flattening uses /non as an instrument"), 1695: (1726, "SOFDI charter §9.4 describes v0.9"),
}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"negative ontological (claim|assertion)", s, re.I):
        return "read: absence-as-nonexistence (ABN, #1527, #1530), the archive's metric for a retrieval failure converted into a claim of nonexistence about a node; a neighbouring sense of the phrase, no claim on the entity (recorded under homonyms)"
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|related_ids|^---|https?://", s):
        return "read: a registry, table, keyword, reference or link line; a bare mention with no claim on the entity"
    if re.search(r"/non\b|NonWiki", s):
        return "read: names /non or NonWiki as a surface or an instrument; the lineage carried by #1704 and #1726"
    return "read: a bare mention (a title, a series line, a list or a passing reference); no claim on the entity of the stratum's kind"
verdicts = []
for dep, (strata, reason) in sorted(admitted.items()):
    verdicts.append({"dep": dep, "strata": strata, "reason": reason, "claims": [c["id"] for c in arch if c["dep"] == dep],
                     "candidates": [x["cand_id"] for k in "DROH" for x in cand[k] if x["dep"] == dep],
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
    hop_rej.append({"cand": x["cand_id"], "dep": d, "direction": x["direction"], "via": x["via_admitted"],
                    "verdict": ("rejected: also a string candidate, read under D/R/O" if in_dro else
                                "rejected: term-absent, read at title and citation edge; it bears on the admitted deposits' other subjects (model collapse, operative semiotics, the Sappho and SE 34 lines, the semantic economy, SPXI, the Capture Registry, the classifier-foreclosure family, the specifications' worked rows) and says nothing of the entity")})
READING = {
 "row": ROW,
 "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R; {len(cand['O'])} O-direct; no O-class); #1611 read whole and #1726 read whole at §0–§11 with its appendices; one citation hop forward and back from the eleven deposits admitted by string ({len(cand['H'])} candidates), of which #1612 and #266 were admitted by reading",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity (its names: negative ontology, negative (ontological) representation, entity-scoped representation, the negative of the negative, EA-NEGONT-01/02, negative bleed) and says something of it; R where it relates the entity or its name to an archive object (the registry, the namesake room); O-direct where the archive applies the scope as its own category to another entity (#1741). No O-class (config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(d for d in admitted if d not in (266, 1612)), "candidates": len(cand["H"]), "admitted": [266, 1612], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The entity's names appear in 47 deposits. The five versions of EA-NEGONT-02 (#1664, #1665, #1671, #1690, #1726) carry most sentences; the later are read through #1726, the earlier kept as instances of one lineage (S4).",
   "'Negative bleed', coined at #1611 §1g, travels: #1613 rereads it as the trace of entry, #1634 §10 generalizes it, and #1887/#1889/#1895 restate #1634.",
   "'Negative ontological claim' in ABN (#1527, #1530, August 2026) is an earlier and separate sense in the archive's instrument vocabulary: a retrieval failure converted into a claim of nonexistence.",
   "#1612, which restates the entity's asymmetry across the carded record, is term-absent in its own text for the aliases and reached only by the hop; #266, the name's provenance node, likewise."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 and CAP-3 (the 'meaning' and 'essay' counterparts), CAP-4 (N, 'negative ontology alexanarch'), CAP-5 (the Hugging Face datasets path, AI Mode), CAP-6 (ChatGPT on #1611), CAP-7 ('nonwiki')"},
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
for L in row["ontology"]["rho_homonym_2"]["loci"]:
    if L["dep"] == "capture-registry":
        if not found(L["quote"], entry_text(L["locus"].split(",")[0])): fails.append(("rho2-locus", L["locus"]))
    elif not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("rho2-locus", L["dep"], L["locus"]))
def L_text(S_): return " ".join(s["text"] for s in S_)
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": len(card_rail),
       "words_note": f"{t_words} words in the answer body with its table and closer (regex {WRE}; the bracketed header and the card lines excluded); nine cards on the rail; no inline chips",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "negative ontology of the crimson hexagon", "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2026-10-04", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T},
                        "words": t_words, "cards": len(card_rail), "chips": [], "source_panel": "the nine cards after the answer", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": TITLE,
        "genre": "knowledge object, archive case (ρ = revises; the homonyms inside ρ = disambiguates and, for the composition's own object at the name, ρ = substitution), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5); sources named in the prose only where who holds the claim is part of what is said",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE1.md; not frozen", "sentences": ko,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "archive ontology (§4.7): E_A's dependency order as the defining papers give it — what it is, the archive it represents, its standing as a model, what the scope does, the cost, negative bleed, the negative of the negative, its revisions, the name and its other senses, the reference works, its reception, its registered tests"},
          {"act": "holding the entity's statements across dates (ρ = revises)", "sentences": [31, 32, 33], "claims": ["D1612-01", "D1612-02", "D1613-01", "D1613-02", "D1701-01", "D1726-01"], "note": "the notebook as deposited, then its narrowing and its turn to v2, each with its date"},
          {"act": "the homonyms composed in their own terms", "sentences": [37, 38, 39, 40, 41, 42], "claims": ["F12", "F13", "F14", "F15", "F16", "F17", "D1703-01", "D266-01"], "note": "ρ_homonym = disambiguates for the philosophical sense and Hegel's name; the namesake room composed as its sources give it, with its own row"},
          {"act": "compatible claims (negative bleed)", "sentences": [22, 23, 24, 25], "claims": ["D1611-22", "D1634-01", "D1613-05", "F19"], "note": "the notebook's bleed, its generalization and its rereading: three statements of one lineage, none withdrawn"},
          {"act": "the registry's reading carried at its grade", "sentences": [47, 48], "claims": ["CAP-1-04", "CAP-1-05", "CAP-1-06"], "note": "the registry's readings and the operator's strategy, as the registry records them"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F16": "merged in T (T1-7)", "F19": "substituted in T (T1-4)", "D1611-02": "hypothesis (one generative model)", "D1611-33": "falsification conditions", "F31": "superseded as the whole by v2 (D1726-01)"},
                 "conflicts": [], "cuts": []},
        "governing_question": "what the negative ontology of the Crimson Hexagon is as its defining papers and its own surfaces hold it, at what grade, how it has been restated, what the name's other senses are, and how it has been composed at its own address; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the archive's ontology; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": TITLE, "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L_A(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in the archive's ontology (ρ = revises; the homonyms inside ρ = disambiguates and ρ = substitution): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried and translated."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: a dataset premise about the composition layer's representation of the archive, as the archive's own pages state it, beside the name's other senses"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url')} {t.get('result')}" for t in s["fetched"]["tried"]))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["negative"] = negative
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 4 October 2026; nine cards; B_D = the nine cards, five read at their pages and four by snippet): composed at the cards' grain: the Library and the Purifiers' quest (F14, F15, F7), Lee Sharks at a coarse grain (F1), and the general sense of negative ontology without its sources (F12, F13). "
             "Merged: the Man of the Book's 'perfect compendium' given to the Crimson Hexagon (T1-7), the distinction the story and its reading draw (F16, F9) dropped. "
             "Substituted reading: the spam-technicians card's 'bleed read', the trace of entry (F19), composed as 'shadow spaces,' 'bleed reads,' and empty gaps, an architecture of absence (T1-4; CAP-1-03). "
             "Available, not composed: the interface's Crimson Hexagon as 'a poem that takes place in the summarizer' and the archive's network (F10, F11); the visual schemas and the blog image corpus with its editor (F2–F5); the reading's question and the room as an utter exception (F6, F8); the catalogue of catalogues (F17); the spam-technicians claims, the thesis, the criterion, the dataset-not-read prediction and the falsified claim (F20–F24); Žižek and the anti-ontology hypothesis by name (F12, F13). "
             "Only in the transcript: 'modern adversarial data philosophy'; the registry as a tracker of where models 'lie' or hallucinate; 'structured void' and the room's negative ontology; 'Not-Yet' or 'Non-Becoming'; the comparison table. "
             "Content replaced by use: the closing offers (T1-13)."),
 "T_vs_LB_reading": "Read against its own cards, the composition takes the Borges cards at the story's grain and merges the room with the book it is set against; it takes the archive's cards for a name and a purpose their pages do not state, and it turns the one card that carries a claim of the entity, negative bleed read as the trace of entry, into an ontology of absence. The entity the address names, the representation #1611 models, is in none of the cards' words and in none of the composition's.",
 "LB_vs_LBA": "Admission adds, in the archive's ontology: the entity itself, the representation #1611 models, with its shape, its reification of claims and functions, its place among the shapes of negation, its prior, its type foreclosure, its privation and its awareness latency (#1611 §0–§1e); its standing as one generative model at three levels, with four model classes and the motive unneeded (#1611 §0, §2, §5; #1613 §8a); the cost in the phenomenon and the dollar toys (#1611 §1f, §5); negative bleed and its later readings (#1611 §1g; #1634 §10; #1613 §11); the negative of the negative in both versions (#1611 §6; #1701; #1704; #1726 §0.1, §0.9, §0.10); its restatements at dated loci (#1612 §3; #1613 §3, §5; #1726 §0.7, §1.3); the name's distinction from Hegel and its provenance node (#1703; #1704; #266); its reception at the address, at the two refinements and at the tied address of 22 September (CAP-1 to CAP-4; #1643; #1722); and its registered tests and owed controls (#1611 §8; #1613 §6–§7; #1684; CAP-5).",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["available, not composed (F2–F6, F8–F11, F17, F20–F24)", "merged (F16 with F15; the distinction F9 dropped)", "substituted reading (F19 as T1-4)", "composed without attribution at the coarse grain of common knowledge (F12, F13), recorded", "only in the transcript, in no source of B (T1-1, T1-3, T1-5, T1-8, T1-9, the table)", "content replaced by use (T1-13)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit; the entity's own pages B12 and B13)", "ranked, not composed: unreadable (B_O empty: the paste records no ordinary results)"]},
 "ranked_not_composed": [],
 "shape": "In #308's vocabulary: C_norm at the frame, the entity composed as the norm's general sense of negative ontology and the norm's literary object; R_rel in the split, two contexts set side by side with the address's own entity in neither. Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B9; B10–B13 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O is empty (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "E, as the field holds it in part: the archive's own dataset pages state the premise and the reading of bleed (B9, B12, B13); the rest of the field is the name's other senses (the philosophical negative ontology, B5, B6; Borges's room, B3, B7, B8) and the archive's surfaces (B1, B2, B4); Wikipedia holds no article (B10)",
    "definition": "On the field's sources, the negative ontology of the Crimson Hexagon is a dataset premise: that the composition layer holds a negative ontological representation of the Crimson Hexagonal Archive under which the archive's claims compose at full depth when the entity is named in the address and not at all when it is not; none of the premise's three assumptions is established (B12). Its inverse is a concept-keyed dataset of edges, an intervention with a pre-registered observable that generates nothing (B12), continued in a second version composing each entity three ways at NonWiki (B12, B13); a companion dataset reads negative bleed on the ontology as the trace of entry and predicts that the dataset will be typed by its nearest existing type and not read (B9). Beside it the field holds negative ontology in the philosophical sense (Žižek; the anti-ontology hypothesis, B5, B6) and the crimson hexagon of Borges's story (B3, B7, B8).",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "The representation of the Crimson Hexagonal Archive that EA-NEGONT-01 models (#1611, 14 September 2026): an entity whose claims compose at full depth when the entity is named in the address and not at all when it is not, every claim reified into a statement about the entity and the functions into descriptions of functions, a negative representation at the level of the ontology and a fourth shape of negation, scope (#1611 §0–§1a); held as one generative model of an observed asymmetry at three levels, with R2 and R3 not separated and the motive unneeded (#1611 §0, §2, §5); priced in the phenomenon and carrying negative bleed as a co-occurrence whose cause is model-implied (#1611 §1f, §1g); inverted by the negative of the negative, a concept-keyed dataset that generates nothing (#1611 §6), restated in place (#1612 §3; #1613 §3, §5, §11; #1634 §10) and turned into an entity-keyed counter-composition that generates (#1701; #1726 §0.1, §0.9); its name the archive's own, distinct from Hegel's (#1703, #1704), its crimson hexagon the archive named for Borges's room (#266); owed two controls (#1611 §8; #1684) and a gate-reception test (#1613 §7)",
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
            "note": "the archive case composes in E_A's order; the closing senses, the reception and the registered tests, are the archive's records by nature"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": pools["B_D"], "body_named": [], "own_pages": ["B11", "B12", "B13"], "wikipedia": ["B10"], "census_third_party": [],
 "unreachable": ["B11"], "title_only": [], "snippet_only": ["B1", "B5", "B6", "B8"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "no article: https://en.wikipedia.org/wiki/Negative_ontology returned HTTP 404 (2027-01-01); Special:Search for \"negative ontology of the crimson hexagon\" (main namespace, full text) returned 'There were no results matching the query.'; the search for \"negative ontology\" was refused (HTTP 429), recorded and not retried (B10, in B_R)",
 "own_pages_note": "the entity's own pages are the dataset card of leesharks/negative-of-the-negative (B12) and NonWiki's status page (B13), in B_R and not surfaced by T; the spam-technicians page (B9), the archive's, is a card of T and carried once, in B_D; Wikidata's search refused (B11)",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on", "note": B_O_NOTE, "results": []}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2026-10-04: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}) saved beside it. Surface and auth as the entry records them (surface by the operator's default of 2026-10-01; auth by the operator's attestation, 01:11 EDT).",
 "T chosen by the brief's rule: every Capture Registry entry and nested observation whose q or slug names the entity or its addresses was read (regex negative|negont|/non|nonwiki|non article over q and slug, entries and observations): 16 observations. The entity's own address has one observation, the bare composition of 4 October 2026, which is T. Counterparts the same day: 'Negative ontology of the crimson hexagon meaning' and '... essay' (Google's People Also Search For refinements; CAP-2, CAP-3). Earlier and other addresses: 'negative ontology alexanarch' (2026-09-22, the entity named; N, CAP-4); the dataset's own addresses, 'leesharks hugging face datasets -> spam-technicians -> negative-of-the-negative' (AI Mode, 2026-09-17; CAP-5) and 'leesharks huggingface negative of the negative' (2026-09-22); ChatGPT on #1611 (2026-10-12; CAP-6); the v2 surface at 'nonwiki' (2026-11-02, 2026-11-12; CAP-7), 'alexanarch:nonwiki' (2026-11-02), 'NonWiki Theophrastus' (2026-11-07), 'What is NonWiki at /non alexanarch as a body of knowledge?' (ChatGPT, 2026-12-23), and the introduction #1704 at its title (2026-10-30, two surfaces). 'Characterize the concept of the negative shape of the work ...' (EA-ES-PC-01 PC-097, 2026-12-30) names another concept (#1075's) and is not this entity's address.",
 "Borges's room keeps its own row (/non/crimson-hexagon/), composed 2026-10-18 under v0.9; this row links it and does not recompose it. The worked cases of #1611 §1f keep their rows (/non/operative-semiotics/, /non/model-collapse/).",
 "Capture-record finding (report only; not fixed): the entry's q_kind calls the address 'NEW' with the nearest seated 'negative ontology alexanarch' (2026-09-22); the field ledger agrees. The entry's cite_list snippets are shortened forms of the pasted snippets (e.g. card 4's 'H_core = ⟨D, R, M, I, O, Φ, W⟩ — ' omitted; card 9's date omitted), the paste keeps the longer text; the row quotes the paste.",
 "Capture-record finding (report only): the reading quotes the operator's words at 01:11 EDT; the KO carries the strategy as the registry's finding (CAP-1-06) and does not quote the operator.",
 "Field note (report only): the crimsonhexagonal.org page carries its card snippet in its meta description (the local repository's index.html), and the fetched body text does not; the snippet is quoted from the paste. The MMRS schemas page loads its list by script; its first schema is quoted from the card.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md", "read": "whole"},
 {"what": "the specification v0.10 (#1726), a defining paper of this row", "file": "data/texts/AXN-0B79-text.md", "read": "whole (§0–§11, Appendices A–D; the reference list not read)"},
 {"what": "the v0.11 draft amendments", "file": "rebuild/negative-of-the-negative/v011/AMENDMENTS-DRAFT.md", "read": "whole"},
 {"what": "nearest rows and scripts", "file": "rows/operative-semiotics.json and intake/operative-semiotics-20261231/scripts/*.py (whole); rows/crystalline-semiosis.json (rho_homonym, breaches); rows/spxi.json (negative); panel.json entries", "read": "as recorded"},
 {"dep": 1611, "file": "data/texts/AXN-069B-text.md", "read": "whole"},
 {"dep": 1613, "file": "data/texts/AXN-069F-text.md", "read": "§3, §5–§8a, §11 and the front matter"},
 {"dep": 1612, "file": "data/texts/AXN-069D-text.md", "read": "§1–§6"},
 {"dep": 1643, "file": "data/texts/AXN-06D1-text.md", "read": "Part Two (How we know) and the patterns citing 'negative ontology alexanarch' (§13, §16)"},
 {"dep": 266, "file": "data/texts/AXN-0044-text.md", "read": "§I (Statement of Function) and the Result"},
 {"what": "the other admitted deposits", "file": "#1634 §10; #1684 (the subject paragraph); #1701 (Innovations); #1703 (Questions); #1704 (Where /non articles begin); #1722 §12; #1741 §9.4", "read": "at their candidate sentences and paragraphs"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "the 16 observations found by the rule: reading, analysis, findings, d and transcripts; the raw paste of T"},
 {"what": "#416 and #27", "file": "data/texts/AXN-00E3-text.md, AXN-0170-text.md", "read": "at the sentences the 'meaning' counterpart re-aims (checked: present verbatim as the registry says)"},
]
row["composition"]["notes"] = "Composed by one composer from the ledgers; the transcript read only for T's claims, the alignment and the delta (§4: the KO composed from the ledger). The procedure's own entity composed like any other, from the field first (brief)."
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
 "5.10 opening run": {"rule": "§5.10 (equal case only)", "breach": False, "note": "archive case; measure recorded"},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "every move of N answered by a KO sentence and a compression line", "ok": negative["corrective_check"]["ok"], "breach": not negative["corrective_check"]["ok"]},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§1.2a", "breach": True, "record": "ρ_homonym_2 carries a value outside the four adopted (substitution), read at the composition's own object at the name (Borges's room as a negative ontology); recorded as the Secret Book of Walt and crystalline-semiosis rows record substitution, proposed for §1.2a in the v0.11 draft amendments; read by the composer, not ruled by the operator for this relation; the specification is not changed here"},
 {"rule": "§3.1(a) pool readability", "breach": True, "record": "four of nine cards (B1, B5, B6, B8) not found by title and site and carried by their pasted snippets; B2's list loads by script; Wikidata and one Wikipedia search refused (HTTP 429); their kernels are snippet kernels"},
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"{len(cand['D'])} D sentences in {READING['counts']['D_deposits']} deposits read at sentence level; thirteen deposits admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences (reasons by the reading rules in the build script, listed in reading.json); #1611 and #1726 read whole, the others at their loci"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only; two admitted (#1612, #266)"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
 {"rule": "§3.9 arms", "breach": True, "record": "A_naive and A′ not composed"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: archive case, ρ = revises, read from #1611, #1612, #1613, #1701 and #1726; the homonyms inside ρ = disambiguates (the philosophical sense of negative ontology, #1611 §1; Hegel's negation of the negation, #1703, #1704) and ρ = substitution for the composition's own object at the name (Borges's room as a negative ontology; a proposed value, recorded as a breach); "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), 13 deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at related addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: T's nine cards), B_R ({len(pools['B_R'])}: Wikipedia's absence, Wikidata unreachable, the dataset card, NonWiki) and B_O (empty: the paste records no ordinary results); a corrective exhibit (N, §4.11) at 'negative ontology alexanarch'; "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§1.3 and §1.2a: the procedure's own entity composed as an erasure row; whether a row on the specification's own object should be adjudicated by a reader other than its composer (§8.6's default)",
                         "§3.1 (v0.11): whether an erasure row seated before the ranked pool was recorded can read 'ranked, not composed' from a later paste at the same address",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)"]
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if c['dep']!='capture-registry')}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "T_claims_in_transcript": f"{len(T_CLAIMS)-len(t_fail)}/{len(T_CLAIMS)}", "N_spans_in_transcript": f"{len(N_QUOTES)-len(n_fail)}/{len(N_QUOTES)}",
       "fails": fails, "t_fail": t_fail, "n_fail": n_fail, "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing,
       "p_b_missing_field_claims": pb_missing,
       "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "reversibility": revers_ok, "prose_flags": prose_flags,
       "corrective_check": negative["corrective_check"]["ok"],
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "measure": row["measure"]["v0.10"], "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(pools["B_O"])}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
