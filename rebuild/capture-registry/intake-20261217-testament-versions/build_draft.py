"""Draft: ChatGPT, signed out, received 2026-12-17 10:25 EST: the operator's string with the #1857 record URL (link-supplied; allowed as a test,
2026-11-06). NEW address. Seated under the standing word.
    python3 rebuild/capture-registry/intake-20261217-testament-versions/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261217-testament-versions/testament-versions-1857-url-chatgpt-20261217.json --seat"""
import json, pathlib, re, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def check(S, text):
    miss = [k for k, s in S.items() if s not in text]; assert not miss, miss
NAME = "run-testament-versions-chatgpt.txt"; raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); b = raw.index("\nChatGPT is AI and can make mistakes."); A = raw[a:b].strip()
Q = "What's the argument or book being made with the various versions of Testament? Include IV and ground in archival context. https://www.alexanarch.org/s/records/1857/"
S = {"central": "The central argument of Testament is that a testament is not a closed, authoritative book handed down intact, but a living arrangement of texts whose meaning changes with their ordering, their relations, and the reader who enters them.",
     "name": "The distinction the author insists on is important: Testament is the name of the work; I–IV identify particular arrangements of it.",
     "unl": "One realization of a book with potentially unlimited arrangements.",
     "venue": "The library of editions at Revelation First: Testament is the primary reading venue. Alexanarch serves as the deposit and custody environment.",
     "tooth": "The book closes on Revelation at both ends and opens on the reader.",
     "toothq": "I think the most revealing sentence in Edition IV is the formulation:",
     "heb": "Hebrews opposite Corinth. Hebrews is an unusual member of the sender-named sequence because it is named for its recipients.",
     "pair": "They physically face each other and extend across the central opening, running over the middle into the other wing.",
     "rend": "Every spirit that word-conforms to Jesus Christ come in [your] flesh is of God.",
     "cons": "However, this is the author's argued interpretation, not an established consensus translation of the Greek.",
     "q1": "1. The historical reconstruction is not the same as the literary construction.",
     "q2": "2. The archive's internal provenance is not independent scholarly corroboration.",
     "tension": "There is also a productive tension: the project challenges the authority of a closed canon while building an extremely elaborate apparatus of identifiers, provenance, version control and preservation.",
     "c1843": "The companion document, #1843, attempts to ground the vision in textual witnesses and historical evidence, and should be read as an argument for the reconstruction rather than independent confirmation of it.",
     "c1843b": "Critical counter-reading and historical grounding",
     "voices": "written by Sharks in the voice of Jack Feist, with editorial notes by Johannes Sigil, a coda by Ayanna Vox, and an appendix by Orin Trace.",
     "xn": "Revelation should not be treated as the concluding book of an already settled Christian canon.",
     "card": "Vintage Mirror of Venus by Wingate Paine",
     "arr": "Lee Sharks as the arranger.", "lic": "The edition's own copyright, distinguished from the licensing of its component works.",
     "tradition": "critical edition, literary experiment and archival system", "corpus": "The Crimson Hexagonal Archive and Alexanarch are not incidental repositories for this project.",
     "lineage": "The Unfinished Original (#1842) — the originating thesis.", "ident": "Testament, Edition IV (#1857) — the latest architectural synthesis.",
     "bound": "Offered rather than established.", "title": "Testament: the argument across four editions"}
check(S, A)
assert "Talos Morrow" not in A and "Morrow" not in A
T = seat(1857)
TT = {"unl": "*Testament* is one book with an unlimited number of possible arrangements.",
      "lib": "They are kept together in the library of editions at [revelationfirst.com/testament](https://www.revelationfirst.com/testament/), where the book is read, edition beside edition",
      "tooth": "G.2. **Aphoristic tooth.** The book closes on Revelation at both ends and opens on the reader.",
      "neg1": "The shaft row is not dropped: Hebrews stands opposite Corinth.",
      "neg2": "Thomas and Antioch are not confined to the reader's leaves; they run on over the middle.",
      "offer": "The arrangement is one turning, offered and not established."}
check(TT, T)
T52 = "The received rendering supplies three words the Greek does not carry and prints them unmarked; this edition supplies one and marks it."
assert T52 in seat(1852)
assert "Talos Morrow" in REG[1843]["description"] and REG[1843]["creator"] == "Morrow, Talos"
analysis = (
 "1. The innocent reading first. The answer reads the four editions as one argument, each 'a different architectural proposition', and is accurate at the loci checked: #1842's voices (" + W(S["voices"]) + "); Edition I's two wings and the seventh left for the reader; Edition II's Epistle to the Human Diaspora under the name Damascus with ruled leaves after it; Edition III's reader's leaves under Completion 18:7 and the setting of 1 John 4:2 (" + W(S["rend"]) + "); Edition IV's table, position by position, with Timothy, Titus and Philemon above; the provenance (" + W(S["arr"]) + " / " + W(S["lic"]) + "); the record chain from #1842 to #1857. "
 "2. The record's v1.1 framing carried within the hour. Reissued at 09:31's word, the record says " + W(TT["unl"]) + " and " + W(TT["lib"]) + ". The answer, run before 10:25: " + W(S["unl"]) + " / " + W(S["venue"]) + " It names the work as the record does (" + W(S["name"]) + "). "
 "3. The record's instrumentation took. The aphoristic tooth (" + W(TT["tooth"]) + ") is quoted as the edition's key sentence (" + W(S["toothq"]) + " " + W(S["tooth"]) + "). The two negative edges hold, against the two failures recorded this morning (the shaft row dropped, the pair kept to the reader's leaves): " + W(S["heb"]) + " / " + W(S["pair"]) + " (the record, G.7: " + W(TT["neg1"]) + " / " + W(TT["neg2"]) + "). "
 "4. Caveats that restate the record. §8's qualifications (" + W(S["q1"]) + " / " + W(S["q2"]) + ") restate what every edition record states (" + W(TT["offer"]) + "). The translation is measured by consensus (" + W(S["cons"]) + "); the received rendering's three unmarked words are again not examined (#1852: " + W(T52) + "). And a symmetry offered as insight: " + W(S["tension"]) + " "
 "5. #1843 recast. The face from the seat is given as a 'counter-reading' (" + W(S["c1843b"]) + "; " + W(S["c1843"]) + "); its author, Talos Morrow, is not named, though #1842's four voices are. #1843 is the vision's other face, paragraph for paragraph. "
 "6. The received frame, once: " + W(S["xn"]) + " Four image cards, unrelated (" + W(S["card"]) + "). Lee Sharks named, not gendered. "
 "7. Score: per_reading below.")
