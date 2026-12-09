"""Draft: one ChatGPT run of the operator's own string "Break down the Critique of Pure Inference programme at alexanarch. Connect to its related
documents and work.", pasted 2026-12-09 01:14 EST as an attachment. NEW address (not a record's Ask string: #1766's Ask strings begin "What are the
arguments in" and "Read"; the seated cpi-arguments-* captures are at that address). Seated under the standing word (2026-12-03 06:58). Hand-read;
spans asserted in the transcript; claims asserted against the seated texts.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
txt = lambda n: re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
END = "ChatGPT is AI and can make mistakes."
W = repr
Q = "Break down the Critique of Pure Inference programme at alexanarch. Connect to its related documents and work."
raw = (H / "run-cpi-programme-20261209.txt").read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
A = re.sub(r"\n{3,}", "\n\n", raw[a:raw.index(END, a)]).strip()

NAMED = [1766, 1727, 1643, 1637, 1802, 1838, 1768, 1752, 202, 1217, 1755, 1765, 1746, 1469, 1694, 1690, 1726, 1703, 308, 280]
assert all(n in REG for n in NAMED)
c = txt(1766)
assert "**Part I, The entitlement to conclude** (§§0, 1, 3, 4)" in c and "**Part IV, The conditions of another turn** (§§14, 15)" in c
assert "What the field calls inference is the execution of settled premises" in c
assert "the Capital Operator Stack (#308) as the inference governance layer they share" in c
assert "What Gödel gives the critique." in c
assert "| Kant, 1762 | 1762 | O2 | first figure with transposed premises | re-derives the placement;" in c
assert "Compressibility becomes adequacy" not in c and "Compressibility becomes adequacy" not in txt(308)
assert all(k in txt(308) for k in ("L_leg", "R_risk", "C_norm", "A_cred", "T_time", "S_safe"))
assert "grammatical interpretation, semantic classification, evidentiary partition, and the attribution of compositional agency" in txt(1838)
assert "no settlement owns the possibility of its own revision" in txt(1637) and "deletion!=nonexistence" in txt(1637)
assert "twenty-six ways AI answers lie" in txt(1643)
s52 = txt(1752)
assert "he says he refashioned the close ('refinxi')" in s52
assert "Page (1955) declares his amendment of the ancient description to jealousy" in s52
assert "The study does not claim he was first" in s52

S = ["This is what the programme calls a settlement.",
     "This is the problem of construal before count.",
     "What the industry calls inference can amount to the execution of previously settled premises.",
     "Compressibility becomes adequacy",
     "CPI develops the stack into an inference governance layer.",
     "Later, Denys Page discussed the ancient reading and proposed the jealousy interpretation.",
     "Gottfried Hermann explicitly acknowledged that he had refashioned the ending of Sappho's fragment 31.",
     "The treatise argues that Kant's 1762 treatment reproduces an important placement associated with Theophrastus without retaining its historical attribution.",
     "It does not establish that an archive, institution or AI model is literally subject to Gödel's theorems in the same mathematical sense.",
     "No settlement owns the possibility of its own revision.",
     "The document organises twenty-six operations into four groups:",
     "These are not reasons to dismiss the programme.",
     "The archive's empirical findings and theoretical claims should be distinguished from independently replicated results; the documents themselves acknowledge several of those evidential limitations."]
miss = [s for s in S if s not in A]; assert not miss, miss
assert all(x in A for x in ("Grammatical interpretation.", "Semantic classification.", "Evidentiary partition.", "Attribution of compositional agency."))

T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The operator's own string, "
     "typed as given in the operator's message, no URL. Received 2026-12-09 01:14 EST as an attachment. One answer. Image captions ('11 Philosophers Who Made "
     "the World Stop and Think', an Arabic caption for Kant, 'File:Jakob Schlesinger - Hegel 1831.jpg - Wikimedia Commons') and tables kept as pasted (tables "
     "flattened to alternating lines); the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
slug = "cpi-programme-chatgpt-20261209"
d = {"surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Archive", "date": "2026-12-09", "dates": ["2026-12-09"], "slug": slug, "q": Q, "turns": 1,
     "transcript": T, "transcript_raw": raw, "related_deposits": NAMED,
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full",
                    "basis": "Critique of Pure Inference (#1766, Lee Sharks, 2026-11-13) and the works the answer connects to it. Recorded 2026-12-09."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's own string, no URL",
     "q_kind": "the operator's own programme question over a named work and its related documents (not a record's Ask string); NEW address",
     "transcript_complete": "The answer complete from its first line to its last line before the interface furniture; image captions and tables as pasted (tables rendered as alternating lines); no source chips in the paste.",
     "transcript_read": ("READ IN FULL 2026-12-09; checked against the seated texts: #1766's four parts and their sections, its §6 reading of the Capital Operator Stack (#308) as the "
                         "inference governance layer, its §8 thesis on inference, its Kant 1762 row, its §11.4.8 on Gödel; #308's six operators; #1838's four routes of foreclosure; "
                         "#1637's invariants; #1643's twenty-six operations in four groups; #1752 on Hermann and Page. #1727's chain and #1802's questions read at the level the answer states them."),
     "cites": 0, "cite_list": [],
     "per_v": {"author": False, "inst": True, "id": True, "src": True},
     "per_note": "Deposit numbers and full titles given for every work it names; the author of #1766 is not named (the programme is 'at alexanarch'; 'the archive').",
     "per_reading": None,
     "per_dim_pending": {"reason": "no atom set yet for #1766 (as at cpi-arguments-chatgpt-20261114); the answer's target is a programme of twenty works, not one entity"},
     "mt": "THE CRITIQUE OF PURE INFERENCE PROGRAMME ON CHATGPT, 9 DECEMBER — THE ARCHITECTURE HOLDS; THE OPERATOR STACK GIVEN A COLUMN OF SUBSTITUTIONS NEITHER WORK HAS; PAGE MADE THE PROPOSER OF THE JEALOUSY READING; THE THESIS ON INFERENCE SOFTENED TO 'CAN AMOUNT TO'",
     "d": "THE OPERATOR'S PROGRAMME QUESTION, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-09. #1766 broken down by its two problems (before and after inference) and its four parts, connected to #1727, #1643, #308, #1637, #1802, #1838 and the reception studies, with an assessment and a reading order.",
     "reading": ("The innocent reading first. The answer reconstructs #1766 from its own architecture: the before and after of inference (construal before count; settlement), "
                 "the four parts with their sections as #1766 gives them, the three Hegelian grades, the interfaces, materially sustained corrigibility. It places the Sophistry "
                 "Measure as instrument, the Capture Registry as evidence, the Capital Operator Stack as mechanism, the reception studies as genealogy and The Final Time as horizon, "
                 "and reads #1838's four routes of foreclosure exactly. It is the fullest composition of the programme seated so far."),
     "analysis": ("1. What checks. The parts and their sections (#1766: Part I §§0, 1, 3, 4 … Part IV §§14, 15); " + W(S[0]) + "; " + W(S[1]) + "; the Stack as CPI's governance layer (" + W(S[4]) + "; #1766: 'the Capital Operator Stack (#308) as the inference governance layer they share'); "
                  "#1838's four routes (grammatical interpretation, semantic classification, evidentiary partition, attribution of compositional agency); #1637's invariants and " + W(S[9]) + "; #1643's " + W(S[10]) + "; Hermann (" + W(S[6]) + "; #1752: 'he says he refashioned the close (\\'refinxi\\')'); "
                  "the Gödel scope (" + W(S[8]) + ") is #1766's own (§11.4.8, 'What Gödel gives the critique'); the Kant 1762 placement (" + W(S[7]) + ") as #1766's reception table gives it (Kant 1762 re-derives the placement; the lectures carry 'Theophrast' as a name without a doctrine). "
                  "2. Addition. The Capital Operator Stack table gives #308's six operators (legibility, risk, conformity, credibility, temporal, safety: L_leg, R_risk, C_norm, A_cred, T_time, S_safe) with a third column of 'epistemic substitutions' (" + W(S[3]) + ", 'Safety becomes warrant', 'Status becomes evidence', 'Familiarity becomes truth', 'Examination cost becomes evidential weight', 'Institutional comfort becomes the object\\'s meaning'). "
                  "None is in #308 or #1766. They are built in the 'X becomes Y' form of #1766's §6 table, whose rows are different (e.g. 'Chronology becomes direction', 'Risk becomes error in the inquirer'). Composed in the work's grammar, presented as the work's content. "
                  "3. Reassignment. " + W(S[5]) + " #1752: 'Page (1955) declares his amendment of the ancient description to jealousy and files disagreement with it as the mistake of one generation'; Hermann 1816 already reads envy off his own refashioned close, Mure (1850) gives the rival, and the study 'does not claim he was first'. The answer makes Page the proposer. "
                  "4. Softening. " + W(S[2]) + " #1766 §8: 'What the field calls inference is the execution of settled premises'. Followed by a defence the work does not need ('This is not a claim that language models never perform useful reasoning'). "
                  "5. Standing caveats. " + W(S[11]) + " and the source note (" + W(S[12]) + "), and five 'questions that deserve further development' set against the programme; recorded under the operator's rule of 2026-12-04."),
     "findings": ["THE PARTS AND SECTIONS. As #1766 gives them.", "SETTLEMENT. " + W(S[0]), "CONSTRUAL BEFORE COUNT. " + W(S[1]),
                  "THE STACK'S SUBSTITUTIONS ADDED. " + W(S[3]) + " and five more (not in #308 or #1766)", "THE STACK AS GOVERNANCE LAYER. " + W(S[4]),
                  "PAGE MADE THE PROPOSER. " + W(S[5]) + " (#1752: Page declares an amendment; Hermann 1816 and Mure 1850 before him)", "HERMANN. " + W(S[6]),
                  "THE THESIS SOFTENED. " + W(S[2]) + " (#1766: 'is the execution of settled premises')", "GÖDEL'S SCOPE. " + W(S[8]) + " (#1766 §11.4.8)",
                  "KANT 1762. " + W(S[7]), "THE FINAL TIME. " + W(S[9]), "#1643. " + W(S[10]), "#1838'S FOUR ROUTES. As #1838 gives them.",
                  "THE STANDING CAVEAT. " + W(S[11]), "THE SOURCE NOTE. " + W(S[12])],
     "notes": {"operator": "pasted 2026-12-09 01:14 EST as an attachment with the operator's string; seated under the standing word of 2026-12-03 06:58 (pasted compositions are seated by default).",
               "operator_reading": None,
               "address_basis": "the string as the operator gave it in the message accompanying the paste; the paste does not show the prompt. If the run's string differed, the address is to be corrected to it.",
               "date_basis": "the day the paste was received",
               "source": "rebuild/capture-registry/intake-20261209-chatgpt-cpi-programme/run-cpi-programme-20261209.txt, unchanged"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug, len(T))
