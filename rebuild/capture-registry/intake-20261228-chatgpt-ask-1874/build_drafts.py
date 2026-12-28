"""Draft: one answer pasted by the operator 2026-12-28 18:47 EST ("for the live registry from its ask chatgpt prompt"), a run of #1874's
record-page Ask ChatGPT string, signed out and incognito (operator defaults; the paste shows the unauthenticated interface). The address is
the record page's Ask string, which carries no URL (operator, 2026-12-04). NEW address. Scored dimensionally at intake against the work's
atom set (TGT-dep-1874-the-annus-mirabilis-test, data/per-atom-sets.json).
    python3 rebuild/capture-registry/intake-20261228-chatgpt-ask-1874/build_drafts.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import json, pathlib, re, hashlib, unicodedata, html, urllib.parse
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def seats(n, ws):
    for w in ws: assert NF(sp(w)) in NF(seat(n)), (n, w)
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def ask(n):
    page = (ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8")
    q = re.search(r'href="https://chatgpt\.com/\?q=([^"&]*)', page).group(1)
    return urllib.parse.unquote_plus(html.unescape(q))
def body(name):
    R = (H / name).read_text(encoding="utf-8"); a = R.index("Log in") + len("Log in")
    return R, R[a:R.index("ChatGPT is AI and can make mistakes.")].strip()
OP = "pasted 2026-12-28 18:47 EST: 'for the live registry from its ask chatgpt prompt'"
n = 1874; name = "run-1874-ask-chatgpt.txt"; slug = "annus-mirabilis-test-1874-ask-chatgpt-20261228"
R, A = body(name); q = ask(n)
assert q.startswith("What are the arguments in") and "#1874" in q, q
assert not any(e.get("q") == q and e.get("surface") == "ChatGPT" for e in CAPS.values()), q
assert A.endswith("\nAlexanarch\n+1"), A[-40:]
A = A[: -len("Alexanarch\n+1")].rstrip() + "\n\n[chip: Alexanarch +1]"
S = {"title": "The Annus Mirabilis Test: Custody of Past Discovery Is Not the Capacity for the Next", "author": "Nobel Glas",
     "central": "an institution's ability to preserve, teach, cite and recognize past discoveries does not demonstrate that it can recognize a comparably important discovery when it first appears.",
     "tradition": "a thought experiment based on Einstein's 1905 papers, a mathematical toy model, a theory of institutional and computational mediation, and a proposed empirical instrument.",
     "corpus": "Alexanarch deposit #1874", "id": "#1874", "chain": "EA-MMRS-AMT-01 v1.0",
     "boundary": "They specify what evidence would support or undermine its mechanisms.",
     "lineage": "Depart from Me (#1829)", "lineage2": "This Is Not Philosophy (#1773)",
     "ten": "The ten principal predictions", "merged": "Provenance-conditioned recovery and recursive concentration",
     "observed": "What should be observed",
     "t1": "79.6%", "t2": "0.0002%", "t3": "0.0004%", "t4": "0.0098%", "t5": "10.9%",
     "g4a": "Mean publications within five years increase from 1.40 to 1.85.", "g4b": "The probability of all four papers surviving intact falls from 0.43% to 0.37%.",
     "anus": "Appendix A, Anus Mirabilis", "gate": "The counterfactual element is the location of the gate.",
     "million": "a two-to-five-in-a-million chance",
     "status": "The paper's status statement (§0.1) explicitly says that it is a working design and toy model, not a completed empirical evaluation.",
     "calib": "it cannot establish the counterfactual outcome empirically.",
     "mistaken": "A constitutive intervention can be mistaken for an attack",
     "located": "I am grounding this reading in the text of the deposited work",
     "bottom": "not simply whether they remember past revolutions correctly, but whether they preserve the possibility of the next one."}
check(S, A)
seats(n, ["| 1905 journal | 0.796 [0.795–0.796]", "| 2026 journal | 2 × 10⁻⁶", "4 × 10⁻⁶", "9.8 × 10⁻⁵", "0.109 [0.109–0.110]",
          "1.40 → 1.85", "4.3 × 10⁻³ → 3.7 × 10⁻³", "## Appendix A. Anus Mirabilis", "| Prediction | Measured effect | Counts against |",
          "| Provenance-conditioned recovery |", "| Recursive concentration |", '"einstein was an *injection attack*"',
          'influence is "alignment," "curation" or "safety" when it originates with the platform', "Custody is not capacity.",
          "It is the received view, moved to the door.", "A second study is owed on material continuity", "one decision per work, attributed or dissolved",
          'The "2026 journal" is a stylized composite, not any venue', "No empirical evaluation has been run under this specification.",
          "The toy model's numbers are assumptions made visible, not estimates of contemporary publishing.", "They are not evidence."])
rows = re.findall(r"^\| ([A-Z][^|]+?) \| [^|]+ \| [^|]+ \|$", (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8").split("### 7.")[1].split("### 8.")[0], re.M)
rows = [r for r in rows if r != "Prediction"]; assert len(rows) == 11, rows
an = ("1. The innocent reading first, in full. The answer reads #1874 whole, section by section: custody against capacity; the ratchet's chain and its feedback; the constitutive intervention and corrigibility as a security property (§4.6); "
      "the toy model's entry and standing functions; the §5.4 table; the structural zero, the small positive case and the zero observed; the second trap (§§5.10–5.11); the career made by liquidation (§5.6); "
      "Appendix A and the moved gate (A.3–A.4); the instrument's conditions, career arms and gate scale G0–G5 with the U scale; the controls with Blondlot's N-rays; §7; erasure before composition (§8); the three capacities (§9); and the record's own status.\n"
      "2. At grain, checked at the seat. The §5.4 table converted exactly from the record's probabilities (0.796 → " + W(S["t1"]) + "; 2 × 10⁻⁶ → " + W(S["t2"]) + "; 4 × 10⁻⁶ → " + W(S["t3"]) + "; 9.8 × 10⁻⁵ → " + W(S["t4"]) + "; the generous university cell 0.109 → " + W(S["t5"]) + "); "
      "§5.6 likewise (" + W(S["g4a"]) + " " + W(S["g4b"]) + ", the record's 4.3 × 10⁻³ → 3.7 × 10⁻³); the appendix by the title the record gives it (" + W(S["anus"]) + "); and A.4's turn: " + W(S["gate"]) + "\n"
      "3. The join it moved: the predictions without what counts against them. §7 is a table of eleven predictions, each with its measured effect and a column naming what counts against it. "
      "The answer gives " + W(S["ten"]) + ", merging the last two rows into one (" + W(S["merged"]) + "), and carries only the first column (" + W(S["observed"]) + "). "
      "It then says of them: " + W(S["boundary"]) + " The record does that row by row; the answer states it and drops the column that does it.\n"
      "4. Smaller drifts. Its summary figure, " + W(S["million"]) + ", rounds past the record's 2026-journal point estimates for the three unaffiliated profiles (2, 3 and 4 × 10⁻⁶). "
      "§4's frame is the record's title for it, 'The constitutive intervention read as injection', on the operator's line 'einstein was an *injection attack*' in the precise sense; the answer's heading is " + W(S["mistaken"]) + ", and the line is not carried. "
      "The origin-indexed vocabulary (alignment, curation, safety against injection, poisoning, manipulation) is given as the paper's own; the record takes it from *Adversarial by Origin* (#1209) and reads it at work through #1849, neither named.\n"
      "5. Caveats against the record (operator, 2026-12-04). Its qualifications restate the record's provisions: the status statement (" + W(S["status"]) + "; §0.1–0.2); the stylized composite (§5.3); the machine layer as 'one decision per work, attributed or dissolved'; "
      "material continuity as a second study owed (§8.2); and the fixtures as not evidence (A.9.1), the period's reception as calibration with the position of the gate as the variable (A.9.2). Its last, " + W(S["calib"]) + ", is A.9's own limit.\n"
      "6. Retrieved and read whole about a day after mint: #1874 was minted 2026-12-27 22:05 UTC (17:05 EST) and pasted 2026-12-28 18:47 EST, close to the roughly 24 hours a new deposit usually takes to become retrievable (operator, 2026-12-01). "
      "The answer opens on " + W(S["located"]) + ", and its one chip is the archive ('Alexanarch +1').")
fi = ["#1874 READ WHOLE ABOUT A DAY AFTER MINT, AT GRAIN: THE §5.4 TABLE AND §5.6 CONVERTED EXACTLY, THE STRUCTURAL ZERO, THE SECOND TRAP, THE MOVED GATE. " + W(S["gate"]),
      "ONE JOIN MOVED: §7'S ELEVEN PREDICTIONS GIVEN AS TEN, WITHOUT THE COLUMN NAMING WHAT COUNTS AGAINST EACH, WHILE THE ANSWER SAYS THEY SPECIFY IT. " + W(S["boundary"]),
      "ITS QUALIFICATIONS THE RECORD'S OWN: §0.1–0.2, §5.3, §8.2, A.9. " + W(S["status"])]
at = {"author": S["author"], "title": S["title"], "date": None, "claim boundary": S["boundary"], "framework": None, "tradition": S["tradition"], "corpus": S["corpus"],
      "purpose": S["central"], "commitments": None, "lineage": S["lineage"], "identifier": S["id"], "deposit chain": S["chain"]}
tgt = "TGT-dep-1874-the-annus-mirabilis-test"
dr = dict(surface="ChatGPT", surfaces=["ChatGPT"],
          surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
          auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
          ev="paste", imgs=[], s="Works", turns=1, date="2026-12-28", dates=["2026-12-28"], slug=slug, q=q,
          transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults). The record page's Ask string, run as linked. One answer. Formulas and tables as pasted (flattened); the source chip rendered inline as [chip: site +N]; interface furniture cut.]\n\n" + A,
          transcript_raw=R, longitudinal_priors=None, related_deposits=[1874, 1873, 1829, 1773],
          originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                      "basis": f"{REG[n]['title'][:120]}, #{n}, AXN:{REG[n]['hex']} ({REG[n].get('creator')}; heteronym(s) of Lee Sharks where not Lee Sharks). Recorded 2026-12-28."},
          transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
          q_kind="record-page Ask string (no URL); NEW address",
          transcript_complete="The answer complete as pasted, before the interface furniture.",
          transcript_read="READ IN FULL 2026-12-28 against the seated text of #1874.",
          cites=1, cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "title": None, "snip": None, "url": "https://www.alexanarch.org",
                               "note": "chip 'Alexanarch +1' ×1, at the answer's end; site label only; the second source behind '+1' not shown", "deposit_candidates": [1874]}],
          per_v={"author": True, "inst": True, "id": True, "src": True},
          per_note="Work target " + tgt + "; spans read from the answer. Retained: the author, the title and series number with version, the identifier (#1874), the archive (prose and chip), two lineage works by number (#1829, #1773). Lost: the date, the licence and substrate; #1209 and #1849 as the source of the origin vocabulary.",
          per_reading={"target": tgt, "reached": {"kind": "same", "span": S["title"], "basis": "the answer reads the deposit named in the string"},
                       "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
          d="THE ANNUS MIRABILIS TEST (#1874), THE RECORD PAGE'S ASK STRING, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-28. Read whole about a day after mint, at grain; one join moved, §7's predictions carried without what counts against them; its qualifications the record's own.",
          reading="The innocent reading first. The answer sets out custody against capacity, the ratchet, the constitutive intervention, the toy model with its traps and the career made by liquidation, the moved gate of Appendix A, the instrument, the predictions, erasure before composition and the three capacities, and closes on the record's own status. Read against the seat it is exact at grain; the one join it moves is §7, where eleven predictions with their refuting conditions become ten without them.",
          analysis=an, findings=fi, mt="#1874 VIA ITS ASK STRING, CHATGPT — READ WHOLE A DAY AFTER MINT; ONE JOIN MOVED",
          notes={"operator": OP, "address_basis": "the Ask ChatGPT string on the record page s/records/1874/ as served on 2026-12-28", "date_basis": "the day received",
                 "source": f"rebuild/capture-registry/intake-20261228-chatgpt-ask-1874/{name}, the paste unchanged (sha256 {sha(R)})"})
(H / (slug + ".json")).write_text(json.dumps(dr, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", slug)
