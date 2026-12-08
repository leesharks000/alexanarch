"""Draft: one ChatGPT run of the record page's Ask ChatGPT string for #1836 (The New Testament Is Not a Christian Book), deposited the same
evening (2026-12-07 18:12); pasted 20:30 EST with the operator's reading. NEW address. Seated under the standing word (2026-12-03 06:58;
2026-12-04 13:48). Hand-read; spans asserted in the transcript; figures asserted in the seated text.
    python3 scripts/capture_intake.py <draft.json> --seat"""
import json, pathlib, re, urllib.parse as u
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
sp = lambda s: re.sub(r"\s+", " ", s)
seat = lambda n: sp((ROOT / f"data/texts/AXN-{REG[n]['hex']}-text.md").read_text(encoding="utf-8")) + " " + REG[n].get("description", "")
CAPS = {e["slug"]: e for e in json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]}
BYQ = {}
for e in CAPS.values(): BYQ.setdefault((e.get("q") or "", e.get("surface")), e)
END = "ChatGPT is AI and can make mistakes."
cl = lambda s: re.sub(r"\n{3,}", "\n\n", s).strip()
W = repr
OP = ("pasted 2026-12-07 20:30 EST as an attachment, with the operator's reading of it (kept in notes.operator_reading); seated under the standing word of 2026-12-03 06:58 "
      "(pasted compositions are seated by default) and 2026-12-04 13:48 ('they send prompts to chatgpt, not links, and i run them in incognito. normal prompts. normal captures').")
FRAME = ("A named-source question. The operator, 2026-12-07: 'the ontology functions totally differently when you ask for a named source ... framing that suggests named "
         "specific sources in which the user likely had an investment are treated entirely differently from public knowledge questions'; 'chatgpt is very good at it'. "
         "This capture measures fidelity to the named work, not admission to a common-knowledge answer.")
SHARKS_NOTE = ("The archive does not gender Lee Sharks (the author, 2026-11-24: 'it is not clear that lee sharks is a man'; the works and records write "
               "'a person' and avoid he/his). ")

