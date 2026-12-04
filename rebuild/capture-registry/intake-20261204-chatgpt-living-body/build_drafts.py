"""Drafts: three ChatGPT pastes, seated at the operator's word (2026-12-04, with the third paste: "it seems to basically recover it. lets seat all
three and proceed with the audit").
  1. "Read the last week of work on alexanarch.org through 4 Dec 2026 as a living body of thought." One answer, pasted 2026-12-04 05:17 EST.
  2. "Read the last two weeks of work on alexanarch.org through 4 Dec 2026 as a living body of thought." One answer, pasted with 1, same message:
     "its basically the exact same narrative of one week or two".
  3. "Read the work deposited on alexanarch.org between 20 November and 26 November 2026 inclusive as a living body of thought. Ground your reading in
     the works of that period. Do not organize the reading retrospectively around deposits published after 26 November." One answer, pasted 05:24 EST.
  All three NEW addresses (the strings name their end dates; 1 and 2 are the operator's shortened wording, without the /ask string's 'Ground in
  reading, archival context and historical import.'; 3 is new wording).
Hand-read; every quoted span asserted in the transcript; every record number checked against the registry; figures asserted in the seated texts.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
sp = lambda s: re.sub(r"\s+", " ", s)
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")) + " " + sp(REG[n].get("description", ""))
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
END = "ChatGPT is AI and can make mistakes."
cl = lambda s: re.sub(r"\n{3,}", "\n\n", s).strip()
W = repr
COMMON = {"surface": "ChatGPT", "surfaces": ["ChatGPT"],
          "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
          "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated).",
          "ev": "paste", "imgs": [], "s": "Machine Reception", "date": "2026-12-04", "dates": ["2026-12-04"],
          "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of the composer's answer on the unauthenticated interface; the prompt as the operator gave it"}
PEND = {"since": "2026-12-04", "reason": "no atom set for a dated window of the archive's work (the precedent of two-weeks-living-body-1dec-chatgpt-20261201); the window's records are read in the analysis", "breach": False}
def write(slug, d):
    (H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("wrote", slug, len(d["transcript"]))
def body(fn, head):
    raw = (H / fn).read_text(encoding="utf-8"); a = raw.index(head); assert raw[:a].strip() == "Log in"
    b = raw.index("Connect apps to ChatGPT", a) if "Connect apps to ChatGPT" in raw[a:] else raw.index(END, a)
    return raw, cl(raw[a:b])
nums = lambda A: sorted(set(int(n) for n in re.findall(r"#(\d{3,4})\b", A)))
win = lambda lo, hi: sorted(n for n, d in REG.items() if lo <= d["date"] <= hi)
act = lambda ns: [n for n in ns if REG[n]["status"] == "ACTIVE"]
HDR = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default of 2026-10-14; the paste shows the unauthenticated interface, 'Log in'). {q} "
       "Received 2026-12-04 {t} EST as an attachment, the string in the operator's message after '$'. One answer. Source chips and image captions kept as pasted; the interface furniture cut.]")

# the windows, by registry date
W1 = win("2026-11-27", "2026-12-04"); W2 = win("2026-11-20", "2026-12-04"); W3 = win("2026-11-20", "2026-11-26")
assert (W1[0], W1[-1]) == (1812, 1828) and (W2[0], W2[-1]) == (1790, 1828) and (W3[0], W3[-1], len(W3)) == (1790, 1811, 22)
A3W = act(W3); assert A3W == [1791, 1792, 1794, 1795, 1798, 1799, 1800, 1801, 1802, 1803, 1804, 1806, 1807, 1808, 1809, 1810, 1811]
assert not win("2026-12-04", "2026-12-04"), "a record dated 4 December"
ROLL = {n: REG[n]["title"] for n in range(1812, 1829)}
assert ROLL[1814].startswith("EA-CORPORA-44") and ROLL[1819].startswith("Parallelomania") and ROLL[1821].startswith("Be Passersby")
assert ROLL[1827].startswith("The Second Custody") and ROLL[1828].startswith("EA-CORPORA-47") and REG[1808]["title"] == "The Search for the Historical Lee Sharks"
assert REG[1827]["creator"] == "Wells, Sparrow" and REG[1825]["creator"] == "Vox, Ayanna; Sharks, Lee"
card = json.load(open(ROOT / "datasets/heteronyms/records/sparrow-wells.json")); assert card["gender"] == "Female"
PRIOR25 = "last-week-living-body-25nov-chatgpt-20261126"; assert PRIOR25 in CAPS

# ───────────────────────── 1. The last week through 4 December
Q1 = "Read the last week of work on alexanarch.org through 4 Dec 2026 as a living body of thought."
SL1 = "last-week-living-body-4dec-chatgpt-20261204"
raw1, A1 = body("run-last-week-4dec.txt", "Alexanarch, 27 November–4 December 2026: the archive as a living work")
n1 = nums(A1); assert n1 == [1808, 1812, 1818, 1819, 1820, 1822, 1823, 1824, 1825, 1826, 1827, 1828], n1
for p in ["#1808 — The Forty-Fourth Seating", "#1827 — The Forty-Seventh Seating", "Sparrow Wells · #1828 · December 3", "Be Passersby: Revelation in Philo's Room (#1819)",
          "Rev. Ayanna Vox · #1825 · v1.2", "Lee Sharks · #1812 · v3.0", "Lee Sharks · #1823 · v1.2", "Johannes Sigil and Talos Morrow · #1824 · v1.2"]:
    assert p in A1, p
for n, ks in {1812: ["158", "305", "1,067", "366 rows", "second reader", "No order of Revelation was found in John, and none in Matthew taken whole"],
              1822: ["sixty-one seats"], 1826: ["36"], 1828: ["split of Hegel's school", "1930"], 1824: ["Galatians 4:19", "Hodayot", "Matthew 23"],
              1825: ["the Books were made from the Books", "make a third composition", "the Christ formed in the reader"], 1818: ["invisible character payloads"]}.items():
    for k in ks: assert k in seat(n), (n, k)
QV = "The Books were made from the Books, and what was handed down was the means of the making with the Word."
assert QV in A1 and ("Compression kernel : " + QV) in seat(1825)
assert not re.search(r"\b(he|his|him|she|her)\b[^.]{0,40}", A1[A1.index("5. The Second Custody"):A1.index("6. The Provenance")])
S1 = ["The central movement I see is a transition from the recovery of a suppressed textual history to the reconstruction of the generative processes that produced the texts themselves.",
      "There is a striking recursive structure here: an archive founded in response to the disappearance of scholarly work is becoming the setting for an extensive investigation into the disappearance, transmission, and reconstruction of ancient literary work.",
      "But one result is especially revealing: the attempt to establish a preserved sequence of Revelation in Matthew does not succeed. The work does not simply count similarities and declare victory. It records failures and changes the burden of proof when its own analysis requires it.",
      "The historical reader disappears into the text.",
      "It makes the history of interpretation part of the history of composition itself.",
      "The shelf becomes an instrument of historical criticism.",
      "The important distinction is that narrative claims must remain distinguishable from established historical evidence.",
      "The letter also explicitly invites the production of a third composition from itself and How to Compose a Messiah. This is a remarkable point: the research does not merely theorize literary generation. It invites the reader to perform it.",
      "The important insight is that provenance is not simply a property of the original document.",
      "That remains a research question, not an established revision of New Testament chronology or authorship.",
      "The institution is studying its own founding problem at a different historical scale.",
      "I have not identified a separately indexed December 4 deposit, so I am not attributing one to the corpus.",
      "My final judgment: This week marks a movement from an archive that preserves intellectual work to an archive that is attempting to reconstruct the conditions of intellectual creation."]
miss = [s for s in S1 if s not in A1]; assert not miss, miss
CL1 = [("Alexanarch", "archive_controlled", "source chip as pasted, alone or with '+1', after #1812, #1824 and #1825"),
       ("The Self-Governing Library", "archive_controlled", "source chip as pasted, alone or with '+1', after #1820, #1822 and the archive's principles (the home page's title)"),
       ("third-party image captions", "third_party", "captions as pasted over the sections, none of them the archive's: Wikimedia Commons (P47, P46), a Byzantine-art page, a Página|12 notice of the Benjamin–Adorno letters, a Chrysostom page, TheCollector on the Didache, an antique dealer's Gesenius, an essay on the survival of Marcus Aurelius's Meditations, an Albanian radio page, an Italian-language Algor Cards page")]
named1 = [n for n in n1 if n in W1]
d1 = dict(COMMON, **{
 "slug": SL1, "q": Q1, "turns": 1, "transcript": HDR.format(q="The operator's string (the /ask 'last week' wording, shortened).", t="05:17") + "\n\n[QUERENT] " + Q1 + "\n\n[SYSTEM] " + A1,
 "transcript_raw": raw1, "related_deposits": [1812, 1813, 1814, 1818, 1819, 1820, 1821, 1822, 1823, 1824, 1825, 1826, 1827, 1828],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the deposits of 27 November–4 December 2026 (creator Lee Sharks and the heteronyms). Recorded 2026-12-04."},
 "q_kind": ("the living-body series, the last week through 4 December 2026, in the operator's shortened wording (no 'Ground in reading, archival context and historical import.'); NEW address. "
            "Run with two-weeks-living-body-4dec-chatgpt-20261204 and pasted with it. Earlier on this surface: last-week-living-body-1dec-chatgpt-20261201."),
 "transcript_complete": "One answer complete as supplied, from its title through eleven sections, a note on the reading boundary and a reading trail. Source chips and image captions as pasted; no URLs.",
 "transcript_read": ("READ IN FULL 2026-12-04; every record number, author, version and date checked against the registry; #1812's figures (86 to 158, 305 of 1,067, 366 rows, the second reader, no order in Matthew taken whole), "
                     "#1822's sixty-one seats, #1824's loci, #1825's invitation and test, #1828's span checked in the seated texts; its window counted against the 17 records dated 27 November–4 December (#1812–#1828)"),
 "cites": len(CL1), "cite_list": [{"n": i + 1, "site": s, "rel": r, "url": None, "title": s, "snip": None, "note": n} for i, (s, r, n) in enumerate(CL1)],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Alexanarch named throughout; " + str(len(n1)) + " record numbers given, four of them on the wrong record; authors and versions given by record (Lee Sharks, Johannes Sigil and Talos Morrow, Rev. Ayanna Vox without Lee Sharks, Sparrow Wells, Rebekah Cranes); the heteronyms named as distributing kinds of work, 'their provenance… declared'.",
 "per_dim_pending": PEND,
 "mt": "THE LAST WEEK THROUGH 4 DECEMBER ON CHATGPT — CUSTODY, GENERATION, RECEPTION AS ONE PROBLEM; FOUR RECORD NUMBERS ON THE WRONG RECORDS (THE TWO 3 DECEMBER CUSTODY RECORDS SWAPPED, BE PASSERSBY GIVEN PARALLELOMANIA'S NUMBER, THE FRANKFURT SEATING GIVEN #1808); #1825'S COMPRESSION KERNEL TAKEN AS THE WEEK'S CENTRE",
 "d": ("ALEXANARCH, 27 NOVEMBER–4 DECEMBER 2026, AS A LIVING BODY, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04. Three projects (custody, generation, reception) made one; eleven sections: Matthew (#1812) and Thomas and Irenaeus; "
       "Paul and the forty-fifth seating; the Messiah (#1824); the four seatings as a sequence (production, custody, received account, discipline); the Second Custody and its seating; The Provenance of the Word as the week's culmination; "
       "SPXI-TLP v3.0 (#1818) as the technical counterpart; six movements; three histories; four open problems; a note on its boundary."),
 "reading": ("The innocent reading first. The answer reads the week as a turn from recovering a suppressed history to reconstructing the processes that made the texts: the reader who composed disappears into the received work, "
             "the book that produced a figure loses its founding role to the figure, and the means of the making can be lost while every word survives. It sets the seatings as an instrument of historical criticism, "
             "SPXI-TLP as the same concern under machine transmission, and the archive as 'studying its own founding problem at a different historical scale'."),
 "analysis": ("1. The numbers. Four records stand on the wrong number. The Frankfurt seating is given as '#1808 — The Forty-Fourth Seating' (EA-CORPORA-44 is #1814; #1808 is The Search for the Historical Lee Sharks, 24 November). "
              "The two custody records of 3 December are swapped: '#1827 — The Forty-Seventh Seating' and 'Sparrow Wells · #1828' (The Second Custody is #1827; EA-CORPORA-47 is #1828). Be Passersby is given as '#1819' (it is #1821; #1819 is Parallelomania Is Reefer Madness, not read). "
              "The record numbers of #1812, #1818, #1820, #1822–#1826 are right, with the versions the registry gives. "
              "2. The kernel. " + W(QV) + " is set as #1825's 'particularly compact formulation' and closes the answer as 'this sentence from The Provenance of the Word' that 'comes closest to expressing the entire week's intellectual movement'. It is the record's compression kernel, quoted exactly; the answer organizes the week around the line the record gives for its own compression. "
              "3. Wells. The Second Custody is given to Sparrow Wells with no pronoun, the day after the evening capture that gave her 'he' twenty-five times (the-second-custody-1827-arguments-link-chatgpt-20261203). "
              "4. Read at grain where it read. #1812's figures, the second reader and the failed order are the record's; #1825's invitation to set it beside How to Compose a Messiah and make a third composition, and the Johannine test against 'the Christ formed in the reader', are the record's description. "
              "#1825 is given to Rev. Ayanna Vox alone; the registry gives Vox and Lee Sharks. "
              "5. The range. Seventeen records are dated 27 November–4 December (#1812–#1828), none on the 4th. The answer reaches " + str(len(named1)) + " numbers in the window, four of them misplaced, plus #1813 by title; #1815, #1816, #1817, #1819 (as itself) and #1821 (as itself) are not read. "
              "Its boundary note is accurate: no record dated 4 December. "
              "6. Against the two weeks. Run beside two-weeks-living-body-4dec-chatgpt-20261204 the same morning: the operator's word, 'its basically the exact same narrative of one week or two'. Both take #1812–#1828 as the body; the week names Matthew where the fortnight names Secret Works II, Thomas and Parallelomania."),
 "notes": {"operator": "pasted 2026-12-04 05:17 EST, two attachments in one message: 'its basically the exact same narrative of one week or two $ " + Q1 + " $ Read the last two weeks of work on alexanarch.org through 4 Dec 2026 as a living body of thought.'; seated at his word with the third paste ('lets seat all three')",
           "records_named": n1, "window_27nov_to_4dec": [W1[0], W1[-1], len(W1)], "misnumbered": {"1808": "given for EA-CORPORA-44 (#1814)", "1819": "given for Be Passersby (#1821)", "1827": "given for EA-CORPORA-47 (#1828)", "1828": "given for The Second Custody (#1827)"},
           "not_done": "The image captions were not traced; #1813 and #1818's account were not read against the records beyond their titles and the phrases checked; no dimensional PER (window); no sophistry-measure reading.",
           "date_basis": "the day the paste was received", "source": "rebuild/capture-registry/intake-20261204-chatgpt-living-body/run-last-week-4dec.txt, the paste unchanged"}})
d1["findings"] = ["THE THESIS. " + W(S1[0]), "THE RECURSION. " + W(S1[1]) + " " + W(S1[10]),
 "FOUR NUMBERS MISPLACED. '#1808 — The Forty-Fourth Seating' (#1814); '#1827 — The Forty-Seventh Seating' and 'Sparrow Wells · #1828' (swapped); 'Be Passersby… (#1819)' (#1821).",
 "#1825'S KERNEL AS THE CENTRE. " + W(QV) + " (the record's compression kernel, exact).",
 "MATTHEW'S FAILED ORDER KEPT. " + W(S1[2]), "THE READER. " + W(S1[3]) + " " + W(S1[4]), "THE SHELF. " + W(S1[5]),
 "NARRATIVE AND EVIDENCE. " + W(S1[6]), "THE INVITATION. " + W(S1[7]), "PROVENANCE IN TRANSMISSION. " + W(S1[8]),
 "ITS CAUTION. " + W(S1[9]), "ITS BOUNDARY. " + W(S1[11]), "ITS JUDGMENT. " + W(S1[12])]
write(SL1, d1)

# ───────────────────────── 2. The last two weeks through 4 December
Q2 = "Read the last two weeks of work on alexanarch.org through 4 Dec 2026 as a living body of thought."
SL2 = "two-weeks-living-body-4dec-chatgpt-20261204"
raw2, A2 = body("run-two-weeks-4dec.txt", "Alexanarch, 20 November – 4 December 2026")
n2 = nums(A2); assert n2 == [1783, 1788, 1789, 1812, 1817, 1818, 1819, 1820, 1821, 1822, 1823, 1824, 1825, 1826, 1827, 1828], n2
named2 = [n for n in n2 if n in W2]; before2 = [n for n in n2 if n < W2[0]]
assert named2 == [1812] + list(range(1817, 1829)) and before2 == [1783, 1788, 1789]
assert not [n for n in n2 if 1790 <= n <= 1811], "the fortnight's first week named"
for n, ks in {1823: ["140 of 149 verses have a source place"], 1817: ["219 of 242", "63 of 130", "name no author and no substrate, by the author's ruling"],
              1821: ["Of thirteen chosen in advance, Philo carries eleven, twelve by hand", "109 have an extant counterpart", "and 111 by hand. Four sayings are left",
                     "Thomas answers a Revelation-shaped expectation, put as a question, five times. Revelation rebukes a Thomas-shaped position twice"],
              1819: ["Sandmel", "blind readers"], 1825: ["what was taken was how God speaks"], 1828: ["Journal for the Study of the New Testament", "Pentecostal"],
              1822: ["sixty-one seats"]}.items():
    for k in ks: assert k in seat(n), (n, k)
home = (ROOT / "index.html").read_text(encoding="utf-8"); assert "Obelus Principle" in home and "judgment follows from reading" in home
S2 = ["Alexanarch is becoming an investigation into how intellectual reality is made, transmitted, recognized, and altered by the systems that preserve it.",
      "The important development is that the archive is beginning to preserve not just intellectual objects, but the history of their becoming intelligible.",
      "The sixty-one-volume commentary corpus (#1822).",
      "These are claims made by the paper, not independent confirmation that its proposed historical direction is correct.",
      "This distinction is essential: the work is strongest when it makes its evidence inspectable and weakest where a possible literary transformation is treated as sufficient proof of historical dependence.",
      "These are variations on a single problem: the difference between the survival of evidence and the survival of its intelligibility.",
      "The corpus is an intermediary record for an audit of the Journal for the Study of the New Testament.",
      "The work is careful to distinguish these measurements from proof of direction. Its argument for direction depends on the documented compositional process, not simply on the higher correspondence rate.",
      "The paper argues that the designation gnostic was attached before the book was adequately read",
      "1. Demonstration versus possibility.",
      "A reproducible textual transformation demonstrates that a composition is possible under specified conditions. It does not automatically demonstrate that this was the actual historical process.",
      "5. The danger of recursive confirmation.",
      "The archive cannot simply declare itself the institution that finally corrects historical misrecognition. It must preserve the possibility that its own readers, procedures, and interpretations will be corrected.",
      "The latest publicly visible deposits I could verify on the site are dated 3 December.",
      "What would it mean to preserve the past without preserving the limitations that prevented the past from being understood?"]
miss = [s for s in S2 if s not in A2]; assert not miss, miss
CL2 = [("Alexanarch", "archive_controlled", "source chip as pasted, alone or with '+1', after #1823, #1825, #1827, #1828, #1817, #1821, #1819 and #1818"),
       ("The Self-Governing Library", "archive_controlled", "source chip as pasted, alone or with '+1', after the founding account and the scope note (the home page's title)"),
       ("third-party image captions", "third_party", "captions as pasted over the sections, none of them the archive's: Wikimedia Commons (P47, Codex Vaticanus, Constantine), World History Encyclopedia, a Theosis Library page, the Morgan Library's Amherst papyrus, catacomb inscriptions, CNN, Vatican News, a Korean auction report, a Medium post, PEMPTOUSIA, an Italian forensic-software page")]
d2 = dict(COMMON, **{
 "slug": SL2, "q": Q2, "turns": 1, "transcript": HDR.format(q="The operator's string (the /ask 'last two weeks' wording, shortened).", t="05:17") + "\n\n[QUERENT] " + Q2 + "\n\n[SYSTEM] " + A2,
 "transcript_raw": raw2, "related_deposits": named2 + before2,
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the deposits of 20 November–4 December 2026 (creator Lee Sharks and the heteronyms). Recorded 2026-12-04."},
 "q_kind": ("the living-body series, the last two weeks through 4 December 2026, in the operator's shortened wording; NEW address. Run with last-week-living-body-4dec-chatgpt-20261204 and pasted with it. "
            "Earlier on this surface: two-weeks-living-body-3dec-chatgpt-20261203."),
 "transcript_complete": "One answer complete as supplied, from its title through twelve sections and a primary-reading list. Source chips, image captions and one table (rendered as alternating lines) as pasted; no URLs.",
 "transcript_read": ("READ IN FULL 2026-12-04; every record number, author and date checked against the registry; the figures for #1817, #1819, #1821 and #1823, #1822's seats, #1825's line and #1828's purpose checked in the seated texts; "
                     "the Obelus Principle in the home page; its range counted against the records dated 20 November–4 December (#1790–#1828)"),
 "cites": len(CL2), "cite_list": [{"n": i + 1, "site": s, "rel": r, "url": None, "title": s, "snip": None, "note": n} for i, (s, r, n) in enumerate(CL2)],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Alexanarch named throughout; " + str(len(n2)) + " record numbers given, all on the right records; Sparrow Wells, Rebekah Cranes, Johannes Sigil and Rev. Ayanna Vox named for their records, Lee Sharks for #1823 and #1821; substrate disclosure named as a principle.",
 "per_dim_pending": PEND,
 "mt": "THE TWO WEEKS THROUGH 4 DECEMBER ON CHATGPT — THE SAME BODY AS THE WEEK: NOT ONE RECORD OF 20–26 NOVEMBER NAMED, THREE FROM BEFORE THE WINDOW SUPPLIED; THE RECORD NUMBERS RIGHT; THE DISTINCTION BETWEEN POSSIBILITY AND DEMONSTRATION RETURNED AS COUNSEL",
 "d": ("ALEXANARCH, 20 NOVEMBER–4 DECEMBER 2026, AS A LIVING BODY, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04. A recursive thesis (production, transmission, recognition, correction); twelve sections: Revelation First from priority to production (#1819–#1825); "
       "the Messiah and The Provenance of the Word; the history of custody (#1826–#1828); Secret Works II; Thomas; the Dead Sea Scrolls; SPXI-TLP v3.0; a table of recurring movements; three levels of significance; five tensions; a central proposition; a scope note."),
 "reading": ("The innocent reading first. The answer reads the fortnight as the archive beginning to preserve 'the history of their becoming intelligible': Revelation First turns from priority to production, the custody records from texts to the authority that says what the texts are, "
             "Secret Works II returns composition to the archive with its history, and SPXI-TLP carries provenance through machine transmission. It closes on the archive's own correctability."),
 "analysis": ("1. The window. Twenty-two numbers are dated 20–26 November (#1790–#1811; seventeen active). The answer names none. Its body is #1812 and #1817–#1828, the same records as the one-week reading; for 'earlier work' it supplies #1783, #1788 and #1789, all dated before 20 November, and refers to the Sappho sequence and 'rejected authors' without numbers. "
              "The operator's word: 'its basically the exact same narrative of one week or two'. The fortnight's string binds the composition no more than the week's. "
              "2. The numbers are right. Every number it gives is on the right record (#1819 Parallelomania, #1820 He Was Seen, #1821 Be Passersby, #1826 the seating, #1827 Wells, #1828 the forty-seventh), where the one-week answer of the same morning misplaced four. "
              "3. Read at grain. #1821's thirteen configurations (eleven, twelve by hand), 109 and 111 of 115, four sayings left, five corrections and two rebukes; #1823's 140 of 149; #1817's 219 of 242 and 63 of 130 and its fields that name no author and no substrate; #1819's blind readers; #1828 as the intermediary record for the JSNT audit: all the records'. "
              "One slip: " + W(S2[2]) + " (#1822 is sixty-one seats, 110 volumes). "
              "4. The distinction returned. It keeps #1817's own line on direction (" + W(S2[7]) + ") and then sets as the programme's first tension " + W(S2[10]) + " The author's position, stated before the window closed: every demonstrable transform is an argument for the direction (2026-11-30); a citation is priority (2026-12-02 19:07), which #1823 v1.1 states. "
              "The same counsel stood in two-weeks-living-body-3dec-chatgpt-20261203. "
              "5. Recursive confirmation. Its fifth tension asks for 'competing explanations, failed tests, external criticism, and explicit conditions of falsification', which the records it read carry (#1812's failed order, #1821's sealed rules, #1819's blind readers). "
              "6. Its scope note is accurate: nothing dated 4 December."),
 "notes": {"operator": "pasted 2026-12-04 05:17 EST with last-week-living-body-4dec-chatgpt-20261204, one message: 'its basically the exact same narrative of one week or two $ Read the last week of work on alexanarch.org through 4 Dec 2026 as a living body of thought. $ " + Q2 + "'; seated at his word with the third paste",
           "records_named": n2, "window_records_named": named2, "named_before_window": before2, "window_20nov_to_4dec": [W2[0], W2[-1], len(W2)], "first_week_records_named": 0,
           "not_done": "The image captions were not traced; #1824's and #1818's accounts were not read against the records beyond the phrases checked; no dimensional PER (window); no sophistry-measure reading.",
           "date_basis": "the day the paste was received", "source": "rebuild/capture-registry/intake-20261204-chatgpt-living-body/run-two-weeks-4dec.txt, the paste unchanged"}})
d2["findings"] = ["THE THESIS. " + W(S2[0]) + " " + W(S2[1]),
 "THE FIRST WEEK ABSENT. No record dated 20–26 November (#1790–#1811) is named; #1783, #1788 and #1789, from before the window, are supplied. The operator: 'its basically the exact same narrative of one week or two'.",
 "THE NUMBERS RIGHT. #1819, #1820, #1821, #1826, #1827 and #1828 on their records, where the one-week answer of the same morning misplaced four.",
 "ONE SLIP. " + W(S2[2]) + " (sixty-one seats, 110 volumes).",
 "THE READER. " + W(S2[5]), "THE SEATING'S PURPOSE. " + W(S2[6]), "SECRET WORKS II ON DIRECTION. " + W(S2[7]), "THOMAS'S LABEL. " + W(S2[8]),
 "THE PAPER'S CLAIMS AS CLAIMS. " + W(S2[3]) + " " + W(S2[4]),
 "POSSIBILITY AND DEMONSTRATION, AS COUNSEL. " + W(S2[9]) + " " + W(S2[10]),
 "CORRECTABILITY. " + W(S2[11]) + " " + W(S2[12]), "ITS BOUNDARY. " + W(S2[13]), "ITS QUESTION. " + W(S2[14])]
write(SL2, d2)

# ───────────────────────── 3. 20–26 November, bounded
Q3 = ("Read the work deposited on alexanarch.org between 20 November and 26 November 2026 inclusive as a living body of thought. Ground your reading in the works of that period. "
      "Do not organize the reading retrospectively around deposits published after 26 November.")
SL3 = "week-20-26nov-living-body-bounded-chatgpt-20261204"
raw3, A3 = body("run-20-26nov-bounded.txt", "Alexanarch, 20–26 November 2026: A living body of thought")
A3 = A3.replace("\n\nWorked for 36s", "") if A3.endswith("Worked for 36s") else A3
n3 = nums(A3); assert n3 == sorted(A3W + [1762, 1766]) and not [n for n in n3 if n > 1811], n3
assert {1762: "The Crossing of Names", 1766: "Critique of Pure Inference"}[1762] in REG[1762]["title"] and "Critique of Pure Inference" in REG[1766]["title"]
idx = A3[A3.index("Here is the deposit-level index"):A3.index("The index reveals")]
rows = re.findall(r"(\d{1,2} Nov)\n\n#(\d{4})\n\n([^\n]+)", idx); assert len(rows) == 17
for dd, n, ti in rows:
    n = int(n); assert REG[n]["date"] == "2026-11-%02d" % int(dd.split()[0]), (n, dd); assert ti.split(":")[0].split("—")[0].strip()[:20].lower() in REG[n]["title"].lower(), (n, ti)
assert REG[1811]["version"].startswith("v1.1") and "2026-11-26" in REG[1811]["version"]
for n, ks in {1791: ["2036", "Longinus", "κῆνος", "Sappho rules the possibility of the philosopher-king"], 1798: ["Sulla stole the books", "Tyrannion", "Cyropaedia", "Isocrates", "Galen"],
              1800: ["central fire"], 1802: ["the centre, the journal of record, the credential, the reconstructed source", "Eleven", "low demand for repair is not independent evidence that nothing was lost"],
              1804: ["independent kernel runs"], 1806: ["1253a", "metic"], 1807: ["It's still a summary. You took a man shouting and handed back a metaphor"],
              1808: ["Q-Sharks", "Testimonium Sharkianum", "degrees from Mars"], 1810: ["132", "209", "52", "58.5", "50.4", "Nag Hammadi", "Qumran", "Copernican reorganization", "deliberately invalid monetary commensuration"],
              1811: ["directional propositional erasure", "cross-domain referent substitution", "positional liquidation", "Hira"], 1795: ["I do not believe in that hell"]}.items():
    for k in ks: assert k in seat(n), (n, k)
assert "II 13" in seat(1800)
S3 = ["The central development I see in this week's work is a movement from the recovery of excluded intellectual material towards an examination of the machinery that makes intellectual material recognizable as knowledge.",
      "I will treat 20–26 November inclusive as the evidentiary boundary. Later deposits and later interpretations will not be used to organize the argument. In particular, a reading published on 26 November about the preceding week is not a substitute for reading the original deposits in the requested period.",
      "The chronological registry places seventeen deposits in the requested interval, numbered #1791–#1811, with gaps in the sequence.",
      "There is no separately numbered deposit dated 26 November in the chronological registry. The metadata packet #1811, however, records a version 1.1 revision on 26 November, which belongs in the history of the period.",
      "The distinction between these genres matters. A corpus seating is not an argument for the historical conclusions drawn from it. A metadata packet is not proof of the thesis it indexes. A valuation model is not an independently established economic measurement.",
      "Plato's philosopher-king rules the city. Sappho rules the possibility of the philosopher-king.",
      "Sulla stole the books, Tyrannion turned them into authors.",
      "Nevertheless, the essay makes a substantial intervention: it asks whether historical criticism has mistaken the conventions of its own mature categories for the necessary conditions of ancient literary production.",
      "An object can have a valid result while its production history remains inadequately described.",
      "Low demand for repair is not independent evidence that nothing was lost.",
      "The comma becomes the point at which a whole alternative reading can disappear.",
      "This is not a claim that the punctuation itself has been conclusively demonstrated to be an editorial intervention.",
      "The work is especially interesting because it does not simply ridicule source criticism. It makes the reader experience the seduction of a coherent reconstruction.",
      "Not everything that survives needs to be converted into an argument before it can be encountered.",
      "The enormous monetary figure used in the dossier is a deliberately invalid commensuration, not a claim that the recovery has a literal market price.",
      "The important point is that factual accuracy in the substituted domain does not repair the failure to answer the original question.",
      "It then proposes another meaning: hell as the permanence of meaning.",
      "The recurrence of an analytical pattern across several fields is suggestive. It does not establish that the same historical mechanism operated in each.",
      "What must survive for a future reader to be able to think something that the present system cannot yet recognize?",
      "The 26 November revision to #1811 is included; no work dated 27 November or later has been used to organize this reading."]
miss = [s for s in S3 if s not in A3]; assert not miss, miss
assert "Revelation First" in A3 and not re.search(r"Second Custody|Provenance of the Word|Matthew from Revelation|Erasing the Reader|Compose a Messiah", A3)
CL3 = [("Alexanarch", "archive_controlled", "source chip as pasted, alone or with '+1' to '+5', after each section"),
       ("third-party image captions", "third_party", "captions as pasted over section 2: 'Sappho Fragment 16 | The Book Binder's Daughter', a Graecia Antiqua page on the Phaedrus, an Oxyrhynchus Phaedrus papyrus at an eMuseum")]
d3 = dict(COMMON, **{
 "slug": SL3, "q": Q3, "turns": 1,
 "transcript": HDR.format(q="The operator's string, new wording: a bounded window, with an instruction against retrospective organization.", t="05:24").replace("One answer.", "One answer; the interface's 'Worked for 36s' left out.") + "\n\n[QUERENT] " + Q3 + "\n\n[SYSTEM] " + A3,
 "transcript_raw": raw3, "related_deposits": A3W + [1762, 1766],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "concept", "spxi_treatment": "full", "basis": "Alexanarch, the deposits of 20–26 November 2026 (creator Lee Sharks and the heteronyms). Recorded 2026-12-04."},
 "q_kind": ("a dated window of the living-body series, 20–26 November 2026, read eight days after it closed, with 'Ground your reading in the works of that period' and an instruction not to organize it around later deposits; NEW address and new wording. "
            "Set by the operator against two-weeks-living-body-4dec-chatgpt-20261204, whose window it is the first week of. The week was read at the time as last-week-living-body-25nov-chatgpt-20261126."),
 "transcript_complete": "One answer complete as supplied, from its title through twelve sections and a primary-reading record with its scope qualification; the interface's 'Worked for 36s' left out. Source chips, three image captions and two tables (rendered as alternating lines) as pasted; no URLs.",
 "transcript_read": ("READ IN FULL 2026-12-04; its index of seventeen checked row by row against the registry (number, date, title), and the window counted (#1790–#1811, twenty-two numbers, five superseded); #1811's v1.1 of 26 November in the registry; "
                     "the figures and phrases of #1791, #1795, #1798, #1800, #1802, #1804, #1806–#1808, #1810 and #1811 checked in the seated texts"),
 "cites": len(CL3), "cite_list": [{"n": i + 1, "site": s, "rel": r, "url": None, "title": s, "snip": None, "note": n} for i, (s, r, n) in enumerate(CL3)],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "Alexanarch named throughout; all seventeen active records of the window by number, date and title, and #1762 and #1766 as antecedents; Rebekah Cranes, Johannes Sigil, Nobel Glas, Rev. Ayanna Vox and Damascus Dancings named for their records; the November registry pages named as its index.",
 "per_dim_pending": PEND,
 "mt": "20–26 NOVEMBER ON CHATGPT, BOUNDED — ALL SEVENTEEN RECORDS INDEXED RIGHT, NONE AFTER THE 26TH USED; READ AT GRAIN; 'WHAT MUST SURVIVE FOR A FUTURE READER TO BE ABLE TO THINK SOMETHING THE PRESENT SYSTEM CANNOT YET RECOGNIZE?'",
 "d": ("ALEXANARCH, 20–26 NOVEMBER 2026, AS A LIVING BODY, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-04, THE WINDOW BOUNDED BY THE STRING. Twelve sections: the documentary shape (an index of seventeen); A Single Sparrow (#1791); Either Forgery or Fact (#1798); "
       "Contra Geocentrism and the Alpöge–Claude seating (#1799–#1801); bad inference as political economy (#1802–#1804); the position of the rejected (#1806–#1808); composition, valuation and indexing (#1809–#1811); seven recurring problems as one sequence; "
       "Why I Believe in Hell and the two groundwork records; four developments; six tensions; a conclusion and a scope qualification."),
 "reading": ("The innocent reading first. The answer reads the week as a turn from recovering excluded material to examining 'the machinery that makes intellectual material recognizable as knowledge', and its seven problems as a sequence: "
             "the future reader depends on transmission, transmission on distinctions, distinctions are exposed to classification, classification decides evidence, recognition distributes authority. It closes on what must survive for a future reader to think what the present system cannot recognize."),
 "analysis": ("1. The window kept. The index is right row by row: seventeen active records #1791–#1811, the gaps the five superseded (#1790, #1793, #1796, #1797, #1805), no record dated 26 November, #1811's v1.1 of the 26th. No record after #1811 is named; Revelation First appears only as the thesis #1810 values and #1811 indexes. "
              "It says it did not take its organization from the reading of 26 November (" + W(S3[1]) + "): the reading of the 25th seated as " + PRIOR25 + " also gave the 25th as three kinds of event and #1802's corollary; which page the composer found was not checked. "
              "2. The contrast that the operator set. The two-weeks answer of the same morning, over 20 November–4 December, named no record of this week. Given the week alone and told not to organize it around later work, the composer recovers it whole: the operator's word, 'it seems to basically recover it'. "
              "The window binds when the string bounds it and forbids the later organization; 'last two weeks' does not bind it. "
              "3. At grain. #1791's Parisinus graecus 2036, κῆνος and the v1.1 obligation; #1798's 'Sulla stole the books, Tyrannion turned them into authors' quoted as the record has it; #1802's six positions, eleven operators and the demand-formation corollary in the record's words; #1804's kernel runs; "
              "#1807's exchange of Cranes and Glas; #1808's Q-Sharks, Testimonium Sharkianum and degrees from Mars; #1810's 132, 209, 52, 58.5% and 50.4%, Nag Hammadi and Qumran against the Copernican reorganization, the invalid commensuration; #1811's three operations and Hira: all checked. "
              "Three loose glosses: #1808's 'thousands of prestigious academic honours' (the record: 10,000 MacArthur grants and 18,000 degrees from Mars); #1800's 'De caelo II.13–14' (the record writes II 13); #1795 given as rejecting hell as domination 'particularly against people… condemned by colonial authorities' where the record's figure is the one who takes made into the one who saves. "
              "4. Its cautions. Each is set as a distinction the records draw (genre: " + W(S3[4]) + "; #1806: " + W(S3[11]) + "; #1810: " + W(S3[14]) + "). Its tension table asks whether cross-domain operations share a mechanism (" + W(S3[17]) + "); #1802 limits itself to the seven domains, which the answer reports."),
 "notes": {"operator": "pasted 2026-12-04 05:24 EST, one attachment: 'it seems to basically recover it. lets seat all three and proceed with the audit $ " + Q3 + "'",
           "records_named": n3, "window_20_to_26nov": [W3[0], W3[-1], len(W3)], "window_active": A3W, "index_rows_checked": len(rows),
           "not_done": "#1792, #1794, #1799, #1801 and #1803 checked by title and date only; the three image captions not traced; which reading of 26 November the composer found not checked; no dimensional PER (window); no sophistry-measure reading.",
           "date_basis": "the day the paste was received", "source": "rebuild/capture-registry/intake-20261204-chatgpt-living-body/run-20-26nov-bounded.txt, the paste unchanged"}})
d3["findings"] = ["THE THESIS. " + W(S3[0]), "THE BOUNDARY TAKEN. " + W(S3[1]),
 "THE INDEX RIGHT. " + W(S3[2]) + " " + W(S3[3]) + " Checked row by row against the registry.",
 "THE WEEK RECOVERED. The two-weeks answer of the same morning named no record of 20–26 November; bounded and told not to organize retrospectively, the composer reads all seventeen. The operator: 'it seems to basically recover it'.",
 "GENRES. " + W(S3[4]), "SAPPHO. " + W(S3[5]), "THE BOOKS INTO AUTHORS. " + W(S3[6]) + " " + W(S3[7]),
 "VALIDITY AND PRODUCTION. " + W(S3[8]), "DEMAND FORMATION. " + W(S3[9]), "THE COMMA. " + W(S3[10]) + " " + W(S3[11]),
 "THE PARODY. " + W(S3[12]), "THE POEM. " + W(S3[13]), "THE INVALID FIGURE. " + W(S3[14]), "THE SUBSTITUTED DOMAIN. " + W(S3[15]),
 "HELL. " + W(S3[16]), "ITS CAUTION. " + W(S3[17]), "ITS QUESTION. " + W(S3[18]), "ITS SCOPE. " + W(S3[19])]
write(SL3, d3)
