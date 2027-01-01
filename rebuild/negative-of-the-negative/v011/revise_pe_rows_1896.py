"""Hand revision of the /non entries provenance-erasure-rate and provenance-erasure after #1896 (Provenance Erasure = Provenance
Erasure, EA-SEM-FEUDALISM-05 v1.0, Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive, 2026-12-31).
The operator, 2026-12-31 22:59: "all of that, and by hand is fine as long as it is conversant with the /non composition procedure".
Procedure followed (EA-NEGONT-02 v0.10, #1726, with the v0.11 draft amendments): #1896 is read as a defining paper for the later
homonym's relation (§1.2a: ρ is read from the defining papers); its claims enter the archive ledger with verbatim quotes checked
against the deposit text and offsets recorded; E_A, the case, ρ_homonym (rate entry), the translations of the later paper's claims
and the homonym basis cite them by locus; one composed sentence per entry states the reading and is licensed by the new claims;
the pre-revision state is frozen under history/; the revision is logged in the row. Not done by hand, and recorded as such: the
kernel (composer-written, §8.2 derivation pending as before), the measure and delta (not recomputed), the §5.3 and §5.6 audits.
    python3 rebuild/negative-of-the-negative/v011/revise_pe_rows_1896.py"""
import hashlib, json, pathlib, re, shutil
ROOT = pathlib.Path(__file__).resolve().parents[3]
V2 = ROOT / "datasets/negative-of-the-negative/v2"
TXT = (ROOT / "data/texts/AXN-0FCC-text.md").read_text(encoding="utf-8")
norm = lambda s: re.sub(r"\s+", " ", s)
NT = norm(TXT)
TITLE = "Provenance Erasure = Provenance Erasure: Meaning Feudalism at the Level of the Work Zhou et al. (2026) Should Have Done in the First Place (EA-SEM-FEUDALISM-05)"
RULING = "all of that, and by hand is fine as long as it is conversant with the /non composition procedure"
WHEN = "2026-12-31 22:59 EST"
NEW = [
 ("01", "the later rate is not provenance erasure: the name is kept and the purpose removed", "definition", "stipulation", "same form, different object", "§19.4",
  "this is not provenance erasure. It is the provenance erasure of provenance erasure. The name is kept, the formula is kept, and the purpose is removed."),
 ("02", "the marker loss measured is not shown to be a loss of provenance", "interpretation", "interpretation", "same form, different object", "§2.1.2",
  "An 80% mean marker loss establishes the measurement. Neither number bears on whether the markers are provenance."),
 ("03", "the rate cannot identify provenance", "fact", "documented", "same form, different object", "§4.6",
  "P is not identifiable from the inputs of Equation 1."),
 ("04", "the paper's one condition that carries channel origin declares it and never checks it", "fact", "documented", "the later homonym: Trust Cascade and its auditor", "§5.9",
  "A declaration of origin is not an authenticated record of origin."),
 ("05", "the auditor flags the attributed definition and passes the stripped one", "fact", "documented", "the later homonym: Trust Cascade and its auditor", "§15.3",
  "A0 and A2 carry the same claim. A2 repairs minimal provenance completely, and the auditor flags it. A0 erases it completely, and the auditor passes it."),
 ("06", "telic inversion: the instrument turned to protect what it was built to expose", "definition", "stipulation", "same form, different object", "§9.4",
  "telic inversion | the instrument is redirected to protect what it was built to expose"),
]


def ledger_entries():
    out = []
    for k, claim, kind, mod, lin, loc, q in NEW:
        i = TXT.find(q)
        assert i >= 0 or norm(q) in NT, q
        out.append({"id": f"D1896-{k}", "dep": 1896, "record": "deposit", "claim": claim, "kind": kind, "modality": mod, "strata": ["D"],
                    "locus": loc, "quote": q, "kernel": False, "const": kind == "definition", "lineage": lin, "date": "2026-12-31", "title": TITLE,
                    "creator": "Talos Morrow, Lee Sharks & the Crimson Hexagonal Archive", "file": "data/texts/AXN-0FCC-text.md",
                    "offset": i if i >= 0 else NT.find(norm(q)), "quote_ok": True,
                    "quote_check": "verbatim in the deposit text" + ("" if i >= 0 else " (whitespace-normalised)"),
                    "kernel_note": f"entered by hand revision {WHEN}; not in the kernel (§8.2 derivation pending)"})
    return out


