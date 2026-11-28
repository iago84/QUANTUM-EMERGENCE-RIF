# RIF Research Log

## 2026-11-28 — SRF-004 relational clock model
- Added a relational clock as a distinguished chain of tick-events embedded in a finite causal partial order.
- Defined event readings and elapsed-tick counts as lower/upper bounds. Incomparable events are not forced into a total order.
- Separated dimensionless relational tick counts from conversion to conventional units, which requires external empirical calibration.
- Exhaustively compared bounds with every compatible linear extension for all labelled posets up to four nodes: 5,196 checks passed.
- Full local suite: 30 tests passed.
- This is a finite mathematical result about the algorithm, not evidence that physical duration or time emerges from H2.

## 2026-11-28 — SRF-004 and SRF-005 computational foundations
- Implemented finite DAG validation, topological bookkeeping, transitive closure/reduction, longest-chain lengths and interval cardinality.
- Added explicit clock calibration scaffold to expose external calibration assumptions; it does not derive time.
- Implemented finite-dimensional 2-form skew-symmetry, non-degeneracy and closure checks.
- Added tests for SRF-004 and SRF-005.

## 2026-11-28 — Documentation expansion 0.5.0
- Split H2 into informational description, static totality, relational change, spatial unboundedness, informational unboundedness and light correspondence.
- Added research method, glossary, evidence/falsification governance, data/code standards, assumptions ledger, experiment template and validation matrix.
- Expanded SRF-002…010 into individual specifications and exit criteria.
- No new physical result is claimed.

## 2026-11-27 — Initial baseline 0.3.0
- Recorded H2 and initial ontology decisions.
- Added SRF-002 finite scalar prototype and SRF-003 graph geometry prototype.
- Initial combined test suite: 12 tests passed in development environment.

## Entry template
Date / experiment / decision; commit; question; claim class; model and assumptions; command/environment/seed; results; uncertainty/limitations; failed checks; decision and next step.