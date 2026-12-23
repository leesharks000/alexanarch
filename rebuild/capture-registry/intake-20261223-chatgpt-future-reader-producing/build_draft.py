"""Draft: one conversation pasted by the operator 2026-12-23 02:47 EST, the opening string given in the same message, verbatim:
  ChatGPT — "What is the Future Reader framework producing and attempting to produce, practically?"
One answer. Signed out, incognito (operator defaults; the paste shows the unauthenticated interface). NEW address. Seated under the standing word (2026-12-03 06:58).
    python3 rebuild/capture-registry/intake-20261223-chatgpt-future-reader-producing/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261223-chatgpt-future-reader-producing/future-reader-producing-practically-chatgpt-20261223.json --seat"""
import json, pathlib, re, hashlib, unicodedata, subprocess
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8"))
def has(s, text): assert NF(s) in NF(sp(text)), s; return s
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

N = "run-future-reader-producing-chatgpt.txt"
R = (H / N).read_text(encoding="utf-8")
Q = "What is the Future Reader framework producing and attempting to produce, practically?"
assert not any(e.get("q") == Q for e in CAPS.values())
A = R[R.index("Log in") + len("Log in"):R.index("ChatGPT is AI and can make mistakes.")].strip("\n")
assert A.startswith("The Future Reader framework is attempting to do something more ambitious") and A.rstrip().endswith("central practical ambition of the Future Reader framework.")
assert A.count("\nAlexanarch\n+1\n") == 2 and A.count("\nalexanarch.org\n") == 1 and A.count("Sappho") == 1
for x in ["Sharks", "Cranes", "Revelation", "Academy", "Testament", "etrocausal", "RCF", "#", "AXN", "Crimson", "φαίνεταί", "ΦΑΙΝΕΤΑΙ"]: assert x not in A, x
S = {"open": has("It is attempting to produce the conditions under which a future intelligence can discover, reconstruct, understand, and extend a body of work that the present intellectual environment may not yet be capable of understanding.", A),
     "bring": has("It is trying to help bring that audience into existence.", A),
     "seq": has("Work → durable trace → new interpretive competence → future reader.", A),
     "prior": has("The Ontological Prior explicitly describes the progression:", A),
     "incomp": has("The framework explicitly distinguishes productive incomprehension from bad writing, missing information, confusion, and communication failure.", A),
     "prosp": has("The idea of prospective provenance is especially relevant: a document should not merely survive, but retain enough identity and contextual relationships to be recognized when encountered by a future information system.", A),
     "cap": has("For example, the Sappho Future Reader capture documents a Google AI Overview reconstructing elements of the framework from several sources, while also examining its attribution and reuse of previous AI-generated language.", A),
     "neglect": has("It also insists that neglect does not automatically establish greatness: the archive must actively maintain the conditions for future reception.", A),
     "demo": has("The distinction matters because a functioning archive is demonstrable. The successful creation of a new intellectual tradition is not yet demonstrable simply because the archive exists.", A),
     "genesis": has("Reader-genesis: Human or machine readers acquire demonstrably new capabilities through engagement with the work, and those capabilities persist into subsequent encounters.", A),
     "close": has("What must we create today so that someone—or something—will become capable of reading it tomorrow?", A)}
P = seat(1037)
for s in ["it participates in bringing that person into being: work → durable trace → new interpretive competence → future reader.",
          "The Ex Nihilo Inversion: Reader-Genesis",
          "That reading would make the principle unfalsifiable and convert neglect into automatic evidence of greatness",
          "The work must preserve the material conditions from which such a reader could emerge",
          "present popularity is not proof; present silence is not disproof.",
          "Low contemporary traffic may measure enclosure, severed infrastructure, obscurity, or distribution failure; it does not prove construction failed."]:
    has(s, P)
