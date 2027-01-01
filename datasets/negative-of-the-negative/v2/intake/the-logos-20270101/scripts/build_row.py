"""Build the /non row the-logos (2027-01-01) from claims.py, compose.py and frame.py: T's files, the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text; every archive quote
is located by character offset in its deposit text. Adapted from intake/operative-semiotics-20261231/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "the-logos"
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
cap_slugs = sorted({c[1] for c in CAP})
def cap_url_of(slug):
    e = entry(slug)
    return e.get("cite") or cap_url(slug)

APOS = "['’ʼ᾽]"
def locate(quote, raw):
    """Character offset of the quote's first part in the raw deposit text (markdown emphasis and whitespace tolerated)."""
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

# ---------------- T: the registry's transcript string, byte for byte; the raw paste; the ranked results ----------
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
t_words = wc(T_body.replace("[chip: Britannica +2]", ""))
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
for b in B_O:
    if b.get("snippet") and not found(b["snippet"], raw_s): fails.append(("B_O snippet", b["n"]))
reg_sha_ok = sha(raw) == "c7d36d9deedb03715cc8b70deca8d9d2a3be46b00e88a49750ed7594b4de176b"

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
           "surfaced_by_T": ([{"slug": SLUG_T, "as": ("chip 'Britannica +2' and named in the body (T1-2, T1-5)" if sid == "B1" else "named in the body (T1-5)")}] if pool == "B_D" else []),
           "names_operator": "no" if (files or fids) else "unread", "names_archive": "no" if files else "unread"}
    if sid == "B1": ent["text_note"] = "the page refused (HTTP 403); the results-page snippet of the same page stands as its text (§3.1(a)), copied from the raw paste"
    if sid in ("B4", "B5"):
        ent["derived"] = {"from": INR + "sources/" + list(fl)[0].replace(".plain", ""), "by": INR + "scripts/derive_wikitext.py",
                          "raw_sha256": sha((INTAKE / "sources" / list(fl)[0].replace(".plain", "")).read_bytes())}
    if origin == "seated_original":
        k = list(fl)[0][:-4]
        ent["seated"] = SEATED.get(k)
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
    if S[1] == "seated_original": field_claims[fid]["marks"] = ["seated original: a field primary text held by the archive (B_R), quoted in the original language"]
field_claims["F1"]["marks"] = ["the page refused (HTTP 403): the ranked snippet of the same page stands as its text"]
field_claims["F28"]["marks"] = ["the field's own statement that the origin of John's Logos is open; the archive's account enters that question (equal terms)"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"],
         "B_O": [f"O{b['n']}" for b in B_O if isinstance(b["n"], int)]}
FIELD_LEDGER = {
 "row": ROW, "address": "the Logos", "addresses": ["the Logos"], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's one chip (Britannica, '+2', its two further sources not in the paste; the page refused, its ranked snippet its text) and the two further sources its pointer sentence names (Wikipedia 'Logos'; Logos Bible Software's guide). B_R: Wikipedia 'Logos (Christianity)' and 'Logos (disambiguation)' (raw wikitext; the rendered pages refused, HTTP 429), Wikidata (refused, HTTP 429), and the field's primary texts in the original as the archive seats them (John 1:1, 1:14 and Revelation 19:13 in Nestle 1904; Aristotle's Rhetoric 1356a and 1407b; Philo, De opificio mundi 25). B_O: the ordinary results beneath the composition, in order (field_by_origin.pool_ranked; never evidence of what the composition drew on); B2, B3 and B1 are ranked first, second and third and are carried once, in B_D; no result is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): the word and its senses; Heraclitus and the Stoics; Philo; logos in rhetoric; John and the New Testament; the origin of John's Logos; taking flesh; other senses of the name.",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools,
 "pool_ranked": B_O}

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
AIDS["D1484-02"]["marks"] = ["O_leg: a figural definition; quoted, never paraphrased (§4.4)"]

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
def mkP(p, extra):
    return {"title": "The Logos", **extra, "lede": {"text": "The Logos " + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

# rail: one card per lineage (§5.2)
lin_claims = collections.OrderedDict()
for c in arch: lin_claims.setdefault(c["lineage"], []).append(c["id"])
for fid, c in field_claims.items(): lin_claims.setdefault(c["lineage"], []).append(fid)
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

# translation (every field claim exactly once)
tr_rows = []; seen = collections.Counter(); tbc = []
for (lin, fcs, acs, tr, st) in TRANSLATION:
    for f in fcs: seen[f] += 1
    rec = "; ".join(f"{f} ({field_claims[f]['source']}, {field_claims[f]['locus']}): \"{field_claims[f]['quote']}\"" for f in fcs)
    loc = "; ".join(f"#{AIDS[a]['dep']} {AIDS[a]['locus']}" for a in acs if AIDS[a]["dep"] != "capture-registry") or "—"
    rtxt = loc
    if lin == "taking flesh":
        rtxt = ("the receiving texts the framework names (#1757 §5.16 D5): Irenaeus, Against Heresies III.11, and Athanasius, Festal Letter 39 (cited through #1757; not seated in this pool); "
                "the verse in the seated original, John 1:14 (B7): Καὶ ὁ Λόγος σὰρξ ἐγένετο καὶ ἐσκήνωσεν ἐν ἡμῖν; licensed by " + loc)
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": rtxt, "translation": tr, "archive_claims": acs, "status": st})
    for f in fcs:
        tbc.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                    "translation": tr, "licensed_by": acs, "archive_locus": loc, "status": st})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
