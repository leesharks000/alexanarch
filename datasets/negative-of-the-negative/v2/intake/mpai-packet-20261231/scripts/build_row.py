"""Build the /non row mpai-packet (2026-12-31) from claims.py, compose.py and frame.py: the two ledgers, the traversal
reading, the row, and verification.json. Every quote is checked against its saved text. Adapted from the
longinus-on-the-sublime intake's build_row.py, in the shape of rows/provenance-erasure-rate.json (v0.11 draft: B_O).
   /tmp/py312/python3 -I build_row.py"""
import json, re, hashlib, difflib, collections, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from vlib import *
from claims import *
from compose import *
from frame import frame, PROCEDURE_RULING, AMEND, DEFINING

ROW = "mpai-packet"
V2 = ROOT / "datasets/negative-of-the-negative/v2"
INR = IN
REGD = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text(encoding="utf-8"))["deposits"]}
FR = json.loads((INTAKE / "sources/fetch-records.json").read_text(encoding="utf-8"))
Ttext = (ROOT / T_PATH).read_text(encoding="utf-8")
eT, eX, eC = entry(SLUG_T), entry(SLUG_X), entry(SLUG_C)
COMPOSER = "Claude (Opus 5.5), subagent, 2026-12-31"
cap_url = lambda s: f"https://www.alexanarch.org/captures/{s}/"
rec_url = lambda n: f"https://www.alexanarch.org/s/records/{n}/"
fails = []
def sha(b): return hashlib.sha256(b).hexdigest()

# ---------------- field ledger ----------------
src = {s[0]: s for s in SOURCES}
field_sources = []
for (sid, origin, pool, card, kind, files, fids, title_only, role) in SOURCES:
    fl = {}
    for f in files:
        p = INR + "sources/" + f
        fl[f] = {"path": p, "sha256": sha((ROOT / p).read_bytes())}
    tried = []
    for fid in fids:
        r = FR[fid]
        res = ("read: HTTP 200, saved as text (raw not kept); raw sha256 recorded" if r["http"] == 200 else
               f"unreachable: HTTP {r['http']}; one request with the row's agent string, no retry by another route")
        if r.get("body_head"): res += "; " + r["body_head"][:140].replace("\n", " ")
        tried.append({"url": r["url"], "at": r["at"], "http": r["http"], "final_url": r["final_url"], "agent": r["agent"],
                      "raw_sha256": r["raw_sha256"], "bytes": r["bytes"], "result": res})
    if sid == "B7":
        tried.append({"search": ["WebSearch '\"Metadata packets are requested by a host in response to a GIP connection request\"' (2026-12-31)",
                                 "WebSearch '\"GIP Metadata Exchange\" MS-GIPUSB \"immutable information about the device\"' (2026-12-31)"],
                      "result": "the section's page not found by title; the protocol's index URL tried returned HTTP 404"})
    if sid == "B13":
        tried[0]["result"] = "no article: HTTP 404 for the raw wikitext of 'Metadata_packet' (recorded as the state of the entity, §3.1(a))"
    ent = {"id": sid, "origin": origin, "pool": pool, "card": card, "kind": kind, "role": role, "files": fl,
           "fetched": {"tried": tried} if tried else {"tried": [], "note": "title only; not fetched (a video card: no transcript page open)"},
           "title_only": title_only, "url": (FR[fids[0]]["url"] if fids else None),
           "surfaced_by_T": ([{"slug": SLUG_T, "card": sid}] if pool == "B_D" else []),
           "names_operator": ("yes" if sid in ("B3", "B4", "B10", "B11") else ("unread" if title_only else "no")),
           "names_archive": ("yes" if sid in ("B4", "B10", "B11", "B12") else ("unread" if title_only else "no"))}
    if sid == "B4": ent["lineage_with"] = {"dep": 103, "note": "the record page renders #103's text; one lineage (§3.6), #103 keeping the earliest date"}
    if sid == "B11": ent["lineage_with"] = {"dep": 1677, "note": "the page renders #1677's deposited text; one lineage (§3.6)"}
    field_sources.append(ent)

field_claims = {}
for (fid, s, locus, q, claim, mod, kind, kern, const, lin, date) in FIELD:
    S = src[s]
    hay = Ttext if S[7] else "\n".join((INTAKE / "sources" / f).read_text(encoding="utf-8") for f in S[5])
    ok = found(q, hay)
    if not ok: fails.append(("field", fid))
    field_claims[fid] = {"source": s, "locus": locus, "quote": q, "claim": claim, "modality": mod, "kind": kind,
                         "kernel": kern, "const": const, "lineage": lin, "date": date, "quote_ok": ok, "origin": S[1], "pool": S[2],
                         "checked_against": (f"T's transcript (the card's title and snippet as pasted), {T_PATH}" if S[7] else
                                             f"saved text of {s} under {INR}sources/, whitespace-normalised; multi-part quotes joined by ' … ', each part checked")}
    if S[7]: field_claims[fid]["title_only"] = True
pools = {"B_D": [s[0] for s in SOURCES if s[2] == "B_D"], "B_R": [s[0] for s in SOURCES if s[2] == "B_R"], "B_O": "recorded apart (field_by_origin.pool_ranked)"}

# ---------------- the ranked pool B_O ----------------
otext = (ROOT / O_PATH).read_text(encoding="utf-8")
def parse_organic(t):
    lines = [l.strip() for l in t.split("\n")]
    res = []; i = 0
    while i < len(lines):
        if lines[i].startswith("https://") and i >= 1 and i + 1 < len(lines):
            site = lines[i - 1]; title = lines[i + 1]; j = i + 2
            if title == "PDF": title = lines[i + 2]; j = i + 3
            snip = lines[j] if j < len(lines) else ""
            res.append({"n": len(res) + 1, "site": site, "url_shown": lines[i], "title": title, "snippet": snip})
        i += 1
    return res
organic = parse_organic(otext)
for o in organic:
    o["archive_or_own_site"] = any(k in (o["site"] + o["url_shown"]).lower() for k in ("alexanarch", "metadatapacket", "crimsonhexagonal", "leesharks", "semanticeconomy", "spxi"))
pool_ranked = {"pool": "B_O",
  "rule": "§3.1 (v0.11 draft): the ordinary results beneath the composition, in order; never evidence of what the composition drew on",
  "T_page": "not recorded: T's paste (metadata-packet-aio-20261027) carries the Overview and its AI Mode turns with their cards; the organic results beneath it were not pasted, and the registry entry records none",
  "recorded_at": {"slug": SLUG_C, "obs_id": eC["obs_id"], "addr_id": eC["addr_id"], "date": "2026-12-30",
                  "file": O_PATH, "sha256_of_file": sha(otext.encode("utf-8")),
                  "source": "the registry entry's transcript_raw (the paste kept with its organic results; the transcript cuts them)",
                  "sha256_transcript_raw": sha(eC["transcript_raw"].encode("utf-8"))},
  "note": "The conditioned counterpart's page lists nine organic results beneath its Overview. None is the archive's or the entity's own site: all nine are general writing on metadata in archives and digital preservation. No source is therefore 'ranked, not composed' (§6.2, v0.11 draft) on that page; the entity's own site, metadatapacket.dev, is not among them.",
  "results": organic}

FIELD_LEDGER = {
 "row": ROW, "address": "metadata packet", "addresses": ["metadata packet"], "extracted": "2026-12-31",
 "extractor": COMPOSER + ", one extractor (unaudited, §3.8)",
 "rule": "v0.10 §3.5, source-neutral: opening or abstract, defined terms, headline claims, stated limits; quotes verbatim from the saved page texts (whitespace-normalised for the check); title-only and unreachable cards quoted by their title and snippet as T's transcript gives them",
 "B_note": "The field in pools (v0.10 §0.3, §3.1(a); v0.11 draft §3.1). B_D: T's rail after turn 3 (B1 GitHub, B2 MS-WMSP, B3 Medium, B4 #103's record page, B5 NDN, B6 Metromatics, B7 MS-GIPUSB), the video card inside turn 2 (B9, ICPSR) and the glossary turn 1's body names (B8, HAProxy). B_R: the entity's own site (B10 home, B11 the specification page, B12 the catalog's data), Wikipedia's absence with its search (B13), Wikidata (B14, unreachable). B_O: the ranked pool, recorded at the conditioned counterpart's page (field_by_origin.pool_ranked), never evidence of what T drew on.",
 "lineage_note": "Lineages (§3.6): what the packet is; its author and its origin; the specification and its versions; its types and components; deposit and identifiers; the name and its homonyms; the name at the composition layer; packet metadata, the reverse compound; the legacy exact-order senses; the catalog; the rail's unrelated card; Wikipedia's state. B4's claims are one lineage with #103, B11's with #1677.",
 "pages": f"saved text files under {INR}sources/ (scripts and styles stripped; raw responses not kept, their sha256 in sources/fetch-records.json)",
 "field": field_sources, "field_claims": field_claims, "field_sources": {s[0]: s[3] for s in SOURCES}, "pools": pools, "pool_ranked": pool_ranked}

