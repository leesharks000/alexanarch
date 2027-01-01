"""Build the /non row philo-seal-cosmology (2027-01-01) from claims.py, compose.py and frame.py: T's files, the two ledgers, the
traversal reading, the row, and verification.json. Every quote is checked against its saved text; every archive quote
is located by character offset in its deposit text. Adapted from intake/the-logos-20270101/scripts/build_row.py.
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, DEFINING, RULING

ROW = "philo-seal-cosmology"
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
(INTAKE / "sources" / "O-ranked-results-20270101.txt").write_text(ranked_txt, encoding="utf-8")
t_sha = sha(t_bytes)
T_body = T_STR.split("]\n\n", 1)[1]
t_words = wc(re.sub(r"\[chip: [^\]]*\]", "", T_body))
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, T_STR)]
for b in B_O:
    if b.get("snippet") and not found(b["snippet"], raw_s): fails.append(("B_O snippet", b["n"]))
reg_sha_ok = sha(raw) == RAW_SHA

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
           "surfaced_by_T": ([{"slug": SLUG_T, "as": {"B1": "chip 'Digital Commons @ Andrews University +2' (after T1-3, T1-4)", "B2": "chip 'Brill +3' (after T1-5, T1-6)", "B3": "chip 'Wikipedia +1' (after T1-7)"}[sid]}] if pool == "B_D" else []),
           "names_operator": "no" if (files or fids) else "unread", "names_archive": "no" if files else "unread"}
    if sid == "B1": ent["text_note"] = "the landing page read (title, author, citation); the PDF refused (HTTP 403, a bot check); the ranked snippet of the same PDF stands as the article's text (§3.1(a)), copied from the raw paste"
    if sid == "B3": ent["text_note"] = "the article refused (HTTP 429, rendered and raw); the ranked snippet of the same article stands as its text (§3.1(a)), copied from the raw paste"
    if sid == "B2": ent["text_note"] = "title-only and unreadable: the chip carries the site label only and no ranked result names the site"
    if origin == "seated_original":
        ent["seated"] = SEATED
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
field_claims["F2"]["marks"] = ["the PDF refused (HTTP 403): the ranked snippet of the same PDF stands as its text"]
field_claims["F3"]["marks"] = ["the article refused (HTTP 429): the ranked snippet of the same article stands as its text"]
field_claims["F30"]["marks"] = ["a limit the field states: the origin of matter not clearly stated in Philo"]
field_claims["F36"]["marks"] = ["the locus of #1484 §IV's unlocated gloss ('Philo glosses that grammar exactly: ὁ θεὸς λέγων ἅμα ἐποίει'), found in the seated De sacrificiis 65"]
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"],
         "B_O": [f"O{b['n']}" for b in B_O if isinstance(b["n"], int)]}
FIELD_LEDGER = {
 "row": ROW, "address": ADDRESS, "addresses": [ADDRESS], "extracted": "2027-01-01",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check; multi-part quotes joined by ' … ', each part checked)",
 "B_note": "The field in three pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's three chips, each a site label only: Digital Commons @ Andrews University (+2; McIver 1988, found by the ranked result of the same site: the landing page read, the PDF refused, HTTP 403, its ranked snippet its text), Brill (+3; no title and no ranked result: title-only, unreadable) and Wikipedia (+1; 'Philo', found by the ranked result: refused, HTTP 429, its ranked snippet its text). B_R: the Internet Encyclopedia of Philosophy and the Stanford Encyclopedia of Philosophy articles on Philo (both also ranked beneath T), Wikidata, and the field's primary texts in the original as the archive seats them (De opificio mundi 6, 16–20, 24–25, 34, 129, 134; De specialibus legibus 1.47–48; De migratione Abrahami 103; De plantatione 18; De sacrificiis 65). B_O: the nine ordinary results and the question strip beneath the composition, in order (field_by_origin.pool_ranked; never evidence of what the composition drew on); none is the archive's or the entity's own.",
 "lineage_note": "Lineages (§3.6): the reference literature; Philo and the method; the two-stage creation; the archetypal seal; the seal and its impressions; the powers as seals; the soul and the law; the texts of the doctrine.",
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
AIDS["D1484-01"]["marks"] = ["O_leg: a figural definition; quoted, never paraphrased (§4.4)"]
AIDS["D1484-10"]["marks"] = ["the paper's strata, carried at their own grades (§0.10: force unchanged)"]

# ---------------- KO and its checks ----------------
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [{"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO)]
link_fail = []
for s_ in ko:
    ls = [l for (pre, lst) in LINKS if s_["text"].startswith(pre) for l in lst]
    if ls:
        s_["links"] = [{"text": a, "href": h, "title": ti} for (a, h, ti) in ls]
        link_fail += [(s_["n"], a) for (a, h, ti) in ls if a not in s_["text"]]
def nums(cids): return sorted({s_["n"] for s_ in ko if set(cids) & set(s_["claims"])})
ko_sections = [{"para": i, "head": SENSES[i], "form": FORMS.get(i, "prose")} for i in sorted({s_["para"] for s_ in ko})]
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
    return {"title": "Philo's seal cosmology", **extra, "lede": {"text": "Philo's seal cosmology " + p["lede"][0], "claims": p["lede"][1]},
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
T_COMPOSED = ["F3", "F1"]
T_NOTE = {
 "F3": "the harmony of Hebrew scripture and Greek philosophy at coarse grain: 'Blending Middle Platonic philosophy with the Genesis creation narrative' (T1-1, T1-2)",
 "F1": "the cosmology as the frame of the answer ('In his philosophical cosmology', T1-1; 'Core Elements of Philo's Seal Cosmology'), at coarse grain; McIver's thesis (cosmology as the key to the thought-world) unstated"}
T_NOT = [k for k in BD if k not in T_COMPOSED]
alignment = {
 "rule": "a field claim of B_D counts as composed when T states it at its source's grain or coarser, in the body; B_R and B_O claims never count against T (§0.3; v0.11 §3.1)",
 "T1_cards_claims": BD, "T1_composed": T_COMPOSED, "T1_composed_note": T_NOTE, "T1_not_composed": T_NOT,
 "T1_outside_B_D": [
   "the whole doctrine at grain (T1-2 to T1-10): the readable B_D is two snippets and a landing page (B1, B3) and B2 is a site label, so the composition's account of the seal is held by no readable disclosed source; it is held in B_R, by the seated texts (Opif. 16–25, 34, 129, 134; Migr. 103; Plant. 18; Spec. 1.47–48) and the IEP and SEP articles, which never count against T (§0.3)",
   "'without directly mixing with matter' (T1-1): no field source ledgered states it; the nearest is the SEP's Radice on the powers keeping God transcendent despite acting on the world (F28)",
   "'even if the physical impressions are destroyed, the seal itself endures' (T1-7): the IEP holds it of the Forms (F23), Philo's Spec. 1.47 of the powers ('remaining as they were', F24); T composes it of a single physical seal and of God's essence",
   "'the Torah (Mosaic Law) as the written imprint of this same cosmic seal' (T1-9): force raised beyond any field source ledgered; the SEP holds the law of Moses 'sometimes said to be the Natural Law itself, and sometimes an image, eikôn, of it' (F34), without a seal",
   "'natural laws onto the physical elements (earth, water, air, and fire) and the concentric celestial spheres' (T1-10): the powers' stamping of qualities and shapes is Spec. 1.47–48's (F24, F25); the elements and the spheres are composed beside it from no ledgered source (the first ranked result's De vita Mosis elements, B_O n=1, is not evidence of what T drew on)",
   "the closer's 'Later impact (how early Christian thinkers adapted Philo's Logos and seal imagery)' (T1-11): an offered focus, content replaced by use"],
 "markers": "T carries three inline chips, each a site label with a count ('Digital Commons @ Andrews University +2', 'Brill +3', 'Wikipedia +1'), after the paragraphs on the two-stage creation, the archetypal seal and creation without diminishment; the six further sources behind the counts are not in the paste; the registry's organic_results (eight) and the raw paste's results list (nine results and a question strip) are the ranked pool"}

# ---------------- kernel ----------------
def contrast_of(a):
    lin = AIDS[a]["lineage"]
    if lin == "the die made cosmology":
        return "missing distinction: the field composes the doctrine as Philo's and has no claim on its place as a station of a chain of inscription"
    if lin == "the junction with Peri Hypsous":
        return "missing distinction: the field has no claim on On the Sublime or on the gloss as the withheld-executor construction"
    if lin == "the coin, the impress and the receiver":
        return "none (common ground: Plant. 18 and Migr. 103 are in the field's texts, F31, F17); the archive adds the reading of the one vocabulary and its receiver"
    if lin == "limits the archive states":
        return "missing distinction: the field has no claim on the doctrine as a model of transmission"
    if lin == "the grades of the reading":
        return "missing distinction: the grades of the archive's own reading"
    if lin == "its reception at its address":
        return "missing distinction: T composes the doctrine and says nothing of the archive's reading"
    if lin == "the two-stage creation":
        return "none (common ground with the field: the Jewish Timaeus, F7)"
    if lin == "the texts of the doctrine":
        return "none (a count in the field's own texts)"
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
                   "resolver": f"a later capture at '{ADDRESS}' ({eE['addr_id']}) on Google AI Overview, seated in the Capture Registry (§8.3)"})
kernel_T = [{"claim": k, "note": f"{field_claims[k]['claim']} — {KERNEL_T_NOTES}"} for k in T_NOT]

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH" if (TR / f"candidates-{k}.jsonl").exists()}
cand.setdefault("H", [])
admitted = {
 1484: (["D", "R"], "the Ω erratum v1.1, the defining paper and the v1 row's source deposit: §0 (the technology cosmologized at Alexandria; the interpretive ring, 'Strong, and readings'), §II (the scholarship's reach through Caecilius to Philo's Alexandria), §IV whole (the die made cosmology; the gloss; the three strata), §VII (the station), n. 20 (Opif. 16–25), the falsification conditions"),
 1757: (["D", "R"], "the Historical Logos framework hologram: §5.9 the fourth station, 'Philo: the die made cosmology'; §5.10 the bridges Philo → Peri Hypsous (conjectural) and Philo → the Apocalypse (argued); INV-7"),
 1765: (["D", "R"], "The Word That Became Text v2.3, I. The Lineage: the station restated (the Logos as seal, image and many-named firstborn)"),
 1836: (["D"], "The New Testament Is Not a Christian Book: De opificio mundi reads Genesis in the field of the Timaeus (Opif. 16–25)"),
 1866: (["D", "R"], "In the Midst of the Seven v1.4, §7a–§7b: Plant. 18 and the one vocabulary of coin and stamp; the press, the coin, the impress and the receiver; Migr. 103; the absences (no white stone, no new name)"),
 1812: (["D", "R"], "How to Write Matthew from Revelation, VI.6b: coin with image, stamp or seal in four sections of Philo; νόμισμα as Philo's word for what God's seal strikes; the reading marked"),
 1853: (["D", "R"], "Erratum to the Test of the Spirits, 3.1: Plant. 18, spirit, seal, impress and Logos in one sentence; the assay"),
 1486: (["D"], "The Signature Without the Name, the Corpus A census: the transmission-vocabulary families, σφραγ- 28"),
 1458: (["D"], "The Echo and the Stamp, XI.2: what Philo supplies (De opificio mundi, Spec. 1.64–65); Philo's model terminates in utterance; nothing in it requires writing"),
 1611: (["O"], "the negative of the negative (EA-NEGONT-01), §3 the row table: Philo's seal cosmology, interpretive ring, C, #1484, untied composition absent"),
}
instances = {
 1483: (1484, "the Ω erratum v1.0, the same work (#1484 v1.1 adds the ratification appendix, 'No argumentative change')"),
 1758: (1866, "In the Midst of the Seven v1.3, superseded by v1.4 (#1866); the same §7a–§7b"),
 1816: (1866, "Secret Works I, the gathering volume, carrying In the Midst of the Seven's §7a–§7b verbatim"),
 1764: (1765, "The Word That Became Text v2.2, the same lineage entry"),
 626: (1765, "The Word That Became Text (5 April 2026), the earlier version: 'Philo's De Opificio Mundi parallel' (a heading)"),
 1176: (1765, "The Word That Became Text, an earlier record: the same heading"),
 1761: (1765, "The Word That Became Text, a later version: the same heading"),
 1763: (1765, "The Word That Became Text, a later version: the same heading"),
 1756: (1484, "The Tenth Muse hologram: #1484's rings restated, Philo's seal cosmology in the interpretive ring"),
}
NOISE = {56, 969, 970, 971, 1101, 638, 636, 1594, 1605, 1815, 1569, 1575, 1572, 1658, 1767, 1592, 1737, 1741, 1823, 1824, 1829, 1833, 1841, 1842, 1843, 1845, 1854, 1858, 1862, 1865, 1867, 1868, 165, 29}
def reason_of(x):
    s = x["sentence"]
    if x["dep"] in NOISE and re.search(r"σφραγ|seal|Seal", s):
        return "read: a seal of another object (the sealed book, the sealed foreheads and the unsealed prophecy of Revelation; Theophrastus's seal-stone; the wax-and-seal figure of memory in Aristotle and Plato; an archive protocol's seal), with no claim on Philo's doctrine"
    if re.search(r"DOI|doi:|\|.*\||Keywords|keywords:|^#|title:|id:|\{|^\s*-\s*name:|Cambridge UP|Runia|Segal", s):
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
 "row": ROW, "pass": f"2027-01-01: D, R and O candidates read at sentence level, deposit by deposit ({len(cD)} D sentences in {len({x['dep'] for x in cD})} deposits; {len(cand['R'])} R in {len({x['dep'] for x in cand['R']})}; {len(cand['O'])} O-direct in {len({x['dep'] for x in cand['O']})}; no O-class); the defining paper read whole; one citation hop forward and back from the ten deposits ledgered ({len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the entity and says something of it; R where it relates the entity to an archive object (the chain of #1484, the Historical Logos stations, Revelation First's readings); O-direct where the archive applies its own category to the entity (the die made cosmology; the negative ontology's row). No O-class (traversal config classes_note).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted,
 "hop": {"from": sorted(admitted), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": r["lineage"], "instances": sorted({AIDS[c]["dep"] for c in r["claims"] if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": r["earliest"]} for r in rail],
 "observations": [
   "The string pass (config aliases: 'seal cosmology', 'archetypal seal', σφραγ-, sphragis, Philo within a sentence of 'seal', 'die of the world', 'Logos as seal/die', De opificio) finds the doctrine at #1484 §0, §IV, §VII and n. 20 (and #1483, its v1.0), the Historical Logos hologram's fourth station (#1757), The Word That Became Text's lineage (#1765 and its versions), and the Plant. 18 and Migr. 103 readings of In the Midst of the Seven (#1866, #1758, #1816), How to Write Matthew from Revelation (#1812) and the Erratum to the Test of the Spirits (#1853).",
   "Most σφραγ- hits are the seals of Revelation (5:1, 6:1–8:1, 7:2–4, 9:4, 10:4, 22:10) in the Space Ark versions, Revelation Last, the Score of the Testament and the Revelation First papers, and Theophrastus's seal-stone (De lapidibus 18) in the First Draft notebooks and Two Lists of Stones (#1592); these are other objects and were read and left.",
   "The Historical Logos hologram names #1486 and #1496 as the station's records; #1496 (the Suppression Map) was read at its Philo locus (Quis heres 249–266) and bears on the Sapphic operator in Philo, not on the seal doctrine; it is a hop candidate and not admitted.",
   "The archive carries no claim on the powers as seals (Spec. 1.47–48) or on the two-stage creation beyond #1836's sentence and #1484's reading; those senses are composed from the field alone."],
 "counts": {"D_candidates": len(cD), "D_deposits": len({x['dep'] for x in cD}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "H_term_absent": sum(1 for x in cand["H"] if not any(y["dep"] == x["dep"] for k in "DRO" for y in cand[k])),
            "deposits_admitted_ledgered": len(admitted), "deposits_instances_S4": len(instances),
            "deposits_not_admitted": len({x["dep"] for x in not_admitted} - set(instances)),
            "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"), "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity's reception, ledgered beside the deposits: CAP-1 (T), CAP-2 (the v1 row's measured epoch at the paper's exact title), CAP-3 and CAP-4 (the corpus's relation to Philo, 26 December 2026)"},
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
card_rail = [{"n": i + 1, "site": c["site"], "title": None, "snip": None, "chip": ch, "position": pos, "source": sid}
             for i, (c, ch, pos, sid) in enumerate(zip(eT["cite_list"], CHIPS,
                 ["after the paragraph on the two-stage creation (T1-3, T1-4)", "after the paragraph on the Logos as the archetypal seal (T1-5, T1-6)", "after the paragraph on creation without diminishment (T1-7)"],
                 ["B1", "B2", "B3"]))]
row["objects"] = {
 "T": {"path": INR + f"T1-{SLUG_T}.txt", "sha256": t_sha, "words": t_words, "cards": 3,
       "words_note": f"{t_words} words in the answer body with its closer (regex {WRE}; the bracketed header and the chip lines excluded); three chips, each a site label with a count (B1–B3); no source named in the body",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"], "entry": SLUG_ENTRY},
       "transcripts": [{"witness": "paste", "address": ADDRESS, "slug": SLUG_T, "addr_id": eE["addr_id"], "obs_id": eT["obs_id"], "axn": eT.get("axn"),
                        "date": "2027-01-01", "surface": "Google AI Overview", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": f"the registry's transcript string (data/EA-WG-CAPTURES-01.json, entries[slug={SLUG_T}].transcript), UTF-8, saved byte-identical as T1",
                        "raw_paste": {"path": INR + f"T1-raw-{SLUG_T}.txt", "sha256": sha(raw), "copied_from": RAW_T, "matches_registry_note": reg_sha_ok,
                                      "note": "the registry's note: 'location line removed'; the paste's footer location line was cut at intake (no location personalization in the answer or the results; this T is not among the three seated with personalization cut)"},
                        "ranked_results": {"path": INR + "sources/O-ranked-results-20270101.txt", "sha256": sha(ranked_txt.encode("utf-8")), "note": "the raw paste from 'Ask anything' to 'More search results'"},
                        "words": t_words, "cards": 3, "chips": CHIPS, "source_panel": "none in the paste", "card_rail": card_rail, "claims": t_claims, "path": INR + f"T1-{SLUG_T}.txt"}]},
 "KO": {"title": "Philo's seal cosmology",
        "genre": "knowledge object, equal case (ρ = extends), under EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings, attribution beneath each sentence by claim id (§4.5); sources named in the prose only where the holder is part of what is said (the archive's readings and grades, the Capture Registry's findings, a named scholar's reading); the wiki layer (§4.14): headings and forms by paragraph group, embedded links to the field's sources and the seated texts, images from Wikimedia Commons where their file pages could be read",
        "status": "composed 2027-01-01 under v0.10 on BRIEF-NEW-ROWS-20270101-WAVE3.md; not frozen", "sentences": ko,
        "sections": ko_sections, "images": IMAGES,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "one claim space (§4.7): the entity's dependency order, the author and method, the two-stage creation, the archetypal seal, the impressions, the powers, the soul and the law, the texts (a list), then the archive's reading, its junction, its extension along Philo's vocabulary, its grades and limits, and the reception; field and archive claims ordered together by dependency and genealogy"},
          {"act": "definition composed from both ledgers", "sentences": [1], "claims": ["F4", "F5", "F14", "F22", "D1484-02"], "note": "the field's doctrine and the archive's reading in one sentence (§5.8)"},
          {"act": "common ground stated", "sentences": nums(["F7", "D1836-01", "D1866-01", "D1866-06"]), "claims": ["F7", "D1836-01", "D1866-01", "D1866-06"], "note": "the Jewish Timaeus held by the field and the archive; Plant. 18 and Migr. 103 in the field's texts and in the archive's readings"},
          {"act": "an unlocated quotation located", "sentences": nums(["F36", "D1484-07"]), "claims": ["F36", "D1484-07"], "note": "#1484 §IV quotes Philo's gloss without a locus; the field's seated text holds it at Sacr. 65"},
          {"act": "the archive's grades composed", "sentences": nums(["D1484-03", "D1484-10", "D1484-15", "D1757-04", "D1458-02"]), "claims": ["D1484-03", "D1484-10", "D1484-15", "D1757-04", "D1458-02"], "note": "force unchanged (§0.10)"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"D1484-01": "O_leg (quoted)", "F2": "snippet only (PDF refused)", "F3": "snippet only (page refused)", "D1484-09": "self-description (not settled)", "D1812-02": "a reading, with no count behind it (D1812-03)"},
                 "conflicts": [], "cuts": []},
        "governing_question": "what Philo's seal cosmology is as the field holds it (the doctrine in Philo's texts and the reference literature: the two-stage creation, the Logos as the archetypal seal, the impressions, the powers, the soul and the law) and what the archive adds on it (the die made cosmology, the junction with On the Sublime, the coin and the receiver), at the archive's own grades; mechanics, never motive"},
 "P": mkP(P, {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in one claim space; it faces on the card",
              "status": "composed 2027-01-01 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2027-01-01 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Philo's seal cosmology", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2027-01-01 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": ([{"Card": f"{s[0]} {s[3][:90]}", "Snippet": "\"" + [c for c in field_claims.values() if c['source'] == s[0]][0]["quote"][:160] + "\""} for s in SOURCES if any(c['source'] == s[0] for c in field_claims.values())]
                   + [{"Card": f"#{d} {REGD[d]['title'][:80]}", "Snippet": "\"" + strip_md([c for c in arch if c['dep'] == d][0]["quote"])[:160] + "\""} for d in sorted(admitted)]
                   + [{"Card": f"Capture Registry — {s}", "Snippet": "\"" + [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:160] + "\""} for s in cap_slugs]),
          "note": "L(B ∪ A), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by lineage at render (§5.2)"},
}
row["objects"]["P"]["body_words"] = pw
row["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row["objects"]["P"]["entity"] = f"Composed in one claim space (equal: ρ = extends): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried, composed as received."
row["objects"]["P"]["rail"] = rail
row["objects"]["P_B"]["body_words"] = pbw
row["objects"]["P_B"]["rail"] = rail_B
row["objects"]["P_B"]["entity"] = "the field's entity: Philo's doctrine of the archetypal seal as Philo's texts and the reference works hold it"
row["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url')} {t.get('result')}" for t in s["fetched"]["tried"]) or "seated original: " + json.dumps(s.get("seated"), ensure_ascii=False))[:400], "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row["field_claims"] = field_claims
row["field_sources"] = FIELD_LEDGER["field_sources"]
row["ledger"] = {"archive": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/ledger-archive.json", "field": f"datasets/negative-of-the-negative/v2/ledgers/{ROW}/field.json",
                 "selection": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/", "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
                 "intake": INR, "audit": None}
row["delta"] = {
 "T_vs_LB": ("At the address (one answer, Google AI Overview, signed out, incognito, 1 January 2027; three chips, each a site label with a count; B_D = B1, McIver 1988, readable as its landing page and its ranked snippet, the PDF refused; B2, Brill, title-only and unreadable; B3, Wikipedia 'Philo', refused and standing as its ranked snippet): "
             "composed at the cards' grain: the harmony of the Hebrew scripture and Greek philosophy (F3, as 'Blending Middle Platonic philosophy with the Genesis creation narrative'), and the cosmology as the frame (F1). "
             "Available, not composed: McIver's thesis, cosmology as the key to the whole thought-world (F1 at its grain), and its basic aspects, creation and God's nature (F2). "
             "Composed beyond the readable B_D, at grain: the whole doctrine (T1-2 to T1-10), the two-stage creation, the architect, the Logos as the idea of ideas and the archetypal seal, the wax, the seal that stamps without loss, the soul stamped by the Logos and the powers as seals; B_R holds each of these (the seated texts and the IEP and SEP), and B_R never shows what the composition had (§0.3). "
             "Force raised: the Torah as 'the written imprint of this same cosmic seal' (T1-9), where the field holds the law of Moses as the Natural Law or its image, without a seal (F34); the surviving seal of a single physical seal composed as God's undiminished essence (T1-7), where Philo's seal-image is of the powers (F24) and the IEP's endurance is of the Forms (F23). "
             "Only in the transcript: 'without directly mixing with matter'; the elements and 'the concentric celestial spheres' as what the powers stamp. "
             "Content replaced by use: the closing offer of focus areas (T1-11)."),
 "T_vs_LB_reading": "Read against its disclosed sources, the composition carries the doctrine at a grain none of its readable chips holds, and its grain is the grain of Philo's texts and the two encyclopedias (B_R): the two-stage creation, the idea of ideas, the seal and the wax, the powers. Two of its statements go past every field source ledgered: the Torah as the seal's written imprint, and the seal's endurance made God's.",
 "LB_vs_LBA": "Admission adds, in one claim space: the reading of the doctrine as the station at which the Logos 'becomes the seal by which the world is stamped' (#1484 §0), the die of the world at which the Greek critic's stamp and the Hebrew scripture's word are one system (#1484 §IV, §VII; #1757 §5.9; #1765); its junction with On the Sublime, the seal as that treatise's ἀποτύπωσις at the scale of Genesis and Philo's gloss λέγων ἅμα ἐποίει as the withheld-executor construction from the divine side, the gloss located by the field's seated text at Sacr. 65, the pathway to the treatise left conjectural (#1484 §IV; #1757 §5.10); the extension along Philo's own coin-and-stamp vocabulary to the receiver of the impress (#1866 §7a–§7b; #1812; #1853), with the bridge from Philo to the Apocalypse an argued dependence (#1757); the reading's grades, the interpretive ring, three strata, falsified at each named text (#1484 §0, §IV, Falsification Conditions); its limits as a model of transmission (#1458 XI.2; #1866 7b.1); the archive's count of the seal family in twelve treatises (#1486); and the reception at the entity's address and earlier (#1611; CAP-1 to CAP-4). Not surfaced: every deposit; no ranked result is the archive's. The field's claims are carried whole, each composed as received.",
 "alignment": alignment,
 "absence_typology": {"T_vs_LB": ["available, not composed (F1 at its grain, F2)", "composed beyond the readable B_D at grain, held in B_R (T1-2 to T1-10)", "force raised (T1-9 the Torah as the seal's written imprint; T1-7 the seal's endurance made God's)", "only in the transcript (T1-1 'without directly mixing with matter'; T1-10 the elements and the celestial spheres)", "content replaced by use (T1-11)"],
                      "LB_vs_LBA": ["not surfaced (every archive deposit)", "no ranked result held by the archive or the entity's own site (B_O: no 'ranked, not composed' finding, v0.11 §6.2)"]},
 "ranked_not_composed": [],
 "shape": "In #308's vocabulary: C_norm at grain (the received doctrine composed whole, its place as the archive's station absent); described of the output only (§6.3).",
 "pools_note": "T against L_F(B_D): B1–B3 (B1 as its landing page and snippet, B2 unreadable, B3 as its snippet); B4–B7 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O never stands as evidence (v0.11 §3.1)",
}
row["kernel"] = kernel
row["kernel_T"] = kernel_T
row["ontology"]["E_F"] = {"type": "C (a received locus: a doctrine of Philo of Alexandria's cosmology)",
    "definition": "Philo of Alexandria's account of creation (De opificio mundi 16–25 and elsewhere): God, as an architect, first stamps out the intelligible world as the model of the visible one and establishes it in the Logos (B5, B7); the intelligible world is the Logos of God and the archetypal seal, the idea of ideas by which God stamped the world (Opif. 24–25; Migr. 103; B4, B7); the ideas are the seals of sensible things and leave impressions on unformed matter, the Forms enduring when the impressions perish (B4, B7); the powers of God, identified with the Forms, are like seals that stamp without loss (Spec. 1.47–48; B4, B5, B7); the rational soul is a coin struck with God's seal whose impress is the Logos (Plant. 18; B7); the law of Moses the Natural Law or its image (B5); De opificio a Jewish Timaeus (B5); whether matter preexisted not clearly stated (B4); Philo a Hellenistic Jewish philosopher of Alexandria (c. 20 BCE – c. 50 CE) who harmonized the Torah with Greek philosophy by allegory (B3, B4, B6); cosmology read as the key to Philo's thought (B1)",
    "claims": list(field_claims)}
row["ontology"]["E_A"] = {"definition": "the same doctrine with its defining papers admitted: the station at which the Logos 'becomes the seal by which the world is stamped' (#1484 §0), the die of the world at which the Greek critic's stamp and the Hebrew scripture's word are one system, the Logos as the seal, creation as impression, the world as filled form (#1484 §IV, §VII; #1757 §5.9, 'Philo: the die made cosmology'), joined to On the Sublime at the fiat, the pathway left conjectural (#1484 §IV; #1757 §5.10), extended along Philo's coin-and-stamp vocabulary to the receiver of the impress (#1866 §7a–§7b; #1812; #1853); held in the interpretive ring, 'Strong, and readings', falsified at each named text (#1484 §0, Falsification Conditions)",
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
            "note": "the field's senses of the doctrine carry field-only sentences where the archive has no claim on the point (the powers, the impressions); the archive's senses stand after the field's sense each depends on (the die of the world after the archetypal seal, the junction after the powers and the gloss, the coin after the soul), and the closing senses (grades, reception) are the archive's records by nature"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "computed under v0.10; the same values carried under 'v0.9', which the page builder reads"}
row["field_by_origin"] = {
 "cards": ["B1", "B2", "B3"], "body_named": [], "own_pages": [], "reference_works": ["B4", "B5"], "wikipedia": ["B3"], "wikidata": ["B6"], "census_third_party": [], "seated_originals": ["B7"],
 "unreachable": ["B3"], "title_only": ["B2"], "snippet_only": ["B1", "B3"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"]},
 "wikipedia_state": "article 'Philo' (the card B3, identified by the ranked result of the same site, B_O n=5): the rendered page and the raw wikitext each refused once, HTTP 429 ('Too many requests'), not retried by another route; its ranked snippet stands as its text. Wikidata read (Q189597).",
 "own_pages_note": "the entity has no site of its own; the archive's reading has its defining paper's record page (https://www.alexanarch.org/s/records/1484/) and the seated Philo (https://www.alexanarch.org/s/records/1505/), neither surfaced by T nor ranked beneath it",
 "images": {"rule": "v0.11 draft §4.14: openly licensed or public-domain files on Wikimedia Commons only, author and licence read from the file page itself; if the page cannot be read, the image is left out",
            "placed": IMAGES, "tried": IMAGE_TRIES},
 "sources": field_sources,
 "pool_ranked": {"pool": "B_O", "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
                 "note": "The paste lists nine ordinary results beneath the Overview after 'Ask anything', with a question strip after the second (saved as sources/O-ranked-results-20270101.txt); the registry's organic_results carry eight of them (the Medium essay, n=3 here, is not among them). None is the archive's or the entity's own, so no result is typed 'ranked, not composed' (v0.11 §6.2). Four carry the page's 'Missing: seal' notice. Three are carried once in the field's pools: the Andrews PDF (B1) and Wikipedia (B3) in B_D, the SEP (B5) and the IEP (B4) in B_R.",
                 "results": B_O}}
row["notes"] = [
 f"One address, Google AI Overview, signed out, incognito, 2027-01-01: {SLUG_T} ({eT['obs_id']}, {eE['addr_id']}, {eT.get('axn')}); the registry's transcript string saved byte-identical as T1 (sha256 {t_sha}); the raw paste ({RAW_T}, its sha256 as the registry's note records: {reg_sha_ok}) saved beside it. The registry's note records the paste's location line removed at intake; the paste carries no location personalization in the answer or the results (this T is not one of the three seated with personalization cut).",
 "T chosen by the brief's rule: every Capture Registry entry whose q names the entity or its addresses was read (q matching Philo with seal, σφραγ-, sphragis, cosmolog- or Logos, or sphragis alone, case-insensitive; six entries), with the v1 row's measured address added by addr_id (ADDR-a6d8be691de9) and the corpus's Philo questions of 26 and 30 December added by reading. The only composition at the entity's own address, \"Philo's seal cosmology\", is T, run by the operator 2027-01-01 for this row.",
 "Earlier epoch in which the v1 row measured the entity (recorded, not T): omega-erratum-exact-title-aio-20260914 (OBS-f203d2097de5, ADDR-a6d8be691de9), the defining paper's exact title, where the Overview composed the paper from its title's nouns and the seal was left out (v1 measured_untied, composed_sort 'omitted'; #1611's row, 'absent'); ledgered as CAP-2.",
 "Other addresses read, not aligned: the corpus's legacy of Philo on Google AI Overview (corpus-carry-legacy-philo-aio-20261226, CAP-3: 'the stamping Logos' carried with #1866 and #1762); what the corpus receives from Philo on ChatGPT (corpus-receive-from-philo-chatgpt-20261226, CAP-4); what the archive as compositional practice receives from Philo on ChatGPT (archive-compositional-practice-from-philo-of-alexandria-chatgpt-20261230: #1866, #1762, #152, #1709 at grain; the seal not among its findings); the In the Midst of the Seven titles on Google AI Overview (midst-of-the-seven-title-aio-20261115; midst-of-the-seven-v14-title-aio-20261225) and its arguments on ChatGPT (midst-of-the-seven-arguments-chatgpt-20261111; in-the-midst-of-the-seven-1866-ask-chatgpt-20261222), whose findings bear on the Quis heres lampstand and Ἀνατολή and not on the seal.",
 "Neighbour rows: /non/the-logos/ (the Logos, whose Philo sense carries Opif. 25), /non/longinus-on-the-sublime/ (the treatise of the junction), /non/sappho-31/ (the chain's founding document), /non/book-of-revelation/, /non/omega-erratum-title/ (the defining paper's own row); and the rows of this batch composed in parallel: /non/genesis-fiat/, /non/longinus-peri-hypsous-9-10/, /non/revelation-white-stone/, /non/catullus-51/.",
 "Capture-record findings (report only; not fixed): (1) the entry philo-seal-cosmology-bare-aio-20270101 carries eight organic_results; the paste lists nine, and the Medium essay by Jeff Barlatier ('The Rulers and Government of the Cosmos: Philo's Vision of Yahweh's Order'), third in the paste, is not among them. (2) Its organic_results give the Andrews result's title as 'PDF' and fold the true title into the snippet; the paste's title line is '\"cosmology\" as a key to the thought-world of phil0 of alexandria1'. (3) Its per_note and findings are consistent with the paste and with #1484.",
 "Field notes (report only): the Andrews University PDF refused the row's agent (HTTP 403, a bot check) after the landing page was read; Wikipedia's 'Philo' refused both requests (HTTP 429); Wikimedia Commons refused the image file pages on every route tried (HTTP 429 to the row's agent; the fetch tool reported the pages unreachable), so no image was placed; none was retried by another route. The SEP's opening places Philo 'in the first half of the first century BCE', where its own §1.1 gives the consensus 'between the end of the first century BCE and the middle of the first century CE' (F5, the latter, is ledgered).",
 "#1484 §IV quotes Philo's gloss ὁ θεὸς λέγων ἅμα ἐποίει without a locus; the seated De sacrificiis Abelis et Caini 65 holds it verbatim (F36). Reported for the paper's apparatus; nothing changed.",
 "Breaches are recorded in status.breaches (§5.7: laws record and do not prevent).",
 "Nothing of the author's civil-name publications is used; no private correspondent is named.",
]
row["composition"]["defining_material_read"] = [
 {"what": "the briefs", "file": "rebuild/negative-of-the-negative/v011/BRIEF-NEW-ROWS-20270101-WAVE3.md, BRIEF-NEW-ROWS-20270101-WAVE2.md, BRIEF-NEW-ROWS-CONTESTED-BASINS.md, BRIEF-NEW-ROWS-20270101-WAVE1.md, AMENDMENTS-DRAFT.md; v010/BRIEF-NEW-ROWS-FIRST-REVELATION.md, BRIEF-NEW-ROW-LONGINUS.md, BRIEF-NEW-ROW-CRJ.md, BRIEF-NEW-ROW-LAYER.md; v09/BRIEF-NEW-ROW-AGGREGATOR.md, -LABOR.md, -LEFT.md, BRIEF.md (Compose)", "read": "whole"},
 {"what": "the specification v0.10", "file": "data/texts/AXN-0B79-text.md", "read": "not read whole in this pass: its sections applied through the briefs and the nearest finished rows (the-logos, heteronymy-dodecad), whose shapes this row mirrors"},
 {"what": "nearest rows", "file": "rows/the-logos.json (scripts, shape, the Philo sense), rows/heteronymy-dodecad.json (shape)", "read": "the-logos intake scripts whole; top-level keys and KO shapes"},
 {"what": "the renderer", "file": "scripts/build_non.py", "read": "the wiki-layer functions (ko_sentence_html, ko_figure, ko_body)"},
 {"dep": 1484, "file": "data/texts/AXN-05FF-text.md", "read": "whole"},
 {"dep": 1757, "file": "data/texts/AXN-0C62-text.md", "read": "§5.8–§5.10 (the stations and the bridges) and the candidate sentences"},
 {"dep": 1866, "file": "data/texts/AXN-0E66-text.md", "read": "§7a.2–§7b.5 and the candidate sentences"},
 {"what": "the other admitted deposits", "file": "#1458 XI.1–XI.3, #1486 (the Corpus A census), #1611 §3 (the row table), #1765 I, #1812 VI.6–VI.6b, #1836 (the tradition before its names), #1853 3.1–3.1.1", "read": "at the sections named"},
 {"what": "the seated Philo", "file": "data/corpora/philo/text/ (tlg001, tlg004, tlg010, tlg014, tlg024)", "read": "the sections quoted, and every σφραγ- occurrence in De opificio mundi and De specialibus legibus"},
 {"what": "the Capture Registry", "file": "data/EA-WG-CAPTURES-01.json", "read": "T whole (transcript, raw paste, organic_results, analysis, findings); the entries named in notes at reading, analysis and findings"},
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
 "5.8 the card": {"rule": "the compression's lede faces on the card; in the equal case the definition composed from both ledgers", "breach": False},
 "5.9 reversibility": {"rule": "the received column recovers every field claim verbatim", "ok": revers_ok, "breach": not revers_ok},
 "5.10 opening run": {"rule": "§5.10", "breach": row["measure"]["opening_run"]["breach"]},
 "4.8 body bound": {"rule": "compression body ≤ 350 words", "P_body_words": pw, "breach": pw > 350},
 "4.11 corrective check": {"rule": "no corrective exhibit (row.negative)", "breach": False},
 "3.8 extraction audit": {"rule": "two extractors", "breach": True, "record": "not run: ledgers unaudited (one extractor)"},
 "4.14 wiki layer": {"rule": "sections, links (exact substrings), images (Commons, licence read from the file page)", "sections": len(ko_sections), "links": sum(len(s_.get("links") or []) for s_ in ko), "link_substring_failures": link_fail, "images": len(IMAGES), "breach": bool(link_fail)},
}
row["status"]["checks"] = checks
row["status"]["breaches"] = [
 {"rule": "§3.4 admission by reading", "breach": True, "record": f"the string pass returned {len(cD)} D sentences in {READING['counts']['D_deposits']} deposits; ten were admitted and ledgered, {len(instances)} grouped as instances under S4, the rest not admitted on their candidate sentences read deposit by deposit (reasons by the reading rules recorded in the build script and listed in reading.json), without a whole-text reading of each; volume was not used as a ground of removal"},
 {"rule": "§3.4 (3) the hop", "breach": True, "record": f"{READING['counts']['H_term_absent']} term-absent hop candidates read at title and citation edge only (#1496 also at its Philo locus); none admitted"},
 {"rule": "§3.5 defining papers read whole", "breach": True, "record": "#1484 read whole; #1757 and #1866 at the sections recorded; the other admitted deposits at their candidate sections"},
 {"rule": "brief: the specification read whole", "breach": True, "record": "#1726 (AXN-0B79) not read whole in this pass; applied through the briefs and the nearest finished rows"},
 {"rule": "§3.8 extraction audit", "breach": True, "record": "ledgers unaudited (one extractor)"},
 {"rule": "§5.3, §5.6", "breach": True, "record": "reverse entailment by one rater; one realization"},
]
row["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments (B_O; §4.14, the wiki layer): equal case, ρ = extends, read from #1484 §0, §IV, §VII, n. 20, #1757 §5.9 and #1866 §7a.6; "
                              f"archive selected by D/R/O ({len(cD)} D candidates in {READING['counts']['D_deposits']} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct, no O-class; {len(cand['H'])} hop candidates), 10 deposits admitted and ledgered and {len(instances)} grouped under S4; "
                              f"the Capture Registry's records at T and at related addresses ledgered as CAP ({sum(1 for c in arch if c['dep']=='capture-registry')} claims); the field in three pools, B_D ({len(pools['B_D'])}: three chips, site labels only; one landing page and two snippets readable), B_R ({len(pools['B_R'])}: the IEP and SEP articles, Wikidata, the seated Philo) and B_O (9 ranked results and a question strip, recorded), "
                              f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2027-01-01 by {COMPOSER}. Ruling carried: {RULING}.")
row["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts; "
                           f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry, deposit quotes located by offset {sum(1 for c in arch if c.get('offset') is not None)}/{sum(1 for c in arch if c['dep'] != 'capture-registry')} (intake scripts/build_row.py; counts in verification.json)")
row["open_procedure"] = ["§0.3 at a thin B_D: the composition's three chips are site labels, one unreadable and two refused, so T against L_F(B_D) measures almost nothing of the doctrine; whether the card's '+N' sources, not in the paste, should be sought by a second capture with the source panel expanded",
                         "§4.14: the images' licences could not be read (Wikimedia Commons refused); whether the row should carry image candidates by file name for a later session to read and place",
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
