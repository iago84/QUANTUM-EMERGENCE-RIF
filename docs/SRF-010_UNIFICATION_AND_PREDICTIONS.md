# SRF-010 — Integration, Predictions and Publication

Status: programme specification; not an achieved unification.

## Objective
Integrate only modules that pass their own gates and determine whether the combined framework yields a coherent theory and novel, quantitative, falsifiable predictions.

## Integration gates
Each module must have explicit assumptions and variables; mathematical consistency; domain of validity; numerical verification where applicable; correspondence with established physics; limitations and falsification record.

## Work packages
1. Build dependency graph of assumptions/results across SRF-002…009.
2. Identify incompatible primitives, units, symmetries and state notions.
3. Derive common action or equivalent complete formulation if possible.
4. Audit free parameters and dimensional constants.
5. Identify degeneracies and observational constraints.
6. Derive candidate predictions before consulting validation data where feasible.
7. Produce uncertainty budgets and experimental feasibility estimates.
8. Arrange independent code review and reproduction.
9. Publish positive and negative results with versioned code/data provenance.

## Prediction standard
Specify observable, numerical value/distribution, uncertainty, regime, competing-theory expectation and discriminating test. A result predicted identically by standard physics is correspondence, not novel evidence for RIF.

## Final classifications
New empirically distinguishable theory; useful reformulation; interpretive framework without new predictions; incomplete/inconsistent programme; or rejected framework.

## Exit criteria
Coherent integrated model, assumption ledger, reproducible predictions and independent validation plan. Do not claim unification before all relevant gates pass.\n\n## SRF-010 integration audit — version 0.6.0\n\nThe repository now includes `experiments/srf010/integration_audit.py`, which provides typed claim statuses (D0/P0/C0/M1/N1/E1/E2/X), dependency-first topological ordering, missing-dependency and cycle detection, prediction-specification completeness checks, and warnings for E1/E2 labels without evidence references.\n\n### Current integration finding\n\nThe project has a dependency-consistent research programme, but not a single derived dynamical model connecting H2 to quantum theory, electromagnetism, Lorentzian spacetime and gravity. SRF-006 through SRF-009 remain reference oracles that assume the relevant standard-physics structures. Passing their tests validates implementations, not H2.\n\n### Unresolved bridges\n\n- No operational definition of fundamental information, its measure or composition rule.\n- No internal observer and calibrated physical clock derived without external fundamental time.\n- No derivation of Lorentzian signature or invariant speed from causal relations.\n- No common state space, symplectic structure, action scale, Hilbert space or Born rule derived across SRF-005/006.\n- SRF-007 assumes the singlet state and Born rule.\n- No common gauge/metric dynamics, Maxwell limit, Einstein equations or gauge/gravity coupling derived from RIF.\n\n### Prediction status\n\n**No RIF-specific quantitative prediction is currently ready for evaluation.** A future prediction must specify an observable, numerical value/distribution, uncertainty budget, regime, quantitative standard-theory expectation, null model, discriminating test and preregistration/reproduction plan. A result identical to standard physics is correspondence, not novel evidence. No numerical deviation has been invented in the absence of a derived model.\n\n### Exit decision\n\nSRF-010 is partially implemented as an integration-audit framework. It is not scientifically complete: there is no unified action/dynamics, no complete dimensional-constant audit, no independently derived quantum/gauge/gravity sector, and no discriminating RIF prediction. The correct classification remains an incomplete exploratory framework with tested reference modules.\n