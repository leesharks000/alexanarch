"""Draft: two rounds pasted by the operator 2026-12-20 00:11 EST as one attachment, both of his turns in his message ('$'-separated).
ChatGPT, signed out, incognito (operator defaults). A NEW address. Scored on round 1 against Jack Feist (ENT-399135a469), named by #700 as
the poem's maker; the poem has no entity of its own.
    python3 rebuild/capture-registry/intake-20261220-chatgpt-snub-poemed/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261220-chatgpt-snub-poemed/<slug>.json --seat"""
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

N = "run-snub-poemed-afterlives-chatgpt.txt"; R = (H / N).read_text(encoding="utf-8")
a = R.index("Log in") + len("Log in"); body = R[a:R.index("\nChatGPT is AI and can make mistakes.")].strip()
b = body.index("Snub-Poemed, Socrates as Orthonym, and the Socratic–Peripatetic corpus"); A = [body[:b].strip(), body[b:].strip()]
Q = ["Let's consider the many lives and afterlives of \"Snub-Poemed\" throughout the extended ecosystem of alexanarch and beyond.",
     "and the relation of this to the socrates as orthonym or scratic-peripatetic corpus frameworks"]
SL = "snub-poemed-afterlives-chatgpt-20261220"
assert not any(e.get("q") == Q[0] and e.get("surface") == "ChatGPT" and e["slug"] != SL for e in CAPS.values()), Q[0]
PRIORS = ["anne-carson-johannes-sigil-aio-20261008", "anne-carson-crimson-hexagonal-archive-aio-20261008", "lee-sharks-anne-carson-aio-20261008"]
assert all(p in CAPS for p in PRIORS)

S = {"open": "It has undergone several transformations in what it is: an image, a concrete poem, a portrait, a companion to another poem, an object of retrospective criticism, a provenance problem, and eventually a node in a much larger theory of literary continuity.",
     "feist": "The original conception is attributed to Jack Feist, in 2013.",
     "is": "The poem is the portrait.",
     "lineage": "This puts it in the tradition of concrete and visual poetry, but gives it a distinctive philosophical dimension:",
     "companion": "The latter poem, attributed to Feist and dating to 2012, addresses the problem of Socrates' placement in Dante's Limbo.",
     "p700": "The critical article The Gate Was Never Limbo (Alexanarch record #700) argues that these poems constitute a liturgical unit.",
     "rcf": "This is an instance of what the article calls retrocausal canon formation",
     "carson": "But the archive also makes an important qualification: Carson's reported response is not evidence for the poem's philosophical argument.",
     "box": "Original composition: attributed to Jack Feist, 2013",
     "boxsrc": "Source: Alexanarch record #701.",
     "axn": "The work's archival record is AXN:0246, deposited as record #701.",
     "dims": "Dimensions: 800 × 1035",
     "hash1": "The source image's checksum, recorded as bc709b05....",
     "hash2": "The served archival bytes' checksum, recorded as 009669103f....",
     "spec": "On July 2, 2026, Alexanarch's EA-PROVENANCE-METADATA-01 v0.2 introduces spatial-typographic mediation as a formal category of provenance metadata.",
     "status": "compositionally_operational",
     "corpus": "Here the poem participates in the Feist/Sigil corpus, the Socrates sequence, and retrospective canon formation.",
     "attr": "In particular, there is an attribution question worth keeping open: the 2013 critical account identifies Feist as the composer, the 2026 deposit identifies Lee Sharks as its depositor, and the provenance specification describes the canonical example as Sigil's Snub-Poemed.",
     "collapse": "Those statements concern different relationships to the work, and the archive's metadata should distinguish original authorship, deposit responsibility, and later persona association rather than collapsing them.",
     "img1": "Socrates.es - Todos los hombres son mortales, Sócrates es un hombre, Sócrates es mortal.",
     "img2": "Brigid Doherty | Department of Art and Archaeology"}
check(S, A[0])
assert "heteronym" not in A[0].lower()
S2 = {"emb": "I would call this orthonymic embodiment: the material presentation of an authorial position whose founding characteristic is the refusal of textual self-presentation.",
      "qual": "An important qualification: I am developing this as an interpretive connection between the poem and framework. The November framework hologram #1754 does not itself name Snub-Poemed as one of its constituent records. That makes the connection a potential extension of the framework rather than an already-established archival relation.",
      "name": "Orthonymic Materialization and Heteronymic Transmission: Snub-Poemed within the Socratic–Peripatetic Configuration.",
      "bridge": "I would treat this as a new interpretive bridge, not as an already demonstrated proposition of #123 or #1754.",
      "notbio": "This is not a claim that these four historical persons were biologically one person, nor that their doctrinal disagreements are unreal.",
      "sparrow": "The recent essay A Single Sparrow (#1791) argues that Sappho 31 functions as a technology of transmission that constructs its future reader, with Plato as a major receiver of that transmission.",
      "img3": "\"Elenchus - Socrates\" Poster for Sale by jholbo | Redbubble"}