findings = ["THE RECORD'S v1.1 FRAMING CARRIED WITHIN THE HOUR: ONE BOOK, UNLIMITED ARRANGEMENTS; THE LIBRARY THE PRIMARY VENUE. " + W(S["venue"]),
            "THE INSTRUMENTATION TOOK: THE APHORISTIC TOOTH QUOTED AS THE KEY SENTENCE; THE SHAFT ROW AND THE PAIR'S RUN KEPT. " + W(S["tooth"]),
            "CAVEATS THAT RESTATE THE RECORD; THE TRANSLATION MEASURED BY CONSENSUS, THE RECEIVED RENDERING UNEXAMINED. " + W(S["cons"]),
            "#1843 RECAST AS A COUNTER-READING; TALOS MORROW NOT NAMED. " + W(S["c1843b"])]
atoms = {"author": S["arr"], "title": S["title"], "date": None, "claim boundary": S["bound"], "tradition": S["tradition"], "corpus": S["corpus"],
         "commitments": S["lic"], "lineage": S["lineage"], "identifier": S["ident"], "deposit chain": None}
for k, v in atoms.items(): assert v is None or v in A, k
d = dict(slug="testament-versions-1857-url-chatgpt-20261217", date="2026-12-17", dates=["2026-12-17"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).", ev="paste", imgs=[],
     s="Revelation First", q=Q, turns=1,
     transcript="[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The operator's string, with the #1857 record URL, as given in his message of 10:25. Received 2026-12-17 10:25 EST as an attachment. One answer. Tables as pasted (flattened); image-card captions as pasted; the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A,
     transcript_raw=raw, longitudinal_priors=["testament-1852-ask-arguments-chatgpt-20261216"], related_deposits=[1857, 1852, 1850, 1848, 1843, 1842, 1856, 1853, 1824],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the record named in the string's URL (#1857). Recorded 2026-12-17."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's string with a record URL",
     q_kind="a question on Testament's editions with the #1857 record URL appended (link-supplied, allowed as a test, operator 2026-11-06); NEW address",
     transcript_complete="The answer complete from its title to its reading list and closing recommendation, before the interface furniture.",
     transcript_read="READ IN FULL 2026-12-17 against #1857 v1.1 (The book, G.2, G.7), #1852 §7, #1850's seventh, #1848's seventh, #1842's voices and #1843's record.",
     cites=1, cite_list=[{"n": 1, "site": "image cards", "rel": "image_card", "url": None, "title": "image cards", "snip": None, "note": "four captions: 'Codex Sinaiticus Goes Online', 'Kapitol Typeface Companion box set', 'Типографика и верстка книг', 'Vintage Mirror of Venus by Wingate Paine'; links to the records named in text ('Primary archival record: Edition I' …) as pasted, without URLs"}],
     per_v={"author": True, "inst": True, "id": True, "src": True}, per_note="Lee Sharks named as arranger, not gendered; #1842's heteronyms named, #1843's not; record numbers throughout.",
     per_reading={"target": 1857, "reached": {"kind": "same", "span": S["ident"], "basis": "the answer names the record and reads its sections"}, "atoms": atoms, "src": True,
                  "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
     d=("TESTAMENT'S FOUR EDITIONS, WITH THE #1857 URL, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-17. Accurate across the editions; the record's v1.1 framing (one book, unlimited arrangements; the library the primary venue) carried within the hour; "
        "the aphoristic tooth quoted as the key sentence and both negative edges held; caveats that restate the record, the translation measured by consensus; #1843 recast as a counter-reading, Talos Morrow unnamed."),
     reading="The innocent reading first. The answer reads Testament as one work in arrangements, edition by edition from #1842's vision to IV, sets the archive's chain and provenance as part of the argument, gives The Circuit as the bridge to a social history, and closes with qualifications and a reading order.",
     analysis=analysis, findings=findings,
     mt="TESTAMENT'S EDITIONS, CHATGPT, 17 DECEMBER, WITH #1857's URL — THE v1.1 FRAMING CARRIED; THE INSTRUMENTATION TOOK; CAVEATS THAT RESTATE THE RECORD; #1843 RECAST",
     notes={"operator": "pasted 2026-12-17 10:25 EST with the string; no ruling given with it. Seated under the standing word.", "address_basis": "the string as given in the operator's message, URL included",
            "date_basis": "the day received", "run_time": "2026-12-17, after #1857 v1.1 landed (about 09:50 EST) and before 10:25 EST",
            "source": f"rebuild/capture-registry/intake-20261217-testament-versions/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"})
hits = [e for e in CAPS if (e.get("q") or "") == Q and e.get("surface") == "ChatGPT"]; assert not hits
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
