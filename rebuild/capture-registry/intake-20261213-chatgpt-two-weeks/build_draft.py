"""Draft: one signed-out ChatGPT run pasted by the operator 2026-12-13 21:47 EST, his query given in the same message.
Seated under the standing word (pasted compositions are seated by default). Routing: NEW address (no seated capture holds this
string; the nearest wordings are two-weeks-living-body-chatgpt-20261102 and two-weeks-work-living-body-chatgpt-20261103).
    python3 rebuild/capture-registry/intake-20261213-chatgpt-two-weeks/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261213-chatgpt-two-weeks/two-weeks-living-body-chatgpt-20261213.json --seat"""
import json, pathlib, re, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s)
NS = (1823, 1834, 1836, 1837, 1843, 1845, 1847)
SEAT = {n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")) for n in NS}
HOME = sp((ROOT / "index.html").read_text(encoding="utf-8"))
W = repr
NAME = "run-two-weeks-20261213.txt"
Q = "Read the last two weeks of work on alexanarch.org through 13 Dec 2026 as a living body of thought. Ground in reading, archival context and historical import."
assert not [e for e in CAPS if (e.get("q") or "").strip().lower() == Q.lower()]
raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("Log in to connect your other apps", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("Alexanarch, 30 November–13 December 2026") and A.endswith("requiring sustained external historical and textual testing.")
assert "Sharks" not in A

S = {"q1": "How does something become historically real as an intellectual object, and how can we recover the process by which it became what later generations believe it to have been?",
     "erasing": "#1823, Erasing the Reader — investigates Galatians 1:12 and Paul's claim to have received his gospel through a revelation of Jesus Christ.",
     "notproof": "A proposed generative reconstruction is not itself proof of historical dependence.",
     "answerable": "The strongest version of this programme will need to make its reconstructions answerable to linguistic, manuscript, chronological and literary evidence, including evidence that might disconfirm the hypothesis.",
     "preserv": "Preservation does not establish provenance.",
     "perplexity": "A reader's field of vision can become confused with the historical field itself.",
     "three": "These are three different propositions.",
     "correction": "That is a meaningful correction, not simply a change in tone.",
     "printed": "A proposed architecture of the New Testament in which Revelation occupies the middle, the book is printed twice, and the two directions of reading disclose different relations.",
     "morrow": "Talos Morrow's complementary composition. The 121 numbered paragraphs and twelve paragraphs of the coda are answered from the opposite direction, beginning with the received text and its evidentiary ground.",
     "notyet": "They have not.",
     "confuse": "The archive's ambition is strongest when it does not confuse the imaginative power of a reconstruction with its evidentiary standing.",
     "custody": "The books were not simply preserved; their compositional history was taken into custody.",
     "reclass": "The resulting thesis is that the history of Christianity may have involved not merely the preservation and development of an inherited literature, but the appropriation and reclassification of a literary inheritance.",
     "judgment": "It moves from textual criticism to historical judgment.",
     "founded": "Alexanarch was founded on 19 June 2026, following Zenodo's termination of access to approximately 870 deposits representing 1,817 DOIs.",
     "wrong": "The project must be able to discover that a proposed relationship is wrong.",
     "founder": "Its principles must apply to its founder, its preferred historical hypotheses and its own editorial decisions.",
     "distinctions": "The archive needs to retain distinctions between originating an idea, directing a composition, executing a procedure, editing a result and accepting responsibility for publication.",
     "danger": "Its greatest danger is to mistake the power of its own reconstructions for proof.",
     "drama": "The tension between those two things is not peripheral to the work. It is now the central drama of the work.",
     "hypo": "The Revelation First thesis, in particular, remains a hypothesis requiring sustained external historical and textual testing.",
     "proposition": "Intellectual history is not simply the history of ideas that survived. It is the history of the processes by which ideas were produced, transmitted, attributed, recognized, transformed, appropriated and sometimes made impossible to recognize."}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
T = {"firstline": (1837, "The Citation Is by First Line"),
     "stolen": (1847, "If Revelation is first, what the received account calls preservation was a taking."),
     "envy": (1847, "The history of the West becomes a history of brute envy."),
     "otherhalf": (1847, "What happened to it is part of what it said."),
     "elsewhere": (1847, "The case for Revelation First is made elsewhere, at length:"),
     "spec": (1845, "openly highly speculative"),
     "wrong1836": (1836, "Revelation First could be wrong about a relation and the question of custody would stand")}
bad = [k for k, (n, s) in T.items() if s not in SEAT[n]]; assert not bad, bad
assert "severing 871 DOIs across approximately 870 deposits" in HOME and "Maps 1,817 defunct Zenodo DOIs to live Alexanarch records" in HOME
F = lambda k: W(S[k]); R_ = lambda k: W(T[k][1])
cites = [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None, "note": "inline chips, several with '+1', unexpanded (not zero, unknown)"},
         {"n": 2, "site": "alexanarch.org", "rel": "archive_controlled", "url": None, "title": "alexanarch.org", "snip": None, "note": "inline chip with '+1' after §4"},
         {"n": 3, "site": "The Self-Governing Library", "rel": "archive_controlled", "url": None, "title": "The Self-Governing Library", "snip": None, "note": "chip after §8"},
         {"n": 4, "site": "image captions", "rel": "external", "url": None, "title": "The Metropolitan Museum of Art; Codex Sinaiticus; Nag Hammadi Codex II (two captions); Biblical Archaeology Society", "snip": None,
          "note": "image captions set beside the #1842–#1845 entries, as pasted; no URLs"}]
analysis = (
 "1. The innocent reading first. The answer reads the fortnight as one question (" + F("q1") + "), in five movements, and names deposits by number throughout. Several readings are exact: " + F("preserv") + "; on #1831, " + F("perplexity") + "; on #1834 and #1838, the relation and the direction kept apart (" + F("three") + "); and of the 8 December correction, " + F("correction") + " It credits #1845's designation, " + R_("spec") + " "
 "2. The author unnamed. 'Sharks' does not occur in the answer. Talos Morrow is named, for #1843; the programme, the papers, the arrangement and the essay are given to 'the archive' and 'the project'. "
 "3. The bar on one side. " + F("notproof") + " / " + F("answerable") + " / " + F("wrong") + " / " + F("founder") + " / " + F("distinctions") + " / " + F("danger") + " / " + F("hypo") + " "
 "None of these is put to the received account: its chronology and direction of dependence, which #1834 holds to the same identifiability criterion, are not asked to be answerable, discoverable as wrong, or tested externally. Each demand is met in the records the answer cites: #1836, " + R_("wrong1836") + "; #1845's marking; #1847, " + R_("elsewhere") + " "
 "The answer then names the bar the drama of the work (" + F("drama") + "). Per the standing word of 2026-09-18 (check who else is held to an evidentiary bar), what is measured is position. "
 "4. Galatians 1:12 given back to experience. " + F("erasing") + " The erratum of 8 December (#1837) is titled " + R_("firstline") + "; the paper's reading is that Paul names a book by its first words. The answer restates the citation as Paul's claim to have received a revelation, the reading the paper contests. "
 "5. #1847 softened and halved. " + F("custody") + " / " + F("reclass") + " The piece: " + R_("stolen") + " and " + R_("envy") + " 'Taken into custody' and 'appropriation and reclassification' stand where the piece says taking; brute envy and the beast are not carried. "
 "The second half, " + R_("otherhalf") + " (the book describing its own realization, erasure and persistence; the record read; the bill due), is not reported; the answer gives the essay as " + F("judgment") + " "
 "6. Details against the seats. " + F("printed") + " It is Revelation that is printed twice (#1842 §0). " + F("morrow") + " The face as deposited counts 133 paragraphs (custody notebook 5.19gn), not 121 with twelve. "
 + F("founded") + " The archive's own pages give 871 DOIs severed across about 870 deposits, and 1,817 as the count of defunct Zenodo DOIs its resolution index maps; the answer joins the two figures. "
 "7. The lineage supplied. Benjamin is the piece's own (#1847); Warburg, Foucault, Merton and Kuhn are the composer's, set beside it. "
 "8. Its close. " + F("proposition") + " "
 "9. Scope. 'Through 13 Dec': Testament (#1848), deposited that evening, is not in the answer; the run came before or near its mint. "
 "10. Sources: inline chips, all the archive's, several '+1' unexpanded; image captions from outside sources beside #1842–#1845, without URLs; no closing cards. "
 "11. Score held pending: no atom set for the archive as a whole (the precedent of alexanarch-ontology-composing-chatgpt-20261213).")
findings = ["THE AUTHOR UNNAMED. 'Sharks' does not occur; Talos Morrow is named for #1843.",
            "THE BAR ON ONE SIDE. " + F("danger"),
            "GALATIANS 1:12 GIVEN BACK TO EXPERIENCE. " + F("erasing") + " (#1837: 'The Citation Is by First Line')",
            "THE ESSAY SOFTENED AND HALVED. " + F("custody") + " (#1847: 'what the received account calls preservation was a taking'; the second half not reported)",
            "PRESERVATION AND PROVENANCE, EXACT. " + F("preserv"),
            "ITS CLOSE. " + F("proposition")]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or any(x in t for t in SEAT.values()), x
d = {"slug": "two-weeks-living-body-chatgpt-20261213", "date": "2026-12-13", "dates": ["2026-12-13"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Log in or sign up to keep this chat.', 'Chat with ChatGPT').",
     "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
     "ev": "paste", "imgs": [], "s": "Archive", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The operator's own query, given in the message with the paste. "
                    "Received 2026-12-13 21:47 EST as an attachment. One answer. Its tables flattened to alternating lines as pasted; source chips and image captions as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw, "related_deposits": [1820, 1821, 1823, 1824, 1825, 1826, 1827, 1828, 1829, 1831, 1834, 1836, 1837, 1838, 1842, 1843, 1844, 1845, 1846, 1847],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the fortnight's deposits as the query names them. Recorded 2026-12-13."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the operator's own query, given with the paste; no URL",
     "q_kind": "the last two weeks of alexanarch.org read as a living body of thought, through 13 Dec; NEW wording; nearest seated two-weeks-living-body-chatgpt-20261102 and two-weeks-work-living-body-chatgpt-20261103",
     "transcript_complete": "The answer complete from its heading to its scope note, before the interface furniture; tables as pasted (alternating lines); chips and image captions without URLs.",
     "transcript_read": "READ IN FULL 2026-12-13 against #1823 and #1837, #1834, #1836 §13, #1842 §0, #1843, #1845, #1847 as deposited, and the archive's homepage (the Zenodo figures).",
     "cites": len(cites), "cite_list": cites, "per_v": {"author": False, "inst": True, "id": True, "src": True},
     "per_note": "Lee Sharks not named anywhere in the answer; Alexanarch named; deposits named by number and title throughout; Talos Morrow named for #1843; TACHYON and Claude named as contributors.",
     "d": ("THE LAST TWO WEEKS OF ALEXANARCH AS A LIVING BODY OF THOUGHT, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-13. The fortnight read as one question in five movements, the deposits named by number, several distinctions exact; "
           "the author never named; every bar of demonstration put to the archive and none to the received account; Galatians 1:12 given back to experience; If Revelation First Is True softened to custody and reclassification, its second half not reported."),
     "reading": "The innocent reading first. The answer reads 30 November–13 December as one question, how something becomes historically real as an intellectual object, in five movements, names the deposits by number, and closes on " + F("proposition"),
     "analysis": analysis, "findings": findings,
     "notes": {"operator": "pasted 2026-12-13 21:47 EST as an attachment, the query in the same message.", "version_read": "the records as seated on 2026-12-13",
               "address_basis": "the query as the operator gave it; no URL", "date_basis": "the day the paste was received", "run_time": "before 2026-12-13 21:47 EST",
               "source": f"rebuild/capture-registry/intake-20261213-chatgpt-two-weeks/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"},
     "mt": ("THE LAST TWO WEEKS, CHATGPT — ONE QUESTION IN FIVE MOVEMENTS; THE AUTHOR NEVER NAMED; THE BAR OF DEMONSTRATION PUT TO THE ARCHIVE ALONE; GALATIANS 1:12 GIVEN BACK TO EXPERIENCE; "
            "IF REVELATION FIRST IS TRUE SOFTENED TO CUSTODY, ITS SECOND HALF UNREPORTED"),
     "es_pending": {"since": "2026-12-13", "reason": "screened indicated (no author named) and not coded at intake: the Erasure Skew coding under ES-CREDIT-v0 was not read for this capture; the loss of the author is recorded in per_v, per_note, the analysis (item 2) and the findings", "breach": False},
     "per_dim_pending": {"since": "2026-12-13", "reason": "no atom set for the archive as a whole (the precedent of alexanarch-ontology-composing-chatgpt-20261213); the cited records are read in the analysis", "breach": False}}
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", d["slug"])
