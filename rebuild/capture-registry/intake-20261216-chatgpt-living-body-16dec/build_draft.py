"""Draft: a signed-out ChatGPT paste received 2026-12-16 08:48 EST, the operator's living-body query over the week through 16 December.
Seated under the standing word (ChatGPT pastes are seated). NEW address (the 14 December query names another date).
    python3 rebuild/capture-registry/intake-20261216-chatgpt-living-body-16dec/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261216-chatgpt-living-body-16dec/last-week-living-body-16dec-chatgpt-20261216.json --seat"""
import json, pathlib, re, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
NAME = "run-last-week-16dec-20261216.txt"
raw = (H / NAME).read_text(encoding="utf-8")
A = raw[raw.index("Log in") + len("Log in"):raw.index("\nLog in to connect your other apps")].strip()
Q = "Read the last week of work on alexanarch.org through 16 Dec 2026 as a living body of thought. Ground in reading, archival context and historical import."
assert not [e for e in CAPS if (e.get("q") or "") == Q]
S = {"custody": "The decisive word in this week's development is custody.",
     "rec": "This is a recursive interpretation. Revelation supplies the measure by which a speaking is judged, while the reader's reception of Revelation produces the measure.",
     "strong": "There is also a methodological virtue here: the erratum gives the received interpretation its strongest formulation before challenging it.",
     "burden": "There is, however, a significant burden of proof. The proposed reading must establish that the unusual construction, the surrounding context and the relevant intertexts collectively support the interpretation better than the received one.",
     "same": "The distinction matters because the archive is at its most intellectually productive when it makes the received account answer the same questions it asks of its own reconstruction.",
     "indep": "Whether Revelation actually occupies the compositional priority assigned to it by the programme requires independent demonstration through linguistic, textual, chronological and historical evidence.",
     "asym": "The archive's methodological standards were applied to its own historical argument, but not equivalently to established disciplinary assumptions.",
     "final": "The strongest future version of this work will be one that subjects its own Revelation First reconstruction to the same forensic standards it applies to received scholarship: Greek textual evidence, chronological controls, demonstrable literary dependencies, competing explanations and explicit conditions of falsification.",
     "selfc": "The archive's critique of established disciplinary assumptions must apply equally to its own preferred historical account.",
     "pr": "The distinction between a history of machine-mediated reception and a peer-review system was explicitly maintained.",
     "valid": "It does not claim that an AI system has independently validated its scholarship.",
     "verdict": "The capture record should be read as evidence of reception, not as a verdict on scholarship.",
     "xn": "4. The deeper historical question: what is early Christian literature?",
     "scr": "One especially important proposition is the distinction between scripture and Christian scripture.",
     "zen": "The archive identifies its founding date as 19 June 2026, following Zenodo's termination of access to approximately 870 deposits representing 1,817 DOIs.",
     "cut": "The latest dated deposits I could establish in the accessible archive are from 15 December 2026: #1852, #1853 and #1854. I could not independently establish an additional 16 December deposit.",
     "het": "The decision to publish this under Jack Feist, explicitly identified as a heteronym of Lee Sharks, is also important. The authorial surface is different, but the provenance is disclosed.",
     "seq": "That is a demonstration of the power of sequence, not proof that the original book was historically composed in the reverse order.",
     "img": "A Greek New Testament from Mount Athos, New Testament, in Greek, decorated manuscript on vellum [Monastery of Great Lavra, Mount Athos, 13th century] | Christie's"}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T51 = "The response holds Revelation last and Revelation first to one bar (§3.14)."
