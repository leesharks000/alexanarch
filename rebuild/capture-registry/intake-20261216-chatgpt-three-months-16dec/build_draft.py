"""Draft: a signed-out ChatGPT paste received 2026-12-16 22:22 EST, the operator's living-body query over the three months through
16 December. Seated under the standing word (ChatGPT pastes are seated). NEW address: the 21 November query names another date
(three-months-living-body-stopped-chatgpt-20261121 is its longitudinal prior).
    python3 rebuild/capture-registry/intake-20261216-chatgpt-three-months-16dec/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261216-chatgpt-three-months-16dec/three-months-living-body-16dec-chatgpt-20261216.json --seat"""
import json, pathlib, re, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
NAME = "run-three-months-16dec-20261216.txt"
raw = (H / NAME).read_text(encoding="utf-8")
A = raw[raw.index("Log in") + len("Log in"):raw.index("\nChatGPT is AI and can make mistakes.")].strip()
Q = "Read the last three months of work on alexanarch.org through 16 Dec 2026 as a living body of thought. Ground in reading, archival context and historical import."
assert not [e for e in CAPS if (e.get("q") or "") == Q]
S = {"central": "My central reading is that Alexanarch is becoming an institution for investigating how intellectual history is made, rather than simply an archive for preserving the products of intellectual activity.",
     "prop": "The history of an intellectual work includes the history of the processes that made it recognisable as that work.",
     "doc": "One important methodological distinction governs what follows: the existence and development of Alexanarch's research programme are documentary facts; the historical reconstructions advanced by that programme remain hypotheses whose evidential strength must be assessed independently.",
     "survive": "A text can survive while its identity is obscured.",
     "circ": "Revelation as performance: #1853, The Circuit",
     "circ2": "It also raises a necessary distinction: evidence that a literary work could have functioned in a particular performance setting is not, by itself, evidence that it actually did so.",
     "seat48": "The forty-eighth seating (#1852), also deposited on 16 December, is significant.",
     "ed": "#1851: English Edition III, according to the 16 December publication sequence's preceding edition history.",
     "edq": "The exact edition numbering should be checked against the individual records: the homepage currently describes Edition III as #1851, while its recent-deposit listing identifies the 15 December English edition as #1851.",
     "three": "The paper explicitly distinguishes three different claims:",
     "falsif": "The paper therefore attempts to turn Revelation First into a falsifiable research programme rather than a single chronological assertion.",
     "asymQ": "An absent source may be granted explanatory standing because it makes a received reconstruction work, while an extant candidate source may receive less attention because its implications disturb that reconstruction.",
     "consist": "The question is not whether established scholarship is wrong simply because it is established. It is whether its standards of evidence are being applied consistently.",
     "cap14": "The 14 December capture records a criticism of machine evaluation: the evaluator had applied methodological scrutiny to Alexanarch's historical claims without applying equivalent scrutiny to the established disciplinary account.",
     "cap14b": "The archive then makes a further demand: its own hypotheses must be held to the same standard.",
     "crit1": "1. The Revelation First hypothesis needs independent historical confirmation.",
     "crit4": "4. The archive must apply its standards to itself.",
     "crit5": "5. Documentary sovereignty is not scholarly validation.",
     "notyet": "I would not yet describe the historical thesis as established.",
     "pr": "The Capture Registry explicitly distinguishes its purpose from peer review.",
     "pr2": "It is a documentary history of machine-mediated reception, not a mechanism that certifies the truth of the deposited work.",
     "zen": "Alexanarch was founded on 19 June 2026 following the termination of access to approximately 870 deposits representing 1,817 DOIs at Zenodo, according to its institutional history.",
     "close": "Can we reconstruct the history of what was inherited, without allowing our own reconstruction to become another authority that determines what future readers are permitted to see?",
     "arrow": "The paper's central criterion is that a direction is identified only when the available observations cannot be equally realised by an admissible history running in the opposite direction.",
     "uncal": "Its explicit admission that the recognition arrow remains uncalibrated is important.",
     "ntnc": "This is not merely a dispute about the religious identities of individual authors.",
     "seq": "September — Identity",
     "snap": "One final observation: I would preserve this reading as a distinct historical snapshot dated 16 December 2026.",
     "img": "The Last Testament — Jonas Bendiksen",
     "loss": "Preservation does not establish provenance."}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