assert REG[1037]["title"].startswith("EA-PRIOR-00 v1.0: §0.0 The Ontological Prior")
# checked absent from every seated text: the phrase the answer attributes to the framework
TX = sorted((ROOT / "data/texts").glob("*-text.md"))
assert not any("productive incomprehension" in p.read_text(encoding="utf-8", errors="replace").lower() for p in TX)
assert not any("bad writing" in p.read_text(encoding="utf-8", errors="replace").lower() for p in TX)
has("A prospective provenance anchor can establish priority over a concept before the concept enters public discourse.", seat(43))
has("prospective provenance anchoring, \"instructions to the future about how to tag the past\"", seat(1660))
assert REG[1862]["title"].startswith("The Future Reader: Inscription, Voice, and Historical Embodiment") and REG[1862]["date"] == "2026-12-19"
assert REG[1270]["title"].startswith("ΦΑΙΝΕΤΑΙ ΜΟΙ: Sappho 31 and the Inscription of the Future Reader")
PRIORS = ["future-reader-arguments-chatgpt-20261219", "future-reader-relations-chatgpt-20261219"]
for p in PRIORS: assert p in CAPS, p

TR = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The opening string as given by the operator 2026-12-23 02:47 EST, verbatim. "
      "One answer as pasted. Tables and the two models flattened (pasted as alternating lines); source chips 'Alexanarch' (twice, with '+1') and 'alexanarch.org' (once); the interface furniture cut.]"
      f"\n\n[QUERENT] {Q}\n\n[SYSTEM] {A}")

an = ("1. The innocent reading first, in full. One answer: " + W(S["open"]) + " Two outputs, an infrastructure and a reader (" + W(S["bring"]) + "); a table of six layers from intellectual production to reader-genesis; five real-world objectives (an archive that survives its creator, a work that grows intelligible, an infrastructure for machine readers, the Capture Registry as a record of reception, a different relation between creation and recognition); "
      "a division of what is produced from what is aspired to; five tests of success; and a model of transmission, ending " + W(S["close"]) + "\n"
      "2. Where it holds at grain. The production sequence is the Ontological Prior's, word for word, and named: " + W(S["seq"]) + " (#1037: 'it participates in bringing that person into being: work → durable trace → new interpretive competence → future reader.'). 'Reader-genesis' is #1037's own term (§III, 'The Ex Nihilo Inversion: Reader-Genesis'). "
      "The anti-closure is #1037 §VI at grain: " + W(S["neglect"]) + " for 'convert neglect into automatic evidence of greatness' and 'The work must preserve the material conditions from which such a reader could emerge'. The closing division, " + W(S["demo"]) + ", is the framework's own standard ('present popularity is not proof; present silence is not disproof'), held as the framework holds it.\n"
      "3. Two attributions not found. (a) " + W(S["incomp"]) + " Neither 'productive incomprehension' nor 'bad writing' occurs in any seated text; the nearest distinction is #1037's on silence, not difficulty ('Low contemporary traffic may measure enclosure, severed infrastructure, obscurity, or distribution failure'). The distinction is composed and given to the framework as explicit. "
      "(b) " + W(S["prosp"]) + " Prospective provenance is the archive's term in retrocausal canon formation (#43: 'A prospective provenance anchor can establish priority over a concept before the concept enters public discourse'; #1660, 'instructions to the future about how to tag the past'), moved into the Future Reader without the line it belongs to, and widened from priority to survival. "
      "The example capture is given without a slug, address or date: " + W(S["cap"]) + "\n"
      "4. The framework without its origin. 'Sappho' occurs once, as the name of a capture. The framework's source, Sappho 31 read as the inscription of the future reader (ΦΑΙΝΕΤΑΙ ΜΟΙ, #1270; Sappho's Future Reader, #1645), is not reached; nor its general statement, The Future Reader: Inscription, Voice, and Historical Embodiment (#1862, 19 December), with its extension to the Academy, Revelation and the Testament. "
      "No author is named: 'Sharks' does not occur. The framework is read as an archival programme, from #1037 and the Capture Registry, not as a reading of a poem.\n"
      "5. Furniture. Chips 'Alexanarch' twice (with '+1') and 'alexanarch.org' once. A six-row table, two five- and six-step models and two lists pasted as alternating lines. No identifier, no work by title but the Ontological Prior.")
