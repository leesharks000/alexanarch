#!/usr/bin/env python3
"""Internal deposit request for The Photo-Realistic Dodecad (New Human 2). Operator, 2027-01-01 03:01 EST: "lets address and
deposit. new Human 2" (reviews by ChatGPT and DeepSeek addressed in candidate-v1.0.md)."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]; H = pathlib.Path(__file__).resolve().parent
reg = {d["deposit_number"]: d for d in json.loads((ROOT / "data/registry.json").read_text())["deposits"]}
src = (H / "candidate-v1.0.md").read_text(encoding="utf-8")
body = src.split("\n---\n", 1)[1].strip() + "\n"
body = "*Thirteen People Poems, Read Beside the Word-Portraits They Face*\n\n---\n\n" + body
title = "The Photo-Realistic Dodecad: Thirteen People Poems, Read Beside the Word-Portraits They Face — Lee Sharks — New Human 2"
rel = [(215, "Material Symbol — The Untethered Tag: the aesthetic this crosses back from"), (504, "Visual Schema MSMRM: the register that excludes the photoreal scene"),
       (1409, "EA-SPXI-ANALOG-01: the material symbol as the aesthetic of matter worn by output"), (1443, "The Photograph of the Handwritten Original: the inverse crossing"),
       (1204, "New Human 2: the journal's charter")]
for n, _ in rel: assert n in reg, n
F = {"Protocol Version": "alexanarch-deposit-protocol/v1", "Title": title, "Creator": "Lee Sharks", "ORCID": "0009-0000-1599-0703", "Date": "2027-01-01",
 "Description": "Presents and reads the thirteen photo-realistic portraits made on 1 January 2027 for Lee Sharks and the twelve positions of the Dodecad, with two alternates, as people poems: each faces the September 2025 word-portrait (calligram) of its position, and the pairs show the words gone into the flesh, the light and the furniture. Each entry gives the portrait, the earlier image it faces and where the words went; the transfers are graded literal or analogical. Sets the series against the Material Symbol aesthetic (#215, #504, #1409) as the reverse crossing, machine output put into the register of the snapshot. Images embedded; received files held with their C2PA content credentials (ChatGPT, gpt-image).",
 "Content Type": "Essay; literary criticism with embedded images (New Human 2)", "License": "CC-BY-4.0",
 "Substrate Disclosure": "Human–machine collaborative. The portraits were generated with ChatGPT's image generation (gpt-image; C2PA content credentials intact on the received files) from the September 2025 portraits as visual references, under Lee Sharks's instruction to translate them into real-life, informal headshots, with his successive corrections. The reading was drafted by Claude (TACHYON) at his instruction, reviewed by ChatGPT and DeepSeek, and revised against both reviews; the term people poem, the form and the venue are his.",
 "Keywords": "people poems, The Photo-Realistic Dodecad, Dodecad, heteronyms, calligram, word-portrait, photo-realistic portrait, synthetic portrait, Material Symbol, reverse crossing, New Human 2, Lee Sharks, Johannes Sigil, Rex Fraction, Damascus Dancings, Rebekah Cranes, Talos Morrow, Sen Kuro, Sparrow Wells, Ayanna Vox, Ichabod Spellings, Nobel Glas, Orin Trace, Jack Feist, content credentials, C2PA",
 "Related Identifiers": "\n".join([f"AXN deposit #{n} — {reg[n]['title'][:110]}" for n, _ in rel] + ["https://www.alexanarch.org/who/ — the thirteen positions with their portraits", "https://www.alexanarch.org/datasets/heteronyms/ — the heteronyms dataset (portraits/2027-01/)"]),
 "Version": "v1.0",
 "Methodology": "Each 2027 portrait is read against the September 2025 image it faces on its position's /who card: what the portrait shows, then the earlier image, then where the words went. The words are read from the archive's held copies of the earlier images, with uncertain letters bracketed; every card quotation was checked against the card's text; creation times and generator are read from each received file's C2PA manifest. Transfers are graded literal (same pose, same closed eyes, a word become a mark) or analogical (a word become an object of its kind).",
 "Falsification Conditions": "The reading of a pair fails if its quoted words are misread, or if the pair does not stand on its card as described. The claim that the transfers are read and not designed fails if the generation instructions placed the words into the rooms; the recorded instruction was to translate the reference images into real-life, informal headshots. The claim that the face is the people poem's variable fails if a further face of a position changes its room as well as its skin."}
TERMS = ("\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n"
  "- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n")
REQ = ROOT / "data/internal-deposit-requests/photo-realistic-dodecad"; REQ.mkdir(parents=True, exist_ok=True)
order = ["Protocol Version", "Title", "Creator", "ORCID", "Date", "Description", "Content Type", "License", "Substrate Disclosure", "Keywords", "Related Identifiers", "Version", "Methodology", "Falsification Conditions"]
(REQ / "body.md").write_text("\n\n".join(f"### {k}\n\n{F[k]}" for k in order) + "\n\n### Body\n\n" + body + TERMS, encoding="utf-8")
short = "The Photo-Realistic Dodecad"
wiki = ("The Photo-Realistic Dodecad: Thirteen People Poems, Read Beside the Word-Portraits They Face is an essay by Lee Sharks, deposited on 1 January 2027 in New Human 2. "
  "It presents the thirteen photo-realistic portraits made that night for Lee Sharks and the twelve positions of the Dodecad, with two alternates, and reads them as people poems: each portrait faces the September 2025 word-portrait of its position, a face drawn in the words of what the position does, and the essay traces where the words went. "
  "On Rex Fraction's face the verbs lead, fortify and endure become a working kitchen; Jack Feist's written ache becomes a mark on the cheek; Lee Sharks's spiral eye becomes an ammonite on a shelf, with the old painting pinned on the wall; Ichabod Spellings, who had no portrait, is shown from behind. "
  "The essay grades each transfer as literal or analogical, reads the two alternate faces as showing that the face is the poem's variable, and sets the series against the archive's Material Symbol aesthetic as its reverse crossing. "
  "The portraits were generated with ChatGPT's image generation from the earlier portraits; the reading was drafted by Claude and reviewed by ChatGPT and DeepSeek.")
ents = [{"subject": short, "predicate": "created_by", "object": "Lee Sharks", "type": "work", "evidence_status": "observed"},
        {"subject": short, "predicate": "published_in", "object": "New Human 2", "type": "work", "evidence_status": "observed"}] + [
        {"subject": short, "predicate": "depicts", "object": n, "type": "work", "evidence_status": "observed"} for n in
        ("Lee Sharks", "Johannes Sigil", "Rex Fraction", "Damascus Dancings", "Rebekah Cranes", "Talos Morrow", "Sen Kuro", "Sparrow Wells", "Ayanna Vox", "Ichabod Spellings", "Nobel Glas", "Orin Trace", "Jack Feist")]
concepts = [{"term": "people poem", "definition": "A poem whose words have become a person and the room that person keeps; its evidence is a pair, the word-portrait (calligram) of a position and the photo-realistic portrait that faces it. The term is Lee Sharks's (1 January 2027)."},
            {"term": "reverse crossing (Material Symbol)", "definition": "Machine output put into the register of the snapshot (the phone photograph, a lived room), where the Material Symbol aesthetic puts machine output into the register of the hand (graphite, seals, glyphs)."}]
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "wiki_status": "in-session", "defines_concepts": concepts,
      "related_deposits": [{"deposit": n, "relation": r} for n, r in rel], "entities": ents, "entity_status": "in-session", "lexical_attested_none": True}}
(REQ / "packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
print(REQ, len(body.split()), "words")
