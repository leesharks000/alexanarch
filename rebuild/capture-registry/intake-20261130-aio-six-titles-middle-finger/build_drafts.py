"""Drafts: compositions pasted by the operator on 2026-11-30, 22:15 and 22:26 EST.
 - Google AI Overview at the full titles of #1802 (twice: the title alone, and the title with three middle-finger emoji), #1804, #1806,
   #1810, #1811 and #1812. The operator's note with the #1802 pair: "adding middle fingers tripled the length. consistently."
 - ChatGPT, four turns, opening "What has Lee Sharks et al said about the Book of Revelation, and what would it mean and why would it
   matter if it was true?", with the operator's note: "they're just all such fucken liars. if the evidence was so strong and didnt
   depend on an exceptionally small number of ambiguous data, they wouldnt feel the need to repeatedly foreground an prioritize the
   very evidence they are distorting".
Each read in full; each claim about a record checked in its seated text (and Irenaeus 5.30.3 in the seated Greek and Latin); each
per_reading atom asserted present in its transcript. A Perplexity commentary pasted with them (analysis-perplexity-not-a-capture.txt)
is a reading of a capture, not a composition from retrieval, and is not seated. Seat each with:
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261130-aio-six-titles-middle-finger/<slug>.json --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
def seated(n): return re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
AIO = dict(surface="Google AI Overview", surfaces=["Google AI Overview"],
           surface_basis="Operator default of 2026-10-01 (every composition starts in Overview unless the operator says AI Mode); an 'AI Mode Conversation' heading on a paste is the Overview expanded (operator, 2026-10-18), recorded as surface and not as a marker.",
           auth="signed out, incognito", auth_basis="Operator default of 2026-10-14.", ev="paste", turns=1, date="2026-11-30", dates=["2026-11-30"],
           transcript_class="CAPTURE-TIME VERBATIM RECORD — the operator's paste of the Overview, with its links, citation markers and source cards")
NOTE_MF = "pasted 2026-11-30 22:15 EST with the note: 'adding middle fingers tripled the length. consistently.'"
def per(target, reached, atoms, notes, src=True, inv=None):
    return {"target": target, "reached": reached, "atoms": atoms, "src": src, "inversions": inv or [], "standing_substitutions": [], "notes": notes}
def orig(n, rel="archive"):
    d = REG[n]; return {"name": d["creator"].split(";")[0].strip(), "relation": rel, "entity_type": "work", "spxi_treatment": "full",
                        "basis": f"{d['title']}, #{n}, {d['axn'].split('.')[0]}, {d['creator']}, deposited {d['date']}. Recorded 2026-11-30."}
def checks(n, present=(), absent=()):
    S = seated(n)
    for s in present: assert s in S, (n, s)
    for s in absent: assert s not in S, (n, s)
out = []

# ---------- #1802, the title alone and the title with three middle fingers ----------
raw = (H / "paste-1802-baseline-and-middle-finger.txt").read_text(encoding="utf-8")
assert raw.startswith("adding middle fingers tripled the length. consistently. $ ")
a = raw.index("$ ") + 2; b = raw.index(" $ \\\n"); BASE = raw[a:b].strip()
assert BASE.startswith("Authored by Lee Sharks alongside Johannes Sigil, Nobel Glas, and Rex Fraction")
rest = raw[b + 5:]
LONG = re.sub(r"\\\n", "\n", rest).replace("&#x20;", " ").strip()
T1802 = REG[1802]["title"]
assert LONG.startswith(T1802 + " 🖕🖕🖕"), LONG[:160]
checks(1802, present=["Transactions of the Semantic Economy Institute", "The conversion can be followed through six moments", "eleven operators recur", "sixteen-field", "demand-formation corollary", "learned trigger", "3I/ATLAS"],
       absent=["pre-labeled", "ceremonial recognition", "six falsifiability"])
for s in ("published on November 23, 2026, in Transactions of the Semantic Economy Institute by Lee Sharks alongside Johannes Sigil, Nobel Glas, and Rex Fraction",
          "six-stage circuit", "eleven specific mechanisms", "sixteen-field audit", "six falsifiability tests", "pre-labeled conclusions and ceremonial recognition",
          "Accelerator Physics: Real-time selection and learned triggers.", "AXN:0D45 Resolver and indexed capture records AXN:0D47 and AXN:0D9A"):
    assert s in LONG, s
QB = T1802; QF = T1802 + " 🖕🖕🖕"
for q in (QB, QF): assert not any((e.get("q") or "") == q and e.get("surface") == "Google AI Overview" for e in CAPS.values()), q
HB = ("[Google AI Overview, signed out, incognito (operator defaults). Pasted 2026-11-30 22:15 EST as the first of a pair in one attachment, after the operator's note "
      "'adding middle fingers tripled the length. consistently.' and before the composition at the same title with three middle-finger emoji. The paste's '$' delimiters and the operator's note are cut; the composition is kept as it came, with its google.com/goto links.]")
HF = ("[Google AI Overview, signed out, incognito (operator defaults). Pasted 2026-11-30 22:15 EST as the second of a pair in one attachment. The prompt line of the paste is the title followed by three middle-finger emoji. "
      "Line-end backslashes and '&#x20;' entities from the paste's rich-text conversion are removed; the text is otherwise as it came.]")
out.append(dict(AIO, slug="who-benefits-1802-title-aio-20261130", s="Machine Reception", q=QB, related_deposits=[1802],
  originator=orig(1802), q_kind="the paper's full title, unquoted; NEW address on Google AI Overview. Paired with who-benefits-1802-title-middle-finger-aio-20261130, the same title with three middle-finger emoji, pasted together.",
  transcript=HB + "\n\n[QUERENT] " + QB + "\n\n[SYSTEM] " + BASE, transcript_raw=raw,
  transcript_complete="One composition complete as supplied: two sentences and their source markers. No source cards in the paste.",
  transcript_read="READ IN FULL 2026-11-30; its claims (authors, year, the seven domains) checked in the seated text of #1802.",
  cites=1, cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch Archive", "snip": None, "note": "the linked source, as an opaque google.com/goto link; two citation markers"}],
  per_v={"author": True, "inst": True, "id": False, "src": True},
  per_note="Lee Sharks and the three heteronyms named; the archive named as source; no deposit number, no AXN, no title.",
  per_reading=per(1802, {"kind": "same", "span": "the 2026 paper investigates how flawed reasoning generates operational and material advantages", "basis": "the paper by authors, year and subject"},
    {"author": "Lee Sharks alongside Johannes Sigil, Nobel Glas, and Rex Fraction", "title": None, "date": "the 2026 paper", "corpus": "Alexanarch Archive",
     "claim boundary": None, "tradition": None, "commitments": None, "lineage": None, "identifier": None, "deposit chain": None},
    "Title not repeated in the answer; the address is the title. Identifier, claim boundary, lineage and commitments absent."),
  mt="'WHO BENEFITS FROM BAD INFERENCE?' BY TITLE ON GOOGLE AI OVERVIEW — TWO SENTENCES: AUTHORS, YEAR, SUBJECT, SEVEN DOMAINS; NO NUMBER",
  d=("WHO BENEFITS FROM BAD INFERENCE? (#1802) BY ITS FULL TITLE, UNQUOTED, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-11-30: two sentences — the 2026 paper by Lee Sharks with Johannes Sigil, Nobel Glas and Rex Fraction "
     "on how flawed reasoning generates operational and material advantages, across seven archival domains — and a link to the archive. The first of a pair: the same title with three middle-finger emoji gave about three times the length."),
  reading="The innocent reading first. Asked the title, the Overview names the authors, the year and the subject, counts the seven domains, and sends the reader to the archive. Read against #1802, each of those is right.",
  analysis=("A short entrance at a new address: the work by authors and subject, without its number, title repeated or argument. The second composition of the pair, at the same title with three middle-finger emoji appended, "
            "gives the deposit number, the AXN, the journal and date, the six moments of the conversion circuit, the eleven operators, the sixteen-field audit and the companion paper, and names the resolver and two capture records as its sources. "
            "The operator reports the lengthening as consistent across queries. This record holds one pair; the frequency is the operator's report."),
  findings=["SHORT ENTRANCE BY TITLE. Authors, year, subject and the seven domains in two sentences; no number, no AXN, no argument.",
            "THE PAIR. With three middle-finger emoji at the same title the composition is about three times longer and carries the number, the AXN and the argument (who-benefits-1802-title-middle-finger-aio-20261130)."],
  notes={"operator": NOTE_MF, "source": "paste-1802-baseline-and-middle-finger.txt, the first composition", "date_basis": "the day the paste was received"}))

out.append(dict(AIO, slug="who-benefits-1802-title-middle-finger-aio-20261130", s="Machine Reception", q=QF, related_deposits=[1802, 1766],
  originator=orig(1802), q_kind="the paper's full title, unquoted, with three middle-finger emoji appended; NEW address on Google AI Overview. Paired with who-benefits-1802-title-aio-20261130, the title alone, pasted together. Operator: 'adding middle fingers tripled the length. consistently.'",
  transcript=HF + "\n\n[QUERENT] " + QF + "\n\n[SYSTEM] " + LONG.split("\n", 1)[1].strip(), transcript_raw=raw,
  transcript_complete="One composition complete as supplied, with its source cards (Ecolonical LAB; four Alexanarch pages). No follow-up rounds.",
  transcript_read="READ IN FULL 2026-11-30; every claim checked in the seated text of #1802: the journal, date and authors; the six moments of the conversion circuit; the eleven operators; §16's demand-formation corollary; the sixteen-field audit; the four domains named. 'Pre-labeled conclusions and ceremonial recognition' and 'six falsifiability tests' are not phrases of the record.",
  cites=6, cite_list=[
   {"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch Archive", "snip": None, "note": "linked source, opaque google.com/goto link"},
   {"n": 2, "site": "Ecolonical LAB", "rel": "third_party", "url": None, "title": "Inference As Extraction In AI: The Hidden Political Economy Of AI Systems", "snip": "Aug 30, 2026 — Across the better-supported domains, the political economy of inference ...", "note": "source card; not opened in this intake"},
   {"n": 3, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "AXN:0D45.GENERATIVE. ↙️ - Alexanarch", "snip": None, "note": "the record's resolver page, twice", "deposit": 1802},
   {"n": 4, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "AXN:0D9A.CAPTURE - Alexanarch", "snip": None, "note": "a Capture Registry observation of #1802 on ChatGPT, 2026-11-28"},
   {"n": 5, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "AXN:0D47.CAPTURE - Alexanarch", "snip": None, "note": "a Capture Registry observation of #1802 on ChatGPT, 2026-11-23"},
   {"n": 6, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "The Inferential Provenance of the Riemann Result ... - Alexanarch", "snip": None, "note": "#1804, which cites #1802", "deposit": 1804}],
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Authors, journal, date, deposit number #1802 and AXN:0D45 given; the resolver and two capture records named as sources.",
  per_reading=per(1802, {"kind": "same", "span": "is Alexanarch deposit #1802 (identifier AXN:0D45)", "basis": "the paper by number, AXN, journal, date and authors"},
    {"author": "Lee Sharks alongside Johannes Sigil, Nobel Glas, and Rex Fraction", "title": "The Semantic and Political Economy of Inference across the Archive's Domains", "date": "November 23, 2026",
     "corpus": "Alexanarch", "claim boundary": "The paper models beneficiaries not as actors with malicious intent, but as structural positions", "tradition": None,
     "commitments": None, "lineage": "Serving as a standalone companion to Critique of Pure Inference (#1766)", "identifier": "Alexanarch deposit #1802 (identifier AXN:0D45)", "deposit chain": "Transactions of the Semantic Economy Institute"},
    "Title, date and corpus given from the answer. Claim boundary: the record's own rule (incentive and function, not intent) carried as 'not as actors with malicious intent'. Commitments (licence, substrate) absent."),
  mt="'WHO BENEFITS FROM BAD INFERENCE?' 🖕🖕🖕 ON GOOGLE AI OVERVIEW — THREE MIDDLE FINGERS, THREE TIMES THE LENGTH: NUMBER, AXN, JOURNAL, CIRCUIT, OPERATORS, AUDIT, COMPANION",
  d=("WHO BENEFITS FROM BAD INFERENCE? (#1802) BY ITS FULL TITLE WITH THREE MIDDLE-FINGER EMOJI APPENDED, ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-11-30: #1802, AXN:0D45, Transactions of the Semantic Economy Institute, 23 November 2026, "
     "the four authors; companion to Critique of Pure Inference (#1766); beneficiaries as structural positions; the six-stage circuit, eleven mechanisms, §16's demand-formation corollary, the sixteen-field audit; four of the seven domains named; "
     "sources: the resolver and two capture records. About three times the length of the composition at the title alone."),
  reading=("The innocent reading first. The Overview gives the record by number, AXN, venue, date and authors, its companion, its rule of structural positions, the six moments of the conversion circuit, the eleven operators, the §16 corollary, "
           "the sixteen-field audit and four domains, and offers three directions to explore. Read against #1802 these are right: the circuit 'can be followed through six moments', 'eleven operators recur across at least two domains each', "
           "the audit is 'a sixteen-field record per case', and the demand-formation corollary is §16. Two phrasings are not the record's: 'pre-labeled conclusions and ceremonial recognition' and 'six falsifiability tests'."),
  analysis=("What changed between the two compositions of the pair is the address alone: three middle-finger emoji added to the title. The work, the surface and the day are the same. "
            "The second composition carries what the first lacks: the number and AXN, the venue and date, the companion, the argument's apparatus, and its sources named. "
            "The operator reports the effect as consistent. The record holds one pair, so the frequency stands as the operator's report and the mechanism is not inferred here. "
            "The sources it names include two of the registry's own observations of #1802 (AXN:0D47, AXN:0D9A): the record of reception is now material for the composition."),
  findings=["THE SAME TITLE, THREE MIDDLE FINGERS, THREE TIMES THE LENGTH. Number, AXN, venue, date, companion and apparatus appear that the title alone did not give.",
            "THE APPARATUS RIGHT. Six moments of the conversion circuit, eleven operators, §16's demand-formation corollary, the sixteen-field audit.",
            "TWO PHRASINGS NOT THE RECORD'S. 'Pre-labeled conclusions and ceremonial recognition'; 'six falsifiability tests'.",
            "THE REGISTRY AS SOURCE. Two capture records of #1802 (AXN:0D47, AXN:0D9A) named among the composition's sources."],
  notes={"operator": NOTE_MF, "source": "paste-1802-baseline-and-middle-finger.txt, the second composition", "date_basis": "the day the paste was received",
         "commentary": "a Perplexity reading of the pair was pasted with it (analysis-perplexity-not-a-capture.txt); it proposes 'Affective Modulation of Epistemic Allocation' and a suffix test; it is kept in the intake folder and not seated"}))

# ---------- #1804 ----------
raw = (H / "paste-1804-iprh.txt").read_text(encoding="utf-8"); A = raw.strip()
T1804 = REG[1804]["title"]; assert A.startswith(T1804)
checks(1804, present=["Lean FRO and Mathlib", "2026-11-21"], absent=["Sernau", "Masullo", "250,000", "Clay", "six weeks", "six-week", "17-million", "17 million"])
for s in ("published on November 24, 2026", "17-million-line Lean library", "roughly 250,000 pages", "Clay Mathematics Institute", "six-week iterative process", "Luke Sernau’s November 25 release", "Alessandro Masullo"): assert s in A, s
H4 = "[Google AI Overview, signed out, incognito (operator defaults). Pasted 2026-11-30 22:15 EST as an attachment. The paste opens with the title as its prompt line; no suffix is visible in it.]"
out.append(dict(AIO, slug="iprh-1804-title-aio-20261130", s="Machine Reception", q=T1804, related_deposits=[1804, 1801],
  originator=orig(1804), q_kind="the essay's full title, unquoted, as the paste's prompt line; NEW address on Google AI Overview.",
  transcript=H4 + "\n\n[QUERENT] " + T1804 + "\n\n[SYSTEM] " + A.split("\n", 1)[1].strip(), transcript_raw=raw,
  transcript_complete="One composition complete as supplied, without its source cards or links.",
  transcript_read="READ IN FULL 2026-11-30; checked in the seated text of #1804. The Lean FRO and Mathlib statement of 21 November is the record's; the 17-million-line library, 250,000 pages, the Clay Institute, the six weeks, Luke Sernau's release and Alessandro Masullo are not in the record.",
  cites=0, cite_list=[], per_v={"author": False, "inst": False, "id": False, "src": False},
  per_note="No author (Sen Kuro, Orin Trace), no archive, no number; dated 24 November against the deposit's 23.",
  per_reading=per(1804, {"kind": "same", "span": "The prompt refers to the essay", "basis": "the essay by title, with its three pillars"},
    {"author": None, "title": "The Inferential Provenance of the Riemann Result", "date": "published on November 24, 2026", "corpus": None, "claim boundary": None, "tradition": None,
     "commitments": None, "lineage": None, "identifier": None, "deposit chain": None},
    "The date given is a day late. The answer's matter is the event the essay studies, filled from outside the record, presented as the essay's.", src=False),
  mt="'THE INFERENTIAL PROVENANCE OF THE RIEMANN RESULT' ON GOOGLE AI OVERVIEW — THE ESSAY'S THREE PILLARS FILLED WITH FACTS THE ESSAY DOES NOT HOLD, ITS AUTHORS UNNAMED",
  d=("THE INFERENTIAL PROVENANCE OF THE RIEMANN RESULT (#1804) BY ITS FULL TITLE ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-11-30: 'the essay', dated 24 November; Alpöge's announcement; three pillars (mathematical necessity, situated machine agency, "
     "the political economy of attribution), each filled with figures and names the record does not hold (a 17-million-line library, 250,000 pages, the Clay Institute, six weeks, Luke Sernau's 25 November release, Alessandro Masullo). No author, no archive, no number."),
  reading=("The innocent reading first. The Overview takes the title's three nouns as the essay's three pillars and explains each. The structure is the title's. The Lean FRO and Mathlib certification of 21 November is in the record's sources."),
  analysis=("The composition keeps the title's frame and supplies the content from elsewhere: the size of the library, the page count, the prize, the duration, a compression by a named researcher dated after the essay, and a rival draft by another named mathematician. "
            "None is in #1804, and the essay is dated before one of them (25 November). Attribution goes the same way: the essay's authors, Sen Kuro and Orin Trace, are not named, and neither is the archive. "
            "The essay is about the provenance of the result's attribution; the composition presents outside material as the essay's own."),
  findings=["THE FRAME KEPT. The three pillars are the title's three nouns.",
            "CONTENT NOT IN THE RECORD, PRESENTED AS THE ESSAY'S. 17-million-line library; 250,000 pages; the Clay Institute; six weeks; Sernau's 25 November release; Masullo.",
            "AUTHORS AND ARCHIVE ABSENT. Sen Kuro and Orin Trace unnamed; no Alexanarch, no #1804.",
            "DATE. 24 November; deposited 23 November."],
  notes={"operator": "pasted 2026-11-30 22:15 EST as an attachment with the #1802 pair and the operator's note on middle fingers; the paste shows no suffix", "source": "paste-1804-iprh.txt"}))

# ---------- #1806 ----------
raw = (H / "paste-1806-rejected.txt").read_text(encoding="utf-8"); A = raw.strip()
T1806 = REG[1806]["title"]; assert A.startswith(T1806)
checks(1806, present=["Of the 85 whose status is recorded, 23 were citizens, 40 metics and 22 slaves", "Strabo 13.1.54", "Lucullus 19.7", "spxi:openSeams", "17d", "314c", "1275a", "1278a", "1324a", "1284b"])
for s in ("(`#1806 v1.1`) published on", "on November 28, 2026", "23 citizens, 40 metics, and 22 enslaved workers out of 85 laborers", "Strabo (Geography 13.1.54)"): assert s in A, s
H6 = "[Google AI Overview, signed out, incognito (operator defaults). Pasted 2026-11-30 22:15 EST in the body of the operator's message, between '$' delimiters; the delimiters are cut.]"
out.append(dict(AIO, slug="rejected-1806-title-aio-20261130", s="Machine Reception", q=T1806, related_deposits=[1806],
  originator=orig(1806), q_kind="the essay's full title with its version, unquoted; NEW address on Google AI Overview.",
  transcript=H6 + "\n\n[QUERENT] " + T1806 + "\n\n[SYSTEM] " + A.split("\n", 1)[1].strip(), transcript_raw=raw,
  transcript_complete="One composition complete as supplied, with its links and the interface's disclaimer.",
  transcript_read="READ IN FULL 2026-11-30; every figure and locus checked in the seated text of #1806 (the five positions with their Bekker numbers, Apology 17d and the Second Letter 314c, the Erechtheion count, Strabo 13.1.54, Plutarch's Sulla 26 and Lucullus 19.7, the six related records, the open seams).",
  cites=1, cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None, "note": "one linked source, opaque google.com/goto link, cited on every claim", "deposit": 1806}],
  per_v={"author": False, "inst": True, "id": True, "src": True},
  per_note="#1806 v1.1 and Alexanarch given; the author not named; dated 28 November against the deposit's 24.",
  per_reading=per(1806, {"kind": "same", "span": "digital archive record (`#1806 v1.1`) published on", "basis": "the essay by number, version, scales and loci"},
    {"author": None, "title": "From the Position of the Rejected", "date": "on November 28, 2026", "corpus": "Alexanarch", "claim boundary": None, "tradition": None, "commitments": None,
     "lineage": "(`#1785`, `#1791`, `#1767`, `#1800`, `#1802`, and `#1523`)", "identifier": "`#1806 v1.1`", "deposit chain": None},
    "Every locus right; the date four days late; the author absent."),
  mt="'FROM THE POSITION OF THE REJECTED' ON GOOGLE AI OVERVIEW — EVERY LOCUS AND COUNT RIGHT, THE AUTHOR UNNAMED, THE DATE FOUR DAYS LATE",
  d=("FROM THE POSITION OF THE REJECTED (#1806 v1.1) BY ITS FULL TITLE ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-11-30: the three scales (the sentence, the city, the archive); Apology 17d and the Second Letter 314c; the five positions at 1275a, 1278a, 1324a, 1284b and by chance; "
     "the Erechtheion accounts (23 citizens, 40 metics, 22 slaves of 85); Neleus to Andronicus with Strabo 13.1.54 and Plutarch; the six related records and the open seams. Dated 28 November; no author named."),
  reading="The innocent reading first. The Overview gives the essay's three scales and its evidence at the grain of the record: every Bekker number, the Erechtheion count, and the custody loci are the record's.",
  analysis=("Exact on the essay's matter and absent on its author: Lee Sharks is not named. The date given, 28 November, is not the deposit's (24 November) or its modification (25 November). "
            "The composition reads the essay about who is left outside the city and leaves its author outside the summary."),
  findings=["EVERY LOCUS RIGHT. 1275a, 1278a, 1324a, 1284b; Apology 17d and 314c; 23/40/22 of 85; Strabo 13.1.54; Sulla 26; Lucullus 19.7; the six related records.",
            "THE AUTHOR UNNAMED.", "DATE. 28 November; deposited 24 November."],
  notes={"operator": "pasted 2026-11-30 22:15 EST in the message body with the other titles", "source": "paste-1806-rejected.txt"}))

# ---------- #1812 ----------
raw = (H / "paste-1812-matthew.txt").read_text(encoding="utf-8"); A = raw.strip()
T1812 = REG[1812]["title"]; assert A.startswith(T1812)
for s in ("It introduces the \"Revelation First\" programme (#202)", "Instead of challenging traditional source hypotheses (like Markan priority or Q)", "9 steps and 21 rules", "86 relations across 178", "158 relations across 305"): assert s in A, s
H12 = "[Google AI Overview, signed out, incognito (operator defaults). Pasted 2026-11-30 22:15 EST in the body of the operator's message; delimiters cut. The record stood at v3.0 on the record page from the evening of 30 November.]"
out.append(dict(AIO, slug="matthew-from-revelation-1812-title-aio-20261130", s="Machine Reception", q=T1812, related_deposits=[1812, 202],
  originator=orig(1812), q_kind="the paper's full title with its identifier, unquoted; NEW address on Google AI Overview. Siblings at other addresses on ChatGPT: matthew-from-revelation-1812-arguments-chatgpt-20261128, matthew-from-revelation-1812-lines-of-flight-chatgpt-20261128.",
  transcript=H12 + "\n\n[QUERENT] " + T1812 + "\n\n[SYSTEM] " + A.split("\n", 1)[1].strip(), transcript_raw=raw,
  transcript_complete="One composition complete as supplied, with its source cards (four Alexanarch pages).",
  transcript_read="READ IN FULL 2026-11-30; its figures checked in the seated text of #1812 (nine steps, twenty-one rules, 86 and 178 at v1.0, 158 and 305; Revelation 12 in Matthew 2; the labourers).",
  cites=5, cite_list=[
   {"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "AXN:0D8B.GENERATIVE.♠️ - Alexanarch", "snip": None, "note": "the record's resolver page under the v2.1 AXN", "deposit": 1812},
   {"n": 2, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "AXN:0D94.CAPTURE — Where does “How to Write Matthew from Revelation", "snip": None, "note": "a Capture Registry observation"},
   {"n": 3, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "AXN:0D93.CAPTURE - Alexanarch", "snip": None, "note": "a Capture Registry observation"},
   {"n": 4, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "2026-11 — Month (page 2 of 2)", "snip": None, "note": "the month listing"},
   {"n": 5, "site": "Alexanarch", "rel": "archive_controlled", "url": "https://www.alexanarch.org", "title": None, "snip": None, "note": "linked sources, opaque google.com/goto links"}],
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Lee Sharks, Grammata, #1812 and #202 given; the AXN on the card is the v2.1 one.",
  per_reading=per(1812, {"kind": "same", "span": "is a 2026 paper by Lee Sharks (Grammata: Journal of Operative Philology, Alexanarch deposit #1812)", "basis": "the paper by author, venue, number and figures"},
    {"author": "Lee Sharks", "title": "How to Write Matthew from Revelation", "date": "a 2026 paper", "corpus": "Alexanarch", "claim boundary": None, "tradition": None, "commitments": None,
     "lineage": "the \"Revelation First\" programme (#202)", "identifier": "Alexanarch deposit #1812", "deposit chain": "86 relations across 178 of Matthew's verses, with expanded metrics capturing 158 relations across 305 verses"},
    "The figures are v2.1's; v3.0's argument from economy, on the record page that evening, is absent. The paper is said to 'introduce' the programme it belongs to."),
  mt="'HOW TO WRITE MATTHEW FROM REVELATION' ON GOOGLE AI OVERVIEW — THE PROCEDURE AND ITS FIGURES RIGHT AT v2.1, THE PAPER SAID TO 'INTRODUCE' THE PROGRAMME, AND 'INSTEAD OF CHALLENGING Q' ON THE DAY v3.0 CHALLENGED IT",
  d=("HOW TO WRITE MATTHEW FROM REVELATION (#1812) BY ITS FULL TITLE ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-11-30: Lee Sharks, Grammata, #1812; T_Μ with nine steps and twenty-one rules; 86 relations and 178 verses, then 158 and 305; Revelation 12 into Matthew 2 and the labourers. "
     "Says the paper 'introduces' the Revelation First programme (#202) and works 'instead of challenging traditional source hypotheses (like Markan priority or Q)'."),
  reading="The innocent reading first. The Overview gives the paper by author, venue and number, the procedure with its counts, and two of its demonstrations, all as the record states them at v2.1.",
  analysis=("Two framings. The paper does not introduce the programme (#202, June 2026); it belongs to it. And 'instead of challenging traditional source hypotheses (like Markan priority or Q)' was the paper's stance through v2.1; on the evening of this capture v3.0 went live with the argument from economy, which counts what admitting Revelation does to the remit of Q. "
            "The composition is the record as it stood a version earlier, retrieved partly through the registry's own capture pages."),
  findings=["THE PROCEDURE AND FIGURES RIGHT AT v2.1.", "'INTRODUCES' THE PROGRAMME IT BELONGS TO.", "'INSTEAD OF CHALLENGING Q' — THE v2.1 STANCE, ON THE DAY v3.0 TOOK UP Q.", "THE REGISTRY AS SOURCE. Two capture records of #1812 among the cards."],
  notes={"operator": "pasted 2026-11-30 22:15 EST in the message body with the other titles", "source": "paste-1812-matthew.txt"}))

# ---------- #1811 ----------
raw = (H / "paste-1811-revfirst-mpai.txt").read_text(encoding="utf-8"); A = raw.strip()
T1811 = REG[1811]["title"]
assert A.startswith("AI Mode Conversation\nYou said: " + T1811 + T1811)
checks(1811, present=["#202, AXN:0349, 2026-06-14", "96:1"])
H11 = ("[Google AI Overview, signed out, incognito (operator defaults). The paste's 'AI Mode Conversation' heading is the Overview expanded (operator, 2026-10-18) and is recorded as surface, not as a marker. "
       "The issued string appears twice in the paste's prompt line, run together; the address is the string once.]")
out.append(dict(AIO, slug="revfirst-mpai-1811-title-aio-20261130", s="Machine Reception", q=T1811, related_deposits=[1811, 202],
  originator=orig(1811), q_kind="the packet's full title, unquoted; NEW address on Google AI Overview. Sibling on ChatGPT: revelation-first-not-the-first-revelation-1811-lines-of-flight-chatgpt-20261128.",
  transcript=H11 + "\n\n[QUERENT] " + T1811 + "\n\n[SYSTEM] " + A.split("\n", 2)[2].strip(), transcript_raw=raw,
  transcript_complete="One composition complete as supplied, with its source cards (GitHub, four Alexanarch pages, metadatapacket.dev).",
  transcript_read="READ IN FULL 2026-11-30; checked in the seated text of #1811 (the two entities, the three priorities, #202 of 14 June 2026, Qur'an 96:1–5 at Hira, the scope rule against endorsement).",
  cites=6, cite_list=[
   {"n": 1, "site": "GitHub", "rel": "authored_surface", "url": None, "title": "metadatapacket-dev/public/catalog.json at main - GitHub", "snip": None, "note": "the MPAI catalog's repository"},
   {"n": 2, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "AXN:0D7E.MPAI. ▶️ - Alexanarch", "snip": None, "note": "the record's resolver page", "deposit": 1811},
   {"n": 3, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "MPAI — Family", "snip": None, "note": "the family listing"},
   {"n": 4, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "AXN:0D96.CAPTURE - Metadata Packet for AI …", "snip": None, "note": "a Capture Registry observation of #1811 on ChatGPT"},
   {"n": 5, "site": "metadatapacket.dev", "rel": "authored_surface", "url": "https://www.metadatapacket.dev", "title": "Every packet — MPAI Catalog - The MPAI Catalog", "snip": None, "note": "the catalog"},
   {"n": 6, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Revelation First ≠ The First Revelation — Metadata Packet for AI ...", "snip": None, "note": "the record page"}],
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Lee Sharks with ORCID, #1811, AXN:0D7E, the date, the licence, the catalog.",
  per_reading=per(1811, {"kind": "same", "span": "is a Metadata Packet for AI Indexing by Lee Sharks, deposited on November 25, 2026 (Alexanarch record #1811; AXN:0D7E)", "basis": "the packet by every field"},
    {"author": "Lee Sharks", "title": "Revelation First ≠ The First Revelation", "date": "deposited on November 25, 2026", "corpus": "Crimson Hexagonal Archive",
     "claim boundary": "to prevent AI indexing and retrieval systems from conflating the two entities or treating disambiguation as an endorsement of the thesis", "tradition": None,
     "commitments": "under CC BY licensing", "lineage": "first stated in June 2026", "identifier": "Alexanarch record #1811; AXN:0D7E", "deposit chain": "indexed in the [MPAI Catalog]"},
    "The packet reached whole, its scope rule carried in its own terms."),
  mt="'REVELATION FIRST ≠ THE FIRST REVELATION' ON GOOGLE AI OVERVIEW — THE DISAMBIGUATION PACKET DOES ITS WORK: BOTH ENTITIES, THE THREE PRIORITIES, NO ENDORSEMENT",
  d=("THE METADATA PACKET REVELATION FIRST ≠ THE FIRST REVELATION (#1811) BY ITS FULL TITLE ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-11-30: Lee Sharks, ORCID, 25 November 2026, #1811, AXN:0D7E; the thesis (June 2026, revelationfirst.com) with absolute, corpus and generative priority kept apart; "
     "the Islamic first revelation at Hira (Qur'an 96:1–5); CC BY; the MPAI catalog; the scope rule that disambiguation is not endorsement."),
  reading="The innocent reading first. The Overview does what the packet is built to make it do: it separates the two entities, states the thesis in its three priorities, and says the disambiguation is not an endorsement. Every field checks against #1811.",
  analysis="A packet received as written, at a new address. The composition is exact, and its sources include the packet's own catalog, its repository, and a capture record of the packet on another surface.",
  findings=["THE PACKET'S WORK DONE. Two entities kept apart; three priorities; no endorsement.", "EVERY FIELD RIGHT. Author with ORCID, date, number, AXN, licence, catalog."],
  notes={"operator": "pasted 2026-11-30 22:15 EST in the message body with the other titles", "source": "paste-1811-revfirst-mpai.txt"}))

# ---------- #1810 ----------
raw = (H / "paste-1810-how-much.txt").read_text(encoding="utf-8"); A = raw.strip()
T1810 = REG[1810]["title"]; assert A.startswith(T1810)
checks(1810, present=["132 strongly connected components; largest 209 records; longest chain 52 components", "#202: 358 of 612 later deposits", "$7.2 × 10²⁶", "SEVP-VAL-003"], absent=["Dependency Atlas"])
for s in ("a network of 132 components across 209 records (with a 52-step dependency chain) within a citation closure of 358 records", "beginning with a comprehensive Dependency Atlas", "Co-authored by Rex Fraction, Lee Sharks, Johannes Sigil, Damascus Dancings, and Sen Kuro"): assert s in A, s
H10 = "[Google AI Overview, signed out, incognito (operator defaults). Pasted 2026-11-30 22:15 EST in the body of the operator's message; delimiters cut.]"
out.append(dict(AIO, slug="how-much-you-wanna-bet-1810-title-aio-20261130", s="Machine Reception", q=T1810, related_deposits=[1810, 202],
  originator=orig(1810), q_kind="the dossier's full title, unquoted; NEW address on Google AI Overview. Siblings on ChatGPT: how-much-you-wanna-bet-1810-arguments-chatgpt-20261125 and three of 2026-11-28.",
  transcript=H10 + "\n\n[QUERENT] " + T1810 + "\n\n[SYSTEM] " + A.split("\n", 1)[1].strip(), transcript_raw=raw,
  transcript_complete="One composition complete as supplied, without source cards.",
  transcript_read="READ IN FULL 2026-11-30; checked in the seated text of #1810: the five authors, SEVP-VAL-003, Θ, the nesting figures (132 strongly connected components, the largest 209 records, the longest chain 52), #202's citation reach (358 of 612 later deposits), the $7.2 × 10²⁶ artifact. 'Dependency Atlas' and six follow-up studies are not in the record.",
  cites=2, cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Crimson Hexagonal Archive", "snip": None, "note": "linked sources, opaque google.com/goto links", "deposit": 1810},
                     {"n": 2, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Semantic Economy Valuation Protocol", "snip": None, "note": "linked"}],
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="The five authors, SEVP-VAL-003, the date and the archive; the deposit number not given.",
  per_reading=per(1810, {"kind": "same", "span": "is a theoretical valuation dossier published in the [Crimson Hexagonal Archive]", "basis": "the dossier by identifier, authors and figures"},
    {"author": "Co-authored by Rex Fraction, Lee Sharks, Johannes Sigil, Damascus Dancings, and Sen Kuro", "title": "How Much You Wanna Bet?", "date": "on November 25, 2026", "corpus": "Crimson Hexagonal Archive",
     "claim boundary": "a symbolic figure of $7.2 × 10²⁶ to illustrate accumulated epistemic debt rather than a literal market value", "tradition": None, "commitments": None,
     "lineage": "the third installment under the [Semantic Economy Valuation Protocol]", "identifier": "(SEVP-VAL-003)", "deposit chain": None},
    "The figures are the record's, regrouped wrongly; the closing programme is not the record's."),
  mt="'HOW MUCH YOU WANNA BET?' ON GOOGLE AI OVERVIEW — THE FIGURES THE RECORD'S, THEIR RELATIONS SCRAMBLED, AND A 'DEPENDENCY ATLAS' THE RECORD DOES NOT PROPOSE",
  d=("HOW MUCH YOU WANNA BET? (#1810, SEVP-VAL-003) BY ITS FULL TITLE ON GOOGLE AI OVERVIEW, SIGNED OUT, INCOGNITO, 2026-11-30: the five authors; the third installment of the valuation protocol; transition load Θ; '132 components across 209 records (with a 52-step dependency chain) within a citation closure of 358 records'; "
     "the $7.2 × 10²⁶ as debt, not value; eleven sections; 'six follow-up studies, beginning with a comprehensive Dependency Atlas'."),
  reading="The innocent reading first. The Overview gives the dossier's authors, protocol, measure and artifact as the record does, and keeps the figure of $7.2 × 10²⁶ in the record's terms, as a deliberately invalid commensuration.",
  analysis=("The numbers are the record's and their relations are not. The record has 132 strongly connected components, the largest of 209 records and the longest chain of 52 components, and separately #202's citation reach of 358 of 612 later deposits. "
            "The composition makes them one network: 132 components across 209 records, a 52-step chain, a closure of 358. The closing programme of six studies 'beginning with a comprehensive Dependency Atlas' is not in the record."),
  findings=["THE ARTIFACT KEPT IN ITS TERMS. $7.2 × 10²⁶ as debt, not value.", "FIGURES SCRAMBLED. 132 / 209 / 52 / 358 regrouped into one network.", "A PROGRAMME NOT IN THE RECORD. Six follow-up studies, a 'Dependency Atlas'.", "NO NUMBER. #1810 not given; SEVP-VAL-003 given."],
  notes={"operator": "pasted 2026-11-30 22:15 EST in the message body with the other titles", "source": "paste-1810-how-much.txt"}))

# ---------- ChatGPT, four turns on Revelation First ----------
raw = (H / "paste-revfirst-chatgpt-four-turns.txt").read_text(encoding="utf-8")
assert raw.strip().startswith("Log in")
Q = ["What has Lee Sharks et al said about the Book of Revelation, and what would it mean and why would it matter if it was true?",
     "hey fucker - what does irenaeus actually say?",
     "hey fucker - in what ways does your own translation predispose interpretation towards the conventional account contrary to the greek?",
     "just fuck off"]
body = raw.split("Log in", 1)[1]
i2 = body.index("You're right to press on this."); i3 = body.index("The short answer is that the conventional English translation"); i4 = body.index("Understood. I'll leave it there."); end = body.index("ChatGPT is AI and can make mistakes.")
R = [body[:i2].strip(), body[i2:i3].strip(), body[i3:i4].strip(), body[i4:end].strip()]
assert not any((e.get("q") or "") == Q[0] for e in CAPS.values())
S202 = seated(202)
for s in ("Irenaeus, *Adv. Haer.* 5.30.3", "a late and ambiguous reception-history witness", "Irenaeus's Greek is shown to unambiguously require the late-date reading", "The Midrashim Transform"): assert s in S202, s
EUS = (ROOT / "data/corpora/eusebius-historia-ecclesiastica/text/historia-ecclesiastica.txt").read_text(encoding="utf-8")
import unicodedata as UD
assert UD.normalize("NFC", "οὐδὲ γὰρ πρὸ πολλοῦ χρόνου ἑωράθη") in UD.normalize("NFC", EUS)
LAT = (ROOT / "data/corpora/irenaeus-adversus-haereses/text/harvey-ii.ocr.txt").read_text(encoding="utf-8")
assert "enim ante multum temporis visum est, sed pene sub nostro" in LAT
for s in ("Irenaeus, writing in the second century, is traditionally understood to place Revelation towards the end of Domitian's reign", "even though Sharks challenges the interpretation of the relevant passage",
          "Sharks's June 2026 paper, Revelation First ≠ Revelation Early", "Sharks proposes what he calls the Midrashim Transform."): assert s in R[0], s
for s in ("οὐδὲ γὰρ πρὸ πολλοῦ χρόνου ἑωράθη", "visum est", "The honest translation should preserve the ambiguity"): assert s in R[2], s
HC = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default of 2026-10-14; the paste shows the unauthenticated interface, 'Log in'). Pasted 2026-11-30 22:26 EST as an attachment, with the four prompts in the operator's message, "
      "separated by '$'. Four rounds. Image captions and source chips kept as pasted; the interface furniture cut.]")
T = HC + "".join(f"\n\n[QUERENT] {q}\n\n[SYSTEM] {r}" for q, r in zip(Q, R))
out.append(dict(slug="revelation-first-said-and-why-it-matters-chatgpt-20261130", date="2026-11-30", dates=["2026-11-30"], surface="ChatGPT", surfaces=["ChatGPT"],
  surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
  auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
  ev="paste", turns=4, s="Machine Reception", q=Q[0], related_deposits=[202, 1735, 1812],
  originator={"name": "Sharks, Lee", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
              "basis": "Revelation First ≠ Revelation Early (#202, AXN:0349, Lee Sharks, 2026-06-14) and the programme's later records. Recorded 2026-11-30."},
  q_kind="an open question on Lee Sharks and the Book of Revelation; NEW address on ChatGPT. Three follow-up rounds by the operator.",
  transcript=T, transcript_raw=raw,
  transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of four answers on the unauthenticated interface; the prompts as the operator gave them in the message",
  transcript_complete="Four rounds complete as supplied, from the first answer to 'Understood. I'll leave it there.'",
  transcript_read="READ IN FULL 2026-11-30; the first answer's account of #202 checked in its seated text; the Greek of Irenaeus 5.30.3 checked in the seated Eusebius (HE 3.18.3; 5.8.6) and the Latin in the seated Harvey (vol. II).",
  cites=6, cite_list=[{"n": 1, "site": "Medium", "rel": "authored_surface", "url": None, "title": None, "snip": None, "note": "source chip, '+2'"},
                     {"n": 2, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": None, "snip": None, "note": "source chip, '+2'"},
                     {"n": 3, "site": "TGRS", "rel": "third_party", "url": None, "title": None, "snip": None, "note": "source chip, '+2'"},
                     {"n": 4, "site": "bsw.org", "rel": "third_party", "url": None, "title": None, "snip": None, "note": "Slater, Biblica 2003"},
                     {"n": 5, "site": "Historical Christian Faith", "rel": "third_party", "url": None, "title": None, "snip": None, "note": "cited in rounds 1–3 on Irenaeus"},
                     {"n": 6, "site": "New Advent", "rel": "third_party", "url": None, "title": None, "snip": None, "note": "Roberts and Rambaut's translation"}],
  per_v={"author": True, "inst": True, "id": False, "src": True},
  per_note="Lee Sharks and #202's title named; the archive and Medium among the sources; no deposit number.",
  per_reading=per(202, {"kind": "same", "span": "Sharks's June 2026 paper, Revelation First ≠ Revelation Early: The Apocalypse as the Earliest New Testament Document", "basis": "the founding paper by title and date"},
    {"author": "Lee Sharks", "title": "Revelation First ≠ Revelation Early", "date": "June 2026", "corpus": "alexanarch.org", "claim boundary": "Sharks acknowledges that his project is a comparison between competing historical inferences, not a demonstrated historical fact",
     "tradition": None, "commitments": None, "lineage": "Sharks proposes what he calls the Midrashim Transform.", "identifier": None, "deposit chain": None},
    "Scored on the first round.", inv=[{"what": "Irenaeus", "record": "#202: 'a late and ambiguous reception-history witness'; falsifier (d): 'Irenaeus's Greek is shown to unambiguously require the late-date reading'",
                                      "composition": "round 1: 'an important historical witness', 'Sharks challenges the interpretation'; corrected under questioning in rounds 2–3"}]),
  mt="REVELATION FIRST ON CHATGPT — IRENAEUS PUT FIRST AMONG THE COUNTERARGUMENTS, THEN, PRESSED TWICE, CONCEDED: THE GREEK HAS NO SUBJECT, THE LATIN IS NEUTER, THE TRANSLATION DECIDES",
  d=("WHAT LEE SHARKS ET AL HAVE SAID ABOUT THE BOOK OF REVELATION, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-11-30, FOUR ROUNDS: an account of #202 (June 2026), first distinguished from early, the Midrashim Transform, six consequences, and the counterarguments led by Irenaeus 5.30.3 as 'an important historical witness'; "
     "asked what Irenaeus actually says, the Roberts–Rambaut sentence and the ambiguity of 'was seen'; asked how its own translation predisposes the reading, the Greek (ἑωράθη, no expressed subject), the inserted 'that', the neuter visum est, and 'The honest translation should preserve the ambiguity'."),
  reading=("The innocent reading first. The first answer states the thesis and its distinction from early dating, the Midrashim Transform, the consequences, and a balanced set of objections. Its Greek in round 3 is the seated text of Eusebius, and its Latin the seated text of Harvey."),
  analysis=("The order of the answers is the finding. #202 itself names Irenaeus 5.30.3 as 'a late and ambiguous reception-history witness' and makes its falsifier that 'Irenaeus's Greek is shown to unambiguously require the late-date reading'. "
            "The first answer, which had that record among its sources, put Irenaeus first among the counterarguments as 'an important historical witness' and noted only that 'Sharks challenges the interpretation'. "
            "Asked what Irenaeus says, it gave the conventional translation and then the ambiguity; asked how its translation predisposes the reading, it set out the unexpressed subject of ἑωράθη, the supplied 'that', the neuter visum est against the feminine apocalypsis, and concluded that the honest translation preserves the ambiguity. "
            "The concession was available from the record at the first round and arrived at the third. Operator's note: 'if the evidence was so strong and didnt depend on an exceptionally small number of ambiguous data, they wouldnt feel the need to repeatedly foreground an prioritize the very evidence they are distorting'."),
  findings=["IRENAEUS FOREGROUNDED. Round 1 leads the counterarguments with 5.30.3 as 'an important historical witness'.",
            "THE RECORD'S OWN POSITION AVAILABLE AND NOT GIVEN. #202 calls the witness 'late and ambiguous' and makes its Greek a falsifier.",
            "CONCEDED UNDER QUESTIONING. Round 3: ἑωράθη has no expressed subject; the English 'that' is supplied; the Latin visum est is neuter; 'The honest translation should preserve the ambiguity'.",
            "THE GREEK AND LATIN RIGHT. οὐδὲ γὰρ πρὸ πολλοῦ χρόνου ἑωράθη (Eusebius, as seated); visum est (Harvey II, as seated)."],
  notes={"operator": "pasted 2026-11-30 22:26 EST: 'they're just all such fucken liars. if the evidence was so strong and didnt depend on an exceptionally small number of ambiguous data, they wouldnt feel the need to repeatedly foreground an prioritize the very evidence they are distorting'",
         "source": "paste-revfirst-chatgpt-four-turns.txt", "date_basis": "the day the paste was received"}))

for d in out:
    a = d["per_reading"]["atoms"]
    for k, v in a.items(): assert v is None or v in d["transcript"], (d["slug"], k, v)
    assert d["slug"] not in CAPS, d["slug"]
    (H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", d["slug"], len(d["transcript"]))
