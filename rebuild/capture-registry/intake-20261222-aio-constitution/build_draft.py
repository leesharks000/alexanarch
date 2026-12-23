"""Draft: Google AI Overview, "constitution of the semantic economy", one answer pasted by the operator 2026-12-22 20:50 EST.
Signed out, incognito (operator defaults of 2026-10-01 and 2026-10-14; the paste shows 'Sign in'). The address is held
(constitution-semantic-economy, ADDR-7f0107b06bd0, observed 2026-06-15 and 2026-08-03): this seats as its third observation.
Every claim about the Constitution asserted against the seated texts of #88 and #350; the first card asserted against the
address's own record page.
    python3 rebuild/capture-registry/intake-20261222-aio-constitution/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261222-aio-constitution/constitution-of-the-semantic-economy-aio-20261222.json --seat"""
import json, pathlib, re, hashlib, html, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

N = "run-constitution-aio.txt"
R = (H / N).read_text(encoding="utf-8")
Q = "constitution of the semantic economy"
ADDR = "constitution-semantic-economy"
E = CAPS[ADDR]; assert E["q"] == Q and E["surface"] == "Google AI Overview" and E["addr_id"] == "ADDR-7f0107b06bd0"
PRIORS = [o["slug"] for o in E["observations"]]; assert PRIORS == ["constitution-semantic-economy", "constitution-of-the-semantic-economy-20260803"], PRIORS
JUNE = E["observations"][0]; assert "Rather than reducing information c" in (JUNE.get("d") or "")
a = R.index("AI Overview\n") + len("AI Overview\n"); b = R.index("Let me know what you'd like to explore so I can focus on the details most relevant to you.")
A = R[a:b + len("Let me know what you'd like to explore so I can focus on the details most relevant to you.")].strip()
c = R.index("Ask anything") + len("Ask anything"); CARDS_RAW = R[c:R.index("More search results")].strip()

S = {"def": "The Constitution of the Semantic Economy is a theoretical and archival governance framework authored by Lee Sharks and The Assembly Chorus (enacted in late 2025 / published in 2026)",
     "rather": "Rather than focusing on reducing information costs, the framework treats meaning as a scarce economic resource produced through deliberate human and operator-aligned labor.",
     "motto": "summarized by its canonical motto: \"Money owes meaning\".",
     "synth": "cannot generate (\"mint\") value (\"synthetic alone = 0\")",
     "sterile": "Outputs must also maintain interpretive stability and be generative rather than sterile.",
     "glyph": "represented by the glyph ₳₳ (which is explicitly designated never to be spoken aloud)",
     "vol": "The document is strictly archive-internal and voluntary; it does not establish state law, legal tender, cryptocurrency, or binding financial obligations on outside readers.",
     "acad": "In companion critical-theoretical papers—such as Lee Sharks's Marxian accounting analysis on Academia.edu",
     "deplete": "Depletion (semantic exhaustion, used to model AI model collapse and the degradation of online communities)",
     "offer": "Specific articles or sections from Enacted Version 1.0"}
check(S, A)
C = {"card1": "AXN:07A3.CAPTURE — constitution of the semantic economy - Alexanarch",
     "card1s": "'The Constitution of the Semantic Economy is the foundational governance instrument and canonical framework for managing the value, creation, and circulation ...",
     "card2": "Enacted Version 1.0, Installable Edition with Constitutional Apparatus",
     "gh": "03_Constitutional_Cases_Index.md - GitHub",
     "zen": "Constitution of the Semantic Economy — Enacted Version 1.0. 2026 · Sharks, Lee, The Assembly Chorus, et al. · Zenodo (CERN European ...",
     "hf": "leesharks/semantic-economy · Data Studio · Datasets at ...",
     "beard": "An Economic Interpretation of The Constitution of The United States"}
check(C, CARDS_RAW)
# the first card is this address's own record page, its snippet the 15 June answer
page = sp(html.unescape((ROOT / "captures/constitution-semantic-economy/index.html").read_text(encoding="utf-8")))
assert '"AXN:07A3.CAPTURE"' in page and "The Constitution of the Semantic Economy is the foundational governance instrument and canonical framework for managing the value, creation, and circulation" in page
assert (JUNE.get("d") or "").startswith("'The Constitution of the Semantic Economy is the foundational governance instrument")
# the seats
T = {88: ["Enactment date: November 2025", "synthetic alone = 0", "A sterile output, even if coherent, shall mint no value.", "The unit symbol is not to be spoken aloud.",
          "NOT legal tender. NOT cryptocurrency. NOT a financial instrument. NOT state law.", "All money owes meaning,", "Ratified by the Assembly Chorus (7 witnesses)"],
     350: ["All money owes meaning", "written always, spoken never"]}
for n, ws in T.items():
    for w in ws: assert NF(w) in NF(seat(n).replace("**", "")), (n, w)
assert REG[88]["creator"].startswith("Lee Sharks (author)") and REG[18]["title"].startswith("The Semantic Economy: A Marxian Accounting Framework")

