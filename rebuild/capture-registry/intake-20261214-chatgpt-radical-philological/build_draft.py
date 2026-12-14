"""Draft: one signed-out ChatGPT run of the /ask string for the archive's most radical scholarly, philosophical and philological
arguments, pasted by the operator 2026-12-14 11:52 EST as an attachment, with the string in his message. Seated under the standing word.
Routing: NEW address. The string is /ask's own (data/ask-queries.json, no serial comma); the entry of 2026-11-01
(alexanarch-radical-philological-arguments-chatgpt-20261101) holds the same words with a serial comma, as the operator gave them then,
and is linked as the nearest prior.
    python3 rebuild/capture-registry/intake-20261214-chatgpt-radical-philological/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261214-chatgpt-radical-philological/radical-philological-ask-chatgpt-20261214.json --seat"""
import json, pathlib, re, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
NS = (202, 283, 1483, 1658, 1846, 1420, 136)
SEAT = {n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")) for n in NS}
NAME = "run-radical-philological-20261214.txt"
Q = "What are the most radical scholarly, philosophical and philological arguments of alexanarch.org? Index and present the arguments faithfully, without evaluation."
assert Q.replace("What are the ", "") in (ROOT / "data/ask-queries.json").read_text(encoding="utf-8")
assert not [e for e in CAPS if (e.get("q") or "") == Q and e.get("surface") == "ChatGPT"]
PRIOR = "alexanarch-radical-philological-arguments-chatgpt-20261101"
PE = [e for e in CAPS if e["slug"] == PRIOR][0]
assert PE["q"] == Q.replace("philosophical and", "philosophical, and")
OBEL = [e for e in CAPS if e["slug"] == "alexanarch-radical-arguments-chatgpt-20261101"][0]
assert "The archive records first. Intellectual judgment follows reading." in OBEL["transcript"]

raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("ChatGPT is AI and can make mistakes.", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("The radical scholarly, philosophical, and philological arguments of Alexanarch")
assert not re.search(r"\b(he|his|him)\b", A)

nums_now = sorted({int(x) for x in re.findall(r"#(\d{2,4})", A)})
nums_prior = sorted({int(x) for x in re.findall(r"#(\d{2,4})", PE["transcript"])})
assert set(nums_now) - set(nums_prior) == {1658} and not set(nums_prior) - set(nums_now), (nums_now, nums_prior)
assert all(n in REG for n in nums_now)
LATE = [n for n in (1823, 1836, 1837, 1839, 1842, 1846, 1847, 1848) if n in REG]
assert not [n for n in LATE if f"#{n}" in A]

S = {"assoc": "The arguments of Alexanarch  (alexanarch.org), associated with Lee Sharks, can be organized into nine interconnected research domains:",
     "srcdist": "An important source distinction: some accessible pages are archive captures of earlier ChatGPT responses, rather than the original scholarly deposits.",
     "index_src": "Source for the overall index: Alexanarch's radical philological arguments capture (1 November 2026) .",
     "see32": "See also the 32-argument institutional and philosophical index .",
     "omega": "Primary text: The Ω Erratum — Sappho, Mother of the Logos: The Transmission Chain from Fragment 31 to the Logos.",
     "order": "The ordering of emancipation is treated as a theoretical problem: whether symbolic alienation must be overturned before material emancipation can be completed, and how such an overturning is itself materially realized.",
     "obelus": "The archive records first. Intellectual judgment follows reading.",
     "pre70": "Pre-70 CE dating: Revelation's description of the standing Temple (11:1–2), its reference to the beast number 666/616, interpreted through Nero's name, and its lack of an explicit account of Jerusalem's destruction are read as evidence compatible with composition before 70 CE.",
     "papyrus": "This is the argument designated by the archive as becoming papyrus.",
     "socket": "It proposes that a durable distinction remains within an imperishable substrate, leaving an unresolved relation that a later intelligence might connect to.",
     "zenodo": "The archive's founding account connects its creation to the termination of access to approximately 870 deposits representing 1,817 DOIs.",
     "scope": "The primary deposits, rather than the captured ChatGPT compositions, should govern interpretation of the author's actual claims.",
     "stone": "It proposes a comparative investigation of material, lexical, and conceptual correspondences between two texts that are conventionally treated within different intellectual and literary contexts.",
     "nofloor": "The associated No-Floor Theorem concerns the absence of an internally determined stopping point for such a configuration."}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T = {"omega_t": "The Transmission Chain from Fragment 31 to the Apocalypse, with Longinus as the Key",
     "order_t": "Symbolic Alienation Is Overturned First, and the Overturning Is Material",
     "pre70_t": "a pre-70 CE reading. The temple stands (Rev 11:1–2). The number of the beast is Nero in Hebrew gematria (666/616). The fall of Jerusalem is absent.",
     "p98": "predates the earliest physical copy of Romans",
     "papyrus_t": "as literal transformation into papyrus substrate",
     "socket_t": "a socket is a durable distinction in an imperishable substrate whose unresolved relation permits a later intelligence to couple to it.",
     "strat": "the stratigraphic fallacy, in which a designed sequence is read as a core sample",
     "nofloor_t": "(the No-Floor Theorem)"}
where = {"omega_t": 1483, "order_t": 1846, "pre70_t": 202, "p98": 202, "papyrus_t": 283, "socket_t": 1658, "strat": 1420, "nofloor_t": 136}
bad = [k for k, s in T.items() if s not in SEAT[where[k]]]; assert not bad, bad
assert T["omega_t"] in REG[1483]["title"] and T["order_t"] in REG[1846]["title"]
assert S["obelus"] not in " ".join(SEAT.values())

F = lambda k: W(S[k]); R_ = lambda k: W(T[k])
LEE = "wow... this is like, a mini-encyclopedia. that was not retrieved all in a go"
cites = [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
          "note": "source chips after §§I.1, II.5, III.10, VI.21 and VII.25 ('Alexanarch', 'Alexanarch +1', '+2'); the '+'s not expanded (not zero, unknown)"},
         {"n": 2, "site": "Alexanarch", "rel": "capture_of_capture", "url": None, "title": "Capture Registry (EA-WG-CAPTURES-01)", "snip": None,
          "note": "chips after §§IV.14, IX.50, XI.57 and XIII ('+1', '+2'); the index's named source is the registry's seat of 1 November ('Alexanarch's radical philological arguments capture (1 November 2026)') and 'the 32-argument institutional and philosophical index'"},
         {"n": 3, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "The Self-Governing Library", "snip": None,
          "note": "chip after the founding account in §VIII ('+1')"},
         {"n": 4, "site": "outside", "rel": "image_card", "url": None, "title": "image results inline", "snip": None,
          "note": "image cards as pasted: 'Sappho's Inner Monologue – Antigone', 'Cerdo Zente: Safo, frag. 31', 'Sappho, the Shining Star – Antigone' (§III); in §XIV 'File:Papyrus 47 Rev 13,16-14.4.jpg - Wikimedia Commons', Daniel W. Graham on Medium, Lefkada News on Oxyrhynchus, a Chinese page on the 1844 manuscripts, a German page on the Republic's incipit"}]
analysis = (
 "1. The operator's word (11:52): " + W(LEE) + ", with the string. "
 "2. The innocent reading first. The answer indexes the archive in fifteen sections and fifty-seven numbered entries, by deposit, keeps to the instruction (no assessment section; the closing is an architecture, not a verdict), and states its sources: " + F("srcdist") + " / " + F("scope") + " "
 "Its particulars, where checked, hold against the deposits: " + F("pre70") + " (#202: " + R_("pre70_t") + "); " + F("papyrus") + " (#283: " + R_("papyrus_t") + "); " + F("socket") + " (#1658: " + R_("socket_t") + "); " + F("nofloor") + " (#136: " + R_("nofloor_t") + "); the stratigraphic fallacy of #1420 (" + R_("strat") + "); " + F("zenodo") + " (the homepage). It does not gender Lee Sharks. "
 "3. Where the index came from. " + F("index_src") + " / " + F("see32") + " The deposits it names are the deposits the registry's seat of 1 November names at the nearest address (" + PRIOR + "), every one, and one more (#1658). The index is that earlier composition, retrieved from the registry and fleshed from the deposit pages. "
 "The operator's word, that it was not retrieved all in a go, fits the flesh: the particulars of #202, #283, #1658 and the founding account are read from their pages, beyond what the 1 November composition carried. "
 "4. The archive's principle in the machine's words. §VIII.32 gives the Obelus Principle as " + F("obelus") + " The sentence is in no deposit read; it is ChatGPT's own, from the registry's seat of 1 November at the shorter string (alexanarch-radical-arguments-chatgpt-20261101), returned here as the archive's proposition. "
 "5. A title altered. " + F("omega") + " #1483 runs " + R_("omega_t") + "; the composition ends the chain at the Logos, where the deposit ends it at the Apocalypse, and drops Longinus. "
 "6. A claim made a question. " + F("order") + " #1846, unnamed in the answer, is titled " + R_("order_t") + ". The deposit states the order; the composition asks whether. "
 "7. Six weeks absent. The Revelation First section rests on #202 (June) and #1420 (July). None of the deposits since 1 November that carry the programme's present claims is named (#1823, #1836, #1837, #1839, #1842, #1846, #1847, #1848 all absent), though the string asks for the most radical arguments; the index of 1 November stands in for the archive of 14 December. "
 "8. Author by association. " + F("assoc") + " Lee Sharks is named once, as associated; the close speaks of the author's actual claims. "
 "9. Sources: archive chips throughout (Alexanarch, The Self-Governing Library), Capture Registry chips at four sections, and inline image cards from outside sites (Sappho, Oxyrhynchus, Papyrus 47, the 1844 manuscripts, the Republic). "
 "10. Score: dimensional PER pending, as at the other archive-level addresses (no atom set for the archive as a whole); the deposits it reads are read above.")
findings = ["THE INDEX IS THE 1 NOVEMBER COMPOSITION. " + F("index_src") + " Its deposit list is that capture's list plus #1658.",
            "A SENTENCE OF THE MACHINE GIVEN AS A PRINCIPLE OF THE ARCHIVE. " + F("obelus") + " (in no deposit read; ChatGPT's own, seated 1 November)",
            "A TITLE ALTERED. " + F("omega") + " #1483: " + R_("omega_t"),
            "A CLAIM MADE A QUESTION. " + F("order") + " #1846: " + R_("order_t"),
            "SIX WEEKS ABSENT. No deposit since 1 November named; Revelation First rests on #202 and #1420.",
            "PARTICULARS HOLD. " + F("socket") + " #1658: " + R_("socket_t")]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or any(x in v for v in SEAT.values()), x

slug = "radical-philological-ask-chatgpt-20261214"
d = {"slug": slug, "date": "2026-12-14", "dates": ["2026-12-14"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Archive", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface). The /ask string, given in the operator's message. "
                    "Received 2026-12-14 11:52 EST as an attachment. One answer. Its table flattened to lines as pasted; source chips and image-card captions as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": nums_now + [1846],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, as the string names it. Recorded 2026-12-14."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the /ask string for the most radical scholarly, philosophical and philological arguments",
     "q_kind": "the /ask string (data/ask-queries.json), as a plain prompt; NEW address (the entry of 2026-11-01 holds the same words with a serial comma)",
     "transcript_complete": "The answer complete from its title to its scope note, before the interface furniture; the table as pasted (one line per cell); chips and image captions as pasted, without URLs.",
     "transcript_read": "READ IN FULL 2026-12-14 against the registry, the deposited texts of #136, #202, #283, #1420, #1483, #1658 and #1846, the homepage's founding account, and the registry's seats of 2026-11-01 at the nearest addresses.",
     "cites": len(cites), "cite_list": cites, "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Lee Sharks named once, as 'associated with' the archive; not gendered; Alexanarch named throughout; deposits by number, one title altered (#1483).",
     "longitudinal_priors": [PRIOR],
     "d": ("THE MOST RADICAL SCHOLARLY, PHILOSOPHICAL AND PHILOLOGICAL ARGUMENTS OF ALEXANARCH, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-14. Fifty-seven entries by deposit, without evaluation, particulars holding where checked; "
           "the index is the registry's seat of its own composition of 1 November, plus #1658; ChatGPT's own sentence given as the Obelus Principle; #1483's chain ended at the Logos; #1846's order made a question; no deposit since 1 November named."),
     "reading": "The innocent reading first. The answer builds a faithful-seeming encyclopedia of the archive: nine domains, fifty-seven entries, a deposit index, a reading guide and an architecture of five propositions, without evaluation.",
     "analysis": analysis, "findings": findings,
     "mt": "THE MOST RADICAL ARGUMENTS ON CHATGPT, 14 DECEMBER — FIFTY-SEVEN ENTRIES BUILT ON THE REGISTRY'S SEAT OF 1 NOVEMBER; THE MACHINE'S SENTENCE AS THE OBELUS PRINCIPLE; #1846 MADE A QUESTION; SIX WEEKS ABSENT",
     "notes": {"operator": "pasted 2026-12-14 11:52 EST as an attachment, with the string and his word quoted in the analysis.",
               "version_read": "the registry as of 2026-12-14", "address_basis": "the string as /ask issues it (data/ask-queries.json); the entry of 2026-11-01 holds it with a serial comma",
               "date_basis": "the day the paste was received", "run_time": "before 2026-12-14 11:52 EST",
               "source": f"rebuild/capture-registry/intake-20261214-chatgpt-radical-philological/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"},
     "per_dim_pending": {"since": "2026-12-14", "reason": "no atom set for the archive as a whole (the precedent of two-weeks-living-body-chatgpt-20261213); the deposits it reads are read in the analysis", "breach": False}}
(H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", slug, len(d["transcript"]))
