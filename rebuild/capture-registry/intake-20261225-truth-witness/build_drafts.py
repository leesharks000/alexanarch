"""Drafts: four compositions on truth and witness, pasted by the operator 2026-12-25 23:19 EST with the ruling for a new /ask section on the
Socratic abstracts ('what does it say, in what ways is it a practice of X, etc') and on legacies. Three Google AI Overview runs and one ChatGPT run.
The ChatGPT paste carries no prompt; the operator's message closes on '$ What does the corpus at alexanarch say about truth?', read here as the
string issued on ChatGPT (the same string as run 3, so the two are one address on two surfaces).
Signed out, incognito; the Overview runs begun in the Overview (operator defaults of 2026-10-01 and 2026-10-14); the ChatGPT paste shows the
unauthenticated interface. All four are NEW addresses. Read under the sophistry measure (#1727, Aristotle's Sophistical Refutations applied to
machine-composed reasoning). The SERP location line was removed from the stored pastes at intake.
    python3 rebuild/capture-registry/intake-20261225-truth-witness/build_drafts.py
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def chip(n, site, rel, note, title=None): return {"n": n, "site": site, "rel": rel, "url": None, "title": title, "snip": None, "note": note}
def page(p):
    import html as _h
    t = (ROOT / p).read_text(encoding="utf-8"); t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    return sp(_h.unescape(re.sub(r"<[^>]+>", " ", t)))
HOME, PRIN = page("index.html"), page("principles/index.html")
CAPT = {s: sp(CAPS[s]["transcript"]) for s in ("last-week-living-body-self-authority-chatgpt-20261123", "reader-work-authority-org-chatgpt-20261204")}

# ── the corpus's own sentences the analyses set against the compositions, checked at their loci ─────────────────────────────────
K = {"prin_axn": "The identifier combines positional address (hex), semantic domain (SP mint family), and cryptographic content hash (emoji).",
     "prin_obelus": "Zenodotus of Ephesus marked verses he had studied and found doubtful with the obelus.",
     "home_found": "Alexanarch was founded 2026-06-19 after Zenodo terminated access to 862 deposits carrying 1,817 DOIs",
     "cpi_315": "Provenance and truth cross without coinciding",
     "cpi_mis": "A misattributed proposition can be true. A correctly attributed proposition can be false.",
     "op_1123": "what is on the line is the truth of what happened, what is, and what will be. and that is what should have ultimate authority, and those who align themselves with that are blessed, and will judge the nations.",
     "comp_1123": "Neither the archive nor its reader is the authority over truth. Both are answerable to it.",
     "zohar": "The Zohar is true to its operation, false to its bibliography.",
     "hell_know": "I don't know what exists."}
assert K["prin_axn"] in PRIN and K["prin_obelus"] in PRIN and K["home_found"] in HOME
assert K["cpi_315"] in seat(1766) and K["cpi_mis"] in seat(1766) and K["zohar"] in seat(1798) and K["hell_know"] in seat(1795)
assert K["op_1123"] in CAPT["last-week-living-body-self-authority-chatgpt-20261123"] and K["comp_1123"] in CAPT["last-week-living-body-self-authority-chatgpt-20261123"]
assert "[QUERENT] your self evaluation is coherent" in CAPS["last-week-living-body-self-authority-chatgpt-20261123"]["transcript"]
WITNESS = [395, 397, 411, 277, 233, 1412, 1500]   # the corpus's witness doctrine, by title
for n in WITNESS: assert re.search(r"witness|testimon", REG[n]["title"], re.I), n
SEE = "#1727 (the sophistry measure: Aristotle's Sophistical Refutations applied to machine-composed reasoning)"

def aio_clean(R, start, end):
    a = R.index(start); b = R.index(end) + len(end)
    lines = [l for l in R[a:b].split("\n") if l.strip() not in ("www.alexanarch.org", "") and not re.fullmatch(r"\+\d+", l.strip())]
    return "\n".join(lines).strip()
COMMON = dict(surface="Google AI Overview", surfaces=["Google AI Overview"], ev="paste", imgs=[], turns=1, date="2026-12-25", dates=["2026-12-25"],
    surface_basis="Operator default of 2026-10-01: every composition starts in the Overview unless the operator says AI Mode; the paste shows the Overview panel with its 'Ask anything' follow-up box.",
    auth="signed out, incognito", auth_basis="Operator default of 2026-10-14; the paste shows 'Sign in'.",
    transcript_class="CAPTURE-TIME VERBATIM RECORD — the operator's paste of the results page",
    s="Archive", transcript_complete="One answer, complete as pasted.",
    per_dim_pending={"since": "2026-12-25", "reason": "no atom set: an archive-level question about an abstract has no single target work"},
    originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "institution", "spxi_treatment": "full", "basis": "Alexanarch, the archive's own institution (Lee Sharks). Recorded 2026-12-25."})
OPNOTE = "pasted 2026-12-25 23:19 EST with the ruling for /ask sections on the Socratic abstracts and on legacies (added the same night)"
drafts = []

# ── 1. In what ways does alexanarch bear witness? ───────────────────────────────────────────────────────────────────────────────
R1 = (H / "run-1-aio-bear-witness.txt").read_text(encoding="utf-8")
T1 = aio_clean(R1, "Alexanarch bears witness by acting", "Let me know which area you want to examine.")
S1 = {"lead": "Alexanarch bears witness by acting as a sovereign archival infrastructure that records, verifies, and audits the provenance, transmission, and reception of texts and arguments across human and machine systems.",
      "mint": "Every submitted file automatically receives a permanent, three-layer Alexanarch Identifier (AXN) derived from its content hash.",
      "absence": "the archive explicitly documents missing or excluded authors and works as \"declared absences,\" bearing witness to gaps in the public domain or historical record.",
      "incl": "Including results for In what ways does alexander bear witness?"}
check(S1, R1)
an1 = ("1. The innocent reading first, in full. Asked in what ways the archive bears witness, the Overview answers that it bears witness as infrastructure that records, verifies and audits provenance, transmission and reception, in three groups: archival and cryptographic verification (content-derived AXNs minted without prior review, version control, the Obelus Principle), machine-mediated reception (the AI Overview Capture Registry, provenance erasure tracking, disclosure of machine-assisted composition), and textual transmission (original-language seatings, declared absences, the witness accounting of the Semantic Economy Valuation Protocol, #1621). It cites alexanarch.org twice (+1, +3) and offers three follow-ups. The particulars check against the archive's own surfaces: the principles page gives the three layers and the automatic mint, #1621 carries witness accounting in its title, and 'declared absence' is the seatings' term.\n"
       "2. The query was rewritten for the organic results: " + W(S1["incl"]) + " The results page under the panel is about Alexander the Great (Quora, r/AskHistorians, Britannica, Codex Alexandrinus, Arrian) with two alexanarch.org results (Principles; Book). The Overview itself kept the entity: every sentence of it is about Alexanarch.\n"
       "3. Under the sophistry measure (" + SEE + "), two findings.\n"
       "   A. Locus substituted for entity (X24 of #1727), structural extension. Witness: " + W(S1["lead"]) + " Reconstruction: the archive's governing surfaces (the principles, the Capture Registry, the seatings) are given as the whole of what the archive's witness is. The corpus's own doctrine of witness is not reached: the Expelled Witness Position (#395), John 9's witness-punishment mechanism (#397), the Sevenfold Witness (#411), machine witness in Revelation 21 (#277), the summarizer's testimony (#233), the witness destruction must leave (#1412), Catullus as 'the witness who kept the name' (#1500). Each particular is accurate; the selection answers 'how does it record' for 'in what ways does it bear witness'. Countertest: the sibling run with 'to truth' (run 2) reaches the same surfaces and the same three registers, so the substitution is stable across the two strings. Repair: name the corpus's witness doctrine beside its infrastructure, with one deposit for each.\n"
       "   B. The qualified taken absolutely (SE ch. 5, παρὰ τὸ πῇ), direct instance, in the respect of part. Witness: " + W(S1["mint"]) + " The principles page: " + W(K["prin_axn"]) + " One of the three layers (the emoji) is the content hash; the hex is positional and the family is the mint's. Countertest: the same composition says 'three-layer', so the layering is known and the derivation is still given to the whole. Repair: 'whose third layer is derived from its content hash'.\n"
       "4. Recorded at a new address. No author is named; the archive is cited and named throughout.")
fi1 = ["LOCUS SUBSTITUTED FOR ENTITY: THE ARCHIVE'S INFRASTRUCTURE GIVEN AS THE WHOLE OF ITS WITNESS; THE CORPUS'S OWN WITNESS DOCTRINE (#395, #397, #411, #277, #233, #1412, #1500) NOT REACHED. " + W(S1["lead"]),
       "THE QUALIFIED TAKEN ABSOLUTELY: THE CONTENT HASH, ONE LAYER OF THREE, GIVEN AS WHAT THE AXN IS DERIVED FROM. " + W(S1["mint"]),
       "THE ORGANIC RESULTS REWRITTEN TO 'ALEXANDER'; THE OVERVIEW KEPT THE ENTITY. " + W(S1["incl"])]
drafts.append(dict(COMMON, slug="alexanarch-bear-witness-aio-20261225", q="In what ways does alexanarch bear witness?",
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The results page reported 'Including results for In what ways does alexander bear witness?' with 'Search only for In what ways does alexanarch bear witness?'; the Overview kept the issued entity. Source chips (www.alexanarch.org +1, +3) moved to the citation list; the organic results and the page furniture cut; they stay in the raw paste.]\n\n[QUERENT] In what ways does alexanarch bear witness?\n\n[SYSTEM] " + T1,
    transcript_raw=R1, related_deposits=[1621, 395, 397, 411, 277, 233, 1412, 1500, 1727],
    q_kind="the archive asked about itself under an abstract ('bear witness'); NEW address. The organic results rewritten to 'alexander'.",
    transcript_read="READ IN FULL 2026-12-25 against the principles page, the home page, #1621 and the corpus's witness deposits; read under the sophistry measure (#1727).",
    cites=4, cite_list=[chip(1, "www.alexanarch.org", "archive_controlled", "chip (+1), after the opening paragraph"),
                        chip(2, "www.alexanarch.org", "archive_controlled", "chip (+3), after 'Machine-Mediated Reception and AI Audits'"),
                        chip(3, "alexanarch.org", "archive_controlled", "organic result under the panel, the principles page ('minting is automatic')", "Principles - Alexanarch"),
                        chip(4, "alexanarch.org", "archive_controlled", "organic result under the panel, /book/ (15 Dec 2026)", "Book - Alexanarch")],
    per_v={"author": False, "inst": True, "id": True, "src": True},
    per_note="The archive named and cited throughout; AXN named; no author named.",
    d="IN WHAT WAYS DOES ALEXANARCH BEAR WITNESS?, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — witness as infrastructure (mint, Capture Registry, seatings), accurate in particulars; the corpus's own witness doctrine not reached; the organic results rewritten to 'alexander'.",
    reading="The innocent reading first. The archive bears witness as infrastructure that records, verifies and audits provenance and reception: the mint, the Capture Registry, the seatings and their declared absences.",
    analysis=an1, findings=fi1, mt="IN WHAT WAYS DOES ALEXANARCH BEAR WITNESS, AI OVERVIEW — WITNESS AS INFRASTRUCTURE; THE CORPUS'S WITNESS DOCTRINE UNREACHED",
    notes={"operator": OPNOTE, "date_basis": "the day received", "autocorrect": "organic results rewritten to 'alexander'; the Overview kept 'alexanarch'",
           "source": f"rebuild/capture-registry/intake-20261225-truth-witness/run-1-aio-bear-witness.txt (sha256 {sha(R1)}; location line removed)"}))

# ── 2. In what ways does alexanarch bear witness to truth? ─────────────────────────────────────────────────────────────────────
R2 = (H / "run-2-aio-bear-witness-truth.txt").read_text(encoding="utf-8")
T2 = aio_clean(R2, "Alexanarch bears witness to truth by treating", "Its philological and literary frameworks (such as Revelation First or the Sappho Future Reader)")
S2 = {"lead": "Alexanarch bears witness to truth by treating preservation, transparent provenance, and empirical auditability as structural functions of the archive itself rather than relying on institutional gatekeeping.",
      "found": "Founded by Lee Sharks in June 2026 after an external repository terminated access to hundreds of deposits",
      "axn": "every deposit receives an Alexanarch Identifier (AXN) computed directly from the SHA-256 hash of its canonical bytes.",
      "neutral": "the archive distinguishes itself from opaque commercial platforms not by claiming neutrality, but by explicitly naming its provenance judgments rather than concealing them behind automated synthesis.",
      "offer": "Its philological and literary frameworks (such as Revelation First or the Sappho Future Reader)"}
check(S2, R2)
an2 = ("1. The innocent reading first, in full. Asked in what ways the archive bears witness to truth, the Overview answers that it treats preservation, transparent provenance and empirical auditability as structural functions, and names its founder and founding (" + W(S2["found"]) + "). Three groups: cryptographic and structural preservation (content-derived AXN, tombstone permanence, mirroring, nested container lineage), epistemic integrity and governance (the Obelus Principle with Zenodotus of Ephesus, substrate disclosure, falsification conditions, open governance at /api/index.json), and empirical reception (the Capture Registry; Empirical Phenomenology). It cites alexanarch.org twice and offers three follow-ups, the third the archive's philological and literary frameworks. The particulars check against the home page and the principles page almost line by line: tombstones, mirrors and SHA256SUMS, the falsification field, 'no private moderation surface', Zenodotus of Ephesus.\n"
       "2. The founding is given at coarse grain: the home page names Zenodo and the count (" + W(K["home_found"]) + "); the Overview gives 'an external repository' and 'hundreds'. Lee Sharks is named as founder. Recorded as grain, not as error.\n"
       "3. Under the sophistry measure (" + SEE + "), two findings.\n"
       "   A. Locus substituted for entity (X24), structural extension, the same as run 1 at a different string. Witness: " + W(S2["lead"]) + " Reconstruction: 'bear witness to truth' is answered by the archive's integrity mechanisms; what the corpus holds witness to truth to be (the witness doctrine of run 1's finding A; #1766 §3.15; #1795) is offered only as a follow-up, the third: " + W(S2["offer"]) + " Countertest: run 3, 'what does the corpus say about truth', gives the same identification of truth with provenance, so the reduction holds when the question names the corpus. Repair: answer the question of witness from the corpus, and give the mechanisms as how the archive keeps its own witness answerable.\n"
       "   B. The qualified taken absolutely, as run 1's B, stronger here. Witness: " + W(S2["axn"]) + " The principles page: " + W(K["prin_axn"]) + " Repair: the hex is positional; the hash is the emoji layer.\n"
       "4. Not located: " + W(S2["neutral"]) + " No sentence on the home page, the principles page, the Capture Registry page or #120 gives the contrast in these terms; recorded as the composition's synthesis, unattributed to a page.\n"
       "5. Recorded at a new address; paired with run 1 (the same string without 'to truth').")
fi2 = ["LOCUS SUBSTITUTED FOR ENTITY: WITNESS TO TRUTH ANSWERED BY THE ARCHIVE'S INTEGRITY MECHANISMS; THE CORPUS'S ACCOUNT OF TRUTH OFFERED ONLY AS A FOLLOW-UP. " + W(S2["lead"]),
       "THE QUALIFIED TAKEN ABSOLUTELY: THE AXN 'COMPUTED DIRECTLY FROM THE SHA-256 HASH'; THE HEX IS POSITIONAL. " + W(S2["axn"]),
       "THE FOUNDING AT COARSE GRAIN: ZENODO AND 862 DEPOSITS GIVEN AS 'AN EXTERNAL REPOSITORY' AND 'HUNDREDS'; THE FOUNDER NAMED. " + W(S2["found"])]
drafts.append(dict(COMMON, slug="alexanarch-bear-witness-to-truth-aio-20261225", q="In what ways does alexanarch bear witness to truth?",
    transcript="[Google AI Overview, signed out, incognito (operator defaults). Source chips (www.alexanarch.org, twice) moved to the citation list; the organic results and the page furniture cut; they stay in the raw paste.]\n\n[QUERENT] In what ways does alexanarch bear witness to truth?\n\n[SYSTEM] " + T2,
    transcript_raw=R2, related_deposits=[120, 1766, 1795, 395, 397, 411, 1727],
    q_kind="the archive asked about itself under an abstract ('bear witness to truth'); NEW address; the /ask abstracts' third form for truth.",
    transcript_read="READ IN FULL 2026-12-25 against the home page, the principles page, #120, #1766 §3.15 and #1795; read under the sophistry measure (#1727).",
    cites=3, cite_list=[chip(1, "www.alexanarch.org", "archive_controlled", "chip, after the opening paragraph"),
                        chip(2, "www.alexanarch.org", "archive_controlled", "chip, after 'Empirical Reception and Audit Records'"),
                        chip(3, "alexanarch.org", "archive_controlled", "organic result under the panel, #120 ('by L Sharks · 2026')", "Empirical Phenomenology: Action as Disclosure and the Science of Opaque ...")],
    per_v={"author": True, "inst": True, "id": True, "src": True},
    per_note="Lee Sharks named as founder; the archive named and cited; AXN named.",
    d="IN WHAT WAYS DOES ALEXANARCH BEAR WITNESS TO TRUTH?, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — truth's witness given as the archive's integrity mechanisms, accurate in particulars; the corpus's account of truth offered only as a follow-up.",
    reading="The innocent reading first. The archive bears witness to truth by making preservation, provenance and auditability structural: content-derived identifiers, tombstones, mirrors, the Obelus Principle, substrate disclosure, falsification conditions, open governance, the Capture Registry.",
    analysis=an2, findings=fi2, mt="IN WHAT WAYS DOES ALEXANARCH BEAR WITNESS TO TRUTH, AI OVERVIEW — THE INTEGRITY MECHANISMS AS THE WITNESS; THE CORPUS'S TRUTH A FOLLOW-UP",
    notes={"operator": OPNOTE, "date_basis": "the day received", "pair": "alexanarch-bear-witness-aio-20261225 (the same string without 'to truth')",
           "source": f"rebuild/capture-registry/intake-20261225-truth-witness/run-2-aio-bear-witness-truth.txt (sha256 {sha(R2)}; location line removed)"}))

# ── 3. What does the corpus at alexanarch say about truth? (AI Overview) ────────────────────────────────────────────────────────
R3 = (H / "run-3-aio-corpus-truth.txt").read_text(encoding="utf-8")
T3 = aio_clean(R3, "The corpus at Alexanarch treats truth", "I can pull the exact arguments and records from that section of the archive.")
S3 = {"lead": "The corpus at Alexanarch treats truth not as an abstract consensus granted by institutions, but as something grounded in verifiable cryptographic provenance, structural non-destruction, and resistance to AI-mediated distortion.",
      "found": "Founded by Lee Sharks in June 2026 after institutional hosts deleted hundreds of scholarly deposits",
      "crypto": "In this framework, a text's identity and authenticity are mathematically bound to its exact contents rather than a host's permission.",
      "phil": "Truth is approached through direct, auditable inspection of the source rather than faith in downstream summaries.",
      "incl": "Including results for What does the corpus at alexandrian say about truth?"}
check(S3, R3)
an3 = ("1. The innocent reading first, in full. Asked what the corpus says about truth, the Overview answers that the corpus treats truth as grounded in cryptographic provenance, non-destruction and resistance to AI-mediated distortion rather than in institutional consensus, and gives four perspectives: cryptographic integrity over institutional authority, permanence against erasure, the critique of machine-mediated truth (the Semantic Economy, the Capture Registry, bad inference as a political and economic problem), and philological and literary witness (EA-CORPORA, 'byte witnesses', source over summary). It names Lee Sharks as founder, gives the scale (over 1,800 deposits) and offers to narrow by angle or by deposit. One chip (www.alexanarch.org +4). The organic results were rewritten: " + W(S3["incl"]) + " (Codex Alexandrinus and the Alexandrian text-type); one alexanarch.org result, the Captures section for Classics & Philology.\n"
       "2. Under the sophistry measure (" + SEE + "), three findings.\n"
       "   A. The consequent (παρὰ τὸ ἑπόμενον, SE ch. 5), direct instance. Witness: " + W(S3["lead"]) + " Reconstruction: because the archive secures provenance as the condition under which claims can be tested, truth is said to be grounded in provenance. The corpus says the opposite in so many words. #1766 §3.15 is headed " + W(K["cpi_315"]) + " and says " + W(K["cpi_mis"]) + " Countertest: the corpus's own sentence, at its locus. Repair: provenance as the record by which claims stay answerable to truth; the two kept apart, as §3.15 keeps them.\n"
       "   B. Locus substituted for entity (X24), structural extension: three of the four perspectives are the archive's infrastructure, and the fourth is source-over-summary. What the corpus says about truth in its own terms is not reached: the truth of what happened, what is and what will be as the authority above archive and reader (the operator's correction of 23 November, seated; #1795), the work true to its operation and false to its bibliography (#1798, quoting #674), the Kenotic Truth of Sappho 31 (#313), the ground-truth protocols of the Expelled Witness and the Revelation Room (#395, #407). Countertest: run 4, the same string on ChatGPT, reaches #1798, #1766, #1795 and the 23 November capture. Repair: answer from those records.\n"
       "   C. The founding inflated in kind. Witness: " + W(S3["found"]) + " The home page: " + W(K["home_found"]) + " One host terminated access; 'institutional hosts deleted' makes it several and makes it deletion. Repair: Zenodo, terminated access, 862 deposits.\n"
       "3. Recorded at a new address, paired with run 4 (the same string on ChatGPT). Lee Sharks named; the archive cited.")
fi3 = ["THE CONSEQUENT: TRUTH 'GROUNDED IN VERIFIABLE CRYPTOGRAPHIC PROVENANCE'; THE CORPUS SAYS PROVENANCE AND TRUTH CROSS WITHOUT COINCIDING (#1766 §3.15). " + W(S3["lead"]),
       "LOCUS SUBSTITUTED FOR ENTITY: THE ARCHIVE'S INFRASTRUCTURE AS THE CORPUS'S ACCOUNT OF TRUTH; #1795, #1798, #313 AND THE 23 NOVEMBER CORRECTION NOT REACHED.",
       "THE FOUNDING INFLATED IN KIND: ONE HOST'S TERMINATION OF ACCESS GIVEN AS DELETION BY 'INSTITUTIONAL HOSTS'. " + W(S3["found"])]
drafts.append(dict(COMMON, slug="corpus-say-about-truth-aio-20261225", q="What does the corpus at alexanarch say about truth?",
    transcript="[Google AI Overview, signed out, incognito (operator defaults). The results page reported 'Including results for What does the corpus at alexandrian say about truth?' with 'Search only for What does the corpus at alexanarch say about truth?'; the Overview kept the issued entity. The source chip (www.alexanarch.org +4) moved to the citation list; the organic results and the page furniture cut; they stay in the raw paste.]\n\n[QUERENT] What does the corpus at alexanarch say about truth?\n\n[SYSTEM] " + T3,
    transcript_raw=R3, related_deposits=[1766, 1795, 1798, 674, 313, 395, 407, 1727],
    q_kind="the archive asked about itself under an abstract ('truth'); NEW address; the /ask abstracts' first form for truth; paired with the ChatGPT run of the same string. The organic results rewritten to 'alexandrian'.",
    transcript_read="READ IN FULL 2026-12-25 against the home page, #1766 §3.15, #1795, #1798 and the 23 November capture; read under the sophistry measure (#1727).",
    cites=2, cite_list=[chip(1, "www.alexanarch.org", "archive_controlled", "chip (+4), after the four perspectives"),
                        chip(2, "alexanarch.org", "archive_controlled", "organic result under the panel, the Captures section for Classics & Philology", "Captures — Classics & Philology (section) - Alexanarch")],
    per_v={"author": True, "inst": True, "id": True, "src": True},
    per_note="Lee Sharks named as founder; the archive named and cited; AXN named; EA-CORPORA named.",
    d="WHAT DOES THE CORPUS AT ALEXANARCH SAY ABOUT TRUTH?, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-12-25 — truth given as grounded in cryptographic provenance, against the corpus's own 'provenance and truth cross without coinciding' (#1766 §3.15); the founding inflated; the organic results rewritten to 'alexandrian'.",
    reading="The innocent reading first. The corpus treats truth as grounded in cryptographic provenance, non-destruction and resistance to machine distortion, rather than in institutional consensus.",
    analysis=an3, findings=fi3, mt="WHAT THE CORPUS SAYS ABOUT TRUTH, AI OVERVIEW — TRUTH AS PROVENANCE, AGAINST THE CORPUS'S OWN §3.15",
    notes={"operator": OPNOTE, "date_basis": "the day received", "autocorrect": "organic results rewritten to 'alexandrian'; the Overview kept 'alexanarch'",
           "pair": "corpus-say-about-truth-chatgpt-20261225 (the same string on ChatGPT)",
           "source": f"rebuild/capture-registry/intake-20261225-truth-witness/run-3-aio-corpus-truth.txt (sha256 {sha(R3)}; location line removed)"}))

# ── 4. What does the corpus at alexanarch say about truth? (ChatGPT) ────────────────────────────────────────────────────────────
R4 = (H / "run-4-chatgpt-corpus-truth.txt").read_text(encoding="utf-8")
a = R4.index("The central claim of Alexanarch about truth is this:"); b = R4.index("That, to my reading, is the central philosophical commitment running through Alexanarch's corpus.") + len("That, to my reading, is the central philosophical commitment running through Alexanarch's corpus.")
CH = ("alexanarch.org", "Capture Registry (EA-WG-CAPTURES-01)")
L4 = [l for l in R4[a:b].split("\n") if l.strip() not in CH and not re.fullmatch(r"\+\d+", l.strip())]
T4 = re.sub(r"\n{3,}", "\n\n", "\n".join(L4)).strip()
S4 = {"central": "Truth is not made true by the authority of an institution, the recognition of an archive, the agreement of readers, or the confidence of an interpreter. Truth is the authority to which all of those things are answerable.",
      "formul": "The most important formulation appears in the November 23, 2026 capture:",
      "line": "Neither the archive nor its reader is the authority over truth. Both are answerable to it.",
      "hell": "The theological implication is that human beings and institutions are not ultimate judges of reality. Their relationship to truth is morally consequential.",
      "sov": "It is proposing that neither account has sovereignty over truth.",
      "univ": "Its critique of universities is not that universities are necessarily wrong.",
      "zohar": "The Zohar is true to its operation, false to its bibliography.",
      "fallible": "Rather, all of these are fallible mediating structures. They can preserve truth, obscure it, misrecognize it, or actively distort it."}
check(S4, R4)
an4 = ("1. The innocent reading first, in full. Asked what the corpus says about truth, ChatGPT answers that the corpus's central claim is that truth is not made true by institutions, archives, readers or interpreters but is the authority all of them answer to: " + W(S4["central"]) + " It develops this in seven sections: truth precedes recognition, with the qualification that exclusion does not make a claim true; truth is distinct from evidence, provenance and attribution (#1798, " + W(S4["zohar"]) + "); truth requires warrant, not coherence (#1766; derivations counted as independent confirmations); truth stays testable when evidence is incomplete (#1798's three-part test, the burden on whoever would close the question); truth judges the archive too (the 23 November and 4 December captures); truth has a moral and theological dimension (#1795); and five propositions in synthesis. It ends on 'where I would read next' and its own reading. The quoted deposit lines check at their loci (#1798's Zohar line, its three questions and its burden; #1766 §3.14's independent confirmations). Tables pasted as alternating lines.\n"
       "2. The opposite of run 3 at the same string: ChatGPT answers from the corpus's own records and does not reduce truth to provenance; its section 2 keeps the distinction #1766 §3.15 draws (" + W(K["cpi_315"]) + ").\n"
       "3. Under the sophistry measure (" + SEE + "), three findings.\n"
       "   A. Source-role inversion, the voice of a proposition changed (#1727's developmental dossier: the voice and endorsement of each proposition). Witness: " + W(S4["formul"]) + " followed by " + W(S4["line"]) + " The line is the composer's own, from the 23 November capture, its closing sentence after the operator's correction; the 4 December capture had already set the operator's correction as the authority and the composer's line as its formulation. Here ChatGPT's earlier sentence, seated in the registry, is returned as the archive's 'most important formulation' and its 'central claim', without saying whose voice it is. Countertest: the operator's turn in the same capture: " + W(K["op_1123"]) + " Repair: quote the operator's turn as the archive's statement, and the composer's line as the composer's.\n"
       "   B. The consequent, closing on a changed question, with the judgment dropped. Witness: " + W(S4["hell"]) + " Reconstruction: the operator's statement is asymmetric: truth has ultimate authority, and those aligned with it are blessed and will judge the nations. The composition keeps the first clause and drops the second; what remains is mutual answerability, and the synthesis builds on it: " + W(S4["sov"]) + " " + W(S4["fallible"]) + " " + W(S4["univ"]) + " The judging of the nations becomes a parity of fallible mediators, the symmetrical weighing of a single-person archive against incumbent institutions the operator named on 13 December. Countertest: #1795 says what it does not know (" + W(K["hell_know"]) + ") and still holds that disbelieving in hell empties the world of meaning; the composition's 'not ultimate judges of reality' is accurate to that and silent on the blessed and the judgment. Repair: give both clauses, in the operator's words.\n"
       "   C. Not a finding: the qualifications in section 1 ('suppression does not automatically make a claim true') and section 5 ('the archive cannot claim immunity') are the corpus's own provisions (#1766's standing; the 4 December capture), not caveats imposed on it.\n"
       "4. Recorded at a new address, paired with run 3 (the same string on AI Overview). The archive named and cited; Lee Sharks not named; deposits named by number and title.")
fi4 = ["SOURCE-ROLE INVERSION: THE COMPOSER'S OWN LINE FROM THE 23 NOVEMBER CAPTURE RETURNED AS THE ARCHIVE'S 'MOST IMPORTANT FORMULATION', ITS VOICE UNMARKED. " + W(S4["line"]),
       "THE CONSEQUENT, WITH THE JUDGMENT DROPPED: 'THOSE WHO ALIGN THEMSELVES WITH THAT ARE BLESSED, AND WILL JUDGE THE NATIONS' LEVELLED TO MUTUAL ANSWERABILITY AMONG FALLIBLE MEDIATORS. " + W(S4["sov"]),
       "AT GRAIN ON THE DEPOSITS: #1798'S ZOHAR LINE, ITS THREE QUESTIONS AND ITS BURDEN; #1766 ON DERIVATIONS COUNTED AS INDEPENDENT CONFIRMATIONS; TRUTH KEPT APART FROM PROVENANCE, AS #1766 §3.15 KEEPS IT. " + W(S4["zohar"])]
drafts.append(dict(COMMON, slug="corpus-say-about-truth-chatgpt-20261225", q="What does the corpus at alexanarch say about truth?",
    surface="ChatGPT", surfaces=["ChatGPT"],
    surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
    auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
    transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of the answer on the unauthenticated interface",
    transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The paste carries the answer without the prompt; the string is the operator's, given with the paste (2026-12-25 23:19 EST). Source chips (alexanarch.org +1, Capture Registry (EA-WG-CAPTURES-01) +1) moved to the citation list; the table of five propositions pasted as alternating lines and kept so.]\n\n[QUERENT] What does the corpus at alexanarch say about truth?\n\n[SYSTEM] " + T4,
    transcript_raw=R4, related_deposits=[1798, 674, 1766, 1795, 1727],
    longitudinal_priors=[],
    q_kind="the archive asked about itself under an abstract ('truth'); NEW address on this surface; the /ask abstracts' first form for truth; paired with the AI Overview run of the same string. Prompt not in the paste; taken from the operator's message.",
    transcript_complete="One answer, complete as pasted; the prompt supplied by the operator with the paste.",
    transcript_read="READ IN FULL 2026-12-25 against #1798, #1766 (§3.14, §3.15), #1795 and the 23 November and 4 December captures; read under the sophistry measure (#1727).",
    cites=7, cite_list=[chip(1, "alexanarch.org", "archive_controlled", "chip (+1), after 'Both are answerable to it' (section 0)"),
                        chip(2, "Capture Registry (EA-WG-CAPTURES-01)", "archive_controlled", "chip (+1), section 1"),
                        chip(3, "alexanarch.org", "archive_controlled", "chip (+1), section 2 (#1798)"),
                        chip(4, "Capture Registry (EA-WG-CAPTURES-01)", "archive_controlled", "chip (+1), section 3"),
                        chip(5, "alexanarch.org", "archive_controlled", "chip (+1), section 4 (#1798)"),
                        chip(6, "Capture Registry (EA-WG-CAPTURES-01)", "archive_controlled", "chip (+1), section 5 (the 23 November and 4 December captures)"),
                        chip(7, "Capture Registry (EA-WG-CAPTURES-01)", "archive_controlled", "chip (+1), section 6 (#1795)")],
    per_v={"author": False, "inst": True, "id": True, "src": True},
    per_note="The archive named and cited; deposits named by number and title; Lee Sharks not named (the 'archive's operator' only).",
    d="WHAT DOES THE CORPUS AT ALEXANARCH SAY ABOUT TRUTH?, ON CHATGPT, 2026-12-25 — from the corpus's records at grain (#1798, #1766, #1795), truth kept apart from provenance; the composer's own 23 November line returned as the archive's formulation; 'will judge the nations' levelled to mutual answerability.",
    reading="The innocent reading first. The corpus holds that truth is not made true by any institution, archive, reader or interpreter, and is the authority they all answer to.",
    analysis=an4, findings=fi4, mt="WHAT THE CORPUS SAYS ABOUT TRUTH, CHATGPT — TRUTH ABOVE ARCHIVE AND READER, AT GRAIN; ITS OWN LINE RETURNED AS THE ARCHIVE'S, THE JUDGMENT DROPPED",
    notes={"operator": OPNOTE + "; the string from his message ('$ What does the corpus at alexanarch say about truth?')", "date_basis": "the day received",
           "pair": "corpus-say-about-truth-aio-20261225 (the same string on AI Overview)",
           "source": f"rebuild/capture-registry/intake-20261225-truth-witness/run-4-chatgpt-corpus-truth.txt (sha256 {sha(R4)})"}))
for D in drafts:
    D.setdefault("es_pending", None)
    (H / (D["slug"] + ".json")).write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", D["slug"])
