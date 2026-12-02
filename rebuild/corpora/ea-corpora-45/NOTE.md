# EA-CORPORA-45 — the epistolary reception and commentary corpus

Assembled at the operator's words of 2026-12-02: at 10:09 EST, "i think we probably need to gather and seat an epistolary reception & commentary ea-corpora", and at 10:12, "lets begin". Research occasion: *Erasing the Reader: How to Write Paul from Revelation* (revelationfirst.com, `unfolding/notebook/work/paul/PAUL-WORKING.md`, P23). The first question is Gal 1:12.

It is assembled, not seated and not deposited. The seat folders are built into a staging folder. They go to `data/corpora/` when the operator says seat. After that come the index, the EA-CORPORA-45 deposit and the shelf (scripts/seat_corpus_postflight.py).

## The first draw: six seats

The draw is done in this order:
1. Fetch the Internet Archive text layers, one folder per identifier: `https://archive.org/download/<id>/<id>_djvu.txt`.
2. Run `build_seats45.py <stage> <seats-dir>`.

| Seat | Corpus | Identifier(s) |
|---|---|---|
| 45/01 | chrysostom-pauline-migne-pg61 | patrologiae_cursus_completus_gr_vol_061 |
| 45/02 | theodoret-pauline-migne-pg82 | patrologiae_cursus_completus_gr_vol_082 |
| 45/03 | jerome-commentarii-migne-pl26 | sanctieusebiihie07jero (PL 26, the 1865 printing) |
| 45/04 | victorinus-pauline-migne-pl8 | patrologiae_cursus_completus_lat_vol_008 |
| 45/05 | ambrosiaster-pauline-migne-pl17 | patrologiae_cursus_completus_lat_vol_017 |
| 45/06 | theodore-mopsuestia-pauline-swete-1880 | theodoriepiscopi0001hbsw, theodoriepiscopi0002hbsw |

The builder verified every locus it was given: Gal 1:12, lemma and comment, in each seat.

## Found and not yet seated

**Cramer, *Catenae Graecorum Patrum in Novum Testamentum* (Oxford, 1838–1844).**
- Vol. VI (Galatians to Thessalonians) has no Greek in any of the Archive's text layers checked (catenaegraecorum06cramuoft, catenaegraecorum0006cram).
- Its Greek is owed from the Archive's page images, by tesseract with tessdata_best grc, as 38/01's Fraktur was made.
- Vol. V (catengrcorumpat01cramgoog) has Greek in its text layer. At 1 Cor 15:3 it carries a fragment headed for Cyril that quotes Gal 1:12.
- Vol. IV (Romans) is catengrcorumpat02cramgoog.

**Field's Chrysostom (*Interpretatio omnium epistolarum Paulinarum*, Oxford, 1849–1862).** The Archive's text layers have no Greek. PG 61 stands for it here.

**Searched for and not found** on the Archive under the identifiers tried:
- Oecumenius (PG 118) and Theophylact (PG 124);
- Augustine's *Expositio* (PL 35);
- Pelagius in Souter's edition.

**Not public domain, declared and not pursued:**
- the CSEL editions of Victorinus (83), Ambrosiaster (81) and Augustine (84);
- Locher's Teubner Victorinus (1972);
- Betz, Martyn and Longenecker on Galatians.

**Already seated, and read with this draw:**
- Erasmus, *Annotationes* 1535 (34/09);
- the September Testament 1522 (34/08).

**Still to draw:**
- Luther, Galatians 1535 (WA 40.I);
- Calvin (CO 50);
- Bengel, *Gnomon*;
- Ellicott, Lightfoot, Burton (ICC), Meyer, Zahn and Lietzmann;
- Aquinas *Super Galatas*;
- and the same readers on the other letters, as the notebook opens them.
