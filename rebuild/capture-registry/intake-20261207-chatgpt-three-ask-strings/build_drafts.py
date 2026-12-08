"""Drafts: three ChatGPT runs of the record pages' Ask ChatGPT strings (#1833, #1834, #1835), seated by the operator's standing word
(2026-12-03 06:58: pasted compositions are seated by default; 2026-12-04 13:48: the Ask strings "send prompts to chatgpt, not links, and i run
them in incognito. normal prompts. normal captures"). Pasted 2026-12-07 19:23 EST as three attachments with the note "two from their ask chatgpt
prompt". Each string is the first Ask string on the record page, checked against the page; no URL is in any of them.
  Routing: #1833 is a later OBSERVATION at the address seated as johannine-aperture-1833-ask-arguments-chatgpt-20261207 (a different run: its
  text is not in the earlier transcript); #1834 and #1835 are NEW.
  Reading frame (the operator, 2026-12-07, on the foreclosure machine arm): a question that names a specific source is treated "entirely differently
  from public knowledge questions"; "chatgpt is very good at it". These are named-source questions: they measure fidelity to a named work, not
  whether the work is admitted to a common-knowledge answer.
Hand-read; every quoted span asserted in its transcript; figures and loci asserted in the seated texts where stated in transcript_read.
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
OP = ("pasted 2026-12-07 19:23 EST as three attachments, with the note 'two from their ask chatgpt prompt'; seated under the standing word of 2026-12-03 06:58 "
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
         f"first Ask ChatGPT string for #{n}, run as a plain prompt with no URL. Received 2026-12-07 19:23 EST as an attachment, one of three. One answer. "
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
         "notes": dict({"operator": OP, "frame": FRAME, "version_read": f"#{n} as on main at 2026-12-07 19:23 EST ({REG[n].get('version') or 'v1.0'})",
                        "address_basis": "the string as the record page issues it, checked against s/records/%d/index.html; no URL" % n,
                        "date_basis": "the day the paste was received", "source": f"rebuild/capture-registry/intake-20261207-chatgpt-three-ask-strings/run-{n}-20261207.txt, unchanged"},
                       **(notes_extra or {}))}
    if prior: d["longitudinal_priors"] = [{"slug": prior["slug"], "date": (prior.get("dates") or [prior.get("date")])[-1]}]
    (H / (slug + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", slug, "OBSERVATION of " + prior["slug"] if prior else "NEW", len(T))
    return A

PV_FULL = {"author": True, "inst": True, "id": True, "src": True}

# ─────────────── #1833 The Johannine Aperture
S = ["Revelation precedes John, and John's Gospel narrates the formation of a relationship that Revelation presents as already constituted.",
     "Necessity is not chronology.",
     "An important qualification: Sharks explicitly acknowledges that the lens-flicker argument is a reading of the textual configuration, not yet a successfully completed sealed test. It is not presented as experimentally established chronology.",
     "Crucially, the 29.9% figure is explicitly described as descriptive rather than comparative. The paper acknowledges that a control-source calculation is still owed.",
     "The most important revision in v1.1 is its withdrawal of the claim that John necessarily follows the Synoptics. That correction makes the argument more internally consistent.",
     "The witness's authority is fulfilled through its own disappearance.",
     "His argument is that Revelation supplies the former, while the Synoptics, particularly Mark, supply much of the latter.",
     "His proposed operation is REALIZE."]
build(1833, "johannine-aperture-1833-ask-arguments-chatgpt-20261207-run2", S,
      ["263", "879", "29.9", "57", "383", "43.6", "167", "301", "17 of 19", "Mark 2:9", "Mark 14:3", "necessity is not chronology", "APERTURE-01", "J4.1", "REALIZE", "GENESIS", "lens flicker", "3:30"],
      "READ IN FULL 2026-12-07; checked in #1833's seated text: 263 of 879 (29.9%), the 83 rows and their classes (57 generable), the combined map (383; 43.6%; 167 by the frame instrument), 301 and 34 rare strings, T1's 17 of 19, Mark 2:9 and 14:3, 'necessity is not chronology' (V.4), H2 withdrawn in v1.1, APERTURE-01 and J4.1, REALIZE and GENESIS, the lens flicker, 3:30.",
      "THE JOHANNINE APERTURE ON CHATGPT, A PLAIN PROMPT, A SECOND RUN — READ AT GRAIN; THE v1.1 WITHDRAWAL OF H2 AND 'NECESSITY IS NOT CHRONOLOGY' KEPT; SHARKS GIVEN AS 'HIS' TWICE",
      "THE ARGUMENTS OF #1833, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-07, THE RECORD PAGE'S ASK STRING, SECOND RUN. Eleven sections and an assessment; the aperture; the lens flicker; Thomas; the grammar; the 83 rows; the histories; the limits.",
      "The innocent reading first. The answer reads the paper as a generative account of John from Revelation's architecture, with the Synoptics supplying narrative particulars and Thomas the positions John answers; it keeps the aperture (the Baptist as the witness through whom the light enters), the lens flicker of Rev 1:9–2:17 against John 1:6–42, the operators, the 83 rows and their classes, H1–H5, v1.1's withdrawal of H2, and the paper's owed controls, and closes on the witness giving way to the witnessed.",
      ("1. Read at grain, at the version deposited: the figures and loci check, and it reads v1.1, not v1.0, saying so ('The distinctions above follow the deposited version dated 7 December 2026, not the superseded v1.0 position'). "
       "2. The paper's own bounds are kept as the paper's (" + W(S[2]) + "; " + W(S[3]) + "), and its correction is reported in its own words (" + W(S[1]) + "; " + W(S[4]) + "). "
       "3. Its strongest sentence is its own reading of the law of the passage (" + W(S[5]) + "), which is the paper's 3:30 ('The aperture opens and steps back'). "
       "4. The gendering. " + SHARKS_NOTE + "The answer gives Sharks as 'his' twice (" + W(S[6]) + "; " + W(S[7]) + "); its other he/him are the Baptist's and Jesus's. "
       "5. Against the frame: a named-source question, answered with fidelity, as the operator's note of the same day predicts for ChatGPT."),
      ["THE DIRECTIONAL CLAIM. " + W(S[0]), "NECESSITY IS NOT CHRONOLOGY. " + W(S[1]), "THE LENS FLICKER BOUNDED. " + W(S[2]), "THE CONTROL OWED. " + W(S[3]),
       "v1.1 READ. " + W(S[4]), "THE APERTURE'S LAW. " + W(S[5]), "SHARKS GIVEN AS 'HIS'. " + SHARKS_NOTE + W(S[6]) + "; " + W(S[7])],
      dict(author="Lee Sharks", title="The arguments of The Johannine Aperture", identifier="Lee Sharks, “The Johannine Aperture: How to Write the Gospel of John from Revelation” (EA-REVFIRST-JOHN-01), Alexanarch deposit #1833, AXN:0DEA, version 1.1.",
           purpose="The paper's central argument is that the Gospel of John can be understood as a composition generated from the architecture of the Book of Revelation, with the Synoptic Gospels supplying much of its narrative material and the Gospel of Thomas supplying positions to which John responds.",
           claim_boundary=S[3], framework="This is the paper's methodological contribution: transformation becomes something that can be itemized and checked rather than simply asserted.",
           corpus="The Dead Sea Scrolls: provide the background for the dualistic vocabulary of light and darkness, truth and error, and the opposing spiritual identities of humanity.",
           commitments=S[1], date="The distinctions above follow the deposited version dated 7 December 2026, not the superseded v1.0 position."),
      PV_FULL, "Lee Sharks named (and given as 'his' twice); title, EA-REVFIRST-JOHN-01, #1833, AXN:0DEA and v1.1.",
      {"gendering": SHARKS_NOTE + "Two occurrences: " + W(S[6]) + "; " + W(S[7]) + "."})

# ─────────────── #1834 The Unwarranted Arrow
S = ["A direction between two texts is identified only if no admissible history realizes the same evidence the other way.",
     "Morrow makes a particularly important philological point: addition and omission are descriptions from opposite starting positions.",
     "The lemma instrument misses all fourteen.",
     "The paper explicitly retains the instrument as a promising but uncalibrated method.",
     "He does not claim to have established that the historical New Testament emerged through the proposed Revelation-first sequence. Indeed, he explicitly says that no new New Testament chronology is established by the paper.",
     "These qualifications are not external objections that the paper overlooks. Several are explicitly incorporated into its research design.",
     "The title's unwarranted arrow is the arrow assigned to a textual relationship before the evidence has earned the right to assign it."]
HE34 = ["He constructs counterexamples", "His objection concerns its direction", "He also challenges the accompanying motive argument", "His mathematical argument is particularly important",
        "His answer is no", "He requires that the restrictions shared by the arguments", "His criticism is therefore more precise", "he carefully refuses to turn an order of argument",
        "He is showing how an apparently successful new method", "He does not claim to have established", "he explicitly says that no new New Testament chronology"]
A34 = build(1834, "unwarranted-arrow-1834-ask-arguments-chatgpt-20261207", S,
      ["A direction is identified only if no admissible history realizes the same evidence the other way", "135 concordant", "0.864", "+5.7", "+1.5", "−5.0", "+5.04", "+2.17", "0.937", "0.971",
       "389", "184", "No result here establishes a new chronology of the New Testament", "composed by the present author under the name Jack Feist", "EXT-QUR-01"],
      "READ IN FULL 2026-12-07; checked in #1834's seated text: the identifiability criterion (the capsule's kernel), EXT-QUR-01 and 135 concordant pairs, Chatterton 0.864, the asymmetry signs +5.7, +1.5, −5.0, rare-term uptake +5.04 and +2.17 with AUC 0.937 and 0.971, the fourteen root-retained rows, 389 and 184 for Galatians, the Antioch sentence, and 'No result here establishes a new chronology of the New Testament'.",
      "THE UNWARRANTED ARROW ON CHATGPT, A PLAIN PROMPT — READ AT GRAIN; THE PAPER'S OWN WITHDRAWAL OF THE RECOGNITION ARROW KEPT; MORROW GIVEN AS 'HE' ELEVEN TIMES",
      "THE ARGUMENTS OF #1834, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-07, THE RECORD PAGE'S ASK STRING. Twelve sections; R, T, D, H; the counterexamples; convergence; selection; the lexical record; Antioch; the recognition arrow; joint necessity.",
      "The innocent reading first. The answer reads the paper as an identifiability argument: relation is not direction, and a direction is identified only when no admissible history realizes the evidence the other way. It keeps the four objects, the counterexamples to fatigue, brevity, order and dispersal, the critique of convergence, selection and dependence, the computational record, the relational alternative, Antioch as calibration, the recognition arrow withdrawn, and the four standings of a method.",
      ("1. Read at grain; every figure checks, and the governing criterion is the paper's own sentence, near verbatim (" + W(S[0]) + "). "
       "2. The bounds are the paper's: the recognition arrow kept as uncalibrated (" + W(S[3]) + ") and no chronology claimed (" + W(S[4]) + "). "
       "3. Its own limitations section is a composer's caveat list, and it says so itself (" + W(S[5]) + "): by the operator's test of 2026-12-04 each caveat restates a provision the paper makes. "
       "4. The gendering. The answer gives Talos Morrow as 'he' or 'his' eleven times (" + "; ".join(HE34) + "). The archive gives Morrow as 'her' (#1817: 'Morrow had built, under her own name'); the answer's pronoun has no source in #1834. "
       "5. Against the frame: a named-source question, answered with fidelity."),
      ["THE CRITERION. " + W(S[0]), "ADDITION AND OMISSION. " + W(S[1]), "THE FOURTEEN. " + W(S[2]), "THE ARROW WITHDRAWN. " + W(S[3]), "NO CHRONOLOGY. " + W(S[4]),
       "CAVEATS ARE THE PAPER'S. " + W(S[5]), "MORROW GIVEN AS 'HE'. Eleven times; the archive gives 'her' (#1817).", "ITS CLOSE. " + W(S[6])],
      dict(author="Talos Morrow", title="The argument of The Unwarranted Arrow (EA-ARROW-01)", identifier="Talos Morrow, The Unwarranted Arrow: Computational Textual Criticism, Identifiability, and the Limits of the Lexical (EA-ARROW-01), v1.0, 6 December 2026, Alexanarch deposit #1834, AXN:0DEB.",
           purpose="Talos Morrow's central argument is that textual resemblance, even when measured computationally and supported by several converging observations, does not by itself establish the historical direction of dependence between texts.",
           claim_boundary=S[4][S[4].index("Indeed"):], framework="This is an identifiability criterion.", commitments=S[0],
           tradition="The paper challenges a fundamental habit of textual criticism: moving from an observation about two literary works to a claim about which work came first, which borrowed from which, and how the relationship arose.",
           corpus="The Gospel of Antioch is a modern sayings gospel composed by the present author under the name Jack Feist, using the Gospel of Thomas as its antecedent.",
           date="v1.0, 6 December 2026"),
      PV_FULL, "Talos Morrow named (and given as 'he' eleven times); title, EA-ARROW-01, v1.0, #1834 and AXN:0DEB.",
      {"gendering": "Eleven occurrences of he/his for Morrow: " + "; ".join(HE34) + ". The archive: 'Morrow had built, under her own name' (#1817)."})
assert all(h in A34 for h in HE34) and len(HE34) == 11

# ─────────────── #1835 The Greek Thomas
S = ["It is not simply a translation of the Coptic Gospel of Thomas, nor is it a claim to have discovered a previously unknown Greek manuscript.",
     "The author explicitly declines to make that historical claim. Even though a Greek original is considered likely, the reconstruction does not use that likelihood as proof.",
     "This is important because the Coptic is being used as a control on the reconstruction of damaged Greek, rather than as a reason to rewrite the Greek witnesses to make them agree.",
     "The combined lexicon gth-lex.json is deliberately withheld from the public attachments because it contains Dice counts derived from the restricted Sahidica resource.",
     "Consequently, logion 24 remains classified as composed from the Coptic, despite the existence of this surviving Greek witness.",
     "Coptic evidence → reconstructed Greek → English translation.",
     "Its greatest vulnerability is also clear: the reconstructed portions depend on lexical and grammatical choices that remain open to independent philological challenge."]
build(1835, "greek-thomas-1835-ask-what-is-chatgpt-20261207", S,
      ["166", "81", "71", "1 overruled", "0.421", "19 agree; 23 differ in 5 lemmas", "gth-lex.json", "Sahidica", "frg. d", "77b", "A Greek original is likely, but not because of anything in this work",
       "In wholly composed logia the brackets are dropped", "the Judeans"],
      "READ IN FULL 2026-12-07; checked in #1835's seated text: the restoration counts (166 groups; 81 content; 71 supported; 1 overruled), GTH-02's recall 0.421, the 42 roots (19 agree; 23 differ in 5 lemmas), gth-lex.json withheld for its Sahidica counts, frg. d of P.Oxy. 655 at 24 not yet seated, the 77b catchword, 'A Greek original is likely, but not because of anything in this work', the bracket conventions, 43's 'the Judeans'.",
      "THE GREEK THOMAS ON CHATGPT, A PLAIN PROMPT — READ AT GRAIN; THE P / P+C / C BOUNDARY, THE FAILED RUNS, THE WITHHELD LEXICON AND frg. d ALL KEPT",
      "WHAT #1835 IS AND HOW IT WORKS, ON CHATGPT, SIGNED OUT, INCOGNITO, 2026-12-07, THE RECORD PAGE'S ASK STRING. Nine sections; the textual problem; the two procedures; the root layer; the sigla; the English; the limits.",
      "The innocent reading first. The answer reads the work as a computationally assisted critical reconstruction, not a translation and not a found manuscript; it keeps the two procedures (papyrus kept and checked; Greek composed from the Coptic by ranked rules), the restoration counts, the sealed runs with their failures, the Sahidica re-derivation and the withheld lexicon, the P / P+C / C marks and the brackets, the English made from the Greek in Antioch's register, frg. d outstanding, the direction reading, and the language of composition left open.",
      ("1. Read at grain; every figure checks, and the reconstruction's own non-claims are carried as its own (" + W(S[0]) + "; " + W(S[1]) + ", the deposit's 'A Greek original is likely, but not because of anything in this work'). "
       "2. The method's point is kept in the answer's words (" + W(S[2]) + "), with the order of making (" + W(S[5]) + "). "
       "3. What the deposit withholds and owes is reported as withheld and owed (" + W(S[3]) + "; " + W(S[4]) + "). "
       "4. Its vulnerability is stated as the deposit states it of itself: no specialist has reviewed the composed Greek (" + W(S[6]) + "). "
       "5. It names TACHYON as maker and Lee Sharks only for Antioch's register, which is the byline as ruled. Against the frame: a named-source question, answered with fidelity."),
      ["NOT A TRANSLATION, NOT A FIND. " + W(S[0]), "THE LANGUAGE LEFT OPEN. " + W(S[1]), "THE COPTIC AS CONTROL. " + W(S[2]), "THE LEXICON WITHHELD. " + W(S[3]),
       "frg. d OWED. " + W(S[4]), "THE ORDER OF MAKING. " + W(S[5]), "ITS VULNERABILITY. " + W(S[6])],
      dict(author="The work was created by TACHYON (Claude, Anthropic) and deposited on 7 December 2026 in the Alexanarch archive as deposit #1835, identifier AXN:0DF5.",
           title="What is The Greek Thomas (EA-REVFIRST-GTH-01)?", identifier="TACHYON · EA-REVFIRST-GTH-01 · Version 1.0 · 7 December 2026",
           purpose="It attempts something more specific: reconstructing a readable Greek version of Thomas by combining surviving ancient Greek manuscript evidence with carefully controlled reconstruction of the passages for which Greek evidence is missing.",
           claim_boundary=S[1], corpus="Nag Hammadi Codex II, tractate 2 (NHC II,2), approximately 350 CE.", framework="The P/P+C/C classification is arguably the project's most important editorial decision.",
           commitments="Prefer Thomas's Coptic wording over canonical parallels. The reconstruction does not simply import familiar Gospel formulations from Matthew, Mark or Luke.",
           date="deposited on 7 December 2026", lineage="It follows the register of the Gospel of Antioch, associated with Lee Sharks."),
      PV_FULL, "TACHYON (Claude, Anthropic) named as maker; title, EA-REVFIRST-GTH-01, v1.0, #1835 and AXN:0DF5; CC BY 4.0 given; Lee Sharks named for Antioch's register.")
