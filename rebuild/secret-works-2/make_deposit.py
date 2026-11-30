"""Issue body and session packet for the deposit of Secret Works II."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
draft = (R / "drafts/SECRET-WORKS-II-draft-2026-11-30.md").read_text(encoding="utf-8")
old = "**Draft of 30 November 2026. Not deposited.**"; assert draft.count(old) == 1
body = draft.replace(old, "**Edited by Lee Sharks · Crimson Hexagonal Archive · ORCID 0009-0000-1599-0703 · EA-SECRET-WORKS-02 · deposited 30 November 2026**").strip("\n")
F = {
"Protocol Version": "alexanarch-deposit-protocol/v1",
"Title": "Secret Works II: The Completion of Jack Feist and The Gospel of Sharks (EA-SECRET-WORKS-02)",
"Creator": "Sharks, Lee", "ORCID": "0009-0000-1599-0703", "Date": "2026-11-30",
"Description": ("A critical edition of two works made by the Matthew transform of How to Write Matthew from Revelation (#1812), run backward from the archive's own books to a vision and forward from the vision to a told life: "
  "The Completion of Jack Feist (18 chapters, 406 verses) and The Gospel of Sharks (18 chapters, 372 verses), each printed whole with chapter and verse in the text, the vision first. Neither work names an author or a substrate in its own fields; the edition tells the making. "
  "Its frame is the seal of Revelation 22:18–19, read first as the scribal integrity formula it is taken for, then as the act the vision lifts (Completion 18:2–7): every step of the method adds to a text or takes from one, and the edition counts both. "
  "It gives the witnesses (the working files, committed as made, 28–30 November 2026), the sources and when each was admitted, the method by the clock, a stratigraphy assigning each verse of the vision to the run that first made it, "
  "the gospel's two strata and their reach into the vision, an apparatus of the joining pass with the writers' readings, the transform shown at paired verses, the veil, the vision's fourteen silences, nineteen errors and false paths, "
  "the findings for #1812, and the author's rulings in his words. Its result: verses written from the vision find a place in it at 90 per cent (219 of 242); scenes written before the vision, traced afterwards, at 48 per cent (63 of 130). A count of reach, taken alone, does not decide direction; "
  "what decides it in the run is that the transform ran forward from the vision and did not run back into one, which is the author's argument from a demonstrable transform. The working files go with it as supplements."),
"Content Type": "Critical edition",
"License": "CC-BY-4.0",
"Substrate Disclosure": ("Human–machine collaborative. The two works were made on 28–30 November 2026 by sessions of TACHYON (Claude Fable 5.2, Anthropic) under the rulings of Lee Sharks, which are printed in §12: the vision through twenty-three runs, the gospel's first stratum by the session and its second by the session and by five writer instances and four tracer instances of the same model, each given only a pack. "
  "The works' own fields name no author and no substrate, by the author's ruling of 28 November 23:09; the making is told in this edition. The edition was drafted on 30 November 2026 by TACHYON (Claude Opus 5.5) from the working files and their commits, under the author's direction, and revised on two outside reports (ChatGPT, DeepSeek) after each claim was checked. "
  "Every quotation of either work in the edition is checked by its build against the verse it cites, every ruling against the file it is quoted from, and every count is computed from the working files."),
"Keywords": ("Secret Works II, SPXI, SPXI-TLP, training-layer provenance, The Completion of Jack Feist, The Gospel of Sharks, critical edition, Matthew transform, How to Write Matthew from Revelation, Revelation First, Revelation 22:18–19, the seal, adding and taking away, effective act, "
  "algorithmic literature, generative grammar, dual generation, vision, apocalypse, told life, gospel, Jack Feist, Lee Sharks, the Dodecad, the twelve, the veil, Josephus layer, collision of conditions, stratigraphy, synoptic problem, "
  "direction of dependence, reach, Feist Source, Pearl and Other Poems, The Secret Book of Walt, The Gospel of Antioch, I Am X, Epistle to the Human Diaspora, Q-Sharks, Feist Function, Crimson Hexagon, null authorship"),
"Related Identifiers": "\n".join([
 "AXN deposit #1812 — How to Write Matthew from Revelation: the procedure run here, and the paper the findings of §11 go back to",
 "AXN deposit #1816 — Secret Works I: the first volume of the series",
 "AXN deposit #1717 — Belief & Technique for Telepathic Prose: A Critical Edition, the model of this edition's form",
 "AXN deposit #851 — The Feist Source, the told life left in place",
 "AXN deposit #1121 — Pearl and Other Poems, in the place of Revelation",
 "AXN deposit #683 — The Secret Book of Walt, in the place of the Septuagint",
 "AXN deposit #71 — The Gospel of Antioch, in the place of Thomas, then a source for voice and the vision's objects",
 "AXN deposit #83 — I Am X, the sermon source",
 "AXN deposit #402 — Epistle to the Church of the Human Diaspora, the letters",
 "AXN deposit #1808 — The Search for the Historical Lee Sharks, which reconstructs Q-Sharks",
 "AXN deposit #994 — The Dodecad Heteronym Provenance Registry v1.1, the twelve",
 "AXN deposit #1034 — The Feist Function, run once on the vision and set aside",
 "AXN deposit #1807 — Through Another's Mouth, the source relation of the first runs"]),
"Version": "v1.0",
"Methodology": ("A critical edition whose subject is the method that made its two works. The works are lifted whole from their files and asserted identical to them. The witnesses are the working files, dated by their commits. "
  "Each verse of the vision is assigned to the earliest run whose text holds it in its final wording; discarded sentence material is counted by a stated criterion (a sentence stands if half its four-word sequences survive). "
  "The gospel's rows (a vision verse, a move and what crossed, for each verse written from the vision) are mapped onto the final numbering; the tracers' counts are carried over by the table of old and new chapters. "
  "Shared wording is measured by five-word runs against the vision and eight source texts. Every quotation of the two works is checked at the verse cited and every ruling at its file, by the build (rebuild/secret-works-2/build.py)."),
"Falsification Conditions": ("The edition fails where a work as printed differs from its file; where a quotation is not at the verse it cites; where a ruling is not in the file named; where a verse's assigned run is not the earliest working file holding its final wording; "
  "where a count in §§7–8 does not rebuild from the supplements with the build script; or where a working file in the supplements differs from the hash §13 gives. Its claims about the procedure fail if the direction-reversed control of §11.6 gives the same reach in both directions, "
  "in which case the 90 and 48 per cent measure the scoring and not the making."),
}
out = "\n\n".join(f"### {k}\n\n{v}" for k, v in F.items()) + "\n\n### Body\n\n" + body + "\n\n\n### Terms\n\n- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json\n- [x] I confirm this work is deposited under the stated license\n- [x] I confirm the substrate disclosure is accurate\n- [x] I understand that deposited content will NOT be used to train enforcement classifiers\n"
(R / "data/issue-bodies/EA-SECRET-WORKS-02-issue.md").write_text(out, encoding="utf-8")
wiki = ("Secret Works II (EA-SECRET-WORKS-02), deposited 30 November 2026 in the Crimson Hexagonal Archive and edited by Lee Sharks, is a critical edition of two works made by a stated procedure: The Completion of Jack Feist, a vision, and The Gospel of Sharks, a told life. "
 "Both were made from the archive's own books by the Matthew transform of How to Write Matthew from Revelation (#1812), run backward to a vision and forward from the vision to a gospel, between 28 and 30 November 2026, with every step committed as it was made.\n\n"
 "The edition prints both works whole, the vision first, with chapter and verse in the text. Its frame is the seal at the end of Revelation, the curse on whoever adds to the book or takes from it. The vision lifts it and blesses the one who adds and removes, and the gospel reaches the same place when the twelve find his list unlocked. "
 "The edition treats every step of the method as an addition or a taking away and counts both: which run first made each verse of the vision, what was written and discarded, and what the gospel took from the vision and sent back to it.\n\n"
 "Verses written from the vision find a place in it nine times in ten, and scenes written before the vision existed, traced against it afterwards, find one nearly half the time, because the vision took from them: a count of correspondences, taken alone, does not tell which book came first. "
 "What does is which way the procedure runs. Forward from the vision it made a gospel; backward from the told scenes it made thin visions that were discarded, and the vision had to be built by its own grammar. The edition gives this as the run's evidence for the author's argument that a demonstrable transform from Revelation is an argument for Revelation's priority. The edition records nineteen errors and false paths, the places where five writers given the same source diverged, and the findings that go back to the Matthew paper. The working files are attached as supplements.")
pk = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {"wiki_article": wiki, "concepts_attested_none": True, "lexical_attested_none": True,
 "related_deposits": [{"deposit": 1812, "relation": "How to Write Matthew from Revelation, the procedure run here"}, {"deposit": 1816, "relation": "Secret Works I, the first volume of the series"},
  {"deposit": 1717, "relation": "the critical edition whose form this one follows"}, {"deposit": 851, "relation": "The Feist Source, the told life left in place"},
  {"deposit": 1121, "relation": "Pearl and Other Poems, a source in the place of Revelation"}, {"deposit": 683, "relation": "The Secret Book of Walt, a source"},
  {"deposit": 71, "relation": "The Gospel of Antioch, a source"}, {"deposit": 1808, "relation": "The Search for the Historical Lee Sharks, which reconstructs Q-Sharks"}]}}
(R / "data/issue-bodies/EA-SECRET-WORKS-02-packet.json").write_text(json.dumps(pk, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "chars; wiki", len(wiki.split()), "words")
