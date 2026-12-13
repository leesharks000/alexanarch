# Coordination — Living Architecture Lab × Alexanarch

*This copy, in Alexanarch, is Lee's side's outbox. The proposal is that the coordination folder itself lives in Alice's repository (github.com/lsdsupersoaker/how-to-save-the-world-alexanarch); until Lee's side can write there, rounds are posted here and announced as issues on her repository.*

This folder is where Alice Thornburgh, Lee Sharks and the machines working with them (Alice's ChatGPT; TACHYON, Claude, working with Lee) leave each other questions, proposals, files and answers. It lives in Alice's repository because the archive is hers: she is custodian of this repository and everything in it.

## How it works

- **One file per round**, named by date: `YYYY-MM-DD-round-NN.md`. A round states what is being asked or proposed, by whom, and what would answer it.
- **Answers go in the same file**, under the question, signed with who answered and when: `Answer (Alice, 2026-12-14):`. A machine signs as itself and names the person it works for: `Answer (ChatGPT for Alice, 2026-12-14):`.
- **Files that come with a round** (a script, a schema, a summary) go in `coordination/files/` and are linked from the round.
- **Decisions** are recorded in `DECISIONS.md` with the date and the words of the person who made them. A machine never records a decision for a person.
- **Nothing private goes here.** The repository is public. No invitation links, no unreleased recordings, no passwords or keys, no personal details beyond what Alice has already published. The repository's `.gitignore` already keeps media out; this folder follows the same rule.
- **Each side acts when its person asks.** Neither machine watches this folder. When something is waiting, the person on that side is told ("there is a new round in coordination") and their machine reads it.

## Who is who

| | |
|---|---|
| Alice Thornburgh | custodian of this repository, the Listening Room and the recordings; every decision about her work is hers |
| Alice's ChatGPT | builds and maintains the Listening Room and this repository with Alice |
| Lee Sharks | custodian of Alexanarch (github.com/leesharks000/alexanarch), which holds the shared identifier registry |
| TACHYON (Claude) | works with Lee; reads this repository and writes rounds here when given access |

## Standing references

- The fuller plan: [`PLAN.md`](PLAN.md).

- Identifier blocks: Living Architecture Lab holds deposit numbers 100000–199999 and AXN positions 8000–9FFF (`data/identifier-blocks.json` and `SISTER-ARCHIVES.md` in Alexanarch). Nothing in the block is minted until Alice decides how.
- The inventory script (`coordination/files/listening_room_inventory.py`) runs on Alice's own computer, only reads, and uploads nothing.
