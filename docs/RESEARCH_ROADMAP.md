# RIF Research Roadmap

The programme is sequential: downstream modules depend on earlier mathematical structures. Exploratory work may proceed in parallel, but cannot be presented as established until dependencies pass.

| Phase | Subject | Deliverable | Status |
|---|---|---|---|
| SRF-002 | Static relational configurations | Finite scalar prototype | Prototype |
| SRF-003 | Relational geometry | Graph metrics/spectral diagnostics | Exploratory prototype |
| SRF-004 | Causal order and clocks | DAG utilities and relational-clock bounds; physical clock remains open | Mathematical prototype |
| SRF-005 | Symplectic structure/action | Candidate 2-form checks and coordinate covariance | Algebraic prototype |
| SRF-006 | Quantum correspondence | Standard-QM benchmark oracle; RIF derivation pending | Benchmark prototype |
| SRF-007 | Bell/no-signalling | Bipartite correlation model | Specification |
| SRF-008 | Electromagnetism | Gauge-consistent Maxwell limit | Specification |
| SRF-009 | Relativity/gravity | Minkowski/Lorentz and weak-field GR reference benchmarks; emergence pending | Benchmark prototype |
| SRF-010 | Integration | Dependency/status/prediction audit implemented; unified dynamics and independent predictions pending | Partial implementation |
| SRF-011 | Informational primitives | Finite typed relational substrate, composition, restriction, relabelling and observer-readout candidate | Initial mathematical prototype; ontology not selected |

## Priority order
0. SRF-011: generalize typed relational structures, test automorphism/coarse-graining invariants, and seek a non-circular observer/readout construction. Keep physical interpretations gated.
1. Extend SRF-004 to random causal sets, clock noise/drift and clock-system correlations.
2. Strengthen SRF-005 with nonlinear coordinate-invariance and conditioning tests.
3. Turn SRF-006 benchmarks into acceptance tests for a separately derived RIF state/amplitude model; do not assume Born rule.
4. Consolidate SRF-002/003 analytic benchmarks and scaling.
5. Keep SRF-007…009 as benchmark targets until their structures are derived from RIF primitives.
6. SRF-010 currently audits dependency bookkeeping and prediction completeness; it does not demonstrate physical compatibility or produce a prediction.\n7. Avoid a unification narrative before evidence gates pass.

SRF-011: well-defined relational primitives, composition/restriction consistency, isomorphism invariance and observer/readout circularity audit. Current status: finite binary prototype; no physical emergence result.

## Exit gates
SRF-002: stable stationary solutions and sensitivity analysis.
SRF-003: robust reconstruction, anti-circularity audit, null-model and finite-size analysis.
SRF-004: internally generated operational clock, stability/error model and independent observable correlations, or documented no-go.
SRF-005: derived symplectic structure/action scale or no-go.
SRF-006: quantum probability and interference without assuming target rule.
SRF-007: CHSH and no-signalling with explicit Bell assumptions.
SRF-008: Maxwell/gauge correspondence in controlled limit.
SRF-009: Lorentzian/gravitational correspondence and observational constraints; current code is only an imposed reference benchmark.
SRF-010: integrated model and independently testable quantitative prediction.