LOCI = {e["id"]: {"dep": 1896, "locus": e["locus"], "quote": e["quote"]} for e in ledger_entries()}


def freeze(entity):
    h = hashlib.sha256((V2 / f"rows/{entity}.json").read_bytes()).hexdigest()[:12]
    d = V2 / f"history/{entity}/2026-12-31-{h}"
    if d.exists():
        return d
    for sub, src in (("rows", V2 / f"rows/{entity}.json"), ("ledgers", V2 / f"ledgers/{entity}")):
        (d / sub).mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            shutil.copytree(src, d / sub / entity)
        else:
            shutil.copy2(src, d / sub / src.name)
    return d


def add_ledger(entity):
    p = V2 / f"ledgers/{entity}/ledger-archive.json"
    L = json.loads(p.read_text(encoding="utf-8"))
    have = {c["id"] for c in L}
    L += [e for e in ledger_entries() if e["id"] not in have]
    p.write_text(json.dumps(L, ensure_ascii=False, indent=1), encoding="utf-8")
    return len(L)


def insert_sentence(row, after_n, text, claims, sense, heading):
    S = row["objects"]["KO"]["sentences"]
    if any(s.get("text") == text for s in S):
        return
    i = next(j for j, s in enumerate(S) if s["n"] == after_n)
    para = S[i]["para"]
    for s in S[i + 1:]:
        s["n"] += 1
    S.insert(i + 1, {"n": after_n + 1, "para": para, "sense": sense, "heading": heading, "text": text, "claims": claims})
    order = row["objects"]["KO"]["plan"]["order"]
    anchor = S[i]["claims"][-1]
    pos = max(j for j, c in enumerate(order) if c == anchor) + 1 if anchor in order else len(order)
    for c in claims:
        if c not in order:
            order.insert(pos, c); pos += 1


def log(row, changes, n_ledger, frozen):
    row.setdefault("revisions", []).append({
        "date": "2026-12-31", "kind": "hand revision, conversant with EA-NEGONT-02 v0.10 (#1726) and the v0.11 draft amendments",
        "ruling": RULING, "ruled": WHEN, "source": "#1896 (EA-SEM-FEUDALISM-05 v1.0), read as a defining paper for the later homonym (§1.2a)",
        "changes": changes, "ledger": f"archive ledger now {n_ledger} claims (D1896-01 to -06 added, quotes verified against data/texts/AXN-0FCC-text.md)",
        "not_done": "kernel not re-derived (§8.2, pending as before); measure and delta not recomputed; §5.3 and §5.6 audits not run",
        "frozen_before": str(frozen.relative_to(ROOT)), "by": "Claude (TACHYON), Anthropic"})


