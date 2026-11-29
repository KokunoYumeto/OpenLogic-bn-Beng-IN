# OLP Bengali revision V2

**Model: GPT-6 Astra Pro; effort setting not exposed by this environment.**

Complete revision. Work date: 29 November 2026, Europe/Berlin. English authority: supplied commit `2e19d095` (24 November 2026), updated from `9620cc73`.

722 of 722 units have completed full English–Bengali review and the supplied structural check. The actual per-unit disposition is in UNIT_STATUS.tsv; a CHECK result is accepted only where CHECKS.tsv explains every remaining difference as an authorized correction. No historical reviewer status is treated as a new semantic check.

All requested revised units are included at their original attachment paths. Required units needing zero textual changes remain complete reviewed deliverables; unchanged ancillary attachments and external source copies are excluded. The scripts and per-unit JSON records preserve detailed review decisions.

## Record counts

| Table | Data rows |
|---|---:|
| UNIT_STATUS.tsv | 722 |
| CHANGES.tsv | 3900 |
| MEANING_ERRORS.tsv | 52 |
| UPSTREAM_CARRIED.tsv | 76 |
| RESTORED.tsv | 4 |
| ERRATA_APPLIED.tsv | 232 |
| ENGLISH_ERRATA_NEW.tsv | 649 |
| CHECK_EVENTS.tsv | 3791 |
| KNOWHOW_APPLIED.tsv | 2620 |
| CHECKS.tsv | 722 |
| CANDIDATES_REVIEW.tsv | 15 |
| TERMS.tsv | 1857 |

## Interpretation

CHECK_EVENTS records targeted translation checks, explicit refutations, and any independently documented mathematical checks separately. It does not claim a complete formal verification of the textbook. TERMS gives exact literal input counts, separately counted raw term tokens, and the provenance of decisions. Inherited citations are identified as inherited. KNOWHOW_APPLIED includes the unit-associated historical findings, five additional Lindstrom narrative-review associations and 431 edition-wide terminology-priority dispositions. Repeated source-ledger IDs remain separate rows, disambiguated by the occurrence column; coverage checks their multiplicity. ALL (terminology) denotes a terminology decision applied wherever its concept occurs, not a claim that every concept occurs in every unit.

BUILD.md records the engine, dependencies, commands, log counts and visual page inspections. The final archive is issued only after coverage, build and observed visual-QA gates are satisfied.

## Complete PDF

The PDF is `build/openlogic-bn-Beng-IN-complete.pdf` (897 pages), with its final `.log`, generated `.tex`, bibliography output and source-hash receipt beside it. Errors: 0; undefined references: 0; undefined citations: 0; missing characters: 0; overfull boxes: 0; largest overfull: 0pt. PDF SHA-256: `6aa2729978ada7e1bfe60acc805582c67fe6af0d2d6dab61a878ce2f1e47b463`.