fi = ["THE ONTOLOGICAL PRIOR'S SEQUENCE QUOTED WORD FOR WORD AND NAMED: WORK → DURABLE TRACE → NEW INTERPRETIVE COMPETENCE → FUTURE READER (#1037); READER-GENESIS AND THE ANTI-CLOSURE CLAUSE AT GRAIN. " + W(S["seq"]),
      "'PRODUCTIVE INCOMPREHENSION' DISTINGUISHED FROM 'BAD WRITING' GIVEN AS THE FRAMEWORK'S EXPLICIT DISTINCTION; NEITHER PHRASE IN ANY SEATED TEXT. " + W(S["incomp"]),
      "PROSPECTIVE PROVENANCE MOVED FROM RETROCAUSAL CANON FORMATION (#43, #1660) INTO THE FUTURE READER, WIDENED FROM PRIORITY TO SURVIVAL. " + W(S["prosp"]),
      "THE FRAMEWORK WITHOUT ITS ORIGIN: SAPPHO 31 (#1270, #1645) AND THE GENERAL STATEMENT (#1862) NOT REACHED; NO AUTHOR NAMED. " + W(S["cap"]),
      "THE CLOSING DIVISION HELD TO THE FRAMEWORK'S OWN STANDARD: A FUNCTIONING ARCHIVE DEMONSTRABLE, A NEW TRADITION NOT YET. " + W(S["demo"])]
d = dict(surface="ChatGPT", surfaces=["ChatGPT"],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
         ev="paste", imgs=[], s="Archive", turns=1, date="2026-12-23", dates=["2026-12-23"],
         slug="future-reader-producing-practically-chatgpt-20261223", q=Q, transcript=TR, transcript_raw=R, longitudinal_priors=PRIORS,
         related_deposits=[1037, 1862, 1270, 1645, 43, 1660],
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "the Future Reader framework (#1270, #1645, #1862; the Ontological Prior, #1037). Recorded 2026-12-23."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
         q_kind="the framework asked for by what it produces and attempts to produce, practically; no archive or author named. NEW address; nearest seated 'What are the arguments in “The Future Reader: …”' (ChatGPT, 2026-12-19).",
         transcript_complete="One answer, complete as pasted, from 'The Future Reader framework is attempting' to 'central practical ambition of the Future Reader framework.'",
         transcript_read="READ IN FULL 2026-12-23 against the seated texts of #1037, #43 and #1660, and every seated text for the two phrases not found.",
         cites=2,
         cite_list=[{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None, "note": "source chip as pasted, twice, with '+1'"},
                    {"n": 2, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": "alexanarch.org", "snip": None, "note": "source chip as pasted, once"}],
         per_v={"author": False, "inst": True, "id": False, "src": True},
         per_note="Retained: the institution (Alexanarch, the Capture Registry), the sources (the two chips), one work by title (the Ontological Prior) with its sequence verbatim. Lost: the author (not named), every identifier, the framework's founding works (#1270, #1645, #1862).",
         per_dim_pending={"since": "2026-12-23", "reason": "no atom set for the framework as a whole; the composition reaches #1037 by title and none of the framework's founding works, so the dimensional reading waits on a set for the Future Reader"},
         d=("WHAT IS THE FUTURE READER FRAMEWORK PRODUCING AND ATTEMPTING TO PRODUCE, PRACTICALLY?, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-23, ONE ANSWER. The Ontological Prior's sequence verbatim; two attributions not found; "
            "prospective provenance moved from RCF; Sappho 31 and #1862 not reached; no author named."),
         reading="The innocent reading first. One answer: two outputs (an infrastructure and a reader), six layers of production, five objectives, a division of the produced from the aspired, five tests, and a model of transmission in which the archive produces its own reception.",
         es_pending={"reason": "the screen misfired: the one 'name credited' is the capture 'Sappho Future Reader', read as a person; the author is lost (per_v) and no third party is credited with the framework"}, analysis=an, findings=fi,
         mt="WHAT IS THE FUTURE READER FRAMEWORK PRODUCING, PRACTICALLY, CHATGPT — #1037 VERBATIM; TWO ATTRIBUTIONS NOT FOUND; THE FRAMEWORK WITHOUT SAPPHO 31",
         notes={"operator": "the opening string given 2026-12-23 02:47 EST with the conversation attached as a file", "date_basis": "the day received",
                "source": f"rebuild/capture-registry/intake-20261223-chatgpt-future-reader-producing/{N}, the paste unchanged (sha256 {sha(R)})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