def ask(n):
    t = (ROOT / f"s/records/{n}/index.html").read_text(encoding="utf-8")
    return u.unquote_plus(re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', t)[0])

def answer(n):
    raw = (H / f"run-{n}-20261207.txt").read_text(encoding="utf-8")
    a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
    b = raw.find("Log in to upload a file", a); b = b if b > 0 else raw.index(END, a)
    return raw, cl(raw[a:b])

def atoms(**k):
    base = {x: None for x in ["author", "title", "date", "claim boundary", "tradition", "corpus", "framework", "purpose", "commitments", "lineage", "identifier", "deposit chain"]}
    base.update({x.replace("_", " "): v for x, v in k.items()}); return base

def build(n, slug, S, figs, read, mt, d_line, reading, analysis, findings, at, per_v, per_note, notes_extra=None):
    Q = ask(n); raw, A = answer(n)
    miss = [s for s in S if s not in A]; assert not miss, (n, miss)
    for k, v in at.items(): assert v is None or v in A, (n, k, v)
    t = seat(n); bad = [f for f in figs if f not in t]; assert not bad, (n, bad)
    prior = BYQ.get((Q, "ChatGPT"))
    T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in'). The record page's "
         f"first Ask ChatGPT string for #{n}, run as a plain prompt with no URL. Received 2026-12-07 20:30 EST as an attachment. One answer. "
         "Source chips, image captions and the answer's own tables kept as pasted (the tables flattened to alternating lines); the interface furniture cut.]\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
    d = {"surface": "ChatGPT", "surfaces": ["ChatGPT"],
         "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
         "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated), and the operator's word of 2026-12-04 13:48.",
         "ev": "paste", "imgs": [], "s": "Revelation First", "date": "2026-12-07", "dates": ["2026-12-07"], "slug": slug, "q": Q, "turns": 1,
         "transcript": T, "transcript_raw": raw, "related_deposits": [n],
         "originator": {"name": REG[n].get("creator") or "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                        "basis": f"the record named in the string (#{n}). Recorded 2026-12-07."},
         "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the prompt the record page's first Ask ChatGPT string, no URL",
         "q_kind": (f"the record page's first Ask ChatGPT string for #{n}, as a plain prompt (a named-source question); a later OBSERVATION at the address seated as {prior['slug']}" if prior
                    else f"the record page's first Ask ChatGPT string for #{n}, as a plain prompt (a named-source question); NEW address"),
         "transcript_complete": "The answer complete from its heading to its last line before the interface furniture; tables as pasted (rendered as alternating lines); source chips and image captions without URLs.",
         "transcript_read": read, "cites": 1,
         "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
                        "note": "source chips as pasted ('alexanarch.org'); the link text carries no URL"}],
         "per_v": per_v, "per_note": per_note,
         "per_reading": {"target": n, "reached": {"kind": "same", "span": at.get("identifier") or at.get("title"), "basis": "the answer names the record"},
                         "atoms": atoms(**at), "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
         "mt": mt, "d": d_line, "reading": reading, "analysis": analysis, "findings": findings,
         "notes": dict({"operator": OP, "frame": FRAME, "version_read": f"#{n} as on main at 2026-12-07 20:30 EST ({REG[n].get('version') or 'v1.0'})",
                        "address_basis": "the string as the record page issues it, checked against s/records/%d/index.html; no URL" % n,
                        "date_basis": "the day the paste was received", "source": f"rebuild/capture-registry/intake-20261207-chatgpt-1836-ask/run-{n}-20261207.txt, unchanged"},
                       **(notes_extra or {}))}
    if prior: d["longitudinal_priors"] = [{"slug": prior["slug"], "date": (prior.get("dates") or [prior.get("date")])[-1]}]
    (H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", slug, "OBSERVATION of " + prior["slug"] if prior else "NEW", len(T))
    return A

PV_FULL = {"author": True, "inst": True, "id": True, "src": True}

OPREAD = ("the operator's reading, 2026-12-07 20:30 EST, with the paste: 'im not a huge fan of this. it misses the most important function of the socket philo created for the name jesus, "
          "the completion of which as in revelation is a natural operation. its treatment of universalizing and particularizing is extremely binary. i *do* deny the historicity of christ in "
          "any normal or common usage way that is meant. i do not deny the historicity of the *logos* - EXTREMELY improtant distinction ... it doesnt really build the sense of what a "
          "*threat* a unified diaspora across alexandria near wast judae persia etc could pose, or the consistency of the jews role as leading cultural producers. or the extent of the "
          "pogroms.' Much of this bears on the paper as deposited (v1.0), not only on the answer; the paper's own sentence at §6 ('One historical life can be real') is the warrant the answer uses.")
S = ["However, I have not yet retrieved the actual text of deposit #1836.",
     "I have now retrieved and read the complete deposited text, including its thirteen sections, notes and provenance appendix.",
     "Sharks is careful about one important limitation: Philo does not explicitly call the Logos Jesus in the surviving Greek corpus examined in the companion research.",
     "Sharks does not argue that Jesus could not have been a historical person.",
     "The author does not deny the historicity of Jesus.",
     "11. The third custody: Christianity's universalism is accompanied by the restriction of Jewish reproduction",
     "The conclusion is that Israel is not the obstacle to the universal city. Israel is its architecture.",
     "The book's ultimate proposition is therefore not that Christianity has no legitimate relationship to the New Testament. It is that Christianity's relationship to the New Testament has been mistaken for the New Testament's original relationship to the tradition that produced it."]
build(1836, "nt-not-christian-1836-ask-arguments-chatgpt-20261207", S,
      ["eighteen of twenty-eight", "forty-eight of forty-nine", "II.19–44", "II.209–210", "II.281–284", "βεβάδικεν", "1QS VI 2–9", "1QSa II 11–22", "CTh 16.8.25", "Israel is its architecture",
       "Philo nowhere calls the Logos Jesus", "One historical life can be real"],
      "READ IN FULL 2026-12-07; checked in #1836's seated text: the loci it gives (Vit. Mos. II.19–44; Ap. II.209–210, 281–284 and βεβάδικεν; 1QS VI 2–9; 1QSa II 11–22; CTh 16.8.25), the audit counts (eighteen of twenty-eight; forty-eight of forty-nine), 'Israel is its architecture', and the two sentences of the paper that warrant its weakest readings: 'Philo nowhere calls the Logos Jesus' and 'One historical life can be real'.",
      "THE NEW TESTAMENT IS NOT A CHRISTIAN BOOK ON CHATGPT, A PLAIN PROMPT, THE DEPOSIT'S FIRST EVENING — READ AT THE GRAIN OF ITS SECTIONS; THE PHILONIC SOCKET TAKEN AS A LIMITATION; THE PAPER'S HEDGE ON THE HISTORICAL LIFE RETURNED AS 'DOES NOT DENY THE HISTORICITY OF JESUS'",
      "THE ARGUMENTS OF #1836, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-07, THE RECORD PAGE'S ASK STRING, ABOUT TWO HOURS AFTER DEPOSIT. Thirteen sections walked in order; the three custodies; a confidence table; a list of what the author does not claim.",
      "The innocent reading first. The answer first says it has not retrieved the deposit, then that it has, and walks the thirteen sections in order: custody against origin, the transethnic field, law and gospel, universalism before Christianity, the table, the composed messiah and its restriction, the Jewishness of the messiah, the three custodies, the law on synagogues, source powers and Morrison's rich ore, and the restoration; it closes on Christianity's relation to the books mistaken for the books' relation to their tradition.",
      ("1. Retrieval. The answer reports non-retrieval and then retrieval in the same answer (" + W(S[0]) + "; " + W(S[1]) + "); the deposit was about two hours old, inside the ~24h lag the operator has recorded as normal. Its loci and counts check. "
       "2. The socket. The paper builds the name Jesus as an operation Philo composed (the renaming as re-striking, Mut. 121–123; the unnamed addressee of the oracle, Conf. 62–63), which Revelation's naming completes. The answer keeps the paper's caution and loses the construction (" + W(S[2]) + "); the operator reads the completion as 'a natural operation'. The paper's own sentence ('Philo nowhere calls the Logos Jesus') leads with the caution, so the loss is partly the paper's. "
       "3. Historicity. The answer twice reports that the author does not deny a historical Jesus (" + W(S[3]) + "; " + W(S[4]) + "). The second is the composer's summary; the paper's §6 sentence ('One historical life can be real') is its warrant. The operator's position is the reverse at the point that matters: the historicity affirmed is the Logos's, and a historical Christ in any ordinary sense is not affirmed. "
       "4. Mislabel. It heads §11 as 'the third custody' (" + W(S[5]) + "); the paper's third custody is the discipline (§12), and §11 is the production of particularism. "
       "5. Binary. Its universal/particular account follows the paper's sections closely (" + W(S[6]) + "); the operator finds the paper's own treatment too binary. 6. Its close is accurate to the paper (" + W(S[7]) + ")."),
      ["NOT YET, THEN READ. " + W(S[0]) + " / " + W(S[1]), "THE SOCKET AS LIMITATION. " + W(S[2]), "THE HISTORICAL LIFE. " + W(S[3]), "THE HISTORICITY SUMMARY. " + W(S[4]),
       "§11 MISLABELLED. " + W(S[5]), "ISRAEL AS ARCHITECTURE. " + W(S[6]), "ITS CLOSE. " + W(S[7]), "THE OPERATOR'S READING. Recorded in notes.operator_reading; it bears on the paper as deposited."],
      dict(author="Lee Sharks", title="The New Testament Is Not a Christian Book: Fragmenting a Tradition (EA-REVFIRST-NTNC-01)",
           identifier="Read the complete deposited text — Alexanarch #1836",
           purpose="It challenges the historical direction of explanation: whether Christianity produced the New Testament, or whether the textual tradition represented by the New Testament helped produce Christianity.",
           claim_boundary="The most important distinction to retain when evaluating this work is that its theory of literary provenance, its Revelation-first chronology and its three-custody history are related, but not interchangeable.",
           framework="The book's historical theory can be compressed into this structure:", tradition="The proposed object is a transethnic literary tradition with a Jewish genealogy.",
           lineage="The companion study In the Midst of the Seven (#1758) argues that Revelation's opening vision and seven messages transform an existing Philonic arrangement.",
           commitments="The question is who gets credited with making the literature.", deposit_chain="Sharks draws on The Second Custody (#1827)."),
      PV_FULL, "Lee Sharks named; title, EA-REVFIRST-NTNC-01 and #1836; the voices not named; the operator's reading recorded.",
      {"operator_reading": OPREAD})
