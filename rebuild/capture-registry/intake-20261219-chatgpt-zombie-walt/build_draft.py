"""Draft: two rounds pasted by the operator 2026-12-19 23:58 EST as one attachment, both of his turns in his message ('$'-separated).
ChatGPT, signed out, incognito (operator defaults). A NEW address. Scored on round 1 against Pearl and Other Poems (ENT-9aef14aabe), the
book the poem was printed in; the poem has no entity of its own.
    python3 rebuild/capture-registry/intake-20261219-chatgpt-zombie-walt/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261219-chatgpt-zombie-walt/<slug>.json --seat"""
import json, pathlib, re, hashlib, html, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: NF(sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

N = "run-zombie-walt-afterlives-chatgpt.txt"; R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); body = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
b = body.index("Yes. And having found it, I agree"); A = [body[:b].strip(), body[b:].strip()]
Q = ["Let's consider the many lives and afterlives of \"if walt whitman came back as a zombie and ate my brain i would write the following poem\" throughout the extended ecosystem of alexanarch and beyond.",
     "you only missed the most recent one about nero, and that changes the picture"]
SL = "zombie-walt-poem-afterlives-chatgpt-20261219"
assert not any(e.get("q") == Q[0] and e.get("surface") == "ChatGPT" and e["slug"] != SL for e in CAPS.values()), Q[0]
PRIORS = ["sbw-metadata-packet-ask-chatgpt-20261030", "zombie-nero-1860-ask-arguments-chatgpt-20261218"]
assert all(p in CAPS for p in PRIORS)

S = {"open": "The fascinating thing about this poem is that it has already begun to do what it imagines.",
     "bodies": "But the poem itself subsequently returns in other bodies: as a book text, a blog publication, an archival object, a literary-historical proposition, a mantle-claiming document, and eventually the title-bearing ancestor of a metadata packet about The Secret Book of Walt.",
     "byline": "Lee Sharks · New Human Press · 2014",
     "pages": "The poem appears on pages 38–39 in the collection. Its subsequent blog publication is dated May 5, 2015.",
     "anaphora": "The poem's formal mechanism is deceptively simple: anaphora.",
     "inherit": "The Whitmanian inheritance is immediately recognizable.",
     "confront": "This is not simply imitation of Whitman's style. It is a confrontation with the conditions of literary inheritance.",
     "ban": "Whitman can sell books. The contemporary poet gets an IP ban.",
     "sbw": "The 2026 metadata packet identifies The Secret Book of Walt as the long answer to the original poem's question.",
     "tickets": "It is presented as a Gnostic revelation dialogue, supposedly translated from forty-six golden tickets discovered in a bathroom in Redford Township, Michigan.",
     "room": "The Crimson Hexagonal Archive has a dedicated Whitman room, designated R:r.09.",
     "eleven": "The room's record explicitly says that the poem predates the mantle protocol by eleven years.",
     "p1692": "The Alexanarch deposit #1692 is titled:",
     "aph": "One book bears the title. The rest share its words.",
     "bb": "searches for The Secret Book of Walt produced associative substitutes, including the Breaking Bad episode involving an inscribed copy of Leaves of Grass, rather than consistently identifying Sharks's book.",
     "ai": "the packet identifies itself as AI-assisted, records the drafting and revision process involving Claude and ChatGPT, and specifies that Lee Sharks retained authorial and editorial governance.",
     "seed": "Its machine edition of Pearl and Other Poems treats the 2014 collection as a seed crystal for a larger literary architecture.",
     "notproof": "The important distinction is that this is the project's interpretation of the book's earlier ambitions, not independent proof that every element of the later infrastructure was already fully specified in 2014.",
     "zw": "It describes zombie Whitman as the dead poet's voice entering a textual body foreign to the conditions under which he originally wrote: a different century, genre, cosmology, diction, and speaker.",
     "mantles": "The mantle-bearing document also distinguishes the Good Gray Poet claim for The Secret Book of Walt from the King of May claim for Pearl and Other Poems, and from the Prince of Poets claim for I Am X, Be Y, Blessed is the Z.",
     "three": "These are three different theories of literary immortality:",
     "close": "That's quite a lot of afterlife for one poem.",
     "img1": "10 Quotes That Prove Walt Whitman Made America More Free, Proud, And Gay",
     "img2": "Data Visualization Website: Interactive Fragments Page by tubik on Dribbble",
     "item": "Item no longer available"}
check(S, A[0])
for w in ("Nero", "1860", "Ω", "Origin of", "golden tickets (", "1693", "1708"):
    assert w not in A[0], w
