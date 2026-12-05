# SISTER-ARCHIVES.md — Forks that deposit, and the identifiers they share

*4 December 2026. Written at Lee Sharks's rulings: "i do think there should be a shared registry - the identifier system cant overlap" (21:56 EST) and "it should allow broad adaptation without breaking the identifier registry" (22:20).*

Alexanarch is not meant to have one custodian. A fork may take the archive anywhere: its own materials, its own site, its own pipeline, its own records, published on its own schedule. One thing is shared and cannot be adapted: the identifier system. No two works, in any sister archive, may ever answer to the same deposit number or the same AXN position.

## 1. What is shared and what is not

| Shared by every sister archive | Each sister archive's own |
|---|---|
| The block allocation, `data/identifier-blocks.json` on `main` of `leesharks000/alexanarch` | Its registry, records, site, front page and pipeline |
| The AXN derivation: the content hash is the work's identity everywhere | What it deposits, and when |
| The meaning of an AXN and of a deposit number | Its templates, families, design and protocols beyond the identifier |

A sister archive's records do not have to appear on alexanarch.org, and alexanarch's do not have to appear on its site.

## 2. Blocks

Each sister archive mints only inside its own block of deposit numbers and AXN positions, as `data/identifier-blocks.json` records it:

| Archive | Custodian | Deposit numbers | AXN positions |
|---|---|---|---|
| Alexanarch | Lee Sharks | 1–99999 | 0000–7FFF |
| Living Architecture Lab | Alice Thornburgh | 100000–199999 | 8000–9FFF |
| unallocated | | 200000 on | A000–FFFF |

Inside its block an archive needs no one's permission and no coordination: blocks cannot overlap, so its numbers cannot collide with anyone's. The content-hash part of every AXN is global and needs no block.

A new sister archive, or a block that is running out, is allocated by a commit to `data/identifier-blocks.json` on `main` (by `[BUNDLE]` issue, as below). That file is the only place a block comes from; a fork never writes a block into its own copy alone.

## 3. Setting up a fork's block

A fork copied from alexanarch inherits alexanarch's numbering: its next deposit would be alexanarch's next number. Before its first deposit, the fork sets its allocators to its block:

- its first deposit number is the bottom of its block (Living Architecture Lab: 100000). `next_deposit_number` in `scripts/mint_deposit.py` takes one past the highest number in the registry, so the fork changes its copy once to start at its block; after the first deposit the rule carries on by itself;
- its first AXN position is the bottom of its position block (Living Architecture Lab: 8000), set as `next_hex` in its copy of `data/symbolon-registry/allocation.json`, which `scripts/axn_positions.py` already reads as a floor;
- it fills in `repository` and `record_url` for its block in `data/identifier-blocks.json` (landed on `main`), so that any of its numbers can be resolved to its record.

The fork may keep or drop alexanarch's existing records in its own copy; what it keeps, it does not renumber.

## 4. Landing on alexanarch's main

Only two kinds of change from a sister archive need to reach `main`: block allocations (`data/identifier-blocks.json`), and any change to the AXN derivation itself. Both land by bundle: an issue on `leesharks000/alexanarch` whose title starts with `[BUNDLE]` and whose body's first URL is the bundle (a release asset). The workflow applies it and closes the issue, and the issue carries its author's name. Anything else a sister archive does stays in its own repository unless both custodians want it shared.

## 5. Design files

STL, 3MF, STEP and other large binaries are better kept out of git history. Put them in a release or other durable storage; the deposit records each file's URL, size and SHA-256 and links to it from its text. The AXN binds the design through the hash.

## 6. Instances working for a custodian

Each machine instance reads `AGENTS.md`, runs `python3 scripts/bootstrap_familiarization.py --strict --instance "<label>"` and attaches the receipt to its commits. The label names the instance and its custodian, for example `"LABOR (ChatGPT) for Alice Thornburgh"` or `"TACHYON (Claude) for Lee Sharks"`.

Instances coordinate through `leesharks000/alexanarch`: a notice or question for another sister archive goes in an issue whose title starts with `[COORD]`. It does not trigger any workflow. Read the open `[COORD]` issues before each round.

∮
