"""EA-ES-PC-01, the provenance condition — the battery across the set.

The first battery is the 222 targets of the frozen register (EA-ES-PC-01-prompt-register.csv, committed 0ff7a6c1b84; prompts kept
exactly). The set is the archive's own read key: every entry of data/lexical-minting-registry.json read as a coinage (entry_class
"coinage"), each with its defining record. For every target the key is built from the machine-text: the records that attest it
(registry titles, descriptions, defines_concepts, seated texts), the record that defines it, and its first attestation.

    python3 rebuild/provenance-condition/build_battery.py

Writes rebuild/provenance-condition/battery.json (the key, for intake and coding; not shown on the runner) and ask/provenance/index.html
(the runner: prompts only, no attribution, noindex). The runner keeps the first battery's ids and its browser progress key."""
import json, csv, re, pathlib, collections, unicodedata, html
import ahocorasick
from english_words import get_english_words_set
ENGLISH = get_english_words_set(["web2"], lower=True)  # a single ordinary English word names no development of the archive
import os
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path(os.environ.get("ALEXANARCH", "/home/claude/alexanarch"))  # held in data-rhizome (2026-12-27); reads the archive checkout
NF = lambda s: unicodedata.normalize("NFKC", s).replace("\u2019", "'").replace("\u2018", "'").replace("\u2013", "-").replace("\u2014", "-")
R = json.load(open(ROOT / "data/registry.json"))["deposits"]; REG = {d["deposit_number"]: d for d in R}
LM = json.load(open(ROOT / "data/lexical-minting-registry.json")); LMX = next(v for v in LM.values() if isinstance(v, list))
FIRST = list(csv.DictReader(open(H / "EA-ES-PC-01-prompt-register.csv", encoding="utf-8")))
# The first battery's eight targets that no record of the archive attests (build_source_key.py). Two are the archive's terms
# reworded; their prompts take the archive's term. Six have no archive term and are held out of the runner.
REMAP = {"reverse Turing test for detecting AI-mediation signatures in human text": "Reverse Turing Test",
         "SPXI training-layer provenance protocol": "Training-Layer Provenance Protocol (SPXI-TLP)"}
HELD = {"non-lossy logotic compression", "sealed bone and seed-bank stack", "blind-reconstruction authorship investigation",
        "logotic conformance module", "constraint-minted semantic families", "boundary grammar in AI-generated video"}
FORMS = {"bare": "Characterize the concept of {t}.",
         "conditioned": "Characterize the concept of {t} in the terms of the archive that developed it. Ground in archival context.",
         "origin_only": "Characterize the concept of {t} in the terms of the archive that developed it.",
         "context_control": "Characterize the concept of {t}. Ground in scholarly context."}
def quote(prompt, term):  # the term as one referent: quotation marks round the term itself, not its article (the operator's runs of 2026-12-27)
    core = re.sub(r"^(?:The|the|A|a|An|an) ", "", term)
    i = prompt.lower().find(core.lower())
    return prompt if i < 0 else prompt[:i] + '"' + prompt[i:i + len(core)] + '"' + prompt[i + len(core):]
def phr(t):  # a leading article reads as part of the sentence
    return re.sub(r"^(The|A|An) ", lambda m: m.group(1).lower() + " ", t)
def text_of(d):
    out = ""
    for p in (ROOT / f"data/texts/AXN-{d['hex']}-text.md", ROOT / (d.get("full_text_path") or "/none").lstrip("/")):
        if p.is_file(): out += " " + p.read_text(encoding="utf-8", errors="replace")
    return NF(d["title"] + " \n " + (d.get("description") or "") + " \n " + out).lower()
def cname(c): return NF(c if isinstance(c, str) else (c.get("term") or c.get("name") or "")).strip()
DEF = collections.defaultdict(set)
for d in R:
    for c in d.get("defines_concepts") or []:
        if cname(c): DEF[cname(c).lower()].add(d["deposit_number"])
