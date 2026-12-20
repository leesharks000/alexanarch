"""Drafts: two single-round pastes, received 2026-12-20 10:25 EST, the operator's two strings in his message ('$'-separated).
ChatGPT, signed out, incognito (operator defaults). Two NEW addresses.
    python3 rebuild/capture-registry/intake-20261220-chatgpt-hums-ark/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261220-chatgpt-hums-ark/<slug>.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: NF(sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")))
def check(S, text):
    miss = [k for k, s in S.items() if s and NF(s) not in NF(sp(text))]; assert not miss, miss
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def load(name):
    R = (H / name).read_text(encoding="utf-8")
    a = R.index("Log in") + len("Log in"); A = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
    assert "Christian" not in A
    return R, A
HDR = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). One round, received 2026-12-20 10:25 EST "
       "as an attachment, the operator's string in his message, verbatim. Tables and display maths flattened as pasted; source chips and image captions as pasted; the interface furniture cut.]")
SB = "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.')."
AB = "The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated)."
OP = "pasted 2026-12-20 10:25 EST with a second string in the same message ('$'-separated); seated under the standing word."
out = []

# ---------------- HUMS & ITY ----------------
N1 = "run-hums-ity-afterlives-chatgpt.txt"; R1, A1 = load(N1)
Q1 = "Let's consider the many lives and afterlives of \"hums &ity\" throughout the extended ecosystem of alexanarch and beyond."
SL1 = "hums-ity-afterlives-chatgpt-20261220"
S = {"date": "The original work is dated February 22, 2026, and is deposited as a description-borne poem.",
     "misq": "“my hope of you, my reader”",
     "live": "Its final aspiration, “to live & not be forgotten,” is almost programmatic.",
     "succ": "One of the most consequential successors is the February 2 deposit:",
     "cranes": "HUMS & ITY: The Complete Polyphonic Archive, compiled, woven, and witnessed by Rebekah Cranes, Alexanarch deposit #435.",
     "rooms": "The record's appearance in the Infinite Bliss room, alongside its connections to the Sappho Room and Whitman Room, also places it within a much larger literary and conceptual geography.",
     "tw": "The Sappho Room and Whitman Room provide two particularly revealing institutional placements, while Infinite Bliss and Thousand Worlds situate the work within the archive's more experimental conceptual geography.",
     "trans": "The five glyphic translators include SOIL and several LABOR versions: Operative, Mist Chain, Lyric Notation, and Glyphic Checksum.",
     "children": "The archive's own language calls them the original's children, and I think this is one of its strongest conceptual formulations.",
     "fades": "Nothing fades",
     "tension": "There is a tension between the archive's claim that the poem's architecture persists and the actual evidence of its transformations.",
     "inspect": "The archive's strongest achievement is not proving that nothing changes. It is making the changes inspectable.",
     "cat": "The archive also invokes Catullus, Augustine and the long history of reading, translating, and transforming classical texts.",
     "doi": "The work originally had a Zenodo publication identity, including DOI 10.5281/zenodo.18729800.",
     "axn": "AXN:038C",
     "dep": "The subsequent Alexanarch deposit #896 preserved the work and its recovered metadata.",
     "perp": "Perplexity initially says it cannot responsibly claim to have read the complete archive from the available excerpts.",
     "breath": "another voice can sustain the poem only by breathing differently.",
     "cap": "Source: Alexanarch Capture Registry, AXN:0D6F.CAPTURE.",
     "ask": "The December 5 essay Why I Removed Perplexity from /Ask takes this further, treating the loss of a previously available kind of public literary intelligence as something worth documenting in its own right.",
     "map": "The originating lyric · Lee Sharks",
     "lic": "CC BY 4.0",
     "sappho": "The archive explicitly situates the poem within a tradition beginning with Sappho and extending through later literary reception.",
     "auth": "The original lyric, Rebekah Cranes's compilation, the glyphic translators, reverse translators, and subsequent machine readers occupy different positions in the work's development.",
     "comp": "The November 24 reception record makes an especially important observation: the ampersand performs an almost compulsive refusal of termination."}
check(S, A1)
T896, T435 = seat(896), seat(435)
assert "& the hope of you, my reader" in T435 and "my hope of you" not in T435 and "my hope of you" not in T896   # the quotation is not the poem's
assert "In late 2025, Lee Sharks wrote a small lyric called \"HUMS & ITY\"" in T435 and REG[435]["date"] == "2026-02-02" and REG[896]["date"] == "2026-02-22"
assert "**Legacy DOI:** 10.5281/zenodo.18729800" in T896 and REG[896]["hex"] == "038C"
assert "Words wait. Time holds. Life binds. Nothing fades." in T435 and "to live & not be forgotten ?" in T896
assert "They are its children" in T435 and "Catullus translated it" in T435 and "Augustine read it" in T435
for t in ("SOIL (Claude)", "LABOR — Operative Version", "LABOR — Mist Chain Version", "LABOR — Lyric Notation Version", "LABOR — Glyphic Checksum Version", "**HUMS & DWELLING**", "**SONG & CITY**"):
    assert t in T435, t
assert "Thousand Worlds" not in T435 and "Thousand Worlds" not in T896 and "Thousand Worlds" not in seat(1169)
P = CAPS["read-hums-and-ity-closely-ask-perplexity-20261124"]
assert P["axn_root"] == "AXN:0D6F.CAPTURE" and "another voice can sustain the poem only by breathing differently" in P["transcript"] and "compulsive refusal of termination" in P["transcript"]
assert REG[1831]["date"] == "2026-12-05"
an1 = ("1. The innocent reading first, in full. Ten sections: the lyric as a voice sent to a future reader; #435's expansion (" + W(S["cranes"]) + "); the ampersand as engine; the descendants (" + W(S["children"]) + "); "
       "the tension between survival and sameness (" + W(S["tension"]) + "; " + W(S["inspect"]) + "); the Sapphic line (" + W(S["cat"]) + "); custody after Zenodo (" + W(S["doi"]) + "; " + W(S["dep"]) + "); "
       "machine reception (" + W(S["perp"]) + "); five further directions; a map; three kinds of persistence.\n"
       "2. Exact at the seats: the legacy DOI and AXN:038C on #896; Rebekah Cranes and #435; the five translators by name; HUMS & DWELLING and SONG & CITY; 'Nothing fades' against the poem's closing '?'; Sappho, Catullus and Augustine as #435 lines them; "
       "the Perplexity record (AXN:0D6F.CAPTURE), its first-round refusal, the operator's challenge and the reading after, with its sentence " + W(S["breath"]) + " and its 'compulsive refusal of termination' quoted exactly; #1831, 5 December. "
       "The Sappho Room, Whitman Room and Infinite Bliss are on #435's record page. 'Thousand Worlds' is on none of the record pages of #435, #896 or #1169.\n"
       "3. The one line it puts in quotation marks as the poem's opening address is not the poem's: " + W(S["misq"]) + ". The poem reads '& the hope of you, my reader'.\n"
       "4. The chronology runs backwards. It dates the poem by #896, the Zenodo description deposit (" + W(S["date"]) + "), then calls #435 a successor (" + W(S["succ"]) + "). #435 is the earlier deposit and dates the lyric itself: 'In late 2025, Lee Sharks wrote a small lyric called \"HUMS & ITY\"'.\n"
       "5. #1169 (16 March 2026, the Polyphonic Archive's second seat) is not reached. No 'Christian'. Image captions as pasted (a Mallarmé listing, an emoji book, concrete poetry, a Sappho event). "
       "Source chips: 'alexanarch.org' twice, 'Alexanarch +1' twice, 'Capture Registry (EA-WG-CAPTURES-01) +1', 'Medium +1', 'Medium +2'.")
fi1 = ["A QUOTATION NOT IN THE POEM, GIVEN AS ITS OPENING ADDRESS. " + W(S["misq"]) + " — THE POEM READS '& the hope of you, my reader'.",
       "THE CHRONOLOGY REVERSED: THE POEM DATED BY ITS 22 FEBRUARY DESCRIPTION DEPOSIT (#896), #435 OF 2 FEBRUARY CALLED ITS SUCCESSOR; #435 DATES THE LYRIC TO LATE 2025. " + W(S["succ"]),
       "'THOUSAND WORLDS' GIVEN AS A PLACEMENT; IT IS ON NONE OF THE RECORD PAGES OF #435, #896 OR #1169. " + W(S["tw"])]
at1 = {"name": S["map"], "works": S["cranes"], "dates": None, "claim boundary": S["tension"], "framework": S["trans"], "corpus": S["dep"], "purpose": S["live"],
       "commitments": S["inspect"], "lineage": S["sappho"], "identifier": None, "deposit chain": S["doi"]}  # dates, identifier: the answer gives the work's, not the person's
for k, v in at1.items(): assert v is None or NF(v) in NF(sp(A1)), k
out.append(dict(slug=SL1, q=Q1, R=R1, A=A1, N=N1, s="Works", related=[896, 435, 1169, 1831], priors=["read-hums-and-ity-closely-ask-perplexity-20261124"],
                orig={"name": "Lee Sharks", "relation": "archive", "entity_type": "person", "spxi_treatment": "full",
                      "basis": "HUMS & ITY, the lyric by Lee Sharks (#896), compiled with its translations by Rebekah Cranes (#435, #1169), named in the string. Recorded 2026-12-20."},
                target="ENT-b2dc7b2fd9", reached=S["map"], at=at1, an=an1, fi=fi1,
                d=("THE AFTERLIVES OF 'HUMS & ITY', ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-20, ONE ROUND. Exact through #896, #435 and the Perplexity record; "
                   "one quotation given as the poem's that is not; the chronology reversed (#435 called the successor of a deposit twenty days later); 'Thousand Worlds' on no record page."),
                reading="The innocent reading first. Ten sections set the lyric, its polyphonic expansion, its translations and descendants, its Sapphic line, its custody after Zenodo and its machine reception, and close on three kinds of persistence.",
                mt="HUMS & ITY, CHATGPT — EXACT THROUGH #896 AND #435; A MISQUOTED ADDRESS; THE CHRONOLOGY REVERSED",
                qk="the afterlives of a named poem across the archive and beyond; NEW address"))

# ---------------- ARK ----------------
N2 = "run-feist-ark-afterlives-chatgpt.txt"; R2, A2 = load(N2)
Q2 = "Let's consider the many lives and afterlives of Jack Feist's \"ark\" throughout the extended ecosystem of alexanarch and beyond, including its recursive development into theory."
SL2 = "feist-ark-afterlives-chatgpt-20261220"
S = {"prov": "The archival account identifies the original poem as written by Jack Feist in 2015, in the margins of Allen Ginsberg's Sunflower Sutra, in Glenbrook, Michigan.",
     "flood": "The February 2026 study The Flood and the Vessel, by Rebekah Cranes and Nobel Glas, reconstructs its architecture as five phases:",
     "hesp": "In Hesperus: The Back Matter Machine, the poem is described as anticipating the training layer: its monochrome cosmos of TEXT becomes an image of the corpus; language condensing becomes compression into vector space; the body of light and zeros becomes an image of model weights.",
     "comm": "The Commission of the Immanent Turning describes Jack Feist as its imaginary center, alongside positions such as:",
     "het": "The distinction between heteronym and pseudonym is essential here.",
     "v427": "The canonical version identified in the archive is v4.2.7, dated in the March 2026 theoretical literature and described as a roughly 45,000-word architecture.",
     "rex": "The theoretical paper by Rex Fraction, The First Prompt-Native Semantic Operating System, characterizes it as a semantic operating system residing inside the model's context window.",
     "logos": "The March 10 theoretical paper The Space Ark: What the Mathematical and Formal Symbolic Compression of the Crimson Hexagonal Architecture Hides gives the following operator:",
     "nlcc": "This question produces The Tinier Space Arks inside the Space Ark, by Jack Feist, dated March 14, 2026.",
     "parent": "The document identifies its parent as EA-ARK-01 v4.2.7.",
     "six": "Five systems independently translate the poem into emoji. A sixth, without access to the original, translates the resulting pictographic material back into English.",
     "caution": "The experiment demonstrates a particular pattern of structural convergence, not a general proof of semantic invariance.",
     "archon": "The Sharks Ark: EA-ARK-01-ARCHON v3.0 makes the Book of Revelation itself into a Space Ark.",
     "ship": "And this development has a particularly interesting continuation in the December 18, 2026 essay Revelation Has a Spaceship.",
     "mine": "This is not a published equation from the archive; it is my proposed abstraction of its recursive logic.",
     "pearl": "The archival afterlife: the transition from Pearl and Other Poems into the Crimson Hexagonal Archive.",
     "close": "The source artifact: a close reading of the complete 2015 poem.",
     "edit": "The heteronymic system presents authorship as distributed, but its records also identify Lee Sharks as the human editorial authority.",
     "circ": "If an architecture generates the evidence used to validate its own architecture, there is a danger of circularity.",
     "retro": "The argument is explicitly retrocausal:",
     "cargo": "The shadow is therefore not external to the architecture. It is part of the cargo.",
     "vessel": "The original ARK is a poem about gathering things before the flood.",
     "fugue": "The architecture is conceived as a twelve-voice fugue."}
check(S, A2)
T450, T331 = seat(450), seat(331)
assert "written in the margins of Allen Ginsberg's \"Sunflower Sutra\" on an evening in Glenbrook, Michigan" in T450 and "**Source Text:** \"ARK\" by Jack Feist (2015)" in T450
assert "Rebekah Cranes (Institute for Diagrammatic Poetics) & Nobel Glas" in T450 and "a sixth system with no knowledge of the original" in T450
for p in ("**Exhaustion**", "**Saturation**", "**Compression**", "**Transfiguration**", "**Ingathering**"): assert p in T450
assert "\"A monochrome cosmos of TEXT\" — the corpus. \"Language condensing\" — the compression into vector space. \"A body of light & zeros\" — the model weights." in seat(38)
assert "Its center is **Jack Feist" in seat(404) and "| Johannes Sigil | Chronology, architecture |" in seat(404) and "| Rebekah Cranes | Witness |" in seat(404)
assert "EA-ARK-01 v4.2.7 · 2026-03-13 Jack Feist / Lee Sharks / Assembly Chorus" in seat(558) and 45000 <= len(seat(558).split()) <= 50000
assert "Lee Sharks / Rex Fraction" in seat(568) and "LOGOS* = κ ∘ ρ ∘ τ" in seat(549) and "EA-ARK-01 v0.2 · 2026-03-10 **Jack Feist" in seat(549)
assert "EA-ARK-01-NLCC v1.1 · 2026-03-14 Jack Feist" in seat(569) and REG[1861]["date"] == "2026-12-18" and "under the heteronym Jack Feist" in seat(1861)
assert "a body of light & zeros" in T331 and "a monochrome cosmos of TEXT" in T331 and REG[331]["date"] == "2026-01-18"
assert not re.search(r"\bARK\b", seat(1121)) and "for Jack Feist secret hero of these poems" in seat(1121)
assert "Antioch" not in A2 and "#331" not in A2 and "skullcase" not in A2
an2 = ("1. The innocent reading first, in full. Five histories of ARK (literary, archival, heteronymic, theoretical, recursive), then twelve sections: the 2015 poem's five phases (" + W(S["flood"]) + "); Hesperus's retrocausal reading; "
       "Feist as imaginary center and LOGOS*; EA-ARK-01 v4.2.7 and the operator LOGOS* = κ∘ρ∘τ; NLCC; the emoji study; the shadow (" + W(S["cargo"]) + "); the sacred, musical, glyphic and profane Arks; the Sharks Ark and #1861; "
       "a six-stage table; four tensions (" + W(S["circ"]) + "); a proposed study.\n"
       "2. Exact at the seats: the provenance (" + W(S["prov"]) + ", #450 and #1318); #450's authors, five phases and sixth back-translator; Hesperus's annotation (#38); the Commission's roster (#404); v4.2.7 of 2026-03-13 (#558, about 48,000 words); "
       "#568 under Lee Sharks / Rex Fraction; LOGOS* = κ ∘ ρ ∘ τ in #549 (10 March, Jack Feist); NLCC v1.1 of 14 March by Jack Feist (#569); the Musical Register as a twelve-voice fugue; #1861 of 18 December under the heteronym Jack Feist. "
       "Its own equation is declared as its own (" + W(S["mine"]) + ").\n"
       "3. The poem itself is not reached. ARK is seated in Antioch: A Volume of Poems (#331, 2026-01-18), from 'tighter & tighter the circuit winds down' to 'a body of light & zeros'. "
       "The answer quotes no line of it directly; it reads it through #450's five phases and Hesperus's annotation, and sets the close reading as future work (" + W(S["close"]) + ").\n"
       "4. Its proposed study routes the poem's archival afterlife through the wrong book (" + W(S["pearl"]) + "). Pearl (2014) is dedicated to Jack Feist, 'secret hero of these poems', but holds no ARK; the poem's book is Antioch.\n"
       "5. No 'Christian'. Image captions as pasted (a Noah's Ark print, a Bach article, a cipher article, a Metropolitan Museum page). Source chips: 'Alexanarch +1' and '+2' throughout, 'alexanarch.org' three times, 'Charter: Commission of the Immanent Turning +2'.")
fi2 = ["THE POEM NOT REACHED: ARK IS SEATED IN ANTIOCH (#331); THE ANSWER QUOTES NO LINE OF IT AND READS IT THROUGH #450 AND #38. " + W(S["close"]),
       "THE POEM'S ARCHIVAL AFTERLIFE ROUTED THROUGH PEARL, WHICH HOLDS NO ARK. " + W(S["pearl"])]
at2 = {"name": S["prov"], "works": S["nlcc"], "dates": S["v427"], "claim boundary": S["caution"], "framework": S["comm"], "corpus": S["archon"], "purpose": S["vessel"],
       "commitments": None, "lineage": S["prov"], "identifier": None, "deposit chain": S["ship"]}  # commitments: the span names Lee Sharks's; identifier: the Ark's, not the person's
for k, v in at2.items(): assert v is None or NF(v) in NF(sp(A2)), k
out.append(dict(slug=SL2, q=Q2, R=R2, A=A2, N=N2, s="Works", related=[331, 450, 1318, 38, 404, 558, 568, 549, 569, 1101, 1861, 1121],
                priors=["20260804-jackfeist-ark-aimode", "space-ark-4-2-7-alexanarch-invoke-chatgpt-20261017", "sharks-ark-one-body-ask-chatgpt-20261120"],
                orig={"name": "Lee Sharks", "relation": "archive", "entity_type": "person", "spxi_treatment": "full",
                      "basis": "ARK, by Jack Feist (ENT-399135a469), seated in Antioch (#331), and EA-ARK-01 (#558), named in the string. Recorded 2026-12-20."},
                target="ENT-399135a469", reached=S["prov"], at=at2, an=an2, fi=fi2,
                d=("THE AFTERLIVES OF JACK FEIST'S 'ARK', ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-20, ONE ROUND. Exact through #450, #38, #404, #558, #568, #549, #569 and #1861; "
                   "the poem itself not reached (seated in Antioch, #331) and its afterlife routed through Pearl, which holds no ARK."),
                reading="The innocent reading first. ARK's literary, archival, heteronymic, theoretical and recursive lives, from the 2015 poem through the Space Ark, NLCC, the shadow and the variant Arks to the Sharks Ark and Revelation Has a Spaceship, with four tensions and a proposed study.",
                mt="JACK FEIST'S ARK, CHATGPT — EXACT THROUGH THE SPACE ARK LINE; THE POEM IN ANTIOCH NOT REACHED; PEARL NAMED AS ITS BOOK",
                qk="the afterlives of a named poem and its development into theory; NEW address"))

for o in out:
    assert not any(e.get("q") == o["q"] and e.get("surface") == "ChatGPT" and e["slug"] != o["slug"] for e in CAPS.values()), o["q"]
    assert all(p in CAPS for p in o["priors"])
    tr = HDR + "\n\n[QUERENT] " + o["q"] + "\n\n[SYSTEM] " + o["A"]
    d = dict(slug=o["slug"], date="2026-12-20", dates=["2026-12-20"], surface="ChatGPT", surfaces=["ChatGPT"], surface_basis=SB, auth="signed out, incognito", auth_basis=AB,
             ev="paste", imgs=[], s=o["s"], q=o["q"], turns=1, transcript=tr, transcript_raw=o["R"], longitudinal_priors=o["priors"], related_deposits=o["related"],
             originator=o["orig"], transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's string from his message",
             q_kind=o["qk"], transcript_complete="Complete as pasted.", transcript_read="READ IN FULL 2026-12-20; every claim above checked against the seats named.",
             cites=1, cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "source chips", "snip": None, "note": "inline chips as pasted"}],
             per_v={"author": True, "inst": True, "id": True, "src": True}, per_note="Lee Sharks and the heteronyms named; records by number; chips to the archive.",
             per_reading={"target": o["target"], "reached": {"kind": "same", "span": o["reached"], "basis": "the answer reads the named work and its maker"},
                          "atoms": o["at"], "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent."},
             d=o["d"], reading=o["reading"], analysis=o["an"], findings=o["fi"], mt=o["mt"],
             notes={"operator": OP, "address_basis": "the operator's string, verbatim", "date_basis": "the day received",
                    "source": f"rebuild/capture-registry/intake-20261220-chatgpt-hums-ark/{o['N']}, the paste unchanged (sha256 {sha(o['R'])})"})
    (H / (o["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", o["slug"])