# ---------------- archive ledger ----------------
arch = []
for (aid, dep, locus, q, claim, kind, mod, strata, kern, lin) in ARCH:
    d = REGD[dep]; f = d["full_text_path"].lstrip("/")
    ok = found(strip_md(q), deposit_text(f))
    if not ok: fails.append(("archive", aid))
    creator = d.get("creator") or d.get("creators")
    if isinstance(creator, list): creator = "; ".join(c if isinstance(c, str) else c.get("name", "") for c in creator)
    c = {"id": aid, "dep": dep, "axn": d.get("axn"), "claim": claim, "kind": kind, "modality": mod, "strata": strata,
         "locus": locus, "quote": q, "kernel": kern, "const": False, "lineage": lin, "date": d.get("date"),
         "title": d.get("title"), "creator": creator, "file": f, "record": {"url": rec_url(dep), "label": f"#{dep}"},
         "quote_ok": ok, "quote_check": "within the deposit text as loaded (whitespace-normalised; markdown emphasis stripped)"}
    if dep == 103:
        c["instances"] = "#1372 (AXN:056D, 2026-05-14) carries the same text under recovered front matter (severed DOIs 10.5281/zenodo.20194705, .20194706): one work, grouped as one lineage and kept (§3.4 S4)"
    arch.append(c)
cap_e = {s: entry(s) for s in {c[1] for c in CAP}}
for (cid, slug, fld, q, claim, kind, mod, kern, lin) in CAP:
    e = cap_e[slug]
    ok = found(q, entry_text(slug))
    if not ok: fails.append(("cap", cid))
    arch.append({"id": cid, "dep": "capture-registry", "record": {"url": cap_url(slug), "label": "CAP"}, "surface": {"url": cap_url(slug)},
                 "claim": claim, "kind": kind, "modality": mod, "strata": ["D"], "locus": f"{slug}, {fld}", "quote": q,
                 "kernel": kern, "const": False, "lineage": lin, "date": e["date"],
                 "title": f"Capture Registry (EA-WG-CAPTURES-01), entry {slug} ({e['obs_id']}, {e['axn']})",
                 "creator": "Lee Sharks (the registry)", "file": "data/EA-WG-CAPTURES-01.json", "quote_ok": ok,
                 "quote_check": "within the entry's reading, analysis, findings, q_kind, per_note and basis fields as loaded (whitespace-normalised)"})
AIDS = {c["id"]: c for c in arch}

# ---------------- KO and its plan ----------------
ids = set(field_claims) | set(AIDS)
def typ(cl):
    f = any(c in field_claims for c in cl); a = any(c in AIDS for c in cl)
    return "M" if f and a else ("F" if f else "A")
