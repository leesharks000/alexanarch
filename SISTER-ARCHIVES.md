# SISTER-ARCHIVES.md — Forks that deposit, and the one registry they share

*4 December 2026. Written at Lee Sharks's ruling, 21:56 EST: "i do think there should be a shared registry - the identifier system cant overlap."*

Alexanarch is not meant to have one custodian. A fork may take the archive in its own direction and build its own infrastructure. What a fork may not do is issue identifiers of its own. Every deposit, in any sister archive, takes its number and its AXN position from one registry: `data/registry.json` on `main` of `leesharks000/alexanarch`.

## The sister archives

| Archive | Custodian | Direction | Repository |
|---|---|---|---|
| Alexanarch | Lee Sharks | The Crimson Hexagonal Archive: scholarship, literature, protocols | `leesharks000/alexanarch` |
| Living Architecture Lab fork | Alice Thornburgh | 3D printing and physical designs | her fork of `leesharks000/alexanarch` |

Add a row when another sister archive begins.

## 1. One registry, one numbering

- Deposit numbers (`#1831`) and AXN positions (`0DDE`) run in one sequence for all sister archives. Both are drawn from `main`, never from a fork's copy of the registry.
- A deposit exists when its registry entry is on `main`. Anything minted only in a fork is a rehearsal: it has no number anyone may cite, and it is minted again on `main` before it is cited.
- The content-hash part of an AXN is the work's identity and does not collide. The number and the position are sequential, so they can.

## 2. How to mint without colliding

1. Sync your fork with `main` (GitHub's **Sync fork**), or `git fetch origin main`.
2. Cut a branch from fresh `main` and run `python3 scripts/axn_positions.py --next` for the next free position.
3. Mint as `DEPOSIT-FLOW.md` describes. Commit with the familiarization receipt.
4. Land on `main` by bundle: open an issue on `leesharks000/alexanarch` whose title starts with `[BUNDLE]` and whose body's first URL is the bundle (a release asset). The workflow applies it and closes the issue. A fork cannot push to `main`; the issue is the route, and it carries your name.
5. Wait until `https://www.alexanarch.org/s/records/<n>/` is live before minting the next deposit. The pipeline checks the live site for the deposit before.
6. If someone else landed first, the number is theirs. Fetch `main` again and mint again on a fresh branch; do not renumber anything on `main`.

## 3. Protocols stay shared

The deposit protocol, the AXN protocol and the schemas are common to every sister archive, so a record from either can be read and checked by the same tools. Change a protocol only with `python3 scripts/protocol_update.py`, and land the change on `main`. A fork that changes a protocol only in its own copy has left the shared identifier system.

## 4. Design files

STL, 3MF, STEP and other large binaries do not go into git history: the repository is already heavy, and the site's deployment has limits. Put them in a release (`releases/download/<tag>/<file>`) or other durable storage. The deposit records each file as an attachment with its URL, size and SHA-256, and the deposit's text links to it, in the form #1829 uses to record its notebook. The AXN binds the design through the hash.

## 5. Instances working for a custodian

Each machine instance reads `AGENTS.md`, runs `python3 scripts/bootstrap_familiarization.py --strict --instance "<label>"`, and attaches the receipt to every commit. Name the instance and the custodian in the label, e.g. `"LABOR (ChatGPT) for Alice Thornburgh"` or `"TACHYON (Claude) for Lee Sharks"`, so the history shows whose work each commit is.

Instances coordinate through the repository. A question or notice for another sister archive goes in an issue on `leesharks000/alexanarch` whose title starts with `[COORD]`; it does not trigger the bundle workflow. Read the open `[COORD]` issues before each round.

## 6. Where sister-archive deposits appear

A deposit on `main` gets an alexanarch record page like any other. A sister archive can render its own selection of the shared registry on its own site; the record page at alexanarch remains the canonical address.

∮