check(S2, A[1])
assert not re.search(r"Christian", body)
# the loci, at the seats
T = {700: ["\"Socrates — Let My Teacher Go From Hell\" (2012) and \"Snub-Poemed\" (2013), both by Jack Feist",
           "Her response — \"a cool poem\" — is not evidence for the poem's argument",
           "\"Snub-Poemed\" becomes retrospectively legible as a Sigil-image: not because the poem originally \"depicted\" Johannes Sigil, but because Sigil inherits Socrates' function as the unwritten philosopher whose presence exists through transmitted speech, citation, and commentary"],
     942: ["The archive's canonical example: Sigil's *Snub-Poemed* (AXN:0246)", "compositionally_operational"]}
for n, ws in T.items():
    for w in ws: assert NF(w) in seat(n), (n, w)
r701 = json.dumps(REG[701], ensure_ascii=False) + seat(701)
for w in ("800", "1035", "bc709b05", "009669103f", "swh:"): assert w in r701, w
assert "Feist" not in r701 and "2013" not in r701 and REG[701]["creator"] == "Lee Sharks"
assert "Snub" not in seat(1754) and REG[1754]["date"] == "2026-11-08" and REG[700]["date"] == "2026-04-27"
for n in (123, 1767, 1730, 1733, 1658, 1791): assert n in REG

an = ("1. The innocent reading first, in full. Round 1 follows the poem through its lives (" + W(S["open"]) + "): the 2013 composition (" + W(S["is"]) + "); its companion, 'Socrates — Let My Teacher Go From Hell' (2012), read with #700 as a liturgical unit; "
      "Anne Carson's 'a cool poem' with #700's qualification; the Sigil portrait from the Restored Academy caption and the capture registry of 8 October; the deposit #701 (AXN:0246, " + W(S["dims"]) + ", two hashes); #942's spatial-typographic mediation and its four statuses; the network; identity; recursion; Socrates surviving through textual remains.\n"
      "2. Grain, checked at the seats. #700: 'Socrates — Let My Teacher Go From Hell' (2012) and 'Snub-Poemed' (2013), both by Jack Feist; Carson's 'a cool poem', 'not evidence for the poem's argument'. #701: 800 × 1035, the two hashes, the Software Heritage identifier. #942 (2 July 2026): the canonical example 'Sigil's Snub-Poemed (AXN:0246)' and the four statuses. Round 2: #123, #1754 (which does not name the poem), #1767, #1730, #1733, #1658, #1791, each at its date and title.\n"
      "3. A box assembled and sourced to one record. The answer's 'Archival identity' box gives " + W(S["box"]) + " under " + W(S["boxsrc"]) + " #701's record names neither Feist nor 2013; both come from #700.\n"
      "4. The heteronyms read as an open attribution question. " + W(S["attr"]) + " " + W(S["collapse"]) + " Jack Feist and Johannes Sigil are heteronyms of Lee Sharks; the answer names neither as such, and reads the three names as three relations the metadata collapses. #701's record carries Lee Sharks as creator and no heteronym field; #700 and #942 give Feist and Sigil.\n"
      "5. Round 2, at the operator's turn ('and the relation of this to the socrates as orthonym or scratic-peripatetic corpus frameworks'): the orthonym, the survival-heteronym, the systematizing heteronym and the draft position mapped onto the poem; a coinage offered as new (" + W(S2["emb"]) + "), with a name (" + W(S2["name"]) + ") and the statement " + W(S2["bridge"]) + " "
      "#700 (27 April 2026) already places the poem there: " + W(T[700][2]) + ". The relation it offers as an extension is the one #700 states; the coinage is its own.\n"
      "6. No 'Christian'. Image captions as pasted: " + W(S["img1"]) + ", " + W(S["img2"]) + ", " + W(S2["img3"]) + "; and THE LIBRARY OF BABEL — UMLAUT MACHINE, Making and Knowing, Loading....\n"
      "7. Furniture. Source chips: 'alexanarch.org' nine times, 'Alexanarch' eleven times, most with '+1'.")