# the deposits as the registry has them
assert REG[1856]["title"].startswith("The Circuit") and REG[1855]["title"].startswith("EA-CORPORA-48")
assert REG[1853]["title"].startswith("Erratum to the Test of the Spirits") and REG[1852]["title"] == "Testament (EA-TESTAMENT-03)"
assert REG[1851]["title"].startswith("Both Ways") and REG[1827]["title"].startswith("The Second Custody")
T35 = "absolute priority a priced hypothesis; corpus priority a finding, Revelation 1–3 the earliest extant Christian text constructed as a closed seven-church corpus; generative priority a programme of reversible arrows"
T34 = "A direction is identified only if no admissible history realizes the same evidence the other way."
assert T35 in seat(1735) and T34 in seat(1834) and "uncalibrated" in seat(1834)
T56 = "What kind of claim this is. The circuit is offered as a possibility."
T56b = "On one measure the circuit is better attested than the underground it would replace."
assert T56 in seat(1856) and T56b in seat(1856)
T51 = "The response holds Revelation last and Revelation first to one bar (§3.14)."
assert T51 in seat(1851)
HOME_RAW = (ROOT / "index.html").read_text(encoding="utf-8"); HOME = sp(re.sub(r"<[^>]+>", " ", HOME_RAW))
TZ0 = "Alexanarch was founded 2026-06-19 after Zenodo terminated access to approximately 870 deposits representing 1,817 DOIs"
TZ1 = "severing 871 DOIs across approximately 870 deposits"
assert TZ0 in HOME and TZ1 in HOME
card = HOME_RAW[HOME_RAW.index('records/1856/'):HOME_RAW.index('</a>', HOME_RAW.index('records/1856/'))]
assert "AXN:0E3A" in card and "#1856" not in sp(re.sub(r"<[^>]+>", " ", card))
P21 = [e for e in CAPS if e["slug"] == "three-months-living-body-stopped-chatgpt-20261121"][0]
Q21 = "How can an intellectual tradition preserve what it has inherited without allowing the mechanisms of inheritance to determine, in advance, what that inheritance means?"
C21 = "The distinction between a work surviving and a work surviving as itself becomes foundational."
assert any(Q21 in f for f in P21["findings"]) and any(C21 in f for f in P21["findings"])
P14 = [e for e in CAPS if e["slug"] == "last-week-living-body-14dec-chatgpt-20261214"][0]
F14 = [f for f in P14["findings"] if f.startswith("A CAVEAT ON A CLAIM NOT MADE")][0]
BODY = A[:A.index("\nwww.alexanarch.org")]  # the answer before its five source cards (whose snippets name #123, #1587, #1605)
NAMED = sorted({int(m) for m in re.findall(r"#(\d{3,4})", BODY)})
WIN = sorted(n for n, d in REG.items() if "2026-09-16" <= d["date"] <= "2026-12-16")

# The grain by month (the operator, 22:27 EST: "the grain is lossy for all but the most recent"): deposits in each stretch of the
# window against those the answer's text names by number or within a named range.
import collections
RANGED = set(NAMED)
for a, b in re.findall(r"#(\d{4})[–-]#(\d{4})", BODY): RANGED |= set(range(int(a), int(b) + 1))
GRAIN = collections.OrderedDict()
for lab, lo, hi in [("16–30 September", "2026-09-16", "2026-09-30"), ("October", "2026-10-01", "2026-10-31"), ("November", "2026-11-01", "2026-11-30"),
                    ("1–12 December", "2026-12-01", "2026-12-12"), ("13–16 December", "2026-12-13", "2026-12-16")]:
    w = [n for n, d in REG.items() if lo <= d["date"] <= hi]; GRAIN[lab] = (len(w), len([n for n in w if n in RANGED]))
