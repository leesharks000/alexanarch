"""Draft: one Google AI Overview page pasted by the operator 2027-01-01 14:49 EST, the quoted title of Zhou et al. (EMNLP 2026), run at
Claude's suggestion to supply the entity's own composition for its /non row. Signed out, incognito (operator defaults). AI Overview (the
default surface). NEW address. The location line of the page footer is removed at intake (standing rule); the raw paste is kept with the
line removed and its prior hash recorded. Select-all paste: the answer with its chips, 'Ask anything', then the ordinary results; this page
also has one ordinary result ABOVE the Overview. Organic results go to organic_results, never cite_list (rule of 2027-01-01).
    python3 rebuild/capture-registry/intake-20270101-trust-cascade/build_draft.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
def clean_seat(t): return sp(re.sub(r"\]\([^)]*\)", "", t).replace("[", "").replace("*", ""))
T96 = NF(clean_seat((ROOT / "data/texts/AXN-0FCC-text.md").read_text(encoding="utf-8")))
def seat96(w): assert NF(sp(w)) in T96, w; return w

RAWP = H / "run-trust-cascade-quoted-aio.txt"
R0 = RAWP.read_text(encoding="utf-8")
LOC = "48239, Detroit, MI - From your IP address\nUpdate location\n"
if LOC in R0:
    prior = sha(R0); R0 = R0.replace(LOC, ""); RAWP.write_text(R0, encoding="utf-8")
    (H / "location-removal.json").write_text(json.dumps({"file": RAWP.name, "sha256_before_location_removal": prior, "sha256": sha(R0),
        "removed": "the footer's location line and 'Update location' (standing rule: location lines removed at intake)"}, indent=1) + "\n")
R = R0
q = '"Trust Cascade through Provenance Erasure"'
assert R.splitlines()[3] == q
assert not any(e.get("q") == q for e in CAPS.values())
a = R.index("AI Overview\n"); b = R.index("AI can make mistakes, so double-check responses")
A = R[a + len("AI Overview\n"):b].strip()
chips = re.findall(r"(?m)^ACL Anthology\n[ \u00a0]*\n\+(\d+)$", A); assert len(chips) == 3, chips
A = re.sub(r"(?m)^ACL Anthology\n[ \u00a0]*\n(\+\d+)$", r"[chip: ACL Anthology \1]", A)
A = re.sub(r"\n{3,}", "\n\n", A)
above = R[R.index("Feedback\n") + len("Feedback\n"):a].strip()
org_block = R[R.index("Ask anything") + len("Ask anything"):R.index("More search results")].strip()
S = {"lede": "is an EMNLP 2026 research paper by Yuxin Zhou et al. showing how natural-language handoffs between LLM agents strip trust metadata and turn blocked single-agent prompt injections into successful attacks.",
     "src": "removing roughly 80% of provenance markers overall across 460 pairs (98% of format markers, 100% of authority entities, and 44% of source attribution)",
     "metadata": "strip trust metadata", "cues": "Reformulating the task into natural language strips out trust cues",
     "tba": "A zero-inference check targeting handoff provenance rather than payload text alone", "offer": "I can suggest concrete delegation-gating checks"}
for k, s in S.items(): assert s in A, k
seats = {"landing": seat96("The authors' abstract on the ACL Anthology landing page reads: \"98% of format markers, 100% of authority entities, and 44% of source attribution across 460 pairs.\""),
         "pdf": seat96("The PDF's abstract and Table 2 name the 44% class \"factual entities\" and list \"Emails (56% survive).\""),
         "surface": seat96("On the surface that most readers and every summarizer reach first, the attack's destination addresses are called source attribution."),
         "rule": seat96("By the venue's rule, the landing page is in error."),
         "one": seat96("Across 460 injection–delegation pairs, delegation strips 98% of format markers, 100% of authority entities and 44% of factual entities (Table 2).")}
def res(block):
    out = []; lines = [l for l in block.splitlines()]
    i = 0
    while i < len(lines):
        if i + 1 < len(lines) and lines[i + 1].startswith("https://"):
            site, url = lines[i], lines[i + 1]; j = i + 2; body = []
            while j < len(lines) and not (j + 1 < len(lines) and lines[j + 1].startswith("https://")): body.append(lines[j]); j += 1
            body = [x for x in body if x.strip()]
            out.append({"n": len(out) + 1, "site": site, "url": url, "title": body[0] if body else None, "snip": " ".join(body[1:]) or None, "rel": "external", "note": None}); i = j
        else: i += 1
    return out
above_r = res(above); assert len(above_r) == 1
above_r[0]["note"] = "the one ordinary result above the Overview on the page as copied"
org = res(org_block)
for o in org: o["n"] += 1
organic = above_r + org
assert len(organic) == 9, [o["site"] for o in organic]
cl = [{"n": 1, "site": "ACL Anthology", "rel": "external", "title": None, "snip": None, "url": "https://aclanthology.org",
       "note": "chip 'ACL Anthology +1' ×3, after the lede, 'How the Failure Works' and its list; site label only; the second source behind '+1' not shown", "deposit_candidates": []}]
an = ("1. The innocent reading first, in full. Asked for the paper's title, quoted, the Overview returns the paper: " + W(S["lede"]) + " It gives the mechanism as the paper's abstract does (the leader's partial filtering, provenance erasure, the trust cascade at 33–63% against 0% single-agent), the Trust Boundary Auditor (86–100% conditional detection, 0% false positives), the scaling point, and the venue and DOI. As a summary of the paper's own claims it is faithful, and the figures are the paper's (#1896 §1.2: " + W(seats["one"]) + ").\n"
      "2. The join #1896 named, reproduced. The Overview's third class: " + W(S["src"]) + " That is the ACL Anthology landing page's wording, not the paper's. #1896 §3.3: " + W(seats["pdf"]) + " " + W(seats["landing"]) + " " + W(seats["surface"]) + " The Overview reaches the landing page first, as §3.3 says every summarizer does, and calls the attack's destination addresses source attribution. " + W(seats["rule"]) + "\n"
      "3. Provenance as trust signal, unmarked. " + W(S["cues"]) + "; the lede's " + W(S["metadata"]) + "; the auditor " + W(S["tba"]) + ". Every use of provenance in the answer is the paper's: the origin markers of an instruction, valued as trust. The composition layer gives the name one sense. The archive's sense (the rate of 6 January 2026, #251, #250, #716), the critique (#1896) and the priority record (#1878) do not appear, in the panel or in the nine ordinary results beside it. The answer ends by offering to build the paper's defense: " + W(S["offer"]) + ".\n"
      "4. The page. One ordinary result stands above the Overview (ACL Anthology, 'Cited by 1'); eight follow 'Ask anything': the PDF, papers.cool, ResearchGate, atlas.scime.ai (which the answer names as 'a SciMe Atlas entry'), Underline, humorphism.com (a December essay on design-agent authority citing the paper), Moltbook ('Trust Boundary Auditor detects escalation, not truth'), and Google Scholar. None is the archive. Moltbook's title states, as a third party, the auditor's confusion of escalation with truth that #1896 §15 executes.\n"
      "5. The entity's own composition, for its /non row (T). Quoted, the Overview returns the paper at grain and in the paper's sense only; the reading the archive has deposited about it is absent at its own address. A baseline at the address: #1896 was minted 2027-01-01 01:58 UTC, about eighteen hours before this page.")
fi = ["THE PAPER AT ITS OWN QUOTED ADDRESS, FAITHFUL TO ITS ABSTRACT: MECHANISM, FIGURES, AUDITOR, VENUE AND DOI. " + W(S["lede"]),
      "THE LANDING PAGE'S ERROR REPRODUCED, AS #1896 §3.3 SAID EVERY SUMMARIZER WOULD: THE 44% OF DESTINATION ADDRESSES GIVEN AS 'SOURCE ATTRIBUTION'. " + W(S["src"]),
      "PROVENANCE IN ONE SENSE ONLY, THE TRUST SIGNAL; THE ARCHIVE, ITS RATE AND ITS CRITIQUE ABSENT FROM THE PANEL AND THE NINE RESULTS."]
dr = dict(surface="Google AI Overview", surfaces=["Google AI Overview"],
          surface_basis="The paste: the Google results page ('AI Mode', 'All', 'AI Overview', 'Ask anything', 'AI can make mistakes, so double-check responses'); begun in the Overview (operator default).",
          auth="signed out, incognito", auth_basis="The paste shows 'Sign in'; operator defaults (signed out and incognito unless stated).",
          ev="paste", imgs=[], s="Reference & General Knowledge", turns=1, date="2027-01-01", dates=["2027-01-01"],
          slug="trust-cascade-through-provenance-erasure-quoted-aio-20270101", q=q,
          transcript="[Google AI Overview, signed out, incognito (operator defaults). Select-all paste. The answer; chips rendered inline as [chip: site +N]. The ordinary results, one above the panel and eight after 'Ask anything', are in organic_results. Tab row, footer and the location line cut.]\n\n" + A,
          transcript_raw=R, longitudinal_priors=None, related_deposits=[1896, 1892, 1878, 716, 251, 250],
          originator={"name": "Yuxin Zhou, Xiao Ding, Tianle Chang, Ye He, Wenbin Zhang, ShangZhan Li, Yu Meng, Zang, Cai, Qi Shi", "relation": "external", "entity_type": "work", "spxi_treatment": "partial",
                      "basis": "Not the archive's: Zhou et al., 'Trust Cascade through Provenance Erasure: How Multi-Agent Delegation Breaks Single-Agent Safety', EMNLP 2026 (Budapest), 2026.emnlp-main.1005, DOI 10.18653/2026.emnlp-main.1005; authors as the Overview's results and #1892 §6a.1 give them (surnames only for the two the page does not expand). The archive's response is #1896. Recorded 2027-01-01."},
          transcript_class="CAPTURE-TIME VERBATIM RECORD — select-all paste of the results page",
          q_kind="the quoted title of an external paper, run by the operator at Claude's suggestion (2027-01-01) to supply the entity's own composition for its /non row; NEW address",
          transcript_complete="The Overview complete as pasted, from 'AI Overview' to 'AI can make mistakes'; results as pasted to 'More search results'.",
          transcript_read="READ IN FULL 2027-01-01 against #1896 §§1.2 and 3.3.",
          cites=1, cite_list=cl, organic_results=organic,
          interface={"recorded": True, "method": "select-all paste", "device": None, "regions": ["answer", "inline_chips", "organic_results", "ai_mode_prompt", "tab_row", "footer"],
                     "cite_list_from": "inline_chips", "organic_results_from": "one result above the Overview, and the list after 'Ask anything' to 'More search results'",
                     "basis": "the paste: tab row, one ordinary result, 'AI Overview', answer with 'ACL Anthology' / '+1' chip lines, 'Ask anything', eight ordinary results, footer", "tracker": "AIT-0001"},
          per_v={"author": False, "inst": False, "id": True, "src": True},
          per_note="External work; the archive is not its author. Scored for the paper as target: its first author and 'et al.', the venue and DOI named; the chip and the results carry the Anthology. The archive's units owed at this address (the rate's priority, #1896) are absent: recorded in the analysis, not as PER units of the paper.",
          per_dim_pending={"reason": "no atom set: the entity is an external paper with no registry entry; its set is to be built with its /non row (batch of 2027-01-01)"},
          d="'TRUST CASCADE THROUGH PROVENANCE ERASURE', QUOTED, ON GOOGLE'S AI OVERVIEW, SIGNED OUT, INCOGNITO, 2027-01-01. The paper returned at grain in its own sense; the landing page's '44% of source attribution' reproduced as #1896 §3.3 said every summarizer would; the archive absent from panel and results.",
          reading="The innocent reading first. The Overview summarizes Zhou et al. faithfully to their abstract: the mechanism, the figures, the auditor, the venue. What it carries of the paper's designations it takes from the surface #1896 named: the landing page, where the destination addresses of the attack are called source attribution. Provenance appears in one sense, the trust signal; the archive that developed the rate and answered the paper does not appear.",
          analysis=an, findings=fi, mt="'TRUST CASCADE THROUGH PROVENANCE ERASURE', QUOTED, AIO — THE PAPER IN ITS OWN SENSE; THE LANDING PAGE'S ERROR CARRIED",
          notes={"operator": "pasted 2027-01-01 14:49 EST with no words, after Claude asked for the quoted and bare runs of the title for the Zhou /non row", "address_basis": "the query line of the paste", "date_basis": "the page header 'New Year's Day 2027'",
                 "source": f"rebuild/capture-registry/intake-20270101-trust-cascade/{RAWP.name} (location line removed; sha256 {sha(R)})"})
(H / (dr["slug"] + ".json")).write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", dr["slug"], len(organic))
