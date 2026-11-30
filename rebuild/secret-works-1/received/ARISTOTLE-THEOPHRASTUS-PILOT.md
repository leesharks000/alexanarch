# Aristotle and Theophrastus: initial stylometric comparison

2026-09-06 · exploratory pilot prepared for Lee Sharks · computation and report by ChatGPT

**The most stable result is work-specific: Historia plantarum's closest core Aristotelian neighbour is Historia animalium in all nine feature/length settings. De causis plantarum occupies a different neighbourhood.** This describes the distribution of textual forms; it does not identify the number of historical makers.

## Orientation and what this run changes

I reviewed the relevant measurement and correction sections of the latest clearly named copies retrieved: **EA-AUTHORSHIP-MEASURES-01 (6).md** (uploaded 30 August), **EA-NOTEBOOK-01 (9).md** (31 August), and **MANY-AND-ONE-v2.13.docx** (1 September), particularly its §§7–9. This was a methods-oriented reading, not a claim to have independently verified every historical statement or recomputed every earlier result. No separate file titled “Many and One notebook” was found; the authorship notebook is cited by the Many and One materials.

The operative precedents are M28 (subject-conditioned variation), M33/M36–37 (do not assume the target positions are independent controls), M48 and notebook rounds 35–40 (lexical relation-type battery failed), and rounds 18–22 (do not turn restriction by object/genre into disproof of an operation on that variable). The later Many and One text also withdraws the claim that lexical features are simply matter rather than form. This pilot does not reuse that claim.

Consequently: no master–student/heteronymy classifier, no synthetic null, no inherited “same-author band,” and no reuse of the failed lexical-complementarity battery. Broad and subject-restricted comparisons are both preserved. The prior reports' numerical bands are not portable into these newly fixed feature spaces. These measurements extend characterization to Theophrastus; they are not an exact replication of M1–M48.

## Corpus and extraction

Pinned source repositories:

- [First1KGreek, 7881c563436f52fb3550e6daa6df94be1b83b0e3](https://github.com/OpenGreekAndLatin/First1KGreek/tree/7881c563436f52fb3550e6daa6df94be1b83b0e3). This is the same First1K commit prefix cited in the earlier materials.
- [Perseus canonical-greekLit, 341e309c821d5eca8c976bebca77c28b10bad58f](https://github.com/PerseusDL/canonical-greekLit/tree/341e309c821d5eca8c976bebca77c28b10bad58f).

| Selected corpus | Greek tokens | Units eligible at 3,000 tokens |
|---|---:|---:|
| Aristotle, conventional core sampling selection | 776,049 | 23 |
| Theophrastus, ten continuous works | 184,888 | 10 |
| Plato, comparative corpus with Letters excluded | 530,384 | 31 |

The Aristotle count includes 29 selected XML units in all; six are too short at 3,000 tokens. The Analytics XML contains both Analytics despite a misleading header naming only the Prior Analytics, and is treated as one combined unit. “Core” is a disclosed bibliographic sampling choice, not an authenticity conclusion. Additional Aristotelian works are scored separately in `supplement_distances.csv`. Plato is a third comparative corpus, not an independent known-author calibration.

The ten Theophrastan works are HP, CP, De sensibus, De lapidibus, De igne, Metaphysica, De odoribus, De ventis, Weather Signs, and Characters. The latter two remain visibly distinct genre/attribution-sensitive material. HP and CP supply 141,383 tokens, 76.5% of this selected Theophrastan text, but do not get 76.5% of the weight in the summaries.

Two Odours identifiers and two Weather Signs identifiers are alternative editions, not four independent works. `tlg010x09`, the collected fragments/testimonia, is excluded from the main analysis. Short medical opuscula are listed separately. The Weather Signs XML also carries the misleading header “Enquiry into Plants”; its body identifies the actual work. These are problems in the source inventory, not demonstrated defects in the earlier archived computations, whose extraction scripts were not recovered here.

Greek body text is extracted from TEI; headings, speaker labels, notes and apparatus alternatives are removed, retaining selected lemma/reading. Greek tokens are lowercased, stripped of diacritics, and final sigma normalized. Main-text quotations remain. XML hashes, titles, editorial metadata, removed-note counts, tokens, inclusion decisions and exact source URLs are in `results/manifest.csv`. This is not manuscript-level collation.

## Measures

Fifty fixed surface forms, published in `function_words.csv`, cover common conjunctions, particles and prepositions. Three views:

1. **Unigrams:** frequencies of the selected forms.
2. **Sequence pairs:** successive selected forms after intervening non-list words are removed, with no pair crossing a paragraph boundary.
3. **Adjacent pairs:** pairs only when both selected forms are actually adjacent Greek tokens, again within paragraphs.

All distances are cosine distances: smaller means more similar in that feature view. Absolute distances should not be compared between columns. Surface normalization conflates homographs, notably η/ἡ/ἤ; this is not a grammatically disambiguated particle inventory. Unlisted elisions are not expanded. Paragraph boundaries inherit editorial choices.

Each eligible work contributes at most ten evenly spaced, non-overlapping complete blocks. The main block length is 3,000 tokens; 2,000 and 5,000 are sensitivity settings. A work-pair score averages all distances between its sampled blocks. Summary scores then give each work-pair equal weight. No random-token sampling, overlapping-block inflation, p-values or independence claims about the nine settings. Short works sometimes provide only one block and have no internal dispersion estimate. Available candidate works change with the length threshold.

## Results

### 1. The stable pairing is descriptive botany with descriptive zoology

HP → HA is the first-ranked **core Aristotelian** neighbour at every length in all three feature views. The pair was named in the protocol before measurement. It also remains nearer than any scored supplementary Aristotelian work at the main 3,000-token setting.

| 3,000-token work-pair comparison | Unigrams | Sequence pairs | Adjacent pairs |
|---|---:|---:|---:|
| HP – HA | 0.03635 | 0.13111 | 0.27550 |
| HP – CP | 0.05859 | 0.16446 | 0.26219 |

Thus HP is closer to HA than to CP in the first two primary views. **That ordering reverses in literal adjacent pairs at 3,000 tokens.** Across all nine settings HP–HA is smaller than HP–CP in eight, with that one exception. The nine correlated variants are sensitivity evidence, not nine independent confirmations.

### 2. CP does not simply follow HP across the name boundary

At 3,000 tokens, CP's nearest core Aristotle work is **De sensu et sensibilibus in all three views**. Its exact nearest neighbour changes at other lengths, including De motu animalium, De somno et vigilia and De anima in some settings. Unlike HP–HA, this is not an invariant specific pairing.

| 3,000-token comparison | Unigrams | Sequence pairs |
|---|---:|---:|
| CP – De sensu | 0.02697 | 0.14214 |
| CP – De partibus animalium | 0.03957 | 0.16463 |
| CP – De generatione animalium | 0.04823 | 0.18963 |
| CP – HA | 0.05643 | 0.19225 |

The prespecified expectation of a straightforward CP–GA/PA counterpart is therefore not the nearest-neighbour result. A reasonable reading to investigate is a descriptive/explanatory register distinction that cuts across the declared names, rather than a simple plants/animals vocabulary resemblance. That is an interpretation of these measurements, not an identified cause.

A directly inspectable feature difference supports that follow-up: whole-work γάρ rates per 10,000 tokens are HP **135.4**, CP **214.8**, HA **107.1**, GA **202.8**; δέ rates are HP **572.3**, CP **299.6**, HA **421.6**, GA **280.2**. CP and GA move toward more γάρ and less δέ relative to their descriptive counterparts. These are illustrative post-measurement features, not independently tested diagnostics. Full rates are supplied, not only these examples.

### 3. The broad boundary is feature-dependent

| Mean cross-work distance, 3,000-token blocks | Unigrams | Sequence pairs | Adjacent pairs |
|---|---:|---:|---:|
| Aristotle internally | 0.07914 | 0.27892 | 0.42714 |
| Theophrastus internally | 0.05431 | 0.18938 | 0.39999 |
| Aristotle – Theophrastus | 0.09522 | 0.27226 | 0.46727 |

For sequence pairs, crossing the names is slightly less distant on average than crossing works within Aristotle. For unigrams and adjacent pairs, crossing the names is more distant. This difference in ordering persists at all three block sizes. It would be false to compress the result into “the boundary disappears.” Theophrastus's selected works are more internally compact than the broad Aristotle selection in the two primary views.

The descriptive biology restriction also reduces the gap: Aristotle–Theophrastus falls from **0.09522 to 0.06215** for unigrams, and **0.27226 to 0.20570** for sequence pairs. The biological subset contains six eligible Aristotle units and only two Theophrastus works. It is not an independent author test or a complete control for genre.

As an explicitly post-primary composition sensitivity, removing Characters and Weather Signs gives Aristotle–Theophrastus **0.08034 / 0.24381 / 0.41334** in the three views. The broad summary is therefore sensitive to which kinds of Theophrastan writing are included; that sensitivity is itself part of the characterization.

Both the primary Aristotle–Plato distances (0.11533 / 0.37711) and Theophrastus–Plato distances (0.10175 / 0.33830) exceed Aristotle–Theophrastus (0.09522 / 0.27226). This situates the targets in this sample without treating any boundary as a certified maker boundary.

## Limits and next useful move

The specific HP–HA affinity is the result to take back to reading. The evidence favours a work-sensitive comparison over “Theophrastus as one bag of words.” It does not decide shared hand, common training, adaptation, editorial history, or a constructed configuration.

The short metaphysical text is only 3,360 tokens and cannot support a 5,000-token comparison. Do not promote its nearest-neighbour rank into an authorship finding. Nor do two botanical books represent the entire lost Theophrastan corpus. Core-selection choices, retained quotations, modern editions, surface homographs, elisions and paragraph segmentation remain limitations.

Same-work alternate-edition whole-text sequence distances range from roughly 0.00125 to 0.00791 for the seven eligible probes. These are limited extraction/editorial checks, not a general exclusion of edition effects, and their whole-work units differ from the block scores above. Neither HP nor CP received a same-work alternate-edition probe in this pilot.

The next useful analysis would localize the HP–HA affinity by books and passages and compare the actual connective constructions: accumulation, contrast, exception, explanation. That would ask what the resemblance consists in, while retaining passages that differ. The failed M48 relation-type battery need not be rebuilt.

## Reproduction and correction record

The package includes the protocol fixed before distances, analysis script, source XML, pinned source trees, CSVs, plot script and a correction log. Run `python3 run_pilot.py` with NumPy, SciPy and lxml, then `python3 make_pilot_figure.py` with Matplotlib. Original source licenses and attribution are retained in the XML headers. Orientation manuscripts are not duplicated in the package.

An initial implementation failed to normalize final sigma in three feature-list entries while normalizing it in text. **That run is void.** `results_initial_output.json` is retained only as an error record; all tables here and published CSVs use the corrected implementation. Assertions check the repaired normalization. Source-title corrections are also documented in `run_corrections.md`. No result from the void run is evidence.
