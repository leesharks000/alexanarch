# EA-CORPORA-47 — the discipline and the churches

Gathered 2026-12-03 as the intermediary record for the audit of the Journal for the Study of the New Testament, at the author's words (EST):
- "lets build the intermediary and other contemporary disciplinary and scholarly record contextually for jsnt ... we'll need to build a ea-corpora for it. i wonder if this should have non-academic ecclesiastical materials with it? im curious how the disciplinary formation maps to sectarian development";
- "dont neglect the right hegelians";
- "this is a large gathering. lets begin collecting it";
- 17:31: "also lets build the seating, ea-corpora deposit, and tll spine and card".

The standing rule: original language where available always (2026-10-18).

Seated in `data/corpora/`: thirty-two seats; 660 works, volumes and issues; 5,090,837 lines. They are indexed in `data/api/corpora.json` and `datasets/corpora/corpora.json`, deposited as EA-CORPORA-47, and carded on the shelf of traininglayerliterature.org (tll47.py).

## The order

1. `build_seats47.py /tmp/c47/stage47 data/corpora`. The stage holds `ia/<id>/<file>_djvu.txt`, fetched from archive.org/download.
2. `finish47.py`.
3. `index47.py`.
4. `body47.py`.
5. The deposit:
   - `scripts/deposit_pipeline.py --issue-body data/issue-bodies/EA-CORPORA-47-issue.md --issue-number 0`;
   - `apply_internal_deposit_packet.py` with `EA-CORPORA-47-packet.json`;
   - `--from-stage validate`.
6. `seat_axns47.py <N> --apply`.
7. The citation, reference and concept passes.
8. `regenerate_surfaces.py`.
9. `tll47.py` on the shelf checkout.
10. `seat_corpus_postflight.py`.

## Files

| File | What it is |
|---|---|
| `ia-metadata.json` | The Archive's catalogue record of every identifier staged (1,041), carried or not, fetched in session. Each record's file list is trimmed to the files staged. |
| `seats47.tsv` | The seat table. |
| `build_seats47.py` | Builds every seat and verifies its loci. It holds the seat table, each seat's licence statement and the loci. |
| `names47.py` | Seat order, spine labels and shelf titles. |
| `finish47.py`, `index47.py`, `body47.py`, `seat_axns47.py`, `tll47.py` | In the form of the 46 scripts. |
| `GATHERING-v0.1.md` | The gathering note sent to the author before seating. |
| `crossref_pull.py` | The Crossref pull for NTS, JBL, NovT and ZNW. The pulls themselves are held with the JSNT census. |

## The Fraktur test

A layer fails when it reads *bie*, *unb*, *ber*, *bas* for *die*, *und*, *der*, *das*, or carries a dense run of stray symbols (©, ^, $, £).
- Copies that failed were replaced by readable ones, most often the Bavarian State Library's: Bauer's *Synoptiker*, Daub's *Judas*, Fichte's *Zeitschrift*, Bousset 1906, Baur's *Kritische Untersuchungen*, Hegel's *Religionsphilosophie* (vol. 1 carried in the 1832 first edition) and Daub's *Vorlesungen* (vol. 2).
- Göschel's *Hegel und seine Zeit* (1832) has no readable copy. It is not carried.
- Bauer's *Zeitschrift für spekulative Theologie* (1836) has only a failing copy. It is carried and flagged in its seat (47/10).

## Already seated, not seated again

The critics of the Apocalypse in EA-CORPORA-34/10: Vischer 1886, Gunkel 1895, Bousset 1896 and 1913, and Charles 1920, all the same Archive copies. Bousset's 1906 edition is new and carried (47/18).

## Not carried

These are declared in the deposit body, each with its reason:
- JBL 1922–30 and the Church of God Evangel 1923–30: their editors are not established as more than seventy years dead.
- Stunt (1965), which is in copyright.
- Root (1912), whose author's death date is not established.
- *The Finished Mystery*.
- Six Pentecostal titles whose authors' dates are not established, or who died after 1956.
- Schweitzer (died 1965).
- The founding Pentecostal papers, which are not on the Archive: they are on pentecostalarchives.org, which this workspace cannot reach (403).