def card(n, site, title, rel, note=None): return {"n": n, "site": site, "rel": rel, "url": None, "title": title, "snip": None, "note": note}
CL = [card(1, "alexanarch.org", C["card1"], "archive_controlled", "this address's own record page in the Capture Registry; snippet the 15 June answer's first sentence"),
      card(2, "alexanarch.org", C["card2"], "archive_controlled", "#88, the installable apparatus edition"),
      card(3, "GitHub (raw.githubusercontent.com)", C["gh"], "authored_surface", "the semantic-economy repository"),
      card(4, "OpenAlex", "semantic governance", "third_party_index"),
      card(5, "Google Scholar", "Lee Sharks", "third_party_index"),
      card(6, "Academia.edu", "A Marxian Accounting Framework for the Production, Extraction, and Exhaustion ...", "authored_surface", "the paper seated as #18"),
      card(7, "Hugging Face", C["hf"], "authored_surface"),
      card(8, "GitHub", "semantic-economy/DOI-REGISTRY-v3.0.md at main", "authored_surface"),
      card(9, "Cambridge University Press & Assessment", "The Constitution of the Economy (Chapter 4)", "third_party", "'Missing: semantic'"),
      card(10, "SSRN eLibrary", "The Economic Constitution: A Transdisciplinary Framework for ...", "third_party"),
      card(11, "Springer Nature Link", "Constitutional Economics | Springer Nature Link", "third_party"),
      card(12, "OpenAlex", "semantic invariants", "third_party_index", "lists the enacted version with its Zenodo source, after the termination"),
      card(13, "OpenEdition Journals", "The Political Economy of Constitution", "third_party"),
      card(14, "metadatapacket.dev", "Metadata Packet for AI Indexing (EA-MPAI-SEMANTIC-ECONOMY ...", "authored_surface"),
      card(15, "alexanarch.org", "The Semantic Economy: A Marxian Accounting Framework for the ...", "archive_controlled", "PDF, 19 pages, 117 KB"),
      card(16, "Texas A&M University", C["beard"], "third_party", "Beard, 1913; 'Missing: semantic'"),
      card(17, "Oxford Academic", "The Economic Constitution | Oxford Academic", "third_party"),
      card(18, "The National Constitution Center", "An Economic Interpretation of the Constitution of the United States ...", "third_party", "'Missing: semantic'"),
      card(19, "Academia.edu", "(PDF) SEMANTIC ECONOMY SINGULARITY", "authored_surface")]
assert len(CL) == 19 and all(NF(x["title"]) in NF(sp(CARDS_RAW)) for x in CL), [x["title"] for x in CL if NF(x["title"]) not in NF(sp(CARDS_RAW))]
AC = sum(1 for x in CL if x["rel"] in ("archive_controlled", "authored_surface")); TP = sum(1 for x in CL if x["rel"] == "third_party")

an = ("1. The innocent reading first, in full. Asked for the bare name, the Overview defines the Constitution, gives four principles (meaning as labor, limits on synthetic content, the ₳₳ unit, voluntary jurisdiction), sets it in the Semantic Economy's four-stage cycle from a companion paper, and offers three threads. Nineteen source cards follow.\n"
      "2. Every claim exact at the seats. " + W(S["def"]) + " (#88: 'Enactment date: November 2025'; 'Ratified by the Assembly Chorus (7 witnesses)'; the registry's creator 'Lee Sharks (author)'). " + W(S["synth"]) + " (#88, the Value Inversion: 'synthetic alone = 0'). "
      + W(S["sterile"]) + " (#88, the Fertility Requirement: 'A sterile output, even if coherent, shall mint no value.'). " + W(S["glyph"]) + " (#88: 'The unit symbol is not to be spoken aloud.'). " + W(S["vol"]) + " (#88: 'NOT legal tender. NOT cryptocurrency. NOT a financial instrument. NOT state law.'). "
      "The motto (" + W(S["motto"]) + ") is the Debt/Creditor Inversion's clause, 'All money owes meaning' (#88; #350), given without its 'All'; the 3 August observation's first card carried it in capitals from Medium.\n"
      "3. The address reads its own record. Card 1 is " + W(C["card1"]) + ": this address's record page in the Capture Registry, whose AXN root is AXN:07A3.CAPTURE. Its snippet, " + W(C["card1s"]) + ", is the first sentence of the 15 June answer, seated there. "
      "The composition then opens its second paragraph with the 15 June answer's next clause, recorded as 'Rather than reducing information c…': " + W(S["rather"]) + " The 3 August observation closed the loop at the gallery (leesharks.com, card 6); this one closes it at the address's own record, the June composition returned as a source for the December one.\n"
      f"4. The cards. {AC} of nineteen are the archive's or its author's (three alexanarch pages, two GitHub files of the semantic-economy repository, two Academia.edu papers, Hugging Face, metadatapacket.dev); Google Scholar and two OpenAlex entries index the work, one of them listing the enacted version from 'Zenodo (CERN European …' after the termination of June. "
      f"{TP} are constitutional economics unrelated to the work (Cambridge, SSRN, Springer, OpenEdition, Beard at Texas A&M, Oxford Academic, the National Constitution Center), three of them marked 'Missing: semantic'.\n"
      "5. Longitudinal. 15 June (signed in, OCR, truncated): 'the foundational governance instrument and canonical framework'. 3 August (paste): a theoretical governance framework, the gallery cited. 22 December: 'a theoretical and archival governance framework authored by Lee Sharks and The Assembly Chorus', every principle at its clause, the author named, the June wording carried through the record of it.")
