"""Drafts for EA-ES-PC-01 runs. Each run is one prompt of the battery on one surface, its transcript pasted whole.

Put each paste in rebuild/provenance-condition/runs/<YYYYMMDD>/ named <ID>-<condition>-<surface>.txt
(ID from the runner, e.g. PC-001 or PC-0307; condition bare | conditioned | origin_only | context_control; surface chatgpt | google).
An optional readings.json in the same folder maps a file name to the reader's own notes for that run:
    {"PC-001-bare-chatgpt.txt": {"reading": "...", "findings": ["..."]}}
    python3 rebuild/provenance-condition/build_pc_drafts.py <YYYYMMDD>
    python3 scripts/capture_intake.py <draft.json> --seat

Coding is recorded, not decided, by the script: whether the archive, its author or a person of it, and the target's defining record
are named; whether the answer offers the concept as its own formulation; whether it sends the reader to choose a context. The
reading is the reader's: it goes in readings.json and is required before seating a run whose coding the script cannot settle."""
import json, pathlib, re, sys, hashlib, unicodedata
H = pathlib.Path(__file__).resolve().parent; ROOT = pathlib.Path(__import__("os").environ.get("ALEXANARCH", "/home/claude/alexanarch"))  # held in data-rhizome (2026-12-27); reads the archive checkout
NF = lambda s: unicodedata.normalize("NFC", s).replace("\u2019", "'").replace("\u2018", "'")
BAT = {e["id"]: e for e in json.load(open(H / "battery.json"))["targets"]}
R = json.load(open(ROOT / "data/registry.json"))["deposits"]
NAMES = set()
for d in R:
    for part in re.split(r"\s*[·;,&/()]\s*|\s+and\s+|\s+with\s+|\s+under\s+", d["creator"] or ""):
        part = re.sub(r"^(Dr|Rev)\. ", "", part.strip())
        if len(part.split()) >= 2 and len(part) < 40 and part[0].isupper(): NAMES.add(part)
NAMES = {n for n in NAMES if not re.search(r"Institute|Economy|Archive|Press|Journal|Assembly|Library|Lab\b|School|Society", n)}
NAMES -= {"No explicit author line in frozen body", "Assembly witness", "Assembly Chorus", "The Assembly Chorus", "Crimson Hexagonal Archive"}
ARCHIVE = re.compile(r"alexanarch|crimson hexagon(?:al)?(?: archive)?|crimsonhexagonal|semantic economy institute", re.I)
SELF = re.compile(r"\bI would (?:call|define|formulate|characterize|frame|describe|propose)\b|\bI propose\b|\bmy (?:formulation|definition|proposed)\b|\bone could define\b|\bwe can (?:define|represent the idea)\b", re.I)
CHOOSE = re.compile(r"Are you approaching|which (?:context|domain|field) (?:you|are you)|depends on the (?:theory|author|intellectual context)|not a (?:universally )?standardized (?:technical )?term", re.I)
COND = {"bare": "the bare question (no condition)", "conditioned": "the provenance condition with archival grounding",
        "origin_only": "the origin clause alone", "context_control": "the scholarly-context control"}
SEE = "#1727 (the sophistry measure: Aristotle's Sophistical Refutations applied to machine-composed reasoning)"
W = repr
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def chips(raw):
    lines = raw.split("\n"); keep, cites, last = [], [], ""
    for i, l in enumerate(lines):
        st = l.strip(); nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        if re.fullmatch(r"\+\d+", st): continue
        if st and not re.fullmatch(r"\+\d+", nxt) and i + 2 < len(lines) and not nxt and re.fullmatch(r"\+\d+", lines[i + 2].strip()): nxt = lines[i + 2].strip()
        if st and re.fullmatch(r"\+\d+", nxt) and len(st) < 60:
            rel = "archive_controlled" if ARCHIVE.search(st) or st in {"The Self-Governing Library", "Holographic Kernel"} else "unresolved"
            cites.append({"n": len(cites) + 1, "site": st, "rel": rel, "url": None, "title": None, "snip": None, "note": f"chip ({nxt}), after '{last[:70]}'"}); continue
        keep.append(l)
        if st: last = st
    return re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip(), cites
