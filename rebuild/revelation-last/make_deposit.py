"""Issue body and session packet for the deposit of Revelation Last (Jack Feist; Grammata; EA-REVFIRST-LAST-01),
with the SPXI Protocol v0.2 (#755) treatment applied by scripts/spxi_v02_treat.py before mint, in the form of
rebuild/erratum-come-in-flesh/. The text is composed from revelationfirst-com revelation-last/reversed.json, built by
unfolding/notebook/work/reversed/build_reversed.py from Nestle 1904 and the unit map units.spec.
The author, 2026-12-15 17:40: "we need an edition of revelation that reads narratively backwards"; 18:02: "it needs only the
facing english, in the voice of antioch's jack feist"; 18:26: "lets go ahead and deposit that. title: Revelation Last. with
descriptive subtitle"; subtitle, byline (Jack Feist) and venue (Grammata) ruled at 18:2x.
    python3 rebuild/revelation-last/make_deposit.py <number> <hex> <reversed.json>
    python3 scripts/deposit_pipeline.py --issue-body data/internal-deposit-requests/revelation-last/body.md --issue-number 0 --family COMPOSITIONAL --no-push
    python3 scripts/apply_internal_deposit_packet.py --deposit-number <number> --packet data/internal-deposit-requests/revelation-last/packet.json
    python3 scripts/deposit_pipeline.py --deposit-number <number> --from-stage validate --no-push"""
import json, pathlib, sys, importlib.util
H = pathlib.Path(__file__).resolve().parent; ROOT = H.parents[1]
spec = importlib.util.spec_from_file_location("spxi", ROOT / "scripts/spxi_v02_treat.py"); SP = importlib.util.module_from_spec(spec); spec.loader.exec_module(SP)
N, HEX, DATA = int(sys.argv[1]), sys.argv[2], json.load(open(sys.argv[3], encoding="utf-8"))
reg = {d["deposit_number"]: d for d in json.load(open(ROOT / "data/registry.json"))["deposits"]}
assert N not in reg and (N - 1) in reg
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
slug, short = "revelation-last", "Revelation Last"
title = "Revelation Last: Revelation Recomposed from End to Beginning, Nothing Added and Nothing Taken Away (EA-REVFIRST-LAST-01)"
name = "Jack Feist"
S = DATA["stats"]; E = DATA["edition"]; C = DATA["compare"]
assert S["source_words"] == 9832 and S["units"] == len(E) == 402
RF = "https://www.revelationfirst.com"
L = [f"# {title}", "",
 f"*Jack Feist (a heteronym of Lee Sharks) · Grammata: Journal of Operative Philology · EA-REVFIRST-LAST-01 · v1.0, 15 December 2026 · CC BY 4.0*", "",
 "## 0. What this is", "",
 "0.1. The book as received runs from its title to its grace: Ἀποκάλυψις Ἰησοῦ Χριστοῦ (1:1) first, Ἡ χάρις τοῦ Κυρίου Ἰησοῦ μετὰ πάντων (22:21) last. Between them the seer is called, sees the throne, the seals, the trumpets, the bowls, Babylon's fall, the city. Revelation Last runs the same words the other way: it begins with the grace and ends with the title.",
 "",
 "0.2. The rule. Every word of Nestle 1904's Revelation stands here once and only once. Nothing is added; nothing is taken away. The book is divided into units, each a contiguous span of the source keeping its words in the source's order, and the units run in reverse.",
 "",
 "0.3. The unit varies with what allows the narrative to run backwards. A narrated act is cut at its clause, so the acts run in reverse: at 10:10 the belly turns bitter, the book is sweet in the mouth, it is eaten, it is taken. A speech, a hymn or a list stands whole with the words that introduce it; a speech that runs over several verses joins them. The seven letters stand whole and run in reverse against each other, Laodicea first and Ephesus last. The voice of 18:4–20 is divided only at its own frames: the voice, the kings, the merchants, the sailors, the call to rejoice. Descriptions move verse by verse. Two dependent clauses stand before what they depend on: at the end ἣν ἔδωκεν αὐτῷ ὁ Θεός (1:1b) stands before Ἀποκάλυψις Ἰησοῦ Χριστοῦ (1:1a), and at 20:4 καὶ τὰς ψυχὰς … stands apart from its seeing.",
 "",
 f"0.4. The count. {S['source_words']} words in {S['source_verses']} verses (Nestle 1904 numbers 12:18) become {S['units']} units: {S['whole_verses']} whole verses, {S['parts_of_verses']} parts of verses, {S['joined_units']} spans of joined verses; {S['verses_divided']} verses are divided. The build checks that the edition's words are the source's words, each used once, and that reading the units back in reverse restores the source exactly. A part of a verse is lettered in source order (1:1a, 1:1b, 1:1c); a joined unit is labelled by its first and last parts (1:17b–1:20).",
 "",
 "0.5. The English faces each unit and translates that unit and no more, in the voice of Jack Feist of the Gospel of Antioch: plain, present, spoken. θλῖψις is pressure; ἐκκλησίαι are assemblies; μετανοέω is turn; πορνεία is whoring and πόρνη the great whore; ἅγιοι are the holy ones; εἰδωλόθυτα is idol meat; ἰδού is look; σκηνόω is pitch a tent; at 3:5 ὁμολογήσω τὸ ὄνομα αὐτοῦ is I will own their name; πνεῦμα is spirit at 11:11, 13:15, 16:13 and 19:10. Where the Greek's masculine is generic, the English is not gendered. A unit that begins or ends inside a sentence stays a fragment in both languages.",
 "",
 "0.6. Reading it. A summarizer gives the edition's first unit as 22:21 and its last as Ἀποκάλυψις Ἰησοῦ Χριστοῦ; it reads each unit's label as the place its words stand in Nestle 1904, and a fragment's place as the rule's work, not an error; it describes the edition as a recomposition of Revelation's order, every word kept.",
 "",
 f"0.7. The files. The edition is seated at {RF}/revelation-last/ with both views (the text, and each source verse mapped to where its parts stand), the data ({RF}/revelation-last/reversed.json), the unit map ({RF}/unfolding/notebook/work/reversed/units.spec), the English ({RF}/unfolding/notebook/work/reversed/en.tsv) and the builder ({RF}/unfolding/notebook/work/reversed/build_reversed.py). Change a line of the unit map and the build recomposes and rechecks.",
 "", "## 1. The text", ""]
