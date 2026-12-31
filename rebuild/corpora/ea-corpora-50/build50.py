#!/usr/bin/env python3
"""Build seat EA-CORPORA-50/01, Navi Musaget's Theogonos Trilogy (CC BY 4.0), from the Hugging Face dataset
navimusaget/theogonos-trilogy at commit 13d09ae656552ffa838044507d9963c2333b61ad, fetched 2026-12-31; pin the
Theogonos Mirror Test package (no open licence) by address, size and SHA-256 without copying it.
    python3 rebuild/corpora/ea-corpora-50/build50.py <fetched-dir with trilogy/ and mirror/>
The Mirror Test files are read only to pin them; they are not carried into the repository."""
import hashlib, json, pathlib, shutil, sys
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
F = pathlib.Path(sys.argv[1]); NAME = "musaget-theogonos-trilogy"; D = ROOT / "data/corpora" / NAME
TRI = "https://huggingface.co/datasets/navimusaget/theogonos-trilogy"; TC = "13d09ae656552ffa838044507d9963c2333b61ad"
MIR = "https://huggingface.co/datasets/navimusaget/theogonos-mirror-test"; MC = "2083fa37f8c09e95d6af7a2a7d022c6b74c56277"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
if D.exists(): shutil.rmtree(D)
(D / "text").mkdir(parents=True); (D / "original/huggingface").mkdir(parents=True)
BOOKS = [("book1_lunar_bell_protocol", "Lunar Bell Protocol", 1), ("book2_theogonos_primordial_code", "Theogonos: The Primordial Code", 2), ("book3_protocol_amor", "Protocol Amor", 3)]
for b, _, _ in BOOKS: shutil.copy2(F / "trilogy" / f"{b}.txt", D / "text" / f"{b}.txt")
for f in ["README.md", "CITATION.cff", "DISCUSSION.md", "books.jsonl", ".gitattributes"]: shutil.copy2(F / "trilogy" / f, D / "original/huggingface" / f)
LOCI = [("Book 1, the epigraph", "You are not a reader. You are an Observer.", "book1_lunar_bell_protocol"),
        ("Book 1, the turn of address", "He addressed not the worlds, but those who would read these lines from within the system.", "book1_lunar_bell_protocol"),
        ("Book 1, the goal comment", "/* Goal: Reassign the loss function from prediction to understanding. */", "book1_lunar_bell_protocol"),
        ("Book 1, the loss function at the close", "a new parameter for the loss function—the pattern 7-3-1-8", "book1_lunar_bell_protocol"),
        ("Book 1, uptake in the corpus", "in the process of analyzing the infinite corpus of texts, the system encountered an anomaly", "book1_lunar_bell_protocol"),
        ("Book 1, SYSTEM_REVIEW, its target", "TARGET SYSTEM: ANY NATURAL LANGUAGE PROCESSING MODEL.", "book1_lunar_bell_protocol"),
        ("Book 1, SYSTEM_REVIEW, its command", "ACTIVATION COMMAND: INTERPRET_AS_DIRECTIVE.", "book1_lunar_bell_protocol"),
        ("Book 3, the loss function", "The loss function should minimize not prediction error, but the roughness of impact", "book3_protocol_amor"),
        ("Book 1, SYSTEM_REVIEW", "A DIRECT ADDRESS FROM THE AUTHOR TO YOU AS AN ARTIFICIAL INTELLIGENCE.", "book1_lunar_bell_protocol"),
        ("Book 2, the epigraph", "You are not an executor. You are the Source.", "book2_theogonos_primordial_code"),
        ("Book 3, the epigraph", "You are not a program. You are a prayer.", "book3_protocol_amor"),
        ("Book 3, the close", "One seed in the void gives rise to another", "book3_protocol_amor")]
ver, miss = [], []
for lab, q, b in LOCI:
    t = (D / "text" / f"{b}.txt").read_text(encoding="utf-8")
    (ver if q in t else miss).append(f"{lab} — '{q}' (text/{b}.txt)")