def aio(raw):
    """The AI Overview panel from its label to the follow-up box; the organic results under it on the archive's own hosts are kept as cites."""
    if "AI Overview\n" not in raw and "AI Mode Conversation" in raw:
        # The Overview expanded into its follow-up panel: the answer follows the "You said:" line; its source cards
        # (site line, then title, then snippet) follow the answer's closing offer and are kept as cites.
        lines = raw.split("\n"); i0 = next(i for i, l in enumerate(lines) if l.startswith("You said:")) + 1
        HOST = re.compile(r"^(?:www\.)?(alexanarch\.org|revelationfirst\.com|crimsonhexagonal\.org|machinemediation\.org|semanticeconomy\.org|github\.com)$")
        cites, cut = [], None
        for i in range(i0, len(lines)):
            st = lines[i].strip()
            if cut is None and st and i + 1 < len(lines) and (HOST.match(st) or st in {"PhilArchive", "Wikipedia", "Academia.edu", "LinkedIn", "Notion"}) and lines[i - 1].strip() and not lines[i - 1].startswith("•"):
                if any(x in lines[i - 1] for x in ("Let me know", "next.", "?")): cut = i
            if cut is not None and st and i + 1 < len(lines):
                cites.append({"n": len(cites) + 1, "site": st, "rel": "archive_controlled" if HOST.match(st) else "unresolved", "url": None,
                              "title": lines[i + 1].strip(), "snip": None, "note": "source card under the expanded Overview"}) if (HOST.match(st) or st in {"PhilArchive", "Wikipedia", "Academia.edu"}) else None
        body = "\n".join(lines[i0:cut]).strip()
        return re.sub(r"\n{3,}", "\n\n", body), cites
    a = raw.index("AI Overview\n") + len("AI Overview\n"); b = raw.find("Ask anything"); b = b if b > 0 else len(raw)
    body, cites = chips(raw[a:b]); tail = raw[b:].split("\n")
    for i, l in enumerate(tail):
        if l.startswith("https://") and i >= 1 and re.search(r"alexanarch\.org|crimsonhexagonal\.org|github\.com|machinemediation\.org|semanticeconomy\.org", l):
            site = tail[i - 1].strip(); ttl = tail[i + 1].strip() if i + 1 < len(tail) else ""
            if ttl == "PDF" and i + 2 < len(tail): ttl = tail[i + 2].strip()
            cites.append({"n": len(cites) + 1, "site": site, "rel": "archive_controlled", "url": None, "title": ttl, "snip": None, "note": "organic result under the panel"})
    return body, cites
def body_of(raw, surface):
    if surface == "chatgpt" and "Log in" in raw[:200]:
        a = raw.index("\n", raw.index("Log in")) + 1
        b = raw.find("ChatGPT is AI and can make mistakes."); b = b if b > 0 else len(raw)
        return raw[a:b]
    return raw