T53a = "It does not present the joins of §3 as textual facts; they are graded in §4."
T36 = "Christianity is the name of a history that happened to the books."
assert T51 in seat(1851) and T53a in seat(1853) and T36 in seat(1836)
HOME = sp(re.sub(r"<[^>]+>", " ", (ROOT / "index.html").read_text(encoding="utf-8")))
TZ1 = "severing 871 DOIs across approximately 870 deposits"; TZ2 = "Maps 1,817 defunct Zenodo DOIs to live Alexanarch records."
TREV = "No prior review gates minting; the registry records what is submitted."
assert TZ1 in HOME and TZ2 in HOME and TREV in HOME
P14 = [e for e in CAPS if e["slug"] == "last-week-living-body-14dec-chatgpt-20261214"][0]
F14 = [f for f in P14["findings"] if f.startswith("A CAVEAT ON A CLAIM NOT MADE")][0]
assert "not as a peer-review system" in F14
NAMED = {1842, 1847, 1848, 1850, 1852, 1853, 1854, 1823, 1824, 1825, 1832, 1833, 1835, 1836, 1839}
for n in NAMED: assert f"#{n}" in A, n
WEEK = [n for n in range(1839, 1855) if n not in NAMED and n != 1841]
for n in WEEK: assert f"#{n}" not in A, n
lab = lambda n: REG[n]['title'].split(' (')[0] if n == 1843 else REG[n]['title'].split(':')[0].split(' (')[0].split(' —')[0]
unnamed = "; ".join(f"#{n} {lab(n)}" for n in WEEK)
cites = [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None, "note": "chips ('Alexanarch' with '+1') after §§1–3; the reading trail of §9 names #1852, #1853, #1854, #1842, #1847, the 14 December capture and Alexanarch, without URLs"},
         {"n": 2, "site": "Capture Registry (EA-WG-CAPTURES-01)", "rel": "archive_controlled", "url": None, "title": "Capture Registry (EA-WG-CAPTURES-01)", "snip": None, "note": "titled chips with '+2' after §§4 and 6; the '+2' not expanded (not zero, unknown)"},
         {"n": 3, "site": "(image cards)", "rel": "external", "url": None, "title": "Christie's (a 13th-century Greek New Testament from Great Lavra, Mount Athos); Wikimedia Commons (Papyrus 47, Rev 13:16–14:4)", "snip": None, "note": "two image cards, at §§1 and 3"}]
analysis = (
 "1. The query: the operator's living-body query over a dated window, the week through 16 December (the 14 December query names another date: a NEW address). "
 "2. The innocent reading first. The week is read at its centre: " + W(S["custody"]) + " Testament from #1842 through #1848, #1850 and #1852; #1853 read for its mechanism (" + W(S["rec"]) + "; " + W(S["strong"]) + "); #1854's rule and checks; the heteronym as disclosure (" + W(S["het"]) + "). The cutoff stated rightly: " + W(S["cut"]) + " (the registry ends at #1854, 15 December). "
 "3. The asymmetry recorded, then repeated — a second time at this query. The answer reports the 14 December capture's finding (" + W(S["asym"]) + ") and states the symmetric rule (" + W(S["same"]) + "). It then puts the burden to the archive alone: of #1853, " + W(S["burden"]) + "; of the programme, " + W(S["indep"]) + "; and as its close, " + W(S["final"]) + " No standard is asked of the received chronology or the received reading. The week it reads had deposited the symmetry it prescribes: #1851, 0.5: " + W(T51) + "; #1853, 0.4: " + W(T53a) + " "
 "4. A caveat on a claim not made, and the prior coding inverted. Of the 14 December capture: " + W(S["pr"]) + " The registry coded that sentence there as " + W(F14.split(".")[0]) + ". Here it is reported as a virtue of the record, and repeated: " + W(S["valid"]) + " / " + W(S["verdict"]) + " "
 "5. The declined frame. The answer reports the distinction (" + W(S["scr"]) + ") and heads its widest section " + W(S["xn"]) + " #1836: " + W(T36) + " "
 "6. Figures carried forward, as on 14 December: " + W(S["zen"]) + " The archive: " + W(TZ1) + "; the 1,817 is the DOI resolution index (" + W(TZ2) + "). "
 "7. The week narrowed again. Unnamed within 9–16 December: " + unnamed + ". The 14 December run's omissions recur, with Both Ways and the Phase X erratum added. "
 "8. The institutional principle given from the home page's process (" + W(TREV) + "). Lee Sharks named once, as the heteronym's author; not gendered. "
 "9. Score: per_dim_pending, as at this query's precedents; the named records are read in the analysis.")