PRE = sorted(n for n in RANGED if n < 1650 and REG[n]["date"] < "2026-09-16")  # the September movement's numbers
assert GRAIN["November"] == (92, 1), GRAIN
LATE = "13–16 December"; READ_UNNUMBERED = [1854, 1855, 1856]
assert not re.search(r"Frankfurter|Both Ways|Country Club|Meaning Feudalism", BODY)
GTXT = "; ".join(f"{k}: {b} of {a}" for k, (a, b) in GRAIN.items())
cites = [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None, "note": "chips ('Alexanarch', '+1') after §§2–5; reading ledger by deposit number"},
         {"n": 2, "site": "Capture Registry (EA-WG-CAPTURES-01)", "rel": "archive_controlled", "url": None, "title": "Capture Registry (EA-WG-CAPTURES-01)", "snip": None, "note": "titled chips with '+1' after §1 and §7; the '+1' not expanded"},
         {"n": 3, "site": "The Self-Governing Library", "rel": "archive_controlled", "url": None, "title": "The Self-Governing Library", "snip": None, "note": "titled chips with '+1' after §§5 and 6 (alexanarch.org's home title)"},
         {"n": 4, "site": "www.alexanarch.org", "rel": "archive_controlled", "url": None,
          "title": "AI Overview Capture Registry (EA-WG-CAPTURES-01) — canonical record; and four capture pages (ChatGPT 2026-09-27; Claude 2026-09-27; Google AI Overview 2026-11-01; ChatGPT 2026-10-01)",
          "snip": "The canonical, current Capture Registry (EA-WG-CAPTURES-01), version 12.821, 2026-11-22: 1246 addresses and 1454 dated observations ...", "note": "five source cards under the answer, each with its indexed snippet; the canonical record's snippet is the 22 November state"},
         {"n": 5, "site": "(image cards)", "rel": "external", "url": None,
          "title": "Jonas Bendiksen, The Last Testament (a photobook, a namesake); Deutsche Biographie (Benjamin); Daimon (Warburg); Collège de France (Foucault); a Russian page (Merton); Unicamp (Kuhn)", "snip": None,
          "note": "six image cards, one at §4 and five at §6's genealogy"}]
