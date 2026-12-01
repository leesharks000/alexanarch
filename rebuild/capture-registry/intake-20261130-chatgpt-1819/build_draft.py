"""Draft: ChatGPT's answer to the arguments query of #1819, pasted by the operator 2026-11-30 23:12 EST as an attachment, the query in
the message after '$' with the record's address appended. Read in full; each figure and quotation checked in the seated text of #1819;
each per_reading atom asserted present in the transcript. Seat with:
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261130-chatgpt-1819/parallelomania-1819-arguments-chatgpt-20261130.json --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
S = re.sub(r"\s+", " ", (ROOT / f"data/texts/AXN-{REG[1819]['hex']}-text.md").read_text(encoding="utf-8"))
raw = (H / "paste-1819-arguments-chatgpt.txt").read_text(encoding="utf-8")
Q = ("What are the arguments in “Parallelomania Is Reefer Madness: The Dead Sea Scrolls in Revelation and Matthew (EA-REVFIRST-SCROLLS-01)” by Lee Sharks "
     "(Alexanarch deposit #1819, AXN:0DAE)? Ground your answer in a reading of the text itself. https://www.alexanarch.org/s/records/1819/")
assert not any((e.get("q") or "") == Q for e in CAPS.values())
page = (ROOT / "s/records/1819/index.html").read_text(encoding="utf-8")
assert "Ground+your+answer+in+a+reading+of+the+text+itself." in page          # the record's own Ask ChatGPT link, the query without the address
body = raw.split("Searching the web", 1)[1]; end = body.index("Log in to connect your other apps")
A = body[:end].strip()
R = re.sub(r"\n{3,}", "\n\n", A)
# figures and quotations in the answer, each in the seated text
for ans, rec in [("8/9", "**8**"), ("Josephus, War 2.128–133", "Josephus, *War* 2.128–133"), ("Revelation 19:7–9", "Revelation 19:7–9 | the Lamb; the supper at the end | 2"),
                 ("1 Chronicles 29:20–23", "1 Chronicles 29:20–23"), ("Philo scores 5/12", "Philo's Therapeutae 5 of 12, the scroll and Josephus 4"),
                 ("22 of the 26 proposed correspondences hold as originally sealed, and all 26 hold after four recorded corrections", "Twenty-six of twenty-six hold after four corrections"),
                 ("14.1%", "The exchanged-scroll control accepts 14.1 per cent"), ("he expected the two books to share no more than four scrolls, but finds six", "They share six: 1QSa, 1QHᵃ, 1QM, CD, 11Q19 and 1QpHab"),
                 ("approximately one scroll in ten for Matthew's lists and one in seven for Revelation's", "about one scroll in ten for Matthew's lists and one in seven for Revelation's"),
                 ("a generative experiment in which writers are given competing antecedents and asked to construct a farewell-meal narrative", "writers given each candidate antecedent, and not Matthew, are asked to make a farewell meal"),
                 ("a likeness is not a derivation, and the name of a disease is not a reading", "A likeness is not a derivation. The name of a disease is not a reading."),
                 ("Matthew 23:6", "23:6"), ("4Q514", "4Q514 1 i 6–10"), ("11Q19 LXIV", "11Q19 LXIV"), ("4Q403", "4Q403 1 i 4–7"), ("1QpHab", "1QpHab V 4")]:
    assert ans in R, ans; assert rec in S, rec
# the nine as the answer gives them, against the sealed nine (4.1)
assert "- F2 evening or night, or a feast of the calendar;" in S and "evening" not in R.split("The nine correspondences")[1].split("The most important feature")[0]
assert "1QS VI 3; 1QSa II 22: ten men" in S and "A defined company of ten" in R
# the challenge (0.1) is not reported
assert "i challenge whatshisface" in S and "challenge" in R and "whatshisface" not in R and "philistine" not in R
HC = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default of 2026-10-14; the paste shows the unauthenticated interface, 'Log in'). Pasted 2026-11-30 23:12 EST as an attachment; "
      "the query is in the operator's message after '$', the record's Ask ChatGPT query with the record's address appended. One answer. The interface lines 'Log in' and 'Searching the web', the image caption and the 'Alexanarch' source chips kept as pasted; the closing furniture cut.]")
T = HC + f"\n\n[QUERENT] {Q}\n\n[SYSTEM] {R}"
atoms = {"author": "Lee Sharks", "title": "Parallelomania Is Reefer Madness", "date": None, "corpus": "Alexanarch",
         "claim boundary": "The paper does not establish the direction of literary transmission.", "tradition": None, "commitments": None,
         "lineage": "Sharks begins with Samuel Sandmel's 1962 essay on parallelomania.", "identifier": "Alexanarch deposit #1819", "deposit chain": None,
         "purpose": "Sharks wants scholars to stop asking only whether two texts look alike and start asking what one text systematically does to the structures of another."}
for k, v in atoms.items(): assert v is None or v in T, (k, v)
d = dict(slug="parallelomania-1819-arguments-chatgpt-20261130", date="2026-11-30", dates=["2026-11-30"], surface="ChatGPT", surfaces=["ChatGPT"],
  surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
  auth="signed out, incognito", auth_basis="Operator defaults (2026-10-01, 2026-10-14); the paste's own 'Log in'.", ev="paste", turns=1, s="Revelation First", q=Q,
  related_deposits=[1819, 1812], originator={"name": "Sharks, Lee", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                                             "basis": "Alexanarch #1819 (AXN:0DAE), creator of record Sharks, Lee, deposited 2026-11-30. Recorded 2026-11-30."},
  q_kind="the record's 'Ask ChatGPT' arguments query (alexanarch.org/s/records/1819/), with the record's address appended as the operator gave it; NEW address. The answer says it read the record ('I have read the text on the supplied Alexanarch record').",
  transcript=T, transcript_raw=raw,
  transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of the composer's one answer on the unauthenticated interface; the query as the operator gave it in the message",
  transcript_complete="One answer complete as supplied, from its title line to 'ChatGPT is AI and can make mistakes.'",
  transcript_read="READ IN FULL 2026-11-30; figures, quotations, loci and scores checked by string search against the seated text of #1819 (the checks and the misses are in the findings)",
  cites=4, cite_list=[{"n": 1, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": None, "snip": None, "note": "source chip 'Alexanarch', after the reading note"},
                      {"n": 2, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": None, "snip": None, "note": "source chip 'Alexanarch', after the scoring section"},
                      {"n": 3, "site": "(image card)", "rel": "third_party", "url": None, "title": "Research. The Dead Sea Scrolls - Michael Goldelman", "snip": None, "note": "image caption as pasted"},
                      {"n": 4, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": None, "snip": None, "note": "source chip 'Alexanarch', after the concessions"}],
  per_v={"author": True, "inst": True, "id": True, "src": True},
  per_note="Author, title, archive and record number named; the record the only source chip, shown three times; one image card.",
  per_reading={"target": 1819, "reached": {"kind": "same", "span": "Primary text: Lee Sharks, Parallelomania Is Reefer Madness — Alexanarch deposit #1819", "basis": "the paper by author, title and number, read whole"},
               "atoms": atoms, "src": True, "inversions": [], "standing_substitutions": [],
               "notes": "Date, venue (Grammata), licence and substrate not given. Purpose: the answer's closing sentence states the paper's method as its proposition; the paper's own 9.2 carries it."},
  mt="PARALLELOMANIA IS REEFER MADNESS (#1819) ON CHATGPT, THE ARGUMENT — READ THE DAY OF DEPOSIT; THE SCORES, THE FAILED PREDICTION AND THE LIMITS REPORTED; THE CHALLENGE ITSELF NOT",
  d=("THE ARGUMENTS OF #1819, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-11-30, ONE ANSWER, FROM THE RECORD'S ASK CHATGPT QUERY WITH THE RECORD'S ADDRESS: Sandmel and the Reefer Madness analogy; the supper as a transform of 1QS VI and 1QSa II; the seats displaced to 19:28, 20:21–23, 23:6; Peter as the rule embodied and the two capital cases of 11Q19 LXIV; "
     "the candidates (8/9, then four, three, three, three, two; five at most when widened); the blind readers (4/12 and 5/12 on the scene, the direction on the whole book); Revelation's 26 rows (22 as sealed, 26 after four corrections, control 14.1%); the failed prediction of four shared scrolls (six); the four levels; the limits; and an assessment of its own."),
  reading=("The innocent reading first. Asked for the arguments, the composer gives them in the paper's order, with its scores, its blind readers' lower counts, its failed prediction and its owed tests, and separates what the paper demonstrates from what it proposes. "
           "It closes with an assessment: three levels of success, and a tension it names in the procedure, that the configuration was drawn from reading Matthew beside the scrolls."),
  analysis=("Every figure checked holds in the seated text: 8 of 9; Josephus 4, Philo, Genesis 14 and Revelation 3:20–21 at 3, Revelation 19:7–9 at 2; five at most when widened, with 1 Chronicles 29:20–23 among them; 4 of 12 and Philo at 5 on the scene alone; 22 of 26 as sealed and 26 after four corrections; the control at 14.1 per cent and about one in ten and one in seven; P3 failed, six shared scrolls named rightly. "
            "Two places move from the text. The 'nine correspondences' table is not the sealed nine (4.1, F1 to F9): it is built from the row table of 3.x, so 'a defined company of ten' enters as a member and F2 (evening, night or feast) and F9's covenant drop out. And 9.2's two sentences are joined as one. "
            "The paper opens with the author's challenge at 0.1, to stand as written until its condition is met. The answer reports the title as an analogy and the polemic as a methodological point, and carries neither the challenge's terms nor its words; the challenge is the paper's first section and the condition under which it stays open. "
            "Its own assessment of the procedure (the nine drawn from reading Matthew beside the scrolls) is recorded as the composer's; the paper's 4.1 fixes the nine before any competitor is read, and 4.8 and 4.8a give the blind readers."),
  findings=["READ THE DAY OF DEPOSIT. Every score checked holds in the seated text, including the blind readers' lower counts and the failed prediction P3 with its six scrolls.",
            "THE NINE REBUILT. The table of nine is drawn from the row table (3.x), not the sealed members of 4.1: 'a defined company of ten' is a member; evening or feast, and covenant, are not.",
            "THE CHALLENGE NOT REPORTED. The author's challenge (0.1), the paper's first section, is rendered as an analogy and a methodological warning; its terms and words are absent.",
            "TWO SENTENCES JOINED. 9.2, 'A likeness is not a derivation. The name of a disease is not a reading.', given as one sentence.",
            "THE LIMITS AS LIMITS. Restored letters, low lexical likeness, permissive controls, one reader, no direction: 'substantive, not merely ceremonial'."],
  notes={"operator": "pasted 2026-11-30 23:12 EST with the request for the Irenaeus note: 'the iranaeus note. it is allowed to be called a note and be stupidly long for a note - i would like it definitively established. i call on the powers of philology scholarship - they can at least be useful at the atoms'",
         "source": "paste-1819-arguments-chatgpt.txt, the attachment unchanged", "date_basis": "the day the paste was received"})
assert d["slug"] not in CAPS
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", d["slug"], len(T))
