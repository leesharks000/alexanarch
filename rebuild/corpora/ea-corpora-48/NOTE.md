# EA-CORPORA-48 — the assembly and the stage

Gathered 2026-12-16, during the drafting of The Circuit (Sparrow Wells), at the author's words (EST):
- 13:39: "yes, altho lets do a broader sweep on performance and ritual research and primaries available for seating, and scan for primary weve neglected to seat but made use of since the last ea-corpora";
- 14:04: "yes lets gather those up w a broader jewish lit seating, i dont believe we have the mishnah yet", answering whether to seat them as EA-CORPORA-48 and build the deposit under Rebekah Cranes, in Alexanarch.

The standing rule: original language where available always (2026-10-18). The two research seats of 2026-12-01 are numbered here (48/35, 48/36) at the word of 2026-12-02: "lets make a note to bundle them with the next ea corpora deposit, whatever it is".

Seated in `data/corpora/`: thirty-six seats (thirty-four new, two numbered), indexed in `data/api/corpora.json` and `datasets/corpora/corpora.json`, deposited as EA-CORPORA-48, and carded on the shelf of traininglayerliterature.org (tll48.py).

## The order

1. `build_seats48.py <stage> <seats>`. The stage holds `sefaria/raw/<key>/{index.json,text.json}` (fetched by the harvester from the Sefaria API, one named version per title, the picks in `sefaria-picks.json`), `ia/<id>/<file>_djvu.txt` (archive.org/download) and `tei/tlg0034.tlg001.perseus-grc2.xml` (PerseusDL/canonical-greekLit at a0ba24d3). Loci are read from `loci48.json`.
2. `finish48.py`.
3. `index48.py`.
4. `body48.py`.
5. The deposit: `scripts/deposit_pipeline.py --issue-body data/issue-bodies/EA-CORPORA-48-issue.md --issue-number 0`; `apply_internal_deposit_packet.py` with `EA-CORPORA-48-packet.json`; `--from-stage validate`.
6. `seat_axns48.py <N> --apply`.
7. The citation, reference and concept passes.
8. `regenerate_surfaces.py`.
9. `tll48.py` on the shelf checkout.
10. `seat_corpus_postflight.py`.

## Files

| File | What it is |
|---|---|
| `sefaria-picks.json` | The 394 Sefaria titles picked, each with the version chosen, the licence Sefaria states and the version's source. |
| `ia-metadata.json` | The Archive's catalogue record of every identifier carried. |
| `loci48.json` | The loci each seat verifies. |
| `build_seats48.py` | Builds every new seat (Sefaria, Archive, Perseus) and verifies its loci. |
| `names48.py`, `finish48.py`, `index48.py`, `body48.py`, `seat_axns48.py`, `tll48.py` | In the form of the 47 scripts. |

## Choices recorded

- Sefaria versions: public domain first, then CC BY, CC BY-SA, CC BY-NC; never copyright. The Mishnah in both the Vilna text and the Kaufmann manuscript; the Bavli in the Wikisource text, not the William Davidson (NC). Where Sefaria states a licence as unknown (Sifra, Venice 1545; Bereshit Rabbati; Midrash Mishlei; Targum Sheni; Heikhalot Rabbati; Megillat Antiochus), the edition named is recorded and the seat says so.
- Archive copies: Wilke 1838 in the copy whose layer passes the Fraktur test; Greek Enoch in the copy whose layer reads Greek; Funk's vol. I in the copy whose layer reads Greek; the Odes in Harris 1909 (English) and Harris–Mingana 1916 vol. I (Syriac in the images, the layer noise); the Ascension, Horner and Christus patiens flagged where the original language does not read in the layer.
- The Sahidica New Testament is under its own licence (Coptic SCRIPTORIUM's README), not CC BY: Horner is seated instead.
