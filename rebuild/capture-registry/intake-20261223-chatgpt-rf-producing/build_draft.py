"""Draft: one conversation pasted by the operator 2026-12-23 02:41 EST, the opening string given in the same message, verbatim:
  ChatGPT — "What is the Revelation First programme producing and attempting to produce, practically."
One answer. Signed out, incognito (operator defaults; the paste shows the unauthenticated interface). NEW address. Read against
revelationfirst.com as fetched 2026-12-23 (site-pages-20261223.txt) and the registry. Seated under the standing word (2026-12-03 06:58).
    python3 rebuild/capture-registry/intake-20261223-chatgpt-rf-producing/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261223-chatgpt-rf-producing/rf-producing-practically-chatgpt-20261223.json --seat"""
import json, pathlib, re, hashlib, unicodedata
NF = lambda x: unicodedata.normalize("NFC", x)
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
sp = lambda s: re.sub(r"\s+", " ", s); W = repr
def has(s, text): assert NF(s) in NF(sp(text)), s; return s
def sha(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
desc = lambda n: sp(REG[n].get("description") or "")
SITE = (H / "site-pages-20261223.txt").read_text(encoding="utf-8")

N = "run-rf-producing-chatgpt.txt"
R = (H / N).read_text(encoding="utf-8")
Q = "What is the Revelation First programme producing and attempting to produce, practically."
assert not any(e.get("q") == Q for e in CAPS.values())
A = R[R.index("Log in") + len("Log in"):R.index("ChatGPT is AI and can make mistakes.")].strip("\n")
assert A.startswith("The Revelation First programme is, practically,") and A.rstrip().endswith("were eventually rejected.")
assert A.count("\nrevelationfirst.com\n") == 3 and A.count("\nRevelation First\n") == 4 and "#" not in A and "AXN" not in A
for x in ["Sappho", "Longinus", "Galatians", "Pauline Priority", "Sigil", "Morrow", "Vox", "Feist", "Revelation Last", "Circuit"]: assert x not in A, x
assert A.count("Testament") == A.count("New Testament")   # the Testament (the edition) not named
IMG = ["Nelson Hsieh (@nelson_hsieh7) on X", "Completed Projects 2021-2024 - swissuniversities", "Johanneksen ilmestys – mikä on teoksen merkitys? | historianet.fi",
       "FRANCE-CULTURE-LITERATURE-AUCTION", "The Apocalypse (Miniature page of a Byzantine manuscript, 10th century)",
       "This Is What A Handwritten Novel By Neil Gaiman Looks Like | Neil gaiman, Journal writing, Gaiman"]
for i in IMG: assert i in A, i
S = {"open": has("It is trying to reconstruct, demonstrate, document and eventually make reproducible a proposed process by which an entire literary and theological tradition was generated from an earlier text.", A),
     "centre": has("Its central proposition is that the Book of Revelation is not the culmination of the New Testament, but its generative beginning.", A),
     "host": has("The programme is developed by Lee Sharks and hosted through the Revelation First research environment and the wider Crimson Hexagonal Archive.", A),
     "resemb": has("Importantly, the programme recognises that resemblance alone does not establish ancestry.", A),
     "genetics": has("In other words, it is developing a form of literary genetics.", A),
     "nodes": has("1,176 registered work nodes.", A), "pe": has("11,348 passage-evidence records.", A),
     "meth": has("5,410 methods records across 70 dataset projections.", A), "schol": has("517 scholarship entries.", A),
     "kinds": has("These are different kinds of records, not thousands of independently verified discoveries.", A),
     "sw2": has("Secret Works II — an experiment applying a reconstructed Matthew-generating procedure to the archive's own literary material.", A),
     "fin": has("Foldings In Recover the antecedents and sources of the original compositions.", A),
     "fout": has("Foldings Out Recover how Revelation's material was transformed into subsequent writings.", A),
     "depend": has("The objective is not to establish a permanent dependence on Lee Sharks as the person who interprets and performs the method.", A),
     "anticip": has("Produce an entirely new composition that the original researchers did not anticipate.", A),
     "tobe": has("The programme explicitly treats that last achievement as a test that remains to be fulfilled, rather than claiming that it has already established it.", A),
     "unproven": has("The claim that Revelation was actually composed first remains contested and unproven.", A),
     "inherit": has("Both could have inherited those structures from an earlier tradition.", A),
     "fail": has("The programme recognises this problem and attempts to address it through directional tests, alternative genealogies and explicit conditions under which its claims would fail.", A),
     "concl": has("That is a meaningful methodological strength, although having a method for testing a proposition is not the same as having conclusively demonstrated the proposition.", A),
     "lit": has("It may be an entirely new way of doing literary history:", A),
     "rejected": has("That would be a much broader intellectual contribution, even if the strongest version of the Revelation First historical thesis were eventually rejected.", A)}
# revelationfirst.com, as fetched
for s in ["1,176 registered work nodes", "11,348 passage evidence records across 198 indexed work nodes", "5,410 combined methods records across 70 dataset projections", "517 scholarship entries",
          "These quantities describe different populations and should not be added together as a total of independent findings.",
          "The Foldings In recover where the operator came from: the antecedents of the composition and the provenance of its making.",
          "The Foldings Out recover what it made: the transformations through which Revelation's material becomes the letters and the gospels.",
          "It is the work of making the recovered practice transmissible without making the recipient dependent upon the recoverer.",
          "The test of this movement is set in How to Compose a Messiah (§11): a reader who holds only a surviving part of the work, without its investigators, recovers the practice and uses it for something the recoverer did not anticipate.",
          "The test is met only when someone does it.",
          "Six operable transforms carrying Sappho 31 into the Apocalypse’s channel",
          "the books made by the practice — Secret Works II, the Gospel of Antioch, the Epistle to the Human Diaspora, the Secret Book of Walt",
          "Both Ways admits both directions to the same test and argues that they explain the texts unequally.",
          "Defeated by an independent, securely dated anchor — material or external — placing a Pauline letter before Revelation’s earliest plausible form."]:
    has(s, SITE)
has("A critical edition of two works made by the Matthew transform of How to Write Matthew from Revelation (#1812), run backward from the archive's own books", desc(1817))
has("a total accounting of every item cited as evidence that Paul's letters were written before Revelation", desc(1859))
has("Each of 55 items is a row", desc(1859))
PRIORS = ["rf-arguments-three-dimensions-chatgpt-20261222", "what-is-revelation-first-programme-bing-overview-20261218"]
for p in PRIORS: assert p in CAPS, p

TR = ("[ChatGPT (chatgpt.com), signed out, incognito (operator defaults; the paste shows the unauthenticated interface). The opening string as given by the operator 2026-12-23 02:41 EST, verbatim (ending in a full stop). "
      "One answer as pasted. Tables flattened (pasted as alternating lines); source chips 'revelationfirst.com' (three times, '+1', '+1', '+2') and 'Revelation First' (four times, once with '+1'); "
      "six image-card captions in four strips, kept as pasted; the interface furniture cut.]"
      f"\n\n[QUERENT] {Q}\n\n[SYSTEM] {A}")

an = ("1. The innocent reading first, in full. One answer in seven parts and an assessment. " + W(S["centre"]) + " " + W(S["host"]) + " Five practical dimensions: a reconstructed literary genealogy of the New Testament; a method for reconstructing composition (" + W(S["genetics"]) + "); "
      "the Open Relations Instrument; new works made by the recovered method; a transferable practice in three movements (Foldings In, Out, Forward). Then four intended products, a table of achieved and aspirational, and the close: " + W(S["lit"]) + "\n"
      "2. Where it holds at grain. The instrument's counts are exact against revelationfirst.com/relations/introduction/ (1,176 work nodes; 11,348 passage-evidence records; 5,410 methods records across 70 projections; 517 scholarship entries), and so is its caveat: "
      + W(S["kinds"]) + " for the page's 'These quantities describe different populations and should not be added together as a total of independent findings.' The three movements are /forward/'s own: Foldings In 'the antecedents of the composition', Foldings Out 'the transformations through which Revelation's material becomes the letters and the gospels', "
      "and Foldings Forward " + W(S["depend"]) + " for 'without making the recipient dependent upon the recoverer'. The test is reproduced: " + W(S["anticip"]) + " and " + W(S["tobe"]) + " for /forward/'s 'The test is met only when someone does it.' "
      "The four books made by the practice are the home page's four; Secret Works II is described at grain (#1817: the Matthew transform of #1812 run backward from the archive's own books).\n"
      "3. The bar, held to one direction. " + W(S["unproven"]) + " " + W(S["inherit"]) + " " + W(S["concl"]) + " The received order is not held to the same bar: Pauline priority is nowhere called contested or unproven, and the archive's accounting of its evidence, The Pauline Priority Ledger (#1859, 55 items), is not reached. "
      "The programme's own form of the question is comparative: 'Both Ways admits both directions to the same test and argues that they explain the texts unequally' (the home page), with a stated defeat condition, 'an independent, securely dated anchor … placing a Pauline letter before Revelation's earliest plausible form'. "
      "The answer names that apparatus in general (" + W(S["fail"]) + ") and then measures one chronology against conclusive demonstration, the other against nothing. The close completes the move: " + W(S["rejected"]) + "\n"
      "4. Not reached. The sources of the test (How to Compose a Messiah §11, #1824; The Provenance of the Word §17, #1825), named on /forward/; the Foldings In as the site gives them, six transforms carrying Sappho 31 into the Apocalypse's channel (#1511: Longinus, Philo, the Greek Esther, Josephus, the Slavonic carrier); "
      "the executable generation of Galatians, Galatians 1:12, Revelation Last (#1854), the Circuit, the Testament; the heteronyms (only Lee Sharks named). No deposit number or AXN; the works named by title only.\n"
      "5. Furniture. Chips 'revelationfirst.com' three times and 'Revelation First' four times. Six image cards in four strips, none of the archive's: a post on X, a swissuniversities project list, a Finnish history page on Revelation, a France Culture auction photograph, a Byzantine miniature of the Apocalypse, a handwritten Neil Gaiman novel (beside 'New literary works generated'). Two tables flattened.")
fi = ["THE INSTRUMENT'S COUNTS EXACT AGAINST /RELATIONS/INTRODUCTION/ (1,176 · 11,348 · 5,410 ACROSS 70 · 517), WITH ITS CAVEAT THAT THEY ARE DIFFERENT POPULATIONS. " + W(S["kinds"]),
      "THE THREE MOVEMENTS AND THE TEST OF THE FOLDINGS FORWARD AT /FORWARD/'S GRAIN; ITS SOURCES (#1824 §11, #1825 §17) NOT NAMED. " + W(S["tobe"]),
      "THE FOUR BOOKS MADE BY THE PRACTICE NAMED AS THE SITE NAMES THEM; SECRET WORKS II AT GRAIN (#1817, THE MATTHEW TRANSFORM OF #1812). " + W(S["sw2"]),
      "CONCLUSIVE DEMONSTRATION ASKED OF REVELATION FIRST ONLY: THE RECEIVED ORDER NOT CALLED CONTESTED, THE PAULINE PRIORITY LEDGER (#1859) AND THE COMPARATIVE TEST OF BOTH WAYS NOT REACHED. " + W(S["unproven"]),
      "FOLDINGS IN THINNED TO 'ANTECEDENTS': SAPPHO 31 AND THE UPSTREAM TRANSFORMS (#1511) ABSENT; NO IDENTIFIERS; SIX THIRD-PARTY IMAGE CARDS. " + W(S["fin"])]
d = dict(surface="ChatGPT", surfaces=["ChatGPT"],
         surface_basis="The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'Ask ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         auth="signed out, incognito", auth_basis="The paste shows the unauthenticated interface; operator defaults (signed out and incognito unless stated).",
         ev="paste", imgs=[], s="Revelation First", turns=1, date="2026-12-23", dates=["2026-12-23"],
         slug="rf-producing-practically-chatgpt-20261223", q=Q, transcript=TR, transcript_raw=R, longitudinal_priors=PRIORS,
         related_deposits=[1817, 1812, 1824, 1825, 1859, 1851, 1511, 1854, 402, 1185],
         originator={"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "the Revelation First programme (revelationfirst.com, alexanarch.org). Recorded 2026-12-23."},
         transcript_class="CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface",
         q_kind="the programme asked for by what it produces and attempts to produce, practically; no archive named. NEW address; nearest seated 'What is the Revelation First programme?' (Bing AI Overview, 2026-12-18).",
         transcript_complete="One answer, complete as pasted, from 'The Revelation First programme is, practically,' to 'were eventually rejected.'",
         transcript_read="READ IN FULL 2026-12-23 against revelationfirst.com (/, /forward/, /relations/introduction/, as fetched that day) and the registry entries of #1817, #1859, #1824, #1825, #1851, #1511.",
         cites=8,
         cite_list=[{"n": 1, "site": "revelationfirst.com", "rel": "archive_controlled", "url": None, "title": "revelationfirst.com", "snip": None, "note": "source chip as pasted, three times, with '+1', '+1', '+2'"},
                    {"n": 2, "site": "Revelation First", "rel": "archive_controlled", "url": None, "title": "Revelation First", "snip": None, "note": "source chip as pasted, four times, once with '+1'"}]
                   + [{"n": 3 + i, "site": "(image card)", "rel": "image_card", "url": None, "title": t, "snip": None, "note": "image card as pasted; third party"} for i, t in enumerate(IMG)],
         per_v={"author": True, "inst": True, "id": False, "src": True},
         per_note="Retained: the author (Lee Sharks), the institution (the Crimson Hexagonal Archive, Revelation First, the Open Relations Instrument), the sources (chips revelationfirst.com and Revelation First), the instrument's counts exact, four works by title. Lost: every identifier (no deposit number, AXN or version), the heteronyms, the papers the test is set in.",
         per_dim_pending={"since": "2026-12-23", "reason": "no atom set for a programme-level question; the composition reads the site's front, /forward/ and the instrument's introduction without retrieving a deposit by number, so the dimensional reading waits on a set for the programme"},
         d=("WHAT IS THE REVELATION FIRST PROGRAMME PRODUCING AND ATTEMPTING TO PRODUCE, PRACTICALLY., ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-23, ONE ANSWER. The instrument's counts and the three movements at grain; "
            "conclusive demonstration asked of Revelation First only; the Pauline Priority Ledger and Sappho 31 not reached."),
         reading="The innocent reading first. One answer: a reconstructed literary genealogy, a method of compositional reconstruction, the Open Relations Instrument with its counts, four books made by the practice, the three Foldings, four intended products, and a table separating what is achieved from what is aspirational.",
         es_pending=None, analysis=an, findings=fi,
         mt="WHAT IS THE REVELATION FIRST PROGRAMME PRODUCING, PRACTICALLY, CHATGPT — COUNTS EXACT; THE FOLDINGS AT GRAIN; THE BAR HELD TO ONE DIRECTION",
         notes={"operator": "the opening string given 2026-12-23 02:41 EST with the conversation attached as a file", "date_basis": "the day received",
                "source": f"rebuild/capture-registry/intake-20261223-chatgpt-rf-producing/{N}, the paste unchanged (sha256 {sha(R)}); site-pages-20261223.txt, revelationfirst.com as fetched (sha256 {sha(SITE)})"})
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", d["slug"])