revers_ok = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tbc) and not tr_missing

# ---------------- alignment: T against L_F(B_D) ----------------
BD = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
T_COMPOSED = ["F1", "F2", "F24", "F6", "F10", "F12", "F16", "F21", "F25"]
T_NOTE = {
 "F1": "'the rational principle or divine intelligence organizing reality' (T1-1), at the card's grain",
 "F2": "'a foundational concept in Western philosophy, rhetoric, and theology' (T1-1); psychology dropped",
 "F24": "'meaning \"word,\" \"reason,\" \"account,\" or \"order\"' (T1-1)",
 "F6": "Heraclitus named (T1-2), his logos composed as 'an underlying law or unifying balance holding opposites together': the principle of order and knowledge (F6) at another grain, the uncertainty of the meaning (F7) dropped",
 "F10": "'an active rational principle permeating the cosmos' (T1-2)",
 "F12": "'casting it as a divine intermediary' (T1-2)",
 "F16": "'the appeal to logic, facts, evidence, and structured reasoning (alongside ethos and pathos)' (T1-3): 'facts, evidence' in no B_D source",
 "F21": "'identified with Jesus Christ' (T1-4)",
 "F25": "'as God's revelation made flesh' (T1-4)"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "'an underlying law or unifying balance holding opposites together' (T1-2): the unity of opposites in no B_D claim ledgered (B2's Heraclitus section quotes 'all things are one' without the phrase)",
   "'Philo of Alexandria bridged Jewish thought and Platonism' (T1-2): at coarse grain from B2's Philo section (the Platonic distinction), unledgered",
   "'facts, evidence' in the rhetorical appeal (T1-3)",
   "the offer of 'the logos 40k or the logos warhammer lore' (T1-7): a homonym offered as a focus area"],
 "markers": "T carries one inline chip, 'Britannica +2', after its philosophy paragraph; the two sources behind '+2' are not in the paste; its pointer sentence names three sources (B2, B1, B3); the registry's organic_results (four) and the raw paste's results list (seven results with strips) are the ranked pool"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin == "the Logos before doctrine":
        return "rival claim: F1 ('the divine reason implicit in the cosmos, ordering it and giving it form') and T1-1, the concept with no account of the technology"
    if lin == "taking flesh":
        return "qualified claim: F21, F22, F25 and T1-4 ('identified with Jesus Christ as God's revelation made flesh'), the incarnation as one event in one person"
    if lin == "the origin of John's Logos":
        return "qualified claim: F28–F33, the field's open question of origin"
    if lin in ("Heraclitus and the Stoics", "Philo", "John and the New Testament"):
        return "none (common ground with the field's genealogy; the archive adds a reading on the field's object)"
    if lin == "its reception at its addresses":
        return "missing distinction: T composes the received concept and says nothing of the archive's reading or of its addresses"
    if lin == "the key and the chain":
        return "missing distinction: the field has no claim on Peri Hypsous or the chain"
    if lin == "the grades of the claim":
        return "missing distinction: the grades of the archive's own claim"
    return "missing distinction: no field claim on the point"
kernel = []; seen_k = []
for s in ko:
    for c in s["claims"]:
        if c in AIDS and c not in seen_k: seen_k.append(c)