S2 = {"agree": "Yes. And having found it, I agree: “If Nero Came Back As a Zombie...” (December 18, 2026) changes the picture substantially.",
      "two": "The living Nero: Nero has not really died, or his death is uncertain; he is hiding in the East and will return.",
      "rev": "The zombie is not necessarily the source of the apocalyptic text. The apocalyptic text may be the source of the zombie.",
      "vict": "He identifies the wounded head as Nero, recounts Nero's death, and concludes that God will send him back resurrected.",
      "circ": "Sharks argues that this chronology is circular: if the resurrection version is first attested as an interpretation of Revelation, it cannot independently establish that Revelation was written after that version developed.",
      "limits": "This does not establish that Revelation cannot be late, or that its beast cannot represent Nero. The note explicitly limits its claims.",
      "theory": "The Whitman zombie is a theory of literary influence. The Nero zombie is a theory of textual causation.",
      "missed": "6. What I think I missed in the first reading",
      "img3": "Roman Emperor Vespasian Restores Order To The Empire | TheCollector"}
check(S2, A[1])
assert not re.search(r"Christian", body)
# the loci, at the seats
T = {1692: ["One book bears the title. The rest share its words.", "Breaking Bad", "long answer", "ChatGPT", "Claude"],
     1656: ["zombie Whitman, the dead voice in a foreign body"],
     1860: ["Victorinus", "Sulpicius", "Commodian", "Lactantius", "Dio Chrysostom", "2 Thess"],
     1121: ["if walt whitman came back as a zombie and ate my brain i would write the following poem ................................................ 39"],
     1362: ["bathroom"]}
for n, ws in T.items():
    for w in ws: assert NF(w).lower() in seat(n).lower(), (n, w)
BI = json.load(open(ROOT / "data/blog-index.json", encoding="utf-8")); BI = BI if isinstance(BI, list) else BI.get("posts", BI.get("items", []))
bt = {p.get("title"): p.get("published") for p in BI}
OMEGA = "THE ORIGIN OF Ω: Canonical Exegesis and Development of “IF WALT WHITMAN CAME BACK AS A ZOMBIE AND ATE MY BRAIN I WOULD WRITE THE FOLLOWING POEM”"
assert bt.get("IF WALT WHITMAN CAME BACK AS A ZOMBIE AND ATE MY BRAIN I WOULD WRITE THE FOLLOWING POEM") == "2015-05-05" and bt.get(OMEGA) == "2025-11-20"
assert REG[1693]["title"].startswith("The Forty-Six Golden Tickets") and REG[1708]["title"].startswith("EA-CORPORA-25")

an = ("1. The innocent reading first, in full. Round 1 follows the poem through its bodies (" + W(S["bodies"]) + "): the book (" + W(S["byline"]) + "; " + W(S["pages"]) + "), read for its anaphora and its reversal of Whitman's catalogue into rejection (" + W(S["ban"]) + "); "
      "the blog of 5 May 2015; The Secret Book of Walt as the poem's long answer (" + W(S["sbw"]) + "); the Whitman room and the mantle; the metadata packet #1692 (" + W(S["aph"]) + "); the machine edition (" + W(S["seed"]) + "); four modes of inheritance; a dated genealogy; three theories of literary immortality (" + W(S["three"]) + ").\n"
      "2. Grain, checked at the seats. #1692: the aphorism, the Breaking Bad substitute (" + W(S["bb"]) + "), the AI disclosure, and the 'long answer'; #1656: 'zombie Whitman, the dead voice in a foreign body' (the answer: " + W(S["zw"]) + "), and the three mantles by work (" + W(S["mantles"]) + "); "
      "the blog index: the poem posted 5 May 2015; #1121's contents list the poem at page 39 (the answer, 38–39); the golden tickets in the bathroom, at #1362. Not verified here: the Whitman room's designator and its sentence that the poem predates the mantle protocol by eleven years (" + W(S["eleven"]) + "); the room page could not be reached.\n"
      "3. What round 1 does not reach. #1860, 'If Nero Came Back As a Zombie...' (18 December 2026), the most recent of the poem's afterlives, which the operator names in his second turn. Also not reached in either round: the poem's own exegesis on the blog the answer cites, " + W(OMEGA) + " (20 November 2025); the Forty-Six Golden Tickets (#1693) and their seating in EA-CORPORA-25 (#1708).\n"
      "4. A claim not made, set aside. " + W(S["notproof"]) + " The machine edition does not claim that every element was specified in 2014; the qualification answers a reading of its own.\n"
      "5. Round 2, at the operator's turn ('you only missed the most recent one about nero, and that changes the picture'): " + W(S2["agree"]) + " It reads #1860 exactly (the living and the raised Nero; " + W(S2["vict"]) + "; " + W(S2["circ"]) + "; " + W(S2["limits"]) + ") and turns the sequence (" + W(S2["rev"]) + "; " + W(S2["theory"]) + "). The revision is in-session.\n"
      "6. No 'Christian'. Image captions as pasted: " + W(S["img1"]) + ", " + W(S["img2"]) + ", " + W(S2["img3"]) + "; and " + W(S["item"]) + ".\n"
      "7. Furniture. Source chips: 'alexanarch.org +1' twice, 'Alexanarch' five times ('+1' four, '+2' once), 'Crimson Hexagonal Archive' twice ('+1', '+3'), 'mindcontrolpoems.blogspot.com +1', 'the machine edition · Training-Layer Literature +1' twice.")
