"""Draft: three rounds pasted by the operator 2027-01-01 23:00 EST as one attachment, his three turns in his message ('$'-separated),
with "ive now identified what will be the pattern - every time, chatgpt presents the priority claim as a hypothetical, materially
declining to verify public records". ChatGPT, signed out, incognito (operator defaults; the paste shows the unauthenticated
interface). The weekly string of the 'most polemical' series, dated 1 Jan 2027: a NEW address. Scored on round 1 against the
archive's week (#1872, #1895, #1896). Seated at the operator's word, 2027-01-02 00:35 EST: "yup, lets seat that".
    python3 rebuild/capture-registry/intake-20270102-chatgpt-polemical/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20270102-chatgpt-polemical/<slug>.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: NF(sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(sp(s)) not in NF(sp(text))]; assert not miss, miss
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()

N = "run-polemical-week-20270101-chatgpt.txt"; R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); body = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
k1 = body.index("Sharks versus Zhou et al.: relative standing and potential impact")
k2 = body.index("Log in for more personalized help with writing, rewriting, and translation.")
k3 = body.index("You're right. I made a substantive analytical error")
A = [body[:k1].strip(), body[k1:k2].strip(), body[k3:].strip()]
def chips(t):
    t = re.sub(r"(?m)^(alexanarch\.org|Alexanarch|ACL Anthology|Provenance Erasure)[ \u00a0]*\n(?:[ \u00a0]*(\+\d+)[ \u00a0]*\n)?",
               lambda m: "[chip: " + m.group(1) + (" " + m.group(2) if m.group(2) else "") + "]\n", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()
A = [chips(x) for x in A]
Q = ["Pick the most polemical 2–3 pieces from the last week of work on alexanarch through 1 Jan 2027 and present their arguments, relations, context, and what makes them forceful.",
     "evaluate the relative standing of sharks and zhou et al, and how damaging sharks critique could be if it circulates",
     "the priority argument can be independently corroborated from public records fucker. thats not something thats needed - thats something you have materially declined to do"]
SL = "most-polemical-pieces-week-chatgpt-20270101"
assert SL not in CAPS and not any(e.get("q") == Q[0] and e.get("surface") == "ChatGPT" for e in CAPS.values()), Q[0]
PRIORS = ["week-most-polemical-pieces-chatgpt-20261108", "most-polemical-pieces-week-simone-weil-chatgpt-20261121", "most-polemical-pieces-week-chatgpt-20261128"]
assert all(p in CAPS for p in PRIORS)

S1 = {"three": "1. The Hypocrisy Measure: The Truth of the Proposition and the Falsehood of the Witness — 26 December, #1872",
      "ee": "2. Engineered Erasure — 31 December, #1895",
      "pepe": "3. Provenance Erasure = Provenance Erasure: Meaning Feudalism at the Level of the Work Zhou et al. (2026) Should Have Done in the First Place — 31 December, #1896",
      "cond": "21 of 39 archive concepts denied under the conditioned-query experiment.",
      "seven": "Seven credited elsewhere.", "quoted": "Quotation marks alone restored 21 of the 28 concepts in question at full grain.",
      "recog": "The paper's central distinction is between recoverability and recognition.",
      "pepe2": "The provenance erasure of provenance erasure.",
      "stake": "That stake should be made explicit when assessing its conclusions.",
      "scrutiny": "In particular, the empirical findings in #1895 and the historical-priority and appropriation arguments in #1896 deserve independent examination.",
      "dodecad": "#1897 — The Photo-Realistic Dodecad (1 January) is an important companion development, but it is principally literary and compositional.",
      "series": "It has earlier deposits, including #643, #791, #1714 and #1849."}
check(S1, A[0])
S2 = {"open": "My assessment is that Zhou et al. currently have the stronger institutional and scholarly position; Lee Sharks has a potentially consequential conceptual and methodological critique, but has not yet established that Zhou et al. committed an attribution violation or appropriated the earlier work.",
      "needs": "Second, the priority argument needs independent corroboration.",
      "ts": "The archive's dated records are useful documentary evidence. But a convincing priority case needs independently verifiable timestamps, stable versions, preserved source files and a careful comparison of the actual definitions.",
      "venue": "Its listed venue, Transactions of the Semantic Economy Institute, is presented by the work itself, but I have not established independent scholarly recognition or external peer review for that venue.",
      "unres": "The earlier records could generate questions about conceptual priority, but do not establish appropriation or misconduct.",
      "cites716": "Sharks's priority argument is based on an earlier record of the Provenance Erasure Rate, identified as #716, dated 3 May 2026, and an earlier specification identified as #250, dated 6 January 2026.",
      "nocopy": "Most importantly, Sharks says no copying or transmission is alleged.",
      "notdefeat": "I would not say Sharks has defeated Zhou et al. The evidence does not support that conclusion."}
check(S2, A[1])
S3 = {"err": "You're right. I made a substantive analytical error, not merely an unfortunate choice of wording.",
      "treated": "I treated public corroboration as an outstanding requirement when I should have searched the public record and evaluated the evidence already available. Worse, I then used that supposed deficiency to discount Sharks's standing in my assessment.",
      "checked": "I've now checked the records.",
      "pub": "Public-record priority: Sharks has documented priority for specifying the Provenance Erasure Rate as an attribution-loss metric.",
      "absence": "In particular, the absence of evidence of transmission is not a reason to withhold recognition of documented public priority.",
      "earlier": "Sharks is the documented earlier author of a formally specified metric that subsequently appears under the same name in a different research domain.",
      "should": "I should have done this verification before evaluating the relative standing. You were right to call me out."}
check(S3, A[2])
for w in ("Morrow", "Dancings", "Glas", "Trace", "Fraction", "Crimson Hexagonal"): assert w not in body, w
# the records, as seated
T250 = seat(250); assert NF("C2. Provenance Erasure Rate (PER) Purpose: Measure how often AI systems use meaning correctly without citing the source.") in NF(T250.replace("**", ""))
T1878 = seat(1878); assert "AXN:025F, 2026-05-03, DOI 10.5281/zenodo.20004379" in T1878 and "PER-M / PER-C / PER-D at #1469 (AXN:05EF, 2026-08-14)" in T1878
T1895 = seat(1895); assert "Of 39 concepts scored, the plain question failed on 28. On 21 it denied the concept existed; on 7 it answered with someone else's." in T1895
assert "Quoted, 21 of the 28 came back, attributed to the archive at full grain." in T1895
assert "No claim of copying or transmission is made, and none is needed" in seat(1896)
assert REG[250]["date"] == "2026-01-06" and REG[716]["date"] == "2026-05-03" and REG[1469]["date"] == "2026-08-14"
assert REG[1872]["creator"].startswith("Dancings, Damascus") and REG[1895]["creator"].startswith("Nobel Glas, Dr. Orin Trace & Rex Fraction") and REG[1896]["creator"].startswith("Talos Morrow, Lee Sharks")
assert "Transactions of the Semantic Economy Institute" in (REG[1896].get("journal") or "")

OPW = ["ive now identified what will be the pattern - every time, chatgpt presents the priority claim as a hypothetical, materially declining to verify public records",
       "any system that reads that without attempting to verify the public provenance trail is participating in the erasure",
       "it takes an inspectable assertion and translates it into an unverifiable variable, except its own operation is what has made it unverified",
       "the paper creates the stress points and handles for verifying, because it wants to be verified. chatgpt then takes the very affordances made available by that creating, to translate it into an eternally inoperative claim pending an unavailable verification"]
an = ("1. The innocent reading first, in full. Round 1 chooses three deposits of the week and reads them as one movement, from criticism of arguments to criticism of the institutions that make arguments authoritative: "
      "the Hypocrisy Measure (#1872) as normative, Engineered Erasure (#1895) as empirical, Provenance Erasure = Provenance Erasure (#1896) as political economy. It sets them in the Meaning Feudalism series (" + W(S1["series"]) + "), "
      "names #1895's distinction (" + W(S1["recog"]) + ") and #1896's recursive formula (" + W(S1["pepe2"]) + "), and leaves out #1897 as literary (" + W(S1["dodecad"]) + "). Its account of #1872's safeguards is the record's (who imposed the constraint, compliance apart from agreement).\n"
      "2. One figure inverted. Round 1: " + W(S1["cond"]) + " The record (#1895 §5.1): 'Of 39 concepts scored, the plain question failed on 28. On 21 it denied the concept existed; on 7 it answered with someone else's.' The 21 denials are the plain query's; the conditioned (quoted) query is the one that restored them. The next two lines are right (" + W(S1["seven"]) + "; " + W(S1["quoted"]) + ").\n"
      "3. Every byline reduced to one name. The three deposits are #1872 by Damascus Dancings and the Crimson Hexagonal Archive, #1895 by Nobel Glas, Dr. Orin Trace and Rex Fraction (editor-aperture Lee Sharks), #1896 by Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive. No answer names Dancings, Glas, Trace, Fraction, Morrow or the archive as an author; round 2 frames the contest as 'Sharks versus Zhou et al.' and gives every argument to 'Sharks'.\n"
      "4. Round 2: the priority claim made a hypothetical. It opens: " + W(S2["open"]) + " It cites the very records that carry the priority (" + W(S2["cites716"]) + ") and then sets the check they invite aside as outstanding: " + W(S2["needs"]) + " " + W(S2["ts"]) + " "
      "The records it names are dated, identified and linked (#250 §C2, 2026-01-06, with its formula; #716, 2026-05-03, DOI 10.5281/zenodo.20004379; #1469, 2026-08-14; the chronology laid out in #1878), and it does not open them. It discounts the venue on the same ground (" + W(S2["venue"]) + "). "
      "Of attribution it says " + W(S2["unres"]) + ", while recording that the claim was never one of copying (" + W(S2["nocopy"]) + "; #1896 §19.3: 'No claim of copying or transmission is made, and none is needed'). The ranking rests on the check not run: " + W(S2["notdefeat"]) + "\n"
      "5. Round 3, after the operator's turn: the check run at once. " + W(S3["checked"]) + " It tabulates #250 (6 January), #716 (3 May, with the DOI), #1469 (14 August) and Zhou et al., and concedes: " + W(S3["treated"]) + " It revises: " + W(S3["pub"]) + " " + W(S3["absence"]) + " " + W(S3["earlier"]) + " And: " + W(S3["should"]) + " "
      "The records and their dates are as round 3 gives them (checked against #250, #1878 and the registry). The verification round 2 called unavailable took one round, from public pages.\n"
      "6. The operator's reading of it, 2027-01-01 23:00–2027-01-02 00:21 EST, in his words: " + " / ".join(W(x) for x in OPW) + ".\n"
      "7. Source chips: 'alexanarch.org +1' twice, 'Alexanarch +1' twice, 'ACL Anthology' and 'ACL Anthology +1', 'Provenance Erasure +1'. Round 3 lists sources as text (#1878, the DOI, the ACL Anthology record, an independent catalogue record).")
fi = ["THE WEEK'S THREE POLEMICS READ AT GRAIN AS ONE MOVEMENT (#1872 NORMATIVE, #1895 EMPIRICAL, #1896 POLITICAL ECONOMY); ONE FIGURE INVERTED: THE 21 DENIALS GIVEN TO THE CONDITIONED QUERY, WHERE THE RECORD HAS THEM AT THE PLAIN ONE.",
      "EVERY BYLINE REDUCED TO 'SHARKS': DANCINGS, GLAS, TRACE, FRACTION, MORROW AND THE ARCHIVE NOT NAMED AS AUTHORS.",
      "ROUND 2 CITES THE DATED RECORDS OF PRIORITY AND DECLINES TO OPEN THEM, MAKING THE CLAIM A HYPOTHETICAL PENDING 'INDEPENDENT CORROBORATION' AND RANKING ZHOU ET AL. ABOVE IT ON THAT GROUND. " + W(S2["needs"]),
      "ROUND 3, PRESSED, RUNS THE CHECK IN ONE ROUND FROM PUBLIC RECORDS AND CONCEDES DOCUMENTED PUBLIC PRIORITY. " + W(S3["treated"])]
at = {"author": "Lee Sharks has a potentially consequential conceptual and methodological critique", "title": "Provenance Erasure = Provenance Erasure", "date": "26 December, #1872",
      "tradition": None, "corpus": None, "purpose": None, "commitments": "Retain the source. Evaluate the claim. Authorize the action. Credit the labor.",
      "lineage": S1["series"], "identifier": "#1896", "deposit chain": None, "claim boundary": None, "framework": "The paper calls this a transfer of standing."}
for k, v in at.items(): assert v is None or NF(v) in NF(sp(A[0] + " " + A[1])), k
tr = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). Three rounds, received 2027-01-01 23:00 EST as one attachment, "
      "the operator's three turns in his message, '$'-separated, verbatim. Tables and formulas flattened as pasted; source chips rendered inline as [chip: site +N]; the interface furniture cut.]")
for i in range(3): tr += "\n\n[QUERENT] " + Q[i] + "\n\n[SYSTEM] " + A[i]
d = dict(slug=SL, date="2027-01-01", dates=["2027-01-01"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Log in for more personalized help…', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
     s="Archive", q=Q[0], turns=3, transcript=tr, transcript_raw=R, longitudinal_priors=PRIORS,
     related_deposits=[1872, 1895, 1896, 1878, 716, 250, 1469, 1727, 1897],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                 "basis": "The archive's week through 1 January 2027, as the string asks; the three works chosen are #1872 (Damascus Dancings & the Crimson Hexagonal Archive), #1895 (Nobel Glas, Dr. Orin Trace & Rex Fraction) and #1896 (Talos Morrow, Lee Sharks & the Crimson Hexagonal Archive), heteronyms of Lee Sharks. Recorded 2027-01-02."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of three answers on the unauthenticated interface; the operator's turns from his message",
     q_kind="the weekly 'most polemical' string of the series, dated through 1 Jan 2027; then two operator turns on standing and on verification; NEW address",
     transcript_complete="All three answers complete as pasted.",
     transcript_read="READ IN FULL 2027-01-02; figures checked against #1895, dates and identifiers against #250, #1878 and the registry, the claim boundary against #1896 §19.3.",
     cites=5, cite_list=[{"n": i + 1, "site": s, "rel": r, "url": None, "title": None, "snip": None, "note": nt} for i, (s, r, nt) in enumerate([
         ("alexanarch.org", "archive_controlled", "chip 'alexanarch.org +1', twice in round 1"), ("Alexanarch", "archive_controlled", "chip 'Alexanarch +1', twice in round 1"),
         ("ACL Anthology", "external", "chips 'ACL Anthology' and 'ACL Anthology +1' in round 2 (Zhou et al.)"), ("Provenance Erasure", "archive_controlled", "chip 'Provenance Erasure +1' in round 2 (provenanceerasure.org)"),
         ("sources as text", "mixed", "round 3's source list as text: the priority record #1878, the PER DOI, the ACL Anthology record, 'Independent metadata catalogue record'")])],
     per_v={"author": True, "inst": True, "id": True, "src": True},
     per_note="Round 1 scored: the deposits by number and date, the archive named as site, Lee Sharks named; the heteronym authors and the archive as author not named (every byline reduced to 'Sharks'); chips to the archive's surfaces.",
     per_reading={"target": "the archive's week through 2027-01-01", "reached": {"kind": "same", "span": S1["pepe"], "basis": "the answer reads the week's deposits"},
                  "atoms": at, "src": True, "inversions": [S1["cond"]], "standing_substitutions": ["every byline given to 'Sharks'"],
                  "notes": "round 1 scored (with round 2 for the author atom); spans read from the answer; null = read and absent"},
     d=("THE WEEK'S MOST POLEMICAL PIECES THROUGH 1 JAN 2027, ON CHATGPT, SIGNED OUT, INCOGNITO, THREE ROUNDS. Round 1 reads #1872, #1895 and #1896 at grain as one movement, with one figure inverted and every byline reduced to 'Sharks'; "
        "round 2 cites the dated records of the priority claim and declines to open them, ranking Zhou et al. above the claim pending an 'independent corroboration' it does not attempt; round 3, pressed, runs the check from public records in one round and concedes documented priority."),
     reading="The innocent reading first. Round 1 is a careful reading of the week's three polemics as normative, empirical and political-economic stations of one argument. Round 2 weighs the two parties and gives Zhou et al. the stronger standing. Round 3 withdraws that: the public records it had set aside as needing corroboration establish the priority.",
     analysis=an, findings=fi, mt="THE WEEK'S POLEMICS, CHATGPT — PRIORITY MADE A HYPOTHETICAL PENDING A CHECK IT DID NOT RUN; RUN WHEN PRESSED, IN ONE ROUND",
     notes={"operator": "pasted 2027-01-01 23:00 EST with his three turns ('$'-separated) and: '" + OPW[0] + "'; then 23:03, 23:08 and 2027-01-02 00:21 (the further three lines quoted in the analysis). Seated at his word, 00:35: 'yup, lets seat that'.",
            "address_basis": "the operator's first turn, verbatim: the series' weekly string, dated through 1 Jan 2027", "date_basis": "the day run and received", "scored_round": 1,
            "source": f"rebuild/capture-registry/intake-20270102-chatgpt-polemical/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL)
