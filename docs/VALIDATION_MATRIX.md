# RIF Validation Matrix

This matrix connects each work package to the minimum evidence required before advancing. Passing code tests does not mean physical validation.

| Module | Mathematical consistency | Numerical validation | Correspondence target | Falsification focus |
|---|---|---|---|---|
| SRF-002 | Functional/gradient correctness; Laplacian properties | Solver residual, initialization and finite-size sensitivity | None yet | Stationarity instability; toy-model dependence |
| SRF-003 | Metric/spectral definitions | Known graph families, null models, relabelling and size scaling | Candidate effective geometry | Geometry encoded in inputs; estimator artifacts |
| SRF-004 | Strict partial order and DAG validity | Closure/reduction and clock stability | Operational time readings | Cycles; hidden clock; precedence-duration confusion |
| SRF-005 | Closed, non-degenerate 2-form | Rank/conditioning and invariance tests | Hamiltonian/symplectic mechanics | Degeneracy; inserted action scale |
| SRF-006 | State/probability consistency | Interference and benchmark suite | Standard quantum mechanics | Assumed Born rule; incorrect predictions |
| SRF-007 | Joint/marginal probability consistency | CHSH and no-signalling tests | Bell experiments | Hidden Bell assumptions; signalling |
| SRF-008 | Gauge consistency and field equations | Wave/polarization tests | Maxwell electromagnetism | Gauge mismatch; wrong degrees of freedom |
| SRF-009 | Metric/signature/conservation | Continuum and weak-field tests | Relativity and gravity | Lorentz violation; observational conflict |
| SRF-010 | Cross-module consistency | Independent implementation/reproduction | Combined physical theory | No discriminating prediction or inconsistent modules |

## Promotion rule
A module advances only when required checks for its declared scope are documented. Numerical success promotes a claim to N1 at most. Empirical compatibility requires a separate data comparison and error budget. Independent validation requires external reproduction of a discriminating prediction.