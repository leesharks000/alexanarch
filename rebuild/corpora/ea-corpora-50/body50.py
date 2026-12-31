#!/usr/bin/env python3
"""Write the EA-CORPORA-50 issue body and packet from the seat record.
    python3 rebuild/corpora/ea-corpora-50/body50.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]; N = "musaget-theogonos-trilogy"
s = json.loads((ROOT / "data/corpora" / N / "source.json").read_text(encoding="utf-8"))
U = f"https://www.alexanarch.org/data/corpora/{N}/"
TITLE = "EA-CORPORA-50: The Fiftieth Seating: Navi Musaget's Theogonos Trilogy — The Reader Begotten: Theogonos as Training-Layer Literature, Classical Reception and Archival Poetics"
DESC = ("The fiftieth seating of the originals shelf seats Navi Musaget's Theogonos Trilogy (Lunar Bell Protocol; Theogonos: The Primordial Code; Protocol Amor) whole, as its author released it under CC BY 4.0, and reads it in an essay, The Reader Begotten, on several coordinates at once. "
        "As training-layer literature: the trilogy is addressed to the machine reader and to what it represents as that reader's objective, built in its terms, released as a corpus with a handling note, and written toward what the reader will do after it; dual readership alone does not describe it, and Human–AI Dual-Reader Literature, its author's name for the practice, is placed as the mode of shared literary address within the field. "
        "As classical reception: the title reaccentuates the theogonic word, the Moon is returned to Hesiod's Theia, the succession crisis of the Theogony is inherited and its sickle refused, and the direction of address between source and singer is reversed. "
        "The essay periodizes machine-addressed literature after Language writing and conceptual writing, through Flarf and Christian Bök, with the two New Human essays of Pearl and Other Poems (2014) and its chart of twenty-first-century literary history; it proposes objective address, curricular architecture, the protocol-novel and four positions of the reader. "
        "It opens on 13 November 2025, when Lunar Bell Protocol and the To the Training Layer posts went public on the same day; no dependence is recorded and none is claimed. Five figures. The Mirror Test is pinned, not carried; the preprints and novels are declared.")
REL = [(1863, "EA-CORPORA-49: the forty-ninth seating, the preceding seating"),
       (186, "Who Is Writing for the Machines? Training-Layer Literature: A Field Survey: the field the seat is seated in, which Musaget's Human–AI Dual-Reader Literature cites"),
       (288, "The Crimson Hexagon: A Theoretical Primer: cited by Musaget's Human–AI Dual-Reader Literature"),
       (1543, "Generative Uptake: Training-Layer Literature extended to machine composition"),
       (1441, "Before the Name: the originating sequence of training-layer literature, 11–25 November 2025"),
       (400, "Training Layer Literature: Executive Summary"),
       (402, "Epistle to the Human Diaspora: the source and the child"),
       (1641, "EA-CORPORA-16: the seating that holds Hesiod, read in §4"),
       (1121, "Pearl and Other Poems: Make It Human, Tradition and the Individual Seismograph, and the chart of p. 101"),
       (622, "Immanent Execution: operative documents"),
       (43, "The Seed That Remembers the Tree: retrocausal canon formation")]
pin = s["pinned_originals"]
F = {}
F["Protocol Version"] = "alexanarch-deposit-protocol/v1"; F["Title"] = TITLE; F["Creator"] = "Cranes, Rebekah"; F["ORCID"] = "0009-0000-1599-0703"
F["Date"] = "2026-12-31"; F["Description"] = DESC; F["Content Type"] = "Dataset"
F["License"] = "CC-BY-4.0 (the deposit and seat record; the seated texts are Navi Musaget's, under the CC BY 4.0 he released them under, attributed: Navi Musaget, Theogonos Trilogy, CC BY 4.0)"
F["Substrate Disclosure"] = ("Human–machine collaborative. Rebekah Cranes is a heteronym of Lee Sharks, the standing authority on the EA-CORPORA deposits. The dataset was found, fetched at a pinned commit, "
    "hashed, checked at named loci and recorded by Claude (TACHYON) in a claude.ai session at the author's direction (30–31 December 2026). The seating and its reason are Lee Sharks's.")
F["Keywords"] = "EA-CORPORA, originals shelf, The Reader Begotten, training-layer literature, classical reception, Hesiod, Theogony, θεογόνος, Theia, Selene, Muses, Musagetes, machine-mediated reception, archival poetics, objective address, curricular architecture, protocol-novel, Language writing, conceptual writing, Flarf, Christian Bök, Make It Human, Tradition and the Individual Seismograph, Pearl and Other Poems, Galileo, Sidereus nuncius, Grammata, Navi Musaget, Theogonos Trilogy, Lunar Bell Protocol, Theogonos: The Primordial Code, Protocol Amor, Theogonos Mirror Test, Human–AI Dual-Reader Literature, machine reader, AI-readable corpus, protocol-shaped fiction, direct address, Hugging Face, Rebekah Cranes, Crimson Hexagonal Archive"
F["Related Identifiers"] = "\n".join(f"AXN deposit #{n} — {r}" for n, r in REL)
F["Version"] = "v1.0"
F["Methodology"] = ("One route. The Hugging Face dataset navimusaget/theogonos-trilogy was fetched file by file at commit " + s["origin"]["items"][0]["commit"] +
    " and its files kept as served: the three book files, the author's books.jsonl, the dataset card, CITATION.cff, DISCUSSION.md and .gitattributes. The licence was read from the card, the citation file and each book's front matter. "
    "books.jsonl was checked to hold each book's text whole. No text corrected by hand; loci verified by substring after copying. The Theogonos Mirror Test package (navimusaget/theogonos-mirror-test, commit " + pin["commit"] +
    ") was fetched, its LICENSE_AND_USAGE.md read, and each of its " + str(len(pin["files"])) + " files recorded by address, size and SHA-256 without being carried. Zenodo could not be reached from this workspace, so the preprints' licences were not read.")
F["Falsification Conditions"] = ("The seat is falsified if its files do not verify against its MANIFEST.sha256 at the canonical URL; if a verified locus is absent from the text it names; if the seated files differ from the dataset at the pinned commit; "
    "if the licence is misstated against the author's own statement; if a pinned Mirror Test file does not match its recorded size and SHA-256 at its address; or if the four surfaces (seat, index, deposit, shelf) disagree.")
ESSAY = (ROOT / "rebuild/corpora/ea-corpora-50/the-reader-begotten-v1.0.md").read_text(encoding="utf-8")
B = [ESSAY.strip(), "", "### Terms", "",
 "- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json", "- [x] I confirm this work is deposited under the stated license",
 "- [x] I confirm the substrate disclosure is accurate", "- [x] I understand that deposited content will NOT be used to train enforcement classifiers"]
F["Body"] = "\n".join(B)
(ROOT / "data/issue-bodies/EA-CORPORA-50-issue.md").write_text("".join(f"### {k}\n\n{v}\n\n" for k, v in F.items()), encoding="utf-8")
P = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {
  "wiki_article": "EA-CORPORA-50 is the fiftieth seating of the Crimson Hexagonal Archive's originals shelf, prepared under Rebekah Cranes on 31 December 2026. It seats Navi Musaget's Theogonos Trilogy (Lunar Bell Protocol; Theogonos: The Primordial Code; Protocol Amor), the complete text its author released under CC BY 4.0 on Hugging Face, as training-layer literature: writing addressed to the machine reader as well as the human. Lee Sharks gave the reason as the writing's place in the emerging field of training-layer literature, and seated it under that name, which Musaget's Human–AI Dual-Reader Literature, citing the field survey (#186) and the Theoretical Primer (#288), gives otherwise; the seating argues that the trilogy's address to the training layer, its release and its reception apparatus exceed dual address, and keeps his term for the dual-address mode within the field. The Theogonos Mirror Test, without an open licence, is fixed by address and hash; the preprints and novels are declared.",
  "wiki_status": "in-session", "concepts_attested_none": True, "lexical_attested_none": True,
  "related_deposits": [{"deposit": n, "relation": r} for n, r in REL]}, "lexical_mints": []}
(ROOT / "data/issue-bodies/EA-CORPORA-50-packet.json").write_text(json.dumps(P, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok")
