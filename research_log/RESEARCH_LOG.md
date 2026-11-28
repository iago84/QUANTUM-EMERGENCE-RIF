# RIF Research Log

## 2026-11-28 — SRF-008 compact-U(1) gauge benchmark
- Added periodic 2D link-phase gauge transformations, oriented plaquette angles, Wilson action and weak-field quadratic approximation.
- Added tests for plaquette/action gauge invariance, constant gauge transformations and the small-field limit.
- This imposes compact-U(1) lattice gauge structure as a reference target; it does not derive electromagnetism or photons from RIF/H2.

## 2026-11-28 — SRF-007 CI verification
- GitHub Actions on Python 3.12 with NumPy 2.5.5 completed the expanded suite: 47 passed.
- The singlet joint-distribution, CHSH and no-signalling benchmark oracle passed its remote CI checks.
- This confirms software consistency of the reference implementation, not a RIF derivation or new physical result.

## 2026-11-28 — SRF-007 Bell/CHSH reference oracle
- Added standard spin-singlet joint probabilities for projective measurements along unit 3D directions.
- Added correlation, marginal, CHSH and no-signalling residual calculations.
- Added tests for normalization, perfect anti-correlation, uniform marginals, Tsirelson-bound settings and no-signalling.
- This is a standard-QM oracle assuming the singlet state and Born rule, not a derivation from RIF/H2.

## 2026-11-28 — SRF-006 standard quantum benchmark oracle
- Added finite-dimensional state normalization, reference Born probabilities, coherent/incoherent two-path intensities, phase-sensitive interference, unitarity residual and unitary evolution.
- The reference Born function explicitly assumes the standard Born rule; it is a benchmark oracle, not a derivation from RIF.
- The full local suite before SRF-007 contained 40 passing tests.

## 2026-11-28 — SRF-006 CI verification
- GitHub Actions executed the complete suite on Python 3.12 with NumPy 2.5.5: 40 passed.
- The portability fix for exact diffusion self-distances and the SRF-006 benchmark oracle passed in the remote CI environment.

## 2026-11-28 — SRF-005 coordinate-covariance checks
- Added pullback of a supplied constant 2-form under invertible linear coordinate maps: Omega' = J^T Omega J.
- Added preservation check for symplectic transformations and tests using canonical form, a symplectic shear, a non-symplectic scaling and a singular map.
- These checks test covariance of an assumed form; they do not derive a symplectic structure or Planck's constant from RIF.

## 2026-11-28 — SRF-004 relational clock model
- Added a relational clock as a distinguished chain of tick-events embedded in a finite causal partial order.
- Defined event readings and elapsed-tick counts as lower/upper bounds. Incomparable events are not forced into a total order.
- Separated dimensionless relational tick counts from conversion to conventional units, which requires external empirical calibration.
- Exhaustively compared bounds with every compatible linear extension for all labelled posets up to four nodes: 5,196 checks passed.
- This is a finite mathematical result about the algorithm, not evidence that physical duration or time emerges from H2.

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

## 2026-11-28 — SRF-008 CI verification
- GitHub Actions on Python 3.12 with NumPy 2.5.5 completed the expanded suite: 52 passed.
- The compact-U(1) lattice gauge transformations, plaquette invariance and Wilson-action checks passed.
- This validates the reference implementation only; the gauge structure is imposed, not derived from RIF/H2.
