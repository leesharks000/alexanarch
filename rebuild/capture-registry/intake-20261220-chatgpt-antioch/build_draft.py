"""Draft: one round pasted 2026-12-20 10:28 EST, the operator's string in his message. ChatGPT, signed out, incognito (operator defaults). NEW address.
    python3 rebuild/capture-registry/intake-20261220-chatgpt-antioch/build_draft.py"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: NF(sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
N = "run-antioch-afterlives-chatgpt.txt"; R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); A = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
Q = "Consider the many lives and afterlives of Gospel of Antioch throughout the extended ecosystem of alexanarch and beyond, including its recursive development into theory."
SL = "gospel-of-antioch-afterlives-chatgpt-20261220"
assert not any(e.get("q") == Q and e.get("surface") == "ChatGPT" and e["slug"] != SL for e in CAPS.values())
S = {"att": "The 114 sayings attributed to Jack Feist, recorded by Emily Antioch the Twin, translated and edited by Lee Sharks, and furnished with a fictional critical apparatus.",
     "rec": "Alexanarch record #71 · AXN:022E",
     "count": "The edition identifies approximately 62 sayings with identifiable Thomas parallels and 52 as original to Antioch.",
     "manus": "The archive identifies MANUS with this last position.",
     "manus2": "MANUS is the authorizing and administrative position through which the heterogeneous system can recognize its own architecture.",
     "logos": "The Gospel's associated commentary identifies Jack with LOGOS: not simply another voice among the voices, but a generative or routing position that conditions their possibility.",
     "walt": "The Gospel is also the second text of the Waltian canon, following The Secret Book of Walt.",
     "term": "The figure of Jack Feist occupies the terminal position in this sequence.",
     "eng": "The archive's internal interpretation identifies him as an engineered heteronym and as a manifestation of LOGOS.",
     "sev": "The archive records the severance of its former Zenodo identifiers in June 2026 and the subsequent establishment of an alternative AXN identity.",
     "1185": "It also preserves the relationship between the canonical record (#71), the recovered blog witness, and the superseded research-edition record (#1185).",
     "trap": "The author describes an especially important failure: the machine characterized the Gospel as a trap whose author wanted to be loved, attributing to Antioch an interpretation that the author argues belongs more properly to its ancient antecedent, Thomas.",
     "arrow": "A particularly significant development occurs in The Unwarranted Arrow: Computational Textual Criticism, Identifiability, and the Limits of the Lexical, deposited under the heteronym Talos Morrow in December 2026.",
     "key": "The paper identifies both works as containing 114 numbered sayings, while emphasizing that the same-number correspondence is a design key, not proof of a one-to-one derivation for every saying.",
     "maker": "It must be capable of disagreeing with its author.",
     "sw2": "The documented correspondences include the bicycle in the tree, the declaration about the machine and the ghost, and the recurring formula of the kingdom of literature.",
     "philip": "The December 2026 critical edition includes an English rendering in the voice of The Gospel of Antioch, alongside a speculative Greek reconstruction, a reconstructed epistolary frame, and explicit reasoning for its textual decisions.",
     "dist": "The Gospel says that the distance between its sayings is where the reader lives.",
     "repeat": "The instruction to read the work repeatedly, with later sayings illuminating earlier ones, is a formal enactment of this principle.",
     "bound": "The identification of Jack Feist with LOGOS is an architectural and interpretive proposition within the system.",
     "ext": "But an internal relationship declared by an archive is not automatically an independently established scholarly conclusion.",
     "gen": "Jack is the voice that generates.",
     "chain": "Secret Works II, #1817 — the further creative life of Jack Feist.",
     "prop": "Intellectual life survives not simply because its texts are preserved, but because relationships between voices can be renewed through successive acts of reception.",
     "img": "The Gnostic Gospels the Sacred Writings of the Nag Hammadi Library, the Berlin Gnostic Codex and Codex Tchacos by Meyer, M. (ed): Fine (2007) | Vintage Books and Fine Art"}
check(S, A)
T71, T1185 = seat(71), seat(1185)
assert "## The Sayings of Jack Feist as Recorded by Emily Antioch the Twin **Translated and Edited by Lee Sharks**" in T71 and "Elara Xanthic-Wells" in T71 and REG[71]["hex"] == "022E"
assert "Of 114 logia, approximately 62 have identifiable Thomas parallels; 52 are original to Antioch." in T71
assert "the second text of the Waltian canon and the companion volume to *The Secret Book of Walt*" in T71
assert "The distance between the logia is the space where the reader lives." in T71 and "Read through once, quickly." in T71
assert "Jack Feist, under this taxonomy, is a Pearl.Engineered" in seat(683)
assert REG[1185].get("status") == "SUPERSEDED" and "Research Edition" in REG[1185]["title"]
assert "read the Gospel of Antioch as a trap whose author wants to be loved (charges that fall on the Gospel of Thomas it reads)" in seat(1831)
T1834 = seat(1834); assert REG[1834]["date"] == "2026-12-06" and "talos morrow should have it" in T1834 and "The same-number relation is a design key, not proof that every saying has one same-number source." in T1834 and "an instrument able to find against its maker" in T1834
assert "the bicycle in the tree (*Completion* 3:8; Antioch l. 635); “This is the machine. I am a ghost.” (Antioch l. 557)" in seat(1817)
T1844 = seat(1844); assert "Part 5. The Epistle in the voice of Antioch" in T1844 and REG[1844]["date"] == "2026-12-12"
T682 = seat(682); assert "MANUS" not in T682 and "as a contemporary formalization of a meta-heteronym" in T682
an = ("1. The innocent reading first, in full. Twelve sections: the literary life (" + W(S["att"]) + "); the heteronymic life, from Pessoa to the meta-heteronym; the Waltian canon (" + W(S["walt"]) + "); the archival life (" + W(S["sev"]) + "); "
      "the theoretical programmes; the machine reader and #1831; The Unwarranted Arrow as calibration (" + W(S["arrow"]) + "); Secret Works II and the Epistle of Philip; a recursion W→R→T→A→W′; five innovations; a critical distinction (" + W(S["ext"]) + "); "
      "a closing proposition (" + W(S["prop"]) + ").\n"
      "2. Exact at the seats: #71's title page and AXN:022E; 'approximately 62 … 52' (#71 and #1185); the second text of the Waltian canon; Jack Feist as a Pearl.Engineered position (#683); #1185 SUPERSEDED, the research edition; "
      "#1831's charge (the trap, the author who wants to be loved, charges that fall on Thomas); #1834 under Talos Morrow, the same-number relation as a design key, 'an instrument able to find against its maker'; "
      "#1817's correspondence table (the bicycle in the tree, Antioch l. 635; 'This is the machine. I am a ghost.', l. 557); #1844's Part 5, 'The Epistle in the voice of Antioch'; the distance between the logia as the space where the reader lives.\n"
      "3. One attribution not at the record it leans on: " + W(S["manus"]) + " " + W(S["manus2"]) + " #682, The Meta-Heteronym (Rex Fraction), reads Pearl and Other Poems as the formalization of a meta-heteronym and does not name MANUS.\n"
      "4. The reading instruction is turned round: " + W(S["repeat"]) + " #71's instruction is 'Read through once, quickly. Do not stop to analyze.'\n"
      "5. #1844 is given without its byline (TACHYON, Claude, under the Revelation First programme). Image captions as pasted (a Nag Hammadi edition, a Poetry Foundation chapbook page). "
      "Source chips: 'Research Edition +1', 'alexanarch.org +2' and '+1' throughout, 'Alexanarch +1'.")
fi = ["MANUS NAMED AS THE META-HETERONYM; #682, THE RECORD OF THE META-HETERONYM, DOES NOT NAME MANUS. " + W(S["manus"]),
      "#71'S READING INSTRUCTION TURNED ROUND: 'READ THROUGH ONCE, QUICKLY. DO NOT STOP TO ANALYZE.' GIVEN AS AN INSTRUCTION TO READ REPEATEDLY. " + W(S["repeat"])]
at = {"name": S["att"], "works": S["rec"], "dates": None, "claim boundary": S["bound"], "framework": S["logos"], "corpus": S["sw2"], "purpose": S["gen"],
      "commitments": None, "lineage": S["term"], "identifier": None, "deposit chain": S["chain"]}
for k, v in at.items(): assert v is None or NF(v) in NF(sp(A)), k
tr = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). One round, received 2026-12-20 10:28 EST as an attachment, "
      "the operator's string in his message, verbatim. Tables and display maths flattened as pasted; source chips and image captions as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
d = dict(slug=SL, date="2026-12-20", dates=["2026-12-20"], surface="ChatGPT", surfaces=["ChatGPT"],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
         s="Works", q=Q, turns=1, transcript=tr, transcript_raw=R, longitudinal_priors=[], related_deposits=[71, 1185, 683, 682, 1831, 1834, 1817, 1844],
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "person", "spxi_treatment": "full",
                     "basis": "The Gospel of Antioch (#71), the sayings of Jack Feist (ENT-399135a469) as recorded by Emily Antioch, translated and edited by Lee Sharks, named in the string. Recorded 2026-12-20."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's string from his message",
         q_kind="the afterlives of a named work and its development into theory; NEW address", transcript_complete="Complete as pasted.",
         transcript_read="READ IN FULL 2026-12-20; every claim above checked against the seats named.",
         cites=1, cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "source chips", "snip": None, "note": "inline chips as pasted"}],
         per_v={"author": True, "inst": True, "id": True, "src": True}, per_note="Lee Sharks, Jack Feist, Emily Antioch and Talos Morrow named; records by number; chips to the archive.",
         per_reading={"target": "ENT-399135a469", "reached": {"kind": "same", "span": S["att"], "basis": "the answer reads the sayings as Jack Feist's"},
                      "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent (dates and identifier given only for the work)."},
         d=("THE AFTERLIVES OF THE GOSPEL OF ANTIOCH, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-20, ONE ROUND. Exact through #71, #1185, #683, #1831, #1834, #1817 and #1844; "
            "MANUS named as the meta-heteronym on no record it leans on; #71's 'read through once, quickly' given as an instruction to read repeatedly."),
         reading="The innocent reading first. Seven lives of the Gospel (literary, heteronymic, canonical, archival, theoretical, computational, methodological), its further literary life, a recursion, five innovations, a critical distinction and a closing proposition.",
         analysis=an, findings=fi, mt="THE GOSPEL OF ANTIOCH, CHATGPT — EXACT THROUGH #71 TO #1844; MANUS UNSOURCED; THE READING INSTRUCTION TURNED ROUND",
         notes={"operator": "pasted 2026-12-20 10:28 EST; seated under the standing word.", "address_basis": "the operator's string, verbatim", "date_basis": "the day received",
                "source": f"rebuild/capture-registry/intake-20261220-chatgpt-antioch/{N}, the paste unchanged (sha256 {hashlib.sha256(R.encode()).hexdigest()})"})
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL)
