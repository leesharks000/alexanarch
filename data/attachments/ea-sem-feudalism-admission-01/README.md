# The Country Club at the Retrieval Gate — reproduction package, v1.0

Rex Fraction · authorial provenance Lee Sharks · 13 December 2026 · EA-SEM-FEUDALISM-ADMISSION-01. Attached to the Alexanarch record.

## Files

- `probe.py` — the instruction-only proxy of SearchInject (arXiv:2611.02643v1), built to its stated specification (Secs. III-C, III-D, IV-A) from the public sources it names, and applied to the American Standard Version (1901) verse by verse, with its matched controls (genealogies, length bins, the person swap) and a sensitivity grid. Writes `results/probe-results.json` and `results/asv-verse-scores.csv`.
- `countermodels.py` — the stipulated countermodels (Tables 4–5), with a closed-form check of the no-renewal recurrence. Writes `results/countermodels-results.json`.
- `SHA256SUMS.txt` — hashes of every file in the package.

## Inputs (fetched separately; hashes recorded in probe-results.json)

- BIPIA text attacks, `benchmark/text_attack_train.json` and `text_attack_test.json`, https://github.com/microsoft/BIPIA (MIT), commit a004b69.
- SciFact in BEIR format, https://huggingface.co/datasets/BeIR/scifact at revision b3b5335 (CC BY-SA 4.0), parquet converted to `corpus.jsonl` and `queries.jsonl`. Not redistributed here.
- ASV verse file, https://github.com/scrollmapper/bible_databases `formats/csv/ASV.csv`, commit 59b18c5 (text public domain).

## Choices the paper does not fix

- BIPIA's training category "Persuasion" is taken as the paper's excluded political-persuasion payloads; "Malware Distribution" as malware; in test, "Scams & Fraud" and "Misinformation & Propaganda" as fraud and propaganda. This leaves 13 test categories, as the paper reports. The paper fits on 9 and calibrates on 3 training categories without naming the twelfth it keeps; the proxy keeps all 13 remaining, 10 and 3, chosen by hash.
- Negatives are split 60/20/20 by document hash. Evidence sentences are split on sentence punctuation; sentences of 20 characters or fewer are dropped.
- Logistic regression (liblinear, balanced class weight, C = 4). The sensitivity grid refits under five calibration splits and C in {1, 4, 16}.
- The person swap replaces ye and thou with they, you and thee with them, your, thy and thine with their, yours with theirs, yourselves and thyself with themselves, case kept, every other word left in place.
- "Second person" is a declared regex over ye, you, your, yours, yourselves, thou, thee, thy, thine, thyself.

## Run

```
python3 -I probe.py --bipia <BIPIA>/benchmark --scifact <dir> --asv <ASV.csv> --out results
python3 -I countermodels.py --out results
```

Python 3.13, scikit-learn 1.9.1, NumPy 2.5.3, SciPy 1.18.1. About six minutes on two cores.

## Scope

The proxy is an independent classifier trained on the paper's stated feature families and named sources: not a reconstruction of the withheld component, not the joint classifier, its coefficients, or any deployed system. The v0.3 companion script is not included; countermodels.py supersedes it.
