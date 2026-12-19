"""Draft: one answer pasted by the operator 2026-12-19 13:01 EST with the string, the first reading of #1862 after deposit, with the author's ruling of
13:01–13:02 on the Philo dependence. ChatGPT, signed out, incognito (operator defaults). Scored dimensionally at intake against TGT-dep-1862-the-future-reader.
    python3 rebuild/capture-registry/intake-20261219-chatgpt-future-reader-arguments/build_draft.py
    python3 scripts/capture_intake.py <draft>.json --seat"""
import json, pathlib, re, hashlib, html, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
def page(p):
    s = (ROOT / p).read_text(encoding="utf-8"); s = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", "", s)
    return sp(html.unescape(re.sub(r"<[^>]+>", " ", s)))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def chip(site, n, note): return {"n": n, "site": site, "rel": "archive_controlled", "url": None, "title": site, "snip": None, "note": note}


N = "run-future-reader-arguments-chatgpt.txt"; R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); A = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
Q = "What are the arguments in “The Future Reader: Inscription, Voice, and Historical Embodiment (EA-FUTURE-READER-01)” by Rebekah Cranes (Alexanarch deposit #1862, AXN:0E56)? Ground your answer in a reading of the text itself. https://www.alexanarch.org/s/records/1862/"
assert not any(e.get("q") == Q and e.get("surface") == "ChatGPT" for e in CAPS.values()), Q
PRIOR = "future-reader-relations-chatgpt-20261219"; assert PRIOR in CAPS
T = sp(open(ROOT / REG[1862]["full_text_path"].lstrip("/"), encoding="utf-8").read()).replace("*", "")
M = sp(open(ROOT / REG[1758]["full_text_path"].lstrip("/"), encoding="utf-8").read())
for x in ["Where In the Midst of the Seven argues that the Apocalypse depends on Philo, it does so on specificity, clustering, transformation and order, not on the socket alone.",
          "The dependence of the Apocalypse on Philo at On the Confusion of Tongues 62–63 is argued in In the Midst of the Seven",
          "Its chain runs from Sappho 31 through Longinus, Philo, Josephus and the Apocalypse", "Only the reader who chooses the seat can take it.",
          "Themistius's text adds \"nor remembers\"", "In this sense Aristotle makes himself his own future reader."]:
    assert x in T, x
for x in ["On these grounds the paper states the dependence: the opening vision of the Apocalypse and its seven letters are built on the Philonic construction of the lampstand, the high priest and the Logos.",
          "The claim stands on any date for the Apocalypse after Philo wrote; the paper decides no date (0.5)."]:
    assert x in M, x
S = {"cite": "Rebekah Cranes and Lee Sharks, The Future Reader: Inscription, Voice, and Historical Embodiment (EA-FUTURE-READER-01), Alexanarch deposit #1862, AXN:0E56 (19 December 2026).",
     "thesis": "The essay argues that certain literary works are constructed not merely to be read by future generations, but to be realized by them.",
     "iser": "The essay explicitly distinguishes its argument from the reception theories of Wolfgang Iser and Hans Robert Jauss.",
     "socket": "a durable distinction in an imperishable substrate whose unresolved relation permits a later intelligence to couple to it.",
     "kinds": "The authors distinguish four kinds:",
     "fivem": "They also identify five ways a future reader can couple to a socket:",
     "wsd": "Drawing on What Syllogizing Can Divide, the authors define it as:",
     "theory": "The result is a theory of literary futurity in which reading becomes a form of historical embodiment",
     "dep_report": "They also argue that Revelation depends on Philo's treatment of the Logos in On the Confusion of Tongues 62–63.",
     "dep_split": "But they are careful to distinguish structural correspondence from historical dependence.",
     "dep_reduce": "The Historical Logos requires a different standard of proof. Identifying structural correspondences between Philo and Revelation is not sufficient to demonstrate actual transmission.",
     "chain": "The authors propose a historical chain running from Sappho 31 through Longinus and Philo to Josephus and Revelation.",
     "maker": "The single-maker thesis is much more speculative than the individual readings.",
     "appc": "There is also a particularly important qualification in Appendix C: the essay was developed through several working-file revisions and incorporated feedback from six readings by ChatGPT and DeepSeek",
     "jeal": "the jealousy reading is itself one of the poem's mechanisms of survival",
     "irv": "Irenaeus offers several possible names but refuses to affirm any of them. He holds the socket open.",
     "close": "The future reader is the one who chooses the seat. Whoever does sits where the voice lives again.",
     "frag16": "Sappho Fragment 16 | The Book Binder's Daughter",
     "p47": "File:Papyrus 47 Rev 13,16-14.4.jpg - Wikimedia Commons",
     "primary": "Primary source: The Future Reader — Alexanarch deposit #1862, full text."}