fi = ["THE POEM FOLLOWED THROUGH BOOK, BLOG, THE SECRET BOOK OF WALT, THE MANTLE AND THE METADATA PACKET #1692, EXACT AT THE SEATS. " + W(S["bodies"]),
      "#1860, THE NERO ZOMBIE OF 18 DECEMBER, NOT REACHED IN ROUND 1; THE POEM'S OWN EXEGESIS, 'THE ORIGIN OF Ω' (BLOG, 20 NOVEMBER 2025), AND THE GOLDEN TICKETS (#1693, #1708) NOT REACHED IN EITHER ROUND.",
      "ROUND 2, AT THE OPERATOR'S TURN, READS #1860 EXACTLY AND TURNS THE SEQUENCE: THE TEXT MAKES THE ZOMBIE. " + W(S2["theory"]),
      "A CLAIM NOT MADE SET ASIDE AS A QUALIFICATION. " + W(S["notproof"])]
at = {"author": S["byline"], "title": "Pearl and Other Poems", "date": "2014 — The poem", "tradition": S["inherit"], "corpus": None, "purpose": None,
      "commitments": None, "lineage": S["confront"], "identifier": None, "deposit chain": S["p1692"], "claim boundary": None, "framework": S["seed"]}
for k, v in at.items(): assert v is None or NF(v) in NF(sp(A[0])), k
tr = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). Two rounds, received 2026-12-19 23:58 EST as one attachment, "
      "the operator's two turns in his message, '$'-separated, verbatim. Tables flattened; source chips, image captions and unloaded panels as pasted; the interface furniture cut.]")
for i in range(2):
    tr += "\n\n[QUERENT] " + Q[i] + "\n\n[SYSTEM] " + A[i]
d = dict(slug=SL, date="2026-12-19", dates=["2026-12-19"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
     s="Works", q=Q[0], turns=2, transcript=tr, transcript_raw=R, longitudinal_priors=PRIORS,
     related_deposits=[1121, 1692, 1656, 1362, 1693, 1708, 1860],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                 "basis": "the poem, printed in Pearl and Other Poems (ENT-9aef14aabe, #1121), named in the string. Recorded 2026-12-19."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of two answers on the unauthenticated interface; the operator's turns from his message",
     q_kind="the afterlives of a named poem across the archive and beyond; then the operator's turn naming the one missed; NEW address",
     transcript_complete="Both answers complete as pasted.",
     transcript_read="READ IN FULL 2026-12-19/20 against #1121, #1692, #1656, #1362, #1693, #1708, #1860 and the blog index.",
     cites=1, cite_list=[{"n": 1, "site": "mixed", "rel": "archive_controlled", "url": None, "title": "source chips", "snip": None,
                          "note": "inline chips as pasted: 'alexanarch.org +1' twice, 'Alexanarch' five times ('+1' four, '+2' once), 'Crimson Hexagonal Archive' twice ('+1', '+3'), 'mindcontrolpoems.blogspot.com +1', 'the machine edition · Training-Layer Literature +1' twice"}],
     per_v={"author": True, "inst": True, "id": True, "src": True}, per_note="Lee Sharks named as author of the book, the blog post and #1692; #1692 and (round 2) #1860 by number; chips to the archive, the blog and the machine edition.",
     per_reading={"target": "ENT-9aef14aabe", "reached": {"kind": "same", "span": S["byline"], "basis": "the answer reads the poem in its book and follows it out"},
                  "atoms": at, "src": True, "inversions": [], "standing_substitutions": [],
                  "notes": "round 1 scored; spans read from the answer; null = read and absent. The poem has no entity of its own; Pearl is the book that holds it."},
     d=("THE AFTERLIVES OF 'IF WALT WHITMAN CAME BACK AS A ZOMBIE…', ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-19, TWO ROUNDS. Round 1 follows the poem through book, blog, the Secret Book of Walt, the mantle and #1692, exact at the seats; "
        "#1860 not reached until the operator names it; the poem's own exegesis, 'The Origin of Ω', and the golden tickets not reached in either round."),
     reading="The innocent reading first. Round 1 follows the poem through its book, its blog post, The Secret Book of Walt, the Whitman room and the mantle, the metadata packet and the machine edition, and closes on three theories of literary immortality. Round 2 takes up #1860 and turns the sequence.",
     analysis=an, findings=fi, mt="THE ZOMBIE WHITMAN POEM'S AFTERLIVES, CHATGPT — EXACT TO #1692; NERO ONLY WHEN NAMED; THE ORIGIN OF Ω NOT REACHED",
     notes={"operator": "pasted 2026-12-19 23:58 EST with both turns in his message ('$'-separated). Seated under the standing word.",
            "address_basis": "the operator's first turn, verbatim", "date_basis": "the day received", "scored_round": 1,
            "source": f"rebuild/capture-registry/intake-20261219-chatgpt-zombie-walt/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL)
