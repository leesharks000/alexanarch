#!/usr/bin/env python3
"""Write the EA-CORPORA-49 deposit issue body and packet from the thirty-seven seat records (the form of body48.py).
    python3 rebuild/corpora/ea-corpora-49/body49.py
-> data/issue-bodies/EA-CORPORA-49-issue.md, data/issue-bodies/EA-CORPORA-49-packet.json"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[3]; A = ROOT / "data/corpora"
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from names49 import SEATS
lic = lambda l: l["payload"] if isinstance(l, dict) else str(l)

HEAD = {1: "The Greek theory of music", 11: "Latin and medieval", 17: "The founding of musicology", 26: "Recording", 29: "The first sound archives and recorded song", 36: "The aesthetics of the moving form"}


def section(i, corpus, label):
    s = json.loads((A / corpus / "source.json").read_text(encoding="utf-8"))
    o = [f"### Seat 49/{i:02d}: {label}", "", s.get("scope") or s["title"], "", f"- Author: {s.get('author', '')}", f"- Edition: {s.get('edition', '')}",
         f"- Language: {s['language']}", f"- Licence: {lic(s['license'])}",
         f"- Works, titles or volumes: {s['works']['count']}; lines: {s['lines_total']:,}"]
    if s.get("text_layer_flag"):
        o += [f"- Text layer: {s['text_layer_flag']}"]
    if s.get("seat_before"):
        o += [f"- Held before this seating as: {s['seat_before']}"]
    o += [f"- Verified locus: {v}" for v in s["verified_loci"]] + [f"- Locus not found: {v}" for v in s.get("loci_not_found") or []]
    if not s["verified_loci"]:
        o += ["- Loci: none read in this seat yet."]
    o += [f"- Files: [the seat](https://www.alexanarch.org/data/corpora/{corpus}/) ([source.json](https://www.alexanarch.org/data/corpora/{corpus}/source.json), "
          f"[MANIFEST.sha256](https://www.alexanarch.org/data/corpora/{corpus}/MANIFEST.sha256)). Shelf: "
          f"[traininglayerliterature.org/originals/{corpus}/](https://traininglayerliterature.org/originals/{corpus}/)", ""]
    return o, s


TITLE = ("EA-CORPORA-49: The Forty-Ninth Seating: The Sound Seating — the Greek and Latin Theory of Music, the Founding of Musicology, the Invention "
         "of Recording and the First Sound Archives, for the Listening Room (thirty-seven seats)")
DESC = ("The forty-ninth seating of the originals shelf, thirty-seven seats, in the language each was written in, gathered for the write-up of Alice "
        "Thornburgh's Listening Room (A Life in Sound). The Greek theory of music: Aristoxenus, Nicomachus, Ptolemy's Harmonics with Porphyry's commentary "
        "and Bryennius (Wallis, 1699), the Sectio canonis, Aristides Quintilianus, Philodemus, the Plutarchan On Music, and Jan's Musici scriptores Graeci "
        "with the surviving notated melodies. The Latin and medieval: Boethius, Martianus Capella, Isidore, Guido's Micrologus, Gerbert and Coussemaker. "
        "The founding of musicology: Rousseau's Dictionnaire, Burney, Forkel, Helmholtz, Gevaert, Westphal, Stumpf, the first Vierteljahrsschrift für "
        "Musikwissenschaft with Adler's programme, Hanslick and Busoni. The invention of recording and what it was said to be for: Edison's family record, "
        "Du Moncel, Guyau's memory as a phonograph. The first field recordings and sound archives: Fewkes, Fletcher, Abraham and Hornbostel at the Berlin "
        "Phonogramm-Archiv, the Vienna Phonogramm-Archiv, Densmore. What is not seated is declared with its reason.")
KW = ("EA-CORPORA, originals shelf, A Life in Sound, Listening Room, Living Architecture Lab, musicology, Musikwissenschaft, harmonics, Aristoxenus, Nicomachus, "
      "Ptolemy, Harmonica, Porphyry, Sectio canonis, Aristides Quintilianus, Philodemus, De musica, Seikilos, Delphic hymns, Boethius, Martianus Capella, Isidore, "
      "Guido of Arezzo, Micrologus, Gerbert, Coussemaker, Franco of Cologne, Rousseau, Burney, Forkel, Helmholtz, Tonempfindungen, Gevaert, Westphal, Stumpf, "
      "Tonpsychologie, Guido Adler, Hanslick, tönend bewegte Formen, Busoni, phonograph, Edison, family record, Du Moncel, Guyau, memory, Fewkes, Passamaquoddy, Zuni, "
      "Alice C. Fletcher, Omaha, Hornbostel, Phonogramm-Archiv, Berlin, Vienna, Densmore, Chippewa, Teton Sioux, sound archive, aural archive, Rebekah Cranes, "
      "Crimson Hexagonal Archive")
DECLARED = [
    ("Düring, Die Harmonielehre des Klaudios Ptolemaios (Göteborg, 1930)", "public domain in the United States since 1 January 2026, but the only Archive copy was uploaded under a Z-Library file name: held for the author's ruling. Ptolemy's Harmonica is seated whole in Wallis (1699)"),
    ("Düring's Porphyry commentary on the Harmonica (Göteborg, 1932)", "in copyright in the United States until 1 January 2028: declared. Porphyry is seated in Wallis (1699)"),
    ("Augustine, De musica", "no Migne PL 32 or Maurist volume carrying it was located on the Archive in session. Owed"),
    ("Rilke, \"Ur-Geräusch\" (1919)", "Wikisource holds only a LibriVox recording; no text found. Owed"),
    ("Charles Cros's sealed letter (1877) and Scott de Martinville's phonautograph papers (1857)", "on Gallica, which this workspace cannot reach; Du Moncel (1878), seated, recounts both. Owed"),
    ("Abraham and Hornbostel, \"Über die Bedeutung des Phonographen für vergleichende Musikwissenschaft\" (1904), and Hornbostel and Sachs, \"Systematik der Musikinstrumente\" (1914)", "the Zeitschrift für Ethnologie volumes were not found on the Archive in session. Owed"),
    ("Exner's founding report of the Vienna Phonogramm-Archiv (1900)", "not found in session; report IX (1906) is seated. Owed"),
    ("The modern literature of sound studies and the archive (among it Sterne, The Audible Past, 2003; Kittler, Grammophon Film Typewriter, 1986; Brady, A Spiral Way, 1999; Adorno's writings on the record after 1930)", "in copyright or behind paywalls: declared, not pursued"),
]
ALREADY = ["Plato (the Republic, the Laws, the Timaeus), Aristotle (Politics VIII, the Problemata), Athenaeus (book XIV), Benjamin (the Kunstwerk essay) and the Zeitschrift für Sozialforschung are on the shelf already and are read with this seating."]
RELATED = [(1855, "EA-CORPORA-48: the forty-eighth seating, the preceding seating"),
           (296, "Computational Audial Criticism: the reading method the Listening Room's proposed sound layer adapts"),
           (1360, "Definitely Not a Squid: the Living Architecture Lab's first deposit, its record surviving without the audio"),
           (1862, "The Future Reader: reading as historical embodiment, the frame A Life in Sound shares")]
body = ["### Protocol Version", "", "alexanarch-deposit-protocol/v1", "", "### Title", "", TITLE, "",
        "### Creator", "", "Cranes, Rebekah", "", "### ORCID", "", "0009-0000-1599-0703", "", "### Date", "", "2026-12-19", "",
        "### Description", "", DESC, "", "### Content Type", "", "Dataset", "", "### License", "",
        "CC-BY-4.0 (the deposit and seat records; the seated texts are under the terms each seat record states: public domain, CC BY-SA for the First1KGreek TEI, or Project Gutenberg's licence)", "",
        "### Substrate Disclosure", "",
        "Human–machine collaborative. Rebekah Cranes is a heteronym of Lee Sharks, the standing authority on the EA-CORPORA deposits. The "
        "texts were searched for, fetched, tested for legibility, hashed, checked at named loci and recorded by Claude (TACHYON) in a claude.ai "
        "session (01NyzQpk) at the author's direction (2026-12-19). The gathering and its scope (musicology ancient and modern, aural archives, "
        "for the Listening Room write-up) are Lee Sharks's; the editions and copies within each seat were chosen in session and are named in each seat record.", "",
        "### Keywords", "", KW, "",
        "### Related Identifiers", ""] + [f"AXN deposit #{n} — {r}" for n, r in RELATED] + ["",
        "### Version", "", "v1.0", "",
        "### Methodology", "",
        "Three routes, each recorded in the seat. First1KGreek: the TEI of the Greek harmonicists at a pinned commit, reduced to text with the edition's "
        "section numbers. The Internet Archive: searched by author, title and series; each item's catalogue record kept (ia-metadata.json); the Archive's "
        "own text layer (_djvu.txt) kept as served and copied to text/; where several copies exist the one with the readable layer is carried, and a "
        "layer whose original language reads poorly is carried with a flag in its seat. Project Gutenberg: the plain text for Hanslick and Busoni, kept "
        "with Gutenberg's licence, where the scans' Fraktur layers do not read. No text corrected by hand; loci verified by substring after Unicode NFC "
        "normalization. Public-domain status checked against first publication (before 1931) and, where established, the author's or editor's death; "
        "works of the United States government noted as such. Items already seated are not seated again.", "",
        "### Falsification Conditions", "",
        "A seat is falsified if its files do not verify against its MANIFEST.sha256 at the canonical URL; if a verified locus is absent from "
        "the text it names; if a title, volume or copy is misattributed, misdated or assigned to the wrong edition; if a licence is misstated "
        "against its source's own statement; if a text seated as public domain is not; or if the four surfaces (seat, index, deposit, shelf) disagree.", "",
        "### Body", "",
        "# EA-CORPORA-49 — The Forty-Ninth Seating: The Sound Seating", "",
        "The author set the gathering on 19 December 2026, preparing the write-up of Alice Thornburgh's Listening Room: at 13:28 EST, \"in preparation "
        "for the listening room write up lets assemble a big ea-corpora seating of musicology ancient and modern, aural archives, and so on - review a "
        "life in sound draft and assemble whatever is available to seat\"; and at 14:09, \"yes, lets deposit the ea corpora and make sure it gets its "
        "spined in the tll library\".", "",
        "The write-up's frame (A Life in Sound, v0.3) asks its historical section to compare sustained self-recording across a life, personal sound "
        "archives and how they were found and kept, improvisational practice and its records, machine-addressable archives, and archives ordered by "
        "the life rather than the release. This seating gathers the primaries for those lines that can be held in the commons, in the language each "
        "was written in.", "",
        "It begins with the theory of music as the Greeks wrote it, the harmonicists and the Pythagorean canon, with the few notated melodies that "
        "survive; carries it through the Latin and medieval tradition to Guido and the measured music of Franco; and reaches the founding of "
        "musicology as a discipline, from Rousseau's dictionary and the first general histories to Helmholtz's physiology of tone, Stumpf's psychology "
        "of tone and Adler's programme of 1885. Then the turn the write-up turns on: the invention of recording and what it was said to be for. Edison "
        "in 1878 lists the family record, \"the sayings, the voices, and the last words of the dying\"; Guyau in 1880 makes the brain a phonograph. "
        "The first field recordings follow within a dozen years (Fewkes, 1890), and with them the first sound archives (Vienna, 1899; Berlin, 1900) and "
        "the transcription of recorded song (Fletcher; Abraham and Hornbostel; Densmore).", "",
        "The Archive's texts are uncorrected OCR, findable without being reading texts, and flagged where the original language reads poorly in the layer.", ""]
tot_l = tot_v = 0
for i, (c, label, _) in enumerate(SEATS, 1):
    if i in HEAD:
        body += [f"## {HEAD[i]}", ""]
    o, s = section(i, c, label); body += o; tot_l += s["lines_total"]; tot_v += s["works"]["count"]
body += ["## Already seated, read with this seating", ""] + [f"- {x}" for x in ALREADY] + ["", "## Declared, not seated", ""] + \
        [f"- {a}: {b}." for a, b in DECLARED] + ["",
         "## How the seats were made", "",
         "By the scripts in rebuild/corpora/ea-corpora-49/: build_seats49.py makes every seat from the First1KGreek TEI, the Archive text layers "
         "(ia-metadata.json) and the Gutenberg texts, and verifies its loci; finish49.py records the seating and re-verifies the manifests; index49.py "
         "enters the seats in the two corpora indexes; body49.py writes this body; seat_axns49.py gives the seats their identifiers after the deposit; "
         "tll49.py puts the cards and spines on the shelf. NOTE.md records the gathering.", "",
         f"In all: thirty-seven seats, {tot_v} titles, works and volumes, {tot_l:,} lines of text.", "",
         "### Terms", "", "- [x] I read the deposit protocol at https://alexanarch.org/api/deposit-protocol.json",
         "- [x] I confirm this work is deposited under the stated license", "- [x] I confirm the substrate disclosure is accurate",
         "- [x] I understand that deposited content will NOT be used to train enforcement classifiers", ""]
(ROOT / "data/issue-bodies/EA-CORPORA-49-issue.md").write_text("\n".join(body), encoding="utf-8")
WIKI = ("EA-CORPORA-49 is the forty-ninth seating of the Crimson Hexagonal Archive's originals shelf, prepared under Rebekah Cranes, the standing authority "
        "on the EA-CORPORA deposits, on 19 December 2026, for the write-up of Alice Thornburgh's Listening Room. It seats thirty-seven corpora in their original "
        "languages: the Greek theory of music (Aristoxenus, Nicomachus, Ptolemy's Harmonics with Porphyry's commentary, the Sectio canonis, Aristides Quintilianus, "
        "Philodemus, the Plutarchan On Music, Jan's Musici scriptores Graeci and its volume of the surviving melodies); the Latin and medieval tradition (Boethius, "
        "Martianus Capella, Isidore, Guido's Micrologus, Gerbert, Coussemaker); the founding of musicology (Rousseau, Burney, Forkel, Helmholtz, Gevaert, Westphal, "
        "Stumpf, the first Vierteljahrsschrift für Musikwissenschaft with Guido Adler's programme, Hanslick, Busoni); and the invention of recording and the first sound "
        "archives (Edison's \"The Phonograph and Its Future\", Du Moncel, Guyau's \"La mémoire et le phonographe\", Fewkes's first field recordings, Alice C. Fletcher, "
        "Abraham and Hornbostel at the Berlin Phonogramm-Archiv, the Vienna Phonogramm-Archiv, Frances Densmore). What could not be seated is declared with its reason.")
packet = {"schema": "alexanarch-internal-session-packet/v1", "registry_patch": {
    "wiki_article": WIKI, "wiki_status": "in-session",
    "concepts_attested_none": True, "lexical_attested_none": True,
    "related_deposits": [{"deposit": n, "relation": r} for n, r in RELATED]}, "lexical_mints": []}
(ROOT / "data/issue-bodies/EA-CORPORA-49-packet.json").write_text(json.dumps(packet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("body", len(body), "lines;", sum(len(x) for x in body), "chars;", tot_v, "works and volumes;", tot_l, "lines of text")