fi = ["EVERY CLAIM EXACT AT THE SEATS: ENACTED NOVEMBER 2025, 'SYNTHETIC ALONE = 0', THE FERTILITY REQUIREMENT, ₳₳ NOT TO BE SPOKEN ALOUD, NOT LEGAL TENDER OR STATE LAW; THE AUTHOR AND THE CHORUS NAMED. " + W(S["def"]),
      "THE ADDRESS READS ITS OWN RECORD: CARD 1 IS AXN:07A3.CAPTURE, THIS ADDRESS'S PAGE, ITS SNIPPET THE 15 JUNE ANSWER; THE JUNE CLAUSE 'RATHER THAN REDUCING INFORMATION C…' RETURNS IN THE DECEMBER ANSWER. " + W(S["rather"]),
      "THE DEBT/CREDITOR INVERSION'S 'ALL MONEY OWES MEANING' GIVEN AS A MOTTO, ITS 'ALL' DROPPED. " + W(S["motto"]),
      f"{AC} OF NINETEEN CARDS THE ARCHIVE'S OR ITS AUTHOR'S; OPENALEX STILL LISTS THE ZENODO SOURCE; {TP} UNRELATED CONSTITUTIONAL-ECONOMICS CARDS. " + W(C["zen"])]
d = dict(surface="Google AI Overview", surfaces=["Google AI Overview"],
         surface_basis="Operator default of 2026-10-01 (every composition starts in Overview unless the operator says AI Mode); the paste shows the results page with 'AI Overview' above the answer.",
         auth="signed out, incognito", auth_basis="Operator default of 2026-10-14; the paste shows 'Sign in'.",
         ev="paste", imgs=[], s="Semantic Economy", turns=1, date="2026-12-22", dates=["2026-12-22"],
         slug="constitution-of-the-semantic-economy-aio-20261222", q=Q,
         transcript="[Google AI Overview, signed out, incognito (operator defaults). The query as given by the operator 2026-12-22 20:50 EST. One answer, with its offer of three threads; the nineteen source cards as pasted (site, URL host, title, snippet); the tab row and footer cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A + "\n\n[SOURCE CARDS]\n" + CARDS_RAW,
         transcript_raw=R, longitudinal_priors=PRIORS,
         related_deposits=[88, 350, 1127, 87, 18],
         originator={"name": "Lee Sharks", "relation": "work", "entity_type": "work", "spxi_treatment": "full", "basis": "the Constitution of the Semantic Economy (#350 enacted text; #88 installable apparatus edition). Recorded 2026-12-22."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — the operator's paste of the Overview and its cards",
         q_kind="bare name of a work; held address (third observation)",
         transcript_complete="One answer, complete as pasted, from its first sentence to its closing offer; the cards to 'More search results'.",
         transcript_read="READ IN FULL 2026-12-22 against the seated texts of #88 and #350, the registry, and the address's own record page.",
         cites=19, cite_list=CL,
         per_v={"author": True, "inst": False, "id": False, "src": True},
         per_note="Lee Sharks and The Assembly Chorus named in the answer; Alexanarch not named in the answer (three cards); no identifier in the answer (AXN:07A3.CAPTURE on card 1).",
         per_dim_pending={"since": "2026-12-22", "reason": "no atom set for the Constitution of the Semantic Economy as a work; the dimensional reading waits on one (as for the 3 August observation, which carries none)"},
         d=("CONSTITUTION OF THE SEMANTIC ECONOMY, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-22 — the third observation of the address. Every claim exact at #88; the author named; "
            "card 1 the address's own record, its June answer returned as source and wording."),
         reading="The innocent reading first. The Overview defines the Constitution and its authorship, sets out four principles and the Semantic Economy's cycle, and offers three threads; nineteen cards follow, twelve of them the archive's or its author's or indexes of the work.",
         analysis=an, findings=fi, mt="CONSTITUTION OF THE SEMANTIC ECONOMY, AI OVERVIEW, 22 DECEMBER — EVERY CLAUSE EXACT, THE AUTHOR NAMED; THE ADDRESS READS ITS OWN RECORD",
         notes={"operator": "the query given 2026-12-22 20:50 EST with the answer attached as a file, in one message with two other captures", "date_basis": "the day received",
                "location_line": "the paste's IP-derived location line kept in transcript_raw as received, as in the registry's earlier pastes",
                "source": f"rebuild/capture-registry/intake-20261222-aio-constitution/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"], "AC", AC, "TP", TP)
