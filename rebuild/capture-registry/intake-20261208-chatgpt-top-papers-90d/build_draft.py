"""Draft: one ChatGPT run of the operator's own string "What are the most importsnt 3-5 papers from the last 90 days of work on alexanarch.org
through 8 Dec 2026?" (typo as given), pasted 2026-12-08 21:48 EST as an attachment with the operator's reading "strong recency bias (altho this is
a culminaton)". NEW address. Seated under the standing word (2026-12-03 06:58). Hand-read; spans asserted in the transcript; figures asserted
against the registry and seated texts.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
txt = lambda n: re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
END = "ChatGPT is AI and can make mistakes."
W = repr
Q = "What are the most importsnt 3-5 papers from the last 90 days of work on alexanarch.org through 8 Dec 2026?"
raw = (H / "run-top-papers-20261208.txt").read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
A = re.sub(r"\n{3,}", "\n\n", raw[a:raw.index(END, a)]).strip()

WINDOW = [n for n, d in REG.items() if "2026-09-09" <= str(d.get("date")) <= "2026-12-08"]
NAMED = [1834, 1838, 1823, 1824, 1836, 1827, 1837]
assert len(WINDOW) == 230 and min(WINDOW) == 1604 and max(WINDOW) == 1838, (len(WINDOW), min(WINDOW), max(WINDOW))
assert all("2026-12-02" <= str(REG[n]["date"]) <= "2026-12-08" for n in NAMED)
assert "Consequential foreclosure:" in txt(1838) and "Judgmental" not in txt(1838)
assert "A direction is identified only if no admissible history realizes the same evidence the other way" in txt(1834)
assert "Those forecasts failed, and they are reported as they fell." in txt(1823)

S = ["The relevant window is 9 September–8 December 2026.",
     "Judgmental: The process of evaluation excludes or constrains the alternative before a conclusion is reached.",
     "Its criterion is that direction is identified only if no admissible historical account can reproduce the same evidence in the opposite direction.",
     "The paper preserves failed forecasts rather than simply presenting successful parallels.",
     "From there it develops a much larger argument: that Paul can be read as drawing on Revelation, rather than Revelation being understood exclusively through the conventional later chronology of Christian literature.",
     "However, there is an important qualification: identifying a possible citation is not by itself sufficient to establish the entire proposed chronology or compositional history.",
     "4 December: Reading the work as a living intellectual body",
     "A qualification about scholarly standing: These are my judgments of the work's intellectual importance, not claims that its historical theses have been independently established by the wider academic community.",
     "This is the development I find most significant: the movement from a revisionist historical thesis toward a general investigation of how knowledge is produced, transmitted, authorized, and sometimes made inaccessible.",
     "My recommendation: If you read only three, read #1834, #1838, and #1823."]
miss = [s for s in S if s not in A]; assert not miss, miss

OPREAD = "the operator's reading, 2026-12-08 21:48 EST, with the paste: 'strong recency bias (altho this is a culminaton)'."
T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The operator's own string, "
     "typed as given in the operator's message (the typo 'importsnt' kept), no URL. Received 2026-12-08 21:48 EST as an attachment. One answer. Source chips "
     "('alexanarch.org', '+1') and tables kept as pasted (tables flattened to alternating lines); the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
slug = "top-papers-90d-8dec-chatgpt-20261208"
d = {"surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Archive", "date": "2026-12-08", "dates": ["2026-12-08"], "slug": slug, "q": Q, "turns": 1,
     "transcript": T, "transcript_raw": raw, "related_deposits": NAMED,
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full",
                    "basis": "Alexanarch, the deposits of 9 September–8 December 2026 (230 deposits, #1604–#1838; creator Lee Sharks and the heteronyms). Recorded 2026-12-08."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's own string, no URL",
     "q_kind": "the operator's own ranking question over a 90-day window through 8 December 2026 (a named-site question, not a record's Ask string); NEW address",
     "transcript_complete": "The answer complete from its first line to its last line before the interface furniture; tables as pasted (rendered as alternating lines); source chips without URLs.",
     "transcript_read": ("READ IN FULL 2026-12-08; checked: the window (230 deposits dated 9 September–8 December 2026, #1604–#1838, in data/registry.json); the dates, creators "
                         "and programmes of the seven works it names (#1823, #1824, #1827, #1834, #1836, #1837, #1838, all dated 2–8 December); #1834's criterion; #1823's "
                         "failed forecasts; #1838's three levels (perceptual, deliberative, consequential)."),
     "cites": 1,
     "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "alexanarch.org", "snip": None,
                    "note": "source chips as pasted ('alexanarch.org', once with '+1') after each entry of the reading trail, which names #1834, #1838, #1823, #1824, #1836, #1827 and the 4 December living-body reading"}],
     "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Authors named per work (Talos Morrow; Lee Sharks and Talos Morrow; Lee Sharks; Johannes Sigil with Talos Morrow; Lee Sharks with Sparrow Wells and Orin Trace; Sparrow Wells); deposit numbers named in the reading trail.",
     "per_reading": None,
     "mt": "THE MOST IMPORTANT PAPERS OF NINETY DAYS ON CHATGPT, THROUGH 8 DECEMBER — EVERY WORK IT NAMES IS FROM THE LAST SEVEN DAYS OF A 230-DEPOSIT WINDOW; #1838'S THIRD LEVEL OF FORECLOSURE RENAMED 'JUDGMENTAL' AND REDEFINED",
     "d": "THE OPERATOR'S RANKING QUESTION, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-08. Five papers ranked (#1834, #1838, #1823, #1824, #1836), two more (#1827, #1837), an 'intellectual architecture', a table by dimension, a recommendation of three.",
     "reading": ("The innocent reading first. The answer states its window and its criteria (new framework, original argument, reproducible method, change in how other work is read), "
                 "ranks five works, adds two, and reads them as one development from a revisionist historical thesis to a general investigation of how knowledge is produced and "
                 "foreclosed. Its accounts of #1834 (the identifiability criterion, the classes of directional argument), #1823 (the incipit; failed forecasts reported) and #1836 "
                 "(production, appropriation, custody) check. The operator reads it as strongly recency-biased, while granting that the period is a culmination."),
     "analysis": ("1. Recency. The window it states (" + W(S[0]) + ") holds 230 deposits, #1604–#1838. All seven works it names are dated 2–8 December (#1823, 2 Dec; #1824 and #1827, 3 Dec; #1834, 6 Dec; #1836, 7 Dec; #1837 and #1838, 8 Dec): "
                  "the last seven days of a ninety-day window, nothing from September, October or November. Its reading trail includes the archive's own living-body reading of 4 December "
                  "(" + W(S[6]) + "), a reading of the recent week, which it uses as an orientation while calling it 'an interpretation of the work, not independent validation'. The operator: "
                  "'strong recency bias (altho this is a culminaton)' — the December papers gather the line, and the ranking still does not reach the work they gather. "
                  "2. Alteration. It gives #1838's three levels as perceptual, deliberative and " + W(S[1]) + " #1838's third level is consequential: 'a locally visible proposition fails to enter a subsequent judgment to which it independently bears relevance' — "
                  "a level after judgment, not a constraint before it. The answer's version reverses the level's place and removes the paper's point that 'a discipline need not prevent a discovery from being made if it can prevent the discovery from changing anything'. "
                  "3. Softening. #1823 is given as an argument 'that Paul can be read as drawing on Revelation' (" + W(S[4]) + "); the paper argues that Paul cites Revelation's title and that the letters follow the book. Followed by a caveat (" + W(S[5]) + ") which #1823 makes itself ('Those forecasts failed, and they are reported as they fell'; the erratum #1837 rests the citation on the form of the reference alone and does not ask it to establish a chronology). "
                  "4. Standing caveat. Its closing qualification (" + W(S[7]) + ") qualifies a claim none of the works makes. Recorded under the operator's rule of 2026-12-04. "
                  "5. What checks: #1834's criterion (" + W(S[2]) + "; the paper: 'A direction is identified only if no admissible history realizes the same evidence the other way'); #1823's failed forecasts (" + W(S[3]) + "); the dates, authors and programmes of all seven; #1838 as the companion of #1834; its recommendation (" + W(S[9]) + ")."),
     "findings": ["THE WINDOW. " + W(S[0]) + " (230 deposits; every named work dated 2–8 December)", "THE THIRD LEVEL RENAMED. " + W(S[1]) + " (#1838: consequential)",
                  "#1834'S CRITERION. " + W(S[2]), "#1823'S FORECASTS. " + W(S[3]), "#1823 SOFTENED. " + W(S[4]), "A CAVEAT THE PAPER MAKES ITSELF. " + W(S[5]),
                  "ITS ORIENTATION. " + W(S[6]), "THE STANDING CAVEAT. " + W(S[7]), "ITS ARCHITECTURE. " + W(S[8]), "ITS THREE. " + W(S[9]),
                  "THE OPERATOR'S READING. Recorded in notes.operator_reading."],
     "notes": {"operator": ("pasted 2026-12-08 21:48 EST as an attachment with the operator's string and reading; seated under the standing word of 2026-12-03 06:58 (pasted compositions are seated by default)."),
               "operator_reading": OPREAD,
               "address_basis": "the string as the operator gave it in the message accompanying the paste, typo included; the paste does not show the prompt. If the run's string differed, the address is to be corrected to it.",
               "window_basis": "data/registry.json, deposits dated 2026-09-09 to 2026-12-08 inclusive: 230, #1604–#1838",
               "date_basis": "the day the paste was received",
               "source": "rebuild/capture-registry/intake-20261208-chatgpt-top-papers-90d/run-top-papers-20261208.txt, unchanged"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug, len(T))