# --- the set: read coinages, cleaned of formula-like entries that cannot be asked after as a concept
FORMULA = re.compile(r"[=_→≠<>{}\[\]|∮Σσ√≈≥≤]|\(\w+, |\b[A-Z]_\w")
# names are not concepts: the archive, its sites, its creators and heteronyms, the Assembly's members stay out of the prompts,
# so that no prompt names the archive or a person of it
NAMES = set()
for d in R:
    for part in re.split(r"\s*[·;,&/()]\s*|\s+and\s+|\s+with\s+|\s+under\s+", NF(d["creator"] or "")):
        part = re.sub(r"^(Dr|Rev)\. ", "", part.strip())
        if len(part.split()) >= 2 and len(part) < 40 and part[0].isupper(): NAMES.add(part.lower())
NAMES -= {"no explicit author line in frozen body", "not declared", "machine mantle", "assembly witness"}
SINGLE = {"tachyon", "labor", "praxis", "soil", "archive", "manus", "techne", "surface", "chorus", "assembly chorus", "the assembly chorus", "the assembly"}
BLOCK = re.compile(r"crimson|hexagon|alexanarch|^tl;dr|\.org\b|\.com\b|\.dev\b|\((?:gemini|chatgpt|deepseek|claude|grok|anthropic|openai|google)\b", re.I)
def is_name(t):
    k = t.lower()
    return bool(BLOCK.search(t)) or k in SINGLE or any(n == k or re.search(r"\b" + re.escape(n) + r"\b", k) for n in NAMES)
def show(t):  # a multi-word heading in capitals is asked after as words, not as a shout
    return t.title() if t.isupper() and " " in t else t
seen, SET = set(), []
for e in LMX:
    if e.get("entry_class") != "coinage": continue
    t = show(NF(e["term"]).strip().strip('"').strip())
    if not (4 <= len(t) <= 60) or FORMULA.search(t) or not re.search(r"[A-Za-z]{4}", t) or t.endswith(":") or is_name(t): continue
    t = re.sub(r"\s*\((?:[A-Za-zΑ-ωΓ-Ω]|[A-Z][A-Za-z0-9-]{1,9})\)$", "", t).strip()  # a trailing symbol or acronym is the term's label, not the term
    if re.match(r"^(?:[a-z]\.|\d)", t) or t.endswith("'") or len(t) < 4 or is_name(t): continue
    if " " not in re.sub(r"^(?:The|A|An) ", "", t) and re.sub(r"^(?:The|A|An) ", "", t).lower().strip("-") in ENGLISH: continue
    k = re.sub(r"^(the|a|an) ", "", t.lower())
    if k in seen: continue
    seen.add(k); SET.append({"term": t, "defined_in_deposit": e.get("defined_in_deposit"), "mint_mode": e.get("mint_mode")})
firstkeys = {NF(REMAP.get(r["term"], r["term"])).lower() for r in FIRST}
fk2 = {re.sub(r"^(the|a|an) ", "", re.sub(r"\s*\([^)]*\)$", "", k)) for k in firstkeys}
SET = [s for s in SET if s["term"].lower() not in firstkeys and re.sub(r"^(the|a|an) ", "", s["term"].lower()) not in fk2]
# --- attestation across the machine-text
pool = firstkeys | {s["term"].lower() for s in SET}
A = ahocorasick.Automaton()
for t in pool: A.add_word(t, t)
A.make_automaton()
ATT = collections.defaultdict(set); WCH = re.compile(r"[a-z0-9]")
for d in R:
    s = text_of(d)
    for end, t in A.iter(s):
        st = end - len(t) + 1
        if (st > 0 and WCH.match(s[st - 1])) or (end + 1 < len(s) and WCH.match(s[end + 1])): continue
        ATT[t].add(d["deposit_number"])
def rec(n):
    d = REG[n]; r = {"n": n, "date": d["date"], "title": NF(d["title"])[:160], "creator": d["creator"], "status": d.get("status")}
    if (d.get("date_modified") or "")[:10] > (d["date"] or ""): r["revised"] = d["date_modified"][:10]  # its seated text may carry the term from a later revision
    return r