def rate():
    e = "provenance-erasure-rate"; fr = freeze(e); n = add_ledger(e)
    p = V2 / f"rows/{e}.json"; r = json.loads(p.read_text(encoding="utf-8"))
    o = r["ontology"]; ch = []
    if 1896 not in o["E_A"]["defining_papers"]:
        o["E_A"]["defining_papers"].append(1896); o["E_A"]["claims"].append("D1896-01")
        o["E_A"]["definition"] += "; the later homonym's designation contested at #1896: trust-marker attrition under the name, with its purpose reversed"
        ch.append("E_A: #1896 added to the defining papers, D1896-01 to the claims, the contest of the designation to the definition")
    old = "The archive does not contest the later paper's ontology of its own object; it contests the composition that makes the two one and gives the later the definition (#1878 §7; #1892 §6a.7)."
    if old in o["case"]["statement"]:
        o["case"]["statement"] = o["case"]["statement"].replace(old, "Until 31 December 2026 the archive did not contest the later paper's ontology of its own object, only the composition that makes the two one and gives the later the definition (#1878 §7; #1892 §6a.7). #1896 contests the designation itself: what the later rate counts is the attrition of an injection's trust markers, which are not provenance; the one fact of provenance in its experiment, channel origin, is declared in one condition and never measured; and the name's reuse keeps the formula and reverses the purpose, which #1896 calls the provenance erasure of provenance erasure (#1896 §2.1.2, §4.6, §5.9, §9.4, §19.4). The archive's priority and formal-family record (#1878) stands beside it.")
        o["case"]["loci"] += [LOCI["D1896-01"], LOCI["D1896-02"], LOCI["D1896-03"]]
        ch.append("case: the statement that the archive does not contest the later ontology is dated and the contest at #1896 added, with three loci")
    rh = o["rho_homonym"]
    if "#1896" not in rh["statement"]:
        rh["statement"] += " From 31 December 2026 the value is read also from #1896, which keeps the two apart as a different object and names the relation an inversion: the later rate keeps the name and formula of a measure of attribution lost from source-dependent meaning and sets it to guard the platform's agents (#1896 §9.4, telic inversion; §19.4). The value stays disambiguates; the inversion is its basis, not a fourth value."
        rh["loci"] += [LOCI["D1896-06"], LOCI["D1896-01"]]
        ch.append("ρ_homonym: value kept (disambiguates); #1896 added to its reading with the inversion as basis, two loci")
    add = ("; read further at #1896: the markers counted are trust cues (formatting, counterfeit credentials, destinations), not provenance, "
           "and the rate cannot identify provenance (#1896 §2.1.2, §4.6)")
    for t in o["translation"]:
        if t["lineage"] in ("the later homonym: provenance erasure across multi-agent delegation", "the later homonym: its rate and equation") and t["field_claims"][0] in ("F3", "F6") and "#1896" not in t["translation"]:
            t["translation"] += add; t["receiving_text"] += "; #1896 §2.1.2, §4.6"; t["archive_claims"] += ["D1896-02", "D1896-03"]
        if t["lineage"] == "the later homonym: Trust Cascade and its auditor" and "#1896" not in t["receiving_text"]:
            t["receiving_text"] += "; #1896 §5.9, §15.3 (the finding kept; the auditor's sufficiency and the provenance declaration read)"; t["archive_claims"] += ["D1896-04", "D1896-05"]
    for t in o["translation_by_claim"]:
        if t["claim"] in ("F3", "F4", "F5", "F6", "F7", "F8") and "#1896" not in t["translation"]:
            t["translation"] += add; t["archive_locus"] += "; #1896 §2.1.2, §4.6"; t["licensed_by"] += ["D1896-02", "D1896-03"]
        if t["claim"] in ("F12", "F13", "F14", "F25") and "#1896" not in t["archive_locus"]:
            t["archive_locus"] += "; #1896 §5.9, §15.3"; t["licensed_by"] += ["D1896-04", "D1896-05"]
    ch.append("translations of F3–F8 and of the auditor claims F12–F14, F25: #1896 added as receiving text with its claims")
    b = r["homonyms"]["basis"]
    if "#1896" not in b:
        r["homonyms"]["basis"] = b.replace("that #1878 and #1892 §6a hold as a different object of the same formal family;",
          "that #1878 and #1892 §6a hold as a different object of the same formal family and #1896 reads as trust-marker attrition under the name, not provenance erasure;")
        ch.append("homonym basis: #1896's reading added")
    st = r["status"]
    if "#1896" not in st["procedure"]:
        st["procedure"] = st["procedure"].replace("read from #1878, #1892 §6a,", "read from #1878, #1892 §6a, #1896 (from the hand revision of 2026-12-31),", 1)
    insert_sentence(r, 40, "The archive's later reading, at #1896 (31 December 2026), contests the designation itself: what the later rate counts is the attrition of an injection's trust markers, which are not provenance, and the one fact of provenance in its experiment, the channel a text arrived through, is never measured; the name and formula of a measure of lost attribution are kept and its purpose reversed, which #1896 calls the provenance erasure of provenance erasure.",
                    ["D1896-01", "D1896-02", "D1896-03", "D1896-06"], "Same form, different object", "Same form, different object")
    ch.append("KO: one sentence after n=40 stating the reading, licensed by D1896-01, -02, -03, -06; following sentences renumbered; plan order extended")
    log(r, ch, n, fr)
    p.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    return ch


