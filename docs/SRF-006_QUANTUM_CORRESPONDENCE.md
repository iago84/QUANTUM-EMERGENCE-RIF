# SRF-006 — Quantum Correspondence

Status: standard-QM benchmark oracle implemented; no quantum derivation completed.

## Objective
Recover quantum mechanics as an effective theory, including amplitudes, normalization, interference, observables, measurement statistics and the Born probability rule.

## Required structures
A candidate state space and composition rule; complex or equivalent amplitude structure; inner product/probability metric; physical transformations; observables and measurement contexts; normalization and probability rule; composite systems and subsystem marginals.

## Implemented benchmark oracle
The finite-dimensional SRF-006 module provides:
- state-vector normalization;
- standard Born probabilities for an already normalized state;
- coherent/incoherent two-path probabilities and phase-sensitive interference term;
- unitarity residual and finite-dimensional unitary evolution.

These are standard quantum-mechanics reference calculations. The Born benchmark explicitly assumes the Born rule. None of these functions derives amplitudes, complex numbers, unitarity or Born probabilities from RIF/H2.

## Work packages
1. Define states and physical equivalence.
2. Derive or explicitly postulate amplitude algebra.
3. Derive inner product and normalization.
4. Determine norm-preserving transformations and unitarity.
5. Derive measurement probabilities without assuming Born rule.
6. Recover two-path interference and phase dependence.
7. Benchmark spin-1/2, harmonic oscillator and tunnelling.
8. Compare quantitative predictions with standard QM and experiment.

## Minimum benchmarks
Interference fringes; normalized nonnegative probabilities; sequential measurements; spin-1/2 probabilities; oscillator spectrum; tunnelling/transmission.

## Failure criteria
Failure of normalization, positivity, interference, composite-state consistency or quantitative benchmarks rejects the claimed correspondence in that regime. An assumed Born rule may define a quantum-like model but is not an emergent Born rule.

## Exit criteria
Derivation chain from relational primitives to quantum state/probability structures, or precise no-go result.