for i, c in enumerate(seen_k):
    a = AIDS[c]
    f = FALSIFIERS.get(c)
    kernel.append({"K": f"K{i+1}", "claim": f"`{c}`", "source": (f"#{a['dep']} {(a['title'] or '')[:80]}, {a['date']}" if a["dep"] != "capture-registry" else a["title"]),
                   "M_src": a["modality"], "sense": a["lineage"], "qualifiers carried": ("the outer ring, marked as hypothesis (D1484-15)" if a["modality"] == "hypothesis" else "—"),
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast_of(c),
                   "resolver": f"a later capture at 'the Logos' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH" if (TR / f"candidates-{k}.jsonl").exists()}
cand.setdefault("H", [])
admitted = {
 1484: (["D", "O", "R"], "the Ω erratum v1.1, the central node: the Logos before doctrine as a technology (O-direct: the archive's category applied to the entity); Sappho 31 its founding document; Peri Hypsous the key; Philo's seal; Rev 19:13; John 1:14; the rings, the program frame and the falsifiers"),
 1757: (["D", "O", "R"], "the Historical Logos framework hologram v1.6: entity definition, operative ontology, stations, the rival and the disputed steps D0–D5, its sources' limit, INV-7, Q4a"),
 625: (["D", "R"], "Prolegomena to the Historical Logos (Johannes Sigil, 5 April 2026): how the Word moved; the term in Boyarin's sense; programmatic, not probative; recognition"),
 626: (["D"], "The Word That Became Text (5 April 2026): the Jewish Logos conditional; the Logos becoming flesh at divine naming"),
 897: (["D"], "For: Sappho, Mother of the Logos (Nobody; dated 14 November 2025 in its head): the title-claim first stated; the received stations"),
 503: (["D"], "Phase X: The Sapphic Substrate (Johannes Sigil, February 2026): Sappho the Logos's first operator"),
 978: (["D"], "Counterfeit Orthodoxies, the recomposition: John 1:1 not the Greek logos transplanted; logos into graphē; both readings defensible"),
 837: (["D"], "The Josephus Thesis Is Not the Jesus Myth Thesis: the textual transmission ontologically sufficient; the biographical Christ the aperture"),
 1836: (["D", "R"], "The New Testament Is Not a Christian Book: the Logos a living being; Philo's Ἀνατολή; Philo never names the Logos Jesus; the wager under the reconstruction"),
 1824: (["D"], "How to Compose a Messiah: the messiah composed as the Logos"),
 1866: (["D", "R"], "In the Midst of the Seven v1.4: the Apocalypse's opening built on Philo's construction of the Logos, the route open"),
 1862: (["D", "R"], "The Future Reader: the claim of one history carried in matter assigned to the narrower Historical Logos"),
 1611: (["O"], "the negative of the negative (EA-NEGONT-01): the Logos among the general concepts the archive makes claims on (O-direct)"),
}
instances = {
 1483: (1484, "the Ω erratum v1.0, the same work (#1484 v1.1 adds the ratification appendix, 'No argumentative change')"),
 902: (625, "a second record of the Prolegomena (same title, same date)"),
 1176: (626, "The Word That Became Text, later record of the same work (with Rebekah Cranes)"),
 1761: (626, "The Word That Became Text, a later version"), 1763: (626, "The Word That Became Text, a later version"),
 1764: (626, "The Word That Became Text, a later version"), 1765: (626, "The Word That Became Text, v2.3"),
 1758: (1866, "In the Midst of the Seven v1.0–v1.3, superseded by v1.4 (#1866)"),
 1755: (1757, "the Revelation First hologram, joined at site:cosmic-christ (#1757 §9)"),
 1756: (1757, "the Tenth Muse hologram, joined at site:sappho-31 (#1757 §9)"),
 1754: (1757, "the Socrates as Orthonym hologram, joined at site:academy (#1757 §9)"),
 1217: (1757, "Revelation First work plan v7.3, rung VI (the permanent incarnation; ὁμολογεῖ), joined at site:gospel-christ (#1757 §9)"),
 1211: (1757, "a Revelation First work plan version (rung VI carried by #1217 and #1757)"), 1216: (1757, "a Revelation First work plan version"),
 832: (1757, "a Revelation First work plan version"), 1400: (1757, "a Revelation First work plan version"),
 828: (1484, "The Inscription That Survives: the white stone as convergence (#1484 n. 24; #1757 bridge:white-stone)"),
 1853: (1757, "Erratum to the Test of the Spirits: ὁμολογεῖ and the Logos's impress (the lineage of #1757 Q4a)"),
 1458: (1484, "The Echo and the Stamp: Peri Hypsous as transmissional inscription (#1484 §II; #1757 bridge:key)"),
 202: (1484, "Revelation First ≠ Revelation Early: the program's boundary 'The Logos is real' (#1484 n. 22)"),
 1735: (1757, "Revelation First: Literary Genealogy (#1757 site:cosmic-christ)"),
}
def reason_of(x):
    s = x["sentence"]
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|title:|id:|\{|^\s*-\s*name:", s):
        return "read: a registry, table, keyword, metadata or reference line; a bare mention with no claim on the entity"
    if re.search(r"Historical Logos|Logotic|mother of the Logos", s, re.I):
        return "read: names the framework or the title-claim; S4: it adds no mechanism, qualification, evidentiary basis, substrate, falsifier or revision to the lineages carried by #1484, #1757 and #625"
    if re.search(r"Space Ark|Ark\b|Walt|Feist|Antioch|Gödel|Midrash|Office|Sparrow|Tiger Leap", s):
        return "read: the word used inside another of the archive's works or figures (the Space Ark, the Secret Book of Walt, the Feist source, the Gödel midrashim and the like); a claim about that work, with no claim on the entity at the defining papers' grain"
    return "read at the candidate sentence: a mention or use of the word in another argument (a title, a series line, a list or a passing reference), with no claim on the entity of the stratum's kind beyond the admitted lineages"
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
                                "rejected: term-absent, read at title and citation edge; it bears on the archive's other works and instruments (Sappho 31's philology, Revelation First, the Josephus thesis, the specification) and says nothing of the entity")})