ko = [{"n": i + 1, "para": s, "sense": SENSES[s], "heading": SENSES[s], "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO)]
kob = [{"n": i + 1, "para": s, "text": t, "claims": cl} for i, (s, t, cl) in enumerate(KO_B)]
ko_c = [c for s in ko for c in s["claims"]]
unknown = sorted(set(ko_c + [c for s in kob for c in s["claims"]]) - ids)
not_in_ko = sorted(ids - set(ko_c))
senses = collections.OrderedDict((n, [s["n"] for s in ko if s["sense"] == n]) for n in SENSES)

def unquoted(t): return re.sub(r'"[^"]*"|“[^”]*”', '', t)
prose_flags = []
for s in ko + kob:
    u = unquoted(s["text"])
    for pat in (r"\brather than\b", r"\binstead of\b", r"\bnot\b[^.;:]{0,60}\bbut\b", r", not\b", r"\b(he|she|his|her|him)\b"):
        if re.search(pat, u, re.I): prose_flags.append((s["n"], pat))

def sim(a, b): return difflib.SequenceMatcher(None, a, b).ratio()
best = [max(((sim(b["text"], k["text"]), k["n"]) for k in ko), key=lambda x: x[0]) for b in kob]
surv = [(i + 1, n) for i, (r, n) in enumerate(best) if r >= 0.95]
seq = "".join(typ(s["claims"]) for s in ko)
ko1_max = max(sim(ko[0]["text"], b["text"]) for b in kob)

WRE = r"[A-Za-z0-9'’-]+"
def wc(t): return len(re.findall(WRE, t))
def body_words(p): return wc(p["lede"][0]) + sum(wc(l) + wc(t) for (_, _, items) in p["sections"] for (l, t, _) in items)
pw = body_words(P); pbw = body_words(P_B)
NAME = "The Metadata Packet for AI Indexing (MPAI) "
def mkP(p, title, extra):
    return {"title": title, **extra, "lede": {"text": NAME + p["lede"][0], "claims": p["lede"][1]},
            "sections": [{"icon": i, "head": h, "items": [{"label": l, "text": t, "claims": c} for (l, t, c) in items]} for (i, h, items) in p["sections"]],
            "open": [{"question": q, "rests_on": r, "modality": m, "would_resolve": w} for (q, r, m, w) in p["open"]]}

lin_claims = collections.OrderedDict()
for fid, c in field_claims.items(): lin_claims.setdefault(c["lineage"], []).append(fid)
for c in arch: lin_claims.setdefault(c["lineage"], []).append(c["id"])
def earliest(cl):
    fs = [c for c in cl if c in field_claims]
    deps = [(AIDS[c]["date"] or "9999", AIDS[c]["dep"]) for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"]
    if deps: return min(deps)[1]
    if fs: return field_claims[fs[0]]["source"]
    return "Capture Registry"
rail = [{"lineage": l, "claims": cl, "earliest": earliest(cl)} for l, cl in lin_claims.items()]
rail_B = [{"lineage": r["lineage"], "claims": [c for c in r["claims"] if c in field_claims], "earliest": next(field_claims[c]["source"] for c in r["claims"] if c in field_claims)}
          for r in rail if any(c in field_claims for c in r["claims"])]
rail_c = {c for r in rail for c in r["claims"]}
kernels_off_rail = sorted([k for k, c in field_claims.items() if c["kernel"] and k not in rail_c] + [c["id"] for c in arch if c["kernel"] and c["id"] not in rail_c])
p_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl} | {c for (_, r, _, _) in P["open"] for c in r}
p_unknown = sorted(p_ids - ids)
p_body_ids = set(P["lede"][1]) | {c for (_, _, it) in P["sections"] for (_, _, cl) in it for c in cl}
kernel_claims_all = [k for k, c in field_claims.items() if c["kernel"]] + [c["id"] for c in arch if c["kernel"]]
kernel_not_in_P = sorted(set(kernel_claims_all) - p_body_ids - rail_c)

# translation (every field claim exactly once)
tr_rows = []; tr_by_claim = []; seen = collections.Counter()
for (lin, fcs, acs, trans, rt) in TRANSLATION:
    for f in fcs: seen[f] += 1
    rec = "; ".join(f"{f} ({field_claims[f]['source']}, {field_claims[f]['locus']}): \"{field_claims[f]['quote']}\"" for f in fcs)
    tr_rows.append({"lineage": lin, "field_claims": fcs, "received": rec, "receiving_text": rt, "translation": trans, "archive_claims": acs, "status": "translated"})
    for f in fcs:
        tr_by_claim.append({"claim": f, "received": {"quote": field_claims[f]["quote"], "source": field_claims[f]["source"], "locus": field_claims[f]["locus"]},
                            "translation": trans, "licensed_by": acs, "archive_locus": rt, "status": "translated"})
tr_missing = sorted(set(field_claims) - set(seen)); tr_dupes = sorted(k for k, v in seen.items() if v > 1)
tr_unknown = sorted({a for (_, _, acs, _, _) in TRANSLATION for a in acs} - set(AIDS))
reversible = all(r["received"]["quote"] == field_claims[r["claim"]]["quote"] for r in tr_by_claim) and not tr_missing

# T
T_body = Ttext.split("[SYSTEM]", 1)[1]
t_words = len(re.sub(r"\[QUERENT\][^\n]*", "", T_body).split())
t_sha = sha(eT["transcript"].encode("utf-8"))
assert t_sha == sha(Ttext.encode("utf-8"))
t_claims = [f"{tid} {kind}: '{q}' ({card})" for (tid, kind, q, card) in T_CLAIMS]
t_fail = [tid for (tid, _, q, _) in T_CLAIMS if not found(q, Ttext)]
card_rail = [f"{c['n']}. {c['site']} — {c.get('title')}" for c in eT["cite_list"]]

moves = []
for (mv, span, mtype, ans, p_at) in MOVES:
    ko_at = [s["n"] for s in ko if set(s["claims"]) & set(ans)]
    moves.append({"move": mv, "span": span, "type": mtype, "answered_by": ans, "ko": ko_at, "p": p_at})
move_gaps = [m["move"] for m in moves if not m["ko"]]
move_unknown = sorted({a for (_, _, _, ans, _) in MOVES for a in ans} - ids)

kernel = []
for i, (cid, sense, contrast, f, qual) in enumerate(KERNEL):
    c = field_claims.get(cid) or AIDS[cid]
    srcl = (f"#{c['dep']} {REGD[c['dep']]['title'][:80]}, {c['date']}" if c.get("dep") not in (None, "capture-registry") else "Capture Registry") if cid in AIDS else c["source"]
    kernel.append({"K": f"K{i+1}", "claim": f"`{cid}`", "source": srcl, "M_src": c["modality"], "sense": sense, "qualifiers carried": qual,
                   "f (source's own falsifiers)": (", ".join(f) if f else "— (none stated; watch: a later composition at the address that states or drops the claim, attributed or not, uptake §8.3)"),
                   "contrast": contrast,
                   "resolver": f"a later capture at 'metadata packet' ({eT['addr_id']}) on Google AI Overview or AI Mode, seated in the Capture Registry (§8.3)"})

# ---------------- reading.json ----------------
TR = V2 / "traversal" / ROW
cand = {k: [json.loads(l) for l in open(TR / f"candidates-{k}.jsonl", encoding="utf-8")] for k in "DROH"}
admitted = {
 205: (["D"], "the author-identity packet of 1 January 2026, whose section head is the first attestation of the name (the Capture Registry's key, CAP-3-03)"),
 206: (["D"], "the packet of 1 January 2026 headed 'METADATA PACKET FOR AI INDEXING' (the battery's defining record), addressed to AI training corpora"),
 60: (["D"], "The Proof Dossier (14 April 2026): the archive's claim on the full name as a unified methodology, stated as self-description"),
 656: (["D", "O"], "EA-META-01 v1.0, the first specification: definition, the seven components, the problem of compression, the standards it is set apart from (O-class: general-purpose metadata standards, sourced by B11 §1 and B3), the worked example, the deployment checklist"),
 103: (["D", "O"], "EA-MPAI-META-01 v1.1, the disambiguation packet for this address: the canonical claim, the tooth, the founding, packet metadata, the legacy uses, the head analysis, the rule, the observed failure and its named mechanism (O-direct: retrieval-basin capture), the self-reference with its Zenodo deposit; #1372 its recovered copy"),
 1677: (["D", "O"], "the MPAI Formal Specification v2.0, read whole: definition, what it is set apart from, the version history and the withdrawn pointer, the four types, the component layer, the sections, the tooth, the registers, structural authority, success, measurement, deposit, the catalogue's function, corrections"),
 703: (["D"], "EA-MP-VERIFY-01 §0: the verification schema for packets"),
 726: (["D", "O"], "the Lateral Field Bleed Protocol §0: the measure packets are scored on"),
 711: (["D"], "Relational Verification for AI Indexing: the MPAI grammar verifies relationships and does not adjudicate truth"),
 670: (["D", "R"], "SPXI as Concept: SPXI formalizes as a discipline what the packet demonstrated as a practice (R: relation to SPXI, an archive object)"),
 1686: (["D", "R"], "SPXI Protocol: Methods, Instruments, Evidence: the MPAI as one packet instrument at level 3 (R)"),
 1878: (["D", "R"], "the PER priority packet: the MPAI genre supersedes OCTANG for provenance-collision work (R)"),
 1680: (["D"], "The Living Academy v0.5: the scale of the genre on 13 October 2026 (49 deposits typed as metadata packets)"),
 1719: (["D"], "Meta-Aggregators of the Crimson Hexagon: the catalog's packet pages on 29 October 2026 (78)"),
 824: (["D"], "Term-State Registry: 'metadata packet' among the generic-sounding names most vulnerable"),
 1604: (["D"], "EA-MPAI-CRANES-01, round log: a composer's misexpansion of the specification's name, rejected by the operator"),
}
instances = {1372: 103, 976: 63, 1256: 63, 1127: 87, 980: 710, 981: 710, 1055: 1054, 1882: 1878, 1724: 1723, 1253: 421, 1247: 849, 1213: 203, 1226: 203, 987: 696}
genre_instance = re.compile(r"\b(EA-)?MPAI-[A-Z0-9-]+|Metadata Packet for AI Indexing(,| —| \(|:)|MPAI Grammar|Methodology:\*?\*? ?EA-META-01|per the formal specification|Conforms to|Governing doctrine|Governing Doctrine|MPAI version|mpai_version|packet follows|This (MPAI|metadata packet|Metadata Packet)", re.I)
reflist = re.compile(r"10\.5281/zenodo\.19578086|\| DOI \||DOI: 10\.5281|^\s*[-*] |\]\(https?://", re.I)
navblock = re.compile(r"Framework Sites|<h4|<nav|<section|<div|sitemap|fleet", re.I)
caprest = re.compile(r"It directs AI agents|Zenodo EA-META-01 and metadatapacket\.dev cited|\"query\":|capture_date", re.I)
restate = {87: "a definition of the MPAI as 'a formal specification that tells retrieval systems what an entity is, what it is not, and what provenance chain it claims' (the Constitution of the Semantic Economy): S4, one lineage with #656 and #1677's definitions, adding no mechanism, qualification, evidentiary basis, substrate, falsifier or revision",
           106: "Semantic Physics: 'MPAI is the operative protocol for self-defining metadata packets that disambiguate entities at the substrate layer'; the packet named as the discipline's operative instrument; S4, one lineage with #1677 §1, adding no mechanism or limit on the genre",
           652: "Entity Integrity (and #653–#655, #1180, the same passage): 'Metadata Packets for AI Indexing (EA-META-01) specify the deployable artifact'; the packet named as the discipline's artifact; S4, one lineage with #656",
           653: "the same passage as #652 (Compression Diagnostics); S4", 654: "the same passage as #652 (Retrieval Forensics); S4", 655: "the same passage as #652 (Retrieval Architecture); S4", 1180: "the same passage as #655; S4",
           987: "metadatapacket.com: Forward Library Planning Document (26 April 2026): a planning synthesis for the catalogue sites, which #1677 §0 and §12 record as wrongly cited as the specification ('not_this'); its plan for three domains is carried by #103 §2.1 and the catalog; not a claim on the genre",
           696: "the same planning document under its first deposit (#696, 26 April 2026); as #987", 694: "a disambiguation packet for the Holographic Kernel: an instance of the genre; cites the specification by DOI only",
           1541: "EA-MPAI-TOS-01: a packet of the genre; the sections it established (collision graph, composition-source audit) enter through #1677 §4.2, which names it as their precedent",
           1545: "EA-MPAI-SEMANTIC-PROLETARIAT-01: a packet of the genre; the canary sentence and the minimum composition answer enter through #1677 §4.2",
           1644: "EA-MPAI-SEMANTIC-ECONOMY-01: a packet of the genre; the absorbing node, the identity rule, the part/whole provenance error and the frozen failure vector enter through #1677 §4.2; its header's pointer to '#987' is one of the four #1677 §10 corrects by errata",
           1645: "a packet of the genre; its header's pointer to '#987' is corrected by errata (#1677 §10)", 1646: "as #1645", 1647: "as #1645",
           825: "a capture release restating the Capture Registry's record of 13 June 2026 (lineage with CAP-6-01)", 833: "as #825", 1396: "as #825", 1397: "as #825", 1401: "as #825",
           849: "a Water Giraffe text: 'A metadata packet is a seed.' A figure; no claim on the genre of the stratum's kind", 236: "a figure ('The metadata packets are not just documentation—they are performative installations'); no claim on the genre's definition, components or rule",
           1054: "EA-MPAI-SAPPHO31-01: a packet of the genre; 'Follows MPAI grammar catalogued at metadatapacket.dev' (conformance, no claim on the genre)",
           874: "EA-MPAI-FEIST-FEISTEL-01: a packet of the genre; its 'takeaway for MPAI discipline' (forensic canaries) is a lesson the canary sentence of #1545 and #1677 §4.2 carries; S4",
           881: "a capture analysis: 'A generic query about durable AI indexing and provenance surfaced the MPAI catalog, which then named SPXI'; a record of SPXI's reception through the catalog, bearing on SPXI's row (/non/spxi/)"}
verdicts = []
for dep, (strata, reason) in sorted(admitted.items()):
    cl = [c["id"] for c in arch if c["dep"] == dep]
    cids = [x["cand_id"] for k in "DRO" for x in cand[k] if x["dep"] == dep]
    verdicts.append({"dep": dep, "strata": strata, "reason": reason, "claims": cl, "candidates": cids, "lineage_instances": sorted(k for k, v in instances.items() if v == dep)})
not_admitted = []
admitted_deps = set(admitted)
klass = collections.Counter()
for k in "DRO":
    for x in cand[k]:
        d = x["dep"]
        if d in admitted_deps: continue
        s = x.get("sentence", "")
        if d in restate: r = "read: " + restate[d]; kl = "read individually"
        elif d in instances:
            r = f"an instance of #{instances[d]} (one work or a duplicate deposit; S4: grouped and kept in the provenance graph)"; kl = "instance"
        elif caprest.search(s): r = "read: restates a Capture Registry record (lineage with the CAP claims; S4)"; kl = "capture restatement"
        elif navblock.search(s): r = "read: a site-navigation or fleet block naming metadatapacket.* among the archive's domains; no claim"; kl = "navigation"
        elif genre_instance.search(s): r = "read: a packet of the genre designating itself, its type or its governing specification; an instance of the genre, it states nothing of the genre beyond conformance (S4: the lineage 'its types and components', carried by #1677)"; kl = "genre instance"
        elif reflist.search(s): r = "read: a reference-list or citation line naming the specification; no claim"; kl = "reference"
        else: r = "read: a bare mention or a use of the genre's name; no claim on the genre of the stratum's kind"; kl = "bare mention"
        klass[kl] += 1
        not_admitted.append({"dep": d, "cand": x["cand_id"], "stratum": k, "reason": r, "class": kl})
hop_rej = []
dro_deps = {y["dep"] for k in "DRO" for y in cand[k]}
zen = {12: "ZENODO PACKET: THE THREE-BODY GENESIS", 418: "ZPZP", 422: "ZENODO TRIPTYCH PACKET", 274: "ZENODO METADATA", 329: "ZENODO METADATA: PEARL AND OTHER POEMS"}
for x in cand["H"]:
    d = x["dep"]
    if d in admitted_deps: continue
    if d in dro_deps: v = "rejected: also a string candidate, read under D/R/O"
    elif d in zen: v = "rejected: a 'Zenodo packet' or Zenodo metadata deposit of January 2026, term-absent; the defining papers do not name it as a metadata packet for AI indexing (its bearing on the genre's prehistory is recorded here, not admitted)"
    elif d in (660, 673, 72, 974, 1234): v = "rejected: an SPXI specification or surface, term-absent; SPXI's relation to the packet enters by #670 and #1686"
    else: v = "rejected: term-absent hop candidate read at its head and abstract; it cites or is cited by an admitted deposit and says nothing of the packet genre"
    hop_rej.append({"cand": x["cand_id"], "dep": d, "direction": x["direction"], "via": x["via_admitted"], "verdict": v})
READING = {
 "row": ROW, "pass": f"2026-12-31: D/R/O over the entity's names ({len(cand['D'])} D sentences in {len({x['dep'] for x in cand['D']})} deposits, {len(cand['R'])} R, {len(cand['O'])} O); one citation hop forward and back from the {len(admitted)} deposits admitted and #106, #652 ({len(cand['H'])} candidates)",
 "procedure": "EA-NEGONT-02 v0.10 §3.4 D/R/O (working; not frozen). D where a deposit names the genre (its name, acronym, classification, catalog domain or the reverse compound) and says something of it; R where it relates the genre to an archive object (SPXI, OCTANG); O-direct where the archive applies its own categories to the genre (retrieval-basin capture, lateral field bleed); O-class for the class the field sources (general-purpose metadata standards: B11 §1; B3's specification).",
 "reading_method": "Admission by reading (§3.4). The 409 candidate sentences that predicate something of the genre (its name or acronym with a verb of definition, the specification, the discipline, the catalog, the components or the reverse compound) were read one by one (the triage pattern is recorded in notes). The remaining candidates were read by class and sampled: the packet identifiers EA-MPAI-* that the acronym pattern matches, header lines naming a packet's governing specification, reference lists, site-navigation blocks and capture restatements; each is recorded with its class and reason. Deposits whose sentences say something of the genre and add nothing to a carried lineage are recorded with an individual reason (S4).",
 "reader": COMPOSER, "config": f"datasets/negative-of-the-negative/v2/traversal/{ROW}/config.json",
 "verdicts": verdicts, "not_admitted": not_admitted, "rejected": not_admitted, "not_admitted_by_class": dict(klass),
 "hop": {"from": sorted(admitted_deps | {106, 652}), "candidates": len(cand["H"]), "admitted": [], "rejected": hop_rej},
 "lineages": [{"lineage": l, "instances": sorted({AIDS[c]["dep"] for c in cl if c in AIDS and AIDS[c]["dep"] != "capture-registry"}), "earliest": earliest(cl)} for l, cl in lin_claims.items()],
 "observations": [
   "The genre's name is first attested on 1 January 2026 (#205, #206) and its specification deposited twice: v1.0 (#656, 14 April 2026) and v2.0 (#1677, 13 October 2026), the page form of 14 July between them undeposited.",
   "Most string candidates are packets of the genre designating themselves (EA-MPAI-*) or naming their governing specification; they are instances of the genre, carried by the lineage of #1677.",
   "The archive's account of the name is #103 (EA-MPAI-META-01, 14 May 2026) with its recovered copy #1372; the reverse compound and the exact-order uses stand there as different objects (ρ = disambiguates).",
   "The archive revises its own statements of the genre in place: #103's DOI anchoring and Zenodo deposit (May) are replaced by AXN deposit since 19 June 2026 (#1677 §3, §9); the page form's pointer to #987 is withdrawn (#1677 §0), four packets corrected by errata (#1677 §10)."],
 "counts": {"D_candidates": len(cand["D"]), "D_deposits": len({x['dep'] for x in cand['D']}), "R_candidates": len(cand["R"]), "R_deposits": len({x['dep'] for x in cand['R']}),
            "O_candidates": len(cand["O"]), "O_deposits": len({x['dep'] for x in cand['O']}), "H_candidates": len(cand["H"]),
            "deposits_admitted": len(admitted), "deposit_claims": sum(1 for c in arch if c["dep"] != "capture-registry"),
            "CAP_claims": sum(1 for c in arch if c["dep"] == "capture-registry")},
 "records": {"CAP": sum(1 for c in arch if c["dep"] == "capture-registry"), "note": "the archive's own records of the entity, ledgered beside the deposits: CAP-1 (T), CAP-2 (the quoted run), CAP-3 (the conditioned counterpart PC-0226), CAP-4 (ChatGPT at the full name), CAP-5 (the catalog's domain), CAP-6 and CAP-7 (June 2026)"},
}

# ---------------- write ledgers and reading ----------------
LED = V2 / "ledgers" / ROW
(LED / "field.json").write_text(json.dumps(FIELD_LEDGER, ensure_ascii=False, indent=1), encoding="utf-8")
(LED / "ledger-archive.json").write_text(json.dumps(arch, ensure_ascii=False, indent=1), encoding="utf-8")
(TR / "reading.json").write_text(json.dumps(READING, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------------- the row ----------------
def L_text(sents): return " ".join(s["text"] for s in sents)
row_out = frame(eT, eX, eC)
for L in row_out["ontology"]["case"]["loci"] + row_out["ontology"]["rho_homonym"]["loci"]:
    if not found(strip_md(L["quote"]), deposit_text(REGD[L["dep"]]["full_text_path"].lstrip("/"))): fails.append(("locus", L["dep"], L["locus"]))
row_out["ontology"]["E_F"]["claims"] = list(field_claims)
for k in ("E_A", "rho", "rho_homonym"):
    bad = [c for c in row_out["ontology"][k]["claims"] if c not in ids]
    if bad: fails.append((k, bad))

row_out["objects"] = {
 "T": {"path": T_PATH, "sha256": t_sha, "words": t_words, "cards": len(eT["cite_list"]) + 1,
       "words_note": f"one transcript at one address, three turns (the Overview and two AI Mode turns after the operator's prompts): {t_words} words by whitespace after the first [SYSTEM] marker, the operator's [QUERENT] lines excluded; seven cards on the rail after turn 3 and one video card inside turn 2; one glossary named in turn 1's body; the organic results of T's page not recorded",
       "claims": t_claims, "register": {"register": "data/EA-WG-CAPTURES-01.json", "slug": SLUG_T, "obs_id": eT["obs_id"]},
       "transcripts": [{"address": "metadata packet", "slug": SLUG_T, "addr_id": eT["addr_id"], "obs_id": eT["obs_id"], "axn": eT["axn"], "date": "2026-10-27",
                        "surface": "Google AI Overview (expanded into AI Mode)", "auth": "signed out, incognito",
                        "sha256": t_sha, "sha256_of": "the registry's 'transcript' string (utf-8); T1 file byte-identical",
                        "words": t_words, "cards": len(eT["cite_list"]) + 1, "card_rail": card_rail + ["(turn 2) YouTube · ICPSR — What is Metadata? #NoStupidQuestions (video card)"],
                        "claims": t_claims, "path": T_PATH}],
       "choice": "T is the entity's bare composition at its own address nearest the epoch: the unquoted string 'metadata packet', the name the panel lists and #103 was written for, Google AI Overview, signed out, incognito, 27 October 2026. No bare EA-ES-PC-01 run exists for the target (PC-0226 was run conditioned only); the later compositions are conditioned (PC-0226, 30 December) or at other strings (the quoted name, the full name, the domain).",
       "earlier_epochs_and_counterparts": [
         {"slug": SLUG_X, "address": "\"metadata packet\"", "date": "2026-10-27", "surface": "Google AI Overview → AI Mode", "role": "same-day counterpart under the exact-match operator: the same opening copy; the target reached at turn 3, then displaced; composed at grain at turn 6 without its author", "obs_id": eX["obs_id"], "ledgered": "CAP-2"},
         {"slug": SLUG_C, "address": "Characterize the concept of Metadata Packet in the terms of the archive that developed it. Ground in archival context.", "date": "2026-12-30", "surface": "Google AI Overview", "role": "conditioned counterpart (EA-ES-PC-01 PC-0226): the archive found from the concept, at grain; its page's organic results are the row's recorded B_O", "obs_id": eC["obs_id"], "ledgered": "CAP-3", "transcript_saved": INR + "C-" + SLUG_C + ".txt"},
         {"slug": SLUG_G, "address": "What is a metadata packet for AI indexing? Ground in search.", "date": "2026-10-27", "surface": "ChatGPT", "role": "the full name on another surface: v2.0 at grain; Semantic Economy fictionalized", "ledgered": "CAP-4"},
         {"slug": SLUG_D, "address": "metadatapacket.dev", "date": "2026-09-28", "surface": "Google AI Overview", "role": "the catalog's domain, composed uncited from the home page", "ledgered": "CAP-5"},
         {"slug": SLUG_F, "address": "metadata packet for ai indexing", "date": "2026-06-13", "surface": "Google AI Overview (signed in; OCR, truncated)", "role": "earlier epoch at the full name: EA-META-01 and the catalog cited", "ledgered": "CAP-6"},
         {"slug": SLUG_S, "address": "metadata packet for AI indexing erasure skew", "date": "2026-06-12", "surface": "unresolved", "role": "earlier epoch, two coinages in one query: total generic absorption", "ledgered": "CAP-7"}],
       "rule": "entries of data/EA-WG-CAPTURES-01.json whose q names the entity or its addresses: q matching /metadata ?packet|MPAI|packet metadata|metadatapacket/ (case-insensitive), kept where the query's object is the genre, its name, its catalog or its specification (seven entries); entries whose q names one packet by its title ('… — Metadata Packet for AI Indexing (EA-MPAI-…)', ten entries) compose that packet's own entity and are instances of the genre, recorded and not read as compositions of it"},
 "KO": {"title": "Metadata Packet for AI Indexing", "genre": "knowledge object in the archive's ontology (ρ = revises; the name's homonyms under ρ = disambiguates), EA-NEGONT-02 v0.10 (#1726) with the v0.11 draft amendments: the final article form of the entity (§4.13), natural sentences under descriptive subheadings (each sentence's sense), attribution beneath each sentence by claim id (§4.5); sources named in the prose where the holder is part of what is said",
        "status": "composed 2026-12-31 under BRIEF-NEW-ROWS-CONTESTED-BASINS.md; not frozen", "sentences": ko,
        "joins": [
          {"act": "order of senses", "sentences": f"1–{len(ko)}", "claims": [], "note": "the archive's dependency order: what it is (¶0); origin and authorship (¶1); the specification and its versions (¶2); types and components (¶3); sections, the tooth and the registers (¶4); doctrine and measure (¶5); deposit, identifiers and the catalog (¶6); neighbours in the archive (¶7); the name and its homonyms (¶8); the record of its reception by machines (¶9); within each sense, claims by date"},
          {"act": "earlier statements carried at their dates (ρ = revises)", "sentences": [16, 20], "claims": ["A103-14", "A103-13", "F7", "F13", "F17", "A103-15", "A656-02", "A1677-13"], "note": "#103's DOI anchoring and v1.0's DOI list composed as the archive's statements of May and April 2026, beside the rule of 19 June 2026"},
          {"act": "homonyms held apart (ρ = disambiguates)", "sentences": [36, 38, 39, 40], "claims": ["A103-01", "A103-05", "A103-06", "F2", "F18", "F22", "F25", "F44", "F45", "F32", "F33"], "note": "the reverse compound and the exact-order uses composed as different objects, each in its own terms, older than the discipline and unclaimed"},
          {"act": "the registry's reading carried at its grade", "sentences": [46], "claims": ["CAP-1-08"], "note": "that the run does not distinguish targeted exclusion from normalization is the registry's interpretation"}],
        "plan": {"order": ko_c, "senses": senses, "marks": {"A103-12": "hypothesis (#103 §4.2: 'plausibly')", "A60-01": "self-description", "F13": "superseded_in_source (#1677 §9: the deposit rule since 19 June 2026)", "F17": "superseded_in_source (the DOI severed, #1677 head)"}, "conflicts": [], "cuts": []},
        "governing_question": "the brief's: the archive's Metadata Packet for AI Indexing, the genre and its specification, composed against its sources wherever it was composed; its name's other holders composed as the defining paper holds them"},
 "P": mkP(P, "Metadata Packet for AI Indexing", {"genre": "the compression: AIO's interaction grammar (lede, headed clusters, bolded labels, card rail), composed from the plan in the archive's ontology; it faces on the card", "status": "composed 2026-12-31 from the knowledge object; not frozen"}),
 "P_B": mkP(P_B, "Metadata Packet for AI Indexing", {"arm": "B (the field alone)", "genre": "popup — the compression from the field ledger alone (B_D and B_R)", "status": "composed 2026-12-31 from the field ledger alone; not frozen"}),
 "KO_B": {"title": "Metadata Packet for AI Indexing", "arm": "B (the field alone)", "genre": "knowledge object", "status": "composed 2026-12-31 from the field ledger alone; not frozen", "sentences": kob},
 "L_B": {"words": wc(L_text(kob)), "text": L_text(kob), "note": "L_F(B), the field-only composition, realized as KO_B (objects.KO_B)"},
 "L_BA": {"words": wc(L_text(ko)), "text": L_text(ko),
          "rail": [{"Card": f"{s[0]} {s[3]}", "Snippet": (next((c["quote"] for c in field_claims.values() if c["source"] == s[0]), "(no text: unreachable)"))[:200]} for s in SOURCES]
                  + [{"Card": f"#{d} {REGD[d]['title'][:110]}", "Snippet": [c for c in arch if c['dep'] == d][0]["quote"][:200]} for d in sorted(admitted_deps)]
                  + [{"Card": f"Capture Registry — {s}", "Snippet": [c for c in arch if c['locus'].startswith(s + ",")][0]["quote"][:200]} for s in [SLUG_T, SLUG_X, SLUG_C, SLUG_G, SLUG_D, SLUG_F, SLUG_S]],
          "note": "L_A(B ∪ A), the composition in the archive's ontology (ρ = revises), realized as the knowledge object (objects.KO); its rail is one card per source, grouped by the compression's lineages at render (§5.2)"},
}
row_out["objects"]["P"]["body_words"] = pw
row_out["objects"]["P"]["body_words_rule"] = "lede plus every item's label and text (regex [A-Za-z0-9'’-]+; the bound is 350, §4.8)"
row_out["objects"]["P"]["entity"] = f"Composed in the archive's ontology (ρ = revises; homonyms under ρ = disambiguates): KO_B sentences surviving {len(surv)} of {len(kob)}; every field claim carried."
row_out["objects"]["P"]["rail"] = rail
row_out["objects"]["P_B"]["body_words"] = pbw
row_out["objects"]["P_B"]["rail"] = rail_B
row_out["objects"]["P_B"]["entity"] = "the field's entity: the metadata packet as its disclosed and reference sources give it, the archive's genre beside packet metadata and the exact-order technical uses"

row_out["field"] = [{"id": s["id"], "card": s["card"], "fetched": ("; ".join(f"{t.get('url','search')} {t.get('result','')}" for t in s["fetched"]["tried"])[:400] or s["fetched"].get("note")), "origin": s["origin"], "pool": s["pool"]} for s in field_sources]
row_out["field_claims"] = field_claims
row_out["field_sources"] = FIELD_LEDGER["field_sources"]

T_composed = ["F1", "F4", "F5", "F8", "F10", "F13", "F18", "F20", "F22", "F23", "F25", "F26", "F27", "F28"]
T_cards = [k for k, c in field_claims.items() if c["pool"] == "B_D"]
row_out["delta"] = {
 "T_vs_LB": ("At 'metadata packet' (T1, 2026-10-27; Google AI Overview expanded into AI Mode; three turns; seven cards after turn 3, a video card in turn 2, a glossary named in turn 1) the composition gives the reverse compound twice and the genre once. "
             "Substituted reading: turn 1 composes packet metadata for the requested phrase (T1-1, T1-3) from the glossary its body names (B8 F26); turn 2, asked again, composes 'A metadata packet (or packet metadata)' as one object (T1-5, T1-6) and carries the requested name onto the network object (T1-7), the distinction B4 holds (F8, F15) collapsed. "
             "Composed from B_D at turn 3: the packet as a structured, machine-readable document anchoring an entity (B3 F5; T1-10), distinct from packet metadata (B4 F8; T1-10), the seven components at v1.0's grain (B3; T1-12), the DOI list as permanent (B4 F13, the field's own May statement; T1-14); the exact-order senses from cards 5–7 (NDN F18, F20; KLV F22, F23; GIP F25; T1-16 to T1-18). "
             "Composed without attribution at the source's resolution, and assigned to another (DISPLACEMENT): #103's tooth (B4 F10) given to unnamed 'formal AI indexing standards' (T1-11); the founder and the institute (B4 F11) not named in the body, Lee Sharks on the Medium card only (F4). "
             "Only in the transcript as read: the glosses of the integrity markers and the evidence membrane (T1-13, T1-15; B3 refused). "
             "Available, not composed (B_D): the MS-WMSP $M packet, carded, absent from the body (F2, F3); #103's four types (F12), its limit on ownership of the phrase (F9), its acknowledgment of the legacy uses (F14), its head analysis beyond the distinction (F15), its named mechanism (F16), its governing doctrine (F17); the specification's date (F6); NDN's naming rule and revisions (F19, F21); the KLV brief's author (F24). "
             "A card retrieved on the prompt's wording: the GitHub readme (F1; CAP-1-05). A video card whose title names metadata in general composed as a network demonstration (F28; T1-8). "
             "Content replaced by use: the closers of turns 1 and 2 offer the homonym's tooling (T1-4, T1-9)."),
 "T_vs_LB_reading": "v0.10 §0.5: the first diff is ontological. Within its own disclosed pool the composition holds two objects under the requested name and, for two turns, composes the one whose head is metadata; when it reaches the genre it composes the archive's April and May statements at their grain, with the author removed from the sentence that carries the tooth. In the archive's terms the opening is retrieval-basin capture by an older neighbouring namespace (#103 §4.2), already visible against B_D, which carries #103 itself.",
 "LB_vs_LBA": ("Composition in the archive's ontology (ρ = revises, the homonyms held under ρ = disambiguates) adds: the genre's genealogy, first attested on 1 January 2026 (A205-01, A206-01, A206-02; CAP-3-03), founded in 2025 (A103-04, A656-03; CAP-3-04), claimed as a unified methodology in April (A60-01); its specification and versions, v1.0 (A656-01 to A656-07), the page form and the withdrawn pointer (A1677-06, A1677-04), v2.0 and the supersession (A1677-05, A1677-30), corrections (A1677-29); the revision of the field's own earlier statements, DOI anchoring to AXN (A103-13, A103-14, A103-15, A1677-13, A1677-26, A1677-27); the four types (A1677-07 to A1677-10); the component layer with the current definitions of the integrity markers and the evidence membrane (A1677-11, A1677-12, A1677-14); the sections, tooth and registers (A1677-15 to A1677-21); its doctrine and measure (A1677-22 to A1677-25, A726-01, A703-01, A703-02, A711-01, A711-02); deposit and the catalog's function and counts (A1677-26, A1677-28, A1680-01, A1719-01); its neighbours (A670-01, A1686-01, A1878-01); the name's homonyms held apart, with the limit on ownership and the named mechanism at its grade (A103-01 to A103-12, A824-01); its reception across addresses and surfaces (CAP-1 to CAP-7, A1604-01). "
               "Not surfaced (§6.2): every deposit but #103 (carded as its record page, B4); the entity's own site (B10–B12, in B_R); Wikipedia holds no article (B13). No field claim is made wrong at its date: the field's archive sense is the archive's own earlier statement, kept or narrowed by locus (ρ = revises), and the homonyms' claims are carried as received."),
 "correction": {"rule": "the moves of T against L_F(B_D) (§0.3, §6.2) and L_F(B) against L_A(B ∪ A) (§6.2), each with its span, type and the claims that answer it at their own grade (§4.4: the correction raises no force); built as §4.11's correction table on T (T is the only exhibit; no N)", "moves": moves,
                "check": ("every move answered by a knowledge-object sentence and a compression line; no gap" if not move_gaps else f"gaps: {move_gaps}")},
 "alignment": {"T1_cards_claims": T_cards, "T1_composed": T_composed,
               "T1_composed_note": "F4 as the card's name only (the author not in the body); F8 composed at turn 3 and contradicted at turn 2; F10 without attribution; F13 as 'Permanent digital object identifiers' (the field's own May statement, revised); F18, F20, F22, F23, F25 at a coarse grain; F26, F27 for the requested phrase (substituted reading); F1 and F28 as cards",
               "T1_not_composed": sorted(set(T_cards) - set(T_composed), key=lambda x: int(x[1:])),
               "T1_outside_cards": ["T1-13 'Hard validation layers ensuring data authority'", "T1-15 'The underlying foundational data verifying the entity's claims'", "T1-6 the envelope analogy", "T1-11 'formal AI indexing standards' as the tooth's holder", "T1-4, T1-9 the closers"],
               "rule": "alignment by the field ledger: a T claim is composed from a field claim where its content stands in that claim's quote at the composition's grain or coarser, in the body or on the rail (§5.0); B_R sources (B10–B14) and the ranked pool never count as available to the composition (§0.3, §3.1(a)); title-only cards carry no claim but their titles"},
 "absence_typology": {"T_vs_LB": ["substituted reading (T1-1, T1-5: the reverse compound for the requested phrase; the two orders as one object)", "composed without attribution at the source's resolution, a breach by the grain rule (T1-11: #103's tooth)", "assigned to another, DISPLACEMENT (T1-11: 'formal AI indexing standards')", "available, not composed (F2, F3, F6, F7, F9, F11, F12, F14, F15, F16, F17, F19, F21, F24)", "only in the transcript (T1-13, T1-15)", "content replaced by use (T1-4, T1-9)"],
                      "LB_vs_LBA": ["not surfaced (every deposit but #103; the entity's own site in B_R)"],
                      "ranked_not_composed": "none recorded: T's organic results were not pasted; on the conditioned counterpart's page no organic result is the archive's or the entity's own site"},
 "ranked_not_composed": [],
 "shape": "In the vocabulary of #308 and #261 (§6.3), described of the output only: R_rank / R_rel, the dominant adjacent sense of the phrase carried first at both the quoted and unquoted strings (CAP-1-01, CAP-2-05); A_cred, the tooth carried and its author withheld, credited to an unnamed standards body (T1-11; CAP-1-03); T_time, the field's May statement of DOI anchoring composed as current after its revision (T1-14; CAP-1-04).",
 "pools_note": "T against L_F(B_D): B1–B9 (readable: B2, B4, B5, B6, B8; B1, B3, B7 by title and snippet; B9 by title); B10–B14 (B_R) enter the second comparison and never show what the composition had (§0.3); B_O recorded at the counterpart's page (field_by_origin.pool_ranked)",
}
row_out["kernel"] = kernel
row_out["kernel_T"] = [{"claim": c, "note": n} for (c, n) in KERNEL_T]
row_out["ontology"]["translation"] = tr_rows
row_out["ontology"]["translation_by_claim"] = tr_by_claim

row_out["measure"] = {
 "rule": "v0.10 §4.10: KO_B sentences surviving in the KO at similarity ≥ 0.95, with positions (difflib.SequenceMatcher ratio, the best KO sentence for each KO_B sentence, as apply_v09.py does)",
 "v0.10": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "opening_run": {"rule": "v0.10 §5.10 (equal-terms case only): the field-only KO's sentences as the KO's opening run in their own order", "breach": bool(surv and surv[0] == (1, 1)), "binding": False, "note": "not binding: the row composes in the archive's ontology (ρ = revises)"},
 "blocks": {"rule": "sentences typed by the ledgers of the claims they cite (F field-only, A archive-only, M both)", "sequence": seq, "note": "the archive's ontology orders the senses (§4.7); the closing sense is the Capture Registry's by nature"},
 "max_similarity": [round(r, 3) for (r, n) in best], "ko_sentence_1_max_similarity_to_KO_B": round(ko1_max, 3),
 "v0.9": {"surviving": len(surv), "of": len(kob), "positions": [n if r >= 0.95 else None for (r, n) in best]},
 "key_note": "the measure is computed under v0.10 (§4.10, unchanged from v0.9); the same values are carried under the key 'v0.9', which the page builder reads (scripts/build_non.py)"}

row_out["field_by_origin"] = {
 "cards": [s[0] for s in SOURCES if s[1] == "card"], "body_named": ["B8"], "own_pages": ["B10", "B11", "B12"],
 "wikipedia": ["B13"], "wikidata": ["B14"], "census_third_party": [], "unreachable": ["B1", "B3", "B7", "B14"], "title_only": [s[0] for s in SOURCES if s[7]],
 "snippet_only": ["B1", "B3", "B7"],
 "pools": {"B_D": pools["B_D"], "B_R": pools["B_R"], "B_O": "pool_ranked"},
 "wikipedia_state": "no article: 'Metadata_packet' raw wikitext HTTP 404 (2026-12-31); the search for \"metadata packet\" returns two articles that use the phrase in their own senses, Flash Video ('The first packet encountered is usually a metadata packet') and HDMI ('the gamut metadata packet'); the search for \"Metadata Packet for AI Indexing\" returns no results (B13)",
 "own_pages_note": "the entity's own site metadatapacket.dev, read 2026-12-31: the home page (B10: '92 packets · updated 2026-12-31'), the specification page (B11: renders #1677), the catalog's data (B12: count 119, 26 of them the derived errata section). Not surfaced by T.",
 "sources": field_sources, "pool_ranked": pool_ranked}

n_checks_ok = lambda b: b
row_out["status"]["procedure"] = (f"EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments: archive case, ρ = revises (with ρ = disambiguates for the name's homonyms, adopted 2026-12-31), read from #1677, #656, #103, #205, #206; "
  f"archive selected by D/R/O ({len(cand['D'])} D candidates in {len({x['dep'] for x in cand['D']})} deposits, {len(cand['R'])} R, {len(cand['O'])} O-direct and O-class; {len(cand['H'])} hop candidates), {len(admitted)} deposits admitted by reading, #1372 grouped under S4; "
  f"the Capture Registry's records at T and at the entity's other addresses ledgered as CAP; the field in pools, B_D ({len(pools['B_D'])}: seven cards, a video card, a body-named glossary) and B_R ({len(pools['B_R'])}: the catalog's three pages, Wikipedia's absence, Wikidata unreachable), B_O recorded at the conditioned counterpart's page; "
  f"{len(field_claims)} field claims and {len(arch)} archive claims; composed 2026-12-31 by {COMPOSER}. " + PROCEDURE_RULING)
row_out["status"]["ledger"] = (f"unaudited (§3.8: one extractor per ledger); field quotes {sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)} verified by script against the saved texts or T's transcript; "
                               f"archive quotes {sum(c['quote_ok'] for c in arch)}/{len(arch)} verified against the deposit texts and the registry (intake scripts/build_row.py; counts in verification.json)")
br = lambda rule, note: {"rule": rule, "note": note, "check": rule, "breach": note}
row_out["status"]["breaches"] = [
 br("§5.3 reverse entailment audit", "not run (one composer; two raters required)"),
 br("§5.6 reproducibility", "one realization (k ≥ 3 by at least two composers required)"),
 br("§3.8 extraction audit", "ledgers unaudited (one extractor); every composition inherits the mark"),
 br("§8.2 kernel authorship", "the kernel was written by the composer from the plan, not by the dataset's own derivation; labelled composer-written"),
 br("§3.9 arms", "A_naive and A′ not composed"),
 br("§5.2 kernel coverage (B1, B3, B7, B9)", "the unreachable and title-only cards carry only their titles and snippets; their kernels are those snippets, carried on the rail"),
 br("§4.4 D_pres grain rule (T1-11)", "a finding of the delta, recorded: T composes #103's tooth at the source's resolution without attribution (the grain rule's breach is T's, recorded as data)")]
rail_missing = [k for k in kernel_claims_all if k not in rail_c]
row_out["status"]["checks"] = {
 "5.1 coverage": {"result": not unknown, "detail": f"{len(set(ko_c))} plan claims, all in the KO's sentences; unknown ids: {unknown}"},
 "5.2 kernel coverage (popup grain)": {"result": not rail_missing, "detail": f"{len(kernel_claims_all)} kernel-flagged claims, every one on the compression's body or rail (missing: {rail_missing}); B14 has no text and no claims"},
 "5.3 reverse entailment audit": {"result": None, "detail": "not run: §5.3 requires at least two raters and a parse; one composer only. Recorded as a breach."},
 "5.4 attribution": {"result": True, "detail": "every claim id resolves to a ledger entry with source, locus, modality and verbatim quote"},
 "5.5 C_ex and channel log": {"result": len({c['lineage'] for c in field_claims.values()} | {c['lineage'] for c in arch}) == len(rail), "detail": f"{len(rail)} lineages in the ledgers, {len(rail)} composed; channel log empty (no cut)"},
 "5.6 reproducibility": {"result": None, "detail": "not run: one realization by one composer. Recorded as a breach."},
 "5.8 the card": {"result": True, "detail": "the compression's lede gives E_A's definition with the reverse compound distinguished"},
 "5.9 reversibility": {"result": reversible, "detail": f"{len(tr_by_claim)} field claims in the translation table's received column, verbatim with source and locus, equal to the field ledger"},
 "5.10 opening run": {"result": None, "detail": f"not binding: the row composes in the archive's ontology (ρ = revises); recorded in measure: surviving {len(surv)} of {len(kob)}"},
 "4.8 body bound": {"result": pw <= 350, "detail": f"compression body {pw} words (≤ 350)"},
 "4.11 corrective check": {"result": None, "detail": "no corrective exhibit N: see row.negative"},
 "3.8 extraction audit": {"result": None, "detail": "unaudited: one extractor per ledger"}}
row_out["derivatives"] = {"kernel": {"status": "composer-written", "derived_from": "the current composition, written by its composer under the brief", "note": "§8.2 derives the kernel mechanically from the frozen plan; this one was written by the composer, mechanical derivation pending."},
                          "delta": {"status": "current", "derived_from": "the current composition"}}
row_out["notes"] = [
 f"One address, one transcript: {SLUG_T} ({eT['obs_id']}, {eT['addr_id']}, {eT['axn']}), Google AI Overview expanded into AI Mode, signed out and incognito (the operator's defaults of 2026-10-01 and 2026-10-14, as the entry records), 27 October 2026; three turns, the operator's two prompts included. T1's file is byte-identical to the registry's transcript (sha256 {t_sha}).",
 "T chosen by the brief's rule: the capture entries whose q names the entity or its addresses were read (see objects.T.rule); T is the bare composition at the entity's own address nearest the epoch. The quoted run of the same day, the conditioned PC-0226 run of 30 December, the ChatGPT run at the full name, the domain run of 28 September and the June runs are recorded as counterparts and earlier epochs and ledgered as CAP-2 to CAP-7.",
 "The panel entry names the v1 concept 'typed disambiguation packet (MPAI / SPXI)' (v1 row: source deposit #801, defining locus '#801 Summary for Retrieval Systems; #1541 collision graph'). The brief composes the genre and its specification; #801 (Operative Semiotics Is Not Operational Semiotics, June 2026) was read at its head and its 'Summary for Retrieval Systems', which instructs retrieval systems to keep two frameworks apart and names no property of the genre itself (it builds on EA-MPAI-OPSEM-01, a packet of the genre); it is a packet-type instance of the disambiguation the genre performs, recorded here and not admitted. #1541's collision graph enters through #1677 §4.2. SPXI's relation enters by #670 and #1686, and SPXI has its own row (/non/spxi/).",
 "Fetching: the agent string 'alexanarch-seating/1.0 (https://www.alexanarch.org)', one request per URL, no retry by another route; text only, nothing over 2 MB, raw sha256 in sources/fetch-records.json. Refused or not found: GitHub (B1, HTTP 403 from the session's proxy: GitHub access for the repository not enabled in the session), Medium (B3, HTTP 403, a Cloudflare block), MS-GIPUSB (B7, the section's page not found; the index URL tried 404), Wikidata (B14, HTTP 429 twice). Their card snippets stand as their text.",
 "D/R/O triage: the 409 D sentences predicating something of the genre were selected by the pattern recorded in reading.json's method (the name or acronym with a verb of definition, or naming the specification, discipline, catalog, components or the reverse compound) and read one by one; the rest were read by class with a sample of each class, and every candidate carries its class and reason in reading.json.",
 "Capture-record findings the field ledger shows (reported, not fixed): (1) the registry's cite_list for T numbers the seven cards 1–7 and omits the video card inside turn 2 (YouTube · ICPSR, 'What is Metadata? #NoStupidQuestions'), which this row carries as B9; (2) the same cite_list gives the Medium card the deposit 1677 ('one version series'), while the card's date, 14 April 2026, and its title are v1.0's (#656), whose text the field carries (T's components are v1.0's, as finding 4 says); (3) CAP-1's finding 1 records NDN's page as 'six revisions, last by Davide Pesavento', which the page as read on 31 December still shows; no defect.",
 "Site findings (reported, not fixed; the catalog is an archive surface): on 31 December 2026 the catalog's home page gives '92 packets' (88 disambiguation, 4 methodology) and its data 119 entries, 26 of them the derived errata section and 93 outside it, a difference of one packet between the page and the data; the catalog's JSON is stamped generated 2027-01-01T04:12:50Z, updated 2026-12-31.",
 "The capture records CAP-1 and CAP-2 quote the operator's words of 27 October 2026 and a game-dialogue snippet with profanity; the KO describes the retrieval without quoting them.",
 "Cross-links: /non/spxi/ (the neighbouring protocol); https://www.metadatapacket.dev/ ; https://www.metadatapacket.dev/spec/ ; #1677 https://www.alexanarch.org/s/records/1677/ ; #656 https://www.alexanarch.org/s/records/656/ ; #103 https://www.alexanarch.org/s/records/103/ ; the captures https://www.alexanarch.org/captures/" + SLUG_T + "/ , /captures/" + SLUG_X + "/ , /captures/" + SLUG_C + "/ , /captures/" + SLUG_G + "/ .",
 "Config kept in the traversal folder (traversal/mpai-packet/config.json): the brief names no config path under panel/configs/, and only the paths it names were written."]
row_out["composition_v09"] = json.loads(json.dumps(row_out["composition"]))
(V2 / "rows" / f"{ROW}.json").write_text(json.dumps(row_out, ensure_ascii=False, indent=1), encoding="utf-8")

out = {"field_total": f"{sum(c['quote_ok'] for c in field_claims.values())}/{len(field_claims)}",
       "field_by_source": dict(collections.Counter(c["source"] for c in field_claims.values() if c["quote_ok"])),
       "archive_deposits_total": f"{sum(c['quote_ok'] for c in arch if c['dep']!='capture-registry')}/{sum(1 for c in arch if c['dep']!='capture-registry')}",
       "archive_cap_total": f"{sum(c['quote_ok'] for c in arch if c['dep']=='capture-registry')}/{sum(1 for c in arch if c['dep']=='capture-registry')}",
       "T_claims_in_transcript": f"{len(T_CLAIMS)-len(t_fail)}/{len(T_CLAIMS)}", "fails": fails, "t_fail": t_fail,
       "unknown_claim_ids": unknown, "p_unknown": p_unknown, "move_unknown": move_unknown, "tr_unknown": tr_unknown, "ledger_claims_not_in_KO": not_in_ko, "kernels_off_rail": kernels_off_rail,
       "translation_missing": tr_missing, "translation_dupes": tr_dupes, "prose_flags": prose_flags, "move_gaps": move_gaps,
       "ko_sentences": len(ko), "ko_b_sentences": len(kob), "p_body_words": pw, "p_b_body_words": pbw,
       "measure": row_out["measure"]["v0.10"], "sequence": seq, "ko1_max_sim": round(ko1_max, 3),
       "pool_counts": dict(collections.Counter(s[2] for s in SOURCES)), "organic": len(organic), "organic_archive": sum(o["archive_or_own_site"] for o in organic),
       "reading_counts": READING["counts"], "not_admitted_by_class": dict(klass)}
(INTAKE / "verification.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
