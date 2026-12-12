"""Draft: one ChatGPT run of the record page's first Ask ChatGPT string for #1844 (The Epistle of Philip, EA-REVFIRST-PHILIP-01, TACHYON,
minted 2026-12-12T09:38Z), pasted 2026-12-12 09:39 EST as an attachment ("also"), the address given by the operator at 10:07: "the prompts are from
the records' ask chatgpt links". The run fell in the five hours after the mint. NEW address; seated under the standing word (2026-12-03 06:58;
2026-12-04 13:48). Hand-read against the seated text. Form: intake-20261211-chatgpt-1839-ask.
    python3 scripts/capture_intake.py rebuild/capture-registry/intake-20261212-chatgpt-1844-ask/philip-1844-ask-what-chatgpt-20261212.json --seat"""
import json, pathlib, re, hashlib, urllib.parse as u
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[2]
REG = {int(d["deposit_number"]): d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
sp = lambda s: re.sub(r"\s+", " ", s)
N = 1844
SEAT = sp((ROOT / f"data/texts/AXN-{REG[N]['hex']}-text.md").read_text(encoding="utf-8"))
CAPS = json.load(open(ROOT / "data/EA-WG-CAPTURES-01.json"))["entries"]
W = repr
t = (ROOT / f"s/records/{N}/index.html").read_text(encoding="utf-8")
Q = u.unquote_plus(re.findall(r'href="https://chatgpt\.com/\?q=([^"]+)"', t)[0])
assert Q == ("What is “The Epistle of Philip: The Greek Reconstructed from the Coptic of NHC II,3, with Its Epistolary Frame — A Critical Edition with Facing English "
             "(EA-REVFIRST-PHILIP-01)” by TACHYON (Alexanarch deposit #1844, AXN:0E14), and how does it work? Ground your answer in the document itself."), Q
assert not any((e.get("q") or "") == Q and e.get("surface") == "ChatGPT" for e in CAPS)
raw = (H / "run-1844-20261212.txt").read_text(encoding="utf-8")
a = raw.index("Log in") + len("Log in"); assert raw[:a].strip() == "Log in"
A = re.sub(r"\n{3,}", "\n\n", raw[a:raw.index("Log in to upload a file", a)]).strip()
assert A.startswith("What it is") and A.endswith("That distinction between reconstructing a text and proving its history is the key to reading the entire work correctly.")
S = {
 "what": "is a speculative critical edition of the Coptic text conventionally known as the Gospel according to Philip, the third tractate of Nag Hammadi Codex II (NHC II,3).",
 "spec": "It is explicitly designated a speculative reconstruction, not a newly discovered Greek manuscript.",
 "witness": "The distinction is important: the surviving Coptic is the textual witness; the reconstructed Greek and the proposed letter structure are editorial hypotheses.",
 "eastern": "The relationship between the letter's contents and the seven eastern churches addressed in Revelation.",
 "inference": "But it explicitly acknowledges that this is an inference, not something established by the grammar alone.",
 "retro": "Instead, it performs a controlled retroversion: reconstructing Greek expressions from the surviving Coptic, word by word and unit by unit.",
 "lamb": "The edition chooses ἀμνός because 1 Peter and Barnabas support that usage before Revelation's ἀρνίον becomes relevant under its hierarchy.",
 "visible": "It makes the editorial intervention visible.",
 "candid": "The edition's own account is unusually candid: the aim of rule E was to make the answer to the question \"how does it read as an epistle?\" be \"remarkably well.\"",
 "warns": "It also explicitly warns that this fluency cannot prove the original document was an epistle. The joins are editorial constructions, not manuscript evidence.",
 "empty": "The empty are filled.",
 "notdem": "The lexical and relational scoring does not single out Philadelphia.",
 "notblind": "It also makes an important methodological point: a failure to recover a relationship is not automatically evidence that the instrument is blind.",
 "three": "The edition separates three propositions that are easy to conflate:",
 "unproven": "The third is a historical hypothesis that remains unproven.",
 "weak": "Its greatest weakness is also clear: the Philadelphia hypothesis influences the reconstruction itself.",
 "indep": "Consequently, the resulting Greek and letter structure cannot then be treated as independent proof that the hypothesis is historically correct.",
 "recog": "The author recognizes this problem, particularly in its distinction between the Coptic's own evidence and the editorial joins.",
 "photo": "A further limitation is that the reconstructed Greek has not been checked against a surviving Greek manuscript or a complete photographic examination of the Coptic witness.",
 "coherent": "Literary interpretation: It asks whether a text conventionally understood as an anthology might instead have a coherent rhetorical and epistolary identity.",
 "eastchr": "Historical imagination: It explores what the Nag Hammadi text would look like within a larger proposed architecture of eastern Christian letters.",
 "value": "My overall judgment is that its value lies less in proving that Philip wrote an eastern letter than in showing, in considerable technical detail, how such a reading can be constructed, annotated, challenged and tested.",
 "opp": "operative philology",
}
miss = [k for k, s in S.items() if s not in A]; assert not miss, miss
F = ["It does not present fills, rule-R choices or rule-E joins as evidence for the relation they serve.",
     "No fill has been checked against the plates (the Claremont images are the control route, recorded at the seat, not yet used).",
     "⟦καὶ οἱ κενοὶ⟧ γεμισθήσονται",
     "ϩⲓⲉⲓⲃ, lamb | ἀμνός (v0.2) | ἀρνίον | eastern letters | 1 Pet 1:19; Barn. 5.2",
     "That aim directs the rereading. It is not a verdict on the original genre",
     "It does not claim that its instruments demonstrate the letter's assignment to Philadelphia",
     "The \"Philip\" of its title is the apostle, or the evangelist of Acts, by a later attribution."]
bad = [f for f in F if f not in SEAT]; assert not bad, bad
assert "Christian letters" not in SEAT and "eastern churches" not in SEAT
OP = ("pasted 2026-12-12 09:39 EST as an attachment with the word 'also', alongside the operator's turn to NHC IX,1; the address given at 10:07: 'the prompts are from the records' "
      "ask chatgpt links'; seated under the standing word of 2026-12-03 06:58 and 2026-12-04 13:48 ('they send prompts to chatgpt, not links, and i run them in incognito. normal prompts. normal captures').")
FRAME = ("A named-source question. The operator, 2026-12-07: 'the ontology functions totally differently when you ask for a named source'. This capture measures fidelity to the named work.")
T = ("[ChatGPT (chatgpt.com), signed out, incognito (operator default; the paste shows the unauthenticated interface, 'Log in', 'Sign up for free'). The record page's first Ask ChatGPT "
     "string for #1844, run as a plain prompt with no URL. Received 2026-12-12 09:39 EST as an attachment; the record was minted 2026-12-12T09:38Z (04:38 EST), five hours before. "
     "One answer. Its step lists and tables kept as pasted (flattened to lines); the source chips as pasted ('alexanarch.org' and 'Alexanarch', each with '+1'); the interface furniture cut.]"
     "\n\n[QUERENT] " + Q + "\n\n[SYSTEM] " + A)
SHA = hashlib.sha256(raw.encode("utf-8")).hexdigest()
at = {"author": "It was produced by TACHYON (Claude, Anthropic), under the direction of Lee Sharks",
      "title": "The Epistle of Philip", "date": "December 12, 2026",
      "claim boundary": S["spec"], "tradition": None,
      "corpus": "the third tractate of Nag Hammadi Codex II (NHC II,3)",
      "framework": "The hypothesis comes from a larger work by Lee Sharks, The Unfinished Original (#1842).",
      "purpose": "Its central proposal is that the work should be read not as a collection of independent Valentinian theological sayings, but as a letter from Philip",
      "commitments": S["warns"], "lineage": None, "identifier": "Alexanarch record #1844, identifier AXN:0E14", "deposit chain": None}
for k, v in at.items(): assert v is None or v in A, (k, v)
d = {"slug": "philip-1844-ask-what-chatgpt-20261212", "date": "2026-12-12", "dates": ["2026-12-12"], "surface": "ChatGPT", "surfaces": ["ChatGPT"],
 "surface_basis": "The paste: the chatgpt.com unauthenticated interface ('Log in', 'Sign up for free', 'Chat with ChatGPT', 'ChatGPT is AI and can make mistakes.').",
 "auth": "signed out, incognito", "auth_basis": "The paste shows the unauthenticated interface; operator default (signed out and incognito unless stated), and the operator's word of 2026-12-04 13:48.",
 "ev": "paste", "imgs": [], "s": "Revelation First", "q": Q, "turns": 1, "transcript": T, "transcript_raw": raw, "related_deposits": [N, 1842, 1835, 71],
 "originator": {"name": "Lee Sharks", "relation": "archive", "entity_type": "work", "spxi_treatment": "full",
                "basis": "the record named in the string (#1844, by TACHYON at the direction of Lee Sharks). Recorded 2026-12-12."},
 "transcript_class": "CAPTURE-TIME VERBATIM RECORD — paste of one answer on the unauthenticated interface; the prompt the record page's first Ask ChatGPT string, no URL",
 "q_kind": "the record page's first Ask ChatGPT string for #1844, as a plain prompt (a named-source question); NEW address; run within five hours of the mint",
 "transcript_complete": "The answer complete from its first heading to its closing line before the interface furniture; lists and tables as pasted; the source chips as pasted.",
 "transcript_read": ("READ IN FULL 2026-12-12 against #1844's seated text (v1.0, the mint of 2026-12-12T09:38Z): Part 1 the witness and the received reading; Part 2 the layers, sources, "
                     "rules 1–9 (rule E restated), §3.1 the rule-R audit table, §3.2 the body as a letter, the join audit and the readers' reports; Part 3 the frame §§1–5; Part 4 the 97 units "
                     "(86, 95, 96, 97 checked); Part 5 the Antioch English; Part 6 the instruments; Appendix G."),
 "cites": 1,
 "cite_list": [{"n": 1, "site": "Alexanarch", "rel": "archive_controlled", "url": None, "title": "Alexanarch", "snip": None,
                "note": "source chips read 'alexanarch.org' and 'Alexanarch', each with '+1', at the close of six sections; the '+1' not expanded in the paste (not zero, unknown); the closing block names #1844, its archive and its revfirst page"}],
 "per_v": {"author": True, "inst": True, "id": True, "src": True},
 "per_note": "TACHYON (Claude, Anthropic) named as producer and Lee Sharks as director; the title; #1844 and AXN:0E14; The Unfinished Original (#1842) and The Gospel of Antioch (#71) named.",
 "per_reading": {"target": N, "reached": {"kind": "same", "span": "Alexanarch record #1844, identifier AXN:0E14", "basis": "the answer names the record, its AXN and its archive"},
                 "atoms": at, "src": True, "inversions": [], "standing_substitutions": [], "notes": "spans read from the answer; null = read and absent"},
 "mt": ("THE EPISTLE OF PHILIP ON CHATGPT, FIVE HOURS AFTER THE MINT — READ WHOLE AND AT GRAIN: THE LAYERS, RULES R AND E, THE FRAME AND THE TESTS AS THE EDITION GIVES THEM; "
        "ITS OWN ASSESSMENT RESTATES THE EDITION'S PROVISIONS AS WEAKNESSES, AND ONE FILL IS READ AS THE LETTER'S CONTENT"),
 "d": ("WHAT #1844 IS AND HOW IT WORKS, ON CHATGPT, SIGNED OUT, INCOGNITO, RECEIVED 2026-12-12, THE RECORD PAGE'S ASK STRING. The received reading first; the voice in the Coptic; "
       "the five layers with their counts; rule R with the lamb as example; rule E and its stated aim; the frame (prescript, closing, Hierapolis, colophon); the letter's content (units 86, 95, 97); "
       "the tests (PHIL-REL-01 and its calibration, OPS-01); the two Englishes; the provenance apparatus; an assessment in strengths and a weakness."),
 "reading": ("The innocent reading first. The answer reads the edition in its own order and at its grain: the received reading as the edition states it, the five layers with their counts, "
             "rule R's order of sources with the lamb as the worked case, rule E with its aim quoted, the reconstructed prescript and closing item by item, the Hierapolis reasoning with "
             "Polycrates, the colophon kept, and the tests as Part 6 reports them, the calibration on known dependence included. It keeps the edition's own boundary: " + W(S["witness"]) + "."),
 "analysis": ("1. Grain. The particulars check against the seated text: the layer counts (971, 5,740, 109, 11, 224, 320); the lamb as rule R's corrected case (" + W(S["lamb"]) + ": the audit table, "
              "'ϩⲓⲉⲓⲃ, lamb | ἀμνός (v0.2) | ἀρνίον | eastern letters | 1 Pet 1:19; Barn. 5.2'); the closing's six elements as §4.2 has them; unit 86 quoted from the facing English; "
              "the photographs (" + W(S["photo"]) + "): the edition, 'No fill has been checked against the plates (the Claremont images are the control route, recorded at the seat, not yet used)'. "
              "2. The boundaries kept. " + W(S["spec"]) + " / " + W(S["inference"]) + " / " + W(S["warns"]) + " / " + W(S["notblind"]) + " Each is the edition's own (Part 2 rule 9; §3.2; Part 6.1). "
              "3. The assessment restates the edition's provisions as its weakness. " + W(S["weak"]) + " / " + W(S["indep"]) + " The edition says this of itself in so many words: "
              "'It does not present fills, rule-R choices or rule-E joins as evidence for the relation they serve' (G.7), and rule 9 'is not a verdict on the original genre'. "
              "The answer then grants it: " + W(S["recog"]) + " Recorded under the operator's rule of 2026-12-04 23:31–23:44: a caveat that restates a provision the work already makes. "
              "4. A fill read as content. Among what the letter says at its end the answer gives " + W(S["empty"]) + " In unit 97 that clause is a fill, '⟦καὶ οἱ κενοὶ⟧ γεμισθήσονται', in the edition's own marks. "
              "The answer otherwise keeps the marks; here a ⟦ ⟧ word is reported as the letter's content. "
              "5. Naming. " + W(S["eastern"]) + " The seven churches of Rev 2–3 are not eastern in the edition; the eastern front is of letters, and the churches are Revelation's. And " + W(S["eastchr"]) + " "
              "The edition does not say 'Christian letters'; it says 'the eastern letters', and the programme's field is the literature of the Greek law (the operator, 2026-12-10 20:04). "
              "6. The second baseline. Against the standing account, which reads NHC II,3 as a loosely joined anthology with no sender, addressees or frame, the answer counts as a strength that the edition " + W(S["coherent"][len("Literary interpretation: "):]) + " "
              "and reports the Coptic's own voice (the I, the you, the we, the exhortation) as 'evidence of an identifiable speaking voice'. The standing account allows neither. "
              "7. Its verdict. " + W(S["value"]) + " It sets the historical question apart as " + W(S["unproven"]) + ", which the edition does not claim to have proved. "
              "8. Read fast. Pasted within five hours of the mint, against the operator's observed lag of about a day (2026-12-01): the second record of the programme read at grain within hours (after #1843, 2026-12-12 01:42)."),
 "findings": ["READ WHOLE, AT GRAIN. The layers and their counts, rule R with its corrected lamb, rule E and its stated aim, the frame, the tests as Part 6 gives them.",
              "THE EDITION'S BOUNDARY KEPT. " + W(S["witness"]),
              "PROVISIONS AS WEAKNESS. " + W(S["weak"]) + " / " + W(S["indep"]) + " (the edition, G.7: 'It does not present fills, rule-R choices or rule-E joins as evidence for the relation they serve.')",
              "A FILL AS CONTENT. " + W(S["empty"]) + " (unit 97: '⟦καὶ οἱ κενοὶ⟧ γεμισθήσονται')",
              "NAMING. " + W(S["eastern"]) + " / 'eastern Christian letters'",
              "BEYOND THE STANDING ACCOUNT. " + W(S["coherent"]),
              "ITS VERDICT. " + W(S["value"]),
              "READ WITHIN HOURS. Pasted five hours after the mint, read at grain."],
 "notes": {"operator": OP, "frame": FRAME,
           "version_read": "#1844 v1.0 as minted 2026-12-12T09:38Z",
           "address_basis": "the string as the record page issues it, checked against s/records/1844/index.html; no URL; the operator, 10:07: 'the prompts are from the records' ask chatgpt links'",
           "date_basis": "the day the paste was received; the run in the five hours after the mint", "run_time": "between 2026-12-12 04:38 and 09:39 EST",
           "source": f"rebuild/capture-registry/intake-20261212-chatgpt-1844-ask/run-1844-20261212.txt, the paste unchanged (sha256 {SHA})"}}
for f in d["findings"]:
    for q in re.findall(r"'([^'\"]{25,}?)'", f):
        assert q in A or q in SEAT, q
(H / (d["slug"] + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", d["slug"], len(T))