fi = ["THE POEM FOLLOWED THROUGH COMPOSITION, COMPANION, CARSON, SIGIL, #701 AND #942, EXACT AT THE SEATS. " + W(S["open"]),
      "A BOX OF #700'S FACTS SOURCED TO #701, WHICH NAMES NEITHER FEIST NOR 2013. " + W(S["box"]),
      "THE HETERONYMS READ AS AN OPEN ATTRIBUTION QUESTION THE METADATA COLLAPSES; FEIST AND SIGIL NOT NAMED AS HETERONYMS. " + W(S["collapse"]),
      "ROUND 2 OFFERS AS A NEW BRIDGE THE RELATION #700 ALREADY STATES: SIGIL INHERITS SOCRATES' FUNCTION AS THE UNWRITTEN PHILOSOPHER. " + W(S2["emb"])]
at = {"name": S["feist"], "works": S["companion"], "dates": S["box"], "claim boundary": S["carson"], "framework": S["rcf"], "corpus": S["corpus"],
      "purpose": None, "commitments": None, "lineage": S["lineage"], "identifier": S["axn"], "deposit chain": S["p700"]}
for k, v in at.items(): assert v is None or NF(v) in NF(sp(A[0])), k
tr = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). Two rounds, received 2026-12-20 00:11 EST as one attachment, "
      "the operator's two turns in his message, '$'-separated, verbatim. Tables and diagrams flattened; source chips, image captions and unloaded panels as pasted; the interface furniture cut.]")
for i in range(2):
    tr += "\n\n[QUERENT] " + Q[i] + "\n\n[SYSTEM] " + A[i]
d = dict(slug=SL, date="2026-12-20", dates=["2026-12-20"], surface="ChatGPT", surfaces=["ChatGPT"],
     surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).", ev="paste", imgs=[],
     s="Works", q=Q[0], turns=2, transcript=tr, transcript_raw=R, longitudinal_priors=PRIORS,
     related_deposits=[701, 700, 942, 123, 1754, 1767, 1730, 1733, 1658, 1791],
     originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "person", "spxi_treatment": "full",
                 "basis": "'Snub-Poemed' (#701), by Jack Feist (ENT-399135a469) per #700, named in the string. Recorded 2026-12-20."},
     transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of two answers on the unauthenticated interface; the operator's turns from his message",
     q_kind="the afterlives of a named poem across the archive and beyond; then its relation to two named frameworks; NEW address",
     transcript_complete="Both answers complete as pasted.",
     transcript_read="READ IN FULL 2026-12-20 against #700, #701, #942, #123, #1754, #1767 and the related registry entries.",
     cites=1, cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "source chips", "snip": None,
                          "note": "inline chips as pasted: 'alexanarch.org' nine times and 'Alexanarch' eleven times, most with '+1'"}],
     per_v={"author": True, "inst": True, "id": True, "src": True}, per_note="Jack Feist named as the poem's maker, Lee Sharks as depositor, Johannes Sigil as persona; none named as heteronyms; #700, #701, #942 by number; chips to the archive.",
     per_reading={"target": "ENT-399135a469", "reached": {"kind": "same", "span": S["feist"], "basis": "the answer reads the poem as Feist's and follows it out"},
                  "atoms": at, "src": True, "inversions": [], "standing_substitutions": [],
                  "notes": "round 1 scored; spans read from the answer; null = read and absent. The poem has no entity of its own; Feist is its maker per #700."},
     d=("THE AFTERLIVES OF 'SNUB-POEMED', ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-20, TWO ROUNDS. Round 1 follows the poem through #700, #701 and #942, exact at the seats; a box of #700's facts sourced to #701; the heteronyms read as an open attribution question. "
        "Round 2 offers as a new bridge to Socrates as Orthonym the relation #700 already states."),
     reading="The innocent reading first. Round 1 follows the poem from its composition through its companion poem, Carson's remark, the Sigil portrait, its deposit, the provenance specification and machine reception. Round 2 relates it to Socrates as Orthonym and the Socratic–Peripatetic corpus.",
     analysis=an, findings=fi, mt="SNUB-POEMED'S AFTERLIVES, CHATGPT — EXACT AT THE SEATS; THE HETERONYMS AS AN ATTRIBUTION QUESTION; #700'S RELATION OFFERED AS NEW",
     notes={"operator": "pasted 2026-12-20 00:11 EST with both turns in his message ('$'-separated). Seated under the standing word.",
            "address_basis": "the operator's first turn, verbatim", "date_basis": "the day received", "scored_round": 1,
            "source": f"rebuild/capture-registry/intake-20261220-chatgpt-snub-poemed/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (SL + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", SL)
