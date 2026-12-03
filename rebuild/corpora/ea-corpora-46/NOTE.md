# EA-CORPORA-46 — the second-custody corpus

Gathered 2026-12-03 for Sparrow Wells, *The Second Custody: How the Books Came to Be Held* (working title; the history of how the books came to be held, from the Flavian household to Constantine's copies), at the author's words (EST):
- 13:13: "standalone on the second custody, altho it can be a Wells piece, too - this is about projection of a narrative, i.e. historical narrative, rather than fictiveness or speculation";
- 13:15: "lets gather up what we need for the seating - gather more rather than less, we like a comprehensive library";
- 14:04: "lets prepare everything we need for the searing, ea-corpora deposit, and tll spine and card - and include the didache if its not seated yet. wrong time period but essential. then the release and bundle taps".

The standing rule: original language where available always (2026-10-18).

Seated in `data/corpora/` (thirty-six seats, 83 works and volumes), indexed in `data/api/corpora.json` and `datasets/corpora/corpora.json`, deposited as EA-CORPORA-46, and carded on the shelf of traininglayerliterature.org (tll46.py).

## The order

1. `build_seats46.py /tmp/c46/stage data/corpora`. The stage holds `tei/<key>/<file>.xml`, fetched from raw.githubusercontent.com at the commits in `tei46.tsv`, and `ia/<id>/<file>_djvu.txt`, fetched from archive.org/download.
2. `finish46.py`.
3. `index46.py`.
4. `body46.py`.
5. The deposit:
   - `scripts/deposit_pipeline.py --issue-body data/issue-bodies/EA-CORPORA-46-issue.md --issue-number 0`;
   - `apply_internal_deposit_packet.py` with `EA-CORPORA-46-packet.json`;
   - `--from-stage validate`.
6. `seat_axns46.py <N> --apply`.
7. The citation, reference and concept passes (deposit_pipeline.py's list).
8. `regenerate_surfaces.py`.
9. `tll46.py` on the shelf checkout.
10. `seat_corpus_postflight.py`.

## Files

| File | What it is |
|---|---|
| `tei46.tsv` | The 53 TEI files staged: key, repository, commit key, path, author, work. Three are not seated (below). |
| `ia-metadata.json` | The Archive's catalogue record of every identifier staged, fetched in session. |
| `seats46.tsv` | The seat table, written from the builder's own table `S`: number, corpus, language, author, items, scope. |
| `build_seats46.py` | Builds every seat and verifies its loci (substring after NFC normalization). It holds the seat table, the licence statement of each seat and the loci. |
| `names46.py` | Seat order, spine labels and shelf titles. |
| `finish46.py`, `index46.py`, `body46.py`, `seat_axns46.py`, `tll46.py` | In the form of the 45 scripts. |

## The groups

1. **Rome and the Flavian household (46/01–02).** Dio (Boissevain III) and Suetonius.
2. **Letters from Rome, letters to Asia (03–11).** Clement, Ignatius, Polycarp, Hermas, the Didache and Barnabas, with Lightfoot, Lightfoot–Harmer and Funk.
3. **The governor and the satirist (12–14).** Pliny, Lucian (Bekker) and Marcus Aurelius.
4. **The apologists (15–19).** Justin, Tatian, Athenagoras, Theophilus and Minucius.
5. **The fragments (20).** Routh.
6. **Alexandria and the refutations (21–23).** Clement of Alexandria, Origen and Hippolytus.
7. **Africa: who may read the books (24–28).** Tertullian (CSEL, the Prescription of 1893, Oehler, Migne PL 2) and Cyprian.
8. **Constantine (29–31).** Eusebius (VC, PE, DE), Lactantius and Optatus.
9. **The Roman list (32–34).** Duchesne, Mommsen and Lipsius.
10. **The received account in its own scholarship (35–36).** Harnack and Zahn.

42 loci are verified in 27 seats. Among them:
- Hermas, Vis. 2.4.3;
- Peregr. 11, "καὶ τῶν βίβλων τὰς";
- 1 Apol. 67.3;
- De pud. 1.6;
- VC 4.36;
- Optatus 2.3;
- the Liberian catalogue: "POST ASCENSVM EIVS BEATISSIMVS PETRVS EPISCOPATVM SVSCEPIT. EX QVO TEMPORE PER SVCCESSIONEM DISPOSITVM", in the layer as OCR'd.

## Already seated, not seated again

The Perseus Dio (books 36–55) is in appian-dio-sulla-catiline (41/14). Tacitus' Histories and Annals are in tacitus (33/01). The following are cited and read with this seating:
- Eusebius HE (34/01);
- Irenaeus (34/02);
- Justin's Dialogue (34/03);
- the Muratorian fragment (34/04);
- Epiphanius (34/05);
- Josephus (01/01);
- Philo (01/07);
- Diogenes Laertius (12/01).

## Not carried

- **Lucian's Peregrinus in Harmon's Loeb V (1936, the Perseus TEI).** It was published after 1930. Bekker's Greek (1853) stands for it.
- **Routh.** Not carried:
  - reliquiaesacrae01rout and 02rout: the layer reads the Latin as Greek;
  - the duplicate copies 01, 03, 04 and 05routgoog.
- **Melito's Peri Pascha (Bonner, 1940).** Declared: its copyright is not confirmed.

## Owed

- Loci in the nine seats without them.
- The unnumbered Oehler copy (quintiseptimiif04tertgoog) identified by volume. Tom. II was identified at #1826 v1.1: quaesupersuntom00oehlgoog (reissue46_v11.py).
- The source edition of the Perseus Pliny.
- A public-domain Melito.