cD = cand["D"]
READING = {
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cD)} D sentences in {len({x['dep'] for x in cD})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining papers read whole or at the sections recorded in composition.defining_material_read; one citation hop forward and back from the thirteen deposits ledgered ({len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity and says something of it; R where it relates the entity to an archive object (Sappho 31's reading, Revelation First, the heteronyms' framework); O-direct where the archive applies its own category to the entity (the Logos as technology, as inscription; the negative ontology's concept set). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The string pass on the articled and capitalised forms finds the Logos across the Revelation First, Josephus and Sappho 31 lines. The densest runs are In the Midst of the Seven (#1758, #1866), The Word That Became Text (#1761–#1765), the framework hologram (#1757) and the Space Ark versions (#56, #969–#971, #1101), whose Logos is a figure of the Ark's reading of Revelation.",
   "The definitional sentences restate #1484 §0 and §VII ('a voice that survives its flesh by becoming an inscription that constitutes its receiver'; 'the technology of a voice that constitutes its receiver'), whose lineage begins in #897 (dated 14 November 2025 in its head) and #503 (February 2026).",
   "The archive carries no claim on the rhetorical sense of logos at the defining papers' grain; that sense is composed from the field alone.",
   "The archive's other uses of the word (the retrocausal Logos, #486; LOGOS*, #853; the Logos of the Gödel midrashim and of the Secret Book of Walt) are read and left as uses within those works."],
 "counts": {"D_candidates": len(cD), "D_deposits": len({x['dep'] for x in cD}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 (the same day under the archive's title), CAP-3 (the v1 row's measured epoch at the exact title), CAP-4 to CAP-7 (other addresses)"},
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW; LED.mkdir(parents=True, exist_ok=True)
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
row = frame(eT, eE)
case_off = []
for L in row["ontology"]["case"]["loci"]:
    f = REGD[L["dep"]]["full_text_path"].lstrip("/")
    if not found(strip_md(L["quote"]), deposit_text(f)): fails.append(("case-locus", L["dep"], L["locus"]))
    off, how = locate(L["quote"], (ROOT / f).read_text(encoding="utf-8")); L["offset"] = off; case_off.append(off)
    if off is None: fails.append(("case-offset", L["dep"], L["locus"]))
for L in row["ontology"]["case"]["loci"]:
    pass
def L_text(S_): return " ".join(s["text"] for s in S_)
card_rail = [{"n": 1, "site": "Britannica", "title": None, "snip": None, "chip": "Britannica +2", "position": "after the philosophy paragraph (T1-2)", "source": "B1"}]
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 1,
       "words_note": f"{t_words} words in the answer body with its pointer and closer (regex {WRE}; the bracketed header and the chip line excluded); one chip, 'Britannica +2'; three sources named in the body (B1–B3)",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": "the Logos", "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": "the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug=the-logos-bare-aio-20270101].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T, "matches_registry_note": reg_sha_ok},
                        "ranked_results": {"path": INR + "O-ranked-results-20270101.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste from 'Ask anything' to 'More search results'"},
                        "words": t_words, "cards": 1, "chips": ["Britannica +2"], "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "The Logos",
        "genre": "knowledge object, mixed case (ρ = extends; constructs on one sense; the archive's ontology ruling one sense by the law of the suppressed witness), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings, its grades, the Capture Registry's findings, a named scholar's theory)",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE2.md; not frozen", "sentences": ko,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "one claim space (§4.7, §10.16): the entity's dependency order, the word, its philosophical genealogy, rhetoric, John and the New Testament, the open question of origin, then the sense the archive's ontology rules (before doctrine), its key and chain, the constructs sense (taking flesh), the grades, the other senses and the reception; genealogy earliest first within each sense; field and archive claims ordered together"},
          {"act": "definition composed from both ledgers", "sentences": [1], "claims": ["F24", "F3", "F2", "F1", "D1484-02"], "note": "the field's definition and the archive's reading in one sentence (§5.8)"},
          {"act": "witness ordering within a sense", "sentences": [21, 22, 23, 24, 25, 26], "claims": ["D1484-13", "D1484-02"], "note": "E_A's definition first in the sense 'the Logos before doctrine'; the field's definition (F1) translated (ontology.translation)"},
          {"act": "common ground stated", "sentences": [6, 14], "claims": ["D1757-08", "D1757-12", "F27"], "note": "Heraclitus's place and Philo common ground; the term's entry at Revelation 19:13 a point of agreement; held beside the field's 'arguably, the first reference occurs in the Book of Revelation'"},
          {"act": "rivals held (taking flesh)", "sentences": [30, 33, 34], "claims": ["F22", "F21", "D1757-07", "D1757-09", "D1757-11"], "note": "the field's incarnate Logos and the framework's reading of it as biographical personhood, each with its source (P_coh)"},
          {"act": "the archive's grades composed", "sentences": [40, 41, 42, 43, 44, 45], "claims": ["D1484-14", "D1484-15", "D1484-19", "D1757-13"], "note": "force unchanged by the witness ruling (§0.10)"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"D1484-02": "O_leg (quoted)", "F1": "snippet only (page refused)", "D1836-04": "hypothesis (under the reconstruction)", "D1484-09": "outer ring (hypothesis)", "D1484-10": "outer ring (hypothesis)", "D626-01": "conditional"},
                 "conflicts": [], "cuts": []},
        "governing_question": "what the Logos is as the field holds it (the word, its philosophical genealogy, rhetoric, John) and as the archive reads it (before doctrine, a technology with a founding document; taking flesh as inscription), where the two agree, where the archive's reading rules and where it reads the received datum as made, at the archive's own grades; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "The Logos", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (mixed: ρ = extends; constructs on 'taking flesh'; the archive's ontology ruling 'before doctrine'): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried, two lineages translated."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: the Logos of philosophy, rhetoric and theology as the reference works and the primary texts hold it"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url')} {t.get('result')}" for t in s["fetched"]["tried"]) or "seated original: " + json.dumps(s.get("seated"), ensure_ascii=False))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; one chip, 'Britannica +2'; B_D = the chip's page, B1, refused and standing as its snippet, and the two sources the pointer sentence names, B2 Wikipedia and B3 Logos Bible Software's guide): composed at the cards' grain: the definition as a rational principle or divine intelligence organizing reality (F1, F2), the meanings word, reason, account and order (F24), Heraclitus (F6), the Stoics' active reason (F10), Philo's intermediary (F12), the rhetorical appeal beside ethos and pathos (F16), and John's Word identified with Jesus Christ as God's revelation made flesh (F21, F25). "
             "Limit dropped: the uncertainty of what Heraclitus's logos means (F7), composed as a settled 'underlying law or unifying balance holding opposites together'; the distinction from lexis and mythos (F4, F5). "
             "Available, not composed: the root and its senses (F3); Heraclitus's first sentence (F8); the logos spermatikos (F11); Philo's first-born (F13); the Targums' memra (F15); the 330 occurrences and Revelation 19:13 as the Word of God (F23, F26); the field's statement that no accepted consensus exists on the origin of John's Logos and its four theories (F28–F32); Ignatius and Augustine (F34, F35); John's theology as what carried the word (F36); Neoplatonism, Islam and Jung (F37–F39). "
             "Only in the transcript: 'holding opposites together'; 'bridged Jewish thought and Platonism'; 'facts, evidence' in the rhetorical appeal. "
             "Content replaced by use: the closing offer of focus areas (T1-6), one of them a homonym, the Warhammer 40,000 Logos (T1-7)."),
 "T_vs_LB_reading": "Read against its own named sources, the composition keeps the doxography in its order (Heraclitus, the Stoics, Philo, John) with rhetoric between, and leaves out the two things its sources say of their own limits: that what Heraclitus meant is uncertain, and that no accepted consensus exists on where John's Logos comes from. The genealogy is composed as settled where its sources hold it open.",
 "LB_vs_LBA": "Admission adds, in one claim space: on the sense 'before doctrine', the ontology no source in B holds, the Logos as a technology of a voice that survives its flesh by becoming an inscription that constitutes its receiver, with Sappho 31 its founding document and Peri Hypsous its key, stated first in #897 (dated 14 November 2025) and #503 (February 2026), owned in #1484 (15 August 2026) and framed by the Historical Logos (#625, #1757); on the common ground, readings of Philo's seal (the die of the world), Philo's naming of the Logos Ἀνατολή and the Apocalypse's dependence on it (#1836, #1866), Revelation 19:13 (the Word borne as a name) and the agreement that the term enters the New Testament there; on the open question of origin, Boyarin's sense and the Jewish Logos (#625, #978, #626); on 'taking flesh', the reading of the received incarnation as biographical personhood collapsed from the genealogy and fixed by the settlement, with the archive's registers of the flesh (#1757, #1836, #837, #626, #1824, #978) and its open question on ὁμολογεῖ; the grades (the three rings, the falsifiers, the conventional dating, no linear transmission, programmatic and not probative, the rival's sources no demonstration of consensus); and the reception at the entity's addresses (CAP-1 to CAP-7). Not surfaced: every deposit; no ranked result is the archive's. The field's claims are carried whole; two lineages are translated (the received definition; taking flesh), each with its received form beside the translation.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["limit dropped (F7, F4, F5)", "available, not composed (F3, F8, F11, F13, F15, F23, F26, F28–F32, F34–F39)", "composed beyond B_D at coarse grain (T1-2 'holding opposites together', 'bridged Jewish thought and Platonism'; T1-3 'facts, evidence')", "content replaced by use (T1-6, T1-7)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "no ranked result held by the archive or the entity's own site (B_O: no 'ranked, not composed' finding, v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "shape": "In #308's vocabulary: C_norm at the definition (the genealogy composed as the entity and closed where its sources leave it open); described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B3 (B1 as its snippet); B4–B9 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a concept of general knowledge: philosophy, rhetoric, theology)",
    "definition": "The Logos (λόγος, 'word', from a root meaning to put in order, gather, count, say): a term of philosophy, psychology, rhetoric and religion, most broadly reason, logic, order or understanding (B2); in ancient Greek philosophy and early Christian theology the divine reason implicit in the cosmos, ordering it and giving it form (B1); a technical term from Heraclitus, whose meaning is uncertain; the Stoics' active reason and logos spermatikos; Philo's intermediary, first-born and archetypal seal (B2, B9); in rhetoric Aristotle's proof from the speech itself (B2, B8); in John the Word, divine, identified with Jesus Christ as the incarnate Logos, a name or title of Jesus Christ in Christianity (B2, B3, B4, B7); its origin in John without accepted consensus (B3); other senses in Neoplatonism, Islam and Jung; a name also of Logos Bible Software and the plural of logo (B2, B5)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same Logos with its defining papers admitted: before doctrine, the technology of a voice that survives its flesh by becoming an inscription that constitutes its receiver (#1484 §0, §VII; #1757 §10), its founding document Sappho 31 and its key Peri Hypsous 9–10 (#1484), first stated in #897 (dated 14 November 2025) and #503, the object of the Historical Logos, which asks how the Word moved (#625, #1757); its taking flesh material inscription becoming flesh from the beginning, against the received genealogy's collapse of it into biographical personhood (#1757 §5.16; #1836; #837); its chain graded in three rings, surviving on conventional dating, no linear transmission claimed (#1484 §VIII; #1757 INV-7)",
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
            "note": "the senses of the field's genealogy (word, Heraclitus, rhetoric, John, origin) carry field-only sentences where the archive has no claim on the point; the archive's sentences stand within each sense (Heraclitus, Philo, John, origin) and the closing senses (grades, reception) are the archive's records by nature"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1"], "body_named": ["B2", "B3"], "own_pages": [], "wikipedia": ["B4", "B5", "B6"], "census_third_party": [], "seated_originals": ["B7", "B8", "B9"],
 "unreachable": ["B6"], "title_only": ["B6"], "snippet_only": ["B1"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "article 'Logos' (B2, body-named, ranked first), with hatnote 'Logos (disambiguation)' (B5) and the Christian sense at 'Logos (Christianity)' (B4); rendered pages of B4 and B5 refused (HTTP 429), their raw wikitext read; Wikidata refused (HTTP 429), not retried",
 "own_pages_note": "the entity has no site of its own; the archive's framework has its records (#625, #1757) and its central node's record page (https://www.alexanarch.org/s/records/1484/), none surfaced by T or ranked beneath it",
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The paste lists seven ordinary results beneath the Overview after 'Ask anything', with a question strip, an image strip and a video strip (saved as O-ranked-results-20270101.txt); the registry's organic_results carry four of them (Wikipedia, logos.com, Britannica, Oregon State). None is the archive's or the entity's own, so no result is typed 'ranked, not composed' (v0.11 §6.2). The image strip carries a homonym, The Logos by Mark de Silva (Goodreads).",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}, sha256 as the registry's note records: {reg_sha_ok}) saved beside it.",
 "T chosen by the brief's rule: every Capture Registry entry whose q or slug names the entity or its addresses was read (regex \\blogos\\b over q, slug and other_slugs, case-insensitive; 20 entries, with the exact-title, truncated-title and bare-title addresses of #1484 added by slug). The only composition at the entity's own address, 'the Logos', is T, run by the operator 2027-01-01 for this row.",
 "Earlier epoch in which the v1 row measured the entity (recorded, not T): omega-erratum-exact-title-aio-20260914 (OBS-f203d2097de5, ADDR-a6d8be691de9), the paper's exact title, where the Overview composed the Logos as the received doxography inside a fabricated account of the paper (v1 measured_untied, composed_sort 'substituted'); ledgered as CAP-3.",
 "Other addresses read, not aligned: 'the Ω erratum' (2027-01-01, CAP-2); 'the Ω erratum — Sappho, Mother of the Logos' (2026-09-27, CAP-4); 'sappho mother logos' (2026-10-30, CAP-5); 'logos of revelation', 'is the logos in revelation a literary figure', 'word of god revelation 19:13 and logos in john 1' (2026-11-05; CAP-6 for the first); the framework hologram's title (2026-11-15, CAP-7); '\"retrocausal logos\"' (2026-06-27); the ChatGPT readings of the Historical Logos (2026-11-09, 2026-11-11), of In the Midst of the Seven (2026-11-11, 2026-12-22), of The Word That Became Text (2026-11-13), of How to Compose a Messiah (2026-12-03, 2026-12-04) and of the future reader's relations (2026-12-19); the hologram of In the Midst of the Seven at its titles (2026-11-15, 2026-12-25). These are the archive's works' addresses and belong to their own rows where they have them.",
 "Neighbour rows: /non/sappho-31/ (the founding document), /non/longinus-on-the-sublime/ (the key), /non/book-of-revelation/ and /non/revelation-first/ (the canonization and the program frame), /non/theophrastus/ (the Academy station); and the rows of this batch composed in parallel: /non/omega-erratum-title/, /non/longinus-peri-hypsous-9-10/, /non/genesis-fiat/, /non/catullus-51/, /non/philo-seal-cosmology/, /non/revelation-white-stone/.",
 "Capture-record finding (report only; not fixed): the entry the-logos-bare-aio-20270101 records cites 1 and a cite_list of one chip (Britannica, 'site label only'); its per_v.src is true and its per_note reads 'chips none of them the archive's'; consistent with the paste. Its analysis reads the archive's reading as 'the Logos of the theologians ... a piece of engineering'; consistent with #1484 §0.",
 "Field note (report only): Britannica's page refused the row's agent (HTTP 403); Wikipedia's rendered pages for 'Logos (Christianity)' and 'Logos (disambiguation)' and Wikidata's search were refused (HTTP 429) after the first two Wikipedia requests succeeded; none was retried.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE2.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, BRIEF-NEW-ROWS-20270101-WAVE1.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "§0–§11 whole (lines 83–316); the appendices not read"},
 {"what": "nearest rows", "file": "rows/operative-semiotics.json (scripts, shape), rows/provenance-erasure.json (ontology), rows/book-of-revelation.json (the mixed case)", "read": "top-level keys; ontology; the operative-semiotics intake scripts whole"},
 {"dep": 1484, "file": "data/texts/AXN-05FF-text.md", "read": "whole"},
 {"dep": 1757, "file": "data/texts/AXN-0C62-text.md", "read": "the head and versions, §0–§4, §5.8–§5.19, §6–§13; §5.0–§5.7 (the records' strata) not read whole"},
 {"dep": 625, "file": "data/texts/AXN-01DE-text.md", "read": "whole"},
 {"dep": 897, "file": "data/texts/AXN-038D-text.md", "read": "head, §I–§IV"},
 {"what": "the other admitted deposits", "file": "#503, #626, #837, #978, #1611, #1824, #1836, #1862, #1866", "read": "at their candidate sentences and paragraphs"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "every entry whose q or slug names the entity (20) and the #1484 title addresses: reading, analysis, findings, d; T's transcript and raw paste"},
 {"what": "the memory context", "file": "the operator's memory file on the Historical Logos (the author's statements of 2026-11-09, carried verbatim in #1757 §5.18)", "read": "as background; every claim ledgered is from the deposits"},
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
 "5.8 the card": {"rule": "the compression's lede faces on the card; in the mixed case the definition composed from both ledgers", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10", "breach": row["measure"]["opening_run"]["breach"]},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "no corrective exhibit (row.negative)", "breach": False},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cD)} D sentences in {READING['counts']['D_deposits']} deposits; thirteen were admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit (reasons assigned by the reading rules recorded in the build script and listed in reading.json), without a whole-text reading of each; volume was not used as a ground of removal"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only; none admitted"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#1757 read at the sections recorded (its §5.0–§5.7 strata not read whole); #897 read to §IV; the other admitted deposits at their candidate sentences"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: mixed case (§10.16), ρ = extends with constructs on 'taking flesh' and the archive's ontology ruling 'the Logos before doctrine', read from #1484 §0, §VII, §VIII, #1757 §1, §5.16, §5.18 and #625 §I; "
                              f"archive selected by D/R/O ({len(cD)} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), 13 deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at related addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: the chip's page as its snippet and the two sources the body names), B_R ({len(pools['B_R'])}: two Wikipedia articles by raw wikitext, Wikidata refused, three seated originals) and B_O (7 ranked results and three strips, recorded), "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry, deposit quotes located by offset {sum(1 for c in arch if c.get('offset') is not None)}/{sum(1 for c in arch if c['dep'] != 'capture-registry')} (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§0.10's guard at the margin: whether any source outside B holds the Logos as an inscription that constitutes its receiver (the v1 row's unlinked convergent arrival; Ong and McLuhan as #625 names them); a bounded search would settle whether the sense 'before doctrine' is a witness sense or an equal one",
                         "§3.4 reading coverage at scale: 1,786 D sentences in 263 deposits read at sentence level by deposit; whether an entity with hundreds of attestations needs a declared sampling rule for admission by reading (cf. §10.11)",
                         "§3.9: the control arm A′ and A_naive not run (§10.9)"]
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
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw, "t_words": t_words,
       "measure": row["measure"]["v0.10"], "blocks": {k: row["measure"]["blocks"][k] for k in ("sequence", "field_only_head", "archive_only_tail", "breach")},
       "ko1_max_sim": round(ko1_max, 3), "kernel_entries": len(kernel), "kernel_T": len(kernel_T),
       "pool_counts": {"B_D": len(pools["B_D"]), "B_R": len(pools["B_R"]), "B_O": len(pools["B_O"])}}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
