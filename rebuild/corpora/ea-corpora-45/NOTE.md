# EA-CORPORA-45 — the epistolary reception and commentary corpus

Assembled at the operator's words of 2026-12-02 (EST):
- 10:09: "i think we probably need to gather and seat an epistolary reception & commentary ea-corpora";
- 10:12: "lets begin";
- 10:36: "lets look for more commentaries, and on the other epistles as well - this should be a solid sweep, and contemporary and 19th cent material too where available".

Research occasion: *Erasing the Reader: How to Write Paul from Revelation* (revelationfirst.com, `unfolding/notebook/work/paul/PAUL-WORKING.md`, P23–P24).

The corpus is assembled, not seated and not deposited. It holds sixty-one seats and 111 volumes. The seat folders are built into a staging folder. They go to `data/corpora/` when the operator says seat. After that come the index, the EA-CORPORA-45 deposit and the shelf (scripts/seat_corpus_postflight.py).

## Files

| File | What it is |
|---|---|
| `seats45.tsv` | The seat table: number, corpus, language, author, Archive identifiers, scope |
| `ia-metadata.json` | The Archive's catalogue record of every identifier, fetched in session (title, date, creator, volume, and the name of its `_djvu.txt`) |
| `build_seats45.py <stage> <seats-dir>` | Builds every seat from the text layers. The stage holds `<id>/<id>_djvu.txt`, fetched from `https://archive.org/download/<id>/<djvu name>`. The builder verifies the loci it carries: Gal 1:12 in twenty seats |

## Coverage

The corpus covers the Pauline and catholic letters across seven periods:
- **The Greek fathers and Byzantines:** Chrysostom, Theodoret, Oecumenius, Theophylact, and Cramer's catenae.
- **The Latin fathers:** Victorinus, Ambrosiaster, Jerome, Pelagius, Augustine, and Theodore in Latin.
- **The Latin middle ages:** Bede, Sedulius, Hrabanus, the Glossa ordinaria, Haymo, Lanfranc, Bruno, Hervaeus and Lombard.
- **The Reformation and after:** Luther (WA 2, 40.1–2), Calvin, Beza 1588, Estius, Grotius, a Lapide and Bengel.
- **The German nineteenth century:**
  - on Galatians: Winer, Rückert, Usteri, Schott, Meyer 1841, Windischmann, Bisping, Reithmayr, Zöckler, Lipsius and Sieffert;
  - on the other letters: Tholuck (Romans), Huther (Peter and Jude) and B. Weiss (John's letters).
- **The English and French nineteenth century:**
  - on the Pauline letters: Ellicott, Lightfoot, Eadie, Jowett and Alford;
  - on Hebrews and the catholic letters: Westcott, Mayor and Hort;
  - on Romans: Godet;
  - on Galatians: Perowne and Findlay.
- **To 1930:** Ramsay, Beet, Zahn, Bacon, Köhler, Burton (ICC) and the ICC on the other letters.

## Not seated

**Translations, where the original is seated or owed:**
- Meyer in English (criticalexeget09meye);
- Olshausen, Delitzsch and Lünemann in English;
- Luther and Calvin in English.

**No Greek in the Archive's text layer:**
- Cramer vol. VI (catenaegraecorum06cramuoft, catenaegraecorum0006cram), seated as it is;
- Field's Chrysostom;
- the Greek inside the English commentaries (Lightfoot, Eadie, Burton).

The Greek is owed by OCR from the page images (tesseract, tessdata_best grc), as 38/01's Fraktur was made.

**Searched for and not found** under the identifiers tried:
- John of Damascus on Paul (PG 95);
- Theophylact on Hebrews (PG 125);
- Calvini Opera 49–52 (the Tholuck Latin edition stands for them);
- Aquinas *Super epistolas* (Parma/Vivès volumes not identified);
- Hilgenfeld, Holsten, Wieseler and Hofmann on Galatians;
- Lietzmann's Handbuch.

**Not public domain, declared and not pursued:**
- the contemporary commentaries (after 1930);
- the CSEL editions of Victorinus (83), Ambrosiaster (81) and Augustine (84);
- Locher's Victorinus (1972);
- Staab's *Pauluskommentare* (1933);
- Betz, Martyn and Longenecker.

The one open contemporary item the search found is a Greek reader on Galatians under CC BY-NC-SA. It is not a commentary.

**Already seated elsewhere and read with this corpus:**
- Erasmus, *Annotationes* 1535 (34/09);
- the September Testament 1522 (34/08).