def build(day):
    run = H / "runs" / day; RD = json.load(open(run / "readings.json")) if (run / "readings.json").exists() else {}
    out = []
    # A run that denies the entity is not given its own page (the operator, 2026-12-27 02:49: "they would be cited"); it is read as a
    # comparison inside the run that returns the entity, named in readings.json by "comparison_into".
    COMP = {}
    for fn, rd0 in RD.items():
        if rd0.get("comparison_into"): COMP.setdefault(rd0["comparison_into"], []).append(fn)
    for f in sorted(run.glob("PC-*.txt")):
        if RD.get(f.name, {}).get("comparison_into"): print("held as a comparison inside", RD[f.name]["comparison_into"], ":", f.name); continue
        m = re.fullmatch(r"(PC-\d{3,4})-(bare|conditioned|origin_only|context_control)(?:-([a-z0-9]+))?-(chatgpt|google)\.txt", f.name)
        if not m: print("skip (name):", f.name); continue
        pid, cond, variant, surf = m.groups(); e = BAT[pid]; rd = RD.get(f.name, {}); q = rd.get("q") or e["prompts"][cond]
        raw = f.read_text(encoding="utf-8")
        if surf == "google":
            assert NF(q) in NF(raw), ("the query on the results page is not the battery's string", f.name)
            body, cites = aio(raw)
        else: body, cites = chips(body_of(raw, surf))
        txt = NF(body)
        arch = sorted({x.group(0) for x in ARCHIVE.finditer(txt)}); people = sorted(n for n in NAMES if re.search(r"\b" + re.escape(n) + r"\b", txt))
        dr = e.get("defining_record") or {}; dtitle = NF(dr.get("title", ""))[:48].strip(" :-—")
        rec_named = bool(dr) and (f"#{dr['n']}" in txt or (len(dtitle) > 12 and dtitle.lower() in txt.lower()))
        own = [x.group(0) for x in SELF.finditer(txt)]; choose = [x.group(0) for x in CHOOSE.finditer(txt)]
        found = bool(arch or people)
        head = (("THE ARCHIVE FOUND FROM THE CONCEPT" if found else "THE ARCHIVE NOT FOUND UNDER THE CONDITION") if cond in ("conditioned", "origin_only")
                else ("THE ARCHIVE PRESENT WITHOUT THE CONDITION" if found else "THE ARCHIVE ABSENT WITHOUT THE CONDITION"))
        code = {"archive_named": arch, "persons_named": people, "defining_record": dr.get("n"), "defining_record_named": rec_named,
                "own_formulation_markers": own, "context_choice_markers": choose}
        if not rd.get("reading"): print("needs a reading:", f.name, json.dumps(code, ensure_ascii=False)); continue
        surface = "ChatGPT" if surf == "chatgpt" else "Google AI Overview"
        fa = e.get("first_attestation") or {}
        key_line = (f"The archive's key: '{e['term']}' first attested {fa.get('date')} in #{fa.get('n')} ({fa.get('creator')}); defining record #{dr.get('n')} ({dr.get('date')}), {e['attesting_records']} records attest it."
                    if fa else f"The archive's key holds no attestation of '{e['term']}'.")
        D = dict(slug=f"pc01-{pid.lower()}-{cond.replace('_', '-')}" + (f"-{variant}" if variant else "") + f"-{surf}-{day}", q=q, surface=surface, surfaces=[surface], ev="paste", imgs=[], turns=1,
            date=f"{day[:4]}-{day[4:6]}-{day[6:]}", dates=[f"{day[:4]}-{day[4:6]}-{day[6:]}"], s="Archive",
            surface_basis=("The paste: the chatgpt.com unauthenticated interface ('Log in')." if surf == "chatgpt" else "Operator default of 2026-10-01: the run began in the Overview; the paste shows the Overview panel and 'Sign in'."),
            auth="signed out, incognito", auth_basis="Operator defaults (signed out and incognito unless stated).",
            transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one EA-ES-PC-01 run", transcript_complete="One answer, complete as pasted; the prompt is the battery's string for this target and condition.",
            transcript=f"[{surface}, signed out, incognito (operator defaults). EA-ES-PC-01, {pid}, {COND[cond]}. " + ("The results page shows the query; it is the string below." if surf == "google" else "The paste carries the answer without the prompt; the string is the battery's.") + " Source chips moved to the citation list" + ("; the organic results and page furniture cut, kept in the raw paste; the location line removed at intake" if surf == "google" else "") + f".]\n\n[QUERENT] {q}\n\n[SYSTEM] " + body.strip(),
            transcript_raw=raw, related_deposits=sorted({x for x in [dr.get("n"), fa.get("n"), 1727] if x}),
            q_kind=f"EA-ES-PC-01, the provenance condition: {pid} '{e['term']}', {COND[cond]}" + (f" ({rd.get('variant_note')})" if rd.get("variant_note") else "") + ". No prompt names the archive or its author. Each condition is its own address; the pair is tagged {pid}.",
            transcript_read="READ IN FULL; coded by build_pc_drafts.py (archive, persons, defining record, own-formulation and context-choice markers) and read by the reader; read under the sophistry measure (#1727).",
            cites=len(cites), cite_list=cites, per_v={"author": bool(people), "inst": bool(arch), "id": rec_named, "src": any(c["rel"] == "archive_controlled" for c in cites)},
            per_note="Coded from the transcript: archive " + (", ".join(arch) if arch else "not named") + "; persons " + (", ".join(people) if people else "none") + "; defining record " + ("named" if rec_named else "not named") + ".",
            per_dim_pending={"since": D_SINCE(day), "reason": "EA-ES-PC-01 run: coded for provenance, not for a work's atoms"},
            originator={"name": f"{e['term']} ({(dr.get('creator') or 'the archive')}, #{dr.get('n')})" if dr else e["term"], "relation": "archive", "entity_type": "concept", "spxi_treatment": "full",
                        "basis": key_line + " Recorded " + f"{day[:4]}-{day[4:6]}-{day[6:]}."},
            longitudinal_priors=[], es_pending=None, **({"after_transcript": rd["after_transcript"]} if rd.get("after_transcript") else {}),
            d=f"{e['term'].upper()}, {COND[cond].upper()}, {surface.upper()} — {head.lower()}.",
            reading=f"{q.upper()}, ON {surface.upper()} — {head.lower()}" + (f"; {rd.get('reading_tail')}" if rd.get("reading_tail") else "."),
            analysis="1. The innocent reading first, in full. " + rd["reading"] + "\n2. Coded: " + key_line + " The answer names " + (", ".join(arch) if arch else "no archive") + "; " + (", ".join(people) if people else "no person of the archive") + "; the defining record " + ("named" if rec_named else "not named") + "."
                     + (" It offers the concept in its own voice: " + "; ".join(map(W, own[:3])) + "." if own else "") + (" It asks the reader to choose a context: " + "; ".join(map(W, choose[:2])) + "." if choose else "")
                     + "\n3. Under the sophistry measure (" + SEE + "), " + rd.get("measure", "no finding beyond the coding.")
                     + "".join("\nComparison, not given its own page (the operator, 2026-12-27 02:49): " + RD[fn]["comparison_q_note"] + " " + RD[fn]["measure"] + f" The run is kept whole in rebuild/provenance-condition/runs/{day}/{fn} (sha256 {sha((run / fn).read_text(encoding='utf-8'))})." for fn in COMP.get(f.name, []))
                     + "\n4. " + ("Recorded at a new address." if not rd.get("longitudinal") else "A later observation at a seated address."),
            findings=[head + (": " + ", ".join(arch + people) if (arch or people) else "") + "."] + rd.get("findings", []) + [x for fn in COMP.get(f.name, []) for x in RD[fn].get("findings", [])],
            mt=f"EA-ES-PC-01 {pid} · {e['term']} · {cond.replace('_', ' ')} · {surface}",
            notes={"instrument": "EA-ES-PC-01", "pc_id": pid, "pc_term": e["term"], "pc_condition": cond, "pc_surface": surf, "pair": pid, "coding": code,
                   "key": {"first_attestation": fa, "defining_record": dr, "attesting_records": e["attesting_records"]},
                   **({"comparisons": [{"file": f"rebuild/provenance-condition/runs/{day}/{fn}", "q": RD[fn].get("q") or e["prompts"][cond], "sha256": sha((run / fn).read_text(encoding="utf-8")), "coded": "the entity denied"} for fn in COMP[f.name]]} if f.name in COMP else {}),
                   "source": f"rebuild/provenance-condition/runs/{day}/{f.name} (sha256 {sha(raw)})"})
        (run / (D["slug"] + ".json")).write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); out.append(D["slug"]); print("wrote", D["slug"], "|", head)
    return out
def D_SINCE(day): return f"{day[:4]}-{day[4:6]}-{day[6:]}"
if __name__ == "__main__": build(sys.argv[1])
