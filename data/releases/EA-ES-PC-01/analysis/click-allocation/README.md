# Click allocation under ontology substitution — exploratory coding (held)

The operator's hypothesis (2026-12-27 05:06): when the AI Overview substitutes an ontology, the entities standing in as props are mostly ones that do not generate clickthroughs, and the entities and ontologies being replaced are ones that otherwise might.

**Status.** Exploratory. These are the December 27 runs that generated the hypothesis. Under EA-ES-TES-01 v0.1 (`../../preregistrations/EA-ES-TES-01-v0.1.md`, commit 2e7e3a2) they are not confirmatory evidence, and their targets are excluded from the confirmatory frame (`../../preregistrations/exposure-ledger-DRAFT.json`). This coding measures **composition**, not behavior: it says what the panel and the page offer as exits, not what readers did. The preregistered Experiment A measures propensity.

**Files.** `extract.py` reads each run's panel and organic results; `code.py` codes them; `coded.json` holds every chip and organic result with its class and the basis of the class.

## Units

1. **Panel chips**: the named citation chips in the panel (e.g. "Binance +1"). Bare link-icon citations do not survive the paste and are not counted; panels citing only by link icon show zero chips.
2. **Organic results**: the results listed under the panel, in order.

A host is **archive** if it is one of the archive's surfaces, or reading-coded to the archive with a stated basis. It is **other-holder** if it holds a same-named measure that is not the archive's (Zhou et al. for PER). It is a **prop** if it holds something else the panel put in the term's place. Against the asked term, a prop's click value is nil: the host does not have what was asked.

## The eight pairs

| Pair | Off → on | Panel names archive | Named chips (archive/prop/other) | Organic: archive results, first rank |
|---|---|---|---|---|
| PC-034 Compression Studies | quotes | no (denies) → yes | 0/2/0 → 1/0/0 | 0/7 → 2/9, rank 4 |
| PC-035 three compressions | quotes | no (denies) → yes | 0/1/0 → 5/0/0 | 0/9 → 4/8, rank 1 |
| PC-038 back-projection test | quotes | no (denies) → yes | 0/0/0 → 0/0/0 (icons) | 0/8 → 3/4, rank 1 |
| PC-062 Atomic Token Rule | quotes | no (denies) → yes | 0/2/0 → 0/0/0 (icons) | 0/9 → 6/6, rank 1 |
| PC-040 Drowning Test | condition | no → yes | 0/4/0 → 4/0/0 | 0/9 → 0/7 |
| PC-054 fractal semantic architecture | condition | no → yes | 0/6/0 → 1/0/0 | 0/7 → 1/8, rank 7 |
| PC-060 Provenance Erasure Rate | condition | yes (second) → yes | 0/0/4 → 0/0/0 (icons) | 3/8 rank 2 → 2/8 rank 5 |
| PC-061 Erasure Skew | condition | institute and MPAI only → archive and authors | 0/0/0 → 0/0/0 (icons) | 4/8 rank 1 → 1/9 rank 5 |

## Reading

1. **In the four quotation pairs, the props are hosts the panel already covers, and the displaced host is the only holder.** Unquoted, every named chip is a prop: arXiv and the SSRC for file compression, Mobilitas for the three-ages records model, Binance and Allium for atomic tokens. Each prop gets a one-sentence gloss that gives the reader all they need from it; none holds the term that was asked. Quoted, the panel names the archive, and the chips and organic results go to the archive's own pages, the only place the term exists at the resolution asked. That is the hypothesis's pattern: low click value in, the sole source out.

2. **For unquoted strings the substitution starts at retrieval.** In all four unquoted runs the archive is absent from the organic results too: 0 of 33 results. The panel composes from what was retrieved. So in these cases the ontology is substituted before composition, at the ranking of the unquoted string, and the panel inherits it. Quotation reopens exact match, and the archive comes back at the top.

3. **Where retrieval finds the archive, composition moves the credit.** Bare PER: provenanceerasure.org and alexanarch are organic results 2–4, but all four named chips go to ACL Anthology, and the archive is named second. Bare Erasure Skew: the top four organic results are all the archive's, and the panel credits the Semantic Economy Institute and MPAI, never the archive or its author. In these two the archive was retrieved, and credit went elsewhere at composition.

4. **Under the condition, the panel credits the archive while the page's exits turn into props.** With the condition on, the organic results drift toward the condition's own words: witch-trial swimming tests and drownproofing for the Drowning Test, fractal architecture for FSA, archival-science pages on provenance for PER and Erasure Skew (archive results fall from 4/8 to 1/9 for Erasure Skew). The panel holds the archive at grain; the outbound links around it lead elsewhere. A reader who wants more than the panel gives is pointed away from the source it just summarized.

5. **What this does not show.** Clicks. The coding shows which hosts each page offers as exits and whether they hold the asked term; it does not show what readers would do. PC-040 and PC-054 are also ordinary phrases (drowning tests in forensics, fractal architectures in data modeling), so their bare runs are partly lexical ambiguity; the preregistration keeps such cases rather than counting them. One run per condition, pasted text only: link-icon citations are uncounted.

## What would sharpen it

- Expand the link-icon citations (the sources list under the panel) on the next runs, so every panel citation is counted.
- Code the same fields on the confirmatory cohort the preregistration selects, blind to this reading.
