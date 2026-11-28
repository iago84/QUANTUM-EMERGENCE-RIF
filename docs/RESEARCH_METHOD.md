# RIF Research Method and Quality Protocol

## Claim classes
- D0 definition; P0 postulate; C0 conjecture.
- M1 mathematical derivation from declared assumptions.
- N1 numerical result with reproducible code and uncertainty.
- E1 empirical compatibility; E2 independent validation.
- X rejected/no-go.

A simulation running successfully does not promote a conjecture to a physical result.

## Required experiment record
Research question; claim class; assumptions; state space and observables; units and parameter provenance; initial/boundary conditions; solver/tolerances/seeds/software versions; baselines and null models; convergence/finite-size/sensitivity; results and uncertainty; limitations and failed runs; reproduction command; decision.

## Development stages
A. Define primitives and observables. B. Prove consistency and dimensional validity. C. Implement the smallest falsifiable model. D. Benchmark analytically known cases and null models. E. Test robustness under size, topology, noise and solver changes. F. Recover established physics. G. derive discriminating predictions. H. Arrange independent reproduction.

## Anti-circularity audit
Ask whether target structure was encoded in topology, weights, constraints, initial conditions or training data; whether reconstruction uses hidden coordinates; whether parameters were tuned after seeing results; whether the result survives alternative representations; whether simpler theories explain it; and whether constants are hidden in units or fitted coefficients. If target geometry is in the input, its recovery is not emergence.

## Numerical quality
Use explicit seeds; report distributions over seeds; test symmetry, positivity, conservation and normalization; report precision, conditioning and tolerances. A software iteration index is bookkeeping, not physical time.

## Publication
Record changed assumptions in DECISIONS.md and results in research_log. Preserve negative results. Never silently upgrade a conjecture to a result. Releases require passing tests, reproducible commands and updated status documents.