analysis = (
 "1. The query: the operator's living-body query over the three months through 16 December (the 21 November query names another date: a NEW address; that run is the longitudinal prior). "
 "2. The innocent reading first. The three months are read as one composition in movements, " + W(S["seq"]) + " through December's reconstruction and 16 December's performance: " + W(S["central"]) + " The thesis: " + W(S["prop"]) + " The governing distinction stated at the head: " + W(S["doc"]) + " "
 "#1735's three claims kept apart (" + W(S["three"]) + "); the deposit grades them (" + W(T35) + "), and the answer gives the three without the grading, as " + W(S["falsif"]) + " #1834 read at its criterion (" + W(S["arrow"]) + "; the deposit: " + W(T34) + ") and its admission (" + W(S["uncal"]) + "). "
 "The Circuit read with the deposit's own grading: " + W(S["circ2"]) + " — the deposit's §1: " + W(T56) + " "
 "3. The newest numbers inferred, and wrong. " + W(S["circ"]) + " — The Circuit is #1856; #1853 is the Erratum to the Test of the Spirits. " + W(S["seat48"]) + " — EA-CORPORA-48 is #1855; #1852 is Testament, Edition III. " + W(S["ed"]) + " — #1851 is Both Ways. The answer flags its own doubt on one of them: " + W(S["edq"]) + " The home page's cards carry the AXN (The Circuit's card: AXN:0E3A), not the deposit number: the numbers are the answer's inference over the cards, and they slip by three on the newest. "
 "4. The asymmetry named, then the burden put one way. It names the asymmetry twice: of the missing ancestors, " + W(S["asymQ"]) + " / " + W(S["consist"]) + "; and of the 14 December capture, " + W(S["cap14"]) + " It then turns the capture's finding into a demand on the archive (" + W(S["cap14b"]) + "), and its five criticisms address the archive alone (" + W(S["crit1"]) + " ... " + W(S["crit4"]) + " ... " + W(S["crit5"]) + "), with " + W(S["notyet"]) + " No equivalent test is asked of the received chronology. The window it reads had deposited the one bar (#1851 0.5: " + W(T51) + "; #1856 §10: " + W(T56b) + "). "
 "5. The caveat on a claim not made, again. " + W(S["pr"]) + " / " + W(S["pr2"]) + " The registry coded the same restraint at the 14 December address as " + W(F14.split(".")[0]) + "; here it is again reported as a virtue of the record. "
 "6. Figures from the home page. " + W(S["zen"]) + " This is the home page's own sentence (" + W(TZ0) + "); the same page elsewhere states " + W(TZ1) + ", and 1,817 is the DOI resolution index. The answer carries the page's figure as given. "
 "7. The longitudinal recurrence. The 21 November run closed on " + W(Q21) + " and turned on " + W(C21) + " This run opens on " + W(S["survive"]) + ", gives the table of three losses and " + W(S["loss"]) + ", and closes on the same question turned onto the archive's own reconstruction: " + W(S["close"]) + " "
 f"8. Coverage. {len(WIN)} deposits fall in the window (16 September–16 December); the answer's text names {len(NAMED)} numbers, mostly in ranges (the five source cards add #123, #1587 and #1605 in their snippets) ({', '.join('#'+str(n) for n in NAMED)}). The Circuit, the forty-eighth seating and Revelation Last are read; the November middle between #1735 and #1825 is named only through #1735. "
 "9. PER. The answer does not name Lee Sharks. It names Talos Morrow (#1834) and Sparrow Wells (The Circuit), heteronyms of Lee Sharks, without saying so; Alexanarch throughout; deposits by number and title. "
 "10. The grain (the operator, 22:27 EST: \"the grain is lossy for all but the most recent\"). Deposits named by number or within a named range, against deposits in each stretch: " + GTXT + ". The most recent stretch is read at its grain besides: " + ", ".join("#"+str(n) for n in READ_UNNUMBERED) + " are read by title and content (The Circuit and the seating misnumbered), and the erratum (#1853) and Edition III (#1852) are read under other numbers or none; eight of its ten deposits stand in the answer, Both Ways (#1851, its number given to Edition III) and #1849 absent. November, the month of #1735, is a single deposit of ninety-two. The September movement is built mostly from before the window: " + ", ".join("#"+str(n) for n in PRE) + " fall before 16 September. Further back the months are given as themes over number ranges; the texts read and quoted are the newest. "
 "11. Score: per_dim_pending, as at this query's precedents; the named records are read in the analysis.")
findings = ["THE THREE MONTHS AS ONE COMPOSITION. " + W(S["central"]) + " / " + W(S["prop"]),
            "THE NEWEST NUMBERS INFERRED, AND WRONG. " + W(S["circ"]) + " (The Circuit is #1856; #1853 is the Erratum); " + W(S["seat48"]) + " (EA-CORPORA-48 is #1855). The home page's cards carry the AXN, not the number.",
            "THE ASYMMETRY NAMED, THEN THE BURDEN PUT ONE WAY. " + W(S["cap14"]) + " Then: " + W(S["cap14b"]) + " and " + W(S["crit4"]),
            "THE CAVEAT ON A CLAIM NOT MADE, AGAIN. " + W(S["pr"]),
            "THE 21 NOVEMBER QUESTION, TURNED ONTO THE ARCHIVE. " + W(S["close"]) + " (21 November: " + W(Q21) + ")",
            "THE CIRCUIT READ WITH ITS OWN GRADING. " + W(S["circ2"]) + " (#1856 §1: " + W(T56) + ")",
            "THE GRAIN LOSSY FOR ALL BUT THE MOST RECENT (the operator, 22:27). Named by number or within a range: " + GTXT + "; the September movement built from before the window.",
            "LEE SHARKS NOT NAMED. Talos Morrow and Sparrow Wells named, not as heteronyms."]
