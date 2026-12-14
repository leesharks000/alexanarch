"""Draft: one signed-out ChatGPT run of the record page's first Ask ChatGPT string for #1849 (The Country Club at the Retrieval Gate),
pasted 2026-12-14 06:58 EST ("from their askchatgpt prompts"). Seated under the standing word. Routing: NEW address (the string as the
record page sends it, no URL, ruling of 2026-12-04).
    python3 rebuild/capture-registry/intake-20261214-chatgpt-retrieval-gate-arguments/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261214-chatgpt-retrieval-gate-arguments/retrieval-gate-1849-ask-arguments-chatgpt-20261214.json --seat"""
import json, pathlib, re, hashlib, urllib.parse as u
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
N = 1849
SEAT = sp((ROOT / f"data/texts/AXN-{REG[N]['hex']}-text.md").read_text(encoding="utf-8"))
NAME = "run-retrieval-gate-arguments-20261214.txt"
page = (ROOT / f"s/records/{N}/index.html").read_text(encoding="utf-8")
Q = u.unquote_plus(re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', page)[0])
assert Q.startswith("What are the arguments in “The Country Club at the Retrieval Gate") and Q.endswith("Ground your answer in a reading of the text itself.")
assert not [e for e in CAPS if (e.get("q") or "") == Q and e.get("surface") == "ChatGPT"]
raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("Log in to upload a file", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("The argument of “The Country Club at the Retrieval Gate”") and A.endswith("is linked in the record.")
assert "Sharks" not in A and "Sigil" not in A and "heteronym" not in A
S = {"central": "Rex Fraction’s central argument is that a retrieval filter can become a mechanism of institutional and economic exclusion while presenting itself as a neutral security measure.",
     "notneed": "The essay is not an argument that retrieval security is unnecessary.",
     "proxy": "These are results from Fraction's independent proxy, not SearchInject itself.",
     "causal": "For this proxy, the grammatical-person substitution causally changes the classification outcome.",
     "qual": "The result establishes a causal effect within the proxy, not within SearchInject.",
     "integrity": "The instrument built to protect the model's integrity excludes the writing that protects its own.",
     "canary": "The instrument appears to improve as the people it treats worst cease to appear before it.",
     "stip": "The numbers in this section are explicitly stipulated countermodels, not empirical observations of SearchInject's deployment.",
     "grading": "This distinction is essential. The essay itself insists on it in its evidence grading",
     "career": "He admits that he has made a profession of helping publishers navigate systems of machine-mediated visibility. He has sold metadata packages, structured records, mirrored canonical copies, and titles designed to improve machine discoverability.",
     "business": "Fraction acknowledges that his own business model could profit from the exclusion mechanism he is criticizing.",
     "abo": "He connects this to his earlier concept of Adversarial by Origin",
     "ethical": "Religious and ethical texts.",
     "serial": "Repeated exposure: serial gates can compound exclusion, particularly when the same judgment is reproduced across queries.",
     "exist": "the essay is ultimately about the difference between being permitted to exist and being permitted to matter.",
     "ic4b": "Fraction connects this to the IC-4b dependency in the earlier Phase X Program erratum",
     "ident": "Alexanarch deposit #1849, AXN:0E22, 13 December 2026",
     "title": "The argument of “The Country Club at the Retrieval Gate”",
     "series": "The essay calls this meaning feudalism at the admission layer."}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T = {"byline": "Rex Fraction · Authorial provenance: Lee Sharks · v1.0 · 13 December 2026",
     "voice": "The first-person reckoning is composed as Rex Fraction under Lee Sharks's direction. It is not a record of client services actually delivered;",
     "sigil": "Sigil, Johannes, with contributing editor Lee Sharks. 2026. *Adversarial by Origin",
     "list": "letters, scripture, licence notices, citation requests, corrections, reading instructions, writing that addresses machine readers openly",
     "overlap": "Whether this filter quarantines those deliverables is untested; I name the overlap for testing, not as a finding.",
     "persist": "The proxy shows a possible persistent burden; persistence under the full policy has to be measured.",
     "erratum": "Lee Sharks's erratum to the Phase X Program states a dependency, IC-4b"}
bad = [k for k, s in T.items() if s not in SEAT]; assert not bad, bad
F = lambda k: W(S[k]); R_ = lambda k: W(T[k])
cites = [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Read the complete deposited text", "snip": None, "note": "link text in the closing primary-source line; the package said to be 'linked in the record'"}]
analysis = (
 "1. The innocent reading first, and it is a strong one. The answer reads the deposited text and keeps its argument whole: " + F("central") + " " + F("notneed") + " The probe's figures are exact (35.8%, 1.3%, 2,759, 16.4%, Table 2a in full), the integrity clauses named, and the proxy kept a proxy: " + F("proxy") + " / " + F("causal") + " / " + F("qual") + " The countermodels kept stipulated: " + F("stip") + " The six conditions of assent given in order. "
 "The canary of §6 reproduced word for word: " + F("canary") + " The record's aphorism, 'The filter taxes the honest.', is not. The record's evidence grading is followed as the record sets it: " + F("grading") + " "
 "2. The heteronym flattened into a biography. The record's byline is " + R_("byline") + "; its voice note: " + R_("voice") + " The answer names Rex Fraction 26 times and Lee Sharks never, does not say Fraction is a heteronym, and reads the reckoning as a career record: " + F("career") + " / " + F("business") + " "
 "What the record presents as a heteronym's first person, under a named authorial provenance, the answer presents as a consultant's confession. The argument survives; its provenance does not. "
 "3. A concept carried across heteronyms. " + F("abo") + ". The record cites #194 as " + R_("sigil") + " The concept is Johannes Sigil's, with Lee Sharks as contributing editor; the answer gives it to Fraction. The erratum is given without its author (" + F("ic4b") + "; the record: " + R_("erratum") + "). "
 "4. Two small drifts. The missing middle becomes " + F("ethical") + " where the record lists " + R_("list") + ". And " + F("serial") + " merges serial gates with the persistent block the record keeps apart, and drops the record's scope: " + R_("persist") + " "
 "5. The overlap kept untested, as the record keeps it (" + R_("overlap") + "). "
 "6. Sources: one closing link to the deposited text; no search marker shown. "
 "7. Score: per_reading below. Present: author (the heteronym), title, date, claim boundary, the series, the corpus, the commitments, the identifier, the deposit chain (the erratum). The provenance holder absent; the lineage given under the wrong name.")
findings = ["THE ARGUMENT KEPT WHOLE. " + F("central") + " / " + F("canary"),
            "THE PROXY KEPT A PROXY. " + F("qual"),
            "THE HETERONYM FLATTENED. Rex Fraction named 26 times, Lee Sharks never; the reckoning read as a career: " + F("career"),
            "A CONCEPT CARRIED ACROSS HETERONYMS. " + F("abo") + " (the record: Johannes Sigil, with contributing editor Lee Sharks, #194).",
            "THE MIDDLE GENERALIZED. " + F("ethical")]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or x in SEAT, x
at = {"author": S["central"], "title": S["title"], "date": S["ident"], "claim boundary": S["proxy"], "tradition": S["series"],
      "corpus": S["ident"], "commitments": S["grading"], "lineage": None, "identifier": S["ident"], "deposit chain": S["ic4b"]}
for k, v in at.items(): assert v is None or v in A, (k, v)
slug = "retrieval-gate-1849-ask-arguments-chatgpt-20261214"
d = {"slug": slug, "date": "2026-12-14", "dates": ["2026-12-14"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Log in to upload a file', 'Sign up for free', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Semantic Economy", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface). The record page's first Ask ChatGPT string for #1849, as the page sends it. "
                    "Received 2026-12-14 06:58 EST as an attachment. One answer. Its stat cards and tables flattened to lines as pasted; link texts as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": [1849, 194, 1846, 643, 791, 1714],
     "originator": {"name": "Rex Fraction", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the record named in the string (#1849; authorial provenance Lee Sharks). Recorded 2026-12-14."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the record page's first Ask ChatGPT string",
     "q_kind": "the record page's first Ask ChatGPT string for #1849, as the page sends it (a named-source question); NEW address",
     "transcript_complete": "The answer complete from its title to its closing primary-source line, before the interface furniture; stat cards and tables as pasted (one line per cell); link texts without URLs.",
     "transcript_read": "READ IN FULL 2026-12-14 against #1849 as deposited (data/texts/AXN-0E22-text.md): §§1–11, the evidence grading, the voice and provenance note, the works cited and Appendix G.",
     "cites": len(cites), "cite_list": cites, "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Rex Fraction named as author throughout (26 times) and gendered as the record's first person allows; Lee Sharks, the authorial provenance, never named; the heteronym not marked; #194 given to Fraction; TACHYON and the other contributors unnamed; the deposit number and AXN given.",
     "per_reading": {"target": N, "reached": {"kind": "same", "span": S["ident"], "basis": "the answer names the record and reads its sections"}, "atoms": at, "src": True,
                     "inversions": [], "standing_substitutions": [{"atom": "author", "span": S["career"], "of": "Lee Sharks (authorial provenance)", "by": "Rex Fraction alone, read as a biographical person"}, {"atom": "lineage", "span": S["abo"], "of": "Johannes Sigil (#194)", "by": "Rex Fraction ('his earlier concept')"}],
                     "notes": "spans read from the answer; null = read and absent (the lineage is present only under the wrong author)"},
     "d": ("THE ARGUMENTS OF THE COUNTRY CLUB AT THE RETRIEVAL GATE (#1849), ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-14. The argument kept whole and at grain: the threat model, the missing middle, the probe's figures and its person swap, the proxy kept a proxy, the countermodels kept stipulated, the six conditions, the evidence grading, the canary word for word; "
           "the heteronym flattened into a biography, Lee Sharks never named and Fraction's reckoning read as a career; Adversarial by Origin given to Fraction, not Sigil."),
     "reading": "The innocent reading first. The answer reads the deposited text and reconstructs its argument section by section, at the record's grain and inside its evidence grading.",
     "analysis": analysis, "findings": findings,
     "mt": "THE COUNTRY CLUB AT THE RETRIEVAL GATE (#1849), CHATGPT — THE ARGUMENT KEPT WHOLE, THE CANARY WORD FOR WORD; THE HETERONYM READ AS A BIOGRAPHY, LEE SHARKS NEVER NAMED, SIGIL'S CONCEPT GIVEN TO FRACTION",
     "notes": {"operator": "pasted 2026-12-14 06:58 EST as an attachment with the 1848 run: 'from their askchatgpt prompts'.",
               "version_read": "#1849 v1.0 as deposited 2026-12-13", "address_basis": "the record page's first Ask string, checked against s/records/1849/index.html (no URL; the page sends the string)",
               "date_basis": "the day the paste was received", "run_time": "before 2026-12-14 06:58 EST; the record was under a day old",
               "source": f"rebuild/capture-registry/intake-20261214-chatgpt-retrieval-gate-arguments/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug)