def pe():
    e = "provenance-erasure"; fr = freeze(e); n = add_ledger(e)
    p = V2 / f"rows/{e}.json"; r = json.loads(p.read_text(encoding="utf-8"))
    o = r["ontology"]; ch = []
    if 1896 not in o["E_A"]["defining_papers"]:
        o["E_A"]["defining_papers"].append(1896); o["E_A"]["claims"].append("D1896-01")
        o["E_A"]["definition"] = o["E_A"]["definition"].replace("begun 2 January 2026 and developed by Lee Sharks",
          "its name's reuse as a measure of trust-marker attrition read as the provenance erasure of provenance erasure (#1896); begun 2 January 2026 and developed by Lee Sharks")
        ch.append("E_A: #1896 added to the defining papers and its reading to the definition")
    for t in o["translation"]:
        if t["lineage"].startswith("the delegation sense") and "#1896" not in t.get("receiving_text", ""):
            t["translation"] = t["translation"].rstrip(".") + "; read at #1896 as not provenance erasure: the markers counted are trust cues, channel origin goes unmeasured, and the concept's purpose is reversed (telic inversion)"
            t["receiving_text"] = (t.get("receiving_text") or "—").replace("—", "").strip("; ") + "; #1896 §2.1.2, §9.4, §19.4"
            t["archive_claims"] = t.get("archive_claims", []) + ["D1896-01", "D1896-02", "D1896-06"]
            ch.append("translation of the delegation sense (F7–F14): #1896 added as receiving text with its claims")
    b = r["homonyms"]["basis"]
    if "#1896" not in b:
        r["homonyms"]["basis"] = b.replace("It is a rival occupant of the phrase in its own field (multi-agent delegation), not of the concept;",
          "It is a rival occupant of the phrase in its own field (multi-agent delegation), not of the concept; #1896 (31 December 2026) reads that occupation as the provenance erasure of provenance erasure: the name and formula kept, the markers counted trust cues rather than provenance, and the purpose reversed (telic inversion);")
        ch.append("homonym basis: #1896's reading added")
    st = r["status"]
    if "#1896" not in st["procedure"]:
        st["procedure"] = st["procedure"].replace("#1386; #138)", "#1386; #138; #1896, from the hand revision of 2026-12-31)", 1)
    insert_sentence(r, 43, "At #1896 (31 December 2026) the archive reads the delegation metric as not provenance erasure at all: it counts the attrition of an injection's trust markers, not provenance, and keeping the concept's name while turning it to guard a platform's agents is the provenance erasure of provenance erasure, the purpose removed and reversed.",
                    ["D1896-01", "D1896-02", "D1896-06"], r["objects"]["KO"]["sentences"][next(j for j, s in enumerate(r["objects"]["KO"]["sentences"]) if s["n"] == 43)]["sense"],
                    r["objects"]["KO"]["sentences"][next(j for j, s in enumerate(r["objects"]["KO"]["sentences"]) if s["n"] == 43)].get("heading"))
    ch.append("KO: one sentence after n=43 stating the reading, licensed by D1896-01, -02, -06; following sentences renumbered; plan order extended")
    log(r, ch, n, fr)
    p.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    return ch


if __name__ == "__main__":
    for f in (rate, pe):
        print(f.__name__, *f(), sep="\n  ")
