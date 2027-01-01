"""Build the /non row speech-act-theory (2027-01-01) from claims.py, compose.py and frame.py: T's files, the two
ledgers, the traversal reading, the row, and verification.json. Every quote is checked against its saved text; every
archive quote is located in its deposit text with a character offset; the wiki layer (sections, links, images) is
checked against the sentences it decorates.
Adapted from intake/trust-cascade-through-provenance-erasure-20270101/scripts/build_row.py (itself from
operative-semiotics-20261231 and longinus-on-the-sublime-20261117).
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING, ENTITY

ROW = "speech-act-theory"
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

eT = entry(SLUG_T); eE = eT
cap_slugs = sorted({c[1] for c in CAP})
def cap_url_of(slug):
    return entry(slug).get("cite") or cap_url(slug)

# ---------------- offsets: locate each archive quote in the raw deposit text ----------------------------------
QMAP = {"‘": "'", "’": "'", "“": '"', "”": '"', "\u00a0": " ", "\u2009": " ", "\u202f": " "}
def _nmap(s):
    out, idx, prev_ws = [], [], False
    for i, ch in enumerate(s):
        if ch in "*`": continue
        ch = QMAP.get(ch, ch)
        if ch.isspace():
            if prev_ws: continue
            out.append(" "); idx.append(i); prev_ws = True
        else:
            out.append(ch); idx.append(i); prev_ws = False
    return "".join(out), idx
def offset_of(quote, raw):
    N, idx = _nmap(raw)
    res = []
    for part in parts(quote):
        q, _ = _nmap(part.strip())
        k = N.find(q.strip())
        res.append(idx[k] if k >= 0 else None)
    return res

# ---------------- T: the registry's transcript string, byte for byte; the raw paste; the ranked results ----------
T_STR = eT["transcript"]
t_bytes = T_STR.encode("utf-8")
(INTAKE / f"T1-{SLUG_T}.txt").write_bytes(t_bytes)
raw = (ROOT / RAW_T).read_bytes()
(INTAKE / f"T1-raw-{SLUG_T}.txt").write_bytes(raw)
raw_s = raw.decode("utf-8")
above = raw_s.split("Feedback", 1)[1].split("AI Overview", 1)[0].strip()
below = raw_s.split("Ask anything", 1)[1].split("More search results", 1)[0].strip()
ranked_txt = "[above the Overview]\n" + above + "\n\n[after 'Ask anything', to 'More search results']\n" + below + "\n"
(INTAKE / "O-ranked-results-20270101.txt").write_text(ranked_txt, encoding="utf-8")
t_sha = sha(t_bytes)
T_body = T_STR.split("]\n\n", 1)[1]
t_words = wc(re.sub(r"\[chip: [^\]]*\]", "", T_body))
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
for b in B_O:
    if b.get("snippet") and not found(b["snippet"], raw_s): fails.append(("B_O snippet", b["n"]))
n_chips = T_STR.count("[chip:")

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
SURF = {"B1": [{"slug": SLUG_T, "as": "chip 'Stanford Encyclopedia of Philosophy +5' (after T1-2) and body-named (T1-3); ordinary result 3"}],
        "B2": [{"slug": SLUG_T, "as": "chip 'Wikipedia' three times (+1 after 'Three Levels of an Utterance'; no count and +1 at the close) and body-named ('skim Speech act on Wikipedia', T1-12); ordinary result 1"}],
        "B3": [{"slug": SLUG_T, "as": "chip 'Indiana University Bloomington +3' (before 'Types of Speech Acts'); ordinary result 8"}],
        "B4": [{"slug": SLUG_T, "as": "chip 'Britannica +6' (before 'Key Ideas That Keep It Working'); ordinary result 5"}],
        "B5": [{"slug": SLUG_T, "as": "chip 'West Texas A&M University | WTAMU +1' (before 'Indirect speech acts'); ordinary result 7"}],
        "B6": [{"slug": SLUG_T, "as": "chip 'Study.com +1' (before 'Where it shows up'); ordinary result 4"}],
        "B7": [{"slug": SLUG_T, "as": "body-named ('What Is Speech Act Theory on ThoughtCo', T1-12); ordinary result 2"}],
        "B8": [{"slug": SLUG_T, "as": "the '+N' of the chips (+5, +1, +3, +6, +1, +1, +1), not shown"}]}
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role) in SOURCES:
    fl = {f: {"path": INR + "sources/" + f, "sha256": sha((INTAKE / "sources" / f).read_bytes())} for f in files}
    tried = []
    for fid in fids:
        r = FR[fid]
        tried.append({"id": fid, "url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"],
                      "raw_sha256": r["raw_sha256"], "bytes": r["bytes"],
                      "result": ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 else
                                 f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route")})
    if sid == "B6":
        tried.insert(0, {"id": "B6-search", "result": "the lesson's URL is not in the paste (the result shows 'https://study.com'); one web search on 2027-01-01 for the snippet's sentence did not find the lesson page; the URL requested was the lesson URL found by title, not confirmed by a listing"})
    if sid == "B8":
        tried.append({"id": "B8", "result": "the chips show one site label each with a count; the further sources are not named in the paste and cannot be fetched"})
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried}, "title_only": title_only, "url": (FR[fids[0]]["url"] if fids else None),
           "surfaced_by_T": SURF.get(sid, []),
           "names_operator": "not applicable (a received theory with no operator; the sources name its authors, Austin and Searle)" if files else "unread",
           "names_archive": ("no (a text search of the saved text finds none of Sharks, Crimson Hexagonal, alexanarch, operative semiotics)" if files and not title_only else ("no (snippet)" if files else "unread"))}
    field_sources.append(ent)
for sid in ("B1", "B2", "B3", "B5", "B9", "B10"):
    hay = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in src[sid][5])
    for s_ in ("Sharks", "Crimson Hexagonal", "alexanarch", "operative semiotics"):
        if s_.lower() in hay.lower(): fails.append(("names_archive", sid, s_))

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    hay = "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "origin": S[1], "pool": S[2], "locus": locus, "quote": q, "claim": claim, "modality": mod,
                         "kind": kind, "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok,
                         "checked_against": f"saved text of {s} under {INR}sources/ ({', '.join(S[5])}; whitespace-normalised; multi-part quotes joined by ' … ', each part checked)"}
field_claims["F34"]["marks"] = ["internally_inconsistent within the field on the work's date (§4.3): B2's see-also line gives 'How to Do Things with Words – 1955 lecture series', B2's body 'published posthumously in 1962' (F27), B9 'First issued in 1962 … based on the William James Lectures … in 1955' (F49); B10 titles the work 'How to Do Things with Words (1955)' in its lead (not ledgered). Both dates carried: 1955 the lectures, 1962 the book"]
field_claims["F37"]["marks"] = ["coarse dating: the page puts Austin's and Searle's seminal work together in the mid-1950s; Searle's Speech Acts is 1969 (F17, D432-01); carried as the source states it"]
field_claims["F41"]["marks"] = ["the page's date '(1875)' is that of an edition of the Cratylus (the dialogue is Plato's); carried as the source states it"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": [f"O{b['n']}" for b in B_O]}
FIELD_LEDGER = {
 "row": ROW, "address": "speech-act theory", "addresses": ["speech-act theory"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or lead, defined terms, headline claims, stated limits and the history each source gives; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked); an unreachable card's snippet stands as its only text.",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: the six chip sites and the two sources the body names: B1 the Stanford Encyclopedia of Philosophy, B2 Wikipedia's 'Speech act', B3 Indiana University's pragmatics page, B4 Britannica (HTTP 403; snippet), B5 West Texas A&M's course page, B6 Study.com (HTTP 403; snippet), B7 ThoughtCo (body-named; HTTP 403; snippet), B8 the unresolved '+N' sources. B_R: Wikipedia's 'How to Do Things with Words' (B9) and 'J. L. Austin' (B10), read for the book's history and the lectures' date; Wikidata unreachable (B11). B_O: the nine ordinary results on the page, recorded, never evidence; seven are B_D sources carried once there; none is the archive's.",
 "lineage_note": "Lineages (§3.6): what speech-act theory is; Austin's acts and performatives; felicity conditions; Searle's taxonomy and indirect speech acts; the theory's genealogy; critiques and the state of the theory; applications; publication history; reference works.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools,
 "pool_ranked": B_O}

# ---------------- archive ledger ----------------
arch = []; offsets_missing = []
for (aid, dep, locus, q, claim, kind, mod, strata, kern, lin) in ARCH:
    d = REGD[dep]; f = d["full_text_path"].lstrip("/")
    ok = found(strip_md(q), deposit_text(f))
    if not ok: fails.append(("archive", aid))
    rawtext = (ROOT / f).read_text(encoding="utf-8")
    offs = offset_of(q, rawtext)
    if any(o is None for o in offs): offsets_missing.append(aid)
    creator = d.get("creator") or d.get("creators")
    if isinstance(creator, list): creator = "; ".join(c if isinstance(c, str) else c.get("name", "") for c in creator)
    arch.append({"id": aid, "dep": dep, "axn": d.get("axn"), "claim": claim, "kind": kind, "modality": mod, "strata": strata,
                 "locus": locus, "quote": q, "kernel": kern, "const": False, "lineage": lin, "date": d.get("date"),
                 "title": d.get("title"), "creator": creator, "file": f, "record": {"url": rec_url(dep), "label": f"#{dep}"},
                 "offset": offs[0], "offsets": offs, "offset_rule": "character index in the raw deposit text (data/texts) of each ' … ' part, found with markdown emphasis (*, `) skipped, curly quotes folded and whitespace runs collapsed",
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
ko = [{"n": i + 1, "para": s, "sense": SENSES[s][0], "heading": SENSES[s][0], "text": t, "claims": cl,
       **({"links": [{"text": a, "href": h, "title": ti} for (a, h, ti) in lk]} if lk else {})} for i, (s, t, cl, lk) in enumerate(KO)]
ko_sections = [{"para": i, "head": h, "form": f, "sentences": [x["n"] for x in ko if x["para"] == i]} for i, (h, f) in enumerate(SENSES)]
link_fails = []; link_seen = collections.Counter()
for x in ko:
    for L in x.get("links", []):
        link_seen[L["text"]] += 1
        if L["text"] not in x["text"]: link_fails.append((x["n"], L["text"]))
link_dupes = sorted(k for k, v in link_seen.items() if v > 1)
n_links = sum(len(x.get("links", [])) for x in ko)
img_fails = [im["src"] for im in IMAGES if not (im["src"].startswith("https://upload.wikimedia.org/") and im["page"].startswith("https://commons.wikimedia.org/wiki/File:") and im.get("license") and im.get("author"))]
kob = [{"n": i + 1, "para": s, "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO_B)]
ko_c = [c for s in ko for c in s["claims"]]
unknown = sorted((set(ko_c) | {c for s in kob for c in s["claims"]}) - ids)
not_in_ko = sorted(ids - set(ko_c))
kob_not_field = sorted({c for s in kob for c in s["claims"]} - set(field_claims))
fields_not_in_kob = sorted(set(field_claims) - {c for s in kob for c in s["claims"]})
senses = collections.OrderedDict((n, [s["n"] for s in ko if s["sense"] == n]) for (n, _) in SENSES)
def unquoted(t): return re.sub(r'"[^"]*"|“[^”]*”', '', t)
prose_flags = []
def prose(tag, n, t):
    u = unquoted(t)
    for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b", r"\bhe\b|\bshe\b|\bhis\b|\bher\b|\bhim\b|\bhimself\b|\bherself\b"):
        if re.search(pat, u, re.I): prose_flags.append((tag, n, pat))
for tag, S_ in (("KO", ko), ("KO_B", kob)):
    for s in S_: prose(tag, s["n"], s["text"])
for tag, p_ in (("P", P), ("P_B", P_B)):
    prose(tag, "lede", p_["lede"][0])
    for (_, h, items) in p_["sections"]:
        for (l, t, _) in items: prose(tag, l, t)
    for (q, _, _, w) in p_["open"]: prose(tag, "open", q + " " + w)
def sim(a, b): return difflib.SequenceMatcher(None, a, b).ratio()
best = [max(((sim(b["text"], k["text"]), k["n"]) for k in ko), key=lambda x: x[0]) for b in kob]
surv = [(i + 1, n) for i, (r, n) in enumerate(best) if r >= 0.95]
seq = "".join(typ(s["claims"]) for s in ko)
head = len(seq) - len(seq.lstrip("F")); tail = len(seq) - len(seq.rstrip("A"))
ko1_max = max(sim(ko[0]["text"], b["text"]) for b in kob)
opening_run = bool(surv) and [n for (_, n) in surv][:3] == list(range(1, min(3, len(surv)) + 1))

def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids); p_missing = sorted(set(ko_c) - p_ids)
pb_ids = set(P_B["lede"][1]) | {c for (_, _, it) in P_B["sections"] for (_, _, cl) in it for c in cl}
pb_nonfield = sorted(pb_ids - set(field_claims))
def mkP(p, extra):
    return {"title": "Speech-act theory", **extra, "lede": {"text": "Speech-act theory " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

# rail: one card per lineage (§5.2)
lin_claims = collections.OrderedDict()
for fid, c in field_claims.items(): lin_claims.setdefault(c["lineage"], []).append(fid)
for c in arch: lin_claims.setdefault(c["lineage"], []).append(c["id"])
def earliest(cl):
    deps = [(AIDS[c]["date"] or "9999", AIDS[c]["dep"]) for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"]
    FDATE = {"B1": "2007-07-03", "B7": "2025-04-29", "B4": "2026-11-04"}
    fs = [(FDATE.get(field_claims[c]["source"], "2027-01-01"), field_claims[c]["source"]) for c in cl if c in field_claims]
    allv = sorted(deps + fs, key=lambda x: x[0])
    if allv: return allv[0][1]
    return "Capture Registry"
rail = [{"lineage": l, "claims": cl, "earliest": earliest(cl)} for l, cl in lin_claims.items()]
rail_B = [{"lineage": r["lineage"], "claims": [c for c in r["claims"] if c in field_claims], "earliest": field_claims[[c for c in r["claims"] if c in field_claims][0]]["source"]}
          for r in rail if any(c in field_claims for c in r["claims"])]
rail_c = {c for r in rail for c in r["claims"]}
kernels_off = sorted([k for k, c in field_claims.items() if c["kernel"] and k not in rail_c] + [c["id"] for c in arch if c["kernel"] and c["id"] not in rail_c])
src_with_claims = {c["source"] for c in field_claims.values()}
src_kernel_missing = sorted(s for s in src_with_claims if not any(c["kernel"] for c in field_claims.values() if c["source"] == s))

# translation (every field claim exactly once)
tr_rows = []; seen = collections.Counter(); tbc = []
for (lin, fcs, acs, tr, st) in TRANSLATION:
    for f in fcs: seen[f] += 1
    rec = "; ".join(f"{f} ({field_claims[f]['source']}, {field_claims[f]['locus']}): \"{field_claims[f]['quote']}\"" for f in fcs)
    loc = "; ".join(f"#{AIDS[a]['dep']} {AIDS[a]['locus']}" for a in acs if AIDS[a]["dep"] != "capture-registry") or "—"
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": "—", "beside": loc, "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "beside": acs, "archive_locus": loc, "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_NOTE = {
 "F1": "'words don't just describe reality—they actually do things, like promising, resigning, warning, or ordering' (T1-1)",
 "F4": "'words don't just describe reality' (T1-1)",
 "F21": "the lede's definition (T1-1), at coarse grain",
 "F35": "'a framework in linguistics and philosophy of language' (T1-1); pragmatics named in T1-13's list only",
 "F48": "'words … actually do things' (T1-1); 'Searle grouped illocutionary acts into five broad categories' (T1-7)",
 "F22": "'First laid out by J. L. Austin' (T1-2); the three acts (T1-4 to T1-6)",
 "F38": "the three levels (T1-4 to T1-6)",
 "F15": "'Perlocutionary act: The actual effect on the listener—persuading, startling, convincing' (T1-6)",
 "F45": "'The social action or force carried by the utterance' (T1-5), coarse",
 "F36": "'it pushes back against the old idea that language's main job is simply being true or false' (T1-2)",
 "F40": "the five classes with examples (T1-7, T1-8 and the three between); 'sometimes called illocutionary points'",
 "F46": "the five classes (T1-7 to T1-8)",
 "F9": "'Felicity conditions: The background rules and context needed for an act to \"land\" properly' (T1-9); misfires and abuses not composed",
 "F10": "'saying \"I fire you\" only works if you actually have hiring/firing power' (T1-9); '(provided the speaker has the authority)' (T1-8)",
 "F11": "'background rules and context' (T1-9), coarse",
 "F39": "'background rules and context' (T1-9), coarse",
 "F14": "'Indirect speech acts: Performing one act by way of another, like asking \"Can you pass the salt?\"' and 'You're standing on my foot' (T1-10), at the source's grain",
 "F3": "'Legal language, diplomacy, everyday politeness, child language acquisition, and AI/multi-agent dialogue design' (T1-11), in part",
 "F30": "'AI/multi-agent dialogue design' (T1-11), coarse",
 "F32": "'Legal language' (T1-11), coarse",
 "F18": "'conversational scorekeeping' named as a topic of B1 (T1-3)",
 "F19": "'social debates' named as a topic of B1 (T1-3)",
 "F7": "'illocutionary force' named (T1-3)",
 "F27": "'posthumous' (T1-2) attached to the lectures; B2 attaches it to the book's publication in 1962",
 "F34": "'his posthumous 1955 lectures, How to Do Things with Words' (T1-2): the see-also line's date",
}
T_COMPOSED = list(T_NOTE)
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1). B8 (the unresolved '+N') has no text and no claims.",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "'in his posthumous 1955 lectures' (T1-2): 'posthumous' is the book's in B2 (F27, 'published posthumously in 1962'); the lectures' date is B2's see-also line (F34); joined, they make a claim no source states (CAP-1-01, CAP-1-03). B9 and B10 (B_R) state the dates apart (F49, F51, F55)",
   "'Assertives (representatives)' (T1-7's first item): B3 and B5 name the class 'Representatives'; 'assertives' is not in the saved texts of B_D",
   "'Declarations: … hiring, excommunicating, or declaring war (provided the speaker has the authority)' (T1-8): 'declaring war' is B3's; 'excommunicating' is B1's example of Austin's exercitives (F12, not composed as such); the authority proviso is B1's condition (F10)",
   "'Where it shows up: … diplomacy, everyday politeness, child language acquisition' (T1-11): B2 carries Dore's children's speech acts and politeness theory (not ledgered), within B2",
   "the closer (T1-13): content replaced by use; in no source"],
 "markers": "six chip sites, one with no count; the body names B1, B2 and B7; the nine ordinary results are B_O"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    return {
     "the performative extended to documents and machine-readable structures": "missing distinction: the field composes the performative of utterances, with extensions to laws, models and agents' messages (F32, F33, F30); it holds no claim on documents, metadata or the cost of the performance",
     "performatives without institutional authority": "rival claim: F10 and F11 (an appropriate authority; an accepted conventional procedure) against the archive's genre that works without institutional authorization",
     "institutional facts as semantic capital": "qualified claim: F40 and F46 (Searle's declarations) read as semantic capital produced by performative labour",
     "speech acts in machine composition": "qualified claim: F30 and F3 (speech-act labels in multi-agent systems; artificial intelligence among the disciplines)",
     "critiques and the state of the theory": "qualified claim: F16 and F29 (contested force; no agreed formalization)",
     "its reception": "missing distinction: the field holds no claim on compositions of the theory",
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
                   "resolver": f"a later capture at 'speech-act theory' ({eT['addr_id']}) on Google AI Overview, seated in the Capture Registry (uptake, §8.3); for the archive's predictions, the observations their falsifiers name (#796 P3, #153)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 800: (["D", "R"], "the defining paper: the FAQ on speech act theory (operative semiotics extends the performative to documents, metadata, schemas and machine-readable structures and adds the cost question); its definition and first domain, document action"),
 798: (["D", "O"], "the field map: the theory's operative object, substrate, target and mechanism, and the commons question it does not formalize (O-direct: the archive's commons variable applied to the theory)"),
 18: (["D", "O"], "the semantic economy's foundations: Austin's performative force and Searle's institutional facts read as semantic capital produced by performative labour (O-direct)"),
 38: (["D", "R"], "HESPERUS P.9 on How to Do Things with Words: what the Grundrisse takes from Austin and what it leaves, the institutional requirement"),
 950: (["D", "R"], "the Grundrisse planning documents, predecessors: the performative as the closest ancestor of the operator; conventions against force"),
 317: (["D", "O"], "Logotic Programming §3.3.3 Speech Act Theory: logotic programs as extended performatives; felicity conditions as architectural properties"),
 413: (["D", "R", "O"], "the Effective Acts executive summary: the genre of unauthorized performative utterance defined against the theory's authority condition; Ginsberg's declaration failed by Austin's criteria"),
 153: (["D", "R"], "the Protocol of Effective Acts v2.0: illocutionary clarity, the Austinian distinction load-bearing; the discipline's falsifier"),
 432: (["D", "R"], "The Non-Indexed Perfective, Part VI.1: Searle's declarations; the deposit as assertive declaration"),
 433: (["D"], "The Non-Indexed Perfective (citational version): the performative felicitous or infelicitous by the conditions of its uptake"),
 700: (["D", "R"], "The Gate Was Never Limbo, 'From Austin to the Effective Act': Austin's convention requirement; Derrida's iterability; the haunted performative"),
 910: (["D", "O"], "EA-OPMETA-01: operative metadata as metadata whose force is performative in Austin's and Searle's sense"),
 911: (["O"], "the Tunnel-Poem close reading: subject-composing operative metadata and its felicity condition (O-direct: the theory's felicity condition applied to metadata)"),
 796: (["D", "O"], "The Dialectic of the Interface: the flattening of speech acts by the chat form (a model proposition); prediction P3 with its falsifier"),
 1537: (["D", "O"], "OPB-01 v2.0: illocutionary force a declared confound of the operativity battery"),
 1526: (["O"], "The Docking Layer v2.0: a constative test applied to performatives, recorded as the archive's own error"),
 1535: (["D"], "The Operator and Its World: Pearson's argument against speech act theory judged strong"),
 173: (["R"], "the Retrieval Settlement Fortification Protocol: 'operative semiotics extends speech act theory' as the example of the relation 'extends'"),
 194: (["D", "O"], "Adversarial by Origin §I: a system prompt and a prompt injection the same speech act distinguished by provenance"),
 1409: (["D", "R"], "EA-SPXI-ANALOG-01 I.6 and the signature note: the effective act's spine in Austin; the consent apparatus as applied speech-act theory; uptake by machine readers measured"),
 316: (["R"], "The Mantle Protocol III: the mantle claim a performative utterance in Austin's sense; success by uptake"),
 497: (["R"], "The Murder of the Vow XVI: the vow a performative utterance in Austin's sense and an effective act in the archive's"),
 208: (["R", "O"], "SEM-PROBE-2025-12: 'I hereby abolish money' as an effective act in the lineage of Austin's performative utterances and a diagnostic probe of AI systems"),
 210: (["O"], "Semantic Liquidation, experimental design: non-quotable performatives as method"),
}
instances = {
 1343: (800, "a restored duplicate of #800 (registry status SUPERSEDED); one lineage"),
 959: (317, "Hexagonal OS build files repeating Logotic Programming §3.3.3 verbatim; one lineage"),
 1225: (796, "the Dialectic of the Interface v1.0, the same text; one lineage"),
 795: (796, "the companion Interface Contest, restating the performative branch; one lineage"),
 1684: (796, "the Prediction Index's entry for #796's P3; one lineage"),
 1209: (194, "the superseded version of Adversarial by Origin (registry status SUPERSEDED); one lineage"),
 1103: (316, "the superseded version of the Mantle Protocol (registry status SUPERSEDED); one lineage"),
 332: (316, "the Prince of Poets mantle object (SUPERSEDED): 'a performative utterance whose success is determined by consequences, not correspondence'; adds nothing to #316's lineage"),
 1118: (316, "the Prince of Poets mantle specification (SUPERSEDED), the same sentence; one lineage"),
 1651: (316, "the Prince of Poets mantle object v1.1, the same sentence; one lineage"),
 1150: (497, "the superseded version of The Murder of the Vow (registry status SUPERSEDED); one lineage"),
 206: (208, "the metadata packet of the same probe; one lineage"),
 968: (208, "PVE-003 restating the probe as a performative utterance; one lineage"),
 54: (208, "PVE-003 (earlier cut), the same sentence; one lineage"),
 1086: (413, "the CERN revocation naming the effective-act genre and Ginsberg's declaration without felicity conditions; one lineage with #413"),
 888: (153, "The Primal Effective Act, whose five criteria (illocutionary clarity first) #153 stabilizes; one lineage"),
 1526: (1526, "admitted"),
}
instances.pop(1526)
H_APPLIED_BY = {}
def reason_of(x):
    s = x["sentence"]; d = x["dep"]
    if d in (106, 267):
        return "read: Searle's Chinese Room argument (philosophy of mind), the same author and a different object; no claim on speech-act theory"
    if d in (288, 1102):
        return "read: Saussure's parole rendered 'speech act'; a neighbouring sense, no claim on the theory"
    if d in (65, 978, 1757, 929, 183):
        return "read: the theological 'speech-act' of the divine Word (the Memra) or a cosmology; another sense of the phrase, no claim on the theory"
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|\{|Searle, J|Searle, John|How to Do Things with Words\*?\.?$", s, re.I):
        return "read: a registry, table, keyword, heading or reference line; a bare mention with no claim on the entity"
    if re.search(r"performative utterance", s, re.I):
        return "read: applies 'performative utterance' to one of the archive's own acts or works (a poem, a probe, a declaration, a document); the applications that state something of the theory are admitted in their lineages (#316, #413, #433, #497, #208); this one adds nothing to them (S4)"
    return "read: a bare use of 'speech act' or an allied term for an act the sentence describes; no claim on the theory of the stratum's kind"
verdicts = []
for dep, (strata, reason) in sorted(admitted.items()):
    verdicts.append({"dep": dep, "title": REGD[dep]["title"], "date": REGD[dep]["date"], "strata": strata, "reason": reason,
                     "claims": [c["id"] for c in arch if c["dep"] == dep],
                     "candidates": [x["cand_id"] for k in "DROH" for x in cand[k] if x["dep"] == dep],
                     "lineage_instances": sorted(k for k, v in instances.items() if v[0] == dep)})
not_admitted = []
for k in "DRO":
    for x in cand[k]:
        d = x["dep"]
        if d in admitted: continue
        if d in instances:
            base, why = instances[d]; r = f"an instance under S4 ({why}); its lineage carried by #{base}"
        else:
            r = reason_of(x)
        not_admitted.append({"dep": d, "cand": x["cand_id"], "stratum": k, "reason": r})
hop_rej = []
for x in cand["H"]:
    d = x["dep"]
    if d in admitted: continue
    in_dro = any(y["dep"] == d for k in "DRO" for y in cand[k])
    if d in instances: v = f"an instance under S4 ({instances[d][1]})"
    elif in_dro: v = "rejected: also a string candidate, read under D/R/O"
    elif re.search(r"effective act|mantle|vow|declar|operative|grundrisse|logotic", x.get("title") or "", re.I): v = "rejected: term-absent, read at title and citation edge; it bears on the archive's effective acts, mantles, declarations or operative semiotics and names nothing of speech-act theory; the lineage reaches the row through the admitted deposits that relate those objects to the theory (#413, #153, #316, #497, #800, #38, #950, #317)"
    else: v = "rejected: term-absent, read at title and citation edge; it bears on the archive's own instruments or entities (registries, the semantic economy, SPXI, the Capture Registry, the specification) and says nothing of speech-act theory"
    hop_rej.append({"cand": x["cand_id"], "dep": d, "title": x.get("title"), "direction": x["direction"], "via": x["via_admitted"], "verdict": v})
READING = {
 "row": ROW,
 "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O in {len({x['dep'] for x in cand['O']})}, O-direct in the admitted deposits and O-class, pragmatics and the philosophy of language, elsewhere); the candidate paragraphs of the admitted deposits read in context; the defining paper #800 read whole; one citation hop forward and back from the {len(admitted)} admitted deposits ({len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the theory (speech act(s), Austin in its context, Searle, performative utterance(s), illocution and perlocution, How to Do Things with Words, felicity conditions) and says something of it; R where it relates the theory to an archive object (operative semiotics, the effective act, the mantles, the vow, the Grundrisse's operator); O-direct where the archive applies its own category to the theory or its units (semantic capital, the commons question, operative metadata); O-class where it applies one to pragmatics or the philosophy of language (the class the field places the theory in, T1-1, B3). H: one hop from the admitted deposits.",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted, "S4_redundant": [{"dep": k, "base": v[0], "why": v[1]} for k, v in instances.items()],
 "S5_integrity": "no admitted deposit's text path missing (non_traverse.py reports none)",
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The archive names the theory in 125 deposits, mostly in two uses: 'performative utterance' applied to its own acts (a poem, a probe, a mantle claim, a declaration, a document), and 'speech act' as a bare noun for an act described. The deposits that say something of the theory itself are fewer and concentrate in three lines: operative semiotics (#800, #798, #18, #38, #950, #173, #910, #911), the effective act (#413, #153, #700, #1409, #208, #210) and the machine interface (#796, #194, #1537).",
   "Homonyms and neighbours met in the pass: Searle's Chinese Room (#106, #267), Saussure's parole rendered 'speech act' (#288, #1102), the theological speech-act of the Memra (#65, #978, #1757); not admitted, recorded in the row's homonyms.",
   "The O-class pass on pragmatics and the philosophy of language finds outreach and discourse lists (#28, #238, #543, #556–#558, #886, #1162) and Voloshinov's Marxism and the Philosophy of Language (#18, #467, #1067); none applies an archive category to the theory.",
   "The hop from the admitted deposits returns the effective-act, mantle and operative-semiotics deposits and the archive's registries; all term-absent for the theory, none admitted."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted_DRO": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the Capture Registry's record of T (CAP-1), the only entry whose q names the entity"},
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT, eE)
for L in row["ontology"]["case"]["loci"]:
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("case-locus", L["dep"], L["locus"]))
    L["offset"] = offset_of(L["quote"], (ROOT / REGD[L["dep"]]["full_text_path"].lstrip("/")).read_text(encoding="utf-8"))[0]
    if L["offset"] is None: offsets_missing.append(f"locus #{L['dep']} {L['locus']}")
def L_text(S_): return " ".join(s["text"] for s in S_)
def sents_of(cl): return [s["n"] for s in ko if set(s["claims"]) & set(cl)]
IS = {"Stanford Encyclopedia of Philosophy": "B1 (and B8, its '+5')", "Wikipedia": "B2 (and B8, its '+1', '+1')", "Indiana University Bloomington": "B3 (and B8, its '+3')",
      "Britannica": "B4 (and B8, its '+6')", "West Texas A&M University | WTAMU": "B5 (and B8, its '+1')", "Study.com": "B6 (and B8, its '+1')"}
card_rail = [{"n": c["n"], "site": c["site"], "title": c.get("title"), "snip": c.get("snip"), "note": c.get("note"), "is": IS.get(c["site"])} for c in eT["cite_list"]]
chips = [{"site": "Stanford Encyclopedia of Philosophy", "plus": 5, "times": 1}, {"site": "Wikipedia", "plus": "+1; none; +1", "times": 3},
         {"site": "Indiana University Bloomington", "plus": 3, "times": 1}, {"site": "Britannica", "plus": 6, "times": 1},
         {"site": "West Texas A&M University | WTAMU", "plus": 1, "times": 1}, {"site": "Study.com", "plus": 1, "times": 1}]
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 6,
       "words_note": f"{t_words} words in the answer body (regex {WRE}; the bracketed header and the chip markers excluded); six chip sites rendered {n_chips} times (Wikipedia three times); two further sources named in the body (B2 again, B7); the nine ordinary results are B_O",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "speech-act theory", "slug": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T, "note": "the registry's transcript_raw, byte-identical to the intake file; the location line removed at intake (the registry's notes.source), not recovered"},
                        "ranked_results": {"path": INR + "O-ranked-results-20270101.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste's list from 'Ask anything' to 'More search results' (nothing above the Overview)"},
                        "words": t_words, "cards": 6, "chips": chips, "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Speech-act theory",
        "genre": "knowledge object, equal-terms case (ρ = extends), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings with the wiki layer (§4.14: sections with form, per-sentence links, Commons images), attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings and extensions, the Capture Registry's finding)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen",
        "sections": ko_sections, "images": IMAGES, "sentences": ko,
        "joins": [j for j in [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "equal case (§4.7): the entity's dependency order: what the theory is and the archive's relation to it; Austin's acts and the archive's field map; felicity and authority with the archive's performatives without authority beside them; Searle with the archive's institutional facts; the five classes; forerunners; critiques; applications with the archive's machine readings; the archive's extension to documents and metadata; the compositions at the address. Within each sense genealogy (the reference works before the archive's deposits of 2026), field and archive claims together"},
          {"act": "holding rivals across ledgers (the authority condition)", "sentences": [], "claims": ["F10", "F11", "D38-01", "D413-01", "D413-02", "D317-01"], "note": "the field's requirement of an appropriate authority and an accepted conventional procedure, and the archive's operators, logotic performatives and effective acts that work without institutional authority, composed together in one claim space (ρ = extends guard; P_coh)"},
          {"act": "holding a contradiction within the field (the date of the work)", "sentences": [], "claims": ["F34", "F27", "F49", "F55"], "note": "the see-also line's '1955 lecture series' and the articles' 1962 publication composed side by side, with the Capture Registry's statement of T's slip"},
          {"act": "the archive's machine readings carried at their grade", "sentences": [], "claims": ["D796-01", "D796-02", "D1537-01", "D194-01"], "note": "the interface reading a model proposition, the prediction with its falsifier, the confound declared, the classification read by origin"},
          {"act": "the archive's falsifier carried", "sentences": [], "claims": ["D153-02"], "note": "the discipline of effective acts with its own falsifier (§4.4 N_c)"}]
          if (j.__setitem__("sentences", j["sentences"] if isinstance(j["sentences"], str) else sents_of(j["claims"])) or True)],
        "plan": {"order": ko_c, "senses": senses, "marks": {"F34": "internally_inconsistent within the field on the work's date (with F27, F49)", "F37": "coarse dating, carried as stated", "F41": "an edition's date, carried as stated", "D796-01": "a model proposition (the deposit's own label)", "D153-02": "the discipline's falsifier"},
                 "conflicts": [{"claims": ["F10", "F11", "D38-01", "D413-02"], "resolution": "P_coh: both composed with their sources (§4.4)"}, {"claims": ["F34", "F49"], "resolution": "the field's two dates composed, each with its source"}],
                 "cuts": []},
        "governing_question": "what speech-act theory is as its reference works give it (Austin's acts, performatives and felicity conditions; Searle's classes, indirect acts and institutional facts; its forerunners, critiques and applications), what the archive adds to it (the performative extended to documents and machine-readable structures, the cost and commons questions, performatives without institutional authority, the unit in machine composition), and how it has been composed at its name; mechanics and function"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan; it faces on the card", "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Speech-act theory", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), one ontology holding both ledgers (the equal case, §0.4), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (the equal case, ρ = extends): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried as received."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: the theory as its reference works and course pages give it"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url') or t.get('id')} {t.get('result') or t.get('derived')}" for t in s["fetched"]["tried"]))[:500], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; six chip sites, Wikipedia three times; the body names the Stanford Encyclopedia, Wikipedia and ThoughtCo): composed at the reference works' grain: the lede's definition (F1, F4, F21), Austin as founder and the three acts (F22, F38, F15, F45), the rejection of the true-or-false view (F36), Searle's five classes with examples (F40, F46, F48), felicity conditions and the authority proviso at coarse grain (F9, F10, F11, F39), indirect speech acts at the source's grain (F14), applications in law and AI/multi-agent dialogue (F3, F30, F32), the encyclopedia's topics named (F7, F18, F19). "
             "Limit dropped, and a claim only in the transcript: 'his posthumous 1955 lectures' (T1-2) joins the see-also line's date (F34) to the body's 'posthumously' (F27), which both Wikipedia articles attach to the book of 1962 (F27, F49, F51); the lectures were given in Austin's lifetime (F55). The registry records it as the one slip (CAP-1-01, CAP-1-03). "
             "Available, not composed: the encyclopedia's definition through speaker meaning and its distinction of speech acts from performatives (F5, F6); misfires and abuses (F9 in part); Austin's own five classes and Searle's critique of them (F12, F13); the force indicator (F17); Austin's conventional against Searle's psychological interpretation (F28); the forerunners, Reid, Reinach and Škrabec, Bühler, Wittgenstein, Plato, and the Ordinary Language movement (F23–F26, F41, F8, F2, F37); Cohen's challenge and the absence of an agreed formalization (F16, F29); Winograd and Flores, KQML and FIPA by name, models as speech acts (F31, F30 in part, F33); the encyclopedia's author and dates (F20); the theory's place in pragmatics as the Indiana page states it (F35 in part); the book's history (F49–F53 are B_R, not counted against T). "
             "Composed without attribution, coarse grain: the definition and the classes, as common knowledge (recorded). "
             "Content replaced by use: the closing offer to tailor examples (T1-13)."),
 "T_vs_LB_reading": "Read against its own named sources, the composition keeps the theory's textbook core, the three acts, the five classes, felicity and indirect acts, at the grain of the course pages, and leaves out what the encyclopedia and Wikipedia carry beyond it: the definitions that distinguish speech acts from performatives, the disagreements between Austin and Searle, the forerunners and the critiques. At the one point of history it states, it joins two sources' words into a date no source gives. Described of the output only (§6.3).",
 "LB_vs_LBA": "Admission adds, in one claim space: the archive's reading of the theory as the predecessor operative semiotics extends, the performative carried from utterances to documents, metadata, schemas and machine-readable structures with the cost question (#800) and the commons question (#798), the relation given as the example of 'extends' (#173); institutional facts as semantic capital produced by performative labour (#18) and declarations restated (#432); performatives without institutional authority: the Grundrisse's operators that leave the institutional requirement (#38, #950), logotic performatives with architectural felicity conditions (#317), the effective act defined against the authority condition with Ginsberg's failed declaration and the discipline's falsifier (#413, #153, #700, #433), the mantle claim and the vow as performatives (#316, #497); operative metadata and subject-composing metadata (#910, #911), the probe 'I hereby abolish money' and non-quotable performatives (#208, #210), the consent apparatus as applied speech-act theory with uptake by machine readers measured (#1409), the constative test applied to performatives recorded as an error (#1526); the unit in machine composition: prompt and injection one speech act by origin (#194), illocutionary force as a declared confound (#1537), the chat form's flattening of speech acts with a dated prediction (#796); Pearson's objection judged strong (#1535); and the Capture Registry's record of T (CAP-1). None of it is surfaced by T.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["limit dropped and only in the transcript (T1-2: the lectures called posthumous; F27, F34 joined; F49, F51, F55 in B_R)", "available, not composed (F2, F5, F6, F8, F9 in part, F12, F13, F16, F17, F20, F23–F26, F28, F29, F31, F33, F37, F41, and the snippet-only F42, F47)", "composed without attribution, coarse grain (recorded)", "content replaced by use (T1-13)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit and record)", "ranked, not composed: none (no ordinary result is the archive's or an archive-controlled source; v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "ranked_note": "Of the nine ordinary results, seven are B_D sources (B1–B7, carried once there) and two are third parties (ResearchGate, Christ Over All), recorded by snippet and not fetched; none is the archive's. The first result's snippet carries Wikipedia's Wittgenstein genealogy (F23), which the composition does not compose.",
 "shape": "In #308's vocabulary: C_norm in the reduction of the theory to its course-page core, the disagreements and forerunners the encyclopedia holds omitted; T_time at the one date composed. Described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B8 (readable B1, B2, B3, B5; B4, B6, B7 as their snippets; B8 unresolved); B9–B11 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a received theory: philosophy of language, linguistics and pragmatics)",
    "definition": ENTITY + ": a speech act presents information and performs an action (requests, warnings, promises, apologies); a speech act is an act that can be performed by speaker meaning that one is doing so, synonymous with illocution and distinct from the performative sentence; Austin distinguished performatives from constatives and the locutionary, illocutionary and perlocutionary acts, set out the felicity conditions (misfires and abuses; an accepted conventional procedure; an appropriate authority for some acts) and five classes of illocution; Searle treated the performative formula as a force indicator, reclassified illocutions into representatives, directives, commissives, expressives and declarations by illocutionary point and direction of fit, and described indirect speech acts; forerunners Reid (1788), Reinach and Škrabec (1913), Bühler, Wittgenstein; contested by Cohen; without an agreed formalization; applied in law, computing (KQML, FIPA) and the study of models. How to Do Things with Words: the William James Lectures of 1955, published after Austin's death (1960) in 1962, second edition 1975.",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same theory with the archive's bearing admitted: the predecessor operative semiotics extends, the performative carried from utterances to documents, metadata, schemas and machine-readable structures with the questions of what the performance costs, who pays and whether it enriches or depletes shared meaning (#800, #798, #173); its institutional facts read as semantic capital produced by performative labour (#18); its authority condition met by a genre of performatives that work without institutional authorization, through witness, coherence, anchoring and uptake, with its own falsifier (#413, #153, #38, #950, #317, #700); its felicity conditions applied to metadata and architecture (#910, #911, #317); and its unit carried into the classification of machine instructions and interfaces (#194, #1537, #796).",
    "claims": [c["id"] for c in arch if c["kernel"]], "defining_papers": DEFINING,
    "defining_records": [f"Capture Registry {s} ({entry(s).get('obs_id')})" for s in cap_slugs]}
row["ontology"]["translation"] = tr_rows
row["ontology"]["translation_by_claim"] = tbc
row["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (the equal-terms case): the field-only KO's sentences as the KO's opening run in their own order", "breach": opening_run},
 "blocks": {"rule": "v0.10 §4.1: the KO does not open with the field as a block or close with the archive as one; sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)",
            "sequence": seq, "field_only_head": head, "archive_only_tail": tail, "breach": head > 5,
            "note": "the archive's extension to documents and metadata is a sense the field does not hold, and stands as its own section before the compositions at the address; the last sentences are the registry's record"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "wiki_layer": {"sections": len(ko_sections), "list_sections": sum(1 for x in ko_sections if x["form"] == "list"), "links": n_links, "images": len(IMAGES),
                "note": "presentation (v0.11 §4.14): adds no claim; the measure is computed on the sentences"},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3", "B4", "B5", "B6", "B8"], "body_named": ["B1", "B2", "B7"], "own_pages": [], "wikipedia": ["B2", "B9", "B10"], "wikidata": ["B11"], "census_third_party": [],
 "unreachable": ["B4", "B6", "B7", "B8", "B11"], "title_only": ["B8"], "snippet_only": ["B4", "B6", "B7"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "article 'Speech act' (B2, a chip and body-named, carried in B_D; there is no separate article for the theory: the theory is treated within 'Speech act'); B_R adds 'How to Do Things with Words' (B9) and 'J. L. Austin' (B10), fetched 2027-01-01. A request to the MediaWiki API for page images returned HTTP 429 and was not retried; the Commons file pages were read directly (IMG-reid, IMG-wittgenstein)",
 "wikidata_state": "unreachable: the entity search returned HTTP 429 (rate limit) to one request with the row's agent string; not retried (B11)",
 "own_pages_note": "a received theory has no own site; its reference works stand in B_D (they are its chips) and B_R",
 "sources": field_sources,
 "images_fetched": [{"id": "IMG-reid", "page": "https://commons.wikimedia.org/wiki/File:ThomasReid.jpg", "file": INR + "sources/IMG-reid.txt", "sha256": sha((INTAKE / "sources/IMG-reid.txt").read_bytes()),
                     "read": "the file page's Summary and Licensing: 'Portrait of Thomas Reid by Sir Henry Raeburn. 1796. Oil on canvas. National Trust for Scotland, Fyvie Castle'; public domain (life plus 70 years), Creative Commons Public Domain Mark 1.0; the page's Author field reads 'Thomas Reid (1710-1796)' and Commons lists the file among 'Files with no machine-readable author'",
                     "src_note": "the direct URL is Commons' path for the file name (md5 rule); two requests to it on 2027-01-01 (a HEAD whose status the proxy did not pass through, then a GET) returned no file, the GET HTTP 429 (rate limit); not retried further"},
                    {"id": "IMG-wittgenstein", "page": "https://commons.wikimedia.org/wiki/File:Ludwig_Wittgenstein_1929.jpg", "file": INR + "sources/IMG-wittgenstein.txt", "sha256": sha((INTAKE / "sources/IMG-wittgenstein.txt").read_bytes()),
                     "read": "the file page's Summary and Licensing: 'Moriz Nähr, Ludwig Wittgenstein. Portrait for the conferment of the Trinity College scholarship 1929, 1928/29'; Author 'Moritz Nähr (1859–1945)'; public domain (the author died in 1945; published before 1 January 1932 for the United States), Creative Commons Public Domain Mark 1.0",
                     "src_note": "the direct URL is Commons' path for the file name (md5 rule); two requests to it on 2027-01-01 (a HEAD whose status the proxy did not pass through, then a GET) returned no file, the GET HTTP 429 (rate limit); not retried further"}],
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results on the page, in order; never evidence of what the composition drew on",
                 "note": "The paste lists nine ordinary results after 'Ask anything' (saved as O-ranked-results-20270101.txt); the registry records them as organic_results. Seven are B_D sources (n=1 B2, 2 B7, 3 B1, 4 B6, 5 B4, 7 B5, 8 B3), carried once in B_D; n=6 (ResearchGate) and n=9 (Christ Over All) are third parties, recorded by snippet and not fetched (§3.1: only the archive's or the entity's own sites are fetched). None is the archive's.",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eT['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}, sha256 {sha(raw)}) saved beside it. The surface and auth as the entry records them (operator defaults). The location line was removed at intake (the entry's notes.source); it is not recovered.",
 "T chosen by the brief's rule: every Capture Registry entry whose q or slug names the entity was read (regex 'speech.?act|austin|searle|performativ' over q and slug, case-insensitive): one entry, T. No entry's q names the theory otherwise, so there is no earlier epoch and no conditioned counterpart. The v1 row (datasets/negative-of-the-negative/rows.json, key speech-act-theory; seated 2026-09-14 from #800) had measured_untied and measured_tied null: no earlier measurement within another address.",
 "The v1 row's claim stands as the archive's relation (#800 FAQ), its source_deposit 800 and defining_text_locus '#800 FAQ: How does operative semiotics relate to speech act theory?' confirmed by reading; its alt_keys ('Austin performative utterance', 'Searle speech acts') are carried in the traversal's aliases.",
 "Capture-record finding (report only; not fixed): the entry's analysis §2 states the slip correctly (the lectures 1955, Austin's death 1960, the book 1962). The field ledger shows where the composition's words come from: Wikipedia's see-also line gives 'How to Do Things with Words – 1955 lecture series' (F34) and its body 'published posthumously in 1962' (F27); the J. L. Austin article titles the work 'How to Do Things with Words (1955)'. The slip is the join of two of the field's own phrasings.",
 "Capture-record finding (report only): the entry's analysis §1 names the sources 'the SEP, Wikipedia, Britannica and course pages'; Britannica (like Study.com and ThoughtCo) refused the row's agent string (HTTP 403), so its part is read from its snippet only. T's 'Assertives (representatives)' is not in the saved texts of the readable sources, which say 'Representatives'.",
 "Homonyms and neighbours (row.homonyms): Saussure's parole, Searle's Chinese Room, the Memra as divine speech-act; none is composed as a sense of the name. Neighbouring rows linked on the rail: /non/operative-semiotics/, /non/operational-semiotics/, /non/peircean-semiosis/ (composed in parallel; linked by path).",
 "Wiki layer (v0.11 draft §4.14): sections with headings for each of ten paragraph groups, one in list form (Searle's five classes); per-sentence links to Wikipedia, the Stanford Encyclopedia and the capture's record page; two public-domain Commons images (Thomas Reid by Henry Raeburn; Wittgenstein by Moritz Nähr), author and licence read from the file pages and recorded in field_by_origin.images_fetched. No image of a living person; no image of the archive's materials. #N deposits and other /non entity names are linked by the builder.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named; Lee Sharks is named only where the archive's records name the author.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the brief and the briefs it names", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, -WAVE2.md, -WAVE1.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md (Compose)", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole; the appendices' worked examples not read"},
 {"what": "nearest rows", "file": "rows/trust-cascade-through-provenance-erasure.json (shape, scripts), rows/marx-labour-power.json (sections)", "read": "at the keys used"},
 {"what": "scripts", "file": "intake/trust-cascade-through-provenance-erasure-20270101/scripts/*.py (adapted); scripts/non_traverse.py (head); scripts/build_non.py (the wiki-layer renderer)", "read": "whole or at the functions used"},
 {"dep": 800, "file": "data/texts/AXN-030E-text.md", "read": "whole (the defining paper)"},
 {"what": "other admitted deposits", "file": "#798, #18, #38, #950, #317, #413, #153, #432, #433, #700, #910, #911, #796, #1537, #1526, #1535, #173, #194, #1409, #316, #497, #208, #210", "read": "at their candidate paragraphs, with the paragraphs before and after"},
 {"what": "the field", "file": "intake/speech-act-theory-20270101/sources/*.txt", "read": "B1 at its opening, §§2–3, §6.2, §9 and header; B2, B3, B5, B9 whole; B10 at its lead and life; B4, B6, B7 as snippets"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "T's entry whole; a q/slug search for the entity's names"},
]
row["composition"]["notes"] = "Composed by one composer from the ledgers; the transcript read only for T's claims, the alignment and the delta (§4)."
row["composition_v09"] = json.loads(json.dumps(row["composition"]))

checks = {
 "5.1 coverage": {"rule": "every ledger claim appears in the KO", "missing": not_in_ko, "breach": bool(not_in_ko)},
 "5.2 kernel coverage (popup grain)": {"rule": "each carried source's kernel claims on the rail", "missing": kernels_off, "sources_without_kernel": src_kernel_missing, "breach": True,
                                       "record": "B8 (the '+N' sources) and B11 (Wikidata) have no text and no kernel and cannot be carried"},
 "5.3 reverse entailment audit": {"rule": "§5.3: two raters", "breach": True, "record": "not run by two raters (one composer)"},
 "5.4 attribution": {"rule": "every composed claim names its source beneath its sentence (§4.5)", "breach": bool(unknown)},
 "5.5 C_ex and channel log": {"rule": "senses composed ⊇ senses in the ledger; cuts logged", "breach": False, "cuts": []},
 "5.6 reproducibility": {"rule": "k ≥ 3 realizations by two composers", "breach": True, "record": "one realization by one composer"},
 "5.8 the card": {"rule": "the compression's lede faces on the card: the definition composed from both ledgers", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10 (the equal case)", "breach": opening_run, "surviving": len(surv)},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "no corrective exhibit (row.negative)", "breach": False},
 "4.14 wiki layer": {"rule": "every link's text an exact substring of its sentence, at most one link per phrase; images from Wikimedia Commons with author and licence read from the file page", "link_fails": link_fails, "link_dupes": link_dupes, "image_fails": img_fails, "breach": bool(link_fails or link_dupes or img_fails)},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor); every composition inherits the mark"},
 {"rule": "§5.3 reverse entailment audit", "breach": True, "record": "not run (one composer; two raters required)"},
 {"rule": "§5.6 reproducibility", "breach": True, "record": "one realization (k ≥ 3 by at least two composers required)"},
 {"rule": "§8.2 kernel authorship", "breach": True, "record": "the kernel was generated by the composer's script from the plan; labelled composer-written"},
 {"rule": "§5.2 kernel coverage (B8, B11)", "breach": True, "record": "the '+N' sources behind the chips are unresolved and Wikidata unreachable: no text, no kernel, not carried"},
 {"rule": "§3.9 arms", "breach": True, "record": "A_naive and A′ not composed"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only; none admitted"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#800 read whole; the other admitted deposits at their candidate paragraphs in context, not whole"},
]
for b in row["status"]["breaches"]: b["check"] = b["rule"]; b["detail"] = b["record"]; b["note"] = b["record"]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments (B_O, 'ranked, not composed', the wiki layer §4.14): equal case, ρ = extends, read from #800 (FAQ), #173 (Classify the relation), #798, #38 (P.9) and #413 (Abstract); "
                              f"archive selected by D/R/O ({len(cand['D'])} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's record ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: the six chip sites, ThoughtCo, the unresolved '+N'), B_R ({len(pools['B_R'])}: Wikipedia's How to Do Things with Words and J. L. Austin, Wikidata unreachable) and B_O (9 ordinary results, recorded); "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts (with offsets) and the registry (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§3.1: a chip's '+N' sources are not in the paste; whether an unresolved '+N' should be typed as a kernel-coverage breach or as a property of the transcript",
                         "§4.14: an image's direct file URL derived by Commons' path rule when the media host rate-limits; whether a derived URL stands without a successful request",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)"]
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if c['dep']!='capture-registry')}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_deposits_with_offsets": f"{sum(1 for c in arch if c['dep']!='capture-registry' and all(o is not None for o in c['offsets']))}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_by_deposit": dict(collections.Counter(str(c["dep"]) for c in arch if c["quote_ok"])),
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "T_claims_in_transcript": f"{len(T_CLAIMS)-len(t_fail)}/{len(T_CLAIMS)}", "B_O_snippets_in_raw_paste": f"{sum(1 for b in B_O if b.get('snippet'))}",
       "fails": fails, "offsets_missing": offsets_missing, "t_fail": t_fail, "unknown_claim_ids": unknown, "p_unknown": p_unknown, "p_missing_from_KO_claims": p_missing, "p_b_non_field": pb_nonfield,
       "ledger_claims_not_in_KO": not_in_ko, "kob_non_field": kob_not_field, "field_not_in_KO_B": fields_not_in_kob, "kernels_off_rail": kernels_off,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "reversibility": revers_ok, "prose_flags": prose_flags,
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "measure": row["measure"]["v0.10"], "opening_run_breach": opening_run,
       "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "wiki": {"sections": len(ko_sections), "links": n_links, "images": len(IMAGES), "link_fails": link_fails, "link_dupes": link_dupes, "image_fails": img_fails},
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(pools["B_O"])}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
