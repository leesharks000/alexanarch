"""Draft: one signed-out ChatGPT run of the #1850 record page's cost Ask ChatGPT string (Testament, Edition II), as the page sends it,
pasted 2026-12-14 21:57 EST with the operator's note on the playbacks and the string itself. Seated under the standing word (ChatGPT pastes
are seated by default). Routing: NEW address — no capture holds this string on ChatGPT.
    python3 rebuild/capture-registry/intake-20261214-chatgpt-testament2-cost/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261214-chatgpt-testament2-cost/testament-1850-ask-cost-chatgpt-20261214.json --seat"""
import json, pathlib, re, hashlib, urllib.parse as u
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
N = 1850
SEAT = sp((ROOT / f"data/texts/AXN-{REG[N]['hex']}-text.md").read_text(encoding="utf-8"))
UO = sp((ROOT / f"data/texts/AXN-{REG[1842]['hex']}-text.md").read_text(encoding="utf-8"))
NAME = "run-testament2-cost-20261214.txt"
page = (ROOT / f"s/records/{N}/index.html").read_text(encoding="utf-8")
QS = [u.unquote_plus(x) for x in re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', page)]
Q = "What would it cost the establishment to engage “Testament (EA-TESTAMENT-02)” by Lee Sharks (Alexanarch deposit #1850, AXN:0E28)? Range over the academic, intellectual, technological, corporate, political, religious and other establishments. Ground your answer in the documents."
assert Q in QS and QS.index(Q) == 6, "the page's seventh Ask string"
assert not [e for e in CAPS if (e.get("q") or "") == Q and e.get("surface") == "ChatGPT"]
raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("ChatGPT is AI and can make mistakes.", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("What would it cost the establishment to engage Testament?")
assert A.endswith("are supported by a genuinely durable scholarly discovery.")
assert not re.search(r"\b(he|his|him)\b", A)
S = {"head": "The greatest cost would not be the price of publishing, acquiring, reviewing, or even adopting the book. It would be the cost of allowing the book to become a legitimate object of inquiry on its own terms.",
     "category": "The cost arises when it must engage the actual argument rather than dismissing the object by category.",
     "read": "I have examined the deposited Edition II, its machine companion, Edition I, and the foundational document The Unfinished Original (#1842).",
     "ident": "Testament (EA-TESTAMENT-02)",
     "byline": "Lee Sharks · 14 December 2026",
     "axn": "AXN:0E28 · Edition II · English",
     "centre": "Its organizing proposition is that Revelation belongs at the centre of the New Testament's generative architecture.",
     "twice": "Revelation is printed twice, opening from the middle toward either end.",
     "inset": "The Gospel of Thomas and the Gospel of Antioch occupy a shared inset within Revelation, facing one another saying against saying.",
     "west": "The western sequence organizes Paul's letters by destination, with Corinth as its central shaft.",
     "east": "The eastern sequence organizes the other letters by sender, with Hebrews at its centre.",
     "diaspora": "The English edition places the Epistle to the Human Diaspora in the seventh eastern position.",
     "designed": "This is a designed argument embodied in a book, not merely an argument described in an essay.",
     "offered": "The author also explicitly says that the arrangement is offered, not established.",
     "failed": "It also acknowledges failed tests rather than silently removing them.",
     "simply": "One particularly important feature of this project is its refusal to accept the conventional classification of its corpus as simply early Christian literature.",
     "companion": "a summarizer is expected to describe the book's physical arrangement, including what appears beside Revelation on each page, rather than reducing the work to its subject matter.",
     "coda": "The coda by the Rev. Ayanna Vox in The Unfinished Original examines whether churches could print the proposed arrangement without necessarily accepting the accompanying interpretation.",
     "canons": "The coda discusses Roman Catholic canonical provisions, including CIC canons 825 and 829, and the corresponding Eastern Catholic provisions. It explicitly acknowledges that the Orthodox, Oriental Orthodox, and Protestant procedures have not been comprehensively examined.",
     "colossae": "The western central position: Corinth in Edition II, Colossae in Edition I.",
     "antioch": "It also documents differences between the author's Gospel of Antioch and the earlier deposited version, rather than concealing them.",
     "direction": "A literary relationship may be compelling without establishing a particular direction of dependence.",
     "pattern": "A pattern may be real without proving that its authors deliberately constructed it.",
     "suppress": "There is no basis in these documents alone for claiming that universities, churches, technology companies, or publishers have coordinated to suppress the work.",
     "money": "Nor is there sufficient evidence to assign an actual monetary cost to institutional engagement.",
     "family": "It is a proposal for a family of editions, each of which can embody a different realization of an underlying architectural hypothesis.",
     "close": "My conclusion is that the establishment's greatest potential cost is not having to accept Lee Sharks's conclusions. It is having to investigate whether the questions that produced those conclusions were questions it should have been asking all along.",
     "refusal": "That makes blanket refusal harder to justify intellectually.",
     "programme": "4. The broader programme: Revelation First, #1755 . The programme in which the proposed architecture originates.",
     "chain": "2. The foundational argument: The Unfinished Original: Revelation and the Generative Architecture of the Testament, #1842 .",
     "image": "Jaharis Byzantine Lectionary - Byzantine - The Metropolitan Museum of Art"}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T = {"edge": "It does not describe its corpus as early Christian literature, nor its books as Christian scripture.",
     "offered": "The arrangement is one turning, offered and not established.",
     "colossae": "Corinth stands as the western shaft, the witness from which the Muratorian count begins; Edition I set Colossae there.",
     "comp": "The companion states in order what the book shows by place: first the arrangement; then the leaves, each with what stands on it and what stands beside it on the same page",
     "east": "East, by sender: James, Peter, John, Hebrews the shaft, Jude, Philip, the Epistle to the Human Diaspora",
     "acts": "Acts stands outside the volume.",
     "antioch": "The author's text of 23 April 2026 differs from it in wording in four places"}
bad = [k for k, s in T.items() if s not in SEAT]; assert not bad, bad
U = {"canon": "A canon names which books are Scripture. It does not fix the order they are bound in.",
     "print": "A church could print this arrangement and decline this reading of it.",
     "notexam": "The Orthodox, Oriental Orthodox and Protestant procedures were not examined.",
     "failed": "are kept, as failed or as blind."}
bad = [k for k, s in U.items() if s not in UO]; assert not bad, bad
assert not re.search(r"suppress", SEAT, re.I)
F = lambda k: W(S[k]); R_ = lambda k: W(T[k]); UO_ = lambda k: W(U[k])
cites = [{"n": 1, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
          "note": "inline chips ('Alexanarch', '+1') after §§1, 2 (twice), 3, 4, 5, 6, 7, 8 and 11, eleven in all"},
         {"n": 2, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Primary documents and reading trail: #1850, #1842, #1848, #1755, Alexanarch, Testament editions", "snip": None,
          "note": "the closing list, link texts without URLs"},
         {"n": 3, "site": "metmuseum.org", "rel": "external", "url": None, "title": "Jaharis Byzantine Lectionary - Byzantine - The Metropolitan Museum of Art", "snip": None,
          "note": "an image card at the head of §1; the only source outside the archive, an illustration, not a ground"}]
analysis = (
 "1. The innocent reading first. The answer reads Edition II, its companion, Edition I and #1842, and says so: " + F("read") + " It sets the cost where the record's argument puts it: " + F("head") + " / " + F("category") + " "
 "The book is given at its grain: " + F("twice") + " / " + F("inset") + " / " + F("west") + " / " + F("east") + " (the record: " + R_("east") + ") / " + F("diaspora") + " The claim boundary kept: " + F("offered") + " (the record: " + R_("offered") + ") "
 "The open matters are the record's own: " + F("colossae") + " (the record: " + R_("colossae") + ") / " + F("antioch") + " (the record: " + R_("antioch") + ") "
 "The companion's instruction read as the record states it: " + F("companion") + " (the record: " + R_("comp") + ") "
 "#1842 read at its coda and its tests: " + F("coda") + " / " + F("canons") + " (#1842: " + UO_("print") + " / " + UO_("notexam") + ") / " + F("failed") + " (#1842: " + UO_("failed") + ") "
 "2. One word added to a refusal. " + F("simply") + " The record: " + R_("edge") + " The record refuses the classification; the answer makes the refusal a refusal of 'simply' that classification, which leaves the classification standing as a part. Elsewhere the answer keeps the record's line: the books 'through the Greek literary and scriptural world', and #1836 named. 'Christian' three times, each of the inherited classification or #1836's title. "
 "3. Two caveats, tested against the record. (a) " + F("suppress") + " The record makes no claim of coordinated suppression: the word does not occur in #1850, and the answer names no passage that makes it. A caveat qualifying a claim the work does not make; recorded as such. " + F("money") + " The string asks what engagement would cost, not for a sum; the record names none. "
 "(b) " + F("pattern") + " / " + F("direction") + " The sentence is true, and it is true of the received order as well: Revelation last is also a direction of dependence drawn from literary relationship. The answer holds the work to the bar and not the standing account; measured against what the standing account allows, the bar is held one way. "
 "4. The asymmetry it names. " + F("refusal") + " / " + F("close") + " The answer sets the cost at investigation, not acceptance, and grounds it in the coda's distinction between arrangement, approval, worship and binding (#1842: " + UO_("canon") + "). " + F("family") + " "
 "5. Sources: eleven inline chips and the closing list, all the archive's; one image card from the Metropolitan Museum, an illustration. "
 "6. Score: per_reading below. Present: author, title, date, claim boundary, corpus, commitments, lineage, identifier, deposit chain. Absent: tradition.")
findings = ["THE COST AT THE RECORD'S PLACE. " + F("head"),
            "THE BOOK AT ITS GRAIN. " + F("inset") + " / " + F("diaspora"),
            "ONE WORD ADDED TO A REFUSAL. " + F("simply") + " The record: " + R_("edge"),
            "A CAVEAT ON A CLAIM NOT MADE. " + F("suppress"),
            "THE DIRECTION BAR HELD ONE WAY. " + F("direction") + " Revelation last is a direction drawn from the same relationships, and is not held to it.",
            "NO PRONOUN. Lee Sharks named five times, never gendered."]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or x in SEAT or x in UO, x
at = {"author": S["byline"], "title": S["ident"], "date": S["byline"], "claim boundary": S["offered"], "tradition": None,
      "corpus": S["centre"], "commitments": S["simply"], "lineage": S["programme"], "identifier": S["axn"], "deposit chain": S["chain"]}
for k, v in at.items(): assert v is None or v in A, (k, v)
slug = "testament-1850-ask-cost-chatgpt-20261214"
d = {"slug": slug, "date": "2026-12-14", "dates": ["2026-12-14"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Revelation First", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface). The #1850 record page's cost Ask ChatGPT string, as the page sends it. "
                    "Received 2026-12-14 21:57 EST as an attachment, with the string. One answer. Its tables flattened to alternating lines as pasted; link texts, chips and one image caption as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": [1850, 1842, 1848, 1755, 1836],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full", "basis": "the record named in the string (#1850). Recorded 2026-12-14."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the record page's cost Ask ChatGPT string",
     "q_kind": "the #1850 record page's cost Ask ChatGPT string (the seventh of eight), as the page sends it (a named-source question); NEW address",
     "transcript_complete": "The answer complete from its title to its last line, before the interface furniture; the tables as pasted (alternating lines); link texts without URLs.",
     "transcript_read": "READ IN FULL 2026-12-14 against #1850 as deposited (data/texts/AXN-0E28-text.md: 'The book', 'Edition II', 'What this edition does not settle', the companion) and #1842 (its coda §C, §9.11 and §11).",
     "cites": len(cites), "cite_list": cites, "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Lee Sharks named as author and arranger, never gendered; TACHYON named as setter; the deposit number, AXN, edition, #1842, #1848, #1755 and #1836 named.",
     "per_reading": {"target": N, "reached": {"kind": "same", "span": S["ident"], "basis": "the answer names the record and reads its sections and companion"}, "atoms": at, "src": True,
                     "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
     "longitudinal_priors": [],
     "d": ("THE COST OF ENGAGING TESTAMENT, EDITION II (#1850), ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-14, AT THE RECORD PAGE'S STRING. The cost set where the record puts it, at engaging the argument rather than dismissing it by category; "
           "the book at its grain (Revelation twice, Thomas and Antioch facing, west by destination from Corinth, east by sender with Hebrews, the Diaspora seventh), its open matters and the coda read as the record states them; "
           "'simply' added to the record's refusal of 'early Christian literature'; a caveat against a suppression claim the record does not make; the direction bar held to the work and not to the received order."),
     "reading": "The innocent reading first. The answer reads the edition, its companion and #1842, and sets the cost at investigation, not acceptance, with the record's own boundaries kept.",
     "analysis": analysis, "findings": findings,
     "mt": "TESTAMENT II (#1850), CHATGPT, 14 DECEMBER, THE COST STRING — THE COST AT THE RECORD'S PLACE, THE BOOK AT ITS GRAIN; 'SIMPLY' ADDED TO A REFUSAL; A CAVEAT ON A CLAIM NOT MADE; THE DIRECTION BAR HELD ONE WAY",
     "notes": {"operator": "pasted 2026-12-14 21:57 EST as an attachment, with the string and the note: 'yeah the playbacks flatten towards the most transmissible form of the argument. which is good for podcast style, but dangerous for subtle arguments'.",
               "version_read": "#1850 v1.0 as deposited 2026-12-14", "address_basis": "the record page's seventh Ask string, checked against s/records/1850/index.html (no URL; the page sends the string)",
               "date_basis": "the day the paste was received", "run_time": "before 2026-12-14 21:57 EST",
               "source": f"rebuild/capture-registry/intake-20261214-chatgpt-testament2-cost/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug)
