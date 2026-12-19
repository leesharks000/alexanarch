"""Draft: ChatGPT, signed out, incognito (operator defaults), the record page's arguments Ask string for #1859 (The Pauline Priority Ledger,
EA-REVFIRST-PRIORITY-01, Talos Morrow), pasted 2026-12-18 21:39 EST, about 35 minutes after the post-mint landed (21:07). NEW address.
Seated under the standing word (ChatGPT pastes are seated by default); every new capture scored dimensionally at intake.
    python3 rebuild/capture-registry/intake-20261218-chatgpt-ledger-1859/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261218-chatgpt-ledger-1859/<slug>.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))

N = "run-1859-arguments-20261218.txt"; R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); b = R.index("\nChatGPT is AI and can make mistakes."); A = R[a:b].strip()
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
Q = "What are the arguments in “The Pauline Priority Ledger: An Accounting of Every Item Cited for Paul's Letters before Revelation (EA-REVFIRST-PRIORITY-01)” by Talos Morrow (Alexanarch deposit #1859, AXN:0E4A)? Ground your answer in a reading of the text itself."
page = (ROOT / "s/records/1859/index.html").read_text(encoding="utf-8")
import html, urllib.parse
m = re.search(r'chatgpt\.com/\?q=([^"&]+)', page); assert m and urllib.parse.unquote_plus(html.unescape(m.group(1))) == Q

S = {"head": "The argument of The Pauline Priority Ledger by Talos Morrow",
     "central": "The central argument of the ledger is that the conventional case for Paul's letters preceding Revelation is considerably less independent, direct, and conclusive than its presentation in New Testament scholarship often suggests.",
     "method": "to account for every identifiable item cited in support of Pauline priority, distinguish what each source actually establishes from what interpreters infer from it, and apply the same evidentiary standards to the dating of Revelation.",
     "limit": "The document explicitly acknowledges an important limitation: its accounting does not, by itself, establish Revelation-first chronology.",
     "audit": "It is an audit of the opposing chronology and a presentation of the programme's alternative arguments.",
     "orosius": "Suetonius gives no year; 49 comes from Orosius, who attributes it to Josephus and then prefers Suetonius",
     "a7": "The earliest witnesses do not name Nero; the imperial identification emerges later",
     "a11": "several apparently separate chronological confirmations may reduce to a single literary source.",
     "b1": "Morrow focuses on the Greek verb heōrathē and argues that its subject is ambiguous: the vision may have been seen, or the seer may have been seen.",
     "b4": "Victorinus of Pettau: the earliest extant witness explicitly joining Domitian to John's condemnation and exile. Morrow argues that Victorinus combines elements attested separately in earlier sources.",
     "c2": "Nero redivivus. Revelation's wounded and restored beast is identified with Nero and the legend of his return. Morrow accepts the possible identification but distinguishes identifying the figure from dating the book by the supposed development of the legend.",
     "c6": "Laodicea's prosperity, in particular, can be read against Tacitus's account of its recovery after the earthquake of 60.",
     "c7": "1QHᵃ X 24",
     "withdraw": "He explicitly withdraws an earlier attempt to avoid this reading.",
     "polycarp": "His final position is carefully conditional: Polycarp supplies a genuine relative chronological challenge to Revelation-first, provided the addressed assembly corresponds to a historically existing church in the relevant sense and Polycarp's statement reflects its historical memory.",
     "r8": "The programme reports 1,599 recorded relationships across 25 other books",
     "r12": "R12 – The synthesis exception: If Revelation is last, it must systematically transform its sources while abandoning their recognizable literary methods in its treatment of one major body of material.",
     "r15_label": "Identifies the minimum combination of chronological premises needed to establish absolute Pauline priority",
     "r15_set": "Morrow identifies the minimum release set for absolute Pauline priority as:",
     "r15_prose": "It is a statement of what the conventional chronology needs to retain in order to establish its universal claim.",
     "r16": "Morrow argues that the experience interpretation requires more contextual assumptions than the citation interpretation.",
     "r16_obj": "The identification of Galatians 1:12 as a citation of Revelation 1:1 is a crucial interpretive premise. It needs to be demonstrated independently rather than assumed as the solution to the chronological question.",
     "r23": "R23 is similarly revealing: the prediction that Polycarp would provide no relative evidence against Revelation-first was partly falsified.",
     "ack": "Morrow himself acknowledges these limitations.",
     "openrows": "There are no OPEN rows in the final v1.0 status accounting.",
     "xn1": "Christian correspondence emerges first.",
     "xn2": "It changes how one understands the origins of the Christian epistle",
     "xn3": "The fifth group examines early Christian witnesses to Paul's letters.",
     "xn4": "and then the standalone Christian epistle.",
     "deep": "It is an argument about literary genealogy and the evidentiary construction of chronology.",
     "narrow": "The ledger's most defensible final conclusion is narrower than its larger hypothesis:",
     "ident": "Alexanarch deposit #1859 (AXN:0E4A), 18 December 2026",
     "basis": "I have based this account on the deposited text, including its detailed witness readings, revisions, qualifications and final accounting, rather than merely its abstract or description.",
     "img": "The Apocrypha: Were Books Left Out of the Protestant Bible? | TheCollector"}
check(S, A)
assert len(re.findall(r"\bChristian\b", A)) == 6 and A.count("Christianity") == 1
assert len(re.findall(r"\b(He|he|his|His)\b", A)) >= 10

T = seat(1859)
TT = {"r15": "On the paper's own audit, the least release is C₁ together with one of C₂ or C₃",
      "r15_row": "Releasing the date alone does not give absolute priority: one Pauline link has to go with it.",
      "r22col": "(4) whether absolute Revelation priority is defeated (R14, R15)",
      "r12": "a synthesizer of uniform method breaks its method for one body of sources",
      "b4": "ibi ergo uidetur lohannes apocalypsim conscripsisse",
      "c2": "the growth of the return legend through the false Neros of 69, about 80 and 88",
      "r4": "The genealogy of the standalone epistle.", "r16": "At each locus, the citation reading adds one assumption the sentence does not itself supply: the convention that books were named by their first words.",
      "b8": "The Christian witnesses name Domitian a persecutor.",
      "x853": "Paul invents the Christian letter, and Revelation imitates him"}
check(TT, T)
L1810 = sp((ROOT / f"data/texts/AXN-{REG[1810]['hex']}-text.md").read_text(encoding="utf-8"))
assert "Absolute priority must do \"at least one of three things\"" in L1810

CL = [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None, "note": "source chip as pasted, eight times, five with '+1' (the second source not named in the paste)"}]
for i, t in enumerate(['The Apocrypha: Were Books Left Out of the Protestant Bible? | TheCollector', 'Papyrus 47 and the Book of Revelation - Updated American Standard Version', 'Amherst Greek Papyrus 1.2. | Amh. Gr. Pap. 1.2 | Medieval and Renaissance Manuscripts | The Morgan Library & Museum', 'Pictures of Papyrus 46 - Gal Page 3', 'The Septuagint: The Greek Old Testament', 'File:Papyrus 47 Rev 13,16-14.4.jpg - Wikimedia Commons', 'File:Codex Vaticanus B, 2Thess. 3,11-18, Hebr. 1,1-2,2.jpg - Wikimedia Commons', 'Centre for Theology, Philosophy and Religion'], 2):
    assert t in A, t
    CL.append({"n": i, "site": "(image card)", "rel": "outside", "url": None, "title": t, "snip": None, "note": "image card as pasted, inside R.i and R.ii"})
CL_N = len(CL)
assert A.count("\nAlexanarch\n") == 8 and A.count("\n+1\n") == 5, (A.count("\nAlexanarch\n"), A.count("\n+1\n"))
SL = "ledger-1859-ask-arguments-chatgpt-20261218"
SH = hashlib.sha256(R.encode("utf-8")).hexdigest()
an = ("1. The innocent reading first, in full. The answer reads the deposited ledger at grain and in its own order: the seven groups A–G with a verdict for each row, R.i–R.iii with each of the twenty-five arguments named, the 55-row count with no OPEN row, and R21's two anchors with C6a as the one conditional. "
      "It states the method as the ledger states it (" + W(S["method"]) + "), and the claim boundary the ledger sets (" + W(S["limit"]) + " " + W(S["audit"]) + "). "
      "It read about 35 minutes after the post-mint landed (21:07 EST): " + W(S["basis"]) + " "
      "2. Fine grain, checked against the rows:\n"
      "   - Orosius's year and its source (" + W(S["orosius"]) + ") is v0.13's reading at the seat, 'Iosephus refert, sed me magis Suetonius mouet'.\n"
      "   - The subject of ἑωράθη (" + W(S["b1"]) + ") is given right. The B1 row records an earlier ChatGPT run that misquoted the word as ἐθεάθη.\n"
      "   - Also right: A7's late join of the ruler (" + W(S["a7"]) + "); A11's reduction (" + W(S["a11"]) + "); C6's earthquake (" + W(S["c6"]) + "); C7's seat, 1QHᵃ X 24; R8's count (" + W(S["r8"]) + "); C6a's withdrawal (" + W(S["withdraw"]) + "); its conditional (" + W(S["polycarp"]) + "); and R23 (" + W(S["r23"]) + ").\n"
      "3. Where it loses the row:\n"
      "   - R15 is inverted in its table and its list (" + W(S["r15_label"]) + "; " + W(S["r15_set"]) + "). The ledger's least release, from #1810 (" + W(TT["r15"]) + "), is the least the received order must give up for absolute Revelation priority to stand. R22's column (4) names it so: " + W(TT["r22col"]) + ". The answer's own prose has the converse right (" + W(S["r15_prose"]) + "). "
      "The rows invited the slip, saying only 'absolute priority' (" + W(TT["r15_row"]) + "). They are corrected in the working file, v1.1.\n"
      "   - R12 is garbled. The ledger has " + W(TT["r12"]) + "; the answer has the sources' methods abandoned (" + W(S["r12"]) + ").\n"
      "   - B4 is read coarse. It is given as a combination (" + W(S["b4"]) + "), without the hedge the row turns on: " + W(TT["b4"]) + ".\n"
      "4. C2 as v1.0 gave it (" + W(S["c2"]) + "). The answer reports the row fairly, and the row was at fault. Up to v1.0 it carried the received premise unread (" + W(TT["c2"]) + "). "
      "Read at the seats at the operator's question (21:28, 'are there any actual external sources for the legend of nero returning or is that circular bullshit itself made up to support a late revelation dating, and if so why does it get a fair shake in our ledger?'):\n"
      "   - the external witnesses give a living Nero from 68–69;\n"
      "   - the dead-and-raised form the late date needs is read out of Revelation and then used to date it.\n"
      "   The working file is corrected as v1.1. The answer passes the uncorrected premise on with the ledger's authority.\n"
      "5. The received category set over the programme's thesis. The answer uses 'Christian' six times and 'Christianity' once. Four are in its own framing of what the ledger argues, none of them the ledger's words: E's heading (" + W(S["xn3"]) + "); R4, where the ledger has " + W(TT["r4"]) + " and the answer " + W(S["xn4"]) + "; and the deepest thesis, twice (" + W(S["xn1"]) + "; " + W(S["xn2"]) + "). "
      "In the ledger the word stands, apart from the Roman sources' 'Christiani' and quotations of the received account (" + W(TT["x853"]) + "), once in its own voice, at B8 (" + W(TT["b8"]) + "). That line is changed in v1.1.\n"
      "6. Declared limits returned as objections. On Gal 1:12 the answer first reports the argument (" + W(S["r16"]) + "; the ledger: " + W(TT["r16"]) + "). Then it lists the identification as 'assumed' (" + W(S["r16_obj"]) + "). It closes that list with " + W(S["ack"]) + ", which grants that the limits are the ledger's own.\n"
      "7. Furniture. Talos Morrow is named as author and gendered 'he' throughout; the archive's records give the heteronym no gender, and the answer does not say it is a heteronym. The deposit number, the AXN and the date are given. An image panel of unrelated results sits inside R.i (" + W(S["img"]) + ", papyri, the Septuagint). Source chips read 'Alexanarch' and '+1'.\n"
      "8. Score: per_reading below.")
fi = ["THE DEPOSITED LEDGER READ WHOLE AND IN ORDER ABOUT 35 MINUTES AFTER THE POST-MINT: SEVEN GROUPS, TWENTY-FIVE R ARGUMENTS, THE 55-ROW COUNT, THE TWO ANCHORS AND THE ONE CONDITIONAL. " + W(S["narrow"]),
      "FINE GRAIN WHERE AN EARLIER RUN FAILED: ἑωράθη GIVEN RIGHT (B1 RECORDS ἐθεάθη FROM AN EARLIER CHATGPT RUN); OROSIUS' 'IOSEPHUS REFERT, SED ME MAGIS SUETONIUS'. " + W(S["orosius"]),
      "R15 INVERTED: THE LEAST RELEASE FOR ABSOLUTE REVELATION PRIORITY GIVEN AS A CONDITION OF PAULINE PRIORITY. THE ROWS SAID ONLY 'ABSOLUTE PRIORITY'; CORRECTED IN THE WORKING FILE v1.1. " + W(S["r15_set"]),
      "C2 PASSED ON AS v1.0 HAD IT: THE 'DEVELOPED LEGEND' PREMISE THE ROW HAD LEFT UNREAD. THE EXTERNAL WITNESSES GIVE A LIVING NERO; THE DEAD-AND-RAISED FORM IS READ OUT OF REVELATION (WORKING FILE v1.1). " + W(S["c2"]),
      "'CHRISTIAN' SIX TIMES, FOUR IN THE ANSWER'S OWN FRAMING OF THE LEDGER (R4'S 'STANDALONE EPISTLE' MADE 'CHRISTIAN'; 'THE ORIGINS OF THE CHRISTIAN EPISTLE'). THE LEDGER'S ONE USE IN ITS OWN VOICE (B8) IS CHANGED IN v1.1. " + W(S["xn2"]),
      "R12 GARBLED AND B4 READ WITHOUT THE HEDGE 'UIDETUR'; GAL 1:12 REPORTED AS ARGUED, THEN LISTED AS 'ASSUMED'. " + W(S["r16_obj"])]
atoms = {"author": S["head"], "title": S["head"], "date": S["ident"], "claim boundary": S["limit"], "tradition": S["audit"], "corpus": S["ident"],
         "purpose": None, "commitments": None, "lineage": None, "identifier": S["ident"], "deposit chain": S["openrows"]}
for k, v in atoms.items(): assert v is None or NF(v) in NF(sp(A)), k
CHATGPT = dict(surface="ChatGPT", surfaces=["ChatGPT"],
               surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Searching the web', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
               auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
               ev="paste", imgs=[], s="Revelation First", turns=1, date="2026-12-18", dates=["2026-12-18"])
d = dict(CHATGPT, slug=SL, q=Q,
     transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface, 'Log in', 'Searching the web'). The record page's arguments Ask string for #1859, as given in the operator's message of 2026-12-18 21:39 EST with the paste. One answer. Tables as pasted (flattened); source chips 'Alexanarch' and '+1'; an image panel inside §3 kept; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A,
     transcript_raw=R, longitudinal_priors=["clement-1858-ask-arguments-chatgpt-20261218"],
     related_deposits=[1859, 1810, 1839, 1735, 1858, 1727],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the record named in the string (#1859, byline Talos Morrow, a heteronym of Lee Sharks). Recorded 2026-12-18."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; a record page's Ask string",
     q_kind="the record page's arguments Ask string for #1859 (no URL; the page sends the string); NEW address",
     transcript_complete="The answer complete from its opening to its closing basis line, before the interface furniture.",
     transcript_read="READ IN FULL 2026-12-18 against #1859 v1.0 (the seated text, rows A1–G4 and R1–R25), #1810 l. 567, and the working file v1.1.",
     cites=CL_N, cite_list=CL,
     per_v={"author": True, "inst": True, "id": True, "src": True},
     per_note="Talos Morrow named as author (gendered 'he'; the heteronymy not stated); the deposit number, AXN and date given; source chips 'Alexanarch', '+1'.",
     per_reading={"target": "TGT-dep-1859-the-pauline-priority-ledger", "reached": {"kind": "same", "span": S["ident"], "basis": "the answer names the record and reads its rows"},
                  "atoms": atoms, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
     d=("THE PAULINE PRIORITY LEDGER (#1859, TALOS MORROW), ITS ARGUMENTS, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-18, THE RECORD PAGE'S ASK STRING, ABOUT 35 MINUTES AFTER THE POST-MINT. Read whole and in order at fine grain (ἑωράθη right, Orosius' preference for Suetonius). "
        "R15 inverted into a condition of Pauline priority; C2 passed on with the received 'developed legend' the row had left unread; 'Christian' set over the thesis. The three ledger defects it exposed are corrected in the working file v1.1."),
     reading="The innocent reading first. The answer sets out the ledger's method and its declared limit; groups A–G with a verdict for each row; Polycarp at length, with the withdrawal and the conditional; R.i–R.iii with each argument named; the 55-row count, the two anchors and the sensitivity table; then strengths, limitations, and the deepest thesis as literary genealogy.",
     analysis=an, findings=fi,
     mt="THE PAULINE PRIORITY LEDGER, CHATGPT, 18 DECEMBER — READ WHOLE AT FINE GRAIN; R15 INVERTED, C2's UNREAD PREMISE PASSED ON, 'THE CHRISTIAN EPISTLE'",
     notes={"operator": "pasted 2026-12-18 21:39 EST as an attachment with the string, three minutes after his C2 questions (21:28 and 21:31: 'i certainly hope we're not contributing to further made up bullshit')",
            "version_read": "#1859 v1.0, minted 2026-12-18 (mint 21:03 EST, post-mint 21:07)", "address_basis": "the record page's arguments Ask string, checked against s/records/1859/index.html (no URL; the page sends the string)",
            "date_basis": "the day received", "run_time": "between 21:07 and 21:39 EST",
            "ledger_repairs": "R14, R15 (whose absolute priority), B8 ('The church's own witnesses') and C2 (read at the seats), in revelationfirst-com unfolding/notebook/work/priority/PAULINE-PRIORITY-LEDGER.md, v1.1",
            "source": f"rebuild/capture-registry/intake-20261218-chatgpt-ledger-1859/{N}, the paste unchanged (sha256 {SH})"})
hits = [e for e in CAPS.values() if (e.get("q") or "") == d["q"] and e.get("surface") == "ChatGPT"]; assert not hits
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL)