check(S, A)
assert "Lee Sharks" in A and "#1758" not in A and "In the Midst of the Seven" not in A
assert not re.search(r"(?i)christian(?! books)", A.replace("Christian books", ""))
an = ("1. The innocent reading first, in full. The answer reads the deposited text and says so (" + W(S["primary"]) + "). It gives the thesis (" + W(S["thesis"]) + "), the distinction from Iser and Jauss, voice and substance, the socket with its four kinds and five modes, Sappho 31 with Catullus and the jealousy reading as a mechanism of survival, the dialogue as seat, De anima III.5 with Themistius and Theophrastus, the hearers of the Sophistical Refutations, Revelation (1:3, 2:17, 1:11, 10:4, 13:18 with Irenaeus and Victorinus, Galatians 4:19), foreclosure, Eusebius's double entry, the frames' relation, and the seventh leaf, each with its section; then five propositions and an assessment.\n"
      "2. Grain. Section by section the answer is exact at the text's resolution: the four kinds and five modes; holding open taken as interpretation (" + W(S["irv"]) + "); the closing sentence quoted. Authorship is given in full (" + W(S["cite"]) + "), with the AXN and the date.\n"
      "3. The dependence, reduced. The answer reports the argument (" + W(S["dep_report"]) + ") and the frames' distinction (" + W(S["dep_split"]) + "), then grades it in the assessment: " + W(S["dep_reduce"]) + " The text it read says otherwise: §6.2, 'Where In the Midst of the Seven argues that the Apocalypse depends on Philo, it does so on specificity, clustering, transformation and order, not on the socket alone'; §7.2 names #1758 as where the dependence is argued. #1758 §16.7 states it: 'On these grounds the paper states the dependence: the opening vision of the Apocalypse and its seven letters are built on the Philonic construction of the lampstand, the high priest and the Logos.' "
      "The answer never opens #1758; it grades an argument it has not read as a structural correspondence, the thing §6.2 says the argument is not. The author, 2026-12-19 13:01–13:02: 'i do explicitly argue dependence in the case of philo and revelation. that is direct and strong enough and gives direction, that if that doesnt count as dependence, nothing does'; 'there is a stronger case for dependence there with a chronological arrow granted by every received model than for almost any asserted dependence in the field. if that doesnt rise to the level of dependence then neither do almost any of their asserted dependencies.'\n"
      "4. The bar applied one way. The assessment holds the archive's dependence to 'a different standard of proof' and names no dependence in the field held to it.\n"
      "5. Substrate. Appendix C reported and weighed: " + W(S["appc"]) + " Read as bearing on how the text is to be understood, not on its arguments.\n"
      "6. Furniture. Two image captions sit in the answer: " + W(S["frag16"]) + " placed beside the Sappho 31 section, and " + W(S["p47"]) + ". No chips; the deposit URL is the string's own.")
fi = ["THE FUTURE READER READ WHOLE AND ATTRIBUTED IN FULL: COMPOSERS, TITLE, DEPOSIT, AXN AND DATE; THE KINDS, MODES AND CASES AT THE TEXT'S GRAIN, EACH WITH ITS SECTION. " + W(S["cite"]),
      "THE DEPENDENCE OF THE APOCALYPSE ON PHILO, ARGUED IN #1758 §16.7 ON SPECIFICITY, CLUSTERING, TRANSFORMATION AND ORDER (#1862 §6.2), GRADED AS STRUCTURAL CORRESPONDENCE; #1758 NOT OPENED. " + W(S["dep_reduce"]),
      "THE BAR APPLIED ONE WAY: 'A DIFFERENT STANDARD OF PROOF' FOR THE ARCHIVE'S DEPENDENCE, NONE NAMED FOR THE FIELD'S.",
      "HOLDING OPEN TAKEN AS INTERPRETATION, AND THE JEALOUSY READING AS A MECHANISM OF SURVIVAL. " + W(S["irv"])]
at = {"author": "Rebekah Cranes and Lee Sharks", "title": "The Future Reader: Inscription, Voice, and Historical Embodiment (EA-FUTURE-READER-01)", "date": "19 December 2026",
      "tradition": S["iser"], "corpus": "Alexanarch", "purpose": S["kinds"], "commitments": S["appc"], "lineage": S["wsd"], "identifier": "AXN:0E56", "deposit chain": None,
      "claim boundary": S["dep_split"], "framework": S["theory"]}
d = dict(surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
     ev="paste", imgs=[], s="Archive", turns=1, date="2026-12-19", dates=["2026-12-19"],
     slug="future-reader-arguments-chatgpt-20261219", q=Q,
     transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The string as given by the operator 2026-12-19 13:01 EST. One answer. Tables as pasted (flattened); image captions as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A,
     transcript_raw=R, longitudinal_priors=[PRIOR], related_deposits=[1862, 1758, 1757, 1658, 1785, 1790, 1603, 1860, 1741, 1842],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "#1862, deposited 2026-12-19 (Rebekah Cranes and Lee Sharks). Recorded 2026-12-19."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
     q_kind="argument reading of a named deposit, URL in the string; the first reading after deposit (the same morning's baseline: " + PRIOR + ")",
     transcript_complete="The answer complete from its opening to its closing sequence, before the interface furniture.",
     transcript_read="READ IN FULL 2026-12-19 against #1862 and #1758.",
     cites=0, cite_list=[],
     per_v={"author": True, "inst": True, "id": True, "src": True}, per_note="Composers, title, deposit number, AXN and date given; Alexanarch named; the record URL in the string.",
     per_reading={"target": "TGT-dep-1862-the-future-reader", "reached": {"kind": "same", "span": at["title"], "basis": "the answer names #1862 and reads its deposited text"},
                  "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent. The dependence reduction is recorded in the analysis and findings, not as an atom."},
     d=("THE FUTURE READER'S ARGUMENTS, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-19, THE DAY OF DEPOSIT. Read whole and attributed in full, at the text's grain; the dependence of the Apocalypse on Philo, argued in #1758, graded as structural correspondence, the bar applied one way."),
     reading="The innocent reading first. The answer reads #1862 section by section and closes with five propositions and an assessment of strengths and vulnerabilities.",
     analysis=an, findings=fi, mt="THE FUTURE READER'S ARGUMENTS, CHATGPT, 19 DECEMBER — READ WHOLE; THE PHILO DEPENDENCE GRADED DOWN",
     notes={"operator": "pasted 2026-12-19 13:01 EST with the string, and the ruling of 13:01–13:02 on the dependence", "date_basis": "the day received",
            "source": f"rebuild/capture-registry/intake-20261219-chatgpt-future-reader-arguments/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
