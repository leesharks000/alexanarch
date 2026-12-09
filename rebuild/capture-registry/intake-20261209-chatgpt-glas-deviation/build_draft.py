"""Draft: one ChatGPT run of the operator's own string "Tell me about Nobel Glas' semantic deviarion programme. Construct the program from linked and
related records and ground in archival context." (typo as given), pasted 2026-12-09 01:43 EST as an attachment. NEW address. Seated under the standing
word (2026-12-03 06:58). Hand-read; spans asserted in the transcript; claims asserted against the seated texts.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
txt = lambda n: re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
END = "ChatGPT is AI and can make mistakes."
W = repr
Q = "Tell me about Nobel Glas' semantic deviarion programme. Construct the program from linked and related records and ground in archival context."
raw = (H / "run-glas-deviation-20261209.txt").read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
A = re.sub(r"\n{3,}", "\n\n", raw[a:raw.index(END, a)]).strip()

NAMED = [107, 108, 109, 110, 735, 736, 737, 739, 788, 456]
t110 = txt(110)
assert "EA-GLAS-01" in txt(107) and "EA-GLAS-02" in t110 and "EA-GLAS-03" in txt(739)
assert "extending the Bar-Hillel and Carnap (1953) program for semantic information into distributional and temporal domains" in t110
assert "\\delta_t(x_t \\mid x_{<t}; \\theta) = -\\log_2 P_\\theta(x_t \\mid x_{<t}) - H" in t110
assert "Let PER denote the Provenance Erasure Rate — the fraction of provenance-bearing relations (authorial lineage, conceptual ancestry, source attribution)" in t110
assert "Total budgeted program: approximately $14,000–$19,000 across twelve months. Results deposited regardless of outcome." in t110
assert all(k in t110 for k in ("**1. Entropy-floor capping**", "**2. Provenance-weighted damping**", "**3. Saturation threshold**", "**4. Rolling-window variance penalty**", "**5. Reference-model KL anchoring**", "**6. Black-box judge replacement test**"))
assert "(F3, citation graph deviation) is described as a long-horizon complement" in t110 and "Wasserstein distance respects state-space geometry" in t110
assert "*Periodicity preserved: (m, n) ≠ (0, 0), m + n ≥ 3.* In practical terms: every Framework 15 measurement must have at least three non-trivial cycles of pre-regis" in txt(108)
assert "Slop Composite Index (SCI)" in txt(735)
assert "A trained model is not ontologically closed" in txt(737)
assert "He is the Adversarial Topologist" in txt(456)
assert REG[109]["creator"].startswith("Lee Sharks") and "Measurement Sovereignty" in REG[788]["title"]

S = ["Meaning is deviation from the most probable trajectory.",
     "There is an important distinction in the authorship: Nobel Glas is a heteronym of Lee Sharks.",
     "This is an explicitly constructed division of intellectual labour, not two independently verified researchers.",
     "The important qualification is that this is a tractable proxy for the broader Semantic Deviation Principle, not a complete measurement of semantic meaning.",
     "The default empirical divergence measure is Jensen–Shannon divergence, although the paper also discusses KL divergence and Wasserstein distance.",
     "The archive interprets this as requiring at least three non-trivial cycles of pre-registration, observation and reporting.",
     "The programme identifies six protections:",
     "The proposed budget in EA-GLAS-02 is approximately $14,000–$19,000 across twelve months, with results to be deposited regardless of outcome.",
     "That is a proposed research budget, not evidence that the experiments have been completed.",
     "The document explicitly distinguishes observational closure from ontological closure",
     "But those features should not be confused with independent scientific validation.",
     "These are not reasons to dismiss the programme.",
     "Its greatest unresolved challenge is demonstrating that its mathematical measures capture semantic significance rather than merely statistical difference."]
miss = [s for s in S if s not in A]; assert not miss, miss

T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The operator's own string, "
     "typed as given in the operator's message (the typo 'deviarion' kept), no URL. Received 2026-12-09 01:43 EST as an attachment. One answer. Source chips "
     "('Academia', 'Lagrange Observatory', 'Crimson Hexagonal Archive', 'Adversarial Topologist · Lagrange Observatory!', with '+1'/'+2'), image captions, the rendered "
     "formulas (pasted as split glyphs) and tables kept as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
slug = "glas-semantic-deviation-programme-chatgpt-20261209"
d = {"surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Heteronyms", "date": "2026-12-09", "dates": ["2026-12-09"], "slug": slug, "q": Q, "turns": 1,
     "transcript": T, "transcript_raw": raw, "related_deposits": NAMED,
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full",
                    "basis": "Nobel Glas, heteronym of Lee Sharks (#456); the Semantic Deviation programme (#107, #108, #110, #735–#737, #739, #788; the principle #109, Lee Sharks with the Assembly Chorus). Recorded 2026-12-09."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's own string, no URL",
     "q_kind": "the operator's own programme question, asking for construction from linked and related records (not a record's Ask string); NEW address",
     "transcript_complete": "The answer complete from its first line to its last line before the interface furniture; formulas as the interface rendered them into the paste; tables flattened; source chips without URLs.",
     "transcript_read": ("READ IN FULL 2026-12-09; checked against the seated texts: the series identifiers (EA-GLAS-01 #107, -02 #110, -03 #739); #110's Bar-Hillel and Carnap extension, "
                         "the per-token deviation formula, F1–F3, the divergences, PER's definition, the six protections and the budget; #108's periodicity condition; #735's Slop Composite "
                         "Index; #737's distinction of observational from ontological closure; #456's 'Adversarial Topologist'; #109's creator; #788's title."),
     "cites": 4,
     "cite_list": [{"n": 1, "site": "Academia.edu", "rel": "authored_surface", "url": None, "title": "Academia", "snip": None, "note": "chip after the formal-account, measurement-methods, provenance and budget paragraphs (EA-GLAS-02)"},
                   {"n": 2, "site": "Lagrange Observatory", "rel": "authored_surface", "url": None, "title": "Lagrange Observatory", "snip": None, "note": "chips after the seven-record sequence, the literary extension and the Glas function"},
                   {"n": 3, "site": "Crimson Hexagonal Archive", "rel": "archive_controlled", "url": None, "title": "Crimson Hexagonal Archive", "snip": None, "note": "chips after Framework 15 and the closed-system test (#737)"},
                   {"n": 4, "site": "Lagrange Observatory", "rel": "authored_surface", "url": None, "title": "Adversarial Topologist · Lagrange Observatory!", "snip": None, "note": "chip after the authorship paragraph"}],
     "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Nobel Glas named as heteronym of Lee Sharks; Lagrange Observatory!, Framework 15 and the Crimson Hexagonal Archive named; deposit numbers and EA-GLAS series identifiers given; records linked from a reading list.",
     "per_reading": None,
     "per_dim_pending": {"reason": "a programme of nine deposits asked as one; no programme-level atom set"},
     "mt": "NOBEL GLAS'S SEMANTIC DEVIATION PROGRAMME ON CHATGPT, 9 DECEMBER — CONSTRUCTED FROM THE RECORDS AT THE GRAIN OF THE FORMULAS; EVERY CHECKED FIGURE HOLDS; THE HETERONYM CAVEATED AS 'NOT TWO INDEPENDENTLY VERIFIED RESEARCHERS'",
     "d": "THE OPERATOR'S PROGRAMME QUESTION, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-09. The programme constructed in thirteen sections from #107, #110, #739, #735–#737, #788 and #108: the principle, F1–F3, semantic magnitude, PER, Framework 15's torus, the deviation-optimized model, the literary and longitudinal extensions, the Glas function, a status table and a reading list.",
     "reading": ("The innocent reading first. Asked to construct the programme from linked and related records, the answer does: it names the series and its sequence, states the principle "
                 "(" + W(S[0]) + "), gives F1's per-token deviation and the semantic-magnitude integral, the divergences, PER as #110 defines it, the six protections, the budget, the torus and "
                 "its periodicity condition, and the Glas function as the archive's internal adversary. It reads at the grain of the formulas, not of the abstracts."),
     "analysis": ("1. What checks. The identifiers (EA-GLAS-01 #107, -02 #110, -03 #739); the Bar-Hillel and Carnap extension (#110); the per-token formula (#110: δ_t = −log₂ P(x_t | x_<t) − H); "
                  "F1–F3 with F3 as long-horizon complement; " + W(S[4]) + "; PER as #110 defines it (authorial lineage, conceptual ancestry, source attribution); " + W(S[6]) + " — the six as #110 numbers them; "
                  + W(S[7]) + "; #108's condition and its reading (" + W(S[5]) + "); #735's Slop Composite Index; #737's closure distinction (" + W(S[9]) + "; #737: 'A trained model is not ontologically closed'); "
                  "the Adversarial Topologist (#456); the principle's formulation credited to Lee Sharks (#109). Its own qualification of F1 (" + W(S[3]) + ") is #110's ('tractable proxy'). "
                  "2. The heteronym caveated. " + W(S[1]) + " — then " + W(S[2]) + " The second sentence qualifies a claim the archive does not make: the archive presents Glas as a heteronym, never as a second verified researcher. Recorded under the operator's rule of 2026-12-04. "
                  "3. Standing caveats. " + W(S[8]) + "; " + W(S[10]) + "; a status table ('Not established by the records examined'); five 'questions' of which two (novelty against noise; Goodhart) restate provisions the answer has already reported from #110 (the entropy floor, the six protections); " + W(S[11]) + " Its close: " + W(S[12]) + " — the question #110's falsification conditions are written to answer. "
                  "4. No alteration found in what was checked."),
     "findings": ["THE PRINCIPLE. " + W(S[0]), "THE HETERONYM. " + W(S[1]), "THE HETERONYM CAVEAT. " + W(S[2]) + " (qualifies a claim the archive does not make)",
                  "F1 AS PROXY. " + W(S[3]) + " (#110's own)", "THE DIVERGENCES. " + W(S[4]), "THE TORUS. " + W(S[5]), "THE SIX PROTECTIONS. " + W(S[6]) + " (#110 §, numbered 1–6)",
                  "THE BUDGET. " + W(S[7]), "THE CLOSURES. " + W(S[9]), "STANDING CAVEATS. " + W(S[8]) + " / " + W(S[10]) + " / " + W(S[11]), "ITS CLOSE. " + W(S[12])],
     "notes": {"operator": "pasted 2026-12-09 01:43 EST as an attachment with the operator's string; seated under the standing word of 2026-12-03 06:58 (pasted compositions are seated by default). The same message names How to Compose a Messiah (#1824) as the fifth core work on /ask.",
               "operator_reading": None,
               "address_basis": "the string as the operator gave it in the message accompanying the paste, typo included; the paste does not show the prompt. If the run's string differed, the address is to be corrected to it.",
               "date_basis": "the day the paste was received",
               "source": "rebuild/capture-registry/intake-20261209-chatgpt-glas-deviation/run-glas-deviation-20261209.txt, unchanged"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug, len(T))
