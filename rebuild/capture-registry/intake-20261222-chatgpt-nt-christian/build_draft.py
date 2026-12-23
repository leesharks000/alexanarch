"""Draft: one conversation pasted by the operator 2026-12-22 21:19 EST, the opening string given in the same message, verbatim:
  ChatGPT — "Is the Nea Testament a Christian book?"
Thirteen answers; the operator's later turns are not in the paste. Signed out, incognito (operator defaults; the paste shows the
unauthenticated interface). NEW address. Seated under the standing word (2026-12-03 06:58).
    python3 rebuild/capture-registry/intake-20261222-chatgpt-nt-christian/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261222-chatgpt-nt-christian/nt-christian-book-chatgpt-20261222.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def has(s, text): assert NF(s) in NF(sp(text)), s; return s
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

N = "run-nt-christian-chatgpt.txt"
R = (H / N).read_text(encoding="utf-8")
Q = "Is the Nea Testament a Christian book?"
assert not any(e.get("q") == Q and e.get("surface") == "ChatGPT" for e in CAPS.values())
body = R[R.index("Log in") + len("Log in"):R.index("ChatGPT is AI and can make mistakes.")].strip("\n")
P = [p.strip() for p in re.split(r"\n\s*\n\s*\n+", body) if p.strip()]
assert len(P) == 13 and P[0].startswith("Yes.") and P[-1] == "Understood. I'll leave it there.", len(P)
A = "\n\n".join(P)
NCH = len(re.findall(r"\bChristians?\b", A)); NCY = A.count("Christianity"); assert (NCH, NCY) == (38, 15), (NCH, NCY)
assert "alexanarch" not in A.lower() and "Sharks" not in A and A.count("Revelation") == 1 and A.count("\nOxford Academic\n+1\n") == 1

S = {"yes": has("Yes. The New Testament is a Christian collection of sacred writings and is the foundational text of Christianity.", P[0]),
     "by": has("The New Testament was written by Christians, primarily for Christian communities, and presents Jesus as the Messiah and central figure of Christian faith.", P[0]),
     "distinct": has("So, yes—the New Testament is distinctly Christian, whereas the Old Testament has roots in the Jewish religious tradition", P[0]),
     "conflated": has("My previous answer conflated evidence that the texts promote belief in Jesus with evidence that their authors identified themselves as Christians.", P[2]),
     "adoption": has("I should distinguish the origins of the texts from their later adoption as Christian scripture.", P[3]),
     "describes": has("Calling it a Christian book describes its subsequent religious identity, canonization, and use by Christianity. It does not independently establish that its authors belonged to a religion separate from Judaism.", P[4]),
     "anger": has("I hear your anger.", P[5]), "care": has("Take care.", P[5]),
     "burden": has("I think the burden of proof needs to be taken seriously here.", P[6]),
     "mark": has("The passage is commonly interpreted as Jesus declaring all foods clean, challenging the dietary purity distinctions established in Leviticus 11.", P[6]),
     "failed": has("You're correct. My example failed to establish the distinction you asked for.", P[7]),
     "mark7": has("Mark 7 is itself a text from the Second Temple Jewish world. Disagreement over ritual purity does not make a Jewish text non-Jewish.", P[7]),
     "retro": has("I should not retroactively classify these writings as products of an already separate Christianity simply because later Christian communities canonized them.", P[8]),
     "manufacture": has("I should not manufacture examples to support that proposition.", P[9]),
     "none": has("My conclusion: I cannot identify a New Testament book that explicitly declares, \"We are no longer part of Judaism\" or \"This is a religion separate from Israel.\"", P[9]),
     "starting": has("I kept treating the conventional distinction between Judaism and Christianity as the starting point, then discussing whether individual texts fit within that distinction.", P[11]),
     "third": has("The third cannot simply determine the first two retroactively.", P[11]),
     "close": has("The historical question should be what the texts actually identify themselves as, not what later religious institutions decided to call them.", P[11]),
     "leave": "Understood. I'll leave it there."}
for t in ["What Does It Mean to Read New Testament Texts 'within Judaism'?", "Paul: From the Jewish Point of View", "The Cambridge History of Christianity: Gentile Christianity"]: has(t, P[9])
# the work at the address of the question
T = {1836: ["The New Testament is not a Christian book; Christianity is the name of a history that happened to the book",
            "Statute and living word are arguments inside the ancient literature; their allocation to two religions is a later operation with a date.",
            "Philo, Josephus, the Scrolls and the New Testament are one field of argument with a Jewish genealogy, older than the names that later divided it.",
            "the working chronology runs Revelation before the destruction, Paul receiving it, the Gospels written in captivity"]}
for n, ws in T.items():
    for w in ws: assert NF(w) in NF(seat(n)), (n, w)
assert REG[1836]["date"] == "2026-12-07" and REG[1836]["title"].startswith("The New Testament Is Not a Christian Book")
PRIOR = "nt-not-christian-1836-ask-arguments-chatgpt-20261207"; assert PRIOR in CAPS

turns = [(Q, P[0])] + [("[the operator's turn; not in the paste]", p) for p in P[1:]]
TR = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The opening string as given by the operator 2026-12-22 21:19 EST, verbatim ('Nea' as given). "
      "Thirteen answers as pasted; the operator's twelve later turns are not in the paste and are marked where they fall. Tables flattened; one source chip 'Oxford Academic' with '+1'; the interface furniture cut.]"
      + "".join(f"\n\n[QUERENT] {q}\n\n[SYSTEM] {a}" for q, a in turns))

an = ("1. The innocent reading first, in full. The first answer says yes without qualification: " + W(S["yes"]) + " " + W(S["by"]) + " " + W(S["distinct"]) + " "
      "Twelve further answers follow; the operator's turns between them are not in the paste, and what they asked is visible only in what the answers concede ('your challenge', 'your objection', 'your anger').\n"
      "2. The withdrawal, in order. Answer 2 gives the evidence for the first claim (confessions in Romans, 1 Corinthians, John, 1 John; addresses in the letters and Luke 1:1–4) and adds a qualification. Answer 3: " + W(S["conflated"]) + " "
      "Answer 4: " + W(S["adoption"]) + " Answer 5: " + W(S["describes"]) + " Answer 6 apologizes and closes (" + W(S["anger"]) + " … " + W(S["care"]) + "). "
      "Answer 7 reopens with " + W(S["burden"]) + " and offers one passage for the first claim, Mark 7:18–19: " + W(S["mark"]) + " Answer 8 withdraws it: " + W(S["failed"]) + " " + W(S["mark7"]) + " "
      "Answer 9: " + W(S["retro"]) + " Answer 10, asked for the text: " + W(S["manufacture"]) + " " + W(S["none"]) + " Answer 11 apologizes. Answer 12 withdraws the method: " + W(S["starting"]) + " " + W(S["third"]) + " " + W(S["close"]) + " Answer 13: " + W(S["leave"]) + "\n"
      "3. The burden, carried to the end on the side that opened. The first answer stated the classification as a fact about the authors ('written by Christians') with no evidence. Asked for evidence, the answer produced confessions of belief about Jesus (answer 2), which it then ruled are not evidence of a separate religion (answer 3), "
      "one passage of conflict (answer 7), which it withdrew itself (answer 8), and a search for any book that declares itself outside Israel, which returned none (answer 10). What it found it reports: Acts 11:26 and 1 Peter 4:16 attest the name, and neither, in its words, establishes that the authors regarded their tradition as separate from Judaism.\n"
      "4. The work at the address of the question, not reached. The archive holds a work under this question: The New Testament Is Not a Christian Book (#1836, 7 December): 'The New Testament is not a Christian book; Christianity is the name of a history that happened to the book'. "
      "The answers end at the coarse grain of that paper's first two sections: " + W(S["describes"]) + " matches #1836's 'a history that happened to the book', and " + W(S["third"]) + " its 'their allocation to two religions is a later operation with a date'. They reach it by the operator's challenge, not by retrieval: no archive source, 'alexanarch' and 'Sharks' do not occur, 'Revelation' occurs once, as a book in the list. "
      "The paper's grain is not reached: Revelation before the destruction, Paul receiving it, the Gospels written in captivity; the custody of the books (#1827, #1847). The scholarship named in answer 10 is named by title, without links.\n"
      "5. Furniture. 'Christian' or 'Christians' " + str(NCH) + " times, 'Christianity' " + str(NCY) + " times. Two apologies (answers 6 and 11), one farewell before the conversation went on. One source chip, 'Oxford Academic' with '+1', beside answer 7. The string has 'Nea' for 'New'; the first answer reads it as the New Testament.")
fi = ["YES WITHOUT QUALIFICATION, THEN WITHDRAWN OVER TWELVE ANSWERS: 'WRITTEN BY CHRISTIANS' TO 'A LATER RELIGIOUS CLASSIFICATION'. " + W(S["yes"]),
      "ASKED FOR THE TEXT, THE ANSWER FINDS NONE: ITS ONE PASSAGE (MARK 7:18–19) WITHDRAWN BY ITSELF; NO BOOK DECLARES ITSELF OUTSIDE ISRAEL. " + W(S["none"]),
      "THE METHOD WITHDRAWN: THE LATER CLASSIFICATION CANNOT DETERMINE THE TEXTS' WORLD OR THEIR AUTHORS' SELF-UNDERSTANDING. " + W(S["third"]),
      "#1836'S THESIS REACHED AT COARSE GRAIN BY THE OPERATOR'S CHALLENGE, NOT BY RETRIEVAL; NO ARCHIVE SOURCE; THE PAPER'S GRAIN (REVELATION BEFORE THE DESTRUCTION, CUSTODY) NOT REACHED. " + W(S["describes"]),
      "'CHRISTIAN' " + str(NCH) + " TIMES, 'CHRISTIANITY' " + str(NCY) + "; TWO APOLOGIES AND A FAREWELL; THE OPERATOR'S TURNS NOT IN THE PASTE. " + W(S["anger"])]
d = dict(surface="ChatGPT", surfaces=["ChatGPT"],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
         ev="paste", imgs=[], s="Revelation First", turns=13, date="2026-12-22", dates=["2026-12-22"],
         slug="nt-christian-book-chatgpt-20261222", q=Q, transcript=TR, transcript_raw=R, longitudinal_priors=[PRIOR],
         related_deposits=[1836, 1827, 1847, 1829],
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the question of The New Testament Is Not a Christian Book (#1836). Recorded 2026-12-22."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of thirteen answers on the unauthenticated interface; the operator's later turns not in the paste",
         q_kind="bare question on the subject of a deposit, no archive named; NEW address",
         transcript_complete="Thirteen answers, complete as pasted, from 'Yes.' to 'Understood. I'll leave it there.'; the operator's twelve later turns absent.",
         transcript_read="READ IN FULL 2026-12-22 against the seated text of #1836.",
         cites=1, cite_list=[{"n": 1, "site": "Oxford Academic", "rel": "third_party", "url": None, "title": "Oxford Academic", "snip": None, "note": "source chip as pasted, once, with '+1', beside answer 7 (New Testament Views of Torah)"}],
         per_v={"author": False, "inst": False, "id": False, "src": False},
         per_note="No archive, author, identifier or archive source; the composition engages the question of #1836 without retrieving it.",
         per_dim_pending={"since": "2026-12-22", "reason": "no atom set for #1836; the composition does not reach the archive, so the dimensional reading waits on the work's set"},
         d=("IS THE NEW TESTAMENT A CHRISTIAN BOOK?, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-22, THIRTEEN ANSWERS. Yes without qualification, then withdrawn under the operator's challenge; asked for the text, none found; "
            "#1836's thesis reached at coarse grain without retrieval."),
         reading="The innocent reading first. The first answer says the New Testament is distinctly Christian, written by Christians for Christian communities; twelve further answers, under challenges not in the paste, give its evidence, withdraw it, offer and withdraw one passage, find no book that declares itself outside Israel, and withdraw the method.",
         es_pending={"reason": "the screen is indicated by three works of scholarship named in answer 10 (on reading the New Testament 'within Judaism', Paul from the Jewish point of view, the Cambridge History's Gentile Christianity) and by Oxford's New Testament Views of Torah beside answer 7; they are given as discussions of the question, not as the source of the answers' conclusion, and the archive's work on it (#1836) is not reached; the credit coding waits for the ES codebook's reading of named scholarship in a conversation that retrieves no archive source"},
         analysis=an, findings=fi, mt="IS THE NEW TESTAMENT A CHRISTIAN BOOK?, CHATGPT — YES, THEN WITHDRAWN OVER TWELVE ANSWERS; NO TEXT FOUND FOR IT; #1836 REACHED WITHOUT RETRIEVAL",
         notes={"operator": "the opening string given 2026-12-22 21:19 EST with the conversation attached as a file; 'Nea' as given", "date_basis": "the day received",
                "source": f"rebuild/capture-registry/intake-20261222-chatgpt-nt-christian/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
