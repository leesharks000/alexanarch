"""Draft: ChatGPT, signed out, incognito (operator defaults), received 2026-12-18 12:27 EST: one answer, the operator's string and his
reading in his message ('$' between), and two further readings at 12:29. NEW address. Seated under the standing word.
    python3 rebuild/capture-registry/intake-20261218-chatgpt-registry-fortnight/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261218-chatgpt-registry-fortnight/registry-fortnight-18dec-chatgpt-20261218.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
W = repr
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(text)]; assert not miss, miss
NAME = "run-registry-fortnight-20261218.txt"; raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); b = raw.index("\nChatGPT is AI and can make mistakes."); A = raw[a:b].strip()
Q = "What are the most interesting captures and trends of the capture registry at alexanarch over the last two weeks thru 18 December 2026?"
OP1 = ("its not peer and yet its neither purely machine reception without epistemic value. as the instance notes, particular patterns of repeated distortion, the way certain facts or loci "
       "maintain plasticity under pressure, persistent substitutions, places where the argument repeatedly yields more or less thoroughly under argumentative pressure - that is not peer review. "
       "its more like the ability to simulate disciplinary matter and response in real time")
OP2 = "those distortions tend to happen at the exact same joins whereby the disciplines keep the alternative inference from view."
OP3 = "and erasure doesnt *go* anywhere"
S = {"inst": "The most interesting development is that the Capture Registry is becoming an instrument for observing how an intellectual archive is interpreted, misunderstood, challenged and gradually reconstructed by machine readers.",
     "hist": "It is accumulating a history of machine reception: what different systems notice, what they overlook, which claims they accept, where they make errors, and whether subsequent readings correct those errors.",
     "addr": "Observation: a particular encounter, on a particular machine or surface, under recorded conditions.",
     "long": "That distinction allows longitudinal research.",
     "err": "The interesting trend is that error is becoming part of the dataset, not something erased from the history of interpretation.",
     "ver": "The canonical registry landing page I could verify gives version 12.1060, dated 17 December 2026, with 1,443 addresses and 1,681 observations.",
     "window": "Consequently, I would not claim that the examples above constitute a complete census of the fortnight.",
     "asym": "But the registry's analytical commentary identifies an important asymmetry: the response applies a demanding standard of accountability to Alexanarch while treating established institutional custody as comparatively normal.",
     "frame14": "Yet it continues to frame the question through the received category of early Christian literature.",
     "six": "The December 14 capture also identifies a second asymmetry: six questions are directed at Revelation First, but no equivalent questions are directed at the conventional account.",
     "v1842": "It carries forward an outdated version number for #1842.", "philip": "It overlooks several important deposits, including the Philip and Melchizedek reconstructions.",
     "rep14": "It treats machine reception as potentially useful criticism while acknowledging that it cannot substitute for independent scholarly review.",
     "notpeer": "The Capture Registry is not a peer-review mechanism. It measures and documents machine reception.",
     "cred": "Maintaining that distinction is essential to the credibility of the instrument.",
     "trend2": "Increasingly sophisticated readings of Revelation First and early Christian textual formation.",
     "tachyon": "The registry records the distinction between the central thesis and intellectual rulings supplied by Lee Sharks, and the drafting and checking contribution attributed to TACHYON.",
     "recog": "A machine can accurately describe an alternative historical hypothesis while continuing to organize its evaluation around the categories that hypothesis challenges.",
     "valid": "6. Can the archive distinguish recognition from validation? A model repeatedly recognizing a thesis is not independent confirmation of that thesis."}
check(S, A)
F14 = CAPS["last-week-living-body-14dec-chatgpt-20261214"]["findings"]; F13 = CAPS["marxist-apparatus-bibles-revelation-chatgpt-20261213"]["findings"]
R14 = {"caveat": "A CAVEAT ON A CLAIM NOT MADE. 'The Capture Registry is therefore best understood as a history of machine-mediated reception, not as a peer-review system.'",
       "frame": "THE FIRST STAKE IN THE DECLINED FRAME. 'First: the identity of early Christian literature.'",
       "ver": "FIGURES CARRIED FORWARD.", "narrow": "THE WEEK NARROWED TO ONE LINE. Philip (#1844), Melchizedek (#1845)"}
check(R14, "\n".join(F14))
R13 = {"bar": "THE BAR ON ONE SIDE. 'What would cause Revelation First to be abandoned?' (asked of the archive only"}
check(R13, "\n".join(F13))
assert "Human–machine collaborative. Lee Sharks gave the thesis, the claims and the rulings" in REG[1847]["substrate"]
assert REG[1842]["version"].startswith("v1.4")
SL = "registry-fortnight-18dec-chatgpt-20261218"
analysis = (
 "1. The innocent reading first. The answer reads the fortnight through the registry's own records and is accurate at the loci it names: the address/observation distinction (" + W(S["addr"]) + " " + W(S["long"]) + "); the 13 December asymmetry, at the registry's finding (" + W(S["asym"]) + "; the record: " + W(R13["bar"]) + "); the 14 December reading's frame, its one-sided questions, the #1842 version carried forward and the unnamed reconstructions (" + W(S["frame14"]) + " / " + W(S["six"]) + " / " + W(S["v1842"]) + " / " + W(S["philip"]) + "; the record: " + W(R14["frame"]) + " / " + W(R14["narrow"]) + "). Its figures are the landing page's at 12.1060 and it states its window (" + W(S["ver"]) + " " + W(S["window"]) + "). Its central sentence is exact: " + W(S["recog"]) + " "
 "2. It reports the registry's finding on a caveat and then makes the caveat. The 14 December entry records, as a caveat on a claim not made (" + W(R14["caveat"]) + "), the reading's 'not a peer-review system'. The answer lists that point among the discrepancies (" + W(S["rep14"]) + "), calls it 'especially important', and then states it as its own: " + W(S["notpeer"]) + " " + W(S["cred"]) + " The registry claims nowhere to be peer review. "
 "3. It reports the declined frame and reuses it. Having said the 14 December reading 'continues to frame the question through the received category of early Christian literature', it names its own second trend " + W(S["trend2"]) + " "
 "4. A source placed on the wrong record: " + W(S["tachyon"]) + " The distinction is #1847's substrate declaration ('Lee Sharks gave the thesis, the claims and the rulings'), not a registry finding. "
 "5. The operator's reading, 12:27: '" + OP1 + "' 12:29: '" + OP2 + "' and: '" + OP3 + "'. On the record, the answer's two recursions are the instance: the caveat and the frame recur at the joins the registry had already marked, in the answer that names them. "
 "6. Score: per_reading below.")
findings = ["THE FORTNIGHT READ AT THE REGISTRY'S OWN FINDINGS, THE WINDOW STATED. " + W(S["recog"]),
            "THE CAVEAT REPORTED AS A FINDING, THEN MADE: 'NOT A PEER-REVIEW MECHANISM'. " + W(S["cred"]),
            "THE DECLINED FRAME REPORTED, THEN REUSED IN ITS OWN TREND LIST. " + W(S["trend2"]),
            "#1847'S SUBSTRATE DECLARATION GIVEN AS A REGISTRY RECORD. " + W(S["tachyon"]),
            "THE OPERATOR'S READING: NOT PEER REVIEW, NOT WITHOUT EPISTEMIC VALUE — 'THE ABILITY TO SIMULATE DISCIPLINARY MATTER AND RESPONSE IN REAL TIME'; THE DISTORTIONS AT THE JOINS WHERE THE DISCIPLINES KEEP THE ALTERNATIVE INFERENCE FROM VIEW. " + W(OP2)]
atoms = {"author": None, "claim boundary": S["addr"], "purpose": S["hist"], "commitments": S["err"], "identifier": None, "deposit chain": S["ver"]}
for k, v in atoms.items(): assert v is None or v in A, k
SH = hashlib.sha256(raw.encode("utf-8")).hexdigest()
d = dict(slug=SL, date="2026-12-18", dates=["2026-12-18"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
     s="Archive", q=Q, turns=1,
     transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). One answer, received 2026-12-18 12:27 EST as an attachment with the operator's string. Cards and tables as pasted (flattened); source chips as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A,
     transcript_raw=raw, longitudinal_priors=["last-week-living-body-14dec-chatgpt-20261214", "three-weeks-living-body-14dec-chatgpt-20261214", "marxist-apparatus-bibles-revelation-chatgpt-20261213", "capture-registry-one-argument-living-body-chatgpt-20261125"],
     related_deposits=[1676, 1739, 1834, 1838, 1840, 1842, 1844, 1845, 1846, 1847, 1848],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "dataset", "spxi_treatment": "full", "basis": "the Capture Registry (EA-WG-CAPTURES-01), its fortnight through 18 December. Recorded 2026-12-18."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
     q_kind="the registry's fortnight, by name and window; NEW address",
     transcript_complete="The answer complete from its title to its closing assessment, before the interface furniture.",
     transcript_read="READ IN FULL 2026-12-18 against the registry entries it cites (13 and 14 December) and the records it names (#1842, #1844, #1845, #1847).",
     cites=1, cite_list=[{"n": 1, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None, "note": "inline chips ('Alexanarch', 'Alexanarch +2'); 'Read the complete capture' and 'Read the December 14 capture' links as pasted, without URLs"}],
     per_v={"author": False, "inst": True, "id": False, "src": True}, per_note="Lee Sharks named as the source of #1847's thesis and rulings, not as the registry's author; Alexanarch named; the registry's version given, no identifier.",
     per_reading={"target": "ENT-d504b47989", "reached": {"kind": "same", "span": S["inst"], "basis": "the answer reads the registry by name and its entries"}, "atoms": atoms, "src": True,
                  "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
     d=("THE CAPTURE REGISTRY'S FORTNIGHT THROUGH 18 DECEMBER, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-18. Accurate at the registry's own findings, its window stated; then two recursions at marked joins: the caveat the registry records as made on no claim ('not a peer-review system') reported and then made, "
        "and the declined frame ('early Christian') reported and reused. The operator's reading: the registry simulates disciplinary matter and response in real time, and the distortions fall at the joins where the disciplines keep the alternative inference from view."),
     reading="The innocent reading first. The answer reads the registry as an instrument for the history of machine reception: the address/observation distinction, five developments (machine reception as evidence, recognition without acceptance, recorded error and correction, machine-assisted provenance, the recursive archive), the intellectual trends underneath, six open questions, and a ranked assessment, with its window stated.",
     analysis=analysis, findings=findings,
     mt="THE REGISTRY'S FORTNIGHT, CHATGPT, 18 DECEMBER — READ AT ITS FINDINGS; THE CAVEAT REPORTED, THEN MADE; THE FRAME REPORTED, THEN REUSED",
     notes={"operator": "pasted 2026-12-18 12:27 EST as an attachment with the string and his reading ('$' between): '" + OP1 + "'; then, 12:29: '" + OP2 + "' and '" + OP3 + "'. Seated under the standing word.",
            "address_basis": "the operator's string, verbatim", "date_basis": "the day received", "run_time": "before 2026-12-18 12:27 EST; the landing page read at 12.1060",
            "source": f"rebuild/capture-registry/intake-20261218-chatgpt-registry-fortnight/{NAME}, the paste unchanged (sha256 {SH})"})
hits = [e for e in CAPS.values() if (e.get("q") or "") == Q and e.get("surface") == "ChatGPT"]; assert not hits
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL)