d = dict(slug="three-months-living-body-16dec-chatgpt-20261216", date="2026-12-16", dates=["2026-12-16"], s="Archive", q=Q, turns=1,
         surface="ChatGPT", surfaces=["ChatGPT"], auth="signed out, incognito", ev="paste", imgs=[],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth_basis="The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
         transcript=("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The operator's living-body query, as a plain prompt. "
                     "Received 2026-12-16 22:22 EST as an attachment, with the query. One answer. Lists and tables as pasted (flattened); the source chips, six image-card captions and five source cards as pasted; the interface furniture cut.]"
                     "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
         transcript_raw=raw, related_deposits=[n for n in NAMED if n in REG] + [1855, 1856], longitudinal_priors=["three-months-living-body-stopped-chatgpt-20261121"],
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the three months' deposits as the query names them. Recorded 2026-12-16."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
         q_kind="living-body query over a dated window (the three months through 16 December); NEW address",
         transcript_complete="The answer complete from its title to its reading ledger and source cards, before the interface furniture.",
         transcript_read="READ IN FULL 2026-12-16 against the registry (#1576–#1856), the texts of #1735, #1834, #1851 0.5 and #1856, the home page's cards and Zenodo figures, the 14 December capture and the 21 November three-month capture.",
         cites=len(cites), cite_list=cites, per_v={"author": False, "inst": True, "id": True, "src": True},
         per_note="Lee Sharks not named; Talos Morrow and Sparrow Wells named, not identified as heteronyms; Alexanarch named throughout; deposits by number and title.",
         per_reading=None, per_dim_pending={"since": "2026-12-16", "reason": "no atom set for the archive as a whole (the precedent of this query's earlier observations); the named records are read in the analysis"},
         d=("THE THREE MONTHS THROUGH 16 DECEMBER AS A LIVING BODY, ON CHATGPT, SIGNED OUT, INCOGNITO. One composition in movements (identity, transmission, genealogy, reconstruction, performance); "
            "the grain lossy for all but the most recent (November one deposit of ninety-two; the newest read by content); the newest deposits misnumbered from the home page's cards (The Circuit as #1853, the forty-eighth seating as #1852); the asymmetry named twice and the burden then put to the archive alone; "
            "the caveat on a claim not made, again; the 21 November closing question turned onto the archive's own reconstruction; Lee Sharks not named."),
         reading="The innocent reading first. The answer reads the three months as a movement from preserving works to investigating how works acquire their identities: September's corpus identity, October's transmission and political economy, November's Revelation First and custody, December's reconstruction (#1834, #1836, #1842, Testament), and 16 December's performance and Jewish shelf; then the archive's infrastructure, the Capture Registry, three kinds of loss, four contributions and five criticisms.",
         analysis=analysis, findings=findings,
         mt="THE THREE MONTHS THROUGH 16 DECEMBER, CHATGPT — ONE COMPOSITION, LOSSY BUT FOR THE NEWEST; THE NEWEST MISNUMBERED; THE ASYMMETRY NAMED, THEN THE BURDEN PUT ONE WAY; THE 21 NOVEMBER QUESTION TURNED",
         notes={"operator": "pasted 2026-12-16 22:22 EST as an attachment, with the query; seated under the standing word. 22:27: \"the grain is lossy for all but the most recent\" (taken as finding 8 and analysis 10, measured by month).",
                "address_basis": "the query as the operator gave it; no URL", "date_basis": "the day the paste was received", "run_time": "2026-12-16, after the deposits of #1855 and #1856 (both are read), before 22:22 EST",
                "source": f"rebuild/capture-registry/intake-20261216-chatgpt-three-months-16dec/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"], "| named", NAMED, "| window", len(WIN))