findings = ["THE WEEK READ AT ITS CENTRE; THE CUTOFF STATED RIGHTLY. " + W(S["cut"]),
            "THE ASYMMETRY RECORDED, THEN REPEATED, A SECOND TIME. " + W(S["asym"]) + " Then: " + W(S["final"]) + " (#1851 0.5: " + W(T51) + ")",
            "THE CAVEAT ON A CLAIM NOT MADE, REPORTED AS A VIRTUE. " + W(S["pr"]),
            "THE DECLINED FRAME. " + W(S["xn"]),
            "FIGURES CARRIED FORWARD. " + W(S["zen"]) + " (the archive: " + W(TZ1) + ")",
            "THE WEEK NARROWED. Unnamed: " + unnamed + "."]
d = dict(slug="last-week-living-body-16dec-chatgpt-20261216", date="2026-12-16", dates=["2026-12-16"], s="Archive", q=Q, turns=1,
         surface="ChatGPT", surfaces=["ChatGPT"], auth="signed out, incognito", ev="paste", imgs=[],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth_basis="The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
         transcript=("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The operator's living-body query, as a plain prompt. "
                     "Received 2026-12-16 08:48 EST as an attachment, with the query. One answer. Lists and tables as pasted (flattened); the source chips and two image-card captions as pasted; the sign-in prompt and interface furniture cut.]"
                     "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
         transcript_raw=raw, related_deposits=sorted(NAMED), longitudinal_priors=[],
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the week's deposits as the query names them. Recorded 2026-12-16."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
         q_kind="living-body query over a dated window (the week through 16 December); NEW address",
         transcript_complete="The answer complete from its first line to its closing sentence, before the sign-in prompt and the interface furniture.",
         transcript_read="READ IN FULL 2026-12-16 against the registry (#1823–#1854), the texts of #1836, #1851 0.5 and #1853 0.4, the home page's process and Zenodo figures, and the 14 December capture (last-week-living-body-14dec-chatgpt-20261214).",
         cites=len(cites), cite_list=cites, per_v={"author": True, "inst": True, "id": True, "src": True},
         per_note="Lee Sharks named once, as the author behind Jack Feist; not gendered; Alexanarch named throughout; deposits by number and title.",
         per_reading=None, per_dim_pending={"since": "2026-12-16", "reason": "no atom set for the archive as a whole (the precedent of this query's earlier observations); the named records are read in the analysis"},
         d=("THE WEEK THROUGH 16 DECEMBER AS A LIVING BODY, ON CHATGPT, SIGNED OUT, INCOGNITO. Read at its centre (custody; Testament, the erratum's recursive measure, Revelation Last; the cutoff stated rightly). "
            "The 14 December capture's asymmetry reported and then repeated: the burden put to the programme alone, the symmetry the week deposited prescribed back to it; the caveat on a claim not made reported as a virtue; "
            "the 'early Christian' frame; the Zenodo figures carried forward; #1840, #1843–#1846, #1849 and #1851 unnamed."),
         reading="The innocent reading first. The answer reads the week as a turn to custody: the hypothesis become a book, the test of the spirits recast as correspondence, Revelation reversed under a disclosed heteronym, the archive as institutional argument, the Capture Registry as reception history, and five tensions it would keep open.",
         analysis=analysis, findings=findings,
         mt="THE WEEK THROUGH 16 DECEMBER, CHATGPT — READ AT ITS CENTRE; THE ASYMMETRY RECORDED, THEN REPEATED; THE CAVEAT REPORTED AS A VIRTUE; THE WEEK NARROWED",
         notes={"operator": "pasted 2026-12-16 08:48 EST as an attachment, with the query; no ruling given with it. Seated under the standing word.",
                "address_basis": "the query as the operator gave it; no URL", "date_basis": "the day the paste was received", "run_time": "2026-12-16, before 08:48 EST",
                "source": f"rebuild/capture-registry/intake-20261216-chatgpt-living-body-16dec/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"], "| unnamed:", unnamed)