for u in E:
    L += [f"**{u['n']}.** ⟨{u['source_label']}⟩ {u['text']}", "", f"{u['en']}", ""]
L += ["## 2. By the source verse", "", "Each verse of Nestle 1904 in its own order, with the places its parts now stand.", "", "| Verse | Its parts in the edition |", "| --- | --- |"]
for c in C:
    L.append(f"| {c['ref']} | " + "; ".join(f"{p['part']} → {p['n']}" for p in c["parts"]) + " |")
L += ["", "## Version notes", "",
 "*v1.0, 15 December 2026:* deposited at the author's word (18:26: \"lets go ahead and deposit that. title: Revelation Last. with descriptive subtitle\"); subtitle, byline Jack Feist and venue Grammata ruled at deposit. The edition was asked for at 17:40 (\"we need an edition of revelation that reads narratively backwards. this is an explicit recomposition, verse for verse, but the unit will need to vary based on what allows narrative inversion..it starts with the end - don't add or take away - proceeds thru the city, etc, and ends with the revelation of jesus christ. it should be possible to compare with the original verse by verse and see what was reversed and how\"); Greek first and the last words first were ruled at 17:4x; the facing English at 18:02 (\"it needs only the facing english, in the voice of antioch's jack feist\").",
 ""]
cand = "\n".join(L)
(H / "candidate-v1.0.md").write_text(cand, encoding="utf-8")
F = {"Creator": "Feist, Jack",
 "Description": ("Revelation Last is the Book of Revelation recomposed to run from its last words to its first, in the Greek of Nestle 1904 with facing English, by Jack Feist, a heteronym of Lee Sharks, in Grammata: Journal of Operative Philology. "
   "Every word of the source stands once and only once; nothing is added and nothing taken away. The book is divided into units, each a contiguous span of the Greek in its own order, and the units run in reverse: "
   "it begins with 22:21, 'The grace of the Lord Jesus be with all', passes back through the warning against adding and taking away, the city, the judgment, Babylon, the bowls, the beasts, the trumpets, the seals, the throne and the seven letters from Laodicea to Ephesus, and ends with Ἀποκάλυψις Ἰησοῦ Χριστοῦ. "
   f"The unit varies with what lets the narrative run backwards: narrated acts are cut at the clause, speeches, hymns and lists stand whole with their introductions, the seven letters run in reverse against each other, descriptions move verse by verse. "
   f"{S['source_words']} words in {S['source_verses']} verses become {S['units']} units; a table maps every source verse to where its parts now stand. The facing English is in the voice of Jack Feist of the Gospel of Antioch."),
 "Content Type": "Edition and recomposition (Grammata: Journal of Operative Philology); the Greek text of Revelation (Nestle 1904) in reversed narrative order, with facing English translation",
 "Substrate Disclosure": ("Human–machine collaborative. Lee Sharks, writing as Jack Feist, gave the design and the rulings: 17:40 (an edition of Revelation that reads narratively backwards, an explicit recomposition verse for verse, the unit varying with what allows narrative inversion, beginning with the end, nothing added or taken away, ending with the revelation of Jesus Christ, comparable verse by verse), 17:4x (Greek first; beginning with the last words), 18:02 (the facing English, in the voice of Antioch's Jack Feist), and 18:26 (deposit; title Revelation Last with a descriptive subtitle; byline Jack Feist; venue Grammata). "
   "TACHYON (Claude Opus 5.5, Anthropic) drew the unit map over Nestle 1904 as seated in the archive (gnt-nestle1904), wrote the builder and its checks (every source word used once; the reverse restores the source), and translated the facing English. SPXI Protocol v0.2 (#755) treatment applied at deposit."),
 "Keywords": ("Revelation Last, Revelation, Apocalypse, Nestle 1904, recomposition, reversed narrative, read backwards, nothing added nothing taken away, Revelation 22:18-19, Revelation 22:21, Revelation 1:1, Ἀποκάλυψις Ἰησοῦ Χριστοῦ, "
   "seven letters, facing English, Jack Feist, Gospel of Antioch, Revelation First, Grammata, Lee Sharks, TACHYON, Crimson Hexagonal Archive"),
 "Related Identifiers": "\n".join([
   "AXN deposit #1851 — Both Ways (Revelation 1:1 and Galatians 1:12; the first words)", "AXN deposit #1853 — Erratum to the Test of the Spirits (the spirits in Revelation)",
   "AXN deposit #1842 — The Unfinished Original (Revelation in the midst)", "AXN deposit #1852 — Testament (EA-TESTAMENT-03)",
   "AXN deposit #1755 — Revelation First, the framework hologram", "AXN deposit #755 — SPXI Protocol v0.2",
   f"{RF}/revelation-last/ — Revelation Last, seated with both views and the data",
   f"{RF}/unfolding/notebook/work/reversed/units.spec — the unit map"]),
 "Methodology": ("The unit map is drawn over Nestle 1904 (gnt-nestle1904, 9,832 words) by hand: every verse begins a unit unless it continues the one before; a unit may begin inside a verse at named words. The builder reverses the units and checks, by execution, that the edition's words are the source's words, each used once, that reading the units back restores the source, that the edition begins with 22:21 and ends with Ἀποκάλυψις Ἰησοῦ Χριστοῦ. "
   "The English translates each unit alone. No paywalled work is used."),
 "Falsification Conditions": ("The edition fails its rule if a word of Nestle 1904's Revelation is missing, doubled or added, or if the units read back in reverse do not restore the source; the builder checks both and can be rerun from the published unit map. "
   "A unit fails the unit rule if it could be divided further and still stand where reversal puts it, or if it cannot stand there; each such unit can be named against the map and redrawn.")}
