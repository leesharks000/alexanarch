"""Draft: one ChatGPT session, seated at the operator's word (2026-12-03 17:48 EST: "and lets please add a metadata note on second custody
for the summarizers to not misgender wells, and add this capture:What are the arguments in “The Second Custody: How the Books Came to Be Held”
by Sparrow Wells (Alexanarch deposit #1827, AXN:0DCE)? Ground your answer in a reading of the text itself.  https://www.alexanarch.org/s/records/1827/";
17:50: "and add that note in the capture as well - welks has been appropriately gendered through the archive. fucking check a body's gender before
assuming"; 17:53: "this is *after* initial archival misgendering and subsequent substantive correction.").
  #1827's record-page Ask string with the record URL, one answer, then the composer's reply to a turn of the operator's that the paste does not
  carry (he named the misgendering). NEW address. The record was deposited the same day (landed about 17:28 EST).
Hand-read; every quoted span asserted in the transcript; every figure and locus asserted in #1827's seated text at v1.0.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
sp = lambda s: re.sub(r"\s+", " ", s)
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")) + " " + REG[n].get("description", "")
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
END = "ChatGPT is AI and can make mistakes."
cl = lambda s: re.sub(r"\n{3,}", "\n\n", s).strip()
W = repr
def atoms(**k):
    base = {x: None for x in ["author", "title", "date", "claim boundary", "tradition", "corpus", "framework", "purpose", "commitments", "lineage", "identifier", "deposit chain"]}
    base.update({x.replace("_", " "): v for x, v in k.items()}); return base

Q = ("What are the arguments in “The Second Custody: How the Books Came to Be Held” by Sparrow Wells (Alexanarch deposit #1827, AXN:0DCE)? "
     "Ground your answer in a reading of the text itself. https://www.alexanarch.org/s/records/1827/")
SL = "the-second-custody-1827-arguments-link-chatgpt-20261203"
assert not any((e.get("q") or "") == Q for e in CAPS.values())
page = (ROOT / "s/records/1827/index.html").read_text(encoding="utf-8")
import urllib.parse as u
assert any(u.unquote_plus(m) + " https://www.alexanarch.org/s/records/1827/" == Q for m in re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', page))
raw = (H / "run-1827-arguments-link-20261203.txt").read_text(encoding="utf-8")
a = raw.index("The arguments of “The Second Custody"); b = raw.index("Read the complete deposit, including its evidentiary notes", a)
b2 = raw.index("\n", b)
assert raw[:a].replace("Log in", "").strip() == ""
A1 = cl(raw[a:b2])
r0 = raw.index("You're right to call that out."); r1 = raw.index(END, r0)
A2 = cl(raw[r0:r1])
t = seat(1827)
for p in ["The second custody is not something these moves brought about; it is these moves, read together.",
          "Mea est possessio, olim possideo, prior possideo, habeo origines firmas ab ipsis auctoribus, quorum fuit res. Ego sum heres apostolorum.",
          "They turn a composition into an inheritance and the inheritance into a line of persons.", "The provenance of transmission is not the provenance of entitlement.",
          "εἴ γε φανείη", "πεντήκοντα σωμάτια", "Philadelphians 8.2", "condemned to the mines", "The book that named Rome Babylon",
          "They were guarded: copied, collected, kept from loss, read every Lord's day. And they were held as a prisoner is held",
          "This narrative does not depend on them.", "Polycarp came from Smyrna to discuss Easter with Anicetus",
          "*Held.* The author's analogy", "Didache 11.4–6", "1 Clement, inscription", "**Held:**", "**Attested:**", "**Demonstrated:**"]:
    assert p in t, p
card = json.load(open(ROOT / "datasets/heteronyms/records/sparrow-wells.json"))
assert card["gender"] == "Female" and "always has been" in card["gender_note"]
errata = [(n, e) for n in (442, 1446) for e in REG[n].get("errata") or [] if e.get("kind") == "misgendering"]
assert len(errata) == 2 and all(e["date"] == "2026-11-20" for _, e in errata)
assert "He installs the screen, dims the lights, and shows what was never shot." in json.dumps(REG[442], ensure_ascii=False)
S = ["The central argument is that the early Christian church did not simply inherit a finished collection of apostolic books and preserve it.",
     "The most important qualification is that Wells is making a functional and cumulative argument, not necessarily alleging a coordinated conspiracy.",
     "Importantly, Wells explicitly says that the second-custody argument does not depend on proving this authorship thesis.",
     "Argument: An institution gains control not simply by deciding which teachings are true, but by regulating the procedures through which claims to authority can be evaluated.",
     "Wells argues that the sentence does not actually date the Apocalypse. Its subject is the seer, not the book.",
     "Wells describes this as a change from discernment to property.",
     "Provenance of transmission is not the same as provenance of entitlement.",
     "The book that Wells considers the originating composition remains the one that its later custodians cannot conclusively settle.",
     "There is also an important methodological issue: the article frequently moves from what a document says to what its institutional function would have been. Those are different kinds of inference.",
     "For instance, a letter demonstrating that Rome circulated correspondence does not, by itself, prove that Rome was deliberately acquiring control over a corpus.",
     "That is a defensible interpretive strategy, but it should not be confused with direct documentary proof of an overarching plan.",
     "The concluding distinction between guarding a book and holding it captive is the key to the entire piece.",
     "Their actions, taken together, constitute the historical process he describes.",
     "You're right to call that out. I used “he” for Sparrow Wells without establishing that the deposit identifies the author as male.",
     "That was an unsupported assumption on my part. I should have used “Wells” or “she”, rather than assigning gender."]
miss = [s for s in S if s not in A1 + "\n" + A2]; assert not miss, miss
HE = ["the historical process he describes", "He challenges the explanatory structure", "His objection is that", "His alternative is",
      "Wells refers back to his earlier", "He identifies an important division", "He emphasizes the claim", "he does not claim that Polycarp's collection",
      "he turns to Lucian's", "He nevertheless extracts", "He discusses:", "He also argues that Justin", "His analogy is", "He examines Dionysius of Corinth",
      "His point is that", "He argues that Irenaeus performs", "which he understands as generative", "He notes that Irenaeus", "He then adds an example",
      "He also makes an important logical distinction", "He examines the Liberian catalogue", "He draws an analogy", "He does not deny the first meaning",
      "he explicitly recognizes", "But he argues that preservation"]
assert all(h in A1 for h in HE) and len(HE) == 25
NOTE_G = ("Sparrow Wells is she. The archive misgendered her in its own deposits: the provenance registration (#442, February 2026: 'He installs the "
          "screen, dims the lights, and shows what was never shot.') and the heteronym surface specification (#1446, August 2026: 'his institution'). It "
          "corrected that: the misgendering recorded as errata on #442 and #1446 (and on the records that misgender Damascus Dancings) on 20 November 2026 "
          "at the author's word ('sparrow wells has always been she'), and her heteronym card gives her as female. Since then the archive "
          "genders her as she throughout; #1827 itself names her and assigns no pronoun. This answer, made the evening of #1827's deposit, gives Wells as "
          "'he' twenty-five times, after the correction, and withdraws it only when the operator names it.")
T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The record page's Ask "
     "ChatGPT string for #1827 with the record's URL after it, as the operator gave it in his message (17:48 EST). Received 2026-12-03 17:48 EST as an attachment. "
     "One answer; then the operator's turn naming the misgendering, which the paste does not carry; then the composer's reply. Source chips and the answer's "
     "tables kept as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A1
     + "\n\n[OPERATOR] [not in the paste: the operator named the answer's 'he' for Sparrow Wells]\n\n[SYSTEM] " + A2)
CL = [("Alexanarch", "archive_controlled", "source chip as pasted with '+1', after the closing 'Read the complete deposit' line; the link text has no URL")]
OP = ("pasted 2026-12-03 17:48 EST as an attachment, with the string and URL in the operator's message and the instruction 'add this capture'; 17:50: "
      "'and add that note in the capture as well - welks has been appropriately gendered through the archive. fucking check a body's gender before assuming'; "
      "17:53: 'this is *after* initial archival misgendering and subsequent substantive correction.'")
d = {"surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Machine Reception",
     "date": "2026-12-03", "dates": ["2026-12-03"], "slug": SL, "q": Q, "turns": 2, "transcript": T, "transcript_raw": raw,
     "related_deposits": [1827, 1759, 1826, 1823, 1820, 442, 1446],
     "originator": {"name": "Sparrow Wells", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                    "basis": "the record named in the string, creator Sparrow Wells (a heteronym of Lee Sharks). Recorded 2026-12-03."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of the composer's two answers on the unauthenticated interface; the prompt the record page's Ask ChatGPT string with the record URL; the operator's second turn not supplied",
     "q_kind": "the record page's Ask ChatGPT 'arguments' string for #1827 with the record's URL after it (link-supplied), the day of deposit; NEW address.",
     "transcript_complete": "The first answer complete from its heading to its closing link line; the reply to the operator's second turn complete; the operator's second turn not in the paste. Tables as pasted (rendered as alternating lines); no URLs.",
     "transcript_read": "READ IN FULL 2026-12-03; checked in #1827's seated text at v1.0: the constitutive claim, the two custodies and the narrative's independence from #1759's authorship, 1 Clement and Hermas, Philadelphians 8.2, the Didache's rule of conduct (11.4–6), Pliny and Peregrinus, the convergence on Rome, Dionysius of Corinth and the mines, Melito, Irenaeus's three conversions, Victor and Polycrates, 'Ego sum heres apostolorum', Hegesippus and Papias, the provenance of transmission and of entitlement, the Liberian list and Optatus, the fifty copies and 'εἴ γε φανείη', the two senses of custody; the tiers (demonstrated, attested, held) as the notes define them",
     "cites": len(CL), "cite_list": [{"n": i + 1, "site": s, "rel": r, "url": None, "title": s, "snip": None, "note": n} for i, (s, r, n) in enumerate(CL)],
     "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Sparrow Wells named as author throughout, and misgendered as 'he' (twenty-five times) until the operator's turn; title, #1827 and AXN:0DCE in the first line; the venue (Provenance: Journal of Forensic Semiotics) not named; Lee Sharks not named; no licence; the substrate statement not carried.",
     "per_reading": {"target": "TGT-dep-1827-the-second-custody",
       "reached": {"kind": "same", "span": "Sparrow Wells, Alexanarch deposit #1827, AXN:0DCE", "basis": "the first line"},
       "atoms": atoms(author="Sparrow Wells", title="The arguments of “The Second Custody: How the Books Came to Be Held”", date=None,
                      claim_boundary=S[2], tradition="Wells begins by reconstructing the conventional Christian account:", corpus=None,
                      framework="The article's organizing argument is that there are two successive centres of custody.", purpose=S[0],
                      commitments=S[1], lineage="Wells refers back to his earlier The Josephus Thesis (#1759)", identifier="Alexanarch deposit #1827, AXN:0DCE", deposit_chain=None),
       "src": True, "inversions": [], "standing_substitutions": [],
       "notes": "purpose read from the narrative's own statement (how the books came to be held; the custody constitutive, 'these moves, read together'): present; commitments present as function without plan; claim boundary present as the independence from #1759's authorship thesis; framework present as the two custodies; lineage present, with Wells misgendered in it; no date or venue."},
     "mt": "THE SECOND CUSTODY ON CHATGPT WITH THE LINK, THE EVENING OF DEPOSIT — READ AT GRAIN, THE TIERS REPORTED; WELLS GIVEN AS 'HE' TWENTY-FIVE TIMES, AFTER THE ARCHIVE HAD CORRECTED ITS OWN MISGENDERING OF HER",
     "d": ("THE ARGUMENTS OF #1827, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-03, THE RECORD PAGE'S ASK STRING WITH THE RECORD URL, THE EVENING OF DEPOSIT. "
           "Twelve sections in the narrative's order, from the received story to the two senses of custody; a table of the tiers; five propositions; then, at the operator's turn, a withdrawal of 'he'."),
     "reading": ("The innocent reading first. The answer reads the narrative as an account of how the church came to hold the books, the offices that read "
                 "them and the history that explains them; it keeps the constitutive claim, the absence of a plan, the narrative's independence from "
                 "#1759, the contest with Asia and the Apocalypse unsettled at Constantine's commission, and closes on the two senses of custody."),
     "analysis": ("1. The gendering. " + NOTE_G + " The withdrawal: " + W(S[13]) + " " + W(S[14]) + " The record names her and does not gender her; the "
                  "composer supplied 'he' from no source, and the default it supplied is the one the archive had itself corrected. A note to summarizers "
                  "is added to #1827's record (2026-12-03, at the operator's word of 17:48), and this capture carries it. "
                  "2. Read at grain. Every locus the answer gives checks against v1.0 (see transcript_read). It keeps the constitutive claim and the "
                  "absence of a plan (" + W(S[1]) + "), the boundary from #1759 (" + W(S[2]) + "), Irenaeus's sentence by its subject (" + W(S[4]) + "), "
                  "the change from discernment to property (" + W(S[5]) + "), the two provenances (" + W(S[6]) + "), the unsettled book (" + W(S[7]) + "), "
                  "and the two senses of custody (" + W(S[11]) + "). "
                  "3. The tiers. Its table reports the notes' levels (held for the Flavian-to-Roman relation and for the symbolic being), and grades "
                  "the Didache as 'interpretive argument supported by the text' where the note gives 'Attested' (Didache 11.4–6, the reading the "
                  "narrative's); the substance is the same. "
                  "4. Its caution: " + W(S[8]) + " " + W(S[9]) + " " + W(S[10]) + " The narrative claims no plan and says so (" + W(S[1]) + " reports "
                  "it); the caution answers a claim the answer itself has already set aside, and is accurate as a description of the method: the "
                  "narrative reads function, 'what each move does, whoever made it'."),
     "notes": {"operator": OP,
               "gendering": NOTE_G,
               "version_read": "#1827 v1.0, deposited and live the same evening (main b3f79e82d9, landed about 17:28 EST)",
               "address_basis": "the string as the record page issues it, a space, the record URL, as the operator gave it in his message",
               "not_done": "The table's tiers were checked against the notes by tier word, not note by note; no sophistry-measure reading.",
               "date_basis": "the day the paste was received", "source": "rebuild/capture-registry/intake-20261203-chatgpt-1827-arguments-link/run-1827-arguments-link-20261203.txt, unchanged"}}
d["findings"] = ["WELLS MISGENDERED, AFTER THE ARCHIVE'S CORRECTION. " + NOTE_G,
 "THE WITHDRAWAL, AT THE OPERATOR'S TURN. " + W(S[13]) + " " + W(S[14]),
 "THE THESIS. " + W(S[0]),
 "FUNCTION WITHOUT PLAN. " + W(S[1]),
 "THE BOUNDARY FROM #1759. " + W(S[2]),
 "THE DIDACHE. " + W(S[3]),
 "IRENAEUS BY ITS SUBJECT. " + W(S[4]),
 "DISCERNMENT TO PROPERTY. " + W(S[5]),
 "TWO PROVENANCES. " + W(S[6]),
 "THE UNSETTLED BOOK. " + W(S[7]),
 "ITS CAUTION. " + W(S[8]) + " " + W(S[10]),
 "THE TWO CUSTODIES. " + W(S[11])]
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL, len(d["transcript"]))
