# RIF Research Log

## 2026-11-28 — Documentation expansion 0.4.0

- Expanded H2 into separable propositions: informational description, static totality, relational change, spatial unboundedness, informational unboundedness and light correspondence.
- Added research method, glossary, evidence/falsification governance and data/code standards.
- Expanded SRF-002 through SRF-010 specifications into individual work packages and exit criteria.
- Clarified that SRF-002 and SRF-003 are finite computational prototypes and do not validate H2.
- Added explicit anti-circularity requirements for geometry and electromagnetism.
- No new physical result is claimed in this documentation release.

## 2026-11-27 — Initial research baseline 0.3.0

- Recorded H2 and initial ontology decisions.
- Added SRF-002 finite static scalar prototype.
- Added SRF-003 graph geometry and spectral diagnostics prototype.
- Added roadmap and initial SRF-004…010 specifications.
- Initial combined test suite: 12 tests passed in the development environment.

## Log entry template

### YYYY-MM-DD — [experiment / decision]
- Commit:
- Research question:
- Claim class before/after:
- Model and assumptions:
- Command / environment / seed:
- Results:
- Uncertainty and limitations:
- Failed checks:
- Decision and next step:

## 2026-11-28 — SRF-004 and SRF-005 computational foundations

- Implemented finite DAG validation, topological bookkeeping, transitive closure/reduction, longest-chain lengths and interval cardinality.
- Added an explicit clock calibration object to make external calibration assumptions visible; this does not derive time.
- Implemented finite-dimensional 2-form skew-symmetry, non-degeneracy and closure checks.
- Added 9 tests; full suite now passes 21 tests.
- These are mathematical utilities and validation scaffolds, not physical emergence results.

## 2026-11-28 — SRF-005 coordinate-covariance checks
- Added pullback of a supplied constant 2-form under invertible linear coordinate maps: Omega' = J^T Omega J.
- Added preservation check for symplectic transformations and tests using canonical form, a symplectic shear, a non-symplectic scaling and a singular map.
- Local complete suite: 34 tests passed.
- These checks test covariance of an assumed form; they do not derive a symplectic structure or Planck's constant from RIF.

## 2026-11-28 — Numerical portability correction
- GitHub Actions with NumPy 2.5.5 exposed floating-point cancellation in the diagonal of spectral diffusion-distance matrices (mathematically exact self-distance zero).
- Enforced the exact zero diagonal in SRF-002 and SRF-003 and strengthened regression assertions to require exact self-distance zeros.
- GitHub Actions runs after the correction passed for both module code updates; exact-zero assertion runs were triggered for final verification.
- This was a numerical robustness issue, not a change to the physical model.


## 2026-11-28 — SRF-006 CI verification
- GitHub Actions executed the complete suite on Python 3.12 with NumPy 2.5.5: 40 passed.
- The portability fix for exact diffusion self-distances and the SRF-006 benchmark oracle both pass in the remote CI environment.

## 2026-11-28 — SRF-007 Bell/CHSH reference oracle
- Added standard spin-singlet joint probabilities for projective measurements along unit 3D directions.
- Added correlation, marginal, CHSH and no-signalling residual calculations.
- Added tests for normalization, perfect anti-correlation, uniform marginals, Tsirelson-bound settings and no-signalling.
- This is a standard-QM oracle assuming the singlet state and Born rule, not a derivation from RIF/H2.


## 2026-11-28 — SRF-007 CI verification
- GitHub Actions on Python 3.12 with NumPy 2.5.5 completed the expanded suite: 47 passed.
- The singlet joint-distribution, CHSH and no-signalling benchmark oracle passed its remote CI checks.
- This confirms software consistency of the reference implementation, not a RIF derivation or new physical result.

## 2026-11-28 — SRF-008 compact-U(1) gauge benchmark
- Added periodic 2D link-phase gauge transformations, oriented plaquette angles, Wilson action and weak-field quadratic approximation.
- Added tests for plaquette/action gauge invariance, constant gauge transformations and the small-field limit.
- This imposes compact-U(1) lattice gauge structure as a reference target; it does not derive electromagnetism or photons from RIF/H2.


## 2026-11-28 — SRF-008 CI verification
- GitHub Actions on Python 3.12 with NumPy 2.5.5 completed the expanded suite: 52 passed.
- The compact-U(1) lattice gauge transformations, plaquette invariance and Wilson-action checks passed.
- This validates the reference implementation only; the gauge structure is imposed, not derived from RIF/H2.


## 2026-11-28 — SRF-009 relativity and weak-field gravity benchmarks
- Implemented Minkowski interval calculations for signature (-,+,+,+), arbitrary-direction Lorentz boosts, Lorentz-metric residuals, four-vector transformations and proper time for timelike displacements.
- Added a static isotropic first-order weak-field metric with externally supplied PPN gamma and the first-order static-clock rate. The implementation enforces a conservative |Phi/c^2| <= 1e-3 guard.
- Added regression tests for metric invariance, determinant, interval invariance, timelike/null/spacelike handling, subluminal boosts and weak-field limits.
- Local complete suite: 63 passed. Remote CI verification remains pending.
- These are standard SR/GR benchmark equations imposed as targets. No Lorentz symmetry, metric, equivalence principle, Einstein equation, PPN parameter or gravity is derived from RIF/H2.

## 2026-11-28 — SRF-009 CI verification
- GitHub Actions run 71 on Python 3.12 / NumPy 2.5.5 completed successfully: 63 passed in 0.70s.
- The full remote suite includes the new Lorentzian and weak-field regression tests.
- This verifies the reference implementation only; no RIF/H2 emergence claim is validated.\n\n## 2026-11-28 — SRF-010 integration audit baseline 0.6.0\n- Added typed claim statuses, dependency-first ordering, missing-dependency/cycle detection and prediction-specification completeness checks.\n- Added conservative default ledger for H2a–H2f and SRF-002…009; benchmark outputs remain N1 and do not promote physical hypotheses.\n- Documented unresolved bridges: operational information/observer, clock-to-Lorentzian geometry, symplectic-to-quantum derivation, gauge/gravity common dynamics and continuum limits.\n- No RIF-specific quantitative prediction is currently ready; no numerical deviation was invented without a derived model.\n- Local complete suite: 71 passed. GitHub Actions run 83 on Python 3.12 / NumPy 2.5.5 passed: 71 tests in 0.55s.\n- SRF-010 is a partial integration-audit implementation, not a unified physical theory.\n

## 2026-11-28 — SRF-011 finite relational primitives

- Introduced a finite carrier with named binary relations as a neutral mathematical baseline.
- Implemented endpoint/name validation, existential composition, induced restriction, bijective relabelling, coarse degree profiles and a static subsystem/readout candidate.
- Added ten tests; full local suite: 81 passed.
- No physical time, geometry, probability, energy, causal order, consciousness, quantum law or gauge field is derived. The observer readout is supplied as input; H2b remains a postulate.
- Next gates: arbitrary-arity relations, automorphism equivalence, coarse-graining loss, restriction/gluing compatibility and non-circular observer construction or no-go.