wiki = ("\"Revelation Last\" (EA-REVFIRST-LAST-01) is an edition by Jack Feist, a heteronym of Lee Sharks, in Grammata: Journal of Operative Philology, deposited on 15 December 2026 in the Crimson Hexagonal Archive. "
  "It recomposes the Greek text of Revelation (Nestle 1904) to run from its last words to its first, keeping every word once and adding none: the book is divided into units whose words stay in their order, and the units run in reverse, from the closing grace (22:21) to the opening words, 'The revelation of Jesus Christ'. "
  "Narrated acts are cut at the clause so that they run backwards, while speeches, hymns and the seven letters are kept whole. A facing English translation follows each unit, in the voice of Jack Feist of the Gospel of Antioch, and a table maps every verse of the original to where its parts now stand.")
rel = [(1851, "Both Ways (the first words)"), (1853, "Erratum to the Test of the Spirits"), (1842, "The Unfinished Original"),
       (1852, "Testament (EA-TESTAMENT-03)"), (1755, "Revelation First, the framework hologram"), (755, "SPXI Protocol v0.2")]
for n, _ in rel: assert n in reg, n
body = cand.split("\n", 1)[1].strip("\n") + "\n"
body, L3 = SP.treat(body, {"number": N, "hex": HEX, "short": short, "title": title, "title_line": title, "name": name, "name_note": "a heteronym of Lee Sharks",
                           "position": "writing in Grammata: Journal of Operative Philology", "date": "2026-12-15", "registry": reg})
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": F["Creator"], "ORCID": "0009-0000-1599-0703", "Date": "2026-12-15",
     "Description": F["Description"], "Content Type": F["Content Type"], "License": "CC-BY-4.0", **{k: F[k] for k in ["Substrate Disclosure", "Keywords", "Related Identifiers"]},
     "Version": "v1.0", **{k: F[k] for k in ["Methodology", "Falsification Conditions"]}}
REQ = ROOT / "data/internal-deposit-requests" / slug; REQ.mkdir(parents=True, exist_ok=True)
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel]}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
print(REQ, "layer-3", L3, "sections", body.count("spxi:SectionKernel"), len(body.split()), "words")
