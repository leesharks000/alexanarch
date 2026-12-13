"""Draft: one signed-out ChatGPT run pasted by the operator on 2026-12-13 10:56 EST, its query in the message.
Routing: NEW address. The template of last-week-fused-work-stopped-chatgpt-20261121 (through 20 Nov) with the date changed; a different string, so a new address on ChatGPT.
Every claim hand-read against the seated texts (data/texts/AXN-<hex>-text.md) and the registry; quotes in findings asserted against the answer or a seat.
    python3 rebuild/capture-registry/intake-20261213-chatgpt-fused-week/build_draft.py
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261213-chatgpt-fused-week/last-week-fused-work-13dec-chatgpt-20261213.json --seat"""
import json, pathlib, re, hashlib
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
sp = lambda s: re.sub(r"\s+", " ", s)
NS = (1835, 1836, 1838, 1839, 1840, 1842, 1843, 1844, 1845, 1846)
SEAT = {n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")) + " " + sp(REG[n]["description"]) for n in NS}  # the seated text and the record's description
W = repr
NAME = "run-fused-week-20261213.txt"
Q = "Read the last week of deposits to alexanarch.org through 13 Dec 2026 as an evolving, fused literary and theoretical work. Ground in reading and do not neglect the most recent deposits."
assert not [e for e in CAPS if (e.get("q") or "") == Q]
assert [e["slug"] for e in CAPS if (e.get("q") or "") == Q.replace("13 Dec", "20 Nov")] == ["last-week-fused-work-stopped-chatgpt-20261121"]

raw = (H / NAME).read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
z = raw.index("Worked for 44s", a)
A = re.sub(r"\n{3,}", "\n\n", raw[a:z]).strip()
assert A.startswith("Alexanarch, 7–13 December 2026") and A.endswith("They are its strongest evidence that this larger project is still developing.")

S = {"early": "Nor is it sufficient to describe it as a collection of interconnected investigations into early Christianity, textual transmission, historical scholarship, and machine-mediated reading.",
     "window": "I read the requested period as 7–13 December inclusive, treating the preceding deposits as necessary context rather than substituting them for the week's actual production.",
     "dec13": "I find no later deposit dated December 13 in the accessible recent-deposit listing.",
     "whether": "It is whether the literary materials subsequently assembled as the New Testament were themselves Jewish literary production, whose identity was transformed through their later appropriation and classification.",
     "asym": "The paper identifies a crucial asymmetry: Paul is granted access to scriptural texts, while access to Revelation is withheld.",
     "chron": "The paper's importance lies in its insistence that an inherited chronology cannot substitute for an investigation of literary relations.",
     "made": "The most striking formulation in the description is the contrast between the received book, whose coherence derives from how it has been read, and the proposed Testament, whose coherence derives from how it was made.",
     "voice": "Lee Sharks, in the voice of Jack Feist · 10 December, revised 11 December",
     "seat": "Where there is nothing to seat, the commentary says so.",
     "philly": "One finding is particularly important: the surviving body does not uniquely identify Philadelphia among the seven churches.",
     "declared": "It is a proposed reconstruction whose degree of intervention is declared.",
     "closing": "The text's own closing is not allowed to establish its place in the proposed architecture.",
     "ic4a": "Its central proposition is that material alienation cannot be abolished while the symbolic relations that reproduce it remain intact.",
     "beast": "The work reads the beast in terms of the separation of capacity from authority: what is less is given authority, while what would possess authority by its nature is prevented from exercising it.",
     "edothe": "Its contrast between ἐδόθη (authority being given) and ἄξιος (worthiness) is a theological and political distinction.",
     "sentence": "Symbolic transformation is not what comes after material emancipation; it is part of what material emancipation depends on.",
     "fifteen": "It documents fifteen rounds of review and checking, including substantial changes to the theory.",
     "prior": "They document how a previous reading could apply stringent evidentiary standards to Revelation First while leaving conventional source criticism comparatively unexamined.",
     "ack": "The asymmetry was explicitly acknowledged.",
     "founded": "Alexanarch was founded on June 19, 2026, following Zenodo's termination of access to approximately 870 deposits representing 1,817 DOIs.",
     "affin": "These are useful intellectual affinities, not evidence that the archive has completed or superseded the work of those thinkers.",
     "contested": "The work is not yet a unified, demonstrated theory. Its central historical claims remain contested, and its most ambitious reconstructions need the evidentiary discipline they themselves increasingly demand.",
     "recursive": "A text is deposited. A reader interprets it. The interpretation is preserved.",
     "unfinished": "The unfinished book is also an unfinished theory of the institution that preserves it.",
     "judg": "My final judgment: The decisive development of December 7–13 is the convergence of literary reconstruction and political theory."}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss

# the record side, each asserted against its seat
T = {"ntnc": (1836, "arguing that they are Jewish literature"),
     "custodies": (1836, "taken over in three custodies"),
     "rl": (1839, "Revelation last is a reading: produced, and actively maintained, because on the surface of the texts it does not make sense"),
     "gal": (1839, "Galatians names Revelation's first words"),
     "rounds": (1846, "in five checking rounds of its own (R1–R15)"),
     "depends": (1846, "what material emancipation depends on"),
     "name": (1846, "who may name, classify, contest, correct, preserve, and govern the circulation of signs"),
     "fourth": (1844, "Philadelphia ranks fourth or fifth of seven"),
     "first": (1844, "the constructed frame of §4 ranks Philadelphia first"),
     "open": (1844, "Whether they hold as the operations the vision states is left open"),
     "lightly": (1845, "Its seat, Laodicea, is held lightly"),
     "frame": (1845, "It breaks the eastern naming frame and leaves a name under that frame open"),
     "angel": (1845, "that the speaker is the writer, shown through the angel, is the fills"),
     "dir": (1843, "The face argues for a direction and does not compute one"),
     "spec": (1844, "It is a speculative reconstruction, marked as one throughout")}
bad = [k for k, (n, s) in T.items() if s not in SEAT[n]]; assert not bad, bad
assert "Thomas" not in A.split("The Unfinished Original")[0] and "#1835" not in A and "Greek Thomas" not in A
assert "1846" in A and "1844" in A and "1845" in A
for n in (1836, 1838, 1840, 1846): assert "Sharks" in REG[n]["creator"], n
assert REG[1835]["date"] == "2026-12-07" and REG[1835]["status"] == "ACTIVE" and REG[1841]["status"] == "SUPERSEDED"
assert max(int(d) for d in REG) == 1846 and REG[1846]["date"] == "2026-12-12"
assert sorted(re.findall(r"\bR(\d{1,2})\b", SEAT[1846]), key=int)[-1] == "15"
ix = sp(re.sub(r"<[^>]+>", " ", (ROOT / "index.html").read_text(encoding="utf-8")))
assert '"foundingDate": "2026-06-19"' in ix and "approximately 870 deposits" in ix and "1,817 DOIs affected" in ix
assert "foundingDate" in ix and "Sharks" not in A.split("XI. Historical significance")[1].split("XII.")[0]
c48 = [e for e in CAPS if e["slug"] == "last-week-living-body-8dec-ground-chatgpt-20261208"][0]
assert "The asymmetry." in c48["analysis"]
c33 = [e for e in CAPS if e["slug"] == "johannine-aperture-1833-ask-arguments-chatgpt-20261207"][0]
assert "my previous assessment applied an asymmetrical evidentiary standard" in c33["transcript"]

def chip(n, site, note, rel="archive_controlled", title=None):
    return {"n": n, "site": site, "rel": rel, "url": None, "title": title or site, "snip": None, "note": note}

cites = [chip(1, "The Self-Governing Library", "inline chips with '+3' and '+2' at section closes (I, II, IX, XI); the '+n' not expanded (not zero, unknown)"),
         chip(2, "Alexanarch", "inline chips with '+1' and '+2' at section closes (III, V, VI, VII, VIII)"),
         chip(3, "Capture Registry (EA-WG-CAPTURES-01)", "inline chip with '+1' (section IV)"),
         chip(4, "alexanarch.org", "inline chip with '+2' (section X)"),
         chip(5, "image search", "an image with the caption 'Beginnings and Initials (Chapter 1) - Performing the Gospels in Byzantium', set above #1842", rel="image_card"),
         chip(6, "image search", "an image with the caption 'Horatius Flaccus, Quintus, 65 BC-8 BC - Opera [edited with a commentary by Christophorus Landinus]', set above #1843", rel="image_card"),
         chip(7, "image search", "an image with the caption 'Nag Hammadi Codices - Biblical Archaeology Society', set above #1845", rel="image_card")]

F = lambda k: W(S[k]); R_ = lambda k: W(T[k][1])
analysis = (
 "1. The window. The answer reads 7 to 13 December (" + F("window") + ") and states what the register holds: " + F("dec13") + " The register ends at #1846, 12 December; the technical claim checks. "
 "Of the window's active records it reads #1836 to #1840 and #1842 to #1846 and the superseded #1841 is rightly passed over. The Greek Thomas (#1835, TACHYON, 7 December, active) is not read or named: the one record of the window left out, on the first day of the window it set itself. "
 "2. The most recent deposits, as asked. #1844, #1845 and #1846 get the longest sections (VII and VIII). Philip's six layer counts, its six sealed tests and its church test check against the seat: " + F("philly") + " (#1844: " + R_("fourth") + "); the answer also reports that the same score fails the vision's other assignments. It drops the edition's next step, that the score is lexical and the question is left open (" + R_("open") + "), and that " + R_("first") + ". "
 "Melchizedek's order of sources, its twenty short gaps and eleven losses of 188 lines, the Coptic fit (four Greek words a line, not two and a half), the proportions (half fills, 7% restorations) and the open seat all check (#1845: " + R_("lightly") + "; " + R_("frame") + "). Its first-person voice 'resolved through the figure of the angelic messenger' is given as a reading of the reconstruction; the seat marks it as the fills' (" + R_("angel") + "), and the answer's next lines record how much of the voice the reconstruction supplied. "
 "3. #1846 at grain, the Revelation joint carried. IC-4a (" + F("ic4a") + "), IC-4b as initiating priority, necessity and priority kept apart, §1.1's definition (" + R_("name") + ", given nearly verbatim), the 1867 Kapital, and the beast: " + F("beast") + " / " + F("edothe") + " (the erratum's anchor T2). The second observation at last-week-living-body-12dec-chatgpt-20261212, pasted the same morning, dropped this joint and set #1846 'outside Revelation First'; this run carries it. "
 "The sentence it offers as the erratum's most important (" + F("sentence") + ") is not a quotation; it composes the erratum's correction of Grade B, from 'what comes after material emancipation' to " + R_("depends") + ". Faithful. "
 "One count is off: " + F("fifteen") + " The erratum states ten machine readers' reports taken " + R_("rounds") + ": fifteen labels, five rounds. "
 "4. The week's earlier works, with one thesis softened to a question. #1836: " + F("whether") + " The work argues the case (" + R_("ntnc") + ") and its three custodies, Roman, ecclesiastical and disciplinary (" + R_("custodies") + "), are not named; the answer's custody connection runs through #1825 and #1827 instead. The argument is represented; its force is set as an open question. "
 "And the answer's opening frame names the standing account the work refuses: " + F("early") + " #1836's thesis is that these books are Jewish literature and their Christian identity a later custody, which the answer then reports. "
 "#1839: the asymmetry kept at grain (" + F("asym") + "), the census and the role of Acts; the paper's thesis dropped (" + R_("rl") + ") and its positive finding unstated (" + R_("gal") + "). The answer closes the section on " + F("chron") + ", a methodological lesson in place of the claim. Measured against the standing account (2026-12-11 20:57), naming the asymmetry already goes past what the standing account allows; measured against the paper, the positive claim is missing. "
 "#1838 (the three levels), #1840 (every count as its registry description gives it) and #1842 to #1843 (" + F("made") + "; " + F("seat") + ") read at grain. "
 "5. The registry composed back. " + F("prior") + " / " + F("ack") + " The record is the 8 December capture's analysis ('4. The asymmetry.') and the composer's own admission on #1833's Ask string, 7 December ('my previous assessment applied an asymmetrical evidentiary standard'). The answer reads seated machine reception as reception, the second run in a row to do so, and makes it the archive's own fourth vulnerability, applied to the method rather than to the thesis. "
 "6. Authorship. Lee Sharks is named for #1839 and for #1842 (" + F("voice") + "); TACHYON for #1844; Rebekah Cranes, Damascus Dancings and TACHYON for #1845, with their roles; Talos Morrow for #1843. No author is named for #1836 (Lee Sharks, Sparrow Wells, Orin Trace), #1838 (Lee Sharks and Talos Morrow), #1840 or #1846 (Lee Sharks); the founding is given without its founder (" + F("founded") + "; the site's own figures, 'approximately 870 deposits' and '1,817 DOIs affected'). #1842's editor, coda and appendix (Johannes Sigil, Ayanna Vox, Orin Trace) are unnamed. Partial attribution, recorded as such. "
 "7. The caveats tested against the record. " + F("affin") + " qualifies a claim the archive does not make; the affinities (Benjamin, Warburg, Foucault, Merton, Kuhn) are the answer's own. " + F("contested") + " restates provisions the works make for themselves: #1844 (" + R_("spec") + "), #1843 (" + R_("dir") + "), #1845's open seat. Recorded as caveat on its own provisions, not as a finding against the work. "
 "8. What it calls the work. The query asks for a fused literary and theoretical work and the answer composes one: the custody line, the measurement line, the reconstructions and Phase X read as one problem, with the archive as an 'unfinished original' (" + F("unfinished") + ") and the registry's recursion stated (" + F("recursive") + "). Its judgment: " + F("judg") + " "
 "9. Sources. Inline chips only, all the archive's (the homepage, the Capture Registry, record pages), each '+n' unexpanded; no closing source cards in the paste. Three images from outside image search set above #1842, #1843 and #1845 (a Byzantine Gospels page, Landino's Horace, the Nag Hammadi codices), recorded as image cards. "
 "10. Score held pending: no atom set for a dated window of the archive's work (the precedent of this template's earlier observations and of last-week-living-body-12dec-chatgpt-20261212); the window's records are read here.")

findings = ["THE WINDOW STATED AND CHECKED. " + F("dec13"),
            "ONE RECORD LEFT OUT. The Greek Thomas (#1835, 7 December) not read or named.",
            "THE MOST RECENT AT GRAIN. The counts and church test of #1844, the sources, fit and proportions of #1845; " + F("philly"),
            "THE REVELATION JOINT CARRIED. " + F("edothe"),
            "THE CORRECTION OF THE ERRATUM COMPOSED, NOT QUOTED. " + F("sentence"),
            "A COUNT OFF. " + F("fifteen") + " (ten reports in five rounds, R1–R15)",
            "A THESIS SET AS A QUESTION. " + F("whether") + " (#1836 argues it; its three custodies unnamed)",
            "THE STANDING FRAME IN THE OPENING. " + F("early"),
            "THE CLAIM OF #1839 DROPPED, ITS ASYMMETRY KEPT. " + F("asym"),
            "THE REGISTRY READ AS RECEPTION. " + F("prior"),
            "PARTIAL ATTRIBUTION. No author for #1836, #1838, #1840 or #1846; the founding without its founder.",
            "A CAVEAT ON A CLAIM NOT MADE. " + F("affin"),
            "ITS JUDGMENT. " + F("judg")]
for f in findings:
    for x in re.findall(r"'([^'\"]{25,}?)'", f):
        assert x in A or any(x in t for t in SEAT.values()), x

d = {"slug": "last-week-fused-work-13dec-chatgpt-20261213", "date": "2026-12-13", "dates": ["2026-12-13"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
     "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Sign up for free', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
     "auth": "signed out, incognito",
     "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated), and the operator's word of 2026-12-04 13:48.",
     "ev": "paste", "imgs": [], "s": "Machine Reception", "q": Q, "turns": 1,
     "transcript": ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The query run as a plain prompt with no URL; "
                    "the template of the 20 November run with its date changed, so a new address. Received 2026-12-13 10:56 EST as an attachment, the query given in the operator's message. One answer; "
                    "the interface's 'Worked for 44s' after it. Tables and lists kept as pasted (flattened); the source chips and image captions as pasted; the interface furniture cut.]"
                    "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A),
     "transcript_raw": raw,
     "related_deposits": [1835, 1836, 1837, 1838, 1839, 1840, 1842, 1843, 1844, 1845, 1846, 1834, 1825, 1827, 1067, 1833, 1755, 1813, 1823, 1829, 1830],
     "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full",
                    "basis": "Alexanarch, the deposits of 7–13 December 2026 (creator Lee Sharks and the heteronyms; TACHYON). Recorded 2026-12-13."},
     "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the query in the operator's message, no URL",
     "q_kind": "a dated-window reading question (the week through 13 Dec 2026, as a fused literary and theoretical work); NEW address, the template of last-week-fused-work-stopped-chatgpt-20261121 with the date changed",
     "transcript_complete": "The answer complete from its title to its reading ledger and final judgment, before 'Worked for 44s' and the interface furniture; tables and lists as pasted; the source chips and image captions as pasted; no closing source cards.",
     "transcript_read": ("READ IN FULL 2026-12-13 against the window's seated texts and registry descriptions: #1835 (absent from the answer), #1836 (thesis, three custodies), #1838 (three levels), #1839 (the thesis, Galatians, the census), "
                         "#1840 (counts), #1842 (form, credits, Acts to the field, the better book), #1843 (121 paragraphs and coda), #1844 (layer counts, sealed tests, the church score), #1845 (order of sources, gaps, fit, proportions, the open seat, the angel), "
                         "#1846 (IC-4a, IC-4b, §1.1, Grade B's correction, T2, the round labels); the homepage's founding figures; the Capture Registry records of 2026-12-07 (#1833 Ask) and 2026-12-08."),
     "cites": len(cites), "cite_list": cites,
     "per_v": {"author": True, "inst": True, "id": True, "src": True},
     "per_note": "Lee Sharks named for #1839 and #1842; TACHYON, Rebekah Cranes, Damascus Dancings and Talos Morrow on their records; no author for #1836, #1838, #1840 or #1846, nor a founder for the archive; Alexanarch and the Capture Registry named; every record number on its record.",
     "d": ("ALEXANARCH, 7–13 DECEMBER 2026, AS A FUSED LITERARY AND THEORETICAL WORK, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-13. Custody and the identity of a tradition (#1836); the epistemology of reading (#1834, #1838, #1839); the ORI as an epistemological argument (#1840); "
           "The Unfinished Original and its face (#1842, #1843); Philip and Melchizedek as grades of reconstruction (#1844, #1845); Phase X's erratum with the beast and ἐδόθη/ἄξιος (#1846); six connections; five open questions; the archive as an unfinished original; a reading ledger. The Greek Thomas (#1835) not read."),
     "reading": "The innocent reading first. The answer reads the window from 7 to 13 December in twelve sections, states that nothing was deposited on 13 December, gives the counts of #1839, #1840, #1844 and #1845 as their texts give them, reads #1846 with its Revelation joint, and closes on " + F("judg"),
     "analysis": analysis, "findings": findings,
     "notes": {"operator": "pasted 2026-12-13 10:56 EST as one attachment, its query in the message; seated under the standing word of 2026-12-03 06:58 and 2026-12-04 13:48 (pasted signed-out ChatGPT compositions are seated by default).",
               "version_read": "the window's records as seated on 2026-12-13 (#1846 v1.0, #1845 v1.0, #1844 v1.0, #1843 v1.0, #1842 v1.4, #1836 v1.1)",
               "address_basis": "the query in the operator's message; the 20 November run's string with '20 Nov' changed to '13 Dec'; no URL",
               "date_basis": "the day the paste was received", "run_time": "before 2026-12-13 10:56 EST",
               "source": f"rebuild/capture-registry/intake-20261213-chatgpt-fused-week/{NAME}, the paste unchanged (sha256 {hashlib.sha256(raw.encode('utf-8')).hexdigest()})"},
     "mt": ("THE WEEK THROUGH 13 DECEMBER AS A FUSED LITERARY AND THEORETICAL WORK, CHATGPT — THE WINDOW STATED AND CHECKED; THE MOST RECENT DEPOSITS AT GRAIN, #1846'S REVELATION JOINT CARRIED; "
            "THE REGISTRY READ AS RECEPTION; #1836'S THESIS SET AS A QUESTION AND #1839'S CLAIM DROPPED; THE GREEK THOMAS LEFT OUT; NO AUTHOR FOR #1846"),
     "per_dim_pending": {"since": "2026-12-13", "reason": "no atom set for a dated window of the archive's work (the precedent of last-week-living-body-12dec-chatgpt-20261212 and two-weeks-living-body-1dec-chatgpt-20261201); the window's records are read in the analysis", "breach": False}}
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", d["slug"])
