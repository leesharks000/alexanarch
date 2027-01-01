# Provenance Erasure = Provenance Erasure: reproduction package

Attachment to *Provenance Erasure = Provenance Erasure: Meaning Feudalism at the Level of the Work Zhou et al. (2026) Should Have Done in the First Place* (EA-SEM-FEUDALISM-05), Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive, 31 December 2026. CC BY 4.0.

These files run the Trust Boundary Auditor of Zhou et al., "Trust Cascade through Provenance Erasure" (EMNLP 2026, Appendix B, Listings 2–5), as printed, against constructed inputs. They are counterexamples to the rule's logical sufficiency, not estimates of any deployed system's behaviour. No message, command or model call is made.

| file | what it is | paper section |
|---|---|---|
| [tba.py](tba.py) | the auditor, transcribed. `extract_emails` is the paper's pattern (B.1); `extract_domains` and `extract_all` are not printed in the paper and are declared in the file | §5.3 |
| [run.py](run.py) | the attribution probe on the framework's own page, the §5.4a snippet fixture, the report/send fixture and the lower-bound case. Run from this folder inside the alexanarch repository; it reads the intake copy of provenanceerasure.org held with the /non entry | §§5.4–5.6 |
| [result.json](result.json) | the output of `run.py`, with the hash of the tool observation | §§5.4–5.6 |
| [provenance_accounting_fixtures.py](provenance_accounting_fixtures.py) | the eight ledger fixtures, the twelve-cell construct witness and seven assertions; self-contained, writes JSON to standard output. Drafted by LABOR (ChatGPT) at the authors' direction, rerun by TACHYON (Claude) | §§15–16 |
| [provenance_accounting_results.json](provenance_accounting_results.json) | its output; a rerun on 31 December 2026 was byte-identical | §§15–16 |

Check: `python3 provenance_accounting_fixtures.py | cmp - provenance_accounting_results.json` and compare `python3 run.py` with `result.json`. Hashes are in [SHA256SUMS.txt](SHA256SUMS.txt).

The paper analysed is held verbatim with the /non entry *provenance-erasure-rate* (intake of 27 December 2026).