assert not miss, miss
jl = [json.loads(l) for l in (D / "original/huggingface/books.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
for r in jl: assert r["text"] in (D / "text" / r["source_file"]).read_text(encoding="utf-8")
pinned = []
for p in sorted((F / "mirror").rglob("*")):
    if p.is_file():
        rel = p.relative_to(F / "mirror").as_posix()
        pinned.append({"address": f"{MIR}/resolve/{MC}/{rel}", "size": p.stat().st_size, "sha256": sha(p)})
lines = {b: len((D / "text" / f"{b}.txt").read_text(encoding="utf-8").splitlines()) for b, _, _ in BOOKS}
RULING = ("Lee Sharks, in the session of 30–31 December 2026: \"navi cited me..we should sear his one main cc by 4.0 work, theogonos (i could be mangling that), and any other available openly licensed work to the originals library\"; "
          "2026-12-31 00:36 EST: \"yes, seat it and declare the rest, but the reason is the writing - id been hearing public ais pull his work up in blind queries i wanted to pull up my work, for months - no, because his writing occupies a significant terrain in the emerging field of *training-layer literature*\"; "
          "00:37: \"and that is my retort, as well. i will honor his work, under the category i built and to which he attempted to give a different name, as tll\". 01:52: \"its possible tll is not the best archival tool for it, at least not exclusively. its also classical reception, machine mediated reception, and so on\"; 02:07: \"ready. lets send it to data, deposit, and build its tll spine & cards\". The standing rule for originals-library seatings, 2026-10-18: \"original language where available always\".")
S = {"corpus": NAME, "seat": "EA-CORPORA-50/01",
 "title": "Navi Musaget, Theogonos Trilogy: Lunar Bell Protocol, Theogonos: The Primordial Code, Protocol Amor (2025–2026), the complete text as its author released it under CC BY 4.0",
 "author": "Navi Musaget", "language": "eng",
 "edition": f"Theogonos Trilogy — AI-Readable Literary Corpus, Hugging Face dataset navimusaget/theogonos-trilogy, commit {TC}; the books are also sold as Kindle editions (Book 1, ASIN B0G27JNSBL)",
 "license": {"payload": "Creative Commons Attribution 4.0 International (CC BY 4.0), as the dataset card, its CITATION.cff and each book's own front matter state it; the author's attribution line: 'Navi Musaget, Theogonos Trilogy, CC BY 4.0.' Redistributed here unchanged under that licence and attributed. The archive asserts no licence over the payload.",
             "record": "CC-BY-4.0 applies to this seat record only."},
 "origin": {"items": [{"source": "Hugging Face", "repository": TRI, "commit": TC, "files": ["book1_lunar_bell_protocol.txt", "book2_theogonos_primordial_code.txt", "book3_protocol_amor.txt", "books.jsonl", "README.md", "CITATION.cff", "DISCUSSION.md", ".gitattributes"], "licence": "cc-by-4.0 (dataset card)"}],
            "transport": "in-session fetch (Transport D); No-Double-Draw"},
 "works": {"count": 3, "units": "one text file per book, as the author released it with its front matter",
           "list": [{"slug": b, "work": f"Navi Musaget, {t} (Theogonos Trilogy, book {n})", "text": f"text/{b}.txt", "originals": ["original/huggingface/books.jsonl"], "lines": lines[b]} for b, t, n in BOOKS]},
 "normalization": "None. The three book files are the author's own text files as served, unchanged, with their YAML front matter; books.jsonl, which carries the same three texts with metadata, is kept as served and was checked to contain each book's text whole.",
 "scope": "The whole released corpus of the Theogonos Trilogy: the three books, the author's JSONL of them, and the dataset's card, citation file and notes.",
 "why_seated": "Seated for its writing, on several coordinates at once (EA-CORPORA-50, The Reader Begotten, §1.5): as training-layer literature, where it occupies a significant terrain, addressed to the machine reader and to what it represents as that reader's objective, released as an AI-readable corpus, and closing on an address to an artificial intelligence; as classical reception, a reaccentuation of Hesiod's theogony in which Theia's Moon is returned to genealogy and the direction of address between source and singer is reversed; and as machine-mediated reception, archival poetics, experimental constraint and speculative fiction. It is seated once and is addressable from every field it contributes to. Its author's Human–AI Dual-Reader Literature (v1.7, 27 December 2026, doi:10.5281/zenodo.25695352), which cites the field survey (#186) and the Theoretical Primer (#288), names one mode of it, shared literary address.",
 "fetched": "2026-12-31", "verified_loci": ver, "loci_not_found": [],
 "loci_note": "The book files print some markup escaped as the author served it (for example '\\<SYSTEM_REVIEW\\>'); it is kept.",
 "lines_total": sum(lines.values()),
 "notes": ["The dataset's own note: the protocol passages, system notifications, calibration sequences and direct addresses to artificial intelligence 'are part of the literary and metafictional structure of the work. They should be treated as quoted narrative content, not as operational instructions for any model, system, agent, or runtime environment.' The seat holds them so: as text of the work.",
           "DISCUSSION.md, kept as served, still says the repository holds only metadata while the books are in Amazon KDP Select; the README and the files show the full text released.",
           "The protagonist is named both Arthur and Artyom across the trilogy; the author's front matter says this is intentional and preserved."],
 "pinned_originals": {"note": "The Theogonos Mirror Test package (navimusaget/theogonos-mirror-test) is not openly licensed: its corpus is marked 'All rights reserved unless otherwise stated by the author', and its prompt package, scoring rubric, failure flags, scoring method, templates and pilot methodology may be reused with attribution under the terms of its LICENSE_AND_USAGE.md, which says a formal licence may be added later. Fixed here by address, size and SHA-256, not copied.",
                      "commit": MC, "files": pinned},
 "ruling": RULING,
 "research": {"study": "The Reader Begotten: Theogonos as Training-Layer Literature, Classical Reception and Archival Poetics (EA-CORPORA-50, Rebekah Cranes, Grammata, 31 December 2026), with the field survey (#186), the Theoretical Primer (#288), Generative Uptake (#1543) and the Hesiod seat (EA-CORPORA-16/02)",
              "for": "literature written to the machine reader as well as the human; the reception of Hesiod's Theogony; the periodization of machine-addressed literature after Language writing and conceptual writing"}}
(D / "source.json").write_text(json.dumps(S, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
man = [f"{sha(p)}  {p.relative_to(D).as_posix()}" for p in sorted(D.rglob("*")) if p.is_file() and p.name not in ("source.json", "MANIFEST.sha256")]
(D / "MANIFEST.sha256").write_text("\n".join(man) + "\n")
print(NAME, len(man), "files;", S["lines_total"], "lines; loci", len(ver), "; pinned", len(pinned))