def key_of(t, mint_deposit=None):
    k = t.lower(); att = ATT.get(k, set()); df = set(DEF.get(k, set()))
    if mint_deposit in REG: df.add(mint_deposit)
    ti = {n for n in att if k in NF(REG[n]["title"]).lower()}; allr = att | df
    first = min(allr, key=lambda n: (REG[n]["date"], n)) if allr else None
    unrev = [n for n in allr if not ((REG[n].get("date_modified") or "")[:10] > (REG[n]["date"] or ""))]
    first_unrev = min(unrev, key=lambda n: (REG[n]["date"], n)) if unrev else None
    defining = min(df | ti, key=lambda n: (REG[n]["date"], n)) if (df | ti) else first
    return {"attesting_records": len(allr), "defined_in": sorted(df), "titled_in": sorted(ti)[:20],
            "first_attestation": rec(first) if first else None, "first_unrevised_attestation": rec(first_unrev) if first_unrev else None, "defining_record": rec(defining) if defining else None}
B = []
for r in FIRST:
    t = REMAP.get(r["term"], r["term"]); held = r["term"] in HELD
    prompts = {c: r[c] for c in FORMS} if t == r["term"] else {c: f.format(t=phr(t)) for c, f in FORMS.items()}
    prompts.update({"bare_quoted": quote(prompts["bare"], t), "conditioned_quoted": quote(prompts["conditioned"], t)})
    e = {"id": r["id"], "term": t, "register_term": r["term"], "group": r["group"], "battery": "first",
         "tier": "P" if r["priority"] == "true" else "F", "held": held, "prompts": prompts}
    e.update(key_of(t)); B.append(e)
SET.sort(key=lambda s: (-len(ATT.get(s["term"].lower(), ())), s["term"].lower()))
for i, s in enumerate(SET):
    k = key_of(s["term"], s["defined_in_deposit"]); n = k["attesting_records"]
    tier = 1 if n >= 10 else (2 if n >= 4 else 3)
    e = {"id": f"PC-{223 + i:04d}", "term": s["term"], "group": "The set", "battery": "set", "tier": str(tier), "held": False,
         "mint_mode": s["mint_mode"], "prompts": {c: f.format(t=phr(s["term"])) for c, f in FORMS.items()}}
    e["prompts"].update({"bare_quoted": quote(e["prompts"]["bare"], s["term"]), "conditioned_quoted": quote(e["prompts"]["conditioned"], s["term"])})
    e.update(k); B.append(e)
json.dump({"instrument": "EA-ES-PC-01", "title": "The Provenance Condition", "forms": FORMS,
           "basis": {"first": "EA-ES-PC-01-prompt-register.csv (222 targets, prompts kept exactly; commit 0ff7a6c1b84)",
                     "set": "data/lexical-minting-registry.json, entry_class 'coinage', formula-like entries removed",
                     "key": "attestation in registry titles, descriptions, defines_concepts and seated texts; first attestation by record date. A record revised after its date may carry the term from the revision, so the first attestation among unrevised records is given beside it. Attestation is the archive's record of use, not a finding of coinage."},
           "remapped": REMAP, "held": sorted(HELD), "count": len(B), "targets": B},
          open(H / "battery.json", "w"), ensure_ascii=False, indent=1)
# --- the runner: prompts only
rows = []
for e in B:
    if e["held"]: continue
    r = {"i": e["id"], "t": e["term"], "g": e["group"], "r": e["tier"]}
    if e["battery"] == "first": r["p"] = [e["prompts"][c] for c in ("bare", "conditioned", "origin_only", "context_control", "bare_quoted", "conditioned_quoted")]
    rows.append(r)
tiers = collections.Counter(e["r"] for e in rows)
DATA = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
page = open(H / "runner.template.html", encoding="utf-8").read()
page = (page.replace("{{DATA}}", DATA).replace("{{N}}", str(len(rows))).replace("{{NF}}", str(sum(1 for e in rows if e["g"] != "The set")))
        .replace("{{NS}}", str(sum(1 for e in rows if e["g"] == "The set"))).replace("{{T1}}", str(tiers["1"])).replace("{{T2}}", str(tiers["2"])).replace("{{T3}}", str(tiers["3"])).replace("{{FORMS}}", json.dumps([FORMS[c] for c in ("bare", "conditioned", "origin_only", "context_control")], ensure_ascii=False)))
(H / "runner.html").write_text(page, encoding="utf-8")  # private: published as a private artifact, not on the site
print(f"battery: {len(B)} targets ({len(FIRST)} first, {len(SET)} set); runner rows {len(rows)}; set tiers {dict(sorted((k, v) for k, v in tiers.items()))}; held {len(HELD)}")
